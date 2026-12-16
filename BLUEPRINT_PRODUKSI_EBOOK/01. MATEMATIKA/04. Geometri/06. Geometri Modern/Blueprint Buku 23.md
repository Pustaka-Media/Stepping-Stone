<h1>Geometri Projektif</h1>

<h2>Daftar Bab Buku 23</h2>
<p><strong>Batas Cakupan:</strong> Buku "Geometri Projektif" menguraikan konsep ruang dan transformasi tanpa metrik melalui 18 bab berurutan: gagasan titik di tak hingga; bidang projektif dan garisnya; koordinat homogen; transformasi projektif; sifat yang diawetkan projektif; Teorema Desargues; Teorema Pappus; dualitas titik dan garis; konik dalam pandangan projektif; rasio silang dan maknanya; perspektif dalam melukis; titik hilang pada gambar; proyeksi sentral; geometri kamera lubang jarum; koreksi perspektif foto; projektif pada desain panggung; kajian kasus foto bangunan tinggi; serta proyek mini gambar perspektif. Buku-buku lain dalam kelompok 06. Geometri Modern yang sama — Buku 22 ("Geometri Non-Euclid Pengenalan") dan Buku 24 ("Geometri Fraktal dan Topologi Awal") — membahas pokoknya masing-masing dan tidak diulang di sini. Bahasan di luar daftar bab tersebut bukan bagian dari buku ini.</p>

<details>
<summary><h2>Bab 1: Gagasan titik di tak hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas bidang Euclid menjadi bidang projektif dengan menambahkan titik ideal, sehingga setiap dua garis berpotongan di satu titik.</p>

<details>
<summary><h3>A. Masalah kesejajaran Euclid dan perlunya titik ideal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan alasan geometris dan aljabar untuk menambahkan titik ideal pada setiap berkas garis sejajar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengecualian perpotongan dua garis di $\mathbb{R}^2$</li>
<li>Rel kereta api tampak bertemu di cakrawala</li>
<li>Gagasan titik potong di tak hingga oleh Johannes Kepler dan Girard Desargues</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap kelas ekuivalensi garis sejajar berarah $m$ di $\mathbb{R}^2$, ditetapkan satu titik ideal $P_\infty(m)$ sebagai titik perpotongan garis-garis tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Perluasan perpotongan garis di $\mathbb{R}^2$:</p>
<ul>
<li>1. Kelompokkan garis berdasarkan kemiringan atau arah vektornya.</li>
<li>2. Tetapkan satu titik ideal unik untuk setiap arah.</li>
<li>3. Seragamkan pernyataan: setiap dua garis berbeda berpotongan tepat di satu titik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Garis $y = 2x + 1$ dan $y = 2x - 5$ memiliki vektor arah sama $(1, 2)$, sehingga tidak berpotongan di bidang Euclid. Dengan titik ideal $P_\infty$ berarah $(1, 2)$, keduanya bertemu di sana.</p>
<ul>
<li>Latihan 1: Apakah garis $x + 3y = 4$ dan $2x + 6y = -1$ bertemu di titik ideal yang sama dengan $y = 2x + 1$?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada motivasi perluasan bidang afin; aksioma lengkap bidang projektif dibahas pada Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar garis di tak hingga pada Subbab 1.B dan koordinat homogen pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Titik ideal bukan koordinat Kartesius $(x,y)$ yang sangat besar. Titik ini berada di luar $\mathbb{R}^2$ sebagai perluasan bidang afin.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Projective Geometry, Bab 1; Richter-Gebert (2011), Perspectives on Projective Geometry, Bab 1.</p>
</details>

<details>
<summary><h3>B. Garis di tak hingga sebagai himpunan semua titik ideal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa titik ideal dari semua arah membentuk satu garis $\ell_\infty$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Himpunan titik ideal $\ell_\infty = \{P_\infty(\theta)\}$</li>
<li>Proyeksi pusat memetakan garis cakrawala ke garis berhingga</li>
<li>Kesetaraan topologis $\ell_\infty$ dengan lingkaran tertutup $\mathbb{RP}^1$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Semua titik ideal bidang projektif real membentuk satu garis $\ell_\infty$, yang memotong setiap garis afin $\ell$ tepat di titik idealnya $P_\infty(\ell)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemetaan garis di tak hingga ke garis berhingga pada bidang gambar:</p>
<ul>
<li>1. Tempatkan pengamat $O$ di atas bidang tanah $\pi_1$ dan bidang gambar vertikal $\pi_2$ di depannya.</li>
<li>2. Sinar dari $O$ sejajar $\pi_1$ membentuk bidang horizontal yang memotong $\pi_2$ pada garis cakrawala.</li>
<li>3. Garis cakrawala pada $\pi_2$ adalah citra berhingga $\ell_\infty$ pada $\pi_1$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto jalan lurus mendatar, marka-marka sejajar bertemu di titik hilang pada cakrawala. Garis sejajar dengan arah lain juga bertemu di titik lain pada garis cakrawala yang sama.</p>
<ul>
<li>Latihan 1: Jika garis afin $L_1$ dan $L_2$ tidak sejajar, di titik manakah keduanya bertemu dan apa hubungannya dengan $\ell_\infty$?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada garis di tak hingga di dimensi dua ($\mathbb{RP}^2$); bidang di tak hingga dalam ruang 3D disinggung pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan titik ideal (Subbab 1.A) dengan insidensi bidang projektif di Bab 2 dan garis cakrawala di Bab 11–12.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap $\ell_\infty$ sebagai lingkaran berjari-jari tak hingga dengan arah $+\infty$ dan $-\infty$ terpisah. Kedua ujung garis menyatu pada titik ideal yang sama.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Casse (2006), Projective Geometry: An Introduction, Bab 2.</p>
</details>

<details>
<summary><h3>C. Ujung berlawanan garis lurus yang menyatu</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memahami bahwa garis projektif tertutup (homeomorfik dengan lingkaran $S^1$), berbeda dari garis afin terbuka.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis melalui titik asal $O$ di $\mathbb{R}^2$ memotong $y=1$ dan berputar melewati sumbu $x$</li>
<li>Kontinuitas saat kemiringan berubah dari $+\infty$ melewati $0$ ke $-\infty$</li>
<li>Perubahan urutan linear menjadi urutan siklik empat titik</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis projektif real $\mathbb{RP}^1$ adalah ruang garis melalui titik asal di $\mathbb{R}^2$. Setiap garis melalui $O$ memotong $y=1$ di $(x, 1)$, kecuali garis horizontal $y=0$ yang mewakili titik tak hingga $\infty$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menguji kontinuitas melintasi titik tak hingga pada $y=1$:</p>
<ul>
<li>1. Putar sinar dari $O(0,0)$ dengan sudut $\theta$ dari $0$ hingga $\pi$.</li>
<li>2. Saat $\theta \to 0^+$, titik potong $( \cot\theta, 1) \to +\infty$; pada $\theta = 0$ (atau $\pi$) terdapat titik $\infty$. Saat $\theta$ mendekati $\pi$ dari kiri, titik potong muncul kembali dari $-\infty$.</li>
<li>3. Karena $\theta = 0$ dan $\theta = \pi$ mewakili garis yang sama melalui $O$, kedua ujung $\pm\infty$ tersambung.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proyeksi stereografik terbalik dari garis real $x \in \mathbb{R}$ ke lingkaran $u^2 + (v-\frac{1}{2})^2 = \frac{1}{4}$ memetakan $x = 100$ ke dekat kutub atas $(0,1)$ dari kanan dan $x = -100$ ke dekat titik itu dari kiri. Titik $\infty$ tepat mengisi $(0,1)$.</p>
<ul>
<li>Latihan 1: Tentukan posisi titik pada lingkaran di atas untuk $x = 0, 1, -1, 10$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Terbatas pada garis projektif 1D $\mathbb{RP}^1$; struktur dan orientasi bidang 2D dibahas di Bab 2.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi ruang garis melalui titik asal untuk koordinat homogen di Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Garis projektif bukan lingkaran metrik berjari-jari tertentu; kesamaannya dengan lingkaran bersifat topologis dan insidensi, bukan panjang busur.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 1–2; Coxeter (2003), Bab 1.</p>
</details>

<details>
<summary><h3>D. Perbedaan bidang afin dan bidang projektif secara insidensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bahwa menghapus satu garis dari bidang projektif menghasilkan bidang afin, dan sebaliknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga aksioma bidang afin: dua titik satu garis, kesejajaran Playfair, dan tiga titik tak kolinear</li>
<li>Aksioma bidang projektif: tiap dua titik menentukan satu garis, tiap dua garis berpotongan, dan ada kuadrilateral lengkap</li>
<li>Dehomogenisasi: $\mathbb{P}^2 \setminus \ell_\infty \cong \mathbb{A}^2$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidang projektif $\mathbb{P}^2$ memenuhi: (1) dua titik berbeda terletak pada tepat satu garis; (2) dua garis berbeda berpotongan tepat di satu titik; (3) terdapat empat titik dengan tidak ada tiga yang kolinear. Bidang Fano beranggotakan 7 titik adalah contoh berhingga terkecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mengonversi bidang afin ke projektif dan sebaliknya:</p>
<ul>
<li>1. Dari afin $\mathbb{A}^2$ ke projektif $\mathbb{P}^2$: tambahkan satu titik ideal per kelas garis sejajar dan garis $\ell_\infty$ yang memuatnya.</li>
<li>2. Dari projektif $\mathbb{P}^2$ ke afin $\mathbb{A}^2$: pilih garis $\ell^*$ sebagai garis di tak hingga, lalu hapus garis beserta titik-titiknya.</li>
<li>3. Dua garis di $\mathbb{P}^2$ yang berpotongan pada $\ell^*$ menjadi sejajar di $\mathbb{A}^2$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bidang Fano $\mathbb{PG}(2,2)$ (7 titik, 7 garis, tiap garis memuat 3 titik), menghapus satu garis berisi 3 titik menyisakan $7 - 3 = 4$ titik dan $7 - 1 = 6$ garis beranggotakan 2 titik. Hasilnya bidang afin $\mathbb{AG}(2,2)$ dengan dua pasang garis sejajar!</p>
<ul>
<li>Latihan 1: Berapa jumlah total titik dan garis pada bidang projektif berhingga $\mathbb{PG}(2,3)$ (masing-masing garis memuat $3+1=4$ titik, total $3^2+3+1=13$ titik)?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada insidensi, tanpa koordinat aljabar (Bab 3) atau metrik eliptik (Buku 22).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan simetri titik dan garis yang memuncak pada Prinsip Dualitas di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Garis $\ell_\infty$ tidak istimewa dalam geometri projektif murni. Semua garis setara; $\ell_\infty$ muncul saat satu garis dipilih untuk dihapus agar kembali ke bidang afin.</p>
<p><strong>Sumber:</strong> Casse (2006), Bab 3; Coxeter (2003), Bab 2 & 10.</p>
</details>

<details>
<summary><h3>E. Mengapa konsep jarak dan sudut dilepaskan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali sifat yang hilang dan bertahan saat bidang difoto atau diproyeksikan secara perspektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proyeksi perspektif mengubah panjang, rasio jarak sederhana, kesejajaran, dan sudut</li>
<li>Kolinearitas, insidensi, derajat kurva aljabar, dan rasio silang tetap</li>
<li>Geometri projektif tanpa metrik berbeda dari geometri eliptik yang memiliki metrik pada $\mathbb{RP}^2$ (Buku 22)</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Geometri projektif murni tidak memiliki fungsi jarak $d(P,Q)$ atau sudut $\angle ABC$ yang invarian terhadap transformasi $PGL(3,\mathbb{R})$. Sifat yang tetap sahih ialah insidensi ($P \in \ell$), kolinearitas, dan rasio silang empat titik kolinear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menguji apakah suatu pernyataan termasuk geometri projektif:</p>
<ul>
<li>1. Periksa apakah pernyataan menyebut panjang, luas, sudut siku-siku, lingkaran, atau garis sejajar.</li>
<li>2. Jika ya, cari transformasi perspektif yang mematahkannya, misalnya persegi yang tampak sebagai trapesium saat difoto dari samping.</li>
<li>3. Ganti sifat metrik dengan padanan projektif: persegi menjadi kuadrilateral umum; lingkaran menjadi irisan kerucut tak merosot; titik tengah menjadi konjugat harmonik terhadap titik di tak hingga.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Persegi di lantai yang difoto dari sudut rendah dapat tampak sebagai segiempat trapesium tak beraturan. Panjang sisi berubah, sudut $90^\circ$ menjadi lancip atau tumpul, dan sisi sejajar berpotongan di titik hilang. Namun, keempat sisi tetap garis lurus dan diagonalnya tetap berpotongan di satu titik!</p>
<ul>
<li>Latihan 1: Berikan dua contoh sifat segitiga Euclid yang hilang di geometri projektif dan satu sifat yang bertahan.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab 1 ditutup dengan batasan Buku 23 dibandingkan geometri metrik Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Mengantar konstruksi ruang projektif 3D menjadi 2D pada Bab 2 dan transformasi pada Bab 4–5.</p>
<h4>Kesalahan umum</h4>
<p>Geometri projektif tidak sama dengan geometri eliptik meskipun keduanya memakai $\mathbb{RP}^2$. Geometri eliptik memiliki metrik jarak dan sudut dari rotasi $SO(3)$, sedangkan geometri projektif memakai grup penuh $PGL(3,\mathbb{R})$ tanpa metrik.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3 & 8; Coxeter (2003), Bab 1.</p>
</details>

</details>
<details>
<summary><h2>Bab 2: Bidang projektif dan garisnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan bidang projektif real $\mathbb{RP}^2$ melalui berkas sinar di $\mathbb{R}^3$, model bola antipodal, serta sifat topologis dan kombinatorial garisnya.</p>

<details>
<summary><h3>A. Model berkas garis melalui titik asal di R3</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan titik dan garis di $\mathbb{RP}^2$ menjadi subruang 1-dimensi dan 2-dimensi di $\mathbb{R}^3$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik projektif $\leftrightarrow$ garis melalui $O(0,0,0)$ di $\mathbb{R}^3$ (subruang 1D)</li>
<li>Garis projektif $\leftrightarrow$ bidang melalui $O(0,0,0)$ di $\mathbb{R}^3$ (subruang 2D)</li>
<li>Irisan dengan bidang $z=1$ memulihkan $\mathbb{R}^2$, sedangkan bidang $z=0$ menjadi $\ell_\infty$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Relasi $\mathbf{u} \sim \lambda\mathbf{u}$ ($\lambda \in \mathbb{R} \setminus \{0\}$) pada $\mathbb{R}^3 \setminus \{(0,0,0)\}$ mendefinisikan titik $\mathbb{RP}^2$. Garis projektif diwakili bidang $ax + by + cz = 0$ ($a,b,c$ tak semuanya nol).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Membaca titik dan garis dalam model $\mathbb{R}^3$:</p>
<ul>
<li>1. Garis melalui $[\mathbf{u}]$ dan $[\mathbf{v}]$ ditentukan oleh $\mathbf{n} = \mathbf{u} \times \mathbf{v}$; bidang bernormal $\mathbf{n}$ adalah garisnya.</li>
<li>2. Titik potong garis bervektor normal $\mathbf{n}_1$ dan $\mathbf{n}_2$ diperoleh dari $\mathbf{p} = \mathbf{n}_1 \times \mathbf{n}_2$.</li>
<li>3. Jika $z \neq 0$, proyeksikan ke $z=1$ sebagai $(x/z, y/z);$ jika $z = 0$, titik berada di $\ell_\infty$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titik $P$ diwakili $(1, 2, 1)$ dan $Q$ oleh $(2, 4, 1)$, yang pada bidang $z=1$ adalah $(1,2)$ dan $(2,4)$. Hasil kali silang $(1,2,1) \times (2,4,1) = (-2, 1, 0)$ menghasilkan bidang $-2x + y = 0$ (garis $y = 2x$ pada $z=1$). Garis sejajarnya $y = 2x + 3$ bernormal $(-2, 1, 3)$; perpotongannya adalah $(-2, 1, 0) \times (-2, 1, 3) = (3, 6, 0) \sim (1, 2, 0)$, titik di tak hingga berarah $(1,2)!</p>
<ul>
<li>Latihan 1: Cari titik potong di $\mathbb{RP}^2$ antara garis $3x - y + 2 = 0$ dan $3x - y - 5 = 0$ melalui hasil kali silang di $\mathbb{R}^3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada model aljabar linear $\mathbb{R}^3$; koordinat homogen dibahas pada Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Model analitik ini menjadi dasar pembahasan $\mathbb{RP}^2$ sepanjang buku.</p>
<h4>Kesalahan umum</h4>
<p>Vektor $\mathbf{0} = (0,0,0)$ harus dikecualikan karena tidak menentukan garis satu dimensi di $\mathbb{R}^3$.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Multiple View Geometry, Bab 2; Richter-Gebert (2011), Bab 2.</p>
</details>

<details>
<summary><h3>B. Model cakram tertutup dengan identifikasi tepi berlawanan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memvisualisasikan garis yang menembus tepi cakram dan muncul kembali di titik antipodal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proyeksi model berkas $\mathbb{R}^3$ ke bola satuan $\mathbb{S}^2$ dengan $P \sim -P$</li>
<li>Belahan bola utara diproyeksikan ke cakram tertutup $D^2$ dengan $(x,y) \sim (-x,-y)$ di tepi</li>
<li>Visualisasi garis proyeksi yang melewati tepi cakram</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap garis melalui titik asal di $\mathbb{R}^3$ memotong belahan bola tertutup $z \ge 0$ di satu titik interior ($z \gt 0$) atau sepasang titik antipodal di ekuator ($z = 0$). Proyeksi ke bidang $(x,y)$ menghasilkan cakram $x^2+y^2 \le 1$ dengan batas $x^2+y^2 = 1$ sebagai $\ell_\infty$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Membaca lintasan garis pada model cakram $\mathbb{RP}^2$:</p>
<ul>
<li>1. Tali busur atau garis dalam cakram mencapai titik $(x_0, y_0)$ di tepi.</li>
<li>2. Garis berlanjut dari titik antipodal $(-x_0, -y_0)$ di sisi seberang sebagai satu garis tertutup.</li>
<li>3. Lingkaran tepi mewakili $\ell_\infty$; tiap pasangan titik berlawanan adalah satu titik ideal.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada cakram berpusat $(0,0)$, garis horizontal $y = 0{,}5$ menyentuh tepi kanan di $(\frac{\sqrt{3}}{2}, 0{,}5)$ dan tepi kiri di $(-\frac{\sqrt{3}}{2}, 0{,}5)$. Titik antipodal tepi kanan adalah $(-\frac{\sqrt{3}}{2}, -0{,}5)$. Garis projektif tampak sebagai dua busur simetris pada $y = \pm 0{,}5$? Tepatnya, pada bidang $z=1$ garis tidak melengkung; proyeksi vertikal bidang miring melalui $(0,0,0)$ dari belahan bola utara menjadi setengah elips yang menyentuh kedua titik antipodal di tepi.</p>
<ul>
<li>Latihan 1: Gambarkan skema dua garis yang berpotongan di dalam cakram dan dua garis yang berpotongan tepat di lingkaran tepi.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Terbatas pada model visual topologis cakram, tanpa metrik sudut bola (Buku 22 Bab 9).</p>
<h4>Keterkaitan</h4>
<p>Model ini membantu memahami non-orientasi $\mathbb{RP}^2$ pada Subbab 2.C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap $(1, 0)$ dan $(-1, 0)$ sebagai titik berbeda pada bidang projektif ketika garis keluar dan masuk kembali melalui keduanya.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 2.</p>
</details>

<details>
<summary><h3>C. Sifat satu sisi (non-orientasi) dan pita Mobius tersembunyi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan sifat non-orientasi (*non-orientable*) $\mathbb{RP}^2$ dan mengapa permukaan ini tidak dapat ditanam di $\mathbb{R}^3$ tanpa memotong diri sendiri.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pita Möbius menjadi lingkungan pita di sekitar garis projektif</li>
<li>Sisa $\mathbb{RP}^2$ setelah pita Möbius dilepas adalah cakram topologis</li>
<li>Orientasi 'kiri vs kanan' atau 'searah vs berlawanan jarum jam' tidak terdefinisi secara global</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika garis projektif $\ell$ di model cakram $\mathbb{RP}^2$ dipertebal menjadi pita, identifikasi tepi $(x_0, y_0)$ dengan $(-x_0, -y_0)$ membalik sisi pita dan membentuk pita Möbius satu sisi. Komplemennya satu cakram terhubung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menguji orientasi lokal dan global pada $\mathbb{RP}^2$:</p>
<ul>
<li>1. Gambar panah kecil searah jarum jam di sekitar titik $(0{,}5, 0)$.</li>
<li>2. Geser panah melintasi garis tepi $(1, 0) \sim (-1, 0)$, lalu kembali ke $(0{,}5, 0)$.</li>
<li>3. Arah panah berbalik menjadi berlawanan jarum jam karena pembalikan antipodal $(x,y) \mapsto (-x,-y)$ memiliki determinan $-1$ pada arah tepi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Tidak ada cara konsisten menentukan sisi 'atas' dan 'bawah' garis tertutup di bidang projektif. Seseorang yang melintasi $\ell_\infty$ dan kembali dari sisi berlawanan tetap berada di bidang yang sama tanpa menyeberangi batas.</p>
<ul>
<li>Latihan 1: Hitung karakteristik Euler $\chi(\mathbb{RP}^2)$ dengan memandangnya sebagai cakram ($1$ sisi, $1$ tepi teridentifikasi separuh, $1$ simpul di dua ujung tepi? Gunakan belahan bola: $V=2/2=1$, $E=1$, $F=1 \implies \chi = 1$).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konsekuensi geometris-insidensi non-orientasi, tanpa membahas genus topologis lanjutan (Buku 24).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjelaskan model cakram (Subbab 2.B) dan mengapa tanda determinan transformasi projektif tidak menyatakan orientasi global (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Pita Möbius bukan $\mathbb{RP}^2$: pita memiliki satu tepi batas, sedangkan $\mathbb{RP}^2$ tertutup tanpa batas, berupa pita Möbius dan cakram yang disatukan sepanjang tepinya.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 2.</p>
</details>

<details>
<summary><h3>D. Kuadrilateral lengkap dan kuadrangel lengkap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggambar kedua konfigurasi dan menemukan titik serta garis diagonalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuadrangel lengkap (*complete quadrangle*): 4 titik (tak tiga kolinear) dan 6 garis penghubung</li>
<li>Tiga titik diagonal (*diagonal points*) dari perpotongan pasangan sisi berhadapan</li>
<li>Kuadrilateral lengkap (*complete quadrilateral*): 4 garis (tak tiga konkuran), 6 titik potong, dan 3 garis diagonal</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk simpul $A, B, C, D$, sisi-sisinya membentuk pasangan $(AB, CD)$, $(AC, BD)$, dan $(AD, BC)$ yang berpotongan di titik diagonal $P, Q, R$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mengonstruksi titik diagonal dan himpunan harmonik:</p>
<ul>
<li>1. Gambar empat titik $A, B, C, D$ (tidak ada tiga yang segaris).</li>
<li>2. Hubungkan semua pasangan titik dengan 6 garis.</li>
<li>3. Tandai titik potong pasangan sisi berhadapan: $P = AB \cap CD$, $Q = AC \cap BD$, dan $R = AD \cap BC$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bidang Fano $\mathbb{PG}(2,2)$, empat titik tak tiga kolinear membentuk kuadrangel lengkap dengan titik diagonal $P, Q, R$ yang kolinear. Sebaliknya, di bidang projektif real $\mathbb{RP}^2$ (Aksioma Fano), titik-titik itu tidak pernah kolinear; garis $PQ$ memotong sisi $AD$ dan $BC$ pada titik yang membentuk sekawan harmonik dengan $R$.</p>
<ul>
<li>Latihan 1: Gambar kuadrilateral lengkap dari 4 garis umum $a, b, c, d$, tandai keenam simpul, lalu gambar ketiga garis diagonal.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada struktur kombinatorial sebelum rasio silang harmonik dibahas pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Konfigurasi ini menjadi dasar konstruksi harmonik dengan penggaris dan pembuktian Teorema Desargues (Bab 6).</p>
<h4>Kesalahan umum</h4>
<p>Kuadrangel lengkap bukan segiempat biasa (4 sisi); konfigurasi ini menyertakan kedua diagonal sehingga memiliki 6 garis.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2–3; Casse (2006), Bab 3.</p>
</details>

<details>
<summary><h3>E. Konstruksi hanya dengan mistar tak berskala</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membagi segmen atau menggandakan jarak secara projektif dengan penggaris lurus, tanpa jangka atau pengukuran panjang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi titik keempat harmonik $H(A,B; C,D)$ melalui kuadrangel lengkap</li>
<li>Konstruksi titik tengah $AB$ jika garis di tak hingga (titik ideal $\infty$) diketahui</li>
<li>Menggambar garis melalui $P$ menuju titik potong dua garis di luar kertas</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diberikan tiga titik kolinear $A, B, C$ pada $\ell$, titik konjugat harmonik keempat $D$ dapat dikonstruksi unik dengan penggaris: pilih $E \notin \ell$ dan $F \in EC$; tarik $AE$ dan $BF$ hingga berpotongan di $G$, serta $AF$ dan $BE$ hingga berpotongan di $H$; kemudian $D = GH \cap \ell$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menggandakan panjang $AB$ atau mencari titik tengah dengan penggaris:</p>
<ul>
<li>1. Jika diketahui garis sejajar $\ell' \parallel AB$ (dua garis bertemu di titik ideal $\infty$), kuadrangel lengkap dengan dua sisi melalui $\infty$ menghasilkan titik keempat $D$ sebagai titik tengah atau pencerminan.</li>
<li>2. Dalam gambar perspektif ubin lantai persegi menuju cakrawala, diagonal ubin memotong cakrawala di titik hilang $45^\circ$, sehingga ubin berikutnya dapat digambar dengan penggaris.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk mencari titik tengah $AB$ dengan penggaris jika diberikan garis $m \parallel AB$, ambil titik $E \notin AB, m$; tarik $EA$ dan $EB$ hingga memotong $m$ di $P$ dan $Q$; tarik $AQ$ dan $BP$ hingga berpotongan di $G$; tarik $EG$ hingga memotong $AB$ di $M$. Karena $P, Q$ membentuk trapesium sejajar $AB$, sifat diagonal trapesium menunjukkan bahwa $M$ adalah titik tengah $AB$.</p>
<ul>
<li>Latihan 1: Buktikan konstruksi titik tengah trapesium di atas memakai segitiga sebangun Euclid.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada konstruksi penggaris dengan titik atau garis acuan; teorema Poncelet–Steiner (penggaris + satu lingkaran tetap) hanya disinggung.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kuadrangel lengkap (Subbab 2.D) dengan gambar kisi perspektif pada Bab 11–12.</p>
<h4>Kesalahan umum</h4>
<p>Titik tengah $M$ dari $AB$ tidak dapat ditemukan dengan penggaris saja tanpa garis sejajar $m$ atau dua titik acuan lain. Transformasi projektif dapat menggeser titik tengah ke mana saja, sehingga titik $\infty$ pada garis $AB$ harus ditentukan.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2 & 3; Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>F. Contoh berhingga: Bidang Fano dan prinsip penghitungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi aksioma bidang projektif pada Bidang Fano dan menghitung titik serta garis $\mathbb{PG}(2,q)$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bidang Fano $\mathbb{PG}(2,2)$: $7$ titik, $7$ garis, $3$ titik per garis, $3$ garis per titik</li>
<li>Representasi biner $\mathbb{F}_2^3 \setminus \{(0,0,0)\}$ dengan penjumlahan modulo 2</li>
<li>Untuk prima atau pangkat prima $q$, $\mathbb{PG}(2,q)$ memiliki $q^2+q+1$ titik dan garis</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di atas medan berhingga $\mathbb{F}_q$ dengan $q$ unsur, $\mathbb{PG}(2,q)$ memiliki $N = \frac{q^3-1}{q-1} = q^2 + q + 1$ titik dan $q^2 + q + 1$ garis. Setiap garis memuat $q+1$ titik dan setiap titik dilalui $q+1$ garis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menguji aksioma $\mathbb{PG}(2,2)$ dengan koordinat biner:</p>
<ul>
<li>1. Daftarkan 7 vektor tak nol di $\mathbb{F}_2^3$: $(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1), (1,1,1)$.</li>
<li>2. Tiga titik kolinear jika jumlah biner modulo 2-nya $(0,0,0)$; misalnya $(1,0,0) + (0,1,0) = (1,1,0)$.</li>
<li>3. Verifikasi bahwa setiap pasangan titik menghasilkan tepat satu titik ketiga (satu garis) dan setiap dua garis berbagi tepat satu titik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada Bidang Fano, titik $A=(1,0,0)$, $B=(0,1,0)$, $C=(0,0,1)$, dan $D=(1,1,1)$ tidak memiliki tiga titik kolinear. Pasangan sisi berhadapan berpotongan di titik diagonal $(1,1,0)$, $(1,0,1)$, dan $(0,1,1)$. Penjumlahan biner ketiganya adalah $(1,1,0)+(1,0,1)+(0,1,1) \equiv (0,0,0) \pmod 2$, sehingga ketiga titik diagonal segaris (melanggar Aksioma Fano).</p>
<ul>
<li>Latihan 1: Tentukan semua 7 garis dalam $\mathbb{PG}(2,2)$ dengan aturan $a x + b y + c z \equiv 0 \pmod 2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab ini ditutup dengan catatan bahwa pembahasan selanjutnya berfokus pada $\mathbb{RP}^2$ (di mana $1+1 \neq 0$).</p>
<h4>Keterkaitan</h4>
<p>Mengaitkan definisi abstrak bidang projektif dengan koordinat homogen (Bab 3) di atas medan selain $\mathbb{R}$.</p>
<h4>Kesalahan umum</h4>
<p>Lingkaran tengah pada diagram Bidang Fano tetap mewakili garis projektif ke-7. Garis itu digambar melengkung karena tujuh garis Fano tidak dapat sekaligus digambarkan sebagai segmen lurus di $\mathbb{R}^2$.</p>
<p><strong>Sumber:</strong> Casse (2006), Bab 4; Coxeter (2003), Bab 10.</p>
</details>

</details>
<details>
<summary><h2>Bab 3: Koordinat homogen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinat homogen $[x:y:z]$ untuk titik dan garis di $\mathbb{RP}^2$, hasil kali silang untuk garis hubung dan titik potong, serta konversi ke koordinat afin.</p>

<details>
<summary><h3>A. Representasi titik [x : y : z] dan kelas ekuivalensi skala</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan koordinat homogen titik berhingga dan ideal serta menguji kesamaan dua representasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Notasi titik homogen $\mathbf{p} = [x : y : z]$ dengan $\lambda \neq 0 \implies [\lambda x : \lambda y : \lambda z] = [x : y : z]$</li>
<li>Pemetaan afin ke homogen: $(u, v) \mapsto [u : v : 1]$</li>
<li>Titik ideal pada $\ell_\infty$: $[x : y : 0]$ dengan $(x,y) \neq (0,0)$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua vektor $\mathbf{p}_1 = [x_1:y_1:z_1]$ dan $\mathbf{p}_2 = [x_2:y_2:z_2]$ menyatakan titik projektif yang sama jika dan hanya jika $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$ (atau $\mathbf{p}_1 = \lambda\mathbf{p}_2$ untuk suatu $\lambda \neq 0$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi dan perbandingan titik homogen:</p>
<ul>
<li>1. Ubah titik Kartesius $(u, v)$ menjadi $[u : v : 1]$. Untuk menghindari pecahan, kalikan dengan skalar, misalnya $(1/2, -3/4) \mapsto [2 : -3 : 4]$.</li>
<li>2. Untuk mengubah $[x : y : z]$ ke Kartesius, jika $z \neq 0$, gunakan $(x/z, y/z)$. Jika $z = 0$, titik ideal memiliki arah $(x, y)$.</li>
<li>3. Uji kesamaan $[x_1:y_1:z_1] = [x_2:y_2:z_2]$ dengan membandingkan rasio komponen atau menghitung $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: $[6 : -9 : 3]$, $[2 : -3 : 1]$, dan $[-4 : 6 : -2]$ menyatakan titik yang sama, yaitu $(2, -3)$ pada bidang afin $z=1$. Sebaliknya, $[3 : -4 : 0]$ tidak memiliki padanan di $\mathbb{R}^2$; titik ideal ini menunjukkan arah $(3, -4)$ (gradien $-4/3$).</p>
<ul>
<li>Latihan 1: Nyatakan titik Kartesius $(\frac{2}{3}, -\frac{5}{6})$ dalam koordinat homogen bilangan bulat terkecil.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas koordinat homogen titik di $\mathbb{RP}^2$ sebelum koordinat garis pada Subbab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Representasi ini mengubah model geometris $\mathbb{R}^3$ (Bab 2.A) menjadi bentuk komputasional untuk matriks transformasi (Bab 4).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menulis titik $[0 : 0 : 0]$: koordinat homogen melarang $(0,0,0)$. Titik asal bidang afin $z=1$ adalah $[0 : 0 : 1]$.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
</details>

<details>
<summary><h3>B. Persamaan garis homogen [a : b : c] dan syarat insidensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan koordinat homogen garis, menguji insidensi titik, dan mengenali persamaan $\ell_\infty$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis $ax + by + cz = 0$ direpresentasikan sebagai $\mathbf{l} = [a : b : c]^T$</li>
<li>Titik $\mathbf{p}$ terletak pada garis $\mathbf{l}$ jika $\mathbf{l} \cdot \mathbf{p} = ax + by + cz = 0$</li>
<li>Garis di tak hingga: $z = 0 \iff \mathbf{l}_\infty = [0 : 0 : 1]^T$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Titik $\mathbf{p} = [x:y:z]$ terletak pada garis $\mathbf{l} = [a:b:c]^T$ jika dan hanya jika $\mathbf{l}^T\mathbf{p} = ax + by + cz = 0$. Sifat ini tetap berlaku jika $\mathbf{l}$ atau $\mathbf{p}$ dikalikan skalar tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konversi persamaan garis Kartesius ke koordinat homogen:</p>
<ul>
<li>1. Tulis garis dalam bentuk standar $au + bv + c = 0$.</li>
<li>2. Homogenkan konstanta dengan substitusi $u = x/z, v = y/z$ dan mengalikan dengan $z$: $ax + by + cz = 0$.</li>
<li>3. Ambil vektor kolom $\mathbf{l} = [a : b : c]^T$. Uji titik $\mathbf{p}$ dengan menghitung $ax + by + cz$; titik terletak pada garis jika hasilnya $0$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Garis Kartesius $y = 2u - 5$ menjadi $2u - v - 5 = 0$, sehingga persamaan homogennya $2x - y - 5z = 0$ dan vektor garisnya $\mathbf{l} = [2 : -1 : -5]^T$. Titik $(3, 1) \mapsto [3:1:1]$ memenuhi $2(3) - 1(1) - 5(1) = 0$. Titik idealnya, saat $z=0$, memenuhi $2x - y = 0 \implies [1 : 2 : 0]$.</p>
<ul>
<li>Latihan 1: Tentukan koordinat homogen garis $3u + 4v = 12$ serta titik potongnya dengan $\mathbf{l}_\infty = [0 : 0 : 1]^T$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini terbatas pada garis di $\mathbb{RP}^2$. Perumuman ke bidang di $\mathbb{RP}^3$ (4 komponen) dibahas pada kamera di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi koordinat titik (Subbab 3.A) dan menyiapkan alat hitung insidensi untuk Subbab 3.C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan lupa menghomogenkan konstanta $c$; jika tidak, pengujian titik $[2:4:2]$ atau penulisan garis sejajar sumbu bisa keliru.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>C. Garis melalui dua titik dan titik potong dua garis via cross product</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung garis melalui dua titik dan titik potong dua garis, termasuk garis sejajar, menggunakan $\mathbf{u} \times \mathbf{v}$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis melalui $\mathbf{p}_1$ dan $\mathbf{p}_2$: $\mathbf{l} = \mathbf{p}_1 \times \mathbf{p}_2$</li>
<li>Titik potong garis $\mathbf{l}_1$ dan $\mathbf{l}_2$: $\mathbf{p} = \mathbf{l}_1 \times \mathbf{l}_2$</li>
<li>Uji kolinearitas 3 titik atau konkurensi 3 garis dengan determinan $3\times 3$: $\det([\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3]) = 0$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena $\mathbf{p}_1 \cdot (\mathbf{p}_1 \times \mathbf{p}_2) = 0$ dan $\mathbf{p}_2 \cdot (\mathbf{p}_1 \times \mathbf{p}_2) = 0$, maka $\mathbf{l} = \mathbf{p}_1 \times \mathbf{p}_2$ adalah garis melalui kedua titik. Secara dual, $\mathbf{p} = \mathbf{l}_1 \times \mathbf{l}_2$ adalah titik potong kedua garis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur seragam untuk menghitung garis dan titik potong:</p>
<ul>
<li>1. Nyatakan kedua titik atau garis sebagai vektor homogen 3 komponen.</li>
<li>2. Hitung hasil kali silang $\mathbf{a} \times \mathbf{b} = (a_2 b_3 - a_3 b_2,\; a_3 b_1 - a_1 b_3,\; a_1 b_2 - a_2 b_1)$.</li>
<li>3. Sederhanakan faktor persekutuan jika perlu. Uji 3 titik segaris atau 3 garis berpotongan di satu titik dengan determinan matriks $3\times 3$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cari titik potong garis $2x - y + 3z = 0$ ($\mathbf{l}_1 = [2:-1:3]$) dan garis sejajarnya $2x - y - 7z = 0$ ($\mathbf{l}_2 = [2:-1:-7]$). Hasil kali silang: $\mathbf{l}_1 \times \mathbf{l}_2 = ((-1)(-7)-(3)(-1),\; (3)(2)-(2)(-7),\; (2)(-1)-(-1)(2)) = (10, 20, 0) \sim [1 : 2 : 0]$. Hasilnya langsung berupa titik ideal berarah $(1,2)$.</p>
<ul>
<li>Latihan 1: Gunakan hasil kali silang untuk menemukan persamaan garis yang melalui $[1:2:1]$ dan titik ideal $[3:-1:0]$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada aljabar 3-vektor di $\mathbb{RP}^2$, tanpa membahas konik (Bab 9).</p>
<h4>Keterkaitan</h4>
<p>Satu operasi vektor menggantikan penyelesaian sistem persamaan terpisah dan berlaku di bidang berhingga maupun di $\ell_\infty$.</p>
<h4>Kesalahan umum</h4>
<p>Jangan keliru menafsirkan determinan atau hasil kali silang nol: $\mathbf{p}_1 \times \mathbf{p}_2 = \mathbf{0}$ hanya jika kedua titik identik (atau kedua garis identik), bukan karena garis sejajar.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
</details>

<details>
<summary><h3>D. Konversi bolak-balik koordinat afin dan homogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonversi koordinat antara $\mathbb{R}^2$ dan $\mathbb{RP}^2$ dengan aman, termasuk untuk titik dekat $\ell_\infty$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengangkatan afin $\to$ homogen: $(x, y) \mapsto [x : y : 1]$</li>
<li>Dehomogenisasi homogen $\to$ afin: $[X : Y : Z] \mapsto (X/Z, Y/Z)$ untuk $Z \neq 0$</li>
<li>Koordinat homogen menghindari luapan (*overflow*) saat titik mendekati cakrawala</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan $\pi: \mathbb{R}^3 \setminus \{Z=0\} \to \mathbb{R}^2$ dengan $\pi(X,Y,Z) = (X/Z, Y/Z)$ memproyeksikan ke bidang $Z=1$. Saat $Z \to 0$ dalam komputasi grafis/visi komputer, nilai $|X/Z|$ membesar tanpa batas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Praktik aman dalam perhitungan dan perangkat lunak:</p>
<ul>
<li>1. Lakukan komposisi transformasi matriks dan perhitungan titik potong dalam koordinat homogen $[X : Y : Z]$.</li>
<li>2. Bagi $X/Z$ dan $Y/Z$ hanya pada langkah akhir, saat memplot ke layar piksel.</li>
<li>3. Sebelum membagi, periksa $|Z| \gt \varepsilon$ (misal $10^{-12}$). Jika $|Z| \le \varepsilon$, perlakukan titik sebagai titik ideal di cakrawala, bukan membaginya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titik potong garis hampir sejajar $y = 1{,}0000x$ dan $y = 1{,}0001x + 1$ dalam koordinat homogen adalah $[1 : -1 : 0] \times [1{,}0001 : -1 : 1]$... hasilnya $[1:-1:0] \times [1{,}0001:-1:1] = (-1, -1, 0{,}0001) \sim [-10000 : -10000 : 1]$. Sebelum dibagi, koordinat homogen tetap berukuran wajar $(-1, -1, 10^{-4})$ dan aman diteruskan ke transformasi matriks.</p>
<ul>
<li>Latihan 1: Ubah titik homogen $[4 : -6 : 0{,}5]$ dan $[3 : 5 : -2]$ ke koordinat Kartesius $(x, y)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas koordinat homogen 2D (3 komponen) dan penghindaran pembagian nol; matriks kamera $3\times 4$ dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Materi ini menyiapkan dasar aljabar untuk perkalian matriks transformasi projektif pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menormalkan $Z=1$ di tengah rangkaian transformasi karena dapat menghilangkan titik ideal atau memicu pembagian nol prematur.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Shirley & Marschner, Fundamentals of Computer Graphics.</p>
</details>

<details>
<summary><h3>E. Koordinat barisentrik dan keterkaitannya dengan homogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan koordinat barisentrik titik terhadap tiga simpul segitiga dan mengaitkannya dengan basis projektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Basis standar $\mathbf{e}_1=[1:0:0], \mathbf{e}_2=[0:1:0], \mathbf{e}_3=[0:0:1]$ dan titik satuan $[1:1:1]$ membentuk kerangka projektif</li>
<li>Koordinat barisentrik $(\alpha : \beta : \gamma)$ sebagai kombinasi linear $\alpha A + \beta B + \gamma C$</li>
<li>Garis di tak hingga dalam koordinat barisentrik: $\alpha + \beta + \gamma = 0$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap titik projektif dapat dinyatakan sebagai kombinasi linear $\mathbf{p} = \alpha\mathbf{v}_1 + \beta\mathbf{v}_2 + \gamma\mathbf{v}_3$ dari tiga titik tak kolinear $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$. Bobot $[lpha : eta : \gamma]$ adalah koordinat homogennya dalam basis segitiga tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menentukan titik berat, titik dalam, dan garis tak hingga dalam koordinat barisentrik:</p>
<ul>
<li>1. Simpul segitiga acuan berkoordinat $[1:0:0]$, $[0:1:0]$, $[0:0:1]$.</li>
<li>2. Titik berat (centroid) berbobot sama $[1:1:1]$; garis sisi segitiga adalah $\alpha=0, \beta=0, \gamma=0$.</li>
<li>3. Titik berada di garis tak hingga afin jika jumlah bobotnya $\alpha + \beta + \gamma = 0$, sebab koordinat $z$ gabungan bernilai nol.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam segitiga $ABC$, titik tengah sisi $BC$ berkoordinat barisentrik $[0 : 1 : 1]$. Garis berat dari $A$ ke titik tersebut memiliki persamaan $\beta - \gamma = 0$ (yakni $\beta = \gamma$). Ketiga garis berat ($\beta=\gamma, \gamma=\alpha, \alpha=\beta$) berpotongan di $[1:1:1]$.</p>
<ul>
<li>Latihan 1: Cari koordinat barisentrik titik potong antara garis $\alpha + 2\beta + 3\gamma = 0$ dengan garis tak hingga $\alpha + \beta + \gamma = 0$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas koordinat trilinear metrik yang bergantung pada panjang sisi $a,b,c$.</p>
<h4>Keterkaitan</h4>
<p>Materi ini mengantar gagasan bahwa 4 titik tak tiga kolinear menentukan transformasi projektif unik pada Bab 4.</p>
<h4>Kesalahan umum</h4>
<p>Koordinat barisentrik tidak harus dinormalisasi menjadi $\alpha+\beta+\gamma = 1$. Normalisasi ini hanya berlaku untuk titik afin berhingga, bukan titik ideal yang jumlahnya nol.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3; Coxeter (2003), Bab 11.</p>
</details>

</details>
<details>
<summary><h2>Bab 4: Transformasi projektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas homografi (kolineasi) $PGL(3,\mathbb{R})$, derajat kebebasan, Teorema Dasar Geometri Projektif (4 pasang titik), algoritma Direct Linear Transform (DLT), dan hierarki transformasi.</p>

<details>
<summary><h3>A. Pemetaan linear pada koordinat homogen dan grup PGL(3, R)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan matriks homografi $H$ pada titik dan garis serta membuktikan bahwa garis lurus tetap dipetakan ke garis lurus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Transformasi titik: $\mathbf{p}' = H\mathbf{p}$ dengan $H \in GL(3,\mathbb{R})$ (atau $PGL(3,\mathbb{R})$).</li>
<li>Derajat kebebasan $9 - 1 = 8$, sebab $\lambda H$ identik dengan $H$.</li>
<li>Transformasi garis: $\mathbf{l}' = H^{-T}\mathbf{l}$ agar $\mathbf{l}'^T\mathbf{p}' = \mathbf{l}^T H^{-1} H \mathbf{p} = 0$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks tak singular $3\times 3$ $H$ menginduksi pemetaan bijektif pada $\mathbb{RP}^2$ yang mengawetkan kolinearitas. Jika titik bertransformasi via $\mathbf{p}' = H\mathbf{p}$, garis bertransformasi via $\mathbf{l}' = (H^{-1})^T\mathbf{l}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Transformasikan titik dan garis dengan langkah berikut:</p>
<ul>
<li>1. Kalikan titik $\mathbf{p}$ dengan $H$: $\mathbf{p}' = H\mathbf{p}$, lalu dehomogenkan bila perlu.</li>
<li>2. Hitung invers transpos $H^{-T} = (H^{-1})^T$, lalu kalikan garis: $\mathbf{l}' = H^{-T}\mathbf{l}$.</li>
<li>3. Verifikasi bahwa $\mathbf{l}'^T\mathbf{p}' = 0$ jika semula $\mathbf{l}^T\mathbf{p} = 0$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Misalkan $H = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0{,}5 & 1 \end{pmatrix}$. Titik $(2, 2) \mapsto [2:2:1]$ dipetakan ke $[2 : 2 : 0{,}5(2)+1] = [2:2:2] = (1, 1)$. Untuk garis horizontal $y = 2$ ($\mathbf{l} = [0 : 1 : -2]^T$), hitung $H^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & -0{,}5 & 1 \end{pmatrix}$, sehingga $H^{-T}\mathbf{l} = [0 : 1 - 0{,}5(-2) : -2]^T = [0 : 2 : -2]^T$, yaitu garis $y = 1$—sesuai dengan titik $(1,1)$.</p>
<ul><li>Latihan 1: Tentukan bayangan garis di tak hingga $\mathbf{l}_\infty = [0:0:1]^T$ di bawah matriks $H$ di atas (garis hilang *vanishing line*!).</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi aljabar homografi 2D; dekomposisi menjadi subgrup afin/euclid dibahas pada Subbab 4.E.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan koordinat homogen Bab 3 untuk membangun grup transformasi utama Buku 23.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan garis $\mathbf{l}$ dengan $H$, seperti titik, alih-alih dengan $H^{-T}$; akibatnya titik pada garis asal tidak jatuh pada garis bayangan.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
</details>

<details>
<summary><h3>B. Perspektivitas dan projektivitas antara dua garis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonstruksi perspektivitas berpusat $O$ dan membedakannya dari projektivitas umum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Perspektivitas $\ell \overset{O}{\doublebarwedge} \ell'$ memetakan $P \in \ell$ ke $P' = OP \cap \ell'$.</li>
<li>Titik potong $\ell \cap \ell'$ tetap pada perspektivitas tunggal.</li>
<li>Setiap projektivitas antar dua garis merupakan komposisi paling banyak dua perspektivitas (atau tiga pada garis yang sama).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Perspektivitas antara $\ell$ dan $\ell'$ berpusat $O \notin \ell, \ell'$ mengawetkan titik persekutuan $\ell \cap \ell'$. Sebaliknya, projektivitas $\tau: \ell \to \ell'$ adalah komposisi berhingga perspektivitas dan dapat memindahkan titik potong itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengenali perspektivitas tunggal:</p>
<ul>
<li>1. Periksa tiga pasang titik bersesuaian $(A, A'), (B, B'), (C, C')$ pada $\ell$ dan $\ell'$.</li>
<li>2. Jika $AA', BB', CC'$ konkuren di $O$, atau titik potong $\ell \cap \ell'$ tetap, pemetaan adalah perspektivitas tunggal.</li>
<li>3. Jika tidak konkuren, pemetaan merupakan komposisi minimal dua perspektivitas dan terkait dengan Teorema Pappus di Bab 7.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada sumbu $x$ ($y=0$) dan garis $y=2$, pusat $O(0, 4)$ memetakan $(x, 0)$ ke perpotongan garis $(0,4)-(x,0)$ dengan $y=2$, yakni $(x/2, 2)$. Titik di tak hingga $[1:0:0]$ pada kedua garis saling memetakan diri; semua sinar melewati $O(0,4)$.</p>
<ul><li>Latihan 1: Cari pusat perspektivitas $O$ yang memetakan $(0,0) \mapsto (0,2)$, $(2,0) \mapsto (1,2)$, dan $(4,0) \mapsto (2,2)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada perspektivitas 1D antar garis sebagai dasar rasio silang dan Teorema Desargues/Pappus.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan perspektif gambar (Bab 1) dengan Teorema Dasar pada Subbab 4.C dan Teorema Pappus pada Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua projektivitas antar dua garis memiliki satu pusat sinar $O$; komposisi dua cermin atau kamera umumnya tidak memiliki pusat tunggal.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 3–4; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>C. Teorema Dasar Geometri Projektif dan empat pasang titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kecukupan empat korespondensi titik dan membangun matriksnya melalui titik satuan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Dasar (1D): tiga pasang titik kolinear menentukan projektivitas unik pada garis.</li>
<li>Teorema Dasar (2D): empat pasang titik posisi umum (tak tiga kolinear) menentukan tepat satu homografi $H \in PGL(3,\mathbb{R})$.</li>
<li>Konstruksi menggunakan kerangka basis standar $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3, \mathbf{e}_1+\mathbf{e}_2+\mathbf{e}_3$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk empat titik $\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3, \mathbf{p}_4$ di $\mathbb{RP}^2$ (tak tiga kolinear) dan empat bayangan $\mathbf{q}_1, \mathbf{q}_2, \mathbf{q}_3, \mathbf{q}_4$ (tak tiga kolinear), terdapat tepat satu $H \in PGL(3,\mathbb{R})$ dengan $H\mathbf{p}_i = \lambda_i\mathbf{q}_i$ ($i=1,2,3,4$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstruksi eksak $H$ dari 4 pasang titik:</p>
<ul>
<li>1. Selesaikan $\alpha\mathbf{p}_1 + \beta\mathbf{p}_2 + \gamma\mathbf{p}_3 = \mathbf{p}_4$ (sistem linear $3\times 3$); bentuk $M_1 = [\alpha\mathbf{p}_1,\; \beta\mathbf{p}_2,\; \gamma\mathbf{p}_3]$ yang memetakan basis standar dan $[1:1:1]^T$ ke $\mathbf{p}_1, \dots, \mathbf{p}_4$.</li>
<li>2. Ulangi untuk titik target $\mathbf{q}_1, \dots, \mathbf{q}_4$ dan bentuk $M_2 = [\alpha'\mathbf{q}_1,\; \beta'\mathbf{q}_2,\; \gamma'\mathbf{q}_3]$.</li>
<li>3. Homografi uniknya adalah $H = M_2 M_1^{-1}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Hitung $H$ yang memetakan persegi satuan $(0,0), (1,0), (0,1), (1,1)$ ke $(0,0), (2,0), (0,2), (1,1)$ (layang-layang perspektif!). Untuk asal: $M_1 = I$ karena $[0:0:1] + [1:0:1] \dots$ (ambil $\mathbf{p}_1=[0:0:1], \mathbf{p}_2=[1:0:1], \mathbf{p}_3=[0:1:1], \mathbf{p}_4=[1:1:1]$ sehingga $(-1)\mathbf{p}_1 + \mathbf{p}_2 + \mathbf{p}_3 = \mathbf{p}_4$). Untuk target: $\mathbf{q}_1=[0:0:1], \mathbf{q}_2=[2:0:1], \mathbf{q}_3=[0:2:1], \mathbf{q}_4=[1:1:1]$, diperoleh $\alpha'\mathbf{q}_1 + \beta'\mathbf{q}_2 + \gamma'\mathbf{q}_3 = \mathbf{q}_4 \implies \beta' = 1/2, \gamma' = 1/2, \alpha' = 0$? Tidak: $0{,}5(2,0,1) + 0{,}5(0,2,1) = (1,1,1)$ sehingga $\alpha' = 0$! Karena $\alpha' = 0$, $\mathbf{q}_2, \mathbf{q}_3, \mathbf{q}_4$ kolinear ($(2,0), (0,2), (1,1)$ terletak pada $x+y=2$!) sehingga posisi umum dilanggar! Jika $\mathbf{q}_4 = (2, 2)$ bukan $(1,1)$, barulah $\alpha' = -1, \beta'=1, \gamma'=1$ memberi $H$ yang sah.</p>
<ul><li>Latihan 1: Selesaikan konstruksi $H = M_2 M_1^{-1}$ untuk target $(0,0), (2,0), (0,2), (3,3)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada kasus eksak 4 titik posisi umum; estimasi dari banyak titik berderau dibahas pada Subbab 4.D.</p>
<h4>Keterkaitan</h4>
<p>Menjadi teorema kunci komputasi untuk koreksi perspektif foto pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memilih 3 dari 4 titik korespondensi yang kolinear. Pelanggaran posisi umum membuat determinan sistem nol dan matriks $H$ merosot (*singular*).</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3; Hartley & Zisserman (2004), Bab 4.</p>
</details>

<details>
<summary><h3>D. Menghitung matriks homografi via algoritma DLT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun matriks koefisien $A$ berukuran $2N \times 9$ dari $N \ge 4$ pasang titik dan menyelesaikannya untuk $H$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan perkalian silang $\mathbf{q}_i \times (H\mathbf{p}_i) = \mathbf{0}$ menghilangkan faktor skala $\lambda_i$.</li>
<li>Setiap pasangan titik memberi dua baris bebas linear dalam $A\mathbf{h} = \mathbf{0}$ ($\mathbf{h} \in \mathbb{R}^9$).</li>
<li>Untuk data foto berderau ($N \gt 4$), solusi kuadrat terkecil diperoleh via Singular Value Decomposition (SVD).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $\mathbf{p}_i = [x_i:y_i:w_i]^T$ dan $\mathbf{q}_i = [x'_i:y'_i:w'_i]^T$, syarat $\mathbf{q}_i \times H\mathbf{p}_i = \mathbf{0}$ memberi dua persamaan linear terhadap 9 entri vektor baris $\mathbf{h} = (\mathbf{h}_1^T, \mathbf{h}_2^T, \mathbf{h}_3^T)^T$: $\begin{pmatrix} \mathbf{0}^T & -w'_i\mathbf{p}_i^T & y'_i\mathbf{p}_i^T \\ w'_i\mathbf{p}_i^T & \mathbf{0}^T & -x'_i\mathbf{p}_i^T \end{pmatrix} \mathbf{h} = \mathbf{0}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah DLT terstandarisasi:</p>
<ul>
<li>1. (Opsional namun wajib untuk data piksel nyata) Normalisasi titik agar pusat massanya di $(0,0)$ dan jarak rata-ratanya $\sqrt{2}$ (Normalized DLT).</li>
<li>2. Susun $2N$ baris persamaan dari $N \ge 4$ korespondensi ke dalam matriks $A$.</li>
<li>3. Ambil vektor singular kanan terakhir dari SVD $A = U\Sigma V^T$ sebagai $\mathbf{h}$, susun menjadi $3\times 3$, lalu denormalisasi.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk 4 titik eksak ($N=4$), matriks $A$ berukuran $8 \times 9$ memiliki ruang nol (*nullspace*) berdimensi $1$, sehingga vektor $\mathbf{h}$ unik hingga kelipatan skalar. Pada kalibrasi dokumen dari foto dengan $N=8$ titik sudut/marka dan galat klik $\pm 2$ piksel, SVD meminimalkan $\|A\mathbf{h}\|_2$ dengan syarat $\|\mathbf{h}\|_2 = 1$ untuk memperoleh homografi paling sesuai.</p>
<ul><li>Latihan 1: Tuliskan dua baris matriks $A$ untuk pasangan titik $\mathbf{p}_1 = [1 : 2 : 1]^T$ dan $\mathbf{q}_1 = [3 : 1 : 1]^T$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada formulasi aljabar DLT 2D–2D; optimasi non-linear Levenberg–Marquardt tidak dibahas terperinci.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Teorema Dasar (Subbab 4.C) dengan koreksi perspektif foto di Bab 15 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan baris ketiga hasil kali silang $\mathbf{q}_i \times H\mathbf{p}_i$ tanpa menyadari bahwa tiga persamaannya hanya berperingkat 2, atau lupa membatasi $\|\mathbf{h}\|=1$ sehingga memperoleh solusi trivial $\mathbf{h} = \mathbf{0}$.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4 (Estimation — 2D Projective Transformations), hlm. 88–109.</p>
</details>

<details>
<summary><h3>E. Hierarki subgrup: Isometri, Kesebangunan, Afin, dan Projektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali matriks transformasi Euclid, kesebangunan, afin, dan projektif murni serta mendekomposisi $H = H_S H_A H_P$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matriks Euclid ($3$ DOF): rotasi $R$ dan translasi $\mathbf{t}$; baris bawah $[0, 0, 1]$.</li>
<li>Matriks Kesebangunan ($4$ DOF): $sR$ dan $\mathbf{t}$; mengawetkan sudut dan rasio panjang.</li>
<li>Matriks Afin ($6$ DOF): matriks umum $A_{2\times 2}$ dan $\mathbf{t}$; baris bawah $[0, 0, 1]$, mengawetkan garis di tak hingga $\ell_\infty$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap homografi berdeterminan positif (dengan $h_{33} \neq 0$ atau setelah skala) dapat difaktorkan menjadi: $H = \begin{pmatrix} sR & \mathbf{t} \\ \mathbf{0}^T & 1 \end{pmatrix} \begin{pmatrix} K & \mathbf{0} \\ \mathbf{0}^T & 1 \end{pmatrix} \begin{pmatrix} I & \mathbf{0} \\ \mathbf{v}^T & v \end{pmatrix}$, dengan matriks kanan ($H_P$) memindahkan garis di tak hingga ke $\mathbf{l}_\infty' = [v_1 : v_2 : v]^T$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi jenis transformasi dari matriks $H$:</p>
<ul>
<li>1. Periksa baris ketiga $[h_{31}, h_{32}, h_{33}]$: jika $[0, 0, c]$ ($c \neq 0$), $H$ **afin** (garis sejajar tetap sejajar); jika $(h_{31}, h_{32}) \neq (0,0)$, $H$ **projektif murni** (memindahkan $\ell_\infty$).</li>
<li>2. Bila afin, setelah dibagi $h_{33}$, periksa blok kiri atas $2\times 2$ $M$: jika $M^T M = s^2 I$ dengan $\det M \gt 0$, ia **kesebangunan**; jika $s=1$, ia **isometri langsung**.</li>
<li>3. Jika $M$ bukan kelipatan matriks ortogonal, transformasi mengandung regangan tak seragam atau geseran (*shear*).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Matriks $H = \begin{pmatrix} 2 & 0 & 3 \\ 0 & 2 & -1 \\ 0 & 0 & 1 \end{pmatrix}$ memiliki baris bawah $[0,0,1]$ dan $M = 2I$, sehingga merupakan **kesebangunan** (perbesaran $2\times$ dan translasi $(3,-1)$). Sebaliknya, $H_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0{,}1 & 0{,}2 & 1 \end{pmatrix}$ adalah **projektif murni** yang memetakan $\ell_\infty$ menjadi garis berhingga $0{,}1x + 0{,}2y + z = 0$.</p>
<ul><li>Latihan 1: Klasifikasikan matriks $\begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{pmatrix}$ dan tentukan efeknya pada persegi satuan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada dekomposisi matriks 2D sebagai kerangka koreksi foto (Bab 15).</p>
<h4>Keterkaitan</h4>
<p>Menjelaskan posisi geometri projektif terhadap geometri datar dan mengantar invarian pada Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira semua transformasi dengan $h_{31} = h_{32} = 0$ mengawetkan sudut. Transformasi afin menjaga kesejajaran, tetapi dapat merusak sudut siku-siku dan mengubah lingkaran menjadi elips.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.4 (A Hierarchy of Transformations).</p>
</details>

<details>
<summary><h3>F. Titik tetap dan garis tetap pada transformasi projektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari titik serta garis tetap homografi dan mengenali homologi serta elasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik tetap: $H\mathbf{p} = \lambda\mathbf{p}$ (vektor eigen kanan $H$).</li>
<li>Garis tetap: $H^{-T}\mathbf{l} = \mu\mathbf{l} \iff H^T\mathbf{l} = \mu^{-1}\mathbf{l}$ (vektor eigen kiri).</li>
<li>Homologi (*homology*) dan elasi (*elation*) mengawetkan seluruh titik pada satu sumbu $\ell$ dan seluruh garis melalui satu pusat $O$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap matriks real $3\times 3$ memiliki sekurang-kurangnya satu nilai eigen real. Karena itu, setiap transformasi projektif di $\mathbb{RP}^2$ memiliki minimal satu titik tetap dan satu garis tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Cari titik tetap dan klasifikasikan perspektivitas sentral:</p>
<ul>
<li>1. Selesaikan persamaan karakteristik $\det(H - \lambda I) = 0$ untuk nilai eigen real $\lambda$.</li>
<li>2. Cari vektor eigen $\mathbf{p}$ tiap $\lambda$ real sebagai titik tetap.</li>
<li>3. Jika satu nilai eigen memiliki ruang eigen 2-dimensi (garis penuh titik tetap/sumbu) dan ada titik tetap lain (pusat $O$), transformasi adalah **homologi** bila $O \notin$ sumbu atau **elasi** bila $O \in$ sumbu.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Matriks translasi afin $T = \begin{pmatrix} 1 & 0 & 5 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$ memiliki nilai eigen tunggal $\lambda = 1$ dengan vektor eigen berwujud $[x : y : 0]^T$! Apakah setiap titik di garis $\ell_\infty$ tetap? Tepatnya, $(1,0,0)$ adalah pusat elasi dan garis $z=0$ sumbu elasi: ruang eigen berdimensi 2 adalah $\text{span}\{[1:0:0], [0:1:0]\}$ hanya jika entri $(1,3)$ nol; untuk $T$ di atas, titik tetapnya hanya $[1:0:0]$ pada garis $\ell_\infty$, sedangkan sumbu $z=0$ tetap sebagai garis tetap ($\mathbf{l}_\infty$ invarian).</p>
<ul><li>Latihan 1: Cari titik-titik tetap dari matriks $H = \text{diag}(2, 3, 1)$ (penskalaan tak seragam).</li></ul>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membahas klasifikasi penuh bentuk normal Jordan kompleks pada $PGL(3,\mathbb{C})$.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan transisi menuju invarian projektif (Bab 5) dan teori titik sirkular untuk koreksi metrik.</p>
<h4>Kesalahan umum</h4>
<p>Mengira translasi pada bidang datar tidak memiliki titik tetap; di $\mathbb{RP}^2$, translasi memiliki titik tetap di $\ell_\infty$ searah vektor translasinya.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 3 & 5; Coxeter (2003), Bab 5.</p>
</details>

</details>
<details>
<summary><h2>Bab 5: Sifat yang diawetkan projektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan invarian afin dan projektif, memperkenalkan rasio sederhana dan rasio silang, serta membahas sifat projektif kurva derajat dua.</p>

<details>
<summary><h3>A. Daftar sifat yang bertahan vs sifat yang gugur di bawah homografi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengklasifikasikan sifat geometris tanpa keliru menerapkan sifat afin dalam konteks projektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invarian Euclid: panjang, luas, sudut, lingkaran</li>
<li>Invarian Afin: kesejajaran, titik tengah, rasio segmen kolinear, perbandingan luas dua poligon</li>
<li>Invarian Projektif: insidensi, kolinearitas, konkurensi, tipe topologis kuadrilateral cembung (segiempat tetap berujung 4 titik bila tidak memotong $\ell_\infty$), rasio silang, garis singgung, kelas irisan kerucut</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sifat $\mathcal{P}$ merupakan invarian projektif jika kebenarannya pada konfigurasi $X$ juga berlaku pada $H(X)$ untuk setiap $H \in PGL(3,\mathbb{R})$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Checklist uji invariansi:</p>
<ul>
<li>1. Hanya melibatkan penggaris (titik potong, garis hubung, garis singgung)? $\to$ Hampir pasti **invarian projektif**.</li>
<li>2. Membandingkan segmen sejajar atau titik tengah tanpa titik acuan keempat? $\to$ Hanya **invarian afin** (gugur di bawah perspektif miring).</li>
<li>3. Menyebut sudut, jarak mutlak, atau rasio lingkaran? $\to$ Hanya **invarian Euclid/kesebangunan**.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proyeksi perspektif mengubah segitiga sama sisi dan titik beratnya. Titik berat gagal bertahan karena rasio $2:1$ pada garis berat merupakan sifat afin; perspektif mengubah rasio itu, kecuali titik tengah didefinisikan ulang relatif terhadap titik potong garis dengan garis hilang $\ell_\infty$.</p>
<ul>
<li>Latihan 1: Tentukan apakah pernyataan 'dua garis singgung elips berpotongan di satu titik luar' invarian projektif.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada klasifikasi kualitatif sebelum membuktikan invarian kuantitatif rasio silang (Subbab 5.B & Bab 10).</p>
<h4>Keterkaitan</h4>
<p>Menerapkan hierarki Klein (Bab 4.E) pada alat analisis yang sahih di sisa Buku 23.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap titik tengah atau kesejajaran bertahan pada foto miring. Pada foto ubin persegi dari samping, pusatnya tetap perpotongan diagonal, tetapi bukan titik tengah jarak piksel atas–bawah.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>B. Rasio sederhana (afin) versus rasio silang (projektif)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio sederhana, membuktikan bahwa pemetaan pecahan linear mengubahnya, lalu membandingkannya dengan rasio silang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rasio sederhana 3 titik kolinear: $(A, B; C) = \frac{AC}{CB}$ (hanya invarian afin)</li>
<li>Transformasi pecahan linear 1D: $x' = \frac{ax+b}{cx+d}$ ($ad-bc \neq 0$)</li>
<li>Rasio silang 4 titik: $(A,B; C,D) = \frac{AC \cdot BD}{BC \cdot AD}$ sebagai invarian mutlak</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pemetaan projektif garis $f(x) = \frac{ax+b}{cx+d}$, selisih berarahnya adalah $f(x_i) - f(x_j) = \frac{(ad-bc)(x_i - x_j)}{(cx_i+d)(cx_j+d)}$. Faktor penyebut saling meniadakan pada rasio silang $\frac{(x_1-x_3)(x_2-x_4)}{(x_2-x_3)(x_1-x_4)}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji rasio sederhana dan rasio silang pada tiga atau empat titik:</p>
<ul>
<li>1. Untuk 3 titik $(x_1, x_2, x_3)$, hitung $r = (x_3 - x_1)/(x_2 - x_3)$ sebelum dan sesudah $f(x) = \frac{ax+b}{cx+d}$; nilainya berubah jika $c \neq 0$.</li>
<li>2. Tambahkan titik keempat $x_4$ (misal $\infty$), lalu bandingkan $(x_1, x_2; x_3, x_4)$ sebelum dan sesudah $f$; nilainya sama.</li>
<li>3. Jika $x_4 = \infty$, rasio silang menjadi rasio sederhana $(x_1, x_2; x_3, \infty) = \frac{x_1 - x_3}{x_2 - x_3}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil $x_1 = 0, x_2 = 2, x_3 = 1, x_4 = 4$ dan terapkan $f(x) = \frac{1}{x+1}$. Rasio sederhana awal $(x_1,x_2;x_3) = \frac{1-0}{2-1} = 1$. Setelah pemetaan: $x'_1=1, x'_2=1/3, x'_3=1/2, x'_4=1/5$, sehingga rasionya menjadi $\frac{1/2 - 1}{1/3 - 1/2} = \frac{-1/2}{-1/6} = 3 \neq 1$ (gagal!). Sebaliknya, rasio silang awal $\frac{(0-1)(2-4)}{(2-1)(0-4)} = \frac{2}{-4} = -\frac{1}{2}$ dan rasio silang baru $\frac{(1 - 1/2)(1/3 - 1/5)}{(1/3 - 1/2)(1 - 1/5)} = \frac{(1/2)(2/15)}{(-1/6)(4/5)} = \frac{1/15}{-2/15} = -\frac{1}{2}$ tetap sama.</p>
<ul>
<li>Latihan 1: Ulangi perhitungan untuk $f(x) = \frac{2x+1}{x+2}$ pada titik $0, 1, 2, 3$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Memperkenalkan dasar aljabar invariansi rasio silang; sifat lengkap, permutasi, dan sekawan harmonik dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan sifat afin dan projektif (Subbab 5.A) dengan alat kuantitatif utama visi komputer dan Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung rasio silang dari panjang positif tanpa tanda arah; mengabaikan tanda minus dapat mengubah tanda $(A,B;C,D)$ saat urutan titik bergeser.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Coxeter (2003), Bab 4.</p>
</details>

<details>
<summary><h3>C. Ketahanan garis singgung dan derajat kurva aljabar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa pemetaan projektif mempertahankan derajat kurva aljabar dan multiplisitas persinggungan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Invariansi multiplisitas perpotongan garis dan kurva aljabar $F(x,y,z) = 0$</li>
<li>Lingkaran tetap menjadi irisan kerucut (elips, parabola, atau hiperbola) di bawah proyeksi</li>
<li>Titik infleksi dan titik puncak (*cusp*) sebagai invarian projektif</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika kurva polinomial homogen berderajat $d$ memenuhi $F(\mathbf{p}) = 0$, bayangannya oleh $H$ memenuhi $F'( \mathbf{p}' ) = F(H^{-1}\mathbf{p}') = 0$. Polinomial tetap berderajat $d$, sehingga jumlah maksimal perpotongan dengan garis ($d$) dan sifat singgung (akar ganda) terjaga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah membuktikan invariansi sifat singgung:</p>
<ul>
<li>1. Nyatakan garis $\mathbf{l}$ menyinggung kurva $C$ jika ada titik potong bermultiplisitas $\ge 2$ (akar kembar).</li>
<li>2. Terapkan bijeksi homografi $H$: akar kembar pada parameter garis tetap kembar pada garis bayangan $H^{-T}\mathbf{l}$.</li>
<li>3. Maka bayangan garis singgung menyinggung bayangan kurva di bayangan titik singgungnya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Roda lingkaran yang dipotret miring tampak sebagai elips. Garis rel atau tiang yang menyentuh roda di satu titik tetap tampak sebagai garis lurus yang menyinggung elips tepat di satu titik, meski pusat elips bukan bayangan pusat roda.</p>
<ul>
<li>Latihan 1: Buktikan bahwa pusat lingkaran asli $O$ umumnya tidak dipetakan ke pusat elips bayangan oleh transformasi perspektif.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Berfokus pada garis dan konik, tanpa membahas geometri aljabar kurva kubik secara penuh.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan dasar bagi konik projektif pada Bab 9 (Teorema Pascal dan Brianchon).</p>
<h4>Kesalahan umum</h4>
<p>Mengira pusat elips pada foto adalah bayangan pusat lingkaran asli; kesalahan ini mengganggu kalibrasi target lingkaran jika bias perspektif tidak dikoreksi.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Brannan, Esplen, & Gray (2012), Bab 4.</p>
</details>

<details>
<summary><h3>D. Invarian lima titik terhadap konik dan konfigurasi kutub–polar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan konik melalui 5 titik dan membangun garis singgung dengan relasi kutub–polar tanpa kalkulus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lima titik posisi umum menentukan tepat satu irisan kerucut</li>
<li>Teorema Chasles: rasio silang 4 garis yang menghubungkan 4 titik tetap pada konik ke titik ke-5 pada konik adalah konstan</li>
<li>Invariansi relasi kutub–polar ($\mathbf{l} = C\mathbf{p}$) terhadap konik tak merosot</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks simetris $3\times 3$ tak singular $C$ dari konik $\mathbf{p}^T C \mathbf{p} = 0$, homografi $\mathbf{p}' = H\mathbf{p}$ mengubah matriks menjadi $C' = H^{-T} C H^{-1}$. Garis polar $\mathbf{l} = C\mathbf{p}$ berpindah konsisten: $\mathbf{l}' = H^{-T}\mathbf{l} = C'\mathbf{p}'$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Verifikasi invariansi kutub–polar di bawah homografi:</p>
<ul>
<li>1. Kondisi titik konjugat $\mathbf{p}_1, \mathbf{p}_2$ terhadap konik $C$: $\mathbf{p}_1^T C \mathbf{p}_2 = 0$.</li>
<li>2. Substitusikan $\mathbf{p}_i = H^{-1}\mathbf{p}'_i$ sehingga diperoleh $\mathbf{p}_1'^T (H^{-T} C H^{-1}) \mathbf{p}'_2 = 0$.</li>
<li>3. Jadi, titik konjugat, garis singgung, dan relasi kutub–polar merupakan invarian projektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran satuan $x^2 + y^2 - z^2 = 0$ ($C = \text{diag}(1,1,-1)$), titik $(2, 0)$ ($\mathbf{p} = [2:0:1]^T$) memiliki garis polar $\mathbf{l} = C\mathbf{p} = [2:0:-1]^T$, yaitu garis vertikal $x = 1/2$ yang menghubungkan dua titik singgung dari $(2,0)$ ke lingkaran. Di bawah homografi apa pun, bayangan garis ini tetap menjadi tali busur penghubung dua titik singgung dari bayangan titik ke elips atau hiperbola hasil proyeksi.</p>
<ul>
<li>Latihan 1: Cari garis polar titik $(0, 3)$ terhadap lingkaran $x^2+y^2-z^2=0$ dan buktikan titik potongnya dengan lingkaran adalah titik singgung.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Membatasi pembahasan pada invariansi aljabar dasar sebelum penyatuan elips–parabola–hiperbola dan Teorema Pascal dibahas mendalam di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan aljabar matriks homografi (Bab 4) dengan teori konik projektif (Bab 9).</p>
<h4>Kesalahan umum</h4>
<p>Mengira konik memerlukan 6 titik karena matriks simetris $3\times 3$ punya 6 entri. Karena matriks itu homogen hingga kelipatan skalar, derajat kebebasannya adalah $6 - 1 = 5$ titik.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>E. Titik sirkular di tak hingga sebagai kunci memulihkan metrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap lingkaran di $\mathbb{R}^2$ melalui $I$ dan $J$, serta memahami pemulihan informasi metrik dari foto melalui bayangannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi titik sirkular di tak hingga: $I = [1 : i : 0]^T$ dan $J = [1 : -i : 0]^T$ di $\mathbb{CP}^2$</li>
<li>Bukti aljabar bahwa setiap lingkaran $(x-az)^2 + (y-bz)^2 = r^2 z^2$ melewati $I$ dan $J$</li>
<li>Konik dual absolut $C_\infty^* = I J^T + J I^T$ dan rumus Laguerre untuk sudut: $\theta = \frac{1}{2i}\ln(\ell_1, \ell_2; I, J)$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada koordinat kompleks, lingkaran $x^2 + y^2 + d xz + e yz + f z^2 = 0$ berpotongan dengan $\ell_\infty$ ($z=0$) di $x^2 + y^2 = 0 \implies [1 : \pm i : 0]$. Jadi, titik tetap $I$ dan $J$ invarian di bawah semua transformasi kesebangunan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji apakah transformasi menjaga bentuk lingkaran (kesebangunan):</p>
<ul>
<li>1. Terapkan matriks $H$ pada $I = [1:i:0]^T$ dan $J = [1:-i:0]^T$.</li>
<li>2. Jika $\{H I, H J\} = \{I, J\}$, maka $H$ memetakan setiap lingkaran menjadi lingkaran (transformasi kesebangunan).</li>
<li>3. Pada koreksi foto perspektif, identifikasi bayangan konik $C_\infty^*$ dari dua pasang garis tegak lurus untuk memulihkan sudut siku-siku dan lingkaran.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Uji matriks kesebangunan $H = \begin{pmatrix} 2 & 0 & 5 \\ 0 & 2 & -3 \\ 0 & 0 & 1 \end{pmatrix}$ pada $I = [1:i:0]^T$: $HI = [2 : 2i : 0]^T = [1 : i : 0]^T = I$. Sebaliknya, matriks regangan afin $A = \text{diag}(2, 1, 1)$ memetakan $I \mapsto [2 : i : 0]^T \neq I$, sehingga lingkaran menjadi elips bersumbu $2:1$.</p>
<ul>
<li>Latihan 1: Buktikan bahwa rotasi Euclid berpusat di asal sebesar sudut $\alpha$ memetakan $I$ ke $e^{-i\alpha}I$, sehingga mempertahankan $I$ dan $J$ sebagai titik homogen.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Menjembatani geometri projektif murni dengan kalibrasi kamera dan rektifikasi foto pada Bab 14–15.</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan invarian projektif sebelum teorema konfigurasi Desargues dan Pappus pada Bab 6–7.</p>
<h4>Kesalahan umum</h4>
<p>Mencari titik sirkular $I, J$ di bidang real $\mathbb{RP}^2$; keduanya hanya ada di $\mathbb{CP}^2$, meski efeknya pada matriks real $C_\infty^* = \text{diag}(1,1,0)$ tetap bernilai real.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.7; Richter-Gebert (2011), Bab 17.</p>
</details>

</details>
<details>
<summary><h2>Bab 6: Teorema Desargues</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Teorema Desargues (1648), perspektivitas dua segitiga terhadap titik dan garis, bukti 3D, serta implikasi aksiomatiknya.</p>

<details>
<summary><h3>A. Konfigurasi dua segitiga perspektif dari satu titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggambar $\triangle ABC$ dan $\triangle A'B'C'$ yang perspektif dari $O$, lalu menentukan tiga titik potong sisi bersesuaian.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Simpul bersesuaian $(A,A'), (B,B'), (C,C')$ dan pusat $O$</li>
<li>Sisi bersesuaian $(BC, B'C'), (CA, C'A'), (AB, A'B')$</li>
<li>Titik potong: $P = BC \cap B'C'$, $Q = CA \cap C'A'$, $R = AB \cap A'B'$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ perspektif dari $O$ jika $AA', BB', CC'$ konkuran di $O$. Keduanya perspektif dari garis $\ell$ jika $P, Q, R$ kolinear pada $\ell$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konstruksi konfigurasi Desargues:</p>
<ul>
<li>1. Pilih pusat $O$ dan tiga sinar berbeda.</li>
<li>2. Tempatkan $A, A'$, $B, B'$, dan $C, C'$ pada masing-masing sinar.</li>
<li>3. Perpanjang sisi bersesuaian ($AB$ dengan $A'B'$, $BC$ dengan $B'C'$, $CA$ dengan $C'A'$) untuk menandai $R, P, Q$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada bidang koordinat, pilih $O=(0,0)$ dan sinar sepanjang $x=0$, $y=0$, serta $y=x$. Letakkan $A=(1,0), B=(0,1), C=(2,2)$ lalu perbesar secara homotesis $2\times$: $A'=(2,0), B'=(0,2), C'=(4,4)$. Sisi $AB$ ($x+y=1$) dan $A'B'$ ($x+y=2$) sejajar, sehingga berpotongan di titik ideal $[1:-1:0]$. Demikian pula pasangan $(BC, B'C')$ dan $(CA, C'A')$; ketiga titik potong terletak pada garis $\ell_\infty$!</p>
<ul>
<li>Latihan 1: Ulangi dengan faktor skala berbeda pada ketiga sinar ($A'=(2,0), B'=(0,3), C'=(4,4)$), hitung $P, Q, R$, lalu verifikasi kolinearitasnya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas definisi dan konstruksi awal; bukti Teorema Desargues ada di Subbab 6.B–6.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pernyataan dan pembuktian Teorema Desargues.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memasangkan sisi yang tidak bersesuaian, seperti $AB$ dan $B'C'$. Kolinearitas hanya berlaku untuk tiga pasangan sisi yang berhadapan dengan simpul bersesuaian.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>B. Pernyataan lengkap Teorema Desargues dan kebalikannya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan Teorema Desargues dan membuktikan kebalikannya melalui dualitas atau konstruksi langsung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arah maju: perspektif dari titik $O$ $\implies$ perspektif dari garis $\ell$ (sumbu Desargues)</li>
<li>Arah balik: perspektif dari garis $\ell$ $\implies$ perspektif dari titik $O$</li>
<li>Swa-dualitas (*self-duality*): pertukaran 'titik' dan 'garis' menghasilkan kebalikan</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Desargues: Dalam $\mathbb{RP}^2$, segitiga $\triangle ABC$ dan $\triangle A'B'C'$ perspektif dari titik $O$ jika dan hanya jika perspektif dari garis $\ell$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kebalikan dapat diverifikasi langsung dari arah maju:</p>
<ul>
<li>1. Diketahui $P = BC \cap B'C'$, $Q = CA \cap C'A'$, $R = AB \cap A'B'$ kolinear pada $\ell$.</li>
<li>2. Misalkan $O = AA' \cap BB'$; tinjau $\triangle RAA'$ dan $\triangle QBB'$ yang perspektif dari $P$ (karena $RQ \cap \dots$ melalui $P$).</li>
<li>3. Terapkan arah maju pada kedua segitiga untuk menyimpulkan $O, C, C'$ kolinear.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dalam perspektif arsitektur, dua segitiga atap yang saling menjadi bayangan matahari (pusat di $\ell_\infty$) memiliki titik potong sisi bersesuaian pada satu garis cakrawala.</p>
<ul>
<li>Latihan 1: Tukar istilah 'titik' $\leftrightarrow$ 'garis' dan 'kolinear' $\leftrightarrow$ 'konkuran' dalam pernyataan Teorema Desargues, lalu bandingkan dengan kebalikannya.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menyajikan pernyataan dan kebalikan; bukti arah maju dibahas di Subbab 6.C dan 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan konfigurasi Subbab 6.A, bukti 3D di Subbab 6.C, dan dualitas di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Kebalikan tidak memerlukan bukti panjang tersendiri: dalam bidang projektif yang memenuhi arah maju, kebalikan merupakan pernyataan dual.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Richter-Gebert (2011), Bab 5.</p>
</details>

<details>
<summary><h3>C. Bukti elegan Teorema Desargues dalam ruang 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi bukti 3D dalam empat langkah dan menjelaskan keringkasannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tempatkan $\triangle ABC$ pada $\pi_1$ dan $\triangle A'B'C'$ pada $\pi_2 \neq \pi_1$ di $\mathbb{RP}^3$</li>
<li>Irisan $\ell = \pi_1 \cap \pi_2$ menjadi sumbu perspektivitas</li>
<li>$AA', BB', CC'$ menentukan bidang berpasangan; karena itu $AB$ dan $A'B'$ bertemu pada $\pi_1 \cap \pi_2$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan $\triangle ABC \subset \pi_1$ dan $\triangle A'B'C' \subset \pi_2$, dengan $\pi_1 \neq \pi_2$ di $\mathbb{RP}^3$ dan $AA', BB', CC'$ bertemu di $O \notin \pi_1, \pi_2$. Bidang $OAB$ memuat $AB \subset \pi_1$ dan $A'B' \subset \pi_2$, sehingga $R = AB \cap A'B' \in \pi_1 \cap \pi_2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Empat langkah bukti 3D:</p>
<ul>
<li>1. Karena $AA'$ dan $BB'$ berpotongan di $O$, keduanya menentukan bidang yang memuat $AB$ dan $A'B'$. Maka kedua garis itu berpotongan di $R$.</li>
<li>2. Karena $R \in AB \subset \pi_1$ dan $R \in A'B' \subset \pi_2$, maka $R$ terletak pada $\ell = \pi_1 \cap \pi_2$.</li>
<li>3. Dengan cara sama, $P = BC \cap B'C' \in \ell$ dan $Q = CA \cap C'A' \in \ell$; jadi $P, Q, R$ segaris.</li>
<li>4. Untuk kasus koplanar, proyeksikan konfigurasi 3D kembali ke bidang melalui titik pusat luar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bayangkan piramida berpuncak $O$ dengan alas $A'B'C'$ di lantai ($\pi_2$), diiris bidang miring $\pi_1$ hingga menghasilkan penampang $ABC$. Garis pertemuan kedua bidang memuat perpotongan ketiga pasang sisi segitiga.</p>
<ul>
<li>Latihan 1: Lengkapi langkah ke-4 untuk kasus koplanar. Jika $\triangle ABC$ dan $\triangle A'B'C'$ berada pada $\pi$, bagaimana memilih puncak $O_1, O_2$ di luar $\pi$ untuk mengangkatnya ke 3D lalu memproyeksikannya kembali?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada bukti sintetis 3D; bukti aljabar 2D dengan koordinat homogen dibahas di Subbab 6.D.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan geometri 2D dengan proyeksi 3D (Bab 13–14) serta menjelaskan kemunculan bidang non-Desarguesian (Subbab 6.F).</p>
<h4>Kesalahan umum</h4>
<p>Untuk segitiga yang sudah sebidang, sertakan proyeksi dari titik luar atau pengangkatan sementara agar bukti tetap berlaku.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>D. Bukti aljabar Teorema Desargues dengan koordinat homogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun bukti aljabar dengan memilih skala vektor homogen $\mathbf{a}, \mathbf{b}, \mathbf{c}$ secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kolinearitas $O, A, A'$ dinyatakan sebagai $\mathbf{o} = \alpha\mathbf{a} + \alpha'\mathbf{a}'$</li>
<li>Pilih skala sehingga $\mathbf{a} - \mathbf{a}' = \mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}' = \mathbf{o}$</li>
<li>Titik potong $P = \mathbf{b}-\mathbf{c}$, $Q = \mathbf{c}-\mathbf{a}$, $R = \mathbf{a}-\mathbf{b}$ memenuhi $P + Q + R = \mathbf{0}$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Skalakan vektor homogen $\mathbf{a}, \mathbf{b}, \mathbf{c}, \mathbf{a}', \mathbf{b}', \mathbf{c}'$ sehingga $\mathbf{a} - \mathbf{a}' = \mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}' = \mathbf{o}$. Maka $\mathbf{b} - \mathbf{c} = \mathbf{b}' - \mathbf{c}'$ ($P$), $\mathbf{c} - \mathbf{a} = \mathbf{c}' - \mathbf{a}'$ ($Q$), dan $\mathbf{a} - \mathbf{b} = \mathbf{a}' - \mathbf{b}'$ ($R$). Karena $P + Q + R = \mathbf{0}$, ketiganya bergantung linear dan kolinear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bukti menggunakan vektor homogen:</p>
<ul>
<li>1. Karena $O, A, A'$ segaris, $\mathbf{o}$ merupakan kombinasi linear $\mathbf{a}$ dan $\mathbf{a}'$. Serap koefisien ke vektornya agar $\mathbf{a} - \mathbf{a}' = \mathbf{o}$; lakukan hal sama untuk $B, B'$ dan $C, C'$.</li>
<li>2. Kurangkan $\mathbf{b} - \mathbf{b}' = \mathbf{c} - \mathbf{c}'$ untuk memperoleh $\mathbf{b} - \mathbf{c} = \mathbf{b}' - \mathbf{c}'$.</li>
<li>3. Vektor $\mathbf{p} = \mathbf{b} - \mathbf{c}$ berada pada $BC$ dan $B'C'$, sehingga mewakili $P$. Persamaan $\mathbf{p} + \mathbf{q} + \mathbf{r} = \mathbf{0}$ membuktikan $P, Q, R$ kolinear.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil $\mathbf{o} = (0,0,1)$, $\mathbf{a} = (1,0,2), \mathbf{a}' = (1,0,1)$ ($\mathbf{a}-\mathbf{a}'=\mathbf{o}$); $\mathbf{b} = (0,1,2), \mathbf{b}' = (0,1,1)$; $\mathbf{c} = (1,1,3), \mathbf{c}' = (1,1,2)$. Hitung $\mathbf{p} = \mathbf{b}-\mathbf{c} = (-1, 0, -1)$, $\mathbf{q} = \mathbf{c}-\mathbf{a} = (0, 1, 1)$, dan $\mathbf{r} = \mathbf{a}-\mathbf{b} = (1, -1, 0)$. Jumlahnya $(-1+0+1,\; 0+1-1,\; -1+1+0) = (0,0,0)$ — kolinear di garis $y + z = 0$ (atau $x + y + z = 0$? Cek: $(-1,0,-1)\to -1-1\neq 0$; garisnya adalah $x - y + z = 0$? $-1-0-1 \neq 0$; yang tepat $\mathbf{l} = \mathbf{p} \times \mathbf{q} = (1, 1, -1)$, yaitu $x + y - z = 0$: cek $(-1)+0-(-1)=0$, $0+1-1=0$, $1-1-0=0$!).</p>
<ul>
<li>Latihan 1: Ulangi verifikasi numerik dengan memilih $\mathbf{a}=(2,1,3), \mathbf{b}=(1,3,2), \mathbf{c}=(0,0,4)$ dan $\mathbf{o}=(1,1,1)$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Fokus pada bukti aljabar di atas $\mathbb{R}^3$, tanpa aljabar divisi tak komutatif (kuaternion).</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan bagaimana koordinat homogen Bab 3 membuktikan teorema klasik melalui tiga baris aljabar.</p>
<h4>Kesalahan umum</h4>
<p>Persamaan $\mathbf{p} + \mathbf{q} + \mathbf{r} = \mathbf{0}$ tidak berarti salah satu titik nol. Karena $P, Q, R$ tak nol, kombinasi linear nol dengan koefisien $1,1,1$ berarti ketiga vektor berada pada bidang 2D di $\mathbb{R}^3$ (garis di $\mathbb{RP}^2$).</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>E. Konfigurasi (10_3) Desargues dan simetri 10 titik – 10 garis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memetakan konfigurasi tersebut dan menunjukkan bahwa salah satu dari 10 titik dapat menjadi pusat perspektivitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi $(10_3, 10_3)$ memiliki titik $O, A, B, C, A', B', C', P, Q, R$ dan 10 garis</li>
<li>Tiap titik berada pada 3 garis; tiap garis memuat 3 titik</li>
<li>Kesepuluh titik setara dan dapat menjadi pusat Desargues bagi dua segitiga dari 6 titik lainnya</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Struktur insidensi $(10_3)$ dapat dilabeli dengan pasangan $\{i, j\} \subset \{1, 2, 3, 4, 5\}$ ($inom{5}{2} = 10$ titik) dan tiga unsur $\{i, j, k\}$ ($inom{5}{3} = 10$ garis). Titik terletak pada garis jika himpunannya terkandung di dalamnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pelabelan himpunan menunjukkan kesetaraan 10 titik:</p>
<ul>
<li>1. Labeli titik dengan pasangan $\{1,2\}, \dots, \{4,5\}$: $O = \{4,5\}$, $A = \{1,4\}, B = \{2,4\}, C = \{3,4\}$, $A' = \{1,5\}, B' = \{2,5\}, C' = \{3,5\}$, serta $P = \{2,3\}, Q = \{1,3\}, R = \{1,2\}$.</li>
<li>2. Tiap garis adalah himpunan 3 angka yang memuat 3 titik pasangan; misalnya $AA'O$ adalah $\{1,4,5\}$ dan $PQR$ adalah $\{1,2,3\}$.</li>
<li>3. Grup permutasi $S_5$ menukar label $1..5$ secara simetris, sehingga semua titik berperan seperti $O$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pilih $P = \{2,3\}$ sebagai pusat. Tiga garis yang melaluinya adalah $\{1,2,3\}$ ($PQR$), $\{2,3,4\}$ ($BCP$), dan $\{2,3,5\}$ ($B'C'P$). Segitiga pertama terdiri atas $\{1,2\}, \{2,4\}, \{2,5\}$ ($R, B, B'$), sedangkan segitiga kedua terdiri atas $\{1,3\}, \{3,4\}, \{3,5\}$ ($Q, C, C'$). Sumbu Desarguesnya ialah $\{1,4,5\}$ ($OAA'$)!</p>
<ul>
<li>Latihan 1: Dengan pelabelan $\{i,j\}$ di atas, tentukan dua segitiga dan garis sumbunya jika $A = \{1,4\}$ menjadi pusat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas struktur kombinatorial, bukan graf Petersen sebagai graf insidensi secara lengkap.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan simetri kombinatorial yang juga muncul dalam dualitas di Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap hanya $O$ sebagai pusat atau $\ell = PQR$ sebagai sumbu istimewa; semua titik dan garis setara secara projektif.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2 & 3; Richter-Gebert (2011), Bab 5.</p>
</details>

<details>
<summary><h3>F. Bidang non-Desarguesian dan makna aksiomatik Teorema Desargues</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan peran Teorema Desargues dalam mengoordinatisasi bidang projektif 2D dengan cincin pembagian (skew-field) dan menanamkannya di ruang 3D.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Desargues tak bergantung pada aksioma insidensi 2D (David Hilbert, 1899)</li>
<li>Bidang Moulton membengkokkan garis bergradien negatif di bawah sumbu $x$</li>
<li>Bidang Desarguesian $\iff$ dapat dikoordinatisasi dengan cincin pembagian (*division ring*) dan ditanam di $\mathbb{P}^3$</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidang Moulton memodifikasi bidang afin $\mathbb{R}^2$: garis bergradien negatif $m \lt 0$ berubah menjadi gradien $m/2$ saat memasuki $y \lt 0$. Perluasan projektifnya memenuhi aksioma insidensi, tetapi melanggar Teorema Desargues.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Menguji pelanggaran Desargues pada bidang Moulton:</p>
<ul>
<li>1. Atur dua segitiga agar sisi $AB$ dan $A'B'$ bergradien negatif, salah satunya melintasi $y=0$ dan tertekuk, sementara sisi lainnya tidak.</li>
<li>2. Sisi tertekuk menggeser $R$ menjauhi garis penghubung $PQ$.</li>
<li>3. Ruang projektif 3D memaksa Teorema Desargues (Subbab 6.C), tetapi pada 2D murni teorema itu perlu menjadi aksioma.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada perluasan projektif bidang Moulton, titik potong $P, Q, R$ dari dua segitiga perspektif pusat dapat gagal segaris jika sisi mengalami pembiasan gradien di $y=0$. Ini menunjukkan kemandirian Teorema Desargues dari aksioma insidensi 2D.</p>
<ul>
<li>Latihan 1: Mengapa bidang Moulton tetap memenuhi syarat 'setiap dua titik menentukan tepat satu garis' meskipun garis bergradien negatif patah di sumbu $x$?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Bab 6 ditutup dengan pengantar Teorema Pappus dan sifat komutatif perkalian di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan bukti 3D (Subbab 6.C) dengan fondasi aksiomatik geometri projektif.</p>
<h4>Kesalahan umum</h4>
<p>Aksioma insidensi 2D (Bab 1.D) tidak otomatis menjamin Teorema Desargues; bidang Moulton menunjukkan sebaliknya.</p>
<p><strong>Sumber:</strong> Casse (2006), Bab 6 (Non-Desarguesian Planes); Greenberg (1993), Bab 2.</p>
</details>

</details>
<details>
<summary><h2>Bab 7: Teorema Pappus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji Teorema Pappus, bukti projektif dan aljabarnya, implikasi Hessenberg, serta hubungannya dengan Teorema Pascal.</p>

<details>
<summary><h3>A. Konfigurasi enam titik pada dua garis dan garis Pappus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggambar segienam Pappus $AB'CA'BC'$ dan menentukan ketiga titik potong sisi berhadapannya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis acuan $\ell_1$ memuat $A,B,C$, sedangkan $\ell_2$ memuat $A',B',C'$.</li>
<li>Sisi bersilang segienam ialah $AB', B'C, CA', A'B, BC', C'A$.</li>
<li>Titik potong berhadapan: $P = AB' \cap A'B$, $Q = AC' \cap A'C$, $R = BC' \cap B'C$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Pappus menyatakan bahwa jika $A, B, C$ pada $\ell_1$ dan $A', B', C'$ pada garis berbeda $\ell_2$, maka $P = AB' \cap A'B$, $Q = AC' \cap A'C$, dan $R = BC' \cap B'C$ kolinear pada Garis Pappus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gambar dan periksa konfigurasi dengan langkah berikut:</p>
<ul>
<li>1. Gambar dua garis sembarang $\ell_1$ dan $\ell_2$.</li>
<li>2. Letakkan $A, B, C$ pada $\ell_1$ serta $A', B', C'$ pada $\ell_2$, dengan menghindari titik potong $\ell_1 \cap \ell_2$.</li>
<li>3. Hubungkan pasangan $AB'$ & $A'B \to P$, $AC'$ & $A'C \to Q$, dan $BC'$ & $B'C \to R$; periksa kelurusan titiknya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil $A=(1,0), B=(2,0), C=(4,0)$ pada sumbu $x$ ($\ell_1$) serta $A'=(0,1), B'=(0,2), C'=(0,3)$ pada sumbu $y$ ($\ell_2$). Garis $AB'$ ($2x+y=2$) dan $A'B$ ($x+2y=2$) berpotongan di $P = (2/3, 2/3)$. Garis $AC'$ ($3x+y=3$) dan $A'C$ ($x+4y=4$) berpotongan di $Q = (8/11, 9/11)$. Garis $BC'$ ($3x+2y=6$) dan $B'C$ ($x+2y=4$) berpotongan di $R = (1, 3/2)$. Memang, $BC'$ melalui $(2,0)$ dan $(0,3)$, sedangkan $B'C$ melalui $(0,2)$ dan $(4,0)$; pengurangan persamaan memberi $2x = 2 \implies x=1, y=3/2$. Kemiringan $PQ$ ialah $\frac{9/11 - 2/3}{8/11 - 2/3} = \frac{5/33}{2/33} = \frac{5}{2}$; kemiringan $PR$ ialah $\frac{3/2 - 2/3}{1 - 2/3} = \frac{5/6}{1/3} = \frac{5}{2}$. Jadi, ketiganya segaris dengan gradien $5/2$.</p>
<ul><li>Latihan 1: Ulangi verifikasi koordinat untuk garis $\ell_1$ ($y=0$) dan $\ell_2$ ($y=2$), dengan $A=(0,0), B=(1,0), C=(3,0)$ dan $A'=(0,2), B'=(2,2), C'=(3,2)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada konstruksi dan verifikasi dasar sebelum bukti formal pada Subbab 7.B.</p>
<h4>Keterkaitan</h4>
<p>Konfigurasi ini menjadi dasar perbandingan dengan Desargues pada Bab 6 dan Pascal pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih $AA', BB', CC'$; pasangan sisi berhadapan yang tepat ialah pasangan garis silang, seperti $AB'$ dan $A'B$.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Richter-Gebert (2011), Bab 5.</p>
</details>

<details>
<summary><h3>B. Bukti Teorema Pappus via perspektivitas dan koordinat homogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi bukti koordinat homogen serta memahami bukti sintetik menggunakan Teorema Dasar garis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bukti sintetik memakai proyeksi pada garis dan pemetaan titik melalui dua pusat.</li>
<li>Bukti aljabar memilih kerangka, misalnya $A=[1:0:0], B=[0:1:0], A'=[0:0:1], C=[1:1:0]$.</li>
<li>Komutativitas perkalian bilangan real menjadi kunci bukti aljabar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan $A=[1:0:0], B=[0:1:0], A'=[0:0:1], C'=[1:1:1]$ atau kerangka serupa, titik $C = [1:1:0]$ pada $AB$ dan $B' = [p:q:r]$ menghasilkan titik potong $P, Q, R$; determinan lenyap karena $ab = ba$ dalam $\mathbb{R}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kerangka bukti proyektif dan aljabarnya:</p>
<ul>
<li>1. Ambil $A, B, A'$ sebagai basis standar $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ dan tetapkan $C'$ sebagai $[1:1:1]$; alternatifnya, pilih $C$ pada $AB$ sebagai $[1:c:0]$ serta $B', C'$ pada $\ell_2$.</li>
<li>2. Hitung $P = (A \times B') \times (A' \times B)$, $Q = (A \times C') \times (A' \times C)$, dan $R = (B \times C') \times (B' \times C)$.</li>
<li>3. Evaluasi $\det([P, Q, R]) = 0$; suku $bc - cb$ saling meniadakan karena perkalian komutatif.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pilih $\ell_1 \cap \ell_2 = O = [0:0:1]$, $A=[1:0:0], A'=[0:1:0]$, serta $B=[1:0:b], C=[1:0:c], B'=[0:1:b'], C'=[0:1:c']$. Garis $AB'$ ialah $[0 : -b' : 1]$, sedangkan $A'B$ ialah $[-b : 0 : 1]$, sehingga $P = AB' \cap A'B = [b' : b : b b']$. Demikian pula $Q = [c' : c : c c']$. Garis $BC'$ melalui $[1:0:b]$ dan $[0:1:c']$, jadi $[-b : -c' : 1]$; garis $B'C$ ialah $[-c : -b' : 1]$. Maka $R = [-b:-c':1] \times [-c:-b':1] = (b'-c',\; b-c,\; bb'-cc') = (b'-c', b-c, bb'-cc')$. Karena $P - Q = (b'-c', b-c, bb'-cc') = R$, titik $P, Q, R$ segaris.</p>
<ul><li>Latihan 1: Verifikasi seluruh hasil kali silang pada contoh di atas langkah demi langkah.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bukti dibatasi pada medan komutatif $\mathbb{R}$ atau $\mathbb{C}$; cincin nonkomutatif disinggung pada Subbab 7.D.</p>
<h4>Keterkaitan</h4>
<p>Aljabar hasil kali silang pada Bab 3.C dihubungkan dengan komutativitas yang dijelaskan Teorema Hessenberg.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap bukti Pappus dapat memakai ruang 3D seperti Desargues; pembuktiannya mengandalkan komutativitas dalam geometri 2D.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5; Coxeter (2003), Bab 4.</p>
</details>

<details>
<summary><h3>C. Konfigurasi (9_3) Pappus dan dualitasnya</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengidentifikasi sembilan titik dan garis Pappus serta menyatakan Teorema Dual Pappus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konfigurasi $(9_3)$ memuat 9 titik ($A,B,C, A',B',C', P,Q,R$) dan 9 garis; masing-masing memuat atau melalui 3 unsur.</li>
<li>Konfigurasi memiliki tiga segitiga yang tersusun siklik.</li>
<li>Dalam bentuk dual, enam garis terbagi ke dua berkas titik $O_1, O_2$ dan tiga garis hubung konkuren.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi Pappus memiliki 9 titik dan 9 garis ($9 \times 3 = 27$ insidensi). Dual Teorema Pappus menyatakan: jika $a,b,c$ melalui $O_1$ dan $a',b',c'$ melalui $O_2$, maka garis $(a \cap b')(a' \cap b)$, $(a \cap c')(a' \cap c)$, dan $(b \cap c')(b' \cap c)$ berpotongan di satu titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun diagram dual dengan langkah berikut:</p>
<ul>
<li>1. Tandai dua pusat berbeda $O_1$ dan $O_2$, pengganti $\ell_1$ dan $\ell_2$.</li>
<li>2. Gambar tiga sinar $a, b, c$ dari $O_1$ serta $a', b', c'$ dari $O_2$.</li>
<li>3. Ambil $X_1 = a \cap b'$ dan $Y_1 = a' \cap b$, lalu tarik $p = X_1 Y_1$; ulangi untuk $q$ dan $r$, kemudian periksa konkurensinya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan $O_1 = [1:0:0]$ (berkas garis horizontal $y = k$) dan $O_2 = [0:1:0]$ (berkas garis vertikal $x = k'$), enam garis membentuk kisi $3\times 3$ persegi panjang. Tiga garis hasil pasangan silang pada kisi berpotongan di satu titik.</p>
<ul><li>Latihan 1: Daftarkan ke-9 titik dan ke-9 garis konfigurasi Pappus, lalu periksa setiap titik dilalui tepat 3 garis.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada kombinatorika $(9_3)$ dan dual langsung, bukan graf Levi Pappus.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi konfigurasi Desargues $(10_3)$ pada Bab 6.E dan menyiapkan dualitas Bab 8.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menghilangkan $\ell_1, \ell_2$ dan Garis Pappus dari hitungan 9 garis, sehingga hanya enam garis penghubung dihitung.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Richter-Gebert (2011), Bab 5.</p>
</details>

<details>
<summary><h3>D. Teorema Hessenberg: Pappus mengimplikasikan Desargues</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan hierarki Pappus $\implies$ Desargues $\implies$ Aksioma Insidensi dan makna aljabarnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Hessenberg (1905) menyatakan bahwa berlakunya Teorema Pappus menjamin Teorema Desargues.</li>
<li>Arah sebaliknya tidak berlaku: bidang Desarguesian non-Pappusian dapat dibangun di atas kuaternion $\mathbb{H}$.</li>
<li>Secara aljabar, bidang $\mathbb{P}^2$ atas medan komutatif ekuivalen dengan Pappus, sedangkan cincin pembagian berkaitan dengan Desargues.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Hierarki aksiomatiknya: **Medan Komutatif $\iff$ Teorema Pappus $\implies$ Teorema Desargues $\iff$ Cincin Pembagian (Skew-Field) $\implies$ Bidang Insidensi Umum**.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Sketsa konseptual bukti Hessenberg memakai segitiga tambahan:</p>
<ul>
<li>1. Ambil dua segitiga $\triangle ABC$ dan $\triangle A'B'C'$ yang perspektif dari $O$.</li>
<li>2. Susun segitiga perantara dengan memotong sisi melalui garis hubung tertentu, sehingga terbentuk konfigurasi Pappus.</li>
<li>3. Terapkan Teorema Pappus tiga kali untuk membuat titik potong sisi berhadapan $P, Q, R$ kolinear.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Bidang projektif atas kuaternion Hamilton $\mathbb{HP}^2$ memenuhi **Teorema Desargues** tetapi melanggar **Teorema Pappus**, sebab $i \cdot j = k \neq -k = j \cdot i$. Bidang tersebut dapat ditanam di ruang $\mathbb{HP}^3$.</p>
<ul><li>Latihan 1: Jelaskan mengapa bidang projektif berhingga $\mathbb{PG}(2,q)$ memenuhi Teorema Pappus jika Desargues berlaku, berdasarkan Teorema Wedderburn bahwa setiap cincin pembagian berhingga komutatif.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab menyajikan sketsa Hessenberg dan peta aljabar tanpa menguraikan seluruh kasus degenerasi pembuktiannya.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menyatukan Bab 6 dan Bab 7 dalam kerangka aksiomatik geometri projektif.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengira Desargues lebih kuat karena memerlukan ruang 3D; Pappus menuntut komutativitas yang lebih ketat.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Casse (2006), Bab 5–6.</p>
</details>

<details>
<summary><h3>E. Pappus sebagai kasus merosot Teorema Pascal pada dua garis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan segienam Pappus pada dua garis dengan segienam Pascal pada konik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konik merosot (*degenerate conic*) memenuhi $L_1(x,y,z) \cdot L_2(x,y,z) = 0$.</li>
<li>Segienam pada $\ell_1 \cup \ell_2$ memiliki simpul berselang-seling di kedua garis.</li>
<li>Pappus dipandang sebagai limit konik ketika hiperbola mendekati dua asimptotnya.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua garis $\ell_1$ dan $\ell_2$ memenuhi persamaan kuadrat homogen $(\mathbf{l}_1^T\mathbf{p})(\mathbf{l}_2^T\mathbf{p}) = 0$, sehingga membentuk konik merosot; Pappus menjadi batas Pascal saat hiperbola menuju asimptotnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pemetaan segienam Pappus ke kerangka Pascal:</p>
<ul>
<li>1. Ambil enam titik berurutan $(1, 2, 3, 4, 5, 6)$ pada hiperbola; titik ganjil $(1,3,5)$ mendekati $\ell_1$ dan titik genap $(2,4,6)$ mendekati $\ell_2$.</li>
<li>2. Tetapkan $1=A, 2=B', 3=C, 4=A', 5=B, 6=C'$.</li>
<li>3. Pasangan Pascal $(12 \cap 45)$, $(23 \cap 56)$, $(34 \cap 61)$ menjadi pasangan Pappus $(AB' \cap A'B)$, $(B'C \cap BC')$, $(CA' \cap C'A)$ pada Garis Pappus.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada hiperbola $xy = \varepsilon z^2$, saat $\varepsilon \to 0^+$, kurva merosot menjadi pasangan sumbu koordinat $xy = 0$ ($\ell_1: y=0$ dan $\ell_2: x=0$). Enam titik di hiperbola menghasilkan tiga titik potong sisi berhadapan yang tetap kolinear pada limit $\varepsilon \to 0$.</p>
<ul><li>Latihan 1: Beri label siklus 1–6 pada titik $A, B, C, A', B', C'$ dan verifikasi pasangan sisi berhadapan segienam $1-2-3-4-5-6$ sama dengan pasangan Teorema Pappus.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab menutup Bab 7 dan menjadi jembatan menuju konik penuh, Teorema Pascal dan Brianchon, pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Hubungan konik merosot ini mengaitkan Bab 7 dengan teori irisan kerucut pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih enam titik tanpa selang-seling; titik berurutan pada garis yang sama membuat sisi segienam berimpit dengannya.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 5 & 9; Coxeter (2003), Bab 8.</p>
</details>

</details>
<details>
<summary><h2>Bab 8: Dualitas titik dan garis</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan dualitas titik dan garis melalui aksioma, aljabar linear, serta transformasi korelasi.</p>

<details>
<summary><h3>A. Prinsip dualitas bidang projektif secara aksiomatik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan kamus dualitas dan menerjemahkan pernyataan insidensi menjadi pernyataan dual secara tepat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kamus dualitas: titik $\leftrightarrow$ garis, terletak pada $\leftrightarrow$ melalui, kolinear $\leftrightarrow$ konkuran, dan garis hubung $\leftrightarrow$ titik potong.</li>
<li>Metateorema dualitas diperoleh dari kesimetrian tiga aksioma $\mathbb{P}^2$.</li>
<li>Contoh konfigurasi dual ialah segitiga swa-dual serta kuadrangel lengkap $\leftrightarrow$ kuadrilateral lengkap.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena pertukaran istilah titik dan garis mempertahankan aksioma $\mathbb{P}^2$, setiap teorema $T$ yang terbukti memiliki dual $T^*$ yang juga benar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menerjemahkan teorema $T$ menjadi dualnya $T^*$:</p>
<ul>
<li>Ganti setiap kemunculan “titik” dengan “garis” dan sebaliknya.</li>
<li>Ubah “titik $A$ dan $B$ dihubungkan oleh garis $\ell$” menjadi “garis $a$ dan $b$ berpotongan di titik $L$”.</li>
<li>Ganti “kolinear” dengan “konkuran”, serta “kuadrangel” dengan “kuadrilateral”.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: “Tiga titik $P, Q, R$ yang dibentuk oleh perpotongan tiga pasang sisi berhadapan dari kuadrangel lengkap tidak pernah kolinear (di $\mathbb{RP}^2$)” berdual menjadi: “Tiga garis $p, q, r$ yang menghubungkan tiga pasang titik sudut berhadapan dari kuadrilateral lengkap tidak pernah konkuran”.</p>
<ul><li>Latihan 1: Tuliskan dual definisi “sebuah berkas garis adalah himpunan semua garis yang melalui satu titik tetap $O$”.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dualitas bidang 2D ($\mathbb{RP}^2$); di ruang 3D ($\mathbb{RP}^3$), titik berpasangan dengan bidang dan garis dengan garis.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini merangkum pengamatan dualitas pada Bab 2.D, Bab 6.B, dan Bab 7.C menjadi satu prinsip umum.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menukar konsep metrik seperti jarak atau sudut: dualitas projektif berlaku bagi insidensi, projektivitas, dan konik.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2–3; Casse (2006), Bab 3.</p>
</details>

<details>
<summary><h3>B. Dualitas aljabar melalui hasil kali skalar dan ruang dual</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan kesetaraan aljabar titik $\mathbf{p} \in \mathbb{RP}^2$ dan garis $\mathbf{l} \in (\mathbb{RP}^2)^*$ serta mengenali titik sebagai selubung berkas garis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ruang vektor $V = \mathbb{R}^3$ mewakili titik, sedangkan ruang fungsional linear $V^*$ mewakili garis.</li>
<li>Persamaan insidensi bersifat simetris: $\mathbf{l}^T \mathbf{p} = \mathbf{p}^T \mathbf{l} = 0$.</li>
<li>Persamaan garis dalam koordinat titik berpadanan dengan persamaan titik dalam koordinat garis.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di $\mathbb{RP}^2$, titik $\mathbf{p}_0 = [x_0:y_0:z_0]^T$ juga mewakili himpunan garis $\mathbf{l} = [a:b:c]^T$ yang memenuhi $x_0 a + y_0 b + z_0 c = 0$ di ruang dual.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan langkah simetris berikut untuk bekerja dalam ruang titik maupun ruang dual garis:</p>
<ul>
<li>Nyatakan masalah insidensi sebagai matriks vektor $3$-komponen tanpa membedakan jenis objek.</li>
<li>Gunakan operasi $\times$ untuk garis hubung dua titik maupun titik potong dua garis.</li>
<li>Gunakan $\det([\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3]) = 0$ untuk menguji kolinearitas tiga titik atau konkurensi tiga garis.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titik $[2 : -1 : 1]^T$ dalam ruang garis dinyatakan oleh $2a - b + c = 0$. Garis $[1:2:0]^T$, $[0:1:1]^T$, dan $[1:1:-1]^T$ semuanya memenuhi persamaan itu, sehingga konkuran di titik $[2:-1:1]^T$.</p>
<ul><li>Latihan 1: Carilah titik temu berkas garis yang memenuhi persamaan dual $3a + 4b - 5c = 0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dualitas aljabar $\mathbb{R}^3$ tanpa mengembangkan aljabar tensor eksterior $\Lambda^k V$.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan fondasi aljabar bagi dualitas Subbab 8.A serta korelasi dan polaritas pada Subbab 8.C–D.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mentransformasikan koefisien garis $\mathbf{l} = [a:b:c]^T$ seperti $\mathbf{p}$ dengan $H$; ruang dual mengharuskan transformasi $H^{-T}$.</p>
<p><strong>Sumber:</strong> Hartley &amp; Zisserman (2004), Bab 2; Richter-Gebert (2011), Bab 3.</p>
</details>

<details>
<summary><h3>C. Korelasi dan polaritas sebagai pemetaan titik ke garis</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan kolineasi (titik $\to$ titik) dari korelasi (titik $\to$ garis) serta menguji involusi polaritas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Korelasi berbentuk $\mathbf{l} = A\mathbf{p}$ dengan matriks tak singular $A \in GL(3,\mathbb{R})$.</li>
<li>Komposisi dua korelasi menghasilkan kolineasi.</li>
<li>Polaritas adalah korelasi involutif: $\mathbf{p}$ berada pada $A\mathbf{q}$ jika dan hanya jika $\mathbf{q}$ berada pada $A\mathbf{p}$; syaratnya $A^T = A$ atau $A^T = -A$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pemetaan $\kappa: \mathbb{RP}^2 \to (\mathbb{RP}^2)^*$ berbentuk $\mathbf{l} = A\mathbf{p}$ disebut polaritas jika dan hanya jika $\kappa^2 = \text{id}$; pada dimensi 2 ($3\times 3$, determinan tak nol), involusi mengharuskan $A^T = A$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji matriks korelasi $A$ dan konik insidensinya sebagai berikut:</p>
<ul>
<li>Periksa apakah $A$ simetris ($A^T = A$); jika ya, $A$ mendefinisikan polaritas.</li>
<li>Titik swa-konjugat, yakni titik pada garis polarnya sendiri, memenuhi $\mathbf{p}^T A \mathbf{p} = 0$.</li>
<li>Jika terdapat solusi real tak trivial (nilai eigen $A$ berbeda tanda), titik swa-konjugat membentuk irisan kerucut real.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Matriks $A = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; -1 \end{pmatrix}$ simetris dan mendefinisikan polaritas lingkaran satuan: $\mathbf{p} = [x:y:z]^T$ dipetakan ke garis polar $[x : y : -z]^T$. Titik swa-konjugat memenuhi $x^2 + y^2 - z^2 = 0$ (lingkaran satuan itu sendiri!). Sebaliknya, $B = \begin{pmatrix} 1 &amp; 0 &amp; 0 \\ 0 &amp; 1 &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{pmatrix}$ adalah polaritas eliptik tanpa titik swa-konjugat real ($x^2+y^2+z^2=0$).</p>
<ul><li>Latihan 1: Hitung garis polar titik $(3, 4)$ terhadap polaritas $A = \text{diag}(1, 1, -1)$ dan verifikasi bahwa garis polar melalui $(0,0)$ hanya bila titiknya di tak hingga.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada korelasi dan polaritas di $\mathbb{RP}^2$; selubung garis singgung konik dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan kutub–polar Bab 5.D dengan kerangka dualitas sebelum pembahasan Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap korelasi tak simetris ($A^T \neq A$) memiliki hubungan timbal balik; sifat itu berlaku pada polaritas ($A^T = A$).</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 6; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>D. Dual kurva: konik titik versus konik garis (selubung garis singgung)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan persamaan konik garis $C^* = C^{-1}$ (atau adjugate $C$) dan menguji garis singgung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konik titik (*point conic*) memenuhi $\mathbf{p}^T C \mathbf{p} = 0$.</li>
<li>Konik garis (*line conic* / *dual conic*) memenuhi $\mathbf{l}^T C^* \mathbf{l} = 0$, dengan $C^* = \operatorname{adj}(C)$ (sebanding $C^{-1}$ bila tak singular).</li>
<li>Garis $\mathbf{l}$ menyinggung konik $C$ jika $\mathbf{l}^T C^{-1} \mathbf{l} = 0$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis $\mathbf{l}$ menyinggung konik tak singular $C$ di titik $\mathbf{p}$ jika $\mathbf{l} = C\mathbf{p}$ dan $\mathbf{p}^T C \mathbf{p} = 0$. Substitusi $\mathbf{p} = C^{-1}\mathbf{l}$ menghasilkan $\mathbf{l}^T C^{-1} \mathbf{l} = 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji garis singgung dan memperoleh titik singgung:</p>
<ul>
<li>Hitung $C^* = C^{-1}$ atau $\operatorname{adj}(C)$ untuk menghindari pecahan.</li>
<li>Uji garis $\mathbf{l}$ dengan $S = \mathbf{l}^T C^* \mathbf{l}$; jika $S = 0$, garis menyinggung konik.</li>
<li>Titik singgungnya diberikan oleh $\mathbf{p} = C^* \mathbf{l}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Lingkaran satuan $C = \text{diag}(1, 1, -1)$ memiliki $C^* = C^{-1} = \text{diag}(1, 1, -1)$. Uji garis $x + y - \sqrt{2}z = 0$ ($\mathbf{l} = [1 : 1 : -\sqrt{2}]^T$): $\mathbf{l}^T C^* \mathbf{l} = 1^2 + 1^2 - (\sqrt{2})^2 = 0$ (menyinggung!). Titik singgungnya $\mathbf{p} = C^* \mathbf{l} = [1 : 1 : \sqrt{2}]^T = (1/\sqrt{2}, 1/\sqrt{2})$.</p>
<ul><li>Latihan 1: Tentukan matriks konik garis $C^*$ untuk elips $\frac{x^2}{4} + \frac{y^2}{9} - z^2 = 0$, lalu uji apakah garis $3x + 4y - 10z = 0$ menyinggung elips tersebut.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas dualitas konik derajat dua; dual kurva berderajat lebih tinggi hanya disinggung.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyediakan alat untuk membuktikan Teorema Brianchon sebagai dual Teorema Pascal pada Bab 9.</p>
<h4>Kesalahan umum</h4>
<p>Persamaan $\mathbf{l}^T C^* \mathbf{l} = 0$ menyatakan garis singgung penyelubung konik, bukan sekumpulan titik.</p>
<p><strong>Sumber:</strong> Hartley &amp; Zisserman (2004), Bab 2; Brannan, Esplen, &amp; Gray (2012), Bab 4.</p>
</details>

<details>
<summary><h3>E. Contoh berpasangan: Menara segitiga dan dualitas konstruksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengubah konstruksi titik sulit, seperti titik potong di luar kertas, menjadi konstruksi garis dual atau menyelesaikannya dengan sifat dual.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Menerjemahkan masalah konstruksi titik menjadi masalah konstruksi garis.</li>
<li>Menggunakan konfigurasi dual atau Desargues untuk melukis garis melalui titik $P$ dan titik potong jauh.</li>
<li>Menggunakan dualitas untuk memperoleh lebih banyak teorema dengan usaha lebih sedikit.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konfigurasi garis yang berpotongan di luar bidang gambar dapat ditangani dengan segitiga perspektif Desargues; pusat dan sisi dipilih di dalam kanvas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur berikut merangkum konstruksi “titik potong di luar kertas” menggunakan Desargues:</p>
<ul>
<li>Diberikan garis $\ell_1, \ell_2$ yang berpotongan di titik $X$ di luar kertas, serta titik $P$ di dalamnya.</li>
<li>Bentuk segitiga $\triangle PAB$ dengan $A \in \ell_1$ dan $B \in \ell_2$, lalu segitiga kedua $\triangle P'A'B'$ dengan $A' \in \ell_1, B' \in \ell_2$. Atur $PA \parallel P'A'$? Lebih umum, buat $AA'$ dan $BB'$ pada $\ell_1, \ell_2$, lalu pilih sumbu $\ell$ sehingga sisi $AB$ dan $A'B'$ berpotongan di $R \in \ell$.</li>
<li>Garis $PP'$ (dengan $P' = Q P$? Tepatnya, pilih sumbu $\ell$, cari $R = AB \cap A'B'$, lalu tarik garis $R$ atau pilih $P'$ pada garis melalui $P$ dan pusatnya) dipaksa melalui $X = \ell_1 \cap \ell_2$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk menarik garis dari $P$ menuju $\ell_1 \cap \ell_2 = X$ yang jauh, pilih $\triangle PAB$, dengan $A \in \ell_1, B \in \ell_2$, lalu pilih $A' \in \ell_1, B' \in \ell_2$. Perpanjang $AB$ dan $A'B'$ hingga bertemu di $R$. Tarik sumbu $\ell_{\text{sumbu}}$ melalui $R$ dan potongkan dengan $PA$ di $Q_1$ serta $PB$ di $Q_2$. Tarik $A'Q_1$ dan $B'Q_2$ hingga berpotongan di $P'$. Menurut kebalikan Teorema Desargues, sisi-sisi segitiga bertemu pada satu garis, sehingga $PP'$ memotong $\ell_1 = AA'$ dan $\ell_2 = BB'$ di titik yang sama, yaitu $X$.</p>
<ul><li>Latihan 1: Uji konstruksi Desargues dengan koordinat: $\ell_1: y=0{,}1x$, $\ell_2: y=-0{,}1x + 2$ (berpotongan di $X=(10, 1)$), dan $P=(0, 1)$, seluruh konstruksi di dalam kotak $x \in [0, 3]$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengakhiri Bab 8 dengan dualitas dan Desargues sebelum pembahasan teori konik pada Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan Teorema Desargues (Bab 6) dengan teknik gambar perspektif (Bab 11–12).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menaksir kemiringan garis menuju titik hilang secara visual; konstruksi Desargues menjamin ketepatan proyektif dengan penggaris.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 2; Richter-Gebert (2011), Bab 4–5.</p>
</details>

</details>
<details>
<summary><h2>Bab 9: Konik dalam pandangan projektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan elips, parabola, dan hiperbola di $\mathbb{RP}^2$, mengklasifikasikannya melalui $\ell_\infty$, serta membahas Pascal dan Brianchon.</p>

<details>
<summary><h3>A. Penyatuan elips, parabola, dan hiperbola pada bidang projektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan ekuivalensi elips, parabola, dan hiperbola melalui homografi $PGL(3,\mathbb{R})$ serta mengklasifikasikannya berdasarkan $\ell_\infty$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bentuk kanonik konik tak merosot di $\mathbb{RP}^2$: $X^2 + Y^2 - Z^2 = 0$.</li>
<li>Klasifikasi menurut perpotongan dengan $\ell_\infty$ ($Z=0$): 0 titik (Elips), 1 titik singgung (Parabola), 2 titik berbeda (Hiperbola).</li>
<li>Transformasi eksplisit dari lingkaran $x^2+y^2=z^2$ menjadi parabola $y z = x^2$ atau hiperbola $xy = z^2$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setiap konik real tak merosot di $\mathbb{RP}^2$ ekuivalen projektif dengan $X^2 + Y^2 - Z^2 = 0$. Jenis afinnya ditentukan diskriminan submatriks kiri atas $C_{2\times 2}$: $\det(C_{2\times 2}) \gt 0$ (elips, $0$ titik di $\ell_\infty$), $= 0$ (parabola, $1$ titik di $\ell_\infty$), dan $\lt 0$ (hiperbola, $2$ titik di $\ell_\infty$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengklasifikasikan konik homogen $Ax^2 + Bxy + Cy^2 + Dxz + Eyz + Fz^2 = 0$:</p>
<ul>
<li>1. Susun matriks simetris $3\times 3$ dan pastikan $\det(C) \neq 0$ agar konik tak merosot.</li>
<li>2. Tetapkan $z = 0$ untuk memperoleh perpotongan dengan $\ell_\infty$: $Ax^2 + Bxy + Cy^2 = 0$.</li>
<li>3. Hitung $\Delta = B^2 - 4AC$: $\Delta \lt 0$ (elips), $\Delta = 0$ (parabola), $\Delta \gt 0$ (hiperbola).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran $x^2 + y^2 - z^2 = 0$, substitusi $X = x, Y = \frac{y-z}{2}, Z = \frac{y+z}{2}$ mengubah $x^2 + (Y+Z)^2 - (Z-Y)^2 = 0 \implies x^2 + 4YZ = 0$, atau setelah menukar $y \leftrightarrow z$ diperoleh parabola $y z = x^2$! Secara geometris, memiringkan bidang gambar pada kerucut menghasilkan parabola saat $\ell_\infty$ menyinggung konik di $[0:1:0]$, atau hiperbola saat garis itu memotongnya di dua titik.</p>
<ul><li>Latihan 1: Tentukan titik potong hiperbola $x^2 - 4y^2 - z^2 = 0$ dengan garis di tak hingga $z = 0$ dan hubungkan hasilnya dengan kedua asimtotnya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada konik real tak merosot; konik imajiner $x^2+y^2+z^2=0$ dan konik merosot hanya menjadi pembanding.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas teori invarian konik Bab 5.C–D menuju klasifikasi lengkap irisan kerucut.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap parabola terbuka secara mutlak; di $\mathbb{RP}^2$, parabola tertutup dan menyinggung garis di tak hingga pada satu titik.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>B. Konstruksi konik projektif menurut Steiner (dua berkas garis)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengonstruksi titik-titik konik melalui titik acuan $P$ dan $Q$ menggunakan projektivitas antara dua berkas garis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi Steiner: titik-titik $g \cap \tau(g)$ bagi projektivitas $\tau$ antara berkas garis berpusat di $P$ dan $Q$.</li>
<li>Jika $\tau$ perspektif (garis $PQ$ dipetakan ke dirinya), lokus merosot menjadi satu garis lurus dan $PQ$.</li>
<li>Konstruksi Steiner menentukan secara unik konik melalui 5 titik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua titik berbeda $P, Q$ dan projektivitas non-perspektif $\tau$ dari berkas garis di $P$ ke berkas di $Q$, lokus $\{g \cap \tau(g)\}$ adalah konik tak merosot melalui $P$ dan $Q$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk melukis titik ke-6 konik melalui 5 titik $P, Q, A, B, C$:</p>
<ul>
<li>1. Tetapkan $P$ dan $Q$ sebagai pusat berkas sinar.</li>
<li>2. Proyeksi $P(A,B,C)$ dan $Q(A,B,C)$ menentukan projektivitas $\tau$ secara unik karena tiga pasang garis menentukan projektivitas.</li>
<li>3. Pilih sinar baru $g$ melalui $P$, tentukan bayangannya $\tau(g)$ melalui $Q$ dengan komposisi dua perspektivitas, lalu tandai $D = g \cap \tau(g)$ pada konik.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil $P=(0,0)$ dan $Q=(1,0)$, dengan berkas melalui $P$ bergradien $m$ ($y = mx$) dan berkas melalui $Q$ menurut aturan $y = \frac{1}{m}(x - 1)$? Tepatnya $(m) \mapsto (-1/m)$ (sudut siku-siku!). Titik potong $y=mx$ dan $y = -\frac{1}{m}(x-1)$ memenuhi $x(x-1) + y^2 = 0$, yakni lingkaran berdiameter $PQ$!</p>
<ul><li>Latihan 1: Ulangi contoh dengan aturan $\tau(m) = 2m$ (gradien berkas $Q$ dua kali gradien berkas $P$) dan identifikasi jenis koniknya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada konstruksi Steiner untuk konik titik; bentuk dualnya, konik garis dari dua deret titik projektif, hanya dibandingkan singkat.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi ini menjadi dasar konseptual Teorema Pascal (Subbab 9.C) dan Teorema Chasles (Bab 5.D).</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih pasangan garis $PQ$ yang dipetakan pada dirinya oleh $\tau$; perspektivitas membuat lokus merosot menjadi garis $PQ$ dan satu garis lurus lain.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>C. Teorema Segienam Mistik Pascal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan Teorema Pascal untuk menentukan garis singgung konik dan membuktikan kolinearitas dalam beragam susunan titik.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enam titik berurut $1, 2, 3, 4, 5, 6$ pada konik tak merosot, dalam urutan apa pun.</li>
<li>Titik potong sisi berhadapan: $P = 12 \cap 45$, $Q = 23 \cap 56$, $R = 34 \cap 61$.</li>
<li>Garis Pascal memuat $P, Q, R$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Pascal menyatakan bahwa untuk enam titik $P_1, P_2, P_3, P_4, P_5, P_6$ pada satu konik, titik potong $(P_1 P_2 \cap P_4 P_5)$, $(P_2 P_3 \cap P_5 P_6)$, dan $(P_3 P_4 \cap P_6 P_1)$ terletak pada satu garis, yaitu Garis Pascal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kasus limit Teorema Pascal memungkinkan garis singgung di $P_1$ dilukis hanya dengan penggaris:</p>
<ul>
<li>1. Dari 5 titik $P_1, P_2, P_3, P_4, P_5$ pada konik, buat $P_6 \to P_1$ sehingga $P_6 P_1$ menjadi garis singgung di $P_1$.</li>
<li>2. Hitung $P = P_1 P_2 \cap P_4 P_5$ dan $Q = P_2 P_3 \cap P_5 P_1$.</li>
<li>3. Tarik Garis Pascal $PQ$, potongkan dengan $P_3 P_4$ untuk memperoleh $R$; garis $P_1 R$ adalah garis singgung konik di $P_1$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran $x^2+y^2=25$, ambil 6 titik: $P_1=(5,0), P_2=(4,3), P_3=(0,5), P_4=(-3,4), P_5=(-5,0), P_6=(0,-5)$. Sisi $P_1 P_2$ ($3x+y=15$) dan $P_4 P_5$ ($2x-y=-10$) berpotongan di $P = (1, 12)$. Sisi $P_2 P_3$ ($x+2y=10$) dan $P_5 P_6$ ($x+y=-5$) berpotongan di $Q = (-20, 15)$. Sisi $P_3 P_4$ ($x-3y=-15$) dan $P_6 P_1$ ($x-y=5$) berpotongan di $R = (15, 10)$. Kemiringan $PQ$: $\frac{15-12}{-20-1} = -\frac{1}{7}$; kemiringan $PR$: $\frac{10-12}{15-1} = -\frac{1}{7}$. Ketiganya segaris pada $x + 7y = 85$!</p>
<ul><li>Latihan 1: Verifikasi seluruh koordinat $P, Q, R$ pada contoh lingkaran tersebut.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada Teorema Pascal dan konstruksi garis singgung; bentuk dualnya dibahas dalam Subbab 9.D.</p>
<h4>Keterkaitan</h4>
<p>Teorema Pascal menggeneralisasi Teorema Pappus (Bab 7.E) dari konfigurasi dua garis menjadi konik mulus.</p>
<h4>Kesalahan umum</h4>
<p>Enam titik tidak harus berurutan mengelilingi elips; Teorema Pascal berlaku untuk sembarang permutasi urutan enam titik konik.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Brannan, Esplen, & Gray (2012), Bab 4.</p>
</details>

<details>
<summary><h3>D. Teorema Brianchon sebagai dual Teorema Pascal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan Brianchon sebagai dual Pascal dan menggunakannya untuk membuktikan konkurensi tiga diagonal segienam.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Enam garis singgung $t_1, t_2, t_3, t_4, t_5, t_6$ menyelimuti konik.</li>
<li>Titik sudut segienam luar: $V_{12} = t_1 \cap t_2, \dots, V_{61} = t_6 \cap t_1$.</li>
<li>Diagonal utama $V_{12}V_{45}$, $V_{23}V_{56}$, dan $V_{34}V_{61}$ berkonkurensi di Titik Brianchon.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Brianchon menyatakan bahwa jika enam sisi segienam menyinggung satu konik tak merosot, tiga diagonal yang menghubungkan pasangan titik sudut berhadapan berpotongan di satu titik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Teorema Brianchon diperoleh langsung melalui Prinsip Dualitas:</p>
<ul>
<li>1. Ganti “6 titik pada konik titik” (Pascal) dengan “6 garis singgung pada konik garis”.</li>
<li>2. Ganti “garis sisi hubung $P_i P_{i+1}$” dengan “titik sudut potong $t_i \cap t_{i+1}$”.</li>
<li>3. Ganti “3 titik potong sisi berhadapan kolinear” dengan “3 garis hubung sudut berhadapan konkuren”.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ambil enam garis singgung lingkaran $x^2+y^2=1$ dengan sudut $0^\circ, 45^\circ, 90^\circ, 150^\circ, 210^\circ, 270^\circ$. Segienam tak beraturan dan tidak simetris yang terbentuk tetap memiliki tiga diagonal utama yang berpotongan di satu titik.</p>
<ul><li>Latihan 1: Gunakan kasus limit Teorema Brianchon ketika dua garis singgung berdekatan menyatu (tersisa 5 garis singgung) untuk menemukan titik singgung pada salah satu sisi segilima luar hanya dengan penggaris.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup pasangan teorema Pascal–Brianchon sebelum penerapan sifat kutub–polar pada Subbab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Teorema Brianchon memperlihatkan penerapan Prinsip Dualitas Bab 8 pada geometri konik.</p>
<h4>Kesalahan umum</h4>
<p>Titik Brianchon tidak selalu pusat elips atau lingkaran; titik itu berimpit dengan pusat hanya jika ketiga pasang sisi berhadapan sejajar.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 8; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>E. Kutub, garis polar, dan segitiga swa-polar terhadap konik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu melukis garis polar suatu titik dan kutub suatu garis terhadap konik menggunakan penggaris tanpa aljabar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi polar titik $P$: tarik dua tali busur $PAB$ dan $PCD$, lalu hubungkan titik diagonal kuadrangel $ABCD$.</li>
<li>Sifat timbal balik (*La Hire*): $Q \in \text{polar}(P) \iff P \in \text{polar}(Q)$.</li>
<li>Segitiga swa-polar memiliki setiap titik sudut sebagai kutub sisi yang berhadapan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada konik $C$, dua sekant melalui $P$ memotong konik di $A, B$ dan $C, D$. Titik diagonal lainnya $Q = AC \cap BD$ dan $R = AD \cap BC$ menentukan garis $QR$ sebagai polar $P$; $\triangle PQR$ membentuk segitiga swa-polar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk melukis polar dan garis singgung dari titik luar $P$ hanya dengan penggaris:</p>
<ul>
<li>1. Tarik dua garis melalui $P$, masing-masing memotong konik di dua titik ($A, B$ dan $C, D$).</li>
<li>2. Gambar $Q = AC \cap BD$ dan $R = AD \cap BC$; garis $QR$ adalah polar $P$.</li>
<li>3. Jika $P$ di luar konik, tandai perpotongan polar $QR$ dengan konik sebagai $T_1, T_2$; garis $PT_1$ dan $PT_2$ adalah garis singgung dari $P$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran $x^2+y^2=25$, ambil $P=(10,0)$ dan dua sekant simetris. Garis $y=0$ memotong lingkaran di $A=(5,0), B=(-5,0)$; garis miring lain memotongnya di $C=(4,3), D=(-12/5, \dots)$. Garis polar yang terbentuk selalu $10x - 25 = 0 \implies x = 2{,}5$, memotong lingkaran di $(2{,}5, \pm 2{,}5\sqrt{3})$, yaitu dua titik singgungnya!</p>
<ul><li>Latihan 1: Buktikan dengan sifat harmonik bahwa garis polar $QR$ membagi secara harmonik setiap tali busur melalui $P$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 9 dengan menghubungkan kuadrangel lengkap (Bab 2.D) dan konik menuju rasio silang pada Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Materi ini menjadi pengantar langsung bagi sekawan harmonik pada Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Polar tidak selalu berada di luar konik; polar tak memotong konik jika kutub $P$ berada di dalam, seperti pusat elips yang polarnya $\ell_\infty$.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Coxeter (2003), Bab 6.</p>
</details>

</details>
<details>
<summary><h2>Bab 10: Rasio silang dan maknanya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, permutasi, sekawan harmonik, serta penerapan rasio silang pada konik, foto, dan visi komputer.</p>

<details>
<summary><h3>A. Definisi rasio silang empat titik kolinear</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio silang titik segaris atau garis konkuren, serta memeriksa invariansinya terhadap perubahan parameter.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rumus afin 1D: $(A,B; C,D) = \frac{(a-c)(b-d)}{(b-c)(a-d)}$ untuk koordinat $a,b,c,d$.</li>
<li>Rumus determinan homogen 2D: $\frac{\det[\mathbf{a},\mathbf{c}]\det[\mathbf{b},\mathbf{d}]}{\det[\mathbf{b},\mathbf{c}]\det[\mathbf{a},\mathbf{d}]}$ pada $\mathbb{RP}^1$.</li>
<li>Untuk empat garis konkuren, rumus sinusnya: $\frac{\sin\angle(\ell_1,\ell_3)\sin\angle(\ell_2,\ell_4)}{\sin\angle(\ell_2,\ell_3)\sin\angle(\ell_1,\ell_4)}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk empat titik berbeda pada garis, $x_1, x_2, x_3, x_4 \in \mathbb{R}$, definisikan $[x_1, x_2; x_3, x_4] = \frac{(x_1 - x_3)(x_2 - x_4)}{(x_2 - x_3)(x_1 - x_4)}$. Jika $x_4 = \infty$, hasilnya $\frac{x_1-x_3}{x_2-x_3}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung rasio silang empat titik kolinear dengan langkah berikut:</p>
<ul>
<li>1. Pilih sumbu koordinat 1D sepanjang garis.</li>
<li>2. Pertahankan urutan pasangan $(1, 2)$ dan $(3, 4)$.</li>
<li>3. Hitung selisih bertanda $(x_1-x_3), (x_2-x_4), (x_2-x_3), (x_1-x_4)$, lalu bagi hasil kali pembilang dengan penyebut.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $A=0, B=3, C=1, D=6$, diperoleh $(0,3; 1,6) = \frac{(0-1)(3-6)}{(3-1)(0-6)} = \frac{(-1)(-3)}{(2)(-6)} = \frac{3}{-12} = -\frac{1}{4}$. Jika $D = \infty$, nilainya $\frac{0-1}{3-1} = -\frac{1}{2}$.</p>
<ul>
<li>Latihan 1: Hitung $(A, B; C, D)$ untuk $A = (1, 2), B = (3, 6), C = (2, 4), D = (5, 10)$ memakai koordinat $x$ saja, lalu ulangi dengan koordinat $y$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas definisi dan hitungan dasar; permutasi serta sekawan harmonik dibahas pada Subbab 10.B–10.C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengembangkan pengenalan Bab 5.B menjadi alat hitung utama Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengganti selisih bertanda $(x_i - x_j)$ dengan jarak mutlak $|x_i - x_j|$, karena tanda membedakan urutan titik.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 3; Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>B. Enam nilai rasio silang akibat permutasi empat titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan nilai rasio silang setelah permutasi titik, tanpa menghitung ulang dari awal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat permutasi invarian (Klein four-group $V_4$): $(A,B;C,D) = (B,A;D,C) = (C,D;A,B) = (D,C;B,A) = \lambda$.</li>
<li>Enam nilai: $\lambda,\; \frac{1}{\lambda},\; 1-\lambda,\; \frac{1}{1-\lambda},\; \frac{\lambda-1}{\lambda},\; \frac{\lambda}{\lambda-1}$.</li>
<li>Kasus khusus: harmonik ($\lambda = -1$, hanya 3 nilai: $-1, 2, 1/2$) dan ekuianharmonik ($\lambda = e^{\pm i\pi/3}$, hanya 2 nilai).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika $(A,B; C,D) = \lambda$, pertukaran $C \leftrightarrow D$ menghasilkan $1/\lambda$, sedangkan pertukaran $B \leftrightarrow C$ menghasilkan $1 - \lambda$. Kombinasinya memberi paling banyak 6 nilai dari $24$ permutasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan aturan berikut untuk mengonversi nilai saat urutan berubah:</p>
<ul>
<li>1. Menukar kedua pasangan, misalnya $(A,B;C,D) \to (B,A;D,C)$ atau $(C,D;A,B)$, mempertahankan $\lambda$.</li>
<li>2. Menukar hanya satu pasangan, seperti $(A,B; D,C)$ atau $(B,A; C,D)$, menghasilkan $1/\lambda$.</li>
<li>3. Menukar dua elemen tengah, $(A,C; B,D)$, menghasilkan $1 - \lambda$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari Subbab 10.A, $(A,B;C,D) = -\frac{1}{4}$. Maka $(A,B; D,C) = \frac{1}{-1/4} = -4$; $(A,C; B,D) = 1 - (-\frac{1}{4}) = \frac{5}{4}$; dan $(A,C; D,B) = \frac{4}{5}$. Enam nilai bagi $\{0, 3, 1, 6\}$ ialah $-\frac{1}{4}, -4, \frac{5}{4}, \frac{4}{5}, 5, \frac{1}{5}$.</p>
<ul>
<li>Latihan 1: Verifikasi langsung dari koordinat $0,3,1,6$ bahwa $(A,C; B,D) = \frac{5}{4}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada permutasi rasio silang di $\mathbb{RP}^1$, tanpa mendalami nilai kompleks ekuianharmonik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjelaskan kepekaan urutan dari 10.A dan menyiapkan pembahasan $\lambda = -1$ pada 10.C.</p>
<h4>Kesalahan umum</h4>
<p>Periksa konvensi urutan sumber, sebab sebagian buku memakai pasangan $(A,C)$ di pembilang, sedangkan buku lain memakai $(A,B)$.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 4; Casse (2006), Bab 5.</p>
</details>

<details>
<summary><h3>C. Sekawan harmonik dan konstruksi kuadrangel lengkap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji sekawan harmonik secara aljabar dan mengaitkannya dengan konstruksi kuadrangel lengkap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sekawan harmonik memenuhi $(A, B; C, D) = -1$ (atau $\frac{AC}{CB} = -\frac{AD}{DB}$).</li>
<li>Jika $A$ menjadi titik asal ($0, b, c, d$), berlaku $\frac{2}{AB} = \frac{1}{AC} + \frac{1}{AD}$.</li>
<li>Titik tengah segmen $AB$ merupakan sekawan harmonik titik di tak hingga $\infty$ terhadap $A$ dan $B$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat titik kolinear harmonik jika rasio pembagian dalam dan luar $AB$ oleh $C$ dan $D$ sama besar, berlawanan tanda. Jika $D = \infty$, syarat $(A,B; C, \infty) = -1$ memaksa $C = \frac{A+B}{2}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mencari titik keempat harmonik $D$:</p>
<ul>
<li>1. Tetapkan koordinat 1D dengan $A=a, B=b, C=c$.</li>
<li>2. Selesaikan $\frac{(a-c)(b-d)}{(b-c)(a-d)} = -1 \iff (a-c)(b-d) + (b-c)(a-d) = 0$.</li>
<li>3. Untuk $A=0$, diperoleh $d = \frac{bc}{2c - b}$; jika $c = b/2$, maka $d = \infty$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $A=0, B=6, C=2$, diperoleh $d = \frac{6 \cdot 2}{2(2) - 6} = \frac{12}{-2} = -6$. Verifikasi: $(0, 6; 2, -6) = \frac{(0-2)(6-(-6))}{(6-2)(0-(-6))} = \frac{(-2)(12)}{(4)(6)} = -1$. Titik $C=2$ membagi $[0,6]$ dengan rasio $1:2$ di dalam, sedangkan $D=-6$ membaginya dengan rasio $1:2$ di luar.</p>
<ul>
<li>Latihan 1: Carilah sekawan harmonik dari $C = 4$ terhadap pasangan $A = 0$ dan $B = 6$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada sekawan harmonik 1D dan kuadrangel lengkap; pemakaian pada polar konik dibahas di Bab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan konstruksi penggaris Bab 2.E dengan rumus numerik rasio silang.</p>
<h4>Kesalahan umum</h4>
<p>Pada pasangan harmonik, satu dari $C,D$ berada di dalam $AB$ dan lainnya di luar, bukan keduanya di dalam.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 3–4; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>D. Menghitung tinggi atau jarak nyata dari foto menggunakan rasio silang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengukur dimensi nyata dari foto perspektif menggunakan panjang acuan dan titik hilang vertikal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan empat titik pada garis vertikal: pangkal ($B$), marka acuan ($M$), puncak target ($T$), dan titik hilang $V_z$.</li>
<li>Kesamaan $(B, V_z; M, T)_{\text{foto}} = (B, \infty; M, T)_{\text{nyata}} = \frac{BM}{BT}$... tepatnya $\frac{BT}{BM}$.</li>
<li>Pengukuran ini dikenal sebagai metrologi satu-foto (*single-view metrology*).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk alas $B$, acuan $M$ setinggi $H_M$, target $T$ setinggi $H_T$, dan titik hilang $V_z$, berlaku $\frac{H_T}{H_M} = \frac{(B, M; T, V_z)_{\text{dunia}} \dots}{\dots}$ — tepatnya rasio silang $(B, V_z; M, T) = \frac{(B-M)(V_z-T)}{(V_z-M)(B-T)}$ di foto sama persis dengan $(0, \infty; H_M, H_T) = \frac{H_M}{H_T}$, sehingga $H_T = H_M \cdot \frac{(V_z - M)(B - T)}{(B - M)(V_z - T)}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengukur bangunan pada foto miring:</p>
<ul>
<li>1. Tentukan $V_z$ dari perpotongan sedikitnya dua rusuk vertikal sejajar; pada foto tegak, $V_z = \infty$ dan rumus menjadi perbandingan piksel biasa.</li>
<li>2. Ukur koordinat piksel bertanda pada $B$, $M$, $T$, dan $V_z$.</li>
<li>3. Hitung $(B, V_z; M, T)_{\text{foto}} = \frac{BM \cdot V_z T}{V_z M \cdot BT}$, lalu gunakan $H_T = H_M / (B, V_z; M, T)_{\text{foto}}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto gedung, $B = 0$, $M = 120\text{ px}$ dengan $H_M = 2{,}4\text{ m}$, $T = 400\text{ px}$, dan $V_z = 1000\text{ px}$. Maka $(0, 1000; 120, 400) = \frac{(0-120)(1000-400)}{(1000-120)(0-400)} = \frac{(-120)(600)}{(880)(-400)} = \frac{72000}{352000} = \frac{9}{44} \approx 0{,}2045$. Tinggi sebenarnya $H_T = 2{,}4 \div \frac{9}{44} = 11{,}73\text{ m}$, sedangkan taksiran tanpa koreksi adalah $2{,}4 \times \frac{400}{120} = 8{,}00\text{ m}$.</p>
<ul>
<li>Latihan 1: Ulangi perhitungan bila titik hilang vertikal berada di $V_z = 2000\text{ px}$ dan periksa apakah $H_T$ mendekati $8{,}00\text{ m}$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas metrologi vertikal satu-foto sebelum geometri kamera 3D di Bab 14 dan kajian kasus Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperlihatkan penerapan langsung invariansi rasio silang dari Subbab 10.A.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai perbandingan piksel $H_T / H_M = BT / BM$ pada foto mendongak, karena perspektif meremehkan tinggi.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 8 (Single View Metrology); Criminisi, Reid, & Zisserman (2000).</p>
</details>

<details>
<summary><h3>E. Rasio silang pada konik dan Teorema Chasles</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung rasio silang empat titik pada konik dan mengaitkannya dengan Teorema Pascal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada konik $C$, rasio silang $P(A, B; C, D)$ tidak bergantung pada pilihan $P \in C$.</li>
<li>Konik dapat diparameterkan secara rasional melalui proyeksi stereografik dari titik $P \in C$.</li>
<li>Rasio silang mendefinisikan projektivitas langsung di atas kurva konik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk empat titik tetap $A, B, C, D$ pada konik tak merosot $\mathcal{K}$, rasio silang berkas $(PA, PB; PC, PD)$ konstan bagi setiap $P \in \mathcal{K}$; jika $P$ berimpit dengan salah satu titik, gunakan garis singgung.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa kompatibilitas projektif titik kelima $E$ dan keenam $F$:</p>
<ul>
<li>1. Parameterkan konik melalui kemiringan $t$ berkas berpusat di $P_0 \in \mathcal{K}$.</li>
<li>2. Hitung rasio silang garis $P_0 A, P_0 B, P_0 C, P_0 D$ dengan kemiringan $(t_1, t_2, t_3, t_4)$.</li>
<li>3. Pindahkan pusat ke $Q_0 \in \mathcal{K}$; transformasi pecahan linear pada $t$ mempertahankan rasio silang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lingkaran satuan $x^2+y^2=1$, ambil $A=(1,0), B=(0,1), C=(-1,0), D=(0,-1)$. Dari $P=(0,1)=B$, dengan garis singgung horizontal di $B$ sebagai $BB$, kemiringan $BA: -1$, $BB: 0$, $BC: +1$, $BD: \infty$. Maka $(-1, 0; 1, \infty) = \frac{-1 - 1}{0 - 1} = 2$. Dari $P' = (3/5, 4/5)$, nilainya tetap $2$.</p>
<ul>
<li>Latihan 1: Hitung rasio silang berkas dari $P' = (3/5, 4/5)$ ke $A, B, C, D$, lalu verifikasi nilainya tepat $2$.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada Teorema Chasles untuk konik real; metrik Cayley–Klein dibahas di Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan konik Bab 9 dengan aljabar rasio silang Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Jika titik pengamat berimpit dengan $A, B, C,$ atau $D$, gunakan garis singgung di titik tersebut.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 4; Richter-Gebert (2011), Bab 9.</p>
</details>

<details>
<summary><h3>F. Aplikasi rasio silang pada tanda jalan dan penglihatan komputer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merancang tanda 1D atau mendeteksi garis sejajar dari rasio marka jalan pada citra kamera.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Empat titik kolinear (*cross-ratio invariant marker*) tetap terbaca dari sudut kamera miring.</li>
<li>Rasio silang dapat membantu menghitung jarak kendaraan melalui marka jalan dan cakrawala.</li>
<li>Derau piksel berpengaruh ketika titik-titik berdekatan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio silang empat titik kolinear invarian terhadap proyeksi kamera lubang jarum. Karena itu, empat marka berjarak fisik tetap, misalnya dengan rasio $1 : 2 : 1$, memiliki nilai yang dapat dikenali pada foto tanpa koreksi perspektif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rancang dan baca *fiducial marker* dengan langkah berikut:</p>
<ul>
<li>1. Tentukan empat titik pada batang lurus, misalnya $x = 0, 10, 30, 40\text{ cm}$, lalu hitung rasio silang bakunya.</li>
<li>2. Deteksi koordinat piksel keempat titik pada garis yang sama.</li>
<li>3. Hitung rasio silang piksel dan cocokkan dengan toleransi galat, misalnya $\pm 0{,}05$, untuk mengenali objek atau menghitung posisi kamera.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Marka jalan memiliki garis $3\text{ m}$ dan celah $9\text{ m}$, dengan titik ujung $0, 3, 12, 15\text{ m}$. Rasio silang $(0, 12; 3, 15) = \frac{(0-3)(12-15)}{(12-3)(0-15)} = \frac{9}{-135} = -\frac{1}{15}$. Pada foto dasbor, rasio silang keempat ujung tetap $\approx -0{,}0667$ meski jarak piksel merapat ke cakrawala, selama jalan rata.</p>
<ul>
<li>Latihan 1: Tentukan 4 posisi pada penggaris sepanjang $100\text{ cm}$ yang menghasilkan rasio silang tepat $-1/2$ dan tidak bertumpuk dekat.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 10 sebelum pembahasan perspektif seni lukis Renaisans di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan teori rasio silang dengan penerapan dunia nyata dan visi komputer Bab 14–15.</p>
<h4>Kesalahan umum</h4>
<p>Hindari empat titik tak kolinear akibat jalan menanjak atau distorsi barel (*radial distortion*) kuat tanpa kalibrasi lensa.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
</details>

</details>
<details>
<summary><h2>Bab 11: Perspektif dalam melukis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perspektif linear Alberti, konstruksi ubin, skala objek, anamorfosis, dan distorsi sudut lebar.</p>

<details>
<summary><h3>A. Lahirnya perspektif linear Renaisans dan jendela Alberti</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan mata, bidang kanvas (*picture plane*), dan objek tiga dimensi sebagai proyeksi sentral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Piramida visual (*visual pyramid*) berpuncak pada mata tunggal pelukis.</li>
<li>Bidang gambar (*picture plane*) merupakan irisan datar piramida visual.</li>
<li>Garis dasar (*ground line*), garis cakrawala (*horizon line*), dan titik utama (*centric point*).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam model Alberti, titik objek $P = (X, Y, Z)$ ($Z \gt 0$ di depan mata di $(0,0,0)$) diproyeksikan ke bidang kanvas $Z = d$ menjadi $(x, y) = \left(d\frac{X}{Z},\; d\frac{Y}{Z}\right)$; $d$ menyatakan jarak mata ke kanvas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan parameter dasar kanvas perspektif Alberti:</p>
<ul>
<li>1. Tentukan tinggi mata $h_{\text{mata}}$ di atas tanah, lalu gambar garis cakrawala setinggi itu pada kanvas.</li>
<li>2. Letakkan titik utama $P_0$ pada garis cakrawala, tepat di proyeksi tegak lurus mata ke kanvas.</li>
<li>3. Tetapkan jarak pandang $d$ untuk menentukan titik jarak (*distance points*) di kanan dan kiri $P_0$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pelukis berdiri $d = 2\text{ m}$ di depan kanvas dengan tinggi mata $h_{\text{mata}} = 1{,}6\text{ m}$. Titik lantai pada jarak $Z = 6\text{ m}$ di depan mata (berarti $Y = -1{,}6\text{ m}$) dan $X = 1{,}5\text{ m}$ ke kanan muncul pada kanvas di $x = 2 \cdot \frac{1{,}5}{6} = 0{,}50\text{ m}$ dan $y = 2 \cdot \frac{-1{,}6}{6} \approx -0{,}533\text{ m}$ di bawah garis cakrawala.</p>
<ul>
<li>Latihan 1: Hitung posisi $(x, y)$ pada contoh jika objek bergeser ke $Z = 20\text{ m}$ dan $Z = 200\text{ m}$; amati konvergensinya ke $y = 0$ (garis cakrawala).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada jendela Alberti; persamaan matriks kamera digital dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjembatani proyeksi 3D (Bab 2 & 4) dengan aturan titik hilang pada Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan garis cakrawala tanpa mengikuti tinggi mata membuat figur di lantai tampak melayang atau raksasa.</p>
<p><strong>Sumber:</strong> Alberti (1435/2011), On Painting (De Pictura), Buku I; Coxeter (2003), Bab 1.</p>
</details>

<details>
<summary><h3>B. Konstruksi lantai ubin Costruzione Legittima</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggambar lantai ubin persegi dengan perspektif satu titik hilang dan titik jarak pada garis cakrawala.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Titik utama $C$ ialah titik hilang garis yang tegak lurus terhadap kanvas.</li>
<li>Titik jarak $D_L, D_R$ berada $\pm d$ dari $C$ pada garis cakrawala dan menjadi titik hilang diagonal $45^\circ$.</li>
<li>Perpotongan diagonal menuju $D_R$ dengan sinar ke $C$ menentukan kedalaman ubin secara eksak.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis lantai bersudut $45^\circ$ terhadap kanvas memiliki arah $(1, 0, 1)$ di ruang 3D. Citra garis berkonvergensi di $(x, y) = (d\frac{1}{1}, 0) = (d, 0)$ pada cakrawala, tepat di titik jarak $D_R$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah melukis lantai ubin $N \times N$ (*Costruzione Legittima*):</p>
<ul>
<li>1. Gambar garis tanah di bawah dan garis cakrawala di atas dengan titik utama $C$; bagi garis tanah menjadi segmen selebar $w$.</li>
<li>2. Tarik sinar dari $C$ ke setiap titik pembagian garis tanah.</li>
<li>3. Tandai $D_R$ sejauh $d$ dari $C$. Tarik diagonal dari ujung kiri garis tanah ke $D_R$; perpotongannya dengan sinar menentukan garis mendatar ubin berikutnya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada $h_{\text{mata}} = 1{,}6\text{ m}$, $d = 2\text{ m}$, dan lebar ubin $w = 1\text{ m}$, ujung depan ubin berada di $Z = 2\text{ m}$ ($y_0 = -1{,}6\text{ m}$ di bawah cakrawala). Garis ke $D_R$ memotong sinar berikutnya ($X$ bergeser $1\text{ m}$) pada $Z_1 = 3\text{ m}$ ($y_1 = -\frac{2(1{,}6)}{3} = -1{,}067\text{ m}$), lalu $Z_2 = 4\text{ m}$ ($y_2 = -0{,}800\text{ m}$), $Z_3 = 5\text{ m}$ ($y_3 = -0{,}640\text{ m}$). Jarak garis ubin menyusut harmonik menurut $1/Z$.</p>
<ul>
<li>Latihan 1: Hitung koordinat vertikal $y_4$ dan $y_5$ untuk baris ubin ke-4 dan ke-5, lalu verifikasi bahwa rasio silang empat garis berurutan tetap.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi konstruksi pada ubin satu titik hilang; perspektif dua titik hilang dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konstruksi garis penggaris (Bab 2.E) dan rasio silang pada teknik melukis Renaisans.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap jarak garis ubin mengikuti rasio geometri tetap, padahal penyusutannya mengikuti barisan harmonik $1/Z$.</p>
<p><strong>Sumber:</strong> Alberti (1435/2011), Buku I; Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>C. Skala tinggi tokoh dan objek pada berbagai kedalaman lantai</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan tinggi tampak objek pada berbagai kedalaman dengan garis cakrawala sebagai acuan tinggi mata.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tokoh berdiri yang matanya setinggi mata pelukis memiliki kepala tepat pada garis cakrawala.</li>
<li>Tinggi acuan $H$ di garis depan diproyeksikan ke titik kaki pada kedalaman melalui titik bantu di cakrawala.</li>
<li>Tinggi pada lukisan dibandingkan dengan jarak kaki ke garis cakrawala.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika tinggi mata pengamat di atas lantai datar adalah $h_{\text{mata}}$, benda setinggi itu akan berpuncak pada garis cakrawala di kedalaman mana pun. Benda setinggi $H$ memiliki tinggi tampak sebesar $\frac{H}{h_{\text{mata}}}$ kali jarak kakinya ke cakrawala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menggambar objek setinggi $H$ pada titik lantai $P$:</p>
<ul>
<li>1. Gambar garis bantu mendatar melalui kaki $P$, lalu tarik garis dari titik hilang sembarang $V$ di cakrawala melalui $P$ ke garis depan acuan $P_0$.</li>
<li>2. Di $P_0$, dirikan segmen vertikal setinggi $H_0$, lalu hubungkan puncaknya ke titik hilang $V$.</li>
<li>3. Tinggi objek di $P$ adalah jarak vertikal antara kedua garis dari $V$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada lukisan dengan garis cakrawala setinggi $1{,}6\text{ m}$, seseorang setinggi $1{,}6\text{ m}$ berdiri sehingga kakinya $4\text{ cm}$ di bawah cakrawala; ubun-ubunnya berada tepat pada garis itu dan tingginya di kanvas $4\text{ cm}$. Anak setinggi $1{,}2\text{ m}$ di sebelahnya memiliki tinggi $\frac{1{,}2}{1{,}6} \times 4\text{ cm} = 3\text{ cm}$, dengan puncak $1\text{ cm}$ di bawah cakrawala.</p>
<ul>
<li>Latihan 1: Jika tiang lampu setinggi $4{,}8\text{ m}$ berdiri di titik yang sama dengan orang tadi ($4\text{ cm}$ di bawah cakrawala), berapa sentimeter tinggi tiang di kanvas dan berapa cm ia menjulang di atas garis cakrawala?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Aturan ini berlaku untuk bidang tanah datar horizontal yang sejajar dengan bidang pandangan pengamat.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi konstruksi ubin (Subbab 11.B) dengan penempatan objek tiga dimensi di dalam adegan.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan kepala tokoh bermata setinggi pelukis di bawah cakrawala membuatnya tampak kecil atau seolah berdiri di lubang.</p>
<p><strong>Sumber:</strong> Alberti (1435/2011), Buku I; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>D. Anamorfosis: Perspektif ekstrem dan sudut pandang tersembunyi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan anamorfosis datar dan merancang gambar yang tampak normal dari satu sudut pandang miring.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anamorfosis datar (*oblique anamorphosis*) merupakan proyeksi dari sudut pandang sangat kecil terhadap kanvas.</li>
<li>Contoh historisnya ialah *The Ambassadors* karya Hans Holbein the Younger (1533).</li>
<li>Transformasi ini berkaitan dengan matriks homografi $H$ yang meregangkan satu sumbu secara ekstrem.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Anamorfosis datar memproyeksikan citra normal pada bidang maya tegak lurus pandangan $\pi_{\text{lihat}}$ dari titik mata khusus $O_{\text{ekstrem}}$ ke kanvas $\pi_{\text{kanvas}}$ yang hampir sejajar dengan sinar pandangan. Proyeksi itu meregangkan sumbu kedalaman secara besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah membuat anamorfosis datar sederhana dengan metode kisi:</p>
<ul>
<li>1. Gambar kisi persegi pada gambar asli yang akan didistorsikan.</li>
<li>2. Pilih titik pandang ekstrem $O$ dekat tepi bawah atau samping kanvas; proyeksikan kisi ke bidang miring atau buat trapesium perspektif memanjang.</li>
<li>3. Salin detail dari setiap sel gambar asli ke sel trapesium pasangannya.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Seni jalanan 3D di trotoar (*chalk street art*) meregangkan objek sepanjang arah menjauhi pengamat sekitar $4\times$ hingga $8\times$ lipat. Jika dilihat atau difoto dari tinggi mata $1{,}6\text{ m}$ dan jarak $3\text{ m}$, rasio pemendekan perspektif $\sin\theta$ mengembalikan proporsi normal, seolah objek tegak keluar dari aspal.</p>
<ul>
<li>Latihan 1: Jika pengamat melihat trotoar dari jarak horizontal $4\text{ m}$ dengan tinggi mata $1{,}6\text{ m}$, kira-kira berapa kali gambar di aspal harus diregangkan memanjang agar tampak berproporsi $1:1$? (petunjuk: $1/\sin\theta \approx \sqrt{4^2+1{,}6^2}/1{,}6 \approx 2{,}69\times$).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi bahasan pada anamorfosis datar (*planar*); anamorfosis cermin silinder dan kerucut yang non-linear tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan homografi Bab 4 dengan penerapannya dalam seni visual dan desain panggung (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap anamorfosis sebagai peregangan afin seragam, padahal bagian jauh mengalami pelebaran dan peregangan lebih besar.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Coxeter (2003), Bab 1.</p>
</details>

<details>
<summary><h3>E. Distorsi sudut lebar dan batas perspektif linear klasik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan proyeksi bidang datar dari proyeksi bola retina atau kubah serta memperkirakan peregangan tepi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pada proyeksi planar, peregangan bertambah menurut $\tan\theta$ ketika sudut $\theta$ menjauhi sumbu optik.</li>
<li>Paradoks bola dan kolom menjelaskan bentuk elips miring pada foto sudut lebar.</li>
<li>Perspektif linear umumnya nyaman pada sudut pandang $\le 50^\circ–60^\circ$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada bidang datar $Z = d$, ukuran radial pada sudut $\theta$ dari sumbu optik tumbuh sebanding dengan $\tan\theta$. Untuk sudut bidang pandang penuh $2\theta = 120^\circ$ ($\theta = 60^\circ$), faktor peregangan radial adalah $\sec^2(60^\circ) = 4$ kali dibanding pusat gambar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai kelayakan sudut pandang gambar perspektif:</p>
<ul>
<li>1. Hitung setengah sudut pandang $\theta = \arctan\left(\frac{W}{2d}\right)$, dengan $W$ lebar kanvas dan $d$ jarak mata.</li>
<li>2. Jika $\theta \le 30^\circ$ (bidang pandang $\le 60^\circ$), peregangan tepi $\sec^2\theta \le 1{,}33$ dan tampak alami.</li>
<li>3. Jika $\theta \gt 45^\circ$, bola dan kolom di tepi tampak melebar, meski proyeksinya benar bagi mata pada jarak $d$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kolom silinder tegak di tepi kanan kanvas berada pada sudut $45^\circ$ dari titik utama. Berkas sinar memotongnya secara miring sehingga lebar kolom menjadi $\sec(45^\circ) = \sqrt{2} \approx 1{,}414$ kali lebar kolom tengah pada jarak $Z$ yang sama.</p>
<ul>
<li>Latihan 1: Hitung faktor peregangan luas $\sec^3\theta$ atau linear $\sec^2\theta$ pada sudut $\theta = 50^\circ$ dari pusat optik.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 11 dengan membatasi kajian pada perspektif linear bidang datar sebelum titik hilang Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengaitkan proyeksi gnomonik (Buku 22 Bab 14.E) dengan batas sudut pandang kanvas dalam seni lukis.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pelebaran tepi sebagai cacat lensa (*barrel distortion*), padahal itu sifat proyeksi linear datar, dengan $r = f\tan\theta$.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Richter-Gebert (2011), Bab 4.</p>
</details>

</details>
<details>
<summary><h2>Bab 12: Titik hilang pada gambar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mekanisme titik dan garis hilang serta perbedaan perspektif satu, dua, dan tiga titik hilang.</p>

<details>
<summary><h3>A. Mekanisme terbentuknya titik hilang untuk seberkas garis sejajar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa garis 3D searah $\mathbf{d}$ memetakan titik tak hingganya ke satu titik hilang $\mathbf{v}$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sinar melalui pusat kamera $O$ sejajar arah $\mathbf{d} = (d_x, d_y, d_z)^T$.</li>
<li>Pada kanvas $Z=d_{\text{f}}$, titik hilangnya $(x_v, y_v) = \left(d_{\text{f}}\frac{d_x}{d_z},\; d_{\text{f}}\frac{d_y}{d_z}\right)$ jika $d_z \neq 0$.</li>
<li>Jika $d_z = 0$, garis sejajar bidang kanvas dan titik hilangnya berada di tak hingga.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Garis $\mathbf{X}(t) = \mathbf{X}_0 + t\mathbf{d}$ memproyeksikan titik ke $\left(d_{\text{f}}\frac{X_0 + t d_x}{Z_0 + t d_z},\; d_{\text{f}}\frac{Y_0 + t d_y}{Z_0 + t d_z}\right)$. Limit $t \to \infty$ menghasilkan $\mathbf{v} = [d_x : d_y : d_z/d_{\text{f}}]^T$, bergantung hanya pada arah $\mathbf{d}$, bukan posisi awal $\mathbf{X}_0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan titik hilang berhingga dengan langkah berikut:</p>
<ul>
<li>1. Nyatakan arah garis $\mathbf{d} = (d_x, d_y, d_z)^T$ dalam koordinat kamera, dengan sumbu $Z$ tegak lurus kanvas.</li>
<li>2. Jika $d_z = 0$, garis sejajar bidang sensor dan tetap sejajar pada gambar.</li>
<li>3. Jika $d_z \neq 0$, hitung $x_v = d_{\text{f}}(d_x/d_z)$ dan $y_v = d_{\text{f}}(d_y/d_z)$ pada $Z = d_{\text{f}}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kamera dengan panjang fokus $f = 50\text{ mm}$ memotret rel mendatar yang mengarah serong ke depan kanan, $\mathbf{d} = (0{,}3,\; 0,\; 0{,}954)$ (sudut $17{,}5^\circ$ ke kanan). Titik hilangnya $x_v = 50 \cdot \frac{0{,}3}{0{,}954} \approx +15{,}72\text{ mm}$ dan $y_v = 0$, tepat pada cakrawala.</p>
<ul><li>Latihan 1: Tangga naik $30^\circ$ langsung ke depan ($d_x = 0, d_y = \sin 30^\circ, d_z = \cos 30^\circ$) difoto dengan $f = 35\text{ mm}$. Di manakah titik hilang tepinya relatif terhadap pusat gambar?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas satu berkas sejajar dan arah $\mathbf{d}$; hubungan banyak arah pada bidang dibahas di Subbab 12.B.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konsep titik ideal (Bab 1.A) pada gambar perspektif (Bab 11).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap semua garis sejajar 3D bertemu dalam bingkai; jika $d_z = 0$, garis tetap sejajar di gambar.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 8; Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>B. Garis hilang (vanishing line) dari suatu bidang datar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan garis hilang bidang miring, seperti atap atau tanjakan, dari dua titik hilangnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Garis hilang bidang $\Pi$ ialah irisan bidang gambar dengan bidang sejajar $\Pi$ yang melalui mata.</li>
<li>Dua titik hilang $\mathbf{v}_1, \mathbf{v}_2$ pada bidang menentukan $\mathbf{l}_{\text{hilang}} = \mathbf{v}_1 \times \mathbf{v}_2$.</li>
<li>Cakrawala bumi merupakan garis hilang khusus bidang tanah horizontal.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Bidang datar 3D $\Pi$ dengan normal $\mathbf{n}$ memiliki satu garis hilang pada citra; semua titik hilang garis-garis sejajar di $\Pi$ terletak di sana. Untuk bidang horizontal, garis ini adalah cakrawala.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan garis hilang bidang atap atau bidang lain melalui langkah berikut:</p>
<ul>
<li>1. Temukan dua pasang garis sejajar dengan arah berbeda pada bidang, misalnya rusuk searah kemiringan menuju $\mathbf{v}_1$ dan rusuk horizontal menuju $\mathbf{v}_2$.</li>
<li>2. Hubungkan $\mathbf{v}_1$ dan $\mathbf{v}_2$; garis penghubung merupakan garis hilang bidang.</li>
<li>3. Pasangan garis sejajar lain pada bidang yang sama juga bertemu pada garis tersebut.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto jalan menanjak $10^\circ$, marka tepi bertemu di $\mathbf{v}_{\text{tanjak}}$, sebesar $f\tan 10^\circ$ di atas cakrawala. Garis hilang bidang jalan mendatar sejajar cakrawala melalui titik itu; garis melintang pada tanjakan bertemu di garis hilang tersebut.</p>
<ul><li>Latihan 1: Jika jalan menurun $8^\circ$, apakah titik hilangnya berada di atas atau di bawah cakrawala?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas konstruksi garis hilang bidang miring; rektifikasi afin dari $\mathbf{l}_{\text{hilang}}$ dibahas pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini mengaitkan $\ell_\infty$ (Bab 1.B) dengan orientasi bidang 3D dan sistem dua serta tiga titik hilang.</p>
<h4>Kesalahan umum</h4>
<p>Jangan tempatkan semua titik hilang pada cakrawala; hanya garis sejajar tanah yang titik hilangnya berada di sana.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Alberti (1435/2011).</p>
</details>

<details>
<summary><h3>C. Perspektif satu, dua, dan tiga titik hilang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan jumlah titik hilang pada pandangan kotak dan menjelaskan syarat sudut pandang setiap sistem.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Satu titik hilang: dua sumbu sejajar kanvas, sedangkan arah kedalaman $Z$ konvergen.</li>
<li>Dua titik hilang: sumbu vertikal sejajar kanvas ($d_z = 0$); dua arah horizontal bertemu pada cakrawala.</li>
<li>Tiga titik hilang: kamera mendongak atau menunduk sehingga rusuk vertikal menuju titik hilang ketiga, zenit atau nadir.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kotak ortogonal bersumbu satuan $\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3$, jumlah titik hilang berhingga sama dengan banyaknya sumbu yang tidak ortogonal terhadap sumbu optik, yaitu $\mathbf{u}_k \cdot \mathbf{e}_z \neq 0$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi sistem perspektif kotak atau gedung sebagai berikut:</p>
<ul>
<li>1. Jika rusuk vertikal sejajar tepi bingkai, sistem memiliki satu atau dua titik hilang; jika mengerucut, sistem memiliki tiga.</li>
<li>2. Jika dinding depan sejajar kanvas, gunakan satu titik hilang; jika sudut gedung menghadap kamera, gunakan dua.</li>
<li>3. Pastikan titik hilang horizontal berada pada garis cakrawala yang sama.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kamera datar dengan sumbu optik horizontal, $0^\circ$ *pitch*, membuat rusuk vertikal gedung memiliki $d_z = 0$ dan tampak sejajar (dua titik hilang). Saat fotografer mendongakkan kamera $20^\circ$, sumbu vertikal memiliki $d_z = \sin 20^\circ \neq 0$ dan menghasilkan titik hilang ketiga di langit.</p>
<ul><li>Latihan 1: Di manakah letak titik hilang vertikal pada foto mendongak $20^\circ$ dengan panjang fokus $f = 35\text{ mm}$? (petunjuk: $y_v = f\cot 20^\circ$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini terbatas pada kotak ortogonal standar; koreksi perspektif gedung miring dibahas pada Bab 15 dan Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan arah pada Subbab 12.A dengan gambar arsitektur dan studi foto gedung pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Jangan miringkan rusuk vertikal secara bebas pada perspektif dua titik; kemiringan menuntut titik hilang ketiga yang konsisten.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Coxeter (2003), Bab 1.</p>
</details>

<details>
<summary><h3>D. Hubungan segitiga titik hilang dengan sumbu optik dan fokus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memakai segitiga titik hilang $(\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z)$ untuk menentukan titik utama dan panjang fokus.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tiga titik hilang ortogonal $\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z$ berasal dari arah kotak.</li>
<li>Sinar dari pusat kamera $O$ memenuhi $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_y} \perp \overrightarrow{O\mathbf{v}_z}$.</li>
<li>Proyeksi tegak lurus $O$ ke gambar, yaitu titik utama $P_0$, merupakan titik tinggi segitiga $\triangle \mathbf{v}_x \mathbf{v}_y \mathbf{v}_z$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika tiga arah 3D saling tegak lurus, $\mathbf{v}_i^T \omega \mathbf{v}_j = 0$ untuk $i \neq j$, dengan citra konik absolut $\omega = K^{-T}K^{-1}$. Untuk kamera berpiksel persegi tanpa *skew*, titik utama $P_0$ ialah titik tinggi $\triangle \mathbf{v}_x\mathbf{v}_y\mathbf{v}_z$ dan $f^2 = - (P_0 - \mathbf{v}_x)\cdot(P_0 - \mathbf{v}_y)$ (untuk segitiga lancip).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalibrasi titik utama dan fokus dari foto kotak atau gedung tiga titik hilang:</p>
<ul>
<li>1. Perpanjang tiga set rusuk ortogonal hingga bertemu di $\mathbf{v}_x, \mathbf{v}_y, \mathbf{v}_z$.</li>
<li>2. Tarik dua garis tinggi tegak lurus sisi berhadapan; perpotongannya ialah titik utama $P_0$.</li>
<li>3. Hitung $f = \sqrt{|(P_0 - \mathbf{v}_x)\cdot(P_0 - \mathbf{v}_y)|}$ jika $P_0$ di dalam segitiga lancip.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto gedung, $\mathbf{v}_x = (-600, 0)$, $\mathbf{v}_y = (800, 0)$ pada cakrawala $y=0$, dan $\mathbf{v}_z = (0, 1200)$. Garis tinggi dari $\mathbf{v}_z$ ialah $x=0$. Gradien $\mathbf{v}_y\mathbf{v}_z$ adalah $-1200/800 = -3/2$, sehingga garis tinggi dari $\mathbf{v}_x$ bergradien $2/3$: $y = \frac{2}{3}(x+600)$. Perpotongannya memberi titik utama $P_0 = (0, 400)$. Fokusnya $f = \sqrt{-(0 - (-600))(0 - 800) - (400-0)(400-0)} = \sqrt{480000 - 160000} = \sqrt{320000} \approx 565{,}7\text{ px}$.</p>
<ul><li>Latihan 1: Buktikan secara vektor 3D mengapa $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_y}$ dan $\overrightarrow{O\mathbf{v}_x} \perp \overrightarrow{O\mathbf{v}_z}$ memaksa $P_0$ berada pada garis tinggi dari $\mathbf{v}_x$ ke $\mathbf{v}_y\mathbf{v}_z$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Metode ini mengasumsikan kamera lubang jarum ideal, tanpa distorsi radial, dengan piksel bujur sangkar.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan geometri titik hilang (Subbab 12.C) dengan kalibrasi kamera pada Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai rumus tanpa memeriksa tanda hasil kali titik ketika segitiga tumpul dan $P_0$ berada di luar.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8, Contoh 8.27 (Calibration from Vanishing Points).</p>
</details>

<details>
<summary><h3>E. Titik hilang beraturan dan pengubinan kedalaman</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggandakan jarak pada garis perspektif dengan titik tengah dan titik hilang, tanpa alat ukur.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembagian silang (*crossing diagonals*) menggunakan garis bantu sejajar bidang gambar.</li>
<li>Titik hilang tengah (*halfway vanishing point* atau titik jarak).</li>
<li>Penerapan berulang pada tiang listrik, jendela gedung, dan deretan pohon.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk tiang berurutan $A_1 B_1$ dan $A_2 B_2$ dengan puncak serta alas menuju $V$, tarik diagonal $A_1 B_2$ dan $B_1 A_2$ untuk memperoleh $M$. Garis $VM$ memotong tiang kedua di titik tengah $M_2$; sinar $A_1 M_2$ memotong alas $B_1 B_2$ di $B_3$, posisi eksak tiang ketiga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gandakan deret tiang berjarak sama sebagai berikut:</p>
<ul>
<li>1. Gambar dua tiang $A_1 B_1$ dan $A_2 B_2$; garis $A_1 A_2$ dan $B_1 B_2$ menuju $V$.</li>
<li>2. Diagonal $A_1 B_2$ dan $B_1 A_2$ bertemu di $M$; garis $VM$ memotong $A_2 B_2$ di titik tengah $M_2$.</li>
<li>3. Tarik garis dari $A_1$ melalui $M_2$ ke garis alas $B_1 B_2 V$ untuk memperoleh $B_3$; dirikan tiang ke $A_1 A_2 V$ untuk mendapat $A_3$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada gambar jalan, tiang setinggi $100\text{ px}$ berada di $x=0$ dan titik hilang $V = (600, 50)$. Jika tiang kedua berada di $x_2 = 200$ dengan tinggi menyusut menuju $V$, konstruksi menempatkan tiang berikutnya di $x_3 = 300$, $x_4 = 360$, dan $x_5 = 400$, membentuk deret harmonik terproyeksi menuju $x=600$.</p>
<ul><li>Latihan 1: Buktikan memakai segitiga sebangun dan rasio silang $(B_1, V; B_2, B_3)$ bahwa jarak 3D antartiang selalu sama.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pengulangan jarak pada satu garis lurus; jaring 2D dibahas pada Subbab 11.B.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan konstruksi mistar (Bab 2.E) dan sekawan harmonik (Bab 10.C) pada teknik menggambar.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai selisih piksel konstan atau rasio tetap; konstruksi diagonal melalui $M_2$ menjamin jarak 3D konstan.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Alberti (1435/2011).</p>
</details>

<details>
<summary><h3>F. Kesalahan umum penempatan titik hilang dalam ilustrasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali cakrawala tidak konsisten, vertikal liar, serta titik hilang yang terlalu rapat.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Cakrawala ganda atau miring membuat posisi kamera membingungkan.</li>
<li>Titik hilang terlalu dekat menghasilkan distorsi sudut lebar ekstrem pada sketsa bangunan standar.</li>
<li>Objek harus mengarah ke titik hilang bidang tempatnya berada.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada bidang lantai yang sama, pasangan titik hilang horizontal harus berada pada satu cakrawala. Jarak titik hilang ortogonal wajib memenuhi $d(V_1, V_2) \ge 2f$ agar sudut pandang tidak melebihi $90^\circ$ secara tidak wajar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit konsistensi perspektif dengan daftar periksa berikut:</p>
<ul>
<li>1. Gambar cakrawala pada ketinggian mata dan periksa apakah garis horizontal lantai menuju garis itu.</li>
<li>2. Periksa titik hilang ortogonal $(V_1, V_2)$ pada cakrawala; jarak yang sangat dekat dalam kanvas menandakan fokus efektif pendek dan objek tepi terdistorsi.</li>
<li>3. Pastikan objek yang berputar di lantai, seperti mobil, memiliki titik hilang baru pada **garis cakrawala yang sama**.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Ilustrator menempatkan titik hilang bangunan siku-siku di tepi kiri ($x = -200\text{ px}$) dan tepi kanan ($x = +200\text{ px}$) gambar selebar $400\text{ px}$. Menurut Subbab 12.D, fokus maksimumnya hanya $f \le 200\text{ px}$, sehingga sudut depan gedung tampak sangat tajam seperti dilihat melalui lensa *fisheye* ekstrem. Memindahkan satu atau kedua titik hilang ke luar kanvas mengembalikan proporsi yang wajar.</p>
<ul><li>Latihan 1: Periksa syarat $d(V_1, V_2) \ge 2f$ berdasarkan fakta bahwa $\overrightarrow{OV_1} \perp \overrightarrow{OV_2}$ membentuk segitiga siku-siku dengan tinggi $f$ dari $O$ ke cakrawala.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 12 sebelum analisis umum proyeksi sentral pada Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan teori titik hilang (Bab 12.A–E) dengan desain panggung (Bab 16) dan foto gedung (Bab 17).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menempatkan titik hilang mobil atau meja yang berputar mendatar di luar cakrawala; rotasi memindahkannya sepanjang garis itu.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Hartley & Zisserman (2004), Bab 8.</p>
</details>

</details>
<details>
<summary><h2>Bab 13: Proyeksi sentral</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proyeksi sentral, batas proyeksi paralel, dan homografi yang muncul dari proyeksi antarbidang.</p>

<details>
<summary><h3>A. Pemetaan dari ruang 3D ke bidang gambar melalui satu pusat proyeksi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan proyeksi sentral secara geometris dan dengan matriks $3\times 4$, serta menentukan bidang fokal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat proyeksi $O$ dan bidang gambar $\Pi$, dengan $O \notin \Pi$.</li>
<li>Seluruh titik pada sinar $OP$ membentuk serat yang dipetakan ke satu titik gambar.</li>
<li>Bidang fokal (*principal plane*) melalui $O$, sejajar $\Pi$, dipetakan ke $\ell_\infty$ bidang gambar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Proyeksi dari $O = [0:0:0:1]^T$ ke bidang $Z=f$ dinyatakan dengan matriks $3\times 4$ berperingkat penuh: $\mathbf{x} = \begin{pmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & 1 & 0 \end{pmatrix} \begin{pmatrix} X \\ Y \\ Z \\ W \end{pmatrix}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan bayangan titik dan batas proyeksi:</p>
<ul>
<li>1. Nyatakan titik 3D relatif terhadap $O$ sebagai $(X, Y, Z, 1)^T$.</li>
<li>2. Kalikan dengan matriks proyeksi $P$ untuk memperoleh $[fX : fY : Z]^T$.</li>
<li>3. Jika $Z \gt 0$, titik berada di depan pusat; jika $Z = 0$, titik pada bidang fokal dipetakan ke tak hingga; jika $Z \lt 0$, titik berada di belakang pengamat.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dengan $O=(0,0,0)$ dan bidang $Z=2$, titik $A=(2, 4, 10, 1)$ dan $B=(1, 2, 5, 1)$ dipetakan menjadi $A \mapsto [4 : 8 : 10] = (0{,}4,\; 0{,}8)$ dan $B \mapsto [2 : 4 : 5] = (0{,}4,\; 0{,}8)$. Keduanya berimpit karena $O, B, A$ kolinear pada sinar yang sama.</p>
<ul><li>Latihan 1: Tentukan bayangan $C = (3, -6, 0, 1)$ pada bidang fokal $Z = 0$ dan jelaskan maknanya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas proyeksi sentral dasar; parameter intrinsik dan ekstrinsik kamera dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menjembatani perspektif pelukis Bab 11 dengan model aljabar kamera lubang jarum Bab 14.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan $Z \lt 0$ menghasilkan koordinat gambar bagi titik belakang kamera; lakukan *clipping* dengan syarat $Z \gt 0$.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Brannan, Esplen, & Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>B. Proyeksi paralel (ortografik dan miring) sebagai kasus batas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan matriks proyeksi ortografik atau afin sebagai batas proyeksi sentral.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pusat proyeksi di tak hingga $\mathbf{d}_\infty = [d_x : d_y : d_z : 0]^T$.</li>
<li>Proyeksi ortografik: $\mathbf{x} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} \mathbf{X}$.</li>
<li>Proyeksi paralel mempertahankan garis sejajar dan rasio panjang, berguna untuk gambar teknik isometrik atau ortografik.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika jarak kamera $Z_0$ sangat besar dan $f = s Z_0$, maka bagi objek dengan $|\Delta Z| \ll Z_0$, berlaku $\frac{f X}{Z_0 + \Delta Z} \approx s X$. Proyeksi perspektif mendekati proyeksi ortografik berskala $s$, bagian dari transformasi afin.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk membedakan perspektif dari proyeksi ortografik atau afin (*weak perspective*):</p>
<ul>
<li>1. Hitung rasio ketebalan objek $\Delta Z$ terhadap jarak kamera rata-rata $Z_0$.</li>
<li>2. Jika $\Delta Z / Z_0 \ll 1$ (misal $\lt 0{,}05$ pada potret telefoto jauh atau mikroskop), penyusutan kedalaman $\lt 5\%$ dan model ortografik terskala memadai.</li>
<li>3. Jika $\Delta Z / Z_0$ besar, gunakan proyeksi sentral penuh.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gedung setinggi $30\text{ m}$ dengan kedalaman $\Delta Z = 20\text{ m}$ difoto dari $Z_0 = 2000\text{ m}$ memakai lensa $f = 1000\text{ mm}$. Rasio $\Delta Z / Z_0 = 0{,}01$, sehingga selisih ukuran depan dan belakang hanya $1\%$; gambar tampak nyaris ortografik tanpa titik hilang mencolok.</p>
<ul><li>Latihan 1: Tuliskan matriks proyeksi miring (*oblique projection*) $3\times 4$ untuk arah sinar $\mathbf{d} = (0{,}5, 0{,}5, 1, 0)^T$ ke bidang $Z=0$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini berfokus pada batas ortografik dan afin; kalibrasi kamera perspektif dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menghubungkan hierarki transformasi Bab 4.E dengan kondisi fisik pengambilan gambar.</p>
<h4>Kesalahan umum</h4>
<p>Efek kompresi perspektif telefoto berasal dari jarak kamera $Z_0$ yang jauh, bukan perubahan ruang oleh lensa.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 (Camera Models — Cameras at Infinity).</p>
</details>

<details>
<summary><h3>C. Proyeksi sentral antar dua bidang datar menginduksi homografi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan homografi $H_{3\times 3}$ dari kamera $P_{3\times 4}$ untuk objek pada bidang $Z_{\text{dunia}} = 0$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pembatasan $\mathbf{X} = (X, Y, 0, 1)^T$ pada bidang dunia.</li>
<li>Menghapus kolom ketiga dari $P = [\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_3, \mathbf{p}_4]$ menghasilkan $H = [\mathbf{p}_1, \mathbf{p}_2, \mathbf{p}_4]$.</li>
<li>Dua foto bidang yang sama berkaitan melalui $H_{21} = H_2 H_1^{-1}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika titik objek berada pada $Z = 0$, maka $\mathbf{x} = P [X, Y, 0, 1]^T = [\mathbf{p}_1,\; \mathbf{p}_2,\; \mathbf{p}_4] [X, Y, 1]^T = H \mathbf{x}_{\text{bidang}}$. Untuk dua kamera, $\mathbf{x}_2 = (H_2 H_1^{-1})\mathbf{x}_1$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memperoleh homografi dua pandangan bidang datar:</p>
<ul>
<li>1. Tetapkan bidang target pada $Z_{\text{dunia}} = 0$.</li>
<li>2. Hapus kolom ketiga dari matriks kamera 1 dan 2 untuk memperoleh $H_1$ dan $H_2$ berukuran $3\times 3$.</li>
<li>3. Gunakan $\mathbf{x}_2 = H_2 (H_1^{-1} \mathbf{x}_1)$; $H_1$ invertibel jika pusat kamera tidak berada pada bidang itu.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Jika kamera hanya berputar pada pusat optik tanpa translasi ($\mathbf{t} = \mathbf{0}$), titik 3D pada semua kedalaman terhubung oleh $H = K_2 R K_1^{-1}$, dasar jahitan panorama. Hubungan homografi juga berlaku pada lantai datar saat kamera berpindah.</p>
<ul><li>Latihan 1: Buktikan bahwa kamera yang berotasi sebesar sudut $\theta$ di tempatnya ($P_1 = K[I \mid \mathbf{0}]$ dan $P_2 = K[R \mid \mathbf{0}]$) menghasilkan homografi $H = K R K^{-1}$ karena kedalaman $Z$ saling meniadakan.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini mencakup bidang datar dan rotasi murni; geometri epipolar objek 3D umum tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menjelaskan keberhasilan DLT 2D (Bab 4.D) untuk rektifikasi fasad dan dokumen (Bab 15 & 17).</p>
<h4>Kesalahan umum</h4>
<p>Homografi tunggal tidak menggabungkan objek 3D dekat dari posisi kamera berbeda karena kedalaman berbeda menimbulkan paralaks.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 13; Szeliski, Computer Vision.</p>
</details>

<details>
<summary><h3>D. Irisan kerucut sebagai proyeksi sentral lingkaran</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa lingkaran terproyeksi menjadi elips, parabola, atau hiperbola.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sinar dari pusat $O$ melalui lingkaran di $\Pi_1$ membentuk kerucut proyeksi.</li>
<li>Irisan bidang gambar $\Pi_2$: tidak memotong bidang fokal (elips), menyinggungnya (parabola), atau memotongnya pada dua garis (hiperbola).</li>
<li>Klasifikasi ini sesuai dengan irisan konik terhadap $\ell_\infty$ (Bab 9.A).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sinar dari puncak $O$ melalui lingkaran membentuk kerucut kuadratik sejati. Jenis perpotongan dengan bidang gambar bergantung pada banyaknya pembangkit sejajar $\Pi_2$ yang memotong $\ell_\infty$ milik $\Pi_2$: $0$ (elips), $1$ (parabola), atau $2$ (hiperbola).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memprediksi jenis bayangan lingkaran:</p>
<ul>
<li>1. Gambar bidang $\Pi_0$ sejajar $\Pi_2$ yang melewati puncak $O$.</li>
<li>2. Periksa perpotongan bidang fokal $\Pi_0$ dengan lingkaran asli.</li>
<li>3. Jika lingkaran tidak berpotongan: elips; bersinggungan di $1$ titik: parabola; berpotongan di $2$ titik: hiperbola.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kerucut cahaya senter pada dinding menghasilkan lingkaran saat tegak lurus, elips saat dimiringkan, parabola saat tepinya sejajar dinding, dan hiperbola saat kemiringan lebih jauh membuat sebagian sinar melewati belakang garis singgung.</p>
<ul><li>Latihan 1: Jelaskan mengapa lingkaran yang memotong bidang fokal hanya menghasilkan satu cabang hiperbola di depan kamera ($Z \gt 0$), sedangkan cabang lain berada di belakangnya ($Z \lt 0$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini membahas geometri kerucut proyeksi di $\mathbb{R}^3$, bukan persamaan kuadrik umum.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menyatukan kerucut klasik Apollonius, proyeksi sentral Bab 13, dan klasifikasi konik Bab 9.A.</p>
<h4>Kesalahan umum</h4>
<p>Bayangan lingkaran tidak selalu elips; pemotongan bidang fokal dapat menghasilkan parabola atau hiperbola.</p>
<p><strong>Sumber:</strong> Brannan, Esplen, & Gray (2012), Bab 1 & 4; Coxeter (2003), Bab 8.</p>
</details>

<details>
<summary><h3>E. Sifat kedalaman terbalik dan batas bidang fokal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memprediksi bayangan segmen 3D yang melintasi bidang fokal $Z = 0$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tanda koordinat $(x, y) = (fX/Z, fY/Z)$ terbalik ketika $Z$ berubah dari positif ke negatif.</li>
<li>Segmen yang menembus $Z = 0$ terbelah menjadi dua sinar menuju $\pm\infty$ pada bidang afin gambar.</li>
<li>Dalam $\mathbb{RP}^2$, segmen tersebut tetap kontinu saat melintasi $\ell_\infty$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Segmen $\mathbf{X}(t) = (1-t)\mathbf{A} + t\mathbf{B}$ dengan $Z_A \gt 0$ dan $Z_B \lt 0$ melewati bidang fokal pada $t^* = \frac{Z_A}{Z_A - Z_B}$. Bayangannya di $\mathbb{RP}^2$ melintasi $\ell_\infty$ tepat pada $t^*$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk melacak segmen yang melintasi bidang fokal:</p>
<ul>
<li>1. Periksa tanda $Z_A$ dan $Z_B$; bila berbeda, titik potongnya $t^* = Z_A / (Z_A - Z_B)$.</li>
<li>2. Bagian dengan $Z \gt 0$ bergerak dari bayangan $A$ menuju tak hingga dalam arah $(X(t^*), Y(t^*))$.</li>
<li>3. Bagian dengan $Z \lt 0$ muncul di sisi seberang menuju bayangan $B$; kamera nyata membuangnya dengan *near-plane clipping*.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Titik $A = (1, 1, 2)$ dan $B = (1, 1, -2)$ dihubungkan oleh segmen sejajar sumbu $Z$ pada $(X,Y)=(1,1)$. Pada $Z=1$ bayangan $A$ adalah $(0{,}5, 0{,}5)$; ketika $t \to 0{,}5^-$ ($Z \to 0^+$), bayangan menuju $(+\infty, +\infty)$, melintasi $\ell_\infty$ di $[1:1:0]$, lalu untuk $Z \lt 0$ berlanjut dari $(-\infty, -\infty)$ ke $(-0{,}5, -0{,}5)$.</p>
<ul><li>Latihan 1: Cari titik potong bidang fokal $Z=0$ untuk segmen antara $A=(2, 0, 3)$ dan $B=(-1, 3, -1)$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Bagian ini menutup proyeksi sentral abstrak sebelum pembahasan parameter kamera nyata di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menghubungkan sifat tertutup garis projektif Bab 1.C dengan perilaku numerik proyeksi 3D.</p>
<h4>Kesalahan umum</h4>
<p>Tanpa *clipping*, titik $Z \lt 0$ di belakang kamera tampak terbalik pada gambar.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6; Shirley & Marschner, Fundamentals of Computer Graphics.</p>
</details>

</details>
<details>
<summary><h2>Bab 14: Geometri kamera lubang jarum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model kamera lubang jarum melalui kalibrasi intrinsik, transformasi ekstrinsik, proyeksi, dan perspektif.</p>

<details>
<summary><h3>A. Model fisik kamera lubang jarum dan pembalikan bayangan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan proyeksi segitiga sebangun serta membedakan sensor terbalik ($Z = -f$) dan bidang maya tegak ($Z = +f$).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lubang jarum (*pinhole*) di pusat optik $O$ menyaring satu sinar dari setiap titik objek.</li>
<li>Sensor nyata membalik citra pada $Z = -f$: $(x, y) = (-f X/Z, -f Y/Z)$.</li>
<li>Bidang maya di depan pusat optik, $Z = +f$, menghasilkan $(x, y) = (f X/Z, f Y/Z)$ tanpa tanda minus.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Segitiga sebangun memberi $x_{\text{sensor}} = -f\frac{X}{Z}$; untuk aljabar tanpa pembalikan, visi komputer memakai bidang maya $Z = +f$ dengan $x = f\frac{X}{Z},\; y = f\frac{Y}{Z}$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung ukuran citra sensor dari objek nyata:</p>
<ul>
<li>1. Samakan satuan jarak objek $Z$ dan tinggi objek $H$.</li>
<li>2. Hitung tinggi citra: $h_{\text{mm}} = f_{\text{mm}} \cdot \frac{H}{Z}$.</li>
<li>3. Untuk memperoleh piksel, bagi $h_{\text{mm}}$ dengan ukuran fisik piksel (pitch piksel $\Delta p$).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gedung setinggi $H = 40\text{ m}$ dipotret dari $Z = 100\text{ m}$ dengan lensa $f = 50\text{ mm}$ dan sensor *full-frame* setinggi $24\text{ mm}$. Tinggi bayangan ialah $h = 50\text{ mm} \cdot \frac{40}{100} = 20\text{ mm}$, hampir memenuhi bingkai.</p>
<ul><li>Latihan 1: Tentukan jarak $Z$ agar gedung $40\text{ m}$ memenuhi sensor $24\text{ mm}$ dengan lensa $f = 35\text{ mm}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas geometri optik lubang jarum ideal, bukan difraksi gelombang atau aberasi lensa kaca.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan proyeksi sentral Bab 13 dengan matriks kalibrasi kamera pada Subbab 14.B–14.C.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mencampur satuan objek dan jarak, atau membandingkan milimeter dengan piksel tanpa konversi yang tepat.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1.</p>
</details>

<details>
<summary><h3>B. Matriks kalibrasi intrinsik K: Fokus, titik utama, dan skala piksel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun $K$ dari fokus $f$, ukuran piksel $(m_x, m_y)$, titik utama $(c_x, c_y)$, dan *skew* $s$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fokus dalam piksel: $\alpha_x = f m_x$, $\alpha_y = f m_y$.</li>
<li>Titik utama (*principal point*) $(c_x, c_y)$ umumnya dekat pusat resolusi $(W/2, H/2)$.</li>
<li>Matriks intrinsik lengkap: $K = \begin{pmatrix} \alpha_x & s & c_x \\ 0 & \alpha_y & c_y \\ 0 & 0 & 1 \end{pmatrix}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dari koordinat kamera ternormalisasi $(X_c/Z_c,\; Y_c/Z_c,\; 1)^T$, koordinat piksel homogen $\mathbf{u} = [u : v : 1]^T$ diperoleh melalui $\mathbf{u} = K \begin{pmatrix} X_c \\ Y_c \\ Z_c \end{pmatrix}$. Matriks $K$ memiliki $5$ derajat kebebasan internal ($4$ bila $s = 0$).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung piksel titik 3D dalam koordinat kamera:</p>
<ul>
<li>1. Susun $K$: $\alpha_x = f / \Delta p_x$, $\alpha_y = f / \Delta p_y$, $s=0$, dan $(c_x, c_y) = (W/2, H/2)$.</li>
<li>2. Kalikan $\mathbf{u}_{\text{hom}} = K \mathbf{X}_c$.</li>
<li>3. Bagi dua komponen pertama dengan komponen ketiga ($Z_c$) untuk memperoleh $(u, v)$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kamera $1920 \times 1080$ piksel memiliki $\alpha_x = \alpha_y = 1600\text{ px}$, $s = 0$, dan $c_x = 960, c_y = 540$. Untuk $\mathbf{X}_c = (1{,}5,\; -0{,}5,\; 5{,}0)^T$, diperoleh $K \mathbf{X}_c = (1600(1{,}5)+960(5),\; 1600(-0{,}5)+540(5),\; 5)^T = (7200,\; 1900,\; 5)^T$, sehingga $(u, v) = (1440,\; 380)$.</p>
<ul><li>Latihan 1: Hitung piksel titik $\mathbf{X}_c = (-2{,}0,\; 1{,}0,\; 10{,}0)^T$ pada kamera yang sama.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas parameter internal $K$; posisi dan orientasi kamera di dunia 3D dibahas pada Subbab 14.C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menguraikan parameter intrinsik dalam matriks proyeksi kamera standar.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap titik utama selalu pusat citra; lensa atau pemotongan gambar dapat menggesernya puluhan piksel.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1.</p>
</details>

<details>
<summary><h3>C. Parameter ekstrinsik: Rotasi R dan translasi t kamera di dunia 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengubah koordinat titik dunia menjadi koordinat kamera memakai $R$ dan $\mathbf{t} = -R\mathbf{C}$.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Koordinat dunia $\mathbf{X}_w$ dan kamera terkait oleh $\mathbf{X}_c = R(\mathbf{X}_w - \mathbf{C}) = R\mathbf{X}_w + \mathbf{t}$.</li>
<li>Pusat kamera dunia dan translasi berhubungan melalui $\mathbf{t} = -R\mathbf{C}$.</li>
<li>Matriks proyeksi $3\times 4$: $P = K[R \mid \mathbf{t}]$ (total $5 + 3 + 3 = 11$ DOF).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk kamera di $\mathbf{C} \in \mathbb{R}^3$ dengan orientasi ortogonal $R \in SO(3)$ (barisnya menyatakan sumbu kanan, bawah, dan pandang), proyeksi titik homogen dunia ialah $\mathbf{x} = K[R \mid -R\mathbf{C}]\mathbf{X}_w$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyusun $P = K[R \mid \mathbf{t}]$:</p>
<ul>
<li>1. Tentukan pusat $\mathbf{C}$ di koordinat dunia dan rotasi $R$ dari dunia ke kamera.</li>
<li>2. Hitung $\mathbf{t} = -R\mathbf{C}$, bukan $+\mathbf{C}$.</li>
<li>3. Gabungkan $M = [R \mid \mathbf{t}]$ ($3\times 4$), lalu hitung $P = KM$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Kamera di $\mathbf{C} = (0, -10, 2)^T$ menghadap $+Y$ dunia, dengan sumbu atas kamera menuju $+Z$ dunia (sumbu bawah $-Z$). Baris $R$ adalah kanan $(1,0,0)$, bawah $(0,0,-1)$, pandang $(0,1,0)$; jadi $R = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}$ ($\det R = +1$) dan $\mathbf{t} = -R\mathbf{C} = (0, 2, 10)^T$. Titik $(2, 0, 2, 1)^T$ menjadi $\mathbf{X}_c = R(2,0,2)^T + (0,2,10)^T = (2, 0, 10)^T$, berjarak $10$ di depan kamera.</p>
<ul><li>Latihan 1: Verifikasi bahwa $P\mathbf{C}_{\text{hom}} = \mathbf{0}$, yakni pusat kamera berada di ruang nol $P$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas $P = K[R \mid \mathbf{t}]$ untuk kamera lubang jarum, tanpa distorsi non-linear.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan parameter internal Subbab 14.B dan parameter eksternal menjadi model kamera standar.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengganti $\mathbf{t} = -R\mathbf{C}$ dengan $+\mathbf{C}$ atau memakai $R^T$ terbalik sehingga titik depan dianggap di belakang.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6, Bagian 6.1–6.2.</p>
</details>

<details>
<summary><h3>D. Sudut pandang (FOV), panjang fokus, dan efek kompresi perspektif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung FOV dan menunjukkan bahwa *zoom* dari posisi tetap memperbesar citra tanpa mengubah perspektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sudut pandang: $\text{FOV} = 2\arctan\left(\frac{W}{2f}\right)$.</li>
<li>Pada pusat kamera tetap, perubahan $f$ hanya mengalikan citra dengan homografi $K_2 K_1^{-1}$.</li>
<li>*Dolly Zoom* (efek Vertigo) mendekatkan kamera sambil memperlebar lensa, dengan $f/Z$ tetap untuk subjek utama.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dua kamera berpusat sama $\mathbf{C}$ dan berorientasi sama, tetapi memiliki fokus $f_1$ dan $f_2$, terkait melalui $(u_2 - c_x) = \frac{f_2}{f_1}(u_1 - c_x)$. Perspektif relatif berubah hanya jika rasio $\frac{Z_{\text{belakang}}}{Z_{\text{depan}}}$ berubah, yaitu saat kamera berpindah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung FOV dan merancang *dolly zoom*:</p>
<ul>
<li>1. Hitung FOV horizontal dari lebar sensor $W$ dan fokus $f$: $\text{FOV}_h = 2\arctan(W/(2f))$.</li>
<li>2. Agar ukuran subjek tetap saat kedalaman $Z$ berubah, pertahankan rasio $f / Z = \text{konstan}$.</li>
<li>3. Bandingkan latar pada $Z + \Delta Z$: $\frac{f}{Z + \Delta Z} = \frac{f/Z}{1 + \Delta Z/Z}$; ukuran relatifnya membesar saat $Z$ diperbesar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Sensor *full-frame* ($W = 36\text{ mm}$) dengan $f = 24\text{ mm}$ memberi $\text{FOV}_h = 2\arctan(18/24) \approx 73{,}7^\circ$; $f = 50\text{ mm}$ memberi $39{,}6^\circ$; $f = 200\text{ mm}$ memberi $10{,}3^\circ$. Subjek pada $Z_1 = 2\text{ m}$ dipotret dengan $f = 24\text{ mm}$ dan gedung latar pada $Z_2 = 22\text{ m}$ ($11\times$ lebih jauh), sehingga gedung tampak mengecil $11\times$. Jika fotografer mundur ke $Z_1 = 10\text{ m}$ dengan $f = 120\text{ mm}$ ($Z_2 = 30\text{ m}$, hanya $3\times$ lebih jauh), ukuran subjek tetap, tetapi gedung tampak $3{,}67\times$ lebih besar di belakangnya.</p>
<ul><li>Latihan 1: Hitung $\text{FOV}$ diagonal sensor $36\text{ mm} \times 24\text{ mm}$ (diagonal $43{,}27\text{ mm}$) dengan lensa $35\text{ mm}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini berfokus pada perspektif lubang jarum, bukan kedalaman ruang (*bokeh*/bukaan diafragma).</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menjelaskan kesalahpahaman fotografi melalui aljabar proyeksi $P = K[R \mid \mathbf{t}]$.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyalahkan lensa lebar atas hidung membesar atau lensa tele atas wajah rata; jarak kamera penyebabnya.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6.</p>
</details>

<details>
<summary><h3>E. Kalibrasi kamera sederhana dari objek bermarka dan dekomposisi P</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguraikan langkah kalibrasi DLT 3D dan memisahkan $K$ dari rotasi $R$ melalui dekomposisi RQ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>DLT 3D memakai $N \ge 6$ titik dunia $(X_i, Y_i, Z_i)$ dan piksel $(u_i, v_i)$ untuk memperoleh $P_{3\times 4}$.</li>
<li>Dekomposisi RQ memfaktorkan submatriks kiri $3\times 3$, $M = K R$, dengan $K$ segitiga atas dan $R$ ortogonal.</li>
<li>Pusat kamera diperoleh dari ruang nol $P$: $P\mathbf{C} = \mathbf{0}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk $P = [M \mid \mathbf{p}_4] = [KR \mid K\mathbf{t}]$, dekomposisi RQ memisahkan $M$ menjadi $K$ (diagonal positif) dan $R$ ortogonal; kemudian $\mathbf{t} = K^{-1}\mathbf{p}_4$ dan $\mathbf{C} = -M^{-1}\mathbf{p}_4$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguraikan $P = [M \mid \mathbf{p}_4]$ menjadi parameter fisik:</p>
<ul>
<li>1. Estimasikan $P$ dari $\ge 6$ titik 3D yang **tidak sebidang**; titik koplanar membuat DLT 3D merosot.</li>
<li>2. Terapkan RQ (bukan QR!) pada $M$ sehingga $M = KR$; sesuaikan tanda kolom $R$ atau baris $K$ agar diagonal $K$ positif dan $\det R = +1$.</li>
<li>3. Hitung posisi kamera dunia dengan $\mathbf{C} = -M^{-1}\mathbf{p}_4$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Diberikan $P = \begin{pmatrix} 1000 & 0 & 500 & -2000 \\ 0 & 1000 & 400 & -1000 \\ 0 & 0 & 1 & -5 \end{pmatrix}$. Submatriks kiri $M = \begin{pmatrix} 1000 & 0 & 500 \\ 0 & 1000 & 400 \\ 0 & 0 & 1 \end{pmatrix}$ sudah segitiga atas, sehingga $K = M$ ($lpha_x = \alpha_y = 1000, c_x = 500, c_y = 400$) dan $R = I$. Vektor translasi $\mathbf{t} = K^{-1}\mathbf{p}_4 = (0{,}5,\; 1,\; -5)^T$, maka $\mathbf{C} = -\mathbf{t} = (-0{,}5,\; -1,\; 5)^T$.</p>
<ul><li>Latihan 1: Verifikasi $K \mathbf{t} = (-2000, -1000, -5)^T$ dan uji $P \mathbf{C}_{\text{hom}} = \mathbf{0}$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas prinsip DLT 3D dan RQ, bukan kalibrasi papan catur multi-pandangan Zhang secara lengkap.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyiapkan dasar kamera lubang jarum untuk koreksi perspektif pada Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai QR ($M = QR$) alih-alih RQ ($M = KR$); QR membalik urutan matriks ortogonal dan segitiga atas.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 7 (Computation of the Camera Matrix P).</p>
</details>

<details>
<summary><h3>F. Distorsi lensa radial dan batas model lubang jarum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali distorsi radial foto sudut lebar dan menerapkan model Brown–Conrady sebelum rektifikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Distorsi barel ($k_1 \lt 0$) membuat garis lurus melengkung cembung ke luar di tepi foto.</li>
<li>Distorsi bantal (*pincushion*, $k_1 \gt 0$) membuat garis melengkung cekung ke dalam.</li>
<li>Model radial polinomial: $x_d = x_u(1 + k_1 r^2 + k_2 r^4)$ terhadap pusat distorsi.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam koordinat ternormalisasi dengan $r^2 = x_u^2 + y_u^2$, distorsi mengubah $(x_u, y_u)$ menjadi $(x_d, y_d) = (1 + k_1 r^2 + k_2 r^4)(x_u, y_u)$. Karena non-linear, distorsi melengkungkan garis dan perlu dikoreksi (*undistort*) sebelum homografi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memproses foto sebelum analisis projektif:</p>
<ul>
<li>1. Periksa kelurusan tepi bangunan atau kusen dekat tepi bingkai.</li>
<li>2. Jika garis melengkung, gunakan koefisien $(k_1, k_2)$ untuk meluruskan citra (*undistortion*).</li>
<li>3. Setelah model lubang jarum linear terpenuhi, hitung homografi $H$ atau titik hilang.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Lensa *action cam* dengan $k_1 = -0{,}25$ pada koordinat ternormalisasi menggeser titik sudut dengan $r = 0{,}8$ ($r^2 = 0{,}64$) ke pusat sebesar faktor $1 - 0{,}25(0{,}64) = 0{,}84$ ($16\%$ lebih dekat), sehingga garis horison lurus melengkung seperti parabola.</p>
<ul><li>Latihan 1: Hitung faktor pergeseran radial untuk $r = 0{,}2$ dan $r = 0{,}9$ saat $k_1 = -0{,}25$, lalu jelaskan mengapa pusat hampir tidak terpengaruh.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menunjukkan batas model lubang jarum linear sebelum pembahasan rektifikasi foto pada Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan geometri kamera ideal Subbab 14.A–E dengan praproses foto nyata pada Bab 15 dan Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Jangan meluruskan distorsi *fisheye* hanya dengan perspektif; transformasi projektif $PGL(3,\mathbb{R})$ tidak mengubah garis lengkung menjadi garis lurus.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 7 (Radial Distortion).</p>
</details>

</details>
<details>
<summary><h2>Bab 15: Koreksi perspektif foto</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas homografi, rektifikasi bertahap, dan resampling untuk meluruskan foto bidang datar.</p>

<details>
<summary><h3>A. Masalah rektifikasi foto miring (keystoning) pada dokumen dan fasad</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca membedakan pemotongan atau rotasi biasa dari rektifikasi perspektif dan mengenali syarat penggunaan homografi tunggal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Efek <em>keystoning</em>: sisi sejajar tampak mengerucut ketika bidang sensor tidak sejajar bidang objek.</li>
<li>Rektifikasi tunggal berlaku jika objek sasaran berada pada satu bidang datar (<em>coplanar</em>).</li>
<li>Pemetaan balik: $\mathbf{x}_{\text{lurus}} = H\mathbf{x}_{\text{foto}}$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Foto miring objek datar dapat dipulihkan ke tampilan tegak lurus (<em>fronto-parallel</em>) dengan satu homografi $H \in PGL(3,\mathbb{R})$, setelah distorsi lensa radial dihilangkan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kelayakan koreksi sebelum memproses foto:</p>
<ul>
<li>Pastikan objek berada pada satu bidang, misalnya kertas atau satu sisi dinding rata.</li>
<li>Waspadai bagian yang menonjol, seperti balkon atau atap, karena dapat mengalami paralaks.</li>
<li>Pilih metode: empat titik sudut (Subbab 15.B) atau garis hilang dan sudut siku-siku (Subbab 15.C).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pemindai dokumen ponsel mendeteksi empat sudut kertas A4 berbentuk trapesium, lalu menghitung homografi $H$ menuju persegi panjang berasio $1 : \sqrt{2}$.</p>
<ul><li>Latihan 1: Mengapa piringan hitam atau lukisan berbingkai dapat diluruskan dengan satu homografi, sedangkan patung 3D tidak?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengenalkan rektifikasi planar; algoritma komputasinya dibahas pada Subbab 15.B–15.C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan teorema homografi bidang datar (Bab 13.C) pada pemrosesan citra sehari-hari.</p>
<h4>Kesalahan umum</h4>
<p>Jangan luruskan dua dinding tegak lurus dengan satu homografi; proseslah bidang berbeda secara terpisah.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
</details>

<details>
<summary><h3>B. Rektifikasi langsung dengan empat titik sudut berkorespondensi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca memilih empat sudut foto, menetapkan koordinat tujuan sesuai rasio asli, lalu menghitung homografi koreksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih titik sumber $\mathbf{p}_1, \dots, \mathbf{p}_4$ dalam urutan melingkar konsisten.</li>
<li>Tetapkan titik tujuan $(0,0), (W,0), (W,H), (0,H)$ sesuai rasio objek.</li>
<li>Bedakan kasus rasio aspek $W/H$ diketahui dan tidak diketahui.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk empat sudut foto $(x_i, y_i)$ ($i=1..4$) dan ukuran target $W,H$, DLT menghitung $H_{\text{rect}}$ dari pasangan $(x_i, y_i) \leftrightarrow (u_i, v_i)$ pada persegi panjang $[0,W]\times[0,H]$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah rektifikasi empat titik:</p>
<ul>
<li>1. Ukur empat sudut bidang dengan urutan melingkar, misalnya kiri-atas, kanan-atas, kanan-bawah, kiri-bawah.</li>
<li>2. Tentukan kanvas $(W, H)$ berdasarkan rasio fisik objek, misalnya A4: $1 : 1{,}414$, kartu kredit: $85{,}6 : 53{,}98$.</li>
<li>3. Hitung $H_{\text{rect}}$ dengan DLT (Bab 4.D), lalu gunakan pemetaan piksel mundur (<em>inverse warping</em>).</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Poster $60\text{ cm} \times 90\text{ cm}$ ($W:H = 2:3$) memiliki sudut foto $(200, 150), (700, 120), (820, 780), (140, 750)$. Tetapkan tujuan $(0,0), (600,0), (600,900), (0,900)$ pada kanvas $600 \times 900$ piksel; susun $8$ persamaan DLT untuk memperoleh $H_{\text{rect}}$ secara eksak.</p>
<ul><li>Latihan 1: Jika ukuran asli jendela tidak diketahui, apa yang dapat dipulihkan dengan pemetaan ke persegi $[0, 1000]\times[0, 1000]$?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas empat sudut diketahui; rektifikasi tanpa sudut diketahui dijelaskan pada Subbab 15.C.</p>
<h4>Keterkaitan</h4>
<p>Metode ini menerapkan Teorema Dasar (Bab 4.C) dan DLT (Bab 4.D) secara langsung.</p>
<h4>Kesalahan umum</h4>
<p>Jangan gunakan kanvas persegi ($W=H$) untuk objek persegi panjang tanpa menyesuaikan rasio aspek aslinya.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4.</p>
</details>

<details>
<summary><h3>C. Rektifikasi bertahap: Pemulihan afin lalu pemulihan metrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca menjalankan rektifikasi dua tahap: memulihkan $\ell_\infty$ secara afin, kemudian mengembalikan sudut siku-siku.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tahap afin: temukan $\mathbf{v}_1, \mathbf{v}_2$, hitung $\mathbf{l}_\infty^{\text{img}} = \mathbf{v}_1 \times \mathbf{v}_2 = [l_1 : l_2 : l_3]^T$, lalu gunakan $H_A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ l_1 & l_2 & l_3 \end{pmatrix}$.</li>
<li>Tahap metrik: gunakan dua pasang garis tegak lurus $(\mathbf{l}_i, \mathbf{m}_i)$ untuk menentukan konik dual $C_\infty^*$ atau $S = K K^T$ dengan 2 DOF.</li>
<li>Metode ini memerlukan sifat paralel dan siku-siku, bukan koordinat pasti.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Matriks $H_A$ memetakan garis hilang ke garis tak hingga: $H_A^{-T}\mathbf{l}_\infty^{\text{img}} = [0:0:1]^T$. Selanjutnya, persamaan $\mathbf{l}_i'^T \begin{pmatrix} S & \mathbf{0} \\ \mathbf{0}^T & 0 \end{pmatrix} \mathbf{m}_i' = 0$ menentukan $S = \begin{pmatrix} s_{11} & s_{12} \\ s_{12} & s_{22} \end{pmatrix}$ hingga skala, lalu $K = \operatorname{chol}(S)$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Prosedur rektifikasi berdasarkan geometri foto:</p>
<ul>
<li>1. Tentukan dua titik hilang $\mathbf{v}_1, \mathbf{v}_2$ dari dua pasang garis sejajar; hitung $\mathbf{l} = \mathbf{v}_1 \times \mathbf{v}_2$ dan normalkan agar $l_3 \neq 0$.</li>
<li>2. Terapkan $H_A$ agar garis sejajar kembali sejajar pada citra.</li>
<li>3. Pilih dua pasang garis tegak lurus, selesaikan sistem linear $2\times 3$ untuk $(s_{11}, s_{12}, s_{22})$, lalu terapkan $H_M = \text{diag}(K^{-1}, 1)$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk lantai ubin, $\mathbf{v}_1 = [1000 : 0 : 1]^T$ dan $\mathbf{v}_2 = [0 : 500 : 1]^T$. Garis hilangnya $\mathbf{l} = [1000:0:1] \times [0:500:1] = [-500 : -1000 : 500000]^T \sim [-0{,}001 : -0{,}002 : 1]^T$. Matriks $H_A = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -0{,}001 & -0{,}002 & 1 \end{pmatrix}$ mengembalikan garis hilang ke $\ell_\infty$.</p>
<ul><li>Latihan 1: Verifikasi bahwa $H_A^{-T} [-0{,}001 : -0{,}002 : 1]^T = [0 : 0 : 1]^T$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas metode dua tahap; metode langsung melalui $C_\infty^*$ ber-5 DOF hanya disinggung.</p>
<h4>Keterkaitan</h4>
<p>Metode ini menghubungkan dekomposisi $H = H_S H_A H_P$ (Bab 4.E) dan titik sirkular (Bab 5.E).</p>
<h4>Kesalahan umum</h4>
<p>Jangan gunakan pasangan garis tegak lurus sejajar satu sama lain; persamaan identik membuat sistem $S$ kurang peringkat.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2, Bagian 2.7 (Recovery of Affine and Metric Properties).</p>
</details>

<details>
<summary><h3>D. Pemetaan piksel mundur (inverse warping) dan interpolasi citra</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca membedakan <em>forward mapping</em> dari <em>inverse mapping</em> dan menghitung intensitas melalui interpolasi bilinear.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Forward warping</em> menimbulkan lubang dan tumpang tindih piksel pada kanvas tujuan.</li>
<li><em>Inverse warping</em> mencari sumber $\mathbf{x}_{\text{src}} = H^{-1}\mathbf{u}$ untuk setiap piksel tujuan $(u, v)$.</li>
<li>Interpolasi mencakup <em>nearest neighbor</em>, <em>bilinear</em> (4 tetangga), dan <em>bicubic</em> (16 tetangga).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam <em>inverse warping</em>, piksel tujuan $(u, v)$ dipetakan ke $(x, y) = \pi(H^{-1}[u, v, 1]^T)$. Nilainya diperoleh dengan interpolasi dari empat piksel sekitar $\lfloor x \rfloor, \lceil x \rceil, \lfloor y \rfloor, \lceil y \rceil$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Langkah merender citra rektifikasi:</p>
<ul>
<li>1. Tentukan kotak batas (<em>bounding box</em>) tujuan dengan memetakan empat sudut citra sumber melalui $H$.</li>
<li>2. Untuk setiap piksel tujuan $(u, v)$, hitung $(x, y)$ melalui $H^{-1}[u, v, 1]^T$.</li>
<li>3. Jika koordinat berada dalam citra sumber, gunakan bobot bilinear $(1-\alpha)(1-\beta)I_{00} + \alpha(1-\beta)I_{10} + (1-\alpha)\beta I_{01} + \alpha\beta I_{11}$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Piksel tujuan $(u,v) = (300, 400)$ dipetakan ke $(x, y) = (124{,}3,\; 210{,}7)$ ($lpha = 0{,}3, \beta = 0{,}7$). Dengan $I(124,210)=100$, $I(125,210)=120$, $I(124,211)=140$, $I(125,211)=160$, hasilnya $0{,}7(0{,}3)(100) + 0{,}3(0{,}3)(120) + 0{,}7(0{,}7)(140) + 0{,}3(0{,}7)(160) = 21 + 10{,}8 + 68{,}6 + 33{,}6 = 134{,}0$.</p>
<ul><li>Latihan 1: Hitung interpolasi bilinear untuk $(x, y) = (10{,}5, 20{,}5)$ jika keempat piksel sekitarnya bernilai $80, 100, 120, 160$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas <em>warping</em> dan interpolasi 2D; <em>antialiasing</em> MIP-mapping lanjut tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi komputasi Subbab 15.B–15.C agar hasil rektifikasi menjadi berkas citra.</p>
<h4>Kesalahan umum</h4>
<p>Jangan gunakan <em>forward warping</em> ($H\mathbf{x}_{\text{src}}$) saat memperbesar foto karena dapat meninggalkan lubang.</p>
<p><strong>Sumber:</strong> Szeliski, Computer Vision: Algorithms and Applications, Bab 3; Hartley & Zisserman (2004), Bab 4.</p>
</details>

<details>
<summary><h3>E. Batas koreksi perspektif dan kehilangan resolusi pada sudut ekstrem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca menaksir penurunan ketajaman di bagian jauh dan menentukan batas koreksi perspektif yang realistis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Jacobian homografi mengukur kerapatan piksel lokal.</li>
<li>Resolusi efektif menurun pada bagian objek yang jauh; teks dapat menjadi buram.</li>
<li>Koreksi parsial dapat menjaga proporsi bangunan dalam fotografi arsitektur.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada pemetaan $\mathbf{u} = H\mathbf{x}$, piksel di bagian jauh mewakili area dunia lebih luas (Jacobian $\det J \propto Z^3$ untuk bidang miring). Koreksi ekstrem memperbesar piksel sehingga hasil tampak buram.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nilai kelayakan koreksi sebelum menerapkannya:</p>
<ul>
<li>1. Bandingkan lebar tepi atas dan bawah, misalnya $200\text{ px}$ dan $1000\text{ px}$, dengan rasio $5:1$.</li>
<li>2. Jika rasio melebihi $3:1$, koreksi penuh meregangkan bagian atas lebih dari $3\times$; pertimbangkan koreksi parsial $70\%–80\%$ atau pemotongan.</li>
<li>3. Pastikan bidang tidak memotong garis hilang $\mathbf{l}_\infty^{\text{img}}$, karena titik di garis itu menuju tak hingga.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto gedung yang sangat mendongak, lebar puncak $150\text{ px}$ dibanding dasar $900\text{ px}$ menghasilkan rasio $6:1$. Menegakkan rusuk sepenuhnya meregangkan puncak $6\times$, memburamkan jendela, dan dapat memotong bagian bawah foto.</p>
<ul><li>Latihan 1: Apa akibat visual menjalankan `warpPerspective` pada seluruh foto jalan raya hingga garis cakrawala?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 15 dan mendasari evaluasi kasus bangunan tinggi pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan batas proyeksi sentral (Bab 13.E) dengan kendala kualitas citra nyata.</p>
<h4>Kesalahan umum</h4>
<p>Jangan rektifikasi melewati garis cakrawala; titik di atasnya dapat terpetakan dengan pembesaran tak terbatas.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
</details>

</details>
<details>
<summary><h2>Bab 16: Projektif pada desain panggung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan geometri projektif pada ilusi kedalaman, pemetaan proyeksi, backdrop, anamorfosis, dan cermin panggung.</p>

<details>
<summary><h3>A. Ilusi kedalaman panggung teater (forced perspective)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung penyusutan skala dan kemiringan lantai agar panggung dangkal tampak jauh dari kursi penonton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Lantai menanjak (<em>raked stage</em>) menaikkan garis cakrawala efektif.</li>
<li>Tinggi bangunan panggung menyusut progresif dari depan ke belakang ($H(z)$ menurun secara proyeksi sentral).</li>
<li>Dinding koridor menyempit ke belakang, bukan sejajar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Mata penonton acuan berada di $(0, h_0, -d_0)$. Koridor maya sepanjang $Z_{\text{maya}}$ dikompresi menjadi kedalaman fisik $z \in [0, L]$ di belakang proscenium melalui transformasi proyeksi 3D $(X', Y', Z')$ (elasi atau homologi ruang), dengan sinar pandang yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rancang koridor panggung dengan perspektif paksa sebagai berikut:</p>
<ul>
<li>1. Tetapkan mata penonton utama sebagai pusat proyeksi $O$ dan tinggi proscenium depan sebagai skala $1:1$.</li>
<li>2. Tentukan panjang panggung fisik $L$ dan panjang ilusi $L_{\text{maya}} \gt L$.</li>
<li>3. Gunakan pemetaan kedalaman $z = \frac{L \cdot Z_{\text{maya}}(d_0 + L)}{\dots}$, yaitu homologi ruang yang mempertahankan bidang depan $z=0$ dan mengirim $Z=\infty$ ke $z=L$ atau $L'$. Skalakan tinggi dan lebar dinding menurut jaraknya dari $O$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Di <em>Teatro Olimpico</em>, lorong jalan klasik yang seolah berpanjang ratusan meter dipadatkan ke ruang fisik hanya $\approx 12\text{ m}$ di belakang lengkung tengah. Lantai menanjak tajam, sedangkan bangunan ujung lorong menyusut hingga seukuran boneka ($\lt 1\text{ m}$), sehingga tampak sangat dalam dari kursi penonton.</p>
<ul>
<li>Latihan 1: Mata pengamat berada $10\text{ m}$ di depan panggung. Bangunan maya berjarak $30\text{ m}$ di belakang layar panggung (total $40\text{ m}$ dari mata), tetapi dibangun hanya $4\text{ m}$ di belakang layar (total $14\text{ m}$ dari mata). Tentukan faktor skala fisiknya ($14/40 = 0{,}35\times$).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas geometri ruang panggung, bukan pencahayaan teater maupun akustik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan proyeksi sentral 3D Bab 13 dan anamorfosis Bab 11.D pada arsitektur pertunjukan.</p>
<h4>Kesalahan umum</h4>
<p>Memiringkan dinding dan lantai tanpa satu pusat proyeksi $O$ menghasilkan garis cakrawala atap dan dasar bangunan berbeda.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Coxeter (2003), Bab 1.</p>
</details>

<details>
<summary><h3>B. Kalibrasi proyektor (projection mapping) pada bidang miring</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memodelkan proyektor sebagai kamera terbalik dan menghitung pra-distorsi agar gambar tepat mengenai permukaan target.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Proyektor merupakan kamera lubang jarum yang memancarkan cahaya keluar.</li>
<li>Empat sudut target dunia nyata dipasangkan dengan empat sudut piksel proyektor.</li>
<li>Pra-distorsi konten dinyatakan sebagai $I_{\text{proyektor}} = \text{warp}(I_{\text{konten}}, H^{-1})$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Empat sudut layar fisik yang diukur atau diperoleh melalui kamera umpan balik menentukan homografi $H$ dari konten datar ke piksel proyektor. Merender konten melalui $H$ sebelum dipancarkan mengoreksi distorsi perspektif akibat proyeksi miring.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalibrasi empat titik pada bidang panggung datar atau miring:</p>
<ul>
<li>1. Pancarkan pola uji, misalnya kisi putih, ke dinding panggung.</li>
<li>2. Geser empat sudut piksel uji $(u_i, v_i)$ pada perangkat lunak hingga berimpit dengan sudut panel fisik.</li>
<li>3. Hitung homografi $H$ dari sudut kanvas $(0,0), (W,0), (W,H), (0,H)$ ke $(u_i, v_i)$, lalu terapkan pada seluruh bingkai video.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Proyektor di balkon menyinari layar $4\text{ m} \times 3\text{ m}$ dari sudut miring. Tanpa koreksi, persegi panjang tampak melebar di bagian bawah (<em>keystoning</em>). Setelah empat sudut dipetakan ke koordinat piksel dan gambar dipra-distorsi dengan $H$, video tampil proporsional tepat di dalam bingkai $4\text{ m} \times 3\text{ m}$.</p>
<ul>
<li>Latihan 1: Jelaskan mengapa koreksi <em>keystone</em> pada proyektor kantor menerapkan matriks homografi $H$ sebelum chip DLP/LCD menampilkan gambar.</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup bidang planar atau beberapa bidang datar; permukaan lengkung dan patung 3D memerlukan kalibrasi 3D penuh.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini membalik rektifikasi foto Bab 15, dari analisis citra menjadi sintesis proyeksi panggung.</p>
<h4>Kesalahan umum</h4>
<p>Pra-distorsi digital ekstrem mengurangi piksel aktif, kecerahan, dan ketajaman pada sisi gambar yang menyempit.</p>
<p><strong>Sumber:</strong> Hartley &amp; Zisserman (2004), Bab 6 &amp; 8; Bimber &amp; Raskar, Spatial Augmented Reality.</p>
</details>

<details>
<summary><h3>C. Desain backdrop perspektif dan penyelarasan cakrawala penonton</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ketinggian cakrawala lukisan latar berdasarkan elevasi rata-rata kursi penonton.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Posisi mata penonton berbeda antara baris depan dan balkon.</li>
<li>Garis cakrawala kompromi mengikuti ketinggian mata penonton utama.</li>
<li>Properti 3D di depan panggung perlu tersambung dengan lukisan 2D pada <em>backdrop</em>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Agar benda 3D tampak menyatu dengan lukisan 2D, garis cakrawala <em>backdrop</em> ditempatkan setinggi mata penonton acuan. Garis lantai lukisan diteruskan sejajar sinar pandang menuju titik hilang yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Selaraskan properti 3D dengan lukisan <em>backdrop</em> melalui langkah berikut:</p>
<ul>
<li>1. Tentukan tinggi mata penonton acuan, misalnya $h_{\text{penonton}} = 1{,}4\text{ m}$ di atas lantai panggung pada baris tengah.</li>
<li>2. Tandai garis cakrawala pada <em>backdrop</em> setinggi $1{,}4\text{ m}$, dengan penyesuaian jika lantai panggung miring.</li>
<li>3. Teruskan garis tepi jalan atau bangunan dari properti 3D ke titik hilang pada garis cakrawala.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Panggung berada $1\text{ m}$ di atas lantai auditorium, sedangkan mata penonton baris tengah setinggi $1{,}2\text{ m}$ dari lantai auditorium. Mata acuan berarti $0{,}2\text{ m}$ di atas panggung; karena itu garis cakrawala <em>backdrop</em> dibuat rendah, yaitu $0{,}2\text{ m}$ dari lantai panggung, agar bangunan tampak menjulang di belakang aktor.</p>
<ul>
<li>Latihan 1: Bagaimana garis cakrawala <em>backdrop</em> setinggi $0{,}2\text{ m}$ dari lantai panggung terlihat bagi penonton balkon atas? (lantai lukisan tampak miring ke atas).</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi pembahasan pada tata letak geometris <em>backdrop</em> statis terhadap titik pandang auditorium.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan garis cakrawala Alberti Bab 11.A dan titik hilang Bab 12 pada ruang teater.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan cakrawala di tengah layar, misalnya $2{,}5\text{ m}$ di atas panggung, mengabaikan kursi rendah dan membuat panggung tampak dilihat dari udara.</p>
<p><strong>Sumber:</strong> Alberti (1435/2011); Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>D. Ruang anamorfik dan instalasi interaktif berbasis homografi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan proyeksi dua bidang pada papan anamorfik dan menentukan titik pandang optimalnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li><em>Forced perspective</em> diterapkan pada layar sudut berbentuk L dengan dua bidang tegak lurus.</li>
<li>Tahap 1: render adegan 3D maya dari satu titik kamera acuan $O_{\text{sweet spot}}$.</li>
<li>Tahap 2: proyeksikan hasil render ke tiap bidang fisik menggunakan homografi tersendiri.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada instalasi <em>naked-eye 3D</em>, objek maya dirender dari titik pandang jalan $O_{\text{jalan}}$. Hasilnya dipetakan ke layar kiri dan kanan memakai homografi $H_{\text{kiri}}, H_{\text{kanan}}$, sehingga dari titik acuan sudut layar fisik tampak tidak patah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Produksi konten anamorfik pada layar sudut dilakukan sebagai berikut:</p>
<ul>
<li>1. Bangun model 3D layar fisik, misalnya dua bidang bersudut $90^\circ$ atau permukaan silinder.</li>
<li>2. Tempatkan kamera maya pada titik pandang terbaik di jalan ($O_{\text{sweet spot}}$), lalu render adegan 3D, termasuk bingkai kotak maya.</li>
<li>3. Panggang (<em>bake/project</em>) citra kamera ke UV-map kedua sisi layar untuk ditampilkan pada LED.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Papan LED sudut gedung setinggi $10\text{ m}$ dilihat dari seberang persimpangan, $40\text{ m}$ di depan sudut. Garis vertikal sudut menjadi sumbu lipat dua bidang. Garis tepi “kotak dalam” dibuat berkonvergensi menuju titik hilang yang sesuai dengan sisi kiri dan kanan gedung; objek yang melewati kotak maya tampak keluar dari sudut jika dilihat dari persimpangan.</p>
<ul>
<li>Latihan 1: Mengapa ilusi <em>naked-eye 3D</em> hanya meyakinkan dari sektor pandang tertentu di seberang jalan dan tampak patah jika dilihat tepat dari bawah sudut gedung?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas proyeksi homografi dua tahap pada layar sudut, bukan perincian <em>shader</em> GPU.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan anamorfosis Bab 11.D dengan <em>projection mapping</em> Subbab 16.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira layar sudut memakai hologram atau kacamata polarisasi, padahal efek 3D berasal dari proyeksi dua bidang untuk satu titik pandang.</p>
<p><strong>Sumber:</strong> Hartley &amp; Zisserman (2004), Bab 6 &amp; 13.</p>
</details>

<details>
<summary><h3>E. Simetri panggung dan penggunaan cermin dalam memperluas ruang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan titik hilang bayangan cermin dan menerapkannya pada tata letak visual panggung.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Refleksi terhadap bidang cermin $\Pi_c$ merupakan homologi involutif dalam ruang projektif.</li>
<li>Garis yang mengenai cermin tampak menuju titik hilang baru hasil refleksi.</li>
<li><em>Forced perspective</em> dan cermin miring dapat menghasilkan kedalaman ganda.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Cermin pada bidang $\Pi_c$ memetakan titik dunia $\mathbf{X}$ ke bayangan maya $\mathbf{X}'$ melalui refleksi bidang ($H_{\text{cermin}}^2 = I$). Karena itu, ruang di cermin mengikuti aturan titik hilang ruang nyata yang dicerminkan terhadap $\Pi_c$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memprediksi garis perspektif di cermin panggung:</p>
<ul>
<li>1. Tentukan bidang cermin $\Pi_c$, lalu refleksikan titik hilang asli $\mathbf{v}$ terhadap bidang itu menjadi $\mathbf{v}'$ di ruang 3D.</li>
<li>2. Jika cermin tegak lurus lantai, titik hilang horizontal tetap pada <strong>garis cakrawala yang sama</strong>.</li>
<li>3. Jika cermin dimiringkan $45^\circ$ ke depan atau belakang, garis lantai horizontal berubah menjadi garis vertikal maya di cermin, seperti pada <em>Pepper's Ghost</em> atau ilusi ruang berputar.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Cermin datar tegak di belakang panggung memotong lorong pada sudut $45^\circ$. Garis lantai yang menuju titik hilang utama $C$ berbelok $90^\circ$ di dalam cermin dan menuju titik hilang samping pada cakrawala yang sama. Lorong seolah berlanjut ke koridor samping tanpa menggunakan ruang panggung fisik.</p>
<ul>
<li>Latihan 1: Jika cermin lantai dipasang horizontal di atas panggung dengan sudut $45^\circ$ menghadap penonton, seperti trik teater klasik, ke mana garis vertikal aktor terproyeksi di dalam cermin?</li>
</ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini mencakup cermin datar panggung, bukan cermin parabolik atau anamorfosis silindris.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 16 tentang desain panggung sebelum kajian foto bangunan tinggi pada Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Bingkai cermin yang terlihat atau sudut pantul tak diperhitungkan dapat menampakkan lampu dan kursi penonton.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 5; Richter-Gebert (2011), Bab 4.</p>
</details>

</details>
<details>
<summary><h2>Bab 17: Kajian kasus foto bangunan tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan geometri perspektif, rektifikasi, metrologi, dan evaluasi resolusi pada foto fasad tinggi.</p>

<details>
<summary><h3>A. Audit foto awal: Deteksi tiga titik hilang dan sudut mendongak kamera</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menemukan titik hilang vertikal $\mathbf{v}_z$, horizontal $\mathbf{v}_x, \mathbf{v}_y$, dan menghitung sudut dongak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Temukan $\mathbf{v}_z$ dari konvergensi kolom vertikal gedung.</li>
<li>Tentukan $\mathbf{v}_x, \mathbf{v}_y$ serta garis cakrawala $\mathbf{l}_h = \mathbf{v}_x \times \mathbf{v}_y$.</li>
<li>Perkirakan sudut dongak kamera $\alpha = \arctan(f / d(P_0, \mathbf{l}_h))$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada foto gedung simetris berukuran $W \times H$ piksel, titik utama $P_0 = (W/2, H/2)$; titik hilang vertikal berada di $y_v$ di atas $P_0$, sedangkan garis cakrawala di $y_h$ di bawahnya. Ortogonalitas sumbu vertikal dan bidang lantai memberi $f^2 = |y_v - y_0| \cdot |y_0 - y_h|$, sementara sudut dongak memenuhi $\tan\alpha = \frac{y_0 - y_h}{f}$ (koordinat $y$ ke atas).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit foto mentah sebelum koreksi:</p>
<ul>
<li>1. Tandai minimal 2 pasang garis vertikal pada tepi gedung, lalu tentukan titik potong $\mathbf{v}_z$ yang biasanya berada di atas bingkai.</li>
<li>2. Tandai garis atap dan jendela pada kedua sisi untuk menemukan $\mathbf{v}_x, \mathbf{v}_y$ serta $\mathbf{l}_h$.</li>
<li>3. Hitung $f$ dan sudut dongak $\alpha$ untuk menilai tingkat perspektif.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Foto beresolusi $3000 \times 4000$ memiliki $P_0 = (1500, 2000)$ dalam koordinat $y$ ke atas, garis cakrawala mendatar pada $y_h = 400$ (berjarak $1600\text{ px}$ di bawah pusat), dan $\mathbf{v}_z$ pada $y_v = 6000$ ($4000\text{ px}$ di atas pusat). Maka $f = \sqrt{4000 \times 1600} = \sqrt{6{,}4\times 10^6} \approx 2530\text{ px}$ dan $\alpha = \arctan(1600/2530) \approx 32{,}3^\circ$.</p>
<ul><li>Latihan 1: Hitung rasio lebar gedung di lantai teratas terhadap lantai dasar jika jarak antargaris jendela tetap.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas geometri foto mentah sebelum transformasi rektifikasi diterapkan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan Teorema Orthocenter dan kalibrasi titik hilang dari Bab 12.D.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap titik hilang vertikal berada di tepi atas; pada sudut $\sim 30^\circ$, letaknya biasanya jauh di luar bingkai.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 8; Criminisi, Reid, & Zisserman (2000).</p>
</details>

<details>
<summary><h3>B. Meluruskan garis vertikal saja (koreksi keystone vertikal)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun homografi koreksi vertikal seperti *tilt-shift lens* atau fitur *Vertical Upright* tanpa merusak tampilan kedua dinding.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pelurusan $\mathbf{v}_z \to [0:1:0]$ tidak mengubah kesejajaran rusuk vertikal kedua sisi.</li>
<li>Homografi rotasi kamera virtual sebesar $-\alpha$ di sekitar sumbu $X$: $H_V = K R_x(-\alpha) K^{-1}$.</li>
<li>Bedakan koreksi vertikal dengan pelurusan satu fasad penuh.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kamera virtual diputar ke bawah sebesar sudut dongak $\alpha$ agar sensor kembali sejajar vertikal dengan dinding. Homografi $H_V = K R_x(-\alpha) K^{-1}$ memetakan $\mathbf{v}_z$ tepat ke $[0:1:0]^T$, sehingga semua rusuk vertikal sejajar tanpa memilih satu fasad.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Koreksi vertikal murni menggunakan kalibrasi $K$ dan $\alpha$:</p>
<ul>
<li>1. Ambil estimasi $K$ (dari $f, P_0$) dan sudut dongak $\alpha$ dari Subbab 17.A.</li>
<li>2. Bentuk rotasi 3D pada sumbu $X$ sebesar $-\alpha$: $R_x(-\alpha) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\alpha & \sin\alpha \\ 0 & -\sin\alpha & \cos\alpha \end{pmatrix}$ (sesuaikan tanda sumbu $y$).</li>
<li>3. Hitung $H_V = K R_x(-\alpha) K^{-1}$, lalu lakukan *inverse warping*.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk foto Subbab 17.A dengan $f = 2530\text{ px}$ dan $\alpha = 32{,}3^\circ$, transformasi $H_V = K R_x(-32{,}3^\circ) K^{-1}$ memutar sensor virtual kembali horizontal ($lpha \to 0^\circ$). Semua kolom di kedua sisi sudut gedung menjadi lurus, sementara garis horizontal tetap berkonvergensi alami ke $\mathbf{v}_x$ dan $\mathbf{v}_y$ pada garis cakrawala.</p>
<ul><li>Latihan 1: Buktikan secara aljabar bahwa $H_V$ memetakan $\mathbf{v}_z = K(0, \cos\alpha, \sin\alpha)^T$ menjadi $[0 : 1 : 0]^T$ (atau $[0 : -1 : 0]^T$), dengan koordinat ketiga tepat nol.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas pelurusan vertikal global ($H_V$); rektifikasi satu fasad penuh dibahas di Subbab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menghubungkan homografi rotasi kamera murni (Bab 13.C) dengan penyuntingan foto arsitektur.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai regangan trapesium sederhana saat kamera mengalami *roll* atau tidak menghadap tengah; $H_V = K R_x(-\alpha) K^{-1}$ atau pencocokan garis kiri–kanan menangani asimetri.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 6 & 8.</p>
</details>

<details>
<summary><h3>C. Rektifikasi penuh satu fasad bangunan untuk pengukuran denah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghasilkan citra ortorektifikasi fasad dan mengukur rasio lebar–tinggi elemen arsitektural.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih satu bidang fasad datar; abaikan atap menjorok atau gedung belakang.</li>
<li>Hitung homografi dari 4 sudut diketahui, atau dari garis hilang $\mathbf{l}_h$ dan rasio jendela acuan.</li>
<li>Verifikasi kesejajaran dan kesamaan ukuran jendela identik di seluruh lantai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk fasad datar dengan arah vertikal dan horizontal $X$, garis hilang fasad ialah $\mathbf{l}_{\text{fasad}} = \mathbf{v}_z \times \mathbf{v}_x$. Rasio aspek satu jendela atau jarak lantai dapat menjadi acuan untuk memulihkan tampak metrik seluruh fasad.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Rektifikasi metrik satu fasad:</p>
<ul>
<li>1. Pilih 4 sudut persegi panjang pada struktur fasad, misalnya antara lantai 2 dan lantai 10; hindari bagian yang terhalang pohon.</li>
<li>2. Jika rasio tinggi-lebar fisik diketahui, gunakan DLT 4-titik. Jika tidak, jalankan Tahap 1 ($H_A$ memakai $\mathbf{v}_z \times \mathbf{v}_x$), lalu sesuaikan skala sumbu $x$ atau $y$ berdasarkan satu jendela.</li>
<li>3. Render dengan *inverse warping* bilinear dan periksa keseragaman tinggi lantai.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Setelah rektifikasi fasad gedung 10 lantai, jarak piksel vertikal kusen lantai 1–2 ($112\text{ px}$), lantai 5–6 ($111{,}8\text{ px}$), dan lantai 9–10 ($112{,}2\text{ px}$) seragam dalam galat klik $\pm 0{,}5\text{ px}$; pada foto asli jarak lantai 9–10 hanya $68\text{ px}$.</p>
<ul><li>Latihan 1: Bagaimana mengetahui apakah balkon menonjol dari bidang dinding setelah rektifikasi? Amati paralaks tepi balkon terhadap bidang dinding.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membatasi analisis pada satu fasad datar; pemodelan 3D multi-fasad dibahas dalam photogrammetry.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan teknik Bab 15.B–15.C pada studi kasus arsitektur.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memilih 4 sudut dari bidang berbeda, seperti dinding utama dan kanopi, karena skala serta tinggi lantai menjadi tidak seragam.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 2 & 4.</p>
</details>

<details>
<summary><h3>D. Estimasi tinggi gedung dengan rasio silang tanpa rektifikasi penuh</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung tinggi gedung dari foto mentah menggunakan satu acuan tinggi pintu atau lantai dasar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ukur alas $B$, puncak pintu/lantai-1 $M$, puncak gedung $T$, dan titik hilang $\mathbf{v}_z$ pada satu rusuk vertikal.</li>
<li>Hitung galat relatif antara dua metode independen.</li>
<li>Nilai sensitivitas kesalahan $\pm 2\text{ px}$ pada $M$, yang dapat lebih berdampak daripada kesalahan pada $T$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Metode rasio silang $(B, \mathbf{v}_z; M, T)_{\text{foto}} = \frac{H_M}{H_T}$ dan rektifikasi 4-titik seharusnya konsisten karena berasal dari invariansi projektif yang sama. Selisih kecil mencerminkan ketidakpastian penandaan subpiksel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji silang metrologi gedung:</p>
<ul>
<li>1. Hitung $H_T$ dari foto asli memakai koordinat piksel sepanjang satu rusuk vertikal dan posisi $\mathbf{v}_z$.</li>
<li>2. Ukur kembali $H_T$ dari rasio piksel pada citra hasil rektifikasi penuh (Subbab 17.C), dengan acuan $H_M$.</li>
<li>3. Bandingkan hasil; jika selisih $\gt 2\%$, periksa posisi $\mathbf{v}_z$ dan titik alas $B$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Gedung 10 lantai memiliki tinggi acuan lantai 1 hingga 2 sebesar $H_M = 4{,}0\text{ m}$ ($BM = 95\text{ px}$), $BT = 620\text{ px}$, dan $\mathbf{v}_z$ pada $2200\text{ px}$ di sepanjang rusuk yang sama. Rasio silang $(0, 2200; 95, 620) = \frac{(-95)(1580)}{(2105)(-620)} \approx 0{,}1150$, sehingga $H_T = 4{,}0 / 0{,}1150 \approx 34{,}8\text{ m}$. Pada foto terektifikasi, $696\text{ px} / 80\text{ px} \times 4{,}0 = 34{,}8\text{ m}$, hasilnya cocok.</p>
<ul><li>Latihan 1: Hitung perubahan $H_T$ jika posisi $M$ bergeser $2\text{ px}$ ($BM = 93\text{ px}$ vs $97\text{ px}$), lalu simpulkan pentingnya acuan yang cukup tinggi.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membandingkan dua metode pada satu foto tanpa triangulasi stereo dua kamera.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menguji konsistensi Bab 10.D (rasio silang) dan Bab 15 (homografi).</p>
<h4>Kesalahan umum</h4>
<p>Ukur $B, M, T$ pada rusuk yang sama dan gunakan jarak menuju $\mathbf{v}_z$ sepanjang garis miringnya.</p>
<p><strong>Sumber:</strong> Criminisi, Reid, & Zisserman (2000), Single View Metrology, IJCV 40(2); Hartley & Zisserman (2004), Bab 8.</p>
</details>

<details>
<summary><h3>E. Evaluasi kualitas hasil: Cropping, rasio aspek, dan ketajaman piksel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menilai mutu visual dan geometris serta menyeimbangkan kelurusan dengan resolusi gambar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pangkas area kosong (*valid-region cropping*) setelah pemetaan trapesium terbalik.</li>
<li>Hitung kehilangan luas bidang pandang akibat koreksi ekstrem.</li>
<li>Evaluasi ketajaman lantai atas dan dasar berdasarkan peregangan piksel.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Koreksi foto mendongak meregangkan bagian atas ke samping, sehingga bagian bawah dapat menyempit atau tepi hitam muncul. Semakin besar sudut dongak $\alpha$, semakin kecil persentase piksel asli yang tersisa dalam persegi panjang hasil potongan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Audit akhir foto hasil rektifikasi:</p>
<ul>
<li>1. Tentukan persegi panjang terbesar di dalam daerah citra sah (*inscribed rectangle*) tanpa tepi hitam.</li>
<li>2. Hitung peregangan horizontal maksimum di puncak gedung: $\text{stretch} = \frac{W_{\text{baru}}}{W_{\text{puncak asli}}}$.</li>
<li>3. Catat pilihan koreksi penuh atau parsial $80\%$ beserta sudut pandang tersisa.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada foto dengan rasio lebar puncak terhadap dasar $1 : 2{,}5$, koreksi penuh menyempitkan tepi bawah menjadi $40\%$ lebar kanvas atas. Pemotongan menjadi persegi panjang penuh menghilangkan $60\%$ area trotoar samping, tetapi puncak gedung tetap utuh dengan peregangan horizontal $2{,}5\times$ yang cukup tajam untuk layar.</p>
<ul><li>Latihan 1: Foto beresolusi $4000 \times 3000$ menyisakan persegi panjang sah $1800 \times 2700$ setelah *cropping*. Berapa persen total piksel kanvas terpotong?</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 17 sebelum proyek mini akhir pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan teknik Bab 12, 14, 15, dan 17 dalam alur kerja profesional.</p>
<h4>Kesalahan umum</h4>
<p>Jangan menganggap *upscaling* setelah *cropping* memulihkan detail lantai puncak yang sejak awal dibatasi resolusi sensor.</p>
<p><strong>Sumber:</strong> Hartley & Zisserman (2004), Bab 4 & 8.</p>
</details>

</details>
<details>
<summary><h2>Bab 18: Proyek mini gambar perspektif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu perancangan, penghitungan, penggambaran, dan audit proyek perspektif terpadu.</p>

<details>
<summary><h3>A. Perencanaan adegan, pemilihan sistem titik hilang, dan spesifikasi kanvas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun spesifikasi geometris dengan cakrawala, jarak pandang, dan titik hilang yang menghindari distorsi tepi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pilih perspektif 2 titik hilang untuk sudut jalan atau 1 titik untuk lorong.</li>
<li>Tentukan kanvas ($W \times H$), cakrawala, titik utama $P_0$, dan jarak pandang $d \ge W$.</li>
<li>Catat objek terukur: ubin, minimal dua massa bangunan, dan deret tiang atau jendela.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Spesifikasi valid bila $\text{FOV} = 2\arctan(W/(2d)) \le 60^\circ$ ($d \ge 0{,}866\,W$). Untuk dua titik hilang ortogonal $V_1, V_2$ pada cakrawala, berlaku $(V_1 - P_0)\cdot(V_2 - P_0) = -d^2$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan parameter, hitung titik hilang, lalu periksa posisinya:</p>
<ul>
<li>1. Tetapkan kanvas, misalnya $40\text{ cm} \times 30\text{ cm}$ atau $1600 \times 1200\text{ px}$, dan letakkan $P_0$ pada cakrawala.</li>
<li>2. Pilih $d$, misalnya $d = 1{,}2\,W$, serta sudut $\theta$, misalnya $30^\circ$ dan $60^\circ$; hitung $V_1 = x_0 - d\tan\theta$ dan $V_2 = x_0 + d\cot\theta$.</li>
<li>3. Titik hilang boleh berada di luar kanvas; gunakan mistar panjang atau metode Desargues Bab 8.E.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Untuk $W = 40\text{ cm}, H = 30\text{ cm}$, $P_0 = (20, 12)\text{ cm}$, dan $d = 45\text{ cm}$, diperoleh $	ext{FOV} \approx 47{,}9^\circ \le 60^\circ$. Jika $\theta = 35^\circ$, maka $V_1 = 20 - 45\tan 35^\circ \approx -11{,}51\text{ cm}$ dan $V_2 = 20 + 45\cot 35^\circ \approx +84{,}27\text{ cm}$. Keduanya di luar kertas; cek ortogonalitas: $(-31{,}51)(+64{,}27) = -2025 = -45^2$.</p>
<ul><li>Latihan 1: Hitung $V_1$ dan $V_2$ untuk $\theta = 45^\circ$ pada kanvas sama ($P_0 = 20\text{ cm}, d = 45\text{ cm}$), lalu verifikasi simetrinya.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini merencanakan spesifikasi geometris sebelum proses penggambaran.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan teori Bab 11–12 untuk menyusun rancangan proyek perspektif terukur.</p>
<h4>Kesalahan umum</h4>
<p>Jangan letakkan $V_1$ dan $V_2$ sembarang di tepi kertas tanpa memeriksa $d = \sqrt{|V_1-P_0||V_2-P_0|}$; hal itu dapat memaksakan sudut pandang keliru.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Alberti (1435/2011).</p>
</details>

<details>
<summary><h3>B. Konstruksi kisi lantai dan penempatan massa bangunan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun kisi perspektif satu atau dua titik hilang, lalu mengangkat bidang vertikal dari tapak.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gunakan *Measuring Points* ($M_1, M_2$) untuk mengukur panjang nyata sepanjang rusuk miring.</li>
<li>Posisi titik ukur: $M_1$ berjarak $d(V_1, O)$ dari $V_1$ pada cakrawala.</li>
<li>Tarik garis vertikal dari simpul lantai dan tentukan tinggi melalui acuan tinggi depan.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk perspektif dua titik hilang, dengan $V_1, V_2$ pada cakrawala dan mata $O$ berjarak $d$, jarak ke $V_1$ ialah $R_1 = \sqrt{d^2 + (V_1 - P_0)^2}$. Letakkan $M_1$ pada cakrawala sejauh $R_1$ dari $V_1$, ke arah $V_2$, agar skala garis ukur mendatar dipindahkan ke rusuk menuju $V_1$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan titik ukur untuk membangun tapak dan massa bangunan:</p>
<ul>
<li>1. Gambar garis ukur mendatar (*ground line*) melalui sudut depan $A_0$.</li>
<li>2. Tandai panjang nyata dinding, misalnya $8\text{ cm}$, ke kiri $A_0$. Hubungkan tanda itu ke $M_1$; perpotongannya dengan rusuk menuju $V_1$ menentukan sudut belakang.</li>
<li>3. Ulangi ke kanan memakai $M_2$, lalu tarik vertikal dari setiap sudut tapak menuju garis atap dari $V_1, V_2$.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Dari Subbab 18.A, $P_0 = 20, d = 45, V_1 = -11{,}51, V_2 = 84{,}27$. Jarak ke $V_1$ ialah $R_1 = \sqrt{45^2 + 31{,}51^2} = \frac{45}{\cos 35^\circ} \approx 54{,}93\text{ cm}$, sehingga $M_1 = -11{,}51 + 54{,}93 = 43{,}42\text{ cm}$. Untuk dinding $10\text{ cm}$ di kiri $A_0$, garis dari $(A_{0x}-10)$ pada garis ukur ke $M_1$ memotong rusuk $A_0 V_1$ pada kedalaman perspektif $10\text{ m}$.</p>
<ul><li>Latihan 1: Hitung posisi $M_2$ ($R_2 = \frac{45}{\sin 35^\circ}$) untuk rusuk kanan menuju $V_2$.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas tapak dan massa bangunan; detail berulang serta bayangan dibahas pada Subbab 18.C.</p>
<h4>Keterkaitan</h4>
<p>Mengembangkan Titik Jarak Bab 11.B untuk perspektif miring dua titik hilang.</p>
<h4>Kesalahan umum</h4>
<p>Jangan mengukur panjang langsung pada rusuk miring dengan penggaris; gunakan $M_1$ agar kedalaman tidak keliru.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 1; Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>C. Penambahan deret berulang (jendela/pilar) dan kontrol penggaris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menambahkan deret elemen pada fasad dan trotoar dengan penggaris lurus serta konstruksi diagonal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Bagi jarak berulang pada fasad yang menuju $V_1$ dan $V_2$.</li>
<li>Tentukan celah jendela melalui pembagian segmen perspektif atau pemindahan dari garis ukur.</li>
<li>Gambar atap pelana atau tanjakan memakai titik hilang vertikal di atas $V_1$ atau $V_2$.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sumbu jendela atau pilar identik pada dinding menuju $V_1$ mengarah ke titik hilang atap jika sejajar. Lebar dan jarak modul lainnya dapat dibangun berurutan melalui diagonal dan titik tengah $M$ (Bab 12.E), sehingga menyusut harmonik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan konstruksi berulang tanpa menghitung ulang setiap elemen:</p>
<ul>
<li>1. Tentukan lebar jendela dan jarak pilar pertama dari $A_0$ memakai $M_1$.</li>
<li>2. Gandakan modul pilar dan jendela ke belakang dengan diagonal dan titik tengah horizontal menuju $V_1$.</li>
<li>3. Untuk atap simetris bersudut $\phi$, letakkan titik hilang atap di atas $V_1$ atau $V_2$, sejauh $R_i \tan\phi$ dari cakrawala.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada dinding menuju $V_1$ dengan tinggi $12\text{ cm}$ di rusuk depan $A_0$, bagi jendela lantai 1–3 secara linear pada rusuk vertikal tersebut. Tarik garis pembagi dari $A_0$ ke $V_1$, lalu bagi kolom antarjendela dengan diagonal.</p>
<ul><li>Latihan 1: Jelaskan mengapa tinggi lantai pada rusuk vertikal depan $A_0$ boleh dibagi linear dengan penggaris berskala.</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas konstruksi geometris, bukan arsir, bayangan matahari, atau pewarnaan artistik.</p>
<h4>Keterkaitan</h4>
<p>Menerapkan pengulangan Bab 12.E dan titik hilang bidang miring Bab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Jangan memakai jarak konstan pada dinding miring; jendela belakang akan tampak lebih lebar daripada bagian depan.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4.</p>
</details>

<details>
<summary><h3>D. Verifikasi proyek: Uji rasio silang, kolinearitas, dan konsistensi titik hilang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menguji gambar melalui rasio silang empat titik dan kolinearitas titik hasil konstruksi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Uji rasio silang: ukur empat titik berurutan $(B_1, B_2, B_3, V_1)$ pada tiang atau ubin, lalu cocokkan dengan nilai dunia nyata.</li>
<li>Uji Desargues/kolinearitas: diagonal ubin sejajar di dunia nyata harus bertemu pada cakrawala.</li>
<li>Uji tinggi mata: figur setinggi mata harus menyentuh cakrawala.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Gambar lulus bila garis mendatar bertemu pada cakrawala dengan toleransi $\le 1\text{ mm}$ (atau $\le 2\text{ px}$), dan rasio silang $(P_1, V; P_2, P_3)$ pada modul berjarak sama bernilai $-1$ atau sesuai rasio dunia nyata dalam batas $2\%$.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa garis, rasio silang, dan kelurusan rusuk:</p>
<ul>
<li>1. Ukur $B_1, B_2, B_3, V_1$ pada rusuk yang sama. Hitung $(B_1, V_1; B_2, B_3)$; nilainya mendekati $0{,}5$ atau $-1$ sesuai konvensi: $\frac{B_1 B_2 \cdot V_1 B_3}{V_1 B_2 \cdot B_1 B_3} \approx \frac{1}{2}$ untuk jarak fisik $1:1$.</li>
<li>2. Perpanjang diagonal kisi lantai atau atap; pastikan bertemu di titik cakrawala yang sama.</li>
<li>3. Pastikan seluruh rusuk vertikal sejajar dengan tepi kertas.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Pada gambar Subbab 18.B–C, tiang berada di $B_1 = 0\text{ cm}$, $B_2 = 10\text{ cm}$, $B_3 = 16{,}67\text{ cm}$, dan $V_1 = 50\text{ cm}$. Rasio dunia nyata $(0, \infty; 1, 2) = \frac{-1}{-2} = \frac{1}{2}$. Pada gambar, $(0, 50; 10, 16{,}67) = \frac{(0-10)(50-16{,}67)}{(50-10)(0-16{,}67)} = \frac{(-10)(33{,}33)}{(40)(-16{,}67)} = \frac{-333{,}3}{-666{,}8} \approx 0{,}500$, cocok hingga 3 angka penting.</p>
<ul><li>Latihan 1: Tentukan $B_4$, tiang ke-4 dengan jarak fisik sama, dari $(0, 50; 10, B_4) = 1/3$ ($B_4 = 21{,}43\text{ cm}$).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini memeriksa ketepatan matematis, bukan menilai estetika artistik gambar.</p>
<h4>Keterkaitan</h4>
<p>Menutup gambar dengan kendali mutu berbasis rasio silang Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Ukur titik yang segaris pada rusuk sama; titik di luar garis merusak rasio silang.</p>
<p><strong>Sumber:</strong> Richter-Gebert (2011), Bab 4; Brannan, Esplen, &amp; Gray (2012), Bab 3.</p>
</details>

<details>
<summary><h3>E. Dokumentasi teknis proyek dan jembatan ke geometri modern lanjutan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun laporan proyek lengkap dan menempatkan geometri projektif dalam peta geometri modern.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Catat parameter kanvas/kamera, $V_1, V_2, M_1, M_2$, tabel rasio silang, dan batas sudut pandang.</li>
<li>Sintesiskan peran koordinat homogen, homografi, dan dualitas dalam grafika komputer.</li>
<li>Hubungkan proyek dengan Fraktal &amp; Topologi Awal, Transformasi Lanjut, dan Komputasi dalam kelompok 06. Geometri Modern.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dokumentasi memuat tabel $(W, H, d, P_0, V_1, V_2)$, bukti gambar dengan garis konstruksi, serta deviasi uji rasio silang $\le 2\%$ dan refleksi batas proyeksi planar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun kesimpulan dengan merangkum data, metode, dan arah kajian berikutnya:</p>
<ul>
<li>1. Ringkas parameter dan verifikasi numerik dari Subbab 18.D.</li>
<li>2. Jelaskan bagaimana titik hilang dan titik ukur mengatasi pemendekan perspektif tanpa kalkulus.</li>
<li>3. Sebutkan topologi dan fraktal (Buku 24) serta algoritma komputasi geometri (Buku 26) sebagai kajian lanjutan.</li>
</ul>
<h4>Contoh &amp; latihan</h4>
<p>Contoh: Laporan mencatat bahwa $d = 45\text{ cm}$ pada kanvas lebar $40\text{ cm}$ menghasilkan $\text{FOV} = 47{,}9^\circ$, sementara diagonal memberi rasio silang $0{,}500$ pada deret tiang di rusuk kanan. Bentuk alami tak rata, seperti pepohonan pinggir jalan, memerlukan geometri fraktal (Buku 24), bukan konstruksi poligonal projektif.</p>
<ul><li>Latihan 1: Tuliskan satu paragraf tentang bagaimana koordinat homogen menyatukan lukisan Alberti (Bab 11) dan matriks kamera digital (Bab 14).</li></ul>
<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Buku 23 (*Geometri Projektif*) tanpa memasuki cakupan buku lain.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Bab 18 dengan Bab 1 dan Buku 24 (*Geometri Fraktal dan Topologi Awal*).</p>
<h4>Kesalahan umum</h4>
<p>Jangan menyerahkan gambar bersih tanpa parameter konstruksi ($d, P_0, V_1, V_2$) dan tabel verifikasi.</p>
<p><strong>Sumber:</strong> Coxeter (2003), Bab 1 &amp; 12; Hartley &amp; Zisserman (2004), Bab 2 &amp; 6.</p>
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
