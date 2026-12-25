<h1>Blueprint Buku 02 — Empat Hukum Besar: Persamaan Maxwell</h1>
<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> 02. Elektromagnetisme &nbsp;|&nbsp; <strong>Rumpun:</strong> Elektrodinamika Klasik dan Relativistik</p>
<p><strong>Identitas &amp; Level:</strong> Buku pengantar-menengah elektrodinamika klasik untuk mahasiswa sarjana sains/teknik dan pembaca mandiri berlatar kalkulus multivariabel. Menggunakan satuan SI mutakhir CODATA 2022 pasca-redefinisi SI 2019.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini membahas hukum Gauss (listrik dan magnet), hukum Faraday (induksi), hukum Ampère–Maxwell, bentuk integral dan diferensialnya, makna fisis tiap hukum, medan magnet tanpa monopol beserta hipotesis Dirac, fluks listrik dan muatan terkurung, kekekalan muatan lokal, persamaan Maxwell dalam medium material ($\mathbf{D}, \mathbf{H}$), syarat batas antarmuka, prediksi gelombang elektromagnetik di vakum beserta impedansi $Z_0$, teorema Poynting, serta sintesis struktur empat hukum. <strong>TIDAK</strong> membahas elektrostatika penuh (rumpun <em>Elektrostatika</em>), induksi Faraday lanjutan/rangkaian AC (rumpun <em>Magnetostatika dan Induksi</em>), potensial skalar/vektor serta transformasi gauge penuh (<em>Buku 03</em>), maupun dinamika gaya Lorentz dan lintasan partikel bermuatan (<em>Buku 04</em>).</p>

<h2>Daftar Bab Buku 02</h2>
<ol>
  <li>Bab 1: Peta Konsep Empat Persamaan Maxwell dan Konstanta Vakum SI (5 subbab)</li>
  <li>Bab 2: Kalkulus Vektor Operasional untuk Medan Elektromagnetik (5 subbab)</li>
  <li>Bab 3: Teorema Divergensi dan Teorema Stokes sebagai Jembatan Integral–Diferensial (5 subbab)</li>
  <li>Bab 4: Hukum Gauss untuk Listrik: Fluks, Muatan Terkurung, dan Bentuk Diferensial (6 subbab)</li>
  <li>Bab 5: Aplikasi Hukum Gauss Listrik pada Geometri Simetris (5 subbab)</li>
  <li>Bab 6: Hukum Gauss untuk Magnetisme: Ketiadaan Monopol Magnetik (5 subbab)</li>
  <li>Bab 7: Kuantisasi Muatan Dirac dan Pencarian Eksperimental Monopol Magnetik (5 subbab)</li>
  <li>Bab 8: Hukum Faraday tentang Induksi: GGL, Fluks Magnetik, dan Bentuk Diferensial (5 subbab)</li>
  <li>Bab 9: Hukum Lenz, Medan Listrik Non-Konservatif, dan Konsekuensi Topologis (5 subbab)</li>
  <li>Bab 10: Hukum Ampère Klasik dan Kontradiksi dengan Kekekalan Muatan (5 subbab)</li>
  <li>Bab 11: Arus Perpindahan Maxwell dan Hukum Ampère–Maxwell (6 subbab)</li>
  <li>Bab 12: Aplikasi Hukum Ampère–Maxwell pada Geometri Simetris (5 subbab)</li>
  <li>Bab 13: Kekekalan Muatan Lokal dan Persamaan Kontinuitas (5 subbab)</li>
  <li>Bab 14: Persamaan Maxwell dalam Medium Material (5 subbab)</li>
  <li>Bab 15: Syarat Batas Medan Elektromagnetik pada Antarmuka Dua Medium (5 subbab)</li>
  <li>Bab 16: Dari Persamaan Maxwell ke Persamaan Gelombang di Vakum (5 subbab)</li>
  <li>Bab 17: Energi, Momentum, dan Vektor Poynting sebagai Konsekuensi Empat Hukum (5 subbab)</li>
  <li>Bab 18: Sintesis Struktur Empat Hukum, Simetri Dualitas, dan Jembatan ke Buku 03–04 (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Konsep Empat Persamaan Maxwell dan Konstanta Vakum SI</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi buku dalam rumpun Elektrodinamika Klasik dan Relativistik, menghubungkan warisan eksperimental pra-Maxwell dari Buku 01 menuju sintesis empat persamaan medan serta menetapkan konstanta vakum SI CODATA 2022.</p>
<p><strong>Rujukan bab:</strong> Maxwell 1865; Griffiths 2023; Jackson 1999; CODATA 2022.</p>
  <details>
  <summary><h3>A. Dari Dua Puluh Persamaan Maxwell (1865) ke Empat Persamaan Vektor</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyederhanaan notasi dari risalah Maxwell (1865) menuju bentuk vektor Heaviside.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan perbedaan antara sistem 20 persamaan skalar Maxwell (1865) dan empat persamaan vektor modern dalam notasi Heaviside–Gibbs.</p>
  <h4>Poin bahasan</h4><p>Maxwell (1865) merumuskan dinamika medan elektromagnetik melalui 20 persamaan komponen skalar yang melibatkan potensial dan medan. Oliver Heaviside dan Josiah Willard Gibbs kemudian memadatkannya menjadi empat persamaan vektor dalam medan $\mathbf{E}$ dan $\mathbf{B}$ yang menjadi standar buku teks modern. (Rujukan: Maxwell 1865; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik $\mathbf{E}$ ($\text{V m}^{-1}$); medan magnet $\mathbf{B}$ ($\text{T}$); operator nabla $\nabla$ ($\text{m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan keempat persamaan berdasarkan sumber (muatan $\rho$ dan arus $\mathbf{J}$) serta suku induksi perubahan waktu ($\partial\mathbf{B}/\partial t$ dan $\partial\mathbf{E}/\partial t$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam tiga dimensi kartesius, dua persamaan divergensi bernilai skalar ($1+1=2$ persamaan) dan dua persamaan curl bernilai vektor ($3+3=6$ persamaan), sehingga total terdapat $8$ persamaan skalar orde pertama yang terkopel. Latihan: Mengapa notasi vektor tidak mengubah isi fisis teori Maxwell? (jawaban: karena notasi vektor hanya memadatkan komponen $x,y,z$ tanpa menambah atau menghilangkan hubungan antar-medan).</p>
  <h4>Batas Cakupan</h4><p>Tidak meninjau penurunan sejarah mekanisme pusaran eter Maxwell secara rinci (milik sejarah fisika dan Buku 01).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta historis Buku 01 (<em>Dari Oersted ke Maxwell</em>) menuju kalkulus vektor Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Maxwell sendiri langsung menulis keempat persamaan dalam bentuk simbol $\nabla\cdot$ dan $\nabla\times$ seperti di buku teks modern.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta Vakum SI CODATA 2022 dan Redefinisi SI 2019</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai presisi $\varepsilon_0$, $\mu_0$, $c$, dan $Z_0$ pasca-redefinisi SI 2019.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menggunakan nilai konstanta vakum SI CODATA 2022 dan memeriksa konsistensi relasi $c = 1/\sqrt{\mu_0\varepsilon_0}$ serta $Z_0 = \mu_0 c$.</p>
  <h4>Poin bahasan</h4><p>Sejak redefinisi SI 2019, kelajuan cahaya di vakum $c = 299.792.458\text{ m s}^{-1}$ dan muatan elementer $e$ bersifat eksak, sedangkan permitivitas vakum $\varepsilon_0 = 8{,}8541878188(14)\times 10^{-12}\text{ F m}^{-1}$ dan permeabilitas vakum $\mu_0 = 1{,}25663706127(20)\times 10^{-6}\text{ N A}^{-2}$ ditentukan eksperimental (CODATA 2022). (Rujukan: CODATA 2022; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Permitivitas vakum $\varepsilon_0$ ($\text{F m}^{-1}$); permeabilitas vakum $\mu_0$ ($\text{N A}^{-2}$ atau $\text{H m}^{-1}$); impedansi karakteristik vakum $Z_0 = \sqrt{\mu_0/\varepsilon_0}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi konsistensi dimensi dan numerik melalui $c = (\mu_0\varepsilon_0)^{-1/2}$ dan $Z_0 = \mu_0 c$ dengan memantau ketidakpastian relatif $\sim 1{,}6\times 10^{-10}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menghitung $\mu_0 c = (1{,}25663706127\times 10^{-6})\times 299.792.458 = 376{,}7303134\text{ }\Omega$, cocok dengan nilai resmi CODATA 2022 ($376{,}730313412\text{ }\Omega$). Latihan: Hitung hasil kali $\mu_0\varepsilon_0 c^2$ secara numerik (jawaban: tepat $1{,}000000000$ dalam batas ketidakpastian relatif $\sim 10^{-10}$).</p>
  <h4>Batas Cakupan</h4><p>Sistem satuan Gaussian/CGS dibahas hanya sebagai catatan perbandingan singkat agar tidak mengganggu konsistensi SI.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka konstan di seluruh bab perhitungan Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mu_0 = 4\pi\times 10^{-7}\text{ N A}^{-2}$ sebagai nilai eksak mutlak pasca-2019; kini hanya merupakan hampiran sangat baik hingga ketelitian $\sim 1{,}6\times 10^{-10}$.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Sumber: Kerapatan Muatan dan Kerapatan Arus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sumber skalar $\rho$ dan sumber vektor $\mathbf{J}$ serta skalanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyatakan kerapatan muatan garis/permukaan/volume dan kerapatan arus dalam satuan SI beserta hubungan dimensi antar-besaran.</p>
  <h4>Poin bahasan</h4><p>Di dalam persamaan Maxwell makroskopik maupun mikroskopik, medan dibangkitkan oleh kerapatan muatan listrik $\rho(\mathbf{r}, t)$ dan kerapatan arus $\mathbf{J}(\mathbf{r}, t)$. Untuk aliran muatan dengan kecepatan hanyut $\mathbf{v}$, berlaku $\mathbf{J} = \rho\mathbf{v}$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan volume $\rho$ ($\text{C m}^{-3}$), permukaan $\sigma$ ($\text{C m}^{-2}$), garis $\lambda$ ($\text{C m}^{-1}$); kerapatan arus $\mathbf{J}$ ($\text{A m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa homogenitas dimensi setiap suku dalam persamaan Maxwell: $[\nabla\cdot\mathbf{E}] = \text{V m}^{-2} = [\rho/\varepsilon_0]$ dan $[\nabla\times\mathbf{B}] = \text{T m}^{-1} = [\mu_0\mathbf{J}]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat tembaga berjari-jari $1{,}0\text{ mm}$ ($A = \pi\times 10^{-6}\text{ m}^2$) dialiri arus $I = 3{,}14\text{ A}$ memiliki kerapatan arus seragam $J = I/A = 1{,}00\times 10^6\text{ A m}^{-2}$. Latihan: Tentukan kerapatan muatan volume bola isolator berjari-jari $0{,}10\text{ m}$ bermuatan total $Q = 4{,}19\times 10^{-9}\text{ C}$ (jawaban: $\rho = Q/(\tfrac{4}{3}\pi R^3) \approx 1{,}00\times 10^{-6}\text{ C m}^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Model mikroskopik transportasi elektron Drude dan konduktivitas kuantum di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi input sumber bagi Hukum Gauss (Bab 4) dan Hukum Ampère–Maxwell (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kerapatan arus permukaan $\mathbf{K}$ ($\text{A m}^{-1}$) dengan kerapatan arus volume $\mathbf{J}$ ($\text{A m}^{-2}$).</p>
  </details>
  <details>
  <summary><h3>D. Dualisme Perspektif: Bentuk Integral versus Bentuk Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan fungsi fisik hukum global (integral) dan hukum lokal (diferensial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan kapan bentuk integral lebih efektif daripada bentuk diferensial dalam pemodelan dan pemecahan masalah.</p>
  <h4>Poin bahasan</h4><p>Bentuk integral menghubungkan nilai medan di sepanjang batas geometri (permukaan tertutup $S$ atau simpal tertutup $C$) dengan sumber di dalamnya, sehingga unggul untuk simetri tinggi. Bentuk diferensial menyatakan hukum lokal titik demi titik yang wajib untuk menurunkan persamaan gelombang dan syarat batas. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan tertutup $\partial V$ dan elemen luas berarah $d\mathbf{A}$; simpal tertutup $C = \partial S$ dan elemen panjang $d\boldsymbol{\ell}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks keputusan: pilih bentuk integral jika medan dapat difaktorkan keluar dari integral berdasarkan simetri; pilih bentuk diferensial jika menganalisis titik lokal, gelombang, atau simulasi numerik FDTD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada silinder panjang berjari-jari $r$, simetri aksial memungkinkan $\oint \mathbf{E}\cdot d\mathbf{A} = E(r)(2\pi r L)$ tanpa menyelesaikan persamaan diferensial parsial. Latihan: Mengapa bentuk diferensial wajib digunakan ketika membuktikan $c = 1/\sqrt{\mu_0\varepsilon_0}$ di ruang hampa? (jawaban: karena manipulasi operasi curl pada curl memerlukan hubungan turunan ruang-waktu lokal).</p>
  <h4>Batas Cakupan</h4><p>Implementasi numerik FDTD dan metode elemen hingga berada di luar cakupan buku dasar persamaan Maxwell ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju Teorema Divergensi dan Stokes di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk integral dan bentuk diferensial merupakan dua hukum fisika yang berbeda, padahal keduanya setara untuk medan yang cukup mulus.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Buku 02 terhadap Buku 01, 03, dan 04</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas disiplin dan kesinambungan materi dalam rumpun Elektrodinamika Klasik dan Relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memetakan topik mana yang menjadi inti Buku 02 dan mana yang diserahkan ke rumpun atau buku tetangga.</p>
  <h4>Poin bahasan</h4><p>Buku 02 berfokus pada struktur, arti fisik, kesetaraan integral–diferensial, aplikasi simetris, medium, dan prediksi gelombang dari empat persamaan Maxwell. Elektrostatika lanjut diserahkan ke rumpun Elektrostatika; induksi rangkaian teknis ke rumpun Magnetostatika dan Induksi; potensial $(\phi, \mathbf{A})$ dan transformasi gauge ke Buku 03; serta gaya Lorentz dan lintasan partikel ke Buku 04. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Skema pembagian seri Buku 01–04 dalam rumpun Elektrodinamika Klasik dan Relativistik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap konsep yang bersinggungan dengan buku tetangga menggunakan rujukan silang satu kalimat tanpa mengulang derivasi penuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Persamaan gerak muatan $m\mathbf{a} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ disinggung sebagai definisi operasional medan $\mathbf{E}$ dan $\mathbf{B}$, sementara solusi lintasan siklotron maupun hanyutan $\mathbf{E}\times\mathbf{B}$ diserahkan penuh ke Buku 04. Latihan: Di buku mana transformasi gauge Coulomb dan Lorenz dibahas secara tuntas? (jawaban: Buku 03, <em>Potensial Skalar dan Vektor: Senjata Tersembunyi</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup elektrodinamika kuantum (QED) maupun formulasi tensor kovarian 4-dimensi penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontrak cakupan dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan panjang potensial skalar–vektor atau analisis rangkaian RLC yang seharusnya menjadi domain buku/rumpun lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kalkulus Vektor Operasional untuk Medan Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan pemahaman geometris dan prosedur hitung untuk fluks permukaan, sirkulasi lintasan, operator diferensial nabla, divergensi, dan curl dalam koordinat kartesius serta silinder/bola.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Zangwill 2013; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Medan Skalar, Medan Vektor, dan Representasi Garis Medan</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi geometris atas besaran medan yang bergantung pada ruang dan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan medan skalar $\rho(\mathbf{r},t)$ dari medan vektor $\mathbf{E}(\mathbf{r},t)$ dan menafsirkan kerapatan garis medan.</p>
  <h4>Poin bahasan</h4><p>Dalam elektrodinamika, medan merupakan fungsi kontinu di setiap titik ruang-waktu. Medan vektor direpresentasikan melalui arah panah dan kerapatan garis medan per satuan luas tegak lurus yang sebanding dengan besar medan $|\mathbf{E}|$ atau $|\mathbf{B}|$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor posisi $\mathbf{r} = x\hat{\mathbf{x}} + y\hat{\mathbf{y}} + z\hat{\mathbf{z}}$ (m); medan vektor $\mathbf{F}(\mathbf{r}, t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi besar medan $|\mathbf{F}| = \sqrt{F_x^2 + F_y^2 + F_z^2}$ dan vektor satuan arah $\hat{\mathbf{F}} = \mathbf{F}/|\mathbf{F}|$ pada titik yang ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk medan $\mathbf{E} = 30\hat{\mathbf{x}} + 40\hat{\mathbf{y}}\text{ V m}^{-1}$, besar medannya adalah $|\mathbf{E}| = \sqrt{30^2 + 40^2} = 50\text{ V m}^{-1}$ dengan arah $\hat{\mathbf{E}} = 0{,}6\hat{\mathbf{x}} + 0{,}8\hat{\mathbf{y}}$. Latihan: Jika besar medan titik $1/r^2$ turun menjadi $1/9$ nilai semula, berapa kali lipat jaraknya? (jawaban: $3$ kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Visualisasi komputer medan 3D tingkat lanjut tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi geometris sebelum mendefinisikan fluks (2B) dan sirkulasi (2C).</p>
  <h4>Kesalahan umum</h4><p>Mengira garis medan listrik atau magnet merupakan tali fisik yang saling mendorong, padahal keduanya adalah alat bantu geometris pemetaan vektor.</p>
  </details>
  <details>
  <summary><h3>B. Fluks Permukaan Terbuka dan Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fluks medan vektor sebagai ukuran banyaknya garis medan yang menembus suatu permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung fluks $\Phi = \int_S \mathbf{F}\cdot d\mathbf{A}$ untuk medan seragam maupun medan bergantung posisi.</p>
  <h4>Poin bahasan</h4><p>Fluks medan vektor $\mathbf{F}$ melalui permukaan berarah $S$ didefinisikan sebagai integral permukaan $\Phi_F = \int_S \mathbf{F}\cdot\hat{\mathbf{n}}\,dA$. Untuk permukaan tertutup, konvensi baku menetapkan vektor normal satuan $\hat{\mathbf{n}}$ mengarah keluar dari volume terkurung. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen luas berarah $d\mathbf{A} = \hat{\mathbf{n}}\,dA$ ($\text{m}^2$); fluks listrik $\Phi_E$ ($\text{V m}$ atau $\text{N m}^2\text{ C}^{-1}$); fluks magnetik $\Phi_B$ ($\text{Wb}$ atau $\text{T m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameterisasi permukaan, tentukan normal keluar $\hat{\mathbf{n}}$, hitung produk titik $\mathbf{F}\cdot\hat{\mathbf{n}}$, lalu integrasikan terhadap elemen luas $dA$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Medan listrik seragam $\mathbf{E} = 200\hat{\mathbf{z}}\text{ V m}^{-1}$ menembus bidang persegi $0{,}5\text{ m}\times 0{,}4\text{ m}$ dengan normal membentuk sudut $60^\circ$ terhadap sumbu $z$. Fluksnya adalah $\Phi_E = 200\times 0{,}20\times \cos 60^\circ = 20\text{ V m}$. Latihan: Berapa fluks listrik total menembus permukaan kubus tertutup bila berada di dalam medan listrik seragam $\mathbf{E} = E_0\hat{\mathbf{x}}$? (jawaban: tepat $0\text{ V m}$ karena fluks masuk dan keluar saling meniadakan).</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani permukaan berarah (<em>orientable</em>); tidak membahas permukaan Möbius non-orientable.</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran utama pada Hukum Gauss (Bab 4 & 6) serta Hukum Faraday (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sudut antara vektor medan dan bidang datar, bukan sudut antara vektor medan dan garis normal permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Integral Garis dan Sirkulasi pada Simpal Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kerja/tegangan lintasan dan sirkulasi medan sepanjang kurva tertutup $C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung integral garis $\oint_C \mathbf{F}\cdot d\boldsymbol{\ell}$ dengan aturan tangan kanan penentu orientasi.</p>
  <h4>Poin bahasan</h4><p>Sirkulasi medan vektor sepanjang lintasan tertutup $C$ menyatakan ukuran kecenderungan medan berputar searah lintasan tersebut. Dalam elektrodinamika, $\oint \mathbf{E}\cdot d\boldsymbol{\ell}$ menyatakan gaya gerak listrik (GGL) induksi dan $\oint \mathbf{B}\cdot d\boldsymbol{\ell}$ terkait dengan arus terkurung dan arus perpindahan. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen perpindahan lintasan $d\boldsymbol{\ell}$ (m); sirkulasi listrik $\mathcal{E}$ (V); sirkulasi magnetik ($\text{T m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan arah tempuh $C$ sesuai aturan tangan kanan terhadap vektor normal $\hat{\mathbf{n}}$ permukaan yang dibatasinya, parameterisasi kurva, lalu integrasikan $\mathbf{F}\cdot d\boldsymbol{\ell}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Medan $\mathbf{B} = (\mu_0 I / 2\pi r)\hat{\boldsymbol{\phi}}$ diintegrasikan sepanjang lingkaran berjari-jari $r$ berlawanan jarum jam menghasilkan $\oint \mathbf{B}\cdot d\boldsymbol{\ell} = (\mu_0 I / 2\pi r)(2\pi r) = \mu_0 I$. Latihan: Jika lintasan lingkaran dibalik searah jarum jam sementara arus tetap ke $+\hat{\mathbf{z}}$, berapa nilai sirkulasinya? (jawaban: $-\mu_0 I$).</p>
  <h4>Batas Cakupan</h4><p>Kurva diasumsikan halus sepotong-potong (<em>piecewise smooth</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti bentuk integral Hukum Faraday (Bab 8) dan Hukum Ampère–Maxwell (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif dari orientasi lintasan $C$ terhadap normal permukaan $S$.</p>
  </details>
  <details>
  <summary><h3>D. Operator Nabla dan Divergensi dalam Tiga Sistem Koordinat</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti fisis divergensi sebagai kerapatan sumber/muara fluks per satuan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung divergensi $\nabla\cdot\mathbf{F}$ dalam koordinat kartesius, silinder, dan bola.</p>
  <h4>Poin bahasan</h4><p>Divergensi pada suatu titik didefinisikan secara bebas koordinat sebagai batas fluks keluar per satuan volume saat volume menyusut ke nol: $\nabla\cdot\mathbf{F} = \lim_{\Delta V\to 0} \frac{1}{\Delta V}\oint_{\partial\Delta V} \mathbf{F}\cdot d\mathbf{A}$. Dalam koordinat bola murni radial, $\nabla\cdot(F_r\hat{\mathbf{r}}) = \frac{1}{r^2}\frac{\partial(r^2 F_r)}{\partial r}$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Divergensi kartesius $\frac{\partial F_x}{\partial x} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z}$; faktor skala koordinat lengkung $(r, \phi, z)$ dan $(r, \theta, \phi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi simetri medan terlebih dahulu, pilih sistem koordinat paling ringkas, lalu terapkan rumus divergensi dengan hati-hati pada faktor $r$ dan $r^2\sin\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk medan $\mathbf{F} = r^2\hat{\mathbf{r}}$ dalam koordinat bola, $\nabla\cdot\mathbf{F} = \frac{1}{r^2}\frac{d}{dr}(r^4) = 4r$. Latihan: Hitung divergensi medan $\mathbf{F} = c\hat{\mathbf{r}}/r^2$ untuk $r \gt 0$ (jawaban: $\frac{1}{r^2}\frac{d}{dr}(c) = 0$; seluruh sumber terkonsentrasi di titik asal $r=0$).</p>
  <h4>Batas Cakupan</h4><p>Distribusi delta Dirac $\delta^3(\mathbf{r})$ ditinjau lebih khusus pada Subbab 4D.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam bentuk diferensial Hukum Gauss listrik dan magnet.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan langsung komponen $F_r$ tanpa menyertakan faktor $r^2$ di dalam turunan koordinat bola.</p>
  </details>
  <details>
  <summary><h3>E. Curl (Rotasi) dan Identitas Vektor Utama untuk Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti fisis curl sebagai kerapatan sirkulasi per satuan luas serta dua identitas nol wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung $\nabla\times\mathbf{F}$ dan menerapkan identitas $\nabla\cdot(\nabla\times\mathbf{F}) = 0$ serta $\nabla\times(\nabla\times\mathbf{F}) = \nabla(\nabla\cdot\mathbf{F}) - \nabla^2\mathbf{F}$.</p>
  <h4>Poin bahasan</h4><p>Curl mengukur seberapa kuat sebuah medan vektor berputar di sekitar titik tertentu. Dua identitas vektor memegang peranan struktural pada Maxwell: divergensi dari curl selalu nol (penting untuk kekekalan muatan), dan identitas curl dari curl melahirkan persamaan gelombang. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan formal curl kartesius; Laplacian vektor $\nabla^2\mathbf{F} = \nabla(\nabla\cdot\mathbf{F}) - \nabla\times(\nabla\times\mathbf{F})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan determinan $3\times 3$ untuk curl kartesius dan verifikasi hasil menggunakan identitas $\nabla\cdot(\nabla\times\mathbf{F}) = 0$ sebagai uji cepat kesalahan aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $\mathbf{E} = E_0\sin(kz - \omega t)\hat{\mathbf{x}}$, curl-nya adalah $\nabla\times\mathbf{E} = \frac{\partial E_x}{\partial z}\hat{\mathbf{y}} = kE_0\cos(kz - \omega t)\hat{\mathbf{y}}$. Latihan: Cek apakah $\nabla\cdot(\nabla\times\mathbf{E}) = 0$ untuk medan tersebut (jawaban: ya, karena komponen $y$ tidak bergantung pada koordinat $y$ sehingga $\partial/\partial y = 0$).</p>
  <h4>Batas Cakupan</h4><p>Bentuk Laplacian vektor di koordinat lengkung memerlukan kehati-hatian khusus pada vektor satuan yang berubah arah dan tidak dibahas panjang di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi perangkat hitung bagi Bab 8, 10, 11, dan penurunan gelombang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\nabla^2\mathbf{F} = (\nabla^2 F_r)\hat{\mathbf{r}} + \dots$ secara langsung pada koordinat bola/silinder; rumus komponen itu hanya berlaku untuk vektor satuan kartesius.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teorema Divergensi dan Teorema Stokes sebagai Jembatan Integral–Diferensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara intuitif dan operasional Teorema Divergensi (Gauss) serta Teorema Stokes sebagai alat penerjemah timbal balik antara bentuk integral dan bentuk diferensial persamaan Maxwell.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Intuisi Kubus Kecil dan Pembuktian Sketsa Teorema Divergensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara fluks total permukaan luar dengan jumlah divergensi volume kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyatakan Teorema Divergensi $\int_V (\nabla\cdot\mathbf{F})\,dV = \oint_{\partial V} \mathbf{F}\cdot d\mathbf{A}$ dan menjelaskan saling hapusnya fluks sisi dalam.</p>
  <h4>Poin bahasan</h4><p>Dengan membagi volume $V$ menjadi ribuan sel kubus kecil, fluks keluar melalui dinding bersama antara dua sel bertetangga selalu sama besar tetapi berlawanan arah sehingga saling meniadakan. Yang tersisa hanyalah fluks pada kulit luar $\partial V$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Volume tertutup $V$; batas permukaan tertutup $\partial V$; elemen volume $dV$ ($\text{m}^3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk medan yang terdiferensialkan kontinu pada $V$, ganti integral permukaan tertutup dengan integral volume dari divergensinya (atau sebaliknya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $\mathbf{F} = x\hat{\mathbf{x}} + y\hat{\mathbf{y}} + z\hat{\mathbf{z}}$ di dalam bola berjari-jari $R$, $\nabla\cdot\mathbf{F} = 3$, sehingga $\int_V 3\,dV = 3(\tfrac{4}{3}\pi R^3) = 4\pi R^3$. Fluks langsung di permukaan bola: $R(4\pi R^2) = 4\pi R^3$. Latihan: Apa syarat keteraturan minimum pada $\mathbf{F}$ agar teorema berlaku? (jawaban: terdiferensialkan kontinu di seluruh interior $V$ tanpa singularitas titik yang belum ditangani).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian analisis riil $\varepsilon$-$\delta$ formal berada di luar cakupan buku fisika ini.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan untuk menerjemahkan Hukum Gauss listrik (Bab 4) dan magnet (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Teorema Divergensi pada permukaan terbuka yang tidak mengurung volume tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Intuisi Kisi Kecil dan Pembuktian Sketsa Teorema Stokes</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara sirkulasi keliling luar dengan fluks curl menembus permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyatakan Teorema Stokes $\int_S (\nabla\times\mathbf{F})\cdot d\mathbf{A} = \oint_{\partial S} \mathbf{F}\cdot d\boldsymbol{\ell}$ dan menjelaskan kebebasan memilih permukaan $S$ dengan batas sama.</p>
  <h4>Poin bahasan</h4><p>Bila sebuah permukaan $S$ dibagi menjadi petak-petak persegi kecil berorientasi sama, arus tepi pada setiap rusuk dalam dilalui dua kali dalam arah berlawanan sehingga saling menghapus. Hanya sirkulasi di batas terluar $\partial S$ yang tersisa. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan terbuka berarah $S$; kurva batas tertutup $C = \partial S$ dengan orientasi aturan tangan kanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $\partial S = C$, pastikan tidak ada singularitas pada $S$, lalu konversi sirkulasi garis ke fluks permukaan curl atau sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $\mathbf{F} = -y\hat{\mathbf{x}} + x\hat{\mathbf{y}}$, $\nabla\times\mathbf{F} = 2\hat{\mathbf{z}}$. Fluks menembus cakram berjari-jari $R$ di bidang $xy$ adalah $2\pi R^2$. Sirkulasi langsung sepanjang keliling lingkaran: $\int_0^{2\pi} R\,d\phi\cdot R = 2\pi R^2$. Latihan: Jika cakram diganti kubah setengah bola berbatas lingkaran yang sama, apakah fluks curl berubah? (jawaban: tidak, tetap $2\pi R^2$ selama $\mathbf{F}$ mulus di seluruh kubah).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus permukaan non-orientable.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada Hukum Faraday (Bab 8) dan Hukum Ampère–Maxwell (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah tempuh kurva $C$ yang berlawanan dengan aturan tangan kanan dari normal permukaan $S$.</p>
  </details>
  <details>
  <summary><h3>C. Konsekuensi Kebebasan Permukaan pada Permukaan Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa fluks curl menembus permukaan tertutup selalu bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan $\oint_S (\nabla\times\mathbf{F})\cdot d\mathbf{A} = 0$ menggunakan Teorema Stokes maupun Teorema Divergensi.</p>
  <h4>Poin bahasan</h4><p>Permukaan tertutup dapat dibelah menjadi dua permukaan terbuka $S_1$ dan $S_2$ yang berbagi batas kurva $C$ yang sama tetapi orientasi berlawanan. Karena sirkulasi pada $C$ saling meniadakan, jumlah fluks curl selalu nol. (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi permukaan tertutup $S = S_1 \cup S_2$; batas bersama $C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bukti ganda: (1) Stokes $\oint_C - \oint_C = 0$ dan (2) Divergensi $\int_V \nabla\cdot(\nabla\times\mathbf{F})\,dV = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $\mathbf{B} = \nabla\times\mathbf{A}$, maka fluks magnetik menembus bola tertutup di sekitar sumber mana pun wajib bernilai $\oint \mathbf{B}\cdot d\mathbf{A} = 0$. Latihan: Apa konsekuensi topologisnya bagi garis medan $\nabla\times\mathbf{F}$? (jawaban: garis medan tidak memiliki ujung pangkal di ruang reguler sehingga membentuk simpal tertutup atau meluas ke tak hingga).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan potensial vektor $\mathbf{A}$ lebih mendalam diserahkan ke Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung ke ketiadaan monopol magnetik di Bab 6 dan arus perpindahan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebebasan memilih permukaan berlaku pula bagi integral $\int_S \mathbf{J}\cdot d\mathbf{A}$ saat ada arus non-tunak (yang menjadi paradoks kapasitor di Bab 11).</p>
  </details>
  <details>
  <summary><h3>D. Menghadapi Singularitas dan Teorema Helmholtz (Tinjauan Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa divergensi dan curl secara bersama-sama menentukan medan vektor secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu merumuskan teorema keunikan Helmholtz: medan yang meluruh cukup cepat di tak hingga ditentukan oleh $\nabla\cdot\mathbf{F}$ dan $\nabla\times\mathbf{F}$.</p>
  <h4>Poin bahasan</h4><p>Empat persamaan Maxwell terdiri tepat dari dua persamaan divergensi ($\nabla\cdot\mathbf{E}, \nabla\cdot\mathbf{B}$) dan dua persamaan curl ($\nabla\times\mathbf{E}, \nabla\times\mathbf{B}$). Teorema Helmholtz menjamin bahwa paket informasi tersebut cukup untuk menentukan medan elektromagnetik secara unik dengan syarat batas peluruhan di tak hingga. (Rujukan: Zangwill 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi medan $\mathbf{F} = -\nabla\Phi + \nabla\times\mathbf{A}$ (suku irrotasional dan solenoidal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sebuah set persamaan menentukan baik divergensi maupun curl suatu medan; jika salah satu hilang, medan masih memiliki ambiguitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ruang hampa tak terbatas tanpa sumber ($\rho = 0, \mathbf{J} = 0$) dan medan statis ($∂/\partial t = 0$), $\nabla\cdot\mathbf{E} = 0$ dan $\nabla\times\mathbf{E} = 0$ memaksa $\mathbf{E} = \mathbf{0}$ di mana-mana jika $\mathbf{E} \to \mathbf{0}$ di tak hingga. Latihan: Mengapa solusi gelombang bidang tidak melanggar teorema Helmholtz? (jawaban: karena gelombang bidang tidak meluruh menjadi nol di tak hingga dan bersifat bergantung waktu).</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap fungsi Green untuk teorema Helmholtz berada di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Memberikan legitimasi matematis mengapa empat persamaan Maxwell sudah lengkap (tanpa persamaan kelima).</p>
  <h4>Kesalahan umum</h4><p>Mengira keempat persamaan Maxwell bersifat berlebih (<em>redundant</em>) karena ada dua divergensi dan dua curl.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Konversi Cepat Integral–Diferensial untuk Empat Hukum</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel kerja operasional perubahan antar-bentuk untuk keempat persamaan Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerjemahkan masing-masing dari empat hukum Maxwell dari bentuk integral ke bentuk diferensial dalam satu baris alur logis.</p>
  <h4>Poin bahasan</h4><p>Dengan Teorema Divergensi dan Stokes, dua hukum fluks ($\Phi_E, \Phi_B$) berubah menjadi persamaan divergensi dan dua hukum sirkulasi ($\oint \mathbf{E}\cdot d\boldsymbol{\ell}, \oint \mathbf{B}\cdot d\boldsymbol{\ell}$) berubah menjadi persamaan curl. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat pasangan hukum: Gauss listrik, Gauss magnet, Faraday, dan Ampère–Maxwell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan argumen volume/permukaan sembarang: jika $\int_V X\,dV = \int_V Y\,dV$ berlaku untuk setiap volume $V$, maka $X = Y$ secara titik demi titik (bila kontinu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dari $\oint \mathbf{E}\cdot d\mathbf{A} = \frac{1}{\varepsilon_0}\int_V \rho\,dV$, Teorema Divergensi memberi $\int_V (\nabla\cdot\mathbf{E} - \rho/\varepsilon_0)\,dV = 0$ untuk sembarang $V$, sehingga $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. Latihan: Tunjukkan bahwa langkah serupa pada $\oint \mathbf{B}\cdot d\mathbf{A} = 0$ menghasilkan $\nabla\cdot\mathbf{B} = 0$ (jawaban: $\int_V (\nabla\cdot\mathbf{B})\,dV = 0$ untuk sembarang $V$ sehingga $\nabla\cdot\mathbf{B} = 0$).</p>
  <h4>Batas Cakupan</h4><p>Kasus diskontinuitas pada antarmuka bermuatan permukaan ditangani khusus dengan syarat batas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi cetak biru transisi langsung menuju Bab 4 (Hukum Gauss Listrik).</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda integral tanpa menyatakan syarat bahwa persamaan berlaku untuk <em>sembarang</em> volume atau permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hukum Gauss untuk Listrik: Fluks, Muatan Terkurung, dan Bentuk Diferensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hukum pertama Maxwell—Hukum Gauss untuk listrik—dari interpretasi sudut ruang, makna muatan terkurung versus muatan luar, bentuk diferensial titik, hingga fungsi delta Dirac bagi muatan titik.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Purcell & Morin 2013; Jackson 1999; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Fluks Listrik dan Konsep Sudut Ruang (Solid Angle)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fluks muatan titik menembus permukaan tertutup sembarang menggunakan sudut ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan bahwa fluks listrik muatan titik $q$ menembus setiap permukaan tertutup yang melingkupinya tepat bernilai $q/\varepsilon_0$.</p>
  <h4>Poin bahasan</h4><p>Karena medan listrik muatan titik meluruh sebagai $1/r^2$ sementara elemen luas bola tumbuh sebagai $r^2$, faktor jarak saling menghapus. Setiap elemen permukaan $d\mathbf{A}$ menyubtensi sudut ruang $d\Omega = (\hat{\mathbf{r}}\cdot d\mathbf{A})/r^2$, sehingga total sudut ruang tertutup selalu $4\pi\text{ sr}$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut ruang $d\Omega$ (steradian, sr); muatan titik $q$ (C); fluks listrik $\Phi_E$ ($\text{V m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $d\Phi_E = \frac{q}{4\pi\varepsilon_0} d\Omega$ atas seluruh permukaan tertutup: diperoleh $q/\varepsilon_0$ jika $q$ di dalam, dan $0$ jika $q$ di luar (karena proyeksi masuk dan keluar saling hapus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Muatan titik $q = 8{,}854\times 10^{-12}\text{ C}$ diletakkan di pusat sebuah wadah berbentuk tak teratur. Fluks listrik totalnya adalah $q/\varepsilon_0 = 1{,}00\text{ V m}$. Latihan: Jika sebuah muatan $q$ berada tepat di pusat kubus, berapa fluks listrik yang menembus satu sisi kubus? (jawaban: $q/(6\varepsilon_0)$ karena simetri enam sisi yang identik).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan seluruh teori elektrostatika dan hukum Coulomb (milik rumpun Elektrostatika).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi fluks (Subbab 2B) ke prinsip superposisi multi-muatan (Subbab 4B).</p>
  <h4>Kesalahan umum</h4><p>Mengira fluks listrik total menembus bola akan naik bila jari-jari bola diperbesar.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Superposisi: Muatan Terkurung versus Muatan Luar</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi sumber di dalam dan di luar permukaan Gauss terhadap fluks dan medan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan pernyataan bahwa fluks total hanya bergantung pada $Q_{\text{in}}$ dengan fakta bahwa medan $\mathbf{E}$ di permukaan tetap dipengaruhi muatan luar.</p>
  <h4>Poin bahasan</h4><p>Berdasarkan prinsip superposisi, fluks total $\oint \mathbf{E}\cdot d\mathbf{A} = \sum_i \Phi_i = Q_{\text{in}}/\varepsilon_0$. Muatan di luar permukaan memberikan fluks bersih nol karena setiap garis medannya masuk dan keluar kembali, namun tetap mengubah distribusi nilai lokal $\mathbf{E}$ di setiap titik permukaan. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan total terkurung $Q_{\text{in}} = \int_V \rho\,dV$ (C); muatan eksternal $Q_{\text{out}}$ (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa kebenaran penerapan Hukum Gauss, pisahkan dua pertanyaan: (1) berapa $\Phi_E$ bersih? (jawab hanya pakai $Q_{\text{in}}$); (2) berapa $\mathbf{E}$ di titik tertentu? (pakai seluruh muatan atau simetri penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua muatan $+5\text{ nC}$ di dalam bola dan $-10\text{ nC}$ di luar bola menghasilkan fluks bersih $\Phi_E = +5\times 10^{-9}/(8{,}854\times 10^{-12}) \approx +564{,}7\text{ V m}$. Latihan: Jika muatan $-10\text{ nC}$ digeser mendekati bola, apakah fluks total berubah? (jawaban: tidak berubah, tetap $+564{,}7\text{ V m}$, tetapi besar $\mathbf{E}$ lokal di sisi dekat muatan luar berubah).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan multipol listrik lanjut berada pada rumpun Elektrostatika.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas sah penggunaan simetri di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa $\mathbf{E} = \mathbf{0}$ di seluruh permukaan Gauss apabila $Q_{\text{in}} = 0$; yang nol hanyalah fluks bersihnya, bukan medan di tiap titik.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Integral dan Bentuk Diferensial Hukum Gauss Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan Hukum Gauss global menjadi hukum sumber lokal $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ dari bentuk integral menggunakan Teorema Divergensi dan memeriksa keabsahannya untuk medan bergantung waktu.</p>
  <h4>Poin bahasan</h4><p>Dari $\oint_{\partial V} \mathbf{E}\cdot d\mathbf{A} = \frac{1}{\varepsilon_0}\int_V \rho\,dV$, penerapan Teorema Divergensi menghasilkan $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$. Persamaan ini tetap berlaku persis bahkan ketika muatan bergerak dan medan berubah cepat terhadap waktu (elektrodinamika penuh). (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan volume $\rho$ ($\text{C m}^{-3}$); divergensi medan listrik $\nabla\cdot\mathbf{E}$ ($\text{V m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan kerapatan muatan $\rho(\mathbf{r})$ dari suatu medan listrik $\mathbf{E}(\mathbf{r})$ yang diketahui, cukup hitung $\rho = \varepsilon_0(\nabla\cdot\mathbf{E})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diketahui medan listrik $\mathbf{E} = 100 x^2\hat{\mathbf{x}}\text{ V m}^{-1}$. Maka $\nabla\cdot\mathbf{E} = 200x$, sehingga kerapatan muatannya $\rho(x) = 200\varepsilon_0 x \approx 1{,}77\times 10^{-9} x\text{ C m}^{-3}$. Latihan: Tentukan kerapatan muatan di $x = 2{,}0\text{ m}$ (jawaban: $\approx 3{,}54\text{ nC m}^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Bentuk makroskopik dengan vektor perpindahan listrik $\mathbf{D}$ ditangani khusus di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan pertama dari empat hukum Maxwell di Bab 16 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira Hukum Gauss listrik hanya berlaku untuk kondisi statis (elektrostatika); sesungguhnya ini berlaku umum untuk segala kondisi dinamis.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Delta Dirac dan Muatan Titik pada Titik Asal</h3></summary>
  <p><strong>Catatan:</strong> Menangani paradoks divergensi nol di luar $r=0$ untuk medan muatan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan identitas $\nabla\cdot(\hat{\mathbf{r}}/r^2) = 4\pi\delta^3(\mathbf{r})$ dan hubungannya dengan Hukum Gauss.</p>
  <h4>Poin bahasan</h4><p>Untuk medan $\mathbf{E} = \frac{q}{4\pi\varepsilon_0}\frac{\hat{\mathbf{r}}}{r^2}$, hitungan langsung di $r \gt 0$ memberi $\nabla\cdot\mathbf{E} = 0$, padahal integral volumenya atas bola berjari-jari $R$ harus bernilai $q/\varepsilon_0$. Fungsi delta Dirac tiga dimensi $\delta^3(\mathbf{r})$ menyelesaikan paradoks ini secara eksak. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi delta Dirac 3D $\delta^3(\mathbf{r})$ ($\text{m}^{-3}$) dengan sifat $\int_V \delta^3(\mathbf{r})\,dV = 1$ bila $\mathbf{0}\in V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi integrasi: $\int_V \nabla\cdot\mathbf{E}\,dV = \frac{q}{4\pi\varepsilon_0}\int_V 4\pi\delta^3(\mathbf{r})\,dV = q/\varepsilon_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kerapatan muatan sebuah elektron di titik asal ditulis sebagai $\rho(\mathbf{r}) = -e\,\delta^3(\mathbf{r})$ dengan $e = 1{,}602\times 10^{-19}\text{ C}$. Latihan: Berapa nilai $\int_{r\lt 1\text{ nm}} \rho(\mathbf{r})\,dV$? (jawaban: $-1{,}602\times 10^{-19}\text{ C}$).</p>
  <h4>Batas Cakupan</h4><p>Teori distribusi Schwartz formal di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 2D dan mempertegas pembedaan kerapatan titik vs kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\nabla\cdot(\hat{\mathbf{r}}/r^2) = 0$ di seluruh $\mathbb{R}^3$ termasuk titik asal $r=0$.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Gauss dan Pengujian Presisi Eksponen $1/r^{2+\delta}$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk hukum Gauss terhadap pengujian eksperimental hukum kuadrat terbalik Coulomb.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan mengapa eksperimen rongga konduktor (Maxwell–Cavendish modern) menjadi uji paling tajam keabsahan Hukum Gauss.</p>
  <h4>Poin bahasan</h4><p>Hukum Gauss mensyaratkan eksponen medan listrik titik tepat $-2$. Jika gaya memiliki deviasi $1/r^{2+\delta}$ (atau massa foton tak nol $\mu_\gamma$), maka medan di dalam kulit konduktor bola bermuatan tidak lagi nol. Eksperimen modern (mis. Williams–Faller–Hill) menekan $|\delta| \lesssim 10^{-16}$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter deviasi eksponen $\delta$ (tak berdimensi); massa foton batas atas $m_\gamma$ (kg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan potensi di kulit luar $V(R)$ dan kulit dalam $V(a)$ rongga bola konsentris sebagai uji sensitivitas terhadap $\delta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk deviasi $\delta \neq 0$, tegangan selisih antara bola luar dan bola dalam sebanding dengan $\delta V_0$. Tidak terdeteksinya tegangan hingga skala pikovolt pada $V_0 \sim 10\text{ kV}$ menghasilkan batas $|\delta| \sim 10^{-16}$. Latihan: Jika hukum Gauss gagal ($δ \neq 0$), apakah muatan masih bebas mengalir ke permukaan terluar konduktor saja? (jawaban: tidak, sebagian muatan akan mengisi interior konduktor).</p>
  <h4>Batas Cakupan</h4><p>Rincian teori Proca untuk elektromagnetisme bermassa berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan sifat empiris dari hukum pertama Maxwell sebelum pemakaian praktis di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Hukum Gauss semata-mata kebenaran aksiomatik matematis tanpa basis verifikasi eksperimen.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Sifat Muatan Listrik versus Medan Konservatif</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa keberadaan sumber $\rho \neq 0$ tetap kompatibel dengan $\nabla\times\mathbf{E} = 0$ pada elektrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan hubungan independen antara divergensi ($ρ/\varepsilon_0$) dan curl ($0$ statis atau $-\partial\mathbf{B}/\partial t$ dinamis).</p>
  <h4>Poin bahasan</h4><p>Hukum Gauss hanya mengatur komponen longitudinal/divergensi dari $\mathbf{E}$, sedangkan curl menentukan komponen rotasionalnya. Pada kondisi statis kedua persamaan membentuk elektrostatika; saat medan magnet berubah waktu, kedua persamaan bekerja bersama menghasilkan medan total yang memiliki baik sumber maupun putaran. (Rujukan: Zangwill 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi longitudinal ($\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$) dan transversal ($\nabla\times\mathbf{E}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menganalisis soal medan listrik dinamis, selalu cek apakah $\partial\mathbf{B}/\partial t = 0$ sebelum menyimpulkan bahwa $\mathbf{E}$ bersifat konservatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam kawat lurus yang dilalui arus AC, terdapat baik medan permukaan bermuatan (sumbangan $\rho$) maupun medan induksi Faraday ($-\partial\mathbf{B}/\partial t$). Latihan: Sebutkan satu situasi di mana $\nabla\cdot\mathbf{E} = 0$ tetapi $\mathbf{E} \neq \mathbf{0}$ (jawaban: gelombang elektromagnetik di ruang hampa).</p>
  <h4>Batas Cakupan</h4><p>Dekomposisi potensial $\mathbf{E} = -\nabla\phi - \partial\mathbf{A}/\partial t$ dibahas mendalam di Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan menjadi jembatan menuju aplikasi simetri (Bab 5) dan Faraday (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya muatan ($ρ = 0$) otomatis menyebabkan medan listrik bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Aplikasi Hukum Gauss Listrik pada Geometri Simetris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan bentuk integral Hukum Gauss untuk memperoleh medan listrik pada konfigurasi simetri bola, silinder, dan planar, serta menegaskan batas kegagalan strategi simetri.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Purcell & Morin 2013; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Distribusi Muatan Bola: Kulit Berongga dan Bola Pejal Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan medan $\mathbf{E}(r)$ di dalam dan di luar bola bermuatan menggunakan permukaan Gauss konsentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\mathbf{E}(r)$ untuk kulit bola berjari-jari $R$ dan bola pejal seragam berkerapatan $\rho_0$ pada daerah $r \lt R$ dan $r \gt R$.</p>
  <h4>Poin bahasan</h4><p>Simetri bola memaksa medan berarah radial murni $\mathbf{E} = E_r(r)\hat{\mathbf{r}}$ dengan besar seragam pada permukaan bola konsentris. Di dalam kulit bola kosong, $Q_{\text{in}} = 0$ sehingga $E = 0$; di dalam bola pejal seragam, $Q_{\text{in}} = \rho_0(\tfrac{4}{3}\pi r^3)$ sehingga $E(r) = \rho_0 r/(3\varepsilon_0)$ tumbuh linier. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari bola $R$ (m); kerapatan volume $\rho_0$ ($\text{C m}^{-3}$); muatan total $Q$ (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih permukaan bola konsentris berjari-jari $r$, evaluasi $E(r)(4\pi r^2) = Q_{\text{in}}(r)/\varepsilon_0$, lalu pecah kasus $r \lt R$ dan $r \gt R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bola pejal berjari-jari $R = 0{,}10\text{ m}$ dengan $Q = 10\text{ nC}$ memiliki medan maksimum tepat di permukaan $E(R) = Q/(4\pi\varepsilon_0 R^2) \approx 8.988\text{ V m}^{-1}$; di $r = 0{,}05\text{ m}$, medannya tepat setengahnya ($4.494\text{ V m}^{-1}$). Latihan: Berapa nilai medan di $r = 0{,}20\text{ m}$? (jawaban: $8.988/4 = 2.247\text{ V m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Bola bermuatan tak seragam yang bergantung pada sudut $\theta$ tidak dapat diselesaikan langsung dengan satu permukaan Gauss bola.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Hukum Gauss Bab 4 pada simetri 3D dasar sebelum beralih ke silinder (Subbab 5B).</p>
  <h4>Kesalahan umum</h4><p>Mengira medan di dalam bola isolator pejal selalu nol seperti pada kulit bola konduktor.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Silinder Tak Hingga: Kawat Lurus dan Kabel Koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan medan radial $1/r$ di sekitar garis muatan dan di dalam kabel koaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung medan listrik di seluruh wilayah radial kawat bermuatan $\lambda$ dan kabel koaksial $(a, b)$.</p>
  <h4>Poin bahasan</h4><p>Untuk distribusi muatan silindris tak hingga, simetri translasi dan rotasi memaksa $\mathbf{E} = E_s(s)\hat{\mathbf{s}}$. Dengan tabung Gauss berjari-jari $s$ dan panjang $L$, fluks pada tutup atas/bawah nol sehingga $E_s(s)(2\pi s L) = Q_{\text{in}}/\varepsilon_0$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan garis $\lambda$ ($\text{C m}^{-1}$); jari-jari silinder dalam $a$ dan luar $b$ (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tabung Gauss tertutup sepanjang $L$, abaikan tutup ujung ($\mathbf{E}\perp\hat{\mathbf{n}}$), lalu hitung $E_s(s) = \lambda_{\text{in}}/(2\pi\varepsilon_0 s)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat lurus dengan $\lambda = 5{,}0\text{ nC m}^{-1}$ pada jarak $s = 0{,}10\text{ m}$ menghasilkan medan $E = \lambda/(2\pi\varepsilon_0 s) \approx 898{,}8\text{ V m}^{-1}$. Latihan: Untuk kabel koaksial bermuatan dalam $+\lambda$ dan pelindung luar $-\lambda$, berapa medan di luar $s \gt b$? (jawaban: tepat $0\text{ V m}^{-1}$ karena muatan bersih terkurung nol).</p>
  <h4>Batas Cakupan</h4><p>Efek tepi (<em>fringing</em>) pada silinder berhingga tidak dapat diselesaikan secara eksak dengan Hukum Gauss sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simetri silinder listrik ke simetri silinder magnet pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menjelaskan mengapa fluks melalui kedua tutup datar tabung Gauss bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Simetri Planar: Lembaran Tak Hingga dan Keping Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan medan konstan $\sigma/(2\varepsilon_0)$ dan medan $\sigma/\varepsilon_0$ di antara dua keping berlawanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan kotak silinder Gauss (<em>pillbox</em>) untuk memperoleh medan lembaran datar dan memeriksa loncatan medan di permukaan.</p>
  <h4>Poin bahasan</h4><p>Pada lembaran muatan tak hingga seragam $\sigma$, simetri refleksi memaksa medan tegak lurus lembaran dan simetris berlawanan arah di kedua sisi. Kotak Gauss menembus lembaran memberi $2EA = \sigma A/\varepsilon_0$, sehingga $E = \sigma/(2\varepsilon_0)$ tidak bergantung jarak. Untuk dua keping $+\sigma$ dan $-\sigma$, medan di antara keping menjadi $\sigma/\varepsilon_0$ dan di luar saling meniadakan. (Rujukan: Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan permukaan $\sigma$ ($\text{C m}^{-2}$); luas penampang kotak Gauss $A$ ($\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempatkan kotak Gauss memotong lembaran sejajar, hitung fluks di kedua tutup ($2EA$) dan nol di dinding samping, lalu gabungkan dengan superposisi untuk multi-keping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Keping kapasitor dengan $\sigma = 8{,}854\times 10^{-6}\text{ C m}^{-2}$ menghasilkan medan seragam di ruang hampa antar-keping sebesar $E = \sigma/\varepsilon_0 = 1{,}00\times 10^6\text{ V m}^{-1}$. Latihan: Berapa besar loncatan medan listrik saat melintasi satu lembaran bermuatan $\sigma$? (jawaban: $\Delta E_\perp = \sigma/\varepsilon_0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat bila jarak dari lembaran jauh lebih kecil daripada dimensi lebar/panjang keping.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis kapasitor keping sejajar dinamis (arus perpindahan) di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis medan di dekat permukaan satu lembaran isolator tipis sebagai $\sigma/\varepsilon_0$ (kurang faktor $1/2$).</p>
  </details>
  <details>
  <summary><h3>D. Konduktor dalam Kesetimbangan Elektrostatik dan Perisai Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Hukum Gauss di dalam interior konduktor ideal yang bebas medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan bahwa muatan berlebih pada konduktor setimbang seluruhnya berada di permukaan dan medan tepat di luar permukaan adalah $\sigma/\varepsilon_0$.</p>
  <h4>Poin bahasan</h4><p>Dalam kesetimbangan elektrostatik, muatan bebas berhenti mengalir sehingga $\mathbf{E} = \mathbf{0}$ di seluruh interior konduktor. Menurut Hukum Gauss pada permukaan di dalam konduktor, $\rho = 0$ di interior. Untuk kotak Gauss tipis yang memotong permukaan luar, hanya tutup luar yang berkontribusi sehingga $E_{\perp} = \sigma/\varepsilon_0$. (Rujukan: Purcell & Morin 2013; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktor ideal setimbang; muatan permukaan terinduksi $\sigma_{\text{ind}}$ ($\text{C m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat permukaan Gauss tertutup tepat di dalam daging konduktor untuk mencari muatan induksi pada dinding rongga internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah muatan titik $+q$ diletakkan di dalam rongga konduktor netral. Permukaan Gauss di daging konduktor memiliki $\Phi_E = 0$, sehingga dinding dalam rongga wajib bermuatan induksi $-q$ dan permukaan luar konduktor bermuatan $+q$. Latihan: Jika ada muatan luar mendekati konduktor berongga kosong, berapa medan di dalam rongga? (jawaban: tetap tepat $0\text{ V m}^{-1}$ — prinsip sangkar Faraday).</p>
  <h4>Batas Cakupan</h4><p>Pelindung gelombang elektromagnetik frekuensi tinggi melibatkan kedalaman kulit (<em>skin depth</em>) yang dibahas pada gelombang di medium.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kaitan syarat batas $E_\perp = \sigma/\varepsilon_0$ menuju Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan medan di luar permukaan konduktor ($σ/\varepsilon_0$) dengan medan satu lembaran tipis ($σ/(2\varepsilon_0)$); di konduktor, separuh kontribusi berasal dari sisa permukaan konduktor.</p>
  </details>
  <details>
  <summary><h3>E. Kapan Hukum Gauss Gagal Menyelesaikan Medan Secara Langsung</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas metode simetri pada benda berdimensi hingga dan tanpa simetri tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan antara Hukum Gauss selalu <em>benar</em> dengan Hukum Gauss <em>berguna</em> untuk menyelesaikan $\mathbf{E}$ secara aljabar.</p>
  <h4>Poin bahasan</h4><p>Hukum Gauss selalu sah secara matematis untuk bentuk geometri apa pun (misalnya kubus atau dipol listrik), namun medan $\mathbf{E}$ tidak dapat dikeluarkan dari tanda integral jika tidak memiliki simetri bola, silinder tak hingga, atau bidang tak hingga. Pada kasus tersebut diperlukan integrasi Coulomb langsung, ekspansi multipol, atau pemecahan numerik. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga simetri Gauss utama: bola, silinder tak hingga, planar tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pra-hitung: sebelum menarik $E$ keluar dari $\oint \mathbf{E}\cdot d\mathbf{A}$, buktikan bahwa arah $\mathbf{E}$ selalu sejajar/tegak lurus $d\mathbf{A}$ dan besarnya konstan di setiap bagian permukaan aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kubus bermuatan seragam, fluks total tetap $Q/\varepsilon_0$, tetapi besar medan di sudut kubus berbeda dari pusat sisi kubus sehingga $E$ tidak dapat difaktorkan keluar. Latihan: Bisakah medan sebuah cincin bermuatan berhingga dicari langsung dengan satu permukaan Gauss? (jawaban: tidak bisa, karena kurangnya simetri translasi/bola).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemecahan persamaan Poisson/Laplace dengan separasi variabel (milik rumpun Elektrostatika).</p>
  <h4>Keterkaitan</h4><p>Menutup blok Hukum Gauss listrik dan mengantar ke Hukum Gauss magnet di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa Hukum Gauss 'tidak berlaku' untuk kubus bermuatan, padahal hukumnya tetap berlaku hanya saja tidak cukup untuk mengisolasi $\mathbf{E}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Hukum Gauss untuk Magnetisme: Ketiadaan Monopol Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hukum kedua Maxwell ($\nabla\cdot\mathbf{B} = 0$), menjelaskan makna fisis fluks magnetik bersih nol, sifat garis medan tertutup, serta kontras mendasar terhadap Hukum Gauss listrik.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Bentuk Integral dan Diferensial Hukum Gauss Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hukum kedua Maxwell dan kesetaraan langsung antara bentuk fluks nol dan divergensi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla\cdot\mathbf{B} = 0$ dari $\oint \mathbf{B}\cdot d\mathbf{A} = 0$ dan menjelaskan artinya bagi sumber medan magnet.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari medan listrik yang bermula pada muatan positif dan berakhir pada muatan negatif, tidak ada muatan magnetik terisolasi yang pernah teramati. Akibatnya, fluks magnetik total menembus setiap permukaan tertutup selalu nol ($\oint \mathbf{B}\cdot d\mathbf{A} = 0$), yang melalui Teorema Divergensi setara dengan $\nabla\cdot\mathbf{B} = 0$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik $\Phi_B = \int \mathbf{B}\cdot d\mathbf{A}$ (Wb = $\text{T m}^2$); divergensi magnetik $\nabla\cdot\mathbf{B}$ ($\text{T m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa apakah sebuah ekspresi medan $\mathbf{B}(\mathbf{r})$ sah secara fisis sebagai medan magnet, uji langsung syarat $\nabla\cdot\mathbf{B} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diberikan kandidat medan $\mathbf{B} = 2x\hat{\mathbf{x}} - y\hat{\mathbf{y}} + c z\hat{\mathbf{z}}$. Agar sah secara fisis, $\nabla\cdot\mathbf{B} = 2 - 1 + c = 0$, sehingga wajib $c = -1$. Latihan: Apakah $\mathbf{B} = B_0 r\hat{\mathbf{r}}$ dalam koordinat bola mungkin menjadi medan magnet di ruang bebas? (jawaban: tidak, karena $\nabla\cdot\mathbf{B} = 3B_0 \neq 0$).</p>
  <h4>Batas Cakupan</h4><p>Hipotesis teoretis monopol magnetik Dirac ditinjau terpisah pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontras langsung dengan Bab 4 ($∇\cdot\mathbf{E} = \rho/\varepsilon_0$).</p>
  <h4>Kesalahan umum</h4><p>Mengira $\oint \mathbf{B}\cdot d\mathbf{A} = 0$ berarti medan magnet selalu nol di permukaan tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi Topologis: Garis Medan Tertutup dan Kutub Tak Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pemotongan magnet batang selalu menghasilkan dipol baru, bukan kutub tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan secara fisis mengapa jumlah garis medan magnet yang masuk sama dengan yang keluar pada setiap permukaan tertutup.</p>
  <h4>Poin bahasan</h4><p>Karena $\nabla\cdot\mathbf{B} = 0$, garis medan magnet tidak pernah bermula maupun berakhir di titik mana pun; setiap garis medan yang masuk ke sebuah permukaan tertutup pasti keluar kembali di tempat lain. Pada magnet batang, garis medan mengalir dari utara ke selatan di luar magnet dan kembali dari selatan ke utara di dalam magnet. (Rujukan: Purcell & Morin 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Dipol magnetik $\mathbf{m}$ ($\text{A m}^2$); medan solenoidal (divergensi nol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan skema garis medan melalui antarmuka permukaan tertutup yang memotong magnet batang tepat di tengah: verifikasi total fluks masuk dan keluar saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah magnet batang memiliki fluks keluar dari kutub utara sebesar $+1{,}2\text{ mWb}$. Jika sebuah bola Gauss melingkupi separuh bagian utara magnet saja, maka fluks keluar dari sisi udara ($+1{,}2\text{ mWb}$) diimbangi persis oleh fluks masuk melalui penampang dalam magnet ($-1{,}2\text{ mWb}$), sehingga total fluks tetap $0$. Latihan: Apakah setiap medan dengan $\nabla\cdot\mathbf{B} = 0$ wajib membentuk kurva tertutup sempurna? (jawaban: umumnya ya, tetapi secara matematis dapat juga meluas ke tak hingga atau mengisi torus secara ergodik).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dinamika domain feromagnetik berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar syarat kontinuitas komponen tegak lurus $B_{1\perp} = B_{2\perp}$ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis medan magnet berhenti di permukaan kutub selatan magnet seperti garis medan listrik berhenti di muatan negatif.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konsistensi Medan Magnet Simetris dan Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $\nabla\cdot\mathbf{B} = 0$ untuk memverifikasi kelengkungan tepi (<em>fringing</em>) pada solenoida berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan secara kualitatif maupun kuantitatif mengapa medan di ujung solenoida harus menyebar secara radial.</p>
  <h4>Poin bahasan</h4><p>Di bagian tengah solenoida panjang, medan hampir murni aksial $\mathbf{B} \approx B_z\hat{\mathbf{z}}$. Saat mendekati ujung solenoida, kekuatan $B_z$ menurun sehingga $\partial B_z/\partial z \lt 0$. Agar syarat $\frac{1}{s}\frac{\partial(s B_s)}{\partial s} + \frac{\partial B_z}{\partial z} = 0$ tetap terpenuhi, wajib muncul komponen radial $B_s \neq 0$. (Rujukan: Purcell & Morin 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen aksial $B_z$ dan komponen radial $B_s$ (T) dalam koordinat silinder $(s, \phi, z)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hampiran paraksial dekat sumbu ($\partial B_z/\partial z \approx$ konstan): integrasikan $\frac{1}{s}\frac{\partial(s B_s)}{\partial s} = -\frac{\partial B_z}{\partial z}$ untuk memperoleh $B_s(s, z) \approx -\frac{s}{2}\frac{\partial B_z}{\partial z}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di ujung kutub sebuah kumparan dengan gradien aksial $\partial B_z/\partial z = -2{,}0\text{ T m}^{-1}$, komponen radial pada jarak $s = 0{,}010\text{ m}$ dari sumbu adalah $B_s \approx -\frac{0{,}010}{2}(-2{,}0) = +0{,}010\text{ T}$. Latihan: Jelaskan arah $B_s$ saat $B_z$ meningkat ke arah $+z$ (jawaban: mengarah ke dalam menuju sumbu, $B_s \lt 0$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak medan seluruh ruang di luar solenoida berhingga memerlukan integral eliptik (di luar cakupan bab ini).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis $\nabla\cdot\mathbf{B} = 0$ dalam desain lensa magnetik dan NMR/MRI.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan solenoida bisa langsung turun mendadak ke nol di tepi ujung tanpa memiliki komponen radial.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan $\nabla\cdot\mathbf{B} = 0$ dengan Kekekalan Fluks pada Faraday</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa definisi fluks magnetik $\Phi_B(t) = \int_S \mathbf{B}\cdot d\mathbf{A}$ tidak bergantung pada bentuk permukaan $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan bahwa dua permukaan berbeda yang dibatasi oleh simpal kawat $C$ yang sama selalu menangkap fluks magnetik identik.</p>
  <h4>Poin bahasan</h4><p>Di dalam Hukum Faraday, GGL induksi bergantung pada laju perubahan fluks magnetik yang menembus permukaan $S$ berbatas kawat $C$. Hukum Gauss magnet ($∇\cdot\mathbf{B} = 0$) menjamin setiap permukaan yang membentang pada $C$—baik rata maupun menggembung—memberikan nilai $\Phi_B$ persis sama sehingga Hukum Faraday terdefinisi tunggal. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua permukaan $S_1, S_2$ dengan batas bersama $C = \partial S_1 = \partial S_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup kedua permukaan menjadi volume $V = S_1 \cup (-S_2)$; dari $\oint \mathbf{B}\cdot d\mathbf{A} = 0$ diperoleh $\int_{S_1}\mathbf{B}\cdot d\mathbf{A} = \int_{S_2}\mathbf{B}\cdot d\mathbf{A}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sebuah simpal kawat melingkar berada di medan seragam $\mathbf{B} = 0{,}50\hat{\mathbf{z}}\text{ T}$ dengan luas bidang datar $0{,}20\text{ m}^2$, maka baik cakram datar maupun kubah setengah bola yang berujung di simpal itu menangkap fluks tepat $0{,}10\text{ Wb}$. Latihan: Apakah hal yang sama berlaku bagi fluks listrik di dekat muatan titik? (jawaban: tidak, karena jika muatan berada di antara kedua permukaan, fluksnya berbeda sebesar $q/\varepsilon_0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila tidak ada monopol magnetik di dalam volume di antara $S_1$ dan $S_2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat prasyarat konseptual untuk Hukum Faraday di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira fluks magnetik melalui permukaan kubah lebih besar daripada melalui cakram datar karena luas permukaan kubah lebih besar.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Simetri dan Asimetri: $\nabla\cdot\mathbf{E}$ versus $\nabla\cdot\mathbf{B}$</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan pasangan dua persamaan divergensi Maxwell dalam kerangka teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun analisis perbandingan sifat sumber, satuan, dan konsekuensi medan dari kedua hukum Gauss.</p>
  <h4>Poin bahasan</h4><p>Secara struktural, $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ dan $\nabla\cdot\mathbf{B} = 0$ tampak asimetris karena alam hanya menyediakan muatan listrik terisolasi. Asimetri inilah yang membuat medan magnet senantiasa bersifat dipoler (atau multipol lebih tinggi) dan selalu dapat ditulis secara lokal sebagai curl dari potensial vektor $\mathbf{B} = \nabla\times\mathbf{A}$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan persamaan divergensi Maxwell; sifat konservatif vs solenoidal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bagaimana menyisipkan suku hipotesis $\rho_m$ mengembalikan simetri penuh kedua hukum (persiapan Bab 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sebuah sistem listrik dan magnet dibandingkan pada jarak jauh $r$, medan muatan listrik tunggal meluruh $1/r^2$, sedangkan medan magnet sumber terlokalisasi terkecil (dipol magnet) meluruh lebih cepat yakni $1/r^3$. Latihan: Sebutkan satu alasan matematis mengapa $\nabla\cdot\mathbf{B} = 0$ menjamin keberadaan potensial vektor $\mathbf{A}$ (jawaban: teorema Poincaré/Helmholtz pada ruang terhubung sederhana).</p>
  <h4>Batas Cakupan</h4><p>Formulasi lengkap potensial vektor $\mathbf{A}$ diserahkan ke Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan langsung mengantar ke eksplorasi monopol Dirac di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tidak adanya muatan magnetik berarti tidak ada gaya atau energi magnetik; seluruh kemagnetan berasal dari arus dan momen dipol spin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kuantisasi Muatan Dirac dan Pencarian Eksperimental Monopol Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji hipotesis teoretis monopol magnetik menurut Dirac (1931) sebagai perluasan simetris hukum Gauss magnet, syarat kuantisasi muatan listrik-magnet, serta status batas eksperimental modern.</p>
<p><strong>Rujukan bab:</strong> Dirac 1931; Jackson 1999; Zangwill 2013; Griffiths 2023.</p>
  <details>
  <summary><h3>A. Motivasi Teoretis: Memulihkan Simetri Penuh Persamaan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk persamaan Maxwell jika kerapatan muatan dan arus magnetik diikutsertakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan keempat persamaan Maxwell termodifikasi dengan suku sumber magnetik $\rho_m$ dan $\mathbf{J}_m$ dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Apabila monopol magnetik ada, persamaan Gauss magnet menjadi $\nabla\cdot\mathbf{B} = \mu_0\rho_m$ dan hukum Faraday menjadi $\nabla\times\mathbf{E} = -\mu_0\mathbf{J}_m - \partial\mathbf{B}/\partial t$ (konvensi SI Ampere-meter dengan $\rho_m$ bersatuan $\text{A m}^{-2}$ dan $\mathbf{J}_m$ bersatuan $\text{A m}^{-1}\text{ s}^{-1}$). Mengambil divergensi hukum Faraday termodifikasi langsung menghasilkan persamaan kontinuitas magnetik $\partial\rho_m/\partial t + \nabla\cdot\mathbf{J}_m = 0$. (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan muatan magnetik $\rho_m$ ($\text{A m}^{-2}$, atau $\text{Wb m}^{-3}$ pada konvensi Weber); kerapatan arus magnetik $\mathbf{J}_m$ ($\text{A m}^{-1}\text{ s}^{-1}$, atau $\text{V m}^{-2}$ pada konvensi Weber).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil divergensi pada hukum Faraday termodifikasi dan gunakan identitas $\nabla\cdot(\nabla\times\mathbf{E}) = 0$ untuk memverifikasi kekekalan muatan magnetik lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam konvensi SI Weber ($\nabla\cdot\mathbf{B} = \rho_m$), muatan magnetik titik $q_m$ menghasilkan medan radial $\mathbf{B} = \frac{q_m}{4\pi r^2}\hat{\mathbf{r}}$ yang identik secara matematis dengan hukum Coulomb listrik. Latihan: Tentukan dimensi SI dari $q_m$ pada konvensi $\mathbf{B} = \frac{\mu_0 q_m}{4\pi r^2}\hat{\mathbf{r}}$ (jawaban: $\text{A m}$, karena $[B][r^2]/[\mu_0] = (\text{N A}^{-1}\text{m}^{-1})(\text{m}^2)/(\text{N A}^{-2}) = \text{A m}$). </p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam monopol 't Hooft–Polyakov dalam teori gauge non-Abelian diserahkan ke fisika partikel lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perbandingan asimetri divergensi Bab 6 menuju kuantisasi Dirac di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konvensi satuan $q_m$ Weber ($\text{Wb}$) dan konvensi Ampere-meter ($\text{A m}$) tanpa menyertakan faktor $\mu_0$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Kuantisasi Muatan Dirac (1931) dan Nilai Muatan Magnetik Elementer</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan $q_e q_m = 2\pi n \hbar$ dari konsistensi mekanika kuantum partikel bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung besar muatan magnetik elementer Dirac $g_D$ dalam satuan SI dan menafsirkan implikasinya pada kuantisasi muatan listrik.</p>
  <h4>Poin bahasan</h4><p>Dirac (1931) membuktikan bahwa keberadaan bahkan satu monopol magnetik tunggal bermuatan $q_m$ di alam semesta memaksa seluruh muatan listrik $q_e$ terkuantisasi menurut $q_e q_m = 2\pi n\hbar$ (konvensi Weber) atau $\mu_0 q_e q_m = 2\pi n\hbar$ (konvensi Ampere-meter) dengan $n \in \mathbb{Z}$. Dalam satuan energi, kopling magnetik elementer $\alpha_m = g_D^2/(4\pi\hbar c)$ jauh lebih kuat daripada konstanta struktur halus listrik $\alpha \approx 1/137$. (Rujukan: Dirac 1931; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Planck tereduksi $\hbar = 1{,}054571817\times 10^{-34}\text{ J s}$; bilangan bulat $n$; muatan magnetik elementer Dirac $g_D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan argumen fase Aharonov–Bohm di sekitar tali Dirac (<em>Dirac string</em>): pergeseran fase $\Delta\phi = q_e \Phi_B / \hbar$ harus kelipatan bulat dari $2\pi$ agar tali tersebut tak teramati secara fisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $n = 1$ dan $q_e = e = 1{,}602\times 10^{-19}\text{ C}$ dalam konvensi Weber, diperoleh $g_D = \frac{h}{e} = \frac{6{,}626\times 10^{-34}}{1{,}602\times 10^{-19}} \approx 4{,}136\times 10^{-15}\text{ Wb}$. Latihan: Tentukan rasio gaya Coulomb magnetik antara dua monopol Dirac terhadap gaya Coulomb listrik antara dua elektron pada jarak sama (jawaban: $\left(\frac{1}{2\alpha}\right)^2 \approx (68{,}5)^2 \approx 4692$, karena $g_D / (e Z_0) = 1/(2\alpha)$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memformalkan konstruksi bundel serat topologis Wu–Yang secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisis mengapa detektor monopol mencari ionisasi ekstrem pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira tali Dirac (<em>Dirac string</em>) adalah objek fisik nyata seperti solenoida tipis yang dapat dideteksi langsung dengan kompas.</p>
  </details>
  <details>
  <summary><h3>C. Momentum Sudut Tersembunyi pada Pasangan Muatan Listrik–Monopol</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa medan elektromagnetik statis pasangan $q_e$ dan $q_m$ menyimpan momentum sudut non-nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung besar dan arah momentum sudut medan $\mathbf{L}_{\text{em}}$ dari sepasang muatan listrik dan monopol yang terpisah jarak $d$.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari elektrostatika murni, gabungan medan listrik radial dari $q_e$ dan medan magnet radial dari $q_m$ menghasilkan kerapatan momentum $\mathbf{g} = \varepsilon_0(\mathbf{E}\times\mathbf{B})$ yang berputar melingkari sumbu penghubung keduanya. Integrasi atas seluruh ruang memberikan momentum sudut $\mathbf{L}_{\text{em}} = \frac{\mu_0 q_e q_m}{4\pi}\hat{\mathbf{d}}$ yang tidak bergantung pada jarak pisah $d$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor satuan penghubung $\hat{\mathbf{d}}$ dari $q_e$ ke $q_m$; kerapatan momentum medan $\mathbf{g}$ ($\text{kg m}^{-2}\text{ s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan kuantisasi momentum sudut $|\mathbf{L}_{\text{em}}| = n\hbar/2$ untuk memperoleh kembali syarat kuantisasi Dirac secara semiklasik tanpa merujuk tali Dirac.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sistem $q_e = e$ dan $q_m = g_D$ dengan $n = 1$, besar momentum sudut medan tepat $|\mathbf{L}_{\text{em}}| = \hbar/2$, sama dengan satu unit spin fermionik. Latihan: Jika jarak pisah $d$ antara $q_e$ dan $q_m$ digandakan menjadi $2d$, berapakah perubahan besar momentum sudut medannya? (jawaban: tidak berubah, tetap $\frac{\mu_0 q_e q_m}{4\pi}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang operator momentum sudut mekanika kuantum penuh bagi sistem komposit fermion-boson.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep momentum medan yang kelak diperdalam secara umum melalui vektor Poynting di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira momentum sudut elektromagnetik berkurang menjadi nol ketika kedua muatan dijauhkan hingga tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Strategi dan Batas Eksperimental Pencarian Monopol Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Meninjau metode deteksi induksi SQUID dan eksperimen pelacak lintasan berionisasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan prinsip kerja detektor kumparan superkonduktor (SQUID) untuk mengidentifikasi lewatnya satu monopol Dirac.</p>
  <h4>Poin bahasan</h4><p>Saat monopol bermuatan magnetik $g_D$ menembus simpal kawat superkonduktor, fluks magnetik di dalam simpal berubah permanen sebesar $\Delta\Phi_B = g_D = h/e = 2\Phi_0$, dengan $\Phi_0 = h/(2e) \approx 2{,}068\times 10^{-15}\text{ Wb}$ sebagai kuantum fluks superkonduktor. Eksperimen seperti Cabrera (1982), MACRO, IceCube, dan MoEDAL di LHC telah menetapkan batas atas fluks monopol kosmik yang sangat ketat. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantum fluks superkonduktor $\Phi_0 = h/(2e) \approx 2{,}068\times 10^{-15}\text{ Wb}$; fluks terinduksi $\Delta\Phi_B = 2\Phi_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sinyal monopol (lonjakan tangga permanen $2\Phi_0$) dengan sinyal dipol magnetik biasa (lonjakan sesaat masuk-keluar yang kembali ke nol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Satu monopol Dirac yang melintasi cincin superkonduktor berinduktansi $L = 1{,}0\ \mu\text{H}$ menginduksi arus persisten $\Delta I = \Delta\Phi_B/L = (4{,}136\times 10^{-15})/(1{,}0\times 10^{-6}) = 4{,}14\times 10^{-9}\text{ A}$. Latihan: Mengapa lonjakan arus pada simpal tidak kembali ke nol setelah monopol keluar? (jawaban: karena monopol membawa sumber fluks netto sehingga integral waktu GGL tetap bernilai tak nol $g_D$).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci rancangan elektronik kriogenik SQUID atau analisis statistik batas fluks Parker.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan hukum induksi Faraday (Bab 8) langsung dengan uji eksperimental $\nabla\cdot\mathbf{B} = 0$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal tunggal beramplitudo mirip $2\Phi_0$ (seperti kejadian Hari Valentine 1982 oleh Cabrera) sudah cukup sebagai penemuan konklusif tanpa reproduksi independen.</p>
  </details>
  <details>
  <summary><h3>E. Monopol Efektif dalam Materi Terkondensasi (Spin Ice) versus Monopol Fundamental</h3></summary>
  <p><strong>Catatan:</strong> Membedakan eksitasi kuasipartikel mirip monopol pada material <em>spin ice</em> dari partikel elementer bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan mengapa pengamatan kuasipartikel monopol dalam <em>spin ice</em> tidak melanggar hukum $\nabla\cdot\mathbf{B} = 0$.</p>
  <h4>Poin bahasan</h4><p>Pada material piroklor seperti $\text{Dy}_2\text{Ti}_2\text{O}_7$, aturan es spin (<em>two-in, two-out</em>) menghasilkan eksitasi cacat yang berperilaku seperti monopol magnetik efektif yang dihubungkan oleh tali Dirac mikroskopik berupa rantai dipol terbalik. Secara mikroskopik, setiap atom tetap berupa dipol sehingga $\nabla\cdot\mathbf{B} = 0$ tetap berlaku eksak di seluruh ruang. (Rujukan: Zangwill 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuasipartikel monopol efektif; medan magnetik mikroskopik $\mathbf{B}$ vs medan bantu $\mathbf{H}$ di dalam medium.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi $\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M})$ untuk menunjukkan bahwa $\nabla\cdot\mathbf{H} = -\nabla\cdot\mathbf{M}$ bisa tak nol meskipun $\nabla\cdot\mathbf{B} = 0$ selalu dipenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika magnetisasi $\mathbf{M}$ di dekat cacat kristal menghasilkan divergensi lokal $-\nabla\cdot\mathbf{M} = \rho_M^{\text{ef}}$, maka medan $\mathbf{H}$ menyebar radial keluar seperti dari muatan titik, namun fluks balik di dalam rantai dipol menutup seluruh garis $\mathbf{B}$. Latihan: Apakah eksitasi monopol <em>spin ice</em> dapat keluar bebas ke ruang hampa? (jawaban: tidak, karena ia hanyalah cacat kolektif pada kisi dipol kristal).</p>
  <h4>Batas Cakupan</h4><p>Termodinamika transisi fase dan hamburan neutron <em>spin ice</em> berada di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan medan bantu $\mathbf{H}$ dan magnetisasi $\mathbf{M}$ pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memberitakan penemuan monopol efektif di <em>spin ice</em> sebagai bukti bahwa hukum kedua persamaan Maxwell telah runtuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Hukum Faraday tentang Induksi: GGL, Fluks Magnetik, dan Bentuk Diferensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan ketiga Maxwell dari hasil eksperimen induksi Faraday, membedakan kontribusi GGL transformator dan GGL gerak, serta memformalkan bentuk integral dan diferensialnya.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Purcell & Morin 2013; Jackson 1999; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Fluks Magnetik dan Definisi Gaya Gerak Listrik Induksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi operasional fluks magnetik $\Phi_B$ dan GGL $\mathcal{E}$ di sepanjang simpal tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung fluks magnetik pada permukaan berorientasi tertentu dan membedakan satuan Weber ($\text{Wb}$) dari Tesla ($\text{T}$).</p>
  <h4>Poin bahasan</h4><p>Fluks magnetik yang menembus permukaan berarah $S$ didefinisikan sebagai $\Phi_B(t) = \int_S \mathbf{B}(\mathbf{r},t)\cdot d\mathbf{A}$ bersatuan Weber ($1\text{ Wb} = 1\text{ T m}^2 = 1\text{ V s}$). GGL induksi di sepanjang batas simpal tertutup $C = \partial S$ dinyatakan sebagai $\mathcal{E} = -d\Phi_B/dt$ bersatuan Volt. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik $\Phi_B$ ($\text{Wb}$); GGL induksi $\mathcal{E}$ ($\text{V}$); elemen luas berarah $d\mathbf{A} = \hat{\mathbf{n}}\,dA$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan orientasi normal $\hat{\mathbf{n}}$ menggunakan aturan tangan kanan sesuai arah integrasi lintasan tertutup $C$ agar tanda negatif Faraday konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kumparan $N = 50$ lilitan berluas $A = 0{,}040\text{ m}^2$ berada pada medan seragam yang berubah linier dari $0{,}20\text{ T}$ menjadi $0{,}80\text{ T}$ dalam $\Delta t = 0{,}10\text{ s}$ dengan sudut $\theta = 0^\circ$. Perubahan fluks total $N\Delta\Phi_B = 50(0{,}60)(0{,}040) = 1{,}20\text{ Wb}$, sehingga $|\mathcal{E}| = 1{,}20/0{,}10 = 12{,}0\text{ V}$. Latihan: Berapakah $|\mathcal{E}|$ jika normal kumparan membentuk sudut $60^\circ$ terhadap $\mathbf{B}$? (jawaban: $12{,}0\cos 60^\circ = 6{,}0\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Rangkaian AC praktis, transformator daya, dan induktansi timbal balik dibahas lebih mendalam pada rumpun <em>Magnetostatika dan Induksi</em>.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat ketakbergantungan bentuk permukaan $\Phi_B$ dari Bab 6 Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan jumlah lilitan $N$ saat menghitung GGL kumparan berlilit banyak atau memilih normal yang berlawanan dengan aturan tangan kanan.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Bentuk Diferensial Hukum Faraday melalui Teorema Stokes</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hukum Faraday integral menjadi persamaan medan lokal $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan bentuk diferensial hukum Faraday untuk simpal diam dengan menukar urutan turunan waktu dan integral ruang.</p>
  <h4>Poin bahasan</h4><p>Untuk simpal kawat diam $C$ yang membatasi permukaan tetap $S$, berlaku $\oint_C \mathbf{E}\cdot d\boldsymbol{\ell} = -\frac{d}{dt}\int_S \mathbf{B}\cdot d\mathbf{A} = -\int_S \frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{A}$. Penerapan teorema Stokes pada ruas kiri menghasilkan $\int_S (\nabla\times\mathbf{E} + \partial\mathbf{B}/\partial t)\cdot d\mathbf{A} = 0$ untuk sembarang permukaan $S$, sehingga diperoleh persamaan lokal $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Curl medan listrik $\nabla\times\mathbf{E}$ ($\text{V m}^{-2}$); turunan parsial $\partial\mathbf{B}/\partial t$ ($\text{T s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keabsahan pertukaran $d/dt$ dan $\int_S$ hanya ketika permukaan $S$ diam dan medan $\mathbf{B}(\mathbf{r},t)$ kontinu terdiferensialkan terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika medan magnetik di ruang hampa berupa $\mathbf{B}(t) = B_0\sin(\omega t)\hat{\mathbf{z}}$, maka $\nabla\times\mathbf{E} = -\omega B_0\cos(\omega t)\hat{\mathbf{z}}$. Dalam simetri silinder, integrasi pada lingkaran berjari-jari $r$ menghasilkan medan listrik melingkar $\mathbf{E} = -\tfrac{1}{2}\omega B_0 r\cos(\omega t)\hat{\boldsymbol{\phi}}$. Latihan: Verifikasi dimensi $\omega B_0 r$ dalam satuan SI (jawaban: $\text{s}^{-1}\cdot\text{T}\cdot\text{m} = \text{V m}^{-1}$, sesuai satuan medan listrik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi gerak relativistik pengamat (transformasi Lorentz medan) yang diserahkan ke rumpun lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menyediakan persamaan curl pertama dari pasangan persamaan dinamik Maxwell.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\nabla\times\mathbf{E}$ hanya menggunakan medan magnet lokal di satu titik tanpa memperhatikan bahwa rotasi $\mathbf{E}$ adalah sifat lokal yang dapat menghasilkan medan listrik melingkar di daerah bebas $\mathbf{B}$ sekalipun jika ada fluks tertutup.</p>
  </details>
  <details>
  <summary><h3>C. GGL Transformator versus GGL Gerak (Aturan Fluks Universal)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perubahan fluks akibat $\partial\mathbf{B}/\partial t$ dari perubahan fluks akibat gerak batas simpal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengidentifikasi apakah GGL induksi berasal dari medan listrik non-konservatif Faraday atau dari gaya Lorentz magnetik pada pembawa muatan.</p>
  <h4>Poin bahasan</h4><p>Hukum fluks universal $\mathcal{E} = -d\Phi_B/dt$ menyatukan dua mekanisme fisis berbeda: (1) GGL transformator akibat medan listrik induksi $\mathbf{E}$ ($\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$) pada simpal diam, dan (2) GGL gerak akibat gaya magnetik $\mathbf{v}\times\mathbf{B}$ pada kawat bergerak. Secara fisis, keduanya baru bersatu penuh dalam relativitas khusus. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan simpal $\mathbf{v}$ ($\text{m s}^{-1}$); gaya per satuan muatan $\mathbf{f} = \mathbf{E} + \mathbf{v}\times\mathbf{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan turunan total fluks menggunakan teorema transport Reynolds/Leibniz: $-\frac{d\Phi_B}{dt} = -\int_S \frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{A} + \oint_C (\mathbf{v}\times\mathbf{B})\cdot d\boldsymbol{\ell}$ (dengan memakai $\nabla\cdot\mathbf{B} = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Batang konduktor sepanjang $\ell = 0{,}50\text{ m}$ digeser tegak lurus dengan laju $v = 4{,}0\text{ m s}^{-1}$ di dalam medan statis $B = 0{,}30\text{ T}$. GGL gerak yang muncul adalah $\mathcal{E} = B\ell v = 0{,}30(0{,}50)(4{,}0) = 0{,}60\text{ V}$. Latihan: Jika medan magnetnya statis namun batang bergerak, berapakah nilai $\nabla\times\mathbf{E}$ di kerangka laboratorium? (jawaban: nol, karena $\partial\mathbf{B}/\partial t = 0$; GGL sepenuhnya berasal dari gaya Lorentz magnetik).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus umum dinamika lintasan muatan (cakupan Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan fluks langsung dengan sifat $\nabla\cdot\mathbf{B} = 0$ dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\mathcal{E} = -d\Phi_B/dt$ secara membabi buta pada cakram Faraday tanpa mendefinisikan jalur arus konduktor yang jelas.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Geometri dan Penentuan Medan Listrik Induksi di Dalam Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan hukum Faraday integral untuk menghitung medan listrik $\mathbf{E}(r,t)$ di dalam dan di luar solenoida panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan profil radial medan listrik induksi akibat arus solenoida yang berubah terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Ketika arus dalam solenoida ideal berjari-jari $R$ berubah sehingga $dB/dt \neq 0$, simetri silinder menjamin garis medan listrik induksi berbentuk lingkaran konsentris. Di dalam ($r \lt R$), $E(r) = \frac{r}{2}|dB/dt|$, sedangkan di luar ($r \gt R$)—meskipun $\mathbf{B} = 0$—tetap hadir medan listrik induksi $E(r) = \frac{R^2}{2r}|dB/dt|$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari solenoida $R$ ($\text{m}$); laju perubahan medan $dB/dt$ ($\text{T s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih simpal Amperian melingkar konsentris berjari-jari $r$, evaluasi $\oint \mathbf{E}\cdot d\boldsymbol{\ell} = 2\pi r E(r)$, lalu samakan dengan $-\frac{d}{dt}(B \cdot \pi r_{\text{ef}}^2)$ di mana $r_{\text{ef}} = \min(r, R)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Solenoida berjari-jari $R = 0{,}050\text{ m}$ mengalami kenaikan medan $dB/dt = 2{,}0\text{ T s}^{-1}$. Pada jarak $r = 0{,}10\text{ m}$ di luar solenoida, medan listrik induksi bernilai $E = \frac{(0{,}050)^2}{2(0{,}10)}(2{,}0) = 0{,}025\text{ V m}^{-1}$. Latihan: Hitung $E$ tepat di permukaan $r = R$ (jawaban: $\frac{R}{2}(dB/dt) = 0{,}050\text{ V m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek radiasi gelombang elektromagnetik (pendekatan kuasi-statis $\omega R \ll c$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerapan simetri yang kelak digunakan pada akselerator betatron dan gelombang bidang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa $E = 0$ di luar solenoida hanya karena $B = 0$ di titik tersebut.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Faraday dalam Kerangka Persamaan Maxwell Empat Hukum</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan peran unik Faraday sebagai kopling satu arah pertama antara perubahan medan magnet dan ruang-medan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan keterbatasan Faraday tanpa arus perpindahan Maxwell dalam menghasilkan perambatan gelombang.</p>
  <h4>Poin bahasan</h4><p>Tanpa suku perubahan waktu pada hukum Ampère, hukum Faraday tetap memungkinkan induksi listrik oleh magnet yang berubah, tetapi medan magnet hanya bisa muncul dari arus konduksi $\mathbf{J}$. Dengan kata lain, rantai induksi timbal balik $\mathbf{B}(t) \to \mathbf{E}(t) \to \mathbf{B}(t)$ terputus tanpa perbaikan Maxwell di Bab 11. (Rujukan: Jackson 1999; Maxwell 1865).</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling turunan waktu $-\partial\mathbf{B}/\partial t$ dalam persamaan $\nabla\times\mathbf{E}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel pasangan besaran: $\nabla\cdot\mathbf{E}$ (sumber $\rho$), $\nabla\cdot\mathbf{B}$ (tanpa sumber), $\nabla\times\mathbf{E}$ (sumber $-\partial\mathbf{B}/\partial t$), dan $\nabla\times\mathbf{B}$ (belum lengkap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $\mathbf{B}$ seragam dan bertambah linier terhadap waktu ($d^2B/dt^2 = 0$), $\mathbf{E}$ induksi bersifat konstan terhadap waktu sehingga tidak ada perambatan gelombang sama sekali. Latihan: Turunan orde berapa terhadap waktu yang diperlukan agar $\mathbf{E}$ dan $\mathbf{B}$ dapat saling menyokong sebagai gelombang? (jawaban: minimal turunan orde kedua, sebagaimana dalam persamaan gelombang).</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap gelombang elektromagnetik ditunda ke Bab 16 setelah hukum Ampère–Maxwell lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 8 sekaligus jembatan menuju konsekuensi non-konservatif di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum Faraday sendirian sudah memprediksi keberadaan gelombang cahaya di ruang hampa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hukum Lenz, Medan Listrik Non-Konservatif, dan Konsekuensi Topologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas makna tanda minus pada hukum Faraday melalui hukum Lenz dan kekekalan energi, membuktikan sifat non-konservatif medan listrik induksi, serta membahas paradoks voltmeter di rangkaian induksi.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Purcell & Morin 2013; Zangwill 2013; Jackson 1999.</p>
  <details>
  <summary><h3>A. Hukum Lenz sebagai Konsekuensi Kekekalan Energi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tanda negatif dalam $\mathcal{E} = -d\Phi_B/dt$ mutlak dituntut oleh hukum kekekalan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan arah arus induksi menggunakan hukum Lenz dan membuktikan kontradiksi energi seandainya tandanya positif.</p>
  <h4>Poin bahasan</h4><p>Hukum Lenz menyatakan bahwa arah arus induksi selalu menghasilkan medan magnet induksi yang menentang penyebab perubahan fluks magnetik. Jika tanda Faraday positif, fluks yang meningkat akan memicu arus yang justru memperbesar fluks tersebut secara eksponensial tanpa masukan kerja mekanik—melanggar kekekalan energi (mesin gerak abadi). (Rujukan: Purcell & Morin 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks awal $\Phi_B$; fluks induksi $\Phi_{\text{ind}}$; daya mekanik $P_{\text{mek}} = \mathbf{F}\cdot\mathbf{v}$; daya disipasi Joule $P_R = I^2 R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alur 3 langkah: (1) tentukan arah $\mathbf{B}$ awal, (2) tentukan apakah $\Phi_B$ bertambah atau berkurang, (3) tetapkan arah $\mathbf{B}_{\text{ind}}$ berlawanan dengan perubahan $\Delta\Phi_B$ lalu pakai aturan tangan kanan untuk arah arus $I$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah magnet jatuh melintasi cincin konduktor resistansi $R = 0{,}20\ \Omega$ dengan laju perubahan fluks $d\Phi_B/dt = 0{,}40\text{ Wb s}^{-1}$. Daya disipasi Joule sebesar $P_R = \mathcal{E}^2/R = (0{,}40)^2/0{,}20 = 0{,}80\text{ W}$, yang tepat disuplai oleh kerja gaya pengereman magnetik pada magnet jatuh. Latihan: Jika sebuah kumparan ditarik keluar dari medan magnet ke kanan, ke arah manakah gaya magnetik total bekerja pada kumparan? (jawaban: ke kiri, menentang arah penarikan keluar).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan peredaman arus eddy skala besar pada pengereman kereta listrik tidak dirinci secara rekayasa di sini.</p>
  <h4>Keterkaitan</h4><p>Memperjelas aspek fisis tanda minus yang diperkenalkan secara formal pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira hukum Lenz menyatakan bahwa medan induksi selalu berlawanan arah dengan medan magnet luar (padahal ia menentang <em>perubahan</em> fluks, bukan medan itu sendiri).</p>
  </details>
  <details>
  <summary><h3>B. Runtuhnya Sifat Konservatif Medan Listrik Saat $\partial\mathbf{B}/\partial t \neq 0$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa integral garis medan listrik induksi bergantung pada lintasan sehingga potensial skalar tunggal tak lagi cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membedakan sifat integral garis $\oint \mathbf{E}\cdot d\boldsymbol{\ell}$ pada elektrostatika dan elektrodinamika.</p>
  <h4>Poin bahasan</h4><p>Dalam elektrostatika, $\nabla\times\mathbf{E} = 0$ memastikan $\oint \mathbf{E}\cdot d\boldsymbol{\ell} = 0$ dan $\mathbf{E} = -\nabla V$. Ketika $\partial\mathbf{B}/\partial t \neq 0$, hukum Faraday menghasilkan $\oint \mathbf{E}\cdot d\boldsymbol{\ell} \neq 0$, sehingga kerja yang dilakukan medan listrik pada muatan uji saat mengelilingi satu simpal tertutup bernilai tak nol dan konsep beda potensial tunggal $V_B - V_A$ kehilangan makna unik. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan konservatif ($\nabla\times\mathbf{E} = 0$) vs non-konservatif ($\nabla\times\mathbf{E} \neq 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua lintasan berbeda $P_1$ dan $P_2$ yang menghubungkan simpul $A$ dan $B$ di sekitar inti solenoida: selisih integral garis $\int_{P_1}\mathbf{E}\cdot d\boldsymbol{\ell} - \int_{P_2}\mathbf{E}\cdot d\boldsymbol{\ell}$ tepat sama dengan $-d\Phi_B/dt$ yang dilingkupi simpal $P_1 \cup (-P_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sebuah solenoida berfluks berubah dengan $d\Phi_B/dt = 1{,}5\text{ V}$, dua resistor berbeda $R_1 = 100\ \Omega$ dan $R_2 = 900\ \Omega$ yang dipasang melingkari solenoida membawa arus $I = 1{,}5/1000 = 1{,}5\text{ mA}$. Kedua jalur antara titik yang sama menghasilkan pembacaan tegangan berlawanan arah: $+0{,}15\text{ V}$ dan $-1{,}35\text{ V}$. Latihan: Berapakah selisih aljabar antara kedua pembacaan voltmeter tersebut? (jawaban: $0{,}15 - (-1{,}35) = 1{,}5\text{ V}$, sama persis dengan laju perubahan fluks magnetik).</p>
  <h4>Batas Cakupan</h4><p>Formulasi ulang medan listrik melalui potensial vektor $\mathbf{E} = -\nabla V - \partial\mathbf{A}/\partial t$ diserahkan ke Buku 03.</p>
  <h4>Keterkaitan</h4><p>Mendasari mengapa aturan tegangan Kirchhoff (KVL) harus dimodifikasi ketika ada fluks magnetik berubah.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum KVL statis $\sum \Delta V = 0$ secara langsung pada rangkaian yang melingkupi fluks magnetik berubah terhadap waktu.</p>
  </details>
  <details>
  <summary><h3>C. Paradoks Dua Voltmeter di Sekitar Solenoida</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan paradoks terkenal Walter Lewin tentang dua voltmeter yang membaca angka berbeda saat dihubungkan ke dua titik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan secara kuantitatif mengapa posisi kabel pengukur menentukan hasil bacaan voltmeter di sekitar solenoida berfluks berubah.</p>
  <h4>Poin bahasan</h4><p>Dua voltmeter ideal yang dihubungkan ke simpul identik $A$ dan $B$ di luar solenoida akan menunjukkan pembacaan berbeda (bahkan berlawanan tanda) jika kabel-kabelnya membentuk simpal yang melingkupi inti solenoida secara berbeda. Hal ini terjadi karena voltmeter mengukur $\int \mathbf{E}\cdot d\boldsymbol{\ell}$ sepanjang kabel pengukurnya sendiri, bukan beda potensial abstrak antar-titik. (Rujukan: Zangwill 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpal pengukur $C_1$ dan $C_2$; arus loop $I$; hambatan cabang $R_1, R_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis hukum Faraday untuk masing-masing simpal tertutup yang dibentuk oleh voltmeter ideal (fluks di dalam voltmeter = 0 untuk voltmeter kiri/kanan) agar tanda dan besar pembacaan ($I R_1$ vs $-I R_2$) muncul eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan $R_1 = 200\ \Omega$, $R_2 = 800\ \Omega$, dan $d\Phi_B/dt = 1{,}0\text{ V}$, voltmeter di sisi $R_1$ membaca $0{,}20\text{ V}$ sedangkan voltmeter di sisi $R_2$ membaca $-0{,}80\text{ V}$. Latihan: Apa yang terbaca jika kedua voltmeter diletakkan pada sisi yang persis sama sehingga kabel keduanya tidak mengapit solenoida? (jawaban: keduanya membaca angka identik).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan induktansi diri dan kapasitansi parasitik kabel voltmeter pada frekuensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh pedagogis utama sifat non-konservatif medan Faraday dari Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan voltmeter yang rusak ketika dua alat pengukur pada titik yang sama menghasilkan nilai berbeda di sekitar medan magnet berubah.</p>
  </details>
  <details>
  <summary><h3>D. Ketakberlakuan Hukum Lenz pada Skala Mikroskopik? Analisis Arus Termediasi Medan</h3></summary>
  <p><strong>Catatan:</strong> Mengklarifikasi bahwa hukum Lenz juga berlaku pada konduktor tanpa kontak dan pada cincin superkonduktor sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan hukum Lenz pada cincin superkonduktor untuk menjelaskan efek penjebakan fluks (<em>flux trapping</em>).</p>
  <h4>Poin bahasan</h4><p>Pada cincin superkonduktor ideal dengan resistansi $R = 0$, persamaan rangkaian menjadi $L\,dI/dt = -d\Phi_{\text{ekst}}/dt$, yang langsung terintegrasi menjadi $\Phi_{\text{total}} = \Phi_{\text{ekst}} + L I = \text{konstan}$. Artinya, hukum Lenz bekerja tanpa redaman sehingga fluks total di dalam lubang superkonduktor terkunci tetap selamanya. (Rujukan: Purcell & Morin 2013; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi diri cincin $L$ ($\text{H}$); fluks total terkunci $\Phi_{\text{total}}$ ($\text{Wb}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan integral waktu pada $\mathcal{E} = -d\Phi_{\text{total}}/dt = I R$ dengan menyetel $R = 0$ sehingga $\Delta\Phi_{\text{total}} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah cincin superkonduktor berinduktansi $L = 2{,}0\times 10^{-8}\text{ H}$ berada pada fluks awal nol. Jika medan luar dinaikkan hingga menembus fluks $\Phi_{\text{ekst}} = 4{,}0\times 10^{-6}\text{ Wb}$, arus persisten yang terbentuk sebesar $I = -\Phi_{\text{ekst}}/L = -200\text{ A}$. Latihan: Apakah arus itu akan berhenti saat medan luar ditahan konstan? (jawaban: tidak, karena tidak ada hambatan disipatif $R = 0$).</p>
  <h4>Batas Cakupan</h4><p>Efek Meissner (pengusiran fluks dari badan superkonduktor massal akibat panjang penetrasi London) tidak dirinci lebih jauh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip kekekalan fluks superkonduktor dengan detektor SQUID monopol di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira fluks nol di dalam cincin superkonduktor hanya berlaku sesaat saat medan baru dinyalakan.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Akselerator Betatron dan Rasio Medan 1:2</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Faraday untuk menghitung kondisi orbit melingkar stabil elektron dalam medan magnet berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan syarat betatron $B(R) = \tfrac{1}{2}\bar{B}$ dari keseimbangan gaya sentripetal dan percepatan medan listrik induksi.</p>
  <h4>Poin bahasan</h4><p>Dalam akselerator betatron, medan magnet yang meningkat di daerah pusat menghasilkan medan listrik melingkar $E(R) = \frac{R}{2}\frac{d\bar{B}}{dt}$ yang mempercepat elektron pada orbit tetap berjari-jari $R$. Agar jari-jari orbit elektron tetap konstan meskipun momentumnya bertambah ($p = e B(R) R$), medan magnet di orbit harus bernilai tepat setengah medan rata-rata di dalam orbit ($B(R) = \tfrac{1}{2}\bar{B}$). (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan rata-rata dalam orbit $\bar{B} = \Phi_B / (\pi R^2)$; medan lokal di orbit $B(R)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan laju perubahan momentum dari gaya listrik $dp/dt = e E(R)$ dengan turunan syarat siklotron $dp/dt = e R (dB(R)/dt)$, lalu integrasikan dari $t=0$ dengan asumsi awal nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika betatron memiliki jari-jari orbit $R = 0{,}50\text{ m}$ dan medan rata-rata dalam orbit meningkat sebesar $d\bar{B}/dt = 50\text{ T s}^{-1}$, medan listrik pemercepat di orbit bernilai $E = \frac{0{,}50}{2}(50) = 12{,}5\text{ V m}^{-1}$, menghasilkan kenaikan energi sekitar $2\pi R e E \approx 39{,}3\text{ eV}$ per putaran. Latihan: Mengapa medan seragam murni ($B(R) = \bar{B}$) tidak dapat menjaga elektron di orbit tetap? (jawaban: karena percepatan listrik terlalu lemah dua kali lipat dibanding kenaikan medan lokal yang membengkokkan lintasan).</p>
  <h4>Batas Cakupan</h4><p>Fokus betatron terhadap osilasi radial dan aksial (indeks medan $0 \lt n \lt 1$) dibahas ringkas saja.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi nyata dari sifat non-konservatif $\nabla\times\mathbf{E} \neq 0$ sebelum melangkah ke hukum Ampère di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyangka elektron dipercepat oleh gaya magnetik Lorentz $\mathbf{v}\times\mathbf{B}$ (gaya magnet tidak pernah melakukan kerja).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hukum Ampère Klasik dan Kontradiksi dengan Kekekalan Muatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji hukum Ampère untuk arus tunak beserta bentuk integral dan diferensialnya, lalu memperlihatkan secara tegas kegagalan matematis dan fisisnya pada rangkaian dinamis yang mengandung kapasitor.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Purcell & Morin 2013; Maxwell 1865.</p>
  <details>
  <summary><h3>A. Hukum Ampère Klasik dalam Bentuk Integral dan Diferensial</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hubungan magnetostatik antara sirkulasi medan magnet dan arus listrik terkurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ dari bentuk integral $\oint \mathbf{B}\cdot d\boldsymbol{\ell} = \mu_0 I_{\text{enc}}$ memakai teorema Stokes.</p>
  <h4>Poin bahasan</h4><p>Untuk arus tunak (tidak berubah terhadap waktu), sirkulasi medan magnet di sepanjang simpal tertutup $C$ sebanding dengan arus total yang menembus permukaan $S$ berbatas $C$: $\oint_C \mathbf{B}\cdot d\boldsymbol{\ell} = \mu_0 I_{\text{enc}} = \mu_0 \int_S \mathbf{J}\cdot d\mathbf{A}$. Penerapan teorema Stokes menghasilkan hukum diferensial $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus terkurung $I_{\text{enc}}$ ($\text{A}$); kerapatan arus konduksi $\mathbf{J}$ ($\text{A m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil divergensi pada kedua ruas: $\nabla\cdot(\nabla\times\mathbf{B}) = 0 = \mu_0\nabla\cdot\mathbf{J}$, sehingga hukum Ampère klasik secara implisit menuntut $\nabla\cdot\mathbf{J} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat lurus tak hingga berarus $I = 10\text{ A}$ pada jarak $r = 0{,}050\text{ m}$ menghasilkan medan magnet $B = \frac{\mu_0 I}{2\pi r} = \frac{(1{,}257\times 10^{-6})(10)}{2\pi(0{,}050)} = 4{,}00\times 10^{-5}\text{ T}$ ($40\ \mu\text{T}$). Latihan: Mengapa hukum Ampère klasik tetap akurat bagi arus bolak-balik berfrekuensi sangat rendah pada kawat? (jawaban: karena laju penumpukan muatan $\partial\rho/\partial t$ dan medan listrik berubah di sekitar kawat sangat kecil dibanding arus konduksi).</p>
  <h4>Batas Cakupan</h4><p>Derivasi hukum Biot–Savart penuh dan medan dipol kawat kompleks diserahkan ke rumpun <em>Magnetostatika dan Induksi</em>.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi untuk mengungkap kontradiksi fatal pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum Ampère klasik pada kawat pendek berujung terbuka seolah-olah medannya identik dengan kawat tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Paradoks Kapasitor Keping Sejajar yang Sedang Diisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ketakbergantungan bentuk permukaan $S$ pada hukum Ampère klasik runtuh saat simpal dilingkarkan di sekitar kawat pengisian kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengkontraskan hasil integral $\oint \mathbf{B}\cdot d\boldsymbol{\ell}$ pada permukaan datar $S_1$ dan permukaan menggembung $S_2$.</p>
  <h4>Poin bahasan</h4><p>Tinjau simpal lingkaran $C$ yang mengelilingi kawat pengisi kapasitor keping sejajar. Permukaan datar $S_1$ ditembus kawat berarus $I$ sehingga memberikan $\oint_C \mathbf{B}\cdot d\boldsymbol{\ell} = \mu_0 I$. Namun, permukaan melengkung $S_2$ yang berbatas $C$ sama tetapi menyelip di antara celah keping kapasitor tidak ditembus kawat konduksi sama sekali ($I_{\text{enc}} = 0$), menghasilkan hasil kontradiktif $\oint_C \mathbf{B}\cdot d\boldsymbol{\ell} = 0$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua permukaan $S_1$ (memotong kawat) dan $S_2$ (melewati celah dielektrik) dengan batas bersama $C = \partial S_1 = \partial S_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus terkurung pada kedua permukaan dan soroti fakta bahwa medan magnet sepanjang $C$ bernilai tunggal secara fisis sehingga kontradiksi wajib diselesaikan oleh suku baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika arus pengisian sesaat $I = 2{,}0\text{ A}$, permukaan $S_1$ meramalkan $\oint \mathbf{B}\cdot d\boldsymbol{\ell} = 2{,}51\times 10^{-6}\text{ T m}$, sedangkan permukaan $S_2$ meramalkan $0\text{ T m}$. Latihan: Apakah kedua nilai ini dapat benar secara bersamaan untuk simpal $C$ yang sama? (jawaban: tidak mungkin, karena ruas kiri identik untuk kedua permukaan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung distribusi efek tepi (<em>fringing fields</em>) keping kapasitor hingga penyelesaian Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi penemuan arus perpindahan Maxwell di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus elektron melompat menembus ruang hampa di antara keping kapasitor untuk menyamakan nilai $I_{\text{enc}}$.</p>
  </details>
  <details>
  <summary><h3>C. Uji Konsistensi Divergensi: Benturan $\nabla\cdot(\nabla\times\mathbf{B}) = 0$ dengan Kontinuitas Muatan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara matematis bahwa $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ mustahil berlaku untuk sembarang arus berubah waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan pertentangan antara identitas vektor curl-divergensi dan persamaan kontinuitas muatan $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$.</p>
  <h4>Poin bahasan</h4><p>Di dalam kalkulus vektor, divergensi dari curl sembarang medan vektor selalu nol: $\nabla\cdot(\nabla\times\mathbf{B}) = 0$. Jika hukum Ampère klasik $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ diterapkan pada sistem yang muatannya sedang berubah ($\partial\rho/\partial t \neq 0$), kita dipaksa memperoleh $\nabla\cdot\mathbf{J} = 0$, yang secara langsung melanggar hukum kekekalan muatan lokal $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t$. (Rujukan: Jackson 1999; Maxwell 1865).</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas vektor $\nabla\cdot(\nabla\times\mathbf{B}) \equiv 0$; persamaan kontinuitas $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan hukum Gauss $\rho = \varepsilon_0\nabla\cdot\mathbf{E}$ ke dalam persamaan kontinuitas sehingga muncul $\nabla\cdot\left(\mathbf{J} + \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\right) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di permukaan keping kapasitor berluas $A = 0{,}010\text{ m}^2$ dengan arus pengisian $I = 0{,}50\text{ A}$, laju perubahan rapat muatan permukaan adalah $d\sigma/dt = I/A = 50\text{ C m}^{-2}\text{ s}^{-1}$. Laju ini memicu perubahan medan listrik $dE/dt = (1/\varepsilon_0)(d\sigma/dt) \approx 5{,}65\times 10^{12}\text{ V m}^{-1}\text{ s}^{-1}$. Latihan: Hitung perkalian $\varepsilon_0\,dE/dt$ (jawaban: tepat $50\text{ A m}^{-2} = J$, sama dengan kerapatan arus konduksi kawat).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam pembuktian persamaan kontinuitas sebagai hukum mandiri disajikan kembali secara sistemik pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan derivasi formal arus perpindahan Maxwell pada Bab 11 Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengira kontradiksi ini hanya masalah teknis pada kapasitor dan tidak terjadi pada sistem antena atau bola bermuatan yang sedang meluruh.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Kualitatif Medan Magnet di Sekitar Muatan Titik yang Meluruh</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji kontinuitas pada bola konduktor yang bermuatan dan memancarkan arus keluar secara radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan bahwa arus radial simetris bola membutuhkan arus perpindahan agar $\mathbf{B} = 0$ tetap konsisten.</p>
  <h4>Poin bahasan</h4><p>Jika sebuah bola kecil melepaskan muatan ke sekeliling melalui arus radial simetris $\mathbf{J}(r,t)$, hukum Ampère klasik memaksa $\oint \mathbf{B}\cdot d\boldsymbol{\ell} \neq 0$ pada simpal lingkaran di sekeliling salah satu belahan bola—padahal menurut simetri bola penuh tidak boleh ada arah sirkulasi magnetik istimewa sehingga wajib $\mathbf{B} = 0$. Arus perpindahan Maxwell tepat membatalkan kontribusi $\mathbf{J}$ sehingga $\mathbf{J} + \mathbf{J}_d = 0$. (Rujukan: Purcell & Morin 2013; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan arus radial $\mathbf{J} = -\frac{1}{4\pi r^2}\frac{dQ}{dt}\hat{\mathbf{r}}$; arus perpindahan radial $\mathbf{J}_d = \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa $\varepsilon_0\frac{\partial}{\partial t}\left(\frac{Q(t)}{4\pi\varepsilon_0 r^2}\hat{\mathbf{r}}\right) = +\frac{1}{4\pi r^2}\frac{dQ}{dt}\hat{\mathbf{r}} = -\mathbf{J}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk bola kehilangan muatan pada laju $dQ/dt = -4\pi\times 10^{-3}\text{ C s}^{-1}$, pada jarak $r = 1{,}0\text{ m}$ terdapat kerapatan arus keluar $J = +1{,}0\times 10^{-3}\text{ A m}^{-2}$ dan arus perpindahan masuk $J_d = -1{,}0\times 10^{-3}\text{ A m}^{-2}$ sehingga jumlah keduanya tepat nol. Latihan: Berapakah besar medan magnet total di seluruh ruang di luar bola tersebut? (jawaban: tepat nol di setiap titik).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan radiasi elektromagnetik karena sistem diasumsikan memiliki simetri bola sempurna tanpa momen dipol berubah.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti independen kedua bagi suku koreksi Maxwell sebelum masuk Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa arus perpindahan hanya muncul di antara pelat kapasitor dan tidak ada di ruang terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Rezim Kuasi-Statis Magnetik (MQS)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas frekuensi dan skala panjang di mana hukum Ampère klasik masih sah digunakan sebagai hampiran teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung angka tak berdimensi $\omega L / c$ untuk menilai kapan arus perpindahan dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Suku arus perpindahan dapat diabaikan relatif terhadap arus konduksi dalam konduktor selama $\varepsilon\omega \ll \sigma$ dan ukuran sistem $L$ jauh lebih kecil daripada panjang gelombang $\lambda = 2\pi c/\omega$. Pada tembaga ($\sigma \approx 5{,}8\times 10^7\text{ S m}^{-1}$), syarat $\varepsilon_0\omega \ll \sigma$ tetap berlaku bahkan hingga frekuensi optik inframerah. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas listrik $\sigma$ ($\text{S m}^{-1}$); frekuensi sudut $\omega$ ($\text{rad s}^{-1}$); parameter kuasi-statis $\varepsilon_0\omega/\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio $|\mathbf{J}_d|/|\mathbf{J}_c| = \varepsilon_0\omega/\sigma$ menggunakan hukum Ohm lokal $\mathbf{J}_c = \sigma\mathbf{E}$ untuk medan harmonik $\mathbf{E} \propto e^{-i\omega t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kabel tembaga pada frekuensi radio $f = 100\text{ MHz}$ ($\omega = 6{,}28\times 10^8\text{ rad s}^{-1}$), rasio arus perpindahan terhadap arus konduksi hanya $\frac{(8{,}85\times 10^{-12})(6{,}28\times 10^8)}{5{,}8\times 10^7} \approx 9{,}6\times 10^{-11}$. Latihan: Pada frekuensi berapa arus perpindahan dalam air laut ($\sigma \approx 4{,}0\text{ S m}^{-1}$, $\varepsilon_r \approx 80$) setara besarnya dengan arus konduksi? (jawaban: $f = \sigma/(2\pi\varepsilon_r\varepsilon_0) \approx 9{,}0\times 10^8\text{ Hz} = 900\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dispersi frekuensi konduktivitas $\sigma(\omega)$ model Drude secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan arus konduksi vs arus perpindahan pada frekuensi tinggi di Bab 11 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus perpindahan selalu kecil di ruang hampa pada frekuensi tinggi (di vakum $\sigma = 0$, sehingga seluruh arus adalah arus perpindahan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Arus Perpindahan Maxwell dan Hukum Ampère–Maxwell</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan inti konseptual buku yang menyajikan koreksi monumental Maxwell pada hukum Ampère, melengkapi keempat persamaan Maxwell secara utuh, dan memverifikasi konsekuensinya pada kapasitor serta frekuensi tinggi.</p>
<p><strong>Rujukan bab:</strong> Maxwell 1865; Griffiths 2023; Jackson 1999; Zangwill 2013; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Penurunan Arus Perpindahan Maxwell $\mathbf{J}_d = \varepsilon_0\,\partial\mathbf{E}/\partial t$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan suku tambahan Maxwell secara aljabar dari hukum Gauss dan persamaan kontinuitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan bentuk diferensial lengkap $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$ secara mandiri.</p>
  <h4>Poin bahasan</h4><p>Dengan menggabungkan $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t$ dan $\rho = \varepsilon_0\nabla\cdot\mathbf{E}$, diperoleh $\nabla\cdot\left(\mathbf{J} + \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}\right) = 0$. Maxwell mengusulkan penambahan suku kerapatan arus perpindahan $\mathbf{J}_d = \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$ ke hukum Ampère sehingga menjadi $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$. (Rujukan: Maxwell 1865; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan arus perpindahan $\mathbf{J}_d = \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$ ($\text{A m}^{-2}$); arus perpindahan $I_d = \varepsilon_0\frac{d\Phi_E}{dt}$ ($\text{A}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil divergensi pada hukum Ampère–Maxwell untuk memverifikasi secara langsung bahwa kedua ruas konsisten dengan kekekalan muatan lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam ruang hampa dengan medan listrik yang berubah pada laju $\partial E/\partial t = 1{,}0\times 10^{12}\text{ V m}^{-1}\text{ s}^{-1}$, kerapatan arus perpindahan bernilai $J_d = (8{,}854\times 10^{-12})(1{,}0\times 10^{12}) = 8{,}854\text{ A m}^{-2}$. Latihan: Tunjukkan bahwa satuan SI $\mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$ identik dengan satuan $\nabla\times\mathbf{B}$ (jawaban: $(\text{s}^2\text{ m}^{-2})(\text{V m}^{-1}\text{ s}^{-1}) = \text{V s m}^{-3} = \text{T m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas alasan historis model elastis eter Maxwell yang memotivasi istilah <em>displacement current</em> secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan kontradiksi yang dibangun pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus perpindahan adalah aliran muatan fisik yang bergerak melewati ruang hampa (tidak ada partikel pembawa muatan di vakum).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Integral Hukum Ampère–Maxwell dan Penyelesaian Paradoks Kapasitor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teorema Stokes terbalik untuk memperoleh bentuk integral dan membuktikan konsistensi permukaan $S_1$ dan $S_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung arus perpindahan $I_d$ di antara keping kapasitor dan membuktikan nilainya sama persis dengan arus konduksi $I$.</p>
  <h4>Poin bahasan</h4><p>Bentuk integral hukum Ampère–Maxwell adalah $\oint_C \mathbf{B}\cdot d\boldsymbol{\ell} = \mu_0 I_{\text{enc}} + \mu_0\varepsilon_0\frac{d\Phi_E}{dt}$. Untuk kapasitor keping sejajar, permukaan datar $S_1$ memberi kontribusi $\mu_0 I + 0$, sedangkan permukaan menggembung $S_2$ melalui celah dielektrik memberi kontribusi $0 + \mu_0\varepsilon_0\frac{d(EA)}{dt} = \mu_0\frac{dQ}{dt} = \mu_0 I$. Keduanya identik tanpa kontradiksi. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks listrik $\Phi_E = \int_S \mathbf{E}\cdot d\mathbf{A}$ ($\text{V m}$ atau $\text{N m}^2\text{ C}^{-1}$); konstanta $\mu_0\varepsilon_0 = 1/c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kapasitor berjari-jari $R$ dan jarak pisah $d \ll R$, evaluasi $\Phi_E(r) = E \pi r^2$ di dalam celah ($r \lt R$) sehingga $I_d(r) = I (r/R)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitor bundar berjari-jari $R = 0{,}050\text{ m}$ diisi arus $I = 3{,}0\text{ A}$. Pada jarak $r = 0{,}025\text{ m}$ dari pusat di antara keping, arus perpindahan terkurung $I_d(r) = 3{,}0(0{,}5)^2 = 0{,}75\text{ A}$, sehingga medan magnetik induksi bernilai $B = \frac{\mu_0 I_d(r)}{2\pi r} = 6{,}0\times 10^{-6}\text{ T}$. Latihan: Hitung medan magnetik tepat di tepi keping $r = R$ (jawaban: $\frac{\mu_0 I}{2\pi R} = 1{,}2\times 10^{-5}\text{ T}$, sama dengan medan kawat pengisinya).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan radiasi gelombang keluar dari tepi kapasitor pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan geometri simetris kapasitor bundar di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan magnet di dalam celah kapasitor adalah nol hanya karena tidak ada kawat konduktor di dalamnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Hukum Ampère–Maxwell Menjadi Simetris dengan Hukum Faraday</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara struktural pasangan persamaan curl $\nabla\times\mathbf{E}$ dan $\nabla\times\mathbf{B}$ di vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan mekanisme saling membangkitkan antara medan listrik dan medan magnet yang berubah waktu di ruang hampa.</p>
  <h4>Poin bahasan</h4><p>Di ruang hampa ($\rho = 0, \mathbf{J} = 0$), pasangan persamaan curl menjadi $\nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$ dan $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$. Medan magnet yang berubah membangkitkan medan listrik melingkar, dan medan listrik yang berubah membangkitkan medan magnet melingkar—inilah mekanisme mandiri gelombang elektromagnetik. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kopling $-1$ pada Faraday dan $+\mu_0\varepsilon_0 = +1/c^2$ pada Ampère–Maxwell.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanda yang berlawanan (minus vs plus): tanda berlawanan inilah yang menjamin solusi gelombang merambat (persamaan gelombang hiperbolik), bukan peluruhan/pertumbuhan eksponensial (eliptik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika kedua persamaan sama-sama bertanda positif, eliminasi $\mathbf{B}$ akan menghasilkan $\nabla^2\mathbf{E} + \mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2} = 0$ (persamaan Laplace 4D yang tak memiliki solusi gelombang merambat bebas). Latihan: Sebutkan satu perbedaan mendasar antara faktor kopling kedua persamaan tersebut dalam satuan SI (jawaban: faktor $\mu_0\varepsilon_0 = 1/c^2$ muncul di hukum Ampère–Maxwell untuk menyamakan dimensi).</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap persamaan gelombang 3D dilakukan pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung keseluruhan Bab 8–11 dengan tujuan puncak buku di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus perpindahan $\mathbf{J}_d$ memiliki peran kausal penuh seperti sumber tunggal; dalam relativitas, baik $\mathbf{E}$ maupun $\mathbf{B}$ berasal dari sumber muatan/arus teretardasi.</p>
  </details>
  <details>
  <summary><h3>D. Arus Konduksi versus Arus Perpindahan dalam Kapasitor Berfrekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil radial medan magnetik kapasitor pelat sejajar saat frekuensi meningkat hingga efek tunda muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan batasan pendekatan kuasi-statis medan seragam $E(r,t) \approx E_0(t)$ pada kapasitor ketika $R \sim \lambda/4$.</p>
  <h4>Poin bahasan</h4><p>Pada frekuensi rendah ($\omega R \ll c$), $E(r)$ hampir seragam sehingga $B(r) \propto r$. Ketika frekuensi meningkat mendekati resonansi rongga ($\omega R \sim c$), medan magnet $B(r)$ yang berubah justru menginduksi kembali medan listrik radial-aksial melalui hukum Faraday sehingga $E(r,t)$ mengikuti fungsi Bessel $J_0(kr)$ dan tidak lagi seragam. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan gelombang $k = \omega/c$; fungsi Bessel orde nol $J_0(kr)$ dan orde satu $J_1(kr)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan hukum Faraday pada simpal persegi panjang vertikal di dalam celah kapasitor untuk memperoleh $\partial E_z/\partial r = \partial B_\phi/\partial t$, lalu gabungkan dengan hukum Ampère–Maxwell.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kapasitor berjari-jari $R = 0{,}050\text{ m}$ pada frekuensi $f = 100\text{ MHz}$, parameter $kR = \frac{2\pi(10^8)(0{,}050)}{3\times 10^8} \approx 0{,}105$. Koreksi orde kedua pada keseragaman medan listrik sebesar $(kR)^2/4 \approx 0{,}27\%$. Latihan: Pada frekuensi berapa koreksi tersebut mencapai $10\%$? (jawaban: $(kR)^2/4 = 0{,}10 \Rightarrow kR \approx 0{,}632 \Rightarrow f \approx 603\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mode resonansi TM/TE pandu gelombang penuh.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan transisi mulus dari rangkaian kapasitor biasa menuju rongga gelombang mikro.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus statis $C = \varepsilon_0 A/d$ tanpa koreksi ketika ukuran pelat sudah mendekati seperempat panjang gelombang sinyal.</p>
  </details>
  <details>
  <summary><h3>E. Arus Perpindahan dan Bukti Eksperimental Langsungnya</h3></summary>
  <p><strong>Catatan:</strong> Meninjau eksperimen pengukuran medan magnetik di sekitar kapasitor pelat sejajar (seperti percobaan Bartlett–Corle 1985).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan tantangan eksperimental memisahkan medan magnet arus perpindahan dari medan magnet kawat pengisi.</p>
  <h4>Poin bahasan</h4><p>Meskipun bukti tak langsung terbesar arus perpindahan adalah keberadaan cahaya dan gelombang radio (Hertz 1888), pengukuran langsung medan magnet di antara keping kapasitor yang sedang diisi akhirnya dikonfirmasi presisi oleh Bartlett & Corle (1985) memakai magnetometer SQUID di dalam pelindung superkonduktor. Hasilnya sesuai prediksi $\mathbf{J}_d = \varepsilon_0\partial\mathbf{E}/\partial t$ hingga galat sekitar beberapa persen. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Magnetometer SQUID; perbandingan teori $B(r)$ vs kawat konduksi ekivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang simpal geometris tipis yang meniadakan medan magnet dari arus permukaan pelat sehingga hanya sinyal $I_d$ di celah yang terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada kapasitor laboratorium dengan $I_{\text{rms}} = 1{,}0\text{ mA}$ dan $r = 0{,}020\text{ m}$ (dengan $r/R = 0{,}5$), medan magnet arus perpindahan yang harus terdeteksi sangat kecil: $B = \frac{\mu_0 I_d}{2\pi r} = 2{,}5\times 10^{-9}\text{ T}$ ($2{,}5\text{ nT}$). Latihan: Mengapa pengujian Hertz (1888) lebih dulu dianggap sebagai konfirmasi kuat persamaan Maxwell? (jawaban: karena gelombang radio merambat di ruang hampa pada kelajuan $c$ dan menunjukkan polarisasi/interferensi tepat seperti prediksi Maxwell).</p>
  <h4>Batas Cakupan</h4><p>Rincian desain mekanik cryostat eksperimen Bartlett–Corle tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup pembuktian eksperimental sebelum latihan geometri simetris di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus perpindahan hanyalah trik aljabar abstrak yang tak pernah bisa diukur medan magnetiknya secara langsung.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Empat Hukum Maxwell di Vakum dalam Satu Tabel Utuh</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun keempat persamaan dalam bentuk integral dan diferensial beserta arti fisisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan keempat persamaan Maxwell di ruang hampa beserta satuan dan makna fisik masing-masing tanpa membuka catatan.</p>
  <h4>Poin bahasan</h4><p>Setelah arus perpindahan ditambahkan, keempat persamaan Maxwell mikroskopik di ruang hampa lengkap: (1) $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, (2) $\nabla\cdot\mathbf{B} = 0$, (3) $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$, dan (4) $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\partial\mathbf{E}/\partial t$. Keempatnya mencakup seluruh dinamika medan elektromagnetik klasik ketika digabungkan dengan hukum gaya Lorentz. (Rujukan: Maxwell 1865; Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua persamaan divergensi (sumber/kendala) dan dua persamaan curl (dinamika/evolusi waktu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konsistensi dimensi tiap persamaan dan buktikan bahwa keduanya melestarikan muatan secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung jumlah derajat kebebasan independen: terdapat $6$ komponen medan ($E_x, E_y, E_z, B_x, B_y, B_z$) dan $6$ persamaan evolusi waktu (dua persamaan curl vektor). Dua persamaan divergensi berperan sebagai syarat awal yang terpelihara selamanya oleh persamaan curl. Latihan: Jika $\nabla\cdot\mathbf{B} = 0$ dipenuhi pada $t = 0$, apakah $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ menjamin ia tetap nol untuk semua $t \gt 0$? (jawaban: ya, karena $\frac{\partial}{\partial t}(\nabla\cdot\mathbf{B}) = -\nabla\cdot(\nabla\times\mathbf{E}) = 0$).</p>
  <h4>Batas Cakupan</h4><p>Formulasi dalam medium material ($\mathbf{D}$ dan $\mathbf{H}$) ditunda ke Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak sintesis paruh pertama buku dan modal langsung menuju aplikasi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira keempat persamaan Maxwell sudah cukup menjelaskan lintasan mekanik partikel tanpa menambahkan hukum gaya Lorentz $\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Hukum Ampère–Maxwell pada Geometri Simetris</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan sistematis hukum Ampère–Maxwell integral pada lima geometri simetris klasik (kawat lurus, solenoida ideal, toroida, lembaran arus, dan kapasitor bundar) untuk menguasai pemodelan medan magnet.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Purcell & Morin 2013; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Kawat Lurus Silinder Panjang Berarus Seragam dan Tak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menentukan profil medan magnet di dalam ($r \lt R$) dan di luar ($r \gt R$) kawat silinder panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung $\mathbf{B}(r)$ untuk kerapatan arus seragam maupun fungsi radial $J(r)$ dengan memilih simpal Amperian melingkar.</p>
  <h4>Poin bahasan</h4><p>Oleh simetri silinder translasional dan rotasional, garis medan magnet membentuk lingkaran konsentris berpusat pada sumbu kawat. Untuk arus seragam $I$ pada kawat berjari-jari $R$, diperoleh $B(r) = \frac{\mu_0 I r}{2\pi R^2}$ di dalam ($r \lt R$) dan $B(r) = \frac{\mu_0 I}{2\pi r}$ di luar ($r \gt R$). (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Simpal Amperian lingkaran radius $r$; arus terkurung $I_{\text{enc}}(r) = \int_0^r J(r') 2\pi r'\,dr'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kontinuitas $B(r)$ di batas $r = R$ serta perilaku limit $r \to 0$ dan $r \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat silinder berjari-jari $R = 2{,}0\text{ mm}$ dialiri arus tak seragam $J(r) = J_0 (r/R)$ dengan arus total $I = 12\text{ A}$. Integrasi $I = \int_0^R J_0 (r/R) 2\pi r\,dr = \tfrac{2}{3}\pi R^2 J_0$ memberi $I_{\text{enc}}(r) = I (r/R)^3$, sehingga di dalam kawat $B(r) = \frac{\mu_0 I r^2}{2\pi R^3}$. Pada $r = 1{,}0\text{ mm}$, $B = 3{,}0\times 10^{-4}\text{ T}$. Latihan: Pada nilai $r$ berapakah $B$ mencapai maksimum untuk profil arus seragam? (jawaban: tepat di permukaan $r = R$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek kulit (<em>skin effect</em>) pada frekuensi AC tinggi dibahas ringkas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola dasar pemilihan simpal Amperian bagi Subbab B–E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\oint \mathbf{B}\cdot d\boldsymbol{\ell} = 2\pi r B$ pada kawat berpenampang persegi yang tidak memiliki simetri putar silinder.</p>
  </details>
  <details>
  <summary><h3>B. Solenoida Ideal Tak Hingga dan Batas Hampiran Solenoida Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan simpal persegi panjang untuk memperoleh medan seragam $B = \mu_0 n I$ di dalam solenoida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan medan di luar solenoida ideal bernilai nol dan medan di dalam tidak bergantung pada posisi radial maupun ukuran penampang.</p>
  <h4>Poin bahasan</h4><p>Pada solenoida ideal dengan kerapatan lilitan $n = N/L$, simetri translasional sejajar sumbu memastikan $\mathbf{B}$ aksial dan menghilang di luar. Simpal persegi panjang yang menembus satu sisi dinding sepanjang $\ell$ melingkupi arus $I_{\text{enc}} = n I \ell$, sehingga menghasilkan $B = \mu_0 n I$ seragam di dalam. (Rujukan: Purcell & Morin 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan lilitan $n = N/L$ ($\text{m}^{-1}$); panjang sisi simpal $\ell$ ($\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keempat sisi simpal persegi panjang: dua sisi radial saling meniadakan (atau tegak lurus $\mathbf{B}$), sisi luar nol, sehingga hanya tersisa sisi dalam $B\ell = \mu_0 n I\ell$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Solenoida panjang $L = 0{,}50\text{ m}$ dengan $N = 1000$ lilitan ($n = 2000\text{ m}^{-1}$) dialiri arus $I = 2{,}5\text{ A}$. Medan di tengah solenoida adalah $B = (1{,}257\times 10^{-6})(2000)(2{,}5) = 6{,}28\times 10^{-3}\text{ T}$ ($6{,}28\text{ mT}$). Latihan: Berapakah medan magnetik tepat di salah satu ujung tengah solenoida sangat panjang? (jawaban: setengah dari nilai tengahnya, yakni $3{,}14\text{ mT}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil medan ujung secara eksak dengan integral Biot–Savart.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan geometri dasar yang dipakai pada solenoida berfluks berubah di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus $B = \mu_0 n I$ tetap berlaku eksak pada kumparan pendek yang panjangnya sebanding dengan diameternya.</p>
  </details>
  <details>
  <summary><h3>C. Toroida Ideal dan Peluruhan Medan $1/r$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung medan magnet yang terkurung sepenuhnya di dalam inti toroida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menunjukkan bahwa medan toroida tidak seragam secara radial ($B \propto 1/r$) dan bernilai nol di luar maupun di lubang pusat.</p>
  <h4>Poin bahasan</h4><p>Pada toroida berjumlah lilitan total $N$, simetri putar terhadap sumbu pusat memastikan medan $\mathbf{B}$ melingkar di sepanjang lingkaran konsentris berjari-jari $r$. Di dalam rongga inti ($a \lt r \lt b$), simpal melingkupi arus $N I$ sehingga $B(r) = \frac{\mu_0 N I}{2\pi r}$. Di lubang tengah ($r \lt a$) maupun di luar ($r \gt b$), arus bersih terkurung adalah nol sehingga $B = 0$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari dalam $a$ dan luar $b$ ($\text{m}$); jumlah lilitan total $N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa limit toroida berpenampang tipis ($b - a \ll a$): $B(r) \approx \frac{\mu_0 N I}{2\pi a} = \mu_0 n I$, pulih kembali ke rumus solenoida lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Toroida dengan $N = 600$ lilitan, $a = 0{,}10\text{ m}$, $b = 0{,}14\text{ m}$, dan arus $I = 1{,}5\text{ A}$ memiliki medan maksimum di sisi dalam $B(a) = \frac{(1{,}257\times 10^{-6})(600)(1{,}5)}{2\pi(0{,}10)} = 1{,}80\times 10^{-3}\text{ T}$ dan minimum di sisi luar $B(b) = 1{,}29\times 10^{-3}\text{ T}$. Latihan: Hitung selisih relatif antara medan di sisi dalam dan sisi luar terhadap nilai rata-rata (jawaban: sekitar $33\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan sedikit komponen medan aksial akibat kemiringan spiral kawat satu lilitan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bagaimana geometri melingkar digunakan pada desain kurungan plasma tokamak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan magnet di dalam rongga toroida bernilai seragam sama persis seperti di dalam solenoida ideal.</p>
  </details>
  <details>
  <summary><h3>D. Lembaran Arus Datar Tak Hingga dan Lompatan Tangensial $\mathbf{B}$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung medan magnet seragam di kedua sisi lembaran arus permukaan $\mathbf{K}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\mathbf{B} = \pm\frac{\mu_0}{2}\mathbf{K}\times\hat{\mathbf{n}}$ dan mengaitkannya dengan syarat batas magnetik.</p>
  <h4>Poin bahasan</h4><p>Lembaran arus datar tak hingga pada bidang $xy$ dengan rapat arus permukaan $\mathbf{K} = K\hat{\mathbf{x}}$ membangkitkan medan magnet seragam berlawanan arah di atas dan di bawah lembaran. Simpal persegi panjang yang memotong lembaran memberi $2B\ell = \mu_0 K\ell$, sehingga $B = \frac{\mu_0 K}{2}$ dengan arah $\mathbf{B} = +\frac{\mu_0 K}{2}\hat{\mathbf{y}}$ di bawah ($z \lt 0$) dan $-\frac{\mu_0 K}{2}\hat{\mathbf{y}}$ di atas ($z \gt 0$). (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan arus permukaan $\mathbf{K}$ ($\text{A m}^{-1}$); lompatan medan $\Delta B_\parallel = \mu_0 K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi arah dengan aturan tangan kanan dan catat bahwa komponen normal $\mathbf{B}$ kontinu sedangkan komponen tangensial melompat sebesar $\mu_0 K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pelat konduktor lebar yang dialiri arus permukaan $K = 400\text{ A m}^{-1}$ menghasilkan medan di atas/bawah sebesar $B = \frac{(1{,}257\times 10^{-6})(400)}{2} = 2{,}51\times 10^{-4}\text{ T}$. Latihan: Berapakah medan magnet di antara dua lembaran arus sejajar yang mengalirkan $+\mathbf{K}$ dan $-\mathbf{K}$? (jawaban: saling menguatkan menjadi $\mu_0 K$, sedangkan di luar keduanya saling meniadakan menjadi nol).</p>
  <h4>Batas Cakupan</h4><p>Ketebalan pelat konduktor diasumsikan sangat tipis dibanding jarak titik pengamatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan langsung syarat batas antarmuka medan magnetik di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis kerapatan arus permukaan $\mathbf{K}$ dengan satuan $\text{A m}^{-2}$ dan salah mengalikan dengan luas, bukan panjang.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitor Pelat Bundar dan Matriks Pemilihan Simetri</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penggunaan hukum Ampère–Maxwell pada kapasitor bundar berarus perpindahan serta panduan memilih metode hitung medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun kriteria keputusan kapan hukum Ampère–Maxwell integral dapat dipakai dan kapan metode lain (potensial/Biot–Savart/numerik) diperlukan.</p>
  <h4>Poin bahasan</h4><p>Hukum Ampère–Maxwell integral efektif secara analitik hanya jika ada simpal tertutup di mana $\mathbf{B}$ (atau $\mathbf{E}$ pada Faraday) bernilai konstan atau nol di sepanjang setiap segmennya. Untuk kapasitor bundar berjari-jari $R$ dalam hampiran kuasi-statis, diperoleh $B(r) = \frac{\mu_0 I r}{2\pi R^2}$ di dalam ($r \lt R$) dan $B(r) = \frac{\mu_0 I}{2\pi r}$ di luar ($r \gt R$). (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkuman simetri: silinder (kawat/kabel koaksial/kapasitor bundar), planar (lembaran arus), aksial (solenoida/toroida).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar periksa sebelum menulis integral: (1) identifikasi arah $\mathbf{B}$ dari simetri, (2) pilih simpal sesuai arah $\mathbf{B}$, (3) tentukan apakah $I_{\text{enc}}$ berasal dari $\mathbf{J}$, $\mathbf{J}_d$, atau keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam kabel koaksial dengan jari-jari dalam $a$, jari-jari luar $b$, dan arus $+I$ di tengah serta $-I$ di selubung, $B(r) = \frac{\mu_0 I}{2\pi r}$ untuk $a \lt r \lt b$ dan $B = 0$ untuk $r \gt b$. Latihan: Dapatkah simpal Amperian sederhana menghitung medan di sumbu sepotong kawat lurus pendek? (jawaban: tidak, karena tidak ada simetri translasional penuh sehingga $\mathbf{B}$ tidak seragam di sepanjang simpal).</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian masalah tanpa simetri (metode potensial vektor/numerik) diserahkan ke Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menutup paruh aplikasi vakum/simetri dan mengantar menuju hukum kekekalan muatan lokal Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggunaan hukum Ampère integral pada cincin arus berhingga atau kumparan tunggal yang tidak memiliki simetri cukup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kekekalan Muatan Lokal dan Persamaan Kontinuitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji persamaan kontinuitas sebagai konsekuensi matematis langsung dari hukum Gauss dan hukum Ampère–Maxwell, membedakannya dari kekekalan global, dan menerapkannya pada waktu relaksasi muatan konduktor.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Zangwill 2013; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Kekekalan Global versus Kekekalan Muatan Lokal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pernyataan bahwa muatan total alam semesta tetap dari persyaratan bahwa muatan tidak boleh menghilang di satu titik dan muncul seketika di titik lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$ dari neraca fluks arus pada volume kontrol $V$.</p>
  <h4>Poin bahasan</h4><p>Kekekalan muatan global hanya menyatakan $dQ_{\text{tot}}/dt = 0$, sedangkan kekekalan lokal menuntut perubahan muatan di dalam setiap volume kontrol $V$ semata-mata disebabkan oleh arus yang melintasi batas permukaannya $\partial V$: $\frac{d}{dt}\int_V \rho\,d\tau = -\oint_{\partial V} \mathbf{J}\cdot d\mathbf{A}$. Penerapan teorema divergensi memberikan $\frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf{J} = 0$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan dalam volume kontrol $Q_V(t) = \int_V \rho\,d\tau$ ($\text{C}$); fluks arus keluar $\oint \mathbf{J}\cdot d\mathbf{A}$ ($\text{A}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik normal $\hat{\mathbf{n}}$ mengarah keluar volume $V$: tanda minus menjamin arus keluar ($\mathbf{J}\cdot\hat{\mathbf{n}} \gt 0$) menurunkan muatan di dalam ($\partial\rho/\partial t \lt 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika sebuah bola berjari-jari $R = 0{,}20\text{ m}$ dilalui arus keluar seragam $J = 0{,}50\text{ A m}^{-2}$ di permukaannya, laju penurunan muatan di dalam bola adalah $dQ/dt = -4\pi R^2 J = -4\pi(0{,}04)(0{,}50) = -0{,}251\text{ C s}^{-1}$. Latihan: Mengapa kekekalan lokal jauh lebih kuat daripada kekekalan global dalam relativitas? (jawaban: karena teleportasi muatan dari Bumi ke Bulan seketika melestarikan muatan global tetapi melanggar relativitas khusus dan kekekalan lokal).</p>
  <h4>Batas Cakupan</h4><p>Konservasi muatan dalam mekanika kuantum relativistik (simetri gauge $U(1)$ / teorema Noether) hanya disinggung sebagai catatan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam landasan dari Bab 10 Subbab C ke dalam hukum fisika mandiri.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda dalam persamaan kontinuitas adalah $\partial\rho/\partial t - \nabla\cdot\mathbf{J} = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Ulang Persamaan Kontinuitas dari Persamaan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa kekekalan muatan sudah teranyam langsung di dalam sistem persamaan Maxwell lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\partial\rho/\partial t + \nabla\cdot\mathbf{J} = 0$ hanya dalam dua langkah aljabar dari hukum Gauss dan Ampère–Maxwell.</p>
  <h4>Poin bahasan</h4><p>Ambil divergensi pada hukum Ampère–Maxwell: $\nabla\cdot(\nabla\times\mathbf{B}) = \mu_0\nabla\cdot\mathbf{J} + \mu_0\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})$. Karena ruas kiri identik nol dan $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, langsung diperoleh $\nabla\cdot\mathbf{J} + \frac{\partial\rho}{\partial t} = 0$. (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kompatibilitas diferensial; identitas vektor $\nabla\cdot(\nabla\times\mathbf{B}) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat bahwa penurunan ini tidak memerlukan sifat material apa pun maupun bentuk gaya Lorentz, sehingga bersifat universal di seluruh ruang-waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika diketahui kerapatan muatan osilasi $\rho(x,t) = \rho_0\cos(kx)\cos(\omega t)$, maka $\partial\rho/\partial t = -\omega\rho_0\cos(kx)\sin(\omega t)$. Integrasi $\partial J_x/\partial x = -\partial\rho/\partial t$ menghasilkan arus satu dimensi $J_x(x,t) = \frac{\omega\rho_0}{k}\sin(kx)\sin(\omega t)$. Latihan: Hitung nilai $J_x$ pada titik simpul $kx = \pi/2$ saat $\omega t = \pi/2$ (jawaban: maksimum sebesar $\omega\rho_0/k$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke notasi kovarian empat vektor $\partial_\mu J^\mu = 0$ secara lengkap (dibahas singkat di Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi internal keempat hukum Maxwell yang telah disusun hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan kontinuitas adalah hukum kelima yang independen dari persamaan Maxwell.</p>
  </details>
  <details>
  <summary><h3>C. Waktu Relaksasi Muatan $\tau = \varepsilon/\sigma$ dalam Konduktor Ohmik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat muatan bebas di bagian dalam konduktor berpindah ke permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan peluruhan eksponensial $\rho(\mathbf{r},t) = \rho_0(\mathbf{r})e^{-t/\tau}$ dengan menggabungkan kontinuitas, Gauss, dan hukum Ohm.</p>
  <h4>Poin bahasan</h4><p>Di dalam konduktor linier homogen ($\mathbf{J} = \sigma\mathbf{E}$), substitusi ke persamaan kontinuitas memberi $\frac{\partial\rho}{\partial t} + \sigma(\nabla\cdot\mathbf{E}) = 0$. Dengan hukum Gauss medium $\nabla\cdot\mathbf{E} = \rho/\varepsilon$, diperoleh $\frac{\partial\rho}{\partial t} = -\frac{\sigma}{\varepsilon}\rho$, yang solusinya adalah peluruhan eksponensial dengan waktu relaksasi $\tau = \varepsilon/\sigma$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas $\sigma$ ($\text{S m}^{-1}$); permitivitas $\varepsilon$ ($\text{F m}^{-1}$); waktu relaksasi muatan $\tau = \varepsilon/\sigma$ ($\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\tau$ terhadap periode gelombang $T = 2\pi/\omega$: konduktor baik memenuhi $\omega\tau \ll 1$, sedangkan isolator baik memenuhi $\omega\tau \gg 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk tembaga ($\sigma \approx 5{,}8\times 10^7\text{ S m}^{-1}$, $\varepsilon \approx \varepsilon_0$), waktu relaksasi teoretisnya $\tau = \frac{8{,}85\times 10^{-12}}{5{,}8\times 10^7} \approx 1{,}5\times 10^{-19}\text{ s}$ (jauh lebih cepat dari waktu tumbukan elektron $\sim 10^{-14}\text{ s}$, yang membatasi berlakunya model Drude DC). Untuk kaca ($\sigma \approx 10^{-12}\text{ S m}^{-1}$, $\varepsilon_r \approx 5$), $\tau \approx 44\text{ s}$. Latihan: Hitung waktu relaksasi air murni dengan $\sigma = 5{,}5\times 10^{-6}\text{ S m}^{-1}$ dan $\varepsilon_r = 80$ (jawaban: $\tau \approx 1{,}3\times 10^{-4}\text{ s}$ atau $0{,}13\text{ ms}$).</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan keterbatasan bahwa untuk logam baik, $\tau$ klasik lebih kecil daripada waktu tumbukan elektron sehingga hukum Ohm DC tak berlaku pada skala femto-detik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter $\omega\tau = \varepsilon\omega/\sigma$ kembali ke kriteria MQS Bab 10 Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap muatan berlebih di dalam logam nyata benar-benar hilang dalam $10^{-19}\text{ s}$ tanpa memperhatikan batas validitas hukum Ohm klasik.</p>
  </details>
  <details>
  <summary><h3>D. Kontinuitas Arus Total (Konduksi + Perpindahan) dan Aturan Arus Kirchhoff</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa divergensi arus total $\mathbf{J}_{\text{tot}} = \mathbf{J} + \mathbf{J}_d$ selalu bernilai nol di setiap titik ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan mengapa hukum arus Kirchhoff (KCL) untuk rangkaian AC berlaku persis bila arus perpindahan diikutsertakan.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari $\mathbf{J}$ saja, kerapatan arus total Maxwell $\mathbf{J}_{\text{tot}} = \mathbf{J} + \varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$ bersifat bebas divergensi secara mutlak: $\nabla\cdot\mathbf{J}_{\text{tot}} = 0$. Artinya, garis arus total tidak pernah bermula atau berakhir di mana pun; di ujung kawat kapasitor, arus konduksi berlanjut secara mulus menjadi arus perpindahan. (Rujukan: Zangwill 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan arus total $\mathbf{J}_{\text{tot}} = \mathbf{J} + \mathbf{J}_d$ ($\text{A m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $\nabla\cdot\mathbf{J}_{\text{tot}} = 0$ pada permukaan tertutup yang membungkus satu simpul rangkaian untuk memulihkan bentuk umum KCL: $\sum (I_k + I_{d,k}) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada kapasitor $C = 10\ \mu\text{F}$ dengan tegangan $V(t) = 12\sin(2\pi\cdot 50\,t)\text{ V}$, arus konduksi di kawat adalah $I = C\,dV/dt = 0{,}0377\cos(100\pi t)\text{ A}$, dan tepat sama besar dengan arus perpindahan $I_d$ di dalam dielektriknya. Latihan: Mengapa KCL klasik masih gagal di sekitar kapasitor parasitik pada papan sirkuit frekuensi GHz? (jawaban: karena arus perpindahan bocor keluar dari jalur konduktor menuju pelat tanah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis rangkaian berparameter terdistribusi (<em>transmission line theory</em>).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pemahaman konseptual hukum rangkaian Kirchhoff setelah KVL diulas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus listrik harus berhenti total di setiap ujung terbuka kawat pada rangkaian frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Implikasi Fisis: Mengapa Sumber Muatan Tak Bisa Dimusnahkan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekekalan muatan dengan ketetapan hukum Gauss sepanjang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menyusun argumen logis keterkaitan antara kontinuitas, batas awal, dan sifat tidak adanya perubahan muatan bersih tanpa arus.</p>
  <h4>Poin bahasan</h4><p>Di dalam teori Maxwell klasik, seluruh aturan evolusi muatan dan medan saling mengunci secara ketat. Tidak ada satu pun proses klasik—baik induksi, polarisasi, maupun radiasi—yang mampu menciptakan muatan listrik neto baru di dalam sistem tertutup. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterkuncian sistem persamaan diferensial parsial terkopel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkas peran dua syarat awal ($\nabla\cdot\mathbf{E}=\rho/\varepsilon_0$, $\nabla\cdot\mathbf{B}=0$) yang tetap lestari karena dua persamaan curl dan persamaan kontinuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam reaksi pasangan elektron-positron ($\gamma \to e^- + e^+$), muatan total awal $0$ dan muatan total akhir $(-e) + (+e) = 0$, sehingga hukum kekekalan muatan tetap dipatuhi sempurna. Latihan: Dapatkah sebuah gelombang elektromagnetik bebas di ruang hampa membawa muatan listrik neto? (jawaban: tidak, karena $\nabla\cdot\mathbf{E} = 0$ di sepanjang rambatan gelombang vakum).</p>
  <h4>Batas Cakupan</h4><p>Penciptaan pasangan kuantum melampaui teori klasik; hanya dipakai sebagai verifikasi prinsip kekekalan muatan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan vakum dan menyiapkan perluasan persamaan Maxwell ke dalam medium material pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang cahaya terdiri atas arus muatan listrik yang mengalir dari Matahari ke Bumi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Persamaan Maxwell dalam Medium Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan Maxwell makroskopik dengan memisahkan sumber bebas dan sumber terikat, memperkenalkan medan bantu $\mathbf{D}$ dan $\mathbf{H}$, serta menetapkan hubungan konstitutif linier.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Zangwill 2013; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Polarisasi, Muatan Terikat, dan Medan Pergeseran Listrik $\mathbf{D}$</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan muatan bebas $\rho_f$ dari muatan terikat $\rho_b = -\nabla\cdot\mathbf{P}$ dalam bahan dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla\cdot\mathbf{D} = \rho_f$ dari hukum Gauss mikroskopik dan mendefinisikan $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$.</p>
  <h4>Poin bahasan</h4><p>Saat medan listrik luar mengenai dielektrik, dipol atomik tersusun membentuk kerapatan momen dipol atau polarisasi $\mathbf{P}$ ($\text{C m}^{-2}$). Ketakseragaman polarisasi memunculkan kerapatan muatan terikat $\rho_b = -\nabla\cdot\mathbf{P}$ dan muatan permukaan terikat $\sigma_b = \mathbf{P}\cdot\hat{\mathbf{n}}$. Dengan mendefinisikan medan bantu $\mathbf{D} \equiv \varepsilon_0\mathbf{E} + \mathbf{P}$, hukum Gauss makroskopik menyederhana menjadi $\nabla\cdot\mathbf{D} = \rho_f$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisasi $\mathbf{P}$ ($\text{C m}^{-2}$); medan pergeseran listrik $\mathbf{D}$ ($\text{C m}^{-2}$); muatan bebas $\rho_f$ dan terikat $\rho_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\rho = \rho_f - \nabla\cdot\mathbf{P}$ ke dalam $\nabla\cdot(\varepsilon_0\mathbf{E}) = \rho$ dan pindahkan suku divergensi $\mathbf{P}$ ke ruas kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pelat dielektrik linier ($\varepsilon_r = 4{,}0$) ditempatkan tegak lurus medan luar $E_0 = 1000\text{ V m}^{-1}$ sehingga $D = \varepsilon_0 E_0 = 8{,}85\times 10^{-9}\text{ C m}^{-2}$. Di dalam bahan, $E = E_0/\varepsilon_r = 250\text{ V m}^{-1}$, dan polarisasinya $P = D - \varepsilon_0 E = 6{,}64\times 10^{-9}\text{ C m}^{-2}$. Latihan: Tentukan rapat muatan permukaan terikat $\sigma_b$ pada permukaan atas pelat tersebut (jawaban: $+6{,}64\times 10^{-9}\text{ C m}^{-2}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model polarisasi mikroskopik Clausius–Mossotti.</p>
  <h4>Keterkaitan</h4><p>Menyediakan persamaan divergensi listrik makroskopik untuk syarat batas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyangka $\nabla\times\mathbf{D} = 0$ selalu berlaku seperti $\nabla\times\mathbf{E}$ elektrostatik (pada umumnya $\nabla\times\mathbf{D} = \nabla\times\mathbf{P} \neq 0$).</p>
  </details>
  <details>
  <summary><h3>B. Magnetisasi, Arus Terikat, dan Medan Bantu Magnet $\mathbf{H}$</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan arus bebas $\mathbf{J}_f$ dari arus magnetisasi terikat $\mathbf{J}_b = \nabla\times\mathbf{M}$ dalam bahan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla\times\mathbf{H} = \mathbf{J}_f + \partial\mathbf{D}/\partial t$ dengan mendefinisikan $\mathbf{H} = \frac{1}{\mu_0}\mathbf{B} - \mathbf{M}$.</p>
  <h4>Poin bahasan</h4><p>Dalam bahan magnetik, kerapatan momen dipol magnetik (magnetisasi $\mathbf{M}$, satuan $\text{A m}^{-1}$) menghasilkan kerapatan arus terikat volume $\mathbf{J}_b = \nabla\times\mathbf{M}$ dan permukaan $\mathbf{K}_b = \mathbf{M}\times\hat{\mathbf{n}}$. Polarisasi yang berubah waktu juga menghasilkan arus polarisasi $\mathbf{J}_p = \partial\mathbf{P}/\partial t$. Penggabungan seluruh sumber terikat ke dalam definisi $\mathbf{H} \equiv \mathbf{B}/\mu_0 - \mathbf{M}$ menyederhanakan hukum Ampère–Maxwell menjadi $\nabla\times\mathbf{H} = \mathbf{J}_f + \partial\mathbf{D}/\partial t$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Magnetisasi $\mathbf{M}$ ($\text{A m}^{-1}$); medan bantu magnet $\mathbf{H}$ ($\text{A m}^{-1}$); arus polarisasi $\mathbf{J}_p = \partial\mathbf{P}/\partial t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa $\mathbf{J}_p + \mathbf{J}_b$ memenuhi persamaan kontinuitas muatan terikat secara otomatis: $\nabla\cdot(\mathbf{J}_p + \mathbf{J}_b) = -\partial\rho_b/\partial t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Solenoida panjang dengan $n = 1000\text{ m}^{-1}$ dialiri arus bebas $I_f = 2{,}0\text{ A}$ dan diisi inti besi lunak dengan permeabilitas relatif $\mu_r = 500$. Medan bantu $H = n I_f = 2000\text{ A m}^{-1}$, sedangkan medan magnetik total $B = \mu_0\mu_r H = 1{,}26\text{ T}$. Latihan: Berapakah besar magnetisasi $M$ di dalam inti besi tersebut? (jawaban: $M = (\mu_r - 1)H = 499 \times 2000 = 9{,}98\times 10^5\text{ A m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Sifat histeresis non-linier domain feromagnetik dan kurva $B$–$H$ tidak dianalisis mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi empat persamaan Maxwell makroskopik dalam medium material.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara nama dan satuan $\mathbf{B}$ (Tesla, medan magnetik fundamental) dan $\mathbf{H}$ ($\text{A m}^{-1}$, medan bantu magnet).</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Konstitutif Linier, Isotropik, dan Non-Dispersif</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan persamaan tambahan yang menghubungkan $\mathbf{D}, \mathbf{E}$, $\mathbf{B}, \mathbf{H}$, serta $\mathbf{J}_f, \mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan hubungan konstitutif linier serta menghitung permitivitas $\varepsilon$ dan permeabilitas $\mu$ medium.</p>
  <h4>Poin bahasan</h4><p>Keempat persamaan Maxwell makroskopik memuat 12 komponen medan ($\mathbf{E}, \mathbf{B}, \mathbf{D}, \mathbf{H}$) sehingga belum dapat diselesaikan tanpa hubungan konstitutif material. Untuk medium linier, isotropik, dan homogen tanpa dispersi berlaku $\mathbf{D} = \varepsilon\mathbf{E} = \varepsilon_r\varepsilon_0\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H} = \mu_r\mu_0\mathbf{H}$, dan hukum Ohm lokal $\mathbf{J}_f = \sigma\mathbf{E}$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Suseptibilitas listrik $\chi_e = \varepsilon_r - 1$; suseptibilitas magnetik $\chi_m = \mu_r - 1$; konduktivitas $\sigma$ ($\text{S m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tanda fisik: untuk dielektrik pasif $\varepsilon_r \ge 1$; untuk diamagnetik $\chi_m \lt 0$ (sangat kecil, $\sim -10^{-5}$); untuk paramagnetik $\chi_m \gt 0$ (kecil); untuk feromagnetik $\mu_r \gg 1$ dan bersifat non-linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam kaca dengan $\varepsilon_r = 2{,}25$ dan $\mu_r = 1{,}00$, kelajuan cahaya menjadi $v = 1/\sqrt{\mu\varepsilon} = c/\sqrt{\varepsilon_r\mu_r} = c/1{,}50 = 2{,}00\times 10^8\text{ m s}^{-1}$ dan indeks bias $n = 1{,}50$. Latihan: Tentukan impedansi gelombang intrinsik $\eta = \sqrt{\mu/\varepsilon}$ di dalam kaca tersebut (jawaban: $Z_0 / 1{,}50 = 376{,}73 / 1{,}50 \approx 251{,}2\ \Omega$).</p>
  <h4>Batas Cakupan</h4><p>Hubungan konstitutif tensor untuk kristal anisotropik dan metamaterial kiral diserahkan ke optika lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan parameter material bagi syarat batas antarmuka Bab 15 dan rambatan gelombang Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\varepsilon_r$ dan $\mu_r$ selalu konstan terhadap frekuensi (pada frekuensi tinggi, dispersi optik membuat $\varepsilon(\omega)$ kompleks).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Langsung Bentuk Mikroskopik versus Bentuk Makroskopik</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan keempat persamaan Maxwell di vakum (bermuatan total) dengan bentuk medium (bermuatan bebas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan mengapa bentuk mikroskopik tetap fundamental sedangkan bentuk makroskopik merupakan hasil perataan ruang.</p>
  <h4>Poin bahasan</h4><p>Hukum Gauss magnet ($\nabla\cdot\mathbf{B} = 0$) dan hukum Faraday ($\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$) tidak berubah bentuk saat beralih dari vakum ke medium karena keduanya tidak memuat sumber muatan/arus listrik secara eksplisit. Hanya dua persamaan bersumber ($\nabla\cdot\mathbf{D} = \rho_f$ dan $\nabla\times\mathbf{H} = \mathbf{J}_f + \partial\mathbf{D}/\partial t$) yang berubah melalui pengenalan $\mathbf{D}$ dan $\mathbf{H}$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Perataan makroskopik Lorentz atas volume $\Delta V$ jauh lebih besar daripada jarak antar-atom ($\sim 10^{-10}\text{ m}$) namun jauh lebih kecil daripada panjang gelombang $\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel dua kolom: kolom kiri (vakum / mikroskopik) dan kolom kanan (medium / makroskopik) untuk melihat perubahan notasi yang terjadi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Satu kubus perataan berukuran sisi $10\text{ nm}$ ($10^{-24}\text{ m}^3$) masih berisi sekitar $10^5$ atom dalam padatan sehingga fluktuasi atomik teredam efektif, namun masih 50 kali lebih kecil daripada panjang gelombang cahaya tampak ($500\text{ nm}$). Latihan: Persamaan Maxwell manakah yang tetap tidak memuat $\mathbf{P}$ atau $\mathbf{M}$ dalam bentuk makroskopiknya? (jawaban: hukum Gauss magnet $\nabla\cdot\mathbf{B} = 0$ dan hukum Faraday $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi distribusi atomik perataan Lorentz secara formal.</p>
  <h4>Keterkaitan</h4><p>Membantu mahasiswa mencegah salah tulis pada soal-soal dengan medium dielektrik/magnetik.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan $\mathbf{D}$ dengan $\mathbf{E}$ dengan menulis $\nabla\cdot\mathbf{E} = \rho_f/\varepsilon_0$ di dalam medium dielektrik.</p>
  </details>
  <details>
  <summary><h3>E. Contoh Aplikasi Terpadu: Kapasitor Berlapis Dielektrik Sebagian</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\mathbf{D}, \mathbf{E}, \mathbf{P}$ pada kapasitor yang diisi sebagian lempeng dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan hukum Gauss untuk $\mathbf{D}$ secara tepat tanpa perlu mencari muatan terikat $\sigma_b$ terlebih dahulu.</p>
  <h4>Poin bahasan</h4><p>Dalam kapasitor keping sejajar bermuatan bebas permukaan $\pm\sigma_f$ dengan celah udara dan dielektrik berlapis sejajar keping, hukum Gauss untuk $\mathbf{D}$ langsung menghasilkan $D = \sigma_f$ seragam di kedua lapisan. Selanjutnya medan listrik di udara adalah $E_1 = \sigma_f/\varepsilon_0$ dan di dielektrik $E_2 = \sigma_f/(\varepsilon_r\varepsilon_0)$. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan lapisan udara $d_1$ dan dielektrik $d_2$; tegangan total $V = E_1 d_1 + E_2 d_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan alur 3 langkah: (1) hitung $\mathbf{D}$ dari $\sigma_f$, (2) hitung $\mathbf{E} = \mathbf{D}/\varepsilon$ tiap lapis, (3) integrasikan $\mathbf{E}$ untuk memperoleh $V$ dan $C = Q/V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kapasitor dengan $d_1 = 1{,}0\text{ mm}$ udara, $d_2 = 2{,}0\text{ mm}$ dielektrik ($\varepsilon_r = 4{,}0$), dan $\sigma_f = 8{,}85\times 10^{-8}\text{ C m}^{-2}$ memiliki $D = 8{,}85\times 10^{-8}\text{ C m}^{-2}$ di kedua daerah, $E_1 = 1{,}0\times 10^4\text{ V m}^{-1}$, $E_2 = 2{,}5\times 10^3\text{ V m}^{-1}$, sehingga beda potensial total $V = 10 + 5 = 15\text{ V}$. Latihan: Hitung kapasitansi per satuan luas $C/A = \sigma_f/V$ (jawaban: $5{,}90\times 10^{-9}\text{ F m}^{-2}$).</p>
  <h4>Batas Cakupan</h4><p>Geometri dielektrik yang disisipkan tegak lurus keping (paralel) membagi $\mathbf{E}$ sama besar, bukan $\mathbf{D}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan alami ke penurunan syarat batas antarmuka pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathbf{D}$ tidak bergantung pada muatan terikat dalam semua geometri 3D (hal itu hanya benar jika simetri memungkinkan, bukan selalu di segala situasi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Syarat Batas Medan Elektromagnetik pada Antarmuka Dua Medium</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan keempat syarat batas medan $\mathbf{E}, \mathbf{D}, \mathbf{B}, \mathbf{H}$ di batas antara dua medium berbeda langsung dari bentuk integral persamaan Maxwell makroskopik menggunakan kotak pil Gauss dan simpal Amperian.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Zangwill 2013.</p>
  <details>
  <summary><h3>A. Syarat Batas Komponen Normal: $D_{2\perp} - D_{1\perp} = \sigma_f$ dan $B_{2\perp} - B_{1\perp} = 0$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kotak pil Gauss tipis yang melintasi antarmuka dua medium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan syarat batas komponen normal untuk $\mathbf{D}$ dan $\mathbf{B}$ dari hukum Gauss makroskopik.</p>
  <h4>Poin bahasan</h4><p>Dengan mengintegrasikan $\nabla\cdot\mathbf{D} = \rho_f$ dan $\nabla\cdot\mathbf{B} = 0$ pada kotak pil tipis (tinggi $h \to 0$, luas tutup $A$) yang membelah antarmuka dengan normal $\hat{\mathbf{n}}$ menunjuk dari medium 1 ke medium 2, sisi tegak menghilang sehingga diperoleh $D_{2\perp} - D_{1\perp} = \sigma_f$ dan $B_{2\perp} - B_{1\perp} = 0$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen normal $D_\perp = \mathbf{D}\cdot\hat{\mathbf{n}}$, $B_\perp = \mathbf{B}\cdot\hat{\mathbf{n}}$; rapat muatan bebas permukaan $\sigma_f$ ($\text{C m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan konvensi arah $\hat{\mathbf{n}}$ konsisten (dari medium 1 menuju medium 2) agar tanda $+\sigma_f$ tidak terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di antarmuka udara ($\varepsilon_r = 1$) ke kaca ($\varepsilon_r = 3$) tanpa muatan bebas ($\sigma_f = 0$), jika $E_{1\perp} = 300\text{ V m}^{-1}$, maka $D_{2\perp} = D_{1\perp} = \varepsilon_0(300)$, sehingga medan listrik normal di kaca turun menjadi $E_{2\perp} = 100\text{ V m}^{-1}$. Latihan: Apakah $B_\perp$ bisa melompat jika terdapat arus permukaan bebas $\mathbf{K}_f$ di antarmuka? (jawaban: tidak, $B_{2\perp} = B_{1\perp}$ selalu kontinu mutlak).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tidak ada lapisan dipol permukaan ideal (<em>surface dipole layer</em>) ganda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi temuan medan lembaran bermuatan Bab 4–5 ke medium sembarang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen normal $\mathbf{E}$ selalu kontinu di antarmuka dielektrik tanpa muatan bebas (yang kontinu adalah $\mathbf{D}_\perp$, bukan $\mathbf{E}_\perp$).</p>
  </details>
  <details>
  <summary><h3>B. Syarat Batas Komponen Tangensial: $\mathbf{E}_{2\parallel} = \mathbf{E}_{1\parallel}$ dan $\hat{\mathbf{n}}\times(\mathbf{H}_2 - \mathbf{H}_1) = \mathbf{K}_f$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simpal persegi panjang tipis (<em>Amperian loop</em>) yang mengapit antarmuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan kontinuitas komponen tangensial $\mathbf{E}$ dan lompatan komponen tangensial $\mathbf{H}$ dari hukum Faraday dan Ampère–Maxwell.</p>
  <h4>Poin bahasan</h4><p>Integrasikan hukum Faraday dan Ampère–Maxwell pada simpal persegi panjang tipis (lebar $\ell$, tinggi $h \to 0$). Karena fluks magnetik $\partial\mathbf{B}/\partial t$ dan arus perpindahan $\partial\mathbf{D}/\partial t$ berhingga, integral permukaannya lenyap saat $h \to 0$. Diperoleh $\mathbf{E}_{2\parallel} - \mathbf{E}_{1\parallel} = 0$ dan $\hat{\mathbf{n}}\times(\mathbf{H}_2 - \mathbf{H}_1) = \mathbf{K}_f$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen tangensial $\mathbf{E}_\parallel, \mathbf{H}_\parallel$; kerapatan arus permukaan bebas $\mathbf{K}_f$ ($\text{A m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan arah vektor perkalian silang: jika $\hat{\mathbf{n}} = \hat{\mathbf{z}}$ dan $\mathbf{K}_f = K_f\hat{\mathbf{x}}$, maka $H_{2y} - H_{1y} = K_f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di antara dua dielektrik tanpa arus bebas ($\mathbf{K}_f = 0$), jika $\mathbf{H}_1 = 10\hat{\mathbf{x}} + 4\hat{\mathbf{z}}\text{ A m}^{-1}$ di udara ($\mu_{r1} = 1$) dan medium 2 memiliki $\mu_{r2} = 2$, maka $H_{2x} = 10\text{ A m}^{-1}$ dan dari $B_{2z} = B_{1z}$ diperoleh $H_{2z} = 4/2 = 2\text{ A m}^{-1}$. Latihan: Tentukan sudut pembelokan vektor $\mathbf{H}$ terhadap normal di kedua medium (jawaban: $\tan\theta_1 = 10/4 = 2{,}5$ dan $\tan\theta_2 = 10/2 = 5{,}0$).</p>
  <h4>Batas Cakupan</h4><p>Arus permukaan sejati $\mathbf{K}_f$ tidak muncul pada konduktor berkonduktivitas berhingga ($\sigma \lt \infty$); ia hanya idealisasi konduktor sempurna.</p>
  <h4>Keterkaitan</h4><p>Mendasari hukum pembiasan garis medan serta penurunan koefisien Fresnel pada gelombang.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan aturan tanda $\hat{\mathbf{n}}\times(\mathbf{H}_2 - \mathbf{H}_1)$ dengan $(\mathbf{H}_2 - \mathbf{H}_1)\times\hat{\mathbf{n}}$.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Pembiasan Garis Medan Listrik dan Medan Magnet pada Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat batas normal dan tangensial untuk memperoleh hukum tangen pembiasan medan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung sudut pembelokan garis medan $\mathbf{E}$ atau $\mathbf{B}$ saat menembus batas dua medium berbeda.</p>
  <h4>Poin bahasan</h4><p>Untuk antarmuka bebas muatan ($\sigma_f = 0$) antara dua dielektrik linier, $\varepsilon_1 E_1\cos\theta_1 = \varepsilon_2 E_2\cos\theta_2$ dan $E_1\sin\theta_1 = E_2\sin\theta_2$. Membagi keduanya menghasilkan hukum pembiasan garis medan $\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2}$. Secara analog, untuk magnetostatika bebas arus permukaan diperoleh $\frac{\tan\theta_1}{\tan\theta_2} = \frac{\mu_1}{\mu_2}$. (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut garis medan terhadap normal antarmuka $\theta_1, \theta_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat bahwa hukum pembiasan garis medan statis memakai rasio $\tan\theta$, berbeda dari hukum Snellius untuk arah rambat gelombang cahaya yang memakai rasio $\sin\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Garis medan listrik memasuki kaca ($\varepsilon_{r2} = 4{,}0$) dari udara ($\varepsilon_{r1} = 1{,}0$) dengan sudut datang $\theta_1 = 30^\circ$ ($\tan 30^\circ \approx 0{,}577$). Maka $\tan\theta_2 = 4{,}0 \times 0{,}577 = 2{,}309 \Rightarrow \theta_2 \approx 66{,}6^\circ$ (garis medan menjauhi normal). Latihan: Ke arah manakah garis medan magnetik membelok saat masuk dari udara ke besi lunak ($\mu_r \gg 1$)? (jawaban: sangat menjauhi normal sehingga hampir sejajar permukaan di dalam besi lunak, mengikuti $\tan\theta_{\text{besi}} = \mu_r \tan\theta_{\text{udara}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemantulan gelombang Fresnel penuh (yang juga melibatkan bilangan gelombang $k$).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konsekuensi visual langsung dari syarat batas Subbab A–B.</p>
  <h4>Kesalahan umum</h4><p>Memakai hukum Snellius ($\sin\theta_1 / \sin\theta_2 = n_2 / n_1$) untuk menghitung pembelokan garis medan elektrostatik.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka Konduktor Sempurna dan Kedalaman Kulit (Skin Depth)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat batas medan di permukaan konduktor ideal ($\sigma \to \infty$) dan batas penetrasi gelombang ke konduktor nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menuliskan $\mathbf{E}_\parallel = 0$, $\mathbf{B}_\perp = 0$ di permukaan konduktor sempurna serta menghitung kedalaman kulit $\delta$.</p>
  <h4>Poin bahasan</h4><p>Di dalam konduktor ideal ($\sigma \to \infty$), medan listrik dan magnet berubah waktu harus nol sehingga di permukaannya tepat berlaku $\mathbf{E}_\parallel = 0$, $D_\perp = \sigma_f$, $B_\perp = 0$, dan $\hat{\mathbf{n}}\times\mathbf{H} = \mathbf{K}_f$. Pada konduktor nyata dengan konduktivitas berhingga, gelombang menembus secara eksponensial hingga kedalaman kulit $\delta = \sqrt{\frac{2}{\mu\omega\sigma}}$. (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman kulit $\delta$ ($\text{m}$); frekuensi sudut $\omega$ ($\text{rad s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hampiran konduktor baik ($\sigma \gg \varepsilon\omega$) untuk menilai apakah perisai logam setebal $d$ cukup efektif ($d \gg \delta$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk tembaga ($\sigma = 5{,}8\times 10^7\text{ S m}^{-1}$, $\mu \approx \mu_0$) pada frekuensi listrik rumah tangga $f = 50\text{ Hz}$, kedalaman kulit $\delta = \sqrt{\frac{2}{(1{,}257\times 10^{-6})(100\pi)(5{,}8\times 10^7)}} \approx 9{,}3\text{ mm}$. Pada frekuensi radio $f = 100\text{ MHz}$, $\delta$ menyusut drastis menjadi $6{,}6\ \mu\text{m}$. Latihan: Jika frekuensi dinaikkan 4 kali lipat, berapakah faktor perubahan kedalaman kulit? (jawaban: menjadi setengahnya, karena $\delta \propto f^{-1/2}$).</p>
  <h4>Batas Cakupan</h4><p>Analisis rugi daya ohmik pada dinding pandu gelombang dibahas dalam optika/gelombang mikro lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat batas bagi gelombang elektromagnetik di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathbf{E}$ di luar permukaan konduktor sempurna bermuatan harus nol (hanya komponen tangensial $\mathbf{E}_\parallel$ yang nol; komponen normal $E_\perp = \sigma_f/\varepsilon_0$).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Empat Syarat Batas dan Validasi Konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat syarat batas ke dalam satu panduan operasional ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memilih syarat batas yang tepat dalam menyelesaikan soal medan komposit dua medium.</p>
  <h4>Poin bahasan</h4><p>Keempat syarat batas bersifat mutlak selama kita memiliki permukaan transisi makroskopik tanpa ketunggalan eksotik: dua persamaan kontinuitas murni ($\mathbf{E}_\parallel$, $B_\perp$) dan dua persamaan lompatan sumber permukaan ($D_\perp$, $\mathbf{H}_\parallel$). (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks 4 syarat batas medan $\mathbf{E}, \mathbf{D}, \mathbf{B}, \mathbf{H}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa apabila $\sigma_f = 0$ dan $\mathbf{K}_f = 0$, semua keempat besaran utama ($E_\parallel, D_\perp, B_\perp, H_\parallel$) kontinu sempurna melintasi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika kedua medium memiliki sifat sama ($\varepsilon_1 = \varepsilon_2, \mu_1 = \mu_2$) tanpa muatan/arus permukaan, syarat batas secara otomatis mereduksi menjadi $\mathbf{E}_1 = \mathbf{E}_2$ dan $\mathbf{B}_1 = \mathbf{B}_2$. Latihan: Di antara pasangan ($\mathbf{E}, \mathbf{D}, \mathbf{B}, \mathbf{H}$), komponen manakah yang paling berguna untuk memeriksa keutuhan perisai magnetik? (jawaban: $B_\perp$ dan $H_\parallel$).</p>
  <h4>Batas Cakupan</h4><p>Persyaratan batas tambahan seperti kopling magnetoelektrik di luar ruang lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian medium dan langsung membawa kita pada penurunan puncak persamaan gelombang di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat batas pada titik sudut tajam geometri tanpa memperhitungkan potensi singularitas medan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dari Persamaan Maxwell ke Persamaan Gelombang di Vakum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prediksi paling gemilang dari keempat persamaan Maxwell: penurunan persamaan gelombang tiga dimensi, identifikasi kelajuan cahaya $c = 1/\sqrt{\mu_0\varepsilon_0}$, sifat transversal gelombang bidang, serta impedansi vakum $Z_0$.</p>
<p><strong>Rujukan bab:</strong> Maxwell 1865; Griffiths 2023; Jackson 1999; Zangwill 2013; CODATA 2022.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan Gelombang Tiga Dimensi dari Curl pada Curl</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi $\mathbf{B}$ dan $\mathbf{E}$ secara terpisah untuk memperoleh persamaan gelombang klasik di ruang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\nabla^2\mathbf{E} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$ dan $\nabla^2\mathbf{B} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{B}}{\partial t^2}$ menggunakan identitas vektor.</p>
  <h4>Poin bahasan</h4><p>Di ruang hampa ($\rho = 0, \mathbf{J} = 0$), ambil curl pada hukum Faraday: $\nabla\times(\nabla\times\mathbf{E}) = -\frac{\partial}{\partial t}(\nabla\times\mathbf{B})$. Gunakan identitas $\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$ bersama $\nabla\cdot\mathbf{E} = 0$ dan hukum Ampère–Maxwell $\nabla\times\mathbf{B} = \mu_0\varepsilon_0\frac{\partial\mathbf{E}}{\partial t}$. Diperoleh persamaan gelombang $\nabla^2\mathbf{E} = \mu_0\varepsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$, dan persamaan identik untuk $\mathbf{B}$. (Rujukan: Maxwell 1865; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Laplacian vektor $\nabla^2$; kelajuan rambat gelombang $v = 1/\sqrt{\mu_0\varepsilon_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh langkah berlaku dalam sistem koordinat Kartesius karena Laplacian vektor $\nabla^2\mathbf{E}$ terurai sederhana menjadi $(\nabla^2 E_x, \nabla^2 E_y, \nabla^2 E_z)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan bentuk persamaan dengan persamaan gelombang d'Alembert $\nabla^2 f = \frac{1}{v^2}\frac{\partial^2 f}{\partial t^2}$. Diperoleh $v = (\mu_0\varepsilon_0)^{-1/2} = [(1{,}256637\times 10^{-6})(8{,}854188\times 10^{-12})]^{-1/2} = 299.792.458\text{ m s}^{-1}$, persis sama dengan kelajuan cahaya $c$. Latihan: Jika salah satu suku dalam pasangan curl dihilangkan, apakah persamaan gelombang tetap dapat diturunkan? (jawaban: tidak, eliminasi langsung menghasilkan nol atau persamaan stasioner).</p>
  <h4>Batas Cakupan</h4><p>Penurunan gelombang teredam dalam konduktor maupun dispersi optik tidak dirinci secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak sintesis dari seluruh Bab 1 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $\nabla^2\mathbf{E}$ seolah-olah selalu terurai menjadi komponen skalar sederhana dalam koordinat bola atau silinder tanpa memperhitungkan turunan vektor satuannya.</p>
  </details>
  <details>
  <summary><h3>B. Penyatuan Cahaya dan Elektromagnetisme (Maxwell 1865 & Hertz 1888)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau dampak ilmiah ketika prediksi $1/\sqrt{\mu_0\varepsilon_0}$ cocok dengan hasil pengukuran kelajuan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan mengapa hasil teoretis Maxwell (1865) disatukan secara eksperimental oleh pembangkitan gelombang radio Hertz (1888).</p>
  <h4>Poin bahasan</h4><p>Pada masa Maxwell, konstanta listrik dan magnet diukur dari percobaan laboratorium statis (Weber dan Kohlrausch 1856). Rasio keduanya menghasilkan angka yang sangat dekat dengan laju cahaya Fizeau ($\sim 3{,}1\times 10^8\text{ m s}^{-1}$). Maxwell (1865) menyimpulkan cahaya adalah gangguan elektromagnetik. Dua dekade kemudian, Heinrich Hertz (1888) membangkitkan dan mendeteksi gelombang radio yang memperlihatkan refleksi, refraksi, difraksi, dan polarisasi persis seperti cahaya. (Rujukan: Maxwell 1865; Jackson 1999; CODATA 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum elektromagnetik (gelombang radio, mikro, inframerah, tampak, UV, sinar-X, gamma).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan panjang gelombang $\lambda$, frekuensi $f$, dan kelajuan vakum melalui $\lambda f = c$ di seluruh spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Cahaya hijau berfrekuensi $f = 5{,}45\times 10^{14}\text{ Hz}$ memiliki panjang gelombang $\lambda = c/f = 299.792.458 / (5{,}45\times 10^{14}) \approx 550\text{ nm}$. Sinyal Wi-Fi $f = 2{,}4\text{ GHz}$ memiliki $\lambda = 0{,}125\text{ m}$ ($12{,}5\text{ cm}$). Latihan: Mengapa gelombang elektromagnetik tidak memerlukan medium eter mekanik untuk merambat? (jawaban: karena medan $\mathbf{E}$ dan $\mathbf{B}$ saling membangkitkan secara mandiri tanpa partikel perantara).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci eksperimen Michelson–Morley mengenai eter menjadi domain sejarah relativitas khusus.</p>
  <h4>Keterkaitan</h4><p>Menutup busur historis dari risalah Maxwell 1865 yang dibuka di Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang radio berbeda sifat fisisnya dengan cahaya tampak (keduanya adalah fenomena elektromagnetik yang sama pada frekuensi berbeda).</p>
  </details>
  <details>
  <summary><h3>C. Gelombang Bidang Monokromatik dan Sifat Transversal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum divergensi pada solusi gelombang bidang untuk membuktikan $\mathbf{k}\cdot\mathbf{E}_0 = 0$ dan $\mathbf{k}\cdot\mathbf{B}_0 = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu membuktikan bahwa gelombang elektromagnetik vakum bersifat transversal penuh dan $\mathbf{E}, \mathbf{B}, \hat{\mathbf{k}}$ membentuk triad ortogonal tangan kanan.</p>
  <h4>Poin bahasan</h4><p>Tinjau solusi gelombang bidang monokromatik $\mathbf{E}(\mathbf{r},t) = \mathbf{E}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t)$ dan $\mathbf{B}(\mathbf{r},t) = \mathbf{B}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t)$. Substitusi ke $\nabla\cdot\mathbf{E} = 0$ memberi $-\mathbf{k}\cdot\mathbf{E}_0 = 0$ sehingga $\mathbf{E} \perp \mathbf{k}$; demikian pula $\mathbf{B} \perp \mathbf{k}$. Substitusi ke hukum Faraday menghasilkan $\mathbf{B}_0 = \frac{1}{\omega}(\mathbf{k}\times\mathbf{E}_0) = \frac{1}{c}(\hat{\mathbf{k}}\times\mathbf{E}_0)$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor gelombang $\mathbf{k}$ ($\text{rad m}^{-1}$); frekuensi sudut $\omega = c k$ ($\text{rad s}^{-1}$); triad ortogonal $(\mathbf{E}, \mathbf{B}, \mathbf{k})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi $\mathbf{B} = \frac{1}{c}\hat{\mathbf{k}}\times\mathbf{E}$ untuk memeriksa arah fase dan magnitudo: $B_0 = E_0/c$ dan keduanya sefase sempurna di ruang hampa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gelombang bidang merambat ke arah $+\hat{\mathbf{z}}$ dengan $\mathbf{E} = (300\text{ V m}^{-1})\cos(kz - \omega t)\hat{\mathbf{x}}$. Maka $\mathbf{B} = \frac{1}{c}(\hat{\mathbf{z}}\times\mathbf{E}) = (1{,}00\times 10^{-6}\text{ T})\cos(kz - \omega t)\hat{\mathbf{y}}$. Latihan: Ke arah manakah gelombang merambat jika $\mathbf{E}$ mengarah ke $+\hat{\mathbf{y}}$ dan $\mathbf{B}$ mengarah ke $+\hat{\mathbf{x}}$? (jawaban: ke arah $-\hat{\mathbf{z}}$, karena $\hat{\mathbf{y}}\times\hat{\mathbf{x}} = -\hat{\mathbf{z}}$).</p>
  <h4>Batas Cakupan</h4><p>Polarisasi eliptis/sirkular dan analisis Stokes–Mueller hanya disinggung sebagai pengembangan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk gelombang yang akan dihitung kerapatan energinya pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathbf{E}$ dan $\mathbf{B}$ di dalam gelombang ruang hampa saling berbeda fase $90^\circ$ (keduanya selalu sefase di vakum; beda fase hanya terjadi pada gelombang berdiri atau medium konduktif).</p>
  </details>
  <details>
  <summary><h3>D. Impedansi Karakteristik Ruang Hampa $Z_0 = 376{,}73\ \Omega$</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio amplitudo medan listrik terhadap medan magnet bantu $E_0 / H_0$ pada gelombang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung $Z_0 = \sqrt{\mu_0/\varepsilon_0} = \mu_0 c$ dan menjelaskan makna fisiknya bagi desain antena serta komunikasi nirkabel.</p>
  <h4>Poin bahasan</h4><p>Rasio antara besar medan listrik dan medan magnet bantu dalam gelombang bidang vakum adalah impedansi karakteristik vakum: $Z_0 = \frac{E_0}{H_0} = \frac{\mu_0 E_0}{B_0} = \mu_0 c = \sqrt{\frac{\mu_0}{\varepsilon_0}} = 376{,}730313412\ \Omega$ (CODATA 2022). Angka ini sering dibulatkan secara praktis menjadi $120\pi\ \Omega \approx 377\ \Omega$. (Rujukan: CODATA 2022; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi vakum $Z_0$ ($\Omega$); medan bantu gelombang $H_0 = B_0/\mu_0$ ($\text{A m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan satuan Ohm: $[E/H] = (\text{V m}^{-1})/(\text{A m}^{-1}) = \text{V A}^{-1} = \Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gelombang bidang dengan amplitudo medan listrik $E_0 = 100\text{ V m}^{-1}$ di ruang hampa memiliki amplitudo medan bantu $H_0 = E_0/Z_0 = 100 / 376{,}73 = 0{,}265\text{ A m}^{-1}$ dan intensitas rata-rata $I = \frac{E_0^2}{2 Z_0} = \frac{10^4}{753{,}46} \approx 13{,}3\text{ W m}^{-2}$. Latihan: Mengapa antena dipol setengah gelombang dirancang memiliki resistansi radiasi $\sim 73\ \Omega$ dan dipasangkan ke kabel koaksial $50\ \Omega$ atau $75\ \Omega$? (jawaban: untuk meminimalkan pantulan sinyal / pencocokan impedansi saat mentransfer energi ke ruang bebas $377\ \Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan pola radiasi dipol Hertz maupun resistansi radiasi antena.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung nilai presisi CODATA 2022 dari Bab 1 dengan rumus intensitas Poynting di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyangka $Z_0 = 377\ \Omega$ menimbulkan disipasi panas di ruang hampa (ruang hampa tidak menyerap daya; $Z_0$ hanya menyatakan rasio amplitudo medan merambat).</p>
  </details>
  <details>
  <summary><h3>E. Gelombang Elektromagnetik dalam Medium Dielektrik Tak Rugi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas persamaan gelombang ke medium linier dengan $\varepsilon, \mu$ tanpa muatan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menentukan indeks bias $n = \sqrt{\varepsilon_r\mu_r}$, kelajuan fase $v$, dan impedansi intrinsik $\eta$ suatu medium.</p>
  <h4>Poin bahasan</h4><p>Dengan mengganti $\varepsilon_0 \to \varepsilon$ dan $\mu_0 \to \mu$ pada persamaan Maxwell makroskopik di daerah tanpa sumber bebas, diperoleh persamaan gelombang medium dengan laju rambat $v = 1/\sqrt{\mu\varepsilon} = c/n$, di mana indeks bias $n = \sqrt{\varepsilon_r\mu_r}$ dan impedansi intrinsik $\eta = \sqrt{\mu/\varepsilon} = Z_0\sqrt{\mu_r/\varepsilon_r}$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bias $n$; kelajuan fase $v$; impedansi intrinsik medium $\eta$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan untuk membedakan indeks bias pada frekuensi optik (di mana $\mu_r \approx 1$ dan $\varepsilon_r$ bergantung frekuensi) dari nilai statis DC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Air murni memiliki permitivitas statis $\varepsilon_r \approx 80$, namun pada frekuensi cahaya tampak ($f \sim 5\times 10^{14}\text{ Hz}$), dipol molekul air tak mampu mengikuti osilasi cepat sehingga $\varepsilon_r \approx 1{,}77$, menghasilkan $n \approx \sqrt{1{,}77} = 1{,}33$. Latihan: Jika sebuah medium memiliki $\varepsilon_r = 4{,}0$ dan $\mu_r = 1{,}0$, berapakah rasio amplitudo $E_0/B_0$ di dalamnya? (jawaban: $v = c/2 \approx 1{,}50\times 10^8\text{ m s}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dispersi warna prismatik dan indeks bias negatif metamaterial di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter medium Bab 14 dengan sifat rambatan gelombang.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks bias cahaya tampak air sebagai $\sqrt{80} \approx 8{,}94$ dengan menggunakan permitivitas statis DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Energi, Momentum, dan Vektor Poynting sebagai Konsekuensi Empat Hukum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan teorema Poynting (kekekalan energi elektromagnetik) langsung dari keempat persamaan Maxwell dan memperkenalkan kerapatan momentum serta tekanan radiasi gelombang.</p>
<p><strong>Rujukan bab:</strong> Griffiths 2023; Jackson 1999; Zangwill 2013; Purcell & Morin 2013.</p>
  <details>
  <summary><h3>A. Penurunan Teorema Poynting dari Persamaan Maxwell</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum kekekalan energi elektromagnetik lokal dari kerja gaya Lorentz $\mathbf{E}\cdot\mathbf{J}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menurunkan $\frac{\partial u}{\partial t} + \nabla\cdot\mathbf{S} = -\mathbf{E}\cdot\mathbf{J}$ beserta ekspresi $u$ dan $\mathbf{S}$.</p>
  <h4>Poin bahasan</h4><p>Daya per satuan volume yang diberikan medan pada muatan adalah $\mathbf{E}\cdot\mathbf{J}$. Dengan mengganti $\mathbf{J}$ memakai hukum Ampère–Maxwell, menggunakan identitas $\nabla\cdot(\mathbf{E}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{E}) - \mathbf{E}\cdot(\nabla\times\mathbf{B})$, dan mensubstitusi hukum Faraday, diperoleh teorema Poynting: $\frac{\partial u}{\partial t} + \nabla\cdot\mathbf{S} = -\mathbf{E}\cdot\mathbf{J}$, dengan kerapatan energi $u = \frac{1}{2}(\varepsilon_0 E^2 + B^2/\mu_0)$ dan vektor Poynting $\mathbf{S} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B})$. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan energi elektromagnetik $u$ ($\text{J m}^{-3}$); vektor Poynting $\mathbf{S}$ ($\text{W m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dimensi $\mathbf{S}$: $[E][B]/[\mu_0] = (\text{V m}^{-1})(\text{T})/(\text{N A}^{-2}) = \text{V A m}^{-2} = \text{W m}^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk radiasi matahari di puncak atmosfer Bumi (konstanta surya $I = 1361\text{ W m}^{-2}$), amplitudo medan listriknya $E_0 = \sqrt{2 Z_0 I} = \sqrt{2(376{,}73)(1361)} \approx 1013\text{ V m}^{-1}$ dan amplitudo medan magnetiknya $B_0 = E_0/c \approx 3{,}38\times 10^{-6}\text{ T}$. Latihan: Tunjukkan bahwa untuk gelombang bidang di vakum, energi listrik rata-rata tepat sama dengan energi magnetik rata-rata (jawaban: $\frac{1}{2}\varepsilon_0 E_0^2 = \frac{1}{2}\varepsilon_0 (c B_0)^2 = \frac{1}{2\mu_0}B_0^2$).</p>
  <h4>Batas Cakupan</h4><p>Tensor tegangan Maxwell $\mathbf{T}$ dibahas ringkas hanya untuk keperluan momentum di Subbab D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan energi medan elektrostatik/magnetostatik ke dalam satu hukum konservasi dinamik.</p>
  <h4>Kesalahan umum</h4><p>Mengira vektor Poynting selalu sama dengan nol dalam medan statis (di sekitar magnet dan baterai DC yang terpisah sekalipun, $\mathbf{E}\times\mathbf{B}$ dapat tidak nol walau $\nabla\cdot\mathbf{S} = 0$).</p>
  </details>
  <details>
  <summary><h3>B. Aliran Energi pada Kawat Berarus DC dan Kapasitor yang Diisi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan vektor Poynting untuk menunjukkan bahwa energi mengalir melalui ruang di sekitar kawat, bukan di dalam inti tembaganya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung total fluks $\oint \mathbf{S}\cdot d\mathbf{A}$ yang masuk ke dalam permukaan kawat resistor dan mencocokkannya dengan daya Joule $I^2 R$.</p>
  <h4>Poin bahasan</h4><p>Pada kawat silinder berjari-jari $a$, panjang $L$, dan hambatan $R$ yang dialiri arus $I$, terdapat medan listrik aksial $E = I R / L$ dan medan magnet melingkar $B = \mu_0 I / (2\pi a)$ di permukaan. Perkalian silang $\mathbf{S} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B})$ menunjuk secara radial <em>masuk</em> ke dalam kawat! Integrasi atas luas selimut $2\pi a L$ menghasilkan daya masuk tepat $P = S(2\pi a L) = I^2 R$. (Rujukan: Purcell & Morin 2013; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Arah aliran energi radial masuk ke resistor; daya disipasi Joule $P = I^2 R$ ($\text{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kasus kapasitor bundar yang sedang diisi: $\mathbf{E}$ aksial dan $\mathbf{B}$ melingkar membuat $\mathbf{S}$ mengarah radial masuk ke celah, tepat menyuplai kenaikan energi $dU/dt = d(\frac{1}{2}CV^2)/dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat sepanjang $L = 1{,}0\text{ m}$, jari-jari $a = 1{,}0\text{ mm}$, hambatan $R = 0{,}50\ \Omega$, dan arus $I = 2{,}0\text{ A}$ memiliki $E = 1{,}0\text{ V m}^{-1}$, $B = 4{,}0\times 10^{-4}\text{ T}$, $S = 318{,}3\text{ W m}^{-2}$. Daya total masuk selimut $P = 318{,}3 \times (2\pi\times 10^{-3}\times 1{,}0) = 2{,}00\text{ W} = I^2 R$. Latihan: Ke arah manakah $\mathbf{S}$ menunjuk ketika kapasitor sedang dikosongkan? (jawaban: radial keluar, mengembalikan energi medan kembali ke rangkaian).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan panjang gelombang sinyal panduan pada kabel koaksial praktis diserahkan ke teknik elektro.</p>
  <h4>Keterkaitan</h4><p>Memberikan interpretasi fisik mendalam pada teorema Poynting Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan bahwa energi listrik mengalir seperti fluida di dalam inti elektron tembaga, bukan di ruang medan elektromagnetik di sekeliling kawat.</p>
  </details>
  <details>
  <summary><h3>C. Intensitas Rata-Rata Gelombang Elektromagnetik Harmonik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata waktu vektor Poynting $\langle\mathbf{S}\rangle$ untuk gelombang monokromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung intensitas $I = \frac{1}{2}c\varepsilon_0 E_0^2 = \frac{E_0 B_0}{2\mu_0}$ dari amplitudo gelombang.</p>
  <h4>Poin bahasan</h4><p>Karena rata-rata waktu fungsi $\cos^2(kz - \omega t)$ selama satu periode adalah $\tfrac{1}{2}$, intensitas rata-rata gelombang bidang harmonik di ruang hampa adalah $I = |\langle\mathbf{S}\rangle| = \frac{1}{2}c\varepsilon_0 E_0^2 = \frac{E_0^2}{2 Z_0} = \frac{c}{2\mu_0}B_0^2$. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Intensitas gelombang $I$ ($\text{W m}^{-2}$); rata-rata waktu $\langle \cos^2 \rangle = 1/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan antara nilai amplitudo puncak $E_0$ dan nilai efektif $E_{\text{rms}} = E_0/\sqrt{2}$ agar tidak terjadi galat faktor 2 dalam menghitung intensitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Berkas laser berdaya $P = 5{,}0\text{ mW}$ difokuskan pada bercak berjari-jari $w = 1{,}0\text{ mm}$ ($A = \pi\times 10^{-6}\text{ m}^2$), menghasilkan intensitas $I \approx 1592\text{ W m}^{-2}$. Amplitudo medan listrik puncaknya $E_0 = \sqrt{2 Z_0 I} \approx 1095\text{ V m}^{-1}$. Latihan: Jika luas penampang berkas diperkecil menjadi setengahnya, berapakah perubahan amplitudo medan listriknya? (jawaban: meningkat sebesar faktor $\sqrt{2}$).</p>
  <h4>Batas Cakupan</h4><p>Distribusi profil Gaussian berkas laser nyata tidak diperdalam di luar pendekatan seragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar hitungan tekanan radiasi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor $1/2$ saat menghitung intensitas rata-rata dari amplitudo puncak $E_0$ (faktor itu hanya ditiadakan bila memakai $E_{\text{rms}}$).</p>
  </details>
  <details>
  <summary><h3>D. Momentum Medan Elektromagnetik dan Tekanan Radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan vektor Poynting dengan kerapatan momentum $\mathbf{g} = \mathbf{S}/c^2$ dan tekanan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menghitung tekanan radiasi pada permukaan penyerap sempurna ($P = I/c$) dan pemantul sempurna ($P = 2I/c$).</p>
  <h4>Poin bahasan</h4><p>Gelombang elektromagnetik tidak hanya membawa energi tetapi juga momentum linear dengan kerapatan momentum $\mathbf{g} = \varepsilon_0(\mathbf{E}\times\mathbf{B}) = \frac{1}{c^2}\mathbf{S}$. Saat cahaya berintensitas $I$ jatuh tegak lurus pada permukaan penyerap sempurna, tekanan radiasi bernilai $P_{\text{serap}} = I/c$; pada cermin pemantul sempurna, momentum berbalik arah sehingga $P_{\text{pantul}} = 2I/c$. (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan momentum $\mathbf{g}$ ($\text{kg m}^{-2}\text{ s}^{-1}$); tekanan radiasi $P_{\text{rad}}$ ($\text{Pa}$ atau $\text{N m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dimensi $[I/c] = (\text{W m}^{-2})/(\text{m s}^{-1}) = \text{N m}^{-2} = \text{Pa}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Cahaya matahari dengan $I = 1361\text{ W m}^{-2}$ yang mengenai layar surya pemantul sempurna tegak lurus memberikan tekanan radiasi $P = \frac{2(1361)}{3{,}00\times 10^8} \approx 9{,}07\times 10^{-6}\text{ Pa}$. Pada layar seluas $1000\text{ m}^2$, gaya dorong totalnya sekitar $9{,}07\text{ mN}$. Latihan: Berapakah gaya yang diterima permukaan hitam penyerap sempurna seluas sama? (jawaban: setengahnya, yakni $4{,}54\text{ mN}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan tensor tegangan Maxwell $T_{ij}$ secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali konsep momentum medan $\mathbf{g} = \varepsilon_0(\mathbf{E}\times\mathbf{B})$ dari pasangan monopol Bab 7 Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira cahaya tidak memiliki momentum karena foton tak bermassa diam (relativitas $p = E/c$ berlaku umum).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Hukum Konservasi dalam Sistem Medan + Muatan</h3></summary>
  <p><strong>Catatan:</strong> Menyintesiskan kekekalan muatan, energi, dan momentum sebagai kesatuan dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan bahwa energi dan momentum berpindah bolak-balik antara medan dan partikel bermuatan.</p>
  <h4>Poin bahasan</h4><p>Pada sistem tertutup yang memuat muatan dan medan, yang kekal bukanlah energi atau momentum partikel saja, melainkan jumlah total partikel ditambah medan. Hukum Gauss, Faraday, dan Ampère–Maxwell menjamin bahwa seluruh energi yang hilang dari partikel (misalnya saat mengerem menghasilkan radiasi) tepat muncul sebagai fluks Poynting yang menjauh. (Rujukan: Zangwill 2013; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca konservasi energi dan momentum total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan simetri tiga hukum konservasi lokal berbentuk $\frac{\partial(\text{rapat})}{\partial t} + \nabla\cdot(\text{fluks}) = \text{sumber}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Radiasi termal yang dipancarkan tubuh manusia (suhu permukaan $\sim 305\text{ K}$, daya netto sekitar $100\text{ W}$) terus membawa pergi energi dan momentum kecil menjauhi kulit melalui fluks vektor Poynting inframerah. Latihan: Mengapa momentum partikel dalam gaya magnetik murni tidak melanggar kekekalan? (jawaban: karena gaya magnetik mengubah arah momentum partikel sambil menransfer momentum balik ke magnet/kumparan sumber medan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas radiasi pengereman (<em>bremsstrahlung</em>) rumus Larmor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pandangan menyeluruh menuju sintesis akhir dan jembatan buku berikutnya di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi dan momentum hanya bisa dibawa oleh benda bermassa diam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Struktur Empat Hukum, Simetri Dualitas, dan Jembatan ke Buku 03–04</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum arsitektur konseptual keempat persamaan Maxwell dalam perspektif Helmholtz, simetri dualitas, sekilas notasi kovarian relativistik, serta memetakan jembatan tegas menuju Buku 03 (Potensial) dan Buku 04 (Gaya Lorentz).</p>
<p><strong>Rujukan bab:</strong> Jackson 1999; Zangwill 2013; Griffiths 2023; Maxwell 1865.</p>
  <details>
  <summary><h3>A. Teorema Helmholtz: Mengapa Kita Membutuhkan Tepat Divergensi dan Curl</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara matematis mengapa dua persamaan divergensi dan dua persamaan curl cukup untuk menentukan $\mathbf{E}$ dan $\mathbf{B}$ secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menjelaskan peran syarat sumber divergensi dan rotasi curl dalam teorema keunikan Helmholtz.</p>
  <h4>Poin bahasan</h4><p>Teorema Helmholtz menyatakan bahwa sebuah medan vektor $\mathbf{F}$ yang meluruh cukup cepat di tak hingga ditentukan secara unik oleh divergensi ($\nabla\cdot\mathbf{F}$) dan curl-nya ($\nabla\times\mathbf{F}$). Persamaan Maxwell tepat menyediakan kedua informasi tersebut baik bagi $\mathbf{E}$ maupun bagi $\mathbf{B}$, sehingga solusi fisik medan bersifat tunggal dan lengkap. (Rujukan: Griffiths 2023; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Helmholtz; kondisi batas peluruhan di tak hingga ($\mathbf{F} \sim 1/r^2$ atau lebih cepat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa jika salah satu dari $\nabla\cdot$ atau $\nabla\times$ tidak diketahui, medan dapat ditambah dengan suku sembarang bebas divergensi atau bebas curl.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk medan magnet $\mathbf{B}$, kita memiliki $\nabla\cdot\mathbf{B} = 0$ dan $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\partial\mathbf{E}/\partial t$. Pada rezim statis, keduanya cukup menentukan $\mathbf{B}$ unik berupa hukum Biot–Savart. Latihan: Apa syarat agar sebuah medan vektor $\mathbf{F}$ dapat ditulis sebagai gradien skalar murni $-\nabla\phi$? (jawaban: memiliki curl nol di seluruh domain terhubung sederhana, $\nabla\times\mathbf{F} = 0$).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal analitik teorema Helmholtz di ruang tak terbatas tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Merangkum alasan matematis dari pilihan struktur Bab 2 hingga Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira keempat persamaan Maxwell bersifat acak tanpa struktur kalkulus vektor yang mengikat keunikannya.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Dualitas Elektromagnetik di Ruang Hampa</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa transformasi rotasi $(\mathbf{E}, c\mathbf{B})$ yang membiarkan persamaan Maxwell vakum invarian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu menerapkan transformasi dualitas kontinu $(\mathbf{E}', c\mathbf{B}')$ pada persamaan Maxwell tanpa sumber.</p>
  <h4>Poin bahasan</h4><p>Di ruang hampa ($\rho = 0, \mathbf{J} = 0$), persamaan Maxwell tetap invarian (tak berubah bentuk) di bawah rotasi dualitas sudut $\theta$: $\mathbf{E}' = \mathbf{E}\cos\theta + c\mathbf{B}\sin\theta$ dan $c\mathbf{B}' = -\mathbf{E}\sin\theta + c\mathbf{B}\cos\theta$. Kasus khusus $\theta = \pi/2$ menukar peran listrik dan magnet ($\mathbf{E} \to c\mathbf{B}, c\mathbf{B} \to -\mathbf{E}$). (Rujukan: Jackson 1999; Zangwill 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut dualitas $\theta$; transformasi rotasi dualitas elektromagnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\mathbf{E}', \mathbf{B}'$ ke hukum Faraday dan Ampère–Maxwell vakum untuk membuktikan bahwa bentuk keduanya tepat pulih kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk gelombang bidang vakum dengan $\mathbf{E} = E_0\hat{\mathbf{x}}$ dan $c\mathbf{B} = E_0\hat{\mathbf{y}}$, rotasi dualitas $\theta = \pi/2$ menghasilkan $\mathbf{E}' = E_0\hat{\mathbf{y}}$ dan $c\mathbf{B}' = -E_0\hat{\mathbf{x}}$, tetap memenuhi triad ortogonal $\hat{\mathbf{y}}\times(-\hat{\mathbf{x}}) = +\hat{\mathbf{z}}$ (arah rambat sama!). Latihan: Apakah transformasi ini juga mempertahankan nilai vektor Poynting $\mathbf{S}$? (jawaban: ya, karena $\mathbf{E}'\times\mathbf{B}' = \mathbf{E}\times\mathbf{B}$).</p>
  <h4>Batas Cakupan</h4><p>Dualitas dengan sumber listrik-magnetik penuh ($\rho_e, \rho_m$) memerlukan simetri rotasi muatan yang sama.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali diskusi asimetri sumber pada Bab 6–7 dengan simetri indah vakum.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformasi dualitas $\theta = \pi/2$ adalah transformasi Lorentz kecepatan pengamat (keduanya berbeda: dualitas tidak mengubah ruang-waktu).</p>
  </details>
  <details>
  <summary><h3>C. Pandangan Sekilas ke Depan: Bentuk Kovarian Relativistik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara konseptual penyatuan keempat persamaan Maxwell menjadi dua persamaan tensor empat dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengenali korespondensi antara empat persamaan vektor 3D dan dua persamaan tensor $\partial_\mu F^{\mu\nu} = \mu_0 J^\nu$ serta identitas Bianchi.</p>
  <h4>Poin bahasan</h4><p>Dalam relativitas khusus, $\mathbf{E}$ dan $\mathbf{B}$ merupakan komponen satu objek tunggal: tensor medan elektromagnetik antisimetris $F^{\mu\nu}$ berukuran $4\times 4$. Keempat persamaan Maxwell menyatu menjadi hanya dua persamaan kovarian Lorentz: (1) persamaan tak homogen $\partial_\mu F^{\mu\nu} = \mu_0 J^\nu$ (memuat Gauss listrik & Ampère–Maxwell), dan (2) persamaan homogen $\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0$ (memuat Gauss magnet & Faraday). (Rujukan: Jackson 1999; Griffiths 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Tensor medan $F^{\mu\nu}$; empat-arus $J^\nu = (c\rho, \mathbf{J})$; invarian Lorentz $E^2 - c^2 B^2$ dan $\mathbf{E}\cdot\mathbf{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat bahwa ini hanya pratinjau konseptual untuk memotivasi bahwa persamaan Maxwell sudah kompatibel dengan relativitas khusus sejak lahirnya tanpa modifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk gelombang bidang di ruang hampa, kedua invarian Lorentz bernilai nol: $E^2 - c^2 B^2 = 0$ dan $\mathbf{E}\cdot\mathbf{B} = 0$. Artinya, tidak ada pengamat inersia di alam semesta yang dapat melihat gelombang cahaya berhenti atau menjadi medan listrik/magnet murni. Latihan: Dapatkah sebuah medan elektrostatik murni ($\mathbf{B} = 0, \mathbf{E} \neq 0$) tampak sebagai medan magnet murni di kerangka inersia lain? (jawaban: tidak, karena invarian $E^2 - c^2 B^2 \gt 0$ harus selalu bernilai positif di semua kerangka).</p>
  <h4>Batas Cakupan</h4><p>Aljabar indeks tensor kovarian dan transformasi Lorentz penuh dibahas pada rumpun <em>Elektrodinamika Relativistik</em>.</p>
  <h4>Keterkaitan</h4><p>Menegaskan konsistensi relativistik teori Maxwell dengan latar belakang fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan Maxwell harus direvisi setelah Einstein menemukan relativitas khusus pada 1905 (yang direvisi Einstein adalah mekanika Newton, bukan Maxwell).</p>
  </details>
  <details>
  <summary><h3>D. Daftar Periksa Kompetensi Analisis Medan Maxwell (Siap ke Buku Berikutnya)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi diri lintas seluruh 18 bab buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu mengaudit penguasaan mandiri dari notasi vektor hingga gelombang elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Sebelum melangkah ke formulasi potensial, peserta sepatutnya mampu: (1) menuliskan keempat persamaan integral & diferensial beserta satuan SI CODATA 2022, (2) menerapkan hukum Gauss listrik/magnet dan Ampère–Maxwell pada geometri simetris, (3) menjelaskan peran arus perpindahan dan persamaan kontinuitas, (4) menerapkan syarat batas medium, serta (5) menurunkan persamaan gelombang dan vektor Poynting. (Rujukan: Griffiths 2023; Purcell & Morin 2013).</p>
  <h4>Definisi &amp; notasi</h4><p>Instrumen evaluasi diri 5 domain kompetensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji mandiri tanpa catatan: ambil kertas kosong, tulis keempat persamaan dari ingatan, lalu turunkan kontinuitas dan $c = 1/\sqrt{\mu_0\varepsilon_0}$ dalam waktu 10 menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Seorang pembaca yang mampu mengerjakan perhitungan $E(r)$ silinder, $B(r)$ kapasitor bundar, $D_\perp/E_\parallel$ antarmuka kaca, dan $E_0/B_0 = c$ pada intensitas surya $1361\text{ W m}^{-2}$ telah mencapai seluruh capaian praktis Buku 02. Latihan: Bagian mana dari empat persamaan yang paling langsung memunculkan sifat non-konservatif $\mathbf{E}$? (jawaban: hukum Faraday $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$).</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti bank soal ujian komprehensif elektrodinamika universitas.</p>
  <h4>Keterkaitan</h4><p>Mengonsolidasikan capaian belajar sebelum perpindahan ke buku lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke potensial gauge di Buku 03 sebelum benar-benar menguasai bentuk diferensial dan arti fisis $\nabla\cdot$ serta $\nabla\times$.</p>
  </details>
  <details>
  <summary><h3>E. Peta Jembatan ke Buku 03 (Potensial) dan Buku 04 (Gaya Lorentz)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas cakupan tegas yang memisahkan Buku 02 dari dua buku tetangganya dalam rumpun yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta mampu memetakan konsep lanjutan mana yang akan dituntaskan di Buku 03 dan Buku 04.</p>
  <h4>Poin bahasan</h4><p>Buku 02 menuntaskan <em>apa itu</em> empat persamaan medan Maxwell dan bagaimana medan merambat. Dua pertanyaan besar berikutnya langsung diserahkan kepada buku tetangga: (1) <strong>Buku 03</strong> (<em>Potensial Skalar dan Vektor: Senjata Tersembunyi</em>) menggunakan $\nabla\cdot\mathbf{B} = 0$ dan Faraday untuk memperkenalkan $V, \mathbf{A}$, transformasi gauge Lorenz/Coulomb, serta potensial teretardasi; (2) <strong>Buku 04</strong> (<em>Gaya Lorentz dan Gerak Muatan: Lintasan di dalam Medan</em>) memadukan medan Maxwell dengan $\mathbf{F} = q(\mathbf{E} + \mathbf{v}\times\mathbf{B})$ untuk menghitung lintasan partikel bermuatan. (Rujukan: Griffiths 2023; Jackson 1999).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan antar-buku rumpun <em>Elektrodinamika Klasik dan Relativistik</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta estafet: Buku 01 (sejarah pra-Maxwell) $\to$ Buku 02 (empat hukum Maxwell) $\to$ Buku 03 (potensial & gauge) $\to$ Buku 04 (gaya Lorentz & lintasan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dari Buku 02, pembaca sudah mengetahui bahwa $\nabla\cdot\mathbf{B} = 0$ menjamin adanya $\mathbf{A}$ dengan $\mathbf{B} = \nabla\times\mathbf{A}$. Di Buku 03, pembaca akan melihat bagaimana menambahkan $\nabla\chi$ pada $\mathbf{A}$ tidak mengubah $\mathbf{B}$ sama sekali (invariansi gauge). Latihan: Buku manakah yang akan menyelesaikan persoalan lintasan heliks elektron di dalam medan magnet seragam? (jawaban: Buku 04, karena berkaitan dengan dinamika gaya Lorentz).</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan persamaan gauge Lorenz, potensial Liénard–Wiechert, maupun penyelesaian lintasan siklotron di dalam Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 02 secara tuntas dan bersih tanpa tumpang tindih dengan buku tetangga.</p>
  <h4>Kesalahan umum</h4><p>Mengira keempat persamaan Maxwell sudah menceritakan keseluruhan elektrodinamika klasik tanpa menyertakan konsep potensial (Buku 03) dan gaya Lorentz (Buku 04).</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Maxwell, J. C. (1865). <em>A dynamical theory of the electromagnetic field</em>. <em>Philosophical Transactions of the Royal Society of London</em>, 155, 459–512. doi:10.1098/rstl.1865.0008.</li>
  <li>Dirac, P. A. M. (1931). <em>Quantised singularities in the electromagnetic field</em>. <em>Proceedings of the Royal Society A</em>, 133(821), 60–72. doi:10.1098/rspa.1931.0130.</li>
  <li>Jackson, J. D. (1999). <em>Classical Electrodynamics</em> (3rd ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-471-30932-1.</li>
  <li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (3rd ed.). Cambridge: Cambridge University Press. ISBN 978-1-107-01402-2. doi:10.1017/CBO9781139012973.</li>
  <li>Zangwill, A. (2013). <em>Modern Electrodynamics</em>. Cambridge: Cambridge University Press. ISBN 978-0-521-89697-9.</li>
  <li>Griffiths, D. J. (2023). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge: Cambridge University Press. ISBN 978-1-009-39775-9. doi:10.1017/9781009397735.</li>
  <li>CODATA 2022 / NIST (2024). <em>Fundamental Physical Constants: vacuum electric permittivity ($\varepsilon_0$), vacuum magnetic permeability ($\mu_0$), characteristic impedance of vacuum ($Z_0$), and speed of light in vacuum ($c$)</em>. National Institute of Standards and Technology.</li>
</ol>
