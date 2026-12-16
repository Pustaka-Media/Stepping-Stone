<h1>Geometri Projektif</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> Buku "Geometri Projektif" menguraikan konsep ruang dan transformasi tanpa metrik melalui 18 bab berurutan: gagasan titik di tak hingga; bidang projektif dan garisnya; koordinat homogen; transformasi projektif; sifat yang diawetkan projektif; Teorema Desargues; Teorema Pappus; dualitas titik dan garis; konik dalam pandangan projektif; rasio silang dan maknanya; perspektif dalam melukis; titik hilang pada gambar; proyeksi sentral; geometri kamera lubang jarum; koreksi perspektif foto; projektif pada desain panggung; kajian kasus foto bangunan tinggi; serta proyek mini gambar perspektif. Buku-buku lain dalam kelompok 06. Geometri Modern yang sama — Buku 22 ("Geometri Non-Euclid Pengenalan") dan Buku 24 ("Geometri Fraktal dan Topologi Awal") — membahas pokoknya masing-masing dan tidak diulang di sini. Bahasan di luar daftar bab tersebut bukan bagian dari buku ini.</p>

<details>
<summary><h2>Bab 1: Gagasan titik di tak hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan perluasan bidang Euclid menjadi bidang projektif dengan menambahkan titik ideal di tak hingga agar setiap pasang garis sejajar berpotongan di satu titik bersama.</p>

  <details>
  <summary><h3>A. Masalah kesejajaran Euclid dan perlunya titik ideal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterbatasan kasus pengecualian pada geometri Euclid saat dua garis sejajar tidak memiliki titik potong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan motivasi geometris dan aljabar di balik penambahan titik ideal pada setiap berkas garis sejajar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus pengecualian pada perpotongan dua garis di $\mathbb{R}^2$</li>
    <li>Pengamatan visual rel kereta api yang tampak bertemu di cakrawala</li>
    <li>Gagasan Johannes Kepler dan Girard Desargues tentang titik perpotongan di tak hingga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap kelas ekuivalensi garis sejajar berarah $m$ di bidang afin $\mathbb{R}^2$, didefinisikan tepat satu titik ideal $P_\infty(m)$ sehingga dua garis sejajar berpotongan di $P_\infty(m)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memperluas perpotongan garis di $\mathbb{R}^2$:</p>
  <ul>
    <li>1. Kelompokkan garis-garis pada bidang datar berdasarkan kemiringannya (arah vektor).</li>
    <li>2. Tetapkan satu titik ideal unik bagi setiap arah yang berbeda.</li>
    <li>3. Ganti pernyataan 'dua garis berpotongan atau sejajar' menjadi pernyataan seragam: 'setiap dua garis berbeda berpotongan di tepat satu titik'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis $y = 2x + 1$ dan $y = 2x - 5$ memiliki vektor arah sama $(1, 2)$, sehingga di bidang Euclid himpunan potongnya kosong. Dengan menambahkan titik ideal $P_\infty$ berarah $(1, 2)$, kedua garis bertemu di $P_\infty$.</p>
  <ul>
    <li>Latihan 1: Apakah garis $x + 3y = 4$ dan $2x + 6y = -1$ bertemu di titik ideal yang sama dengan $y = 2x + 1$?</li>
    <li>Latihan 2: Mengapa titik ideal untuk arah timur dan arah barat dianggap sebagai satu titik yang sama, bukan dua titik berlawanan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada motivasi perluasan bidang afin datar; struktur aksiomatik lengkap bidang projektif dibahas pada Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi garis di tak hingga pada Subbab 1.B dan koordinat homogen pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik ideal memiliki koordinat Kartesius $(x,y)$ sangat besar di $\mathbb{R}^2$; titik ideal tidak berada di $\mathbb{R}^2$, melainkan ditambahkan di luar bidang afin sebagai perluasan ruang.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Projective Geometry, Bab 1; Richter-Gebert (2011), Perspectives on Projective Geometry, Bab 1.</p>
  </details>

  <details>
  <summary><h3>B. Garis di tak hingga sebagai himpunan semua titik ideal</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan garis di tak hingga $\ell_\infty$ sebagai tempat kedudukan seluruh titik ideal bidang datar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa seluruh titik ideal dari semua arah garis datar membentuk satu garis lurus tunggal $\ell_\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan seluruh titik ideal $\ell_\infty = \{P_\infty(\theta)\}$</li>
    <li>Pemetaan proyeksi pusat dari bidang datar ke bidang lain yang memetakan garis cakrawala ke garis berhingga</li>
    <li>Kesetaraan topologis $\ell_\infty$ sebagai lingkaran tertutup $\mathbb{RP}^1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan semua titik ideal pada bidang projektif real membentuk tepat satu garis $\ell_\infty$ yang memotong setiap garis afin $\ell$ di tepat satu titik idealnya $P_\infty(\ell)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memetakan garis di tak hingga ke garis berhingga pada bidang gambar:</p>
  <ul>
    <li>1. Tempatkan mata pengamat $O$ di atas bidang tanah $\pi_1$ dan pasang bidang gambar vertikal $\pi_2$ di depannya.</li>
    <li>2. Sinar dari $O$ yang sejajar bidang tanah $\pi_1$ (arah horizontal) membentuk bidang horizontal yang memotong $\pi_2$ tepat pada garis cakrawala.</li>
    <li>3. Garis cakrawala pada $\pi_2$ merupakan citra berhingga dari $\ell_\infty$ milik bidang tanah $\pi_1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto jalan raya lurus mendatar yang memanjang ke cakrawala, semua garis marka jalan sejajar bertemu di satu titik hilang pada garis cakrawala, sementara garis-garis sejajar arah lain pada bidang tanah bertemu di titik lain pada garis cakrawala yang persis sama.</p>
  <ul>
    <li>Latihan 1: Jika sebuah garis afin $L_1$ dan garis afin $L_2$ tidak sejajar, di titik manakah mereka bertemu dan apa hubungannya dengan $\ell_\infty$?</li>
    <li>Latihan 2: Mengapa dalam proyeksi bidang miring, garis cakrawala bisa jatuh di bagian atas atau bawah luar bingkai foto?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas garis di tak hingga dalam dimensi dua ($\mathbb{RP}^2$); bidang di tak hingga dalam ruang 3D disinggung singkat pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan titik ideal (Subbab 1.A) dengan struktur insidensi penuh bidang projektif di Bab 2 serta garis cakrawala di Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\ell_\infty$ sebagai lingkaran berjari-jari tak hingga di sekeliling $\mathbb{R}^2$ di mana arah $+\infty$ dan $-\infty$ terpisah; dua ujung berlawanan dari garis lurus menyatu ke satu titik ideal yang sama.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Casse (2006), Projective Geometry: An Introduction, Bab 2.</p>
  </details>

  <details>
  <summary><h3>C. Ujung berlawanan garis lurus yang menyatu</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan topologi tertutup garis projektif real $\mathbb{RP}^1$ melalui proyeksi garis melalui titik asal di $\mathbb{R}^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan mengapa garis projektif bersifat tertutup (homeomorfik dengan lingkaran $S^1$) dan membedakannya dari garis afin terbuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Model garis melalui titik asal $O$ di $\mathbb{R}^2$ yang memotong garis $y=1$ dan berputar terus melewati sumbu $x$</li>
    <li>Kontinuitas saat kemiringan berubah dari $+\infty$ melewati $0$ ke $-\infty$</li>
    <li>Perubahan sifat urutan: dari urutan linear ke urutan siklik empat titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis projektif real $\mathbb{RP}^1$ adalah ruang semua garis melalui titik asal di $\mathbb{R}^2$; setiap garis melalui $O$ berpotongan dengan $y=1$ di $(x, 1)$ kecuali garis horizontal $y=0$ yang mewakili titik tak hingga $\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara menguji kontinuitas melintasi titik tak hingga pada $y=1$:</p>
  <ul>
    <li>1. Putar sinar dari $O(0,0)$ dengan sudut $\theta$ dari $0$ hingga $\pi$.</li>
    <li>2. Saat $\theta \to 0^+$, titik potong $( \cot\theta, 1) \to +\infty$; tepat di $\theta = 0$ (atau $\pi$) berada di titik $\infty$; saat $\theta$ melewati $\pi^-$, titik potong muncul kembali dari $-\infty$.</li>
    <li>3. Karena $\theta = 0$ dan $\theta = \pi$ adalah garis yang sama melalui $O$, kedua ujung $\pm\infty$ tersambung mulus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyeksi stereografik terbalik dari garis real $x \in \mathbb{R}$ ke lingkaran $u^2 + (v-\frac{1}{2})^2 = \frac{1}{4}$ memetakan $x = 100$ ke titik sangat dekat kutub atas $(0,1)$ dari kanan dan $x = -100$ ke titik sangat dekat $(0,1)$ dari kiri, sementara titik $\infty$ mengisi tepat $(0,1)$.</p>
  <ul>
    <li>Latihan 1: Tentukan posisi titik pada lingkaran di atas untuk $x = 0, 1, -1, 10$.</li>
    <li>Latihan 2: Mengapa pada garis tertutup $\mathbb{RP}^1$, konsep 'titik $B$ berada di antara $A$ dan $C$' tidak lagi terdefinisi tanpa menyebut titik acuan keempat?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada garis projektif 1D $\mathbb{RP}^1$; struktur bidang 2D dan orientasi dibahas di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi ruang garis melalui titik asal yang menjadi inti koordinat homogen di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira garis projektif adalah lingkaran metrik berjari-jari tertentu; kesamaan dengan lingkaran hanya bersifat topologis dan insidensi, bukan panjang busur.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 1–2; Coxeter (2003), Bab 1.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan bidang afin dan bidang projektif secara insidensi</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan himpunan aksioma insidensi bidang afin $\mathbb{A}^2$ dengan bidang projektif $\mathbb{P}^2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa menghapus satu garis sembarang dari bidang projektif selalu menghasilkan bidang afin, dan sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga aksioma insidensi bidang afin (dua titik satu garis, kesejajaran Playfair, tiga titik tak kolinear)</li>
    <li>Aksioma bidang projektif: setiap dua titik menentukan satu garis, setiap dua garis berpotongan di satu titik, eksistensi kuadrilateral lengkap</li>
    <li>Operasi dehomogenisasi: $\mathbb{P}^2 \setminus \ell_\infty \cong \mathbb{A}^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah bidang projektif $\mathbb{P}^2$ memenuhi: (1) dua titik berbeda terletak pada tepat satu garis; (2) dua garis berbeda berpotongan di tepat satu titik; (3) terdapat empat titik yang tidak tiga di antaranya kolinear (bidang Fano beranggotakan 7 titik adalah contoh berhingga terkecil).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengonversi bidang afin ke projektif dan sebaliknya:</p>
  <ul>
    <li>1. Dari afin $\mathbb{A}^2$ ke projektif $\mathbb{P}^2$: tambahkan satu titik ideal untuk setiap kelas garis sejajar dan satu garis $\ell_\infty$ yang memuat semua titik ideal.</li>
    <li>2. Dari projektif $\mathbb{P}^2$ ke afin $\mathbb{A}^2$: pilih sembarang garis $\ell^*$ sebagai garis di tak hingga, lalu hapus $\ell^*$ beserta seluruh titiknya.</li>
    <li>3. Dua garis di $\mathbb{P}^2$ yang titik potongnya jatuh pada $\ell^*$ menjadi garis sejajar di $\mathbb{A}^2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bidang Fano $\mathbb{PG}(2,2)$ (7 titik, 7 garis, tiap garis memuat 3 titik), jika satu garis berisi 3 titik dihapus, tersisa $7 - 3 = 4$ titik dan $7 - 1 = 6$ garis beranggotakan 2 titik—persis membentuk bidang afin $\mathbb{AG}(2,2)$ dengan dua pasang garis sejajar!</p>
  <ul>
    <li>Latihan 1: Berapa jumlah total titik dan garis pada bidang projektif berhingga $\mathbb{PG}(2,3)$ (masing-masing garis memuat $3+1=4$ titik, total $3^2+3+1=13$ titik)?</li>
    <li>Latihan 2: Mengapa aksioma 'terdapat 4 titik tak tiga kolinear' diperlukan untuk menyingkirkan konfigurasi degenerasi satu garis?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada struktur insidensi murni tanpa koordinat aljabar (Bab 3) dan tanpa metrik eliptik (Buku 22).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan simetri penuh antara titik dan garis yang memuncak pada Prinsip Dualitas di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis $\ell_\infty$ memiliki status istimewa di dalam geometri projektif murni; di dalam $\mathbb{P}^2$, semua garis sepenuhnya setara dan $\ell_\infty$ baru muncul ketika kita memilih satu garis untuk dibuang agar kembali ke bidang afin.</p>

  <p><strong>Sumber:</strong> Casse (2006), Bab 3; Coxeter (2003), Bab 2 & 10.</p>
  </details>

  <details>
  <summary><h3>E. Mengapa konsep jarak dan sudut dilepaskan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan posisi geometri projektif di puncak hierarki transformasi Klein: hanya insidensi dan kolinearitas yang dipertahankan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sifat geometris mana yang runtuh saat bidang difoto atau diproyeksikan secara perspektif dan sifat mana yang bertahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangnya panjang segmen, rasio jarak sederhana, kesejajaran, dan besar sudut di bawah proyeksi perspektif</li>
    <li>Ketahanan kolinearitas, insidensi, derajat kurva aljabar, dan rasio silang</li>
    <li>Pembedaan antara geometri projektif (tanpa metrik) dan geometri eliptik (memiliki metrik pada $\mathbb{RP}^2$, Buku 22)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam geometri projektif murni, tidak ada fungsi jarak $d(P,Q)$ maupun sudut $\angle ABC$ yang invarian terhadap transformasi projektif $PGL(3,\mathbb{R})$; hanya sifat insidensi ($P \in \ell$), kolinearitas, dan rasio silang empat titik kolinear yang tetap sahih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menguji apakah suatu pernyataan termasuk geometri projektif:</p>
  <ul>
    <li>1. Periksa apakah pernyataan menyebut panjang, luas, sudut siku-siku, lingkaran, atau garis sejajar.</li>
    <li>2. Jika ya, cari transformasi perspektif (seperti memotret persegi miring dari samping menjadi trapesium) yang mematahkan sifat tersebut.</li>
    <li>3. Ganti sifat metrik dengan padanan projektif (misal persegi $\to$ kuadrilateral umum; lingkaran $\to$ irisan kerucut tak merosot; titik tengah $\to$ konjugat harmonik terhadap titik di tak hingga).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah persegi miring di lantai difoto dari sudut rendah akan tampak sebagai segiempat trapesium tak beraturan: panjang sisi berubah, sudut $90^\circ$ berubah menjadi lancip/tumpul, dan sisi sejajar berpotongan di titik hilang. Namun keempat sisinya tetap berupa garis lurus dan diagonalnya tetap berpotongan di satu titik!</p>
  <ul>
    <li>Latihan 1: Berikan dua contoh sifat segitiga Euclid yang hilang di geometri projektif dan satu sifat yang bertahan.</li>
    <li>Latihan 2: Bagaimana cara mendefinisikan 'titik tengah' segmen $AB$ secara projektif jika titik ideal $\infty$ pada garis $AB$ diketahui?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 1 dengan menegaskan batasan ruang lingkup Buku 23 dibanding geometri metrik Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke konstruksi ruang projektif 3D menjadi 2D pada Bab 2 dan transformasi pada Bab 4–5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira geometri projektif sama dengan geometri eliptik karena keduanya memakai ruang $\mathbb{RP}^2$; geometri eliptik menambahkan metrik jarak dan sudut dari rotasi $SO(3)$, sedangkan geometri projektif bekerja dengan grup penuh $PGL(3,\mathbb{R})$ tanpa metrik.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3 & 8; Coxeter (2003), Bab 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bidang projektif dan garisnya</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan bidang projektif real $\mathbb{RP}^2$ melalui model berkas sinar melalui titik asal di $\mathbb{R}^3$, model bola antipodal, serta sifat topologis dan kombinatorial garis di $\mathbb{RP}^2$.</p>

  <details>
  <summary><h3>A. Model berkas garis melalui titik asal di R3</h3></summary>

  <p><strong>Catatan:</strong> Membangun definisi standar $\mathbb{RP}^2$ sebagai himpunan seluruh garis lurus yang melalui titik asal $(0,0,0)$ di $\mathbb{R}^3$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan titik dan garis pada $\mathbb{RP}^2$ menjadi subruang 1-dimensi dan subruang 2-dimensi di $\mathbb{R}^3$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik projektif $\leftrightarrow$ garis melalui $O(0,0,0)$ di $\mathbb{R}^3$ (subruang 1D)</li>
    <li>Garis projektif $\leftrightarrow$ bidang melalui $O(0,0,0)$ di $\mathbb{R}^3$ (subruang 2D)</li>
    <li>Irisan dengan bidang $z=1$ memulihkan bidang afin $\mathbb{R}^2$, sedangkan bidang $z=0$ menjadi $\ell_\infty$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathbb{R}^3 \setminus \{(0,0,0)\}$, relasi ekuivalensi $\mathbf{u} \sim \lambda\mathbf{u}$ ($\lambda \in \mathbb{R} \setminus \{0\}$) mendefinisikan ruang titik $\mathbb{RP}^2$; setiap garis projektif diwakili oleh bidang $ax + by + cz = 0$ ($a,b,c$ tak semuanya nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membaca titik dan garis dalam model $\mathbb{R}^3$:</p>
  <ul>
    <li>1. Untuk menemukan garis projektif melalui dua titik berbeda $[\mathbf{u}]$ dan $[\mathbf{v}]$, hitung hasil kali silang $\mathbf{n} = \mathbf{u} \times \mathbf{v}$; bidang normal $\mathbf{n}$ adalah garisnya.</li>
    <li>2. Untuk menemukan titik potong dua garis projektif bervektor normal $\mathbf{n}_1$ dan $\mathbf{n}_2$, hitung hasil kali silang $\mathbf{p} = \mathbf{n}_1 \times \mathbf{n}_2$.</li>
    <li>3. Proyeksikan ke bidang $z=1$ dengan membagi $(x/z, y/z)$ apabila $z \neq 0$; jika $z = 0$, titik berada di $\ell_\infty$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $P$ diwakili vektor $(1, 2, 1)$ dan $Q$ diwakili $(2, 4, 1)$ (yang di bidang $z=1$ adalah $(1,2)$ dan $(2,4)$). Hasil kali silang $(1,2,1) \times (2,4,1) = (-2, 1, 0)$ menghasilkan bidang $-2x + y = 0$ (yakni garis $y = 2x$ pada $z=1$). Garis sejajarnya $y = 2x + 3$ memiliki normal $(-2, 1, 3)$, dan perpotongan keduanya adalah $(-2, 1, 0) \times (-2, 1, 3) = (3, 6, 0) \sim (1, 2, 0)$ — titik di tak hingga berarah $(1,2)$!</p>
  <ul>
    <li>Latihan 1: Cari titik potong di $\mathbb{RP}^2$ antara garis $3x - y + 2 = 0$ dan $3x - y - 5 = 0$ melalui hasil kali silang di $\mathbb{R}^3$.</li>
    <li>Latihan 2: Mengapa dua subruang 2-dimensi yang berbeda melalui titik asal di $\mathbb{R}^3$ selalu berpotongan pada tepat satu subruang 1-dimensi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model aljabar linear $\mathbb{R}^3$; penulisan koordinat homogennya dirinci pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan model analitik paling bersih untuk $\mathbb{RP}^2$ yang dipakai sepanjang buku.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa vektor $\mathbf{0} = (0,0,0)$ harus dikecualikan dari $\mathbb{RP}^2$ karena tidak menentukan garis satu dimensi di $\mathbb{R}^3$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Multiple View Geometry, Bab 2; Richter-Gebert (2011), Bab 2.</p>
  </details>

  <details>
  <summary><h3>B. Model cakram tertutup dengan identifikasi tepi berlawanan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan representasi visual $\mathbb{RP}^2$ dari belahan bola atau cakram datar yang titik-titik tepinya diidentifikasi secara antipodal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan lintas garis yang menembus tepi cakram dan muncul kembali di titik tepi berlawanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Proyeksi dari model berkas $\mathbb{R}^3$ ke bola satuan $\mathbb{S}^2$ dengan $P \sim -P$</li>
    <li>Pemadatan menjadi belahan bola utara dan proyeksi datar ke cakram tertutup $D^2$ dengan $(x,y) \sim (-x,-y)$ di tepi</li>
    <li>Visualisasi garis lurus proyeksi yang melewati tepi cakram</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap garis melalui titik asal di $\mathbb{R}^3$ memotong belahan bola tertutup $z \ge 0$ di tepat satu titik interior ($z \gt 0$) atau sepasang titik antipodal di ekuator ($z = 0$); memproyeksikan ke bidang $(x,y)$ menghasilkan cakram $x^2+y^2 \le 1$ di mana batas $x^2+y^2 = 1$ bertindak sebagai $\ell_\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara membaca lintasan garis pada model cakram $\mathbb{RP}^2$:</p>
  <ul>
    <li>1. Sebuah tali busur atau garis dalam cakram melaju hingga menyentuh titik $(x_0, y_0)$ pada lingkaran tepi.</li>
    <li>2. Dari titik antipodalnya $(-x_0, -y_0)$ di sisi seberang cakram, garis yang sama melanjutkan perjalanannya sebagai satu garis tertutup tunggal.</li>
    <li>3. Lingkaran tepi itu sendiri mewakili $\ell_\infty$ (setiap pasang titik berlawanan di tepi adalah satu titik ideal).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cakram berpusat $(0,0)$, garis horizontal $y = 0{,}5$ menyentuh tepi kanan di $(\frac{\sqrt{3}}{2}, 0{,}5)$ dan tepi kiri di $(-\frac{\sqrt{3}}{2}, 0{,}5)$. Titik antipodal dari tepi kanan adalah $(-\frac{\sqrt{3}}{2}, -0{,}5)$ sehingga garis projektif ini tergambar sebagai dua busur simetris pada $y = \pm 0{,}5$? Tepatnya di bidang $z=1$ tidak melengkung, melainkan bila diproyeksikan vertikal dari belahan bola utara ke cakram $(x,y)$, bidang miring melalui $(0,0,0)$ menjadi setengah elips yang menyentuh kedua titik antipodal di tepi!</p>
  <ul>
    <li>Latihan 1: Gambarkan secara skematis dua garis yang berpotongan di dalam cakram dan dua garis yang berpotongan tepat di lingkaran tepi.</li>
    <li>Latihan 2: Mengapa proyeksi sebuah bidang melalui pusat bola ke cakram $z=0$ berbentuk setengah elips yang ujung-ujungnya berlawanan tepat $180^\circ$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada model visual topologis cakram tanpa memakai metrik sudut bola (yang merupakan topik Buku 22 Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pembaca memahami sifat non-orientasi $\mathbb{RP}^2$ pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis yang keluar di $(1, 0)$ lalu masuk kembali di $(-1, 0)$ sambil mengira $(1,0)$ dan $(-1,0)$ adalah dua titik yang berbeda pada bidang projektif.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 2.</p>
  </details>

  <details>
  <summary><h3>C. Sifat satu sisi (non-orientasi) dan pita Mobius tersembunyi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsekuensi topologis $\mathbb{RP}^2$: memotong sepanjang satu garis tidak membelah bidang, dan lingkungan garis memuat pita Möbius.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa $\mathbb{RP}^2$ bersifat non-orientasi (*non-orientable*) serta membuktikan bahwa ia tidak dapat ditanam tanpa memotong diri sendiri di $\mathbb{R}^3$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pita Möbius sebagai lingkungan pita di sekitar satu garis projektif di $\mathbb{RP}^2$</li>
    <li>Sisa $\mathbb{RP}^2$ setelah pita Möbius dilepas adalah sebuah cakram topologis biasa</li>
    <li>Alasan mengapa 'kiri vs kanan' atau 'searah vs berlawanan jarum jam' tidak terdefinisi secara global di $\mathbb{RP}^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah garis projektif $\ell$ pada model cakram $\mathbb{RP}^2$ dipertebal menjadi pita sempit, melintasi tepi dari $(x_0, y_0)$ ke $(-x_0, -y_0)$ membalik arah tepi atas dan bawah pita—tepat membentuk pita Möbius satu sisi; komplemennya adalah satu cakram terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji orientasi lokal vs global pada $\mathbb{RP}^2$:</p>
  <ul>
    <li>1. Gambar panah melingkar kecil searah jarum jam pada selembar cakram di sekitar titik $(0{,}5, 0)$.</li>
    <li>2. Geser panah tersebut melintasi garis tepi $(1, 0) \sim (-1, 0)$ dan bawa kembali ke $(0{,}5, 0)$.</li>
    <li>3. Amati bahwa arah putaran panah telah berbalik menjadi berlawanan jarum jam karena pembalikan tanda antipodal $(x,y) \mapsto (-x,-y)$ memiliki determinan $-1$ pada arah tepi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bidang projektif, tidak ada cara konsisten mendefinisikan sisi 'atas' dan 'bawah' sebuah garis lurus tertutup. Seseorang yang berjalan lurus melintasi $\ell_\infty$ dan kembali dari sisi berlawanan tetap berada di bidang yang sama tanpa menyeberangi batas apa pun.</p>
  <ul>
    <li>Latihan 1: Hitung karakteristik Euler $\chi(\mathbb{RP}^2)$ dengan memandang $\mathbb{RP}^2$ sebagai cakram ($1$ sisi, $1$ tepi teridentifikasi separuh, $1$ simpul di dua ujung tepi? Gunakan belahan bola: $V=2/2=1$, $E=1$, $F=1 \implies \chi = 1$).</li>
    <li>Latihan 2: Mengapa dua garis di $\mathbb{RP}^2$ yang saling memotong tidak membagi bidang menjadi empat daerah terpisah seperti di bidang Euclid, melainkan hanya dua daerah?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konsekuensi geometris-insidensi non-orientasi tanpa memasuki pembahasan genus topologis lanjutan (topik Buku 24).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan implikasi fisik model cakram (Subbab 2.B) dan alasan mengapa tanda determinan transformasi projektif tidak memiliki arti orientasi global (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pita Möbius dan $\mathbb{RP}^2$ adalah objek yang sama; pita Möbius memiliki satu tepi batas, sedangkan $\mathbb{RP}^2$ adalah permukaan tertutup tanpa batas (gabungan pita Möbius dan cakram di sepanjang tepinya).</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 2.</p>
  </details>

  <details>
  <summary><h3>D. Kuadrilateral lengkap dan kuadrangel lengkap</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan dua konfigurasi dasar tanpa metrik dalam geometri projektif: kuadrangel lengkap (4 titik) dan kuadrilateral lengkap (4 garis).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar kuadrangel lengkap dan kuadrilateral lengkap serta menemukan titik-titik diagonal dan garis-garis diagonalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrangel lengkap (*complete quadrangle*): 4 titik (tak tiga kolinear) beserta 6 garis penghubungnya</li>
    <li>Tiga titik diagonal (*diagonal points*) dari perpotongan tiga pasang sisi berhadapan</li>
    <li>Kuadrilateral lengkap (*complete quadrilateral*): 4 garis (tak tiga konkuran) beserta 6 titik potongnya dan 3 garis diagonal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kuadrangel lengkap dengan empat simpul $A, B, C, D$, enam garis sisinya membentuk tiga pasang sisi berhadapan $(AB, CD)$, $(AC, BD)$, dan $(AD, BC)$ yang berpotongan di tiga titik diagonal $P, Q, R$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengkonstruksi titik diagonal dan himpunan harmonik dari kuadrangel lengkap:</p>
  <ul>
    <li>1. Gambar empat titik $A, B, C, D$ (tidak ada tiga yang segaris).</li>
    <li>2. Tarik 6 garis yang menghubungkan semua pasangan titik tersebut.</li>
    <li>3. Tandai tiga titik potong pasangan sisi berhadapan: $P = AB \cap CD$, $Q = AC \cap BD$, dan $R = AD \cap BC$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bidang Fano $\mathbb{PG}(2,2)$, empat titik tak tiga kolinear membentuk kuadrangel lengkap yang ketiga titik diagonalnya $P, Q, R$ justru kolinear! Sebaliknya, pada bidang projektif real $\mathbb{RP}^2$ (Aksioma Fano), ketiga titik diagonal kuadrangel lengkap tidak pernah kolinear, dan garis $PQ$ memotong sisi $AD$ serta $BC$ di titik-titik yang membentuk sekawan harmonik dengan $R$.</p>
  <ul>
    <li>Latihan 1: Gambar kuadrilateral lengkap dari 4 garis umum $a, b, c, d$, tandai keenam simpulnya, dan gambar ketiga garis diagonalnya.</li>
    <li>Latihan 2: Mengapa kuadrangel lengkap dan kuadrilateral lengkap saling berpasangan secara dual?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada struktur kombinatorial kuadrangel/kuadrilateral lengkap sebelum menghubungkannya dengan rasio silang harmonik pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok bangunan utama bagi konstruksi harmonik hanya dengan penggaris dan pembuktian Teorema Desargues (Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'kuadrangel lengkap' dengan segiempat biasa (4 sisi); kuadrangel lengkap wajib menyertakan kedua diagonalnya sehingga memiliki total 6 garis.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2–3; Casse (2006), Bab 3.</p>
  </details>

  <details>
  <summary><h3>E. Konstruksi hanya dengan mistar tak berskala</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kekuatan geometri projektif di mana konstruksi titik keempat harmonik dan perpanjangan garis ke titik hilang dapat dikerjakan hanya memakai penggaris lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi segmen atau menggandakan jarak secara projektif hanya menggunakan penggaris lurus (tanpa jangka dan tanpa pengukuran panjang).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi titik keempat harmonik $H(A,B; C,D)$ melalui kuadrangel lengkap</li>
    <li>Konstruksi titik tengah segmen $AB$ apabila garis di tak hingga (titik ideal $\infty$) diketahui</li>
    <li>Menggambar garis melalui titik $P$ menuju titik potong dua garis yang jatuh di luar kertas gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan tiga titik kolinear $A, B, C$ pada garis $\ell$, titik konjugat harmonik keempat $D$ diperoleh secara unik hanya dengan penggaris: pilih $E \notin \ell$ dan $F \in EC$, tarik $AE$ dan $BF$ berpotongan di $G$, tarik $AF$ dan $BE$ berpotongan di $H$, lalu $D = GH \cap \ell$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggandakan panjang segmen $AB$ atau mencari titik tengah hanya dengan penggaris:</p>
  <ul>
    <li>1. Jika diketahui satu garis sejajar $\ell' \parallel AB$ (yakni dua garis bertemu di titik ideal $\infty$), konstruksi kuadrangel lengkap dengan dua sisi melalui $\infty$ memaksa titik keempat $D$ menjadi titik tengah atau hasil pencerminan.</li>
    <li>2. Dalam aplikasi perspektif (menggambar ubin lantai persegi ke arah cakrawala), diagonal ubin secara otomatis memotong garis cakrawala pada titik hilang $45^\circ$ sehingga kedalaman ubin berikutnya dapat ditarik murni dengan penggaris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk mencari titik tengah segmen $AB$ hanya dengan penggaris bila diberikan satu garis $m \parallel AB$: ambil titik $E \notin AB, m$; tarik $EA$ dan $EB$ memotong $m$ di $P$ dan $Q$; tarik diagonal $AQ$ dan $BP$ berpotongan di $G$; tarik garis $EG$ memotong $AB$ di $M$. Karena $P, Q$ membentuk trapesium sejajar $AB$, menurut sifat diagonal trapesium $M$ tepat merupakan titik tengah $AB$!</p>
  <ul>
    <li>Latihan 1: Buktikan konstruksi titik tengah trapesium di atas memakai segitiga sebangun Euclid.</li>
    <li>Latihan 2: Mengapa jangka (untuk membuat lingkaran atau memindahkan jarak) tidak sah dalam geometri projektif murni?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi penggaris dengan bantuan titik/garis acuan; teorema Poncelet–Steiner (penggaris + satu lingkaran tetap) hanya disinggung sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kuadrangel lengkap (Subbab 2.D) dengan penerapan praktis menggambar kisi perspektif pada Bab 11–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik tengah $M$ dari $AB$ bisa ditemukan dengan penggaris saja tanpa garis acuan sejajar $m$ atau tanpa dua titik acuan lain; oleh karena transformasi projektif dapat menggeser titik tengah ke mana saja, titik $\infty$ pada garis $AB$ wajib ikut didefinisikan.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2 & 3; Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>F. Contoh berhingga: Bidang Fano dan prinsip penghitungan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan bidang projektif berhingga $\mathbb{PG}(2,q)$ khususnya Bidang Fano $\mathbb{PG}(2,2)$ untuk menguji aksioma insidensi secara diskret.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi aksioma bidang projektif pada Bidang Fano dan menghitung jumlah titik serta garis pada $\mathbb{PG}(2,q)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang Fano $\mathbb{PG}(2,2)$: $7$ titik, $7$ garis, $3$ titik per garis, $3$ garis per titik</li>
    <li>Representasi biner $\mathbb{F}_2^3 \setminus \{(0,0,0)\}$ dengan penjumlahan modulo 2</li>
    <li>Rumus umum $\mathbb{PG}(2,q)$ untuk prima/pangkat prima $q$: $q^2+q+1$ titik dan $q^2+q+1$ garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di atas medan berhingga $\mathbb{F}_q$ berunsur $q$, bidang projektif $\mathbb{PG}(2,q)$ memiliki tepat $N = \frac{q^3-1}{q-1} = q^2 + q + 1$ titik dan $q^2 + q + 1$ garis, dengan setiap garis memuat $q+1$ titik dan setiap titik dilalui $q+1$ garis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menguji aksioma pada $\mathbb{PG}(2,2)$ dengan koordinat biner:</p>
  <ul>
    <li>1. Daftarkan 7 vektor tak nol di $\mathbb{F}_2^3$: $(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1), (1,1,1)$.</li>
    <li>2. Tiga titik kolinear jika dan hanya jika jumlah biner modulo 2 mereka sama dengan $(0,0,0)$ (misal $(1,0,0) + (0,1,0) = (1,1,0)$).</li>
    <li>3. Verifikasi bahwa setiap pasang titik menghasilkan tepat satu titik ketiga (satu garis) dan setiap dua garis berbagi tepat satu titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Bidang Fano, titik $A=(1,0,0)$, $B=(0,1,0)$, $C=(0,0,1)$, dan $D=(1,1,1)$ tidak memiliki tiga titik yang kolinear. Tiga pasang sisi berhadapannya memotong di titik diagonal $(1,1,0)$, $(1,0,1)$, dan $(0,1,1)$. Penjumlahan biner ketiganya adalah $(1,1,0)+(1,0,1)+(0,1,1) \equiv (0,0,0) \pmod 2$, membuktikan bahwa di Bidang Fano ketiga titik diagonal justru segaris (melanggar Aksioma Fano)!</p>
  <ul>
    <li>Latihan 1: Tentukan semua 7 garis dalam $\mathbb{PG}(2,2)$ menggunakan aturan $a x + b y + c z \equiv 0 \pmod 2$.</li>
    <li>Latihan 2: Berapa jumlah titik, jumlah garis, dan titik per garis pada $\mathbb{PG}(2,5)$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 2 dengan catatan bahwa sisa buku berfokus pada bidang projektif real $\mathbb{RP}^2$ (di mana $1+1 \neq 0$).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan definisi abstrak bidang projektif dengan koordinat homogen (Bab 3) di atas medan selain $\mathbb{R}$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lingkaran tengah pada diagram standar Bidang Fano bukan garis lurus; garis tersebut hanyalah cara menggambar garis projektif ke-7 di bidang datar karena tujuh garis Fano tidak dapat digambar sekaligus sebagai segmen lurus di $\mathbb{R}^2$.</p>

  <p><strong>Sumber:</strong> Casse (2006), Bab 4; Coxeter (2003), Bab 10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Koordinat homogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan koordinat homogen $[x:y:z]$ untuk titik dan garis di $\mathbb{RP}^2$, operasi garis hubung dan titik potong lewat hasil kali silang, serta konversi ke koordinat afin.</p>

  <details>
  <summary><h3>A. Representasi titik [x : y : z] dan kelas ekuivalensi skala</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan koordinat homogen titik sebagai kelas ekuivalensi vektor tak nol $(x, y, z) \in \mathbb{R}^3 \setminus \{\mathbf{0}\}$ di bawah perkalian skalar tak nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan koordinat homogen dari titik berhingga maupun titik ideal serta menguji kesamaan dua representasi titik homogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi titik homogen $\mathbf{p} = [x : y : z]$ dengan $\lambda \neq 0 \implies [\lambda x : \lambda y : \lambda z] = [x : y : z]$</li>
    <li>Pemetaan afin ke homogen: $(u, v) \mapsto [u : v : 1]$</li>
    <li>Titik ideal pada $\ell_\infty$: $[x : y : 0]$ dengan $(x,y) \neq (0,0)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua vektor koordinat homogen $\mathbf{p}_1 = [x_1:y_1:z_1]$ dan $\mathbf{p}_2 = [x_2:y_2:z_2]$ menyatakan titik projektif yang sama jika dan hanya jika $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$ (atau $\mathbf{p}_1 = \lambda\mathbf{p}_2$ untuk suatu $\lambda \neq 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengonversi dan membandingkan titik homogen:</p>
  <ul>
    <li>1. Untuk mengubah titik Kartesius $(u, v)$ ke homogen, tambahkan komponen ketiga $1$: $[u : v : 1]$ (atau kalikan skalar apa saja agar bebas pecahan, misal $(1/2, -3/4) \mapsto [2 : -3 : 4]$).</li>
    <li>2. Untuk mengubah $[x : y : z]$ ke Kartesius: jika $z \neq 0$, bagi dengan $z$ menjadi $(x/z, y/z)$; jika $z = 0$, titik berada di tak hingga dengan arah $(x, y)$.</li>
    <li>3. Untuk menguji apakah $[x_1:y_1:z_1] = [x_2:y_2:z_2]$, periksa semua rasio komponen atau hitung $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $[6 : -9 : 3]$ menyatakan titik yang sama dengan $[2 : -3 : 1]$ maupun $[-4 : 6 : -2]$, yakni titik $(2, -3)$ pada bidang afin $z=1$. Sementara $[3 : -4 : 0]$ tidak memiliki padanan di $\mathbb{R}^2$ karena $z=0$; ia menyatakan titik di tak hingga dari berkas garis dengan vektor arah $(3, -4)$ (gradien $-4/3$).</p>
  <ul>
    <li>Latihan 1: Nyatakan titik Kartesius $(\frac{2}{3}, -\frac{5}{6})$ dalam koordinat homogen bilangan bulat terkecil.</li>
    <li>Latihan 2: Tentukan apakah $[2 : -4 : 6]$ dan $[-1 : 2 : -3]$ mewakili titik yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koordinat homogen titik di $\mathbb{RP}^2$ sebelum memperkenalkan koordinat garis pada Subbab 3.B.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah model geometris $\mathbb{R}^3$ (Bab 2.A) menjadi representasi komputasional yang siap digunakan untuk matriks transformasi (Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis titik $[0 : 0 : 0]$ sebagai titik asal; $(0,0,0)$ dilarang dalam koordinat homogen karena titik asal bidang afin $z=1$ adalah $[0 : 0 : 1]$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan garis homogen [a : b : c] dan syarat insidensi</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan garis lurus $ax + by + cz = 0$ sebagai vektor koefisien homogen $\mathbf{l} = [a : b : c]^T$ dan kondisi insidensi $\mathbf{l}^T \mathbf{p} = 0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan koordinat homogen sebuah garis, menguji apakah sebuah titik terletak pada garis, dan mengidentifikasi persamaan $\ell_\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi garis $ax + by + cz = 0$ sebagai $\mathbf{l} = [a : b : c]^T$</li>
    <li>Syarat titik $\mathbf{p}$ terletak pada garis $\mathbf{l}$: $\mathbf{l} \cdot \mathbf{p} = ax + by + cz = 0$</li>
    <li>Persamaan garis di tak hingga: $z = 0 \iff \mathbf{l}_\infty = [0 : 0 : 1]^T$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah titik $\mathbf{p} = [x:y:z]$ berada pada garis $\mathbf{l} = [a:b:c]^T$ jika dan hanya jika hasil kali skalar $\mathbf{l}^T\mathbf{p} = ax + by + cz = 0$; sifat ini invarian terhadap perkalian skalar tak nol pada $\mathbf{l}$ maupun $\mathbf{p}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengubah persamaan garis Kartesius ke koordinat homogen:</p>
  <ul>
    <li>1. Tulis garis dalam bentuk standar $au + bv + c = 0$.</li>
    <li>2. Homogenkan suku konstanta dengan mengalikan $z$ (substitusi $u = x/z, v = y/z$ dan kalikan $z$): $ax + by + cz = 0$.</li>
    <li>3. Ekstrak vektor kolom $\mathbf{l} = [a : b : c]^T$; untuk menguji titik $\mathbf{p}$, hitung $ax + by + cz$ dan periksa apakah hasilnya $0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Garis Kartesius $y = 2u - 5$ ditulis $2u - v - 5 = 0$, sehingga persamaan homogennya $2x - y - 5z = 0$ dengan vektor garis $\mathbf{l} = [2 : -1 : -5]^T$. Titik $(3, 1) \mapsto [3:1:1]$ memenuhi $2(3) - 1(1) - 5(1) = 0$ (terletak pada garis). Titik idealnya diperoleh saat $z=0$: $2x - y = 0 \implies [1 : 2 : 0]$.</p>
  <ul>
    <li>Latihan 1: Tentukan koordinat homogen garis $3u + 4v = 12$ serta titik potongnya dengan $\mathbf{l}_\infty = [0 : 0 : 1]^T$.</li>
    <li>Latihan 2: Mengapa matriks simetris antara $[x:y:z]$ dan $[a:b:c]^T$ dalam persamaan $ax + by + cz = 0$ langsung memunculkan prinsip dualitas?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada garis di $\mathbb{RP}^2$; perumuman ke bidang di $\mathbb{RP}^3$ (4 komponen) dibahas saat membahas kamera di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi koordinat titik (Subbab 3.A) dan menyediakan alat hitung insidensi untuk Subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menghomogenkan suku konstanta $c$ sehingga keliru menguji titik $[2:4:2]$ atau menulis garis sejajar sumbu tanpa faktor $z$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>C. Garis melalui dua titik dan titik potong dua garis via cross product</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan hasil kali silang vektor 3D untuk menyatukan perhitungan garis hubung dua titik dan titik potong dua garis dalam satu operasi simetris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persamaan garis melalui dua titik dan titik potong dua garis (termasuk garis sejajar) menggunakan $\mathbf{u} \times \mathbf{v}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis melalui $\mathbf{p}_1$ dan $\mathbf{p}_2$: $\mathbf{l} = \mathbf{p}_1 \times \mathbf{p}_2$</li>
    <li>Titik potong dua garis $\mathbf{l}_1$ dan $\mathbf{l}_2$: $\mathbf{p} = \mathbf{l}_1 \times \mathbf{l}_2$</li>
    <li>Uji kolinearitas 3 titik / konkurensi 3 garis dengan determinan $3\times 3$: $\det([\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3]) = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\mathbf{p}_1 \cdot (\mathbf{p}_1 \times \mathbf{p}_2) = 0$ dan $\mathbf{p}_2 \cdot (\mathbf{p}_1 \times \mathbf{p}_2) = 0$, maka $\mathbf{l} = \mathbf{p}_1 \times \mathbf{p}_2$ adalah garis unik melalui $\mathbf{p}_1, \mathbf{p}_2$; secara dual, $\mathbf{p} = \mathbf{l}_1 \times \mathbf{l}_2$ adalah titik potong unik $\mathbf{l}_1$ dan $\mathbf{l}_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung seragam untuk garis dan perpotongan:</p>
  <ul>
    <li>1. Masukkan kedua titik (atau kedua garis) sebagai vektor 3 komponen homogen.</li>
    <li>2. Hitung hasil kali silang $\mathbf{a} \times \mathbf{b} = (a_2 b_3 - a_3 b_2,\; a_3 b_1 - a_1 b_3,\; a_1 b_2 - a_2 b_1)$.</li>
    <li>3. Sederhanakan faktor persekutuan bila perlu; untuk menguji apakah 3 titik segaris atau 3 garis berpotongan di satu titik, hitung determinan matriks $3\times 3$-nya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cari titik potong garis $2x - y + 3z = 0$ ($\mathbf{l}_1 = [2:-1:3]$) dan garis sejajarnya $2x - y - 7z = 0$ ($\mathbf{l}_2 = [2:-1:-7]$). Hasil kali silang: $\mathbf{l}_1 \times \mathbf{l}_2 = ((-1)(-7)-(3)(-1),\; (3)(2)-(2)(-7),\; (2)(-1)-(-1)(2)) = (10, 20, 0) \sim [1 : 2 : 0]$, langsung menghasilkan titik ideal berarah $(1,2)$ tanpa pembagian nol!</p>
  <ul>
    <li>Latihan 1: Gunakan hasil kali silang untuk menemukan persamaan garis yang melalui $[1:2:1]$ dan titik ideal $[3:-1:0]$.</li>
    <li>Latihan 2: Uji menggunakan determinan $3\times 3$ apakah tiga garis $x+y-2z=0$, $2x-y-z=0$, dan $x-2y+z=0$ berpotongan di satu titik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada aljabar 3-vektor untuk geometri linear di $\mathbb{RP}^2$ tanpa membahas konik (Bab 9).</p>

  <h4>Keterkaitan</h4>
  <p>Menggantikan penyelesaian sistem persamaan linear terpisah dengan satu operasi vektor yang langsung berlaku baik di bidang berhingga maupun di $\ell_\infty$.</p>

  <h4>Kesalahan umum</h4>
  <p>Bingung ketika determinan atau hasil kali silang bernilai nol; $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$ hanya terjadi bila kedua titik identik (atau kedua garis identik), bukan karena garisnya sejajar.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
  </details>

  <details>
  <summary><h3>D. Konversi bolak-balik koordinat afin dan homogen</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan aturan proyeksi perspektif (dehomogenisasi) dan pengangkatan ke $\mathbb{R}^3$ serta penanganan kasus $z \approx 0$ pada komputasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi koordinat dari $\mathbb{R}^2$ ke $\mathbb{RP}^2$ dan sebaliknya secara aman, termasuk menangani titik yang sangat dekat dengan $\ell_\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengangkatan afin $\to$ homogen: $(x, y) \mapsto [x : y : 1]$</li>
    <li>Dehomogenisasi homogen $\to$ afin: $[X : Y : Z] \mapsto (X/Z, Y/Z)$ untuk $Z \neq 0$</li>
    <li>Stabilitas numerik: mengapa menyimpan koordinat homogen menghindari luapan (*overflow*) saat titik mendekati cakrawala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $\pi: \mathbb{R}^3 \setminus \{Z=0\} \to \mathbb{R}^2$ oleh $\pi(X,Y,Z) = (X/Z, Y/Z)$ adalah proyeksi perspektif ke bidang $Z=1$; saat $Z \to 0$ pada komputasi grafis/visi komputer, nilai $|X/Z|$ membengkak tak terbatas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Praktik aman konversi koordinat dalam perhitungan dan perangkat lunak:</p>
  <ul>
    <li>1. Lakukan seluruh komposisi transformasi matriks dan perhitungan titik potong di dalam koordinat homogen $[X : Y : Z]$ terlebih dahulu.</li>
    <li>2. Hanya lakukan pembagian $X/Z$ dan $Y/Z$ di langkah paling akhir saat memplot ke layar piksel.</li>
    <li>3. Sebelum membagi, periksa $|Z| \gt \varepsilon$ (misal $10^{-12}$); jika $|Z| \le \varepsilon$, perlakukan titik sebagai titik ideal di cakrawala alih-alih membagi nol.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik potong dua garis hampir sejajar $y = 1{,}0000x$ dan $y = 1{,}0001x + 1$ dalam homogen adalah $[1 : -1 : 0] \times [1{,}0001 : -1 : 1]$... mari hitung $[1:-1:0] \times [1{,}0001:-1:1] = (-1, -1, 0{,}0001) \sim [-10000 : -10000 : 1]$. Pada koordinat homogen angkanya tetap berukuran wajar $(-1, -1, 10^{-4})$ dan aman diteruskan ke transformasi matriks berikutnya sebelum dibagi.</p>
  <ul>
    <li>Latihan 1: Ubah titik homogen $[4 : -6 : 0{,}5]$ dan $[3 : 5 : -2]$ ke koordinat Kartesius $(x, y)$.</li>
    <li>Latihan 2: Mengapa dalam grafika komputer (OpenGL/Vulkan) vektor posisi 3D disimpan sebagai 4 komponen $(X,Y,Z,W)$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada koordinat homogen 2D (3 komponen) dan penghindaran pembagian nol; matriks kamera $3\times 4$ dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan landasan aljabar untuk operasi perkalian matriks transformasi projektif pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan normalisasi $Z=1$ di tengah rangkaian transformasi sehingga kehilangan titik ideal atau memicu pembagian nol prematur.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Shirley & Marschner, Fundamentals of Computer Graphics.</p>
  </details>

  <details>
  <summary><h3>E. Koordinat barisentrik dan keterkaitannya dengan homogen</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan koordinat barisentrik terhadap sebuah segitiga acuan sebagai pilihan basis khusus bagi koordinat homogen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan koordinat barisentrik sebuah titik terhadap tiga simpul segitiga dan melihat kesamaannya dengan basis projektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis standar $\mathbf{e}_1=[1:0:0], \mathbf{e}_2=[0:1:0], \mathbf{e}_3=[0:0:1]$ dan titik satuan $[1:1:1]$ sebagai pembentuk kerangka projektif</li>
    <li>Koordinat barisentrik $(\alpha : \beta : \gamma)$ sebagai kombinasi linear $\alpha A + \beta B + \gamma C$</li>
    <li>Garis di tak hingga dalam koordinat barisentrik: $\alpha + \beta + \gamma = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik pada bidang projektif dapat dinyatakan sebagai kombinasi linear $\mathbf{p} = \alpha\mathbf{v}_1 + \beta\mathbf{v}_2 + \gamma\mathbf{v}_3$ dari tiga titik tak kolinear $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$; bobot $[\alpha : \beta : \gamma]$ adalah koordinat homogennya dalam basis segitiga tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mencari koordinat titik berat, titik dalam, dan garis tak hingga dalam koordinat barisentrik:</p>
  <ul>
    <li>1. Titik simpul segitiga acuan selalu berkoordinat $[1:0:0]$, $[0:1:0]$, $[0:0:1]$.</li>
    <li>2. Titik berat (centroid) memiliki bobot sama $[1:1:1]$, dan garis sisi segitiga adalah $\alpha=0, \beta=0, \gamma=0$.</li>
    <li>3. Titik berada di garis tak hingga afin apabila jumlah bobotnya $\alpha + \beta + \gamma = 0$ (karena koordinat $z$ gabungan bernilai nol).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam segitiga $ABC$, titik tengah sisi $BC$ memiliki koordinat barisentrik $[0 : 1 : 1]$, dan garis berat dari $A$ ke titik tengah $BC$ memiliki persamaan $\beta - \gamma = 0$ (yakni $\beta = \gamma$). Ketiga garis berat ($\beta=\gamma, \gamma=\alpha, \alpha=\beta$) otomatis berpotongan di $[1:1:1]$.</p>
  <ul>
    <li>Latihan 1: Cari koordinat barisentrik titik potong antara garis $\alpha + 2\beta + 3\gamma = 0$ dengan garis tak hingga $\alpha + \beta + \gamma = 0$.</li>
    <li>Latihan 2: Mengapa empat titik (tiga simpul plus satu titik satuan $[1:1:1]$) dibutuhkan untuk mengunci sistem koordinat homogen secara unik?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 3 tanpa membahas koordinat trilinear metrik (yang bergantung pada panjang sisi $a,b,c$).</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar gagasan bahwa 4 titik tak tiga kolinear menentukan transformasi projektif unik pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koordinat barisentrik harus selalu dinormalisasi $\alpha+\beta+\gamma = 1$; normalisasi tersebut hanya berlaku pada titik afin berhingga dan gagal pada titik ideal yang jumlahnya nol.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3; Coxeter (2003), Bab 11.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Transformasi projektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas homografi (kolineasi) $PGL(3,\mathbb{R})$, derajat kebebasan, Teorema Dasar Geometri Projektif (4 pasang titik), algoritma Direct Linear Transform (DLT), serta hierarki transformasi.</p>

  <details>
  <summary><h3>A. Pemetaan linear pada koordinat homogen dan grup PGL(3, R)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan transformasi projektif (homografi) sebagai matriks invertible $3\times 3$ pada koordinat homogen hingga kelipatan skalar tak nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan matriks homografi $H$ pada titik dan garis, serta membuktikan bahwa garis lurus selalu dipetakan ke garis lurus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi homografi titik: $\mathbf{p}' = H\mathbf{p}$ dengan $H \in GL(3,\mathbb{R})$ (atau $PGL(3,\mathbb{R})$)</li>
    <li>Derajat kebebasan: $9 - 1 = 8$ parameter bebas karena $\lambda H$ identik dengan $H$</li>
    <li>Hukum transformasi garis: $\mathbf{l}' = H^{-T}\mathbf{l}$ agar $\mathbf{l}'^T\mathbf{p}' = \mathbf{l}^T H^{-1} H \mathbf{p} = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah matriks $3\times 3$ tak singular $H$ menginduksi pemetaan bijektif pada $\mathbb{RP}^2$ yang mengawetkan kolinearitas; apabila titik bertransformasi via $\mathbf{p}' = H\mathbf{p}$, maka vektor garis bertransformasi via $\mathbf{l}' = (H^{-1})^T\mathbf{l}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mentransformasikan titik dan garis dengan matriks homografi $H$:</p>
  <ul>
    <li>1. Untuk titik $\mathbf{p}$, kalikan langsung $\mathbf{p}' = H\mathbf{p}$, lalu dehomogenkan bila perlu.</li>
    <li>2. Untuk garis $\mathbf{l}$, hitung invers transpos $H^{-T} = (H^{-1})^T$, lalu kalikan $\mathbf{l}' = H^{-T}\mathbf{l}$.</li>
    <li>3. Verifikasi insidensi: pastikan $\mathbf{l}'^T\mathbf{p}' = 0$ bila semula $\mathbf{l}^T\mathbf{p} = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan $H = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0{,}5 & 1 \end{pmatrix}$. Titik $(2, 2) \mapsto [2:2:1]$ dipetakan ke $[2 : 2 : 0{,}5(2)+1] = [2:2:2] = (1, 1)$, sedangkan garis horizontal $y = 2$ ($\mathbf{l} = [0 : 1 : -2]^T$) tetap atau berubah? Hitung $H^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -0{,}5 & 1 \end{pmatrix}$, maka $H^{-T}\mathbf{l} = [0 : 1 - 0{,}5(-2) : -2]^T = [0 : 2 : -2]^T$, yaitu garis $y = 1$ — cocok dengan titik $(1,1)$!</p>
  <ul>
    <li>Latihan 1: Tentukan bayangan garis di tak hingga $\mathbf{l}_\infty = [0:0:1]^T$ di bawah matriks $H$ di atas (garis hilang *vanishing line*!).</li>
    <li>Latihan 2: Mengapa matriks $H$ wajib memiliki determinan tak nol ($\det H \neq 0$)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi aljabar homografi 2D; dekomposisi menjadi subgrup afin/euclid dibahas pada Subbab 4.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan koordinat homogen Bab 3 untuk membangun grup transformasi utama Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan vektor garis $\mathbf{l}$ dengan $H$ (seperti titik) alih-alih dengan $H^{-T}$; kesalahan ini membuat titik pada garis asal tidak lagi jatuh di garis bayangan.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Perspektivitas dan projektivitas antara dua garis</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari proyeksi pusat (*perspectivity*) antara dua garis yang berbeda serta komposisinya (*projectivity*).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi perspektivitas dengan pusat $O$ antara dua garis serta membedakan perspektivitas tunggal dari projektivitas umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi perspektivitas $\ell \overset{O}{\doublebarwedge} \ell'$: pemetaan titik $P \in \ell$ ke $P' = OP \cap \ell'$</li>
    <li>Titik potong $\ell \cap \ell'$ selalu merupakan titik tetap pada perspektivitas tunggal</li>
    <li>Teorema komposisi: setiap projektivitas antar dua garis adalah komposisi paling banyak dua perspektivitas (atau tiga pada garis yang sama)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah perspektivitas antara $\ell$ dan $\ell'$ berpusat $O \notin \ell, \ell'$ mengawetkan titik persekutuan $\ell \cap \ell'$; sebaliknya, suatu projektivitas $\tau: \ell \to \ell'$ adalah komposisi berhingga perspektivitas yang bebas memindahkan titik potong $\ell \cap \ell'$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengenali apakah pemetaan dua garis adalah perspektivitas tunggal:</p>
  <ul>
    <li>1. Periksa tiga pasang titik bersesuaian $(A, A'), (B, B'), (C, C')$ pada $\ell$ dan $\ell'$.</li>
    <li>2. Jika garis $AA', BB', CC'$ berpotongan di satu titik pusat $O$ (atau jika titik potong $\ell \cap \ell'$ dipetakan ke dirinya sendiri), pemetaan adalah perspektivitas tunggal.</li>
    <li>3. Jika tidak konkuran, pemetaan adalah komposisi dari minimal dua perspektivitas (dan terkait langsung dengan Teorema Pappus di Bab 7).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sumbu $x$ ($y=0$) dan garis $y=2$, pemetaan dari pusat $O(0, 4)$ memetakan titik $(x, 0)$ ke titik potong garis $(0,4)-(x,0)$ dengan $y=2$, yakni $(x/2, 2)$. Di sini titik di tak hingga $[1:0:0]$ pada kedua garis saling memetakan diri, dan semua sinar melewati $O(0,4)$.</p>
  <ul>
    <li>Latihan 1: Cari pusat perspektivitas $O$ yang memetakan $(0,0) \mapsto (0,2)$, $(2,0) \mapsto (1,2)$, dan $(4,0) \mapsto (2,2)$.</li>
    <li>Latihan 2: Mengapa proyeksi sebuah foto miring ke foto miring lain melalui kamera tetap sama dengan proyeksi perspektif antar bidang, sedangkan memetakan garis ke dirinya sendiri umumnya butuh lebih dari satu pusat?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perspektivitas 1D antar garis sebagai dasar konseptual rasio silang dan Teorema Desargues/Pappus.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep perspektif gambar (Bab 1) dengan Teorema Dasar pada Subbab 4.C dan Teorema Pappus pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua projektivitas antar dua garis memiliki satu titik pusat sinar tunggal $O$; proyeksi berantai melalui dua cermin atau dua kamera umumnya tidak memiliki satu pusat tunggal.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 3–4; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Dasar Geometri Projektif dan empat pasang titik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa sebuah transformasi projektif pada $\mathbb{RP}^2$ ditentukan secara unik oleh bayangan empat titik (tak tiga kolinear).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah empat titik korespondensi cukup untuk mengunci homografi dan membangun matriksnya melalui titik satuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Dasar (1D): tiga pasang titik kolinear menentukan projektivitas unik pada garis</li>
    <li>Teorema Dasar (2D): empat pasang titik (posisi umum: tak tiga kolinear) menentukan tepat satu homografi $H \in PGL(3,\mathbb{R})$</li>
    <li>Konstruksi lewat kerangka basis standar $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1+\mathbf{e}_2+\mathbf{e}_3$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan empat titik $\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3, \mathbf{p}_4$ di $\mathbb{RP}^2$ (tak tiga kolinear) dan empat titik bayangan $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3, \mathbf{q}_4$ (tak tiga kolinear), terdapat tepat satu $H \in PGL(3,\mathbb{R})$ dengan $H\mathbf{p}_i = \lambda_i\mathbf{q}_i$ ($i=1,2,3,4$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konstruksi eksak matriks $H$ dari 4 pasang titik (metode dua langkah):</p>
  <ul>
    <li>1. Selesaikan $\alpha\mathbf{p}_1 + \beta\mathbf{p}_2 + \gamma\mathbf{p}_3 = \mathbf{p}_4$ (sistem linear $3\times 3$); bentuk matriks $M_1 = [\alpha\mathbf{p}_1,\; \beta\mathbf{p}_2,\; \gamma\mathbf{p}_3]$ yang memetakan basis standar dan $[1:1:1]^T$ ke $\mathbf{p}_1, \dots, \mathbf{p}_4$.</li>
    <li>2. Lakukan hal sama untuk titik target $\mathbf{q}_1, \dots, \mathbf{q}_4$ membentuk $M_2 = [\alpha'\mathbf{q}_1,\; \beta'\mathbf{q}_2,\; \gamma'\mathbf{q}_3]$.</li>
    <li>3. Homografi uniknya adalah $H = M_2 M_1^{-1}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hitung $H$ yang memetakan persegi satuan $(0,0), (1,0), (0,1), (1,1)$ ke $(0,0), (2,0), (0,2), (1,1)$ (layang-layang perspektif!). Untuk asal: $M_1 = I$ karena $[0:0:1] + [1:0:1] \dots$ (ambil $\mathbf{p}_1=[0:0:1], \mathbf{p}_2=[1:0:1], \mathbf{p}_3=[0:1:1], \mathbf{p}_4=[1:1:1]$ sehingga $(-1)\mathbf{p}_1 + \mathbf{p}_2 + \mathbf{p}_3 = \mathbf{p}_4$). Untuk target: $\mathbf{q}_1=[0:0:1], \mathbf{q}_2=[2:0:1], \mathbf{q}_3=[0:2:1], \mathbf{q}_4=[1:1:1]$, diperoleh $\alpha'\mathbf{q}_1 + \beta'\mathbf{q}_2 + \gamma'\mathbf{q}_3 = \mathbf{q}_4 \implies \beta' = 1/2, \gamma' = 1/2, \alpha' = 0$? Tidak: $0{,}5(2,0,1) + 0{,}5(0,2,1) = (1,1,1)$ sehingga $\alpha' = 0$! Karena $\alpha' = 0$, $\mathbf{q}_2, \mathbf{q}_3, \mathbf{q}_4$ kolinear ($(2,0), (0,2), (1,1)$ terletak pada $x+y=2$!) sehingga posisi umum dilanggar! Jika $\mathbf{q}_4 = (2, 2)$ bukan $(1,1)$, barulah $\alpha' = -1, \beta'=1, \gamma'=1$ memberi $H$ yang sah.</p>
  <ul>
    <li>Latihan 1: Selesaikan konstruksi $H = M_2 M_1^{-1}$ untuk target $(0,0), (2,0), (0,2), (3,3)$.</li>
    <li>Latihan 2: Mengapa setiap pasang titik menyediakan tepat 2 persamaan bebas sehingga 4 titik pas menghasilkan $4 \times 2 = 8$ persamaan untuk 8 parameter $H$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus eksak 4 titik posisi umum; estimasi berbasis banyak titik berderau dibahas pada Subbab 4.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi teorema kunci komputasi di balik koreksi perspektif foto pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 3 dari 4 titik korespondensi yang terletak pada satu garis lurus (kolinear); pelanggaran posisi umum membuat determinan sistem menjadi nol sehingga matriks $H$ merosot (*singular*).</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3; Hartley & Zisserman (2004), Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung matriks homografi via algoritma DLT</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan metode *Direct Linear Transformation* (DLT) untuk menghitung matriks homografi dari 4 atau lebih pasangan titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks koefisien $A$ berukuran $2N \times 9$ dari $N \ge 4$ pasang titik dan menyelesaikannya untuk $H$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan perkalian silang $\mathbf{q}_i \times (H\mathbf{p}_i) = \mathbf{0}$ menghilangkan faktor skala $\lambda_i$</li>
    <li>Dua baris bebas linear per pasangan titik dalam sistem $A\mathbf{h} = \mathbf{0}$ ($\mathbf{h} \in \mathbb{R}^9$)</li>
    <li>Solusi kuadrat terkecil via Singular Value Decomposition (SVD) untuk data foto berderau ($N \gt 4$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\mathbf{p}_i = [x_i:y_i:w_i]^T$ dan $\mathbf{q}_i = [x'_i:y'_i:w'_i]^T$, syarat $\mathbf{q}_i \times H\mathbf{p}_i = \mathbf{0}$ menghasilkan dua persamaan linear terhadap 9 entri vektor baris $\mathbf{h} = (\mathbf{h}_1^T, \mathbf{h}_2^T, \mathbf{h}_3^T)^T$: $\begin{pmatrix} \mathbf{0}^T & -w'_i\mathbf{p}_i^T & y'_i\mathbf{p}_i^T \\ w'_i\mathbf{p}_i^T & \mathbf{0}^T & -x'_i\mathbf{p}_i^T \end{pmatrix} \mathbf{h} = \mathbf{0}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah algoritma DLT terstandarisasi:</p>
  <ul>
    <li>1. (Opsional namun wajib untuk data piksel nyata) Normalisasi titik-titik agar pusat massanya di $(0,0)$ dan jarak rata-ratanya $\sqrt{2}$ (Normalized DLT).</li>
    <li>2. Susun $2N$ baris persamaan dari $N \ge 4$ korespondensi ke dalam matriks $A$.</li>
    <li>3. Ambil vektor singular kanan terakhir dari SVD $A = U\Sigma V^T$ sebagai $\mathbf{h}$, bentuk ulang menjadi $3\times 3$, dan denormalisasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus 4 titik eksak ($N=4$), matriks $A$ berukuran $8 \times 9$ memiliki ruang nol (*nullspace*) berdimensi $1$, yang langsung memberikan vektor $\mathbf{h}$ unik hingga kelipatan skalar. Pada kasus kalibrasi dokumen berfoto dengan $N=8$ titik sudut/marka yang mengandung galat klik $\pm 2$ piksel, SVD meminimalkan $\|A\mathbf{h}\|_2$ dengan syarat $\|\mathbf{h}\|_2 = 1$ sehingga menghasilkan homografi paling pas.</p>
  <ul>
    <li>Latihan 1: Tuliskan dua baris matriks $A$ untuk pasangan titik $\mathbf{p}_1 = [1 : 2 : 1]^T$ dan $\mathbf{q}_1 = [3 : 1 : 1]^T$.</li>
    <li>Latihan 2: Mengapa Normalized DLT jauh lebih stabil secara numerik daripada memasukkan koordinat piksel mentah seperti $(1920, 1080)$ langsung ke matriks $A$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada formulasi aljabar DLT 2D–2D tanpa membahas optimasi non-linear Levenberg–Marquardt secara detail.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Teorema Dasar (Subbab 4.C) dengan implementasi koreksi perspektif foto nyata di Bab 15 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai langsung baris ketiga dari hasil kali silang $\mathbf{q}_i \times H\mathbf{p}_i$ tanpa menyadari bahwa tiga persamaan tersebut hanya berperingkat 2 (bergantung linear), atau lupa membatasi $\|\mathbf{h}\|=1$ sehingga terjebak solusi trivial $\mathbf{h} = \mathbf{0}$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4 (Estimation — 2D Projective Transformations), hlm. 88–109.</p>
  </details>

  <details>
  <summary><h3>E. Hierarki subgrup: Isometri, Kesebangunan, Afin, dan Projektif</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan rantai subgrup transformasi $E(2) \subset Sim(2) \subset Aff(2) \subset PGL(3,\mathbb{R})$ dan cara memfaktorkan matriks $H$ menjadi komponennya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk matriks dari transformasi Euclid, kesebangunan, afin, dan projektif murni serta mendekomposisi $H = H_S H_A H_P$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks Euclid ($3$ DOF): rotasi $R$ + translasi $\mathbf{t}$, baris bawah $[0, 0, 1]$</li>
    <li>Matriks Kesebangunan ($4$ DOF): $sR$ + $\mathbf{t}$, mengawetkan sudut dan rasio panjang</li>
    <li>Matriks Afin ($6$ DOF): matriks umum $A_{2\times 2}$ + $\mathbf{t}$, baris bawah $[0, 0, 1]$, mengawetkan garis di tak hingga $\ell_\infty$</li>
    <li>Dekomposisi homografi: $H = H_S H_A H_P$ (kesebangunan $\times$ afin $\times$ elasi projektif murni)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap homografi berdeterminan positif (dengan $h_{33} \neq 0$ atau setelah skala) dapat difaktorkan menjadi: $H = \begin{pmatrix} sR & \mathbf{t} \\ \mathbf{0}^T & 1 \end{pmatrix} \begin{pmatrix} K & \mathbf{0} \\ \mathbf{0}^T & 1 \end{pmatrix} \begin{pmatrix} I & \mathbf{0} \\ \mathbf{v}^T & v \end{pmatrix}$, di mana matriks kanan ($H_P$) tepat memindahkan garis di tak hingga ke $\mathbf{l}_\infty' = [v_1 : v_2 : v]^T$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengidentifikasi jenis transformasi dari bentuk matriks $H$:</p>
  <ul>
    <li>1. Periksa baris ketiga $[h_{31}, h_{32}, h_{33}]$: jika $[0, 0, c]$ ($c \neq 0$), $H$ bersifat **afin** (garis sejajar tetap sejajar); jika $(h_{31}, h_{32}) \neq (0,0)$, $H$ bersifat **projektif murni** (memindahkan $\ell_\infty$).</li>
    <li>2. Bila afin (setelah dibagi $h_{33}$), periksa blok $2\times 2$ kiri atas $M$: jika $M^T M = s^2 I$ dengan $\det M \gt 0$, ia **kesebangunan**; jika $s=1$, ia **isometri langsung**.</li>
    <li>3. Bila $M$ bukan kelipatan matriks ortogonal, ia mengandung regangan tak seragam atau geseran (*shear*).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks $H = \begin{pmatrix} 2 & 0 & 3 \\ 0 & 2 & -1 \\ 0 & 0 & 1 \end{pmatrix}$ memiliki baris bawah $[0,0,1]$ dan $M = 2I$, sehingga merupakan **kesebangunan** (perbesaran $2\times$ dan translasi $(3,-1)$). Sebaliknya, $H_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0{,}1 & 0{,}2 & 1 \end{pmatrix}$ adalah **projektif murni** yang memetakan $\ell_\infty$ menjadi garis berhingga $0{,}1x + 0{,}2y + z = 0$.</p>
  <ul>
    <li>Latihan 1: Klasifikasikan matriks $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{pmatrix}$ dan tentukan efeknya pada persegi satuan.</li>
    <li>Latihan 2: Mengapa memulihkan garis hilang $\mathbf{v}^T$ cukup untuk menghapus efek perspektif (*affine rectification*) sebelum memulihkan sudut siku-siku (*metric rectification*)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dekomposisi matriks 2D sebagai kerangka konseptual bagi koreksi foto (Bab 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar posisi geometri projektif terhadap geometri datar dan menjadi pengantar bagi invarian pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua transformasi dengan $h_{31} = h_{32} = 0$ mengawetkan sudut; transformasi afin menjaga kesejajaran tetapi merusak sudut siku-siku dan lingkaran menjadi elips.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.4 (A Hierarchy of Transformations).</p>
  </details>

  <details>
  <summary><h3>F. Titik tetap dan garis tetap pada transformasi projektif</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis vektor eigen dan nilai eigen matriks $H \in GL(3,\mathbb{R})$ untuk menemukan titik dan garis yang tidak bergerak oleh transformasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik tetap dan garis tetap sebuah homografi serta mengenal kasus khusus homologi dan elasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tetap: $H\mathbf{p} = \lambda\mathbf{p}$ (vektor eigen kanan dari $H$)</li>
    <li>Garis tetap: $H^{-T}\mathbf{l} = \mu\mathbf{l} \iff H^T\mathbf{l} = \mu^{-1}\mathbf{l}$ (vektor eigen kiri)</li>
    <li>Homologi (*homology*) dan elasi (*elation*): transformasi yang mengawetkan seluruh titik pada satu sumbu $\ell$ dan seluruh garis melalui satu pusat $O$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap matriks real $3\times 3$ memiliki sekurang-kurangnya satu nilai eigen real, setiap transformasi projektif di $\mathbb{RP}^2$ pasti memiliki minimal satu titik tetap dan satu garis tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mencari titik tetap dan mengklasifikasikan perspektivitas sentral:</p>
  <ul>
    <li>1. Selesaikan persamaan karakteristik $\det(H - \lambda I) = 0$ untuk nilai eigen real $\lambda$.</li>
    <li>2. Cari vektor eigen $\mathbf{p}$ untuk tiap $\lambda$ real sebagai titik tetap.</li>
    <li>3. Jika terdapat satu nilai eigen dengan ruang eigen 2-dimensi (berarti satu garis penuh titik tetap / sumbu) dan satu titik tetap lain (pusat $O$), transformasi tersebut adalah **homologi** (bila $O \notin$ sumbu) atau **elasi** (bila $O \in$ sumbu).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks translasi afin $T = \begin{pmatrix} 1 & 0 & 5 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ memiliki nilai eigen tunggal $\lambda = 1$ dengan vektor eigen berwujud $[x : y : 0]^T$! Artinya setiap titik di garis $\ell_\infty$ tetap? Tepatnya $(1,0,0)$ adalah pusat elasi dan garis $z=0$ adalah sumbu elasi: ruang eigen berdimensi 2 adalah $\text{span}\{[1:0:0], [0:1:0]\}$ hanya jika entri $(1,3)$ nol; untuk $T$ di atas, titik tetapnya hanyalah $[1:0:0]$ pada garis $\ell_\infty$, sedangkan sumbu $z=0$ tetap sebagai garis tetap ($\mathbf{l}_\infty$ invarian).</p>
  <ul>
    <li>Latihan 1: Cari titik-titik tetap dari matriks $H = \text{diag}(2, 3, 1)$ (penskalaan tak seragam).</li>
    <li>Latihan 2: Mengapa rotasi Euclid di $\mathbb{R}^2$ sebesar $90^\circ$ tetap memiliki satu titik tetap real (pusat rotasi) dan dua titik tetap kompleks konjugat pada $\ell_\infty$ (titik sirkular $[1:\pm i:0]$)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 4 tanpa membahas klasifikasi penuh bentuk normal Jordan kompleks pada $PGL(3,\mathbb{C})$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan transisi menuju invarian projektif (Bab 5) serta teori titik sirkular untuk koreksi metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira translasi di bidang datar tidak memiliki titik tetap; di bidang projektif $\mathbb{RP}^2$, translasi selalu memiliki titik tetap di $\ell_\infty$ searah vektor translasinya.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3 & 5; Coxeter (2003), Bab 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sifat yang diawetkan projektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini memilah sifat geometris ke dalam invarian afin vs invarian projektif sejati, memperkenalkan rasio sederhana vs rasio silang, serta sifat projektif kurva derajat dua.</p>

  <details>
  <summary><h3>A. Daftar sifat yang bertahan vs sifat yang gugur di bawah homografi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta lengkap perbedaan antara invarian Euclid, invarian afin, dan invarian projektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan pernyataan geometris ke dalam tingkat invarian yang tepat tanpa keliru memakai sifat afin di konteks projektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian Euclid: panjang, luas, sudut, lingkaran</li>
    <li>Invarian Afin: kesejajaran, titik tengah, rasio panjang segmen kolinear, perbandingan luas dua poligon</li>
    <li>Invarian Projektif: insidensi, kolinearitas, konkurensi, tipe topologis kuadrilateral cembung (segiempat tetap berujung 4 titik bila tidak memotong $\ell_\infty$), rasio silang, garis singgung, kelas irisan kerucut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah sifat $\mathcal{P}$ merupakan invarian projektif apabila kebenarannya pada konfigurasi $X$ memaksa kebenarannya pada $H(X)$ untuk setiap $H \in PGL(3,\mathbb{R})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist uji cepat invariansi sebuah sifat geometris:</p>
  <ul>
    <li>1. Apakah melibatkan penggaris saja (titik potong, garis hubung, garis singgung)? $\to$ Hampir pasti **invarian projektif**.</li>
    <li>2. Apakah membandingkan dua segmen sejajar atau titik tengah tanpa titik acuan keempat? $\to$ Hanya **invarian afin** (gugur di bawah perspektif miring).</li>
    <li>3. Apakah menyebut ukuran sudut, jarak mutlak, atau rasio lingkaran? $\to$ Hanya **invarian Euclid/kesebangunan**.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bayangan sebuah segitiga sama sisi di bawah proyeksi perspektif tidak lagi sama sisi dan titik beratnya tidak lagi jatuh di perpotongan garis berat baru? Justru titik berat (centroid) gagal! Karena titik berat membagi garis berat dengan rasio $2:1$ (sifat afin), proyeksi perspektif mengubah rasio $2:1$ tersebut kecuali bila titik tengah didefinisikan ulang relatif terhadap titik potong garis tersebut dengan garis hilang $\ell_\infty$!</p>
  <ul>
    <li>Latihan 1: Tentukan apakah pernyataan 'dua garis singgung elips berpotongan di satu titik luar' bersifat invarian projektif.</li>
    <li>Latihan 2: Berikan contoh transformasi projektif yang mengubah jajar genjang menjadi layang-layang tak beraturan, lalu cek sifat mana yang masih bertahan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada klasifikasi kualitatif invarian sebelum membuktikan invarian kuantitatif rasio silang (Subbab 5.B & Bab 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan implikasi hierarki Klein (Bab 4.E) pada alat-alat analisis yang sahih di sisa Buku 23.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap titik tengah segmen atau kesejajaran bertahan pada foto miring; pada foto sebuah ubin persegi yang dilihat dari samping, titik pusat ubin (perpotongan dua diagonal) masih tetap merupakan perpotongan diagonal, tetapi tidak lagi berada di tengah jarak piksel atas–bawah.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Rasio sederhana (afin) versus rasio silang (projektif)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan mengapa rasio tiga titik kolinear $AC/CB$ berubah oleh perspektif, sedangkan rasio dari dua rasio (rasio silang empat titik) tepat invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio sederhana 3 titik dan membuktikan ketidakawetannya di bawah pemetaan pecahan linear, lalu membandingkannya dengan rasio silang 4 titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio sederhana 3 titik kolinear: $(A, B; C) = \frac{AC}{CB}$ (hanya invarian afin)</li>
    <li>Transformasi pecahan linear 1D: $x' = \frac{ax+b}{cx+d}$ ($ad-bc \neq 0$)</li>
    <li>Rasio silang 4 titik: $(A,B; C,D) = \frac{AC \cdot BD}{BC \cdot AD}$ sebagai invarian mutlak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah pemetaan projektif garis $f(x) = \frac{ax+b}{cx+d}$, selisih berarah memenuhi $f(x_i) - f(x_j) = \frac{(ad-bc)(x_i - x_j)}{(cx_i+d)(cx_j+d)}$; faktor penyebut hanya saling meniadakan apabila empat titik membentuk pecahan rasio silang $\frac{(x_1-x_3)(x_2-x_4)}{(x_2-x_3)(x_1-x_4)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perbandingan rasio sederhana vs rasio silang pada tiga/empat titik:</p>
  <ul>
    <li>1. Untuk 3 titik $(x_1, x_2, x_3)$ di garis, hitung $r = (x_3 - x_1)/(x_2 - x_3)$ sebelum dan sesudah $f(x) = \frac{ax+b}{cx+d}$; perhatikan nilainya berubah bila $c \neq 0$.</li>
    <li>2. Tambahkan titik keempat $x_4$ (misal $\infty$) dan hitung $(x_1, x_2; x_3, x_4)$ sebelum dan sesudah $f$; verifikasi nilainya identik.</li>
    <li>3. Catat kasus batas: apabila $x_4 = \infty$, rasio silang tereduksi menjadi rasio sederhana $(x_1, x_2; x_3, \infty) = \frac{x_1 - x_3}{x_2 - x_3}$!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil $x_1 = 0, x_2 = 2, x_3 = 1, x_4 = 4$ dan terapkan $f(x) = \frac{1}{x+1}$. Di awal, rasio sederhana $(x_1,x_2;x_3) = \frac{1-0}{2-1} = 1$. Setelah pemetaan: $x'_1=1, x'_2=1/3, x'_3=1/2, x'_4=1/5$, sehingga rasio sederhana baru menjadi $\frac{1/2 - 1}{1/3 - 1/2} = \frac{-1/2}{-1/6} = 3 \neq 1$ (gagal!). Sebaliknya, rasio silang awal $\frac{(0-1)(2-4)}{(2-1)(0-4)} = \frac{2}{-4} = -\frac{1}{2}$, dan rasio silang baru $\frac{(1 - 1/2)(1/3 - 1/5)}{(1/3 - 1/2)(1 - 1/5)} = \frac{(1/2)(2/15)}{(-1/6)(4/5)} = \frac{1/15}{-2/15} = -\frac{1}{2}$ (tetap persis sama!).</p>
  <ul>
    <li>Latihan 1: Ulangi perhitungan di atas untuk $f(x) = \frac{2x+1}{x+2}$ pada titik $0, 1, 2, 3$.</li>
    <li>Latihan 2: Mengapa proyeksi perspektif 1D melestarikan rasio sederhana hanya ketika $c = 0$ (pemetaan afin)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memperkenalkan alasan aljabar invariansi rasio silang; sifat lengkap, permutasi, dan sekawan harmonik dibahas penuh di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat afin vs projektif (Subbab 5.A) ke alat kuantitatif utama visi komputer dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio silang hanya dari panjang positif tanpa memperhatikan tanda arah segmen berarah; melupakan tanda minus membuat $(A,B;C,D)$ keliru berubah tanda saat urutan titik bergeser.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Coxeter (2003), Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Ketahanan garis singgung dan derajat kurva aljabar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa garis singgung terhadap suatu kurva tetap menjadi garis singgung terhadap bayangan kurva tersebut di bawah homografi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pemetaan projektif mempertahankan derajat kurva aljabar dan sifat persinggungan (multiplisitas titik potong).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Invariansi multiplisitas perpotongan garis dan kurva aljabar $F(x,y,z) = 0$</li>
    <li>Mengapa lingkaran tetap menjadi irisan kerucut (elips, parabola, atau hiperbola) di bawah proyeksi</li>
    <li>Titik infleksi dan titik puncak (*cusp*) sebagai invarian projektif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebuah kurva polinomial homogen berderajat $d$, $F(\mathbf{p}) = 0$, ditransformasikan oleh $H$, bayangannya memenuhi $F'( \mathbf{p}' ) = F(H^{-1}\mathbf{p}') = 0$, yang tetap merupakan polinomial homogen berderajat $d$, sehingga jumlah maksimal titik potong dengan garis lurus ($d$) dan sifat singgung (akar ganda) terjaga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuktikan sifat singgung invarian projektif:</p>
  <ul>
    <li>1. Nyatakan kondisi garis $\mathbf{l}$ menyinggung kurva $C$ sebagai adanya titik potong bermultiplisitas $\ge 2$ (akar kembar).</li>
    <li>2. Terapkan bijeksi homografi $H$: akar kembar pada parameter garis tetap menjadi akar kembar pada parameter garis bayangan $H^{-T}\mathbf{l}$.</li>
    <li>3. Simpulkan bahwa bayangan garis singgung selalu menyinggung bayangan kurva di bayangan titik singgungnya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah roda lingkaran dipotret miring menjadi elips pada foto. Garis rel atau tiang yang menyentuh tepi roda di satu titik (garis singgung) akan tampak pada foto sebagai garis lurus yang tetap menyentuh tepi elips pada tepat satu titik, walaupun pusat elips pada foto bukan lagi bayangan dari pusat lingkaran roda!</p>
  <ul>
    <li>Latihan 1: Buktikan bahwa pusat lingkaran asli $O$ umumnya tidak dipetakan ke pusat elips bayangan oleh transformasi perspektif.</li>
    <li>Latihan 2: Mengapa sebuah garis lurus tidak dapat memotong bayangan elips di 3 titik?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kurva aljabar berderajat rendah (garis dan konik) tanpa memasuki geometri aljabar kurva kubik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar langsung bagi pembahasan konik projektif pada Bab 9 (Teorema Pascal dan Brianchon).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pusat sebuah elips pada foto adalah bayangan pusat lingkaran aslinya di dunia nyata; kesalahan ini sering merusak kalibrasi target lingkaran pada visi komputer apabila koreksi bias perspektif tidak dilakukan.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Invarian lima titik terhadap konik dan konfigurasi kutub–polar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana rasio silang lima garis melalui satu titik pada konik dan hubungan kutub–polar terhadap konik tetap terjaga secara projektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan konik unik melalui 5 titik dan menggunakan relasi kutub–polar untuk membangun garis singgung tanpa kalkulus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima titik posisi umum menentukan tepat satu irisan kerucut</li>
    <li>Teorema Chasles: rasio silang 4 garis yang menghubungkan 4 titik tetap pada konik ke titik ke-5 pada konik adalah konstan</li>
    <li>Invariansi relasi kutub–polar ($\mathbf{l} = C\mathbf{p}$) terhadap konik tak merosot</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $C$ adalah matriks simetris $3\times 3$ tak singular dari konik $\mathbf{p}^T C \mathbf{p} = 0$, di bawah homografi $\mathbf{p}' = H\mathbf{p}$ matriks konik berubah menjadi $C' = H^{-T} C H^{-1}$ dan garis polar $\mathbf{l} = C\mathbf{p}$ ikut berpindah konsisten menjadi $\mathbf{l}' = H^{-T}\mathbf{l} = C'\mathbf{p}'$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memverifikasi ketahanan relasi kutub–polar di bawah homografi:</p>
  <ul>
    <li>1. Nyatakan kondisi konjugat dua titik $\mathbf{p}_1, \mathbf{p}_2$ terhadap konik $C$: $\mathbf{p}_1^T C \mathbf{p}_2 = 0$.</li>
    <li>2. Substitusikan $\mathbf{p}_i = H^{-1}\mathbf{p}'_i$ untuk memperoleh $\mathbf{p}_1'^T (H^{-T} C H^{-1}) \mathbf{p}'_2 = 0$.</li>
    <li>3. Simpulkan bahwa sifat titik saling konjugat, garis singgung, serta kutub–polar sepenuhnya invarian projektif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran satuan $x^2 + y^2 - z^2 = 0$ ($C = \text{diag}(1,1,-1)$), titik $(2, 0)$ ($\mathbf{p} = [2:0:1]^T$) memiliki garis polar $\mathbf{l} = C\mathbf{p} = [2:0:-1]^T$, yaitu garis vertikal $x = 1/2$ yang menghubungkan dua titik singgung dari $(2,0)$ ke lingkaran. Di bawah homografi apa pun, bayangan garis ini tetap menjadi tali busur hubung dua titik singgung dari bayangan titik tersebut ke elips/hiperbola hasil proyeksi!</p>
  <ul>
    <li>Latihan 1: Cari garis polar titik $(0, 3)$ terhadap lingkaran $x^2+y^2-z^2=0$ dan buktikan titik potongnya dengan lingkaran adalah titik singgung.</li>
    <li>Latihan 2: Berapa banyak derajat kebebasan sebuah konik umum (matriks simetris $3\times 3$ hingga kelipatan skalar)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan pada invariansi aljabar dasar sebelum membahas penyatuan elips–parabola–hiperbola dan Teorema Pascal secara mendalam di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar matriks homografi (Bab 4) dengan teori konik projektif pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah titik penentu konik adalah 6 karena matriks simetris $3\times 3$ punya 6 entri; karena matriks konik juga homogen hingga kelipatan skalar, derajat kebebasannya adalah $6 - 1 = 5$ titik.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>E. Titik sirkular di tak hingga sebagai kunci memulihkan metrik</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan pasangan titik kompleks konjugat $I = [1 : i : 0]$ dan $J = [1 : -i : 0]$ pada $\ell_\infty$ yang menghubungkan geometri projektif kembali ke sudut dan lingkaran Euclid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap lingkaran di $\mathbb{R}^2$ melalui $I$ dan $J$, serta memahami bagaimana mencari bayangan $I, J$ memulihkan informasi metrik dari foto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi titik sirkular di tak hingga: $I = [1 : i : 0]^T$ dan $J = [1 : -i : 0]^T$ di $\mathbb{CP}^2$</li>
    <li>Bukti aljabar setiap lingkaran $(x-az)^2 + (y-bz)^2 = r^2 z^2$ melewati $I$ dan $J$</li>
    <li>Konik dual absolut $C_\infty^* = I J^T + J I^T$ dan rumus Laguerre untuk sudut: $\theta = \frac{1}{2i}\ln(\ell_1, \ell_2; I, J)$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memperluas bidang ke koordinat kompleks, setiap lingkaran $x^2 + y^2 + d xz + e yz + f z^2 = 0$ berpotongan dengan $\ell_\infty$ ($z=0$) di $x^2 + y^2 = 0 \implies [1 : \pm i : 0]$, yaitu titik tetap $I$ dan $J$ yang invarian di bawah semua transformasi kesebangunan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengecek apakah suatu transformasi menjaga bentuk lingkaran (kesebangunan):</p>
  <ul>
    <li>1. Terapkan matriks $H$ pada $I = [1:i:0]^T$ dan $J = [1:-i:0]^T$.</li>
    <li>2. Jika $\{H I, H J\} = \{I, J\}$, maka $H$ memetakan setiap lingkaran menjadi lingkaran (transformasi kesebangunan).</li>
    <li>3. Sebaliknya, pada koreksi foto berperspektif, mengidentifikasi bayangan konik $C_\infty^*$ dari dua pasang garis tegak lurus di dunia nyata langsung memulihkan sudut siku-siku dan lingkaran!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji matriks kesebangunan $H = \begin{pmatrix} 2 & 0 & 5 \\ 0 & 2 & -3 \\ 0 & 0 & 1 \end{pmatrix}$ pada $I = [1:i:0]^T$: $HI = [2 : 2i : 0]^T = [1 : i : 0]^T = I$. Sebaliknya, matriks regangan afin $A = \text{diag}(2, 1, 1)$ memetakan $I \mapsto [2 : i : 0]^T \neq I$, mengubah lingkaran menjadi elips bersumbu $2:1$.</p>
  <ul>
    <li>Latihan 1: Buktikan bahwa rotasi Euclid berpusat di asal sebesar sudut $\alpha$ memetakan $I$ ke $e^{-i\alpha}I$, sehingga mempertahankan $I$ dan $J$ sebagai titik homogen.</li>
    <li>Latihan 2: Bagaimana rumus Laguerre mengaitkan sudut siku-siku dua garis dengan rasio silang harmonik terhadap $I$ dan $J$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 5 sebagai jembatan antara geometri projektif murni dan teknik kalibrasi kamera/rektifikasi foto pada Bab 14–15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan pembahasan invarian projektif sebelum memasuki dua teorema konfigurasi klasik (Desargues dan Pappus) pada Bab 6–7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari titik sirkular $I, J$ di bidang real $\mathbb{RP}^2$; kedua titik tersebut hanya eksis pada perluasan kompleks $\mathbb{CP}^2$, meskipun efeknya pada matriks real $C_\infty^* = \text{diag}(1,1,0)$ sepenuhnya bernilai real.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.7; Richter-Gebert (2011), Bab 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Teorema Desargues</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas salah satu teorema paling fundamental dalam geometri projektif: Teorema Desargues (1648) tentang dua segitiga yang perspektif terhadap titik dan terhadap garis, bukti dimensi 3, serta implikasi aksiomatiknya.</p>

  <details>
  <summary><h3>A. Konfigurasi dua segitiga perspektif dari satu titik</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan pasangan segitiga perspektif pusat (*perspective from a point*) dan perspektif sumbu (*perspective from a line*).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ yang perspektif dari titik $O$, serta menemukan tiga titik potong sisi bersesuaiannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasangan simpul bersesuaian $(A,A'), (B,B'), (C,C')$ dan pusat perspektivitas $O$</li>
    <li>Pasangan sisi bersesuaian $(BC, B'C'), (CA, C'A'), (AB, A'B')$</li>
    <li>Tiga titik potong sisi bersesuaian: $P = BC \cap B'C'$, $Q = CA \cap C'A'$, $R = AB \cap A'B'$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ disebut perspektif dari titik $O$ apabila ketiga garis $AA', BB', CC'$ konkuran di $O$; keduanya disebut perspektif dari garis $\ell$ apabila ketiga titik $P, Q, R$ kolinear pada $\ell$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyiapkan konfigurasi Desargues pada gambar:</p>
  <ul>
    <li>1. Pilih titik pusat $O$ dan tarik tiga sinar berbeda dari $O$.</li>
    <li>2. Tempatkan $A, A'$ pada sinar pertama, $B, B'$ pada sinar kedua, dan $C, C'$ pada sinar ketiga.</li>
    <li>3. Perpanjang setiap pasang sisi bersesuaian ($AB$ dengan $A'B'$, $BC$ dengan $B'C'$, $CA$ dengan $C'A'$) untuk menandai titik potong $R, P, Q$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bidang koordinat, pilih pusat di asal $O=(0,0)$ dan sinar sepanjang $x=0$, $y=0$, serta $y=x$. Letakkan $A=(1,0), B=(0,1), C=(2,2)$ dan perbesar secara homotesis $2\times$: $A'=(2,0), B'=(0,2), C'=(4,4)$. Sisi $AB$ ($x+y=1$) dan $A'B'$ ($x+y=2$) sejajar sehingga berpotongan di titik ideal $[1:-1:0]$; hal sama berlaku untuk $(BC, B'C')$ dan $(CA, C'A')$ — ketiga titik potong jatuh pada garis $\ell_\infty$!</p>
  <ul>
    <li>Latihan 1: Ulangi contoh di atas dengan faktor skala berbeda pada ketiga sinar ($A'=(2,0), B'=(0,3), C'=(4,4)$) lalu hitung koordinat titik $P, Q, R$ dan verifikasi kolinearitasnya.</li>
    <li>Latihan 2: Mengapa posisi korespondensi titik ($A\leftrightarrow A'$) harus dijaga konsisten agar ketiga titik potong sisi kolinear?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi konfigurasi dan konstruksi awal sebelum membuktikan Teorema Desargues pada Subbab 6.B–6.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi pernyataan dan pembuktian Teorema Desargues.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pasangan sisi tidak bersesuaian (seperti $AB$ dan $B'C'$) ikut menghasilkan titik yang kolinear dengan $P, Q, R$; kolinearitas hanya berlaku bagi tiga pasangan sisi yang berhadapan dengan simpul-simpul bersesuaian.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Pernyataan lengkap Teorema Desargues dan kebalikannya</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan Teorema Desargues sebagai ekivalensi dua arah antara perspektif titik dan perspektif garis, serta mengaitkannya dengan Prinsip Dualitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan Teorema Desargues dan membuktikan kebalikannya langsung dengan argumen dualitas atau konstruksi langsung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah maju: perspektif dari titik $O$ $\implies$ perspektif dari garis $\ell$ (sumbu Desargues)</li>
    <li>Arah balik (kebalikan): perspektif dari garis $\ell$ $\implies$ perspektif dari titik $O$</li>
    <li>Swa-dualitas (*self-duality*) Teorema Desargues: menukar 'titik' dan 'garis' menghasilkan kebalikannya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Desargues: Dalam $\mathbb{RP}^2$, dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ perspektif dari suatu titik $O$ jika dan hanya jika keduanya perspektif dari suatu garis $\ell$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memverifikasi kebalikan Teorema Desargues secara langsung dari arah maju:</p>
  <ul>
    <li>1. Diketahui $P = BC \cap B'C'$, $Q = CA \cap C'A'$, $R = AB \cap A'B'$ kolinear pada $\ell$.</li>
    <li>2. Misalkan $O = AA' \cap BB'$; tinjau dua segitiga $\triangle RAA'$ dan $\triangle QBB'$ yang perspektif dari titik $P$ (karena $RQ \cap \dots$ melalui $P$).</li>
    <li>3. Terapkan Teorema Desargues arah maju pada $\triangle RAA'$ dan $\triangle QBB'$ untuk menyimpulkan $O, C, C'$ kolinear.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam perspektif gambar arsitektur, dua segitiga atap yang merupakan bayangan satu sama lain terhadap matahari (pusat di $\ell_\infty$) pasti memiliki perpotongan sisi-sisi bersesuaiannya terletak pada satu garis cakrawala yang sama.</p>
  <ul>
    <li>Latihan 1: Terjemahkan pernyataan Teorema Desargues kata demi kata dengan menukar istilah 'titik' $\leftrightarrow$ 'garis' dan 'kolinear' $\leftrightarrow$ 'konkuran', lalu bandingkan dengan kebalikan Teorema Desargues.</li>
    <li>Latihan 2: Dalam kondisi apakah dua segitiga yang sebangun dan bersisi sejajar (homotetik) membentuk kasus batas Teorema Desargues?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan pernyataan dan pembuktian kebalikan dari arah maju; bukti arah maju sendiri dibahas pada Subbab 6.C dan 6.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konfigurasi Subbab 6.A dengan bukti elegan ruang 3D di Subbab 6.C dan prinsip dualitas di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kebalikan Teorema Desargues memerlukan pembuktian terpisah yang sama panjangnya; di bidang projektif yang memenuhi arah maju, kebalikannya otomatis merupakan pernyataan dual.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Richter-Gebert (2011), Bab 5.</p>
  </details>

  <details>
  <summary><h3>C. Bukti elegan Teorema Desargues dalam ruang 3D</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Teorema Desargues dengan mengangkat salah satu segitiga ke bidang ketiga dimensi, di mana garis sumbu muncul secara alami sebagai irisan dua bidang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi bukti ruang 3D Desargues dalam empat langkah logis dan menjelaskan mengapa bukti 3D itu begitu singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengangkat $\triangle ABC$ ke bidang $\pi_1$ dan $\triangle A'B'C'$ ke bidang $\pi_2 \neq \pi_1$ di $\mathbb{RP}^3$</li>
    <li>Garis irisan $\ell = \pi_1 \cap \pi_2$ sebagai sumbu perspektivitas otomatis</li>
    <li>Mengapa $AA', BB', CC'$ sebidang berpasangan sehingga $AB$ dan $A'B'$ pasti bertemu tepat di $\pi_1 \cap \pi_2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\triangle ABC \subset \pi_1$ dan $\triangle A'B'C' \subset \pi_2$ dengan $\pi_1 \neq \pi_2$ di $\mathbb{RP}^3$ dan $AA', BB', CC'$ bertemu di $O \notin \pi_1, \pi_2$, maka bidang $OAB$ memuat garis $AB \subset \pi_1$ dan $A'B' \subset \pi_2$, sehingga $R = AB \cap A'B' \in \pi_1 \cap \pi_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Empat langkah bukti 3D Teorema Desargues:</p>
  <ul>
    <li>1. Karena $AA'$ dan $BB'$ berpotongan di $O$, keduanya menentukan satu bidang datar yang memuat $AB$ dan $A'B'$; oleh sebab itu $AB$ dan $A'B'$ berpotongan di satu titik $R$.</li>
    <li>2. Karena $R \in AB \subset \pi_1$ dan $R \in A'B' \subset \pi_2$, titik $R$ wajib terletak pada garis irisan kedua bidang $\ell = \pi_1 \cap \pi_2$.</li>
    <li>3. Argumen persis sama menempatkan $P = BC \cap B'C' \in \ell$ dan $Q = CA \cap C'A' \in \ell$, sehingga $P, Q, R$ segaris pada $\ell$.</li>
    <li>4. Proyeksikan kembali seluruh konfigurasi 3D ke bidang datar (untuk kasus koplanar) melalui suatu titik pusat luar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bayangkan sebuah piramida berpusat di puncak $O$ dengan alas segitiga $A'B'C'$ di lantai ($\pi_2$), lalu diiris oleh bidang miring $\pi_1$ menghasilkan penampang segitiga $ABC$. Garis engsel di lantai tempat bidang miring $\pi_1$ bertemu lantai $\pi_2$ tepat memuat perpanjangan ketiga pasang sisi segitiga!</p>
  <ul>
    <li>Latihan 1: Lengkapi langkah ke-4 (kasus koplanar): bila $\triangle ABC$ dan $\triangle A'B'C'$ awalnya sebidang di $\pi$, bagaimana cara memilih puncak $O_1, O_2$ di luar $\pi$ untuk mengangkatnya ke 3D lalu memproyeksikannya kembali?</li>
    <li>Latihan 2: Mengapa bukti 3D ini gagal apabila bidang projektif 2D tersebut tidak dapat ditanam ke dalam ruang projektif 3D?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bukti sintetis 3D; bukti aljabar 2D menggunakan koordinat homogen dibahas di Subbab 6.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kaitan mendalam antara geometri 2D dan proyeksi ruang 3D (Bab 13–14) serta alasan munculnya bidang non-Desarguesian (Subbab 6.F).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan kasus khusus ketika kedua segitiga sudah berada pada bidang datar yang sama; proyeksi dari titik di luar bidang atau pengangkatan sementara wajib disertakan agar bukti berlaku untuk konfigurasi datar.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>D. Bukti aljabar Teorema Desargues dengan koordinat homogen</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Teorema Desargues langsung di dalam $\mathbb{RP}^2$ menggunakan kombinasi linear vektor 3-komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan bukti aljabar Teorema Desargues dengan memilih skala vektor homogen $\mathbf{a}, \mathbf{b}, \mathbf{c}$ yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi kolinearitas $O, A, A'$ sebagai $\mathbf{o} = \alpha\mathbf{a} + \alpha'\mathbf{a}'$</li>
    <li>Penyederhanaan skala vektor sehingga $\mathbf{a} - \mathbf{a}' = \mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}' = \mathbf{o}$</li>
    <li>Pembuktian titik potong $P = \mathbf{b}-\mathbf{c}$, $Q = \mathbf{c}-\mathbf{a}$, $R = \mathbf{a}-\mathbf{b}$ memenuhi $P + Q + R = \mathbf{0}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menskalakan vektor homogen $\mathbf{a}, \mathbf{b}, \mathbf{c}, \mathbf{a}', \mathbf{b}', \mathbf{c}'$ agar $\mathbf{a} - \mathbf{a}' = \mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}' = \mathbf{o}$, diperoleh $\mathbf{b} - \mathbf{c} = \mathbf{b}' - \mathbf{c}'$ (titik potong $P$), $\mathbf{c} - \mathbf{a} = \mathbf{c}' - \mathbf{a}'$ ($Q$), dan $\mathbf{a} - \mathbf{b} = \mathbf{a}' - \mathbf{b}'$ ($R$), yang jelas memenuhi $P + Q + R = \mathbf{0}$ (bergantung linear = kolinear!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengikuti bukti vektor homogen Desargues:</p>
  <ul>
    <li>1. Karena $O, A, A'$ segaris, $\mathbf{o}$ adalah kombinasi linear $\mathbf{a}$ dan $\mathbf{a}'$; serap koefisiennya ke $\mathbf{a}, \mathbf{a}'$ agar $\mathbf{a} - \mathbf{a}' = \mathbf{o}$ (demikian juga untuk $B, B'$ dan $C, C'$).</li>
    <li>2. Kurangkan persamaan $\mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}'$ menjadi $\mathbf{b} - \mathbf{c} = \mathbf{b}' - \mathbf{c}'$.</li>
    <li>3. Vektor $\mathbf{p} = \mathbf{b} - \mathbf{c}$ berada di garis $BC$ sekaligus $B'C'$, jadi ia adalah titik potong $P$; penjumlahan $\mathbf{p} + \mathbf{q} + \mathbf{r} = \mathbf{0}$ langsung membuktikan $P, Q, R$ kolinear.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil $\mathbf{o} = (0,0,1)$, $\mathbf{a} = (1,0,2), \mathbf{a}' = (1,0,1)$ ($\mathbf{a}-\mathbf{a}'=\mathbf{o}$); $\mathbf{b} = (0,1,2), \mathbf{b}' = (0,1,1)$; $\mathbf{c} = (1,1,3), \mathbf{c}' = (1,1,2)$. Hitung $\mathbf{p} = \mathbf{b}-\mathbf{c} = (-1, 0, -1)$, $\mathbf{q} = \mathbf{c}-\mathbf{a} = (0, 1, 1)$, dan $\mathbf{r} = \mathbf{a}-\mathbf{b} = (1, -1, 0)$. Jumlahnya $(-1+0+1,\; 0+1-1,\; -1+1+0) = (0,0,0)$ — kolinear di garis $y + z = 0$ (atau $x + y + z = 0$? Cek: $(-1,0,-1)\to -1-1\neq 0$; garisnya adalah $x - y + z = 0$? $-1-0-1 \neq 0$; yang tepat $\mathbf{l} = \mathbf{p} \times \mathbf{q} = (1, 1, -1)$, yaitu $x + y - z = 0$: cek $(-1)+0-(-1)=0$, $0+1-1=0$, $1-1-0=0$!).</p>
  <ul>
    <li>Latihan 1: Ulangi verifikasi numerik dengan memilih $\mathbf{a}=(2,1,3), \mathbf{b}=(1,3,2), \mathbf{c}=(0,0,4)$ dan $\mathbf{o}=(1,1,1)$.</li>
    <li>Latihan 2: Di langkah mana dalam bukti aljabar ini sifat komutatif atau asosiatif perkalian medan dipakai?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bukti aljabar di atas $\mathbb{R}^3$ tanpa membahas aljabar divisi tak komutatif (kuaternion).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan luar biasa koordinat homogen Bab 3 dalam membuktikan teorema klasik hanya dalam tiga baris aljabar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathbf{p} + \mathbf{q} + \mathbf{r} = \mathbf{0}$ berarti salah satu titik harus nol; karena $P, Q, R$ masing-masing tak nol, kombinasi linear nol dengan koefisien $1,1,1$ tepat berarti ketiga vektor berada pada satu bidang 2D di $\mathbb{R}^3$ (garis di $\mathbb{RP}^2$).</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>E. Konfigurasi (10_3) Desargues dan simetri 10 titik – 10 garis</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji simetri kombinatorial konfigurasi Desargues: 10 titik dan 10 garis dengan 3 titik pada tiap garis dan 3 garis melalui tiap titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 10 titik dan 10 garis dalam konfigurasi Desargues dan menunjukkan bahwa sembarang satu dari 10 titiknya dapat dipilih sebagai pusat perspektivitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi konfigurasi $(10_3, 10_3)$: 10 titik ($O, A, B, C, A', B', C', P, Q, R$) dan 10 garis</li>
    <li>Setiap titik dilalui 3 garis; setiap garis memuat 3 titik</li>
    <li>Invariansi peran: seluruh 10 titik setara dan dapat bertindak sebagai pusat Desargues bagi dua segitiga dari 6 titik lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi Desargues membentuk struktur insidensi simetris $(10_3)$ yang dapat dilabeli menggunakan pasangan dua elemen $\{i, j\} \subset \{1, 2, 3, 4, 5\}$ ($\binom{5}{2} = 10$ titik) dan tiga elemen $\{i, j, k\}$ ($\binom{5}{3} = 10$ garis), di mana titik masuk ke garis jika himpunannya terkandung di dalamnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuktikan kesetaraan 10 titik Desargues dengan pelabelan himpunan:</p>
  <ul>
    <li>1. Beri label 10 titik dengan pasangan $\{1,2\}, \dots, \{4,5\}$: misalnya $O = \{4,5\}$, $A = \{1,4\}, B = \{2,4\}, C = \{3,4\}$, $A' = \{1,5\}, B' = \{2,5\}, C' = \{3,5\}$, dan $P = \{2,3\}, Q = \{1,3\}, R = \{1,2\}$.</li>
    <li>2. Setiap garis adalah himpunan 3 angka $\{i,j,k\}$ yang tepat memuat 3 titik pasangannya (misal garis $AA'O$ adalah $\{1,4,5\}$; garis $PQR$ adalah $\{1,2,3\}$).</li>
    <li>3. Karena grup permutasi $S_5$ menukar label $1..5$ secara simetris, titik mana pun dari ke-10 titik memiliki peran yang identik dengan $O$!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila kita memilih $P = \{2,3\}$ sebagai pusat perspektivitas baru, maka dua segitiga yang bersesuaiannya adalah $\triangle B C' R$? Mari cek: tiga garis melalui $\{2,3\}$ adalah $\{1,2,3\}$ ($PQR$), $\{2,3,4\}$ ($BCP$), dan $\{2,3,5\}$ ($B'C'P$). Jadi satu segitiga dibentuk oleh $\{1,2\}, \{2,4\}, \{2,5\}$ ($R, B, B'$) dan segitiga lainnya oleh $\{1,3\}, \{3,4\}, \{3,5\}$ ($Q, C, C'$), dengan sumbu Desarguesnya adalah garis $\{1,4,5\}$ ($OAA'$)!</p>
  <ul>
    <li>Latihan 1: Menggunakan pelabelan $\{i,j\}$ di atas, tentukan dua segitiga dan garis sumbunya jika titik $A = \{1,4\}$ dipilih sebagai pusat perspektivitas.</li>
    <li>Latihan 2: Mengapa terdapat 10 titik dan 10 garis, sehingga $10 \times 3 = 30$ insidensi titik–garis?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada struktur kombinatorial konfigurasi Desargues tanpa membahas graf Petersen yang menjadi graf insidensinya secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan keindahan simetri kombinatorial yang juga muncul dalam dualitas pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap hanya titik $O$ pada gambar awal yang istimewa sebagai pusat dan hanya $\ell = PQR$ yang istimewa sebagai sumbu; kesepuluh titik dan kesepuluh garis sepenuhnya setara secara projektif.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2 & 3; Richter-Gebert (2011), Bab 5.</p>
  </details>

  <details>
  <summary><h3>F. Bidang non-Desarguesian dan makna aksiomatik Teorema Desargues</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan penemuan David Hilbert bahwa Teorema Desargues tidak dapat dibuktikan hanya dari aksioma insidensi bidang 2D tanpa bantuan ruang 3D atau koordinat medan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa Teorema Desargues berperan sebagai aksioma penentu agar bidang projektif 2D dapat dikoordinatisasi oleh cincin pembagian (skew-field) dan ditanam di ruang 3D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidakbergantungan Teorema Desargues dari aksioma insidensi 2D (David Hilbert, 1899)</li>
    <li>Contoh bidang Moulton (membengkokkan garis bergradien negatif di bawah sumbu $x$)</li>
    <li>Kaitan aljabar: Bidang Desarguesian $\iff$ dapat dikoordinatisasi oleh cincin pembagian (*division ring*) dan dapat ditanam di $\mathbb{P}^3$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bidang Moulton memodifikasi bidang afin $\mathbb{R}^2$ dengan membuat garis bergradien negatif $m \lt 0$ mematahkan gradiennya menjadi $m/2$ saat memasuki $y \lt 0$ (lalu diperluas menjadi bidang projektif); modifikasi ini tetap memenuhi seluruh aksioma insidensi bidang projektif tetapi melanggar Teorema Desargues.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menguji pelanggaran Desargues pada bidang Moulton:</p>
  <ul>
    <li>1. Tempatkan dua segitiga bersesuaian sehingga sisi $AB$ dan $A'B'$ bergradien negatif dan salah satunya melintasi $y=0$ sehingga tertekuk, sedangkan dua sisi lainnya tidak.</li>
    <li>2. Sisi yang tertekuk menggeser titik potong $R$ menjauhi garis penghubung $PQ$.</li>
    <li>3. Simpulkan bahwa eksistensi ruang projektif 3D memaksa Teorema Desargues (Subbab 6.C), namun dalam 2D murni Teorema Desargues harus ditambahkan sebagai aksioma.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada perluasan projektif bidang Moulton, tiga titik potong $P, Q, R$ dari dua segitiga perspektif pusat gagal segaris apabila salah satu garis sisi mengalami pembiasan gradien di $y=0$, membuktikan kemandirian Teorema Desargues dari aksioma insidensi 2D.</p>
  <ul>
    <li>Latihan 1: Mengapa bidang Moulton tetap memenuhi syarat 'setiap dua titik menentukan tepat satu garis' meskipun garis bergradien negatif patah di sumbu $x$?</li>
    <li>Latihan 2: Apa konsekuensi penting bagi bidang projektif apabila Teorema Desargues berlaku, tetapi Teorema Pappus (Bab 7) belum tentu berlaku?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 6 dengan jembatan langsung menuju Teorema Pappus dan sifat komutatif perkalian pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan bukti 3D (Subbab 6.C) dengan fondasi aksiomatik geometri projektif.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua bidang yang memenuhi aksioma insidensi 2D (Bab 1.D) otomatis memenuhi Teorema Desargues; bidang Moulton membuktikan sebaliknya.</p>

  <p><strong>Sumber:</strong> Casse (2006), Bab 6 (Non-Desarguesian Planes); Greenberg (1993), Bab 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Teorema Pappus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Teorema Segienam Pappus dari Aleksandria (abad ke-4 M), bukti projektif dan aljabarnya, implikasinya terhadap komutativitas perkalian (Teorema Hessenberg), serta posisinya sebagai kasus degenerasi Teorema Pascal.</p>

  <details>
  <summary><h3>A. Konfigurasi enam titik pada dua garis dan garis Pappus</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan konfigurasi Teorema Pappus: tiga titik $A, B, C$ pada garis $\ell_1$ dan tiga titik $A', B', C'$ pada garis $\ell_2$ yang dihubungkan secara bersilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar konfigurasi segienam Pappus $AB'CA'BC'$ dan menemukan ketiga titik potong sisi berhadapannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua garis acuan $\ell_1$ (memuat $A,B,C$) dan $\ell_2$ (memuat $A',B',C'$)</li>
    <li>Enam garis hubung silang membentuk segienam: $AB', B'C, CA', A'B, BC', C'A$</li>
    <li>Tiga titik potong berhadapan: $P = AB' \cap A'B$, $Q = AC' \cap A'C$, $R = BC' \cap B'C$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Pappus: Jika $A, B, C$ terletak pada garis $\ell_1$ dan $A', B', C'$ terletak pada garis $\ell_2$ (berbeda dari $\ell_1$), maka ketiga titik potong pasangan garis bersilang $P = AB' \cap A'B$, $Q = AC' \cap A'C$, dan $R = BC' \cap B'C$ selalu kolinear pada satu garis (Garis Pappus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar dan memverifikasi Teorema Pappus:</p>
  <ul>
    <li>1. Gambar dua garis lurus sembarang $\ell_1$ dan $\ell_2$ pada bidang.</li>
    <li>2. Tandai tiga titik $A, B, C$ di $\ell_1$ dan tiga titik $A', B', C'$ di $\ell_2$ (hindari titik potong $\ell_1 \cap \ell_2$).</li>
    <li>3. Hubungkan tiap pasang tak sejajar indeks ($AB'$ & $A'B \to P$, $AC'$ & $A'C \to Q$, $BC'$ & $B'C \to R$) dan cek kelurusan $P, Q, R$ dengan penggaris.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Letakkan $A=(1,0), B=(2,0), C=(4,0)$ pada sumbu $x$ ($\ell_1$) dan $A'=(0,1), B'=(0,2), C'=(0,3)$ pada sumbu $y$ ($\ell_2$). Maka $AB'$ ($2x+y=2$) dan $A'B$ ($x+2y=2$) berpotongan di $P = (2/3, 2/3)$. Garis $AC'$ ($3x+y=3$) dan $A'C$ ($x+4y=4$) berpotongan di $Q = (8/11, 9/11)$. Garis $BC'$ ($3x+2y=6$) dan $B'C$ ($x+2y=4$) berpotongan di $R = (1, 3/2)$? Mari cek: $BC'$: $(2,0)$ ke $(0,3)$ adalah $3x+2y=6$; $B'C$: $(0,2)$ ke $(4,0)$ adalah $x+2y=4$. Kurangkan: $2x = 2 \implies x=1, y=3/2$. Cek kemiringan $PQ$: $\frac{9/11 - 2/3}{8/11 - 2/3} = \frac{5/33}{2/33} = \frac{5}{2}$. Cek kemiringan $PR$: $\frac{3/2 - 2/3}{1 - 2/3} = \frac{5/6}{1/3} = \frac{5}{2}$! Ketiga titik tepat segaris dengan gradien $5/2$!</p>
  <ul>
    <li>Latihan 1: Ulangi verifikasi koordinat bila garis $\ell_1$ ($y=0$) dan $\ell_2$ ($y=2$) sejajar, dengan $A=(0,0), B=(1,0), C=(3,0)$ dan $A'=(0,2), B'=(2,2), C'=(3,2)$.</li>
    <li>Latihan 2: Mengapa menukar label $B'$ dan $C'$ pada $\ell_2$ menghasilkan Garis Pappus yang berbeda?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi dan verifikasi dasar Teorema Pappus sebelum pembuktian formal di Subbab 7.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan konfigurasi segienam dua garis sebagai dasar perbandingan dengan Desargues (Bab 6) dan Pascal (Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan $AA', BB', CC'$ (titik seindeks) alih-alih pasangan silang $AB' \cap A'B$; garis hubung seindeks tidak termasuk pasangan sisi berhadapan dalam segienam Pappus.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Richter-Gebert (2011), Bab 5.</p>
  </details>

  <details>
  <summary><h3>B. Bukti Teorema Pappus via perspektivitas dan koordinat homogen</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Teorema Pappus dengan dua pendekatan saling melengkapi: melalui komposisi perspektivitas (sintetik) dan melalui determinan/identitas aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi bukti aljabar Teorema Pappus dalam koordinat homogen serta bukti sintetiknya menggunakan Teorema Dasar garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti sintetik via proyeksi pada garis: memetakan $(A, B, C, \dots)$ ke $(A', B', C', \dots)$ lewat dua pusat</li>
    <li>Bukti aljabar: mengatur kerangka koordinat sehingga $A=[1:0:0], B=[0:1:0], A'=[0:0:1], C=[1:1:0]$</li>
    <li>Peran kunci sifat komutatif perkalian bilangan real dalam bukti aljabar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memilih $A=[1:0:0], B=[0:1:0], A'=[0:0:1], C'=[1:1:1]$ (atau kerangka serupa), titik $C = [1:1:0]$ pada $AB$ dan $B' = [p:q:r]$ menghasilkan koordinat titik potong $P, Q, R$ yang determinannya lenyap tepat karena $ab = ba$ dalam $\mathbb{R}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ringkas melalui kerangka proyeksi:</p>
  <ul>
    <li>1. Pilih tiga titik $A, B, A'$ sebagai basis standar $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$, dan titik $C'$ (tak kolinear dengan ketiganya jika $\ell_1, \ell_2$ berbeda) sebagai $[1:1:1]$... atau gunakan $C$ pada $AB$ sebagai $[1:c:0]$ dan $B', C'$ pada $\ell_2$.</li>
    <li>2. Hitung $P = (A \times B') \times (A' \times B)$, $Q = (A \times C') \times (A' \times C)$, dan $R = (B \times C') \times (B' \times C)$.</li>
    <li>3. Evaluasi $\det([P, Q, R]) = 0$ dan perhatikan suku-suku $bc - cb$ saling meniadakan karena perkalian komutatif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam kerangka dengan $\ell_1: z=0$, $\ell_2: x=0$? Lebih mudah: pilih $\ell_1 \cap \ell_2 = O = [0:0:1]$, $A=[1:0:0], A'=[0:1:0]$, dan $B=[1:0:b], C=[1:0:c]$, $B'=[0:1:b'], C'=[0:1:c']$. Dengan substitusi langsung: garis $AB'$ adalah $[0 : -b' : 1]$, garis $A'B$ adalah $[-b : 0 : 1]$, sehingga titik potong $P = AB' \cap A'B = [b' : b : b b']$. Demikian pula $Q = [c' : c : c c']$. Untuk $R = BC' \cap B'C$: $BC'$ melalui $[1:0:b]$ dan $[0:1:c']$, yaitu $[-b : -c' : 1]$? Cek: $(-b)(1)+(-c')(0)+1(b)=0$ dan $(-b)(0)+(-c')(1)+1(c')=0$, benar! Garis $B'C$ adalah $[-c : -b' : 1]$. Maka $R = [-b:-c':1] \times [-c:-b':1] = (b'-c',\; b-c,\; bb'-cc') = (b'-c', b-c, bb'-cc')$. Karena $P - Q = (b'-c', b-c, bb'-cc') = R$, maka $P, Q, R$ persis segaris!</p>
  <ul>
    <li>Latihan 1: Verifikasi seluruh hasil kali silang pada contoh di atas langkah demi langkah.</li>
    <li>Latihan 2: Mengapa bukti aljabar di atas gagal apabila sistem bilangan dasar memiliki perkalian tak komutatif ($bb' \neq b'b$)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Membatasi pembahasan bukti pada medan komutatif $\mathbb{R}$ (atau $\mathbb{C}$); generalisasi ke cincin non-komutatif disinggung di Subbab 7.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aljabar hasil kali silang (Bab 3.C) dengan sifat komutatif aljabar yang diungkap Hessenberg.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bukti Teorema Pappus lebih mudah menggunakan ruang 3D seperti Desargues; Teorema Pappus bersifat murni 2D-komutatif dan tidak memiliki bukti 3D tanpa mengandaikan medan komutatif.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5; Coxeter (2003), Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Konfigurasi (9_3) Pappus dan dualitasnya</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis simetri kombinatorial konfigurasi 9 titik dan 9 garis dalam Teorema Pappus serta bentuk dualnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan 9 titik dan 9 garis dalam konfigurasi Pappus serta merumuskan Teorema Dual Pappus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur $(9_3, 9_3)$: 9 titik ($A,B,C, A',B',C', P,Q,R$) dan 9 garis (3 titik per garis, 3 garis per titik)</li>
    <li>Tiga segitiga yang saling tersusun siklik pada konfigurasi Pappus</li>
    <li>Dual Pappus: enam garis terbagi dua berkas titik $O_1, O_2$ menghasilkan tiga garis hubung yang konkuran di satu titik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi Pappus memuat 9 titik dan 9 garis ($9 \times 3 = 27$ insidensi); dengan menukar kata titik dan garis, Dual Teorema Pappus menyatakan bahwa jika tiga garis $a,b,c$ melalui titik $O_1$ dan tiga garis $a',b',c'$ melalui titik $O_2$, maka tiga garis $(a \cap b')(a' \cap b)$, $(a \cap c')(a' \cap c)$, dan $(b \cap c')(b' \cap c)$ berpotongan di satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun diagram Dual Teorema Pappus:</p>
  <ul>
    <li>1. Tandai dua titik pusat berbeda $O_1$ dan $O_2$ (pengganti $\ell_1$ dan $\ell_2$).</li>
    <li>2. Gambar tiga sinar $a, b, c$ dari $O_1$ dan tiga sinar $a', b', c'$ dari $O_2$.</li>
    <li>3. Tandai titik potong silang $X_1 = a \cap b', Y_1 = a' \cap b$ lalu tarik garis $p = X_1 Y_1$; ulangi untuk $q$ dan $r$, lalu verifikasi $p, q, r$ bertemu di satu titik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada koordinat dengan $O_1 = [1:0:0]$ (berkas garis horizontal $y = k$) dan $O_2 = [0:1:0]$ (berkas garis vertikal $x = k'$), enam garis membentuk kisi $3\times 3$ persegi panjang. Tiga garis diagonal pasangan silang persegi panjang pada kisi tersebut otomatis berpotongan di satu titik bersama!</p>
  <ul>
    <li>Latihan 1: Daftarkan ke-9 titik dan ke-9 garis pada konfigurasi Pappus dan periksa bahwa setiap titik tepat dilalui 3 garis.</li>
    <li>Latihan 2: Mengapa konfigurasi Pappus $(9_3)$ juga dapat dipandang sebagai tiga segitiga yang masing-masing bertitik sudut di sisi segitiga berikutnya?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kombinatorika $(9_3)$ dan dual langsungnya tanpa membahas graf Levi Pappus secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis konfigurasi Desargues $(10_3)$ (Bab 6.E) dan menyiapkan konsep dualitas penuh pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan $\ell_1, \ell_2$, dan Garis Pappus ke dalam hitungan 9 garis sehingga hanya menghitung 6 garis penghubung segienam.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Richter-Gebert (2011), Bab 5.</p>
  </details>

  <details>
  <summary><h3>D. Teorema Hessenberg: Pappus mengimplikasikan Desargues</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan hasil terkenal Gerhard Hessenberg (1905) bahwa dalam bidang projektif 2D, Teorema Pappus lebih kuat daripada Teorema Desargues.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hierarki aksioma bidang projektif: Pappus $\implies$ Desargues $\implies$ Aksioma Insidensi, beserta makna aljabarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Hessenberg (1905): jika Teorema Pappus berlaku pada bidang projektif, maka Teorema Desargues pasti berlaku</li>
    <li>Ketidakberlakuan arah sebaliknya: terdapat bidang Desarguesian yang non-Pappusian (dibangun di atas kuaternion $\mathbb{H}$)</li>
    <li>Peta korespondensi aljabar: Bidang $\mathbb{P}^2$ berbasis medan komutatif $\iff$ Pappus berlaku; berbasis cincin pembagian $\iff$ Desargues berlaku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam hierarki aksiomatik geometri projektif, berlaku rantai implikasi ketat: **Medan Komutatif $\iff$ Teorema Pappus $\implies$ Teorema Desargues $\iff$ Cincin Pembagian (Skew-Field) $\implies$ Bidang Insidensi Umum**.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur konseptual bukti Hessenberg (sketsa dua segitiga tambahan):</p>
  <ul>
    <li>1. Diberikan dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ perspektif dari $O$.</li>
    <li>2. Susun segitiga perantara dengan memotong garis sisi oleh garis hubung tertentu agar muncul dua konfigurasi enam titik dua garis (syarat Pappus).</li>
    <li>3. Terapkan Teorema Pappus sebanyak tiga kali untuk memaksa titik-titik potong sisi berhadapan $P, Q, R$ jatuh pada satu garis lurus.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bidang projektif di atas aljabar kuaternion Hamilton $\mathbb{HP}^2$ (di mana $i \cdot j = k \neq -k = j \cdot i$, tak komutatif) dapat ditanam di ruang $\mathbb{HP}^3$ sehingga memenuhi **Teorema Desargues**, tetapi melanggar **Teorema Pappus** karena perkaliannya tidak komutatif.</p>
  <ul>
    <li>Latihan 1: Jelaskan mengapa pada bidang projektif berhingga $\mathbb{PG}(2,q)$ (berdasarkan Teorema Wedderburn bahwa setiap cincin pembagian berhingga pasti komutatif), setiap bidang berhingga Desarguesian otomatis memenuhi Teorema Pappus.</li>
    <li>Latihan 2: Urutkan dari yang paling lemah ke paling kuat: Aksioma Insidensi 2D, Teorema Pappus, dan Teorema Desargues.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menyajikan alur konseptual Hessenberg dan peta aljabar tanpa menguraikan seluruh kasus degenerasi bukti Hessenberg satu per satu.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 dan Bab 7 ke dalam satu kerangka aksiomatik yang lengkap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Teorema Desargues lebih kuat daripada Teorema Pappus karena Desargues memerlukan ruang 3D; justru secara aljabar komutativitas (Pappus) adalah syarat lebih ketat daripada asosiatifitas cincin pembagian (Desargues).</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Casse (2006), Bab 5–6.</p>
  </details>

  <details>
  <summary><h3>E. Pappus sebagai kasus merosot Teorema Pascal pada dua garis</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bahwa gabungan dua garis lurus $\ell_1 \cup \ell_2$ adalah irisan kerucut merosot berderajat 2, sehingga Teorema Pappus merupakan kasus khusus Teorema Pascal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan segienam Pappus di dua garis dengan segienam Pascal pada elips/hiperbola dan memahami kesatuan derajat dua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konik merosot (*degenerate conic*): $L_1(x,y,z) \cdot L_2(x,y,z) = 0$</li>
    <li>Segienam tertulis di atas $\ell_1 \cup \ell_2$ dengan simpul bergantian pada kedua garis</li>
    <li>Transisi mulus saat hiperbola menyempit mendekati dua asimptotnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan dua garis $\ell_1$ dan $\ell_2$ memenuhi persamaan kuadrat homogen $(\mathbf{l}_1^T\mathbf{p})(\mathbf{l}_2^T\mathbf{p}) = 0$, sehingga merupakan sebuah irisan kerucut merosot; Teorema Pappus adalah batas Teorema Pascal saat parameter hiperbola menuju asimptotnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cara memetakan segienam Pappus ke dalam kerangka Pascal:</p>
  <ul>
    <li>1. Pilih 6 titik pada sebuah hiperbola berurut $(1, 2, 3, 4, 5, 6)$ di mana titik ganjil $(1,3,5)$ mendekati asimptot $\ell_1$ dan titik genap $(2,4,6)$ mendekati asimptot $\ell_2$.</li>
    <li>2. Identifikasi $1=A, 2=B', 3=C, 4=A', 5=B, 6=C'$.</li>
    <li>3. Garis Pascal $(12 \cap 45)$, $(23 \cap 56)$, $(34 \cap 61)$ tepat menjadi Garis Pappus $(AB' \cap A'B)$, $(B'C \cap BC')$, $(CA' \cap C'A)$!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hiperbola $xy = \varepsilon z^2$, ketika $\varepsilon \to 0^+$, hiperbola tersebut merosot menjadi pasangan sumbu koordinat $xy = 0$ ($\ell_1: y=0$ dan $\ell_2: x=0$). Enam titik pada hiperbola tetap menghasilkan tiga titik potong sisi berhadapan yang kolinear di sepanjang limit $\varepsilon \to 0$.</p>
  <ul>
    <li>Latihan 1: Berikan label siklus 1–6 pada titik $A, B, C, A', B', C'$ untuk memverifikasi bahwa tiga pasang sisi berhadapan segienam $1-2-3-4-5-6$ tepat sama dengan pasangan Teorema Pappus.</li>
    <li>Latihan 2: Apa jadinya apabila dua titik pada garis yang sama tidak berselang-seling antara $\ell_1$ dan $\ell_2$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 7 sebagai jembatan langsung menuju konik penuh (Teorema Pascal dan Brianchon) pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7 dengan teori irisan kerucut di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 6 titik pada $\ell_1 \cup \ell_2$ tanpa berselang-seling antar kedua garis; jika dua titik berurutan berada di garis yang sama, sisi segienam berimpit dengan $\ell_1$ atau $\ell_2$ sehingga konfigurasi merosot.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5 & 9; Coxeter (2003), Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Dualitas titik dan garis</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan Prinsip Dualitas bidang projektif sebagai simetri total antara konsep titik dan garis, baik secara aksiomatik, aljabar linear ($\mathbf{l}^T\mathbf{p}=0$), maupun transformasi korelasi.</p>

  <details>
  <summary><h3>A. Prinsip dualitas bidang projektif secara aksiomatik</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa seluruh aksioma dasar bidang projektif $\mathbb{P}^2$ tetap sahih apabila kata 'titik' dan 'garis' ditukar satu sama lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kamus dualitas dan menerjemahkan sembarang pernyataan insidensi menjadi pernyataan dualnya secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kamus dualitas bidang: titik $\leftrightarrow$ garis, terletak pada $\leftrightarrow$ melalui, kolinear $\leftrightarrow$ konkuran, garis hubung $\leftrightarrow$ titik potong</li>
    <li>Bukti metateorema dualitas dari kesimetrian tiga aksioma $\mathbb{P}^2$</li>
    <li>Dual konfigurasi: segitiga swa-dual, kuadrangel lengkap $\leftrightarrow$ kuadrilateral lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena setiap aksioma bidang projektif $\mathbb{P}^2$ apabila dipertukarkan istilah *titik* dan *garis*-nya tetap menjadi aksioma $\mathbb{P}^2$, maka untuk setiap teorema $T$ yang terbukti di $\mathbb{P}^2$, pernyataan dualnya $T^*$ otomatis benar tanpa bukti ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menerjemahkan teorema $T$ menjadi dualnya $T^*$:</p>
  <ul>
    <li>1. Ganti setiap kemunculan 'titik' dengan 'garis' dan 'garis' dengan 'titik'.</li>
    <li>2. Ganti 'titik $A$ dan $B$ dihubungkan oleh garis $\ell$' menjadi 'garis $a$ dan $b$ berpotongan di titik $L$'.</li>
    <li>3. Ganti 'kolinear' (terletak pada satu garis) menjadi 'konkuran' (melalui satu titik), serta 'kuadrangel' menjadi 'kuadrilateral'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'Tiga titik $P, Q, R$ yang dibentuk oleh perpotongan tiga pasang sisi berhadapan dari kuadrangel lengkap tidak pernah kolinear (di $\mathbb{RP}^2$)' memiliki dual: 'Tiga garis $p, q, r$ yang menghubungkan tiga pasang titik sudut berhadapan dari kuadrilateral lengkap tidak pernah konkuran'.</p>
  <ul>
    <li>Latihan 1: Tuliskan pernyataan dual dari definisi 'sebuah berkas garis adalah himpunan semua garis yang melalui satu titik tetap $O$'.</li>
    <li>Latihan 2: Mengapa Prinsip Dualitas gagal berlaku pada bidang Euclid biasa? (petunjuk: cek aksioma kesejajaran).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dualitas bidang 2D ($\mathbb{RP}^2$); pada ruang 3D ($\mathbb{RP}^3$), titik berpasangan dual dengan bidang sedangkan garis berpasangan dual dengan garis.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan pengamatan dualitas pada Bab 2.D, Bab 6.B, dan Bab 7.C ke dalam satu prinsip umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar istilah metrik seperti 'jarak' dan 'sudut' dalam dualitas projektif murni; dualitas projektif hanya berlaku bagi konsep insidensi, projektivitas, dan konik.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2–3; Casse (2006), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Dualitas aljabar melalui hasil kali skalar dan ruang dual</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan akar aljabar linear Prinsip Dualitas: ruang titik $\mathbb{P}(V)$ dan ruang garis $\mathbb{P}(V^*)$ saling berkorespondensi lewat $\mathbf{l}^T\mathbf{p} = 0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesetaraan aljabar antara titik $\mathbf{p} \in \mathbb{RP}^2$ dan garis $\mathbf{l} \in (\mathbb{RP}^2)^*$ serta merepresentasikan titik sebagai selubung berkas garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ruang vektor $V = \mathbb{R}^3$ (titik) dan ruang fungsional linear $V^*$ (garis)</li>
    <li>Simetri penuh pada persamaan insidensi $\mathbf{l}^T \mathbf{p} = \mathbf{p}^T \mathbf{l} = 0$</li>
    <li>Persamaan garis dalam koordinat titik vs persamaan titik dalam koordinat garis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di $\mathbb{RP}^2$, sebuah titik $\mathbf{p}_0 = [x_0:y_0:z_0]^T$ tidak hanya dipandang sebagai koordinat titik, melainkan juga sebagai himpunan semua garis $\mathbf{l} = [a:b:c]^T$ yang memenuhi persamaan linear $x_0 a + y_0 b + z_0 c = 0$ di ruang dual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bekerja secara simetris dalam ruang titik dan ruang dual garis:</p>
  <ul>
    <li>1. Nyatakan masalah insidensi sebagai matriks vektor $3$-komponen tanpa membedakan apakah entri itu titik atau garis.</li>
    <li>2. Gunakan operasi $\times$ untuk garis hubung dua titik sekaligus titik potong dua garis.</li>
    <li>3. Gunakan $\det([\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3]) = 0$ untuk uji kolinearitas tiga titik sekaligus uji konkurensi tiga garis.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $[2 : -1 : 1]^T$ dalam ruang garis dinyatakan oleh persamaan linear $2a - b + c = 0$. Tiga garis $[1:2:0]^T$, $[0:1:1]^T$, dan $[1:1:-1]^T$ semuanya memenuhi $2a - b + c = 0$, membuktikan bahwa ketiga garis tersebut konkuran di titik $[2:-1:1]^T$.</p>
  <ul>
    <li>Latihan 1: Carilah titik temu berkas garis yang memenuhi persamaan dual $3a + 4b - 5c = 0$.</li>
    <li>Latihan 2: Mengapa dalam pemrograman geometri projektif, kelas `Point` dan `Line` sering memakai satu representasi data `Vec3` yang sama?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dualitas aljabar $\mathbb{R}^3$ tanpa membahas aljabar tensor eksterior $\Lambda^k V$.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan fondasi aljabar bagi dualitas Bab 8.A serta korelasi dan polaritas pada Subbab 8.C–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien garis $\mathbf{l} = [a:b:c]^T$ bertransformasi sama dengan $\mathbf{p}$ di bawah $H$; karena $\mathbf{l}$ berasal dari ruang dual $V^*$, ia wajib bertransformasi dengan $H^{-T}$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
  </details>

  <details>
  <summary><h3>C. Korelasi dan polaritas sebagai pemetaan titik ke garis</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan transformasi korelasi (pemetaan linear dari titik ke garis) dan kasus simetrisnya yang disebut polaritas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kolineasi (titik $\to$ titik) dari korelasi (titik $\to$ garis) serta menguji apakah suatu korelasi bersifat polaritas (involusi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi korelasi: $\mathbf{l} = A\mathbf{p}$ dengan matriks tak singular $A \in GL(3,\mathbb{R})$</li>
    <li>Komposisi dua korelasi selalu menghasilkan sebuah kolineasi</li>
    <li>Definisi polaritas: korelasi yang bersifat involusi ($\mathbf{p}$ berada pada $A\mathbf{q}$ $\iff$ $\mathbf{q}$ berada pada $A\mathbf{p}$, terjadi bila $A^T = A$ atau $A^T = -A$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah pemetaan $\kappa: \mathbb{RP}^2 \to (\mathbb{RP}^2)^*$ berbentuk $\mathbf{l} = A\mathbf{p}$ disebut polaritas jika dan hanya jika $\kappa^2 = \text{id}$; pada dimensi 2 ($3\times 3$, determinan tak nol), syarat involusi memaksa $A$ simetris ($A^T = A$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menguji sebuah matriks korelasi $A$ dan mencari konik insidensinya:</p>
  <ul>
    <li>1. Periksa apakah $A$ simetris ($A^T = A$); jika ya, $A$ mendefinisikan suatu polaritas.</li>
    <li>2. Cari himpunan titik swa-konjugat (titik yang terletak pada garis polarnya sendiri): $\mathbf{p}^T A \mathbf{p} = 0$.</li>
    <li>3. Apabila terdapat solusi real tak trivial (nilai eigen $A$ berbeda tanda), himpunan titik swa-konjugat membentuk irisan kerucut real.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks $A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{pmatrix}$ simetris dan mendefinisikan polaritas terhadap lingkaran satuan: titik $\mathbf{p} = [x:y:z]^T$ dipetakan ke garis polar $[x : y : -z]^T$. Titik swa-konjugatnya memenuhi $x^2 + y^2 - z^2 = 0$ (lingkaran satuan itu sendiri!). Sebaliknya, $B = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ adalah polaritas eliptik tanpa titik swa-konjugat real ($x^2+y^2+z^2=0$).</p>
  <ul>
    <li>Latihan 1: Hitung garis polar dari titik $(3, 4)$ terhadap polaritas $A = \text{diag}(1, 1, -1)$ dan verifikasi bahwa garis polar melalui $(0,0)$ hanya bila titiknya di tak hingga.</li>
    <li>Latihan 2: Mengapa matriks antisimetris $3\times 3$ ($A^T = -A$) selalu berdeterminan nol sehingga tidak dapat menjadi polaritas di $\mathbb{RP}^2$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada korelasi dan polaritas di $\mathbb{RP}^2$; sifat lengkap konik sebagai selubung garis singgung dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kutub–polar Bab 5.D dengan kerangka teoretis dualitas sebelum memasuki Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap korelasi tak simetris ($A^T \neq A$) tetap memiliki sifat 'jika $P$ di polar $Q$, maka $Q$ di polar $P$'; kesimetrian timbal balik tersebut hanya berlaku pada polaritas ($A^T = A$).</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 6; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>D. Dual kurva: konik titik versus konik garis (selubung garis singgung)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan dua cara pandang yang saling dual terhadap irisan kerucut: himpunan titik $\mathbf{p}^T C \mathbf{p} = 0$ dan selubung garis singgung $\mathbf{l}^T C^* \mathbf{l} = 0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan konik garis $C^* = C^{-1}$ (atau adjugate $C$) dari konik titik $C$ dan menentukan apakah suatu garis menyinggung konik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konik titik (*point conic*): $\mathbf{p}^T C \mathbf{p} = 0$</li>
    <li>Konik garis (*line conic* / *dual conic*): $\mathbf{l}^T C^* \mathbf{l} = 0$ dengan $C^* = \operatorname{adj}(C)$ (sebanding $C^{-1}$ bila tak singular)</li>
    <li>Syarat garis $\mathbf{l}$ menyinggung konik $C$: $\mathbf{l}^T C^{-1} \mathbf{l} = 0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah garis $\mathbf{l}$ menyinggung konik tak singular $C$ di titik $\mathbf{p}$ apabila $\mathbf{l} = C\mathbf{p}$ dan $\mathbf{p}^T C \mathbf{p} = 0$; substitusi $\mathbf{p} = C^{-1}\mathbf{l}$ menghasilkan syarat kuadratik murni dalam koordinat garis: $\mathbf{l}^T C^{-1} \mathbf{l} = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menguji garis singgung dan mencari titik singgungnya secara aljabar:</p>
  <ul>
    <li>1. Hitung $C^* = C^{-1}$ (atau $\operatorname{adj}(C)$ untuk menghindari pecahan).</li>
    <li>2. Uji garis $\mathbf{l}$: hitung $S = \mathbf{l}^T C^* \mathbf{l}$; jika $S = 0$, garis tepat menyinggung konik.</li>
    <li>3. Titik singgungnya langsung diberikan oleh $\mathbf{p} = C^* \mathbf{l}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lingkaran satuan $C = \text{diag}(1, 1, -1)$ memiliki $C^* = C^{-1} = \text{diag}(1, 1, -1)$. Uji garis $x + y - \sqrt{2}z = 0$ ($\mathbf{l} = [1 : 1 : -\sqrt{2}]^T$): $\mathbf{l}^T C^* \mathbf{l} = 1^2 + 1^2 - (\sqrt{2})^2 = 0$ (menyinggung!). Titik singgungnya ialah $\mathbf{p} = C^* \mathbf{l} = [1 : 1 : \sqrt{2}]^T = (1/\sqrt{2}, 1/\sqrt{2})$.</p>
  <ul>
    <li>Latihan 1: Tentukan matriks konik garis $C^*$ untuk elips $\frac{x^2}{4} + \frac{y^2}{9} - z^2 = 0$, lalu uji apakah garis $3x + 4y - 10z = 0$ menyinggung elips tersebut.</li>
    <li>Latihan 2: Apa bentuk konik garis $C^* = \operatorname{adj}(C)$ apabila $C$ merosot menjadi sepasang garis berpotongan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dualitas konik derajat dua; dual kurva derajat lebih tinggi hanya disinggung sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat langsung untuk membuktikan Teorema Brianchon sebagai dual Teorema Pascal pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap persamaan $\mathbf{l}^T C^* \mathbf{l} = 0$ menghasilkan sekumpulan titik; himpunan solusinya adalah sekumpulan garis singgung yang menyelubungi kurva konik.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 4.</p>
  </details>

  <details>
  <summary><h3>E. Contoh berpasangan: Menara segitiga dan dualitas konstruksi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Prinsip Dualitas secara langsung untuk menyelesaikan soal konstruksi dan membuktikan kesetaraan dua masalah geometris yang tampak berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah masalah konstruksi titik yang sulit (misal titik potong di luar kertas) menjadi masalah garis dualnya atau menyelesaikannya dengan sifat dual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan masalah konstruksi titik ke masalah garis</li>
    <li>Contoh penerapan: melukis garis melalui titik $P$ dan titik potong dua garis yang jauh di luar kanvas memakai konfigurasi dual/Desargues</li>
    <li>Penggunaan dualitas untuk menggandakan jumlah teorema geometri dengan usaha separuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam masalah konstruksi, setiap konfigurasi garis yang berpotongan di luar bidang gambar dapat diselesaikan melalui konstruksi segitiga perspektif Desargues (dengan memilih pusat dan sisi di dalam kanvas) yang menjamin garis baru melewati titik potong jauh tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyelesaikan konstruksi 'titik potong di luar kertas' memakai Desargues:</p>
  <ul>
    <li>1. Diberikan dua garis $\ell_1, \ell_2$ yang berpotongan di titik $X$ (di luar kertas) dan titik $P$ di dalam kertas.</li>
    <li>2. Bentuk segitiga $\triangle PAB$ dengan $A \in \ell_1$ dan $B \in \ell_2$, lalu buat segitiga kedua $\triangle P'A'B'$ dengan $A' \in \ell_1, B' \in \ell_2$ sedemikian hingga $PA \parallel P'A'$? Lebih umum: buat $AA'$ dan $BB'$ pada $\ell_1, \ell_2$ dan tarik dua pasang garis paralel/berpotongan pada satu sumbu $\ell$ yang dipilih agar garis sisi $AB$ dan $A'B'$ berpotongan di $R \in \ell$.</li>
    <li>3. Garis penghubung $PP'$ (yang ditentukan oleh $P' = Q P$? Tepatnya: pilih sumbu $\ell$, cari $R = AB \cap A'B'$, tarik garis $R$ atau pilih $P'$ pada garis melalui $P$ dan pusatnya) memaksa $PP'$ melewati $X = \ell_1 \cap \ell_2$!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menarik garis melalui $P$ menuju perpotongan jauh $\ell_1 \cap \ell_2 = X$: tarik dua garis transversal melalui $P$ memotong $\ell_1, \ell_2$ di $(A_1, B_1)$ dan $(A_2, B_2)$? Cara paling bersih memakai kebalikan Desargues: pilih sumbu $\ell$ melalui $P$ tidak... tepatnya tetapkan $\triangle PAB$ dengan $A \in \ell_1, B \in \ell_2$, pilih dua titik lain $A' \in \ell_1, B' \in \ell_2$, perpanjang $AB$ dan $A'B'$ berpotongan di $R$. Tarik garis $\ell_{\text{sumbu}}$ melalui $R$, potongkan dengan $PA$ di $Q_1$ dan $PB$ di $Q_2$? Cukup satu garis bantu: tarik $A'Q_1$ dan $B'Q_2$ berpotongan di $P'$, maka menurut kebalikan Teorema Desargues pada $\triangle PAB$ dan $\triangle P'A'B'$ (yang sisi-sisinya berpotongan di $R, Q_1, Q_2$ kolinear pada $\ell_{\text{sumbu}}$), garis $PP'$ pasti berpotongan dengan $\ell_1 = AA'$ dan $\ell_2 = BB'$ di satu titik $X$!</p>
  <ul>
    <li>Latihan 1: Uji konstruksi Desargues di atas dengan koordinat: $\ell_1: y=0{,}1x$, $\ell_2: y=-0{,}1x + 2$ (berpotongan di $X=(10, 1)$), dan $P=(0, 1)$, seluruh konstruksi di dalam kotak $x \in [0, 3]$.</li>
    <li>Latihan 2: Bagaimana konstruksi ini diterapkan oleh pelukis atau arsitek saat titik hilang jatuh jauh di luar papan gambar?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 dengan aplikasi praktis dualitas dan Desargues sebelum masuk ke teori konik pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Teorema Desargues (Bab 6) dengan teknik gambar perspektif (Bab 11–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis ke titik hilang luar dengan menaksir kemiringannya secara visual; konstruksi berbasis Desargues menjamin ketepatan proyeksi murni hanya dengan penggaris di dalam area gambar.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Richter-Gebert (2011), Bab 4–5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Konik dalam pandangan projektif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan elips, parabola, dan hiperbola sebagai satu objek tunggal di $\mathbb{RP}^2$, mengklasifikasikannya berdasarkan perpotongan dengan $\ell_\infty$, serta membuktikan Teorema Pascal dan Teorema Brianchon.</p>

  <details>
  <summary><h3>A. Penyatuan elips, parabola, dan hiperbola pada bidang projektif</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa seluruh irisan kerucut tak merosot saling ekuivalen di bawah transformasi projektif ($H$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa elips, parabola, dan hiperbola dapat diubah satu sama lain dengan homografi $PGL(3,\mathbb{R})$ dan mengklasifikasikannya menurut jumlah titik potong dengan $\ell_\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kanonik tunggal konik tak merosot di $\mathbb{RP}^2$: $X^2 + Y^2 - Z^2 = 0$</li>
    <li>Klasifikasi afin berdasarkan perpotongan dengan $\ell_\infty$ ($Z=0$): 0 titik (Elips), 1 titik singgung (Parabola), 2 titik berbeda (Hiperbola)</li>
    <li>Transformasi eksplisit yang memetakan lingkaran $x^2+y^2=z^2$ menjadi parabola $y z = x^2$ atau hiperbola $xy = z^2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di $\mathbb{RP}^2$, setiap konik real tak merosot ekuivalen projektif dengan $X^2 + Y^2 - Z^2 = 0$; jenis afinnya ditentukan oleh diskriminan submatriks $2\times 2$ kiri atas $C_{2\times 2}$: $\det(C_{2\times 2}) \gt 0$ (elips, $0$ titik di $\ell_\infty$), $= 0$ (parabola, $1$ titik di $\ell_\infty$), dan $\lt 0$ (hiperbola, $2$ titik di $\ell_\infty$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengklasifikasikan konik homogen $Ax^2 + Bxy + Cy^2 + Dxz + Eyz + Fz^2 = 0$:</p>
  <ul>
    <li>1. Susun matriks simetris $3\times 3$ dari konik tersebut dan pastikan $\det(C) \neq 0$ (tak merosot).</li>
    <li>2. Tetapkan $z = 0$ untuk mencari perpotongan dengan $\ell_\infty$: $Ax^2 + Bxy + Cy^2 = 0$.</li>
    <li>3. Evaluasi diskriminan $\Delta = B^2 - 4AC$: jika $\Delta \lt 0$ (elips), $\Delta = 0$ (parabola), $\Delta \gt 0$ (hiperbola).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran $x^2 + y^2 - z^2 = 0$, substitusi $X = x, Y = \frac{y-z}{2}, Z = \frac{y+z}{2}$ mengubah $x^2 + (Y+Z)^2 - (Z-Y)^2 = 0 \implies x^2 + 4YZ = 0$, atau setelah menukar $y \leftrightarrow z$ diperoleh parabola $y z = x^2$! Secara visual, memiringkan bidang gambar pada kerucut mengubah irisan lingkaran menjadi parabola (saat $\ell_\infty$ menyinggung konik di $[0:1:0]$) atau hiperbola (saat $\ell_\infty$ memotong konik di dua titik).</p>
  <ul>
    <li>Latihan 1: Tentukan titik potong hiperbola $x^2 - 4y^2 - z^2 = 0$ dengan garis di tak hingga $z = 0$ dan hubungkan hasilnya dengan persamaan kedua asimptotnya.</li>
    <li>Latihan 2: Mengapa setiap parabola sejatinya memiliki sumbu simetri yang mengarah ke titik singgung tunggalnya pada $\ell_\infty$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konik real tak merosot; konik imajiner $x^2+y^2+z^2=0$ dan konik merosot (sepasang garis) hanya dipakai sebagai pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas teori invarian konik dari Bab 5.C–D ke dalam klasifikasi lengkap irisan kerucut.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parabola bersifat 'terbuka' secara mutlak; di bidang projektif $\mathbb{RP}^2$, parabola adalah kurva tertutup penuh yang tepat menyinggung garis di tak hingga di satu titik.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi konik projektif menurut Steiner (dua berkas garis)</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari teorema Jacob Steiner (1832) yang membangkitkan irisan kerucut murni dari perpotongan dua berkas garis yang dihubungkan oleh suatu projektivitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi titik-titik pada konik melalui dua titik acuan $P$ dan $Q$ menggunakan projektivitas antar dua berkas garis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi Steiner: himpunan titik potong $g \cap \tau(g)$ untuk projektivitas $\tau$ antara berkas garis di $P$ dan di $Q$</li>
    <li>Mengapa jika $\tau$ adalah perspektivitas (garis $PQ$ dipetakan ke dirinya sendiri), hasilnya merosot menjadi satu garis lurus + $PQ$</li>
    <li>Penentuan unik konik melalui 5 titik dari konstruksi Steiner</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan dua titik berbeda $P, Q$ dan suatu projektivitas non-perspektif $\tau$ dari berkas garis melalui $P$ ke berkas garis melalui $Q$, lokus titik potong $\{g \cap \tau(g)\}$ membentuk sebuah irisan kerucut tak merosot yang melalui $P$ dan $Q$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur melukis titik ke-6 konik melalui 5 titik $P, Q, A, B, C$ menurut Steiner:</p>
  <ul>
    <li>1. Tetapkan dua titik $P$ dan $Q$ sebagai pusat berkas sinar.</li>
    <li>2. Proyeksi $P(A,B,C)$ dan $Q(A,B,C)$ mengunci projektivitas $\tau$ secara unik karena tiga pasang garis menentukan projektivitas.</li>
    <li>3. Pilih sinar baru $g$ melalui $P$, temukan bayangannya $\tau(g)$ melalui $Q$ (dengan komposisi dua perspektivitas), lalu tandai titik potong $D = g \cap \tau(g)$ pada konik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $P=(0,0)$ dan $Q=(1,0)$, ambil berkas melalui $P$ bergradien $m$ ($y = mx$) dan pasangkan dengan berkas melalui $Q$ dengan aturan projektif $y = \frac{1}{m}(x - 1)$? Tepatnya $(m) \mapsto (-1/m)$ (sudut siku-siku!). Titik potong $y=mx$ dan $y = -\frac{1}{m}(x-1)$ memenuhi $x(x-1) + y^2 = 0$, yang tepat membentuk lingkaran berdiameter $PQ$!</p>
  <ul>
    <li>Latihan 1: Ulangi contoh di atas dengan aturan $\tau(m) = 2m$ (gradien berkas $Q$ selalu dua kali gradien berkas $P$) dan identifikasi jenis konik yang terbentuk.</li>
    <li>Latihan 2: Mengapa proyeksi perspektif antar berkas ($\tau(PQ) = PQ$) tidak menghasilkan konik melengkung melainkan garis lurus?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi Steiner untuk konik titik; bentuk dualnya (konik garis sebagai penghubung dua deret titik projektif) dibahas singkat sebagai perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan dasar konseptual bagi Teorema Pascal (Subbab 9.C) dan Teorema Chasles (Bab 5.D).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pasangan garis $PQ$ yang dipetakan ke dirinya sendiri oleh $\tau$; bila $\tau(PQ)=PQ$, berkas $P$ dan $Q$ menjadi perspektif sehingga lokusnya pecah menjadi garis $PQ$ dan satu garis lurus lain.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Segienam Mistik Pascal</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Teorema Blaise Pascal (1640) bahwa tiga titik potong sisi berhadapan dari segienam yang tertulis pada suatu irisan kerucut selalu kolinear.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan Teorema Pascal untuk mencari garis singgung di satu titik pada konik dan membuktikan kolinearitas pada berbagai posisi titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam titik berurut $1, 2, 3, 4, 5, 6$ pada konik tak merosot (dalam urutan mana pun)</li>
    <li>Tiga titik potong sisi berhadapan: $P = 12 \cap 45$, $Q = 23 \cap 56$, $R = 34 \cap 61$</li>
    <li>Garis Pascal yang memuat $P, Q, R$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Pascal: Jika enam titik $P_1, P_2, P_3, P_4, P_5, P_6$ terletak pada satu irisan kerucut, maka ketiga titik potong pasangan sisi berhadapannya $(P_1 P_2 \cap P_4 P_5)$, $(P_2 P_3 \cap P_5 P_6)$, dan $(P_3 P_4 \cap P_6 P_1)$ selalu terletak pada satu garis lurus (Garis Pascal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur memakai kasus limit Teorema Pascal untuk melukis garis singgung di $P_1$ hanya dengan penggaris:</p>
  <ul>
    <li>1. Diberikan 5 titik $P_1, P_2, P_3, P_4, P_5$ pada konik, buat $P_6 \to P_1$ sehingga sisi $P_6 P_1$ menjadi garis singgung di $P_1$.</li>
    <li>2. Hitung titik potong dua pasang sisi yang diketahui: $P = P_1 P_2 \cap P_4 P_5$ dan $Q = P_2 P_3 \cap P_5 P_1$.</li>
    <li>3. Tarik Garis Pascal $PQ$, potongkan dengan $P_3 P_4$ untuk mendapatkan $R$; garis $P_1 R$ tepat adalah garis singgung konik di $P_1$!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil 6 titik pada lingkaran $x^2+y^2=25$: $P_1=(5,0), P_2=(4,3), P_3=(0,5), P_4=(-3,4), P_5=(-5,0), P_6=(0,-5)$. Sisi $P_1 P_2$ ($3x+y=15$) dan $P_4 P_5$ ($2x-y=-10$) berpotongan di $P = (1, 12)$. Sisi $P_2 P_3$ ($x+2y=10$) dan $P_5 P_6$ ($x+y=-5$) berpotongan di $Q = (-20, 15)$. Sisi $P_3 P_4$ ($x-3y=-15$) dan $P_6 P_1$ ($x-y=5$) berpotongan di $R = (15, 10)$. Cek kemiringan $PQ$: $\frac{15-12}{-20-1} = -\frac{1}{7}$; kemiringan $PR$: $\frac{10-12}{15-1} = -\frac{1}{7}$. Ketiganya tepat segaris di $x + 7y = 85$!</p>
  <ul>
    <li>Latihan 1: Verifikasi seluruh koordinat $P, Q, R$ pada contoh lingkaran di atas.</li>
    <li>Latihan 2: Ada berapa banyak Garis Pascal berbeda yang dapat dibentuk dari 6 titik tetap pada sebuah konik bila urutan penghubungannya diubah? (petunjuk: $5!/2 = 60$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada Teorema Pascal dan aplikasi konstruksi garis singgung; bentuk dualnya dibahas di Subbab 9.D.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Teorema Pappus (Bab 7.E) dari dua garis menjadi konik mulus.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keenam titik pada konik harus diurutkan berurutan mengelilingi elips; Teorema Pascal berlaku untuk **sembarang** permutasi urutan 6 titik di sepanjang konik.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Brannan, Esplen, & Gray (2012), Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Teorema Brianchon sebagai dual Teorema Pascal</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan dan menerapkan Teorema Charles Julien Brianchon (1806) mengenai segienam yang bersinggungan luar (*circumscribed*) pada suatu konik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan Teorema Brianchon sebagai dual Teorema Pascal dan menggunakannya untuk membuktikan konkurensi tiga diagonal segienam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enam garis singgung $t_1, t_2, t_3, t_4, t_5, t_6$ yang menyelimuti sebuah konik</li>
    <li>Enam titik sudut segienam luar: $V_{12} = t_1 \cap t_2, \dots, V_{61} = t_6 \cap t_1$</li>
    <li>Tiga diagonal utama $V_{12}V_{45}$, $V_{23}V_{56}$, dan $V_{34}V_{61}$ selalu konkuran di satu titik (Titik Brianchon)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Brianchon: Jika enam sisi suatu segienam menyinggung satu irisan kerucut tak merosot, maka tiga diagonal yang menghubungkan pasangan titik sudut berhadapannya selalu berpotongan di tepat satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menurunkan Teorema Brianchon langsung dari Prinsip Dualitas:</p>
  <ul>
    <li>1. Ganti '6 titik pada konik titik' (Pascal) menjadi '6 garis singgung pada konik garis'.</li>
    <li>2. Ganti 'garis sisi hubung $P_i P_{i+1}$' menjadi 'titik sudut potong $t_i \cap t_{i+1}$'.</li>
    <li>3. Ganti '3 titik potong sisi berhadapan kolinear' menjadi '3 garis hubung sudut berhadapan konkuran'.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran dalam sebuah segienam tak beraturan (seperti segi-6 yang dibentuk oleh 6 garis singgung pada lingkaran $x^2+y^2=1$ dengan sudut $0^\circ, 45^\circ, 90^\circ, 150^\circ, 210^\circ, 270^\circ$), meskipun segienamnya tidak beraturan dan tidak simetris, ketiga diagonal utamanya tetap wajib berpotongan di satu titik bersama!</p>
  <ul>
    <li>Latihan 1: Terapkan kasus limit Teorema Brianchon ketika dua garis singgung berdekatan menyatu (meninggalkan 5 garis singgung) untuk menemukan titik singgung tepat pada salah satu sisi segilima luar hanya dengan penggaris.</li>
    <li>Latihan 2: Mengapa segitiga dengan lingkaran dalam (*incircle*) merupakan kasus degenerasi lebih lanjut dari Brianchon (tiga garis singgung rangkap dua) yang membuktikan konkurensi garis hubung sudut dengan titik singgung sisi hadapnya (Titik Gergonne)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan pasangan teorema agung Pascal–Brianchon sebelum mengaplikasikan sifat kutub–polar pada Subbab 9.E.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan penerapan paling cemerlang Prinsip Dualitas Bab 8 pada teori konik.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Titik Brianchon selalu jatuh di titik pusat elips/lingkaran; titik Brianchon hanya berimpit dengan pusat konik apabila ketiga pasang sisi berhadapannya saling sejajar.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>E. Kutub, garis polar, dan segitiga swa-polar terhadap konik</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji geometri kutub–polar terhadap konik umum dan konstruksi segitiga swa-polar dengan penggaris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melukis garis polar dari suatu titik dan kutub dari suatu garis terhadap sebuah konik hanya menggunakan penggaris lurus (tanpa aljabar).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi garis polar titik $P$ terhadap konik: tarik dua tali busur $PAB$ dan $PCD$, hubungkan titik diagonal kuadrangel $ABCD$</li>
    <li>Sifat timbal balik (*La Hire*): $Q \in \text{polar}(P) \iff P \in \text{polar}(Q)$</li>
    <li>Segitiga swa-polar: setiap titik sudut adalah kutub bagi sisi hadapnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan konik $C$ dan titik $P$ di luar/dalam konik, jika dua sekant melalui $P$ memotong konik di $A, B$ dan $C, D$, maka dua titik diagonal lainnya $Q = AC \cap BD$ dan $R = AD \cap BC$ menentukan garis $QR$ sebagai garis polar dari $P$, dan $\triangle PQR$ membentuk segitiga swa-polar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur melukis garis polar dan garis singgung dari titik luar $P$ hanya dengan penggaris:</p>
  <ul>
    <li>1. Tarik dua garis sembarang melalui $P$ yang masing-masing memotong konik di dua titik ($A, B$ dan $C, D$).</li>
    <li>2. Gambar $Q = AC \cap BD$ dan $R = AD \cap BC$; garis $QR$ adalah garis polar dari $P$.</li>
    <li>3. Tandai kedua titik potong garis polar $QR$ dengan konik (bila $P$ di luar konik) sebagai $T_1, T_2$; garis $PT_1$ dan $PT_2$ tepat adalah dua garis singgung dari $P$ ke konik!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran $x^2+y^2=25$, untuk $P=(10,0)$, tarik dua garis sekant simetris memotong lingkaran di $A=(3,4), B=(-3,4)$? Tidak, garis melalui $(10,0)$ misal $y=0$ memotong di $A=(5,0), B=(-5,0)$ dan garis miring lain memotong di $C=(4,3), D=(-12/5, \dots)$. Garis polar yang terbentuk selalu tepat $10x - 25 = 0 \implies x = 2{,}5$, memotong lingkaran di $(2{,}5, \pm 2{,}5\sqrt{3})$ yang menjadi dua titik singgungnya!</p>
  <ul>
    <li>Latihan 1: Buktikan memakai sifat harmonik bahwa garis polar $QR$ membagi secara harmonik setiap tali busur melalui $P$.</li>
    <li>Latihan 2: Bagaimana cara mencari kutub dari sebuah garis $\ell$ yang diberikan hanya menggunakan penggaris dan prosedur di atas?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 9 dengan menghubungkan konstruksi kuadrangel lengkap (Bab 2.D) dan teori konik ke dalam pembahasan rasio silang pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung bagi sekawan harmonik pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap garis polar selalu tidak memotong konik; garis polar hanya tidak memotong konik apabila kutub $P$ berada di dalam konik (seperti pusat elips yang polarnya adalah $\ell_\infty$).</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Coxeter (2003), Bab 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Rasio silang dan maknanya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah rasio silang sebagai invarian numerik tunggal geometri projektif 1D: rumus 4 titik, 6 nilai permutasi, sekawan harmonik, serta penerapannya pada ukuran objek dari foto.</p>

  <details>
  <summary><h3>A. Definisi rasio silang empat titik kolinear</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan rasio silang $(A, B; C, D)$ secara eksak dalam parameter garis afin maupun determinan koordinat homogen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio silang empat titik pada garis lurus atau empat garis pada berkas serta memverifikasi invariansinya terhadap perubahan parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus afin 1D: $(A,B; C,D) = \frac{(a-c)(b-d)}{(b-c)(a-d)}$ untuk titik berkoordinat $a,b,c,d$</li>
    <li>Rumus determinan homogen 2D: $\frac{\det[\mathbf{a},\mathbf{c}]\det[\mathbf{b},\mathbf{d}]}{\det[\mathbf{b},\mathbf{c}]\det[\mathbf{a},\mathbf{d}]}$ (pada $\mathbb{RP}^1$)</li>
    <li>Rasio silang empat garis konkuran $\ell_1, \ell_2, \ell_3, \ell_4$ melalui sinus sudut: $\frac{\sin\angle(\ell_1,\ell_3)\sin\angle(\ell_2,\ell_4)}{\sin\angle(\ell_2,\ell_3)\sin\angle(\ell_1,\ell_4)}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk empat titik berbeda berkoordinat garis $x_1, x_2, x_3, x_4 \in \mathbb{R}$, rasio silang didefinisikan sebagai $[x_1, x_2; x_3, x_4] = \frac{(x_1 - x_3)(x_2 - x_4)}{(x_2 - x_3)(x_1 - x_4)}$; jika salah satu titik menuju $\infty$, suku yang memuatnya saling meniadakan (misal $x_4 = \infty \implies \frac{x_1-x_3}{x_2-x_3}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung rasio silang empat titik kolinear:</p>
  <ul>
    <li>1. Tetapkan satu sumbu koordinat 1D sepanjang garis (atau pilih salah satu koordinat $x$ atau $y$ yang bervariasi).</li>
    <li>2. Jaga urutan pasangan $(1, 2)$ dan $(3, 4)$ secara konsisten.</li>
    <li>3. Hitung selisih bertanda $(x_1-x_3), (x_2-x_4), (x_2-x_3), (x_1-x_4)$, lalu bagi hasil kalinya.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat titik pada sumbu $x$: $A=0, B=3, C=1, D=6$. Rasio silangnya ialah $(0,3; 1,6) = \frac{(0-1)(3-6)}{(3-1)(0-6)} = \frac{(-1)(-3)}{(2)(-6)} = \frac{3}{-12} = -\frac{1}{4}$. Jika kita mengganti $D = \infty$, rasio silangnya menjadi $\frac{0-1}{3-1} = -\frac{1}{2}$.</p>
  <ul>
    <li>Latihan 1: Hitung rasio silang $(A, B; C, D)$ untuk $A = (1, 2), B = (3, 6), C = (2, 4), D = (5, 10)$ menggunakan koordinat $x$ saja lalu ulangi memakai koordinat $y$ saja untuk memverifikasi hasilnya identik.</li>
    <li>Latihan 2: Mengapa proyeksi sebuah berkas garis ke sembarang garis transversal selalu menghasilkan rasio silang yang sama?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi dan perhitungan dasar; permutasi indeks dan sekawan harmonik dibahas di Subbab 10.B–10.C.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengenalan singkat Bab 5.B menjadi alat hitung utama Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak mutlak $|x_i - x_j|$ alih-alih selisih bertanda $(x_i - x_j)$; menghilangkan tanda minus membuat urutan titik tidak dapat dibedakan antara nilai $+r$ dan $-r$.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Enam nilai rasio silang akibat permutasi empat titik</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis bagaimana $4! = 24$ permutasi urutan empat titik terkelompok menjadi tepat 6 nilai berbeda melalui grup simetri Klein-4.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rasio silang untuk setiap permutasi urutan titik dari nilai dasar $\lambda$ tanpa menghitung ulang dari awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat permutasi invarian (Klein four-group $V_4$): $(A,B;C,D) = (B,A;D,C) = (C,D;A,B) = (D,C;B,A) = \lambda$</li>
    <li>Enam nilai yang mungkin: $\lambda,\; \frac{1}{\lambda},\; 1-\lambda,\; \frac{1}{1-\lambda},\; \frac{\lambda-1}{\lambda},\; \frac{\lambda}{\lambda-1}$</li>
    <li>Kasus khusus simetri lebih tinggi: harmonik ($\lambda = -1$, hanya 3 nilai: $-1, 2, 1/2$) dan ekuianharmonik ($\lambda = e^{\pm i\pi/3}$, hanya 2 nilai)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(A,B; C,D) = \lambda$, menukar $C \leftrightarrow D$ membalik rasio menjadi $1/\lambda$; menukar $B \leftrightarrow C$ mengubahnya menjadi $1 - \lambda$; komposisi keduanya menghasilkan total paling banyak 6 nilai berbeda bagi $24$ permutasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan cepat mengonversi nilai rasio silang saat urutan titik ditukar:</p>
  <ul>
    <li>1. Menukar kedua titik dalam pasangan pertama DAN kedua sekaligus ($(A,B;C,D) \to (B,A;D,C)$) atau menukar kedua pasangan ($(C,D;A,B)$): nilai tetap $\lambda$.</li>
    <li>2. Menukar hanya satu pasangan ($(A,B; D,C)$ atau $(B,A; C,D)$): nilai menjadi $1/\lambda$.</li>
    <li>3. Menukar dua elemen tengah ($(A,C; B,D)$): nilai menjadi $1 - \lambda$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh Subbab 10.A, $(A,B;C,D) = -\frac{1}{4}$. Tanpa menghitung ulang selisih koordinat: $(A,B; D,C) = \frac{1}{-1/4} = -4$; $(A,C; B,D) = 1 - (-\frac{1}{4}) = \frac{5}{4}$; dan $(A,C; D,B) = \frac{4}{5}$. Keenam nilai bagi $\{0, 3, 1, 6\}$ ialah $-\frac{1}{4}, -4, \frac{5}{4}, \frac{4}{5}, 5, \frac{1}{5}$.</p>
  <ul>
    <li>Latihan 1: Verifikasi secara langsung dari koordinat $0,3,1,6$ bahwa $(A,C; B,D) = \frac{5}{4}$.</li>
    <li>Latihan 2: Nilai $\lambda$ real apakah yang menyebabkan hanya muncul 3 nilai berbeda (bukannya 6) ketika seluruh 24 permutasi diuji?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada aljabar permutasi rasio silang di $\mathbb{RP}^1$ (tanpa nilai kompleks ekuianharmonik secara mendalam).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kepekaan urutan argumen pada Subbab 10.A dan menyiapkan analisis kasus khusus $\lambda = -1$ di Subbab 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca notasi rasio silang dari sumber berbeda tanpa memeriksa konvensi urutannya; sebagian buku mendefinisikan $[A,B;C,D]$ dengan pasangan $(A,C)$ di pembilang sedangkan buku lain memakai $(A,B)$.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Casse (2006), Bab 5.</p>
  </details>

  <details>
  <summary><h3>C. Sekawan harmonik dan konstruksi kuadrangel lengkap</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari pasangan harmonik $(A,B; C,D) = -1$ sebagai padanan projektif dari titik tengah dan hubungan konjugat harmonik klasik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji hubungan sekawan harmonik secara aljabar dan membuktikan kesetaraannya dengan konstruksi kuadrangel lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sekawan harmonik: $(A, B; C, D) = -1$ (atau $\frac{AC}{CB} = -\frac{AD}{DB}$)</li>
    <li>Hubungan rata-rata harmonik: jika $A=0$, maka $\frac{2}{AD} = \frac{1}{AC} + \frac{1}{AB}$... tepatnya $\frac{2}{AB} = \frac{1}{AC} + \frac{1}{AD}$ saat $A$ menjadi titik asal ($0, b, c, d$)</li>
    <li>Titik tengah segmen $AB$ adalah sekawan harmonik dari titik di tak hingga $\infty$ terhadap $A$ dan $B$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Empat titik kolinear memenuhi $(A, B; C, D) = -1$ jika dan hanya jika rasio pembagian dalam dan pembagian luar $AB$ oleh $C$ dan $D$ sama besar berlawanan tanda; bila $D = \infty$, syarat $(A,B; C, \infty) = -1$ tepat memaksa $C = \frac{A+B}{2}$ (titik tengah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menguji atau mencari titik keempat harmonik $D$ secara aljabar:</p>
  <ul>
    <li>1. Tetapkan koordinat 1D dengan $A=a, B=b, C=c$.</li>
    <li>2. Selesaikan $\frac{(a-c)(b-d)}{(b-c)(a-d)} = -1 \iff (a-c)(b-d) + (b-c)(a-d) = 0$.</li>
    <li>3. Untuk kasus $A=0$, rumus menyederhana langsung menjadi $d = \frac{bc}{2c - b}$ (jika $c = b/2$, maka $d = \infty$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui $A=0, B=6, C=2$ pada garis bilangan. Titik sekawan harmoniknya adalah $d = \frac{6 \cdot 2}{2(2) - 6} = \frac{12}{-2} = -6$. Verifikasi: $(0, 6; 2, -6) = \frac{(0-2)(6-(-6))}{(6-2)(0-(-6))} = \frac{(-2)(12)}{(4)(6)} = -1$! Titik $C=2$ membagi $[0,6]$ dengan rasio $1:2$ di dalam, sedangkan $D=-6$ membagi $[0,6]$ dengan rasio $1:2$ di luar.</p>
  <ul>
    <li>Latihan 1: Carilah sekawan harmonik dari $C = 4$ terhadap pasangan $A = 0$ dan $B = 6$.</li>
    <li>Latihan 2: Buktikan secara aljabar bahwa pada kuadrangel lengkap $PQRS$ (Bab 2.D), dua titik diagonal dan dua titik potong garis hubung diagonal ketiga pada satu sisi selalu berasio silang $-1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sekawan harmonik 1D dan hubungannya dengan kuadrangel lengkap; pemakaian pada polar konik sudah dicakup di Bab 9.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konstruksi penggaris Bab 2.E dengan rumus numerik rasio silang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pada sekawan harmonik $C$ dan $D$ sama-sama berada di antara $A$ dan $B$; karena $(A,B;C,D) = -1 \lt 0$, pasangan $(C,D)$ wajib memisahkan $(A,B)$ sehingga satu titik berada di dalam segmen $AB$ dan satu di luarnya.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 3–4; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung tinggi atau jarak nyata dari foto menggunakan rasio silang</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan invariansi rasio silang untuk mengukur tinggi objek tak terjangkau (misal tinggi jendela atau puncak menara) dari selembar foto tanpa mengetahui parameter kamera.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur dimensi dunia nyata dari sebuah foto perspektif berbekal satu panjang acuan dan garis cakrawala (titik hilang vertikal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan 4 titik kolinear pada garis vertikal: pangkal ($B$), dua marka tinggi diketahui ($M_1, M_2$ atau $M_1$ dan cakrawala/titik hilang vertikal $V_z$), dan puncak target ($T$)</li>
    <li>Kesamaan $(B, V_z; M, T)_{\text{foto}} = (B, \infty; M, T)_{\text{nyata}} = \frac{BM}{BT}$... tepatnya $\frac{BT}{BM}$</li>
    <li>Prosedur pengukuran metrologi satu-foto (*single-view metrology*)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila $B$ (alas di tanah), $M$ (tinggi acuan diketahui $H_M$), $T$ (puncak target berjarak $H_T$ yang dicari), dan $V_z$ (titik hilang arah vertikal di foto, bayangan dari $\infty$) kolinear di foto, maka $\frac{H_T}{H_M} = \frac{(B, M; T, V_z)_{\text{dunia}} \dots}{\dots}$ — tepatnya rasio silang $(B, V_z; M, T) = \frac{(B-M)(V_z-T)}{(V_z-M)(B-T)}$ di foto sama persis dengan $(0, \infty; H_M, H_T) = \frac{H_M}{H_T}$, sehingga $H_T = H_M \cdot \frac{(V_z - M)(B - T)}{(B - M)(V_z - T)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mengukur tinggi bangunan/objek dari foto berperspektif miring:</p>
  <ul>
    <li>1. Temukan titik hilang vertikal $V_z$ dengan memotongkan minimal dua garis tepi bangunan yang sejajar vertikal di dunia nyata (atau jika foto tegak sempurna, $V_z = \infty$ sehingga rumus mereduksi ke perbandingan piksel biasa).</li>
    <li>2. Ukur koordinat piksel sepanjang garis vertikal objek untuk alas $B$, puncak acuan $M$ (tinggi diketahui $H_M$), puncak target $T$, dan titik hilang $V_z$ (pakai jarak bertanda sepanjang garis).</li>
    <li>3. Hitung $(B, V_z; M, T)_{\text{foto}} = \frac{BM \cdot V_z T}{V_z M \cdot BT}$ dan selesaikan $H_T = H_M / (B, V_z; M, T)_{\text{foto}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto gedung miring ke atas, jarak piksel sepanjang rusuk vertikal diukur dari alas $B = 0$: puncak pintu $M = 120\text{ px}$ (diketahui tinggi asli $H_M = 2{,}4\text{ m}$), atap gedung $T = 400\text{ px}$, dan titik hilang vertikal (konvergensi rusuk gedung di atas bingkai) berada di $V_z = 1000\text{ px}$. Rasio silangnya: $(0, 1000; 120, 400) = \frac{(0-120)(1000-400)}{(1000-120)(0-400)} = \frac{(-120)(600)}{(880)(-400)} = \frac{72000}{352000} = \frac{9}{44} \approx 0{,}2045$. Maka tinggi gedung sejati adalah $H_T = 2{,}4 \div \frac{9}{44} = 11{,}73\text{ m}$ (bandingkan dengan taksiran naif tanpa koreksi perspektif: $2{,}4 \times \frac{400}{120} = 8{,}00\text{ m}$, meleset jauh!).</p>
  <ul>
    <li>Latihan 1: Ulangi perhitungan bila titik hilang vertikal jatuh di $V_z = 2000\text{ px}$ (perspektif lebih landai) dan periksa apakah $H_T$ mendekati $8{,}00\text{ m}$.</li>
    <li>Latihan 2: Mengapa metode ini tidak memerlukan pengetahuan panjang fokus lensa $f$ maupun sudut kemiringan kamera?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pengukuran kolinear 1D (*single-view vertical metrology*) sebelum memasuki geometri kamera 3D di Bab 14 dan kajian kasus Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan aplikasi praktis paling langsung dari invariansi rasio silang (Subbab 10.A).</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan perbandingan piksel linear $H_T / H_M = BT / BM$ pada foto yang diambil mendongak ke atas; pemendekan perspektif memampatkan bagian atas gedung sehingga taksiran linear selalu meremehkan tinggi sebenarnya.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 8 (Single View Metrology); Criminisi, Reid, & Zisserman (2000).</p>
  </details>

  <details>
  <summary><h3>E. Rasio silang pada konik dan Teorema Chasles</h3></summary>

  <p><strong>Catatan:</strong> Memperluas rasio silang dari garis lurus ke irisan kerucut melalui berkas 4 garis yang memancar dari sembarang titik ke-5 pada konik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio silang empat titik di atas satu irisan kerucut dan menggunakannya untuk membuktikan ulang Teorema Pascal secara konseptual.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio silang di atas konik $C$: $P(A, B; C, D)$ tidak bergantung pada pemilihan titik $P \in C$</li>
    <li>Parameterisasi rasional konik lewat proyeksi stereografik dari satu titik $P \in C$</li>
    <li>Penggunaan rasio silang konik untuk mendefinisikan projektivitas langsung di atas kurva konik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk empat titik tetap $A, B, C, D$ pada konik tak merosot $\mathcal{K}$, nilai rasio silang berkas empat garis $(PA, PB; PC, PD)$ bernilai konstan untuk setiap pilihan titik kelima $P \in \mathcal{K}$ (termasuk garis singgung di salah satu dari empat titik saat $P$ berimpit dengannya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan apakah titik kelima $E$ dan keenam $F$ kompatibel secara projektif pada satu konik:</p>
  <ul>
    <li>1. Parameterisasi konik melalui kemiringan $t$ berkas garis yang berpusat di salah satu titik $P_0 \in \mathcal{K}$.</li>
    <li>2. Hitung rasio silang keempat garis $P_0 A, P_0 B, P_0 C, P_0 D$ memakai kemiringan $(t_1, t_2, t_3, t_4)$.</li>
    <li>3. Verifikasi bahwa memindahkan pusat berkas ke titik lain $Q_0 \in \mathcal{K}$ hanya menginduksi transformasi pecahan linear pada $t$, sehingga rasio silangnya tetap.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lingkaran satuan $x^2+y^2=1$, pilih $A=(1,0), B=(0,1), C=(-1,0), D=(0,-1)$. Dari titik $P=(0,1)=B$ (mengambil garis singgung horizontal di $B$ sebagai $BB$), keempat garis memiliki kemiringan: $BA: -1$, $BB: 0$, $BC: +1$, $BD: \infty$. Rasio silangnya $(-1, 0; 1, \infty) = \frac{-1 - 1}{0 - 1} = 2$. Jika dipindahkan ke $P' = (3/5, 4/5)$, keempat garis tetap memberikan rasio silang tepat $2$!</p>
  <ul>
    <li>Latihan 1: Hitung rasio silang berkas dari $P' = (3/5, 4/5)$ ke empat titik $A, B, C, D$ di atas dan verifikasi nilainya tepat $2$.</li>
    <li>Latihan 2: Jelaskan bagaimana Teorema Chasles menyiratkan bahwa konstruksi Steiner (Bab 9.B) selalu menghasilkan kurva konik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada Teorema Chasles pada konik real; keterkaitannya dengan metrik Cayley–Klein sudah dicakup di Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konik Bab 9 dengan aljabar rasio silang Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggunakan garis singgung di $P$ apabila titik pengamat $P$ dipilih berimpit dengan salah satu dari empat titik ($A, B, C,$ atau $D$).</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Richter-Gebert (2011), Bab 9.</p>
  </details>

  <details>
  <summary><h3>F. Aplikasi rasio silang pada tanda jalan dan penglihatan komputer</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pemakaian rasio silang sebagai deskriptor invarian perspektif dalam pengenalan pola, marka barcode/fiducial, dan kalibrasi jalan raya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tanda pengenal 1D atau mendeteksi garis lurus paralel dari rasio jarak antar marka jalan pada citra kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan 4 titik kolinear (*cross-ratio invariant marker*) yang tetap terbaca dari sudut kamera miring</li>
    <li>Menghitung jarak kendaraan di jalan lurus dari rasio silang marka garis putus-putus + cakrawala</li>
    <li>Sensitivitas rasio silang terhadap derau deteksi piksel saat titik berdekatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena rasio silang 4 titik kolinear invarian di bawah proyeksi kamera lubang jarum apa pun, empat pita/titik sejajar berjarak tetap (misal rasio jarak fisik $1 : 2 : 1$) memiliki nilai rasio silang unik yang dapat diidentifikasi di foto tanpa koreksi perspektif lebih dulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah merancang dan membaca *fiducial marker* berbasis rasio silang:</p>
  <ul>
    <li>1. Tetapkan 4 titik pada batang lurus dengan jarak fisik jelas (misal $x = 0, 10, 30, 40\text{ cm}$) dan hitung rasio silang bakunya.</li>
    <li>2. Pada citra kamera, deteksi koordinat piksel keempat titik di sepanjang garis lurus yang sama.</li>
    <li>3. Hitung rasio silang piksel dan cocokkan dengan ambang toleransi galat (misal $\pm 0{,}05$) untuk mengenali objek atau menghitung posisi kamera.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Marka jalan putus-putus memiliki panjang garis $3\text{ m}$ dan celah $9\text{ m}$ (titik ujung di $0, 3, 12, 15\text{ m}$). Rasio silangnya $(0, 12; 3, 15) = \frac{(0-3)(12-15)}{(12-3)(0-15)} = \frac{9}{-135} = -\frac{1}{15}$. Di foto dasbor mobil, meskipun jarak piksel marka makin merapat ke cakrawala, rasio silang piksel empat ujung marka berurutan tetap $\approx -0{,}0667$ selama jalan rata.</p>
  <ul>
    <li>Latihan 1: Berikan 4 posisi pada penggaris sepanjang $100\text{ cm}$ yang menghasilkan rasio silang tepat $-1/2$ dan tidak bertumpuk dekat.</li>
    <li>Latihan 2: Mengapa menempatkan dua titik sangat berdekatan (misal jarak $1\text{ cm}$ di dunia nyata) memperbesar galat rasio silang pada foto beresolusi rendah?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 sebelum memasuki perspektif seni lukis Renaisans di Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori rasio silang abstrak dengan aplikasi dunia nyata dan visi komputer (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio silang pada empat titik yang tidak kolinear akibat jalan menanjak atau lensa distorsi barel (*radial distortion*) kuat tanpa kalibrasi lensa.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Perspektif dalam melukis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelusuri sejarah dan matematika perspektif linear dari Leon Battista Alberti (1435), garis cakrawala, konstruksi *costruzione legittima* lantai ubin, hingga anamorfosis.</p>

  <details>
  <summary><h3>A. Lahirnya perspektif linear Renaisans dan jendela Alberti</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan model geometris 'jendela transparan' Leon Battista Alberti (*De Pictura*, 1435) yang memotong piramida sinar penglihatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan hubungan antara mata pelukis, bidang kanvas (*picture plane*), dan objek 3D sebagai proyeksi sentral.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Piramida visual (*visual pyramid*) dengan puncak di mata tunggal pelukis</li>
    <li>Bidang gambar (*picture plane*) sebagai irisan datar piramida visual</li>
    <li>Garis dasar (*ground line*), garis cakrawala (*horizon line*), dan titik utama (*centric point*)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam model Alberti, setiap titik objek $P = (X, Y, Z)$ ($Z \gt 0$ di depan mata di $(0,0,0)$) diproyeksikan ke bidang kanvas $Z = d$ menjadi $(x, y) = \left(d\frac{X}{Z},\; d\frac{Y}{Z}\right)$, di mana $d$ adalah jarak mata pengamat ke kanvas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menetapkan parameter dasar kanvas perspektif Alberti:</p>
  <ul>
    <li>1. Tentukan tinggi mata pengamat $h_{\text{mata}}$ di atas bidang tanah; gambar Garis Cakrawala mendatar setinggi $h_{\text{mata}}$ di kanvas.</li>
    <li>2. Tetapkan Titik Utama $P_0$ pada Garis Cakrawala (proyeksi tegak lurus mata ke kanvas).</li>
    <li>3. Tetapkan jarak pandang $d$ untuk menentukan lokasi titik jarak (*distance points*) di kanan dan kiri $P_0$ pada garis cakrawala.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelukis berdiri $d = 2\text{ m}$ di depan kanvas dengan tinggi mata $h_{\text{mata}} = 1{,}6\text{ m}$. Titik di lantai pada jarak $Z = 6\text{ m}$ di depan mata (berarti $Y = -1{,}6\text{ m}$) dan $X = 1{,}5\text{ m}$ ke kanan muncul pada kanvas di $x = 2 \cdot \frac{1{,}5}{6} = 0{,}50\text{ m}$ dan $y = 2 \cdot \frac{-1{,}6}{6} \approx -0{,}533\text{ m}$ di bawah garis cakrawala.</p>
  <ul>
    <li>Latihan 1: Hitung posisi $(x, y)$ di kanvas pada contoh di atas apabila objek bergeser ke $Z = 20\text{ m}$ dan $Z = 200\text{ m}$; amati konvergensinya ke $y = 0$ (garis cakrawala).</li>
    <li>Latihan 2: Mengapa gambar perspektif linear mengasumsikan pengamat melihat dengan satu mata tetap di posisi $(0,0,0)$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada model klasik jendela Alberti; persamaan matriks kamera digital dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan historis dan visual antara proyeksi 3D (Bab 2 & 4) dan aturan titik hilang di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis cakrawala terlalu tinggi atau terlalu rendah tanpa menyelaraskannya dengan tinggi mata pengamat, sehingga figur manusia berdiri di lantai tampak melayang atau raksasa.</p>

  <p><strong>Sumber:</strong> Alberti (1435/2011), On Painting (De Pictura), Buku I; Coxeter (2003), Bab 1.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi lantai ubin Costruzione Legittima</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari metode klasik Alberti dan Piero della Francesca untuk menggambar kisi lantai ubin persegi secara akurat ke dalam kedalaman kanvas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar lantai berubin persegi dalam perspektif satu titik hilang menggunakan titik jarak (*distance point*) pada garis cakrawala.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik Utama $C$ (titik hilang garis tegak lurus kanvas)</li>
    <li>Titik Jarak $D_L, D_R$ berjarak $\pm d$ dari $C$ pada garis cakrawala sebagai titik hilang diagonal $45^\circ$</li>
    <li>Pembuktian bahwa perpotongan garis diagonal ke $D_R$ dengan sinar ke $C$ menentukan kedalaman ubin secara eksak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis-garis di lantai yang membentuk sudut $45^\circ$ dengan bidang kanvas memiliki arah $(1, 0, 1)$ di ruang 3D, sehingga citranya berkonvergensi di titik $(x, y) = (d\frac{1}{1}, 0) = (d, 0)$ pada garis cakrawala—yakni tepat di Titik Jarak $D_R$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur melukis lantai ubin persegi $N \times N$ (Costruzione Legittima):</p>
  <ul>
    <li>1. Gambar Garis Tanah di bawah, bagi menjadi segmen sama lebar $w$, lalu gambar Garis Cakrawala di atas dengan Titik Utama $C$.</li>
    <li>2. Tarik sinar dari $C$ ke setiap titik pembagian di Garis Tanah.</li>
    <li>3. Tandai Titik Jarak $D_R$ di garis cakrawala sejauh $d$ dari $C$, lalu tarik satu garis diagonal dari ujung kiri Garis Tanah ke $D_R$; tiap perpotongan diagonal ini dengan sinar-sinar $C$ menentukan posisi garis mendatar lantai berikutnya!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $h_{\text{mata}} = 1{,}6\text{ m}$, $d = 2\text{ m}$, dan lebar ubin $w = 1\text{ m}$, ujung depan ubin berada di $Z = 2\text{ m}$ ($y_0 = -1{,}6\text{ m}$ di bawah cakrawala). Garis ke $D_R$ memotong sinar berikutnya ($X$ bergeser $1\text{ m}$) pada $Z_1 = 3\text{ m}$ ($y_1 = -\frac{2(1{,}6)}{3} = -1{,}067\text{ m}$), lalu $Z_2 = 4\text{ m}$ ($y_2 = -0{,}800\text{ m}$), $Z_3 = 5\text{ m}$ ($y_3 = -0{,}640\text{ m}$). Perhatikan jarak antar garis ubin menyusut secara harmonik $1/Z$!</p>
  <ul>
    <li>Latihan 1: Hitung koordinat vertikal $y_4$ dan $y_5$ untuk baris ubin ke-4 dan ke-5 pada contoh di atas, lalu verifikasi bahwa rasio silang empat garis berurutan tetap.</li>
    <li>Latihan 2: Mengapa jarak dari $C$ ke $D_R$ harus sama dengan jarak mata pelukis ke kanvas agar ubin tampak berbentuk persegi, bukan persegi panjang memanjang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi ubin satu titik hilang; posisi miring dua titik hilang dibahas pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konstruksi garis penggaris (Bab 2.E) dan rasio silang ke dalam teknik melukis Renaisans.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jarak antar garis horizontal ubin menyusut dengan rasio geometri tetap (seperti $1/2, 1/4, 1/8$); penyusutan yang benar mengikuti barisan harmonik $1/Z$, yang dijamin otomatis oleh garis diagonal ke $D_R$.</p>

  <p><strong>Sumber:</strong> Alberti (1435/2011), Buku I; Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Skala tinggi tokoh dan objek pada berbagai kedalaman lantai</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan aturan praktis pelukis untuk menjaga tinggi manusia, tiang, atau pohon yang berdiri di lantai tetap konsisten di segala kedalaman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tinggi tampak objek pada kedalaman mana pun di lukisan menggunakan garis cakrawala sebagai acuan tinggi mata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan tinggi mata: seluruh tokoh berdiri yang bermata setinggi pelukis memiliki kepala tepat di Garis Cakrawala</li>
    <li>Memproyeksikan tinggi acuan $H$ di garis depan ke titik kaki di kedalaman lewat titik bantu pada Garis Cakrawala</li>
    <li>Perhitungan tinggi pada lukisan sebagai perbandingan jarak ke Garis Cakrawala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengamat memiliki tinggi mata $h_{\text{mata}}$ di atas lantai datar, maka setiap benda setinggi $h_{\text{mata}}$ yang berdiri tegak di atas lantai di kedalaman $Z$ mana pun akan memiliki puncak tepat menyentuh Garis Cakrawala; benda setinggi $H$ lain memiliki perbandingan tinggi tampak $\frac{H}{h_{\text{mata}}}$ terhadap jarak kakinya ke garis cakrawala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar objek setinggi $H$ di titik lantai sembarang $P$ pada kanvas:</p>
  <ul>
    <li>1. Gambar satu garis bantu mendatar di titik kaki $P$ dan satu garis dari suatu titik hilang sembarang $V$ di cakrawala melalui $P$ ke garis depan acuan $P_0$.</li>
    <li>2. Di $P_0$, dirikan segmen vertikal setinggi acuan $H_0$, lalu tarik garis dari puncaknya kembali ke titik hilang $V$ yang sama.</li>
    <li>3. Tinggi objek di $P$ tepat adalah jarak vertikal di $P$ antara kedua garis yang memancar dari $V$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lukisan dengan garis cakrawala setinggi $1{,}6\text{ m}$, seseorang setinggi $1{,}6\text{ m}$ berdiri di kedalaman tertentu sehingga kakinya berada $4\text{ cm}$ di bawah garis cakrawala pada kanvas; maka ubun-ubunnya berada tepat di garis cakrawala (tinggi di kanvas $4\text{ cm}$). Seorang anak setinggi $1{,}2\text{ m}$ yang berdiri di sebelahnya akan memiliki tinggi di kanvas $\frac{1{,}2}{1{,}6} \times 4\text{ cm} = 3\text{ cm}$ (berjarak $1\text{ cm}$ di bawah garis cakrawala).</p>
  <ul>
    <li>Latihan 1: Jika tiang lampu setinggi $4{,}8\text{ m}$ berdiri di titik yang sama dengan orang tadi ($4\text{ cm}$ di bawah cakrawala), berapa sentimeter tinggi tiang di kanvas dan berapa cm ia menjulang di atas garis cakrawala?</li>
    <li>Latihan 2: Apa yang terjadi pada aturan ini apabila lantai tempat tokoh berdiri ternyata menanjak atau berundak tangga?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk bidang tanah datar horizontal sejajar bidang pandangan pengamat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konstruksi lantai ubin (Subbab 11.B) untuk penempatan objek tiga dimensi di dalam adegan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar manusia yang berdiri jauh di latar belakang dengan kepala di bawah garis cakrawala pada lantai datar sambil mengira mereka berpostur sama dengan pengamat; hal itu membuat mereka tampak seperti anak kecil atau berdiri di lubang.</p>

  <p><strong>Sumber:</strong> Alberti (1435/2011), Buku I; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>D. Anamorfosis: Perspektif ekstrem dan sudut pandang tersembunyi</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari seni anamorfosis (seperti tengkorak memanjang pada lukisan *The Ambassadors* karya Hans Holbein, 1533) sebagai transformasi homografi pada sudut miring ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mekanisme matematis anamorfosis datar dan merancang proyeksi gambar agar tampak normal hanya dari satu titik pandang miring.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi anamorfosis datar (*oblique anamorphosis*) sebagai proyeksi dengan sudut pandang sangat kecil terhadap kanvas</li>
    <li>Contoh historis: Hans Holbein the Younger (*The Ambassadors*, 1533)</li>
    <li>Kaitan langsung dengan matriks homografi $H$ berperegangan ekstrem pada satu sumbu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anamorfosis datar terjadi ketika citra normal pada bidang maya tegak lurus pandangan $\pi_{\text{lihat}}$ diproyeksikan dari satu titik mata khusus $O_{\text{ekstrem}}$ ke bidang kanvas $\pi_{\text{kanvas}}$ yang hampir sejajar dengan sinar pandangan, menciptakan peregangan perspektif besar pada sumbu kedalaman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membuat gambar anamorfosis datar sederhana (metode kisi):</p>
  <ul>
    <li>1. Gambar kisi persegi biasa di atas gambar asli yang ingin didistorsikan.</li>
    <li>2. Pilih titik pandang ekstrem $O$ dekat tepi bawah/samping kanvas, lalu proyeksikan kisi persegi itu ke bidang miring atau pakai konstruksi trapesium perspektif memanjang.</li>
    <li>3. Salin detail gambar dari tiap sel persegi asli ke sel trapesium yang bersesuaian.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lukisan jalanan 3D di trotoar (*chalk street art*) memanfaatkan anamorfosis datar: panjang objek sepanjang arah menjauhi pengamat diregangkan sekitar $4\times$ hingga $8\times$ lipat di aspal agar saat dilihat atau difoto dari ketinggian mata $1{,}6\text{ m}$ pada jarak $3\text{ m}$, rasio pemendekan perspektif $\sin\theta$ mengembalikannya ke proporsi normal seolah-olah objek tegak lurus keluar dari aspal.</p>
  <ul>
    <li>Latihan 1: Jika pengamat melihat trotoar dari jarak horizontal $4\text{ m}$ dengan tinggi mata $1{,}6\text{ m}$, kira-kira berapa kali gambar di aspal harus diregangkan memanjang agar tampak berproporsi $1:1$? (petunjuk: $1/\sin\theta \approx \sqrt{4^2+1{,}6^2}/1{,}6 \approx 2{,}69\times$).</li>
    <li>Latihan 2: Mengapa ilusi anamorfosis langsung pecah apabila pengamat bergerak beberapa langkah ke samping?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada anamorfosis datar (*planar*); anamorfosis cermin silinder/kerucut tidak dibahas karena melibatkan pemetaan non-linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori homografi Bab 4 dengan aplikasi seni visual dan desain panggung (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira anamorfosis hanya sekadar peregangan afin seragam (*scaling*); bagian yang lebih jauh dari mata mengalami pelebaran sekaligus peregangan lebih besar dibanding bagian dekat sehingga memerlukan transformasi projektif penuh.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Coxeter (2003), Bab 1.</p>
  </details>

  <details>
  <summary><h3>E. Distorsi sudut lebar dan batas perspektif linear klasik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa bidang datar kanvas menimbulkan peregangan aneh pada objek di tepi sudut pandang sangat lebar ($\gt 60^\circ$), seperti bola tampak menjadi elips lonjong.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan proyeksi bidang datar (perspektif linear) dengan proyeksi bola retina/kubah dan memprediksi kapan peregangan tepi terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peregangan proyeksi planar $\tan\theta$ pada sudut pandang $\theta$ besar menjauhi sumbu optik</li>
    <li>Paradoks bola dan kolom: mengapa bola di sudut foto sudut lebar tampak berbentuk elips miring</li>
    <li>Batasan sudut pandang nyaman perspektif linear ($\le 50^\circ–60^\circ$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bidang datar $Z = d$, ukuran radial berjarak sudut $\theta$ dari sumbu optik tumbuh sebanding $\tan\theta$; untuk sudut bidang pandang penuh $2\theta = 120^\circ$ ($\theta = 60^\circ$), faktor peregangan radial adalah $\sec^2(60^\circ) = 4$ kali lipat dibanding pusat gambar!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengevaluasi kelayakan sudut pandang pada gambar perspektif:</p>
  <ul>
    <li>1. Hitung setengah sudut pandang $\theta = \arctan\left(\frac{W}{2d}\right)$ dengan $W$ lebar kanvas dan $d$ jarak mata.</li>
    <li>2. Jika $\theta \le 30^\circ$ (bidang pandang $\le 60^\circ$), faktor peregangan tepi $\sec^2\theta \le 1{,}33$ sehingga tampak alami.</li>
    <li>3. Jika $\theta \gt 45^\circ$, objek bulat atau kolom vertikal di tepi kanvas akan tampak melebar tidak wajar meski secara matematis benar untuk mata yang ditempelkan di jarak $d$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kolom silinder tegak berada di tepi kanan kanvas pada sudut $45^\circ$ dari titik utama. Walaupun lebih jauh dari pengamat dibanding kolom tengah, irisan kerucut sinar pada bidang datar kanvas memotong berkas silinder secara miring sehingga lebar kolom di tepi gambar menjadi $\sec(45^\circ) = \sqrt{2} \approx 1{,}414$ kali lebih lebar jika berada pada jarak $Z$ yang sama!</p>
  <ul>
    <li>Latihan 1: Hitung faktor peregangan luas $\sec^3\theta$ atau linear $\sec^2\theta$ di sudut gambar yang berjarak sudut $\theta = 50^\circ$ dari pusat optik.</li>
    <li>Latihan 2: Mengapa proyeksi perspektif 'curvilinear' (5 titik hilang) kadang dipakai seniman saat menggambar pemandangan $180^\circ$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 dengan membatasi bahasan pada perspektif linear bidang datar sebelum mendalami titik hilang di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan proyeksi gnomonik (Buku 22 Bab 14.E) dengan batas sudut pandang kanvas dalam seni lukis.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pelebaran kolom atau bola di tepi foto lensa *wide-angle* disebabkan oleh cacat lensa (*barrel distortion*); efek pelebaran tepi justru merupakan sifat geometris murni dari proyeksi perspektif linear datar ($r = f\tan\theta$).</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Richter-Gebert (2011), Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Titik hilang pada gambar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara geometris mekanisme titik hilang (*vanishing points*), garis hilang (*vanishing line*), serta perbedaan sistem satu, dua, dan tiga titik hilang.</p>

  <details>
  <summary><h3>A. Mekanisme terbentuknya titik hilang untuk seberkas garis sejajar</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus koordinat titik hilang pada bidang gambar sebagai perpotongan bidang gambar dengan sinar dari mata yang sejajar arah garis 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa semua garis 3D dengan vektor arah sama $\mathbf{d}$ memetakan titik tak hingganya ke satu titik hilang tunggal $\mathbf{v}$ di foto.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sinar sejajar arah $\mathbf{d} = (d_x, d_y, d_z)^T$ melalui pusat kamera $O$</li>
    <li>Rumus titik hilang di kanvas $Z=d_{\text{f}}$: $(x_v, y_v) = \left(d_{\text{f}}\frac{d_x}{d_z},\; d_{\text{f}}\frac{d_y}{d_z}\right)$ untuk $d_z \neq 0$</li>
    <li>Kasus $d_z = 0$ (garis sejajar bidang kanvas): titik hilang tetap di tak hingga, garis gambar tetap sejajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah garis 3D $\mathbf{X}(t) = \mathbf{X}_0 + t\mathbf{d}$ memproyeksikan titik-titiknya ke $\left(d_{\text{f}}\frac{X_0 + t d_x}{Z_0 + t d_z},\; d_{\text{f}}\frac{Y_0 + t d_y}{Z_0 + t d_z}\right)$; mengambil limit $t \to \infty$ menghasilkan koordinat titik hilang $\mathbf{v} = [d_x : d_y : d_z/d_{\text{f}}]^T$ yang hanya bergantung pada arah $\mathbf{d}$, tidak bergantung pada posisi awal $\mathbf{X}_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan apakah sekumpulan garis 3D sejajar memiliki titik hilang berhingga:</p>
  <ul>
    <li>1. Nyatakan vektor arah garis $\mathbf{d} = (d_x, d_y, d_z)^T$ dalam sistem koordinat kamera (sumbu $Z$ mengarah ke depan tegak lurus bidang gambar).</li>
    <li>2. Jika $d_z = 0$ (garis sejajar bidang sensor/kanvas), garis-garis tersebut tetap tampak sejajar pada gambar.</li>
    <li>3. Jika $d_z \neq 0$, hitung titik hilang tunggal pada kanvas $Z = d_{\text{f}}$ melalui $x_v = d_{\text{f}}(d_x/d_z)$ dan $y_v = d_{\text{f}}(d_y/d_z)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kamera dengan panjang fokus $f = 50\text{ mm}$, seberkas rel lurus mendatar mengarah serong ke depan kanan dengan vektor arah $\mathbf{d} = (0{,}3,\; 0,\; 0{,}954)$ (sudut $17{,}5^\circ$ ke kanan). Titik hilangnya muncul di $x_v = 50 \cdot \frac{0{,}3}{0{,}954} \approx +15{,}72\text{ mm}$ dan $y_v = 0$ tepat pada garis cakrawala.</p>
  <ul>
    <li>Latihan 1: Sebuah tangga miring naik $30^\circ$ langsung ke depan ($d_x = 0, d_y = \sin 30^\circ, d_z = \cos 30^\circ$) difoto dengan $f = 35\text{ mm}$. Di posisi manakah titik hilang tepi tangga jatuh relatif terhadap pusat gambar?</li>
    <li>Latihan 2: Mengapa posisi awal jalan ($X_0 = -2\text{ m}$ vs $X_0 = +2\text{ m}$) tidak mengubah letak titik hilangnya?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu berkas garis sejajar dan rumus vektor arah $\mathbf{d}$; hubungan banyak arah pada satu bidang dibahas pada Subbab 12.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara aljabar konsep titik ideal (Bab 1.A) dalam konteks gambar perspektif (Bab 11).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira garis yang sejajar di dunia nyata harus selalu tampak bertemu di dalam bingkai gambar; jika arah garis sejajar dengan bidang kanvas ($d_z = 0$), garis-garis itu tetap sejajar sempurna di gambar.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 8; Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>B. Garis hilang (vanishing line) dari suatu bidang datar</h3></summary>

  <p><strong>Catatan:</strong> Memperluas konsep titik hilang ke garis hilang $\mathbf{l}_\infty^{\text{img}}$ yang merupakan citra garis di tak hingga dari sembarang bidang datar 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan garis hilang suatu bidang miring (seperti atap atau tanjakan) dari dua titik hilang pada bidang tersebut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi garis hilang (*vanishing line* / *horizon*) suatu bidang $\Pi$: irisan bidang gambar dengan bidang sejajar $\Pi$ yang melalui mata</li>
    <li>Menghubungkan dua titik hilang $\mathbf{v}_1, \mathbf{v}_2$ dari dua arah berbeda pada $\Pi$: $\mathbf{l}_{\text{hilang}} = \mathbf{v}_1 \times \mathbf{v}_2$</li>
    <li>Mengapa garis cakrawala bumi adalah garis hilang khusus untuk bidang tanah horizontal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap bidang datar 3D $\Pi$ dengan vektor normal $\mathbf{n}$ dalam koordinat kamera memiliki satu garis hilang tunggal pada citra yang seluruh titik hilang dari garis-garis sejajar di $\Pi$ wajib terletak di atasnya; secara khusus, untuk bidang horizontal, garis hilang ini adalah garis cakrawala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menemukan garis hilang bidang sembarang (misal atap miring) dari foto:</p>
  <ul>
    <li>1. Temukan dua pasang garis sejajar pada bidang tersebut yang memiliki arah berbeda (misalnya dua rusuk genteng searah kemiringan $\to \mathbf{v}_1$, dan dua rusuk horizontal atap $\to \mathbf{v}_2$).</li>
    <li>2. Tarik garis lurus yang menghubungkan $\mathbf{v}_1$ dan $\mathbf{v}_2$: garis inilah garis hilang bidang atap.</li>
    <li>3. Setiap pasangan garis sejajar arah lain pada atap yang sama pasti berpotongan tepat di garis $\mathbf{v}_1\mathbf{v}_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto sebuah jalan menanjak dengan kemiringan $10^\circ$, garis marka tepi jalan bertemu di titik hilang $\mathbf{v}_{\text{tanjak}}$ yang berada **di atas** garis cakrawala datar (sebesar $f\tan 10^\circ$). Garis hilang bidang jalan menanjak itu mendatar sejajar cakrawala melewati $\mathbf{v}_{\text{tanjak}}$, dan seluruh garis melintang pada tanjakan tetap bertemu di garis hilang yang lebih tinggi tersebut.</p>
  <ul>
    <li>Latihan 1: Jika sebuah jalan menurun $8^\circ$, apakah titik hilangnya berada di atas atau di bawah garis cakrawala datar?</li>
    <li>Latihan 2: Mengapa garis hilang dua dinding gedung yang saling sejajar namun terpisah $20\text{ m}$ tetap berimpit menjadi satu garis yang sama di foto?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi garis hilang untuk bidang miring; pemulihan rektifikasi afin dari $\mathbf{l}_{\text{hilang}}$ dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan $\ell_\infty$ (Bab 1.B) dengan orientasi bidang 3D dan menjadi prasyarat sistem 2 dan 3 titik hilang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua titik hilang di suatu lukisan/foto wajib terletak pada garis cakrawala horizontal; hanya garis-garis yang mendatar (sejajar bidang tanah) yang titik hilangnya jatuh di cakrawala, sedangkan garis miring seperti atap atau tanjakan bertemu di atas/bawah cakrawala.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Alberti (1435/2011).</p>
  </details>

  <details>
  <summary><h3>C. Perspektif satu, dua, dan tiga titik hilang</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan tampilan kotak/bangunan ortogonal berdasarkan berapa banyak dari tiga sumbu utamanya $(X, Y, Z)$ yang memotong bidang gambar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah titik hilang suatu pandangan kotak dan menjelaskan syarat sudut pandang masing-masing sistem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perspektif 1 titik hilang: dua sumbu sejajar kanvas (misal vertikal & lebar), hanya kedalaman $Z$ yang konvergen</li>
    <li>Perspektif 2 titik hilang: hanya sumbu vertikal sejajar kanvas ($d_z = 0$); dua arah horizontal bertemu di dua titik hilang pada cakrawala</li>
    <li>Perspektif 3 titik hilang: kamera mendongak ke atas atau menunduk ke bawah sehingga rusuk vertikal pun ikut bertemu di titik hilang ketiga (zenith/nadir)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kotak ortogonal 3D bersumbu satuan $\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3$, jumlah titik hilang berhingga sama dengan banyaknya vektor sumbu yang tidak ortogonal terhadap sumbu optik kamera ($\mathbf{u}_k \cdot \mathbf{e}_z \neq 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengidentifikasi dan menyusun kerangka titik hilang kotak/gedung:</p>
  <ul>
    <li>1. Periksa apakah rusuk vertikal gedung sejajar tepi samping bingkai gambar; jika ya, sistem adalah 1 atau 2 titik hilang; jika mengerucut ke atas/bawah, sistem adalah 3 titik hilang.</li>
    <li>2. Periksa apakah dinding depan menghadap datar sejajar kanvas; jika ya (horizontal kiri–kanan tetap sejajar), sistem 1 titik hilang; jika sudut gedung menghadap kamera, gunakan 2 titik hilang.</li>
    <li>3. Pastikan titik-titik hilang horizontal tetap berada pada satu garis cakrawala yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika memotret gedung pencakar langit dengan posisi kamera datar sempurna (sumbu optik horizontal, $0^\circ$ *pitch*), rusuk-rusuk vertikal gedung tegak lurus sumbu optik sehingga $d_z = 0$ — semua garis vertikal gedung tampak sejajar lurus ke atas (2 titik hilang). Begitu fotografer mendongakkan kamera $20^\circ$ ke atas agar puncak gedung masuk bingkai, sumbu vertikal gedung kini memiliki komponen $d_z = \sin 20^\circ \neq 0$, sehingga memunculkan titik hilang ketiga di langit (perspektif 3 titik hilang)!</p>
  <ul>
    <li>Latihan 1: Di manakah letak titik hilang vertikal (ketiga) pada foto mendongak $20^\circ$ dengan panjang fokus $f = 35\text{ mm}$? (petunjuk: $y_v = f\cot 20^\circ$).</li>
    <li>Latihan 2: Mengapa tidak ada perspektif 'empat titik hilang' untuk kotak bersisi ortogonal?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konfigurasi kotak ortogonal standar; koreksi perspektif gedung miring dibahas mendalam di Bab 15 dan Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan vektor arah Subbab 12.A dengan sistem gambar arsitektur dan studi kasus foto gedung pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar gedung dalam perspektif dua titik hilang sambil membuat garis vertikalnya miring ke dalam secara bebas; bila sumbu vertikal miring, harus ada titik hilang ketiga yang konsisten, tidak boleh miring sembarangan.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Coxeter (2003), Bab 1.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan segitiga titik hilang dengan sumbu optik dan fokus</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa pada perspektif 3 titik hilang untuk tiga arah yang saling tegak lurus di ruang 3D, titik utama kamera adalah titik tinggi (*orthocenter*) segitiga titik hilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan segitiga titik hilang $(\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z)$ untuk menemukan letak titik utama kamera dan panjang fokusnya secara geometris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik hilang ortogonal $\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z$ dari sudut kotak</li>
    <li>Syarat ortogonalitas berkas sinar dari pusat kamera $O$: $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_y} \perp \overrightarrow{O\mathbf{v}_z}$</li>
    <li>Teorema Orthocenter: proyeksi tegak lurus $O$ ke bidang gambar (titik utama $P_0$) adalah titik tinggi segitiga $\triangle \mathbf{v}_x \mathbf{v}_y \mathbf{v}_z$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika tiga arah 3D saling tegak lurus ($\mathbf{v}_i^T \omega \mathbf{v}_j = 0$ untuk $i \neq j$ dengan citra konik absolut $\omega = K^{-T}K^{-1}$), dan kamera memiliki piksel persegi tanpa *skew*, maka titik utama $P_0$ adalah titik tinggi $\triangle \mathbf{v}_x\mathbf{v}_y\mathbf{v}_z$ dan panjang fokus memenuhi $f^2 = - (P_0 - \mathbf{v}_x)\cdot(P_0 - \mathbf{v}_y)$ (untuk segitiga lancip).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengkalibrasi titik utama dan panjang fokus dari satu foto kotak/bangunan 3 titik hilang:</p>
  <ul>
    <li>1. Perpanjang tiga set rusuk ortogonal kotak pada foto hingga berpotongan di tiga titik hilang $\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z$.</li>
    <li>2. Gambar garis tinggi dari $\mathbf{v}_x$ tegak lurus sisi $\mathbf{v}_y\mathbf{v}_z$ dan dari $\mathbf{v}_y$ tegak lurus $\mathbf{v}_x\mathbf{v}_z$; perpotongannya adalah titik utama $P_0$.</li>
    <li>3. Hitung $f = \sqrt{|(P_0 - \mathbf{v}_x)\cdot(P_0 - \mathbf{v}_y)|}$ (jika $P_0$ di dalam segitiga lancip).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto gedung bertitik hilang $\mathbf{v}_x = (-600, 0)$, $\mathbf{v}_y = (800, 0)$ (keduanya di garis cakrawala $y=0$), dan $\mathbf{v}_z = (0, 1200)$. Garis tinggi dari $\mathbf{v}_z$ ke $y=0$ adalah $x=0$. Gradien $\mathbf{v}_y\mathbf{v}_z$ adalah $-1200/800 = -3/2$, sehingga garis tinggi dari $\mathbf{v}_x$ bergradien $2/3$: $y = \frac{2}{3}(x+600)$. Memotong $x=0$ di titik utama $P_0 = (0, 400)$! Panjang fokusnya $f = \sqrt{-(0 - (-600))(0 - 800) - (400-0)(400-0)} = \sqrt{480000 - 160000} = \sqrt{320000} \approx 565{,}7\text{ px}$!</p>
  <ul>
    <li>Latihan 1: Buktikan secara vektor 3D mengapa $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_y}$ dan $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_z}$ memaksa proyeksi $P_0$ berada pada garis tinggi dari $\mathbf{v}_x$ ke $\mathbf{v}_y\mathbf{v}_z$.</li>
    <li>Latihan 2: Mengapa jarak antara dua titik hilang horizontal $d(\mathbf{v}_x, \mathbf{v}_y)$ pada perspektif 2 titik hilang tidak boleh lebih kecil dari $2f$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan asumsi kamera lubang jarum ideal tanpa distorsi radial dan piksel bujur sangkar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri titik hilang (Subbab 12.C) dengan kalibrasi kamera pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai segitiga titik hilang yang sudutnya tumpul ($P_0$ di luar segitiga) sambil tetap memaksakan rumus tanpa mengecek tanda perkalian titik, yang menghasilkan nilai di bawah akar negatif.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8, Contoh 8.27 (Calibration from Vanishing Points).</p>
  </details>

  <details>
  <summary><h3>E. Titik hilang beraturan dan pengubinan kedalaman</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan rasio silang dengan titik hilang untuk menggandakan jarak berulang (tiang lampu, jendela, pilar jembatan) secara tepat di gambar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi dan menggandakan jarak di sepanjang garis berperspektif memakai titik tengah + titik hilang tanpa alat ukur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode pembagian silang (*crossing diagonals*) dengan garis bantu sejajar bidang gambar</li>
    <li>Metode titik hilang tengah (*halfway vanishing point* / titik jarak)</li>
    <li>Penerapan berulang untuk deret tiang listrik, jendela gedung, dan deretan pohon</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diberikan dua tiang tegak berurutan $A_1 B_1$ dan $A_2 B_2$ yang bagian atas dan bawahnya bertemu di titik hilang $V$: tarik diagonal $A_1 B_2$ dan $B_1 A_2$ untuk menemukan titik tengah perspektif $M$, tarik garis $VM$ memotong garis tegak kedua di $M_2$, lalu tarik sinar $A_1 M_2$ hingga memotong garis alas $B_1 B_2$ di $B_3$ — memberi posisi tiang ketiga secara eksak!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggandakan deret tiang berjarak sama di perspektif:</p>
  <ul>
    <li>1. Gambar dua tiang pertama $A_1 B_1$ dan $A_2 B_2$ dengan $A_1 A_2$ dan $B_1 B_2$ menuju titik hilang $V$.</li>
    <li>2. Tarik diagonal $A_1 B_2$ dan $B_1 A_2$ berpotongan di $M$, lalu tarik garis tengah $VM$ yang memotong $A_2 B_2$ tepat di titik tengahnya $M_2$.</li>
    <li>3. Tarik garis dari puncak $A_1$ melalui $M_2$ hingga memotong garis alas $B_1 B_2 V$ di $B_3$ (dasar tiang ke-3), lalu dirikan tegak ke $A_1 A_2 V$ untuk mendapat $A_3$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto/gambar jalan raya dengan tinggi tiang $100\text{ px}$ di $x=0$ dan titik hilang di $V = (600, 50)$: bila tiang kedua ditempatkan di $x_2 = 200$ (tinggi menyusut sesuai garis ke $V$), konstruksi diagonal otomatis menempatkan tiang ke-3 di $x_3 = 300$, tiang ke-4 di $x_4 = 360$, tiang ke-5 di $x_5 = 400$ — membentuk deret harmonik terproyeksi menuju $x=600$!</p>
  <ul>
    <li>Latihan 1: Buktikan memakai segitiga sebangun dan rasio silang $(B_1, V; B_2, B_3)$ bahwa jarak 3D antar tiang yang dihasilkan selalu persis sama.</li>
    <li>Latihan 2: Bagaimana cara memodifikasi prosedur ini jika jarak antartiang di dunia nyata bukan $1:1$, melainkan berselang-seling $1:2$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada pengulangan jarak sepanjang satu garis lurus di perspektif; jaring 2D sudah dibahas pada Subbab 11.B.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konstruksi mistar murni (Bab 2.E) dan sekawan harmonik (Bab 10.C) ke dalam teknik menggambar praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser posisi tiang ke kanan dengan selisih piksel konstan atau rasio tetap; hanya konstruksi diagonal melalui $M_2$ yang menjamin jarak fisik antar tiang konstan di ruang 3D.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Alberti (1435/2011).</p>
  </details>

  <details>
  <summary><h3>F. Kesalahan umum penempatan titik hilang dalam ilustrasi</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit cacat perspektif yang sering muncul pada ilustrasi, arsitektur konsep, dan tata letak komik beserta cara memperbaikinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidakkonsistenan garis cakrawala, kemiringan vertikal liar, dan jarak titik hilang yang terlalu rapat dalam sebuah gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis cakrawala ganda atau miring yang membingungkan posisi kamera</li>
    <li>Titik hilang terlalu dekat (*extreme wide-angle distortion*) pada sketsa bangunan standar</li>
    <li>Objek yang gagal mengarah ke titik hilang bidang tempatnya bertumpu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada adegan datar dengan benda-benda berdiri tegak di lantai yang sama, semua pasangan titik hilang horizontal objek harus terletak pada satu garis cakrawala tunggal, dan jarak antar dua titik hilang ortogonal pada horizon wajib memenuhi $d(V_1, V_2) \ge 2f$ agar sudut pandang tidak melebihi $90^\circ$ secara tidak wajar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit konsistensi perspektif suatu gambar:</p>
  <ul>
    <li>1. Gambar ulang garis cakrawala dari ketinggian mata adegan dan periksa apakah semua garis horizontal bidang lantai berhenti tepat di garis itu.</li>
    <li>2. Uji dua titik hilang ortogonal $(V_1, V_2)$ pada horizon: jika keduanya sangat dekat di dalam kanvas, panjang fokus efektif sangat pendek sehingga objek di tepi akan tampak terpelintir.</li>
    <li>3. Pastikan objek yang berputar di lantai (seperti mobil berbelok) memiliki pasangan titik hilang baru yang bergeser di sepanjang **garis cakrawala yang sama**.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang ilustrator menempatkan dua titik hilang bangunan siku-siku di tepi kiri ($x = -200\text{ px}$) dan tepi kanan ($x = +200\text{ px}$) pada gambar selebar $400\text{ px}$, maka menurut Subbab 12.D nilai fokus maksimumnya hanya $f \le 200\text{ px}$, menghasilkan sudut siku-siku tampak sangat tajam di sudut depan gedung seolah dilihat melalui lensa *fisheye* ekstrem. Memindahkan salah satu atau kedua titik hilang ke luar kanvas membuat proporsi gedung kembali wajar.</p>
  <ul>
    <li>Latihan 1: Periksa syarat $d(V_1, V_2) \ge 2f$ dari fakta bahwa $\overrightarrow{OV_1} \perp \overrightarrow{OV_2}$ membentuk segitiga siku-siku dengan tinggi $f$ dari $O$ ke garis horizon.</li>
    <li>Latihan 2: Bila sebuah mobil berbelok $30^\circ$ ke kanan di jalan datar yang lurus, ke arah mana kedua titik hilangnya bergeser pada garis cakrawala?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 12 sebelum memasuki analisis umum proyeksi sentral pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori titik hilang (Bab 12.A–E) dengan desain panggung (Bab 16) dan studi kasus foto gedung (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat satu titik hilang baru di luar garis cakrawala hanya karena mobil atau meja berputar mendatar; rotasi di bidang datar selalu memindahkan titik hilangnya di sepanjang garis cakrawala yang sama.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Hartley & Zisserman (2004), Bab 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Proyeksi sentral</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan proyeksi sentral dari ruang $\mathbb{RP}^3$ ke bidang $\mathbb{RP}^2$, perbandingan dengan proyeksi paralel (ortografik/aksonometrik), serta bagaimana homografi muncul dari proyeksi sentral antar dua bidang.</p>

  <details>
  <summary><h3>A. Pemetaan dari ruang 3D ke bidang gambar melalui satu pusat proyeksi</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan proyeksi sentral $\pi_O: \mathbb{RP}^3 \setminus \{O\} \to \mathbb{RP}^2$ dan mempelajari inti (*kernel*) serta serat (*fiber*) pemetaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan proyeksi sentral dari titik pusat $O$ secara geometris dan matriks $3\times 4$, serta menentukan ruang titik buta (bidang fokal).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat proyeksi $O$ dan bidang gambar $\Pi$ dengan $O \notin \Pi$</li>
    <li>Serat proyeksi: seluruh titik pada satu sinar $OP$ dipetakan ke titik gambar yang sama</li>
    <li>Bidang fokal (*principal plane*): bidang melalui $O$ sejajar $\Pi$ yang titik-titiknya dipetakan ke $\ell_\infty$ bidang gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi sentral dari titik asal $O = [0:0:0:1]^T$ ke bidang $Z=f$ dinyatakan dalam koordinat homogen oleh matriks $3\times 4$ berperingkat penuh: $\mathbf{x} = \begin{pmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \begin{pmatrix} X \\ Y \\ Z \\ W \end{pmatrix}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan bayangan titik dan batas proyeksi sentral:</p>
  <ul>
    <li>1. Nyatakan koordinat objek 3D relatif terhadap pusat proyeksi $O$ sebagai $(X, Y, Z, 1)^T$.</li>
    <li>2. Kalikan dengan matriks proyeksi sentral $P$ untuk memperoleh $[fX : fY : Z]^T$.</li>
    <li>3. Periksa tanda $Z$: titik dengan $Z \gt 0$ berada di depan pusat proyeksi (terlihat), $Z = 0$ berada pada bidang fokal (dipetakan ke tak hingga gambar), dan $Z \lt 0$ berada di belakang pengamat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pusat proyeksi $O$ di $(0,0,0)$ memproyeksikan titik $A=(2, 4, 10, 1)$ dan $B=(1, 2, 5, 1)$ ke bidang $Z=2$. Matriks $P$ memetakan $A \mapsto [4 : 8 : 10] = (0{,}4,\; 0{,}8)$ dan $B \mapsto [2 : 4 : 5] = (0{,}4,\; 0{,}8)$ — keduanya tepat berimpit di satu piksel gambar karena $O, B, A$ kolinear pada sinar yang sama!</p>
  <ul>
    <li>Latihan 1: Tentukan bayangan titik $C = (3, -6, 0, 1)$ pada bidang fokal $Z = 0$ oleh proyeksi sentral di atas dan jelaskan maknanya.</li>
    <li>Latihan 2: Mengapa proyeksi sentral bukan pemetaan bijektif dari $\mathbb{R}^3$ ke $\mathbb{R}^2$, tetapi menjadi bijektif bila dibatasi pada satu bidang datar 3D $\Pi_{\text{obj}}$ yang tidak melalui $O$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada formulasi proyeksi sentral dasar; parameter intrinsik dan ekstrinsik kamera lengkap dibahas di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani model perspektif pelukis (Bab 11) dengan model aljabar kamera lubang jarum (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda $Z \lt 0$ saat memproyeksikan titik di belakang kamera; persamaan $x = f X/Z$ tetap menghasilkan koordinat $(x,y)$ terbalik meskipun titiknya berada di belakang pengamat sehingga wajib dilakukan *clipping* ($Z \gt 0$).</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>B. Proyeksi paralel (ortografik dan miring) sebagai kasus batas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana memindahkan pusat proyeksi $O$ ke titik di tak hingga di $\mathbb{RP}^3$ mengubah proyeksi sentral menjadi proyeksi paralel (ortografik/aksonometrik).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan matriks proyeksi ortografik/afin dari proyeksi sentral saat $f \to \infty$ dan $Z \to \infty$ dengan rasio konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pusat proyeksi di tak hingga $\mathbf{d}_\infty = [d_x : d_y : d_z : 0]^T$</li>
    <li>Proyeksi ortografik: $\mathbf{x} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} \mathbf{X}$</li>
    <li>Mengapa proyeksi paralel mempertahankan garis sejajar dan rasio panjang pada gambar teknik (isometrik/ortografik)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kamera ditempatkan sangat jauh di jarak $Z_0$ dan panjang fokus diperbesar sebanding ($f = s Z_0$), maka untuk objek berketebalan $|\Delta Z| \ll Z_0$, $\frac{f X}{Z_0 + \Delta Z} \approx s X$, sehingga proyeksi perspektif mereduksi menjadi proyeksi ortografik ber-skala $s$ (bagian dari transformasi afin).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kriteria membedakan proyeksi perspektif vs proyeksi ortografik/afin (*weak perspective*):</p>
  <ul>
    <li>1. Hitung rasio ketebalan objek $\Delta Z$ terhadap jarak rata-rata kamera $Z_0$.</li>
    <li>2. Jika $\Delta Z / Z_0 \ll 1$ (misal $\lt 0{,}05$ seperti potret telefoto jauh atau mikroskop), penyusutan kedalaman $\lt 5\%$ sehingga model ortografik terskala sudah memadai.</li>
    <li>3. Jika $\Delta Z / Z_0$ besar (objek dekat atau pemandangan luas), wajib memakai proyeksi sentral penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memotret gedung setinggi $30\text{ m}$ dan sedalam $\Delta Z = 20\text{ m}$ dari jarak $Z_0 = 2000\text{ m}$ memakai lensa telefoto ekstrem $f = 1000\text{ mm}$ menghasilkan rasio $\Delta Z / Z_0 = 0{,}01$, sehingga selisih ukuran bagian depan dan belakang gedung hanya $1\%$ dan gambar tampak nyaris ortografik tanpa konvergensi titik hilang yang mencolok.</p>
  <ul>
    <li>Latihan 1: Tuliskan matriks proyeksi miring (*oblique projection*) $3\times 4$ untuk arah sinar proyeksi $\mathbf{d} = (0{,}5, 0{,}5, 1, 0)^T$ ke bidang $Z=0$.</li>
    <li>Latihan 2: Mengapa gambar teknik mesin (CAD) memakai proyeksi ortografik/isometrik daripada proyeksi sentral saat mencantumkan dimensi ukuran?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada batas ortografik dan afin kamera; detail kalibrasi kamera perspektif penuh dibahas di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan hierarki transformasi Bab 4.E dengan kondisi fisik pengambilan gambar.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap efek 'zoom telefoto membuat latar belakang tampak lebih dekat dan rata' disebabkan oleh lensa yang mengubah ruang; efek kompresi perspektif murni muncul karena jarak kamera $Z_0$ terhadap objek sangat jauh sehingga rasio jarak antarobjek mengecil.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 (Camera Models — Cameras at Infinity).</p>
  </details>

  <details>
  <summary><h3>C. Proyeksi sentral antar dua bidang datar menginduksi homografi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap proyeksi sentral dari bidang datar dunia $\Pi_1$ ke bidang gambar $\Pi_2$ terwakili tepat oleh satu matriks homografi $3\times 3$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan matriks homografi $H_{3\times 3}$ dari matriks proyeksi kamera $P_{3\times 4}$ saat objek terletak pada bidang datar $Z_{\text{dunia}} = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembatasan $\mathbf{X} = (X, Y, 0, 1)^T$ pada bidang datar dunia</li>
    <li>Penghapusan kolom ketiga matriks $P = [\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3, \mathbf{p}_4]$ menjadi $H = [\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_4]$</li>
    <li>Mengapa dua foto berbeda dari satu bidang datar yang sama (dinding, lantai, dokumen) selalu dihubungkan oleh homografi $H_{21} = H_2 H_1^{-1}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila seluruh titik objek terletak pada bidang datar dunia $Z = 0$, maka $\mathbf{x} = P [X, Y, 0, 1]^T = [\mathbf{p}_1,\; \mathbf{p}_2,\; \mathbf{p}_4] [X, Y, 1]^T = H \mathbf{x}_{\text{bidang}}$; karena dua kamera masing-masing membentuk homografi $H_1$ dan $H_2$, korespondensi langsung antara kedua foto memenuhi $\mathbf{x}_2 = (H_2 H_1^{-1})\mathbf{x}_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembuktian homografi antar dua pandangan bidang datar:</p>
  <ul>
    <li>1. Tetapkan koordinat dunia sehingga bidang datar target berada pada $Z_{\text{dunia}} = 0$.</li>
    <li>2. Hapus kolom ke-3 dari matriks $3\times 4$ kamera 1 dan kamera 2 untuk memperoleh matriks $3\times 3$ $H_1$ dan $H_2$.</li>
    <li>3. Komposisikan $\mathbf{x}_2 = H_2 (H_1^{-1} \mathbf{x}_1)$ dan pastikan $H_1$ invertible (pusat kamera tidak terletak di bidang datar itu sendiri).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kamera yang diputar murni di sekitar pusat optiknya tanpa translasi ($\mathbf{t} = \mathbf{0}$), semua titik 3D di segala kedalaman dihubungkan antar dua foto oleh homografi $H = K_2 R K_1^{-1}$ (dasar jahitan foto panorama!). Hal yang sama juga berlaku untuk titik-titik pada lantai datar walau kamera bergerak jauh.</p>
  <ul>
    <li>Latihan 1: Buktikan bahwa jika sebuah kamera berotasi murni sebesar sudut $\theta$ di tempatnya ($P_1 = K[I \mid \mathbf{0}]$ dan $P_2 = K[R \mid \mathbf{0}]$), maka kedalaman $Z$ saling meniadakan dan kedua citra terhubung oleh homografi $H = K R K^{-1}$.</li>
    <li>Latihan 2: Mengapa dua foto gedung bertingkat dari dua posisi kamera yang berbeda **tidak** dapat dipetakan satu sama lain oleh satu homografi tunggal?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada homografi terinduksi bidang datar dan rotasi murni; geometri epipolar dua pandangan objek 3D umum berada di luar cakupan buku pengenalan ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan alasan matematis mengapa DLT 2D (Bab 4.D) bekerja sempurna untuk rektifikasi fasad bangunan dan dokumen (Bab 15 & 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggabungkan dua foto dari posisi kamera berbeda untuk objek 3D berjarak dekat hanya memakai homografi 2D; objek pada kedalaman berbeda mengalami paralaks sehingga tidak cocok satu homografi.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 13; Szeliski, Computer Vision.</p>
  </details>

  <details>
  <summary><h3>D. Irisan kerucut sebagai proyeksi sentral lingkaran</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kembali asal-usul nama 'irisan kerucut' (*conic sections*) secara projektif: proyeksi sentral lingkaran ke bidang miring.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan dan membuktikan bahwa lingkaran di bidang $\Pi_1$ terproyeksi menjadi elips, parabola, atau hiperbola di bidang $\Pi_2$ tergantung posisi bidang fokal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerucut proyeksi yang dibentuk oleh sinar dari pusat $O$ melalui sebuah lingkaran di $\Pi_1$</li>
    <li>Ketiga kasus irisan oleh $\Pi_2$: tidak memotong bidang fokal (Elips), menyinggung bidang fokal (Parabola), memotong bidang fokal di dua garis (Hiperbola)</li>
    <li>Kesamaan penuh dengan klasifikasi perpotongan konik terhadap $\ell_\infty$ (Bab 9.A)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena sinar-sinar dari puncak $O$ melalui lingkaran pada $\Pi_1$ membentuk kerucut kuadratik sejati, perpotongannya dengan bidang gambar $\Pi_2$ bergantung pada berapa banyak pembangkit kerucut yang sejajar dengan $\Pi_2$ (memotong $\ell_\infty$ milik $\Pi_2$): $0$ (elips), $1$ (parabola), atau $2$ (hiperbola).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memprediksi jenis bayangan lingkaran di bawah proyeksi sentral:</p>
  <ul>
    <li>1. Gambar bidang sejajar bidang gambar $\Pi_2$ yang melewati puncak $O$ (bidang fokal $\Pi_0$).</li>
    <li>2. Periksa irisan bidang fokal $\Pi_0$ dengan lingkaran asli di $\Pi_1$.</li>
    <li>3. Jika lingkaran asli seluruhnya berada di depan $\Pi_0$ ($0$ titik potong): elips; jika menyentuh $\Pi_0$ di $1$ titik: parabola; jika memotong $\Pi_0$ di $2$ titik: hiperbola.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah lampu senter berbentuk kerucut lingkaran diarahkan ke dinding datar. Ketika sumbu senter tegak lurus dinding, cahaya membentuk lingkaran; saat dimiringkan sedang, membentuk elips; saat salah satu sisi tepi sinar senter tepat sejajar dengan dinding, berkas cahaya di dinding membentuk parabola; dan saat dimiringkan lebih jauh sehingga sebagian kerucut sinar menembak melewati belakang garis singgung dinding, terbentuk satu cabang hiperbola!</p>
  <ul>
    <li>Latihan 1: Jelaskan mengapa pada proyeksi sentral sebuah lingkaran yang memotong bidang fokal, hanya satu cabang hiperbola yang terlihat di depan kamera ($Z \gt 0$), sedangkan cabang lainnya berada secara maya di belakang kamera ($Z \lt 0$).</li>
    <li>Latihan 2: Hubungkan kondisi 'lingkaran memotong bidang fokal' dengan 'konik memotong $\ell_\infty$' pada Bab 9.A.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada geometri kerucut proyeksi di $\mathbb{R}^3$ tanpa menurunkan persamaan kuadrik 3D umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan geometri kerucut klasik Apollonius dengan proyeksi sentral Bab 13 dan klasifikasi konik Bab 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bayangan lingkaran pada bidang datar selalu berbentuk elips; bila tepi lingkaran melintas di bawah/belakang mata pengamat (memotong bidang fokal), bayangannya di bidang gambar datar terbuka menjadi parabola atau hiperbola.</p>

  <p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 1 & 4; Coxeter (2003), Bab 8.</p>
  </details>

  <details>
  <summary><h3>E. Sifat kedalaman terbalik dan batas bidang fokal</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis fenomena pembalikan bayangan di belakang titik fokus serta pembagian ruang oleh bidang fokal dalam proyeksi sentral.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi posisi gambar apabila suatu segmen garis 3D melintasi bidang fokal di $Z = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembalikan tanda koordinat $(x, y) = (fX/Z, fY/Z)$ saat $Z$ berubah dari positif ke negatif</li>
    <li>Segmen garis yang menembus bidang fokal $Z = 0$ terbelah menjadi dua sinar berlawanan menuju $\pm\infty$ pada bidang afin gambar</li>
    <li>Mengapa dalam $\mathbb{RP}^2$ segmen tersebut tetap satu segmen kontinu yang melintasi $\ell_\infty$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah segmen garis 3D $\mathbf{X}(t) = (1-t)\mathbf{A} + t\mathbf{B}$ dengan $Z_A \gt 0$ dan $Z_B \lt 0$ melewati bidang fokal di $t^* = \frac{Z_A}{Z_A - Z_B}$; pada bidang proyeksi $\mathbb{RP}^2$, bayangannya adalah segmen projektif yang melintasi $\ell_\infty$ tepat di $t^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah melacak segmen garis 3D yang melintasi bidang fokal:</p>
  <ul>
    <li>1. Cek tanda $Z_A$ dan $Z_B$; jika berlawanan tanda, segmen memotong bidang fokal di $t^* = Z_A / (Z_A - Z_B)$.</li>
    <li>2. Bagian dengan $Z \gt 0$ tergambar sebagai sinar dari bayangan $A$ menuju titik tak hingga arah $(X(t^*), Y(t^*))$.</li>
    <li>3. Bagian dengan $Z \lt 0$ (bila tidak di-*clip*) muncul di sisi seberang gambar dari arah berlawanan menuju bayangan $B$; dalam aplikasi kamera nyata bagian $Z \le 0$ dibuang (*near-plane clipping*).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik $A = (1, 1, 2)$ dan $B = (1, 1, -2)$ dihubungkan oleh segmen garis sejajar sumbu $Z$ pada $(X,Y)=(1,1)$. Pada $Z=1$ bayangan $A$ di $(0{,}5, 0{,}5)$, saat $t \to 0{,}5^-$ ($Z \to 0^+$) bayangan meluncur ke $(+\infty, +\infty)$, melintasi $\ell_\infty$ di $[1:1:0]$, dan untuk $Z \lt 0$ berlanjut secara matematis dari $(-\infty, -\infty)$ ke $(-0{,}5, -0{,}5)$.</p>
  <ul>
    <li>Latihan 1: Cari titik potong dengan bidang fokal $Z=0$ untuk segmen antara $A=(2, 0, 3)$ dan $B=(-1, 3, -1)$.</li>
    <li>Latihan 2: Mengapa perangkat lunak grafika 3D selalu menetapkan *near clipping plane* pada $Z = Z_{\text{near}} \gt 0$ (misal $0{,}1\text{ m}$) alih-alih $Z = 0$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 tentang proyeksi sentral abstrak sebelum masuk ke parameter lengkap kamera nyata di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat tertutup garis projektif (Bab 1.C) dengan perilaku numerik proyeksi 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memproyeksikan titik $Z \lt 0$ di belakang kamera tanpa *clipping* sehingga objek di belakang fotografer muncul terbalik di tengah foto.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Shirley & Marschner, Fundamentals of Computer Graphics.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Geometri kamera lubang jarum</h2></summary>

<p><strong>Catatan:</strong> Bab ini memformalkan model kamera lubang jarum (*pinhole camera*): matriks kalibrasi intrinsik $K$, transformasi ekstrinsik $[R \mid \mathbf{t}]$, proyeksi $P = K[R \mid \mathbf{t}]$, dan efek panjang fokus terhadap perspektif.</p>

  <details>
  <summary><h3>A. Model fisik kamera lubang jarum dan pembalikan bayangan</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan prinsip optik *camera obscura* (lubang jarum) dan konvensi bidang gambar maya di depan pusat optik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan proyeksi segitiga sebangun lubang jarum serta membedakan bidang sensor terbalik ($Z = -f$) dari bidang gambar maya tegak ($Z = +f$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang jarum (*pinhole*) di pusat optik $O$ menyaring satu sinar per titik objek</li>
    <li>Pembalikan citra pada sensor nyata $Z = -f$: $(x, y) = (-f X/Z, -f Y/Z)$</li>
    <li>Konvensi matematis bidang gambar maya di depan pusat $Z = +f$: $(x, y) = (f X/Z, f Y/Z)$ tanpa tanda minus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kamera lubang jarum berjarak fokus $f$, segitiga sebangun antara objek di jarak $Z$ dan sensor di belakang lubang jarum berjarak $f$ memberikan $x_{\text{sensor}} = -f\frac{X}{Z}$; untuk kemudahan aljabar tanpa membalik gambar, visi komputer meletakkan bidang citra maya di $Z = +f$ dengan $x = f\frac{X}{Z},\; y = f\frac{Y}{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menghitung ukuran citra di sensor dari ukuran objek nyata:</p>
  <ul>
    <li>1. Pastikan jarak objek $Z$ dan tinggi objek $H$ memakai satuan konsisten (misal meter atau milimeter).</li>
    <li>2. Hitung tinggi citra di sensor: $h_{\text{mm}} = f_{\text{mm}} \cdot \frac{H}{Z}$.</li>
    <li>3. Untuk konversi ke piksel, bagi $h_{\text{mm}}$ dengan ukuran fisik satu piksel (pitch piksel $\Delta p$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah gedung setinggi $H = 40\text{ m}$ dipotret dari jarak $Z = 100\text{ m}$ dengan lensa $f = 50\text{ mm}$ pada sensor *full-frame* (tinggi sensor $24\text{ mm}$). Tinggi bayangan gedung pada sensor ialah $h = 50\text{ mm} \cdot \frac{40}{100} = 20\text{ mm}$, yang hampir memenuhi tinggi vertikal bingkai $24\text{ mm}$!</p>
  <ul>
    <li>Latihan 1: Pada jarak $Z$ berapakah gedung setinggi $40\text{ m}$ tersebut tepat mengisi penuh tinggi sensor $24\text{ mm}$ bila memakai lensa $f = 35\text{ mm}$?</li>
    <li>Latihan 2: Mengapa dalam model lubang jarum ideal seluruh objek dari dekat hingga tak hingga selalu tampak tajam (*infinite depth of field*)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada geometri optik ideal lubang jarum tanpa membahas difraksi gelombang atau aberasi lensa kaca.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan proyeksi sentral Bab 13 dengan parameterisasi matriks kalibrasi kamera pada Subbab 14.B–14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi tinggi objek dalam meter dengan jarak dalam kilometer tanpa menyamakan satuan, atau lupa mengonversi milimeter ke piksel saat membandingkan hasil dengan resolusi foto.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1.</p>
  </details>

  <details>
  <summary><h3>B. Matriks kalibrasi intrinsik K: Fokus, titik utama, dan skala piksel</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan matriks kalibrasi $3\times 3$ segitiga atas $K$ yang mengubah koordinat metrik bidang gambar menjadi koordinat piksel digital.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks intrinsik $K$ dari panjang fokus $f$, ukuran piksel $(m_x, m_y)$, titik utama $(c_x, c_y)$, dan faktor kemiringan *skew* $s$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter fokus dalam piksel: $\alpha_x = f m_x$, $\alpha_y = f m_y$</li>
    <li>Titik utama (*principal point*) dalam piksel: $(c_x, c_y)$ (umumnya dekat pusat resolusi $(W/2, H/2)$)</li>
    <li>Bentuk lengkap matriks intrinsik: $K = \begin{pmatrix} \alpha_x & s & c_x \\ 0 & \alpha_y & c_y \\ 0 & 0 & 1 \end{pmatrix}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan koordinat kamera ter-normalisasi $(X_c/Z_c,\; Y_c/Z_c,\; 1)^T$, koordinat piksel homogen $\mathbf{u} = [u : v : 1]^T$ diperoleh lewat $\mathbf{u} = K \begin{pmatrix} X_c \\ Y_c \\ Z_c \end{pmatrix}$, di mana $K$ memuat $5$ derajat kebebasan internal kamera ($4$ bila $s = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung koordinat piksel titik 3D dalam sistem koordinat kamera:</p>
  <ul>
    <li>1. Susun $K$ dari spesifikasi kamera: $\alpha_x = f / \Delta p_x$, $\alpha_y = f / \Delta p_y$, $s=0$, dan $(c_x, c_y) = (W/2, H/2)$.</li>
    <li>2. Kalikan $\mathbf{u}_{\text{hom}} = K \mathbf{X}_c$.</li>
    <li>3. Bagi komponen pertama dan kedua dengan komponen ketiga ($Z_c$) untuk mendapatkan posisi piksel $(u, v)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kamera beresolusi $1920 \times 1080$ piksel memiliki $\alpha_x = \alpha_y = 1600\text{ px}$, $s = 0$, dan $c_x = 960, c_y = 540$. Titik dalam koordinat kamera pada $\mathbf{X}_c = (1{,}5,\; -0{,}5,\; 5{,}0)^T$ dipetakan oleh $K \mathbf{X}_c = (1600(1{,}5)+960(5),\; 1600(-0{,}5)+540(5),\; 5)^T = (7200,\; 1900,\; 5)^T$, sehingga posisi pikselnya adalah $(u, v) = (1440,\; 380)$.</p>
  <ul>
    <li>Latihan 1: Hitung posisi piksel titik $\mathbf{X}_c = (-2{,}0,\; 1{,}0,\; 10{,}0)^T$ pada kamera yang sama.</li>
    <li>Latihan 2: Mengapa pada sensor kamera modern hampir selalu diasumsikan *skew* $s = 0$ dan rasio aspek piksel $\alpha_x = \alpha_y$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada parameter internal kamera $K$; posisi dan orientasi kamera di dunia 3D dibahas di Subbab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menguraikan bagian intrinsik dari matriks proyeksi kamera standar.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $(c_x, c_y)$ selalu tepat sama dengan $(W/2, H/2)$; pada lensa nyata atau foto yang sudah di-*crop*, titik utama dapat bergeser puluhan piksel dari pusat citra.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1.</p>
  </details>

  <details>
  <summary><h3>C. Parameter ekstrinsik: Rotasi R dan translasi t kamera di dunia 3D</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan posisi dan arah pandang kamera di ruang dunia $(X_w, Y_w, Z_w)$ menggunakan transformasi kaku 3D $[R \mid \mathbf{t}]$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi koordinat titik dunia menjadi koordinat kamera memakai matriks rotasi $R$ dan vektor translasi $\mathbf{t} = -R\mathbf{C}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat dunia $\mathbf{X}_w$ vs koordinat kamera $\mathbf{X}_c = R(\mathbf{X}_w - \mathbf{C}) = R\mathbf{X}_w + \mathbf{t}$</li>
    <li>Hubungan pusat kamera dunia $\mathbf{C}$ dengan translasi $\mathbf{t}$: $\mathbf{t} = -R\mathbf{C}$</li>
    <li>Matriks proyeksi kamera penuh $3\times 4$: $P = K[R \mid \mathbf{t}]$ (total $5 + 3 + 3 = 11$ DOF)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kamera terletak di titik dunia $\mathbf{C} \in \mathbb{R}^3$ dengan orientasi matriks ortogonal $R \in SO(3)$ (baris-baris $R$ adalah sumbu kanan, bawah, dan pandang kamera di dunia), maka proyeksi lengkap titik homogen dunia $\mathbf{X}_w$ adalah $\mathbf{x} = K[R \mid -R\mathbf{C}]\mathbf{X}_w$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menyusun matriks proyeksi lengkap $P = K[R \mid \mathbf{t}]$:</p>
  <ul>
    <li>1. Tentukan pusat kamera $\mathbf{C}$ di koordinat dunia dan matriks rotasi $R$ dari dunia ke bingkai kamera.</li>
    <li>2. Hitung $\mathbf{t} = -R\mathbf{C}$ (bukan $+\mathbf{C}$!).</li>
    <li>3. Gabungkan $M = [R \mid \mathbf{t}]$ ($3\times 4$), lalu kalikan dari kiri dengan $K$ untuk memperoleh $P = KM$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kamera berada di $\mathbf{C} = (0, -10, 2)^T$ menghadap lurus ke sumbu $+Y$ dunia dengan sumbu atas kamera mengarah $+Z$ dunia (sumbu bawah $-Z$). Maka baris $R$ ialah kanan $(1,0,0)$, bawah $(0,0,-1)$, pandang $(0,1,0)$, sehingga $R = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}$ ($\det R = +1$) dan $\mathbf{t} = -R\mathbf{C} = (0, 2, 10)^T$. Titik dunia $(2, 0, 2, 1)^T$ menjadi $\mathbf{X}_c = R(2,0,2)^T + (0,2,10)^T = (2, 0, 10)^T$ (berjarak $10$ di depan kamera!).</p>
  <ul>
    <li>Latihan 1: Verifikasi bahwa $P\mathbf{C}_{\text{hom}} = \mathbf{0}$ (pusat kamera adalah ruang nol dari matriks $P$).</li>
    <li>Latihan 2: Mengapa matriks $P$ berukuran $3\times 4$ memiliki tepat $11$ derajat kebebasan, bukan $12$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada formulasi $P = K[R \mid \mathbf{t}]$ untuk kamera lubang jarum tanpa distorsi non-linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan parameter internal (Subbab 14.B) dan eksternal menjadi model kamera lengkap yang menjadi standar visi komputer.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar $\mathbf{t} = -R\mathbf{C}$ dengan $+\mathbf{C}$ atau memakai $R^T$ terbalik, sehingga posisi titik di depan kamera justru terhitung berada di belakang kamera.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1–6.2.</p>
  </details>

  <details>
  <summary><h3>D. Sudut pandang (FOV), panjang fokus, dan efek kompresi perspektif</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan hubungan matematis antara panjang fokus $f$, lebar sensor $W$, sudut pandang (*Field of View*), serta mengapa perubahan jarak kamera—bukan lensa—yang mengubah perspektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut pandang horizontal/vertikal dari panjang fokus dan membuktikan bahwa *zoom* di tempat yang sama hanyalah pembesaran 2D tanpa mengubah perspektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sudut pandang: $\text{FOV} = 2\arctan\left(\frac{W}{2f}\right)$</li>
    <li>Invariansi perspektif pada pusat kamera tetap: mengubah $f$ di posisi $\mathbf{C}$ tetap hanya mengalikan citra dengan homografi $K_2 K_1^{-1}$</li>
    <li>Efek 'Dolly Zoom' (efek Vertigo): mendekatkan kamera sambil memperlebar lensa ($f/Z$ dijaga konstan untuk subjek utama)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua kamera di pusat yang sama $\mathbf{C}$ dengan orientasi sama namun panjang fokus berbeda $f_1$ dan $f_2$ memiliki koordinat citra yang terhubung oleh penskalaan murni $(u_2 - c_x) = \frac{f_2}{f_1}(u_1 - c_x)$; perspektif relatif antara latar depan dan latar belakang hanya berubah apabila rasio kedalaman $\frac{Z_{\text{belakang}}}{Z_{\text{depan}}}$ berubah (yakni ketika kamera berpindah tempat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menghitung sudut pandang dan merancang efek *dolly zoom*:</p>
  <ul>
    <li>1. Hitung sudut pandang horizontal dari lebar sensor $W$ dan panjang fokus $f$: $\text{FOV}_h = 2\arctan(W/(2f))$.</li>
    <li>2. Untuk menjaga tinggi subjek utama di kedalaman $Z$ tetap sama di sensor saat $Z$ diubah, jaga rasio $f / Z = \text{konstan}$.</li>
    <li>3. Amati perubahan ukuran relatif latar belakang di jarak $Z + \Delta Z$: $\frac{f}{Z + \Delta Z} = \frac{f/Z}{1 + \Delta Z/Z}$ membesar saat $Z$ diperbesar.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sensor *full-frame* ($W = 36\text{ mm}$), lensa $f = 24\text{ mm}$ memberi $\text{FOV}_h = 2\arctan(18/24) \approx 73{,}7^\circ$; lensa $f = 50\text{ mm}$ memberi $39{,}6^\circ$; dan lensa $f = 200\text{ mm}$ memberi $10{,}3^\circ$. Jika seorang subjek di $Z_1 = 2\text{ m}$ dipotret dengan $f = 24\text{ mm}$ sementara gedung latar belakang di $Z_2 = 22\text{ m}$ ($11\times$ lebih jauh), rasio tinggi tampak gedung mengecil $11\times$. Jika fotografer mundur ke $Z_1 = 10\text{ m}$ memakai $f = 120\text{ mm}$ ($Z_2 = 30\text{ m}$, hanya $3\times$ lebih jauh), ukuran subjek tetap sama, tetapi gedung tampak $3{,}67\times$ lebih besar di belakang subjek!</p>
  <ul>
    <li>Latihan 1: Hitung $\text{FOV}$ diagonal pada sensor $36\text{ mm} \times 24\text{ mm}$ (diagonal $43{,}27\text{ mm}$) untuk lensa $35\text{ mm}$.</li>
    <li>Latihan 2: Mengapa melakukan *crop* pada foto lensa $24\text{ mm}$ dari titik berdiri yang sama menghasilkan perspektif yang persis identik dengan memotret memakai lensa $72\text{ mm}$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perspektif lubang jarum; efek kedalaman ruang (*bokeh*/bukaan diafragma) tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Meluruskan kesalahpahaman umum fotografi melalui aljabar proyeksi $P = K[R \mid \mathbf{t}]$.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai mitos bahwa 'lensa lebar membuat hidung membesar dan lensa tele membuat wajah rata secara optik'; penyebabnya adalah jarak kamera ke wajah yang terlalu dekat saat memakai lensa lebar.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi kamera sederhana dari objek bermarka dan dekomposisi P</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan cara mengestimasi matriks proyeksi $P$ dari korespondensi 3D–2D (DLT 3D) serta memfaktorkan $P$ menjadi $K, R, \mathbf{t}$ via dekomposisi RQ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan langkah kalibrasi DLT 3D dan menjelaskan cara memisahkan matriks intrinsik $K$ dari matriks rotasi $R$ menggunakan dekomposisi RQ.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DLT 3D: dari $N \ge 6$ titik dunia $(X_i, Y_i, Z_i)$ dan piksel $(u_i, v_i)$ untuk menemukan $P_{3\times 4}$</li>
    <li>Dekomposisi RQ pada submatriks $3\times 3$ kiri $M = K R$ (dengan $K$ segitiga atas dan $R$ ortogonal)</li>
    <li>Penentuan pusat kamera langsung dari ruang nol $P$: $P\mathbf{C} = \mathbf{0}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $P = [M \mid \mathbf{p}_4] = [KR \mid K\mathbf{t}]$, matriks $3\times 3$ kiri $M$ dapat difaktorkan secara unik menjadi hasil kali matriks segitiga atas $K$ (dengan entri diagonal positif) dan matriks ortogonal $R$ melalui dekomposisi RQ, lalu $\mathbf{t} = K^{-1}\mathbf{p}_4$ dan $\mathbf{C} = -M^{-1}\mathbf{p}_4$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dekomposisi $P = [M \mid \mathbf{p}_4]$ menjadi parameter fisik:</p>
  <ul>
    <li>1. Pastikan $P$ diestimasi dari $\ge 6$ titik 3D yang **tidak sebidang** (koplanaritas membuat DLT 3D merosot).</li>
    <li>2. Terapkan dekomposisi RQ (bukan QR!) pada $M$ sehingga $M = KR$; sesuaikan tanda kolom $R$ / baris $K$ agar diagonal $K$ positif dan $\det R = +1$.</li>
    <li>3. Hitung $\mathbf{C} = -M^{-1}\mathbf{p}_4$ sebagai posisi kamera di ruang dunia.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan matriks terkalibrasi $P = \begin{pmatrix} 1000 & 0 & 500 & -2000 \\ 0 & 1000 & 400 & -1000 \\ 0 & 0 & 1 & -5 \end{pmatrix}$. Submatriks kiri $M = \begin{pmatrix} 1000 & 0 & 500 \\ 0 & 1000 & 400 \\ 0 & 0 & 1 \end{pmatrix}$ sudah berbentuk segitiga atas, sehingga $K = M$ ($\alpha_x = \alpha_y = 1000, c_x = 500, c_y = 400$) dan $R = I$! Vektor translasi $\mathbf{t} = K^{-1}\mathbf{p}_4 = (0{,}5,\; 1,\; -5)^T$, sehingga pusat kamera dunia ialah $\mathbf{C} = -\mathbf{t} = (-0{,}5,\; -1,\; 5)^T$.</p>
  <ul>
    <li>Latihan 1: Verifikasi bahwa $K \mathbf{t} = (-2000, -1000, -5)^T$ pada contoh di atas dan uji bahwa $P \mathbf{C}_{\text{hom}} = \mathbf{0}$.</li>
    <li>Latihan 2: Mengapa titik-titik kalibrasi 3D tidak boleh terletak semuanya pada satu dinding datar saat mengestimasi $P_{3\times 4}$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip DLT 3D dan dekomposisi RQ tanpa membahas metode kalibrasi papan catur multi-pandangan Zhang secara lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan kamera lubang jarum dengan menyediakan jembatan ke proses koreksi perspektif pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan dekomposisi QR ($M = QR$) alih-alih RQ ($M = KR$); urutan QR menempatkan matriks ortogonal di kiri dan segitiga atas di kanan, yang terbalik dari urutan fisik $K \cdot R$.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 7 (Computation of the Camera Matrix P).</p>
  </details>

  <details>
  <summary><h3>F. Distorsi lensa radial dan batas model lubang jarum</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan penyimpangan garis lurus akibat distorsi barel dan bantal (*barrel/pincushion*) pada lensa nyata dan cara mengoreksinya sebelum memakai persamaan projektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala distorsi radial pada foto sudut lebar dan menerapkan model polinomial Brown–Conrady sebelum melakukan rektifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Distorsi barel ($k_1 \lt 0$): garis lurus melengkung cembung ke luar di tepi foto</li>
    <li>Distorsi bantal (*pincushion*, $k_1 \gt 0$): garis lurus melengkung cekung ke dalam</li>
    <li>Model polinomial radial: $x_d = x_u(1 + k_1 r^2 + k_2 r^4)$ terhadap pusat distorsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada koordinat citra ternormalisasi $r^2 = x_u^2 + y_u^2$, distorsi radial memindahkan titik ideal $(x_u, y_u)$ ke $(x_d, y_d) = (1 + k_1 r^2 + k_2 r^4)(x_u, y_u)$, yang bersifat non-linear sehingga garis lurus tidak lagi lurus dan wajib dikoreksi (*undistort*) sebelum menerapkan homografi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur praproses foto sebelum melakukan analisis projektif:</p>
  <ul>
    <li>1. Periksa kelurusan tepi bangunan atau kusen pintu dekat tepi bingkai foto.</li>
    <li>2. Jika garis lurus tampak melengkung, aplikasikan kalibrasi koefisien $(k_1, k_2)$ untuk meluruskan citra (*undistortion*).</li>
    <li>3. Setelah citra memenuhi model lubang jarum linear, barulah hitung homografi $H$ atau titik hilang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lensa *action cam* dengan $k_1 = -0{,}25$ pada koordinat ternormalisasi, titik di sudut foto dengan $r = 0{,}8$ ($r^2 = 0{,}64$) tertarik masuk ke pusat oleh faktor $1 - 0{,}25(0{,}64) = 0{,}84$ ($16\%$ lebih dekat ke pusat), melengkungkan garis horison lurus menjadi kurva parabola.</p>
  <ul>
    <li>Latihan 1: Hitung faktor pergeseran radial pada $r = 0{,}2$ dan $r = 0{,}9$ untuk $k_1 = -0{,}25$, lalu jelaskan mengapa pusat foto hampir tidak terpengaruh distorsi radial.</li>
    <li>Latihan 2: Mengapa homografi $3\times 3$ tidak pernah bisa memperbaiki distorsi barel?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 dengan memperlihatkan batas berlakunya model linear lubang jarum sebelum masuk ke teknik rektifikasi foto pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri kamera ideal (Subbab 14.A–E) dengan kualitas praproses data foto nyata (Bab 15 & Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba meluruskan gedung yang tampak melengkung akibat lensa *fisheye* hanya dengan transformasi perspektif di editor foto; transformasi projektif $PGL(3,\mathbb{R})$ selalu memetakan garis lengkung tetap menjadi garis lengkung.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 7 (Radial Distortion).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Koreksi perspektif foto</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaplikasikan homografi $H$, rektifikasi empat titik, rektifikasi bertahap afin–metrik, serta teknik *resampling* piksel untuk meluruskan foto miring dokumen, lukisan, dan fasad bangunan.</p>

  <details>
  <summary><h3>A. Masalah rektifikasi foto miring (keystoning) pada dokumen dan fasad</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fenomena *keystoning* (persegi panjang tampak menjadi trapesium/kuadrilateral) dan merumuskan tujuan koreksi perspektif sebagai pemetaan homografi balik $H^{-1}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pemotongan/rotasi biasa dari rektifikasi perspektif penuh dan mengidentifikasi kapan sebuah foto dapat diluruskan dengan satu homografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek *keystoning*: sisi sejajar gedung/dokumen mengerucut saat bidang sensor tidak sejajar bidang objek</li>
    <li>Syarat sah rektifikasi tunggal: objek target harus terletak pada satu bidang datar (*coplanar*)</li>
    <li>Pemetaan balik: $\mathbf{x}_{\text{lurus}} = H\mathbf{x}_{\text{foto}}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah foto miring dari objek datar dapat dipulihkan ke tampilan tegak lurus (*fronto-parallel*) oleh tepat satu homografi $H \in PGL(3,\mathbb{R})$ apabila efek distorsi lensa radial telah dihilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist sebelum melakukan koreksi perspektif pada foto:</p>
  <ul>
    <li>1. Pastikan elemen yang ingin diluruskan berada pada satu bidang datar (misal selembar kertas di meja atau satu sisi dinding rata gedung).</li>
    <li>2. Pastikan kedalaman objek tidak menonjol jauh (balkon atau atap menjorok akan mengalami paralaks setelah dinding diluruskan).</li>
    <li>3. Tentukan metode yang dipakai: 4 titik sudut diketahui (Subbab 15.B) atau rektifikasi dua tahap dari garis hilang dan sudut siku-siku (Subbab 15.C).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi pemindai dokumen ponsel (*document scanner*) mendeteksi keempat sudut kertas A4 yang tampak trapesium pada foto, lalu menghitung homografi $H$ menuju persegi panjang rasio $1 : \sqrt{2}$ untuk menghasilkan salinan datar siap baca.</p>
  <ul>
    <li>Latihan 1: Mengapa sebuah foto piringan hitam atau lukisan berbingkai dapat diluruskan sempurna oleh satu homografi, sedangkan foto patung 3D tidak bisa?</li>
    <li>Latihan 2: Apa yang terjadi pada objek di belakang dinding (seperti awan atau gedung lain) saat dinding depan diluruskan ke depan?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kerangka masalah rektifikasi planar sebelum algoritma komputasinya diuraikan pada Subbab 15.B–15.C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan teorema homografi bidang datar (Bab 13.C) ke dalam tugas pemrosesan citra sehari-hari.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba meluruskan seluruh sisi kiri dan kanan sebuah sudut bangunan sekaligus dengan satu matriks homografi; dua dinding tegak lurus berada pada dua bidang berbeda sehingga wajib diproses secara terpisah atau digabungkan sebagai tampak bentangan.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
  </details>

  <details>
  <summary><h3>B. Rektifikasi langsung dengan empat titik sudut berkorespondensi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan algoritma DLT empat titik dari Bab 4.D untuk meluruskan objek persegi panjang yang diketahui rasio panjang-lebarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih empat titik sudut pada foto miring, menetapkan koordinat target sesuai rasio aspek asli, dan menghitung homografi koreksinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penetapan 4 titik sumber $\mathbf{p}_1, \dots, \mathbf{p}_4$ di foto (urutan searah/berlawanan jarum jam konsisten)</li>
    <li>Penetapan 4 titik tujuan $(0,0), (W,0), (W,H), (0,H)$ sesuai rasio aspek asli objek</li>
    <li>Kapan hanya diketahui bentuk persegi panjang tanpa rasio aspek eksak ($W/H$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila empat sudut objek pada foto berkoordinat $(x_i, y_i)$ ($i=1..4$) dan dimensi target adalah lebar $W$ dan tinggi $H$, homografi $H_{\text{rect}}$ dihitung melalui DLT dari 4 pasang titik $(x_i, y_i) \leftrightarrow (u_i, v_i)$ pada persegi panjang $[0,W]\times[0,H]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi perspektif 4 titik langkah demi langkah:</p>
  <ul>
    <li>1. Klik atau ukur empat sudut bidang datar di foto dalam urutan melingkar (misal kiri-atas, kanan-atas, kanan-bawah, kiri-bawah).</li>
    <li>2. Tetapkan ukuran kanvas keluaran $(W, H)$ sesuai rasio dimensi fisik asli objek (misal A4: $1 : 1{,}414$, kartu kredit: $85{,}6 : 53{,}98$).</li>
    <li>3. Hitung $H_{\text{rect}}$ lewat DLT (Bab 4.D) dan terapkan pemetaan piksel mundur (*inverse warping*).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat sudut poster berukuran $60\text{ cm} \times 90\text{ cm}$ ($W:H = 2:3$) muncul di foto pada $(200, 150), (700, 120), (820, 780), (140, 750)$. Kita menetapkan titik tujuan $(0,0), (600,0), (600,900), (0,900)$ pada kanvas $600 \times 900$ piksel, lalu menyusun $8$ baris persamaan DLT untuk menyelesaikan matriks $H_{\text{rect}}$ secara eksak.</p>
  <ul>
    <li>Latihan 1: Jika dimensi asli sebuah jendela persegi panjang tidak diketahui, apa yang tetap bisa dipulihkan oleh pemetaan ke persegi $[0, 1000]\times[0, 1000]$ (hanya hingga faktor peregangan rasio aspek)?</li>
    <li>Latihan 2: Mengapa urutan penomoran titik tujuan wajib konsisten dengan urutan penomoran titik sumber (tidak boleh menukar dua sudut bawah)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kasus 4 titik sudut diketahui; rektifikasi tanpa mengetahui 4 sudut persegi dibahas di Subbab 15.C.</p>

  <h4>Keterkaitan</h4>
  <p>Mengimplementasikan Teorema Dasar (Bab 4.C) dan DLT (Bab 4.D) secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan kanvas tujuan berbentuk persegi ($W=H$) untuk benda persegi panjang tanpa mengoreksi rasio aspek; meskipun garis sejajar pulih, seluruh foto akan tampak gepeng atau memanjang.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Rektifikasi bertahap: Pemulihan afin lalu pemulihan metrik</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari metode elegan Hartley–Zisserman untuk meluruskan foto tanpa mengetahui satu pun ukuran koordinat sudut, cukup dengan dua pasang garis sejajar dan dua pasang garis tegak lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan rektifikasi dua langkah: pertama mengembalikan $\ell_\infty$ (afin), lalu memulihkan sudut siku-siku (metrik).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (Rektifikasi Afin): temukan $\mathbf{v}_1, \mathbf{v}_2$, bentuk $\mathbf{l}_\infty^{\text{img}} = \mathbf{v}_1 \times \mathbf{v}_2 = [l_1 : l_2 : l_3]^T$, lalu terapkan $H_A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ l_1 & l_2 & l_3 \end{pmatrix}$</li>
    <li>Tahap 2 (Rektifikasi Metrik): gunakan dua pasang garis saling tegak lurus $(\mathbf{l}_i, \mathbf{m}_i)$ untuk mencari konik dual $C_\infty^*$ atau matriks $S = K K^T$ berentri 2 DOF</li>
    <li>Keunggulan metode dua tahap: hanya butuh sifat paralel & siku-siku di adegan, bukan koordinat pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahap 1, matriks $H_A$ dengan baris ketiga $\mathbf{l}_\infty^{\text{img}T}$ memetakan garis hilang kembali ke garis di tak hingga $[0 : 0 : 1]^T$ ($H_A^{-T}\mathbf{l}_\infty^{\text{img}} = [0:0:1]^T$), memulihkan semua kesejajaran dan rasio panjang; pada tahap 2, dua pasang garis tegak lurus $\mathbf{l}_i'^T \begin{pmatrix} S & \mathbf{0} \\ \mathbf{0}^T & 0 \end{pmatrix} \mathbf{m}_i' = 0$ menentukan $S = \begin{pmatrix} s_{11} & s_{12} \\ s_{12} & s_{22} \end{pmatrix}$ (hingga skala) dan $K = \operatorname{chol}(S)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rektifikasi afin dan metrik dari sifat geometris foto:</p>
  <ul>
    <li>1. Temukan dua titik hilang $\mathbf{v}_1, \mathbf{v}_2$ dari dua pasang garis sejajar di dinding/lantai; hitung $\mathbf{l} = \mathbf{v}_1 \times \mathbf{v}_2$ dan normalkan sehingga $l_3 \neq 0$.</li>
    <li>2. Terapkan $H_A$ pada foto: sekarang seluruh garis sejajar menjadi sejajar di citra baru.</li>
    <li>3. Pilih dua pasang garis yang diketahui tegak lurus di dunia nyata (misal sudut ubin dan diagonal persegi bila bujur sangkar), selesaikan sistem linear $2\times 3$ untuk $(s_{11}, s_{12}, s_{22})$, dan terapkan $H_M = \text{diag}(K^{-1}, 1)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto miring lantai ubin dengan $\mathbf{v}_1 = [1000 : 0 : 1]^T$ dan $\mathbf{v}_2 = [0 : 500 : 1]^T$, garis hilangnya ialah $\mathbf{l} = [1000:0:1] \times [0:500:1] = [-500 : -1000 : 500000]^T \sim [-0{,}001 : -0{,}002 : 1]^T$. Matriks $H_A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -0{,}001 & -0{,}002 & 1 \end{pmatrix}$ langsung mengembalikan garis hilang ke $\ell_\infty$!</p>
  <ul>
    <li>Latihan 1: Verifikasi bahwa $H_A^{-T} [-0{,}001 : -0{,}002 : 1]^T = [0 : 0 : 1]^T$.</li>
    <li>Latihan 2: Mengapa dua pasang garis sejajar saja (hanya tahap 1) tidak cukup untuk mengembalikan sudut siku-siku pada ubin persegi?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada formulasi dua tahap standar; metode satu langkah langsung lewat $C_\infty^*$ ber-5 DOF disinggung sebagai catatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan dekomposisi $H = H_S H_A H_P$ (Bab 4.E) dan titik sirkular (Bab 5.E) ke dalam algoritma rektifikasi praktis.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dua pasang garis tegak lurus yang sejajar satu sama lain (seperti dua sudut pintu yang sama-sama horizontal–vertikal) untuk Tahap 2; kedua pasang garis memberi persamaan identik sehingga sistem $S$ kekurangan peringkat dan gagal mengunci rasio aspek.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.7 (Recovery of Affine and Metric Properties).</p>
  </details>

  <details>
  <summary><h3>D. Pemetaan piksel mundur (inverse warping) dan interpolasi citra</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan aspek implementasi perangkat lunak saat merender gambar hasil koreksi perspektif: mengapa pemetaan maju menghasilkan lubang piksel dan cara kerja pemetaan mundur + interpolasi bilinear.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan *forward mapping* dari *inverse mapping* dan menghitung nilai intensitas piksel hasil interpolasi bilinear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah *forward warping*: lubang kosong (*holes*) dan tumpang tindih piksel di kanvas tujuan</li>
    <li>Solusi *inverse warping*: untuk setiap piksel tujuan $(u, v)$, hitung titik asal $\mathbf{x}_{\text{src}} = H^{-1}\mathbf{u}$ di foto asli</li>
    <li>Interpolasi piksel: *nearest neighbor*, *bilinear* (4 tetangga), dan *bicubic* (16 tetangga)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam *inverse warping*, setiap piksel bilangan bulat $(u, v)$ pada citra hasil dipetakan mundur ke koordinat pecahan $(x, y) = \pi(H^{-1}[u, v, 1]^T)$ pada citra asal; nilai warna diperoleh dari interpolasi bilinear keempat piksel tetangga $\lfloor x \rfloor, \lceil x \rceil, \lfloor y \rfloor, \lceil y \rceil$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur merender gambar hasil rektifikasi bebas lubang:</p>
  <ul>
    <li>1. Tentukan kotak batas (*bounding box*) citra tujuan dengan memetakan 4 sudut citra sumber lewat $H$.</li>
    <li>2. Lakukan iterasi untuk setiap piksel $(u, v)$ di citra tujuan, lalu hitung $(x, y)$ melalui $H^{-1}[u, v, 1]^T$.</li>
    <li>3. Jika $(x, y)$ berada di dalam batas citra sumber, hitung intensitas dengan bobot bilinear $(1-\alpha)(1-\beta)I_{00} + \alpha(1-\beta)I_{10} + (1-\alpha)\beta I_{01} + \alpha\beta I_{11}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Titik tujuan $(u,v) = (300, 400)$ dipetakan mundur oleh $H^{-1}$ ke $(x, y) = (124{,}3,\; 210{,}7)$ pada foto asli ($\alpha = 0{,}3, \beta = 0{,}7$). Dengan nilai kecerahan 4 piksel sekitar $I(124,210)=100$, $I(125,210)=120$, $I(124,211)=140$, $I(125,211)=160$, interpolasi bilinear memberi $0{,}7(0{,}3)(100) + 0{,}3(0{,}3)(120) + 0{,}7(0{,}7)(140) + 0{,}3(0{,}7)(160) = 21 + 10{,}8 + 68{,}6 + 33{,}6 = 134{,}0$.</p>
  <ul>
    <li>Latihan 1: Hitung nilai interpolasi bilinear untuk $(x, y) = (10{,}5, 20{,}5)$ bila keempat piksel sekitarnya bernilai $80, 100, 120, 160$.</li>
    <li>Latihan 2: Mengapa merentangkan bagian gambar yang jauh dari kamera saat rektifikasi selalu menghasilkan gambar yang lebih buram dibanding bagian yang dekat kamera?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada teknik *warping* dan interpolasi 2D; *antialiasing* MIP-mapping lanjut berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tahap komputasi Subbab 15.B–15.C agar menghasilkan berkas citra yang layak pakai.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan *forward warping* ($H\mathbf{x}_{\text{src}}$) pada foto yang diperbesar sehingga menghasilkan pola garis hitam kosong (lubang piksel tak terisi) di seluruh citra hasil.</p>

  <p><strong>Sumber:</strong> Szeliski, Computer Vision: Algorithms and Applications, Bab 3; Hartley & Zisserman (2004), Bab 4.</p>
  </details>

  <details>
  <summary><h3>E. Batas koreksi perspektif dan kehilangan resolusi pada sudut ekstrem</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis batasan fisik koreksi perspektif: rasio kompresi piksel, batas bidang fokal, dan kapan koreksi penuh tidak lagi layak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir kehilangan ketajaman (*sampling density*) pada bagian jauh foto yang diluruskan serta memutuskan batas koreksi yang realistis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobian homografi sebagai ukuran kerapatan piksel lokal</li>
    <li>Penurunan resolusi efektif di bagian terjauh objek (teks di ujung meja menjadi pikselasi buram)</li>
    <li>Kompromi *partial perspective correction* pada fotografi arsitektur agar bangunan tidak tampak terlalu melebar di atas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pemetaan homografi $\mathbf{u} = H\mathbf{x}$, luas satu piksel gambar di daerah terjauh mewakili area fisik dunia nyata yang jauh lebih luas (Jacobian $\det J \propto Z^3$ untuk bidang miring), sehingga meluruskan sudut pandang ekstrem memaksa interpolasi memperbesar sedikit piksel menjadi ratusan piksel buram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengevaluasi kelayakan dan kompromi koreksi perspektif:</p>
  <ul>
    <li>1. Bandingkan lebar piksel tepi atas vs tepi bawah objek target di foto asli (misal lebar atas $200\text{ px}$ vs bawah $1000\text{ px}$, rasio $5:1$).</li>
    <li>2. Jika rasio melebihi $3:1$, koreksi penuh $100\%$ akan meregangkan bagian atas $\gt 3\times$ lipat (tampak buram/terpotong lebar); pertimbangkan koreksi parsial ($70\%–80\%$) atau potong tepi.</li>
    <li>3. Pastikan tidak ada bagian bidang yang memotong garis hilang $\mathbf{l}_\infty^{\text{img}}$ (titik pada $\mathbf{l}_\infty^{\text{img}}$ meledak ke tak hingga dan menghancurkan seluruh kanvas).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto gedung tinggi yang sangat mendongak sehingga lebar lantai puncak tinggal $150\text{ px}$ dibanding dasar $900\text{ px}$ (rasio $6:1$), meluruskan rusuk vertikal hingga $100\%$ tegak memaksa bagian puncak direntangkan $6\times$ ke samping, mengaburkan jendela atas sekaligus memotong sebagian besar bagian bawah foto agar pas dalam rasio bingkai.</p>
  <ul>
    <li>Latihan 1: Apa yang terjadi secara visual apabila Anda mencoba menjalankan `warpPerspective` pada seluruh foto pemandangan jalan raya hingga ke garis cakrawala?</li>
    <li>Latihan 2: Mengapa fotografer arsitektur profesional sering membiarkan sedikit konvergensi vertikal ($10\%–20\%$) dibanding meluruskan $100\%$ tegak sempurna?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 dan menjadi dasar evaluasi langsung bagi kajian kasus foto bangunan tinggi di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas proyeksi sentral (Bab 13.E) dengan kendala kualitas citra di dunia nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan rektifikasi pada daerah foto yang melewati garis cakrawala (misal bagian langit di atas bangunan datar); titik-titik di atas garis cakrawala terpetakan ke koordinat negatif terbalik dengan pembesaran tak terbatas.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Projektif pada desain panggung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penerapan geometri projektif dalam seni rupa panggung dan teater: ilusi kedalaman (*forced perspective* / Teatro Olimpico), *projection mapping* pada bidang miring, dan efek anamorfik di ruang pameran.</p>

  <details>
  <summary><h3>A. Ilusi kedalaman panggung teater (forced perspective)</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari teknik desain panggung sejak Renaisans (Andrea Palladio & Vincenzo Scamozzi di *Teatro Olimpico*, 1585) yang memampatkan koridor berpuluh meter ke dalam ruang panggung beberapa meter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penyusutan skala tinggi dan lantai menanjak (*raked stage*) agar panggung dangkal tampak berkedalaman jauh dari sudut pandang penonton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lantai panggung miring naik (*raked stage*) untuk menaikkan garis cakrawala efektif</li>
    <li>Penyusutan progresif tinggi bangunan panggung dari depan ke belakang ($H(z)$ menurun secara proyeksi sentral)</li>
    <li>Koridor konvergen (dinding tidak sejajar melainkan menyempit ke belakang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menempatkan mata penonton acuan di $(0, h_0, -d_0)$, sebuah koridor virtual sepanjang $Z_{\text{maya}}$ dapat dikompresi menjadi kedalaman fisik $z \in [0, L]$ di belakang bingkai proscenium dengan transformasi proyeksi 3D $(X', Y', Z')$ (transformasi elasi/homologi ruang) yang mempertahankan sinar penglihatan yang sama dari mata penonton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur merancang koridor panggung berperspektif paksa (*forced perspective*):</p>
  <ul>
    <li>1. Tetapkan posisi mata penonton utama sebagai pusat proyeksi $O$ dan tinggi proscenium depan sebagai skala $1:1$.</li>
    <li>2. Tetapkan panjang fisik maksimum panggung $L$ dan panjang ilusi yang diinginkan $L_{\text{maya}} \gt L$.</li>
    <li>3. Terapkan pemetaan projektif kedalaman $z = \frac{L \cdot Z_{\text{maya}}(d_0 + L)}{\dots}$ (homologi ruang yang menjaga bidang depan $z=0$ tetap dan mengirim $Z=\infty$ ke $z=L$ atau $L'$), lalu skalakan tinggi dan lebar dinding sebanding jarak dari $O$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panggung *Teatro Olimpico*, lorong jalan kota klasik sepanjang ilusi ratusan meter dipadatkan ke dalam ruang fisik hanya $\approx 12\text{ m}$ di belakang lengkung tengah: lantai koridor menanjak tajam ke atas dan bangunan di ujung lorong menyusut menjadi seukuran boneka ($\lt 1\text{ m}$), menciptakan ilusi kedalaman yang luar biasa dari kursi penonton.</p>
  <ul>
    <li>Latihan 1: Jika pengamat berada $10\text{ m}$ di depan panggung dan sebuah bangunan maya berada di jarak $30\text{ m}$ di belakang layar panggung (total $40\text{ m}$ dari mata) tetapi ingin dibangun secara fisik pada jarak hanya $4\text{ m}$ di belakang layar (total $14\text{ m}$ dari mata), berapakah faktor skala ukuran fisik bangunan itu ($14/40 = 0{,}35\times$)?</li>
    <li>Latihan 2: Mengapa aktor dilarang berjalan masuk ke bagian belakang lorong *forced perspective* tersebut?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada geometri ruang panggung teater tanpa membahas pencahayaan teater atau akustik.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan proyeksi sentral 3D (Bab 13) dan anamorfosis (Bab 11.D) ke dalam arsitektur pertunjukan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kemiringan dinding dan lantai secara terpisah tanpa menjaga konsistensi satu titik pusat proyeksi $O$, sehingga sudut atap dan dasar bangunan mengarah ke garis cakrawala yang berbeda.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Coxeter (2003), Bab 1.</p>
  </details>

  <details>
  <summary><h3>B. Kalibrasi proyektor (projection mapping) pada bidang miring</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana proyektor digital memproyeksikan konten visual ke dinding miring, fasad gedung, atau panggung tak tegak lurus menggunakan invers matriks homografi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan proyektor sebagai 'kamera terbalik' dan menghitung homografi pra-distorsi (*pre-warping*) agar gambar jatuh tepat pada permukaan target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dualitas kamera–proyektor: proyektor adalah kamera lubang jarum yang memancarkan cahaya keluar</li>
    <li>Empat titik sudut bidang target di dunia nyata yang bersesuaian dengan empat sudut piksel proyektor</li>
    <li>Rumus pra-distorsi konten: $I_{\text{proyektor}} = \text{warp}(I_{\text{konten}}, H^{-1})$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika posisi empat sudut layar fisik di panggung dalam piksel proyektor diketahui melalui pengukuran atau kamera umpan balik (membentuk homografi $H$ dari konten datar ke piksel proyektor), maka merender konten melalui $H$ sebelum dipancarkan otomatis meniadakan distorsi perspektif proyeksi miring.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur kalibrasi 4-titik *projection mapping* pada panggung datar/miring:</p>
  <ul>
    <li>1. Pancarkan pola uji (misal kisi putih) dari proyektor ke dinding panggung miring.</li>
    <li>2. Geser empat sudut piksel uji $(u_i, v_i)$ di perangkat lunak hingga tepat menempel pada keempat sudut fisik panel panggung.</li>
    <li>3. Hitung homografi $H$ dari sudut kanvas konten $(0,0), (W,0), (W,H), (0,H)$ ke $(u_i, v_i)$, lalu terapkan $H$ pada seluruh bingkai video pertunjukan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyektor diletakkan di balkon atas menyinari layar persegi $4\text{ m} \times 3\text{ m}$ di panggung bawah dari sudut miring. Tanpa koreksi, persegi panjang tampak melebar di bagian bawah (*keystoning*). Dengan memetakan empat sudut layar ke koordinat piksel proyektor dan menerapkan $H$ (*pre-warping*), gambar video yang terpancar jatuh sejajar dan proporsional persis di dalam bingkai $4\text{ m} \times 3\text{ m}$.</p>
  <ul>
    <li>Latihan 1: Jelaskan mengapa koreksi *keystone* pada menu proyektor kantor sebenarnya adalah penerapan satu matriks homografi $H$ secara internal sebelum chip DLP/LCD menampilkan gambar.</li>
    <li>Latihan 2: Apa perbedaan efek *keystoning* jika proyektor digerakkan ke kiri–kanan dibanding jika lensa proyektor dilengkapi fitur *lens shift* optik?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada *projection mapping* pada permukaan planar atau sekumpulan bidang datar; pemetaan pada permukaan melengkung/patung 3D membutuhkan kalibrasi 3D penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Membalik arah proses rektifikasi foto Bab 15 dari analisis citra menjadi sintesis proyeksi panggung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan sebagian besar piksel aktif proyektor dengan terlalu banyak melakukan *digital keystoning* pada sudut ekstrem, sehingga gambar di sisi yang dikecilkan kehilangan kecerahan dan ketajaman piksel.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 8; Bimber & Raskar, Spatial Augmented Reality.</p>
  </details>

  <details>
  <summary><h3>C. Desain backdrop perspektif dan penyelarasan cakrawala penonton</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan cara menyelaraskan gambar perspektif pada latar belakang panggung (*backdrop*) dengan sudut pandang mayoritas penonton di auditorium.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ketinggian garis cakrawala pada lukisan latar panggung berdasarkan elevasi rata-rata kursi penonton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah beragamnya posisi mata penonton (baris depan vs balkon)</li>
    <li>Penentuan garis cakrawala kompromi pada ketinggian mata penonton baris tengah/utama</li>
    <li>Penyelarasan sambungan antara properti 3D di panggung depan dan lukisan 2D di *backdrop*</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar benda 3D di panggung depan tampak menyatu mulus ke dalam lukisan 2D *backdrop*, garis cakrawala pada *backdrop* harus dipasang tepat pada ketinggian mata penonton acuan, sementara garis lantai lukisan diteruskan sejajar sinar dari penonton acuan menuju titik hilang yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyelaraskan panggung 3D dengan lukisan *backdrop* 2D:</p>
  <ul>
    <li>1. Tentukan ketinggian mata penonton acuan (misal $h_{\text{penonton}} = 1{,}4\text{ m}$ di atas lantai panggung pada baris tengah).</li>
    <li>2. Tandai Garis Cakrawala pada *backdrop* tepat setinggi $1{,}4\text{ m}$ (atau disesuaikan kemiringan lantai panggung).</li>
    <li>3. Lanjutkan garis tepi bangunan atau jalan dari properti panggung 3D langsung menembus *backdrop* menuju titik hilang pada garis cakrawala tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada panggung setinggi $1\text{ m}$ dari lantai auditorium dengan penonton baris tengah bermata setinggi $1{,}2\text{ m}$ di atas lantai auditorium, ketinggian mata acuan hanya $0{,}2\text{ m}$ di atas lantai panggung—membuat garis cakrawala *backdrop* harus digambar sangat rendah ($0{,}2\text{ m}$ di atas lantai panggung) agar bangunan lukisan menjulang realistis di belakang aktor!</p>
  <ul>
    <li>Latihan 1: Bagaimana efek visualnya bagi penonton di balkon atas apabila garis cakrawala *backdrop* dipasang serendah $0{,}2\text{ m}$ dari lantai panggung? (lantai lukisan tampak miring ke atas).</li>
    <li>Latihan 2: Mengapa teater modern lebih suka memakai layar LED datar berperspektif dinamis atau properti minimal dibanding *backdrop* jalan panjang?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tata letak geometris *backdrop* statis terhadap titik pandang auditorium.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan konsep garis cakrawala Alberti (Bab 11.A) dan titik hilang (Bab 12) ke dalam ruang teater nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar garis cakrawala pada *backdrop* di ketinggian tengah layar ($2{,}5\text{ m}$ di atas panggung) tanpa memperhitungkan posisi kursi penonton yang lebih rendah, sehingga panggung tampak seolah dilihat dari udara.</p>

  <p><strong>Sumber:</strong> Alberti (1435/2011); Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Ruang anamorfik dan instalasi interaktif berbasis homografi</h3></summary>

  <p><strong>Catatan:</strong> Mempelajari penggunaan geometri projektif untuk menciptakan ilusi ruang 3D di sudut pameran, museum, atau papan iklan LED lengkung (*naked-eye 3D billboard*).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan prinsip proyeksi dua-bidang di balik papan reklame *anamorphic 3D* di sudut gedung dan merancang titik pandang optimalnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip *forced perspective* pada layar sudut (dua bidang tegak lurus L-shape)</li>
    <li>Tahap 1: render adegan 3D maya dari satu titik kamera acuan $O_{\text{sweet spot}}$</li>
    <li>Tahap 2: proyeksikan ulang tekstur hasil render ke dua dinding fisik layar menggunakan homografi masing-masing bidang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada instalasi *naked-eye 3D* di sudut gedung, objek 3D maya di-render dari titik pandang jalan $O_{\text{jalan}}$, lalu hasil render tersebut diproyeksikan ke permukaan layar kiri dan kanan menggunakan dua homografi bidang datar $H_{\text{kiri}}, H_{\text{kanan}}$ sehingga dari $O_{\text{jalan}}$ mata tidak melihat sudut patahan layar fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur matematis memproduksi konten *anamorphic 3D* pada sudut layar:</p>
  <ul>
    <li>1. Bangun model 3D fisik layar (misal dua bidang bertemu pada sudut $90^\circ$ atau lengkung silinder) dalam perangkat lunak 3D.</li>
    <li>2. Tempatkan kamera maya tepat pada koordinat relatif titik pandang terbaik di jalan ($O_{\text{sweet spot}}$) dan render adegan 3D penuh (termasuk bingkai kotak maya di dalam layar).</li>
    <li>3. Panggang (*bake/project*) citra kamera itu kembali ke UV-map kedua sisi layar fisik untuk ditampilkan di LED.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada papan LED sudut gedung setinggi $10\text{ m}$ yang dilihat dari seberang persimpangan ($40\text{ m}$ di depan sudut), garis vertikal sudut gedung menjadi sumbu lipat dua bidang datar. Dengan membuat garis tepi 'kotak dalam' di animasi berkonvergensi menuju dua titik hilang terpisah yang sejajar dengan sisi kiri dan kanan gedung, objek animasi yang melampaui tepi kotak maya tampak 'keluar' dari sudut bangunan saat dilihat dari persimpangan.</p>
  <ul>
    <li>Latihan 1: Mengapa ilusi *naked-eye 3D* pada papan LED sudut hanya bekerja meyakinkan dari satu sektor sudut pandang di seberang jalan dan tampak patah jika dilihat tepat dari bawah sudut gedung?</li>
    <li>Latihan 2: Apa peran bingkai tepi maya (*virtual frame*) dalam memperkuat ilusi kedalaman anamorfik ini?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada prinsip dua-tahap proyeksi homografi layar sudut tanpa membahas detail shader GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan anamorfosis Bab 11.D dengan *projection mapping* Subbab 16.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira papan LED sudut gedung menggunakan layar holografik atau kacamata polarisasi; seluruh efek 3D tersebut murni berasal dari pemetaan proyeksi perspektif dua bidang yang dikalibrasi ke satu titik pandang.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 13.</p>
  </details>

  <details>
  <summary><h3>E. Simetri panggung dan penggunaan cermin dalam memperluas ruang</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis secara projektif bagaimana cermin datar besar di panggung atau ruangan menggandakan ruang secara isometrik dan menjaga kontinuitas garis ke titik hilang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi titik hilang bayangan cermin dan memanfaatkannya dalam tata letak visual panggung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencerminan 3D di ruang projektif: refleksi terhadap bidang cermin $\Pi_c$ sebagai homologi involutif</li>
    <li>Bagaimana garis lurus yang mengenai cermin memantul seolah menuju titik hilang baru hasil refleksi</li>
    <li>Kombinasi *forced perspective* dengan cermin miring untuk efek kedalaman ganda</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah cermin datar pada bidang $\Pi_c$ memetakan setiap titik dunia $\mathbf{X}$ ke bayangan maya $\mathbf{X}'$ melalui transformasi refleksi bidang ($H_{\text{cermin}}^2 = I$); oleh karena itu, dari sudut pandang penonton, ruang di dalam cermin tunduk pada aturan titik hilang yang persis sama dengan ruang nyata yang dicerminkan terhadap $\Pi_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah memprediksi garis perspektif di dalam cermin panggung:</p>
  <ul>
    <li>1. Tentukan posisi bidang cermin $\Pi_c$ dan refleksikan titik hilang asli $\mathbf{v}$ terhadap $\Pi_c$ di ruang 3D menjadi $\mathbf{v}'$.</li>
    <li>2. Apabila cermin berdiri tegak lurus lantai, titik hilang horizontal tetap jatuh pada **garis cakrawala yang sama**.</li>
    <li>3. Apabila cermin dimiringkan $45^\circ$ ke depan/belakang, garis lantai horizontal berubah menjadi garis vertikal maya di dalam cermin (efek *Pepper's Ghost* atau ilusi ruangan berputar).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cermin datar tegak diletakkan di belakang panggung yang memotong lorong panggung pada sudut $45^\circ$. Garis lantai yang semula menuju titik hilang utama $C$ di depan penonton berbelok $90^\circ$ di dalam cermin, mengarah ke titik hilang samping pada garis cakrawala yang sama — membelokkan lorong panggung seolah berlanjut ke koridor samping tanpa memakan ruang panggung fisik!</p>
  <ul>
    <li>Latihan 1: Jika sebuah cermin lantai dipasang horizontal di atas panggung dengan sudut $45^\circ$ menghadap penonton (seperti trik teater klasik), ke mana garis vertikal aktor terproyeksi di dalam cermin?</li>
    <li>Latihan 2: Mengapa refleksi terhadap sebuah bidang di $\mathbb{RP}^3$ adalah contoh alami transformasi projektif involutif ($M^2 = I$)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada cermin datar di tata panggung tanpa membahas cermin lengkung parabolik atau anamorfosis silindris.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 tentang aplikasi desain panggung sebelum masuk ke kajian kasus foto bangunan tinggi di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang cermin datar di panggung tanpa menyembunyikan bingkai tepinya secara tepat atau tanpa menghitung sudut pantul penonton, sehingga penonton justru melihat pantulan lampu panggung atau kursi penonton lain.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 5; Richter-Gebert (2011), Bab 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian kasus foto bangunan tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan teori titik hilang vertikal, homografi 4-titik, rektifikasi dua-tahap, rasio silang metrologi, dan evaluasi resolusi ke dalam kajian kasus foto fasad bangunan tinggi.</p>

  <details>
  <summary><h3>A. Audit foto awal: Deteksi tiga titik hilang dan sudut mendongak kamera</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis sebuah foto bangunan tinggi yang diambil dari trotoar jalan dengan kamera mendongak, menentukan ketiga titik hilangnya, dan menaksir sudut kemiringan (*pitch*) kamera.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak titik hilang vertikal $\mathbf{v}_z$ dan dua titik hilang horizontal $\mathbf{v}_x, \mathbf{v}_y$ dari foto gedung serta menghitung sudut dongak kamera.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan $\mathbf{v}_z$ dari konvergensi kolom vertikal kiri dan kanan gedung</li>
    <li>Penentuan $\mathbf{v}_x, \mathbf{v}_y$ dan garis cakrawala $\mathbf{l}_h = \mathbf{v}_x \times \mathbf{v}_y$</li>
    <li>Estimasi sudut dongak kamera $\alpha = \arctan(f / d(P_0, \mathbf{l}_h))$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada foto gedung simetris berukuran $W \times H$ piksel dengan titik utama $P_0 = (W/2, H/2)$ dan jarak titik hilang vertikal $y_v$ di atas $P_0$ serta garis cakrawala $y_h$ di bawah $P_0$, ortogonalitas sumbu vertikal dan bidang lantai menjamin $f^2 = |y_v - y_0| \cdot |y_0 - y_h|$, dan sudut dongak kamera memenuhi $\tan\alpha = \frac{y_0 - y_h}{f}$ (pada koordinat sumbu $y$ ke atas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit awal foto gedung sebelum koreksi:</p>
  <ul>
    <li>1. Tandai minimal 2 pasang garis vertikal gedung (tepi kiri dan kanan) lalu cari titik potongnya $\mathbf{v}_z$ (biasanya jauh di atas bingkai foto).</li>
    <li>2. Tandai garis horizontal atap dan jendela di dua sisi dinding untuk menemukan $\mathbf{v}_x, \mathbf{v}_y$ dan garis cakrawala $\mathbf{l}_h$.</li>
    <li>3. Hitung $f$ dan sudut dongak $\alpha$ untuk mengetahui seberapa ekstrem perspektif yang harus dikoreksi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Foto gedung beresolusi $3000 \times 4000$ ($P_0 = (1500, 2000)$ dalam koordinat $y$ ke atas) memiliki garis cakrawala mendatar di $y_h = 400$ (berjarak $1600\text{ px}$ di bawah pusat) dan titik hilang vertikal $\mathbf{v}_z$ di $y_v = 6000$ ($4000\text{ px}$ di atas pusat). Maka $f = \sqrt{4000 \times 1600} = \sqrt{6{,}4\times 10^6} \approx 2530\text{ px}$, dan sudut dongak kamera $\alpha = \arctan(1600/2530) \approx 32{,}3^\circ$!</p>
  <ul>
    <li>Latihan 1: Pada foto yang sama, hitung rasio lebar gedung di lantai paling atas dibanding lantai dasar jika jarak antar garis jendela tetap.</li>
    <li>Latihan 2: Mengapa posisi garis cakrawala jatuh di $y_h = 400$ (bagian bawah foto) alih-alih di tengah bingkai saat kamera mendongak $32{,}3^\circ$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis geometris foto mentah sebelum melakukan transformasi rektifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Teorema Orthocenter dan kalibrasi titik hilang dari Bab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik hilang vertikal berada tepat di tepi atas gambar; pada sudut dongak sedang ($\sim 30^\circ$), titik hilang vertikal hampir selalu jatuh jauh di luar bingkai atas foto.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Criminisi, Reid, & Zisserman (2000).</p>
  </details>

  <details>
  <summary><h3>B. Meluruskan garis vertikal saja (koreksi keystone vertikal)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan homografi parsial yang hanya mengembalikan titik hilang vertikal $\mathbf{v}_z$ ke tak hingga $[0:1:0]$ sambil membiarkan perspektif horizontal tampak alami.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun homografi koreksi vertikal murni (seperti cara kerja *tilt-shift lens* atau fitur *Vertical Upright*) tanpa merusak tampak dua dinding sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa meluruskan $\mathbf{v}_z \to [0:1:0]$ tidak mengubah kesejajaran garis vertikal antar dua sisi dinding</li>
    <li>Matriks homografi koreksi vertikal dari rotasi kamera virtual sebesar $-\alpha$ di sekitar sumbu $X$: $H_V = K R_x(-\alpha) K^{-1}$</li>
    <li>Perbandingan dengan meluruskan satu fasad penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memutar kamera secara virtual ke bawah sebesar sudut dongak $\alpha$ agar bidang sensor kembali vertikal sejajar dinding gedung, homografi $H_V = K R_x(-\alpha) K^{-1}$ memetakan $\mathbf{v}_z$ tepat ke $[0:1:0]^T$, membuat seluruh rusuk vertikal menjadi sejajar sempurna tanpa harus memilih satu fasad saja!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi vertikal murni berbasis kalibrasi $K$ dan $\alpha$:</p>
  <ul>
    <li>1. Ambil estimasi $K$ (dari $f, P_0$) dan sudut dongak $\alpha$ dari Subbab 17.A.</li>
    <li>2. Bentuk matriks rotasi 3D di sekitar sumbu $X$ sebesar $-\alpha$: $R_x(-\alpha) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\alpha & \sin\alpha \\ 0 & -\sin\alpha & \cos\alpha \end{pmatrix}$ (sesuaikan tanda sumbu $y$).</li>
    <li>3. Hitung $H_V = K R_x(-\alpha) K^{-1}$ dan lakukan *inverse warping* pada foto.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto Subbab 17.A ($f = 2530\text{ px}, \alpha = 32{,}3^\circ$), memutar sensor secara virtual kembali horizontal ($\alpha \to 0^\circ$) lewat $H_V = K R_x(-32{,}3^\circ) K^{-1}$ langsung meluruskan semua kolom vertikal di kedua sisi sudut gedung sekaligus, sementara garis-garis horizontal di kedua dinding tetap berkonvergensi alami ke $\mathbf{v}_x$ dan $\mathbf{v}_y$ pada garis cakrawala!</p>
  <ul>
    <li>Latihan 1: Buktikan secara aljabar bahwa $H_V$ memetakan titik hilang vertikal $\mathbf{v}_z = K(0, \cos\alpha, \sin\alpha)^T$ menjadi $[0 : 1 : 0]^T$ (atau $[0 : -1 : 0]^T$) dengan koordinat ketiga tepat nol.</li>
    <li>Latihan 2: Mengapa koreksi vertikal murni $H_V$ sangat disukai fotografer arsitektur dibanding rektifikasi fasad penuh saat memotret sudut gedung 3D?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada pelurusan vertikal global ($H_V$); rektifikasi tegak lurus satu dinding penuh dibahas di Subbab 17.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan homografi rotasi kamera murni (Bab 13.C) dengan praktik penyuntingan foto arsitektur.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan regangan trapesium sederhana (menggeser dua sudut atas keluar secara simetris) saat kamera ternyata miring sedikit ke samping (*roll*) atau tidak tepat menghadap tengah gedung; metode $H_V = K R_x(-\alpha) K^{-1}$ atau pencocokan garis kiri–kanan menangani asimetri dengan tepat.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 8.</p>
  </details>

  <details>
  <summary><h3>C. Rektifikasi penuh satu fasad bangunan untuk pengukuran denah</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan koreksi perspektif penuh terhadap satu sisi fasad bangunan yang rata menggunakan empat titik sudut jendela/fasad serta metode dua-tahap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memproduksi citra ortorektifikasi satu fasad gedung dan menggunakannya untuk mengukur rasio lebar–tinggi elemen arsitektural secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan satu bidang fasad datar (mengabaikan bagian atap menjorok atau gedung belakang)</li>
    <li>Penghitungan homografi fasad dari 4 sudut diketahui atau dari garis hilang $\mathbf{l}_h$ + rasio lebar-tinggi satu jendela acuan</li>
    <li>Verifikasi kesejajaran dan kesamaan ukuran jendela-jendela identik di seluruh tingkat lantai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu dinding fasad datar yang memuat dua arah ortogonal (vertikal dan horizontal dinding $X$), menentukan garis hilang fasad $\mathbf{l}_{\text{fasad}} = \mathbf{v}_z \times \mathbf{v}_x$ dan mengkalibrasi rasio aspek dari satu unit jendela atau jarak lantai sudah cukup untuk memulihkan tampak datar metrik seluruh fasad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah rektifikasi metrik satu fasad gedung:</p>
  <ul>
    <li>1. Pilih 4 sudut persegi panjang pada satu bingkai struktur fasad (misal dari lantai 2 hingga lantai 10, menghindari trotoar yang terhalang pohon).</li>
    <li>2. Jika rasio tinggi-lebar fisik area tersebut diketahui, langsung gunakan DLT 4-titik; bila tidak diketahui, jalankan Tahap 1 ($H_A$ memakai $\mathbf{v}_z \times \mathbf{v}_x$) lalu sesuaikan skala sumbu $x$ atau $y$ agar satu unit jendela sesuai rasio aslinya.</li>
    <li>3. Render dengan *inverse warping* bilinear dan ukur kesamaan tinggi tiap lantai di gambar hasil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah rektifikasi penuh pada salah satu fasad gedung 10 lantai, jarak piksel vertikal antara kusen lantai 1–2 ($112\text{ px}$), lantai 5–6 ($111{,}8\text{ px}$), dan lantai 9–10 ($112{,}2\text{ px}$) menjadi seragam dalam batas galat klik $\pm 0{,}5\text{ px}$, padahal di foto asli jarak lantai 9–10 hanya $68\text{ px}$!</p>
  <ul>
    <li>Latihan 1: Bagaimana cara mengetahui apakah sebuah balkon pada fasad tersebut menonjol keluar dari bidang dinding utama setelah foto direktifikasi? (perhatikan paralaks tepi balkon terhadap bidang dinding).</li>
    <li>Latihan 2: Mengapa mengukur rasio jendela setelah rektifikasi penuh jauh lebih praktis daripada menghitung rasio silang terpisah untuk tiap baris jendela?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada satu bidang fasad datar; pemodelan 3D multi-fasad dibahas secara terpisah di photogrammetry.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 15.B–15.C ke dalam studi kasus arsitektur nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 4 titik sudut dari bagian gedung yang tidak sebidang (misal dua titik di dinding utama dan dua titik di kanopi depan); ketidaksebidangan menggeser skala dan merusak keseragaman tinggi lantai.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi tinggi gedung dengan rasio silang tanpa rektifikasi penuh</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan hasil pengukuran tinggi gedung langsung dari foto asli menggunakan metode rasio silang (Bab 10.D) dengan hasil pengukuran pada gambar terektifikasi (Subbab 17.C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tinggi total gedung berbekal satu acuan tinggi pintu/lantai dasar langsung di foto mentah serta mencocokkannya dengan hasil rektifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran langsung pada satu rusuk vertikal foto: alas $B$, puncak pintu/lantai-1 $M$, puncak gedung $T$, dan titik hilang $\mathbf{v}_z$</li>
    <li>Perhitungan galat relatif antara dua metode independen</li>
    <li>Analisis sensitivitas: mengapa kesalahan $\pm 2\text{ px}$ pada posisi $M$ yang kecil berdampak lebih besar daripada di $T$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode rasio silang $(B, \mathbf{v}_z; M, T)_{\text{foto}} = \frac{H_M}{H_T}$ dan metode rektifikasi 4-titik wajib menghasilkan nilai $H_T$ yang konsisten, karena keduanya bersumber dari invariansi projektif yang sama; selisih kecil hanya muncul dari ketidakpastian sub-piksel saat menandai titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji silang metrologi gedung:</p>
  <ul>
    <li>1. Hitung $H_T$ langsung dari foto asli memakai koordinat piksel sepanjang satu rusuk vertikal dan posisi $\mathbf{v}_z$.</li>
    <li>2. Ukur $H_T$ kedua kalinya dari rasio piksel tinggi gedung terhadap acuan $H_M$ pada citra hasil rektifikasi penuh (Subbab 17.C).</li>
    <li>3. Bandingkan kedua nilai; bila selisih $\gt 2\%$, periksa kembali apakah $\mathbf{v}_z$ atau titik alas $B$ meleset dari rusuk yang sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gedung 10 lantai dengan tinggi acuan lantai 1 hingga 2 terukur $H_M = 4{,}0\text{ m}$ ($BM = 95\text{ px}$), puncak gedung $BT = 620\text{ px}$, dan $\mathbf{v}_z$ di $2200\text{ px}$ sepanjang rusuk yang sama. Rasio silang $(0, 2200; 95, 620) = \frac{(-95)(1580)}{(2105)(-620)} \approx 0{,}1150$, memberi $H_T = 4{,}0 / 0{,}1150 \approx 34{,}8\text{ m}$. Pengukuran ulang pada foto terektifikasi memberi rasio $696\text{ px} / 80\text{ px} \times 4{,}0 = 34{,}8\text{ m}$ — cocok persis!</p>
  <ul>
    <li>Latihan 1: Hitung perubahan hasil $H_T$ pada contoh di atas apabila posisi $M$ bergeser $2\text{ px}$ ($BM = 93\text{ px}$ vs $97\text{ px}$) dan simpulkan pentingnya memakai objek acuan yang cukup tinggi.</li>
    <li>Latihan 2: Mengapa metode rasio silang tetap dapat dipakai meskipun gedung yang difoto hanya terlihat satu rusuk sudutnya (asalkan $\mathbf{v}_z$ diketahui dari bangunan lain yang vertikal)?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perbandingan dua metode pengukuran di satu foto yang sama tanpa triangulasi stereo dua kamera.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji konsistensi internal antara Bab 10.D (rasio silang) dan Bab 15 (homografi).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur $B, M, T$ pada rusuk kiri gedung lalu memasukkan jarak ke $\mathbf{v}_z$ secara vertikal murni alih-alih di sepanjang garis miring yang menghubungkan $B$ ke $\mathbf{v}_z$.</p>

  <p><strong>Sumber:</strong> Criminisi, Reid, & Zisserman (2000), Single View Metrology, IJCV 40(2); Hartley & Zisserman (2004), Bab 8.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi kualitas hasil: Cropping, rasio aspek, dan ketajaman piksel</h3></summary>

  <p><strong>Catatan:</strong> Melakukan audit mutu akhir terhadap foto gedung yang telah dikoreksi perspektif: pemangkasan tepi hitam (*black borders*), penyesuaian rasio aspek, dan penilaian ketajaman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kualitas visual dan geometris foto hasil rektifikasi serta memutuskan kompromi optimal antara kelurusan sempurna dan resolusi gambar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemangkasan area kosong (*valid-region cropping*) setelah pemetaan trapesium terbalik</li>
    <li>Menghitung kehilangan luas bidang pandang akibat koreksi sudut ekstrem</li>
    <li>Evaluasi ketajaman lantai atas vs lantai dasar (faktor peregangan piksel)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi perspektif pada foto mendongak meregangkan bagian atas citra ke samping (memerlukan *cropping* sisi bawah yang menyempit atau menyisakan tepi hitam); semakin besar sudut dongak $\alpha$, semakin kecil persentase piksel asli yang bertahan di dalam persegi panjang terpotong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit akhir foto bangunan hasil rektifikasi:</p>
  <ul>
    <li>1. Tentukan persegi panjang terbesar di dalam daerah citra sah (*inscribed rectangle*) bebas tepi hitam.</li>
    <li>2. Hitung rasio peregangan horizontal maksimum di bagian puncak gedung: $\text{stretch} = \frac{W_{\text{baru}}}{W_{\text{puncak asli}}}$.</li>
    <li>3. Dokumentasikan kompromi yang dipilih (koreksi vertikal penuh vs parsial $80\%$) beserta sudut pandang yang tersisa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada foto gedung dengan rasio lebar puncak terhadap dasar $1 : 2{,}5$, koreksi penuh menghasilkan tepi bawah menyempit menjadi $40\%$ lebar kanvas atas sehingga memotong $60\%$ area trotoar samping jika dipangkas menjadi persegi panjang penuh, namun mempertahankan puncak gedung tanpa terpotong dengan peregangan horizontal $2{,}5\times$ yang masih cukup tajam untuk tampilan layar.</p>
  <ul>
    <li>Latihan 1: Jika sebuah foto beresolusi $4000 \times 3000$ menyisakan persegi panjang sah berukuran $1800 \times 2700$ setelah *cropping*, berapa persen total piksel kanvas yang terpotong?</li>
    <li>Latihan 2: Mengapa fotografer disarankan mundur lebih jauh (memakai lensa sedikit lebih tele) sebelum memotret bila berencana melakukan koreksi perspektif di komputer?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 tentang studi kasus foto gedung sebelum memasuki proyek mini akhir di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan semua teknik Bab 12, 14, 15, dan 17 ke dalam satu alur kerja profesional.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbesar foto lalu melakukan *upscaling* setelah *cropping* tanpa menyadari bahwa informasi detail di lantai puncak memang hilang sejak pemotretan karena keterbatasan resolusi sensor.</p>

  <p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4 & 8.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek mini gambar perspektif</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini memandu pembaca merancang, menghitung, menggambar, dan mengaudit satu proyek mini gambar perspektif terpadu (perspektif dua titik hilang atau adegan koridor 3D berbasis konstruksi projektif murni).</p>

  <details>
  <summary><h3>A. Perencanaan adegan, pemilihan sistem titik hilang, dan spesifikasi kanvas</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan objek adegan (misal deretan bangunan sudut jalan, ubin berpola, dan tiang berjarak seragam), ukuran kanvas, serta parameter mata pengamat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun spesifikasi proyek gambar perspektif dengan posisi Garis Cakrawala, jarak pandang $d$, dan lokasi titik hilang yang bebas distorsi tepi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan sistem: Perspektif 2 titik hilang untuk adegan sudut jalan atau 1 titik hilang untuk interior/lorong</li>
    <li>Penentuan kanvas ($W \times H$), ketinggian Garis Cakrawala, Titik Utama $P_0$, dan jarak pandang $d \ge W$</li>
    <li>Daftar objek terukur: lantai ubin, minimal dua massa bangunan, dan satu deret objek berulang (tiang/jendela)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi proyek dianggap valid secara geometris apabila sudut pandang penuh $\text{FOV} = 2\arctan(W/(2d)) \le 60^\circ$ ($d \ge 0{,}866\,W$) dan bila memakai dua titik hilang ortogonal $V_1, V_2$ di cakrawala, jarak keduanya memenuhi $(V_1 - P_0)\cdot(V_2 - P_0) = -d^2$ (sudut $90^\circ$ dari mata!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyusun spesifikasi proyek gambar perspektif:</p>
  <ul>
    <li>1. Tetapkan dimensi kanvas (misal $40\text{ cm} \times 30\text{ cm}$ atau $1600 \times 1200\text{ px}$) dan titik utama $P_0$ pada Garis Cakrawala.</li>
    <li>2. Pilih jarak pandang $d$ (misal $d = 1{,}2\,W$) dan sudut putar bangunan $\theta$ (misal $30^\circ$ dan $60^\circ$), lalu hitung lokasi eksak $V_1 = x_0 - d\tan\theta$ dan $V_2 = x_0 + d\cot\theta$.</li>
    <li>3. Pastikan kedua titik hilang berada di posisi nyaman (boleh di luar tepi kanvas melalui ekstensi mistar atau metode Desargues Bab 8.E).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kanvas $W = 40\text{ cm}, H = 30\text{ cm}$ dengan $P_0 = (20, 12)\text{ cm}$ dan jarak pandang $d = 45\text{ cm}$ ($	ext{FOV} \approx 47{,}9^\circ \le 60^\circ$): bangunan diputar $\theta = 35^\circ$. Posisi titik hilang kiri $V_1 = 20 - 45\tan 35^\circ \approx -11{,}51\text{ cm}$ (di luar kiri kertas!) dan titik hilang kanan $V_2 = 20 + 45\cot 35^\circ \approx +84{,}27\text{ cm}$ (jauh di luar kanan kertas). Cek ortogonalitas: $(-31{,}51)(+64{,}27) = -2025 = -45^2$!</p>
  <ul>
    <li>Latihan 1: Hitung posisi $V_1$ dan $V_2$ untuk $\theta = 45^\circ$ pada kanvas yang sama ($P_0 = 20\text{ cm}, d = 45\text{ cm}$) dan verifikasi simetrinya.</li>
    <li>Latihan 2: Bagaimana cara praktis menarik sinar menuju $V_2 = +84{,}27\text{ cm}$ di atas kertas selebar $40\text{ cm}$ tanpa menempelkan kertas tambahan? (petunjuk: konstruksi Desargues Bab 8.E atau kalkulasi kemiringan koordinat).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perencanaan spesifikasi geometris proyek sebelum memulai penggambaran.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan teori Bab 11–12 ke dalam rancangan proyek terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan $V_1$ dan $V_2$ sembarangan tepat di tepi kertas ($x=0$ dan $x=40$) tanpa mengecek nilai $d = \sqrt{|V_1-P_0||V_2-P_0|}$, yang diam-diam memaksa sudut pandang $\gt 90^\circ$ dan merusak proporsi gedung.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Alberti (1435/2011).</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi kisi lantai dan penempatan massa bangunan</h3></summary>

  <p><strong>Catatan:</strong> Melaksanakan konstruksi kisi lantai perspektif (*measuring points* atau *Costruzione Legittima*) serta mendirikan blok massa bangunan di atas denah lantai tersebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kisi lantai terukur pada perspektif 1 atau 2 titik hilang dan mengangkat bidang-bidang vertikal gedung dari tapak denahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan *Measuring Points* ($M_1, M_2$) pada perspektif 2 titik hilang untuk mengukur panjang nyata di sepanjang rusuk miring</li>
    <li>Rumus posisi titik ukur: $M_1$ berjarak $d(V_1, O)$ dari $V_1$ sepanjang garis cakrawala</li>
    <li>Pengangkatan garis vertikal dari simpul tapak lantai dan penentuan tinggi bangunan lewat garis acuan tinggi depan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perspektif 2 titik hilang dengan $V_1, V_2$ di garis cakrawala dan mata $O$ berjarak $d$, jarak dari $O$ ke $V_1$ adalah $R_1 = \sqrt{d^2 + (V_1 - P_0)^2}$; menempatkan Titik Ukur $M_1$ di garis cakrawala sejauh $R_1$ dari $V_1$ (ke arah $V_2$) memetakan skala garis ukur mendatar langsung ke garis rusuk miring menuju $V_1$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar tapak dan massa gedung memakai Titik Ukur ($M_1, M_2$):</p>
  <ul>
    <li>1. Gambar garis ukur mendatar (*ground line*) melalui sudut paling depan gedung $A_0$ di lantai.</li>
    <li>2. Tandai panjang nyata dinding kiri (misal $8\text{ cm}$) ke kiri $A_0$ di garis ukur, lalu tarik garis dari tanda itu ke $M_1$; perpotongannya dengan rusuk lantai menuju $V_1$ memberi sudut belakang kiri gedung secara eksak!</li>
    <li>3. Ulangi ke kanan memakai $M_2$ untuk panjang dinding kanan, lalu tarik garis vertikal dari setiap sudut tapak menuju garis atap dari $V_1, V_2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan contoh Subbab 18.A ($P_0 = 20, d = 45, V_1 = -11{,}51, V_2 = 84{,}27$): jarak $O$ ke $V_1$ adalah $R_1 = \sqrt{45^2 + 31{,}51^2} = \frac{45}{\cos 35^\circ} \approx 54{,}93\text{ cm}$, sehingga Titik Ukur $M_1 = -11{,}51 + 54{,}93 = 43{,}42\text{ cm}$ (masih berdekatan dengan tepi kanan kertas!). Untuk panjang dinding $10\text{ cm}$ di kiri $A_0$, menarik garis dari $(A_{0x}-10)$ pada garis ukur ke $M_1$ memotong rusuk $A_0 V_1$ tepat di kedalaman perspektif $10\text{ m}$!</p>
  <ul>
    <li>Latihan 1: Hitung posisi Titik Ukur $M_2$ ($R_2 = \frac{45}{\sin 35^\circ}$) untuk rusuk kanan gedung menuju $V_2$.</li>
    <li>Latihan 2: Mengapa metode Titik Ukur ini ekivalen secara geometris dengan memutar rusuk gedung pada lantai menuju garis ukur menggunakan jangka berpusat di $A_0$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada konstruksi tapak dan massa kotak bangunan; detail jendela berulang dan bayangan/refleksi dibahas di Subbab 18.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi konsep Titik Jarak (Bab 11.B) ke perspektif miring dua titik hilang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur langsung panjang dinding di sepanjang garis rusuk miring menuju $V_1$ dengan penggaris tanpa melalui Titik Ukur $M_1$, sehingga kedalaman gedung menjadi terlalu panjang atau terlalu pendek.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>C. Penambahan deret berulang (jendela/pilar) dan kontrol penggaris</h3></summary>

  <p><strong>Catatan:</strong> Mengisi detail arsitektural berjarak seragam (barisan jendela, pilar serambi, atau tiang lampu jalan) menggunakan metode pembagian silang Bab 12.E dan sekawan harmonik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan deretan elemen berulang di sepanjang fasad gedung dan trotoar hanya dengan penggaris lurus dan konstruksi diagonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian jarak berulang pada fasad gedung menuju $V_1$ dan $V_2$</li>
    <li>Konstruksi celah antarjendela memakai pembagian segmen perspektif atau pemindahan dari garis ukur</li>
    <li>Penambahan garis miring (atap pelana/tanjakan) dengan titik hilang vertikal di atas $V_1$ atau $V_2$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris jendela atau pilar identik di sepanjang dinding yang mengarah ke $V_1$ memiliki sumbu tengah yang terhubung ke titik hilang vertikal-atap (jika sejajar) atau dibangkitkan berurutan oleh metode diagonal melalui titik tengah $M$ (Bab 12.E) agar lebar dan jarak antarjendela menyusut secara harmonik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengisi deret jendela/pilar tanpa menghitung ulang:</p>
  <ul>
    <li>1. Tetapkan lebar jendela pertama dan jarak pilar pertama dari sudut $A_0$ menggunakan Titik Ukur $M_1$ pada garis ukur.</li>
    <li>2. Gunakan konstruksi diagonal dan titik tengah horizontal (menuju $V_1$) untuk menggandakan lebar modul (pilar + jendela) berulang kali ke belakang.</li>
    <li>3. Untuk atap miring simetris bersudut kemiringan $\phi$, tempatkan titik hilang atap tepat di garis vertikal di atas $V_1$ atau $V_2$ sejauh $R_i \tan\phi$ di atas garis cakrawala.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dinding menuju $V_1$ dengan tinggi $12\text{ cm}$ di rusuk depan $A_0$, jendela lantai 1–3 dibagi di rusuk vertikal $A_0$ secara linear (karena $A_0$ tegak lurus dan sejajar kanvas, jarak vertikal di $A_0$ tidak terdistorsi!). Kemudian garis-garis pembagi lantai ditarik dari $A_0$ langsung ke $V_1$, dan kolom antarjendela dibagi lewat konstruksi diagonal ke belakang.</p>
  <ul>
    <li>Latihan 1: Jelaskan mengapa pembagian tinggi lantai pada rusuk vertikal depan $A_0$ (dalam perspektif 2 titik hilang) boleh langsung memakai penggaris biasa berskala linear.</li>
    <li>Latihan 2: Di manakah posisi titik hilang garis miring atap pelana bersudut $30^\circ$ yang miring naik ke arah $V_1$?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada detail geometris konstruktif; teknik arsir, bayangan cahaya matahari, dan pewarnaan artistik di luar cakupan proyek geometri.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konstruksi pengulangan Bab 12.E dan titik hilang bidang miring Bab 12.B secara langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai jarak piksel/sentimeter konstan di sepanjang dinding miring untuk menggambar jendela, yang langsung membuat jendela di bagian belakang tampak jauh lebih lebar daripada jendela depan.</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi proyek: Uji rasio silang, kolinearitas, dan konsistensi titik hilang</h3></summary>

  <p><strong>Catatan:</strong> Melakukan audit matematis menyeluruh terhadap gambar perspektif yang selesai dibuat dengan memeriksa minimal tiga invarian projektif secara numerik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji keakuratan gambar menggunakan perhitungan rasio silang empat titik pada ubin/tiang serta uji kolinearitas titik-titik hasil konstruksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (Rasio Silang): ukur jarak piksel/mm 4 simpul berurutan pada deret tiang/ubin $(B_1, B_2, B_3, V_1)$ dan verifikasi $(B_1, V_1; B_2, B_3) = -1$ (atau nilai rasio dunia nyatanya)</li>
    <li>Uji 2 (Desargues/Kolinearitas): uji apakah diagonal ubin yang sejajar di dunia nyata benar-benar berpotongan di garis cakrawala</li>
    <li>Uji 3 (Tinggi Mata): verifikasi bahwa seluruh figur berdiri setinggi mata tepat menyentuh Garis Cakrawala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gambar proyek dinyatakan lulus uji matematis apabila: (1) seluruh garis sejajar mendatar berpotongan pada Garis Cakrawala dalam toleransi $\le 1\text{ mm}$ (atau $\le 2\text{ px}$), dan (2) rasio silang empat titik berurutan $(P_1, V; P_2, P_3)$ pada modul jarak sama bernilai $-1$ (atau cocok dengan rasio segmen dunia nyata dalam batas $2\%$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Checklist audit verifikasi gambar perspektif:</p>
  <ul>
    <li>1. Ukur jarak dari $B_1$ di garis rusuk depan ke $B_2, B_3$, dan $V_1$: hitung $(B_1, V_1; B_2, B_3)$ dan pastikan nilainya mendekati $0{,}5$ atau $-1$ sesuai urutan konvensi (yakni $\frac{B_1 B_2 \cdot V_1 B_3}{V_1 B_2 \cdot B_1 B_3} \approx \frac{1}{2}$ untuk jarak fisik $1:1$!).</li>
    <li>2. Tarik perpanjangan diagonal kisi lantai atau atap dan pastikan keduanya memotong Garis Cakrawala di satu titik yang sama.</li>
    <li>3. Periksa kelurusan semua rusuk vertikal terhadap tepi kertas.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gambar proyek Subbab 18.B–C, diukur posisi titik tiang di sepanjang rusuk menuju $V_1$ dari $B_1 = 0\text{ cm}$ ke $B_2 = 10\text{ cm}$, $B_3 = 16{,}67\text{ cm}$, dan titik hilang $V_1$ di $50\text{ cm}$. Cek rasio silang terhadap dunia nyata $(0, \infty; 1, 2) = \frac{-1}{-2} = \frac{1}{2}$: di gambar diperoleh $(0, 50; 10, 16{,}67) = \frac{(0-10)(50-16{,}67)}{(50-10)(0-16{,}67)} = \frac{(-10)(33{,}33)}{(40)(-16{,}67)} = \frac{-333{,}3}{-666{,}8} \approx 0{,}500$ — terbukti eksak hingga 3 angka penting!</p>
  <ul>
    <li>Latihan 1: Ukur posisi $B_4$ (tiang ke-4 berjarak fisik sama) pada contoh di atas dari syarat $(0, 50; 10, B_4) = 1/3$ ($B_4 = 21{,}43\text{ cm}$).</li>
    <li>Latihan 2: Mengapa uji rasio silang merupakan alat verifikasi yang jauh lebih tajam daripada sekadar melihat gambar secara kasatmata?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Terbatas pada verifikasi matematis proyek perspektif; penilaian estetika artistik tidak menjadi tolok ukur.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pengerjaan gambar dengan kendali mutu berbasis rasio silang Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji rasio silang dengan jarak tidak di sepanjang garis rusuk yang sama (misal mengukur proyeksi horizontal di sumbu $x$ sementara titik hilang berada di garis miring—tunggu: proyeksi tegak lurus ke sumbu $x$ tetap menjaga rasio silang karena ia proyeksi paralel, tetapi mengukur jarak dari titik yang tidak segaris akan merusak hasilnya).</p>

  <p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Brannan, Esplen, & Gray (2012), Bab 3.</p>
  </details>

  <details>
  <summary><h3>E. Dokumentasi teknis proyek dan jembatan ke geometri modern lanjutan</h3></summary>

  <p><strong>Catatan:</strong> Menyusun dokumentasi ringkas proyek mini yang merangkum koordinat konstruksi, hasil uji rasio silang, serta mengaitkan Geometri Projektif ke topik transformasi lanjut dan fraktal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan proyek perspektif yang lengkap dan menempatkan Geometri Projektif dalam peta besar Geometri Modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isi laporan proyek: parameter kanvas/kamera, posisi $V_1, V_2, M_1, M_2$, tabel uji rasio silang, dan evaluasi batas sudut pandang</li>
    <li>Sintesis peran koordinat homogen, homografi, dan dualitas dalam grafika komputer modern</li>
    <li>Jembatan ke buku selanjutnya dalam kelompok 06. Geometri Modern (Fraktal & Topologi Awal, Transformasi Lanjut, Komputasi)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi akhir memuat: (1) tabel parameter kamera/kanvas $(W, H, d, P_0, V_1, V_2)$, (2) bukti gambar dengan garis konstruksi tipis atau terlampir, dan (3) hasil perhitungan uji rasio silang $\le 2\%$ deviasi beserta refleksi batas proyeksi planar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah menyusun kesimpulan laporan proyek:</p>
  <ul>
    <li>1. Ringkas seluruh parameter konstruksi dan hasil verifikasi numerik (Subbab 18.D).</li>
    <li>2. Jelaskan bagaimana pemakaian titik hilang dan Titik Ukur memecahkan masalah pemendekan perspektif tanpa kalkulus.</li>
    <li>3. Tutup dengan catatan ruang lingkup lanjutan ke topologi dan fraktal (Buku 24) serta algoritma komputasi geometri (Buku 26).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam laporan akhir proyek, penulis mencatat bahwa penempatan $d = 45\text{ cm}$ pada kanvas lebar $40\text{ cm}$ menjaga $\text{FOV} = 47{,}9^\circ$ bebas distorsi sudut lebar, sementara konstruksi diagonal menghasilkan rasio silang terukur $0{,}500$ pada deret tiang sepanjang rusuk kanan. Penulis juga mencatat bahwa pemodelan bentuk alami tak rata seperti pepohonan di pinggir jalan memerlukan geometri fraktal (Buku 24) daripada konstruksi poligonal projektif.</p>
  <ul>
    <li>Latihan 1: Tuliskan satu paragraf yang merangkum bagaimana satu konsep yang sama—koordinat homogen—menyatukan lukisan Alberti (Bab 11) dan matriks kamera digital (Bab 14).</li>
    <li>Latihan 2: Mengapa Geometri Projektif sering disebut sebagai 'induk' dari Geometri Euclid dan Non-Euclid dalam Program Erlangen?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian Buku 23 (*Geometri Projektif*) secara tuntas tanpa melampaui batas cakupan buku tetangga.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 18 ke Bab 1 dan mengarahkan pembaca ke Buku 24 (*Geometri Fraktal dan Topologi Awal*).</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek hanya dengan gambar bersih tanpa melampirkan data parameter konstruksi ($d, P_0, V_1, V_2$) dan tabel verifikasi rasio silang.</p>

  <p><strong>Sumber:</strong> Coxeter (2003), Bab 1 & 12; Hartley & Zisserman (2004), Bab 2 & 6.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Alberti, L. B. (1435/2011). <em>On Painting (De Pictura)</em>, terj. R. Sinisgalli. Cambridge University Press.</li>
  <li>Brannan, D. A., Esplen, M. F., &amp; Gray, J. J. (2012). <em>Geometry</em> (2nd ed.). Cambridge University Press. DOI: 10.1017/CBO9780511807503.</li>
  <li>Casse, R. (2006). <em>Projective Geometry: An Introduction</em>. Oxford University Press. ISBN 0-19-929886-6.</li>
  <li>Coxeter, H. S. M. (2003). <em>Projective Geometry</em> (2nd ed.). Springer-Verlag. ISBN 978-0-387-40623-7.</li>
  <li>Criminisi, A., Reid, I., &amp; Zisserman, A. (2000). Single view metrology. <em>International Journal of Computer Vision</em>, 40(2), 123–148.</li>
  <li>Greenberg, M. J. (1993). <em>Euclidean and Non-Euclidean Geometries: Development and History</em> (3rd ed.). W. H. Freeman and Company.</li>
  <li>Hartley, R., &amp; Zisserman, A. (2004). <em>Multiple View Geometry in Computer Vision</em> (2nd ed.). Cambridge University Press. ISBN 978-0-521-54051-3.</li>
  <li>Richter-Gebert, J. (2011). <em>Perspectives on Projective Geometry: A Guided Tour Through Real and Complex Geometry</em>. Springer-Verlag. ISBN 978-3-642-17286-1.</li>
  <li>Szeliski, R. (2022). <em>Computer Vision: Algorithms and Applications</em> (2nd ed.). Springer.</li>
</ul>

