<h1>Dioda PN: Karakteristik I-V dan Aplikasi</h1>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Fisika sambungan PN silikon dan germanium; persamaan dioda Shockley <code>I = I_s(exp(V/(nV_T)) − 1)</code>; daerah <em>forward bias</em> dan <em>reverse bias</em>; tegangan tembus (<em>breakdown voltage</em>) Zener dan <em>avalanche</em>; model ekuivalen (ideal, <em>constant-voltage-drop</em>, <em>piecewise-linear</em>, dan sinyal kecil); kapasitansi deplesi dan difusi; transien pemulihan balik (<em>reverse recovery</em>); serta aplikasi <em>rectifier</em> (setengah gelombang, gelombang penuh, jembatan), filter kapasitor, <em>clipper</em>, <em>clamper</em>, pengali tegangan, <em>switching</em>, proteksi polaritas terbalik, <em>flyback</em>, dan verifikasi laboratorium/SPICE. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas dioda Schottky (dibahas di Bidang 03 FISIKA, rumpun Semikonduktor).</p>

<p><strong>Rujukan Utama:</strong> <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 Datasheet (Doc 88503)</a>; <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 Datasheet (Doc 81857)</a>; <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener Datasheet (Doc 85604)</a>; <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>; <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode Reverse Recovery</a>; <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>; <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge Rectifier Lab</a>; <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</p>

<details>
<summary><h2>Bab 1: Fisika Sambungan PN dan Peta Cakupan Buku</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan fisika dasar sambungan PN silikon dan germanium, pembentukan daerah deplesi, potensial penghalang, serta menegaskan batas cakupan buku tanpa pembahasan dioda Schottky.</p>


  <details>
  <summary><h3>A. Semikonduktor Tipe-P, Tipe-N, dan Pembawa Muatan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rekayasa epitaksi atau proses litografi fabrikasi wafer skala industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan peran <em>doping</em> akseptor dan donor dalam membentuk pembawa mayoritas serta minoritas pada silikon kristal tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Struktur kristal silikon (Si) dengan 4 elektron valensi dan ikatan kovalen.</li>
<li><em>Doping</em> donor valensi-5 (fosfor, arsenik) membentuk semikonduktor tipe-N dengan elektron sebagai pembawa mayoritas.</li>
<li><em>Doping</em> akseptor valensi-3 (boron) membentuk semikonduktor tipe-P dengan lubang (<em>hole</em>) sebagai pembawa mayoritas.</li>
<li>Hukum aksi massa pada kesetimbangan termal: n · p = n_i² dengan n_i(Si) ≈ 1,5 × 10¹⁰ cm⁻³ pada 300 K.</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Doping</em> adalah penambahan pengotor terkendali (10¹⁴–10¹⁸ cm⁻³) ke kristal semikonduktor murni untuk mengatur konsentrasi pembawa muatan bebas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan jenis dopan dan konsentrasi pembawa mayoritas (N_D untuk tipe-N, N_A untuk tipe-P) pada tiap sisi sambungan.</li><li>Gunakan hukum aksi massa pada kesetimbangan termal: p₀ = n_i² / N_D (tipe-N) atau n₀ = n_i² / N_A (tipe-P).</li><li>Bandingkan rasio pembawa mayoritas terhadap minoritas untuk memastikan asumsi aproksimasi netralitas muatan berlaku.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Silikon tipe-N pada 300 K didoping fosfor N_D = 10¹⁶ cm⁻³ (n_i = 1,5 × 10¹⁰ cm⁻³). Konsentrasi elektron n₀ ≈ 10¹⁶ cm⁻³, sedangkan lubang minoritas p₀ = (1,5 × 10¹⁰)² / 10¹⁶ = 2,25 × 10⁴ cm⁻³. Latihan: Hitung n₀ pada silikon tipe-P dengan N_A = 5 × 10¹⁵ cm⁻³ pada 300 K. [Jawaban: n₀ = (2,25 × 10²⁰) / (5 × 10¹⁵) = 4,5 × 10⁴ cm⁻³].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekayasa epitaksi atau proses litografi fabrikasi wafer skala industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi fisika bagi pembentukan daerah deplesi pada Subbab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semikonduktor tipe-N bermuatan listrik negatif total (padahal tetap netral secara makroskopis).</p>

  </details>

  <details>
  <summary><h3>B. Pembentukan Daerah Deplesi dan Medan Listrik Internal</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas distribusi <em>doping</em> linier bertingkat kompleks dengan simulasi TCAD numerik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme difusi awal pembawa mayoritas yang menghasilkan ion tetap dan medan listrik penghalang pada kesetimbangan termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gradien konsentrasi di antarmuka P–N memicu arus difusi elektron (N→P) dan lubang (P→N).</li>
<li>Ion donor bermuatan positif (+q) dan ion akseptor bermuatan negatif (−q) yang tertinggal membentuk lapisan pengosongan (deplesi).</li>
<li>Medan listrik internal E mengarah dari sisi N ke sisi P sehingga menimbulkan arus hanyut (<em>drift</em>) berlawanan arah.</li>
<li>Pada kesetimbangan tanpa bias eksternal, arus total J_difusi + J_<em>drift</em> = 0.</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daerah deplesi (<em>space-charge region</em>, W) adalah zona tipis di sekitar sambungan PN yang hampir bebas pembawa bergerak dan menampung ion pengotor tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Terapkan syarat netralitas muatan ruang di kedua sisi: N_A · x_p = N_D · x_n.</li><li>Tentukan lebar deplesi total dari hasil kali jumlah kedua sisi: W = x_p + x_n = √[(2ε_s/q)(1/N_A + 1/N_D)(V_bi − V_D)].</li><li>Periksa sisi mana yang lebih lebar: sisi dengan <em>doping</em> lebih rendah selalu menampung bagian deplesi lebih besar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sambungan asimetris N_A = 10¹⁷ cm⁻³ dan N_D = 10¹⁵ cm⁻³, rasio x_n / x_p = N_A / N_D = 100. Artinya 99% lebar deplesi berada di sisi N yang didoping lebih ringan. Latihan: Jika x_n = 1,0 µm pada contoh tersebut, berapa x_p? [Jawaban: x_p = 1,0 µm / 100 = 0,01 µm].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi <em>doping</em> linier bertingkat kompleks dengan simulasi TCAD numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan besar potensial penghalang bawaan (V_bi) pada Subbab 1.C dan kapasitansi deplesi di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus nol pada kesetimbangan berarti tidak ada pergerakan pembawa sama sekali.</p>

  </details>

  <details>
  <summary><h3>C. Potensial Penghalang Bawaan (Built-in Potential, V_bi)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas struktur pita energi heterojungsi atau dioda Schottky logam-semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung potensial penghalang bawaan sambungan PN dari konsentrasi <em>doping</em> dan suhu menggunakan persamaan Boltzmann.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Definisi V_bi sebagai beda potensial elektrostatik antara sisi N dan sisi P pada kesetimbangan termal.</li>
<li>Rumus V_bi = V_T · ln(N_A · N_D / n_i²), dengan V_T = kT/q ≈ 25,85 mV pada 300 K.</li>
<li>Nilai khas V_bi untuk silikon sekitar 0,6–0,8 V, sedangkan germanium sekitar 0,25–0,35 V.</li>
<li>Alasan V_bi tidak dapat diukur langsung dengan voltmeter di terminal luar (potensial kontak logam-semikonduktor saling meniadakan).</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensial penghalang (V_bi) adalah tegangan elektrostatik internal akibat daerah deplesi yang menghalangi difusi bebas pembawa mayoritas melintasi sambungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan termal pada suhu operasi Kelvin: V_T = kT/q (gunakan 25,85 mV pada 300 K atau 25,69 mV pada 298,15 K).</li><li>Substitusikan N_A, N_D, dan n_i(T) ke V_bi = V_T · ln(N_A · N_D / n_i²).</li><li>Verifikasi apakah nilai logaritmik masuk akal (untuk Si pada 300 K umumnya 0,55–0,85 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung V_bi sambungan Si pada 300 K dengan N_A = 10¹⁷ cm⁻³, N_D = 10¹⁶ cm⁻³, n_i = 1,5 × 10¹⁰ cm⁻³. Rasio N_A·N_D/n_i² = 10³³ / (2,25 × 10²⁰) = 4,44 × 10¹². Maka V_bi = 0,02585 × ln(4,44 × 10¹²) = 0,02585 × 29,12 ≈ 0,753 V. Latihan: Jika N_D naik 10× pada suhu tetap, berapa kenaikan V_bi? [Jawaban: ΔV_bi = 0,02585 × ln(10) ≈ +59,5 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur pita energi heterojungsi atau dioda Schottky logam-semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter kunci V_j pada model kapasitansi SPICE di Bab 8 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan V_bi secara kaku dengan tegangan lutut V_F di <em>datasheet</em> pada arus kerja besar.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Material Silikon dan Germanium serta Energi Celah Pita</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas dioda Schottky (Bidang 03 FISIKA) maupun semikonduktor celah lebar SiC/GaN secara mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan celah pita (bandgap E_g), arus saturasi, dan rentang suhu kerja antara dioda Si dan Ge.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Energi celah pita pada 300 K: Si = 1,12 eV (E_g SPICE default 1,11 eV), Ge = 0,67 eV.</li>
<li>Dampak E_g lebih kecil pada Ge: n_i jauh lebih besar sehingga arus bocor balik lebih tinggi dan suhu kerja maksimum lebih rendah.</li>
<li>Tegangan maju khas: Si ≈ 0,65–0,75 V (sinyal kecil), Ge ≈ 0,2–0,3 V.</li>
<li>Ketahanan termal kemasan kaca/plastik silikon hingga T_j = 150–175 °C.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi celah pita (E_g) adalah energi minimum yang dibutuhkan untuk mengeksitasi elektron dari pita valensi ke pita konduksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi parameter E_g material target dari literatur atau tabel SPICE (Si: 1,11 eV; Ge: 0,67 eV).</li><li>Bandingkan nilai tegangan maju V_F dan arus bocor balik I_R terhadap kebutuhan tegangan kerja serta suhu lingkungan.</li><li>Pastikan suhu sambungan maksimum T_j tidak terlampaui oleh disipasi daya internal maupun suhu ruang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda sinyal 1N4148 (Si) memiliki I_R ≤ 25 nA pada 20 V (25 °C) dan V_F maks 1,0 V pada 10 mA. Sebagai perbandingan, dioda Ge tradisional dapat memiliki I_R orde mikroampere pada suhu yang sama meskipun V_F lebih rendah (~0,3 V). Latihan: Mengapa dioda Si mendominasi penyearah daya dibanding Ge? [Jawaban: E_g lebih lebar menekan arus bocor termal dan memungkinkan operasi stabil hingga T_j 150–175 °C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dioda Schottky (Bidang 03 FISIKA) maupun semikonduktor celah lebar SiC/GaN secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan parameter EG pada model SPICE di Bab 17 serta perilaku suhu di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih dioda Ge semata karena V_F rendah untuk aplikasi suhu tinggi tanpa menghitung lonjakan arus bocor.</p>

  </details>

  <details>
  <summary><h3>E. Peta Cakupan Buku dan Pengecualian Dioda Schottky</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas struktur barier Schottky, dioda varactor RF khusus, maupun fotodioda/laser semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas bahasan buku ini agar fokus penuh pada dioda PN (Shockley, bias maju/balik, breakdown, penyearah, dan <em>switching</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Cakupan inti: persamaan Shockley, daerah forward/<em>reverse bias</em>, Zener/<em>avalanche breakdown</em>, <em>rectifier</em>, dan <em>switching</em>.</li>
<li>Pengecualian tegas: dioda Schottky (sambungan logam-semikonduktor) dibahas pada Bidang 03 FISIKA, rumpun Semikonduktor.</li>
<li>Peta alur pembacaan: fisika (Bab 1–6) → model & dinamika (Bab 7–9) → aplikasi rangkaian (Bab 10–15) → desain & SPICE (Bab 16–18).</li>
<li>Konvensi simbol dan arah arus positif dari anoda (P) ke katoda (N).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol dioda PN menunjukkan panah anoda (P) menunjuk garis katoda (N); arus maju positif I_D mengalir mengikuti arah panah saat V_AK &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi polaritas fisik komponen (pita katoda pada kemasan DO-41/DO-35) sebelum memasang ke rangkaian uji.</li><li>Periksa apakah analisis membutuhkan model sambungan PN murni atau perangkat pembawa mayoritas (Schottky di luar cakupan).</li><li>Gunakan konvensi tanda seragam: V_D = V_A − V_K dan I_D positif dari anoda ke katoda di seluruh bab.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada penyearah daya 1N4007 (DO-41), cincin perak menandai katoda (sisi N). Saat V_A = 5,0 V dan V_K = 4,1 V, maka V_D = +0,9 V sehingga dioda berada pada bias maju. Latihan: Tentukan kondisi bias bila V_A = 0 V dan V_K = +12 V. [Jawaban: V_D = −12 V, dioda dalam bias balik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur barier Schottky, dioda varactor RF khusus, maupun fotodioda/laser semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman konvensi notasi bagi seluruh bab mulai dari persamaan Shockley pada Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan persamaan dioda Schottky (emisi termionik) ke dalam penjelasan mekanisme sambungan PN bipolar.</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Persamaan Shockley dan Faktor Idealitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan penurunan serta penggunaan kuantitatif persamaan Shockley I = I_s(exp(V/nV_T) − 1), parameter I_s dan n, hingga ekstraksi eksperimental dari kurva logaritmik I–V.</p>


  <details>
  <summary><h3>A. Bentuk Baku Persamaan Shockley dan Rentang Keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup efek injeksi tingkat tinggi (high-level injection) yang dibahas pada batas model SPICE Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami setiap suku pada persamaan dioda Shockley serta batas asumsi fisiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan lengkap: I_D = I_s · [exp(V_D / (n · V_T)) − 1].</li>
<li>Suku eksponensial mendominasi pada bias maju (V_D &gt;&gt; nV_T), sedangkan suku −1 mendominasi pada bias balik (V_D &lt; −4nV_T).</li>
<li>Asumsi ideal Shockley: injeksi tingkat rendah, daerah deplesi tipis tanpa rekombinasi, dan resistansi seri R_s = 0.</li>
<li>Satuan SI dan skala besaran: I_s pada orde 10⁻¹⁴–10⁻⁹ A (Si pada 300 K).</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Shockley memodelkan hubungan arus-tegangan eksponensial pada sambungan PN akibat mekanisme injeksi dan difusi pembawa minoritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan suhu sambungan T dinyatakan dalam Kelvin untuk menghitung V_T = kT/q.</li><li>Substitusikan V_D, I_s, dan n ke I_D = I_s · [exp(V_D / (n · V_T)) − 1].</li><li>Untuk V_D &gt; 4nV_T (≈ 0,1 V pada n=1), abaikan suku −1 karena galat &lt;2%.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda silikon dengan I_s = 10⁻¹⁴ A, n = 1, V_T = 25,85 mV diberi bias V_D = 0,65 V. Rasio V_D/V_T = 25,15; exp(25,15) = 8,32 × 10¹⁰, sehingga I_D ≈ 0,832 mA. Latihan: Hitung I_D bila V_D turun menjadi 0,59 V pada suhu yang sama. [Jawaban: exp(22,82) = 8,17 × 10⁹, I_D ≈ 81,7 µA — turun sekitar satu dekade untuk ΔV ≈ −60 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek injeksi tingkat tinggi (high-level injection) yang dibahas pada batas model SPICE Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan kurva <em>forward bias</em> di Bab 3 dan resistansi dinamik di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan suhu Celsius (°C) langsung dalam rumus V_T = kT/q alih-alih Kelvin (K).</p>

  </details>

  <details>
  <summary><h3>B. Tegangan Termal (V_T = kT/q) dan Skala Energi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas fluktuasi panas lokal transien akibat pulsa arus pendek berdurasi nanodetik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tegangan termal pada berbagai suhu operasi serta aturan praktis kenaikan arus per dekade.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Konstanta fisika: k = 1,380649 × 10⁻²³ J/K dan q = 1,602176634 × 10⁻¹⁹ C.</li>
<li>Pada 25 °C (298,15 K), V_T ≈ 25,69 mV; pada 27 °C (300,15 K), V_T ≈ 25,86 mV; pada 125 °C (398,15 K), V_T ≈ 34,31 mV.</li>
<li>Aturan perubahan satu dekade arus (faktor 10×): ΔV_D = n · V_T · ln(10) ≈ 2,3026 · n · V_T.</li>
<li>Pada n = 1 dan 300 K, dibutuhkan ≈ 59,5 mV (dibulatkan ~60 mV) untuk melipatsepuluhkan arus.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan termal (V_T) adalah ukuran energi termal rata-rata per satuan muatan elementer (kT/q) pada suhu sambungan tertentu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Konversi suhu sambungan dari Celsius ke Kelvin: T_K = T_C + 273,15.</li><li>Hitung V_T = 8,6173 × 10⁻⁵ · T_K (dalam volt).</li><li>Hitung kemiringan dekade ΔV_10 = 2,3026 · n · V_T untuk memprediksi perubahan tegangan tiap kelipatan arus 10×.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada T = 100 °C (373,15 K), V_T = 8,6173 × 10⁻⁵ × 373,15 ≈ 32,16 mV. Untuk n = 1,5, perubahan tegangan untuk menaikkan arus 10× adalah ΔV_10 = 2,3026 × 1,5 × 0,03216 ≈ 111 mV. Latihan: Hitung V_T pada suhu kerja −40 °C (233,15 K). [Jawaban: V_T ≈ 20,09 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fluktuasi panas lokal transien akibat pulsa arus pendek berdurasi nanodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada analisis suhu Bab 4 dan parameter TNOM SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai tetap 26 mV untuk perhitungan pada suhu sambungan tinggi 125 °C atau ekstrem −40 °C.</p>

  </details>

  <details>
  <summary><h3>C. Arus Saturasi Balik (I_s) dan Ketergantungan Geometri Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas arus bocor permukaan akibat kontaminasi paket epoksi yang di luar fisika bulk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan parameter I_s dengan luas penampang sambungan, <em>doping</em>, panjang difusi, dan suhu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>I_s sebanding dengan luas area sambungan A dan kuadrat konsentrasi intrinsik n_i².</li>
<li>Dioda daya (1N4007) memiliki area sambungan jauh lebih besar dibanding dioda sinyal (1N4148), sehingga I_s jauh lebih besar.</li>
<li>Rumus konseptual: I_s = q A n_i² (D_p / (L_p N_D) + D_n / (L_n N_A)).</li>
<li>Implikasi praktis: untuk arus I_D yang sama, dioda berarea besar memiliki tegangan maju V_F sedikit lebih rendah (di luar drop I_D·R_s).</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus saturasi balik (I_s) adalah skala arus fundamental dioda yang merepresentasikan laju aliran pembawa minoritas termal melintasi sambungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur pasangan (V_D, I_D) pada daerah arus menengah (bebas pengaruh R_s dan arus rekombinasi rendah).</li><li>Hitung I_s = I_D / exp(V_D / (n · V_T)) pada suhu referensi diketahui.</li><li>Untuk membandingkan dua dioda dengan area berbeda, gunakan faktor skala AREA proporsional terhadap I_s.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dioda identik memiliki n = 1, V_T = 25,85 mV. Dioda A memiliki I_s = 10⁻¹³ A, sedangkan Dioda B memiliki area 10× lebih besar (I_s = 10⁻¹² A). Pada I_D = 1 mA, V_DA = 0,02585·ln(10¹⁰) = 0,595 V dan V_DB = 0,02585·ln(10⁹) = 0,536 V (turun ~59,5 mV). Latihan: Jika area dinaikkan 4×, berapa penurunan V_D pada arus tetap (n=1, 300 K)? [Jawaban: ΔV = 0,02585 × ln(4) ≈ 35,8 mV].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus bocor permukaan akibat kontaminasi paket epoksi yang di luar fisika bulk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi parameter IS dan faktor AREA dalam model SPICE Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap I_s selalu sama dengan arus bocor I_R pada <em>datasheet</em> (I_R pada bias balik besar turut memuat arus generasi dan kebocoran permukaan).</p>

  </details>

  <details>
  <summary><h3>D. Faktor Idealitas (n) antara Difusi dan Rekombinasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model dua-dioda rekombinasi terpisah untuk sel surya efisiensi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kondisi kerja n = 1 (difusi murni) dan n ≈ 2 (rekombinasi ruang muatan) pada dioda PN nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>n = 1 berlaku bila arus didominasi oleh difusi pembawa minoritas di daerah netral.</li>
<li>n ≈ 2 muncul bila rekombinasi elektron-lubang di dalam daerah deplesi (space-charge layer) mendominasi, terutama pada bias maju rendah.</li>
<li>Pada dioda silikon praktis (1N4148, 1N4007), nilai n efektif umumnya berada pada rentang 1,2–2,0.</li>
<li>Pada bias sangat tinggi, drop resistansi seri R_s membuat kurva ln(I)–V melengkung datar sehingga n semu tampak membesar.</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor idealitas (emission coefficient, n) adalah konstanta tak berdimensi (umumnya 1–2) yang mengoreksi kemiringan kurva eksponensial I–V dioda nyata terhadap model ideal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Plot ln(I_D) terhadap V_D dan pilih wilayah linier (biasanya 10 µA–10 mA untuk dioda sinyal).</li><li>Hitung gradien m = [ln(I₂) − ln(I₁)] / (V₂ − V₁) pada suhu tetap.</li><li>Ekstrak faktor idealitas: n = 1 / (m · V_T).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran dioda pada 300 K (V_T = 25,85 mV) memberikan I₁ = 0,1 mA pada V₁ = 0,50 V dan I₂ = 1,0 mA pada V₂ = 0,60 V. Gradien m = ln(10)/0,10 = 23,03 V⁻¹. Maka n = 1 / (23,03 × 0,02585) ≈ 1,68. Latihan: Jika ΔV untuk 1 dekade arus adalah 90 mV pada 300 K, berapa nilai n? [Jawaban: n = 0,090 / (2,3026 × 0,02585) ≈ 1,51].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model dua-dioda rekombinasi terpisah untuk sel surya efisiensi tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kemiringan kurva pada Bab 3 serta parameter N dan NR pada SPICE Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik data arus sangat tinggi yang terdistorsi oleh resistansi seri R_s saat mengekstrak n.</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi Eksperimental I_s, n, dan R_s dari Data I–V</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas ekstraksi parameter kapasitansi AC menggunakan LCR meter (dibahas pada Bab 8).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur terukur untuk mengekstrak tiga parameter DC utama dioda dari serangkaian data laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kebutuhan data minimum: 6–10 pasangan (V_D, I_D) mencakup 3–4 dekade arus.</li>
<li>Tahap linier semilog: ekstraksi n dari kemiringan dan I_s dari titik potong sumbu arus pada V_D = 0.</li>
<li>Tahap arus tinggi: ekstraksi resistansi seri R_s dari selisih tegangan ΔV terhadap proyeksi kurva eksponensial murni.</li>
<li>Evaluasi galat residual (RMS error) antara hasil ukur dan model Shockley + R_s.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regresi semilog ln(I_D) vs V_D melinierkan hubungan eksponensial sehingga parameter n dan I_s dapat dihitung langsung secara analitik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur V_D dan I_D menggunakan mode pulsa pendek untuk mencegah pemanasan sendiri (self-heating) pada arus besar.</li><li>Lakukan regresi linier ln(I_D) = ln(I_s) + V_D/(nV_T) pada rentang arus menengah untuk memperoleh n dan I_s.</li><li>Pada arus tinggi I_hi, hitung deviasi tegangan ΔV_s = V_ukur − nV_T·ln(I_hi/I_s) lalu peroleh R_s = ΔV_s / I_hi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil fit arus menengah memberi n = 1,7 dan I_s = 2 × 10⁻¹⁰ A pada 300 K (V_T = 25,85 mV). Pada I_hi = 100 mA, proyeksi ideal adalah V_id = 1,7×0,02585×ln(0,1/2×10⁻¹⁰) = 0,880 V. Jika V_ukur = 0,980 V, maka R_s = (0,980 − 0,880)/0,1 = 1,0 Ω. Latihan: Mengapa pengukuran arus 1 A pada dioda sebaiknya memakai pulsa 300 µs (siklus kerja 1%) seperti pada <em>datasheet</em> 1N4007? [Jawaban: membatasi kenaikan suhu sambungan ΔT_j agar parameter isothermal tetap valid].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi parameter kapasitansi AC menggunakan LCR meter (dibahas pada Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Shockley Bab 2 langsung dengan parameter model SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrak I_s dari grafik linier biasa tanpa transformasi logaritmik sehingga galat numerik membesar tajam.</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: Daerah Bias Maju (Forward Bias) dan Kurva I-V</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perilaku fisik dan elektrik sambungan PN saat anoda lebih positif terhadap katoda, termasuk tegangan lutut V_F, batas arus kontinu I_F(AV), dan kemampuan lonjakan I_FSM.</p>


  <details>
  <summary><h3>A. Mekanisme Penyempitan Daerah Deplesi dan Injeksi Pembawa</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas fenomena modulasinya di atas ambang V_bi (injeksi tingkat tinggi ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana tegangan maju menurunkan tinggi penghalang potensial dan memicu arus difusi besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan eksternal V_D &gt; 0 melawan medan listrik internal sehingga penghalang turun menjadi V_bi − V_D.</li>
<li>Lebar daerah deplesi menyempit proporsional terhadap √(V_bi − V_D).</li>
<li>Injeksi eksponensial pembawa minoritas melewati batas deplesi diikuti difusi dan rekombinasi di daerah netral.</li>
<li>Dominasi arus konduksi pembawa mayoritas di ujung kontak logam untuk memasok proses injeksi secara kontinu.</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias maju (<em>forward bias</em>) terjadi ketika potensial anoda melebihi katoda (V_AK &gt; 0), menurunkan penghalang potensial dan mengizinkan arus besar mengalir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan beda potensial efektif pada sambungan: V_eff = V_bi − V_D (untuk V_D &lt; V_bi).</li><li>Hitung rasio penyempitan deplesi: W(V_D) / W₀ = √(1 − V_D / V_bi).</li><li>Evaluasi apakah arus eksternal telah dibatasi resistor seri agar tidak melampaui rating I_F dioda.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika V_bi = 0,75 V dan bias maju V_D = 0,5625 V, maka 1 − V_D/V_bi = 0,25 sehingga lebar deplesi menyusut menjadi √0,25 = 0,5× (setengah dari lebar nol-bias). Latihan: Pada kondisi V_D = 0,48 V dan V_bi = 0,75 V, berapa rasio W/W₀? [Jawaban: √(1 − 0,64) = √0,36 = 0,6×].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena modulasinya di atas ambang V_bi (injeksi tingkat tinggi ekstrem).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi dasar pemahaman arus maju sebelum membahas kurva V_F praktis di Subbab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penghalang potensial benar-benar hilang seketika pada V_D tepat 0,7 V seperti sakelar mekanik.</p>

  </details>

  <details>
  <summary><h3>B. Tegangan Lutut (Knee Voltage, V_F) dan Skala Logaritmik Kurva I–V</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup perbandingan V_F dengan dioda Schottky (luar cakupan buku).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna praktis V_F pada <em>datasheet</em> terhadap rentang arus operasi yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_F bukan ambang keras (hard threshold), melainkan titik pada kurva eksponensial tempat arus menjadi signifikan terhadap skala aplikasi.</li>
<li>Pada 1N4148: V_F maks 1,0 V pada I_F = 10 mA (khas ~0,72 V).</li>
<li>Pada 1N4007: V_F maks 1,1 V pada I_F = 1,0 A (khas ~0,93 V pada 1 A, ~0,7 V pada beberapa mA).</li>
<li>Keuntungan membandingkan kurva V_F pada grafik semilog <em>datasheet</em> terhadap spesifikasi batas maksimum.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan maju (V_F) adalah jatuh tegangan dioda antara anoda dan katoda saat mengalirkan arus maju I_F tertentu pada suhu referensi T_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai arus kerja I_F nyata dalam rangkaian Anda terlebih dahulu.</li><li>Cari nilai V_F khas maupun maksimum pada titik arus tersebut di grafik I_F–V_F <em>datasheet</em> (bukan selalu memakai 0,7 V).</li><li>Hitung jatuh daya disipasi maju: P_F = V_F · I_F untuk evaluasi termal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian memakai 1N4007 pada I_F = 1,0 A terus-menerus. Dengan memakai angka <em>datasheet</em> V_F(maks) = 1,1 V (bukan tebakan 0,7 V), disipasi daya terburuk adalah P_F = 1,1 V × 1,0 A = 1,1 W (57% lebih tinggi daripada taksiran 0,7 W). Latihan: Jika arus sinyal hanya 1 mA pada 1N4148 dengan V_F ≈ 0,62 V, berapa P_F? [Jawaban: 0,62 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan V_F dengan dioda Schottky (luar cakupan buku).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk perhitungan rugi daya penyearah di Bab 10–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai tetap V_F = 0,7 V saat menghitung rugi daya penyearah arus 1 A atau lebih.</p>

  </details>

  <details>
  <summary><h3>C. Batas Arus Maju Kontinu (I_F(AV)) dan Arus Lonjakan (I_FSM)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas koordinasi sekering cepat (fast-blow semiconductor fuse) sistem tegangan menengah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rating arus rata-rata kontinu dengan kemampuan menahan lonjakan arus non-berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>I_F(AV): arus rata-rata maksimum jangka panjang (1N4007: 1,0 A pada T_A = 75 °C dengan panjang kaki 9,5 mm).</li>
<li>I_FSM: arus puncak lonjakan non-berulang 8,3 ms setengah siklus sinus 60 Hz (1N4007: 30 A).</li>
<li>Rasio I²t (energy withstand) sebagai batas peleburan kawat ikat/chip silikon selama lonjakan singkat.</li>
<li>Perbedaan rating dioda sinyal 1N4148: I_F kontinu 200 mA (batas absolut 300 mA pada beberapa varian) dan daya 500 mW.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_FSM adalah puncak arus lonjakan non-berulang berdurasi satu setengah siklus gelombang sinus jala-jala yang dapat ditahan dioda tanpa kerusakan permanen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan arus beban rata-rata I_dc berada di bawah kurva <em>derating</em> I_F(AV) pada suhu ruang aktual.</li><li>Periksa arus pengisian awal kapasitor (inrush current) terhadap batas I_FSM <em>datasheet</em>.</li><li>Sisakan faktor keamanan (umumnya ≥2× terhadap I_FSM) untuk lonjakan berulang saat alat sering dinyalakan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor filter 470 µF diisi melalui 1N4007 dari puncak 17 V dengan resistansi total belitan + ESR = 1,0 Ω. Arus puncak awal sesaat ≈ (17 − 1,0)/1,0 = 16 A, masih di bawah batas I_FSM 30 A (8,3 ms). Latihan: Jika resistansi seri hanya 0,4 Ω, apakah aman tanpa thermistor NTC/resistor pembatas? [Jawaban: I_puncak ≈ 40 A &gt; 30 A — tidak aman, butuh pembatas inrush].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koordinasi sekering cepat (fast-blow semiconductor fuse) sistem tegangan menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat pemilihan komponen pada Bab 12 (filter kapasitor) dan Bab 16 (studi kasus catu daya).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dioda berating 1 A kontinu mampu dilewati 10 A secara periodik tiap siklus hanya karena I_FSM = 30 A.</p>

  </details>

  <details>
  <summary><h3>D. Disipasi Daya Rata-Rata dan Faktor Bentuk Arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis rugi <em>switching</em> frekuensi tinggi yang dibahas tersendiri di Bab 9.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya rata-rata dioda dengan benar ketika arus berbentuk pulsa (seperti pada penyearah berkapasitor).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus umum: P_D = (1/T) ∫ v_D(t) · i_D(t) dt ≈ V_0 · I_F(AV) + r_d · I_F(RMS)².</li>
<li>Pentingnya membedakan I_F(AV) dan I_F(RMS) karena rasio puncak-ke-rata-rata tinggi memperbesar suku r_d · I_RMS².</li>
<li>Faktor bentuk (form factor) F = I_RMS / I_AV membesar ketika sudut konduksi mengecil.</li>
<li>Estimasi rugi daya konservatif memakai nilai V_F pada arus puncak saat tidak tersedia data r_d.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya disipasi rata-rata dioda (P_D) adalah hasil integral waktu perkalian tegangan jatuh dan arus sesaat selama satu periode penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi parameter model linear sepotong-sepotong V_0 dan r_d dari kurva I–V <em>datasheet</em>.</li><li>Hitung atau ukur I_F(AV) dan I_F(RMS) sesuai bentuk gelombang aktual.</li><li>Jumlahkan rugi konduksi konstan dan resistif: P_D = V_0 · I_F(AV) + r_d · I_F(RMS)².</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda memiliki V_0 = 0,75 V dan r_d = 0,15 Ω. Pada arus DC rata 1 A, P_D = 0,75(1) + 0,15(1²) = 0,90 W. Namun pada pulsa sempit dengan I_AV = 1 A dan I_RMS = 2,0 A, P_D = 0,75(1) + 0,15(4) = 1,35 W (+50%). Latihan: Jika I_AV = 0,5 A dan I_RMS = 1,0 A untuk dioda yang sama, berapa P_D? [Jawaban: 0,375 + 0,15 = 0,525 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis rugi <em>switching</em> frekuensi tinggi yang dibahas tersendiri di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan perhitungan suhu sambungan T_j di Bab 4 dan studi kasus Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung daya pulsa penyearah hanya dengan V_F × I_AV tanpa memperhitungkan lonjakan I_RMS² · r_d.</p>

  </details>

  <details>
  <summary><h3>E. Pembatasan Arus dengan Resistor Seri dan Titik Kerja Bias Maju</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian sumber arus aktif berbasis transistor/op-amp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai dan daya resistor pembatas agar dioda bekerja aman pada arus sasaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Hukum tegangan Kirchhoff (KVL) pada untai sumber–resistor–dioda: V_S = I_D · R + V_D.</li>
<li>Perhitungan resistor nominal R = (V_S − V_F) / I_F dan pemilihan nilai seri standar E12/E24.</li>
<li>Sensitivitas arus terhadap perubahan V_S bila V_S mendekati V_F (sebaiknya V_S &gt;&gt; V_F agar arus stabil).</li>
<li>Perhitungan disipasi daya resistor P_R = I_F² · R dengan margin minimal 2×.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik kerja quiescent (Q-point) adalah pasangan nilai (V_DQ, I_DQ) tempat kurva karakteristik dioda berpotongan dengan garis beban untai luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tulis persamaan garis beban: I_D = (V_S − V_D) / R.</li><li>Tentukan nilai V_F dari <em>datasheet</em> pada perkiraan arus target I_F.</li><li>Hitung R = (V_S − V_F) / I_F, bulatkan ke nilai E24, lalu verifikasi daya resistor P_R = I_F² · R.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber 5,0 V memberi arus 15 mA ke dioda sinyal Si (V_F ≈ 0,72 V). R = (5,0 − 0,72) / 0,015 = 285,3 Ω; pilih seri E24 300 Ω. Arus aktual ≈ 4,28 / 300 = 14,3 mA dan P_R = (0,0143)² × 300 ≈ 0,061 W (cukup resistor 0,25 W). Latihan: Jika V_S turun menjadi 1,0 V dengan R yang sama, berapa persen penurunan arus? [Jawaban: I ≈ (1,0 − 0,7)/300 = 1,0 mA, turun sekitar 93%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian sumber arus aktif berbasis transistor/op-amp.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke metode iterasi Shockley dan garis beban grafis di Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dioda langsung ke sumber tegangan rendah (misalnya 3 V atau 5 V) tanpa resistor pembatas arus.</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Pengaruh Suhu terhadap Karakteristik Dioda PN</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku termal sambungan PN, meliputi penurunan V_F terhadap suhu, pertumbuhan eksponensial I_s, pemanfaatan dioda sebagai sensor suhu, dan perhitungan <em>derating</em> daya.</p>


  <details>
  <summary><h3>A. Koefisien Suhu Negatif pada Tegangan Maju (dV_F/dT)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas koefisien suhu Zener/avalanche (bias balik dibahas pada Bab 6).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran tegangan maju dioda terhadap perubahan suhu sambungan pada arus konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada arus konstan I_D, tegangan maju silikon turun kira-kira −1,8 hingga −2,2 mV/°C (tipikal −2 mV/°C).</li>
<li>Penyebab fisis: pertumbuhan cepat I_s(T) akibat n_i²(T) jauh mengalahkan kenaikan linier V_T(T).</li>
<li>Implikasi desain: pada V_D tetap, arus maju naik tajam saat komponen memanas.</li>
<li>Penerapan kompensasi termal pada bias penguat kelas AB atau rangkaian referensi tegangan.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien suhu tegangan maju (dV_F/dT) menyatakan laju perubahan jatuh tegangan dioda per derajat perubahan suhu pada arus maju tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan beda suhu sambungan ΔT = T₂ − T₁.</li><li>Kalikan dengan koefisien suhu khas silikon: ΔV_F ≈ (−2,0 mV/°C) · ΔT.</li><li>Jumlahkan dengan tegangan awal pada T₁: V_F(T₂) = V_F(T₁) + ΔV_F.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah dioda sinyal memiliki V_F = 0,700 V pada 25 °C (I_F = 1 mA). Jika suhu naik menjadi 85 °C (ΔT = +60 °C), maka ΔV_F ≈ −0,002 × 60 = −0,120 V sehingga V_F(85 °C) ≈ 0,580 V. Latihan: Berapa perkiraan V_F pada −25 °C? [Jawaban: ΔT = −50 °C, V_F ≈ 0,700 + 0,100 = 0,800 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien suhu Zener/avalanche (bias balik dibahas pada Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan prinsip kerja sensor suhu dioda (Subbab 4.C) dan risiko <em>thermal runaway</em> (Subbab 4.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V_F dioda tetap 0,7 V pada rentang suhu industri −40 °C hingga +125 °C.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan Eksponensial Arus Saturasi I_s(T)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas arus bocor foton akibat cahaya ambient pada kemasan kaca bening.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan kenaikan drastis arus saturasi balik seiring naiknya suhu menggunakan parameter E_g dan XTI.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model suhu SPICE: I_s(T) = I_s(T₀) · (T/T₀)^(XTI/N) · exp[(E_g / (N·V_T)) · (1 − T₀/T)].</li>
<li>Aturan praktis silikon: I_s berlipat ganda kira-kira setiap kenaikan suhu 5–7 °C (secara konservatif arus bocor balik praktis digandakan tiap 10 °C).</li>
<li>Perbandingan <em>datasheet</em> 1N4007: I_R maks 5,0 µA pada 25 °C melompat menjadi 50 µA pada 125 °C (10× lipat).</li>
<li>Dampak langsung pada rangkaian impedansi tinggi atau catu daya baterai berarus bocor rendah.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>I_s(T) tumbuh secara eksponensial terhadap suhu karena konsentrasi pembawa intrinsik n_i² berbanding lurus dengan exp(−E_g/kT).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil data I_R pada 25 °C dan suhu tinggi dari <em>datasheet</em> (misalnya 125 °C pada 1N4007).</li><li>Untuk estimasi cepat pada rentang moderat, terapkan aturan penggandaan I_s setiap kenaikan 10 °C.</li><li>Untuk simulasi presisi, gunakan parameter EG = 1,11 eV dan XTI = 3,0 di SPICE.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Datasheet</em> 1N4007 mencantumkan I_R(maks) = 5,0 µA pada T_A = 25 °C dan 50 µA pada T_A = 125 °C (pada tegangan blok maksimum). Rasio kenaikan adalah 10× dalam ΔT = 100 °C. Latihan: Bila arus bocor dioda sinyal pada 25 °C adalah 25 nA dan diperkirakan naik 2× tiap 10 °C, taksir arus bocor pada 75 °C. [Jawaban: ΔT = 50 °C → 2⁵ = 32× → ≈ 800 nA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arus bocor foton akibat cahaya ambient pada kemasan kaca bening.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke analisis bias balik Bab 5 dan parameter XTI di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai arus bocor 25 °C untuk mengevaluasi kehilangan daya siaga (standby) di dalam kabin tertutup 85 °C.</p>

  </details>

  <details>
  <summary><h3>C. Dioda PN sebagai Sensor Suhu Linier</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain IC bandgap referensi presisi tinggi multi-transistor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pengukuran suhu sederhana memanfaatkan kelinieran V_F(T) saat dioda dialiri arus eksitasi konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Syarat utama: arus bias maju konstan dan cukup kecil (misalnya 10–100 µA) agar efek pemanasan sendiri I_F·V_F dapat diabaikan.</li>
<li>Rasio sinyal-terhadap-derau: perubahan −2 mV/°C memerlukan penguatan atau ADC resolusi memadai.</li>
<li>Kalibrasi dua titik untuk menyingkirkan variasi produksi nilai I_s antar-komponen.</li>
<li>Keunggulan metode selisih tegangan ΔV_F pada dua arus berbeda (basis sensor suhu ΔV_BE bandgap).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor suhu dioda memanfaatkan hubungan hampir linier antara jatuh tegangan maju V_F dan suhu mutlak T ketika arus I_F dijaga konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rancang sumber arus konstan kecil (misalnya I_F = 100 µA) untuk meminimalkan disipasi daya (&lt;0,1 mW).</li><li>Kalibrasi tegangan referensi V_F1 pada suhu diketahui T₁ dan kemiringan S (≈ −2,0 mV/°C) pada suhu kedua T₂.</li><li>Hitung suhu terukur: T = T₁ + (V_F(T) − V_F1) / S.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N4148 diberi arus konstan 100 µA; hasil kalibrasi memberikan V_F = 0,610 V pada 25 °C dan S = −2,05 mV/°C. Jika tegangan terukur turun ke 0,528 V, maka T = 25 + (0,528 − 0,610)/(−0,00205) = 25 + 40 = 65 °C. Latihan: Mengapa arus 10 mA buruk untuk sensor suhu presisi? [Jawaban: daya ~7 mW memicu pemanasan sendiri ~2 °C di dalam paket DO-35].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain IC bandgap referensi presisi tinggi multi-transistor.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan karakteristik koefisien suhu dari Subbab 4.A pada instrumen ukur praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca suhu dari dua dioda berbeda tipe tanpa mengkalibrasi ulang offset V_F awal masing-masing.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya Thermal Runaway pada Dioda Paralel</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pendingin cair atau perakitan paralel modul IGBT tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis mengapa menyambungkan dioda PN secara paralel tanpa resistor penyeimbang memicu ketidakseimbangan arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada dua dioda paralel langsung, dioda dengan V_F sedikit lebih rendah menarik arus lebih besar.</li>
<li>Arus lebih besar menaikkan suhu T_j dioda tersebut, menurunkan V_F-nya makin jauh (−2 mV/°C).</li>
<li>Umpan balik positif termal menyebabkan hampir seluruh arus berpindah ke satu dioda hingga melampaui batas T_j.</li>
<li>Mitigasi: gunakan satu dioda berating cukup besar atau pasang resistor ballast seri kecil di tiap cabang.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Thermal runaway</em> adalah fenomena umpan balik positif termal ketika kenaikan suhu meningkatkan arus dan disipasi daya melampaui kemampuan pelepasan panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hindari pemasangan paralel langsung dua dioda PN dengan toleransi V_F berbeda.</li><li>Jika paralel tak terhindarkan, tambahkan resistor ballast seri R_b sehingga drop I_b·R_b jauh melebihi selisih ΔV_F termal.</li><li>Verifikasi disipasi daya masing-masing cabang saat terjadi selisih ΔV_F terburuk (misalnya 0,1 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua dioda identik dihubungkan paralel dengan target masing-masing 0,5 A, tetapi D1 lebih panas 20 °C (V_F lebih rendah 40 mV). Dengan resistor ballast R_b = 0,22 Ω per cabang, ketidakseimbangan arus ΔI ≈ ΔV_F / (2R_b) ≈ 0,04 / 0,44 ≈ 0,09 A (masih aman). Tanpa R_b, selisih kecil dapat memicu arus penuh jatuh ke D1. Latihan: Berapa rugi daya tambahan pada tiap resistor 0,22 Ω saat dialiri 0,5 A? [Jawaban: P = 0,5² × 0,22 = 0,055 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendingin cair atau perakitan paralel modul IGBT tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat pada Bab 11–12 untuk memilih 1N5408 (3 A) dibanding memaralel tiga 1N4007.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaralel dua dioda 1 A langsung dengan harapan otomatis berbagi rata menjadi dioda 2 A.</p>

  </details>

  <details>
  <summary><h3>E. Resistansi Termal (R_θJA) dan Kurva Derating Arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas impedansi termal transien Z_θJC pada pulsa mikrodetik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu sambungan T_j dari disipasi daya dan menentukan arus maksimum yang diizinkan pada suhu ruang tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model termal tunak: T_j = T_A + P_D · R_θJA (analogi hukum Ohm termal).</li>
<li>Parameter <em>datasheet</em> 1N4007: R_θJA = 50 °C/W dan R_θJL = 25 °C/W (panjang kaki 9,5 mm pada PCB).</li>
<li>Parameter <em>datasheet</em> BZX55 (DO-35): R_θJA = 300 K/W, P_tot maks 500 mW pada 25 °C, T_j maks 175 °C.</li>
<li>Kurva <em>derating</em> daya linier: menurun menuju nol ketika T_A mencapai T_j(maks).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal sambungan-ke-lingkungan (R_θJA, dalam °C/W atau K/W) menyatakan kenaikan suhu chip silikon per watt daya yang didisipasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai T_j(maks) dan R_θJA dari <em>datasheet</em> sesuai kondisi pemasangan PCB aktual.</li><li>Hitung daya maksimum yang diizinkan pada suhu ruang T_A: P_max(T_A) = (T_j,max − T_A) / R_θJA.</li><li>Bandingkan dengan daya aktual P_D; sisakan margin suhu sambungan minimal 25–30 °C di bawah T_j(maks).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda 1N4007 (R_θJA = 50 °C/W, T_j,max = 150 °C) beroperasi di dalam kotak tertutup bersuhu T_A = 65 °C dengan P_D = 1,0 W. Suhu sambungan diperkirakan T_j = 65 + (1,0 × 50) = 115 °C (margin 35 °C, aman). Latihan: Berapa P_max absolut dioda Zener BZX55 (R_θJA = 300 K/W, T_j,max = 175 °C) pada T_A = 75 °C? [Jawaban: (175 − 75) / 300 = 0,333 W atau 333 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas impedansi termal transien Z_θJC pada pulsa mikrodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam audit desain Bab 16 dan daftar periksa keandalan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan dioda BZX55 pada daya penuh 500 mW di suhu ruang 85 °C tanpa membaca kurva <em>derating</em>.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Daerah Bias Balik (Reverse Bias) dan Arus Bocor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan kondisi saat katoda lebih positif dari anoda, pertumbuhan lebar deplesi, komponen arus bocor balik, serta batas tegangan blok maksimum V_RRM.</p>


  <details>
  <summary><h3>A. Pelebaran Daerah Deplesi dan Medan Listrik Balik</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas struktur cincin pelindung (guard ring) silikon tegangan tinggi di atas 10 kV.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak tegangan balik V_R terhadap lebar zona pengosongan dan kekuatan medan listrik puncak di sambungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Bias balik (V_D = −V_R) memperkuat medan listrik internal sehingga penghalang total menjadi V_bi + V_R.</li>
<li>Lebar deplesi bertambah: W = √[(2ε_s/q)(1/N_A + 1/N_D)(V_bi + V_R)].</li>
<li>Medan listrik puncak di antarmuka: E_max = 2(V_bi + V_R) / W.</li>
<li>Risiko tembus dielektrik ketika E_max melampaui medan kritis silikon (~3 × 10⁵ V/cm pada <em>doping</em> sedang).</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias balik (<em>reverse bias</em>) terjadi saat potensial katoda lebih tinggi daripada anoda (V_K &gt; V_A), memperlebar daerah deplesi dan menghalangi arus mayoritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Substitusikan magnitudo tegangan balik V_R ke persamaan lebar deplesi W(V_R).</li><li>Hitung medan listrik puncak di bidang sambungan: E_max = 2(V_bi + V_R) / W.</li><li>Bandingkan E_max terhadap ambang breakdown silikon untuk memastikan margin keselamatan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah sambungan PN dengan V_bi = 0,7 V dan lebar nol-bias W₀ = 0,5 µm diberi bias balik V_R = 13,3 V. Rasio W/W₀ = √((0,7 + 13,3)/0,7) = √20 ≈ 4,47, sehingga W ≈ 2,24 µm. Medan puncak E_max = 2(14) / (2,24 × 10⁻⁴ cm) ≈ 1,25 × 10⁵ V/cm. Latihan: Bila V_R dinaikkan 4× lipat, kira-kira berapa kali lebar deplesi bertambah? [Jawaban: sekitar 2× lipat karena proporsional √V_R].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur cincin pelindung (guard ring) silikon tegangan tinggi di atas 10 kV.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi mekanisme Zener/Avalanche di Bab 6 dan kapasitansi C_j di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus balik mutlak nol karena deplesi melebar (padahal pembawa generasi termal tetap ditarik medan).</p>

  </details>

  <details>
  <summary><h3>B. Komponen Arus Bocor Balik: Difusi, Generasi, dan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas teknik pengujian kebocoran permukaan dengan *guard trace* PCB femtoampere.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab fisis mengapa arus bocor balik nyata jauh melampaui prediksi I_s Shockley ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus difusi (I_s): hampir konstan terhadap tegangan balik V_R &gt; 4V_T.</li>
<li>Arus generasi ruang muatan (I_gen): sebanding dengan lebar deplesi W, sehingga bertambah lambat ~√V_R.</li>
<li>Arus bocor permukaan (I_surf): dipengaruhi kebersihan pasivasi kaca/epoksi dan kelembapan lingkungan.</li>
<li>Total arus bocor nyata: I_R ≈ I_s + I_gen(V_R) + I_surf(V_R).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor balik (I_R) adalah arus kecil yang tetap mengalir dari katoda ke anoda selama dioda diberi bias balik di bawah tegangan tembus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi spesifikasi I_R pada <em>datasheet</em> pada tegangan uji dan suhu spesifik (misal 25 °C vs 125 °C).</li><li>Hitung jatuh tegangan parasitik akibat arus bocor pada resistor impedansi tinggi: ΔV = I_R · R_load.</li><li>Pilih dioda berkebocoran sangat rendah bila node rangkaian sensitif (misalnya sampel-tahan/ADC).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 1N4007 dipakai melindungi input sensor berimpedansi 1 MΩ. Pada 25 °C (I_R maks 5 µA), potensi galat tegangan bisa mencapai 5 µA × 1 MΩ = 5 V bila tegangan balik penuh tercapai — tidak dapat diterima. Mengganti ke 1N4148 (I_R maks 25 nA pada 20 V) memangkas galat maksimum menjadi 25 mV. Latihan: Berapa disipasi daya bocor 1N4007 pada 1000 V DC dan I_R = 5 µA (25 °C)? [Jawaban: 1000 × 5×10⁻⁶ = 5 mW].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengujian kebocoran permukaan dengan *guard trace* PCB femtoampere.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih antara parameter I_s Bab 2 dan nilai I_R pada <em>datasheet</em> komersial.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih dioda penyearah 1N4007 untuk proteksi input op-amp berimpedansi megaohm pada suhu tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan I_R terhadap Tegangan dan Suhu</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas standar kualifikasi HTGB/HTRB pabrik semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pengaruh gabungan kenaikan suhu dan tegangan balik terhadap rugi siaga sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada 1N4148 (20 V): I_R meningkat dari orde nA (25 °C) ke puluhan µA pada suhu sambungan tinggi.</li>
<li>Rugi daya bias balik P_R = V_R · I_R umumnya kecil pada 25 °C tetapi membesar pesat mendekati T_j(maks).</li>
<li>Risiko efek umpan balik termal pada dioda tegangan sangat tinggi bila I_R(T) tak terkendali.</li>
<li>Aturan baca kurva <em>datasheet</em>: selalu baca grafik I_R vs T_j pada persentase V_RRM operasional.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya bocor balik (P_R = V_R · I_R) meningkat cepat seiring suhu karena eksponensialnya laju generasi termal pembawa muatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan balik puncak V_R yang dialami dioda selama operasi normal.</li><li>Baca nilai I_R(maks) pada suhu operasi maksimum dari tabel atau grafik <em>datasheet</em>.</li><li>Hitung P_R = V_R · I_R dan tambahkan ke total anggaran daya P_D untuk verifikasi T_j.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 125 °C, 1N4007 memiliki I_R(maks) = 50 µA. Apabila memblokir tegangan DC 800 V, disipasi balik adalah P_R = 800 × 50×10⁻⁶ = 0,04 W (40 mW), menyebabkan kenaikan suhu sendiri 40 mW × 50 °C/W = 2 °C. Latihan: Mengapa dioda harus tetap diberi <em>derating</em> tegangan di suhu sangat tinggi? [Jawaban: menjaga stabilitas margin breakdown serta membatasi arus bocor termal].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar kualifikasi HTGB/HTRB pabrik semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis termal Bab 4 dan keandalan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan P_R pada aplikasi tegangan blok mendekati 1000 V di suhu ruang tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Batas Tegangan Balik Puncak Berulang (V_RRM) dan Margin Derating</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas standar koordinasi isolasi IEC tegangan tinggi (&gt;1 kV).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih rating tegangan blok dioda yang tepat untuk sistem AC, DC, dan beban induktif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Seri 1N4001–1N4007 memiliki rentang V_RRM bertingkat: 50 V, 100 V, 200 V, 400 V, 600 V, 800 V, hingga 1000 V.</li>
<li>Perbedaan V_RRM (puncak berulang), V_RMS (tegangan AC RMS maksimum), dan V_DC (tegangan blok DC).</li>
<li>Aturan <em>derating</em> industri: operasikan V_R(puncak) aktual maksimal pada 50–80% dari rating V_RRM <em>datasheet</em>.</li>
<li>Antisipasi lonjakan transien jala-jala atau kumparan induktif di atas tegangan nominal.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_RRM (Maximum Repetitive Peak Reverse Voltage) adalah tegangan balik puncak maksimum yang aman diterapkan secara berulang pada setiap siklus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan balik puncak terburuk (misalnya V_p = √2 · V_RMS,max untuk penyearah).</li><li>Tambahkan margin transien/<em>derating</em> (kalikan minimal 1,5× hingga 2×).</li><li>Pilih seri dioda dengan V_RRM ≥ hasil perhitungan margin tersebut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyearah gelombang penuh center-tap diberi tegangan AC sekunder 24 V–0–24 V RMS (+10% toleransi jala-jala → 26,4 V). Tegangan puncak per sisi V_p = √2 × 26,4 = 37,3 V. Karena PIV center-tap = 2·V_p = 74,7 V, 1N4001 (50 V) pasti rusak; dengan margin 2× (149 V), pilih minimal 1N4003 (200 V) atau 1N4007 (1000 V). Latihan: Berapa V_RRM minimum dengan margin 1,5× untuk jembatan Graetz pada 120 V RMS? [Jawaban: V_p = 170 V; ×1,5 = 255 V → pilih minimal 1N4004 (400 V)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar koordinasi isolasi IEC tegangan tinggi (&gt;1 kV).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pemilihan komponen di Bab 10, Bab 11, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan tegangan AC RMS langsung dengan rating V_RRM tanpa mengalikan √2 (faktor puncak 1,414).</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran Karakteristik Bias Balik secara Aman di Meja Kerja</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pengujian hi-pot pabrik ribuan volt pada lini perakitan massal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur pengujian arus bocor dan tegangan tahan balik tanpa merusak alat ukur maupun dioda.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan resistor pembatas seri besar (misalnya 100 kΩ–1 MΩ) saat menaikkan tegangan balik mendekati batas.</li>
<li>Multimeter digital standar memiliki resistansi input 10 MΩ yang dapat menandingi resistansi bocor dioda.</li>
<li>Alat khusus: Source-Measure Unit (SMU) atau curve tracer untuk membaca arus nA–µA pada tegangan tinggi.</li>
<li>Prosedur keselamatan tegangan tinggi DC di atas 60 V.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran arus bocor balik memerlukan instrumen berimpedansi sesuai dan pembatas arus eksternal agar tidak terjadi kegagalan termal saat uji batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang resistor proteksi seri R_prot di antara sumber tegangan balik terbatas dan katoda dioda.</li><li>Naikkan tegangan sumber bertahap sambil memantau arus seri menggunakan amperemeter resolusi µA/nA.</li><li>Hentikan uji segera bila arus melonjak tajam menandakan awal daerah breakdown.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji batas breakdown dioda sinyal 100 V (1N4148) dengan sumber 120 V berbatas arus dan R_prot = 100 kΩ. Saat tembus terjadi di ~105 V, arus otomatis dibatasi (120 − 105)/100k = 0,15 mA (daya hanya ~16 mW), mencegah kerusakan permanen. Latihan: Mengapa multimeter mode ohm biasa tidak dapat mengukur V_BR 100 V? [Jawaban: tegangan uji mode ohm umumnya &lt;3 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian hi-pot pabrik ribuan volt pada lini perakitan massal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori bias balik Bab 5 ke karakterisasi laboratorium Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dioda langsung ke sumber DC tegangan tinggi tanpa resistor pembatas arus saat menguji V_BR.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Mekanisme Tembus Balik: Zener dan Avalanche</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara fisis antara mekanisme terowongan Zener dan ionisasi tumbukan Avalanche, koefisien suhu masing-masing, serta pembacaan <em>datasheet</em> seri BZX55.</p>


  <details>
  <summary><h3>A. Mekanisme Terowongan Zener (V_Z &lt; 5 V)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas persamaan WKB terowongan kuantum lanjutan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana <em>doping</em> sangat tinggi menciptakan medan ekstrem sehingga elektron menembus celah pita secara kuantum.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Doping</em> berat (P⁺N⁺) mempersempit lebar deplesi hingga orde puluhan nanometer.</li>
<li>Medan listrik mencapai ~3 × 10⁵ V/cm pada tegangan balik rendah (≤5 V).</li>
<li>Efek terowongan kuantum (quantum tunneling) melompatkan elektron langsung dari pita valensi P ke pita konduksi N.</li>
<li>Koefisien suhu negatif: V_Z turun saat suhu meningkat karena celah pita E_g mengecil.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tembus Zener (<em>Zener breakdown</em>) adalah lonjakan arus balik terkendali pada <em>doping</em> tinggi akibat penerowongan kuantum elektron melewati penghalang pita energi sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa rentang tegangan balik target: dioda di bawah ~5 V didominasi mekanisme Zener.</li><li>Perkirakan arah pergeseran V_Z saat suhu naik: koefisien suhu negatif (misalnya −1 hingga −3 mV/°C).</li><li>Batasi arus kerja di dalam rentang I_Z(min) hingga I_Z(max) dengan resistor seri luar.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 3,3 V bekerja pada mekanisme terowongan Zener dan memiliki koefisien suhu negatif tipikal sekitar −2,0 mV/°C. Jika suhu sambungan naik dari 25 °C ke 75 °C (ΔT = +50 °C), tegangan V_Z turun sekitar 100 mV menjadi ~3,20 V. Latihan: Mengapa lutut kurva I–V Zener tegangan rendah (3,3 V) cenderung lebih landai? [Jawaban: transisi terowongan berlangsung bertahap sehingga resistansi dinamik r_z relatif lebih besar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan WKB terowongan kuantum lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan pembanding terhadap tembus Avalanche pada Subbab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut seluruh dioda penstabil tegangan 12 V–33 V bekerja dengan mekanisme terowongan kuantum Zener murni.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme Ionisasi Tumbukan Avalanche (V_Z &gt; 7 V)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain perangkat TVS daya tinggi impuls 10/1000 µs secara mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan multiplikasi pembawa melalui tumbukan berenergi tinggi pada sambungan berdoping lebih ringan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Doping</em> moderat membuat daerah deplesi lebih lebar sehingga tegangan tembus tinggi (&gt;7 V).</li>
<li>Elektron minoritas dipercepat medan kuat, menumbuk kisi kristal silikon, dan membebaskan pasangan elektron-lubang baru.</li>
<li>Efek berantai (avalanche) menghasilkan kurva tegangan yang sangat tegak (r_z kecil).</li>
<li>Koefisien suhu positif: getaran termal kisi memperpendek lintasan bebas rata-rata sehingga butuh tegangan lebih tinggi.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tembus Avalanche terjadi ketika pembawa muatan dipercepat medan listrik kuat hingga menumbuk atom kisi dan menciptakan pasangan elektron-lubang tambahan secara berantai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi dioda dengan V_Z &gt; 7 V sebagai perangkat bermekanisme dominan Avalanche.</li><li>Hitung kenaikan tegangan pada suhu tinggi menggunakan koefisien suhu positif (TC dalam mV/°C atau ppm/°C).</li><li>Pastikan arus balik dibatasi resistansi luar agar disipasi P_Z = V_Z · I_Z tetap aman.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 12 V (avalanche) memiliki koefisien suhu positif ≈ +8 mV/°C (+0,07%/°C). Saat suhu naik ΔT = +50 °C, V_Z naik kira-kira +0,40 V menjadi ~12,40 V. Latihan: Mengapa getaran termal atom meningkatkan tegangan breakdown avalanche? [Jawaban: elektron lebih sering bertumbukan secara tak-elastik sebelum mencapai energi ionisasi sehingga perlu medan/tegangan lebih besar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain perangkat TVS daya tinggi impuls 10/1000 µs secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perilaku suhu dioda BZX55 tegangan menengah-tinggi pada Subbab 6.C–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka kurva breakdown merusak dioda secara otomatis; kerusakan terjadi hanya jika arus tidak dibatasi hingga melampaui batas daya/suhu.</p>

  </details>

  <details>
  <summary><h3>C. Daerah Transisi dan Kompensasi Suhu di Sekitar 5,1–5,6 V</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain bandgap IC modern (seperti TL431 atau LM4040).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan saling-silang koefisien suhu Zener dan Avalanche untuk menghasilkan tegangan referensi stabil.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di rentang 5,1–5,6 V, mekanisme Zener (α &lt; 0) dan Avalanche (α &gt; 0) hadir bersamaan.</li>
<li>Koefisien suhu neto mendekati nol pada sekitar 5,1–5,6 V (umumnya titik paling datar di ~5,6 V pada arus nominal).</li>
<li>Teknik klasik referensi terkompensasi suhu: menyambungkan Zener avalanche (~6,2 V, +2 mV/°C) seri dengan dioda bias maju (−2 mV/°C).</li>
<li>Pemilihan praktis BZX55C5V1 atau 1N4733A (5,1 V) untuk referensi catu daya sederhana.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kompensasi suhu Zener adalah peniadaan pergeseran tegangan termal dengan menggabungkan koefisien negatif (terowongan Zener atau bias maju) dan positif (Avalanche).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z sekitar 5,1–5,6 V bila stabilitas suhu dibutuhkan tanpa IC referensi tambahan.</li><li>Untuk tegangan sekitar 6,2–6,8 V dengan koefisien positif ≈ +2 mV/°C, hubungkan seri dengan satu dioda Si bias maju (−2 mV/°C) yang berlawanan arah.</li><li>Jaga arus bias I_Z tetap konstan di dekat arus uji I_ZT karena koefisien suhu bergantung pada arus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan Zener 6,2 V (TC ≈ +2,2 mV/°C) seri berlawanan polaritas dengan 1N4148 bias maju (TC ≈ −2,0 mV/°C) menghasilkan referensi ≈ 6,9 V dengan TC neto sangat kecil ≈ +0,2 mV/°C (pergeseran hanya +10 mV untuk ΔT = 50 °C). Latihan: Mengapa Zener 5,1 V populer sebagai referensi 5 V sederhana? [Jawaban: selain dekat tegangan logika TTL/CMOS, TC-nya sangat kecil di sekitar titik transisi Zener–Avalanche].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain bandgap IC modern (seperti TL431 atau LM4040).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perancangan regulator Zener di Bab 13 dan studi kasus Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dioda Zener 3,3 V seri dengan dioda biasa sambil berharap suhu saling meniadakan (keduanya sama-sama negatif).</p>

  </details>

  <details>
  <summary><h3>D. Resistansi Dinamik Zener (r_z atau Z_ZT) dan Tegangan Lutut</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup impedansi dinamik frekuensi tinggi dengan induktansi kaki paket.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan tegangan keluaran ΔV_Z akibat variasi arus ΔI_Z di dalam daerah breakdown.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model linier daerah tembus: V_Z = V_Z0 + I_Z · r_z (berlaku untuk I_Z ≥ I_ZK).</li>
<li>Parameter <em>datasheet</em>: Z_ZT (impedansi dinamik pada arus uji I_ZT) dan Z_ZK (pada lutut I_ZK).</li>
<li>Dioda 5,1–6,8 V umumnya memiliki Z_ZT paling rendah (beberapa ohm hingga ~60 Ω untuk seri 500 mW).</li>
<li>Pentingnya mempertahankan I_Z jauh di atas arus lutut I_ZK agar tegangan tetap kaku.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi dinamik Zener (r_z = ΔV_Z / ΔI_Z) menunjukkan seberapa kaku tegangan tembus bertahan terhadap perubahan arus Zener.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai I_ZT, V_Z(nom), dan Z_ZT dari <em>datasheet</em> seri BZX55/1N4733A.</li><li>Hitung tegangan intercept efektif: V_Z0 = V_Z(nom) − I_ZT · Z_ZT.</li><li>Evaluasi variasi tegangan keluaran pada rentang arus kerja: ΔV_Z = ΔI_Z · Z_ZT.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Zener memiliki V_Z = 5,1 V pada I_ZT = 5 mA dengan Z_ZT = 40 Ω. Jika arus berubah dari 5 mA menjadi 15 mA (ΔI_Z = +10 mA), maka tegangan keluaran naik ΔV_Z = 0,010 × 40 = +0,40 V menjadi 5,50 V. Jika Zener 6,8 V memiliki Z_ZT = 10 Ω, kenaikan hanya +0,10 V. Latihan: Hitung tegangan V_Z0 untuk contoh 5,1 V di atas. [Jawaban: 5,1 − (0,005 × 40) = 4,90 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup impedansi dinamik frekuensi tinggi dengan induktansi kaki paket.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menghitung line regulation dan load regulation pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan Zener mutlak konstan walaupun arus Zener berubah puluhan miliampere.</p>

  </details>

  <details>
  <summary><h3>E. Membaca Datasheet Seri BZX55 dan Batas Daya 500 mW</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup perbandingan paket daya 5 W seperti seri 1N53xx.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan seluruh parameter penting pada <em>datasheet</em> Zener sinyal kecil (DO-35).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rentang V_Z nominal seri BZX55: 2,4 V hingga 75 V pada arus uji I_ZT (2,5 mA atau 5 mA).</li>
<li>Daya total maksimum P_tot = 500 mW (T_L = 25 °C), arus maksimum I_Z(max) = P_tot / V_Z.</li>
<li>Resistansi termal R_thJA = 300 K/W dan suhu sambungan maksimum T_j = 175 °C.</li>
<li>Toleransi huruf kode: seri C umumnya ±5%, seri B ±2%.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Datasheet</em> BZX55 menentukan spesifikasi listrik (V_Z, I_ZT, Z_ZT, I_R) pada arus uji pulsa agar suhu sambungan terjaga mendekati 25 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih part number sesuai V_Z nominal dan toleransi tegangan yang dibutuhkan.</li><li>Hitung arus maksimum aman secara termal: I_Z(max) = P_max(T_A) / V_Z.</li><li>Verifikasi apakah arus maksimum pada rangkaian Anda jauh di bawah I_Z(max) (umumnya margin ≤70%).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: BZX55C5V1 memiliki V_Z nominal 5,1 V dan P_tot = 500 mW (25 °C). Arus maksimum teoretis adalah I_Z(max) = 0,5 / 5,1 ≈ 98 mA. Pada T_A = 75 °C (P_max = 333 mW), batas arus turun menjadi 0,333 / 5,1 ≈ 65 mA. Latihan: Berapa I_Z(max) untuk BZX55C15 (15 V) pada T_A = 25 °C? [Jawaban: 0,5 / 15 ≈ 33,3 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan paket daya 5 W seperti seri 1N53xx.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi utama pemilihan komponen pada Bab 13 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas I_Z(max) pada 25 °C untuk dioda yang diletakkan dekat regulator panas 80 °C.</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Model Ekuivalen DC dan Sinyal Kecil AC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas hierarki penyederhanaan model dioda PN dari ideal hingga linear sepotong-sepotong, metode analisis garis beban, serta resistansi dinamik sinyal kecil r_d.</p>


  <details>
  <summary><h3>A. Model Dioda Ideal vs Model Jatuh Tegangan Konstan (CVD)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas model respons transien pemulihan balik di sini (dibahas di Bab 9).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan model ideal atau model 0,7 V sudah cukup akurat untuk perhitungan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Model ideal: hubung singkat (V_D = 0) saat bias maju, rangkaian terbuka (I_D = 0) saat bias balik.</li>
<li>Model CVD (Constant Voltage Drop): sumber tegangan konstan V_D = V_F(khas) ≈ 0,7 V saat konduksi.</li>
<li>Aturan praktis galat: bila tegangan sumber V_S &gt;&gt; 0,7 V (misalnya ≥20 V), model ideal cukup untuk estimasi kasar (&lt;5% galat).</li>
<li>Bila V_S = 3,3–5 V, model CVD wajib digunakan agar galat arus tidak melonjak 15–25%.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model jatuh tegangan konstan (CVD) menggantikan dioda PN yang sedang konduksi dengan sumber tegangan tetap V_0 (umumnya 0,7 V untuk Si sinyal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa rasio tegangan jatuh V_F terhadap tegangan sumber minimum V_S.</li><li>Bila V_F / V_S &lt; 0,05, model ideal dapat diterima untuk estimasi awal.</li><li>Jika rasio lebih besar, gunakan model CVD dengan nilai V_0 sesuai orde arus kerja <em>datasheet</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber 5,0 V, R = 1 kΩ, dioda Si (V_F = 0,7 V). Model ideal memberi I = 5,0 mA, sedangkan model CVD memberi I = (5,0 − 0,7)/1 kΩ = 4,3 mA (galat model ideal +16,3%). Pada V_S = 50 V, galat model ideal turun menjadi hanya +1,4%. Latihan: Hitung galat arus model ideal jika V_S = 3,3 V dan V_F = 0,7 V. [Jawaban: (3,3 − 2,6)/2,6 = +26,9%].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model respons transien pemulihan balik di sini (dibahas di Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah awal sebelum penyempurnaan model linear sepotong-sepotong di Subbab 7.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model ideal pada rangkaian catu daya 3,3 V atau <em>clipper</em> presisi rendah.</p>

  </details>

  <details>
  <summary><h3>B. Model Linear Sepotong-Sepotong (Piecewise-Linear Model)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemodelan numerik Newton-Raphson penuh di simulator SPICE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan resistansi seri internal r_d untuk memodelkan kemiringan kurva arus maju dioda nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan konduksi: V_D = V_0 + I_D · r_d (untuk I_D &gt; 0).</li>
<li>Konstruksi grafis: menarik garis lurus terbaik melalui dua titik kerja (I₁, V₁) dan (I₂, V₂) di rentang operasi.</li>
<li>Arus dari rangkaian seri: I_D = (V_S − V_0) / (R + r_d).</li>
<li>Kesesuaian tinggi untuk dioda penyearah arus sedang-besar di mana I_D·R_s tidak lagi diabaikan.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model linear sepotong-sepotong merepresentasikan dioda maju sebagai kombinasi seri sakelar ideal, baterai V_0, dan resistor bulk/dinamik r_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih dua titik kerja di rentang arus aplikasi: (V₁, I₁) dan (V₂, I₂).</li><li>Hitung kemiringan terbalik: r_d = (V₂ − V₁) / (I₂ − I₁).</li><li>Hitung tegangan potong sumbu V: V_0 = V₁ − I₁ · r_d.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kurva <em>datasheet</em> menunjukkan (0,75 V, 0,1 A) dan (0,95 V, 1,0 A). Maka r_d = (0,95 − 0,75)/(1,0 − 0,1) ≈ 0,222 Ω dan V_0 = 0,75 − 0,1(0,222) = 0,728 V. Bila dipasang pada sumber 5 V seri 4,0 Ω, arus I_D = (5 − 0,728)/(4,0 + 0,222) ≈ 1,012 A. Latihan: Hitung V_D pada I_D = 0,5 A memakai model tersebut. [Jawaban: 0,728 + 0,5(0,222) ≈ 0,839 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan numerik Newton-Raphson penuh di simulator SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menghitung rugi daya konduksi akurat di Bab 3 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik V_D = 0 saat menarik garis lurus melalui kurva eksponensial.</p>

  </details>

  <details>
  <summary><h3>C. Analisis Garis Beban (Load Line) dan Metode Iterasi Shockley</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas solusi tertutup fungsi Lambert-W.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan sistem persamaan nonlinear antara persamaan Shockley dan KVL secara grafis maupun iteratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan garis beban: I_D = (V_S − V_D) / R (titik potong sumbu: (V_S, 0) dan (0, V_S/R)).</li>
<li>Titik potong antara garis beban dan kurva eksponensial Shockley adalah solusi unik (V_DQ, I_DQ).</li>
<li>Iterasi cepat: tebak V_D(0), hitung I_D = (V_S − V_D)/R, perbarui V_D(k+1) = nV_T · ln(I_D/I_s).</li>
<li>Konvergensi cepat (biasanya 2–3 iterasi sudah akurat hingga &lt;1 mV).</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis beban (<em>load line</em>) adalah lokus linier pasangan (V_D, I_D) yang memenuhi hukum tegangan Kirchhoff (KVL) pada untai eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih tebakan awal V_D(0) = 0,7 V lalu hitung arus I_D(1) = (V_S − V_D(0)) / R.</li><li>Perbarui tegangan memakai invers Shockley: V_D(1) = nV_T · ln(I_D(1) / I_s).</li><li>Ulangi hingga |V_D(k+1) − V_D(k)| &lt; 0,001 V (1 mV).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: V_S = 5 V, R = 1 kΩ, n = 1, V_T = 25,85 mV, I_s = 10⁻¹⁴ A. Tebak V_D(0) = 0,7 V → I(1) = 4,3 mA → V_D(1) = 0,02585·ln(4,3×10⁻³/10⁻¹⁴) = 0,02585·ln(4,3×10¹¹) = 0,6927 V → I(2) = 4,3073 mA → V_D(2) = 0,6927 V (konvergen!). Latihan: Mengapa iterasi langsung konvergen dari V_D ke I_D ke V_D tetapi sering divergen bila dibalik? [Jawaban: fungsi logaritma sangat meredam galat, sedangkan eksponensial melipatgandakannya].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi tertutup fungsi Lambert-W.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan akurasi solusi titik kerja sebelum menghitung r_d sinyal kecil di Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan iterasi arah terbalik (menebak I_D lalu memasukkan ke fungsi eksponensial) sehingga hasil melesat tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Resistansi Dinamik Sinyal Kecil (r_d = nV_T / I_DQ)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup kapasitansi AC paralel (dibahas pada Bab 8).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menerapkan model AC sinyal kecil dioda di sekitar titik kerja DC Q-point.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Turunan persamaan Shockley: g_d = dI_D/dV_D = I_DQ / (n·V_T), sehingga r_d = (n·V_T) / I_DQ.</li>
<li>Pada 300 K dan n = 1, r_d ≈ 25,85 Ω / I_DQ(mA) (≈ 26 Ω pada 1 mA, ≈ 2,6 Ω pada 10 mA).</li>
<li>Syarat validitas sinyal kecil: amplitudo tegangan AC v_d &lt;&lt; n·V_T (umumnya ≤5 mV puncak agar linier).</li>
<li>Aplikasi klasik: attenuator variabel RF/audio terkontrol arus DC.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi dinamik sinyal kecil (r_d) adalah kebalikan kemiringan kurva I–V tepat pada titik kerja arus searah I_DQ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung titik kerja arus searah I_DQ terlebih dahulu menggunakan analisis DC.</li><li>Hitung r_d = (n · V_T) / I_DQ pada suhu operasi aktual (ditambah R_s bila cukup besar).</li><li>Gunakan pembagi tegangan AC dengan r_d untuk memperoleh tegangan riak atau sinyal kecil v_d = v_s · r_d / (R + r_d).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda (n = 1, V_T = 25,85 mV) dibias pada I_DQ = 2 mA. Maka r_d = 25,85 / 2 ≈ 12,9 Ω. Bila diseri resistor sumber 1 kΩ, peredaman sinyal kecil AC adalah 12,9 / 1012,9 ≈ 0,0127 (−37,9 dB). Latihan: Berapa nilai r_d jika I_DQ diperbesar 10× menjadi 20 mA (dengan R_s = 0)? [Jawaban: 1,29 Ω].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kapasitansi AC paralel (dibahas pada Bab 8).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi model sinyal kecil sebelum menambahkan elemen reaktif C_j dan C_d di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus r_d untuk sinyal besar (misalnya amplitudo 0,5 V) yang jelas memicu distorsi harmonisa berat.</p>

  </details>

  <details>
  <summary><h3>E. Rantai Dioda Seri sebagai Referensi Tegangan dan Pengatur Riak</h3></summary>
  <p><strong>Catatan:</strong> Tidak menggantikan regulator presisi bandgap pada beban berarus besar berubah-ubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemakaian 2–4 dioda bias maju seri untuk mengatur tegangan tetap rendah (~1,4–2,8 V) sekaligus meredam riak AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tiga dioda Si seri menghasilkan V_out ≈ 2,1 V dengan resistansi dinamik total 3 · r_d.</li>
<li>Peredaman riak AC: v_out(ac) = v_in(ac) · (N·r_d) / (R_s + N·r_d).</li>
<li>Sensitivitas suhu berlipat N kali: −2 mV/°C × N dioda.</li>
<li>Keunggulan kesederhanaan untuk bias bias transistor/LED tanpa IC khusus.</li>
<li>Sumber: <a href="https://www.phy.olemiss.edu/~cremaldi/PHYS417/PNJunctionDevices.pdf">Univ. of Mississippi PHYS 417 — pn Junction Devices</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai dioda seri membentuk shunt regulator sederhana pada tegangan rendah (0,7·N volt) memanfaatkan kemiringan kurva I–V bias maju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan jumlah dioda N sesuai tegangan nominal yang dibutuhkan: V_out ≈ N · V_F.</li><li>Hitung arus bias I_DQ = (V_in − N·V_F) / R_s dan resistansi dinamik total N·r_d.</li><li>Hitung tegangan riak keluaran menggunakan pembagi tegangan antara R_s dan N·r_d.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga dioda Si (n = 1, V_F = 0,7 V) diseri dan dibias dari V_in = 10 V + 1 V_pp riak melalui R_s = 1 kΩ. Arus I_DQ = (10 − 2,1)/1k = 7,9 mA; r_d per dioda = 25,85/7,9 ≈ 3,27 Ω; total 3·r_d ≈ 9,8 Ω. Riak keluaran ≈ 1 V_pp × 9,8/(1000 + 9,8) ≈ 9,7 mV_pp. Latihan: Berapa koefisien suhu total 3 dioda tersebut? [Jawaban: ≈ −6,0 mV/°C].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan regulator presisi bandgap pada beban berarus besar berubah-ubah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding konseptual bagi regulator Zener di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membebani rantai dioda seri dengan resistor beban terlalu kecil sehingga tegangan runtuh di bawah N·V_F.</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Kapasitansi Sambungan dan Perilaku Frekuensi Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dua komponen kapasitansi intrinsik dioda PN—kapasitansi deplesi C_j pada bias balik dan kapasitansi difusi C_d pada bias maju—beserta dampaknya pada sinyal AC.</p>


  <details>
  <summary><h3>A. Kapasitansi Deplesi (Transition Capacitance, C_j)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain varactor diode khusus untuk VCO RF GHz.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan kapasitansi sambungan bias balik terhadap tegangan V_R menggunakan model pelat sejajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Daerah deplesi bersifat isolator dielektrik yang diapit dua pelat konduktor (daerah netral P dan N).</li>
<li>Persamaan SPICE: C_j(V_R) = C_j0 / (1 + V_R / V_j)^M.</li>
<li>Nilai eksponen grading M: 0,5 untuk sambungan abrupt (step junction), 0,333 untuk graded junction.</li>
<li>Semakin besar V_R, deplesi makin lebar sehingga C_j mengecil.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi deplesi (C_j) adalah kapasitansi akibat perubahan muatan ion tetap di batas daerah deplesi saat tegangan balik berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca C_j0 (atau C_j pada tegangan uji seperti 4 V), V_j, dan M dari <em>datasheet</em> atau model SPICE.</li><li>Substitusikan V_R ke C_j(V_R) = C_j0 / (1 + V_R / V_j)^M.</li><li>Hitung reaktansi kapasitif X_C = 1 / (2πfC_j) pada frekuensi kerja f untuk mengevaluasi efek kebocoran sinyal AC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda memiliki C_j0 = 4 pF, V_j = 0,7 V, M = 0,5. Pada bias balik V_R = 6,3 V, rasio (1 + 6,3/0,7) = 10, sehingga C_j = 4 / √10 ≈ 1,26 pF. Pada f = 100 MHz, reaktansi X_C = 1/(2π×10⁸×1,26×10⁻¹²) ≈ 1,26 kΩ. Latihan: Mengapa <em>datasheet</em> 1N4007 mencantumkan C_j = 15 pF pada V_R = 4,0 V, 1 MHz? [Jawaban: karena C_j bergantung pada tegangan balik V_R sehingga kondisi uji wajib dicantumkan].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain varactor diode khusus untuk VCO RF GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan parameter CJO, VJ, dan M pada model SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kapasitansi dioda tetap konstan seperti kapasitor keramik ketika tegangan balik berubah.</p>

  </details>

  <details>
  <summary><h3>B. Kapasitansi Difusi (Diffusion Capacitance, C_d)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penurunan penuh persamaan difusi transien Laplace.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitansi simpanan muatan minoritas selama dioda menghantar pada bias maju.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus: C_d = τ_T · g_d = (τ_T · I_D) / (n · V_T).</li>
<li>Parameter τ_T (forward transit time, TT di SPICE): waktu rata-rata pembawa minoritas melintas sebelum rekombinasi.</li>
<li>Nilai τ_T berkisar beberapa nanodetik pada 1N4148 hingga ratusan/ribuan nanodetik pada penyearah lambat.</li>
<li>Pada bias maju besar, C_d jauh melampaui C_j.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi difusi (C_d) timbul akibat perubahan jumlah muatan pembawa minoritas yang tersimpan di daerah netral saat arus maju berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi parameter transit time τ_T (TT) dan faktor idealitas n dari <em>datasheet</em> atau model SPICE.</li><li>Hitung C_d = (τ_T · I_D) / (n · V_T) pada arus bias maju I_D.</li><li>Jumlahkan dengan kapasitansi deplesi maju untuk memperoleh total kapasitansi AC dioda.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda sinyal cepat memiliki τ_T = 2 ns, n = 1, V_T = 25,85 mV pada I_D = 10 mA. Maka C_d = (2×10⁻⁹ × 0,01) / 0,02585 ≈ 774 pF (jauh lebih besar dari C_j ≤ 4 pF!). Latihan: Bila arus I_D diturunkan 10× menjadi 1 mA, berapa C_d? [Jawaban: 77,4 pF].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan penuh persamaan difusi transien Laplace.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan sumber fisik muatan Q_rr pada waktu pemulihan balik Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai C_j bias balik (4 pF) untuk mensimulasikan respons frekuensi dioda yang sedang konduksi bias maju.</p>

  </details>

  <details>
  <summary><h3>C. Model Sinyal Kecil AC Lengkap (r_d paralel C_tot)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup parameter S-parameter RF microwave (dibahas di rumpun RF/Gelombang Mikro).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rangkaian ekuivalen AC lengkap dan menghitung frekuensi sudut (cutoff) intrinsik dioda.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Komponen paralel: r_d paralel C_tot (dengan C_tot = C_j + C_d), lalu seri resistansi bulk R_s.</li>
<li>Frekuensi sudut dioda bias maju: f_c = 1 / (2π · r_d · C_d) = 1 / (2π · τ_T).</li>
<li>Pada bias balik: r_d sangat besar (MΩ) sehingga impedansi didominasi oleh X_Cj = 1/(2πfC_j).</li>
<li>Pemasukan induktansi kaki paket (L_lead ≈ beberapa nH) pada aplikasi ratusan MHz.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bias maju, hasil kali r_d · C_d sama dengan τ_T sehingga batas kecepatan respons intrinsik ditentukan oleh transit time pembawa minoritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan titik bias (maju atau balik) untuk memilih komponen dominan (C_d vs C_j).</li><li>Hitung frekuensi sudut f_c = 1 / (2π · τ_T) pada bias maju atau f_c = 1 / (2π · R_sumber · C_j) pada bias balik.</li><li>Bandingkan f_c terhadap frekuensi sinyal aplikasi untuk menilai apakah pelemahan sinyal dapat diterima.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan τ_T = 2 ns, frekuensi sudut intrinsik dioda saat bias maju adalah f_c = 1/(2π×2×10⁻⁹) ≈ 79,6 MHz. Sementara pada bias balik dengan R_sumber = 1 kΩ dan C_j = 4 pF, frekuensi cutoff −3 dB adalah 1/(2π×10³×4×10⁻¹²) ≈ 39,8 MHz. Latihan: Jika sinyal input 100 MHz melewati dioda 1N4148 terbalik, mengapa sebagian sinyal tembus (feedthrough)? [Jawaban: reaktansi C_j = 4 pF turun menjadi ≈ 398 Ω sehingga tidak lagi menjadi sakelar terbuka ideal].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup parameter S-parameter RF microwave (dibahas di rumpun RF/Gelombang Mikro).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan 1N4148 vs 1N4007 pada rangkaian pulsa cepat di Bab 9 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kapasitansi parasitik kaki dan papan PCB ketika merancang rangkaian ratusan MHz.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Kapasitansi 1N4148 vs 1N4007</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup dioda PIN RF khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan data C_j dan dampak praktis pada rangkaian sinyal, <em>clipper</em>, serta sakelar digital.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1N4148 (DO-35): C_j maks 4 pF (pada V_R = 0 V, 1 MHz), sangat cocok untuk pulsa cepat.</li>
<li>1N4007 (DO-41): C_j tipikal 15 pF (pada V_R = 4 V, 1 MHz) — kapasitas lebih besar pada nol-bias.</li>
<li>Alasan fisis: luas area sambungan 1N4007 jauh lebih besar demi arus 1 A dan kemampuan I_FSM 30 A.</li>
<li>Konsekuensi pada <em>clipper</em> digital 10 MHz: 1N4007 membulatkan tepi pulsa (ringing/overshoot lambat).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi sambungan selalu merupakan kompromi langsung terhadap rating arus dan area silikon perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan nilai C_j <em>datasheet</em> pada tegangan bias yang sama (hati-hati beda kondisi 0 V vs 4 V).</li><li>Hitung konstanta waktu pembebanan τ = R_L · C_j untuk beban sinyal tertinggi.</li><li>Pilih 1N4148 untuk jalur sinyal frekuensi tinggi/logika dan 1N4007 untuk penyearahan daya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah <em>clipper</em> memakai resistor seri 2,2 kΩ. Dengan 1N4148 (4 pF), waktu naik 10–90% ≈ 2,2·R·C ≈ 19,4 ns. Dengan dioda berkapasitansi 25 pF (pada 0 V), waktu naik membengkak menjadi ≈ 121 ns sehingga merusak pulsa 5 MHz. Latihan: Mengapa membandingkan C_j 1N4148 (di 0 V) dengan C_j 1N4007 (di 4 V) kurang adil? [Jawaban: pada 0 V, C_j 1N4007 jauh lebih besar daripada angka 15 pF yang diukur di bias balik 4 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dioda PIN RF khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi argumen pemilihan dioda pada Bab 14 (<em>clipper</em>/<em>clamper</em>) dan studi kasus Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang 1N4007 sebagai dioda <em>clipper</em> di jalur clock SPI/data cepat puluhan MHz.</p>

  </details>

  <details>
  <summary><h3>E. Efek Parameter FC dan Pendekatan Bias Maju di SPICE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas modifikasi kode sumber solver matriks Newton-Raphson SPICE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana simulator mencegah pembagian nol pada persamaan C_j ketika V_D mendekati V_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan C_j(V_D) = C_j0/(1 − V_D/V_j)^M menuju tak hingga bila V_D → V_j.</li>
<li>Parameter FC (default 0,5) menetapkan batas transisi linearitas di V_D = FC · V_j.</li>
<li>Di atas FC · V_j, SPICE melanjutkan kurva dengan ekstrapolasi linier halus demi kestabilan konvergensi.</li>
<li>Nilai parameter default LTwiki/SPICE: M = 0,5, VJ = 1,0 V (umumnya 0,6–0,7 V untuk Si), FC = 0,5.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FC adalah koefisien batas fraksi potensial sambungan (default 0,5) tempat simulator SPICE mengganti rumus C_j eksponensial menjadi pendekatan linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa parameter CJO, VJ, M, dan FC pada pernyataan `.model` dioda di SPICE.</li><li>Pastikan VJ &gt; 0 dan M berada pada rentang fisis 0,33–0,5 agar kurva kapasitansi stabil.</li><li>Verifikasi hasil simulasi AC (.AC) dengan menyapu bias DC pada tegangan balik relevan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan VJ = 0,7 V dan FC = 0,5, transisi linier terjadi di V_D = 0,35 V. Di bawah 0,35 V, C_j mengikuti rumus daya (1 − V_D/0,7)^(−0,5). Latihan: Apa akibatnya bila seseorang sengaja mengisi VJ = 0 pada model SPICE? [Jawaban: memicu galat matematis pembagian dengan nol atau fallback default oleh simulator].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas modifikasi kode sumber solver matriks Newton-Raphson SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kapasitansi Bab 8 langsung ke praktik pemodelan SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah parameter FC di atas 0,95 tanpa alasan hingga mengganggu konvergensi simulasi transien.</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Waktu Pemulihan Balik (Reverse Recovery) dan Switching</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan fenomena transien saat dioda PN beralih dari kondisi menghantar ke memblokir balik, parameter Q_rr dan t_rr, serta perbandingan dioda cepat 1N4148 vs penyearah standar 1N4007.</p>


  <details>
  <summary><h3>A. Fisika Muatan Tersimpan (Q_rr) Saat Transisi Mati</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemulihan balik dioda badan (body diode) SiC/GaN (di luar lingkup PN Si dasar).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dioda PN tidak dapat mati seketika saat polaritas dibalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat bias maju I_F, sejumlah besar pembawa minoritas menumpuk di dekat batas sambungan.</li>
<li>Ketika tegangan dibalik tiba-tiba, arus balik besar mengalir sementara untuk menyapu muatan tersimpan (Q_rr).</li>
<li>Hanya setelah konsentrasi pembawa kembali ke nol, sambungan dapat mulai menahan tegangan balik.</li>
<li>Dioda standar seperti 1N4007 memiliki masa hidup pembawa panjang sehingga Q_rr sangat besar.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Reverse recovery</em> adalah proses transisi dioda dari konduksi bias maju menuju blokir bias balik yang ditandai aliran pulsa arus balik sementara untuk membersihkan muatan tersimpan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus maju awal I_F dan laju penurunan arus di/dt yang dipaksakan rangkaian.</li><li>Perkirakan muatan tersimpan Q_rr dari <em>datasheet</em> atau rumus integrasi luas area pulsa arus balik.</li><li>Evaluasi apakah puncak arus balik I_RM berisiko merusak sakelar utama (seperti MOSFET) atau memicu EMI.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pendekatan segitiga sederhana memberi Q_rr ≈ 0,5 · I_RM · t_rr. Jika sebuah dioda mengalami I_RM = 2 A dan t_rr = 50 ns, maka muatan tersimpan Q_rr ≈ 0,5 × 2 × 50×10⁻⁹ = 50 nC. Latihan: Faktor apa saja yang memperbesar puncak I_RM menurut catatan aplikasi onsemi AN-9067? [Jawaban: kenaikan arus maju I_F, suhu sambungan T_j yang lebih tinggi, serta laju di/dt yang lebih curam].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemulihan balik dioda badan (body diode) SiC/GaN (di luar lingkup PN Si dasar).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman t_rr dan softness factor pada Subbab 9.B–C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lonjakan arus balik hanya berasal dari kesalahan pengkabelan atau kapasitor paralel eksternal.</p>

  </details>

  <details>
  <summary><h3>B. Definisi t_a, t_b, t_rr, dan Faktor Kelembutan (Softness Factor)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup standar uji pabrik JEDEC JESD282 secara prosedural penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan bentuk gelombang transien <em>reverse recovery</em> pada osiloskop dan tabel <em>datasheet</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Waktu t_a: dari titik arus melintasi nol hingga mencapai puncak arus balik negatif I_RM.</li>
<li>Waktu t_b: dari puncak I_RM hingga arus pulih ke 10% (atau 25%) dari nilai I_RM.</li>
<li>Total waktu pemulihan balik: t_rr = t_a + t_b.</li>
<li>Softness factor S = t_b / t_a: S &lt; 1 disebut snappy (memicu dering/EMI tinggi); S ≥ 1 disebut <em>soft recovery</em>.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>t_rr adalah interval waktu dari saat arus melewati nol menuju arah balik hingga arus balik menyusut kembali ke fraksi acuan (misalnya 0,1·I_RM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil gelombang arus dioda menggunakan current probe atau resistor shunt non-induktif.</li><li>Tandai tiga titik waktu: t₀ (i=0), t₁ (i=−I_RM), dan t₂ (i=−0,1·I_RM).</li><li>Hitung t_a = t₁ − t₀, t_b = t₂ − t₁, t_rr = t_a + t_b, serta S = t_b / t_a.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran osiloskop menunjukkan t_a = 15 ns dan t_b = 20 ns. Maka t_rr = 35 ns dan softness factor S = 20/15 ≈ 1,33 (<em>soft recovery</em>, EMI relatif rendah). Jika t_a = 15 ns dan t_b = 5 ns, maka S = 0,33 (snappy, rawan lonjakan tegangan L·di/dt!). Latihan: Apabila di/dt = −100 A/µs selama t_a = 20 ns, berapa puncak I_RM? [Jawaban: I_RM ≈ 100 A/µs × 0,02 µs = 2,0 A].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar uji pabrik JEDEC JESD282 secara prosedural penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran utama dalam evaluasi rugi <em>switching</em> di Subbab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap t_rr sama dengan nol hanya karena kurva tegangan dioda terlihat kotak di frekuensi 50 Hz.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Kecepatan: 1N4148 vs 1N4007</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup perbandingan dengan dioda Schottky (Bidang 03 FISIKA).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara dioda <em>switching</em> cepat dan penyearah standar sesuai frekuensi kerja rangkaian.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1N4148: t_rr ≤ 4 ns (pada I_F = 10 mA, V_R = 6 V, i_R = 0,1·I_R, R_L = 100 Ω) atau ≤ 8 ns (I_F = I_R = 10 mA, i_R = 1 mA).</li>
<li>1N4007: dirancang sebagai standard recovery (frekuensi 50/60 Hz) dengan t_rr tipikal orde mikrodetik (≈ 2–30 µs tergantung pabrikan).</li>
<li>Mengapa dioda <em>switching</em> cepat didoping pengotor logam berat (seperti emas/platina) atau diradiasi untuk mempercepat rekombinasi.</li>
<li>Konsekuensi menggunakan 1N4007 di konverter <em>switching</em> 100 kHz: panas berlebih akibat shoot-through arus balik tiap siklus.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan t_rr harus selalu mempertimbangkan periode siklus T_s = 1/f_s; t_rr idealnya kurang dari 1–5% dari periode <em>switching</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung periode <em>switching</em> rangkaian: T_s = 1 / f_s.</li><li>Bandingkan nilai t_rr <em>datasheet</em> (perhatikan kondisi uji I_F dan V_R) terhadap 5% dari T_s.</li><li>Gunakan 1N4148 untuk <em>switching</em> sinyal cepat (MHz) dan hindari 1N4007 di atas beberapa kHz.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi 100 kHz, T_s = 10 µs. Dioda standar dengan t_rr = 3 µs membuang 30% periode hanya untuk pemulihan balik — pasti gagal/panas. Dioda cepat dengan t_rr = 50 ns hanya memakai 0,5% periode. Latihan: Mengapa kondisi uji t_rr 1N4148 kadang tertulis 4 ns dan kadang 8 ns di <em>datasheet</em> Vishay? [Jawaban: keduanya benar untuk dua kondisi rangkaian uji berbeda: 4 ns diukur dengan R_L = 100 Ω dan V_R = 6 V, sedangkan 8 ns saat I_F = I_R = 10 mA hingga i_R = 1 mA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan dengan dioda Schottky (Bidang 03 FISIKA).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan komponen tepat pada studi kasus Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 1N4007 sebagai dioda <em>freewheeling</em> pada driver PWM motor DC 20 kHz.</p>

  </details>

  <details>
  <summary><h3>D. Estimasi Rugi Daya Switching Akibat Reverse Recovery</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas analisis rugi <em>switching</em> resonan ZVS/ZCS tingkat lanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tambahan disipasi daya per detik akibat muatan Q_rr pada operasi frekuensi f_s.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Energi disipasi per transisi mati: E_rr ≈ 0,5 · V_R · Q_rr (pendekatan segitiga arus).</li>
<li>Daya rugi <em>switching</em> rata-rata: P_rr = E_rr · f_s ≈ 0,5 · V_R · Q_rr · f_s.</li>
<li>Total daya dioda <em>switching</em>: P_total = P_conduction + P_rr + P_leakage.</li>
<li>Semakin tinggi f_s dan V_R, semakin dominan suku P_rr dibanding rugi konduksi.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rugi daya pemulihan balik (P_rr) adalah daya panas yang terbuang akibat perkalian tegangan blok V_R dan energi pembersihan muatan Q_rr pada setiap siklus <em>switching</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan balik sesaat V_R, muatan Q_rr, dan frekuensi <em>switching</em> f_s.</li><li>Hitung energi tiap siklus: E_rr ≈ Q_rr · V_R (batas atas konservatif) atau 0,5·Q_rr·V_R.</li><li>Kalikan dengan f_s untuk memperoleh P_rr dan tambahkan ke P_conduction.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda beroperasi pada f_s = 50 kHz, V_R = 48 V, dan Q_rr = 80 nC. Menggunakan estimasi segitiga P_rr ≈ 0,5 × 48 × 80×10⁻⁹ × 50×10³ ≈ 0,096 W (96 mW). Jika f_s dinaikkan 10× ke 500 kHz, P_rr melompat menjadi 0,96 W! Latihan: Berapa batas frekuensi maksimum agar P_rr tidak melebihi 0,25 W untuk dioda tersebut? [Jawaban: 0,25 / (0,5 × 48 × 80×10⁻⁹) ≈ 130,2 kHz].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis rugi <em>switching</em> resonan ZVS/ZCS tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 ke analisis termal Bab 4 dan keandalan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung P_F = V_F·I_AV ketika menilai suhu dioda pada frekuensi <em>switching</em> puluhan kHz.</p>

  </details>

  <details>
  <summary><h3>E. Snubber RC Sederhana untuk Meredam Osilasi Reverse Recovery</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup desain <em>snubber</em> RCD atau clamp aktif konverter <em>flyback</em> daya tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jaringan RC paralel dioda untuk menekan lonjakan tegangan dan EMI akibat pemulihan *snappy*.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat dioda snappy terputus mendadak, induktansi parasitik L_p beresonansi dengan C_j dioda.</li>
<li>Lonjakan puncak dapat melampaui V_RRM dan menyebabkan gangguan interferensi elektromagnetik (EMI).</li>
<li>Penambahan <em>snubber</em> R_s–C_s menyediakan jalur alternatif bagi arus di/dt saat transisi mati.</li>
<li>Kompromi rugi daya resistor <em>snubber</em>: P_snub = C_s · V_R² · f_s.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Snubber</em> RC adalah rangkaian seri resistor dan kapasitor yang dipasang paralel dengan dioda untuk meredam lonjakan tegangan serta osilasi frekuensi tinggi saat turn-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi dering f_ring dari osiloskop dan hitung nilai C_s (umumnya 2–3× lebih besar dari C_j dioda).</li><li>Pilih resistansi peredam R_s mendekati impedansi karakteristik Z_0 = √(L_p / C_j).</li><li>Hitung rugi daya pada R_s (P_Rs = C_s · V_R² · f_s) dan pilih rating daya resistor dengan margin 2×.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian 24 V <em>switching</em> 40 kHz menggunakan <em>snubber</em> C_s = 1 nF dan R_s = 47 Ω. Rugi daya pada resistor snubber adalah P_Rs = 10⁻⁹ × 24² × 40×10³ ≈ 0,023 W (23 mW), sehingga resistor 0,25 W sudah sangat aman. Latihan: Jika V_R naik menjadi 240 V pada C_s dan f_s yang sama, berapa P_Rs? [Jawaban: 100× lebih besar = 2,3 W!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain <em>snubber</em> RCD atau clamp aktif konverter <em>flyback</em> daya tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi strategi mitigasi praktis pada aplikasi <em>freewheeling</em> Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor <em>snubber</em> terlalu besar tanpa menghitung kenaikan drastis rugi daya C_s·V_R²·f_s.</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: Penyearah Setengah Gelombang (Half-Wave Rectifier)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan analisis kuantitatif penyearah setengah gelombang tanpa filter, termasuk nilai rata-rata DC, RMS, efisiensi penyearahan, faktor riak, serta PIV.</p>


  <details>
  <summary><h3>A. Tegangan Rata-Rata (V_dc) dan Nilai RMS pada Beban Resistif</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup penyearah beban induktif murni dengan sudut pemadaman di atas π.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan nilai DC dan RMS gelombang sinus setengah siklus dengan dan tanpa jatuh tegangan V_F.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan masukan AC: v_s(t) = V_p · sin(ωt) dengan V_p = √2 · V_RMS.</li>
<li>Kasus ideal (V_F = 0): V_dc = V_p / π ≈ 0,318 · V_p dan V_rms(beban) = V_p / 2 = 0,5 · V_p.</li>
<li>Kasus nyata (model CVD): V_dc ≈ (V_p − V_F) / π (koreksi orde pertama saat V_p &gt;&gt; V_F).</li>
<li>Arus rata-rata beban I_dc = V_dc / R_L sama dengan arus rata-rata dioda I_F(AV).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyearah setengah gelombang menggunakan satu dioda seri beban sehingga hanya meloloskan satu polaritas setengah siklus gelombang AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan puncak masukan: V_p = √2 · V_RMS.</li><li>Kurangkan jatuh tegangan maju V_F satu dioda bila tegangan puncak relatif kecil (&lt;20 V).</li><li>Hitung V_dc ≈ (V_p − V_F) / π dan I_dc = V_dc / R_L.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator sekunder 12 V RMS memberi V_p = √2 × 12 ≈ 16,97 V. Memakai 1N4007 (V_F ≈ 0,8 V), V_dc ≈ (16,97 − 0,8) / π ≈ 5,15 V. Bila R_L = 100 Ω, maka I_dc ≈ 51,5 mA. Latihan: Hitung V_dc ideal bila V_p = 31,4 V. [Jawaban: 31,4 / π = 10,0 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyearah beban induktif murni dengan sudut pemadaman di atas π.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur perbandingan terhadap penyearah gelombang penuh di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan RMS sekunder langsung dalam rumus V_dc = V_RMS / π tanpa mengalikan √2.</p>

  </details>

  <details>
  <summary><h3>B. Peak Inverse Voltage (PIV) dan Margin Pemilihan Dioda</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup proteksi lonjakan kilat sisi primer jala-jala.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan tegangan balik maksimum yang dialami dioda saat setengah siklus negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat v_s(t) = −V_p (tanpa filter kapasitor), dioda tersumbat dan memblokir tegangan penuh V_p.</li>
<li>PIV(<em>half-wave</em>, tanpa filter) = V_p.</li>
<li>Dengan filter kapasitor besar (Subbab 10.E), kapasitor bertahan di +V_p sehingga PIV melonjak menjadi 2 · V_p!</li>
<li>Margin desain aman: pilih V_RRM ≥ 2 × PIV aktual.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Peak Inverse Voltage</em> (PIV) adalah tegangan balik maksimum sesaat yang wajib ditahan dioda dalam suatu topologi penyearah tanpa mengalami tembus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah penyearah memakai filter kapasitor di keluaran atau murni beban resistif.</li><li>Hitung PIV = V_p (tanpa kapasitor) atau PIV = 2·V_p (dengan kapasitor filter).</li><li>Tambahkan toleransi jala-jala (+10%) dan faktor keamanan (≥1,5–2×) untuk memilih seri 1N400x.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyearah setengah gelombang dengan filter kapasitor menerima 24 V RMS (+10% → 26,4 V RMS). V_p(maks) = √2 × 26,4 ≈ 37,3 V. Akibat muatan kapasitor, PIV = 2 × 37,3 = 74,7 V. Seri 1N4001 (50 V) pasti rusak; pilih minimal 1N4003 (200 V) atau 1N4007 (1000 V). Latihan: Berapa PIV tanpa filter kapasitor untuk V_p = 37,3 V? [Jawaban: 37,3 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup proteksi lonjakan kilat sisi primer jala-jala.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan penting PIV terhadap topologi jembatan di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan penggandaan PIV menjadi 2·V_p ketika menambahkan kapasitor filter ke penyearah setengah gelombang.</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi Penyearahan (η) dan Faktor Riak (Ripple Factor, r)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis deret Fourier harmonisa ke-N secara rinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kinerja konversi daya AC ke DC dan besarnya komponen AC tersisa tanpa filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Faktor bentuk (form factor): FF = V_rms / V_dc = (V_p/2) / (V_p/π) = π/2 ≈ 1,571.</li>
<li>Faktor riak: r = √(FF² − 1) = √(1,571² − 1) ≈ 1,211 (121,1% — sangat besar).</li>
<li>Efisiensi penyearahan ideal: η = P_dc / P_ac = V_dc² / V_rms² = (2/π)² ≈ 40,5%.</li>
<li>Frekuensi riak dasar: f_r = f_sumber (50 Hz di Indonesia, 60 Hz di Amerika).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor riak (r) mengukur rasio tegangan AC efektif (V_r,rms) terhadap komponen tegangan DC rata-rata (V_dc) pada keluaran penyearah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung rasio V_rms / V_dc untuk memperoleh faktor bentuk FF.</li><li>Hitung faktor riak r = √(FF² − 1).</li><li>Hitung efisiensi penyearahan η = (P_dc / P_ac) × 100%.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyearah setengah gelombang tanpa filter pada 50 Hz menghasilkan riak dengan frekuensi dasar 50 Hz dan r = 121%. Lebih dari separuh daya masukan (59,5%) berubah menjadi komponen AC yang tidak berguna bagi beban DC murni. Latihan: Mengapa riak 121% tidak layak untuk rangkaian logika digital? [Jawaban: tegangan berosilasi turun ke 0 V tiap setengah siklus sehingga rangkaian mati/reset terus-menerus].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis deret Fourier harmonisa ke-N secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar kuantitatif mengapa gelombang penuh (Bab 11) dan filter kapasitor (Bab 12) dibutuhkan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi 40,5% disebabkan oleh panas pada dioda semata (padahal bahkan untuk dioda ideal tak rugi pun η tetap 40,5%).</p>

  </details>

  <details>
  <summary><h3>D. Sudut Konduksi dan Dampak Jatuh Tegangan V_F</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup penyearah presisi aktif berbasis op-amp (dibahas singkat pada rujukan Auburn ELEC 2210).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi siklus saat dioda benar-benar menghantar pada tegangan masukan rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda baru menghantar saat V_p · sin(θ) &gt; V_F, yaitu θ₁ = arcsin(V_F / V_p).</li>
<li>Dioda berhenti menghantar saat θ₂ = π − θ₁.</li>
<li>Sudut konduksi total: Δθ = π − 2·arcsin(V_F / V_p).</li>
<li>Bila V_p = 1,4 V dan V_F = 0,7 V, θ₁ = 30° sehingga dioda hanya menghantar 120° dari 360° (33%).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut konduksi (θ_c) adalah rentang fase gelombang sinus dalam satu siklus ketika dioda berada dalam bias maju dan menyalurkan arus ke beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung sudut mulai konduksi: θ₁ = arcsin(V_F / V_p) (dalam radian atau derajat).</li><li>Hitung sudut padam θ₂ = 180° − θ₁.</li><li>Tentukan durasi konduksi sebagai fraksi siklus: Δθ / 360°.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal AC beramplitudo kecil V_p = 2,0 V disearahkan oleh 1N4148 (V_F ≈ 0,7 V). θ₁ = arcsin(0,35) ≈ 20,5°. Maka sudut konduksi hanya 180° − 2(20,5°) = 139°, menyisakan zona mati 41° pada setengah siklus positif. Latihan: Apa yang terjadi bila V_p = 0,5 V (&lt; V_F Si)? [Jawaban: arus konduksi nyaris nol — butuh penyearah presisi op-amp].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyearah presisi aktif berbasis op-amp (dibahas singkat pada rujukan Auburn ELEC 2210).</p>

  <h4>Keterkaitan</h4>
  <p>Membantu analisis penyearah sinyal kecil serta <em>clipper</em> di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sudut mati (dead zone) pada tegangan masukan AC di bawah 5 V.</p>

  </details>

  <details>
  <summary><h3>E. Penambahan Filter Kapasitor Dasar pada Setengah Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup filter LC choke-input untuk daya besar industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi penurunan riak dan lonjakan PIV saat kapasitor dipasang paralel beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kapasitor mengisi hingga V_p − V_F lalu meluruh perlahan melalui beban R_L selama hampir satu periode penuh T = 1/f_s.</li>
<li>Pendekatan riak puncak-ke-puncak: V_r(pp) ≈ I_dc / (f_s · C).</li>
<li>Pada 50 Hz, butuh kapasitor 2× lebih besar dibanding penyearah gelombang penuh untuk riak yang sama.</li>
<li>Dampak buruk: arus pengisian pulsa sangat sempit (I_FM besar) dan PIV dioda naik menjadi 2·V_p.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter kapasitor menahan tegangan keluaran tetap tinggi di antara puncak gelombang AC dengan menyimpan energi muatan listrik Q = C·V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus beban DC maksimum I_dc dan riak puncak-ke-puncak maksimum yang diizinkan V_r(pp).</li><li>Hitung kapasitansi minimum: C ≥ I_dc / (f_s · V_r(pp)).</li><li>Pastikan rating tegangan kapasitor ≥ 1,25 × V_p dan V_RRM dioda ≥ 2 × (2·V_p).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyearah setengah gelombang 50 Hz melayani I_dc = 0,1 A dengan target riak V_r(pp) ≤ 1,0 V. Maka C ≥ 0,1 / (50 × 1,0) = 2.000 µF (gunakan standar 2.200 µF). Bandingkan dengan gelombang penuh 100 Hz yang hanya perlu 1.000 µF. Latihan: Mengapa arus rata-rata jala-jala transformator pada setengah gelombang berkapasitor mengandung komponen DC? [Jawaban: arus hanya diambil pada satu polaritas sehingga berisiko menjenuhkan inti trafo].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup filter LC choke-input untuk daya besar industri.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas secara penuh dalam Bab 12 (riak, sudut konduksi sempit, dan inrush).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan frekuensi 100 Hz dalam rumus kapasitor penyearah setengah gelombang jala-jala 50 Hz.</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: Penyearah Gelombang Penuh Center-Tap dan Jembatan (Bridge)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan dua topologi gelombang penuh utama—center-tap (2 dioda) dan jembatan Graetz (4 dioda)—berdasarkan PIV, jatuh tegangan, rugi daya, serta biaya transformator.</p>


  <details>
  <summary><h3>A. Topologi Center-Tap (2 Dioda) dan Persamaan PIV = 2V_p</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup rangkaian catu daya simetris ±V menggunakan 4 dioda + trafo CT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis kerja bergantian dua dioda pada transformator bertap tengah beserta tegangan baliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setiap setengah siklus, satu dioda menghantar tegangan setengah sekunder V_p (sisi atas atau bawah terhadap tap tengah).</li>
<li>Keunggulan: hanya ada 1 dioda seri pada jalur arus → jatuh tegangan hanya 1·V_F.</li>
<li>Kelemahan: membutuhkan transformator bertap tengah dengan belitan ganda sehingga biaya tembaga lebih mahal.</li>
<li>Tegangan balik puncak pada dioda yang mati: PIV = 2·V_p − V_F ≈ 2·V_p.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyearah center-tap memakai transformator dengan terminal tengah (CT) sebagai referensi GND dan dua dioda yang menghantar bergantian tiap 180°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan puncak dari CT ke masing-masing ujung sekunder: V_p = √2 · V_RMS(setengah).</li><li>Hitung V_dc(tanpa filter) ≈ 2(V_p − V_F) / π.</li><li>Pastikan V_RRM dioda ≥ 2 × (2·V_p) karena PIV selalu dua kali tegangan puncak setengah belitan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 15 V–0–15 V RMS memberi V_p = 21,2 V per sisi. Dengan V_F = 0,8 V, V_dc ≈ 2(21,2 − 0,8)/π ≈ 13,0 V. Sementara itu, dioda yang tidak menghantar memblokir PIV = 2 × 21,2 = 42,4 V (cukup ketat bila pakai 1N4001 50 V!). Latihan: Bila trafo tersebut dialiri +10% lonjakan jala-jala, berapa PIV maksimum? [Jawaban: 42,4 × 1,1 ≈ 46,6 V — sangat rawan rusak untuk 1N4001!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rangkaian catu daya simetris ±V menggunakan 4 dioda + trafo CT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap jembatan Graetz pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira PIV pada trafo 15–0–15 V hanya sebesar 21,2 V.</p>

  </details>

  <details>
  <summary><h3>B. Topologi Jembatan Graetz (4 Dioda) dan Jatuh Tegangan 2V_F</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas penyearah sinkron berbasis MOSFET untuk tegangan rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan jalur arus bolak-balik pada empat dioda jembatan serta keunggulannya dalam mengurangi PIV.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada tiap setengah siklus, dua dioda menghantar secara seri dan dua dioda lainnya memblokir balik.</li>
<li>Tidak memerlukan transformator bertap tengah (pemanfaatan belitan sekunder lebih optimal).</li>
<li>Jatuh tegangan konduksi total: 2 · V_F (sekitar 1,6–2,0 V untuk pasangan 1N4007 pada beban penuh).</li>
<li>PIV per dioda lebih rendah: hanya PIV = V_p − V_F ≈ V_p (setengah dari center-tap!).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyearah jembatan Graetz menyusun empat dioda dalam konfigurasi belah ketupat sehingga kedua polaritas AC diarahkan searah melalui beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gambarkan arah arus untuk setengah siklus positif (D1–D2 aktif) dan negatif (D3–D4 aktif).</li><li>Hitung tegangan puncak beban DC setelah dua jatuh tegangan: V_p(out) = V_p − 2·V_F.</li><li>Verifikasi PIV masing-masing dioda = V_p − V_F dan pilih rating V_RRM dengan margin aman.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 12 V RMS (V_p = 16,97 V) dihubungkan ke jembatan empat dioda 1N4007 (V_F ≈ 0,9 V per dioda pada 0,8 A). Tegangan puncak setelah jembatan adalah 16,97 − 1,8 = 15,17 V. PIV tiap dioda hanya ≈ 16,1 V. Latihan: Mengapa jembatan 4 dioda tidak cocok bila catu sumber AC hanya 2 V RMS? [Jawaban: jatuh tegangan 2·V_F ≈ 1,4 V membuang separuh tegangan puncak 2,83 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyearah sinkron berbasis MOSFET untuk tegangan rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari masalah titik referensi ground ganda saat mengukur dengan osiloskop (perhatikan catatan Auburn ELEC 2210).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan penjepit arde osiloskop ke terminal negatif keluaran jembatan saat sumber AC juga terhubung ke arde (menyebabkan hubung singkat satu dioda!).</p>

  </details>

  <details>
  <summary><h3>C. Efisiensi, Faktor Riak, dan Frekuensi Riak Gelombang Penuh</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup penyearah 3-fasa 6-pulsa industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan angka kinerja penyearah gelombang penuh terhadap setengah gelombang tanpa filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Nilai rata-rata ideal: V_dc = 2·V_p / π ≈ 0,637 · V_p (dua kali lipat <em>half-wave</em>).</li>
<li>Nilai RMS ideal: V_rms = V_p / √2 ≈ 0,707 · V_p.</li>
<li>Faktor bentuk FF = (V_p/√2)/(2V_p/π) = π/(2√2) ≈ 1,111 → faktor riak r = √(1,111² − 1) ≈ 0,483 (48,3%).</li>
<li>Efisiensi ideal: η = (8/π²) ≈ 81,1%; frekuensi riak dasar f_r = 2 · f_sumber (100 Hz di sistem 50 Hz).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyearah gelombang penuh menggandakan frekuensi riak dasar (2·f_sumber) sekaligus menekan faktor riak alami dari 121% menjadi 48,3%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung V_dc = 2·V_p / π dan V_rms = V_p / √2 untuk beban resistif tanpa filter.</li><li>Bandingkan faktor riak r = 0,483 dan efisiensi ideal 81,1% terhadap target desain.</li><li>Gunakan frekuensi riak f_r = 2·f_sumber (100 Hz atau 120 Hz) ketika beralih ke perhitungan filter kapasitor Bab 12.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal AC 50 Hz dengan V_p = 20 V masuk ke jembatan ideal. V_dc = 40 / π ≈ 12,73 V, V_rms = 20 / √2 ≈ 14,14 V, dan frekuensi riak keluaran 100 Hz. Latihan: Jika efisiensi ideal adalah 81,1%, berapa daya DC pada beban 10 Ω dari sumber tersebut? [Jawaban: P_dc = V_dc² / R_L = 12,73² / 10 ≈ 16,2 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyearah 3-fasa 6-pulsa industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar dimensi kapasitor filter pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggandakan frekuensi f_r menjadi 100 Hz (50 Hz × 2) saat menghitung filter kapasitor gelombang penuh.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan Rugi Daya dan Pemilihan Seri 1N4001–1N4007</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pendingin heatsink aluminium untuk modul jembatan 25 A–50 A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus rata-rata dan rugi panas per dioda di dalam jembatan serta menjustifikasi pemilihan seri 1N4007.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tiap dioda dalam jembatan hanya menghantar setengah waktu: I_F(AV,dioda) = I_dc / 2.</li>
<li>Rugi daya per dioda ≈ V_F · (I_dc / 2); total rugi daya jembatan ≈ 2 · V_F · I_dc.</li>
<li>Contoh biaya/stok modern: harga 1N4007 (1000 V) hampir identik dengan 1N4001 (50 V), sehingga 1N4007 sering distandarkan untuk satu BOM.</li>
<li>Batas daya puncak: jembatan empat 1N4007 mampu menyalurkan arus beban DC hingga ~2 A (masing-masing 1 A rata-rata) jika disipasi panas memadai.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada penyearah jembatan, arus beban DC terbagi waktu sama rata di antara dua pasang dioda sehingga tiap dioda menanggung arus rata-rata 0,5 · I_dc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus rata-rata per dioda: I_d(AV) = I_dc / 2.</li><li>Periksa V_F pada arus puncak aktual di <em>datasheet</em>, lalu hitung P_d ≈ V_F · I_d(AV) (atau memakai r_d dan I_RMS).</li><li>Pastikan total panas jembatan P_tot = 4 · P_d dapat dibuang keluar kotak alat tanpa menaikkan T_A melebihi batas <em>derating</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jembatan 1N4007 menyalurkan I_dc = 1,0 A (tiap dioda I_d(AV) = 0,5 A, V_F ≈ 0,9 V). Rugi daya tiap dioda ≈ 0,45 W, total panas 4 dioda ≈ 1,8 W. Kenaikan suhu sendiri tiap dioda (R_θJA = 50 °C/W) ≈ 22,5 °C. Latihan: Bila arus beban I_dc = 2,0 A, berapa I_d(AV) per dioda dan apakah aman? [Jawaban: 1,0 A per dioda — tepat di batas absolut 1N4007 pada T_A = 75 °C; lebih baik naik ke seri 3 A seperti 1N5408].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendingin heatsink aluminium untuk modul jembatan 25 A–50 A.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman langsung untuk studi kasus catu daya linier di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang empat dioda 1N4007 rapat tanpa jarak kaki pada papan kecil sambil mengalirkan arus beban penuh 2 A.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Perbandingan Center-Tap vs Jembatan Graetz</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas konverter buck/<em>flyback</em> <em>switching</em> modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan pemilihan topologi berdasarkan tegangan keluaran, efisiensi, dan biaya komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jumlah dioda: Center-Tap = 2, Jembatan = 4.</li>
<li>Tegangan PIV per dioda: Center-Tap = 2·V_p, Jembatan = V_p.</li>
<li>Jatuh tegangan konduksi: Center-Tap = 1·V_F, Jembatan = 2·V_F.</li>
<li>Pemanfaatan transformator: Jembatan lebih ringkas dan ekonomis karena tidak perlu tap tengah.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan antara center-tap dan jembatan ditentukan oleh kompromi antara jatuh tegangan konduksi (1·V_F vs 2·V_F) dan biaya/ukuran transformator serta rating PIV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk tegangan rendah (&lt;6 V) dengan trafo CT tersedia, pertimbangkan center-tap demi efisiensi jatuh tegangan 1·V_F.</li><li>Untuk tegangan sedang-tinggi (≥12 V) dan ukuran trafo ringkas, pilih topologi jembatan Graetz.</li><li>Periksa kebutuhan catu daya ganda (±V): gabungkan trafo CT dengan jembatan 4 dioda.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem catu daya 24 V DC / 1 A lebih ideal memakai jembatan Graetz + trafo 20 V tunggal daripada trafo CT 20–0–20 V yang jauh lebih besar dan berat, karena kehilangan ekstra 1·V_F (~0,9 V) hanya mengurangi tegangan sebesar 3% dari puncak 28,3 V. Latihan: Topologi mana yang lebih baik untuk catu 5 V tegangan sangat rendah? [Jawaban: center-tap (bila tidak memakai penyearah sinkron) karena memangkas rugi jatuh tegangan dioda hingga separuhnya].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konverter buck/<em>flyback</em> <em>switching</em> modern.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan topologi penyearah dasar sebelum masuk ke analisis filter di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan trafo CT untuk jembatan Graetz tetapi tetap menghubungkan tap tengah ke arde beban tanpa maksud membuat catu ganda ±V.</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Filter Kapasitor, Riak Tegangan, dan Arus Lonjakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku kapasitor filter besar di keluaran penyearah, perhitungan riak tegangan V_r(pp), penyempitan sudut konduksi, serta arus puncak berulang dan *inrush*.</p>


  <details>
  <summary><h3>A. Pendekatan Linier Riak Tegangan Puncak-ke-Puncak (V_r(pp))</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemodelan ESR kapasitor elektrolitik frekuensi tinggi di atas 10 kHz.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus praktis kapasitansi filter dari laju pengosongan muatan Q = C·V selama selang antar-puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Asumsi pendekatan segitiga: kapasitor meluruh hampir linier selama periode riak T_r = 1/f_r.</li>
<li>Rumus baku: V_r(pp) ≈ I_dc / (f_r · C) = V_dc / (f_r · R_L · C).</li>
<li>Tegangan rata-rata DC praktis: V_dc ≈ V_p(out) − V_r(pp) / 2.</li>
<li>Tegangan riak RMS (gelombang segitiga): V_r(rms) ≈ V_r(pp) / (2√3).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Riak puncak-ke-puncak (V_r(pp)) adalah selisih antara tegangan maksimum pengisian puncak dan tegangan minimum sesaat sebelum dioda kembali menghantar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi riak dasar f_r (50/60 Hz untuk <em>half-wave</em>, 100/120 Hz untuk <em>full-wave</em>).</li><li>Hitung kapasitansi minimum dari target riak: C = I_dc / (f_r · V_r(pp)).</li><li>Verifikasi tegangan DC minimum V_min = V_p(out) − V_r(pp) masih memenuhi tegangan dropout regulator hilir.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jembatan 50 Hz (f_r = 100 Hz) mengeluarkan puncak V_p(out) = 15,2 V untuk beban I_dc = 0,5 A dengan batas riak V_r(pp) ≤ 1,5 V. Maka C ≥ 0,5 / (100 × 1,5) = 3.333 µF (gunakan 4.700 µF standar). Dengan 4.700 µF, riak aktual ≈ 1,06 V_pp dan V_min ≈ 14,14 V (cukup untuk regulator LM7812 dengan dropout 2 V!). Latihan: Berapa V_r(rms) untuk riak segitiga 1,06 V_pp? [Jawaban: 1,06 / (2√3) ≈ 0,306 V_rms].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan ESR kapasitor elektrolitik frekuensi tinggi di atas 10 kHz.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam studi kasus catu daya 12 V di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus V_r(pp) = I_dc/(f_r·C) tanpa memeriksa apakah tegangan V_min turun di bawah kebutuhan regulator linier.</p>

  </details>

  <details>
  <summary><h3>B. Penyempitan Sudut Konduksi dan Arus Puncak Berulang (I_FM)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sirkuit koreksi faktor daya aktif (PFC).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dioda penyearah berkapasitor besar mengalami pulsa arus puncak berlipat kali lipat dari arus beban DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Karena tegangan kapasitor tetap tinggi, dioda hanya menghantar dalam jendela sudut sempit Δθ di dekat puncak sinus.</li>
<li>Pendekatan sudut konduksi: Δθ ≈ √(2 · V_r(pp) / V_p(out)) (dalam radian).</li>
<li>Untuk menjaga muatan rata-rata I_dc, arus puncak pengisian mencapai I_FM ≈ I_dc · (1 + π · √(2·V_p(out)/V_r(pp))).</li>
<li>Semakin besar kapasitor C (makin kecil riak), semakin sempit pulsa arus dan semakin tinggi I_FM!</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut konduksi sempit terjadi saat kapasitor filter mempertahankan tegangan mendekati puncak sehingga dioda hanya mengalirkan arus dalam pulsa pendek beramplitudo besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung rasio tegangan puncak terhadap riak: V_p(out) / V_r(pp).</li><li>Perkirakan sudut konduksi Δθ ≈ √(2 · V_r(pp) / V_p(out)) rad dan arus puncak I_FM.</li><li>Pastikan I_FM dan I_RMS dioda tetap aman secara termal (periksa suku r_d·I_RMS² dari Bab 3).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jembatan dengan V_p(out) = 15 V, I_dc = 0,5 A, dan riak sangat kecil V_r(pp) = 0,5 V. Rasio V_p/V_r = 30. Sudut konduksi hanya Δθ ≈ √(2 × 0,5 / 15) = √(1/15) ≈ 0,258 rad (~14,8°!), dan estimasi arus puncak I_FM ≈ 0,5 × (1 + π√60) ≈ 12,7 A teoretis (diredam di dunia nyata oleh resistansi belitan trafo dan ESR). Latihan: Mengapa menaikkan kapasitor filter 10× lipat tanpa alasan bisa memperburuk pemanasan dioda & trafo? [Jawaban: pulsa arus puncak I_FM dan I_RMS naik tajam sehingga rugi I²R belitan & r_d·I_RMS² meningkat].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit koreksi faktor daya aktif (PFC).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak buruk arus pulsa terhadap faktor daya transformator.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor 47.000 µF secara berlebihan pada adaptor kecil 1 A tanpa mengevaluasi arus puncak dioda.</p>

  </details>

  <details>
  <summary><h3>C. Arus Lonjakan Awal (Inrush Current) Saat Penyalaan</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sirkuit soft-start relay bypass untuk catu daya kilowatt.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bahaya arus pengisian awal kapasitor kosong pada momen t = 0 ketika tegangan jala-jala sedang di puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada saat start-up, tegangan kapasitor V_C(0) = 0 sehingga terlihat seperti hubung singkat sesaat.</li>
<li>Arus puncak dibatasi hanya oleh resistansi total jalur: R_tot = R_belitan + R_dioda + R_ESR.</li>
<li>Rumus puncak: I_inrush(max) ≈ (V_p − 2·V_F) / R_tot.</li>
<li>Evaluasi terhadap rating I_FSM (8,3 ms) pada <em>datasheet</em> dioda (1N4007: 30 A).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus inrush adalah pulsa arus transien besar yang mengalir untuk mengisi kapasitor filter kosong sesaat setelah daya AC pertama kali dinyalakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Taksir resistansi total jalur (resistansi sekunder trafo + ESR kapasitor + R_s dioda).</li><li>Hitung I_inrush(max) = (V_p − n·V_F) / R_tot pada sudut fasa terburuk (90°).</li><li>Jika I_inrush mendekati atau melampaui I_FSM dioda, tambahkan thermistor NTC atau resistor pembatas seri.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Trafo 18 V RMS (V_p = 25,5 V) dihubungkan ke jembatan 1N4007 dan kapasitor kosong 4.700 µF dengan R_tot = 1,2 Ω. Arus lonjakan awal sesaat I_inrush ≈ (25,5 − 1,8) / 1,2 ≈ 19,8 A (masih di bawah batas I_FSM 30 A untuk pulsa 8,3 ms). Latihan: Hitung konstanta waktu pengisian τ = R_tot · C untuk rangkaian tersebut. [Jawaban: 1,2 × 0,0047 ≈ 5,64 ms].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit soft-start relay bypass untuk catu daya kilowatt.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung rating I_FSM Bab 3 ke perancangan catu daya nyata Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi terburuk penyalaan tepat di puncak sinus 90° saat menguji daya tahan dioda.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Riak 50 Hz vs 60 Hz dan Half-Wave vs Full-Wave</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup desain catu daya SMPS frekuensi 100 kHz.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pengaruh frekuensi jala-jala regional (50 Hz Indonesia vs 60 Hz Amerika) pada ukuran kapasitor.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada daya dan target riak yang sama, sistem 50 Hz membutuhkan kapasitor 20% lebih besar dibanding sistem 60 Hz.</li>
<li>Rasio ukuran kapasitor: <em>Half-Wave</em> 50 Hz = 100%, <em>Full-Wave</em> 50 Hz = 50%, Full-Wave 60 Hz = 41,7%.</li>
<li>Pentingnya merancang produk universal berdasarkan frekuensi terendah (50 Hz).</li>
<li>Implikasi pada waktu hold-up (penyimpanan energi sesaat ketika listrik kedip).</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi jala-jala menentukan interval pengosongan kapasitor T_r = 1/f_r; semakin rendah frekuensi, semakin besar kapasitansi yang dibutuhkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan frekuensi terburuk (50 Hz untuk produk universal) dalam semua rumus filter.</li><li>Kalikan dengan 2 untuk topologi gelombang penuh (f_r = 100 Hz).</li><li>Periksa ulang riak apabila produk hanya diuji di jaringan 60 Hz tetapi akan dipakai di Indonesia (50 Hz).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catu daya jembatan dirancang untuk beban 1 A dengan target V_r(pp) = 1 V. Di sistem 60 Hz (f_r = 120 Hz), cukup C = 1/120 ≈ 8.333 µF. Bila unit tersebut dibawa ke Indonesia (50 Hz, f_r = 100 Hz), riak naik 20% menjadi 1,2 V_pp sehingga butuh minimal 10.000 µF. Latihan: Berapa riak bila unit tersebut dipakai pada <em>half-wave</em> 50 Hz? [Jawaban: 1 / (50 × 0,00833) = 2,4 V_pp — naik 2,4×!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain catu daya SMPS frekuensi 100 kHz.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan langsung dengan kondisi standar listrik PLN 220 V / 50 Hz di Indonesia.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji purwarupa hanya dengan angka literatur buku Amerika (60 Hz / 120 Hz) tanpa menyesuaikan ke 50 Hz / 100 Hz.</p>

  </details>

  <details>
  <summary><h3>E. Dampak Kapasitor terhadap Tegangan Minimum dan Arus Riak Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis kapasitor keramik MLCC tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kapasitor elektrolitik tidak mengalami pemanasan berlebih akibat arus riak RMS yang melampaui ratingnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setiap kapasitor elektrolitik memiliki rating maksimum I_ripple(RMS) pada 100/120 Hz dan suhu 85/105 °C.</li>
<li>Pemanasan internal kapasitor: P_ESR = I_ripple(RMS)² · ESR.</li>
<li>Memakai dua kapasitor lebih kecil secara paralel menurunkan ESR total separuhnya sekaligus menggandakan batas arus riak.</li>
<li>Menjaga jarak fisik kapasitor dari komponen panas seperti dioda dan resistor daya.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus riak kapasitor (I_ripple) adalah arus AC efektif (RMS) yang keluar-masuk kapasitor filter setiap siklus pengisian dan pengosongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Estimasikan atau simulasikan I_ripple(RMS) kapasitor filter (umumnya 1,5–2,5× I_dc pada penyearah berkapasitor).</li><li>Bandingkan dengan rating arus riak 100/120 Hz pada <em>datasheet</em> kapasitor.</li><li>Pilih seri kapasitor bersuhu 105 °C bila berada di dalam penutup catu daya hangat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor 4.700 µF memiliki ESR = 0,08 Ω dan dilewati arus riak I_ripple(RMS) = 1,2 A. Disipasi panas internalnya adalah P_ESR = 1,2² × 0,08 ≈ 0,115 W. Bila rating I_ripple hanya 1,0 A, kapasitor akan cepat kering dan membengkak. Memasang dua 2.200 µF paralel berbagi arus masing-masing ~0,6 A dan memangkas panas total menjadi setengahnya! Latihan: Mengapa umur elektrolitik berkurang separuh tiap kenaikan suhu 10 °C (aturan Arrhenius)? [Jawaban: laju penguapan elektrolit melalui segel karet meningkat eksponensial terhadap suhu].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kapasitor keramik MLCC tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pilihan komponen pasif filter ke keandalan termal Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa nilai kapasitansi (µF) dan rating tegangan (V) saat membeli kapasitor filter tanpa membaca rating arus riak.</p>

  </details>

  <details>
  <summary><h3>F. Filter RC dan LC Tambahan untuk Peredaman Riak Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain regulator <em>switching</em> buck/boost atau filter aktif berbasis op-amp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan efektivitas penambahan tahap filter RC pasif maupun LC (choke-input) setelah kapasitor reservoir guna menekan riak tegangan DC pada beban sensitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rugi tegangan DC akibat resistansi seri R_f pada filter RC: ΔV_DC = I_DC · R_f.</li>
<li>Rasio peredaman riak harmonik fundamental pada filter RC: V_r(out)/V_r(in) ≈ 1 / √[1 + (ω_r · R_f · C₂)²] dengan ω_r = 2π·2f_line untuk penyearah gelombang penuh.</li>
<li>Filter LC menggunakan induktor seri L yang menahan perubahan arus (X_L = ω_r·L) tanpa jatuh tegangan DC sebesar filter RC.</li>
<li>Trade-off ukuran fisik, bobot inti besi, serta resonansi LC terhadap frekuensi riak 100 Hz / 120 Hz.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter RC pasca-penyearah adalah jaringan pelewat rendah satu kutub yang dipasang setelah kapasitor filter utama; filter LC mengganti resistor seri dengan induktor guna menurunkan rugi daya DC dan faktor riak sekaligus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung frekuensi sudut riak dasar ω_r (2πf untuk setengah gelombang, 4πf untuk gelombang penuh).</li><li>Pada filter RC, pilih R_f berdasarkan batas jatuh tegangan DC maksimum: R_f ≤ ΔV_DC(max) / I_DC.</li><li>Tentukan kapasitor tahap kedua C₂ untuk target rasio atenuasi A_r = V_r(in) / V_r(out): C₂ ≈ √(A_r² − 1) / (ω_r · R_f).</li><li>Pada filter LC, verifikasi frekuensi potong f_c = 1 / (2π√(LC₂)) berada jauh di bawah frekuensi riak (f_c ≤ 0,2·f_r) dan cek arus saturasi inti induktor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyearah jembatan 50 Hz (f_r = 100 Hz, ω_r = 628,3 rad/s) dengan I_DC = 0,2 A menghasilkan V_r(in) = 1,5 V_pp. Dipasang filter RC dengan R_f = 10 Ω (jatuh DC = 2 V) dan C₂ = 1000 µF. Karena ω_r·R_f·C₂ = 628,3 × 10 × 0,001 = 6,283, maka V_r(out) ≈ 1,5 / √(1 + 39,48) = 0,236 V_pp. Latihan: Berapa disipasi daya panas pada resistor R_f = 10 Ω? [Jawaban: P = I_DC² · R_f = 0,2² × 10 = 0,4 W; gunakan rating minimal 1 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain regulator <em>switching</em> buck/boost atau filter aktif berbasis op-amp.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis filter kapasitor tunggal di Bab 12 sebelum masuk ke regulasi Zener pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih R_f terlalu besar sehingga tegangan keluaran turun drastis saat arus beban meningkat, atau mengabaikan disipasi daya I_DC²·R_f pada resistor filter.</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Regulasi Tegangan dan Proteksi Menggunakan Dioda Zener</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan lengkap shunt regulator berbasis dioda Zener dengan perhitungan resistor seri *worst-case*, disipasi daya, regulasi garis/beban, dan pembatas tegangan.</p>


  <details>
  <summary><h3>A. Prinsip Kerja Shunt Regulator Zener</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup regulator linear aktif seri tiga-pin seperti LM7805.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana dioda Zener menjaga tegangan beban hampir konstan dengan menyerap kelebihan arus sumber.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda Zener dipasang paralel (shunt) dengan beban R_L dan diseri resistor pembatas R_s.</li>
<li>Hukum arus Kirchhoff (KCL): I_s = I_Z + I_L, dengan I_s = (V_in − V_Z) / R_s.</li>
<li>Ketika I_L berkurang, I_Z otomatis meningkat untuk menjaga arus total I_s dan tegangan V_Z stabil.</li>
<li>Syarat regulasi: arus Zener harus selalu bertahan pada I_Z(min) ≤ I_Z ≤ I_Z(max).</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shunt regulator Zener adalah penstabil tegangan paralel yang mempertahankan tegangan keluaran tetap sebesar V_Z dengan mengalihkan kelebihan arus masukan ke arde.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan keluaran V_Z, rentang tegangan masukan [V_in,min, V_in,max], dan rentang arus beban [I_L,min, I_L,max].</li><li>Pilih I_Z(min) di atas arus lutut <em>datasheet</em> (umumnya ≥ I_ZK atau 10% dari I_Z,max).</li><li>Hitung batas bawah dan atas arus Zener untuk memastikan regulasi tidak putus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator 5,1 V menerima V_in = 12 V melalui R_s = 330 Ω. Arus sumber I_s = (12 − 5,1)/330 ≈ 20,9 mA. Jika beban menarik I_L = 10 mA, maka I_Z = 10,9 mA. Jika beban dilepas (I_L = 0), seluruh 20,9 mA dialihkan ke Zener (P_Z = 5,1 × 0,0209 ≈ 107 mW). Latihan: Apa yang terjadi bila beban menarik 25 mA? [Jawaban: tegangan jatuh di bawah V_Z menjadi 12 − 0,025×330 = 3,75 V sehingga Zener keluar dari daerah breakdown].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regulator linear aktif seri tiga-pin seperti LM7805.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus dasar untuk analisis worst-case di Subbab 13.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan dioda Zener langsung paralel sumber 12 V tanpa resistor seri R_s (langsung terbakar).</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan Resistor Seri R_s pada Kondisi Worst-Case</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup toleransi resistor ±5% (dapat diintegrasikan dengan mempersempit rentang R_s).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rentang resistansi R_s yang aman sekaligus menjamin regulasi di seluruh variasi sumber dan beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas atas R_s (kondisi regulasi terberat: V_in minimum dan I_L maksimum): R_s(max) = (V_in,min − V_Z) / (I_Z,min + I_L,max).</li>
<li>Batas bawah R_s (kondisi disipasi terberat: V_in maksimum dan I_L minimum): R_s(min) = (V_in,max − V_Z) / (I_Z,max + I_L,min).</li>
<li>Desain valid hanya bila R_s(min) ≤ R_s(max); pilih nilai standar E24 di dalam rentang ini (lebih dekat ke R_s,max untuk hemat daya).</li>
<li>Evaluasi disipasi daya maksimum R_s: P_Rs(max) = (V_in,max − V_Z)² / R_s.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain worst-case memastikan dioda Zener tidak pernah keluar dari daerah regulasi maupun melampaui batas daya termal pada kombinasi ekstrem tegangan masukan dan arus beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung R_s(max) menggunakan V_in,min, I_L,max, dan I_Z,min.</li><li>Hitung R_s(min) menggunakan V_in,max, I_L,min, dan I_Z,max (telah didiskon <em>derating</em> suhu).</li><li>Pilih nilai standar E24 yang memenuhi R_s(min) ≤ R_s ≤ R_s(max), lalu cek daya P_Rs(max) dan P_Z(max).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rancang regulator 5,1 V (BZX55C5V1, P_max aman = 0,35 W → I_Z,max = 68 mA, I_Z,min = 5 mA) untuk V_in = 10–14 V dan I_L = 0–25 mA. R_s(max) = (10 − 5,1)/(0,005 + 0,025) = 163,3 Ω. R_s(min) = (14 − 5,1)/(0,068 + 0) = 130,9 Ω. Pilih R_s = 150 Ω (E24). Cek daya R_s terburuk: (14 − 5,1)² / 150 = 0,528 W → wajib resistor minimal 1 W (margin ≈ 2×)! Latihan: Berapa I_Z(max) aktual saat V_in = 14 V dan I_L = 0? [Jawaban: 8,9 / 150 = 59,3 mA → P_Z = 5,1 × 0,0593 = 0,303 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup toleransi resistor ±5% (dapat diintegrasikan dengan mempersempit rentang R_s).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti studi kasus BZX55C5V1 di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor 0,25 W untuk R_s hanya karena perhitungan daya nominal pada V_in rata-rata tampak kecil.</p>

  </details>

  <details>
  <summary><h3>C. Disipasi Daya P_Z(max) Saat Beban Terlepas (No-Load)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup rangkaian regulator Zener berpenguat transistor (series-pass).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skenario disipasi daya terburuk pada dioda Zener dan mengevaluasi kenaikan suhu sambungannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Daya terburuk pada shunt regulator terjadi justru saat beban dilepas (I_L = 0) dan V_in maksimum.</li>
<li>P_Z(max) = V_Z · I_Z(max) = V_Z · (V_in,max − V_Z) / R_s.</li>
<li>Hitung suhu sambungan: T_j = T_A + P_Z(max) · R_θJA (BZX55: 300 K/W).</li>
<li>Bandingkan P_Z(max) terhadap daya ter-<em>derating</em> pada suhu lingkungan aktual.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beban kosong (open load) merupakan kondisi paling panas bagi shunt regulator karena seluruh arus sumber yang semula menuju beban dialihkan ke dioda Zener.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Asumsikan I_L = 0 pada kondisi V_in = V_in,max untuk mencari I_Z(max).</li><li>Hitung P_Z(max) = V_Z · I_Z(max).</li><li>Verifikasi T_j = T_A + P_Z(max) · R_θJA ≤ T_j(max) − 25 °C (margin keandalan).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada desain R_s = 150 Ω, V_in,max = 14 V, V_Z = 5,1 V, kondisi tanpa beban menghasilkan P_Z(max) = 0,303 W. Dengan BZX55 (R_θJA = 300 K/W) di T_A = 50 °C, T_j = 50 + (0,303 × 300) = 140,9 °C (masih di bawah 175 °C, margin 34 °C). Latihan: Apa yang terjadi pada efisiensi daya shunt regulator saat I_L = 0? [Jawaban: efisiensi 0% karena seluruh daya P_in = 14 × 0,0593 = 0,83 W dibuang sebagai panas].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rangkaian regulator Zener berpenguat transistor (series-pass).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi termal dari Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji suhu regulator Zener hanya ketika beban maksimum terhubung (padahal saat beban maksimum Zener justru paling dingin).</p>

  </details>

  <details>
  <summary><h3>D. Regulasi Garis (Line Regulation) dan Regulasi Beban (Load Regulation)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis PSRR pada IC regulator LDO.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan tegangan keluaran menggunakan model resistansi dinamik r_z.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Regulasi garis (pembagi tegangan r_z terhadap R_s): ΔV_out / ΔV_in = r_z / (R_s + r_z).</li>
<li>Regulasi beban: ΔV_out / ΔI_L = −(R_s || r_z) ≈ −r_z (karena biasanya r_z &lt;&lt; R_s).</li>
<li>Semakin kecil r_z (Z_ZT pada <em>datasheet</em>), semakin baik regulasi garis dan beban.</li>
<li>Pengaruh riak masukan: riak pada V_in diredam oleh faktor r_z / (R_s + r_z).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regulasi garis mengukur seberapa kecil perubahan V_out akibat variasi tegangan masukan ΔV_in, sedangkan regulasi beban mengukur perubahan V_out akibat variasi arus beban ΔI_L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai resistansi dinamik Z_ZT (r_z) dari <em>datasheet</em> pada arus kerja I_Z.</li><li>Hitung faktor peredaman garis: Line Reg = r_z / (R_s + r_z).</li><li>Hitung perubahan tegangan beban: ΔV_out = −ΔI_L · (R_s || r_z).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Regulator memakai R_s = 150 Ω dan Zener 5,1 V dengan r_z = 25 Ω. Faktor regulasi garis adalah 25/(150 + 25) ≈ 0,143 (143 mV/V). Jika V_in naik 2 V, V_out naik ~0,286 V. Untuk regulasi beban, bila I_L berubah +10 mA, V_out turun sekitar 10 mA × (150 || 25) = 10 mA × 21,4 Ω ≈ 0,214 V. Latihan: Bagaimana menurunkan peredaman riak 143 mV/V menjadi lebih baik tanpa menaikkan panas Zener terlalu tinggi? [Jawaban: pilih Zener dengan r_z lebih kecil atau gunakan IC regulator seri].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis PSRR pada IC regulator LDO.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas praktis penggunaan Zener dibanding IC regulator modern.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan Zener 5,1 V dengan R_s kecil memiliki regulasi setara IC referensi presisi 0,05%.</p>

  </details>

  <details>
  <summary><h3>E. Zener sebagai Pembatas Tegangan Input dan Proteksi Transien Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup desain TVS array ESD IEC 61000-4-2 multi-kanal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan Zener tunggal atau back-to-back untuk membatasi lonjakan tegangan pada pin input rangkaian sensitif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Konfigurasi tunggal: menjepit tegangan positif di +V_Z dan tegangan negatif di −0,7 V (bias maju).</li>
<li>Konfigurasi back-to-back (dua Zener seri berlawanan): menjepit simetris pada ±(V_Z + 0,7 V) untuk sinyal AC.</li>
<li>Kebutuhan resistor seri pembatas R_prot untuk menyerap lonjakan tegangan input.</li>
<li>Keterbatasan Zener sinyal kecil: kapasitansi C_j relatif tinggi sehingga kurang cocok untuk jalur data berkecepatan ratusan Mbps.</li>
<li>Sumber: <a href="https://www.onsemi.com/pub/collateral/hbd854-d.pdf">onsemi HBD854 Zener & TVS Design Handbook</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Zener clamp membatasi amplitudo tegangan masuk pada suatu batas aman (V_Z) sambil menyerap energi transien terbatas melalui resistor seri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_Z sedikit di atas tegangan sinyal kerja normal agar Zener tidak memotong puncak sinyal sah.</li><li>Pasang resistor seri R_prot untuk membatasi arus lonjakan: I_peak = (V_surge − V_Z) / R_prot.</li><li>Periksa apakah kapasitansi Zener membebani impedansi sumber sinyal frekuensi tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melindungi input ADC 0–5 V dengan resistor seri R_prot = 10 kΩ dan Zener 5,1 V. Bila terjadi kesalahan sambung +12 V DC, arus dijepit pada (12 − 5,1)/10k = 0,69 mA (daya Zener hanya 3,5 mW — sangat aman!). Namun pada jalur sinyal 4,8 V dekat lutut V_Z, arus bocor Zener dapat memicu galat pembacaan ADC. Latihan: Apa bentuk tegangan jepitan bila dua Zener 5,1 V dipasang back-to-back seri pada input AC 10 V_p? [Jawaban: terpotong simetris pada ±(5,1 + 0,7) = ±5,8 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain TVS array ESD IEC 61000-4-2 multi-kanal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep breakdown Bab 6 ke rangkaian pemotong/<em>clipper</em> pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang Zener 5,1 V pada pin ADC 5 V presisi tanpa memeriksa arus bocor pra-lutut di dekat 4,5–5,0 V.</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Rangkaian Pemotong (Clipper), Penjepit (Clamper), dan Pengali Tegangan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas rangkaian pembentuk gelombang berbasis dioda PN: *<em>clipper</em>* seri/paralel, *<em>clamper</em>* penggeser level DC, dan pengali tegangan AC-ke-DC.</p>


  <details>
  <summary><h3>A. Clipper Seri dan Paralel Tanpa Bias</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup limiter aktif presisi op-amp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis pemotongan salah satu polaritas gelombang menggunakan dioda sinyal tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Clipper</em> seri: dioda seri antara sumber dan beban; memblokir setengah siklus yang membuat dioda bias balik.</li>
<li><em>Clipper</em> paralel: dioda paralel beban; memangkas tegangan pada ≈ +0,7 V (atau −0,7 V) saat bias maju.</li>
<li>Pemilihan resistor seri R pada <em>clipper</em> paralel agar arus puncak (V_p − V_F)/R tetap aman.</li>
<li>Aplikasi: penghapus lonjakan Polaritas negatif atau pembentuk pulsa dasar.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Clipper</em> (limiter) adalah rangkaian dioda yang memangkas bagian gelombang masukan di atas atau di bawah ambang tegangan tertentu tanpa mengubah bagian lainnya secara berarti.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi polaritas dioda untuk menentukan setengah siklus mana yang diteruskan atau dipotong.</li><li>Pada <em>clipper</em> paralel, hitung tegangan batas V_clip = ±V_F dan arus puncak I_p = (V_p − V_F) / R.</li><li>Pastikan impedansi beban R_L &gt;&gt; R agar tidak terjadi penurunan amplitudo akibat pembagi tegangan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Clipper</em> paralel positif memakai R = 1 kΩ dan 1N4148 (V_F = 0,7 V) dengan input sinus ±5 V. Setengah siklus positif terpotong rata di +0,7 V (arus puncak 4,3 mA), sedangkan setengah siklus negatif lolos penuh hingga −5 V. Latihan: Berapa batas keluaran bila dua 1N4148 dipasang anti-paralel pada rangkaian yang sama? [Jawaban: terpotong simetris di ±0,7 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup limiter aktif presisi op-amp.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sebelum menambahkan sumber bias DC di Subbab 14.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan resistor seri pada <em>clipper</em> paralel sehingga arus sumber langsung membakar dioda.</p>

  </details>

  <details>
  <summary><h3>B. Clipper Berbias Simetris dan Asimetris</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proteksi ESD on-chip di dalam silikon IC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengatur ambang pemotongan pada tegangan spesifik ±(V_bias + V_F) untuk proteksi sinyal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Menambahkan baterai/rel tegangan bias V_B seri dengan dioda menggeser ambang potong menjadi V_B + V_F.</li>
<li><em>Clipper</em> ganda berbias (slicer): memotong kedua puncak pada batas +V_pos dan −V_neg berbeda.</li>
<li>Mengganti baterai dengan rel catu daya (misalnya +3,3 V dan GND) untuk proteksi pin mikrokontroler.</li>
<li>Periksa kecepatan pemulihan: pakai dioda cepat 1N4148 untuk sinyal digital MHz.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Clipper</em> berbias menggabungkan dioda dengan sumber tegangan referensi DC agar titik pemotongan bergeser tepat ke tegangan V_ref + V_F.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan batas atas V_hi dan batas bawah V_lo yang diizinkan untuk rangkaian hilir.</li><li>Setel tegangan bias V_B+ = V_hi − V_F dan V_B− = V_lo + V_F.</li><li>Hitung arus puncak lonjakan dan pastikan rel bias mampu menyerap arus (sinking) tanpa melonjak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Input audio ±10 V dibatasi menuju tahap berikutnya memakai <em>clipper</em> ganda berbias +2,3 V dan −1,3 V dengan 1N4148 (V_F = 0,7 V). Puncak positif terpotong di +2,3 + 0,7 = +3,0 V dan puncak negatif terpotong di −1,3 − 0,7 = −2,0 V. Latihan: Berapa keluaran jika input masuk +1,5 V? [Jawaban: lolos utuh +1,5 V karena kedua dioda sedang bias balik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi ESD on-chip di dalam silikon IC.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan keunggulan kapasitansi rendah 1N4148 dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang <em>clipper</em> ke rel catu positif berkapasitansi kecil yang tidak mampu menyerap arus lonjakan sehingga tegangan rel ikut naik.</p>

  </details>

  <details>
  <summary><h3>C. Clamper DC (DC Restorer) dan Syarat Konstanta Waktu RC &gt;&gt; T</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemulihan level hitam video analog profesional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggeser seluruh bentuk gelombang AC ke atas atau ke bawah sumbu nol tanpa mengubah bentuk puncak-ke-puncaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Komponen inti: kapasitor kopling seri C, dioda paralel D, dan resistor pelepasan beban R.</li>
<li>Syarat utama: konstanta waktu τ = R · C ≥ 5·T hingga 10·T (dengan T = 1/f adalah periode gelombang).</li>
<li><em>Clamper</em> positif (katoda ke atas): menggeser puncak negatif ke −V_F sehingga sinyal berayun antara −V_F hingga V_pp − V_F.</li>
<li><em>Clamper</em> negatif (anoda ke atas): menggeser puncak positif ke +V_F sehingga sinyal berayun antara −(V_pp − V_F) hingga +V_F.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Clamper</em> (DC restorer) adalah rangkaian RC–dioda yang menambahkan offset tegangan DC ke sinyal AC sehingga salah satu ekstrem puncaknya terkunci pada level referensi tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung periode gelombang masukan T = 1 / f.</li><li>Pilih nilai C dan R agar konstanta waktu pengosongan τ = R · C ≥ 10 · T (mencegah kemiringan/tilt gelombang kotak).</li><li>Verifikasi polaritas dioda dan hitung rentang keluaran akhir dengan memperhitungkan jatuh V_F.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang kotak ±5 V (V_pp = 10 V) berfrekuensi 1 kHz (T = 1 ms) dimasukkan ke <em>clamper</em> positif dengan 1N4148 (V_F = 0,7 V). Agar τ ≥ 10 ms, dengan R = 100 kΩ pilih C ≥ 0,1 µF (gunakan 1 µF → τ = 100 ms). Keluaran berayun antara −0,7 V dan +9,3 V (V_pp tetap 10 V!). Latihan: Apa yang terlihat di osiloskop jika τ = 0,1 ms (&lt;&lt; T)? [Jawaban: kapasitor cepat meluruh sehingga sinyal terdistorsi menjadi bentuk pulsa terdiferensiasi tajam].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemulihan level hitam video analog profesional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman langsung bagi topologi pengganda tegangan di Subbab 14.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai konstanta waktu RC terlalu kecil sehingga gelombang persegi melandai tajam.</p>

  </details>

  <details>
  <summary><h3>D. Pengganda Tegangan (Voltage Doubler Villard/Greinacher)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup desain multiplier Cockcroft–Walton 10+ tingkat tegangan tinggi kV.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghasilkan tegangan DC mendekati 2·V_p dari sumber AC tanpa menaikkan jumlah lilitan transformator.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Topologi Greinacher/<em>half-wave</em> doubler: satu tahap <em>clamper</em> (C1–D1) diikuti detektor puncak (D2–C2).</li>
<li>Pada siklus negatif C1 terisi hingga V_p − V_F; pada siklus positif C2 terisi hingga 2·V_p − 2·V_F.</li>
<li>PIV setiap dioda wajib ≥ 2·V_p (tahan dua kali puncak masukan).</li>
<li>Kelemahan: regulasi tegangan buruk pada arus beban besar; cocok untuk bias rendah mA atau tegangan tinggi ringan.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengganda tegangan adalah kombinasi bertingkat <em>clamper</em> dan detektor puncak yang menghasilkan tegangan keluaran DC mendekati kelipatan bilangan bulat dari tegangan puncak AC masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan keluaran tanpa beban: V_out(0) ≈ 2 · (V_p − V_F).</li><li>Pastikan rating tegangan C1 ≥ V_p dan C2 ≥ 2·V_p dengan margin ≥25%.</li><li>Verifikasi V_RRM kedua dioda ≥ 2 × (2·V_p) untuk keandalan aman.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber AC 12 V RMS (V_p = 16,97 V) masuk ke voltage doubler memakai 1N4007 (V_F ≈ 0,8 V). Tanpa beban, keluaran mendekati 2 × (16,97 − 0,8) ≈ 32,3 V DC. Rating minimum kapasitor C1 adalah 25 V dan C2 adalah 50 V. Latihan: Berapa PIV tiap dioda pada rangkaian tersebut? [Jawaban: ≈ 2 × 16,97 = 33,9 V].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain multiplier Cockcroft–Walton 10+ tingkat tegangan tinggi kV.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep <em>clamper</em> (14.C) dan penyearah puncak (Bab 10–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor keluaran C2 dengan rating tegangan hanya sebesar V_p (kapasitor langsung meledak).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Efisiensi, Impedansi Keluaran, dan Keselamatan Pengali Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup standar keselamatan isolasi medis IEC 60601.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kapan pengali tegangan lebih baik daripada mengganti transformator atau memakai konverter boost.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Impedansi keluaran pengganda bertambah pesat seiring bertambahnya jumlah tingkat N.</li>
<li>Tegangan riak pada doubler setengah gelombang mengikuti f_r = f_s (50 Hz), bukan 2·f_s.</li>
<li>Risiko sengatan listrik tetap berbahaya meskipun arus keluaran kecil bila C2 menyimpan energi E = ½CV².</li>
<li>Aturan praktis: pasang resistor bleeder paralel C2 untuk mengosongkan muatan saat alat dimatikan.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistor bleeder adalah resistor bernilai tinggi (misalnya 100 kΩ–1 MΩ) yang dipasang paralel kapasitor tegangan tinggi agar muatan tersimpan meluruh aman saat catu daya dimatikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung energi tersimpan kapasitor keluaran: E = 0,5 · C · V².</li><li>Tentukan resistor bleeder R_b agar waktu peluruhan aman (t ≈ 5·R_b·C) selesai dalam beberapa detik.</li><li>Hitung rugi daya siaga bleeder P_b = V² / R_b untuk memastikan tidak membebani sumber.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitor C2 = 100 µF pada tegangan 32 V menyimpan E = 0,5 × 10⁻⁴ × 32² ≈ 51 mJ. Dengan resistor bleeder R_b = 47 kΩ, waktu pengosongan 5τ = 5 × 47×10³ × 10⁻⁴ ≈ 23,5 s dan rugi daya siaga hanya 32² / 47.000 ≈ 22 mW. Latihan: Mengapa pengali tegangan tidak cocok menyuplai beban motor 1 A? [Jawaban: penurunan tegangan akibat pengisian bertingkat sangat besar dan membutuhkan kapasitor sangat besar].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup standar keselamatan isolasi medis IEC 60601.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain pembentuk gelombang Bab 14 ke aspek keselamatan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahaya muatan sisa kapasitor keluaran pengganda tegangan setelah steker dicabut.</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Aplikasi Switching, Logika Dioda, dan Freewheeling</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan dioda PN sebagai sakelar sinyal digital (logika AND/OR), proteksi polaritas balik, serta dioda *<em>freewheeling</em>* penekan lonjakan induktif.</p>


  <details>
  <summary><h3>A. Gerbang Logika Dioda (DRL: OR dan AND) serta Batasnya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas desain gerbang internal CMOS/TTL lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis fungsi logika OR dan AND sederhana dari dioda dan resistor serta penurunan level logikanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gerbang OR dioda: anoda dihubungkan ke input, katoda bersama menuju resistor pull-down ke GND.</li>
<li>Gerbang AND dioda: katoda dihubungkan ke input, anoda bersama menuju resistor pull-up ke V_CC.</li>
<li>Kelemahan utama: setiap tingkat logika menggeser tegangan keluaran sebesar ±V_F (~0,7 V) tanpa penguatan arus.</li>
<li>Batas bertingkat: tidak cocok disambung seri lebih dari 2 tahap tanpa buffer transistor/IC.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Logika dioda-resistor (DRL) membentuk operasi Boolean dasar dengan memanfaatkan kondisi bias maju dan balik dioda sebagai sakelar arah arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Susun tabel kebenaran untuk semua kombinasi tegangan masukan (0 V dan V_CC).</li><li>Hitung keluaran nyata pada kondisi aktif: V_OH(OR) = V_CC − V_F dan V_OL(AND) = V_F.</li><li>Bandingkan terhadap ambang logika tahap berikutnya (misalnya V_IL(max) TTL = 0,8 V) untuk memastikan margin derau.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gerbang AND dua dioda 1N4148 pada suplai 5 V dengan pull-up 10 kΩ. Jika A = 0 V dan B = 5 V, D1 menghantar sehingga keluaran terkunci di ≈ 0,7 V. Bila input disambung ke gerbang TTL (V_IL,max = 0,8 V), margin derau hanya tersisa 0,1 V — sangat tipis! Latihan: Jika dua gerbang AND dioda diseri, berapa level logika nol keluaran akhir? [Jawaban: ~1,4 V, sudah melampaui batas LOW pada TTL maupun CMOS 5 V!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain gerbang internal CMOS/TTL lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara nyata keterbatasan dioda sebagai elemen logika tanpa penguat.</p>

  <h4>Kesalahan umum</h4>
  <p>Merangkai beberapa tingkat logika dioda bertingkat tanpa memperhatikan hilangnya margin derau akibat akumulasi V_F.</p>

  </details>

  <details>
  <summary><h3>B. Dioda Freewheeling (Flyback) pada Beban Induktif</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pembuangan energi menggunakan TVS + Zener cepat untuk relay industri kecepatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme lonjakan tegangan induktif dan bagaimana dioda paralel melindungi sakelar transistor/MOSFET.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Hukum induktor: V_L = −L · (di/dt); memutus arus seketika memicu tegangan balik ratusan hingga ribuan volt.</li>
<li>Dioda <em>freewheeling</em> dipasang anti-paralel melintasi koil relay/solenoida (katoda ke rel positif).</li>
<li>Saat sakelar mati, arus koil terus bersirkulasi melalui dioda sehingga tegangan koil terjepit di ≈ −V_F.</li>
<li>Kompromi waktu lepas (release time): konstanta waktu L/R yang panjang memperlambat pelepasan kontak relay.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dioda <em>freewheeling</em> (<em>flyback</em>) menyediakan jalur tertutup bagi arus induktor saat sakelar utama dibuka, mencegah terjadinya lonjakan tegangan destruktif L·di/dt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan polaritas dioda terpasang bias balik selama koil diberi daya normal (katoda ke V_CC).</li><li>Pilih rating arus lonjakan I_FM dioda ≥ arus kerja steady-state koil I_coil.</li><li>Pilih rating tegangan balik V_RRM ≥ 2 × V_CC (dan gunakan dioda cepat untuk beban PWM).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koil relay 12 V DC (R_coil = 240 Ω, L = 100 mH) menarik arus I = 50 mA. Tanpa dioda, memutus arus dalam 1 µs dapat menghasilkan lonjakan |V_L| ≈ 0,1 × (0,05 / 10⁻⁶) = 5.000 V (merusak transistor!). Dengan 1N4148/1N4007 anti-paralel, lonjakan terjepit di ~0,8 V di atas V_CC (kolektor hanya melihat ~12,8 V). Latihan: Mengapa 1N4007 cukup untuk relay mekanik lambat tetapi buruk untuk PWM motor DC 20 kHz? [Jawaban: relay hanya mati sesekali sehingga t_rr 1N4007 tidak masalah, tetapi di PWM 20 kHz t_rr memicu rugi <em>switching</em> besar dan panas].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuangan energi menggunakan TVS + Zener cepat untuk relay industri kecepatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti studi kasus proteksi koil relay 24 V pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda <em>freewheeling</em> terbalik (anoda ke rel positif) sehingga menimbulkan hubung singkat langsung saat sakelar aktif.</p>

  </details>

  <details>
  <summary><h3>C. Proteksi Polaritas Balik: Dioda Seri vs Crowbar</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sirkuit ideal diode controller berbasis MOSFET P-channel/N-channel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dua metode proteksi baterai/adaptor terbalik dari sisi jatuh tegangan, arus, dan kebutuhan sekering.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dioda seri: dipasang pada jalur suplai positif; memblokir penuh saat polaritas terbalik tanpa putus sekering.</li>
<li>Kelemahan dioda seri: jatuh tegangan kontinu V_F dan panas P = V_F · I_load.</li>
<li>Dioda <em>crowbar</em> (paralel): bias balik saat normal; saat polaritas terbalik langsung menghantar berat untuk memutus sekering seri.</li>
<li>Pemilihan rating I_FSM <em>crowbar</em> wajib jauh melampaui batas arus putus sekering.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proteksi <em>crowbar</em> paralel tidak menimbulkan jatuh tegangan saat operasi normal, tetapi wajib dipasangkan dengan sekering seri agar dioda tidak terbakar saat salah sambung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk beban kecil (&lt;0,5 A) yang toleran jatuh ~0,8 V, gunakan dioda seri tunggal (misal 1N4007).</li><li>Untuk beban besar yang tidak rela kehilangan tegangan, pasang dioda paralel <em>crowbar</em> setelah sekering seri.</li><li>Verifikasi kurva I²t sekering berada di bawah batas peleburan I²t dioda <em>crowbar</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perangkat 12 V / 0,5 A memakai dioda seri 1N4007 (V_F ≈ 0,9 V). Tegangan masuk papan menjadi 11,1 V dan rugi panas dioda 0,45 W. Dengan sistem <em>crowbar</em> + sekering 1 A, rugi daya saat operasi normal 0 W (hanya resistansi sekering kecil). Latihan: Apa bahaya terbesar memasang dioda crowbar tanpa sekering? [Jawaban: jika adaptor terbalik, dioda memikul arus hubung singkat penuh hingga meledak/terbakar dan bisa memicu kebakaran PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit ideal diode controller berbasis MOSFET P-channel/N-channel.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan pilihan proteksi praktis pada daftar periksa desain Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dioda sinyal 1N4148 sebagai <em>crowbar</em> proteksi adaptor 12 V / 2 A.</p>

  </details>

  <details>
  <summary><h3>D. Steering Diode pada Catu Daya Redundan (OR-ing)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup IC ideal-diode OR-ing controller server.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan dua sumber DC (misalnya adaptor dinding dan baterai cadangan) agar tidak saling mengalirkan arus balik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dua dioda dipasang seri dengan masing-masing sumber menuju simpul beban bersama (katoda bertemu).</li>
<li>Sumber bertegangan lebih tinggi otomatis menyuplai beban sementara dioda sumber lebih rendah berada dalam bias balik.</li>
<li>Transisi mulus tanpa jeda ketika sumber utama dicabut.</li>
<li>Perhitungan penurunan tegangan dan rugi daya pada jalur beban.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OR-ing dioda mengisolasi dua atau lebih sumber daya paralel sehingga mencegah aliran arus balik dari sumber bertegangan tinggi ke sumber bertegangan rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan nominal masing-masing sumber (misal adaptor 5,5 V vs baterai 4,2 V).</li><li>Pilih dioda dengan rating I_F(AV) ≥ arus beban maksimum dan V_RRM ≥ tegangan sumber tertinggi.</li><li>Verifikasi tegangan di beban setelah jatuh V_F dari kedua cabang masih dalam rentang kerja sistem.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Adaptor 12,0 V dan baterai cadangan 11,1 V dihubungkan melalui dua 1N4007 menuju beban 0,4 A (V_F ≈ 0,85 V). Saat adaptor hidup, beban menerima 11,15 V dan dioda baterai memblokir selisih 0,85 V. Saat listrik mati, dioda baterai langsung mengambil alih dan beban menerima 10,25 V tanpa reset. Latihan: Apa yang terjadi jika kedua sumber bertegangan sama persis tanpa OR-ing dioda? [Jawaban: arus balik dapat mengisi berlebih atau merusak baterai].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup IC ideal-diode OR-ing controller server.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan prinsip bias maju/balik Bab 3 dan Bab 5 dalam sistem nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghitung jatuh V_F ganda bila masih ada dioda proteksi seri tambahan di hilir.</p>

  </details>

  <details>
  <summary><h3>E. Sakelar Sinyal AC/DC dan Pembatas Laju Switching</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sakelar PIN diode RF daya tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan dioda sinyal cepat sebagai sakelar jalur analog atau pemilih pita frekuensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada bias maju (I_D = 10 mA), resistansi dinamik 1N4148 turun menjadi ≈ 2,6 Ω (ditambah R_s) sehingga sinyal AC lewat.</li>
<li>Pada bias balik, resistansi melompat ke orde MΩ dan kapasitansi C_j ≤ 4 pF mengisolasi sinyal.</li>
<li>Keterbatasan: adanya kebocoran kapasitif X_Cj pada frekuensi sangat tinggi.</li>
<li>Pengaruh transien turn-on dan turn-off (t_rr ≤ 4–8 ns).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sakelar dioda sinyal memanfaatkan perbedaan impedansi ekstrim antara keadaan bias maju (r_d beberapa ohm) dan bias balik (MΩ paralel beberapa pF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung r_d = nV_T / I_DC saat keadaan ON dan bandingkan dengan impedansi sumber/beban.</li><li>Hitung reaktansi isolasi X_Cj = 1/(2πfC_j) saat keadaan OFF pada frekuensi sinyal tertinggi.</li><li>Pastikan sinyal AC cukup kecil agar tidak membalik bias DC dioda selama operasi ON.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal AC 1 MHz beramplitudo kecil melewati sakelar 1N4148 (C_j = 4 pF). Saat ON (I_DC = 10 mA, n = 1), r_d ≈ 2,6 Ω (redaman sangat kecil terhadap beban 1 kΩ). Saat OFF, X_Cj = 1/(2π×10⁶×4×10⁻¹²) ≈ 39,8 kΩ (isolasi terhadap beban 1 kΩ ≈ −32 dB). Latihan: Mengapa isolasi memburuk menjadi hanya −12 dB pada 10 MHz? [Jawaban: X_Cj turun 10× menjadi ≈ 3,98 kΩ].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sakelar PIN diode RF daya tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep r_d (Bab 7), C_j (Bab 8), dan t_rr (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dioda sakelar untuk sinyal AC besar yang amplitudonya melampaui arus bias DC.</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Studi Kasus Perancangan dan Pemilihan Dioda dari Datasheet</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan lima studi kasus terintegrasi ujung-ke-ujung yang menggabungkan perhitungan elektrik, termal, serta pemilihan part number nyata dari <em>datasheet</em> pabrikan.</p>


  <details>
  <summary><h3>A. Studi Kasus 1: Catu Daya DC Linier 12 V / 0,5 A (1N4007)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemilihan IC regulator <em>switching</em> buck.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tahap penyearah jembatan dan filter kapasitor untuk menyuplai regulator linier 12 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: jaringan 220 V / 50 Hz (+10% toleransi), keluaran 12 V DC / 0,5 A lewat regulator linier (dropout 2 V).</li>
<li>Pemilihan trafo: sekunder 12 V RMS → V_p = 16,97 V (atau 18,67 V saat +10%; turun ke 15,27 V saat −10%).</li>
<li>Pemilihan dioda: 4× 1N4007 (1000 V, 1 A) dengan V_F ≈ 0,85 V → jatuh 2·V_F ≈ 1,7 V.</li>
<li>Filter kapasitor: target riak ≤ 1,0 V_pp pada 100 Hz → C = 0,5/(100×1,0) = 5.000 µF (gunakan 4.700 µF/35 V).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perancangan catu daya linier yang andal wajib memeriksa tegangan terburuk rendah (drop-out regulator) sekaligus tegangan terburuk tinggi (disipasi termal & rating kapasitor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek V_min pada jaringan −10%: 15,27 − 1,7 − 1,06 = 12,51 V (terlalu ketat untuk 14 V!) → naikkan sekunder trafo ke 15 V RMS.</li><li>Ulangi dengan 15 V RMS (−10%: V_p = 19,1 V): V_min = 19,1 − 1,7 − 1,06 = 16,34 V (&gt;14 V, lolos!).</li><li>Cek panas dioda: I_d(AV) = 0,25 A → P_d ≈ 0,21 W per dioda → ΔT ≈ 10,5 °C (sangat dingin dan aman).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan trafo 15 V RMS, saat jala-jala +10% (16,5 V RMS), V_p = 23,3 V sehingga tegangan DC tanpa beban di kapasitor ≈ 21,6 V — memilih kapasitor 35 V memberi margin aman &gt;60%. Inrush pada R_tot = 1,5 Ω adalah (23,3 − 1,7)/1,5 ≈ 14,4 A (&lt;30 A I_FSM). Latihan: Berapa disipasi panas ekstra pada regulator linier 12 V saat V_in = 20 V dan I_dc = 0,5 A? [Jawaban: (20 − 12) × 0,5 = 4,0 W — wajib heatsink!].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan IC regulator <em>switching</em> buck.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3, Bab 5, Bab 11, dan Bab 12 dalam satu alur kerja nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih trafo 12 V RMS tanpa memeriksa kondisi tegangan PLN turun −10% dan jatuh 2·V_F jembatan.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Clipper Pulsa 10 MHz (1N4148 vs 1N4007)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis integritas sinyal jalur transmisi 50 Ω.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan secara kuantitatif respons gelombang kotak 10 MHz antara dioda sinyal cepat dan penyearah standar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: pulsa 0–5 V berfrekuensi 10 MHz (periode 100 ns, lebar pulsa 50 ns) melewati <em>clipper</em> resistor 1 kΩ.</li>
<li>Kandidat 1 (1N4148): C_j ≤ 4 pF, t_rr ≤ 4–8 ns.</li>
<li>Kandidat 2 (1N4007): C_j ≈ 15 pF (di 4 V; lebih besar di 0 V), t_rr orde mikrodetik.</li>
<li>Evaluasi waktu naik (10–90% ≈ 2,2·R·C) dan distorsi bentuk pulsa.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/81857/1n4148.pdf">Vishay 1N4148 <em>Datasheet</em> (Doc 81857)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sinyal digital berkecepatan megahertz, kegagalan utama dioda terjadi bukan karena rating tegangan/arus, melainkan akibat C_j dan t_rr.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung konstanta waktu RC akibat kapasitansi dioda: t_r ≈ 2,2 · R · C_j.</li><li>Bandingkan t_r dan t_rr terhadap lebar pulsa (50 ns).</li><li>Pilih kandidat yang menjaga total waktu transisi &lt;20% dari lebar pulsa.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan 1N4148 (C_j = 4 pF, R = 1 kΩ), t_r ≈ 2,2 × 1000 × 4×10⁻¹² = 8,8 ns dan t_rr ≤ 4–8 ns → pulsa 50 ns tetap terlihat tegas. Dengan 1N4007 (C_j ≥ 15 pF dan t_rr ≥ 2.000 ns), dioda tidak sempat memblokir balik sehingga seluruh pulsa 10 MHz rata/terdistorsi parah. Latihan: Jika resistor seri diturunkan menjadi 220 Ω pada 1N4148, berapa t_r perkiraan? [Jawaban: 2,2 × 220 × 4 pF ≈ 1,94 ns].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis integritas sinyal jalur transmisi 50 Ω.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 8 dan Bab 9 pada masalah nyata laboratorium.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua dioda silikon berating 100 V ke atas bisa saling menggantikan pada rangkaian sinyal cepat.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Referensi Regulator Zener 5,1 V (BZX55C5V1)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sirkuit bandgap berpresisi ±0,1%.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang regulator Zener 5,1 V lengkap dengan verifikasi suhu sambungan T_j di lingkungan 60 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: V_in = 11–13 V, V_out = 5,1 V, I_L = 2–15 mA, suhu ruang kotak T_A = 60 °C.</li>
<li>Komponen: BZX55C5V1 (P_tot 500 mW pada 25 °C, R_θJA = 300 K/W, T_j,max = 175 °C).</li>
<li>Daya aman maksimum pada T_A = 60 °C: P_max = (175 − 60)/300 = 383 mW (pakai target aman ≤ 250 mW → I_Z,max ≤ 49 mA).</li>
<li>Pilih I_Z,min = 5 mA agar berada jauh di atas lutut I_ZK.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi termal pada suhu ruang maksimum T_A memastikan komponen BZX55C5V1 tetap memiliki margin umur panjang ketika beban dilepas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung R_s(max) = (11 − 5,1) / (0,005 + 0,015) = 295 Ω.</li><li>Hitung R_s(min) = (13 − 5,1) / (0,049 + 0,002) = 154,9 Ω.</li><li>Pilih standar E24 R_s = 270 Ω, lalu hitung P_Z(max) dan P_Rs(max) pada V_in = 13 V dan I_L = 2 mA.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan R_s = 270 Ω pada V_in = 13 V dan I_L = 2 mA: I_s = (13 − 5,1)/270 = 29,3 mA → I_Z = 27,3 mA → P_Z = 5,1 × 0,0273 = 139 mW. Kenaikan suhu dioda = 0,139 × 300 ≈ 41,7 °C sehingga T_j = 60 + 41,7 = 101,7 °C (margin sangat aman 73 °C!). Daya resistor P_Rs = 7,9² / 270 = 0,231 W → pakai resistor 0,5 W atau 1 W. Latihan: Apa yang terjadi bila beban terlepas total (I_L = 0)? [Jawaban: I_Z = 29,3 mA → P_Z = 149 mW → T_j = 104,7 °C, masih sangat aman].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit bandgap berpresisi ±0,1%.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung teori Bab 4, Bab 6, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor 270 Ω rating 0,25 W yang bekerja pada 92% kapasitas (0,231 W) di ruang bersuhu 60 °C.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Proteksi Koil Relay 24 V DC dan Transistor Driver</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sirkuit RC <em>snubber</em> kontak AC 220 V relay.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih dioda <em>freewheeling</em> dan menghitung waktu pelepasan magnetik koil relay industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Spesifikasi: koil relay 24 V DC, R_coil = 600 Ω (I_coil = 40 mA), L_coil = 300 mH.</li>
<li>Kandidat dioda: 1N4148 (100 V, 200 mA) vs 1N4007 (1000 V, 1 A).</li>
<li>Tegangan kolektor-emitor transistor saat mati: V_CE = 24 V + V_F ≈ 24,8 V (jauh di bawah rating 40–60 V transistor).</li>
<li>Waktu lepas induktif (dengan dioda saja): τ = L / R_coil = 0,3 / 600 = 0,5 ms (konstan hingga ~5τ).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan dioda <em>freewheeling</em> untuk koil relay memperhatikan arus tunak koil I_coil, rating tegangan balik V_RRM terhadap V_CC, serta pengaruh konstanta waktu L/R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus koil I_coil = V_CC / R_coil dan pastikan I_F(AV) dioda ≥ 2 × I_coil.</li><li>Pastikan V_RRM dioda ≥ 2 × V_CC (≥48 V untuk sistem 24 V; kedua 1N4148 dan 1N4007 memenuhi).</li><li>Verifikasi bila perlu percepatan rilis kontak relay (tambahkan resistor kecil atau Zener seri).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baik 1N4148 (I_F = 200 mA, V_RRM = 100 V) maupun 1N4007 (I_F = 1 A, V_RRM = 1000 V) aman secara elektrik untuk relay 40 mA / 24 V. Memilih 1N4007 memberi margin lebih besar terhadap lonjakan transien jalur suplai 24 V industri. Latihan: Berapa energi magnetik yang diserap dioda setiap kali relay dimatikan? [Jawaban: E = 0,5 · L · I² = 0,5 × 0,3 × 0,04² = 0,24 mJ].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sirkuit RC <em>snubber</em> kontak AC 220 V relay.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 15.B pada perangkat otomasi standar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi koil 0,24 mJ berbahaya bagi 1N4148 sementara mengabaikan lonjakan tegangan tanpa dioda.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Audit Termal Akhir Berbasis Margin Suhu Sambungan</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup simulasi CFD termal 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan evaluasi daya konduksi, daya bocor balik, dan daya <em>switching</em> ke dalam satu tabel keputusan termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Total daya dioda: P_total = P_F + P_R + P_rr.</li>
<li>Kenaikan suhu: ΔT_j = P_total · R_θJA (sesuaikan dengan kondisi panjang kaki dan luas tembaga PCB).</li>
<li>Aturan <em>derating</em> aman industri: target T_j ≤ 0,8 × T_j(max) atau margin minimal 25–30 °C.</li>
<li>Pengaruh penutup tertutup rapat (kenaikan suhu internal +15 hingga +30 °C di atas suhu kamar).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit termal total menggabungkan semua mekanisme rugi daya agar perancang dapat mendeteksi komponen panas sebelum papan masuk tahap produksi massal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jumlahkan rugi konduksi (P_F), rugi bocor balik (P_R), dan rugi <em>switching</em> (P_rr).</li><li>Tentukan suhu udara maksimum di dalam kotak produk (T_A,max).</li><li>Hitung T_j = T_A,max + P_total · R_θJA dan putuskan LULUS/REVISI berdasarkan margin ≥25 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu dioda penyearah (R_θJA = 50 °C/W, T_j,max = 150 °C) di dalam kotak 55 °C memiliki P_F = 1,0 W, P_R = 0,02 W, dan P_rr = 0,08 W (total 1,10 W). Maka T_j = 55 + (1,10 × 50) = 110 °C (margin 40 °C → LULUS). Bila diletakkan di ruang mesin 90 °C, T_j menjadi 145 °C (margin hanya 5 °C → WAJIB naik kelas paket/arus!). Latihan: Berapa P_total maksimum agar margin suhu tetap 30 °C di T_A = 60 °C? [Jawaban: (150 − 30 − 60) / 50 = 1,2 W].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi CFD termal 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian perancangan terapan sebelum masuk ke pemodelan SPICE di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu PCB di ruang ber-AC 22 °C terbuka lalu mengasumsikan aman di dalam kotak tertutup.</p>

  </details>

  <details>
  <summary><h3>F. Studi Kasus Proteksi Polaritas Terbalik dan Rugi Daya</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas proteksi polaritas berbasis MOSFET P-channel maupun dioda Schottky (sesuai batas cakupan buku).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pemilihan dioda PN seri untuk proteksi polaritas terbalik pada suplai DC tegangan rendah beserta perhitungan efisiensi dan kenaikan suhu sambungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rangkaian proteksi seri menempatkan anoda dioda pada terminal positif masukan sehingga arus terblokir otomatis saat baterai atau adaptor terpasang terbalik.</li>
<li>Penurunan efisiensi akibat tegangan maju V_F pada beban DC: η_proteksi = (V_in − V_F) / V_in.</li>
<li>Disipasi daya kontinu P_D = I_load · V_F dan verifikasi kenaikan suhu sambungan ΔT_J = P_D · R_θJA terhadap batas T_J(max).</li>
<li>Kriteria PIV minimum harus melebihi tegangan masukan puncak terbalik ditambah margin keamanan (≥ 2× V_in).</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proteksi polaritas terbalik seri adalah penempatan dioda PN searah jalur arus beban sehingga hanya menghantarkan daya ketika polaritas sumber sesuai dengan yang dirancang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan tegangan sumber V_in, arus beban kontinu I_load, dan suhu ambien maksimum T_A.</li><li>Pilih kandidat dioda PN (mis. 1N4001–1N4007) dengan rating I_F(AV) ≥ 2·I_load dan V_RRM ≥ 2·V_in.</li><li>Baca V_F pada arus kerja I_load dari kurva <em>datasheet</em>, lalu hitung disipasi daya P_D = I_load · V_F.</li><li>Hitung T_J = T_A + P_D · R_θJA; pastikan T_J ≤ T_J(max) − 25 °C untuk margin keandalan termal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suplai 12 V DC, beban 0,5 A, T_A = 40 °C dilindungi seri dengan 1N4004 (V_RRM = 400 V, V_F ≈ 0,85 V pada 0,5 A, R_θJA ≈ 50 °C/W). Rugi daya P_D = 0,5 × 0,85 = 0,425 W, efisiensi jalur 11,15/12 = 92,9%, dan T_J = 40 + 0,425 × 50 = 61,25 °C (aman di bawah 150 °C). Latihan: Jika I_load naik menjadi 1,0 A (V_F = 0,93 V), berapa P_D dan apakah masih di bawah batas arus rata-rata 1N4004? [Jawaban: P_D = 0,93 W; secara arus pas pada batas 1,0 A tanpa margin 2× sehingga disarankan beralih ke dioda 2–3 A].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi polaritas berbasis MOSFET P-channel maupun dioda Schottky (sesuai batas cakupan buku).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pembacaan <em>datasheet</em> di Bab 16 dengan analisis keandalan termal di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai V_F = 0,7 V baku tanpa memeriksa kurva I-V aktual <em>datasheet</em> sehingga meremehkan rugi daya pada arus mendekati rating nominal.</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: Pemodelan SPICE dan Karakterisasi Laboratorium</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan parameter utama model dioda SPICE (DC, AC/transien, dan suhu), cara menyusun simulasi verifikasi, serta teknik pengukuran laboratorium terhadap <em>datasheet</em>.</p>


  <details>
  <summary><h3>A. Parameter DC Model Dioda SPICE (IS, N, RS, BV, IBV)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemodelan parameter noise 1/f (KF, AF).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan parameter fisika dan <em>datasheet</em> langsung ke pernyataan `.model` pada LTspice/SPICE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IS (<em>saturation current</em>, default 10⁻¹⁴ A), N (emission coefficient, default 1), RS (resistansi seri ohmik, default 0 Ω).</li>
<li>BV (reverse <em>breakdown voltage</em>, default tak hingga) dan IBV (arus pada BV, default 10⁻¹⁰ A).</li>
<li>GMIN (konduktansi paralel default 10⁻¹² S untuk membantu konvergensi numerik).</li>
<li>Pentingnya mencocokkan nilai IS, N, RS terhadap grafik I_F–V_F <em>datasheet</em> pada beberapa dekade arus.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model DC sinyal besar SPICE menggabungkan dioda Shockley internal, resistansi seri bulk RS, parameter breakdown BV/IBV, dan konduktansi konvergensi GMIN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tulis kartu model `.model D4007 D(IS=... N=... RS=... BV=1000 IBV=5u)`.</li><li>Jalankan simulasi `.dc` menyapu tegangan V_D dari −BV hingga +1,2 V.</li><li>Bandingkan kurva I–V hasil simulasi terhadap dua atau tiga titik kunci di <em>datasheet</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sintaks model ringkas Zener 5,1 V: `.model D_Z5V1 D(IS=1e-14 N=1.0 RS=10 BV=5.1 IBV=5m)`. Simulasi `.dc` pada I_Z = 5 mA akan menunjukkan tegangan tepat di sekitar 5,1 V + (5 mA × 10 Ω) = 5,15 V. Latihan: Apa akibatnya bila parameter RS dibiarkan 0 Ω pada simulasi arus hubung singkat dioda? [Jawaban: arus meningkat secara eksponensial tak realistis hingga merusak konvergensi simulasi].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan parameter noise 1/f (KF, AF).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan parameter Bab 2 dan Bab 6 langsung ke perangkat lunak simulasi standar industri.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model dioda default `D` tanpa IS/RS/BV nyata lalu menganggap hasilnya akurat untuk perangkat spesifik.</p>

  </details>

  <details>
  <summary><h3>B. Parameter AC dan Transien (CJO, VJ, M, TT, FC)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup pemodelan softness factor t_b/t_a tingkat lanjut yang membutuhkan subcircuit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan model kapasitansi dan waktu pemulihan balik ke dalam kartu `.model` SPICE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>CJO: kapasitansi deplesi nol-bias (F); VJ: potensial sambungan (V); M: grading coefficient (0,33–0,5).</li>
<li>TT: transit time (detik) yang mengontrol kapasitansi difusi C_d sekaligus waktu pemulihan balik t_rr.</li>
<li>FC: fraksi linearitas kapasitansi bias maju (default 0,5).</li>
<li>Perkiraan praktis hubungan awal TT dan t_rr dalam simulasi <em>switching</em>.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter TT (transit time) menentukan berapa banyak muatan minoritas tersimpan saat bias maju sehingga mengendalikan bentuk dan durasi pulsa <em>reverse recovery</em> di simulasi transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Masukkan nilai CJO, VJ, dan M agar kurva C_j vs V_R cocok dengan <em>datasheet</em> (misal 15 pF pada 4 V untuk 1N4007).</li><li>Isi parameter TT sesuai perkiraan kecepatan <em>switching</em> (misal ~2 ns untuk 1N4148, orde µs untuk penyearah standar).</li><li>Jalankan simulasi `.tran` pada rangkaian <em>switching</em> pulsa dengan langkah waktu maksimum kecil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 1N4148, model dasar menyertakan `CJO=4p VJ=0.6 M=0.333 TT=5n` (mengikuti referensi LTwiki: contoh TT = 2 ns, CJO = 2–4 pF). Saat disimulasikan dengan pulsa kotak 10 MHz, transien balik tampak meluruh dalam skala beberapa nanodetik. Latihan: Mengapa langkah waktu maksimum (maximum timestep) pada `.tran` harus diperkecil saat mensimulasikan t_rr? [Jawaban: langkah terlalu lebar akan melompati puncak pulsa I_RM nanodetik].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan softness factor t_b/t_a tingkat lanjut yang membutuhkan subcircuit.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan verifikasi numerik Bab 8 dan Bab 9 sebelum merakit PCB.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan simulasi `.tran` menampilkan lonjakan <em>reverse recovery</em> padahal parameter TT belum diisi (masih 0 detik).</p>

  </details>

  <details>
  <summary><h3>C. Parameter Suhu dan Faktor AREA di SPICE</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas simulasi pemanasan sendiri elektro-termal dinamis terkopel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mensimulasikan perilaku dioda pada berbagai suhu lingkungan dan skala paralel chip.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Parameter suhu: TNOM (suhu referensi pengukuran model, default 27 °C), EG (energi celah pita eV: Si 1,11), dan XTI (eksponen suhu IS, default 3,0).</li>
<li>Perintah `.temp -40 25 85 125` atau `.step temp` menyapu respons rangkaian di seluruh rentang suhu industri.</li>
<li>Faktor pengali AREA: mengalikan IS, CJO, dan IBV dengan AREA serta membagi RS dengan AREA.</li>
<li>Sangat praktis untuk mensimulasikan dua dioda identik paralel (AREA=2).</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor AREA pada deklarasi elemen SPICE menskalakan parameter fisis dioda secara proporsional terhadap luas penampang sambungan PN.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tambahkan `EG=1.11 XTI=3.0` pada model dioda silikon bila suhu operasi jauh dari 27 °C.</li><li>Jalankan `.step temp list -40 25 85 125` untuk mengecek pergeseran V_F dan lonjakan I_R.</li><li>Gunakan faktor skala seperti `D1 A K D4007 2` bila perlu memodelkan area sambungan ganda.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan `EG=1.11 XTI=3.0 TNOM=27`, simulasi `.step temp` pada 1N4148 akan memperlihatkan pergeseran V_F turun ~2 mV/°C saat suhu naik dari 27 °C ke 125 °C (total ≈ −196 mV). Latihan: Jika AREA dinaikkan dari 1 menjadi 2, bagaimana perubahan RS dan CJO? [Jawaban: RS turun separuhnya (0,5×) dan CJO berlipat dua (2×)].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi pemanasan sendiri elektro-termal dinamis terkopel.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi perhitungan analitik suhu dari Bab 4 secara otomatis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira `.temp` secara otomatis memperhitungkan kenaikan suhu sendiri akibat disipasi daya komponen.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran Kurva I–V Menggunakan Osiloskop Mode X–Y dan Shunt</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup kalibrasi NIST untuk instrumentasi curve tracer komersial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun rangkaian uji *curve tracer* sederhana di meja kerja untuk melihat kurva I–V dioda nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sumber AC tegangan rendah (trafo atau generator fungsi sinus 50–100 Hz) melewati resistor shunt seri R_sense.</li>
<li>Kanal X membaca tegangan dioda V_D; Kanal Y membaca tegangan shunt V_shunt (proporsional arus I_D = V_shunt / R_sense).</li>
<li>Perhatikan grounding probe osiloskop: gunakan mode diferensial (CH1 − CH2) atau isolasi sumber AC.</li>
<li>Cara membaca tegangan lutut V_F, kemiringan r_d, dan lutut breakdown Zener secara visual.</li>
<li>Sumber: <a href="https://www.eng.auburn.edu/~niuguof/2210labdev/html/diode.html">Auburn Univ. ELEC 2210 — Diodes & Bridge <em>Rectifier</em> Lab</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Curve tracer sederhana menampilkan grafik langsung arus terhadap tegangan (I_D vs V_D) pada layar osiloskop dengan memetakan tegangan dioda ke sumbu X dan tegangan shunt ke sumbu Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang R_sense non-induktif (misal 100 Ω) seri dengan dioda yang diuji dan sumber AC terisolasi.</li><li>Aktifkan mode tampilan X–Y pada osiloskop dan verifikasi orientasi polaritas (inversi kanal arus bila perlu).</li><li>Catat tegangan lutut maju V_F dan (untuk Zener) tegangan breakdown balik V_Z dari sumbu horizontal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji Zener BZX55C5V1 memakai generator 10 V_p (100 Hz) dan R_sense = 220 Ω. Pada layar X–Y akan terlihat lutut tajam bias maju di ~+0,7 V dan lutut breakdown bias balik di ~−5,1 V dengan arus puncak balik dibatasi (10 − 5,1)/220 ≈ 22 mA. Latihan: Mengapa penting memakai trafo isolasi saat memasang dua probe osiloskop berground sama? [Jawaban: mencegah hubung singkat jalur arde melalui sasis osiloskop].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi NIST untuk instrumentasi curve tracer komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan keselamatan probing (Buku 36) dengan karakterisasi dioda PN.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dua klip ground probe osiloskop di dua simpul berbeda pada untai uji yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Silang Hasil Simulasi, Pengukuran, dan Datasheet</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis statistik Monte Carlo enam-sigma manufaktur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah deviasi antara simulasi, uji lab, dan <em>datasheet</em> masih wajar akibat toleransi produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Toleransi wajar antar-lot produksi: V_F (±50–100 mV), V_Z (±2% atau ±5%), I_R (bisa berbeda 10× di bawah batas maks).</li>
<li>Sumber perbedaan simulasi vs lab: resistansi kontak breadboard, suhu ruang aktual, dan batas akurasi probe.</li>
<li>Format tabel verifikasi: Parameter | <em>Datasheet</em> (min/typ/max) | Simulasi SPICE | Hasil Ukur Lab | Status.</li>
<li>Keputusan desain hanya dinyatakan lulus bila memenuhi kasus terburuk (min/max), bukan sekadar nilai tipikal.</li>
<li>Sumber: <a href="https://ltwiki.org/files/SPICEdiodeModel.pdf">LTwiki — The SPICE Diode Model</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi silang adalah proses pencocokan kuantitatif tiga sumber data—batas <em>datasheet</em>, simulasi numerik, dan pengukuran perangkat keras—untuk mengesahkan keandalan desain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Susun tabel perbandingan berisi minimal V_F, I_R, V_Z (bila Zener), dan waktu transien/riak.</li><li>Jelaskan setiap deviasi &gt;10% (misal akibat suhu ruang, toleransi kapasitor ±20%, atau ESR kabel).</li><li>Catat komponen uji dan nomor revisi <em>datasheet</em> sebagai dokumentasi produksi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran riak jembatan 4.700 µF menunjukkan 1,25 V_pp, sementara simulasi ideal memberi 1,06 V_pp. Selisih +18% ini sangat wajar mengingat kapasitor elektrolitik standar memiliki toleransi kapasitas −20%/+20% (4.700 µF bisa hanya 3.760 µF aktual!). Latihan: Jika I_R ukur adalah 12 nA dan <em>datasheet</em> menulis maks 25 nA, apakah model SPICE 5 nA salah? [Jawaban: tidak, keduanya berada aman di bawah batas maksimum 25 nA].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis statistik Monte Carlo enam-sigma manufaktur.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju tinjauan keandalan akhir pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan 5% antara simulasi dan papan nyata otomatis menandakan kesalahan desain.</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Keandalan, Kesalahan Desain Umum, dan Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum mode kegagalan umum dioda PN, prinsip <em>derating</em> industri, pengaruh tata letak PCB terhadap performa <em>switching</em>, daftar periksa tinjauan desain, dan sintesis peta konsep.</p>


  <details>
  <summary><h3>A. Mode Kegagalan Dioda PN: Hubung Singkat vs Rangkaian Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup analisis kegagalan laboratorium dekapsulasi asam dan SEM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pola kerusakan listrik dan termal pada dioda gagal di lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kelebihan arus/panas (thermal overstress): sambungan silikon meleleh sehingga sering gagal dalam mode hubung singkat (short circuit).</li>
<li>Lonjakan energi ekstrem (lightning/ESD tanpa batas): kawat ikat internal (bond wire) menguap sehingga gagal sebagai rangkaian terbuka (open circuit).</li>
<li>Kelebihan tegangan balik (overvoltage): memicu titik panas lokal (filamentation) dan kebocoran tinggi permanen.</li>
<li>Gejala diagnostik di lapangan: tegangan balik kecil/nol atau drop maju identik dua arah saat diuji multimeter.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Thermal overstress terjadi ketika disipasi daya rata-rata atau pulsa melampaui batas suhu leleh/degradasi sambungan PN (umumnya T_j &gt; 175–200 °C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Putuskan daya dan lakukan uji dioda dua arah menggunakan mode dioda multimeter.</li><li>Hasil 0,0 V di kedua arah menandakan gagal hubung singkat (short); hasil OL di kedua arah menandakan putus terbuka (open).</li><li>Lacak akar masalah (lonjakan tegangan, <em>thermal runaway</em>, atau salah polaritas) sebelum mengganti komponen baru.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah 1N4007 pada catu daya terukur 0,02 V di kedua polaritas dan menyebabkan sekering primer terus putus. Kemungkinan besar terjadi short akibat lonjakan arus inrush atau PIV melampaui batas. Latihan: Mengapa dioda gagal hubung singkat sering merembet merusak transformator bila tidak ada sekering? [Jawaban: hubung singkat membebani langsung belitan sekunder sehingga trafo memanas hebat].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis kegagalan laboratorium dekapsulasi asam dan SEM.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi diagnostik praktis setelah seluruh aplikasi dibahas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti dioda yang rusak dengan unit baru yang sama persis tanpa menyelidiki penyebab lonjakan awalnya.</p>

  </details>

  <details>
  <summary><h3>B. Panduan Derating Industri (Tegangan, Arus, Daya, dan Suhu)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup tabel <em>derating</em> standar militer MIL-HDBK-217F.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan aturan margin aman konservatif agar rangkaian tetap awet di kondisi operasi berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Derating</em> tegangan balik (V_R / V_RRM): maksimal 50–80% dari rating maksimum (≤60% untuk keandalan tinggi).</li>
<li><em>Derating</em> arus maju (I_F / I_F(AV)): maksimal 50–70% dari rating ter-derating suhu.</li>
<li><em>Derating</em> daya disipasi (P_D / P_tot): maksimal 50–60% pada suhu ruang aktual.</li>
<li><em>Derating</em> suhu sambungan (T_j): sisakan minimal 25–30 °C di bawah T_j(max) <em>datasheet</em>.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/85604/bzx55.pdf">Vishay BZX55-Series Zener <em>Datasheet</em> (Doc 85604)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Derating</em> adalah praktik mengoperasikan komponen secara sengaja di bawah batas maksimum absolut <em>datasheet</em> untuk meningkatkan umur pakai dan ketahanan terhadap transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Buat tabel perbandingan nilai operasi terburuk terhadap nilai maksimum <em>datasheet</em>.</li><li>Hitung persentase pembebanan untuk tiap parameter (V_R, I_F, P_D, T_j).</li><li>Naikkan kelas kemasan atau part number apabila ada parameter yang melampaui ambang <em>derating</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dioda Zener 500 mW yang beroperasi pada 450 mW (90% rating) di suhu 25 °C akan cepat mengalami pergeseran nilai V_Z akibat stres termal jangka panjang. Dengan menurunkan beban ke ≤250 mW (50% <em>derating</em>) atau pindah ke paket 1 W (1N4733A), umur pakai meningkat drastis. Latihan: Berapa batas tegangan blok maksimum untuk 1N4004 (400 V) bila memakai aturan derating 70%? [Jawaban: 0,7 × 400 = 280 V puncak].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel <em>derating</em> standar militer MIL-HDBK-217F.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua aturan margin aman dari Bab 3, Bab 4, Bab 5, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang rangkaian tepat pada 95–100% batas maksimum absolut <em>datasheet</em>.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Tata Letak PCB terhadap Induktansi Parasitik dan Termal</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup desain tumpukan multi-layer PCB RF terkendali impedansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan panjang jalur <em>switching</em> cepat serta memperluas pad tembaga pembuang panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setiap 1 mm jalur tembaga PCB menyumbang induktansi parasitik kira-kira ~0,7–1 nH.</li>
<li>Pada laju di/dt cepat (<em>reverse recovery</em>), jalur panjang menciptakan lonjakan tegangan V = L·di/dt dan radiasi EMI.</li>
<li>Untuk dioda daya aksial (DO-41 seperti 1N4007), panas keluar terutama melalui kawat kaki ke pad tembaga PCB.</li>
<li>Kepadatan komponen: beri jarak aman di antara dioda panas dan kapasitor elektrolitik filter.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi parasitik jalur PCB (L_trace) dapat mengubah arus transien <em>reverse recovery</em> yang curam menjadi lonjakan tegangan osilatif berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Minimalkan luas loop arus <em>switching</em> antara dioda <em>freewheeling</em>, kapasitor decoupling, dan sakelar.</li><li>Gunakan bidang tembaga (copper pour) memadai pada pad katoda/anoda dioda daya untuk menurunkan R_θJA.</li><li>Jauhkan komponen peka panas (kapasitor elektrolitik, sensor suhu) dari area pembuangan panas penyearah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jalur sepanjang 25 mm memiliki induktansi ≈ 25 nH. Saat dioda <em>switching</em> cepat mengalami perubahan arus di/dt = 200 A/µs, tegangan lonjakan parasitik mencapai V = 25×10⁻⁹ × 2×10⁸ = 5,0 V! Memangkas jalur menjadi 5 mm menekan lonjakan menjadi 1,0 V. Latihan: Mengapa <em>datasheet</em> 1N4007 mensyaratkan panjang kaki 9,5 mm pada pengukuran R_θJA = 50 °C/W? [Jawaban: kaki logam bertindak sebagai heatsink utama menuju tembaga PCB].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain tumpukan multi-layer PCB RF terkendali impedansi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan fisik perangkat semikonduktor ke praktik layout PCB (Buku 35).</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh dioda jembatan daya menempel tepat di samping kapasitor elektrolitik filter.</p>

  </details>

  <details>
  <summary><h3>D. Daftar Periksa Tinjauan Desain (Design Review Checklist) Dioda PN</h3></summary>
  <p><strong>Catatan:</strong> Tidak menggantikan proses sertifikasi keselamatan produk akhir (UL/CE/SNI).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyediakan daftar periksa operasional satu halaman sebelum skematik dioda PN disetujui untuk produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Polaritas fisik dan simbol skematik sesuai (cincin katoda terverifikasi).</li>
<li>Batas PIV/V_RRM telah dihitung dengan toleransi AC +10% dan <em>derating</em> ≤70–80%.</li>
<li>Arus maju kontinu, lonjakan I_FSM/inrush, dan kapasitas kapasitor filter telah diverifikasi.</li>
<li>Kecepatan <em>switching</em> (t_rr dan C_j) cocok dengan frekuensi sinyal; audit termal T_j menyisakan margin ≥25 °C.</li>
<li>Sumber: <a href="https://www.vishay.com/docs/88503/1n4001.pdf">Vishay 1N4001–1N4007 <em>Datasheet</em> (Doc 88503)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa tinjauan desain adalah alat audit sistematis untuk memastikan tidak ada parameter batas kritis dioda PN yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi ulang semua poin elektrik (V_RRM, I_F, I_FSM, V_F, I_R, t_rr, C_j) terhadap revisi <em>datasheet</em> terbaru.</li><li>Periksa kondisi paling ekstrem: tegangan rendah (−10%), tegangan tinggi (+10%), tanpa beban, dan suhu ruang maksimum.</li><li>Pastikan tidak ada dioda Schottky yang keliru dimodelkan dengan rumus sambungan PN murni (lihat rujukan Bidang 03).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tinjauan desain menemukan satu penyearah 1N4001 (50 V) dipasang pada catu 24 V AC CT (PIV 68 V). Daftar periksa langsung menangkap kesalahan tersebut sebelum papan dicetak, lalu menggantinya dengan 1N4007 (1000 V). Latihan: Mengapa kondisi 'tanpa beban' wajib dicentang khusus pada tinjauan regulator Zener? [Jawaban: karena daya disipasi Zener justru mencapai puncak tertinggi ketika beban dilepas].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan proses sertifikasi keselamatan produk akhir (UL/CE/SNI).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup operasional praktis sebelum sintesis akhir pada Subbab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan tinjauan polaritas footprint PCB saat memindahkan komponen dari breadboard ke skematik.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis Peta Konsep dan Jembatan ke Perangkat Semikonduktor Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup materi dioda Schottky, dioda terowongan Esaki, maupun perangkat optoelektronika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum benang merah buku dari persamaan Shockley hingga aplikasi nyata serta menegaskan posisi buku dalam rumpun.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Alur terpadu: fisika sambungan PN → persamaan Shockley (I_s, n, V_T) → bias maju/balik & breakdown → model DC/AC/t_rr → penyearah, Zener, <em>clipper</em>, dan <em>switching</em>.</li>
<li>Kunci keberhasilan desain: selalu baca kondisi uji <em>datasheet</em> (bukan hanya angka puncak tabel pertama).</li>
<li>Batas buku: dioda Schottky (barier logam-semikonduktor) dipelajari terpisah pada Bidang 03 FISIKA, rumpun Semikonduktor.</li>
<li>Langkah lanjutan dalam rumpun: transistor bipolar (BJT), MOSFET, dan IC penguat analog pada buku berikutnya.</li>
<li>Sumber: <a href="https://www.onsemi.com/download/application-notes/pdf/an-9067.pdf">onsemi AN-9067 Diode <em>Reverse Recovery</em></a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan dioda PN menjadi prasyarat langsung untuk memahami transistor BJT (dua sambungan PN berinteraksi) dan dioda badan parasitik pada MOSFET daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan peta alur buku ini untuk memilih model analisis paling sederhana namun cukup akurat bagi tiap masalah baru.</li><li>Selalu validasi desain penting dengan kombinasi hitungan analitik, simulasi SPICE, dan uji laboratorium.</li><li>Lanjutkan ke studi BJT/MOSFET setelah yakin terhadap hubungan kurva I–V, suhu, dan transien sambungan PN.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika beralih ke analisis transistor BJT NPN, sambungan basis–emitor dimodelkan langsung memakai persamaan Shockley (V_BE ≈ 0,7 V, dV_BE/dT ≈ −2 mV/°C) yang persis sama dengan Bab 2 dan Bab 4 buku ini. Latihan: Sebutkan tiga parameter kunci yang langsung terbawa ke studi body diode MOSFET daya! [Jawaban: tegangan maju V_F, waktu pemulihan balik t_rr, dan muatan tersimpan Q_rr].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup materi dioda Schottky, dioda terowongan Esaki, maupun perangkat optoelektronika.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan struktur Buku 40 dan membuka jalan menuju buku perangkat semikonduktor berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat ke desain MOSFET daya frekuensi tinggi tanpa memahami perilaku pemulihan balik sambungan PN.</p>

  </details>

</details>

