<h1>Blueprint Buku 32: HAZ dan Transformasi Fasa Pengelasan: Retak Dingin dan Cara Mencegahnya</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas metalurgi fisik zona terpengaruh panas (HAZ) pada pengelasan baja: siklus termal las, daerah butir kasar (CGHAZ), butir halus (FGHAZ), interkritis (ICHAZ), dan subkritis (SCHAZ), transformasi fasa pendinginan cepat (austenit menjadi ferit, bainit, martensit), konsep ekuivalen karbon (CE/Pcm), mekanisme retak dingin akibat hidrogen (HIC/cold cracking), peran tegangan sisa dan kekangan sambungan, pengantar retak panas (solidification cracking dan liquation cracking), serta dasar metalurgis preheat dan PWHT. Buku ini tidak membahas rincian parameter arus/tegangan praktik proses las SMAW/GMAW/TIG secara mendalam, analisis elemen hingga distorsi struktur penuh, maupun prosedur kualifikasi juru las ASME IX pasal demi pasal.</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>Kou, S. (2020). <em>Welding Metallurgy</em> (ed. ke-3). John Wiley & Sons. ISBN 978-1-119-52481-6. (Rujukan utama siklus termal las, HAZ, retak hidrogen, retak panas, preheat, dan PWHT).</li>
  <li>Easterling, K. (1992). <em>Introduction to the Physical Metallurgy of Welding</em> (ed. ke-2). Butterworth-Heinemann. ISBN 978-0-7506-0394-2. (Rujukan pemodelan termal Rosenthal, pertumbuhan butir HAZ, dan transformasi fasa cepat).</li>
  <li>Callister, W. D., & Rethwisch, D. G. (2018). <em>Materials Science and Engineering: An Introduction</em> (ed. ke-10). John Wiley & Sons. ISBN 978-1-119-40549-8. (Rujukan dasar diagram fasa Fe-C, TTT/CCT, difusi, dan mekanisme penguatan baja).</li>
</ol>

<h2>Daftar Bab Buku 32</h2>

<details>
<summary><h2>Bab 1: Gambaran Umum Sambungan Las dan Siklus Termal</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Gambaran Umum Sambungan Las dan Siklus Termal: Membedakan tiga zona metalurgis utama pada sambungan las fusi: logam las (<em>weld metal</em>), zona terpengaruh panas (HAZ), dan logam induk (<em>base metal</em>) hingga Memetakan alur belajar dari dasar termal dan transformasi fasa menuju sub-zona HAZ, retak dingin, retak panas, hingga strategi pencegahan.</p>
<details>
<summary><h3>A. Anatomi Sambungan Las Fusi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Membedakan tiga zona metalurgis utama pada sambungan las fusi: logam las (<em>weld metal</em>), zona terpengaruh panas (HAZ), dan logam induk (<em>base metal</em>). Batas: Tidak membahas geometri kampuh las atau teknik gerakan elektrode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan tiga zona metalurgis utama pada sambungan las fusi: logam las (<em>weld metal</em>), zona terpengaruh panas (HAZ), dan logam induk (<em>base metal</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Logam las (WM): daerah yang mencair dan membeku kembali dengan struktur dendritik.</li>
    <li>Batas fusi (<em>fusion line</em> / PMZ): peralihan tajam antara logam cair dan padat.</li>
    <li>HAZ: tetap berfasa padat namun mengalami siklus pemanasan-pendinginan ekstrem.</li>
    <li>Logam induk (BM): tidak mengalami perubahan struktur mikro.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>HAZ adalah bagian logam induk yang suhu puncaknya berada di bawah titik lebur padat (<em>solidus</em>) namun cukup tinggi untuk memicu transformasi fasa, pertumbuhan butir, atau presipitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gradien suhu tipikal pada baja struktural: WM ($&gt;1500\text{ }^\circ\text{C}$), PMZ ($\approx 1490\text{–}1535\text{ }^\circ\text{C}$), HAZ ($727\text{–}1490\text{ }^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja karbon rendah, lebar HAZ sering hanya 1–5 mm tetapi memiliki perbedaan kekerasan ekstrem antara area dekat garis fusi dan logam induk. Latihan: zona mana yang mengalami pembekuan dendritik dari fasa cair? Jawaban: logam las (<em>weld metal</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri kampuh las atau teknik gerakan elektrode.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta awal sebelum masuk ke siklus termal pada Subbab 1.B. [Rujukan: Kou (2020), Bab 1 & 16; Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh kegagalan las selalu berada di tengah logam las, padahal retak dingin sering berawal di zona butir kasar HAZ.</p>
</details>
<details>
<summary><h3>B. Masukan Panas (Heat Input) dan Efisiensi Termal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Menurunkan persamaan masukan panas per satuan panjang las ($HI$) yang mengendalikan lebar HAZ dan laju pendinginan. Batas: Tidak membahas pembangkitan busur plasma atau laser berkecepatan ultra-tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan persamaan masukan panas per satuan panjang las ($HI$) yang mengendalikan lebar HAZ dan laju pendinginan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan tegangan ($V$), arus ($I$), kecepatan jalan las ($v$), dan efisiensi busur ($\eta$).</li>
    <li>Nilai efisiensi termal tipikal: SMAW (~0,80), GMAW (~0,80), GTAW (~0,60), SAW (~0,95).</li>
    <li>Dampak masukan panas terlalu rendah (pendinginan sangat cepat, martensit keras) vs terlalu tinggi (butir kasar, ketangguhan turun).</li>
    <li>Pentingnya mencatat satuan kJ/mm secara konsisten.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan panas efektif (<em>net heat input</em>) adalah energi busur listrik yang benar-benar masuk ke benda kerja per milimeter panjang lintasan las.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$HI = \eta \frac{V \cdot I}{v \times 1000}\text{ (kJ/mm)}$$ dengan $v$ dalam mm/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan GMAW ($\eta = 0{,}80$), $V = 25\text{ V}$, $I = 200\text{ A}$, dan kecepatan $v = 5\text{ mm/s}$: $HI = 0{,}80 \times (25 \times 200)/(5 \times 1000) = 0{,}80\text{ kJ/mm}$. Latihan: berapa $HI$ jika kecepatan naik menjadi $8\text{ mm/s}$? Jawaban: $0{,}50\text{ kJ/mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan busur plasma atau laser berkecepatan ultra-tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Input utama bagi parameter pendinginan $t_{8/5}$ pada Bab 2. [Rujukan: Kou (2020), Bab 2; Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor efisiensi termal $\eta$ saat membandingkan masukan panas antara proses GTAW dan SAW.</p>
</details>
<details>
<summary><h3>C. Bentuk Siklus Termal Las dan Suhu Puncak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Menjelaskan kurva suhu terhadap waktu $T(t)$ di berbagai jarak dari garis fusi selama proses pengelasan. Batas: Asumsi sifat termal konstan untuk pengenalan konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kurva suhu terhadap waktu $T(t)$ di berbagai jarak dari garis fusi selama proses pengelasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase pemanasan sangat cepat (ratusan hingga ribuan °C/detik).</li>
    <li>Suhu puncak ($T_p$) turun cepat seiring bertambahnya jarak dari garis fusi.</li>
    <li>Waktu tinggal di atas suhu austenitisasi ($A_{c3}$).</li>
    <li>Fase pendinginan yang menentukan mikrostruktur akhir HAZ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik di dalam HAZ memiliki 'riwayat termal' unik yang diringkas oleh tiga parameter: suhu puncak $T_p$, waktu tahan suhu tinggi, dan waktu pendinginan $t_{8/5}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan suhu puncak pendekatan dua dimensi (pelat tipis): $$\frac{1}{T_p - T_0} = \frac{\sqrt{2\pi e}\,\rho c\, d\, y}{HI} + \frac{1}{T_m - T_0}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semakin rendah suhu awal pelat ($T_0$) atau semakin tebal pelat ($d$), semakin cepat panas merambat pergi sehingga kurva $T(t)$ jatuh lebih curam. Latihan: sebutkan tiga parameter utama kurva siklus termal las. Jawaban: suhu puncak ($T_p$), waktu di atas $A_{c3}$, dan waktu pendinginan ($t_{8/5}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sifat termal konstan untuk pengenalan konsep.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri las ke zona CGHAZ/FGHAZ/ICHAZ Bab 3. [Rujukan: Easterling (1992), Bab 1; Kou (2020), Bab 2]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diagram pemanasan tungku lambat untuk memperkirakan suhu puncak pengelasan cepat.</p>
</details>
<details>
<summary><h3>D. Aliran Panas 2D (Pelat Tipis) vs 3D (Pelat Tebal)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Membedakan mekanisme pembuangan panas pada pelat tipis (radial mendatar) dan pelat tebal (setengah bola ke dalam logam) beserta pengaruhnya terhadap laju pendinginan. Batas: Tidak menurunkan solusi diferensial parsial Rosenthal penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme pembuangan panas pada pelat tipis (radial mendatar) dan pelat tebal (setengah bola ke dalam logam) beserta pengaruhnya terhadap laju pendinginan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelat tebal (3D): panas cepat terserap ke massa baja dingin di bawah dan samping.</li>
    <li>Pelat tipis (2D): panas terhambat oleh ketebalan pelat sehingga pendinginan lebih lambat.</li>
    <li>Konsep ketebalan kritis ($d_{\text{kritis}}$) sebagai peralihan mode 2D ke 3D.</li>
    <li>Alasan pelat tebal jauh lebih rentan membentuk martensit dan retak dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masukan panas yang sama, pelat baja setebal 40 mm mendingin jauh lebih cepat dibandingkan pelat 6 mm karena penampang jalur konduksi panasnya jauh lebih luas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengelasan pelat tebal sering membutuhkan <em>preheat</em> lebih tinggi untuk memperlambat laju pendinginan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja konstruksi yang sama, las sudut (<em>fillet weld</em>) di atas pelat 30 mm mendingin lebih cepat dibanding <em>butt weld</em> pelat 8 mm karena efek 3D (<em>three-way heat sink</em>). Latihan: mana yang mendingin lebih cepat pada $HI$ identik, pelat 5 mm atau pelat 25 mm? Jawaban: pelat 25 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan solusi diferensial parsial Rosenthal penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan rumus $t_{8/5}$ terpisah untuk 2D dan 3D pada Bab 2. [Rujukan: Kou (2020), Bab 2; Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan prosedur pengelasan pelat tipis langsung ke pelat tebal tanpa menaikkan <em>heat input</em> atau <em>preheat</em>.</p>
</details>
<details>
<summary><h3>E. Waktu Pendinginan t8/5 sebagai Indikator Utama</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Memperkenalkan parameter waktu pendinginan dari $800\text{ }^\circ\text{C}$ ke $500\text{ }^\circ\text{C}$ ($t_{8/5}$) yang menjadi jembatan antara termal las dan diagram CCT. Batas: Rumus untuk pelat tebal 3D; bentuk 2D memakai kuadrat $HI$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan parameter waktu pendinginan dari $800\text{ }^\circ\text{C}$ ke $500\text{ }^\circ\text{C}$ ($t_{8/5}$) yang menjadi jembatan antara termal las dan diagram CCT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rentang $800\text{–}500\text{ }^\circ\text{C}$ paling krusial bagi transformasi baja.</li>
    <li>Nilai $t_{8/5}$ kecil (cepat) menghasilkan bainit/martensit keras; besar (lambat) menghasilkan ferit/perlit lunak.</li>
    <li>Hubungan $t_{8/5}$ dengan $HI$ dan suhu <em>preheat</em> ($T_0$).</li>
    <li>Standar penggunaan $t_{8/5}$ dalam rekayasa pengelasan EN 1011-2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{8/5}$ adalah waktu (dalam detik) yang dibutuhkan sebuah titik di dekat garis fusi untuk mendingin dari $800\text{ }^\circ\text{C}$ menuju $500\text{ }^\circ\text{C}$, yakni zona tempat difusi karbon menentukan fasa akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Rosenthal pelat tebal (3D): $$t_{8/5} = \frac{HI}{2\pi k} \left(\frac{1}{500 - T_0} - \frac{1}{800 - T_0}\right)$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $HI = 1{,}0\text{ kJ/mm}$, $k = 0{,}028\text{ kJ/(mm}\cdot\text{s}\cdot\text{K)}$, dan $T_0 = 20\text{ }^\circ\text{C}$: $t_{8/5} = \frac{1{,}0}{2\pi(0{,}028)}(1/480 - 1/780) \approx 5{,}68 \times 0{,}000801 \approx 4{,}55\text{ s}$ (cepat!). Latihan: bagaimana arah perubahan $t_{8/5}$ jika $T_0$ dinaikkan ke $150\text{ }^\circ\text{C}$? Jawaban: naik signifikan (melambat menjadi sekitar 7,5 detik).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus untuk pelat tebal 3D; bentuk 2D memakai kuadrat $HI$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis CCT Bab 2 dan <em>preheat</em> Bab 8. [Rujukan: Easterling (1992), Bab 1; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur suhu pendinginan di luar rentang 800–500 °C saat memetakan kurva CCT baja.</p>
</details>
<details>
<summary><h3>F. Peta Struktur Buku dan Konvensi Notasi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Memetakan alur belajar dari dasar termal dan transformasi fasa menuju sub-zona HAZ, retak dingin, retak panas, hingga strategi pencegahan. Batas: Tidak membahas metalurgi las paduan aluminium atau titanium secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan alur belajar dari dasar termal dan transformasi fasa menuju sub-zona HAZ, retak dingin, retak panas, hingga strategi pencegahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Termal las & CCT (Bab 1–2), sub-zona HAZ (Bab 3), transformasi fasa baja (Bab 4).</li>
    <li>Ekuivalen karbon (Bab 5), retak dingin/HIC (Bab 6), tegangan sisa & kekangan (Bab 7).</li>
    <li>Dasar <em>preheat</em> (Bab 8), retak panas (Bab 9), PWHT & <em>temper bead</em> (Bab 10).</li>
    <li>Pengujian (Bab 11), studi kasus baja (Bab 12), investigasi (Bab 13), multi-lapis (Bab 14), dilusi (Bab 15), baja tahan karat & cacat non-retak (Bab 16), ringkasan (Bab 17), glosarium (Bab 18).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh analisis metalurgi pengelasan menghubungkan tiga sudut segitiga: masukan panas ($HI, T_0$), komposisi kimia baja ($CE, P_{cm}$), dan kondisi mekanik/lingkungan (kekangan dan hidrogen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satuan baku: $HI$ (kJ/mm), suhu (°C), waktu ($t_{8/5}$, s), kekerasan (HV), dan tegangan (MPa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencegah retak dingin, insinyur dapat menurunkan kekerasan HAZ (via <em>preheat</em> atau baja ber-$CE$ rendah), menekan hidrogen (elektrode <em>low-hydrogen</em>), atau mengurangi kekangan sambungan. Latihan: sebutkan dua buku referensi utama yang menjadi acuan utama buku ini. Jawaban: Kou (2020) dan Easterling (1992).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metalurgi las paduan aluminium atau titanium secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke keseluruhan Bab 2 hingga Bab 18. [Rujukan: Kou (2020), Bab 1; Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani retak las hanya dengan menambal ulang tanpa mengubah prosedur termal atau kontrol hidrogen.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Pendinginan Cepat dan Diagram CCT Pengelasan</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Pendinginan Cepat dan Diagram CCT Pengelasan: Menjelaskan mengapa diagram fasa besi-karbon kesetimbangan tidak cukup untuk memprediksi mikrostruktur akhir sambungan las hingga Menunjukkan hubungan langsung antara penurunan $t_{8/5}$, fraksi martensit, dan lonjakan kekerasan Vickers (HV) di zona butir kasar HAZ.</p>
<details>
<summary><h3>A. Diagram Fe-C versus Kondisi Non-Kesetimbangan Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Menjelaskan mengapa diagram fasa besi-karbon kesetimbangan tidak cukup untuk memprediksi mikrostruktur akhir sambungan las. Batas: Hanya membahas baja karbon dan baja paduan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa diagram fasa besi-karbon kesetimbangan tidak cukup untuk memprediksi mikrostruktur akhir sambungan las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram Fe-C mengasumsikan laju pemanasan/pendinginan sangat lambat.</li>
    <li>Pada las, suhu pemanasan bergeser naik ($A_{c1}, A_{c3}$ lebih tinggi dari $A_{e1}, A_{e3}$).</li>
    <li>Pendinginan cepat menekan pembentukan perlit dan memicu bainit atau martensit.</li>
    <li>Kebutuhan menggunakan diagram CCT khusus pengelasan (<em>weld CCT diagram</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran suhu transformasi akibat laju pemanasan cepat membuat baja mengalami austenitisasi lebih lambat dibanding kondisi tungku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fasa kesetimbangan (ferit + perlit) digantikan oleh fasa non-kesetimbangan (ferit Widmanstätten, bainit, martensit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja karbon rendah 0,15% C yang berstruktur lunak ferit+perlit di kondisi anil dapat berubah menjadi bainit keras atau martensit getas di HAZ ketika dilas tanpa <em>preheat</em> pada pelat tebal. Latihan: mengapa diagram Fe-C tetap berguna dalam metalurgi las? Jawaban: untuk menentukan batas suhu transisi dasar seperti $A_1, A_3$, dan <em>solidus</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas baja karbon dan baja paduan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penggunaan diagram CCT pada Subbab 2.B. [Rujukan: Callister & Rethwisch (2018), Bab 9–10; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca komposisi fasa HAZ langsung dari diagram Fe-C tanpa mempertimbangkan kecepatan pendinginan.</p>
</details>
<details>
<summary><h3>B. Cara Membaca Diagram Weld-CCT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Mengajarkan langkah praktis memetakan waktu pendinginan $t_{8/5}$ ke atas diagram <em>Continuous Cooling Transformation</em> khusus las. Batas: Tidak membahas perhitungan model kinetika Johnson–Mehl–Avrami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan langkah praktis memetakan waktu pendinginan $t_{8/5}$ ke atas diagram <em>Continuous Cooling Transformation</em> khusus las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu vertikal suhu (°C) dan sumbu horizontal waktu logaritmik (detik).</li>
    <li>Garis kurva pendinginan ($t_{8/5}$) memotong daerah awal/akhir transformasi ferit, perlit, bainit, dan garis $M_s$.</li>
    <li>Persentase fasa akhir dan nilai kekerasan Vickers (HV) di dasar tiap kurva pendinginan.</li>
    <li>Perbedaan CCT konvensional (suhu austenitisasi ~850 °C) vs <em>weld-CCT</em> (~1350 °C).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>weld-CCT</em>, austenitisasi pada suhu sangat tinggi ($1300\text{–}1350\text{ }^\circ\text{C}$) memperbesar ukuran butir austenit sehingga seluruh kurva transformasi bergeser ke kanan (baja lebih mudah membentuk martensit!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah baca: hitung $t_{8/5}$ -> tarik kurva pendinginan memotong 800 ke 500 °C -> baca fasa dan angka HV di ujung bawah kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kurva pendinginan $t_{8/5} = 5\text{ s}$ jatuh di sebelah kiri hidung bainit dan memotong $M_s$, maka mikrostruktur akhir HAZ didominasi martensit keras (>380 HV). Latihan: jika $t_{8/5}$ diperlambat menjadi 25 s, ke arah mana kurva bergeser pada sumbu waktu? Jawaban: ke kanan, menghasilkan lebih banyak bainit/ferit yang lebih lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan model kinetika Johnson–Mehl–Avrami.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk mengevaluasi kekerasan maksimum HAZ pada Subbab 2.E dan retak dingin pada Bab 6. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diagram TTT isotermal untuk pendinginan kontinu pengelasan sehingga prediksi fasa meleset.</p>
</details>
<details>
<summary><h3>C. Hukum Konduksi Panas dan Perhitungan t8/5 Pelat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Menurunkan dan mencontohkan rumus $t_{8/5}$ untuk mode aliran panas 2D (pelat tipis) guna melengkapi rumus 3D Bab 1.E. Batas: Rumus 2D berlaku saat tebal pelat jauh di bawah ketebalan kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan mencontohkan rumus $t_{8/5}$ untuk mode aliran panas 2D (pelat tipis) guna melengkapi rumus 3D Bab 1.E.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan kuadrat terhadap masukan panas ($HI^2$) dan terbalik terhadap kuadrat tebal ($d^2$).</li>
    <li>Peran suhu <em>preheat</em> $T_0$ yang jauh lebih kuat dalam memperlambat laju pendinginan.</li>
    <li>Konsep <em>shape factor</em> sambungan ($F_2, F_3$ pada standar EN 1011-2).</li>
    <li>Contoh perbandingan pelat 8 mm pada dua masukan panas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pelat tipis, waktu pendinginan $t_{8/5}$ sangat sensitif terhadap masukan panas dan ketebalan pelat karena kalor hanya merambat ke samping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pelat tipis (2D): $$t_{8/5} = \frac{HI^2}{4\pi k \rho c \, d^2} \left(\frac{1}{(500-T_0)^2} - \frac{1}{(800-T_0)^2}\right)$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika masukan panas $HI$ pada pelat tipis digandakan (misalnya dari 0,8 ke 1,6 kJ/mm), nilai $t_{8/5}$ melonjak hingga <strong>4 kali lipat</strong> lebih lambat. Latihan: jika ketebalan pelat $d$ digandakan dalam rezim 2D pada $HI$ tetap, bagaimana perubahan $t_{8/5}$? Jawaban: turun menjadi seperempatnya (4 kali lebih cepat).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus 2D berlaku saat tebal pelat jauh di bawah ketebalan kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus 3D Bab 1.E untuk perencanaan <em>preheat</em> Bab 8. [Rujukan: Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus pelat tebal 3D pada pengelasan pelat tipis 4 mm sehingga $t_{8/5}$ terhitung terlalu cepat.</p>
</details>
<details>
<summary><h3>D. Ketebalan Kritis Peralihan 2D ke 3D</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Menghitung ambang batas ketebalan pelat di mana model pendinginan beralih dari dua dimensi ke tiga dimensi. Batas: Hanya mencakup perkiraan analitik sederhana untuk satu <em>pass</em> las tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ambang batas ketebalan pelat di mana model pendinginan beralih dari dua dimensi ke tiga dimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi parameter ketebalan relatif ($d_c$ atau $\tau$).</li>
    <li>Pengaruh masukan panas dan suhu awal terhadap pergeseran batas ketebalan kritis.</li>
    <li>Mengapa las <em>multipass</em> pada pelat tebal awalnya bisa bertipe 3D lalu mendekati kondisi antara saat suhu <em>interpass</em> naik.</li>
    <li>Pemilihan rumus paling konservatif bila ketebalan berada di area transisi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika pelat cukup tipis sehingga suhu bagian bawah pelat ikut naik cepat mendekati suhu atas, aliran panas berubah dari setengah bola (3D) menjadi datar (2D).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan batas praktis ketebalan kritis: $$d_{\text{kritis}} = \sqrt{\frac{HI}{2\rho c}\left(\frac{1}{500 - T_0} + \frac{1}{800 - T_0}\right)}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semakin tinggi $HI$, semakin tebal batas pelat yang masih berperilaku sebagai pelat tipis (2D). Latihan: pada $HI = 1{,}0\text{ kJ/mm}$ dan baja struktural, apakah pelat 50 mm masuk rezim 2D atau 3D? Jawaban: jelas rezim pelat tebal (3D).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup perkiraan analitik sederhana untuk satu <em>pass</em> las tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri pelat dengan kontrol <em>interpass temperature</em>. [Rujukan: Easterling (1992), Bab 1]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suhu <em>interpass</em> pada las multi-lapis sehingga laju pendinginan <em>pass</em> terakhir dihitung keliru.</p>
</details>
<details>
<summary><h3>E. Pengaruh Laju Pendinginan terhadap Kekerasan Puncak HAZ</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Menunjukkan hubungan langsung antara penurunan $t_{8/5}$, fraksi martensit, dan lonjakan kekerasan Vickers (HV) di zona butir kasar HAZ. Batas: Kekerasan puncak aktual dipengaruhi pula oleh ukuran butir austenit dan penguraian <em>self-tempering</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan langsung antara penurunan $t_{8/5}$, fraksi martensit, dan lonjakan kekerasan Vickers (HV) di zona butir kasar HAZ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman kekerasan maksimum HAZ terhadap retak dingin (umumnya $\le 350\text{ HV}$ untuk baja karbon).</li>
    <li>Pengaruh kandungan karbon terhadap kekerasan maksimum martensit murni ($100\%$ M).</li>
    <li>Cara mengendalikan kekerasan melalui perlambatan $t_{8/5}$ (naikkan $HI$ atau $T_0$).</li>
    <li>Bahaya menurunkan kekerasan dengan $HI$ berlebihan (memicu penggetasan butir kasar!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan puncak martensit hampir seluruhnya ditentukan oleh kadar karbon baja, sedangkan fraksi martensit yang terbentuk ditentukan oleh laju pendinginan $t_{8/5}$ dan <em>hardenability</em> baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan kasar kekerasan martensit penuh baja karbon: $$\text{HV}_{\text{maks}} \approx 90 + 1050\,C + 47\,\text{Si} + 75\,\text{Mn} + 30\,\text{Ni} + 31\,\text{Cr}$$ (kadar dalam wt%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja karbon $C = 0{,}20\%$ memiliki potensi kekerasan martensit puncak di atas $300\text{–}400\text{ HV}$, sedangkan baja $C = 0{,}45\%$ dapat menembus $650\text{ HV}$ saat mendingin cepat. Latihan: sebutkan dua cara memperlambat $t_{8/5}$ tanpa mengganti komposisi baja. Jawaban: menaikkan masukan panas ($HI$) atau menaikkan suhu <em>preheat</em> ($T_0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kekerasan puncak aktual dipengaruhi pula oleh ukuran butir austenit dan penguraian <em>self-tempering</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari batas ekuivalen karbon pada Bab 5 dan retak dingin pada Bab 6. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan $HI$ setinggi mungkin demi menghindari martensit tanpa menyadari ketangguhan impak CGHAZ ikut anjlok.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Sub-Zona HAZ: CGHAZ, FGHAZ, ICHAZ, dan SCHAZ</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Sub-Zona HAZ: CGHAZ, FGHAZ, ICHAZ, dan SCHAZ: Menjelaskan pembentukan <em>Coarse-Grained HAZ</em> tepat di samping garis fusi dan mengapa daerah ini menjadi titik paling rawan retak dingin serta getas hingga Memperkenalkan zona tipis <em>Partially Melted Zone</em> tepat di antara logam las cair dan CGHAZ tempat peleburan batas butir dapat terjadi.</p>
<details>
<summary><h3>A. Zona Butir Kasar (CGHAZ): Daerah Paling Kritis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Menjelaskan pembentukan <em>Coarse-Grained HAZ</em> tepat di samping garis fusi dan mengapa daerah ini menjadi titik paling rawan retak dingin serta getas. Batas: Tidak membahas rekayasa baja ber-TiN khusus tahan pertumbuhan butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pembentukan <em>Coarse-Grained HAZ</em> tepat di samping garis fusi dan mengapa daerah ini menjadi titik paling rawan retak dingin serta getas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang suhu puncak: $1100\text{ }^\circ\text{C}$ hingga dekat <em>solidus</em> ($\approx 1490\text{ }^\circ\text{C}$).</li>
    <li>Pelarutan presipitat penahan batas butir (seperti AlN, NbC, VC) memicu pertumbuhan butir austenit pesat.</li>
    <li>Butir kasar meningkatkan <em>hardenability</em> sehingga memudahkan terbentuknya martensit atau bainit atas getas.</li>
    <li>Penurunan tajam energi impak Charpy di zona CGHAZ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran butir austenit yang sangat besar pada CGHAZ menurunkan luas batas butir per satuan volume, memperlambat nukleasi ferit lunak, dan memicu terbentuknya fasa keras getas saat pendinginan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Hall–Petch (penurunan ketangguhan/kekuatan luluh saat diameter butir $d$ membesar): $$\sigma_y = \sigma_0 + k_y d^{-1/2}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ukuran butir rata-rata CGHAZ membengkak dari $15\text{ }\mu\text{m}$ menjadi $120\text{ }\mu\text{m}$ (8 kali lipat), faktor $d^{-1/2}$ anjlok sebesar $\sqrt{8} \approx 2{,}83$ kali lipat sehingga ketangguhan terhadap patah getas turun drastis. Latihan: mengapa presipitat NbC tidak mampu menahan pertumbuhan butir di atas $1200\text{ }^\circ\text{C}$? Jawaban: karena presipitat tersebut mulai larut kembali ke dalam matriks austenit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekayasa baja ber-TiN khusus tahan pertumbuhan butir.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fokus utama analisis retak hidrogen pada Bab 6. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji sifat mekanik las hanya pada logam las tengah tanpa menyertakan takik Charpy di batas fusi/CGHAZ.</p>
</details>
<details>
<summary><h3>B. Zona Butir Halus (FGHAZ) dan Pemurnian Butir</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Menjelaskan terbentuknya <em>Fine-Grained HAZ</em> di antara suhu $A_{c3}$ hingga sekitar $1100\text{ }^\circ\text{C}$ yang justru sering memiliki ketangguhan paling baik. Batas: Tidak memodelkan tumpang tindih termal 3D antar-lintasan las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan terbentuknya <em>Fine-Grained HAZ</em> di antara suhu $A_{c3}$ hingga sekitar $1100\text{ }^\circ\text{C}$ yang justru sering memiliki ketangguhan paling baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu puncak cukup untuk austenitisasi penuh namun belum cukup melarutkan presipitat penahan butir.</li>
    <li>Rekristalisasi cepat menciptakan butir austenit dan ferit akhir yang sangat halus.</li>
    <li>Perbandingan kekerasan dan ketangguhan FGHAZ terhadap CGHAZ.</li>
    <li>Manfaat las <em>multipass</em>: <em>pass</em> kedua memanaskan ulang CGHAZ <em>pass</em> pertama menjadi FGHAZ (<em>tempering/refining</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>FGHAZ memiliki sifat mekanik unggul karena seluruh matriks mengalami penghalusan butir tanpa pengasaran akibat pelarutan partikel mikro-paduan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang suhu puncak tipikal: $A_{c3}\text{ }(\approx 850\text{–}900\text{ }^\circ\text{C})$ hingga $\approx 1100\text{ }^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan pipa multi-lapis (<em>multipass</em>), lapisan pengisi berikutnya berfungsi memurnikan sebagian butir kasar lapisan akar sebelumnya sehingga ketangguhan sambungan meningkat nyata. Latihan: apakah FGHAZ lebih rentan retak dingin daripada CGHAZ? Jawaban: umumnya tidak, karena butir halusnya menurunkan <em>hardenability</em> dan menaikkan ketangguhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan tumpang tindih termal 3D antar-lintasan las.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar teknik <em>temper bead welding</em> pada Bab 10.C. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh bagian HAZ bersifat getas; kenyataannya FGHAZ sering lebih tangguh daripada logam induk.</p>
</details>
<details>
<summary><h3>C. Zona Interkritis (ICHAZ) dan Pulau M-A Getas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Menguraikan risiko terbentuknya <em>Local Brittle Zone</em> (LBZ) berupa pulau martensit-austenit (M-A) di daerah <em>Intercritical HAZ</em> antara $A_{c1}$ dan $A_{c3}$. Batas: Tidak membahas kuantifikasi fraksi M-A menggunakan mikroskopi elektron transmisi (TEM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan risiko terbentuknya <em>Local Brittle Zone</em> (LBZ) berupa pulau martensit-austenit (M-A) di daerah <em>Intercritical HAZ</em> antara $A_{c1}$ dan $A_{c3}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang suhu puncak: $A_{c1}\text{ }(\approx 727\text{ }^\circ\text{C})$ hingga $A_{c3}\text{ }(\approx 880\text{ }^\circ\text{C})$.</li>
    <li>Hanya sebagian matriks (area kaya karbon/perlit) yang berubah menjadi austenit.</li>
    <li>Karbon terkonsentrasi tinggi di pulau austenit kecil tersebut.</li>
    <li>Saat pendinginan, pulau kaya karbon berubah menjadi konstituen M-A (<em>martensite-austenite</em>) sangat getas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstituen M-A pada ICHAZ (dan daerah tumpang tindih <em>ICCGHAZ</em>) bertindak sebagai pemusat tegangan tajam yang dapat memicu patah belah getas saat beban impak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persentase fasa austenit terbentuk di ICHAZ meningkat dari 0% ($A_{c1}$) ke 100% ($A_{c3}$) sesuai aturan tuas (<em>lever rule</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja HSLA lepas pantai yang harus lolos uji ketangguhan CTOD suhu $-40\text{ }^\circ\text{C}$, daerah ICCGHAZ (<em>Intercritically Reheated CGHAZ</em>) sering menjadi lokasi kegagalan paling kritis. Latihan: mengapa pulau austenit kecil di ICHAZ sangat mudah menjadi martensit? Jawaban: karena kadar karbonnya jauh lebih tinggi dibanding rata-rata baja induk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuantifikasi fraksi M-A menggunakan mikroskopi elektron transmisi (TEM).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi peta kerentanan lokal HAZ pada Subbab 3.A–B. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan potensi penggetasan di daerah <em>intercritical</em> ketika menguji baja HSLA bersuhu layanan rendah.</p>
</details>
<details>
<summary><h3>D. Zona Subkritis (SCHAZ) dan Efek Tempering/Over-Tempering</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Menjelaskan perubahan mikrostruktur halus pada <em>Subcritical HAZ</em> di bawah suhu $A_{c1}$ termasuk pelunakan (<em>softening</em>) baja yang sebelumnya diperkuat. Batas: Tidak membahas pemodelan kurva <em>tempering</em> Hollomon–Jaffe detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perubahan mikrostruktur halus pada <em>Subcritical HAZ</em> di bawah suhu $A_{c1}$ termasuk pelunakan (<em>softening</em>) baja yang sebelumnya diperkuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu puncak berada di bawah $A_{c1}$ ($&lt;727\text{ }^\circ\text{C}$), tidak ada pembentukan austenit.</li>
    <li>Pengasaran sementit (<em>spheroidization</em>) atau <em>over-tempering</em> pada baja Q&T (<em>quenched and tempered</em>).</li>
    <li>Potensi terbentuknya zona lunak (<em>HAZ softening</em>) yang menjadi titik putus uji tarik.</li>
    <li>Presipitasi ulang karbida atau penuaan regangan (<em>strain aging</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baja hasil pengerasan dan temper (seperti Q&T) atau baja pengerjaan dingin (<em>cold-worked</em>), panas subkritis dapat menghapus sebagian penguatan awal sehingga menciptakan jalur lemah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Penurunan kekuatan tarik lokal di SCHAZ sebanding dengan lamanya paparan waktu dan tingginya suhu mendekati $A_{c1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja kekuatan ultra-tinggi martensitik, pengelasan dengan $HI$ terlalu tinggi menghasilkan pita lunak (<em>softened zone</em>) di SCHAZ yang menurunkan kapasitas tarik sambungan hingga 10–15 persen. Latihan: apakah terjadi transformasi fasa ke austenit pada SCHAZ? Jawaban: tidak, karena suhu puncak tetap di bawah $A_{c1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan kurva <em>tempering</em> Hollomon–Jaffe detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keempat sub-zona utama HAZ. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira baja kekuatan tinggi Q&T selalu hanya mengalami pengerasan saat dilas tanpa risiko pelunakan subkritis.</p>
</details>
<details>
<summary><h3>E. Zona Campuran Sebagian (PMZ) dan Batas Fusi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Memperkenalkan zona tipis <em>Partially Melted Zone</em> tepat di antara logam las cair dan CGHAZ tempat peleburan batas butir dapat terjadi. Batas: Diulas lebih lanjut pada Bab 9 (<em>Retak Panas</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan zona tipis <em>Partially Melted Zone</em> tepat di antara logam las cair dan CGHAZ tempat peleburan batas butir dapat terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu puncak berada tepat di antara <em>solidus</em> dan <em>liquidus</em> baja.</li>
    <li>Segregasi pengotor titik lebur rendah (sulfur, fosfor) di batas butir.</li>
    <li>Kerentanan terhadap <em>liquation cracking</em> akibat tegangan penyusutan pendinginan.</li>
    <li>Batas tajam perubahan komposisi kimia antara logam pengisi dan logam induk.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PMZ merupakan daerah transisi sangat sempit (beberapa butir saja) namun krusial karena dapat menjadi titik awal retak panas mikro (<em>liquation crack</em>) yang merambat ke HAZ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lebar PMZ bergantung pada rentang suhu pembekuan ($T_{\text{liquidus}} - T_{\text{solidus}}$) dan gradien suhu termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja tahan karat austenitik atau paduan nikel, peleburan batas butir kaya sulfur/niobium di PMZ merupakan penyebab umum retak mikro tepat di tepi manik las. Latihan: apa perbedaan suhu puncak PMZ dibanding CGHAZ? Jawaban: PMZ sedikit melampaui <em>solidus</em> (sebagian mencair), sedangkan CGHAZ tetap 100% padat.</p>
  <h4>Batas Cakupan</h4>
  <p>Diulas lebih lanjut pada Bab 9 (<em>Retak Panas</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan antara Bab 3 (<em>HAZ</em>) dan Bab 9 (<em>Liquation Cracking</em>). [Rujukan: Kou (2020), Bab 12 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batas fusi hanya merupakan garis geometris tanpa ketebalan dan tanpa risiko peleburan selektif batas butir.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Transformasi Fasa Baja: Austenit, Ferit, Bainit, dan Martensit</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Transformasi Fasa Baja: Austenit, Ferit, Bainit, dan Martensit: Menjelaskan mekanisme difusi termal yang mengendalikan kecepatan membesarnya ukuran butir austenit selama siklus pemanasan cepat di CGHAZ hingga Menjelaskan fenomena pelunakan ringan alami (<em>self-tempering</em>) ketika martensit mulai terbentuk pada suhu $M_s$ tinggi ($&gt;350\text{ }^\circ\text{C}$) saat baja masih panas.</p>
<details>
<summary><h3>A. Pertumbuhan Butir Austenit dan Persamaan Kinetika</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Menjelaskan mekanisme difusi termal yang mengendalikan kecepatan membesarnya ukuran butir austenit selama siklus pemanasan cepat di CGHAZ. Batas: Tidak membahas simulasi <em>phase-field</em> pertumbuhan butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme difusi termal yang mengendalikan kecepatan membesarnya ukuran butir austenit selama siklus pemanasan cepat di CGHAZ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya dorong pertumbuhan butir: penurunan total energi antarmuka batas butir.</li>
    <li>Ketergantungan eksponensial pada suhu puncak (persamaan Arrhenius).</li>
    <li>Peran partikel presipitat mikro (TiN, NbC, AlN) dalam menjepit batas butir (<em>Zener pinning</em>).</li>
    <li>Alasan TiN jauh lebih efektif dari AlN pada pengelasan masukan panas tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Zener pinning menahan laju pertumbuhan butir austenit selama partikel kedua tetap padat dan halus; begitu suhu puncak melampaui suhu larut partikel, butir tumbuh pesat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas ukuran butir <em>Zener pinning</em>: $$R_{\text{maks}} \approx \frac{4 r_p}{3 f_v}$$ dengan $r_p$ jari-jari partikel dan $f_v$ fraksi volume.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan fraksi kecil titanium ($0{,}01\text{–}0{,}02\%$) membentuk partikel TiN superhalus yang masih stabil hingga di atas $1350\text{ }^\circ\text{C}$, menjaga butir CGHAZ baja galangan kapal tetap halus. Latihan: apa akibat jika ukuran partikel penahan ($r_p$) mengkasar? Jawaban: batas ukuran butir $R_{\text{maks}}$ ikut membesar sehingga penahanan butir melemah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi <em>phase-field</em> pertumbuhan butir.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam penjelasan CGHAZ dari Subbab 3.A. [Rujukan: Easterling (1992), Bab 3; Callister & Rethwisch (2018)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua baja struktural memiliki ukuran butir CGHAZ yang sama pada $HI$ yang sama.</p>
</details>
<details>
<summary><h3>B. Pembentukan Ferit Alotriomorf, Widmanstätten, dan Acicular</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Membedakan morfologi ferit yang terbentuk saat pendinginan lambat hingga menengah beserta pengaruhnya terhadap ketangguhan sambungan las. Batas: Tidak membahas klasifikasi morfologi IIW (International Institute of Welding) lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan morfologi ferit yang terbentuk saat pendinginan lambat hingga menengah beserta pengaruhnya terhadap ketangguhan sambungan las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ferit batas butir (<em>grain-boundary/allotriomorphic ferrite</em>): lunak, terbentuk paling awal.</li>
    <li>Ferit pelat samping (<em>Widmanstätten ferrite</em>): berbentuk jarum sejajar dengan ketangguhan sedang-rendah.</li>
    <li>Ferit <em>acicular</em>: jarum acak saling mengunci (<em>interlocking</em>) dengan ketangguhan sangat tinggi!</li>
    <li>Peran inklusi oksida halus dalam menukleasi ferit <em>acicular</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan ferit batas butir lurus yang mudah membelah jalur retak, struktur <em>acicular ferrite</em> yang berorientasi acak memaksa retak berbelok berkali-kali sehingga menyerap energi impak besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan pembentukan saat pendinginan makin cepat: Ferit batas butir $\rightarrow$ Widmanstätten $\rightarrow$ Bainit $\rightarrow$ Martensit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam desain logam las (<em>weld metal</em>) baja struktural dan pipa migas, kandungan oksigen dan titanium dikendalikan ketat agar membentuk inklusi mikro yang memicu dominasi <em>acicular ferrite</em>. Latihan: morfologi ferit mana yang memberikan ketangguhan impak Charpy terbaik? Jawaban: ferit <em>acicular</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi morfologi IIW (International Institute of Welding) lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan mikrostruktur pendinginan menengah dengan sifat mekanik. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua fasa 'ferit' memiliki nilai ketangguhan yang seragam.</p>
</details>
<details>
<summary><h3>C. Transformasi Bainit Atas versus Bainit Bawah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Membedakan struktur mikro dan sifat ketangguhan antara bainit atas (<em>upper bainite</em>) yang relatif getas dan bainit bawah (<em>lower bainite</em>) yang tangguh. Batas: Tidak membahas perdebatan mekanisme difusif vs displasif tingkat lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan struktur mikro dan sifat ketangguhan antara bainit atas (<em>upper bainite</em>) yang relatif getas dan bainit bawah (<em>lower bainite</em>) yang tangguh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bainit atas (~400–550 °C): lath ferit sejajar dengan lapisan sementit kasar <em>di antara</em> lath.</li>
    <li>Bainit bawah (~250–400 °C): karbida halus terdispersi miring <em>di dalam</em> lath ferit.</li>
    <li>Mengapa bainit atas cenderung rentan patah belah dibanding bainit bawah.</li>
    <li>Hubungan $t_{8/5}$ dengan pergeseran dari bainit atas ke bawah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi endapan karbida menentukan ketangguhan: lapisan sementit kontinu di batas lath bainit atas mempermudah jalannya retak, sedangkan partikel halus di dalam lath bainit bawah menghambat dislokasi tanpa membuka jalur belah panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bainit merupakan transformasi peralihan antara mekanisme difusi karbon dan geser kisi (<em>displacive</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan baja paduan rendah kuat (<em>HSLA</em>), pendinginan sedang sering menghasilkan bainit bawah yang memberi kombinasi kekuatan tinggi dan ketangguhan jauh lebih aman dibanding martensit penuh. Latihan: di mana lokasi sementit pada bainit bawah? Jawaban: mengendap halus miring di dalam lath ferit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perdebatan mekanisme difusif vs displasif tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi spektrum fasa CCT Bab 2.B. [Rujukan: Callister & Rethwisch (2018), Bab 10; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut seluruh produk transformasi di antara ferit dan martensit memiliki ketangguhan tinggi.</p>
</details>
<details>
<summary><h3>D. Transformasi Martensit dan Suhu Mulai Martensit (Ms)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Menjelaskan sifat atermal transformasi martensit, lonjakan kekerasan dan kerapuhan, serta rumus prediksi suhu mulai terbentuknya martensit ($M_s$). Batas: Valid untuk baja karbon hingga baja paduan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan sifat atermal transformasi martensit, lonjakan kekerasan dan kerapuhan, serta rumus prediksi suhu mulai terbentuknya martensit ($M_s$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme geser tanpa difusi (<em>diffusionless shear</em>): atom karbon terperangkap di kisi BCT.</li>
    <li>Transformasi bergantung pada suhu (atermal), bukan pada lamanya waktu tahan.</li>
    <li>Ekspansi volume (~2–4%) saat austenit berubah menjadi martensit memicu tegangan sisa tinggi.</li>
    <li>Perbedaan martensit <em>lath</em> (karbon rendah, relatif ulet) vs <em>plate</em> (karbon tinggi, sangat getas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena atom karbon tidak sempat berdifusi keluar saat pendinginan sangat cepat, kisi BCC terdistorsi menjadi <em>Body-Centered Tetragonal</em> (BCT) yang sangat keras dan getas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus empiris Andrews untuk $M_s$ (°C): $$M_s = 539 - 423\,C - 30{,}4\,\text{Mn} - 17{,}7\,\text{Ni} - 12{,}1\,\text{Cr} - 7{,}5\,\text{Mo}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja karbon $C = 0{,}20\%$, $\text{Mn} = 1{,}0\%$ memiliki $M_s \approx 539 - 84{,}6 - 30{,}4 = 424\text{ }^\circ\text{C}$. Latihan: hitung $M_s$ jika $C = 0{,}40\%$ dan $\text{Mn} = 1{,}0\%$. Jawaban: $\approx 339{,}4\text{ }^\circ\text{C}$ (suhu pembentukan lebih rendah dan distorsi lebih keras).</p>
  <h4>Batas Cakupan</h4>
  <p>Valid untuk baja karbon hingga baja paduan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan suhu awal pembentukan martensit yang menjadi prasyarat analisis kerentanan retak dingin pada Bab 6. [Rujukan: Callister & Rethwisch (2018), Bab 10; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mempertahankan baja di bawah $M_s$ tanpa menurunkan suhu tetap menambah jumlah martensit seiring waktu.</p>
</details>
<details>
<summary><h3>E. Self-Tempering pada Martensit Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menjelaskan fenomena pelunakan ringan alami (<em>self-tempering</em>) ketika martensit mulai terbentuk pada suhu $M_s$ tinggi ($&gt;350\text{ }^\circ\text{C}$) saat baja masih panas. Batas: Tidak menggantikan PWHT formal pada struktur bejana tekan wajib temper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena pelunakan ringan alami (<em>self-tempering</em>) ketika martensit mulai terbentuk pada suhu $M_s$ tinggi ($&gt;350\text{ }^\circ\text{C}$) saat baja masih panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisa panas di antara $M_s$ dan suhu ruang memungkinkan sedikit difusi karbon keluar dari kisi BCT.</li>
    <li>Pengendapan karbida sangat halus mengurangi kerapuhan puncak martensit.</li>
    <li>Alasan baja ber-$M_s$ tinggi (karbon rendah) lebih tahan retak dingin dibanding baja karbon tinggi.</li>
    <li>Dukungan <em>preheat</em> dan pendinginan lambat pasca-las dalam memfasilitasi <em>self-tempering</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baja karbon rendah dengan $M_s$ tinggi (~400 °C), lapisan martensit pertama yang terbentuk di dekat 400 °C sempat mengalami <em>tempering</em> singkat sebelum pelat benar-benar dingin ke suhu ruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Efek <em>self-tempering</em> makin kuat jika suhu <em>preheat/interpass</em> dijaga dekat namun sedikit di bawah $M_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebaliknya, baja karbon tinggi dengan $M_s$ rendah (&lt;250 °C) nyaris tidak mengalami <em>self-tempering</em> sehingga martensit <em>plate</em> yang terbentuk tetap sangat rapuh dan mudah retak. Latihan: mengapa menaikkan kadar karbon memperburuk <em>self-tempering</em>? Jawaban: karena karbon tinggi menurunkan suhu $M_s$ secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan PWHT formal pada struktur bejana tekan wajib temper.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.D ke dasar <em>preheat</em> Bab 8. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengguyur air dingin langsung ke sambungan las panas (<em>quenching</em> paksa) yang langsung menghilangkan kesempatan <em>self-tempering</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Ekuivalen Karbon (CE) dan Mampu Las (Weldability)</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Ekuivalen Karbon (CE) dan Mampu Las (Weldability): Mengajarkan cara menghitung ekuivalen karbon menurut <em>International Institute of Welding</em> untuk menilai kerentanan baja terhadap pengerasan dan retak dingin hingga Melatih pembaca menghitung ketiga indikator mampu las ($CE_{\text{IIW}}, P_{cm}, \text{CET}$) langsung dari satu contoh sertifikat baja struktural nyata.</p>
<details>
<summary><h3>A. Rumus Ekuivalen Karbon IIW (CE_IIW)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Mengajarkan cara menghitung ekuivalen karbon menurut <em>International Institute of Welding</em> untuk menilai kerentanan baja terhadap pengerasan dan retak dingin. Batas: Tidak akurat untuk baja tahan karat atau baja paduan sangat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan cara menghitung ekuivalen karbon menurut <em>International Institute of Welding</em> untuk menilai kerentanan baja terhadap pengerasan dan retak dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggabungkan efek unsur paduan ($\text{Mn, Cr, Mo, V, Ni, Cu}$) ke dalam satu angka 'karbon setara'.</li>
    <li>Ambang praktis <em>weldability</em>: $CE &lt; 0{,}40\%$ (mudah), $0{,}40\text{–}0{,}45\%$ (waspada/perlu kontrol), $&gt;0{,}45\%$ (perlu <em>preheat</em> ketat).</li>
    <li>Kecocokan rumus $CE_{\text{IIW}}$ untuk baja karbon-mangan dengan $C &gt; 0{,}18\%$.</li>
    <li>Batas pemakaian rumus pada baja HSLA modern ber-karbon sangat rendah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalen karbon ($CE$) menerjemahkan total kontribusi pengerasan seluruh unsur paduan baja menjadi satu indikator tunggal mampu las (<em>weldability</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$CE_{\text{IIW}} = C + \frac{\text{Mn}}{6} + \frac{\text{Cr} + \text{Mo} + \text{V}}{5} + \frac{\text{Ni} + \text{Cu}}{15}$$ (dalam wt%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja dengan $C = 0{,}18\%$, $\text{Mn} = 1{,}20\%$, $\text{Cr} = 0{,}15\%$, $\text{Ni} = 0{,}30\%$ memiliki $CE_{\text{IIW}} = 0{,}18 + 0{,}20 + 0{,}03 + 0{,}02 = 0{,}43\%$ (zona perlu perhatian kontrol hidrogen atau <em>preheat</em> ringan). Latihan: berapa $CE_{\text{IIW}}$ jika $C = 0{,}22\%$ dan $\text{Mn} = 1{,}50\%$ (unsur lain 0)? Jawaban: $0{,}22 + 0{,}25 = 0{,}47\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak akurat untuk baja tahan karat atau baja paduan sangat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Input langsung pada estimasi suhu <em>preheat</em> Bab 8. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai mampu las suatu baja paduan hanya dari nilai persen karbon ($C$) tunggal tanpa menghitung unsur paduan lain.</p>
</details>
<details>
<summary><h3>B. Rumus Ito–Bessyo (Pcm) untuk Baja Karbon Rendah Modern</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Memperkenalkan parameter komposisi retak $P_{cm}$ yang jauh lebih akurat untuk baja pipa dan HSLA ber-karbon rendah ($C \le 0{,}18\%$). Batas: Berlaku untuk rentang komposisi terbatas ($C \le 0{,}22\%$, $\text{Mn} \le 1{,}6\%$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan parameter komposisi retak $P_{cm}$ yang jauh lebih akurat untuk baja pipa dan HSLA ber-karbon rendah ($C \le 0{,}18\%$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rumus $CE_{\text{IIW}}$ terlalu melebih-lebihkan peran Mn pada baja modern ber-karbon sangat rendah.</li>
    <li>Penyertaan unsur silikon (Si) dan boron (B) pada rumus $P_{cm}$.</li>
    <li>Rentang nilai tipikal $P_{cm}$ ($0{,}15\text{–}0{,}25\%$) pada baja pipa API 5L.</li>
    <li>Penggunaan $P_{cm}$ pada standar AWS D1.1 metode II (<em>preheat</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baja HSLA modern ber-karbon sangat rendah ($C &lt; 0{,}12\%$), karbon tetap memegang bobot dominan namun tambahan kecil boron (B) sangat meningkatkan <em>hardenability</em> sehingga harus dihitung 5 kali lipat bobot karbon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$P_{cm} = C + \frac{\text{Si}}{30} + \frac{\text{Mn} + \text{Cu} + \text{Cr}}{20} + \frac{\text{Ni}}{60} + \frac{\text{Mo}}{15} + \frac{\text{V}}{10} + 5\,\text{B}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja pipa $C = 0{,}08\%$, $\text{Si} = 0{,}30\%$, $\text{Mn} = 1{,}40\%$, $\text{Cr} = 0{,}20\%$, $\text{B} = 0{,}001\%$ memiliki $P_{cm} = 0{,}08 + 0{,}01 + 0{,}08 + 0{,}005 = 0{,}175\%$. Latihan: mana yang lebih cocok untuk baja pipa X70 ber-$C=0{,}07\%$, $CE_{\text{IIW}}$ atau $P_{cm}$? Jawaban: $P_{cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk rentang komposisi terbatas ($C \le 0{,}22\%$, $\text{Mn} \le 1{,}6\%$).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam diagram <em>zone classification</em> AWS D1.1 pada Bab 8. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung angka $P_{cm}$ (0,20) dengan ambang batas $CE_{\text{IIW}}$ (0,40) seolah keduanya berada pada skala yang sama.</p>
</details>
<details>
<summary><h3>C. Parameter CET (EN 1011-2) dan Perbedaan Skala</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Memperkenalkan rumus <em>Carbon Equivalent</em> standar Eropa (EN 1011-2) yang digunakan luas untuk perhitungan suhu <em>preheat</em> baja struktural Eropa. Batas: Tidak menyertakan tabel penuh EN 1011-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan rumus <em>Carbon Equivalent</em> standar Eropa (EN 1011-2) yang digunakan luas untuk perhitungan suhu <em>preheat</em> baja struktural Eropa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi rumus CET dengan bobot khusus pada Mn, Mo, Cr, Cu, Ni.</li>
    <li>Hubungan langsung CET dengan $t_{8/5}$, kadar hidrogen (HD), dan ketebalan pelat.</li>
    <li>Perbedaan angka antara $CE_{\text{IIW}}$, CET, dan $P_{cm}$ untuk baja yang sama.</li>
    <li>Pentingnya mencantumkan rumus CE mana yang dipakai di dokumen WPS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mencantumkan angka 'CE = 0,32' tanpa menyebut apakah dihitung dengan IIW, CET, atau $P_{cm}$ dapat memicu salah tafsir prosedur <em>preheat</em> yang berbahaya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$\text{CET} = C + \frac{\text{Mn} + \text{Mo}}{10} + \frac{\text{Cr} + \text{Cu}}{20} + \frac{\text{Ni}}{40}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja dengan $C = 0{,}18\%$, $\text{Mn} = 1{,}20\%$, $\text{Cr} = 0{,}20\%$, $\text{Ni} = 0{,}40\%$ memberi $\text{CET} = 0{,}18 + 0{,}12 + 0{,}01 + 0{,}01 = 0{,}32\%$, sementara $CE_{\text{IIW}} = 0{,}45\%$. Latihan: mengapa CET terlihat lebih kecil dari $CE_{\text{IIW}}$ untuk baja sama? Jawaban: karena pembagi unsur paduan ($\text{Mn, Cr, Ni}$) pada CET lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan tabel penuh EN 1011-2.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ketiga rumus ekuivalen karbon industri dunia. [Rujukan: Easterling (1992); Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai CET di dalam grafik <em>preheat</em> yang dirancang untuk $CE_{\text{IIW}}$.</p>
</details>
<details>
<summary><h3>D. Peran Unsur Pengotor (S, P) dan Mikro-Paduan (Nb, V, Ti)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Membedakan unsur yang memperburuk retak panas (sulfur, fosfor) dan unsur mikro-paduan yang memperkuat baja sekaligus memengaruhi ketangguhan HAZ. Batas: Tidak membahas <em>lamellar tearing</em> akibat inklusi MnS pipih secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan unsur yang memperburuk retak panas (sulfur, fosfor) dan unsur mikro-paduan yang memperkuat baja sekaligus memengaruhi ketangguhan HAZ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sulfur (S) dan Fosfor (P): menurunkan ketangguhan dan memicu retak panas (<em>hot cracking</em>).</li>
    <li>Rasio Mn/S untuk mengikat sulfur menjadi inklusi MnS bertitik lebur tinggi.</li>
    <li>Niobium (Nb) dan Vanadium (V): penguat presipitasi tetapi dapat menaikkan kekerasan lokal jika berlebihan.</li>
    <li>Titanium (Ti): membentuk TiN penahan butir pada suhu sangat tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi kimia dalam sertifikat pabrik (<em>mill test certificate</em>) harus selalu dibaca lengkap, termasuk unsur jejak yang tidak masuk ke rumus $CE_{\text{IIW}}$ seperti S, P, dan B.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis sulfur baja struktural berkualitas baik umumnya $\text{S} \le 0{,}025\%$ (lebih rendah lagi untuk pipa migas tahan HIC, $\le 0{,}005\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika baja memiliki $\text{Mn} = 1{,}0\%$ dan $\text{S} = 0{,}02\%$, rasio $\text{Mn/S} = 50$ cukup aman mengikat sulfur agar tidak membentuk film FeS cair getas di batas butir. Latihan: unsur pengotor mana yang paling sering memicu <em>solidification cracking</em> pada baja karbon? Jawaban: sulfur (S) dan fosfor (P).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>lamellar tearing</em> akibat inklusi MnS pipih secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 dengan retak panas Bab 9. [Rujukan: Kou (2020), Bab 12 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sertifikat material hanya untuk memeriksa nilai kekuatan tarik tanpa memverifikasi kadar C, Mn, S, P, dan CE.</p>
</details>
<details>
<summary><h3>E. Contoh Evaluasi Mampu Las dari Sertifikat Material (MTC)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Melatih pembaca menghitung ketiga indikator mampu las ($CE_{\text{IIW}}, P_{cm}, \text{CET}$) langsung dari satu contoh sertifikat baja struktural nyata. Batas: Belum mempertimbangkan tingkat kekangan sambungan (<em>joint restraint</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembaca menghitung ketiga indikator mampu las ($CE_{\text{IIW}}, P_{cm}, \text{CET}$) langsung dari satu contoh sertifikat baja struktural nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data uji komposisi kimia baja ASTM A572 Gr. 50 / S355.</li>
    <li>Langkah hitung $CE_{\text{IIW}}$, CET, dan $P_{cm}$.</li>
    <li>Penentuan kategori risiko pengerasan HAZ.</li>
    <li>Rekomendasi awal kontrol hidrogen dan <em>preheat</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi sertifikat material (<em>heat analysis</em>) adalah langkah wajib pertama sebelum insinyur menyusun spesifikasi prosedur pengelasan (WPS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan hitung: salin angka wt% dari MTC -> hitung CE sesuai standar proyek -> periksa ketebalan pelat dan tipe sambungan -> tetapkan level hidrogen dan <em>preheat</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal baja $C = 0{,}17\%$, $\text{Si} = 0{,}35\%$, $\text{Mn} = 1{,}35\%$, $\text{Cr} = 0{,}10\%$, $\text{Mo} = 0{,}02\%$, $\text{Ni} = 0{,}15\%$, $\text{Cu} = 0{,}10\%$, $\text{V} = 0{,}04\%$: $CE_{\text{IIW}} = 0{,}17 + 0{,}225 + 0{,}032 + 0{,}017 = 0{,}444\%$; $\text{CET} = 0{,}17 + 0{,}137 + 0{,}010 + 0{,}004 = 0{,}321\%$; serta $P_{cm} = 0{,}17 + 0{,}35/30 + (1{,}35+0{,}10+0{,}10)/20 + 0{,}15/60 + 0{,}02/15 + 0{,}04/10 = 0{,}267\%$ (asumsi $B = 0\%$). Latihan: masuk kategori <em>weldability</em> mana nilai $CE_{\text{IIW}} = 0{,}444\%$? Jawaban: kategori waspada (0,40–0,45%), disarankan elektrode <em>low-hydrogen</em> dan <em>preheat</em> terukur pada pelat tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mempertimbangkan tingkat kekangan sambungan (<em>joint restraint</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 5 dengan retak dingin Bab 6 (retak dingin), Bab 7 (tegangan sisa), dan Bab 8 (<em>preheat</em>). [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara <em>heat analysis</em> (rata-rata leburan) dan <em>product analysis</em> (pelat nyata) di area segregasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Retak Dingin (Hydrogen-Induced Cracking / Cold Cracking)</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Retak Dingin (Hydrogen-Induced Cracking / Cold Cracking): Menjelaskan konsep klasik bahwa retak dingin akibat hidrogen (HIC) hanya dapat terjadi bila empat faktor hadir secara bersamaan hingga Memperkenalkan secara konseptual bagaimana atom hidrogen melemahkan ikatan atom baja di dalam kisi kristal sehingga retak tumbuh pada tegangan rendah.</p>
<details>
<summary><h3>A. Empat Faktor Wajib Terjadinya Retak Dingin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Menjelaskan konsep klasik bahwa retak dingin akibat hidrogen (HIC) hanya dapat terjadi bila empat faktor hadir secara bersamaan. Batas: Tidak membahas retak dingin pada pengelasan paduan non-fero.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep klasik bahwa retak dingin akibat hidrogen (HIC) hanya dapat terjadi bila empat faktor hadir secara bersamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor 1: Kehadiran hidrogen terlarut (<em>diffusible hydrogen</em>) yang melampaui ambang kritis.</li>
    <li>Faktor 2: Mikrostruktur rentan (martensit/bainit keras, umumnya $&gt;350\text{ HV}$).</li>
    <li>Faktor 3: Tegangan tarik tinggi atau kekangan sambungan (<em>restraint</em>).</li>
    <li>Faktor 4: Suhu rendah ($&lt;150\text{–}200\text{ }^\circ\text{C}$, sering dekat suhu ruang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menghilangkan salah satu saja dari keempat faktor tersebut secara efektif dapat mencegah terjadinya retak dingin pada pengelasan baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan pencegahan paling andal menggabungkan <em>low-hydrogen consumables</em> (menekan faktor 1) dan <em>preheat</em> (menekan faktor 1, 2, dan 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan baja berkekuatan tinggi, jika sambungan dilas dalam kondisi dingin dengan elektrode lembap di bawah kekangan tinggi, retak sering muncul secara tertunda beberapa jam setelah las dingin (<em>delayed cracking</em>). Latihan: mengapa retak dingin tidak pernah terjadi saat baja masih berada di suhu $500\text{ }^\circ\text{C}$? Jawaban: karena pada suhu tinggi, difusi hidrogen sangat cepat sehingga gas lolos keluar dan baja masih cukup ulet.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas retak dingin pada pengelasan paduan non-fero.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tema sentral Bab 6 (retak dingin), Bab 7 (tegangan sisa), dan Bab 8 (<em>preheat</em>). [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melakukan inspeksi visual sesaat setelah las selesai tanpa menunggu jeda inspeksi tertunda 24–48 jam.</p>
</details>
<details>
<summary><h3>B. Mengapa Retak Dingin Bersifat Tertunda (Delayed Cracking)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Menjelaskan mekanisme difusi atom hidrogen menuju zona tegangan tarik puncak di CGHAZ yang menyebabkan retak muncul berjam-jam setelah pengelasan. Batas: Tidak menurunkan persamaan difusi hidrogen tiga dimensi di sekitar ujung retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mekanisme difusi atom hidrogen menuju zona tegangan tarik puncak di CGHAZ yang menyebabkan retak muncul berjam-jam setelah pengelasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelarutan hidrogen sangat tinggi di fasa austenit cair, anjlok tajam saat membeku ke ferit/martensit.</li>
    <li>Atom hidrogen (H) berukuran sangat kecil sehingga mudah berdifusi di dalam kisi kristal baja.</li>
    <li>Akumulasi hidrogen di daerah tegangan triaksial tinggi (akar las atau takik <em>toe</em>).</li>
    <li>Aturan inspeksi NDT tertunda 24–48 jam (terutama pada baja kekuatan tinggi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Retak dingin dikenal sebagai <em>delayed cracking</em> karena atom hidrogen memerlukan waktu untuk berkumpul melalui difusi hingga mencapai konsentrasi kritis di ujung retak mikro.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak difusi rata-rata hidrogen mengikuti hukum acak Fick: $$x \approx \sqrt{D t}$$ dengan $D$ koefisien difusi hidrogen dalam baja (naik tajam terhadap suhu!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada suhu ruang ($25\text{ }^\circ\text{C}$) difusivitas hidrogen sangat lambat, menahan pelat sebentar pada suhu $200\text{ }^\circ\text{C}$ (<em>post-heating / hydrogen baking</em>) dapat mempercepat difusi keluar ratusan kali lipat sehingga gas hilang sebelum sempat meretakkan baja. Latihan: mengapa standar baja kekuatan tinggi mewajibkan uji UT/MT minimal 24–48 jam pasca-las? Jawaban: agar jika terjadi <em>delayed cracking</em>, cacat sudah terbentuk dan terdeteksi sebelum struktur dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan difusi hidrogen tiga dimensi di sekitar ujung retak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan teknis <em>post-heat hydrogen bake-out</em> pada Bab 8. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirim bejana tekan baja paduan langsung ke tahap pengecatan tepat setelah selesai pengelasan.</p>
</details>
<details>
<summary><h3>C. Sumber Hidrogen Terlarut dan Klasifikasi Low-Hydrogen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Mengidentifikasi asal-usul masuknya hidrogen ke kolam las serta cara mengklasifikasikan kadar hidrogen (<em>H4, H5, H8, H10, H15</em>). Batas: Tidak membahas prosedur pengujian merkuri atau gas kromatografi ISO 3690.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi asal-usul masuknya hidrogen ke kolam las serta cara mengklasifikasikan kadar hidrogen (<em>H4, H5, H8, H10, H15</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelembapan pada fluks elektrode SMAW (misal E7018) atau fluks SAW.</li>
    <li>Karat ($\text{FeO(OH)}$), oli, cat, gemuk, atau embun air di permukaan kampuh las.</li>
    <li>Kelembapan di dalam gas pelindung (<em>shielding gas</em>) atau selang bocor.</li>
    <li>Skala kadar hidrogen difusibel AWS/ISO (ml per 100 g logam las): H4/H5 (sangat rendah), H10 (rendah).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar hidrogen difusibel ($H_D$) diukur dalam mililiter gas $H_2$ per 100 gram logam las yang diendapkan; semakin rendah angkanya, semakin aman sambungan terhadap retak dingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengelompokan standar praktis: <em>Very Low</em> ($\le 5\text{ mL/100 g}$, H5), <em>Low</em> ($\le 10\text{ mL/100 g}$, H10), <em>High</em> ($&gt;15\text{ mL/100 g}$, misal E6010 selulosa).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elektrode E7018 yang dibiarkan terbuka di udara tropis lembap beberapa jam dapat menyerap air sehingga status <em>low-hydrogen</em>-nya hilang dan berubah menjadi sumber retak dingin. Latihan: sebutkan tiga sumber hidrogen non-elektrode pada permukaan baja sebelum dilas. Jawaban: karat, oli/gemuk, dan embun/air hujan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian merkuri atau gas kromatografi ISO 3690.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi parameter wajib dalam perhitungan <em>preheat</em> Bab 8. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan elektrode <em>low-hydrogen</em> E7018 langsung dari kotak karton yang terbuka di ruang basah tanpa dipanggang (<em>baking</em>) ulang.</p>
</details>
<details>
<summary><h3>D. Lokasi Khas Retak Dingin: Underbead, Toe, dan Root Crack</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Mengenali pola morfologi ketiga lokasi retak dingin paling umum agar mudah didiagnosis saat investigasi kegagalan las. Batas: Tidak membahas teknik pemindaian Phased Array UT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali pola morfologi ketiga lokasi retak dingin paling umum agar mudah didiagnosis saat investigasi kegagalan las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Underbead crack</em>: sejajar di bawah manik las tepat di dalam CGHAZ (tersembunyi dari mata!).</li>
    <li><em>Toe crack</em>: berawal dari sudut pemusat tegangan tepi manik las (<em>weld toe</em>).</li>
    <li><em>Root crack</em>: berawal dari celah takik akar las (<em>weld root</em>) dengan kekangan tinggi.</li>
    <li>Peran bentuk profil las halus untuk menekan tegangan lokal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Underbead crack</em> adalah jenis retak dingin yang paling berbahaya karena tidak menembus permukaan sehingga lolos dari inspeksi visual dan <em>dye penetrant</em> biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan NDT paling sesuai: UT/RT untuk <em>underbead/root crack</em>, MT/PT untuk <em>toe crack</em> permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bentuk celah takik tajam pada <em>root pass</em> las sudut bertindak sebagai pemusat tegangan sekaligus jalur awal difusi hidrogen yang memicu <em>root crack</em> meluas ke atas. Latihan: metode NDT mana yang tidak dapat mendeteksi <em>underbead crack</em> internal? Jawaban: inspeksi visual (VT) dan <em>liquid penetrant</em> (PT).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemindaian Phased Array UT.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan pengujian NDT Bab 11.E. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil <em>liquid penetrant</em> (PT) bersih menjamin sambungan las bebas <em>underbead crack</em>.</p>
</details>
<details>
<summary><h3>E. Ringkasan Mekanisme Penggetasan Hidrogen (HEDE & HELP)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Memperkenalkan secara konseptual bagaimana atom hidrogen melemahkan ikatan atom baja di dalam kisi kristal sehingga retak tumbuh pada tegangan rendah. Batas: Hanya tinjauan konseptual fisika material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara konseptual bagaimana atom hidrogen melemahkan ikatan atom baja di dalam kisi kristal sehingga retak tumbuh pada tegangan rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model HEDE (<em>Hydrogen-Enhanced Decohesion</em>): atom H menurunkan energi ikatan antar-atom besi.</li>
    <li>Model HELP (<em>Hydrogen-Enhanced Localized Plasticity</em>): atom H mempermudah gerak dislokasi secara lokal.</li>
    <li>Kombinasi kedua mekanisme membuat patah terjadi menyerupai belah getas tanpa deformasi besar.</li>
    <li>Mengapa baja kekuatan ultra-tinggi paling sensitif terhadap kadar hidrogen kecil sekalipun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar hidrogen yang terakumulasi di puncak retak mikro mengurangi kekuatan kohesif kisi besi secara lokal sehingga tegangan sisa pengelasan saja cukup untuk membelah material.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas retak meningkat tajam saat kekuatan luluh baja melampaui 500–690 MPa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja struktur biasa (250 MPa) jauh lebih toleran terhadap kadar hidrogen 10 mL/100 g dibanding baja tahan aus atau Q&T (700 MPa) yang menuntut kontrol H5 ketat ditambah <em>preheat</em> terukur. Latihan: mengapa retak hidrogen lebih mudah tumbuh di martensit daripada di ferit lunak? Jawaban: karena martensit bertegangan dalam tinggi, keras, dan tidak mampu meredam konsentrasi tegangan melalui deformasi plastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan konseptual fisika material.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup mekanisme mikro retak dingin sebelum masuk ke tegangan sisa Bab 7. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengasumsikan bahwa mekanisme retak dingin sama dengan retak lelah (<em>fatigue</em>).</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Tegangan Sisa, Penyusutan, dan Kekangan Sambungan</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Tegangan Sisa, Penyusutan, dan Kekangan Sambungan: Menjelaskan bagaimana pemanasan lokal ekstrem dan penyusutan termal tertahan menciptakan tegangan tarik sisa setara kekuatan luluh di dekat manik las hingga Menjelaskan dampak jangka panjang tegangan sisa tarik las jika struktur kelak menerima beban dinamis (<em>fatigue</em>) atau suhu layanan dingin.</p>
<details>
<summary><h3>A. Asal-Usul Tegangan Sisa Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menjelaskan bagaimana pemanasan lokal ekstrem dan penyusutan termal tertahan menciptakan tegangan tarik sisa setara kekuatan luluh di dekat manik las. Batas: Tidak membahas pengukuran tegangan sisa dengan difraksi sinar-X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pemanasan lokal ekstrem dan penyusutan termal tertahan menciptakan tegangan tarik sisa setara kekuatan luluh di dekat manik las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi lokal terhambat logam dingin menghasilkan regangan plastis tekan saat panas.</li>
    <li>Penyusutan saat pendinginan tertahan menghasilkan tegangan tarik sisa (<em>tensile residual stress</em>).</li>
    <li>Profil distribusi: tegangan tarik puncak di tengah las, seimbang dengan tegangan tekan di luar HAZ.</li>
    <li>Besar maksimum tegangan sisa memanjang sering mendekati tegangan luluh baja ($\sigma_y$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa pengelasan ada di dalam struktur meskipun tidak ada beban luar yang bekerja, dan bertindak sebagai gaya tarik penggerak retak dingin maupun patah getas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi regangan termal bebas baja jika dipanaskan $\Delta T$: $$\varepsilon_{\text{th}} = \alpha \Delta T$$ ($\alpha \approx 12 \times 10^{-6}\text{ /K}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebatang baja sepanjang 1 m mendingin $\Delta T = 500\text{ K}$ dalam keadaan tertahan penuh, tegangan elastis teoretis mencapai $E \alpha \Delta T = 200\,000 \times 12 \times 10^{-6} \times 500 = 1200\text{ MPa}$ (melampaui luluh sehingga mengalami deformasi plastis dan menyisakan tegangan tarik setara $\sigma_y$!). Latihan: pada area mana tegangan sisa bernilai tarik paling besar? Jawaban: di logam las dan HAZ tepat sejajar lintasan las.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengukuran tegangan sisa dengan difraksi sinar-X.</p>
  <h4>Keterkaitan</h4>
  <p>Menyumbang faktor ketiga segitiga retak dingin Bab 6.A. [Rujukan: Kou (2020), Bab 10; Easterling (1992), Bab 4]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sambungan las yang tampak lurus bebas distorsi pasti bebas dari tegangan sisa tinggi.</p>
</details>
<details>
<summary><h3>B. Tingkat Kekangan Sambungan (Joint Restraint)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Membedakan sambungan ber-kekangan rendah (ujung bebas bergerak) dari sambungan ber-kekangan tinggi (pelat tebal kaku, <em>repair weld</em> di lubang tertutup). Batas: Tidak membahas parameter kekakuan <em>restraint intensity</em> ($R_F$) penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sambungan ber-kekangan rendah (ujung bebas bergerak) dari sambungan ber-kekangan tinggi (pelat tebal kaku, <em>repair weld</em> di lubang tertutup).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semakin kaku geometri sambungan, semakin tinggi tegangan tarik sisa melintang.</li>
    <li>Contoh kekangan sangat tinggi: las perbaikan (<em>patch/repair weld</em>), <em>T-joint</em> pelat tebal, sambungan silang.</li>
    <li>Pengaruh urutan pengelasan (<em>welding sequence</em>) terhadap akumulasi kekangan.</li>
    <li>Alasan <em>tack weld</em> yang terlalu pendek sering retak lebih dulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekangan (<em>restraint</em>) adalah kemampuan struktur di sekeliling las dalam menahan penyusutan termal; semakin besar kekangan, semakin tinggi tegangan tarik melintang yang membuka retak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan praktis risiko kekangan: pelat tipis ujung bebas (rendah) $&lt;$ <em>butt weld</em> panjang (sedang) $&lt;$ las <em>fillet</em> kaku/tambalan tertutup (tinggi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat melakukan las tambalan perbaikan pada retakan pipa tebal yang kedua sisinya terkunci mati, penyusutan logam las tidak bisa ditoleransi pergeseran pelat sehingga suhu <em>preheat</em> wajib dinaikkan dibanding las sambungan baru. Latihan: mengapa <em>tack weld</em> kecil pada pelat tebal rentan retak dingin? Jawaban: laju pendinginan 3D sangat cepat ditambah kekangan penuh dari pelat di sekelilingnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas parameter kekakuan <em>restraint intensity</em> ($R_F$) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menentukan penyesuaian suhu <em>preheat</em> pada Bab 8. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai <em>preheat</em> yang sama untuk sambungan ujung bebas dan las tambalan terkunci penuh.</p>
</details>
<details>
<summary><h3>C. Konsentrasi Tegangan pada Profil Cacat Geometri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Menunjukkan bagaimana bentuk takik akar, <em>undercut</em>, dan sudut <em>toe</em> curam melipatgandakan tegangan sisa lokal di HAZ. Batas: Tidak membahas perhitungan faktor intensitas tegangan ($K_I$) mekanika patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana bentuk takik akar, <em>undercut</em>, dan sudut <em>toe</em> curam melipatgandakan tegangan sisa lokal di HAZ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor konsentrasi tegangan ($K_t$) pada sudut transisi las yang tajam.</li>
    <li>Bahaya <em>lack of fusion</em>, <em>undercut</em>, dan celah akar sempit (<em>root gap</em>).</li>
    <li>Peran penggerindaan halus (<em>toe grinding</em>) untuk menurunkan tegangan lokal.</li>
    <li>Kaitan antara tegangan puncak lokal dan nukleasi retak hidrogen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa rata-rata mungkin masih dapat ditahan baja, tetapi adanya takik tajam (<em>undercut</em> atau sudut <em>toe</em> &gt;60°) langsung menaikkan tegangan lokal beberapa kali lipat dan memicu retak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pendekatan sederhana tegangan puncak: $$\sigma_{\text{maks}} = K_t \cdot \sigma_{\text{nominal}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan sisa lokal sebesar 200 MPa bertemu <em>undercut</em> dengan faktor konsentrasi $K_t = 2{,}5$, tegangan di ujung takik melonjak menjadi $500\text{ MPa}$ yang melampaui ambang batas awal retak hidrogen. Latihan: mengapa pengelasan <em>root pass</em> pada pelat tebal lebih rentan retak daripada <em>cap pass</em>? Jawaban: volume las kecil (cepat dingin) sekaligus diapit celah akar yang menjadi pemusat tegangan tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan faktor intensitas tegangan ($K_I$) mekanika patah.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri las dengan lokasi retak dingin Bab 6.D. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>undercut</em> tajam dan <em>overfill</em> cembung tajam di tepi las baja paduan tinggi.</p>
</details>
<details>
<summary><h3>D. Distorsi Pengelasan dan Hubungannya dengan Tegangan Sisa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Menjelaskan paradoks klasik pengelasan: struktur yang bebas bergerak mengalami distorsi lebih besar namun tegangan sisa lebih rendah dibanding struktur yang dijepit mati. Batas: Tidak membahas simulasi elemen hingga distorsi termomekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan paradoks klasik pengelasan: struktur yang bebas bergerak mengalami distorsi lebih besar namun tegangan sisa lebih rendah dibanding struktur yang dijepit mati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga bentuk distorsi utama: penyusutan melintang, penyusutan memanjang, dan lentur sudut (<em>angular distortion</em>).</li>
    <li>Efek penjepitan (<em>clamping/jigging</em>): menurunkan distorsi tetapi menaikkan tegangan tarik sisa.</li>
    <li>Keseimbangan teknik: <em>backstep welding</em>, simetri kampuh ganda (<em>double-V</em>).</li>
    <li>Bahaya melepas klem sebelum sambungan cukup kuat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Regangan termal penyusutan yang tidak dapat berubah menjadi distorsi fisik akan sepenuhnya berubah menjadi tegangan sisa elastis di dalam logam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kampuh simetris (<em>double-V</em> yang dilas bergantian sisi) menyeimbangkan momen penyusutan sehingga distorsi sudut dapat ditekan minimal tanpa memicu tegangan ekstrem satu sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menjepit kaku dua pelat baja karbon tinggi untuk mencegah melengkung justru memperbesar peluang munculnya retak dingin di sepanjang garis fusi. Latihan: mana yang tegangan sisanya lebih tinggi, pelat yang dijepit mati atau pelat yang dibiarkan melengkung bebas? Jawaban: pelat yang dijepit mati.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi elemen hingga distorsi termomekanik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman tegangan sisa Subbab 7.A–B. [Rujukan: Kou (2020), Bab 10]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjepit mati struktur baja tebal ber-$CE$ tinggi sambil berharap tidak terjadi retak saat dingin.</p>
</details>
<details>
<summary><h3>E. Ringkasan Efek Tegangan pada Patah Getas dan Kelelahan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Menjelaskan dampak jangka panjang tegangan sisa tarik las jika struktur kelak menerima beban dinamis (<em>fatigue</em>) atau suhu layanan dingin. Batas: Mekanisme PWHT dibahas lebih dalam pada Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan dampak jangka panjang tegangan sisa tarik las jika struktur kelak menerima beban dinamis (<em>fatigue</em>) atau suhu layanan dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tegangan sisa tarik bertumpuk langsung dengan tegangan kerja tarik (<em>mean stress effect</em>).</li>
    <li>Mengapa struktur bertegangan sisa tinggi lebih cepat mengalami retak lelah walau beban kerja kecil.</li>
    <li>Peran <em>post-weld heat treatment</em> (PWHT) dalam menurunkan tegangan sisa hingga 70–85 persen.</li>
    <li>Pentingnya pelepasan tegangan (<em>stress relief</em>) pada bejana tekan tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena tegangan sisa tarik di dekat las hampir selalu berada dekat nilai luluh, seluruh siklus beban luar baik tarik maupun tekan langsung bekerja pada tingkat tegangan rata-rata tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi pengurangan tegangan sisa: $\sigma_{\text{akhir}} = (1 - f_{\text{relief}}) \sigma_{\text{awal}}$ (PWHT tipikal memberi $f_{\text{relief}} \approx 0{,}7\text{–}0{,}85$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan sisa awal 300 MPa diturunkan sebesar 80% melalui PWHT yang benar, tegangan sisa turun menjadi hanya $60\text{ MPa}$, menaikkan drastis margin keamanan terhadap retak korosi tegangan (<em>stress corrosion cracking</em>). Latihan: apakah PWHT menurunkan <em>tegangan sisa</em> atau <em>kekuatan luluh</em> secara permanen? Jawaban: terutama merelaksasi tegangan sisa (dan sedikit melunakkan martensit lewat <em>tempering</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme PWHT dibahas lebih dalam pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke Bab 8 (<em>Preheat</em>) dan Bab 10 (<em>PWHT</em>). [Rujukan: Kou (2020), Bab 10; Easterling (1992), Bab 4]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kebutuhan PWHT pada tangki baja tebal yang menyimpan gas korosif pemicu SCC.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Dasar Metalurgis Preheat dan Post-Heating</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Dasar Metalurgis Preheat dan Post-Heating: Menjelaskan secara ilmiah mengapa memanaskan baja induk sebelum mengelas menjadi senjata paling efektif melawan retak dingin hingga Menyajikan panduan praktis jarak pengukuran suhu <em>preheat</em> dari tepi kampuh las dan kelemahan termometer inframerah pada logam mengilap.</p>
<details>
<summary><h3>A. Tiga Manfaat Metalurgis Utama Pemanasan Awal (Preheat)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Menjelaskan secara ilmiah mengapa memanaskan baja induk sebelum mengelas menjadi senjata paling efektif melawan retak dingin. Batas: Tidak membahas pemilihan jenis <em>burner</em> gas atau pemanas induksi di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ilmiah mengapa memanaskan baja induk sebelum mengelas menjadi senjata paling efektif melawan retak dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Manfaat 1: Memperlambat laju pendinginan ($t_{8/5}$ naik) sehingga menghindari martensit getas.</li>
    <li>Manfaat 2: Mengusir kelembapan permukaan dan mempercepat difusi keluarnya hidrogen ($H_D$).</li>
    <li>Manfaat 3: Menurunkan gradien suhu tajam sehingga mengurangi tegangan penyusutan lokal.</li>
    <li>Bonus: memperpanjang jendela <em>self-tempering</em> martensit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Preheat</em> adalah pemanasan merata logam induk di sekitar jalur las hingga suhu minimum tertentu ($T_0$) sesaat sebelum busur listrik dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu <em>preheat</em> tipikal baja karbon-mangan berkisar antara $50\text{–}200\text{ }^\circ\text{C}$ tergantung $CE$, ketebalan pelat, $HI$, dan level hidrogen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaikkan suhu awal pelat dari $20\text{ }^\circ\text{C}$ menjadi $150\text{ }^\circ\text{C}$ tidak hanya memperlambat pendinginan 800–500 °C hampir dua kali lipat, tetapi juga mempercepat difusi hidrogen keluar berkali-kali lipat saat baja berada di atas 100 °C. Latihan: sebutkan tiga manfaat metalurgis utama <em>preheat</em>. Jawaban: memperlambat pendinginan, mempercepat keluarnya hidrogen/mengeringkan air, dan mengurangi tegangan sisa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan jenis <em>burner</em> gas atau pemanas induksi di lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung persamaan $t_{8/5}$ Bab 1–2 dan difusi Bab 6. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 4]</p>
  <h4>Kesalahan umum</h4>
  <p>Memanaskan hanya satu titik kecil memakai obor tanpa meratakan panas di kedua sisi kampuh las.</p>
</details>
<details>
<summary><h3>B. Penentuan Suhu Preheat Berdasarkan CE, Tebal, dan Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Memperkenalkan konsep metode standar internasional (Seferian / BS EN 1011-2 / AWS D1.1) dalam menentukan suhu <em>preheat</em> minimum. Batas: Rumus Seferian bersifat ilustratif; proyek resmi wajib mengacu AWS D1.1 atau EN 1011-2 terkini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep metode standar internasional (Seferian / BS EN 1011-2 / AWS D1.1) dalam menentukan suhu <em>preheat</em> minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat variabel penentu: $CE$ (atau $P_{cm}$/CET), ketebalan gabungan ($d$), masukan panas ($HI$), dan hidrogen ($H_D$).</li>
    <li>Pengenalan rumus estimasi awal Seferian (untuk pemahaman sensitivitas variabel).</li>
    <li>Prinsip bahwa hidrogen rendah (H5) dapat memangkas kebutuhan suhu <em>preheat</em> secara signifikan.</li>
    <li>Peran kekangan sambungan tinggi dalam menambah margin suhu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu <em>preheat</em> minimum selalu merupakan fungsi naik dari ekuivalen karbon, ketebalan pelat, dan kadar hidrogen, serta fungsi turun dari masukan panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh rumus klasik Seferian (ilustrasi awal): $$T_p = 350 \sqrt{C_{\text{tot}} - 0{,}25}, \quad C_{\text{tot}} = CE_{\text{IIW}} (1 + 0{,}005\,d)$$ (suhu dalam °C, tebal $d$ dalam mm).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baja $CE_{\text{IIW}} = 0{,}42\%$ dan tebal $d = 20\text{ mm}$: $C_{\text{tot}} = 0{,}42(1 + 0{,}10) = 0{,}462$, sehingga $T_p = 350\sqrt{0{,}462 - 0{,}25} = 350 \times 0{,}460 \approx 161\text{ }^\circ\text{C}$. Latihan: hitung $T_p$ jika tebal naik menjadi $40\text{ mm}$ ($C_{\text{tot}} = 0{,}504$). Jawaban: $\approx 176\text{ }^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Seferian bersifat ilustratif; proyek resmi wajib mengacu AWS D1.1 atau EN 1011-2 terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung CE Bab 5 dan $H_D$ Bab 6.C. [Rujukan: Easterling (1992); Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu suhu <em>preheat</em> tunggal tanpa memperhatikan kenaikan ketebalan pelat atau perubahan kadar hidrogen elektrode.</p>
</details>
<details>
<summary><h3>C. Suhu Interpass dan Risiko Panas Berlebih</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Membedakan suhu <em>preheat</em> (batas <em>bawah</em> sebelum las dimulai) dengan suhu <em>interpass</em> maksimum (batas <em>atas</em> antar-lintasan las <em>multipass</em>). Batas: Tidak membahas pengaturan jeda waktu produksi bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan suhu <em>preheat</em> (batas <em>bawah</em> sebelum las dimulai) dengan suhu <em>interpass</em> maksimum (batas <em>atas</em> antar-lintasan las <em>multipass</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bahaya suhu <em>interpass</em> terlalu rendah: pendinginan kembali terlalu cepat memicu retak dingin.</li>
    <li>Bahaya suhu <em>interpass</em> terlalu tinggi: butir austenit tumbuh terlalu besar, ketangguhan impak anjlok.</li>
    <li>Batas <em>interpass</em> tipikal baja HSLA/Q&T ($150\text{–}250\text{ }^\circ\text{C}$).</li>
    <li>Pengukuran memakai <em>tempilstik</em>, termokopel kontak, atau termometer inframerah terkalibrasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengelasan multi-lapis, panas dari <em>pass</em> sebelumnya menaikkan suhu pelat; bila melampaui suhu <em>interpass</em> maksimum, juru las wajib menunggu pelat sedikit mendingin sebelum melanjutkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang operasi termal aman: $$T_{\text{preheat, min}} \le T_{\text{kerja}} \le T_{\text{interpass, maks}}$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja tahan karat austenitik, suhu <em>interpass</em> dijaga rendah (&lt;150 °C) agar tidak memicu presipitasi karbida kromium (sensitisasi) dan retak panas. Latihan: apa akibat langsung jika baja Q&T dilas pada suhu <em>interpass</em> 350 °C? Jawaban: laju pendinginan terlalu lambat sehingga terbentuk bainit atas/butir kasar dan kekuatan luluh/ketangguhan turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaturan jeda waktu produksi bengkel.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol termal Bab 1–2. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin panas pelat semakin baik bagi seluruh jenis baja tanpa membatasi suhu <em>interpass</em> maksimum.</p>
</details>
<details>
<summary><h3>D. Post-Heating (Hydrogen Bake-Out) Sebelum Pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Menjelaskan prosedur menahan suhu sambungan las pada $200\text{–}300\text{ }^\circ\text{C}$ segera setelah pengelasan selesai (sebelum turun ke suhu ruang) untuk mengeluarkan hidrogen. Batas: Bukan pengganti PWHT bila diwajibkan oleh kode bejana tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prosedur menahan suhu sambungan las pada $200\text{–}300\text{ }^\circ\text{C}$ segera setelah pengelasan selesai (sebelum turun ke suhu ruang) untuk mengeluarkan hidrogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa <em>post-heating</em> berbeda dari PWHT (suhu jauh lebih rendah, tidak mengubah struktur mikro).</li>
    <li>Percepatan drastis difusi keluarnya atom hidrogen dari HAZ.</li>
    <li>Waktu tahan tipikal: 1–2 jam tergantung ketebalan pelat.</li>
    <li>Kapan wajib: baja paduan tinggi tebal ($&gt;30\text{–}40\text{ mm}$) atau kondisi kelembapan ekstrem.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena difusivitas hidrogen naik secara eksponensial terhadap suhu, menahan sambungan panas beberapa jam pada 250 °C sebelum mendingin dapat menghilangkan hingga 80–90 persen hidrogen difusibel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengukuran laju difusi mengikuti hukum Arrhenius: $$D = D_0 \exp\left(-\frac{Q}{RT}\right)$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja tebal 50 mm yang rentan retak dingin, membungkus sambungan dengan selimut insulasi termal (<em>thermal blanket</em>) setelah <em>post-heating</em> memastikan pendinginan lambat menuju suhu ruang. Latihan: apa perbedaan tujuan utama <em>post-heating</em> (~250 °C) dibanding PWHT (~600 °C)? Jawaban: <em>post-heating</em> hanya mengusir hidrogen keluar, sedangkan PWHT juga merelaksasi tegangan sisa dan men-temper martensit.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti PWHT bila diwajibkan oleh kode bejana tekan.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti difusi hidrogen Bab 6.B. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pelat tebal baja paduan mendingin cepat ke suhu ruang dulu baru dipanaskan ulang ke 250 °C (retak bisa sudah terjadi saat dingin!).</p>
</details>
<details>
<summary><h3>E. Pengukuran Suhu Preheat yang Akurat di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Menyajikan panduan praktis jarak pengukuran suhu <em>preheat</em> dari tepi kampuh las dan kelemahan termometer inframerah pada logam mengilap. Batas: Tidak membahas kalibrasi elektronik alat ukur suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan panduan praktis jarak pengukuran suhu <em>preheat</em> dari tepi kampuh las dan kelemahan termometer inframerah pada logam mengilap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak standar pengukuran (umumnya ~75 mm dari tepi alur las menurut AWS D1.1).</li>
    <li>Alasan tidak mengukur tepat di tengah alur las (suhu semu permukaan).</li>
    <li>Kesalahan emisivitas termometer inframerah (IR) pada permukaan baja bersih/mengilap.</li>
    <li>Keunggulan <em>tempilstik</em> (krayon leleh suhu) dan termokopel kontak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuan pengukuran pada jarak ~75 mm adalah memastikan panas telah merata menembus kedalaman ketebalan logam induk (<em>soaking</em>), bukan sekadar memanaskan kulit permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebaiknya ukur dari sisi sebaliknya pelat (<em>opposite side</em>) bila tebal dan memungkinkan untuk memvalidasi panas tembus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika juru las hanya memanaskan permukaan pelat 30 mm selama 30 detik, termometer permukaan membaca 150 °C padahal bagian inti pelat masih bersuhu 30 °C sehingga pendinginan tetap berlangsung super cepat. Latihan: mengapa krayon suhu (<em>tempilstik</em>) sering lebih andal daripada <em>IR gun</em> di baja baru? Jawaban: tidak terpengaruh oleh kesalahan pengaturan emisivitas permukaan logam mengilap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi elektronik alat ukur suhu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek praktis <em>preheat</em> sebelum beralih ke retak panas Bab 9. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengarahkan <em>IR gun</em> ke baja mengilap dengan setelan emisivitas 0,95 sehingga suhu terbaca jauh lebih rendah dari kenyataan.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Pengantar Retak Panas: Solidification dan Liquation Cracking</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengantar Retak Panas: Solidification dan Liquation Cracking: Membedakan mekanisme, suhu kejadian, lokasi, dan penyebab antara retak panas (<em>hot cracking</em>) dan retak dingin (<em>cold cracking</em>) hingga Menyusun daftar periksa praktis bagi insinyur pengelasan untuk mengendalikan <em>hot cracking</em> sejak desain hingga eksekusi.</p>
<details>
<summary><h3>A. Perbedaan Mendasar Retak Panas vs Retak Dingin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Membedakan mekanisme, suhu kejadian, lokasi, dan penyebab antara retak panas (<em>hot cracking</em>) dan retak dingin (<em>cold cracking</em>). Batas: Hanya tinjauan pengantar metalurgis; bukan analisis mendalam paduan nikel/aluminium khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme, suhu kejadian, lokasi, dan penyebab antara retak panas (<em>hot cracking</em>) dan retak dingin (<em>cold cracking</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Retak panas terjadi pada suhu tinggi dekat titik lebur (<em>solidus</em>) saat logam masih sebagian cair.</li>
    <li>Retak dingin terjadi pada suhu rendah (&lt;200 °C) berjam-jam setelah pengelasan selesai.</li>
    <li>Lokasi retak panas: garis tengah logam las (<em>centerline</em>) atau PMZ (<em>liquation</em>).</li>
    <li>Penyebab utama retak panas: segregasi film cair (S, P) dan tegangan tarik penyusutan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencegahan retak panas berlawanan dengan retak dingin pada beberapa titik: <em>preheat</em> tinggi justru bisa memperparah retak panas karena memperpanjang waktu tinggal film cair dan memperbesar ukuran kolam las.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan cepat: Retak Dingin = HAZ/CGHAZ, suhu rendah, hidrogen + martensit; Retak Panas = Logam las/PMZ, suhu tinggi, film cair batas butir + regangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan pipa baja karbon ber-sulfur tinggi, retak memanjang tajam tepat di tengah manik las (<em>centerline crack</em>) yang terlihat seketika saat las mendingin adalah tanda khas <em>solidification cracking</em>, bukan retak hidrogen. Latihan: sebutkan dua perbedaan paling mencolok antara retak panas dan retak dingin. Jawaban: suhu kejadian (tinggi vs rendah) dan peran hidrogen (tidak perlu vs faktor utama).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan pengantar metalurgis; bukan analisis mendalam paduan nikel/aluminium khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kontras penting terhadap Bab 6. [Rujukan: Kou (2020), Bab 11–12; Easterling (1992), Bab 2]</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan <em>preheat</em> ekstra tinggi saat melihat <em>centerline hot crack</em> yang justru dapat memperburuk retak tersebut.</p>
</details>
<details>
<summary><h3>B. Solidification Cracking di Garis Tengah Logam Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Menjelaskan bagaimana pertemuan butir kolumnar dari kedua sisi kolam las menjebak sisa cairan kaya sulfur dan fosfor di garis tengah. Batas: Tidak membahas indeks kerentanan retak <em>Rappaz–Drezet–Gremaud</em> (RDG).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana pertemuan butir kolumnar dari kedua sisi kolam las menjebak sisa cairan kaya sulfur dan fosfor di garis tengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertumbuhan butir kolumnar ke arah pusat kolam las.</li>
    <li>Pembentukan film cair tipis bertitik lebur rendah (FeS) yang memisahkan butir padat.</li>
    <li>Peran bentuk kolam las: kolam memanjang (<em>teardrop</em>) lebih rentan dibanding kolam lonjong (<em>elliptical</em>).</li>
    <li>Pengaruh rasio kedalaman terhadap lebar manik las (<em>depth-to-width ratio</em> tinggi rentan retak!).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika tegangan penyusutan melintang menarik butir kolumnar yang masih dilapisi film cair FeS di tengah, batas butir langsung terbuka menjadi retak memanjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis bentuk manik las aman: rasio $D/W$ (kedalaman/lebar) diupayakan tidak terlalu tinggi dan hindari penampang cekung (<em>concave</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada las sudut <em>root pass</em> dengan kecepatan jalan sangat tinggi dan penetrasi dalam sempit ($D/W &gt; 1{,}5$), cairan sisa terjebak di tengah sehingga mudah terbelah saat mendingin. Latihan: bagaimana cara mengubah profil <em>teardrop</em> yang rawan retak menjadi lebih aman? Jawaban: kurangi kecepatan jalan las atau sedikit perlebar manik las.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks kerentanan retak <em>Rappaz–Drezet–Gremaud</em> (RDG).</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pengendalian rasio Mn/S pada Bab 5.D. [Rujukan: Kou (2020), Bab 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kecepatan jalan las ekstrem tinggi pada arus besar demi produktivitas sehingga terbentuk retak garis tengah.</p>
</details>
<details>
<summary><h3>C. Liquation Cracking pada PMZ di Tepi HAZ</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Menjelaskan bagaimana peleburan ulang film batas butir di zona <em>Partially Melted Zone</em> (PMZ) tepat di luar garis fusi memicu retak mikro. Batas: Hanya mencakup mekanisme pengantar umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana peleburan ulang film batas butir di zona <em>Partially Melted Zone</em> (PMZ) tepat di luar garis fusi memicu retak mikro.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan dari <em>solidification cracking</em>: terjadi di logam induk padat yang mencair sebagian.</li>
    <li>Peleburan konstituen titik lebur rendah (sulfida, fosfida, atau karbida Nb/Ti).</li>
    <li>Bentuk retak pendek dan tegak lurus terhadap garis fusi.</li>
    <li>Pencegahan: menekan masukan panas ($HI$) dan memilih baja rendah pengotor (S, P).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin lebar rentang suhu antara <em>solidus</em> lokal batas butir dan <em>solidus</em> matriks, semakin lama batas butir berwujud cair sementara logam di dekatnya sudah menyusut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Upaya mitigasi: minimalkan $HI$, jaga kecepatan jalan terkendali, dan tekan kadar S serta P pada baja induk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada baja tahan karat austenitik dan paduan nikel tertentu, retak mikro di PMZ sering hanya terdeteksi melalui uji metalografi potongan melintang atau <em>dye penetrant</em> sangat peka. Latihan: di mana lokasi <em>liquation cracking</em>? Jawaban: di zona PMZ (<em>Partially Melted Zone</em>) pada sisi HAZ tepat di sebelah batas fusi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup mekanisme pengantar umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pengenalan PMZ pada Subbab 3.E. [Rujukan: Kou (2020), Bab 12]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan semua retak di tepi las sebagai <em>toe crack</em> akibat hidrogen tanpa memeriksa struktur mikro batas butir.</p>
</details>
<details>
<summary><h3>D. Peran Ferit Delta pada Baja Tahan Karat Austenitik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Menjelaskan mengapa pengelasan baja tahan karat austenitik (misal 304/316) sengaja diatur menghasilkan 3–8% ferit delta ($\delta$) untuk mencegah retak panas. Batas: Tidak menyajikan grafik diagram WRC-1992 lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pengelasan baja tahan karat austenitik (misal 304/316) sengaja diatur menghasilkan 3–8% ferit delta ($\delta$) untuk mencegah retak panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solidifikasi austenitik murni (mode A) sangat rentan retak panas akibat kelarutan S/P rendah.</li>
    <li>Ferit delta memiliki kelarutan S dan P jauh lebih tinggi dibanding austenit.</li>
    <li>Penggunaan diagram Schaeffler / DeLong / WRC-1992 untuk memprediksi kadar ferit (<em>Ferrite Number</em>, FN).</li>
    <li>Batas atas ferit: tidak terlalu tinggi agar tidak berubah menjadi fasa sigma getas pada suhu tinggi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran sedikit ferit delta (sekitar 4–10 FN) memutus film cair pengotor di batas butir sehingga secara dramatis menghilangkan risiko <em>solidification cracking</em> pada baja tahan karat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus sederhana ekuivalen kromium dan nikel (diagram Schaeffler): $\text{Cr}_{\text{eq}}$ dan $\text{Ni}_{\text{eq}}$ menentukan rasio ferit/austenit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengelas baja 304L, pemakaian kawat pengisi ER308L yang dirancang menghasilkan 5–8 FN menjaga sambungan bebas retak panas sekaligus mempertahankan ketahanan korosi. Latihan: mengapa kandungan ferit delta yang terlalu tinggi (>15–20%) dihindari pada layanan suhu 600–800 °C? Jawaban: karena ferit delta dapat bertransformasi menjadi fasa sigma yang sangat getas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan grafik diagram WRC-1992 lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik penerapan metalurgi pengendalian retak panas. [Rujukan: Kou (2020), Bab 9 & 11]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kawat pengisi austenitik murni tanpa ferit (FN = 0) untuk aplikasi struktur biasa sehingga memicu retak panas.</p>
</details>
<details>
<summary><h3>E. Ringkasan Cara Mencegah Retak Panas Secara Praktis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Menyusun daftar periksa praktis bagi insinyur pengelasan untuk mengendalikan <em>hot cracking</em> sejak desain hingga eksekusi. Batas: Menutup pengantar retak panas sebelum masuk ke PWHT Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa praktis bagi insinyur pengelasan untuk mengendalikan <em>hot cracking</em> sejak desain hingga eksekusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kontrol kimia: pilih baja rendah S dan P dengan rasio Mn/S memadai.</li>
    <li>Kontrol geometri: hindari profil las terlalu dalam dan sempit ($D/W$ besar) atau cekung.</li>
    <li>Kontrol <em>crater</em>: isi kawah akhir las (<em>crater fill</em>) agar bebas <em>crater crack</em>.</li>
    <li>Kontrol <em>weld metal</em>: gunakan kawat pengisi sesuai (misal rendah karbon atau FN terkendali pada stainless).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak <em>solidification crack</em> kecil bermula sebagai <em>crater crack</em> berbentuk bintang di titik akhir lintasan las ketika busur dimatikan mendadak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penghentian busur: kurangi arus perlahan (<em>slope-down</em>) dan tambahkan sedikit logam pengisi untuk mengisi kawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan menjaga rasio Mn/S &gt; 30–50 pada baja karbon dan memastikan tidak ada kawah cekung di ujung las, sebagian besar risiko retak panas dapat dicegah. Latihan: apa yang terjadi jika juru las langsung mengangkat elektrode sehingga meninggalkan kawah dalam di ujung manik? Jawaban: penyusutan akhir di tengah kawah memicu <em>crater crack</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pengantar retak panas sebelum masuk ke PWHT Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi pencegahan cacat Bab 8. [Rujukan: Kou (2020), Bab 11–12]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>crater crack</em> kecil karena mengira berada di ujung manik las dan tidak penting.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Dasar Metalurgis PWHT dan Temper Bead Welding</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Dasar Metalurgis PWHT dan Temper Bead Welding: Menjelaskan bagaimana <em>Post-Weld Heat Treatment</em> (PWHT) pada suhu subkritis ($550\text{–}680\text{ }^\circ\text{C}$) memulihkan sifat mekanik sambungan las hingga Menyusun matriks keputusan ringkas bagi insinyur untuk menentukan kombinasi perlakuan termal paling tepat sesuai jenis baja dan ketebalan.</p>
<details>
<summary><h3>A. Dua Tujuan Utama PWHT: Relaksasi Tegangan dan Tempering</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Menjelaskan bagaimana <em>Post-Weld Heat Treatment</em> (PWHT) pada suhu subkritis ($550\text{–}680\text{ }^\circ\text{C}$) memulihkan sifat mekanik sambungan las. Batas: Tidak membahas kurva pemanasan/pendinginan per kode ASME VIII Div. 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana <em>Post-Weld Heat Treatment</em> (PWHT) pada suhu subkritis ($550\text{–}680\text{ }^\circ\text{C}$) memulihkan sifat mekanik sambungan las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relaksasi tegangan sisa: pada suhu tinggi, kekuatan luluh turun sehingga tegangan elastis berubah menjadi deformasi mikro plastis.</li>
    <li><em>Tempering</em> martensit/bainit keras di HAZ: mengubah kisi BCT getas menjadi ferit + karbida bulat yang lebih ulet.</li>
    <li>Penurunan kekerasan puncak HAZ ke batas aman layanan korosif (misal $\le 248\text{ HV}$ untuk layanan asam NACE).</li>
    <li>Dampak penurunan kecil kekuatan tarik logam induk jika ditahan terlalu lama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PWHT dilakukan di bawah suhu $A_{c1}$ agar tidak memicu transformasi ulang ke austenit, melainkan memberi energi termal bagi dislokasi dan atom karbon untuk melepas tegangan serta melunakkan martensit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan waktu tahan (<em>soaking time</em>) umum kode ASME: sekitar 1 jam per 25 mm (1 inci) ketebalan pelat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana tekan baja karbon-mangan setebal 50 mm umumnya dipanaskan lambat menuju $\approx 600\text{–}620\text{ }^\circ\text{C}$, ditahan selama 2 jam, lalu didinginkan lambat terkendali hingga di bawah $300\text{ }^\circ\text{C}$. Latihan: mengapa suhu PWHT harus tetap di bawah $A_{c1}$ ($\approx 727\text{ }^\circ\text{C}$)? Jawaban: agar baja tidak kembali membentuk austenit yang bisa berubah menjadi martensit baru saat dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva pemanasan/pendinginan per kode ASME VIII Div. 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tegangan sisa Bab 7.E dan kekerasan HAZ Bab 2.E. [Rujukan: Kou (2020), Bab 10; Easterling (1992), Bab 4]</p>
  <h4>Kesalahan umum</h4>
  <p>Memanaskan PWHT melampaui suhu <em>tempering</em> pabrik pada baja Q&T sehingga kekuatan luluh struktur anjlok di bawah batas desain.</p>
</details>
<details>
<summary><h3>B. Risiko Penggetasan Temper (Temper Embrittlement) Saat PWHT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Memperingatkan dua efek samping negatif yang dapat muncul jika PWHT dilakukan pada rentang suhu atau baja paduan yang kurang tepat. Batas: Tidak menurunkan parameter indeks Bruscato ($J$-factor) lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan dua efek samping negatif yang dapat muncul jika PWHT dilakukan pada rentang suhu atau baja paduan yang kurang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Temper embrittlement</em>: penggetasan baja Cr-Mo akibat segregasi pengotor (P, Sn, Sb, As) di batas butir pada 375–575 °C.</li>
    <li><em>Reheat cracking</em> (<em>stress-relief cracking</em>): retak batas butir di CGHAZ saat dipanaskan PWHT pada baja mengandung Cr, Mo, V, Nb.</li>
    <li>Penyebab: butir dalam mengeras oleh presipitasi karbida sementara batas butir melemah.</li>
    <li>Pencegahan: laju pemanasan cepat melewati rentang kritis, profil las halus, dan baja bersih pengotor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak semua baja bereaksi baik terhadap PWHT; pada baja paduan Cr-Mo-V, <em>reheat cracking</em> dapat terbuka tepat di saat struktur sedang dipanaskan untuk <em>menghilangkan</em> tegangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kepekaan <em>reheat cracking</em> sering dievaluasi melalui komposisi unsur Cr, Mo, V dan kadar pengotor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan bejana tekan baja 2,25Cr-1Mo, pendinginan terlalu lambat melewati rentang 550–400 °C dapat memicu <em>temper embrittlement</em> yang menaikkan suhu transisi ulet-getas (DBTT). Latihan: sebutkan satu cara menekan risiko <em>reheat cracking</em> di geometri las. Jawaban: menggerinda halus sudut <em>weld toe</em> untuk menurunkan konsentrasi tegangan saat pemanasan PWHT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan parameter indeks Bruscato ($J$-factor) lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batas aman PWHT. [Rujukan: Easterling (1992), Bab 4; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap PWHT selalu memperbaiki sifat seluruh jenis baja paduan tanpa memeriksa risiko <em>reheat cracking</em>.</p>
</details>
<details>
<summary><h3>C. Teknik Temper Bead Welding sebagai Alternatif PWHT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Memperkenalkan teknik pengelasan berlapis terkendali (<em>temper bead</em>) yang memakai panas lapisan las kedua untuk men-temper HAZ lapisan pertama. Batas: Tidak membahas kualifikasi prosedur <em>temper bead</em> ASME IX QW-290.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan teknik pengelasan berlapis terkendali (<em>temper bead</em>) yang memakai panas lapisan las kedua untuk men-temper HAZ lapisan pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Digunakan saat PWHT tungku tidak mungkin dilakukan (misalnya perbaikan pipa terpasang di lapangan).</li>
    <li>Lapisan pertama (<em>buttering</em>) menghasilkan HAZ keras namun berpola konsisten.</li>
    <li>Lapisan kedua diletakkan tepat dengan masukan panas terkontrol sehingga suhu puncaknya berada di bawah $A_{c1}$ lapisan pertama (SCHAZ).</li>
    <li>Hasil: kekerasan puncak CGHAZ lapisan pertama turun signifikan tanpa tungku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan merancang rasio masukan panas antar-lapisan secara presisi, panas dari lapisan pengisi atas secara sengaja bertindak sebagai 'PWHT lokal' bagi HAZ di bawahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan kunci: lapisan 1 (kontrol ketat $HI_1$) $\rightarrow$ lapisan 2 (setel $HI_2$ sedikit lebih besar agar puncak panas jatuh di ~600–650 °C pada CGHAZ lapisan 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan retakan pada casing turbin uap tua sering memakai metode <em>half-bead</em> atau <em>temper bead</em> sehingga komponen tidak perlu dibongkar total ke tungku raksasa. Latihan: di rentang suhu mana puncak panas lapisan kedua harus menyentuh CGHAZ lapisan pertama agar terjadi <em>tempering</em> tanpa membentuk austenit baru? Jawaban: di kisaran subkritis (~550–680 °C, di bawah $A_{c1}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kualifikasi prosedur <em>temper bead</em> ASME IX QW-290.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali konsep pemanasan ulang Bab 3.B dan 3.D. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan <em>temper bead</em> secara bebas tanpa mengendalikan ketat jarak tumpang tindih dan masukan panas antar-lapis.</p>
</details>
<details>
<summary><h3>D. Pendinginan Lambat Pasca-Las dan Pencegahan Kejutan Termal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Menjelaskan peran laju pemanasan dan pendinginan terkendali selama PWHT maupun pasca-las guna menghindari distorsi ulang dan tegangan termal baru. Batas: Hanya mencakup prinsip umum tanpa merancang tungku listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran laju pemanasan dan pendinginan terkendali selama PWHT maupun pasca-las guna menghindari distorsi ulang dan tegangan termal baru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan laju pemanasan dan pendinginan untuk pelat tebal (makin tebal, makin lambat).</li>
    <li>Mengapa pemanasan tidak merata (satu sisi panas, satu sisi dingin) menciptakan tegangan sisa baru.</li>
    <li>Pemakaian insulasi <em>ceramic fiber blanket</em> untuk pendinginan bertahap.</li>
    <li>Batas suhu aman membuka selimut insulasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien suhu tajam saat pendinginan cepat pasca-PWHT dapat memicu kembali tegangan sisa tarik yang justru membatalkan manfaat <em>stress relief</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju pemanasan/pendinginan tipikal kode bejana tekan: $\dot{T} \le \frac{220}{d/25}\text{ }^\circ\text{C/jam}$ (untuk $d &gt; 25\text{ mm}$, makin tebal makin lambat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pelat tebal $d = 50\text{ mm}$, laju pendinginan terkendali yang diizinkan hanya sekitar $110\text{ }^\circ\text{C/jam}$ hingga suhu mencapai $300\text{–}400\text{ }^\circ\text{C}$. Latihan: mengapa PWHT lokal hanya pada satu pita sempit pipa bisa melengkungkan pipa? Jawaban: perbedaan muai termal antara pita panas dan bagian pipa dingin di sekitarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup prinsip umum tanpa merancang tungku listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek pengendalian termal Bab 8–10. [Rujukan: Kou (2020), Bab 10]</p>
  <h4>Kesalahan umum</h4>
  <p>Membuka pintu tungku PWHT saat suhu masih 550 °C untuk mempercepat jadwal produksi.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pemilihan Strategi: Tanpa Preheat vs Preheat vs PWHT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Menyusun matriks keputusan ringkas bagi insinyur untuk menentukan kombinasi perlakuan termal paling tepat sesuai jenis baja dan ketebalan. Batas: Tidak menggantikan persyaratan wajib dokumen WPS/PQR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks keputusan ringkas bagi insinyur untuk menentukan kombinasi perlakuan termal paling tepat sesuai jenis baja dan ketebalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baja karbon rendah tipis ($CE &lt; 0{,}38, d &lt; 20\text{ mm}$): umumnya cukup tanpa <em>preheat</em> dengan kontrol kebersihan.</li>
    <li>Baja sedang/tebal ($CE = 0{,}40\text{–}0{,}45$ atau $d &gt; 25\text{ mm}$): elektrode <em>low-hydrogen</em> + <em>preheat</em>.</li>
    <li>Baja paduan kuat / layanan asam / bejana tekan tebal: <em>low-hydrogen</em> + <em>preheat</em> + <em>post-heat</em> + PWHT.</li>
    <li>Evaluasi biaya dan keandalan sebelum produksi massal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan perlakuan termal tidak boleh didasarkan pada kebiasaan bengkel, melainkan berdasarkan sifat kimia baja ($CE$), ketebalan, kadar hidrogen, dan syarat layanan kode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip eskalasi proteksi: bersihkan kampuh -> pakai H5 -> atur $HI$ -> tambah <em>preheat</em> -> tambah <em>post-heating</em> -> lakukan PWHT bila disyaratkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penerapan berjenjang ini menjaga biaya fabrikasi tetap efisien tanpa mengambil risiko retak dingin yang merugikan jauh lebih besar di lapangan. Latihan: sebutkan syarat utama kapan <em>temper bead</em> dipertimbangkan menggantikan PWHT. Jawaban: saat komponen besar/terpasang tidak memungkinkan dimasukkan ke tungku atau dipanaskan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan persyaratan wajib dokumen WPS/PQR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani teori perlakuan termal menuju pengujian Bab 11. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan PWHT penuh untuk semua baja karbon tipis tanpa dasar kode, atau sebaliknya mengabaikan PWHT pada bejana tebal bertekanan.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Pengujian Kekerasan, Metalografi, dan Deteksi Retak</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengujian Kekerasan, Metalografi, dan Deteksi Retak: Mengajarkan cara memetakan profil kekerasan Vickers melintasi logam induk, HAZ, garis fusi, dan logam las untuk menilai keberhasilan kontrol termal hingga Menjelaskan pemilihan metode <em>Non-Destructive Testing</em> (NDT) serta alasan teknis masa tunggu 24–48 jam pasca-las pada baja rawan retak hidrogen.</p>
<details>
<summary><h3>A. Uji Kekerasan Melintang (Hardness Traverse HV10)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Mengajarkan cara memetakan profil kekerasan Vickers melintasi logam induk, HAZ, garis fusi, dan logam las untuk menilai keberhasilan kontrol termal. Batas: Tidak membahas prosedur pengujian mikro-Vickers HV0.1 pada pulau M-A tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan cara memetakan profil kekerasan Vickers melintasi logam induk, HAZ, garis fusi, dan logam las untuk menilai keberhasilan kontrol termal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola jalur lekukan (<em>traverse</em>): BM -> HAZ -> WM -> HAZ -> BM (jarak 1–2 mm di bawah permukaan atas dan akar).</li>
    <li>Pemilihan beban Vickers HV10 (umum) atau HV5 untuk resolusi lebih rapat di CGHAZ sempit.</li>
    <li>Batas penerimaan industri: $\le 350\text{ HV}$ (baja karbon umum), $\le 248\text{ HV}$ (layanan asam $H_2S$ NACE).</li>
    <li>Interpretasi lonjakan tajam kekerasan tepat di samping garis fusi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kekerasan melintang merupakan pemeriksaan paling objektif pada kualifikasi prosedur las (PQR) untuk membuktikan apakah laju pendinginan $t_{8/5}$ telah cukup lambat mencegah martensit rapuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai kekerasan puncak umumnya muncul di CGHAZ sisi atas (<em>cap</em>) atau sisi akar (<em>root</em>) yang mendingin paling cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil HV10 menunjukkan 390 HV tepat di CGHAZ las <em>root pass</em> pada baja karbon-mangan, prosedur harus direvisi dengan menaikkan <em>preheat</em> atau <em>heat input</em>. Latihan: mengapa uji kekerasan Rockwell C (HRC) kurang cocok dibanding Vickers (HV10) untuk memetakan HAZ sempit? Jawaban: ukuran indentasi HRC terlalu besar sehingga menumpuk beberapa zona HAZ sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian mikro-Vickers HV0.1 pada pulau M-A tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi perhitungan kekerasan puncak Bab 2.E. [Rujukan: Kou (2020), Bab 16; Callister & Rethwisch (2018), Bab 6]</p>
  <h4>Kesalahan umum</h4>
  <p>Meletakkan titik uji kekerasan terlalu jauh dari garis fusi sehingga puncak kekerasan CGHAZ terlewat.</p>
</details>
<details>
<summary><h3>B. Metalografi Makro dan Mikro Sambungan Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Memperkenalkan teknik pemotongan, pemolesan, dan etsa (<em>etching</em>) kimia untuk melihat batas HAZ, penetrasi, cacat retak, dan mikrostruktur baja. Batas: Tidak membahas protokol keselamatan penanganan asam etsa laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan teknik pemotongan, pemolesan, dan etsa (<em>etching</em>) kimia untuk melihat batas HAZ, penetrasi, cacat retak, dan mikrostruktur baja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji makro-etsa (misal larutan Nital 5–10% atau amonium persulfat) untuk melihat geometri kampuh dan lebar HAZ.</li>
    <li>Uji mikro-etsa (Nital 2%) di bawah mikroskop optik (100x–500x) untuk membedakan ferit, bainit, dan martensit.</li>
    <li>Cara mengidentifikasi <em>underbead crack</em> dan <em>liquation crack</em> secara visual di potongan melintang.</li>
    <li>Dokumentasi lebar HAZ dan pola pertumbuhan butir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Etsa makro menampakkan batas fusi dan lebar HAZ secara jelas karena zona yang berbeda struktur mikro bereaksi dengan laju berbeda terhadap larutan asam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahap persiapan: potong melintang -> <em>mounting</em> -> amplas bertahap (#120–#1200) -> poles cermin -> etsa singkat -> amati mikroskop.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada potongan makro pelat baja tebal yang dilas tanpa <em>preheat</em>, sering terlihat garis tipis mengilap tajam di tepi HAZ (pita martensit tak ter-temper) yang mudah dikonfirmasi lewat HV10 dan mikroskop optik. Latihan: larutan etsa apa yang paling umum digunakan untuk baja karbon-mangan? Jawaban: larutan Nital (asam nitrat encer dalam etanol).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol keselamatan penanganan asam etsa laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori sub-zona Bab 3 dengan pengamatan nyata. [Rujukan: Callister & Rethwisch (2018), Bab 4; Kou (2020)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengamati sampel yang belum dipoles bersih atau terlalu lama dietsa (<em>over-etched</em>) sehingga struktur mikro tampak kabur gosong.</p>
</details>
<details>
<summary><h3>C. Uji Ketangguhan Impak Charpy V-Notch pada HAZ</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Menjelaskan tantangan menempatkan takik V tepat di zona garis fusi/CGHAZ serta cara menafsirkan energi serap impak (Joule) pada suhu dingin. Batas: Tidak membahas uji CTOD (<em>Crack Tip Opening Displacement</em>) mekanika patah rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan tantangan menempatkan takik V tepat di zona garis fusi/CGHAZ serta cara menafsirkan energi serap impak (Joule) pada suhu dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi takik standar: logam las (WM), garis fusi (FL), FL+2 mm, dan FL+5 mm.</li>
    <li>Evaluasi suhu transisi ulet-getas (<em>DBTT</em>) pada baja struktural.</li>
    <li>Mengapa hasil uji Charpy di HAZ sering sangat bervariasi (<em>scatter</em>) akibat lebar CGHAZ sempit.</li>
    <li>Kaitan langsung energi serap rendah dengan adanya pulau M-A atau butir kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempatan takik V yang meleset hanya 1 mm dari garis fusi dapat melewati pita sempit CGHAZ dan memberi angka ketangguhan yang tampak tinggi secara semu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hasil Charpy umumnya dirata-ratakan dari tiga spesimen uji pada lokasi dan suhu pengujian yang identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ketiga spesimen FL+2 mm menghasilkan energi 90 J, 85 J, dan <strong>18 J</strong>, nilai rendah tunggal tersebut menandakan ujung takik kemungkinan tepat mengenai kantong <em>Local Brittle Zone</em> (ICCGHAZ) yang rapuh. Latihan: mengapa pengujian Charpy di suhu $-20\text{ }^\circ\text{C}$ lebih ketat daripada suhu ruang $+25\text{ }^\circ\text{C}$? Jawaban: pada suhu dingin, baja BCC makin mendekati daerah transisi patah getas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji CTOD (<em>Crack Tip Opening Displacement</em>) mekanika patah rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman ketangguhan CGHAZ dan ICHAZ Bab 3. [Rujukan: Callister & Rethwisch (2018), Bab 8; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji Charpy di tengah logam las dan mengasumsikan ketangguhan HAZ pasti sama baiknya.</p>
</details>
<details>
<summary><h3>D. Uji Retak Terstandar: Tekken (Y-Groove) dan CTS</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Memperkenalkan dua metode uji laboratorium untuk mengevaluasi kerentanan retak dingin suatu kombinasi baja, elektrode, dan suhu <em>preheat</em>. Batas: Tidak menyajikan dimensi gambar kerja standar JIS Z 3158.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan dua metode uji laboratorium untuk mengevaluasi kerentanan retak dingin suatu kombinasi baja, elektrode, dan suhu <em>preheat</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji <em>Tekken</em> (kampuh Y miring): sangat ketat untuk mengevaluasi <em>root crack</em> pada kekangan tinggi.</li>
    <li>Uji <em>CTS</em> (<em>Controlled Thermal Severity</em>): menguji pengaruh ketebalan dan <em>heat sink</em> pelat.</li>
    <li>Pemeriksaan retak setelah masa tunggu minimal 24–48 jam.</li>
    <li>Penggunaan hasil uji untuk menetapkan suhu <em>preheat</em> aman tanpa retak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji <em>Tekken</em> sengaja menciptakan takik akar tajam dan kekangan penuh sehingga suhu <em>preheat</em> yang lolos uji ini memiliki margin keamanan sangat tinggi untuk produksi nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria kelulusan <em>Tekken</em>: tidak ada retak penampang maupun permukaan setelah ditahan 48 jam pada suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan mengulang uji <em>Tekken</em> pada suhu $25, 75, 125,$ dan $175\text{ }^\circ\text{C}$, laboratorium dapat menemukan suhu <em>preheat</em> minimum tempat persentase retak turun menjadi 0 persen. Latihan: mengapa spesimen uji <em>Tekken</em> baru boleh dipotong diperiksa setelah 48 jam? Jawaban: untuk memberi waktu bagi mekanisme <em>delayed hydrogen cracking</em> berkembang bila memang rentan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan dimensi gambar kerja standar JIS Z 3158.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan secara eksperimental teori Bab 6–8. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa spesimen uji <em>Tekken</em> tepat 5 menit setelah las dingin lalu meloloskannya.</p>
</details>
<details>
<summary><h3>E. Strategi NDT Tertunda untuk Deteksi Retak Dingin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Menjelaskan pemilihan metode <em>Non-Destructive Testing</em> (NDT) serta alasan teknis masa tunggu 24–48 jam pasca-las pada baja rawan retak hidrogen. Batas: Tidak membahas kriteria penerimaan panjang cacat standar ASME/AWS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pemilihan metode <em>Non-Destructive Testing</em> (NDT) serta alasan teknis masa tunggu 24–48 jam pasca-las pada baja rawan retak hidrogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inspeksi visual (VT) dan <em>penetrant</em> (PT): hanya cacat terbuka ke permukaan.</li>
    <li><em>Magnetic Particle Testing</em> (MT): sangat sensitif untuk <em>toe crack</em> permukaan/dekat permukaan.</li>
    <li><em>Ultrasonic Testing</em> (UT) dan Radiografi (RT): wajib untuk mendeteksi <em>underbead crack</em> internal.</li>
    <li>Kapan inspeksi tertunda 24–48 jam diwajibkan oleh kode (misal baja $&gt;690\text{ MPa}$ atau pelat tebal).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menyelaraskan jenis cacat terduga dengan metode NDT yang tepat memastikan retak tersembunyi di bawah manik las tidak lolos ke tahap operasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan verifikasi: VT saat dingin awal -> MT/PT + UT setelah masa tunggu 24–48 jam (atau pasca-PWHT bila berlaku).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika retak dingin berbentuk tipis sejajar permukaan bawah las, gelombang sudut <em>Ultrasonic Testing</em> (UT) sering jauh lebih efektif mendeteksinya dibandingkan sinar-X radiografi (RT). Latihan: mengapa RT kurang peka terhadap retak tipis yang tidak sejajar arah sinar? Jawaban: berkas sinar-X tidak melihat perbedaan ketebalan material yang signifikan bila celah retak tegak lurus arah tembak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria penerimaan panjang cacat standar ASME/AWS.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek verifikasi sebelum studi kasus Bab 12. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan hanya PT untuk memeriksa sambungan baja paduan tebal ber-risiko <em>underbead crack</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Studi Kasus Baja Karbon, Baja HSLA, dan Baja Q&T</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus Baja Karbon, Baja HSLA, dan Baja Q&T: Menganalisis perbedaan perilaku HAZ antara baja karbon rendah ($C &lt; 0{,}20\%$) yang mudah dilas dan baja karbon sedang ($C = 0{,}30\text{–}0{,}50\%$) yang sangat rentan retak dingin hingga Menyusun panduan cepat yang membandingkan fokus risiko utama antara baja karbon rendah, karbon sedang, TMCP/HSLA, Q&T, dan Cr-Mo.</p>
<details>
<summary><h3>A. Pengelasan Baja Karbon Rendah dan Sedang</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Menganalisis perbedaan perilaku HAZ antara baja karbon rendah ($C &lt; 0{,}20\%$) yang mudah dilas dan baja karbon sedang ($C = 0{,}30\text{–}0{,}50\%$) yang sangat rentan retak dingin. Batas: Tidak membahas pengelasan baja karbon tinggi perkakas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perbedaan perilaku HAZ antara baja karbon rendah ($C &lt; 0{,}20\%$) yang mudah dilas dan baja karbon sedang ($C = 0{,}30\text{–}0{,}50\%$) yang sangat rentan retak dingin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baja karbon rendah struktural (misal SS400/A36): umumnya aman dilas tanpa <em>preheat</em> pada ketebalan tipis.</li>
    <li>Baja karbon sedang (misal AISI 1045): potensi kekerasan martensit &gt;550 HV jika mendingin cepat.</li>
    <li>Strategi wajib baja karbon sedang: <em>low-hydrogen</em>, <em>preheat</em> tinggi ($200\text{–}300\text{ }^\circ\text{C}$), pendinginan lambat.</li>
    <li>Kapan pemilihan kawat pengisi lebih lunak (<em>undermatching</em>) membantu menekan tegangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan kadar karbon dari 0,15% ke 0,45% menggeser posisi kurva CCT ke kanan sekaligus menurunkan suhu $M_s$ sehingga risiko martensit getas naik tajam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan $CE_{\text{IIW}}$ tipikal: baja A36 (~0,30–0,35%) vs AISI 1045 (~0,55–0,60%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengelas poros baja AISI 1045 berdiameter besar tanpa <em>preheat</em> hampir pasti memicu retak dingin melingkar di HAZ segera setelah dingin. Latihan: berapa perkiraan suhu $M_s$ baja $C=0{,}45\%, \text{Mn}=0{,}75\%$ (rumus Andrews)? Jawaban: $539 - 423(0{,}45) - 30{,}4(0{,}75) \approx 326\text{ }^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengelasan baja karbon tinggi perkakas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung rumus CE Bab 5 dan <em>preheat</em> Bab 8. [Rujukan: Kou (2020), Bab 16; Callister & Rethwisch (2018)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua baja non-stainless dapat dilas dengan elektrode E6013 tanpa <em>preheat</em>.</p>
</details>
<details>
<summary><h3>B. Baja HSLA dan Baja TMCP untuk Pipa Migas & Kapal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Menjelaskan keunggulan baja <em>High-Strength Low-Alloy</em> (HSLA) dan <em>Thermo-Mechanically Controlled Processed</em> (TMCP) yang kuat tetapi tetap mudah dilas. Batas: Tidak membahas teknik pengelasan <em>automatic pipeline</em> PGMAW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan baja <em>High-Strength Low-Alloy</em> (HSLA) dan <em>Thermo-Mechanically Controlled Processed</em> (TMCP) yang kuat tetapi tetap mudah dilas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan diperoleh dari penghalusan butir dan mikro-paduan (Nb, V, Ti), bukan dari karbon tinggi.</li>
    <li>Nilai $P_{cm}$ sangat rendah (~0,15–0,20%) memungkinkan pengelasan dengan <em>preheat</em> minimal.</li>
    <li>Risiko khusus pada $HI$ terlalu tinggi: pertumbuhan butir dan hilangnya ketangguhan TMCP.</li>
    <li>Kewajiban membatasi masukan panas maksimum (<em>maximum heat input</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baja TMCP modern, batas masalah pengelasan bergeser: ketakutan utama bukan lagi pengerasan martensit di pendinginan cepat, melainkan pelunakan dan pengasaran butir bila $HI$ terlalu besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rentang aman $HI$ tipikal baja TMCP laut: dijaga di kisaran 0,8–3,5 kJ/mm sesuai kualifikasi PQR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baja pipa API 5L X70 ber-$C = 0{,}07\%$ mampu mencapai kekuatan luluh 485 MPa tanpa perlu <em>preheat</em> 200 °C seperti baja karbon tua berkekuatan sama. Latihan: mengapa masukan panas berlebih merusak keunggulan baja TMCP? Jawaban: menghilangkan struktur butir superhalus hasil pengerolan terkendali pabrik di zona HAZ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengelasan <em>automatic pipeline</em> PGMAW.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>Zener pinning</em> TiN Bab 4.A dengan industri migas. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>heat input</em> setinggi mungkin selalu aman pada baja pipa kekuatan tinggi modern.</p>
</details>
<details>
<summary><h3>C. Baja Quenched & Tempered (Q&T) seperti A514 / S690Q</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Menguraikan jendela operasi termal sangat sempit (<em>narrow heat input window</em>) pada pengelasan baja kekuatan tinggi Q&T. Batas: Tidak menyajikan rincian prosedur WPS baja militer/armour.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan jendela operasi termal sangat sempit (<em>narrow heat input window</em>) pada pengelasan baja kekuatan tinggi Q&T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko pendinginan terlalu cepat ($HI$ rendah): retak hidrogen martensitik ekstrem.</li>
    <li>Risiko pendinginan terlalu lambat ($HI$ / <em>interpass</em> tinggi): pelunakan zona SCHAZ dan turunnya ketangguhan.</li>
    <li>Kewajiban memakai elektrode <em>ultra-low hydrogen</em> (H4/H5) yang dijaga kering.</li>
    <li>Batas ketat suhu <em>preheat</em> minimum dan <em>interpass</em> maksimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baja Q&T menuntut disiplin termal dua arah sekaligus: tidak boleh terlalu cepat dingin (retak dingin) dan tidak boleh terlalu lama panas (kehilangan kekuatan luluh pabrik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh jendela $t_{8/5}$ tipikal baja S690Q: sering dibatasi sekitar $t_{8/5} \approx 8\text{–}20\text{ s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika juru las mengelas baja S690Q tanpa mengontrol <em>interpass</em> hingga pelat mencapai 350 °C, bagian HAZ dapat kehilangan kekuatan tarik 10–20 persen di bawah spesifikasi desain crane/jembatan. Latihan: sebutkan dua bahaya berlawanan bila $HI$ pada baja Q&T terlalu kecil vs terlalu besar. Jawaban: terlalu kecil memicu retak dingin; terlalu besar memicu pelunakan HAZ dan turunnya ketangguhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan rincian prosedur WPS baja militer/armour.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep SCHAZ Bab 3.D dan <em>interpass</em> Bab 8.C. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Menjalankan PWHT pada baja Q&T di atas suhu <em>temper</em> pabrik aslinya.</p>
</details>
<details>
<summary><h3>D. Baja Paduan Cr-Mo untuk Suhu Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Mempelajari tantangan <em>air-hardening</em> pada baja 1,25Cr-0,5Mo dan 2,25Cr-1Mo di kilang minyak dan pembangkit listrik. Batas: Tidak membahas <em>creep</em> jangka panjang di atas 500 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mempelajari tantangan <em>air-hardening</em> pada baja 1,25Cr-0,5Mo dan 2,25Cr-1Mo di kilang minyak dan pembangkit listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemampuan mengeras di udara terbuka (<em>air hardening</em>): membentuk martensit keras bahkan saat pendinginan lambat.</li>
    <li>Kewajiban <em>preheat</em> tinggi ($150\text{–}250\text{ }^\circ\text{C}$) yang <strong>tidak boleh turun</strong> sebelum <em>post-heat/PWHT</em>.</li>
    <li>Pengendalian ketat risiko <em>temper embrittlement</em> dan <em>reheat cracking</em>.</li>
    <li>Pemeriksaan kekerasan pasca-PWHT wajib ($\le 225\text{–}248\text{ HV}$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena unsur Cr dan Mo sangat menggeser kurva CCT ke kanan, hampir seluruh laju pendinginan las normal akan menghasilkan martensit/bainit keras jika tidak segera di-PWHT.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh $CE_{\text{IIW}}$ baja 2,25Cr-1Mo ($C=0{,}12\%$, $\text{Mn}=0{,}5\%$, $\text{Cr}=2{,}25\%$, $\text{Mo}=1{,}0\%$): $CE = 0{,}12 + 0{,}083 + 0{,}65 = 0{,}85\%$ (sangat tinggi!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan pipa uap Cr-Mo, membiarkan sambungan mendingin ke suhu ruang semalaman sebelum PWHT merupakan kesalahan fatal yang sering memicu retak total melingkar. Latihan: mengapa nilai $CE_{\text{IIW}}$ baja 2,25Cr-1Mo sangat tinggi meskipun kadar karbonnya hanya 0,12%? Jawaban: kontribusi besar unsur Cr (2,25%) dan Mo (1,0%) pada suku $(\text{Cr}+\text{Mo})/5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>creep</em> jangka panjang di atas 500 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan PWHT Bab 10.A–B ke kasus kilang nyata. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan pengelasan pipa Cr-Mo di tengah jalan tanpa menjaga suhu <em>thermal blanket/post-heating</em>.</p>
</details>
<details>
<summary><h3>E. Ringkasan Perbandingan Jendela Termal Empat Kelas Baja</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menyusun panduan cepat yang membandingkan fokus risiko utama antara baja karbon rendah, karbon sedang, TMCP/HSLA, Q&T, dan Cr-Mo. Batas: Hanya mencakup baja feritik dan martensitik umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panduan cepat yang membandingkan fokus risiko utama antara baja karbon rendah, karbon sedang, TMCP/HSLA, Q&T, dan Cr-Mo.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karbon rendah tipis: fokus kualitas kampuh & kebersihan.</li>
    <li>Karbon sedang & Cr-Mo: fokus cegah retak dingin (kontrol H5 + <em>preheat</em> + PWHT).</li>
    <li>TMCP/HSLA: fokus batasi $HI$ maksimum agar butir tidak mengkasar.</li>
    <li>Q&T: jendela ganda ketat ($HI$ dan <em>interpass</em> bawah sekaligus atas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap keluarga baja memiliki 'musuh utama' metalurgis yang berbeda; pemahaman atas diagram CCT dan komposisi menghindarkan insinyur dari menerapkan satu aturan kaku untuk semua logam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa sertifikat material (MTC) dan rekomendasi pabrikan baja sebelum menetapkan batas $HI$ dan <em>preheat</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan baja TMCP X70 ($CE_{\text{IIW}}$ rendah, sensitif $HI$ berlebih) terhadap baja 2,25Cr-1Mo ($CE_{\text{IIW}} \approx 0{,}85\%$, wajib <em>preheat</em> tinggi dan PWHT segera). Latihan: kelas baja mana yang paling toleran terhadap variasi laju pendinginan? Jawaban: baja karbon rendah tipis ($C &lt; 0{,}15\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup baja feritik dan martensitik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus sebelum masuk ke analisis kegagalan Bab 13. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin prosedur WPS baja karbon lunak langsung untuk baja paduan Cr-Mo atau Q&T.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Investigasi Kegagalan Retak Las dan Perbaikan Aman</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Investigasi Kegagalan Retak Las dan Perbaikan Aman: Menyusun langkah investigasi terstruktur untuk membedakan retak dingin, retak panas, <em>liquation crack</em>, dan <em>reheat crack</em> hingga Menyediakan <em>checklist</em> 6 poin praktis yang dapat langsung dipakai pengawas las (<em>welding inspector</em>) sebelum produksi dimulai.</p>
<details>
<summary><h3>A. Alur Diagnosis Sistematis Saat Ditemukan Retak Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Menyusun langkah investigasi terstruktur untuk membedakan retak dingin, retak panas, <em>liquation crack</em>, dan <em>reheat crack</em>. Batas: Tidak membahas fraktografi mikroskopi elektron semai (SEM) detail.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun langkah investigasi terstruktur untuk membedakan retak dingin, retak panas, <em>liquation crack</em>, dan <em>reheat crack</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Catat lokasi retak (WM tengah, batas fusi/PMZ, CGHAZ <em>underbead</em>, <em>toe</em>, atau <em>root</em>).</li>
    <li>Langkah 2: Catat waktu munculnya (saat las dingin seketika vs tertunda 24–48 jam vs pasca-PWHT).</li>
    <li>Langkah 3: Periksa morfologi patahan (oksidasi biru/gosong = retak panas; bersih mengilap = retak dingin).</li>
    <li>Langkah 4: Konfirmasi dengan HV10, makro/mikro metalografi, dan riwayat WPS aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Warna oksidasi pada permukaan patahan retak adalah petunjuk cepat berharga: permukaan retak yang terbentuk di suhu tinggi (<em>hot/reheat crack</em>) teroksidasi berwarna biru-hitam, sedangkan retak dingin suhu ruang tetap terang keperakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan cek cepat: Lokasi + Waktu kejadian + Warna oksidasi + Data kekerasan HV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Retak di bawah manik las CGHAZ yang muncul 18 jam setelah selesai pengelasan pada permukaan bersih terang dengan kekerasan 410 HV hampir pasti adalah retak dingin hidrogen (HIC). Latihan: retak memanjang tepat di tengah logam las yang langsung tampak saat las baru selesai mendingin dan permukaannya berwarna gelap merupakan ciri khas retak apa? Jawaban: retak panas (<em>solidification cracking</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fraktografi mikroskopi elektron semai (SEM) detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pengetahuan Bab 6, 9, 10, dan 11. [Rujukan: Kou (2020), Bab 11–12 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menggerinda dan menambal ulang retak las tanpa mengidentifikasi penyebab akarnya terlebih dahulu.</p>
</details>
<details>
<summary><h3>B. Mengapa Las Perbaikan (Repair Weld) Lebih Rentan Retak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Menjelaskan bahaya metalurgis pengelasan perbaikan dibandingkan pengelasan produksi awal. Batas: Tidak membahas prosedur <em>weld repair</em> berulang kode ASME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahaya metalurgis pengelasan perbaikan dibandingkan pengelasan produksi awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekangan jauh lebih tinggi karena struktur sekeliling sudah kaku tertutup.</li>
    <li>Laju pendinginan sangat cepat akibat efek <em>heat sink</em> pelat dingin tebal di sekitar lubang gerinda.</li>
    <li>Risiko pengasaran ulang dan tumpukan tegangan sisa lokal.</li>
    <li>Aturan perbaikan: <em>preheat</em> lebih tinggi (+25–50 °C), kontrol H5 ketat, dan inspeksi NDT ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengelas tambalan kecil di dalam ceruk sempit pada struktur jadi menghasilkan kondisi terburuk bagi segitiga retak dingin: pendinginan 3D super cepat dan kekangan penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh ujung retak (<em>crack tips</em>) terbuang sempurna (konfirmasi dengan MT/PT) sebelum mulai pengisian las perbaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika menyisakan hanya 1 mm ujung retak tersembunyi di dasar alur gerinda, tegangan sisa las perbaikan akan langsung merambatkan retak lama tersebut hingga menembus permukaan kembali. Latihan: mengapa suhu <em>preheat</em> las perbaikan sering disetel lebih tinggi dari las awal? Jawaban: mengompensasi kekangan yang jauh lebih tinggi dan pendinginan 3D cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur <em>weld repair</em> berulang kode ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep kekangan Bab 7.B ke kasus lapangan nyata. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan perbaikan <em>spot tack</em> kecil secara dingin di atas retakan tanpa penggerindaan tuntas dan tanpa <em>preheat</em>.</p>
</details>
<details>
<summary><h3>C. Mengendalikan Kualitas Elektrode Low-Hydrogen di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Menyusun prosedur penyimpanan, pemanggangan ulang (<em>re-baking</em>), dan pemakaian <em>holding oven</em> bagi elektrode SMAW E7018/E8018. Batas: Hanya mencakup garis besar praktik lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur penyimpanan, pemanggangan ulang (<em>re-baking</em>), dan pemakaian <em>holding oven</em> bagi elektrode SMAW E7018/E8018.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpanan kemasan tertutup rapat kedap uap.</li>
    <li>Penggunaan <em>holding oven</em> (100–150 °C) dan <em>portable quiver</em> hangat bagi juru las.</li>
    <li>Batas waktu paparan udara terbuka (umumnya $\le 4\text{ jam}$ untuk E7018 sebelum wajib <em>re-bake</em>).</li>
    <li>Prosedur pemanggangan ulang (<em>re-baking</em> ~350–400 °C selama 1–2 jam sesuai rekomendasi pabrikan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Disiplin penanganan elektrode adalah pertahanan paling murah dan paling efektif melawan masuknya hidrogen difusibel ke dalam sambungan las.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan emas lapangan: buang elektrode <em>low-hydrogen</em> yang pernah terendam air hujan atau fluksnya retak/terkelupas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Elektrode E7018 yang dibawa juru las tanpa tabung pemanas (<em>quiver</em>) di lokasi pesisir lembap akan menyerap uap air dan kehilangan status H4/H5 jauh lebih cepat dibanding di gudang kering. Latihan: berapa batas paparan maksimum tipikal E7018 sebelum harus dikeringkan ulang? Jawaban: umumnya 4 jam (atau lebih ketat sesuai spesifikasi proyek).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup garis besar praktik lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kontrol sumber hidrogen Bab 6.C. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggang elektrode selulosa (E6010) di oven tinggi (justru merusak kelembapan wajib yang dibutuhkan E6010!).</p>
</details>
<details>
<summary><h3>D. Peran Persiapan Kampuh dan Kebersihan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menjelaskan langkah pembersihan mekanis sederhana yang secara drastis memangkas hidrogen dan risiko cacat garis fusi. Batas: Tidak membahas proses <em>sandblasting</em> industri penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan langkah pembersihan mekanis sederhana yang secara drastis memangkas hidrogen dan risiko cacat garis fusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggerindaan kerak pabrik (<em>mill scale</em>), karat, cat, oli, dan primer di kedua sisi (minimal 25 mm dari tepi).</li>
    <li>Pengeringan embun permukaan menggunakan pemanasan ringan (<em>moisture bake</em>) sebelum las.</li>
    <li>Pencegahan percikan oli dari sarung tangan atau kompresor udara bertekanan.</li>
    <li>Verifikasi visual kebersihan kampuh sebelum juru las menyalakan busur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karat besi mengandung air terikat kimiawi ($\text{FeO(OH)}$) yang langsung terurai menjadi atom hidrogen bebas pada suhu busur listrik 6000 °C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Zona bersih wajib di kedua sisi tepi kampuh umumnya minimal 25 mm (1 inci).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membersihkan kampuh las dari karat dan oli selama 5 menit sebelum mengelas dapat mencegah biaya penggerindaan ulang dan perbaikan retak berhari-hari. Latihan: mengapa mengeringkan permukaan logam hingga ~100 °C saja membantu menurunkan hidrogen? Jawaban: menguapkan lapisan air embun tak kasat mata di pori permukaan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses <em>sandblasting</em> industri penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pencegahan faktor pertama retak dingin Bab 6.A. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengelas di atas cat primer atau karat tipis karena berharap busur listrik akan 'membakar habis' kotorannya.</p>
</details>
<details>
<summary><h3>E. Daftar Periksa Audit Pencegahan Retak Sebelum Mengelas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Menyediakan <em>checklist</em> 6 poin praktis yang dapat langsung dipakai pengawas las (<em>welding inspector</em>) sebelum produksi dimulai. Batas: Bukan formulir resmi kode API/ASME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan <em>checklist</em> 6 poin praktis yang dapat langsung dipakai pengawas las (<em>welding inspector</em>) sebelum produksi dimulai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Periksa MTC: hitung $CE$ / $P_{cm}$ / CET dan kadar S/P.</li>
    <li>2. Verifikasi ketebalan pelat, mode 2D/3D, dan tingkat kekangan sambungan.</li>
    <li>3. Pastikan elektrode <em>low-hydrogen</em> kering dalam <em>quiver</em> dan kampuh bersih mengilap.</li>
    <li>4. Konfirmasi suhu <em>preheat</em>, rentang $HI$, batas <em>interpass</em>, serta rencana NDT tertunda 24–48 jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Inspeksi terbaik adalah pencegahan sebelum busur pertama dinyalakan, bukan sekadar menemukan cacat setelah struktur selesai dirakit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh 6 poin wajib selaras dengan dokumen WPS yang telah lolos kualifikasi (PQR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan <em>checklist</em> sederhana ini secara rutin menyelaraskan tim desain, gudang elektrode, juru las, dan inspektur NDT dalam mencegah retak dingin secara sistematis. Latihan: mengapa pengecekan suhu <em>interpass</em> penting saat mengelas <em>multipass</em> pelat tebal? Jawaban: mencegah suhu pelat jatuh di bawah <em>preheat</em> (risiko retak dingin) maupun melonjak terlalu tinggi (risiko butir kasar/pelunakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan formulir resmi kode API/ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman operasional sebelum latihan akhir Bab 14–18. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai pengelasan baja paduan hanya berdasarkan instruksi lisan tanpa memeriksa dokumen WPS.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Transformasi Fasa Multi-Lapis dan Pengaruh Geometri</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Transformasi Fasa Multi-Lapis dan Pengaruh Geometri: Menjelaskan bagaimana setiap <em>pass</em> baru pada las <em>multipass</em> memodifikasi ulang sebagian mikrostruktur HAZ dari <em>pass</em> sebelumnya hingga Menyintesis dampak ketiga faktor geometri (<em>thickness, joint type, welding technique</em>) terhadap keandalan mikrostruktur akhir.</p>
<details>
<summary><h3>A. Pemanasan Ulang Multi-Lapis (Reheated HAZ)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Menjelaskan bagaimana setiap <em>pass</em> baru pada las <em>multipass</em> memodifikasi ulang sebagian mikrostruktur HAZ dari <em>pass</em> sebelumnya. Batas: Tidak membahas pemodelan peta mikrostruktur termal 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana setiap <em>pass</em> baru pada las <em>multipass</em> memodifikasi ulang sebagian mikrostruktur HAZ dari <em>pass</em> sebelumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan sub-zona tumpang tindih: SRCGHAZ (butir kasar dipanaskan ulang subkritis).</li>
    <li>Pembentukan ICCGHAZ (butir kasar dipanaskan ulang interkritis -> pulau M-A sangat getas!).</li>
    <li>Pembentukan FGCGHAZ (butir kasar dimurnikan menjadi butir halus tangguh).</li>
    <li>Manfaat tumpang tindih <em>bead</em> 50–70 persen untuk memaksimalkan efek pemurnian butir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengelasan multi-lapis nyata, daerah HAZ bukan sekadar pita seragam tunggal, melainkan mosaik tumpang tindih zona pemurnian (FGCGHAZ) dan zona rapuh lokal (ICCGHAZ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Fraksi pemurnian butir meningkat bila lapisan berikutnya menutupi cukup dekat di atas lapisan akar sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menciptakan pola urutan <em>pass</em> yang meminimalkan porsi ICCGHAZ merupakan kunci lolos uji ketangguhan CTOD pada struktur anjungan lepas pantai. Latihan: sub-zona pemanasan ulang mana yang paling berisiko membentuk pulau M-A getas? Jawaban: ICCGHAZ (<em>Intercritically Reheated CGHAZ</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan peta mikrostruktur termal 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas pemahaman Bab 3 untuk las pelat tebal nyata. [Rujukan: Easterling (1992), Bab 3; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh lapisan <em>multipass</em> hanya membawa manfaat <em>tempering</em> tanpa menyadari risiko terbentuknya ICCGHAZ.</p>
</details>
<details>
<summary><h3>B. Perbedaan Karakteristik Butt Weld versus Fillet Weld</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Membandingkan laju pendinginan, faktor bentuk (<em>shape factor</em>), dan risiko retak antara sambungan tumpul (<em>butt</em>) dan sambungan sudut (<em>fillet</em>). Batas: Tidak membahas tabel koefisien bentuk EN 1011-2 lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan laju pendinginan, faktor bentuk (<em>shape factor</em>), dan risiko retak antara sambungan tumpul (<em>butt</em>) dan sambungan sudut (<em>fillet</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada <em>fillet weld</em> T-joint, tiga arah jalur konduksi panas mempercepat pendinginan dibanding dua arah <em>butt weld</em>.</li>
    <li>Efek faktor geometri $F_3$ (lebih besar pada <em>butt</em>, lebih kecil pada <em>fillet</em>).</li>
    <li>Konsentrasi tegangan tinggi pada takik kaki (<em>toe</em>) dan akar (<em>root</em>) <em>fillet weld</em>.</li>
    <li>Kebutuhan <em>preheat</em> lebih awal atau $HI$ sedikit lebih tinggi pada <em>fillet weld</em> pelat tebal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan ketebalan pelat dan masukan panas yang identik, <em>T-joint fillet weld</em> mendingin lebih cepat dibandingkan <em>butt weld</em> karena panas mengalir sekaligus ke ketiga sayap baja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan jalur panas: <em>Butt weld</em> (2 jalur utama) vs <em>T-joint fillet weld</em> (3 jalur utama).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sering terjadi kasus di lapangan: <em>butt weld</em> lolos uji tanpa retak, namun <em>fillet weld</em> dudukan pengangkat (<em>lifting lug</em>) pada pelat sama langsung retak dingin akibat pendinginan 3-arah cepat dan kekangan tinggi. Latihan: sambungan mana yang memiliki laju pendinginan lebih cepat pada $HI$ dan tebal pelat sama? Jawaban: <em>T-joint fillet weld</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel koefisien bentuk EN 1011-2 lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ke laju pendinginan Bab 1–2. [Rujukan: Easterling (1992), Bab 1; Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perhitungan <em>preheat</em> pada <em>tack weld</em> atau las <em>fillet</em> dudukan kecil di atas pelat baja tebal.</p>
</details>
<details>
<summary><h3>C. Ketebalan Gabungan (Combined Thickness) pada T-Joint</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Mengajarkan cara menghitung ketebalan gabungan sederhana untuk menentukan tingkat <em>heat sink</em> pada sambungan bersudut banyak pelat. Batas: Hanya mencakup definisi geometri dasar EN 1011-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengajarkan cara menghitung ketebalan gabungan sederhana untuk menentukan tingkat <em>heat sink</em> pada sambungan bersudut banyak pelat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi <em>combined thickness</em> = jumlah seluruh ketebalan pelat yang bertemu di jalur las.</li>
    <li>Pengaruh langsung terhadap kebutuhan <em>preheat</em> pada standar Inggris/Eropa (BS EN 1011-2).</li>
    <li>Perbedaan untuk <em>butt weld</em> ($d_1 + d_2$) vs <em>T-joint</em> ($d_1 + d_2 + d_3$).</li>
    <li>Batas praktis penerapan pada sambungan ber-geometri kompleks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsep ketebalan gabungan menerjemahkan kapasitas serap panas (<em>heat sink</em>) seluruh pelat yang bertumpu di titik las menjadi satu angka acuan tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh <em>T-joint</em> simetris: jika pelat alas tebal 20 mm dan pelat tegak 20 mm, maka ketebalan gabungan = $20 + 20 + 20 = 60\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk <em>butt weld</em> dua pelat 20 mm, ketebalan gabungan adalah $40\text{ mm}$ (2 arah), sedangkan pada <em>T-joint</em> pelat 20 mm mencapai $60\text{ mm}$ (3 arah) sehingga membutuhkan <em>preheat</em> lebih tinggi. Latihan: hitung ketebalan gabungan <em>T-joint</em> dengan pelat alas 30 mm dan pelat tegak 15 mm. Jawaban: $30 + 30 + 15 = 75\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup definisi geometri dasar EN 1011-2.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat akurasi penentuan <em>preheat</em> Bab 8.B. [Rujukan: Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai ketebalan pelat paling tipis ketika menilai risiko pendinginan cepat pada <em>T-joint</em>.</p>
</details>
<details>
<summary><h3>D. Pengaruh Posisi Pengelasan terhadap Masukan Panas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Menjelaskan bagaimana posisi vertikal naik (<em>vertical-up</em>, 3G) menghasilkan masukan panas lebih tinggi dan pendinginan lebih lambat dibanding posisi mendatar (<em>flat</em>, 1G). Batas: Tidak membahas keterampilan motorik posisi juru las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana posisi vertikal naik (<em>vertical-up</em>, 3G) menghasilkan masukan panas lebih tinggi dan pendinginan lebih lambat dibanding posisi mendatar (<em>flat</em>, 1G).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi <em>vertical-up</em> (dengan gerakan <em>weaving</em>) memperlambat kecepatan jalan $v$ sehingga $HI$ naik.</li>
    <li>Posisi <em>vertical-down</em> (biasa pada pipa tipis selulosa): kecepatan tinggi, $HI$ rendah, pendinginan sangat cepat.</li>
    <li>Risiko pelebaran CGHAZ pada <em>weaving</em> berlebihan di posisi vertikal.</li>
    <li>Implikasi terhadap batas uji kualifikasi PQR untuk baja TMCP/Q&T.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $HI$ berbanding terbalik terhadap kecepatan jalan ($v$), perubahan teknik dari <em>stringer bead</em> ke <em>weaving</em> lebar langsung menggandakan atau melipatgandakan masukan panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio perubahan masukan panas: jika kecepatan jalan turun separuh pada arus/tegangan sama, $HI$ naik 2 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengelasan baja Q&T yang sensitif terhadap $HI$ berlebih, standar sering melarang <em>weaving</em> lebar agar waktu pendinginan $t_{8/5}$ tidak melampaui batas maksimum yang merusak ketangguhan. Latihan: mana yang menghasilkan $HI$ lebih rendah, <em>vertical-up weaving</em> atau <em>vertical-down</em> cepat? Jawaban: <em>vertical-down</em> cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keterampilan motorik posisi juru las.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan praktik posisi las ke rumus $HI$ Bab 1.B. [Rujukan: Kou (2020), Bab 2]</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan juru las memakai teknik <em>weaving</em> lebar sesuka hati saat mengelas baja TMCP/Q&T.</p>
</details>
<details>
<summary><h3>E. Ringkasan Hubungan Geometri, Masukan Panas, dan Mutu HAZ</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Menyintesis dampak ketiga faktor geometri (<em>thickness, joint type, welding technique</em>) terhadap keandalan mikrostruktur akhir. Batas: Menutup analisis geometri sebelum masuk ke simulasi dan perkembangan modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyintesis dampak ketiga faktor geometri (<em>thickness, joint type, welding technique</em>) terhadap keandalan mikrostruktur akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri tebal & <em>T-joint</em> -> <em>heat sink</em> besar -> $t_{8/5}$ kecil -> waspada retak dingin.</li>
    <li><em>Weaving</em> lebar & $HI$ berlebih -> $t_{8/5}$ besar -> waspada butir kasar & pelunakan.</li>
    <li><em>Undercut</em> & takik akar -> konsentrasi tegangan $K_t$ -> pemicu awal retak.</li>
    <li>Integrasi parameter geometri ke dalam gambar kerja dan WPS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan metalurgi las menuntut keselarasan antara insinyur struktur (penentu ketebalan dan jenis sambungan) dan insinyur pengelasan (penentu $HI$, <em>preheat</em>, dan urutan las).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <em>combined thickness</em> untuk memeriksa <em>heat sink</em> dan batasi <em>weaving</em> agar $HI$ tetap di dalam jendela aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan <em>chamfer</em> transisi halus pada sambungan dua pelat berbeda tebal sekaligus menekan konsentrasi tegangan $K_t$ dan memperhalus perubahan <em>heat sink</em>. Latihan: sebutkan satu cara sederhana mengurangi risiko retak di awal <em>fillet weld</em> pelat tebal. Jawaban: tingkatkan <em>preheat</em> dan hindari <em>tack weld</em> terlalu pendek.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup analisis geometri sebelum masuk ke simulasi dan perkembangan modern.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 12–14 ke ringkasan akhir Bab 17–18. [Rujukan: Easterling (1992), Bab 1 & 3; Kou (2020)]</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang sambungan las sangat rumit di sudut sempit sehingga juru las tidak bisa menjaga profil halus.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Pengaruh Laju Dilusi dan Logam Pengisi (Filler Metal)</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengaruh Laju Dilusi dan Logam Pengisi (Filler Metal): Menjelaskan konsep dilusi (<em>dilution</em>) di mana sebagian logam induk ikut mencair dan bercampur mengubah komposisi kimia logam las hingga Menyusun panduan praktis memilih elektrode/kawat pengisi untuk menekan sekaligus retak dingin dan retak panas.</p>
<details>
<summary><h3>A. Pengertian Dilusi dan Perhitungan Persentase Campuran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Menjelaskan konsep dilusi (<em>dilution</em>) di mana sebagian logam induk ikut mencair dan bercampur mengubah komposisi kimia logam las. Batas: Tidak membahas perhitungan dilusi pada <em>cladding</em> baja tahan karat penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep dilusi (<em>dilution</em>) di mana sebagian logam induk ikut mencair dan bercampur mengubah komposisi kimia logam las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi dilusi: rasio luas logam induk yang mencair terhadap total luas penampang logam las.</li>
    <li>Rentang tipikal: SAW tinggi (40–65%), GMAW sedang (20–35%), SMAW (15–30%), <em>laser</em> sangat rendah.</li>
    <li>Dampak dilusi tinggi saat mengelas baja karbon tinggi atau baja tak sama (<em>dissimilar metal</em>).</li>
    <li>Cara menekan dilusi: gunakan arus lebih rendah atau teknik <em>buttering</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logam las bukanlah logam pengisi murni; ia adalah paduan hasil peleburan bersama antara logam pengisi (<em>filler</em>) dan logam induk (<em>base metal</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$$D = \frac{A_{\text{induk mencair}}}{A_{\text{induk mencair}} + A_{\text{pengisi}}} \times 100\%$$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika penampang las memiliki luas logam induk mencair $A_{bm} = 10\text{ mm}^2$ dan logam pengisi $A_f = 30\text{ mm}^2$, maka dilusi $D = 10/40 = 25\%$. Bila baja induk ber-$C = 0{,}40\%$ dan kawat pengisi ber-$C = 0{,}08\%$, kadar karbon logam las menjadi $0{,}25(0{,}40) + 0{,}75(0{,}08) = 0{,}16\%$. Latihan: hitung kadar karbon logam las jika dilusi naik ke $50\%$. Jawaban: $0{,}24\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan dilusi pada <em>cladding</em> baja tahan karat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pengendalian retak panas dan ferit delta Bab 9.D. [Rujukan: Kou (2020), Bab 9]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kawat pengisi hanya berdasarkan kekuatan tariknya tanpa menghitung kenaikan karbon atau pengotor akibat dilusi.</p>
</details>
<details>
<summary><h3>B. Konsep Matching, Undermatching, dan Overmatching</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Membedakan strategi pemilihan kekuatan kawat pengisi relatif terhadap kekuatan luluh logam induk. Batas: Harus mematuhi batasan rasio kekuatan kode desain struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan strategi pemilihan kekuatan kawat pengisi relatif terhadap kekuatan luluh logam induk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Matching</em>: standar umum untuk sebagian besar sambungan baja struktural.</li>
    <li><em>Overmatching</em>: dipakai agar jika terjadi beban lebih, deformasi plastis terjadi di logam induk yang lebih luas.</li>
    <li><em>Undermatching</em>: dipakai pada baja sangat kuat (>690 MPa) untuk mengurangi tegangan sisa dan risiko retak dingin di HAZ!</li>
    <li>Trade-off antara kekuatan sambungan dan ketahanan retak hidrogen.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemakaian logam pengisi <em>undermatching</em> yang lebih ulet pada lapisan akar (<em>root pass</em>) baja berkekuatan sangat tinggi membiarkan logam las menyerap sedikit regangan penyusutan sehingga melindungi CGHAZ dari retak dingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kekuatan luluh: $M = \sigma_{y,\text{WM}} / \sigma_{y,\text{BM}}$ ($M&lt;1$ <em>undermatch</em>, $M=1$ <em>match</em>, $M&gt;1$ <em>overmatch</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baja S690Q setebal 40 mm, penggunaan <em>butter/root pass</em> sedikit <em>undermatching</em> ber-hidrogen H4 secara nyata menurunkan risiko <em>root crack</em> dibanding memaksakan <em>overmatching</em> ekstrem. Latihan: sebutkan satu keunggulan logam las <em>overmatching</em> pada sambungan normal. Jawaban: melindungi lasan yang lebih kecil dari deformasi plastis saat struktur terbebani penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Harus mematuhi batasan rasio kekuatan kode desain struktur.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat kawat pengisi ke tegangan sisa Bab 7. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kawat pengisi ber-kekuatan jauh di atas logam induk (<em>extreme overmatching</em>) yang justru membuat HAZ menanggung seluruh regangan.</p>
</details>
<details>
<summary><h3>C. Teknik Buttering untuk Baja Berbeda dan Kekangan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Memperkenalkan metode pelapisan tipis awal (<em>buttering</em>) dengan logam ulet di atas permukaan kampuh sebelum penyambungan utama dilakukan. Batas: Tidak membahas <em>dissimilar weld</em> pada suhu <em>creep</em> &gt;500 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan metode pelapisan tipis awal (<em>buttering</em>) dengan logam ulet di atas permukaan kampuh sebelum penyambungan utama dilakukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Melapisi sisi baja karbon tinggi atau paduan dengan logam nikel/austenitik/karbon rendah.</li>
    <li>Menahan difusi karbon berlebih dari logam induk ke sambungan las utama.</li>
    <li>Meningkatkan keuletan antarmuka pada pengelasan baja tak sama (<em>dissimilar metal welding</em>).</li>
    <li>Kebutuhan <em>preheat</em> pada tahap <em>buttering</em> awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan <em>buttering</em> bertindak sebagai penyangga komposisi kimia dan penyangga regangan elastis-plastis di antara dua material yang sulit disatukan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tebal lapisan <em>buttering</em> tipikal sekitar 4–6 mm (1–2 lapis) sebelum kampuh utama ditutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat menyambung pipa baja karbon dengan baja tahan karat di kilang, penggunaan <em>filler</em> nikel tinggi (misal ERNiCr-3) menekan perpindahan karbon sehingga mencegah terbentuknya pita martensit getas di garis fusi. Latihan: apa tujuan utama lapisan <em>buttering</em> pada sambungan baja karbon tinggi? Jawaban: mengurangi dilusi karbon tinggi dan meningkatkan keuletan sambungan utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>dissimilar weld</em> pada suhu <em>creep</em> &gt;500 °C.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti kontrol dilusi Subbab 15.A. [Rujukan: Kou (2020), Bab 12 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelas langsung baja karbon dengan baja tahan karat memakai elektrode karbon biasa (memicu martensit sangat getas!).</p>
</details>
<details>
<summary><h3>D. Pengaruh Gas Pelindung terhadap Transfer Panas dan Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Menjelaskan peran komposisi gas pelindung (Ar, $\text{CO}_2$, $\text{O}_2$) pada profil penetrasi manik las, efisiensi termal, dan kadar hidrogen. Batas: Tidak membahas gas pelindung khusus las TIG aluminium atau titanium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran komposisi gas pelindung (Ar, $\text{CO}_2$, $\text{O}_2$) pada profil penetrasi manik las, efisiensi termal, dan kadar hidrogen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan $\text{CO}_2$ memperbesar energi busur dan memperdalam penetrasi.</li>
    <li>Gas pelindung lembap atau bocor udara menyebabkan porositas dan masuknya hidrogen.</li>
    <li>Perbedaan profil penetrasi Ar murni (<em>finger-shaped</em>) vs campuran $\text{Ar}+18\%\text{ CO}_2$.</li>
    <li>Dampak penetrasi bentuk <em>finger</em> terhadap risiko <em>solidification cracking</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi gas pelindung tidak hanya mencegah oksidasi kolam las, tetapi juga mengubah bentuk penampang leburan dan kestabilan busur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar kemurnian gas pelindung pengelasan baja kekuatan tinggi mewajibkan titik embun (<em>dew point</em>) sangat rendah (misal $\le -50\text{ }^\circ\text{C}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penetrasi berbentuk jari sempit (<em>finger penetration</em>) di tengah manik las pada arus semprot Argon tinggi meningkatkan rasio kedalaman terhadap lebar ($D/W$) sehingga menaikkan risiko retak panas tengah. Latihan: apa akibat langsung jika selang gas pelindung mengalami kebocoran kecil (<em>Venturi effect</em>)? Jawaban: udara lembap luar terisap masuk sehingga memicu porositas dan naiknya hidrogen difusibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gas pelindung khusus las TIG aluminium atau titanium.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi sumber hidrogen Bab 6.C dan <em>D/W</em> Bab 9.B. [Rujukan: Kou (2020), Bab 2 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kualitas <em>dew point</em> dan kebocoran <em>regulator</em> gas pelindung saat menyelidiki retak hidrogen.</p>
</details>
<details>
<summary><h3>E. Ringkasan Pemilihan Logam Pengisi Anti-Retak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Menyusun panduan praktis memilih elektrode/kawat pengisi untuk menekan sekaligus retak dingin dan retak panas. Batas: Hanya mencakup baja karbon dan baja paduan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun panduan praktis memilih elektrode/kawat pengisi untuk menekan sekaligus retak dingin dan retak panas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih klasifikasi <em>low-hydrogen</em> (H4/H5) untuk baja sedang, tebal, atau kuat.</li>
    <li>Hitung perkiraan dilusi dan periksa rasio Mn/S logam las.</li>
    <li>Gunakan <em>matching</em> atau sedikit <em>undermatching</em> pada baja kekuatan ultra-tinggi.</li>
    <li>Pastikan kompatibilitas ketangguhan impak pada suhu layanan desain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kawat pengisi yang tepat menyempurnakan pertahanan metalurgi yang sudah dibangun oleh pemilihan baja induk, kebersihan kampuh, dan kontrol termal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cek: kode H4/H5 -> kekuatan sesuai -> ketangguhan suhu rendah -> komposisi dilusi aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Memilih kawat GMAW padat (ER70S-6, secara alami ber-hidrogen sangat rendah) dibanding elektrode rutil E6013 sering langsung meningkatkan keamanan retak dingin pada fabrikasi baja struktural. Latihan: sebutkan mengapa kawat solid GMAW umumnya memiliki kadar hidrogen lebih rendah daripada elektrode SMAW berfluks lembap. Jawaban: tidak memiliki lapisan fluks mineral yang dapat menyerap kelembapan udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup baja karbon dan baja paduan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek material pengisi sebelum bab sintesis akhir. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu jenis kawat serba guna untuk segala ketebalan dan kekuatan baja.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Baja Tahan Karat, Paduan Khusus, dan Cacat Non-Retak HAZ</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Baja Tahan Karat, Paduan Khusus, dan Cacat Non-Retak HAZ: Menjelaskan perilaku pertumbuhan butir dan transformasi martensit pada HAZ baja tahan karat feritik (409/430) serta martensitik (410/420) hingga Menguraikan fenomena <em>strain aging</em> serta penurunan ketangguhan impak HAZ akibat kombinasi deformasi dingin lokal dan pemanasan siklus las.</p>
<details>
<summary><h3>A. Pengelasan Baja Tahan Karat Feritik dan Martensitik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Menjelaskan perilaku pertumbuhan butir dan transformasi martensit pada HAZ baja tahan karat feritik (409/430) serta martensitik (410/420). Batas: Tidak membahas metalurgi baja tahan karat <em>duplex</em> secara kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku pertumbuhan butir dan transformasi martensit pada HAZ baja tahan karat feritik (409/430) serta martensitik (410/420).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baja tahan karat feritik mengalami <em>grain coarsening</em> parah di HAZ tanpa transformasi fasa.</li>
    <li>Baja tahan karat martensitik membentuk martensit keras di HAZ sehingga wajib <em>preheat</em> dan PWHT.</li>
    <li>Perbedaan sifat ketangguhan HAZ antara feritik, martensitik, dan austenitik.</li>
    <li>Aplikasi tipikal pada sistem knalpot, turbin uap, dan poros pompa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak semua baja tahan karat bebas dari retak dingin: kelas martensitik berperilaku mirip baja paduan sedang-karbon sehingga membutuhkan kendali hidrogen dan suhu <em>preheat</em> ketat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis: baja feritik meminimalkan masukan panas (<em>low heat input</em>) untuk menahan pertumbuhan butir; baja martensitik memerlukan <em>preheat</em> sekitar $200\text{--}300\,^\circ\text{C}$ diikuti <em>tempering</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengelasan poros pompa baja tahan karat 410 tanpa <em>preheat</em> menghasilkan HAZ martensitik dengan kekerasan melebihi $400\text{ HV}$ yang retak setelah dingin. Latihan: mengapa <em>heat input</em> rendah dipilih untuk baja feritik 430? Jawaban: untuk membatasi pertumbuhan butir kasar yang tidak dapat diperhalus kembali oleh perlakuan panas normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metalurgi baja tahan karat <em>duplex</em> secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bahasan baja tahan karat austenitik pada Subbab 9.D. [Rujukan: Kou (2020), Bab 18; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua baja tahan karat (<em>stainless steel</em>) tidak memerlukan <em>preheat</em> seperti seri 304.</p>
</details>
<details>
<summary><h3>B. Sensitisasi dan Korosi Batas Butir (Intergranular Corrosion)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Menguraikan mekanisme pengendapan kromium karbida ($\text{Cr}_{23}\text{C}_6$) di batas butir HAZ baja tahan karat austenitik pada rentang $500\text{--}850\,^\circ\text{C}$. Batas: Tidak membahas uji ASTM A262 Practice A–F secara rinci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan mekanisme pengendapan kromium karbida ($\text{Cr}_{23}\text{C}_6$) di batas butir HAZ baja tahan karat austenitik pada rentang $500\text{--}850\,^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme penipisan kromium (<em>chromium depletion</em>) di dekat batas butir saat pendinginan lambat.</li>
    <li>Istilah <em>weld decay</em> dan jalur korosi sejajar garis fusi.</li>
    <li>Tiga solusi metalurgis: baja karbon sangat rendah (<em>L-grade</em>, misal 304L/316L), penstabil (<em>stabilized grade</em> 321/347 dengan Ti/Nb), dan <em>solution annealing</em>.</li>
    <li>Peran masukan panas rendah untuk memperpendek waktu tinggal di zona suhu sensitisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sensitisasi terjadi ketika kromium berdifusi membentuk karbida di batas butir sehingga wilayah di sebelahnya kekurangan Cr (di bawah sekitar $12\%$ massa) dan kehilangan lapisan pasif tahan karat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Reaksi pengendapan: $23\text{Cr} + 6\text{C} \rightarrow \text{Cr}_{23}\text{C}_6$ pada jendela suhu $500\text{--}850\,^\circ\text{C}$ (tergantung kadar C dan waktu tahan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa 304 standar yang dilas dengan <em>heat input</em> tinggi untuk fluida asam mengalami korosi tajam tepat beberapa milimeter dari tepi las (<em>weld decay</em>). Latihan: sebutkan dua cara memilih material agar terhindar dari sensitisasi. Jawaban: gunakan <em>L-grade</em> (304L/316L) atau <em>stabilized grade</em> (321/347).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ASTM A262 Practice A–F secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa suhu puncak sub-zona HAZ memengaruhi ketahanan korosi selain kekerasan. [Rujukan: Kou (2020), Bab 18; Callister & Rethwisch (2018), Bab 17]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira retak atau bocor di tepi las baja tahan karat selalu disebabkan retak mekanis tanpa memeriksa korosi antarbutir.</p>
</details>
<details>
<summary><h3>C. Lamellar Tearing di Dekat HAZ pada Pelat Tebal</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Mengidentifikasi cacat sobekan berlapis (<em>lamellar tearing</em>) di bawah HAZ pada sambungan T atau sudut pelat tebal yang menanggung beban tarik arah ketebalan (<em>through-thickness</em>). Batas: Hanya membahas pencegahan dasar pada desain sambungan baja struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi cacat sobekan berlapis (<em>lamellar tearing</em>) di bawah HAZ pada sambungan T atau sudut pelat tebal yang menanggung beban tarik arah ketebalan (<em>through-thickness</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran inklusi non-logam pipih (terutama MnS) yang memanjang akibat pengerolan pelat.</li>
    <li>Arah tegangan tarik tegak lurus permukaan pelat (arah Z).</li>
    <li>Tanda visual khas berbentuk tangga (<em>step-like cracking</em>).</li>
    <li>Strategi pencegahan: baja Z-grade (kadar sulfur sangat rendah), perubahan desain sambungan, dan <em>buttering</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Lamellar tearing</em> bukan retak dingin hidrogen, melainkan terlepasnya ikatan antara matriks baja dan inklusi sulfida pipih akibat tegangan susut las pada arah ketebalan pelat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Indikator ketahanan arah Z diukur melalui reduksi luas (<em>Reduction of Area</em>, RA) uji tarik arah ketebalan: kelas standar Z15, Z25, hingga Z35 ($RA_Z \ge 35\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sambungan <em>web-to-flange</em> balok jembatan baja tebal retak bertangga sejajar permukaan pelat tepat di bawah kaki las meski nilai CE rendah. Latihan: sifat kimia apa yang ditekan pada baja Z35 untuk mencegah <em>lamellar tearing</em>? Jawaban: kadar sulfur (dan inklusi MnS pipih) ditekan sangat rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas pencegahan dasar pada desain sambungan baja struktural.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan cacat non-hidrogen dari <em>underbead crack</em> pada Bab 6. [Rujukan: Easterling (1992); Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah suhu <em>preheat</em> terus-menerus untuk mengatasi <em>lamellar tearing</em> padahal akar masalahnya adalah inklusi sulfur dan desain sambungan.</p>
</details>
<details>
<summary><h3>D. Reheat Cracking (Stress-Relief Cracking) Selama PWHT</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Menjelaskan fenomena retak ulang (<em>reheat cracking</em>) yang muncul di CGHAZ baja paduan rendah Cr-Mo-V ketika dipanaskan kembali saat PWHT. Batas: Tidak membahas perhitungan numerik laju mulur batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena retak ulang (<em>reheat cracking</em>) yang muncul di CGHAZ baja paduan rendah Cr-Mo-V ketika dipanaskan kembali saat PWHT.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguatan matriks dalam butir oleh presipitasi karbida halus (V, Mo, Nb, Ti).</li>
    <li>Relaksasi tegangan sisa terpaksa terkonsentrasi pada batas butir austenit lama yang lemah.</li>
    <li>Peran parameter kerentanan kimia (misal $\Delta G$ Nakamura atau $P_{SR}$ Ito-Nakanishi).</li>
    <li>Cara mencegah: minimalkan takik geometris, kendalikan <em>heat input</em> dan urutan <em>temper bead</em>, serta hindari tinggal lama di rentang suhu kritis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Reheat cracking</em> terjadi ketika butir menjadi terlalu kuat oleh presipitasi selama PWHT sehingga regangan mulur (<em>creep relaxation</em>) memecah batas butir di zona butir kasar HAZ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konsep energi batas butir: tegangan sisa hanya dapat mengendur melalui deformasi plastis mikro; jika dalam butir kaku, seluruh regangan menumpuk di batas butir hingga retak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bejana tekan baja $2.25\text{Cr}-1\text{Mo}-0.25\text{V}$ yang tampak bebas retak setelah pengelasan justru menunjukkan retak halus di batas butir CGHAZ setelah siklus PWHT. Latihan: pada sub-zona HAZ mana <em>reheat cracking</em> paling sering terjadi? Jawaban: di CGHAZ (<em>Coarse-Grained HAZ</em>).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan numerik laju mulur batas butir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman PWHT pada Bab 10 agar pembaca mengetahui batas aman baja Cr-Mo-V. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan PWHT selalu membuat semua sambungan baja paduan lebih aman tanpa memeriksa kerentanan <em>reheat cracking</em>.</p>
</details>
<details>
<summary><h3>E. Pengaruh Laju Regangan, Impak Dingin, dan Penggetasan Regangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menguraikan fenomena <em>strain aging</em> serta penurunan ketangguhan impak HAZ akibat kombinasi deformasi dingin lokal dan pemanasan siklus las. Batas: Hanya mencakup konsep pengantar bagi insinyur teknik mesin umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan fenomena <em>strain aging</em> serta penurunan ketangguhan impak HAZ akibat kombinasi deformasi dingin lokal dan pemanasan siklus las.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interaksi atom interstisial C dan N dengan dislokasi hasil deformasi dingin di sekitar kampuh.</li>
    <li>Peningkatan suhu transisi getas-ulet (DBTT) di zona dekat tepi las.</li>
    <li>Peran baja terdeoksidasi aluminium (<em>Al-killed</em>) yang mengikat nitrogen bebas menjadi AlN.</li>
    <li>Praktik aman pada pelat lengkung atau <em>cold-formed</em> sebelum dilas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggetasan regangan (<em>strain aging embrittlement</em>) terjadi ketika zona yang sudah terdeformasi plastis saat pembentukan dingin mengalami pemanasan sedang ($200\text{--}350\,^\circ\text{C}$) dari panas pengelasan sehingga kehilangan ketangguhan impak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria penerimaan baja struktural dingin mensyaratkan energi serap Charpy V-notch minimum (misal $27\text{ J}$ atau $40\text{ J}$ pada suhu uji desain) di daerah HAZ dan <em>fusion line</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa baja karbon yang ditekuk tajam dalam kondisi dingin lalu dilas di area tekukan retak getas saat uji hidrostatik musim dingin meskipun tidak ada hidrogen berlebih. Latihan: unsur pengikat apa yang ditambahkan pada baja <em>killed</em> untuk menekan <em>strain aging</em>? Jawaban: aluminium (membentuk AlN) untuk mengikat nitrogen bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup konsep pengantar bagi insinyur teknik mesin umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kualitas deoksidasi baja ke ketahanan retak zona HAZ. [Rujukan: Callister & Rethwisch (2018), Bab 10; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengelasan langsung pada zona <em>cold-bent</em> radius kecil tanpa mengevaluasi risiko penggetasan regangan.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Ringkasan Persamaan Inti dan Strategi Pencegahan Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Ringkasan Persamaan Inti dan Strategi Pencegahan Terpadu: Menyatukan seluruh rumus fundamental dari Bab 1 hingga Bab 15 dalam satu referensi cepat siap pakai hingga Menyediakan satu studi kasus lengkap evaluasi mampu las, masukan panas, $t_{8/5}$, $M_s$, dan suhu <em>preheat</em> awal dari satu data baja nyata.</p>
<details>
<summary><h3>A. Peta Lengkap Rumus Metalurgi Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Menyatukan seluruh rumus fundamental dari Bab 1 hingga Bab 15 dalam satu referensi cepat siap pakai. Batas: Ringkasan analitik edukatif; bukan pengganti perangkat lunak simulasi elemen hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh rumus fundamental dari Bab 1 hingga Bab 15 dalam satu referensi cepat siap pakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan panas: $HI = \eta V I / (1000\,v)$ (kJ/mm).</li>
    <li>Pendinginan $t_{8/5}$ pelat tebal (3D) dan tipis (2D).</li>
    <li>Mampu las: $CE_{\text{IIW}}$, $P_{cm}$, CET, suhu $M_s$ Andrews, dan Seferian $T_p$.</li>
    <li>Dilusi $D = A_{bm}/(A_{bm}+A_f)$ dan jarak difusi hidrogen $x \approx \sqrt{Dt}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan rumus inti ini memungkinkan insinyur melakukan pemeriksaan kewajaran (<em>sanity check</em>) awal terhadap setiap dokumen WPS sebelum masuk ke tahap uji destruktif PQR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konsistensi satuan: wt% untuk rumus CE/Ms, kJ/mm untuk $HI$, mm untuk $d$, dan K untuk persamaan Arrhenius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan cepat: hitung $HI$ untuk pengelasan SMAW ($\eta = 0{,}80$) pada $V = 24\text{ V}$, $I = 150\text{ A}$, dan $v = 3\text{ mm/s}$. Jawaban: $0{,}80 \times 3600 / 3000 = 0{,}96\text{ kJ/mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan analitik edukatif; bukan pengganti perangkat lunak simulasi elemen hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1 hingga Bab 15. [Rujukan: Kou (2020); Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus $CE_{\text{IIW}}$ dengan batas angka $P_{cm}$ atau CET.</p>
</details>
<details>
<summary><h3>B. Diagram Alir Pencegahan Retak Dingin</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Menyusun alur keputusan berurutan untuk mencegah retak dingin sejak pembacaan MTC hingga inspeksi NDT tertunda. Batas: Tidak menggantikan dokumen standar AWS D1.1 / EN 1011-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun alur keputusan berurutan untuk mencegah retak dingin sejak pembacaan MTC hingga inspeksi NDT tertunda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Hitung $CE/P_{cm}$ dari MTC dan ukur ketebalan gabungan.</li>
    <li>Langkah 2: Gunakan elektrode H4/H5 dan bersihkan kampuh 25 mm dari karat/oli.</li>
    <li>Langkah 3: Hitung $t_{8/5}$ dan tetapkan suhu <em>preheat</em> minimum + <em>interpass</em> maksimum.</li>
    <li>Langkah 4: Lakukan <em>post-heating</em> bila tebal/rawan, lalu uji NDT tertunda 24–48 jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengikuti alur keputusan berurutan menghilangkan tebakan bengkel dan memutus minimal dua atau tiga sisi segitiga retak dingin secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perhitungkan margin tambahan jika sambungan berupa las perbaikan (<em>repair</em>) atau <em>T-joint</em> ber-kekangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk baja S355 tebal 30 mm ber-$CE_{\text{IIW}} = 0{,}43\%$, kombinasi kampuh bersih, E7018 H5 kering, <em>preheat</em> 100–125 °C, dan pemeriksaan MT/UT tertunda sudah memberikan perlindungan sangat kuat. Latihan: kapan langkah <em>post-heating</em> 250 °C wajib ditambahkan? Jawaban: pada baja tebal ($&gt;30\text{–}40\text{ mm}$), baja Cr-Mo/Q&T ber-$CE$ tinggi, atau kekangan ekstrem.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan dokumen standar AWS D1.1 / EN 1011-2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan praktis lapangan dari seluruh buku. [Rujukan: Kou (2020), Bab 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan langkah pembersihan kampuh karena merasa sudah memakai elektrode <em>low-hydrogen</em>.</p>
</details>
<details>
<summary><h3>C. Tren Digitalisasi dan Simulasi Pengelasan Modern</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Memperkenalkan secara singkat bagaimana simulasi termal numerik dan sensor pemantau <em>real-time</em> membantu mengendalikan mutu HAZ di industri. Batas: Hanya tinjauan konseptual tren industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan secara singkat bagaimana simulasi termal numerik dan sensor pemantau <em>real-time</em> membantu mengendalikan mutu HAZ di industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan elemen hingga termal-metalurgi untuk memprediksi peta fasa dan kekerasan HAZ.</li>
    <li>Pemantauan digital <em>heat input</em> per milimeter langsung pada mesin las otomatis.</li>
    <li>Kaitan dengan <em>Industry 4.0</em> dalam keterlacakan (<em>traceability</em>) tiap sambungan pipa kritis.</li>
    <li>Batas simulasi: tetap wajib divalidasi dengan uji fisik PQR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan otomatis $V, I, v$, dan suhu <em>interpass</em> secara real-time mencegah kesalahan manusia saat pengelasan berlangsung pada baja berkekuatan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Data perekaman parameter dapat memicu alarm otomatis jika $HI$ keluar dari rentang WPS yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam pabrik fabrikasi bejana tekan modern, setiap lintasan las otomatis memiliki catatan digital $HI$ yang diarsipkan bersama laporan NDT. Latihan: mengapa simulasi komputer tetap tidak bisa menghapus kebutuhan uji PQR fisik? Jawaban: variasi lokal komposisi, kelembapan, dan cacat lapangan tetap wajib diverifikasi langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tinjauan konseptual tren industri.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi wawasan modern rekayasa pengelasan. [Rujukan: Easterling (1992); Kou (2020)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perangkat lunak simulasi mampu memberi angka jaminan 100% bebas retak tanpa pengujian fisik.</p>
</details>
<details>
<summary><h3>D. Sepuluh Kesalahan Metalurgi Pengelasan Paling Umum</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Merangkum 10 kesalahan paling sering terjadi di bengkel dan lapangan agar mudah diingat dan dihindari. Batas: Menutup daftar peringatan teknis dari Bab 1 hingga Bab 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 10 kesalahan paling sering terjadi di bengkel dan lapangan agar mudah diingat dan dihindari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengelas di atas karat/oli, membiarkan E7018 terbuka lembap, dan mengelas tanpa <em>preheat</em> pelat tebal.</li>
    <li>Salah membaca rumus CE vs $P_{cm}$ vs CET serta mengabaikan suhu <em>interpass</em> maksimum.</li>
    <li>Melakukan inspeksi visual/PT terlalu cepat tanpa menunggu 24–48 jam.</li>
    <li>Menaikkan <em>preheat</em> pada kasus retak panas (<em>hot crack</em>) atau mengabaikan ujung retak saat perbaikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar kegagalan retak las di industri bukan disebabkan ketidaktahuan rumus rumit, melainkan pelanggaran kebiasaan dasar seperti kebersihan, pengeringan elektrode, dan pengendalian suhu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan audit berkala oven elektrode, krayon <em>tempilstik</em>, dan prosedur pembersihan kampuh di bengkel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengecek secara berkala catatan oven <em>holding</em> E7018 dan kalibrasi mesin las jauh lebih murah daripada memotong ulang sambungan pipa yang retak. Latihan: sebutkan dua kesalahan yang paling sering memicu <em>delayed hydrogen cracking</em> di lapangan. Jawaban: memakai elektrode lembap dan tidak memberi <em>preheat</em> pada pelat tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup daftar peringatan teknis dari Bab 1 hingga Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis seluruh bagian <em>Kesalahan umum</em> di buku. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kualitas pelat baja setiap kali terjadi retak sebelum mengaudit kondisi elektrode dan suhu aktual.</p>
</details>
<details>
<summary><h3>E. Latihan Sintesis Akhir Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Menyediakan satu studi kasus lengkap evaluasi mampu las, masukan panas, $t_{8/5}$, $M_s$, dan suhu <em>preheat</em> awal dari satu data baja nyata. Batas: Ilustrasi edukatif; prosedur produksi wajib mengikuti kualifikasi PQR sesuai kode berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan satu studi kasus lengkap evaluasi mampu las, masukan panas, $t_{8/5}$, $M_s$, dan suhu <em>preheat</em> awal dari satu data baja nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data kasus: baja $C = 0{,}20\%$, $\text{Mn} = 1{,}20\%$, $\text{Cr} = 0{,}15\%$, $\text{Ni} = 0{,}30\%$, tebal $d = 25\text{ mm}$ (3D).</li>
    <li>Parameter las GMAW ($\eta = 0{,}80$): $V = 26\text{ V}$, $I = 220\text{ A}$, $v = 4{,}5\text{ mm/s}$, $T_0 = 25\text{ }^\circ\text{C}$.</li>
    <li>Hitung $CE_{\text{IIW}}$, $M_s$ (Andrews), $HI$, $t_{8/5}$ (3D, $k = 0{,}028\text{ kJ/(mm}\cdot\text{s}\cdot\text{K)}$), dan $T_p$ awal (Seferian).</li>
    <li>Berikan rekomendasi singkat pencegahan retak dingin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan akhir ini menguji kemampuan pembaca menyambungkan data kimia MTC dengan parameter termal mesin las menjadi keputusan pencegahan retak yang utuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus Bab 1.B ($HI$), Bab 1.E ($t_{8/5}$), Bab 4.D ($M_s$), Bab 5.A ($CE_{\text{IIW}}$), dan Bab 8.B (Seferian).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyelesaian lengkap: (1) $CE_{\text{IIW}} = 0{,}20 + 1{,}20/6 + 0{,}15/5 + 0{,}30/15 = 0{,}20 + 0{,}20 + 0{,}03 + 0{,}02 = 0{,}45\%$. (2) $M_s = 539 - 423(0{,}20) - 30{,}4(1{,}20) - 17{,}7(0{,}30) - 12{,}1(0{,}15) \approx 411\text{ }^\circ\text{C}$. (3) $HI = 0{,}80 \times (26 \times 220)/(4{,}5 \times 1000) \approx 1{,}02\text{ kJ/mm}$. (4) $t_{8/5} = \frac{1{,}02}{2\pi(0{,}028)}(1/475 - 1/775) \approx 5{,}80 \times 0{,}000815 \approx 4{,}73\text{ s}$ (cepat!). (5) Seferian: $C_{\text{tot}} = 0{,}45(1 + 0{,}005 \times 25) = 0{,}506$, $T_p = 350\sqrt{0{,}506 - 0{,}25} \approx 177\text{ }^\circ\text{C}$. Rekomendasi: gunakan kawat <em>low-hydrogen</em> (H5), bersihkan kampuh, lakukan <em>preheat</em> terukur (~125–175 °C sesuai standar resmi), dan inspeksi NDT tertunda 24–48 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Ilustrasi edukatif; prosedur produksi wajib mengikuti kualifikasi PQR sesuai kode berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan Blueprint Buku 32. [Rujukan: Kou (2020), Bab 16; Easterling (1992), Bab 1 & 3]</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $t_{8/5} = 4{,}7\text{ s}$ pada $CE = 0{,}45\%$ aman tanpa <em>preheat</em>.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Glosarium Cepat Istilah HAZ dan Transformasi Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Glosarium Cepat Istilah HAZ dan Transformasi Fasa: Merangkum definisi singkat istilah kunci siklus termal dan sub-zona HAZ hingga Menutup buku dengan menghubungkan konsep pengerasan HAZ ke pengujian <em>hardenability</em> (Uji Jominy, Buku 33) dan sistem klasifikasi baja (Buku 34).</p>
<details>
<summary><h3>A. Istilah Termal dan Zona Geometri Las</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Merangkum definisi singkat istilah kunci siklus termal dan sub-zona HAZ. Batas: Bukan kamus standar pengelasan menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum definisi singkat istilah kunci siklus termal dan sub-zona HAZ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$HI$ (<em>heat input</em>): energi busur efektif per mm panjang las.</li>
    <li>$t_{8/5}$: waktu pendinginan dari 800 °C ke 500 °C.</li>
    <li>CGHAZ, FGHAZ, ICHAZ, SCHAZ, dan PMZ.</li>
    <li><em>Combined thickness</em>: jumlah ketebalan seluruh pelat yang bertemu di sambungan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseragaman istilah memudahkan komunikasi akurat antara insinyur desain, pengawas las, dan juru las di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh istilah mengacu pada konvensi AWS A3.0 dan EN ISO 17659.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh cepat: bila laporan lab menyebut 'retak di CGHAZ', artinya retak berada di pita butir kasar tepat di luar batas fusi. Latihan: sebutkan arti singkatan ICCGHAZ. Jawaban: <em>Intercritically Reheated Coarse-Grained HAZ</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan kamus standar pengelasan menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Mendampingi seluruh Bab 1 hingga Bab 16. [Rujukan: Kou (2020); Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut seluruh zona di luar logam las secara kabur sebagai 'baja panas' tanpa membedakan sub-zona.</p>
</details>
<details>
<summary><h3>B. Istilah Fasa dan Mikrostruktur Baja</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menyediakan definisi ringkas fasa-fasa penting baja pada diagram Fe-C dan <em>weld-CCT</em>. Batas: Khusus baja karbon dan paduan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan definisi ringkas fasa-fasa penting baja pada diagram Fe-C dan <em>weld-CCT</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Austenit ($\gamma$): fasa FCC suhu tinggi pelarut karbon tinggi.</li>
    <li>Ferit ($\alpha$): fasa BCC lunak; <em>acicular ferrite</em> memiliki ketangguhan tertinggi.</li>
    <li>Bainit atas vs bainit bawah serta konstituen M-A (<em>martensite-austenite</em>).</li>
    <li>Martensit: fasa BCT sangat keras terbentuk tanpa difusi di bawah $M_s$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memahami nama dan sifat mekanis dasar tiap fasa memudahkan pembaca menafsirkan laporan uji metalografi laboratorium.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suhu kritis utama: $A_{c1}$ (awal pembentukan austenit saat pemanasan), $A_{c3}$ (austenitisasi penuh), $M_s$ (awal martensit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kehadiran fraksi tinggi martensit tak ter-temper disertai kekerasan &gt;350 HV selalu menjadi sinyal kewaspadaan retak dingin. Latihan: fasa mana yang memiliki struktur kristal BCT? Jawaban: martensit.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus baja karbon dan paduan rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum istilah inti Bab 2–4. [Rujukan: Callister & Rethwisch (2018), Bab 9–10]</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara istilah <em>pearlite</em> (campuran lamelar ferit+sementit) dengan <em>bainite</em> atau <em>martensite</em>.</p>
</details>
<details>
<summary><h3>C. Istilah Cacat Retak dan Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Merangkum istilah teknis retak dingin, retak panas, kekangan, dan penggetasan. Batas: Tidak mencakup cacat non-retak seperti porositas atau <em>slag inclusion</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum istilah teknis retak dingin, retak panas, kekangan, dan penggetasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>HIC / <em>cold cracking</em> / <em>delayed cracking</em>: retak akibat hidrogen di suhu rendah.</li>
    <li><em>Solidification cracking</em>: retak panas garis tengah logam las saat pembekuan.</li>
    <li><em>Liquation cracking</em>: retak panas batas butir di PMZ.</li>
    <li><em>Reheat cracking</em> dan <em>temper embrittlement</em>: cacat terkait PWHT baja paduan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penamaan cacat yang tepat langsung mengarahkan insinyur pada akar masalah yang benar dan mencegah tindakan perbaikan keliru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan lokasi + suhu kejadian + waktu muncul untuk klasifikasi akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menyebut <em>centerline crack</em> sebagai retak hidrogen adalah kesalahan diagnosis fatal yang berujung pada pemilihan obat yang salah (<em>preheat</em> tinggi). Latihan: retak mana yang terjadi pada suhu di bawah 200 °C? Jawaban: retak dingin (HIC).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup cacat non-retak seperti porositas atau <em>slag inclusion</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum istilah inti Bab 6–10 dan 12. [Rujukan: Kou (2020), Bab 11–12 & 16]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut semua retak las secara umum sebagai 'retak las biasa' tanpa spesifikasi jenis.</p>
</details>
<details>
<summary><h3>D. Istilah Pengendalian Termal dan Pengujian</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Merangkum istilah kunci <em>preheat</em>, <em>interpass</em>, <em>post-heating</em>, PWHT, dan uji laboratorium. Batas: Tidak menggantikan pedoman AWS/ASME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum istilah kunci <em>preheat</em>, <em>interpass</em>, <em>post-heating</em>, PWHT, dan uji laboratorium.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Preheat</em> ($T_0$): suhu awal minimum sebelum pengelasan.</li>
    <li><em>Interpass temperature</em>: batas suhu di antara lintasan <em>multipass</em>.</li>
    <li><em>Post-heating</em>: penahanan ~200–300 °C sesaat setelah las untuk mengusir hidrogen.</li>
    <li>PWHT, <em>temper bead</em>, HV10, Charpy V-Notch, Tekken, dan NDT tertunda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Istilah-istilah ini adalah komponen utama yang selalu tercantum dalam dokumen <em>Welding Procedure Specification</em> (WPS).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap prosedur menguji HV10 dan Charpy pada lokasi yang diwajibkan kode proyek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membaca WPS dengan cermat memungkinkan inspektur memastikan suhu <em>preheat</em> dan <em>interpass</em> selalu berada di dalam jendela aman. Latihan: apa kepanjangan PWHT? Jawaban: <em>Post-Weld Heat Treatment</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pedoman AWS/ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum istilah Bab 8, 10, 11, dan 13. [Rujukan: Kou (2020), Bab 16; Easterling (1992)]</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>post-heating</em> (250 °C untuk buang hidrogen) dengan PWHT (600 °C untuk <em>stress relief</em> dan <em>tempering</em>).</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku Berikutnya: Hardenability dan Teori Baja</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Menutup buku dengan menghubungkan konsep pengerasan HAZ ke pengujian <em>hardenability</em> (Uji Jominy, Buku 33) dan sistem klasifikasi baja (Buku 34). Batas: Menutup keseluruhan Blueprint Buku 32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup buku dengan menghubungkan konsep pengerasan HAZ ke pengujian <em>hardenability</em> (Uji Jominy, Buku 33) dan sistem klasifikasi baja (Buku 34).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan langsung antara kurva CCT <em>weld</em> (Buku 32) dan kurva <em>hardenability</em> Jominy (Buku 33).</li>
    <li>Bagaimana unsur paduan Mn, Cr, Mo, B mengatur kedalaman pengerasan penampang tebal.</li>
    <li>Kaitan komposisi baja karbon–paduan (Buku 34) terhadap mampu las (<em>weldability</em>).</li>
    <li>Saran rujukan bacaan lanjutan untuk studi mendalam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menguasai HAZ dan retak dingin (Buku 32), <em>hardenability</em> (Buku 33), serta teori baja karbon–paduan (Buku 34) membentuk fondasi utuh metalurgi fisik terapan bagi insinyur teknik mesin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur belajar seri: transformasi las (Buku 32) -> kedalaman pengerasan/Jominy (Buku 33) -> seleksi kelas baja (Buku 34).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Buku 33 berikutnya, pembaca akan melihat bagaimana uji Jominy mengukur secara kuantitatif pengaruh unsur paduan yang sama (Mn, Cr, Mo, B) terhadap kedalaman pengerasan saat <em>quenching</em>. Latihan: sebutkan perbedaan utama antara <em>hardness</em> (kekerasan puncak) dan <em>hardenability</em> (kemampuan mengeras dalam). Jawaban: <em>hardness</em> ditentukan oleh kadar karbon, sedangkan <em>hardenability</em> ditentukan oleh unsur paduan dan ukuran butir.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup keseluruhan Blueprint Buku 32.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi menuju Blueprint Buku 33 dan Buku 34. [Rujukan: Callister & Rethwisch (2018), Bab 11; Kou (2020)]</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memahami <em>hardenability</em> baja tanpa terlebih dahulu menguasai diagram CCT dan transformasi martensit.</p>
</details>
</details>
