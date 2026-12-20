<h1>Pengantar Persamaan Diferensial Parsial: Klasifikasi dan Formulasi</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengantar persamaan diferensial parsial (PDP): notasi dan konsep dasar, orde serta kelinearan, bentuk umum linier orde dua pada dua peubah bebas, klasifikasi eliptik, parabolik, dan hiperbolik melalui diskriminan, contoh kanonik persamaan Laplace, panas, dan gelombang, masalah nilai awal, masalah nilai batas (Dirichlet, Neumann, Robin), masalah nilai awal dan batas sekaligus (IBVP), penyusunan model dari hukum kekekalan, peubah tak berdimensi, tafsiran fisis tiap tipe persamaan, tabel klasifikasi, audit kesalahan umum, bank latihan klasifikasi dan formulasi, soal cerita rambatan panas batang, uji penaksiran tipe model, kajian kasus formulasi masalah difusi, kewellposisan (keberadaan, ketunggalan, kestabilan Hadamard), serta daftar periksa induk menuju Buku 33. Turunan parsial dasarnya berada pada cabang Kalkulus Buku 16; metode karakteristik orde satu berada pada Buku 33; penyelesaian eksak persamaan panas dan gelombang berada pada Buku 34.</p>

<p><strong>Rujukan Utama:</strong> [S1] Boyce, DiPrima, &amp; Meade (2021); [S2] Zill (2018); [S3] Strauss (2008). Daftar pustaka lengkap disajikan pada bagian akhir berkas.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan diferensial parsial</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mengenalkan perbedaan struktural antara persamaan diferensial biasa (PDB) dan persamaan diferensial parsial (PDP), notasi turunan parsial ringkas, serta arti fisis solusi sebagai medan multipeubah.</p>
  <details>
  <summary><h3>A. Dari satu peubah bebas ke banyak peubah bebas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan PDB dengan PDP melalui contoh ruang-waktu sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan PDB dari PDP berdasarkan jumlah peubah bebas dan menafsirkan solusi PDP sebagai permukaan atau medan ruang-waktu $u(x, t)$.</p>
  <h4>Poin bahasan</h4><p>Pengertian peubah terikat dan peubah bebas; perbandingan jumlah konstanta sembarang pada PDB dengan fungsi sembarang pada PDP; makna geometris grafik $z = u(x, y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diferensial parsial (PDP) adalah relasi yang melibatkan fungsi tak diketahui $u(x_1, x_2, \dots, x_n)$ dengan $n \ge 2$ peubah bebas beserta satu atau lebih turunan parsialnya [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua peubah bebas $(x, y)$, bentuk umum PDP orde satu ditulis $F(x, y, u, u_x, u_y) = 0$. Contoh sederhana $u_x(x, y) = 0$ memiliki solusi umum $u(x, y) = f(y)$, dengan $f$ fungsi terdiferensialkan sembarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $u_{xy} = 0$ pada $\mathbb{R}^2$ diintegralkan terhadap $y$ memberi $u_x = f(x)$, lalu terhadap $x$ memberi $u(x, y) = F(x) + G(y)$ (dua fungsi sembarang, bukan dua konstanta). Jika $u(x,0)=\sin x$ dan $u(0,y)=y^2$, maka $u(x,y)=\sin x + y^2$. Latihan: Tentukan solusi umum $u_{xx} = 0$ dan tunjukkan keberadaan dua fungsi sembarang dari $y$.</p>
  <h4>Batas Cakupan</h4><p>Aturan dasar turunan parsial dan aturan rantai diasumsikan telah dikuasai dari cabang Kalkulus Buku 16; pembuktian teorema Schwarz $u_{xy}=u_{yx}$ tidak diulang.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk seluruh Rumpun 08 (Buku 32 sampai 37) dan melanjutkan konsep solusi dari PDB [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menuliskan solusi umum $u_x = 0$ sebagai $u = C$ (konstanta tunggal) padahal $C$ boleh bergantung pada peubah bebas lain $y$.</p>
  </details>
  <details>
  <summary><h3>B. Notasi subskrip dan notasi operator diferensial</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan notasi ringkas $u_x, u_{xx}, u_{xy}, \nabla u, \Delta u$ yang dipakai di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi persamaan diferensial parsial secara akurat antara notasi Leibniz $\frac{\partial u}{\partial x}$, notasi subskrip $u_x$, dan notasi operator $\mathcal{L}[u]$.</p>
  <h4>Poin bahasan</h4><p>Padanan Leibniz dan subskrip; definisi operator gradien $\nabla$, divergensi $\nabla\cdot$, dan Laplacian $\Delta = \nabla^2$; aturan tanda operator untuk persamaan homogen $\mathcal{L}[u]=0$ dan tak homogen $\mathcal{L}[u]=g$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi cukup halus $u(x,y)$, notasi $u_x = \partial u/\partial x$, $u_{xx} = \partial^2 u/\partial x^2$, dan $u_{xy} = \partial^2 u/(\partial y\,\partial x)$. Operator Laplacian dua dimensi adalah $\Delta u = u_{xx} + u_{yy}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Operator $\mathcal{L}$ disebut linear jika $\mathcal{L}[c_1 u + c_2 v] = c_1 \mathcal{L}[u] + c_2 \mathcal{L}[v]$ untuk setiap konstanta $c_1, c_2$. Bentuk persamaan panas $u_t - \alpha u_{xx} = 0$ memakai $\mathcal{L} = \partial_t - \alpha \partial_{xx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $\frac{\partial u}{\partial t} = k\left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right)$ ditulis ringkas sebagai $u_t = k\Delta u$ atau $(\partial_t - k\Delta)u = 0$. Latihan: Tulis persamaan gelombang teredam $\frac{\partial^2 u}{\partial t^2} + 2\gamma \frac{\partial u}{\partial t} = c^2 \frac{\partial^2 u}{\partial x^2}$ dalam notasi subskrip dan identifikasi operator $\mathcal{L}$.</p>
  <h4>Batas Cakupan</h4><p>Notasi koordinat kutub dan bola untuk operator Laplacian dibahas sekilas hanya sebagai contoh bentuk operator; penurunan lengkapnya milik Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penulisan bentuk umum pada Bab 2 dan Bab 3 serta memfasilitasi identifikasi koefisien pada Bab 4 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan notasi turunan parsial $u_t$ dengan turunan total $\frac{du}{dt}$ saat peubah $x$ juga bergantung pada $t$.</p>
  </details>
  <details>
  <summary><h3>C. Konsep solusi klasik dan domain keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan apa arti fungsi $u$ menjadi solusi PDP pada suatu domain terbuka $\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi apakah suatu fungsi yang diberikan merupakan solusi klasik PDP pada domain tertentu $\Omega$ beserta orde kehalusan $C^k(\Omega)$ yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Ruang fungsi $C^1(\Omega)$ dan $C^2(\Omega)$; pengecekan substitusi langsung ke PDP; peran domain $\Omega$ untuk menghindari titik singular; contoh solusi dengan pemisahan peubah sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $u \in C^m(\Omega)$ disebut solusi klasik dari PDP berorde $m$ pada domain terbuka $\Omega \subset \mathbb{R}^n$ jika seluruh turunan parsial hingga orde $m$ kontinu dan memenuhi persamaan secara identik di setiap titik $\Omega$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u(x, t) = e^{-\alpha k^2 t}\sin(kx)$, hitung $u_t = -\alpha k^2 u$ dan $u_{xx} = -k^2 u$, sehingga sisa $r(x,t) = u_t - \alpha u_{xx} = 0$ untuk seluruh $(x,t) \in \mathbb{R}^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji apakah $u(x, y) = \ln(x^2 + y^2)$ memenuhi persamaan Laplace $u_{xx} + u_{yy} = 0$. Diperoleh $u_{xx} = \frac{2(y^2-x^2)}{(x^2+y^2)^2}$ dan $u_{yy} = \frac{2(x^2-y^2)}{(x^2+y^2)^2}$, sehingga jumlahnya $0$ pada domain $\Omega = \mathbb{R}^2\setminus\{(0,0)\}$. Latihan: Verifikasi bahwa $u(x,t) = \cos(x - 3t)$ memenuhi $u_{tt} = 9 u_{xx}$ pada $\mathbb{R}^2$.</p>
  <h4>Batas Cakupan</h4><p>Solusi lemah (weak solution) dan solusi dalam arti distribusi berada di luar cakupan buku pengantar ini dan hanya disebut ketika muncul batas kehalusan pada gelombang.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke contoh kanonik pada Bab 5 dan konsep keberadaan solusi klasik pada Bab 19 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\ln(x^2+y^2)$ sebagai solusi harmonik di seluruh $\mathbb{R}^2$ tanpa mengecualikan titik singular $(0, 0)$.</p>
  </details>
  <details>
  <summary><h3>D. Mengenal prinsip superposisi untuk PDP linier homogen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kombinasi linear tak hingga dari solusi dasar dapat membangun solusi masalah nilai awal-batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan prinsip superposisi untuk operator linier homogen $\mathcal{L}[u]=0$ dan membedakannya dari kasus tak homogen $\mathcal{L}[u]=g$.</p>
  <h4>Poin bahasan</h4><p>Kombinasi linier berhingga $u = \sum_{k=1}^N c_k u_k$; gagasan deret tak hingga (dengan catatan syarat konvergensi); mengapa superposisi gagal pada persamaan nonlinier seperti Burgers $u_t + u u_x = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip superposisi menyatakan bahwa jika $u_1, \dots, u_N$ memenuhi $\mathcal{L}[u]=0$ dengan $\mathcal{L}$ linier, maka $u = \sum_{k=1}^N c_k u_k$ juga memenuhi $\mathcal{L}[u]=0$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\mathcal{L}[u]=g$ tak homogen: jika $\mathcal{L}[u_p]=g$ dan $\mathcal{L}[u_h]=0$, maka $\mathcal{L}[u_p + c u_h] = g$. Namun $\mathcal{L}[u_1 + u_2] = 2g \neq g$ bila $g \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_t = u_{xx}$, baik $u_1 = e^{-t}\sin x$ maupun $u_2 = e^{-4t}\sin(2x)$ adalah solusi, sehingga $u = 3e^{-t}\sin x - 2e^{-4t}\sin(2x)$ juga solusi. Sebaliknya, pada $u_t + u u_x = 0$, jika $u_1=x/t$ dan $u_2=1$, maka $(u_1+u_2)_t + (u_1+u_2)(u_1+u_2)_x = 1/t \neq 0$. Latihan: Tunjukkan bahwa $u(x,t) = \sin x\cos t + 0{,}5\sin(3x)\cos(3t)$ memenuhi $u_{tt} = u_{xx}$.</p>
  <h4>Batas Cakupan</h4><p>Bukti konvergensi seragam untuk menukar turunan dengan jumlahan tak hingga (deret Fourier) dibahas di Buku 34 dan Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menyambung gagasan kelinearan ke Bab 2 dan menjelaskan motivasi pemisahan peubah pada buku-buku lanjutan di Rumpun 08 [S1].</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan dua solusi dari dua persamaan tak homogen yang memiliki sumber sama $g$ lalu mengira hasilnya masih memenuhi $\mathcal{L}[u]=g$.</p>
  </details>
  <details>
  <summary><h3>E. Meninjau tiga persamaan fisika matematika utama</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sekilas persamaan panas, gelombang, dan Laplace sebagai peta orientasi sebelum klasifikasi formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk baku persamaan panas, gelombang, dan Laplace beserta besaran fisis yang diwakilinya.</p>
  <h4>Poin bahasan</h4><p>Persamaan panas/difusi $u_t = \alpha u_{xx}$; persamaan gelombang $u_{tt} = c^2 u_{xx}$; persamaan Laplace $u_{xx} + u_{yy} = 0$; satuan SI untuk difusivitas termal $\alpha$ dan kecepatan gelombang $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Difusivitas termal $\alpha = k/(\rho c_p)$ bersatuan $\text{m}^2/\text{s}$; kecepatan rambat gelombang $c = \sqrt{T/\mu}$ bersatuan $\text{m/s}$ [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketiga persamaan ditulis ringkas: $u_t - \alpha u_{xx} = 0$ (parabolik), $u_{tt} - c^2 u_{xx} = 0$ (hiperbolik), dan $u_{xx} + u_{yy} = 0$ (eliptik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja memiliki $\alpha \approx 1{,}2\times 10^{-5}\text{ m}^2/\text{s}$, sehingga waktu difusi khas pada panjang $L=0{,}1\text{ m}$ adalah $\tau = L^2/\alpha \approx 833\text{ s}$. Dawai gitar dengan $T=80\text{ N}$ dan $\mu=5\times 10^{-4}\text{ kg/m}$ memiliki $c = \sqrt{80/(5\times 10^{-4})} = 400\text{ m/s}$. Latihan: Hitung waktu tempuh gelombang pulang-pergi pada dawai gitar sepanjang $0{,}65\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan orientasi; penurunan dari hukum kekekalan berada di Bab 9 dan metode penyelesaian analitiknya berada di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks konkret untuk seluruh pembahasan klasifikasi di Bab 4 sampai Bab 5 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien $\alpha$ pada persamaan panas dan $c^2$ pada persamaan gelombang memiliki satuan yang sama, padahal dimensinya berbeda ($\text{L}^2\text{T}^{-1}$ vs $\text{L}^2\text{T}^{-2}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Orde dan kelinearan persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci cara mengklasifikasikan PDP berdasarkan orde turunan tertinggi serta membedakan linier homogen, linier tak homogen, semilinier, kuasilinier, dan nonlinier penuh.</p>
  <details>
  <summary><h3>A. Menentukan orde PDP dari turunan parsial tertinggi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengidentifikasi orde dengan cermat termasuk pada turunan campuran dan pangkat turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orde suatu PDP tanpa terkecoh oleh eksponen atau pangkat aljabar dari turunan berorde lebih rendah.</p>
  <h4>Poin bahasan</h4><p>Definisi orde sebagai urutan turunan parsial tertinggi; perbedaan antara orde persamaan dan derajat (pangkat) turunan; contoh orde satu, dua, tiga (KdV), dan empat (balok Euler-Bernoulli).</p>
  <h4>Definisi &amp; notasi</h4><p>Orde sebuah PDP adalah bilangan bulat positif terbesar yang menyatakan banyaknya pendiferensialan parsial terhadap peubah bebas pada suku mana pun di dalam persamaan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_{xy} + (u_x)^4 = 0$, orde suku $u_{xy}$ adalah $2$ dan orde suku $(u_x)^4$ adalah $1$ (meski berpangkat $4$), sehingga orde PDP adalah $2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan Korteweg-de Vries $u_t + 6u u_x + u_{xxx} = 0$ berorde $3$; persamaan lentur balok dinamis $u_{tt} + a^2 u_{xxxx} = 0$ berorde $4$; persamaan eikonal $u_x^2 + u_y^2 = 1$ berorde $1$. Latihan: Tentukan orde dan derajat turunan tertinggi dari $(u_{xx})^2 + u_t u_{xy} = \sin x$.</p>
  <h4>Batas Cakupan</h4><p>PDP berorde pecahan (fractional PDE) berada di luar lingkup buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung notasi Bab 1 dan menjadi langkah pertama sebelum klasifikasi bentuk linier orde dua pada Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyebut persamaan $(u_x)^3 + u_y = 0$ berorde $3$ karena salah membedakan pangkat aljabar dengan orde turunan.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan PDP linier homogen dan tak homogen</h3></summary>
  <p><strong>Catatan:</strong> Menguji sifat homogenitas dengan memasukkan $u \equiv 0$ ke dalam persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah suatu PDP bersifat linier, lalu menentukan apakah ia homogen atau tak homogen dengan memisahkan suku sumber $g(x, y)$.</p>
  <h4>Poin bahasan</h4><p>Kriteria linier pada $u$ dan semua turunannya; uji cepat $u \equiv 0$ untuk homogenitas; perbedaan pengaruh koefisien peubah bebas $a(x,y)$ yang tidak merusak kelinearan.</p>
  <h4>Definisi &amp; notasi</h4><p>PDP linier berbentuk $\mathcal{L}[u] = g(x, y)$ dengan $\mathcal{L}$ operator linier. Persamaan disebut homogen jika $g \equiv 0$, dan tak homogen jika $g \not\equiv 0$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat homogenitas: substitusi $u \equiv 0$. Jika persamaan menjadi $0 = 0$, maka homogen; jika menjadi $0 = g(x, y) \neq 0$, maka tak homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $x^2 u_{xx} + e^y u_y - (\sin x) u = 0$ adalah linier homogen (koefisien nonlinier dalam $x, y$ diperbolehkan). Persamaan $u_t - u_{xx} = 5\sin(\pi x)$ adalah linier tak homogen. Latihan: Klasifikasikan $u_t + u_x = e^{-t} u + x$ berdasarkan kelinearan dan homogenitasnya.</p>
  <h4>Batas Cakupan</h4><p>Syarat batas homogen dan tak homogen merupakan konsep terpisah yang dibahas pada Bab 7; sebuah PDP homogen tetap dapat disertai syarat batas tak homogen.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kapan prinsip superposisi Subbab 1D dapat diterapkan secara langsung [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $x^2 u_{xx} + y u = 0$ bersifat nonlinier hanya karena terdapat faktor $x^2$ di depan turunan.</p>
  </details>
  <details>
  <summary><h3>C. Mengenal hierarki semilinier, kuasilinier, dan nonlinier penuh</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tingkatan ketidaklinieran yang penting saat berpindah dari teori linier ke aliran fluida dan gelombang kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilah PDP nonlinier ke dalam kelas semilinier, kuasilinier, atau nonlinier penuh dengan memeriksa bagaimana $u$ dan turunannya masuk ke turunan tertinggi.</p>
  <h4>Poin bahasan</h4><p>Semilinier (turunan tertinggi linier dengan koefisien hanya bergantung pada peubah bebas); kuasilinier (turunan tertinggi linier dengan koefisien bergantung pada $u$ atau turunan lebih rendah); nonlinier penuh (turunan tertinggi sendiri muncul secara nonlinier).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk orde dua pada $(x, y)$, semilinier berbentuk $A(x,y)u_{xx}+B(x,y)u_{xy}+C(x,y)u_{yy}+F(x,y,u,u_x,u_y)=0$; kuasilinier memungkinkan $A,B,C$ bergantung pada $u, u_x, u_y$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan dilakukan dari orde tertinggi ke terendah: (1) jika $u_{xx}, u_{xy}, u_{yy}$ berpangkat $>1$ atau saling dikalikan, maka nonlinier penuh; (2) jika koefisiennya memuat $u, u_x, u_y$, maka kuasilinier; (3) jika tidak, maka semilinier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_t - u_{xx} = u(1-u)$ (Fisher) adalah semilinier. Persamaan Burgers $u_t + u u_x = 0$ dan permukaan minimal $(1+u_y^2)u_{xx} - 2u_x u_y u_{xy} + (1+u_x^2)u_{yy} = 0$ adalah kuasilinier. Persamaan eikonal $u_x^2 + u_y^2 = 1$ dan Monge-Ampere $u_{xx}u_{yy}-u_{xy}^2 = f$ adalah nonlinier penuh. Latihan: Tentukan kelas ketidaklinieran persamaan sine-Gordon $u_{tt} - u_{xx} + \sin u = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya klasifikasi struktural; metode pemecahan persamaan kuasilinier orde satu dibahas di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengamatan di Bab 4 bahwa diskriminan persamaan kuasilinier dapat berubah tanda bergantung pada solusi $u$ itu sendiri [S3].</p>
  <h4>Kesalahan umum</h4><p>Melabeli persamaan Burgers $u_t + u u_x = 0$ sebagai semilinier padahal turunan tertinggi orde satu $u_x$ dikalikan langsung dengan $u$.</p>
  </details>
  <details>
  <summary><h3>D. Menyatakan ulang persamaan linier koefisien tetap dalam operator</h3></summary>
  <p><strong>Catatan:</strong> Memfaktorkan operator polinomial orde dua seperti $\partial_{tt} - c^2\partial_{xx} = (\partial_t - c\partial_x)(\partial_t + c\partial_x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan operator PDP koefisien konstan menjadi hasil kali operator orde satu untuk mempermudah pengenalan arah rambat.</p>
  <h4>Poin bahasan</h4><p>Komutativitas $\partial_x \partial_t = \partial_t \partial_x$ pada koefisien konstan; faktorisasi persamaan gelombang ke mode kiri dan kanan; alasan faktorisasi sederhana ini gagal bila koefisien bergantung pada $(x, y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator polinomial $P(\partial_x, \partial_y) = A\partial_{xx} + B\partial_{xy} + C\partial_{yy}$ dengan $A, B, C$ konstan dapat diperlakukan secara aljabar seperti polinomial biasa dalam dua peubah [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_{tt} - c^2 u_{xx} = (\partial_t - c\partial_x)(\partial_t + c\partial_x)u = 0$. Solusi umumnya langsung terlihat sebagai jumlah $f(x-ct) + g(x+ct)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_{xx} + 3u_{xy} + 2u_{yy} = (\partial_x + \partial_y)(\partial_x + 2\partial_y)u = 0$ memberi solusi umum $u(x,y) = f(y-x) + g(2x-y)$. Latihan: Faktorkan $u_{xx} - 4u_{yy} = 0$ dan tulis solusi umumnya dalam dua fungsi sembarang.</p>
  <h4>Batas Cakupan</h4><p>Faktorisasi eksak dengan faktor linier real hanya terjadi jika diskriminan $B^2 - 4AC \ge 0$ dan koefisiennya konstan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani aljabar operator di Subbab 1B dengan penurunan solusi d'Alembert di Buku 34 dan garis karakteristik di Buku 33 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $(\partial_x + x\partial_y)(\partial_x - x\partial_y)$ sama dengan $\partial_{xx} - x^2\partial_{yy}$ tanpa memperhitungkan turunan $\partial_x(x) = 1$.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun daftar periksa klasifikasi orde dan kelinearan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum algoritma 4 langkah cepat sebelum masuk ke bentuk umum orde dua di Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan urutan uji baku: jumlah peubah bebas, orde tertinggi, kelas kelinearan, dan status homogenitas secara konsisten pada satu set soal campuran.</p>
  <h4>Poin bahasan</h4><p>Langkah 1 (hitung peubah bebas); langkah 2 (cari orde maksimum); langkah 3 (uji kelinearan dari suku orde tertinggi turun ke suku orde nol); langkah 4 (uji $u \equiv 0$ untuk homogenitas).</p>
  <h4>Definisi &amp; notasi</h4><p>Profil dasar PDP adalah tupel empat informasi: (jumlah peubah bebas, orde, kelinearan, homogenitas) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat secara berurutan pada setiap persamaan: $n$, orde $m$, kelas (linier/semilinier/kuasilinier/nonlinier penuh), dan homogenitas (homogen/tak homogen).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $u_t = \alpha u_{xx} + q(x,t)$ memiliki profil $(2, 2, \text{linier}, \text{tak homogen})$. Persamaan Tricomi $u_{xx} + x u_{yy} = 0$ memiliki profil $(2, 2, \text{linier}, \text{homogen})$. Latihan: Susun profil empat komponen untuk $u_{tt} - u_{xx} + u^3 = 0$ dan $u_x^2 + u_y^2 = n(x,y)^2$.</p>
  <h4>Batas Cakupan</h4><p>Profil empat komponen ini belum membedakan tipe eliptik, parabolik, dan hiperbolik; tahap klasifikasi tipe tersebut menjadi bahasan Bab 3 dan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan kesiapan penuh memasuki bentuk umum linier orde dua pada Bab 3 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat menghitung $B^2 - 4AC$ pada persamaan nonlinier penuh atau persamaan berorde tiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Bentuk umum linier orde dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah anatomi lengkap PDP linier orde dua dua peubah bebas $A u_{xx} + B u_{xy} + C u_{yy} + D u_x + E u_y + F u = G$ serta peran bagian utama (principal part).</p>
  <details>
  <summary><h3>A. Mengenali keenam koefisien dan fungsi sumber</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan berbagai bentuk persamaan fisika ke dalam format standar $A, B, C, D, E, F, G$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak koefisien $A, B, C, D, E, F$ dan fungsi sumber $G$ dengan tanda yang tepat, termasuk kehati-hatian pada faktor $2$ di depan $u_{xy}$.</p>
  <h4>Poin bahasan</h4><p>Bentuk standar $A u_{xx} + B u_{xy} + C u_{yy} + D u_x + E u_y + F u = G$; perbedaan konvensi $B u_{xy}$ dengan $2B u_{xy}$ pada literatur berbeda; peletakan semua suku memuat $u$ di ruas kiri.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peubah bebas $(x, y)$, bagian orde dua $A u_{xx} + B u_{xy} + C u_{yy}$ disebut bagian utama (principal part) dari operator linier orde dua [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskriminan pada konvensi Buku 32 ($A u_{xx} + B u_{xy} + C u_{yy}$) adalah $\Delta_D = B^2 - 4AC$. Jika sebuah buku memakai $A u_{xx} + 2B_1 u_{xy} + C u_{yy}$, maka diskriminannya $B_1^2 - AC$ (seperempat dari $\Delta_D$, tandanya identik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan $u_t = \alpha u_{xx} - v u_x$, pindahkan semua suku $u$ ke kiri dengan $(x, y) = (x, t)$: $\alpha u_{xx} + 0\cdot u_{xt} + 0\cdot u_{tt} - v u_x - u_t + 0\cdot u = 0$. Maka $A=\alpha, B=0, C=0, D=-v, E=-1, F=0, G=0$. Latihan: Tentukan ketujuh koefisien $(A, B, C, D, E, F, G)$ untuk $u_{tt} + 2u_{xt} - 3u_{xx} + 4u = \cos x$ dengan urutan peubah $(x, t)$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada dua peubah bebas; generalisasi matriks Hessian $n\times n$ diringkas secara konseptual di Bab 4E.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2 dan menyediakan input langsung bagi perhitungan diskriminan di Bab 4 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koefisien $u_t$ ke dalam $C$ (padahal $u_t$ adalah turunan orde satu $E$, bukan $u_{tt}$), sehingga persamaan panas salah terbaca sebagai eliptik atau hiperbolik.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa hanya bagian utama yang menentukan klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa suku orde rendah $D u_x + E u_y + F u$ tidak memengaruhi jenis persamaan atau arah karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara aljabar bahwa perubahan koordinat halus $(x,y)\mapsto(\xi,\eta)$ mentransformasi bagian utama sebagai bentuk kuadrat terpisah dari suku orde rendah.</p>
  <h4>Poin bahasan</h4><p>Transformasi aturan rantai untuk $u_x, u_y, u_{xx}, u_{xy}, u_{yy}$; pemisahan suku koefisien turunan orde dua; invariansi struktur tipe persamaan terhadap penambahan redaman $D u_x$, adveksi $E u_y$, dan reaksi $F u$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bagian utama membentuk simbol utama $P_2(\xi_1, \xi_2) = A\xi_1^2 + B\xi_1\xi_2 + C\xi_2^2$ yang menentukan sifat lokal perambatan informasi PDP [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perubahan koordinat $\xi = \xi(x,y), \eta = \eta(x,y)$ dengan Jacobian $J = \xi_x\eta_y - \xi_y\eta_x \neq 0$, koefisien baru memenuhi $\tilde{A} = A\xi_x^2 + B\xi_x\xi_y + C\xi_y^2$, $\tilde{C} = A\eta_x^2 + B\eta_x\eta_y + C\eta_y^2$, dan $\tilde{B}^2 - 4\tilde{A}\tilde{C} = J^2 (B^2 - 4AC)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Baik $u_t = u_{xx}$ (difusi murni), $u_t + 5u_x = u_{xx}$ (adveksi-difusi), maupun $u_t = u_{xx} - 10u$ (difusi-reaksi) semuanya memiliki $A=1, B=0, C=0$, sehingga semuanya parabolik. Latihan: Tunjukkan bahwa penambahan suku redaman $2\gamma u_t$ pada persamaan gelombang $u_{tt} - c^2 u_{xx} = 0$ tidak mengubah nilai $B^2 - 4AC$.</p>
  <h4>Batas Cakupan</h4><p>Meski tidak mengubah tipe klasifikasi, suku orde rendah tetap penting bagi kestabilan solusi dan perilaku jangka panjang (misalnya pertumbuhan eksponensial akibat $F u$).</p>
  <h4>Keterkaitan</h4><p>Menyediakan bukti aljabar invariansi tanda diskriminan yang langsung dipakai pada Bab 4 dan Subbab 4D [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan telegrafis $u_{tt} + 2\gamma u_t = c^2 u_{xx}$ bersifat parabolik hanya karena mengandung turunan pertama $u_t$.</p>
  </details>
  <details>
  <summary><h3>C. Meninjau perubahan koordinat dan bentuk kanonik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana rotasi atau transformasi linier menyederhanakan suku silang $B u_{xy}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan perubahan koordinat linier sederhana pada koefisien konstan untuk melenyapkan suku $u_{xy}$ atau mereduksi bentuk umum ke salah satu bentuk kanonik.</p>
  <h4>Poin bahasan</h4><p>Eliminasi suku silang pada bentuk kuadrat simetris melalui rotasi sumbu; transformasi $\xi = x + ct, \eta = x - ct$ untuk gelombang; identifikasi bentuk kanonik eliptik ($u_{\xi\xi}+u_{\eta\eta}$), parabolik ($u_{\xi\xi}$), dan hiperbolik ($u_{\xi\eta}$ atau $u_{\xi\xi}-u_{\eta\eta}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik adalah representasi paling ringkas dari bagian utama PDP linier orde dua dalam sistem koordinat baru $(\xi, \eta)$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $A=C$ dan $B\neq 0$, rotasi $45^\circ$ melalui $\xi=(x+y)/\sqrt{2}, \eta=(x-y)/\sqrt{2}$ menghilangkan suku silang $\tilde{B}=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_{xx} + 4u_{xy} + u_{yy} = 0$, gunakan rotasi $45^\circ$: $u_{xx} = \frac{1}{2}(u_{\xi\xi}+2u_{\xi\eta}+u_{\eta\eta})$, $u_{yy} = \frac{1}{2}(u_{\xi\xi}-2u_{\xi\eta}+u_{\eta\eta})$, $u_{xy} = \frac{1}{2}(u_{\xi\xi}-u_{\eta\eta})$. Hasilnya $3u_{\xi\xi} - u_{\eta\eta} = 0$ (jelas hiperbolik!). Latihan: Gunakan rotasi $45^\circ$ untuk mereduksi $2u_{xx} + 2u_{xy} + 2u_{yy} = 0$ ke bentuk kanonik eliptik.</p>
  <h4>Batas Cakupan</h4><p>Reduksi umum untuk koefisien variabel (penyelesaian PDB karakteristik $dy/dx = (B\pm\sqrt{B^2-4AC})/(2A)$) hanya dibahas secara garis besar dan didalami di Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyambung identitas diskriminan Subbab 3B dengan tiga kelas geometri Bab 4 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda saat menerapkan aturan rantai pada $u_{xy}$ sehingga suku silang tidak benar-benar hilang setelah rotasi.</p>
  </details>
  <details>
  <summary><h3>D. Mengenal bentuk divergensi dan swaadjoin spasial</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penulisan $(k(x)u_x)_x$ dari $k(x)u_{xx} + k'(x)u_x$ pada masalah fisika dengan medium tak homogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bentuk divergensi pada suku spasial orde dua dan menjelaskan mengapa bentuk itu muncul secara alami dari hukum kekekalan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $(k(x)u_x)_x = k(x)u_{xx} + k'(x)u_x$; peran $k(x) > 0$ dalam memastikan sifat eliptik/parabolik yang benar; kaitannya dengan operator Sturm-Liouville di Rumpun 07.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan panas pada batang tak homogen ditulis $c(x)\rho(x) u_t = (k(x) u_x)_x + Q(x,t)$, di mana $(k(x)u_x)_x$ adalah bentuk divergensi fluks [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien $k(x)$ terdiferensialkan, $(k(x)u_x)_x = k(x)u_{xx} + k'(x)u_x$, sehingga pada bentuk umum orde dua $A = k(x)$ dan $D = k'(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $k(x) = 1 + x^2$, maka $(k u_x)_x = (1+x^2)u_{xx} + 2x u_x$. Karena $A = 1+x^2 > 0$ dan $c\rho > 0$, persamaan $c\rho u_t = (k u_x)_x$ tetap parabolik di seluruh $\mathbb{R}$. Latihan: Tulis $u_t = x u_{xx} + u_x$ ($x > 0$) dalam bentuk divergensi $(p(x)u_x)_x$.</p>
  <h4>Batas Cakupan</h4><p>Teori fungsi eigen Sturm-Liouville untuk operator $(p u_x)_x + q u$ sudah dituntaskan pada Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menyambung Rumpun 07 (Buku 29 sampai 31) dengan penurunan hukum kekekalan di Bab 9 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan $k(x)$ ke luar turunan pada medium tak homogen dan menulis $k(x)u_{xx}$, sehingga kehilangan suku $k'(x)u_x$ yang penting.</p>
  </details>
  <details>
  <summary><h3>E. Menangani persamaan berkoefisien berubah menurut wilayah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bahwa satu PDP linier orde dua dapat berubah tipe dari satu daerah bidang $(x, y)$ ke daerah lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas pemisah (garis parabolik) tempat diskriminan $B^2 - 4AC$ berubah tanda pada persamaan bertipe campuran.</p>
  <h4>Poin bahasan</h4><p>Konsep klasifikasi lokal (titik demi titik); persamaan Tricomi $u_{yy} + y u_{xx} = 0$ pada aerodinamika transonik; menggambar kurva pemisah $\Delta_D(x,y) = 0$ di bidang $(x,y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk koefisien bergantung pada $(x, y)$, diskriminan $\Delta_D(x, y) = B(x,y)^2 - 4A(x,y)C(x,y)$ dapat bernilai positif, nol, dan negatif pada subwilayah berbeda dalam domain $\Omega$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan $\Delta_D(x,y) = 0$ untuk memetakan kurva transisi parabolik; uji tanda $\Delta_D$ pada setiap komponen terhubung yang terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan Tricomi $y u_{xx} + u_{yy} = 0$, $A=y, B=0, C=1$, sehingga $\Delta_D = -4y$. Untuk $y > 0$, $\Delta_D \lt 0$ (eliptik, aliran subsonik); untuk $y = 0$, $\Delta_D = 0$ (parabolik, batas sonik); untuk $y \lt 0$, $\Delta_D > 0$ (hiperbolik, aliran supersonik). Latihan: Petakan wilayah eliptik, parabolik, dan hiperbolik untuk $x u_{xx} + 2u_{xy} + y u_{yy} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya sebatas pemetaan tanda wilayah; penyelesaian analitik persamaan tipe campuran tidak dibahas di buku pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke contoh klasifikasi bertipe campuran pada Bab 4 dan latihan klasifikasi di Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memaksa memberikan satu label tunggal (misalnya hanya eliptik) untuk persamaan Tricomi tanpa menyebutkan pembagian daerah $y > 0$, $y = 0$, dan $y \lt 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Klasifikasi eliptik parabola hiperbolik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjadi inti klasifikasi buku: menjelaskan kriteria diskriminan $B^2 - 4AC$, analogi irisan kerucut, invariansi transformasi koordinat, serta perluasan ringkas ke tiga dimensi.</p>
  <details>
  <summary><h3>A. Kriteria diskriminan $B^2 - 4AC$ dan analogi irisan kerucut</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan tanda $B^2 - 4AC$ dengan elips, parabola, dan hiperbola yang sudah akrab sejak geometri analitik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan setiap PDP linier orde dua dua peubah bebas ke dalam tipe eliptik, parabolik, atau hiperbolik berdasarkan tanda $B^2 - 4AC$.</p>
  <h4>Poin bahasan</h4><p>Aturan tiga kasus: $B^2 - 4AC \lt 0$ (eliptik), $B^2 - 4AC = 0$ (parabolik), $B^2 - 4AC > 0$ (hiperbolik); analogi bentuk kuadrat $A\xi^2 + B\xi\eta + C\eta^2 = 1$; pengecualian kasus degenerat $A=B=C=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskriminan $\Delta_D = B^2 - 4AC$ adalah penentu utama klasifikasi PDP linier orde dua $Au_{xx}+Bu_{xy}+Cu_{yy}+\dots=G$ pada titik $(x, y)$ [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan klasifikasi: (1) $\Delta_D \lt 0 \implies$ eliptik (seperti $x^2+y^2=1$); (2) $\Delta_D = 0$ dengan $(A,B,C)\neq(0,0,0) \implies$ parabolik (seperti $y=x^2$); (3) $\Delta_D > 0 \implies$ hiperbolik (seperti $x^2-y^2=1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $u_{xx} + 2u_{xy} + 5u_{yy} = 0$: $\Delta_D = 2^2 - 4(1)(5) = -16 \lt 0$ (eliptik). Untuk $u_{xx} - 6u_{xy} + 9u_{yy} = 0$: $\Delta_D = (-6)^2 - 4(1)(9) = 0$ (parabolik). Untuk $3u_{xx} + 7u_{xy} + 2u_{yy} = 0$: $\Delta_D = 49 - 24 = 25 > 0$ (hiperbolik). Latihan: Klasifikasikan $4u_{xx} - 4u_{xy} + u_{yy} + 5u_x = 0$ dan $2u_{xx} - 5u_{xy} - 3u_{yy} = e^x$.</p>
  <h4>Batas Cakupan</h4><p>Jika $A=B=C=0$ sekaligus, persamaan sebenarnya bukan PDP orde dua melainkan orde satu (atau aljabar), bukan parabolik.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari Subbab 3A dan menjadi acuan utama tabel Bab 12 serta latihan Bab 14 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menghitung $B^2 - 4AC$ sebelum memindahkan semua suku ke satu ruas (sehingga tanda $A$ atau $C$ terbalik), seperti pada $u_{tt} = c^2 u_{xx}$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung kurva karakteristik untuk tiap tipe</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda diskriminan dengan banyaknya keluarga kurva karakteristik real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan banyaknya dan persamaan diferensial kurva karakteristik real dari $A(dy)^2 - B\,dx\,dy + C(dx)^2 = 0$.</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik kuadrat dalam $dy/dx$; dua akar real berbeda (hiperbolik), satu akar kembar real (parabolik), nol akar real/pasangan kompleks (eliptik); makna fisik kurva karakteristik sebagai jalur perambatan sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva karakteristik adalah kurva $y = y(x)$ di mana data Cauchy tidak menentukan turunan orde dua secara unik, sehingga dapat membawa lompatan turunan atau sinyal [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{dy}{dx} = \frac{B \pm \sqrt{B^2 - 4AC}}{2A}$ (untuk $A \neq 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan gelombang $u_{tt} - c^2 u_{xx} = 0$ (dengan $y=t, A=-c^2, B=0, C=1$), diperoleh $\frac{dt}{dx} = \pm \frac{1}{c}$, memberi dua keluarga garis lurus $x \pm ct = \text{konstan}$. Pada persamaan panas $u_t - \alpha u_{xx} = 0$, $B=0, C=0$ memberi $\frac{dt}{dx} = 0$, yakni garis horizontal $t = \text{konstan}$ (satu keluarga). Latihan: Cari keluarga kurva karakteristik real untuk $u_{xx} + 2u_{xy} + u_{yy} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan kurva karakteristik untuk membangun solusi analitik dibahas tuntas pada Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal perbedaan tajam antara sifat perambatan gelombang (hiperbolik) dan perataan seketika (parabolik/eliptik) pada Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda $+B$ yang salah terhadap urutan peubah $(x, y)$ ketika menulis $A(dy)^2 - B\,dx\,dy + C(dx)^2 = 0$.</p>
  </details>
  <details>
  <summary><h3>C. Bukti invariansi tanda diskriminan terhadap perubahan koordinat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara singkat bahwa tipe eliptik, parabolik, atau hiperbolik adalah sifat intrinsik persamaan, bukan pilihan koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan $\tilde{\Delta}_D = J^2 \Delta_D$ untuk transformasi koordinat mulus dengan Jacobian $J \neq 0$.</p>
  <h4>Poin bahasan</h4><p>Representasi matriks simetris $M = \begin{pmatrix} A & B/2 \\ B/2 & C \end{pmatrix}$; transformasi kongruensi $\tilde{M} = J_M M J_M^T$; determinan $\det(\tilde{M}) = (\det J_M)^2 \det(M)$; karena $J^2 > 0$, tanda determinan tidak pernah berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks koefisien bagian utama adalah matriks simetris $M$ berorde $2\times 2$ dengan $\det(M) = AC - B^2/4 = -\Delta_D/4$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\tilde{M} = J_M M J_M^T \implies \det(\tilde{M}) = (\det J_M)^2 \det(M) \implies \tilde{B}^2 - 4\tilde{A}\tilde{C} = J^2 (B^2 - 4AC)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika koordinat dirotasi sudut $\theta$, matriks rotasi $R(\theta)$ memiliki $J = \det R = 1$, sehingga $B^2 - 4AC$ bahkan tetap identik nilainya (bukan sekadar tandanya). Untuk penskalaan $\xi = 2x, \eta = 3y$, $J = 6$ sehingga $\tilde{\Delta}_D = 36\Delta_D$. Latihan: Verifikasi $\tilde{\Delta}_D = J^2\Delta_D$ secara langsung pada $u_{xx} + u_{yy} = 0$ dengan transformasi $\xi = x+2y, \eta = x-y$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk transformasi koordinat diffeomorfisme lokal dengan $J \neq 0$; pada titik tempat Jacobian nol, bentuk persamaan dapat merosot.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 3B dan 3C serta menjamin bahwa pilihan sumbu tidak pernah mengubah hasil klasifikasi [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap penulisan ulang persamaan dalam koordinat kutub mengubah tipe persamaan Laplace dari eliptik menjadi parabolik.</p>
  </details>
  <details>
  <summary><h3>D. Mengecek kasus koefisien bergantung ruang atau waktu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan klasifikasi global (koefisien tetap) dari klasifikasi lokal (koefisien fungsi dari $x, y$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan domain $\Omega$ menjadi subwilayah bertipe tetap untuk PDP berkoefisien fungsi seperti $(1-x^2)u_{xx} + u_{yy} = 0$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\Delta_D(x,y)$ sebagai fungsi dua peubah; identifikasi titik tempat koefisien utama menghilang; pembuatan sketsa daerah bertipe eliptik/parabolik/hiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>PDP dikatakan bertipe seragam pada $\Omega$ jika tanda $\Delta_D(x,y)$ konstan di seluruh $\Omega$; sebaliknya disebut bertipe campuran [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $A(x,y)u_{xx} + B(x,y)u_{xy} + C(x,y)u_{yy} = 0$, cari kurva nol $\Delta_D(x,y)=0$ lalu uji satu titik sampel di tiap wilayah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_{xx} + 2x u_{xy} + u_{yy} = 0$, $\Delta_D = 4x^2 - 4 = 4(x^2-1)$. Wilayah $|x| \lt 1$ bersifat eliptik, garis $x = \pm 1$ parabolik, dan $|x| > 1$ hiperbolik. Latihan: Klasifikasikan daerah untuk $u_{xx} + 2\sin(x) u_{xy} + u_{yy} = 0$ pada $x \in [0, 2\pi]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kondisi batas khusus Tricomi untuk menjamin keberadaan solusi unik di daerah campuran.</p>
  <h4>Keterkaitan</h4><p>Memperdalam contoh Subbab 3E dan mempersiapkan latihan klasifikasi berkoefisien variabel di Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji tanda $\Delta_D$ di titik asal $(0, 0)$ lalu mengklaim klasifikasi tersebut berlaku di seluruh bidang.</p>
  </details>
  <details>
  <summary><h3>E. Mengenal perluasan klasifikasi ke tiga peubah bebas</h3></summary>
  <p><strong>Catatan:</strong> Memberi gambaran singkat bagaimana tanda nilai eigen matriks simetris $3\times 3$ menggantikan diskriminan $B^2 - 4AC$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan PDP linier orde dua tiga peubah bebas (seperti ruang-waktu 2D+t) menggunakan tanda nilai eigen matriks bagian utama $M$.</p>
  <h4>Poin bahasan</h4><p>Matriks simetris $M$ berorde $n\times n$; eliptik (semua nilai eigen bertanda sama); hiperbolik (satu nilai eigen berbeda tanda dari $n-1$ lainnya); parabolik (minimal satu nilai eigen nol); contoh ultrahiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\sum_{i,j=1}^n a_{ij} u_{x_i x_j} + \dots = G$ dengan $a_{ij}=a_{ji}$, matriks $M=(a_{ij})$ real simetris sehingga seluruh nilai eigennya real [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda nilai eigen $(\lambda_1, \lambda_2, \lambda_3)$: $(+,+,+)$ atau $(-,-,-)$ eliptik; $(+,+,-)$ atau $(-,-,+)$ hiperbolik; $(+,+,0)$ parabolik (bila suku orde satu hadir pada arah eigen bernilai nol).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan Laplace 3D $u_{xx}+u_{yy}+u_{zz}=0$ bermode $(+,+,+)$ (eliptik). Persamaan gelombang 2D $u_{tt}-u_{xx}-u_{yy}=0$ bermode $(+,-,-)$ (hiperbolik). Persamaan panas 2D $u_t-u_{xx}-u_{yy}=0$ bermode $(0,-,-)$ (parabolik). Latihan: Tentukan tanda nilai eigen untuk $u_{tt} + u_{zz} - u_{xx} - u_{yy} = 0$ (ultrahiperbolik).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teori klasifikasi simbol utama pada manifold umum; rincian aljabar nilai eigen matriks simetris menjadi prasyarat dari Aljabar Linier.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dengan pandangan utuh yang siap dipakai ketika beralih ke dimensi tinggi di Buku 35 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung $B^2 - 4AC$ pada persamaan tiga peubah bebas seperti $u_t = u_{xx} + u_{yy}$ tanpa menyusun matriks simetris $3\times 3$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Contoh tiap jenis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara berdampingan tiga persamaan kanonik paling penting (Laplace, panas, dan gelombang) beserta varian terapan populernya.</p>
  <details>
  <summary><h3>A. Persamaan Laplace dan Poisson (tipe eliptik)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan potensial tunak, fungsi harmonik, dan sifat nilai rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi persamaan Laplace $\Delta u = 0$ dan Poisson $\Delta u = f$ sebagai model keseimbangan tunak bertipe eliptik beserta contoh solusi harmonik dasar.</p>
  <h4>Poin bahasan</h4><p>Aplikasi elektrostatika, aliran potensial tak termampatkan, dan distribusi temperatur tunak; definisi fungsi harmonik; prinsip nilai maksimum kualitatif; solusi radial $\ln r$ (2D) dan $1/r$ (3D).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $u \in C^2(\Omega)$ disebut harmonik pada $\Omega$ jika memenuhi $\Delta u = 0$ di seluruh $\Omega$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>2D: $u_{xx} + u_{yy} = 0$ (Laplace) dan $u_{xx} + u_{yy} = f(x, y)$ (Poisson). Nilai $A=1, B=0, C=1 \implies \Delta_D = -4 \lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polinomial $u(x, y) = x^2 - y^2$ memenuhi $u_{xx} + u_{yy} = 2 - 2 = 0$ (harmonik). Pada persegi $[0, 1]^2$, nilai maksimum dan minimumnya ($+1$ dan $-1$) tercapai di tepi batas, bukan di dalam. Latihan: Cari konstanta $c$ agar $u(x, y) = x^3 + c x y^2$ menjadi harmonik di $\mathbb{R}^2$.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian deret Fourier Laplace pada persegi dan cakram dikerjakan lengkap di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4 dan mendasari pembahasan syarat batas murni tanpa syarat awal pada Bab 7 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan Laplace membutuhkan syarat awal waktu $u(x,0)=f(x)$, padahal seluruh peubahnya bersifat spasial.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan panas dan difusi (tipe parabolik)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan mekanisme perataan temperatur serta ketidakterbalikan arah waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali persamaan panas $u_t = \alpha u_{xx}$ dan adveksi-difusi $u_t + v u_x = \alpha u_{xx}$ sebagai model parabolik dengan arah waktu maju yang unik.</p>
  <h4>Poin bahasan</h4><p>Aplikasi konduksi panas Fourier dan difusi zat Fick; peredaman eksponensial mode frekuensi tinggi $e^{-\alpha n^2 \pi^2 t / L^2}$; kecepatan rambat sinyal tak terbatas secara teoretis; mengapa masalah waktu mundur tak well-posed.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta difusivitas $\alpha > 0$ mengendalikan laju perataan gradien spasial terhadap waktu [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_t - \alpha u_{xx} = 0$ memiliki $A=-\alpha, B=0, C=0 \implies \Delta_D = 0$. Untuk mode spasial $\sin(kx)$, faktor peluruhan adalah $e^{-\alpha k^2 t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\alpha = 1$, mode $k=1$ meluruh sebagai $e^{-t}$ (tersisa $36{,}8\%$ pada $t=1$), sedangkan mode $k=3$ meluruh sebagai $e^{-9t}$ (tersisa hanya $0{,}012\%$ pada $t=1$). Latihan: Hitung waktu yang diperlukan agar amplitudo mode $k=2$ turun menjadi $10\%$ dari nilai awalnya bila $\alpha = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan panas tak memiliki kecepatan batas rambat sinyal hingga; koreksi hiperbolik (persamaan Cattaneo) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke formulasi hukum kekekalan Bab 9 dan studi kasus rambatan panas batang Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dua syarat awal ($u(x,0)$ dan $u_t(x,0)$) untuk persamaan panas padahal ordenya terhadap waktu $t$ hanya satu.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan gelombang (tipe hiperbolik)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan rambatan gelombang bolak-balik tanpa kehilangan energi dan konsep kecepatan rambat hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali persamaan gelombang $u_{tt} = c^2 u_{xx}$ beserta bentuk solusi gelombang berjalan $f(x-ct) + g(x+ct)$.</p>
  <h4>Poin bahasan</h4><p>Model dawai bergetar, gelombang akustik, dan gelombang elektromagnetik 1D; gelombang berjalan ke kanan $f(x-ct)$ dan ke kiri $g(x+ct)$; kecepatan rambat hingga $c$; ketiadaan efek perataan (ketidakhancuran profil sudut).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan karakteristik $c > 0$ adalah kecepatan rambat gangguan lokal pada medium linier tak terdispersi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_{tt} - c^2 u_{xx} = 0$ memiliki $A=-c^2, B=0, C=1 \implies \Delta_D = 4c^2 > 0$. Solusi d'Alembert pada $\mathbb{R}$ adalah $u(x,t) = \frac{1}{2}[\phi(x-ct)+\phi(x+ct)] + \frac{1}{2c}\int_{x-ct}^{x+ct}\psi(s)\,ds$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dawai tak terbatas dilepas dari diam ($\psi=0$) dengan profil awal $\phi(x) = e^{-x^2}$ dan $c=2$, maka pada $t=1$ profilnya terbelah menjadi dua puncak setinggi $0{,}5$ tepat di $x=-2$ dan $x=+2$. Latihan: Hitung nilai $u(0, 1)$ dan $u(2, 1)$ untuk data tersebut.</p>
  <h4>Batas Cakupan</h4><p>Reduksi dengan refleksi pada interval berhingga dan energi gelombang penuh didalami pada Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menyambung faktorisasi operator Subbab 2D dan mendasari syarat awal ganda pada Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Hanya memberi satu syarat awal $u(x,0)$ pada persamaan gelombang dan melupakan syarat kecepatan awal $u_t(x,0)$.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan varian: Helmholtz, telegrafis, dan adveksi-difusi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan tiga persamaan turunan populer yang masing-masing mewarisi tipe eliptik, hiperbolik, dan parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali persamaan Helmholtz, telegrafis, dan adveksi-difusi serta mengaitkannya langsung dengan ketiga induk kanoniknya.</p>
  <h4>Poin bahasan</h4><p>Helmholtz $\Delta u + k^2 u = 0$ (gelombang harmonik waktu); telegrafis $u_{tt} + 2\gamma u_t + \beta u = c^2 u_{xx}$ (kabel transmisi teredam); adveksi-difusi $u_t + v u_x = D u_{xx}$ (polutan di sungai).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Peclet $Pe = v L / D$ mengukur perbandingan laju adveksi terhadap laju difusi dalam aliran [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Helmholtz tetap eliptik ($\Delta_D = -4 \lt 0$); telegrafis tetap hiperbolik ($\Delta_D = 4c^2 > 0$); adveksi-difusi tetap parabolik ($\Delta_D = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u(x,y,t) = v(x,y)e^{-i\omega t}$ dimasukkan ke $u_{tt} = c^2\Delta u$, diperoleh persamaan Helmholtz $\Delta v + (\omega/c)^2 v = 0$. Sungai dengan $v=0{,}5\text{ m/s}$, $L=100\text{ m}$, dan $D=2\text{ m}^2/\text{s}$ memiliki $Pe = 25$ (adveksi dominan). Latihan: Tunjukkan bahwa persamaan Schrodinger bebas $i\hbar u_t = -\frac{\hbar^2}{2m}u_{xx}$ bertipe parabolik dengan koefisien imajiner.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitik untuk ketiga varian ini tidak diuraikan penuh; fokusnya adalah pengenalan struktur dan tipe.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 4B (ketidakberpengaruhannya suku orde rendah) dengan pemodelan rekayasa nyata di Bab 9 dan Bab 17 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan telegrafis berubah tipe menjadi parabolik saat redaman $\gamma$ sangat besar.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ringkas ketiga tipe kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks sintesis awal yang menghubungkan tipe, bentuk kanonik, gejala fisis, dan kebutuhan data tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan persamaan eliptik, parabolik, dan hiperbolik berdasarkan tipe domain, jumlah syarat awal/batas, serta efek perataan gangguan.</p>
  <h4>Poin bahasan</h4><p>Domain terbuka vs tertutup; arah kausalitas waktu; efek perataan (smoothing effect); kecepatan rambat informasi; jenis syarat tambahan yang tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan data yang sesuai dengan tipe persamaan adalah fondasi masalah yang terformulasi dengan baik (well-posed) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan aturan pasangan data: eliptik $\leftrightarrow$ batas penuh di $\partial\Omega$; parabolik $\leftrightarrow$ 1 syarat awal + batas spasial; hiperbolik $\leftrightarrow$ 2 syarat awal + batas spasial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah plat persegi logam $0\le x\le a, 0\le y\le b$ yang suhunya sudah tunak menggunakan Laplace dengan 4 syarat batas di tepi (tanpa syarat awal). Batang panas $0\le x\le L, t>0$ menggunakan panas dengan 1 syarat awal dan 2 syarat batas. Latihan: Tentukan pasangan data minimal yang masuk akal untuk dawai bergetar berpanjang $L$.</p>
  <h4>Batas Cakupan</h4><p>Rincian formal masalah nilai awal, batas, dan gabungan disajikan terpisah di Bab 6, Bab 7, dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sekaligus membuka pintu langsung ke pembahasan syarat tambahan di Bab 6 sampai Bab 8 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan syarat batas di waktu akhir $t = T$ untuk persamaan panas atau gelombang standar alih-alih syarat awal di $t = 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Masalah nilai awal untuk persamaan parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana kondisi awal (masalah Cauchy) dirumuskan untuk PDP bergantung waktu pada domain tak terbatas, serta mengapa data awal yang salah urutan merusak kewellposisan.</p>
  <details>
  <summary><h3>A. Konsep data awal pada garis $t = 0$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran $t=0$ sebagai potret keadaan sistem sebelum evolusi dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan jumlah dan bentuk syarat awal yang tepat berdasarkan orde turunan waktu tertinggi dalam sebuah PDP evolusi.</p>
  <h4>Poin bahasan</h4><p>Aturan satu syarat awal $u(x,0)=\phi(x)$ untuk orde satu waktu; dua syarat awal $u(x,0)=\phi(x)$ dan $u_t(x,0)=\psi(x)$ untuk orde dua waktu; syarat kehalusan minimal data awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal (masalah Cauchy murni) menetapkan nilai $u$ beserta turunan normalnya terhadap waktu pada hiperbidang $t=0$ di seluruh ruang $\mathbb{R}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Orde satu waktu (panas/adveksi): $u(x,0) = \phi(x)$. Orde dua waktu (gelombang): $u(x,0) = \phi(x)$ dan $u_t(x,0) = \psi(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah gelombang suara di udara tak terbatas berawal dari gangguan posisi $\phi(x) = 0{,}01 e^{-x^2}$ dan kecepatan awal nol $\psi(x) = 0$. Kedua syarat ini menentukan secara unik evolusi $u(x, t)$ untuk $t > 0$. Latihan: Tulis syarat awal yang tepat untuk persamaan adveksi-difusi $u_t + 2u_x = 0{,}1 u_{xx}$ pada $x \in \mathbb{R}, t > 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas domain berbatas ruang (pengaruh dinding tepi); syarat batas dibahas di Bab 7 dan digabungkan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5 dan mempersiapkan syarat awal-batas sekaligus (IBVP) di Bab 8 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan nilai kecepatan awal $u_t(x,0)$ pada persamaan panas $u_t = \alpha u_{xx}$, sehingga masalah menjadi kelebihan data (overdetermined).</p>
  </details>
  <details>
  <summary><h3>B. Masalah Cauchy pada kurva non-karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara singkat kapan data awal pada kurva umum $\Gamma$ dapat menentukan turunan lebih tinggi secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah sebuah kurva data $\Gamma$ bersifat non-karakteristik sehingga layak dipakai sebagai pembawa data Cauchy.</p>
  <h4>Poin bahasan</h4><p>Data Cauchy di sepanjang kurva parameter $(x(s), y(s))$: nilai $u$ dan turunan normal $\partial u/\partial n$; penentu keunikan dari arah vektor singgung terhadap kurva karakteristik; ilustrasi kegagalan bila data ditaruh tepat di atas karakteristik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva $\Gamma$ bersifat non-karakteristik jika vektor singgungnya tidak pernah sejajar dengan arah karakteristik PDP di setiap titik $\Gamma$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $Au_{xx}+Bu_{xy}+Cu_{yy}=\dots$, kurva $(x(s), y(s))$ bersifat karakteristik jika $A(y')^2 - B x' y' + C(x')^2 = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan gelombang $u_{tt} - c^2 u_{xx} = 0$, garis awal $t = 0$ memiliki $x'=1, t'=0$, memberi nilai $-c^2(1)^2 = -c^2 \neq 0$ (non-karakteristik, data valid). Sebaliknya, garis $x - ct = 0$ memiliki $x'=c, t'=1$, memberi $-c^2(1) + 1(c^2) = 0$ (karakteristik, data Cauchy tidak dapat dipilih sembarang). Latihan: Uji apakah garis $x = 0$ bersifat non-karakteristik untuk persamaan gelombang $u_{tt} = c^2 u_{xx}$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian teorema Cauchy-Kovalevskaya tidak dibahas karena berada pada tingkat analisis lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung kurva karakteristik Subbab 4B dengan formulasi data awal di Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira data awal pada persamaan panas $u_t = \alpha u_{xx}$ bisa diberikan sembarang pada garis $t = 0$ untuk menghitung $u_{xx}$ tanpa syarat kompatibilitas, pada kenyataannya $t=0$ justru adalah garis karakteristik persamaan panas.</p>
  </details>
  <details>
  <summary><h3>C. Domain ketergantungan dan domain pengaruh</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara visual seberapa jauh satu titik data awal memengaruhi solusi masa depan pada gelombang vs panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar domain ketergantungan sebuah titik $(x_0, t_0)$ untuk persamaan gelombang dan membandingkannya dengan sifat tak terbatas persamaan panas.</p>
  <h4>Poin bahasan</h4><p>Segitiga karakteristik $[x_0 - c t_0, x_0 + c t_0]$ pada gelombang 1D; kerucut pengaruh masa depan; mengapa setiap perubahan lokal sekecil apa pun pada data awal persamaan panas langsung terasa di seluruh $\mathbb{R}$ untuk $t > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain ketergantungan titik $(x_0, t_0)$ adalah himpunan titik pada garis awal $t=0$ yang nilai datanya memengaruhi $u(x_0, t_0)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_{tt} = c^2 u_{xx}$: domain ketergantungan $(x_0, t_0)$ adalah $[x_0 - ct_0, x_0 + ct_0]$, sedangkan domain pengaruh $(x_0, 0)$ adalah $\{(x, t) : t \ge 0, |x - x_0| \le ct\}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_{tt} = 9 u_{xx}$ ($c=3$), nilai $u(2, 1)$ hanya bergantung pada data awal di interval $[2 - 3, 2 + 3] = [-1, 5]$. Perubahan profil awal di $x = 10$ tidak berpengaruh sama sekali pada $u(2, 1)$. Latihan: Jika sebuah gangguan di $x=0, t=0$ merambat dengan $c=340\text{ m/s}$, kapan gangguan itu pertama kali tiba di $x = 1700\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk persamaan hiperbolik linier dengan $c$ konstan; pada medium tak homogen, sisi segitiga menjadi kurva lengkung karakteristik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan landasan syarat kestabilan numerik CFL secara intuitif pada Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan persamaan difusi memiliki domain ketergantungan berhingga seperti gelombang, padahal kernel panas Gaussian bernilai positif di seluruh $\mathbb{R}$ untuk setiap $t > 0$.</p>
  </details>
  <details>
  <summary><h3>D. Meninjau arah waktu maju vs mundur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa persamaan gelombang dapat dibalik waktunya sedangkan persamaan panas tidak stabil jika dibalik waktunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat kesetimbangan waktu (time-reversibility) pada persamaan gelombang dan sifat tak terbalikkan (irreversibility) pada persamaan panas.</p>
  <h4>Poin bahasan</h4><p>Invariansi $t \mapsto -t$ pada $u_{tt} = c^2 u_{xx}$; perubahan $u_t = \alpha u_{xx}$ menjadi $u_\tau = -\alpha u_{xx}$ saat $\tau = -t$; ledakan amplitudo mode frekuensi tinggi $e^{+\alpha k^2 \tau}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah panas mundur ($u_t = -\alpha u_{xx}$ untuk $t > 0$) bersifat tidak well-posed dalam arti Hadamard karena gangguan beramplitudo sangat kecil dapat meledak tak terbatas [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gangguan awal $\phi_n(x) = \frac{1}{n}\sin(nx)$, solusi panas mundur adalah $u_n(x, t) = \frac{1}{n} e^{+\alpha n^2 t}\sin(nx)$. Saat $n \to \infty$, $\max |\phi_n| = 1/n \to 0$ tetapi $\max |u_n(x, t)| = \frac{1}{n}e^{\alpha n^2 t} \to \infty$ untuk setiap $t > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ambil $\alpha = 1$, $t = 0{,}1$, dan $n = 20$. Amplitudo gangguan awal hanya $1/20 = 0{,}05$, namun pada $t=0{,}1$ amplitudonya melonjak menjadi $0{,}05 e^{40} \approx 1{,}18 \times 10^{16}$! Latihan: Hitung amplifikasi gangguan untuk $n=10$, $\alpha=0{,}5$, dan $t=0{,}2$ pada persamaan panas mundur.</p>
  <h4>Batas Cakupan</h4><p>Metode regularisasi Tikhonov untuk merekonstruksi suhu masa lalu secara numerik berada di luar lingkup pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan contoh tandingan klasik terbaik untuk syarat kestabilan Hadamard pada Bab 19 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda minus pada $u_t = -\alpha u_{xx}$ tetap memberi solusi yang masuk akal secara fisis selama data awalnya halus.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun masalah nilai awal untuk domain semi-tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menerkenalkan kasus $x > 0, t > 0$ yang sering muncul pada model tanah dalam atau kabel sangat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah awal sekaligus syarat di $x=0$ dan syarat peluruhan di $x \to \infty$ untuk domain semi-tak terbatas.</p>
  <h4>Poin bahasan</h4><p>Mengapa batas $x=0$ tetap memerlukan satu syarat batas; peran kondisi keterbatasan saat $x \to \infty$ agar solusi unik (mencegah pertumbuhan super-eksponensial); contoh fisik pendinginan permukaan bumi.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain semi-tak terbatas berbentuk $D = \{(x, t) : x > 0, t > 0\}$ [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk difusi pada $x>0, t>0$: $u_t = \alpha u_{xx}$, $u(x,0)=\phi(x)$, $u(0,t)=g(t)$, ditambah kondisi batas jauh $\lim_{x\to\infty} u(x,t)$ terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah lempeng tebal bersuhu awal $20^\circ\text{C}$ tiba-tiba dipanaskan permukaannya menjadi $100^\circ\text{C}$ pada $t=0$. Formulasi: $u_t = \alpha u_{xx}$ pada $x>0, t>0$, $u(x,0)=20$, $u(0,t)=100$, dan $u(x,t) \to 20$ saat $x \to \infty$. Latihan: Tulis formulasi serupa bila permukaan $x=0$ diberi fluks panas konstan $q_0$ alih-alih suhu tetap.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian eksplisit memakai fungsi galat $\mathrm{erf}(x/\sqrt{4\alpha t})$ dan transformasi Laplace dipelajari pada Buku 36.</p>
  <h4>Keterkaitan</h4><p>Menjembatani masalah Cauchy murni Bab 6 dengan syarat batas penuh Bab 7 dan Bab 8 [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mencantumkan syarat keterbatasan saat $x \to \infty$ sehingga solusi tak fisis Tychonoff dapat merusak ketunggalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Masalah nilai batas untuk persamaan parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah ketiga jenis syarat batas spasial klasik (Dirichlet, Neumann, Robin) beserta arti fisisnya dan syarat batas untuk domain tak terbatas.</p>
  <details>
  <summary><h3>A. Syarat batas Dirichlet (nilai fungsi tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kondisi suhu tetap, ujung tali terjepit, atau tegangan listrik tetap ke persamaan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat batas Dirichlet homogen dan tak homogen pada batas $\partial\Omega$ untuk model panas, gelombang, dan Laplace.</p>
  <h4>Poin bahasan</h4><p>Arti fisik suhu terjaga pada reservoir panas; ujung dawai diikat mati $u(0,t)=0$; potensi listrik tetap pada pelat konduktor; pembedaan batas homogen $u=0$ dan tak homogen $u=g$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas Dirichlet menetapkan nilai fungsi $u$ secara langsung pada batas domain: $u|_{\partial\Omega} = g$ [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batang $[0, L]$: $u(0, t) = T_1(t)$ dan $u(L, t) = T_2(t)$. Jika $T_1 = T_2 = 0$, syarat batas bersifat homogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat logam persegi $[0, 1]\times[0, 2]$ dijaga bersuhu $0^\circ\text{C}$ di ketiga sisinya dan $50^\circ\text{C}$ di tepi atas $y=2$. Keempat syarat Dirichlet: $u(0,y)=0$, $u(1,y)=0$, $u(x,0)=0$, $u(x,2)=50$. Latihan: Terjemahkan kondisi dawai gitar yang kedua ujungnya dijepit di $x=0$ dan $x=0{,}65\text{ m}$ ke syarat batas Dirichlet.</p>
  <h4>Batas Cakupan</h4><p>Pada titik sudut batas yang memiliki nilai $g$ meloncat (misalnya $0$ di tepi samping dan $50$ di tepi atas), solusi harmonik tetap halus di dalam domain namun tidak kontinu di titik sudut.</p>
  <h4>Keterkaitan</h4><p>Menyambung terminologi Dirichlet dari Buku 29 dan Buku 31 ke domain dua dimensi [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan syarat batas di titik dalam domain alih-alih di sepanjang batas luar $\partial\Omega$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat batas Neumann (turunan normal atau fluks tetap)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan dinding terisolasi panas, ujung tali bebas, atau batas tak tertembus fluida ke syarat $\partial u/\partial n = h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat batas Neumann dengan arah normal luar $\mathbf{n}$ yang benar serta mengenali syarat kompatibilitas pada masalah Laplace Neumann.</p>
  <h4>Poin bahasan</h4><p>Definisi turunan berarah normal keluar $\frac{\partial u}{\partial n} = \nabla u \cdot \mathbf{n}$; hukum Fourier untuk ujung terisolasi $u_x(0,t)=0$; makna ujung dawai bebas bergerak vertikal; syarat $\oint_{\partial\Omega} \frac{\partial u}{\partial n}\,ds = 0$ pada $\Delta u = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas Neumann menetapkan turunan normal keluar fungsi pada batas domain: $\frac{\partial u}{\partial n}\Big|_{\partial\Omega} = h$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk interval 1D $[0, L]$, normal luar di $x=0$ adalah $-\hat{i}$ (sehingga $\frac{\partial u}{\partial n} = -u_x$) dan di $x=L$ adalah $+\hat{i}$ (sehingga $\frac{\partial u}{\partial n} = +u_x$). Pada Laplace Neumann: $\oint_{\partial\Omega} h\,ds = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batang panas $[0, L]$ terisolasi di kedua ujung, maka $u_x(0,t)=0$ dan $u_x(L,t)=0$. Jika panas dipompa masuk di $x=0$ dengan laju fluks $q_0 > 0$, hukum Fourier $q = -k u_x$ memberi $-k u_x(0,t) = q_0 \implies u_x(0,t) = -q_0/k$. Latihan: Periksa apakah masalah Laplace $\Delta u = 0$ pada $[0, 1]^2$ dengan $u_x(0,y)=0, u_x(1,y)=2, u_y(x,0)=0, u_y(x,1)=0$ memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Solusi masalah Laplace Neumann murni hanya tunggal hingga penambahan konstanta sembarang $u + C$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat kompatibilitas Buku 31 Bab 5 ke konteks dua dimensi pada teorema divergensi [S3].</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda minus pada normal keluar di tepi kiri $x=0$ sehingga arah fluks panas masuk dan keluar tertukar.</p>
  </details>
  <details>
  <summary><h3>C. Syarat batas Robin (konveksi dan beban pegas)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pendinginan Newton di ujung batang dan ujung dawai yang ditahan pegas elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat batas Robin $\frac{\partial u}{\partial n} + \beta u = g$ dari hukum pendinginan Newton serta memverifikasi tanda positif parameter $\beta$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan fluks konduksi dan konveksi Newton $-k u_x = h(u - T_\infty)$ di $x=L$; tanda di ujung kiri $x=0$ ($k u_x = h(u - T_\infty)$); interpretasi batas saat $h \to 0$ (Neumann) dan $h \to \infty$ (Dirichlet).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas Robin (jenis ketiga) mengaitkan secara linier nilai fungsi dan turunan normal keluarnya pada batas: $k\frac{\partial u}{\partial n} + h u = h T_\infty$ dengan $k, h > 0$ [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Di $x=L$: $u_x(L, t) + \frac{h}{k}(u(L, t) - T_\infty) = 0$. Di $x=0$: $-u_x(0, t) + \frac{h}{k}(u(0, t) - T_\infty) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang tembaga ($k=400\text{ W/(m}\cdot\text{K)}$) berujung di $x=L$ bersinggungan dengan udara $T_\infty = 25^\circ\text{C}$ dengan koefisien konveksi $h = 20\text{ W/(m}^2\cdot\text{K)}$. Maka rasio $h/k = 0{,}05\text{ m}^{-1}$, memberi $u_x(L,t) + 0{,}05(u(L,t) - 25) = 0$. Latihan: Tulis syarat Robin homogen di ujung kiri $x=0$ jika udara bersuhu $0^\circ\text{C}$ dengan rasio $h/k = 2\text{ m}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Radiasi Stefan-Boltzmann yang sebanding dengan $u^4 - T_\infty^4$ menghasilkan syarat batas nonlinier di luar lingkup linier buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung model Robin 1D dari Buku 29 dan Buku 31 ke formulasi PDP termal lengkap [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis $u_x(0, t) + \frac{h}{k} u(0, t) = 0$ di tepi kiri $x=0$ padahal itu menggambarkan pemanasan umpan balik tak stabil, bukan pendinginan.</p>
  </details>
  <details>
  <summary><h3>D. Syarat batas periodik dan syarat keteraturan geometri</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan cincin logam tertutup dan titik pusat cakram/bola dalam koordinat lengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat batas periodik untuk domain melingkar serta syarat keterbatasan (boundedness) pada koordinat kutub $r = 0$.</p>
  <h4>Poin bahasan</h4><p>Penyambungan nilai dan fluks pada cincin: $u(-L,t)=u(L,t)$ dan $u_x(-L,t)=u_x(L,t)$; periodisitas sudut $\theta \mapsto \theta + 2\pi$; alasan di pusat $r=0$ kita menuntut $|u(r,\theta)| \lt \infty$ alih-alih $u(0,\theta)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas periodik memperlakukan ujung $x=-L$ dan $x=L$ sebagai satu titik fisik yang sama pada suatu lingkaran keliling $2L$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cincin keliling $2L$: $u(-L, t) = u(L, t)$ dan $u_x(-L, t) = u_x(L, t)$. Cakram radius $R$: $u(r, \theta+2\pi) = u(r, \theta)$ dan $|u(0, \theta)| \lt \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu pada kawat cincin berjari-jari $R = 1/\pi\text{ m}$ (keliling $2\pi R = 2\text{ m}$) dimodelkan di $[-1, 1]$ dengan $u_t = \alpha u_{xx}$, $u(-1,t)=u(1,t)$, dan $u_x(-1,t)=u_x(1,t)$. Jika suhu awal $u(x,0) = 10 + 5\cos(\pi x)$, suhu akhir saat $t\to\infty$ adalah nilai rata-ratanya $10$. Latihan: Jelaskan mengapa pada cakram $r \le R$ titik $r=0$ tidak boleh diberi syarat $u(0,\theta)=0$ secara umum.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian eksplisit pada cakram menggunakan fungsi Bessel dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat keperiodikan deret Fourier penuh dari Kalkulus Buku 34 ke domain lingkar PDP [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan $u(-L,t)=u(L,t)$ tanpa menyertakan syarat kontinuitas turunan $u_x(-L,t)=u_x(L,t)$.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun masalah nilai batas eliptik lengkap</h3></summary>
  <p><strong>Catatan:</strong> Merakit persamaan Laplace/Poisson beserta syarat batas campuran di seluruh tepi daerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai formulasi lengkap masalah nilai batas eliptik pada persegi panjang atau cakram serta memeriksa apakah seluruh segmen batas telah tertutup.</p>
  <h4>Poin bahasan</h4><p>Pengecekan bahwa tidak ada segmen tepi $\partial\Omega$ yang tertinggal tanpa syarat; pembedaan masalah batas Dirichlet penuh, Neumann penuh, dan campuran; keunikan solusi saat minimal satu segmen memakai Dirichlet.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai batas campuran (mixed BVP) menggunakan Dirichlet pada sebagian tepi $\Gamma_D \subset \partial\Omega$ dan Neumann/Robin pada sisanya $\Gamma_N$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\Delta u = f$ di $\Omega$, $u = g$ di $\Gamma_D$, $\frac{\partial u}{\partial n} = h$ di $\Gamma_N$: jika $\Gamma_D$ berukuran positif, solusi klasik bersifat tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah dinding persegi $[0, a]\times[0, b]$ memiliki tepi kiri $x=0$ di suhu $100^\circ\text{C}$, tepi kanan $x=a$ di suhu $20^\circ\text{C}$, sedangkan tepi bawah $y=0$ dan atas $y=b$ terisolasi sempurna. Formulasi: $u_{xx}+u_{yy}=0$ pada $(0,a)\times(0,b)$, $u(0,y)=100$, $u(a,y)=20$, $u_y(x,0)=0$, $u_y(x,b)=0$. Solusi tunaknya adalah profil linier $u(x,y) = 100 - 80 x/a$. Latihan: Periksa apakah seluruh keempat syarat batas dan PDP dipenuhi oleh solusi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode numerik elemen hingga untuk geometri $\Omega$ tak beraturan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan formulasi eliptik utuh sebelum menggabungkan waktu dan ruang di Bab 8 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah nilai batas eliptik dengan membiarkan salah satu dari empat sisi persegi tanpa syarat batas apa pun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Masalah awal dan batas sekaligus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan syarat awal (Bab 6) dan syarat batas (Bab 7) menjadi paket formulasi baku masalah nilai awal-batas (IBVP) yang siap diserahkan ke metode penyelesaian.</p>
  <details>
  <summary><h3>A. Anatomi paket IBVP untuk persamaan panas 1D</h3></summary>
  <p><strong>Catatan:</strong> Menyusun empat komponen baku IBVP difusi: domain, PDP, dua syarat batas, dan satu syarat awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah nilai awal-batas lengkap untuk persamaan panas 1D pada $[0, L]\times(0, \infty)$ dan memeriksa konsistensi satuan tiap komponen.</p>
  <h4>Poin bahasan</h4><p>Domain ruang-waktu $(0, L)\times(0, \infty)$; PDP $u_t = \alpha u_{xx} + Q(x,t)$; syarat batas di $x=0$ dan $x=L$; syarat awal $u(x,0)=\phi(x)$; kondisi kompatibilitas sudut di $(0,0)$ dan $(L,0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah nilai awal-batas (Initial-Boundary Value Problem, IBVP) adalah sistem tertutup berisi PDP, syarat awal (IC), dan syarat batas (BC) yang bersama-sama menentukan solusi tunggal [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Format baku panas: $\text{PDP: } u_t = \alpha u_{xx}$ ($0\lt x\lt L, t>0$); $\text{BC: } B_0[u](0,t)=g_0(t), B_L[u](L,t)=g_L(t)$; $\text{IC: } u(x,0)=\phi(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang sepanjang $L=1\text{ m}$ dengan $\alpha=0{,}01\text{ m}^2/\text{s}$ bersuhu awal $\phi(x)=100\sin(\pi x)$ dan ujung dijaga $0^\circ\text{C}$. Kompatibilitas sudut di $x=0$: $\phi(0)=0=g_0(0)$; di $x=1$: $\phi(1)=0=g_L(0)$. Solusi mulusnya adalah $u(x,t)=100 e^{-0{,}01\pi^2 t}\sin(\pi x)$. Latihan: Periksa kompatibilitas sudut jika suhu awal diganti menjadi konstan $\phi(x) = 100^\circ\text{C}$ dengan ujung $0^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Ketidakcocokan di titik sudut (misalnya $\phi(0)=100$ tetapi $u(0,t)=0$) tetap memiliki solusi halus untuk $t > 0$ pada persamaan panas berkat sifat perataan parabolik.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 6 dan Bab 7 langsung ke studi kasus rambatan panas batang di Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Melupakan rentang domain $(0, L)\times(0,\infty)$ atau menuliskan $u(0,0)=0$ padahal seharusnya $u(0,t)=0$ untuk semua $t > 0$.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi paket IBVP untuk persamaan gelombang 1D</h3></summary>
  <p><strong>Catatan:</strong> Menyusun paket IBVP getaran dawai dengan dua syarat awal dan dua syarat batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan IBVP lengkap untuk persamaan gelombang 1D beserta syarat kompatibilitas posisi dan kecepatan di kedua sudut awal.</p>
  <h4>Poin bahasan</h4><p>Domain ruang-waktu $(0, L)\times(0, \infty)$; PDP $u_{tt} = c^2 u_{xx} + F(x,t)$; dua syarat batas ujung dawai; dua syarat awal posisi $\phi(x)$ dan kecepatan $\psi(x)$; kompatibilitas $\phi(0)=0, \phi(L)=0$ dan $\psi(0)=0, \psi(L)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada IBVP gelombang dawai terjepit, data awal harus cocok dengan posisi dan kecepatan nol di kedua ujung agar gelombang awal tidak langsung menciptakan patahan [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{PDP: } u_{tt} = c^2 u_{xx}$ ($0\lt x\lt L, t>0$); $\text{BC: } u(0,t)=u(L,t)=0$; $\text{IC: } u(x,0)=\phi(x), u_t(x,0)=\psi(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dawai sepanjang $L=1\text{ m}$ dengan $c=200\text{ m/s}$ dipetik di tengah setinggi $0{,}01\text{ m}$ (bentuk segitiga) lalu dilepas dari diam. $\phi(x) = 0{,}02x$ untuk $0\le x\le 0{,}5$ dan $0{,}02(1-x)$ untuk $0{,}5\le x\le 1$; $\psi(x)=0$. Kompatibilitas sudut terpenuhi: $\phi(0)=\phi(1)=0$. Latihan: Tulis IBVP lengkap untuk dawai yang ujung kirinya dijepit dan ujung kanannya bebas bergerak vertikal.</p>
  <h4>Batas Cakupan</h4><p>Karena persamaan gelombang tidak meratakan sudut, patahan awal di $x=0{,}5$ terus merambat sepanjang garis karakteristik untuk semua $t > 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh gelombang Bab 5 dan menyiapkan masalah yang diselesaikan dengan deret Fourier pada Buku 34 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan syarat batas $u_x(L,t)=0$ sebagai ujung tetap, padahal ujung tetap adalah $u(L,t)=0$ sedangkan $u_x(L,t)=0$ adalah ujung bebas.</p>
  </details>
  <details>
  <summary><h3>C. Menghomogenkan syarat batas dengan pergeseran solusi tunak</h3></summary>
  <p><strong>Catatan:</strong> Memecah $u(x, t) = u_s(x) + w(x, t)$ agar metode pemisahan peubah dapat bekerja pada batas tak homogen konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi IBVP panas dengan syarat batas tak homogen konstan menjadi penjumlahan solusi tunak $u_s(x)$ dan IBVP homogen $w(x, t)$.</p>
  <h4>Poin bahasan</h4><p>Mencari solusi tunak dengan menyetel $u_t = 0$ (menjadi PDB orde dua); memindahkan efek batas tak homogen dari BC ke IC baru $w(x,0) = \phi(x) - u_s(x)$; verifikasi bahwa $w$ memenuhi BC homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi keadaan tunak (steady-state) $u_s(x) = \lim_{t\to\infty} u(x,t)$ memenuhi PDB $u_s'' = 0$ (bila tanpa sumber) dan seluruh syarat batas konstan [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $u(x, t) = u_s(x) + w(x, t)$. Maka $w_t = \alpha w_{xx}$, $B_0[w]=B_L[w]=0$, dan $w(x, 0) = \phi(x) - u_s(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_t = \alpha u_{xx}$ di $[0, 1]$ dengan $u(0,t)=10$, $u(1,t)=30$, dan $u(x,0)=50$: setel $u_s''=0$ sehingga $u_s(x) = 10 + 20x$. Bagian transien $w(x,t)$ memenuhi $w_t=\alpha w_{xx}$, $w(0,t)=w(1,t)=0$, dan $w(x,0) = 50 - (10+20x) = 40 - 20x$. Latihan: Tentukan $u_s(x)$ dan syarat awal $w(x,0)$ jika $u(0,t)=100$, $u_x(1,t)=0$, dan $u(x,0)=20$.</p>
  <h4>Batas Cakupan</h4><p>Trik pengurangan $u_s(x)$ ini hanya berlaku bila syarat batas tak homogen bersifat konstan terhadap waktu $t$; untuk $g(t)$ bergantung waktu, gunakan fungsi pengangkat linier $v(x,t)$ yang memunculkan suku sumber efektif pada PDP untuk $w$.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik pengangkatan batas dari Buku 31 ke ruang-waktu PDP dan langsung dipakai pada Buku 34 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $u_s(x)$ dari syarat awal $\phi(x)$ sehingga $w(x,0)$ tetap diisi $\phi(x)$ yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Menghomogenkan batas bergantung waktu dan sumber</h3></summary>
  <p><strong>Catatan:</strong> Memperluas pergeseran ke batas $u(0,t)=g_0(t)$ dan $u(L,t)=g_L(t)$ memakai interpolasi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah IBVP dengan syarat batas bergantung waktu menjadi IBVP bersyarat batas homogen dengan suku sumber termodifikasi.</p>
  <h4>Poin bahasan</h4><p>Fungsi pengangkat waktu $v(x,t) = g_0(t) + \frac{g_L(t)-g_0(t)}{L}x$; substitusi $w = u - v$; perhitungan suku sumber baru $\tilde{Q} = Q - v_t + \alpha v_{xx}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pengangkat ruang-waktu $v(x,t)$ dibuat sesederhana mungkin (linier dalam $x$) agar $v_{xx}=0$ dan $B[v]=g(t)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t = \alpha u_{xx} + Q$, $u(0,t)=g_0(t)$, $u(L,t)=g_L(t)$: dengan $v(x,t) = g_0(t)(1-x/L) + g_L(t)(x/L)$, $w = u-v$ memenuhi $w_t = \alpha w_{xx} + Q - v_t$, $w(0,t)=w(L,t)=0$, $w(x,0)=\phi(x)-v(x,0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $u(0,t)=0$, $u(1,t)=5t$, $u_t = u_{xx}$, dan $u(x,0)=0$, pilih $v(x,t) = 5xt$. Maka $v_t = 5x$, $v_{xx}=0$, sehingga $w_t = w_{xx} - 5x$, $w(0,t)=w(1,t)=0$, dan $w(x,0)=0$. Latihan: Tulis IBVP untuk $w$ bila $u(0,t)=\sin t$, $u(2,t)=0$, dan $u_t = \alpha u_{xx}$.</p>
  <h4>Batas Cakupan</h4><p>Jika syarat batas memuat turunan (Neumann atau Robin), fungsi pengangkat $v(x,t)$ tetap dapat dipilih linier atau kuadratik dalam $x$ sesuai keperluan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 8C dan menyediakan formulasi siap pakai untuk ekspansi eigenfungsi tak homogen di Buku 34 [S2].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $-v_t$ ketika mengganti $u = w + v$ di ruas kiri persamaan panas.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun daftar periksa kelengkapan formulasi IBVP</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kelebihan atau kekurangan syarat pada setiap masalah ruang-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa sebuah formulasi IBVP lengkap, konsisten dimensinya, dan sesuai dengan tipe klasifikasi PDP-nya.</p>
  <h4>Poin bahasan</h4><p>Pengecekan jumlah IC sesuai orde waktu; jumlah BC sesuai orde ruang; rentang domain jelas; konsistensi satuan antara ruas kiri, kanan, IC, dan BC; pemeriksaan kompatibilitas sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Formulasi tertutup (closed formulation) memiliki tepat sejumlah data awal dan batas yang dibutuhkan oleh orde dan tipe PDP [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat 1D: panas ($u_t = \alpha u_{xx}$) butuh $1\text{ IC} + 2\text{ BC}$; gelombang ($u_{tt} = c^2 u_{xx}$) butuh $2\text{ IC} + 2\text{ BC}$; Laplace ($u_{xx}+u_{yy}=0$) butuh $0\text{ IC} + 4\text{ BC}$ (pada persegi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi formulasi $u_{tt} = 4u_{xx}$, $u(0,t)=0$, $u(1,t)=0$, $u(x,0)=\sin(\pi x)$: dinyatakan BELUM LENGKAP karena kurang $1\text{ IC}$ yakni kecepatan awal $u_t(x,0)$. Latihan: Audit formulasi $u_t = u_{xx}$, $u(0,t)=0$, $u(x,0)=x$, $u_t(x,0)=0$ di $[0,1]\times(0,\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini menyaring kesalahan formulasi tingkat awal; pembuktian formal keberadaan dan kestabilan dirangkum di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sekaligus menyiapkan verifikasi pada studi kasus Bab 16 dan Bab 18 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menghitung syarat batas hanya dari banyaknya batas fisik tanpa mengecek orde turunan terhadap masing-masing peubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menyusun model dari hukum kekekalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan panas, persamaan adveksi-difusi, dan persamaan gelombang langsung dari neraca fisika pada volume atur tipis $[x, x+\Delta x]$.</p>
  <details>
  <summary><h3>A. Kerangka umum neraca pada volume atur $[x, x+\Delta x]$</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan satu template penurunan yang menyatukan panas, massa, dan momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk hukum kekekalan diferensial $u_t + \phi_x = S$ dari neraca laju akumulasi = laju masuk - laju keluar + laju produksi.</p>
  <h4>Poin bahasan</h4><p>Konsep kerapatan besaran $u(x,t)$ (energi, massa, jumlah kendaraan); fluks $\phi(x,t)$ ke arah $+x$; laju sumber volumetrik $S(x,t)$; penerapan teorema dasar kalkulus dan limit $\Delta x \to 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum kekekalan integral pada selang $[x_1, x_2]$ menyatakan $\frac{d}{dt}\int_{x_1}^{x_2} u(x,t)\,dx = \phi(x_1,t) - \phi(x_2,t) + \int_{x_1}^{x_2} S(x,t)\,dx$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan menulis $\phi(x_1,t)-\phi(x_2,t) = -\int_{x_1}^{x_2} \phi_x(x,t)\,dx$ dan karena $[x_1, x_2]$ sembarang, diperoleh bentuk diferensial $u_t + \phi_x = S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kepadatan mobil di jalan raya adalah $\rho(x,t)$ (mobil/km) dan fluks $\phi = \rho v$ (mobil/jam) tanpa pintu masuk/keluar ($S=0$), maka $\rho_t + (\rho v)_x = 0$. Bila $v$ konstan, muncul persamaan adveksi murni $\rho_t + v\rho_x = 0$. Latihan: Tulis bentuk diferensial bila sepanjang jalan terdapat laju masuk konstan $r$ mobil/(km$\cdot$jam).</p>
  <h4>Batas Cakupan</h4><p>Bentuk diferensial menuntut $u$ dan $\phi$ terdiferensialkan kontinu; bila muncul gelombang kejut, bentuk integral tetap berlaku sementara bentuk diferensial harus diganti kondisi loncatan Rankine-Hugoniot.</p>
  <h4>Keterkaitan</h4><p>Menyediakan satu fondasi bersama untuk Subbab 9B sampai 9D serta studi kasus difusi Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada selisih fluks dengan menulis $\phi(x_2) - \phi(x_1)$ sehingga tanda difusivitas $\alpha$ menjadi negatif.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan persamaan panas dari hukum Fourier</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kekekalan energi termal dengan hukum konduksi Fourier $\phi = -k u_x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $c\rho u_t = (k u_x)_x + Q$ untuk batang berpenampang homogen $A_c$ beserta satuan SI setiap koefisien.</p>
  <h4>Poin bahasan</h4><p>Energi termal per panjang $c\rho A_c u$; hukum Fourier $\phi = -k u_x$ (panas mengalir dari panas ke dingin); sumber panas internal $Q(x,t)$; penyederhanaan koefisien konstan menuju $u_t = \alpha u_{xx}$ dengan $\alpha = k/(c\rho)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas termal $k$ [W/(m$\cdot$K)], kalor jenis $c$ [J/(kg$\cdot$K)], dan massa jenis $\rho$ [kg/m$^3$] menghasilkan difusivitas termal $\alpha = k/(c\rho)$ [m$^2$/s] [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $e = c\rho u$ dan $\phi = -k u_x$ ke $e_t + \phi_x = Q$: diperoleh $c\rho u_t - (k u_x)_x = Q \implies c\rho u_t = (k u_x)_x + Q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aluminium memiliki $k \approx 205\text{ W/(m}\cdot\text{K)}$, $c \approx 900\text{ J/(kg}\cdot\text{K)}$, dan $\rho \approx 2700\text{ kg/m}^3$. Difusivitas termalnya $\alpha = 205 / (900 \times 2700) \approx 8{,}44\times 10^{-5}\text{ m}^2/\text{s}$, sekitar $7$ kali lebih cepat meratakan panas dibandingkan baja. Latihan: Turunkan persamaan bila sisi samping batang kehilangan panas secara konveksi $-h_p (u - T_\infty)$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penampang batang terisolasi di sisi samping dan suhu seragam di seluruh irisan penampang (model 1D).</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke bentuk divergensi Subbab 3D dan soal cerita rambatan panas Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada hukum Fourier, yang secara keliru memprediksi panas mengalir dari dingin ke panas.</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan persamaan difusi massa dari hukum Fick</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan analogi matematis identik antara difusi zat kimia dan konduksi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan adveksi-difusi-reaksi $C_t + (v C)_x = (D C_x)_x + R(C)$ dari neraca massa dan hukum Fick pertama.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi zat terlarut $C(x,t)$ [mol/m$^3$ atau kg/m$^3$]; fluks gabungan adveksi-difusi $\phi = v C - D C_x$; suku reaksi orde satu $R(C) = -\lambda C$; identifikasi kesetaraan parameter $(\alpha \leftrightarrow D, u \leftrightarrow C)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien difusi $D > 0$ bersatuan m$^2$/s menghubungkan gradien konsentrasi dengan fluks difusi melalui hukum Fick pertama $J_{\text{dif}} = -D C_x$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_t + (v C - D C_x)_x = -\lambda C \implies C_t + v C_x = D C_{xx} - \lambda C$ (untuk $v, D$ konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Polutan terlarut di sungai yang mengalir dengan $v = 0{,}4\text{ m/s}$, difusi dispersi $D = 1{,}2\text{ m}^2/\text{s}$, dan laju peluruhan alami $\lambda = 0{,}01\text{ s}^{-1}$ dimodelkan dengan $C_t + 0{,}4 C_x = 1{,}2 C_{xx} - 0{,}01 C$. Latihan: Jika $D=0$ dan $v=0$, periksa bahwa solusinya meluruh sebagai $C(x,0)e^{-0{,}01 t}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk larutan encer di mana koefisien difusi $D$ tidak bergantung pada konsentrasi $C$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 5D dan langsung menjadi dasar kajian kasus difusi pada Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira satuan $D$ berbeda dari $\alpha$ atau melupakan suku $v_x C$ jika kecepatan aliran $v(x)$ berubah sepanjang saluran.</p>
  </details>
  <details>
  <summary><h3>D. Menurunkan persamaan gelombang dawai dari hukum Newton</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan $F = ma$ pada segmen dawai tegang tipis untuk mendapatkan $u_{tt} = c^2 u_{xx}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan gelombang 1D beserta asumsi simpangan kecil dan ekspresi kecepatan $c = \sqrt{T/\mu}$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya horizontal $T_2\cos\theta_2 = T_1\cos\theta_1 \approx T$; gaya vertikal neto $T(\sin\theta_2 - \sin\theta_1) + \mu\Delta x\, f$; pendekatan sudut kecil $\sin\theta \approx \tan\theta = u_x$; pembagian dengan $\mu\Delta x$ dan limit $\Delta x \to 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan dawai $T$ [N] dan kerapatan massa linier $\mu$ [kg/m] menghasilkan $c^2 = T/\mu$ [m$^2$/s$^2$] [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\mu\Delta x\, u_{tt} = T(u_x(x+\Delta x,t) - u_x(x,t)) + \mu\Delta x\, f(x,t) \implies u_{tt} = c^2 u_{xx} + f(x,t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah senar piano bermassa jenis linier $\mu = 0{,}004\text{ kg/m}$ ditegangkan dengan gaya $T = 640\text{ N}$. Kecepatan rambat gelombangnya adalah $c = \sqrt{640 / 0{,}004} = 400\text{ m/s}$. Jika panjang senar $L = 0{,}5\text{ m}$, frekuensi nada dasarnya $f_1 = c/(2L) = 400\text{ Hz}$. Latihan: Berapa kali lipat tegangan $T$ harus dinaikkan agar frekuensi nada dasar naik tepat satu oktaf ($2\times$)?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kekakuan lentur dawai (yang menambah suku $u_{xxxx}$), redaman udara, dan gerak longitudinal horizontal.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh dawai Subbab 5C dengan verifikasi dimensi dan asumsi model di Bab 17 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan $c$ sebanding lurus dengan tegangan $T$, padahal $c \propto \sqrt{T}$.</p>
  </details>
  <details>
  <summary><h3>E. Menurunkan persamaan Laplace dari keadaan tunak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana persamaan eliptik muncul sebagai limit jangka panjang ($u_t = 0$) dari persamaan panas atau difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan Laplace dan Poisson dua dimensi dari neraca fluks Fourier tanpa akumulasi waktu.</p>
  <h4>Poin bahasan</h4><p>Neraca energi pada persegi kecil $\Delta x \times \Delta y$: fluks masuk-keluar arah $x$ dan $y$; penyetelan $\partial u/\partial t = 0$; identifikasi $Q/k = -f$ pada persamaan Poisson $\Delta u = f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keadaan tunak (steady-state) adalah kondisi di mana seluruh turunan terhadap waktu lenyap ($u_t = 0$) sehingga sistem berada dalam keseimbangan fluks [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$-(k u_x)_x - (k u_y)_y = Q \implies u_{xx} + u_{yy} = -Q/k$ (untuk $k$ konstan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah pelat persegi panas homogen dengan sumber pemanas listrik seragam $Q > 0$ memenuhi $u_{xx} + u_{yy} = -Q/k \lt 0$. Tanda negatif menunjukkan kelengkungan cekung ke bawah (suhu di tengah lebih tinggi daripada di tepi). Latihan: Jelaskan arti tanda fisis jika $Q = 0$ (tidak ada sumber atau penyerap internal).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan dua dimensi mengasumsikan pelat tipis dengan permukaan atas dan bawah terisolasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5A, Bab 7E, dan Bab 9B dalam satu kesatuan penurunan hukum kekekalan [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada persamaan Poisson dengan menulis $\Delta u = +Q/k$ untuk sumber panas positif $Q > 0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peubah tanpa dimensi pada persamaan parsial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan teknik penskalaan ruang, waktu, dan variabel terikat untuk mereduksi parameter fisik yang banyak menjadi sedikit bilangan tak berdimensi.</p>
  <details>
  <summary><h3>A. Memilih skala karakteristik ruang, waktu, dan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah $(x, t, u)$ menjadi $(\hat{x}, \hat{t}, \hat{u})$ berdasarkan skala alami geometri dan data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan penskalaan $x = L\hat{x}$, $t = \tau\hat{t}$, $u = U_0\hat{u}$ dan menerapkan aturan rantai secara tepat pada turunan parsial.</p>
  <h4>Poin bahasan</h4><p>Pemilihan skala panjang $L$ dari domain $[0, L]$; pemilihan skala waktu $\tau$ dari laju fisik (difusi $L^2/\alpha$ atau gelombang $L/c$); transformasi turunan $\partial_x = \frac{1}{L}\partial_{\hat{x}}$ dan $\partial_{xx} = \frac{1}{L^2}\partial_{\hat{x}\hat{x}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah tak berdimensi adalah rasio antara suatu besaran fisik dengan skala acuan tetap bersatuan sama, sehingga bernilai murni tanpa satuan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rantai: $u_t = \frac{U_0}{\tau}\hat{u}_{\hat{t}}$, $u_x = \frac{U_0}{L}\hat{u}_{\hat{x}}$, dan $u_{xx} = \frac{U_0}{L^2}\hat{u}_{\hat{x}\hat{x}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $u_t = \alpha u_{xx}$ pada $[0, L]$, substitusi memberi $\frac{U_0}{\tau}\hat{u}_{\hat{t}} = \frac{\alpha U_0}{L^2}\hat{u}_{\hat{x}\hat{x}}$. Dengan memilih skala waktu difusi $\tau = L^2/\alpha$, semua parameter hilang dan muncul bentuk bersih $\hat{u}_{\hat{t}} = \hat{u}_{\hat{x}\hat{x}}$ pada $[0, 1]$. Latihan: Pilih skala waktu $\tau$ untuk persamaan gelombang $u_{tt} = c^2 u_{xx}$ pada $[0, L]$ agar menjadi $\hat{u}_{\hat{t}\hat{t}} = \hat{u}_{\hat{x}\hat{x}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah tipe klasifikasi persamaan karena penskalaan konstan positif selalu mempertahankan tanda $B^2 - 4AC$.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan model dari Bab 9 sehingga tabel klasifikasi Bab 12 dan solusi umum menjadi universal [S3].</p>
  <h4>Kesalahan umum</h4><p>Melupakan pangkat dua pada $L^2$ saat mensubstitusi turunan kedua $u_{xx} = \frac{U_0}{L^2}\hat{u}_{\hat{x}\hat{x}}$.</p>
  </details>
  <details>
  <summary><h3>B. Menemukan bilangan tak berdimensi: Peclet, Biot, dan Damkohler</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pengelompokan parameter yang tersisa memiliki tafsir perbandingan dua laju fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bilangan Peclet ($Pe$), Biot ($Bi$), dan Damkohler ($Da$) langsung dari proses nondimensionalisasi PDP dan syarat batas Robin.</p>
  <h4>Poin bahasan</h4><p>Peclet $Pe = vL/D$ dari adveksi-difusi; Biot $Bi = hL/k$ dari syarat batas Robin $u_x + (h/k)u = 0$; Damkohler $Da = \lambda L^2/D$ dari difusi-reaksi; pembacaan dominasi suku dari nilai kecil/besar bilangan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Biot $Bi = hL/k$ membandingkan hambatan konduksi internal batang dengan hambatan konveksi di permukaan ujungnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Adveksi-difusi-reaksi tak berdimensi (dengan $\tau = L^2/D$): $\hat{u}_{\hat{t}} + Pe\,\hat{u}_{\hat{x}} = \hat{u}_{\hat{x}\hat{x}} - Da\,\hat{u}$. Syarat Robin di $\hat{x}=1$: $\hat{u}_{\hat{x}} + Bi\,\hat{u} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah saluran $L=10\text{ m}$ dengan $v=0{,}5\text{ m/s}$ dan $D=0{,}1\text{ m}^2/\text{s}$ memiliki $Pe = 50 \gg 1$, artinya transportasi zat sangat didominasi oleh aliran (adveksi) dibandingkan penyebaran difusi. Latihan: Jika $Bi = 0{,}01 \ll 1$ pada suatu batang, apakah suhu di sepanjang batang hampir seragam atau bergradien tajam?</p>
  <h4>Batas Cakupan</h4><p>Analisis skala ini mengasumsikan nilai turunan tak berdimensi $\hat{u}_{\hat{x}}, \hat{u}_{\hat{x}\hat{x}}$ berorde $O(1)$ di sebagian besar domain; di dalam lapisan batas tipis, asumsi ini dapat gugur.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 5D dan Subbab 7C ke penyederhanaan model rekayasa pada Bab 17 dan Bab 18 [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua suku berdasarkan angka mentah koefisiennya (seperti $v=0{,}5$ vs $D=0{,}1$) sebelum membuat persamaan tak berdimensi.</p>
  </details>
  <details>
  <summary><h3>C. Menyederhanakan persamaan dengan mengabaikan suku kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana mengabaikan suku berkoefisien kecil menghasilkan model hampiran yang lebih mudah dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan suku mana yang boleh diabaikan pada limit $Pe \ll 1$, $Pe \gg 1$, atau $Da \ll 1$, beserta peringatan munculnya lapisan batas.</p>
  <h4>Poin bahasan</h4><p>Limit difusi murni ($Pe \ll 1$); limit adveksi murni ($Pe \gg 1$) yang menurunkan orde persamaan dari 2 ke 1; hilangnya syarat batas kanan bila turunan tertinggi diabaikan (perturbasi singular).</p>
  <h4>Definisi &amp; notasi</h4><p>Perturbasi singular terjadi ketika koefisien turunan tertinggi mendekati nol sehingga batas domain tertentu tidak dapat lagi dipenuhi oleh solusi limit [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\varepsilon \hat{u}_{\hat{x}\hat{x}} - \hat{u}_{\hat{x}} = 0$ dengan $\varepsilon = 1/Pe \ll 1$: pada daerah luar diperoleh $\hat{u}_{\hat{x}}=0$ (konstan), sementara perubahan tajam terjadi pada lapisan batas selebar $O(\varepsilon)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\varepsilon = 0{,}01$ pada $\varepsilon u'' - u' = 0$, $u(0)=0, u(1)=1$, solusi eksaknya $\frac{e^{x/\varepsilon}-1}{e^{1/\varepsilon}-1}$ hampir $0$ di $[0, 0{,}95]$ lalu melesat tajam ke $1$ di pita sempit $[0{,}95; 1]$. Latihan: Jelaskan mengapa mengabaikan $\varepsilon u''$ secara naif gagal memenuhi kedua syarat batas sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Metode ekspansi asimtotik tanding (matched asymptotic expansions) untuk menghitung profil lapisan batas berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung risiko salah menaksir tipe model pada Bab 17 dengan ketelitian batas cakupan di Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku difusi $\frac{1}{Pe}u_{xx}$ tanpa menyadari bahwa jumlah syarat batas berkurang dari dua menjadi satu.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung pergeseran suhu acuan $\hat{u} = (u - T_\infty)/(T_0 - T_\infty)$</h3></summary>
  <p><strong>Catatan:</strong> Membuat syarat batas tak homogen konstan menjadi homogen nol melalui pergeseran titik nol skala suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai transformasi afin pada peubah terikat untuk menormalkan suhu awal dan suhu lingkungan ke rentang $[0, 1]$.</p>
  <h4>Poin bahasan</h4><p>Pengurangan suhu lingkungan $T_\infty$ (tidak mengubah turunan); pembagian dengan selisih karakteristik $T_0 - T_\infty$; keuntungan nilai hasil universal antara $0$ dan $1$ untuk semua kondisi awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu tak berdimensi $\hat{u} = \frac{u - T_\infty}{T_0 - T_\infty}$ bernilai $1$ saat $u = T_0$ dan $0$ saat $u = T_\infty$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi $u = T_\infty + (T_0 - T_\infty)\hat{u}$ mengubah $u_t = \alpha u_{xx}$, $u(0,t)=T_\infty$, $u(x,0)=T_0$ menjadi $\hat{u}_{\hat{t}} = \hat{u}_{\hat{x}\hat{x}}$, $\hat{u}(0,\hat{t})=0$, $\hat{u}(\hat{x},0)=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang bersuhu awal $120^\circ\text{C}$ dicelupkan ke air bersuhu $20^\circ\text{C}$. Jika model tak berdimensi menunjukkan $\hat{u}(0{,}5; 0{,}2) = 0{,}4$, maka suhu fisiknya adalah $u = 20 + (120-20)(0{,}4) = 60^\circ\text{C}$. Latihan: Hitung nilai $\hat{u}$ jika suhu terukur di titik tersebut adalah $35^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran ini bekerja paling baik jika hanya ada satu suhu referensi batas $T_\infty$; jika kedua ujung memiliki suhu berbeda $T_1 \neq T_2$, pilih $T_\infty = T_1$ sehingga satu ujung menjadi $0$ dan ujung lain menjadi $1$.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik homogenisasi Subbab 8C dengan penyajian hasil studi kasus panas Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Membagi $u$ langsung dengan $T_0$ dalam satuan Celsius ($^\circ\text{C}$) padahal $0^\circ\text{C}$ bukan nol mutlak; pengurangan $T_\infty$ membuat transformasi tetap sah dalam Celsius maupun Kelvin.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa konsistensi dimensi sebagai alat audit cepat</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pengecekan satuan SI untuk menangkap kesalahan aljabar sebelum menghitung solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kesamaan dimensi setiap suku dalam PDP, syarat batas, syarat awal, dan solusi akhir.</p>
  <h4>Poin bahasan</h4><p>Dimensi turunan parsial $[u_t] = [u]/[T]$ dan $[u_{xx}] = [u]/[L]^2$; pengujian otomatis semua parameter di dalam argumen fungsi $\sin, \cos, \exp$ (wajib tak berdimensi); deteksi suku hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Homogenitas dimensional menuntut setiap suku yang dijumlahkan atau disamakan dalam suatu persamaan fisika memiliki dimensi fundamental (M, L, T, $\Theta$) yang identik [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t = \alpha u_{xx}$: $[\alpha] = [u_t]/[u_{xx}] = ([u]/T)/([u]/L^2) = L^2/T$. Untuk argumen $e^{-\alpha k^2 t}$: $[L^2/T][L^{-2}][T] = 1$ (tak berdimensi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seorang penulis memperoleh solusi $u(x,t) = e^{-\alpha \pi t/L}\sin(\pi x/L)$, uji dimensi eksponen memberi $(L^2/T)(T/L) = L \neq 1$, sehingga langsung ketahuan lupa mengkuadratkan $\pi/L$ menjadi $\pi^2/L^2$. Latihan: Periksa dimensi persamaan gelombang teredam $u_{tt} + \gamma u_t = c^2 u_{xx}$ untuk menentukan satuan SI dari $\gamma$.</p>
  <h4>Batas Cakupan</h4><p>Audit dimensi hanya mendeteksi kesalahan satuan atau pangkat parameter, bukan kesalahan faktor angka konstan seperti $2$ atau $\pi$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan berfungsi sebagai saringan cepat dalam seluruh latihan Bab 14 sampai Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ekspresi $\sin(x)$ tanpa skala panjang $L$ pada masalah fisik di mana $x$ bersatuan meter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tafsiran jenis persamaan pada perilaku solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan label eliptik, parabolik, dan hiperbolik menjadi sifat perilaku kualitatif solusi yang bisa dibayangkan langsung oleh pembaca.</p>
  <details>
  <summary><h3>A. Efek perataan (smoothing effect) vs pelestarian sudut</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bagaimana ketaksambungan data awal cepat menghilang pada persamaan panas tetapi bertahan abadi pada gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi apakah diskontinuitas data awal akan langsung halus atau terus merambat berdasarkan tipe klasifikasi PDP.</p>
  <h4>Poin bahasan</h4><p>Persamaan panas meratakan fungsi tangga menjadi $C^\infty$ untuk setiap $t > 0$; persamaan Laplace menghasilkan fungsi analitik di dalam domain; persamaan gelombang mempertahankan patahan dan loncatan sepanjang karakteristik.</p>
  <h4>Definisi &amp; notasi</h4><p>Efek perataan menyatakan bahwa solusi $u(\cdot, t)$ memiliki kehalusan lebih tinggi daripada data awal $u(\cdot, 0)$ untuk setiap $t > 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode Fourier ke-$n$: pengali panas adalah $e^{-\alpha n^2 \pi^2 t / L^2}$ (meluruh super-cepat terhadap $n$); pengali gelombang adalah $\cos(c n \pi t / L)$ (amplitudo tetap $1$ untuk semua $n$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $t = 0{,}01$ dengan $\alpha = 1, L = \pi$, mode ke-$10$ pada panas menyusut menjadi $e^{-100(0{,}01)} = e^{-1} \approx 0{,}368$ dan mode ke-$30$ menjadi $e^{-9} \approx 0{,}00012$. Pada gelombang, baik mode ke-$10$ maupun ke-$30$ tetap berosilasi penuh tanpa redaman. Latihan: Jelaskan perbedaan bentuk profil awal persegi pada $t=0{,}1$ jika diproses oleh persamaan panas vs persamaan gelombang.</p>
  <h4>Batas Cakupan</h4><p>Redaman viskos atau gesekan udara pada gelombang teredam melemahkan mode tinggi secara bertahap namun tidak setajam difusi murni.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat kualitatif Bab 5 dengan implikasi numerik dan kestabilan pada Subbab 11D [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan patahan dawai petik berubah menjadi kurva halus bulat seiring berjalannya waktu pada model gelombang ideal tanpa redaman.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip nilai maksimum untuk tipe eliptik dan parabolik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan batas fisik bahwa suhu tertinggi tidak mungkin muncul spontan di tengah batang tanpa sumber panas internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prinsip nilai maksimum lemah pada persamaan Laplace dan panas untuk membatasi solusi serta membuktikan ketunggalan.</p>
  <h4>Poin bahasan</h4><p>Pernyataan prinsip maksimum untuk $\Delta u = 0$ (ekstremum tercapai di $\partial\Omega$); versi parabolik pada $[0, L]\times[0, T]$ (ekstremum di batas parabolik: $t=0, x=0, x=L$); mengapa prinsip maksimum GAGAL pada persamaan gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas parabolik $\Gamma_T$ dari persegi ruang-waktu $(0, L)\times(0, T)$ terdiri atas alas awal $t=0$ dan kedua sisi tegak $x=0, x=L$, tidak termasuk atap $t=T$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t = \alpha u_{xx}$ pada $(0, L)\times(0, T)$: $\min_{\Gamma_T} u \le u(x, t) \le \max_{\Gamma_T} u$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika batang bersuhu awal antara $20^\circ\text{C}$ dan $80^\circ\text{C}$ serta kedua ujungnya dijaga di $20^\circ\text{C}$ tanpa pemanas internal, suhu di seluruh titik batang untuk semua $t > 0$ pasti berada di rentang $[20, 80]^\circ\text{C}$. Sebaliknya, pada dawai bergetar ($\phi=0, \psi>0$), simpangan tengah dapat melampaui nilai awal $0$. Latihan: Gunakan prinsip maksimum untuk membuktikan bahwa dua solusi $u_1, u_2$ persamaan Laplace dengan data Dirichlet sama pasti identik.</p>
  <h4>Batas Cakupan</h4><p>Prinsip maksimum gagal bila ada sumber panas internal positif $Q > 0$ atau suku pertumbuhan reaksi $+r u$ ($r > 0$).</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat pembuktian ketunggalan dan kestabilan Hadamard yang ringkas pada Bab 19 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan prinsip nilai maksimum pada persamaan gelombang lalu menyimpulkan simpangan maksimum dawai tidak bisa melebihi simpangan awalnya saat kecepatan awal tak nol.</p>
  </details>
  <details>
  <summary><h3>C. Kekekalan energi pada persamaan gelombang hiperbolik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa gelombang ideal menyimpan energi kinetik dan potensial yang totalnya konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan energi total gelombang $E(t)$ dan membuktikan $\frac{dE}{dt} = 0$ untuk syarat batas Dirichlet atau Neumann homogen.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik $\frac{1}{2}\int_0^L u_t^2\,dx$; energi potensial elastis $\frac{c^2}{2}\int_0^L u_x^2\,dx$; penurunan $dE/dt$ lewat integrasi parsial; bukti ketunggalan solusi gelombang dari $E(0)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsional energi gelombang 1D didefinisikan sebagai $E(t) = \frac{1}{2}\int_0^L \left(u_t^2 + c^2 u_x^2\right) dx$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{dE}{dt} = \int_0^L (u_t u_{tt} + c^2 u_x u_{xt})\,dx = \left[c^2 u_x u_t\right]_0^L + \int_0^L u_t(u_{tt} - c^2 u_{xx})\,dx = 0$ bila $u_t u_x = 0$ di batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika selisih dua solusi $w = u_1 - u_2$ memiliki $w(x,0)=0$ dan $w_t(x,0)=0$, maka $E_w(0) = 0$. Karena $E_w(t) = E_w(0) = 0$ dan integran tak negatif, wajib $w_t = 0$ dan $w_x = 0$, sehingga $w \equiv 0$. Latihan: Hitung $dE/dt$ bila ditambahkan redaman $-2\gamma u_t$ ($\gamma > 0$) pada persamaan gelombang.</p>
  <h4>Batas Cakupan</h4><p>Jika terdapat syarat batas Robin atau paksa luar $g(t)$, energi total tidak lagi konstan karena adanya kerja yang masuk atau keluar lewat batas.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9D dengan bukti ketunggalan gelombang pada Bab 19 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan energi $\int u_t^2 + \alpha u_x^2\,dx$ konstan pada persamaan panas; pada panas, energi $L^2$ selalu meluruh monoton.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi tipe persamaan terhadap metode numerik dasar</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi awal mengapa tipe eliptik diselesaikan sebagai sistem matriks serentak, sedangkan parabolik dan hiperbolik dihitung melangkah maju dalam waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan strategi diskretisasi beda hingga dasar (iteratif global vs maju waktu) dan memahami batas langkah waktu kestabilan.</p>
  <h4>Poin bahasan</h4><p>Skema eksplisit panas ($r = \alpha \Delta t / \Delta x^2 \le 1/2$); syarat Courant-Friedrichs-Lewy (CFL) gelombang ($\nu = c \Delta t / \Delta x \le 1$); sistem aljabar linier simultan untuk Laplace.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Courant $\nu = c \Delta t / \Delta x$ menyatakan rasio jarak tempuh gelombang fisik terhadap ukuran sel grid dalam satu langkah waktu [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kestabilan eksplisit 1D: panas $\Delta t \le \frac{\Delta x^2}{2\alpha}$; gelombang $\Delta t \le \frac{\Delta x}{c}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\Delta x = 0{,}01\text{ m}$ dan $\alpha = 1$, skema eksplisit panas menuntut $\Delta t \le 5\times 10^{-5}\text{ s}$ (sangat ketat karena $\Delta x^2$!). Untuk gelombang dengan $c=1$, batas CFL hanyalah $\Delta t \le 0{,}01\text{ s}$. Latihan: Hitung batas maksimum $\Delta t$ untuk skema eksplisit panas bila $\Delta x$ diperkecil setengah kali.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam skema implisit Crank-Nicolson dan analisis kestabilan von Neumann berada pada cabang Metode Numerik.</p>
  <h4>Keterkaitan</h4><p>Menyambung domain ketergantungan Subbab 6C dengan alasan praktis memilih $\Delta t$ saat simulasi [S3].</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\Delta t = \Delta x$ pada skema eksplisit persamaan panas tanpa memeriksa faktor $\Delta x^2$ sehingga simulasi langsung meledak tak hingga.</p>
  </details>
  <details>
  <summary><h3>E. Menghubungkan perilaku fisis dengan pemilihan syarat batas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca selalu memverifikasi apakah gejala fisis yang diharapkan cocok dengan tipe PDP dan batas yang dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kelayakan fisik sebuah model PDP dengan membandingkan kecepatan rambat, kekekalan, dan efek perataan terhadap fenomena nyata.</p>
  <h4>Poin bahasan</h4><p>Uji tanda redaman/difusivitas ($\alpha > 0$); uji batas fisik suhu ($T$ tidak negatif dalam Kelvin); uji rambatan suara/getaran (wajib kecepatan hingga $c$); deteksi cepat anomali formulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan kewajaran fisis (sanity check) adalah pengujian kualitatif sifat solusi sebelum melakukan komputasi simbolik maupun numerik [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat tiga besaran: (1) tanda $\alpha > 0$ untuk perataan; (2) tanda $c^2 > 0$ untuk osilasi gelombang; (3) arah normal luar $\mathbf{n}$ untuk tanda fluks batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seseorang merumuskan persamaan difusi polutan dengan $C_t = -0{,}5 C_{xx}$, uji kewajaran langsung menolaknya karena koefisien negatif akan memusatkan polutan menjadi puncak tak hingga alih-alih menyebarkannya. Latihan: Mengapa model gelombang akustik tidak tepat memakai persamaan Laplace meskipun kedua peubahnya berupa medan kontinu?</p>
  <h4>Batas Cakupan</h4><p>Pengecekan kualitatif tidak menggantikan pembuktian analitis lengkap, namun mencegah kesalahan fatal sejak awal pemodelan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebagai bekal langsung bagi tabel rujukan Bab 12 dan audit kesalahan Bab 13 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menerima bulat-bulat persamaan hasil penurunan aljabar yang koefisiennya bertanda keliru hanya karena format simboliknya terlihat rapi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun tabel rujukan cepat lintas kelas PDP linier orde dua: diskriminan, bentuk kanonik, karakteristik, kebutuhan data, serta contoh aplikasi fisik.</p>
  <details>
  <summary><h3>A. Tabel induk diskriminan dan bentuk kanonik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan satu lembar acuan utama untuk eliptik, parabolik, dan hiperbolik beserta varian tandanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel induk untuk mencocokkan nilai $B^2 - 4AC$ ke bentuk kanonik dan jumlah keluarga karakteristik real secara tepat.</p>
  <h4>Poin bahasan</h4><p>Baris eliptik ($\Delta_D \lt 0$, $u_{\xi\xi}+u_{\eta\eta}$, 0 karakteristik real); baris parabolik ($\Delta_D=0$, $u_{\xi\xi}$, 1 karakteristik real); baris hiperbolik ($\Delta_D>0$, $u_{\xi\xi}-u_{\eta\eta}$ atau $u_{\xi\eta}$, 2 karakteristik real).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi penulisan tabel menggunakan $A u_{xx} + B u_{xy} + C u_{yy} + D u_x + E u_y + F u = G$ dengan $\Delta_D = B^2 - 4AC$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanda $\Delta_D \to$ tipe $\to$ bentuk kanonik $\to$ banyaknya kurva karakteristik real.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $u_{xx} - 2u_{xy} + 2u_{yy} = 0$, $A=1, B=-2, C=2 \implies \Delta_D = 4 - 8 = -4 \lt 0$. Menurut tabel induk: tipe eliptik, $0$ karakteristik real, bentuk kanonik $u_{\xi\xi}+u_{\eta\eta}+\dots=0$. Latihan: Lengkapi seluruh kolom tabel untuk $u_{xx} - 2u_{xy} + u_{yy} + u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Kasus degenerat $A=B=C=0$ tidak masuk ke baris parabolik karena ordenya turun menjadi satu atau nol.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 3 dan Bab 4 menjadi acuan kerja cepat saat mengerjakan Bab 14 [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Membaca baris tabel parabolik dengan menganggap tidak ada karakteristik sama sekali, padahal ada tepat $1$ keluarga karakteristik real.</p>
  </details>
  <details>
  <summary><h3>B. Tabel pasangan persamaan fisika dan syarat tambahan baku</h3></summary>
  <p><strong>Catatan:</strong> Memetakan enam persamaan klasik (Laplace, Poisson, Helmholtz, panas, adveksi-difusi, gelombang) ke pasangan IC/BC yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih paket syarat awal dan syarat batas yang tepat untuk enam persamaan fisika matematika standar.</p>
  <h4>Poin bahasan</h4><p>Kolom persamaan, tipe, domain khas, jumlah IC, jumlah BC, dan contoh fisik; pembedaan jelas antara domain terbatas vs tak terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel pasangan data baku menyajikan konfigurasi minimal yang menjamin kewellposisan masalah linier [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laplace/Poisson: $0$ IC + BC penuh di $\partial\Omega$. Panas/adveksi-difusi: $1$ IC + $2$ BC (1D). Gelombang/telegrafis: $2$ IC + $2$ BC (1D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk masalah Poisson 2D $\Delta u = -Q/k$ pada cakram $r \lt R$, tabel menetapkan $0$ IC dan $1$ syarat batas menyeluruh pada keliling $r=R$ (plus syarat keterbatasan di $r=0$ bila memakai koordinat kutub). Latihan: Susun baris tabel untuk persamaan lentur balok dinamis $u_{tt} + a^2 u_{xxxx} = 0$ (catatan: orde 4 ruang butuh 4 BC).</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan berorde lebih tinggi seperti biharmonik atau balok Euler-Bernoulli, aturan jumlah BC adalah setengah dari orde ruang di tiap ujung.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 5 sampai Bab 8 untuk kebutuhan formulasi cepat pada Bab 15 dan Bab 16 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kebutuhan syarat batas persamaan panas ($u_{xx}$, butuh 2 BC) dengan persamaan adveksi murni ($u_x$, butuh 1 BC di batas masuk saja).</p>
  </details>
  <details>
  <summary><h3>C. Tabel syarat batas dan terjemahan fisisnya</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan kalimat deskriptif soal cerita teknik ke ekspresi matematis Dirichlet, Neumann, Robin, atau periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi kalimat fisis (suhu tetap, terisolasi, pendinginan udara, ujung dijepit, ujung bebas, cincin tertutup) ke persamaan batas yang benar.</p>
  <h4>Poin bahasan</h4><p>Padanan termal (Fourier/Newton); padanan mekanik (dawai/membran); padanan elektrostatika (potensial/kerapatan muatan permukaan); konvensi tanda di ujung kiri $x=0$ dan kanan $x=L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kamus batas fisis-matematis menyandingkan ungkapan domain teknik langsung dengan operator batas $\mathcal{B}[u]=g$ [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu tetap $\leftrightarrow u=T_0$; terisolasi $\leftrightarrow u_x=0$; konveksi di $x=L \leftrightarrow k u_x + h(u-T_\infty)=0$; ujung bebas dawai $\leftrightarrow u_x=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kalimat 'ujung kanan batang dilindungi selimut asbes sempurna' diterjemahkan menjadi syarat Neumann homogen $u_x(L,t)=0$. Kalimat 'ujung kiri batang dicelupkan ke es mencair' diterjemahkan menjadi $u(0,t)=0$. Latihan: Terjemahkan 'ujung kanan dawai diikat pada cincin ringan yang meluncur tanpa gesekan di tiang vertikal' ke syarat batas matematis.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada geometri batas rata tegak lurus sumbu $x$; untuk batas miring atau lengkung, ganti $u_x$ dengan turunan normal keluar $\nabla u \cdot \mathbf{n}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7 dengan latihan menerjemahkan soal cerita pada Bab 15 dan Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menerjemahkan 'ujung dawai bebas' menjadi $u(L,t)=0$ karena mengira kata bebas berarti bernilai nol.</p>
  </details>
  <details>
  <summary><h3>D. Tabel bilangan tak berdimensi umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus, dimensi, dan makna rezim kecil/besar bagi Peclet, Biot, Fourier, dan Courant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan bilangan tak berdimensi utama dalam model difusi, adveksi, dan simulasi gelombang.</p>
  <h4>Poin bahasan</h4><p>Fourier $Fo = \alpha t / L^2$ (waktu difusi); Peclet $Pe = vL/D$ (adveksi vs difusi); Biot $Bi = hL/k$ (konveksi batas vs konduksi); Courant $CFL = c\Delta t / \Delta x$ (kestabilan grid).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Fourier $Fo = \alpha t / L^2$ adalah peubah waktu tak berdimensi alami pada konduksi panas [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua bilangan memiliki dimensi $1$ (tak berdimensi): $[Fo]=[Pe]=[Bi]=[CFL]=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batang $L=0{,}2\text{ m}$, $\alpha = 10^{-5}\text{ m}^2/\text{s}$, waktu $t = 4000\text{ s}$ menghasilkan $Fo = (10^{-5}\times 4000)/0{,}04 = 1{,}0$, menandakan suhu sudah sangat mendekati kondisi tunak. Latihan: Hitung bilangan Biot untuk pelat tebal $L=0{,}05\text{ m}$, $k=50\text{ W/(m}\cdot\text{K)}$, dan $h=10\text{ W/(m}^2\cdot\text{K)}$.</p>
  <h4>Batas Cakupan</h4><p>Definisi panjang karakteristik $L$ dapat berbeda (misalnya setengah tebal pelat vs diameter silinder) bergantung pada konvensi geometri.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10 langsung ke kajian kasus difusi pada Bab 18 [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa menyamakan satuan panjang (misalnya $L$ dalam cm sedangkan $\alpha$ dalam m$^2$/s) ketika menghitung $Fo$.</p>
  </details>
  <details>
  <summary><h3>E. Tabel ringkas sifat kualitatif tiga tipe kanonik</h3></summary>
  <p><strong>Catatan:</strong> Lembar perbandingan satu pandang untuk efek perataan, prinsip maksimum, pembalikan waktu, dan kecepatan sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan eliptik, parabolik, dan hiperbolik secara cepat pada lima indikator perilaku kualitatif.</p>
  <h4>Poin bahasan</h4><p>Kecepatan sinyal ($\infty, \infty, c$); perataan data (ya, ya, tidak); prinsip maksimum (ya, ya, tidak); ketebalikan waktu (tidak relevan, tidak, ya); kekekalan energi gelombang (tidak, meluruh, ya).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks perilaku kualitatif adalah instrumen verifikasi cepat apakah sebuah solusi hasil komputasi masuk akal secara matematis [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga baris (eliptik, parabolik, hiperbolik) $\times$ lima kolom indikator perilaku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika grafik numerik persamaan panas tanpa sumber menunjukkan osilasi naik-turun melampaui batas awal, tabel ini segera mengonfirmasi adanya pelanggaran prinsip maksimum (kemungkinan ketidakstabilan numerik $\Delta t$ terlalu besar). Latihan: Gunakan tabel untuk membedakan hasil simulasi $u_t = u_{xx}$ dari $u_{tt} = u_{xx}$ bila keduanya diberi data awal pulsa segitiga.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk bentuk linier koefisien tetap tanpa sumber paksa atau suku reaksi pertumbuhan positif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebagai lembar acuan kerja sebelum membedah kesalahan umum di Bab 13 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat kekekalan energi berlaku pada ketiga tipe kanonik hanya karena sama-sama berasal dari hukum kekekalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis enam kesalahan klasik yang paling sering menjebak mahasiswa dan praktisi saat mengklasifikasikan serta memformulasi PDP.</p>
  <details>
  <summary><h3>A. Mengabaikan tanda ketika memindahkan suku antar-ruas</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kesalahan paling sepele ini mengubah tipe hiperbolik menjadi eliptik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan memperbaiki kesalahan tanda koefisien $A, B, C$ ketika persamaan awal belum ditulis dalam satu ruas.</p>
  <h4>Poin bahasan</h4><p>Jebakan pada $u_{tt} = c^2 u_{xx}$ jika langsung diambil $A=c^2, C=1$; aturan wajib memindahkan semua suku $u$ ke ruas kiri; pengecekan ulang terhadap bentuk baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan tanda pemisahan ruas terjadi saat $A$ dan $C$ dibaca dari sisi berlawanan tanda sama dengan ($=$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_{tt} = c^2 u_{xx} \implies u_{tt} - c^2 u_{xx} = 0$, memberi $A = -c^2, C = 1 \implies B^2 - 4AC = +4c^2 > 0$ (hiperbolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seorang siswa langsung membaca $A=1, B=0, C=c^2$ dari $u_{tt}=c^2 u_{xx}$, ia memperoleh $\Delta_D = -4c^2 \lt 0$ dan salah melabeli persamaan gelombang sebagai eliptik. Latihan: Perbaiki klasifikasi yang salah pada persamaan $2u_{xx} = 3u_{yy} - u_{xy}$.</p>
  <h4>Batas Cakupan</h4><p>Mengalikan seluruh persamaan dengan $-1$ setelah semua suku di ruas kiri TIDAK mengubah tanda $B^2 - 4AC$ karena $(-B)^2 - 4(-A)(-C) = B^2 - 4AC$.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke prosedur baku Bab 3A dan Bab 4A [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah memindahkan suku ke satu ruas saat mengerjakan soal pilihan ganda dengan terburu-buru.</p>
  </details>
  <details>
  <summary><h3>B. Keliru membaca koefisien suku silang $B u_{xy}$ vs $2B u_{xy}$</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan kebingungan akibat perbedaan konvensi faktor $2$ antar-buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan nilai diskriminan saat berpindah antara rumus $B^2 - 4AC$ dan $B_1^2 - AC$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan langsung buku yang menulis $B u_{xy}$ ([S1], [S2]) vs $2B_1 u_{xy}$; uji konsistensi pada persamaan $u_{xx} + 2u_{xy} + u_{yy} = 0$ (parabolik).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika persamaan ditulis $A u_{xx} + B u_{xy} + C u_{yy} = 0$, maka $B_1 = B/2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_{xx} + 2u_{xy} + u_{yy} = 0$: $B=2 \implies B^2 - 4AC = 4-4 = 0$ (benar). Jika memakai $B=2$ ke rumus $B^2-AC$, muncul $4-1=3 > 0$ (SALAH, terbaca hiperbolik!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_{xx} + 2u_{xy} + 2u_{yy} = 0$: $B^2-4AC = 4-8 = -4 \lt 0$ (eliptik). Kesalahan memakai $B^2-AC$ menghasilkan $4-2 = +2 > 0$ (hiperbolik yang keliru total). Latihan: Pilih rumus yang tepat untuk $3u_{xx} + 4u_{xy} + u_{yy} = 0$ dan periksa konsistensinya dengan kedua konvensi.</p>
  <h4>Batas Cakupan</h4><p>Tanda diskriminan selalu sama pada kedua konvensi asal setiap rumus dipasang bersama definisi koefisiennya.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan catatan konvensi pada Subbab 3A dan mencegah salah tafsir saat membaca referensi luar [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencampur definisi $B$ dari satu buku dengan rumus diskriminan $B_1^2 - AC$ dari buku lain.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung suku orde satu $u_x, u_t$ sebagai koefisien utama</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan klasik yang membuat persamaan panas sering salah diklasifikasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan secara tegas suku orde dua $(u_{xx}, u_{xy}, u_{yy})$ dari suku orde satu $(u_x, u_y, u_t)$ sebelum menghitung diskriminan.</p>
  <h4>Poin bahasan</h4><p>Penyebab kekeliruan visual pada $u_t = \alpha u_{xx}$; daftar koefisien orde satu yang harus diabaikan ($D, E, F$); contoh persamaan adveksi-difusi dan telegrafis.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi eliptik/parabolik/hiperbolik hanya ditentukan oleh matriks koefisien turunan parsial orde DUA [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t - \alpha u_{xx} = 0$: $A = -\alpha, B = 0, C = 0$ (bukan $C = 1$!). Sehingga $\Delta_D = 0^2 - 4(-\alpha)(0) = 0$ (parabolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_{xx} + 4u_y + 4u_{yy} = 0$, seorang siswa memasukkan koefisien $4u_y$ ke dalam $B$ sehingga memperoleh $16-16=0$ (salah parabolik). Nilai sebenarnya $B=0, A=1, C=4 \implies \Delta_D = -16 \lt 0$ (eliptik). Latihan: Klasifikasikan $u_t + 3u_{xt} + 2u_{xx} = 5u_x$ dengan benar.</p>
  <h4>Batas Cakupan</h4><p>Jika sebuah persamaan hanya memiliki suku orde satu ($A=B=C=0$), ia adalah PDP orde satu dan tidak diklasifikasikan dengan $B^2-4AC$.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali ke pembuktian invariansi bagian utama di Subbab 3B [S3].</p>
  <h4>Kesalahan umum</h4><p>Membaca suku $u_t$ sebagai $u_{tt}$ ketika terburu-buru menulis $(A, B, C)$.</p>
  </details>
  <details>
  <summary><h3>D. Mencoba mengklasifikasikan persamaan nonlinier dengan $B^2 - 4AC$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas keberlakuan rumus diskriminan pada persamaan Burgers, eikonal, dan KdV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali persamaan yang tidak memenuhi syarat linier orde dua sehingga tidak boleh langsung dilabeli dengan rumus diskriminan tetap.</p>
  <h4>Poin bahasan</h4><p>Uji kelinearan wajib sebelum diskriminan; perbedaan antara semilinier (bagian utama tetap linier sehingga boleh diklasifikasi), kuasilinier (klasifikasi bergantung nilai $u$), dan nonlinier penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus diskriminan $B^2 - 4AC$ berlaku bagi PDP linier dan semilinier orde dua; pada kuasilinier nilainya bergantung pada solusi $u$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + u u_x = u_{xx}$ (Burgers viskos): bagian utama adalah $-u_{xx} + 0\cdot u_{xt} + 0\cdot u_{tt}$, sehingga semilinier bertipe parabolik. Untuk $(1-u_x^2)u_{xx} + u_{yy} = 0$: $\Delta_D = -4(1-u_x^2)$ bergantung pada $|u_x|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan gelombang aliran gas $(1 - M^2)\phi_{xx} + \phi_{yy} = 0$ dengan $M$ bergantung pada $|\nabla\phi|$, aliran subsonik ($M\lt 1$) bersifat eliptik, sedangkan supersonik ($M>1$) bersifat hiperbolik. Latihan: Tentukan mengapa persamaan eikonal $u_x^2 + u_y^2 = 1$ tidak masuk dalam klasifikasi eliptik/parabolik/hiperbolik orde dua.</p>
  <h4>Batas Cakupan</h4><p>Teori klasifikasi persamaan nonlinier penuh dan hiperbolisitas simetris berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung hierarki kelinearan Bab 2C dengan peringatan pada Bab 17 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan koefisien $u_t + u u_x = 0$ ke dalam $B^2 - 4AC$ meskipun tidak ada turunan orde dua sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Salah menuliskan syarat batas dan tanda fluks</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan tanda yang paling sering merusak hasil simulasi atau penurunan deret Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kesalahan umum pada arah normal luar syarat Neumann/Robin serta kebingungan antara ujung tetap dan ujung bebas.</p>
  <h4>Poin bahasan</h4><p>Tanda normal keluar di $x=0$ ($-u_x$) vs $x=L$ ($+u_x$); tanda pendinginan Newton di $x=0$ ($u_x - \frac{h}{k}(u-T_\infty)=0$); pemisahan tegas antara nilai $u=0$ dan turunan $u_x=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konveksi fisik selalu memindahkan panas dari permukaan lebih panas menuju lingkungan lebih dingin [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $u(0,t) > T_\infty$, panas mengalir keluar ke kiri, sehingga suhu meningkat ke kanan: $u_x(0,t) > 0$. Rumus $-k u_x(0,t) = -h(u(0,t)-T_\infty) \implies u_x(0,t) = \frac{h}{k}(u(0,t)-T_\infty) > 0$ (konsisten!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seorang analis menulis $u_x(0,t) = -\frac{h}{k}(u(0,t)-T_\infty)$ saat $u(0,t)=100^\circ\text{C}$ dan $T_\infty=20^\circ\text{C}$, ia memprediksi kemiringan negatif di $x=0$ (suhu di dalam batang lebih dingin daripada ujungnya), yang bertentangan dengan pendinginan ujung. Latihan: Lakukan uji tanda serupa untuk ujung kanan $x=L$ saat $u(L,t) \lt T_\infty$.</p>
  <h4>Batas Cakupan</h4><p>Aturan arah normal ini berlaku untuk konduktivitas positif $k > 0$ dan koefisien konveksi positif $h > 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7B dan 7C dengan audit kesalahan di Bab 16 dan Bab 18 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus Robin dari ujung kanan $x=L$ langsung ke ujung kiri $x=0$ tanpa membalik tanda turunan $u_x$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan klasifikasi bertingkat dari koefisien tetap, koefisien variabel, identifikasi wilayah campuran, hingga soal campuran dengan jebakan kelinearan.</p>
  <details>
  <summary><h3>A. Paket latihan koefisien tetap dua peubah</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan dan kecepatan mengidentifikasi tipe serta jumlah karakteristik pada koefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal klasifikasi koefisien tetap dengan mencantumkan $(A, B, C)$, nilai $\Delta_D$, tipe, dan bentuk kanoniknya.</p>
  <h4>Poin bahasan</h4><p>Variasi suku silang $u_{xy}$; variasi persamaan tergeser antar-ruas; soal dengan urutan peubah $(x, t)$ dan $(r, z)$; pengecekan silang dengan faktorisasi operator bila hiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Format jawaban terstruktur wajib memuat empat kolom: koefisien $(A, B, C)$, nilai $\Delta_D = B^2 - 4AC$, tipe, dan banyaknya karakteristik real [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap soal: pindahkan semua suku ke kiri, baca $A, B, C$, hitung $\Delta_D$, lalu tetapkan klasifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $4u_{xx} + 12u_{xy} + 9u_{yy} - 2u_x + u = 0$. Diperoleh $A=4, B=12, C=9 \implies \Delta_D = 144 - 144 = 0$ (parabolik, 1 karakteristik real $dy/dx = 12/8 = 3/2$). Latihan: Klasifikasikan (a) $u_{xx} + 5u_{xy} + 4u_{yy} = 0$, (b) $2u_{xx} - 4u_{xy} + 5u_{yy} = x$, dan (c) $u_{tt} + 4u_t = 9u_{xx}$.</p>
  <h4>Batas Cakupan</h4><p>Soal koefisien tetap hanya melatih keterampilan mekanis dasar; soal koefisien berubah berada pada Subbab 14B.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung tabel induk Subbab 12A dan menghindari jebakan Bab 13 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan nama tipe (misalnya hiperbolik) tanpa mencantumkan tanda dan nilai numerik $\Delta_D$.</p>
  </details>
  <details>
  <summary><h3>B. Paket latihan koefisien berubah dan pemetaan wilayah</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca membagi bidang $(x, y)$ menjadi zona eliptik, parabolik, dan hiperbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan persamaan kurva transisi parabolik dan memetakan seluruh wilayah tipe pada PDP berkoefisien fungsi.</p>
  <h4>Poin bahasan</h4><p>Analisis tanda fungsi polinomial dan trigonometri $\Delta_D(x,y)$; sketsa daerah pada bidang Kartesius; interpretasi garis pemisah sebagai tempat $\Delta_D = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona parabolik adalah himpunan titik $\{(x,y) : \Delta_D(x,y) = 0\}$ dengan $(A,B,C)\neq(0,0,0)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan ketaksamaan $\Delta_D(x,y) \lt 0$ (eliptik) dan $\Delta_D(x,y) > 0$ (hiperbolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $(x^2 - 1)u_{xx} + 2y u_{xy} + u_{yy} = 0$: $\Delta_D = 4y^2 - 4(x^2-1) = 4(y^2 - x^2 + 1)$. Kurva paraboliknya adalah hiperbola $x^2 - y^2 = 1$. Di antara kedua cabang ($x^2 - y^2 \lt 1$), $\Delta_D > 0$ (hiperbolik); di luar kedua cabang ($x^2 - y^2 > 1$), $\Delta_D \lt 0$ (eliptik). Latihan: Petakan wilayah tipe untuk $e^x u_{xx} + 2u_{xy} + e^{-x} u_{yy} = 0$ dan $y^2 u_{xx} - 2xy u_{xy} + x^2 u_{yy} = u_x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyambungan solusi lintas kurva transisi parabolik.</p>
  <h4>Keterkaitan</h4><p>Memperdalam contoh Subbab 3E dan Subbab 4D [S3].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan garis atau kurva batas tempat $\Delta_D = 0$ ketika menyebutkan partisi domain.</p>
  </details>
  <details>
  <summary><h3>C. Paket latihan persamaan fisika dan transformasi koordinat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan identifikasi tipe dengan reduksi bentuk kanonik sederhana melalui rotasi atau karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan persamaan fisika bernama lalu mengonfirmasi tipenya melalui perubahan koordinat menuju bentuk kanonik.</p>
  <h4>Poin bahasan</h4><p>Persamaan telegrafis, adveksi-difusi, Laplace dalam koordinat kutub $u_{rr} + \frac{1}{r}u_r + \frac{1}{r^2}u_{\theta\theta} = 0$; reduksi $u_{xx} - 2u_{xy} - 3u_{yy} = 0$ dengan transformasi linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Konfirmasi silang tipe dilakukan dengan melihat tanda koefisien murni $\tilde{A}$ dan $\tilde{C}$ setelah suku silang $\tilde{B}$ ditiadakan [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_{xx} + 2u_{xy} + u_{yy} = 0$, pilih $\xi = x - y$ dan $\eta = x$ untuk menghasilkan bentuk kanonik parabolik $u_{\eta\eta} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Laplace kutub $u_{rr} + \frac{1}{r}u_r + \frac{1}{r^2}u_{\theta\theta} = 0$ ($r > 0$), $A=1, B=0, C=1/r^2$, sehingga $\Delta_D = -4/r^2 \lt 0$ (eliptik di seluruh $r > 0$). Latihan: Buktikan bahwa persamaan Helmholtz 2D dan persamaan gelombang dalam koordinat kutub aksisimetris ($u_{tt} = c^2(u_{rr} + \frac{1}{r}u_r)$) masing-masing tetap eliptik dan hiperbolik untuk $r > 0$.</p>
  <h4>Batas Cakupan</h4><p>Koordinat polar hanya diuji pada $r > 0$ untuk menghindari titik singular koordinat $r = 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung invariansi diskriminan Subbab 4C dengan aplikasi pada Buku 35 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien $1/r$ dan $1/r^2$ merusak klasifikasi eliptik persamaan Laplace kutub.</p>
  </details>
  <details>
  <summary><h3>D. Paket latihan saringan kelinearan dan jebakan orde</h3></summary>
  <p><strong>Catatan:</strong> Melatih kewaspadaan membedakan persamaan yang sah diklasifikasikan dengan $B^2 - 4AC$ dari yang tidak sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring campuran soal linier, semilinier, kuasilinier, nonlinier penuh, orde satu, dan orde tiga sebelum menentukan tipe.</p>
  <h4>Poin bahasan</h4><p>Identifikasi orde dan kelinearan lebih dulu; menolak penggunaan $B^2-4AC$ pada eikonal atau KdV; mengklasifikasikan bagian utama pada persamaan Fisher semilinier.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pra-klasifikasi adalah langkah saringan wajib untuk mencegah penerapan rumus di luar domain berlakunya [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: (1) orde $= 2$? (2) dua peubah bebas? (3) linier atau semilinier pada turunan kedua?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada campuran (a) $u_t + u u_x = u_{xx}$ (Burgers viskos: semilinier, orde 2, parabolik), (b) $u_t + u u_x = 0$ (Burgers inviskid: kuasilinier, orde 1, di luar $B^2-4AC$), (c) $u_t + u_{xxx} = 0$ (orde 3, di luar $B^2-4AC$). Latihan: Saring dan klasifikasikan (a) $u_{tt} - u_{xx} + u^3 = 0$, (b) $u_{xx} u_{yy} = 1$, dan (c) $u_t = u_{xx} + u_{yy} + u_{zz}$.</p>
  <h4>Batas Cakupan</h4><p>Soal tiga peubah dijawab memakai nilai eigen matriks $3\times 3$ (Subbab 4E), bukan $B^2 - 4AC$.</p>
  <h4>Keterkaitan</h4><p>Menguji ketahanan pemahaman pembaca terhadap jebakan Bab 13D [S3].</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari $(A, B, C)$ pada setiap persamaan yang mengandung huruf $u$ dan $x$.</p>
  </details>
  <details>
  <summary><h3>E. Rubrik koreksi mandiri dan daftar cek jawaban</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kriteria penilaian terukur untuk seluruh latihan klasifikasi di Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ketepatan jawaban klasifikasi sendiri menggunakan empat kriteria baku: pra-uji, koefisien, diskriminan, dan interpretasi.</p>
  <h4>Poin bahasan</h4><p>Skor kelengkapan pra-uji (orde & kelinearan); ketepatan pemindahan ruas dan $(A, B, C)$; ketepatan perhitungan $\Delta_D$ dan wilayah; ketepatan kesimpulan jumlah karakteristik.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik koreksi adalah lembar uji konsistensi yang membantu pembaca menemukan pola kesalahan berulang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Skor penuh tercapai hanya bila keempat komponen (pra-uji, tanda koefisien, $\Delta_D$, tipe/wilayah) benar seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jawaban 'eliptik' saja tanpa menyertakan pra-uji dan $\Delta_D$ hanya bernilai $1/4$ poin karena tidak dapat diaudit. Jawaban lengkap 'linier, orde 2, $A=1, B=0, C=4 \implies \Delta_D=-16\lt 0$, eliptik, 0 karakteristik real' mendapat $4/4$. Latihan: Nilai ulang lima jawaban latihan Anda sebelumnya menggunakan rubrik empat komponen ini.</p>
  <h4>Batas Cakupan</h4><p>Rubrik ini fokus pada klasifikasi analitik, bukan penyelesaian solusi eksak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum beralih ke bank latihan formulasi masalah di Bab 15 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Merasa sudah menguasai klasifikasi hanya karena tebakan label akhir kebetulan benar padahal tanda $A$ atau $B$ keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan formulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan menerjemahkan skenario fisika, rekayasa, dan biologi ke dalam formulasi PDP, syarat awal, dan syarat batas yang lengkap dan konsisten.</p>
  <details>
  <summary><h3>A. Latihan formulasi konduksi panas 1D dengan ragam batas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun IBVP panas untuk kombinasi ujung Dirichlet, Neumann, dan Robin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan deskripsi skenario batang panas ke paket lengkap domain, PDP, BC, dan IC beserta pengecekan satuan.</p>
  <h4>Poin bahasan</h4><p>Batang berujung es dan uap air; batang terisolasi sempurna; batang dengan satu ujung didinginkan udara konveksi; sumber panas listrik internal seragam $Q_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Formulasi lengkap panas 1D mencakup 4 blok wajib: domain, PDP, 2 syarat batas, dan 1 syarat awal [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek satuan di keempat blok: $[u] = \text{K}$ (atau $^\circ\text{C}$), $[\alpha]=\text{m}^2/\text{s}$, $[Q/(c\rho)]=\text{K/s}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang besi sepanjang $0{,}5\text{ m}$ bersuhu awal seragam $25^\circ\text{C}$, ujung kiri dipanaskan ke $100^\circ\text{C}$ dan ujung kanan terisolasi sempurna. Formulasi: $u_t = \alpha u_{xx}$ pada $(0; 0{,}5)\times(0,\infty)$, $u(0,t)=100$, $u_x(0{,}5, t)=0$, $u(x,0)=25$. Latihan: Ubah formulasi jika ujung kanan bersentuhan dengan udara $20^\circ\text{C}$ berparameter $h/k = 4\text{ m}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak diminta mencari solusi deret Fourier; fokus murni pada ketepatan formulasi matematis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7, Bab 8, dan Bab 9B serta menyiapkan soal cerita penuh di Bab 16 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menulis syarat batas $u(0{,}5, t) = 0$ untuk ujung terisolasi padahal yang nol adalah fluks/turunan $u_x(0{,}5, t) = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan formulasi getaran dawai dan gelombang akustik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun IBVP gelombang dengan variasi petikan, pukulan awal, dan gaya luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memformulasi masalah nilai awal-batas gelombang 1D untuk kondisi ujung tetap, ujung bebas, dan ujung berpampat pegas.</p>
  <h4>Poin bahasan</h4><p>Dawai dipetik dari diam ($\psi=0$); dawai dipukul dari posisi lurus ($\phi=0, \psi\neq 0$); gaya gravitasi $-g$; dawai dengan ujung kanan dihubungkan pegas vertikal $T u_x + k_s u = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi petik menghasilkan $\phi(x)\neq 0, \psi(x)=0$, sedangkan kondisi pukul menghasilkan $\phi(x)=0, \psi(x)\neq 0$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_{tt} = c^2 u_{xx} + f(x,t)$ dengan $c = \sqrt{T/\mu}$, 2 BC di $x=0, L$, dan 2 IC di $t=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dawai sepanjang $L=1\text{ m}$ ($c=100\text{ m/s}$) dalam keadaan lurus mendatar dipukul palu piano di pita $[0{,}1; 0{,}2]$ sehingga memiliki kecepatan awal $v_0 = 2\text{ m/s}$ di pita itu. Formulasi: $u_{tt}=10^4 u_{xx}$, $u(0,t)=u(1,t)=0$, $u(x,0)=0$, $u_t(x,0) = 2[H(x-0{,}1)-H(x-0{,}2)]$. Latihan: Tulis syarat batas Robin di $x=L$ jika ujung kanan diikat pada pegas vertikal berkonstanta $k_s$ (tegangan $T$).</p>
  <h4>Batas Cakupan</h4><p>Redaman udara dan kekakuan lentur tidak disertakan kecuali secara eksplisit diminta oleh soal.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 8B dan Bab 9D [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara posisi awal $u(x,0)$ dan kecepatan awal $u_t(x,0)$ saat membaca cerita pukulan dawai.</p>
  </details>
  <details>
  <summary><h3>C. Latihan formulasi masalah potensial tunak 2D</h3></summary>
  <p><strong>Catatan:</strong> Menyusun masalah nilai batas Laplace dan Poisson pada pelat persegi panjang dan cincin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memformulasi masalah nilai batas eliptik lengkap pada domain dua dimensi dengan kombinasi batas Dirichlet, Neumann, dan simetri.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan sumbu simetri untuk memotong domain menjadi separuh (dengan syarat $u_x = 0$ di sumbu simetri); penempatan sumber panas $Q$ di ruas kanan Poisson; pemeriksaan penutupan keempat sisi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi simetri cermin terhadap garis $x = c$ menuntut gradien normal nol: $u_x(c, y) = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laplace: $u_{xx}+u_{yy}=0$; Poisson: $u_{xx}+u_{yy}=-Q/k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat $[0, 2]\times[0, 1]$ memiliki suhu $100^\circ\text{C}$ di sisi atas $y=1$, suhu $0^\circ\text{C}$ di sisi bawah $y=0$, dan terisolasi di kedua sisi samping. Dengan simetri di $x=1$, cukup tinjau $[0, 1]\times[0, 1]$ dengan $u_x(0,y)=0$, $u_x(1,y)=0$, $u(x,0)=0$, $u(x,1)=100$. Latihan: Tulis formulasi lengkap pelat $[0, 1]^2$ dengan sumber panas seragam $Q/k = 8$ dan suhu $0^\circ\text{C}$ di seluruh tepi.</p>
  <h4>Batas Cakupan</h4><p>Domain lengkung tak beraturan cukup dirumuskan secara abstrak memakai $\Omega$ dan $\partial\Omega$ tanpa perlu merinci parametrisasi batas.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7E dan Bab 9E [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek bahwa pada domain tertutup Neumann murni wajib dipenuhi $\oint_{\partial\Omega} \partial_n u\,ds = \iint_\Omega (-Q/k)\,dA$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan formulasi difusi-adveksi dan hukum kekekalan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penurunan PDP dari narasi laju masuk, keluar, aliran, dan reaksi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan adveksi-difusi-reaksi 1D beserta syarat batas aliran masuk-keluar (inlet/outlet) yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Neraca zat pada reaktor pipa; syarat Dirichlet di ujung masuk $C(0,t)=C_{\text{in}}$ vs syarat fluks Danckwerts $v C - D C_x = v C_{\text{in}}$; syarat gradien nol $C_x(L,t)=0$ di ujung keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas ujung keluar bebas difusi (outlet) umumnya ditulis $C_x(L, t) = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_t + v C_x = D C_{xx} - \lambda C$ pada $(0, L)\times(0,\infty)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saluran irigasi sepanjang $L=500\text{ m}$ dialiri air berkecepatan $v=0{,}5\text{ m/s}$, dispersi $D=1\text{ m}^2/\text{s}$, tanpa peluruhan. Pada $t=0$ air bersih ($C=0$). Mulai $t>0$, limbah masuk di $x=0$ menjaga $C(0,t)=10\text{ mg/L}$ dan di ujung keluar $C_x(500,t)=0$. Latihan: Tambahkan suku reaksi penguraian bakteri orde satu sebesar $-0{,}002 C$ dan hitung bilangan Peclet serta Damkohler saluran tersebut.</p>
  <h4>Batas Cakupan</h4><p>Reaksi kimia nonlinier (seperti kinetika Michaelis-Menten) disebutkan sebagai perluasan namun tidak dianalisis.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka langsung bagi kajian kasus difusi di Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada suku reaksi peluruhan $-\lambda C$ sehingga konsentrasi limbah justru bertambah sendiri tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengubah formulasi berdimensi ke tak berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menyederhanakan formulasi lengkap menjadi bentuk bebas parameter sebelum dikirim ke pemecah analitik atau numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah satu paket lengkap IBVP (PDP, BC, IC) ke peubah tak berdimensi dan memeriksa konsistensi seluruh syarat batasnya.</p>
  <h4>Poin bahasan</h4><p>Penskalaan simultan PDP, IC, BC, dan batas domain $[0, L]\to[0, 1]$; identifikasi parameter tak berdimensi tersisa; interpretasi cepat besar-kecilnya bilangan tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Nondimensionalisasi lengkap wajib mengubah seluruh empat komponen IBVP, bukan hanya persamaan diferensial utamanya [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $x = L\hat{x}, t = \tau\hat{t}, u = T_\infty + (T_0 - T_\infty)\hat{u}$: ubah pula $u(0,t)$ menjadi $\hat{u}(0,\hat{t})$ dan $x \in [0, L]$ menjadi $\hat{x} \in [0, 1]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_t = \alpha u_{xx}$, $x\in(0,L)$, $u(0,t)=T_\infty$, $u_x(L,t) = -\frac{h}{k}(u(L,t)-T_\infty)$, $u(x,0)=T_0$: dengan $\tau = L^2/\alpha$, diperoleh $\hat{u}_{\hat{t}} = \hat{u}_{\hat{x}\hat{x}}$, $\hat{x}\in(0,1)$, $\hat{u}(0,\hat{t})=0$, $\hat{u}_{\hat{x}}(1,\hat{t}) + Bi\,\hat{u}(1,\hat{t}) = 0$, $\hat{u}(\hat{x},0)=1$. Latihan: Nondimensionalisasikan persamaan gelombang teredam $u_{tt} + \gamma u_t = c^2 u_{xx}$ pada $[0, L]$ dengan $\tau = L/c$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teorema Buckingham Pi secara umum; fokus hanya pada penskalaan langsung dari persamaan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10 ke penyederhanaan model di Bab 16 dan Bab 18 [S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Menondimensionalkan PDP namun membiarkan batas domain tetap $[0, L]$ atau syarat awal tetap bernilai $T_0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita model rambatan panas batang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membimbing satu alur penuh penyelesaian soal cerita konduksi panas batang: mulai dari membaca data fisik, menurunkan parameter, merumuskan IBVP, mengaudit kewajaran, hingga menyiapkan persamaan siap pakai.</p>
  <details>
  <summary><h3>A. Membaca spesifikasi material dan geometri batang</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak besaran $L, k, \rho, c, h, T_0, T_\infty$ dari narasi soal teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi seluruh parameter fisik dari satuan campuran (cm, menit, gram) ke sistem SI dan menghitung difusivitas termal $\alpha$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi geometri batang 1D (panjang vs diameter); konversi cm ke m dan menit ke s; perhitungan $\alpha = k/(\rho c)$; perhitungan waktu difusi karakteristik $\tau = L^2/\alpha$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan aspek batang ramping menuntut diameter jauh lebih kecil dari panjang ($d \ll L$) agar gradien suhu radial dapat diabaikan [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\alpha = \frac{k}{\rho c}$ [m$^2$/s]; $\tau = \frac{L^2}{\alpha}$ [s].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang tembaga sepanjang $40\text{ cm}$ ($L=0{,}4\text{ m}$) memiliki $k=385\text{ W/(m}\cdot\text{K)}$, $\rho=8960\text{ kg/m}^3$, dan $c=385\text{ J/(kg}\cdot\text{K)}$. Maka $\alpha = 385/(8960\times 385) = 1/8960 \approx 1{,}116\times 10^{-4}\text{ m}^2/\text{s}$. Waktu difusinya adalah $\tau = 0{,}16 / (1{,}116\times 10^{-4}) \approx 1434\text{ s} \approx 23{,}9\text{ menit}$. Latihan: Hitung $\alpha$ dan $\tau$ untuk batang baja ($k=50, \rho=7850, c=490$) sepanjang $20\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan sifat material $k, \rho, c$ konstan terhadap rentang suhu yang terjadi.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9B ke perakitan model penuh pada Subbab 16B [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan $L$ dalam satuan sentimeter saat menghitung $\tau = L^2/\alpha$, sehingga waktu difusi meleset $10\,000$ kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun paket IBVP batang dengan batas campuran</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ujung kiri dijaga es mencair dan ujung kanan bersentuhan udara ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit paket lengkap domain, PDP, batas Dirichlet di $x=0$, batas Robin di $x=L$, dan suhu awal $u(x,0)$.</p>
  <h4>Poin bahasan</h4><p>Pengecekan suhu es ($0^\circ\text{C}$) sebagai batas Dirichlet; hukum pendinginan Newton di $x=L$; perhitungan bilangan Biot $Bi = hL/k$; pengecekan tanda pendinginan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas campuran Dirichlet-Robin menggambarkan batang yang satu ujungnya dijaga pada reservoir tetap sementara ujung lainnya melepas panas ke udara [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>$u_t = \alpha u_{xx}$ pada $(0, L)\times(0,\infty)$; $u(0,t)=T_1$; $u_x(L,t) + \frac{h}{k}(u(L,t)-T_\infty)=0$; $u(x,0)=\phi(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang $L=0{,}4\text{ m}$ ($k=385$) ujung kiri di es $0^\circ\text{C}$, ujung kanan terbuka ke udara $25^\circ\text{C}$ dengan $h=19{,}25\text{ W/(m}^2\cdot\text{K)}$. Rasio $h/k = 0{,}05\text{ m}^{-1}$ dan $Bi = 0{,}02$. Formulasi: $u_t = \alpha u_{xx}$, $u(0,t)=0$, $u_x(0{,}4,t) + 0{,}05(u(0{,}4,t)-25)=0$, $u(x,0)=100$. Latihan: Hitung suhu ujung kanan pada keadaan tunak $u_s(0{,}4)$ dengan menyetel $u_s''=0$.</p>
  <h4>Batas Cakupan</h4><p>Kehilangan panas lewat permukaan selimut samping batang diasumsikan nol (terisolasi).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7C dan Bab 8A serta menjadi dasar audit kewajaran pada Subbab 16E [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio $h/k$ terbalik menjadi $k/h$ sehingga satuan koefisien Robin menjadi meter alih-alih $\text{m}^{-1}$.</p>
  </details>
  <details>
  <summary><h3>C. Menambahkan rugi panas lateral sepanjang selimut batang</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana selimut yang tidak terisolasi memunculkan suku reaksi $-\gamma(u - T_\infty)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodifikasi persamaan panas batang menjadi $u_t = \alpha u_{xx} - \gamma(u - T_\infty)$ dan menentukan ekspresi $\gamma$ dari keliling serta luas penampang.</p>
  <h4>Poin bahasan</h4><p>Laju rugi panas konveksi lateral $h_L P (u - T_\infty)\Delta x$; pembagian dengan $c\rho A_c \Delta x$; identifikasi $\gamma = \frac{h_L P}{c\rho A_c}$ [s$^{-1}$]; sifat klasifikasi tetap parabolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pelemahan termal lateral $\gamma = \frac{h_L P}{c\rho A_c} > 0$ adalah kebalikan konstanta waktu pendinginan Newtonian [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batang silinder berjari-jari $R$, $P/A_c = (2\pi R)/(\pi R^2) = 2/R$, sehingga $\gamma = \frac{2 h_L}{c\rho R}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kawat tembaga berjari-jari $R = 0{,}002\text{ m}$ ($c\rho = 3{,}45\times 10^6\text{ J/(m}^3\cdot\text{K)}$) di udara dengan $h_L = 17{,}25\text{ W/(m}^2\cdot\text{K)}$ memiliki $\gamma = \frac{2(17{,}25)}{3{,}45\times 10^6(0{,}002)} = 0{,}005\text{ s}^{-1}$. Tanpa konduksi, suhu berlebih turun menjadi $36{,}8\%$ dalam $1/\gamma = 200\text{ s}$. Latihan: Tentukan nilai $\gamma$ bila jari-jari kawat diperbesar dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila selimut sangat tebal dan memiliki gradien suhu radial signifikan (perlu model silinder 2D di Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 9B dengan model difusi-reaksi parabolik yang klasifikasinya telah diverifikasi di Bab 3B [S2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan luas ujung penampang $\pi R^2$ sebagai luas kehilangan panas selimut alih-alih keliling $2\pi R$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung profil suhu keadaan tunak sebagai patokan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan $u_s'' = 0$ (atau $\alpha u_s'' - \gamma(u_s-T_\infty)=0$) untuk mengetahui ke mana suhu batang akan bermuara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan distribusi suhu tunak $u_s(x)$ secara eksak dan memverifikasi bahwa ia memenuhi seluruh syarat batas batang.</p>
  <h4>Poin bahasan</h4><p>Penyetelan $u_t = 0$; integrasi dua kali untuk kasus tanpa rugi lateral; penggunaan fungsi hiperbolik untuk kasus dengan rugi lateral; pengecekan batas fisis $u_s(x)$ berada di antara suhu sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil suhu tunak adalah batas asimtotik jangka panjang $u_s(x) = \lim_{t\to\infty} u(x, t)$ pada masalah panas berbatas waktu-tetap [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa rugi lateral: $u_s(x) = c_0 + c_1 x$. Dengan rugi lateral: $u_s(x) - T_\infty = A\cosh(\kappa x) + B\sinh(\kappa x)$ dengan $\kappa = \sqrt{\gamma/\alpha}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh Subbab 16B ($u_s(0)=0$, $u_s'(0{,}4)+0{,}05(u_s(0{,}4)-25)=0$): substitusi $u_s(x) = c_1 x$ memberi $c_1 + 0{,}05(0{,}4 c_1 - 25) = 0 \implies 1{,}02 c_1 = 1{,}25 \implies c_1 \approx 1{,}2255\text{ K/m}$. Jadi suhu ujung kanan tunaknya $u_s(0{,}4) \approx 0{,}49^\circ\text{C}$ (sangat dekat ke $0^\circ\text{C}$ karena $Bi=0{,}02$ sangat kecil). Latihan: Hitung $u_s(0{,}4)$ jika $Bi$ naik menjadi $2{,}0$ ($h/k = 5\text{ m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Jika suhu ujung berubah terhadap waktu (misalnya osilasi sinusoida harian), keadaan tunak tidak lagi konstan melainkan berbentuk gelombang termal periodik.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik homogenisasi Subbab 8C langsung ke pemecahan soal cerita [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan suku konveksi $T_\infty$ saat menghitung keadaan tunak dengan syarat Robin tak homogen.</p>
  </details>
  <details>
  <summary><h3>E. Mengaudit konsistensi seluruh formulasi batang panas</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji empat lapis: dimensi, tanda, klasifikasi, dan kewajaran limit fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa paket IBVP batang panas bebas salah tanda, bebas salah satuan, dan siap diserahkan ke Buku 34.</p>
  <h4>Poin bahasan</h4><p>Uji satuan $[\alpha]=L^2/T$ dan $[\gamma]=1/T$; uji tanda $\alpha > 0, \gamma > 0, Bi \ge 0$; uji klasifikasi $\Delta_D = 0$ (parabolik); uji limit ekstrem $t\to\infty$ dan $h\to 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit formulasi akhir memastikan model tidak hanya benar secara simbolik tetapi juga konsisten dengan hukum termodinamika kedua [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek limit: saat $h\to 0$, syarat Robin kembali ke $u_x(L,t)=0$ (terisolasi); saat $h\to\infty$, kembali ke $u(L,t)=T_\infty$ (suhu tetap).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada formulasi Subbab 16B, jika $h\to 0$ maka $Bi\to 0$, sehingga $c_1\to 0$ dan $u_s(x)\equiv 0$ (seluruh batang mendingin mengikuti ujung kiri es $0^\circ\text{C}$). Jika $h\to\infty$, maka $u_s(0{,}4)\to 25^\circ\text{C}$ sehingga $u_s(x) = 62{,}5 x$. Kedua limit cocok sempurna dengan intuisi fisis! Latihan: Lakukan uji limit $R \to \infty$ pada kawat berselimut terbuka Subbab 16C.</p>
  <h4>Batas Cakupan</h4><p>Tahap penyelesaian deret Fourier transien $w(x,t)$ tidak dikerjakan di sini melainkan di Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebagai contoh teladan utuh sebelum masuk ke uji penaksiran tipe model di Bab 17 [S1][S2].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan limit $h \to 0$ dan $h \to \infty$ yang padahal paling cepat membongkar kesalahan tanda Robin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir jenis model</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi pemodelan tingkat lanjut: memilih tipe PDP yang tepat hanya dari deskripsi gejala fisis (sebelum menurunkan persamaan apa pun).</p>
  <details>
  <summary><h3>A. Tiga pertanyaan diagnostik memilih tipe PDP</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pohon keputusan tiga pertanyaan: ketergantungan waktu, mekanisme rambat/rata, dan jumlah peubah bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tipe PDP paling tepat (eliptik, parabolik, atau hiperbolik) dari deskripsi verbal suatu fenomena nyata.</p>
  <h4>Poin bahasan</h4><p>Pertanyaan 1: apakah keadaan sudah tunak/keseimbangan (eliptik) atau berubah terhadap waktu? Pertanyaan 2: jika berevolusi, apakah gangguan merata/difusif (parabolik) atau merambat sebagai gelombang dengan kecepatan hingga (hiperbolik)? Pertanyaan 3: adakah redaman/adveksi dominan?</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik pemilihan model adalah langkah hulu pemodelan matematika sebelum memilih persamaan baku dari literatur [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunak $\to$ eliptik; evolusi tak terbalikkan/merata $\to$ parabolik; evolusi terbalikkan/merambat kecepatan $c$ $\to$ hiperbolik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (a) Distribusi tegangan listrik tunak di atas pelat PCB $\to$ eliptik (Laplace). (b) Penyebaran aroma parfum di ruangan tanpa angin $\to$ parabolik (difusi). (c) Perambatan dentuman guntur di udara $\to$ hiperbolik (gelombang). Latihan: Tentukan tipe model untuk (a) merembesnya air tanah jenuh pada bendungan tunak dan (b) getaran seismik gelombang-P di kerak bumi.</p>
  <h4>Batas Cakupan</h4><p>Fenomena majemuk seperti termoelastisitas atau fluida Navier-Stokes menggabungkan beberapa tipe sekaligus dalam satu sistem PDP.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh intuisi Bab 5 dan Bab 11 ke keterampilan pemodelan mandiri [S3].</p>
  <h4>Kesalahan umum</h4><p>Memilih persamaan panas untuk memodelkan gelombang suara hanya karena keduanya menyangkut penyebaran energi.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan model adveksi dominan vs difusi dominan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bilangan Peclet untuk menentukan apakah fenomena transportasi lebih dekat ke sifat hiperbolik orde satu atau parabolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir rezim aliran ($Pe \ll 1$, $Pe \approx 1$, $Pe \gg 1$) dan memilih pendekatan model yang hemat namun akurat.</p>
  <h4>Poin bahasan</h4><p>Rezim difusi ($Pe \ll 1$, perataan simetris ke kiri dan kanan); rezim seimbang ($Pe \sim O(1)$, wajib simpan kedua suku); rezim adveksi ($Pe \gg 1$, sifat menyerupai pergeseran gelombang murni).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Peclet $Pe = vL/D$ menjadi indikator kuantitatif perpindahan perilaku dari parabolik simetris ke hiperbolik searah [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\hat{C}_{\hat{t}} + Pe\,\hat{C}_{\hat{x}} = \hat{C}_{\hat{x}\hat{x}}$. Untuk $Pe \gg 1$, ganti skala waktu ke $\tau = L/v$ sehingga menjadi $\hat{C}_{\hat{t}} + \hat{C}_{\hat{x}} = \frac{1}{Pe}\hat{C}_{\hat{x}\hat{x}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tinta yang diteteskan ke air kolam tenang ($v=0{,}001\text{ m/s}$, $D=10^{-5}\text{ m}^2/\text{s}$, $L=0{,}05\text{ m}$) memberi $Pe=5$ (keduanya penting). Tinta yang ditumpahkan ke sungai deras ($v=1\text{ m/s}$, $D=0{,}01\text{ m}^2/\text{s}$, $L=100\text{ m}$) memberi $Pe=10\,000$ (adveksi dominan). Latihan: Hitung $Pe$ dan tentukan rezimnya untuk aliran gas di pipa $L=2\text{ m}, v=0{,}1\text{ m/s}, D=0{,}05\text{ m}^2/\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Walau $Pe \gg 1$, secara matematis eksak persamaan tetap bertipe parabolik selama koefisien $1/Pe > 0$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10B dan Bab 10C dengan pilihan praktis di kajian kasus Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa jika $Pe = 100$ maka difusi tidak berpengaruh sama sekali di dekat dinding batas.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir kapan efek elastis dan inersia memicu gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sistem yang didominasi gesekan/disipasi dari sistem yang memiliki pasangan inersia dan gaya pemulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa adanya penyimpanan energi potensial dan kinetik secara bersamaan menghasilkan suku $u_{tt}$ (hiperbolik).</p>
  <h4>Poin bahasan</h4><p>Analogi pegas-massa-peredam diskrit terhadap dawai dan kabel listrik RLC; perbandingan redaman terhadap frekuensi alami; kasus over-damped yang mendekati difusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem gelombang membutuhkan dua mekanisme penyimpanan energi yang saling bertukar (inersia dan pemulih) [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan telegrafis $L_0 C_0 u_{tt} + R_0 C_0 u_t = u_{xx}$: jika induktansi $L_0 \to 0$ (inersia listrik lenyap), ia merosot menjadi persamaan panas/difusi kabel RC $R_0 C_0 u_t = u_{xx}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kabel bawah laut panjang berhambatan besar dan induktansi relatif kecil, suku $R_0 C_0 u_t$ mendominasi sehingga pulsa telegraf melebar dan tumpul seperti proses difusi. Sebaliknya, pada kabel koaksial frekuensi tinggi, suku $L_0 C_0 u_{tt}$ dominan sehingga pulsa merambat tajam. Latihan: Tunjukkan bahwa persamaan difusi kabel RC memiliki difusivitas efektif $\alpha = 1/(R_0 C_0)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas teori rangkaian transmisi RF atau refleksi impedansi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan varian telegrafis Subbab 5D ke intuisi fisika transisi hiperbolik ke parabolik [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku $u_{tt}$ secara sembarangan pada frekuensi tinggi karena hanya melihat besarnya nilai $R_0 C_0$.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan kapan efek batas tidak lagi penting (domain tak terbatas)</h3></summary>
  <p><strong>Catatan:</strong> Memakai waktu difusi $\tau = L^2/\alpha$ atau waktu tempuh gelombang $t_c = L/c$ untuk memilih domain berhingga vs semi-tak terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung apakah dalam durasi pengamatan $t_{\text{obs}}$ gangguan sudah mencapai dinding batas $x=L$.</p>
  <h4>Poin bahasan</h4><p>Uji bilangan Fourier $Fo = \alpha t_{\text{obs}}/L^2 \ll 0{,}1$ untuk difusi; uji $t_{\text{obs}} \lt L/c$ untuk gelombang; penghematan perhitungan dengan model semi-tak terbatas pada waktu singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim waktu pendek (short-time regime) terjadi saat gangguan dari $x=0$ belum terasa secara berarti di batas jauh $x=L$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gelombang eksak bebas pengaruh batas kanan selama $t \lt L/c$. Difusi praktis bebas pengaruh batas kanan selama $Fo = \alpha t/L^2 \ll 0{,}1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dinding beton tebal $L=0{,}3\text{ m}$ ($\alpha \approx 5\times 10^{-7}\text{ m}^2/\text{s}$), untuk pengamatan $t=1\text{ jam} = 3600\text{ s}$, diperoleh $Fo = (5\times 10^{-7}\times 3600)/0{,}09 = 0{,}02 \ll 0{,}1$. Dinding aman dimodelkan sebagai medium semi-tak terbatas $x > 0$! Latihan: Hitung durasi maksimum agar model semi-tak terbatas tetap masuk akal untuk pelat baja tebal $0{,}05\text{ m}$ ($\alpha = 1{,}2\times 10^{-5}\text{ m}^2/\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Pada waktu sangat panjang ($Fo > 0{,}5$), pengaruh dinding batas dominan dan model semi-tak terbatas gugur.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 6E dengan pemilihan domain praktis sebelum menurunkan solusi [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai model semi-tak terbatas pada pengamatan berhari-hari untuk batang tipis sepanjang beberapa sentimeter.</p>
  </details>
  <details>
  <summary><h3>E. Mengenali batasan model linier dan indikasi perlunya suku nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca mengenali kapan asumsi linier mulai gagal (amplitudo besar, reaksi kuat, radiasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi minimal tiga pemicu ketidaklinieran utama pada model panas, difusi, dan gelombang.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas bergantung suhu $k(u)$; pendinginan radiasi $u^4 - T_\infty^4$ pada suhu tinggi; ketergantungan kecepatan gelombang pada amplitudo $u u_x$; reaksi logistik $r u(1-u/K)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model linier berlaku pada pendekatan perturbasi atau perubahan kecil di sekitar suatu keadaan acuan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk radiasi di sekitar $T_\infty$: linierisasi $u^4 - T_\infty^4 \approx 4 T_\infty^3 (u - T_\infty)$ sah selama $|u - T_\infty| \ll T_\infty$ (dalam Kelvin).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada logam yang naik dari $300\text{ K}$ ke $310\text{ K}$, galat relatif pendekatan linier $4 T_\infty^3\Delta T$ terhadap $(310)^4 - (300)^4$ hanya sekitar $5\%$. Namun bila logam dipanaskan ke $900\text{ K}$, radiasi mutlak wajib memakai suku nonlinier $u^4$. Latihan: Tentukan syarat amplitudo kecil agar pendekatan $\sin u \approx u$ pada persamaan sine-Gordon memiliki galat di bawah $1\%$.</p>
  <h4>Batas Cakupan</h4><p>Buku pengantar ini tidak menurunkan solusi eksak model nonlinier; fokusnya adalah mengetahui kapan berhenti mempercayai model linier.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebagai pengingat batas cakupan pemodelan sebelum kajian kasus Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan suhu dari $20^\circ\text{C}$ ke $40^\circ\text{C}$ berarti kenaikan suhu mutlak dua kali lipat untuk radiasi Stefan-Boltzmann.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus formulasi masalah difusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara utuh satu kajian kasus nyata formulasi penyebaran polutan atau zat terlarut dalam saluran 1D, mulai dari neraca massa hingga versi tak berdimensi dan audit.</p>
  <details>
  <summary><h3>A. Deskripsi skenario fisik dan asumsi idealisasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konteks aliran saluran satu dimensi, parameter geometri, dan daftar asumsi yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum asumsi fisik yang membenarkan reduksi masalah difusi 3D menjadi model saluran 1D.</p>
  <h4>Poin bahasan</h4><p>Pencampuran sempurna melintang penampang (gradien vertikal dan lateral nol); kecepatan rata-rata $v$ seragam; koefisien dispersi longitudinal efektif $D$ konstan; peluruhan biologis orde satu $\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dispersi longitudinal efektif $D$ menggabungkan difusi molekuler dengan efek pencampuran turbulen arus [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter kasus acuan: $L = 1000\text{ m}$, $v = 0{,}25\text{ m/s}$, $D = 5\text{ m}^2/\text{s}$, $\lambda = 5\times 10^{-5}\text{ s}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saluran drainase berpenampang seragam selebar $4\text{ m}$ dan sedalam $1{,}5\text{ m}$ cukup jauh dari titik pembuangan memiliki konsentrasi yang merata di seluruh irisan, sehingga profil $C(x, t)$ cukup dinyatakan dalam koordinat jarak hilir $x \in [0, 1000]\text{ m}$. Latihan: Sebutkan satu kondisi fisik di dekat muara sungai yang menggugurkan asumsi $v$ konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan zona mati (dead zone), sedimentasi dasar, maupun variasi debit pasang surut.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh materi Bab 9C dan Bab 15D ke satu proyek utuh [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa dispersi turbulen sungai biasanya ribuan kali lebih besar daripada difusi molekuler zat dalam air tenang.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan PDP dan identifikasi tipe persamaan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $C_t + v C_x = D C_{xx} - \lambda C$ dan menguji klasifikasi serta satuan tiap suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan PDP kajian kasus dari neraca massa pada selang $[x, x+\Delta x]$ dan mengonfirmasi tipenya melalui diskriminan.</p>
  <h4>Poin bahasan</h4><p>Fluks masuk-keluar adveksi dan difusi; suku kehilangan reaksi $-\lambda C$; pembagian volume $A_c\Delta x$; uji satuan [mg/(L$\cdot$s)]; verifikasi $\Delta_D = 0$ (parabolik).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk standar urutan $(x, t)$ adalah $D C_{xx} + 0\cdot C_{xt} + 0\cdot C_{tt} - v C_x - C_t - \lambda C = 0$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_t + 0{,}25 C_x = 5 C_{xx} - 5\times 10^{-5} C$, dengan $A=5, B=0, C_{\text{koef}}=0 \implies \Delta_D = 0$ (parabolik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cek satuan setiap suku untuk $[C] = \text{kg/m}^3$: $[C_t] = \text{kg/(m}^3\cdot\text{s)}$, $[v C_x] = (\text{m/s})(\text{kg/m}^4) = \text{kg/(m}^3\cdot\text{s)}$, $[D C_{xx}] = (\text{m}^2/\text{s})(\text{kg/m}^5) = \text{kg/(m}^3\cdot\text{s)}$, $[\lambda C] = \text{s}^{-1}(\text{kg/m}^3) = \text{kg/(m}^3\cdot\text{s)}$. Keempat suku identik! Latihan: Tentukan berapa nilai $A, B, C_{\text{koef}}$ bila urutan peubah ditukar menjadi $(t, x)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas metode numerik upwind atau Crank-Nicolson untuk menyelesaikan persamaan ini.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 3A, Bab 4A, dan Bab 9C secara terpadu [S1][S3].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara simbol konsentrasi $C(x,t)$ dan koefisien orde dua $C$ pada rumus $B^2 - 4AC$.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan syarat awal dan batas masuk-keluar</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kondisi sungai bersih awal, batas masuk fluks Danckwerts atau Dirichlet, dan batas keluar bebas gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih syarat batas inlet dan outlet yang paling konsisten dengan neraca massa di kedua ujung saluran.</p>
  <h4>Poin bahasan</h4><p>IC sungai bersih $C(x,0)=0$; perbandingan BC inlet Dirichlet $C(0,t)=C_0$ vs Danckwerts $v C(0,t) - D C_x(0,t) = v C_0$; BC outlet $C_x(L,t)=0$ (zero diffusive flux).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas Danckwerts menjamin tidak ada zat terlarut yang berdifusi melawan arus keluar melewati batas masuk $x=0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Inlet Danckwerts: $C_x(0,t) - \frac{v}{D}C(0,t) = -\frac{v}{D}C_0$ (tipe Robin!). Outlet: $C_x(L,t) = 0$ (tipe Neumann!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada parameter kasus acuan ($v=0{,}25, D=5$), diperoleh $v/D = 0{,}05\text{ m}^{-1}$. Bila konsentrasi air limbah yang masuk $C_0 = 20\text{ mg/L}$, syarat Danckwerts menjadi $C_x(0,t) - 0{,}05 C(0,t) = -1{,}0$. Cek tanda: bila $C(0,t) \lt C_0$, maka $C_x(0,t) \lt 0$ (konsentrasi menurun ke arah hilir karena difusi/peluruhan). Latihan: Bandingkan nilai $C(0,t)$ antara syarat Danckwerts dan Dirichlet saat $Pe = vL/D = 50$.</p>
  <h4>Batas Cakupan</h4><p>Pada $Pe \gg 1$, selisih antara inlet Dirichlet dan Danckwerts menjadi sangat kecil (sekitar $O(1/Pe)$) sehingga Dirichlet sering dipakai untuk kesederhanaan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 7B dan 7C dengan syarat batas teknik kimia dan lingkungan nyata [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai syarat $C(L, t) = 0$ di ujung keluar saluran sungai yang justru memaksa konsentrasi turun artifisial menjadi nol di hilir.</p>
  </details>
  <details>
  <summary><h3>D. Nondimensionalisasi dan pembacaan bilangan Peclet-Damkohler</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan seluruh paket kasus acuan menjadi dua bilangan tanpa dimensi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bilangan $Pe$ dan $Da$ untuk kajian kasus saluran dan memprediksi bentuk profil konsentrasi tunaknya.</p>
  <h4>Poin bahasan</h4><p>Penskalaan $\hat{x}=x/L, \hat{t}=vt/L, \hat{C}=C/C_0$; penghitungan $Pe = vL/D = 50$ dan $Da_{\text{adv}} = \lambda L / v = 0{,}2$; prediksi penurunan eksponensial di hilir.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Damkohler advektif $Da_{\text{adv}} = \lambda L / v$ mengukur rasio waktu tinggal air di saluran ($L/v$) terhadap waktu paruh reaksi ($1/\lambda$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\hat{C}_{\hat{t}} + \hat{C}_{\hat{x}} = \frac{1}{Pe}\hat{C}_{\hat{x}\hat{x}} - Da_{\text{adv}}\hat{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $L=1000\text{ m}, v=0{,}25\text{ m/s}, D=5\text{ m}^2/\text{s}, \lambda=5\times 10^{-5}\text{ s}^{-1}$: waktu tinggal $\tau_{\text{adv}} = 1000/0{,}25 = 4000\text{ s}$, $Pe = 50$ (adveksi dominan), dan $Da_{\text{adv}} = 5\times 10^{-5}\times 4000 = 0{,}2$. Pada keadaan tunak (pendekatan $Pe \to \infty$), $C(L) \approx C_0 e^{-0{,}2} \approx 0{,}819 C_0 = 16{,}4\text{ mg/L}$. Latihan: Hitung nilai $C(L)/C_0$ bila laju peluruhan $\lambda$ naik $5$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan $C(L)\approx C_0 e^{-Da_{\text{adv}}}$ mengabaikan lapisan batas difusif tipis di ujung keluar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 10B dan Bab 17B ke estimasi rekayasa yang cepat diverifikasi [S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skala waktu difusi $L^2/D$ secara memaksa pada kasus adveksi dominan sehingga angka $Da$ tampak membingungkan ($Da_{\text{dif}}=10$).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi keterbatasan model dan rekomendasi validasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum audit kritis sebelum hasil formulasi digunakan untuk pengambilan keputusan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar uji sensitivitas dan validasi lapangan yang wajib melengkapi model difusi 1D.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas terhadap ketidakpastian parameter $D$ dan $\lambda$; pengujian kewajaran fisik $0 \le C(x,t) \le C_0$; verifikasi bahwa profil meluruh monoton terhadap $x$; kapan perlu naik ke model 2D/3D.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi model adalah perbandingan sistematis prediksi matematis terhadap pengukuran di beberapa titik hilir saluran [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas prinsip maksimum: karena $\lambda > 0$ dan sumber internal nol, solusi fisik wajib memenuhi $0 \le \hat{C}(\hat{x}, \hat{t}) \le 1$ di seluruh domain.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hasil perhitungan numerik memberi $\hat{C}(0{,}5; 1) = -0{,}03$ (konsentrasi negatif!), ini adalah bukti pasti galat numerik (dispersi numerik atau grid terlalu kasar untuk $Pe=50$), bukan kesalahan alam. Latihan: Tentukan ukuran sel maksimum $\Delta x$ agar bilangan Peclet sel $Pe_\Delta = v\Delta x / D \le 2$ pada kasus acuan.</p>
  <h4>Batas Cakupan</h4><p>Studi optimasi pengolahan limbah berada pada cabang Ilmu Lingkungan, bukan Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus difusi dan menyiapkan diskusi formal kewellposisan pada Bab 19 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketidaksesuaian dengan data lapangan selalu berarti PDP salah tipe, padahal bisa berasal dari estimasi $D$ atau asumsi pencampuran penuh yang belum tercapai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kewellposisan Hadamard</h2></summary>
<p><strong>Catatan:</strong> Bab tambahan ini memperkuat fondasi teoretis Buku 32 dengan membedah tiga syarat kewellposisan (well-posedness) menurut Jacques Hadamard: keberadaan, ketunggalan, dan ketergantungan kontinu pada data.</p>
  <details>
  <summary><h3>A. Tiga syarat kewellposisan menurut Hadamard</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan standar baku agar sebuah masalah PDP layak dimodelkan secara ilmiah dan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ketiga kriteria Hadamard (existence, uniqueness, stability) dan alasan masing-masing mutlak penting bagi aplikasi nyata.</p>
  <h4>Poin bahasan</h4><p>Keberadaan (solusi minimal ada satu); ketunggalan (solusi tidak bercabang dua untuk data yang sama); kestabilan (gangguan kecil pada data hanya menimbulkan perubahan kecil pada solusi).</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu masalah nilai awal/batas disebut terformulasi dengan baik (well-posed) menurut Hadamard jika memenuhi keberadaan, ketunggalan, dan ketergantungan kontinu terhadap data awal serta batas [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kestabilan dalam norma $\|\cdot\|$: jika $\|\phi_1 - \phi_2\| \lt \delta$, maka $\|u_1(\cdot, t) - u_2(\cdot, t)\| \le C(t)\delta$ (untuk $t \in [0, T]$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran suhu awal batang oleh termometer selalu memiliki galat kecil $\pm 0{,}1^\circ\text{C}$. Jika model stabil, prediksi suhu satu jam kemudian hanya meleset sekitar $0{,}1^\circ\text{C}$ atau bahkan lebih kecil. Jika model tidak stabil, galat $0{,}1^\circ\text{C}$ dapat meledak menjadi jutaan derajat. Latihan: Jelaskan mengapa ketiadaan ketunggalan membuat simulasi komputer tidak dapat dipercaya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian keberadaan umum menggunakan analisis fungsional (ruang Sobolev dan teorema Lax-Milgram) berada di luar lingkup pengantar.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh pembahasan Bab 6 sampai Bab 8 dengan kriteria teoretis akhir [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah yang memiliki solusi unik otomatis pasti stabil; contoh klasik Bab 6D membantah anggapan ini.</p>
  </details>
  <details>
  <summary><h3>B. Contoh masalah tak ada solusi (overdetermined atau tak kompatibel)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dua cara paling umum syarat keberadaan gagal terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kegagalan keberadaan akibat kelebihan syarat (overdetermined) maupun pelanggaran syarat kompatibilitas fluks.</p>
  <h4>Poin bahasan</h4><p>Memberi dua syarat awal pada persamaan panas; memberi syarat batas Neumann yang tidak berintegral nol pada persamaan Laplace; pertentangan syarat di titik sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah kelebihan data (overdetermined) memaksakan lebih banyak kondisi daripada derajat kebebasan solusi PDP [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\Delta u = 0$ pada $\Omega$ dengan $\partial_n u = h$ di $\partial\Omega$, syarat perlu keberadaan adalah $\oint_{\partial\Omega} h\,ds = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $[0, 1]^2$, masalah $\Delta u = 0$ dengan $u_x(0,y)=0, u_x(1,y)=1, u_y(x,0)=0, u_y(x,1)=0$ memiliki integral fluks keluar $\int_0^1 1\,dy = 1 \neq 0$, sehingga tidak memiliki solusi klasik sama sekali. Latihan: Tunjukkan bahwa $u_t = u_{xx}$ pada $\mathbb{R}$ dengan $u(x,0)=\sin x$ dan $u_t(x,0)=0$ tidak memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Solusi kuadrat terkecil atau relaksasi numerik tidak dibahas sebagai pengganti keberadaan klasik.</p>
  <h4>Keterkaitan</h4><p>Menyambung kembali syarat kompatibilitas Bab 7B dan Bab 8E [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba terus mencari deret Fourier ketika integral fluks batas Neumann sudah jelas tidak bernilai nol.</p>
  </details>
  <details>
  <summary><h3>C. Contoh masalah tak tunggal (underdetermined atau mode nol)</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa kekurangan satu syarat batas atau kehadiran kernel nontrivial merusak ketunggalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab kegagalan ketunggalan dan cara menambahkan kendala minimal untuk memulihkannya.</p>
  <h4>Poin bahasan</h4><p>Kekurangan BC di satu ujung; pergeseran konstanta $u + C$ pada Laplace Neumann murni; resonansi nilai eigen $\Delta u + \lambda_n u = 0$ dengan Dirichlet nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah memiliki ketunggalan jika selisih $w = u_1 - u_2$ dari dua solusi berdata identik wajib memenuhi $w \equiv 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $\Delta u = 0$ Neumann murni, jika $u$ solusi maka $u + C$ juga solusi untuk setiap $C \in \mathbb{R}$. Tambahkan kendala $\iint_\Omega u\,dA = 0$ agar unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan gelombang $u_{tt} = u_{xx}$ di $(0, 1)\times(0,\infty)$ yang hanya diberi $u(0,t)=0, u(1,t)=0, u(x,0)=0$ (tanpa $u_t(x,0)$), baik $u_1 \equiv 0$ maupun $u_2 = \sin(\pi x)\sin(\pi t)$ memenuhi seluruh syarat! Ketunggalan gagal. Latihan: Sebutkan dua solusi berbeda untuk $u_{xx} + u_{yy} + 2\pi^2 u = 0$ pada $[0, 1]^2$ dengan $u=0$ di seluruh tepi.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk masalah linier; solusi tak tunggal pada persamaan nonlinier (bifurkasi) berada di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menyambung prinsip maksimum Subbab 11B dan kekekalan energi Subbab 11C [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa selama ada satu solusi yang berhasil ditemukan oleh pemisahan peubah, solusi itu pasti satu-satunya.</p>
  </details>
  <details>
  <summary><h3>D. Contoh masalah tak stabil: Laplace Cauchy dan panas mundur</h3></summary>
  <p><strong>Catatan:</strong> Membedah dua contoh tandingan Hadamard paling terkenal dalam sejarah matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketidakstabilan masalah Cauchy untuk persamaan Laplace dan persamaan panas mundur menggunakan barisan data frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Konstruksi contoh asli Hadamard $u_n(x,y) = \frac{1}{n^2}\sin(nx)\sinh(ny)$ untuk $\Delta u = 0$; peluruhan data $u_n(x,0)=0, u_{n,y}(x,0)=\frac{1}{n}\sin(nx) \to 0$; ledakan solusi untuk setiap $y > 0$; perbandingan dengan panas mundur.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakstabilan Hadamard terjadi bila barisan data $\|d_n\| \to 0$ menghasilkan barisan solusi $\|u_n\| \to \infty$ pada titik dalam domain [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh Hadamard: $u_n(x,y) = \frac{1}{n^2}\sin(nx)\sinh(ny)$ memenuhi $u_{xx}+u_{yy}=0$, $u_n(x,0)=0$, $u_{n,y}(x,0)=\frac{1}{n}\sin(nx)$. Untuk $y > 0$, $\sinh(ny) \sim \frac{1}{2}e^{ny}$, sehingga $\frac{e^{ny}}{2n^2} \to \infty$ saat $n \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $n = 20$ dan $y = 1$, amplitudo data kecepatan awal hanya $1/20 = 0{,}05$, namun nilai solusi di $y=1$ meledak mencapai $\frac{\sinh(20)}{400} \approx 6{,}06\times 10^5$! Latihan: Tunjukkan bahwa untuk $u_t = -u_{xx}$, barisan $u_n(x,t) = \frac{1}{n}e^{n^2 t}\sin(nx)$ juga menunjukkan ketidakstabilan serupa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya membuktikan ketidakstabilan; teknik stabilisasi masalah invers (inverse problems) berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis waktu mundur Subbab 6D dengan bukti klasik untuk persamaan eliptik [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira masalah Cauchy untuk persamaan Laplace selalu mustahil diselesaikan secara formal; pada data analitik tertentu solusinya memang ada, tetapi tetap tidak stabil terhadap galat kecil.</p>
  </details>
  <details>
  <summary><h3>E. Bukti kestabilan sederhana untuk panas dan gelombang 1D</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sisi positifnya: bagaimana prinsip maksimum dan energi membuktikan kestabilan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan pertidaksamaan kestabilan untuk IBVP panas (norma maksimum) dan gelombang (norma energi).</p>
  <h4>Poin bahasan</h4><p>Untuk panas: $\|u_1 - u_2\|_\infty \le \max\{\|\phi_1 - \phi_2\|_\infty, \text{batas}\}$; untuk gelombang: $E_{u_1 - u_2}(t) = E_{u_1 - u_2}(0)$; arti praktis jaminan kestabilan ini bagi komputasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi kestabilan (stability estimate) adalah pertidaksamaan kuantitatif yang mengikat selisih dua solusi dengan selisih datanya [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panas Dirichlet: $\max_{[0,L]\times[0,T]} |u_1 - u_2| \le \max\left(\max_x |\phi_1-\phi_2|, \max_t |g_{0,1}-g_{0,2}|, \max_t |g_{L,1}-g_{L,2}|\right)$. Gelombang homogen: $E_{u_1-u_2}(t) = E_{u_1-u_2}(0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika dua pengukuran suhu awal batang berbeda paling banyak $0{,}2^\circ\text{C}$ di seluruh titik dan ujung-ujungnya sama persis, maka selisih suhu prediksi di seluruh waktu masa depan dijamin tidak pernah melebihi $0{,}2^\circ\text{C}$. Latihan: Tunjukkan bahwa estimasi kestabilan panas ini secara otomatis membuktikan ketunggalan (setel $\phi_1=\phi_2$ dan $g_1=g_2$).</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini berlaku untuk masalah linier; pada persamaan nonlinier tertentu, selisih kecil dapat tumbuh eksponensial.</p>
  <h4>Keterkaitan</h4><p>Menyambung prinsip maksimum Subbab 11B dan kekekalan energi Subbab 11C menjadi satu bukti lengkap [S3].</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa untuk persamaan gelombang tak teredam, galat awal tidak meluruh melainkan tetap berosilasi dengan energi yang sama.</p>
  </details>
  <details>
  <summary><h3>F. Menghubungkan kewellposisan dengan metode numerik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa simulasi komputer pada masalah tak well-posed pasti gagal betapa pun kecilnya $\Delta x$ dan $\Delta t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran teorema ekuivalensi Lax secara kualitatif: konsistensi + kestabilan = konvergensi.</p>
  <h4>Poin bahasan</h4><p>Mengapa galat pembulatan floating-point ($\sim 10^{-16}$) bertindak seperti gangguan frekuensi tinggi; kegagalan skema apa pun pada panas mundur; peran regularisasi dan pemeriksaan kestabilan sebelum coding.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi mengukur seberapa dekat persamaan beda hingga dengan PDP asalnya saat $\Delta x, \Delta t \to 0$; kestabilan mengendalikan pertumbuhan galat pembulatan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis pemodel: periksa kewellposisan analitis $\to$ periksa kestabilan skema (misal CFL) $\to$ baru jalankan komputasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperhalus grid dari $\Delta x = 0{,}01$ menjadi $0{,}001$ pada masalah panas mundur justru MEMPERBURUK hasil karena grid yang lebih halus mampu merepresentasikan mode frekuensi $n$ yang lebih tinggi, yang tumbuh sebagai $e^{\alpha n^2 t}$. Latihan: Mengapa pemeriksaan $B^2-4AC$ dan arah waktu selalu wajib dilakukan sebelum menulis skrip simulasi?</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal teorema Lax-Richtmyer berada pada mata kuliah Analisis Numerik PDP.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 dan mempersiapkan peralihan ke buku-buku metode penyelesaian di Rumpun 08 [S3].</p>
  <h4>Kesalahan umum</h4><p>Berusaha memperbaiki simulasi yang meledak hanya dengan memperbanyak titik grid tanpa memeriksa kewellposisan masalahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Daftar Periksa Induk dan Jembatan ke Buku 33</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh protokol klasifikasi dan formulasi Buku 32 ke dalam satu daftar periksa kerja, memetakan prasyarat menuju Buku 33 (metode karakteristik orde satu), dan mengarahkan ke Buku 34 sampai 37.</p>
  <details>
  <summary><h3>A. Protokol enam langkah klasifikasi dan formulasi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua langkah kerja dari Bab 2 sampai Bab 19 dalam urutan eksekusi tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit menyeluruh terhadap setiap masalah PDP baru memakai tepat enam langkah berurutan.</p>
  <h4>Poin bahasan</h4><p>Langkah 1 (identifikasi peubah bebas, orde, kelinearan, homogenitas); langkah 2 (pindahkan semua suku ke kiri dan baca $(A, B, C)$); langkah 3 (hitung $\Delta_D$ dan petakan wilayah); langkah 4 (verifikasi jumlah IC dan BC serta kompatibilitas sudut); langkah 5 (nondimensionalisasi dan cek satuan); langkah 6 (cek kewellposisan Hadamard).</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol enam langkah adalah daftar periksa standar yang wajib lolos sebelum sebuah model PDP dikirim ke tahap penyelesaian [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan verifikasi: (Profil) $\to$ (Koefisien) $\to$ ($\Delta_D$) $\to$ (IC/BC) $\to$ (Dimensi) $\to$ (Hadamard).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Terapkan ke $u_t = 0{,}01 u_{xx}$ pada $(0,1)\times(0,\infty)$ dengan $u(0,t)=u(1,t)=0$, $u(x,0)=\sin(\pi x)$: (1) 2 peubah, orde 2, linier homogen; (2) $A=0{,}01, B=0, C=0$; (3) $\Delta_D=0$ parabolik; (4) 1 IC + 2 BC, kompatibel; (5) $\tau=100\text{ s}$; (6) well-posed oleh prinsip maksimum. Lolos 6/6. Latihan: Jalankan protokol enam langkah pada $u_{tt} = 4u_{xx}$, $u(0,t)=u(1,t)=0$, $u(x,0)=x(1-x)$, $u_t(x,0)=0$.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini memeriksa validitas formulasi, bukan mengerjakan integrasi atau deret Fourier solusinya.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh isi Bab 1 sampai Bab 19 menjadi satu halaman kendali mutu [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah pengujian dimensi dan kompatibilitas sudut karena merasa sudah hafal bentuk klasik persamaan.</p>
  </details>
  <details>
  <summary><h3>B. Menguji kesiapan prasyarat menuju Buku 33 (Orde Satu)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan konsep dari Buku 32 yang langsung dibutuhkan saat mempelajari metode karakteristik orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi penguasaan notasi subskrip, hukum kekekalan, dan perbedaan linier vs kuasilinier sebelum membuka Buku 33.</p>
  <h4>Poin bahasan</h4><p>Penguasaan persamaan transpor $u_t + c u_x = 0$; konsep kurva karakteristik; pemahaman persamaan kuasilinier $a(x,y,u)u_x + b(x,y,u)u_y = c(x,y,u)$; intuisi perpotongan karakteristik dan gelombang kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode karakteristik mereduksi PDP orde satu menjadi sistem PDB di sepanjang kurva-kurva karakteristik [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a u_x + b u_y = c$, sistem karakteristiknya adalah $\frac{dx}{ds} = a$, $\frac{dy}{ds} = b$, $\frac{du}{ds} = c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan adveksi murni $u_t + 3 u_x = 0$ dengan $u(x,0) = e^{-x^2}$, kurva karakteristik memenuhi $dx/dt = 3 \implies x - 3t = x_0$. Di sepanjang garis ini $u$ konstan, memberi $u(x,t) = e^{-(x-3t)^2}$. Latihan: Tulis sistem karakteristik untuk persamaan $u_t + x u_x = 0$ dan periksa bahwa $u$ konstan sepanjang $x e^{-t} = \text{konstan}$.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian penuh persamaan Burgers kuasilinier dan kondisi kejut Rankine-Hugoniot dibahas di Buku 33, bukan di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung konsep kurva karakteristik Subbab 4B dan hukum kekekalan Subbab 9A ke Buku 33 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode karakteristik hanya berlaku untuk persamaan linier berkoefisien tetap.</p>
  </details>
  <details>
  <summary><h3>C. Peta jalan menuju Buku 34 sampai Buku 37</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan posisi Buku 32 sebagai fondasi bersama bagi seluruh buku pemecahan PDP berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan topik lanjutan mana yang dikerjakan di Buku 33, 34, 35, 36, dan 37 agar pembaca tahu arah belajar berikutnya.</p>
  <h4>Poin bahasan</h4><p>Buku 33 (karakteristik orde satu); Buku 34 (panas & gelombang 1D dengan pemisahan peubah dan deret Fourier); Buku 35 (Laplace/Poisson 2D dan koordinat kutub/silinder); Buku 36 (transformasi Fourier & Laplace untuk domain tak terbatas); Buku 37 (metode numerik beda hingga dasar).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta jalan Rumpun 08 mengurutkan pembelajaran PDP dari formulasi dan klasifikasi menuju pemecahan analitik dan numerik [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur estafet: Klasifikasi (32) $\to$ Orde 1 (33) $\to$ Panas & Gelombang 1D (34) $\to$ Laplace 2D (35) $\to$ Transformasi (36) $\to$ Numerik (37).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seorang pembaca memiliki masalah panas 1D pada $[0, L]$ dengan syarat batas Dirichlet homogen (seperti pada Bab 16), langkah penyelesaian penuhnya ada di Buku 34. Jika domainnya semi-tak terbatas $x > 0$ (seperti pada Subbab 6E), langkah penyelesaiannya ada di Buku 36. Latihan: Tentukan buku tujuan yang tepat untuk menyelesaikan masalah pelat persegi Laplace pada Subbab 7E.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas rincian teknis buku-buku lanjutan tersebut di dalam Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menjamin batas cakupan yang tegas antar-buku dalam Rumpun 08 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Melompat langsung ke Buku 34 atau 35 tanpa menguasai formulasi syarat batas dan homogenisasi pada Bab 7 dan Bab 8.</p>
  </details>
  <details>
  <summary><h3>D. Kesimpulan sintesis notasi dan konvensi Rumpun 08</h3></summary>
  <p><strong>Catatan:</strong> Mengunci konsistensi simbol agar perpindahan dari Buku 32 ke buku berikutnya berjalan mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh konvensi tanda diskriminan, normal luar, difusivitas $\alpha$, dan kecepatan gelombang $c$ diingat secara seragam.</p>
  <h4>Poin bahasan</h4><p>Konvensi $\Delta_D = B^2 - 4AC$ pada $Au_{xx}+Bu_{xy}+Cu_{yy}$; konvensi normal keluar $\mathbf{n}$; konvensi satuan SI untuk $\alpha, D, c, k, h$; konvensi nama syarat batas Dirichlet/Neumann/Robin.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar notasi seragam mencegah kesalahan tanda saat menggabungkan teorema dari tiga buku rujukan [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Simbol tetap: $u$ (medan tak diketahui), $\alpha = k/(c\rho)$ (difusivitas termal), $D$ (difusivitas massa), $c = \sqrt{T/\mu}$ (kecepatan gelombang), $Bi = hL/k$, $Pe = vL/D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila di literatur lain ditemukan simbol $k$ untuk difusivitas termal (bukan konduktivitas), periksa satuannya: bila m$^2$/s maka ia setara dengan $\alpha$; bila W/(m$\cdot$K) maka ia konduktivitas $k$. Latihan: Identifikasi arti fisik simbol $\kappa$ dalam $u_t = \kappa u_{xx}$ dari satuan m$^2$/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya menetapkan konvensi standar yang dipakai pada buku-buku Rumpun 08.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konvensi [S1], [S2], dan [S3] agar pembaca tidak bingung oleh variasi huruf di buku luar.</p>
  <h4>Kesalahan umum</h4><p>Membaca huruf $k$ selalu sebagai konduktivitas termal tanpa mengecek satuan yang tertera di soal.</p>
  </details>
  <details>
  <summary><h3>E. Tiga latihan penutup lintas bab (uji integrasi)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tiga soal integrasi akhir yang menggabungkan klasifikasi, formulasi, nondimensionalisasi, dan uji Hadamard.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan tiga studi mini terpadu tanpa melihat kunci terlebih dahulu sebagai bukti kesiapan penuh.</p>
  <h4>Poin bahasan</h4><p>Soal 1 (klasifikasi wilayah campuran & karakteristik); soal 2 (formulasi lengkap batang panas berujung konveksi + keadaan tunak); soal 3 (diagnosis kewellposisan dan pemilihan buku lanjutan).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji integrasi menilai kemampuan menyambungkan seluruh konsep Bab 1 hingga Bab 19 pada masalah baru [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan penuh protokol enam langkah Subbab 20A pada setiap soal integrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Soal mini 1: Klasifikasikan daerah tipe untuk $y u_{xx} + 2u_{xy} + x u_{yy} = u_x$ (jawaban ringkas: $\Delta_D = 4 - 4xy$, garis parabolik hiperbola $xy=1$; hiperbolik di $xy\lt 1$, eliptik di $xy>1$). Latihan: Kerjakan penuh Soal 2 (batang $L=0{,}5\text{ m}$, $u(0,t)=0$, ujung kanan konveksi $h/k=2\text{ m}^{-1}$, $u(x,0)=80$) dan Soal 3 (audit $u_t = -2u_{xx}$ pada $[0,1]$).</p>
  <h4>Batas Cakupan</h4><p>Penilaian akhir tidak menuntut jawaban numerik deret Fourier transien.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh cakupan evaluasi Buku 32 [S1][S2][S3].</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan soal integrasi secara terpisah-pisah tanpa mengecek apakah hasil langkah sebelumnya konsisten dengan langkah berikutnya.</p>
  </details>
  <details>
  <summary><h3>F. Katalog rujukan dan catatan pemakaian sumber</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran spesifik tiap referensi utama [S1], [S2], dan [S3] untuk pendalaman mandiri pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke buku rujukan yang paling cocok untuk tiap kebutuhan: latihan teknis, aplikasi termal, atau bukti ketat kewellposisan.</p>
  <h4>Poin bahasan</h4><p>Peran [S1] Boyce, DiPrima, & Meade (2021) untuk pengantar IBVP dan persamaan panas/gelombang terstruktur; peran [S2] Zill (2018) untuk contoh rekayasa, batas Robin, dan soal cerita; peran [S3] Strauss (2008) untuk klasifikasi formal, hukum kekekalan, karakteristik, energi, dan kewellposisan Hadamard.</p>
  <h4>Definisi &amp; notasi</h4><p>Keterlacakan rujukan memastikan setiap definisi, teorema, dan contoh tandingan dalam buku ini bersumber pada karya akademik terverifikasi [S1][S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan rujukan cepat: klasifikasi & Hadamard $\to$ [S3]; formulasi & batas standar $\to$ [S1]; aplikasi fisika & teknik $\to$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembaca yang ingin mempelajari lebih dalam bukti ketidakstabilan contoh Hadamard pada Subbab 19D dapat langsung membuka Bab 1 dan Bab 6 dari Strauss (2008) [S3]. Latihan: Cocokkan rujukan paling relevan untuk meninjau kembali penurunan hukum Fourier batang panas pada Subbab 9B.</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat tiga buku teks inti terverifikasi; tidak menyertakan artikel jurnal riset lanjutan yang berada di luar tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh sitasi [S1], [S2], [S3] dalam teks dengan Daftar Pustaka di akhir berkas.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nomor bab tertentu dari edisi buku yang berbeda tanpa mencocokkan edisi dan ISBN pada Daftar Pustaka.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>[S1] Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-12). Wiley. ISBN 978-1-119-77767-0. <a href="https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150">https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150</a></li>
<li>[S2] Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. ISBN 978-1-337-63251-5. <a href="https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061">https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061</a></li>
<li>[S3] Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (ed. ke-2). Wiley. ISBN 978-0-470-05456-7. <a href="https://www.wiley.com/en-us/partial-differential-equations-an-introduction-2nd-edition-p-9780470054567">https://www.wiley.com/en-us/partial-differential-equations-an-introduction-2nd-edition-p-9780470054567</a></li>
</ul>
