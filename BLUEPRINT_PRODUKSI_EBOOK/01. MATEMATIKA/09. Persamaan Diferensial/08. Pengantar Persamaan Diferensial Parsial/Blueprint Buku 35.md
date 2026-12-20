<h1>Persamaan Laplace dan Masalah Nilai Batas Lapangan</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas persamaan Laplace ($\Delta u = 0$), persamaan potensial elektrostatik, persamaan Poisson bersumber sederhana, sifat fungsi harmonik, serta masalah nilai batas Dirichlet, Neumann, campuran, dan Robin pada daerah persegi panjang, cakram, dan anulus. Persamaan panas serta gelombang transien menjadi milik Buku 34, metode pemisahan variabel penuh untuk deret eigen menjadi milik Buku 36, dan teori <em>well-posedness</em> serta stabilitas umum menjadi milik Buku 37.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan Laplace</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan Laplace sebagai model keseimbangan stasioner dua dimensi untuk suhu pelat dan potensial elektrostatik.</p>
  <details>
  <summary><h3>A. Dari keseimbangan panas ke $\Delta u = 0$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana persamaan Laplace muncul sebagai keadaan mantap persamaan panas 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan Laplace $\Delta u = u_{xx} + u_{yy} = 0$ dari $u_t = \alpha(u_{xx}+u_{yy})$ saat $u_t=0$.</p>
  <h4>Poin bahasan</h4><p>Hilangnya ketergantungan waktu; keseimbangan fluks lokal; klasifikasi PDP eliptik orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator Laplacian 2D: $\Delta u = \nabla^2 u = u_{xx} + u_{yy} = 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel $u_t=0$ dan sumber $Q=0$ dalam persamaan panas 2D untuk memperoleh $\Delta u = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fungsi $u(x,y)=x^2-y^2$ memiliki $u_{xx}=2, u_{yy}=-2$, sehingga $\Delta u=0$. Latihan: uji apakah $u(x,y)=x^3-3xy^2$ memenuhi persamaan Laplace.</p>
  <h4>Batas Cakupan</h4><p>Persamaan panas transien menjadi milik Buku 34; bab ini khusus medan stasioner.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Buku 34 dengan medan 2D pada Buku 35.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $u_{xx}+u_{yy}=0$ berarti $u_{xx}=0$ dan $u_{yy}=0$ masing-masing secara terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi fisis suhu pelat stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan makna keseimbangan lokal di mana suhu tiap titik sama dengan rata-rata sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sebaran suhu mantap pada pelat tipis berpenampang persegi panjang atau lingkaran yang terisolasi permukaan atas-bawahnya.</p>
  <h4>Poin bahasan</h4><p>Konduksi 2D dalam bidang $xy$; isolasi atas-bawah; fluks vektor $\mathbf{q}=-k\nabla u$ dengan $\nabla\cdot\mathbf{q}=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat fluks panas 2D: $\mathbf{q}(x,y) = -k(u_x, u_y)$ dengan divergensi $\nabla\cdot\mathbf{q}=0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi daerah $\Omega$, tentukan jenis batas di $\partial\Omega$, dan tulis $\Delta u=0$ di bagian dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat logam tipis dengan tepi kiri $0\,^\circ\text{C}$ dan tepi kanan $100\,^\circ\text{C}$ (atas-bawah terisolasi) mempunyai $u(x,y)=100x/a$. Latihan: hitung vektor fluks $\mathbf{q}$ pada pelat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan konveksi permukaan pelat.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi kasus pelat logam di Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan suhu permukaan atas-bawah dengan syarat batas tepi samping.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi elektrostatik dan fluida ideal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan keseragaman matematika antara suhu mantap, potensial listrik, dan aliran potensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan $\Delta V = 0$ dengan medan listrik $\mathbf{E}=-\nabla V$ di ruang bebas muatan.</p>
  <h4>Poin bahasan</h4><p>Hukum Gauss $\nabla\cdot\mathbf{E}=\rho/\varepsilon_0$; ruang bebas muatan $\rho=0\Rightarrow \Delta V=0$; kurva ekwipotensial.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial elektrostatik bebas muatan: $\Delta V = 0$ dengan medan listrik $\mathbf{E}=-\nabla V$ (V/m) (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $V$ secara negatif untuk memperoleh $\mathbf{E}$ dan periksa bahwa garis medan tegak lurus garis ekwipotensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $V(x,y)=2x^2-2y^2$, medan listrik $\mathbf{E}=(-4x,4y)$ dan $\nabla\cdot\mathbf{E}=-4+4=0$. Latihan: tentukan $\mathbf{E}$ untuk $V(r)=100\ln(2/r)/\ln 2$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada medium dielektrik homogen tanpa muatan bebas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kajian kasus potensial pelat di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan listrik sejajar dengan garis ekwipotensial.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi eliptik dan kontras terhadap Buku 34</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat dasar PDP eliptik ($B^2-AC\lt 0$) dari parabolik dan hiperbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi persamaan eliptik dan menyebutkan alasan tidak adanya variabel waktu maupun syarat awal.</p>
  <h4>Poin bahasan</h4><p>Diskriminan $B^2-AC = -1 \lt 0$; tidak ada garis karakteristik real; semua data diberikan di batas $\partial\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan PDP orde dua $Au_{xx}+2Bu_{xy}+Cu_{yy}=0$: eliptik bila $B^2-AC\lt 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi koefisien $A, B, C$ dari PDP, hitung $B^2-AC$, lalu simpulkan jenis syarat tambahan yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $u_{xx}+u_{yy}=0$, $A=1, B=0, C=1\Rightarrow B^2-AC=-1\lt 0$ (eliptik). Latihan: klasifikasikan $2u_{xx}+4u_{xy}+5u_{yy}=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas PDP linier koefisien konstan 2D.</p>
  <h4>Keterkaitan</h4><p>Memisahkan ruang lingkup Buku 35 dari Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mencari syarat awal $u(x,0)$ dan $u_t(x,0)$ pada persamaan Laplace.</p>
  </details>
  <details>
  <summary><h3>E. Daerah sederhana dan jenis masalah batas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan geometri 2D yang dibahas buku ini: persegi panjang, cakram, dan cincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan perbedaan geometri domain berbatas $\Omega$ dan tiga tipe syarat batas di $\partial\Omega$.</p>
  <h4>Poin bahasan</h4><p>Domain persegi panjang $(0,a)\times(0,b)$, cakram $r\lt R$, dan cincin $R_1\lt r\lt R_2$; batas Dirichlet, Neumann, Robin.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai batas Laplace: $\Delta u=0$ pada $\Omega\subset\mathbb{R}^2$ dengan operator batas $\mathcal{B}u=g$ di $\partial\Omega$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sketsa $\Omega$, tandai setiap sisi atau lengkung batas $\partial\Omega$, dan tetapkan nilai $u$ atau $\partial u/\partial n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cakram $r\le 2$ dengan $u(2,\theta)=3+4\cos\theta$ adalah masalah Dirichlet dalam koordinat polar. Latihan: sebutkan syarat batas normal pada empat sisi persegi panjang $[0,a]\times[0,b]$.</p>
  <h4>Batas Cakupan</h4><p>Domain tak-beraturan dan metode elemen hingga berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan Bab 3–7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat batas cukup diberikan pada sebagian sisi saja tanpa menutup seluruh $\partial\Omega$.</p>
  </details>
  <details>
  <summary><h3>F. Peta cakupan dan prasyarat kalkulus vektor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan prasyarat kalkulus multivariabel dan memisahkan batas Buku 35 dari buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi konsep gradien, divergensi, dan teorema divergensi yang diperlukan sebelum memasuki Bab 2.</p>
  <h4>Poin bahasan</h4><p>Operator $\nabla$, $\Delta$, teorema divergensi 2D, serta pembagian materi terhadap Buku 34, 36, dan 37.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema divergensi 2D: $\iint_\Omega \nabla\cdot\mathbf{F}\,dA = \oint_{\partial\Omega} \mathbf{F}\cdot\mathbf{n}\,ds$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembaca menguasai turunan parsial orde dua, integrasi ganda, dan koordinat polar $(r,\theta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\mathbf{F}=(x,y)$, $\nabla\cdot\mathbf{F}=2$ sehingga integral atas cakram satuan adalah $2\pi$, sama dengan fluks keliling $\oint 1\,ds=2\pi$. Latihan: terapkan pada $\mathbf{F}=(u_x,u_y)$ untuk menurunkan identitas Green.</p>
  <h4>Batas Cakupan</h4><p>Teori deret Fourier penuh berada di Calculus Buku 34 dan pemisahan variabel penuh di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup Bab 1 dan penghubung ke sifat harmonik Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menukar vektor normal keluar $\mathbf{n}$ dengan vektor singgung batas $\mathbf{t}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sifat solusi harmonik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ciri khas utama fungsi harmonik: sifat nilai rata-rata, prinsip maksimum, analitisitas, dan ketunggalan.</p>
  <details>
  <summary><h3>A. Definisi fungsi harmonik dan contoh dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali kelas fungsi $C^2(\Omega)$ yang memenuhi $\Delta u = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah fungsi polinomial, eksponensial, atau logaritmik bersifat harmonik pada domainnya.</p>
  <h4>Poin bahasan</h4><p>Syarat keteraturan $C^2$; fungsi harmonik dasar $1, x, y, xy, x^2-y^2, e^x\cos y, \ln r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi harmonik: $u \in C^2(\Omega)$ yang memenuhi $\Delta u(x,y) = 0$ di setiap titik $\Omega$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $u_{xx}$ dan $u_{yy}$ secara eksplisit, jumlahkan, dan periksa singularitas domain (misal $r=0$ untuk $\ln r$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u(x,y)=\ln\sqrt{x^2+y^2}$ harmonik pada $\mathbb{R}^2\setminus\{(0,0)\}$. Latihan: uji keharmonikan $u(x,y)=e^{2x}\sin(2y)$.</p>
  <h4>Batas Cakupan</h4><p>Kaitan dengan bagian real fungsi holomorfik kompleks hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi sifat nilai rata-rata (2.B) dan prinsip maksimum (2.C).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\ln r$ harmonik pada seluruh $\mathbb{R}^2$ termasuk di titik asal $(0,0)$.</p>
  </details>
  <details>
  <summary><h3>B. Sifat nilai rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa nilai fungsi harmonik di pusat cakram sama dengan rata-rata nilai pada kelilingnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai pusat $u(x_0,y_0)$ dari rata-rata batas lingkaran berjari-jari $R$.</p>
  <h4>Poin bahasan</h4><p>Rata-rata keliling $\frac{1}{2\pi}\int_0^{2\pi}u(x_0+R\cos\theta, y_0+R\sin\theta)\,d\theta$; rata-rata luas cakram.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat nilai rata-rata: $u(x_0,y_0) = \frac{1}{2\pi}\int_0^{2\pi} u(x_0+R\cos\theta, y_0+R\sin\theta)\,d\theta$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengetahui nilai di pusat cakram, integralkan data batas $g(\theta)$ sepanjang $[0,2\pi]$ dan bagi dengan $2\pi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cakram $r\le 2$ dengan $u(2,\theta)=3+4\cos\theta-2\sin(2\theta)$, nilai pusat $u(0,0)=3$ tanpa menyelesaikan PDP. Latihan: cari $u(0,0)$ untuk $u(1,\theta)=\cos^2\theta$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk bola/lingkaran yang seluruhnya termuat di dalam $\Omega$.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menaksir nilai tengah pelat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rata-rata batas pada titik yang bukan pusat lingkaran.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip maksimum lemah dan kuat</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa nilai ekstrem fungsi harmonik pada domain terhubung selalu terletak di batas $\partial\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip maksimum untuk menentukan batas atas dan bawah ketat solusi Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Prinsip maksimum lemah di $\bar{\Omega}$; prinsip maksimum kuat (tidak ada ekstremum lokal interior kecuali konstan).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum: $\min_{\partial\Omega} u \le u(x,y) \le \max_{\partial\Omega} u$ untuk $(x,y)\in\bar{\Omega}$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi fungsi batas di seluruh $\partial\Omega$, lalu ambil maksimum dan minimum globalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat persegi panjang dengan tepi bersuhu antara $0\,^\circ\text{C}$ dan $100\,^\circ\text{C}$ tidak mungkin memiliki titik dalam bersuhu $105\,^\circ\text{C}$ atau $-5\,^\circ\text{C}$. Latihan: cek apakah $u(x,y)=x^2-y^2$ mencapai maksimum interior di persegi $[-1,1]^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk persamaan Poisson bersumber positif $\Delta u = -f \lt 0$ (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjamin keunikan solusi Dirichlet pada Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi harmonik tak-konstan boleh memiliki puncak lokal di bagian dalam pelat.</p>
  </details>
  <details>
  <summary><h3>D. Penghalusan dan keteraturan $C^\infty$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa solusi harmonik selalu sangat mulus di interior domain meskipun data batas memiliki lompatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sifat analitisitas interior fungsi harmonik sebagai akibat integral Poisson.</p>
  <h4>Poin bahasan</h4><p>Sifat $u\in C^\infty(\Omega)$; ketiadaan patahan tajam di dalam pelat; penurunan lompatan sudut hanya pada $\partial\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap fungsi harmonik pada domain terbuka $\Omega$ bersifat $C^\infty(\Omega)$ dan bahkan real-analitik (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil suhu di sepanjang tepi (boleh memiliki diskontinuitas) terhadap profil di garis interior (selalu mulus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun tepi atas persegi $[0,1]^2$ dijaga $100\,^\circ\text{C}$ dan tepi kiri $0\,^\circ\text{C}$ (lompat di sudut $(0,1)$), suhu di setiap titik dalam $0\lt x,y\lt 1$ mulus tak-terhingga kali. Latihan: tafsirkan mengapa gradien suhu menjadi besar di dekat sudut $(0,1)$.</p>
  <h4>Batas Cakupan</h4><p>Bukti formal ketaksamaan Harnack berada di analisis PDP lanjut.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan sifat penghalusan persamaan panas di Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan lonjakan suhu di tepi akan menghasilkan patahan garis diagonal di dalam pelat.</p>
  </details>
  <details>
  <summary><h3>E. Keunikan solusi dan ketergantungan kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua solusi Dirichlet dengan data batas sama pasti identik di seluruh domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan prinsip maksimum pada selisih $w=u_1-u_2$ untuk membuktikan keunikan dan stabilitas.</p>
  <h4>Poin bahasan</h4><p>Selisih harmonik $w$; batas nol $w|_{\partial\Omega}=0\Rightarrow w\equiv 0$; estimasi $\max|u_1-u_2|=\max_{\partial\Omega}|g_1-g_2|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas Dirichlet: $\sup_{\Omega}|u_1-u_2| \le \sup_{\partial\Omega}|g_1-g_2|$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk $w=u_1-u_2$, terapkan prinsip maksimum dan minimum pada $w$ di $\bar{\Omega}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika galat pengukuran suhu tepi paling besar $\pm 0{,}5\,^\circ\text{C}$, maka galat solusi di seluruh interior pelat juga tidak lebih dari $\pm 0{,}5\,^\circ\text{C}$. Latihan: terapkan argumen energi $\int_\Omega |\nabla w|^2\,dA=0$ sebagai bukti alternatif.</p>
  <h4>Batas Cakupan</h4><p>Untuk masalah Neumann murni, solusi hanya unik sampai konstanta aditif (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menutup sifat dasar harmonik sebelum masuk ke masalah Dirichlet (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira keunikan energi otomatis berlaku tanpa mengecek domain berbatas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Masalah Dirichlet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah perumusan, sifat energi minimum, dan metode penyelesaian dasar masalah nilai batas Dirichlet.</p>
  <details>
  <summary><h3>A. Perumusan masalah Dirichlet interior</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan nilai fungsi $u=g$ di seluruh batas $\partial\Omega$ dari domain berbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun masalah Dirichlet interior yang lengkap dan mengecek keteraturan data batas $g$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\Delta u=0$ di $\Omega$; syarat $u=g$ di $\partial\Omega$; arti fisis suhu/potensial ditetapkan di sekeliling.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Dirichlet interior: $\Delta u = 0$ di $\Omega$, $u|_{\partial\Omega} = g$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar setiap segmen batas $\partial\Omega$, tulis fungsi $g$ yang berlaku pada tiap segmen, dan periksa kesinambungan di titik sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat persegi satuan dengan tiga sisi bersuhu $0$ dan sisi atas $u(x,1)=100$ adalah masalah Dirichlet interior. Latihan: tuliskan masalah Dirichlet pada cakram satuan dengan $g(\theta)=\sin(2\theta)$.</p>
  <h4>Batas Cakupan</h4><p>Masalah Dirichlet eksterior hanya disinggung sebagai pembanding konsep.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persegi panjang (Bab 6) dan cakram (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan satu sisi batas pada geometri persegi panjang.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Dirichlet (energi minimum)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan solusi Laplace dengan fungsi yang meminimalkan energi gradien $\iint |\nabla u|^2\,dA$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa di antara semua fungsi bersyarat batas sama, fungsi harmonik meminimalkan energi Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Fungsional energi $D[w]=\frac{1}{2}\iint_\Omega |\nabla w|^2\,dA$; variasi pertama nol menghasilkan $\Delta u=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi Dirichlet: $D[w] = \frac{1}{2}\iint_\Omega (w_x^2 + w_y^2)\,dx\,dy$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $w=u+v$ dengan $v|_{\partial\Omega}=0$, ekspansi $D[u+v]$, lalu tunjukkan suku silang lenyap saat $\Delta u=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,y)=x$ pada $[0,1]^2$, $D[u]=0{,}5$, lebih kecil daripada fungsi uji $w(x,y)=x+x(1-x)y(1-y)$ yang berbatas sama. Latihan: verifikasi $D[u+v]=D[u]+D[v]$ bila $u$ harmonik.</p>
  <h4>Batas Cakupan</h4><p>Kalkulus variasi formal dipelajari pada mata kuliah lanjut.</p>
  <h4>Keterkaitan</h4><p>Memberi intuisi mengapa sifat pelat selalu mencari konfigurasi energi terendah.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda pada identitas Green sehingga suku silang tidak nol.</p>
  </details>
  <details>
  <summary><h3>C. Stensil beda hingga lima titik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah prinsip rata-rata menjadi skema aproksimasi aljabar cepat pada grid persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan beda hingga lima titik untuk menaksir nilai interior pelat secara manual.</p>
  <h4>Poin bahasan</h4><p>Diskretisasi $u_{xx}+u_{yy}\approx \frac{u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}}{h^2}=0$; rata-rata 4 tetangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Stensil lima titik: $u_{i,j} = \frac{1}{4}(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1})$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi persegi menjadi grid seragam $h$, tandai nilai batas yang diketahui, lalu tulis satu persamaan linier untuk tiap simpul interior.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,y)=x^2-y^2$, di titik $(0{,}5; 0{,}5)$ dengan $h=0{,}5$, rata-rata 4 tetangga $(1;0{,}5), (0;0{,}5), (0{,}5;1), (0{,}5;0)$ adalah $\frac{1}{4}(0{,}75-0{,}25-0{,}75+0{,}25)=0=u(0{,}5;0{,}5)$ (eksak!). Latihan: susun sistem $2\times 2$ untuk satu pelat dengan 4 titik interior.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk estimasi kasar grid kecil; analisis konvergensi numerik penuh di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang untuk menaksir suhu tengah pelat di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembagi $2$ alih-alih $4$ saat merata-ratakan empat tetangga.</p>
  </details>
  <details>
  <summary><h3>D. Identitas Green pertama dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat integrasi parsial 2D untuk membuktikan keunikan dan syarat kompatibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas Green pertama untuk menganalisis tanda integral batas pada masalah Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Teorema divergensi 2D; $\iint_\Omega(v\Delta u+\nabla u\cdot\nabla v)\,dA=\oint_{\partial\Omega}v\frac{\partial u}{\partial n}\,ds$.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Green I: $\iint_\Omega |\nabla u|^2\,dA = \oint_{\partial\Omega} u\frac{\partial u}{\partial n}\,ds - \iint_\Omega u\Delta u\,dA$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan identitas pada selisih $w=u_1-u_2$ yang memenuhi $\Delta w=0$ dan $w|_{\partial\Omega}=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena kedua integral kanan nol, $\iint_\Omega |\nabla w|^2\,dA=0$, sehingga $w$ konstan dan bernilai $0$ karena batasnya nol. Latihan: gunakan identitas yang sama pada syarat batas Neumann.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan batas $\partial\Omega$ mulus sepotong-sepotong.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama pembuktian kompatibilitas Neumann di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\partial u/\partial n$ adalah turunan arah normal <em>keluar</em> domain.</p>
  </details>
  <details>
  <summary><h3>E. Masalah Dirichlet eksterior dan syarat tak-hingga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku solusi di luar lingkaran dari masalah di dalam lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan syarat keterbatasan di $r\to\infty$ agar masalah Dirichlet eksterior mempunyai solusi unik.</p>
  <h4>Poin bahasan</h4><p>Domain $r\gt R$; suku $r^{-n}$ meluruh, suku $r^n$ meledak; ketunggalan berkat syarat terbatas di tak-hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat eksterior 2D: $u(r,\theta)$ terbatas saat $r\to\infty$ agar solusi Laplace unik (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang suku $r^n$ dan $\ln r$ yang tak terbatas saat $r\to\infty$, lalu cocokkan koefisien di $r=R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di luar cakram $r\ge 2$ dengan $u(2,\theta)=3+4\cos\theta$, solusi terbatas adalah $u(r,\theta)=3+\frac{8}{r}\cos\theta$. Latihan: periksa nilai $u(4,0)$ dan limit saat $r\to\infty$.</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada geometri lingkaran sederhana.</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan dengan cakram interior pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan suku $\ln r$ pada masalah eksterior 2D padahal $\ln r\to\infty$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Masalah Neumann</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis syarat batas turunan normal $\partial u/\partial n = h$, syarat kompatibilitas fluks, dan sifat solusi unik sampai konstanta.</p>
  <details>
  <summary><h3>A. Perumusan masalah Neumann 2D</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan fluks panas atau komponen normal medan listrik di seluruh keliling batas $\partial\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kondisi isolasi atau fluks masuk/keluar ke dalam bentuk $\partial u/\partial n = h$.</p>
  <h4>Poin bahasan</h4><p>Vektor normal satuan keluar $\mathbf{n}$; hubungan $\partial u/\partial n = \nabla u\cdot\mathbf{n}$; contoh pada 4 sisi persegi.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Neumann: $\Delta u = 0$ di $\Omega$, $\frac{\partial u}{\partial n} = h$ di $\partial\Omega$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $\mathbf{n}$ di setiap tepi (misal $(-1,0)$ di $x=0$, $(1,0)$ di $x=a$), lalu hitung $\nabla u\cdot\mathbf{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepi kiri terisolasi berarti $-u_x(0,y)=0$, sedangkan tepi kanan diberi fluks masuk $q_0$ berarti $ku_x(a,y)=q_0$. Latihan: tulis $\partial u/\partial n$ pada keliling lingkaran $r=R$.</p>
  <h4>Batas Cakupan</h4><p>Masalah Neumann murni tidak menetapkan nilai suhu di titik mana pun.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari Dirichlet (Bab 3) dan dipadukan pada masalah campuran (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada $\partial u/\partial n$ di sisi kiri ($x=0$) dan sisi bawah ($y=0$).</p>
  </details>
  <details>
  <summary><h3>B. Syarat kompatibilitas fluks global</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jumlah fluks total yang menembus batas harus bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keberadaan solusi Neumann menggunakan $\oint_{\partial\Omega} h\,ds = 0$.</p>
  <h4>Poin bahasan</h4><p>Teorema divergensi $\iint_\Omega \Delta u\,dA = \oint_{\partial\Omega} \frac{\partial u}{\partial n}\,ds$; keseimbangan energi mantap.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kompatibilitas Neumann: $\oint_{\partial\Omega} h(s)\,ds = 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan data batas $h$ di seluruh keliling $\partial\Omega$; jika hasilnya bukan nol, nyatakan tidak ada solusi mantap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persegi satuan $[0,1]^2$ dengan $u_x(0,y)=0$, $u_x(1,y)=2$, $u_y(x,0)=0$, dan $u_y(x,1)=c$, agar ada solusi harus $2+c=0\Rightarrow c=-2$. Latihan: uji kompatibilitas pada cakram $r\le 1$ dengan $u_r(1,\theta)=1+\cos\theta$.</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan Poisson $\Delta u=f$, syarat berubah menjadi $\oint h\,ds = \iint f\,dA$ (Bab 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi filter wajib sebelum mengerjakan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyusun deret solusi Neumann tanpa menguji apakah integral kelilingnya nol.</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan sampai konstanta aditif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menambah sembarang konstanta $C$ tidak mengubah turunan normal maupun Laplacian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dua solusi Neumann hanya berbeda sebuah konstanta $u_1 - u_2 = C$.</p>
  <h4>Poin bahasan</h4><p>Bukti energi $\iint |\nabla w|^2\,dA=0\Rightarrow \nabla w\equiv 0$; cara mematok $C$ (misal $u(0,0)=0$ atau rata-rata nol).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Delta w=0$ di $\Omega$ dan $\partial w/\partial n=0$ di $\partial\Omega$, maka $w(x,y)=C$ konstan (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas Green I untuk $w=u_1-u_2$, simpulkan $w_x=w_y=0$, lalu beri syarat tambahan normalisasi bila diminta solusi tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u(x,y)=2x+C$ memenuhi $\Delta u=0$, $u_x(0,y)=u_x(1,y)=2$, dan $u_y(x,0)=u_y(x,1)=0$ untuk semua $C\in\mathbb{R}$. Latihan: tentukan $C$ agar rata-rata $u$ pada $[0,1]^2$ bernilai $10$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada domain terhubung $\Omega$.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung dengan ketunggalan penuh Dirichlet di Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $u_1=u_2$ secara mutlak dari $\nabla(u_1-u_2)=0$.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan solusi Neumann sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan masalah Neumann pada domain persegi dan cakram ketika syarat kompatibilitas terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan solusi polinomial dan polar eksplisit untuk syarat batas turunan normal.</p>
  <h4>Poin bahasan</h4><p>Kombinasi $u(x,y)=ax+by+c$ atau $r^n\cos(n\theta)$; verifikasi seluruh sisi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada cakram $r\le R$, mode $r^n\cos(n\theta)$ memiliki turunan radial $nR^{n-1}\cos(n\theta)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan koefisien mode dengan ekspansi data $u_r(R,\theta)$ setelah memastikan koefisien konstan $a_0=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cakram $r\le 2$ dengan $u_r(2,\theta)=6\cos\theta$, didapat $n=1$ dan $A_1=6$, sehingga $u(r,\theta)=6r\cos\theta + C$. Latihan: cari solusi pada $r\le 1$ bila $u_r(1,\theta)=4\sin(2\theta)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan pemisahan variabel penuh untuk deret tak-hingga menjadi milik Buku 36.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa mode $n=0$ (konstan) tidak memengaruhi turunan radial sehingga tidak dapat menyerap suku konstan $a_0\ne 0$.</p>
  </details>
  <details>
  <summary><h3>E. Makna fisis ketiadaan solusi</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan secara fisis kegagalan syarat kompatibilitas pada perpindahan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan apa yang terjadi pada suhu pelat bila fluks total masuk tidak sama dengan nol.</p>
  <h4>Poin bahasan</h4><p>Jika $\oint h\,ds \gt  0$, pelat terus memanas tanpa batas sehingga tak pernah mencapai keadaan mantap ($u_t\ne 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketakseimbangan fluks netto $\oint_{\partial\Omega} k\frac{\partial u}{\partial n}\,ds \ne 0$ berarti $\frac{d}{dt}\iint c_p\rho u\,dA \ne 0$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tanda total fluks masuk untuk memprediksi apakah suhu rata-rata pelat akan naik atau turun terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika semua tepi pelat menerima panas ($\partial u/\partial n = +10\,\text{K/m}$), suhu rata-rata terus naik linier terhadap waktu sehingga masalah Laplace stasioner mustahil terselesaikan. Latihan: tafsirkan kasus $\oint h\,ds \lt 0$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan kembali model panas transien Buku 34 untuk evolusi waktu.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bab Neumann dan mengantar ke masalah campuran (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira ketiadaan solusi Neumann adalah cacat aljabar semata, bukan fenomena fisika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Masalah campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan syarat batas Dirichlet, Neumann, dan Robin pada bagian berbeda dari keliling $\partial\Omega$.</p>
  <details>
  <summary><h3>A. Perumusan masalah campuran Dirichlet-Neumann</h3></summary>
  <p><strong>Catatan:</strong> Menangani geometri ketika sebagian tepi ditetapkan suhunya dan sebagian lain terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun masalah batas campuran pada persegi panjang dengan memisahkan himpunan batas $\Gamma_D$ dan $\Gamma_N$.</p>
  <h4>Poin bahasan</h4><p>Partisi $\partial\Omega = \Gamma_D \cup \Gamma_N$; $\Gamma_D$ tidak kosong menghilangkan kebebasan konstanta $C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah campuran: $u=g$ di $\Gamma_D$ dan $\partial u/\partial n = h$ di $\Gamma_N$ dengan $\Gamma_D\ne\emptyset$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi setiap sisi sebagai Dirichlet atau Neumann, lalu tulis syarat sesuai normal luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat $[0,a]\times[0,b]$ bersuhu $0$ di $y=0$, terisolasi di $x=0$ dan $x=a$, serta bersuhu $f(x)$ di $y=b$. Latihan: cek apakah masih ada kebebasan konstanta $C$.</p>
  <h4>Batas Cakupan</h4><p>Titik temu $\Gamma_D$ dan $\Gamma_N$ dapat memiliki singularitas gradien.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan syarat kompatibilitas $\oint h\,ds=0$ padahal terdapat sisi Dirichlet yang menyerap sisa fluks.</p>
  </details>
  <details>
  <summary><h3>B. Keunikan masalah campuran</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa keberadaan sedikit saja segmen Dirichlet sudah mengunci solusi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan identitas Green I untuk membuktikan keunikan solusi campuran dan Robin.</p>
  <h4>Poin bahasan</h4><p>Integral $\oint_{\partial\Omega} w\frac{\partial w}{\partial n}\,ds$ lenyap di $\Gamma_D$ ($w=0$) maupun $\Gamma_N$ ($\partial w/\partial n=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk masalah campuran dengan $\Gamma_D\ne\emptyset$, $\iint|\nabla w|^2\,dA=0$ dan $w|_{\Gamma_D}=0\Rightarrow w\equiv 0$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan integral batas menjadi bagian $\Gamma_D$ dan $\Gamma_N$, lalu tunjukkan keduanya nol untuk selisih $w=u_1-u_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat bersuhu $0$ di satu sisi saja dan terisolasi di tiga sisi lainnya hanya memiliki satu solusi mantap, yakni $u\equiv 0$. Latihan: uji keunikan bila pada $\Gamma_R$ berlaku $\frac{\partial u}{\partial n}+\alpha u=h$ dengan $\alpha\gt 0$.</p>
  <h4>Batas Cakupan</h4><p>Syarat $\alpha \gt  0$ penting bagi tanda integral Robin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teorema keunikan Bab 2–4.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas campuran memerlukan dua sisi Dirichlet agar unik.</p>
  </details>
  <details>
  <summary><h3>C. Batas Robin (konveksi tepi)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan perpindahan panas konveksi ke udara ambien pada tepi pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan syarat batas Robin $-k\frac{\partial u}{\partial n} = h(u - T_\infty)$ dengan tanda yang benar.</p>
  <h4>Poin bahasan</h4><p>Konstanta konveksi $h\gt 0$; suhu ambien $T_\infty$; limit $h\to 0$ (Neumann) dan $h\to\infty$ (Dirichlet).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat Robin Laplace: $\frac{\partial u}{\partial n} + \frac{h}{k}(u - T_\infty) = 0$ di $\partial\Omega$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa arah normal luar $\mathbf{n}$ sehingga fluks keluar bernilai positif saat $u\gt T_\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di tepi kanan $x=a$, $u_x(a,y)+\frac{h}{k}(u(a,y)-T_\infty)=0$. Saat $h\to\infty$, persamaan memaksa $u(a,y)\to T_\infty$. Latihan: tulis syarat Robin di tepi kiri $x=0$.</p>
  <h4>Batas Cakupan</h4><p>Koefisien $h$ dianggap seragam sepanjang tepi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas Robin 1D (Buku 34) ke pelat 2D.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda minus di depan $\frac{h}{k}u$ sehingga kehilangan panas berubah menjadi pemanasan tak-stabil.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip maksimum untuk batas campuran</h3></summary>
  <p><strong>Catatan:</strong> Menilai bagaimana sisi terisolasi memengaruhi letak suhu maksimum pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahwa ekstremum suhu hanya muncul di tepi Dirichlet atau titik batas Neumann, bukan di interior.</p>
  <h4>Poin bahasan</h4><p>Tepi Neumann $u_n=0$ bertindak seperti cermin simetri; argumen pantulan; ekstremum tetap di $\partial\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada domain campuran, nilai maksimum dan minimum global tetap tidak tercapai di titik interior (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Refleksikan pelat melintasi sisi terisolasi $u_n=0$ sehingga sisi tersebut menjadi bagian interior domain ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat $[0,1]^2$ dengan $u(0,y)=100$, $u(1,y)=0$, dan atas-bawah terisolasi memiliki maksimum $100$ di seluruh tepi kiri. Latihan: cek apakah titik tengah tepi terisolasi dapat bernilai lebih tinggi dari tepi Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk $\Delta u=0$ homogen.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu maksimum tak boleh berada di sepanjang tepi terisolasi.</p>
  </details>
  <details>
  <summary><h3>E. Memanfaatkan simetri untuk mereduksi domain</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan garis simetri pelat untuk membelah masalah menjadi domain lebih kecil bersyarat Neumann nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi masalah persegi dengan beban simetris menjadi setengah atau seperempat domain.</p>
  <h4>Poin bahasan</h4><p>Sumbu simetri genap $\Rightarrow \partial u/\partial n=0$; sumbu antisimetri ganjil $\Rightarrow u=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri cermin: jika $u(-x,y)=u(x,y)$ maka $u_x(0,y)=0$; jika $u(-x,y)=-u(x,y)$ maka $u(0,y)=0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sumbu simetri geometri dan data batas, ganti sumbu tersebut dengan syarat Neumann atau Dirichlet nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persegi $[-1,1]\times[0,1]$ dengan $u(x,1)=100$ dan tiga sisi lain $0$ simetris terhadap $x=0$, sehingga cukup diselesaikan pada $[0,1]\times[0,1]$ dengan $u_x(0,y)=0$. Latihan: identifikasi syarat batas di $y=0$ bila $u(x,-y)=-u(x,y)$.</p>
  <h4>Batas Cakupan</h4><p>Simetri menuntut kesamaan baik bentuk geometri maupun nilai batasnya.</p>
  <h4>Keterkaitan</h4><p>Menghemat langkah hitung di Bab 10, Bab 14, dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang $u=0$ di sumbu simetri genap padahal yang nol adalah turunannya $u_x=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Koordinat kartesius persegi panjang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan blok bangunan solusi Laplace dalam koordinat $(x,y)$ pada daerah persegi panjang tanpa mengambil alih teori penuh pemisahan variabel Buku 36.</p>
  <details>
  <summary><h3>A. Bentuk solusi produk dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pasangan fungsi trigonometrik dan hiperbolik yang memenuhi $\Delta u=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keluarga solusi produk $\sin(\lambda x)\sinh(\lambda y)$ dan $\cos(\lambda x)\cosh(\lambda y)$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\lambda^2$ dari arah berosilasi vs arah hiperbolik; empat kombinasi dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi harmonik terpisah: $u_n(x,y) = (A\cos\lambda x + B\sin\lambda x)(C\cosh\lambda y + D\sinh\lambda y)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $u_{xx}=-\lambda^2 u$ dan $u_{yy}=+\lambda^2 u$, lalu jumlahkan untuk memastikan hasilnya nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda=\pi$, $u(x,y)=\sin(\pi x)\sinh(\pi y)$ memenuhi $\Delta u=0$ dan nol di $x=0, x=1, y=0$. Latihan: uji $u(x,y)=\cos(2\pi x)\cosh(2\pi y)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap ekspansi ortogonal diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai bahan utama solusi deret Bab 8 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\sin(\lambda x)\sin(\lambda y)$ yang justru memberi $u_{xx}+u_{yy}=-2\lambda^2 u\ne 0$.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan basis untuk tiga sisi homogen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan mana arah yang memakai $\sin/\cos$ dan mana yang memakai $\sinh/\cosh$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih fungsi hiperbolik dan trigonometrik yang tepat berdasarkan pasangan sisi berhadapan yang bernilai nol.</p>
  <h4>Poin bahasan</h4><p>Sisi sejajar bernilai nol selalu dipilih sebagai arah trigonometrik ($\sin$/$\cos$); satu sisi tegak lurus menentukan $\sinh$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $[0,a]\times[0,b]$ dengan $u(0,y)=u(a,y)=u(x,0)=0$, gunakan $u_n(x,y)=\sin\!\left(\frac{n\pi x}{a}\right)\sinh\!\left(\frac{n\pi y}{a}\right)$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua sisi berhadapan yang sama-sama nol, jadikan variabel tegak lurusnya argumen $\sin/\cos$, lalu jadikan variabel lainnya argumen $\sinh$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sisi nol adalah $y=0, y=b, x=0$, maka basisnya menjadi $\sin(n\pi y/b)\sinh(n\pi x/b)$. Latihan: pilih basis jika $u(0,y)=u(a,y)=u(x,b)=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu sisi tak-homogen; kasus 4 sisi ditangani lewat superposisi (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Memudahkan evaluasi di Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\sinh(n\pi y/b)$ alih-alih $\sinh(n\pi y/a)$ pada batas $x=0,a$.</p>
  </details>
  <details>
  <summary><h3>C. Solusi tunggal untuk data batas sinus murni</h3></summary>
  <p><strong>Catatan:</strong> Menghitung koefisien tanpa integrasi Fourier bila data batas sudah berbentuk satu suku sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan solusi eksak ketika satu tepi persegi diberi fungsi $A\sin(m\pi x/a)$.</p>
  <h4>Poin bahasan</h4><p>Pencocokan langsung koefisien; pembagian oleh $\sinh(m\pi b/a)$; verifikasi keempat sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u(x,b)=T_0\sin\!\left(\frac{m\pi x}{a}\right)$ dan 3 sisi nol: $u(x,y)=T_0\frac{\sinh(m\pi y/a)}{\sinh(m\pi b/a)}\sin\!\left(\frac{m\pi x}{a}\right)$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan frekuensi $m\pi/a$, evaluasi di $y=b$, dan bagi dengan faktor $\sinh(m\pi b/a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persegi $[0,1]^2$ dengan $u(x,1)=10\sin(\pi x)$, diperoleh $u(x,y)=10\frac{\sinh(\pi y)}{\sinh(\pi)}\sin(\pi x)$. Nilai tengah $u(0{,}5;0{,}5)=10\frac{\sinh(\pi/2)}{\sinh(\pi)}\approx 1{,}993$. Latihan: tulis solusi untuk $u(x,1)=5\sin(2\pi x)$.</p>
  <h4>Batas Cakupan</h4><p>Menghindari perhitungan koefisien Fourier umum yang dipelajari di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke solusi deret umum pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $\sinh(m\pi b/a)$ sehingga di $y=b$ hasilnya tidak cocok.</p>
  </details>
  <details>
  <summary><h3>D. Peluruhan eksponensial mode tinggi ke interior</h3></summary>
  <p><strong>Catatan:</strong> Mengamati mengapa gelombang batas berfrekuensi tinggi cepat menghilang begitu masuk ke dalam pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir rasio $\sinh(n\pi y/a)/\sinh(n\pi b/a) \approx e^{-n\pi(b-y)/a}$ untuk $n$ besar.</p>
  <h4>Poin bahasan</h4><p>Efek penyaringan eliptik; dominasi mode $n=1$ di pusat pelat; ketajaman sudut hanya dekat tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi mode tinggi: $\frac{\sinh(n\pi y/a)}{\sinh(n\pi b/a)} \approx e^{-n\pi(b-y)/a}$ bila $n\pi y/a \gg 1$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor peluruhan untuk $n=1, 3, 5$ pada titik tengah $y=b/2$ guna melihat kecepatan konvergensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persegi $[0,1]^2$ di pusat $y=0{,}5$, rasio $\frac{\sinh(n\pi/2)}{\sinh(n\pi)}\approx e^{-n\pi/2}$ bernilai $0{,}208$ ($n=1$), $0{,}0090$ ($n=3$), dan $0{,}00039$ ($n=5$). Latihan: hitung rasio pada $y=0{,}9$.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara kuantitatif keteraturan $C^\infty$ Subbab 2.D.</p>
  <h4>Keterkaitan</h4><p>Mendukung metode taksiran cepat Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira mode tinggi tetap signifikan di pusat pelat persegi panjang.</p>
  </details>
  <details>
  <summary><h3>E. Masalah persegi panjang dengan sisi Neumann</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi basis kosinus ketika pasangan sisi berhadapan bersifat terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok solusi produk untuk batas Neumann homogen di $x=0$ dan $x=a$.</p>
  <h4>Poin bahasan</h4><p>Basis $\cos(n\pi x/a)$ termasuk mode konstan $n=0$; fungsi $C_0 + D_0 y$ untuk $n=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis Neumann di $x=0,a$: $u_0(x,y)=C_0+D_0 y$ dan $u_n(x,y)=\cos\!\left(\frac{n\pi x}{a}\right)\cosh\!\left(\frac{n\pi y}{a}\right)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji turunan $x$ di $x=0$ dan $x=a$ untuk memastikan $\sin(0)=\sin(n\pi)=0$, lalu pilih $\sinh$ atau $\cosh$ sesuai syarat di $y=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u_x(0,y)=u_x(a,y)=0$, $u(x,0)=0$, dan $u(x,b)=100$, maka solusi eksaknya murni mode $n=0$: $u(x,y)=100y/b$. Latihan: pilih kombinasi $y$ jika $u_y(x,0)=0$ dan $u(x,b)=10\cos(\pi x/a)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan ekspansi deret kosinus umum diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku linier $D_0 y$ pada mode $n=0$ sehingga gagal memenuhi syarat batas konstan tak-nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Koordinat polar untuk daerah lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan Laplacian dalam koordinat polar $(r,\theta)$ untuk menyelesaikan masalah Dirichlet dan Neumann pada cakram serta cincin.</p>
  <details>
  <summary><h3>A. Laplacian dalam koordinat polar</h3></summary>
  <p><strong>Catatan:</strong> Mengubah operator $u_{xx}+u_{yy}$ ke variabel jari-jari $r$ dan sudut $\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk baku persamaan Laplace polar dan memeriksa singularitas koordinat di $r=0$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $x=r\cos\theta, y=r\sin\theta$; rumus $u_{rr}+\frac{1}{r}u_r+\frac{1}{r^2}u_{\theta\theta}=0$; periodisitas $2\pi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Laplace polar: $u_{rr} + \frac{1}{r}u_r + \frac{1}{r^2}u_{\theta\theta} = 0$ untuk $r\gt 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk divergens $\frac{1}{r}(ru_r)_r + \frac{1}{r^2}u_{\theta\theta}=0$ untuk memeriksa solusi radial dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji $u(r,\theta)=r^2\cos(2\theta)$: $u_{rr}=2\cos(2\theta)$, $\frac{1}{r}u_r=2\cos(2\theta)$, $\frac{1}{r^2}u_{\theta\theta}=-4\cos(2\theta)$, jumlah $=0$. Latihan: uji $u(r)=\ln r$.</p>
  <h4>Batas Cakupan</h4><p>Syarat $r\gt 0$ hanya akibat pemilihan koordinat; di $r=0$ solusi cakram tetap mulus.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar solusi cakram (7.B–7.C) dan cincin (7.E).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $\frac{1}{r}$ pada $u_r$ atau faktor $\frac{1}{r^2}$ pada $u_{\theta\theta}$.</p>
  </details>
  <details>
  <summary><h3>B. Harmonik lingkaran $r^n\cos(n\theta)$ dan $r^n\sin(n\theta)$</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keluarga solusi dasar polar yang terbatas di pusat cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih mode radial yang sah untuk interior cakram ($r^n$) versus eksterior/cincin ($r^{-n}, \ln r$).</p>
  <h4>Poin bahasan</h4><p>Persamaan Cauchy-Euler $r^2 R'' + r R' - n^2 R = 0$; akar $\pm n$ untuk $n\ge 1$; akar ganda $0$ ($1, \ln r$).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi terbatas di $r=0$: $u(r,\theta) = a_0 + \sum_{n=1}^\infty r^n(a_n\cos n\theta + b_n\sin n\theta)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang suku $\ln r$ dan $r^{-n}$ bila pusat $r=0$ termasuk di dalam domain $\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk cakram $r\le 2$ dengan $u(2,\theta)=3+4\cos\theta-2\sin(2\theta)$, pencocokan langsung memberi $u(r,\theta)=3+2r\cos\theta-\frac{1}{2}r^2\sin(2\theta)$. Pada $(r,\theta)=(1,\pi/4)$, $u=3+\sqrt{2}-0{,}5\approx 3{,}9142$. Latihan: tentukan $u(r,\theta)$ bila $u(3,\theta)=1+6\cos(2\theta)$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi koefisien umum memakai integral Fourier dibahas di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai pada soal cakram dan nilai rata-rata Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku $r^{-n}$ ke dalam cakram padat sehingga solusi meledak di pusat.</p>
  </details>
  <details>
  <summary><h3>C. Rumus integral Poisson pada cakram</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan representasi tertutup solusi Dirichlet cakram untuk sembarang data batas kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kernel Poisson untuk menghitung nilai solusi dan menurunkan kembali sifat nilai rata-rata.</p>
  <h4>Poin bahasan</h4><p>Bentuk $u(r,\theta)=\frac{R^2-r^2}{2\pi}\int_0^{2\pi}\frac{g(\phi)}{R^2-2rR\cos(\theta-\phi)+r^2}\,d\phi$; sifat kernel.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus integral Poisson ($r\lt R$): $u(r,\theta) = \frac{R^2-r^2}{2\pi}\int_0^{2\pi} \frac{g(\phi)\,d\phi}{R^2-2rR\cos(\theta-\phi)+r^2}$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi di $r=0$ untuk memperoleh $\frac{1}{2\pi}\int_0^{2\pi}g(\phi)\,d\phi$, atau gunakan kernel untuk memeriksa kepositifan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $g(\phi)\equiv C$, integral Poisson harus mengembalikan $C$ untuk semua $r\lt R$. Latihan: evaluasi kernel Poisson pada $r=R/2$ dan $\theta=\phi$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh dari jumlah deret geometri menjadi pengayaan opsional.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 2.B dan 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda minus pada suku $-2rR\cos(\theta-\phi)$ di penyebut.</p>
  </details>
  <details>
  <summary><h3>D. Solusi radial pada daerah cincin (anulus)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah Laplace simetris sudut $u=u(r)$ di antara dua lingkaran sepusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan profil logaritmik $u(r)=A+B\ln r$ untuk cincin $R_1\le r\le R_2$.</p>
  <h4>Poin bahasan</h4><p>Kasus $u_{\theta\theta}=0$; integrasi $(ru_r)_r=0$; aplikasi pada kabel koaksial dan pipa silinder berisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi radial anulus: $u(r) = u_1 + (u_2 - u_1)\frac{\ln(r/R_1)}{\ln(R_2/R_1)}$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $r=R_1$ dan $r=R_2$ ke $A+B\ln r$, selesaikan sistem $2\times 2$ untuk $A$ dan $B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk anulus $1\le r\le 2$ dengan $u(1)=100$ V dan $u(2)=0$ V, $u(r)=100-\frac{100}{\ln 2}\ln r$. Pada $r=1{,}5$, $u(1{,}5)\approx 41{,}5037$ V. Latihan: hitung $u(r)$ pada $r=1{,}25$ dan bandingkan dengan rata-rata linier $75$ V.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk data batas bebas sudut $\theta$.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada kajian potensial listrik (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan interpolasi linier $u(r)=100(2-r)$ padahal geometri silinder bersifat logaritmik.</p>
  </details>
  <details>
  <summary><h3>E. Cincin dengan data batas bergantung sudut</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suku $r^n$ dan $r^{-n}$ ketika domain tidak memuat titik asal $r=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien $A_n, B_n$ dari sistem linier $2\times 2$ pada kedua lingkaran batas $r=R_1$ dan $r=R_2$.</p>
  <h4>Poin bahasan</h4><p>Keberadaan $r^{-n}$ karena $0\notin\Omega$; pencocokan mode $\cos(n\theta)$ dan $\sin(n\theta)$ di dua jari-jari.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode $n$ pada anulus $R_1\le r\le R_2$: $(A_n r^n + B_n r^{-n})\cos n\theta + (C_n r^n + D_n r^{-n})\sin n\theta$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dua persamaan batas di $r=R_1$ dan $r=R_2$ untuk setiap $n$, lalu selesaikan sistem $2\times 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $1\le r\le 2$ dengan $u(1,\theta)=0$ dan $u(2,\theta)=3\cos\theta$, didapat $A_1+B_1=0$ dan $2A_1+B_1/2=3$, sehingga $A_1=2, B_1=-2$ dan $u(r,\theta)=(2r-2/r)\cos\theta$. Latihan: cek nilai $u$ di kedua batas.</p>
  <h4>Batas Cakupan</h4><p>Untuk geometri irisan kue ($0\lt\theta\lt\alpha$), gunakan sudut pecahan $n\pi/\alpha$.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan koordinat polar sebelum ringkasan solusi deret Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membuang suku $r^{-n}$ pada anulus karena kebiasaan dari soal cakram padat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Solusi deret untuk masalah lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan penggunaan praktis deret Fourier-hiperbolik yang sudah teruji untuk evaluasi numerik pelat, tanpa menduplikasi teori konvergensi Calculus Buku 34 atau pemisahan variabel Buku 36.</p>
  <details>
  <summary><h3>A. Struktur deret untuk sisi konstan $u(x,b)=T_0$</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan ekspansi solusi persegi panjang dengan tiga sisi nol dan satu sisi suhu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rumus deret baku untuk menghitung suhu di titik interior pelat persegi.</p>
  <h4>Poin bahasan</h4><p>Suku ganjil $n=1,3,5,\dots$; faktor $4T_0/(n\pi)$; rasio $\sinh(n\pi y/a)/\sinh(n\pi b/a)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret sisi konstan $u(x,b)=T_0$: $u(x,y) = \frac{4T_0}{\pi}\sum_{k=0}^\infty \frac{1}{2k+1}\frac{\sinh((2k+1)\pi y/a)}{\sinh((2k+1)\pi b/a)}\sin\!\left(\frac{(2k+1)\pi x}{a}\right)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung beberapa suku pertama ($n=1, 3, 5$) dan pantau jumlah parsial sampai stabil pada ketelitian yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persegi satuan ($a=b=1$) dengan $T_0=100$, di pusat $(0{,}5; 0{,}5)$ diperoleh suku $n=1$: $25{,}3716$, $n=3$: $-0{,}3812$ (jumlah $24{,}9904$), $n=5$: $+0{,}0099$ (jumlah $25{,}0003$), menuju nilai eksak $25{,}0000$. Latihan: hitung pendekatan dua suku di $(0{,}5; 0{,}25)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan koefisien ortogonalitas diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 6 pada perhitungan numerik nyata di Bab 14 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku genap $n=2,4,6$ yang seharusnya bernilai nol karena simetri.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan konvergensi di interior vs tepi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan berapa suku yang dibutuhkan di pusat pelat dibanding dekat sisi tak-homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa konvergensi deret melambat tajam ketika $y\to b$ dekat batas lompat.</p>
  <h4>Poin bahasan</h4><p>Peluruhan eksponensial $e^{-n\pi(b-y)/a}$ di interior; fenomena Gibbs di dekat sudut $(0,b)$ dan $(a,b)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $y=b$, rasio hiperbolik bernilai $1$ sehingga deret berubah menjadi deret Fourier tangga yang meluruh lambat $O(1/n)$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio suku ke-3 terhadap suku ke-1 untuk $y/b=0{,}5$ dan $y/b=0{,}95$ guna menilai jumlah suku yang perlu dihitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di pusat persegi satuan ($y=0{,}5$), dua suku saja sudah akurat di bawah $0{,}04\%$; di $y=0{,}95$, dibutuhkan lebih dari $20$ suku. Latihan: cek rasio suku $n=3$ terhadap $n=1$ di $y=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Teknik percepatan konvergensi deret di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menentukan kapan aproksimasi satu suku aman digunakan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua suku pertama akurat di dekat sudut batas $(0,b)$ tempat suhu melompat.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi numerik deret pada cakram</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan suku-suku awal deret polar untuk menghitung potensial atau suhu di dalam cakram.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pendekatan solusi polar pada titik $(r,\theta)$ dengan memeriksa faktor redaman $(r/R)^n$.</p>
  <h4>Poin bahasan</h4><p>Faktor $(r/R)^n$ menekan suku tinggi di interior; perbandingan $r/R=0{,}25$ vs $r/R=0{,}9$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik dalam cakram $r\lt R$, mode ke-$n$ diredam oleh faktor $(r/R)^n$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah data batas ke koefisien trigonometri rendah, kalikan $(r/R)^n$, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r/R=0{,}5$, mode $n=5$ sudah mengecil ke $(0{,}5)^5=0{,}03125$ ($3{,}1\%$), sedangkan mode $n=10$ tinggal $0{,}00098$. Latihan: hitung redaman mode $n=4$ pada $r/R=0{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada evaluasi praktis, bukan teorema konvergensi seragam.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa faktor redaman adalah $(r/R)^n$, bukan $r^n$ (kesalahan satuan bila $R\ne 1$).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi solusi deret dengan simetri dan batas</h3></summary>
  <p><strong>Catatan:</strong> Mengecek kebenaran rumus deret melalui tiga uji cepat tanpa mengulang seluruh penurunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji batas nol, uji simetri sumbu, dan uji nilai pusat eksak pada deret lapangan.</p>
  <h4>Poin bahasan</h4><p>Uji $u(0,y)=u(a,y)=u(x,0)=0$; uji simetri $u(a-x,y)=u(x,y)$; uji nilai pusat persegi $T_0/4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji simetri persegi satuan: jumlah empat sisi bersuhu $T_0$ memberi solusi konstan $T_0$, sehingga satu sisi di pusat harus $T_0/4$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi titik simetri $(a/2,a/2)$ ke jumlah parsial deret untuk memverifikasi ketepatan koefisien dan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu deret memberi $u(0{,}5;0{,}5)\approx 50$ padahal $T_0=100$, langsung terdeteksi ada kesalahan faktor $2$ pada koefisien. Latihan: gunakan uji serupa untuk persegi dengan dua sisi bersebelahan bersuhu $100$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pelat bujur sangkar ($a=b$).</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai kontrol mutu pada latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil deret tanpa membandingkannya dengan batas prinsip maksimum $[0,T_0]$.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan deret dan transisi ke Buku 36</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan pembahasan deret di Buku 35 terhadap Buku 36.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi masalah lapangan yang memerlukan penurunan pemisahan variabel penuh.</p>
  <h4>Poin bahasan</h4><p>Batas domain kompleks; fungsi batas sembarang; syarat Robin transendental; peran Buku 36.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembahasan deret eigen umum dan ortogonalitas Sturm-Liouville ditangani pada Buku 30 dan Buku 36 (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus jadi Bab 8 untuk kasus baku, dan rujuk Buku 36 saat menghadapi syarat batas tak-standar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat batas konveksi di kedua ujung pelat menghasilkan persamaan transendental $\tan(\lambda a)=\dots$ yang dibahas tuntas di Buku 36. Latihan: bedakan kapan cukup memakai solusi produk satu suku (Subbab 6.C) vs deret tak-hingga.</p>
  <h4>Batas Cakupan</h4><p>Menjaga agar tidak terjadi tumpang tindih dengan Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menutup blok metode deret sebelum tafsiran potensial Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghafal koefisien deret $4T_0/(n\pi)$ untuk data batas non-konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Tafsiran potensial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah makna geometris solusi Laplace melalui kurva ekwipotensial, garis fluks/medan, dan keortogonalannya.</p>
  <details>
  <summary><h3>A. Kurva ekwipotensial (isoterm)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan kontur tempat fungsi harmonik bernilai konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan menganalisis keluarga kurva tingkat $u(x,y)=c$ untuk solusi Laplace sederhana.</p>
  <h4>Poin bahasan</h4><p>Definisi isoterm/ekwipotensial; tidak pernah berpotongan kecuali di titik pelana ($\nabla u=0$); tidak membentuk loop tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva tingkat (isoterm/ekwipotensial): himpunan $\{(x,y)\in\Omega : u(x,y) = c\}$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel $u(x,y)=c$ lalu sketsa bentuk kurva (garis lurus, hiperbola, atau lingkaran sepusat) untuk beberapa nilai $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,y)=x^2-y^2$, kurva ekwipotensial adalah hiperbola; di titik pelana $(0,0)$, kurva $c=0$ ($y=\pm x$) berpotongan tegak lurus. Latihan: sketsa isoterm untuk $u(x,y)=xy$ dan $u(r)=100-100\ln r/\ln 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk medan 2D planar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pasangan garis medan ortogonal pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menggambar isoterm membentuk lingkaran tertutup di interior pelat (melanggar prinsip maksimum).</p>
  </details>
  <details>
  <summary><h3>B. Garis medan dan garis fluks panas</h3></summary>
  <p><strong>Catatan:</strong> Melacak arah pergerakan panas atau muatan uji sepanjang gradien $-\nabla u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persamaan garis medan yang selalu tegak lurus terhadap kurva ekwipotensial.</p>
  <h4>Poin bahasan</h4><p>Vektor gradien $\nabla u$; arah aliran $-\nabla u$; kerapatan garis medan menunjukkan besarnya $|\nabla u|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah garis fluks/medan mengikuti persamaan diferensial $\frac{dy}{dx} = \frac{u_y}{u_x}$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien $\nabla u$, selesaikan PDB kurva ortogonal, lalu beri tanda panah dari potensial tinggi ke potensial rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,y)=x^2-y^2$, $\frac{dy}{dx}=-\frac{y}{x}\Rightarrow xy=K$ (hiperbola tegak lurus). Latihan: tentukan persamaan garis medan untuk potensial radial $u(r)=A+B\ln r$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi aliran kompleks secara formal.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang pada kajian pelat listrik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis fluks dari suhu rendah menuju suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Sifat ortogonalitas dan jaringan aliran</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa perpotongan isoterm dan garis fluks selalu membentuk sudut siku-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\nabla u \cdot \mathbf{t} = 0$ dan menggunakannya untuk memeriksa sketsa medan secara visual.</p>
  <h4>Poin bahasan</h4><p>Perkalian titik antara vektor singgung isoterm dan gradien; interpretasi kotak-kotak kurvilinier pada batas terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\mathbf{E}=-\nabla V$ dan $\nabla V\perp$ kurva $V=c$, garis medan selalu memotong ekwipotensial secara ortogonal (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa pada tepi Dirichlet garis medan masuk tegak lurus, sedangkan pada tepi Neumann nol garis medan sejajar batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tepi terisolasi ($u_n=0$), tidak ada fluks menembus tepi sehingga garis isoterm memotong tepi terisolasi secara tegak lurus. Latihan: sketsa isoterm dan garis fluks pada pelat dengan tepi kiri $100$, kanan $0$, atas-bawah terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada setiap titik bukan titik pelana ($\nabla u\ne 0$).</p>
  <h4>Keterkaitan</h4><p>Memperdalam tafsiran fisis Bab 4 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis isoterm sejajar dengan dinding terisolasi.</p>
  </details>
  <details>
  <summary><h3>D. Titik pelana dan ketiadaan ekstremum interior</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bentuk permukaan 3D $z=u(x,y)$ di sekitar titik kritis $\nabla u=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan uji turunan kedua $u_{xx}u_{yy}-u_{xy}^2$ untuk membuktikan setiap titik kritis tak-degenerat adalah titik pelana.</p>
  <h4>Poin bahasan</h4><p>Substitusi $u_{yy}=-u_{xx}$ menghasilkan $D = -u_{xx}^2 - u_{xy}^2 \le 0$; permukaan selalu berbentuk pelana.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan Hessian fungsi harmonik: $D = u_{xx}u_{yy}-u_{xy}^2 = -(u_{xx}^2+u_{xy}^2) \le 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik dengan $u_x=u_y=0$, evaluasi $D$, dan tafsirkan bila $D\lt 0$ (pelana pasti).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,y)=x^2-y^2$, satu-satunya titik kritis adalah $(0,0)$ dengan $D=-4\lt 0$ (pelana). Latihan: klasifikasikan titik kritis fungsi harmonik $u(x,y)=xy+x$.</p>
  <h4>Batas Cakupan</h4><p>Kasus degenerat $D=0$ tetap tidak memiliki ekstremum lokal menurut prinsip maksimum kuat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara geometris mengapa prinsip maksimum Bab 2.C benar.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik dengan $\nabla u=0$ di dalam pelat pasti merupakan suhu maksimum atau minimum.</p>
  </details>
  <details>
  <summary><h3>E. Energi medan dan kapasitansi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan integral $\iint |\nabla V|^2\,dA$ dengan energi elektrostatik tersimpan pada pelat atau anulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi medan listrik dan kapasitansi per satuan panjang dari dua silinder sepusat.</p>
  <h4>Poin bahasan</h4><p>Energi $W=\frac{\varepsilon_0}{2}\iint |\nabla V|^2\,dA$; kapasitansi $C=2\pi\varepsilon_0/\ln(R_2/R_1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi elektrostatik per satuan panjang: $W = \frac{\varepsilon_0}{2}\iint_\Omega |\nabla V|^2\,dx\,dy$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $|\nabla V|$ dari solusi potensial (Bab 7.D), integralkan pada anulus $[R_1,R_2]$, lalu bagi $2W/(\Delta V)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk anulus $R_1=1, R_2=2$ dan $\Delta V=100$ V, diperoleh $E(r)=\frac{100}{r\ln 2}$ dan kapasitansi per meter $C=\frac{2\pi\varepsilon_0}{\ln 2}$. Latihan: hitung rasio energi bila jari-jari luar digandakan menjadi $R_2=4$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek pinggiran 3D pada ujung silinder.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip energi (Bab 3.B) dengan aplikasi listrik (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor kuadrat pada $|\nabla V|^2$ saat menghitung energi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Superposisi beberapa syarat tepi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik pemecahan masalah nilai batas dengan banyak sisi tak-homogen menjadi jumlah sub-masalah satu sisi.</p>
  <details>
  <summary><h3>A. Prinsip superposisi untuk masalah Laplace</h3></summary>
  <p><strong>Catatan:</strong> Memecah masalah dengan empat tepi aktif menjadi jumlah empat masalah dengan tiga tepi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan linieritas operator $\Delta u=0$ untuk mendekomposisi masalah batas majemuk.</p>
  <h4>Poin bahasan</h4><p>Jumlah $u = u_1+u_2+u_3+u_4$; setiap sub-masalah memiliki tiga sisi nol dan satu sisi aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi Laplace: jika $\Delta u_k=0$ di $\Omega$ dan $u_k=g_k$ di $\partial\Omega$, maka $u=\sum u_k$ memenuhi $u=\sum g_k$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar setiap sisi tak-nol, bentuk satu sub-masalah per sisi dengan sisi lainnya disetel nol, lalu jumlahkan solusi akhirnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persegi satuan dengan $u(x,1)=100$ dan $u(1,y)=60$ dipecah menjadi $u_1$ (atas $100$) dan $u_2$ (kanan $60$); di pusat $(0{,}5;0{,}5)$ diperoleh $u=25+15=40$. Latihan: hitung nilai pusat bila semua empat sisi bernilai $20, 40, 60, 80$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah untuk PDP linier homogen dan syarat batas linier.</p>
  <h4>Keterkaitan</h4><p>Menggunakan basis satu sisi dari Bab 6 dan deret Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai batas secara salah atau mengulang kontribusi sisi yang sama dua kali.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi empat sisi persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun keempat sub-masalah dengan orientasi basis $\sin/\sinh$ yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis bentuk eksak masing-masing komponen $u_1, u_2, u_3, u_4$ pada $[0,a]\times[0,b]$.</p>
  <h4>Poin bahasan</h4><p>Tepi bawah $y=0$ pakai $\sinh(n\pi(b-y)/a)$; tepi atas $y=b$ pakai $\sinh(n\pi y/a)$; tepi kiri/kanan menukar $x,y$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sisi kiri $x=0$ aktif, gunakan faktor $\frac{\sinh(n\pi(a-x)/b)}{\sinh(n\pi a/b)}\sin\!\left(\frac{n\pi y}{b}\right)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap komponen: harus nol pada ketiga sisi lainnya dan tepat sama dengan data batas pada sisi aktifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $u(x,0)=10\sin(\pi x/a)$ dan $u(x,b)=20\sin(\pi x/a)$ dengan $x=0,a$ nol, solusinya $10\frac{\sinh(\pi(b-y)/a)}{\sinh(\pi b/a)}\sin(\pi x/a) + 20\frac{\sinh(\pi y/a)}{\sinh(\pi b/a)}\sin(\pi x/a)$. Latihan: verifikasi di $y=0$ dan $y=b$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada persegi panjang standar.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada latihan Dirichlet Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\sinh(n\pi y/a)$ untuk sisi bawah $y=0$ sehingga gagal bernilai nol di $y=b$.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan komponen harmonik linier sudut</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan nilai sudut tak-nol menggunakan polinomial bilinear $A+Bx+Cy+Dxy$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi pengangkat sudut $v(x,y)$ agar sisa $w=u-v$ bernilai nol di keempat sudut persegi.</p>
  <h4>Poin bahasan</h4><p>Sifat harmonik $v(x,y)=A+Bx+Cy+Dxy$ ($v_{xx}=v_{yy}=0$); perbaikan konvergensi deret.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengangkat bilinear sudut: $v(x,y) = A + Bx + Cy + Dxy$ memenuhi $\Delta v = 0$ secara identik (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan empat konstanta $A, B, C, D$ pada keempat titik sudut $(0,0), (a,0), (0,b), (a,b)$, lalu selesaikan masalah sisa $w=u-v$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u(0,0)=0, u(1,0)=10, u(0,1)=20, u(1,1)=40$, maka $v(x,y)=10x+20y+10xy$ dan sisa $w$ nol di keempat sudut. Latihan: cek bahwa $\Delta v=0$ dan evaluasi $v(0{,}5;0{,}5)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain persegi panjang.</p>
  <h4>Keterkaitan</h4><p>Mengurangi efek lonjakan sudut (fenomena Gibbs) pada Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku silang $xy$ tidak harmonik karena mengandung perkalian dua variabel.</p>
  </details>
  <details>
  <summary><h3>D. Superposisi syarat batas Dirichlet dan Neumann</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dua sub-masalah bertipe campuran dengan tetap menjaga kompatibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah pelat dengan dua sisi aktif berbeda tipe menjadi masalah masing-masing satu sisi aktif.</p>
  <h4>Poin bahasan</h4><p>Satu sisi Dirichlet $u=g$ dan satu sisi Neumann $u_n=h$; kedua sub-masalah memakai lokasi tipe batas yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada superposisi masalah campuran, setiap $u_k$ wajib memiliki tipe batas yang identik di seluruh $\partial\Omega$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengubah sisi Dirichlet menjadi Neumann di sub-masalah kedua; hanya nolkan nilai ruas kanannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u(0,y)=10$, $u_x(a,y)=5$, $u(x,0)=u(x,b)=0$, pecah menjadi ($u(0,y)=10, u_x(a,y)=0$) dan ($u(0,y)=0, u_x(a,y)=5$). Latihan: tuliskan kedua sub-masalah bila $u_y(x,b)=3$.</p>
  <h4>Batas Cakupan</h4><p>Masalah Neumann murni tidak dapat dipecah bila masing-masing sub-masalah gagal syarat kompatibilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan superposisi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar jenis syarat batas (Dirichlet menjadi Neumann) antar sub-masalah.</p>
  </details>
  <details>
  <summary><h3>E. Memanfaatkan superposisi untuk rata-rata cepat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai pusat persegi sebarang hanya dari rata-rata empat nilai tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan cepat $u(a/2,a/2)=\frac{1}{4}(\bar{g}_1+\bar{g}_2+\bar{g}_3+\bar{g}_4)$ pada pelat bujur sangkar.</p>
  <h4>Poin bahasan</h4><p>Simetri rotasi $90^\circ$ pada persegi; rata-rata tiap sisi; nilai eksak di titik pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bujur sangkar $[0,a]^2$ dengan rata-rata tepi $\bar{g}_1,\dots,\bar{g}_4$, nilai di pusat adalah $u(a/2,a/2)=\frac{1}{4}\sum_{i=1}^4 \bar{g}_i$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rata-rata integral masing-masing dari empat tepi, lalu jumlahkan dan bagi empat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat bujur sangkar bersuhu $100, 0, 20, 40$ pada keempat tepinya memiliki suhu pusat eksak $\frac{100+0+20+40}{4}=40\,^\circ\text{C}$. Latihan: hitung suhu pusat bila tepi atas $u(x,1)=100x$ dan tiga sisi lain $0$.</p>
  <h4>Batas Cakupan</h4><p>Eksak di pusat hanya untuk bujur sangkar ($a=b$), bukan persegi panjang umum.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik verifikasi utama Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\frac{1}{4}\sum\bar{g}_i$ pada persegi panjang dengan rasio aspek $a\ne b$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Median dengan sumber</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan Laplace homogen ke persamaan Poisson $\Delta u = -f(x,y)$ untuk memodelkan sumber kalor atau rapat muatan dalam domain.</p>
  <details>
  <summary><h3>A. Perumusan persamaan Poisson 2D</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pembangkitan kalor internal atau rapat muatan listrik ke dalam operator Laplacian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $\Delta u = -q/k$ (panas) dan $\Delta V = -\rho/\varepsilon_0$ (elektrostatik) dari hukum kekekalan.</p>
  <h4>Poin bahasan</h4><p>Tanda negatif sumber; perbedaan sifat kualitatif terhadap Laplace homogen; hilangnya prinsip maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Poisson 2D: $\Delta u(x,y) = -f(x,y)$ pada $\Omega$, dengan $f(x,y) \ge 0$ melambangkan sumber positif (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan suku sumber pada neraca fluks $\nabla\cdot(-k\nabla u)=q$ lalu bagi dengan $-k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat berarus listrik menghasilkan $q/k=4000\,\text{K/m}^2$ sehingga $\Delta u = -4000$. Latihan: tulis persamaan Poisson bagi daerah bermuatan listrik seragam $\rho_0$.</p>
  <h4>Batas Cakupan</h4><p>Solusi fundamental 2D dibahas hanya secara ringkas tanpa teori potensial Newton lanjut.</p>
  <h4>Keterkaitan</h4><p>Memperluas model homogen Bab 1–10.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\Delta u = +q/k$ sehingga suhu bagian dalam pelat yang dipanaskan tampak lebih dingin dari tepinya.</p>
  </details>
  <details>
  <summary><h3>B. Solusi radial pada silinder bersumber konstan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan distribusi suhu mantap di dalam kawat atau batang silinder berarus listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan profil parabolik $T(r) = T_s + \frac{q}{4k}(R^2 - r^2)$ dan menghitung suhu puncak di sumbu pusat.</p>
  <h4>Poin bahasan</h4><p>Operator radial $\frac{1}{r}(rT_r)_r = -q/k$; syarat teratur $T_r(0)=0$; suhu maksimum di $r=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil suhu silinder bersumber konstan: $T(r) = T_s + \frac{q}{4k}(R^2 - r^2)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan $(rT_r)_r = -qr/k$ dua kali terhadap $r$, buang suku $\ln r$ agar terbatas di $r=0$, lalu terapkan $T(R)=T_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $R=0{,}1$ m, $q/k=4000\,\text{K/m}^2$, $T_s=20\,^\circ\text{C}$, diperoleh suhu pusat $T(0)=20+\frac{4000}{4}(0{,}01)=30\,^\circ\text{C}$ dan $T(0{,}05)=27{,}5\,^\circ\text{C}$. Latihan: hitung $T(0)$ jika jari-jari digandakan menjadi $R=0{,}2$ m.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sifat material konstan dan simetri aksial penuh.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan profil bersumber terhadap profil Laplace logaritmik Subbab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan konstanta $C_1\ln r$ di sumbu $r=0$ sehingga suhu pusat menjadi tak-hingga.</p>
  </details>
  <details>
  <summary><h3>C. Dekomposisi partikular plus homogen</h3></summary>
  <p><strong>Catatan:</strong> Mengubah masalah Poisson bersyarat batas tak-nol menjadi masalah Laplace biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan solusi menjadi $u = u_p + u_h$ di mana $\Delta u_p = -f$ dan $\Delta u_h = 0$.</p>
  <h4>Poin bahasan</h4><p>Pemilihan solusi partikular sederhana $u_p(x,y)=-\frac{f_0}{4}(x^2+y^2)$ atau $-\frac{f_0}{2}x^2$; pembaruan syarat batas $u_h=g-u_p$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi Poisson: $u = u_p + u_h$ dengan $\Delta u_p = -f$, $\Delta u_h = 0$, dan $u_h|_{\partial\Omega} = g - u_p|_{\partial\Omega}$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tebak satu $u_p$ mudah yang memenuhi $\Delta u_p=-f$, hitung nilainya pada batas $\partial\Omega$, lalu selesaikan masalah Laplace bagi $u_h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\Delta u = -4$ pada $[0,1]^2$ dengan $u=0$ di tepi, pilih $u_p(x,y)=-2x^2$ sehingga $u_h$ memenuhi $\Delta u_h=0$ dengan $u_h(1,y)=2$ dan $u_h(x,0)=u_h(x,1)=2x^2$. Latihan: pilih alternatif simetris $u_p(x,y)=-(x^2+y^2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi Green 2D penuh (milik buku lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menggunakan seluruh peralatan Bab 6–10 untuk menyelesaikan $u_h$.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $u_p$ dari data batas $g$ saat menyusun syarat batas $u_h$.</p>
  </details>
  <details>
  <summary><h3>D. Syarat kompatibilitas Poisson-Neumann</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan syarat kompatibilitas fluks global ketika terdapat sumber internal di dalam domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung neraca $\oint_{\partial\Omega}\frac{\partial u}{\partial n}\,ds = -\iint_\Omega f\,dA$ untuk $\Delta u=-f$.</p>
  <h4>Poin bahasan</h4><p>Teorema divergensi; makna fisis: panas yang dibangkitkan di dalam harus keluar melalui tepi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompatibilitas Poisson-Neumann ($\Delta u=-f$): $\oint_{\partial\Omega} h\,ds = -\iint_\Omega f\,dA$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung integral sumber total $\iint_\Omega f\,dA$ dan bandingkan terhadap fluks keluar total $\oint_{\partial\Omega} h\,ds$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sumber konstan $f_0=4$ pada cakram $r\le 1$ (luas $\pi$), maka fluks keluar total harus memenuhi $\oint u_r(1,\theta)\,d\theta = -4\pi$, sehingga rata-rata $u_r(1,\theta)=-2$. Latihan: periksa syarat pada persegi satuan dengan $f_0=8$ dan tiga sisi terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Bila sisi Dirichlet ada, syarat ini tidak mengikat.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda minus antara fluks keluar dan sumber internal.</p>
  </details>
  <details>
  <summary><h3>E. Perubahan sifat ekstremum akibat sumber</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa sumber positif memungkinkan titik maksimum ketat di bagian dalam domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku prinsip super-harmonik ($\Delta u\le 0$) dan sub-harmonik ($\Delta u\ge 0$).</p>
  <h4>Poin bahasan</h4><p>Pada $\Delta u=-f\le 0$, minimum tetap di batas $\partial\Omega$, tetapi maksimum dapat berada di interior.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi super-harmonik ($\Delta u\le 0$) memenuhi prinsip minimum $\min_{\bar{\Omega}}u = \min_{\partial\Omega}u$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $\Delta u$ di seluruh domain untuk menentukan ekstremum mana yang masih terkunci di batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder berarus (Subbab 11.B), $T_s=20\,^\circ\text{C}$ adalah suhu minimum (di tepi), sementara maksimum $30\,^\circ\text{C}$ berada tepat di pusat $r=0$. Latihan: tentukan di mana letak minimum dan maksimum jika $f\lt 0$ (penyerap panas).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sumber nonlinear $f(u)$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan prinsip maksimum Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menolak solusi dengan suhu puncak interior hanya karena terbiasa dengan prinsip maksimum Laplace homogen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel masalah lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun referensi matriks klasifikasi masalah Laplace dan Poisson lintas geometri, syarat batas, dan keunikan.</p>
  <details>
  <summary><h3>A. Matriks geometri vs koordinat dan basis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk domain dengan sistem koordinat dan keluarga fungsi dasar yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sistem koordinat Kartesius vs polar beserta blok basis solusinya secara tepat.</p>
  <h4>Poin bahasan</h4><p>Persegi panjang $\to (x,y)$ $\sin/\cos$ dan $\sinh/\cosh$; cakram $\to (r,\theta)$ $r^n$; anulus $\to r^n, r^{-n}, \ln r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan basis bergantung penuh pada simetri batas domain $\partial\Omega$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan bentuk batas $\partial\Omega$ dengan kurva koordinat konstan ($x=c, y=c$, atau $r=c$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat berlubang konsentris membutuhkan koordinat polar dengan suku $r^n, r^{-n}, \ln r$. Latihan: pilih koordinat dan basis untuk setengah cakram $0\le r\le R, 0\le\theta\le\pi$.</p>
  <h4>Batas Cakupan</h4><p>Koordinat eliptik dan parabolik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai koordinat Kartesius untuk menyelesaikan cakram $r\le R$.</p>
  </details>
  <details>
  <summary><h3>B. Matriks syarat batas, kompatibilitas, dan keunikan</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan Dirichlet, Neumann, campuran, dan Robin dalam satu tabel kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelayakan dan keunikan setiap masalah Laplace sebelum memulai perhitungan.</p>
  <h4>Poin bahasan</h4><p>Dirichlet (unik, tanpa syarat fluks); Neumann (unik+$C$, wajib $\oint h\,ds=0$); Campuran/Robin (unik).</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan keunikan: solusi Laplace pada domain berbatas unik tepat bila terdapat segmen Dirichlet atau Robin positif $\alpha\gt 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek baris tabel yang sesuai dengan tipe batas soal untuk memastikan ada tidaknya syarat kompatibilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: masalah dengan 4 sisi Neumann wajib lulus $\oint h\,ds=0$ dan menyertakan konstanta $+C$ pada jawaban akhir. Latihan: klasifikasikan masalah dengan 3 sisi terisolasi dan 1 sisi bersuhu $T_0$.</p>
  <h4>Batas Cakupan</h4><p>Domain tak-terbatas memerlukan tambahan syarat peluruhan di $\infty$.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 3, 4, dan 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan $+C$ pada jawaban akhir masalah Neumann murni.</p>
  </details>
  <details>
  <summary><h3>C. Matriks Laplace vs Poisson</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas perbedaan sifat homogen terhadap keberadaan sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penyesuaian metode ketika muncul suku sumber $-f(x,y)$ di ruas kanan.</p>
  <h4>Poin bahasan</h4><p>Prinsip maksimum; sifat nilai rata-rata; dekomposisi $u_p+u_h$; syarat kompatibilitas Neumann.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel perbandingan $\Delta u=0$ vs $\Delta u=-f$ menegaskan bahwa sumber mengubah sifat ekstremum dan fluks (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek ruas kanan PDP sebelum memakai sifat nilai rata-rata atau prinsip maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rata-rata 4 tetangga pada grid Poisson tidak lagi sama dengan $u_{i,j}$, melainkan ditambah suku $+h^2 f_{i,j}/4$. Latihan: turunkan stensil 5 titik untuk $\Delta u = -f$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sumber $f$ yang tidak bergantung pada $u$.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 2 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata keliling lingkaran untuk mencari suhu pusat silinder berarus listrik.</p>
  </details>
  <details>
  <summary><h3>D. Matriks interior vs eksterior polar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan suku radial yang dipertahankan pada $r\lt R$, $r\gt R$, dan $R_1\lt r\lt R_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyingkirkan suku radial tak-terbatas berdasarkan letak titik $r=0$ dan $r=\infty$.</p>
  <h4>Poin bahasan</h4><p>Interior ($0\in\Omega$): simpan $1, r^n$; Eksterior ($\infty\in\Omega$): simpan $1, r^{-n}$; Anulus: simpan semua ($1,\ln r, r^n, r^{-n}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan eliminasi radial: buang suku yang singular di $r=0$ untuk cakram dan suku yang tak terbatas di $r\to\infty$ untuk eksterior (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai apakah $r=0$ atau $r=\infty$ termuat dalam $\Omega$, lalu coret suku yang melanggar keterbatasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk masalah aliran potensial di luar silinder ($r\ge R$), hanya $1$ dan $r^{-n}$ yang terbatas sehingga tidak mungkin muncul suku $r^n$. Latihan: tentukan suku yang diizinkan untuk $1\le r\le 3$.</p>
  <h4>Batas Cakupan</h4><p>Khusus syarat keterbatasan di tak-hingga; kasus aliran seragam $Ur\cos\theta$ memiliki pertumbuhan linier terkendali.</p>
  <h4>Keterkaitan</h4><p>Merangkum Subbab 3.E, 7.B, dan 7.E.</p>
  <h4>Kesalahan umum</h4><p>Membuang $\ln r$ pada daerah anulus yang tidak memuat titik asal.</p>
  </details>
  <details>
  <summary><h3>E. Batas perbandingan dengan Buku 34, 36, dan 37</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan posisi Buku 35 secara tegas di dalam rumpun 08 Pengantar PDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan buku rujukan lanjutan bila suatu masalah melampaui batas Laplace stasioner sederhana.</p>
  <h4>Poin bahasan</h4><p>Transien panas/gelombang $\to$ Buku 34; deret eigen &amp; pemisahan variabel $\to$ Buku 36; <em>well-posedness</em> &amp; stabilitas umum $\to$ Buku 37.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta cakupan rumpun 08 memastikan tidak ada tumpang tindih antara Buku 34, 35, 36, dan 37 (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau kata kunci masalah (waktu, Laplace, pemisahan variabel, stabilitas) untuk menunjuk buku yang tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal <em>pendinginan pelat</em> (mengandung $u_t$) berada di persimpangan Buku 34 dan 36, bukan Buku 35. Latihan: petakan tiga masalah PDP berbeda ke Buku 34, 35, atau 37.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pemisah cakupan eksplisit rumpun 08.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri tabel rujukan sebelum Bab 13 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan masalah gelombang atau difusi waktu ke dalam persamaan Laplace.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum masalah lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kekeliruan teknis paling sering terjadi saat menyelesaikan persamaan Laplace dan Poisson.</p>
  <details>
  <summary><h3>A. Menggunakan $\sin\cdot\sin$ alih-alih $\sin\cdot\sinh$</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan paling klasik ketika menyalin pola solusi gelombang/panas ke Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kegagalan $\sin(\lambda x)\sin(\lambda y)$ melalui substitusi langsung ke $\Delta u=0$.</p>
  <h4>Poin bahasan</h4><p>Cek tanda turunan kedua: $-\lambda^2-\lambda^2=-2\lambda^2\ne 0$ vs $-\lambda^2+\lambda^2=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada persamaan Laplace, arah osilasi dan arah peluruhan/pertumbuhan harus memiliki tanda turunan kedua berlawanan (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu substitusi kandidat solusi produk ke $u_{xx}+u_{yy}$ sebelum memasang syarat batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\sin(\pi x)\sin(\pi y)$ memberi $\Delta u = -2\pi^2 u\ne 0$ (itu justru fungsi eigen Helmholtz, bukan Laplace!). Latihan: perbaiki pasangan tersebut bila $u(0,y)=u(1,y)=u(x,0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas persamaan Helmholtz $\Delta u + k^2 u = 0$.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan kembali Subbab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\sinh$ pada kedua arah sekaligus ($\sinh\cdot\sinh$) yang memberi $+2\lambda^2 u\ne 0$.</p>
  </details>
  <details>
  <summary><h3>B. Salah arah normal keluar $\partial u/\partial n$</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan tanda pada tepi kiri ($x=0$) dan tepi bawah ($y=0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis turunan arah normal keluar yang benar di keempat tepi persegi panjang dan batas lingkaran.</p>
  <h4>Poin bahasan</h4><p>Di $x=0$: $-u_x$; di $x=a$: $+u_x$; di $y=0$: $-u_y$; di $y=b$: $+u_y$; di $r=R$: $+u_r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normal keluar $\mathbf{n}$ selalu mengarah meninggalkan domain $\Omega$ menuju bagian luar (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar panah tegak lurus keluar dari setiap tepi sebelum melakukan perkalian titik $\nabla u\cdot\mathbf{n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada masalah Neumann persegi, jika tepi bawah $y=0$ menyerap fluks masuk, tanda $-u_y(x,0)\gt 0$ berarti $u_y(x,0)\lt 0$. Latihan: cek tanda $\partial u/\partial n$ di batas dalam $r=R_1$ dari anulus $R_1\le r\le R_2$.</p>
  <h4>Batas Cakupan</h4><p>Terutama krusial pada syarat kompatibilitas Neumann dan Robin.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda pada Bab 4, Bab 5, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis $+u_r$ di batas dalam anulus $r=R_1$ padahal normal keluar mengarah ke pusat ($-u_r$).</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan syarat kompatibilitas Neumann</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perhitungan sia-sia ketika soal Neumann tidak memiliki solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji $\oint h\,ds=0$ (Laplace) atau $-\iint f\,dA$ (Poisson) sebelum membangun solusi.</p>
  <h4>Poin bahasan</h4><p>Tes integral cepat; interpretasi fisik ketidakseimbangan energi; contoh gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji wajib sebelum mengerjakan masalah Neumann: jumlah integral normal seluruh batas harus tepat sama dengan nol untuk Laplace (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan integrasi batas sebagai langkah pertama (bukan langkah terakhir).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal $\Delta u=0$ pada cakram satuan dengan $u_r(1,\theta)=3+\cos\theta$ langsung gagal karena $\int_0^{2\pi}3\,d\theta=6\pi\ne 0$. Latihan: koreksi konstanta pada data tersebut agar kompatibel.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila ada sebagian sisi Dirichlet.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Subbab 4.B dan Subbab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menjawab $u(r,\theta)=r\cos\theta$ untuk data $u_r(1,\theta)=3+\cos\theta$ dan mengabaikan angka $3$.</p>
  </details>
  <details>
  <summary><h3>D. Membuang suku $\ln r$ atau $r^{-n}$ di daerah anulus</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kebiasaan dari soal cakram yang keliru dibawa ke domain berlubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan syarat keterbatasan di $r=0$ antara cakram padat ($0\in\Omega$) dan anulus ($0\notin\Omega$).</p>
  <h4>Poin bahasan</h4><p>Titik asal bukan anggota domain pada anulus; wajib menyimpan $A+B\ln r$ dan $C_n r^n + D_n r^{-n}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $\ln r$ dan $r^{-n}$ bersifat harmonik dan mulus sempurna pada setiap anulus $0\lt R_1\le r\le R_2$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $r=0$ ada di dalam domain sebelum mencoret suku singular di titik asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuang $\ln r$ pada masalah $u(1)=100, u(2)=0$ menyisakan $u=C$ konstan yang mustahil memenuhi dua nilai berbeda. Latihan: cek jumlah konstanta bebas bila ada dua jari-jari batas.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain polar 2D.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 7.D–7.E.</p>
  <h4>Kesalahan umum</h4><p>Menyalin solusi cakram ke masalah anulus tanpa meninjau domain.</p>
  </details>
  <details>
  <summary><h3>E. Menerapkan nilai rata-rata di titik tak-simetris</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penyalahgunaan rumus pusat $\frac{1}{4}\sum\bar{g}_i$ pada persegi panjang atau titik luar pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan rumus rata-rata keliling/tepi berlaku eksak dan kapan hanya menjadi taksiran kasar.</p>
  <h4>Poin bahasan</h4><p>Sifat rata-rata eksak hanya untuk pusat lingkaran atau pusat bujur sangkar; meleset pada $a\ne b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat nilai rata-rata menuntut jarak yang sama dari titik evaluasi ke seluruh kontur integrasi (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dulu rasio aspek $a/b$ dan koordinat titik evaluasi sebelum memakai rata-rata sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada persegi panjang sangat memanjang $[0,10]\times[0,1]$ dengan tepi atas $100$ dan tiga sisi lain $0$, suhu pusat jauh lebih dekat ke $50\,^\circ\text{C}$ (pengaruh sisi panjang atas-bawah) dibanding $25\,^\circ\text{C}$. Latihan: tafsirkan mengapa $u(0{,}5;0{,}5)$ pada $[0,1]^2$ tetap eksak $25\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pada grid diskret, stensil 5 titik tetap sah sebagai aproksimasi.</p>
  <h4>Keterkaitan</h4><p>Melindungi akurasi taksiran cepat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan empat nilai sudut persegi untuk menaksir suhu titik tengah pelat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Dirichlet persegi</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi lima rangkaian latihan terarah untuk masalah Dirichlet pada pelat persegi dan persegi panjang.</p>
  <details>
  <summary><h3>A. Satu sisi aktif sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencocokan langsung satu mode $\sin(\pi x/a)$ tanpa integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $\Delta u=0$ pada $[0,a]\times[0,b]$ untuk satu sisi berbentuk sinus murni.</p>
  <h4>Poin bahasan</h4><p>Substitusi bentuk produk; pembagian faktor $\sinh(m\pi b/a)$; evaluasi numerik di titik tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode tunggal: $u(x,y)=A\frac{\sinh(m\pi y/a)}{\sinh(m\pi b/a)}\sin\!\left(\frac{m\pi x}{a}\right)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi $m$ dari argumen sinus pada batas, bentuk solusi, lalu substitusi koordinat evaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $[0,2]\times[0,1]$ dengan $u(x,1)=10\sin(\pi x/2)$ dan 3 sisi nol, diperoleh $u(x,y)=10\frac{\sinh(\pi y/2)}{\sinh(\pi/2)}\sin(\pi x/2)$. Di $(1;0{,}5)$, $u\approx 3{,}7747$. Latihan: ulangi untuk $u(x,1)=8\sin(\pi x)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi Fourier penuh (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti penyebut $\sinh(m\pi b/a)$ dengan $\sinh(m\pi)$ ketika $a\ne b$.</p>
  </details>
  <details>
  <summary><h3>B. Satu sisi aktif suhu konstan $T_0$</h3></summary>
  <p><strong>Catatan:</strong> Melatih evaluasi jumlah parsial deret pada titik dalam pelat persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung aproksimasi dua dan tiga suku deret untuk $u(x,b)=T_0$ dan membandingkannya dengan nilai eksak pusat.</p>
  <h4>Poin bahasan</h4><p>Rumus $n=1,3,5$; rasio hiperbolik; tanda berganti $(-1)^k$ pada $x=a/2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret di pusat bujur sangkar ($x=y=a/2$): $u = \frac{4T_0}{\pi}\sum_{k=0}^\infty \frac{(-1)^k}{2k+1}\frac{\sinh((2k+1)\pi/2)}{\sinh((2k+1)\pi)}$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tiga suku pertama ($k=0,1,2$) lalu bandingkan galatnya terhadap $T_0/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pelat $a=b=2$ dengan $T_0=80$ yang dievaluasi di titik interior $(1;1{,}5)$ (bukan pusat), tiga suku ganjil pertama ($n=1,3,5$) memberi $46{,}1104 - 3{,}2181 + 0{,}4014 = 43{,}2937$ (selisih $+0{,}12\%$ terhadap nilai 50 suku $43{,}2423$). Latihan: verifikasi bahwa di pusat $(1;1)$ nilai eksaknya tepat $T_0/4 = 20{,}0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya evaluasi beberapa suku pertama; teori konvergensi deret milik Calculus Buku 34.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor tanda berganti $(-1)^k$ saat mengevaluasi $\sin((2k+1)\pi/2)$.</p>
  </details>
  <details>
  <summary><h3>C. Dua sisi berhadapan aktif</h3></summary>
  <p><strong>Catatan:</strong> Melatih superposisi dua sisi sejajar dengan mengombinasikan $\sinh(n\pi y/a)$ dan $\sinh(n\pi(b-y)/a)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah Dirichlet dengan tepi bawah dan atas sama-sama aktif.</p>
  <h4>Poin bahasan</h4><p>Pemecahan menjadi $u_1+u_2$; verifikasi batas di $y=0$ dan $y=b$; simetri saat data sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $u(x,0)=u(x,b)=f(x)$ dan $x=0,a$ nol, solusi bersifat simetris terhadap garis $y=b/2$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis masing-masing komponen, jumlahkan, dan uji langsung di $y=0$, $y=b$, serta garis tengah $y=b/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,0)=u(x,1)=10\sin(\pi x)$ pada $[0,1]^2$, jumlah dua suku menghasilkan $u(x,y)=10\frac{\cosh(\pi(y-0{,}5))}{\cosh(0{,}5\pi)}\sin(\pi x)$. Latihan: buktikan identitas $\sinh(\pi y)+\sinh(\pi(1-y))$ sebanding $\cosh(\pi(y-0{,}5))$.</p>
  <h4>Batas Cakupan</h4><p>Khusus pasangan sisi berhadapan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor pengali $2$ bila mengonversi $\sinh+\sinh$ ke $\cosh$.</p>
  </details>
  <details>
  <summary><h3>D. Empat sisi suhu konstan berbeda</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan cepat suhu pusat bujur sangkar dari empat nilai tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan solusi konseptual dan nilai eksak di pusat bujur sangkar dengan $u=T_1, T_2, T_3, T_4$ di tiap sisi.</p>
  <h4>Poin bahasan</h4><p>Superposisi 4 komponen; rumus pusat $(T_1+T_2+T_3+T_4)/4$; cek prinsip maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bujur sangkar dengan tepi konstan $T_1, T_2, T_3, T_4$, suhu pusat eksaknya adalah rata-rata aritmetik keempat tepi (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan prinsip superposisi (10.A), lalu periksa bahwa hasil berada di antara $\min T_i$ dan $\max T_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepi $0, 20, 60, 100$ menghasilkan suhu pusat $(0+20+60+100)/4=45\,^\circ\text{C}$. Latihan: hitung pendekatan stensil lima titik grid $3\times 3$ pada pelat yang sama.</p>
  <h4>Batas Cakupan</h4><p>Untuk nilai di luar pusat, diperlukan penjumlahan 4 deret komponen.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata di titik $(0{,}25;0{,}5)$ memakai pembagi sama besar.</p>
  </details>
  <details>
  <summary><h3>E. Pengangkat sudut bilinear</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan data sudut tak-nol dengan $v(x,y)=A+Bx+Cy+Dxy$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung polinomial harmonik bilinear yang cocok di keempat sudut persegi dan merumuskan masalah sisa.</p>
  <h4>Poin bahasan</h4><p>Penentuan $A, B, C, D$; verifikasi $\Delta v=0$; perumusan batas sisa $w=u-v$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $[0,a]\times[0,b]$, fungsi $v(x,y)=A+Bx+Cy+Dxy$ cocok di keempat sudut dan selalu memenuhi $\Delta v=0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $(0,0)\to A$, $(a,0)\to B$, $(0,b)\to C$, dan $(a,b)\to D$, lalu hitung $w=u-v$ pada keempat tepi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sudut $[0,1]^2$ bernilai $u(0,0)=5, u(1,0)=15, u(0,1)=25, u(1,1)=55$, maka $v(x,y)=5+10x+20y+20xy$. Latihan: cek nilai $v$ di keempat sudut dan nilai tengah $v(0{,}5;0{,}5)$.</p>
  <h4>Batas Cakupan</h4><p>Langkah lanjutan penyelesaian $w$ menggunakan deret Subbab 8.A.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung $D$ dengan melupakan pengurangan $A+Ba+Cb$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Neumann</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji penguasaan pemeriksaan kompatibilitas, pencarian solusi unik sampai konstanta, dan pemodelan batas campuran.</p>
  <details>
  <summary><h3>A. Uji kompatibilitas pada persegi dan cakram</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyaringan soal Neumann yang memiliki solusi vs tidak memiliki solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi integral keliling $\oint h\,ds$ pada beberapa variasi soal Neumann.</p>
  <h4>Poin bahasan</h4><p>Batas persegi 4 sisi; batas cakram polar; koreksi parameter agar kompatibel.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral keliling pada cakram $r=R$: $\int_0^{2\pi} u_r(R,\theta) R\,d\theta = 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanda normal luar di setiap sisi, jumlahkan integralnya, lalu periksa apakah hasilnya tepat nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $[0,1]^2$ dengan $u_x(0,y)=1, u_x(1,y)=3, u_y(x,0)=0, u_y(x,1)=c$, neraca fluks memberi $-1+3+0+c=0\Rightarrow c=-2$. Latihan: uji $u_r(2,\theta)=\cos(2\theta)+\sin\theta$ pada cakram $r\le 2$.</p>
  <h4>Batas Cakupan</h4><p>Khusus persamaan Laplace homogen; sumber Poisson dibahas pada Subbab 11.D.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor minus pada integral $u_x(0,y)$ dan $u_y(x,0)$.</p>
  </details>
  <details>
  <summary><h3>B. Solusi Neumann linier dan harmonik sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mencari solusi eksplisit berbentuk polinomial orde rendah pada persegi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan $u(x,y)=ax+by+c$ atau $a(x^2-y^2)+C$ yang memenuhi data turunan normal.</p>
  <h4>Poin bahasan</h4><p>Identifikasi turunan $u_x$ dan $u_y$; verifikasi semua 4 sisi; penulisan $+C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Neumann murni selalu ditulis dengan konstanta aditif bebas $+C$ kecuali ada syarat normalisasi tambahan (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan syarat $u_x$ dan $u_y$ secara kompatibel, lalu tambahkan konstanta $C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $[0,1]^2$ dengan $u_x(0,y)=-2, u_x(1,y)=2$ dan $u_y(x,0)=2, u_y(x,1)=-2$, fungsi $u(x,y)=2(x^2-x)-2(y^2-y)+C$ memenuhi $u_{xx}+u_{yy}=4-4=0$ dan semua syarat tepi. Latihan: tentukan $C$ agar $u(0,0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk polinomial derajat rendah.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 4.C–4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira tidak ada solusi kuadratik yang memenuhi batas Neumann pada persegi.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Neumann pada cakram</h3></summary>
  <p><strong>Catatan:</strong> Mencari koefisien polar $a_n, b_n$ dari data turunan radial $u_r(R,\theta)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah Neumann pada cakram $r\le R$ ketika $u_r(R,\theta)$ berupa kombinasi sinus/kosinus.</p>
  <h4>Poin bahasan</h4><p>Turunan radial $\frac{\partial}{\partial r}(r^n\cos n\theta)=nR^{n-1}\cos n\theta$; pembagian faktor $nR^{n-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Neumann cakram: $A_n = \frac{a_n}{n R^{n-1}}$ untuk $u_r(R,\theta)=\sum (a_n\cos n\theta+b_n\sin n\theta)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada suku konstan $a_0$, lalu bagi setiap koefisien mode dengan $nR^{n-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cakram $r\le 2$ dengan $u_r(2,\theta)=4\cos\theta+8\sin(2\theta)$, didapat $A_1=4/1=4$ dan $B_2=8/(2\cdot 2)=2$, sehingga $u(r,\theta)=4r\cos\theta+2r^2\sin(2\theta)+C$. Latihan: ulangi untuk $r\le 1$ dengan $u_r(1,\theta)=9\cos(3\theta)$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi Fourier data $u_r$ sembarang berada di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 4.D dan 7.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $n$ dan $R^{n-1}$ saat mengintegralkan terhadap $r$.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi nilai rata-rata nol</h3></summary>
  <p><strong>Catatan:</strong> Mengunci satu solusi unik dari keluarga Neumann $u+C$ dengan menetapkan syarat integral rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai konstanta $C$ agar $\iint_\Omega u\,dA = 0$ atau bernilai tertentu.</p>
  <h4>Poin bahasan</h4><p>Integrasi ganda pada persegi atau cakram; sifat rata-rata nol fungsi trigonometrik pada $[0,2\pi]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat normalisasi tunggal: $\frac{1}{|\Omega|}\iint_\Omega u\,dA = \bar{u}_0$ menentukan $C$ secara unik (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai rata-rata solusi tanpa $C$, lalu setel $C = \bar{u}_0 - \bar{u}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada cakram $r\le 2$, rata-rata $4r\cos\theta+2r^2\sin(2\theta)$ adalah $0$, sehingga untuk $\bar{u}_0=15$ langsung diperoleh $C=15$. Latihan: tentukan $C$ agar rata-rata $u(x,y)=3x+C$ pada $[0,2]\times[0,1]$ sama dengan $10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah bentuk isoterm maupun garis fluks.</p>
  <h4>Keterkaitan</h4><p>Menutup kebebasan konstanta Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $C$ dengan $\bar{u}_0$ padahal rata-rata suku tak-konstan tidak nol.</p>
  </details>
  <details>
  <summary><h3>E. Latihan masalah batas campuran</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pelat dengan dua sisi terisolasi dan dua sisi Dirichlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan solusi eksak berbasis kosinus untuk masalah campuran sederhana tanpa konstanta bebas.</p>
  <h4>Poin bahasan</h4><p>Basis $\cos(n\pi x/a)$; solusi linier untuk mode $n=0$; evaluasi suhu di tepi terisolasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $[0,a]\times[0,b]$ dengan $u_x(0,y)=u_x(a,y)=0$, $u(x,0)=0$, dan $u(x,b)=T_0+T_1\cos(\pi x/a)$, gunakan kombinasi mode $n=0$ dan $n=1$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan suku konstan ke $T_0 y/b$ dan suku kosinus ke $T_1\frac{\sinh(\pi y/a)}{\sinh(\pi b/a)}\cos(\pi x/a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $a=b=1$, $T_0=40$, $T_1=20$, diperoleh $u(x,y)=40y+20\frac{\sinh(\pi y)}{\sinh(\pi)}\cos(\pi x)$ tanpa konstanta bebas $C$. Latihan: verifikasi keempat syarat batas.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pengulangan teori penuh deret kosinus (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 5.A dan 6.E.</p>
  <h4>Kesalahan umum</h4><p>Tetap menambahkan $+C$ pada masalah campuran yang sudah memiliki sisi Dirichlet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita pendinginan batang logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan Laplace pada skenario rekayasa nyata sebaran suhu pelat logam tipis dalam keadaan mantap.</p>
  <details>
  <summary><h3>A. Pelat persegi dengan satu sisi pemanas</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan spesifikasi fisik pelat logam $1\,\text{m}\times 1\,\text{m}$ ke model Dirichlet standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun masalah nilai batas dan menentukan sebaran suhu interior pelat bertepi $100\,^\circ\text{C}$ di atas dan $0\,^\circ\text{C}$ di tiga sisi lainnya.</p>
  <h4>Poin bahasan</h4><p>Asumsi stasioner; isolasi permukaan atas-bawah; model $\Delta u=0$ pada $[0,1]^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model suhu pelat stasioner: $\Delta u=0$ pada $(0,a)\times(0,b)$ dengan tepi terpasang suhu konstan (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan ukuran pelat ke meter, tetapkan sistem sumbu sehingga pemanas berada di $y=b$, dan cek rentang prinsip maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu di seluruh interior pelat pasti berada pada $(0,100)\,^\circ\text{C}$ dan tepat di pusat $(0{,}5;0{,}5)$ bernilai $25\,^\circ\text{C}$. Latihan: berapa suhu pusat bila pemanas $100\,^\circ\text{C}$ dan tiga sisi dingin bersuhu $20\,^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Judul bab mengikuti nomenklatur arsip lama namun substansi berfokus pada sebaran suhu pelat stasioner (bukan transien Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 8 dan Bab 14 ke soal teknik nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter waktu $t$ dan difusivitas $\alpha$ untuk menghitung suhu keadaan mantap.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran suhu dasar ke suhu lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan soal cerita dengan suhu dingin bukan $0\,^\circ\text{C}$ (misal $20\,^\circ\text{C}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan transformasi $w = u - T_0$ agar tiga sisi menjadi nol.</p>
  <h4>Poin bahasan</h4><p>Invarian $\Delta(u-T_0)=\Delta u=0$; pengembalian suhu akhir $u=w+T_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran suhu konstan: $w(x,y) = u(x,y) - T_{\text{amb}}$ tetap memenuhi $\Delta w = 0$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan suhu dasar $T_{\text{amb}}$ dari seluruh syarat batas, selesaikan $w$, lalu tambahkan kembali $T_{\text{amb}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat bujur sangkar dengan tiga sisi $20\,^\circ\text{C}$ dan satu sisi $120\,^\circ\text{C}$ diubah ke $w$ (tiga sisi $0$, satu sisi $100$), memberi $w(0{,}5;0{,}5)=25$, sehingga $u(0{,}5;0{,}5)=45\,^\circ\text{C}$. Latihan: hitung suhu pusat untuk tiga sisi $25\,^\circ\text{C}$ dan satu sisi $105\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk $\Delta u=0$ homogen tanpa sumber.</p>
  <h4>Keterkaitan</h4><p>Mempercepat evaluasi soal cerita teknik.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan kembali $T_{\text{amb}}$ pada jawaban akhir.</p>
  </details>
  <details>
  <summary><h3>C. Pelat persegi dengan dua sisi berisolasi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan dinding penghubung panas dengan sisi samping terisolasi sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mereduksi masalah pelat dua sisi berisolasi menjadi profil linier 1D.</p>
  <h4>Poin bahasan</h4><p>Tepi kiri/kanan terisolasi ($u_x=0$); suhu atas $T_2$, bawah $T_1$; solusi $u(x,y)=T_1+(T_2-T_1)y/b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pelat dengan dua sisi sejajar terisolasi dan dua sisi lain bersuhu konstan, solusi 2D mereduksi ke profil linier 1D (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa profil linier memenuhi $\Delta u=0$ dan semua empat syarat batas, lalu gunakan keunikan untuk menyimpulkan itu satu-satunya solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sisi bawah $20\,^\circ\text{C}$, sisi atas $100\,^\circ\text{C}$, dan kedua sisi samping terisolasi pada pelat tinggi $0{,}4$ m, maka $u(x,y)=20+200y$ sehingga di tengah ($y=0{,}2$) suhu $60\,^\circ\text{C}$. Latihan: hitung fluks panas bila $k=50\,\text{W/(m\cdot K)}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada kebocoran panas di sisi isolasi maupun permukaan depan-belakang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 5 dan Subbab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan deret tak-hingga untuk masalah sederhana yang sudah eksak linier.</p>
  </details>
  <details>
  <summary><h3>D. Analisis fluks panas di dekat sudut lompat</h3></summary>
  <p><strong>Catatan:</strong> Mengamati peningkatan rapat fluks yang tajam di sekitar sudut pertemuan tepi panas dan tepi dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan fisik mengapa gradien suhu membesar dekat sudut $(0,b)$ dan $(a,b)$.</p>
  <h4>Poin bahasan</h4><p>Perubahan mendadak suhu $0\to 100$ pada jarak sangat kecil; konsentrasi garis fluks; batas idealisasi fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sudut lompat suhu Dirichlet, gradien $|\nabla u|$ membesar seperti $1/r$ menuju titik sudut (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bagaimana jarak antara dua isoterm menyempit tajam saat mendekati sudut batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sambungan fisik nyata, isolasi tipis atau gradien mulus selalu membatasi fluks agar tidak menjadi tak-hingga. Latihan: sebutkan dampak rekayasa dari lonjakan gradien termal pada sambungan pelat logam.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan tegangan termal struktural berada di bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan arti fisik fenomena Gibbs Subbab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluks panas tak-hingga di sudut benar-benar terjadi pada pelat nyata.</p>
  </details>
  <details>
  <summary><h3>E. Validasi keseimbangan panas pelat</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kebenaran simulasi atau perhitungan suhu dengan membandingkan panas masuk dan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum kekekalan $\oint \mathbf{q}\cdot\mathbf{n}\,ds = 0$ sebagai alat audit hasil perhitungan.</p>
  <h4>Poin bahasan</h4><p>Panas masuk lewat sisi pemanas harus persis sama dengan total panas keluar lewat tiga sisi dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit energi stasioner: total fluks keluar melalui seluruh sisi $\partial\Omega$ bernilai nol (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tanda fluks di tiap sisi, pastikan panas masuk bertanda negatif dan panas keluar positif, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat bujur sangkar 1 sisi panas, simetri menjamin $100\%$ panas dari sisi atas keluar melalui sisi kiri, kanan, dan bawah (lebih banyak keluar ke kiri dan kanan dibanding bawah karena jarak lebih dekat). Latihan: bandingkan secara kualitatif fraksi panas keluar lewat sisi kiri vs sisi bawah.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan konduktivitas $k$ konstan di seluruh pelat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat kompatibilitas (Bab 4.B) ke verifikasi rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ketiga sisi dingin pada pelat 1 sisi panas menerima laju panas keluar yang sama besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir nilai tengah pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan empat metode cepat untuk menaksir suhu atau potensial di pusat pelat: simetri, stensil 5 titik, pemotongan deret, dan prinsip maksimum.</p>
  <details>
  <summary><h3>A. Taksiran cepat dengan sifat simetri persegi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai tengah eksak bujur sangkar dalam hitungan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rata-rata keempat tepi $\frac{1}{4}\sum\bar{g}_i$ pada bujur sangkar dengan data tepi sebarang.</p>
  <h4>Poin bahasan</h4><p>Data tepi konstan dan tak-konstan; batas pemakaian khusus $a=b$; contoh langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata integral tepi bujur sangkar: $u(a/2,a/2)=\frac{1}{4a}\oint_{\partial\Omega} g(s)\,ds$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung integral setiap tepi, jumlahkan keempatnya, lalu bagi $4a$ (keliling total).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tepi atas $u(x,1)=100x$ (rata-rata $50$), tepi kanan $u(1,y)=60$, tepi bawah $0$, tepi kiri $0$, maka suhu pusat eksak $\frac{50+60+0+0}{4}=27{,}5\,^\circ\text{C}$. Latihan: hitung suhu pusat bila $u(x,1)=100\sin(\pi x)$ (rata-rata $200/\pi\approx 63{,}66$).</p>
  <h4>Batas Cakupan</h4><p>Tidak eksak pada persegi panjang non-bujur sangkar ($a\ne b$).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan Subbab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai $g(a/2)$ di tengah tepi alih-alih nilai rata-rata integral sepanjang tepi.</p>
  </details>
  <details>
  <summary><h3>B. Taksiran dengan stensil beda hingga kasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu pusat menggunakan grid $2\times 2$ dan $4\times 4$ secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketelitian stensil 5 titik grid kasar terhadap solusi eksak pada pelat persegi.</p>
  <h4>Poin bahasan</h4><p>Grid $h=a/2$ (1 titik interior); grid $h=a/4$ (9 titik interior); perbandingan galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada grid $h=a/2$, nilai titik tengah adalah $u_C = \frac{1}{4}(u_N + u_S + u_E + u_W)$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai 4 titik tengah sisi ke rumus rata-rata 4 tetangga dan bandingkan dengan nilai eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $u(x,1)=100\sin(\pi x)$ dan 3 sisi nol, nilai tengah sisi atas adalah $100$ sehingga stensil kasar memberi $25{,}0\,^\circ\text{C}$, sedangkan nilai eksak dari Subbab 6.C adalah $100\frac{\sinh(\pi/2)}{\sinh(\pi)}\approx 19{,}93\,^\circ\text{C}$ (galat cukup besar karena grid terlalu kasar). Latihan: jelaskan mengapa stensil memberi $25$ eksak saat tepi atas konstan $100$.</p>
  <h4>Batas Cakupan</h4><p>Grid halus memerlukan penyelesaian sistem linier berbantuan komputer.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka grid $2\times 2$ selalu memberikan galat di bawah $1\%$ untuk data batas melengkung.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan satu dan dua suku deret</h3></summary>
  <p><strong>Catatan:</strong> Menaksir suhu pusat persegi panjang ($a\ne b$) dengan hanya satu atau dua suku deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif pemotongan deret $n=1$ vs $n=1,3$ pada berbagai rasio aspek $b/a$.</p>
  <h4>Poin bahasan</h4><p>Dominasi suku pertama; faktor $e^{-n\pi b/(2a)}$; perbandingan $b/a=0{,}5; 1{,}0; 2{,}0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pemotongan mode ke-3 terhadap mode ke-1 di pusat persegi panjang berskala $\sim \frac{1}{3}e^{-\pi b/a}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung suku $n=1$ dan $n=3$, lalu ambil rasio $|u_3/u_1|$ untuk memutuskan apakah cukup satu suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk persegi panjang $a=1$, $b=2$ ($b/a=2$) dengan $T_0=120$ di pusat $(0{,}5;1{,}0)$, satu suku ($n=1$) memberi $6{,}59029$, sedangkan dua suku ($n=1,3$) memberi $6{,}59029 - 0{,}00411 = 6{,}58618$ (rasio $|u_3/u_1|\approx 0{,}062\%$). Latihan: bandingkan laju peluruhan tersebut dengan kasus rasio aspek $b/a=0{,}5$ dan $T_0=120$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada interior pelat; tidak dipakai di dekat tepi $y=b$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 8.A–8.B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa rasio aspek $b/a$ yang kecil ($b\ll a$) memperlambat konvergensi deret.</p>
  </details>
  <details>
  <summary><h3>D. Pembatasan dengan prinsip maksimum</h3></summary>
  <p><strong>Catatan:</strong> Memberikan rentang pasti $[u_{\min}, u_{\max}]$ sebelum melakukan perhitungan numerik apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan batas prinsip maksimum sebagai pemeriksa kewajaran semua taksiran pusat.</p>
  <h4>Poin bahasan</h4><p>Selalu $u_{\min}\le u_{\text{tengah}}\le u_{\max}$; deteksi cepat salah hitung tanda atau koefisien.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas pengaman universal: $\min_{\partial\Omega} g \le u(x_c,y_c) \le \max_{\partial\Omega} g$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap hasil perhitungan terhadap interval minimum-maksimum tepi sebelum melaporkan jawaban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat bersuhu tepi $0$ hingga $100$, taksiran pusat $102$ atau $-3$ pasti mengandung salah hitung. Latihan: cek batas pengaman untuk cakram dengan $u(1,\theta)=30+10\cos(3\theta)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk Laplace homogen tanpa sumber internal.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Subbab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan taksiran satu angka tanpa menguji kelayakannya terhadap batas prinsip maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Panduan pemilihan metode taksiran cepat</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur keputusan praktis memilih metode paling akurat dan cepat bagi tiap kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode terbaik (simetri, satu suku deret, stensil, atau nilai rata-rata polar) sesuai geometri soal.</p>
  <h4>Poin bahasan</h4><p>Bujur sangkar $\to$ simetri; Cakram (pusat) $\to$ rata-rata integral; Persegi panjang $\to$ 1–2 suku deret.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan metode menjamin akurasi tinggi dengan biaya hitung minimal (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa geometri domain terlebih dahulu, cek apakah ada sumber Poisson, lalu pilih metode terpendek yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencari potensial pusat cakram $r\le 5$ dengan $V(5,\theta)=12+7\sin(4\theta)$, langsung gunakan sifat rata-rata untuk mendapat $V(0)=12$ V dalam satu baris. Latihan: tentukan metode tercepat untuk $[0,1]\times[0,3]$ dengan $u(x,3)=50\sin(\pi x)$.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus termal sebelum beralih ke elektrostatik Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 2, 3, 6, 7, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan deret penuh untuk titik pusat cakram yang sebenarnya cukup dengan integral rata-rata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus potensial listrik pelat</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh teori persamaan Laplace dan Poisson pada pemodelan potensial elektrostatik pelat, cincin koaksial, dan penutup sintesis buku.</p>
  <details>
  <summary><h3>A. Perumusan potensial elektrostatik 2D</h3></summary>
  <p><strong>Catatan:</strong> Memetakan soal pelat penghantar atau ruang bebas muatan ke masalah Dirichlet $\Delta V=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model tegangan $V(x,y)$ pada pelat konduktif tipis dengan sisi elektroda tetap dan sisi terisolasi.</p>
  <h4>Poin bahasan</h4><p>Tegangan $V$ (volt); medan $\mathbf{E}=-\nabla V$ (V/m); syarat tepi elektroda (Dirichlet) dan tepi dielektrik udara (Neumann).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial elektrostatik bebas muatan memenuhi $\Delta V = 0$ dengan kerapatan arus $\mathbf{J}=-\sigma\nabla V$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan elektroda bertegangan tetap (Dirichlet), sisi tak-terhubung/terisolasi ($\partial V/\partial n=0$), lalu tetapkan domain $\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat persegi $[0,1]^2$ dengan elektroda kiri $V=0$ V, elektroda kanan $V=100$ V, dan atas-bawah terisolasi menghasilkan $V(x,y)=100x$ dan medan seragam $\mathbf{E}=(-100,0)$ V/m. Latihan: tuliskan model bila sisi atas dan bawah dibumikan ($V=0$ V).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek pinggiran medan listrik di luar tepi pelat.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 1.C dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menukar satuan potensial (V) dan kuat medan listrik (V/m).</p>
  </details>
  <details>
  <summary><h3>B. Potensial radial pada kabel/cincin koaksial</h3></summary>
  <p><strong>Catatan:</strong> Menghitung distribusi tegangan dan kuat medan di antara dua konduktor silinder sepusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan solusi radial logaritmik $V(r)$ untuk menghitung titik tegangan setengah dan medan maksimum.</p>
  <h4>Poin bahasan</h4><p>Jari-jari dalam $R_1$, luar $R_2$; tegangan $V(R_1)=120$ V, $V(R_2)=0$ V; puncak medan di permukaan dalam $r=R_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan listrik koaksial: $E_r(r) = -V'(r) = \frac{V_1 - V_2}{r\ln(R_2/R_1)}$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $V(r)$ (Bab 7.D), hitung $-V'(r)$, lalu cari lokasi $r$ di mana $|E_r|$ terbesar ($r=R_1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kabel koaksial $R_1=0{,}5$ cm, $R_2=2$ cm, $V_1=120$ V, $V_2=0$ V, tegangan setengah $60$ V terjadi tepat di rata-rata geometris $r=\sqrt{0{,}5\times 2}=1{,}0$ cm, sedangkan di titik tengah aritmetis $r=1{,}25$ cm diperoleh $V\approx 40{,}6843$ V. Latihan: hitung rasio kuat medan $|E_r|$ di $r=R_1$ terhadap $r=R_2$.</p>
  <h4>Batas Cakupan</h4><p>Medium isolasi dianggap homogen dan bebas muatan ruang.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung Subbab 7.D dan Subbab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira tegangan setengah $60$ V terletak di titik tengah aritmetis $r=1{,}25$ cm.</p>
  </details>
  <details>
  <summary><h3>C. Pelat persegi dengan satu elektroda aktif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung potensial titik tengah dan memetakan garis ekwipotensial pada pelat bujur sangkar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan solusi deret dan simetri untuk menaksir tegangan serta arah medan di pusat pelat.</p>
  <h4>Poin bahasan</h4><p>Tiga sisi dibumikan ($0$ V); satu sisi $V_0$; tegangan pusat $V_0/4$; arah medan menjauhi elektroda aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pelat persegi $[0,a]^2$ dengan elektroda atas $V_0$ dan tiga sisi dibumikan, $V(a/2,a/2)=V_0/4$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai pusat dengan simetri, sketsa garis ekwipotensial ($V=25, 50, 75$ V), lalu gambar garis medan tegak lurusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $V_0=100$ V, garis ekwipotensial $50$ V melengkung mendekati sisi atas, sedangkan garis ekwipotensial $25$ V melewati tepat titik pusat $(0{,}5;0{,}5)$. Latihan: tentukan arah vektor medan $\mathbf{E}$ tepat di titik pusat.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi presisi tinggi di dekat sudut elektroda memerlukan perlakuan khusus (Subbab 16.D).</p>
  <h4>Keterkaitan</h4><p>Memadukan Subbab 9.A–9.C dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis ekwipotensial sejajar dengan sisi-sisi samping yang dibumikan.</p>
  </details>
  <details>
  <summary><h3>D. Pemetaan garis ekwipotensial dan gradien medan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur verifikasi visual untuk memeriksa konsistensi peta kontur tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah suatu sketsa kontur potensial memenuhi seluruh sifat harmonik (ortogonal, tanpa loop, tanpa ekstremum interior).</p>
  <h4>Poin bahasan</h4><p>Syarat tegak lurus; tidak ada perpotongan (kecuali titik pelana); tidak ada pulau tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan aliran 2D terdiri atas dua keluarga kurva yang saling ortogonal di setiap titik bukan titik pelana (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga aturan visual: (1) sudut perpotongan $90^\circ$, (2) tidak ada kontur tertutup di dalam, (3) nilai menurun sepanjang arah panah medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sudut elektroda aktif $100$ V dan sisi $0$ V, garis medan memadat menunjukkan medan listrik lokal sangat kuat (risiko tembus dielektrik/percikan). Latihan: sebutkan ciri kontur potensial pada titik pelana.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek ruang 3D.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9 secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis medan memotong tegak lurus batas isolator dielektrik ($\partial V/\partial n=0$).</p>
  </details>
  <details>
  <summary><h3>E. Validasi batas model dan sintesis Buku 35</h3></summary>
  <p><strong>Catatan:</strong> Merangkum batas penerapan persamaan Laplace dan mengarahkan pembaca ke Buku 36 dan Buku 37.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan asumsi bebas muatan, isotropik, dan stasioner gagal serta memetakan kelanjutan studi PDP.</p>
  <h4>Poin bahasan</h4><p>Kegagalan akibat muatan ruang (Poisson Bab 11), variasi waktu (Buku 34), deret eigen penuh (Buku 36), dan <em>well-posedness</em> umum (Buku 37).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi model lapangan memerlukan pengecekan dimensi, asumsi batas, dan prinsip fisika dasar sebelum mengambil keputusan desain (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan checklist akhir: tipe PDP, geometri, syarat batas, kompatibilitas, uji batas prinsip maksimum, dan batas validitas model 2D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila terdapat muatan ruang seragam di dalam dielektrik, ganti $\Delta V=0$ dengan Poisson $\Delta V=-\rho/\varepsilon_0$ (Bab 11); bila medan berubah cepat terhadap waktu, perlukan persamaan gelombang elektromagnetik (Buku 34 lanjutan). Latihan: susun ringkasan perbedaan utama antara Buku 34 dan Buku 35.</p>
  <h4>Batas Cakupan</h4><p>Menjadi subbab penutup resmi Buku 35.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh Bab 1–18 menjadi satu pemahaman terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil 2D bebas muatan tetap akurat saat terdapat arus tinggi atau medan frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>F. Glosarium ringkas dan daftar periksa akhir</h3></summary>
  <p><strong>Catatan:</strong> Merangkum istilah kunci medan potensial dan daftar periksa sebelum masuk tahap penulisan naskah buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan cepat istilah harmonik, Dirichlet, Neumann, Poisson, dan kompatibilitas bagi pembaca maupun penyunting.</p>
  <h4>Poin bahasan</h4><p>Harmonik, isoterm, ekwipotensial, normal keluar, kompatibilitas fluks, stensil lima titik, prinsip maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi harmonik memenuhi $\Delta u=0$ dan sifat nilai rata-rata di seluruh domain $\Omega$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 5 butir (tipe PDP, domain, syarat batas, uji kompatibilitas, uji batas prinsip maksimum) saat memverifikasi soal lapangan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada soal anulus $1\le r\le 4$ cm dengan $V(1)=60$ V, $V(4)=0$ V, kelima butir daftar periksa terverifikasi seluruhnya dan hasil $V(2)=30{,}0$ V berada tepat di dalam $(0,60)$ V. Latihan: susun glosarium lima istilah sendiri untuk membedakan masalah Dirichlet dan Neumann.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 18 bab Buku 35 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menyintesis keseluruhan Buku 35 sebelum berlanjut ke Buku 36.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji satuan dan batas prinsip maksimum pada tahap verifikasi akhir.</p>
  </details>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (11th ed.). Wiley.</li>
  <li>Evans, L. C. (2010). <em>Partial Differential Equations</em> (2nd ed.). American Mathematical Society.</li>
  <li>Farlow, S. J. (1993). <em>Partial Differential Equations for Scientists and Engineers</em>. Dover Publications.</li>
  <li>Haberman, R. (2013). <em>Applied Partial Differential Equations with Fourier Series and Boundary Value Problems</em> (5th ed.). Pearson.</li>
  <li>Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (2nd ed.). Wiley.</li>
</ul>
