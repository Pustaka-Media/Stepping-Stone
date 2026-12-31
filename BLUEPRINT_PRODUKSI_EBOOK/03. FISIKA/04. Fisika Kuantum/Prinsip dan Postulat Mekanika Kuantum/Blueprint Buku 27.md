<h1>Dua Wajah Persamaan Schrödinger: Bergantung dan Tak Bergantung Waktu</h1>

<p><strong>Identitas Buku:</strong> Bidang 03 (Fisika) &rsaquo; Cabang 04 (Fisika Kuantum) &rsaquo; Rumpun Prinsip dan Postulat Mekanika Kuantum &rsaquo; Blueprint Buku 27 (No. 178). <strong>Sasaran Pembaca:</strong> mahasiswa sarjana fisika, kimia fisik, dan teknik fisika yang telah mengenal postulat dasar fungsi gelombang serta operator pada Buku 26. <strong>Cakupan Utama:</strong> pembedaan analitis, fisik, dan numerik antara persamaan Schrödinger bergantung waktu (TDSE) dan persamaan Schrödinger tak bergantung waktu (TISE) beserta aplikasi satu dimensi, tiga dimensi awal, dan metode hampiran.</p>

<p><strong>Posisi dalam Seri:</strong> Buku 26 membahas kerangka operator, nilai harapan, dan perumusan dasar Schrödinger; Buku 27 mengupas secara khusus dualitas evolusi dinamis (TDSE) dan struktur spektral stasioner (TISE) beserta jembatan matematis pemisahan variabel dan metode penyelesaiannya; sedangkan Buku 28 melanjutkan analisis radial lengkap atom hidrogen dan bilangan kuantumnya.</p>

<h2>Daftar Bab Buku 27</h2>
<p><strong>Ringkasan Arsitektur:</strong> Cetak biru ini terdiri atas 21 bab dan 107 subbab terurut dari fondasi TDSE, jembatan pemisahan variabel TISE, penyelesaian potensial 1D dan 3D awal, simetri dan medan elektromagnetik, hingga metode hampiran dan komputasi numerik.</p>

<h2>Daftar Pustaka Primer</h2>
<ol>
<li>Schrödinger, E. (1926). Quantisierung als Eigenwertproblem (Erste Mitteilung). <em>Annalen der Physik</em>, 384(4), 361&ndash;376. DOI: 10.1002/andp.19263840404.</li>
<li>Schrödinger, E. (1926). Quantisierung als Eigenwertproblem (Vierte Mitteilung). <em>Annalen der Physik</em>, 386(18), 109&ndash;139. DOI: 10.1002/andp.19263861802.</li>
<li>Born, M. (1926). Zur Quantenmechanik der Stoßvorgänge. <em>Zeitschrift für Physik</em>, 37(12), 863&ndash;867. DOI: 10.1007/BF01397477.</li>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). <em>Introduction to Quantum Mechanics</em> (ed. ke-3). Cambridge University Press. ISBN: 978-1-107-18963-8.</li>
<li>Shankar, R. (1994). <em>Principles of Quantum Mechanics</em> (ed. ke-2). Springer. ISBN: 978-0-306-44790-7.</li>
<li>Zettili, N. (2022). <em>Quantum Mechanics: Concepts and Applications</em> (ed. ke-3). Wiley. ISBN: 978-1-118-30789-2.</li>
<li>Cohen-Tannoudji, C., Diu, B., &amp; Laloë, F. (2019). <em>Quantum Mechanics, Volume 1: Basic Concepts, Tools, and Applications</em> (ed. ke-2). Wiley-VCH. ISBN: 978-3-527-34553-3.</li>
<li>Arfken, G. B., Weber, H. J., &amp; Harris, F. E. (2012). <em>Mathematical Methods for Physicists</em> (ed. ke-7). Academic Press. ISBN: 978-0-12-384654-9.</li>
</ol>

<details>
<summary><h2>Bab 1: Lahirnya Persamaan Gelombang Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menelusuri konteks lahirnya persamaan Schrödinger pada 1926, alasan munculnya faktor imajiner dalam dinamika waktu, serta perbedaan fungsi antara bentuk bergantung waktu dan tak bergantung waktu.</p>
  <details>
  <summary><h3>A. Dari Hipotesis de Broglie ke Persamaan Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Melacak motivasi fisik perpindahan dari gelombang materi bebas menuju persamaan diferensial gelombang dalam potensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merekonstruksi hubungan energi-momentum klasik dengan relasi Planck-de Broglie serta menjelaskan mengapa mekanika gelombang memerlukan persamaan diferensial linear.</p>
  <h4>Poin bahasan</h4><p>Gelombang bidang monokromatik; relasi $E = \hbar\omega$ dan $p = \hbar k$; hubungan dispersi non-relativistik $E = p^2/(2m)$; kebutuhan persamaan bagi potensial $V(\mathbf{r},t)$ (Schrödinger, 1926).</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta Planck tereduksi $\hbar = 1{,}054571817 \times 10^{-34}\text{ J}\cdot\text{s}$; bilangan gelombang $k = 2\pi/\lambda$ ($\text{rad/m}$); frekuensi sudut $\omega = 2\pi\nu$ ($\text{rad/s}$); fungsi gelombang $\Psi(\mathbf{r},t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk partikel bebas, substitusi $\Psi(x,t) = A e^{i(kx-\omega t)}$ memberikan $\partial_t \Psi = -i\omega\Psi$ dan $\partial_{xx}\Psi = -k^2\Psi$. Pencocokan $E = p^2/(2m)$ menghasilkan persamaan gelombang bebas (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung panjang gelombang de Broglie elektron berenergi kinetik $1{,}0\text{ eV}$ ($\lambda \approx 1{,}23\text{ nm}$), lalu tentukan $k$ dan bandingkan dengan jarak antaratom kristal sekitar $0{,}25\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian mekanika matriks Heisenberg maupun perumusan kovarian Dirac.</p>
  <h4>Keterkaitan</h4><p>Menjembatani konsep operator pada Buku 26 menuju penurunan formal suku waktu dan ruang pada Subbab 1.B hingga 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan Schrödinger dapat diturunkan secara deduktif ketat dari mekanika klasik; persamaan ini adalah postulat dinamika kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Analogi Optika Geometris dan Optika Gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan analogi Hamilton-Jacobi yang mengilhami formulasi pertama Schrödinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan kemiripan antara batas panjang gelombang kecil pada optika gelombang dan batas klasik $\hbar \to 0$ pada mekanika kuantum.</p>
  <h4>Poin bahasan</h4><p>Persamaan eikonal optika; permukaan aksi tetap Hamilton-Jacobi; indeks bias efektif untuk partikel bermassa $m$ dalam potensial statis $V(\mathbf{r})$ (Schrödinger, 1926).</p>
  <h4>Definisi &amp; notasi</h4><p>Aksi klasik $S(\mathbf{r},t)$; panjang gelombang lokal $\lambda(\mathbf{r}) = h/\sqrt{2m[E - V(\mathbf{r})]}$; indeks bias efektif $n_{\text{eff}}(\mathbf{r}) \propto \sqrt{E - V(\mathbf{r})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\Psi = \sqrt{\rho}\exp(iS/\hbar)$, substitusikan ke TDSE, dan pisahkan bagian riil untuk memperoleh persamaan Hamilton-Jacobi termodifikasi yang menuju bentuk klasik saat $\hbar \to 0$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan bahwa untuk potensial konstan $V_0 < E$, indeks bias efektif konstan sehingga sinar lurus; tentukan daerah $E < V(\mathbf{r})$ yang menghasilkan bilangan gelombang imajiner.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hampiran WKB kuantitatif ditempatkan pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 1.A sebelum masuk ke alasan bilangan imajiner pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lintasan sinar optik secara harfiah dengan trajektori partikel kuantum pada penghalang atau celah sempit.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Persamaan Waktu Memerlukan Bilangan Imajiner</h3></summary>
  <p><strong>Catatan:</strong> Menguji kegagalan persamaan gelombang klasik orde dua dan persamaan difusi riil bagi gelombang materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar bahwa fungsi gelombang riil murni gagal mempertahankan norma sekaligus memenuhi relasi dispersi $E = p^2/(2m)$.</p>
  <h4>Poin bahasan</h4><p>Uji solusi $\cos(kx-\omega t)$ terhadap persamaan difusi $\partial_t \Psi = D\partial_{xx}\Psi$; peran unit imajiner $i$ dalam memutar fase tanpa meluruhkan amplitudo (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Konjugat kompleks $\Psi^*(\mathbf{r},t)$; konstanta difusi semu $D = i\hbar/(2m)$ ($\text{m}^2/\text{s}$); norma total $N(t) = \int |\Psi(\mathbf{r},t)|^2\,d^3r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $\Psi(x,t) = \cos(kx-\omega t)$ ke $a\partial_t\Psi = b\partial_{xx}\Psi$ dan bandingkan koefisien $\sin$ serta $\cos$; rasio $a/b$ wajib imajiner murni (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan bahwa jika $D$ riil positif, solusi Gaussian melebar sambil meluruhkan $\int |\Psi|^2\,dx$; bandingkan dengan sifat konservatif $D = i\hbar/(2m)$.</p>
  <h4>Batas Cakupan</h4><p>Aspek teorematis grup uniter Stone ditunda ke Bab 4.</p>
  <h4>Keterkaitan</h4><p>Mendasari penulisan bentuk eksplisit TDSE pada Subbab 1.D serta persamaan kontinuitas pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan imajiner menandakan probabilitas fiktif; besaran teramati berasal dari $|\Psi|^2$ dan nilai harapan Hermitian.</p>
  </details>
  <details>
  <summary><h3>D. Merangkai TDSE dan TISE dari Satu Prinsip Dinamika</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua bentuk utama persamaan Schrödinger sebagai pasangan evolusi waktu dan masalah nilai eigen energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan TDSE dan TISE secara lengkap dalam satu dan tiga dimensi beserta syarat transisi dari TDSE menuju TISE.</p>
  <h4>Poin bahasan</h4><p>Bentuk kanonik TDSE $i\hbar\partial_t\Psi = \hat{H}\Psi$; bentuk TISE $\hat{H}\psi = E\psi$; peran Hamiltonian sebagai operator energi total (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r},t)$; fungsi gelombang penuh $\Psi(\mathbf{r},t)$; eigenfungsi spasial $\psi(\mathbf{r})$; energi eigen $E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $V$ bergantung eksplisit pada $t$. Bila tidak, pisahkan $\Psi(\mathbf{r},t) = \psi(\mathbf{r})e^{-iEt/\hbar}$ sehingga TISE muncul sebagai persamaan eigen spasial (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan atom hidrogen terisolasi, elektron dalam medan laser berosilasi, dan osilator harmonik teredam periodik menurut keterpakaian TISE.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyinggung Hamiltonian relativistik maupun interaksi spin-orbit.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan konseptual bagi Bab 2 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut TISE selalu berlaku bagi seluruh keadaan kuantum tanpa memeriksa apakah $V$ bergantung waktu.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi Satuan, Dimensi, dan Skala Energi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan analisis dimensi serta konversi praktis satuan SI ke satuan atomik atau elektron-volt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa konsistensi dimensi setiap suku TDSE/TISE serta mengonversi energi, panjang, dan waktu kuantum tanpa galat faktor.</p>
  <h4>Poin bahasan</h4><p>Dimensi $[\Psi] = L^{-d/2}$ pada ruang $d$-dimensi; $hc \approx 1239{,}84\text{ eV}\cdot\text{nm}$; perbandingan skala atomik ($\text{eV}, \text{nm}, \text{fs}$) dengan nuklir ($\text{MeV}, \text{fm}, \text{zs}$) (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ eV} = 1{,}602176634 \times 10^{-19}\text{ J}$; $m_e = 9{,}1093837015 \times 10^{-31}\text{ kg}$; $m_p = 1{,}67262192369 \times 10^{-27}\text{ kg}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa $\dim(\hbar^2/(2mL^2)) = M L^2 T^{-2} = \text{energi}$ sebelum substitusi numerik (Arfken et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\hbar^2/(2m_e L^2)$ untuk $L = 1{,}0\text{ nm}$ ($0{,}0381\text{ eV}$) dan bandingkan dengan proton dalam sumur nuklir $a = 2{,}0\text{ fm}$ ($5{,}18\text{ MeV}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan sistem satuan alamiah penuh ($\hbar = c = 1$).</p>
  <h4>Keterkaitan</h4><p>Digunakan konsisten pada seluruh perhitungan numerik Bab 3 sampai Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mencampur energi dalam eV dengan massa dalam kg tanpa faktor konversi $1{,}602\times 10^{-19}\text{ J/eV}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur Matematika Persamaan Schrödinger Bergantung Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah sifat persamaan diferensial parsial TDSE sebagai masalah nilai awal Cauchy: linearitas, orde turunan, kondisi awal, keunikan solusi, dan ruang fungsi yang diizinkan.</p>
  <details>
  <summary><h3>A. Linearitas dan Prinsip Superposisi Dinamis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana linearitas TDSE menjamin kombinasi linear solusi tetap menjadi solusi valid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jika $\Psi_1$ dan $\Psi_2$ memenuhi TDSE dengan Hamiltonian sama, maka $c_1\Psi_1 + c_2\Psi_2$ juga memenuhinya.</p>
  <h4>Poin bahasan</h4><p>Sifat operator linear $\hat{H}$; peran koefisien kompleks tetap $c_1, c_2$; interferensi kuantum; pembedaan terhadap persamaan nonlinear (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien amplitudo $c_j \in \mathbb{C}$; normalisasi $|c_1|^2 + |c_2|^2 = 1$ untuk basis ortonormal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\Psi = c_1\Psi_1 + c_2\Psi_2$ ke $i\hbar\partial_t\Psi - \hat{H}\Psi = 0$ lalu pisahkan faktor $c_1$ dan $c_2$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa apakah persamaan Gross-Pitaevskii dengan suku $g|\Psi|^2\Psi$ mempertahankan superposisi dengan menguji $\Psi_1 + \Psi_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika sistem banyak benda secara teknis.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi superposisi Bab 7 dan metode spektral Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $|\Psi_1 + \Psi_2|^2 = |\Psi_1|^2 + |\Psi_2|^2$ tanpa suku interferensi silang.</p>
  </details>
  <details>
  <summary><h3>B. Orde Pertama dalam Waktu dan Orde Kedua dalam Ruang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan klasifikasi PDE TDSE terhadap persamaan gelombang akustik dan persamaan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa keadaan awal $\Psi(\mathbf{r},0)$ saja sudah cukup menentukan seluruh evolusi masa depan.</p>
  <h4>Poin bahasan</h4><p>Masalah Cauchy orde satu waktu; ketidakterpisahan posisi-momentum awal dalam $\Psi(\mathbf{r},0)$ kompleks; sifat dispersif TDSE (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Data awal $\Psi(\mathbf{r},0)$; fase $\theta(\mathbf{r},0) = \arg\Psi(\mathbf{r},0)$; Laplacian $\nabla^2\Psi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi Taylor $\Psi(\mathbf{r},\Delta t) \approx \Psi(\mathbf{r},0) - (i\Delta t/\hbar)\hat{H}\Psi(\mathbf{r},0)$ tidak memerlukan $\partial_t\Psi(\mathbf{r},0)$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan data awal persamaan dawai $\partial_{tt}u = v^2\partial_{xx}u$ terhadap TDSE; jelaskan pengodean momentum pada gradien fase.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori semigrup analitik ruang Banach abstrak.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa Crank-Nicolson di Bab 20 hanya butuh satu tingkat waktu sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\Psi(x,0)$ dan $\partial_t\Psi(x,0)$ bebas sekaligus sehingga sistem ditentukan berlebihan.</p>
  </details>
  <details>
  <summary><h3>C. Ruang Hilbert L2 dan Syarat Keterintegralan Kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan domain fungsi yang layak secara fisis bagi solusi TDSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan fungsi gelombang ternormalisasi di $L^2(\mathbb{R}^d)$ dari gelombang bidang non-normalisabel.</p>
  <h4>Poin bahasan</h4><p>Produk dalam $\langle\Phi|\Psi\rangle$; syarat norm hingga $\int|\Psi|^2\,d^3r < \infty$; keharusan $\Psi \to 0$ saat $r \to \infty$ untuk keadaan terikat (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang Hilbert $\mathcal{H} = L^2(\mathbb{R}^3)$; norma $\|\Psi\| = \sqrt{\langle\Psi|\Psi\rangle}$; delta Dirac $\delta(k-k')$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integral tak wajar $\int_{-\infty}^{\infty} |\Psi(x)|^2\,dx$; jika divergen, pakai paket gelombang atau normalisasi delta (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan konstanta normalisasi $A = (2\pi\sigma^2)^{-1/4}$ bagi $\Psi(x) = A e^{-x^2/(4\sigma^2)}$ dan buktikan $e^{ikx}$ tak normalisabel.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formal rigged Hilbert space cukup disebutkan sebagai batas matematis.</p>
  <h4>Keterkaitan</h4><p>Prasyarat syarat batas kuantisasi Bab 8 serta paket gelombang Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi yang meluruh $1/r$ di 3D pasti tak normalisabel tanpa memeriksa Jacobian $r^2\,dr$.</p>
  </details>
  <details>
  <summary><h3>D. Kontinuitas Fungsi dan Domain Operator Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Merinci sifat keterdiferensialan $\Psi$ agar operator energi kinetik dan potensial terdefinisi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kontinuitas $\Psi$ dan $\partial_x\Psi$ pada diskontinuitas potensial berhingga maupun delta Dirac.</p>
  <h4>Poin bahasan</h4><p>Hubungan potensial terhingga dan lompatan turunan kedua $\partial_{xx}\Psi$; ke-Hermitianan operator $-\partial_{xx}$ lewat integrasi parsial (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Integral parsial $\int_a^b \Phi^*\Psi''\,dx = [\Phi^*\Psi' - \Phi'^*\Psi]_a^b + \int_a^b \Phi''^*\Psi\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan TISE pada $[x_0-\varepsilon, x_0+\varepsilon]$ lalu ambil limit $\varepsilon \to 0$ untuk membaca lompatan turunan (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan operator momentum $-i\hbar\partial_x$ simetris hanya jika suku batas $[\Phi^*\Psi]_{-\infty}^{\infty}$ lenyap.</p>
  <h4>Batas Cakupan</h4><p>Teorema ekstensi self-adjoint von Neumann tidak diturunkan di sini.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada sumur hingga (Bab 10), penghalang (Bab 13), dan potensial delta (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menuntut turunan kedua $\Psi''$ selalu kontinu meski potensial $V(x)$ melompat diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Keunikan Solusi dan Ketergantungan Kontinu terhadap Data Awal</h3></summary>
  <p><strong>Catatan:</strong> Menjamin sifat deterministik evolusi fungsi gelombang untuk data awal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dua solusi TDSE dengan Hamiltonian Hermitian dan kondisi awal identik harus sama pada seluruh waktu.</p>
  <h4>Poin bahasan</h4><p>Bukti keunikan lewat selisih $\Delta\Psi = \Psi_1 - \Psi_2$; sifat well-posedness Hadamard; stabilitas terhadap galat awal (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih $\Delta\Psi(\mathbf{r},t) = \Psi_1(\mathbf{r},t) - \Psi_2(\mathbf{r},t)$; norma kuadrat $\|\Delta\Psi(t)\|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kekekalan norma memberikan $\|\Delta\Psi(t)\|^2 = \|\Delta\Psi(0)\|^2 = 0$, sehingga $\Psi_1 = \Psi_2$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ketidakpastian awal $\|\Delta\Psi(0)\| = 10^{-3}$, tunjukkan jarak $L^2$ kedua solusi tetap $10^{-3}$ untuk seluruh $t > 0$.</p>
  <h4>Batas Cakupan</h4><p>Sistem kuantum terbuka Lindblad berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konservasi probabilitas Bab 3 dan sifat uniter propagator Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan determinisme evolusi $\Psi(t)$ dengan determinisme hasil pengukuran tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Kontinuitas dan Konservasi Probabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan hukum kekekalan probabilitas lokal langsung dari TDSE, menafsirkan rapat arus probabilitas, serta memverifikasi kapan normalisasi bertahan sepanjang waktu.</p>
  <details>
  <summary><h3>A. Interpretasi Statistik Born dan Rapat Probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan amplitudo kompleks solusi TDSE dengan probabilitas pengukuran posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung probabilitas menemukan partikel dalam wilayah ruang dari $\rho(\mathbf{r},t) = |\Psi(\mathbf{r},t)|^2$.</p>
  <h4>Poin bahasan</h4><p>Postulat Born 1926; kepadatan $\rho \ge 0$; normalisasi global $\int \rho\,d^3r = 1$; perbedaan fase global versus fase relatif (Born, 1926).</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat probabilitas $\rho(\mathbf{r},t) = \Psi^*\Psi$; probabilitas wilayah $P_V(t) = \int_V \rho\,d^3r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa invariansi $\rho$ di bawah $\Psi \to e^{i\gamma}\Psi$ dan hitung $P([a,b]) = \int_a^b |\Psi(x,t)|^2\,dx$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan dasar sumur tak hingga $[0,L]$, hitung probabilitas di $[0,L/4]$ ($P \approx 0{,}0908$) dibanding nilai klasik $0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpretasi filosofis alternatif seperti banyak-dunia.</p>
  <h4>Keterkaitan</h4><p>Membuka penurunan rapat arus probabilitas pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\Psi(x,t)$ sendiri adalah probabilitas sehingga harus positif dan riil.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Rapat Arus Probabilitas dari TDSE</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kontinuitas lokal langsung dari TDSE dan konjugat kompleksnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\mathbf{j} = \frac{\hbar}{2mi}(\Psi^*\nabla\Psi - \Psi\nabla\Psi^*)$ secara lengkap.</p>
  <h4>Poin bahasan</h4><p>Konjugat kompleks TDSE; syarat potensial $V(\mathbf{r},t)$ riil; divergensi fluks; bentuk $\mathbf{j} = \frac{\hbar}{m}\,\text{Im}(\Psi^*\nabla\Psi)$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat arus probabilitas $\mathbf{j}(\mathbf{r},t)$; operator momentum $\hat{\mathbf{p}} = -i\hbar\nabla$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan TDSE dengan $\Psi^*$, kurangkan dengan konjugatnya kali $\Psi$, lalu faktorkan divergensi (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $j$ untuk gelombang bidang $Ae^{i(kx-\omega t)}$ ($j = |A|^2\hbar k/m$) dan superposisi $Ae^{ikx} + Be^{-ikx}$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi potensial vektor magnetik $\mathbf{A}$ dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Alat ukur refleksi dan transmisi pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $j = 0$ selalu berlaku untuk potensial stasioner; keadaan terhambur memiliki $j$ konstan tak nol.</p>
  </details>
  <details>
  <summary><h3>C. Konservasi Normalisasi Global dan Peran Potensial Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi teorema kekekalan norma serta dampak fisis potensial optik bernilai kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $dN/dt = 0$ bagi potensial riil serta menghitung laju peluruhan saat $V$ memiliki bagian imajiner.</p>
  <h4>Poin bahasan</h4><p>Integrasi persamaan kontinuitas; pelenyapan fluks permukaan di tak hingga; potensial kompleks $V = V_r - i\Gamma/2$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju $dP_V/dt = -\oint_{\partial V} \mathbf{j}\cdot d\mathbf{S}$; lebar energi $\Gamma > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teorema divergensi Gauss pada bola besar $R \to \infty$. Untuk $V = V_r - i\Gamma/2$, diperoleh $\partial_t\rho + \nabla\cdot\mathbf{j} = -(\Gamma/\hbar)\rho$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lebar resonansi $\Gamma = 0{,}658\text{ eV}$, hitung waktu hidup probabilitas $\tau = \hbar/\Gamma \approx 1{,}00\text{ fs}$.</p>
  <h4>Batas Cakupan</h4><p>Model penyerapan kompleks bersifat fenomenologis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat syarat ke-Hermitianan Hamiltonian pada Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Tertukar tanda negatif $-i\Gamma/2$ (peluruhan) dengan positif (ledakan probabilitas).</p>
  </details>
  <details>
  <summary><h3>D. Rapat Arus dalam Bentuk Polar dan Kecepatan Aliran Lokal</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan rapat arus probabilitas melalui gradien fase fungsi gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis $\mathbf{j} = \rho(\nabla S/m)$ dari dekomposisi polar $\Psi = \sqrt{\rho}e^{iS/\hbar}$.</p>
  <h4>Poin bahasan</h4><p>Representasi amplitudo-fase; medan kecepatan lokal $\mathbf{v} = \nabla S/m$; daerah tanpa arus pada keadaan riil murni (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Fase riil $S(\mathbf{r},t)$; medan kecepatan $\mathbf{v}(\mathbf{r},t) = \mathbf{j}/\rho$ ($\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\Psi = \sqrt{\rho}e^{iS/\hbar}$ ke $\mathbf{j} = (\hbar/m)\,\text{Im}(\Psi^*\nabla\Psi)$; suku $\nabla\sqrt{\rho}$ riil sehingga lenyap (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan eigenfungsi riil 1D memiliki $j(x)=0$, sedangkan superposisi kompleks menghasilkan arus bolak-balik periodik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ontologi Bohmian.</p>
  <h4>Keterkaitan</h4><p>Membantu visualisasi pelayangan pada Bab 7 dan arus terowongan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membagi $\mathbf{j}/\rho$ di titik simpul $\rho = 0$ tempat kecepatan lokal singular.</p>
  </details>
  <details>
  <summary><h3>E. Arus Probabilitas Stasioner pada Hamburan Satu Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan syarat $\partial_x j = 0$ pada keadaan stasioner energi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan arus probabilitas $j(x)$ konstan di seluruh sumbu $x$ sehingga $R + T = 1$.</p>
  <h4>Poin bahasan</h4><p>Reduksi kontinuitas saat $\partial_t\rho = 0$; kekonstanan $j(x)$ melintasi lompatan potensial (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Refleksi $R = |r|^2$; transmisi $T = (k_2/k_1)|t|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan $j_{\text{kiri}} = j_{\text{kanan}}$ jauh dari penghalang untuk memperoleh $k_1(1 - |r|^2) = k_2|t|^2$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tangga potensial $E = 2V_0$, verifikasi $k_2/k_1 = 1/\sqrt{2}$ dan jumlah $R + T = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penampang lintang diferensial 3D.</p>
  <h4>Keterkaitan</h4><p>Pemeriksa kebenaran langsung pada Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis $T = |t|^2$ saat $k_1 \neq k_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Evolusi Waktu dan Operator Propagator Uniter</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan solusi formal TDSE menggunakan operator evolusi waktu $\hat{U}(t,t_0)$, menjelaskan sifat unitaritasnya, serta membedakan Hamiltonian konstan dari bergantung waktu.</p>
  <details>
  <summary><h3>A. Definisi Operator Evolusi Waktu U(t, t0)</h3></summary>
  <p><strong>Catatan:</strong> Memindahkan fokus dari penyelesaian PDE langsung menuju pemetaan linear antar-keadaan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $i\hbar\partial_t\hat{U}(t,t_0) = \hat{H}(t)\hat{U}(t,t_0)$ beserta $\hat{U}(t_0,t_0) = \hat{I}$.</p>
  <h4>Poin bahasan</h4><p>Aksi $|\Psi(t)\rangle = \hat{U}(t,t_0)|\Psi(t_0)\rangle$; sifat komposisi grup $\hat{U}(t_2,t_0) = \hat{U}(t_2,t_1)\hat{U}(t_1,t_0)$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator evolusi $\hat{U}(t,t_0)$; operator identitas $\hat{I}$; waktu referensi $t_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan ke TDSE untuk sebarang $|\Psi(t_0)\rangle$ demi menurunkan persamaan operator (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi sifat komposisi $\hat{U}(t_2,t_1)\hat{U}(t_1,t_0)$ memenuhi TDSE pada $t_2$ dan kembali ke $\hat{I}$ saat $t_2 = t_0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integral lintasan Feynman penuh.</p>
  <h4>Keterkaitan</h4><p>Landasan bagi split-operator FFT dan Crank-Nicolson di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\hat{U}(t,t_0)$ selalu hanya bergantung pada selisih $(t - t_0)$.</p>
  </details>
  <details>
  <summary><h3>B. Unitaritas dan Kekekalan Produk Dalam</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kesetaraan ke-Hermitianan Hamiltonian dan ke-unitaritas operator evolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\hat{U}^\dagger\hat{U} = \hat{I}$ sehingga sudut dan norma antar-keadaan selalu lestari.</p>
  <h4>Poin bahasan</h4><p>Definisi operator uniter; bukti $\partial_t(\hat{U}^\dagger\hat{U}) = 0$ dari $\hat{H}^\dagger = \hat{H}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Adjoint Hermitian $\hat{U}^\dagger$; produk dalam $\langle\Phi(t)|\Psi(t)\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil adjoint persamaan gerak $\hat{U}$, hitung $\partial_t(\hat{U}^\dagger\hat{U})$, dan tunjukkan bernilai nol (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan dua keadaan awal ortogonal tetap ortogonal untuk seluruh $t$ selama sistem tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas evolusi non-uniter kanal kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kegagalan skema Euler eksplisit pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\hat{U}(t) = \exp(-\hat{H}t/\hbar)$ tanpa unit imajiner $i$.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Eksponensial untuk Hamiltonian Tak Bergantung Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan propagator bentuk tertutup $\hat{U}(t,t_0) = e^{-i\hat{H}(t-t_0)/\hbar}$ dalam basis eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi evolusi waktu sebarang keadaan awal melalui proyeksi eigenbasis energi.</p>
  <h4>Poin bahasan</h4><p>Ekspansi deret Taylor eksponensial operator; aksi $e^{-i\hat{H}t/\hbar}|E_n\rangle = e^{-iE_nt/\hbar}|E_n\rangle$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien proyeksi $c_n = \langle E_n|\Psi(0)\rangle$; evolusi $|\Psi(t)\rangle = \sum_n c_n e^{-iE_nt/\hbar}|E_n\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proyeksikan $|\Psi(0)\rangle$ ke basis $\{|E_n\rangle\}$ lalu terapkan $\hat{U}(t,0)$ per suku (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung matriks $\exp(-i\omega_0 t\,\hat{\sigma}_z/2)$ menggunakan $\hat{\sigma}_z^2 = \hat{I}$ dan uji unitaritasnya.</p>
  <h4>Batas Cakupan</h4><p>Spektrum kontinu penuh dirinci pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Jembatan paling langsung antara TDSE dan TISE sebelum Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan $\exp(-i\hat{H}t/\hbar)$ pada Hamiltonian bergantung waktu dengan $[\hat{H}(t_1),\hat{H}(t_2)] \neq 0$.</p>
  </details>
  <details>
  <summary><h3>D. Hamiltonian Bergantung Waktu dan Deret Dyson Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus umum ketika $\hat{H}(t)$ pada waktu berbeda tidak saling komutatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan integral waktu biasa dari deret Dyson terurut waktu $\mathcal{T}$.</p>
  <h4>Poin bahasan</h4><p>Komutator $[\hat{H}(t_1), \hat{H}(t_2)]$; kegagalan eksponensial integral naif; operator pengurut waktu $\mathcal{T}$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Deret $\hat{U}(t,t_0) = \hat{I} - \frac{i}{\hbar}\int_{t_0}^t \hat{H}(t_1)\,dt_1 + (-\frac{i}{\hbar})^2\int_{t_0}^t dt_1\int_{t_0}^{t_1}dt_2\,\hat{H}(t_1)\hat{H}(t_2) + \cdots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah persamaan diferensial operator ke bentuk Volterra lalu lakukan iterasi Picard hingga orde dua (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan jika $\hat{H}(t) = f(t)\hat{H}_0$, komutator nol sehingga deret terlipat kembali ke eksponensial biasa.</p>
  <h4>Batas Cakupan</h4><p>Diagram Feynman bergantung waktu ditempatkan pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan tepat kapan pemisahan variabel Bab 5 gagal.</p>
  <h4>Kesalahan umum</h4><p>Melupakan urutan operator $t_1 > t_2$ saat mengintegrasikan medan berputar.</p>
  </details>
  <details>
  <summary><h3>E. Hamiltonian sebagai Generator Translasi Waktu dan Teorema Stone</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap makna simetri translasi waktu lewat $\hat{U}(\delta t) \approx \hat{I} - (i\delta t/\hbar)\hat{H}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hubungan generator infinitesimal serta memahami makna fisis teorema Stone.</p>
  <h4>Poin bahasan</h4><p>Transformasi infinitesimal $\delta t$; pasangan generator-simetri; kekontinuan kuat grup uniter satu parameter (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Generator $\hat{G} = \hat{H}/\hbar$; $\hat{U}(t+\delta t,t) = \hat{I} - \frac{i\delta t}{\hbar}\hat{H}(t) + \mathcal{O}(\delta t^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansikan $|\Psi(t+\delta t)\rangle$ hingga orde $\delta t$ untuk mengidentifikasi $\hat{H}$ sebagai generator translasi waktu (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan propagator infinitesimal untuk memverifikasi $\frac{d}{dt}\langle\hat{A}\rangle = \frac{i}{\hbar}\langle[\hat{H},\hat{A}]\rangle + \langle\partial_t\hat{A}\rangle$.</p>
  <h4>Batas Cakupan</h4><p>Bukti analitis lengkap teorema Stone berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan simetri dan hukum kekekalan pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyebut energi dan waktu sebagai pasangan operator Hermitian kanonik setara $\hat{x}$ dan $\hat{p}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pemisahan Variabel dan Kelahiran TISE</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan jembatan utama antara dua wajah persamaan Schrödinger: menunjukkan kapan dan bagaimana TDSE terpecah menjadi TISE serta faktor fase waktu.</p>
  <details>
  <summary><h3>A. Syarat Potensial Tak Bergantung Waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi syarat fisik dan matematis agar teknik pemisahan variabel berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah sistem memenuhi $V(\mathbf{r},t) = V(\mathbf{r})$.</p>
  <h4>Poin bahasan</h4><p>Potensial konservatif statis versus terdorong; contoh atom bebas, sumur persegi, dan medan laser AC (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial statis $V(\mathbf{r})$; syarat $\partial V/\partial t = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji turunan parsial eksplisit Hamiltonian terhadap $t$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa $V(x,t) = V_1(x) + V_2(t)$ dan tunjukkan pemisahan tetap berhasil dengan fase tambahan $\exp(-\frac{i}{\hbar}\int_0^t V_2(t')\,dt')$.</p>
  <h4>Batas Cakupan</h4><p>Transformasi bingkai berputar dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Prasyarat sebelum memasukkan ansatz produk Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira pemisahan gagal jika keadaan awal $\Psi(x,0)$ tidak simetris.</p>
  </details>
  <details>
  <summary><h3>B. Ansatz Produk Psi(r,t) = psi(r)phi(t)</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan prosedur aljabar pemisahan variabel dari TDSE menjadi dua persamaan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi TDSE dengan $\psi(\mathbf{r})\phi(t)$ dan membuktikan kedua sisi sama dengan konstanta $E$.</p>
  <h4>Poin bahasan</h4><p>Substitusi produk; pemisahan variabel ruang dan waktu; makna konstanta pemisahan sebagai energi (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi ruang $\psi(\mathbf{r})$; fungsi waktu $\phi(t)$; konstanta pemisahan $E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi TDSE dengan $\psi\phi$ pada daerah tak nol lalu simpulkan masing-masing ruas sama dengan konstanta $E$ (Arfken et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Lakukan pemisahan variabel untuk partikel dalam medan gravitasi homogen $V(z) = mgz$.</p>
  <h4>Batas Cakupan</h4><p>Solusi fungsi Airy tidak diturunkan rinci.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan persamaan fase waktu (5.C) dan TISE (5.D).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan seluruh solusi TDSE berbentuk produk tunggal tanpa superposisi.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Persamaan Waktu dan Faktor Fase Stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan diferensial biasa orde satu untuk $\phi(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $\phi(t) = e^{-iEt/\hbar}$ dan menghitung frekuensi fase rotasi energi tertentu.</p>
  <h4>Poin bahasan</h4><p>Integrasi $i\hbar\,d\phi/dt = E\phi$; periode fase $T = h/E$; pergeseran nol potensial (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor fase $\phi(t) = e^{-iEt/\hbar}$; frekuensi sudut $\omega = E/\hbar$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $d\phi/\phi = -(iE/\hbar)\,dt$ dari $0$ ke $t$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung frekuensi sudut dan periode fase keadaan dasar atom hidrogen ($E_1 = -13{,}606\text{ eV}$): $T_1 \approx 304{,}0\text{ as}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyamakan $T_1$ dengan periode orbit Bohr klasik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan ketidakbergantungan waktu Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi negatif menghasilkan pertumbuhan eksponensial pada $\phi(t)$.</p>
  </details>
  <details>
  <summary><h3>D. TISE sebagai Masalah Nilai Eigen Energi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ulang TISE dalam bahasa operator $\hat{H}\psi_n = E_n\psi_n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memaknai solusi tak trivial TISE bersyarat batas sebagai pasangan nilai eigen energi.</p>
  <h4>Poin bahasan</h4><p>Struktur Sturm-Liouville; arti energi tajam ($\Delta E = 0$); penyaringan nilai $E$ oleh syarat batas (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum $\{E_n\}$; eigenfungsi $\psi_n(\mathbf{r})$; simpangan baku $\Delta E = \sqrt{\langle\hat{H}^2\rangle - \langle\hat{H}\rangle^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\langle\hat{H}\rangle = E$ dan $\langle\hat{H}^2\rangle = E^2$ sehingga $\Delta E = 0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan syarat batas $\psi(0) = \psi(L) = 0$ menyaring $k$ menjadi $k_n = n\pi/L$.</p>
  <h4>Batas Cakupan</h4><p>Teorema Sturm-Liouville umum dirinci pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke sifat keadaan stasioner Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap nilai $E$ sembarang diizinkan sebelum menguji syarat batas.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Kelengkapan Basis dan Rekonstruksi Solusi Umum TDSE</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh solusi TDSE statis dirangkai ulang dari basis TISE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan resep tiga langkah penyelesaian nilai awal TDSE memakai eigenbasis TISE.</p>
  <h4>Poin bahasan</h4><p>Kelengkapan $\{\psi_n\}$; koefisien ekspansi melalui integral tumpang tindih; penggabungan faktor fase per komponen (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi kelengkapan $\sum_n \psi_n^*(\mathbf{r}')\psi_n(\mathbf{r}) = \delta^{(3)}(\mathbf{r}-\mathbf{r}')$; $c_n = \int \psi_n^*\Psi(\mathbf{r},0)\,d^3r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resep: (1) selesaikan TISE; (2) hitung $c_n = \langle\psi_n|\Psi(0)\rangle$; (3) susun $\Psi(\mathbf{r},t) = \sum_n c_n\psi_n(\mathbf{r})e^{-iE_nt/\hbar}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji syarat Parseval $\sum_n |c_n|^2 = 1$ pada $t = 0$ bagi keadaan awal ternormalisasi.</p>
  <h4>Batas Cakupan</h4><p>Spektrum campuran memerlukan tambahan integral keadaan terhambur.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka Bab 6 serta Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh jumlah $\sum_n c_n\psi_n$ dengan satu faktor fase tunggal $e^{-i\langle E\rangle t/\hbar}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sifat Keadaan Stasioner dan Spektrum Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa eigenkeadaan TISE disebut keadaan stasioner, realitas spektrum, ortogonalitas, degenerasi, serta spektrum diskrit dan kontinu.</p>
  <details>
  <summary><h3>A. Ketidakbergantungan Rapat Probabilitas terhadap Waktu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat diam statistik pada setiap eigenkeadaan tunggal TISE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $|\Psi_n(\mathbf{r},t)|^2 = |\psi_n(\mathbf{r})|^2$ dan nilai harapan observabel konstan.</p>
  <h4>Poin bahasan</h4><p>Pembatalan fase $e^{\pm iE_nt/\hbar}$; kekonstanan $\langle\hat{A}\rangle$ bila $\partial_t\hat{A} = 0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan stasioner $\Psi_n(\mathbf{r},t) = \psi_n(\mathbf{r})e^{-iE_nt/\hbar}$; $\langle\hat{A}\rangle_n = \int \psi_n^*\hat{A}\psi_n\,d^3r$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\langle\Psi_n(t)|\hat{A}|\Psi_n(t)\rangle$; faktor fase skalar saling meniadakan (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan $\langle\hat{p}\rangle = 0$ pada setiap keadaan terikat stasioner 1D.</p>
  <h4>Batas Cakupan</h4><p>Observabel bergantung waktu eksplisit tetap dapat berubah nilainya.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap dinamika superposisi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan keadaan stasioner sebagai partikel diam dengan energi kinetik nol.</p>
  </details>
  <details>
  <summary><h3>B. Realitas Nilai Eigen dan Ke-Hermitianan Hamiltonian</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi jaminan bahwa seluruh energi eigen bernilai riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $E_n \in \mathbb{R}$ dari sifat ke-Hermitianan $\hat{H}$.</p>
  <h4>Poin bahasan</h4><p>Sifat Hermitian energi kinetik dan potensial riil; kaitan realitas $E_n$ dengan kekekalan norma (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri $\langle\Phi|\hat{H}\Psi\rangle = \langle\hat{H}\Phi|\Psi\rangle$; $E_n^* = E_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\langle\psi_n|\hat{H}\psi_n\rangle$ dengan $\langle\hat{H}\psi_n|\psi_n\rangle$ untuk menyimpulkan $E_n = E_n^*$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan eigenfungsi 1D tak terdegenerasi dari potensial riil selalu dapat dipilih riil.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi potensial optik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi konservasi norma Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuang nilai eigen kompleks tanpa memeriksa apakah syarat batas merusak ke-Hermitianan.</p>
  </details>
  <details>
  <summary><h3>C. Ortogonalitas Eigenfungsi dan Proses Gram-Schmidt</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan saling tegak lurusnya eigenfungsi untuk nilai eigen berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\langle\psi_m|\psi_n\rangle = 0$ untuk $E_m \neq E_n$ dan mengortogonalisasi basis degenerat.</p>
  <h4>Poin bahasan</h4><p>Bukti $(E_n - E_m)\langle\psi_m|\psi_n\rangle = 0$; kebebasan memilih basis pada subruang degenerat (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Delta Kronecker $\delta_{mn}$; ortonormalitas $\int \psi_m^*\psi_n\,d^3r = \delta_{mn}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ke-Hermitianan $\hat{H}$ untuk menurunkan $(E_n - E_m)\langle\psi_m|\psi_n\rangle = 0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi ortogonalitas dua keadaan pertama kotak $[0,L]$ dan ortogonalisasi $e^{\pm ikx}$ menjadi $\cos, \sin$.</p>
  <h4>Batas Cakupan</h4><p>Degenerasi akibat simetri rotasi 3D dirinci pada Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk koefisien ekspansi superposisi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua eigenfungsi degenerat otomatis saling ortogonal.</p>
  </details>
  <details>
  <summary><h3>D. Degenerasi dan Ketidakdegenerasian Keadaan Terikat 1D</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa keadaan terikat satu dimensi tidak pernah terdegenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketidakdegenerasian keadaan terikat 1D menggunakan Wronskian.</p>
  <h4>Poin bahasan</h4><p>Wronskian $W = \psi_1\psi_2' - \psi_1'\psi_2$; sifat $W' = 0$ dan batas $W(\infty) = 0$ untuk fungsi terikat (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan Wronskian $W(x)$; ketergantungan linear $\psi_2 = c\psi_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $W'(x) = 0$ dari TISE lalu evaluasi batas $x \to \infty$ sehingga $W = 0$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan $e^{\pm ikx}$ bebas tetap degenerat dua kali karena $W = -2ik \neq 0$.</p>
  <h4>Batas Cakupan</h4><p>Pengecualian potensial singular tak terintegralkan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan degenerasi kotak 3D pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim seluruh keadaan 1D bebas degenerasi termasuk keadaan terhambur.</p>
  </details>
  <details>
  <summary><h3>E. Spektrum Diskrit, Kontinu, dan Kondisi Asimtotik</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan jenis spektrum energi hanya dari batas $V_{\pm} = \lim_{x\to\pm\infty} V(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah tingkat energi $E$ diskrit terikat atau kontinu terhambur.</p>
  <h4>Poin bahasan</h4><p>Kriteria $E < \min(V_-, V_+)$ untuk terikat diskrit dan $E > \min(V_-, V_+)$ untuk kontinu (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas asimtotik $V_-, V_+$; minimum potensial $V_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $E$ terhadap $V_{\min}, V_-, V_+$ untuk menetapkan sifat peluruhan atau osilasi asimtotik (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Klasifikasikan rentang energi untuk potensial asimetris $V_- = 0\text{ eV}, V_{\min} = -5\text{ eV}, V_+ = 3\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Keadaan resonan quasi-bound hanya dibahas singkat.</p>
  <h4>Keterkaitan</h4><p>Memandu pemilihan ansatz Bab 8 sampai Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh potensial menarik pasti punya spektrum diskrit tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dinamika Superposisi Keadaan Stasioner</h2></summary>
<p><strong>Catatan:</strong> Bab khusus enam subbab ini menunjukkan bagaimana sifat waktu TDSE hidup kembali ketika dua atau lebih keadaan stasioner TISE digabungkan secara linear.</p>
  <details>
  <summary><h3>A. Kombinasi Linear Keadaan Stasioner dan Fase Relatif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun evolusi waktu keadaan campuran koheren dari dua eigenkeadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis $|\Psi(t)\rangle = c_1\psi_1 e^{-iE_1t/\hbar} + c_2\psi_2 e^{-iE_2t/\hbar}$ dan memisahkan fase global dari relatif.</p>
  <h4>Poin bahasan</h4><p>Bobot $|c_1|^2 + |c_2|^2 = 1$; pemfaktoran fase global $e^{-iE_1t/\hbar}$; peran $\Delta E = E_2 - E_1$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Bohr $\omega_{21} = (E_2 - E_1)/\hbar$; fase relatif $\delta(t) = \delta_0 - \omega_{21}t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan $e^{-iE_1t/\hbar}$ keluar dari penjumlahan (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan menambah konstanta $+10\text{ eV}$ pada $V$ tidak mengubah $\omega_{21}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas matriks densitas campuran tak koheren.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6 menuju interferensi waktu Subbab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi rata-rata $\langle\hat{H}\rangle$ mengendalikan laju osilasi alih-alih $E_2 - E_1$.</p>
  </details>
  <details>
  <summary><h3>B. Suku Interferensi dalam Rapat Probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suku silang osilasi pada $|\Psi(x,t)|^2$ untuk superposisi dua keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\rho(x,t) = |c_1|^2\psi_1^2 + |c_2|^2\psi_2^2 + 2|c_1c_2|\psi_1\psi_2\cos(\omega_{21}t - \delta_0)$.</p>
  <h4>Poin bahasan</h4><p>Kuadrat modulus dua suku; redistribusi probabilitas bolak-balik; pembatalan integral ruang karena ortogonalitas (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku interferensi $2\,\text{Re}(c_1^*c_2\psi_1\psi_2 e^{-i\omega_{21}t})$; fase relatif awal $\delta_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kembangkan $\Psi^*\Psi$ dan gunakan ortogonalitas $\int \psi_1\psi_2\,dx = 0$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\psi_1$ (genap) dan $\psi_2$ (ganjil), buktikan probabilitas berpindah dari kanan ke kiri setelah $T/2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji eigenfungsi riil 1D.</p>
  <h4>Keterkaitan</h4><p>Diterapkan numerik pada studi kasus sumur $1{,}0\text{ nm}$ di Subbab 7.F.</p>
  <h4>Kesalahan umum</h4><p>Menghapus suku silang sehingga menganggap $\rho(x,t)$ superposisi tetap diam.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi Bohr dan Periode Pelayangan (Beating)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan frekuensi osilasi internal dengan hubungan kuantum radiasi Bohr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode pelayangan $T_{\text{beat}} = h/|E_2 - E_1|$.</p>
  <h4>Poin bahasan</h4><p>Periode revival pada spektrum $E_n \propto n^2$; sifat periodik penuh osilator harmonik (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Periode pelayangan $T_{\text{beat}} = 2\pi/\omega_{21} = h/|\Delta E|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan waktu terkecil agar seluruh selisih fase menjadi kelipatan bulat $2\pi$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan $T_{\text{beat}}(1\text{--}2) = 3{,}666\text{ fs}$ dengan $T_{32} = 2{,}200\text{ fs}$ dalam kotak $1{,}0\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Revival fraksional tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spektrum TISE Bab 9–11 dengan skala waktu femtodetik.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan periode fase tunggal $T_1 = h/E_1$ dengan periode pelayangan $h/(E_2 - E_1)$.</p>
  </details>
  <details>
  <summary><h3>D. Osilasi Nilai Harapan Posisi dan Momentum</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gerak maju-mundur pusat massa probabilitas $\langle\hat{x}\rangle(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\langle\hat{x}\rangle(t) = x_{\text{rata}} + 2|c_1c_2|x_{12}\cos(\omega_{21}t - \delta_0)$.</p>
  <h4>Poin bahasan</h4><p>Elemen matriks posisi $x_{12}$; aturan seleksi paritas ($x_{12}=0$ jika paritas sama) (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen matriks transisi $x_{mn} = \langle\psi_m|\hat{x}|\psi_n\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan elemen diagonal dan tak diagonal lalu bandingkan $m\,d\langle\hat{x}\rangle/dt$ dengan $\langle\hat{p}\rangle$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kotak $[0,L]$, buktikan $x_{12} = -16L/(9\pi^2) \approx -0{,}1801 L$.</p>
  <h4>Batas Cakupan</h4><p>Emisi radiasi dipol spontan tidak dihitung penuh.</p>
  <h4>Keterkaitan</h4><p>Membuktikan kesesuaian dengan teorema Ehrenfest Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pasangan tingkat menghasilkan osilasi $\langle\hat{x}\rangle(t)$ termasuk pasangan $1$–$3$.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi Fase Relatif dalam Bidang Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan evolusi koefisien kompleks sebagai dua jarum phasor berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan interferensi konstruktif dan destruktif pada titik $x_0$ memakai diagram Argand.</p>
  <h4>Poin bahasan</h4><p>Panjang phasor $|c_n\psi_n(x_0)|$; laju putar $\omega_n = E_n/\hbar$; sudut relatif (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Phasor $z_n(x_0,t) = c_n\psi_n(x_0)e^{-iE_nt/\hbar}$; $\Delta\theta(t) = (E_2-E_1)t/\hbar$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan vektor phasor pada bidang kompleks untuk memprediksi $|z_1 + z_2|^2$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi di titik tengah $x_0 = L/2$: karena $\psi_2(L/2)=0$, rapat probabilitas di pusat sumur konstan.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai alat bantu intuisi dua atau tiga komponen.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pemahaman visual paket gelombang Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan putaran phasor kompleks dengan rotasi fisik partikel dalam ruang 3D.</p>
  </details>
  <details>
  <summary><h3>F. Studi Kasus Numerik: Superposisi Dua Tingkat dalam Sumur 1,0 nm</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh konsep Bab 7 pada satu perhitungan numerik utuh untuk elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereproduksi energi, frekuensi, periode fase, dan pelayangan pada sumur $L = 1{,}0\text{ nm}$.</p>
  <h4>Poin bahasan</h4><p>Keadaan $|\Psi(0)\rangle = \frac{1}{\sqrt{2}}(|\psi_1\rangle + |\psi_2\rangle)$; $E_1 = 0{,}3760\text{ eV}$, $E_2 = 1{,}5041\text{ eV}$, $\Delta E_{21} = 1{,}1281\text{ eV}$, $\lambda_{21} = 1099{,}1\text{ nm}$ (inframerah dekat) (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle E\rangle = 0{,}9401\text{ eV}$; $\Delta E = 0{,}5640\text{ eV}$; $T_1 = 10{,}998\text{ fs}$; $T_{\text{beat}} = 3{,}666\text{ fs}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi $\langle\hat{H}\rangle$ dan $\Delta E$ konstan sementara $P([0,L/2], t) = \frac{1}{2} + \frac{4}{3\pi}\cos(\omega_{21}t)$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung waktu pertama elektron paling mungkin di paruh kanan ($t = 1{,}833\text{ fs}$, $P = 0{,}9244$; minimum paruh kiri $0{,}0756$) dan pastikan $\lambda_{21} = 1099{,}1\text{ nm}$ termasuk inframerah dekat.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan massa efektif semikonduktor nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur simulasi TDSE Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyebut panjang gelombang $1099{,}1\text{ nm}$ sebagai cahaya tampak hijau atau biru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kondisi Batas, Kontinuitas, dan Kuantisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan mekanisme matematis bagaimana syarat batas fisik dan teorema Sturm-Liouville memunculkan kuantisasi energi dari TISE.</p>
  <details>
  <summary><h3>A. Syarat Batas Dinding Tak Hingga versus Potensial Berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan syarat Dirichlet $\psi = 0$ terhadap pencocokan kontinuitas pada batas berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih syarat batas tepat berdasarkan perilaku lokal potensial $V(x)$.</p>
  <h4>Poin bahasan</h4><p>Dinding keras $V \to \infty$ memaksa $\psi = 0$ sementara $\psi'$ boleh melompat; potensial berhingga menuntut kontinuitas $\psi$ dan $\psi'$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Limit kiri-kanan $\psi(a^-)=\psi(a^+)$, $\psi'(a^-)=\psi'(a^+)$; rasio logaritmik $\psi'(a)/\psi(a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $\psi'' = \frac{2m}{\hbar^2}[V(x)-E]\psi$ mengelilingi $x=a$; jika $V$ terbatas, $\psi'$ wajib kontinu (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan pencocokan logaritmik menghilangkan konstanta amplitudo keseluruhan saat mencari energi eigen.</p>
  <h4>Batas Cakupan</h4><p>Potensial singular $1/r^2$ di titik asal dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Landasan teknis langsung bagi Bab 9, Bab 10, Bab 13, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan $\psi'(a) = 0$ pada dinding tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Lompatan Turunan pada Potensial Delta Dirac</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus diskontinuitas kemiringan akibat potensial singular terintegralkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lompatan $\Delta\psi' = \psi'(a^+) - \psi'(a^-)$ akibat $\pm\alpha\delta(x-a)$.</p>
  <h4>Poin bahasan</h4><p>Sifat saringan delta Dirac; kaitan kekuatan $\alpha$ ($\text{eV}\cdot\text{nm}$) dengan perubahan gradien (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Lompatan $\psi'(a^+) - \psi'(a^-) = -\frac{2m\alpha}{\hbar^2}\psi(a)$ untuk sumur $-\alpha\delta(x-a)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan TISE dari $a-\varepsilon$ sampai $a+\varepsilon$ dan ambil $\varepsilon \to 0$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\Delta\psi'/\psi(0)$ untuk sumur delta $\alpha = 1{,}0\text{ eV}\cdot\text{nm}$ pada elektron ($-26{,}25\text{ nm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Turunan fungsi delta $\delta'(x)$ tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda antara sumur menarik $-\alpha\delta(x)$ dan penghalang menolak $+\alpha\delta(x)$.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Simpul (Node Theorem) Sturm-Liouville</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan indeks tingkat energi terikat $n$ dengan jumlah simpul internal fungsi gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan eigenfungsi terikat 1D berdasarkan jumlah perpotongan sumbu $x$.</p>
  <h4>Poin bahasan</h4><p>Keadaan dasar bebas simpul; tingkat ke-$n$ (mulai 0) memiliki tepat $n$ simpul internal (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah simpul $n_{\text{node}} = 0, 1, 2, \dots$; kurvatur menuju sumbu saat $E>V$ dan menjauhi saat $E<V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai titik balik klasik $E = V(x)$ lalu periksa tanda $\psi''/\psi$ di tiap daerah (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Sketsa tiga eigenfungsi terendah sumur segitiga asimetris dengan jumlah simpul $0, 1, 2$.</p>
  <h4>Batas Cakupan</h4><p>Teorema simpul ketat hanya dijamin pada satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Alat verifikasi visual hasil diagonalisasi matriks Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menghitung batas ujung $\psi(\pm\infty) = 0$ sebagai simpul internal.</p>
  </details>
  <details>
  <summary><h3>D. Asal Mula Kuantisasi: Mengapa Energi Diskrit Muncul</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif metode penembakan (shooting method) untuk mencari energi eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendemonstrasikan mekanisme pembalikan tanda ekor asimtotik saat melewati energi eigen.</p>
  <h4>Poin bahasan</h4><p>Dua solusi eksponensial $e^{\pm\kappa x}$; kepekaan ekor divergen terhadap $E_{\text{uji}}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Tetapan peluruhan $\kappa = \sqrt{2m(V_0 - E)}/\hbar$; energi uji $E_{\text{uji}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai integrasi dari sisi meluruh; setiap kali ekor sisi berlawanan berbalik tanda, terdapat satu nilai eigen (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa $E$ di antara $E_1$ dan $E_2$ gagal memenuhi normalisasi $L^2$.</p>
  <h4>Batas Cakupan</h4><p>Implementasi numerik penuh dibahas pada Bab 20.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan intuisi grafis persamaan transendental Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Beranggapan kuantisasi berasal dari sifat intrinsik elektron tanpa peran syarat batas.</p>
  </details>
  <details>
  <summary><h3>E. Titik Balik Klasik dan Panjang Gelombang de Broglie Lokal</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari perilaku fungsi gelombang di sekitar perpotongan $E = V(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lokasi titik balik klasik dan menjelaskan titik infleksi $\psi''(x_t) = 0$.</p>
  <h4>Poin bahasan</h4><p>Perubahan dari osilasi ke peluruhan eksponensial; analogi pendulum klasik di puncak ayunan (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik balik $x_t$; momentum lokal $p(x) = \sqrt{2m[E-V(x)]}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari akar $V(x) = E$ dan periksa tanda $V(x) - E$ di kiri serta kanan $x_t$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk osilator harmonik, tentukan $x_t = \pm\sqrt{(2n+1)\hbar/(m\omega)}$.</p>
  <h4>Batas Cakupan</h4><p>Formula koneksi Airy di sekitar titik balik dibahas pada WKB Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjembatani intuisi klasik-kuantum pada Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi gelombang wajib bernilai nol tepat di titik balik klasik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sumur Potensial Tak Hingga Satu Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan model kotak kuantum paling fundamental sebagai laboratorium uji untuk TISE, kuantisasi energi, paritas, transisi optik, dan evolusi TDSE.</p>
  <details>
  <summary><h3>A. Penyelesaian TISE dan Normalisasi dalam Kotak [0, L]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan seluruh spektrum energi dan eigenfungsi ortonormal sumur tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $E_n = \frac{n^2\pi^2\hbar^2}{2mL^2}$ dan $\psi_n(x) = \sqrt{\frac{2}{L}}\sin(\frac{n\pi x}{L})$.</p>
  <h4>Poin bahasan</h4><p>Syarat batas $\psi(0)=\psi(L)=0$; pengecualian $n=0$; normalisasi integral sinus kuadrat (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum $n = 1, 2, 3, \dots$; lebar $L$; energi dasar $E_1 = \pi^2\hbar^2/(2mL^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\psi = A\sin(kx)+B\cos(kx)$, paksa $B=0$, terapkan $\sin(kL)=0$ sehingga $k_n = n\pi/L$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung tiga energi terendah elektron dalam kotak $L = 1{,}0\text{ nm}$: $E_1 = 0{,}3760\text{ eV}$, $E_2 = 1{,}5041\text{ eV}$, $E_3 = 3{,}3843\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Sumur penghalang terhingga dikaji pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Tolok ukur pembanding bagi Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $n = 0$ sebagai keadaan dasar padahal menghasilkan $\psi \equiv 0$.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Paritas pada Sumur Simetris [-L/2, L/2]</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan penyederhanaan eigenfungsi saat titik asal digeser ke pusat kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis solusi dalam bentuk $\cos$ (genap) dan $\sin$ (ganjil) tanpa mengubah energi eigen.</p>
  <h4>Poin bahasan</h4><p>Paritas genap untuk $n = 1,3,5,\dots$ dan ganjil untuk $n = 2,4,6,\dots$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator paritas $\hat{\Pi}\psi(x) = \psi(-x)$; eigenvalue $(-1)^{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser $x' = x - L/2$ lalu identifikasi fungsi genap dan ganjil (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan lewat paritas bahwa $\langle x\rangle = 0$ dan $\langle x^3\rangle = 0$ pada $[-L/2, L/2]$.</p>
  <h4>Batas Cakupan</h4><p>Sifat paritas umum operator dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memudahkan perbandingan langsung dengan sumur hingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi $E_n$ berubah ketika titik nol koordinat digeser.</p>
  </details>
  <details>
  <summary><h3>C. Nilai Harapan, Ketidakpastian Heisenberg, dan Batas Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi, momentum, serta produk ketidakpastian untuk sebarang $n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi $\Delta x\,\Delta p$ dan menunjukkan nilainya selalu melebihi $\hbar/2$.</p>
  <h4>Poin bahasan</h4><p>$\langle x\rangle = L/2$; $\langle x^2\rangle = L^2[1/3 - 1/(2n^2\pi^2)]$; korespondensi klasik $n \gg 1$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta x = L\sqrt{\frac{1}{12} - \frac{1}{2n^2\pi^2}}$; $\Delta p = n\pi\hbar/L$; $\Delta x\,\Delta p = \frac{\hbar}{2}\sqrt{\frac{n^2\pi^2}{3} - 2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai harapan lalu ambil limit $n \to \infty$ pada $\Delta x$ menuju $L/\sqrt{12}$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi $\Delta x\,\Delta p$ untuk $n=1$ ($0{,}568\,\hbar$) dan $n=2$ ($1{,}670\,\hbar$).</p>
  <h4>Batas Cakupan</h4><p>Distribusi Wigner kotak tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Pembanding terhadap keadaan dasar Gaussian osilator harmonik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan dasar sumur tak hingga mencapai batas minimum $\hbar/2$.</p>
  </details>
  <details>
  <summary><h3>D. Transisi Optik dan Skala Spektral Nanometer</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan jarak tingkat energi sumur kuantum dengan panjang gelombang foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi dan panjang gelombang transisi $n_i \to n_f$.</p>
  <h4>Poin bahasan</h4><p>$\Delta E_{fi} = E_1(n_f^2 - n_i^2)$; aturan seleksi $\Delta n$ ganjil (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda(\text{nm}) = 1239{,}84/\Delta E(\text{eV})$; sebagai acuan balik Bab 7.F ($L=1{,}0\text{ nm}$), $\Delta E_{21}=1{,}1281\text{ eV}$, $\lambda_{21}=1099{,}1\text{ nm}$ (inframerah dekat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E_1$, kalikan $(n_f^2 - n_i^2)$, lalu konversi ke nanometer (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan lebar kotak $L$ agar transisi $1 \to 2$ menghasilkan cahaya merah $\lambda = 650\text{ nm}$ ($L \approx 0{,}769\text{ nm}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan massa efektif semikonduktor dan interaksi antar-elektron.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan studi kasus superposisi Bab 7.F.</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan $\lambda_{21} = 1099{,}1\text{ nm}$ sebagai cahaya tampak alih-alih inframerah dekat.</p>
  </details>
  <details>
  <summary><h3>E. Evolusi TDSE Paket Gelombang dan Perluasan Dinding Tiba-Tiba</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah nilai awal dinamis serta ekspansi dinding instan $L \to 2L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien proyeksi $c_n$ pada basis baru saat dinding melebar tiba-tiba.</p>
  <h4>Poin bahasan</h4><p>Hampiran mendadak $\Psi(x,0^+) = \Psi(x,0^-)$; waktu revival $T_{\text{rev}} = 4mL^2/(\pi\hbar)$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$c_n = \sqrt{2/L}\int_0^L \sin(n\pi x/L)\Psi(x,0)\,dx$; probabilitas $P_n = |c_n|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $\psi_1^{(L)}$ terhadap $\psi_n^{(2L)}$ pada rentang $[0,L]$ saja (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ekspansi $L \to 2L$ dari keadaan dasar, buktikan probabilitas berada di $n=2$ kotak baru bernilai tepat $1/2$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi lambat (adiabatik) dirujuk ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup kotak ideal dan membuka sumur berhingga Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai batas integral $[0,2L]$ dengan bentuk fungsi asal yang sebenarnya nol di $[L,2L]$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sumur Potensial Hingga dan Ekor Evanesen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari dinding keras ke sumur potensial berhingga, memunculkan penetrasi klasik-terlarang, persamaan transendental, dan batas jumlah keadaan terikat.</p>
  <details>
  <summary><h3>A. Solusi Daerah Dalam, Luar, dan Ekor Evanesen</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan solusi umum TISE pada tiga daerah ruang sumur simetris $[-a, a]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih solusi meluruh di daerah terlarang $E < V_0$ dan membuang suku eksponensial divergen.</p>
  <h4>Poin bahasan</h4><p>Energi terikat $0 < E < V_0$; panjang penetrasi $\delta = 1/\kappa$; probabilitas keberadaan di luar sumur (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$a = L/2$; $k = \sqrt{2mE}/\hbar$; $\kappa = \sqrt{2m(V_0 - E)}/\hbar$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di $|x| > a$, pakai $F e^{-\kappa|x|}$; di $|x| < a$, pisahkan genap $B\cos(kx)$ dan ganjil $A\sin(kx)$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $1/\kappa$ untuk elektron $E = 1{,}0\text{ eV}$ dalam penghalang $V_0 = 2{,}0\text{ eV}$ ($\kappa = 5{,}123\text{ nm}^{-1}$, $1/\kappa = 0{,}195\text{ nm}$).</p>
  <h4>Batas Cakupan</h4><p>Keadaan terhambur $E > V_0$ dianalisis pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan persamaan transendental Subbab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira probabilitas di luar sumur nol karena $E - V_0 < 0$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Transendental Keadaan Genap dan Ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat pencocokan logaritmik menjadi dua persamaan grafis tak berdimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $z\tan z = \sqrt{z_0^2 - z^2}$ (genap) dan $-z\cot z = \sqrt{z_0^2 - z^2}$ (ganjil).</p>
  <h4>Poin bahasan</h4><p>Variabel $z = ka$ dan $z_0 = (a/\hbar)\sqrt{2mV_0}$; perpotongan grafis; ketiadaan solusi tertutup (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kekuatan sumur $z_0 = \frac{a}{\hbar}\sqrt{2mV_0}$; identitas $k^2 + \kappa^2 = 2mV_0/\hbar^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan $\psi'(a)/\psi(a)$ di batas $x=a$ lalu kalikan dengan $a$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan persamaan genap selalu punya minimal satu akar di $(0,\pi/2)$ untuk setiap $z_0 > 0$.</p>
  <h4>Batas Cakupan</h4><p>Metode akar numerik dibahas ringkas pada Subbab 10.D.</p>
  <h4>Keterkaitan</h4><p>Mendasari hitungan jumlah keadaan terikat Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Mencari akar genap di daerah $\tan z < 0$.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Kekuatan Sumur z0 dan Jumlah Keadaan Terikat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan cacah tingkat energi terikat yang sanggup ditampung sumur berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $N = \lfloor 2z_0/\pi \rfloor + 1$ dari lebar dan kedalaman sumur.</p>
  <h4>Poin bahasan</h4><p>Ambang kemunculan keadaan baru pada $z_0 = n\pi/2$; perbandingan sumur dangkal dan dalam (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus cacah keadaan terikat $N_{\text{bound}} = \lfloor 2z_0/\pi \rfloor + 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $z_0 = (L/2\hbar)\sqrt{2mV_0}$, evaluasi $\lfloor 2z_0/\pi \rfloor + 1$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $L = 1{,}0\text{ nm}$ ($a = 0{,}5\text{ nm}$), $V_0 = 2{,}0\text{ eV}$: $z_0 = 3{,}623$, sehingga terdapat tepat **3 keadaan terikat** (2 genap, 1 ganjil).</p>
  <h4>Batas Cakupan</h4><p>Sumur 3D atau sumur 1D asimetris tidak selalu menjamin satu keadaan terikat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus proton nuklir Subbab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi lebar total $L$ dengan $2$ saat menghitung $z_0$.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus: Sumur Elektron Nanometer dan Sumur Proton Nuklir</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model sumur hingga pada dua skala energi yang terpaut enam orde besaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kedalaman minimum sumur proton nuklir untuk menampung keadaan terikat kedua.</p>
  <h4>Poin bahasan</h4><p>Perbandingan skala fm-MeV dan nm-eV; penurunan energi dasar dibanding kotak tak hingga (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Proton $m_p = 1{,}67262\times 10^{-27}\text{ kg}$; $a = 2{,}0\text{ fm}$; ambang ganjil $z_0 = \pi/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $z_0 = \pi/2$, hitung $V_{0,\min} = \frac{\pi^2\hbar^2}{8m_p a^2}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Substitusi $a = 2{,}0\text{ fm}$ menghasilkan $V_{0,\min} = 12{,}80\text{ MeV}$ untuk keadaan terikat kedua (ganjil).</p>
  <h4>Batas Cakupan</h4><p>Potensial persegi hanya pendekatan kasar terhadap potensial Woods-Saxon.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan analisis dimensi Bab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan energi dasar sumur hingga lebih tinggi daripada sumur tak hingga selebar sama.</p>
  </details>
  <details>
  <summary><h3>E. Limit V0 -> tak hingga dan Kembali ke Sumur Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi konsistensi matematis antara model Bab 10 dan Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan akar transendental menuju $z_n = n\pi/2$ saat $z_0 \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Perilaku $\cot z \to 0$ (genap) dan $\tan z \to 0$ (ganjil); meluruhnya ekor evanesen (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi orde pertama $\Delta z_n \approx -z_n/z_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\cot z = z/\sqrt{z_0^2 - z^2}$ lalu ambil limit $z_0 \gg z$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan hampiran $E_1 \approx E_1^{(\infty)}(z_0/(z_0+1))^2$ untuk $z_0 = 3{,}623$ ($0{,}231\text{ eV}$) terhadap $0{,}3760\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Hampiran panjang efektif akurat bila $z_0 \gg 1$.</p>
  <h4>Keterkaitan</h4><p>Menutup potensial persegi terikat sebelum osilator harmonik Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua tingkat energi mendekati sumur tak hingga dengan laju sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Osilator Harmonik Kuantum Satu Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan solusi TISE untuk potensial parabolik, membandingkannya dengan jembatan operator tangga, serta menunjukkan evolusi TDSE keadaan koheren.</p>
  <details>
  <summary><h3>A. Bentuk Tak Berdimensi TISE dan Polinomial Hermite</h3></summary>
  <p><strong>Catatan:</strong> Mengubah TISE osilator harmonik ke variabel skala $\xi$ dan memisahkan faktor Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Hermite dan menuliskan $\psi_n(x)$ memakai $H_n(\xi)$.</p>
  <h4>Poin bahasan</h4><p>$V(x) = \frac{1}{2}m\omega^2 x^2$; panjang $x_0 = \sqrt{\hbar/(m\omega)}$; pemotongan deret pangkat (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\xi = x/x_0$; $\varepsilon = 2E/(\hbar\omega)$; $H_0=1, H_1=2\xi, H_2=4\xi^2-2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\psi = h(\xi)e^{-\xi^2/2}$ menghasilkan $h'' - 2\xi h' + (\varepsilon-1)h = 0$ (Arfken et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi $\psi_0(x)$ dan $\psi_1(x)$ memenuhi TISE dengan energi $\frac{1}{2}\hbar\omega$ dan $\frac{3}{2}\hbar\omega$.</p>
  <h4>Batas Cakupan</h4><p>Osilator anharmonik kuartik tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan energi titik nol dan spektroskopi CO.</p>
  <h4>Kesalahan umum</h4><p>Mengira $e^{-\xi^2/2}$ saja cukup menormalisasi deret tak terpotong.</p>
  </details>
  <details>
  <summary><h3>B. Energi Titik Nol dan Tingkat Terkuantisasi Merata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan energi minimum $\frac{1}{2}\hbar\omega$ dan jarak energi tetap $\hbar\omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $E_0 = \frac{1}{2}\hbar\omega$ dari ketidakpastian Heisenberg.</p>
  <h4>Poin bahasan</h4><p>Jarak merata $\Delta E = \hbar\omega$; perbandingan $E_n \propto n$ terhadap $n^2$ pada kotak (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_n = (n + 1/2)\hbar\omega$, $n = 0, 1, 2, \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan $E(\Delta x) \approx \frac{\hbar^2}{8m(\Delta x)^2} + \frac{1}{2}m\omega^2(\Delta x)^2$ terhadap $\Delta x$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan $\psi_0$ mencapai $\Delta x\,\Delta p = \hbar/2$ dan umumnya $(n + 1/2)\hbar$.</p>
  <h4>Batas Cakupan</h4><p>Statistik termal Bose-Einstein tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Landasan aplikasi vibrasi molekul CO pada Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung indeks tingkat energi mulai $n = 1$ alih-alih $n = 0$.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Vibrasi Molekul Diatomik: Karbon Monoksida (CO)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan model osilator harmonik pada data spektroskopi vibrasi nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kuanta $\hbar\omega$ dan energi titik nol molekul CO.</p>
  <h4>Poin bahasan</h4><p>$\nu = 6{,}43\times 10^{13}\text{ Hz}$; aturan seleksi $\Delta n = \pm 1$; pita inframerah tengah (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$\hbar\omega = 0{,}2659\text{ eV}$; $E_0 = 0{,}1330\text{ eV}$; $\tilde{\nu} \approx 2145\text{ cm}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $h\nu$ ke eV lalu bagi dua untuk memperoleh $E_0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung konstanta pegas efektif CO dengan massa tereduksi $\mu \approx 6{,}857\text{ u}$ ($k \approx 1860\text{ N/m}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan anharmonisitas dan disosiasi ikatan.</p>
  <h4>Keterkaitan</h4><p>Membandingkan inframerah tengah terhadap inframerah dekat Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Memakai massa satu atom saja tanpa menghitung massa tereduksi $\mu$.</p>
  </details>
  <details>
  <summary><h3>D. Operator Tangga sebagai Jembatan Aljabar menuju TISE</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan $\hat{H}$ dengan operator penaik dan penurun $\hat{a}_\pm$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\hat{H} = \hbar\omega(\hat{a}_+\hat{a}_- + 1/2)$ dan $\psi_0$ dari $\hat{a}_-\psi_0 = 0$.</p>
  <h4>Poin bahasan</h4><p>Komutator $[\hat{a}_-, \hat{a}_+] = 1$; efisiensi perhitungan elemen matriks $\hat{x}$ dan $\hat{p}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{a}_\pm = \frac{1}{\sqrt{2\hbar m\omega}}(\mp i\hat{p} + m\omega\hat{x})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\hat{x}, \hat{p}$ dalam bentuk tangga untuk membuktikan teorema virial $\langle T\rangle = \langle V\rangle = E_n/2$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan $\hat{a}_+$ pada $\psi_0$ dan cocokkan hasilnya dengan $\psi_1$ Hermite.</p>
  <h4>Batas Cakupan</h4><p>Aljabar boson banyak mode tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membangun keadaan koheren Subbab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\hat{a}_-\hat{a}_+ + 1/2$ tanpa mengganti tanda menjadi $-1/2$.</p>
  </details>
  <details>
  <summary><h3>E. Keadaan Koheren dan Dinamika TDSE Quasi-Klasik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan osilator kuantum ke gerak harmonik klasik lewat superposisi $|\alpha\rangle$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan evolusi $|\alpha\rangle$ hanya memutar parameter menjadi $|\alpha e^{-i\omega t}\rangle$.</p>
  <h4>Poin bahasan</h4><p>Eigenkeadaan $\hat{a}_-|\alpha\rangle = \alpha|\alpha\rangle$; distribusi Poisson $P_n$; lebar $\Delta x$ konstan (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle n\rangle = |\alpha|^2$; $\langle x\rangle(t) = \sqrt{2\hbar/(m\omega)}|\alpha|\cos(\omega t - \phi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan $e^{-i\hat{H}t/\hbar}$ pada deret $|\alpha\rangle$ lalu serap $e^{-in\omega t}$ ke $\alpha^n$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $|\alpha| = 4$ ($\langle n\rangle = 16$), hitung $\Delta n = 4$ dan $\Delta n/\langle n\rangle = 25\%$.</p>
  <h4>Batas Cakupan</h4><p>Keadaan terkompresi (squeezed) hanya disinggung sebagai perluasan.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju paket Gaussian bebas Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan keadaan koheren dengan keadaan stasioner padahal pusat massanya berosilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Partikel Bebas dan Paket Gelombang Gaussian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas spektrum kontinu murni ($V=0$) dan memperlihatkan bagaimana superposisi TDSE dari gelombang bidang membentuk paket lokal yang menyebar.</p>
  <details>
  <summary><h3>A. Gelombang Bidang TISE dan Masalah Normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa solusi tunggal $e^{ikx}$ tak dapat mewakili partikel terlokalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $E(k) = \hbar^2 k^2/(2m)$ dan normalisasi delta Dirac.</p>
  <h4>Poin bahasan</h4><p>Spektrum kontinu degenerasi ganda $\pm k$; kebutuhan paket gelombang (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\int_{-\infty}^{\infty} e^{i(k-k')x}\,dx = 2\pi\delta(k-k')$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $\psi'' = -k^2\psi$ dalam bentuk eigenfungsi momentum $e^{\pm ikx}$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi $\sin(kx)$ bukan eigenfungsi momentum tunggal.</p>
  <h4>Batas Cakupan</h4><p>Box normalization tidak dirinci penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat transformasi Fourier Subbab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sin(kx)$ sebagai keadaan momentum pasti.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Fourier dan Paket Gelombang Umum</h3></summary>
  <p><strong>Catatan:</strong> Membangun solusi TDSE partikel bebas di $L^2(\mathbb{R})$ dari integral atas gelombang bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\phi(k)$ dari $\Psi(x,0)$ dan menyusun $\Psi(x,t)$.</p>
  <h4>Poin bahasan</h4><p>Invers Fourier; teorema Plancherel; $\phi(k)$ sebagai amplitudo momentum (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Psi(x,t) = \frac{1}{\sqrt{2\pi}}\int \phi(k) e^{i(kx - \omega(k)t)}\,dk$, $\omega(k) = \hbar k^2/(2m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\phi(k)$, kalikan $e^{-i\hbar k^2 t/(2m)}$, lalu transformasi balik (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan $\phi(k)$ dari fungsi kotak awal $[-a,a]$ dan amati lebar momentum $\propto 1/a$.</p>
  <h4>Batas Cakupan</h4><p>FFT diskrit diuraikan di Bab 20.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dispersi kuantum Subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\omega = ck$ untuk elektron non-relativistik.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan Fase versus Kecepatan Grup Gelombang Materi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan laju puncak fase dari laju gerak pusat paket partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $v_g = 2v_p = \hbar k_0/m = p_0/m$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $\omega(k)$; dispersi dari $\omega''(k_0) = \hbar/m$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_p = \omega/k$; $v_g = d\omega/dk$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uraikan $\omega(k)$ hingga orde dua di sekitar $k_0$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $10\text{ eV}$, hitung $v_g \approx 1{,}875\times 10^6\text{ m/s}$ dan $v_p \approx 9{,}38\times 10^5\text{ m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Dispersi relativistik ($v_p v_g = c^2$) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mendasari pelebaran Gaussian Subbab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan partikel bergerak secepat $v_p = E/p$.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran Eksak Paket Gelombang Gaussian</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan integral Fourier tertutup untuk paket Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\sigma_x(t) = \sigma_0\sqrt{1 + (t/\tau)^2}$ dan waktu penggandaan lebar.</p>
  <h4>Poin bahasan</h4><p>Waktu dispersi $\tau = 2m\sigma_0^2/\hbar$; chirp fase kuadratik; $\sigma_p$ konstan (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau = 2m\sigma_0^2/\hbar$; $t_{\text{ganda}} = \sqrt{3}\,\tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi kuadrat eksponen integral Gaussian kompleks lalu baca varians $|\Psi(x,t)|^2$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $\sigma_0 = 1{,}0\text{ nm}$, hitung $\tau = 17{,}27\text{ fs}$ dan $t_{\text{ganda}} = 29{,}92\text{ fs}$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kausalitas relativistik pada ekor paket tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Uji validitas analitis utama simulasi FFT Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira lebar paket selalu tumbuh linier sejak $t=0$.</p>
  </details>
  <details>
  <summary><h3>E. Dinamika Relasi Ketidakpastian dan Pembalikan Waktu</h3></summary>
  <p><strong>Catatan:</strong> Meninjau $\Delta x(t)\,\Delta p(t)$ serta arti pembalikan waktu $t \to -t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan paket ber-chirp negatif dapat menyusut menuju minimum pada $t = 0$.</p>
  <h4>Poin bahasan</h4><p>Produk $\frac{\hbar}{2}\sqrt{1 + (t/\tau)^2}$; simetri $\Psi^*(x,-t)$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_p = \hbar/(2\sigma_0)$ konstan sepanjang waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $-t$ ke solusi Gaussian dan amati $\sigma_x(-t)=\sigma_x(t)$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $\tau \approx 1{,}9\times 10^{19}\text{ s}$ bagi bola $1\text{ g}$ dengan $\sigma_0 = 1\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Entanglement dua partikel tidak diulas.</p>
  <h4>Keterkaitan</h4><p>Menutup potensial bebas menuju hamburan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap paket mustahil menyempit sementara waktu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Potensial Tangga, Penghalang, dan Penerowongan Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah penerowongan kuantum melalui penyelesaian TISE pada potensial tangga dan penghalang persegi panjang beserta contoh numerik presisi.</p>
  <details>
  <summary><h3>A. Refleksi dan Transmisi pada Potensial Tangga</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan hamburan stasioner 1D untuk rezim $E > V_0$ dan $E < V_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $R = [(k_1 - k_2)/(k_1 + k_2)]^2$ dan membuktikan $R=1$ saat $E<V_0$.</p>
  <h4>Poin bahasan</h4><p>Pemantulan kuantum meski $E > V_0$; penetrasi evanesen saat $E < V_0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$k_1 = \sqrt{2mE}/\hbar$; $k_2 = \sqrt{2m(E-V_0)}/\hbar$; $\kappa = \sqrt{2m(V_0-E)}/\hbar$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan $\psi$ dan $\psi'$ di $x=0$ lalu evaluasi $R=|B/A|^2$ dan $T=(k_2/k_1)|C/A|^2$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $E = 4{,}0\text{ eV}$, $V_0 = 3{,}0\text{ eV}$: $R = 1/9$ dan $T = 8/9$.</p>
  <h4>Batas Cakupan</h4><p>Tangga potensial miring tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode dua batas Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $T = |C/A|^2$ tanpa faktor $k_2/k_1$.</p>
  </details>
  <details>
  <summary><h3>B. Penerowongan Penghalang Persegi Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koefisien transmisi eksak bagi penghalang selebar $d$ dan setinggi $V_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $T^{-1} = 1 + \frac{V_0^2\sinh^2(\kappa d)}{4E(V_0 - E)}$.</p>
  <h4>Poin bahasan</h4><p>Wajib mempertahankan kedua suku $e^{\pm\kappa x}$ di dalam penghalang hingga; matriks transfer $2\times 2$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = \sqrt{2m(V_0 - E)}/\hbar$; parameter $\kappa d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks transfer melintasi $x=0$ dan $x=d$ untuk memperoleh $T = |t|^2$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $E = 1{,}0\text{ eV}$, $V_0 = 2{,}0\text{ eV}$, $d = 0{,}5\text{ nm}$: $\kappa = 5{,}123\text{ nm}^{-1}$, $\kappa d = 2{,}562$, **$T_{\text{eksak}} = 0{,}02355$**.</p>
  <h4>Batas Cakupan</h4><p>Resonansi $E > V_0$ saat $k_2 d = n\pi$ dirujuk sebagai latihan.</p>
  <h4>Keterkaitan</h4><p>Pembanding langsung bagi hampiran penghalang tebal Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Membuang suku $e^{+\kappa x}$ di dalam penghalang terbatas $[0,d]$.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan T_eksak versus Hampiran Penghalang Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas keabsahan rumus hampiran $\kappa d \gg 1$ dibandingkan nilai eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif antara $T_{\text{eksak}}$ dan $T_{\text{hamp}}$.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi $\sinh(\kappa d) \approx \frac{1}{2}e^{\kappa d}$; dominasi faktor eksponensial (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{hamp}} = \frac{16E(V_0-E)}{V_0^2}e^{-2\kappa d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan angka $1$ terhadap suku $\sinh^2$ untuk $\kappa d \gg 1$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $E = 1{,}0\text{ eV}$, $V_0 = 2{,}0\text{ eV}$, $d = 0{,}5\text{ nm}$: **$T_{\text{hamp}} = 0{,}02383$** (galat relatif $\approx 1{,}2\%$ terhadap $0{,}02355$).</p>
  <h4>Batas Cakupan</h4><p>Gagal drastis bila $\kappa d < 1$ atau $E \to V_0$.</p>
  <h4>Keterkaitan</h4><p>Landasan aplikasi STM dan peluruhan alfa Subbab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Menghapus faktor pra-eksponensial saat $E \ll V_0$.</p>
  </details>
  <details>
  <summary><h3>D. Dinamika Paket Gelombang Menabrak Penghalang (TDSE)</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi TISE dengan gambaran paket waktu nyata yang terbelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $T_{\text{paket}} = \int |\phi(k)|^2 T(k)\,dk$ dan waktu tunda Wigner.</p>
  <h4>Poin bahasan</h4><p>Interferensi di depan penghalang; seleksi spektrum komponen energi tinggi (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunda Wigner $\tau_W = \hbar\,d(\arg t)/dE$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reratakan $T(E)$ terhadap distribusi momentum $|\phi(k)|^2$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa paket sempit berenergi rata-rata di bawah $V_0$ bisa menembus lebih besar dari $T(\langle E\rangle)$.</p>
  <h4>Batas Cakupan</h4><p>Debat clock-time atodetik tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke pengujian simulasi TDSE Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penerowongan melanggar batas laju cahaya $c$.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Penerowongan: STM dan Peluruhan Alfa</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penghalang kuantum dengan teknologi STM dan fisika nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas arus STM per perubahan jarak $0{,}1\text{ nm}$.</p>
  <h4>Poin bahasan</h4><p>Arus $I \propto e^{-2\kappa d}$; model Gamow peluruhan alfa (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kerja $\Phi \approx 4{,}0\text{ eV}$ ($\kappa \approx 10{,}25\text{ nm}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $I_2/I_1 = \exp[-2\kappa\Delta d]$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat jarak ujung jarum STM bertambah $0{,}1\text{ nm}$, arus turun dengan faktor $e^{-2{,}05} \approx 0{,}129$.</p>
  <h4>Batas Cakupan</h4><p>Teori struktur pita permukaan Tersoff-Hamann tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 13 dengan WKB Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memakai massa elektron untuk partikel alfa bermassa $\approx 4\text{ u}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Potensial Delta Dirac dan Keadaan Terikat Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan $V(x) = \pm\alpha\delta(x)$ untuk memperlihatkan secara transparan keadaan terikat, hamburan, sumur ganda, dan kisi periodik.</p>
  <details>
  <summary><h3>A. Keadaan Terikat Tunggal Sumur Delta Menarik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keberadaan tepat satu keadaan terikat untuk sebarang $\alpha > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $E = -m\alpha^2/(2\hbar^2)$ dan $\psi(x)$ ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Potensial $-\alpha\delta(x)$; peluruhan $Ae^{-\kappa|x|}$; ketiadaan keadaan ganjil terikat (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = m\alpha/\hbar^2$; $E = -\hbar^2\kappa^2/(2m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan lompatan $-2\kappa A = -(2m\alpha/\hbar^2)A$ lalu normalisasikan $|A|^2/\kappa = 1$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron dengan $\alpha = 1{,}0\text{ eV}\cdot\text{nm}$, hitung $E \approx -6{,}56\text{ eV}$ dan $1/\kappa \approx 0{,}076\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Sumur delta 2D yang perlu regularisasi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Pembanding terhadap sumur hingga dangkal Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencari keadaan ganjil pada sumur delta di $x=0$.</p>
  </details>
  <details>
  <summary><h3>B. Hamburan pada Penghalang dan Sumur Delta</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan transmisi $T(E)$ yang identik bagi tanda $+$ maupun $-$ pada delta Dirac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $T = 1/[1 + m\alpha^2/(2\hbar^2 E)]$.</p>
  <h4>Poin bahasan</h4><p>Simetri terhadap tanda $\alpha$; batas $T\to 0$ saat $E\to 0$ dan $T\to 1$ saat $E\to\infty$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta = m\alpha/(\hbar^2 k)$; $t = 1/(1 \pm i\beta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi $r$ dari syarat kontinuitas dan lompatan turunan di $x=0$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan saat $E = |E_{\text{ikat}}|$, nilai $T = R = 1/2$.</p>
  <h4>Batas Cakupan</h4><p>Waktu tunda Wigner delta tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sumur delta ganda Subbab 14.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira sumur menarik selalu bebas pemantulan ($R=0$).</p>
  </details>
  <details>
  <summary><h3>C. Sumur Delta Ganda sebagai Model Ikatan Molekul</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pembelahan energi ikatan dan anti-ikatan dari dua sumur berjarak $d=2a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan solusi simetris (ikatan) dan antisimetris (anti-ikatan).</p>
  <h4>Poin bahasan</h4><p>Analogi ion $\text{H}_2^+$; munculnya keadaan kedua pada $\kappa_0 d > 1$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Genap $e^{-2\kappa a} = 2\kappa/\kappa_0 - 1$; ganjil $e^{-2\kappa a} = 1 - 2\kappa/\kappa_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan daerah $|x|>a$ dan $|x|<a$ menggunakan lompatan turunan di $x=a$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan jarak kritis munculnya keadaan ganjil ($\kappa_0 d = 1$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan tolak-menolak elektrostatik antar-inti.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan studi kasus sumur ganda Bab 21.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keadaan antisimetris memiliki energi lebih rendah.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Potensial Delta terhadap Sumur/Penghalang Persegi Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan delta sebagai limit sempit-tinggi dari penghalang persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi limit $d\to 0, V_0\to\infty$ dengan $V_0 d = \alpha$ tetap.</p>
  <h4>Poin bahasan</h4><p>Kecocokan $T(E)$ bila $kd \ll 1$ dan $E \ll V_0$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Luas potensial $\alpha = V_0 d$ ($\text{eV}\cdot\text{nm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\sinh(\kappa d) \approx \kappa d$ dalam rumus Bab 13.B (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan penghalang $V_0=10\text{ eV}, d=0{,}05\text{ nm}$ terhadap delta $\alpha=0{,}5\text{ eV}\cdot\text{nm}$ pada $E=1{,}0\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Gagal jika panjang gelombang sebanding lebar $d$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 14 ke Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menulis satuan $\alpha$ sebagai eV saja.</p>
  </details>
  <details>
  <summary><h3>E. Pratinjau Kisi Periodik: Model Kronig-Penney Delta</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan lahirnya pita energi dan celah pita padat dari barisan delta periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menafsirkan persamaan dispersi Kronig-Penney.</p>
  <h4>Poin bahasan</h4><p>Teorema Bloch $\psi(x+a) = e^{iKa}\psi(x)$; celah saat $|\text{ruas kanan}| > 1$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\cos(Ka) = \cos(ka) + P\frac{\sin(ka)}{ka}$, $P = m\alpha a/\hbar^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan matriks transfer satu sel dengan syarat Bloch (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa limit $P=0$ menghasilkan $\cos(Ka) = \cos(ka)$ tanpa celah pita.</p>
  <h4>Batas Cakupan</h4><p>Teori pita 3D berada di bidang zat padat.</p>
  <h4>Keterkaitan</h4><p>Menutup 1D dan membuka 3D pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $k$ bebas dengan bilangan gelombang Bloch $K$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Persamaan Schrödinger dalam Tiga Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas TDSE dan TISE ke tiga dimensi ruang lewat pemisahan variabel Kartesius dan bola sebagai jembatan terukur menuju Buku 28.</p>
  <details>
  <summary><h3>A. Operator Laplacian dalam Koordinat Kartesius dan Bola</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan bentuk eksplisit TISE dan TDSE dalam sistem koordinat 3D utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan $\nabla^2$ dalam Kartesius $(x,y,z)$ dan bola $(r,\theta,\phi)$.</p>
  <h4>Poin bahasan</h4><p>Peran operator $\hat{L}^2$ pada bagian angular; Jacobian volume $r^2\sin\theta\,dr\,d\theta\,d\phi$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla^2 = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2\frac{\partial}{\partial r}) - \frac{\hat{L}^2}{\hbar^2 r^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih Kartesius bila $V = V_x+V_y+V_z$ dan bola bila $V = V(r)$ (Arfken et al., 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi untuk fungsi radial murni $\psi(r)$ berlaku $\nabla^2\psi = \frac{1}{r}\frac{d^2(r\psi)}{dr^2}$.</p>
  <h4>Batas Cakupan</h4><p>Koordinat silinder dan parabolik tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Dasar pemisahan kotak 3D dan potensial sentral.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor $r^2\sin\theta$ saat normalisasi 3D.</p>
  </details>
  <details>
  <summary><h3>B. Kotak Tak Hingga 3D dan Degenerasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan munculnya degenerasi simetri dan degenerasi aksidental pada 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi dan derajat degenerasi kubus serta balok 3D.</p>
  <h4>Poin bahasan</h4><p>Energi $E_{n_x,n_y,n_z} = \frac{\pi^2\hbar^2}{2m}(\frac{n_x^2}{L_x^2}+\frac{n_y^2}{L_y^2}+\frac{n_z^2}{L_z^2})$; permutasi dan aksidental (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan kuantum $(n_x, n_y, n_z) \ge 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan $\psi = X(x)Y(y)Z(z)$ menjadi tiga TISE sumur 1D (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Tentukan degenerasi tingkat $14 E_0$ (6 kali) dan $27 E_0$ ($3^2+3^2+3^2 = 5^2+1^2+1^2$, 4 kali).</p>
  <h4>Batas Cakupan</h4><p>Kepadatan keadaan gas Fermi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Kontras terhadap ketiadaan degenerasi terikat 1D Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan degenerasi aksidental dari jumlah kuadrat berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Radial-Angular pada Potensial Sentral</h3></summary>
  <p><strong>Catatan:</strong> Merangkum $\psi(r,\theta,\phi) = R(r)Y_l^m(\theta,\phi)$ bagi sebarang potensial pusat $V(r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan radial efektif 1D untuk $u(r) = rR(r)$.</p>
  <h4>Poin bahasan</h4><p>Harmonik bola $Y_l^m$; syarat reguler $u(0)=0$; penghalang sentrifugal (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$l = 0,1,2,\dots$; $m = -l,\dots,+l$; $u(r)=rR(r)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\psi = (u/r)Y_l^m$ ke TISE bola untuk mendapat $-\frac{\hbar^2}{2m}u'' + [V(r)+\frac{\hbar^2 l(l+1)}{2mr^2}]u = Eu$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan normalisasi 3D berubah menjadi $\int_0^\infty |u(r)|^2\,dr = 1$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi Legendre dan harmonik bola penuh dialihkan ke Buku 28.</p>
  <h4>Keterkaitan</h4><p>Jembatan struktural langsung menuju Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan domain $u(r)$ hingga $-\infty$ alih-alih $r \ge 0$.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Efektif dan Penghalang Sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan makna fisik suku $\frac{\hbar^2 l(l+1)}{2mr^2}$ pada jarak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil $V_{\text{eff}}(r)$ keadaan $s$ ($l=0$) dari $p, d$ ($l \ge 1$).</p>
  <h4>Poin bahasan</h4><p>Gaya tolak sentrifugal efektif; perilaku $u(r) \propto r^{l+1}$ saat $r \to 0$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{eff}}(r) = V(r) + \frac{\hbar^2 l(l+1)}{2mr^2}$; $a_0 = 0{,}05292\text{ nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari minimum $V_{\text{eff}}(r)$ Coulomb untuk mendapatkan $r_{\min} = l(l+1)a_0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung rasio kekuatan penghalang sentrifugal $l=1$ terhadap $l=2$ ($1:3$).</p>
  <h4>Batas Cakupan</h4><p>Koreksi spin-orbit struktur halus tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi sebelum Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Menyebut energi hidrogen bergantung pada $l$ akibat penghalang sentrifugal.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Atom Hidrogen: Skala Energi dan Fase Atodetik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan skala energi dan dinamika fase TDSE hidrogen tanpa menduplikasi Buku 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $E_1, E_2, E_3$ hidrogen dan periode fase keadaan dasar.</p>
  <h4>Poin bahasan</h4><p>$E_1 = -13{,}606\text{ eV}$, $E_2 = -3{,}401\text{ eV}$, $E_3 = -1{,}512\text{ eV}$; periode fase $T_{\text{fase}}(E_1) = 304{,}0\text{ as}$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ Ry} = 13{,}605693\text{ eV}$; $T = h/|E_1| = 304{,}0\text{ as}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus Rydberg lalu hitung $T_{21} = h/|E_2 - E_1|$ untuk Lyman-alfa (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan Lyman-alfa ($\lambda_{21} \approx 121{,}5\text{ nm}$ UV) dengan sumur $1{,}0\text{ nm}$ ($1099{,}1\text{ nm}$ inframerah dekat).</p>
  <h4>Batas Cakupan</h4><p>Derivasi fungsi radial Laguerre disimpan untuk Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke faktor fase Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap atom hidrogen memiliki jumlah keadaan terikat berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Simetri, Paritas, dan Kekekalan dalam TISE dan TDSE</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum bagaimana invariansi Hamiltonian mengatur konstanta gerak TDSE serta struktur degenerasi TISE.</p>
  <details>
  <summary><h3>A. Komutator [H, A] = 0 dan Teorema Ehrenfest</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gerak nilai harapan langsung dari TDSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan konstanta gerak jika $[\hat{H},\hat{A}]=0$ dan $\partial_t\hat{A}=0$.</p>
  <h4>Poin bahasan</h4><p>$\frac{d}{dt}\langle\hat{A}\rangle = \frac{i}{\hbar}\langle[\hat{H},\hat{A}]\rangle + \langle\partial_t\hat{A}\rangle$; analog hukum Newton (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya rata-rata $-\langle\nabla V\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diferensialkan $\langle\Psi|\hat{A}|\Psi\rangle$ lalu substitusikan TDSE dan konjugatnya (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan persamaan Ehrenfest tertutup tepat untuk potensial konstan, linier, dan kuadratik.</p>
  <h4>Batas Cakupan</h4><p>Gambaran Heisenberg penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan osilasi rata-rata Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $-\langle\nabla V(x)\rangle$ dengan $-\nabla V(\langle x\rangle)$ untuk potensial nonlinear.</p>
  </details>
  <details>
  <summary><h3>B. Simetri Translasi Ruang dan Kekekalan Momentum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan homogenitas ruang dengan kekekalan momentum linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $[\hat{H},\hat{\mathbf{p}}] = 0$ saat $V$ invarian translasi.</p>
  <h4>Poin bahasan</h4><p>Generator $\hat{T}(\mathbf{a}) = e^{-i\mathbf{a}\cdot\hat{\mathbf{p}}/\hbar}$; momentum semu kisi (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$[\hat{H}, \hat{p}_x] = i\hbar\partial_x V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $[\hat{T}(\mathbf{a}),\hat{H}]\psi$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V = V(x,y)$ bebas $z$, tunjukkan hanya $p_z$ yang lestari.</p>
  <h4>Batas Cakupan</h4><p>Aljabar grup Poincaré tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat potensial periodik Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut momentum lestari meski terdapat dinding potensial statis.</p>
  </details>
  <details>
  <summary><h3>C. Simetri Inversi Paritas pada Potensial Genap</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan penyederhanaan eigenfungsi TISE ketika $V(-x) = V(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan eigenkeadaan tak terdegenerasi potensial genap berparitas pasti.</p>
  <h4>Poin bahasan</h4><p>Involusi $\hat{\Pi}^2 = \hat{I}$; pemangkasan domain ke $x \ge 0$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Eigenvalue paritas $\pm 1$ dari $\hat{\Pi}\psi(x) = \psi(-x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $[\hat{H},\hat{\Pi}]=0$ dan ketidakdegenerasian untuk mendapat $\hat{\Pi}\psi = \pm\psi$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan $\psi_1 + \psi_2$ tak berparitas pasti tetapi $\langle\hat{\Pi}\rangle$ konstan.</p>
  <h4>Batas Cakupan</h4><p>Pelanggaran paritas interaksi lemah di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap solusi degenerat potensial simetris otomatis genap atau ganjil.</p>
  </details>
  <details>
  <summary><h3>D. Simetri Rotasi dan Kekekalan Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan isotropi potensial sentral $V(r)$ dengan degenerasi magnetik $2l+1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa $2l+1$ keadaan memiliki energi sama saat $[\hat{H},\hat{\mathbf{L}}]=0$.</p>
  <h4>Poin bahasan</h4><p>Generator rotasi $\hat{R}_z(\phi)$; peran operator penaik $\hat{L}_+$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>CSCO: $\{\hat{H}, \hat{L}^2, \hat{L}_z\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $[\hat{H},\hat{L}_\pm]=0$ untuk membuktikan $\hat{L}_\pm\psi$ berenergi sama (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan efek Zeeman lemah mempertahankan $[\hat{H},\hat{L}_z]=0$ sambil memecah degenerasi.</p>
  <h4>Batas Cakupan</h4><p>Kopling spin dan Clebsch-Gordan tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan simetri Bab 15 menuju Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Mengira $L_x$ dan $L_y$ dapat diukur tajam bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Simetri Pembalikan Waktu dan Operator Anti-Uniter</h3></summary>
  <p><strong>Catatan:</strong> Membedakan simetri uniter ruang dari simetri anti-uniter pembalikan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan jika $\Psi(\mathbf{r},t)$ solusi (untuk $\mathbf{A}=0$), maka $\Psi^*(\mathbf{r},-t)$ juga solusi.</p>
  <h4>Poin bahasan</h4><p>Konjugasi kompleks; pembalikan arus $\mathbf{j}\to -\mathbf{j}$; patahnya simetri oleh medan magnet $\mathbf{B}$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Operator anti-linear $\hat{\Theta}(c\psi) = c^*\hat{\Theta}\psi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil konjugat kompleks TDSE dan ganti $t' = -t$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji transformasi pada $e^{i(kx-\omega t)}$ menjadi $e^{-i(kx+\omega t)}$.</p>
  <h4>Batas Cakupan</h4><p>Degenerasi Kramers spin setengah hanya disebut ringkas.</p>
  <h4>Keterkaitan</h4><p>Menutup simetri sebelum medan elektromagnetik Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\Psi(\mathbf{r},-t)$ tanpa konjugasi kompleks adalah solusi TDSE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Persamaan Schrödinger dengan Medan Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memasukkan kopling minimal potensial skalar $\Phi$ dan vektor $\mathbf{A}$ ke TDSE, invariansi tera lokal, arus probabilitas, dan transisi dipol.</p>
  <details>
  <summary><h3>A. Kopling Minimal dan Hamiltonian Partikel Bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan TDSE partikel bermuatan $q$ dalam medan listrik dan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti $\hat{\mathbf{p}}$ dengan $\hat{\mathbf{p}} - q\mathbf{A}$ dan menambah $q\Phi$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\mathbf{E}=-\nabla\Phi-\partial_t\mathbf{A}$, $\mathbf{B}=\nabla\times\mathbf{A}$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{H} = \frac{1}{2m}(-i\hbar\nabla - q\mathbf{A})^2 + q\Phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kembangkan kuadrat dengan menjaga urutan operator $\nabla\cdot(\mathbf{A}\Psi)$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung $[\hat{\pi}_x, \hat{\pi}_y] = i\hbar q B_z$.</p>
  <h4>Batas Cakupan</h4><p>Suku spin Pauli tidak dimasukkan.</p>
  <h4>Keterkaitan</h4><p>Mendasari invariansi tera Subbab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $\nabla\cdot\mathbf{A}=0$ tanpa menyebut tera Coulomb.</p>
  </details>
  <details>
  <summary><h3>B. Invariansi Tera Lokal (Gauge Invariance)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan TDSE tetap invarian saat potensial diubah asal fase lokal ikut bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\Psi' = e^{iq\Lambda(\mathbf{r},t)/\hbar}\Psi$.</p>
  <h4>Poin bahasan</h4><p>Transformasi $\mathbf{A}' = \mathbf{A}+\nabla\Lambda$, $\Phi' = \Phi-\partial_t\Lambda$; simetri $U(1)$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi skalar tera $\Lambda(\mathbf{r},t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan turunan tambahan $\Lambda$ menghapus perubahan $\mathbf{A}$ dan $\Phi$ (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Temukan $\Lambda = -\frac{1}{2}Bxy$ penghubung tera Landau dan tera simetris.</p>
  <h4>Batas Cakupan</h4><p>Teori tera non-Abelian tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Mendasari rapat arus invarian tera Subbab 17.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\langle\hat{\mathbf{p}}\rangle$ invarian tera.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Arus Probabilitas dalam Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Memodifikasi persamaan kontinuitas Bab 3 agar $\mathbf{j}$ invarian tera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\mathbf{j} = \frac{1}{m}\,\text{Re}[\Psi^*(-i\hbar\nabla - q\mathbf{A})\Psi]$.</p>
  <h4>Poin bahasan</h4><p>Suku paramagnetik dan diamagnetik $-\frac{q}{m}\mathbf{A}|\Psi|^2$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Arus listrik $\mathbf{J}_e = q\mathbf{j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi penurunan Bab 3.B memakai TDSE kopling minimal (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan arus cincin superkonduktor bergantung pada $(m - q\Phi_B/h)$.</p>
  <h4>Batas Cakupan</h4><p>Teori Ginzburg-Landau tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat efek Aharonov-Bohm.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus arus bebas medan saat $\mathbf{A}\neq 0$.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Dipol Listrik dan Medan Laser Bergantung Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan interaksi cahaya-materi pada batas panjang gelombang optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan tera panjang $H_{\text{int}} = -q\mathbf{r}\cdot\mathbf{E}(t)$.</p>
  <h4>Poin bahasan</h4><p>Hampiran dipol $ka_0 \ll 1$; transformasi Göppert-Mayer (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipol $\hat{\mathbf{d}} = q\hat{\mathbf{r}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\Lambda = -\mathbf{r}\cdot\mathbf{A}(t)$ saat $\mathbf{A}$ seragam (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi $ka_0 \approx 3{,}0\times 10^{-4} \ll 1$ untuk hidrogen dan laser $1099\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Transisi kuadrupol terabaikan.</p>
  <h4>Keterkaitan</h4><p>Membuka dinamika Rabi dan Fermi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hampiran dipol pada sinar-X keras.</p>
  </details>
  <details>
  <summary><h3>E. Pratinjau Efek Aharonov-Bohm dan Tingkat Landau</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan fase topologis dan kuantisasi tingkat Landau dalam medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\Delta\phi = q\Phi_B/\hbar$ dan $\hbar\omega_c$.</p>
  <h4>Poin bahasan</h4><p>Potensial vektor tak nol meski $\mathbf{B}=0$; osilator harmonik tergeser Landau (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_c = |q|B/m$; $E_n = (n+1/2)\hbar\omega_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai tera Landau dan pisahkan $e^{ik_y y}f(x)$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron dalam $B=1{,}0\text{ T}$, hitung $\hbar\omega_c \approx 1{,}158\times 10^{-4}\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Efek Hall kuantum fraksional tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan pemisahan TISE di luar potensial elektrostatik.</p>
  <h4>Kesalahan umum</h4><p>Mengira elektron di luar solenoida tak terpengaruh karena $\mathbf{B}=0$ lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Hamiltonian Bergantung Waktu dan Transisi Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas wilayah khusus TDSE murni ketika $\partial_t V \neq 0$: gambaran interaksi, Rabi, aturan emas Fermi, mendadak, dan adiabatik.</p>
  <details>
  <summary><h3>A. Kegagalan Pemisahan Variabel dan Gambaran Interaksi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan evolusi cepat bebas $\hat{H}_0$ dari gangguan $\hat{H}'(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $i\hbar\dot{c}_n = \sum_k H'_{nk}(t)e^{i\omega_{nk}t}c_k(t)$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan menghilangkan fase cepat; sifat eksak sebelum hampiran (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$H'_{nk}(t) = \langle n|\hat{H}'(t)|k\rangle$; $\omega_{nk} = (E_n-E_k)/\hbar$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi ekspansi basis $\hat{H}_0$ ke TDSE dan proyeksikan ke $\langle n|$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi saat $\hat{H}'=0$ diperoleh $\dot{c}_n = 0$.</p>
  <h4>Batas Cakupan</h4><p>Diagram Feynman orde tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Landasan Rabi (18.B) dan Fermi (18.C).</p>
  <h4>Kesalahan umum</h4><p>Lupa memfaktorkan fase $e^{-iE_nt/\hbar}$.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Dua Tingkat dan Osilasi Rabi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dinamika koheren atom dua tingkat dalam medan harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $P_{1\to 2}(t) = \frac{\Omega_R^2}{\Omega^2}\sin^2(\Omega t/2)$.</p>
  <h4>Poin bahasan</h4><p>Detuning $\Delta = \omega - \omega_{21}$; hampiran RWA; pulsa $\pi$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Omega = \sqrt{\Omega_R^2 + \Delta^2}$; $t_\pi = \pi/\Omega_R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang suku kontra-berputar dalam RWA lalu selesaikan PDB koefisien konstan (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\Omega_R = 2\pi\times 50\text{ MHz}$, hitung $t_\pi = 10{,}0\text{ ns}$ dan $P_{\max} = 0{,}5$ saat $\Delta = \Omega_R$.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran Bloch-Siegert diabaikan.</p>
  <h4>Keterkaitan</h4><p>Dasar fisis kontrol qubit kuantum.</p>
  <h4>Kesalahan umum</h4><p>Mengira populasi terus naik tanpa batas saat pulsa diperpanjang.</p>
  </details>
  <details>
  <summary><h3>C. Teori Perturbasi Orde Satu dan Aturan Emas Fermi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju transisi konstan menuju kontinu keadaan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $W_{i\to f} = \frac{2\pi}{\hbar}|H'_{fi}|^2\rho(E_f)$.</p>
  <h4>Poin bahasan</h4><p>Penyempitan fungsi $\text{sinc}^2$ ke delta Dirac; peran rapat keadaan $\rho(E_f)$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju transisi $W_{i\to f}$ ($\text{s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan persamaan orde satu lalu integrasikan terhadap energi akhir kontinu (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Verifikasi rentang waktu valid $2\pi/\omega_{fi} \ll t$ namun $|c_f|^2 \ll 1$.</p>
  <h4>Batas Cakupan</h4><p>Hamburan Raman orde dua tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan laju absorpsi linier waktu.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan emas Fermi pada dua tingkat diskrit tanpa $\rho(E_f)$.</p>
  </details>
  <details>
  <summary><h3>D. Hampiran Mendadak (Sudden Approximation)</h3></summary>
  <p><strong>Catatan:</strong> Menangani perubahan drastis Hamiltonian dalam waktu jauh lebih singkat dari skala fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan $\Psi(0^+) = \Psi(0^-)$ untuk menghitung proyeksi $P_n$.</p>
  <h4>Poin bahasan</h4><p>Kriteria $\tau_{\text{ubah}} \ll \hbar/\Delta E$; contoh peluruhan beta tritium (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_n = |\langle\psi_n^{\text{baru}}|\psi^{\text{lama}}\rangle|^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Abaikan evolusi fase selama perubahan lalu hitung kuadrat tumpang tindih (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan probabilitas elektron tritium tetap di $1s$ ion $\text{He}^+$ sebesar $(2\sqrt{2}/3)^6 \approx 70{,}2\%$.</p>
  <h4>Batas Cakupan</h4><p>Skala menengah butuh integrasi TDSE Bab 20.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan ekspansi kotak Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim energi rata-rata konstan saat perubahan mendadak.</p>
  </details>
  <details>
  <summary><h3>E. Hampiran Adiabatik dan Fase Geometris Berry</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji perubahan Hamiltonian sangat lambat dibanding celah energi internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat adiabatik dan memisahkan fase dinamik dari fase Berry.</p>
  <h4>Poin bahasan</h4><p>Teorema Born-Fock; bahaya perpotongan tingkat energi (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma_n = i\oint \langle n|\nabla_{\mathbf{R}}n\rangle\cdot d\mathbf{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansikan dalam eigenbasis sesaat $|n(t)\rangle$ dan abaikan kopling tak diagonal (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan ekspansi adiabatik $L\to 2L$ ($E=E_1/4$) versus mendadak.</p>
  <h4>Batas Cakupan</h4><p>Fase non-Abelian Wilczek-Zee tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup dinamika TDSE menuju hampiran TISE Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap proses lambat pasti adiabatik tanpa cek celah energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Metode Hampiran untuk TISE dan Masalah Tak Terpecahkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tiga metode analitis utama untuk TISE tanpa solusi tertutup: perturbasi, variasional, dan semiklasik WKB.</p>
  <details>
  <summary><h3>A. Teori Perturbasi Tak Bergantung Waktu Orde Satu dan Dua</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran energi akibat gangguan statis kecil $\lambda\hat{H}'$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan $E_n^{(1)} = \langle n^{(0)}|\hat{H}'|n^{(0)}\rangle$ dan memahami koreksi orde dua.</p>
  <h4>Poin bahasan</h4><p>Syarat $|H'_{mn}| \ll |E_n^{(0)}-E_m^{(0)}|$; kasus degenerat (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_n^{(2)} = \sum_{m\neq n}\frac{|H'_{mn}|^2}{E_n^{(0)}-E_m^{(0)}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan koefisien berpangkat $\lambda$ yang sama dalam ekspansi TISE (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kotak $[0,L]$ dengan gangguan $V_0 x/L$, hitung $E_n^{(1)} = V_0/2$ untuk semua $n$.</p>
  <h4>Batas Cakupan</h4><p>Koreksi orde tiga ke atas tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Jembatan antara sistem eksak dan komputasi Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus non-degenerat pada subruang energi sama.</p>
  </details>
  <details>
  <summary><h3>B. Metode Variasional Rayleigh-Ritz</h3></summary>
  <p><strong>Catatan:</strong> Mencari batas atas ketat bagi energi keadaan dasar $E_{\text{gs}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $E_{\text{gs}} \le \langle\psi_{\text{uji}}|\hat{H}|\psi_{\text{uji}}\rangle$.</p>
  <h4>Poin bahasan</h4><p>Pemilihan ansatz yang menghormati syarat batas dan paritas (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$E[\psi] = \langle\psi|\hat{H}|\psi\rangle / \langle\psi|\psi\rangle \ge E_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Minimalkan $E(\alpha)$ terhadap parameter variasi $\alpha$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji $\psi(x) = Ax(L-x)$ pada kotak $[0,L]$ ($10$ vs $\pi^2$, galat $1{,}3\%$).</p>
  <h4>Batas Cakupan</h4><p>Keadaan tereksitasi perlu syarat ortogonalitas.</p>
  <h4>Keterkaitan</h4><p>Banyak dipakai dalam kimia kuantum molekul.</p>
  <h4>Kesalahan umum</h4><p>Memilih fungsi uji yang diskontinu sehingga energi kinetik tak terhingga.</p>
  </details>
  <details>
  <summary><h3>C. Hampiran Semiklasik WKB dan Aturan Kuantisasi Bohr-Sommerfeld</h3></summary>
  <p><strong>Catatan:</strong> Mendekati TISE ketika potensial berubah lambat terhadap panjang gelombang lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan $\int_{x_1}^{x_2} p(x)\,dx = (n + 1/2)\pi\hbar$.</p>
  <h4>Poin bahasan</h4><p>Formula koneksi titik balik; faktor $1/2$ vs $0$ dan $3/4$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$p(x) = \sqrt{2m[E-V(x)]}$; syarat $|d\lambda/dx| \ll 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi titik balik klasik lalu integrasikan momentum lokal (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Tunjukkan WKB memberikan energi eksak bagi osilator harmonik dan kotak tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh fungsi Airy hanya dirangkum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penerowongan penghalang melengkung Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai $(n+1/2)$ bila satu sisi merupakan dinding keras vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Pemilihan Metode Hampiran Berdasarkan Skala</h3></summary>
  <p><strong>Catatan:</strong> Membangun kerangka keputusan memilih metode analitis paling efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih perturbasi, variasional, WKB, atau numerik secara tepat.</p>
  <h4>Poin bahasan</h4><p>Kriteria ukuran gangguan, kebutuhan $E_0$, dan kehalusan $V(x)$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $|H'|/\Delta E$ dan kehalusan $d\lambda/dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan uji tiga pertanyaan sebelum memulai aljabar panjang (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Pilih metode terbaik untuk $\varepsilon x^4$, atom helium, dan peluruhan alfa.</p>
  <h4>Batas Cakupan</h4><p>Analitis dan numerik saling memvalidasi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 19 ke komputasi Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan perturbasi saat gangguan sebanding celah energi.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Galat dan Perbandingan terhadap Solusi Eksak</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketepatan hampiran terhadap tolok ukur analitis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif $\eta$ dan memeriksa deret asimtotik.</p>
  <h4>Poin bahasan</h4><p>Galat energi variasional berorde $\mathcal{O}(\varepsilon^2)$ (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta = |E_{\text{hamp}} - E_{\text{eksak}}|/|E_{\text{eksak}}| \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot penurunan galat terhadap jumlah suku atau parameter ansatz (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk osilator harmonik terganggu $Fx$, tunjukkan koreksi orde dua exact $-F^2/(2m\omega^2)$.</p>
  <h4>Batas Cakupan</h4><p>Radius konvergensi deret Dyson tidak dibahas rigor.</p>
  <h4>Keterkaitan</h4><p>Budaya verifikasi sebelum Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menilai akurasi hanya dari kecilnya orde satu tanpa cek orde dua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Solusi Numerik TDSE dan TISE</h2></summary>
<p><strong>Catatan:</strong> Bab enam subbab ini menyajikan resep komputasional praktis untuk memecahkan TISE sebagai matriks eigen dan mensimulasikan TDSE secara uniter.</p>
  <details>
  <summary><h3>A. Diskritisasi Beda Hingga Laplacian untuk TISE</h3></summary>
  <p><strong>Catatan:</strong> Mengubah TISE 1D menjadi sistem matriks tridiagonal simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan beda pusat orde dua untuk $\psi''(x_j)$.</p>
  <h4>Poin bahasan</h4><p>Syarat Dirichlet ujung grid; ukuran kotak komputasi memadai (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_0 = \hbar^2/(2m\Delta x^2)$; diagonal $2t_0 + V(x_j)$, subdiagonal $-t_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\psi''(x_j) \approx (\psi_{j+1}-2\psi_j+\psi_{j-1})/\Delta x^2$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Rakit matriks $3\times 3$ untuk sumur tak hingga dengan $\Delta x = L/4$.</p>
  <h4>Batas Cakupan</h4><p>Beda hingga orde empat dan FEM tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Dasar diagonalisasi Subbab 20.B.</p>
  <h4>Kesalahan umum</h4><p>Memasang tepi grid terlalu dekat bibir sumur hingga.</p>
  </details>
  <details>
  <summary><h3>B. Diagonalisasi Matriks Tridiagonal dan Konvergensi Grid</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak energi terikat terendah dan menguji konvergensi $\Delta x \to \Delta x/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menormalisasi vektor eigen diskrit dan memeriksa orde konvergensi.</p>
  <h4>Poin bahasan</h4><p>Penurunan galat kuadratik $\propto (\Delta x)^2$ (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi_j^{\text{norm}} = \psi_j / \sqrt{\Delta x\sum |\psi_k|^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan solver tridiagonal lalu verifikasi simpul menurut Bab 8.C (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji osilator harmonik untuk $N=50, 100, 200$ dan verifikasi galat turun faktor 4.</p>
  <h4>Batas Cakupan</h4><p>Solver Lanczos 3D hanya disebut singkat.</p>
  <h4>Keterkaitan</h4><p>Inisialisasi keadaan awal TDSE.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi vektor eigen pustaka dengan $\sqrt{\Delta x}$.</p>
  </details>
  <details>
  <summary><h3>C. Skema Crank-Nicolson Uniter untuk TDSE</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan TDSE tanpa kehilangan normalisasi probabilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan unitaritas matriks propagasi Cayley.</p>
  <h4>Poin bahasan</h4><p>Perbandingan terhadap Euler eksplisit yang meledakkan norma (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{U}_{\text{CN}} = (I + \frac{i\Delta t}{2\hbar}H)^{-1}(I - \frac{i\Delta t}{2\hbar}H)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan nilai eigen $(1-i\lambda)/(1+i\lambda)$ bermodulus tepat 1 (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Buktikan Euler eksplisit menaikkan norma sebesar $1 + (E\Delta t/\hbar)^2$.</p>
  <h4>Batas Cakupan</h4><p>Di 2D/3D perlu skema ADI atau split-operator.</p>
  <h4>Keterkaitan</h4><p>Pembanding terhadap FFT Subbab 20.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekekalan norma menjamin akurasi fase saat $\Delta t$ besar.</p>
  </details>
  <details>
  <summary><h3>D. Metode Split-Operator FFT dalam Ruang Posisi-Momentum</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan evolusi kinetik dan potensial secara simetris (Strang splitting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai propagasi $e^{-iV\Delta t/(2\hbar)}\mathcal{F}^{-1}e^{-iT\Delta t/\hbar}\mathcal{F}e^{-iV\Delta t/(2\hbar)}$.</p>
  <h4>Poin bahasan</h4><p>Galat $\mathcal{O}(\Delta t^3)$ per langkah; kompleksitas $\mathcal{O}(N\log N)$ (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Grid momentum diskrit $k_m = 2\pi m/(N\Delta x)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setengah langkah $V$, FFT maju, langkah penuh $T$, FFT balik, setengah langkah $V$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan keunggulan split-operator saat $V(x,t)$ berubah waktu.</p>
  <h4>Batas Cakupan</h4><p>Pantulan tepi periodik FFT diredam dengan CAP.</p>
  <h4>Keterkaitan</h4><p>Pelengkap Crank-Nicolson untuk tumbukan penghalang.</p>
  <h4>Kesalahan umum</h4><p>Salah urut frekuensi FFT tanpa menggunakan `fftfreq`.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Kestabilan, Resolusi Fase, dan Konservasi Norma</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas aman $\Delta x$ dan $\Delta t$ dalam simulasi TDSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat $\Delta x \ll \lambda_{\min}/4$ dan $\Delta t \ll \hbar/E_{\max}$.</p>
  <h4>Poin bahasan</h4><p>Drift norma $<10^{-10}$; pencegahan aliasing (Arfken et al., 2012).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{Nyquist}} = \frac{\hbar^2}{2m}(\frac{\pi}{\Delta x})^2$ (Arfken et al., 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih minimal 8–16 titik grid per $\lambda_{\min}$ dan perubahan fase $<0{,}1\text{ rad}$ (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk elektron $E_{\max}=5{,}0\text{ eV}$, hitung batas aman $\Delta x \approx 0{,}05\text{ nm}$ dan $\Delta t \approx 0{,}013\text{ fs}$.</p>
  <h4>Batas Cakupan</h4><p>Skema adaptif orde tinggi tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pengujian Subbab 20.F.</p>
  <h4>Kesalahan umum</h4><p>Menilai simulasi hanya dari kehalusan grafik tanpa memantau drift norma.</p>
  </details>
  <details>
  <summary><h3>F. Verifikasi Solusi Numerik terhadap Benchmark Analitis</h3></summary>
  <p><strong>Catatan:</strong> Menguji integritas skrip TISE dan TDSE memakai hasil analitis bab sebelumnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun uji regresi numerik untuk osilator, Gaussian, dan terowongan.</p>
  <h4>Poin bahasan</h4><p>Benchmark: $t_{\text{ganda}} = 29{,}92\text{ fs}$ (Bab 12.D) dan $T_{\text{eksak}} = 0{,}02355$ (Bab 13.B) (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat $L^2$: $e_2(t) = \sqrt{\int |\Psi_{\text{num}} - \Psi_{\text{eksak}}|^2\,dx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva numerik dan analitis serta catat drift probabilitas (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa $T_{\text{paket}}$ sedikit berbeda dari $T_{\text{eksak}}(1{,}0\text{ eV}) = 0{,}02355$.</p>
  <h4>Batas Cakupan</h4><p>Kode penuh disediakan terpisah sebagai latihan pembaca.</p>
  <h4>Keterkaitan</h4><p>Menutup komputasi menuju sintesis Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai keluaran grafik tanpa verifikasi kasus analitis eksak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Sintesis, Peta Konseptual, dan Jembatan ke Teori Lanjut</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum dualitas TDSE dan TISE dalam kerangka keputusan terpadu, studi kasus sumur ganda, dan batas non-relativistik.</p>
  <details>
  <summary><h3>A. Matriks Perbandingan Lengkap TDSE versus TISE</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rangkuman pembeda utama antara kedua wajah persamaan Schrödinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan TDSE dan TISE pada enam dimensi analitis dan numerik.</p>
  <h4>Poin bahasan</h4><p>Bentuk PDE/ODE, syarat potensial, domain, peran waktu, sifat $\rho$, dan solver numerik (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 6 dimensi konsisten dengan Bab 1–20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan tiap dimensi dengan contoh konkret terverifikasi (Shankar, 1994).</p>
  <h4>Contoh &amp; latihan</h4><p>Jelaskan mengapa vibrasi CO memakai TISE sedangkan kontrol qubit memakai TDSE.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan matematis bab sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Acuan ringkas sebelum studi kasus Bab 21.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TISE dan TDSE adalah dua teori fisika terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Peta Alur Keputusan Penyelesaian Masalah Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alur logis dari pernyataan soal menuju teknik penyelesaian terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti jalur keputusan dari pemeriksaan $\partial_t V = 0$ sampai verifikasi.</p>
  <h4>Poin bahasan</h4><p>Cabang TDSE murni versus cabang TISE + rekonstruksi fase (Zettili, 2022).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan: Potensial $\to$ Simetri $\to$ Spektrum $\to$ Metode $\to$ Verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan bagan pada setiap soal baru sebelum menulis persamaan (Cohen-Tannoudji et al., 2019).</p>
  <h4>Contoh &amp; latihan</h4><p>Telusuri jalur untuk elektron dalam sumur yang disinari laser pulsa pendek.</p>
  <h4>Batas Cakupan</h4><p>Dirancang untuk partikel tunggal non-relativistik tanpa spin.</p>
  <h4>Keterkaitan</h4><p>Merangkum strategi Bab 5, 18, 19, dan 20.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghafal rumus kotak tak hingga untuk semua soal kuantum.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Terpadu: Penerowongan Osilatif dalam Sumur Ganda Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan TISE, paritas, penerowongan, dan superposisi TDSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode bolak-balik dari pemisahan $\Delta E = E_- - E_+$.</p>
  <h4>Poin bahasan</h4><p>Keadaan $|L\rangle, |R\rangle$; contoh inversi molekul amonia $\text{NH}_3$ (Cohen-Tannoudji et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{tun}} = h/\Delta E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evolusikan $|L\rangle$ dan buktikan pindah penuh ke $|R\rangle$ saat $t = T_{\text{tun}}/2$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk inversi $\text{NH}_3$ ($\nu = 23{,}8\text{ GHz}$), hitung $\Delta E \approx 9{,}84\times 10^{-5}\text{ eV}$ dan $T_{\text{tun}} = 42{,}0\text{ ps}$.</p>
  <h4>Batas Cakupan</h4><p>Dekohorensi lingkungan diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7, 10, 13, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap transmisi penghalang tunggal cukup menentukan periode osilasi sumur ganda.</p>
  </details>
  <details>
  <summary><h3>D. Batas Non-Relativistik dan Pratinjau Klein-Gordon serta Dirac</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas energi di mana persamaan Schrödinger wajib diganti teori relativistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $E_k/(mc^2)$ dan mengenali lahirnya persamaan Dirac.</p>
  <h4>Poin bahasan</h4><p>$m_e c^2 = 0{,}511\text{ MeV}$; $\alpha \approx 1/137$; ketiadaan spin intrinsik (Shankar, 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Lorentz $\gamma = (1 - v^2/c^2)^{-1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $E_k$ terhadap $mc^2$; jika $>10^{-3}$, koreksi relativistik signifikan (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan kotak $1{,}0\text{ nm}$ ($7{,}4\times 10^{-7}$) versus kulit dalam atom $Z=80$ ($v/c \approx 0{,}58$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Dirac penuh.</p>
  <h4>Keterkaitan</h4><p>Menempatkan Buku 27 dalam peta besar fisika modern.</p>
  <h4>Kesalahan umum</h4><p>Memakai Schrödinger non-relativistik untuk foton atau partikel ultra-relativistik.</p>
  </details>
  <details>
  <summary><h3>E. Glosarium Notasi Terpadu dan Jembatan Menuju Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar simbol utama dan transisi menuju atom hidrogen lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh prasyarat yang siap dipakai di Buku 28.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi notasi $\Psi, \psi, \hat{H}, \hat{U}, \rho, \mathbf{j}, k, \kappa, z_0, \omega_{21}, \Omega_R$ (Griffiths dan Schroeter, 2018).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta prasyarat Buku 27 $\to$ Buku 28 (harmonik bola, Legendre, Laguerre).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar simbol sebagai pemeriksa konsistensi saat membaca Buku 28 (Zettili, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Susun peta ringkas lima konsep terpenting untuk menaklukkan derivasi orbital $2p$ dan $3d$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang daftar pustaka awal dokumen.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 27 dan menyerahkan estafet ke Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembedaan huruf besar $\Psi(\mathbf{r},t)$ dan huruf kecil $\psi(\mathbf{r})$.</p>
  </details>
</details>
