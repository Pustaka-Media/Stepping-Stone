<h1>Gaya Lorentz dan Gerak Muatan: Lintasan di dalam Medan</h1>

<p><strong>Identitas Buku:</strong> Bidang <code>03. FISIKA</code> · Cabang <code>02. Elektromagnetisme</code> · Rumpun <code>Elektrodinamika Klasik dan Relativistik</code> · Nomor <code>04</code> (Master Tracker Baris 66, No 59) · Bahasa: Bahasa Indonesia baku · Konvensi satuan: SI 2019 / CODATA 2022.</p>

<p><strong>Batas Cakupan:</strong> Gaya Lorentz $\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$; penyederhanaan satu dimensi (1D) dan lintasan parabola dua dimensi (2D) di medan listrik homogen; gerak melingkar seragam, jari-jari Larmor, dan frekuensi siklotron; gerakan heliks tiga dimensi; medan silang $\mathbf{E} \times \mathbf{B}$, selektor kecepatan Wien, sikloida, dan trokoida; efek Hall klasik; aplikasi tabung sinar katoda (CRT), spektrograf massa pengantar (Thomson, Dempster, Bainbridge), serta prinsip siklotron klasik dan batas nonrelativistiknya; pengantar drift gradien/kelengkungan, cermin magnetik dasar, dan simulasi numerik lintasan (Euler, Boris, RK4). <strong>TIDAK</strong> membahas penurunan hukum Maxwell (milik Buku 02), teori potensial/<em>gauge</em> (milik Buku 03), radiasi Liénard–Wiechert dan radiasi dipol (milik Buku 05–06), kovariansi relativistik penuh (milik Buku 07), mekanika klasik rinci (milik cabang Mekanika Klasik), maupun desain partikel berenergi tinggi, betatron, synchrotron, dan akselerator modern (milik Buku 08).</p>

<p><strong>Konstanta Acuan Utama (CODATA 2022 / NIST SP 959, Mei 2024):</strong> Muatan elementer $e = 1{,}602176634\times 10^{-19}\,\mathrm{C}$ (eksak); laju cahaya $c = 299792458\,\mathrm{m\,s^{-1}}$ (eksak); massa elektron $m_e = 9{,}1093837139(28)\times 10^{-31}\,\mathrm{kg}$ ($0{,}51099895069\,\mathrm{MeV}/c^2$); massa proton $m_p = 1{,}67262192595(52)\times 10^{-27}\,\mathrm{kg}$ ($938{,}272089\,\mathrm{MeV}/c^2$); satuan massa atom terpadu $u = 1{,}66053906892(52)\times 10^{-27}\,\mathrm{kg}$ ($931{,}49410372\,\mathrm{MeV}/c^2$); permitivitas vakum $\varepsilon_0 = 8{,}8541878188(14)\times 10^{-12}\,\mathrm{F\,m^{-1}}$; permeabilitas vakum $\mu_0 = 1{,}25663706127(20)\times 10^{-6}\,\mathrm{N\,A^{-2}}$.</p>

<h2>Daftar Bab Buku 04</h2>

<details>
<summary><h2>Bab 1: Peta Gaya Lorentz dan Kedudukan Dinamika Muatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan bentuk hukum gaya Lorentz dalam satuan SI, konvensi vektor dan kerangka acuan inersia, pembedaan gaya listrik terhadap gaya magnetik, serta batas cakupan Buku 04 terhadap buku-buku tetangga pada rumpun Elektrodinamika Klasik dan Relativistik.</p>

  <details>
  <summary><h3>A. Bentuk Vektor Hukum Gaya Lorentz dalam Satuan SI</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan gaya Lorentz total dan menegaskan makna fisik tiap variabelnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan hukum gaya Lorentz total dalam bentuk vektor dan skalar per komponen, serta mengidentifikasi satuan SI setiap besaran tanpa kekeliruan konvensi.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi gaya Lorentz menjadi kontribusi medan listrik dan magnetik; sifat linearitas terhadap muatan uji $q$; prinsip superposisi gaya dari sumber medan eksternal; konvensi tangan kanan untuk hasil kali silang $\mathbf{v} \times \mathbf{B}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya Lorentz $\mathbf{F}$ ($\mathrm{N}$), muatan uji $q$ ($\mathrm{C}$), medan listrik $\mathbf{E}$ ($\mathrm{V\,m^{-1}}$ atau $\mathrm{N\,C^{-1}}$), kecepatan partikel $\mathbf{v}$ ($\mathrm{m\,s^{-1}}$), dan rapat fluks magnetik $\mathbf{B}$ ($\mathrm{T} = \mathrm{N\,s\,C^{-1}\,m^{-1}}$). Rujukan konvensi: Griffiths (2023, Bab 5) dan CODATA 2022. Rujukan: Griffiths (2023, Bab 5); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan dasar: $\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B})$. Komponen Kartesius: $F_x = q(E_x + v_y B_z - v_z B_y)$, $F_y = q(E_y + v_z B_x - v_x B_z)$, $F_z = q(E_z + v_x B_y - v_y B_x)$. Langkah analisis: (1) tetapkan sistem sumbu tangan kanan, (2) tentukan tanda $q$, (3) evaluasi $\mathbf{v} \times \mathbf{B}$ dengan determinan $3\times 3$, (4) jumlahkan dengan $q\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion bermuatan $q = +2e = 3{,}204\times 10^{-19}\,\mathrm{C}$ bergerak dengan $\mathbf{v} = (1{,}5\hat{\mathbf{i}} - 0{,}8\hat{\mathbf{j}})\times 10^5\,\mathrm{m\,s^{-1}}$ dalam $\mathbf{E} = 400\hat{\mathbf{k}}\,\mathrm{V\,m^{-1}}$ dan $\mathbf{B} = 0{,}05\hat{\mathbf{k}}\,\mathrm{T}$. Hasil $\mathbf{v}\times\mathbf{B} = (-4{,}0\hat{\mathbf{i}} - 7{,}5\hat{\mathbf{j}})\times 10^3\,\mathrm{V\,m^{-1}}$, sehingga $\mathbf{F} = (-1{,}28\hat{\mathbf{i}} - 2{,}40\hat{\mathbf{j}} + 0{,}128\hat{\mathbf{k}})\times 10^{-15}\,\mathrm{N}$. Latihan: Ulangi untuk elektron ($q = -e$) dengan arah $\mathbf{v}$ dibalik dan periksa perubahan tanda tiap komponen.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada partikel titik uji dalam medan eksternal yang diketahui; belum memasukkan gaya balik radiasi maupun derivasi hukum Maxwell sumber medan (milik Buku 02).</p>
  <h4>Keterkaitan</h4><p>Berlandaskan peta sejarah pada Buku 01 dan menjadi persamaan gerak utama bagi seluruh Bab 2–18 Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan $\mathbf{v} \times \mathbf{B}$ menjadi $\mathbf{B} \times \mathbf{v}$ sehingga tanda komponen magnetik terbalik, atau mengabaikan tanda negatif muatan elektron.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan Skala Gaya Listrik dan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan besar kontribusi $q\mathbf{E}$ dan $q\mathbf{v}\times\mathbf{B}$ pada berbagai rezim kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memperkirakan dominasi gaya listrik atau magnetik menggunakan rasio tak berdimensi $vB/E$ dan konstanta CODATA 2022.</p>
  <h4>Poin bahasan</h4><p>Analisis dimensi gaya Lorentz; perbandingan $F_e = |q|E$ dan $F_m = |q|vB\sin\theta$; peran laju cahaya $c$ sebagai skala pembanding dalam satuan SI ($E/B$ berdimensi kecepatan); dominasi magnetik pada plasma dan spektrometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio gaya $\eta = F_m/F_e = (vB\sin\theta)/E$ (tak berdimensi); kecepatan karakteristik $v_c = E/B$ ($\mathrm{m\,s^{-1}}$); muatan elementer eksak $e = 1{,}602176634\times 10^{-19}\,\mathrm{C}$ (NIST SP 959, CODATA 2022). Rujukan: Griffiths (2023, Bab 5); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung $F_e = |q|E$, (2) hitung $F_m = |q|vB\sin\theta$, (3) tentukan $\eta = F_m/F_e$. Bila $\eta \ll 1$, medan listrik mendominasi; bila $\eta \gg 1$, lintasan dikendalikan oleh medan magnetik; bila $\eta = 1$ dan $\mathbf{E} \perp \mathbf{B}$, keduanya dapat saling meniadakan (dibahas di Bab 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron bergerak tegak lurus terhadap $B = 4{,}0\,\mathrm{mT}$ dan $E = 2500\,\mathrm{V\,m^{-1}}$ pada laju $v = 3{,}0\times 10^6\,\mathrm{m\,s^{-1}}$. Diperoleh $F_e = 4{,}005\times 10^{-16}\,\mathrm{N}$ dan $F_m = 1{,}923\times 10^{-15}\,\mathrm{N}$, sehingga $\eta = 4{,}80$ (gaya magnetik mendominasi hampir lima kali lipat). Latihan: Tentukan laju minimum elektron agar $F_m$ menyamai $F_e$ bila sudut antara $\mathbf{v}$ dan $\mathbf{B}$ adalah $30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transformasi Lorentz antar-pengamat yang mengubah $E$ menjadi $B$ (cakupan Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Subbab 1A menuju pemisahan kasus listrik murni (Bab 2–3), magnetik murni (Bab 4–6), dan medan silang (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan gaya magnetik selalu lebih kecil daripada gaya listrik tanpa menghitung rasio $vB/E$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Dari Hukum Gaya Ampère dan Lorentz (1895) ke Paradigma Muatan Uji</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri asal-usul historis konsep gaya pada muatan bergerak dalam kerangka elektrodinamika klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan transisi konseptual dari gaya pada kawat berarus menuju gaya Lorentz pada pembawa muatan mikroskopis.</p>
  <h4>Poin bahasan</h4><p>Peran eksperimen Oersted dan Ampère (1820-an); sintesis Hendrik Antoon Lorentz (1895) tentang gaya pada elektron bermuatan bergerak; eksperimen sinar katoda J. J. Thomson (1897) yang mengukur rasio $e/m_e$; konsistensi gaya kawat $I\mathbf{L}\times\mathbf{B}$ sebagai jumlah gaya Lorentz mikroskopis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat arus $\mathbf{J} = nq\mathbf{v}_d$ ($\mathrm{A\,m^{-2}}$), rapat muatan $\rho = nq$ ($\mathrm{C\,m^{-3}}$), kerapatan gaya Lorentz $\mathbf{f} = \rho\mathbf{E} + \mathbf{J}\times\mathbf{B}$ ($\mathrm{N\,m^{-3}}$). Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan jembatan makroskopik-mikroskopik: untuk $n$ pembawa per satuan volume dengan kecepatan hanyut $\mathbf{v}_d$ pada segmen kawat berpenampang $A$ dan panjang $L$, $N = nAL$ dan $\mathbf{F} = N q\mathbf{v}_d\times\mathbf{B} = (nqv_d A) L\,\hat{\mathbf{v}}_d\times\mathbf{B} = I\mathbf{L}\times\mathbf{B}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat tembaga ($n = 8{,}49\times 10^{28}\,\mathrm{m^{-3}}$) berpenampang $A = 2{,}0\,\mathrm{mm^2}$ mengalirkan arus $I = 4{,}0\,\mathrm{A}$. Kecepatan hanyut elektron $v_d = I/(neA) = 1{,}47\times 10^{-4}\,\mathrm{m\,s^{-1}}$. Gaya magnetik per elektron pada $B = 0{,}50\,\mathrm{T}$ tegak lurus kawat hanya $1{,}18\times 10^{-23}\,\mathrm{N}$, namun terakumulasi pada $nA = 1{,}70\times 10^{23}\,\mathrm{m^{-1}}$ elektron menjadi $2{,}00\,\mathrm{N\,m^{-1}}$. Latihan: Hitung gaya per meter kawat untuk $I = 10\,\mathrm{A}$ dan sudut $60^\circ$ terhadap $\mathbf{B} = 0{,}30\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara panjang kronologi sejarah Maxwell sebelum 1895 (sudah dibahas di Buku 01).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan mikroskopis bagi pembahasan efek Hall pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan kecepatan hanyut elektron ($\sim 10^{-4}\,\mathrm{m\,s^{-1}}$) dengan kecepatan termal Fermi ($\sim 10^6\,\mathrm{m\,s^{-1}}$) atau laju rambat sinyal listrik.</p>
  </details>

  <details>
  <summary><h3>D. Asumsi Partikel Uji, Syarat Nonrelativistik, dan Konsekuensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas validitas persamaan gerak Newton–Lorentz bagi partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguji kapan pendekatan nonrelativistik ($v \ll c$) dan pengabaian radiasi serta gaya diri masih sah secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Asumsi medan latar tidak terganggu oleh muatan uji; kriteria nonrelativistik berdasarkan faktor Lorentz $\gamma = (1 - v^2/c^2)^{-1/2}$; ambang energi kinetik untuk elektron ($m_e c^2 = 0{,}511\,\mathrm{MeV}$) versus proton ($m_p c^2 = 938{,}3\,\mathrm{MeV}$); pengabaian gaya gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi diam $m c^2$ ($\mathrm{J}$ atau $\mathrm{MeV}$), faktor Lorentz $\gamma$, galat relatif momentum nonrelativistik $\delta p / p \approx v^2/(2c^2) \approx K/(mc^2)$. Data massa: CODATA 2022 ($m_e = 9{,}1093837139\times 10^{-31}\,\mathrm{kg}$, $m_p = 1{,}67262192595\times 10^{-27}\,\mathrm{kg}$). Rujukan: Griffiths (2023, Bab 5); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan: (1) hitung $\beta = v/c$ dari $K = \frac{1}{2}mv^2$, (2) periksa $\beta^2/2 \lt  0{,}01$ untuk galat kinematik $\lt 1\%$, (3) bandingkan $|q|E$ terhadap $mg$ untuk memastikan gravitasi dapat diabaikan. Untuk elektron, batas $\beta = 0{,}14$ bersesuaian dengan $K \approx 5\,\mathrm{keV}$; untuk proton, $K \approx 9{,}4\,\mathrm{MeV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron pada tabung sinar katoda dipercepat oleh $V_a = 1200\,\mathrm{V}$ memiliki $v = 2{,}055\times 10^7\,\mathrm{m\,s^{-1}}$, sehingga $\beta = 0{,}0685$ dan $\gamma = 1{,}00236$ (galat nonrelativistik hanya $0{,}24\%$). Rasio $eE/(m_e g)$ untuk $E = 100\,\mathrm{V\,m^{-1}}$ adalah $1{,}79\times 10^{12}$. Latihan: Tentukan tegangan pemercepat maksimum bagi elektron agar $\gamma \le 1{,}01$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi penuh relativistik untuk gerak bermuatan dibahas secara khusus pada batas siklotron (Bab 14) dan kovariansi penuh diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Bab 10 (CRT) dan Bab 14 (batas nonrelativistik siklotron).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus nonrelativistik $v = \sqrt{2eV/m_e}$ untuk elektron berenergi ratusan keV atau MeV yang sudah mendekati $c$.</p>
  </details>

  <details>
  <summary><h3>E. Batas Cakupan Buku 04 dalam Peta Rumpun Elektrodinamika</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi Buku 04 relatif terhadap Buku 01–09 agar tidak terjadi tumpang tindih bahasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih buku yang tepat dalam rumpun Elektrodinamika Klasik dan Relativistik sesuai pertanyaan fisis yang dihadapi.</p>
  <h4>Poin bahasan</h4><p>Pembedaan ranah: formulasi hukum medan (Buku 02), potensial skalar/vektor dan gauge (Buku 03), dinamika lintasan partikel uji (Buku 04), radiasi muatan dipercepat dan potensial Liénard–Wiechert (Buku 05), radiasi dipol (Buku 06), transformasi relativistik medan (Buku 07), betatron/synchrotron/akselerator (Buku 08), serta desain antena (Buku 09).</p>
  <h4>Definisi &amp; notasi</h4><p>Alur konseptual: Sumber $(\rho,\mathbf{J}) \xrightarrow{\text{Buku 02–03}} (\mathbf{E},\mathbf{B}) \xrightarrow{\text{Buku 04}} \mathbf{r}(t) \xrightarrow{\text{Buku 05–06}} P_{\text{rad}}$. Rujukan: Griffiths (2023, Bab 5); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi masalah: (1) bila medan diberikan dan yang dicari lintasan $\mathbf{r}(t)$ pada $v \ll c$, gunakan Buku 04; (2) bila yang dicari medan dari sumber bergerak, pindah ke Buku 05; (3) bila sistem berupa akselerator cincin berenergi tinggi, pindah ke Buku 08.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kasus penentuan diameter berkas ion $^{20}\mathrm{Ne}^+$ pada spektrograf Bainbridge diselesaikan tuntas di Buku 04 (Bab 12), sedangkan perhitungan rugi radiasi siklotron elektron $50\,\mathrm{MeV}$ pada cincin penyimpanan diarahkan ke Buku 05 dan Buku 08. Latihan: Klasifikasikan empat persoalan (gaya pada elektron CRT, energi foton radiasi dipol, transformasi medan muatan bergerak konstan, dan pemfokusan kuat synchrotron) ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan kembali penurunan hukum Gauss/Faraday/Ampère–Maxwell maupun rancangan teknis magnet akselerator modern.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sekaligus membuka urutan teknis dari gerak 1D (Bab 2) sampai simulasi numerik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan rugi radiasi Larmor secara mendalam ke dalam masalah lintasan dasar nonradiatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Penyederhanaan Satu Dimensi di Medan Listrik Homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji gerak partikel bermuatan ketika medan magnetik nol dan kecepatan awal sejajar dengan medan listrik seragam, mencakup kinematika GLBB muatan, hubungan energi-potensial, waktu tempuh, dan batas praktis elektroda pelat sejajar.</p>

  <details>
  <summary><h3>A. Persamaan Gerak 1D untuk Muatan dalam Medan Listrik Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan percepatan konstan $a_x = qE_x/m$ dan fungsi posisi-kecepatan 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyelesaikan persamaan gerak 1D untuk muatan positif maupun negatif dengan syarat awal $x_0$ dan $v_{0x}$ sembarang.</p>
  <h4>Poin bahasan</h4><p>Hukum II Newton dengan $\mathbf{F} = qE_x\hat{\mathbf{i}}$; percepatan konstan terhadap waktu; ketergantungan tanda percepatan terhadap hasil kali $qE_x$; contoh pemercepatan ion positif vs perlambatan elektron.</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan $a_x$ ($\mathrm{m\,s^{-2}}$), posisi $x(t)$ ($\mathrm{m}$), kecepatan $v_x(t)$ ($\mathrm{m\,s^{-1}}$), medan seragam $E_x$ ($\mathrm{V\,m^{-1}}$), massa partikel $m$ ($\mathrm{kg}$). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah solusi: (1) $m\,\ddot{x} = qE_x \implies a_x = qE_x/m$, (2) integrasi pertama $v_x(t) = v_{0x} + a_x t$, (3) integrasi kedua $x(t) = x_0 + v_{0x}t + \frac{1}{2}a_x t^2$, (4) eliminasi waktu $v_x^2 = v_{0x}^2 + 2a_x(x - x_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dipercepat dari keadaan diam di antara dua pelat sejajar berjarak $d = 0{,}040\,\mathrm{m}$ dengan $E = 5000\,\mathrm{V\,m^{-1}}$. Diperoleh $a_p = 4{,}789\times 10^{11}\,\mathrm{m\,s^{-2}}$, kelajuan akhir $v_p = 1{,}957\times 10^5\,\mathrm{m\,s^{-1}}$, dan waktu tempuh $t_p = 4{,}087\times 10^{-7}\,\mathrm{s}$ ($409\,\mathrm{ns}$). Latihan: Hitung waktu tempuh elektron pada jarak dan medan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Asumsi medan homogen tanpa efek tepi (<em>fringing field</em>); belum membahas gerak 2D atau variasi medan terhadap waktu.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus paling sederhana dari Bab 1 dan dasar bagi penembak elektron CRT (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan tanda negatif $q$ ketika menghitung arah percepatan elektron terhadap arah vektor $\mathbf{E}$.</p>
  </details>

  <details>
  <summary><h3>B. Teorema Usaha-Energi dan Satuan Elektronvolt (eV)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan usaha medan listrik dengan beda potensial dan perubahan energi kinetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menggunakan satuan elektronvolt secara luwes untuk menghitung energi kinetik akhir dan mengonversinya ke joule maupun kelajuan SI.</p>
  <h4>Poin bahasan</h4><p>Definisi usaha $W = q\int \mathbf{E}\cdot d\mathbf{l} = q\Delta V$; konservasi energi mekanik $K + qV = \text{konstan}$; efisiensi satuan $\mathrm{eV}$, $\mathrm{keV}$, dan $\mathrm{MeV}$ dalam fisika atom dan partikel; batas nonrelativistik konversi energi ke kelajuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik $K$ ($\mathrm{J}$ atau $\mathrm{eV}$), beda potensial $V_a = |\Delta V|$ ($\mathrm{V}$), konversi eksak $1\,\mathrm{eV} = 1{,}602176634\times 10^{-19}\,\mathrm{J}$ (CODATA 2022). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan utama: $\Delta K = |q| V_a$. Jika mulai dari diam: $v = \sqrt{2|q|V_a/m}$. Untuk ion bermuatan $Z e$ dan massa $A u$, rasio $v$ terhadap proton pada tegangan yang sama adalah $\sqrt{Z/A}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton pada Subbab 2A melewati beda potensial $V_a = Ed = 200\,\mathrm{V}$, langsung menghasilkan $K = 200\,\mathrm{eV} = 3{,}204\times 10^{-17}\,\mathrm{J}$ tanpa menghitung percepatan dan waktu. Latihan: Sebuah ion $\mathrm{He}^{2+}$ dipercepat oleh $V_a = 1500\,\mathrm{V}$; hitung $K$ dalam $\mathrm{keV}$ dan kelajuan akhirnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan formal potensial listrik dari rapat muatan (dibahas di Buku 03).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 10 (tegangan anoda CRT) dan Bab 11–12 (sumber ion spektrograf).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan massa dengan $e$ saat mengonversi $\mathrm{eV}$ ke $\mathrm{J}$ alih-alih menggunakan $1\,\mathrm{eV} = 1{,}602\times 10^{-19}\,\mathrm{J}$.</p>
  </details>

  <details>
  <summary><h3>C. Pengereman Elektrostatik, Titik Balik, dan Daya Tembus</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis partikel yang masuk melawan arah gaya listrik hingga berhenti sementara lalu berbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan jarak henti, waktu hingga titik balik, dan energi ambang untuk menembus penghalang potensial.</p>
  <h4>Poin bahasan</h4><p>Gerak perlambatan $qE_x v_{0x} \lt  0$; syarat titik balik $v_x(t_b) = 0$; analogi potensial penghalang elektrostatik; prinsip kerja elektroda <em>retarding field analyzer</em> (RFA).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak henti $x_h = m v_{0x}^2/(2|qE_x|)$ ($\mathrm{m}$), waktu balik $t_b = m|v_{0x}|/(|qE_x|)$ ($\mathrm{s}$), potensial henti $V_h = K_0/|q|$ ($\mathrm{V}$). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa tanda kerja gaya listrik $W = qE_x\Delta x$, (2) samakan $K_0 = |q|E_x x_h$ untuk jarak henti, (3) bandingkan $x_h$ dengan jarak elektroda $d$: partikel menembus bila $x_h > d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron berenergi $K_0 = 80\,\mathrm{eV}$ masuk melawan medan penahan $E = 2000\,\mathrm{V\,m^{-1}}$ di antara dua kisi berjarak $d = 0{,}050\,\mathrm{m}$. Jarak henti $x_h = 80/2000 = 0{,}040\,\mathrm{m} \lt  d$, sehingga elektron berbalik sebelum mencapai kisi kedua. Latihan: Tentukan medan maksimum yang masih memungkinkan elektron $80\,\mathrm{eV}$ menembus celah $0{,}050\,\mathrm{m}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model penghalang klasik; tidak membahas penerowongan kuantum.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan simetri waktu pada lintasan 1D dan menjadi bekal analisis penyaringan energi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa setelah berhenti sesaat di $x_h$, partikel mengalami percepatan balik dan kembali ke posisi masuk dengan laju awal.</p>
  </details>

  <details>
  <summary><h3>D. Ruang Muatan Sederhana dan Batas Validitas Medan Konstan</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan medan antarpelat tidak lagi seragam akibat muatan berkas itu sendiri (efek <em>space charge</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kondisi kerapatan arus di mana asumsi medan luar konstan gagal dalam celah elektroda.</p>
  <h4>Poin bahasan</h4><p>Konsep muatan ruang pada berkas padat; bentuk kualitatif hukum Child–Langmuir untuk arus maksimum terbatas muatan ruang; distorsi potensial linear $V(x)$ menjadi cekung; kriteria arus rendah bagi aproksimasi partikel uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat arus batas $J_{\mathrm{CL}} = \frac{4}{9}\varepsilon_0 \sqrt{\frac{2e}{m}} \frac{V_a^{3/2}}{d^2}$ ($\mathrm{A\,m^{-2}}$), permitivitas vakum $\varepsilon_0 = 8{,}8541878188\times 10^{-12}\,\mathrm{F\,m^{-1}}$ (CODATA 2022). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji: hitung $J_{\mathrm{CL}}$ untuk geometri celah $(d, V_a)$ dan bandingkan dengan rapat arus operasional $J = I/A$. Aproksimasi partikel uji sah bila $J \ll J_{\mathrm{CL}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektroda elektron dengan $V_a = 1000\,\mathrm{V}$ dan $d = 0{,}010\,\mathrm{m}$ memiliki $J_{\mathrm{CL}} = 7{,}38\times 10^2\,\mathrm{A\,m^{-2}}$. Berkas CRT berarus $0{,}5\,\mathrm{mA}$ berluas $1\,\mathrm{mm^2}$ ($J = 500\,\mathrm{A\,m^{-2}}$) mulai merasakan efek muatan ruang di dekat katoda. Latihan: Hitung $J_{\mathrm{CL}}$ bila jarak elektroda digandakan menjadi $0{,}020\,\mathrm{m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai uji batas validitas; tidak menurunkan solusi persamaan Poisson–Vlasov lengkap.</p>
  <h4>Keterkaitan</h4><p>Menguji batasan nyata dari asumsi medan eksternal seragam yang dikenalkan pada Subbab 1D dan 2A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan GLBB tetap berlaku tepat pada berkas elektron arus sangat tinggi di dekat katoda termionik.</p>
  </details>

  <details>
  <summary><h3>E. Medan Listrik Berubah terhadap Waktu secara 1D</h3></summary>
  <p><strong>Catatan:</strong> Memperluas model 1D ke medan listrik harmonik $E_x(t) = E_0\sin(\omega t + \phi_0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengintegralkan percepatan sinusoidal dan menjelaskan perbedaan fase antara medan, kecepatan, dan posisi.</p>
  <h4>Poin bahasan</h4><p>Integrasi langsung $\ddot{x} = (qE_0/m)\sin(\omega t + \phi_0)$; osilasi harmonik terpaksa tanpa redaman; syarat fase awal agar tidak terjadi drift sekuler; energi kinetik rata-rata (energi ponderomotif dasar).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo medan $E_0$ ($\mathrm{V\,m^{-1}}$), frekuensi sudut $\omega$ ($\mathrm{rad\,s^{-1}}$), fase awal $\phi_0$ ($\mathrm{rad}$), amplitudo simpangan $x_m = |q|E_0/(m\omega^2)$ ($\mathrm{m}$). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi umum: $v_x(t) = v_{0x} + \frac{qE_0}{m\omega}[\cos\phi_0 - \cos(\omega t + \phi_0)]$. Energi osilasi rata-rata (ponderomotif): $U_p = q^2 E_0^2 / (4m\omega^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron dalam medan RF $E_0 = 1000\,\mathrm{V\,m^{-1}}$ pada frekuensi $f = 100\,\mathrm{MHz}$ ($\omega = 6{,}283\times 10^8\,\mathrm{rad\,s^{-1}}$) memiliki amplitudo simpangan $x_m = 0{,}446\,\mathrm{mm}$. Latihan: Hitung energi ponderomotif $U_p$ dalam satuan $\mathrm{eV}$ pada parameter yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perambatan gelombang elektromagnetik spasial (Buku 02/06) ataupun medan RF dalam rongga akselerator (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi medan bolak-balik yang diperlukan pada celah dee siklotron (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku konstanta $\cos\phi_0$ dalam kecepatan sehingga luput memprediksi hanyutan (<em>drift</em>) linear partikel.</p>
  </details>

  <details>
  <summary><h3>F. Studi Kasus Mini: Pengukuran Rasio Waktu Tempuh Ion (TOF) 1D</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kinematika 1D pada prinsip spektrometer massa waktu tempuh (<em>Time-of-Flight</em>) sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menentukan massa ion dari waktu tempuh di zona bebas medan setelah dipercepat oleh tegangan $V_a$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan ion ringan dan berat oleh beda waktu tiba; hubungan $t = L\sqrt{m/(2qV_a)}$; keuntungan TOF untuk molekul berat; batas resolusi akibat sebaran energi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang tabung drift $L$ ($\mathrm{m}$), waktu tempuh $t$ ($\mathrm{s}$), resolusi massa $m/\Delta m = t/(2\Delta t)$ (tak berdimensi). Rujukan: Purcell & Morin (2013, Bab 2–3); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung kecepatan akhir dari $V_a$, (2) tentukan waktu tempuh di ruang bebas medan sepanjang $L$, (3) hitung selisih $\Delta t$ antar-isotop dengan $\Delta t/t \approx \Delta m/(2m)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion $\mathrm{Na}^+$ ($22{,}99\,u$) dan $\mathrm{K}^+$ ($39{,}10\,u$) dipercepat oleh $V_a = 2000\,\mathrm{V}$ ke tabung $L = 1{,}00\,\mathrm{m}$. Diperoleh $t_{\mathrm{Na}} = 7{,}72\,\mu\mathrm{s}$ dan $t_{\mathrm{K}} = 10{,}07\,\mu\mathrm{s}$ (selisih $2{,}35\,\mu\mathrm{s}$). Latihan: Hitung selisih waktu tiba bagi ion $^{12}\mathrm{C}^+$ dan $^{13}\mathrm{C}^+$ pada alat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup geometri TOF linear 1D ideal tanpa reflektron atau koreksi medan tunda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan metode spektrometri sebelum masuk ke spektrograf magnetik (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor linear $m$ alih-alih akar $\sqrt{m}$ saat membandingkan waktu tempuh dua ion bermuatan sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pembelokan Dua Dimensi dan Kinematika Parabola</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas gerak dalam medan listrik seragam ke dua dimensi ketika kecepatan awal tegak lurus atau miring terhadap medan, menghasilkan lintasan parabola yang menjadi inti pembelokan elektrostatik.</p>

  <details>
  <summary><h3>A. Lintasan Parabola Muatan di Medan Listrik Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan lintasan $y(x)$ untuk partikel yang ditembakkan tegak lurus terhadap medan $\mathbf{E} = E_y\hat{\mathbf{j}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa lintasan di dalam zona pelat defleksi berbentuk parabola dan menghitung simpangan serta sudut keluarnya.</p>
  <h4>Poin bahasan</h4><p>Superposisi gerak lurus beraturan ($x$) dan GLBB ($y$); parameter waktu transit $t = x/v_0$; sudut pembelokan $\alpha$ di tepi keluar pelat; titik potong garis singgung keluar pada pusat pelat ($x = L/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan awal $v_0$ ($\mathrm{m\,s^{-1}}$), panjang pelat $L$ ($\mathrm{m}$), jarak antarpelat $d$ ($\mathrm{m}$), simpangan vertikal $y$ ($\mathrm{m}$), sudut belok $\alpha$ ($\mathrm{rad}$ atau derajat). Rujukan: Griffiths (2023, Bab 2 & 5); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan lintasan: $y(x) = \frac{qE_y}{2m v_0^2} x^2$. Kemiringan di ujung pelat: $\tan\alpha = \left.\frac{dy}{dx}\right|_{x=L} = \frac{qE_y L}{m v_0^2} = \frac{2y(L)}{L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron ($K_0 = 1000\,\mathrm{eV}$, $v_0 = 1{,}876\times 10^7\,\mathrm{m\,s^{-1}}$) melewati pelat sepanjang $L = 0{,}040\,\mathrm{m}$ dengan $E_y = 5000\,\mathrm{V\,m^{-1}}$. Simpangan saat keluar adalah $y(L) = 2{,}00\,\mathrm{mm}$ dan sudut keluar $\alpha = 5{,}71^\circ$. Latihan: Hitung besar $E_y$ agar elektron tersebut menyentuh tepi pelat atas jika $d = 10\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi medan listrik di sekitar $x = 0$ dan $x = L$.</p>
  <h4>Keterkaitan</h4><p>Merupakan perluasan langsung dari Bab 2A menuju geometri pelat defleksi CRT pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis $y(L) = \frac{1}{2}a t^2$ dengan $t = L/v_0$ lalu lupa mengganti $v_0^2$ saat menyatakan hasil dalam tegangan pemercepat $V_a$.</p>
  </details>

  <details>
  <summary><h3>B. Simpangan Total pada Layar Bebas Medan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan fase parabola dalam pelat dengan gerak lurus seragam menuju layar pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menurunkan rumus simpangan total $Y$ di layar sebagai fungsi $V_d, V_a, L, d$, dan jarak layar $D$.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas posisi dan kecepatan di $x = L$; gerak lurus pada zona drift sepanjang $D$; sensitivitas defleksi elektrostatik $S_E = Y/V_d$; independensi simpangan terhadap rasio $q/m$ pada defleksi elektrostatik murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan defleksi $V_d = E_y d$ ($\mathrm{V}$), tegangan pemercepat $V_a$ ($\mathrm{V}$), jarak dari ujung pelat ke layar $D$ ($\mathrm{m}$), sensitivitas defleksi $S_E$ ($\mathrm{m\,V^{-1}}$). Rujukan: Griffiths (2023, Bab 2 & 5); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus total: $Y = \frac{V_d L}{2 d V_a}\left(\frac{L}{2} + D\right)$. Faktor $q/m$ saling meniadakan karena $v_0^2 = 2qV_a/m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_a = 2000\,\mathrm{V}$, $L = 0{,}030\,\mathrm{m}$, $d = 0{,}010\,\mathrm{m}$, dan $D = 0{,}200\,\mathrm{m}$, sensitivitas defleksi adalah $S_E = 1{,}613\times 10^{-4}\,\mathrm{m\,V^{-1}}$ ($0{,}161\,\mathrm{mm\,V^{-1}}$). Latihan: Hitung tegangan $V_d$ yang diperlukan untuk menggeser titik di layar sejauh $2{,}5\,\mathrm{cm}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan efek pembelokan akibat medan magnetik bumi maupun fokus berkas.</p>
  <h4>Keterkaitan</h4><p>Diterapkan secara spesifik pada tabung sinar katoda (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengukur $D$ dari pusat pelat tetapi tetap menambahkan suku $L/2$ ke dalam tanda kurung (penghitungan ganda).</p>
  </details>

  <details>
  <summary><h3>C. Sudut Tembak Miring dan Pembentukan Jangkauan Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gerak parabola muatan dengan sudut elevasi awal $\theta_0$ terhadap sumbu pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan tinggi maksimum, jangkauan horizontal, dan kondisi optimum untuk pendaratan ion pada detektor elektrostatik.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi vektor awal $(v_0\cos\theta_0, v_0\sin\theta_0)$; persamaan lintasan umum; analogi gerak peluru gravitasi dengan penggantian $g \to |qE|/m$; pemfokusan sudut orde pertama pada penganalisis pelat sejajar $45^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut peluncuran $\theta_0$ ($\mathrm{rad}$), jangkauan $R = (m v_0^2 \sin 2\theta_0)/|qE|$ ($\mathrm{m}$), tinggi puncak $h_{\max} = (m v_0^2 \sin^2\theta_0)/(2|qE|)$ ($\mathrm{m}$). Rujukan: Griffiths (2023, Bab 2 & 5); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa arah gaya terhadap $v_{0y}$, (2) hitung waktu kembali ke $y=0$: $t_R = 2v_0\sin\theta_0/|a_y|$, (3) substitusi ke $x = v_0\cos\theta_0\,t_R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion proton ($K_0 = 500\,\mathrm{eV}$) ditembakkan pada $\theta_0 = 45^\circ$ ke dalam medan retarding $E = 2500\,\mathrm{V\,m^{-1}}$. Jangkauan maksimumnya $R = 2K_0/E = 0{,}400\,\mathrm{m}$ dan tinggi maksimum $h_{\max} = 0{,}100\,\mathrm{m}$. Latihan: Tunjukkan bahwa pada $\theta_0 = 45^\circ$, turunan pertama $dR/d\theta_0 = 0$ (dasar pemfokusan sudut spektrometer elektrostatik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi medan tepi maupun ruang muatan pada celah masuk.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi mekanika 2D ke desain penganalisis energi elektrostatik.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $R = v_0^2\sin 2\theta_0/g$ dengan lupa menyertakan faktor $m/|q|$.</p>
  </details>

  <details>
  <summary><h3>D. Energi Kinetik dan Perubahan Kelajuan di Sepanjang Parabola</h3></summary>
  <p><strong>Catatan:</strong> Melacak variasi laju total $v(x)$ akibat kerja medan listrik sepanjang lintasan 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memverifikasi konsistensi antara perhitungan komponen kecepatan dan teorema usaha-energi.</p>
  <h4>Poin bahasan</h4><p>Kekekalan komponen $v_x = v_0$; pertumbuhan $|v_y|$; pertambahan energi kinetik total sama dengan kerja $|qE_y y|$; ketidakkekalan momentum total partikel.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju total $v = \sqrt{v_x^2 + v_y^2}$ ($\mathrm{m\,s^{-1}}$), pertambahan energi $\Delta K = \frac{1}{2}m v_y^2 = q E_y y$ ($\mathrm{J}$). Rujukan: Griffiths (2023, Bab 2 & 5); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi silang: (1) hitung $v_y = a_y t$, (2) hitung $\frac{1}{2}m v_y^2$, (3) bandingkan dengan $q E_y y(L)$; kedua nilai harus identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada contoh Subbab 3A ($K_0 = 1000\,\mathrm{eV}$, $E_y = 5000\,\mathrm{V\,m^{-1}}$, $y(L) = 2{,}00\,\mathrm{mm}$), pertambahan energi elektron adalah $\Delta K = e E_y y = 10{,}0\,\mathrm{eV}$, sehingga $K_{\text{akhir}} = 1010\,\mathrm{eV}$. Latihan: Hitung besar sudut belok menggunakan rasio $\sqrt{\Delta K / K_0}$ dan cocokkan dengan $\tan\alpha$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada medan listrik elektrostatik konservatif.</p>
  <h4>Keterkaitan</h4><p>Mempertegas kontras terhadap gaya magnetik yang tidak mengubah $K$ (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju elektron tetap sama saat dibelokkan oleh pelat elektrostatik sebagaimana halnya dibelokkan oleh magnet.</p>
  </details>

  <details>
  <summary><h3>E. Efek Tepi Pelat dan Batas Aproksimasi Hard-Edge</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesalahan dari model kotak ideal (<em>hard-edge</em>) di ujung pelat defleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kuantitatif mengapa panjang efektif pelat $L_{\mathrm{eff}}$ sedikit lebih besar daripada panjang fisik $L$.</p>
  <h4>Poin bahasan</h4><p>Distribusi medan listrik di sekitar tepi pelat sejajar (efek <em>fringing</em>); konsep panjang efektif $L_{\mathrm{eff}} = L + \Delta L$; syarat geometri $d \ll L$ agar efek tepi kecil; metode koreksi orde pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aspek $d/L$ (tak berdimensi), panjang efektif $L_{\mathrm{eff}} \approx L + c_f d$ dengan $c_f$ bergantung pada geometri pelindung (umumnya orde $0{,}5$–$1$). Rujukan: Griffiths (2023, Bab 2 & 5); Purcell & Morin (2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koreksi: bila $d/L > 0{,}15$, gunakan nilai $L_{\mathrm{eff}}$ hasil pemetaan medan numerik (atau aproksimasi Schwarz–Christoffel) dalam rumus Subbab 3B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat dengan $L = 30\,\mathrm{mm}$ dan $d = 10\,\mathrm{mm}$ ($d/L = 0{,}33$) memiliki koreksi tepi yang dapat meningkatkan simpangan layar hingga $10\%$–$15\%$ dibanding rumus <em>hard-edge</em>. Latihan: Hitung rasio aspek maksimum agar koreksi kasar $d/(2L)$ tetap di bawah $5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan pemetaan konformal Schwarz–Christoffel lengkap.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan rekayasa praktis bagi pengukuran CRT (Bab 10) dan spektrometer (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan akurasi sub-persen dari rumus pelat ideal ketika celah $d$ sebanding dengan panjang pelat $L$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gaya Magnetik Murni dan Invariansi Energi Kinetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengisolasi kontribusi magnetik $\mathbf{F}_m = q\mathbf{v}\times\mathbf{B}$ untuk membuktikan sifat nol-usaha, kekekalan kelajuan, dan arah kelengkungan lintasan tiga dimensi tanpa perubahan energi kinetik.</p>

  <details>
  <summary><h3>A. Sifat Tegak Lurus dan Pembuktian Nol-Usaha Gaya Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar vektor bahwa gaya magnetik tidak pernah melakukan usaha pada muatan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $dK/dt = 0$ langsung dari hukum gaya Lorentz ketika $\mathbf{E} = 0$.</p>
  <h4>Poin bahasan</h4><p>Identitas hasil kali tripel skalar $\mathbf{v}\cdot(\mathbf{v}\times\mathbf{B}) = 0$; daya sesaat $P = \mathbf{F}_m\cdot\mathbf{v} = 0$; kekekalan laju $v = |\mathbf{v}|$ dan energi kinetik $K$ bahkan untuk medan $\mathbf{B}(\mathbf{r})$ tidak seragam statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya mekanik $P = dK/dt$ ($\mathrm{W}$), kelajuan $v$ ($\mathrm{m\,s^{-1}}$), gaya magnetik $\mathbf{F}_m = q\mathbf{v}\times\mathbf{B}$ ($\mathrm{N}$). Rujukan: Griffiths (2023, Bab 5); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: $\frac{dK}{dt} = \frac{d}{dt}\left(\frac{1}{2}m\mathbf{v}\cdot\mathbf{v}\right) = m\mathbf{v}\cdot\mathbf{a} = \mathbf{v}\cdot(q\mathbf{v}\times\mathbf{B}) = 0$. Konsekuensi: $|\mathbf{v}(t)| = v_0$ untuk semua $t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton bergerak dengan laju $4{,}0\times 10^6\,\mathrm{m\,s^{-1}}$ memasuki medan magnetik tidak seragam tetapi statis. Meskipun arah gerak berbelok tajam, energi kinetiknya tetap persis $K = 83{,}6\,\mathrm{keV}$. Latihan: Buktikan bahwa gaya magnetik tidak dapat mengubah energi kinetik dalam kerangka acuan yang sama sekalipun $\mathbf{B}(\mathbf{r})$ bervariasi secara spasial.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku ketika $\mathbf{E} = 0$ (tidak ada medan listrik terinduksi; bila $\partial\mathbf{B}/\partial t \ne 0$, timbul $\mathbf{E}$ induksi yang dibahas di Buku 02 dan Buku 08).</p>
  <h4>Keterkaitan</h4><p>Membedakan secara tajam sifat gaya magnetik dari Bab 2–3 dan mendasari Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya magnetik pada magnet mengangkat paku melakukan usaha secara langsung, padahal yang mengubah energi adalah medan listrik atau gaya mekanik penggerak.</p>
  </details>

  <details>
  <summary><h3>B. Aturan Tangan Kanan, Orientasi Kelengkungan, dan Tanda Muatan</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan penentuan arah belok untuk muatan positif dan negatif pada ruang tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memprediksi arah vektor $\mathbf{F}_m$ secara tepat menggunakan determinan matriks maupun aturan tangan kanan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi determinan $3\times 3$; efek pembalikan tanda untuk $q \lt  0$; deteksi identitas muatan dari arah lengkung jejak di kamar kabut/kamar gelembung; pembedaan rotasi searah vs berlawanan jarum jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis ortonormal kanan $(\hat{\mathbf{i}}, \hat{\mathbf{j}}, \hat{\mathbf{k}})$; aturan $\hat{\mathbf{i}}\times\hat{\mathbf{j}} = \hat{\mathbf{k}}$; tanda $\mathrm{sgn}(q) \in \{+1, -1\}$. Rujukan: Griffiths (2023, Bab 5); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis komponen $\mathbf{v}$ dan $\mathbf{B}$, (2) hitung $\mathbf{w} = \mathbf{v}\times\mathbf{B}$, (3) kalikan dengan tanda $q$ untuk memperoleh arah $\mathbf{a}_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\mathbf{B} = B\hat{\mathbf{k}}$ (keluar bidang halaman) dan elektron ($q=-e$) memasuki bidang dengan $\mathbf{v} = v\hat{\mathbf{i}}$ (ke kanan), maka $\mathbf{v}\times\mathbf{B} = -vB\hat{\mathbf{j}}$, sehingga $\mathbf{F}_m = +evB\hat{\mathbf{j}}$ (membelok ke atas, berlawanan arah jarum jam). Latihan: Tentukan arah belok positron ($q=+e$) yang masuk ke bawah ($-\hat{\mathbf{j}}$) dalam medan masuk bidang ($-\hat{\mathbf{k}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis statistik pelacakan lintasan partikel fisika energi tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang kali dalam geometri siklotron (Bab 13) dan spektrograf massa (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tangan kiri secara keliru untuk muatan positif atau lupa membalik hasil tangan kanan bagi elektron.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi Kecepatan Paralel dan Tegak Lurus terhadap Medan</h3></summary>
  <p><strong>Catatan:</strong> Memecah gerak magnetik 3D menjadi komponen sejajar dan tegak lurus $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memisahkan persamaan gerak menjadi gerak bebas sepanjang $\mathbf{B}$ dan rotasi di bidang tegak lurus $\mathbf{B}$.</p>
  <h4>Poin bahasan</h4><p>Proyeksi vektor $\mathbf{v}_\parallel$ dan $\mathbf{v}_\perp$; bukti $\mathbf{a}_\parallel = 0$ dalam medan seragam; sudut angguk (<em>pitch angle</em>) $\alpha$; invariansi $v_\parallel$ dan $v_\perp$ terpisah ketika $\mathbf{B}$ seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut angguk $\alpha = \arccos(v_\parallel / v)$ ($\mathrm{rad}$), komponen $\mathbf{v}_\parallel = (\mathbf{v}\cdot\hat{\mathbf{b}})\hat{\mathbf{b}}$, komponen $\mathbf{v}_\perp = \mathbf{v} - \mathbf{v}_\parallel$. Rujukan: Griffiths (2023, Bab 5); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) definisikan vektor satuan $\hat{\mathbf{b}} = \mathbf{B}/B$, (2) hitung $v_\parallel = \mathbf{v}\cdot\hat{\mathbf{b}}$, (3) peroleh $v_\perp = |\mathbf{v} - v_\parallel\hat{\mathbf{b}}|$, (4) selesaikan $\dot{\mathbf{v}}_\parallel = 0$ dan $m\dot{\mathbf{v}}_\perp = q\mathbf{v}_\perp\times\mathbf{B}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion memiliki $\mathbf{v} = (3\hat{\mathbf{i}} + 4\hat{\mathbf{j}} + 5\hat{\mathbf{k}})\times 10^5\,\mathrm{m\,s^{-1}}$ dalam $\mathbf{B} = 0{,}2\hat{\mathbf{k}}\,\mathrm{T}$. Didapat $v_\parallel = 5{,}0\times 10^5\,\mathrm{m\,s^{-1}}$, $v_\perp = 5{,}0\times 10^5\,\mathrm{m\,s^{-1}}$, dan sudut angguk $\alpha = 45{,}0^\circ$. Latihan: Tentukan $v_\parallel$, $v_\perp$, dan $\alpha$ untuk $\mathbf{B} = 0{,}2\hat{\mathbf{i}}\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat untuk $\mathbf{B}$ konstan dalam ruang dan waktu.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 4 ke Bab 5 ($v_\parallel = 0$) dan Bab 6 ($v_\parallel \ne 0$).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan laju total $v$ sebagai pengganti $v_\perp$ saat menghitung radius kelengkungan lintasan heliks.</p>
  </details>

  <details>
  <summary><h3>D. Kekekalan Momentum Sudut Kanonik pada Medan Aksisimetris</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan besaran kekekalan kedua selain energi pada medan magnetik seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kekekalan komponen $z$ momentum sudut kanonik $L_{z,\mathrm{can}}$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan momentum mekanik $\mathbf{p} = m\mathbf{v}$ dan momentum kanonik $\mathbf{P} = m\mathbf{v} + q\mathbf{A}$; potensial vektor simetris $\mathbf{A} = \frac{1}{2}\mathbf{B}\times\mathbf{r}$; makna fisis $L_{z,\mathrm{can}}$ sebagai invarian yang berkaitan dengan fluks magnetik dilingkupi orbit.</p>
  <h4>Definisi &amp; notasi</h4><p>Momentum sudut kanonik $L_{z,\mathrm{can}} = m(x v_y - y v_x) + \frac{1}{2}q B(x^2 + y^2)$ ($\mathrm{kg\,m^2\,s^{-1}}$). Rujukan: Griffiths (2023, Bab 5); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: dengan menggunakan persamaan gerak $\ddot{x} = \omega_c v_y$ dan $\ddot{y} = -\omega_c v_x$, hitung $\frac{d}{dt}[m(xv_y - yv_x) + \frac{1}{2}qB(x^2+y^2)] = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah elektron bergerak melingkar berpusat di titik asal dengan radius $r_L$ sehingga $v_\phi = -\omega_c r_L$. Substitusi memberikan $L_{z,\mathrm{can}} = +\frac{1}{2}qBr_L^2$ yang berbeda tanda/besar dari momentum sudut mekanik $-qBr_L^2$. Latihan: Verifikasi bahwa turunan waktu dari $L_{z,\mathrm{can}}$ lenyap untuk lintasan sembarang di bidang $xy$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan secara mendalam transformasi <em>gauge</em> potensial vektor (milik Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teori invarian adiabatik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan momentum sudut mekanik $\mathbf{r}\times m\mathbf{v}$ dengan besaran kekekalan Noether pada kehadiran medan magnetik.</p>
  </details>

  <details>
  <summary><h3>E. Gaya Magnetik sebagai Gaya Sentripetal Murni vs Gaya Normal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konsekuensi kinematik gaya yang selalu tegak lurus lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung radius kelengkungan sesaat $\rho_k$ untuk lintasan muatan pada medan $\mathbf{B}(\mathbf{r})$ tidak seragam.</p>
  <h4>Poin bahasan</h4><p>Percepatan normal $a_n = v^2/\rho_k$; hubungan langsung $\rho_k = mv/(|q|B_\perp)$; pembedaan radius kelengkungan lokal dari pusat orbit tetap; peranan komponen gaya sepanjang lintasan ($a_t = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Radius kelengkungan $\rho_k$ ($\mathrm{m}$), percepatan tangensial $a_t$ ($\mathrm{m\,s^{-2}}$), percepatan normal $a_n$ ($\mathrm{m\,s^{-2}}$). Rujukan: Griffiths (2023, Bab 5); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan $B_\perp$ komponen medan yang tegak lurus terhadap $\mathbf{v}$, (2) hitung $a_n = |q|v B_\perp/m$, (3) peroleh $\rho_k = v^2/a_n = mv/(|q|B_\perp)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron ($v = 1{,}0\times 10^7\,\mathrm{m\,s^{-1}}$) melintas di titik di mana komponen medan tegak lurus adalah $B_\perp = 2{,}0\,\mathrm{mT}$. Radius kelengkungan lokalnya adalah $\rho_k = 28{,}4\,\mathrm{mm}$. Latihan: Jika medan bertambah menjadi $4{,}0\,\mathrm{mT}$ di titik berikutnya, jelaskan perubahan $\rho_k$ dan laju elektron.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan sifat geometris sesaat; gerak drift medan tidak seragam dirinci pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penurunan gerak melingkar seragam di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan lintasan berbelok dengan radius konstan pada daerah yang nilai $B(\mathbf{r})$ berubah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Gerak Melingkar Seragam dan Frekuensi Siklotron</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkhususkan kasus $\mathbf{E} = 0$ dan $\mathbf{v} \perp \mathbf{B}$ untuk menurunkan jari-jari Larmor, frekuensi siklotron, sifat isokronisme nonrelativistik, dan kalibrasi pengukuran $q/m$.</p>

  <details>
  <summary><h3>A. Penurunan Jari-Jari Larmor (Giroradius) Nonrelativistik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara jari-jari lintasan, momentum, muatan, dan medan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung jari-jari orbit melingkar $r_L$ dalam besaran kecepatan $v$ maupun energi kinetik $K$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya sentripetal $mv^2/r_L = |q|vB$; bentuk momentum $r_L = p/(|q|B)$ (kekakuan magnetik / <em>magnetic rigidity</em>); bentuk energi kinetik $r_L = \sqrt{2mK}/(|q|B)$; ketergantungan massa pada energi yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari Larmor $r_L$ ($\mathrm{m}$), momentum $p = mv$ ($\mathrm{kg\,m\,s^{-1}}$), kekakuan magnetik $B\rho = p/|q|$ ($\mathrm{T\,m}$). Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $\mathbf{v}\perp\mathbf{B}$, (2) hitung $v = \sqrt{2K/m}$ bila $K$ diketahui, (3) substitusikan ke $r_L = mv/(|q|B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron berenergi $K = 500\,\mathrm{eV}$ ($v = 1{,}326\times 10^7\,\mathrm{m\,s^{-1}}$) bergerak tegak lurus dalam $B = 0{,}015\,\mathrm{T}$. Jari-jari Larmornya adalah $r_L = 5{,}027\,\mathrm{mm}$ dengan frekuensi siklotron $f_c = 419{,}9\,\mathrm{MHz}$. Latihan: Hitung jari-jari orbit proton pada energi kinetik dan medan magnet yang persis sama.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rezim nonrelativistik ($v \ll c$).</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama bagi spektrograf Dempster/Bainbridge (Bab 11–12) dan siklotron (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Lupa menggandakan nilai jari-jari menjadi diameter ($2r_L$) saat menghitung jarak titik tumbukan detektor.</p>
  </details>

  <details>
  <summary><h3>B. Frekuensi Siklotron dan Sifat Isokronisme</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan independensi periode dan frekuensi orbit terhadap jari-jari maupun laju partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menjelaskan makna fisis isokronisme dan menghitung frekuensi siklotron elektron serta ion.</p>
  <h4>Poin bahasan</h4><p>Frekuensi sudut siklotron $\omega_c = |q|B/m$; frekuensi linear $f_c = |q|B/(2\pi m)$; periode $T_c = 2\pi m/(|q|B)$; rasio $f_{c,e}/f_{c,p} = m_p/m_e \approx 1836{,}15$ (CODATA 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut $\omega_c$ ($\mathrm{rad\,s^{-1}}$), frekuensi siklotron $f_c$ ($\mathrm{Hz}$), periode orbit $T_c$ ($\mathrm{s}$). Nilai acuan: $f_{c,e}/B \approx 27{,}992\,\mathrm{GHz\,T^{-1}}$, $f_{c,p}/B \approx 15{,}245\,\mathrm{MHz\,T^{-1}}$. Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $v = \omega_c r_L$ dan $r_L = mv/(|q|B)$ diperoleh $\omega_c = |q|B/m$, bebas dari $v$ dan $r_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton berada di dalam medan $B = 1{,}20\,\mathrm{T}$. Frekuensi siklotronnya $f_c = 18{,}294\,\mathrm{MHz}$ dan periodenya $T_c = 54{,}662\,\mathrm{ns}$, berlaku sama baik untuk proton $10\,\mathrm{keV}$ maupun $1\,\mathrm{MeV}$. Latihan: Hitung frekuensi siklotron ion $^{12}\mathrm{C}^+$ dalam $B = 0{,}80\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Sifat isokronisme gugur saat energi mulai mendekati energi diam $mc^2$ (dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Merupakan prinsip kunci yang memungkinkan siklotron klasik (Bab 13) menggunakan sumber RF berfrekuensi tetap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap partikel lebih cepat membutuhkan waktu tempuh satu putaran lebih singkat dalam medan magnetik seragam.</p>
  </details>

  <details>
  <summary><h3>C. Solusi Persamaan Diferensial Terkopel di Bidang Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan sistem ODE terkopel $\ddot{x} = \omega_c\dot{y}$ dan $\ddot{y} = -\omega_c\dot{x}$ secara analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperoleh fungsi posisi $(x(t), y(t))$ lengkap untuk posisi awal $(x_0, y_0)$ dan kecepatan awal $(v_{0x}, v_{0y})$ sembarang.</p>
  <h4>Poin bahasan</h4><p>Metode diferensiasi ulang menjadi osilator harmonik sederhana; metode variabel kompleks $\tilde{v} = v_x + iv_y$; identifikasi koordinat pusat pemandu (<em>guiding center</em>) $(X_c, Y_c)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel kompleks $\tilde{v}(t) = v_0 e^{-i\omega_c t + i\phi_0}$; pusat pemandu $X_c = x_0 - v_{0y}/\omega_c$, $Y_c = y_0 + v_{0x}/\omega_c$ (untuk $q > 0$, $\mathbf{B} = B\hat{\mathbf{k}}$). Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) gabungkan persamaan menjadi $\dot{\tilde{v}} = -i\omega_c\tilde{v}$, (2) integralkan untuk $\tilde{v}(t)$, (3) integralkan sekali lagi untuk $\tilde{z}(t) = x(t) + iy(t)$, (4) pisahkan bagian real dan imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton ($\omega_c = 1{,}0\times 10^8\,\mathrm{rad\,s^{-1}}$) mulai dari $(0,0)$ dengan $(v_{0x}, v_{0y}) = (0, 2{,}0\times 10^6)\,\mathrm{m\,s^{-1}}$ dalam $\mathbf{B} = B\hat{\mathbf{k}}$. Pusat orbit berada di $(X_c, Y_c) = (-0{,}020\,\mathrm{m}, 0)$ dan lintasan adalah lingkaran berjari-jari $2{,}0\,\mathrm{cm}$. Latihan: Cari koordinat pusat orbit bila partikel adalah elektron dengan syarat awal yang sama.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada medan seragam konstan; tidak memasukkan suku $\mathbf{E}$ (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan aljabar kompleks untuk gerak sikloida (Bab 8) dan validasi integrator numerik (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Salah menempatkan tanda pusat pemandu sehingga lingkaran hasil analitik tidak melalui posisi awal $(x_0, y_0)$.</p>
  </details>

  <details>
  <summary><h3>D. Kekakuan Magnetik dan Seleksi Momentum pada Pengukuran $q/m$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri orbit setengah lingkaran terhadap penentuan massa atau momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ketidakpastian penentuan $q/m$ dari galat ukur diameter $D$ dan medan $B$.</p>
  <h4>Poin bahasan</h4><p>Definisi kekakuan magnetik $B\rho = p/|q|$; propagasi ralat eksperimen $\delta(q/m)/(q/m)$; keterbatasan sumber partikel yang memiliki sebaran kecepatan; alasan perlunya selektor kecepatan (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter lintasan $D = 2r_L$ ($\mathrm{m}$), ketidakpastian relatif $\delta(q/m)/(q/m) = \sqrt{(2\delta v/v)^2 + (2\delta B/B)^2 + (2\delta D/D)^2}$. Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: nyatakan $q/m = 2v/(BD)$ (atau $q/m = 8V_a/(B^2 D^2)$ bila dipercepat oleh $V_a$), lalu turunkan ralat logaritmik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Eksperimen $e/m$ Thomson dengan tabung Helmholtz ($B = 1{,}50\pm 0{,}02\,\mathrm{mT}$, $V_a = 200\pm 2\,\mathrm{V}$, $D = 6{,}35\pm 0{,}10\,\mathrm{cm}$) menghasilkan $e/m_e \approx 1{,}76\times 10^{11}\,\mathrm{C\,kg^{-1}}$ dengan galat relatif utama dari $D$ dan $B$ sekitar $4{,}2\%$. Latihan: Hitung kontribusi persentase masing-masing parameter terhadap varians total.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kumparan Helmholtz secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka analisis galat untuk spektrograf massa pada Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan ketidakpastian secara aljabar sederhana alih-alih kuadratur ketika sumber galat saling bebas.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Laboratorium: Penentuan $e/m_e$ dengan Kumparan Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model orbit melingkar pada praktikum fisika dasar penentuan rasio muatan terhadap massa elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang tabel pengamatan dan regresi linear $B^{-2}$ terhadap $D^2$ untuk mengekstrak $e/m_e$.</p>
  <h4>Poin bahasan</h4><p>Susunan geometri tabung berisi gas helium/neon bertekanan rendah; jejak eksitasi fluoresen melingkar; linearisasi persamaan $D^2 = \frac{8V_a}{e/m_e} B^{-2}$; koreksi medan magnet bumi ($\sim 50\,\mu\mathrm{T}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus kumparan $I_H$ ($\mathrm{A}$), jari-jari kumparan $R_H$ ($\mathrm{m}$), jumlah lilitan $N$, medan $B = (4/5)^{3/2}\mu_0 N I_H / R_H$ ($\mathrm{T}$). Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur $D$ untuk beberapa nilai $I_H$ pada $V_a$ tetap, (2) hitung $B$, (3) plot $D^2$ vs $1/B^2$, (4) ekstrak $e/m_e = 8V_a / \text{gradien}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_a = 250\,\mathrm{V}$ dan gradien linear $D^2$ vs $B^{-2}$ sebesar $1{,}137\times 10^{-8}\,\mathrm{m^2\,T^2}$, diperoleh $e/m_e = 1{,}759\times 10^{11}\,\mathrm{C\,kg^{-1}}$ (sesuai nilai CODATA 2022 $1{,}758820\times 10^{11}\,\mathrm{C\,kg^{-1}}$). Latihan: Estimasi persentase bias bila medan magnet bumi $45\,\mu\mathrm{T}$ sejajar $B = 1{,}0\,\mathrm{mT}$ diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses tumbukan elektron-gas secara kuantum.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan validasi eksperimen langsung dari teori Bab 5A–5D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi sumbu kumparan terhadap komponen vertikal medan magnet bumi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Gerak Heliks di Medan Magnet Seragam</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggabungkan gerak melingkar transversal dengan translasi uniform sejajar medan untuk menganalisis geometri heliks tiga dimensi, jarak angguk (<em>pitch</em>), pemfokusan magnetik longitudinal, dan lintasan heliks pada berkas nyata.</p>

  <details>
  <summary><h3>A. Persamaan Parametrik dan Geometri Lintasan Heliks 3D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koordinat parametrik $(x(t), y(t), z(t))$ untuk partikel dengan $v_\parallel \ne 0$ dan $v_\perp \ne 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung jari-jari heliks, periode putaran, dan jarak angguk (<em>pitch</em>) dari kecepatan awal dan sudut angguk $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Superposisi rotasi bidang $xy$ dan translasi sumbu $z$; hubungan $r_h = mv\sin\alpha/(|q|B)$; jarak angguk $p_h = v_\parallel T_c = 2\pi m v\cos\alpha/(|q|B)$; proyeksi lintasan di bidang $xy$ dan $xz$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari heliks $r_h$ ($\mathrm{m}$), jarak angguk (<em>pitch</em>) $p_h$ ($\mathrm{m}$), sudut angguk $\alpha$ ($\mathrm{rad}$ atau derajat), kelengkungan $\kappa$ ($\mathrm{m^{-1}}$), torsi $\tau$ ($\mathrm{m^{-1}}$). Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan parametrik (pusat di $(0,0)$, $q>0$): $x(t) = r_h\cos(\omega_c t)$, $y(t) = -r_h\sin(\omega_c t)$, $z(t) = z_0 + v_\parallel t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton bergerak dengan $v = 2{,}0\times 10^6\,\mathrm{m\,s^{-1}}$ pada sudut $\alpha = 35^\circ$ terhadap $\mathbf{B} = 0{,}50\,\mathrm{T}$. Diperoleh $r_h = 2{,}395\,\mathrm{cm}$, $T_c = 131{,}2\,\mathrm{ns}$, dan <em>pitch</em> $p_h = 21{,}49\,\mathrm{cm}$. Latihan: Tentukan sudut $\alpha$ agar nilai <em>pitch</em> tepat sama dengan keliling penampang heliks $2\pi r_h$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada $\mathbf{B}$ seragam; variasi medan yang menyebabkan perubahan $\alpha$ dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 5 ke ruang 3D menggunakan dekomposisi Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menggunakan $\sin\alpha$ untuk <em>pitch</em> dan $\cos\alpha$ untuk jari-jari heliks.</p>
  </details>

  <details>
  <summary><h3>B. Jarak Angguk (Pitch) dan Invariansi Periode Lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ketergantungan <em>pitch</em> terhadap sudut $\alpha$ dan kecepatan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membedakan perilaku $r_h$, $p_h$, dan $T_c$ saat sudut angguk atau medan magnet diubah.</p>
  <h4>Poin bahasan</h4><p>Analisis limit $\alpha \to 0^\circ$ (gerak lurus) dan $\alpha \to 90^\circ$ (lingkaran murni); bukti bahwa $p_h \propto m/q$; perbandingan <em>pitch</em> elektron dan proton pada laju serta sudut yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aspek heliks $p_h/(2\pi r_h) = \cot\alpha$ (tak berdimensi); rasio <em>pitch</em> $p_{h,p}/p_{h,e} = m_p/m_e$ pada $v,\alpha,B$ tetap. Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rasio: untuk partikel dengan rasio $(m/q)$ berbeda, pada $B$ dan $v_\parallel$ sama berlaku $p_{h,1}/p_{h,2} = (m_1/|q_1|)/(m_2/|q_2|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada parameter Subbab 6A, jika proton diganti elektron dengan laju dan sudut yang sama, $r_h$ menyusut menjadi $13{,}0\,\mu\mathrm{m}$ dan <em>pitch</em> menyusut menjadi $0{,}117\,\mathrm{mm}$. Latihan: Hitung nilai <em>pitch</em> proton jika energi kinetik tetap tetapi $B$ digandakan menjadi $1{,}0\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas radiasi siklotron/synchrotron yang dapat meluruhkan $v_\perp$ (Buku 05/08).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman pemfokusan heliks pada Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak angguk heliks sama untuk semua partikel dengan kecepatan paralel yang sama tanpa memperhitungkan periode $T_c$.</p>
  </details>

  <details>
  <summary><h3>C. Pemfokusan Heliks Longitudinal (Solenoid Focusing)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana berkas divergen berenergi sama kembali bertemu di sumbu setelah menempuh satu <em>pitch</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan syarat fokus longitudinal bagi berkas elektron berenergi seragam dengan sudut sebaran kecil.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi paraksial $\cos\alpha \approx 1 - \alpha^2/2$; konvergensi kembali ke titik sumbu pada $z_n = n\,p_h$ untuk semua partikel sudut kecil; prinsip dasar pengukuran $e/m$ metode Busch (1922).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak fokus pertama $L_f = 2\pi m v / (|q|B)$ ($\mathrm{m}$), sebaran posisi longitudinal $\Delta z_f / L_f \approx \alpha^2 / 2$. Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) tentukan laju aksial $v \approx \sqrt{2|q|V_a/m}$, (2) hitung medan fokus $B_f = 2\pi m v / (|q|L_f)$, (3) taksir aberasi sferis akibat sudut sebaran maksimum $\alpha_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron dipercepat $V_a = 1000\,\mathrm{V}$ ($v = 1{,}876\times 10^7\,\mathrm{m\,s^{-1}}$) ingin difokuskan ulang pada jarak $L_f = 0{,}250\,\mathrm{m}$. Diperlukan medan aksial $B_f = 2{,}68\,\mathrm{mT}$. Latihan: Jika sudut sebaran berkas $\alpha_{\max} = 5^\circ$, hitung pergeseran titik fokus longitudinal $\Delta z_f$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada medan solenoid panjang ideal; tidak membahas lensa magnetik pendek tipis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode Helmholtz (Bab 5E) sebagai alternatif penentuan $e/m_e$ dan terhubung ke kontrol berkas CRT (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemfokusan tetap tajam meskipun sudut divergensi berkas $\alpha$ besar tanpa koreksi $\cos\alpha$.</p>
  </details>

  <details>
  <summary><h3>D. Momen Magnetik Orbital dan Sifat Diamagnetik Heliks</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus ekuivalen lingkaran girasi dan momen dipol magnetik orbit muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menurunkan rumus momen magnetik $\mu = K_\perp / B$ dan membuktikan arahnya selalu berlawanan dengan $\mathbf{B}$.</p>
  <h4>Poin bahasan</h4><p>Arus orbit $I = |q|/T_c = |q|\omega_c/(2\pi)$; luas orbit $A = \pi r_h^2$; momen dipol $\boldsymbol{\mu} = I\mathbf{A}$; sifat diamagnetisme intrinsik partikel bermuatan dalam medan.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen magnetik orbital $\mu = \frac{mv_\perp^2}{2B} = \frac{K_\perp}{B}$ ($\mathrm{A\,m^2}$ atau $\mathrm{J\,T^{-1}}$); arah $\hat{\boldsymbol{\mu}} = -\hat{\mathbf{b}}$. Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan: $\mu = I A = \frac{|q|\omega_c}{2\pi}\pi r_h^2 = \frac{|q|}{2}\left(\frac{|q|B}{m}\right)\left(\frac{mv_\perp}{|q|B}\right)^2 = \frac{mv_\perp^2}{2B}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton pada contoh Subbab 6A ($v_\perp = 1{,}147\times 10^6\,\mathrm{m\,s^{-1}}$, $B = 0{,}50\,\mathrm{T}$) memiliki energi transversal $K_\perp = 6{,}87\,\mathrm{keV}$ dan momen magnetik orbital $\mu = 2{,}20\times 10^{-15}\,\mathrm{J\,T^{-1}}$. Latihan: Hitung fluks magnetik $\Phi_B = B\pi r_h^2$ yang dilingkupi satu putaran orbit tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen magnetik spin kuantum ataupun sifat magnetik bahan (milik cabang elektrodinamika bahan).</p>
  <h4>Keterkaitan</h4><p>Merupakan besaran invarian adiabatik pertama yang menjadi inti Bab 16 (cermin magnetik).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan arah $\boldsymbol{\mu}$ searah dengan $\mathbf{B}$, padahal menurut aturan tangan kanan orbit muatan selalu menghasilkan medan dalam yang melawan $\mathbf{B}$.</p>
  </details>

  <details>
  <summary><h3>E. Kelengkungan dan Torsi Diferensial Geometri pada Kurva Heliks</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter fisika lintasan dengan konsep geometri diferensial kurva ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung kelengkungan $\kappa$ dan torsi $\tau$ heliks sebagai fungsi jari-jari $r_h$ dan <em>pitch</em> $p_h$.</p>
  <h4>Poin bahasan</h4><p>Trihedral Frenet–Serret $(\hat{\mathbf{T}}, \hat{\mathbf{N}}, \hat{\mathbf{B}}_F)$; rumus $\kappa = r_h/(r_h^2 + c_h^2)$ dengan $c_h = p_h/(2\pi)$; bukti $\tau = c_h/(r_h^2 + c_h^2)$; konstansi kedua besaran sepanjang lintasan seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter aksial $c_h = v_\parallel/\omega_c$ ($\mathrm{m}$); kelengkungan $\kappa$ ($\mathrm{m^{-1}}$); torsi $\tau$ ($\mathrm{m^{-1}}$). Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $r_h = v_\perp/\omega_c$ dan $c_h = v_\parallel/\omega_c$, (2) substitusikan ke $\kappa = r_h/(r_h^2 + c_h^2)$ dan $\tau = c_h/(r_h^2 + c_h^2)$, (3) verifikasi $\kappa^2 + \tau^2 = 1/(r_h^2 + c_h^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk heliks proton Subbab 6A ($r_h = 2{,}395\,\mathrm{cm}$, $c_h = 3{,}421\,\mathrm{cm}$), didapat $\kappa = 13{,}74\,\mathrm{m^{-1}}$ dan $\tau = 19{,}62\,\mathrm{m^{-1}}$. Latihan: Tunjukkan bahwa $\tau/\kappa = \cot\alpha$ untuk semua sudut angguk.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai pengayaan analitis geometri lintasan 3D.</p>
  <h4>Keterkaitan</h4><p>Memperkaya representasi geometris Subbab 6A dan mempermudah verifikasi plot 3D numerik di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira radius kelengkungan kurva heliks $1/\kappa$ sama dengan jari-jari silinder heliks $r_h$.</p>
  </details>

  <details>
  <summary><h3>F. Contoh Nyata: Jejak Elektron Berenergi Rendah dalam Tabung Solenoid</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan parameter $r_h$, $p_h$, dan visualisasi 3D untuk interpretasi eksperimen kamar jejak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu merekonstruksi nilai $v_\parallel, v_\perp$, dan sudut angguk dari foto proyeksi jejak heliks.</p>
  <h4>Poin bahasan</h4><p>Pengukuran panjang <em>pitch</em> dan diameter silinder dari dua kamera ortogonal; koreksi perspektif dasar; identifikasi kehilangan energi bila diameter heliks mengecil bertahap (indikasi hamburan gas).</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter silinder $d_h = 2r_h$ ($\mathrm{m}$), laju awal $v = \frac{|q|B}{m}\sqrt{r_h^2 + (p_h/2\pi)^2}$ ($\mathrm{m\,s^{-1}}$). Rujukan: Zangwill (2013, Bab 10); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah rekonstruksi: (1) ukur $r_h$ dan $p_h$, (2) hitung $\omega_c = |q|B/m$, (3) peroleh $v_\perp = \omega_c r_h$ dan $v_\parallel = \omega_c p_h/(2\pi)$, (4) hitung $K = \frac{1}{2}m(v_\perp^2 + v_\parallel^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam $B = 0{,}010\,\mathrm{T}$, jejak elektron terukur memiliki $d_h = 4{,}0\,\mathrm{mm}$ ($r_h = 2{,}0\,\mathrm{mm}$) dan $p_h = 2{,}5\,\mathrm{cm}$. Rekonstruksi menghasilkan $v_\perp = 3{,}52\times 10^6\,\mathrm{m\,s^{-1}}$, $v_\parallel = 7{,}00\times 10^6\,\mathrm{m\,s^{-1}}$, dan $K = 174{,}5\,\mathrm{eV}$. Latihan: Tentukan sudut angguk elektron tersebut dan apakah energi itu sah diperlakukan nonrelativistik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus kehilangan energi Bethe–Bloch secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup blok magnetik murni (Bab 4–6) sebelum memperkenalkan medan silang $\mathbf{E}\times\mathbf{B}$ di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $2\pi$ saat mengubah <em>pitch</em> menjadi komponen kecepatan sejajar $v_\parallel$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Medan Silang E × B dan Selektor Kecepatan Wien</h2></summary>

<p><strong>Catatan:</strong> Bab ini mulai menggabungkan medan listrik dan magnetik yang saling tegak lurus ($\mathbf{E}\perp\mathbf{B}$), menurunkan kondisi kesetimbangan gaya pada filter kecepatan Wien, serta mengkaji resolusi dan batas bukaannya.</p>

  <details>
  <summary><h3>A. Syarat Keseimbangan Gaya dan Kecepatan Seleksi v = E/B</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi $\mathbf{F} = 0$ dalam konfigurasi medan silang ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan orientasi ketiga vektor $(\mathbf{v}, \mathbf{E}, \mathbf{B})$ dan menghitung kecepatan lolos $v_s = E/B$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan $q\mathbf{E} + q\mathbf{v}\times\mathbf{B} = 0$; independensi kondisi seleksi terhadap tanda muatan $q$ dan massa $m$; penolakan partikel dengan $v > E/B$ maupun $v \lt  E/B$; arah simpangan relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan seleksi $v_s = E/B$ ($\mathrm{m\,s^{-1}}$); orientasi kanonik: $\mathbf{E} = E\hat{\mathbf{j}}$, $\mathbf{B} = B\hat{\mathbf{k}}$, $\mathbf{v}_s = (E/B)\hat{\mathbf{i}}$ sehingga $\mathbf{v}_s\times\mathbf{B} = -E\hat{\mathbf{j}}$. Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $\mathbf{E}\perp\mathbf{B}$ dan $\mathbf{v}$ tegak lurus keduanya, (2) periksa arah $\mathbf{v}\times\mathbf{B}$ berlawanan dengan $\mathbf{E}$, (3) hitung $v_s = E/B$ dan uji $v_s \lt  c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter Wien memakai $E = 4{,}0\times 10^4\,\mathrm{V\,m^{-1}}$ dan $B = 0{,}080\,\mathrm{T}$. Semua ion yang bergerak lurus tepat memiliki laju $v_s = 5{,}0\times 10^5\,\mathrm{m\,s^{-1}}$, baik itu $\mathrm{H}^+$, $\mathrm{He}^{2+}$, maupun $\mathrm{O}^-$. Latihan: Tentukan arah simpangan proton yang masuk dengan laju $6{,}0\times 10^5\,\mathrm{m\,s^{-1}}$ jika $\mathbf{E} = +E\hat{\mathbf{j}}$ dan $\mathbf{B} = +B\hat{\mathbf{k}}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat untuk $\mathbf{v}\perp\mathbf{E}$ dan $\mathbf{v}\perp\mathbf{B}$; lintasan partikel yang tidak lolos ($v \ne v_s$) dianalisis di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen gerbang masuk bagi spektrograf massa Bainbridge (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menentukan arah $\mathbf{E}$ searah dengan $\mathbf{v}\times\mathbf{B}$ sehingga kedua gaya justru saling menguatkan.</p>
  </details>

  <details>
  <summary><h3>B. Independensi Muatan-Massa dan Persiapan Berkas Monokinetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan filter kecepatan dibanding selektor energi elektrostatik untuk berkas multi-spesies.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membandingkan keluaran filter Wien terhadap celah pemercepat tegangan tetap $V_a$.</p>
  <h4>Poin bahasan</h4><p>Pada sumber tegangan tetap $V_a$, semua ion memiliki $K/q$ sama tetapi $v$ berbeda; pada filter Wien, semua ion memiliki $v$ sama tetapi $K$ sebanding dengan massa; kombinasi keduanya memungkinkan isolasi rasio $m/q$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan energi kinetik ion terseleksi $K = \frac{1}{2}m(E/B)^2$ ($\mathrm{J}$); perbandingan terhadap $K = qV_a$. Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) jika partikel sebelumnya dipercepat oleh $V_a$, samakan $\sqrt{2qV_a/m} = E/B$, (2) selesaikan untuk rasio $q/m = E^2/(2V_a B^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion $^{20}\mathrm{Ne}^+$ dan $^{22}\mathrm{Ne}^+$ yang lolos filter Wien $v_s = 2{,}40\times 10^5\,\mathrm{m\,s^{-1}}$ memiliki energi kinetik berbeda: $K_{20} = 5{,}99\,\mathrm{keV}$ dan $K_{22} = 6{,}59\,\mathrm{keV}$. Latihan: Hitung tegangan pemercepat $V_a$ yang dibutuhkan agar ion $^{12}\mathrm{C}^+$ tepat lolos pada filter $E = 60\,\mathrm{kV\,m^{-1}}$ dan $B = 0{,}25\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sumber ion plasma atau teknik ekstraksi kimia.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan Bainbridge (1933) memasang filter Wien di depan ruang magnet setengah lingkaran (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira filter Wien memisahkan isotop berdasarkan perbedaan massa secara langsung tanpa tahap pembelokan magnetik lanjutan.</p>
  </details>

  <details>
  <summary><h3>C. Resolusi Kecepatan dan Lebar Celah Keluar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pita kecepatan $\Delta v$ yang masih dapat lolos akibat lebar bukaan celah $w$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan simpangan linier partikel dengan laju $v_s + \Delta v$ di ujung pelat sepanjang $L$.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi gaya sisa $\Delta F_y \approx q\Delta v B$; percepatan transversal kecil $a_y \approx (qB/m)\Delta v$; waktu transit $t = L/v_s$; syarat lolos $|y(L)| \le w/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi kecepatan relatif $\Delta v / v_s = \frac{w m v_s^2}{q E L^2} = \frac{w m E}{q B^3 L^2}$ (tak berdimensi, dalam orde pertama $|\Delta v| \ll v_s$). Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\Delta a_y = q B \Delta v / m$, (2) gunakan $y(L) = \frac{1}{2}\Delta a_y (L/v_s)^2$, (3) setarakan $y(L) = w/2$ untuk memperoleh batas $\Delta v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Filter sepanjang $L = 0{,}150\,\mathrm{m}$ dengan $E = 6{,}0\times 10^4\,\mathrm{V\,m^{-1}}$, $B = 0{,}25\,\mathrm{T}$, dan celah $w = 1{,}0\,\mathrm{mm}$ meloloskan proton ($m = m_p$) dengan toleransi $\Delta v / v_s \approx 2{,}8\%$. Latihan: Hitung pengaruh peningkatan panjang pelat menjadi $0{,}300\,\mathrm{m}$ terhadap resolusi kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan simpangan kecil dan mengabaikan divergensi sudut awal berkas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keterbatasan praktis filter Wien sebelum digunakan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melupakan ketergantungan resolusi terhadap massa $m$: ion berat mengalami simpangan lebih kecil sehingga pita $\Delta v/v_s$-nya lebih lebar.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan Drift Relatif dan Kondisi E < cB vs E > cB</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan rezim medan silang berdasarkan perbandingan $E/B$ terhadap laju cahaya $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa tidak ada partikel bermassa yang dapat memenuhi $v_s = E/B$ bila $E \ge cB$.</p>
  <h4>Poin bahasan</h4><p>Batas fisis $v_s \lt  c$; rezim dominan magnetik ($E \lt  cB$, dapat ditransformasikan ke kerangka dengan $\mathbf{E}' = 0$); rezim dominan listrik ($E > cB$, dapat ditransformasikan ke kerangka dengan $\mathbf{B}' = 0$); invarian Lorentz $E^2 - c^2 B^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian medan $I_1 = E^2 - c^2 B^2$ ($\mathrm{V^2\,m^{-2}}$). Bila $I_1 \lt  0$, medan bersifat magnetik (<em>magnetic-like</em>); bila $I_1 > 0$, bersifat listrik (<em>electric-like</em>). Rujukan: Griffiths (2023, Bab 5); Thomson (1897, Phil. Mag. 44, 293–316).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: bandingkan $E/B$ dengan $c = 2{,}998\times 10^8\,\mathrm{m\,s^{-1}}$. Untuk hampir semua spektrometer laboratorium, $E/B \ll c$ sehingga selalu berada di rezim magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $B = 0{,}10\,\mathrm{T}$, batas kritis medan listrik adalah $E_c = cB = 3{,}00\times 10^7\,\mathrm{V\,m^{-1}}$ (jauh di atas ambang tembus listrik udara/vakum biasa). Latihan: Klasifikasikan dua pasang medan: ($E=10^7\,\mathrm{V\,m^{-1}}, B=0{,}02\,\mathrm{T}$) dan ($E=10^7\,\mathrm{V\,m^{-1}}, B=0{,}2\,\mathrm{T}$).</p>
  <h4>Batas Cakupan</h4><p>Transformasi eksplisit antar-kerangka inersia diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi relativistik dari persamaan klasik Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan hasil $E/B > c$ sebagai partikel bergerak lebih cepat dari cahaya alih-alih mengenali kegagalan kondisi keseimbangan gaya.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Sistem: Pengukur Kecepatan Sinar Katoda J. J. Thomson (1897)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kombinasi defleksi listrik dan magnetik silang untuk merekonstruksi eksperimen historis Thomson.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengikuti alur dua langkah eksperimen Thomson untuk mengukur $v$ terlebih dahulu lalu $e/m_e$.</p>
  <h4>Poin bahasan</h4><p>Tahap 1: menyeimbangkan $\mathbf{E}$ dan $\mathbf{B}$ hingga bintik layar tidak bergeser ($v = E/B$); Tahap 2: mematikan $\mathbf{B}$ untuk mengukur simpangan elektrostatik murni; signifikansi hasil $e/m_e \approx 10^{11}\,\mathrm{C\,kg^{-1}}$ dibanding ion hidrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $e/m_e = 2 y E / (B^2 L^2)$ pada simpangan kecil dalam pelat sepanjang $L$ saat $B$ dimatikan. Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) catat $(E, B)$ pada kondisi tanpa simpangan, (2) hitung $v = E/B$, (3) ukur simpangan elektrostatik $y$ saat $B$ dimatikan, (4) hitung $e/m_e = 2yE/(B^2 L^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $E = 2{,}0\times 10^4\,\mathrm{V\,m^{-1}}$, $B = 1{,}0\,\mathrm{mT}$ menyeimbangkan berkas ($v = 2{,}0\times 10^7\,\mathrm{m\,s^{-1}}$), maka saat $B$ dimatikan elektron mengalami simpangan $y = 4{,}40\,\mathrm{mm}$ pada pelat sepanjang $L = 0{,}050\,\mathrm{m}$. Latihan: Verifikasi nilai $e/m_e$ dari data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi kebergantungan gas sisa dalam tabung awal Thomson.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 3 (parabola) dan Bab 7 (medan silang) ke salah satu eksperimen terpenting fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira Thomson langsung mengukur muatan $e$ dan massa $m_e$ secara terpisah (pengukuran $e$ tersendiri dilakukan oleh Millikan).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sikloida, Trokoida, dan Drift E × B</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan gerak penuh partikel dalam medan silang seragam ($\mathbf{E}\perp\mathbf{B}$) untuk syarat awal sembarang, mengungkapkan hanyutan $\mathbf{v}_d = \mathbf{E}\times\mathbf{B}/B^2$ dan keluarga kurva sikloida serta trokoida.</p>

  <details>
  <summary><h3>A. Penurunan Kecepatan Drift E × B</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan vektor drift yang menghilangkan kontribusi medan listrik di kerangka bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan kecepatan drift $\mathbf{v}_d$ dan membuktikan sifatnya yang bebas dari tanda muatan dan massa.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\mathbf{v} = \mathbf{v}_d + \mathbf{u}$; pemilihan $\mathbf{v}_d$ agar $\mathbf{E} + \mathbf{v}_d\times\mathbf{B} = 0$; pembuktian bahwa elektron dan ion hanyut ke arah yang sama; implikasi dalam fisika plasma.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan drift $\mathbf{v}_d = (\mathbf{E}\times\mathbf{B})/B^2$ ($\mathrm{m\,s^{-1}}$). Untuk $\mathbf{E} = E\hat{\mathbf{j}}$ dan $\mathbf{B} = B\hat{\mathbf{k}}$, didapat $\mathbf{v}_d = (E/B)\hat{\mathbf{i}}$. Rujukan: Griffiths (2023, Bab 5); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: substitusi $\mathbf{v} = \mathbf{v}_d + \mathbf{u}$ ke $m\dot{\mathbf{v}} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ menghasilkan $m\dot{\mathbf{u}} = q\mathbf{u}\times\mathbf{B}$ jika dan hanya jika $\mathbf{E} + \mathbf{v}_d\times\mathbf{B} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ionosfer atau plasma laboratorium dengan $E = 200\,\mathrm{V\,m^{-1}}$ dan $B = 0{,}050\,\mathrm{T}$, baik elektron maupun ion $\mathrm{Ar}^+$ mengalami drift $\mathbf{E}\times\mathbf{B}$ bersama dengan laju $4{,}0\times 10^3\,\mathrm{m\,s^{-1}}$. Latihan: Tunjukkan bahwa perkalian silang $\mathbf{v}_d\times\mathbf{B}$ tepat menghasilkan $-\mathbf{E}$ apabila $\mathbf{E}\perp\mathbf{B}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim $E \lt  cB$ dan tidak menghasilkan arus listrik bersih bila seluruh spesies bergerak dengan $\mathbf{v}_d$ tanpa tumbukan.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi kecepatan seleksi Bab 7 menjadi gerak penuh pada semua syarat awal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ion positif dan elektron hanyut berlawanan arah dalam drift $\mathbf{E}\times\mathbf{B}$ (sebenarnya arah putaran girasinya berlawanan, tetapi arah drift pusat pemandunya sama).</p>
  </details>

  <details>
  <summary><h3>B. Lintasan Sikloida dari Keadaan Diam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan gerak partikel yang dilepas dari keadaan diam ($\mathbf{v}_0 = 0$) dalam medan silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menurunkan persamaan parametrik sikloida serta menghitung tinggi puncak dan panjang satu lengkungan.</p>
  <h4>Poin bahasan</h4><p>Superposisi rotasi lingkaran berjari-jari $R_c = v_d/\omega_c$ dan translasi seragam $v_d t$; nilai maksimum kecepatan di puncak ($2v_d$); kecepatan nol di setiap titik henti (<em>cusp</em>); kekekalan energi $K = qEy$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari roda pembangkit $R_c = mE/(|q|B^2)$ ($\mathrm{m}$); tinggi puncak $y_{\max} = 2R_c$ ($\mathrm{m}$); jarak antar-<em>cusp</em> $x_p = 2\pi R_c$ ($\mathrm{m}$). Rujukan: Griffiths (2023, Bab 5); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan (untuk $q>0$, $\mathbf{E}=E\hat{\mathbf{j}}$, $\mathbf{B}=B\hat{\mathbf{k}}$): $x(t) = R_c(\omega_c t - \sin\omega_c t)$, $y(t) = R_c(1 - \cos\omega_c t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dilepas dari diam di dalam $E = 1000\,\mathrm{V\,m^{-1}}$ dan $B = 0{,}10\,\mathrm{T}$. Diperoleh $v_d = 1{,}0\times 10^4\,\mathrm{m\,s^{-1}}$, $R_c = 1{,}044\,\mathrm{mm}$, tinggi puncak $y_{\max} = 2{,}089\,\mathrm{mm}$, dan jarak antar-<em>cusp</em> $6{,}56\,\mathrm{mm}$. Latihan: Verifikasi energi kinetik di puncak ($2v_d$) tepat sama dengan $e E y_{\max}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan tumbukan dengan gas latar maupun gravitasi.</p>
  <h4>Keterkaitan</h4><p>Merupakan kasus spesial penting dari solusi umum Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tinggi puncak sebagai $R_c$ alih-alih $2R_c$.</p>
  </details>

  <details>
  <summary><h3>C. Keluarga Kurva Trokoida: Kurtat dan Prolat</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bentuk lintasan ketika kecepatan awal $\mathbf{v}_0 \ne 0$ menghasilkan rasio amplitudo rotasi berbeda dari $v_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan lintasan lurus (selektor Wien), trokoida kurtat (bergelombang), sikloida (bertitik henti), dan trokoida prolat (berimpul/loop).</p>
  <h4>Poin bahasan</h4><p>Definisi parameter kecepatan relatif $u_0 = |\mathbf{v}_0 - \mathbf{v}_d|$; rasio $\xi = u_0 / v_d$: $\xi = 0$ (garis lurus), $0 \lt  \xi \lt  1$ (kurtat), $\xi = 1$ (sikloida), $\xi > 1$ (prolat/loop).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari girasi relatif $R_u = u_0/\omega_c$ ($\mathrm{m}$), rasio bentuk $\xi = u_0/v_d$ (tak berdimensi). Rujukan: Griffiths (2023, Bab 5); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah klasifikasi: (1) hitung $\mathbf{v}_d = (\mathbf{E}\times\mathbf{B})/B^2$, (2) hitung $\mathbf{u}_0 = \mathbf{v}_0 - \mathbf{v}_d$, (3) bandingkan $|\mathbf{u}_0|$ terhadap $|\mathbf{v}_d|$ untuk menentukan jenis kurva.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam $E = 2000\,\mathrm{V\,m^{-1}}$ dan $B = 0{,}050\,\mathrm{T}$ ($v_d = 4{,}0\times 10^4\,\mathrm{m\,s^{-1}}$), partikel berkecepatan awal $\mathbf{v}_0 = (1{,}0\times 10^5)\hat{\mathbf{i}}\,\mathrm{m\,s^{-1}}$ memiliki $u_0 = 6{,}0\times 10^4\,\mathrm{m\,s^{-1}}$ ($\xi = 1{,}5 > 1$), sehingga membentuk trokoida prolat dengan simpul balik. Latihan: Tentukan jenis kurva untuk $\mathbf{v}_0 = (2{,}5\times 10^4)\hat{\mathbf{i}}\,\mathrm{m\,s^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kestabilan medan kolektif pada magnetron ruang silinder.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7A ($\xi=0$) dan Bab 8B ($\xi=1$) ke dalam satu peta parameter kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan partikel selalu berputar membentuk simpul balik padahal simpul hanya muncul saat $|\mathbf{v}_0 - \mathbf{v}_d| > v_d$.</p>
  </details>

  <details>
  <summary><h3>D. Energi Kinetik Maksimum-Minimum Sepanjang Drift</h3></summary>
  <p><strong>Catatan:</strong> Melacak fluktuasi energi kinetik periodik saat partikel bergerak sepanjang medan $\mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menghubungkan selisih energi puncak-lembah dengan beda potensial listrik yang dilalui lintasan sikloida/trokoida.</p>
  <h4>Poin bahasan</h4><p>Energi berasal dari pergeseran searah $q\mathbf{E}$; energi bersih rata-rata per periode konstan ($\Delta K_{\mathrm{periode}} = 0$); pemanfaatan analisis gerak trokoida untuk memahami energi elektron pada magnetron pengantar.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik sesaat $K(t) = \frac{1}{2}m(v_d^2 + u_0^2 + 2v_d u_0\cos\phi(t))$ ($\mathrm{J}$); variasi $\Delta K = 2mv_d u_0$ ($\mathrm{J}$). Rujukan: Griffiths (2023, Bab 5); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: periksa $2mv_d u_0 = 2qE R_u$, yang tepat sama dengan perubahan energi potensial listrik $qE(2R_u)$ antara titik terendah dan tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proton Subbab 8B ($R_c = 1{,}044\,\mathrm{mm}$, $E = 1000\,\mathrm{V\,m^{-1}}$), energi kinetik berosilasi periodik antara $0\,\mathrm{eV}$ dan $2{,}089\,\mathrm{eV}$ setiap periode $T_c = 656\,\mathrm{ns}$. Latihan: Hitung energi maksimum dan minimum bagi kasus trokoida prolat Subbab 8C (untuk proton).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perpindahan energi elektron ke gelombang mikro dalam magnetron (Buku 08/09).</p>
  <h4>Keterkaitan</h4><p>Memperkuat konsistensi teorema usaha-energi pada kasus gabungan $\mathbf{E}$ dan $\mathbf{B}$.</p>
  <h4>Kesalahan umum</h4><p>Mengira perpindahan drift searah $\mathbf{E}\times\mathbf{B}$ mengubah energi kinetik rata-rata partikel.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Sistem: Efek Cut-Off Magnetron Planar Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tinggi puncak sikloida sebagai model pengantar kondisi <em>cut-off</em> pada dioda bermagnet planar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan syarat medan magnet kritis $B_c$ yang mencegah elektron mencapai anoda berjarak $d$.</p>
  <h4>Poin bahasan</h4><p>Geometri dua pelat sejajar berjarak $d$ dengan beda potensial $V_0$; syarat <em>cut-off</em> $y_{\max} = 2R_c \lt  d$; hubungan $B_c = \sqrt{2m_e V_0/(e d^2)}$; perbedaan dengan batas arus ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan magnet kritis (Hull <em>cut-off</em>) $B_c = \sqrt{2m_e V_0 / (e d^2)}$ ($\mathrm{T}$); jika $B > B_c$, arus anoda jatuh menuju nol (ideal). Rujukan: Griffiths (2023, Bab 5); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) substitusi $E = V_0/d$ ke $y_{\max} = 2m_e E/(eB^2)$, (2) tetapkan $y_{\max} = d$, (3) selesaikan untuk $B_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dioda planar berjarak $d = 5{,}0\,\mathrm{mm}$ dengan tegangan anoda $V_0 = 400\,\mathrm{V}$ memiliki medan <em>cut-off</em> $B_c = 13{,}5\,\mathrm{mT}$. Pada $B = 15\,\mathrm{mT}$, tinggi puncak sikloida hanya $4{,}05\,\mathrm{mm} \lt  d$. Latihan: Hitung perubahan $B_c$ jika tegangan anoda dinaikkan empat kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada geometri planar tanpa ruang muatan; magnetron rongga resonan penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan aplikasi langsung tinggi puncak sikloida sebelum beralih ke pembawa muatan dalam konduktor (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $E = V_0/d$ tetapi lupa mengganti $y_{\max} = 2R_c$ menjadi $d$ sehingga nilai $B_c$ meleset faktor $\sqrt{2}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Efek Hall Klasik dan Pengukuran Pembawa Muatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan keseimbangan gaya Lorentz $\mathbf{E}_H + \mathbf{v}_d\times\mathbf{B} = 0$ di dalam pita konduktor dan semikonduktor untuk menentukan jenis, kerapatan, dan mobilitas pembawa muatan.</p>

  <details>
  <summary><h3>A. Mekanisme Akumulasi Muatan dan Medan Hall Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan terbentuknya beda potensial transversal ketika arus listrik melintasi medan magnet tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan tegangan Hall $V_H = IB/(n|q|t)$ dan menjelaskan tanda polaritas untuk pembawa positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Gaya Lorentz membelokkan pembawa ke satu tepi pita; penumpukan muatan membentuk medan transversal $\mathbf{E}_H$; kesetimbangan tunak $q(\mathbf{E}_H + \mathbf{v}_d\times\mathbf{B}) = 0$; sejarah penemuan Edwin H. Hall (1879).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan Hall $V_H$ ($\mathrm{V}$), arus $I$ ($\mathrm{A}$), rapat pembawa $n$ ($\mathrm{m^{-3}}$), ketebalan pita $t$ ($\mathrm{m}$), lebar pita $w$ ($\mathrm{m}$). Rujukan: Hall (1879, Am. J. Math. 2, 287–292); Purcell &amp; Morin (2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) $E_H = v_d B$, (2) substitusi $v_d = I/(n|q|wt)$, (3) kalikan dengan lebar $w$ untuk memperoleh $V_H = E_H w = IB/(n|q|t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pita tembaga ($n = 8{,}49\times 10^{28}\,\mathrm{m^{-3}}$, $t = 0{,}50\,\mathrm{mm}$) dialiri arus $I = 5{,}0\,\mathrm{A}$ dalam $B = 0{,}60\,\mathrm{T}$. Tegangan Hall yang timbul hanya $V_H = 0{,}441\,\mu\mathrm{V}$. Latihan: Hitung tegangan Hall bila tembaga diganti semikonduktor tipe-$n$ dengan $n = 1{,}0\times 10^{22}\,\mathrm{m^{-3}}$ pada $I = 10\,\mathrm{mA}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model pembawa tunggal klasik (Drude); belum membahas efek Hall kuantum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gaya Lorentz mikroskopis (Bab 1C) dan keseimbangan medan silang (Bab 7A) ke pengukuran material nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan Hall bergantung pada lebar pita $w$ (sebenarnya $w$ saling meniadakan; hanya ketebalan $t$ sejajar $\mathbf{B}$ yang muncul).</p>
  </details>

  <details>
  <summary><h3>B. Koefisien Hall dan Identifikasi Tanda Pembawa Muatan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan koefisien Hall $R_H$ untuk membedakan konduksi elektron (tipe-$n$) dan lubang (tipe-$p$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menafsirkan tanda $R_H$ secara fisis dan menghitung konsentrasi pembawa $n$ atau $p$.</p>
  <h4>Poin bahasan</h4><p>Definisi $R_H = E_y / (J_x B_z) = 1/(nq)$; tanda negatif untuk elektron ($q=-e$) dan positif untuk <em>hole</em> ($q=+e$); anomali tanda positif pada logam tertentu (mis. seng, kadmium) sebagai batas model elektron bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Hall $R_H$ ($\mathrm{m^3\,C^{-1}}$ atau $\mathrm{\Omega\,m\,T^{-1}}$); hubungan dengan tegangan: $R_H = V_H t / (I B)$. Rujukan: Hall (1879, Am. J. Math. 2, 287–292); Purcell & Morin (2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ukur $V_H$ pada beberapa nilai $I$ dan $B$, lakukan regresi linear $V_H$ terhadap $IB$, lalu tentukan $R_H = t\times \text{gradien}$ dan $n = 1/(e|R_H|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sampel silikon setebal $t = 0{,}20\,\mathrm{mm}$ memberi $V_H = +12{,}5\,\mathrm{mV}$ pada $I = 2{,}0\,\mathrm{mA}$ dan $B = 0{,}40\,\mathrm{T}$. Diperoleh $R_H = +3{,}125\times 10^{-3}\,\mathrm{m^3\,C^{-1}}$ (tipe-$p$) dan $p = 2{,}00\times 10^{21}\,\mathrm{m^{-3}}$. Latihan: Jelaskan perubahan polaritas $V_H$ jika arah arus $I$ dan arah medan $B$ keduanya dibalik bersamaan.</p>
  <h4>Batas Cakupan</h4><p>Model satu pita; tidak menurunkan rumus Hall dua pembawa ($\sigma_e, \sigma_h$) secara panjang.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 9A menjadi teknik karakterisasi semikonduktor standar.</p>
  <h4>Kesalahan umum</h4><p>Salah menafsirkan anomali Hall positif pada logam sebagai bukti adanya positron bebas dalam kristal.</p>
  </details>

  <details>
  <summary><h3>C. Sudut Hall, Mobilitas Pembawa, dan Model Drude</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan gaya Lorentz dengan hamburan tumbukan rata-rata $\tau$ untuk menghitung sudut Hall.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $\tan\theta_H = \mu_H B = \omega_c\tau$ dan menghubungkan mobilitas ke konduktivitas.</p>
  <h4>Poin bahasan</h4><p>Gaya gesek efektif $-m\mathbf{v}_d/\tau$; medan listrik total miring terhadap arah arus $\mathbf{J}$; mobilitas Hall $\mu_H = |q|\tau/m = |R_H|\sigma$; kondisi medan lemah ($\mu_H B \ll 1$) vs medan kuat ($\mu_H B \gg 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Mobilitas $\mu_H$ ($\mathrm{m^2\,V^{-1}\,s^{-1}}$), sudut Hall $\theta_H$ ($\mathrm{rad}$), waktu relaksasi $\tau$ ($\mathrm{s}$), konduktivitas $\sigma$ ($\mathrm{S\,m^{-1}}$). Rujukan: Hall (1879, Am. J. Math. 2, 287–292); Purcell & Morin (2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur resistivitas $\rho = 1/\sigma$ dan $R_H$, (2) hitung $\mu_H = |R_H|/\rho$, (3) hitung sudut Hall dari $\tan\theta_H = \mu_H B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sampel InSb memiliki $\mu_H = 7{,}7\,\mathrm{m^2\,V^{-1}\,s^{-1}}$. Dalam medan $B = 0{,}50\,\mathrm{T}$, nilai $\omega_c\tau = \mu_H B = 3{,}85$ sehingga $\theta_H = 75{,}4^\circ$ (rezim medan kuat). Latihan: Bandingkan dengan tembaga ($\mu \approx 0{,}0043\,\mathrm{m^2\,V^{-1}\,s^{-1}}$) pada medan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan faktor hamburan $r_H$ (rasio mobilitas Hall terhadap mobilitas <em>drift</em>) yang mendekati $1$.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan transisi antara hamburan dominan (konduktor) dan gerak siklotron bebas (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $\sigma = ne\mu$ tanpa memastikan kesesuaian satuan $\mathrm{cm^2\,V^{-1}\,s^{-1}}$ vs $\mathrm{m^2\,V^{-1}\,s^{-1}}$.</p>
  </details>

  <details>
  <summary><h3>D. Sumber Galat Pengukuran: Tegangan Offset dan Efek Termoelektrik</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gangguan eksperimental utama dalam pengukuran tegangan Hall laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu merancang prosedur pembalikan arus-medan 4-kuadran untuk mengisolasi $V_H$ murni.</p>
  <h4>Poin bahasan</h4><p>Ketidaksejajaran posisi probe kontak (menyebabkan komponen resistif $V_{\mathrm{off}} \propto I$); efek Nernst dan Ettingshausen; prosedur rata-rata 4 kombinasi $(+I,+B), (+I,-B), (-I,+B), (-I,-B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan Hall bersih: $V_H = \frac{1}{4}[V(+I,+B) - V(+I,-B) - V(-I,+B) + V(-I,-B)]$ ($\mathrm{V}$). Rujukan: Hall (1879, Am. J. Math. 2, 287–292); Purcell & Morin (2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ambil empat pembacaan tegangan dengan jeda stabilisasi termal singkat, lalu terapkan kombinasi tanda di atas untuk menghilangkan offset resistif dan termoelektrik konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data terukur adalah $V(+,+)=14{,}2\,\mathrm{mV}$, $V(+,-)=-10{,}8\,\mathrm{mV}$, $V(-,+)=-14{,}0\,\mathrm{mV}$, $V(-,-)=10{,}6\,\mathrm{mV}$, maka $V_H = 12{,}40\,\mathrm{mV}$ dan offset resistifnya sekitar $1{,}7\,\mathrm{mV}$. Latihan: Periksa apakah ada offset termoelektrik bebas-arus dalam data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geometri Van der Pauw secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan ketelitian eksperimen penentuan $R_H$ dari Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur $V_H$ hanya pada satu arah arus dan medan sehingga offset <em>misalignment</em> terbaca sebagai tegangan Hall.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi: Sensor Efek Hall dan Pengukuran Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan penggunaan efek Hall terbalik untuk mengukur kerapatan fluks magnetik $B$ dan arus tanpa kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih bahan sensor Hall (mis. GaAs, InSb) dan menjelaskan prinsip pengukur arus <em>clamp</em> DC.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas magnetik $S_B = V_H/B = I|R_H|/t$; kebutuhan arus eksitasi konstan; kompensasi temperatur; pemakaian pada tachometer, sensor posisi <em>brushless</em> DC, dan teslameter/gaussmeter.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas sensor $S_B$ ($\mathrm{V\,T^{-1}}$ atau $\mathrm{mV\,mT^{-1}}$); linearitas rentang pengukuran. Rujukan: Hall (1879, Am. J. Math. 2, 287–292); Purcell & Morin (2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan arus kendali $I$, (2) kalibrasi $S_B$ pada medan referensi standar, (3) ukur $B = V_H / S_B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Probe Hall GaAs memiliki sensitivitas $S_B = 100\,\mathrm{mV\,T^{-1}}$. Tegangan terukur $37{,}5\,\mathrm{mV}$ menunjukkan medan magnet $B = 0{,}375\,\mathrm{T}$. Latihan: Hitung sensitivitas $S_B$ sebuah probe InSb jika $R_H = -3{,}8\times 10^{-4}\,\mathrm{m^3\,C^{-1}}$, $t = 50\,\mu\mathrm{m}$, dan $I = 10\,\mathrm{mA}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian penguat diferensial CMOS dan koreksi drift elektronik penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup blok medan silang dalam bahan (Bab 9) sebelum beralih ke aplikasi instrumen ruang hampa (Bab 10–13).</p>
  <h4>Kesalahan umum</h4><p>Memakai teslameter Hall tanpa memperhatikan orientasi normal permukaan probe terhadap garis medan $\mathbf{B}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabung Sinar Katoda (CRT) dan Defleksi Elektrostatik-Magnetik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan pemercepatan 1D (Bab 2), lintasan parabola 2D (Bab 3), dan kelengkungan magnetik (Bab 5) pada tabung sinar katoda (CRT) klasik beserta perbandingan defleksi elektrostatik terhadap defleksi magnetik.</p>

  <details>
  <summary><h3>A. Arsitektur Penembak Elektron dan Pemercepatan Anoda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen fungsional dari katoda termionik hingga berkas elektron terkolimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung laju keluaran elektron dari tegangan anoda $V_a$ dan memeriksa kelayakan rezim nonrelativistik.</p>
  <h4>Poin bahasan</h4><p>Emisi termionik katoda; kisi kendali (Wehnelt) untuk modulasi intensitas; anoda pemercepat dan pemfokus; kolimasi celah; konversi $v_x = \sqrt{2eV_a/m_e}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan anoda $V_a$ ($\mathrm{V}$), laju aksial $v_x$ ($\mathrm{m\,s^{-1}}$), arus berkas $I_b$ ($\mathrm{A}$), daya tumbukan layar $P = I_b V_a$ ($\mathrm{W}$). Rujukan: Purcell & Morin (2013, Bab 6); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $K = e V_a$, (2) periksa $K \ll m_e c^2 = 511\,\mathrm{keV}$, (3) hitung $v_x = \sqrt{2eV_a/m_e}$, (4) hitung daya termal di fosfor layar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: CRT osiloskop bekerja pada $V_a = 2500\,\mathrm{V}$ dan $I_b = 0{,}40\,\mathrm{mA}$. Laju elektron adalah $v_x = 2{,}965\times 10^7\,\mathrm{m\,s^{-1}}$ ($\beta = 0{,}0989$, $\gamma = 1{,}0049$) dan daya berkas di layar $P = 1{,}00\,\mathrm{W}$. Latihan: Hitung kelajuan dan faktor $\gamma$ untuk tabung TV lama bertegangan $V_a = 25\,\mathrm{kV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika pendaran fosfor atau emisi sinar-X sekunder secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2B pada sistem instrumen vakum nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek relativistik pada CRT bertegangan sangat tinggi ($\ge 25\,\mathrm{kV}$) ketika $\gamma$ melampaui $1{,}05$.</p>
  </details>

  <details>
  <summary><h3>B. Pelat Defleksi Elektrostatik X-Y pada Osiloskop CRT</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus simpangan parabola dua pasang pelat ortogonal untuk melukis gelombang di layar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menghitung simpangan layar $Y$ dan sensitivitas osiloskop terhadap perubahan $V_d$ maupun $V_a$.</p>
  <h4>Poin bahasan</h4><p>Pasangan pelat vertikal dan horizontal; <em>trade-off</em> antara kecerahan layar ($V_a$ besar) dan sensitivitas defleksi ($S_E \propto 1/V_a$); konsep <em>post-deflection acceleration</em> (PDA).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang pelat $L$ ($\mathrm{m}$), jarak pelat $d$ ($\mathrm{m}$), jarak ke layar $D$ ($\mathrm{m}$), simpangan $Y = \frac{V_d L}{2dV_a}\left(\frac{L}{2}+D\right)$ ($\mathrm{m}$). Rujukan: Purcell & Morin (2013, Bab 6); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $y_{\mathrm{exit}} = V_d L^2/(4dV_a) \lt  d/2$, (2) hitung simpangan total $Y$ di layar, (3) tentukan faktor defleksi $1/S_E$ ($\mathrm{V\,cm^{-1}}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CRT Subbab 10A ($V_a = 2500\,\mathrm{V}$) dengan $L = 0{,}030\,\mathrm{m}$, $d = 0{,}012\,\mathrm{m}$, $D = 0{,}220\,\mathrm{m}$, dan $V_d = 180\,\mathrm{V}$, didapat $y_{\mathrm{exit}} = 1{,}350\,\mathrm{mm} \lt  6{,}0\,\mathrm{mm}$ dan $Y = 2{,}115\,\mathrm{cm}$. Latihan: Hitung tegangan maksimum $V_d$ sebelum berkas menyerempet tepi pelat.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek tepi pelat (dirujuk ke Bab 3E).</p>
  <h4>Keterkaitan</h4><p>Merupakan aplikasi terpadu dari Bab 3A–3B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek syarat $y_{\mathrm{exit}} \lt  d/2$ sehingga memperoleh simpangan teoretis yang mustahil lolos dari pelat.</p>
  </details>

  <details>
  <summary><h3>C. Defleksi Magnetik dengan Kumparan Yoke (CRT Layar Lebar)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pembelokan sudut lebar menggunakan medan magnetik transversal dari kumparan <em>yoke</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan simpangan layar untuk defleksi magnetik dan membandingkan penskalaan $V_a^{-1/2}$ terhadap $V_a^{-1}$.</p>
  <h4>Poin bahasan</h4><p>Busur lingkaran berjari-jari $R = m_e v_x/(eB)$ dalam zona magnet sepanjang $L_m$; sudut keluar $\sin\theta_m = L_m/R$; keunggulan sudut defleksi besar dan ketergantungan lebih lemah pada $V_a$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang efektif yoke $L_m$ ($\mathrm{m}$), medan transversal $B$ ($\mathrm{T}$), simpangan kecil $Y_m \approx \frac{e B L_m}{m_e v_x}\left(\frac{L_m}{2} + D\right)$ ($\mathrm{m}$). Rujukan: Purcell & Morin (2013, Bab 6); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $R = \sqrt{2m_e V_a/e}/B$, (2) hitung $\theta_m = \arcsin(L_m/R)$, (3) hitung posisi layar eksak $Y_m = R(1 - \cos\theta_m) + D\tan\theta_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron $V_a = 10\,\mathrm{kV}$ ($v_x = 5{,}93\times 10^7\,\mathrm{m\,s^{-1}}$) melewati yoke $L_m = 0{,}040\,\mathrm{m}$ dengan $B = 2{,}0\,\mathrm{mT}$ menuju layar $D = 0{,}250\,\mathrm{m}$. Diperoleh $R = 0{,}169\,\mathrm{m}$, $\theta_m = 13{,}7^\circ$, dan $Y_m = 6{,}57\,\mathrm{cm}$. Latihan: Bandingkan perubahan simpangan jika $V_a$ dinaikkan $4\times$ pada defleksi magnetik vs elektrostatik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pembangkit arus gigi gergaji induktif untuk yoke televisi.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan mekanisme Bab 3B (listrik) dan Bab 5A (magnetik) pada satu perangkat nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai aproksimasi sudut kecil $\tan\theta \approx \theta$ ketika sudut defleksi yoke TV mencapai $45^\circ$–$55^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Batas Frekuensi dan Waktu Transit pada Defleksi Sinyal Cepat</h3></summary>
  <p><strong>Catatan:</strong> Menilai distorsi fase dan pelemahan amplitudo ketika periode sinyal $V_d(t)$ mendekati waktu transit elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menghitung waktu transit $\tau_t = L/v_x$ dan batas frekuensi osiloskop CRT sederhana.</p>
  <h4>Poin bahasan</h4><p>Waktu transit elektron melintasi pelat; faktor penurunan sensitivitas $\mathrm{sinc}(\omega\tau_t/2)$; prinsip pelat defleksi gelombang berjalan (<em>traveling-wave deflection</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu transit $\tau_t = L/v_x$ ($\mathrm{s}$); sudut transit $\theta_t = \omega\tau_t$ ($\mathrm{rad}$); faktor redaman $|\sin(\theta_t/2)/(\theta_t/2)|$. Rujukan: Purcell & Morin (2013, Bab 6); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\tau_t = L/v_x$, (2) tentukan frekuensi saat sensitivitas turun ke $-3\,\mathrm{dB}$: $f_{-3\,\mathrm{dB}} \approx 0{,}443/\tau_t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CRT Subbab 10A–10B ($L = 0{,}030\,\mathrm{m}$, $v_x = 2{,}965\times 10^7\,\mathrm{m\,s^{-1}}$), $\tau_t = 1{,}012\,\mathrm{ns}$ dan $f_{-3\,\mathrm{dB}} \approx 438\,\mathrm{MHz}$. Latihan: Hitung sensitivitas relatif tepat pada frekuensi $f = 1/\tau_t$.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan kapasitansi parasitik rangkaian penggerak pelat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep medan listrik berubah waktu (Bab 2E) ke batas kinerja instrumen CRT.</p>
  <h4>Kesalahan umum</h4><p>Mengira layar CRT mampu melukis sinyal RF beberapa GHz secara akurat tanpa koreksi waktu transit.</p>
  </details>

  <details>
  <summary><h3>E. Perisai Magnetik Mu-Metal dan Pengaruh Medan Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran nol berkas elektron akibat medan magnetik bumi di sepanjang lintasan CRT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan simpangan parasitik oleh medan $B_{\mathrm{bumi}} \approx 50\,\mu\mathrm{T}$ pada tabung tanpa perisai.</p>
  <h4>Poin bahasan</h4><p>Gaya Lorentz kecil sepanjang seluruh tabung ($D \sim 0{,}30\,\mathrm{m}$); estimasi radius kelengkungan akibat $B_{\mathrm{bumi}}$; fungsi perisai paduan permeabilitas tinggi (mu-metal).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan parasitik $Y_b \approx \frac{e B_{\mathrm{bumi}} L_{\mathrm{tab}}^2}{2 m_e v_x}$ ($\mathrm{m}$). Rujukan: Purcell & Morin (2013, Bab 6); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $Y_b$ untuk orientasi terburuk ($\mathbf{B}_{\mathrm{bumi}}\perp\mathbf{v}_x$) dan bandingkan terhadap resolusi garis layar ($\sim 0{,}5\,\mathrm{mm}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron $V_a = 1500\,\mathrm{V}$ ($v_x = 2{,}30\times 10^7\,\mathrm{m\,s^{-1}}$) menempuh panjang tabung $L_{\mathrm{tab}} = 0{,}30\,\mathrm{m}$ di medan $B_{\mathrm{bumi}} = 50\,\mu\mathrm{T}$. Pergeseran mencapai $Y_b = 1{,}72\,\mathrm{cm}$ tanpa perisai. Latihan: Hitung pergeseran jika tegangan anoda dinaikkan ke $15\,\mathrm{kV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori magnetisasi domain bahan feromagnetik mu-metal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan kesadaran kalibrasi laboratorium sebelum beralih ke spektrograf massa (Bab 11–12).</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengaruh medan magnet latar kecil ketika panjang lintasan bebas partikel ringan sangat besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Spektrograf Massa Pengantar: Thomson dan Dempster</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dua arsitektur spektrograf massa perintis: metode parabola J. J. Thomson (1913) untuk ion bermassa-kecepatan beragam dan spektrograf magnetik 180° A. J. Dempster (1918).</p>

  <details>
  <summary><h3>A. Spektrograf Parabola Thomson (1913): Medan E dan B Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan parabola $(z^2 \propto (q/m)y)$ yang memisahkan isotop sekaligus menghilangkan variasi kecepatan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan bahwa ion dengan $q/m$ sama namun kecepatan berbeda jatuh pada satu kurva parabola unik.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi medan $\mathbf{E} \parallel \mathbf{B}$ tegak lurus terhadap arah berkas awal $\mathbf{v}_0 = v_0\hat{\mathbf{i}}$; eliminasi $v_0$; penemuan isotop neon ($^{20}\mathrm{Ne}$ dan $^{22}\mathrm{Ne}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan listrik $y = \frac{qEL}{mv_0^2}(L/2 + D)$ ($\mathrm{m}$); simpangan magnetik $z = \frac{qBL}{mv_0}(L/2 + D)$ ($\mathrm{m}$). Sumber: Thomson (1897, Phil. Mag. 44, 293–316); Zangwill (2013, Bab 10); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi $v_0$: dari $z$ diperoleh $v_0 = \frac{qBL}{mz}(L/2+D)$, substitusi ke $y$ menghasilkan $z^2 = \frac{q}{m}\frac{B^2 L(L/2+D)}{E} y$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua ion bermuatan tunggal jatuh pada $y = 1{,}00\,\mathrm{cm}$ dengan $z_{20} = 2{,}10\,\mathrm{cm}$ dan $z_{22} = 2{,}00\,\mathrm{cm}$, sehingga $m_{22}/m_{20} = (z_{20}/z_{22})^2 = 1{,}1025$. Latihan: Jelaskan mengapa pada kurva parabola Thomson tidak ada titik di pusat koordinat $(0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan simpangan kecil dan medan seragam koeksisten.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3 (defleksi listrik) dan Bab 5 (defleksi magnetik) secara simultan dengan orientasi sejajar.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan konfigurasi Thomson ($\mathbf{E}\parallel\mathbf{B}$) dengan filter kecepatan Wien ($\mathbf{E}\perp\mathbf{B}$).</p>
  </details>

  <details>
  <summary><h3>B. Spektrograf Magnetik 180° Dempster (1918)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemisahan ion monokinetik hasil pemercepatan tegangan $V_a$ melalui lintasan setengah lingkaran magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menurunkan diameter tumbukan $D_i = \frac{2}{B}\sqrt{\frac{2mV_a}{q}}$ dan jarak pisah antar-isotop.</p>
  <h4>Poin bahasan</h4><p>Pemercepatan ion melalui celah $V_a$; pembelokan $180^\circ$ dalam medan $\mathbf{B}$ seragam; hubungan $m \propto D_i^2$; penyapuan $V_a$ atau $B$ untuk kolektor celah tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter orbit $D_i = 2r_L = \frac{2}{B}\sqrt{\frac{2mV_a}{q}}$ ($\mathrm{m}$); dispersi massa $\Delta D_i / \Delta m \approx D_i/(2m)$. Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $v = \sqrt{2qV_a/m}$, (2) substitusi ke $D_i = 2mv/(qB)$, (3) selisih posisi $\Delta D = D_2 - D_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion $^{6}\mathrm{Li}^+$ dan $^{7}\mathrm{Li}^+$ dipercepat oleh $V_a = 1500\,\mathrm{V}$ ke dalam $B = 0{,}20\,\mathrm{T}$. Diperoleh $D_6 = 13{,}64\,\mathrm{cm}$ dan $D_7 = 14{,}74\,\mathrm{cm}$ (terpisah $1{,}10\,\mathrm{cm}$). Latihan: Hitung tegangan $V_a$ baru yang menggeser posisi $^{7}\mathrm{Li}^+$ tepat ke lokasi awal $^{6}\mathrm{Li}^+$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan sebaran energi termal awal ion dari sumber filamen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 2B dan Bab 5A ke instrumen spektroskopi isotop.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jari-jari $r_L$ alih-alih diameter $2r_L$ untuk jarak antara celah masuk dan pelat detektor.</p>
  </details>

  <details>
  <summary><h3>C. Sifat Pemfokusan Arah Orde Pertama pada Sudut 180°</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa berkas ion sedikit divergen tetap memfokus kembali setelah menempuh sudut $180^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung pelebaran garis detektor $\Delta D_a \approx r_L\alpha_d^2$ akibat sudut masuk $\alpha_d$.</p>
  <h4>Poin bahasan</h4><p>Geometri tali busur lingkaran berdiameter $2r_L\cos\alpha_d$; ketiadaan suku linier $\mathcal{O}(\alpha_d)$; peran lebar celah masuk dan sudut divergensi maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut divergensi masuk $\alpha_d$ ($\mathrm{rad}$); aberasi sudut orde kedua $\Delta D_a = 2r_L(1 - \cos\alpha_d) \approx r_L\alpha_d^2$ ($\mathrm{m}$). Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: ion bersudut $\pm\alpha_d$ memotong garis detektor di $x = 2r_L\cos\alpha_d \approx 2r_L - r_L\alpha_d^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $r_L = 10{,}0\,\mathrm{cm}$ dan $\alpha_d = 3{,}0^\circ = 0{,}0524\,\mathrm{rad}$, lebar bayangan fokus hanya $\Delta D_a = 0{,}274\,\mathrm{mm}$. Latihan: Hitung sudut divergensi maksimum agar $\Delta D_a \le 0{,}10\,\mathrm{mm}$ pada $r_L = 15\,\mathrm{cm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemfokusan bidang equatorial (radial).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan arsitektur setengah lingkaran Dempster dan Bainbridge.</p>
  <h4>Kesalahan umum</h4><p>Mengira divergensi sudut kecil memperlebar garis secara linier terhadap $\alpha_d$ di semua sudut sektor magnetik.</p>
  </details>

  <details>
  <summary><h3>D. Sensitivitas terhadap Sebaran Energi dan Kebutuhan Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis faktor pengganggu berupa energi awal $\Delta K$ dan tumbukan gas sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membandingkan pelebaran garis akibat $\Delta V_a/V_a$ terhadap jarak pisah dua isotop berdekatan.</p>
  <h4>Poin bahasan</h4><p>Propagasi $\Delta D_E / D = \Delta V_a / (2V_a)$; syarat pemisahan $\Delta m / m > \Delta V_a / V_a$; kebutuhan jalur bebas rata-rata $\lambda_{\mathrm{mfp}} \gg \pi r_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat pemisahan energi: $\Delta V_a / V_a \lt  \Delta m / m$ (mengabaikan lebar celah). Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\Delta m/m$ target, (2) bandingkan dengan stabilitas catu daya $\Delta V_a/V_a$ plus sebaran energi awal, (3) pastikan vakum memadai ($\sim 10^{-4}\,\mathrm{Pa}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memisahkan massa $100\,u$ dan $101\,u$ ($\Delta m/m = 1\%$), fluktuasi tegangan total wajib jauh di bawah $1\%$ (mis. $\lt 0{,}1\%$). Latihan: Tentukan batas $\Delta V_a$ dalam volt jika $V_a = 2000\,\mathrm{V}$ dan $\Delta m/m = 0{,}005$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain pompa turbomolekuler atau vakum ultra-tinggi (UHV).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi selektor kecepatan Wien pada spektrograf Bainbridge (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sebaran energi awal ion pada sumber pelepasan gas.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Arsitektur Thomson vs Dempster</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan, keterbatasan, dan keluaran data antara spektrograf parabola dan magnetik $180^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur yang paling sesuai untuk identifikasi rasio $q/m$ kualitatif maupun kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Skala linear vs kuadratik terhadap $m$; sensitivitas terhadap distribusi kecepatan sumber; pelat foto vs kolektor Faraday cup.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter evaluasi: orientasi medan, dispersi posisi terhadap massa, syarat sumber ion, dan rezim pemakaian. Rujukan: Thomson (1897, Phil. Mag. 44, 293–316); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: periksa jenis sumber ion (polikinetik vs monokinetik), kebutuhan linearitas skala, dan efisiensi kolektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sumber lucutan gas berkecepatan lebar, metode Thomson tetap menghasilkan parabola tajam, sementara Dempster memerlukan sumber monokinetik. Latihan: Susun matriks keputusan untuk memisahkan isotop lithium dari sumber ionisasi permukaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektrometer massa kuadrupol RF maupun trap ion Fourier (FT-ICR).</p>
  <h4>Keterkaitan</h4><p>Menghantar langsung ke spektrograf Bainbridge (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan metode Thomson selalu lebih rendah nilainya dibanding Dempster tanpa memperhitungkan toleransinya terhadap sebaran kecepatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Spektrograf Massa Bainbridge, Resolusi, dan Isotop</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan filter kecepatan Wien (Bab 7) di depan ruang pembelokan magnetik 180° (Bab 11) menjadi spektrograf massa Bainbridge (1933) dengan skala massa linear terhadap posisi detektor.</p>

  <details>
  <summary><h3>A. Arsitektur Gabungan Selektor Wien dan Magnet 180°</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan linear antara posisi tumbukan $D = 2r_L$ dan rasio massa-muatan $m/q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung diameter lintasan dan jarak pisah antar-isotop secara eksak pada spektrograf Bainbridge.</p>
  <h4>Poin bahasan</h4><p>Tahap 1 selektor kecepatan $v_s = E/B_1$; Tahap 2 ruang magnet $B_2$ membelokkan ion menjadi setengah lingkaran berdiameter $D = 2mv_s/(|q|B_2)$; kasus $B_1 = B_2 = B$ memberi $D = 2mE/(|q|B^2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter tumbukan $D = \frac{2 m E}{|q| B_1 B_2}$ ($\mathrm{m}$); CODATA 2022: $u = 1{,}66053906892\times 10^{-27}\,\mathrm{kg}$. Rujukan: Bainbridge & Jordan (1936, Phys. Rev. 50, 282).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $v_s = E/B_1$, (2) hitung $D_1$ dan $D_2$, (3) selisih posisi $\Delta D = \frac{2(m_2 - m_1)v_s}{|q|B_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ion $^{20}\mathrm{Ne}^+$ dan $^{22}\mathrm{Ne}^+$ pada $E = 6{,}0\times 10^4\,\mathrm{V\,m^{-1}}$, $B_1 = B_2 = 0{,}25\,\mathrm{T}$ ($v_s = 2{,}40\times 10^5\,\mathrm{m\,s^{-1}}$) menghasilkan $D_{20} = 39{,}80\,\mathrm{cm}$, $D_{22} = 43{,}78\,\mathrm{cm}$, dan $\Delta D = 3{,}980\,\mathrm{cm}$. Latihan: Hitung jarak pisah untuk ion $^{35}\mathrm{Cl}^+$ dan $^{37}\mathrm{Cl}^+$ pada alat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ion bermuatan tunggal ($q = +e$); kasus bermuatan ganda dibahas pada Subbab 12D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara utuh Bab 7A dan Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kuadratik Dempster ($D \propto \sqrt{m}$) untuk spektrograf Bainbridge yang sebenarnya linear ($D \propto m$).</p>
  </details>

  <details>
  <summary><h3>B. Daya Pisah (Resolving Power) dan Lebar Celah Detektor</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus daya pisah massa $R_m = m/\Delta m_{\min}$ dari geometri celah dan dispersi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menentukan lebar celah maksimum agar dua isotop berdekatan atau isobar masih terpisah jelas.</p>
  <h4>Poin bahasan</h4><p>Kriteria pemisahan puncak dasar-ke-dasar; hubungan $R_m = D / (2s)$ untuk celah selebar $s$; kontribusi pita kecepatan $\Delta v/v_s$ dari filter Wien.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya pisah massa $R_m = m/\Delta m$ (tak berdimensi); dispersi massa linear $dD/dm = D/m$. Rujukan: Bainbridge & Jordan (1936, Phys. Rev. 50, 282); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\Delta D = D(\Delta m/m)$, (2) bandingkan dengan $\Delta D_{\mathrm{tot}} = s_e + s_d + r_L\alpha_d^2 + D(\Delta v/v_s)$, (3) puncak terpisah bila $\Delta D > \Delta D_{\mathrm{tot}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $D = 40{,}0\,\mathrm{cm}$ dan lebar profil puncak efektif $0{,}40\,\mathrm{mm}$, maka $R_m = 400 / 0{,}40 = 1000$. Latihan: Hitung $R_m$ minimum untuk memisahkan doublet isobar $^{14}\mathrm{N}_2^+$ ($28{,}0061\,u$) dan $^{12}\mathrm{C}^{16}\mathrm{O}^+$ ($27{,}9949\,u$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optika ion pemfokusan ganda (Mattauch–Herzog) secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari analisis resolusi filter Wien (Bab 7C) dan aberasi sudut (Bab 11C).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lebar berkas akibat pita kecepatan sisa $\Delta v/v_s$ yang keluar dari filter Wien.</p>
  </details>

  <details>
  <summary><h3>C. Spektrograf Sektor Magnetik dan Pemfokusan Barber</h3></summary>
  <p><strong>Catatan:</strong> Memperluas geometri $180^\circ$ ke sektor magnetik sudut $\Phi_m$ (mis. $60^\circ$ atau $90^\circ$) yang lebih ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan aturan pemfokusan geometris Barber untuk penempatan sumber dan detektor di luar magnet.</p>
  <h4>Poin bahasan</h4><p>Aturan garis lurus Barber: sumber, pusat kelengkungan magnet, dan detektor segaris; keunggulan sektor $60^\circ$ yang jauh lebih ringkas dan ekonomis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut sektor magnet $\Phi_m$ ($\mathrm{rad}$); jarak objek-citra simetris $l_1 = l_2 = r_L \cot(\Phi_m/2)$. Rujukan: Bainbridge & Jordan (1936, Phys. Rev. 50, 282); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih sudut sektor $\Phi_m$, (2) hitung $l = r_L\cot(\Phi_m/2)$, (3) tempatkan sumber dan detektor pada jarak $l$ dari batas kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada magnet sektor simetris $60^\circ$ dengan $r_L = 20{,}0\,\mathrm{cm}$, jarak sumber dan detektor adalah $l = 20\cot(30^\circ) = 34{,}64\,\mathrm{cm}$. Latihan: Verifikasi bahwa pada $\Phi_m = 180^\circ$ diperoleh $l = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan aturan geometris orde pertama untuk batas kutub tegak lurus berkas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan evolusi praktis dari desain klasik $180^\circ$ ke spektrometer laboratorium modern.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan detektor terlalu dekat dengan tepi kutub magnet $60^\circ$ tanpa mengikuti aturan Barber.</p>
  </details>

  <details>
  <summary><h3>D. Gangguan Ion Bermuatan Ganda dan Fragmen Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis munculnya sinyal pada posisi massa efektif $m/2$ akibat ion bermuatan ganda ($Z \ge 2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membedakan isotop sejati dari artefak ion bermuatan ganda berdasarkan rasio $m/Z$.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan diameter terhadap $m/q$; tumpang tindih $^{16}\mathrm{O}_2^+$ ($32$) vs $^{16}\mathrm{O}^+$ ($16$) dan $^{20}\mathrm{Ne}^{2+}$ ($10$); deteksi puncak setengah-bilangan bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi efektif $D(m, Z) = \frac{2 m v_s}{Z e B_2}$; rasio massa terhadap muatan $m/Z$ ($\mathrm{u\,e^{-1}}$). Rujukan: Bainbridge & Jordan (1936, Phys. Rev. 50, 282); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: periksa keberadaan pasangan puncak pada $m/2$ dan cari puncak setengah-bilangan bulat (seperti $m/Z = 10{,}5$) sebagai penanda ion bermuatan ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada alat Bainbridge Subbab 12A ($D_{20} = 39{,}80\,\mathrm{cm}$), ion $^{22}\mathrm{Ne}^{2+}$ muncul di $D = 21{,}89\,\mathrm{cm}$ (setara posisi massa $11$). Latihan: Tentukan posisi tumbukan ion $^{14}\mathrm{N}^{2+}$ dan $^{12}\mathrm{C}^+$ serta nilai $m/Z$ masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fragmentasi kimia organik (MS/MS).</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian pembacaan spektrum nyata dari rumus Bainbridge Subbab 12A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap garis pada detektor pasti mewakili ion bermuatan tunggal ($Z=+1$).</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi Massa Presisi dan Defek Massa Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kemampuan pemisahan doublet massa Bainbridge terhadap pengukuran energi ikat inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung defek massa $\Delta m$ dan energi ikat dari selisih posisi garis tipis.</p>
  <h4>Poin bahasan</h4><p>Presisi tinggi Bainbridge & Jordan (1936) dalam menguji $E = mc^2$; pemisahan doublet isobar.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi massa CODATA 2022: $1\,u\,c^2 = 931{,}49410372\,\mathrm{MeV}$. Rujukan: Bainbridge & Jordan (1936, Phys. Rev. 50, 282); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ukur $\Delta D$ terhadap garis standar $^{12}\mathrm{C}^+$ ($12{,}000000\,u$), (2) hitung $\Delta m = m_{\mathrm{ref}}(\Delta D/D_{\mathrm{ref}})$, (3) konversi ke $\mathrm{MeV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih massa antara $^2\mathrm{H}_2^+$ ($4{,}028204\,u$) dan $^4\mathrm{He}^+$ ($4{,}002603\,u$) adalah $\Delta m = 0{,}025601\,u$, setara $23{,}85\,\mathrm{MeV}$. Latihan: Jika $D(^4\mathrm{He}^+) = 20{,}00\,\mathrm{cm}$, hitung jarak pisah fisik kedua garis doublet dalam $\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori reaksi fusi inti (milik cabang Fisika Nuklir dan Partikel).</p>
  <h4>Keterkaitan</h4><p>Menutup blok spektrograf massa (Bab 11–12) dengan jembatan ke fisika inti eksperimental.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan massa isotop ke bilangan bulat $A$ saat menghitung energi ikat inti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Prinsip Siklotron Klasik: Dee, Resonansi, dan Ekstraksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan sifat isokronisme nonrelativistik (Bab 5B) dan medan listrik bolak-balik (Bab 2E) pada desain siklotron klasik Ernest O. Lawrence dan M. Stanley Livingston (1932).</p>

  <details>
  <summary><h3>A. Geometri Dua Elektroda Dee dan Mekanisme Resonansi RF</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sumber tegangan bolak-balik berfrekuensi tetap mempercepat ion secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan kondisi resonansi $f_{\mathrm{RF}} = f_c$ dan melacak pertambahan jari-jari orbit.</p>
  <h4>Poin bahasan</h4><p>Sangkar Faraday di dalam tiap dee ($\mathbf{E} = 0$); medan RF hanya di celah antar-dee; percepatan dua kali tiap putaran penuh ($2|q|V_{\mathrm{dee}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi RF $f_{\mathrm{RF}}$ ($\mathrm{Hz}$), tegangan puncak dee $V_{\mathrm{dee}}$ ($\mathrm{V}$), pertambahan energi per putaran $\Delta K_1 = 2|q|V_{\mathrm{dee}}$ ($\mathrm{J}$). Rujukan: Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $f_{\mathrm{RF}} = |q|B/(2\pi m)$, (2) pada tumbukan celah ke-$k$, $K_k = k|q|V_{\mathrm{dee}}$, (3) $r_k = \sqrt{2mK_k}/(|q|B) \propto \sqrt{k}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siklotron proton dengan $B = 1{,}50\,\mathrm{T}$ memerlukan $f_{\mathrm{RF}} = 22{,}868\,\mathrm{MHz}$. Jika $V_{\mathrm{dee}} = 40\,\mathrm{kV}$, ion memperoleh $80\,\mathrm{keV}$ tiap putaran. Latihan: Hitung perbandingan jarak celah lintasan antara putaran ke-1–2 vs putaran ke-99–100.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada siklotron klasik nonrelativistik; tidak membahas synchrotron (milik Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memadukan sifat isokronisme Bab 5B dengan osilasi tegangan Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kecepatan ion bertambah di dalam rongga dee (di dalam dee, ion hanya dibelokkan oleh $\mathbf{B}$).</p>
  </details>

  <details>
  <summary><h3>B. Energi Kinetik Maksimum dan Jumlah Putaran Ekstraksi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi keluar maksimum $K_{\max}$ yang sepenuhnya ditentukan oleh $B$ dan jari-jari kutub $R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membuktikan $K_{\max}$ bebas dari $V_{\mathrm{dee}}$, sedangkan jumlah putaran berbanding terbalik dengannya.</p>
  <h4>Poin bahasan</h4><p>Batas ekstraksi $r_k = R$; rumus $K_{\max} = q^2 B^2 R^2 / (2m)$; <em>trade-off</em> tegangan dee tinggi vs rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari maksimum dee $R$ ($\mathrm{m}$), energi maksimum $K_{\max}$ ($\mathrm{MeV}$), jumlah putaran $N = K_{\max}/(2|q|V_{\mathrm{dee}})$. Rujukan: Lawrence & Livingston (1932, Phys. Rev. 40, 19–35); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $K_{\max} = q^2 B^2 R^2 / (2m)$, (2) konversi ke $\mathrm{MeV}$, (3) hitung $N = K_{\max}/(2|q|V_{\mathrm{dee}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton pada $B = 1{,}50\,\mathrm{T}$, $R = 0{,}450\,\mathrm{m}$, dan $V_{\mathrm{dee}} = 40\,\mathrm{kV}$ mencapai $K_{\max} = 21{,}822\,\mathrm{MeV}$ setelah $N \approx 273$ putaran. Latihan: Hitung $K_{\max}$ untuk deuteron ($^2\mathrm{H}^+$) dan alfa ($^4\mathrm{He}^{2+}$) pada magnet yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi relativistik yang mulai signifikan sekitar $20\,\mathrm{MeV}$ (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter desain dasar yang diuji batas validitasnya pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggandakan $V_{\mathrm{dee}}$ menggandakan $K_{\max}$ (padahal hanya memangkas jumlah putaran menjadi separuhnya).</p>
  </details>

  <details>
  <summary><h3>C. Pemfokusan Lemah (Weak Focusing) oleh Medan Sedikit Melengkung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa garis medan magnet yang sedikit cembung ke luar menjaga ion di bidang tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menafsirkan tanda gaya pemulih vertikal $F_z$ ketika medan $B$ sedikit melemah ke arah jari-jari besar.</p>
  <h4>Poin bahasan</h4><p>Komponen radial $B_r \ne 0$ di luar $z = 0$; gaya $q v_\phi B_r$ mengarahkan ion kembali ke $z = 0$; indeks medan $0 \lt  n_f \lt  1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks medan $n_f = -\frac{r}{B}\frac{\partial B}{\partial r}$ (tak berdimensi); frekuensi osilasi vertikal $\nu_z = \sqrt{n_f}$. Rujukan: Lawrence & Livingston (1932, Phys. Rev. 40, 19–35); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pastikan $\partial B/\partial r \lt  0$ ($n_f > 0$) untuk fokus vertikal dan $n_f \lt  1$ untuk fokus radial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $B$ turun $2\%$ saat $r$ naik dari $0{,}20\,\mathrm{m}$ ke $0{,}40\,\mathrm{m}$, maka $n_f \approx 0{,}02$, menghasilkan gaya pemulih vertikal halus. Latihan: Jelaskan mengapa medan yang meningkat ke luar ($dB/dr > 0$) bersifat defokus vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemfokusan kuat kuadrupol (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Melengkapi dinamika 3D siklotron di luar bidang datar 2D ideal.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan medan magnet siklotron nyata dibuat $100\%$ seragam tanpa gradien radial kecil.</p>
  </details>

  <details>
  <summary><h3>D. Deflektor Elektrostatik untuk Ekstraksi Berkas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pemisahan berkas keluar dari orbit terakhir menuju tabung target eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menghitung besar medan listrik deflektor untuk meluruskan berkas pada radius $R$.</p>
  <h4>Poin bahasan</h4><p>Pembatalan sebagian gaya magnetik di celah ekstraksi; pelat septum tipis bertegangan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan ekstraksi karakteristik $E_{\mathrm{ext}} \sim 0{,}1\text{–}0{,}15\,v_{\max} B$ ($\mathrm{V\,m^{-1}}$). Rujukan: Lawrence & Livingston (1932, Phys. Rev. 40, 19–35); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $v_{\max} = qBR/m$, (2) tentukan fraksi pembatalan gaya sentripetal agar berkas keluar melewati septum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton $21{,}82\,\mathrm{MeV}$ ($v_{\max} = 6{,}46\times 10^7\,\mathrm{m\,s^{-1}}$) dalam $B = 1{,}50\,\mathrm{T}$ memiliki $v_{\max}B = 9{,}70\times 10^7\,\mathrm{V\,m^{-1}}$; deflektor praktis memakai $\sim 1{,}0\text{–}1{,}5\times 10^7\,\mathrm{V\,m^{-1}}$. Latihan: Hitung jarak pisah antar-putaran terakhir pada siklotron Subbab 13B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekstraksi <em>stripping foil</em> ion negatif $\mathrm{H}^-$.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus penuh operasi siklotron klasik dari injeksi sampai ekstraksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap deflektor elektrostatik harus membalik $100\%$ gaya magnetik secara seketika.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa Elektron Tidak Dapat Dipercepat dengan Siklotron Klasik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan melalui perbandingan massa diam mengapa siklotron klasik gagal untuk elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menunjukkan pada energi berapa elektron mengalami pergeseran frekuensi siklotron sebesar $5\%$.</p>
  <h4>Poin bahasan</h4><p>Energi diam elektron ($0{,}511\,\mathrm{MeV}$) yang $1836\times$ lebih kecil dari proton ($938{,}3\,\mathrm{MeV}$); kenaikan cepat faktor $\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang energi pada galat $\Delta f / f = \delta$: $K = mc^2\left(\frac{1}{1-\delta} - 1\right)$ ($\mathrm{MeV}$). Rujukan: Lawrence & Livingston (1932, Phys. Rev. 40, 19–35); Griffiths (2023, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: substitusikan $\delta = 0{,}05$ ($\gamma = 1{,}0526$) untuk elektron dan proton lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penurunan frekuensi $5\%$ dicapai elektron pada $K = 26{,}9\,\mathrm{keV}$, sedangkan proton baru pada $K = 49{,}4\,\mathrm{MeV}$. Latihan: Hitung energi proton pada penurunan frekuensi sebesar $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Solusi bagi elektron (betatron, synchrotron) diarahkan ke Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju analisis defasing relativistik pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan elektron gagal dipercepat karena muatannya kecil, padahal penyebabnya adalah massa diamnya yang kecil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Batas Nonrelativistik dan Defasing pada Siklotron</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kapan isokronisme Bab 5B dan siklotron Bab 13 runtuh akibat peningkatan $\gamma m$, menghitung akumulasi pergeseran fase per putaran, dan menunjuk arah solusinya tanpa merambah desain akselerator lanjut (Buku 08).</p>

  <details>
  <summary><h3>A. Frekuensi Siklotron Relativistik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan energi terhadap frekuensi orbit dari $d(\gamma m\mathbf{v})/dt = q\mathbf{v}\times\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung faktor $\gamma$ dan penurunan persentase frekuensi untuk proton puluhan MeV.</p>
  <h4>Poin bahasan</h4><p>Kekekalan kelajuan dan $\gamma$ dalam $\mathbf{B}$ murni; $r_L = \gamma mv/(|q|B) = p/(|q|B)$; penurunan $\omega_{\mathrm{rel}} = \omega_0/\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Lorentz $\gamma = 1 + K/(mc^2)$; pergeseran frekuensi $\Delta f/f_0 = 1/\gamma - 1 \approx -K/(mc^2)$. Rujukan: Zangwill (2013, Bab 22); Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\gamma = 1 + K/(mc^2)$, (2) hitung $f_{\mathrm{rel}} = f_0/\gamma$, (3) tentukan $\Delta f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton Subbab 13B ($K_{\max} = 21{,}82\,\mathrm{MeV}$) memiliki $\gamma = 1{,}02326$, sehingga frekuensi turun $2{,}27\%$ (dari $22{,}868\,\mathrm{MHz}$ ke $22{,}348\,\mathrm{MHz}$). Latihan: Hitung penurunan frekuensi deuteron ($mc^2 = 1875{,}6\,\mathrm{MeV}$) pada $K = 21{,}82\,\mathrm{MeV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kovariansi tensor medan $F^{\mu\nu}$ (milik Buku 07).</p>
  <h4>Keterkaitan</h4><p>Mengkuantifikasi ambang $\gamma$ dari Bab 1D dan 13E.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\gamma = (1 - 2K/mc^2)^{-1/2}$ alih-alih $\gamma = 1 + K/(mc^2)$.</p>
  </details>

  <details>
  <summary><h3>B. Akumulasi Pergeseran Fase (Phase Slip) Lintas Celah Dee</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lag fase $\Delta\phi$ yang menumpuk ketika $f_{\mathrm{RF}}$ tetap sementara $f_{\mathrm{rel}}$ turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memodelkan pergeseran fase kuadratik terhadap jumlah putaran $N$.</p>
  <h4>Poin bahasan</h4><p>Pergeseran per putaran $\delta\phi \approx 2\pi(\gamma - 1)$; akumulasi $\Delta\phi \propto N^2$; batas pengereman $\Delta\phi = \pi/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fase total $\Delta\phi(N) \approx \pi N^2 \frac{\Delta K_1}{mc^2}$ ($\mathrm{rad}$); batas putaran $N_{\max} = \sqrt{mc^2/(2\Delta K_1)}$. Rujukan: Zangwill (2013, Bab 22); Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: tetapkan $\Delta\phi(N_{\max}) = \pi/2$ dan hitung energi batas $K_{\mathrm{lim}} \approx \sqrt{mc^2\Delta K_1/2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dengan $\Delta K_1 = 80\,\mathrm{keV}$/putaran mencapai batas $\pi/2$ setelah $N_{\max} \approx 77$ putaran ($K_{\mathrm{lim}} \approx 6{,}1\,\mathrm{MeV}$ tanpa kompensasi frekuensi). Latihan: Hitung kenaikan $K_{\mathrm{lim}}$ bila $V_{\mathrm{dee}}$ dinaikkan menjadi $160\,\mathrm{kV}$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi kontinu tanpa kompensasi awal frekuensi RF.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa tegangan dee tinggi memperbesar batas energi siklotron klasik.</p>
  <h4>Kesalahan umum</h4><p>Mengira defasing tumbuh linear terhadap $N$ padahal akumulasinya kuadratik terhadap $N$.</p>
  </details>

  <details>
  <summary><h3>C. Optimasi Frekuensi RF terhadap Batas Energi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan trik mengatur $f_{\mathrm{RF}}$ sedikit di bawah $f_0$ untuk memperluas rentang energi efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung selisih energi saat pergeseran fase berayun dari $-\pi/2$ melewati $0$ hingga $+\pi/2$.</p>
  <h4>Poin bahasan</h4><p>Pergeseran awal $\Delta f/f_0 \approx -K_{\max}/(2mc^2)$ agar sinkronisasi terbaik terjadi di tengah rentang energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak energi efektif $K_{\mathrm{opt}} \approx \sqrt{2}\,K_{\mathrm{lim}}$ (orde pertama). Rujukan: Zangwill (2013, Bab 22); Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung deviasi rata-rata dan geser $f_{\mathrm{RF}}$ sebesar separuh penurunan frekuensi maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklotron Subbab 13B ($K_{\max} = 21{,}82\,\mathrm{MeV}$), pergeseran $f_{\mathrm{RF}}$ sebesar $-1{,}14\%$ memangkas deviasi maksimum menjadi setengahnya. Latihan: Tentukan berapa banyak putaran yang dihemat dari penyetelan ulang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol umpan balik RF waktu nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 14B dengan strategi praktis eksperimen siklotron historis.</p>
  <h4>Kesalahan umum</h4><p>Menyetel $f_{\mathrm{RF}}$ persis sama dengan $f_0$ sehingga seluruh deviasi fase menumpuk ke satu arah.</p>
  </details>

  <details>
  <summary><h3>D. Energi Kinetik vs Momentum Relativistik dalam Penentuan Radius</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal saat menghitung $r_L$ menggunakan rumus klasik pada energi menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu membandingkan $r_L$ eksak relativistik $p/(|q|B)$ terhadap rumus klasik $\sqrt{2mK}/(|q|B)$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $pc = \sqrt{K^2 + 2Kmc^2}$; rasio $r_{\mathrm{rel}}/r_{\mathrm{klas}} = \sqrt{1 + K/(2mc^2)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan magnetik relativistik $B\rho = \frac{\sqrt{K^2 + 2Kmc^2}}{|q|c}$ ($\mathrm{T\,m}$). Rujukan: Zangwill (2013, Bab 22); Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pakai rumus relativistik kapan pun $K/(mc^2) > 0{,}01$ agar galat posisi di bawah $0{,}5\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron $K = 0{,}50\,\mathrm{MeV}$ memiliki $r_{\mathrm{rel}}/r_{\mathrm{klas}} = 1{,}220$ (galat klasik $22\%$); proton $21{,}82\,\mathrm{MeV}$ memiliki rasio $1{,}0058$. Latihan: Hitung $r_L$ elektron $1{,}0\,\mathrm{MeV}$ dalam $B = 0{,}10\,\mathrm{T}$ secara eksak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lintasan tumbukan fisika energi tinggi.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi rumus jari-jari Bab 5A pada rezim energi menengah.</p>
  <h4>Kesalahan umum</h4><p>Menulis $r_L = \gamma m \sqrt{2K/m}/(|q|B)$ dengan menggabungkan $\gamma$ ke rumus $v$ nonrelativistik.</p>
  </details>

  <details>
  <summary><h3>E. Peta Arah Solusi Lanjut (Rujukan ke Buku 08)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum secara konseptual tiga jalan keluar mengatasi batas energi siklotron klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prinsip sinkrosiklotron, siklotron isokron, dan synchrotron sebagai tindak lanjut Buku 08.</p>
  <h4>Poin bahasan</h4><p>Sinkrosiklotron (modulasi $f_{\mathrm{RF}}(t)$); siklotron isokron/AVF ($B(r) \propto \gamma$); synchrotron ($B(t)$ dan $f_{\mathrm{RF}}(t)$ pada $r$ tetap).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter berubah ($f$, $B$, $r$) pada ketiga kelas akselerator. Rujukan: Zangwill (2013, Bab 22); Lawrence & Livingston (1932, Phys. Rev. 40, 19–35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: gunakan peta ini sebagai rujukan transisi ke Buku 08.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Siklotron medis proton modern $230\,\mathrm{MeV}$ memakai desain isokron AVF untuk berkas kontinu. Latihan: Identifikasi parameter konstan pada masing-masing ketiga mesin tersebut.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi tingkat konseptual agar tidak tumpang tindih dengan Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menutup blok siklotron (Bab 13–14) menuju medan tidak seragam (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Menguraikan perancangan rongga RF atau fokus kuat kuadrupol di dalam Buku 04.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Medan Tidak Seragam Dasar: Drift Gradien dan Kelengkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas aproksimasi pusat pemandu (<em>guiding center</em>) ketika $\mathbf{B}(\mathbf{r})$ berubah perlahan dalam ruang ($r_L \ll L_B$), mencakup drift gaya umum, drift gradien-B, dan drift kelengkungan.</p>

  <details>
  <summary><h3>A. Kriteria Variasi Spasial Lambat dan Pendekatan Guiding Center</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter kecil $\epsilon = r_L |\nabla B|/B$ yang mendasari pemisahan gerak cepat dan drift lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memeriksa sah-tidaknya aproksimasi pusat pemandu pada suatu geometri magnetik.</p>
  <h4>Poin bahasan</h4><p>Skala panjang variasi medan $L_B = B/|\nabla B|$; pemisahan girasi cepat ($\omega_c$) terhadap hanyutan lambat ($v_d \ll v_\perp$); batas di dekat titik nol magnetik ($B = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter adiabatik $\epsilon = r_L / L_B = r_L |\nabla B|/B$ (tak berdimensi); syarat $\epsilon \ll 1$. Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji: (1) hitung $r_L = mv_\perp/(|q|B)$, (2) estimasi $L_B = B/|\nabla B|$, (3) pastikan $\epsilon \lt  0{,}1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton $10\,\mathrm{keV}$ ($v_\perp = 1{,}38\times 10^6\,\mathrm{m\,s^{-1}}$) di $B = 30\,\mu\mathrm{T}$ memiliki $r_L = 480\,\mathrm{m}$. Dengan $L_B \approx 2100\,\mathrm{km}$, $\epsilon = 2{,}3\times 10^{-4} \ll 1$. Latihan: Evaluasi $\epsilon$ bagi elektron dengan energi kinetik dan medan sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi Hamiltonian orde tinggi atau teori plasma kinetik Vlasov.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat matematis bagi Bab 15 dan cermin magnetik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus drift pusat pemandu di daerah di mana $r_L$ sebanding dengan ukuran magnet.</p>
  </details>

  <details>
  <summary><h3>B. Drift Gaya Umum</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi drift $\mathbf{E}\times\mathbf{B}$ menjadi drift akibat gaya konstan sembarang $\mathbf{F}$ yang tegak lurus $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menurunkan $\mathbf{v}_F = (\mathbf{F}\times\mathbf{B})/(qB^2)$ dan membedakan drift bergantung-muatan dari drift listrik.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathbf{E} \to \mathbf{F}/q$ pada Bab 8A; arah drift gravitasi berlawanan untuk ion positif dan elektron sehingga menimbulkan arus listrik bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan drift gaya $\mathbf{v}_F = (\mathbf{F}\times\mathbf{B})/(qB^2)$ ($\mathrm{m\,s^{-1}}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) identifikasi gaya non-magnetik $\mathbf{F}$, (2) ambil komponen tegak lurus $\mathbf{B}$, (3) evaluasi $(\mathbf{F}\times\mathbf{B})/(qB^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dalam medan horizontal $B = 0{,}10\,\mathrm{T}$ mengalami drift gravitasi $v_g = mg/(eB) = 1{,}02\times 10^{-6}\,\mathrm{m\,s^{-1}}$. Latihan: Tunjukkan bahwa besar drift akibat gaya sentrifugal $m v_\parallel^2/R_c$ sebanding dengan energi paralel.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila gaya $\mathbf{F}$ bervariasi sangat lambat terhadap periode girasi $T_c$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8A ke penurunan drift kelengkungan pada Subbab 15D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua drift magnetik bebas dari tanda muatan $q$.</p>
  </details>

  <details>
  <summary><h3>C. Drift Gradien-B dan Perubahan Giroradius Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus kecepatan drift akibat medan yang semakin kuat ke satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung besar dan arah $\mathbf{v}_{\nabla B}$ untuk partikel bermuatan positif dan negatif.</p>
  <h4>Poin bahasan</h4><p>Kelengkungan lebih tajam di sisi $B$ kuat dan lebih lebar di sisi $B$ lemah; perataan gaya menghasilkan $\mathbf{v}_{\nabla B} = \frac{mv_\perp^2}{2qB^3}(\mathbf{B}\times\nabla B)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan drift gradien: $\mathbf{v}_{\nabla B} = \frac{K_\perp}{qB^3}(\mathbf{B}\times\nabla B)$ ($\mathrm{m\,s^{-1}}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan $\nabla B$, (2) hitung $\mathbf{B}\times\nabla B$, (3) kalikan dengan $K_\perp/(qB^3)$ dengan memperhatikan tanda $q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dengan $K_\perp = 1{,}0\,\mathrm{keV}$ di $B = 0{,}20\,\mathrm{T}$ dan $|\nabla B| = 0{,}050\,\mathrm{T\,m^{-1}}$ ($\perp\mathbf{B}$) memiliki $v_{\nabla B} = 1{,}25\times 10^3\,\mathrm{m\,s^{-1}}$. Latihan: Hitung arah dan besar drift jika proton diganti elektron dengan energi transversal sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku orde kedua $\mathcal{O}(\epsilon^2)$.</p>
  <h4>Keterkaitan</h4><p>Pasangan utama drift kelengkungan (Subbab 15D) pada medan vakum melengkung.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan $\mathbf{B}\times\nabla B$ menjadi $\nabla B\times\mathbf{B}$ sehingga arah hanyutan terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Drift Kelengkungan dan Drift Total Medan Vakum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan drift akibat gaya sentrifugal saat partikel mengikuti garis medan melengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menggabungkan drift gradien dan kelengkungan pada medan vakum ($\nabla\times\mathbf{B} = 0$).</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal $\mathbf{F}_c = m v_\parallel^2 \mathbf{R}_c / R_c^2$; $\mathbf{v}_R = \frac{mv_\parallel^2}{qR_c^2 B^2}(\mathbf{R}_c\times\mathbf{B})$; pada medan vakum $\nabla B/B = -\mathbf{R}_c/R_c^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Drift total medan vakum: $\mathbf{v}_{\mathrm{tot}} = \frac{m}{qB^3}\left(v_\parallel^2 + \frac{1}{2}v_\perp^2\right)(\mathbf{B}\times\nabla B)$ ($\mathrm{m\,s^{-1}}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pada daerah bebas arus ($\mathbf{J} = 0$), kedua drift searah dan dijumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton ($K_\parallel = K_\perp = 1{,}0\,\mathrm{keV}$) pada garis medan $R_c = 1{,}0\,\mathrm{m}$, $B = 0{,}20\,\mathrm{T}$ memiliki $v_R = 1{,}00\times 10^4\,\mathrm{m\,s^{-1}}$ dan $v_{\nabla B} = 5{,}00\times 10^3\,\mathrm{m\,s^{-1}}$ sehingga $v_{\mathrm{tot}} = 1{,}50\times 10^4\,\mathrm{m\,s^{-1}}$. Latihan: Jelaskan mengapa untuk plasma isotropik ($v_\perp^2 = 2v_\parallel^2$), $v_{\nabla B} = v_R$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakstabilan MHD dalam tokamak.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan arus cincin (<em>ring current</em>) yang mengelilingi bumi pada sabuk Van Allen (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $1/2$ di depan $v_\perp^2$ pada rumus gabungan medan vakum.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Kontekstual: Drift Longitudinal di Magnetosfer Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan drift gradien dan kelengkungan pada partikel terjebak di magnetosfer bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memprediksi arah drift longitudinal elektron dan proton di sekitar ekuator bumi.</p>
  <h4>Poin bahasan</h4><p>Orientasi medan bumi (selatan ke utara di ekuator, $\nabla B$ ke pusat bumi); proton hanyut ke barat dan elektron ke timur.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi skala drift di jarak $L_d R_E$: $v_d \sim \frac{3K}{q B_E R_E} L_d^2$ ($\mathrm{m\,s^{-1}}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan aturan tangan kanan pada $\mathbf{B}\times\nabla B$ di ekuator (utara $\times$ masuk ke bumi = barat) untuk $q > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $4\,R_E$ ($B \approx 4{,}8\times 10^{-7}\,\mathrm{T}$), proton $100\,\mathrm{keV}$ hanyut ke barat mengelilingi bumi dalam orde puluhan menit. Latihan: Tentukan arah drift elektron pada ketinggian sama.</p>
  <h4>Batas Cakupan</h4><p>Pengantar skala orde; model penuh magnetosfer tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghantar langsung ke pantulan cermin magnetik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira proton dan elektron hanyut ke arah barat bersama-sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Cermin Magnetik Dasar dan Invarian Adiabatik Pertama</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji gerak partikel di medan magnet yang membesar perlahan sepanjang garis medan ($\partial B/\partial z > 0$), membuktikan kekekalan momen magnetik orbital $\mu = mv_\perp^2/(2B)$, serta menurunkan syarat pantulan cermin magnetik dan kerucut lolos (<em>loss cone</em>).</p>

  <details>
  <summary><h3>A. Gaya Cermin Longitudinal dari Hukum Tanpa Monopol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gaya penahan aksial $F_z = -\mu (\partial B/\partial z)$ menuju daerah medan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan keberadaan $B_r$ dari $\nabla\cdot\mathbf{B} = 0$ dan menghitung gaya aksial pada orbit.</p>
  <h4>Poin bahasan</h4><p>Dalam koordinat silinder, $B_r \approx -\frac{r}{2}\frac{\partial B_z}{\partial z}$; perataan $F_z = -qv_\phi B_r$ menghasilkan $F_z = -\mu(\partial B/\partial z)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya cermin $F_z = -\mu \frac{\partial B}{\partial z}$ ($\mathrm{N}$), momen magnetik $\mu = \frac{mv_\perp^2}{2B}$ ($\mathrm{J\,T^{-1}}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: dengan $r = r_L$ dan $v_\phi = -\mathrm{sgn}(q) v_\perp$, diperoleh $\langle F_z \rangle = -\mu\frac{\partial B}{\partial z}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Proton dengan $\mu = 2{,}0\times 10^{-15}\,\mathrm{J\,T^{-1}}$ pada $\partial B/\partial z = 0{,}50\,\mathrm{T\,m^{-1}}$ merasakan $F_z = -1{,}0\times 10^{-15}\,\mathrm{N}$ ($a_z = -5{,}98\times 10^{11}\,\mathrm{m\,s^{-2}}$). Latihan: Jelaskan arah $F_z$ ketika partikel bergerak menjauhi daerah medan kuat.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi paraksial ($r_L \ll L_B$) dekat sumbu simetri.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil momen magnetik orbital Bab 6D dan $\nabla\cdot\mathbf{B} = 0$ dari Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya magnetik cermin melakukan usaha bersih (sebenarnya hanya mentransfer $K_\parallel \leftrightarrow K_\perp$).</p>
  </details>

  <details>
  <summary><h3>B. Bukti Kekekalan Momen Magnetik Orbital</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $d\mu/dt = 0$ selama variasi medan sepanjang lintasan berlangsung adiabatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu menggabungkan kekekalan $K$ dengan gaya cermin untuk membuktikan $\mu = \text{konstan}$.</p>
  <h4>Poin bahasan</h4><p>$dK_\parallel/dt = -\mu dB/dt$; karena $dK_\perp/dt = -dK_\parallel/dt$, diperoleh $d(\mu B)/dt = \mu dB/dt \implies d\mu/dt = 0$; keterkaitan dengan fluks $\Phi_B = 2\pi m\mu/q^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian adiabatik pertama: $\mu = \frac{K_\perp}{B} = \frac{K\sin^2\alpha}{B} = \text{konstan}$. Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan $\frac{\sin^2\alpha(z)}{B(z)} = \frac{\sin^2\alpha_0}{B_0}$; pantulan terjadi saat $\sin\alpha = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Partikel mulai di $B_0 = 0{,}10\,\mathrm{T}$, $\alpha_0 = 30^\circ$. Di $B = 0{,}20\,\mathrm{T}$, $\sin^2\alpha = 0{,}50 \implies \alpha = 45^\circ$. Latihan: Hitung fraksi $K_\perp/K$ di titik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invarian adiabatik kedua ($J$) maupun ketiga ($\Phi$).</p>
  <h4>Keterkaitan</h4><p>Teorema inti seluruh perhitungan cermin magnetik (Subbab 16C–16F).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\mu$ tetap kekal eksak pada lonjakan medan mendadak ($r_L \ge L_B$).</p>
  </details>

  <details>
  <summary><h3>C. Rasio Cermin, Titik Balik, dan Sudut Kerucut Lolos</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat perangkap partikel di dalam botol magnetik berdasarkan $R_m = B_{\max}/B_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung sudut kerucut lolos $\alpha_c$ dan fraksi partikel isotropik yang lolos.</p>
  <h4>Poin bahasan</h4><p>Rasio cermin $R_m = B_{\max}/B_0$; syarat lolos $\alpha_0 \lt  \alpha_c$; syarat pantul $\alpha_0 > \alpha_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio cermin $R_m = B_{\max}/B_0$; sudut kritis $\alpha_c = \arcsin(1/\sqrt{R_m})$; fraksi lolos isotropik $1 - \sqrt{1 - 1/R_m}$. Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $R_m$, lalu $\alpha_c = \arcsin(1/\sqrt{R_m})$, lalu bandingkan $\alpha_0$ terhadap $\alpha_c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $B_0 = 0{,}20\,\mathrm{T}$ dan $B_{\max} = 0{,}80\,\mathrm{T}$ ($R_m = 4$), $\alpha_c = 30{,}0^\circ$ dan fraksi lolos dari kedua ujung $13{,}4\%$. Latihan: Tentukan $R_m$ agar $\alpha_c = 15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan hamburan tumbukan yang mengisi ulang kerucut lolos.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kekekalan $\mu$ dari Subbab 16B pada desain perangkap magnetik.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan $K$ membuat partikel lebih mudah lolos (syarat pantulan bergantung pada $\alpha_0$, bukan $K$ selama $\epsilon \ll 1$).</p>
  </details>

  <details>
  <summary><h3>D. Energi Paralel-Transversal Sepanjang Pantulan</h3></summary>
  <p><strong>Catatan:</strong> Melacak pertukaran energi antara gerak maju dan gerak rotasi tanpa mengubah total $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu memodelkan potensial efektif 1D $U_{\mathrm{eff}}(z) = \mu B(z)$.</p>
  <h4>Poin bahasan</h4><p>Konservasi $K = \frac{1}{2}mv_\parallel^2 + \mu B(z)$; titik balik $B_m = K/\mu$; osilasi pantul harmonik pada profil parabolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial efektif $U_{\mathrm{eff}}(z) = \mu B(z)$ ($\mathrm{J}$); $v_\parallel(z) = \pm\sqrt{\frac{2}{m}[K - \mu B(z)]}$. Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $\mu$, susun $U_{\mathrm{eff}}(z)$, cari akar $U_{\mathrm{eff}}(z_m) = K$ untuk titik pantul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $B(z) = B_0(1 + z^2/L_m^2)$ dengan $L_m = 0{,}50\,\mathrm{m}$ dan $\alpha_0 = 45^\circ$, titik balik terjadi di $z_m = \pm 0{,}50\,\mathrm{m}$. Latihan: Tentukan frekuensi osilasi pantul bagi proton $10\,\mathrm{keV}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk medan statis; pemanasan adiabatik waktu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi mekanika ke simulasi pantulan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada $v_\parallel(z)$ setelah titik balik.</p>
  </details>

  <details>
  <summary><h3>E. Jari-Jari Larmor di Dekat Titik Balik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ukuran orbit berubah saat partikel mendekati daerah medan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $r_L(z) = r_{L0}\sqrt{B_0/B(z)}$ menyusut saat mendekati cermin.</p>
  <h4>Poin bahasan</h4><p>Karena $v_\perp \propto \sqrt{B}$, radius menyusut $\propto 1/\sqrt{B}$; fluks $\Phi_B = B\pi r_L^2$ tetap konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum penskalaan giroradius: $r_L(z) = \sqrt{2m\mu/(q^2 B(z))}$ ($\mathrm{m}$). Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: kalikan $B(z)\pi r_L^2(z)$ dan cocokkan dengan $B_0\pi r_{L0}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada cermin $R_m = 4$ (Subbab 16C), partikel yang berbalik di $B_{\max}$ memiliki $v_\perp$ dua kali lebih besar namun $r_L$ menyusut menjadi $0{,}5\,r_{L0}$. Latihan: Hitung rasio keliling orbit antara titik tengah dan titik balik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim adiabatik nonrelativistik.</p>
  <h4>Keterkaitan</h4><p>Memperjelas geometri visual tabung fluks tempat partikel terkurung.</p>
  <h4>Kesalahan umum</h4><p>Mengira bertambahnya $v_\perp$ memperbesar jari-jari orbit saat mendekati leher magnet.</p>
  </details>

  <details>
  <summary><h3>F. Aplikasi Konseptual: Sabuk Radiasi Van Allen dan Aurora</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model cermin magnetik pada terjebaknya partikel matahari di magnetosfer bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan rasio cermin kutub-ekuator terhadap terbentuknya aurora di lintang tinggi.</p>
  <h4>Poin bahasan</h4><p>Dipol bumi sebagai botol magnetik raksasa; tiga skala waktu ($T_c \ll T_{\mathrm{bounce}} \ll T_{\mathrm{drift}}$); partikel di kerucut lolos menumbuk atmosfer atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi rasio cermin dipol pada garis $L_d$: $R_m \approx L_d^3\sqrt{4 - 3/L_d}$. Rujukan: Chen (2016, Bab 2); Zangwill (2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pisahkan gerak girasi cepat, pantul utara-selatan, dan drift longitudinal timur-barat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $L_d = 4\,R_E$, rasio cermin besar membuat kerucut lolos hanya beberapa derajat; hanya partikel hampir sejajar garis medan yang memicu aurora. Latihan: Jelaskan mengapa aurora jarang muncul di ekuator.</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak membahas interaksi gelombang whistler.</p>
  <h4>Keterkaitan</h4><p>Menutup blok medan tidak seragam (Bab 15–16) sebelum pemodelan numerik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektron aurora datang langsung menuju ekuator dari matahari.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pemodelan Numerik Lintasan Muatan (Euler, Boris, RK4)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mentransformasikan persamaan gerak Lorentz menjadi algoritma komputasi yang stabil untuk memvalidasi solusi analitik Bab 2–16 serta menangani medan tidak seragam sebarang.</p>

  <details>
  <summary><h3>A. Diskretisasi dan Kegagalan Metode Euler Eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa Euler maju gagal melestarikan energi kinetik dalam medan magnetik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan pertumbuhan palsu $\|v^{n+1}\|^2 = (1 + \theta_c^2)\|v^n\|^2$ pada metode Euler eksplisit.</p>
  <h4>Poin bahasan</h4><p>Sistem ODE orde satu $(\dot{\mathbf{r}}, \dot{\mathbf{v}})$; penguatan energi per langkah $1 + (\omega_c\Delta t)^2$; spiral ke luar palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah waktu $\Delta t$ ($\mathrm{s}$), parameter $\theta_c = \omega_c\Delta t$ ($\mathrm{rad}$). Rujukan: Birdsall & Langdon (2004, Bab 4); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: jalankan $100$ langkah dengan $\theta_c = 0{,}2$; Euler memberi penguatan $(1{,}04)^{100} \approx 50{,}5\times$ alih-alih $1{,}000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\omega_c\Delta t = 0{,}10$, hanya dalam satu putaran penuh ($63$ langkah), energi Euler membengkak $87\%$. Latihan: Tentukan $\Delta t$ maksimum agar galat energi Euler dalam $10$ putaran $\lt  1\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori stabilitas metode implisit umum.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perlunya integrator pelestari energi Boris (Subbab 17B).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kesalahan fisika saat lintasan melingkar spiral ke luar akibat metode Euler.</p>
  </details>

  <details>
  <summary><h3>B. Algoritma Boris (Leapfrog) Pelestari Energi Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan 5 langkah standar pemisah listrik-magnetik pada algoritma Boris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mengimplementasikan Boris dan membuktikan $|\mathbf{v}^+| = |\mathbf{v}^-|$ eksak saat $\mathbf{E} = 0$.</p>
  <h4>Poin bahasan</h4><p>Setengah dorongan listrik, rotasi magnetik murni, setengah dorongan listrik akhir; simetri-waktu dan stabilitas jangka panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor $\mathbf{t} = \frac{q\mathbf{B}}{m}\frac{\Delta t}{2}$ dan $\mathbf{s} = \frac{2\mathbf{t}}{1 + |\mathbf{t}|^2}$; pergeseran fase $\theta_B = 2\arctan|\mathbf{t}|$. Rujukan: Birdsall & Langdon (2004, Bab 4); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) $\mathbf{v}^- = \mathbf{v}^{n-1/2} + \frac{q\mathbf{E}}{m}\frac{\Delta t}{2}$, (2) $\mathbf{v}' = \mathbf{v}^- + \mathbf{v}^-\times\mathbf{t}$, (3) $\mathbf{v}^+ = \mathbf{v}^- + \mathbf{v}'\times\mathbf{s}$, (4) $\mathbf{v}^{n+1/2} = \mathbf{v}^+ + \frac{q\mathbf{E}}{m}\frac{\Delta t}{2}$, (5) $\mathbf{r}^{n+1} = \mathbf{r}^n + \mathbf{v}^{n+1/2}\Delta t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\omega_c\Delta t = 0{,}20$ ($|\mathbf{t}| = 0{,}10$), Boris menjaga $|\mathbf{v}|$ tetap eksak hingga presisi titik-mengambang selama jutaan putaran dengan galat fase $\lt 0{,}33\%$ per langkah. Latihan: Buktikan $|\mathbf{v}^+|^2 = |\mathbf{v}^-|^2$.</p>
  <h4>Batas Cakupan</h4><p>Versi nonrelativistik; versi relativistik dengan $\mathbf{u} = \gamma\mathbf{v}$ dirujuk sebagai pengayaan.</p>
  <h4>Keterkaitan</h4><p>Tulang punggung verifikasi lintasan heliks (Bab 6), drift (Bab 8, 15), dan cermin magnetik (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Melupakan penempatan awal kecepatan pada setengah langkah waktu ($t = -\Delta t/2$).</p>
  </details>

  <details>
  <summary><h3>C. Runge–Kutta Orde Empat (RK4) vs Boris</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi fase jangka pendek RK4 terhadap kestabilan energi jangka panjang Boris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih antara RK4 dan Boris berdasarkan durasi simulasi.</p>
  <h4>Poin bahasan</h4><p>Galat global RK4 $\mathcal{O}(\Delta t^4)$; drift energi kecil namun monoton pada RK4 untuk simulasi panjang; 4 evaluasi medan vs 1 evaluasi Boris.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik evaluasi: galat posisi $\delta r/r_L$, galat energi $|K(t)-K_0|/K_0$, dan biaya evaluasi medan. Rujukan: Birdsall & Langdon (2004, Bab 4); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan RK4 ($\Delta t \le T_c/50$) untuk lintasan transit pendek presisi tinggi, atau Boris untuk ratusan-ribuan putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $1000$ putaran dalam cermin magnetik, Boris ($20$ langkah/putaran) hanya memakai $2\times 10^4$ evaluasi medan tanpa drift energi, vs $8\times 10^4$ evaluasi pada RK4. Latihan: Bandingkan biaya komputasi untuk $10^5$ langkah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode simplektik implisit tingkat tinggi.</p>
  <h4>Keterkaitan</h4><p>Panduan pemilihan solver bagi tugas proyek komputasi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan orde akurasi lebih tinggi (RK4) selalu lebih baik daripada pelestari struktur (Boris) pada durasi sangat panjang.</p>
  </details>

  <details>
  <summary><h3>D. Validasi Numerik dan Uji Konvergensi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol pengujian kode menggunakan benchmark analitik Bab 2–16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu melakukan uji konvergensi orde-2 (Boris) dan orde-4 (RK4) dengan memvariasikan $\Delta t$.</p>
  <h4>Poin bahasan</h4><p>Empat benchmark wajib: parabola listrik (Bab 3A), lingkaran Larmor (Bab 5A), sikloida (Bab 8B), dan pantulan cermin (Bab 16C).</p>
  <h4>Definisi &amp; notasi</h4><p>Orde konvergensi empiris $p = \log_2(\mathrm{Err}(\Delta t)/\mathrm{Err}(\Delta t/2))$. Rujukan: Birdsall & Langdon (2004, Bab 4); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: jalankan kode pada $(\Delta t, \Delta t/2, \Delta t/4)$, hitung galat maksimum, lalu periksa kemiringan log-log.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika galat posisi RK4 turun dari $1{,}6\times 10^{-5}\,\mathrm{m}$ ke $1{,}0\times 10^{-6}\,\mathrm{m}$ saat $\Delta t$ dibelah dua, rasio $16$ mengonfirmasi orde $p = 4$. Latihan: Tulis uji batas $|K - K_0|/K_0 \lt  10^{-10}$ untuk Boris pada $\mathbf{E} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Agnostik bahasa pemrograman (Python/C++/Julia).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan seluruh solusi tertutup Bab 2–16 sebagai tolok ukur verifikasi perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Langsung mensimulasikan medan rumit sebelum lulus uji benchmark lingkaran dan sikloida.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Simulasi: Defasing Siklotron dan Pantulan Cermin</h3></summary>
  <p><strong>Catatan:</strong> Merancang eksperimen numerik mini untuk memvisualisasikan dua fenomena non-trivial dari Bab 14 dan 16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merancang parameter input dan diagnostik untuk mengamati pergeseran fase siklotron maupun kerucut lolos cermin.</p>
  <h4>Poin bahasan</h4><p>Kasus 1: spiral proton siklotron dengan koreksi $\gamma$; Kasus 2: dua partikel pada $R_m = 4$ dengan $\alpha_0 = 28^\circ$ (lolos) dan $\alpha_0 = 32^\circ$ (terpantul).</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik utama: grafik $K(t)$, fase RF $\phi(t)$, serta $z(t)$ dan $\mu(t)/\mu_0$. Rujukan: Birdsall & Langdon (2004, Bab 4); Chen (2016, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan Boris dengan $\Delta t = T_c/40$ lokal di daerah $B_{\max}$ agar tidak melanggar resolusi putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada profil $R_m = 4$, partikel $\alpha_0 = 32^\circ$ berbalik sebelum puncak $B_{\max}$, sementara $\alpha_0 = 28^\circ$ menembus leher dengan $\mu(t)/\mu_0$ konstan dalam $\pm 1\%$. Latihan: Tambahkan gradien tajam di leher cermin dan amati pelanggaran $\mu$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi banyak partikel (PIC).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kompetensi fisika dan numerik Buku 04 dalam satu proyek.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\Delta t$ tanpa memeriksa $T_c$ lokal terpendek di daerah $B_{\max}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Aplikasi, Validasi Eksperimen, dan Batas ke Buku Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum matriks klasifikasi gerak muatan, protokol verifikasi dimensi, studi kasus desain spektrometer meja terpadu, serta jembatan menuju Buku 05–08.</p>

  <details>
  <summary><h3>A. Matriks Klasifikasi Lintasan Muatan dalam Medan E dan B</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kasus gerak partikel uji Buku 04 ke dalam satu peta keputusan analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengenali bentuk lintasan, besaran kekekalan, dan metode solusi hanya dari inspeksi $(\mathbf{E}, \mathbf{B}, \mathbf{v}_0)$.</p>
  <h4>Poin bahasan</h4><p>Rangkuman sistematis: 1D listrik, 2D parabola, lingkaran, heliks, selektor/sikloida/trokoida, parabola Thomson, serta drift dan cermin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci pemilah: nol-tidaknya $\mathbf{E}$ dan $\mathbf{B}$, sudut relatif, $\beta = v/c$, dan $\epsilon = r_L/L_B$. Rujukan: Griffiths (2023); Zangwill (2013); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: uji $\beta \ll 1$ dan $\epsilon \ll 1$, periksa geometri $(\mathbf{E}, \mathbf{B}, \mathbf{v}_0)$, lalu pilih metode analitik/numerik yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas ion yang dipercepat $V_a$, disaring $\mathbf{E}\perp\mathbf{B}$, dan dibelokkan $180^\circ$ oleh $B_2$ terurai ke Bab 2B $\to$ Bab 7A $\to$ Bab 11B/12A. Latihan: Petakan skenario elektron CRT dan proton sabuk Van Allen ke matriks tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum model nonradiatif partikel titik uji.</p>
  <h4>Keterkaitan</h4><p>Menyatukan benang merah dari Bab 1 sampai Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan penskalaan defleksi elektrostatik ($Y \propto 1/V_a$) dengan magnetik ($Y \propto 1/\sqrt{V_a}$).</p>
  </details>

  <details>
  <summary><h3>B. Protokol Verifikasi Dimensi, Tanda Vektor, dan Batas Validitas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan daftar periksa mutu fisik setiap kali menyelesaikan soal dinamika muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta didik mampu mendeteksi kesalahan aljabar, tanda muatan, atau satuan SI sebelum menerima hasil numerik.</p>
  <h4>Poin bahasan</h4><p>Lima uji cepat: satuan SI, aturan tangan kanan & tanda $q$, konservasi energi, batas $v \ll c$, serta batas geometri alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas dimensi: $[E/B] = \mathrm{L\,T^{-1}}$, $[mv/(|q|B)] = \mathrm{L}$, $[|q|B/m] = \mathrm{T^{-1}}$, $[K/|q|] = \mathrm{V}$. Rujukan: Griffiths (2023); Zangwill (2013); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: terapkan kelima uji pada setiap jawaban akhir analitik maupun keluaran simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil $10{,}6\,\mathrm{m}$ untuk radius elektron $1\,\mathrm{keV}$ di $B = 0{,}01\,\mathrm{T}$ langsung terdeteksi keliru faktor $10^3$ (nilai benar $10{,}7\,\mathrm{mm}$). Latihan: Terapkan kelima uji pada hasil latihan Anda di Bab 12A.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis ketidakpastian statistik eksperimen penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat standar ketelitian perhitungan seluruh Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui angka kalkulator tanpa uji orde besaran dan batas fisik.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus Terpadu: Mendesain Meja Uji Spektrometer Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pemercepat, filter Wien, sektor magnetik, dan detektor dalam satu rancangan terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan spesifikasi lengkap ($V_a, E, B, L, w$) untuk memisahkan dua isotop target.</p>
  <h4>Poin bahasan</h4><p>Penentuan bertahap: tegangan pemercepat, filter Wien, magnet pembelok $B_2$, lebar celah, batas vakum, dan verifikasi numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter target: massa $m_1, m_2$, resolusi minimum $R_m$, batas dimensi $D_{\max}$. Rujukan: Griffiths (2023); Zangwill (2013); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan $D_{\max}$ dan $B_2$, (2) pilih $v_s$, (3) hitung $E = v_s B_1$, (4) hitung lebar celah $s$ dan $\Delta v/v_s$, (5) verifikasi dengan Bab 17.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Desain spektrograf meja $^{6}\mathrm{Li}^+$ dan $^{7}\mathrm{Li}^+$ ($B_1 = B_2 = 0{,}30\,\mathrm{T}$, $D_7 \le 25\,\mathrm{cm}$) menghasilkan $v_s \approx 5{,}1\times 10^5\,\mathrm{m\,s^{-1}}$, $E \approx 153\,\mathrm{kV\,m^{-1}}$ (celah $5\,\mathrm{mm}$ pada $765\,\mathrm{V}$), dan jarak pisah $3{,}57\,\mathrm{cm}$. Latihan: Evaluasi ulang medan bila tegangan pelat dibatasi $500\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4><p>Skala desain konseptual pendidikan; detail mekanik flensa vakum tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Puncak integrasi praktis Bab 2, 7, 11, 12, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih medan listrik $E$ melebihi batas tembus ruang hampa praktis.</p>
  </details>

  <details>
  <summary><h3>D. Jembatan Konseptual Menuju Buku 05, 06, 07, dan 08</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan asumsi mana di Buku 04 yang dilepas pada buku-buku lanjutan rumpun ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan fisis memperluas model partikel uji nonradiatif-nonrelativistik.</p>
  <h4>Poin bahasan</h4><p>Radiasi muatan dipercepat $\to$ <strong>Buku 05</strong> &amp; <strong>06</strong>; transformasi relativistik $\to$ <strong>Buku 07</strong>; betatron, synchrotron, dan akselerator $\to$ <strong>Buku 08</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala transisi: $\beta \gtrsim 0{,}1$ (Buku 07), daya Larmor $P_L = \frac{q^2 a^2}{6\pi\varepsilon_0 c^3}$ (Buku 05), $K \gtrsim 20\,\mathrm{MeV}$ proton (Buku 08). Rujukan: Griffiths (2023); Zangwill (2013); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: gunakan batas validitas Buku 04 sebagai pemicu eksplisit kapan beralih ke buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron $10\,\mathrm{MeV}$ memerlukan transformasi Buku 07, rugi radiasi Buku 05, dan arsitektur cincin Buku 08. Latihan: Taksir $P_L$ kasar untuk elektron pada $B = 1\,\mathrm{T}$ dan $v = 0{,}9c$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai penunjuk arah; tidak menurunkan Liénard–Wiechert atau tensor medan.</p>
  <h4>Keterkaitan</h4><p>Menjaga integrasi kurikulum seri <em>Elektrodinamika Klasik dan Relativistik</em>.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri buku tanpa memberi batasan eksplisit mengenai kegagalan model klasik pada energi tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Peta Sumber Primer, Buku Teks Acuan, dan Pembaruan Konstanta</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan bibliografis terverifikasi bagi penyusun naskah dan pembaca lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penyusun naskah mampu melacak setiap konsep, rumus, dan konstanta ke sumber otoritatifnya.</p>
  <h4>Poin bahasan</h4><p>Karya primer: Hall (1879), Thomson (1897), Lawrence &amp; Livingston (1932), Bainbridge &amp; Jordan (1936); konstanta: CODATA 2022 (NIST SP 959, Mei 2024); buku teks: Griffiths (ed. 5, 2023), Purcell &amp; Morin (ed. 3, 2013), Zangwill (2013), Jackson (ed. 3, 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Standar sitasi dan satuan SI 2019 / CODATA 2022 yang wajib konsisten selama penulisan naskah penuh. Rujukan: Griffiths (2023); Zangwill (2013); NIST SP 959 (CODATA 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: gunakan seluruh nilai massa, muatan elementer, dan permitivitas dari CODATA 2022 dan verifikasi rujukan terhadap Daftar Pustaka Utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gunakan rasio CODATA 2022 $e/m_e = 1{,}758820008\times 10^{11}\,\mathrm{C\,kg^{-1}}$ alih-alih pembulatan lama tanpa sumber. Latihan: Cocokkan urutan Bab 5 Griffiths (2023) terhadap Bab 1–6 blueprint ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan referensi fiktif atau tautan tak terverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menautkan seluruh teks Blueprint Buku 04 ke Daftar Pustaka Utama di akhir berkas.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan satuan Gaussian (cgs) edisi lama dengan persamaan SI.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Bainbridge, K. T., &amp; Jordan, E. B. (1936). Mass Spectrum Analysis 1. The Mass Spectrograph. 2. The Existence of Isobars of Adjacent Elements. <em>Physical Review</em>, 50, 282. <a href="https://link.aps.org/doi/10.1103/PhysRev.50.282">https://link.aps.org/doi/10.1103/PhysRev.50.282</a></li>
  <li>Birdsall, C. K., &amp; Langdon, A. B. (2004). <em>Plasma Physics via Computer Simulation</em>. CRC Press. <a href="https://doi.org/10.1201/9781315275048">https://doi.org/10.1201/9781315275048</a></li>
  <li>Chen, F. F. (2016). <em>Introduction to Plasma Physics and Controlled Fusion</em> (3rd ed.). Springer. ISBN 978-3-319-22308-7. <a href="https://doi.org/10.1007/978-3-319-22309-4">https://doi.org/10.1007/978-3-319-22309-4</a></li>
  <li>Griffiths, D. J. (2023). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge University Press. ISBN 978-1-009-39775-9. <a href="https://doi.org/10.1017/9781009397735">https://doi.org/10.1017/9781009397735</a></li>
  <li>Hall, E. H. (1879). On a New Action of the Magnet on Electric Currents. <em>American Journal of Mathematics</em>, 2(3), 287–292. <a href="https://doi.org/10.2307/2369245">https://doi.org/10.2307/2369245</a></li>
  <li>Lawrence, E. O., &amp; Livingston, M. S. (1932). The Production of High Speed Light Ions Without the Use of High Voltages. <em>Physical Review</em>, 40(1), 19–35. <a href="https://doi.org/10.1103/PhysRev.40.19">https://doi.org/10.1103/PhysRev.40.19</a></li>
  <li>NIST (2024). <em>2022 CODATA Recommended Values of the Fundamental Constants of Physics and Chemistry</em> (NIST SP 959, May 2024). <a href="https://physics.nist.gov/cuu/pdf/wallet_2022.pdf">https://physics.nist.gov/cuu/pdf/wallet_2022.pdf</a></li>
  <li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (3rd ed.). Cambridge University Press. ISBN 978-1-107-01402-2. <a href="https://doi.org/10.1017/CBO9781139012973">https://doi.org/10.1017/CBO9781139012973</a></li>
  <li>Thomson, J. J. (1897). Cathode Rays. <em>The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science</em>, Series 5, 44(269), 293–316. <a href="https://doi.org/10.1080/14786449708621070">https://doi.org/10.1080/14786449708621070</a></li>
  <li>Zangwill, A. (2013). <em>Modern Electrodynamics</em>. Cambridge University Press. ISBN 978-0-521-89697-9. <a href="https://doi.org/10.1017/CBO9781139034777">https://doi.org/10.1017/CBO9781139034777</a></li>
</ol>
