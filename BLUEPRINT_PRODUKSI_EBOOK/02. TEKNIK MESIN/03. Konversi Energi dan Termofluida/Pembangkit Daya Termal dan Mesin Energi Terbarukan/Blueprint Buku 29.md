<h1>Angin yang Berputar: Aerodinamika Bilah dan PLTB</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN | Cabang 03. Konversi Energi dan Termofluida | Rumpun Pembangkit Daya Termal dan Mesin Energi Terbarukan | Nomor Berkas: Blueprint Buku 29.md (No. 190 pada Tracker Bidang 02).</p>

<p><strong>Ringkasan &amp; Posisi Kurikulum:</strong> Blueprint ini menyajikan cetak biru buku teknik mesin tingkat sarjana dan praktisi mengenai pembangkit listrik tenaga bayu (PLTB): sumber energi angin dan statistik Weibull/Rayleigh, geseran angin dan pengukuran sumber daya, teori momentum satu dimensi dan Hukum Betz, rotasi aliran ekor (<em>wake rotation</em>), aerodinamika dua dimensi <em>airfoil</em>, metode <em>Blade Element Momentum</em> (BEM) klasik beserta koreksi Prandtl dan Glauert, perancangan geometri bilah (<em>chord</em> dan puntir), efek tiga dimensi dan aliran tak tunak, klasifikasi HAWT/VAWT, struktur dan material komposit bilah, komponen <em>drivetrain</em>/<em>gearbox</em>/<em>nacelle</em>/<em>yaw</em>/<em>pitch</em>, sistem kendali daya, menara dan fondasi menurut IEC 61400-1:2019, pengujian kinerja daya menurut IEC 61400-12-1:2022, efek <em>wake</em> dan <em>micrositing</em>, perhitungan AEP dan LCOE, studi kasus PLTB Sidrap dan PLTB Tolo 1 Jeneponto, serta dampak lingkungan, emisi kebisingan (IEC 61400-11), keselamatan kerja, dan dekomisioning.</p>

<p><strong>Batas Cakupan:</strong> Fokus utama berada pada prinsip konversi energi mekanis-aerodinamis dan perancangan mesin PLTB skala utilitas darat (<em>onshore</em>). Buku ini <strong>TIDAK</strong> membahas aerodinamika sayap pesawat penuh, <strong>TIDAK</strong> membahas perancangan detail turbin angin kecil/mikro (IEC 61400-2), <strong>TIDAK</strong> membahas perancangan kelistrikan generator, elektronika daya konverter, sistem transmisi, dan proteksi jaringan (cakupan Bidang 04 KELISTRIKAN), serta tidak mengulang pembahasan pembangkit termal dan energi terbarukan lain dalam rumpun yang sama (Buku 25: PLTU, Buku 26: GTCC, Buku 27: Nuklir/PLTN, Buku 28: Geothermal, Buku 30: Surya/PV, Buku 31: Biomassa/Biogas, Buku 32: PLTA, Buku 33: Energi Laut, Buku 34: Penyimpanan Energi Utilitas, Buku 35: Transisi Energi dan Bauran di Indonesia).</p>

<p><strong>Konvensi Satuan &amp; Notasi:</strong> Seluruh besaran memakai satuan SI (m, m/s, kg/m<sup>3</sup>, Pa, N, N&middot;m, W, kW, MW, J, Hz, rad/s, K) kecuali satuan industri lazim seperti rpm, dB(A), dan kWh/MWh untuk keekonomian energi. Koma desimal ditulis mengikuti kaidah Bahasa Indonesia baku.</p>

<h2>Daftar Bab Buku 29</h2>

<details>
<summary><h2>Bab 1: Sumber Energi Angin dan Karakteristik Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan asal-usul sirkulasi angin global dan lokal, konsep energi kinetik aliran udara, pengaruh rapat udara terhadap potensi daya, serta sifat turbulensi dan kekhasan sumber daya angin sebagai input utama bagi PLTB.</p>
  <details>
  <summary><h3>A. Sirkulasi Atmosfer Global dan Sistem Angin Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme terbentuknya angin dari gradien pemanasan surya dan rotasi Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana gradien tekanan, gaya Coriolis, dan efek topografi membentuk angin skala sinoptik serta angin lokal seperti angin darat-laut dan angin lembah-gunung.</p>
  <h4>Poin bahasan</h4><p>Radiasi surya diferensial ekuator-kutub; sel Hadley, Ferrel, dan polar; angin geostropik dan efek gaya Coriolis; pengaruh angin monsun Indonesia pada variabilitas musiman PLTB.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan angin geostropik $v_g$ (m/s), gradien tekanan $\partial p / \partial n$ (Pa/m), rapat udara $\rho$ (kg/m$^3$), parameter Coriolis $f = 2\Omega_B \sin\phi$ (s$^{-1}$), dengan kecepatan sudut Bumi $\Omega_B = 7{,}292\times 10^{-5}$ rad/s dan lintang $\phi$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan geostropik: $v_g = \frac{1}{\rho f}\left|\frac{\partial p}{\partial n}\right|$. Prosedur kualifikasi lokasi: (1) identifikasi rezim angin makro (monsun barat/timur di Nusantara); (2) petakan penghalang orografis; (3) periksa efek percepatan saluran (*speed-up*) di celah bukit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada lintang $-4^\circ$ (Sulawesi Selatan), $f = 2(7{,}292\times 10^{-5})\sin(4^\circ) = 1{,}02\times 10^{-5}$ s$^{-1}$; gaya Coriolis lemah sehingga efek gesekan permukaan dan topografi mendominasi. Latihan: bandingkan besar $f$ di lintang $-4^\circ$ dengan lintang $55^\circ$ (Denmark).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Navier-Stokes atmosfer penuh atau model cuaca numerik WRF; rincian meteorologi lanjut dirujuk ke literatur atmosfer.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi Bab 2 (statistik angin) dan Bab 18 (PLTB Sidrap & Jeneponto); merujuk Manwell et al. (2024) Bab 2 dan Burton et al. (2021) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angin ekuator bersifat geostropik murni seperti di lintang menengah padahal gaya Coriolis mendekati nol di sekitar khatulistiwa.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Energi Kinetik dan Rapat Daya Angin</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan kubik antara kecepatan angin dan daya yang tersedia per satuan luas sapuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya kinetik dan rapat daya angin serta memahami sensitivitas tinggi produksi daya terhadap perubahan kecil kecepatan angin.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik aliran massa udara; laju aliran massa $\dot{m} = \rho A v$; rapat daya angin (*wind power density*, WPD); alasan pemilihan lokasi dengan kecepatan rata-rata sedikit lebih tinggi menghasilkan lonjakan daya besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya angin bebas $P_0$ (W), luas penampang $A$ (m$^2$), kecepatan angin tak terganggu $v$ (m/s), rapat udara $\rho$ (kg/m$^3$), rapat daya angin $WPD = P_0 / A$ (W/m$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_0 = \frac{1}{2}\dot{m}v^2 = \frac{1}{2}\rho A v^3$, sehingga $WPD = \frac{1}{2}\rho v^3$. Karena ketergantungan kubik, rasio daya $P_2/P_1 = (v_2/v_1)^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\rho = 1{,}225$ kg/m$^3$, $v = 8{,}0$ m/s menghasilkan $WPD = 313{,}6$ W/m$^2$, sedangkan $v = 10{,}0$ m/s menghasilkan $612{,}5$ W/m$^2$ (kenaikan 25% kecepatan menaikkan daya 95,3%). Latihan: hitung rasio $WPD$ bila kecepatan naik dari 6,0 m/s menjadi 7,2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Daya $P_0$ adalah daya aliran bebas, bukan daya mekanis atau listrik yang dapat diekstraksi (batas Betz dibahas pada Bab 4).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 4 (Hukum Betz) dan Bab 17 (AEP); merujuk Manwell et al. (2024) Bab 2 dan IEC 61400-1:2019.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rapat daya rata-rata dari kubik kecepatan rata-rata $\bar{v}^3$ alih-alih rata-rata dari kubik kecepatan $\overline{v^3}$.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Ketinggian, Tekanan, dan Temperatur terhadap Rapat Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi rapat udara standar permukaan laut terhadap kondisi iklim tropis dan elevasi lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rapat udara aktual berdasarkan tekanan barometrik dan temperatur ambien serta mengevaluasi koreksi daya turbin.</p>
  <h4>Poin bahasan</h4><p>Kondisi standar ISA ($15\ ^\circ\text{C}$, $101{,}325$ kPa, $\rho_0 = 1{,}225$ kg/m$^3$); penurunan rapat udara di iklim tropis lembap dan dataran tinggi; normalisasi daya terhadap rapat udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan absolut $p$ (Pa), temperatur absolut $T$ (K), konstanta gas spesifik udara kering $R_s = 287{,}058$ J/(kg$\cdot$K), kelembapan relatif $RH$ (persen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan gas ideal udara kering: $\rho = \frac{p}{R_s T}$. Normalisasi kecepatan angin ekuivalen untuk perbandingan kurva daya: $v_n = v \left(\frac{\rho}{\rho_0}\right)^{1/3}$ sesuai IEC 61400-12-1:2022.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di lokasi tropis pesisir dengan $p = 101\,325$ Pa dan $T = 30\ ^\circ\text{C} = 303{,}15$ K, $\rho = 1{,}164$ kg/m$^3$, turun sekitar 5,0% dibanding kondisi standar ISA. Latihan: hitung $\rho$ pada elevasi 1.000 m dpl dengan $p = 89{,}88$ kPa dan $T = 22\ ^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi tekanan uap air jenuh Antoine lengkap dibahas singkat sebagai catatan lanjutan; fokus utama adalah udara kering untuk desain awal mekanikal.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 15 (IEC 61400-12-1:2022) dan Bab 18 (PLTB Sulawesi Selatan); merujuk Manwell et al. (2024) Bab 2 dan IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\rho = 1{,}225$ kg/m$^3$ secara membabi buta pada studi kelayakan lokasi tropis bersuhu $30\text{–}35\ ^\circ\text{C}$ atau perbukitan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Variabilitas Temporal dan Intensitas Turbulensi</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi fluktuasi angin jangka pendek (detik hingga jam) serta dampaknya pada beban kelelahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung intensitas turbulensi dari data anemometer 10 menit dan menafsirkan implikasinya terhadap klasifikasi kelas turbin IEC.</p>
  <h4>Poin bahasan</h4><p>Spektrum van der Hoven (mikro, sinoptik, musiman); fluktuasi turbulensi longitudinal, lateral, dan vertikal; definisi intensitas turbulensi $TI$ dan hubungannya dengan beban *fatigue* bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan angin sesaat $v(t)$ (m/s), rata-rata 10 menit $\bar{v}$ (m/s), simpangan baku $\sigma_v$ (m/s), intensitas turbulensi $TI = \sigma_v / \bar{v}$ (tak berdimensi atau %).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dekomposisi Reynolds: $v(t) = \bar{v} + v'(t)$, $\sigma_v = \sqrt{\frac{1}{N-1}\sum_{i=1}^N (v_i - \bar{v})^2}$, dan $TI = \frac{\sigma_v}{\bar{v}}$. Pada IEC 61400-1:2019 kelas referensi A, B, C memiliki $I_{\text{ref}}$ berturut-turut 0,16; 0,14; dan 0,12.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data 10 menit menunjukkan $\bar{v} = 10{,}0$ m/s dan $\sigma_v = 1{,}4$ m/s sehingga $TI = 0{,}14$ (14%). Latihan: klasifikasikan apakah $TI = 0{,}19$ pada $\bar{v} = 15$ m/s masih berada di bawah batas kelas A menurut NTM IEC 61400-1:2019.</p>
  <h4>Batas Cakupan</h4><p>Analisis deret waktu Fourier/PSD Kaimal dan Mann lengkap tidak diturunkan di sini; penerapannya diringkas pada Bab 14 (IEC 61400-1:2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke Bab 3 (pengukuran menara met mast) dan Bab 14 (kelas turbin IEC); merujuk Burton et al. (2021) Bab 2 dan IEC 61400-1:2019.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan rata-rata jam-an untuk menghitung $\sigma_v$ padahal standar IEC menetapkan jendela statistik 10 menit.</p>
  </details>
  <details>
  <summary><h3>E. Kekhasan Sumber Daya Angin untuk Integrasi Sistem Pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Merangkum karakter intermitensi, ketidakpastian prakiraan, dan implikasi terhadap keekonomian PLTB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik sumber daya angin dengan pembangkit termal dan energi terbarukan lain dalam rumpun yang sama.</p>
  <h4>Poin bahasan</h4><p>Sifat tak dapat di-dispatch (*variable renewable energy*); variabilitas diurnal dan musiman; perlunya faktor kapasitas realistis dan cadangan putar sistem; batas perbandingan dengan surya dan PLTA.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kapasitas $CF$ (%), daya terpasang $P_r$ (MW), energi tahunan $E_{\text{tahun}}$ (MWh/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi awal potensi: (1) uji kecukupan kecepatan angin rata-rata (>6 m/s untuk proyek komersial modern); (2) nilai stabilitas musiman; (3) periksa aksesibilitas logistik bilah dan kedekatan gardu induk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan rata-rata tahunan rendah (4,0 m/s), $WPD$ kurang dari seperempat lokasi berkecepatan 6,5 m/s sehingga turbin skala utilitas tidak layak secara tekno-ekonomi. Latihan: jelaskan tiga perbedaan operasional utama antara PLTB dan PLTU bagi operator sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen jaringan listrik, inverter *grid-forming*, atau penyimpanan BESS secara mendalam (dirujuk ke Buku 34 dan Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Memberi kerangka awal bagi Bab 17 (LCOE & CF) dan Bab 18 (studi kasus Indonesia); merujuk Manwell et al. (2024) Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PLTB dapat menggantikan beban dasar secara tunggal tanpa analisis variabilitas dan cadangan sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Statistik Kecepatan Angin: Distribusi Weibull dan Rayleigh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengolahan histogram kecepatan angin lapangan menjadi model probabilistik kontinu untuk menaksir energi tahunan secara analitik dan akurat.</p>
  <details>
  <summary><h3>A. Metode Bin dan Histogram Kecepatan Angin 10 Menit</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan data mentah anemometer ke dalam kelas kecepatan diskrit sesuai praktik industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel distribusi frekuensi kecepatan angin dengan lebar bin standar dan menghitung energi diskrit awal.</p>
  <h4>Poin bahasan</h4><p>Data deret waktu 10 menit minimal 1 tahun; pembersihan data (*filtering* anomali dan es/sensor macet); lebar bin standar 0,5 m/s atau 1,0 m/s; probabilitas empiris setiap bin.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah data dalam bin ke-$j$ adalah $n_j$, total data valid $N$, lebar bin $\Delta v$ (m/s), kecepatan pusat bin $v_j$ (m/s), frekuensi relatif $f_j = n_j / N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\sum_j f_j = 1$, kecepatan rata-rata $\bar{v} = \sum_j f_j v_j$, dan rapat daya empiris $\overline{WPD} = \frac{1}{2}\rho \sum_j f_j v_j^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika 20% waktu berada di $v_j = 6$ m/s, 50% di 8 m/s, dan 30% di 10 m/s ($\rho = 1{,}225$ kg/m$^3$), maka $\bar{v} = 8{,}2$ m/s dan $\overline{WPD} = 0{,}6125(0{,}2\cdot 216 + 0{,}5\cdot 512 + 0{,}3\cdot 1000) = 367{,}0$ W/m$^2$. Latihan: hitung $\overline{WPD}$ dari data histogram 5 bin yang diberikan dosen.</p>
  <h4>Batas Cakupan</h4><p>Koreksi ketidakpastian instrumentasi di luar penyaringan data dasar dibahas pada Bab 15 (IEC 61400-12-1:2022).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 2B (Weibull) dan Bab 17 (AEP); merujuk Manwell et al. (2024) Bab 2 dan IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan data hilang (*NaN* atau nilai -999 dari logger) sebagai angka nol sehingga menurunkan kecepatan rata-rata semu.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi Weibull Dua Parameter ($k$ dan $c$)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan fungsi kepadatan peluang dan peluang kumulatif Weibull untuk memodelkan rezim angin darat dan lepas pantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluang angin berada dalam rentang kecepatan operasi turbin menggunakan distribusi Weibull.</p>
  <h4>Poin bahasan</h4><p>Parameter bentuk $k$ (tak berdimensi, tipikal 1,5–3,0) dan parameter skala $c$ (m/s); fungsi kepadatan peluang (PDF) dan kumulatif (CDF); interpretasi fisis nilai $k$ kecil vs besar.</p>
  <h4>Definisi &amp; notasi</h4><p>PDF Weibull $f(v)$ (s/m), CDF Weibull $F(v)$ (tak berdimensi), fungsi gamma $\Gamma(\cdot)$, parameter bentuk $k$, parameter skala $c$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f(v) = \frac{k}{c}\left(\frac{v}{c}\right)^{k-1}\exp\left[-\left(\frac{v}{c}\right)^k\right]$, $F(v) = 1 - \exp\left[-\left(\frac{v}{c}\right)^k\right]$, dan $\bar{v} = c\,\Gamma\left(1 + \frac{1}{k}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $k = 2{,}0$ dan $c = 8{,}0$ m/s, $\bar{v} = 8{,}0\,\Gamma(1{,}5) = 7{,}09$ m/s, serta peluang angin melebihi 10,0 m/s adalah $1 - F(10) = \exp[-(10/8)^2] = 0{,}2096$ (20,96%). Latihan: hitung peluang angin berada di antara $v_{\text{in}} = 3$ m/s dan $v_{\text{out}} = 25$ m/s untuk $k=2{,}2$ dan $c=7{,}5$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup distribusi campuran bimoda untuk lokasi dengan dua rezim monsun sangat kontras.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 2C (estimasi parameter) dan Bab 17 (AEP Weibull); merujuk Manwell et al. (2024) Bab 2 dan Burton et al. (2021) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menukar arti parameter $k$ dan $c$ atau memakai $c$ langsung sebagai kecepatan angin rata-rata tahunan.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Rayleigh dan Faktor Pola Energi (*Energy Pattern Factor*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kasus khusus Weibull ($k=2$) sebagai pendekatan cepat pada tahap pra-kelayakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan distribusi Rayleigh dan faktor pola energi $k_e$ untuk menilai deviasi potensi daya dari kubik kecepatan rata-rata.</p>
  <h4>Poin bahasan</h4><p>Sederhananya model Rayleigh 1 parameter; hubungan antara $\overline{v^3}$ dan $\bar{v}^3$; tabel koreksi *Energy Pattern Factor* $k_e$ untuk berbagai nilai $k$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pola energi $k_e = \frac{\overline{v^3}}{\bar{v}^3}$ (tak berdimensi); untuk Rayleigh ($k=2$), $k_e = \frac{6}{\pi} \approx 1{,}91$.</p>
  <h4>Rumus &amp; prosedur</h4><p>PDF Rayleigh: $f_R(v) = \frac{\pi}{2}\frac{v}{\bar{v}^2}\exp\left[-\frac{\pi}{4}\left(\frac{v}{\bar{v}}\right)^2\right]$. Rapat daya rata-rata Rayleigh: $\overline{WPD}_R = \frac{1}{2}\rho k_e \bar{v}^3 = \frac{3}{\pi}\rho \bar{v}^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\bar{v} = 7{,}0$ m/s dan $\rho = 1{,}225$ kg/m$^3$, $\overline{WPD}_R = (3/\pi)(1{,}225)(343) = 401{,}2$ W/m$^2$, hampir dua kali lipat dari $\frac{1}{2}\rho \bar{v}^3 = 210{,}1$ W/m$^2$. Latihan: hitung $k_e$ untuk Weibull dengan $k = 1{,}5$ dan $k = 3{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Rayleigh kurang akurat untuk situs pegunungan atau pesisir dengan angin sangat konstan ($k > 2{,}5$).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman Bab 2B sebelum masuk ke metode estimasi parameter Bab 2D; merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $k_e$ pada estimasi awal sehingga potensi energi lokasi terhitung kurang dari setengah nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Parameter Weibull dari Data Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat metode standar untuk mencocokkan $k$ dan $c$ terhadap data pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter $(k, c)$ menggunakan metode empiris Justus, metode momen, dan *Maximum Likelihood Estimation* (MLE).</p>
  <h4>Poin bahasan</h4><p>Kelebihan dan kelemahan metode grafis, empiris Justus, momen, dan MLE; uji kecocokan (*goodness-of-fit*) menggunakan $R^2$ atau galat RMS terhadap rapat daya aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata sampel $\bar{v}$, simpangan baku sampel $\sigma_v$, fungsi gamma $\Gamma(\cdot)$, koefisien determinasi $R^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan empiris Justus (1978): $k = \left(\frac{\sigma_v}{\bar{v}}\right)^{-1{,}086}$ (valid $1 \le k \le 10$) dan $c = \frac{\bar{v}}{\Gamma(1 + 1/k)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika data 1 tahun menghasilkan $\bar{v} = 7{,}2$ m/s dan $\sigma_v = 3{,}6$ m/s, maka $k = (0{,}5)^{-1{,}086} = 2{,}12$ dan $c = 7{,}2 / \Gamma(1{,}471) \approx 8{,}13$ m/s. Latihan: bandingkan hasil Justus dengan iterasi numerik MLE pada dataset 200 sampel.</p>
  <h4>Batas Cakupan</h4><p>Metode MLE pada data berkecepatan nol memerlukan penyaringan/penanganan khusus ($v_i > 0$).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan parameter $(k, c)$ bagi Bab 17 (AEP dan CF) dan Bab 18 (Sidrap/Jeneponto); merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecocokan Weibull hanya dari kecocokan puncak histogram tanpa mengecek akurasi ekor kecepatan tinggi yang membawa energi terbesar.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi Kecepatan Ekstrem dan Periode Ulang 50 Tahun</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan angin ekstrem yang menjadi acuan beban batas ultimit menara dan bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kecepatan hembusan (*gust*) 50 tahunan ($V_{e50}$) dan kecepatan referensi ($V_{\text{ref}}$) sesuai IEC 61400-1:2019.</p>
  <h4>Poin bahasan</h4><p>Distribusi Gumbel nilai ekstrem; perbedaan kecepatan rata-rata 10 menit ekstrem ($V_{50}$) dan hembusan 3 detik ($V_{e50}$); kelas angin tropis/siklon (*class T*) pada IEC 61400-1:2019.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan referensi $V_{\text{ref}}$ (m/s), kecepatan ekstrem periode ulang 50 tahun $V_{e50}$ (m/s), faktor rasio gust $1{,}4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan standar IEC 61400-1:2019: $V_{e50}(z) = 1{,}4\,V_{\text{ref}}\,(z/z_{\text{hub}})^{0{,}11}$. Kelas I: $V_{\text{ref}}=50$ m/s; Kelas II: $42{,}5$ m/s; Kelas III: $37{,}5$ m/s; Kelas T: $57$ m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk turbin Kelas II ($V_{\text{ref}} = 42{,}5$ m/s) pada ketinggian hub, $V_{e50} = 1{,}4 \times 42{,}5 = 59{,}5$ m/s. Latihan: hitung $V_{e50}$ untuk Kelas I dan Kelas T (siklon tropis).</p>
  <h4>Batas Cakupan</h4><p>Model angin siklon Monte Carlo khusus tidak dijabarkan; hanya pengenalan kelas T pada edisi ke-4 IEC 61400-1:2019.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada Bab 14 (persyaratan desain IEC 61400-1:2019); merujuk IEC 61400-1:2019 dan Burton et al. (2021) Bab 2 &amp; 5.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan angin rata-rata 10 menit sebagai pengganti hembusan 3 detik pada evaluasi keselamatan struktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Geseran Angin, Lapisan Batas Atmosfer, dan Pengukuran Sumber Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas variasi kecepatan angin terhadap ketinggian (*wind shear*), pengaruh kekasapan medan, serta metodologi kampanye pengukuran menara met mast dan remote sensing (LiDAR/SoDAR).</p>
  <details>
  <summary><h3>A. Hukum Pangkat (*Power Law*) dan Profil Kecepatan Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kenaikan kecepatan angin dari tinggi anemometer menuju tinggi hub turbin modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrapolasi kecepatan angin dari ketinggian pengukuran referensi ke ketinggian hub menggunakan eksponen geseran angin $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Definisi eksponen geseran $\alpha$; pengaruh stabilitas termal atmosfer siang vs malam; nilai tipikal $\alpha$ untuk laut tenang ($0{,}10$), padang rumput ($0{,}14$), hingga hutan/perkotaan ($0{,}25\text{–}0{,}40$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan pada tinggi $z$ adalah $v(z)$ (m/s), tinggi referensi $z_{\text{ref}}$ (m), eksponen geseran angin $\alpha$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>$v(z) = v(z_{\text{ref}})\left(\frac{z}{z_{\text{ref}}}\right)^\alpha$. Jika tersedia dua tinggi ukur $z_1, z_2$: $\alpha = \frac{\ln[v(z_2)/v(z_1)]}{\ln(z_2/z_1)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $v(50\text{ m}) = 6{,}5$ m/s dan $\alpha = 0{,}14$, maka $v(80\text{ m}) = 6{,}5(80/50)^{0{,}14} = 6{,}942$ m/s (meningkatkan rapat daya sebesar 21,8%). Latihan: hitung $\alpha$ jika $v(40\text{ m}) = 5{,}8$ m/s dan $v(80\text{ m}) = 6{,}6$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat bersifat empiris; pada ketinggian di atas 100 m dengan stratifikasi stabil kuat, model Monin-Obukhov lebih akurat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 15 (kecepatan angin ekuivalen rotor) dan Bab 18 (tinggi hub 80 m Sidrap); merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai baku $\alpha = 1/7$ tanpa mengukur minimal dua ketinggian di lokasi berbukit atau berhutan.</p>
  </details>
  <details>
  <summary><h3>B. Profil Logaritmik dan Panjang Kekasapan Permukaan ($z_0$)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan profil kecepatan atmosfer netral dengan parameter fisik kekasapan permukaan bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kecepatan angin antar ketinggian menggunakan hukum logaritmik dan tabel kelas kekasapan permukaan.</p>
  <h4>Poin bahasan</h4><p>Teori lapisan permukaan Prandtl-von Kármán; konstanta von Kármán $\kappa = 0{,}4$; nilai $z_0$ untuk laut ($0{,}0002$ m), rumput pendek ($0{,}03$ m), tanaman tinggi/semak ($0{,}1\text{–}0{,}3$ m), dan hutan ($0{,}5\text{–}1{,}0$ m).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kekasapan $z_0$ (m), kecepatan gesek $v_*$ (m/s), konstanta von Kármán $\kappa \approx 0{,}4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v(z) = \frac{v_*}{\kappa}\ln\left(\frac{z}{z_0}\right)$, sehingga $\frac{v(z_2)}{v(z_1)} = \frac{\ln(z_2/z_0)}{\ln(z_1/z_0)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk medan padang rumput terbuka ($z_0 = 0{,}03$ m), rasio $v(80)/v(40) = \ln(80/0{,}03)/\ln(40/0{,}03) = 7{,}889 / 7{,}195 = 1{,}096$. Latihan: hitung rasio yang sama untuk kawasan berhutan ($z_0 = 0{,}5$ m) dan jelaskan implikasi pemilihan tinggi menara.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada atmosfer stabilitas netral dan medan homogen datar; perbukitan curam memerlukan koreksi CFD atau model WAsP.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dasar fisis di balik Bab 3A; merujuk Burton et al. (2021) Bab 2 dan Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum logaritmik tanpa tinggi perpindahan bidang nol (*zero-plane displacement*) di atas kanopi hutan rapat.</p>
  </details>
  <details>
  <summary><h3>C. Mawar Angin (*Wind Rose*) dan Arah Dominan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan distribusi kecepatan sekaligus arah angin untuk menentukan orientasi barisan turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menyusun mawar angin 12 atau 16 sektor guna meminimalkan kehilangan *wake* antar turbin.</p>
  <h4>Poin bahasan</h4><p>Pembagian sektor arah ($30^\circ$ untuk 12 sektor, $22{,}5^\circ$ untuk 16 sektor); distribusi frekuensi energi per sektor vs frekuensi durasi; efek penyempitan arah di lembah.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi arah sektor $i$ adalah $f_i$ (%), kecepatan rata-rata sektor $\bar{v}_i$ (m/s), pangsa energi sektor $E_i$ (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kelompokkan data 10 menit ke sektor arah; (2) hitung $f_i$ dan $\overline{WPD}_i$ per sektor; (3) urutkan arah dominan energi untuk menetapkan sumbu tegak lurus deret turbin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu sektor hanya memiliki frekuensi waktu 25% tetapi kecepatan rata-rata 9 m/s sehingga dapat menyumbang lebih dari 45% energi total. Latihan: gambar sketsa mawar angin dari data 12 sektor dan tentukan arah jarak antar-turbin terjauh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis simulasi medan kompleks CFD pada tahap desain detail.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 16 (*micrositing* dan tata letak ladang angin); merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan jarak lebar antar-turbin berdasarkan arah dengan frekuensi durasi tertinggi alih-alih arah dengan kandungan energi tertinggi.</p>
  </details>
  <details>
  <summary><h3>D. Instrumentasi Menara Meteorologi (*Met Mast*) dan Kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemasangan anemometer cangkir, anemometer ultrasonik, *wind vane*, sensor suhu, dan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang konfigurasi menara ukur yang meminimalkan efek bayangan menara (*tower shadow*) sesuai standar IEC.</p>
  <h4>Poin bahasan</h4><p>Anemometer cangkir terkalibrasi (kelas 1 menurut IEC 61400-12-1:2022); panjang *boom* dan jarak dari struktur kisi; sensor suhu dan tekanan barometrik; perekam data 1 Hz dirata-rata 10 menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang *boom* minimal, rasio pemisahan menara terhadap lebar sisi menara, ketidakpastian kalibrasi $u_c$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur sesuai IEC 61400-12-1:2022: (1) tempatkan anemometer utama pada puncak menara atau *boom* tegak lurus arah angin dominan; (2) hindari sektor terhalang menara; (3) pasang minimal dua anemometer pada ketinggian atas untuk redundansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada menara kisi segitiga selebar 0,5 m, *boom* samping ditempatkan pada jarak minimal beberapa kali lebar sisi menara agar defisit kecepatan akibat bayangan menara kecil. Latihan: susun daftar sensor wajib untuk kampanye ukur 12 bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian elektronika pengkondisi sinyal logger secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 15 (pengukuran kurva daya IEC 61400-12-1:2022); merujuk IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Memasang anemometer terlalu dekat ke tiang menara tepat di belakang arah angin dominan.</p>
  </details>
  <details>
  <summary><h3>E. Penginderaan Jauh (LiDAR/SoDAR) dan Korelasi MCP</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknologi pengukuran profil angin non-menara dan teknik korelasi jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep *Measure-Correlate-Predict* (MCP) untuk mengestimasi iklim angin 20 tahunan dari data lokal 1 tahun.</p>
  <h4>Poin bahasan</h4><p>Prinsip Doppler LiDAR darat/pancang dan SoDAR; keterbatasan pada medan kompleks berangin miring; konsep MCP (regresi linier, *variance ratio*, atau *matrix method*) terhadap stasiun referensi ERA5/MERRA-2.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien korelasi $R^2$, periode tumpang tindih minimal 12 bulan, kecepatan prediksi jangka panjang $v_{\text{LT}}$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Model MCP linier sederhana: $v_{\text{site}} = a\,v_{\text{ref}} + b$. Validasi dilakukan dengan *cross-validation* dan pengecekan bias musiman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika rata-rata angin referensi 10 tahun adalah $v_{\text{ref}} = 6{,}8$ m/s dan korelasi linear MCP memberikan $a = 1{,}08$ serta $b = 0{,}45$ m/s, maka kecepatan angin situs jangka panjang adalah $v_{\text{site}} = 1{,}08(6{,}8) + 0{,}45 = 7{,}79$ m/s sehingga rapat daya meningkat sekitar $(7{,}79/6{,}8)^3 \approx 1{,}51$ kali lipat dibanding stasiun referensi. Latihan: hitung $v_{\text{site}}$ untuk $v_{\text{ref}} = 6{,}2$ m/s, $a = 1{,}05$, dan $b = 0{,}20$ m/s, lalu periksa perubahan rapat daya relatifnya.</p>
  <h4>Batas Cakupan</h4><p>Detail algoritma inversi radar/lidar dan pengolahan satelit ERA5 tidak dijabarkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari pengukuran lapangan ke bankability AEP Bab 17; merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan data pengukuran 1 tahun tanpa koreksi MCP jangka panjang sebagai dasar proyeksi keuangan 20 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Teori Momentum Satu Dimensi dan Hukum Betz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan batas teoretis maksimum ekstraksi energi dari aliran udara terbuka menggunakan model cakram aktuator ideal (Actuator Disk Theory).</p>
  <details>
  <summary><h3>A. Asumsi Model Cakram Aktuator Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan asumsi fluida dan aliran yang mendasari penurunan Hukum Betz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kondisi ideal dan keterbatasan model cakram aktuator 1D pada rotor turbin angin nyata.</p>
  <h4>Poin bahasan</h4><p>Fluida inkompresibel, inviskid, homogen, aliran tunak (*steady*) satu dimensi; tidak ada gesekan dan tidak ada rotasi *wake*; cakram berpori permeabel dengan penurunan tekanan diskontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan hulu $v_1$ (m/s), kecepatan pada cakram $v_2$ (m/s), kecepatan hilir jauh $v_4$ (m/s), tekanan atmosfer $p_1 = p_4 = p_\infty$ (Pa), lompatan tekanan di cakram $p_2 - p_3$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan kontinuitas tabung arus: $\rho A_1 v_1 = \rho A_2 v_2 = \rho A_4 v_4 = \dot{m}$. Persamaan Bernoulli berlaku terpisah di hulu ($1\to 2$) dan di hilir ($3\to 4$), tetapi tidak melintasi cakram.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan energi terjadi karena ekstraksi kerja poros pada cakram, sehingga tekanan turun dari $p_2 > p_\infty$ tepat di depan rotor menjadi $p_3 < p_\infty$ tepat di belakang rotor, lalu pulih ke $p_\infty$ di hilir jauh. Latihan: jelaskan mengapa Bernoulli tidak boleh diterapkan langsung dari titik 1 ke titik 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aliran kompresibel, viskositas bilah, maupun jumlah bilah berhingga.</p>
  <h4>Keterkaitan</h4><p>Landasan utama Bab 4B–4F serta Bab 5 dan Bab 7; merujuk Hansen (2015) Bab 4 dan Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan Bernoulli secara langsung melintasi cakram rotor sehingga menghasilkan kerja ekstraksi nol.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Faktor Induksi Aksial ($a$) dan Batas Betz ($C_{p,\max} = 16/27$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koefisien daya $C_p(a)$ dan membuktikan batas maksimum teoretis Betz sebesar 59,26%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $v_2 = v_1(1-a)$, $v_4 = v_1(1-2a)$, serta fungsi $C_p(a) = 4a(1-a)^2$ dan membuktikan nilai maksimumnya pada $a = 1/3$.</p>
  <h4>Poin bahasan</h4><p>Definisi faktor induksi aksial $a$; gaya dorong aksial $T$ dari momentum vs beda tekanan; penurunan $C_p(a)$; sifat kurva $C_p$ terhadap $a$ dan batas fisik $a < 0{,}5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor induksi aksial $a = (v_1 - v_2)/v_1$ (tak berdimensi), koefisien daya $C_p = P / (\frac{1}{2}\rho A v_1^3)$, koefisien gaya dorong $C_T = T / (\frac{1}{2}\rho A v_1^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_2 = v_1(1-a)$, $v_4 = v_1(1-2a)$, $C_T = 4a(1-a)$, dan $C_p = 4a(1-a)^2$. Turunan $\frac{dC_p}{da} = 4(1-a)(1-3a) = 0 \implies a = \frac{1}{3}$, memberi $C_{p,\max} = \frac{16}{27} \approx 0{,}5926$ dan $C_T = \frac{8}{9} \approx 0{,}8889$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk rotor Gamesa G114-2,5 MW ($D = 114$ m, $A = 10207{,}0$ m$^2$) pada $v_1 = 8{,}0$ m/s dan $\rho = 1{,}225$ kg/m$^3$, daya batas Betz adalah $P_{\text{Betz}} = \frac{16}{27} \times 0{,}5 \times 1{,}225 \times 10207{,}0 \times 8^3 = 1{,}897$ MW. Latihan: hitung $C_p$ dan $C_T$ saat $a = 0{,}25$ dan saat $a = 0{,}45$.</p>
  <h4>Batas Cakupan</h4><p>Batas $16/27$ berlaku bagi rotor terbuka tunggal dengan aliran inkompresibel aksial; turbin berselubung (*diffuser augmented*) memiliki formulasi berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung buku ini dan dirujuk oleh Bab 5, 7, 10, dan 13; merujuk Hansen (2015) Bab 4 dan Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka turbin modern yang berkinerja tinggi mampu menembus angka 60%–70% $C_p$ tanpa selubung pengarah.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi Tabung Arus (*Streamtube*) dan Gaya Dorong Aksial ($T$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelebaran penampang aliran udara melintasi rotor dan gaya dorong yang harus ditahan menara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jari-jari tabung arus hulu/hilir serta gaya dorong aksial $T$ pada kondisi Betz optimal.</p>
  <h4>Poin bahasan</h4><p>Konservasi massa mengakibatkan $A_1 < A_2 < A_4$; beban lentur dasar menara akibat gaya dorong $T$; hubungan *trade-off* antara produksi daya maksimum dan beban struktur.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas hulu $A_1$, luas rotor $A_2 = \pi R^2$, luas hilir jauh $A_4$ (m$^2$), gaya dorong aksial $T$ (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>$A_1 = A_2(1-a)$ dan $A_4 = A_2\frac{1-a}{1-2a}$. Pada $a = 1/3$: $A_1 = \frac{2}{3}A_2$ dan $A_4 = 2A_2$. Gaya dorong: $T = \frac{1}{2}\rho A_2 v_1^2\,4a(1-a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $a = 1/3$ dan $v_1 = 10$ m/s untuk rotor $D = 114$ m, gaya dorong ideal $T = 0{,}5(1{,}225)(10.207)(100)(8/9) = 555{,}7$ kN. Latihan: hitung rasio diameter $D_4/D_2$ pada $a = 0{,}25$ dan $a = 1/3$.</p>
  <h4>Batas Cakupan</h4><p>Distribusi tekanan tidak seragam di seluruh cakram akibat kecepatan putar bilah dibahas pada Bab 7 (BEM).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori momentum ke analisis beban menara Bab 14; merujuk Hansen (2015) Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan aliran melambat hanya di belakang rotor padahal perlambatan sudah dimulai sejak di hulu rotor.</p>
  </details>
  <details>
  <summary><h3>D. Keadaan *Turbulent Wake* dan Koreksi Empiris Glauert</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa teori momentum 1D gagal untuk $a > 0{,}5$ dan bagaimana koreksi empiris memperbaikinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi Glauert/Buhl untuk menghitung $C_T$ yang valid pada rezim induksi aksial tinggi ($a > 0{,}4$).</p>
  <h4>Poin bahasan</h4><p>Kegagalan fisik $v_4 = v_1(1-2a) < 0$ untuk $a > 0{,}5$; pembentukan aliran balik dan pencampuran turbulen; kurva eksperimen Glauert.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor induksi aksial ambang $a_c$ (sekitar 0,2–0,4 tergantung formulasi Glauert/Buhl), $C_T$ terkoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koreksi linear Spera/Glauert untuk $a > a_c$ ($a_c = 0{,}2$): $C_T = 4\left[a_c^2 + (1-2a_c)a\right]$. Pada $a = 0{,}5$, teori momentum memberi $C_T = 1{,}0$ sedangkan eksperimen mendekati $C_T \approx 1{,}36$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $a_c = 0{,}2$ dan $a = 0{,}5$, rumus Spera memberi $C_T = 4[0{,}04 + 0{,}6(0{,}5)] = 1{,}36$. Latihan: plot perbandingan $C_T(a)$ momentum klasik dan koreksi Spera untuk $a \in [0, 0{,}8]$.</p>
  <h4>Batas Cakupan</h4><p>Batas transisi yang lebih rinci (Buhl, 2005) diterapkan pada modul BEM Bab 7 dan Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat konvergensi numerik algoritma BEM pada Bab 7; merujuk Hansen (2015) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan iterasi BEM memakai rumus momentum murni $C_T = 4a(1-a)$ saat kecepatan angin rendah/TSR tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Efisiensi Teoretis vs Turbin Angin Modern</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas Betz dengan kehilangan aerodinamis, mekanis, dan elektrik pada PLTB nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan rantai efisiensi dari daya angin bebas hingga keluaran listrik di terminal generator.</p>
  <h4>Poin bahasan</h4><p>Rugi aerodinamis ujung bilah dan *wake rotation* ($C_{p,\text{aero}} \approx 0{,}45\text{–}0{,}50$ pada turbin 3 bilah modern); rugi *gearbox* dan bantalan ($\eta_m$); rugi generator dan konverter ($\eta_e$).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi total sistem $\eta_{\text{tot}} = C_p\,\eta_m\,\eta_e$, koefisien daya mekanis rotor $C_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\text{listrik}} = \frac{1}{2}\rho A v^3 C_p \eta_m \eta_e$. Batas realistis $C_{p,\text{elektrik}}$ turbin modern berada di kisaran $0{,}40\text{–}0{,}48$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $C_p = 0{,}48$, $\eta_m = 0{,}96$, dan $\eta_e = 0{,}95$, efisiensi total konversi dari energi angin bebas adalah $0{,}438$ (43,8%). Latihan: tentukan $C_p$ efektif Gamesa G114-2,5 MW pada kecepatan terukur $v = 10$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain kelistrikan generator/konverter (milik Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar evaluasi kurva daya Bab 13 dan Bab 15; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyetarakan efisiensi listrik PLTB langsung dengan angka Betz 59,3% tanpa memperhitungkan rugi mekanis dan elektrik.</p>
  </details>
  <details>
  <summary><h3>F. Turbin Berselubung (*Shrouded / Diffuser-Augmented Rotors*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep peningkatan aliran massa melalui *diffuser* di sekeliling rotor secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan aerodinamis dan trade-off biaya/beban struktur turbin berselubung dibanding HAWT konvensional.</p>
  <h4>Poin bahasan</h4><p>Penurunan tekanan keluar *diffuser* menaikkan kecepatan melalui rotor; perbandingan referensi luas rotor vs luas keluar *diffuser*; mengapa turbin utilitas skala MW tetap memakai rotor terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio penguatan daya terhadap luas rotor vs luas keluar *diffuser* $A_{\text{exit}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika daya dirujuk ke luas keluar total $A_{\text{exit}}$ (bukan luas rotor $A_2$), batas teoretis tetap dibatasi prinsip konservasi momentum global (Hansen, 2015 Bab 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selubung yang menggandakan luas keluar mampu menaikkan daya per satuan luas rotor, tetapi menggandakan beban angin badai dan biaya material struktur. Latihan: diskusikan mengapa konsep ini lebih relevan pada skala mikro daripada utilitas 3–15 MW.</p>
  <h4>Batas Cakupan</h4><p>Hanya tinjauan konseptual ringkas sesuai Hansen (2015) Bab 5; perancangan detail *diffuser* berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis momentum 1D sebelum beralih ke efek putaran *wake* pada Bab 5; merujuk Hansen (2015) Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim turbin berselubung 'melanggar hukum Betz' hanya dengan membagi daya terhadap luas rotor alih-alih luas proyeksi total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Rotasi Aliran Ekor (Wake Rotation) dan Efisiensi Rotor Ideal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas teori cakram aktuator 1D dengan memasukkan momentum sudut akibat reaksi torsi pada rotor berputar.</p>
  <details>
  <summary><h3>A. Kekekalan Momentum Sudut dan Torsi Aerodinamis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan torsi poros rotor dengan putaran berlawanan arah pada aliran udara di belakang rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan torsi elemen anulus menggunakan faktor induksi tangensial $a'$.</p>
  <h4>Poin bahasan</h4><p>Prinsip aksi-reaksi torsi rotor; aliran udara di hilir berputar berlawanan arah putaran rotor; peningkatan energi kinetik rotasional mengurangi energi yang dapat diekstraksi menjadi kerja poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan sudut rotor $\Omega$ (rad/s), kecepatan sudut *wake* $\omega$ (rad/s), faktor induksi tangensial $a' = \omega / (2\Omega)$ (tak berdimensi), torsi elemen anulus $dQ$ (N$\cdot$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$dQ = \dot{m}\,\omega r^2 = (\rho\,2\pi r\,dr\,v_1(1-a))(2a'\Omega r^2) = 4\pi\rho v_1 \Omega (1-a)a' r^3\,dr$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r = 30$ m, $\Omega = 1{,}5$ rad/s, $v_1 = 8$ m/s, $\rho = 1{,}225$ kg/m$^3$, $a = 1/3$, $a' = 0{,}01$, torsi per meter panjang radial adalah $dQ/dr = 4\pi(1{,}225)(8)(1{,}5)(2/3)(0{,}01)(27.000) = 33{,}25$ kN$\cdot$m/m. Latihan: hitung daya $dP = \Omega\,dQ$ dari elemen tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan aliran seragam melintasi anulus (jumlah bilah tak hingga sebelum koreksi Prandtl).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 5B dan metode BEM Bab 7; merujuk Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $a'$ selalu konstan sepanjang jari-jari bilah padahal $a'$ membesar tajam mendekati akar (*hub*).</p>
  </details>
  <details>
  <summary><h3>B. Rasio Kecepatan Ujung (*Tip Speed Ratio*, $\lambda$) dan $C_{p,\max}(\lambda)$</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana batas efisiensi ideal berubah sebagai fungsi rasio kecepatan ujung bilah $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara $a$, $a'$, dan rasio kecepatan lokal $\lambda_r$ untuk rotor ideal dengan rotasi *wake*.</p>
  <h4>Poin bahasan</h4><p>Definisi $\lambda$ global dan $\lambda_r$ lokal; syarat optimal Glauert $a' = \frac{1-3a}{4a-1}$; mengapa turbin modern beroperasi pada $\lambda = 7\text{–}9$ (mendekati batas Betz) dibanding kincir angin multi-bilah kuno ($\lambda \approx 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kecepatan ujung $\lambda = \frac{\Omega R}{v_1}$, rasio kecepatan lokal $\lambda_r = \frac{\Omega r}{v_1} = \lambda\frac{r}{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan optimal: $\lambda_r^2 = \frac{(1-a)(4a-1)^2}{1-3a}$ dengan $a' = \frac{1-3a}{4a-1}$. Saat $\lambda \to \infty$, $a \to 1/3$, $a' \to 0$, dan $C_p \to 16/27$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $a = 0{,}30$, $a' = (1-0{,}9)/(1{,}2-1) = 0{,}50$ dan $\lambda_r = \sqrt{0{,}70(0{,}04)/0{,}10} = 0{,}529$ (dekat akar). Pada $a = 0{,}332$, $\lambda_r \approx 4{,}24$, sedangkan pada $a = 0{,}33304$ barulah diperoleh $\lambda_r \approx 9{,}1$ (dekat ujung bilah). Latihan: hitung $a'$ pada $a = 0{,}32$.</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan rugi geser *airfoil* ($C_d$) dan rugi ujung bilah ($F$).</p>
  <h4>Keterkaitan</h4><p>Dasar optimasi bentuk bilah Bab 8; merujuk Manwell et al. (2024) Bab 3 dan Hansen (2015) Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\lambda$ rendah untuk PLTB pembangkit listrik sehingga torsi terlalu tinggi dan *wake rotation* membuang banyak energi.</p>
  </details>
  <details>
  <summary><h3>C. Daya Mekanis dan Torsi pada Kecepatan Putar Tinggi vs Rendah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan torsi antara turbin penggerak pompa air dan turbin pembangkit listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara soliditas rotor $\sigma$, jumlah bilah $B$, dan pemilihan desain $\lambda$.</p>
  <h4>Poin bahasan</h4><p>Soliditas rotor $\sigma = \frac{B c}{\pi R}$ atau soliditas lokal $\sigma'(r) = \frac{B c(r)}{2\pi r}$; kincir multi-bilah ($\lambda \approx 1$, torsi awal besar) vs HAWT 3 bilah ($\lambda \approx 7\text{–}9$, torsi kecil tetapi daya tinggi dan massa ringan).</p>
  <h4>Definisi &amp; notasi</h4><p>Soliditas lokal $\sigma'(r)$, jumlah bilah $B$, panjang *chord* $c(r)$ (m), jari-jari $r$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P = Q\,\Omega \implies C_p = \lambda\,C_Q$, dengan koefisien torsi $C_Q = \frac{Q}{\frac{1}{2}\rho A R v_1^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $C_p = 0{,}48$ dan $\lambda = 8$, koefisien torsi $C_Q = 0{,}06$; pada $\lambda = 1$ dengan $C_p = 0{,}30$, $C_Q = 0{,}30$ (lima kali lebih besar). Latihan: jelaskan mengapa peningkatan jumlah bilah dari 3 menjadi 4 hanya memberi kenaikan kecil $C_p$ tetapi meningkatkan biaya material.</p>
  <h4>Batas Cakupan</h4><p>Analisis akustik akibat kecepatan ujung (*tip speed*) dibahas terpisah pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori rotor ke klasifikasi HAWT/VAWT Bab 10; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semakin banyak bilah berarti semakin besar daya keluaran PLTB.</p>
  </details>
  <details>
  <summary><h3>D. Batas Desain Kecepatan Ujung Bilah (*Tip Speed*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa turbin modern membatasi kecepatan ujung bilah sekitar 75–90 m/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan ujung maksimum dari data rpm dan diameter rotor serta menilai batas kebisingan dan erosi.</p>
  <h4>Poin bahasan</h4><p>Kenaikan kebisingan aerodinamis sebanding pangkat 5 kecepatan ujung ($L_p \propto v_{\text{tip}}^5$); erosi tepi depan (*leading edge erosion*) akibat hujan/debu; batas komersial 80–90 m/s di darat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan ujung bilah $v_{\text{tip}} = \Omega R = \frac{2\pi N R}{60}$ (m/s), putaran rotor $N$ (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_{\text{tip}} = \frac{\pi D N}{60}$. Untuk menghindari kenaikan kebisingan berlebih di darat, tipikal $v_{\text{tip}} \le 85\text{–}90$ m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gamesa G114-2,5 MW ($D = 114$ m, $N_{\max} = 14{,}6$ rpm) memiliki $v_{\text{tip}} = \frac{\pi(114)(14{,}6)}{60} = 87{,}15$ m/s dan pada $v = 10$ m/s memiliki $\lambda = 8{,}71$. Latihan: hitung $v_{\text{tip}}$ untuk Siemens SWT-3.6-130 ($D = 130$ m, $N_{\max} = 12{,}8$ rpm).</p>
  <h4>Batas Cakupan</h4><p>Turbin lepas pantai yang jauh dari permukiman dapat mengizinkan $v_{\text{tip}}$ sedikit lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi batas kendali pada Bab 13 dan evaluasi akustik Bab 19; merujuk Burton et al. (2021) Bab 3 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan kecepatan putar rotor tanpa batas demi mengecilkan *gearbox* tanpa mengevaluasi kebisingan dan erosi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Ideal dan Transisi ke Teori Elemen Bilah</h3></summary>
  <p><strong>Catatan:</strong> Menyintesiskan hasil momentum 1D + rotasi *wake* sebagai jembatan menuju aerodinamika *airfoil*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan besaran keluaran teori momentum ($a, a', C_p, C_T$) yang selanjutnya disetarakan dengan gaya pada elemen bilah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan analisis makroskopik tabung arus vs mikroskopik potongan bilah; parameter yang belum diketahui ($C_l, C_d, \alpha, \theta$); persiapan penurunan BEM.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut aliran relatif $\phi$ (derajat), sudut serang $\alpha$ (derajat), sudut *pitch+twist* $\theta$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur transisi: teori momentum memberi $(T, Q)$ dari $(a, a')$; Bab 6 memberi $(L, D)$ dari *airfoil*; Bab 7 menggabungkannya secara iteratif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $\lambda_r$ diketahui dari geometri dan kecepatan angin, kita dapat menentukan sudut datang $\phi$ setelah *airfoil* dipilih. Latihan: susun diagram alir singkat penyetaraan gaya momentum dan elemen bilah.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan iterasi BEM di bab ini; iterasi lengkap berada pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 6 dan Bab 7; merujuk Hansen (2015) Bab 4 &amp; 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung merancang bentuk *chord* bilah menggunakan momentum ideal tanpa memverifikasi koefisien angkat-seret *airfoil*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aerodinamika Dua Dimensi Bilah: Airfoil, Gaya Angkat, dan Gaya Seret</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan nomenklatur *airfoil* khusus turbin angin, asal gaya angkat dan seret, pengaruh bilangan Reynolds, serta pemilihan profil untuk akar hingga ujung bilah.</p>
  <details>
  <summary><h3>A. Geometri *Airfoil* dan Nomenklatur Bilah Turbin Angin</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan parameter geometrik penampang bilah serta keluarga *airfoil* populer untuk PLTB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi *chord*, *camber*, ketebalan relatif, tepi depan/belakang, dan sudut serang pada penampang *airfoil*.</p>
  <h4>Poin bahasan</h4><p>Tepi depan (*leading edge*), tepi belakang (*trailing edge*), garis *chord* $c$, *mean camber line*, ketebalan maksimum $t/c$; keluarga NACA, NREL S-series, DU (TU Delft), dan FFA-W.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang *chord* $c$ (m), ketebalan relatif $t/c$ (%), sudut serang $\alpha$ (derajat), rasio kelengkungan (*camber*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan NACA 4-digit (misal NACA 4418): digit 1 = camber maksimum (4% $c$), digit 2 = lokasi camber (40% $c$), digit 3–4 = ketebalan maksimum (18% $c$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: profil akar bilah modern sering memakai $t/c = 30\%\text{–}40\%$ (seperti DU 97-W-300 atau *flatback*) demi kekakuan lentur, sedangkan ujung bilah memakai $t/c = 15\%\text{–}21\%$ demi $C_l/C_d$ tinggi. Latihan: identifikasi geometri NACA 63-418 dari kodenya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sayap pesawat transonik atau profil supersonik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 6B–6E dan Bab 8; merujuk Manwell et al. (2024) Bab 3 dan Hansen (2015) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai *airfoil* pesawat terbang tipis ($t/c < 12\%$) di daerah akar bilah turbin angin yang menanggung momen lentur sangat besar.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Angkat ($L$), Gaya Seret ($D$), dan Rasio *Lift-to-Drag*</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan definisi koefisien aerodinamis 2D dan peran sentral rasio $C_l/C_d$ dalam efisiensi rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya angkat, gaya seret, dan momen *pitching* per satuan bentang bilah pada kondisi kecepatan relatif tertentu.</p>
  <h4>Poin bahasan</h4><p>Orientasi $L$ tegak lurus $v_{\text{rel}}$ dan $D$ sejajar $v_{\text{rel}}$; pengaruh rasio luncur $L/D$ terhadap penurunan efisiensi dari batas Betz; peran torsi positif dari proyeksi tangensial $L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien angkat $C_l$, koefisien seret $C_d$, koefisien momen $C_m$ (tak berdimensi), kecepatan relatif $v_{\text{rel}}$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$L' = \frac{1}{2}\rho v_{\text{rel}}^2 c\,C_l$, $D' = \frac{1}{2}\rho v_{\text{rel}}^2 c\,C_d$, dan $M' = \frac{1}{2}\rho v_{\text{rel}}^2 c^2\,C_m$. Rasio $L/D = C_l / C_d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\rho = 1{,}225$ kg/m$^3$, $v_{\text{rel}} = 45$ m/s, $c = 1{,}2$ m, $C_l = 1{,}08$, $C_d = 0{,}015$, diperoleh $L' = 1607{,}4$ N/m, $D' = 22{,}33$ N/m, dan $L/D = 72{,}0$. Latihan: hitung $L'$ dan $D'$ saat $C_d$ naik menjadi 0,045 akibat kekasaran/kotoran serangga pada tepi depan.</p>
  <h4>Batas Cakupan</h4><p>Data $C_l(\alpha), C_d(\alpha)$ diambil dari uji terowongan angin tervalidasi (atau XFOIL pada rezim belum *stall*).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perhitungan elemen bilah Bab 7; merujuk Hansen (2015) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya angkat bekerja searah angin masuk $v_1$ padahal tegak lurus terhadap kecepatan relatif $v_{\text{rel}}$.</p>
  </details>
  <details>
  <summary><h3>C. Bilangan Reynolds dan Pengaruh Kekasaran Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketergantungan polar $C_l$–$C_d$ terhadap skala ukuran bilah dan kontaminasi permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Reynolds lokal pada penampang bilah dan menilai kepekaan *airfoil* terhadap kekotoran.</p>
  <h4>Poin bahasan</h4><p>Definisi $Re$ sepanjang bilah (tipikal $Re = 10^6\text{–}10^7$ pada turbin MW); transisi laminar-turbulen; bahaya *early transition* akibat serangga, garam laut, atau erosi hujan yang menurunkan $C_{l,\max}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Reynolds $Re = \frac{\rho v_{\text{rel}} c}{\mu} = \frac{v_{\text{rel}} c}{\nu}$, viskositas kinematik udara $\nu \approx 1{,}5\times 10^{-5}$ m$^2$/s (pada $20\ ^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $v_{\text{rel}} = \sqrt{[v_1(1-a)]^2 + [\Omega r(1+a')]^2}$ lalu evaluasi $Re = v_{\text{rel}} c / \nu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v_{\text{rel}} = 60$ m/s dan $c = 2{,}0$ m dengan $\nu = 1{,}5\times 10^{-5}$ m$^2$/s, $Re = 8{,}0\times 10^6$. Latihan: bandingkan $Re$ bilah turbin model uji laboratorium ($c = 0{,}1$ m, $v_{\text{rel}} = 10$ m/s) dengan turbin skala penuh.</p>
  <h4>Batas Cakupan</h4><p>Efek aliran kompresibel diabaikan karena bilangan Mach ujung bilah $M = v_{\text{tip}}/a_s < 0{,}3$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa uji model skala kecil perlu koreksi $Re$ sebelum dibandingkan ke turbin utilitas; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan polar *airfoil* uji $Re = 3\times 10^5$ secara langsung untuk simulasi rotor utilitas 3 MW ($Re > 5\times 10^6$).</p>
  </details>
  <details>
  <summary><h3>D. Fenomena *Stall* Statis dan Ekstrapolasi Polar Viterna-Corrigan</h3></summary>
  <p><strong>Catatan:</strong> Membahas pemisahan aliran pada sudut serang tinggi dan cara memperluas data *airfoil* ke rentang $\pm 180^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme *stall* serta menerapkan metode Viterna-Corrigan untuk kebutuhan kode BEM pada angin tinggi.</p>
  <h4>Poin bahasan</h4><p>Separasi lapisan batas dari tepi belakang ke depan; *trailing-edge stall* bertahap vs *leading-edge stall* tajam; mengapa data terowongan angin biasanya terbatas $-10^\circ$ s.d. $+20^\circ$ sedangkan BEM memerlukan $-180^\circ$ s.d. $+180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut *stall* $\alpha_{\text{stall}}$ (derajat), rasio aspek efektif $AR$, koefisien seret pelat datar $C_{d,\max} \approx 1{,}11 + 0{,}018\,AR$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrapolasi Viterna (untuk $\alpha > \alpha_{\text{stall}}$): $C_l = A_1 \sin(2\alpha) + A_2 \frac{\cos^2\alpha}{\sin\alpha}$ dan $C_d = B_1 \sin^2\alpha + B_2 \cos\alpha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\alpha = 90^\circ$, rumus Viterna memberi $C_l = 0$ dan $C_d = B_1 = C_{d,\max}$ sesuai sifat pelat datar tegak lurus aliran. Latihan: tentukan nilai $C_{d,\max}$ bila rasio aspek bilah efektif $AR = 15$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi rotasional 3D *stall delay* (Snel/Du-Selig) dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel polar lengkap bagi simulasi BEM Bab 7 dan kondisi *parked* Bab 14; merujuk Hansen (2015) Bab 2 &amp; 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ekstrapolasi linear tak terbatas untuk $C_l$ melewati sudut *stall*.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilihan *Airfoil* Sepanjang Bentang Bilah</h3></summary>
  <p><strong>Catatan:</strong> Memadukan tuntutan aerodinamis di ujung bilah dengan tuntutan struktural di akar bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih transisi seri *airfoil* (tebal ke tipis) yang sesuai dari $r/R = 0{,}15$ hingga ujung bilah.</p>
  <h4>Poin bahasan</h4><p>Zona akar (silinder $\to$ *airfoil* tebal 30–40%, fokus kekuatan &amp; ketidakpekaan kekasaran); zona tengah (21–25%, kompromi $L/D$ &amp; momen); zona ujung (15–18%, fokus $L/D$ tinggi dan kebisingan rendah).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat ternormalisasi $r/R$, ketebalan relatif $t/c$, sudut punah kebisingan tepi belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tetapkan zona fungsional akar/tengah/ujung; (2) periksa sensitivitas kekotoran ($\Delta C_{l,\max}$); (3) pastikan transisi kelengkungan mulus agar tidak menimbulkan konsentrasi tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah modern 55–65 m memadukan penampang silinder pada flange akar, profil 30–35% di $r/R = 0{,}25\text{–}0{,}35$, profil 21–25% di $r/R = 0{,}50\text{–}0{,}70$, dan profil 18% menuju ujung bilah. Latihan: bandingkan dua kandidat profil ujung bilah berdasarkan rasio $L/D$ dan sensitivitas kekasaran.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi bentuk *airfoil* inversi berbasis CFD *adjoint*.</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke desain bilah Bab 8 dan struktur komposit Bab 11; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan profil tipis ber-*L/D* maksimum di dekat akar sehingga bilah melengkung berlebih atau patah akibat beban fatik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Metode Blade Element Momentum (BEM) Klasik dan Koreksi Prandtl</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan teori momentum anulus dengan gaya *airfoil* 2D secara iteratif beserta koreksi kehilangan ujung/akar bilah Prandtl untuk menghitung daya dan gaya dorong rotor nyata.</p>
  <details>
  <summary><h3>A. Segitiga Kecepatan dan Proyeksi Gaya pada Elemen Bilah</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan hubungan vektor antara angin masuk, putaran bilah, dan sudut aliran relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sudut aliran $\phi$, sudut serang $\alpha$, serta koefisien gaya normal $C_n$ dan tangensial $C_t$.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan vektor kecepatan aksial $v_1(1-a)$ dan tangensial $\Omega r(1+a')$; pemisahan gaya menjadi komponen aksial (mendorong menara) dan tangensial (menghasilkan torsi).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut *pitch* total lokal $\theta = \theta_p + \beta$ (derajat), sudut aliran $\phi$, sudut serang $\alpha = \phi - \theta$, koefisien gaya normal $C_n$ dan tangensial $C_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\tan\phi = \frac{v_1(1-a)}{\Omega r(1+a')} = \frac{1-a}{\lambda_r(1+a')}$; $\alpha = \phi - \theta$; $C_n = C_l\cos\phi + C_d\sin\phi$; $C_t = C_l\sin\phi - C_d\cos\phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\phi = 12^\circ$, $\theta = 5^\circ$, $C_l = 1{,}00$, $C_d = 0{,}015$, maka $\alpha = 7^\circ$, $C_n = 1{,}00\cos 12^\circ + 0{,}015\sin 12^\circ = 0{,}981$, dan $C_t = 1{,}00\sin 12^\circ - 0{,}015\cos 12^\circ = 0{,}193$. Latihan: hitung $C_n$ dan $C_t$ saat $C_d = 0{,}08$ dan amati penurunan $C_t$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bilah lurus tegak lurus sumbu rotasi (*no cone angle* dan *no tilt*).</p>
  <h4>Keterkaitan</h4><p>Landasan utama Bab 7B–7F; merujuk Hansen (2015) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda plus dan minus pada $C_t$ atau menggunakan sudut $\theta$ dalam satuan radian saat mengurangkan derajat.</p>
  </details>
  <details>
  <summary><h3>B. Penyetaraan Elemen Bilah dan Momentum Anulus</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan persamaan iteratif tertutup untuk memperbarui faktor induksi $a$ dan $a'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus pembaruan $a$ dan $a'$ pada setiap stasiun radial $r$ dari soliditas lokal $\sigma'$ dan $(C_n, C_t)$.</p>
  <h4>Poin bahasan</h4><p>Independensi antar-anulus; penyetaraan $dT$ elemen vs momentum; penyetaraan $dQ$ elemen vs momentum; makna fisis soliditas $\sigma'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Soliditas lokal $\sigma'(r) = \frac{B c(r)}{2\pi r}$ (tak berdimensi), jumlah bilah $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa koreksi ujung: $a = \left[\frac{4\sin^2\phi}{\sigma' C_n} + 1\right]^{-1}$ dan $a' = \left[\frac{4\sin\phi\cos\phi}{\sigma' C_t} - 1\right]^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\sigma' = 0{,}05$, $\phi = 12^\circ$, $C_n = 0{,}981$, $C_t = 0{,}193$, didapat $a = [4(0{,}0432)/(0{,}0491) + 1]^{-1} = 0{,}221$ dan $a' = [4(0{,}2034)/(0{,}00965) - 1]^{-1} = 0{,}0120$. Latihan: ulangi perhitungan jika $B$ berkurang dari 3 menjadi 2 bilah.</p>
  <h4>Batas Cakupan</h4><p>Persamaan dasar belum menyertakan koreksi kehilangan ujung bilah Prandtl $F$ dan koreksi *turbulent wake*.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 7C dan 7D; merujuk Hansen (2015) Bab 6 dan Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $C_l, C_d$ tetap tanpa menghitung ulang $\alpha = \phi - \theta$ pada setiap iterasi.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Kehilangan Ujung dan Akar Bilah Prandtl ($F$)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki asumsi jumlah bilah tak hingga akibat pusaran ujung bilah (*tip vortex*) dan pangkal bilah (*hub vortex*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor kehilangan Prandtl $F = F_{\text{tip}} F_{\text{hub}}$ dan memasukkannya ke persamaan induksi.</p>
  <h4>Poin bahasan</h4><p>Penyamaan tekanan sisi hisap dan sisi tekan di ujung bilah mengurangi gaya angkat menuju nol di $r = R$; efek serupa pada pangkal bilah $r = R_{\text{hub}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kehilangan ujung $F_{\text{tip}}$, akar $F_{\text{hub}}$, faktor gabungan $F \in (0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$F_{\text{tip}} = \frac{2}{\pi}\arccos\left[\exp\left(-\frac{B(R-r)}{2r\sin\phi}\right)\right]$ dan $F_{\text{hub}} = \frac{2}{\pi}\arccos\left[\exp\left(-\frac{B(r-R_{\text{hub}})}{2r\sin\phi}\right)\right]$; $F = F_{\text{tip}} F_{\text{hub}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $B=3$, $R=57$ m, $r=54$ m, $\phi = 8^\circ$, eksponen $f = \frac{3(3)}{2(54)\sin 8^\circ} = 0{,}5988$, sehingga $F_{\text{tip}} = \frac{2}{\pi}\arccos(e^{-0{,}5988}) = 0{,}630$. Latihan: hitung $F_{\text{tip}}$ pada $r = 30$ m dan jelaskan mengapa nilainya mendekati 1.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pembagian nol saat $r \to R$ dengan menetapkan batas atas numerik $r \le 0{,}995R$ atau $F_{\min} = 10^{-3}$.</p>
  <h4>Keterkaitan</h4><p>Wajib disertakan dalam algoritma iterasi Bab 7D; merujuk Hansen (2015) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi $\arccos$ dalam satuan radian tetapi mengalikan dengan $2/180$ alih-alih $2/\pi$.</p>
  </details>
  <details>
  <summary><h3>D. Algoritma Iterasi Numerik BEM dan Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan komputasi langkah demi langkah untuk menyelesaikan $a$ dan $a'$ pada seluruh segmen bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengimplementasikan prosedur iterasi BEM lengkap dengan *under-relaxation* dan koreksi Glauert-Buhl.</p>
  <h4>Poin bahasan</h4><p>Inisialisasi $a=0, a'=0$; perhitungan $\phi, \alpha, C_l, C_d, C_n, C_t, F$; pembaruan $a$ dengan cabang Glauert ($a > a_c$); kriteria konvergensi $|a^{(k+1)} - a^{(k)}| < 10^{-5}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor relaksasi $\omega_r \in [0{,}2; 0{,}5]$, ambang konvergensi $\varepsilon = 10^{-5}$, lebar elemen $\Delta r$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tebak $a, a'$; (2) hitung $\phi$; (3) cari $C_l, C_d$ dari polar; (4) hitung $C_n, C_t, F$; (5) hitung $a_{\text{baru}}$ (gunakan cabang Glauert jika $a > 0{,}2$ atau $a > 1/3$ Buhl); (6) relaksasi $a \leftarrow (1-\omega_r)a + \omega_r a_{\text{baru}}$; (7) ulangi hingga konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pembagian bilah menjadi 20–30 elemen, algoritma biasanya konvergen dalam 15–40 iterasi per elemen dengan waktu komputasi milidetik di Python. Latihan: tuliskan pseudokode BEM 1-skrip untuk satu kecepatan angin $v_1 = 8$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Model BEM tunak belum menangani dinamika *inflow* atau *yaw* miring (dibahas ringkas pada Bab 9).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membangun kurva daya Bab 13 dan validasi Bab 15; merujuk Hansen (2015) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tidak memakai *under-relaxation* sehingga iterasi berosilasi liar di sekitar sudut *stall*.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi Gaya Dorong, Torsi, dan Koefisien Daya Rotor</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan kontribusi seluruh elemen radial untuk memperoleh performa global turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $T, Q, P, C_p$, dan $C_T$ total menggunakan aturan trapesium atau Simpson sepanjang bentang bilah.</p>
  <h4>Poin bahasan</h4><p>Integrasi dari $R_{\text{hub}}$ hingga $R$; perbedaan gaya normal terhadap momen lentur akar bilah (*flapwise root bending moment*, $M_{\text{root}}$); verifikasi konvergensi jumlah elemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya mekanis rotor $P = \Omega Q$ (W), momen lentur akar $M_{\text{flap}} = \int_{R_{\text{hub}}}^{R} (r - R_{\text{hub}})\,dF_n$ (N$\cdot$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>$T = B\int_{R_{\text{hub}}}^{R} p_n(r)\,dr$ dan $Q = B\int_{R_{\text{hub}}}^{R} r\,p_t(r)\,dr$, dengan $p_n = \frac{1}{2}\rho v_{\text{rel}}^2 c C_n$ dan $p_t = \frac{1}{2}\rho v_{\text{rel}}^2 c C_t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika jumlah bilah $B=3$ dan integrasi satu bilah menghasilkan torsi 550 kN$\cdot$m pada $\Omega = 1{,}4$ rad/s, maka daya rotor $P = 3(550)(1{,}4) = 2.310$ kW. Latihan: hitung momen lentur akar jika beban normal rata-rata $p_n = 4$ kN/m sepanjang bilah 50 m dari $r=2$ m ke $52$ m.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan rugi mekanis *drivetrain* dan efisiensi generator.</p>
  <h4>Keterkaitan</h4><p>Keluaran integrasi menjadi input utama analisis beban struktur Bab 11 dan 14; merujuk Hansen (2015) Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan hasil integrasi satu bilah dengan jumlah bilah $B$.</p>
  </details>
  <details>
  <summary><h3>F. Validasi Kode BEM dan Perbandingan dengan CFD</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, biaya komputasi, dan batas penggunaan metode BEM terhadap CFD RANS/LES.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan BEM memadai untuk desain awal dan kapan simulasi CFD 3D diperlukan.</p>
  <h4>Poin bahasan</h4><p>Waktu komputasi BEM (milidetik) vs CFD (jam hingga hari); ketidakpastian BEM di dekat akar dan ujung (*tip vortex roll-up*); peran uji terowongan angin dan data SCADA.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif prediksi $C_p$ (%), biaya komputasi (CPU-jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi bertahap: (1) uji pada kasus Betz/Glauert ideal; (2) cocokkan dengan kurva daya referensi (misal NREL 5 MW); (3) periksa distribusi beban normal radial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada operasi desain di bawah kecepatan terukur dengan aliran aksial lurus, BEM yang dilengkapi koreksi Prandtl dan Glauert umumnya memprediksi $C_p$ dan gaya dorong dalam beberapa persen dari simulasi CFD jauh lebih mahal. Latihan: jelaskan dua kondisi aliran di mana BEM wajib diverifikasi dengan CFD.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pembuatan *mesh* atau seting solver CFD Navier-Stokes secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum perancangan geometri bilah Bab 8; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai hasil BEM di luar kondisi validitasnya (misalnya *stall* dalam atau aliran *yaw* sangat besar) tanpa koreksi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perancangan Geometri Bilah: Distribusi Chord dan Sudut Puntir (Twist)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur perancangan bentuk luar aerodinamis bilah dari nol berdasarkan teori optimal Glauert dan penyesuaian manufaktur.</p>
  <details>
  <summary><h3>A. Penentuan Parameter Desain Utama ($D, B, \lambda_d, C_{l,d}$)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan spesifikasi awal sebelum menghitung distribusi *chord* dan sudut puntir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio kecepatan ujung desain $\lambda_d$ dan titik operasi $C_{l,d}$ pada rasio $L/D$ maksimum.</p>
  <h4>Poin bahasan</h4><p>Penentuan daya target dan rapat daya rotor ($P_r / A$); alasan pemilihan $B = 3$ untuk stabilitas momen inersia *yaw* dan estetika; pemilihan $\alpha_d$ sedikit di bawah sudut *stall* sebagai margin keamanan hembusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya spesifik $p_s = P_r / A$ (W/m$^2$), $\lambda_d$, koefisien angkat desain $C_{l,d}$, margin *stall* $\Delta\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan awal diameter rotor: $D = \sqrt{\frac{4 P_r}{\pi p_s}}$. Untuk angin darat kelas sedang-rendah, turbin modern umumnya memiliki $p_s \approx 220\text{–}300$ W/m$^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk daya $2.500$ kW dan $p_s = 245$ W/m$^2$, diperoleh $D = \sqrt{4(2.500.000)/(\pi\cdot 245)} = 114{,}0$ m (identik dengan skala Gamesa G114-2,5 MW). Latihan: hitung $D$ yang dibutuhkan untuk turbin 3,6 MW dengan $p_s = 271$ W/m$^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi rinci biaya bilah terhadap tinggi menara pada level proyek.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 8B–8E; merujuk Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\alpha_d$ tepat di puncak $C_{l,\max}$ sehingga hembusan angin kecil langsung memicu *stall* dan kehilangan daya.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi *Chord* Optimal Betz dan Schmitz</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus distribusi panjang *chord* sepanjang bentang bilah untuk ekstraksi daya maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang *chord* lokal $c(r)$ menggunakan formulasi Betz (tanpa rotasi *wake*) dan Schmitz (dengan rotasi *wake*).</p>
  <h4>Poin bahasan</h4><p>Perbandingan bentuk *chord* Betz vs Schmitz di dekat akar; mengapa *chord* membesar tajam ke arah akar sehingga harus dipotong (*linearized*) demi manufaktur dan transportasi jalan raya.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang *chord* optimal $c_{\text{opt}}(r)$ (m), sudut aliran lokal $\phi(r)$ (rad atau derajat), $C_{l,d}$, jumlah bilah $B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Schmitz: $c_{\text{opt}}(r) = \frac{16\pi r}{B\,C_{l,d}}\sin^2\left(\frac{1}{3}\arctan\frac{R}{\lambda_d r}\right)$. Rumus Betz: $c_{\text{opt}}(r) = \frac{8\pi r}{B\,C_{l,d}}(1 - \cos\phi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r = 30$ m, $B = 3$, $C_{l,d} = 1{,}0$, dan $\phi = 8^\circ$, rumus Betz memberi $c_{\text{opt}} = \frac{8\pi(30)}{3(1{,}0)}(1 - \cos 8^\circ) = 2{,}446$ m. Latihan: hitung $c_{\text{opt}}$ pada $r = 10, 20, 40, 55$ m untuk $R = 57$ m.</p>
  <h4>Batas Cakupan</h4><p>Di atas batas transportasi jalan (umumnya *chord* maksimum 4,0–4,5 m), profil harus dimodifikasi secara struktural.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam linearisasi Bab 8D; merujuk Hansen (2015) Bab 8 dan Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan *chord* mendekati nol persis di $r=R$ atau selebar 8 m di dekat akar tanpa mempertimbangkan batas angkut.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi Sudut Puntir (*Twist*, $\beta(r)$) Optimal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut puntir geometrik agar setiap stasiun radial bekerja mendekati sudut serang desain $\alpha_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan profil sudut $\theta(r)$ dan puntir $\beta(r) = \theta(r) - \theta_{\text{tip}}$ dari akar hingga ujung bilah.</p>
  <h4>Poin bahasan</h4><p>Kenaikan sudut datang $\phi$ ke arah akar akibat kecepatan tangensial $\Omega r$ yang lebih kecil; efek *twist* besar di pangkal (10°–20°) dan mengecil mendekati ujung (0°–2°).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut aliran optimal $\phi_{\text{opt}}(r) = \frac{2}{3}\arctan\left(\frac{1}{\lambda_r}\right)$, sudut puntir lokal $\beta(r)$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\theta(r) = \phi_{\text{opt}}(r) - \alpha_d$ dan $\beta(r) = \theta(r) - \theta(R)$. Pada $a=1/3, a'\approx 0$: $\phi_{\text{opt}} \approx \arctan\left(\frac{2}{3\lambda_r}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda_d = 8$ dan $\alpha_d = 6^\circ$, pada $r/R = 0{,}2$ ($\lambda_r = 1{,}6$) diperoleh $\phi_{\text{opt}} = \frac{2}{3}\arctan(1/1{,}6) = 21{,}34^\circ$, sehingga $\theta = 15{,}34^\circ$. Pada $r/R = 0{,}9$ ($\lambda_r = 7{,}2$), $\phi_{\text{opt}} = 5{,}27^\circ$ sehingga $\theta = -0{,}73^\circ$. Latihan: hitung selisih puntir total antara $r/R = 0{,}2$ dan $0{,}9$.</p>
  <h4>Batas Cakupan</h4><p>Sudut *pitch* absolut diatur dinamis saat operasi di atas kecepatan angin terukur (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menentukan bentuk cetakan (*mold*) bilah pada Bab 11; merujuk Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuat bilah tanpa puntir (*untwisted*) untuk turbin skala MW yang mengakibatkan akar selalu *stall* atau ujung bekerja tidak efisien.</p>
  </details>
  <details>
  <summary><h3>D. Linearisasi *Chord*, Batas Transportasi, dan Penyesuaian Akar Bilah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kurva *chord* ideal menjadi geometri praktis yang ekonomis untuk dicetak dan diangkut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan linearisasi *chord* antara $r/R = 0{,}25$ dan $0{,}95$ serta mengevaluasi penurunan kecil $C_p$ yang dihasilkan.</p>
  <h4>Poin bahasan</h4><p>Pemangkasan *chord* maksimum ($c_{\max} \le 4{,}2\text{–}4{,}5$ m) untuk melewati jalan raya dan jembatan; transisi akar ke lingkaran *root flange*; penipisan ujung (*tip taper*) atau *winglet* untuk menekan pusaran ujung.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan *chord* linear $dc/dr$, faktor *taper*, diameter baut pangkal bilah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) kunci $c$ di $r/R = 0{,}7$ dan $0{,}9$; (2) tarik garis lurus ke $r/R = 0{,}25$; (3) potong $c_{\max}$ bila melebihi batas logistik; (4) uji ulang performa dengan kode BEM Bab 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: linearisasi *chord* pada turbin 3 bilah modern umumnya hanya menurunkan $C_p$ puncak sebesar 1%–2% tetapi memangkas biaya cetakan dan mempermudah pengangkutan darat secara signifikan. Latihan: bandingkan $C_p$ bilah ideal vs bilah terlinearisasi pada skrip BEM sederhana.</p>
  <h4>Batas Cakupan</h4><p>Optimasi bentuk *tip* aeroakustik (*serrated trailing edge*) diuraikan singkat pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain aerodinamis dengan kendala manufaktur dan struktur Bab 11; merujuk Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan bentuk hiperbolik eksak pada akar bilah tanpa mengecek ruang tanam baut (*root studs*) dan lebar truk pengangkut.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Kurva $C_p(\lambda, \theta_p)$ dari Desain Bilah</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan peta permukaan kinerja rotor sebagai dasar kendali torsi dan *pitch*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kontur $C_p(\lambda, \theta_p)$ untuk menemukan pasangan $(\lambda_{\text{opt}}, \theta_{p,\text{opt}})$ serta sensitivitas daya terhadap sudut *pitch*.</p>
  <h4>Poin bahasan</h4><p>Puncak tunggal $C_{p,\max}$ pada rezim operasi parsial; kemiringan kurva $\partial C_p / \partial \theta_p$ untuk pengendalian daya di atas $v_{\text{rated}}$; kurva $C_T(\lambda, \theta_p)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta koefisien daya $C_p(\lambda, \theta_p)$, sudut *pitch* kolektif $\theta_p$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: jalankan BEM untuk kisi $\lambda \in [3, 12]$ dan $\theta_p \in [-4^\circ, 25^\circ]$ lalu cari nilai maksimum global $C_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peta $C_p(\lambda, \theta_p)$ menunjukkan bahwa menaikkan $\theta_p$ ke arah *feathering* ($+$) menurunkan $C_p$ dan gaya dorong $C_T$ secara drastis pada angin kencang. Latihan: jelaskan arti fisik nilai $\theta_p = 90^\circ$ pada kondisi parkir darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendali MPC atau *individual pitch control* penuh.</p>
  <h4>Keterkaitan</h4><p>Input langsung bagi Bab 13 (sistem kendali turbin); merujuk Hansen (2015) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya satu kurva $C_p(\lambda)$ tanpa sudut *pitch* sehingga tidak dapat memodelkan pembatasan daya di atas $v_{\text{rated}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aerodinamika Tiga Dimensi, Stall Dinamis, dan Keadaan Turbulent Wake</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fenomena aerodinamis lanjutan yang melampaui asumsi aliran 2D tunak, terutama efek rotasi di akar bilah, sudut miring *yaw*, dan respons transien hembusan angin.</p>
  <details>
  <summary><h3>A. Efek Rotasi 3D (*Stall Delay* / Pompa Sentrifugal)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bilah berputar mampu menghasilkan $C_l$ jauh lebih tinggi dari data terowongan angin 2D di dekat akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi Snel atau Du-Selig untuk memodifikasi koefisien angkat 2D di daerah akar bilah ($r/R < 0{,}4$).</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal memompa lapisan batas yang terpisah ke arah ujung bilah; gaya Coriolis menekan ketebalan separasi sehingga menunda *stall*; pengaruh besar rasio $c/r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor koreksi 3D $f_L$, koefisien angkat potensial $C_{l,\text{pot}} = 2\pi(\alpha - \alpha_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus koreksi Snel: $C_{l,3D} = C_{l,2D} + 3\left(\frac{c}{r}\right)^2 (C_{l,\text{pot}} - C_{l,2D})$ (dibatasi pada bagian akar bilah dengan $\alpha > \alpha_{\text{stall}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di $r/R = 0{,}25$ dengan $c/r = 0{,}25$, faktor $3(c/r)^2 = 0{,}1875$, menaikkan $C_l$ sebesar hampir 19% dari selisih terhadap garis potensial. Latihan: hitung pengaruhnya bila $c/r = 0{,}05$ (ujung bilah) dan simpulkan mengapa efek 3D kecil di ujung.</p>
  <h4>Batas Cakupan</h4><p>Model analitik ini merupakan pendekatan semi-empiris; akurasi tertinggi diperoleh melalui CFD 3D.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan model BEM Bab 7; merujuk Hansen (2015) Bab 3 dan Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koreksi Snel di seluruh bentang bilah termasuk bagian luar di mana aliran sudah dominan 2D.</p>
  </details>
  <details>
  <summary><h3>B. Model Aliran Miring (*Yawed Inflow*) dan Ketidaksimetrian Beban</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek ketidakselarasan antara arah angin dan sumbu rotor terhadap daya dan beban siklik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan daya akibat sudut *yaw* $\gamma$ dan memahami munculnya beban bolak-balik frekuensi 1P.</p>
  <h4>Poin bahasan</h4><p>Hukum kosinus ideal $P(\gamma) \approx P_0 \cos^3\gamma$ vs data empiris $\cos^p\gamma$ ($p \approx 1{,}8\text{–}2{,}0$); variasi sudut azimutal kecepatan relatif; model *skewed wake* Glauert.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut *yaw* $\gamma$ (derajat), sudut azimut $\psi$ (derajat), eksponen rugi *yaw* $p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan empiris daya pada aliran miring: $P(\gamma) = P_0 \cos^p\gamma$ (dengan $p \approx 2$ untuk turbin utilitas modern). Koreksi induksi *skewed wake*: $a(\psi) = a_0\left[1 + K(\chi)\frac{r}{R}\sin\psi\right]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $p = 2$, kesalahan *yaw* sebesar $\gamma = 15^\circ$ menurunkan daya sebesar $1 - \cos^2 15^\circ = 6{,}7\%$ (bukan hanya 3,4%). Latihan: bandingkan rugi daya pada $\gamma = 10^\circ$ dan $\gamma = 20^\circ$ untuk $p=2$ vs $p=3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan *wake steering* penuh antar-barisan turbin (disinggung di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aerodinamika ke sistem *yaw* Bab 12 dan optimasi *wake* Bab 16; merujuk Hansen (2015) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan *yaw* $10^\circ\text{–}15^\circ$ dapat diabaikan karena $\cos 15^\circ \approx 0{,}97$.</p>
  </details>
  <details>
  <summary><h3>C. *Dynamic Stall* dan Model Beddoes-Leishman Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Membahas lonjakan gaya angkat sesaat (*overshoot*) saat sudut serang berubah cepat akibat hembusan atau *tower shadow*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme histeresis kurva $C_l(\alpha)$ pada aliran tak tunak dan dampaknya pada beban *fatigue*.</p>
  <h4>Poin bahasan</h4><p>Pembentukan dan pelepasan pusaran tepi depan (*leading-edge vortex*); beda antara *dynamic stall* terlampaui vs *static stall*; dampak pada getaran *edgewise* dan *flapwise* bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tereduksi $k_r = \frac{\omega c}{2 v_{\text{rel}}}$ (tak berdimensi), konstanta waktu peluruhan separasi $\tau_f = 4 c / v_{\text{rel}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $k_r > 0{,}05$, aliran harus dianggap tak tunak (*unsteady*). Model Øye relaksasi derajat satu: $\tau_f \frac{df_s}{dt} + f_s = f_s^{\text{stat}}$, dengan $C_l = f_s C_{l,\text{att}} + (1-f_s) C_{l,\text{sep}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $c = 2{,}0$ m, $v_{\text{rel}} = 40$ m/s, dan frekuensi gangguan 1P sebesar $\omega = 1{,}5$ rad/s, $k_r = 1{,}5(2)/(80) = 0{,}0375$; namun pada gangguan 3P ($4{,}5$ rad/s), $k_r = 0{,}1125 > 0{,}05$ sehingga efek tak tunak signifikan. Latihan: hitung konstanta waktu $\tau_f$ pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Implementasi matriks penuh Beddoes-Leishman 12-state tidak diturunkan; disajikan konsep dan parameter kunci.</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi simulasi beban aeroelastik Bab 11 dan 14; merujuk Hansen (2015) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai polar *airfoil* statis murni untuk menghitung beban puncak akibat hembusan angin cepat (*gust*).</p>
  </details>
  <details>
  <summary><h3>D. *Dynamic Inflow* dan Respons Transien Perubahan *Pitch*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterlambatan respons kecepatan induksi *wake* saat sudut *pitch* bilah digerakkan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami munculnya lonjakan daya/gaya dorong sesaat (*overshoot*) saat pengendali melakukan *pitching*.</p>
  <h4>Poin bahasan</h4><p>Inersia massa udara di dalam tabung arus; perbandingan waktu respons aktuator *pitch* (~detik) terhadap waktu transit *wake* ($D/v_1$); pemodelan Øye *dynamic inflow* dua persamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu lambat $\tau_1 = \frac{1{,}1}{1-1{,}3a}\frac{R}{v_1}$ (s) dan konstanta waktu cepat $\tau_2$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kualitatif: bila laju perubahan *pitch* cepat dibanding $\tau_1$, gaya aerodinamis bereaksi dengan kecepatan induksi lama terlebih dahulu sehingga terjadi lonjakan torsi/gaya dorong sebelum turun ke nilai tunak baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 57$ m, $v_1 = 10$ m/s, dan $a = 0{,}3$, $\tau_1 = \frac{1{,}1}{0{,}61}(5{,}7) = 10{,}28$ detik — jauh lebih lama dibanding perubahan *pitch* $5^\circ$/detik. Latihan: hitung $\tau_1$ untuk rotor 15 MW ($R = 120$ m) pada $v_1 = 10$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas pada level konsep dan estimasi orde besar konstanta waktu.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dinamika *loop* kendali pada Bab 13; merujuk Hansen (2015) Bab 9 dan Burton et al. (2021) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Merancang pengendali *pitch* terlalu agresif dengan asumsi *inflow* berubah seketika (*quasi-steady*).</p>
  </details>
  <details>
  <summary><h3>E. Bayangan Menara (*Tower Shadow*) dan Ketidakseragaman *Wind Shear*</h3></summary>
  <p><strong>Catatan:</strong> Mengukur eksitasi beban periodik 1P dan 3P akibat bilah melintasi menara dan perbedaan tinggi atas-bawah rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung variasi kecepatan angin antara puncak dan dasar sapuan rotor serta implikasi kelelahan struktur.</p>
  <h4>Poin bahasan</h4><p>Beda kecepatan atas vs bawah rotor pada turbin berdiameter besar; model potensial defisit kecepatan di depan menara silinder (*upwind*) vs *wake* tajam di belakang menara (*downwind*).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter menara $D_t$ (m), jarak bebas rotor ke menara $x$ (m), defisit kecepatan relatif $\Delta v / v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model aliran potensial di depan menara berjarak $x$ (di bidang $y$): $v(x, y) = v_0\left[1 - \frac{(D_t/2)^2(x^2-y^2)}{(x^2+y^2)^2}\right]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $D_t = 4{,}0$ m dan jarak depan $x = 6{,}0$ m tepat di depan sumbu menara ($y=0$), defisit kecepatan adalah $(2/6)^2 = 11{,}1\%$, menghasilkan pulsa beban 3P setiap kali salah satu bilah lewat. Latihan: hitung defisit serupa jika jarak aman diperbesar menjadi $x = 8{,}0$ m.</p>
  <h4>Batas Cakupan</h4><p>Interaksi aeroelastik struktur menara dibahas terpadu pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber beban siklik bagi analisis *fatigue* Bab 11; merujuk Burton et al. (2021) Bab 3 &amp; 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang *rotor overhang* terlalu pendek sehingga selain risiko benturan ujung bilah, defisit *tower shadow* juga mempercepat *fatigue*.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Klasifikasi Turbin Angin: HAWT, VAWT, dan Evolusi Turbin Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan arsitektur sumbu horizontal (HAWT) dan vertikal (VAWT) beserta tren peningkatan ukuran rotor modern untuk darat dan lepas pantai.</p>
  <details>
  <summary><h3>A. Turbin Sumbu Horizontal (HAWT): *Upwind* vs *Downwind*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa konfigurasi 3 bilah *upwind* mendominasi pasar PLTB utilitas global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan dan kelemahan konfigurasi *upwind* vs *downwind* serta jumlah bilah 2 vs 3.</p>
  <h4>Poin bahasan</h4><p>Keunggulan *upwind* (tanpa *tower wake* tajam, kebisingan impulsif rendah); kebutuhan motor *yaw* aktif; keunggulan *downwind* (orientasi pasif, tetapi bising dan beban fatik tinggi); perbandingan estetika dan dinamika inersia 2 vs 3 bilah.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut *cone* $\theta_c$ (derajat), sudut *tilt* $\theta_t$ (derajat), jarak bebas *tip-to-tower* (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi jarak aman bilah: gunakan kombinasi *tilt* ($4^\circ\text{–}6^\circ$), *cone* ($2^\circ\text{–}4^\circ$), *overhang*, dan defleksi bilah maksimum akibat hembusan ekstrem agar jarak bersih tetap positif sesuai IEC 61400-1:2019.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hampir seluruh PLTB komersial skala MW (termasuk Sidrap dan Jeneponto) memakai HAWT 3 bilah *upwind* dengan kendali *pitch* aktif. Latihan: sebutkan 2 alasan mengapa turbin 2 bilah masih diteliti untuk lepas pantai.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detail turbin angin mikro atau atap bangunan (`IEC 61400-2`).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori aerodinamika Bab 4–9 ke arsitektur mesin nyata Bab 11–14; merujuk Manwell et al. (2024) Bab 1 &amp; 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan HAWT *downwind* selalu lebih murah karena tidak butuh *yaw* tanpa menghitung biaya fatik akibat *tower wake*.</p>
  </details>
  <details>
  <summary><h3>B. Turbin Sumbu Vertikal (VAWT): Darrieus dan Savonius</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan prinsip kerja gaya seret (Savonius) dan gaya angkat (Darrieus/H-rotor) pada VAWT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai karakteristik torsi, efisiensi $C_p$, dan alasan keterbatasan skala komersial VAWT dibanding HAWT.</p>
  <h4>Poin bahasan</h4><p>Keunggulan VAWT (omnidirectional tanpa *yaw*, generator dekat tanah); kelemahan utama (variasi sudut serang siklik $360^\circ$, *dynamic stall* terus-menerus, beban fatik tinggi, $C_p$ lebih rendah pada skala utilitas).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien daya tipikal: Savonius $C_p \approx 0{,}15\text{–}0{,}25$; Darrieus/H-rotor $C_p \approx 0{,}30\text{–}0{,}40$; HAWT modern $C_p \approx 0{,}45\text{–}0{,}50$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip *Single/Multiple Streamtube* membagi lintasan melingkar bilah menjadi zona hulu dan hilir untuk mengestimasi sudut serang sesaat sebagai fungsi azimut $\psi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan angin sama, bilah Darrieus mengalami perubahan sudut serang dari positif ke negatif setiap satu putaran sehingga memicu beban bolak-balik tinggi pada sambungan *strut*. Latihan: bandingkan keunggulan Savonius vs HAWT untuk stasiun sensor angin terpencil.</p>
  <h4>Batas Cakupan</h4><p>Model DMST (*Double Multiple Streamtube*) penuh hanya disinggung secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi sebelum masuk ke detail komponen HAWT Bab 11–12; merujuk Hansen (2015) Bab 16 dan Manwell et al. (2024) Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim VAWT selalu lebih efisien daripada HAWT di ruang terbuka skala MW tanpa bukti data $C_p$ lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Penskalaan (*Square-Cube Law*) dan Tren Ukuran Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pembesaran diameter rotor terhadap daya, massa, dan momen lentur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum penskalaan geometrik untuk menganalisis mengapa teknologi material komposit dan kendali aktif menjadi kunci turbin raksasa.</p>
  <h4>Poin bahasan</h4><p>Daya sebanding $D^2$ sedangkan massa/volume geometrik sebanding $D^3$ (jika tanpa inovasi material); peran serat karbon, desain bilah lebih ramping, dan *load alleviation* dalam mematahkan tren kubik murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter rotor $D$ (m), daya $P \propto D^2$, torsi $Q \propto D^3$, massa ideal $m \propto D^3$ (eksponen aktual modern $\approx 2{,}3\text{–}2{,}6$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila kecepatan angin dan $v_{\text{tip}}$ dijaga konstan: $P_2/P_1 = (D_2/D_1)^2$, $\Omega_2/\Omega_1 = (D_1/D_2)$, dan $Q_2/Q_1 = (D_2/D_1)^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan diameter rotor dari 80 m ke 160 m menaikkan daya 4 kali lipat tetapi menaikkan torsi poros utama 8 kali lipat (alasan turbin besar beralih ke generator *direct-drive* atau *medium-speed gearbox*). Latihan: hitung rasio daya dan torsi dari rotor 114 m ke 130 m.</p>
  <h4>Batas Cakupan</h4><p>Batas logistik jalan raya membatasi ukuran turbin darat di banyak negara.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan tren *drivetrain* Bab 12 dan keekonomian LCOE Bab 17; merujuk Burton et al. (2021) Bab 1 &amp; 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira penggandaan panjang bilah hanya menggandakan berat dan biaya poros utama.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi Turbin Darat (*Onshore*) vs Lepas Pantai (*Offshore*)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kendala desain, kapasitas terpasang, dan faktor kapasitas antara PLTB darat dan laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan spesifikasi teknis utama turbin *onshore* (2–6 MW) dan *offshore* (8–15+ MW).</p>
  <h4>Poin bahasan</h4><p>Angin laut lebih kencang dan lebih rendah turbulensi; tidak ada batas logistik jembatan darat; tantangan beban gelombang/arus, korosi garam, dan biaya instalasi serta pemeliharaan tinggi (TIC USD 2.852/kW vs USD 1.041/kW menurut IRENA 2025).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya investasi total (*Total Installed Cost*, TIC) USD/kW, jarak lepas pantai (km), kedalaman air (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan IRENA (2025) untuk proyek global 2024: TIC *onshore* rata-rata USD 1.041/kW dengan LCOE USD 0,034/kWh; TIC *offshore* rata-rata USD 2.852/kW.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena tidak terhalang logistik truk darat, rotor turbin lepas pantai dapat melampaui 220 m dan kapasitas mencapai belasan MW untuk menekan biaya fondasi dan kabel per MW. Latihan: sebutkan 3 alasan mengapa PLTB tahap awal di Indonesia masih berfokus pada *onshore*.</p>
  <h4>Batas Cakupan</h4><p>Hidrodinamika fondasi lepas pantai terapung (*floating wind*) sesuai IEC 61400-3-2 hanya disinggung ringkas.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks ekonomi bagi Bab 17 (LCOE) dan Bab 18 (studi kasus Indonesia); merujuk IRENA (2025) dan Manwell et al. (2024) Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan biaya modal per MW *offshore* dan *onshore* secara langsung tanpa memasukkan perbedaan faktor kapasitas dan biaya transmisi.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pemilihan Kelas Turbin untuk Lokasi Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum matriks kecocokan antara parameter angin situs dan pilihan platform turbin komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur seleksi awal turbin yang seimbang antara produksi energi dan keandalan struktural. Sumber: IEC 61400-1 (2019); Manwell dkk. (2024).</p>
  <h4>Poin bahasan</h4><p>Pencocokan kecepatan rata-rata ($v_{\text{ave}}$), ekstrem ($V_{\text{ref}}$), dan turbulensi ($I_{\text{ref}}$); kelas IEC I/II/III/S/T; ukuran rotor spesifik (*low wind* vs *high wind* platform).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas angin IEC 61400-1:2019 (I, II, III, T), kategori turbulensi (A+, A, B, C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cocokkan $V_{e50}$ situs terhadap $V_{\text{ref}}$ turbin; (2) cocokkan $TI$ pada 15 m/s terhadap kelas A/B/C; (3) pilih diameter rotor terbesar yang masih memenuhi batas beban kelelahan dan izin kebisingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gamesa G114-2,5 MW berkelas IEC IIa ($V_{\text{ref}} = 42{,}5$ m/s, $I_{\text{ref}} = 0{,}16$) dirancang untuk angin menengah-kuat dengan turbulensi tinggi, sesuai untuk perbukitan Sidrap. Latihan: tentukan apakah situs dengan $v_{\text{ave}} = 6{,}5$ m/s dan $TI = 0{,}18$ lebih tepat memakai rotor besar berkelas IIIa atau IIa.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi sertifikasi beban akhir situs dilakukan oleh produsen dengan simulasi *aeroelastic* penuh.</p>
  <h4>Keterkaitan</h4><p>Mengarah ke detail komponen mekanis Bab 11–14; merujuk IEC 61400-1:2019.</p>
  <h4>Kesalahan umum</h4><p>Memilih turbin berkapasitas besar (*high specific power*) di situs angin sedang sehingga rotor jarang mencapai daya terukur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Struktur dan Material Bilah Komposit serta Beban Mekanis Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur struktural bilah modern, sifat material komposit serat kaca/karbon, mode beban utama, dan umur kelelahan 20 tahun.</p>
  <details>
  <summary><h3>A. Arsitektur Penampang Bilah: *Spar Cap*, *Shear Web*, dan Kulit</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran masing-masing elemen penampang dalam menahan lentur, geser, dan torsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan distribusi tegangan lentur *flapwise* dan *edgewise* serta fungsi balok utama (*spar*) pada bilah komposit.</p>
  <h4>Poin bahasan</h4><p>Kulit luar aerodinamis (*shell*); sabuk utama (*spar cap*) penahan lentur *flapwise*; badan geser (*shear web*) penahan gaya geser dan tekuk (*buckling*); sambungan akar silinder berulir (*root bushing*).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen inersia area $I_{xx}, I_{yy}$ (m$^4$), tegangan lentur $\sigma = M y / I$ (MPa), modulus elastisitas efektif $E$ (GPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penampang kotak (*box spar*), *spar cap* memikul sebagian besar momen lentur *flapwise*, sedangkan *shear web* memikul gaya geser vertikal dan mencegah deformasi ovalisasi kulit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemisahan *flapwise* (tegak lurus bidang rotor, akibat dorong angin) dan *edgewise* (di bidang rotor, akibat gravitasi dan torsi) menentukan ketebalan laminat di titik maksimum *chord*. Latihan: jelaskan mengapa *spar cap* ditempatkan pada ketebalan maksimum *airfoil*.</p>
  <h4>Batas Cakupan</h4><p>Analisis elemen hingga (*FEA*) laminat 3D penuh berada di luar cakupan cetak biru ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain aerodinamis Bab 8; merujuk Burton et al. (2021) Bab 7 dan IEC 61400-5:2020.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan penguat utama hanya pada kulit luar yang tipis sehingga rentan mengalami *local buckling*.</p>
  </details>
  <details>
  <summary><h3>B. Material Komposit: GFRP, CFRP, Inti *Sandwich*, dan Perekat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat mekanis dan ekonomi serat kaca (*glass fiber*) dan serat karbon (*carbon fiber*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi material serat, resin epoksi/poliester, dan inti *balsa*/busa PVC untuk bilah skala utilitas.</p>
  <h4>Poin bahasan</h4><p>Rasio kekuatan-terhadap-berat (*specific strength*) dan kekakuan-terhadap-berat; keunggulan GFRP (murah, tahan impak) vs CFRP (sangat kaku dan ringan untuk bilah panjang $>60$ m); inti *sandwich* pencegah tekuk; proses *vacuum infusion*.</p>
  <h4>Definisi &amp; notasi</h4><p>Modulus Young $E$ (GPa), rapat massa $\rho_m$ (kg/m$^3$), kekuatan tarik $\sigma_u$ (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria desain kekakuan spesifik: bandingkan $E/\rho_m$. CFRP searah (*unidirectional*) memiliki kekakuan spesifik jauh lebih tinggi daripada GFRP, namun menuntut kontrol ketiadaan kerutan serat (*fiber waviness*) ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah Gamesa G114-2,5 MW menggunakan poliester diperkuat serat kaca (GFRP), sedangkan turbin lepas pantai raksasa sering menggabungkan *spar cap* CFRP guna memangkas massa rotor. Latihan: sebutkan 2 risiko manufaktur pada sambungan lem *trailing edge*.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci kimia polimerisasi resin (ranah Bidang 07 KIMIA).</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi pemahaman umur lelah Bab 11C dan daur ulang Bab 19E; merujuk Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai CFRP untuk seluruh kulit bilah sehingga harga melonjak dan rentan kerusakan petir tanpa proteksi konduktif.</p>
  </details>
  <details>
  <summary><h3>C. Beban Kelelahan (*Fatigue*) dan Aturan Kerusakan Palmgren-Miner</h3></summary>
  <p><strong>Catatan:</strong> Menghitung akumulasi kerusakan siklik selama umur operasi rencana 20 tahun ($>10^8$ siklus).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan Palmgren-Miner pada spektrum tegangan hasil perhitungan *rainflow counting*.</p>
  <h4>Poin bahasan</h4><p>Sumber beban siklik (gravitasi 1P untuk *edgewise*, geseran angin &amp; *tower shadow* untuk *flapwise*, turbulensi acak); kurva S–N (*Wöhler*); faktor keamanan parsial material.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah siklus aktual $n_i$, batas siklus gagal $N_i$ pada tingkat tegangan $S_i$, indeks kerusakan kumulatif $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan Miner: $D = \sum_{i=1}^{k} \frac{n_i}{N_i} \le D_{\text{izin}}$ (umumnya $\le 1{,}0$ setelah dikalikan faktor keamanan parsial beban dan material sesuai IEC 61400-1:2019 / IEC 61400-5:2020).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika spektrum memberi tiga kelas beban $(n_i, N_i) = (10^6, 10^7), (2\times 10^5, 5\times 10^5), (10^4, 5\times 10^4)$, maka $D = 0{,}70$ (masih di bawah 1,0 namun perlu margin keamanan). Latihan: hitung sisa umur desain bila frekuensi siklus beban menengah naik 50%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan spektrum *rainflow* dilakukan melalui perangkat lunak aeroelastik (misal OpenFAST).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan beban siklik Bab 9E ke desain standar IEC Bab 14; merujuk Hansen (2015) Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira kegagalan bilah hanya terjadi pada angin badai ekstrem padahal kelelahan siklik mendominasi umur struktur.</p>
  </details>
  <details>
  <summary><h3>D. Dinamika Struktur dan Frekuensi Pribadi Bilah (Diagram Campbell)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari resonansi antara frekuensi alami bilah/menara dan eksitasi putaran 1P serta 3P.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca diagram Campbell untuk memastikan tidak ada perpotongan frekuensi kritis pada rentang kecepatan operasi.</p>
  <h4>Poin bahasan</h4><p>Mode getar *flapwise* dan *edgewise*; efek pengakuan sentrifugal (*centrifugal stiffening*); penempatan frekuensi alami menara *soft-stiff* di antara frekuensi 1P dan 3P.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi eksitasi $f_{1P} = N/60$ (Hz), $f_{3P} = 3N/60$ (Hz), frekuensi alami struktur $f_n$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung rentang $f_{1P}$ dan $f_{3P}$ dari $N_{\min}$ ke $N_{\max}$; (2) sisipkan margin minimal $\pm 10\%$ antara $f_n$ menara/bilah dan garis eksitasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan nominal 14,6 rpm, $f_{1P} = 0{,}243$ Hz dan $f_{3P} = 0{,}730$ Hz; menara *soft-stiff* dirancang memiliki frekuensi alami lentur sekitar 0,32–0,45 Hz. Latihan: hitung rentang 1P dan 3P untuk rotor yang beroperasi 7,8–14,8 rpm.</p>
  <h4>Batas Cakupan</h4><p>Formulasi elemen *beam* kontinu dan matriks massa-kekakuan diringkas dari Hansen (2015) Bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi desain menara Bab 14A; merujuk Hansen (2015) Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan frekuensi alami menara terlalu dekat dengan 3P pada putaran nominal sehingga memicu getaran hebat.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Petir dan Pengujian Statis/Fatik Bilah Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlindungan terhadap sambaran petir di puncak bilah dan uji sertifikasi sebelum produksi massal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sistem reseptor petir, *down conductor*, serta jenis uji skala penuh menurut IEC 61400-23.</p>
  <h4>Poin bahasan</h4><p>Reseptor logam di ujung bilah; kabel penyalur ke hub dan pembumian menara; bahaya ledakan uap air/delaminasi akibat petir; uji lentur statis dan uji *fatigue* jutaan siklus di fasilitas uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona proteksi petir, rasio beban uji ultimit terhadap beban desain karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengujian: (1) uji frekuensi alami dan massa; (2) uji beban statis ekstrem ke arah *flapwise/edgewise*; (3) uji *fatigue* dipercepat; (4) inspeksi ultrasonik/termografi pasca-uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah modern 55–65 m diuji dengan aktuator resiprokal selama berbulan-bulan untuk memvalidasi prediksi umur 20 tahun sebelum memperoleh sertifikasi tipe. Latihan: jelaskan risiko jika sambungan reseptor ujung bilah teroksidasi.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain kelistrikan arrester dan pembumian gardu induk masuk Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan bilah sebelum masuk ke komponen dalam *nacelle* Bab 12; merujuk Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resin komposit bersifat isolator murni sehingga aman dari sambaran petir tanpa konduktor penyalur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Drivetrain, Gearbox, Bantalan, Nacelle, dan Yaw/Pitch</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen mekanis utama di dalam *nacelle* yang menyalurkan torsi rotor menuju generator serta mengarahkan posisi rotor dan sudut bilah.</p>
  <details>
  <summary><h3>A. Konfigurasi *Drivetrain*: *Geared* vs *Direct-Drive* vs *Medium-Speed*</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga arsitektur utama transmisi daya mekanis pada turbin modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi *trade-off* antara ukuran, berat, biaya pemeliharaan, dan efisiensi ketiga konfigurasi *drivetrain*.</p>
  <h4>Poin bahasan</h4><p>*High-speed geared* (3 tingkat, rasio ~1:100–1:130, misal Gamesa G114-2,5 MW); *direct-drive* tanpa *gearbox* (generator sinkron magnet permanen besar, misal Siemens SWT-3.6-130); *medium-speed* hibrida (1–2 tingkat *planetary*).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio gigi $i = N_{\text{gen}} / N_{\text{rotor}}$, efisiensi transmisi mekanis $\eta_m$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan torsi ideal: $Q_{\text{HSS}} = Q_{\text{LSS}} / i$ dan dengan efisiensi: $Q_{\text{HSS}} = \eta_m Q_{\text{LSS}} / i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gamesa G114-2,5 MW ($N = 14{,}6$ rpm, rasio $1{:}130$) berputar pada $N_{\text{gen}} = 1.898$ rpm; Siemens SWT-3.6-130 bersifat *direct-drive* sehingga generator berputar lambat di $12{,}8$ rpm. Latihan: bandingkan keunggulan *direct-drive* untuk PLTB lepas pantai dan daerah terpencil.</p>
  <h4>Batas Cakupan</h4><p>Rincian belitan stator, magnet permanen, dan elektronika daya generator berada pada Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan torsi rotor Bab 7 dengan struktur *nacelle* Bab 12B–12E; merujuk Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira penghapusan *gearbox* pada *direct-drive* selalu menghilangkan kebutuhan perawatan mekanis seluruhnya.</p>
  </details>
  <details>
  <summary><h3>B. *Gearbox* Turbin Angin: Tingkat *Planetary* dan *Helical* (IEC 61400-4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan transmisi torsi sangat besar pada putaran rendah dan tantangan pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung torsi poros kecepatan rendah (*LSS*) dan kecepatan tinggi (*HSS*) serta mengidentifikasi mode kegagalan umum *gearbox*.</p>
  <h4>Poin bahasan</h4><p>Tahap *planetary* untuk menampung torsi tinggi dengan dimensi kompak; tahap *helical* untuk kecepatan tinggi; mode kerusakan *micropitting*, *white etching cracks* (WEC), dan kegagalan bantalan; sistem pendingin oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi poros lambat $Q_{\text{LSS}}$ (N$\cdot$m), torsi poros cepat $Q_{\text{HSS}}$ (N$\cdot$m), kecepatan sudut $\Omega$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q_{\text{LSS}} = \frac{P}{\Omega_{\text{rotor}}}$ dan $Q_{\text{HSS}} = \frac{\eta_g\,Q_{\text{LSS}}}{i}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $P = 2{,}5$ MW dan $N = 14{,}6$ rpm ($\Omega = 1{,}5289$ rad/s). $Q_{\text{LSS}} = 1.635{,}2$ kN$\cdot$m; dengan rasio $1{:}130$ ideal didapat $Q_{\text{HSS}} = 12{,}58$ kN$\cdot$m. Latihan: hitung $Q_{\text{LSS}}$ pada SWT-3.6-130 pada daya 3,6 MW dan 12,8 rpm.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan kontak AGMA/ISO 6336 per gigi tidak dijabarkan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung IEC 61400-4 dan Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelumas oli industri standar tanpa spesifikasi filtrasi partikel halus dan ketahanan WEC untuk beban dinamis angin.</p>
  </details>
  <details>
  <summary><h3>C. Bantalan Utama, Hub, dan Kopling Poros</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan elemen penumpu rotor agar beban lentur tak diinginkan tidak merusak *gearbox*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan konfigurasi *three-point* vs *four-point suspension* pada poros utama turbin.</p>
  <h4>Poin bahasan</h4><p>Bantalan *spherical roller* atau *tapered roller*; *main frame* (*bedplate*) besi cor nodular; kopling fleksibel dan *torque limiter* di poros cepat; desain *hub* tempat tiga bilah terpasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban aksial $F_a$ (N), beban radial $F_r$ (N), umur dasar $L_{10}$ (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa beban lentur akibat berat rotor dan gaya dorong aksial agar diteruskan melalui *bedplate* langsung ke menara, bukan ke poros dalam *gearbox*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konfigurasi *three-point*, satu bantalan depan menahan beban radial/aksial utama sementara dua *torque arm* elastomer menumpu *gearbox* untuk meredam getaran. Latihan: jelaskan konsekuensi misalignment poros antara *gearbox* dan generator.</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi besi cor *bedplate* berada pada cabang Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem mekanis berputar ke kerangka *nacelle* Bab 12D; merujuk Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fleksibilitas *bedplate* saat memasang kopling sehingga memicu getaran 1P/2P dan keausan dini.</p>
  </details>
  <details>
  <summary><h3>D. Sistem *Pitch* dan Sistem *Yaw*</h3></summary>
  <p><strong>Catatan:</strong> Membahas mekanisme pengatur sudut bilah (*pitch*) dan pengarah azimuth *nacelle* (*yaw*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan aktuator *pitch* elektrik vs hidrolik serta mekanisme *slewing bearing* dan rem *yaw*.</p>
  <h4>Poin bahasan</h4><p>Aktuator *pitch* independen tiap bilah untuk redundansi pengereman aerodinamis; catu daya cadangan (baterai/kapasitor) saat jaringan padam; *yaw drive* bermotor dengan *friction brake* untuk meredam goyangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju *pitch* maksimum tipikal $5^\circ\text{–}10^\circ$/s; laju *yaw* lambat sekitar $0{,}3^\circ\text{–}0{,}6^\circ$/s untuk menghindari momen giroskopik ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Momen giroskopik saat *yaw*: $M_{\text{gyro}} \approx I_r\,\Omega\,\omega_{\text{yaw}}$ (N$\cdot$m), dengan $I_r$ adalah momen inersia rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk rotor turbin kelas 2,5 MW dengan inersia $I_r = 2{,}5 \times 10^7$ kg$\cdot$m$^2$, putaran $\Omega = 14{,}6$ rpm ($1{,}529$ rad/s), dan laju *yaw* $\omega_{\text{yaw}} = 0{,}4^\circ$/s ($0{,}00698$ rad/s), momen giroskopik transiennya adalah $M_{\text{gyro}} \approx (2{,}5 \times 10^7)(1{,}529)(0{,}00698) = 266{,}8$ kN$\cdot$m ($0{,}267$ MN$\cdot$m). Latihan: hitung $M_{\text{gyro}}$ jika laju *yaw* dinaikkan menjadi $0{,}6^\circ$/s pada putaran rotor yang sama.</p>
  <h4>Batas Cakupan</h4><p>Rincian PLC dan algoritma *supervisory* *yaw* dirujuk ke Bab 13 dan rumpun PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Mendukung strategi keselamatan dan kendali daya Bab 13; merujuk Burton et al. (2021) Bab 7 &amp; 8.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ambang koreksi *yaw* terlalu sempit sehingga motor *yaw* bekerja terus-menerus dan mempercepat keausan *slewing ring*.</p>
  </details>
  <details>
  <summary><h3>E. Rem Mekanis, Tata Letak *Nacelle*, dan Pemantauan Kondisi (CMS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sistem pengereman ganda, sirkulasi pendingin *nacelle*, dan sensor getaran prediktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang peran rem aerodinamis (*pitch*) sebagai rem utama dan rem cakram mekanis sebagai rem parkir.</p>
  <h4>Poin bahasan</h4><p>Mengapa rem mekanis *HSS* hanya digunakan pada kecepatan rendah/parkir (menghindari panas berlebih dan lonjakan torsi); ventilasi/pendinginan udara tertutup *nacelle*; akselerometer CMS pada bantalan utama, *gearbox*, dan generator.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik rotor $E_k = \frac{1}{2}I_r\Omega^2$ (J), suhu oli maksimum izin ($\approx 70\text{–}80\ ^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penghentian darurat: (1) *feathering* ketiga bilah ($\dot{\theta}_p$ maksimum) untuk membuang torsi aerodinamis; (2) setelah putaran turun di bawah ambang aman, aktifkan rem cakram mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika rotor berdiameter 114 m dihentikan mendadak hanya oleh rem cakram di poros cepat, energi panas yang timbul mampu merusak cakram dan memicu kebakaran *nacelle*. Latihan: sebutkan 3 lokasi penempatan sensor getaran CMS wajib pada *drivetrain* *geared*.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain kelistrikan sistem pemadam kebakaran otomatis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi sistem keselamatan operasi Bab 13 dan 19; merujuk IEC 61400-1:2019 dan Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan rem cakram mekanis sebagai satu-satunya metode pengereman dari kondisi kecepatan penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sistem Kendali Daya, Kurva Daya, dan Strategi Pitch–Torsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pembagian empat daerah operasi turbin angin, regulasi *stall* vs *pitch*, dan strategi kendali torsi-kecepatan modern.</p>
  <details>
  <summary><h3>A. Empat Daerah Operasi dan Kurva Daya Ideal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan respons daya listrik turbin terhadap kecepatan angin dari $v_{\text{in}}$ hingga $v_{\text{out}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tujuan kendali pada Region 1 (diam), Region 2 (optimasi $C_p$), Region 3 (pembatasan daya terukur), dan Region 4 (*cut-out*/parkir).</p>
  <h4>Poin bahasan</h4><p>Kecepatan *cut-in* ($2\text{–}4$ m/s), *rated* ($10\text{–}13$ m/s), *cut-out* ($25$ m/s); bentuk kurva S dari daerah kubik hingga dataran datar daya terukur; kurva gaya dorong $C_T$ yang memuncak di sekitar $v_{\text{rated}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan $v_{\text{in}}, v_{\text{rated}}, v_{\text{out}}$ (m/s), daya nominal $P_{\text{rated}}$ (MW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Region 1 ($v < v_{\text{in}}$): $P=0$; Region 2 ($v_{\text{in}} \le v < v_{\text{rated}}$): kendali torsi agar $\lambda = \lambda_{\text{opt}}$; Region 3 ($v_{\text{rated}} \le v \le v_{\text{out}}$): kendali *pitch* agar $P = P_{\text{rated}}$; Region 4 ($v > v_{\text{out}}$): *feathering* dan *shutdown*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gamesa G114-2,5 MW memiliki $v_{\text{in}} = 2{,}0$ m/s, $v_{\text{rated}} = 10{,}0$ m/s, dan $v_{\text{out}} = 25{,}0$ m/s; sedangkan SWT-3.6-130 memiliki $v_{\text{in}} = 4{,}0$ m/s, $v_{\text{rated}} = 12{,}2$ m/s, dan $v_{\text{out}} = 25{,}0$ m/s. Latihan: gambarkan kurva daya dan gaya dorong kualitatif untuk kedua turbin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Algoritma kendali daya aktif/reaktif sisi jaringan (*grid code*) masuk Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 13B–13E dan Bab 15; merujuk Burton et al. (2021) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira daya turbin meningkat terus secara kubik hingga kecepatan $v_{\text{out}} = 25$ m/s.</p>
  </details>
  <details>
  <summary><h3>B. Regulasi Daya: *Passive Stall*, *Active Stall*, dan *Pitch Control*</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga mekanisme pembatasan daya saat angin melampaui $v_{\text{rated}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa seluruh turbin skala MW modern beralih ke *variable-speed pitch-to-feather*.</p>
  <h4>Poin bahasan</h4><p>*Passive stall* (bilah tetap, murah namun beban tinggi dan kurang presisi); *active stall* (bilah diputar ke arah sudut serang lebih besar untuk memicu *stall*); *pitch-to-feather* (bilah diputar menurunkan sudut serang, gaya dorong turun tajam di Region 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Arah putar *feathering* ($+\theta_p$, mengurangi $\alpha$) vs arah *stall* ($-\theta_p$, menambah $\alpha$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada *pitch-to-feather*, daya dibatasi konstan sambil menurunkan gaya dorong aksial $T$ seiring kenaikan $v$, sehingga melindungi menara dan fondasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan angin 20 m/s, turbin *pitch-to-feather* memiliki gaya dorong aksial jauh lebih rendah dibanding turbin *passive stall* berdaya nominal sama. Latihan: sebutkan 3 keunggulan *pitch-to-feather* dibandingkan *passive stall*.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi perangkat keras servo PLC secara detail.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri *airfoil* Bab 6 dengan sistem kendali Bab 13C; merujuk Hansen (2015) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah gerak *feathering* dengan *stall* saat mendeskripsikan pemutusan daya darurat.</p>
  </details>
  <details>
  <summary><h3>C. Kendali Torsi Generator di Region 2 (Pelacakan MPPT $K\Omega^2$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum kendali torsi optimal untuk mempertahankan $C_{p,\max}$ tanpa memerlukan anemometer akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta penguatan torsi $K_{\text{opt}}$ agar rotor otomatis mengikuti $\lambda_{\text{opt}}$ pada perubahan angin.</p>
  <h4>Poin bahasan</h4><p>Kesetimbangan dinamika poros $J\dot{\Omega} = Q_{\text{aero}} - Q_{\text{gen}}$; hukum torsi kuadrat $Q_{\text{gen}} = K_{\text{opt}}\Omega^2$; transisi halus (*ramp*) antara Region 2 dan Region 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta torsi $K_{\text{opt}}$ (N$\cdot$m$\cdot$s$^2$/rad$^2$), efisiensi *drivetrain* $\eta_m$, $C_{p,\max}$, $\lambda_{\text{opt}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$K_{\text{opt}} = \frac{1}{2}\rho\pi R^5 \frac{C_{p,\max}}{\lambda_{\text{opt}}^3}$ (dirujuk ke poros rotor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 57$ m, $\rho = 1{,}225$ kg/m$^3$, $C_{p,\max} = 0{,}48$, dan $\lambda_{\text{opt}} = 8{,}0$, diperoleh $K_{\text{opt}} = 0{,}5(1{,}225)\pi(57^5)(0{,}48/512) = 1{,}085\times 10^6$ N$\cdot$m$\cdot$s$^2$/rad$^2$. Latihan: hitung torsi generator target pada $\Omega = 1{,}0$ rad/s.</p>
  <h4>Batas Cakupan</h4><p>Kontroler *lookup table* konverter daya berada di luar cakupan (Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Langsung memakai peta $C_p(\lambda, \theta_p)$ Bab 8E; merujuk Burton et al. (2021) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengatur torsi generator hanya dari kecepatan angin *nacelle* yang terdistorsi oleh bayangan rotor.</p>
  </details>
  <details>
  <summary><h3>D. Kendali *Pitch* PI dengan *Gain Scheduling* di Region 3</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi nonlinieritas sensitivitas torsi terhadap sudut *pitch* pada kecepatan angin tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pengendali PI *pitch* memerlukan penjadwalan penguatan (*gain scheduling*) sepanjang Region 3.</p>
  <h4>Poin bahasan</h4><p>Perubahan tajam turunan $\partial P / \partial \theta_p$ dari dekat nol pada $v_{\text{rated}}$ menjadi sangat negatif pada $20\text{–}25$ m/s; fungsi faktor koreksi penguatan $G_k(\theta_p)$; batas laju *pitch*.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas daya $\frac{\partial P}{\partial \theta_p}$ (W/derajat), faktor skala penguatan $G_k(\theta_p) = \frac{1}{1 + \theta_p / \theta_K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penguatan efektif: $K_p(\theta_p) = K_{p,0}\,G_k(\theta_p)$ dan $K_i(\theta_p) = K_{i,0}\,G_k(\theta_p)$ untuk menjaga redaman putaran rotor seragam di seluruh Region 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\theta_K = 6^\circ$, pada sudut *pitch* $\theta_p = 18^\circ$, penguatan PI diturunkan menjadi $1/(1 + 18/6) = 0{,}25$ kali nilai awalnya agar tidak memicu osilasi. Latihan: jelaskan apa yang terjadi bila penguatan konstan dipakai di angin 24 m/s.</p>
  <h4>Batas Cakupan</h4><p>Analisis ruang keadaan *Individual Pitch Control* (IPC) lanjut hanya disinggung sebagai pengembangan modern.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan dinamika *inflow* Bab 9D; merujuk Hansen (2015) Bab 7 dan Burton et al. (2021) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyetel PID/PI tanpa *anti-windup* saat aktuator *pitch* membentur batas laju gerak atau posisi minimum $0^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Strategi *Cut-Out*, Histeresis *Restart*, dan *Storm Control*</h3></summary>
  <p><strong>Catatan:</strong> Melindungi turbin saat terjadi badai atau hembusan angin melampaui batas operasi aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang logika histeresis antara kecepatan *cut-out* dan *re-cut-in* untuk mencegah siklus hidup-mati berulang.</p>
  <h4>Poin bahasan</h4><p>Pemicu *cut-out* berbasis rata-rata 10 menit (misal 25 m/s) dan hembusan singkat (misal 30 m/s); *hysteresis band* (~3–5 m/s sebelum *restart*); konsep *storm control* (penurunan daya bertahap pada 25–30 m/s alih-alih mati mendadak).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang mati $v_{\text{cut-out}}$ (m/s), ambang nyala kembali $v_{\text{re-cut-in}}$ (m/s), durasi tunda *timer* (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: jika $\bar{v}_{10\text{min}} > 25$ m/s, lakukan *controlled shutdown*; nyalakan ulang hanya setelah $\bar{v}_{10\text{min}} < 20\text{–}22$ m/s selama minimal 10 menit berturut-turut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: histeresis mencegah turbin bolak-balik mati-hidup ketika kecepatan angin berfluktuasi di antara 24,5 dan 25,5 m/s, yang dapat memicu lonjakan kelelahan mekanis dan instabilitas tegangan jaringan. Latihan: jelaskan keunggulan *storm control* terhadap stabilitas jaringan dibanding pemutusan mendadak.</p>
  <h4>Batas Cakupan</h4><p>Konfigurasi proteksi relai listrik *LVRT/FRT* merupakan cakupan Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem kendali dengan keselamatan struktur Bab 14; merujuk IEC 61400-1:2019 dan Burton et al. (2021) Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kecepatan *re-cut-in* sama persis dengan $v_{\text{cut-out}}$ tanpa jendela histeresis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Menara, Fondasi, dan Standar Desain IEC 61400-1:2019</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur penopang menara dan fondasi serta persyaratan beban desain internasional IEC 61400-1:2019 edisi ke-4.</p>
  <details>
  <summary><h3>A. Jenis Menara Turbin Angin: Baja Tabung, Kisi, dan Hibrida Beton-Baja</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan opsi struktur menara dari sisi kekakuan, tinggi hub, logistik, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tipe menara yang sesuai untuk berbagai ketinggian hub dan kondisi akses medan.</p>
  <h4>Poin bahasan</h4><p>Menara baja tabung kerucut (*conical tubular steel*) yang mendominasi 80–120 m; menara kisi (*lattice*) ringan tetapi pemeliharaan baut banyak; menara hibrida beton-baja untuk ketinggian $>120$ m; perlindungan korosi multi-lapis.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter dasar menara $D_{\text{base}}$ (m), ketebalan pelat $t$ (mm), momen lentur dasar menara $M_{\text{base}} \approx T \cdot H_{\text{hub}}$ (N$\cdot$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa (1) frekuensi alami lentur *soft-stiff* antara 1P dan 3P; (2) tegangan lentur dan *buckling* pelat silinder; (3) batas diameter transportasi darat ($\le 4{,}3\text{–}4{,}5$ m).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada menara baja tabung setinggi $H_{\text{hub}} = 80$ m dengan gaya dorong aksial rotor $T = 500$ kN, momen lentur statis pada dasar menara adalah $M_{\text{base}} = T \cdot H_{\text{hub}} = 500 \times 80 = 40.000$ kN$\cdot$m $= 40{,}0$ MN$\cdot$m (belum termasuk kontribusi beban angin langsung pada tubuh menara dan faktor dinamis). Latihan: hitung kenaikan $M_{\text{base}}$ bila tinggi menara ditingkatkan menjadi $H_{\text{hub}} = 100$ m dengan gaya dorong $T = 550$ kN.</p>
  <h4>Batas Cakupan</h4><p>Analisis detail sambungan baut prategang mengacu ke IEC 61400-6:2020 dan Bidang 10 TEKNIK SIPIL.</p>
  <h4>Keterkaitan</h4><p>Meneruskan beban dari *nacelle* Bab 12 ke fondasi Bab 14B; merujuk IEC 61400-6:2020 dan Burton et al. (2021) Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gaya seret angin pada tubuh menara sendiri ketika menaksir momen lentur di angin ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Fondasi Darat dan Beban Guling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip dasar penahan momen guling masif dari menara turbin angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tipe fondasi darat utama (gravitasi dangkal vs tiang pancang) dan syarat stabilitas guling. Sumber: IEC 61400-1 (2019); Burton dkk. (2021).</p>
  <h4>Poin bahasan</h4><p>Fondasi *spread footing* beton bertulang masif (*gravity base*); fondasi *pile* untuk tanah lunak; *rock anchor* pada batuan keras; cincin angkur baja (*anchor cage*) untuk sambungan *flange* bawah menara.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen guling desain $M_{\text{ov}}$ (kN$\cdot$m), momen penahan berat sendiri $M_{\text{res}}$ (kN$\cdot$m), faktor keamanan guling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat dasar: kekakuan rotasional fondasi tanah harus cukup tinggi agar tidak menggeser frekuensi alami sistem menara-fondasi turun ke dekat 1P.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fondasi gravitasi untuk turbin 2,5–3,6 MW tipikal menggunakan beton ratusan meter kubik berdiameter 15–20 m untuk menahan momen guling ekstrem di atas 50.000 kN$\cdot$m. Latihan: sebutkan 2 dampak bila tanah bawah fondasi lebih lunak dari asumsi desain.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan daya dukung tanah geoteknik dan penulangan beton lengkap merupakan cakupan Bidang 10 TEKNIK SIPIL.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sistem penopang sebelum standar beban IEC 61400-1:2019; merujuk IEC 61400-6:2020.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu desain fondasi standar pada seluruh tapak turbin tanpa survei tanah (*soil investigation*) per titik.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Turbin Angin pada IEC 61400-1:2019 (Edisi 4.0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter angin desain resmi termasuk pembaruan kelas siklon tropis (Kelas T).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan Tabel 1 IEC 61400-1:2019 untuk memverifikasi kesesuaian kelas turbin terhadap kondisi situs.</p>
  <h4>Poin bahasan</h4><p>Pembaruan edisi ke-4 (Februari 2019, termasuk *Corrigendum 1* 2019-09 dan *ISH1* 2025-02): Kelas I ($V_{\text{ref}}=50$ m/s), II ($42{,}5$ m/s), III ($37{,}5$ m/s), dan Kelas T ($57$ m/s untuk siklon tropis); kategori turbulensi A+, A, B, C; rentang temperatur normal $-10\ ^\circ\text{C}$ s.d. $+40\ ^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{ref}}$ (m/s), $V_{\text{ave}} = 0{,}2\,V_{\text{ref}}$, $I_{\text{ref}} \in \{0{,}18;\,0{,}16;\,0{,}14;\,0{,}12\}$ untuk A+, A, B, C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan rata-rata referensi Weibull kelas standar: $V_{\text{ave}} = 0{,}2\,V_{\text{ref}}$, sehingga Kelas I = 10,0 m/s, Kelas II = 8,5 m/s, dan Kelas III = 7,5 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: berdasarkan IEC 61400-1:2019 *ISH1* (2025-02), persyaratan operasi hingga $+40\ ^\circ\text{C}$ mewajibkan turbin tetap mampu beroperasi menghasilkan daya, meskipun tidak wajib mencapai daya nominal penuh pada $+40\ ^\circ\text{C}$ akibat *derating* termal. Latihan: cek kelas angin mana yang tepat untuk lokasi tropis dengan $V_{\text{ave}} = 8{,}0$ m/s dan ancaman topan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketentuan tambahan lepas pantai pada IEC 61400-3-1.</p>
  <h4>Keterkaitan</h4><p>Rujukan normatif utama seluruh buku ini; merujuk IEC 61400-1:2019 (ISBN `978-2-8322-6571-0`).</p>
  <h4>Kesalahan umum</h4><p>Masih merujuk edisi lama IEC 61400-1:2005 tanpa memperhitungkan kelas A+ dan Kelas T.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Beban Desain (*Design Load Cases*, DLC) dan Faktor Keamanan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Memetakan skenario operasi, gangguan, parkir, dan pemeliharaan yang wajib disimulasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan kelompok DLC 1.x hingga 8.x serta memahami penerapan faktor keamanan parsial $\gamma_f$ dan $\gamma_m$. Sumber: IEC 61400-1 (2019).</p>
  <h4>Poin bahasan</h4><p>DLC 1.x (produksi daya normal); DLC 2.x (produksi daya + gangguan kontrol/jaringan); DLC 3.x–4.x (*start-up/shutdown*); DLC 5.x (berhenti darurat); DLC 6.x (parkir badai 50 tahun); DLC 7.x (parkir + gangguan); DLC 8.x (transportasi/perawatan).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan parsial beban $\gamma_f$, faktor keamanan material $\gamma_m$, beban desain $F_d = \gamma_f F_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria ultimit (*ULS*): $F_d \le R_k / \gamma_m$. Pada IEC 61400-1:2019, nilai tipikal $\gamma_f$ untuk beban normal/ekstrem berkisar $1{,}1\text{–}1{,}35$ tergantung jenis DLC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: DLC 2.1 dan 2.2 (kegagalan sistem *pitch* atau lepasnya jaringan saat produksi daya penuh) sering menghasilkan beban puncak kritis pada poros utama dan menara. Latihan: jelaskan mengapa DLC 6.1 (parkir badai 50 tahun) dan DLC 6.2 (parkir badai + kehilangan daya *yaw*) wajib diuji terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menjalankan simulasi aeroelastik penuh untuk setiap DLC.</p>
  <h4>Keterkaitan</h4><p>Dasar sertifikasi keamanan mekanikal dan struktural Bab 11–12; merujuk IEC 61400-1:2019.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji kekuatan turbin pada kecepatan nominal tanpa memverifikasi skenario lepas jaringan atau badai 50 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Sertifikasi Tipe, Kesesuaian Situs, dan Ekstensi Umur Operasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus verifikasi independen dari pabrik hingga akhir umur rencana 20 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sertifikasi tipe (*type certificate*) dan penilaian kesesuaian situs (*site suitability assessment*). Sumber: IEC 61400-1 (2019); Burton dkk. (2021).</p>
  <h4>Poin bahasan</h4><p>Peran lembaga sertifikasi independen (DNV, TÜV); *site-specific load assessment* menggunakan data menara met mast dan *wake* tetangga; pengelolaan umur pakai dan opsi ekstensi umur (*life extension*, IEC TS 61400-28).</p>
  <h4>Definisi &amp; notasi</h4><p>Umur desain standar 20 tahun, faktor cadangan kelelahan tersisa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pastikan turbin memiliki sertifikat tipe sesuai IEC 61400-1; (2) jalankan evaluasi beban situs termasuk *wake* turbin sekitar; (3) pantau histori CMS dan inspeksi untuk menilai peluang ekstensi umur di tahun ke-18 s.d. ke-20.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah turbin bersertifikat Kelas IIa tetap dapat ditolak secara teknis untuk situs berkelas angin II jika kepadatan *wake* terlalu rapat menaikkan turbulensi efektif melampaui kurva NTM kelas A. Latihan: sebutkan 3 data situs wajib yang harus diserahkan untuk verifikasi kesesuaian situs.</p>
  <h4>Batas Cakupan</h4><p>Aspek kontrak asuransi dan pendanaan bank diuraikan sangat ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain IEC ke kinerja lapangan Bab 15 dan 18; merujuk IEC 61400-1:2019 dan IEC 61400-15-1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sertifikat tipe pabrikan otomatis menjamin keamanan struktur di setiap situs tanpa verifikasi kondisi lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pengukuran Kinerja Daya Menurut IEC 61400-12-1:2022</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur standar internasional untuk menguji kurva daya aktual turbin listrik di lapangan secara adil dan terkalibrasi.</p>
  <details>
  <summary><h3>A. Lingkup dan Persyaratan Lokasi Uji (IEC 61400-12-1:2022)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat jarak menara met mast dan sektor pengukuran bersih tanpa halangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak penempatan met mast terhadap turbin uji ($2D\text{–}4D$) dan identifikasi sektor terhalang.</p>
  <h4>Poin bahasan</h4><p>Pembaruan Edition 3.0 (September 2022, termasuk *Corrigendum 1* 2025-05); persyaratan jarak $2D\text{–}4D$ (rekomendasi $2{,}5D$); evaluasi penghalang pohon, bangunan, dan turbin lain; *site calibration* pada medan kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter rotor $D$ (m), jarak met mast $L_m \in [2D, 4D]$, sektor pengukuran valid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi semua penghalang dan turbin tetangga; (2) hitung sektor terhalang sesuai lampiran IEC; (3) lakukan kalibrasi situs (*site calibration*) bila kemiringan medan melampaui batas datar IEC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk turbin $D = 114$ m, met mast kalibrasi daya harus berdiri di antara $228$ m hingga $456$ m (rekomendasi $285$ m) pada arah angin hulu yang bebas halangan. Latihan: hitung rentang jarak met mast untuk turbin berdiameter 130 m.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengukuran performa daya turbin angin kecil (`IEC 61400-12-2` berbasis anemo *nacelle* dibahas singkat sebagai catatan).</p>
  <h4>Keterkaitan</h4><p>Melengkapi instrumen met mast Bab 3D; merujuk IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Menguji kurva daya memakai anemometer di atas *nacelle* tanpa koreksi *nacelle transfer function* (NTF).</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan Angin Ekuivalen Rotor (*Rotor Equivalent Wind Speed*, REWS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyempurnaan pengukuran pada rotor berdiameter besar yang mengalami geseran angin tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *Rotor Equivalent Wind Speed* ($v_{\text{eq}}$) dari beberapa ketinggian ukur sepanjang bidang rotor. Sumber: IEC 61400-12-1 (2022).</p>
  <h4>Poin bahasan</h4><p>Mengapa kecepatan tunggal di tinggi hub kurang akurat untuk rotor $D > 100$ m; pembobotan luas segmen horizontal cakram rotor; penggunaan LiDAR atau met mast tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas segmen horizontal ke-$i$ adalah $A_i$ (m$^2$), luas total $A = \sum A_i$, kecepatan pada segmen $v_i$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_{\text{eq}} = \left(\sum_{i=1}^{n_h} v_i^3\,\frac{A_i}{A}\right)^{1/3}$ sesuai IEC 61400-12-1:2022 (dan koreksi *veer* bila data arah tersedia).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika cakram dibagi 3 segmen sama luas ($1/3$) dengan kecepatan $v = 7;\,8;\,9$ m/s, maka $v_{\text{eq}} = [(343 + 512 + 729)/3]^{1/3} = 8{,}08$ m/s (lebih besar dari rata-rata aritmetik 8,00 m/s). Latihan: hitung $v_{\text{eq}}$ jika ketiga kecepatan adalah $6;\,8;\,10$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan *veer* arah angin lintas rotor memerlukan sensor arah presisi atau LiDAR pemindai.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan akurasi kurva daya pada rotor besar Bab 15C; merujuk IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetik sederhana kecepatan dari atas ke bawah rotor alih-alih rata-rata kubik terbobot luas.</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi Rapat Udara dan Metode *Bins* Kurva Daya</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kurva daya terstandar pada rapat udara referensi ISA $\rho_0 = 1{,}225$ kg/m$^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menormalisasi data 10 menit dan mengelompokkannya dalam bin lebar 0,5 m/s sesuai IEC 61400-12-1:2022. Sumber: IEC 61400-12-1 (2022).</p>
  <h4>Poin bahasan</h4><p>Pemisahan normalisasi untuk turbin *stall* (normalisasi daya) vs turbin *pitch* (normalisasi kecepatan angin); lebar bin 0,5 m/s; batas minimal 30 menit (3 sampel 10 menit) per bin dan minimal 180 jam data valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya terukur 10 menit $P_{10}$ (kW), rapat udara aktual $\rho_{10}$ (kg/m$^3$), kecepatan ternormalisasi $v_n$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk turbin *pitch* modern: $v_n = v_{10}\left(\frac{\rho_{10}}{1{,}225}\right)^{1/3}$. Rata-rata tiap bin: $V_i = \frac{1}{N_i}\sum v_{n,ij}$ dan $P_i = \frac{1}{N_i}\sum P_{ij}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $v_{10} = 9{,}0$ m/s di iklim tropis ($\rho = 1{,}164$ kg/m$^3$), kecepatan ternormalisasinya adalah $v_n = 9{,}0(1{,}164/1{,}225)^{1/3} = 8{,}85$ m/s sebelum dimasukkan ke bin 9,0 m/s. Latihan: hitung $v_n$ jika lokasi berada di dataran tinggi dengan $\rho = 1{,}05$ kg/m$^3$ dan $v_{10} = 10{,}0$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrosesan data *high-frequency* di bawah 10 menit.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan AEP terukur Bab 15D dan Bab 17; merujuk IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi daya turbin *pitch* secara linear terhadap $\rho$ pada daerah datar daya terukur (*rated plateau*).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan *Annual Energy Production* (AEP) Terukur</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kurva daya terukur dengan beberapa distribusi Rayleigh standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung AEP terukur untuk kecepatan rata-rata tahunan $V_{\text{ave}} = 4;\,5;\,\dots;\,11$ m/s sesuai format IEC. Sumber: IEC 61400-12-1 (2022).</p>
  <h4>Poin bahasan</h4><p>Penggunaan fungsi Rayleigh kumulatif antara batas bin $V_{i-1}$ dan $V_i$; pelaporan AEP terukur vs AEP ekstrapolasi (bila bin kecepatan tinggi belum terisi lengkap).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah jam dalam setahun $N_h = 8.760$ jam, CDF Rayleigh $F_R(V)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$AEP = N_h \sum_{i=1}^{N} \left[F_R(V_i) - F_R(V_{i-1})\right]\left(\frac{P_{i-1} + P_i}{2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: laporan uji daya pabrikan selalu memuat tabel AEP Rayleigh untuk berbagai $V_{\text{ave}}$ agar pembeli dapat membandingkan kinerja dua turbin secara adil tanpa tergantung satu lokasi tertentu. Latihan: jelaskan perbedaan antara AEP terukur (*measured*) dan AEP terekstrapolasi (*extrapolated*).</p>
  <h4>Batas Cakupan</h4><p>AEP proyek komersial sebenarnya tetap memakai distribusi Weibull lokal serta faktor kehilangan (*wake*, *availability*, elektrik).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengujian standar dengan evaluasi finansial Bab 17; merujuk IEC 61400-12-1:2022.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka AEP tabel Rayleigh pabrikan sama dengan produksi energi bersih (*net AEP*) yang dijual ke PLN.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Ketidakpastian Pengukuran (ISO/IEC Guide 98-3 / GUM)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi ketidakpastian Kategori A (statistik) dan Kategori B (instrumen &amp; medan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran ketidakpastian kurva daya dan memahami implikasinya terhadap garansi kinerja kontrak. Sumber: IEC 61400-12-1 (2022).</p>
  <h4>Poin bahasan</h4><p>Kategori A ($s_i / \sqrt{N_i}$); Kategori B (anemometer, kalibrasi, *mounting*, medan, rapat udara, daya listrik); gabungan *root-sum-square* ($u_c$) dan ketidakpastian gabungan AEP.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian standar Kategori A $s_i$, Kategori B $u_{B,i}$, koefisien sensitivitas $c_i$, ketidakpastian gabungan $u_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_c^2 = \sum c_i^2 u_{A,i}^2 + \sum c_j^2 u_{B,j}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketidakpastian kecepatan angin sebesar 1%–2% akibat efek medan dan kalibrasi sensor biasanya menyumbang 2%–5% ketidakpastian terhadap AEP di daerah kecepatan kubik. Latihan: identifikasi tiga sumber terbesar ketidakpastian Kategori B pada pengujian lapangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan seluruh matriks kovariansi lampiran E IEC 61400-12-1:2022.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum analisis *wake* ladang angin Bab 16; merujuk IEC 61400-12-1:2022 dan GUM.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan selisih kurva daya 1,5% sebagai kegagalan garansi tanpa membandingkannya dengan lebar pita ketidakpastian pengukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Efek Wake dan Tata Letak Ladang Angin (Micrositing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perlambatan angin dan kenaikan turbulensi di belakang turbin serta strategi penataan barisan turbin untuk meminimalkan rugi produksi.</p>
  <details>
  <summary><h3>A. Fisika *Near Wake* vs *Far Wake* dan Peningkatan Turbulensi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan wilayah pusaran terstruktur dekat rotor dengan wilayah pencampuran turbulen jauh di hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pemulihan kecepatan angin di belakang turbin dan kenaikan intensitas turbulensi efektif.</p>
  <h4>Poin bahasan</h4><p>*Near wake* ($1\text{–}3D$, profil dua puncak, pusaran ujung/akar); *far wake* ($>4D$, profil mirip Gaussian, pemulihan oleh pencampuran atmosfer); bahaya turbulensi *wake* bagi umur *fatigue* turbin di belakangnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak hilir ternormalisasi $x/D$, defisit kecepatan $\Delta v / v_0$, intensitas turbulensi efektif $TI_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa jarak aman hilir serta kenaikan $TI_{\text{eff}}$ agar tidak melampaui batas kelas turbulensi IEC turbin hilir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kecepatan angin bawah nominal di mana $C_T$ tinggi ($\approx 0{,}8$), defisit kecepatan *wake* masih terasa signifikan bahkan pada jarak $7D$–$10D$ di hilir pada atmosfer stabil. Latihan: jelaskan mengapa *wake* pulih lebih cepat di lokasi dengan turbulensi ambien tinggi.</p>
  <h4>Batas Cakupan</h4><p>Simulasi *Large Eddy Simulation* (LES) *wake* tidak dikerjakan dalam cetak biru ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi model Jensen dan tata letak Bab 16B–16E; merujuk Burton et al. (2021) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan turbin dalam barisan rapat $3D$ searah angin dominan sehingga turbin belakang hanya menerima angin sisa.</p>
  </details>
  <details>
  <summary><h3>B. Model *Wake* Jensen (Park) dan Ekspansi Linier</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan model analitik klasik yang paling banyak dipakai untuk estimasi cepat rugi *wake*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung defisit kecepatan angin pada jarak $x$ di belakang turbin menggunakan model Jensen-Katić.</p>
  <h4>Poin bahasan</h4><p>Konservasi momentum linier *top-hat*; koefisien peluruhan *wake* $k_w$ (tipikal $0{,}075$ darat, $0{,}04\text{–}0{,}05$ lepas pantai); penggabungan *multi-wake* secara *root-sum-square*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari *wake* $r_w(x) = R + k_w x$, koefisien gaya dorong $C_T$, rasio kecepatan hilir $v(x)/v_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{v(x)}{v_0} = 1 - \frac{1 - \sqrt{1 - C_T}}{(1 + k_w x / R)^2}$. Untuk *multi-wake*: $\left(1 - \frac{v}{v_0}\right)^2 = \sum_i \left(1 - \frac{v_i}{v_0}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R = 57$ m ($D=114$ m), $C_T = 0{,}80$, $k_w = 0{,}075$, dan jarak $x = 5D = 570$ m, diperoleh $1 + k_w x/R = 1{,}75$ sehingga $v(x)/v_0 = 1 - (1 - 0{,}4472)/3{,}0625 = 0{,}8195$ (defisit kecepatan 18,05%). Latihan: hitung defisit yang sama pada jarak $x = 8D$.</p>
  <h4>Batas Cakupan</h4><p>Model *top-hat* Jensen tidak menggambarkan puncak defisit tengah sehalus model Gaussian Bastankhah–Porté-Agel.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk optimasi jarak antar-turbin Bab 16C; merujuk Burton et al. (2021) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien peluruhan laut $k_w = 0{,}04$ untuk perbukitan darat berhutan sehingga rugi *wake* terlalu dibesar-besarkan.</p>
  </details>
  <details>
  <summary><h3>C. Aturan Jarak Antar-Turbin (*Spacing*) dan Rugi *Wake* Ladang Angin</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kaidah praktis jarak antar-baris dan dalam satu baris berdasarkan mawar angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tata letak kisi turbin untuk menekan rugi *wake* tahunan di bawah 5%–10%.</p>
  <h4>Poin bahasan</h4><p>Jarak standar tegak lurus angin dominan ($3D\text{–}5D$); jarak searah angin dominan ($6D\text{–}10D$); kompromi kepadatan kapasitas MW/km$^2$ terhadap biaya lahan dan kabel internal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi *wake* relatif $\eta_{\text{wake}} = E_{\text{dengan wake}} / E_{\text{tanpa wake}}$, kerapatan daya lahan (MW/km$^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tempatkan barisan melintang tegak lurus sektor energi utama; (2) geser posisi (*stagger*) baris kedua setengah jarak; (3) uji iteratif rugi *wake* menggunakan seluruh 12/16 sektor mawar angin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tata letak *staggered* pada jarak $4D \times 7D$ mampu memberi ruang pemulihan efektif hingga mendekati $10D$ saat angin bertiup tepat sejajar sumbu barisan. Latihan: hitung luas lahan minimum kisi $5 \times 4$ turbin untuk $D = 114$ m dengan jarak $4D \times 7D$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan batas kepemilikan lahan atau kendala kemiringan jalan akses aktual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C (mawar angin) dengan estimasi AEP bersih Bab 17; merujuk Manwell et al. (2024) Bab 2 &amp; 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak seragam $4D \times 4D$ pada lahan luas tanpa melihat dominansi arah angin.</p>
  </details>
  <details>
  <summary><h3>D. *Micrositing* pada Medan Kompleks dan Kendala Non-Teknis</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan aliran udara perbukitan, jarak aman jalan/permukiman, dan akses konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa *micrositing* yang menggabungkan faktor aerodinamis, lingkungan, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Percepatan puncak bukit (*ridge speed-up*) namun risiko turbulensi dan *flow separation* di balik tebing; jarak mundur (*setback*) kebisingan dan *shadow flicker*; lebar jalan angkut dan *crane pad*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan medan (derajat), *inflow angle* (batas tipikal IEC $\le \pm 8^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) jalankan model aliran medan; (2) eliminasi titik ber-$TI$ tinggi atau sudut aliran $> 8^\circ$; (3) terapkan *buffer* lingkungan dan *setback*; (4) optimalkan energi tahunan bersih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbukitan sempit memanjang seperti di Sidrap memungkinkan penempatan satu deret turbin sejajar punggung bukit untuk memaksimalkan angin tanpa saling menghalangi. Latihan: sebutkan 4 faktor pembatas *micrositing* selain kecepatan angin.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci desain perkerasan jalan konstruksi atau drainase sipil (Bidang 10).</p>
  <h4>Keterkaitan</h4><p>Relevan langsung dengan tata letak PLTB Sidrap dan Jeneponto Bab 18; merujuk Burton et al. (2021) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan turbin tepat di lereng curam belakang bukit sehingga mengalami *inflow angle* tinggi dan turbulensi pemisahan aliran.</p>
  </details>
  <details>
  <summary><h3>E. Kendali Ladang Angin (*Wind Farm Control* / *Wake Steering*)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep modern mengoptimalkan daya gabungan seluruh ladang, bukan masing-masing turbin secara egois.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip pembelokan *wake* melalui *intentional yaw offset* dan penurunan induksi aksial.</p>
  <h4>Poin bahasan</h4><p>*Yaw-based wake steering* (turbin depan sedikit dimiringkan untuk menggeser jejak *wake* ke samping turbin belakang); kompensasi penurunan daya turbin depan oleh lonjakan besar daya turbin belakang; kendala beban *yaw*.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan daya total ladang angin $\Delta P_{\text{farm}}$ (%), sudut *yaw offset* terarah ($\pm 15^\circ\text{–}25^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan: $\Delta P_{\text{farm}} = \Delta P_{\text{belakang}} - |\Delta P_{\text{depan}}| > 0$, disertai verifikasi beban kelelahan tidak melampaui margin sertifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada konfigurasi dua turbin berbaris rapat, pembelokan *wake* terukur mampu mengangkat total produksi energi gabungan beberapa persen sekaligus menurunkan beban turbulensi turbin belakang. Latihan: jelaskan risiko bila *wake steering* diterapkan pada arah yang salah.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma optimasi *closed-loop* SCADA tingkat ladang dirujuk ke rumpun PLC/SCADA.</p>
  <h4>Keterkaitan</h4><p>Pengembangan lanjut dari Bab 9B dan Bab 13; merujuk Burton et al. (2021) Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira memaksimalkan daya setiap turbin secara terpisah selalu menghasilkan energi total ladang yang paling tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Energi Tahunan (AEP), Faktor Kapasitas, dan Keekonomian LCOE</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan energi kotor hingga energi bersih (*net AEP*), faktor kapasitas, struktur biaya CAPEX/OPEX, dan biaya pokok pembangkitan (LCOE).</p>
  <details>
  <summary><h3>A. Energi Kotor (*Gross AEP*), Rugi Sistem, dan Faktor Kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung produksi energi bersih tahunan dengan memasukkan seluruh faktor kehilangan teknis nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan *net AEP* dan *capacity factor* (CF) dari perkalian berurutan faktor kehilangan ladang angin.</p>
  <h4>Poin bahasan</h4><p>Pengurangan dari *Gross AEP*: rugi *wake* (5%–10%), *availability* turbin/jaringan (2%–4%), rugi listrik kabel internal (1%–3%), performa/kotoran bilah (1%–3%), dan *curtailment* lingkungan/jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>$AEP_{\text{gross}}$ (MWh/tahun), $AEP_{\text{net}}$ (MWh/tahun), faktor kapasitas $CF = \frac{AEP_{\text{net}}}{P_{\text{inst}} \times 8.760}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$AEP_{\text{net}} = AEP_{\text{gross}} \prod_k (1 - L_k)$. Nilai CF angin darat global umumnya berada di kisaran 25%–45% tergantung kelas angin dan rasio diameter rotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk PLTB 75 MW (skala Sidrap) dengan asumsi ilustratif $CF = 35\%$. $AEP_{\text{net}} = 75 \times 8.760 \times 0{,}35 = 229.950$ MWh/tahun. Latihan: hitung *net AEP* bila *gross AEP* = 270 GWh dan rugi berturut-turut adalah *wake* 7%, *availability* 3%, rugi listrik 2%, dan kekotoran bilah 2%.</p>
  <h4>Batas Cakupan</h4><p>Angka CF aktual tiap proyek bergantung pada data SCADA rahasia operator dan *curtailment* jaringan tahunan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 &amp; 15 ke Bab 17C dan Bab 18; merujuk Manwell et al. (2024) Bab 2 &amp; 10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan seluruh persentase kerugian secara aditif alih-alih mengalikan $(1-L_k)$, atau lupa memasukkan jam tahun kabisat bila membandingkan data tahunan.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Probabilistik P50, P75, dan P90 (*Bankability*)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep nilai energi dengan tingkat keyakinan berbeda yang diminta oleh pemberi pinjaman proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai AEP P90 dari estimasi P50 dan ketidakpastian gabungan proyek $\sigma_{\text{tot}}$.</p>
  <h4>Poin bahasan</h4><p>Arti P50 (peluang terlampaui 50%) dan P90 (peluang terlampaui 90% dalam analisis bankabilitas); sumber ketidakpastian (sumber daya angin jangka panjang, kurva daya, *wake*, *shear*, ketersediaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $z = 1{,}282$ untuk P90, $z = 0{,}674$ untuk P75, ketidakpastian gabungan relatif $\sigma_{\text{tot}}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{90} = P_{50}\left(1 - 1{,}282\,\sigma_{\text{tot}}\right)$ dengan $\sigma_{\text{tot}} = \sqrt{\sum \sigma_i^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $P_{50} = 230$ GWh/tahun dan ketidakpastian gabungan $\sigma_{\text{tot}} = 8\%$, maka $P_{90} = 230(1 - 1{,}282\times 0{,}08) = 206{,}4$ GWh/tahun. Latihan: hitung $P_{90}$ bila ketidakpastian berhasil ditekan menjadi 5% melalui kampanye ukur lebih panjang.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan P90 1-tahun vs 10-tahun memiliki perbedaan perlakuan variasi antar-tahunan (*inter-annual variability*).</p>
  <h4>Keterkaitan</h4><p>Menentukan arus kas dasar pada pemodelan LCOE Bab 17C; merujuk Manwell et al. (2024) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai P50 yang optimis tanpa margin ketidakpastian untuk menutup rasio cakupan utang (*DSCR*).</p>
  </details>
  <details>
  <summary><h3>C. Struktur Biaya CAPEX, OPEX, dan Rumus LCOE</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya pokok pembangkitan listrik sepanjang umur ekonomi proyek menggunakan data global terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *Capital Recovery Factor* (CRF) dan *Levelized Cost of Electricity* (LCOE) PLTB darat.</p>
  <h4>Poin bahasan</h4><p>Komponen CAPEX (turbin ~65%–75%, menara/fondasi/sipil, kelistrikan internal &amp; gardu, logistik, pengembangan); komponen OPEX (pemeliharaan terencana/tak terencana, asuransi, sewa lahan, SCADA); tolok ukur IRENA (2025) untuk tahun 2024.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya investasi awal $I_0$ (USD/kW), biaya O&amp;M tahunan $O_m$ (USD/kW/tahun), suku bunga diskonto $r$, umur proyek $n$ (tahun), $CRF$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$CRF = \frac{r(1+r)^n}{(1+r)^n - 1}$ dan $LCOE = \frac{I_0 \cdot CRF + O_m}{AEP_{\text{net}}/P_{\text{inst}}}$ (USD/kWh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan rata-rata biaya terpasang global *onshore* 2024 dari IRENA (2025) $I_0 = 1{,}041$ USD/kW, asumsi ilustratif $O_m = 30$ USD/kW/tahun, $r = 8\%$, $n = 20$ tahun ($CRF = 0{,}10185$), dan $CF = 34\%$ ($2978{,}4$ kWh/kW/tahun), didapat $LCOE = \mathbf{0{,}0457}$ USD/kWh (dibanding rata-rata global tertimbang IRENA 2024 sebesar USD 0,034/kWh pada biaya modal/CF lokal pasar besar seperti Tiongkok dan Brasil). Latihan: hitung ulang LCOE jika $CF$ turun menjadi 25%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis pajak korporasi, insentif fiskal, atau skema PPA PLN terperinci (dirujuk ke Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbandingan ekonomi pada Bab 18; merujuk IRENA (2025) *Renewable Power Generation Costs in 2024*.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan LCOE proyek baru secara langsung tanpa menyamakan asumsi tingkat diskonto ($r$) dan umur ekonomi ($n$).</p>
  </details>
  <details>
  <summary><h3>D. Analisis Sensitivitas Keekonomian PLTB</h3></summary>
  <p><strong>Catatan:</strong> Mengukur variabel mana yang paling kuat menggeser LCOE proyek pembangkit angin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram tornado sensitivitas LCOE terhadap perubahan kecepatan angin, CAPEX, suku bunga, dan OPEX.</p>
  <h4>Poin bahasan</h4><p>Dominasi sensitivitas kecepatan angin (efek kubik pada $CF$); peran suku bunga pinjaman pada proyek padat modal (*capital-intensive*); biaya logistik dan *crane* untuk situs perbukitan terpencil.</p>
  <h4>Definisi &amp; notasi</h4><p>Elastisitas relatif $\frac{\Delta LCOE / LCOE}{\Delta x / x}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: variasikan setiap parameter sebesar $\pm 10\%$ dan $\pm 20\%$ sambil menahan variabel lain tetap, lalu urutkan dari rentang dampak terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan kecepatan angin rata-rata 10% dapat memangkas *net AEP* lebih dari 15%–20% sehingga menaikkan LCOE jauh lebih tajam daripada kenaikan harga OPEX sebesar 10%. Latihan: hitung perubahan LCOE Bab 17C saat suku bunga naik dari 8% menjadi 11%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membangun simulasi finansial Monte Carlo lengkap.</p>
  <h4>Keterkaitan</h4><p>Memperjelas risiko proyek sebelum studi kasus Indonesia Bab 18; merujuk Manwell et al. (2024) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penekanan biaya O&amp;M kecil mampu menutupi kesalahan pemilihan lokasi angin yang buruk.</p>
  </details>
  <details>
  <summary><h3>E. Peran Lokasi dan Koneksi Jaringan terhadap Kelayakan Komersial</h3></summary>
  <p><strong>Catatan:</strong> Menilai trade-off antara kualitas angin di puncak terpencil vs biaya jalan dan transmisi menuju gardu induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi biaya total sampai titik koneksi (*point of common coupling*, PCC) bukan hanya biaya di kaki menara.</p>
  <h4>Poin bahasan</h4><p>Jarak saluran transmisi; kemampuan daya serap jaringan sistem lokal (seperti Sulawesi Selatan); biaya sewa *crane* kapasitas besar dan perbaikan jalan jembatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya sambungan jaringan (USD/kW), rugi saluran transmisi (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tambahkan CAPEX jalan akses, jembatan, dan jalur transmisi ke $I_0$ sebelum memilih antara situs dekat jaringan vs situs berangin lebih kencang jauh di pedalaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lokasi dengan kecepatan angin 0,3 m/s lebih tinggi namun berjarak 40 km di pegunungan tanpa jalan berat belum tentu mengalahkan lokasi pesisir dekat gardu induk setelah seluruh biaya sipil dimasukkan. Latihan: sebutkan 3 risiko logistik utama pembangunan PLTB di kepulauan Indonesia.</p>
  <h4>Batas Cakupan</h4><p>Regulasi tarif dan izin lingkungan PLN/ESDM terkini dibahas lebih luas pada Buku 35.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke studi kasus nyata di Indonesia Bab 18; merujuk IRENA (2025).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas kapasitas *evacuation* jaringan atau biaya *reinforcement* gardu induk pada tahap studi kelayakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Nyata di Indonesia: PLTB Sidrap dan PLTB Tolo 1 Jeneponto</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan seluruh prinsip aerodinamika, pemilihan kelas turbin, dan perhitungan daya pada dua pembangkit tenaga bayu skala utilitas terbesar di Indonesia.</p>
  <details>
  <summary><h3>A. Profil Teknis dan Analisis Aerodinamis PLTB Sidrap (75 MW)</h3></summary>
  <p><strong>Catatan:</strong> Membedah spesifikasi turbin Gamesa G114-2,5 MW di Kabupaten Sidenreng Rappang, Sulawesi Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus luas sapuan, rapat daya spesifik, dan kecepatan ujung bilah pada data aktual PLTB Sidrap. Sumber: Barito Renewables (PLTB Sidrap 75 MW); spesifikasi Gamesa G114-2.5MW (wind-turbine-models.com, diakses 2026).</p>
  <h4>Poin bahasan</h4><p>Kapasitas total 75 MW (30 unit × 2,5 MW), lokasi bukit Watang Pulu (`-3°59'14,3" LS, 119°42'41,3" BT`); menara baja tabung 80 m; diameter rotor 114 m (panjang bilah ~56–57 m); kelas angin IEC IIa; *cut-in* 2,0 m/s, *rated* 10,0 m/s, *cut-out* 25,0 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya terpasang 75 MW, luas sapuan per unit $A = 10.207$ m$^2$, total luas sapuan 30 unit $A_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$p_s = P_r / A$, $A_{\text{tot}} = 30 \times A$, dan perbandingan terhadap batas Betz pada kecepatan angin nominal 10,0 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: luas sapuan gabungan 30 turbin Sidrap adalah $306.211$ m$^2$ dengan rapat daya spesifik $244{,}9$ W/m$^2$ ($4{,}1$ m$^2$/kW). Pada $v = 10$ m/s dan $\rho = 1{,}225$ kg/m$^3$, daya Betz per unit adalah 3,704 MW, sehingga pada output nominal 2,5 MW koefisien daya elektrik efektifnya adalah $C_{p,\text{el}} = 0{,}400$. Latihan: hitung ulang $C_{p,\text{el}}$ dengan rapat udara tropis $\rho = 1{,}164$ kg/m$^3$.</p>
  <h4>Batas Cakupan</h4><p>Data produksi tahunan SCADA riil dan nilai kontrak PPA merupakan informasi komersial operator.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 4, 5, 10, dan 13 pada instalasi nyata Indonesia; merujuk PT Barito Renewables dan spesifikasi Gamesa G114-2,5 MW.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai diameter rotor salah atau mencampurkan spesifikasi G114-2,0 MW dengan G114-2,5 MW.</p>
  </details>
  <details>
  <summary><h3>B. Profil Teknis dan Analisis Aerodinamis PLTB Tolo 1 Jeneponto (72 MW)</h3></summary>
  <p><strong>Catatan:</strong> Membedah spesifikasi turbin *direct-drive* Siemens SWT-3.6-130 di Kabupaten Jeneponto, Sulawesi Selatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan analisis daya spesifik dan perbandingan arsitektur *direct-drive* vs *geared* terhadap PLTB Sidrap. Sumber: The Wind Power (Tolo 1); spesifikasi Siemens SWT-3.6-130 (wind-turbine-models.com, diakses 2026).</p>
  <h4>Poin bahasan</h4><p>Kapasitas total 72 MW (20 unit × 3,6 MW); diameter rotor 130,0 m (luas sapuan $13.300$ m$^2$); bilah B63 GFRP; kecepatan putar maksimum 12,8 rpm; *direct-drive* generator sinkron magnet permanen; *cut-in* 4,0 m/s, *rated* 12,2 m/s, *cut-out* 25,0 m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya terpasang 72 MW, luas sapuan per unit $A = 13.300$ m$^2$, total luas sapuan 20 unit $A_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan $p_s = P_r / A$, kecepatan ujung $v_{\text{tip}} = \pi D N_{\max} / 60$, dan torsi poros nominal $Q = P_r / \Omega_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: luas sapuan gabungan 20 turbin Tolo 1 adalah $266.000$ m$^2$ dengan rapat daya spesifik $270{,}7$ W/m$^2$ ($3{,}7$ m$^2$/kW). Pada putaran maksimum 12,8 rpm, $v_{\text{tip}} = 87{,}1$ m/s dan torsi poros *direct-drive* mencapai $2.686$ kN$\cdot$m. Latihan: bandingkan jumlah turbin, total luas sapuan, dan kerapatan daya per rotor antara PLTB Sidrap dan PLTB Tolo 1.</p>
  <h4>Batas Cakupan</h4><p>Ketinggian hub spesifik tapak per unit tidak dipublikasikan seragam di sumber terbuka (opsi pabrikan 85/115/135/165 m).</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung untuk Bab 18A dan Bab 12A (*drivetrain*); merujuk The Wind Power (Tolo 1) dan spesifikasi SWT-3.6-130.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh PLTB di Sulawesi Selatan memakai jenis *gearbox* dan kecepatan angin nominal yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Desain Sidrap (G114-2,5) vs Jeneponto (SWT-3.6-130)</h3></summary>
  <p><strong>Catatan:</strong> Menyintesiskan perbedaan strategi pemilihan platform turbin pada dua situs yang berada di satu provinsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keuntungan penggunaan lebih sedikit unit berkapasitas besar (*direct-drive*) dibanding lebih banyak unit menengah (*geared*). Sumber: Manwell dkk. (2024); spesifikasi Gamesa G114-2.5MW & Siemens SWT-3.6-130.</p>
  <h4>Poin bahasan</h4><p>Jumlah unit (30 vs 20); luas sapuan per MW ($4{,}08$ vs $3{,}69$ m$^2$/kW); kecepatan terukur ($10{,}0$ vs $12{,}2$ m/s); arsitektur *gearbox* DFIG vs *direct-drive* PMSG; implikasi terhadap logistik fondasi dan perawatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas sapuan per unit daya ($\text{m}^2/\text{kW}$), jumlah unit, daya per unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan rasio: setiap penambahan ukuran unit dari 2,5 MW menjadi 3,6 MW memangkas jumlah fondasi, menara, dan titik perawatan sebanyak 33% untuk kapasitas pembangkit serupa (75 MW vs 72 MW).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: G114-2,5 MW di Sidrap dioptimalkan untuk angin sedang dengan *cut-in* rendah ($2{,}0$ m/s) dan *rated* lebih rendah ($10{,}0$ m/s), sedangkan SWT-3.6-130 memfokuskan kepadatan energi per titik tapak lebih tinggi. Latihan: susun tabel perbandingan teknis 6 parameter antara kedua platform turbin.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ekonomi detail hanya bersifat konseptual karena nilai kontrak EPC dan PPA bersifat privat.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 10, 12, dan 13 pada kasus Indonesia; merujuk spesifikasi teknis masing-masing platform.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan salah satu turbin pasti 'lebih unggul' tanpa memperhitungkan profil angin spesifik masing-masing lokasi.</p>
  </details>
  <details>
  <summary><h3>D. Konteks Topografi dan Rezim Angin Sulawesi Selatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa wilayah Sidrap dan Jeneponto menjadi pusat pengembangan PLTB pertama Indonesia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan konsep angin monsun dan *speed-up* topografi Bab 1 dengan geografi Sulawesi Selatan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh angin monsun timur (kering, kencang) vs monsun barat; koridor selat/bukit yang mempercepat angin; perbedaan musiman produksi listrik dan peran integrasinya dalam sistem kelistrikan Sulawesi bagian selatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabilitas musiman, rezim arah angin ganda (bi-modal monsun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: analisis data arah dan kecepatan per bulan untuk melihat selisih puncak musim angin dan musim tenang terhadap pola beban puncak daerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada musim angin tenang, kapasitas pembangkitan PLTB menurun sehingga sistem memanfaatkan cadangan pembangkit termal dan PLTA yang sudah ada di jaringan Sulawesi. Latihan: jelaskan mengapa arah angin bi-modal memengaruhi desain jarak *micrositing* Bab 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis aliran daya transmisi 150 kV PLN Sulawesi (Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A dan Bab 3C dengan praktik nasional; merujuk Manwell et al. (2024) Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan produksi bulanan PLTB di iklim monsun Indonesia selalu rata sepanjang 12 bulan.</p>
  </details>
  <details>
  <summary><h3>E. Tantangan Konstruksi, Logistik, dan Integrasi Awal di Indonesia</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pelajaran teknis pengangkutan bilah panjang di jalan perbukitan dan pengoperasian awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi risiko logistik utama pembangunan PLTB baru di luar Jawa dan luar Sulawesi Selatan. Sumber: Barito Renewables (PLTB Sidrap); IRENA (2025).</p>
  <h4>Poin bahasan</h4><p>Pengangkutan komponen panjang (bilah 56–63 m) melalui pelabuhan dan jalan berbelok tajam; pengadaan *crane* kapasitas besar; pemeliharaan prediktif berbasis CMS dan ketersediaan suku cadang impor.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang bilah $L_b$ (m), radius putar minimum truk pengangkut (*blade lifter*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perencanaan logistik: (1) survei rute pelabuhan-ke-tapak (*route survey*); (2) penguatan jembatan dan pelebaran tikungan; (3) penjadwalan pengangkatan (*erection*) di jendela angin tenang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah sepanjang 56–63 m membutuhkan *trailer* khusus dan waktu kerja malam hari serta jendela angin permukaan rendah saat pengangkatan menuju *hub* setinggi 80 m ke atas. Latihan: buat daftar 5 risiko keterlambatan konstruksi PLTB di pulau terpencil.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kebijakan perizinan TKDN dan regulasi EBT nasional dibahas lebih luas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17E dengan konteks lapangan nyata Indonesia; merujuk spesifikasi konstruksi PLTB.</p>
  <h4>Kesalahan umum</h4><p>Memfokuskan studi kelayakan hanya pada potensi angin tanpa melakukan survei rute logistik sejak awal.</p>
  </details>
  <details>
  <summary><h3>F. Pelajaran Desain untuk Pengembangan PLTB Berikutnya di Nusantara</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria teknis bagi lokasi kandidat PLTB lain seperti Sukabumi, Tanah Laut, atau Nusa Tenggara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyintesiskan temuan Sidrap dan Jeneponto menjadi daftar periksa seleksi proyek PLTB masa depan. Sumber: IRENA (2025); IEC 61400-1 (2019).</p>
  <h4>Poin bahasan</h4><p>Kombinasi pengukuran menara tinggi + LiDAR; pemilihan turbin *low-wind* modern dengan diameter lebih besar; pentingnya hibridisasi PLTB–PLTS–BESS untuk meratakan pasokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio daya spesifik rendah ($p_s < 250$ W/m$^2$), *hybrid curtailment*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) identifikasi koridor angin $>6$ m/s; (2) jalankan kampanye ukur minimal 12 bulan dengan MCP; (3) evaluasi kecocokan kelas IEC termasuk suhu tropis dan potensi siklon (Kelas T untuk wilayah selatan dekat Samudra Hindia).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: wilayah selatan seperti NTT dan pantai selatan Jawa memiliki potensi angin baik tetapi perlu mengevaluasi risiko siklon tropis sehingga pertimbangan Kelas T IEC 61400-1:2019 menjadi krusial. Latihan: rancang outline studi pra-kelayakan teknis untuk 1 lokasi kandidat PLTB baru.</p>
  <h4>Batas Cakupan</h4><p>Kajian kebijakan energi nasional dan skema tarif dirujuk ke Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjembatani studi kasus ke penutup lingkungan dan keselamatan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyalin spesifikasi turbin dari satu provinsi ke provinsi lain tanpa evaluasi kelas siklon dan logistik lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Dampak Lingkungan, Emisi Kebisingan (IEC 61400-11), Keselamatan, dan Dekomisioning</h2></summary>
<p><strong>Catatan:</strong> Bab ini menutup buku dengan tinjauan dampak lingkungan hidup, dasar akustik dan standar pengukuran IEC 61400-11, keselamatan kerja, serta akhir masa pakai turbin.</p>
  <details>
  <summary><h3>A. Sumber Kebisingan Turbin Angin: Mekanis dan Aerodinamis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan asal bising tonal dari mesin dan bising pita lebar dari aliran udara di bilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber bising utama PLTB serta mitigasi desain bilah modern.</p>
  <h4>Poin bahasan</h4><p>Bising mekanis (*gearbox*, generator, kipas pendingin — kini ditekan lewat isolasi akustik); bising aerodinamis (*trailing-edge noise*, *tip vortex noise*, *inflow turbulence noise*); manfaat *serrated trailing edge* (gigi gergaji).</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat daya suara sumber $L_{wA}$ (dB(A)), tingkat tekanan suara reseptor $L_{pA}$ (dB(A)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena kebisingan aerodinamis berskala kuat dengan kecepatan ujung bilah ($\propto v_{\text{tip}}^5$), pengurangan kecil rpm atau pemakaian gerigi tepi belakang dapat memangkas $L_{wA}$ secara nyata (2–3 dB(A)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: turbin modern skala 2,5–3,6 MW umumnya memiliki tingkat daya suara terukur sekitar $103\text{–}106$ dB(A) di sekitar *hub* pada kecepatan nominal. Latihan: jelaskan mengapa turbin *direct-drive* memiliki komponen bising tonal *gearbox* lebih rendah dibanding *geared*.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan akustik ruang dalam bangunan dan infrasonik detail tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 19B; merujuk Burton et al. (2021) Bab 10 dan IEC 61400-11:2012+AMD1:2018.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh bunyi 'whoosh' turbin angin berasal dari gesekan mekanis *gearbox*.</p>
  </details>
  <details>
  <summary><h3>B. Standar Pengukuran Akustik (IEC 61400-11) dan Perambatan Suara</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan tingkat tekanan suara dari sumber di *nacelle* menuju permukiman terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model atenuasi hemispherical sederhana untuk menaksir jarak aman *setback* permukiman.</p>
  <h4>Poin bahasan</h4><p>Prosedur posisi mikrofon pelat pantul tanah menurut IEC 61400-11:2012+AMD1:2018 (serta pengukuran posisi reseptor IEC TS 61400-11-2:2024); koreksi latar belakang suara angin; propagasi geometris dan serapan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak miring sumber-ke-reseptor $d = \sqrt{x^2 + H_{\text{hub}}^2}$ (m), koefisien serapan udara $\alpha_a$ (dB/m, tipikal $0{,}005$ dB/m pada frekuensi dominan).</p>
  <h4>Rumus &amp; prosedur</h4><p>$L_p = L_w - 20\log_{10}(d) - 11 - \alpha_a d$ (dB(A)) untuk perambatan hemispherical di atas permukaan pantul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $L_w = 105{,}0$ dB(A) pada jarak miring $d = 500$ m dengan $\alpha_a = 0{,}005$ dB/m, diperoleh $L_p = 105{,}0 - 20\log_{10}(500) - 11 - 2{,}5 = 37{,}52$ dB(A). Latihan: hitung $L_p$ untuk jarak 300 m dan 1.000 m dari satu turbin.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh angin searah/berlawanan dan inversi suhu malam hari memerlukan pemodelan ISO 9613-2 lengkap pada AMDAL resmi.</p>
  <h4>Keterkaitan</h4><p>Mendukung penentuan jarak *setback* pada *micrositing* Bab 16D; merujuk IEC 61400-11:2012+AMD1:2018.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jarak suara hanya memakai jarak horizontal $x$ dan melupakan tinggi menara $H_{\text{hub}}$ saat berada dekat turbin.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Ekologis, *Shadow Flicker*, dan Tata Ruang Visual</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dampak non-akustik terhadap burung, kelelawar, dan kenyamanan warga sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip mitigasi *curtailment* kelelawar, jalur migrasi burung, dan batas *shadow flicker*.</p>
  <h4>Poin bahasan</h4><p>Pemetaan koridor migrasi burung dan radar/penghentian selektif saat angin rendah untuk kelelawar; *shadow flicker* (kedipan bayangan bilah berputar saat matahari rendah); estetika lanskap dan jarak pandang.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas durasi *shadow flicker* referensi umum (maksimal 30 menit/hari atau 30 jam/tahun pada beberapa pedoman Eropa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur mitigasi: (1) survei keanekaragaman hayati sebelum konstruksi; (2) penyesuaian *cut-in* malam hari jika populasi kelelawar tinggi; (3) penjadwalan *pause* singkat bila *shadow flicker* melewati ambang izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penghentian singkat turbin pada jam matahari rendah tertentu saat bayangan tepat mengenai jendela rumah hanya memangkas energi tahunan sangat kecil (<1%) namun menghindari konflik sosial. Latihan: sebutkan 3 langkah mitigasi dampak terhadap burung migran.</p>
  <h4>Batas Cakupan</h4><p>Studi AMDAL dan hukum lingkungan hidup nasional spesifik diacu ke regulasi Indonesia yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria *micrositing* Bab 16D; merujuk Burton et al. (2021) Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menangani dampak lingkungan secara reaktif setelah turbin berdiri alih-alih pada tahap tata letak awal.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan Kerja, *Lockout/Tagout* (LOTO), dan Risiko Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bahaya kerja di ketinggian, bagian berputar, serta prosedur aman inspeksi dan perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip keselamatan mekanis (*rotor lock*, *blade pitch lock*, *LOTO*) pada pemeliharaan di *nacelle*. Sumber: IEC 61400-1 (2019); Manwell dkk. (2024).</p>
  <h4>Poin bahasan</h4><p>Risiko jatuh di ketinggian ($>80$ m); *arc flash* dan tegangan tinggi; kegagalan bilah/*ice throw* (di iklim dingin); standar GWO (*Global Wind Organisation*) untuk kerja di ketinggian dan penyelamatan *nacelle*.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur penguncian mekanis (*rotor lock pin*), jarak aman evakuasi darurat (zona eksklusi saat badai atau anomali getaran).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur LOTO sebelum masuk *hub*: (1) hentikan turbin dan *feather* bilah; (2) aktifkan *pitch lock* dan *rotor lock pin*; (3) isolasi dan kunci sumber energi listrik/hidrolik (*zero energy state*); (4) verifikasi komunikasi radio dua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi dilarang berada di dekat turbin yang mengalami alarm *overspeed* atau anomali getaran ekstrem hingga kondisi aman terverifikasi dari jarak jauh. Latihan: urutkan 4 langkah kunci keselamatan sebelum teknisi memasuki bagian dalam *hub*.</p>
  <h4>Batas Cakupan</h4><p>Prosedur isolasi listrik tegangan menengah/tinggi dirujuk ke Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem mekanis Bab 12E dengan operasi aman sepanjang umur proyek; merujuk IEC 61400-1:2019 dan IEC TS 61400-30.</p>
  <h4>Kesalahan umum</h4><p>Melakukan inspeksi di dalam *hub* hanya mengandalkan rem cakram tanpa memasang pin pengunci rotor mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Akhir Masa Pakai, Dekomisioning, dan Daur Ulang Bilah Komposit</h3></summary>
  <p><strong>Catatan:</strong> Meninjau opsi *repowering*, pembongkaran menara/fondasi, dan tantangan limbah bilah termoset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi ekstensi umur, *repowering*, dan jalur daur ulang material di akhir masa desain 20 tahun. Sumber: Manwell dkk. (2024); IRENA (2025).</p>
  <h4>Poin bahasan</h4><p>Daur ulang logam baja/tembaga/aluminium (>85%–90% massa turbin); tantangan daur ulang bilah komposit termoset (GFRP/epoksi); metode *co-processing* semen, pirolisis, dan pengembangan resin dapat didaur ulang (*thermoplastic*).</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase massa dapat didaur ulang (%), standar IEC TS 61400-28-2 (dekomisioning dan persiapan daur ulang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dekomisioning: (1) pemutusan koneksi dan pembongkaran *nacelle*, bilah, menara secara terbalik urutan konstruksi; (2) pemulihan lahan fondasi; (3) pemilahan baja/tembaga untuk *recycling* dan pengelolaan komposit bilah secara teregulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun baja menara dan komponen *drivetrain* memiliki nilai daur ulang tinggi, bilah komposit merupakan tantangan utama ekonomi sirkular PLTB yang kini diatasi lewat desain resin termoplastik dan pemanfaatan semen (*co-processing*). Latihan: jelaskan perbedaan *life extension* dan *repowering* beserta dampaknya terhadap faktor kapasitas situs.</p>
  <h4>Batas Cakupan</h4><p>Teknologi kimia depolimerisasi resin skala laboratorium dibahas ringkas sebagai tren masa depan.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hidup penuh PLTB dari angin atmosfer (Bab 1) hingga akhir masa pakai (Bab 19); merujuk IEC TS 61400-28-2 dan IRENA.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh komponen PLTB otomatis dapat didaur ulang 100% seperti baja tanpa merencanakan penanganan bilah komposit sejak awal.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama (Terverifikasi)</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan di bawah ini telah diverifikasi terhadap penerbit, katalog resmi standar IEC, laporan IRENA, dan dokumentasi spesifikasi turbin/proyek aktual.</p>
<ol>
  <li><strong>Manwell, J. F., Branlard, E., McGowan, J. G., &amp; Ram, B. (2024).</strong> <em>Wind Energy Explained: On Land and Offshore</em> (ed. ke-3). John Wiley &amp; Sons. ISBN 978-1-119-36745-1 (eBook) / 978-1-119-36747-5 (cetak). URL: https://www.wiley.com/en-us/shop/general-energy/wind-energy-explained-on-land-and-offshore-3rd-edition-p-9781119367475</li>
  <li><strong>Burton, T. L., Jenkins, N., Bossanyi, E., Sharpe, D., &amp; Graham, M. (2021).</strong> <em>Wind Energy Handbook</em> (ed. ke-3). John Wiley &amp; Sons. ISBN 978-1-119-45109-9 (cetak) / 978-1-119-45116-7 (eBook). URL: https://www.wiley.com/en-us/shop/general-energy/wind-energy-handbook-3rd-edition-p-9781119451099</li>
  <li><strong>Hansen, M. O. L. (2015).</strong> <em>Aerodynamics of Wind Turbines</em> (ed. ke-3). Routledge / Earthscan. ISBN 978-1-138-77507-7 (cetak) / 978-1-315-76998-1 (eBook). URL: https://www.routledge.com/Aerodynamics-of-Wind-Turbines/Hansen/p/book/9781138775077</li>
  <li><strong>IEC 61400-1:2019 (Edition 4.0, termasuk Corrigendum 1 2019-09 dan Interpretation Sheet 1 2025-02).</strong> <em>Wind energy generation systems &mdash; Part 1: Design requirements</em>. International Electrotechnical Commission. ISBN 978-2-8322-6571-0. URL: https://webstore.iec.ch/en/publication/26423</li>
  <li><strong>IEC 61400-12-1:2022 (Edition 3.0, termasuk Corrigendum 1 2025-05).</strong> <em>Wind energy generation systems &mdash; Part 12-1: Power performance measurements of electricity producing wind turbines</em>. International Electrotechnical Commission. URL: https://webstore.iec.ch/en/publication/68499</li>
  <li><strong>IEC 61400-11:2012+AMD1:2018 CSV (dan IEC TS 61400-11-2:2024).</strong> <em>Wind turbines &mdash; Part 11: Acoustic noise measurement techniques</em>. International Electrotechnical Commission. URL: https://webstore.iec.ch/en/publication/63367</li>
  <li><strong>IRENA (2025).</strong> <em>Renewable Power Generation Costs in 2024</em> (Juli 2025). International Renewable Energy Agency. (LCOE angin darat global 2024: USD 0,034/kWh; TIC angin darat: USD 1.041/kW; TIC lepas pantai: USD 2.852/kW). URL: https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2025/Jul/IRENA_TEC_RPGC_in_2024_Summary_2025.pdf</li>
  <li><strong>PT Barito Renewables Energi Tbk &amp; Spesifikasi Proyek PLTB Sulawesi Selatan.</strong> PLTB Sidrap (75 MW; 30 &times; Gamesa G114-2,5 MW; tinggi menara 80 m; <em>cut-in</em> 2,0 m/s, <em>rated</em> 10,0 m/s, <em>cut-out</em> 25,0 m/s; luas sapuan 10.207 m<sup>2</sup>; URL: https://www.baritorenewables.co.id/id/our-business/501 dan https://en.wind-turbine-models.com/turbines/765-gamesa-g114-2-5mw) serta PLTB Tolo 1 Jeneponto (72 MW; 20 &times; Siemens SWT-3.6-130; diameter 130,0 m; luas sapuan 13.300 m<sup>2</sup>; <em>cut-in</em> 4,0 m/s, <em>rated</em> 12,2 m/s, <em>cut-out</em> 25,0 m/s; URL: https://www.thewindpower.net/windfarm_en_27314_tolo-1.php dan https://en.wind-turbine-models.com/turbines/1468-siemens-swt-3-6-130).</li>
</ol>
</details>
