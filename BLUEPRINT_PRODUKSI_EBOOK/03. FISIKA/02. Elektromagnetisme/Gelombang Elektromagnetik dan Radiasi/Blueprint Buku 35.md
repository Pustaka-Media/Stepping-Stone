<h1>Antena: Mengirim dan Menerima Sinyal</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Antena dipole dan monopole; monopole vs dipole; impedance matching dan SWR; gain dan direktifitas; susunan antena (array) pengantar; propagasi ground wave vs sky wave; aplikasi FM, seluler, WiFi; keselamatan radiasi. TIDAK membahas gelombang mikro komunikasi secara detail (bidang 04 KELISTRIKAN), tidak membahas fisika bahan antena (milik rumpun EM dalam Bahan Dielektrik dan Magnetik di cabang ini)</p>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA | Cabang 02. Elektromagnetisme | Rumpun Gelombang Elektromagnetik dan Radiasi | No. 90 (Tab <code>03</code> baris 97) | 19 bab, 98 subbab.</p>

<p><strong>Daftar Pustaka Primer:</strong></p>
<ul>
  <li>[S-1] Balanis, C. A. (2016). <em>Antenna Theory: Analysis and Design</em> (4th ed.). John Wiley &amp; Sons. ISBN 978-1-118-64206-1. https://www.wiley.com/en-us/antenna-theory-analysis-and-design-4th-edition-p-9781118642061</li>
  <li>[S-2] Stutzman, W. L., &amp; Thiele, G. A. (2012). <em>Antenna Theory and Design</em> (3rd ed.). John Wiley &amp; Sons. ISBN 978-0-470-57664-9. https://www.wiley.com/en-us/antenna-theory-and-design-3rd-edition-p-9780470576649</li>
  <li>[S-3] Kraus, J. D., &amp; Marhefka, R. J. (2001). <em>Antennas for All Applications</em> (3rd ed.). McGraw-Hill. ISBN 978-0-07-232103-6. https://www.biblio.com/book/antennas-all-applications-3rd-international-edition/d/968313103</li>
  <li>[S-4] Pozar, D. M. (2012). <em>Microwave Engineering</em> (4th ed.). John Wiley &amp; Sons. ISBN 978-0-470-63155-3. https://www.wiley.com/en-us/microwave-engineering-4th-edition-p-9780470631553</li>
  <li>[S-5] ICNIRP. (2020). Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz). <em>Health Physics</em>, 118(5), 483–524. DOI: 10.1097/HP.0000000000001210. https://www.icnirp.org/cms/upload/publications/ICNIRPrfgdl2020.pdf</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Dasar Radiasi dan Peran Antena</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran antena sebagai transduser antara gelombang terpandu di saluran transmisi dan gelombang elektromagnetik ruang bebas tanpa menurunkan ulang teori Maxwell umum.</p>
  <details>
  <summary><h3>A. Mekanisme pelepasan medan dari muatan dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa arus tunak dan arus berkecepatan konstan tidak meradiasikan energi ke medan jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat fisik terjadinya radiasi elektromagnetik pada konduktor antena serta mengaitkannya dengan frekuensi osilasi arus [S-1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat percepatan muatan listrik sebagai pemicu radiasi elektromagnetik</li>
    <li>Peran variasi waktu arus bolak-balik pada kawat penghantar</li>
    <li>Pemisahan garis medan listrik dari sumber saat setengah siklus arus berbalik</li>
    <li>Perbandingan energi tersimpan (reaktif) dan energi terpancar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Muatan $q$ (C), percepatan $\mathbf{a}$ (m/s$^2$), arus waktu $I(t)$ (A), frekuensi sudut $\omega = 2\pi f$ (rad/s), dan panjang gelombang ruang bebas $\lambda = c/f$ (m) dengan $c = 299{,}792{,}458\text{ m/s}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk muatan titik yang dipercepat, komponen medan radiasi sebanding dengan $q a_\perp / (4\pi\varepsilon_0 c^2 r)$, meluruh sebagai $1/r$ dibandingkan komponen elektrostatik yang meluruh sebagai $1/r^2$ [S-1][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi AM $1\text{ MHz}$, $\lambda = 299{,}79\text{ m}$; pada FM $100\text{ MHz}$, $\lambda = 2{,}9979\text{ m}$. Latihan: hitung $\lambda$ untuk pita seluler $900\text{ MHz}$ ($0{,}3331\text{ m}$) dan WiFi $2{,}4\text{ GHz}$ ($0{,}1249\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mekanisme fisik dasar pelepasan gelombang pada kawat; derivasi formal potensial terhambat penuh dirujuk ke [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 1B tentang struktur saluran-ke-antena dan Bab 2 mengenai pembagian zona medan.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa arus searah (DC) yang besar sudah cukup menghasilkan radiasi gelombang radio.</p>
  </details>
  <details>
  <summary><h3>B. Antena sebagai transformator impedansi ruang bebas</h3></summary>
  <p><strong>Catatan:</strong> Memposisikan antena sebagai penghubung antara saluran transmisi dan impedansi intrinsik ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan antena sebagai elemen transdusi dua-arah yang menjembatani impedansi saluran dengan impedansi intrinsik $\eta_0$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran daya dari pemancar ke saluran transmisi lalu ke antena</li>
    <li>Konsep impedansi intrinsik ruang bebas $\eta_0 = 376{,}730\,\Omega$</li>
    <li>Transisi gelombang terpandu (TEM) menjadi gelombang merambat di udara</li>
    <li>Peran simetri dua arah antara mode pancar dan mode terima</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi intrinsik ruang bebas $\eta_0 = \sqrt{\mu_0/\varepsilon_0} \approx 376{,}730\,\Omega$, permeabilitas vakum $\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$, permitivitas vakum $\varepsilon_0 = 8{,}854\times 10^{-12}\text{ F/m}$, dan impedansi saluran $Z_0$ ($\Omega$) [S-1][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konseptual: (1) identifikasi $Z_0$ saluran (lazim $50\,\Omega$ atau $75\,\Omega$), (2) bandingkan dengan impedansi terminal antena $Z_A$, (3) evaluasi ketidakcocokan terhadap daya yang dilepaskan ke ruang bebas [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat lurus terbuka berujung tajam yang disambungkan langsung ke kabel koaksial $50\,\Omega$ memantulkan sebagian besar daya karena transisi impedansi tidak mulus. Latihan: bandingkan $\eta_0$ dengan $Z_0 = 50\,\Omega$ dan $75\,\Omega$ dalam bentuk rasio impedansi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain rangkaian pemancar aktif maupun penguat daya RF (ranah bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1A dan menjadi fondasi bagi Bab 4 (impedansi masukan) serta Bab 9–10 (penyesuaian impedansi).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan impedansi masukan antena $Z_A$ dengan impedansi intrinsik ruang bebas $376{,}73\,\Omega$.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan panjang fisik antena terhadap panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa ukuran antena menentukan efisiensi radiasi pada tiap pita frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran listrik antena $L/\lambda$ dan menjelaskan alasan praktis ukuran antena AM, FM, seluler, serta WiFi berbeda drastis [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang listrik $L/\lambda$ sebagai parameter tanpa dimensi utama</li>
    <li>Perbandingan skala fisik dari AM hingga WiFi 5 GHz</li>
    <li>Konsekuensi antena yang terlalu kecil secara listrik ($L \ll \lambda$)</li>
    <li>Alasan penggunaan antena resonan mendekati $\lambda/2$ atau $\lambda/4$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang fisik $L$ (m), panjang gelombang $\lambda = c/f$ (m), dan panjang listrik $L_e = L/\lambda$ (tanpa dimensi) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lambda = c/f$ lalu evaluasi $L/2 = \lambda/2$ (dipol) dan $L/4 = \lambda/4$ (monopole). Kriteria resonansi kawat tipis pertama muncul di sekitar $L \approx 0{,}47\lambda$ hingga $0{,}49\lambda$ karena efek ujung [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel skala: AM $1\text{ MHz}$ ($\lambda/4 = 74{,}95\text{ m}$), FM $100\text{ MHz}$ ($\lambda/2 = 1{,}499\text{ m}$), seluler $1{,}8\text{ GHz}$ ($\lambda/4 = 4{,}16\text{ cm}$), WiFi $5{,}0\text{ GHz}$ ($\lambda/4 = 1{,}50\text{ cm}$). Latihan: hitung panjang $\lambda/4$ pada frekuensi $10\text{ MHz}$ ($7{,}49\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik miniaturisasi berbasis metamaterial atau substrat dielektrik tinggi (milik rumpun EM dalam Bahan Dielektrik dan Magnetik).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Bab 6 (dipol), Bab 7 (monopole), dan Bab 16–17 (aplikasi praktis).</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang antena hanya dari rumus ideal tanpa mengingat faktor pemendekan kecepatan rambat di konduktor nyata.</p>
  </details>
  <details>
  <summary><h3>D. Potensial vektor magnetik sebagai jembatan analisis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep potensial vektor magnetik $\mathbf{A}$ sebagai alat bantu hitung medan radiasi antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan peran potensial vektor $\mathbf{A}$ dalam memetakan distribusi arus antena $I(z')$ ke medan pancar $\mathbf{E}$ dan $\mathbf{H}$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur perhitungan dari arus sumber $\mathbf{J}$ ke $\mathbf{A}$ lalu ke medan $\mathbf{E},\mathbf{H}$</li>
    <li>Pengertian faktor waktu terhambat (retarded time) $t - R/c$</li>
    <li>Aproksimasi jarak $R \approx r - r'\cos\psi$ untuk fasa dan $R \approx r$ untuk amplitudo</li>
    <li>Pembedaan komponen medan magnetik dan medan listrik di medan jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Potensial vektor magnetik $\mathbf{A}$ (Wb/m), kerapatan arus $\mathbf{J}$ (A/m$^2$), bilangan gelombang $k = 2\pi/\lambda$ (rad/m), dan jarak sumber-pengamat $R = |\mathbf{r}-\mathbf{r}'|$ (m) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus linier sepanjang sumbu $z$: $\mathbf{A}(r) \approx \hat{\mathbf{z}}\,\frac{\mu_0 e^{-jkr}}{4\pi r}\int I(z') e^{jk z' \cos\theta}\,dz'$ pada medan jauh [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipol $100\text{ MHz}$ ($k = 2{,}096\text{ rad/m}$) panjang $L = 1{,}5\text{ m}$, beda fasa maksimum antara pusat dan ujung adalah $k(L/2) = \pi/2\text{ rad}$. Latihan: hitung $k$ pada WiFi $2{,}4\text{ GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan aproksimasi medan jauh dan bukan solusi numerik Method of Moments (MoM) yang dirujuk ke [S-1][S-2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi Bab 2 (zona medan) dan Bab 6 (dipol Hertzian serta dipol $\lambda/2$).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda fasa $e^{jkz'\cos\theta}$ pada integran arus ketika menghitung medan jauh antena panjang.</p>
  </details>
  <details>
  <summary><h3>E. Peta klasifikasi antena dan ruang lingkup buku</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta taksonomi antena kawat, susunan, dan batas kajian agar pembaca tidak melompat ke fisika bahan atau gelombang mikro lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengelompokkan jenis antena yang dikaji dalam buku ini serta membedakannya dari topik bidang 04 KELISTRIKAN dan rumpun bahan EM [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antena kawat dasar: dipol pendek, dipol $\lambda/2$, monopole $\lambda/4$</li>
    <li>Susunan antena (array) linier sebagai pengantar pengarah berkas</li>
    <li>Cakupan propagasi gelombang permukaan dan gelombang langit</li>
    <li>Batas eksplisit terhadap gelombang mikro komunikasi dan fisika bahan antena</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Taksonomi antena kawat, antena apertur, antena susunan, frekuensi kerja HF/VHF/UHF/SHF, dan aplikasi siaran, seluler, serta WiFi [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan bab: tentukan frekuensi kerja ($f$), identifikasi jenis elemen (tunggal vs array), periksa kebutuhan penyesuaian impedansi ($Z_A \to Z_0$), evaluasi propagasi, lalu verifikasi batas keselamatan paparan RF [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemetaan: router rumah $2{,}4\text{ GHz}$ memakai monopole/dipol kecil (Bab 7, 17); pemancar radio AM memakai monopole besar dengan ground wave (Bab 7, 14). Latihan: petakan antena stasiun FM $100\text{ MHz}$ ke bab terkait.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas desain pandu gelombang, horn, maupun mikrostrip komunikasi gelombang mikro secara detail (bidang 04 KELISTRIKAN), dan tidak membahas fisika bahan dielektrik/magnetik antena.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta jalan seluruh Bab 2–19 buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan klasifikasi frekuensi pita radio dengan kategori mekanisme radiasi fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Daerah Medan Dekat, Fresnel, dan Medan Jauh (Fraunhofer)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan transisi pola medan dari wilayah reaktif dekat antena hingga gelombang bidang kuasi-TEM di medan jauh.</p>
  <details>
  <summary><h3>A. Kriteria batas zona medan antena</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ketiga zona ruang di sekitar antena berdasarkan ukuran maksimum $D$ dan panjang gelombang $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas zona medan dekat reaktif, zona Fresnel (medan dekat meradiasi), dan zona Fraunhofer (medan jauh) [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi batas medan dekat reaktif $R &lt; 0{,}62\sqrt{D^3/\lambda}$</li>
    <li>Rentang medan dekat meradiasi (Fresnel) $0{,}62\sqrt{D^3/\lambda} \le R &lt; 2D^2/\lambda$</li>
    <li>Kriteria medan jauh (Fraunhofer) $R \ge 2D^2/\lambda$</li>
    <li>Syarat tambahan $R \gg D$ dan $R \gg \lambda$ untuk antena kecil secara listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dimensi maksimum antena $D$ (m), panjang gelombang $\lambda$ (m), jarak radial pengamat $R$ (m), dan jarak Fraunhofer $R_{\text{ff}}$ (m) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $R_1 = 0{,}62\sqrt{D^3/\lambda}$ dan $R_{\text{ff}} = 2D^2/\lambda$. Untuk antena dengan $D &lt; \lambda$, pastikan tetap memenuhi $R &gt; 2\lambda$ agar komponen medan $1/r^2$ dan $1/r^3$ dapat diabaikan [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi: dipol FM $100\text{ MHz}$ ($D=1{,}5\text{ m}, \lambda=2{,}9979\text{ m}$) memiliki $R_{\text{ff}} = 1{,}501\text{ m}$; antena seluler BTS $1{,}8\text{ GHz}$ ($D=1{,}2\text{ m}$) memiliki $R_{\text{ff}} = 17{,}292\text{ m}$; dipol WiFi $2{,}4\text{ GHz}$ ($D=0{,}0625\text{ m}$) memiliki $R_{\text{ff}} = 0{,}063\text{ m}$. Latihan: hitung $R_{\text{ff}}$ untuk panel $D=0{,}6\text{ m}$ pada $2{,}4\text{ GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Batas $2D^2/\lambda$ mengasumsikan galat fasa maksimum $\pi/8\text{ rad}$ ($22{,}5^\circ$) pada tepi apertur [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi Bab 3 (pola radiasi hanya terdefinisi baku di medan jauh) dan Bab 18 (pengukuran keselamatan paparan RF).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus gain dan kerapatan daya medan jauh $P_t G / (4\pi R^2)$ pada jarak beberapa sentimeter di depan antena BTS besar.</p>
  </details>
  <details>
  <summary><h3>B. Sifat fisik medan dekat reaktif</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dominasi energi tersimpan medan listrik dan magnetik di sekitar kawat antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku fase antara $\mathbf{E}$ dan $\mathbf{H}$ di medan dekat reaktif dari gelombang merambat bebas [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi suku peluruhan $1/r^2$ dan $1/r^3$ pada jarak sangat dekat</li>
    <li>Beda fasa kuadratur ($90^\circ$) antara komponen reaktif $\mathbf{E}$ dan $\mathbf{H}$</li>
    <li>Pengaruh benda konduktor dan tubuh manusia terhadap impedansi antena di zona ini</li>
    <li>Implikasi kopling kapasitif dan induktif terhadap pergeseran frekuensi resonansi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Komponen radial $E_r$ (V/m), rapat fluks energi reaktif (J/m$^3$), dan impedansi gelombang lokal $Z_w = |E_\perp / H_\perp|$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dipol listrik pendek, $Z_w &gt; \eta_0$ di medan dekat (dominan medan listrik), sedangkan untuk loop magnetik kecil, $Z_w &lt; \eta_0$ (dominan medan magnetik). Saat $kr \gg 1$, keduanya konvergen ke $\eta_0 = 376{,}73\,\Omega$ [S-1][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f = 100\text{ MHz}$ ($k = 2{,}096\text{ rad/m}$), jarak $r = 0{,}1\text{ m}$ memberi $kr = 0{,}21 \ll 1$, sehingga berada kuat di zona reaktif. Latihan: pada jarak berapa $kr = 1$ untuk WiFi $2{,}4\text{ GHz}$ ($r = 1{,}99\text{ cm}$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transfer daya nirkabel induktif jarak dekat (ranah rangkaian kopling magnetik bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sensitivitas frekuensi pada Bab 6 dan interaksi tubuh pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rapat daya radiasi aktif menggunakan $E^2/\eta_0$ ketika pengukuran dilakukan di medan dekat reaktif.</p>
  </details>
  <details>
  <summary><h3>C. Wilayah transisi Fresnel dan perubahan pola</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bentuk pola radiasi masih bergantung pada jarak di zona Fresnel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan lobus utama dan lobus samping saat pengamat bergerak melewati wilayah Fresnel menuju Fraunhofer [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh suku kuadratik fasa $(r')^2 / (2r)$ pada integral radiasi</li>
    <li>Ketiadaan bentuk pola radiasi yang tetap (invarian jarak) di zona Fresnel</li>
    <li>Pendalaman nol (null filling) dan pelebaran lobus utama dibandingkan medan jauh</li>
    <li>Keterbatasan pengukuran laboratorium kecil untuk antena berdimensi besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat fasa kuadratik $\Delta\phi = k D^2 / (8R)$ (rad) dan parameter Fresnel $F = R\lambda / D^2$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\Delta\phi = \pi D^2 / (4\lambda R)$. Saat $R = 2D^2/\lambda$, diperoleh $\Delta\phi = \pi/8\text{ rad}$ ($22{,}5^\circ$) sebagai ambang praktis medan jauh [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena panel $1{,}8\text{ GHz}$ sepanjang $D=1{,}2\text{ m}$ diukur pada $R=5\text{ m}$, galat fasa kuadratiknya $\Delta\phi = 1{,}358\text{ rad}$ ($77{,}8^\circ$), jauh melampaui ambang $22{,}5^\circ$. Latihan: hitung galat fasa pada $R = 10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik transformasi near-field ke far-field berbasis pemindaian planar lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A dan Bab 19 (pengukuran pola radiasi antena).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil ukur direktifitas di zona Fresnel selalu identik dengan spesifikasi lembar data medan jauh.</p>
  </details>
  <details>
  <summary><h3>D. Struktur gelombang bidang lokal di medan jauh</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan sifat ortogonal $\mathbf{E}$, $\mathbf{H}$, dan arah rambat $\hat{\mathbf{r}}$ pada jarak Fraunhofer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar medan magnetik $\mathbf{H}$ dan vektor Poynting rata-rata dari medan listrik $\mathbf{E}$ di zona medan jauh [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat gelombang bidang lokal (TEM) dengan $E_r \approx 0$ dan $H_r \approx 0$</li>
    <li>Hubungan fasa sefasa antara $\mathbf{E}$ dan $\mathbf{H}$ melalui $\eta_0$</li>
    <li>Peluruhan amplitudo sebagai $1/r$ dan kerapatan daya sebagai $1/r^2$</li>
    <li>Rumus vektor Poynting rata-rata waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik rms $E_{\text{rms}}$ (V/m), medan magnetik rms $H_{\text{rms}}$ (A/m), kerapatan daya rata-rata $S$ (W/m$^2$), dan $\eta_0 = 376{,}730\,\Omega$ [S-1][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di medan jauh: $\mathbf{H} = (\hat{\mathbf{r}} \times \mathbf{E})/\eta_0$ dan kerapatan daya $S = \frac{1}{2\eta_0}|\mathbf{E}_0|^2 = E_{\text{rms}}^2/\eta_0 = \eta_0 H_{\text{rms}}^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk BTS $20\text{ W}$ dengan gain $15\text{ dBi}$ ($31{,}62$) pada $R=10\text{ m}$ (mendekati medan jauh), $S = 0{,}503\text{ W/m}^2$ dan $E_{\text{rms}} = \sqrt{\eta_0 S} = 13{,}77\text{ V/m}$. Latihan: hitung $H_{\text{rms}}$ ($0{,}0365\text{ A/m}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada medium ruang bebas/udara tak merugi di wilayah medan jauh.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 3 (intensitas radiasi), Bab 11 (Friis), dan Bab 18 (batas paparan ICNIRP).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan nilai puncak $E_0$ dan nilai efektif $E_{\text{rms}}$ sehingga hasil daya meleset faktor 2.</p>
  </details>
  <details>
  <summary><h3>E. Intensitas radiasi dan kerapatan daya sudut</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan besaran $U(\theta,\phi)$ yang tidak bergantung pada jarak $r$ untuk menggambarkan distribusi sudut daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan total daya teradiasi $P_{\text{rad}}$ dari fungsi intensitas radiasi $U(\theta,\phi)$ melalui integral ruang sudut [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi intensitas radiasi $U(\theta,\phi) = r^2 S(r,\theta,\phi)$</li>
    <li>Satuan watt per steradian (W/sr) dan independensinya terhadap jarak</li>
    <li>Integral total daya teradiasi $P_{\text{rad}} = \iint U(\theta,\phi)\,d\Omega$</li>
    <li>Konsep radiator isotropik ideal sebagai acuan pembanding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Intensitas radiasi $U$ (W/sr), elemen ruang sudut $d\Omega = \sin\theta\,d\theta\,d\phi$ (sr), dan daya teradiasi $P_{\text{rad}}$ (W) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk radiator isotropik, $U_0 = P_{\text{rad}} / (4\pi)$. Secara umum, $P_{\text{rad}} = \int_0^{2\pi}\int_0^\pi U(\theta,\phi)\sin\theta\,d\theta\,d\phi$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah antena memancarkan $P_{\text{rad}} = 10\text{ W}$ secara isotropik, maka $U_0 = 10/(4\pi) = 0{,}796\text{ W/sr}$. Jika $U(\theta,\phi) = U_m\sin^2\theta$ (dipol pendek), maka $P_{\text{rad}} = (8\pi/3)U_m$. Latihan: buktikan faktor $8\pi/3$ dengan integrasi trigonometri.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kondisi medan jauh tempat $r^2 S$ konstan terhadap $r$.</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi langsung pembilang dan penyebut direktifitas pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor Jacobian $\sin\theta$ saat mengintegralkan $U(\theta,\phi)$ dalam koordinat bola.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Parameter Utama: Pola Radiasi, Direktifitas, dan Gain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun bahasa standar untuk membandingkan kinerja sudut antena, mulai dari lebar berkas hingga selisih antara direktifitas dan gain.</p>
  <details>
  <summary><h3>A. Pola radiasi medan, daya, dan bidang E/H</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca grafik polar dan kartesius antena pada bidang utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pola medan ternormalisasi, pola daya linier, dan pola desibel serta mengenali bidang E dan bidang H [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola medan $|E(\theta,\phi)|/E_{\max}$ vs pola daya ternormalisasi</li>
    <li>Definisi bidang E (memuat vektor $\mathbf{E}$ dan arah radiasi maksimum)</li>
    <li>Definisi bidang H (memuat vektor $\mathbf{H}$ dan ortogonal terhadap bidang E)</li>
    <li>Konversi skala linier ke skala logaritmik desibel ($20\log_{10}$ vs $10\log_{10}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pola medan ternormalisasi $F(\theta,\phi)$, pola daya $F^2(\theta,\phi)$, koordinat elevasi $\theta$, dan azimut $\phi$ (rad atau derajat) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke dB: untuk pola medan $F_{\text{dB}} = 20\log_{10}|F|$; untuk pola daya $P_{\text{dB}} = 10\log_{10}(F^2) = 20\log_{10}|F|$. Titik setengah daya berada pada $F = 1/\sqrt{2} \approx 0{,}707$ atau $-3\text{ dB}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dipol setengah gelombang, bidang E membentuk angka delapan ($F(\theta) \approx \cos(\frac{\pi}{2}\cos\theta)/\sin\theta$), sedangkan bidang H berupa lingkaran sempurna (omnidireksional). Latihan: tentukan nilai $F_{\text{dB}}$ saat daya turun menjadi $25\%$ ($-6{,}02\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi bola 3D berbasis berkas CAD/HFSS.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi Bab 3B (lebar berkas dan lobus samping) serta Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa antena omnidireksional memancar sama kuat ke segala arah 3D seperti radiator isotropik.</p>
  </details>
  <details>
  <summary><h3>B. Lobus utama, lobus samping, HPBW, dan FNBW</h3></summary>
  <p><strong>Catatan:</strong> Menguantifikasi ketajaman berkas dan kebocoran energi ke arah tak diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lebar berkas setengah daya (HPBW), lebar berkas antar-nol pertama (FNBW), dan rasio lobus samping (SLL) dari pola radiasi [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi lobus utama (main lobe), lobus samping (side lobe), dan lobus belakang (back lobe)</li>
    <li>Definisi HPBW pada level $-3\text{ dB}$ dan FNBW di antara dua nol pertama</li>
    <li>Rasio lobus samping (SLL) dan rasio depan-ke-belakang (F/B ratio)</li>
    <li>Kompromi antara ketajaman berkas dan tingkat interferensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>HPBW ($^\circ$), FNBW ($^\circ$), SLL (dB), dan F/B ratio (dB) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut $\theta_1, \theta_2$ saat $F^2(\theta) = 0{,}5$ sehingga $\text{HPBW} = |\theta_2 - \theta_1|$. Hitung $\text{SLL} = 10\log_{10}(P_{\text{samping}}/P_{\text{utama}})$ (dB, lazimnya bernilai negatif) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dipol pendek ($F=\sin\theta$), setengah daya terjadi pada $\sin\theta = 1/\sqrt{2}$ yaitu $\theta=45^\circ$ dan $135^\circ$, sehingga $\text{HPBW} = 90^\circ$ dan $\text{FNBW} = 180^\circ$. Untuk dipol $\lambda/2$, $\text{HPBW} \approx 78^\circ$. Latihan: hitung HPBW jika $F(\theta)=\cos\theta$.</p>
  <h4>Batas Cakupan</h4><p>Definisi standar mengikuti IEEE Standard Definitions of Terms for Antennas [S-1].</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali saat mengevaluasi penyempitan berkas pada susunan antena (Bab 12–13).</p>
  <h4>Kesalahan umum</h4><p>Membaca titik setengah daya pada $-6\text{ dB}$ alih-alih $-3\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>C. Direktifitas sebagai ukuran konsentrasi sudut murni</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan direktifitas $D$ tanpa memperhitungkan rugi-rugi ohmik atau ketidakcocokan impedansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung direktifitas maksimum $D_0$ secara eksak lewat integral pola maupun aproksimasi Kraus [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio intensitas radiasi maksimum terhadap rata-rata isotropik</li>
    <li>Perhitungan eksak $D_0 = 4\pi U_{\max}/P_{\text{rad}}$</li>
    <li>Konsep sudut ruang berkas efektif $\Omega_A$</li>
    <li>Aproksimasi cepat Kraus untuk antena berberkas sempit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Direktifitas linier $D_0$ (tanpa dimensi), direktifitas dalam dBi, dan sudut ruang berkas $\Omega_A$ (sr) [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Eksak: $D_0 = \frac{4\pi}{\Omega_A}$ dengan $\Omega_A = \iint F^2(\theta,\phi)\sin\theta\,d\theta\,d\phi$. Aproksimasi Kraus: $D_0 \approx \frac{41{,}253}{\Theta_{1d}\Theta_{2d}}$ dengan HPBW dalam derajat [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol Hertzian: $\Omega_A = 8\pi/3$, maka $D_0 = 1{,}5$ ($1{,}76\text{ dBi}$). Dipol $\lambda/2$: $D_0 = 1{,}643$ ($2{,}16\text{ dBi}$). Monopole $\lambda/4$ di atas bidang konduktor sempurna tak hingga: $D_0 = 3{,}286$ ($5{,}17\text{ dBi}$). Latihan: uji rumus Kraus untuk panel dengan HPBW $60^\circ \times 12^\circ$ ($D_0 \approx 57{,}3$ atau $17{,}6\text{ dBi}$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Kraus hanya akurat untuk berkas utama tunggal yang cukup sempit dengan lobus samping rendah [S-3].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi gain (Bab 3D) dan apertur efektif (Bab 11A).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi Kraus untuk antena omnidireksional lebar yang menghasilkan galat puluhan persen.</p>
  </details>
  <details>
  <summary><h3>D. Gain daya, gain terealisasi, dBi, dan dBd</h3></summary>
  <p><strong>Catatan:</strong> Membedakan direktifitas geometris dari gain yang telah memasukkan rugi konduksi dan pantulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gain $G$, gain terealisasi $G_{\text{real}}$, serta mengonversi nilai antara dBi dan dBd secara tepat [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $G = e_{cd} D$ melalui efisiensi radiasi $e_{cd}$</li>
    <li>Gain terealisasi $G_{\text{real}} = (1 - |\Gamma|^2) G$ akibat ketidakcocokan impedansi</li>
    <li>Perbedaan acuan isotropik (dBi) dan acuan dipol $\lambda/2$ (dBd)</li>
    <li>Membaca spesifikasi gain pada katalog antena FM, seluler, dan WiFi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi radiasi $e_{cd}$, koefisien refleksi $\Gamma$, gain linier $G$, dBi, dan dBd [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$G = e_{cd} D$, $G_{\text{real}} = (1-|\Gamma|^2) e_{cd} D$. Konversi eksak: $G(\text{dBi}) = G(\text{dBd}) + 2{,}15\text{ dB}$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah antena memiliki $D = 10\text{ dBi}$, $e_{cd} = 0{,}85$ ($-0{,}71\text{ dB}$), dan $|\Gamma| = 0{,}2$ ($-0{,}18\text{ dB}$), maka $G = 9{,}29\text{ dBi}$ dan $G_{\text{real}} = 9{,}12\text{ dBi}$. Latihan: ubah gain antena siaran $6\text{ dBd}$ menjadi dBi ($8{,}15\text{ dBi}$).</p>
  <h4>Batas Cakupan</h4><p>Antena pasif tidak pernah menciptakan daya baru; gain hanya redistribusi sudut dari daya yang tersedia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C dengan efisiensi (Bab 4C), mismatch loss (Bab 9C), dan persamaan Friis (Bab 11C).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan direktifitas simulasi tanpa rugi dengan gain terukur, atau lupa menambahkan $2{,}15\text{ dB}$ saat konversi dBd ke dBi.</p>
  </details>
  <details>
  <summary><h3>E. Bandwidth antena dan batas Q Chu-Harrington</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rentang frekuensi kerja antena dari sisi impedansi maupun pola radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bandwidth fraksional dan memahami keterbatasan intrinsik antena yang sangat kecil secara listrik [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bandwidth impedansi (lazimnya SWR $\le 2$ atau $S_{11} \le -10\text{ dB}$)</li>
    <li>Perbedaan bandwidth pola radiasi dan bandwidth impedansi</li>
    <li>Pengantar faktor kualitas $Q$ antena dan rasio $BW \propto 1/Q$</li>
    <li>Implikasi batas fundamental ukuran listrik terhadap bandwidth</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi batas bawah $f_L$, batas atas $f_H$, frekuensi tengah $f_0$, bandwidth fraksional $FBW$, dan faktor kualitas $Q$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pita sempit: $FBW = \frac{f_H - f_L}{f_0} \times 100\%$. Untuk pita sangat lebar dipakai rasio $f_H / f_L$. Hubungan pendekatan: $FBW \approx \frac{\text{SWR}-1}{Q\sqrt{\text{SWR}}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena WiFi yang beroperasi pada $2{,}400\text{–}2{,}4835\text{ GHz}$ memiliki $f_0 = 2{,}44175\text{ GHz}$ dan $FBW = 3{,}42\%$. Latihan: hitung $FBW$ pita siaran FM $88\text{–}108\text{ MHz}$ ($20{,}4\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori optimasi antena ultra-wideband (UWB) maupun sintesis metamaterial.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pada Bab 8 (perbandingan dipol tipis vs tebal) dan Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan panjang kawat tunggal selalu memperlebar bandwidth tanpa menggeser pola radiasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Impedansi Masukan, Resistansi Radiasi, dan Efisiensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah model rangkaian ekuivalen antena di terminal catu agar pembaca memahami ke mana daya pemancar mengalir.</p>
  <details>
  <summary><h3>A. Impedansi masukan kompleks $Z_A = R_A + jX_A$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan komponen resistif dan reaktif pada terminal antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan impedansi antena menjadi resistansi radiasi, resistansi rugi, dan reaktansi penyimpanan energi [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model rangkaian seri ekuivalen $Z_A = (R_r + R_L) + jX_A$</li>
    <li>Kondisi resonansi antena ketika $X_A = 0$</li>
    <li>Perilaku kapasitif ($X_A &lt; 0$) di bawah frekuensi resonansi dan induktif ($X_A &gt; 0$) di atasnya</li>
    <li>Pengaruh diameter kawat dan lingkungan sekitar terhadap $Z_A$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi antena $Z_A$ ($\Omega$), resistansi radiasi $R_r$ ($\Omega$), resistansi rugi ohmik $R_L$ ($\Omega$), dan reaktansi $X_A$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya radiasi $P_{\text{rad}} = \frac{1}{2}|I_0|^2 R_r$ dan daya hilang panas $P_{\text{loss}} = \frac{1}{2}|I_0|^2 R_L$ untuk arus puncak $I_0$ di terminal catu [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol setengah gelombang ideal panjang tepat $0{,}5\lambda$ memiliki $Z_A \approx 73{,}13 + j42{,}5\,\Omega$; dengan memendekkan menjadi sekitar $0{,}475\lambda$, reaktansi turun ke $j0$ (resonan). Latihan: hitung $P_{\text{rad}}$ bila $I_0 = 1\text{ A}$ dan $R_r = 73{,}13\,\Omega$ ($36{,}57\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan terminal catu tunggal tanpa efek saling kopling antar-elemen array.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 9 (koefisien refleksi $\Gamma$) dan Bab 10 (penyesuaian impedansi).</p>
  <h4>Kesalahan umum</h4><p>Mengira resistansi radiasi $R_r$ dapat diukur menggunakan multimeter DC.</p>
  </details>
  <details>
  <summary><h3>B. Efek kulit dan resistansi rugi konduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana arus frekuensi tinggi terkonsentrasi di permukaan kawat antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman kulit $\delta_s$ dan resistansi rugi $R_L$ konduktor silinder pada frekuensi radio [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsentrasi arus RF pada lapisan permukaan tipis (skin effect)</li>
    <li>Ketergantungan $\delta_s$ terhadap frekuensi $f$ dan konduktivitas $\sigma$</li>
    <li>Dampak rugi ohmik terutama pada antena kecil secara listrik</li>
    <li>Perbedaan konduktor tembaga, aluminium, dan air laut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman kulit $\delta_s$ (m), konduktivitas $\sigma$ (S/m), resistansi permukaan $R_s = 1/(\sigma\delta_s)$ ($\Omega/\text{sq}$), dan jari-jari kawat $a$ (m) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\delta_s = \sqrt{\frac{2}{2\pi f \mu_0 \sigma}} = \frac{1}{\sqrt{\pi f \mu_0 \sigma}}$. Untuk kawat distribusi arus segitiga/seragam panjang $L$, $R_L \approx \frac{L}{2\pi a} R_s$ (atau setengahnya untuk profil arus sinus/segitiga) [S-1][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Tembaga ($\sigma = 5{,}8\times 10^7\text{ S/m}$): pada FM $100\text{ MHz}$, $\delta_s = 6{,}609\,\mu\text{m}$; pada WiFi $2{,}4\text{ GHz}$, $\delta_s = 1{,}349\,\mu\text{m}$. Latihan: bandingkan $\delta_s$ air laut ($\sigma=4\text{ S/m}$) dan tanah kering ($\sigma=10^{-3}\text{ S/m}$) pada $1\text{ MHz}$ ($0{,}252\text{ m}$ vs $15{,}92\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerugian dielektrik substrat PCB antena mikrostrip secara detail.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan numerik untuk Bab 4C (efisiensi radiasi) dan Bab 14 (penetrasi ground wave).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus hambatan DC $R = L/(\sigma A)$ untuk antena RF.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi radiasi $e_{cd}$ dan efisiensi total $e_0$</h3></summary>
  <p><strong>Catatan:</strong> Mengukur fraksi daya masukan yang benar-benar teradiasi ke ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi radiasi $e_{cd}$ dan efisiensi total $e_0$ beserta pengaruhnya terhadap performa antena pendek [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $e_{cd} = R_r / (R_r + R_L)$ sebagai tolok ukur rugi ohmik</li>
    <li>Efisiensi pantulan $e_r = 1 - |\Gamma|^2$</li>
    <li>Efisiensi total $e_0 = e_r e_{cd}$</li>
    <li>Mengapa dipol Hertzian memiliki efisiensi sangat buruk dibandingkan dipol $\lambda/2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi radiasi $e_{cd}$, efisiensi refleksi $e_r$, efisiensi total $e_0$, $R_r$ ($\Omega$), dan $R_L$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$e_{cd} = \frac{R_r}{R_r + R_L}$, $e_r = 1 - |\Gamma|^2$, dan $e_0 = e_r e_{cd} = (1 - |\Gamma|^2)\frac{R_r}{R_r+R_L}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol Hertzian dengan $L/\lambda = 0{,}01$ memiliki $R_r = 0{,}0790\,\Omega$. Bila $R_L = 0{,}5\,\Omega$, efisiensi radiasinya hanya $e_{cd} = 13{,}6\%$ ($-8{,}65\text{ dB}$). Sebaliknya dipol $\lambda/2$ ($R_r = 73{,}13\,\Omega, R_L = 0{,}5\,\Omega$) mencapai $e_{cd} = 99{,}3\%$. Latihan: hitung $e_0$ jika $|\Gamma|=0{,}2$ dan $e_{cd}=0{,}90$ ($86{,}4\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi termal pada jaringan penyesuai eksternal kecuali ditambahkan sebagai faktor terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A–B ke gain terealisasi pada Bab 3D dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efisiensi radiasi tinggi otomatis berarti efisiensi total tinggi tanpa mengecek SWR.</p>
  </details>
  <details>
  <summary><h3>D. Impedansi terhubung terhadap ketinggian dari tanah</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan perubahan osilasi impedansi masukan ketika antena ditempatkan di dekat permukaan bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif bagaimana refleksi tanah menggeser $R_r$ dan $X_A$ terhadap tinggi pemasangan $h/\lambda$ [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi gelombang langsung dan gelombang pantulan tanah</li>
    <li>Osilasi $R_r$ di sekitar nilai ruang bebas ($73{,}13\,\Omega$) seiring berubahnya $h/\lambda$</li>
    <li>Dampak tanah sangat rendah ($h &lt; \lambda/4$) terhadap efisiensi dan sudut pancar</li>
    <li>Praktik penentuan tinggi antena FM dan HF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi antena di atas tanah $h$ (m), rasio tinggi listrik $h/\lambda$, dan impedansi diri ditambah impedansi mutual dengan bayangan $Z_{in} = Z_{11} \pm Z_{12}(2h)$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dipol horizontal di atas konduktor sempurna, arus bayangan berlawanan fasa sehingga $Z_{in} = Z_{11} - Z_{12}(2h)$. Pada $h = \lambda/4$ dan $h = \lambda/2$, interferensi konstruktif/destruktif menghasilkan variasi signifikan di sekitar $73\,\Omega$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi FM $100\text{ MHz}$ ($\lambda = 3\text{ m}$), tinggi $h = 3\text{ m}$ sudah mencapai $1\lambda$ sehingga impedansi mendekati nilai ruang bebas. Pada HF $10\text{ MHz}$ ($\lambda = 30\text{ m}$), tinggi $3\text{ m}$ baru $0{,}1\lambda$. Latihan: identifikasi pengaruh tanah pada tinggi $0{,}15\lambda$ untuk dipol horizontal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bersifat konseptual dan membatasi tanah sebagai reflektor ideal; model tanah kompleks dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghantar menuju Bab 7 (teori bayangan monopole) dan Bab 14 (ground wave).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan $R_r$ akibat tanah saat memasang antena kawat di atap rendah.</p>
  </details>
  <details>
  <summary><h3>E. Suhu derau antena dan pengantar sensitivitas terima</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep suhu derau antena $T_A$ sebagai jembatan fisika radiasi termal dengan sistem penerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya derau termal yang ditangkap antena dan memahami pengaruh arah pancar terhadap derau langit versus tanah [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi suhu derau antena $T_A$ sebagai rata-rata berbobot gain terhadap suhu kecerahan langit/bumi</li>
    <li>Persamaan daya derau Nyquist-Johnson $N = k_B T_A B$</li>
    <li>Perbedaan $T_A$ antena mengarah ke langit vs mengarah ke tanah hangat ($\sim 290\text{ K}$)</li>
    <li>Dampak rugi ohmik antena terhadap peningkatan suhu derau total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suhu derau antena $T_A$ (K), konstanta Boltzmann $k_B = 1{,}3806\times 10^{-23}\text{ J/K}$, bandwidth $B$ (Hz), dan suhu fisik $T_p$ (K) [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya derau: $N = k_B T_A B$. Jika antena merugi dengan efisiensi $e_{cd}$ pada suhu fisik $T_p$, suhu derau efektif di terminal menjadi $T_{A,\text{eff}} = e_{cd} T_A + (1 - e_{cd}) T_p$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bandwidth WiFi $B = 20\text{ MHz}$ dan $T_p = 290\text{ K}$, lantai derau termal ideal adalah $N = 8{,}01\times 10^{-14}\text{ W}$ ($-100{,}96\text{ dBm}$). Latihan: hitung kenaikan $T_{A,\text{eff}}$ bila $T_A = 100\text{ K}$ dan $e_{cd} = 0{,}8$ pada $T_p = 290\text{ K}$ ($138\text{ K}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan Noise Figure (NF) rantai penguat LNA/mixer (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman antena terima menjelang Bab 11 (tautan Friis) dan Bab 17 (WiFi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu derau antena $T_A$ selalu sama dengan suhu udara fisik di sekitar tiang antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Polarisasi Gelombang dan Faktor Ketidakcocokan Polarisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan orientasi vektor medan listrik sebagai parameter penting keselarasan antena pemancar dan penerima.</p>
  <details>
  <summary><h3>A. Polarisasi linier vertikal, horizontal, dan miring</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan orientasi vektor $\mathbf{E}$ relatif terhadap permukaan bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi polarisasi linier vertikal dan horizontal serta memetakan penggunaannya pada siaran FM, AM, dan televisi [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jejak ujung vektor $\mathbf{E}$ di bidang tegak lurus arah rambat</li>
    <li>Polarisasi vertikal untuk monopole kendaraan dan siaran AM</li>
    <li>Polarisasi horizontal untuk meminimalkan pantulan tanah dan derau buatan tertentu</li>
    <li>Polarisasi miring ($\pm 45^\circ$) yang lazim pada sistem seluler MIMO</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Komponen medan $E_\theta, E_\phi$ (V/m), beda fasa $\Delta\phi$ (rad), dan sudut kemiringan $\tau$ (derajat) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Polarisasi linier terjadi ketika $\Delta\phi = 0$ atau $\pi$, sehingga perbandingan amplitudo $|E_\theta|/|E_\phi|$ konstan sepanjang waktu [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena panel seluler modern sering memasang dua elemen dipol ortogonal pada sudut $+45^\circ$ dan $-45^\circ$ untuk memanfaatkan keragaman polarisasi. Latihan: tentukan sudut polarisasi jika $E_x = E_y$ sefasa ($45^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada definisi medan jauh seragam dan tidak membahas efek Faraday di ionosfer secara kuantitatif penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi Bab 5C (rugi ketidakcocokan polarisasi) dan Bab 14 (ground wave vertikal).</p>
  <h4>Kesalahan umum</h4><p>Menentukan polarisasi antena dari arah fisik batang pemegang atau reflektor, bukan dari arah vektor $\mathbf{E}$ elemen radiator.</p>
  </details>
  <details>
  <summary><h3>B. Polarisasi melingkar dan eliptis serta rasio aksial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat dua komponen medan ortogonal yang berbeda fasa $90^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah putar RHCP/LHCP dan menghitung rasio aksial (AR) polarisasi eliptis [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat amplitudo sama dan beda fasa $\pm 90^\circ$ untuk polarisasi melingkar</li>
    <li>Konvensi arah tangan kanan (RHCP) dan tangan kiri (LHCP) menurut standar IEEE</li>
    <li>Definisi rasio aksial $AR = |E_{\max}|/|E_{\min}|$ (linier dan dB)</li>
    <li>Polarisasi eliptis sebagai keadaan umum di dunia nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio aksial $AR \ge 1$, $AR_{\text{dB}} = 20\log_{10}(AR)$, arah putar RHCP/LHCP [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang merambat ke $+z$: jika $\mathbf{E} = E_0(\hat{\mathbf{x}} - j\hat{\mathbf{y}})e^{-jkz}$, gelombang berpolarisasi RHCP (ibu jari $+z$, jari menekuk mengikuti putaran waktu $\mathbf{E}$). Jika $+j\hat{\mathbf{y}}$, LHCP [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena dengan $AR = 1$ ($0\text{ dB}$) murni melingkar; standar praktis menganggap kualitas melingkar baik jika $AR &lt; 3\text{ dB}$ ($AR &lt; 1{,}41$). Latihan: ubah $AR = 2$ menjadi desibel ($6{,}02\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan pembagi fasa hibrida $90^\circ$ untuk mikrostrip patch.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa polarisasi melingkar dipakai pada tautan yang orientasi pengamatnya terus berubah.</p>
  <h4>Kesalahan umum</h4><p>Menukar konvensi RHCP/LHCP antara standar optik dan standar IEEE antena.</p>
  </details>
  <details>
  <summary><h3>C. Faktor rugi ketidakcocokan polarisasi (PLF)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan daya ketika orientasi antena penerima tidak sejajar dengan gelombang datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung Polarisation Loss Factor (PLF) untuk pasangan antena linier-linier dan linier-melingkar [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi vektor satuan polarisasi gelombang datang $\hat{\rho}_w$ dan antena penerima $\hat{\rho}_a$</li>
    <li>Rumus umum $\text{PLF} = |\hat{\rho}_w \cdot \hat{\rho}_a|^2$</li>
    <li>Rugi $3\text{ dB}$ saat menerima polarisasi melingkar menggunakan antena linier</li>
    <li>Pengertian cross-polarization isolation (XPI) secara ideal dan nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor rugi polarisasi $\text{PLF}$ (0 hingga 1), sudut ketidaksejajaran $\psi_p$ (derajat), dan rugi polarisasi $L_p = -10\log_{10}(\text{PLF})$ (dB) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Linier-ke-linier: $\text{PLF} = \cos^2\psi_p$. Linier-ke-melingkar: $\text{PLF} = 0{,}5$ ($-3\text{ dB}$). RHCP-ke-LHCP ideal: $\text{PLF} = 0$ (nol sinyal) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena penerima miring $\psi_p = 45^\circ$ terhadap gelombang linier datang, $\text{PLF} = 0{,}5$ ($-3\text{ dB}$). Jika miring $60^\circ$, $\text{PLF} = 0{,}25$ ($-6{,}02\text{ dB}$). Latihan: hitung rugi dB untuk kemiringan $30^\circ$ ($-1{,}25\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan polarisasi gelombang datang bersih sebelum hamburan lintasan jamak.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai faktor koreksi tambahan pada persamaan transmisi Friis di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengira rugi polarisasi linier-melingkar bergantung pada sudut putar antena linier.</p>
  </details>
  <details>
  <summary><h3>D. Depolarisasi akibat pantulan dan lingkungan dalam ruang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gelombang berubah polarisasi setelah memantul dari dinding, gedung, atau ionosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan perangkat WiFi dan ponsel tetap menerima sinyal meski orientasi perangkat berubah-ubah [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rotasi dan pembalikan arah polarisasi saat pantulan bidang</li>
    <li>Fenomena lintasan jamak (multipath) di lingkungan perkotaan dan dalam ruang</li>
    <li>Hilangnya keunggulan isolasi ortogonal sempurna pada kanal non-LOS</li>
    <li>Pemanfaatan depolarisasi untuk keragaman sinyal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Lingkungan Line-of-Sight (LOS) vs Non-Line-of-Sight (NLOS), isolasi lintas polarisasi (XPD) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pantulan ideal dari konduktor datar, gelombang RHCP berubah menjadi LHCP. Pada kanal dalam ruang NLOS, medan total merupakan penjumlahan vektor berbagai lintasan acak sehingga daya rata-rata terbagi ke berbagai orientasi [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Smartphone dalam saku tidak kehilangan seluruh sinyal BTS walau miring $90^\circ$ karena pantulan bangunan menghasilkan komponen polarisasi silang yang kuat. Latihan: jelaskan mengapa tautan LOS titik-ke-titik jauh lebih sensitif terhadap kemiringan polarisasi dibanding WiFi di dalam rumah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks kanal MIMO statistik (ranah sistem komunikasi nirkabel bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi praktis untuk Bab 16 (seluler) dan Bab 17 (WiFi).</p>
  <h4>Kesalahan umum</h4><p>Memakai asumsi isolasi silang ideal tak hingga untuk memprediksi interferensi dalam gedung.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran orientasi polarisasi pada tautan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan prosedur eksperimen dasar untuk memverifikasi polarisasi antena linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun langkah uji sederhana untuk mengenali polarisasi antena uji menggunakan antena acuan [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaturan jarak agar berada dalam zona medan jauh ($R \ge 2D^2/\lambda$)</li>
    <li>Rotasi antena uji dari $0^\circ$ hingga $180^\circ$ di bidang tegak lurus sumbu tautan</li>
    <li>Pencatatan daya terima maksimum (co-pol) dan minimum (cross-pol)</li>
    <li>Verifikasi kurva $\cos^2\psi_p$ terhadap data ukur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Co-polarization (co-pol), cross-polarization (cross-pol), selisih daya maksimum-minimum (dB) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat $P_r(\psi_p)$ setiap kenaikan $15^\circ$, normalisasi terhadap $P_r(0^\circ)$, lalu plot terhadap $\cos^2\psi_p$ untuk mendeteksi keberadaan komponen polarisasi eliptis [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena linier ideal diuji di ruang bebas pantulan, pada $\psi_p = 90^\circ$ daya turun drastis (lazim $&gt;20\text{ dB}$). Jika hanya turun $3\text{ dB}$, antena uji mungkin berpolarisasi melingkar atau ruang uji banyak pantulan. Latihan: buat tabel prediksi daya ternormalisasi untuk $\psi_p = 0^\circ, 30^\circ, 45^\circ, 60^\circ, 90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dilakukan pada frekuensi tunggal di lingkungan minim pantulan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode verifikasi eksperimental yang dirangkum kembali di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menguji polarisasi di ruang sempit berdinding logam sehingga pantulan menutupi nilai null cross-pol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Dipol Pendek (Hertzian) dan Dipol Setengah Panjang Gelombang ($\lambda/2$)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dua model kawat paling fundamental dalam fisika antena dari distribusi arus seragam hingga arus sinusoidal.</p>
  <details>
  <summary><h3>A. Distribusi arus dan medan jauh dipol Hertzian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perilaku radiasi elemen arus sangat pendek ($L \ll \lambda$) sebagai blok bangunan antena linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan persamaan medan jauh, pola radiasi, dan resistansi radiasi dipol Hertzian [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi arus konstan $I(z') = I_0$ sepanjang elemen pendek $\Delta l \ll \lambda$</li>
    <li>Komponen medan jauh $E_\theta$ dan $H_\phi$ proporsional dengan $\sin\theta$</li>
    <li>Bentuk pola donat tanpa radiasi sepanjang sumbu kawat ($\theta = 0, \pi$)</li>
    <li>Derivasi resistansi radiasi $R_r = 80\pi^2 (\Delta l / \lambda)^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang elemen $\Delta l$ (m), arus puncak $I_0$ (A), jarak $r$ (m), sudut elevasi $\theta$, dan $R_r$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$E_\theta = j\eta_0 \frac{k I_0 \Delta l e^{-jkr}}{4\pi r}\sin\theta$, $P_{\text{rad}} = 40\pi^2 I_0^2 (\Delta l/\lambda)^2$, dan $R_r = 80\pi^2 (\Delta l/\lambda)^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi numerik: untuk $\Delta l/\lambda = 0{,}01$, $R_r = 0{,}0790\,\Omega$; untuk $0{,}05$, $R_r = 1{,}9739\,\Omega$; untuk $0{,}1$, $R_r = 7{,}8957\,\Omega$. Latihan: buktikan bahwa $D_0 = 1{,}5$ ($1{,}76\text{ dBi}$) untuk dipol Hertzian.</p>
  <h4>Batas Cakupan</h4><p>Validitas rumus arus konstan terbatas untuk $\Delta l \le \lambda/50$ (di atasnya dipakai distribusi arus segitiga untuk dipol pendek biasa) [S-1].</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk memahami integrasi distribusi arus sinusoidal pada dipol $\lambda/2$ (Bab 6C).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R_r = 80\pi^2(L/\lambda)^2$ untuk antena berujung terbuka yang arusnya turun ke nol di ujung (seharusnya $20\pi^2(L/\lambda)^2$ untuk distribusi segitiga).</p>
  </details>
  <details>
  <summary><h3>B. Dipol pendek realistis dengan distribusi arus segitiga</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi model Hertzian untuk kawat berujung terbuka dengan panjang sekitar $L \le \lambda/10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan resistansi radiasi dipol Hertzian dan dipol pendek berujung terbuka serta menjelaskan implikasi reaktansi kapasitifnya [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas arus nol $I(\pm L/2) = 0$ pada ujung kawat terbuka</li>
    <li>Profil arus segitiga sebagai aproksimasi sinus untuk $L \ll \lambda$</li>
    <li>Faktor $1/4$ pada $R_r$ akibat arus rata-rata bernilai setengah dari $I_0$</li>
    <li>Reaktansi masukan sangat kapasitif ($X_A \ll 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang total $L$ (m), arus puncak tengah $I_0$ (A), arus rata-rata $I_0/2$, dan $R_r$ ($\Omega$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dipol pendek distribusi arus segitiga: $R_r \approx 20\pi^2 (L/\lambda)^2$ ($\Omega$). Direktifitas tetap mendekati $1{,}5$ ($1{,}76\text{ dBi}$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $L/\lambda = 0{,}1$, dipol pendek realistis memberi $R_r \approx 1{,}974\,\Omega$ (seperempat dari dipol Hertzian $7{,}896\,\Omega$). Latihan: hitung $R_r$ pada $L/\lambda = 0{,}05$ ($0{,}493\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koil pembebanan induktif detail untuk membatalkan reaktansi kapasitif.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari Bab 6A menuju Bab 6C dan analisis efisiensi Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa kawat terbuka tidak dapat menahan arus tidak nol di kedua ujungnya.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi arus sinusoidal dan medan dipol $\lambda/2$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan karakteristik radiasi antena acuan paling populer di seluruh sistem radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi pola radiasi, resistansi radiasi, dan direktifitas eksak dipol setengah gelombang [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi arus gelombang berdiri $I(z') = I_0 \sin[k(L/2 - |z'|)]$</li>
    <li>Pola medan jauh $F(\theta) = \frac{\cos((\pi/2)\cos\theta)}{\sin\theta}$</li>
    <li>Perbandingan lebar berkas dipol $\lambda/2$ ($78^\circ$) vs dipol pendek ($90^\circ$)</li>
    <li>Nilai baku $R_r = 73{,}13\,\Omega$ dan $D_0 = 1{,}643$ ($2{,}16\text{ dBi}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang total $L = \lambda/2$, arus terminal puncak $I_0$ (A), dan impedansi ruang bebas $Z_A = 73{,}13 + j42{,}5\,\Omega$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi medan dari elemen Hertzian menghasilkan $E_\theta \approx j\eta_0 \frac{I_0 e^{-jkr}}{2\pi r}\frac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta}$. Hasil integral sinus: $R_r = 73{,}13\,\Omega$ dan $D_0 = 1{,}643$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi FM $100\text{ MHz}$, panjang ideal $\lambda/2 = 1{,}499\text{ m}$. Jika kawat tipis dipendekkan sekitar $3\%$–$5\%$ (misalnya menjadi $\approx 1{,}44\text{ m}$), komponen induktif $+j42{,}5\,\Omega$ turun menuju resonansi $X_A = 0$. Latihan: evaluasi $F(\theta)$ untuk $\theta = 90^\circ$ ($1{,}00$) dan $\theta = 45^\circ$ ($0{,}629$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi kawat sangat tipis ($a \ll \lambda$) tanpa pengaruh dudukan isolator maupun balun.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi satuan dBd (Bab 3D), monopole $\lambda/4$ (Bab 7), dan aplikasi FM (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengira dipol sepanjang tepat $0{,}500\lambda$ sudah langsung beresonansi murni tanpa komponen reaktif $+j42{,}5\,\Omega$.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh ketebalan kawat dan faktor kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio panjang-terhadap-diameter ($L/d$) mengubah resonansi dan bandwidth dipol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan arah pergeseran panjang resonan dan bandwidth ketika diameter konduktor diperbesar [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitansi ujung meningkat saat diameter kawat diperbesar</li>
    <li>Pemendekan fisik panjang resonan (lazimnya faktor $0{,}92$–$0{,}98$)</li>
    <li>Pelebaran bandwidth impedansi pada dipol yang lebih tebal (silinder/sangkar)</li>
    <li>Kurva praktis $Z_A$ terhadap rasio $L/d$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diameter konduktor $d = 2a$ (m), rasio kelangsingan $L/d$, dan faktor pemendekan resonansi [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara kualitatif: makin kecil rasio $L/d$ (makin gemuk antena), makin kecil reaktansi slope $dX_A/df$ sehingga bandwidth makin lebar, dan panjang resonan bergeser lebih pendek dari $0{,}5\lambda$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol kawat tipis dengan $L/d = 10^4$ beresonansi dekat $0{,}48\lambda$, sedangkan antena tabung tebal FM dengan $L/d \approx 50$ beresonansi lebih pendek (dekat $0{,}45\lambda$) dengan bandwidth yang jauh lebih lebar. Latihan: bandingkan keunggulan kawat tipis vs tabung aluminium untuk stasiun FM $88\text{–}108\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak dilakukan secara numerik (di luar cakupan derivasi analitis buku ini).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan desain antena FM (Bab 16) dan perbandingan bandwidth (Bab 3E).</p>
  <h4>Kesalahan umum</h4><p>Memotong kawat tembaga tebal menggunakan angka faktor pemendekan kawat tipis sehingga frekuensi resonansi turun terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>E. Dipol satu panjang gelombang dan munculnya lobus ganda</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dampak menaikkan panjang kawat melampaui $\lambda/2$ terhadap pola radiasi dan impedansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi munculnya pembalikan fasa arus dan perubahan pola radiasi pada dipol $L = \lambda$ dan $L = 1{,}5\lambda$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan arah arus saat $L &gt; \lambda$</li>
    <li>Penyempitan berkas utama pada $L = \lambda$ ($D_0 \approx 2{,}41$ atau $3{,}82\text{ dBi}$)</li>
    <li>Terbentuknya banyak lobus samping pada $L = 1{,}5\lambda$</li>
    <li>Lonjakan resistansi catu tengah saat titik catu berada dekat simpul arus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Simpul arus (node), perut arus (antinode), dan impedansi titik catu tinggi pada dipol $1\lambda$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus umum pola medan jauh dipol pusat panjang $L$: $F(\theta) = \frac{\cos((kL/2)\cos\theta) - \cos(kL/2)}{\sin\theta}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $L = \lambda$ ($kL/2 = \pi$), diperoleh $F(\theta) = \frac{\cos(\pi\cos\theta) + 1}{\sin\theta}$ dengan maksimum tetap di $\theta = 90^\circ$ tetapi jauh lebih tajam dari $\lambda/2$. Namun karena titik tengah adalah simpul arus, impedansi catunya sangat tinggi ($&gt; 1000\,\Omega$ secara ideal) [S-1]. Latihan: cek nilai $F(\theta)$ untuk $L=1{,}5\lambda$ pada $\theta=90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antena kawat panjang gelombang berjalan (Beverage) atau rhombic.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan praktis mengapa Bab 7–8 berpusat pada $\lambda/2$ dan $\lambda/4$.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperpanjang dipol menjadi $1\lambda$ otomatis mempermudah penyesuaian ke kabel koaksial $50\,\Omega$.</p>
  </details>
  <details>
  <summary><h3>F. Dipol terlipat (folded dipole) dan transformasi impedansi 4:1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana menambahkan satu konduktor paralel pada dipol $\lambda/2$ melipatgandakan impedansi masukan menjadi sekitar $292\,\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor transformasi impedansi $4:1$ pada dipol terlipat identik dan menjelaskan alasan penggunaannya pada antena TV serta siaran FM [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri dua kawat sejajar berjarak sempit yang terhubung di kedua ujung</li>
    <li>Dekomposisi arus menjadi mode radiasi (dipol) dan mode saluran transmisi (hubung singkat)</li>
    <li>Faktor impedansi $Z_{\text{fd}} = 4 Z_d \approx 292\,\Omega$ untuk dua kawat berdiameter sama</li>
    <li>Keunggulan struktural penyangga tanah di tengah dan bandwidth lebih lebar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dipol terlipat (*folded dipole*), impedansi masukan $Z_{\text{fd}}$ ($\Omega$), rasio transformasi $4:1$, dan kabel pita kembar $300\,\Omega$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua konduktor identik pada $L = \lambda/2$: $Z_{\text{fd}} = 4 Z_d \approx 4 \times 73{,}13 = 292{,}5\,\Omega$. Bila diameter kawat berbeda, faktor step-up dapat diatur melebihi $4$ [S-1][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena siaran FM dan televisi VHF klasik memakai dipol terlipat agar langsung cocok dengan kabel pita kembar $300\,\Omega$ ($\text{SWR} = 300/292{,}5 = 1{,}026$) atau dipadukan balun $4:1$ ke koaksial $75\,\Omega$. Latihan: hitung SWR jika dipol terlipat $292{,}5\,\Omega$ dihubungkan langsung ke kabel $75\,\Omega$ tanpa balun ($3{,}90$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jarak antar-kawat paralel jauh lebih kecil dibanding $\lambda$ ($s \ll \lambda$).</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian keluarga dipol pada Bab 6 dan menjadi acuan antena Yagi-Uda (Bab 13E) serta siaran FM (Bab 16A).</p>
  <h4>Kesalahan umum</h4><p>Mengira dipol terlipat memiliki gain 4 kali lebih besar daripada dipol biasa (padahal gainnya sama sekitar $2{,}15\text{ dBi}$; yang berlipat 4 hanya impedansinya).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Antena Monopole Seperempat Gelombang ($\lambda/4$) dan Teori Bayangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan prinsip bayangan elektromagnetik untuk memotong setengah panjang dipol menggunakan bidang konduktor.</p>
  <details>
  <summary><h3>A. Prinsip teori bayangan pada bidang konduktor sempurna</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana arus vertikal di atas bidang konduktor datar menciptakan citra arus sefasa di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teori bayangan untuk memodelkan monopole vertikal maupun dipol horizontal di atas bidang konduktor sempurna (PEC) [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas medan listrik tangensial $E_t = 0$ di permukaan PEC</li>
    <li>Arus vertikal menghasilkan arus bayangan searah (sefasa)</li>
    <li>Arus horizontal menghasilkan arus bayangan berlawanan arah ($180^\circ$)</li>
    <li>Validitas model ekuivalen hanya untuk setengah ruang atas ($z \ge 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Bidang konduktor elektrik sempurna (PEC), arus nyata $I$, arus bayangan $I'$, dan setengah ruang atas $0 \le \theta \le \pi/2$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip ekivalensi: ganti bidang PEC tak hingga dengan sumber bayangan pada koordinat cermin $(x,y,-z)$. Radiasi pada $z \ge 0$ identik dengan sistem dua sumber di ruang bebas; pada $z &lt; 0$ medan aktual bernilai nol [S-1][S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat vertikal sepanjang $L/2 = \lambda/4$ di atas atap mobil baja membentuk citra $\lambda/4$ di bawahnya, sehingga di atas bidang tanah perilakunya menyerupai dipol $\lambda/2$. Latihan: sketsakan arah bayangan untuk kawat yang dipasang horizontal sejajar tanah.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bidang tanah rata, konduktif sempurna, dan tak berhingga luasnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung Bab 7B (parameter monopole) dan Bab 8 (perbandingan dengan dipol).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus bayangan selalu sefasa tanpa memeriksa orientasi vertikal atau horizontal elemen.</p>
  </details>
  <details>
  <summary><h3>B. Impedansi, daya radiasi, dan direktifitas monopole $\lambda/4$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor 2 pada direktifitas dan faktor 1/2 pada impedansi dibandingkan dipol $\lambda/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resistansi radiasi, impedansi terminal, dan direktifitas ideal monopole $\lambda/4$ di atas bidang tanah ideal [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemotongan tegangan menjadi setengah pada arus terminal yang sama ($Z_m = Z_d/2$)</li>
    <li>Pemancaran daya total menjadi setengah untuk arus puncak yang sama</li>
    <li>Penggandaan direktifitas akibat seluruh daya terkonsentrasi di belahan ruang atas</li>
    <li>Kedekatan nilai $36{,}57\,\Omega$ terhadap kabel koaksial standar $50\,\Omega$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi monopole $Z_m$ ($\Omega$), resistansi radiasi $R_{r,m} = 36{,}565\,\Omega$, direktifitas $D_{0,m} = 3{,}286$ ($5{,}17\text{ dBi}$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z_m = \frac{1}{2} Z_d = 36{,}565 + j21{,}25\,\Omega$ (untuk tinggi tepat $0{,}25\lambda$), $P_{\text{rad},m} = \frac{1}{2} P_{\text{rad},d}$, dan $D_{0,m} = 2 D_{0,d} = 3{,}286$ ($5{,}17\text{ dBi}$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi seluler $900\text{ MHz}$, tinggi monopole ideal adalah $\lambda/4 = 8{,}33\text{ cm}$. Ketika dihubungkan ke saluran $50\,\Omega$ pada kondisi resonan ($36{,}565 + j0\,\Omega$), koefisien refleksinya $|\Gamma| = 0{,}1552$ dan $\text{SWR} = 1{,}367$ ($97{,}59\%$ daya diteruskan). Latihan: hitung tinggi $\lambda/4$ untuk WiFi $2{,}4\text{ GHz}$ ($3{,}12\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Angka $5{,}17\text{ dBi}$ hanya berlaku untuk bidang PEC datar tak hingga; pada bidang terbatas gain aktual berkurang dan berkas terangkat.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam perbandingan kuantitatif di Bab 8 dan evaluasi SWR di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan gain monopole kecil di router sebagai $5{,}17\text{ dBi}$ tanpa memperhitungkan keterbatasan ukuran bidang tanah.</p>
  </details>
  <details>
  <summary><h3>C. Dampak bidang tanah terbatas (finite ground plane)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan nyata yang muncul ketika bidang konduktor hanya berukuran beberapa kali panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kenaikan sudut elevasi berkas utama dan pergeseran impedansi akibat difraksi tepi bidang tanah [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Difraksi arus pada tepi bidang konduktor terbatas</li>
    <li>Kemiringan (tilt) lobus utama ke atas dari bidang horizontal</li>
    <li>Kebocoran radiasi ke belahan ruang bawah ($\theta &gt; 90^\circ$)</li>
    <li>Osilasi resistansi masukan terhadap ukuran jari-jari bidang tanah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari bidang tanah $R_g$ (m), sudut elevasi pancar maksimum $\theta_{\max}$ (derajat) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi praktis: bidang tanah dianggap memadai bila $R_g \ge \lambda/4$ sampai $1\lambda$ tergantung toleransi pola radiasi. Makin kecil $R_g$, makin besar sudut elevasi maksimum di atas cakrawala [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi $2{,}4\text{ GHz}$ ($\lambda = 12{,}5\text{ cm}$), bidang tanah cakram berdiameter $25\text{ cm}$ ($R_g = 1\lambda$) sudah cukup stabil. Pada radio AM $1\text{ MHz}$ ($\lambda = 300\text{ m}$), bidang logam padat tak mungkin sehingga digunakan kawat radial tanah. Latihan: perkirakan jari-jari minimum $0{,}25\lambda$ untuk monopole $100\text{ MHz}$ ($0{,}75\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode Geometrical Theory of Diffraction (GTD) untuk hitung difraksi tepi eksak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ideal Bab 7B ke praktik kawat radial di Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran difraksi tepi ketika menempatkan antena monopole di sudut lembaran logam kecil.</p>
  </details>
  <details>
  <summary><h3>D. Kawat radial dan bidang tanah miring (ground-plane antenna)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara meniru bidang konduktor menggunakan 3–4 batang radial serta menaikkan impedansi menuju $50\,\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi sudut kemiringan radial terhadap impedansi masukan monopole [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan 3 hingga 4 kawat radial sepanjang $\approx \lambda/4$ sebagai pengganti pelat padat</li>
    <li>Menekuk radial ke bawah ($30^\circ$–$45^\circ$) menaikkan impedansi dari $\approx 36\,\Omega$ ke $\approx 50\,\Omega$</li>
    <li>Kemudahan pencatuan koaksial langsung tanpa transformator tambahan</li>
    <li>Penggunaan pada stasiun pangkalan VHF/UHF dan amatir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut tekuk radial $\alpha$ terhadap bidang horizontal (derajat), panjang radial $L_r \approx \lambda/4$ (m) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat radial horizontal ($\alpha = 0^\circ$), $R_r \approx 36\,\Omega$. Saat ditekuk ke bawah sekitar $45^\circ$, konfigurasi menyerupai dipol vertikal sehingga impedansi naik mendekati $50\,\Omega$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi FM/VHF $144\text{ MHz}$ ($\lambda/4 = 0{,}52\text{ m}$), 4 kawat radial miring $45^\circ$ memberi SWR sangat dekat $1{,}0$ pada kabel koaksial $50\,\Omega$. Latihan: jelaskan perubahan bentuk pola elevasi saat radial ditekuk makin mendekati posisi vertikal lurus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan radial terkubur puluhan/ratusan kawat untuk stasiun AM komersial secara mendetail.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 7B–C dengan penyesuaian impedansi sederhana di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang antena monopole tanpa radial atau counterpoise dengan anggapan pelindung luar koaksial akan berfungsi rapi.</p>
  </details>
  <details>
  <summary><h3>E. Monopole pendek dan keterbatasannya pada bodi perangkat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa antena kendaraan atau perangkat IoT pendek memerlukan elemen kompensasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan resistansi radiasi pada monopole sangat pendek ($h \ll \lambda/4$) dan mengenali peran induktor seri [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resistansi radiasi monopole pendek $R_{r,m} = 40\pi^2 (h/\lambda)^2$ (arus konstan) atau $10\pi^2(h/\lambda)^2$ (arus segitiga)</li>
    <li>Dominasi reaktansi kapasitif tinggi saat $h \ll \lambda/4$</li>
    <li>Kerugian efisiensi akibat hambatan kontak dan rugi kawat konduktor</li>
    <li>Penggunaan koil pemuat (loading coil) untuk resonansi semu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi fisik monopole $h$ (m), resistansi radiasi $R_{r,m}$ ($\Omega$), induktansi pemuat $L_c$ (H) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arus segitiga berujung terbuka: $R_{r,m} \approx 10\pi^2(h/\lambda)^2$. Untuk $h = 0{,}05\lambda$, $R_{r,m} \approx 0{,}247\,\Omega$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita FM $100\text{ MHz}$ ($\lambda = 3\text{ m}$), antena mobil pendek $0{,}15\text{ m}$ ($h/\lambda = 0{,}05$) memiliki $R_{r,m} \approx 0{,}25\,\Omega$; rugi koneksi kecil saja dapat memangkas efisiensi secara drastis. Latihan: bandingkan $R_{r,m}$ pada $h/\lambda = 0{,}1$ ($0{,}987\,\Omega$) vs monopole penuh $\lambda/4$ ($36{,}57\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas konsep dasar pembebanan induktif dan bukan perancangan antena helical miniatur.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 7 sebelum perbandingan sistematis monopole vs dipol pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambahkan koil agar SWR menjadi $1{,}0$ otomatis membuat efisiensi radiasi antena pendek setara monopole $\lambda/4$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perbandingan Dipol dan Monopole dalam Sistem Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempertimbangkan pilihan desain monopole versus dipol berdasarkan impedansi, ruang pasang, kebutuhan bidang tanah, dan simetri pencatuan.</p>
  <details>
  <summary><h3>A. Matriks perbandingan fisika: impedansi, ukuran, dan gain</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan parameter terpenting dipol $\lambda/2$ dan monopole $\lambda/4$ secara langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan secara kuantitatif panjang fisik, impedansi masukan, direktifitas, dan daerah radiasi antara kedua antena [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang elemen fisik $\lambda/2$ vs $\lambda/4$</li>
    <li>Impedansi ideal $73{,}13\,\Omega$ vs $36{,}57\,\Omega$</li>
    <li>Direktifitas $2{,}16\text{ dBi}$ vs $5{,}17\text{ dBi}$ (pada bidang PEC tak hingga)</li>
    <li>Cakupan sudut penuh $0^\circ$–$180^\circ$ vs setengah ruang atas $0^\circ$–$90^\circ$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan parameter ideal ruang bebas untuk dipol dan setengah ruang atas untuk monopole [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio parameter: $L_m = L_d/2$, $Z_m = Z_d/2$, $D_m = 2 D_d$ ($+3{,}01\text{ dB}$). Keunggulan $+3\text{ dB}$ ini hanya timbul karena belahan ruang bawah dipantulkan ke atas oleh bidang PEC [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f = 100\text{ MHz}$, dipol butuh bentangan $1{,}50\text{ m}$ di udara bebas, sedangkan monopole cukup tiang $0{,}75\text{ m}$ di atas bidang logam. Latihan: susun tabel perbandingan untuk pita $900\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan memakai asumsi konduktor tipis dan tanpa rugi dielektrik penyangga.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6 dan Bab 7 sebagai landasan keputusan pemilihan sistem.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan monopole selalu memiliki gain $5{,}17\text{ dBi}$ walaupun dipasang di atas bidang tanah kecil atau tidak rata.</p>
  </details>
  <details>
  <summary><h3>B. Simetri pencatuan: beban seimbang vs tak seimbang dan balun</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dipol memerlukan balun saat dihubungkan ke kabel koaksial sedangkan monopole tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan saluran seimbang (balanced) dan tak seimbang (unbalanced) serta menjelaskan fungsi balun [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dipol sebagai antena seimbang yang simetris terhadap tanah</li>
    <li>Kabel koaksial sebagai saluran tak seimbang (konduktor dalam vs selubung luar)</li>
    <li>Munculnya arus selubung (common-mode current) jika dipol dicatu langsung koaksial</li>
    <li>Fungsi balun (balanced-to-unbalanced) arus dan tegangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arus mode diferensial $I_d$, arus mode umum $I_{cm}$ (A), dan balun $1:1$ atau $4:1$ [S-1][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara ideal pada kabel koaksial: $I_{\text{inti}} + I_{\text{dalam-selubung}} = 0$. Tanpa balun pada dipol, arus ketiga mengalir di permukaan luar selubung sehingga kabel ikut memancar dan pola radiasi miring [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun FM atau amatir menggunakan balun choke ferit/koaksial $1:1$ di titik catu dipol $\lambda/2$ agar pola donat tetap simetris. Sebaliknya monopole di atas sasis logam cocok alami dengan koaksial tak seimbang. Latihan: jelaskan gejala pola radiasi saat balun dilepas dari dipol horizontal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail perhitungan kurva permeabilitas inti ferit (milik rumpun EM dalam Bahan Dielektrik dan Magnetik).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan Bab 9–10 tentang integrasi saluran transmisi dan penyesuaian impedansi.</p>
  <h4>Kesalahan umum</h4><p>Menyambungkan pelindung koaksial langsung ke satu lengan dipol tanpa balun sambil mengira arus hanya mengalir di dalam kabel.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan lingkungan pemasangan dan kemudahan mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelebihan struktural monopole pada kendaraan, menara, dan perangkat portabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis antena paling realistis berdasarkan kendala ruang, bobot, angin, dan permukaan logam tersedia [S-2][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan monopole di atas atap mobil, kapal, dan sasis pesawat</li>
    <li>Keunggulan dipol pada tiang terisolasi di udara bebas tanpa pelat tanah</li>
    <li>Pengaruh benda logam di dekat elemen radiator</li>
    <li>Pertimbangan tinggi bebas tanah untuk polarisasi horizontal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Permukaan konduktif tersedia (ground plane), beban angin mekanis, dan ketahanan struktur [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaidah praktis pemilihan: (1) jika tersedia bidang logam luas ($R_g \ge \lambda/4$) pilih monopole; (2) jika dipasang di ruang terbuka/plafon non-logam pilih dipol (atau sleeve dipole); (3) evaluasi jarak aman ke objek konduktor [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Radio FM pada atap mobil memakai monopole karena bodi logam menyediakan ground plane alami, sedangkan antena WiFi USB/router sering memakai dipol selongsong (sleeve dipole) karena tak ada sasis logam lebar. Latihan: pilih jenis antena terbaik untuk pelampung cuaca laut frekuensi $160\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis struktural mekanik (beban angin/getaran bidang 02 TEKNIK MESIN).</p>
  <h4>Keterkaitan</h4><p>Mengarah langsung ke studi kasus aplikasi pada Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Memilih monopole murni tanpa radial di tiang fiberglass yang sama sekali tidak memiliki referensi tanah.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan sensitivitas derau dan interferensi lokal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana orientasi dipol dan monopole memengaruhi tangkapan derau buatan manusia di lingkungan urban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan respons terhadap derau polarisasi vertikal dan efek perisai tanah [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dominasi komponen vertikal pada derau listrik buatan di area perkotaan</li>
    <li>Keunggulan pemasangan dipol horizontal pada frekuensi HF/VHF tertentu</li>
    <li>Celah isolasi terhadap sinyal datang bersudut elevasi tinggi</li>
    <li>Trade-off antara jangkauan permukaan dan ketenangan lantai derau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio sinyal terhadap derau (SNR, dB), derau buatan manusia (man-made noise) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kualitatif SNR: $\text{SNR}_{\text{dB}} = P_{r,\text{dBm}} - N_{\text{dBm}}$. Walau monopole vertikal kuat menerima sinyal permukaan, pada lingkungan padat peralatan listrik ia juga menangkap komponen derau vertikal lebih kuat [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita HF perkotaan, operator sering memilih dipol horizontal tinggi untuk menekan derau vertikal dari lampu dan catu daya lokal. Latihan: jelaskan kapan monopole vertikal tetap unggul meski derau lokal lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan derau bersifat konseptual; tidak menurunkan model statistik derau ITU-R P.372 lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4E (suhu derau) dengan Bab 14 (propagasi gelombang permukaan).</p>
  <h4>Kesalahan umum</h4><p>Menilai antena terima hanya dari gain tertinggi tanpa memeriksa kecocokan polarisasi terhadap sumber sinyal dan derau.</p>
  </details>
  <details>
  <summary><h3>E. Skenario keputusan desain: studi kasus 3 aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca memutuskan monopole atau dipol pada tiga skenario rekayasa nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rekomendasi antena beralasan kuantitatif untuk pemancar AM, penerima kendaraan VHF, dan titik akses WiFi [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus 1: Menara pemancar AM $1\text{ MHz}$ (monopole vertikal dengan radial)</li>
    <li>Kasus 2: Tautan radio kendaraan $150\text{ MHz}$ (monopole $\lambda/4$ di atap baja)</li>
    <li>Kasus 3: Dipol lipat atau sleeve pada ruang terbuka $2{,}4\text{ GHz}$</li>
    <li>Ringkasan trade-off biaya, ukuran, dan efisiensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria keputusan: frekuensi, panjang fisik, ketersediaan ground plane, kebutuhan SWR, dan pola pancar [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks skoring berdasar 4 parameter: (1) ukuran listrik fisik, (2) ketersediaan bidang tanah, (3) kecocokan $Z_A$ terhadap $Z_0$, (4) pola radiasi yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada AM $1\text{ MHz}$, dipol vertikal membutuhkan tinggi hampir $150\text{ m}$ terangkat di udara bebas, sedangkan monopole $\lambda/4$ cukup menara $75\text{ m}$ berdiri di tanah. Latihan: lakukan hal serupa untuk frekuensi $5\text{ GHz}$ ($\lambda/4 = 1{,}5\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas biaya komersial manufaktur maupun regulasi perizinan frekuensi spesifik negara.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan elemen tunggal dan membuka bab saluran transmisi (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pilihan monopole pada semua frekuensi tanpa memeriksa apakah bidang tanah yang memadai tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teori Saluran Transmisi, Koefisien Refleksi, dan SWR</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana ketidakcocokan impedansi antara antena dan saluran transmisi menciptakan gelombang pantul dan rugi daya.</p>
  <details>
  <summary><h3>A. Impedansi karakteristik $Z_0$ dan perambatan pada saluran</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter dasar kabel koaksial dan saluran kembar sebagai penghubung pemancar ke antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti fisis impedansi karakteristik $Z_0$, kecepatan rambat $v_p$, dan faktor kecepatan (VF) kabel [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model saluran transmisi tak merugi $Z_0 = \sqrt{L'/C'}$</li>
    <li>Kecepatan rambat $v_p = 1/\sqrt{L'C'} = c / \sqrt{\varepsilon_r}$</li>
    <li>Panjang gelombang terpandu $\lambda_g = \text{VF} \cdot \lambda_0$</li>
    <li>Nilai standar komersial $50\,\Omega$ (daya/RF) dan $75\,\Omega$ (rugi minimum/TV)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik $Z_0$ ($\Omega$), induktansi per panjang $L'$ (H/m), kapasitansi per panjang $C'$ (F/m), dan faktor kecepatan $\text{VF}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z_0 = \sqrt{L'/C'}$, $v_p = c / \sqrt{\varepsilon_r}$, $\text{VF} = v_p/c = 1/\sqrt{\varepsilon_r}$, dan $\lambda_g = \text{VF}\cdot\lambda_0$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kabel koaksial dielektrik polietilena padat ($\varepsilon_r = 2{,}25$), $\text{VF} = 0{,}667$. Untuk $f = 100\text{ MHz}$ ($\lambda_0 = 2{,}998\text{ m}$), panjang gelombang di kabel adalah $\lambda_g = 1{,}999\text{ m}$. Latihan: hitung panjang fisik saluran $\lambda_g/4$ pada kabel tersebut ($0{,}500\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mode tinggi pandu gelombang persegi/lingkaran (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat wajib bagi Bab 9B–C (refleksi, SWR) dan Bab 10 (transformator $\lambda/4$).</p>
  <h4>Kesalahan umum</h4><p>Memotong kabel koaksial sepanjang seperempat gelombang menggunakan $\lambda_0$ ruang bebas tanpa mengalikan faktor kecepatan VF.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien refleksi tegangan $\Gamma$ dan return loss</h3></summary>
  <p><strong>Catatan:</strong> Menguantifikasi besar dan fasa gelombang yang dipantulkan kembali dari terminal antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien refleksi kompleks $\Gamma$ dan rugi pantul (return loss, RL) dari impedansi beban $Z_A$ dan $Z_0$ [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\Gamma = (Z_A - Z_0)/(Z_A + Z_0)$</li>
    <li>Kasus ekstrem: hubungan singkat ($\Gamma=-1$), terbuka ($\Gamma=+1$), dan cocok ($\Gamma=0$)</li>
    <li>Hubungan langsung dengan parameter hamburan $|S_{11}| = |\Gamma|$</li>
    <li>Definisi Return Loss $\text{RL} = -20\log_{10}|\Gamma|$ (dB)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien refleksi $\Gamma$, impedansi beban $Z_A$ ($\Omega$), impedansi saluran $Z_0$ ($\Omega$), dan $\text{RL}$ (dB) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Gamma = \frac{Z_A - Z_0}{Z_A + Z_0}$ dan $\text{RL} = -20\log_{10}|\Gamma|$. Persentase daya terpantul adalah $|\Gamma|^2 \times 100\%$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi terverifikasi: dipol $73{,}13+j0\,\Omega$ pada kabel $50\,\Omega$ memberi $|\Gamma|=0{,}1879$ dan $\text{RL}=14{,}52\text{ dB}$; bila masih memiliki reaktansi ($73{,}13+j42{,}5\,\Omega$), $|\Gamma|=0{,}3715$ dan $\text{RL}=8{,}60\text{ dB}$. Monopole $36{,}565\,\Omega$ pada $50\,\Omega$ memberi $|\Gamma|=0{,}1552$ dan $\text{RL}=16{,}18\text{ dB}$. Latihan: hitung RL untuk beban $150\,\Omega$ pada $50\,\Omega$ ($6{,}02\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada saluran transmisi linier dan beban pasif tanpa umpan balik aktif.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menghitung SWR (Bab 9C) dan mismatch loss (Bab 9D).</p>
  <h4>Kesalahan umum</h4><p>Menulis return loss dengan tanda negatif saat menghitung besar rugi atau mencampurkannya dengan $S_{11}$ dB.</p>
  </details>
  <details>
  <summary><h3>C. Standing Wave Ratio (SWR) dan interpretasi fisiknya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pola tegangan maksimum-minimum sepanjang saluran akibat superposisi gelombang maju dan pantul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung SWR dari $|\Gamma|$ maupun sebaliknya dan mengerti ambang operasional SWR yang lazim [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terbentuknya gelombang berdiri akibat interferensi gelombang datang dan pantul</li>
    <li>Definisi $\text{SWR} = V_{\max}/V_{\min} = (1+|\Gamma|)/(1-|\Gamma|)$</li>
    <li>Makna praktis ambang $\text{SWR} = 1{,}0$, $1{,}5$, $2{,}0$, dan $3{,}0$</li>
    <li>Mengapa SWR sama untuk beban $R_L = 100\,\Omega$ dan $R_L = 25\,\Omega$ pada $Z_0 = 50\,\Omega$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio gelombang berdiri $\text{SWR} \ge 1$, tegangan puncak $V_{\max}$, dan tegangan minimum $V_{\min}$ (V) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{SWR} = \frac{1+|\Gamma|}{1-|\Gamma|}$ dan kebalikannya $|\Gamma| = \frac{\text{SWR}-1}{\text{SWR}+1}$. Untuk beban resistif murni $R_A$: $\text{SWR} = \max(R_A/Z_0, Z_0/R_A)$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol $73{,}13\,\Omega$ pada $50\,\Omega$ menghasilkan $\text{SWR} = 1{,}463$; dipol $73{,}13+j42{,}5\,\Omega$ pada $50\,\Omega$ menghasilkan $\text{SWR} = 2{,}182$; dipol $73{,}13\,\Omega$ pada kabel $75\,\Omega$ menghasilkan $\text{SWR} = 1{,}026$. Latihan: hitung $|\Gamma|$ untuk $\text{SWR} = 2{,}0$ ($0{,}3333$) dan $\text{SWR} = 3{,}0$ ($0{,}5000$).</p>
  <h4>Batas Cakupan</h4><p>Pada saluran tak merugi, SWR bernilai konstan sepanjang kabel; pada kabel merugi nyata, SWR tampak mengecil saat diukur di ujung pemancar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat utama bagi Bab 10 (penyesuaian impedansi) dan Bab 19 (pengukuran VNA/SWR meter).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa SWR $2{,}0$ berarti separuh daya pemancar dipantulkan kembali (sebenarnya hanya $11{,}1\%$ yang terpantul).</p>
  </details>
  <details>
  <summary><h3>D. Rugi ketidakcocokan (mismatch loss) dan daya diteruskan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara tepat fraksi daya yang benar-benar masuk ke antena dan dampak panas pada pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung persentase daya diteruskan serta rugi ketidakcocokan dalam desibel [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya diteruskan $P_{\text{trans}} = P_{\text{inc}}(1 - |\Gamma|^2)$</li>
    <li>Rugi ketidakcocokan $\text{ML} = -10\log_{10}(1 - |\Gamma|^2)$ (dB)</li>
    <li>Perbandingan daya terpantul $P_{\text{refl}}/P_{\text{inc}}$ vs rugi dB</li>
    <li>Risiko tegangan lebih dan panas berlebih pada pemancar daya tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daya datang $P_{\text{inc}}$ (W), daya terpantul $P_{\text{refl}}$ (W), dan Mismatch Loss $\text{ML}$ (dB) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_{\text{trans}}/P_{\text{inc}} = 1 - |\Gamma|^2$ dan $\text{ML} = -10\log_{10}(1 - |\Gamma|^2)$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\text{SWR} = 1{,}463$ ($73{,}13\,\Omega$ pada $50\,\Omega$), $P_{\text{trans}} = 96{,}47\%$ dan $\text{ML} = 0{,}156\text{ dB}$. Pada $\text{SWR} = 2{,}0$ ($100\,\Omega$ pada $50\,\Omega$), $P_{\text{trans}} = 88{,}89\%$ dan $\text{ML} = 0{,}512\text{ dB}$. Pada $\text{SWR} = 3{,}0$ ($150\,\Omega$ pada $50\,\Omega$), $P_{\text{trans}} = 75{,}00\%$ dan $\text{ML} = 1{,}249\text{ dB}$. Latihan: hitung daya yang masuk ke antena bila $P_{\text{inc}} = 10\text{ W}$ dan $\text{SWR} = 2{,}0$ ($8{,}89\text{ W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sirkuit proteksi VSWR foldback di dalam penguat daya RF.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9C ke efisiensi total $e_0$ pada Bab 4C dan batas rugi pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Panik mengejar SWR $1{,}00$ alih-alih $1{,}46$ padahal selisih rugi daya hanya $0{,}156\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>E. Rugi kabel koaksial dan efek penyamaran SWR</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kabel panjang yang merugi dapat membuat SWR tampak lebih baik di sisi pemancar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan $|\Gamma|$ saat melewati saluran dengan atenuasi $\alpha\ell$ [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Atenuasi satu arah kabel koaksial dalam dB ($A_{\text{dB}}$)</li>
    <li>Gelombang maju melemah $A_{\text{dB}}$ dan pantulan melemah lagi $A_{\text{dB}}$ (total $2A_{\text{dB}}$)</li>
    <li>Kenaikan palsu nilai RL di sisi pemancar akibat rugi kabel</li>
    <li>Pentingnya melakukan penyesuaian impedansi sedekat mungkin dengan terminal antena</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Atenuasi kabel satu arah $A_{\text{dB}}$ (dB), koefisien refleksi beban $|\Gamma_L|$, dan koefisien refleksi terukur $|\Gamma_{\text{in}}|$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$|\Gamma_{\text{in}}| = |\Gamma_L| e^{-2\alpha\ell} = |\Gamma_L| \cdot 10^{-A_{\text{dB}}/10}$. Artinya $\text{RL}_{\text{in}} = \text{RL}_L + 2A_{\text{dB}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban terbuka sempurna ($|\Gamma_L| = 1$, $\text{RL}_L = 0\text{ dB}$) diujung kabel yang memiliki rugi $3\text{ dB}$, maka di pangkal kabel terbaca $\text{RL}_{\text{in}} = 6\text{ dB}$ ($|\Gamma_{\text{in}}| = 0{,}50$, $\text{SWR} = 3{,}0$) seolah-olah ada antena yang terpasang. Latihan: hitung $\text{SWR}_{\text{in}}$ jika kabel rugi $5\text{ dB}$ diakhiri beban hubung singkat.</p>
  <h4>Batas Cakupan</h4><p>Atenuasi kabel bergantung pada frekuensi dan jenis dielektrik; data spesifik merujuk lembar data pabrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan praktis penting sebelum melakukan pengukuran lapangan di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengukur SWR rendah dari ujung bawah menara kabel panjang lalu menyimpulkan antena di puncak sudah cocok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penyesuaian Impedansi (*Impedance Matching*) dan Transformator $\lambda/4$</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan teknik praktis dan matematis untuk mentransformasi impedansi antena $Z_A$ agar cocok dengan saluran $Z_0$.</p>
  <details>
  <summary><h3>A. Tujuan penyesuaian impedansi dan teorema transfer daya maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip impedansi konjugat kompleks antara sumber dan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat penyesuaian konjugat $Z_L = Z_S^*$ dan membedakannya dari penyesuaian saluran $Z_L = Z_0$ [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat transfer daya maksimum: $R_L = R_S$ dan $X_L = -X_S$</li>
    <li>Penyesuaian tanpa refleksi pada saluran transmisi: $Z_L = Z_0$</li>
    <li>Menghilangkan reaktansi antena terlebih dahulu (resonansi)</li>
    <li>Peran bandwidth jaringan penyesuai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi sumber $Z_S = R_S + jX_S$ ($\Omega$) dan impedansi beban $Z_L = R_L + jX_L$ ($\Omega$) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transfer daya maksimum dari sumber ke beban: $Z_L = Z_S^*$. Pada saluran transmisi tak merugi $Z_0$ riil, pantulan hilang bila $Z_L = Z_0$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena masih memiliki reaktansi $+j42{,}5\,\Omega$ pada $100\text{ MHz}$, diperlukan kapasitor seri bernilai $C = 1/(2\pi f X) = 37{,}4\text{ pF}$ untuk membatalkannya sebelum mencocokkan bagian resistif $73{,}13\,\Omega$. Latihan: hitung induktor seri untuk membatalkan $-j50\,\Omega$ pada $10\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan penyesuai adaptif aktif untuk antena ponsel pintar modern.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9 dan mengarahkan ke metode transformator $\lambda/4$, L-network, dan stub pada Bab 10B–D.</p>
  <h4>Kesalahan umum</h4><p>Memakai elemen resistif (resistor seri/attenuator) untuk menyesuaikan impedansi antena padahal resistor membuang daya sebagai panas.</p>
  </details>
  <details>
  <summary><h3>B. Transformator saluran seperempat panjang gelombang ($\lambda/4$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggunaan sepotong saluran berimpedansi $Z_T = \sqrt{Z_0 R_A}$ untuk mencocokkan beban resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang impedansi karakteristik dan panjang fisik transformator $\lambda/4$ beserta estimasi bandwidth-nya [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus impedansi transformator $Z_{\text{in}} = Z_T^2 / R_A$</li>
    <li>Pemilihan $Z_T = \sqrt{Z_0 R_A}$ untuk beban resistif murni</li>
    <li>Panjang fisik saluran $\ell = \text{VF}\cdot\lambda_0/4$</li>
    <li>Sensitivitas terhadap deviasi frekuensi (sifat pita sempit)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi saluran utama $Z_0$ ($\Omega$), beban resistif $R_A$ ($\Omega$), impedansi transformator $Z_T$ ($\Omega$), dan panjang listrik $\beta\ell = \pi/2$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$Z_T = \sqrt{Z_0 R_A}$ dan panjang fisik $\ell = \frac{c \cdot \text{VF}}{4f_0}$. Di luar frekuensi desain $f_0$, $Z_{\text{in}} = Z_T \frac{R_A + jZ_T\tan(\beta\ell)}{Z_T + jR_A\tan(\beta\ell)}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: mencocokkan dipol $73{,}13\,\Omega$ ke $50\,\Omega$ membutuhkan $Z_T = \sqrt{50 \times 73{,}13} = 60{,}47\,\Omega$; mencocokkan $150\,\Omega$ ke $50\,\Omega$ membutuhkan $Z_T = 86{,}60\,\Omega$; mencocokkan monopole $36{,}565\,\Omega$ ke $50\,\Omega$ membutuhkan $Z_T = 42{,}76\,\Omega$. Latihan: hitung panjang fisik untuk $f_0 = 100\text{ MHz}$ dengan $\text{VF} = 0{,}66$ ($0{,}495\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku langsung untuk beban resistif murni; bila beban kompleks, bagian reaktif harus dibatalkan atau digeser ke titik impedansi riil terlebih dulu.</p>
  <h4>Keterkaitan</h4><p>Sangat populer untuk array antena (Bab 12–13) dan pencatuan antena FM (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan transformator $\lambda/4$ secara langsung pada beban yang masih memiliki reaktansi besar tanpa membatalkan $X_A$.</p>
  </details>
  <details>
  <summary><h3>C. Jaringan L (L-network) elemen terkonsentrasi (L dan C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyesuaian impedansi sederhana memakai dua elemen reaktif tanpa rugi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai induktansi $L$ dan kapasitansi $C$ pada konfigurasi L-network dasar [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua topologi dasar: seri-shunt (untuk $R_A &lt; Z_0$) dan shunt-seri (untuk $R_A &gt; Z_0$)</li>
    <li>Faktor kualitas jaringan $Q = \sqrt{(R_{\text{besar}}/R_{\text{kecil}}) - 1}$</li>
    <li>Pilihan konfigurasi low-pass vs high-pass</li>
    <li>Batas frekuensi praktis komponen SMD/diskrit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi besar $R_{\text{besar}}$, kecil $R_{\text{kecil}}$, faktor $Q$, reaktansi seri $X_s$ ($\Omega$), dan reaktansi paralel $X_p$ ($\Omega$) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $Q = \sqrt{R_{\text{besar}}/R_{\text{kecil}} - 1}$; (2) elemen seri memiliki $|X_s| = Q R_{\text{kecil}}$; (3) elemen paralel memiliki $|X_p| = R_{\text{besar}}/Q$; (4) konversi $|X|$ ke $L = |X|/\omega$ atau $C = 1/(\omega |X|)$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Mencocokkan monopole $36{,}57\,\Omega$ ke $50\,\Omega$ pada $100\text{ MHz}$: $Q = \sqrt{50/36{,}57 - 1} = 0{,}606$. Maka $|X_s| = 22{,}16\,\Omega$ ($L = 35{,}3\text{ nH}$) dan $|X_p| = 82{,}5\,\Omega$ ($C = 19{,}3\text{ pF}$). Latihan: hitung $Q$ untuk transformasi $100\,\Omega$ ke $50\,\Omega$ ($Q=1{,}0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas jaringan $\pi$ atau T tiga elemen untuk kontrol bandwidth bebas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif kompak terhadap transformator $\lambda/4$ pada frekuensi HF/VHF/UHF.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek parasitik kaki komponen ketika merancang L-network di frekuensi GHz.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar penggunaan Smith Chart untuk analisis cepat</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peta impedansi-refleksi visual guna memetakan lintasan matching tanpa aljabar kompleks panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca lokasi titik beban normalisasi, lingkaran SWR konstan, dan pergeseran fasa pada Smith Chart [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi impedansi $z_A = Z_A / Z_0$</li>
    <li>Pusat lingkaran ($1 + j0$) sebagai kondisi cocok sempurna</li>
    <li>Makna lingkaran SWR konstan berpusat di titik asal $\Gamma = 0$</li>
    <li>Arah putar jarum jam menuju generator (toward generator)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi ternormalisasi $z = r + jx$, admitansi ternormalisasi $y = 1/z$, dan sudut refleksi $\theta_\Gamma$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $z_A = (R_A + jX_A)/Z_0$, plot titik di perpotongan lingkaran resistansi $r$ dan busur reaktansi $x$, lalu baca jarak radial $|\Gamma|$ ke tepi luar lingkaran satuan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol $73{,}13 + j42{,}5\,\Omega$ pada $Z_0 = 50\,\Omega$ memiliki $z_A = 1{,}46 + j0{,}85$, berada pada bagian atas (induktif) lingkaran SWR $\approx 2{,}18$. Latihan: tentukan letak titik beban $25 - j25\,\Omega$ ternormalisasi ($0{,}5 - j0{,}5$, bagian bawah/kapasitif).</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; tidak membahas latihan grafis manual multi-stub penuh.</p>
  <h4>Keterkaitan</h4><p>Alat bantu visual standar untuk membaca keluaran VNA di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi impedansi ke $Z_0$ sebelum memplot titik pada Smith Chart.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian pita lebar dan batasan Bode-Fano</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi mendasar antara kesempurnaan nilai SWR dan lebar pita frekuensi yang dapat dicapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan antena pita lebar memerlukan toleransi SWR tertentu dan transformator bertingkat [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas fundamental integral ketidakcocokan Bode-Fano</li>
    <li>Penerimaan $\text{SWR} \le 2{,}0$ sebagai kompromi praktis</li>
    <li>Transformator multi-seksi untuk memperlebar pita kerja</li>
    <li>Keterbatasan matching pada antena sangat kecil secara listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien refleksi maksimum $|\Gamma_m|$ dalam pita kerja dan lebar pita $\Delta\omega$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara kualitatif: menurunkan target $|\Gamma_m|$ menjadi terlalu kecil akan mempersempit bandwidth yang dapat dicapai dengan jaringan pasif berorde tetap [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena stasiun FM komersial ($88\text{–}108\text{ MHz}$, $FBW = 20{,}4\%$) menggunakan elemen tabung tebal dan balun bertingkat agar SWR tetap terjaga di bawah $1{,}5$ sepanjang pita. Latihan: jelaskan mengapa memperkecil $Q$ elemen antena membantu penyesuaian pita lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral batas Bode-Fano untuk beban RC/RL umum secara formal.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 3E (bandwidth) dengan seluruh teknik matching di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mencapai SWR $1{,}01$ di seluruh pita lebar memakai satu jaringan L-network sederhana.</p>
  </details>
  <details>
  <summary><h3>F. Penyesuaian stub tunggal (single-stub tuning) pada saluran transmisi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik penyesuaian impedansi tanpa komponen L/C diskrit menggunakan potongan saluran hubung singkat atau terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan langkah dasar memilih jarak posisi stub $d$ dan panjang stub $\ell_s$ untuk membatalkan bagian reaktif beban kompleks [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip menggeser posisi sepanjang saluran hingga bagian riil admitansi $y(d) = 1 + jb$</li>
    <li>Menambahkan stub paralel bernilai admitansi $-jb$ agar total $y_{\text{in}} = 1 + j0$</li>
    <li>Keunggulan stub hubung-singkat dibandingkan stub terbuka pada frekuensi RF tinggi</li>
    <li>Keterbatasan mekanis ketika frekuensi kerja berubah jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Admitansi ternormalisasi $y = 1/z = g + jb$, jarak penempatan stub $d$ (m), dan panjang stub $\ell_s$ (m) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada saluran $Z_0$ tanpa rugi: pilih $d$ agar $\text{Re}\{Y(d)\} = Y_0 = 1/Z_0$, lalu tentukan panjang stub hubung-singkat dari $Y_{\text{stub}} = -j Y_0 \cot(\beta \ell_s) = -j B(d)$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Stub hubung-singkat berbahan kawat atau potongan koaksial sering dipakai pada antena VHF/UHF dan *gamma match* karena tidak memancarkan energi parasitik dari ujung terbuka. Latihan: pada $f = 100\text{ MHz}$ ($\text{VF} = 0{,}66$), berapa panjang stub hubung-singkat yang menghasilkan $Y_{\text{stub}} = -jY_0$ ($\ell_s = \lambda_g/8 = 0{,}247\text{ m}$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian stub ganda (*double-stub*) maupun desain mikrostrip stub berlebar khusus (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai pelengkap L-network dan transformator $\lambda/4$.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan stub tepat di terminal beban tanpa mengecek apakah bagian riil admitansi sudah sama dengan $1/Z_0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Apertur Efektif, Teorema Resiprositas, dan Persamaan Transmisi Friis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan antena pemancar dan penerima dalam satu kerangka tautan daya ruang bebas.</p>
  <details>
  <summary><h3>A. Konsep luas tangkap atau apertur efektif $A_e$</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan kemampuan antena penerima menyerap daya dari gelombang bidang datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya terima $P_r = S \cdot A_e$ dan menghubungkan apertur efektif dengan gain dan panjang gelombang [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $A_e = P_r / S$ untuk beban yang cocok sempurna dan sepolarisasi</li>
    <li>Hubungan universal $A_e = \frac{\lambda^2}{4\pi} G$</li>
    <li>Mengapa $A_e$ antena kawat bisa jauh lebih besar dari luas penampang fisiknya</li>
    <li>Pengaruh frekuensi tinggi ($\lambda$ kecil) terhadap penurunan daya tangkap antena isotropik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Apertur efektif $A_e$ (m$^2$), kerapatan daya datang $S$ (W/m$^2$), gain linier $G$, dan panjang gelombang $\lambda$ (m) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$A_e = \frac{\lambda^2}{4\pi} G$ dan $P_r = S \cdot A_e$ (bila polarisasi dan impedansi cocok sempurna) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: dipol setengah gelombang ($G = 1{,}643$, $2{,}16\text{ dBi}$) pada WiFi $2{,}4\text{ GHz}$ ($\lambda = 0{,}1249\text{ m}$) memiliki $A_e = 20{,}371\text{ cm}^2$, jauh lebih besar daripada ketebalan fisiknya. Latihan: hitung $A_e$ dipol $\lambda/2$ pada FM $100\text{ MHz}$ ($1{,}175\text{ m}^2$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan gelombang datang berupa gelombang bidang seragam di medan jauh.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan pembentuk langsung persamaan Friis pada Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas tangkap antena kawat memakai perkalian panjang $\times$ diameter kawat.</p>
  </details>
  <details>
  <summary><h3>B. Teorema resiprositas antena (pancar vs terima)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa pola radiasi, impedansi, dan gain sebuah antena identik saat dipakai memancar maupun menerima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan teorema resiprositas Lorentz pada antena pasif dan menyebutkan syarat berlakunya [S-1][S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat medium linier, pasif, dan isotropik</li>
    <li>Kesamaan pola radiasi pancar dan pola sensitivitas terima</li>
    <li>Kesamaan impedansi terminal $Z_{A,\text{tx}} = Z_{A,\text{rx}}$</li>
    <li>Pengecualian ketika terdapat bahan ferit bermagnetisasi atau komponen aktif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema resiprositas Lorentz, media linier dan isotropik, serta sifat simetri matriks impedansi $Z_{12} = Z_{21}$ [S-1][S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara rangkaian dua-port: jika $I_1$ pada antena 1 menimbulkan tegangan buka $V_2$ pada antena 2, maka arus yang sama $I_2 = I_1$ pada antena 2 menimbulkan $V_1 = V_2$ pada antena 1 [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebab resiprositas inilah pengukuran pola antena di laboratorium cukup dilakukan pada mode terima sementara menara acuan memancar (atau sebaliknya). Latihan: sebutkan satu contoh sistem yang melanggar resiprositas (misalnya isolator ferit aktif atau penguat LNA terintegrasi).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk antena pasif tanpa elemen non-linier atau bias magnetik pada plasma/ferit.</p>
  <h4>Keterkaitan</h4><p>Menjustifikasi pemakaian satu nilai $G$ yang sama untuk mode TX dan RX di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa antena yang dirancang khusus menerima harus memiliki pola fisik berbeda total dari antena pemancar.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan transmisi Friis dan Free-Space Path Loss (FSPL)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar perhitungan anggaran daya tautan ruang bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya terima $P_r$ dan rugi lintasan ruang bebas (FSPL) baik dalam satuan linier maupun desibel [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi dari $S = P_t G_t / (4\pi d^2)$ dikali $A_{e,r} = \frac{\lambda^2}{4\pi} G_r$</li>
    <li>Definisi $\text{FSPL} = (4\pi d / \lambda)^2$</li>
    <li>Bentuk praktis logaritmik dalam dBm dan dBi</li>
    <li>Faktor koreksi ketidakcocokan impedansi dan polarisasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daya pancar $P_t$ (W atau dBm), gain pemancar $G_t$ dan penerima $G_r$ (dBi), jarak $d$ (m), dan $\text{FSPL}$ (dB) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi d}\right)^2 (1-|\Gamma_t|^2)(1-|\Gamma_r|^2)|\hat{\rho}_t\cdot\hat{\rho}_r|^2$. Dalam dB: $P_{r,\text{dBm}} = P_{t,\text{dBm}} + G_{t,\text{dBi}} + G_{r,\text{dBi}} - \text{FSPL}_{\text{dB}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: WiFi $2{,}4\text{ GHz}$ dengan $P_t = 100\text{ mW}$ ($20\text{ dBm}$), $G_t = G_r = 2{,}15\text{ dBi}$, dan $d = 30\text{ m}$ menghasilkan $\text{FSPL} = 69{,}59\text{ dB}$ serta $P_r = 29{,}550\text{ nW}$ ($-45{,}29\text{ dBm}$). Latihan: hitung kenaikan FSPL saat jarak digandakan dari $30\text{ m}$ menjadi $60\text{ m}$ ($+6{,}02\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid di zona medan jauh ($d \ge 2D^2/\lambda$) dan tanpa halangan maupun pantulan lintasan jamak.</p>
  <h4>Keterkaitan</h4><p>Dipakai secara luas pada studi kasus aplikasi Bab 16 (seluler) dan Bab 17 (WiFi).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa sinyal $5\text{ GHz}$ merambat lebih lemah di udara karena diserap oksigen, padahal kenaikan $6{,}38\text{ dB}$ dibanding $2{,}4\text{ GHz}$ murni akibat menyusutnya $A_e \propto \lambda^2$.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan anggaran tautan (link budget) dasar</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan daya pancar, rugi kabel, gain antena, path loss, dan margin pudaran ke satu neraca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel link budget sederhana untuk mengevaluasi kelayakan komunikasi radio [S-2][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan penguatan ($P_t$, $G_t$, $G_r$) dan pengurangan rugi ($L_t$, $L_r$, FSPL, $L_{\text{misc}}$)</li>
    <li>Definisi EIRP (Effective Isotropically Radiated Power)</li>
    <li>Konsep margin pudaran (fade margin) terhadap sensitivitas penerima</li>
    <li>Pengenalan batas daya terima minimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>$\text{EIRP} = P_{t,\text{dBm}} - L_{t,\text{dB}} + G_{t,\text{dBi}}$, sensitivitas penerima $S_{\text{rx}}$ (dBm), dan margin tautan (dB) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{Margin} = (\text{EIRP} - \text{FSPL} - L_{\text{lain}} + G_{r,\text{dBi}} - L_{r,\text{dB}}) - S_{\text{rx}}$. Tautan layak jika Margin $&gt; 0\text{ dB}$ (lazimnya $\ge 10$–$20\text{ dB}$ untuk mengantisipasi pudaran) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan contoh WiFi sebelumnya ($P_r = -45{,}29\text{ dBm}$) bila ditambah rugi dinding $15\text{ dB}$ dan rugi kabel total $2\text{ dB}$, daya terima turun ke $-62{,}29\text{ dBm}$. Jika sensitivitas penerima $-80\text{ dBm}$, margin tautan $17{,}71\text{ dB}$. Latihan: hitung EIRP dari $P_t = 20\text{ dBm}$, $L_t = 1\text{ dB}$, $G_t = 5\text{ dBi}$ ($24\text{ dBm}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan bit error rate (BER), skema modulasi digital, atau coding gain (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode analisis kuantitatif untuk Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai daya dalam watt secara linier saat menggunakan rumus desibel (atau sebaliknya).</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan model ruang bebas di lingkungan nyata</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan faktor luar yang membuat daya terima aktual menyimpang dari prediksi Friis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan efek ruang bebas dari interferensi dua-sinar tanah, bayangan gedung, dan redaman hujan [S-2][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model pantulan dua-sinar (two-ray) dengan peluruhan $1/d^4$ pada jarak jauh</li>
    <li>Efek bayangan (shadowing) oleh bukit dan bangunan tinggi</li>
    <li>Pudaran skala kecil (fast fading) akibat lintasan jamak</li>
    <li>Kapan harus beralih ke model ground wave (Bab 14) atau sky wave (Bab 15)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponen rugi lintasan $n$ ($n=2$ ruang bebas, $n \approx 3$–$4$ perkotaan), jarak breakpoint [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan umum log-distance: $\text{PL}(d) = \text{PL}(d_0) + 10 n \log_{10}(d/d_0)$ (dB). Pada ruang bebas $n = 2$, sedangkan dalam gedung bersekat $n$ dapat mencapai $3$ hingga $4$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $n = 3{,}5$, menggandakan jarak menurunkan daya sebesar $10\times 3{,}5\times 0{,}301 = 10{,}54\text{ dB}$, jauh lebih tajam dibanding ruang bebas $6{,}02\text{ dB}$. Latihan: hitung rugi tambahan untuk $d=60\text{ m}$ vs $d_0=10\text{ m}$ bila $n=3$ ($23{,}34\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Model statistik spesifik per kota (Okumura-Hata/COST-231) hanya dikenalkan konseptual di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Membuka jembatan dari Bab 11 menuju propagasi bumi pada Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Memakai persamaan Friis ruang bebas tanpa penyesuaian untuk memprediksi jangkauan WiFi menembus tiga dinding beton.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar Susunan Antena (*Antenna Array*) Dua Elemen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip superposisi fasa dua elemen identik sebagai dasar pengarah berkas tanpa memutar struktur fisik.</p>
  <details>
  <summary><h3>A. Prinsip perkalian pola (pattern multiplication)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan pola total susunan antena menjadi hasil kali pola elemen tunggal dan faktor susunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan teorema perkalian pola dan menuliskan syarat berlakunya [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan total sebagai penjumlahan vektor medan tiap elemen</li>
    <li>Asumsi elemen identik, berorientasi sama, dan tanpa perubahan arus akibat kopling</li>
    <li>Pemisahan $F_{\text{total}}(\theta,\phi) = F_{\text{elemen}}(\theta,\phi) \times \text{AF}(\theta,\phi)$</li>
    <li>Keuntungan analisis cepat saat mengganti elemen dasar (mis. isotropik ke dipol $\lambda/2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor elemen $F_{\text{elemen}}$, faktor susunan (*array factor*) $\text{AF}$, dan beda jarak lintasan $d\cos\theta$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mathbf{E}_{\text{total}} = \mathbf{E}_{\text{elemen}} \cdot \text{AF}$. Untuk dua elemen sama kuat berjarak $d$ dengan beda fasa eksitasi $\beta$: $\text{AF} = 2\cos\left(\frac{kd\cos\theta + \beta}{2}\right)$ (magnitudo) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua dipol $\lambda/2$ berjarak $d = \lambda/2$ sefasa ($\beta = 0$) sepanjang sumbu $z$ menghasilkan nol pada $\theta = 0^\circ, 180^\circ$ dan maksimum kuat pada bidang tegak lurus $\theta = 90^\circ$. Latihan: hitung $\psi = kd\cos\theta + \beta$ untuk $d=\lambda/2$, $\beta=0$, $\theta=60^\circ$ ($\pi/2\text{ rad}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan saling kopling elektromagnetik (*mutual coupling*) antar-elemen pada jarak dekat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 12B–D dan generalisasi $N$-elemen di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan perkalian pola secara langsung untuk dua antena yang berbeda orientasi atau berbeda jenis.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi broadside dua elemen ($\beta = 0$)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis radiasi maksimum tegak lurus terhadap sumbu penghubung kedua elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah maksimum dan lokasi nol pada susunan broadside dua elemen untuk berbagai jarak $d$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat eksitasi sefasa $\beta = 0$</li>
    <li>Arah maksimum selalu pada $\theta = 90^\circ$ (tegak lurus garis sumbu)</li>
    <li>Lokasi nol pertama saat $d = \lambda/2$ berada pada $\theta = 0^\circ$ dan $180^\circ$</li>
    <li>Munculnya lobus kisi (*grating lobes*) jika jarak $d \ge \lambda$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Beda fasa total $\psi = kd\cos\theta + \beta$, sudut pengamatan $\theta$ diukur dari garis sumbu array [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\beta = 0$: $\text{AF}_{\text{norm}} = \left|\cos\left(\frac{\pi d}{\lambda}\cos\theta\right)\right|$. Nol terjadi ketika $\frac{\pi d}{\lambda}\cos\theta = \pm \frac{\pi}{2}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $d = \lambda/2$ dan $\beta = 0$: $\text{AF}_{\text{norm}} = |\cos(\frac{\pi}{2}\cos\theta)|$. Titik setengah daya terjadi pada $\cos\theta = \pm 0{,}5$, yaitu $\theta = 60^\circ$ dan $120^\circ$, sehingga $\text{HPBW} = 60^\circ$. Latihan: tentukan posisi nol jika $d = \lambda$ ($\theta = 60^\circ, 120^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas array dua elemen planar dua dimensi penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan dengan konfigurasi endfire pada Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua elemen broadside terlalu jauh ($d = 1{,}5\lambda$) sehingga timbul lobus samping raksasa sebesar lobus utama.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi endfire dua elemen ($\beta = \pm kd$)</h3></summary>
  <p><strong>Catatan:</strong> Menggeser arah radiasi maksimum sejajar dengan sumbu penghubung kedua elemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat fasa endfire searah $+z$ maupun $-z$ dan membandingkan pola dengan broadside [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat beda fasa $\beta = -kd$ untuk maksimum di $\theta = 0^\circ$</li>
    <li>Syarat $\beta = +kd$ untuk maksimum di $\theta = 180^\circ$</li>
    <li>Pola kardioid unik saat $d = \lambda/4$ dan $\beta = -\pi/2$</li>
    <li>Rasio depan-ke-belakang (F/B) tinggi tanpa cermin logam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa progresif $\beta$ (rad), pola kardioid, dan rasio F/B [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $d = \lambda/4$ ($kd = \pi/2$) dan $\beta = -\pi/2$: $\text{AF}_{\text{norm}} = \left|\cos\left(\frac{\pi}{4}(\cos\theta - 1)\right)\right|$. Pada $\theta = 0^\circ$, $\text{AF} = 1$; pada $\theta = 180^\circ$, $\text{AF} = 0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Susunan dua menara AM berjarak $\lambda/4$ dengan beda fasa $90^\circ$ sering dipakai untuk mengarahkan siaran menjauhi kota atau perbatasan negara lain tanpa meradiasikan ke arah belakang. Latihan: cek nilai AF pada $\theta = 90^\circ$ ($0{,}707$, yaitu $-3\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kedua elemen memiliki amplitudo arus tepat sama ($I_1 = I_2$).</p>
  <h4>Keterkaitan</h4><p>Dipakai secara konseptual pada pengenalan antena Yagi-Uda dan siaran AM terarah.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada $\beta$ sehingga arah radiasi maksimum berbalik $180^\circ$ ke arah yang justru harus dilindungi.</p>
  </details>
  <details>
  <summary><h3>D. Efek saling kopling (*mutual coupling*) pengantar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa elemen berdekatan saling memengaruhi impedansi dan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali penyebab pergeseran SWR dan pola saat jarak antar-elemen diperkecil di bawah $\lambda/2$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi tegangan oleh medan dekat elemen tetangga</li>
    <li>Konsep impedansi mutual $Z_{12}$ dan impedansi aktif $Z_{1,\text{in}} = Z_{11} + Z_{12}(I_2/I_1)$</li>
    <li>Kenaikan pengaruh kopling saat jarak $d &lt; \lambda/2$</li>
    <li>Pemanfaatan kopling secara sengaja pada elemen parasitik (reflektor/direktor)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Impedansi diri $Z_{11}$ ($\Omega$), impedansi mutual $Z_{12}$ ($\Omega$), dan elemen parasitik [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Model rangkaian dua-elemen: $V_1 = Z_{11} I_1 + Z_{12} I_2$ dan $V_2 = Z_{21} I_1 + Z_{22} I_2$. Jika $I_2 = I_1$, impedansi masukan elemen 1 bergeser sebesar $Z_{12}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua dipol $\lambda/2$ sejajar dengan jarak $d = 0{,}5\lambda$, impedansi mutual $Z_{12} \approx -12{,}5 - j29{,}9\,\Omega$ menyebabkan impedansi masukan masing-masing dipol bergeser nyata dari $73{,}1\,\Omega$. Latihan: jelaskan mengapa elemen parasitik pada antena Yagi dapat menerima arus tanpa kabel catu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan matriks penuh S-parameter maupun teknik dekopling MIMO lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12A–C ke tantangan integrasi array pada Bab 13 dan BTS seluler (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Merancang jaringan pembagi daya array memakai asumsi tiap elemen selalu tepat $50\,\Omega$ tanpa menguji kopling.</p>
  </details>
  <details>
  <summary><h3>E. Jaringan pencatuan paralel dan beda panjang kabel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara sederhana menciptakan amplitudo sama dan fasa $\beta$ yang diinginkan memakai saluran koaksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda panjang kabel koaksial $\Delta\ell$ untuk menghasilkan beda fasa $\beta$ tertentu [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagi daya paralel (splitter) untuk dua elemen identik</li>
    <li>Hubungan beda fasa dengan panjang saluran $\beta = 2\pi \Delta\ell / \lambda_g$</li>
    <li>Peran faktor kecepatan VF kabel koaksial</li>
    <li>Penggunaan transformator $\lambda/4$ ketika dua beban $50\,\Omega$ diparalel ($25\,\Omega \to 50\,\Omega$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Selisih panjang kabel $\Delta\ell$ (m), panjang gelombang terpandu $\lambda_g = \text{VF}\cdot\lambda_0$ (m), dan fasa tunda $\beta$ (rad) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta\ell = \frac{\beta_{\text{rad}}}{2\pi} \cdot \text{VF} \cdot \lambda_0$. Bila dua beban $50\,\Omega$ diparalel menjadi $25\,\Omega$, transformator $\lambda/4$ membutuhkan $Z_T = \sqrt{50\times 25} = 35{,}36\,\Omega$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan tunda fasa $90^\circ$ ($\pi/2\text{ rad}$) pada $100\text{ MHz}$ memakai kabel $\text{VF}=0{,}66$, selisih panjang adalah $\Delta\ell = 0{,}25 \times 0{,}66 \times 2{,}998 = 0{,}495\text{ m}$. Latihan: hitung $\Delta\ell$ untuk tunda $180^\circ$ pada $2{,}4\text{ GHz}$ dengan $\text{VF}=0{,}70$ ($4{,}37\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain Wilkinson power divider maupun fase shifter elektronik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 10B (transformator $\lambda/4$) dengan implementasi praktis array dua elemen.</p>
  <h4>Kesalahan umum</h4><p>Membuat tunda fasa $90^\circ$ menggunakan $\lambda_0/4$ tanpa faktor kecepatan VF kabel sehingga fasa aktual meleset sekitar $50\%$ lebih besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Susunan Linier Seragam $N$-Elemen dan *Beam Steering*</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep dua elemen menjadi susunan $N$-elemen seragam untuk membentuk berkas tajam dan mengarahkannya secara elektronik.</p>
  <details>
  <summary><h3>A. Faktor susunan deret geometri $N$-elemen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk tertutup Faktor Susunan (*Array Factor*) untuk $N$ elemen berjarak sama $d$ dengan beda fasa progresif $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi fungsi $\text{AF}_n(\psi)$ untuk sembarang jumlah elemen $N$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan deret geometri $\sum_{n=0}^{N-1} e^{jn\psi}$</li>
    <li>Bentuk tertutup ternormalisasi $\text{AF}_n = \frac{\sin(N\psi/2)}{N\sin(\psi/2)}$</li>
    <li>Lokasi maksimum utama saat $\psi = 0$</li>
    <li>Bentuk karakter sinc saat $N$ besar dan sudut sempit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jumlah elemen $N$, jarak antar-elemen $d$ (m), beda fasa progresif $\beta$ (rad), dan variabel sudut $\psi = kd\cos\theta + \beta$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{AF}_n(\psi) = \frac{1}{N} \left|\frac{\sin(N\psi/2)}{\sin(\psi/2)}\right|$ dengan $\psi = kd\cos\theta + \beta$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $N=4$ elemen, nol muncul pada $\psi = \pm \pi/2, \pm \pi$, yaitu ketika $N\psi/2 = m\pi$ ($m \ne 0, N$). Latihan: evaluasi batas $\lim_{\psi\to 0}\text{AF}_n(\psi)$ menggunakan aturan L'Hôpital ($1{,}0$).</p>
  <h4>Batas Cakupan</h4><p>Asumsi eksitasi amplitudo seragam (*uniform linear array*, ULA) tanpa bobot jendela Chebyshev/binomial.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 12A dan menjadi landasan bagi Bab 13B–D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nilai $\text{AF}_n$ tepat di $\psi = 0$ langsung memakai pembagian $0/0$ alih-alih nilai limit $1$.</p>
  </details>
  <details>
  <summary><h3>B. Penyempitan lebar berkas dan peningkatan direktifitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan antara jumlah elemen $N$ dengan lebar berkas dan penguatan arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan HPBW, FNBW, dan direktifitas pendekatan untuk susunan broadside $N$-elemen [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makin besar panjang total apertur $L = (N-1)d$, makin sempit lebar berkas</li>
    <li>Rumus aproksimasi $\text{HPBW} \approx 0{,}886\lambda / (Nd)$ (rad) untuk $N$ besar</li>
    <li>Penguatan direktifitas sebanding dengan jumlah elemen $D \approx 2Nd/\lambda$</li>
    <li>Konsekuensi praktis: tiap penggandaan $N$ menaikkan gain sekitar $+3\text{ dB}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Panjang susunan $Nd$ (m), $\text{HPBW}$ (rad atau derajat), dan direktifitas broadside $D_0$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi broadside seragam ($d = \lambda/2$): $D_0 \approx N$ (isotropik) dan $\text{HPBW} \approx 101{,}5^\circ / N$ untuk $N$ cukup besar [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk array $N = 8$ elemen isotropik berjarak $d = \lambda/2$, direktifitas mendekati $D_0 \approx 8$ ($9{,}03\text{ dBi}$) dan $\text{HPBW} \approx 12{,}7^\circ$. Latihan: perkirakan gain tambahan jika array $4$ elemen ditingkatkan menjadi $16$ elemen ($+6{,}02\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi $D_0 \approx N$ berlaku pada jarak tepat $d = \lambda/2$; pada jarak lebih kecil atau lebih besar nilainya berubah.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan desain antena panel sektor BTS bertumpuk vertikal di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan $N$ selalu menurunkan tingkat lobus samping relatif (pada ULA, SLL pertama tetap sekitar $-13{,}26\text{ dB}$).</p>
  </details>
  <details>
  <summary><h3>C. Lobus samping pertama dan pengantar bobot amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan batas lobus samping $-13{,}26\text{ dB}$ pada ULA serta cara menekannya lewat pembobotan tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa ULA selalu memiliki SLL pertama sekitar $-13{,}3\text{ dB}$ dan mengenali trade-off tapering amplitudo [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio lobus samping pertama ULA besar konvergen ke $2/(3\pi) \approx -13{,}26\text{ dB}$</li>
    <li>Konsep tapering (pengecilan amplitudo pada elemen tepi)</li>
    <li>Perbandingan ULA, distribusi binomial (nol side lobe), dan Dolph-Chebyshev</li>
    <li>Trade-off antara penurunan SLL dan pelebaran HPBW</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio lobus samping (*Side Lobe Level*, SLL dB) dan pembobotan amplitudo (*tapering*) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada fungsi sinc besar, puncak lobus samping pertama terjadi di $N\psi/2 \approx 3\pi/2$, memberi rasio amplitudo $2/(3\pi) = 0{,}2122$ atau $20\log_{10}(0{,}2122) = -13{,}46\text{ dB}$ (batas asimtotik ULA seragam mendekati $-13{,}26\text{ dB}$ hingga $-13{,}46\text{ dB}$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan arus elemen tepi pada panel seluler membantu mengurangi interferensi ke sel tetangga meski berkas utama sedikit lebih lebar. Latihan: bandingkan keunggulan ULA vs tapering binomial untuk sistem radar atau BTS padat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinomial Chebyshev penuh untuk sintesis array tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13A–B ke kontrol interferensi BTS pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Berusaha menekan lobus samping di bawah $-20\text{ dB}$ hanya dengan menambah jumlah elemen pada eksitasi seragam.</p>
  </details>
  <details>
  <summary><h3>D. Pengarahan berkas (*beam steering*) dan syarat anti-grating lobe</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membelokkan berkas utama ke sudut $\theta_0$ secara elektronik dengan mengatur fasa $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda fasa progresif $\beta$ untuk sudut kemudi $\theta_0$ dan jarak maksimum $d_{\max}$ agar bebas lobus kisi [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pemindaian $\beta = -kd\cos\theta_0$</li>
    <li>Keunggulan beam steering elektronik dibandingkan rotor mekanik</li>
    <li>Syarat jarak maksimum bebas grating lobe: $d / \lambda &lt; 1 / (1 + |\cos\theta_0|)$</li>
    <li>Pelebaran berkas ketika sudut menjauhi arah broadside</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut kemudi berkas $\theta_0$ (derajat diukur dari sumbu array), beda fasa $\beta$ (rad), dan grating lobe [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Agar maksimum utama berada di $\theta_0$, atur $\psi(\theta_0) = 0 \Rightarrow \beta = -kd\cos\theta_0$. Untuk bebas grating lobe di semua sudut pandang termasuk endfire, syarat ketatnya adalah $d &lt; \lambda/2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengarahkan berkas ke $\theta_0 = 60^\circ$ ($\cos 60^\circ = 0{,}5$) dengan $d = \lambda/2$ ($kd = \pi$), diperlukan $\beta = -\pi/2\text{ rad}$ ($-90^\circ$). Jarak maksimum agar tidak muncul grating lobe pada pemindaian sampai $60^\circ$ adalah $d_{\max} = \lambda / (1 + 0{,}5) = 0{,}667\lambda$. Latihan: hitung $\beta$ untuk $\theta_0 = 120^\circ$ ($+90^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur hybrid beamforming atau DSP phased-array 5G mmWave (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12–13 dengan aplikasi downtilt elektrik pada antena seluler (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak antar-elemen $d = 0{,}9\lambda$ sambil memindai berkas ke sudut miring tajam sehingga muncul berkas kembar (grating lobe) tak diinginkan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh konseptual antena Yagi-Uda dan panel sektor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan realisasi praktis susunan elemen linier pada kehidupan sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali peran elemen reflektor, driven element, dan direktor pada antena Yagi-Uda serta susunan dipol pada panel BTS [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur Yagi-Uda: 1 elemen catu, 1 reflektor (sedikit lebih panjang), dan direktor (lebih pendek)</li>
    <li>Mekanisme perbedaan panjang menciptakan pergeseran fasa induktif/kapasitif endfire</li>
    <li>Susunan vertikal dipol kolinear pada antena sektor seluler</li>
    <li>Konsep downtilt mekanis vs elektris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Driven element, reflector, director, dan antena sektor kolinear [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Yagi-Uda, reflektor berjarak $\approx 0{,}2\lambda$ bersifat induktif (fasa tertinggal) dan direktor bersifat kapasitif (fasa mendahului), menghasilkan pola endfire kuat ke arah direktor [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena TV VHF/UHF rumahan berjenis Yagi 5 elemen mampu mencapai gain sekitar $8$–$10\text{ dBi}$, jauh melampaui dipol tunggal $2{,}15\text{ dBi}$. Latihan: identifikasi arah pancar maksimum antena Yagi dari panjang batang-batang paralelnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya bersifat pengantar konseptual tanpa optimasi numerik jarak antar-direktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penutup teori array menuju propagasi gelombang bumi pada Bab 14–15.</p>
  <h4>Kesalahan umum</h4><p>Memasang antena Yagi terbalik dengan reflektor terpanjang menghadap ke menara pemancar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Propagasi Gelombang Permukaan (*Ground Wave*) dan Pengaruh Tanah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme rambat gelombang radio yang menempel mengikuti kelengkungan permukaan bumi pada frekuensi rendah hingga menengah.</p>
  <details>
  <summary><h3>A. Mekanisme perambatan gelombang permukaan dan difraksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gelombang dapat menjangkau daerah di balik cakrawala tanpa pantulan ionosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme miringnya muka gelombang (wave tilt) dan difraksi yang menjaga gelombang tetap menyusuri bumi [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interaksi gelombang dengan permukaan tanah yang memiliki konduktivitas terbatas</li>
    <li>Kemiringan muka gelombang ke depan (wave tilt) akibat serapan energi di tanah</li>
    <li>Dominasi pita LF ($30$–$300\text{ kHz}$) dan MF ($300\text{ kHz}$–$3\text{ MHz}$)</li>
    <li>Kestabilan sinyal siang dan malam dibandingkan propagasi langit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas tanah $\sigma$ (S/m), permitivitas relatif $\varepsilon_r$, frekuensi $f$ (Hz), dan redaman jarak [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedalaman penetrasi di tanah mengikuti kedalaman kulit $\delta_s = 1/\sqrt{\pi f \mu_0 \sigma}$ untuk konduktor baik ($\sigma \gg \omega\varepsilon$). Makin tinggi frekuensi $f$, makin besar arus terinduksi di permukaan tanah sehingga redaman jarak meningkat drastis [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Perbandingan kedalaman kulit terverifikasi pada $f = 1\text{ MHz}$: air laut ($\sigma = 4\text{ S/m}$) memiliki $\delta_s = 0{,}252\text{ m}$ (sangat konduktif, redaman kecil), sedangkan tanah kering ($\sigma = 10^{-3}\text{ S/m}$) memiliki $\delta_s = 15{,}92\text{ m}$ (redaman jauh lebih besar). Latihan: hitung $\delta_s$ pada $f = 500\text{ kHz}$ untuk air laut ($0{,}356\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi fungsi atenuasi Norton penuh atau integral Sommerfeld kompleks.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pilihan monopole vertikal AM (Bab 7–8) dan perbandingan sky wave (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang permukaan dapat dipakai efektif untuk jangkauan ratusan kilometer pada pita FM $100\text{ MHz}$ atau WiFi $2{,}4\text{ GHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa polarisasi vertikal wajib untuk ground wave</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa medan listrik horizontal cepat terhubung singkat di dekat tanah konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan syarat batas tangensial tanah yang meniadakan gelombang permukaan berpolarisasi horizontal [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas medan listrik tangensial $E_t \approx 0$ di permukaan konduktor</li>
    <li>Peluruhan cepat komponen horizontal pada jarak beberapa panjang gelombang</li>
    <li>Ketahanan komponen vertikal $E_z$ tegak lurus permukaan tanah</li>
    <li>Alasan menara siaran AM komersial selalu dipasang tegak lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Komponen medan tangensial $E_t$ (V/m) dan komponen normal $E_n$ (V/m) pada batas udara-tanah [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di atas konduktor ideal, $E_t = 0$ sehingga gelombang berpolarisasi horizontal langsung dibatalkan oleh bayangan berlawanan fasa ($-180^\circ$). Sebaliknya komponen vertikal didukung oleh bayangan sefasa sehingga dapat terus merambat menyusuri bumi [S-1][S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Stasiun radio AM $1\text{ MHz}$ di wilayah kepulauan memakai monopole vertikal karena polarisasi vertikal mampu merambat puluhan hingga ratusan kilometer di atas laut. Jika dipol horizontal rendah dipakai, jangkauan permukaannya jatuh drastis. Latihan: kaitkan aturan ini dengan Bab 7A (teori bayangan).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada permukaan tanah/laut yang cukup rata dibanding panjang gelombang.</p>
  <h4>Keterkaitan</h4><p>Menegaskan alasan teknis pemisahan polarisasi pada Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua siaran radio harus selalu berpolarisasi vertikal (padahal siaran FM ruang pandang sering memakai horizontal atau melingkar).</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh jenis permukaan bumi: laut, tanah basah, dan gurun</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jarak tempuh ground wave berdasarkan parameter listrik media bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeringkat kualitas lintasan ground wave dari air laut hingga tanah berbatu kering [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan konduktivitas air laut ($\approx 4\text{ S/m}$), tanah subur ($\approx 10^{-2}\text{ S/m}$), dan tanah kering ($\approx 10^{-3}\text{ S/m}$)</li>
    <li>Dampak musim kemarau vs hujan terhadap kestabilan jangkauan</li>
    <li>Efek pemulihan jarak (*recovery effect*) saat sinyal berpindah dari darat ke laut</li>
    <li>Peran konstanta dielektrik relatif $\varepsilon_r$ pada frekuensi menengah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Air laut ($\sigma \approx 4\text{ S/m}, \varepsilon_r \approx 80$), tanah pertanian basah ($\sigma \approx 10^{-2}\text{ S/m}, \varepsilon_r \approx 15$–$30$), tanah kering/berbatu ($\sigma \approx 10^{-3}\text{ S/m}, \varepsilon_r \approx 3$–$7$) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan rasio disipasi $\sigma / (\omega\varepsilon_0\varepsilon_r)$ menentukan apakah permukaan bersifat sebagai konduktor baik ($\gg 1$) atau dielektrik merugi ($\ll 1$) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f = 1\text{ MHz}$, untuk air laut $\sigma/(\omega\varepsilon_0\varepsilon_r) \approx 900 \gg 1$ (konduktor sangat baik). Untuk tanah kering ($\varepsilon_r = 4$), rasionya $\approx 4{,}5$ (semi-konduktor merugi). Latihan: hitung rasio yang sama untuk tanah subur pada $f = 10\text{ MHz}$ ($\approx 1{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Angka konduktivitas merupakan nilai tipikal acuan; pemetaan lapangan aktual merujuk peta ITU-R P.832.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 14A sebelum membandingkan dengan pantulan langit pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jangkauan pemancar AM $10\text{ kW}$ di pegunungan kering sama jauhnya dengan di pesisir pantai.</p>
  </details>
  <details>
  <summary><h3>D. Batas frekuensi atas ground wave dan transisi ke LOS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa frekuensi VHF dan UHF mengandalkan lintasan pandang langsung (LOS) alih-alih ground wave.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak horizon radio kuasi-optik ($k_e = 4/3$) untuk antena tinggi [S-2][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Naiknya atenuasi ground wave tajam di atas $3\text{ MHz}$</li>
    <li>Dominasi propagasi gelombang ruang (*space wave* / LOS) pada VHF ($30$–$300\text{ MHz}$) dan UHF</li>
    <li>Pembiasan atmosfer standar yang memperpanjang horizon radio memakai jari-jari bumi efektif $4/3 R_E$</li>
    <li>Rumus praktis jarak horizon radio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi antena pemancar $h_t$ (m), tinggi antena penerima $h_r$ (m), faktor kelengkungan atmosfer $k_e = 4/3$, dan jarak horizon $d_h$ (km) [S-2][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak horizon radio standar: $d_h(\text{km}) \approx 4{,}12\left(\sqrt{h_t(\text{m})} + \sqrt{h_r(\text{m})}\right)$ untuk $k_e = 4/3$ dan jari-jari bumi $R_E = 6{,}371\text{ km}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Menara pemancar FM setinggi $h_t = 100\text{ m}$ menuju antena mobil $h_r = 1{,}5\text{ m}$ memiliki horizon radio $d_h \approx 4{,}12(10 + 1{,}225) = 46{,}2\text{ km}$. Latihan: hitung $d_h$ jika menara dinaikkan menjadi $225\text{ m}$ ($66{,}8\text{ km}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan halangan topografi bukit/gedung serta refraksi atmosfer ekstrem (ducting).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 14 (MF/LF) menuju Bab 16 (FM dan seluler).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus horizon optik murni tanpa faktor $4/3$ atau mengharapkan FM menembus gunung tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan ground wave vs sky wave</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan cepat perbedaan karakteristik utama kedua mekanisme propagasi jarak jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mekanisme propagasi yang tepat berdasarkan pita frekuensi, kestabilan waktu, dan target jarak [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita frekuensi utama: LF/MF (ground) vs HF (sky)</li>
    <li>Kestabilan sinyal: konstan 24 jam vs berubah drastis siang-malam</li>
    <li>Zona senyap (skip zone) hanya terjadi pada sky wave</li>
    <li>Kebutuhan orientasi polarisasi dan sudut elevasi antena</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ground wave, sky wave, skip zone, dan kestabilan diurnal [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) periksa frekuensi kerja; (2) bila $f &lt; 3\text{ MHz}$ dan jarak lokal-menengah, prioritaskan ground wave polarisasi vertikal; (3) bila $3\text{–}30\text{ MHz}$ jarak antar-pulau/benua, analisis refleksi ionosfer (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siaran AM lokal malam hari sering mengalami pudaran karena gelombang permukaan lokal bertabrakan dengan gelombang langit yang baru aktif memantul di malam hari. Latihan: identifikasi penyebab pudaran periodik radio AM pada jarak $200\text{ km}$ di malam hari.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan komparatif; rincian fisika ionosfer dibahas lengkap pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka pembahasan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan fenomena pudaran malam AM (interferensi ground+sky wave) dengan masalah kerusakan antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Propagasi Gelombang Langit (*Sky Wave*) dan Refleksi Ionosfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana lapisan udara terionisasi di atmosfer atas membelokkan kembali gelombang HF ke permukaan bumi.</p>
  <details>
  <summary><h3>A. Struktur lapisan ionosfer (D, E, F1, dan F2)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan karakteristik ketinggian dan rapat elektron ionosfer siang versus malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran absorpsi lapisan D dan peran pantul utama lapisan E serta F2 [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketinggian tipikal: D ($60$–$90\text{ km}$), E ($90$–$140\text{ km}$), F1 ($150$–$220\text{ km}$), F2 ($250$–$450\text{ km}$)</li>
    <li>Peran lapisan D menyerap energi gelombang MF/HF rendah saat siang hari</li>
    <li>Menghilangnya lapisan D dan penggabungan F1+F2 menjadi F tunggal saat malam</li>
    <li>Pengaruh siklus aktivitas matahari terhadap rapat elektron $N_e$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rapat elektron bebas $N_e$ (m$^{-3}$), ketinggian semu lapisan $h'$ (km), dan variasi diurnal [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada satu rumus tunggal untuk $N_e$ karena bergantung pada radiasi ultraviolet matahari, lintang magnetik, musim, dan waktu lokal; nilai tipikal lapisan E siang $\approx 10^{11}\text{ m}^{-3}$ dan F2 siang $\approx 10^{12}\text{ m}^{-3}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat matahari terbenam, lapisan D hilang sehingga gelombang AM ($1\text{ MHz}$) yang tadinya terserap siang hari mulai terpantul lapisan F malam dan dapat didengar ratusan kilometer jauhnya. Latihan: jelaskan mengapa komunikasi HF jarak jauh memakai frekuensi lebih tinggi di siang hari dibanding malam hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada model propagasi radio antena; fisika plasma magnetohidrodinamika rinci dirujuk ke Buku 27.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan parameter frekuensi kritis $f_c$ dan MUF pada Bab 15B–C.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan D adalah cermin utama untuk memantulkan gelombang radio HF jarak jauh.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi plasma dan frekuensi kritis ionosfer ($f_c$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas frekuensi tertinggi yang dapat dipantulkan kembali pada penyinaran tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi kritis $f_c$ dari rapat elektron maksimum $N_{e,\max}$ tiap lapisan ionosfer [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Indeks bias plasma tak bermagnet $n = \sqrt{1 - (f_p/f)^2}$</li>
    <li>Definisi frekuensi plasma $f_p \approx 9\sqrt{N_e}$ (Hz, $N_e$ dalam m$^{-3}$)</li>
    <li>Kondisi pantulan vertikal ketika $f \le f_c$</li>
    <li>Gelombang menembus ke luar angkasa bila $f &gt; f_c$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi plasma $f_p$ (Hz), frekuensi kritis $f_c$ (Hz), dan rapat elektron maksimum $N_{e,\max}$ (m$^{-3}$) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_p = \frac{1}{2\pi}\sqrt{\frac{N_e e^2}{m_e \varepsilon_0}} \approx 8{,}98\sqrt{N_e} \approx 9\sqrt{N_e}$ (Hz) dengan $N_e$ dalam m$^{-3}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: lapisan E siang ($N_e = 10^{11}\text{ m}^{-3}$) memiliki $f_c = 2{,}85\text{ MHz}$; lapisan F2 siang ($N_e = 10^{12}\text{ m}^{-3}$) memiliki $f_c = 9{,}00\text{ MHz}$; lapisan F2 malam ($N_e = 2\times 10^{11}\text{ m}^{-3}$) memiliki $f_c = 4{,}02\text{ MHz}$. Latihan: hitung $f_c$ jika $N_e = 5\times 10^{11}\text{ m}^{-3}$ ($6{,}36\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek medan magnet bumi (gelombang biasa/luar biasa atau *ordinary/extraordinary*).</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk menghitung Maximum Usable Frequency (MUF) di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $N_e$ dalam satuan cm$^{-3}$ ke rumus $9\sqrt{N_e}$ yang mensyaratkan satuan m$^{-3}$.</p>
  </details>
  <details>
  <summary><h3>C. Hukum sekans dan Maximum Usable Frequency (MUF)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi maksimum yang masih dapat dipantulkan saat gelombang dikirim miring bersudut datang $\theta_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MUF untuk sudut datang miring menggunakan hukum sekans dan mengenali konsep LUF serta FOT [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembiasan gelombang miring mengikuti hukum Snell $n\sin\theta = \sin\theta_i$</li>
    <li>Rumus hukum sekans $\text{MUF} = f_c \sec\theta_i = f_c / \cos\theta_i$</li>
    <li>Definisi Lowest Usable Frequency (LUF) akibat absorpsi lapisan D</li>
    <li>Frequency of Optimum Traffic (FOT) $\approx 0{,}85 \times \text{MUF}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut datang terhadap normal ionosfer $\theta_i$ (derajat), $\text{MUF}$ (MHz), $\text{LUF}$ (MHz), dan $\text{FOT}$ (MHz) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bumi datar ideal: $\text{MUF} = \frac{f_c}{\cos\theta_i}$. Gelombang dengan $f &gt; \text{MUF}$ lolos menembus ionosfer ke ruang angkasa [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk sudut datang $\theta_i = 60^\circ$ ($\sec 60^\circ = 2{,}0$): lapisan E siang ($f_c=2{,}85\text{ MHz}$) memberi $\text{MUF}=5{,}69\text{ MHz}$; lapisan F2 siang ($f_c=9{,}00\text{ MHz}$) memberi $\text{MUF}=18{,}00\text{ MHz}$; lapisan F2 malam ($f_c=4{,}02\text{ MHz}$) memberi $\text{MUF}=8{,}05\text{ MHz}$. Latihan: hitung FOT siang untuk lapisan F2 tersebut ($15{,}30\text{ MHz}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan bumi datar akurat untuk jarak lompatan tunggal pendek hingga menengah; kelengkungan bumi membatasi sudut $\theta_i$ maksimum sekitar $70^\circ$–$75^\circ$.</p>
  <h4>Keterkaitan</h4><p>Menentukan pilihan pita frekuensi HF serta sudut elevasi pancar antena pada Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi tertinggi yang dipantulkan ionosfer selalu sama dengan $f_c$ walaupun sinyal dipancarkan hampir mendatar.</p>
  </details>
  <details>
  <summary><h3>D. Jarak lompatan (skip distance), zona senyap, dan elevasi antena</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan ketinggian pantul ionosfer dengan kebutuhan sudut pancar antena (take-off angle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan jarak lompatan tunggal dan menjelaskan munculnya zona senyap (skip zone) [S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri segitiga pantulan tunggal dengan tinggi semu $h'$</li>
    <li>Definisi zona senyap di antara batas akhir ground wave dan titik jatuh sky wave pertama</li>
    <li>Pengaruh sudut elevasi antena (rendah untuk jarak jauh, tinggi untuk NVIS)</li>
    <li>Peran multi-hop untuk komunikasi lintas benua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi semu lapisan $h'$ (km), sudut elevasi $\psi_e = 90^\circ - \theta_i$, dan jarak lompatan $D_{\text{skip}}$ (km) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan bumi datar: $D_{\text{skip}} = 2 h' \tan\theta_i = 2 h' / \tan\psi_e$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pantulan lapisan F2 ($h' = 300\text{ km}$) pada sudut datang $\theta_i = 60^\circ$ (elevasi antena $\psi_e = 30^\circ$), jarak satu lompatan mencapai $D_{\text{skip}} = 2(300)\sqrt{3} = 1{,}039\text{ km}$. Sebaliknya untuk komunikasi regional (NVIS) elevasi tinggi $75^\circ$, jarak jatuh diperpendek. Latihan: hitung $D_{\text{skip}}$ jika $h'=250\text{ km}$ dan $\theta_i=45^\circ$ ($500\text{ km}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kelengkungan bumi dan variasi ketinggian lapisan sepanjang lintasan siang-malam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4D (pengaruh tinggi antena terhadap sudut elevasi) dengan komunikasi HF praktis.</p>
  <h4>Kesalahan umum</h4><p>Memasang dipol HF sangat rendah untuk komunikasi jarak jauh ribuan kilometer padahal antena rendah membuang daya ke sudut elevasi terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pudaran ionosfer dan mengapa FM/seluler/WiFi bebas sky wave</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan keandalan sky wave dan transisi ke spektrum VHF/UHF/SHF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan penyebab multipath fading pada HF dan mengapa frekuensi $\ge 88\text{ MHz}$ stabil menembus ionosfer [S-2][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pudaran selektif frekuensi akibat lintasan multi-hop berubah-ubah</li>
    <li>Penggunaan spektrum HF untuk cadangan maritim, penerbangan, dan darurat bencana</li>
    <li>Alasan FM ($88$–$108\text{ MHz}$), seluler, dan WiFi selalu jauh di atas MUF normal</li>
    <li>Stabilitas kapasitas kanal komunikasi modern di atas VHF</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Multipath fading, selektivitas frekuensi, dan batas MUF tipikal ($\approx 30$–$40\text{ MHz}$) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena MUF maksimum lapisan F2 pada kondisi normal jarang melampaui $30$–$40\text{ MHz}$, maka untuk $f = 100\text{ MHz}$ (FM) rasio $(f_p/f)^2 \approx (9/100)^2 = 0{,}0081 \ll 1$, sehingga indeks bias $n \approx 0{,}996$ dan gelombang melesat lurus ke ruang angkasa [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebab transparansi ionosfer inilah sinyal satelit dan navigasi GPS beroperasi pada pita GHz, sementara siaran FM tetap lokal sesuai horizon radio tanpa mengganggu stasiun FM di negara tetangga. Latihan: hitung rasio $(f_p/f)^2$ pada $f = 900\text{ MHz}$ untuk $f_p = 9\text{ MHz}$ ($10^{-4}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas anomali propagasi *sporadic-E* atau kilatan geomagnetik ekstrem secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi mulus dari teori propagasi atmosfer menuju studi kasus aplikasi Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan pemancar radio FM $100\text{ MHz}$ dapat menjangkau benua lain lewat pantulan ionosfer biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Antena Siaran Radio FM dan Telekomunikasi Seluler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep dipol, array, polarisasi, matching, dan horizon radio ke sistem siaran FM dan jaringan seluler.</p>
  <details>
  <summary><h3>A. Arsitektur antena siaran radio FM ($88$–$108\text{ MHz}$)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pilihan elemen dan polarisasi pada menara pemancar siaran FM komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan penggunaan dipol vertikal/melingkar bertumpuk (*bay*) serta ukuran fisiknya pada pita FM [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang gelombang pita FM: $3{,}41\text{ m}$ ($88\text{ MHz}$) hingga $2{,}78\text{ m}$ ($108\text{ MHz}$)</li>
    <li>Bandwidth fraksional lebar ($20{,}4\%$) menuntut konduktor tabung tebal</li>
    <li>Penggunaan susunan bertumpuk vertikal (stacked bays) untuk memipihkan berkas ke cakrawala</li>
    <li>Polarisasi melingkar (circular polarization) agar ramah terhadap antena mobil maupun radio rumah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Stacked dipole bay, polarisasi melingkar FM, dan Effective Radiated Power (ERP) [S-1][S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada frekuensi tengah $98\text{ MHz}$ ($\lambda = 3{,}059\text{ m}$), panjang $\lambda/2 \approx 1{,}53\text{ m}$. Menumpuk 4 bay sefasa berjarak $\approx 1\lambda$ memusatkan daya pada bidang horizontal dan meningkatkan gain sekitar $4$–$6\text{ dB}$ dibandingkan elemen tunggal [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pemancar $5\text{ kW}$, rugi saluran $1\text{ dB}$ ($\times 0{,}794$), dan antena 4-bay bergain $4{,}5\text{ dBd}$ ($\times 2{,}82$), daya terpancar efektif mencapai $\text{ERP} \approx 11{,}2\text{ kW}$. Latihan: hitung panjang $\lambda/2$ pada batas bawah ($88\text{ MHz}$) dan atas ($108\text{ MHz}$) pita FM.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail modulator FM stereo maupun perizinan frekuensi penyiaran.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3 (gain), Bab 5 (polarisasi melingkar), Bab 6 (dipol), dan Bab 13 (array).</p>
  <h4>Kesalahan umum</h4><p>Merancang antena pemancar FM memakai kawat tipis sehingga SWR melampaui $2{,}0$ di tepi pita $88$ atau $108\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Antena sektor Base Transceiver Station (BTS) seluler</h3></summary>
  <p><strong>Catatan:</strong> Membedah alasan fisik di balik panel persegi panjang vertikal yang dipasang di menara seluler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pembentukan berkas horizontal $65^\circ$–$120^\circ$ dan berkas vertikal sempit pada panel sektor BTS [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian sel $360^\circ$ menjadi 3 sektor masing-masing $120^\circ$</li>
    <li>Susunan vertikal dipol di dalam radome membentuk HPBW vertikal sempit ($6^\circ$–$10^\circ$)</li>
    <li>Gain tipikal panel sektor $14$–$18\text{ dBi}$</li>
    <li>Penggunaan polarisasi ganda miring ($\pm 45^\circ$) untuk keragaman sinyal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Radome, HPBW azimut/elevasi, gain panel dBi, dan polarisasi silang $\pm 45^\circ$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi Kraus untuk estimasi awal: $D_0 \approx 41{,}253 / (\Theta_{\text{az}}\Theta_{\text{el}})$. Untuk $\Theta_{\text{az}} = 65^\circ$ dan $\Theta_{\text{el}} = 10^\circ$, $D_0 \approx 63{,}5$ ($18{,}0\text{ dBi}$, berkurang rugi menjadi sekitar $15$–$17\text{ dBi}$ terealisasi) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi seluler $1{,}8\text{ GHz}$ ($\lambda = 16{,}66\text{ cm}$), tinggi panel $1{,}2\text{ m}$ setara $7{,}2\lambda$, cukup untuk menumpuk 6 hingga 8 elemen vertikal dengan jarak $\approx 0{,}8\lambda$. Latihan: hitung panjang $\lambda/2$ pada pita $900\text{ MHz}$ ($16{,}66\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail arsitektur radio base-band 4G/5G atau skema penjadwalan paket (bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung konsep array Bab 13 dan aproksimasi direktifitas Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengira penutup plastik putih (radome) pada menara BTS adalah satu buah antena tunggal berbentuk pelat logam padat.</p>
  </details>
  <details>
  <summary><h3>C. Downtilt mekanis dan elektris untuk kontrol cakupan sel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memiringkan berkas utama ke bawah guna mencegah interferensi antarsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak jatuh titik tengah berkas di tanah berdasarkan tinggi menara $H$ dan sudut downtilt $\alpha_t$ [S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan memiringkan berkas sedikit ke bawah menuju area pengguna</li>
    <li>Downtilt mekanis (memiringkan braket panel) vs downtilt elektris (mengubah fasa progresif $\beta$)</li>
    <li>Perbedaan pola cakupan tepi sel antara keduanya</li>
    <li>Optimasi trade-off cakupan vs interferensi sel tetangga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi antena BTS $H$ (m), sudut downtilt $\alpha_t$ (derajat), dan jarak pusat berkas $R_c$ (m) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Geometri bumi datar sederhana: $R_c = H / \tan\alpha_t$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena dipasang pada tinggi $H = 30\text{ m}$ dengan sudut downtilt $\alpha_t = 4^\circ$, pusat berkas utama menyentuh tanah pada jarak $R_c = 30 / \tan 4^\circ \approx 429\text{ m}$. Bila downtilt diperbesar ke $6^\circ$, jarak menyusut menjadi $285\text{ m}$. Latihan: hitung jarak tepi atas dan bawah berkas bila HPBW vertikal adalah $8^\circ$ pada $\alpha_t = 6^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Model geometri datar hanya akurat untuk jarak sel perkotaan pendek di bawah beberapa kilometer.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan beam steering elektronik (Bab 13D) dengan rekayasa jaringan seluler nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai downtilt mekanis besar ($&gt;10^\circ$) sambil mengira cakupan horizontal di kedua sisi sektor tetap rata.</p>
  </details>
  <details>
  <summary><h3>D. Antena di dalam ponsel pintar dan kendala ruang sempit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan tantangan fisika menempatkan banyak antena multiband di ruang tipis beberapa milimeter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kompromi efisiensi, bandwidth, dan detuning akibat genggaman tangan pada antena ponsel [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang $\lambda/4$ pada $900\text{ MHz}$ ($8{,}33\text{ cm}$) dibandingkan ketebalan bodi ponsel</li>
    <li>Pemanfaatan rangka logam sasis sebagai bagian dari struktur radiator dan ground plane</li>
    <li>Pergeseran impedansi (detuning) ketika tangan atau kepala berada di medan dekat reaktif</li>
    <li>Penggunaan antena majemuk untuk pita seluler, WiFi, GPS, dan Bluetooth</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Detuning impedansi, Planar Inverted-F Antenna (PIFA) pengantar, dan efisiensi total antena portabel [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena ukuran fisik ponsel sangat kecil dibandingkan panjang gelombang pita rendah ($700$–$900\text{ MHz}$), faktor $Q$ meningkat dan efisiensi radiasi bebas sering turun menjadi $30\%$–$60\%$, turun lagi saat dipegang tangan [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi $900\text{ MHz}$, $\lambda/4 = 8{,}33\text{ cm}$ sudah mendekati setengah panjang bodi ponsel, sedangkan pada $1{,}8\text{ GHz}$ hanya $4{,}16\text{ cm}$ sehingga mudah ditampung di bagian tepi atas/bawah. Latihan: jelaskan mengapa tangan pengguna memengaruhi SWR ponsel jauh lebih besar di pita $900\text{ MHz}$ dibanding WiFi $5\text{ GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain simulasi slot antena CNC/LDS manufaktur maupun fisika substrat antena.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan medan dekat reaktif (Bab 2B) dan batas bandwidth (Bab 3E) ke perangkat harian.</p>
  <h4>Kesalahan umum</h4><p>Menilai kekuatan tangkapan sinyal ponsel hanya dari ukuran batang logam eksternal yang terlihat.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran tautan seluler sederhana dan perbandingan rugi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya terima pengguna di tepi sel pada lingkungan perkotaan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun perbandingan link budget downlink sederhana untuk pita $900\text{ MHz}$ dan $1{,}8\text{ GHz}$ [S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh perbedaan $\lambda$ sebesar faktor 2 terhadap $\text{FSPL}$ ($+6{,}02\text{ dB}$)</li>
    <li>Daya pancar tipikal BTS ($20\text{ W} = 43\text{ dBm}$) dan gain panel ($15\text{ dBi}$)</li>
    <li>Penambahan eksponen rugi lintasan urban ($n \approx 3{,}5$) dan rugi penetrasi gedung</li>
    <li>Implikasi terhadap jarak antar-menara BTS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daya BTS $P_t$ (dBm), gain antena BTS $G_t$ (dBi), rugi lintasan urban, dan batas sensitivitas ponsel [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi Friis selisih frekuensi: $\Delta\text{FSPL} = 20\log_{10}(f_2/f_1)$. Untuk $1{,}8\text{ GHz}$ vs $900\text{ MHz}$, $\Delta\text{FSPL} = 20\log_{10}(2) = 6{,}02\text{ dB}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan daya $20\text{ W}$ ($43\text{ dBm}$) dan gain $15\text{ dBi}$, $\text{EIRP} = 58\text{ dBm}$ (sebelum rugi kabel). Pita $900\text{ MHz}$ mendapat keunggulan $6\text{ dB}$ di ruang bebas dibanding $1{,}8\text{ GHz}$ sehingga cocok untuk cakupan luas pedesaan. Latihan: hitung selisih FSPL antara $900\text{ MHz}$ dan $2{,}4\text{ GHz}$ ($8{,}52\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan persamaan analitis dasar; perencanaan jaringan operator memakai peta GIS dan ray-tracing.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 11C–E dan menjadi bahan dasar Bab 18 (batas aman BTS).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan menara $1{,}8\text{ GHz}$ memiliki cakupan sel sama persis dengan $900\text{ MHz}$ pada daya pancar yang identik.</p>
  </details>
  <details>
  <summary><h3>F. Pengantar antena 5G Massive MIMO dan pembentukan berkas adaptif</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan konsep susunan $N$-elemen dengan tren evolusi antena seluler modern berkapasitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan sektor statis 4G dari berkas dinamis terarah pada antena susunan planar 5G [S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralihan dari susunan kolom vertikal tunggal menjadi matriks planar ($8\times 8$ atau lebih)</li>
    <li>Pemusatan energi menuju pengguna aktif alih-alih menyebar ke seluruh sektor</li>
    <li>Manfaat pengurangan interferensi dan peningkatan efisiensi daya efektif</li>
    <li>Batas pembahasan fisika antena tanpa masuk ke lapisan protokol 5G NR</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Massive MIMO (*Multiple-Input Multiple-Output*), *active antenna unit* (AAU), dan berkas terarah dinamis [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pendekatan susunan planar sederhana $M\times N$ berjarak $\lambda/2$, direktifitas maksimum ideal mendekati $D_0 \approx M\cdot N$ (ditambah gain elemen tunggal), sehingga berkas menjadi sangat sempit dalam azimut maupun elevasi [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah panel aktif 5G dengan matriks $8\times 8$ elemen ($64$ elemen) mampu membentuk berkas tajam ke arah masing-masing kelompok pengguna dengan potensi direktifitas jauh melampaui panel sektor lebar $15\text{ dBi}$. Latihan: hitung selisih teori antara $8$ elemen dan $64$ elemen ($+9{,}03\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas arsitektur baseband digital, modulasi OFDM, atau penjadwalan kanal 5G (ranah bidang 04 KELISTRIKAN dan 08 ILMU KOMPUTER).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup mutakhir Bab 16 yang merangkai array Bab 13 dengan jaringan seluler nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira antena 5G selalu memancarkan daya total berlipat ganda lebih kuat ke satu arah sepanjang waktu dibandingkan antena 4G.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aplikasi Antena WiFi (2,4 GHz dan 5 GHz) serta Tautan Dalam Ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah fisika antena router dan perangkat nirkabel dalam ruang pada dua pita ISM utama.</p>
  <details>
  <summary><h3>A. Skala fisik dan jenis antena router WiFi 2,4 GHz dan 5 GHz</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa antena tongkat router tampak serupa padahal melayani frekuensi berlipat ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran elemen $\lambda/2$ dan $\lambda/4$ untuk $2{,}4\text{ GHz}$ dan $5{,}0\text{ GHz}$ serta mengenali dipol kolinear dan sleeve dipole [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang gelombang: $12{,}49\text{ cm}$ ($2{,}4\text{ GHz}$) dan $6{,}00\text{ cm}$ ($5{,}0\text{ GHz}$)</li>
    <li>Panjang $\lambda/2$: $6{,}25\text{ cm}$ ($2{,}4\text{ GHz}$) vs $3{,}00\text{ cm}$ ($5{,}0\text{ GHz}$)</li>
    <li>Struktur sleeve dipole di dalam selubung plastik panjang</li>
    <li>Penggunaan antena kolinear 2 elemen untuk menaikkan gain menjadi sekitar $5\text{ dBi}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dipol selongsong (*sleeve dipole*), susunan kolinear vertikal, dan gain tipikal $2$–$5\text{ dBi}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan panjang fisik selubung $\approx 15$–$20\text{ cm}$, router mampu menyusun dua segmen dipol kolinear vertikal untuk $2{,}4\text{ GHz}$ atau dual-band sekaligus tanpa ground plane lebar [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Antena dipol $\lambda/2$ $2{,}4\text{ GHz}$ memiliki jarak medan jauh Fraunhofer sangat pendek ($R_{\text{ff}} = 2(0{,}0625)^2/0{,}1249 = 0{,}063\text{ m}$), sehingga perangkat di atas meja sudah berada di medan jauh. Latihan: hitung $R_{\text{ff}}$ untuk dipol $5{,}0\text{ GHz}$ ($D = 0{,}03\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail substrat FR-4 atau antena PCB meander internal secara fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1C, Bab 2A, dan Bab 6C langsung pada perangkat rumah tangga.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tinggi plastik hitam eksternal router sama persis dengan panjang kawat radiator resonan tunggal di dalamnya.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan jangkauan 2,4 GHz vs 5 GHz di ruang bebas dan menembus dinding</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kerugian murni ruang bebas dari kerugian penetrasi material bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung selisih FSPL antara $2{,}4\text{ GHz}$ dan $5{,}0\text{ GHz}$ serta membandingkannya dengan redaman dinding beton/kayu [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih FSPL ruang bebas $20\log_{10}(5{,}0/2{,}4) = 6{,}38\text{ dB}$</li>
    <li>Penurunan redaman menembus udara tetap didominasi penyusutan apertur efektif $A_e \propto \lambda^2$</li>
    <li>Redaman penetrasi dinding jauh lebih tinggi pada $5\text{ GHz}$</li>
    <li>Trade-off antara jangkauan luas ($2{,}4\text{ GHz}$) dan kapasitas bersih/bebas interferensi ($5\text{ GHz}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Selisih FSPL (dB), rugi penetrasi dinding $L_w$ (dB), dan pita ISM/UNII [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\Delta\text{FSPL}_{5/2{,}4} = 20\log_{10}(5{,}0/2{,}4) = 6{,}38\text{ dB}$. Total rugi tambahan dalam gedung menjadi $\Delta L_{\text{total}} = 6{,}38\text{ dB} + (L_{w,5} - L_{w,2{,}4})$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $d = 30\text{ m}$, $\text{FSPL}_{2{,}4} = 69{,}59\text{ dB}$ sedangkan $\text{FSPL}_{5{,}0} = 75{,}97\text{ dB}$. Jika dua dinding beton menyumbang selisih redaman ekstra $10\text{ dB}$, maka sinyal $5\text{ GHz}$ tiba $16{,}4\text{ dB}$ lebih lemah dibanding $2{,}4\text{ GHz}$. Latihan: hitung selisih daya terima pada jarak $15\text{ m}$ ruang terbuka ($6{,}38\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Angka redaman dinding sangat bergantung pada ketebalan, kadar air, dan tulangan baja bangunan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung analisis Friis di Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa $5\text{ GHz}$ melemah lebih cepat karena menumbuk molekul udara dibanding $2{,}4\text{ GHz}$.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi antena router untuk rumah satu lantai vs bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pola donat dipol/monopole untuk mengoptimalkan sinyal di denah bangunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi orientasi batang antena router untuk memaksimalkan jangkauan horizontal maupun antar-lantai [S-1][S-3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola radiasi donat tegak lurus sumbu batang antena</li>
    <li>Posisi vertikal (tegak) terbaik untuk cakupan merata satu lantai</li>
    <li>Posisi miring atau horizontal untuk mengirim energi ke lantai atas/bawah</li>
    <li>Dampak menempatkan router di sudut dinding logam atau di belakang televisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Arah null sumbu antena ($\theta = 0^\circ, 180^\circ$) dan bidang cakupan omnidireksional horizontal [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat pola medan dipol $\sin\theta$: saat batang tegak ($\theta = 0^\circ$ ke atas), area tepat di lantai atas dan bawah jatuh dekat null radiasi sehingga daya jauh melemah [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk router dua antena di rumah dua lantai, memposisikan satu antena vertikal dan satu miring/horizontal membantu menembus lantai sekaligus menjaga kestabilan polarisasi pada laptop dan ponsel. Latihan: prediksi area terlemah jika dua antena router diletakkan lurus sejajar ke arah kamar tujuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fitur beamforming adaptif protokol IEEE 802.11ax/be secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Penerapan praktis langsung dari Bab 3A (bidang E/H) dan Bab 5A (polarisasi).</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan ujung batang antena tepat menunjuk ke kamar yang sinyalnya lemah (justru mengarahkan titik null ke kamar tersebut).</p>
  </details>
  <details>
  <summary><h3>D. Fenomena lintasan jamak (*multipath*) dan zona Fresnel dalam ruang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pergeseran perangkat beberapa sentimeter dapat mengubah kekuatan sinyal drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skala jarak antar-puncak/lembah interferensi pada $2{,}4\text{ GHz}$ dan $5{,}0\text{ GHz}$ [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Superposisi konstruktif dan destruktif gelombang langsung dan pantulan dinding</li>
    <li>Skala jarak pudaran spasial sebesar $\lambda/2$ ($6{,}25\text{ cm}$ pada $2{,}4\text{ GHz}$)</li>
    <li>Pentingnya jarak aman dari penghalang pada lintasan langsung (zona Fresnel pertama)</li>
    <li>Pengantar intuitif antena ganda (*diversity*) pada router</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak pudaran spasial $\lambda/2$ (cm) dan jari-jari zona Fresnel pertama $r_1 = \sqrt{\lambda d_1 d_2 / (d_1 + d_2)}$ (m) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di titik tengah tautan ($d_1 = d_2 = d/2$), jari-jari zona Fresnel pertama adalah $r_1 = \frac{1}{2}\sqrt{\lambda d}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tautan WiFi luar ruang $2{,}4\text{ GHz}$ jarak $d = 100\text{ m}$, jari-jari zona Fresnel pertama di titik tengah adalah $r_1 = 0{,}5\sqrt{0{,}1249\times 100} = 1{,}77\text{ m}$ (diperlukan ruang bebas hambatan sekitar $60\%$ atau $1{,}06\text{ m}$ di sekitar garis pandang). Latihan: hitung $r_1$ pada $d = 30\text{ m}$ untuk $2{,}4\text{ GHz}$ ($0{,}97\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan integral difraksi Fresnel-Kirchhoff penuh untuk penghalang tepi pisau.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan penggunaan antena jamak di perangkat modern dan melengkapi Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal WiFi lancar asalkan seutas garis lurus tipis tidak tertutup benda, sambil mengabaikan zona Fresnel.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran tautan WiFi lengkap dari pemancar hingga penerima</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelayakan koneksi dalam ruang menggunakan parameter realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah sinyal WiFi pada jarak dan hambatan tertentu masih melampaui sensitivitas kartu jaringan [S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya pancar tipikal $100\text{ mW}$ ($20\text{ dBm}$)</li>
    <li>Pengaruh gain antena $2{,}15\text{ dBi}$ vs antena terarah $8\text{ dBi}$</li>
    <li>Pengurangan rugi dinding kayu ($3$–$5\text{ dB}$) dan beton ($10$–$15\text{ dB}$)</li>
    <li>Margin terhadap sensitivitas penerima ($-75$ hingga $-85\text{ dBm}$ untuk laju data tinggi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Link budget WiFi dalam satuan dBm, margin pudaran (dB), dan ambang sensitivitas penerima [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $P_{r,\text{dBm}} = P_{t,\text{dBm}} + G_t + G_r - \text{FSPL} - L_{\text{dinding}} - L_{\text{kabel}}$ [S-1][S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan perhitungan Python terverifikasi Bab 11C ($2{,}4\text{ GHz}, 100\text{ mW}, 2{,}15\text{ dBi}, 30\text{ m} \to -45{,}29\text{ dBm}$): jika sinyal melewati dua dinding kayu ($8\text{ dB}$) dan satu dinding beton ($12\text{ dB}$), maka $P_r = -65{,}29\text{ dBm}$. Jika ambang laju tinggi $-75\text{ dBm}$, masih tersedia margin $9{,}71\text{ dB}$. Latihan: hitung hasil akhir bila frekuensi dinaikkan ke $5\text{ GHz}$ dengan tambahan rugi dinding $+8\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Laju data aktual bergantung pula pada tingkat interferensi kanal tetangga dan lebar saluran WiFi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus aplikasi sebelum memasuki aspek keselamatan radiasi (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan daya router terus-menerus akan selalu memperbaiki koneksi dua arah (padahal ponsel tetap memancar berdaya rendah).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keselamatan Radiasi Frekuensi Radio dan Standar ICNIRP 2020</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas paparan energi elektromagnetik tak mengion pada tubuh manusia berdasarkan pedoman internasional ICNIRP 2020.</p>
  <details>
  <summary><h3>A. Radiasi tak mengion versus radiasi mengion</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan gelombang radio pada spektrum elektromagnetik dan meluruskan miskonsepsi energi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi foton $E = hf$ pada frekuensi radio dan membandingkannya dengan ambang ionisasi ikatan kimia [S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi foton $E = hf$ jauh di bawah ambang ionisasi ultraviolet/sinar-X ($\sim 10\text{ eV}$)</li>
    <li>Mekanisme interaksi utama RF: pemanasan dielektrik jaringan (efek termal)</li>
    <li>Tidak adanya bukti ilmiah mapan bahwa RF non-ionizing memutus DNA langsung</li>
    <li>Dasar penetapan pedoman proteksi oleh ICNIRP 2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Planck $h = 6{,}626\times 10^{-34}\text{ J}\cdot\text{s}$, energi foton $E$ (J atau eV), radiasi tak mengion [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>$E = hf$. Dalam elektronvolt: $E(\text{eV}) = hf / (1{,}602\times 10^{-19}\text{ J/eV})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi WiFi $2{,}4\text{ GHz}$, energi foton hanya $E = 9{,}93\times 10^{-6}\text{ eV}$ ($\approx 10\,\mu\text{eV}$), sekitar sejuta kali lebih lemah daripada ambang ionisasi kimia ($10\text{ eV}$). Pada $900\text{ MHz}$, energinya bahkan lebih kecil lagi ($3{,}72\,\mu\text{eV}$). Latihan: hitung energi foton pada frekuensi FM $100\text{ MHz}$ ($0{,}414\,\mu\text{eV}$).</p>
  <h4>Batas Cakupan</h4><p>Merujuk secara ketat pada konsensus pedoman ilmiah ICNIRP 2020 (*Health Physics*, 118(5):483–524) [S-5].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemahaman mekanisme termal sebelum membahas SAR dan batas kerapatan daya di Bab 18B–C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'radiasi' pada antena radio/WiFi dengan radiasi pengion nuklir.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Specific Absorption Rate (SAR) dan batas ICNIRP 2020</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan besaran laju penyerapan daya RF oleh massa jaringan tubuh manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pembatasan dasar (*basic restrictions*) berupa SAR seluruh tubuh vs lokal $10\text{ g}$ untuk publik dan pekerja [S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\text{SAR} = \sigma |\mathbf{E}|^2 / \rho$ (W/kg)</li>
    <li>Ambang efek kesehatan operasional ICNIRP 2020: $4\text{ W/kg}$ (kenaikan suhu inti $\approx 1^\circ\text{C}$)</li>
    <li>Faktor reduksi keselamatan: pekerja (faktor 10) dan masyarakat umum (faktor 50)</li>
    <li>Perbedaan SAR rata-rata seluruh tubuh vs SAR lokal kepala/badan $10\text{ g}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju absorpsi spesifik $\text{SAR}$ (W/kg), konduktivitas jaringan $\sigma$ (S/m), massa jenis jaringan $\rho$ (kg/m$^3$), dan waktu rata-rata $30\text{ menit}$ (seluruh tubuh) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas dasar ICNIRP 2020 ($100\text{ kHz}$–$6\text{ GHz}$): masyarakat umum SAR seluruh tubuh $0{,}08\text{ W/kg}$ dan lokal kepala/badan $10\text{ g}$ sebesar $2\text{ W/kg}$; pekerja terlatih masing-masing $0{,}4\text{ W/kg}$ dan $10\text{ W/kg}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Ponsel yang dijual secara komersial diuji pada daya puncak maksimum dekat kepala/tubuh agar tetap di bawah batas lokal $2\text{ W/kg}$ (rata-rata massa $10\text{ g}$). Latihan: hitung rasio pengurangan keselamatan antara ambang operasional $4\text{ W/kg}$ dan batas publik $0{,}08\text{ W/kg}$ (faktor 50).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran SAR laboratorium dilakukan dengan fantom cair berdielektrik jaringan; tidak dibahas detail simulasi FDTD tubuh manusia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas biologis jaringan dengan besaran medan luar yang mudah diukur di Bab 18C.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan batas SAR lokal $2\text{ W/kg}$ (rata-rata $10\text{ g}$ ICNIRP/Eropa) dengan standar $1{,}6\text{ W/kg}$ (rata-rata $1\text{ g}$ FCC AS).</p>
  </details>
  <details>
  <summary><h3>C. Tingkat acuan kerapatan daya $S$ dan kuat medan $E$</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan batas SAR internal menjadi angka kerapatan daya (W/m$^2$) dan medan listrik (V/m) yang dapat diukur di luar tubuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tingkat acuan ICNIRP 2020 untuk paparan masyarakat umum pada pita $900\text{ MHz}$ dan $2\text{–}300\text{ GHz}$ [S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tingkat acuan (*reference levels*) ICNIRP 2020 untuk masyarakat umum</li>
    <li>Rumus rentang $400\text{–}2000\text{ MHz}$: $S_{\text{ref}} = f_{\text{MHz}}/200$ (W/m$^2$)</li>
    <li>Batas konstan $2\text{–}300\text{ GHz}$: $S_{\text{ref}} = 10\text{ W/m}^2$ ($E_{\text{ref}} \approx 61{,}4\text{ V/m}$)</li>
    <li>Konversi langsung antara $S$ dan $E_{\text{rms}}$ di medan jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan daya insiden $S_{\text{ref}}$ (W/m$^2$), medan listrik $E_{\text{ref}}$ (V/m), dan frekuensi $f_{\text{MHz}}$ (MHz) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $400\text{–}2000\text{ MHz}$ (masyarakat umum, rata-rata seluruh tubuh): $S_{\text{ref}} = f_{\text{MHz}}/200\text{ W/m}^2$ dan $E_{\text{ref}} = \sqrt{\eta_0 S_{\text{ref}}}$. Untuk $2\text{–}300\text{ GHz}$: $S_{\text{ref}} = 10\text{ W/m}^2$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi: pada $f = 900\text{ MHz}$, batas publik adalah $S_{\text{ref}} = 900/200 = 4{,}50\text{ W/m}^2$ ($E_{\text{ref}} = 41{,}17\text{ V/m}$). Pada pita $2{,}4\text{ GHz}$ dan $5\text{ GHz}$, batas publik adalah $S_{\text{ref}} = 10{,}00\text{ W/m}^2$ ($E_{\text{ref}} = 61{,}38\text{ V/m}$). Latihan: hitung $S_{\text{ref}}$ publik pada pita seluler $1{,}8\text{ GHz}$ ($9{,}00\text{ W/m}^2$).</p>
  <h4>Batas Cakupan</h4><p>Tingkat acuan di atas diturunkan untuk paparan seluruh tubuh di medan jauh; batas lokal singkat di medan dekat memiliki kurva tambahan pada [S-5].</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada perhitungan jarak aman (compliance distance) di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu angka batas tetap untuk semua frekuensi tanpa memeriksa ketergantungan resonansi tubuh manusia ($30$–$300\text{ MHz}$).</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan jarak aman (*compliance distance*) menara BTS dan router</h3></summary>
  <p><strong>Catatan:</strong> Menghitung radius minimum aman di sekitar antena pemancar arah utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jarak aman $R_{\min}$ berdasarkan daya pancar, gain antena, dan batas ICNIRP 2020 [S-1][S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan kuadrat terbalik $S = P_t G / (4\pi R^2)$ di berkas utama</li>
    <li>Pemecahan untuk jarak aman $R_{\min} = \sqrt{P_t G / (4\pi S_{\text{ref}})}$</li>
    <li>Pengurangan tajam paparan di bawah menara karena lobus utama mendatar</li>
    <li>Perbandingan BTS $20\text{ W}$ vs router WiFi rumah $0{,}1\text{ W}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Daya pancar $P_t$ (W), gain linier $G$, batas acuan $S_{\text{ref}}$ (W/m$^2$), dan jarak aman $R_{\min}$ (m) [S-1][S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>$R_{\min} = \sqrt{\frac{P_t G}{4\pi S_{\text{ref}}}}$ (perlu diperhatikan syarat zona medan jauh bila hasil $R_{\min}$ sangat dekat ke permukaan panel) [S-1][S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil terverifikasi untuk BTS $900\text{ MHz}$ ($P_t = 20\text{ W}, G = 15\text{ dBi} = 31{,}62$): pada $R=5\text{ m}$, $S = 2{,}013\text{ W/m}^2$ ($27{,}54\text{ V/m}$); pada $R=10\text{ m}$, $S = 0{,}503\text{ W/m}^2$ ($13{,}77\text{ V/m}$); pada $R=20\text{ m}$, $S = 0{,}126\text{ W/m}^2$ ($6{,}88\text{ V/m}$). Jarak batas publik tepat $S_{\text{ref}} = 4{,}50\text{ W/m}^2$ adalah $R_{\min} = 3{,}34\text{ m}$ tepat di sumbu berkas utama. Latihan: hitung $R_{\min}$ untuk router WiFi $0{,}1\text{ W}$, $2{,}15\text{ dBi}$ pada batas $10\text{ W/m}^2$ ($3{,}6\text{ cm}$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan medan jauh ini bersifat konservatif untuk zona depan panel; di belakang dan jauh di bawah panel nilainya jauh lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan seluruh perhitungan Bab 2D, 3D, dan 18C ke protokol keselamatan kerja lapangan.</p>
  <h4>Kesalahan umum</h4><p>Berdiam diri tepat di depan panel BTS aktif saat melakukan perbaikan menara tanpa mematikan daya (lockout/tagout).</p>
  </details>
  <details>
  <summary><h3>E. Prosedur keselamatan kerja dan zonasi area pemancar</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan langkah praktis pengamanan lokasi sekitar antena daya menengah dan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan zona akses publik, zona terkendali pekerja, dan langkah pengamanan dasar pemeliharaan menara [S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan rambu peringatan RF di batas zona terkendali</li>
    <li>Pengukuran lapangan periodik memakai field-strength meter isotropik terkalibrasi</li>
    <li>Koordinasi penurunan daya atau pemadaman saat teknisi bekerja dekat antena</li>
    <li>Transparansi edukasi publik tentang paparan aktual menara dan perangkat rumah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Zona akses publik, zona okupasional terkendali, dan alat ukur medan isotropik [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kepatuhan: (1) hitung $R_{\min}$ teoritis untuk publik dan pekerja; (2) petakan zona larangan fisik; (3) verifikasi dengan pengukuran medan isotropik di lokasi publik terdekat; (4) dokumentasikan sertifikat kepatuhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menara pemancar FM daya besar puluhan kilowatt, teknisi wajib menggunakan pakaian pelindung RF khusus atau memindahkan siaran ke pemancar cadangan saat bekerja di dekat elemen bay. Latihan: susun daftar periksa 4 poin sebelum teknisi naik ke atap gedung yang memiliki antena sektor aktif.</p>
  <h4>Batas Cakupan</h4><p>Regulasi nasional batas paparan masing-masing negara wajib diverifikasi ulang sesuai yurisdiksi.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan keselamatan sebelum bab pengukuran dan integrasi sistem (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda peringatan RF di atap hanya formalitas administratif tanpa mematuhi batas jarak aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Karakterisasi, Pengukuran Dasar, dan Integrasi Sistem Antena</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum cara memverifikasi secara eksperimental parameter impedansi, SWR, gain, dan pola radiasi yang telah dirancang.</p>
  <details>
  <summary><h3>A. Pengukuran $S_{11}$, impedansi, dan SWR menggunakan VNA</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan prosedur kalibrasi dan pembacaan respons frekuensi antena dengan Vector Network Analyzer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan kalibrasi SOL (Short-Open-Load) dan cara membaca frekuensi resonansi serta bandwidth dari kurva $S_{11}$ [S-4].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi satu-port SOL untuk menggeser bidang acuan ke ujung kabel uji</li>
    <li>Membaca frekuensi resonansi pada titik minimum $|S_{11}|$ (atau minimum SWR)</li>
    <li>Menentukan bandwidth pada ambang $|S_{11}| \le -10\text{ dB}$ ($\text{SWR} \le 1{,}92$)</li>
    <li>Inspeksi posisi kurva pada Smith Chart untuk membedakan sifat induktif vs kapasitif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Vector Network Analyzer (VNA), kalibrasi SOL, bidang acuan (*reference plane*), dan kurva $S_{11}$ (dB) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi praktis: $|\Gamma| = 10^{S_{11,\text{dB}}/20}$, lalu $\text{SWR} = (1+|\Gamma|)/(1-|\Gamma|)$. Titik $-10\text{ dB}$ setara $|\Gamma| = 0{,}316$ dan $\text{SWR} = 1{,}92$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil ukur menunjukkan lembah $|S_{11}| = -18\text{ dB}$ berada di $95\text{ MHz}$ padahal target desain FM adalah $100\text{ MHz}$, berarti panjang elemen fisik terlalu panjang sekitar $5\%$ dan perlu dipendekkan bertahap. Latihan: hitung SWR pada titik $|S_{11}| = -14\text{ dB}$ ($1{,}50$).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dilakukan di area terbuka bebas pantulan logam dekat agar tidak terjadi detuning semu.</p>
  <h4>Keterkaitan</h4><p>Menguji secara langsung parameter Bab 4, 9, dan 10 menggunakan instrumen standar laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Mengukur antena tanpa kalibrasi ujung kabel sehingga rugi kabel menyamarkan nilai $S_{11}$ sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran pola radiasi di ruang terbuka dan *anechoic chamber*</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaturan mekanik serta persyaratan jarak untuk mendapatkan grafik polar antena yang valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat jarak minimum $R_{\text{ff}}$ dan menjelaskan fungsi penyerap piramid di ruang anechoic [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemasangan antena uji (AUT) pada posisi putar (*positioner*) yang terisolasi</li>
    <li>Penjaminan jarak pemisahan $R \ge 2D^2/\lambda$ (atau ruang *compact range*)</li>
    <li>Fungsi busa penyerap karbon piramid meredam pantulan dinding ruang anechoic</li>
    <li>Pencatatan irisan bidang E dan bidang H setiap inkremen sudut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Antenna Under Test (AUT), *anechoic chamber*, *outdoor test range*, dan *positioner* [S-1][S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $R_{\text{ff}} = 2D^2/\lambda$ sebelum menyusun tata letak uji. Putar AUT $0^\circ$–$360^\circ$, catat $P_r(\theta)$, lalu normalisasi terhadap nilai maksimum menjadi $P_{\text{dB}}(\theta) = P_r(\theta) - P_{r,\max}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dipol WiFi $2{,}4\text{ GHz}$ ($D=6{,}25\text{ cm}$) hanya butuh jarak uji $&gt; 0{,}063\text{ m}$ (praktisnya $\approx 1$–$2\text{ m}$ agar mantap di medan jauh), sehingga mudah diuji di ruang anechoic kecil. Antena panel BTS $1{,}8\text{ GHz}$ ($D=1{,}2\text{ m}$) butuh $&gt; 17{,}3\text{ m}$. Latihan: sebutkan dua gangguan utama jika uji dilakukan di lapangan terbuka berumput.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail teknik pemindaian medan dekat planar/silindris ke medan jauh.</p>
  <h4>Keterkaitan</h4><p>Menverifikasi secara eksperimental parameter pola radiasi Bab 3A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengukur pola radiasi antena besar di dalam kamar laboratorium biasa sehingga pantulan dinding mengaburkan lokasi null.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran gain: metode perbandingan dan metode tiga-antena</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan dua cara baku menentukan gain mutlak maupun relatif sebuah antena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gain antena uji dari data daya terima memakai metode perbandingan maupun metode tiga-antena [S-1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode perbandingan (*gain-comparison*): membandingkan AUT dengan antena standar bergain diketahui</li>
    <li>Metode tiga-antena (*three-antenna*): menggunakan tiga pasang persamaan Friis tanpa antena standar</li>
    <li>Syarat kesamaan jarak $d$, daya pancar, dan keselarasan polarisasi</li>
    <li>Penanganan ketidakpastian rugi kabel dan konektor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Standard Gain Antenna (SGA), gain terukur $G_{\text{AUT}}$ (dBi), daya terima $P_r$ (dBm) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode perbandingan: $G_{\text{AUT,dBi}} = G_{\text{SGA,dBi}} + (P_{r,\text{AUT}} - P_{r,\text{SGA}})$. Metode tiga-antena: selesaikan sistem 3 persamaan $(G_1+G_2), (G_1+G_3), (G_2+G_3)$ dari pengukuran Friis [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika antena acuan bergain $G_{\text{SGA}} = 2{,}15\text{ dBi}$ menghasilkan daya terima $-50{,}0\text{ dBm}$, dan AUT pada jarak serta daya sama menghasilkan $-42{,}5\text{ dBm}$, maka $G_{\text{AUT}} = 2{,}15 + 7{,}5 = 9{,}65\text{ dBi}$. Latihan: selesaikan gain antena 1 bila $G_1+G_2=10\text{ dB}$, $G_1+G_3=12\text{ dB}$, $G_2+G_3=14\text{ dB}$ ($G_1 = 4\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek mismatch impedansi dan ketidaksejajaran polarisasi kecuali diukur terpisah dan dikoreksi.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus teori-praktik gain Bab 3D dan persamaan Friis Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan koreksi ketidakcocokan kabel penghubung saat menukar antena acuan dengan antena uji.</p>
  </details>
  <details>
  <summary><h3>D. Analisis sumber galat dan ketidakpastian pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber penyimpangan sistematis yang sering merusak akurasi hasil uji lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi sumber galat utama pengukuran antena termasuk refleksi tanah, interferensi luar, dan kopling kabel [S-1][S-2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pantulan tanah atau objek di sekitar lokasi uji (*multipath contamination*)</li>
    <li>Arus mode umum pada kabel koaksial yang ikut memancar</li>
    <li>Ketidaktepatan penyelarasan sumbu polarisasi dan jarak ukur</li>
    <li>Derau latar dari stasiun siaran atau router sekitar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian pengukuran (dB), arus selubung koaksial, dan interferensi eksternal [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Anggaran ketidakpastian dasar: gabungkan akar jumlah kuadrat (RSS) dari galat kalibrasi daya, ketidakpastian antena acuan, ketidakcocokan impedansi, dan ripel pantulan ruang uji [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan choke ferit di belakang antena kecil selama pengujian sangat disarankan untuk memutus arus mode umum kabel koaksial agar pola donat tidak bengkok. Latihan: bila dua sumber galat acak masing-masing bernilai $\pm 0{,}5\text{ dB}$ dan $\pm 0{,}8\text{ dB}$, hitung ketidakpastian gabungan RSS ($\pm 0{,}94\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan metrologi ISO/IEC 17025 penuh melainkan prinsip dasar verifikasi fisika eksperimental.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringatan efek kabel dari Bab 8B dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hasil ukur gain hingga dua angka di belakang koma (mis. $9{,}67\text{ dBi}$) padahal ketidakpastian ruang uji mencapai $\pm 1\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa integrasi dan sintesis seluruh sistem antena</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur kerja terpadu dari spesifikasi awal hingga verifikasi kepatuhan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai seluruh prinsip buku ini menjadi alur perancangan dan evaluasi sistem antena yang lengkap [S-1][S-2][S-5].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan frekuensi kerja, skala $\lambda$, dan jenis propagasi dominan</li>
    <li>Pemilihan arsitektur antena (dipol, monopole, atau array) dan polarisasi</li>
    <li>Perancangan penyesuaian impedansi ($\text{SWR} \le 1{,}5$–$2{,}0$) dan perhitungan link budget</li>
    <li>Verifikasi pengukuran VNA/pola serta kepatuhan jarak aman ICNIRP 2020</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Alur kerja sistem antena terpadu dari ujung ke ujung (*end-to-end checklist*) [S-1][S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tujuh langkah sintesis: (1) definisi frekuensi dan lingkungan; (2) pilih propagasi (LOS/ground/sky); (3) pilih elemen &amp; polarisasi; (4) hitung ukuran &amp; array; (5) cocokkan impedansi ke $Z_0$; (6) evaluasi link budget; (7) uji VNA &amp; patuhi batas paparan ICNIRP 2020.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh proyek mini penutup: rancang antena dipole/monopole untuk pita $100\text{ MHz}$ atau $2{,}4\text{ GHz}$, ukur SWR dengan VNA, verifikasi margin link budget pada jarak $30\text{ m}$, dan hitung jarak aman ICNIRP. Latihan: pilih satu aplikasi nyata dan lengkapi ketujuh langkah perancangannya.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas akhir buku ini agar tidak melebar ke gelombang mikro lanjutan (bidang 04) atau fisika bahan antena.</p>
  <h4>Keterkaitan</h4><p>Merangkum keterhubungan menyeluruh Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung merakit dan memasang antena di menara tanpa terlebih dulu menghitung anggaran tautan dan batas keselamatan radiasi.</p>
  </details>
</details>
