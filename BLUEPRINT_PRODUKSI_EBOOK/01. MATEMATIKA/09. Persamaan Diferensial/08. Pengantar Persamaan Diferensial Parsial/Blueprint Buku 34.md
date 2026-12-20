<h1>Persamaan Panas dan Gelombang: Solusi Awal dan Batas</h1>

<h2>Daftar Bab Buku 34</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas persamaan panas satu dimensi ($u_t = \alpha u_{xx}$) dan persamaan gelombang satu dimensi ($u_{tt} = c^2 u_{xx}$) — model fisis difusi dan dawai teregang, solusi keadaan mantap, solusi fundamental Gaussian, rumus d'Alembert, tafsiran gelombang berjalan, pantulan batas setengah-tak-hingga, perbandingan sifat parabolik versus hiperbolik, serta kajian kasus pendinginan batang logam dan getaran dawai gitar. Teori umum deret Fourier menjadi milik cabang Calculus Buku 34, persamaan Laplace serta teori potensial menjadi milik Buku 35, dan pemisahan variabel penuh untuk deret eigen menjadi milik Buku 36.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi fisis difusi kalor, hukum Fourier, dan persamaan kekekalan energi sebagai pijakan menuju persamaan panas satu dimensi.</p>
  <details>
  <summary><h3>A. Pelepasan panas sepanjang batang</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana suhu rata-rata dan gradien suhu mendorong aliran kalor pada batang tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan arah dan mekanisme perpindahan kalor transien pada batang satu dimensi yang terisolasi di sisi samping.</p>
  <h4>Poin bahasan</h4><p>Konduksi termal mikroskopis; arah aliran dari suhu tinggi ke suhu rendah; isolasi permukaan lateral agar aliran dominan satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu $u(x,t)$ ($^\circ\text{C}$ atau K) pada posisi $x$ (m) dan waktu $t$ (s), serta rapat energi termal $e(x,t)$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip keseimbangan: laju perubahan energi dalam elemen $[x,x+\Delta x]$ sama dengan fluks masuk dikurangi fluks keluar ditambah sumber internal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang 1 m bersuhu awal $100\,^\circ\text{C}$ di ujung kiri dan $0\,^\circ\text{C}$ di ujung kanan mengalami aliran kalor ke arah $x$ positif. Latihan: tentukan tanda $\partial u/\partial x$ dan arah aliran kalor pada suhu $u(x,0)=50-40x$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mekanisme konduksi 1D tanpa konveksi atau radiasi permukaan.</p>
  <h4>Keterkaitan</h4><p>Mengawali seluruh Bab 1 dan menjadi dasar hukum Fourier pada Subbab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu langsung berubah seragam tanpa memerlukan gradien spasial.</p>
  </details>
  <details>
  <summary><h3>B. Hukum konduksi Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rapat fluks kalor secara linier dengan gradien suhu spasial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus fluks kalor 1D dari hukum empiris Fourier beserta makna tanda negatif.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal $k$; proporsionalitas fluks terhadap $-u_x$; satuan SI fluks kalor ($\text{W/m}^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks kalor $q(x,t) = -k u_x(x,t)$ dengan konduktivitas termal $k \gt  0$ dalam $\text{W/(m\cdot K)}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung gradien $u_x$; (2) kalikan dengan $-k$; (3) periksa tanda fisik agar kalor mengalir menuruni gradien suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $k = 400\,\text{W/(m\cdot K)}$ (tembaga) dan $u_x = -20\,\text{K/m}$, fluks $q = -(400)(-20) = 8000\,\text{W/m}^2$. Latihan: hitung $q$ jika $u(x)=25+10x^2$ di $x=0{,}5$ m dengan $k=200\,\text{W/(m\cdot K)}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi medium isotropik, homogen, dan $k$ konstan terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Memakai gagasan gradien dari Subbab 1.A dan dipakai untuk membentuk PDP pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif sehingga kalor tampak mengalir dari dingin ke panas.</p>
  </details>
  <details>
  <summary><h3>C. Kekekalan energi pada elemen tipis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung neraca kalor pada potongan batang berpanjang $\Delta x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan integral dan diferensial kekekalan energi termal pada segmen batang $[x_1,x_2]$.</p>
  <h4>Poin bahasan</h4><p>Kapasitas kalor jenis $c_p$; massa jenis $\rho$; luas penampang $A$; energi total $E = \int_{x_1}^{x_2} c_p \rho A u\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Neraca energi $\frac{d}{dt}\int_{x_1}^{x_2} c_p \rho A u\,dx = A[q(x_1,t)-q(x_2,t)] + \int_{x_1}^{x_2} Q(x,t)A\,dx$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan Teorema Dasar Kalkulus pada $q(x_1,t)-q(x_2,t) = -\int_{x_1}^{x_2} q_x\,dx$, lalu satukan integral dan ambil sembarang $[x_1,x_2]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $Q=0$ dan $q$ konstan sepanjang batang, maka $q_x=0$ sehingga $u_t=0$. Latihan: nyatakan laju perubahan suhu rata-rata pada $[0,1]$ bila $q(0,t)=100$ dan $q(1,t)=40\,\text{W/m}^2$ dengan $c_p\rho=3\times 10^6\,\text{J/(m}^3\text{K)}$.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan sumber kalor bergantung suhu $u$ atau perubahan fasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum Fourier (1.B) ke penurunan eksplisit $u_t=\alpha u_{xx}$ (2.A).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan $q(x_1,t)-q(x_2,t)$ sehingga menghasilkan difusivitas negatif.</p>
  </details>
  <details>
  <summary><h3>D. Difusivitas termal dan skala waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi parameter gabungan $\alpha = k/(c_p\rho)$ sebagai pengatur kecepatan perataan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung difusivitas termal $\alpha$ dan membandingkan kecepatan difusi antarbahan.</p>
  <h4>Poin bahasan</h4><p>Makna fisis $\alpha = k/(c_p\rho)$; analisis dimensi $[\alpha]=L^2 T^{-1}$; perbandingan tembaga, aluminium, dan baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Difusivitas termal $\alpha = \frac{k}{c_p\rho} \gt  0$ dalam satuan $\text{m}^2/\text{s}$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh sifat termal ke SI, hitung $\alpha$, lalu bandingkan rasio $L^2/\alpha$ sebagai skala waktu karakteristik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tembaga ($\alpha\approx 1{,}11\times 10^{-4}\,\text{m}^2/\text{s}$) meratakan suhu sekitar $9{,}25$ kali lebih cepat daripada baja karbon ($\alpha\approx 1{,}20\times 10^{-5}\,\text{m}^2/\text{s}$). Latihan: hitung rasio skala waktu aluminium ($9{,}70\times 10^{-5}$) terhadap tembaga.</p>
  <h4>Batas Cakupan</h4><p>Parameter material diperlakukan konstan dan bebas suhu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan nilai numerik pada Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan konduktivitas termal $k$ dengan difusivitas termal $\alpha$ tanpa membagi $c_p\rho$.</p>
  </details>
  <details>
  <summary><h3>E. Domain tak-hingga versus berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membedakan model batang sangat panjang terhadap batang dengan batas fisik di $x=0$ dan $x=L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih domain spasial yang sesuai untuk model perpindahan panas berdasarkan rasio skala waktu dan panjang.</p>
  <h4>Poin bahasan</h4><p>Domain $\mathbb{R}$, setengah garis $[0,\infty)$, dan selang berhingga $[0,L]$; syarat peluruhan di tak-hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain spasial $\Omega$: $(-\infty,\infty)$ untuk masalah Cauchy murni, $[0,\infty)$ untuk setengah-tak-hingga, dan $[0,L]$ untuk masalah batas (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang difusi $\sqrt{4\alpha t}$ terhadap panjang batang $L$: bila $\sqrt{4\alpha t}\ll L$, model tak-hingga memadai untuk waktu singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja ($\alpha=1{,}2\times 10^{-5}\,\text{m}^2/\text{s}$) dan $t=10$ s, $\sqrt{4\alpha t}\approx 0{,}022$ m sehingga batang $L=1$ m berlaku setengah-tak-hingga. Latihan: cek untuk tembaga pada $t=100$ s.</p>
  <h4>Batas Cakupan</h4><p>Model batas berhingga penuh dengan deret Fourier dibahas pada Buku 36.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pilihan antara kernel Gaussian (Bab 2–4) dan batang berhingga (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus setengah-tak-hingga saat gelombang panas sudah mencapai ujung $x=L$.</p>
  </details>
  <details>
  <summary><h3>F. Peta cakupan dan prasyarat kalkulus</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas buku ini terhadap rumpun kalkulus, Buku 35, dan Buku 36.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi alat diferensial parsial dan prasyarat kalkulus yang dibutuhkan sebelum memasuki Bab 2.</p>
  <h4>Poin bahasan</h4><p>Turunan parsial orde dua; integral Gaussian; batas cakupan dengan Buku 35 (Laplace) dan Buku 36 (pemisahan variabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi indeks $u_t = \partial u/\partial t$ dan $u_{xx} = \partial^2 u/\partial x^2$ serta ruang fungsi $C^{2,1}$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembaca menguasai aturan rantai dua peubah, integrasi parsial, dan integral $\int_{-\infty}^\infty e^{-y^2}\,dy = \sqrt{\pi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa apakah $u(x,t)=e^{-\alpha t}\sin x$ memenuhi $u_t=\alpha u_{xx}$: diperoleh $u_t = -\alpha e^{-\alpha t}\sin x$ dan $\alpha u_{xx} = -\alpha e^{-\alpha t}\sin x$, sehingga kedua ruas sama identik. Latihan: uji $u(x,t)=x^2+2\alpha t$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema konvergensi deret Fourier (milik Calculus Buku 34) maupun persamaan Laplace 2D (milik Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung resmi antara pengantar fisis Bab 1 dan formulasi matematis Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap persamaan turunan parsial linier memiliki perilaku seperti persamaan panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan panas satu dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan PDP panas kanonik, memverifikasi solusi elementer, dan memperkenalkan kernel Gaussian sebagai solusi fundamental.</p>
  <details>
  <summary><h3>A. Penurunan persamaan panas standar</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hukum Fourier dan neraca energi menjadi satu PDP parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $u_t = \alpha u_{xx}$ dari keseimbangan fluks dan memeriksa asumsi homogenitasnya.</p>
  <h4>Poin bahasan</h4><p>Substitusi $q=-ku_x$ ke $c_p\rho u_t = -q_x + Q$; kasus homogen $Q=0$; klasifikasi sebagai PDP linier orde dua bertipe parabolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan panas homogen 1D: $u_t = \alpha u_{xx}$ dengan $\alpha \gt  0$ dan $Q = 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $c_p\rho A\Delta x\,u_t \approx A[q(x,t)-q(x+\Delta x,t)]$, bagi dengan $A\Delta x$, ambil limit $\Delta x\to 0$, lalu substitusi $q=-ku_x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika terdapat sumber kalor seragam $Q_0$, diperoleh $u_t = \alpha u_{xx} + Q_0/(c_p\rho)$. Latihan: turunkan PDP ketika $k=k(x)$ bervariasi terhadap posisi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kasus $\alpha$ konstan dan satu dimensi ruang.</p>
  <h4>Keterkaitan</h4><p>Langsung menggunakan Subbab 1.B–1.C dan menyiapkan verifikasi solusi di 2.B–2.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\alpha u_{xx} = (\alpha u_x)_x$ untuk $k(x)$ tak-konstan.</p>
  </details>
  <details>
  <summary><h3>B. Dimensi, satuan, dan bentuk tak-berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan variabel ruang dan waktu untuk menyederhanakan parameter $\alpha$ dan $L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan panas berdimensi menjadi bentuk kanonik $\tilde{u}_{\tau} = \tilde{u}_{\xi\xi}$.</p>
  <h4>Poin bahasan</h4><p>Variabel $\xi = x/L$ dan $\tau = \alpha t / L^2$ (bilangan Fourier); penskalaan suhu $\tilde{u}=(u-u_0)/(u_1-u_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Fourier $\text{Fo} = \alpha t / L^2$ sebagai waktu tak-berdimensi (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan rantai $\partial_t = (\alpha/L^2)\partial_\tau$ dan $\partial_{xx} = (1/L^2)\partial_{\xi\xi}$, lalu bagi kedua ruas dengan $\alpha/L^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk batang $L=0{,}5$ m dan $\alpha=10^{-4}\,\text{m}^2/\text{s}$, waktu $t=250$ s setara dengan $\text{Fo}=0{,}10$. Latihan: hitung $\text{Fo}$ untuk $L=2$ m, $\alpha=5\times 10^{-5}\,\text{m}^2/\text{s}$, $t=800$ s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bilangan Biot untuk batas konveksi kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perbandingan antarlogam pada Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $L$ pangkat satu pada definisi $\text{Fo}$ alih-alih $L^2$.</p>
  </details>
  <details>
  <summary><h3>C. Masalah nilai awal dan syarat batas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan data tambahan yang membuat persamaan panas terdefinisi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah awal-batas (IBVP) yang lengkap dengan tipe syarat batas Dirichlet, Neumann, dan Robin.</p>
  <h4>Poin bahasan</h4><p>Data awal $u(x,0)=\phi(x)$; syarat batas Dirichlet $u=T$, Neumann $u_x=g$, Robin $u_x+hu=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas: $u_t=\alpha u_{xx}$ pada $(0,L)\times(0,T)$, $u(x,0)=\phi(x)$, dan syarat batas pada $x=0,L$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jumlah syarat: satu syarat awal (orde satu dalam $t$) dan dua syarat batas (orde dua dalam $x$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang berujung terisolasi memiliki $u_x(0,t)=0$ dan $u_x(L,t)=0$. Latihan: klasifikasikan masalah dengan $u(0,t)=0$ dan $u_x(L,t)+2u(L,t)=0$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap keunikan energi untuk domain umum dibahas pada buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi pada Tabel Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memberikan dua syarat awal $u(x,0)$ dan $u_t(x,0)$ seperti pada persamaan gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Solusi khusus eksponensial dan polinomial</h3></summary>
  <p><strong>Catatan:</strong> Mengenali keluarga solusi sederhana untuk menguji pemahaman operator panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memverifikasi solusi eksponensial-trigonometrik serta polinomial kalor.</p>
  <h4>Poin bahasan</h4><p>Solusi $e^{-\alpha k^2 t}\sin(kx)$; polinomial kalor $1, x, x^2+2\alpha t, x^3+6\alpha xt$; prinsip superposisi linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi linier: jika $u_1, u_2$ solusi homogen maka $c_1 u_1 + c_2 u_2$ juga solusi (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan bentuk coba ke $u_t - \alpha u_{xx}$ dan cocokkan koefisien tiap suku agar hasilnya nol identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,t)=x^2+2\alpha t$, $u_t=2\alpha$ dan $u_{xx}=2$, sehingga $u_t-\alpha u_{xx}=0$. Latihan: tentukan konstanta $a$ agar $u(x,t)=x^4 + a\alpha x^2 t + 12\alpha^2 t^2$ menjadi solusi.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan kombinasi hingga, bukan deret tak-hingga penuh (Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara kerja verifikasi solusi sebelum kernel Gaussian (2.E).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\alpha k t$ alih-alih $\alpha k^2 t$ di pangkat eksponen.</p>
  </details>
  <details>
  <summary><h3>E. Kernel Gaussian sebagai solusi fundamental</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan solusi fundamental $G(x,t)$ yang melambangkan difusi pulsa kalor satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi sifat dasar kernel Gaussian: memenuhi PDP panas, positif ketat, dan integral total bernilai satu.</p>
  <h4>Poin bahasan</h4><p>Rumus $G(x,t)=\frac{1}{\sqrt{4\pi\alpha t}}e^{-x^2/(4\alpha t)}$; normalisasi luas $=1$; perilaku saat $t\to 0^+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kernel panas (Gaussian): $G(x,t) = \frac{1}{\sqrt{4\pi\alpha t}}\exp\!\left(-\frac{x^2}{4\alpha t}\right)$ untuk $t\gt 0$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $G$ terhadap $t$ dan dua kali terhadap $x$, lalu buktikan $\int_{-\infty}^\infty G(x,t)\,dx=1$ via substitusi $y=x/\sqrt{4\alpha t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\alpha=1$, $G(0,1)=\frac{1}{\sqrt{4\pi}}\approx 0{,}282095$, $G(1,1)\approx 0{,}219696$, dan $G(0,4)\approx 0{,}141047$. Latihan: hitung $G(2,1)$ dan $G(2,4)$ untuk $\alpha=1$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $t\gt 0$ pada garis real penuh $\mathbb{R}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan inti formula konvolusi pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengevaluasi $G(x,0)$ secara aljabar biasa sehingga terjadi pembagian dengan nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Solusi keadaan mantap persamaan panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji profil suhu batas ketika $u_t = 0$ untuk berbagai jenis syarat batas dan sumber panas konstan.</p>
  <details>
  <summary><h3>A. Makna fisis keadaan mantap</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas $t\to\infty$ dengan hilangnya turunan waktu $u_t=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan diferensial biasa keadaan mantap dari PDP panas dan menafsirkan keseimbangan fluksnya.</p>
  <h4>Poin bahasan</h4><p>Asumsi $u(x,t)\to v(x)$ saat $t\to\infty$; reduksi ke $v''(x)=0$; fluks konstan sepanjang batang.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan mantap $v(x)$ memenuhi $\alpha v''(x) + \frac{Q(x)}{c_p\rho} = 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setel $u_t=0$ dalam PDP, integralkan dua kali terhadap $x$, lalu terapkan dua syarat batas untuk mencari $c_1, c_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa sumber ($Q=0$), $v(x)=c_1 x + c_2$ sehingga fluks $q=-kc_1$ seragam di setiap titik. Latihan: tafsirkan tanda $c_1$ jika suhu ujung kanan lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila syarat batas tidak bergantung waktu.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemisahan $u(x,t)=v(x)+w(x,t)$ pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan mantap berarti fluks kalor nol, padahal hanya laju perubahan suhu yang nol.</p>
  </details>
  <details>
  <summary><h3>B. Profil linier pada batas Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Mencari distribusi suhu mantap ketika kedua ujung dijaga pada suhu tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung profil linier $v(x)$ dan fluks kalor mantap untuk suhu ujung $T_1$ dan $T_2$.</p>
  <h4>Poin bahasan</h4><p>Syarat $v(0)=T_1$, $v(L)=T_2$; rumus $v(x)=T_1+(T_2-T_1)x/L$; laju aliran kalor total.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil Dirichlet mantap: $v(x) = T_1 + \frac{T_2 - T_1}{L}x$ dengan fluks $q = -k\frac{T_2-T_1}{L}$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $x=0$ dan $x=L$ ke $c_1x+c_2$, selesaikan sistem linier, lalu hitung $q=-kv'(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang $L=0{,}5$ m dengan $T_1=100\,^\circ\text{C}$, $T_2=20\,^\circ\text{C}$ memiliki $v(x)=100-160x$ sehingga $v(0{,}25)=60\,^\circ\text{C}$. Latihan: hitung fluks untuk $k=50\,\text{W/(m\cdot K)}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada batang homogen berpenampang konstan tanpa sumber internal.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang untuk homogenisasi syarat batas pada Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata $(T_1+T_2)/2$ tanpa memperhatikan posisi $x$.</p>
  </details>
  <details>
  <summary><h3>C. Batas Neumann dan syarat kompatibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menelaah keunikan solusi mantap saat fluks kalor ditetapkan di kedua ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan syarat keberadaan solusi mantap pada batas Neumann murni serta cara menetapkan konstanta bebasnya.</p>
  <h4>Poin bahasan</h4><p>Syarat $v'(0)=a$, $v'(L)=b$; keharusan $a=b$ bila $Q=0$; ketergantungan suhu rata-rata pada kondisi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kompatibilitas Neumann ($Q=0$): $v'(0)=v'(L)$; untuk batang terisolasi penuh $v(x)=\frac{1}{L}\int_0^L \phi(x)\,dx$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan $v''(x)=-Q(x)/k$ pada $[0,L]$; bila syarat integral terpenuhi, gunakan kekekalan energi total untuk menetapkan konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang $L=1$ m terisolasi dengan $\phi(x)=100x$ mendekati suhu seragam $v=50\,^\circ\text{C}$. Latihan: periksa apakah $v'(0)=2$, $v'(L)=5$ memiliki solusi mantap jika $Q=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas domain multidimensi (Buku 35).</p>
  <h4>Keterkaitan</h4><p>Mengingatkan pembaca akan kaitan antara syarat batas dan kekekalan energi.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menetapkan $v(x)=0$ untuk semua batang terisolasi tanpa menghitung rata-rata suhu awal.</p>
  </details>
  <details>
  <summary><h3>D. Batas Robin (konveksi ujung)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti suhu ujung tetap dengan hukum pendinginan Newton pada permukaan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dan menyelesaikan profil suhu mantap untuk syarat batas konveksi di satu atau dua ujung.</p>
  <h4>Poin bahasan</h4><p>Hukum pendinginan Newton $-kv'(L)=h(v(L)-T_\infty)$; resistansi termal seri $L/k + 1/h$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas Robin di $x=L$: $-kv'(L) = h(v(L)-T_\infty)$ dengan koefisien konveksi $h\gt 0$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $v(x)=c_1x+c_2$ ke syarat Dirichlet/Robin dan selesaikan untuk gradien $c_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $v(0)=100\,^\circ\text{C}$, $T_\infty=20\,^\circ\text{C}$, $L=1$ m, $k=10$, dan $h=10$, maka $c_1=-40$ sehingga $v(1)=60\,^\circ\text{C}$. Latihan: hitung $v(1)$ saat $h\to\infty$.</p>
  <h4>Batas Cakupan</h4><p>Nilai $h$ dianggap konstan sepanjang waktu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan syarat batas pada Tabel Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada $-kv'(L)=h(v(L)-T_\infty)$ saat menulis syarat di ujung kiri $x=0$.</p>
  </details>
  <details>
  <summary><h3>E. Batang dengan sumber kalor konstan</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan pembangkitan kalor seragam $Q_0$ seperti pada kawat berarus listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan profil parabolik keadaan mantap dan menentukan lokasi suhu maksimum di dalam batang.</p>
  <h4>Poin bahasan</h4><p>PDB $v''(x) = -Q_0/k$; solusi kuadratik; titik puncak suhu interior bila $Q_0\gt 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil mantap bersumber konstan: $v(x) = -\frac{Q_0}{2k}x^2 + c_1 x + c_2$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan dua kali, terapkan syarat batas ujung, lalu cari $v'(x^*)=0$ untuk suhu maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $v(0)=v(L)=0$ dan $Q_0/k=8\,\text{K/m}^2$, $L=1$ m, diperoleh $v(x)=4x(1-x)$ dengan maksimum $1\,^\circ\text{C}$ di $x=0{,}5$ m. Latihan: cari lokasi suhu puncak bila $v(0)=0, v(1)=2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk $Q_0$ konstan terhadap $x$, $t$, dan $u$.</p>
  <h4>Keterkaitan</h4><p>Menjadi variasi latihan utama pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan prinsip maksimum tanpa suku sumber sehingga menyangka maksimum selalu di batas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengaruh syarat awal pada panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus konvolusi Cauchy dan sifat kualitatif solusi panas: penghalusan, prinsip maksimum, dan ireversibilitas.</p>
  <details>
  <summary><h3>A. Solusi konvolusi pada garis real</h3></summary>
  <p><strong>Catatan:</strong> Menyusun solusi masalah nilai awal murni sebagai rata-rata terbobot dari data awal $\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan dan mengevaluasi rumus konvolusi Poisson untuk $u_t=\alpha u_{xx}$ pada $\mathbb{R}$.</p>
  <h4>Poin bahasan</h4><p>Rumus $u(x,t)=\int_{-\infty}^\infty G(x-y,t)\phi(y)\,dy$; arti fisis superposisi sumber titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Cauchy: $u(x,t) = \frac{1}{\sqrt{4\pi\alpha t}}\int_{-\infty}^\infty e^{-(x-y)^2/(4\alpha t)}\phi(y)\,dy$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi $\phi(y)$, substitusi variabel $z=(y-x)/\sqrt{4\alpha t}$, dan nyatakan hasil dalam fungsi galat $\operatorname{erf}$ bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\phi(x)=1$ pada $[-a,a]$ dan $0$ di luar itu, $u(x,t)=\frac{1}{2}\left[\operatorname{erf}\!\left(\frac{a-x}{\sqrt{4\alpha t}}\right)+\operatorname{erf}\!\left(\frac{a+x}{\sqrt{4\alpha t}}\right)\right]$. Latihan: hitung $u(0,t)$ saat $a=\sqrt{4\alpha t}$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan pertumbuhan $\phi$ yang terkendali agar integral konvergen.</p>
  <h4>Keterkaitan</h4><p>Menggunakan kernel Gaussian $G(x,t)$ dari Subbab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa menukar peubah integrasi $x$ menjadi $y$ di dalam $\phi(y)$.</p>
  </details>
  <details>
  <summary><h3>B. Penghalusan seketika (smoothing effect)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa data awal tak-kontinu pun langsung menjadi halus untuk setiap $t\gt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketidakkontinuan lompat pada $\phi(x)$ lenyap seketika begitu $t\gt 0$.</p>
  <h4>Poin bahasan</h4><p>Sifat $C^\infty$ terhadap $x$ dan $t$ untuk $t\gt 0$; perbandingan kurva tangga awal vs kurva licin di $t\gt 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keteraturan panas: $u(\cdot,t) \in C^\infty(\mathbb{R})$ untuk setiap $t\gt 0$ meskipun $\phi$ hanya terbatas dan terukur (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan turunan terhadap $x$ dan $t$ dapat masuk ke dalam integral konvolusi karena peluruhan eksponensial cepat dari $G$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: data tangga $\phi(x)=H(x)$ (Heaviside) berubah menjadi $u(x,t)=\frac{1}{2}\left[1+\operatorname{erf}\!\left(\frac{x}{\sqrt{4\alpha t}}\right)\right]$, yang mulus di $x=0$ untuk semua $t\gt 0$. Latihan: hitung gradien $u_x(0,t)$.</p>
  <h4>Batas Cakupan</h4><p>Bukti dominasi Lebesgue formal dipelajari di analisis PDP lanjutan.</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan langsung dengan pelestarian singularitas gelombang pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lonjakan awal $\phi$ merambat sebagai patahan tajam pada persamaan panas.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip maksimum lemah</h3></summary>
  <p><strong>Catatan:</strong> Membatasi nilai suhu ekstrem hanya pada data awal atau batas samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip maksimum dan minimum untuk menaksir rentang suhu tanpa menyelesaikan PDP.</p>
  <h4>Poin bahasan</h4><p>Domain persegi panjang $[0,L]\times[0,T]$; batas parabolik $\Gamma_T$; akibat langsung pada keunikan solusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip maksimum lemah: $\max_{\bar{\Omega}_T} u = \max_{\Gamma_T} u$ untuk $u_t-\alpha u_{xx}=0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi seluruh nilai batas $u(x,0)$, $u(0,t)$, dan $u(L,t)$, lalu ambil maksimum dan minimum globalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u(x,0)=\sin(\pi x/L)$ dan $u(0,t)=u(L,t)=0$, maka $0\le u(x,t)\le 1$ untuk semua $x,t\ge 0$. Latihan: tentukan batas bawah dan atas untuk $u(x,0)=20+30\cos(\pi x/L)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk persamaan homogen tanpa sumber internal $Q\gt 0$.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk mengecek kewajaran numerik pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan prinsip maksimum untuk membatasi amplitudo gelombang $u_{tt}=c^2 u_{xx}$.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakbalikan waktu (ireversibilitas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis dan matematis mengapa masalah panas mundur bersifat tak-terdefinisi baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketidakstabilan masalah nilai akhir mundur melalui pertumbuhan eksponensial mode frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Substitusi $t\to -t$ menghasilkan difusi mundur; faktor $e^{+\alpha n^2 t}$; pelanggaran stabilitas Hadamard.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah panas mundur ($u_t = -\alpha u_{xx}$) tidak terdefinisi baik (<em>ill-posed</em>) dalam arti Hadamard (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil gangguan kecil $\varepsilon\sin(nx)$ pada data awal; perhatikan amplifikasinya menjadi $\varepsilon e^{\alpha n^2 t}\sin(nx)$ untuk $t\gt 0$ mundur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\varepsilon=10^{-6}$, $\alpha=1$, $t=1$, mode $n=10$ meledak menjadi $10^{-6}e^{100}\approx 2{,}69\times 10^{37}$. Latihan: hitung amplifikasi mode $n=5$ pada $t=0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Regularisasi Tikhonov untuk masalah invers berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembeda utama panas vs gelombang pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi $e^{-\alpha k^2 t}\sin(kx)$ dapat diekstrapolasi mundur secara aman untuk $t\lt 0$.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan rambat tak-hingga</h3></summary>
  <p><strong>Catatan:</strong> Mencermati bahwa gangguan lokal di satu titik langsung memengaruhi seluruh batang untuk $t\gt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti fisis dukungan tak-terbatas kernel Gaussian terhadap perambatan gangguan kalor.</p>
  <h4>Poin bahasan</h4><p>Sifat $G(x-y,t)\gt 0$ untuk setiap $x\in\mathbb{R}$ dan $t\gt 0$; ekor Gaussian sangat kecil tetapi tidak nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\phi\ge 0$ dan tidak nol identik, maka $u(x,t) \gt  0$ untuk seluruh $x\in\mathbb{R}$ dan setiap $t\gt 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ketaknegatifan kernel $G$ pada integral konvolusi untuk menyimpulkan kepositifan global.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\alpha=1$, $t=1$, nilai kernel di $x=10$ adalah $G(10,1)\approx 3{,}92\times 10^{-12} \gt  0$, sangat kecil namun tak-nol. Latihan: bandingkan $G(5,1)$ terhadap $G(0,1)$.</p>
  <h4>Batas Cakupan</h4><p>Batas relativistik kecepatan rambat tidak dimodelkan dalam persamaan panas klasik.</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan langsung dengan kecepatan rambat berhingga $c$ pada Bab 7 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suhu persis nol di luar jarak $2\sqrt{\alpha t}$ padahal nilainya hanya kecil secara eksponensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gagasan persamaan gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih ke fenomena hiperbolik melalui model fisis dawai teregang, tegangan, dan asumsi getaran transversal kecil.</p>
  <details>
  <summary><h3>A. Model fisik dawai teregang</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan getaran transversal dawai homogen yang ditambatkan pada kedua ujungnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan komponen fisis yang menghasilkan gaya pemulih pada getaran dawai.</p>
  <h4>Poin bahasan</h4><p>Simpangan vertikal $u(x,t)$; kelenturan sempurna (tanpa kekakuan lentur); gerak murni vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan transversal $u(x,t)$ (m) pada koordinat horizontal $x$ (m) dan waktu $t$ (s) (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau elemen dawai $[x,x+\Delta x]$ yang teregang oleh tegangan $T$ pada kedua ujungnya dengan sudut kemiringan $\theta(x,t)$ dan $\theta(x+\Delta x,t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dawai gitar baja yang dipetik tegak lurus menghasilkan getaran transversal dominan. Latihan: sebutkan dua asumsi fisik yang membedakan dawai ideal dari balok baja kaku.</p>
  <h4>Batas Cakupan</h4><p>Getaran longitudinal dan torsi tidak dicakup pada bab ini.</p>
  <h4>Keterkaitan</h4><p>Mengawali penurunan hukum Newton pada Subbab 5.D dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perpindahan horizontal titik dawai sama besarnya dengan simpangan vertikal.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan dan rapat massa linier</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan parameter mekanis $T$ dan $\mu$ dengan kecepatan rambat gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat massa linier dan kecepatan gelombang $c=\sqrt{T/\mu}$ dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Tegangan $T$ (N); rapat massa linier $\mu$ (kg/m); analisis dimensi $\sqrt{[T]/[\mu]}=L T^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan gelombang pada dawai: $c = \sqrt{\frac{T}{\mu}}$ dalam $\text{m/s}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh satuan ke SI (g/m ke kg/m), hitung $T/\mu$, lalu ambil akar kuadrat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tali uji dengan $T=100$ N dan $\mu=2{,}5\times 10^{-3}\,\text{kg/m}$, diperoleh $c=\sqrt{100/0{,}0025}=200$ m/s. Latihan: berapa tegangan agar $c=300$ m/s untuk $\mu$ yang sama?</p>
  <h4>Batas Cakupan</h4><p>Asumsi $T$ dan $\mu$ konstan sepanjang dawai.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada kajian dawai gitar di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi rapat massa dari g/m ke kg/m sehingga $c$ meleset faktor $\sqrt{1000}$.</p>
  </details>
  <details>
  <summary><h3>C. Asumsi simpangan kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan geometri trigonometri sudut $\theta$ agar persamaan yang muncul linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aproksimasi $\sin\theta \approx \tan\theta = u_x$ dan menjelaskan kapan asumsi itu gagal.</p>
  <h4>Poin bahasan</h4><p>Syarat $|u_x|\ll 1$; kesetaraan $\cos\theta\approx 1$ sehingga tegangan horizontal $T_0$ konstan; perbandingan panjang busur $\Delta s\approx\Delta x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi sudut kecil: $\sin\theta = \frac{u_x}{\sqrt{1+u_x^2}} \approx u_x$ bila $|u_x| \ll 1$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat relatif antara $\sin\theta$ dan $\tan\theta$ untuk nilai $u_x$ tertentu guna menguji validitas model linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat $u_x = 0{,}10$, $\sin\theta = 0{,}09950$ sehingga galat relatif hanya $0{,}5\%$. Latihan: hitung galat relatif saat $u_x = 0{,}50$ untuk melihat batas keabsahan.</p>
  <h4>Batas Cakupan</h4><p>Getaran amplitudo besar yang bersifat nonlinear di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memastikan PDP pada Bab 6 berbentuk linier.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model linier pada petikan ekstrem dengan kemiringan mendekati $45^\circ$.</p>
  </details>
  <details>
  <summary><h3>D. Hukum Newton pada elemen dawai</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $F=ma$ vertikal untuk menghubungkan kelengkungan dengan percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan gaya vertikal total pada potongan dawai $\Delta x$ sebelum mengambil limit.</p>
  <h4>Poin bahasan</h4><p>Gaya vertikal neto $T(x+\Delta x)\sin\theta(x+\Delta x)-T(x)\sin\theta(x)$; massa elemen $\mu\Delta x$; percepatan $u_{tt}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gerak vertikal elemen: $\mu\Delta x\,u_{tt} \approx T_0[u_x(x+\Delta x,t) - u_x(x,t)]$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kedua ruas dengan $\Delta x$, gunakan definisi turunan parsial $u_{xx}$ saat $\Delta x\to 0$, lalu kelompokkan $c^2=T_0/\mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di puncak gelombang tempat $u_{xx}\lt 0$, percepatan $u_{tt}\lt 0$ menarik dawai kembali ke sumbu setimbang. Latihan: tentukan tanda $u_{tt}$ pada titik belok ($u_{xx}=0$).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan gaya redaman udara atau gravitasi.</p>
  <h4>Keterkaitan</h4><p>Diformalkan secara penuh pada Subbab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengganti percepatan $u_{tt}$ dengan kecepatan $u_t$ seperti pada persamaan panas.</p>
  </details>
  <details>
  <summary><h3>E. Kontras intuisi panas versus gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua mekanisme fisis mendasar sejak awal agar pembaca tidak mencampur keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan respon kualitatif antara difusi orde satu dalam waktu dan osilasi orde dua dalam waktu.</p>
  <h4>Poin bahasan</h4><p>Persamaan panas meratakan energi; persamaan gelombang meneruskan gangguan dan berosilasi; jumlah syarat awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Panas (parabolik): $u_t=\alpha u_{xx}$ (1 syarat awal); Gelombang (hiperbolik): $u_{tt}=c^2 u_{xx}$ (2 syarat awal) (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orde turunan waktu dan jumlah data awal yang harus diketahui saat $t=0$ untuk menentukan masa depan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dawai diam yang dilepas dari bentuk segitiga terus bergerak membentuk pulsa berulang, sedangkan batang dengan suhu segitiga langsung melengkung mulus dan rata. Latihan: identifikasi apakah $u_{tt}-4u_{xx}=0$ bersifat disipatif atau konservatif.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kuantitatif mendalam ditempatkan di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan mental dari Bab 1–4 ke Bab 5–9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi gelombang selalu meluruh ke nol seiring $t\to\infty$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan gelombang satu dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan PDP gelombang $u_{tt}=c^2 u_{xx}$, kekekalan energi mekanis, dan bukti keunikan solusi berbasis energi.</p>
  <details>
  <summary><h3>A. Penurunan persamaan gelombang standar</h3></summary>
  <p><strong>Catatan:</strong> Merampungkan perumusan $u_{tt}=c^2 u_{xx}$ beserta variasi gaya luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gelombang homogen dan tak-homogen dari hukum kedua Newton.</p>
  <h4>Poin bahasan</h4><p>Limit $\Delta x\to 0$ pada neraca gaya; definisi $c^2=T_0/\mu$; tambahan gaya eksternal $f(x,t)$ (seperti gravitasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gelombang 1D homogen: $u_{tt} = c^2 u_{xx}$ dengan $c \gt  0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $u_{tt} = (T_0/\mu)u_{xx} + f(x,t)/\mu$, periksa tanda positif di depan $c^2 u_{xx}$ dan dimensi setiap suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gaya luar adalah gravitasi ke bawah $f=-\mu g$, diperoleh $u_{tt}=c^2 u_{xx}-g$. Latihan: tambahkan redaman sebanding kecepatan $-\gamma u_t$ dan tuliskan PDP dawai teredam.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas satu dimensi ruang tanpa kekakuan lentur (balok Euler-Bernoulli di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5.D dan menjadi objek utama Bab 7–9.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda negatif pada $u_{tt}=-c^2 u_{xx}$ yang justru menghasilkan persamaan eliptik (Laplace).</p>
  </details>
  <details>
  <summary><h3>B. Dimensi, satuan, dan sifat invarian</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kesetaraan dimensi dan simetri translasi/refleksi persamaan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji invarian persamaan gelombang terhadap pembalikan waktu $t\to -t$ dan translasi ruang.</p>
  <h4>Poin bahasan</h4><p>Dimensi $[u_{tt}]=L T^{-2}$ dan $[c^2 u_{xx}]=L^2 T^{-2}\cdot L^{-1}=L T^{-2}$; invarian $t\to -t$ (reversibel).</p>
  <h4>Definisi &amp; notasi</h4><p>Simetri pembalikan waktu: jika $u(x,t)$ solusi $u_{tt}=c^2 u_{xx}$, maka $u(x,-t)$ juga solusi (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan aturan rantai pada $v(x,t)=u(x,-t)$ untuk memperlihatkan $v_{tt}=(-1)^2 u_{tt}=u_{tt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,t)=\sin(x-ct)$, $u(x,-t)=\sin(x+ct)$ juga memenuhi gelombang. Latihan: uji apakah $u(ax,at)$ tetap solusi untuk konstanta $a\ne 0$.</p>
  <h4>Batas Cakupan</h4><p>Redaman memecah simetri pembalikan waktu.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa gelombang bersifat reversibel (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan gelombang hanya invarian untuk $t\gt 0$.</p>
  </details>
  <details>
  <summary><h3>C. Energi kinetik dan energi potensial</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi integral energi mekanis total dawai bergetar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung energi kinetik, potensial regangan, dan energi total pada selang $[0,L]$ atau $\mathbb{R}$.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik $K=\frac{1}{2}\int \mu u_t^2\,dx$; potensial $P=\frac{1}{2}\int T_0 u_x^2\,dx$; kerapatan energi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi total dawai: $E(t) = \frac{1}{2}\int_0^L \left(\mu u_t^2 + T_0 u_x^2\right)dx$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $u_t$ dan $u_x$, kuadratkan, integralkan terhadap $x$, lalu kalikan bobot $\frac{1}{2}\mu$ dan $\frac{1}{2}T_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dawai dilepas dari diam ($u_t(x,0)=0$) dengan $u(x,0)=\sin(\pi x/L)$ memiliki $E(0)=\frac{T_0\pi^2}{4L}$. Latihan: hitung $E(t)$ untuk $u(x,t)=A\sin(\pi x/L)\cos(\pi ct/L)$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk $P$ menggunakan aproksimasi panjang busur $\sqrt{1+u_x^2}-1\approx \frac{1}{2}u_x^2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuktian kekekalan energi (6.D) dan keunikan (6.E).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $\frac{1}{2}$ atau menukar posisi $T_0$ dan $\mu$ pada integral energi.</p>
  </details>
  <details>
  <summary><h3>D. Kekekalan energi mekanis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa energi total tidak berubah waktu pada ujung tetap maupun ujung bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $\frac{dE}{dt} = T_0 [u_t u_x]_0^L$ dan menentukan syarat batas yang mengawetkan energi.</p>
  <h4>Poin bahasan</h4><p>Diferensiasi di bawah tanda integral; integrasi parsial; kontribusi nol pada Dirichlet ($u_t=0$) dan Neumann ($u_x=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju energi: $\frac{dE}{dt} = T_0 \left. u_t(x,t) u_x(x,t)\right|_{x=0}^{x=L}$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $E(t)$ terhadap $t$, substitusi $\mu u_{tt}=T_0 u_{xx}$, lalu kenali bentuk turunan $\frac{\partial}{\partial x}(u_t u_x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada batas Robin menyerap $u_x(L,t)=-\gamma u_t(L,t)$ ($\gamma\gt 0$), diperoleh $dE/dt = -T_0\gamma u_t(L,t)^2 \le 0$. Latihan: cek tanda $dE/dt$ jika $u(0,t)=0$ dan $u_x(L,t)=0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem tak-berbatas $\mathbb{R}$, diperlukan syarat $u_t, u_x\to 0$ di $|x|\to\infty$.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kontras disipasi vs kekekalan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $dE/dt=0$ saat ujung digerakkan oleh sumber luar $u(0,t)=\sin(\omega t)$.</p>
  </details>
  <details>
  <summary><h3>E. Keunikan solusi melalui metode energi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sifat energi tak-negatif untuk membuktikan hanya ada satu solusi klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema keunikan masalah awal-batas gelombang dengan meninjau selisih dua solusi.</p>
  <h4>Poin bahasan</h4><p>Selisih $w=u_1-u_2$; data awal dan batas homogen bagi $w$; kesimpulan $w_t=0, w_x=0\Rightarrow w\equiv 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $E_w(0)=0$ dan $dE_w/dt=0$, maka $E_w(t)=0$ sehingga $w(x,t)=0$ di seluruh domain (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun masalah untuk $w=u_1-u_2$, hitung $E_w(0)=0$, terapkan kekekalan energi, lalu gunakan syarat batas atau awal untuk menetapkan konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua solusi dengan data awal dan syarat batas Dirichlet sama memiliki $w(x,0)=0, w_t(x,0)=0$, sehingga $E_w(t)=0$ dan $w\equiv 0$. Latihan: ulangi argumen pada batas Neumann.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk solusi kelas $C^2$ yang cukup mulus untuk diferensiasi di bawah integral.</p>
  <h4>Keterkaitan</h4><p>Melengkapi fondasi analitik sebelum penurunan rumus eksplisit d'Alembert (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $w_t=0$ dan $w_x=0$ langsung berarti $w=0$ tanpa mengecek nilai awal $w(x,0)=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Solusi d'Alembert</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus eksplisit d'Alembert untuk masalah Cauchy gelombang 1D dan memetakan domain ketergantungan.</p>
  <details>
  <summary><h3>A. Faktorisasi operator gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan operator orde dua menjadi hasil kali dua operator transpor orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan $(\partial_{tt}-c^2\partial_{xx})$ dan menentukan solusi umum $F(x-ct)+G(x+ct)$.</p>
  <h4>Poin bahasan</h4><p>Identitas $(\partial_t - c\partial_x)(\partial_t + c\partial_x)u=0$; penyelesaian berantai dua persamaan transpor.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum gelombang 1D: $u(x,t) = F(x-ct) + G(x+ct)$ dengan $F, G \in C^2(\mathbb{R})$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan $v = u_t + cu_x$, selesaikan $v_t - cv_x = 0$ sehingga $v = h(x+ct)$, lalu integralkan persamaan orde satu kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u(x,t)=\sin(x-ct)+e^{-(x+ct)^2}$ otomatis memenuhi $u_{tt}=c^2 u_{xx}$. Latihan: periksa dengan turunan langsung bahwa $u(x,t)=(x-ct)^3$ adalah solusi.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada domain tanpa batas dan untuk $c$ konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan rumus nilai awal pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi umum dapat ditulis sebagai $F(x-c^2 t)+G(x+c^2 t)$.</p>
  </details>
  <details>
  <summary><h3>B. Koordinat karakteristik $\xi$ dan $\eta$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sistem koordinat ruang-waktu agar persamaan gelombang menjadi $u_{\xi\eta}=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk kanonik $u_{\xi\eta}=0$ melalui perubahan variabel $\xi=x-ct$, $\eta=x+ct$.</p>
  <h4>Poin bahasan</h4><p>Garis karakteristik $x\pm ct=\text{konstan}$; aturan rantai parsial; integrasi langsung terhadap $\xi$ dan $\eta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat karakteristik: $\xi = x - ct$, $\eta = x + ct \Rightarrow u_{\xi\eta} = 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\partial_t = -c\partial_\xi + c\partial_\eta$ dan $\partial_x = \partial_\xi + \partial_\eta$, lalu substitusi ke $u_{tt}-c^2 u_{xx}=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengintegralkan $u_{\xi\eta}=0$ terhadap $\eta$ menghasilkan $u_\xi=f(\xi)$, lalu terhadap $\xi$ memberi $u=F(\xi)+G(\eta)$. Latihan: gambarkan kemiringan garis karakteristik pada bidang $(x,t)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk $c=c(x)$ variabel, karakteristik berupa kurva lengkung (di luar cakupan).</p>
  <h4>Keterkaitan</h4><p>Menjadi sarana geometris untuk membaca daerah pengaruh pada Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Salah menukar kemiringan $dt/dx = \pm 1/c$ dengan $\pm c$.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan rumus nilai awal d'Alembert</h3></summary>
  <p><strong>Catatan:</strong> Menentukan fungsi $F$ dan $G$ secara eksak dari posisi awal $f(x)$ dan kecepatan awal $g(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus d'Alembert dan mengevaluasi solusi untuk data awal tertentu.</p>
  <h4>Poin bahasan</h4><p>Syarat $u(x,0)=f(x)$ dan $u_t(x,0)=g(x)$; integrasi persamaan untuk $G'(x)-F'(x)=g(x)/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus d'Alembert: $u(x,t) = \frac{1}{2}[f(x-ct)+f(x+ct)] + \frac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $F(x)+G(x)=f(x)$ dan $-cF'(x)+cG'(x)=g(x)$, integralkan persamaan kedua dari $0$ ke $x$, lalu eliminasi konstanta $C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila $f(x)=0$, $g(x)=\cos x$, dan $c=2$, maka $u(x,t)=\frac{1}{4}[\sin(x+2t)-\sin(x-2t)]=\frac{1}{2}\cos x\sin(2t)$. Latihan: hitung $u(x,t)$ untuk $f(x)=x^2, g(x)=0$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku langsung untuk garis real $\mathbb{R}$; domain berbatas memerlukan perluasan (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada latihan dan tafsiran gelombang berjalan di Bab 8 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $\frac{1}{2c}$ di depan integral kecepatan awal $g(s)$.</p>
  </details>
  <details>
  <summary><h3>D. Peran terpisah posisi awal dan kecepatan awal</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan kontribusi simpangan awal $f$ dari impuls kecepatan awal $g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan secara fisik dan aljabar perbedaan antara dawai dilepas dan dawai dipukul.</p>
  <h4>Poin bahasan</h4><p>Kasus $g\equiv 0$ (gelombang terbelah dua simetris); kasus $f\equiv 0$ (integrasi menciptakan dataran gelombang).</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen posisi $u_f = \frac{1}{2}[f(x-ct)+f(x+ct)]$; komponen kecepatan $u_g = \frac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Manfaatkan linieritas untuk menyelesaikan $u_f$ dan $u_g$ secara terpisah lalu jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f=0$ dan $g(x)=v_0$ pada $[-a,a]$, di $t\gt a/c$ terbentuk dataran tetap $u(0,t)=\frac{a v_0}{c}$. Latihan: hitung nilai maksimum $u$ untuk $f(x)=e^{-x^2}, g=0$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk gelombang bebas tanpa gaya eksternal $F_{\text{ext}}(x,t)$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan khusus Subbab 8.C dan 8.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian integral $\int_{x-ct}^{x+ct}g(s)\,ds$ kembali menjadi nol setelah pulsa lewat.</p>
  </details>
  <details>
  <summary><h3>E. Domain ketergantungan dan daerah pengaruh</h3></summary>
  <p><strong>Catatan:</strong> Memetakan segitiga karakteristik untuk menunjukkan kecepatan rambat informasi berhingga $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan interval data awal yang memengaruhi titik $(x_0,t_0)$ dan titik mana yang dipengaruhi oleh gangguan di $x_1$.</p>
  <h4>Poin bahasan</h4><p>Segitiga karakteristik; domain ketergantungan $[x_0-ct_0, x_0+ct_0]$; daerah pengaruh $|x-x_1|\le ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $u(x_0,t_0)$ hanya bergantung pada $f(x_0\pm ct_0)$ dan $g(s)$ pada $[x_0-ct_0, x_0+ct_0]$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik dua garis karakteristik dari $(x_0,t_0)$ dengan kemiringan $\pm 1/c$ ke sumbu $t=0$ untuk membaca ujung interval.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $c=3$, titik $(5,2)$ hanya bergantung pada selang $[-1,11]$ saat $t=0$. Latihan: kapan gangguan yang terpusat di $[-1,1]$ pertama kali dirasakan oleh pengamat di $x=10$ jika $c=2$?</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup gelombang linier kecepatan konstan $c$.</p>
  <h4>Keterkaitan</h4><p>Berbeda tajam dengan dukungan tak-hingga persamaan panas pada Subbab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis interval ketergantungan sebagai $[x_0-t_0/c, x_0+t_0/c]$ alih-alih $[x_0-ct_0, x_0+ct_0]$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Tafsiran gelombang berjalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan rumus aljabar d'Alembert ke dalam visualisasi gerak pulsa ke kanan, ke kiri, dan perilaku singularitas.</p>
  <details>
  <summary><h3>A. Dekomposisi $F(x-ct)$ dan $G(x+ct)$</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi arah gerak kurva profil gelombang terhadap waktu $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa $F(x-ct)$ bergerak ke kanan dan $G(x+ct)$ bergerak ke kiri dengan laju $c$.</p>
  <h4>Poin bahasan</h4><p>Pelacakan fase konstan $x-ct=k\Rightarrow x=k+ct$; pelacakan $x+ct=k\Rightarrow x=k-ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang maju (ke kanan): $F(x-ct)$; gelombang mundur (ke kiri): $G(x+ct)$ dengan kecepatan $c\gt 0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu titik puncak pada $t=0$ (misal $\xi_0=0$), lalu ikuti posisinya $x(t)=ct$ atau $x(t)=-ct$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa $u(x,t)=e^{-(x-4t)^2}$ memiliki puncak di $x=4t$, bergerak ke kanan dengan laju $4$ m/s. Latihan: tentukan arah dan kecepatan pulsa $u(x,t)=\frac{1}{1+(2x+6t)^2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengalami dispersi karena $c$ bebas bilangan gelombang.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan rumus faktorisasi Bab 7.A ke gambaran fisik.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca kecepatan sebagai koefisien $t$ ketika koefisien $x$ bukan $1$ (misal $2x+6t$ memiliki $c=3$, bukan $6$).</p>
  </details>
  <details>
  <summary><h3>B. Perambatan pulsa tanpa perubahan bentuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pulsa satu arah mempertahankan profil dan amplitudo aslinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi bahwa gelombang berjalan tunggal tidak melebar ataupun mengecil selama merambat.</p>
  <h4>Poin bahasan</h4><p>Sifat nondispersif persamaan gelombang 1D; pelestarian lebar puncak dan tinggi maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $u(x,t)=F(x-ct)$, tinggi puncak $\sup_x |u(x,t)| = \sup_\xi |F(\xi)|$ konstan terhadap $t$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai fungsi pada pasangan $(x_1,t_1)$ dan $(x_1+c\Delta t, t_1+\Delta t)$ untuk melihat kesamaan identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa segitiga setinggi $2$ cm pada $t=0$ tetap setinggi $2$ cm saat berada di $x=10$ m pada $t=10/c$. Latihan: buat perbandingan visual terhadap peluruhan puncak kernel Gaussian.</p>
  <h4>Batas Cakupan</h4><p>Medium dianggap tanpa redaman dan non-dispersif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kontras perilaku panas vs gelombang pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo selalu berkurang seiring jarak pada dawai ideal.</p>
  </details>
  <details>
  <summary><h3>C. Dawai dilepas dari keadaan diam</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari pembelahan simetris profil awal menjadi dua gelombang setengah amplitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar sketsa profil dawai pada beberapa waktu $t$ ketika $g(x)=0$.</p>
  <h4>Poin bahasan</h4><p>Rumus $u(x,t)=\frac{1}{2}[f(x-ct)+f(x+ct)]$; pembelahan puncak menjadi $1/2$ saat dua pulsa terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kasus petikan diam ($g\equiv 0$): $u(x,t) = \frac{1}{2}f(x-ct) + \frac{1}{2}f(x+ct)$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar salinan $\frac{1}{2}f(x)$ yang digeser sejauh $+ct$ dan $-ct$, lalu jumlahkan secara grafis pada tiap titik $x$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa segitiga setinggi $1$ pada $[-1,1]$ terbelah sempurna saat $t=2/c$ menjadi dua segitiga setinggi $0{,}5$ berpusat di $x=-2$ dan $x=+2$. Latihan: hitung $u(0,1/c)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dawai tak-terbatas sebelum mencapai batas pantul.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang dengan perluasan ganjil pada dawai gitar (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggambar kedua pulsa dengan amplitudo penuh $1$ bukannya $0{,}5$.</p>
  </details>
  <details>
  <summary><h3>D. Dawai dipukul dengan kecepatan awal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil trapesium atau dataran yang terbentuk oleh pukulan terlokalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi dan menggambar solusi gelombang untuk $f(x)=0$ dan kecepatan awal persegi.</p>
  <h4>Poin bahasan</h4><p>Rumus $u(x,t)=\frac{1}{2c}\int_{x-ct}^{x+ct}g(s)\,ds$; pembentukan gelombang <em>plateau</em> permanen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pukulan persegi ($f=0$, $g=v_0\mathbf{1}_{[-a,a]}$): tinggi dataran maksimum $u_{\text{maks}} = \frac{a v_0}{c}$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang irisan selang $[x-ct,x+ct] \cap [-a,a]$ lalu kalikan dengan $\frac{v_0}{2c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $v_0=4$ m/s, $a=1$ m, $c=2$ m/s, panjang irisan maksimum saat $t\gt 0{,}5$ s adalah $2$ m sehingga $u(0,t)=\frac{4\times 2}{4}=2$ m. Latihan: cari nilai $u(2,1)$ pada kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Abaikan efek gravitasi dan redaman udara.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan beda efek integral $g(s)$ dengan pergeseran langsung $f(x)$.</p>
  <h4>Kesalahan umum</h4><p>Menyangka simpangan kembali nol setelah gelombang meninggalkan titik asal.</p>
  </details>
  <details>
  <summary><h3>E. Propagasi singularitas dan solusi lemah</h3></summary>
  <p><strong>Catatan:</strong> Melacak titik sudut atau lompatan pada data awal yang merambat sepanjang garis karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan fungsi tak-mulus seperti pulsa segitiga tetap sah sebagai solusi lemah d'Alembert.</p>
  <h4>Poin bahasan</h4><p>Solusi lemah (generalized solution); garis karakteristik pembawa patahan; tidak ada penghalusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $f$ mempunyai sudut tajam di $x=x_0$, maka $u(x,t)$ mempertahankan sudut tajam di $x = x_0 \pm ct$ untuk setiap $t\gt 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan semua titik ketakterdiferensialan $f$ dan $g$, lalu tarik garis $x=x_i\pm ct$ untuk memetakan posisi patahan di waktu $t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pulsa segitiga $[-1,1]$ dengan sudut di $x=-1, 0, 1$, di waktu $t\gt 0$ sudut berada di $x=-1\pm ct, \pm ct, 1\pm ct$. Latihan: identifikasi lokasi patahan turunan pada $t=3/c$.</p>
  <h4>Batas Cakupan</h4><p>Definisi formal teori distribusi dipelajari di analisis PDP lanjutan.</p>
  <h4>Keterkaitan</h4><p>Membentuk inti perbandingan keteraturan panas vs gelombang di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan solusi pulsa segitiga tidak berlaku hanya karena $f''$ tak ada secara klasik di titik sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pantulan gelombang pada batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas rumus d'Alembert ke domain setengah-tak-hingga $[0,\infty)$ menggunakan metode bayangan (perluasan ganjil dan genap).</p>
  <details>
  <summary><h3>A. Perluasan ganjil untuk batas Dirichlet</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi syarat ujung tetap $u(0,t)=0$ dengan memantulkan data awal secara ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun perluasan ganjil $f_{\text{ganjil}}, g_{\text{ganjil}}$ untuk menyelesaikan gelombang pada $[0,\infty)$ dengan $u(0,t)=0$.</p>
  <h4>Poin bahasan</h4><p>Definisi $f_{\text{ganjil}}(x)=-f(-x)$ untuk $x\lt 0$; substitusi ke rumus d'Alembert; verifikasi otomatis $u(0,t)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan ganjil: $f_{\text{ganjil}}(x)=\begin{cases}f(x), & x\gt 0\\ -f(-x), & x\lt 0\end{cases}$ sehingga $u(0,t)=0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $x-ct$: jika $x\ge ct$ pakai data asli; jika $x\lt ct$ pakai $-f(ct-x)$ dan integral $\int_{ct-x}^{x+ct}g(s)\,ds$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $g=0$ dan $x\lt ct$, diperoleh $u(x,t)=\frac{1}{2}[f(x+ct)-f(ct-x)]$; di $x=0$, $u(0,t)=0$. Latihan: hitung $u(1,3)$ jika $c=1$, $f(x)=\sin x$, $g=0$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada ujung kiri $x=0$ di domain $[0,\infty)$; pantulan berulang dua ujung dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus d'Alembert dari Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menukar tanda pada integral kecepatan awal saat batas bawah $x-ct\lt 0$.</p>
  </details>
  <details>
  <summary><h3>B. Perluasan genap untuk batas Neumann</h3></summary>
  <p><strong>Catatan:</strong> Memenuhi syarat ujung bebas $u_x(0,t)=0$ dengan memantulkan data awal secara genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun perluasan genap $f_{\text{genap}}, g_{\text{genap}}$ untuk menyelesaikan gelombang pada $[0,\infty)$ dengan $u_x(0,t)=0$.</p>
  <h4>Poin bahasan</h4><p>Definisi $f_{\text{genap}}(x)=f(-x)$ untuk $x\lt 0$; verifikasi turunan $u_x(0,t)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan genap: $f_{\text{genap}}(x)=\begin{cases}f(x), & x\gt 0\\ f(-x), & x\lt 0\end{cases}$ sehingga $u_x(0,t)=0$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x\lt ct$, ganti $f(x-ct)$ menjadi $f(ct-x)$ dengan tanda positif; untuk $g$, integralkan $\int_0^{ct-x} + \int_0^{x+ct}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $g=0$ dan $x\lt ct$, $u(x,t)=\frac{1}{2}[f(x+ct)+f(ct-x)]$; turunan di $x=0$ saling meniadakan. Latihan: hitung $u(0,2)$ bila $c=1, f(x)=e^{-(x-2)^2}, g=0$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ujung bergerak bebas tanpa gesekan maupun massa beban.</p>
  <h4>Keterkaitan</h4><p>Diterapkan bersama ujung tetap untuk membedakan jenis pantulan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan tanda minus pada perluasan genap.</p>
  </details>
  <details>
  <summary><h3>C. Inversi fase pada pantulan ujung tetap</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana pulsa positif yang membentur dinding tetap memantul sebagai pulsa negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisis dan matematis pembalikan tanda amplitudo di $x=0$ untuk syarat Dirichlet.</p>
  <h4>Poin bahasan</h4><p>Superposisi gelombang datang dan bayangan negatif; pembatalan tepat di $x=0$; pembalikan fase $180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada batas $u(0,t)=0$, gelombang pantul $-\frac{1}{2}f(ct-x)$ berlawanan tanda dengan gelombang datang (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti gerak pulsa datang pada $t\lt t_{\text{pantul}}$ dan pulsa bayangan ganjil pada $t\gt t_{\text{pantul}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak $+1$ m yang bergerak ke kiri menuju dinding tetap berubah menjadi lembah $-1$ m yang bergerak ke kanan setelah mengenai $x=0$. Latihan: tentukan nilai maksimum $|u|$ saat pantulan berlangsung.</p>
  <h4>Batas Cakupan</h4><p>Hanya pada pantulan sempurna tanpa penyerapan energi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fisika pantulan di <em>nut</em> dan <em>bridge</em> dawai gitar (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menganggap pulsa memantul tegak seperti bola mengenai dinding kaku.</p>
  </details>
  <details>
  <summary><h3>D. Penguatan fase pada pantulan ujung bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengamati lonjakan amplitudo sementara hingga dua kali lipat saat pulsa mencapai ujung bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung simpangan sesaat ujung bebas $u(0,t)=f(ct)$ saat pulsa tiba.</p>
  <h4>Poin bahasan</h4><p>Superposisi dua gelombang sefase; penguatan puncak $2\times$ amplitudo gelombang datang; tidak ada pembalikan tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada batas $u_x(0,t)=0$, simpangan ujung bebas adalah $u(0,t)=f(ct)+\frac{1}{c}\int_0^{ct}g(s)\,ds$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi formula perluasan genap tepat pada $x=0$ untuk melihat penjumlahan dua suku identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pulsa datang setinggi $0{,}5$ m pada $x=ct$ memicu simpangan $1{,}0$ m sesaat di $x=0$ lalu memantul tetap $+0{,}5$ m ke kanan. Latihan: cek kasus gelombang datang segitiga.</p>
  <h4>Batas Cakupan</h4><p>Tetap dibatasi asumsi simpangan kecil $|u_x|\ll 1$.</p>
  <h4>Keterkaitan</h4><p>Berlawanan dengan inversi fase Subbab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ujung bebas selalu diam saat gelombang datang.</p>
  </details>
  <details>
  <summary><h3>E. Masalah setengah-tak-hingga tak-homogen</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pengaruh penggerak batas $u(0,t)=h(t)$ yang mengirim gelombang baru ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan gelombang pada $[0,\infty)$ ketika ujung kiri digerakkan oleh fungsi waktu $h(t)$.</p>
  <h4>Poin bahasan</h4><p>Sinyal sumber $h(t-x/c)$ untuk $t\gt x/c$; fungsi langkah Heaviside; superposisi dengan data awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Ujung tergerak $u(0,t)=h(t)$ ($f=g=0$): $u(x,t) = h\!\left(t - \frac{x}{c}\right)$ untuk $x \lt  ct$, dan $0$ untuk $x \gt  ct$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi kausalitas: gangguan dari $x=0$ baru tiba di $x$ pada waktu $t=x/c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $h(t)=\sin(\omega t)$ dan $c=2$, maka pada $x=4$ dawai diam hingga $t=2$ s lalu berosilasi $\sin(\omega(t-2))$. Latihan: periksa apakah $u(x,t)$ memenuhi syarat $u_t(0,t)$ kontinu bila $h(0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Syarat kompatibilitas $h(0)=f(0)$ diperlukan agar solusi kontinu di titik $(0,0)$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi semua varian batas setengah-tak-hingga sebelum beralih ke batang berhingga (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menulis $h(t+x/c)$ alih-alih $h(t-x/c)$ sehingga gelombang tampak datang dari masa depan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perambatan panas pada batang berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan perilaku transien batang berpanjang $L$ secara kualitatif dan melalui mode dasar tunggal tanpa mengambil alih teori deret Fourier penuh dari Buku 36.</p>
  <details>
  <summary><h3>A. Perilaku kualitatif mode dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bagaimana profil sinus tunggal meluruh paling lambat dibanding mode frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peluruhan eksponensial mode tunggal $u_1(x,t)=B_1 e^{-\alpha(\pi/L)^2 t}\sin(\pi x/L)$.</p>
  <h4>Poin bahasan</h4><p>Mode fundamental $n=1$; rasio peluruhan mode $n$ terhadap mode 1 sebesar $n^2$; dominasi mode 1 pada waktu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode dasar Dirichlet: $u_1(x,t) = B_1 e^{-t/\tau_1}\sin\!\left(\frac{\pi x}{L}\right)$ dengan $\tau_1 = \frac{L^2}{\alpha\pi^2}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $e^{-\alpha k^2 t}\sin(kx)$ ke syarat $u(0,t)=u(L,t)=0$ sehingga $k=n\pi/L$, lalu evaluasi rasio peluruhan $e^{-t/\tau_n}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mode kedua ($n=2$) meluruh $4$ kali lebih cepat daripada mode pertama, dan mode ketiga $9$ kali lebih cepat. Latihan: pada $t=\tau_1$, berapa persen sisa amplitudo mode $n=1$ dan mode $n=2$?</p>
  <h4>Batas Cakupan</h4><p>Ekspansi deret Fourier lengkap untuk data awal sembarang diserahkan ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menjembatani solusi tak-hingga (Bab 4) dengan taksiran waktu pendinginan (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira mode $n=2$ hanya meluruh $2$ kali lebih cepat daripada mode $n=1$.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta waktu pendinginan $\tau_1$</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan laju pendinginan batang sebagai satu angka waktu karakteristik $\tau_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konstanta waktu $\tau_1 = L^2/(\alpha\pi^2)$ dan menafsirkan penurunan menjadi $e^{-1}\approx 36{,}8\%$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\tau_1$; hubungan kuadratik dengan panjang $L$; hubungan terbalik dengan difusivitas $\alpha$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu fundamental: $\tau_1 = \frac{L^2}{\alpha\pi^2}$ (s) untuk batas Dirichlet nol kedua ujung (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $L$ dalam meter dan $\alpha$ dalam $\text{m}^2/\text{s}$, hitung $L^2/(\alpha\pi^2)$, lalu nyatakan dalam detik atau menit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk batang ilustratif $L=0{,}5$ m dengan $\alpha=1{,}0\times 10^{-4}\,\text{m}^2/\text{s}$, diperoleh $\tau_1=0{,}25/(10^{-4}\pi^2)\approx 253{,}30$ s ($4{,}22$ menit). Latihan: hitung $\tau_1$ bila panjang batang diperbesar menjadi $L=1$ m.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada syarat batas suhu tetap di kedua ujung dengan sisi lateral terisolasi.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 16 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan $L$ atau melupakan faktor $\pi^2$ di penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Batas Dirichlet nol versus ujung terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendinginan batang bersuhu ujung nol dengan pemerataan suhu batang terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku batas $t\to\infty$ antara syarat Dirichlet ($u=0$) dan syarat Neumann ($u_x=0$).</p>
  <h4>Poin bahasan</h4><p>Ujung Dirichlet membuang energi hingga $u\to 0$; ujung Neumann mengawetkan energi hingga $u\to\bar{\phi}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi batang terisolasi: $\int_0^L u(x,t)\,dx = \int_0^L \phi(x)\,dx = L\bar{\phi}$ untuk semua $t\ge 0$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan PDP $u_t=\alpha u_{xx}$ pada $[0,L]$: diperoleh $\frac{d}{dt}\int_0^L u\,dx = \alpha[u_x(L,t)-u_x(0,t)]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang $L=1$ m terisolasi dengan $\phi(x)=100\sin(\pi x)$ memiliki suhu akhir $\bar{\phi}=200/\pi\approx 63{,}66\,^\circ\text{C}$. Latihan: bandingkan konstanta waktu mode tak-konstan pertama untuk batas Neumann vs Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ortogonalitas kosinus secara umum (milik Buku 30 dan Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang temuan keadaan mantap Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan batang terisolasi juga akan mendingin menuju suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Homogenisasi suhu ujung tak-nol</h3></summary>
  <p><strong>Catatan:</strong> Mengubah masalah dengan $u(0,t)=T_1$, $u(L,t)=T_2$ menjadi masalah homogen untuk selisih $w(x,t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan dekomposisi $u(x,t) = v(x) + w(x,t)$ untuk menyederhanakan syarat batas tak-homogen.</p>
  <h4>Poin bahasan</h4><p>Profil mantap $v(x)=T_1+(T_2-T_1)x/L$; bagian transien $w(x,t)=u(x,t)-v(x)$ bersyarat batas nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi transien: $w(x,t)=u(x,t)-v(x)$ memenuhi $w_t=\alpha w_{xx}$, $w(0,t)=w(L,t)=0$, dan $w(x,0)=\phi(x)-v(x)$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari $v(x)$ dulu (Bab 3), bentuk $w(x,0)=\phi(x)-v(x)$, lalu analisis peluruhan $w\to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $T_1=100$, $T_2=0$, $L=1$, dan $\phi(x)=100$, maka $v(x)=100-100x$ dan $w(x,0)=100x$. Latihan: tuliskan $w(x,0)$ bila $T_1=20, T_2=60, L=2$, dan $\phi(x)=50$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk syarat batas konstan terhadap waktu; batas bergantung waktu membutuhkan teknik lanjut.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung rumus keadaan mantap Subbab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $v(x)$ dari data awal $\phi(x)$ saat membentuk syarat awal $w(x,0)$.</p>
  </details>
  <details>
  <summary><h3>E. Batas peralihan menuju pemisahan variabel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan metode kualitatif dan mode tunggal sudah cukup dan kapan harus beralih ke Buku 36.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan ekspansi deret penuh berdasarkan profil awal $\phi(x)$ dan jendela waktu pengamatan.</p>
  <h4>Poin bahasan</h4><p>Dominasi mode 1 untuk $t\gg\tau_1/4$; kebutuhan deret penuh untuk $t$ kecil dan $\phi(x)$ kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis: bila $t \ge 0{,}5\,\tau_1$, galat mode ke-2 terhadap mode ke-1 telah teredam faktor $e^{-3t/\tau_1}\le e^{-1{,}5}\approx 0{,}22$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio waktu $t/\tau_1$ untuk memutuskan apakah taksiran satu suku memadai atau perlu merujuk Buku 36.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $t=\tau_1$, rasio peluruhan mode ke-2 terhadap mode ke-1 turun menjadi $e^{-3}\approx 0{,}0498$ (kurang dari $5\%$). Latihan: hitung rasio pada $t=2\tau_1$.</p>
  <h4>Batas Cakupan</h4><p>Detail koefisien Fourier $B_n$ tidak dibuktikan di sini karena menjadi inti Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan batang berhingga dan membuka perbandingan sistematis pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu suku mode dasar untuk menaksir suhu sangat dekat $t=0$ saat data awal tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan perilaku panas dan gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyandingkan sifat struktural, analitik, dan fisis persamaan panas (parabolik) terhadap persamaan gelombang (hiperbolik).</p>
  <details>
  <summary><h3>A. Kecepatan rambat tak-hingga versus berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jangkauan pengaruh gangguan lokal pada kedua PDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengontraskan dukungan tak-terbatas kernel Gaussian dengan kerucut karakteristik berkecepatan $c$.</p>
  <h4>Poin bahasan</h4><p>Panas: $u(x,t)$ berubah seketika di seluruh $\mathbb{R}$; Gelombang: terkurung dalam $|x-x_0|\le ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Wilayah pengaruh: $\mathbb{R}$ untuk panas vs $[x_0-ct, x_0+ct]$ untuk gelombang (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan data awal kompak $\phi(x)=0$ di luar $[-a,a]$: periksa nilai $u(x,t)$ di titik $x \gt  a + ct$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk gangguan di $[-1,1]$ dan $c=2$, pada $t=1$ gelombang persis nol di $x=5$, sedangkan panas sudah positif kecil di $x=5$. Latihan: hitung waktu kedatangan gelombang di $x=5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model panas hiperbolik Cattaneo-Vernotte.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 4.E dan Subbab 7.E dalam satu perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang difusi $2\sqrt{\alpha t}$ adalah batas keras tempat suhu persis nol.</p>
  </details>
  <details>
  <summary><h3>B. Penghalusan versus pelestarian singularitas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keteraturan turunan solusi saat data awal memiliki lompatan atau sudut tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan nasib ketakterdiferensialan $\phi(x)$ di bawah operator panas dan operator gelombang.</p>
  <h4>Poin bahasan</h4><p>Panas langsung melicinkan ke $C^\infty$; gelombang membawa patahan di sepanjang garis karakteristik $x\pm ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keteraturan: panas bersifat <em>smoothing</em> ($C^\infty$ untuk $t\gt 0$), gelombang mempertahankan kelas keteraturan data awal (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan evolusi pulsa tangga atau segitiga pada kedua persamaan pada $t\gt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudut tajam pulsa segitiga pada dawai tetap tajam pada $t=5$ s, sedangkan profil suhu segitiga langsung melengkung mulus pada $t=0{,}01$ s. Latihan: tentukan posisi patahan pada gelombang untuk $f(x)=|x|$.</p>
  <h4>Batas Cakupan</h4><p>Redaman viskos pada gelombang (di luar cakupan) dapat mengubah keteraturan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 4.B dengan Subbab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan solusi gelombang pasti mulus untuk $t\gt 0$ seperti solusi panas.</p>
  </details>
  <details>
  <summary><h3>C. Pembalikan waktu dan determinisme mundur</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan memutar kembali proses fisik dari kondisi akhir ke kondisi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa persamaan gelombang reversibel sementara persamaan panas ireversibel.</p>
  <h4>Poin bahasan</h4><p>Gelombang invarian $t\to -t$; panas menjadi difusi mundur yang tak-terdefinisi baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Reversibilitas: $u_{tt}=c^2 u_{xx}$ simetris terhadap $t\to -t$, sedangkan $u_t=\alpha u_{xx}$ tidak (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan substitusi $\tau=-t$ pada masing-masing PDP dan periksa tanda koefisien turunan kedua ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari rekaman gelombang di $t=T$, kita dapat memulihkan posisi dan kecepatan awal di $t=0$ secara stabil; hal itu mustahil untuk panas tanpa regularisasi. Latihan: periksa apakah $u_t+cu_x=0$ reversibel.</p>
  <h4>Batas Cakupan</h4><p>Sistem nyata dengan gesekan dan entropi tetap ireversibel secara termodinamika.</p>
  <h4>Keterkaitan</h4><p>Merangkum Subbab 4.D dan Subbab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua PDP sama-sama stabil ketika diintegrasikan mundur secara numerik.</p>
  </details>
  <details>
  <summary><h3>D. Disipasi energi versus kekekalan energi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan evolusi fungsi kuadratik $\int u^2\,dx$ dan energi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan peluruhan energi $L^2$ pada panas dan mengontraskannya dengan energi tetap pada gelombang.</p>
  <h4>Poin bahasan</h4><p>Panas: $\frac{d}{dt}\int_0^L u^2\,dx = -2\alpha\int_0^L u_x^2\,dx \le 0$; Gelombang: $E(t)=E(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Disipasi panas Dirichlet: $\frac{d}{dt}\int_0^L u^2\,dx = -2\alpha\int_0^L u_x^2\,dx \le 0$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $u_t=\alpha u_{xx}$ dengan $u$, integralkan pada $[0,L]$, lalu integrasi parsial dengan $u(0,t)=u(L,t)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u(x,t)=e^{-\alpha\pi^2 t/L^2}\sin(\pi x/L)$, maka $\int_0^L u^2\,dx = \frac{L}{2}e^{-2\alpha\pi^2 t/L^2}$ turun monoton menuju $0$. Latihan: hitung $dE/dt$ untuk panas bersyarat Neumann nol.</p>
  <h4>Batas Cakupan</h4><p>Energi mekanis gelombang hanya kekal bila tidak ada redaman atau penggerak luar.</p>
  <h4>Keterkaitan</h4><p>Membandingkan energi panas terhadap energi mekanis Subbab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan definisi energi $L^2$ ($\int u^2$) dengan energi mekanis gelombang ($\frac{1}{2}\int(\mu u_t^2+T_0 u_x^2)$).</p>
  </details>
  <details>
  <summary><h3>E. Tabel perbandingan ringkas sifat inti</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks sintesis cepat enam kriteria utama antara panas dan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan sembarang masalah awal-batas linier 1D berdasarkan kriteria kecepatan rambat, energi, keteraturan, dan syarat awal.</p>
  <h4>Poin bahasan</h4><p>Orde waktu; jumlah syarat awal; kecepatan rambat; prinsip maksimum; keteraturan; reversibilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi PDP orde dua: parabolik ($B^2-4AC=0$) vs hiperbolik ($B^2-4AC\gt 0$) (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tabel 3 kolom (Kriteria, Panas, Gelombang) lalu uji pemahaman dengan kasus campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prinsip maksimum berlaku untuk panas homogen tetapi TIDAK berlaku untuk gelombang (gelombang dapat melampaui puncak awal saat bertumbukan). Latihan: uji dengan $u(x,t)=\sin(x)\cos(t)+\sin(x)\sin(t)$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan eliptik (Laplace, $B^2-4AC\lt 0$) diringkas terpisah di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung menuju tabel syarat lengkap di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklasifikasikan $u_{tt}-u_{xx}=0$ sebagai parabolik karena kedua sukunya berkoefisien $1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel syarat masalah panas dan gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengompilasi matriks syarat awal, syarat batas, dan kompatibilitas sudut agar setiap masalah awal-batas terdefinisi baik.</p>
  <details>
  <summary><h3>A. Klasifikasi syarat awal (IC)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kebutuhan data pada $t=0$ untuk kedua jenis PDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih dan memeriksa kelengkapan syarat awal bagi persamaan panas dan persamaan gelombang.</p>
  <h4>Poin bahasan</h4><p>Panas butuh $u(x,0)=\phi(x)$; gelombang butuh $u(x,0)=f(x)$ dan $u_t(x,0)=g(x)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat awal terdefinisi baik (<em>well-posed</em>) menuntut satu fungsi untuk panas dan dua fungsi untuk gelombang (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orde turunan waktu tertinggi PDP; jumlah syarat awal sama dengan orde tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: masalah $u_{tt}=9u_{xx}$ dengan hanya $u(x,0)=\sin x$ belum lengkap dan memiliki tak-hingga solusi. Latihan: tentukan syarat awal yang kurang untuk $u_{tt}=c^2 u_{xx}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas masalah nilai akhir mundur.</p>
  <h4>Keterkaitan</h4><p>Merangkum Subbab 2.C dan Subbab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan syarat $u_t(x,0)$ pada persamaan panas sehingga masalah menjadi <em>overdetermined</em>.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi syarat batas (BC)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel korespondensi fisik dan matematis untuk batas Dirichlet, Neumann, dan Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kondisi fisik ujung batang/dawai menjadi ekspresi syarat batas yang tepat.</p>
  <h4>Poin bahasan</h4><p>Dirichlet (suhu/posisi tetap); Neumann (ujung terisolasi/bebas); Robin (konveksi/pegas elastis).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas campuran/Robin umum: $a_0 u + b_0 u_x = h(t)$ di $x=0$ atau $x=L$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah fisika batas menetapkan nilai ($u$), kemiringan/fluks ($u_x$), atau kombinasi linier keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ujung batang terendam es $0\,^\circ\text{C}$ adalah Dirichlet $u(0,t)=0$, sedangkan ujung dawai diikat cincin bebas gesekan adalah Neumann $u_x(0,t)=0$. Latihan: klasifikasikan ujung dawai terpasang pada pegas berkonstanta $k_s$.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas periodik untuk cincin melingkar diulas singkat di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Digunakan ulang saat memodelkan batang (Bab 16) dan dawai gitar (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menukar makna fisik batas Neumann pada panas (terisolasi) dengan gelombang (ujung bebas).</p>
  </details>
  <details>
  <summary><h3>C. Syarat kompatibilitas di sudut domain</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi antara syarat awal dan syarat batas pada titik $(0,0)$ dan $(L,0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah data awal dan batas saling cocok pada sudut ruang-waktu $(0,0)$ dan $(L,0)$.</p>
  <h4>Poin bahasan</h4><p>Kompatibilitas orde nol $f(0)=h_0(0)$; kompatibilitas orde satu untuk gelombang ($g(0)=h_0'(0)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kompatibilitas Dirichlet di $x=0$: $\phi(0)=u(0,0^+)$ dan untuk solusi klasik gelombang $f''(0)=h_0''(0)/c^2$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi syarat awal di $x=0,L$ dan syarat batas di $t=0$, lalu bandingkan nilainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $u(x,0)=100$ tetapi $u(0,t)=0$, ada ketidaksesuaian lompat di $(0,0)$ yang dihaluskan panas namun menghasilkan gelombang kejut pada dawai. Latihan: cek kompatibilitas untuk $f(x)=x(1-x)$, $u(0,t)=u(1,t)=0$.</p>
  <h4>Batas Cakupan</h4><p>Ketidaksesuaian tetap dapat dianalisis sebagai solusi lemah.</p>
  <h4>Keterkaitan</h4><p>Mencegah interpretasi salah pada latihan Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidaksesuaian sudut saat mengklaim solusi bersifat klasik $C^2$ di seluruh $[0,L]\times[0,T]$.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan kriteria keunikan dan stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan syarat kecukupan agar masalah mempunyai solusi tunggal dan stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan tiga syarat Hadamard: keberadaan, keunikan, dan ketergantungan kontinu.</p>
  <h4>Poin bahasan</h4><p>Definisi <em>well-posed</em> Hadamard; keunikan energi untuk gelombang; prinsip maksimum untuk panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah <em>well-posed</em> menurut Hadamard memenuhi (1) eksistensi, (2) keunikan, dan (3) stabilitas kontinu terhadap data (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tanda difusivitas $\alpha\gt 0$, $c^2\gt 0$, jumlah IC/BC, dan kesesuaian tipe batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persamaan panas mundur $u_t=-\alpha u_{xx}$ gagal syarat ke-3 Hadamard sehingga <em>ill-posed</em>. Latihan: periksa apakah $u_t=\alpha u_{xx}$ dengan $u(0,t)=u(L,t)=0$ memenuhi ketiga syarat.</p>
  <h4>Batas Cakupan</h4><p>Bukti eksistensi umum dengan ruang Sobolev di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 4.D dan Subbab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan eksistensi otomatis menjamin stabilitas numerik.</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas model satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan asumsi fisis utama yang membatasi keterterapan model 1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan efek 2D/3D, konveksi permukaan, atau nonlinieritas memaksa perluasan model.</p>
  <h4>Poin bahasan</h4><p>Rasio aspek batang/dawai; gradien radial kecil; simpangan kecil; parameter material konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model 1D sah selama variasi lintang dapat diabaikan dibandingkan variasi sepanjang sumbu $x$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bilangan Biot permukaan, rasio diameter terhadap panjang $D/L$, serta gradien suhu ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat logam persegi tipis berukuran $1\,\text{m}\times 1\,\text{m}$ yang dipanaskan di satu sisi membutuhkan model 2D (Buku 35/36). Latihan: sebutkan dua faktor fisik nyata yang membuat dawai gitar meluruh nadanya.</p>
  <h4>Batas Cakupan</h4><p>Model 2D/3D penuh di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian konseptual sebelum Bab 13 (kesalahan umum) dan latihan (Bab 14–18).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus batang 1D untuk pelat lebar atau kubus pejal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum masalah panas gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kesalahan analitik paling sering muncul pada pengerjaan soal panas dan gelombang beserta cara mendeteksinya.</p>
  <details>
  <summary><h3>A. Menukar $\alpha$ dengan $c^2$ atau salah satuan</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kekeliruan koefisien difusivitas dan kuadrat kecepatan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran dimensi dan nilai numerik $\alpha$ vs $c^2$ dalam PDP dan solusinya.</p>
  <h4>Poin bahasan</h4><p>Dimensi $\alpha$ adalah $L^2 T^{-1}$, sedangkan dimensi $c^2$ adalah $L^2 T^{-2}$; akibatnya panas memakai skala difusi $\sqrt{4\alpha t}$ dan gelombang memakai skala rambat $ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan faktor ruang-waktu: difusi berskala $x \sim \sqrt{\alpha t}$, sedangkan gelombang berskala $x \sim ct$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lakukan uji dimensi pada setiap argumen fungsi eksponensial, trigonometrik, atau fungsi galat $\operatorname{erf}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menulis $e^{-x^2/(4\alpha^2 t)}$ salah secara dimensi karena $\alpha^2 t$ berdimensi $L^4/T$, bukan $L^2$. Latihan: cek dimensi $u(x,t)=f(x-c^2 t)$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada satuan SI konsisten.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan hitung pada Bab 14–17.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $c^2$ ke posisi $c$ di rumus d'Alembert.</p>
  </details>
  <details>
  <summary><h3>B. Lupa faktor $2$ atau $c$ pada rumus d'Alembert</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan koefisien yang membuat solusi gagal memenuhi syarat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji dan memperbaiki kesalahan faktor $1/2$ dan $1/(2c)$ dengan substitusi kembali ke $t=0$.</p>
  <h4>Poin bahasan</h4><p>Uji cepat $u(x,0)=f(x)$ dan $u_t(x,0)=g(x)$ menggunakan aturan Leibniz.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji awal d'Alembert: $\frac{1}{2}[f(x)+f(x)]=f(x)$ dan $\frac{1}{2c}[cg(x)-(-cg(x))]=g(x)$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $u(x,0)$ dan $u_t(x,0)$ secara eksplisit setelah selesai mengerjakan soal untuk menangkap faktor yang hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika lupa faktor $2$ pada suku integral, $u_t(x,0)=2g(x)\ne g(x)$ langsung ketahuan salah. Latihan: periksa rumus salah $u(x,t)=f(x-ct)+f(x+ct)+\frac{1}{c}\int_{x-ct}^{x+ct}g(s)\,ds$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada domain Cauchy dan perluasan ganjil/genap.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan di semua soal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan jawaban d'Alembert tanpa memeriksa syarat awal $u(x,0)$ dan $u_t(x,0)$.</p>
  </details>
  <details>
  <summary><h3>C. Salah tanda perluasan ganjil atau genap</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebingungan tanda pantulan di batas $x=0$ pada domain setengah-tak-hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran tanda pantulan dengan mengevaluasi $u(0,t)$ atau $u_x(0,t)$.</p>
  <h4>Poin bahasan</h4><p>Perluasan ganjil memenuhi $u(0,t)=0$; perluasan genap memenuhi $u_x(0,t)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji batas cepat: $u(0,t)=\frac{1}{2}[f(ct)+f_{\text{ext}}(-ct)] + \frac{1}{2c}\int_{-ct}^{ct}g_{\text{ext}}(s)\,ds$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $x=0$ untuk Dirichlet (harus nol identik) atau hitung $u_x(0,t)$ untuk Neumann (harus nol identik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $f_{\text{ext}}(-ct)=+f(ct)$ pada ujung tetap, diperoleh $u(0,t)=f(ct)\ne 0$, menandakan salah pakai perluasan genap. Latihan: uji tanda integral $\int_{-ct}^{ct}g_{\text{ganjil}}(s)\,ds$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk pantulan di $x=0$ pada $[0,\infty)$.</p>
  <h4>Keterkaitan</h4><p>Mengamankan evaluasi batas pada Bab 9 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membuat $f$ ganjil tetapi membiarkan $g$ genap pada ujung tetap yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Menerapkan prinsip maksimum pada gelombang</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan umum mengira amplitudo dawai tak dapat melampaui puncak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi contoh tandingan yang membuktikan gelombang melanggar prinsip maksimum.</p>
  <h4>Poin bahasan</h4><p>Superposisi konstruktif dua pulsa; kontribusi energi kinetik awal $g(x)\ne 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gelombang $u_{tt}=c^2 u_{xx}$ tidak memenuhi prinsip maksimum (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan contoh $f=0$ dan $g(x)=\sin x$: pada $t=0$ semua nilai $u=0$, namun pada $t=\pi/(2c)$, $u(\pi/2,t)=1/c \gt  0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua pulsa setinggi $0{,}5$ m yang berjalan saling mendekat menjumlah menjadi $1{,}0$ m sesaat saat berpapasan. Latihan: cari nilai maksimum $u$ untuk $f(x)=0, g(x)=2\cos x, c=1$.</p>
  <h4>Batas Cakupan</h4><p>Prinsip maksimum tetap sah bagi persamaan panas homogen (Subbab 4.C).</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan Bab 4 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membatasi $|u(x,t)|\le \max|f(x)|$ tanpa menghitung pengaruh kecepatan awal $g$.</p>
  </details>
  <details>
  <summary><h3>E. Membalik tanda waktu persamaan panas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menyalin trik $t\to -t$ dari gelombang ke panas merusak kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara aljabar pertumbuhan tak-terbatas mode frekuensi tinggi bila $t\lt 0$ pada persamaan panas.</p>
  <h4>Poin bahasan</h4><p>Faktor $e^{-\alpha k^2 t}$ menjadi $e^{+\alpha k^2 |t|}$; sifat <em>ill-posed</em> Hadamard.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t\lt 0$, faktor amplifikasi mode gelombang $k$ pada persamaan panas adalah $e^{\alpha k^2 |t|} \to \infty$ saat $k\to\infty$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $e^{\alpha k^2 |t|}$ untuk dua nilai $k$ berbeda guna menunjukkan ledakan super-eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\alpha=1, t=-0{,}1$, mode $k=10$ menguat sebesar $e^{10}\approx 22026$, sedangkan mode $k=20$ menguat sebesar $e^{40}\approx 2{,}35\times 10^{17}$. Latihan: hitung amplifikasi pada $t=-0{,}01, k=50$.</p>
  <h4>Batas Cakupan</h4><p>Masalah difusi mundur terregularisasi berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Subbab 4.D dan Subbab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan panas memiliki simetri waktu karena ditulis mirip persamaan gelombang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan persamaan panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima rangkaian soal latihan bertahap untuk menguji penguasaan kernel Gaussian, fungsi galat, keadaan mantap, dan prinsip maksimum.</p>
  <details>
  <summary><h3>A. Evaluasi kernel Gaussian dan pulsa awal</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan numerik solusi fundamental $G(x,t)$ pada beberapa titik ruang-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $G(x,t)$ dan memeriksa lebar penyebaran pulsa terhadap waktu.</p>
  <h4>Poin bahasan</h4><p>Substitusi $x,t,\alpha$ ke $G(x,t)$; sifat pelebaran $\sigma=\sqrt{2\alpha t}$; penurunan tinggi puncak proporsional $t^{-1/2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar deviasi difusi Gaussian: $\sigma(t) = \sqrt{2\alpha t}$ sehingga $G(x,t)=\frac{1}{\sigma\sqrt{2\pi}}e^{-x^2/(2\sigma^2)}$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\sqrt{4\pi\alpha t}$, hitung eksponen $-x^2/(4\alpha t)$, lalu kalikan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\alpha=1$, $G(0,1)=0{,}282095$ dan $G(0,4)=0{,}141047$ (turun tepat setengah saat $t$ naik $4\times$). Latihan: hitung $G(0,9)$ dan $G(3,9)$ untuk $\alpha=1$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada garis real penuh $\mathbb{R}$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 2.E dan Subbab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira tinggi puncak turun seperti $1/t$ alih-alih $1/\sqrt{t}$.</p>
  </details>
  <details>
  <summary><h3>B. Solusi setengah-tak-hingga dengan fungsi galat</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan pemanasan mendadak pada ujung batang sangat panjang memakai $\operatorname{erfc}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi suhu batang setengah-tak-hingga $u(x,t)=T_0+(T_s-T_0)\operatorname{erfc}(x/\sqrt{4\alpha t})$.</p>
  <h4>Poin bahasan</h4><p>Fungsi galat komplementer $\operatorname{erfc}(z)=1-\operatorname{erf}(z)$; nilai baku $z=0{,}5; 1{,}0; 1{,}5; 2{,}0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi setengah-tak-hingga: $u(x,t)=T_0+(T_s-T_0)\operatorname{erfc}\!\left(\frac{x}{\sqrt{4\alpha t}}\right)$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $z=x/\sqrt{4\alpha t}$, baca $\operatorname{erfc}(z)$ dari tabel, lalu interpolasi antara $T_0$ dan $T_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang bersuhu awal $T_0=20\,^\circ\text{C}$ disentuhkan sumber $T_s=120\,^\circ\text{C}$ di $x=0$. Saat $z=0{,}5$ ($\operatorname{erfc}(0{,}5)\approx 0{,}4795$), suhu $u=20+100(0{,}4795)=67{,}95\,^\circ\text{C}$. Latihan: hitung suhu saat $z=1{,}0$ ($\operatorname{erfc}(1{,}0)\approx 0{,}1573$).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah selama ujung jauh $x=L$ belum terpengaruh signifikan.</p>
  <h4>Keterkaitan</h4><p>Memperluas konvolusi Cauchy (Bab 4) ke geometri setengah-tak-hingga.</p>
  <h4>Kesalahan umum</h4><p>Menukar $\operatorname{erf}$ dan $\operatorname{erfc}$ sehingga suhu ujung $x=0$ terbaca $T_0$ bukan $T_s$.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan profil keadaan mantap campuran</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian masalah keadaan mantap Dirichlet, Neumann, dan Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung profil suhu $v(x)$ dan fluks kalor $q$ untuk berbagai kombinasi syarat batas ujung.</p>
  <h4>Poin bahasan</h4><p>Integrasi $v''=0$; sistem linier untuk konstanta integrasi; verifikasi fluks.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan mantap homogen: $v(x)=c_1 x + c_2$ dengan $q=-kc_1$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kedua syarat batas pada $v(x)=c_1x+c_2$, selesaikan $c_1,c_2$, lalu periksa apakah tanda fluks masuk akal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $v(0)=80\,^\circ\text{C}$ dan $v'(1)=-20\,\text{K/m}$ memberi $c_1=-20, c_2=80$, sehingga $v(x)=80-20x$ dan $v(1)=60\,^\circ\text{C}$. Latihan: selesaikan $v(0)=100$ dan $-kv'(1)=h(v(1)-25)$ untuk $k=h=5$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa sumber internal maupun ketergantungan waktu batas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat $v'(1)=-20$ berarti $v(1)=-20$.</p>
  </details>
  <details>
  <summary><h3>D. Penerapan prinsip maksimum pada estimasi suhu</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembatasan rentang suhu tanpa menghitung solusi eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas dan bawah ketat untuk solusi panas homogen pada $[0,L]\times[0,T]$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi ekstremum pada $t=0$, $x=0$, dan $x=L$; pembandingan dua data awal berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas prinsip maksimum: $\min_{\Gamma_T} u \le u(x,t) \le \max_{\Gamma_T} u$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar semua fungsi pada batas parabolik $\Gamma_T$, hitung ekstremum masing-masing, lalu ambil nilai global.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $u(x,0)=50+25\sin(\pi x)$, $u(0,t)=50$, $u(1,t)=20$, maka $20\le u(x,t)\le 75$ untuk semua $x\in[0,1], t\ge 0$. Latihan: tentukan batas untuk $u(x,0)=x(1-x)$ dan $u(0,t)=u(1,t)=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila terdapat sumber panas $Q(x,t)\ne 0$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai suhu batas samping saat mengambil minimum atau maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Latihan batang dengan sumber kalor konstan</h3></summary>
  <p><strong>Catatan:</strong> Mencari suhu puncak dan pergeseran profil akibat pemanasan internal seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $v''(x)=-Q_0/k$ dan menentukan lokasi serta besar suhu maksimumnya.</p>
  <h4>Poin bahasan</h4><p>Solusi kuadratik; syarat batas tak-simetris; uji turunan pertama dan kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum bersumber konstan: $v(x)=-\frac{Q_0}{2k}x^2+c_1x+c_2$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi batas untuk $c_1,c_2$, cari $x^*$ dengan $v'(x^*)=0$, periksa apakah $x^*\in(0,L)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $v''=-4$, $v(0)=0$, $v(1)=1$ menghasilkan $v(x)=-2x^2+3x$ dengan puncak di $x^*=0{,}75$ bernilai $v(0{,}75)=1{,}125\,^\circ\text{C}$. Latihan: cari suhu puncak bila $v''=-10$, $v(0)=2$, $v(1)=2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk keadaan mantap 1D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda positif pada suku $+\frac{Q_0}{2k}x^2$ padahal pemanasan internal membuat kurva cekung ke bawah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan persamaan gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan evaluatif pada rumus d'Alembert, energi mekanis, wilayah ketergantungan, dan pantulan batas.</p>
  <details>
  <summary><h3>A. Evaluasi d'Alembert pada pulsa segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai simpangan eksak pada berbagai titik dan waktu untuk pulsa terpotong-potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi $u(x,t)$ menggunakan rumus d'Alembert pada pulsa segitiga yang dilepas dari diam.</p>
  <h4>Poin bahasan</h4><p>Definisi $f(x)=\max(0, 1-|x|)$ dan $g(x)=0$; pergeseran $x-ct$ dan $x+ct$; penjumlahan nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pulsa segitiga standar: $f(x)=1-|x|$ untuk $|x|\le 1$, dan $0$ untuk $|x|\gt 1$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai argumen $x-ct$ dan $x+ct$, evaluasi $f$ di masing-masing titik, lalu rata-ratakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $c=2$, pada $(x,t)=(1,1/2)$, $x-ct=0$ dan $x+ct=2$, sehingga $u(1,1/2)=\frac{1}{2}[f(0)+f(2)]=\frac{1}{2}(1+0)=0{,}5$. Latihan: hitung $u(0,1/4)$ dan $u(2,1)$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dawai tak-terbatas $\mathbb{R}$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7 dan Subbab 8.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah $x\pm ct$ masih berada di dalam dukungan $[-1,1]$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung energi total dawai bergetar</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kekekalan energi dengan menghitung $E(0)$ dan $E(t)$ secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung integral energi kinetik dan potensial untuk mode berdiri maupun pulsa berjalan.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $K(t)=\frac{1}{2}\int \mu u_t^2\,dx$ dan $P(t)=\frac{1}{2}\int T_0 u_x^2\,dx$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi gelombang: $E = \frac{1}{2}\int \left(\mu u_t^2 + T_0 u_x^2\right)dx$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan $u_t$ dan $u_x$, integralkan kuadratnya pada seluruh dukungan, lalu jumlahkan $K+P$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk pulsa segitiga $f(x)=1-|x|$ di $[-1,1]$ dengan $g=0$, $f'(x)=\pm 1$ sehingga $E(0)=\frac{1}{2}\int_{-1}^1 T_0(1)^2\,dx = T_0$. Latihan: hitung energi total untuk $f(x)=0$, $g(x)=2$ pada $[-1,1]$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan $u_x$ kuadrat-terintegralkan pada domainnya.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi Subbab 6.C dan 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi kinetik nol di semua waktu jika $g(x)=0$ pada saat awal $t=0$.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan wilayah ketergantungan</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemetaan interval sumber data awal untuk titik pengamatan $(x_0,t_0)$ tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung interval $[x_0-ct_0, x_0+ct_0]$ dan waktu tempuh minimum gangguan dari sumber ke pengamat.</p>
  <h4>Poin bahasan</h4><p>Ujung interval $x_0\pm ct_0$; waktu tiba pertama $t_{\text{tiba}}=\text{jarak}/c$; kasus batas pantul.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval ketergantungan Cauchy: $I(x_0,t_0) = [x_0-ct_0, x_0+ct_0]$ (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $ct_0$, lalu bentuk selang $[x_0-ct_0, x_0+ct_0]$ dan periksa apakah dukungan data awal memotong selang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gangguan di $[-2,2]$ dengan $c=5$ m/s pertama kali memengaruhi $x_0=12$ m pada $t=(12-2)/5=2$ s. Latihan: tentukan interval ketergantungan titik $(3,4)$ bila $c=1{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Pada domain setengah garis $[0,\infty)$, segmen negatif dipantulkan ke $[0,ct_0-x_0]$.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak ke pusat pulsa bukan ke tepi terdekat dukungan pulsa.</p>
  </details>
  <details>
  <summary><h3>D. Pantulan pulsa pada ujung tetap $x=0$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal evaluasi d'Alembert pada domain setengah-tak-hingga bersyarat Dirichlet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $u(x,t)$ sebelum dan sesudah pantulan untuk $u(0,t)=0$ dengan perluasan ganjil.</p>
  <h4>Poin bahasan</h4><p>Uji $x-ct\lt 0$; substitusi $-f(ct-x)$; tanda integral $\int_{ct-x}^{x+ct}g(s)\,ds$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ujung tetap ($x\lt ct$): $u(x,t)=\frac{1}{2}[f(x+ct)-f(ct-x)]+\frac{1}{2c}\int_{ct-x}^{x+ct}g(s)\,ds$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dulu tanda $x-ct$; jika negatif, gunakan rumus pantulan ganjil dan cek bahwa $u(0,t)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f(x)=e^{-(x-2)^2}$, $g=0$, $c=1$, pada $(x,t)=(1,3)$ diperoleh $u(1,3)=\frac{1}{2}[f(4)-f(2)]=\frac{1}{2}(e^{-4}-1)\approx -0{,}4908$. Latihan: hitung $u(2,2)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu batas di $x=0$; domain $[0,L]$ dibahas pada Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Subbab 9.A dan 9.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis $f(ct-x)$ dengan tanda plus alih-alih minus.</p>
  </details>
  <details>
  <summary><h3>E. Pantulan pulsa pada ujung bebas $x=0$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal evaluasi d'Alembert bersyarat Neumann $u_x(0,t)=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $u(x,t)$ termasuk lonjakan amplitudo sesaat di $x=0$ menggunakan perluasan genap.</p>
  <h4>Poin bahasan</h4><p>Uji $x-ct\lt 0$; substitusi $+f(ct-x)$; evaluasi di titik batas $x=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ujung bebas ($x\lt ct$): $u(x,t)=\frac{1}{2}[f(x+ct)+f(ct-x)]+\frac{1}{2c}\left(\int_0^{x+ct}+\int_0^{ct-x}\right)g(s)\,ds$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tanda $x-ct$, substitusi perluasan genap, lalu periksa simetri terhadap $x=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan $f(x)=e^{-(x-2)^2}$, $g=0$, $c=1$, di $(x,t)=(1,3)$ diperoleh $u(1,3)=\frac{1}{2}[f(4)+f(2)]=\frac{1}{2}(e^{-4}+1)\approx 0{,}5092$. Latihan: hitung simpangan puncak di ujung $x=0$ saat $t=2$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa massa ujung dan tanpa gesekan.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Subbab 9.B dan 9.D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\int_{ct-x}^{x+ct}g(s)\,ds$ alih-alih menjumlahkan integral dari $0$ ke $ct-x$ dan $0$ ke $x+ct$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita pendinginan batang logam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori persamaan panas pada skenario teknik nyata pendinginan batang tembaga, aluminium, dan baja.</p>
  <details>
  <summary><h3>A. Pemodelan fisik batang tiga logam</h3></summary>
  <p><strong>Catatan:</strong> Menyusun parameter awal yang seragam untuk membandingkan tembaga, aluminium, dan baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan deskripsi soal cerita pendinginan batang $L=1$ m menjadi masalah nilai awal-batas yang lengkap.</p>
  <h4>Poin bahasan</h4><p>Panjang $L=1$ m; suhu awal seragam $100\,^\circ\text{C}$; ujung direndam es $0\,^\circ\text{C}$; difusivitas tiga logam.</p>
  <h4>Definisi &amp; notasi</h4><p>Difusivitas standar: $\alpha_{\text{Cu}}=1{,}11\times 10^{-4}$, $\alpha_{\text{Al}}=9{,}70\times 10^{-5}$, $\alpha_{\text{baja}}=1{,}20\times 10^{-5}\,\text{m}^2/\text{s}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis PDP, syarat batas $u(0,t)=u(1,t)=0$, syarat awal $u(x,0)=100$, dan daftar parameter $\alpha$ dalam satuan SI.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketiga batang memiliki konstanta waktu fundamental berturut-turut $\tau_1\approx 912{,}80$ s (Cu), $1044{,}55$ s (Al), dan $8443{,}43$ s (baja). Latihan: tuliskan model bila suhu es diganti air $20\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Menghiraukan kehilangan panas konveksi dari sisi lateral batang.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus terpadu yang memakai Subbab 1.D dan 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja mendingin paling cepat karena kapasitas kalor jenisnya lebih kecil dari aluminium tanpa melihat $k$.</p>
  </details>
  <details>
  <summary><h3>B. Fluks kalor keluar pada ujung batang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju pelepasan panas melalui kedua ujung yang dijaga dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum Fourier di $x=0$ dan $x=L$ untuk menaksir fluks kalor ke penangas es.</p>
  <h4>Poin bahasan</h4><p>Tanda fluks di ujung kiri ($q(0,t)\lt 0$, keluar ke kiri) dan kanan ($q(L,t)\gt 0$, keluar ke kanan).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks keluar total per satuan luas: $q_{\text{total}}(t) = k[u_x(0,t) - u_x(L,t)]$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien $u_x$ pada mode dasar di $x=0$ dan $x=L$, kalikan dengan $k$, lalu jumlahkan kontribusi kedua ujung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada profil mode dasar $u_1=B_1 e^{-t/\tau_1}\sin(\pi x/L)$, gradien di $x=0$ bernilai $\frac{\pi}{L}B_1 e^{-t/\tau_1}$, sehingga fluks meluruh eksponensial dengan konstanta $\tau_1$. Latihan: hitung perbandingan fluks pada $t=\tau_1$ terhadap $t=0$ (mode dasar).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi mode dasar tidak menangkap lonjakan fluks awal sesaat pada $t\to 0^+$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 1.B ke aplikasi teknik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $u_x(0,t)+u_x(L,t)$ yang justru menghasilkan nol karena simetri.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran suhu ke keadaan mantap tak-nol</h3></summary>
  <p><strong>Catatan:</strong> Menangani soal cerita dengan kedua ujung berada pada suhu kamar atau berbeda suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah suhu ruangan $T_1, T_2$ menjadi koordinat suhu berlebih $w(x,t)=u(x,t)-v(x)$.</p>
  <h4>Poin bahasan</h4><p>Pemodelan batang yang satu ujungnya $100\,^\circ\text{C}$ dan ujung lainnya $20\,^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu berlebih: $w(x,t) = u(x,t) - \left(T_1 + \frac{T_2-T_1}{L}x\right)$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $v(x)$, hitung suhu awal relatif $w(x,0)$, lalu gunakan peluruhan eksponensial untuk menaksir pendekatan ke $v(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang $L=1$ m bersuhu awal $100\,^\circ\text{C}$ dengan ujung kiri $100\,^\circ\text{C}$ dan ujung kanan $20\,^\circ\text{C}$ memiliki $v(x)=100-80x$ sehingga suhu tengah akhirnya adalah $60\,^\circ\text{C}$. Latihan: hitung suhu tengah akhir jika ujung kiri $80\,^\circ\text{C}$ dan ujung kanan $40\,^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk batas konstan sepanjang proses pendinginan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Subbab 10.D pada soal cerita nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluruhan $u(x,t)$ langsung ke $0\,^\circ\text{C}$ padahal suhu akhir adalah $v(x)$.</p>
  </details>
  <details>
  <summary><h3>D. Validitas asumsi isolasi samping</h3></summary>
  <p><strong>Catatan:</strong> Menguji kapan model 1D tetap akurat jika batang logam terpapar udara ruangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi fisik yang membuat kehilangan kalor lateral dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Bandingkan laju konduksi aksial vs konveksi lateral; isolasi termal; durasi singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konveksi lateral terhadap konduksi aksial berskala $\sim \frac{h P L^2}{k A}$ dengan keliling $P$ dan luas $A$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung skala konduksi $kA/L$ dan konveksi $hPL$ untuk memeriksa apakah efek samping kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang logam tipis berisolasi wol memiliki $h$ efektif sangat kecil sehingga model 1D akurat sepanjang pengamatan. Latihan: jelaskan efek penambahan suku $-\gamma(u-T_\infty)$ pada laju pendinginan batang tak-terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap sirip pendingin 2D berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan batas validitas Subbab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model 1D terisolasi pada kawat tipis terbuka di ruang berangin selama berjam-jam.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi energi termal tersisa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa banyak energi kalor yang masih tersimpan di dalam batang terhadap kondisi mantap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegralkan $c_p\rho A w(x,t)$ untuk mengetahui sisa energi termal yang belum dilepaskan.</p>
  <h4>Poin bahasan</h4><p>Energi sisa $E_{\text{sisa}}(t)=\int_0^L c_p\rho A w(x,t)\,dx$; peluruhan eksponensial mode dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi sisa mode dasar: $E_1(t) = c_p\rho A B_1 \frac{2L}{\pi} e^{-t/\tau_1}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan $\sin(\pi x/L)$ pada $[0,L]$ menghasilkan $2L/\pi$, lalu kalikan dengan $c_p\rho A B_1 e^{-t/\tau_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $t=\tau_1$, sekitar $36{,}8\%$ energi mode dasar masih tersisa, sedangkan $63{,}2\%$ telah dibuang ke penangas dingin. Latihan: hitung fraksi energi mode dasar yang sudah dibuang pada $t=2\tau_1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung kontribusi mode dasar $n=1$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis waktu target pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi total meluruh dengan $e^{-2t/\tau_1}$ seperti energi kuadratik $L^2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir waktu pendinginan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan aturan praktis penaksiran waktu pendinginan $t_{90}$, $t_{99}$, pengaruh panjang batang, dan sensitivitas parameter.</p>
  <details>
  <summary><h3>A. Aturan waktu $t_{90}$ dan $t_{99}$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah konstanta waktu $\tau_1$ menjadi waktu praktis untuk mencapai $90\%$ atau $99\%$ pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus $t_{90}=\tau_1\ln 10$ dan $t_{99}=\tau_1\ln 100$ serta menghitung nilainya bagi tiga logam.</p>
  <h4>Poin bahasan</h4><p>Syarat $e^{-t/\tau_1}=0{,}10$ dan $0{,}01$; faktor $\ln 10\approx 2{,}3026$ dan $\ln 100\approx 4{,}6052$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pendinginan $90\%$: $t_{90} = \tau_1 \ln 10 \approx 2{,}303\,\frac{L^2}{\alpha\pi^2}$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\tau_1$, kalikan $\ln(1/\varepsilon)$ untuk menyisakan fraksi suhu berlebih $\varepsilon$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk batang $L=1$ m, $t_{90}$ adalah $2101{,}81$ s ($35{,}03$ menit) untuk tembaga, $2405{,}16$ s ($40{,}09$ menit) untuk aluminium, dan $19441{,}72$ s ($324{,}03$ menit) untuk baja. Latihan: hitung $t_{99}$ untuk tembaga $L=1$ m.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi mode dasar menganggap suhu awal mendekati profil sinus pertama.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil Subbab 10.B dan 16.A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis $10$ alih-alih logaritma natural $\ln$.</p>
  </details>
  <details>
  <summary><h3>B. Dampak kuadratik panjang batang $L$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa menggandakan panjang batang memperlambat pendinginan empat kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek penskalaan $L\to \lambda L$ terhadap waktu pendinginan $t_{90}$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\tau_1 \propto L^2$; perbandingan batang $0{,}5$ m, $1$ m, dan $2$ m.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum penskalaan difusi: $t_{90}(\lambda L) = \lambda^2 t_{90}(L)$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan waktu pendinginan referensi dengan kuadrat rasio panjang $(L_{\text{baru}}/L_{\text{lama}})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batang baja $L=0{,}5$ m hanya memerlukan $t_{90}=19441{,}72 / 4 \approx 4860{,}43$ s ($81{,}01$ menit), jauh lebih cepat dari $324{,}03$ menit untuk $1$ m. Latihan: berapa panjang batang tembaga agar memiliki $t_{90}$ sama dengan baja $L=1$ m?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila kedua ujung dijaga tetap dan sisi samping terisolasi.</p>
  <h4>Keterkaitan</h4><p>Memperkuat arti bilangan Fourier pada Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu pendinginan berbanding lurus dengan $L$ pangkat satu.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi ketelitian aproksimasi satu suku</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa jauh nilai $t_{90}$ satu suku menyimpang dari solusi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir besarnya koreksi mode ke-3 ($n=3$) terhadap estimasi satu suku pada data awal konstan.</p>
  <h4>Poin bahasan</h4><p>Amplitudo Fourier untuk data konstan ($B_n \propto 1/n$); faktor redaman mode ke-3 sebesar $e^{-9t/\tau_1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $t=t_{90}=\tau_1\ln 10$, mode ke-3 teredam sebesar $e^{-9\ln 10} = 10^{-9}$, jauh di bawah galat praktis (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $e^{-9t/\tau_1}$ terhadap $e^{-t/\tau_1}$ untuk memeriksa dominasi mode dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $t=\tau_1$, mode ke-3 hanya bernilai $e^{-9}\approx 1{,}23\times 10^{-4}$ dibanding $e^{-1}\approx 0{,}3679$ untuk mode pertama. Latihan: hitung rasio redaman mode ke-3 terhadap mode ke-1 pada $t=0{,}5\tau_1$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk eksplisit koefisien $B_n=\frac{4T_0}{n\pi}$ hanya dikutip; penurunan penuh berada di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi keandalan aturan $t_{90}$ di Subbab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Mengkhawatirkan mode tinggi pada waktu $t\gt \tau_1$ padahal mode tersebut sudah lenyap secara eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas terhadap ketidakpastian $\alpha$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagaimana galat pengukuran difusivitas termal $\alpha$ memengaruhi prediksi $t_{90}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus perambatan galat relatif $|\Delta t_{90}/t_{90}| = |\Delta\alpha/\alpha|$.</p>
  <h4>Poin bahasan</h4><p>Diferensial logaritmik dari $t_{90} = C/\alpha$; rentang prediksi bawah dan atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas relatif: $\frac{dt_{90}}{t_{90}} = -\frac{d\alpha}{\alpha}$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan nilai $\alpha_{\min}$ untuk batas atas waktu pendinginan dan $\alpha_{\max}$ untuk batas bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\alpha_{\text{baja}}$ memiliki ketidakpastian $\pm 10\%$, maka $t_{90}=324{,}03$ menit dapat bergeser antara $294{,}57$ hingga $360{,}03$ menit. Latihan: hitung rentang $t_{90}$ bila $L$ memiliki ketidakpastian $\pm 2\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ketergantungan suhu $\alpha(T)$ selama rentang pendinginan besar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan disiplin ketidakpastian rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ketidakpastian $\pm 2\%$ pada $L$ hanya menghasilkan $\pm 2\%$ pada $t_{90}$ (sebenarnya $\pm 4\%$).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan cepat taksiran analitik dan batas desain</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kerja lima langkah bagi insinyur untuk menaksir waktu pendinginan batang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist desain waktu pendinginan mulai dari data awal hingga verifikasi batas validitas 1D.</p>
  <h4>Poin bahasan</h4><p>Langkah: (1) tentukan $\alpha, L$; (2) hitung $\tau_1$; (3) hitung $t_{90}$; (4) cek rasio aspek & isolasi; (5) cek rentang ketidakpastian.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan waktu desain: $t_{90} = 2{,}3026\,\tau_1$ dan $t_{99} = 4{,}6052\,\tau_1$ (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan lima langkah berurutan pada setiap kasus baru dan dokumentasikan seluruh asumsi fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memanaskan atau mendinginkan batang aluminium $L=0{,}4$ m hingga $90\%$ selesai, $\tau_1=1044{,}55\times 0{,}16\approx 167{,}13$ s sehingga $t_{90}\approx 384{,}83$ s ($6{,}41$ menit). Latihan: hitung waktu $99\%$ pendinginan batang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pendinginan radiasi suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus panas (Bab 16–17) sebelum studi kasus gelombang dawai gitar (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan satu angka waktu presisi tinggi tanpa mencantumkan asumsi batas dan ketidakpastian material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus getaran dawai gitar</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan persamaan gelombang, kecepatan rambat, harmonik, posisi petikan, dan pantulan ujung tetap pada dawai gitar nyata.</p>
  <details>
  <summary><h3>A. Parameter fisik dawai gitar standar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan data terukur panjang skala, tegangan, dan rapat massa linier dawai gitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun model awal-batas gelombang 1D untuk dawai gitar berpanjang skala $L=0{,}65$ m.</p>
  <h4>Poin bahasan</h4><p>Panjang skala $L=0{,}65$ m; tegangan $T=70$ N; rapat massa linier $\mu\approx 4{,}0\times 10^{-4}\,\text{kg/m}$; ujung tetap di <em>nut</em> dan <em>bridge</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Model dawai gitar: $u_{tt}=c^2 u_{xx}$ pada $(0,L)$ dengan $u(0,t)=u(L,t)=0$ dan $c=\sqrt{T/\mu}$ (Haberman, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh ukuran ke SI, verifikasi syarat batas Dirichlet di kedua ujung, lalu hitung $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $T=70$ N dan $\mu=4{,}0\times 10^{-4}\,\text{kg/m}$, diperoleh $c=\sqrt{70/0{,}0004}\approx 418{,}33$ m/s. Latihan: hitung $\mu$ eksak agar dawai menghasilkan nada E4 ($329{,}63$ Hz) pada $L=0{,}65$ m, $T=70$ N (jawaban: $3{,}812\times 10^{-4}$ kg/m).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kekakuan lentur dawai baja dan kehilangan energi ke udara.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan model dawai Bab 5–6 ke sistem musik nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai panjang total dawai termasuk bagian di belakang <em>nut</em> alih-alih panjang skala getar $L$.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi dasar dan nada <em>open string</em></h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan gelombang $c$ dan panjang $L$ dengan frekuensi nada dasar $f_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung $f_1=\frac{1}{2L}\sqrt{T/\mu}$ serta pengaruh penekanan <em>fret</em>.</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang fundamental $\lambda_1=2L$; rumus $f_1=c/(2L)$; rasio penekanan fret ke-12 ($L\to L/2\Rightarrow 2f_1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi fundamental dawai: $f_1 = \frac{c}{2L} = \frac{1}{2L}\sqrt{\frac{T}{\mu}}$ (Hz) (Boyce, DiPrima, &amp; Meade, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $c$ dan $L$ ke $f_1=c/(2L)$; untuk menaikkan nada satu oktaf, bagi $L$ dengan $2$ atau naikkan $T$ sebesar $4\times$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $c=418{,}33$ m/s dan $L=0{,}65$ m, $f_1=418{,}33/(1{,}30)\approx 321{,}79$ Hz. Menekan fret ke-12 ($L=0{,}325$ m) menaikkan nada menjadi $643{,}58$ Hz (satu oktaf). Latihan: berapa kenaikan tegangan untuk menaikkan $f_1$ dari $321{,}79$ Hz ke $329{,}63$ Hz?</p>
  <h4>Batas Cakupan</h4><p>Abaikan pergeseran tegangan kecil akibat penekanan fret.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung rumus kecepatan $c$ dari Subbab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $\lambda_1=L$ sehingga frekuensi meleset faktor $2$.</p>
  </details>
  <details>
  <summary><h3>C. Deret harmonik dan warna suara (<em>timbre</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan mengapa nada gitar terdengar kaya akibat superposisi kelipatan frekuensi $f_n=nf_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi harmonik kedua, ketiga, dan seterusnya beserta letak simpulnya.</p>
  <h4>Poin bahasan</h4><p>Harmonik $f_n=n f_1$; panjang gelombang $\lambda_n=2L/n$; simpul (<em>nodes</em>) pada $x=kL/n$.</p>
  <h4>Definisi &amp; notasi</h4><p>Deret harmonik dawai ideal: $f_n = n f_1 = \frac{n}{2L}\sqrt{\frac{T}{\mu}}$ untuk $n=1,2,3,\dots$ (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan frekuensi dasar $f_1$ dengan bilangan bulat $n$ dan tandai lokasi simpul pada dawai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $f_1=321{,}79$ Hz, harmonik ke-2 adalah $643{,}58$ Hz (simpul di $x=L/2$) dan harmonik ke-3 adalah $965{,}38$ Hz (simpul di $x=L/3, 2L/3$). Latihan: tentukan harmonik mana yang hilang jika dawai dipetik tepat di tengah $x=L/2$.</p>
  <h4>Batas Cakupan</h4><p>Dawai nyata sedikit <em>inharmonic</em> akibat kekakuan lentur.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan frekuensi mode berdiri dengan pantulan periodik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua harmonik memiliki amplitudo sama besar tanpa bergantung posisi petikan.</p>
  </details>
  <details>
  <summary><h3>D. Efek posisi petikan pada gelombang berjalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif dan geometris pengaruh lokasi petikan $x_p$ terhadap bentuk gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bagaimana petikan di dekat <em>bridge</em> vs tengah dawai memengaruhi kecerahan suara.</p>
  <h4>Poin bahasan</h4><p>Petikan di $x=L/2$ menghilangkan harmonik genap; petikan dekat <em>bridge</em> menghasilkan pulsa tajam kaya harmonik tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil awal petikan segitiga di $x_p\in(0,L)$ dengan tinggi $h$ memiliki kemiringan $h/x_p$ dan $-h/(L-x_p)$ (Farlow, 1993).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan simetri pulsa terhadap titik tengah $L/2$ dan rasio jarak $x_p/L$ untuk menilai konten frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: petikan di $x_p=L/4$ menghilangkan harmonik kelipatan $4$ ($n=4,8,12,\dots$). Latihan: jelaskan secara geometris mengapa memetik tepat di $x=L/3$ meredam harmonik ke-3.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksplisit koefisien deret Fourier petikan berada di Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri pulsa segitiga (Bab 8) ke suara instrumen.</p>
  <h4>Kesalahan umum</h4><p>Menyangka lokasi petikan hanya memengaruhi keras-pelan bunyi, bukan warna nadanya.</p>
  </details>
  <details>
  <summary><h3>E. Pantulan periodik di <em>nut</em> dan <em>bridge</em></h3></summary>
  <p><strong>Catatan:</strong> Melacak dua gelombang berjalan berlawanan arah yang memantul bolak-balik di antara dua ujung tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan periode osilasi penuh $T_1=2L/c$ dari waktu tempuh pulang-pergi gelombang.</p>
  <h4>Poin bahasan</h4><p>Perluasan ganjil periodik $2L$; inversi fase ganda mengembalikan tanda awal; periode $T_1=1/f_1=2L/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode gelombang dawai: $T_1 = \frac{2L}{c} = \frac{1}{f_1}$ (s) (Strauss, 2008).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu tempuh satu kali lintasan $L/c$ dan dua kali lintasan (pulang-pergi) $2L/c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $L=0{,}65$ m dan $c=418{,}33$ m/s, gelombang menempuh satu lintasan dalam $1{,}55$ ms dan kembali ke posisi serta fase awal setelah $T_1=3{,}11$ ms ($f_1=321{,}79$ Hz). Latihan: hitung posisi pulsa setelah $t=4{,}66$ ms.</p>
  <h4>Batas Cakupan</h4><p>Menganggap kedua ujung tetap sempurna tanpa getaran <em>bridge</em>.</p>
  <h4>Keterkaitan</h4><p>Memperluas pantulan tunggal Bab 9 ke dua ujung tetap.</p>
  <h4>Kesalahan umum</h4><p>Menganggap periode osilasi adalah $L/c$ (satu kali lintasan) alih-alih $2L/c$.</p>
  </details>
  <details>
  <summary><h3>F. Validasi model dan sintesis penutup buku</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keterbatasan model ideal dawai gitar dan merangkum perjalanan seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prediksi model 1D terhadap fenomena nyata (peluruhan suara, <em>inharmonicity</em>) dan memetakan langkah belajar lanjutan.</p>
  <h4>Poin bahasan</h4><p>Redaman udara & kayu badan gitar; kekakuan lentur; peralihan ke Buku 35 (Laplace) dan Buku 36 (pemisahan variabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi model: perbandingan antara prediksi linier $u_{tt}=c^2 u_{xx}$ dan pengamatan fisik menyarankan batas domain aplikasi (Evans, 2010).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar efek yang diabaikan pada model linier 1D, nilai mana yang paling memengaruhi durasi bunyi vs ketepatan nada, lalu rujuk buku lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: redaman menjelaskan mengapa amplitudo nada gitar meluruh dalam beberapa detik (melanggar kekekalan energi ideal), sementara peralihan ke gelombang 2D membran drum dibahas di rumpun lanjutan. Latihan: rangkum perbedaan inti antara model batang logam (Bab 16–17) dan dawai gitar (Bab 18).</p>
  <h4>Batas Cakupan</h4><p>Menjadi penutup resmi Buku 34; topik Laplace/potensial dilanjutkan ke Buku 35 dan metode deret Fourier penuh ke Buku 36.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh Bab 1–18 menjadi satu pemahaman utuh.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model dawai ideal gagal total hanya karena nada gitar nyata akhirnya berhenti berbunyi.</p>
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
