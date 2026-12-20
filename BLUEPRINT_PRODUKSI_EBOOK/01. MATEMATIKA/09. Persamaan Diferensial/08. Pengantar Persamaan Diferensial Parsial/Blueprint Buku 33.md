<h1>Persamaan Orde Satu dan Metode Karakteristik</h1>

<h2>Daftar Bab Buku 33</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas persamaan diferensial parsial (PDP) orde satu pada dua peubah bebas: gagasan geometris dan aljabar PDP orde satu, persamaan transpor linier, kurva karakteristik, penyelesaian sepanjang lintasan karakteristik, syarat awal pada kurva non-karakteristik (masalah Cauchy), metode karakteristik bentuk umum, persamaan kuasilinier (termasuk Burgers inviskid), solusi lengkap dan solusi umum, karakteristik serta daerah pengaruh, perpotongan karakteristik dan terbentuknya gelombang kejut (kondisi lompatan Rankine-Hugoniot dan kipas ekspansi/rarefaction), tafsiran fisis pada arus lalu lintas Lighthill-Whitham-Richards, tabel persamaan ciri, audit kesalahan umum karakteristik, bank latihan transpor dan kuasilinier, soal cerita rambatan gelombang air dangkal sederhana, penaksiran kualitatif profil solusi, kajian kasus aliran lalu lintas satu jalur, serta daftar periksa induk menuju Buku 34. Klasifikasi serta formulasi umumnya berada pada Buku 32; persamaan gelombang orde dua berada pada Buku 34; pemisahan variabel dan transformasi berada pada Buku 35 dan Buku 36.</p>

<p><strong>Rujukan Utama:</strong> [S1] Boyce, DiPrima, &amp; Meade (2021); [S2] Zill (2018); [S3] Strauss (2008). Daftar pustaka lengkap disajikan pada bagian akhir berkas.</p>

<details>
<summary><h2>Bab 1: Gagasan persamaan parsial orde satu</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mengenalkan anatomi PDP orde satu dua peubah bebas, arti geometris bidang singgung permukaan solusi, serta peta perbedaan linier, semilinier, kuasilinier, dan nonlinier penuh.</p>
  <details>
  <summary><h3>A. Bentuk umum dan arti geometris PDP orde satu</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan persamaan $a u_x + b u_y = c$ dengan ortogonalitas vektor normal permukaan terhadap medan vektor karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti geometris PDP orde satu linier dan kuasilinier sebagai syarat bahwa medan vektor $(a, b, c)$ selalu menyinggung permukaan grafik $z = u(x, y)$.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $F(x, y, u, u_x, u_y) = 0$; vektor normal permukaan $z - u(x, y) = 0$ yaitu $\mathbf{N} = (u_x, u_y, -1)$; hasil kali titik $(a, b, c)\cdot(u_x, u_y, -1) = 0$; konsep kurva integral di ruang $(x, y, u)$.</p>
  <h4>Definisi &amp; notasi</h4><p>PDP orde satu pada dua peubah bebas adalah persamaan yang hanya melibatkan fungsi tak diketahui $u(x, y)$ dan turunan parsial pertamanya $u_x, u_y$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk kuasilinier $a(x,y,u)u_x + b(x,y,u)u_y = c(x,y,u)$ setara secara geometris dengan $(a, b, c) \cdot (u_x, u_y, -1) = 0$, sehingga setiap kurva $(x(s), y(s), u(s))$ yang memenuhi $(x', y', u') = (a, b, c)$ berada tepat di atas permukaan solusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan $u_x + 2u_y = 0$ memiliki medan arah konstan $(1, 2, 0)$. Permukaan solusi $z = u(x,y)$ tersusun atas kumpulan garis lurus mendatar sejajar vektor $(1, 2, 0)$, yakni $u(x, y) = f(y - 2x)$. Latihan: Tentukan vektor singgung ruang $(a, b, c)$ untuk persamaan $x u_x + y u_y = u$ dan uji apakah permukaan kerucut $u = \sqrt{x^2+y^2}$ memenuhinya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada dua peubah bebas $(x, y)$ atau $(x, t)$; perluasan ke $n$ peubah bebas mengikuti pola vektor yang sama namun tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung dari klasifikasi dan pengenalan orde pada Buku 32 serta membuka fondasi kurva karakteristik pada Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi umum PDP orde satu hanya memuat satu konstanta sembarang $C$ seperti PDB orde satu, padahal ia memuat satu fungsi sembarang satu peubah.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal kelas linier, semilinier, dan kuasilinier</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tajam ketiga kelas utama yang dapat diselesaikan langsung oleh metode karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan PDP orde satu menjadi linier homogen, linier tak homogen, semilinier, kuasilinier, atau nonlinier penuh.</p>
  <h4>Poin bahasan</h4><p>Linier ($a,b$ hanya fungsi $x,y$; $c = d(x,y)u + e(x,y)$); semilinier ($a,b$ hanya fungsi $x,y$; $c$ boleh nonlinier dalam $u$); kuasilinier ($a,b,c$ boleh bergantung pada $u$); nonlinier penuh (turunan $u_x, u_y$ masuk secara nonlinier).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada PDP kuasilinier, persamaan tetap bersifat linier dalam turunan parsial $u_x$ dan $u_y$ walaupun koefisiennya memuat $u$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek berurutan: (1) ada $u_x^2, u_y^2, u_x u_y$? $\to$ nonlinier penuh; (2) $a, b$ memuat $u$? $\to$ kuasilinier; (3) $c$ nonlinier dalam $u$? $\to$ semilinier; (4) selainnya $\to$ linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $u_t + 3u_x = -2u$ adalah linier homogen; $u_t + 3u_x = u^2$ adalah semilinier; $u_t + u u_x = 0$ (Burgers inviskid) adalah kuasilinier; $u_x^2 + u_y^2 = 1$ (eikonal) adalah nonlinier penuh. Latihan: Klasifikasikan (a) $x u_x + y u_y = \sin u$ dan (b) $u_t + e^u u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Metode karakteristik Charpit untuk PDP orde satu nonlinier penuh hanya disentuh ringkas di Bab 8 dan tidak menjadi fokus inti.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2C pada Buku 32 dan mengarahkan pemilihan strategi pada Bab 6 dan Bab 7 [S3].</p>
  <h4>Kesalahan umum</h4><p>Melabeli persamaan transpor berkoefisien variabel $x u_x + t u_t = 0$ sebagai kuasilinier hanya karena koefisiennya bukan angka tetap.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung contoh paling sederhana $a u_x + b u_y = 0$</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan teknik rotasi koordinat sederhana sebelum memakai sistem PDB parameter $s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan koefisien konstan $a u_x + b u_y = 0$ dengan perubahan koordinat $(\xi, \eta)$ sehingga tereduksi menjadi $u_\xi = 0$.</p>
  <h4>Poin bahasan</h4><p>Pemilihan arah baru sejajar $(a, b)$ dan tegak lurus $(b, -a)$; penerapan aturan rantai; integrasi langsung $u_\xi = 0 \implies u = f(\eta)$; pemeriksaan balik substitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis-garis $\eta = bx - ay = \text{konstan}$ adalah garis karakteristik tempat nilai solusi $u$ bernilai tetap [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a u_x + b u_y = 0$ ($a, b$ konstan tak keduanya nol), solusi umumnya adalah $u(x, y) = f(bx - ay)$ dengan $f$ fungsi terdiferensialkan sembarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $2u_x - 5u_y = 0$, pilih $\eta = -5x - 2y$ (atau setara $5x + 2y$). Diperoleh $u(x, y) = f(5x + 2y)$. Cek: $u_x = 5f'$, $u_y = 2f'$, sehingga $2(5f') - 5(2f') = 0$. Jika $u(x, 0) = \sin x$, maka $f(5x) = \sin x \implies f(\eta) = \sin(\eta/5) \implies u(x,y) = \sin(x + 0{,}4 y)$. Latihan: Selesaikan $3u_x + 4u_y = 0$ dengan $u(0, y) = e^{-y^2}$.</p>
  <h4>Batas Cakupan</h4><p>Trik perubahan koordinat linier langsung ini hanya mulus untuk $a, b$ konstan; bila $a, b$ bergantung pada $(x, y, u)$, diperlukan metode karakteristik penuh Bab 4 dan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan intuitif ke persamaan transpor Bab 2 dan metode koordinat karakteristik Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara $ax + by$ (tegak lurus karakteristik) dan $bx - ay$ (sepanjang karakteristik).</p>
  </details>
  <details>
  <summary><h3>D. Menambahkan suku peluruhan atau sumber pada persamaan orde satu</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana $u_t + c u_x = -r u + g(x, t)$ tetap mudah diselesaikan sepanjang garis karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah persamaan berkoefisien tetap dengan suku orde nol $-ru$ atau sumber $g(x,t)$ menjadi PDB orde satu linier di sepanjang garis $x - ct = x_0$.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan turunan berarah $\frac{d}{dt}u(x_0+ct, t) = u_t + c u_x$; penyelesaian PDB linear dengan faktor pengintegralan $e^{rt}$; pembedaan efek pergeseran dan efek peluruhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan material (atau turunan total sepanjang lintasan) adalah $D_t u = \frac{d}{dt} u(x(t), t) = u_t + x'(t) u_x$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x + r u = 0$ dengan $u(x, 0) = \phi(x)$, solusi eksaknya adalah $u(x, t) = e^{-rt}\phi(x - ct)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah zat bergerak ke kanan dengan kecepatan $c = 2\text{ m/s}$ sambil meluruh dengan laju $r = 0{,}5\text{ s}^{-1}$. Bila profil awalnya $\phi(x) = 10 e^{-x^2}$, maka $u(x, t) = 10 e^{-0{,}5 t} e^{-(x - 2t)^2}$. Pada $t = 2\text{ s}$, puncak bergeser ke $x = 4\text{ m}$ dengan tinggi $10 e^{-1} \approx 3{,}68$. Latihan: Selesaikan $u_t + u_x = 2t$ dengan $u(x, 0) = \cos x$.</p>
  <h4>Batas Cakupan</h4><p>Jika sumber $g(x, t)$ tidak memiliki antiturunan elementer, solusi tetap sah ditulis dalam bentuk integral Duhamel.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 1C langsung ke persamaan transpor berredaman pada Bab 2 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengganti $x$ dengan $x - ct$ di dalam faktor peluruhan $e^{-rt}$ padahal peluruhan bergantung pada waktu tempuh $t$, bukan pada posisi $x$.</p>
  </details>
  <details>
  <summary><h3>E. Menguji balik solusi dengan aturan rantai dan syarat awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebiasaan verifikasi dua langkah: uji substitusi PDP dan uji kecocokan data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kebenaran solusi PDP orde satu melalui substitusi langsung turunan parsial serta evaluasi pada kurva awal.</p>
  <h4>Poin bahasan</h4><p>Menghitung $u_x$ dan $u_y$ dari solusi akhir; mengecek identitas ruas kiri sama dengan ruas kanan; mengecek $u(x, 0) = \phi(x)$ (atau kurva $\Gamma$); memeriksa domain singularitas jika koefisien bisa bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji silang solusi memastikan tidak ada kekeliruan tanda saat menginversikan parameter $(s, \tau) \mapsto (x, y)$ [S1][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisa verifikasi $R_1 = a u_x + b u_y - c \equiv 0$ pada domain dan $R_2 = u|_{\Gamma} - \phi \equiv 0$ pada kurva awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji kandidat $u(x, t) = e^{-t}\sin(x - 3t)$ untuk $u_t + 3u_x + u = 0$, $u(x,0)=\sin x$. Hitung $u_t = -e^{-t}\sin(x-3t) - 3e^{-t}\cos(x-3t)$ dan $3u_x = 3e^{-t}\cos(x-3t)$. Jumlah $u_t + 3u_x + u = 0$ identik, dan $u(x,0) = \sin x$. Latihan: Verifikasi bahwa $u(x, y) = x^2 f(y/x)$ memenuhi $x u_x + y u_y = 2u$ untuk $x \neq 0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk solusi implisit kuasilinier $F(x, y, u) = 0$, uji dilakukan memakai diferensiasi implisit $u_x = -F_x/F_u$ dan $u_y = -F_y/F_u$.</p>
  <h4>Keterkaitan</h4><p>Menjadi protokol wajib di seluruh latihan Bab 14 dan Bab 15 serta mendeteksi kesalahan Bab 13 [S3].</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek kecocokan syarat awal tanpa mensubstitusi kembali turunan ke dalam PDP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan transpor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas tuntas persamaan transpor (adveksi) linier $u_t + c u_x = 0$, varian kecepatan berubah $c(x,t)$, domain semi-tak terbatas dengan syarat batas masuk, serta tafsiran fisis pergeseran profil.</p>
  <details>
  <summary><h3>A. Transpor kecepatan konstan ke kanan dan ke kiri</h3></summary>
  <p><strong>Catatan:</strong> Membedakan arah rambat dari tanda $c$ pada $u_t + c u_x = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah rambat, bentuk profil pada waktu $t > 0$, dan solusi eksplisit $u(x, t) = \phi(x - ct)$ untuk sembarang data awal $\phi$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $u_t + c u_x = 0$; pergeseran ke kanan jika $c > 0$ dan ke kiri jika $c \lt 0$; pelestarian bentuk dan tinggi profil (tanpa dispersi maupun difusi); pergeseran sejauh $ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan adveksi $c$ (satuan m/s) menyatakan laju perpindahan nilai $u$ tanpa perubahan bentuk profil sepanjang sumbu $x$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = 0$ pada $x \in \mathbb{R}, t > 0$ dengan $u(x, 0) = \phi(x)$: $u(x, t) = \phi(x - ct)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pulsa Gaussian $\phi(x) = e^{-(x-1)^2}$ yang diadveksi oleh $u_t + 4u_x = 0$ menghasilkan $u(x, t) = e^{-(x - 4t - 1)^2}$. Pada $t = 2$, puncak yang semula di $x=1$ berpindah ke $x = 1 + 4(2) = 9$ dengan tinggi tetap $1$. Latihan: Tentukan posisi puncak pada $t = 3$ untuk $u_t - 2u_x = 0$ dengan $\phi(x) = \frac{1}{1+x^2}$.</p>
  <h4>Batas Cakupan</h4><p>Profil awal tak mulus (seperti pulsa kotak) hanya merupakan solusi lemah karena turunan tidak ada di titik loncatan, namun tetap berpindah secara kaku dengan kecepatan $c$.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 1C dengan masalah aliran satu arah pada kajian kasus Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menulis solusi $u_t + c u_x = 0$ sebagai $\phi(x + ct)$ sehingga gelombang bergerak ke arah yang berlawanan dari tanda $c$.</p>
  </details>
  <details>
  <summary><h3>B. Transpor pada domain semi-tak terbatas $x > 0$ (syarat batas masuk)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa tanda $c$ menentukan apakah batas $x=0$ memerlukan syarat batas atau tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun solusi piecewise $u(x, t)$ pada kuadran pertama $x > 0, t > 0$ untuk $c > 0$ (batas masuk) dan $c \lt 0$ (batas keluar).</p>
  <h4>Poin bahasan</h4><p>Pemisahan kuadran pertama oleh garis karakteristik batas $x = ct$; wilayah pengaruh IC ($x > ct$) vs pengaruh BC ($x \lt ct$); mengapa untuk $c \lt 0$ syarat di $x=0$ tidak boleh diberikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas masuk (inflow boundary) adalah batas tempat kurva karakteristik bergerak MASUK ke dalam domain $\Omega$ seiring bertambahnya waktu $t$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = 0$ ($c > 0$) pada $x > 0, t > 0$, $u(x,0)=\phi(x)$, $u(0,t)=g(t)$: $u(x,t) = \begin{cases} \phi(x - ct), & x > ct, \\ g(t - x/c), & x \lt ct. \end{cases}$</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa lurus $x > 0$ dialiri fluida $c = 2\text{ m/s}$ dengan konsentrasi awal $\phi(x)=0$ dan masukan di $x=0$ berupa $g(t) = 5\sin(t)$ ($t > 0$). Pada $t = 3\text{ s}$, untuk $x > 6\text{ m}$ cairan masih bersih ($u=0$), sedangkan di $x = 2\text{ m}$ ($x \lt 6$) nilainya adalah $g(3 - 2/2) = 5\sin(2) \approx 4{,}55$. Latihan: Jelaskan mengapa pada $u_t - 2u_x = 0$ ($x > 0, t > 0$), memberikan $u(0,t)=g(t)$ secara sembarang merusak keberadaan solusi.</p>
  <h4>Batas Cakupan</h4><p>Kontinuitas solusi di sepanjang garis $x = ct$ menuntut syarat kompatibilitas sudut $\phi(0) = g(0)$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan landasan syarat batas aliran masuk pada Buku 32 Bab 18C [S3].</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus $g(t - x/c)$ menjadi $g(x - ct)$ sehingga argumen fungsi waktu $g$ bernilai negatif atau salah satuan.</p>
  </details>
  <details>
  <summary><h3>C. Transpor dengan kecepatan bergantung posisi $c(x)$</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana percepatan atau perlambatan aliran $c(x)$ mengubah lebar dan tinggi profil solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $u_t + c(x)u_x = 0$ dan bentuk konservatif $u_t + (c(x)u)_x = 0$ dengan mengintegralkan $\frac{dx}{dt} = c(x)$.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian karakteristik terpisah $\int dx/c(x) = t + K$; perbedaan solusi $u_t + c(x)u_x = 0$ (tinggi tetap, lebar berubah) vs $u_t + (c(x)u)_x = 0$ (tinggi ikut berubah agar massa kekal).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada aliran tak seragam, bentuk non-konservatif $u_t + c(x)u_x = 0$ mengawetkan nilai $u$ di sepanjang lintasan, sedangkan bentuk konservatif $u_t + (c(x)u)_x = 0$ mengawetkan integral $\int u\,dx$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + a x u_x = 0$ ($a > 0$): karakteristik $x = x_0 e^{at}$, solusi $u(x, t) = \phi(x e^{-at})$. Untuk $u_t + (a x u)_x = 0$: $u(x, t) = e^{-at}\phi(x e^{-at})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_t + 2x u_x = 0$ dengan $\phi(x) = e^{-x^2}$, diperoleh $u(x,t) = e^{-x^2 e^{-4t}}$. Pada $t = 0{,}5$, profil melebar sebesar faktor $e^{1} \approx 2{,}72$ dengan tinggi tetap $1$. Pada bentuk konservatif $u_t + (2x u)_x = 0$, tingginya turun menjadi $e^{-1} \approx 0{,}368$ sehingga luas total tetap konstan. Latihan: Selesaikan $u_t + \frac{1}{1+x^2} u_x = 0$ dengan $\phi(x) = x$.</p>
  <h4>Batas Cakupan</h4><p>Jika $c(x)$ bernilai nol di suatu titik (titik stagnasi), karakteristik tidak dapat melewati titik tersebut dalam waktu berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyambung model kekekalan Buku 32 Bab 9A ke analisis karakteristik umum pada Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $c(x)$ ke dalam rumus $\phi(x - c(x)t)$ yang sebenarnya hanya berlaku untuk $c$ konstan.</p>
  </details>
  <details>
  <summary><h3>D. Transpor tak homogen dengan fungsi sumber $g(x, t)$</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan injeksi zat atau pemanasan kontinu sepanjang perjalanan gelombang transpor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan $u_t + c u_x = g(x, t)$ dengan mengintegralkan sumber $g$ sepanjang garis karakteristik mundur dari $(x, t)$ ke $t=0$.</p>
  <h4>Poin bahasan</h4><p>Parametrisasi garis karakteristik $x(\tau) = x - c(t - \tau)$; integrasi dari $\tau = 0$ sampai $\tau = t$; tafsiran akumulasi sumber yang dialami partikel fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>Formula integral sepanjang karakteristik untuk transpor tak homogen disebut analog rumus Duhamel orde satu [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = g(x, t)$ dengan $u(x, 0) = \phi(x)$: $u(x, t) = \phi(x - ct) + \int_0^t g(x - c(t - \tau), \tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_t + 2u_x = 3x$, $u(x, 0) = 0$: integralkan $g(x - 2(t-\tau), \tau) = 3x - 6t + 6\tau$ dari $\tau=0$ ke $t$, menghasilkan $u(x, t) = 3xt - 3t^2$. Cek: $u_t = 3x - 6t$, $2u_x = 6t$, jumlahnya $3x$, dan $u(x,0)=0$. Latihan: Selesaikan $u_t - u_x = e^t$ dengan $u(x,0)=\sin x$.</p>
  <h4>Batas Cakupan</h4><p>Integral dilakukan terhadap waktu semu $\tau$ dengan menjaga label karakteristik $x_0 = x - ct$ tetap konstan.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 1D dan menjadi langkah rutin saat menyelesaikan sistem karakteristik Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $g(x, \tau)$ terhadap $\tau$ dengan menjaga $x$ tetap (bukan $x - c(t-\tau)$), sehingga melupakan bahwa partikel berpindah tempat selama menerima sumber.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung sifat kekekalan massa dan energi transpor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa persamaan transpor murni mempertahankan luas dan norma $L^2$ data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan $\frac{d}{dt}\int_{-\infty}^\infty u(x,t)\,dx = 0$ dan $\frac{d}{dt}\int_{-\infty}^\infty u(x,t)^2\,dx = 0$ untuk $u_t + c u_x = 0$ yang meluruh di tak hingga.</p>
  <h4>Poin bahasan</h4><p>Penerapan substitusi $s = x - ct$; pembuktian diferensiasi langsung di bawah tanda integral; implikasi ketunggalan dan kestabilan $L^2$ (masalah transpor well-posed).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma kuadrat terintegrasi (energi) solusi adalah $\|u(\cdot, t)\|_{L^2} = \left(\int_{-\infty}^\infty u(x,t)^2\,dx\right)^{1/2}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{d}{dt}\int_{-\infty}^\infty u^2\,dx = \int_{-\infty}^\infty 2u(-cu_x)\,dx = -c\left[u^2\right]_{-\infty}^\infty = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pulsa awal memiliki luas $\int \phi(x)\,dx = 4$ dan energi $\int \phi(x)^2\,dx = 12$, maka pada $t = 100$ nilai luas dan energinya tetap persis $4$ dan $12$. Selisih dua solusi $w = u_1 - u_2$ juga memenuhi $\|w(\cdot, t)\|_{L^2} = \|w(\cdot, 0)\|_{L^2}$. Latihan: Buktikan bahwa pada $u_t + c u_x + r u = 0$ ($r > 0$), energi $L^2$ meluruh sebagai $e^{-2rt}$.</p>
  <h4>Batas Cakupan</h4><p>Pada domain terbatas $[0, L]$, energi dapat berubah akibat fluks masuk dan keluar melalui kedua ujung batas.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat kestabilan Hadamard dari Buku 32 Bab 19 dengan persamaan transpor [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hukum kekekalan energi yang sama tetap berlaku bila kecepatan $c(x)$ bergantung posisi tanpa meninjau faktor konservatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kurva karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan diri pada geometri kurva karakteristik di bidang $(x, y)$: cara menurunkannya, menggambar peta familinya, serta mengenali amplop dan perpotongan.</p>
  <details>
  <summary><h3>A. Menurunkan persamaan karakteristik dari medan vektor $(a, b)$</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan koefisien $a u_x + b u_y = c$ menjadi PDB kurva lintasan di bidang dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun dan menyelesaikan sistem $\frac{dx}{ds} = a, \frac{dy}{ds} = b$ (atau $\frac{dy}{dx} = \frac{b}{a}$) untuk memperoleh keluarga kurva karakteristik.</p>
  <h4>Poin bahasan</h4><p>Bentuk parametrik $(x(s), y(s))$ vs bentuk implisit $\xi(x, y) = C$; keunggulan bentuk parametrik ketika $a$ atau $b$ bernilai nol; pengenalan konstanta integrasi sebagai label kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva karakteristik (proyeksi dasar) adalah bayangan kurva integral $(x(s), y(s), u(s))$ pada bidang peubah bebas $(x, y)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a(x,y)u_x + b(x,y)u_y = c(x,y,u)$: $\frac{dx}{ds} = a$, $\frac{dy}{ds} = b$, setara dengan $\frac{dy}{dx} = \frac{b}{a}$ bila $a \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $x u_x + y u_y = 0$, diperoleh $\frac{dy}{dx} = \frac{y}{x} \implies \ln|y| = \ln|x| + C_1 \implies y/x = C$ (berkas garis lurus memancar dari titik asal). Latihan: Cari persamaan keluarga kurva karakteristik untuk $y u_x - x u_y = 0$ dan kenali bentuk geometrisnya.</p>
  <h4>Batas Cakupan</h4><p>Pada titik singular tempat $a = b = 0$ serentak (seperti $(0,0)$ di atas), arah karakteristik tidak terdefinisi.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 1A ke proses integrasi sepanjang karakteristik pada Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan $a(x, y)$ dan membuang garis $a(x, y) = 0$ yang sering kali justru merupakan kurva karakteristik khusus.</p>
  </details>
  <details>
  <summary><h3>B. Menggambar keluarga karakteristik untuk berbagai koefisien</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi visual melalui empat pola klasik: sejajar, eksponensial, lingkaran, dan hiperbola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat sketsa peta arah dan keluarga kurva karakteristik beserta panah arah pertambahan parameter $s$.</p>
  <h4>Poin bahasan</h4><p>Pola garis sejajar (koefisien tetap); pola sinar radial ($x u_x + y u_y$); pola lingkaran konsentris ($-y u_x + x u_y$); pola hiperbola ($x u_x - y u_y$).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta karakteristik (characteristic diagram) adalah bidang $(x, y)$ atau $(x, t)$ yang diisi sejumlah kurva perwakilan berlabel nilai konstanta $C$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah panah mengikuti tanda vektor $(a(x,y), b(x,y))$ pada tiap kuadran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $-y u_x + x u_y = 0$, $\frac{dx}{ds}=-y, \frac{dy}{ds}=x$ memberi $x^2 + y^2 = r_0^2$ (lingkaran berpusat di asal). Di titik $(1, 0)$, vektor arah adalah $(0, 1)$, sehingga arah panah berlawanan arah jarum jam. Latihan: Gambarkan keluarga kurva dan arah panah untuk $u_t + x u_x = 0$ pada bidang $(x, t)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan kuasilinier, peta karakteristik tidak dapat digambar sebelum nilai $u$ di sepanjang kurva awal diketahui (lihat Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bantu visual utama untuk menganalisis daerah pengaruh Bab 9 dan perpotongan Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis karakteristik tanpa menandai arah pertambahan $t$ atau $s$, sehingga batas masuk dan keluar menjadi ambigu.</p>
  </details>
  <details>
  <summary><h3>C. Menemukan fungsi invarian $\xi(x, y) = C$ (integral pertama)</h3></summary>
  <p><strong>Catatan:</strong> Mencari kombinasi $(x, y)$ yang bernilai konstan di sepanjang setiap kurva karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan integral pertama $\xi(x, y) = C$ dan memverifikasi bahwa $a\xi_x + b\xi_y = 0$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan pemisahan peubah atau faktor pengintegralan pada $\frac{dy}{dx} = \frac{b}{a}$; pengujian cepat $a\xi_x + b\xi_y \equiv 0$; kebebasan mengganti $\xi$ dengan fungsi monoton $h(\xi)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $\xi(x, y)$ tak konstan disebut integral pertama (invarian karakteristik) jika $\nabla\xi \cdot (a, b) = a\xi_x + b\xi_y = 0$ di seluruh domain [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari solusi implisit $\xi(x, y) = C$ hasil PDB karakteristik, verifikasi dengan menghitung $a\xi_x + b\xi_y = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $u_x + 2x u_y = 0$, $\frac{dy}{dx} = 2x \implies y - x^2 = C$, sehingga $\xi(x, y) = y - x^2$. Uji: $1(-2x) + 2x(1) = 0$. Maka solusi umumnya $u(x, y) = f(y - x^2)$. Latihan: Cari integral pertama $\xi(x, y)$ untuk $u_x + e^x u_y = 0$ dan verifikasi hasilnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua sistem PDB non-elementer memiliki integral pertama dalam bentuk fungsi dasar tertutup.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 3A langsung ke penurunan solusi umum Bab 4 dan Bab 8 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memilih fungsi invarian yang salah tanda sehingga $a\xi_x + b\xi_y = 2a\xi_x \neq 0$.</p>
  </details>
  <details>
  <summary><h3>D. Meninjau karakteristik pada masalah kuasilinier</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kemiringan karakteristik ikut berubah mengikuti tinggi solusi $u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa karakteristik persamaan kuasilinier $u_t + c(u)u_x = 0$ berupa garis lurus tetapi dengan kemiringan berbeda-beda.</p>
  <h4>Poin bahasan</h4><p>Di sepanjang karakteristik $u$ tetap konstan; konsekuensi $c(u)$ juga konstan pada garis tersebut; persamaan garis $x = x_0 + c(\phi(x_0))t$; kemungkinan dua garis berlainan kemiringan saling berpotongan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan konservasi skalar kuasilinier $u_t + c(u)u_x = 0$ memiliki kecepatan karakteristik yang bergantung langsung pada amplitudo $u$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\frac{du}{dt} = 0$, nilai $u(x(t), t) = \phi(x_0)$ tetap. Maka $\frac{dx}{dt} = c(\phi(x_0))$ konstan, memberi garis lurus $x = x_0 + c(\phi(x_0))t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan Burgers inviskid $u_t + u u_x = 0$, titik awal dengan $u=2$ bergerak ke kanan dengan kemiringan $dx/dt = 2$ (garis landai di bidang $x$-$t$), sedangkan titik dengan $u=0$ diam vertikal ($dx/dt = 0$). Jika $u=2$ berada di sebelah kiri $u=0$, kedua garis pasti bertabrakan. Latihan: Tentukan posisi perpotongan garis dari $x_0 = 0$ ($\phi=2$) dan $x_0 = 4$ ($\phi=0$).</p>
  <h4>Batas Cakupan</h4><p>Pada titik tabrakan karakteristik, solusi klasik pecah dan membutuhkan teori gelombang kejut (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan geometri kurva Bab 3 dengan bab utama kuasilinier Bab 7 dan tabrakan Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira garis karakteristik persamaan kuasilinier $u_t + u u_x = 0$ berbentuk melengkung, padahal garisnya tetap lurus namun tidak sejajar.</p>
  </details>
  <details>
  <summary><h3>E. Mengenal karakteristik sebagai jalur perambatan loncatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa diskontinuitas pada data awal hanya dapat berpindah mengikuti kurva karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi posisi loncatan atau patahan kemiringan solusi pada waktu $t > 0$ dengan melacak karakteristik dari titik diskontinuitas awal.</p>
  <h4>Poin bahasan</h4><p>Penerusan titik loncatan $\phi$ sepanjang kurva $\xi(x, y) = \xi(x_d, 0)$; mengapa solusi tetap mulus di luar kurva tersebut jika data awalnya mulus di sana; kaitan dengan sifat hiperbolik.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik diskontinuitas data awal $x_d$ memancarkan kurva karakteristik pembawa singularitas yang membagi bidang $(x, t)$ menjadi daerah mulus terpisah [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c(x)u_x = 0$, lokasi loncatan $x_d(t)$ memenuhi $\frac{dx_d}{dt} = c(x_d)$ dengan $x_d(0) = x_d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data awal $\phi(x) = H(x - 1)$ (loncatan di $x=1$) dimasukkan ke $u_t + 5u_x = 0$, loncatan tersebut selalu berada tepat di sepanjang garis karakteristik $x = 1 + 5t$. Latihan: Lacak posisi patahan kemiringan untuk $u_t + x u_x = 0$ bila data awal memiliki patahan di $x = 2$.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan gelombang kejut (nonlinier) yang dapat muncul dari data mulus, loncatan pada PDP linier hanya muncul bila data awalnya sudah tak mulus.</p>
  <h4>Keterkaitan</h4><p>Menyambung sifat pelestarian sudut Buku 32 Bab 11A dengan daerah pengaruh pada Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira loncatan awal pada persamaan transpor akan cepat menghilang seperti pada persamaan panas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menyelesaikan sepanjang karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan langkah aljabar penuh menyelesaikan PDB orde satu sepanjang setiap lintasan karakteristik dan mengembalikan hasilnya ke koordinat asli $(x, y)$.</p>
  <details>
  <summary><h3>A. Mengubah PDP menjadi PDB di sepanjang parameter $s$</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan rantai $\frac{du}{ds} = u_x \frac{dx}{ds} + u_y \frac{dy}{ds}$ untuk mereduksi PDP menjadi PDB biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan sistem persamaan karakteristik tiga persamaan $\frac{dx}{ds}=a, \frac{dy}{ds}=b, \frac{du}{ds}=c$ dan mengintegralkannya terhadap $s$.</p>
  <h4>Poin bahasan</h4><p>Pemilihan parameter $s$ (sering diambil $s=t$ bila koefisien $u_t$ bernilai $1$); penentuan syarat awal pada $s=0$ sebagai fungsi label $\tau$; pemisahan konstanta integrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem Lagrange-Charpit untuk PDP linier/kuasilinier terdiri atas tiga PDB biasa simultan untuk $(x(s), y(s), u(s))$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{dx}{ds} = a(x,y,u)$, $\frac{dy}{ds} = b(x,y,u)$, $\frac{du}{ds} = c(x,y,u)$ dengan data awal $(x(0), y(0), u(0)) = (x_0(\tau), y_0(\tau), \phi(\tau))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $u_t + 2u_x = -u$ dengan $u(x,0)=\phi(x)$, ambil $s=t$ dan label $\tau = x_0$: $\frac{dt}{ds}=1 \implies t=s$; $\frac{dx}{ds}=2 \implies x = \tau + 2s$; $\frac{du}{ds}=-u \implies u = \phi(\tau)e^{-s}$. Latihan: Tuliskan sistem tiga PDB lengkap beserta syarat awalnya untuk $u_x + y u_y = u + 1$ dengan $u(0, y) = y^2$.</p>
  <h4>Batas Cakupan</h4><p>Tahap membalik $(s, \tau) \mapsto (x, y)$ dikerjakan terpisah pada Subbab 4C.</p>
  <h4>Keterkaitan</h4><p>Menyambung Subbab 3A langsung ke prosedur solusi lengkap pada Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai satu konstanta tetap $C$ alih-alih fungsi label $\tau$ saat mengintegralkan $\frac{du}{ds} = c$.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan PDB berkoefisien tak homogen sepanjang lintasan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus $c(x, y, u) = p(x, y) u + q(x, y)$ atau nonlinier $c(u) = u^2$ di sepanjang kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan PDB sepanjang karakteristik untuk kelas linier tak homogen dan semilinier.</p>
  <h4>Poin bahasan</h4><p>Penerapan faktor pengintegralan pada $\frac{du}{ds} - p(s)u = q(s)$; integrasi terpisah untuk persamaan semilinier seperti $\frac{du}{ds} = u^2$; penemuan waktu ledakan (blow-up) berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Ledakan solusi (finite-time blow-up) terjadi saat solusi PDB sepanjang karakteristik menuju tak hingga pada suatu $s = s^* \lt \infty$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\frac{du}{ds} = u^2$ dengan $u(0) = u_0$: $u(s) = \frac{u_0}{1 - u_0 s}$, yang meledak pada $s^* = 1/u_0$ jika $u_0 > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada PDP semilinier $u_t + 3u_x = u^2$ dengan $u(x,0) = \frac{1}{1+x^2}$: diperoleh $x = \tau + 3t$ dan $u = \frac{u_0}{1 - u_0 t} = \frac{1}{1 + (x-3t)^2 - t}$. Penyebut menyentuh nol pertama kali di $t = 1$ (pada $x = 3$). Latihan: Selesaikan $u_t + u_x = -u^2$ dengan $u(x,0) = 1$ dan cek mengapa tidak terjadi blow-up untuk $t > 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan blow-up hanya mencakup kasus semilinier eksplisit yang mudah diintegralkan.</p>
  <h4>Keterkaitan</h4><p>Menyambung contoh Subbab 4A dan memperkaya variasi latihan Bab 14 dan Bab 15 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua PDP semilinier dengan koefisien konstan memiliki solusi global untuk seluruh $t > 0$.</p>
  </details>
  <details>
  <summary><h3>C. Membalik transformasi koordinat $(s, \tau) \mapsto (x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tahap akhir metode karakteristik: menghilangkan parameter $s$ dan $\tau$ dari ekspresi $u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginversikan pemetaan $(s, \tau) \mapsto (x, y)$ secara eksplisit dan memeriksa syarat Jacobian $J = x_s y_\tau - x_\tau y_s \neq 0$.</p>
  <h4>Poin bahasan</h4><p>Substitusi balik aljabar untuk $s(x, y)$ dan $\tau(x, y)$; peran uji Jacobian tak nol (teorema fungsi invers) pada $s = 0$; pemetaan kembali ke ekspresi $u(x, y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinan Jacobian pemetaan karakteristik adalah $J(s, \tau) = \det\begin{pmatrix} x_s & x_\tau \\ y_s & y_\tau \end{pmatrix}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $J(0, \tau) = a(x_0, y_0)y_0'(\tau) - b(x_0, y_0)x_0'(\tau) \neq 0$, pemetaan lokal dapat dibalik di sekitar kurva awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_x + 2u_y = u$ dengan $u(x, 0) = \sin x$: $x = \tau + s$, $y = 2s$, $u = (\sin\tau)e^s$. Balikkan: $s = y/2$ dan $\tau = x - y/2$. Maka $u(x, y) = e^{y/2}\sin(x - y/2)$. Cek Jacobian: $J = (1)(0) - (1)(2) = -2 \neq 0$. Latihan: Balikkan pemetaan $x = \tau e^s, y = s$ untuk mendapatkan $s(x,y)$ dan $\tau(x,y)$.</p>
  <h4>Batas Cakupan</h4><p>Untuk persamaan kuasilinier, $\tau$ sering hanya dapat dinyatakan secara implisit dalam $x, y, u$, sehingga solusi ditulis dalam bentuk implisit.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jembatan langsung ke syarat non-karakteristik kurva awal pada Bab 5 [S3].</p>
  <h4>Kesalahan umum</h4><p>Membiarkan huruf parameter $s$ atau $\tau$ tersisa di dalam rumus akhir $u(x, y)$.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan menggunakan perubahan koordinat $(\xi, \eta)$</h3></summary>
  <p><strong>Catatan:</strong> Alternatif praktis selain parameter $(s, \tau)$ ketika integral pertama $\xi(x, y)$ sudah ditemukan lebih dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah PDP linier orde satu $a u_x + b u_y = c$ menjadi satu PDB tunggal dalam $\eta$ dengan memakai koordinat karakteristik $(\xi, \eta)$.</p>
  <h4>Poin bahasan</h4><p>Memilih $\xi(x, y)$ sebagai integral pertama ($a\xi_x + b\xi_y = 0$) dan $\eta(x, y)$ bebas linier (misalnya $\eta = x$ atau $y$); reduksi menjadi $(a\eta_x + b\eta_y)u_\eta = c$; integrasi terhadap $\eta$ dengan konstanta $f(\xi)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan koordinat $(\xi, \eta)$ sah bila Jacobian $\xi_x\eta_y - \xi_y\eta_x \neq 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rantai memberi $a u_x + b u_y = (a\xi_x+b\xi_y)u_\xi + (a\eta_x+b\eta_y)u_\eta = (a\eta_x+b\eta_y)u_\eta = c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_x + 2x u_y = 2x u$, pilih $\xi = y - x^2$ dan $\eta = x$. Diperoleh $u_\eta = 2\eta u \implies u = f(\xi)e^{\eta^2} = f(y - x^2)e^{x^2}$. Latihan: Selesaikan $x u_x + u_y = u$ dengan memilih $\xi = y - \ln x$ dan $\eta = x$ untuk $x > 0$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan $(\xi, \eta)$ kurang efektif untuk kuasilinier karena integral pertama bergantung pada $u$ sendiri.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan integral pertama Subbab 3C dengan solusi umum pada Bab 8 [S3].</p>
  <h4>Kesalahan umum</h4><p>Memilih $\eta$ yang merupakan fungsi dari $\xi$ saja (misalnya $\eta = 2\xi$) sehingga Jacobian bernilai nol.</p>
  </details>
  <details>
  <summary><h3>E. Mengenal bentuk kanonik invarian untuk persamaan homogen</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa nilai $u$ sama dengan konstanta pada setiap karakteristik saat $c = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis solusi umum secara langsung dalam bentuk $u = f(\xi(x, y))$ untuk setiap persamaan homogen $a u_x + b u_y = 0$.</p>
  <h4>Poin bahasan</h4><p>Identifikasi cepat $c \equiv 0$; pembacaan langsung $\xi$ dari $\frac{dy}{dx} = b/a$; penentuan bentuk eksplisit $f$ dari data awal $u(x_0(\tau), y_0(\tau)) = \phi(\tau)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum PDP orde satu linier homogen berbentuk $u(x, y) = f(\xi(x, y))$ dengan $f$ fungsi $C^1$ sembarang [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u = f(\xi(x,y))$ dengan data $u(x, 0) = \phi(x)$, selesaikan $w = \xi(x, 0)$ untuk memperoleh $x = h(w)$, lalu $f(w) = \phi(h(w))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_x + 3x^2 u_y = 0$, $\xi = y - x^3$, sehingga $u(x, y) = f(y - x^3)$. Jika $u(x, 0) = x^2$, maka $f(-x^3) = x^2 \implies f(w) = (-w)^{2/3} = w^{2/3}$, sehingga $u(x, y) = (y - x^3)^{2/3}$. Latihan: Tentukan $f$ bila $u(x, 0) = \cos(x)$ pada $u_x + 2x u_y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Jika data awal melibatkan akar genap atau fungsi tak bijektif (misalnya $w = x^2$), domain solusi harus dibatasi pada cabang monoton.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh materi Bab 4 dengan masalah syarat awal pada kurva umum di Bab 5 [S3].</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti $x$ dalam $\phi(x)$ dengan $\xi$ tanpa menginversikan relasi $w = \xi(x, 0)$ terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Syarat awal pada kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah masalah Cauchy orde satu ketika data awal tidak diberikan pada garis sederhana $t=0$, melainkan pada kurva sembarang $\Gamma$ di bidang $(x, y)$.</p>
  <details>
  <summary><h3>A. Menyatakan kurva awal $\Gamma$ dalam bentuk parametrik</h3></summary>
  <p><strong>Catatan:</strong> Mengubah garis miring, parabola, atau lingkaran data awal menjadi pasangan $(x_0(\tau), y_0(\tau), \phi(\tau))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memparametrisasi kurva awal $\Gamma$ secara mulus dan menetapkan data awal $(x(0), y(0), u(0))$ untuk sistem karakteristik.</p>
  <h4>Poin bahasan</h4><p>Parametrisasi garis $y = mx + b$ menjadi $(\tau, m\tau+b)$; parametrisasi lingkaran $(R\cos\tau, R\sin\tau)$; penulisan nilai $u$ di atas kurva sebagai fungsi $\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva data awal ruang adalah kurva tiga dimensi $\Gamma_3(\tau) = (x_0(\tau), y_0(\tau), \phi(\tau))$ yang wajib dilalui permukaan solusi [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk data $u = g(x, y)$ di sepanjang $y = h(x)$: pilih $\tau = x$, sehingga $x_0(\tau) = \tau$, $y_0(\tau) = h(\tau)$, dan $\phi(\tau) = g(\tau, h(\tau))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika diberikan $u(x, x^2) = 3x + 1$, maka parametrisasinya adalah $x_0(\tau)=\tau$, $y_0(\tau)=\tau^2$, dan $\phi(\tau)=3\tau+1$. Untuk lingkaran satuan $x^2+y^2=1$ dengan $u=x$, gunakan $(\cos\tau, \sin\tau, \cos\tau)$. Latihan: Parametrisasikan data $u(2y, y) = e^y$ menggunakan parameter $\tau = y$.</p>
  <h4>Batas Cakupan</h4><p>Parametrisasi wajib reguler, artinya $(x_0'(\tau), y_0'(\tau)) \neq (0, 0)$ di sepanjang kurva.</p>
  <h4>Keterkaitan</h4><p>Menyambung sistem parameter $(s, \tau)$ dari Subbab 4A ke uji transversalitas Subbab 5B [S3].</p>
  <h4>Kesalahan umum</h4><p>Memakai variabel yang sama $x$ sebagai parameter kurva sekaligus peubah ruang yang berubah terhadap $s$, sehingga aljabar menjadi rancu.</p>
  </details>
  <details>
  <summary><h3>B. Syarat transversalitas (kurva awal non-karakteristik)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kapan setiap titik kurva awal $\Gamma$ memotong kurva karakteristik secara melintang sehingga solusi unik terjamin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa determinan transversalitas $J(0, \tau) = a y_0' - b x_0' \neq 0$ sebelum menyelesaikan masalah Cauchy.</p>
  <h4>Poin bahasan</h4><p>Arti geometris determinan silang $a y_0' - b x_0'$; arti fisis jika $J(0, \tau) = 0$ (kurva $\Gamma$ menyinggung karakteristik); jaminan keberadaan dan ketunggalan lokal oleh teorema fungsi invers.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva $\Gamma$ disebut transversal (non-karakteristik) di titik $\tau$ bila vektor arah karakteristik $(a, b)$ tidak sejajar dengan vektor singgung kurva $(x_0', y_0')$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>$J(0, \tau) = \det\begin{pmatrix} a(x_0, y_0, \phi) & x_0'(\tau) \\ b(x_0, y_0, \phi) & y_0'(\tau) \end{pmatrix} = a y_0' - b x_0' \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_x + 2u_y = 0$, vektor karakteristik adalah $(1, 2)$. Untuk kurva awal $y = x$, $(x_0', y_0') = (1, 1)$, memberi $J = 1(1) - 2(1) = -1 \neq 0$ (transversal, solusi unik). Untuk kurva $y = 2x$, $(x_0', y_0')=(1,2)$, memberi $J = 1(2)-2(1) = 0$ (karakteristik!). Latihan: Uji apakah garis $y = x^2$ bersifat transversal terhadap $u_x + 2u_y = 0$ di titik $(1, 1)$.</p>
  <h4>Batas Cakupan</h4><p>Jika $J(0, \tau) = 0$ hanya di satu titik terisolasi (titik singgung), ketunggalan gagal hanya di sekitar titik tersebut.</p>
  <h4>Keterkaitan</h4><p>Menyambung konsep garis non-karakteristik dari Buku 32 Bab 6B ke pembuktian eksplisit orde satu [S3].</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari solusi tanpa menguji apakah kurva data berimpit dengan salah satu karakteristik.</p>
  </details>
  <details>
  <summary><h3>C. Kasus gagal: kurva awal adalah kurva karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Membedah dua hasil ekstrem bila $\Gamma$ ternyata adalah karakteristik: tidak ada solusi atau tak hingga banyaknya solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kasus karakteristik tak konsisten (0 solusi) dari kasus karakteristik konsisten ($\infty$ solusi) dengan menguji $\frac{d\phi}{d\tau}$ terhadap $c$.</p>
  <h4>Poin bahasan</h4><p>Bila $a y_0' - b x_0' = 0$, periksa apakah data $\phi(\tau)$ cocok dengan PDB $du/ds = c$ sepanjang $\Gamma$; ilustrasi geometris permukaan solusi yang tidak dapat dipasang pada data bertentangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Cauchy karakteristik adalah masalah di mana seluruh kurva $\Gamma$ merupakan salah satu kurva karakteristik dari PDP [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_x + 2u_y = 0$ dengan data pada $y = 2x$: jika $\phi(\tau) = K$ (konstan), ada tak hingga solusi $u = K + f(y-2x)$ dengan $f(0)=0$; jika $\phi(\tau)$ tidak konstan, tidak ada solusi sama sekali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $u_x + u_y = 1$ dengan data pada garis $y = x$ ($x_0=\tau, y_0=\tau$): karakteristik memenuhi $x'=1, y'=1, u'=1$. Jika data $\phi(\tau) = \tau + 5$, maka $\phi'(\tau) = 1$ cocok, sehingga ada tak hingga solusi $u = x + 5 + f(y-x)$ dengan $f(0)=0$. Jika data $\phi(\tau) = \tau^2$, maka $\phi'(\tau)=2\tau \neq 1$, sehingga tidak ada solusi. Latihan: Selidiki apakah $u_x - u_y = 0$ dengan $u(x, -x) = x$ memiliki solusi.</p>
  <h4>Batas Cakupan</h4><p>Pada kasus tak hingga solusi, pemilihan fungsi bebas $f$ memerlukan informasi tambahan di luar kurva karakteristik tersebut.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 5B dan memberikan contoh tandingan kuat untuk audit kesalahan Bab 13 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 'tidak ada solusi' secara otomatis setiap kali $J(0, \tau) = 0$, tanpa memeriksa kemungkinan konsistensi yang justru menghasilkan tak hingga solusi.</p>
  </details>
  <details>
  <summary><h3>D. Menyelesaikan contoh lengkap dengan kurva miring dan parabola</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan seluruh alur dari parametrisasi hingga verifikasi pada dua bentuk kurva awal tak standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah Cauchy orde satu dengan data awal pada garis $y = x$ dan parabola $y = x^2$.</p>
  <h4>Poin bahasan</h4><p>Uji transversalitas; integrasi $(x, y, u)$ terhadap $s$; eliminasi aljabar $(s, \tau)$ (termasuk memperhatikan cabang akar); verifikasi balik substitusi PDP dan data di kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi akhir harus memenuhi $u(x_0(\tau), y_0(\tau)) = \phi(\tau)$ secara identik di seluruh rentang $\tau$ yang valid [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: parametrisasi $\to$ cek $J(0,\tau) \neq 0$ $\to$ selesaikan $(x,y,u)$ $\to$ inversikan $(s,\tau)$ $\to$ substitusi balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selesaikan $u_x + 2u_y = u$ dengan $u(x, x) = x$. Parametrisasi: $x_0=\tau, y_0=\tau, \phi=\tau$. Uji $J = 1(1)-2(1)=-1\neq 0$. Diperoleh $x=\tau+s, y=\tau+2s, u=\tau e^s$. Balikkan: $s = y - x$ dan $\tau = 2x - y$. Maka $u(x, y) = (2x - y)e^{y - x}$. Cek: di $y=x$, $u = x e^0 = x$; dan $u_x + 2u_y = (2-(2x-y))e^{y-x} + 2(-1+(2x-y))e^{y-x} = (2x-y)e^{y-x} = u$. Latihan: Selesaikan $u_x + u_y = 0$ dengan $u(x, x^2) = x$ pada daerah yang dilalui karakteristik dari $x \ge 1/2$.</p>
  <h4>Batas Cakupan</h4><p>Pada kurva parabola, beberapa karakteristik dapat memotong kurva di dua titik berbeda sehingga domain ketunggalan harus dibatasi agar cabang solusi tunggal.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh materi Bab 5 dan menyiapkan teknik eliminasi parameter untuk Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa satu garis lurus karakteristik dapat memotong parabola $y=x^2$ dua kali, sehingga jika data awal berbeda di kedua titik potong maka terjadi kontradiksi.</p>
  </details>
  <details>
  <summary><h3>E. Menentukan domain keberlakuan solusi dari kurva awal terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan daerah tempat solusi benar-benar ditentukan secara unik jika kurva awal hanya terdefinisi pada segmen $[\tau_1, \tau_2]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar pita domain solusi $\Omega_S$ yang disapu oleh karakteristik yang berpangkal pada segmen kurva awal terbatas.</p>
  <h4>Poin bahasan</h4><p>Batas samping pita dari dua karakteristik ujung $\tau_1$ dan $\tau_2$; mengapa di luar pita nilai $u$ tidak ditentukan oleh data segmen tersebut; ilustrasi visual.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain penentuan (domain of determinacy) dari segmen data awal $\Gamma_0$ adalah gabungan seluruh kurva karakteristik yang melintasi $\Gamma_0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = 0$ dengan data hanya di $[a, b]$ pada $t=0$, domain penentuannya adalah pita miring $a + ct \le x \le b + ct$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data awal $u(x, 0) = \sin x$ hanya diberikan pada segmen $0 \le x \le \pi$ untuk $u_t + 2u_x = 0$, maka nilai $u(x, t) = \sin(x - 2t)$ hanya dijamin sah pada pita $2t \le x \le \pi + 2t$. Titik $(1, 2)$ berada di luar pita ($x=1 \lt 4=2t$) sehingga nilainya tidak ditentukan. Latihan: Tentukan apakah titik $(5, 1)$ berada di dalam domain penentuan segmen $[1, 4]$ untuk $u_t + 3u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan domain memakai pantulan syarat batas tambahan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan konsep daerah pengaruh dan ketergantungan pada Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi rumus solusi di luar pita domain penentuan tanpa memeriksa apakah karakteristik dari titik itu benar-benar mengenai segmen data awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Metode karakteristik bentuk umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas metode karakteristik dari persamaan transpor sederhana ke bentuk umum PDP orde satu linier dan semilinier dengan koefisien variabel serta suku sumber yang bergantung pada ruang, waktu, dan solusi.</p>
  <details>
  <summary><h3>A. Sistem PDB karakteristik untuk koefisien variabel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem persamaan diferensial biasa tiga peubah dari PDP $a(x,y)u_x + b(x,y)u_y = c(x,y,u)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem karakteristik $\frac{dx}{ds} = a$, $\frac{dy}{ds} = b$, $\frac{dz}{ds} = c$ dan memeriksa keberadaan solusi lokal pada kurva awal [S3].</p>
  <h4>Poin bahasan</h4><p>Parametrisasi permukaan solusi oleh $(r,s)$; pemetaan aturan rantai $\frac{du}{ds} = u_x \frac{dx}{ds} + u_y \frac{dy}{ds}$; interpretasi vektor medan karakteristik $(a, b, c)$ dalam ruang tiga dimensi $(x,y,u)$; pemisahan masalah geometri bidang alas $(x,y)$ dan evolusi tinggi $u$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter sepanjang karakteristik $s \in I \subset \mathbb{R}$; parameter kurva awal $r \in J \subset \mathbb{R}$; fungsi tinggi terangkat $z(r,s) = u(x(r,s), y(r,s))$; medan arah karakteristik $V = (a(x,y), b(x,y), c(x,y,z))$ yang menyinggung permukaan integral [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bentuk sistem $\frac{dx}{ds} = a(x,y)$, $\frac{dy}{ds} = b(x,y)$, $\frac{dz}{ds} = c(x,y,z)$ dengan syarat awal $x(r,0)=x_0(r)$, $y(r,0)=y_0(r)$, $z(r,0)=u_0(r)$. Langkah 2: Selesaikan $(x,y)$ terlebih dahulu untuk persamaan linier/semilinier. Langkah 3: Selesaikan $z(r,s)$ sepanjang $(x,y)$. Langkah 4: Inverskan $(x,y) \mapsto (r,s)$ bila determinan Jacobian $J = x_r y_s - x_s y_r \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x u_x + y u_y = 2u$ dengan $u(r,1) = r^3$: sistem $\frac{dx}{ds}=x$, $\frac{dy}{ds}=y$, $\frac{dz}{ds}=2z$ menghasilkan $x = r e^s$, $y = e^s$, $z = r^3 e^{2s}$. Inversi memberi $e^s = y$ dan $r = x/y$, sehingga $u(x,y) = (x/y)^3 y^2 = x^3 / y$ untuk $y > 0$. Latihan: selesaikan $u_x + 2x u_y = u$ dengan $u(0,y) = \sin y$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada wilayah di mana koefisien $a, b, c$ kontinu terdiferensialkan ($C^1$) dan Jacobian transformasi $(r,s) \mapsto (x,y)$ tidak bernilai nol.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi penyelesaian sepanjang garis lurus pada Bab 4 menuju kurva karakteristik lengkung; menjadi fondasi langsung persamaan kuasilinier pada Bab 7 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemeriksaan tanda atau domain $y > 0$ setelah membagi dengan peubah $y$ saat menginverskan parameter karakteristik.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Lagrange-Charpit untuk PDP semilinier</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan bentuk rasio simetris $\frac{dx}{a} = \frac{dy}{b} = \frac{dz}{c}$ untuk mempercepat penemuan integral pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan notasi rasio karakteristik Lagrange untuk menemukan dua integral pertama independen pada PDP semilinier [S2].</p>
  <h4>Poin bahasan</h4><p>Kesetaraan antara sistem berparameter $s$ dan notasi diferensial simetris; pencarian integral pertama $\Phi(x,y) = C_1$ dan $\Psi(x,y,z) = C_2$; penulisan solusi umum $\Psi = F(\Phi)$; pengaitan konstanta melalui syarat awal pada kurva $\Gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral pertama (first integral) adalah fungsi tak konstan yang nilainya tetap sepanjang setiap kurva karakteristik. Dua integral pertama $\Phi$ dan $\Psi$ disebut bebas fungsional bila gradiennya $\nabla \Phi$ dan $\nabla \Psi$ tidak saling sejajar pada domain kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\frac{dx}{a(x,y)} = \frac{dy}{b(x,y)} = \frac{dz}{c(x,y,z)}$. Pilih pasangan pecahan paling sederhana untuk memperoleh $\Phi(x,y) = C_1$. Substitusikan $C_1$ untuk mengeliminasi satu peubah dan integralkan persamaan kedua guna mendapatkan $\Psi(x,y,z) = C_2$. Terapkan data awal untuk menentukan fungsi sebarang $F$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_x + y u_y = 0$: $\frac{dx}{1} = \frac{dy}{y} = \frac{dz}{0}$ memberi $\Phi = y e^{-x} = C_1$ dan $\Psi = z = C_2$, sehingga $u(x,y) = F(y e^{-x})$. Bila $u(0,y) = y^2$, maka $F(y) = y^2$ dan $u(x,y) = y^2 e^{-2x}$. Latihan: cari solusi umum $y u_x - x u_y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Notasi rasio membutuhkan kehati-hatian ketika salah satu penyebut $a$, $b$, atau $c$ bernilai nol; angka nol berarti pembilangnya bernilai konstan sepanjang karakteristik.</p>
  <h4>Keterkaitan</h4><p>Alternatif aljabar ringkas dari sistem berparameter pada subbab sebelumnya dan digunakan kembali pada tabel persamaan ciri di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membagi secara membabi buta dengan fungsi $c$ yang dapat nol di beberapa titik tanpa menangani himpunan nol tersebut secara terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Suku sumber nonlinier dan faktor peledakan solusi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis persamaan semilinier dengan suku sumber $c(u)$ yang dapat menimbulkan ledakan waktu hingga (finite-time blow-up).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu ledakan solusi dari PDP semilinier $u_t + a u_x = u^p$ ($p > 1$) sepanjang kurva karakteristik [S3].</p>
  <h4>Poin bahasan</h4><p>Pemisahan efek adveksi linier dan reaksi nonlinier; integrasi PDB Bernoulli atau terpisah sepanjang karakteristik; penentuan masa hidup maksimum solusi $T_{\max}$; perbedaan mendasar antara ledakan amplitudo (blow-up) pada semilinier dan gelombang kejut pada kuasilinier.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu ledakan hingga (finite-time blow-up) adalah batas $T^* < \infty$ sedemikian sehingga $\lim_{t \to (T^*)^-} \sup_x |u(x,t)| = \infty$, meskipun data awal $u_0(x)$ terbatas dan mulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + a u_x = u^2$ dengan $u(x,0) = u_0(x)$: karakteristik $x = r + a t$; PDB $\frac{dz}{dt} = z^2$ memberi $z(t) = \frac{u_0(r)}{1 - t u_0(r)}$. Karena $r = x - a t$, diperoleh $u(x,t) = \frac{u_0(x-at)}{1 - t u_0(x-at)}$. Solusi meledak saat $T^* = \frac{1}{\sup_x u_0(x)}$ jika $\sup_x u_0(x) > 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $u_t + 2 u_x = u^2$ dan $u(x,0) = \frac{1}{1+x^2}$, maka nilai maksimum awal adalah $u_0(0)=1$, sehingga solusi $u(x,t) = \frac{1}{1 + (x-2t)^2 - t}$ hanya terdefinisi untuk $t < 1$ dan meledak di titik $(x,t) = (2,1)$. Latihan: hitung $T^*$ untuk $u_t - u_x = 3 u^2$ dengan $u(x,0) = 2 e^{-x^2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perluasan lemah setelah waktu ledakan $T^*$; analisis dihentikan pada batas keberadaan solusi klasik $t \in [0, T^*)$.</p>
  <h4>Keterkaitan</h4><p>Menjembatani persamaan adveksi murni Bab 2 dengan fenomena singularitas kuasilinier Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa semua solusi PDP dengan data awal mulus pasti eksis untuk seluruh $t > 0$ tanpa mengecek penyebut hasil integrasi $z(t)$.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi transversalitas dan keberadaan solusi lokal</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat determinan Jacobian tak nol sepanjang kurva data awal $\Gamma$ agar masalah Cauchy terdefinisi baik secara lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kondisi transversalitas $a(x_0,y_0) y_0'(r) - b(x_0,y_0) x_0'(r) \neq 0$ dan mengenali kasus kurva awal karakteristik [S3].</p>
  <h4>Poin bahasan</h4><p>Peran vektor tangen kurva awal $(x_0', y_0')$ terhadap vektor arah karakteristik $(a,b)$; makna geometris determinan $J(r,0)$; teorema keberadaan dan ketunggalan lokal untuk masalah Cauchy; perbedaan kasus tidak ada solusi versus tak hingga banyak solusi saat kurva awal adalah karakteristik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva awal $\Gamma: (x_0(r), y_0(r))$ disebut non-karakteristik (transversal) pada $r_0$ apabila $J(r_0,0) = a(x_0(r_0),y_0(r_0)) y_0'(r_0) - b(x_0(r_0),y_0(r_0)) x_0'(r_0) \neq 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $J(r,0) = \det \begin{pmatrix} x_0'(r) & a(x_0(r),y_0(r)) \\ y_0'(r) & b(x_0(r),y_0(r)) \end{pmatrix}$. Jika $J(r,0) \neq 0$, fungsi invers menjamin peta $(r,s) \mapsto (x,y)$ bersifat bijektif lokal di sekitar $\Gamma$. Jika $J(r,0) \equiv 0$, periksa apakah data awal memenuhi $\frac{du_0}{dr} = c(x_0,y_0,u_0)$ (selaras).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_x + 2u_y = 0$, kurva $\Gamma: y = 2x$ memiliki $(x_0',y_0')=(1,2)$ dan $(a,b)=(1,2)$, sehingga $J = 1(2) - 2(1) = 0$. Bila data awal $u(x,2x) = 5$ (konstan, selaras dengan $c=0$), ada tak hingga banyak solusi $u(x,y) = F(y-2x)$ dengan $F(0)=5$. Bila $u(x,2x)=x$ (tak selaras), tidak ada solusi. Latihan: uji $\Gamma: y=x^2$ pada $u_x + 2x u_y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjamin keberadaan dan ketunggalan lokal di sekitar $\Gamma$; keutuhan global harus diperiksa dengan memastikan karakteristik tidak berpotongan di jauh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat kurva awal Bab 5 dan menyiapkan deteksi titik singularitas pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung memaksakan rumus solusi umum ke syarat awal karakteristik tanpa memeriksa syarat keselarasan $\frac{du_0}{dr} = c$.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi koordinat untuk menyederhanakan PDP linier</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pergantian peubah bebas $(\xi, \eta) = (\xi(x,y), \eta(x,y))$ untuk mereduksi PDP linier koefisien variabel menjadi PDB biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun koordinat karakteristik $(\xi, \eta)$ guna meniadakan salah satu turunan parsial pada PDP orde satu [S1].</p>
  <h4>Poin bahasan</h4><p>Pemilihan koordinat $\xi$ tetap sepanjang karakteristik dan $\eta$ transversal; transformasi turunan parsial memakai aturan rantai; reduksi menjadi bentuk kanonik $\tilde{b} u_\eta = \tilde{c}$; penyelesaian langsung lewat integrasi parsial terhadap $\eta$ dan pemulihan peubah asli $(x,y)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik PDP orde satu linier adalah bentuk setelah transformasi peubah bebas ber-Jacobian tak nol sedemikian sehingga hanya muncul satu turunan parsial, misalnya $u_\eta + p(\xi,\eta) u = q(\xi,\eta)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a u_x + b u_y + d u = f$: pilih $\xi(x,y)$ memenuhi $a \xi_x + b \xi_y = 0$, dan $\eta(x,y)$ bebas fungsional (misal $\eta = x$ bila $a \neq 0$). Hitung $u_x = u_\xi \xi_x + u_\eta \eta_x$, $u_y = u_\xi \xi_y + u_\eta \eta_y$. Hasilnya $(a \eta_x + b \eta_y) u_\eta + d u = f$, yang merupakan PDB linier orde satu terhadap $\eta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_x + 3u_y + 2u = 6$: pilih $\xi = y - 3x$ dan $\eta = x$, maka $u_\eta + 2u = 6$. Solusinya $u = 3 + F(\xi) e^{-2\eta} = 3 + F(y-3x) e^{-2x}$. Dengan $u(0,y)=1$, diperoleh $F(y)=-2$, sehingga $u(x,y) = 3 - 2 e^{-2x}$. Latihan: reduksi $u_x + e^x u_y + u = 0$ ke bentuk kanonik.</p>
  <h4>Batas Cakupan</h4><p>Hanya diterapkan pada PDP linier dan semilinier dengan Jacobian $\xi_x \eta_y - \xi_y \eta_x \neq 0$ pada daerah tinjauan.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan teknik integral pertama Lagrange-Charpit di bab ini dengan bentuk kanonik PDP orde dua pada Buku 32 [S3].</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa konstanta integrasi terhadap $\eta$ harus berupa fungsi sebarang dari $\xi$, bukan bilangan konstan murni.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan kuasilinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan persamaan diferensial parsial orde satu kuasilinier, yaitu persamaan dengan koefisien $a, b$ yang bergantung pada solusi $u$ itu sendiri, sehingga kecepatan rambatan mengubah geometri karakteristik dan memicu penajaman gelombang.</p>
  <details>
  <summary><h3>A. Anatomi persamaan kuasilinier dan hukum kekekalan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk kuasilinier $u_t + f'(u) u_x = 0$ dengan hukum kekekalan skalar satu dimensi $u_t + (f(u))_x = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah hukum kekekalan skalar satu dimensi ke bentuk kuasilinier dan mengidentifikasi kecepatan karakteristik $c(u) = f'(u)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Bentuk diferensial hukum kekekalan $u_t + (f(u))_x = 0$; penurunan bentuk integral $\frac{d}{dt} \int_{x_1}^{x_2} u(x,t)\,dx = f(u(x_1,t)) - f(u(x_2,t))$; diferensiasi fluks menghasilkan $u_t + f'(u) u_x = 0$; ketergantungan kemiringan karakteristik pada tinggi gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi fluks $f(u)$ menyatakan laju perpindahan kuantitas $u$ melintasi titik tetap $x$ per satuan waktu; kecepatan rambatan gelombang lokal diberikan oleh turunan $c(u) = f'(u)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari $\frac{\partial u}{\partial t} + \frac{\partial f(u)}{\partial x} = 0$. Untuk solusi mulus ($C^1$), terapkan aturan rantai $\frac{\partial f(u)}{\partial x} = f'(u) \frac{\partial u}{\partial x}$. Sistem karakteristiknya adalah $\frac{dx}{dt} = f'(u)$ dan $\frac{du}{dt} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persamaan Burgers inviskid, fluksnya $f(u) = \frac{1}{2} u^2$, sehingga bentuk hukum kekekalannya $u_t + (\frac{1}{2} u^2)_x = 0$ dan bentuk kuasiliniernya $u_t + u u_x = 0$ dengan kecepatan rambatan lokal $c(u) = u$. Latihan: ubah $u_t + (u^3)_x = 0$ ke bentuk kuasilinier.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan antara bentuk hukum kekekalan dan bentuk kuasilinier hanya sah selama solusi $u$ tetap kontinu terdiferensialkan ($C^1$); setelah muncul diskontinuitas, bentuk integral hukum kekekalan yang wajib digunakan.</p>
  <h4>Keterkaitan</h4><p>Dasar fisik bagi persamaan Burgers subbab berikutnya dan model lalu lintas Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua bentuk kuasilinier yang setara untuk solusi mulus (seperti $u_t + u u_x = 0$ dan $(u^2)_t + (\frac{2}{3} u^3)_x = 0$) ketika terjadi lompatan kejut; laju kejut keduanya berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Burgers inviskid dan solusi implisit</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi implisit $u(x,t) = u_0(x - ut)$ bagi persamaan Burgers inviskid dan menjelaskan makna geometris penggeseran profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan solusi implisit persamaan Burgers inviskid dan menggambarkan perubahan bentuk profil gelombang seiring waktu [S3].</p>
  <h4>Poin bahasan</h4><p>Persamaan karakteristik lurus untuk $u$ konstan; ekspresi implisit $u = u_0(x - ut)$; metode grafik memiringkan profil awal menurut kemiringan $1/t$; perbandingan bagian puncak gelombang yang melaju lebih cepat dibanding lembah gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Burgers inviskid adalah PDP kuasilinier $u_t + u u_x = 0$ dengan kondisi awal $u(x,0) = u_0(x)$; solusi implisit mendefinisikan $u(x,t)$ secara tak langsung melalui persamaan $F(x,t,u) = u - u_0(x-ut) = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sepanjang karakteristik, $\frac{du}{dt} = 0 \implies u = u_0(r)$ dan $\frac{dx}{dt} = u = u_0(r) \implies x = r + u_0(r) t$. Eliminasi $r = x - u t$ menghasilkan solusi implisit $u(x,t) = u_0(x - ut)$. Untuk membuktikannya, diferensialkan secara implisit dan periksa $u_t + u u_x = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_0(x) = -x$ pada $x \in [-1,1]$, solusi implisitnya $u = -(x - ut) \implies u(x,t) = \frac{-x}{1 - t}$. Profil garis miring berputar makin curam dan menjadi vertikal tepat pada $t = 1$. Latihan: cari solusi eksplisit untuk $u_0(x) = 2x + 1$ pada $t \ge 0$.</p>
  <h4>Batas Cakupan</h4><p>Solusi implisit hanya menghasilkan fungsi tunggal selama $1 + t u_0'(r) > 0$ untuk seluruh $r$ dalam domain.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kanonik tunggal yang digunakan untuk menghitung waktu pecah gelombang di subbab berikutnya dan kondisi kejut Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menuliskan solusi eksplisit $u(x,t)$ secara terpisah untuk data awal nonlinier seperti $u_0(x) = \sin x$ yang tidak memiliki invers aljabar elementer.</p>
  </details>
  <details>
  <summary><h3>C. Waktu pecah gelombang dan kriteria kemiringan negatif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara tepat saat pertama kali solusi kuasilinier kehilangan ketunggalan karena dua karakteristik berpotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan waktu pecah gelombang (breaking time) $t_b = -\frac{1}{\min_r (f''(u_0(r)) u_0'(r))}$ pada hukum kekekalan skalar [S3].</p>
  <h4>Poin bahasan</h4><p>Penurunan gradien $u_x(x,t) = \frac{u_0'(r)}{1 + t c'(r)}$; kapan penyebut mencapai nol pertama kali; analisis kasus $u_0'(r) \ge 0$ (tidak pernah pecah untuk $f'' > 0$); interpretasi fisis titik infleksi sebagai lokasi pertama munculnya gelombang kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu pecah gelombang (breaking time) $t_b$ adalah waktu positif terkecil di mana $|u_x(x,t)| \to \infty$ dan karakteristik mulai saling berpotongan di bidang $(x,t)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + u u_x = 0$: diferensialkan $u = u_0(x - ut)$ terhadap $x$: $u_x = u_0'(r)(1 - t u_x) \implies u_x = \frac{u_0'(r)}{1 + t u_0'(r)}$. Penyebut nol saat $t = -1/u_0'(r)$. Jadi $t_b = \inf \{ -1/u_0'(r) : u_0'(r) < 0 \}$. Jika $u_0'(r) \ge 0$ di mana-mana, $t_b = \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + u u_x = 0$ dengan $u_0(x) = \frac{1}{1+x^2}$: $u_0'(x) = \frac{-2x}{(1+x^2)^2}$. Nilai minimum $u_0'(x)$ terjadi saat $u_0''(x)=0 \implies x = 1/\sqrt{3}$, memberi $u_0'(1/\sqrt{3}) = -\frac{3\sqrt{3}}{8} \approx -0{,}6495$. Maka $t_b = \frac{8}{3\sqrt{3}} \approx 1{,}54$. Latihan: hitung $t_b$ untuk $u_0(x) = \sin(2x)$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $t_b = -1/\min u_0'$ khusus untuk Burgers $u_t + u u_x = 0$; untuk fluks umum $f(u)$, wajib memakai turunan majemuk $\frac{d}{dr}[f'(u_0(r))] = f''(u_0(r)) u_0'(r)$.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas akhir keabsahan solusi klasik sebelum beralih ke teori gelombang kejut Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai $t_b$ dari titik negatif pertama tanpa mencari nilai minimum global $u_0'(r)$.</p>
  </details>
  <details>
  <summary><h3>D. Kipas ekspansi (rarefaction wave) untuk data Riemann</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah Riemann ketika data awal sebelah kiri lebih rendah daripada sebelah kanan ($u_L < u_R$) untuk fluks konveks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi solusi kontinu kipas ekspansi (rarefaction fan) pada masalah Riemann $u_t + u u_x = 0$ [S3].</p>
  <h4>Poin bahasan</h4><p>Kondisi pemisahan karakteristik $c(u_L) < c(u_R)$; terbentuknya celah kosong di bidang $(x,t)$ jika hanya memakai karakteristik dari $t=0$; pengisian celah oleh solusi swaserupa (self-similar) $u(x,t) = h(x/t)$; keunikan solusi entropi dibanding kejut non-fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kipas ekspansi (rarefaction wave) adalah berkas karakteristik lurus yang memancar keluar dari satu titik diskontinuitas awal $(0,0)$ sehingga nilai $u$ berubah kontinu dari $u_L$ ke $u_R$ di antara $x = f'(u_L) t$ dan $x = f'(u_R) t$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + f'(u) u_x = 0$ dengan $f'' > 0$ dan $u_L < u_R$: substitusikan $u = h(\xi)$, $\xi = x/t$. Diperoleh $(f'(h) - \xi) h'(\xi) = 0$. Di dalam kipas, $f'(h(\xi)) = \xi$, sehingga $u(x,t) = (f')^{-1}(x/t)$ untuk $f'(u_L) \le x/t \le f'(u_R)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Burgers $u_t + u u_x = 0$ dengan $u_L = 0$ dan $u_R = 2$ ($x=0$ sebagai batas): solusi kipas ekspansi adalah $u(x,t) = 0$ untuk $x < 0$; $u(x,t) = x/t$ untuk $0 \le x \le 2t$; dan $u(x,t) = 2$ untuk $x > 2t$. Latihan: susun solusi kipas ekspansi untuk $u_L = -1$, $u_R = 3$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $(f')^{-1}(x/t)$ hanya valid ketika $f'(u)$ bersifat monoton naik ketat (konveks) pada interval $[u_L, u_R]$.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan kondisi lompatan Rankine-Hugoniot (kasus $u_L > u_R$) yang dibahas tuntas pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membangun gelombang kejut pada kasus $u_L < u_R$ tanpa memeriksa syarat entropi Lax $f'(u_L) > s > f'(u_R)$.</p>
  </details>
  <details>
  <summary><h3>E. Kondisi lompatan Rankine-Hugoniot pada gelombang kejut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kecepatan rambat diskontinuitas $s = \frac{f(u_R) - f(u_L)}{u_R - u_L}$ dari bentuk integral hukum kekekalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan kejut Rankine-Hugoniot dan menguji syarat entropi Lax untuk kasus $u_L > u_R$ [S3].</p>
  <h4>Poin bahasan</h4><p>Derivasi keseimbangan fluks integral pada selang $[a,b]$ yang memuat kurva kejut $x = X(t)$; rumus kecepatan lompatan $s = \frac{[f(u)]}{[u]}$; kondisi entropi Lax $f'(u_L) > s > f'(u_R)$ agar karakteristik masuk ke kurva kejut dari kedua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi Rankine-Hugoniot adalah persamaan kekekalan lompatan $X'(t) = s = \frac{f(u_R) - f(u_L)}{u_R - u_L}$, dengan $u_L = \lim_{x \to X(t)^-} u(x,t)$ dan $u_R = \lim_{x \to X(t)^+} u(x,t)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan $\frac{d}{dt} \int_a^b u\,dx = \frac{d}{dt}\int_a^{X(t)} u\,dx + \frac{d}{dt}\int_{X(t)}^b u\,dx = f(u(a,t)) - f(u(b,t))$. Gunakan aturan Leibniz dan ambil batas $a \to X^-$, $b \to X^+$: $(u_L - u_R) X'(t) = f(u_L) - f(u_R) \implies s = \frac{f(u_R) - f(u_L)}{u_R - u_L}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Burgers $f(u) = u^2/2$ dengan $u_L = 4$ dan $u_R = 2$: $s = \frac{(4/2) - (16/2)}{2 - 4} = \frac{2 - 8}{-2} = 3 = \frac{u_L + u_R}{2}$. Uji Lax: $f'(u_L) = 4 > s = 3 > f'(u_R) = 2$, sehingga kejut stabil secara fisis. Latihan: hitung kecepatan kejut untuk $f(u) = u(1-u)$ dengan $u_L = 0{,}2$ dan $u_R = 0{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi hukum kekekalan skalar satu dimensi; untuk sistem hiperbolik (seperti Euler gas), kondisi ini menjadi sistem vektor dan membutuhkan pemilihan gelombang kejut entropi yang lebih kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat analisis utama bagi perpotongan karakteristik Bab 10 dan pembentukan kemacetan lalu lintas Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata $\frac{u_L + u_R}{2}$ untuk fluks non-Burgers, padahal rumus itu hanya khusus bagi fluks kuadratik $f(u) = \frac{1}{2} u^2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Solusi lengkap dan solusi umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara tegas antara solusi umum yang bergantung pada fungsi sebarang, solusi lengkap dua parameter, amplop (solusi singular), dan solusi khusus dari syarat awal.</p>
  <details>
  <summary><h3>A. Solusi umum dan peran fungsi sebarang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa solusi umum PDP orde satu dua peubah bebas memuat satu fungsi sebarang $F$, bukan sekadar konstanta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan bentuk implisit solusi umum $\Phi(u_1, u_2) = 0$ dari dua integral pertama dan menjelaskan derajat kebebasannya [S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan konstanta sebarang pada PDB dengan fungsi sebarang $F$ pada PDP; bentuk implisit $F(\Phi(x,y,z), \Psi(x,y,z)) = 0$ dan bentuk eksplisit $\Psi = G(\Phi)$; pembuktian bahwa setiap fungsi terdiferensialkan $F$ menghasilkan permukaan integral yang sah.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi umum (general solution) PDP orde satu dua peubah bebas adalah relasi $F(\Phi, \Psi) = 0$ dengan $F$ fungsi $C^1$ sebarang dan $\Phi, \Psi$ dua integral pertama yang bebas fungsional [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan $a u_x + b u_y = c$, temukan $\Phi(x,y,z) = C_1$ dan $\Psi(x,y,z) = C_2$. Ambil gradien $F(\Phi,\Psi)=0$ terhadap $(x,y)$: $F_\Phi (\Phi_x + \Phi_z u_x) + F_\Psi (\Psi_x + \Psi_z u_x) = 0$, dan analog untuk $y$. Eliminasi $F_\Phi, F_\Psi$ memulihkan PDP semula.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_x - u_y = 0$: $\Phi = x + y$ dan $\Psi = u$, sehingga solusi umumnya $u(x,y) = G(x+y)$. Berbagai pilihan $G(s) = s^2$, $G(s) = \sin s$, atau $G(s) = e^{-s}$ seluruhnya memenuhi PDP. Latihan: verifikasi $u(x,y) = G(x^2 + y^2)$ memenuhi $y u_x - x u_y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pembentukan fungsi sebarang satu peubah $G$ hanya berlaku pada PDP orde satu dua peubah bebas; untuk $n$ peubah bebas diperlukan fungsi sebarang $n-1$ peubah.</p>
  <h4>Keterkaitan</h4><p>Menyambung teknik Lagrange-Charpit Bab 6 dan mempersiapkan konstruksi amplop solusi singular.</p>
  <h4>Kesalahan umum</h4><p>Menghapus fungsi sebarang $G$ dan menuliskan $u(x,y) = x + y + C$ seolah-olah menyelesaikan PDB biasa.</p>
  </details>
  <details>
  <summary><h3>B. Solusi lengkap dua parameter dan metode Charpit</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan solusi lengkap $u = f(x,y; \alpha, \beta)$ untuk PDP nonlinier umum $F(x,y,z,p,q) = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan solusi lengkap (complete integral) dari solusi umum dan menemukan hubungan parameter melalui metode Charpit ringkas [S2].</p>
  <h4>Poin bahasan</h4><p>Pengertian parameter bebas $\alpha, \beta$ pada $F(x,y,z,p,q) = 0$ dengan $p=u_x, q=u_y$; solusi persamaan Clairaut $z = px + qy + h(p,q)$; syarat kebebasan parameter agar Jacobian matriks turunan terhadap $(\alpha, \beta)$ berperingkat dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi lengkap (complete integral) dari PDP orde satu dua peubah bebas adalah keluarga permukaan integral $V(x,y,z,\alpha,\beta) = 0$ yang bergantung pada tepat dua parameter konstanta bebas $(\alpha, \beta)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bentuk Clairaut $u = x u_x + y u_y + h(u_x, u_y)$: ganti $u_x = \alpha$ dan $u_y = \beta$. Solusi lengkapnya adalah keluarga bidang $u(x,y;\alpha,\beta) = \alpha x + \beta y + h(\alpha, \beta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada PDP $u = x u_x + y u_y + u_x^2 + u_y^2$: solusi lengkapnya $u(x,y;\alpha,\beta) = \alpha x + \beta y + \alpha^2 + \beta^2$. Verifikasi: $u_x = \alpha$, $u_y = \beta$, ruas kanan sama dengan $\alpha x + \beta y + \alpha^2 + \beta^2 = u$. Latihan: cari solusi lengkap $u = x u_x + y u_y + u_x u_y$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma penuh sistem lima persamaan Charpit untuk PDP nonlinier sembarang yang kompleks; fokus pada kasus kanonik yang dapat dipisahkan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung untuk pembentukan solusi singular (amplop) pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi lengkap $u(x,y;\alpha,\beta)$ sudah selesai sebagai jawaban masalah Cauchy tanpa menentukan $\alpha, \beta$ atau menyusun amplopnya.</p>
  </details>
  <details>
  <summary><h3>C. Solusi singular sebagai amplop keluarga permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara memperoleh solusi singular dengan mengeliminasi parameter $(\alpha, \beta)$ dari sistem $V = V_\alpha = V_\beta = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung amplop (envelope) dari solusi lengkap dan memverifikasi bahwa amplop tersebut memenuhi PDP asli [S2].</p>
  <h4>Poin bahasan</h4><p>Arti geometris amplop sebagai permukaan yang menyinggung setiap anggota keluarga solusi lengkap di satu titik; syarat eliminasi $\partial V/\partial \alpha = 0$ dan $\partial V/\partial \beta = 0$; mengapa solusi singular tidak bisa diperoleh hanya dengan mensubstitusi angka pada $(\alpha, \beta)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi singular (singular integral) adalah permukaan solusi yang muncul sebagai amplop dari keluarga solusi lengkap dua parameter $V(x,y,z,\alpha,\beta) = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $V(x,y,z,\alpha,\beta) = u - f(x,y;\alpha,\beta) = 0$. Selesaikan $\frac{\partial f}{\partial \alpha} = 0$ dan $\frac{\partial f}{\partial \beta} = 0$ untuk memperoleh $\alpha(x,y)$ dan $\beta(x,y)$. Substitusikan kembali ke $u = f(x,y;\alpha(x,y),\beta(x,y))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari solusi lengkap Clairaut $u = \alpha x + \beta y + \alpha^2 + \beta^2$: $\partial f/\partial \alpha = x + 2\alpha = 0 \implies \alpha = -x/2$, dan $\partial f/\partial \beta = y + 2\beta = 0 \implies \beta = -y/2$. Amplopnya adalah paraboloid $u_s(x,y) = -\frac{x^2 + y^2}{4}$. Verifikasi: $x(-x/2) + y(-y/2) + x^2/4 + y^2/4 = -(x^2+y^2)/4$. Latihan: cari amplop $u = \alpha x + \beta y + \alpha \beta$.</p>
  <h4>Batas Cakupan</h4><p>Tidak semua PDP orde satu memiliki solusi singular; eliminasi bisa menghasilkan himpunan kosong atau permukaan yang gagal memenuhi PDP (harus selalu disubstitusi ulang).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi lengkap subbab sebelumnya dengan masalah nilai awal non-standar.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim setiap hasil eliminasi $\alpha, \beta$ otomatis merupakan solusi singular tanpa memverifikasinya dengan mensubstitusikan $u_s$ kembali ke PDP asli.</p>
  </details>
  <details>
  <summary><h3>D. Menurunkan solusi umum dari solusi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pembatasan satu parameter $\beta = \phi(\alpha)$ untuk membangun solusi umum dari solusi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membentuk keluarga satu parameter $V(x,y,z,\alpha,\phi(\alpha))=0$ dan menurunkan amplopnya sebagai solusi umum [S2].</p>
  <h4>Poin bahasan</h4><p>Pengaitan $\beta = \phi(\alpha)$ untuk fungsi sebarang $\phi$; syarat amplop satu parameter $V_\alpha + \phi'(\alpha) V_\beta = 0$; pembuktian mengapa satu fungsi sebarang $\phi$ menggantikan peran dua konstanta bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga solusi satu parameter diperoleh dari solusi lengkap $V(x,y,z,\alpha,\beta)=0$ dengan menetapkan hubungan fungsional $\beta = \phi(\alpha)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis sistem $V(x,y,z,\alpha,\phi(\alpha)) = 0$ dan $\frac{d}{d\alpha} V(x,y,z,\alpha,\phi(\alpha)) = V_\alpha + \phi'(\alpha) V_\beta = 0$. Eliminasi $\alpha$ menghasilkan solusi umum yang bergantung pada pilihan fungsi $\phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u = \alpha x + \beta y + \alpha^2 + \beta^2$, pilih $\beta = \alpha$. Maka $u = \alpha(x+y) + 2\alpha^2$. Turunan terhadap $\alpha$ memberi $x + y + 4\alpha = 0 \implies \alpha = -(x+y)/4$, sehingga diperoleh $u(x,y) = -\frac{(x+y)^2}{8}$. Latihan: pilih $\beta = 2\alpha$ dan cari amplopnya.</p>
  <h4>Batas Cakupan</h4><p>Solusi umum yang dibangun lewat amplop satu parameter hanya mencakup permukaan yang mulus secara lokal terhadap pemilihan $\phi$.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus hubungan tiga jenis solusi: umum, lengkap, dan singular pada PDP orde satu.</p>
  <h4>Kesalahan umum</h4><p>Lupa menurunkan $\phi(\alpha)$ terhadap $\alpha$ saat menghitung $\frac{dV}{d\alpha} = 0$.</p>
  </details>
  <details>
  <summary><h3>E. Menyesuaikan parameter ke syarat awal khusus</h3></summary>
  <p><strong>Catatan:</strong> Memilih fungsi $\phi$ atau parameter $(\alpha,\beta)$ dari data Cauchy pada kurva tertentu untuk memperoleh solusi khusus (particular solution).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi ketunggalan solusi khusus dan mencocokkan nilai awal pada kurva uji [S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan solusi khusus versus solusi umum; metode substitusi kurva $\Gamma$ ke dalam solusi umum $F(\Phi,\Psi)=0$; pengecekan kembali bahwa solusi khusus memenuhi PDP maupun syarat awal di seluruh segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi khusus (particular solution) adalah satu fungsi tunggal tanpa parameter atau fungsi sebarang yang memenuhi baik PDP maupun seluruh syarat awal/batas yang ditentukan [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari solusi umum $u = G(\Phi(x,y))$, substitusikan $(x_0(r), y_0(r))$ dan $u_0(r)$: $u_0(r) = G(\Phi(x_0(r), y_0(r)))$. Misalkan $\tau = \Phi(x_0(r), y_0(r))$, inverskan $r = r(\tau)$, lalu tetapkan $G(\tau) = u_0(r(\tau))$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui solusi umum $u(x,y) = e^{-x} G(y - x^2)$ dan syarat awal $u(1, y) = y^2$. Maka $e^{-1} G(y - 1) = y^2 \implies G(\tau) = e (\tau + 1)^2$. Solusi khususnya adalah $u(x,y) = e^{1-x} (y - x^2 + 1)^2$. Latihan: cari solusi khusus jika $u(x, 2x^2) = x$.</p>
  <h4>Batas Cakupan</h4><p>Metode inversi memerlukan fungsi $\tau(r) = \Phi(x_0(r), y_0(r))$ bersifat satu-satu (injektif) pada interval kurva awal.</p>
  <h4>Keterkaitan</h4><p>Menyambung materi syarat awal kurva Bab 5 dengan tabel ringkasan persamaan ciri Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti argumen fungsi dengan $y$ padahal $\Phi(x_0(r), y_0(r))$ bukan sama dengan $y$ (misal lupa menggeser $y - 1$ menjadi $\tau$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Karakteristik dan daerah pengaruh</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana informasi dari titik atau selang pada data awal merambat sepanjang kurva karakteristik, sehingga membentuk daerah ketergantungan (domain of dependence) dan daerah pengaruh (range of influence).</p>
  <details>
  <summary><h3>A. Daerah ketergantungan titik target</h3></summary>
  <p><strong>Catatan:</strong> Menentukan himpunan titik pada sumbu awal $t=0$ yang memengaruhi nilai solusi $u(x^*, t^*)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri balik kurva karakteristik dari titik $(x^*, t^*)$ ke $t=0$ untuk mengidentifikasi daerah ketergantungannya [S3].</p>
  <h4>Poin bahasan</h4><p>Pengertian domain of dependence pada PDP hiperbolik orde satu; perbedaan antara orde satu (satu titik) dan persamaan gelombang orde dua (seluruh selang); sifat kausalitas dan kecepatan rambat informasi berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah ketergantungan (domain of dependence) suatu titik $(x^*, t^*)$ dengan $t^* > 0$ adalah himpunan titik $x_0$ pada $t=0$ sedemikian sehingga perubahan nilai $u_0(x_0)$ memengaruhi $u(x^*, t^*)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c(x,t) u_x = f(x,t,u)$, selesaikan mundur $\frac{dx}{dt} = c(x,t)$ dengan kondisi akhir $x(t^*) = x^*$. Titik potong $x_0 = x(0)$ adalah daerah ketergantungan tunggal bagi $(x^*, t^*)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + 3 u_x = 0$, nilai $u(10, 2)$ hanya bergantung pada $x_0 = 10 - 3(2) = 4$. Mengubah $u_0(x)$ di mana pun selain $x=4$ tidak akan mengubah $u(10,2)$. Latihan: tentukan daerah ketergantungan titik $(2, 1)$ untuk $u_t + e^t u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Daerah ketergantungan berupa satu titik hanya berlaku pada PDP orde satu murni; keberadaan suku difusi $\kappa u_{xx}$ membuat daerah ketergantungan menjadi seluruh sumbu real.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan langsung antara daerah ketergantungan dan daerah pengaruh di subbab berikutnya serta pada persamaan gelombang Buku 34 [S3].</p>
  <h4>Kesalahan umum</h4><p>Menentukan daerah ketergantungan dengan menelusuri maju ($x^* + c t^*$) alih-alih menelusuri mundur ke $t=0$.</p>
  </details>
  <details>
  <summary><h3>B. Daerah pengaruh dari sebuah gangguan awal</h3></summary>
  <p><strong>Catatan:</strong> Melacak lintasan ke depan dari sebuah selang atau titik gangguan pada $t=0$ untuk mengetahui wilayah $(x,t)$ yang terdampak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan daerah pengaruh (range of influence) sebuah gangguan awal terlokalisasi $[a, b]$ pada bidang $(x,t)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pengertian range of influence; pelacakan maju seluruh karakteristik dari titik awal $x_0 \in [a,b]$; perluasan daerah pengaruh pada kasus kuasilinier ketika muncul kipas ekspansi atau gelombang kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Daerah pengaruh (range of influence) suatu titik $x_0$ (atau selang $I_0$) pada $t=0$ adalah himpunan seluruh titik $(x,t)$ dengan $t > 0$ yang nilai solusinya dipengaruhi oleh data awal pada $x_0$ (atau $I_0$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk selang awal $[a,b]$ pada $u_t + c(x,t) u_x = 0$, selesaikan maju $\frac{dx}{dt} = c(x,t)$ dengan $x(0) = a$ dan $x(0) = b$, menghasilkan dua kurva batas $x_a(t)$ dan $x_b(t)$. Daerah pengaruhnya adalah pita $\{ (x,t) : t > 0, \, x_a(t) \le x \le x_b(t) \}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t - 2 u_x = 0$ dengan gangguan lokal $u_0(x)$ hanya tak nol di $[1, 4]$: kurva batasnya $x_a(t) = 1 - 2t$ dan $x_b(t) = 4 - 2t$. Pada $t=3$, gangguan seluruhnya berada di $[-5, -2]$ dan titik $x=0$ sudah kembali tenang. Latihan: gambar daerah pengaruh gangguan di $[-1,1]$ untuk $u_t + 2t u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan batas domain spasial berhingga seperti pantulan di dinding; mengasumsikan domain tak hingga $x \in \mathbb{R}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis domain penentuan pada masalah batas campuran di subbab keempat bab ini.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gangguan awal menyebar ke kiri dan ke kanan sekaligus padahal PDP orde satu hanya memiliki satu arah rambatan karakteristik.</p>
  </details>
  <details>
  <summary><h3>C. Domain penentuan dan kecepatan rambat berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan syarat awal pada selang terbatas $[a,b]$ dengan wilayah segitiga atau pita tempat solusi terjamin unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan batas domain penentuan (domain of determinacy) dari data awal parsial pada $t=0$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pengertian domain of determinacy; perbandingan kecepatan karakteristik konstan versus variabel; konsekuensi fisis kecepatan rambat informasi berhingga (finite speed of propagation) dibanding persamaan panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain penentuan (domain of determinacy) suatu himpunan data awal $I_0 \subset \mathbb{R}$ adalah wilayah terbesar di paruh atas bidang $(x,t)$ tempat nilai solusi sepenuhnya ditentukan secara unik oleh nilai $u_0$ pada $I_0$ saja [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk PDP orde satu linier dengan solusi unik, setiap titik $(x,t)$ yang karakteristik mundurnya memotong sumbu $t=0$ di dalam $I_0$ termasuk dalam domain penentuan $D(I_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_t + (1 + x^2) u_x = 0$ dengan data awal diketahui hanya pada $I_0 = [0, 1]$: karakteristiknya adalah $\arctan x - t = \arctan r$. Batas domain penentuannya adalah $x_L(t) = \tan(t)$ dan $x_R(t) = \tan(\pi/4 + t)$ untuk $0 \le t < \pi/4$. Latihan: mengapa domain penentuan berhenti melebar secara berhingga pada $t = \pi/4$?</p>
  <h4>Batas Cakupan</h4><p>Analisis terbatas pada PDP hiperbolik orde satu skalar; untuk sistem persamaan, batas ditentukan oleh karakteristik paling lambat dan paling cepat.</p>
  <h4>Keterkaitan</h4><p>Memperdalam masalah domain penentuan yang diperkenalkan pada Bab 5 dan menyiapkan batas domain perpotongan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus kecepatan konstan saat $c(x)$ bergantung posisi sehingga melewatkan fenomena karakteristik lari ke tak hingga dalam waktu berhingga.</p>
  </details>
  <details>
  <summary><h3>D. Masalah nilai awal-batas pada setengah garis</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kapan syarat batas $u(0,t) = g(t)$ wajib diberikan pada domain $x > 0, t > 0$ berdasarkan tanda kecepatan $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah batas $x=0$ merupakan batas masuk (inflow) atau batas keluar (outflow) dan menyusun solusi sepotong-sepotong [S3].</p>
  <h4>Poin bahasan</h4><p>Pembedaan inflow boundary ($c > 0$ di $x=0$) dan outflow boundary ($c < 0$ di $x=0$); masalah terlalu banyak syarat (overdetermined) bila menetapkan $u(0,t)$ pada batas keluar; syarat kompatibilitas di sudut $(0,0)$ yaitu $u_0(0) = g(0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas $x=0$ pada domain $x > 0$ disebut batas masuk (inflow) bila karakteristik bergerak memasuki domain ($c(0,t) > 0$), dan batas keluar (outflow) bila karakteristik meninggalkan domain ($c(0,t) < 0$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = 0$ dengan $c > 0$ pada $x > 0, t > 0$, diberikan $u(x,0)=u_0(x)$ dan $u(0,t)=g(t)$: untuk $x > ct$, karakteristik berasal dari $t=0$ sehingga $u(x,t) = u_0(x-ct)$; untuk $x < ct$, karakteristik berasal dari $x=0$ sehingga $u(x,t) = g(t - x/c)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + 2 u_x = 0$ ($x > 0, t > 0$) dengan $u_0(x) = 0$ dan $g(t) = \sin t$: solusi adalah $u(x,t) = 0$ untuk $x \ge 2t$ dan $u(x,t) = \sin(t - x/2)$ untuk $x < 2t$. Karena $u_0(0) = g(0) = 0$, solusi kontinu melintasi garis karakteristik $x = 2t$. Latihan: apa yang terjadi jika $c = -2$ dan $g(t)$ tetap dipaksakan?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan fokus pada satu batas spasial tetap $x=0$; domain terbatas $[0,L]$ memerlukan pemeriksaan dua batas masuk/keluar sekaligus.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung domain penentuan ke masalah fisik pipa atau kanal satu arah pada Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan syarat batas pada batas keluar (outflow) sehingga sistem menjadi tak memiliki solusi kecuali syarat batas tersebut kebetulan cocok dengan data awal.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas terhadap gangguan kecil dan kepekaan data</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah dua solusi dengan data awal yang dekat tetap berdekatan seiring waktu (well-posedness menurut Hadamard).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan estimasi stabilitas norma maksimum $\|u - v\|_\infty \le \|u_0 - v_0\|_\infty$ pada persamaan transpor linier [S3].</p>
  <h4>Poin bahasan</h4><p>Tiga syarat well-posed Hadamard (eksistensi, ketunggalan, stabilitas kontinu); pemanfaatan sifat konstan sepanjang karakteristik untuk mengontrol norma $L^\infty$; perbandingan stabilitas persamaan transpor versus efek penguatan suku sumber $d u$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah masalah nilai awal disebut stabil dalam norma supremum apabila untuk setiap dua data awal $u_0, v_0$ dan waktu $t \in [0,T]$, berlaku $\sup_x |u(x,t) - v(x,t)| \le C(T) \sup_x |u_0(x) - v_0(x)|$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c(x,t) u_x + d u = 0$, selisih $w = u - v$ memenuhi $w_t + c(x,t) w_x + d w = 0$. Sepanjang karakteristik, $w(x(t),t) = w_0(r) e^{-dt}$, sehingga $\|w(\cdot, t)\|_\infty = e^{-dt} \|w_0\|_\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + 5 u_x = 0$, galat pengukuran data awal sebesar $\varepsilon = 0{,}01$ di mana pun pada $t=0$ tetap berukuran tepat $0{,}01$ pada semua waktu $t > 0$ (isometri). Jika ada suku peluruhan $+2u$, galat mengecil menjadi $0{,}01 e^{-2t}$. Latihan: hitung batas atas galat pada $t=3$ untuk $u_t + u_x - u = 0$.</p>
  <h4>Batas Cakupan</h4><p>Pada PDP kuasilinier dengan gelombang kejut, stabilitas norma $L^\infty$ gagal dekat posisi kejut yang bergeser sedikit; diperlukan stabilitas norma $L^1$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi syarat keberadaan lokal Bab 6 dan mempersiapkan analisis kepekaan numerik serta kasus lalu lintas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan galat kecil di $u_0$ akan selalu mengecil karena waktu berjalan padahal tanpa suku redaman galat hanya berpindah tempat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Syarat awal yang saling berpotongan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara geometris dan analitis peristiwa perpotongan kurva karakteristik pada PDP kuasilinier, mulai dari pembentukan kaustik hingga penggantian solusi bernilai banyak oleh gelombang kejut fisik.</p>
  <details>
  <summary><h3>A. Geometri perpotongan karakteristik dan solusi bernilai banyak</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan mengapa karakteristik berpotongan menghasilkan profil gelombang yang melipat (overturning) di bidang $(x,u)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar peta karakteristik yang berkonvergensi dan menjelaskan mengapa solusi klasik gagal saat karakteristik bertemu [S3].</p>
  <h4>Poin bahasan</h4><p>Persilangan dua garis lurus $x = r_1 + c_1 t$ dan $x = r_2 + c_2 t$ pada $t > 0$; makna geometris titik perpotongan tempat satu titik $(x,t)$ membawa dua nilai $u$ berbeda; lipatan kurva profil yang tampak seperti ombak pecah.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi bernilai banyak (multi-valued solution) terjadi ketika peta karakteristik $(r,t) \mapsto (x,t)$ gagal bersifat injektif sehingga dua nilai $r_1 \neq r_2$ memetakan ke titik $(x,t)$ yang sama [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dua karakteristik dari $r_1 < r_2$ bertemu bila $r_1 + u_0(r_1) t = r_2 + u_0(r_2) t$, yaitu pada waktu $t = -\frac{r_2 - r_1}{u_0(r_2) - u_0(r_1)}$. Pertemuan di $t > 0$ terjadi jika dan hanya jika $u_0(r_1) > u_0(r_2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_t + u u_x = 0$, karakteristik dari $r_1 = 0$ ($u_0=2$) dan $r_2 = 1$ ($u_0=0$) bertemu tepat di $t = -\frac{1}{0-2} = 0{,}5$ dan posisi $x = 1$. Pada $t = 1$, titik $x=1$ menerima nilai dari $r_1$ dan $r_2$ sekaligus. Latihan: cari titik potong karakteristik dari $r_1=-1$ ($u_0=3$) dan $r_2=2$ ($u_0=1$).</p>
  <h4>Batas Cakupan</h4><p>Solusi bernilai banyak bersifat tidak fisik untuk kuantitas skalar seperti kepadatan lalu lintas atau suhu; hanya dipakai sebagai perantara diagnostik sebelum menyisipkan gelombang kejut.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti perhitungan waktu pecah gelombang Bab 7 dan mendahului aturan luas sama subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengambil rata-rata sederhana dari dua nilai $u$ di titik perpotongan sebagai solusi; nilai itu tidak melestarikan hukum kekekalan.</p>
  </details>
  <details>
  <summary><h3>B. Aturan luas sama (equal-area rule) Whitham</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi gelombang kejut dari profil lipatan secara geometris tanpa kehilangan massa atau jumlah kuantitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan luas sama Whitham untuk menempatkan garis vertikal kejut pada profil multi-nilai [S3].</p>
  <h4>Poin bahasan</h4><p>Prinsip kekekalan integral $\int u\,dx$ sebelum dan sesudah penyisipan kejut; kesetaraan luas dua cuping (lobes) di kiri dan kanan garis lompatan; verifikasi bahwa posisi kejut memenuhi syarat Rankine-Hugoniot.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan luas sama (equal-area rule) menyatakan bahwa garis vertikal gelombang kejut $x = X(t)$ memotong profil lipatan sedemikian sehingga luas daerah di antara kurva lipatan dan garis kejut di sebelah kiri sama persis dengan luas di sebelah kanan [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk profil Burgers $u = u_0(x - ut)$, luas cuping kiri sama dengan luas cuping kanan ekuivalen dengan $\int_{r_1}^{r_2} u_0(r)\,dr = \frac{1}{2}(u_0(r_1) + u_0(r_2))(r_2 - r_1)$, dengan $r_1$ dan $r_2$ adalah dua akar yang memenuhi $r_1 + u_0(r_1) t = r_2 + u_0(r_2) t = X(t)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data segitiga simetris atau sinus terpotong, luas yang hilang di bagian atas akibat pemotongan vertikal tepat mengisi celah kosong di bagian bawah, sehingga total integral $\int_{-\infty}^\infty u(x,t)\,dx$ bernilai tepat sama dengan $\int_{-\infty}^\infty u_0(x)\,dx$. Latihan: buktikan bahwa jika $u_0$ berbentuk lonceng ganjil di sekitar $x=0$, kejut stasioner berada tepat di $X(t)=0$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk sederhana aturan luas sama terhadap sumbu $x$ berlaku persis untuk Burgers $u_t + u u_x = 0$; untuk fluks umum $f(u)$, prinsip kekekalan luas tetap berlaku pada profil $u(x,t)$ tetapi hubungannya dengan $(r_1,r_2)$ mengikuti $f$.</p>
  <h4>Keterkaitan</h4><p>Memberikan tafsiran geometris langsung dari kondisi Rankine-Hugoniot Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan garis kejut di titik tengah horizontal lipatan alih-alih menyamakan luas dua cuping kurva.</p>
  </details>
  <details>
  <summary><h3>C. Jalur kejut untuk pulsa segitiga dan interaksi kejut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan eksplisit gelombang kejut $X(t)$ bagi pulsa segitiga sederhana dan melacak perlambatan amplitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan PDB $\frac{dX}{dt} = \frac{u_L + u_R}{2}$ untuk melacak pergerakan dan peluruhan puncak kejut [S3].</p>
  <h4>Poin bahasan</h4><p>Penyusunan masalah Cauchy bagi $X(t)$; evolusi pulsa segitiga $u_0(x) = 1 - x$ pada $[0,1]$ dan $0$ di luar itu; perubahan hukum lintasan dari $X(t) = 1 + t/2$ menjadi $X(t) = \sqrt{2t}$ saat kejut menyapu bagian miring; peluruhan amplitudo kejut $O(t^{-1/2})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan gelombang kejut (shock decay) adalah penurunan tinggi lompatan $[u](t) = u_L(X(t),t) - u_R(X(t),t)$ akibat penyebaran karakteristik di belakang kejut seiring bertambahnya waktu [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa segitiga $u_0(x) = x$ pada $[0,1]$ dan $0$ di tempat lain (pada Burgers): sebelum $t$ mencapai interaksi puncak, $u_L(x,t) = \frac{x}{1+t}$ dan $u_R = 0$. Maka $\frac{dX}{dt} = \frac{1}{2} \frac{X}{1+t}$. Dengan $X(0) = 1$, diperoleh $X(t) = \sqrt{1+t}$ dan tinggi puncak kejut $u(X^-,t) = \frac{1}{\sqrt{1+t}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t = 3$, ujung depan gelombang segitiga berada di $X(3) = \sqrt{4} = 2$ dan tingginya turun setengah menjadi $u(2^-, 3) = 0{,}5$. Total luas segitiga $\frac{1}{2} \times 2 \times 0{,}5 = 0{,}5$, tepat sama dengan luas awal $\frac{1}{2} \times 1 \times 1 = 0{,}5$. Latihan: ulangi untuk tinggi awal $H = 2$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas satu gelombang kejut terisolasi atau pulsa tunggal sederhana; penggabungan dua kejut (shock merging) dibahas di subbab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan analitis menuju analisis pembentukan dan penguraian antrean kendaraan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kecepatan kejut konstan selamanya padahal $u_L$ di belakang kejut terus turun seiring pelebaran gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Penggabungan dua gelombang kejut (shock merging)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis skenario dua gelombang kejut yang bergerak pada satu arah hingga bertabrakan dan menyatu menjadi satu kejut lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan waktu serta posisi tumbukan dua kejut dan menghitung kecepatan kejut tunggal setelah penggabungan [S3].</p>
  <h4>Poin bahasan</h4><p>Penyelesaian masalah Riemann tiga keadaan $(u_1, u_2, u_3)$ dengan $u_1 > u_2 > u_3$; syarat kecepatan kejut kiri lebih besar dari kejut kanan ($s_{12} > s_{23}$); perhitungan waktu pertemuan $t_m$; verifikasi bahwa kecepatan baru $s_{13}$ berada di antara $s_{12}$ dan $s_{23}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan kejut (shock merging) terjadi apabila dua kurva diskontinuitas $X_1(t)$ dan $X_2(t)$ berpotongan pada waktu $t_m > 0$, membentuk satu diskontinuitas baru $X_{13}(t)$ untuk $t > t_m$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_1 > u_2 > u_3$ dengan lompatan awal di $x_1 < x_2$: $X_1(t) = x_1 + s_{12} t$ dan $X_2(t) = x_2 + s_{23} t$. Karena $s_{12} > s_{23}$, keduanya bertemu di $t_m = \frac{x_2 - x_1}{s_{12} - s_{23}}$ dan $x_m = x_1 + s_{12} t_m$. Setelah $t_m$, berlaku $X_{13}(t) = x_m + s_{13} (t - t_m)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Burgers, ambil $u_1 = 6$, $u_2 = 2$, $u_3 = 0$ dengan lompatan di $x_1 = 0$ dan $x_2 = 4$. Maka $s_{12} = 4$, $s_{23} = 1$. Pertemuan terjadi pada $t_m = \frac{4}{4-1} = \frac{4}{3}$ di $x_m = \frac{16}{3}$. Setelah itu kejut tunggal bergerak dengan $s_{13} = \frac{6+0}{2} = 3$. Latihan: buktikan $s_{12} > s_{13} > s_{23}$ untuk semua $u_1 > u_2 > u_3$.</p>
  <h4>Batas Cakupan</h4><p>Pada fluks konveks skalar, dua gelombang kejut yang bertemu selalu menyatu menjadi satu kejut tunggal tanpa memantulkan gelombang balik.</p>
  <h4>Keterkaitan</h4><p>Menyambung lintasan kejut tunggal di subbab sebelumnya dengan dinamika gelombang kejut beruntun di lalu lintas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kedua kejut saling menembus dan bertukar kecepatan seolah-olah merupakan gelombang linier (soliton).</p>
  </details>
  <details>
  <summary><h3>E. Syarat entropi dan ketunggalan solusi lemah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan solusi lemah tidak selalu unik dan cara syarat entropi Lax memilih satu solusi fisik yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dua kandidat solusi lemah (kejut ekspansi vs kipas ekspansi) menggunakan syarat entropi Lax [S3].</p>
  <h4>Poin bahasan</h4><p>Pengertian solusi lemah (weak solution) dalam bentuk integral fungsi uji $\phi \in C_c^1$; contoh dua solusi lemah berbeda untuk data awal sama ($u_L = 0, u_R = 2$); kriteria geometris Lax bahwa karakteristik harus selalu masuk ke garis kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi lemah $u$ dari $u_t + (f(u))_x = 0$ memenuhi syarat entropi Lax pada lompatan $(u_L, u_R)$ dengan kecepatan $s$ apabila $f'(u_L) > s > f'(u_R)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kecepatan karakteristik di kiri $c_L = f'(u_L)$, kecepatan kejut $s = \frac{f(u_R)-f(u_L)}{u_R-u_L}$, dan kecepatan di kanan $c_R = f'(u_R)$. Terima kejut jika $c_L > s > c_R$. Jika $c_L < c_R$ (untuk $f$ konveks), tolak kejut dan bangun kipas ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Burgers dengan $u_L = -1$ dan $u_R = 1$: kejut stasioner $s = 0$ memenuhi Rankine-Hugoniot ($f(-1) = f(1) = 1/2$). Namun $c_L = -1 < s = 0 < c_R = 1$, sehingga karakteristik keluar dari kejut (melanggar Lax). Solusi fisik yang unik adalah kipas ekspansi $u(x,t) = x/t$ pada $-t \le x \le t$. Latihan: uji syarat Lax untuk $f(u) = -u^2/2$ dengan $u_L = -1, u_R = 1$.</p>
  <h4>Batas Cakupan</h4><p>Syarat entropi Lax hanya cukup untuk fluks konveks atau konkaf ketat ($f'' \neq 0$); untuk fluks bukan konveks (seperti Buckley-Leverett), diperlukan syarat entropi Oleinik.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan teori perpotongan karakteristik dan menjadi dasar teoretis validasi model lalu lintas pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa setiap diskontinuitas yang memenuhi persamaan lompatan Rankine-Hugoniot otomatis merupakan solusi fisik yang benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tafsiran karakteristik pada lalu lintas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan persamaan hukum kekekalan kuasilinier ke dalam model arus lalu lintas Lighthill-Whitham-Richards (LWR), lengkap dengan makna fisis kecepatan gelombang kepadatan dibandingkan kecepatan kendaraan.</p>
  <details>
  <summary><h3>A. Model kekekalan kendaraan Lighthill-Whitham-Richards</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDP $\rho_t + (q(\rho))_x = 0$ dari prinsip kekekalan jumlah kendaraan di segmen jalan raya satu jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan kontinuitas lalu lintas LWR dan menyatakan fluks sebagai fungsi kepadatan $q(\rho) = \rho v(\rho)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Variabel kepadatan $\rho(x,t)$ (kendaraan/km), kecepatan lokal $v(\rho)$ (km/jam), dan arus $q(\rho)$ (kendaraan/jam); asumsi tidak ada pintu masuk atau keluar di segmen $[x_1, x_2]$; keseimbangan $\frac{d}{dt} \int_{x_1}^{x_2} \rho\,dx = q(\rho(x_1,t)) - q(\rho(x_2,t))$; diferensiasi menjadi PDP orde satu.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan lalu lintas $\rho(x,t)$ adalah jumlah kendaraan per satuan panjang jalan pada posisi $x$ dan waktu $t$; kepadatan macet $\rho_{\max}$ adalah batas maksimum saat seluruh kendaraan berhenti ($v(\rho_{\max})=0$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk segmen $[x_1, x_2]$, $\int_{x_1}^{x_2} \rho_t\,dx = -\int_{x_1}^{x_2} \frac{\partial q}{\partial x}\,dx$. Karena segmen sebarang, diperoleh $\rho_t + q'(\rho) \rho_x = 0$. Dengan hubungan Greenshields $v(\rho) = v_{\max}(1 - \rho/\rho_{\max})$, fluks menjadi $q(\rho) = v_{\max} \rho (1 - \rho/\rho_{\max})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jalan memiliki $v_{\max} = 90$ km/jam dan $\rho_{\max} = 150$ kend/km, maka kapasitas maksimum terjadi pada $\rho = \rho_{\max}/2 = 75$ kend/km dengan $v = 45$ km/jam dan arus puncak $q_{\max} = 75 \times 45 = 3.375$ kend/jam. Latihan: hitung arus pada $\rho = 100$ kend/km.</p>
  <h4>Batas Cakupan</h4><p>Model LWR mengasumsikan pengemudi menyesuaikan kecepatan seketika mengikuti kepadatan lokal dan mengabaikan efek waktu reaksi atau perpindahan jalur.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung hukum kekekalan Bab 7 yang menjadi landasan kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arah gerak arus kendaraan $v(\rho) \ge 0$ dengan arah gerak gelombang kepadatan $c(\rho) = q'(\rho)$ yang dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Diagram fundamental dan kecepatan gelombang kepadatan</h3></summary>
  <p><strong>Catatan:</strong> Membaca kemiringan garis singgung diagram fundamental $q(\rho)$ sebagai kecepatan rambatan karakteristik $c(\rho) = q'(\rho)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan rezim arus bebas ($q' > 0$) dan rezim padat ($q' < 0$) dari diagram fundamental lalu lintas [S3].</p>
  <h4>Poin bahasan</h4><p>Bentuk parabolik diagram fundamental Greenshields; titik puncak kapasitas $\rho_c = \rho_{\max}/2$; kemiringan tali busur sebagai kecepatan kendaraan $v = q/\rho$; kemiringan garis singgung sebagai kecepatan gelombang $c = dq/d\rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram fundamental lalu lintas adalah grafik fungsi fluks $q(\rho)$ terhadap kepadatan $\rho \in [0, \rho_{\max}]$; kecepatan karakteristik lokalnya adalah $c(\rho) = q'(\rho) = v(\rho) + \rho v'(\rho)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Greenshields, $c(\rho) = q'(\rho) = v_{\max}(1 - 2\rho/\rho_{\max})$. Jika $\rho < \rho_{\max}/2$, maka $c(\rho) > 0$ (gelombang bergerak maju). Jika $\rho > \rho_{\max}/2$, maka $c(\rho) < 0$ (gelombang bergerak mundur melawan arus kendaraan).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $v_{\max} = 90$ km/jam dan $\rho_{\max} = 150$ kend/km: saat $\rho = 50$ kend/km, kendaraan melaju $v = 60$ km/jam dan gelombang bergerak maju $c = 90(1 - 100/150) = +30$ km/jam. Saat $\rho = 120$ kend/km, kendaraan masih maju $v = 18$ km/jam, namun gelombang merambat mundur $c = 90(1 - 240/150) = -54$ km/jam. Latihan: tentukan $\rho$ saat gelombang berhenti ($c = 0$).</p>
  <h4>Batas Cakupan</h4><p>Hubungan linier $v(\rho)$ Greenshields bersifat ideal; data lapangan sering menunjukkan bentuk segitiga (Newell-Daganzo) atau kapasitas ganda.</p>
  <h4>Keterkaitan</h4><p>Menentukan kemiringan karakteristik pada model lampu merah dan lampu hijau pada dua subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang kepadatan hanya dapat bergerak mundur ketika mobil-mobil benar-benar bergerak mundur.</p>
  </details>
  <details>
  <summary><h3>C. Gelombang kejut pada lampu merah (pembentukan antrean)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kemacetan yang menjalar mundur ke belakang ketika lampu lalu lintas berubah merah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan ujung belakang antrean (gelombang kejut) menggunakan kondisi Rankine-Hugoniot [S3].</p>
  <h4>Poin bahasan</h4><p>Perubahan mendadak di $x=0$ menjadi $\rho_R = \rho_{\max}$ (berhenti); perbandingan kepadatan datang $\rho_L$ dan kepadatan macet $\rho_{\max}$; interpretasi kemiringan tali busur negatif antara $(\rho_L, q(\rho_L))$ dan $(\rho_{\max}, 0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis belakang antrean (back-of-queue shock) adalah kurva diskontinuitas $x = X(t)$ yang memisahkan kendaraan yang masih bergerak ($\rho_L$) dari kendaraan yang berhenti total ($\rho_R = \rho_{\max}$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kecepatan kejut adalah $s = \frac{q(\rho_{\max}) - q(\rho_L)}{\rho_{\max} - \rho_L} = \frac{-q(\rho_L)}{\rho_{\max} - \rho_L} < 0$. Untuk model Greenshields, rumus ini menyederhana menjadi $s = -v_{\max} \frac{\rho_L}{\rho_{\max}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $v_{\max} = 60$ km/jam, $\rho_{\max} = 160$ kend/km, dan lalu lintas datang memiliki $\rho_L = 40$ kend/km: $s = -60 \times (40/160) = -15$ km/jam. Setelah 2 menit ($1/30$ jam) lampu merah menyala, panjang antrean mencapai $15 \times (1/30) = 0{,}5$ km. Latihan: berapa panjang antrean setelah 2 menit jika $\rho_L = 80$ kend/km?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan panjang zona pengereman transisi pengemudi sehingga perubahan kepadatan dianggap terjadi seketika pada satu titik.</p>
  <h4>Keterkaitan</h4><p>Penerapan nyata kondisi lompatan Rankine-Hugoniot Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengambil tanda kecepatan kejut positif sehingga antrean tampak memanjang ke depan melewati garis henti lampu merah.</p>
  </details>
  <details>
  <summary><h3>D. Kipas ekspansi pada lampu hijau (penguraian antrean)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan solusi kipas ekspansi untuk memodelkan kendaraan yang mulai melaju saat lampu lalu lintas berubah hijau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun profil kepadatan $\rho(x,t)$ dan laju kendaraan lepas pada $x=0$ saat lampu hijau menyala [S3].</p>
  <h4>Poin bahasan</h4><p>Keadaan awal $\rho_L = \rho_{\max}$ (di belakang garis $x=0$) dan $\rho_R = 0$ (jalan kosong di depan $x=0$); pengecekan syarat konkafitas $q''(\rho) < 0$; perhitungan batas depan $c(0) = +v_{\max}$ dan batas belakang $c(\rho_{\max}) = -v_{\max}$; nilai kepadatan tepat di garis henti $x=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kipas penguraian antrean adalah solusi kontinu $q'(\rho(x,t)) = x/t$ yang mengisi celah antara rezim berhenti ($\rho = \rho_{\max}$) dan jalan kosong ($\rho = 0$) setelah lampu berubah hijau [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Greenshields $q'(\rho) = v_{\max}(1 - 2\rho/\rho_{\max}) = x/t$, diperoleh $\rho(x,t) = \frac{\rho_{\max}}{2} \left(1 - \frac{x}{v_{\max} t}\right)$ untuk $-v_{\max} t \le x \le v_{\max} t$. Tepat di garis henti $x=0$, kepadatannya konstan $\rho(0,t) = \rho_{\max}/2$ (arus maksimum $q_{\max}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $v_{\max} = 60$ km/jam dan $\rho_{\max} = 160$ kend/km, mobil pertama melaju di $x = 60t$, sedangkan gelombang mulai jalan merambat mundur ke antrean di $x = -60t$. Setelah $1$ menit ($1/60$ jam), kendaraan yang berada $1$ km di belakang garis henti baru mulai bergerak. Latihan: hitung kecepatan lokal mobil pada $x = 0{,}5$ km saat $t = 1$ menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan waktu tunda reaksi pengemudi (startup lost time) dan batas percepatan mekanis kendaraan.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung solusi kipas ekspansi Riemann Bab 7 dengan fluks konkaf $q''(\rho) < 0$.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus kipas ekspansi dengan tanda konveks ($f'' > 0$) sehingga menghasilkan kepadatan lebih besar di depan daripada di belakang.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi gelombang penguraian dan antrean terhenti</h3></summary>
  <p><strong>Catatan:</strong> Melacak saat ujung belakang kipas hijau mengejar gelombang kejut merah dan menentukan waktu bubarnya antrean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu ketika kipas ekspansi memotong kurva kejut dan menentukan kapan antrean benar-benar lenyap [S3].</p>
  <h4>Poin bahasan</h4><p>Perbandingan laju batas belakang kipas hijau ($-v_{\max}$) dan laju gelombang kejut merah ($-v_{\max} \rho_L/\rho_{\max}$); penyelesaian titik temu kedua gelombang; evolusi lintasan kejut lengkung setelah interaksi dengan kipas.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kejar (catch-up point) adalah waktu dan posisi $(t_c, x_c)$ ketika karakteristik terdepan dari kipas penguraian mencapai garis belakang antrean merah [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika lampu merah menyala selama $T_r$, posisi kejut saat lampu berubah hijau adalah $X(T_r) = s T_r = -v_{\max} (\rho_L/\rho_{\max}) T_r$. Gelombang hijau merambat dari $(0, T_r)$ pada $x_g(t) = -v_{\max}(t - T_r)$. Keduanya bertemu saat $x_g(t_c) = X(T_r) + s(t_c - T_r)$, sehingga $t_c - T_r = \frac{\rho_L}{\rho_{\max} - \rho_L} T_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\rho_L/\rho_{\max} = 1/4$ dan durasi merah $T_r = 60$ detik: $t_c - T_r = \frac{1/4}{3/4} (60) = 20$ detik. Artinya 20 detik setelah lampu hijau, ujung belakang antrean tersentuh gelombang mulai jalan dan seluruh antrean berhenti telah bergerak. Latihan: hitung $t_c - T_r$ untuk $\rho_L/\rho_{\max} = 1/2$.</p>
  <h4>Batas Cakupan</h4><p>Analisis titik kejar di sini berhenti pada saat seluruh mobil bergerak; pelacakan lintasan kejut lengkung penuh dilanjutkan pada kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dua subbab sebelumnya dengan kajian lengkap siklus lampu lalu lintas pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap antrean langsung menghilang pada saat $t = T_r$ begitu lampu berubah hijau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel persamaan ciri</h2></summary>
<p><strong>Catatan:</strong> Bab ini berfungsi sebagai referensi cepat terstruktur yang merangkum bentuk baku PDP orde satu, sistem karakteristik, solusi umum, syarat keberadaan, dan kasus singularitasnya.</p>
  <details>
  <summary><h3>A. Katalog persamaan linier koefisien konstan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel acuan cepat untuk berbagai variasi $a u_x + b u_y + c u = f(x,y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan persamaan linier koefisien konstan langsung ke koordinat karakteristik dan rumus solusinya [S1].</p>
  <h4>Poin bahasan</h4><p>Kasus homogen murni ($c=0, f=0$); kasus dengan peluruhan/pertumbuhan ($c \neq 0, f=0$); kasus berpemaksa tak homogen ($f(x,y) \neq 0$); bentuk waktu-ruang $u_t + v u_x + \gamma u = g(x,t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel persamaan ciri (characteristic lookup table) adalah ringkasan sistematis pasangan operator PDP, invariants karakteristik $\xi$, dan bentuk umum solusinya [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + v u_x + \gamma u = g(x,t)$: (1) Jika $\gamma=0, g=0 \implies u = F(x-vt)$. (2) Jika $\gamma \neq 0, g=0 \implies u = e^{-\gamma t} F(x-vt)$. (3) Jika $\gamma \neq 0, g \neq 0 \implies u = e^{-\gamma t} u_0(x-vt) + \int_0^t e^{-\gamma(t-\tau)} g(x - v(t-\tau), \tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Terapkan rumus (3) pada $u_t + 2 u_x + u = 4$ dengan $u_0(x) = \sin x$: $u(x,t) = e^{-t} \sin(x-2t) + 4(1 - e^{-t})$. Latihan: gunakan rumus (2) untuk $3 u_x - 2 u_y + 6 u = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila koefisien $a, b, c$ benar-benar konstanta real dengan $(a,b) \neq (0,0)$.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2 hingga Bab 4 dan menjadi acuan pengerjaan soal bank latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyesuaikan argumen spasial $x - v(t-\tau)$ di dalam integral Duhamel pada suku pemaksa $g$.</p>
  </details>
  <details>
  <summary><h3>B. Katalog persamaan linier dan semilinier koefisien variabel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum persamaan koefisien variabel umum beserta integral pertamanya $\Phi(x,y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pola umum seperti koefisien polinomial, eksponensial, dan simetri polar pada PDP orde satu [S2].</p>
  <h4>Poin bahasan</h4><p>Pola rotasi $y u_x - x u_y = c$; pola dilatasi/skala $x u_x + y u_y = k u$ (fungsi homogen Euler); pola geser $u_x + p(x) u_y = q(x,y)$; pola logaritmik $x u_x + u_y = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi homogen berderajat $k$ adalah fungsi yang memenuhi identitas $u(\lambda x, \lambda y) = \lambda^k u(x,y)$ dan secara ekuivalen memenuhi PDP Euler $x u_x + y u_y = k u$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan integral pertama: (a) $y u_x - x u_y = 0 \implies \Phi = x^2 + y^2$. (b) $x u_x + y u_y = k u \implies u = x^k F(y/x)$ ($x \neq 0$). (c) $u_x + p(x) u_y = 0 \implies \Phi = y - \int p(x)\,dx$. (d) $x u_x + u_y = 0 \implies \Phi = x e^{-y}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $x u_x + y u_y = 3 u$ dengan $u(1, y) = 1 + y^2$, pakai pola (b): $u = x^3 F(y/x)$. Evaluasi di $x=1$ memberi $F(y) = 1 + y^2$, sehingga $u(x,y) = x^3 + x y^2$. Latihan: identifikasi pola (c) untuk $u_x + \cos(x) u_y = 0$.</p>
  <h4>Batas Cakupan</h4><p>Domain solusi terbatas pada kuadran atau setengah bidang tempat penyebut (seperti $x$ pada $y/x$) tidak bernilai nol.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 6 dalam bentuk kartu acuan cepat.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pola dilatasi tanpa mengecek apakah syarat awal melintasi titik asal $(0,0)$ yang merupakan titik singularitas medan arah.</p>
  </details>
  <details>
  <summary><h3>C. Katalog hukum kekekalan skalar dan fungsi fluks</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sifat konveksitas, kecepatan gelombang, kecepatan kejut, dan arah kipas pada berbagai hukum kekekalan standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan persamaan adveksi, Burgers, lalu lintas Greenshields, dan fluks pangkat dalam satu matriks terpadu [S3].</p>
  <h4>Poin bahasan</h4><p>Kolom: persamaan, fluks $f(u)$, kecepatan gelombang $c(u)=f'(u)$, kelengkungan $f''(u)$, syarat kejut Lax, dan rumus kecepatan kejut $s$; pembedaan fluks konveks versus konkaf versus non-konveks.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks konveks memiliki $f''(u) > 0$ sehingga kecepatan gelombang meningkat seiring $u$; fluks konkaf memiliki $f''(u) < 0$ sehingga kecepatan gelombang menurun seiring $u$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Adveksi: $f=cu, f'=c, f''=0, s=c$. 2) Burgers: $f=u^2/2, f'=u, f''=1>0, s=(u_L+u_R)/2$, kejut jika $u_L > u_R$. 3) LWR Greenshields: $f=v_{\max}\rho(1-\rho/\rho_{\max}), f''<0$, kejut jika $\rho_L < \rho_R$. 4) Kubik: $f=u^3/3, f'=u^2, f''=2u$ (non-konveks).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $f(u) = u^3/3$, jika $u_L = 1$ dan $u_R = -1$, tanda $f''$ berubah di $u=0$ sehingga konstruksi Riemann membutuhkan solusi gabungan kejut dan kipas ekspansi (solusi Oleinik). Latihan: uji tanda $f''$ untuk $f(u) = \cos u$ pada $[0, \pi]$.</p>
  <h4>Batas Cakupan</h4><p>Hukum non-konveks (seperti kubik atau Buckley-Leverett) tidak dapat diselesaikan cukup dengan syarat Lax murni.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 7, Bab 10, dan Bab 11 menjadi satu tabel perbandingan siap pakai.</p>
  <h4>Kesalahan umum</h4><p>Membalik syarat terjadinya gelombang kejut antara fluks konveks ($u_L > u_R$) dan fluks konkaf ($\rho_L < \rho_R$).</p>
  </details>
  <details>
  <summary><h3>D. Tabel uji masalah Cauchy dan batas domain</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa diagnostik untuk menilai apakah masalah Cauchy terdefinisi baik sebelum melakukan perhitungan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pohon keputusan diagnostik untuk menguji transversalitas, keselarasan, dan batas domain [S3].</p>
  <h4>Poin bahasan</h4><p>Uji 1: Determinan $J(r,0) \neq 0$ (non-karakteristik); Uji 2: Jika $J=0$, periksa keselarasan $\frac{du_0}{dr} = c$; Uji 3: Keterbalikan peta $\tau(r)$; Uji 4: Keberadaan batas inflow/outflow; Uji 5: Kemungkinan perpotongan karakteristik $t_b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik pra-solusi adalah rangkaian uji aljabar singkat untuk menentukan status keberadaan, ketunggalan, dan masa hidup solusi sebelum mengintegralkan sistem PDP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung berurutan: (1) $J = a y_0' - b x_0'$. (2) Jika $J=0$ dan $u_0' = c$ (sesuai parameter), hasil = tak hingga banyak solusi; jika $u_0' \neq c$, hasil = tidak ada solusi. (3) Pada kasus kuasilinier, hitung $\inf (-1/c'(r))$ untuk mendapatkan $t_b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_x + 2u_y = 3$ dengan $u(r, 2r) = 3r + 1$: $J = 1(2) - 2(1) = 0$. Sepanjang kurva $(x_0, y_0) = (r, 2r)$, berlaku $\frac{dx_0}{dr} = 1 = a$, $\frac{dy_0}{dr} = 2 = b$, dan $\frac{du_0}{dr} = 3 = c$, sehingga selaras (tak hingga banyak solusi). Latihan: uji jika $u(r,2r) = 4r$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguji kondisi awal lokal dan global sederhana; tidak menggantikan verifikasi substitusi akhir.</p>
  <h4>Keterkaitan</h4><p>Menjembatani syarat awal Bab 5 sampai 6 dan audit kesalahan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewati Uji 1 lalu menghabiskan waktu menginverskan ekspresi yang ternyata tidak memiliki invers tunggal.</p>
  </details>
  <details>
  <summary><h3>E. Panduan pemilihan strategi solusi dalam lima langkah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kerja terpadu mulai dari mengenali jenis PDP hingga memverifikasi solusi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi paling ringkas dan aman untuk sebarang PDP orde satu dua peubah bebas [S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi kelas (linier konstan, koefisien variabel, semilinier, kuasilinier, nonlinier penuh); pemilihan notasi (parameter $s$ vs rasio Lagrange vs transformasi koordinat); integrasi dan inversi; pemeriksaan singularitas; verifikasi substitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi lima langkah adalah protokol baku penyelesaian PDP orde satu: Klasifikasi, Karakterisasi, Integrasi, Penyesuaian Data, dan Verifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek apakah $a, b$ bergantung pada $u$ (kuasilinier?) atau $c$ nonlinier (semilinier?). 2) Tulis $\frac{dx}{ds}=a, \frac{dy}{ds}=b, \frac{dz}{ds}=c$. 3) Cari integral pertama/solusi $z(r,s)$. 4) Terapkan syarat awal (uji $J$). 5) Substitusikan $u$ kembali ke PDP dan syarat awal, serta nyatakan domain sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_t + u u_x = -u$: (1) kuasilinier dengan suku peluruhan. (2) $\frac{dt}{ds}=1$, $\frac{dx}{ds}=z$, $\frac{dz}{ds}=-z$. (3) $t=s$, $z = u_0(r) e^{-t}$, $x = r + u_0(r)(1 - e^{-t})$. (4) Invers implisit $u = u_0(x - u(e^t - 1)) e^{-t}$. (5) Cek $t_b = -1/\min u_0'$ (jika $t_b$ tidak tercapai karena $1 - e^{-t} < 1$, solusi eksis selamanya!). Latihan: cari syarat pada $u_0'$ agar solusi tidak pernah pecah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup PDP orde dua atau sistem PDP orde satu terkopel penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup referensi cepat Bab 12 sebagai peta navigasi seluruh bank soal Bab 14 sampai 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa langkah ke-5 (verifikasi substitusi), terutama pada kasus solusi implisit kuasilinier dengan suku sumber.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan umum karakteristik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan yang paling sering terjadi saat menerapkan metode karakteristik, lengkap dengan contoh tandingan dan protokol perbaikan cepat.</p>
  <details>
  <summary><h3>A. Salah tanda kecepatan pada karakteristik mundur</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan klasik menulis $u_0(x + ct)$ alih-alih $u_0(x - ct)$ untuk $u_t + c u_x = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi dan memperbaiki kesalahan tanda arah rambatan melalui uji geser titik puncak [S3].</p>
  <h4>Poin bahasan</h4><p>Analisis sumber kebingungan antara tanda di persamaan vs arah gerak; uji cepat memilih $u_0(x)$ dengan puncak di $x=0$ dan melacak posisi puncak pada $t=1$; pemeriksaan substitusi $u_t$ dan $u_x$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pelacakan puncak adalah verifikasi cepat dengan mensubstitusikan argumen konstan $x - ct = 0 \implies x = ct$ untuk melihat arah gerak profil gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $u(x,t) = u_0(x + ct)$, maka $u_t + c u_x = c u_0' + c u_0' = 2c u_0' \neq 0$. Yang benar adalah $u(x,t) = u_0(x - ct)$, memberi $u_t + c u_x = -c u_0' + c u_0' = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + 4 u_x = 0$ dengan puncak awal di $x=0$, pada $t=2$ puncak berada di $x = +8$. Jika salah menulis $u_0(x+4t)$, puncak malah bergeser ke $x = -8$. Latihan: perbaiki kesalahan serupa pada $2 u_t - 6 u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Uji geser murni berlaku untuk persamaan transpor homogen tanpa suku sumber.</p>
  <h4>Keterkaitan</h4><p>Menyambung materi Bab 2 dan mencegah kesalahan tanda di seluruh latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa mengecek tanda relatif koefisien $u_t$ dan $u_x$ (misal pada bentuk $u_t - c u_x = 0$).</p>
  </details>
  <details>
  <summary><h3>B. Salah memilih konstanta integrasi pada PDB karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan menuliskan konstanta skalar $C$ alih-alih fungsi sebarang $F(\xi)$ saat menyelesaikan PDP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan parameter lokal sepanjang satu karakteristik versus fungsi penentu antar-karakteristik [S1].</p>
  <h4>Poin bahasan</h4><p>Mengapa $z$ konstan hanya pada satu kurva karakteristik tertentu ($\xi$ tetap); transisi dari $z(s) = C$ menjadi $u = F(\xi)$; cara memeriksa bahwa dua titik di kurva karakteristik berbeda dapat membawa nilai awal berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi label karakteristik $\xi(x,y)$ adalah integral pertama pada bidang $(x,y)$ yang membedakan satu kurva karakteristik dari kurva lainnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Salah: $u_x + 2u_y = 0 \implies u(x,y) = C$. Benar: $u(x,y) = F(y - 2x)$. Untuk menguji, periksa nilai $u(0,1)$ dan $u(0,2)$: harus boleh berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_x + u_y = u$, integrasi $\frac{du}{dx} = u$ memberi $u = C e^x$, di mana $C$ bergantung pada label karakteristik $\xi = y - x$. Jadi yang benar adalah $u(x,y) = F(y - x) e^x$. Latihan: koreksi jawaban $u = C e^{x^2}$ untuk $u_x + y u_y = 2x u$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk seluruh PDP orde satu linier dan semilinier.</p>
  <h4>Keterkaitan</h4><p>Mencegah kehilangan seluruh keluarga solusi pada teknik koordinat karakteristik Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $C$ dengan fungsi dari peubah yang sedang diintegralkan (seperti $F(x)$) alih-alih fungsi dari integral pertama $F(y-x)$.</p>
  </details>
  <details>
  <summary><h3>C. Melewatkan syarat domain dan pembagian dengan nol</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit solusi yang mengandung logaritma, akar, atau pecahan yang tidak sah pada seluruh bidang $\mathbb{R}^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan domain maksimum keabsahan solusi berdasarkan kurva singularitas dan tanda logaritma [S2].</p>
  <h4>Poin bahasan</h4><p>Tiga sumber utama domain terbatas: penyebut nol dalam inversi $(r,s)$, domain fungsi awal terbatas $[a,b]$, dan garis karakteristik singular tempat koefisien $a=b=0$; kewajiban memakai nilai mutlak pada $\ln |x|$.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain keabsahan solusi klasik adalah himpunan terbuka terhubung terbesar tempat solusi terdiferensialkan kontinu ($C^1$) serta memenuhi PDP dan terhubung oleh karakteristik ke kurva data awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menyelesaikan $\frac{dy}{y} = \frac{dx}{x}$, tulis $\ln |y| = \ln |x| + c \implies y = C x$ dengan $C$ boleh positif, negatif, atau nol (berdasarkan kuadran titik awal). Jangan mengabaikan garis $x = 0$ atau $y = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $x u_x + y u_y = 0$ dengan $u(1, y) = y^2$: solusi $u(x,y) = (y/x)^2$ hanya terhubung ke garis awal $x=1$ pada setengah bidang $x > 0$. Di wilayah $x < 0$, karakteristik tidak pernah memotong $x=1$ tanpa melewati titik singular $(0,0)$. Latihan: tentukan domain sah $u_x + u_y = 0$ dengan data awal di segmen $x=0, 0 < y < 1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau domain klasik; perluasan lemah lintas singularitas memerlukan teori distribusi.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti syarat transversalitas Bab 6 dan domain penentuan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim solusi $u(x,y) = (y/x)^2$ berlaku unik untuk seluruh $\mathbb{R}^2 \setminus \{x=0\}$ padahal syarat awal hanya menentukan paruh bidang $x > 0$.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan menerapkan rumus gelombang kejut pada solusi mulus</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas kapan rumus klasik berlaku dan kapan hukum lompatan Rankine-Hugoniot harus diaktifkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari dua galat simetris: tetap memakai solusi multi-nilai sesudah $t_b$, atau memasang kejut pada kasus kipas ekspansi [S3].</p>
  <h4>Poin bahasan</h4><p>Penggunaan $t_b$ sebagai batas waktu transisi; uji tanda $c(u_L) - c(u_R)$ pada titik diskontinuitas awal; kesalahan memakai rumus kecepatan kejut $s = \frac{u_L+u_R}{2}$ pada fluks non-Burgers.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat transisi klasik-kejut adalah kesalahan memilih cabang solusi yang melanggar ketunggalan atau syarat entropi setelah $t = t_b$ atau pada diskontinuitas awal [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: (1) Jika $t < t_b$ dan data awal mulus, gunakan solusi implisit klasik. (2) Jika data awal melompat di $x_0$, bandingkan $c(u_L)$ dan $c(u_R)$: pakai kejut jika $c(u_L) > s > c(u_R)$; pakai kipas jika karakteristik saling menjauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + (u^3)_x = 0$ dengan $u_L = 1, u_R = 0$: salah jika menulis $s = (1+0)/2 = 0{,}5$. Yang benar adalah $s = \frac{0^3 - 1^3}{0 - 1} = 1$. Uji Lax: $f'(1) = 3 > s = 1 > f'(0) = 0$ (sah). Latihan: hitung $s$ yang benar untuk $u_t + (e^u)_x = 0$ dengan $u_L = \ln 2, u_R = 0$.</p>
  <h4>Batas Cakupan</h4><p>Aturan perbandingan $c(u_L)$ dan $c(u_R)$ diasumsikan untuk fluks konveks atau konkaf tunggal.</p>
  <h4>Keterkaitan</h4><p>Menyambung syarat entropi Bab 10 ke soal latihan kuasilinier Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa untuk data awal mulus, gelombang kejut tidak selalu mulai dari $t=0$ melainkan tepat dari titik $(x_b, t_b)$.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan mengabaikan batas masuk dan keluar serta syarat sudut</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kompatibilitas data awal dan batas pada masalah nilai awal-batas $x > 0, t > 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki ketidakcocokan nilai batas pada garis karakteristik pemisah $x = c t$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pengecekan tanda $c$ sebelum menambahkan syarat batas; penanganan ketidaksinambungan sudut $u_0(0) \neq g(0)$ yang merambat sebagai lompatan sepanjang $x = ct$; verifikasi kedua cabang rumus di kiri dan kanan garis pemisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis karakteristik pemisah sudut adalah kurva karakteristik yang berangkat dari titik sudut domain $(0,0)$ dan memisahkan wilayah yang dipengaruhi data awal dari wilayah yang dipengaruhi data batas [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = 0$ ($c > 0, x > 0, t > 0$): jika $u_0(0) \neq g(0)$, solusi sepotong-sepotong tetap sah secara lemah (melompat sepanjang $x = ct$), tetapi bukan solusi klasik $C^1$ pada garis $x = ct$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $u_t + 3 u_x = 0$ dengan $u(x,0) = 0$ dan $u(0,t) = 1$: terjadi lompatan sebesar $1$ yang merambat ke kanan sepanjang garis $x = 3t$. Untuk $x > 3t$, $u=0$; untuk $x < 3t$, $u=1$. Latihan: apa yang terjadi bila kecepatan berubah menjadi $c = -3$?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk PDP orde satu linier; pada PDP kuasilinier, lompatan sudut $(0,0)$ dapat langsung berkembang menjadi kipas ekspansi atau gelombang kejut.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis batas domain Bab 9 sebelum latihan soal terapan Bab 14 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solusi dengan $u_0(0) \neq g(0)$ tidak eksis sama sekali, padahal solusi lemahnya tetap ada dan sangat penting dalam rekayasa (misal pembukaan katup tiba-tiba).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan transport</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi bank latihan terstruktur untuk persamaan transpor linier dan semilinier, disusun bertingkat dari pergeseran murni hingga masalah nilai awal-batas dengan suku sumber.</p>
  <details>
  <summary><h3>A. Latihan dasar: transpor homogen dan profil tergeser</h3></summary>
  <p><strong>Catatan:</strong> Melatih kelancaran membaca arah rambatan, sketsa profil, dan verifikasi substitusi untuk koefisien konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan memvisualisasikan lima variasi persamaan transpor homogen dalam waktu singkat [S3].</p>
  <h4>Poin bahasan</h4><p>Soal profil Gaussian $e^{-x^2}$, pulsa segitiga, fungsi tangga Heaviside, fungsi trigonometri, dan profil sepotong-sepotong; latihan membaca solusi mundur (mencari $u_0(x)$ bila $u(x,T)$ diketahui).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah transpor mundur adalah penentuan keadaan awal $u(x,0)$ dari profil terukur $u(x,T)$ pada waktu akhir $T > 0$; pada transpor murni linier, masalah ini tetap terdefinisi baik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a u_t + b u_x = 0$ ($a \neq 0$), kecepatan efektifnya $c = b/a$, sehingga $u(x,t) = u_0(x - (b/a)t)$. Untuk masalah mundur dari $u(x,T) = h(x)$, berlaku $u(x,0) = h(x + (b/a)T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal 1: selesaikan $3 u_t - 6 u_x = 0$ dengan $u(x,0) = e^{-(x-1)^2}$. Pembahasan: $c = -2$, jadi $u(x,t) = e^{-(x+2t-1)^2}$. Pada $t=1$, puncak berpindah dari $x=1$ ke $x=-1$. Latihan lanjutan: jika $2 u_t + 5 u_x = 0$ dan $u(x,2) = \cos x$, tentukan $u(x,0)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan suku peluruhan, suku sumber, atau batas spasial.</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 2 dan referensi tabel Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi koefisien $b$ dengan $a$ saat menulis kecepatan rambat pada bentuk $a u_t + b u_x = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menengah: koefisien ruang dan waktu variabel</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan transpor dengan kecepatan yang berubah menurut posisi $c(x)$ atau waktu $c(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegralkan PDB karakteristik $\frac{dx}{dt} = c(x,t)$ yang terpisah maupun linier [S3].</p>
  <h4>Poin bahasan</h4><p>Variasi $c(t) = \sin t$, $c(x) = x$, $c(x) = 1 + x^2$, serta $c(x,t) = x/t$; konstruksi integral pertama dan inversi ke dalam profil awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada transpor kecepatan variabel, kurva karakteristik tetap tidak berpotongan (bila $c$ memenuhi syarat Lipschitz), tetapi jarak antarkarakteristik dapat meregang atau menyempit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c(t) u_x = 0$, solusi selalu berbentuk $u(x,t) = u_0\!\left(x - \int_0^t c(\tau)\,d\tau\right)$. Untuk $u_t + c(x) u_x = 0$, integralkan $\int_{r}^{x} \frac{d\xi}{c(\xi)} = t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: selesaikan $u_t + 2t u_x = 0$ dengan $u(x,0) = \frac{1}{1+x^2}$. Pembahasan: $\int_0^t 2\tau\,d\tau = t^2$, jadi $u(x,t) = \frac{1}{1 + (x - t^2)^2}$. Karakteristiknya adalah parabola $x = r + t^2$. Latihan: selesaikan $u_t + x u_x = 0$ dengan $u(x,0) = \sin x$.</p>
  <h4>Batas Cakupan</h4><p>Soal dibatasi pada fungsi $c(x,t)$ yang memiliki antiturunan elementer.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 3, Bab 4, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $\int_0^t c(\tau)\,d\tau$ dengan $c(t) \cdot t$ pada persamaan kecepatan bergantung waktu.</p>
  </details>
  <details>
  <summary><h3>C. Latihan suku redaman, pertumbuhan, dan pemaksa</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan faktor integrasi dan rumus Duhamel sepanjang lintasan karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan adveksi-reaksi linier $u_t + c(x,t) u_x + \gamma u = g(x,t)$ [S1].</p>
  <h4>Poin bahasan</h4><p>Variasi peluruhan radioaktif tertransportasi; suku sumber stasioner $g(x)$ dan bergantung waktu $g(t)$; suku sumber nonlinier sederhana seperti $u^2$ (masalah waktu ledakan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Duhamel untuk PDP orde satu menyatakan solusi sebagai jumlah pergeseran data awal ditambah akumulasi suku sumber sepanjang riwayat lintasan karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x + \gamma u = g(x,t)$: $u(x,t) = e^{-\gamma t} u_0(x-ct) + \int_0^t e^{-\gamma(t-\tau)} g(x - c(t-\tau), \tau)\,d\tau$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: selesaikan $u_t + u_x + 2u = e^x$ dengan $u(x,0) = 0$. Pembahasan: $u(x,t) = \int_0^t e^{-2(t-\tau)} e^{x - (t-\tau)}\,d\tau = e^{x - 3t} \int_0^t e^{3\tau}\,d\tau = \frac{1}{3} e^x (1 - e^{-3t})$. Verifikasi: $u_t = e^{x-3t}$, $u_x = \frac{1}{3} e^x(1 - e^{-3t})$, $2u = \frac{2}{3} e^x(1 - e^{-3t})$, jumlahnya $= e^x$. Latihan: ulangi jika $g(x,t) = t$.</p>
  <h4>Batas Cakupan</h4><p>Integrasi eksplisit difokuskan pada suku pemaksa polinomial, eksponensial, dan trigonometri sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 6 dan tabel Duhamel Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan $g(x,t)$ terhadap $t$ dengan mempertahankan $x$ tetap, bukan mengganti $x$ menjadi lintasan karakteristik $r + c\tau$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan syarat awal pada kurva miring dan lengkung</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah Cauchy dengan kurva data awal berupa garis miring, parabola, atau lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memparametrisasi kurva awal $\Gamma$, menguji transversalitas $J \neq 0$, dan menyelesaikan inversi $(r,s) \mapsto (x,y)$ [S2].</p>
  <h4>Poin bahasan</h4><p>Soal dengan kurva awal garis $y = 2x + 1$; parabola $y = x^2$; pengujian apakah titik-titik tertentu pada kurva awal bersifat karakteristik; identifikasi daerah tempat solusi terdefinisi unik.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Cauchy pada kurva umum meminta solusi $u(x,y)$ yang nilainya cocok dengan fungsi terparametrisasi $u_0(r)$ sepanjang kurva $\Gamma(r) = (x_0(r), y_0(r))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan sistem karakteristik dari $(x_0(r), y_0(r), u_0(r))$. Periksa $J(r,0) = a y_0' - b x_0'$. Jika $J$ berubah tanda di satu titik $r^*$, batasi domain ke satu sisi tempat $J$ bertanda tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: selesaikan $u_x + 3 u_y = 0$ dengan $u(x, x^2) = x$ untuk $x > 3/2$. Pembahasan: karakteristiknya $y - 3x = C$. Sepanjang kurva awal, $\tau(r) = r^2 - 3r$, dengan $\tau'(r) = 2r - 3 > 0$ untuk $r > 3/2$. Inversnya $r = \frac{3 + \sqrt{9 + 4\tau}}{2}$, sehingga $u(x,y) = \frac{3 + \sqrt{9 + 4(y - 3x)}}{2}$. Latihan: mengapa $r = 3/2$ harus dikecualikan?</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kurva awal yang dapat diparametrisasi secara sederhana sehingga invers $\tau^{-1}$ dapat dihitung eksplisit.</p>
  <h4>Keterkaitan</h4><p>Latihan terapan langsung bagi Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih tanda akar negatif ($-$) saat menginverskan persamaan kuadrat padahal syarat domain menyatakan $r > 3/2$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan masalah awal-batas pipa dan kanal satu arah</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan model pengaliran zat terlarut pada domain setengah garis $x > 0, t > 0$ dengan data awal dan data batas masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun solusi sepotong-sepotong pada domain setengah garis dan menghitung konsentrasi zat di sensor tetap $x = L$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pipa aliran konstan dengan injeksi pulsa di $x=0$; pipa dengan peluruhan kimia orde satu $-k u$; penentuan waktu tiba zat di ujung $x=L$; pengecekan kontinuitas melintasi $x=ct$.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tempuh (residence time) dalam pipa beraliran seragam sepanjang $L$ berkecepatan $c$ adalah $t_L = L/c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x + k u = 0$ ($c > 0, x > 0, t > 0$) dengan $u(x,0) = u_0(x)$ dan $u(0,t) = g(t)$: jika $x > ct$, $u = e^{-kt} u_0(x-ct)$; jika $x < ct$, $u = e^{-k x/c} g(t - x/c)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: pipa panjang $L = 100$ m memiliki $c = 2$ m/s dan $k = 0{,}01\text{ s}^{-1}$. Awalnya air bersih ($u_0 = 0$), lalu pada $t=0$ diinjeksi pewarna $g(t) = 10$ mg/L konstan. Di sensor $x = 100$ m, konsentrasi tetap $0$ hingga $t = 50$ s, lalu melompat ke $10 e^{-0{,}01(50)} = 10 e^{-0{,}5} \approx 6{,}065$ mg/L. Latihan: hitung konsentrasi di sensor pada $t = 80$ s jika $g(t) = 10 e^{-0{,}02 t}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan difusi/dispersi longitudinal sepanjang aliran.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung masalah batas setengah garis Bab 9 dan penghubung ke Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor redaman $e^{-kt}$ alih-alih $e^{-kx/c}$ untuk partikel yang baru masuk dari batas $x=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan kuasilinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan analisis PDP kuasilinier: solusi implisit, waktu pecah gelombang, kipas ekspansi, kondisi kejut Rankine-Hugoniot, serta penggabungan kejut.</p>
  <details>
  <summary><h3>A. Latihan solusi implisit dan eksplisit sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan Burgers dan kuasilinier lain untuk data awal linier sepotong-sepotong dan mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan solusi implisit, menginverskannya bila memungkinkan, dan memverifikasi kembali ke PDP asli [S3].</p>
  <h4>Poin bahasan</h4><p>Data awal linier $u_0(x) = a x + b$; data awal akar $\sqrt{x}$; data awal halus $u_0(x) = \sin x$ dan $\tanh x$; pembuktian diferensiasi implisit.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi eksplisit hanya dapat diisolasi secara aljabar untuk beberapa kelas data awal khusus (linier, kuadratik tertentu); selebihnya dinyatakan dalam bentuk implisit $u = u_0(x - c(u)t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + u u_x = 0$ dengan $u_0(x) = a x + b$: $u = a(x - ut) + b \implies u(x,t) = \frac{ax + b}{1 + at}$ (valid selama $1 + at > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: selesaikan $u_t + u u_x = 0$ dengan $u_0(x) = \sqrt{x}$ untuk $x \ge 0$. Pembahasan: $u = \sqrt{x - ut} \implies u^2 + tu - x = 0$. Ambil akar tak negatif: $u(x,t) = \frac{-t + \sqrt{t^2 + 4x}}{2}$. Cek di $t=0$: $u = \sqrt{x}$. Latihan: verifikasi $u_t + u u_x = 0$ untuk hasil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Solusi eksplisit dari persamaan kuadrat memerlukan penentuan tanda akar yang selaras dengan data awal.</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 7 sebelum menghitung waktu pecah gelombang.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa untuk $u_0(x) = ax + b$ dengan $a < 0$, penyebut $1 + at$ akan menjadi nol pada $t_b = -1/a$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menghitung waktu dan lokasi pecah gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $t_b$ dan koordinat $(x_b, t_b)$ pertama kali solusi kehilangan sifat klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan waktu pecah $t_b$ dan lokasi $x_b$ untuk berbagai profil mulus maupun sepotong-sepotong [S3].</p>
  <h4>Poin bahasan</h4><p>Mencari nilai minimum global $c'(r) = f''(u_0(r)) u_0'(r)$; menentukan titik infleksi $c''(r)=0$; menghitung koordinat $x_b = r_b + c(r_b) t_b$; kasus tidak pernah pecah ($t_b = \infty$).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik pecah pertama $(x_b, t_b)$ adalah pasangan waktu minimum $t_b = -1/c'(r_b)$ dan posisi karakteristik $x_b = r_b + c(r_b) t_b$ tempat kemiringan profil pertama kali menjadi vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + f'(u) u_x = 0$: tetapkan $c(r) = f'(u_0(r))$. Hitung $c'(r)$, cari nilai minimum negatifnya $m = \min_r c'(r) < 0$ di $r = r_b$. Maka $t_b = -1/m$ dan $x_b = r_b + c(r_b) t_b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: hitung $(x_b, t_b)$ untuk $u_t + u^2 u_x = 0$ dengan $u_0(x) = 1 - x$ pada $[0,1]$ dan konstan di luarnya. Pembahasan: $c(r) = u_0(r)^2 = (1-r)^2$ pada $[0,1]$. Maka $c'(r) = -2(1-r)$, minimumnya terjadi di $r_b = 0$ dengan $c'(0) = -2$. Jadi $t_b = 1/2$ dan $x_b = 0 + 1(1/2) = 0{,}5$. Latihan: ulangi untuk $u_0(x) = e^{-x^2}$ pada Burgers $u_t + u u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk persamaan homogen tanpa suku redaman.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung teorema waktu pecah Bab 7 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Meminimalkan $u_0'(r)$ langsung untuk fluks $f'(u) = u^2$ alih-alih meminimalkan turunan komposisi $c'(r) = 2 u_0(r) u_0'(r)$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan masalah Riemann: kejut dan kipas ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan lima kombinasi data awal lompatan tunggal pada berbagai fungsi fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji syarat entropi Lax untuk memilih kejut atau kipas ekspansi secara akurat [S3].</p>
  <h4>Poin bahasan</h4><p>Pasangan $(u_L, u_R)$ untuk $f(u) = u^2/2$, $f(u) = u^3/3$ (kasus konveks di domain positif), $f(u) = -u^2/2$, dan $f(u) = u(1-u)$; penulisan solusi lengkap di seluruh sumbu real.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah Riemann adalah masalah Cauchy bagi hukum kekekalan dengan data awal dua nilai konstan yang dipisahkan oleh satu titik lompatan $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f'' > 0$: jika $u_L > u_R$, pasang kejut $s = \frac{f(u_R)-f(u_L)}{u_R-u_L}$. Jika $u_L < u_R$, pasang kipas $u = (f')^{-1}((x-x_0)/t)$ di antara $x_0 + f'(u_L)t$ dan $x_0 + f'(u_R)t$. Untuk $f'' < 0$, balik pertidaksamaan $u_L$ dan $u_R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: selesaikan $u_t + (u^2)_x = 0$ dengan $u_L = 1, u_R = 3$ di $x_0 = 2$. Pembahasan: $f(u)=u^2$ konveks ($f''=2>0$) dan $u_L < u_R$, sehingga muncul kipas. $f'(u) = 2u = (x-2)/t \implies u(x,t) = \frac{x-2}{2t}$ untuk $2 + 2t \le x \le 2 + 6t$. Latihan: selesaikan bila $u_L = 3$ dan $u_R = 1$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada interval tempat $f''$ bertanda tetap (konveks atau konkaf murni).</p>
  <h4>Keterkaitan</h4><p>Penguatan langsung Bab 7, Bab 10, dan katalog Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggeser $x$ menjadi $x - x_0$ saat diskontinuitas awal tidak berada di titik asal $x=0$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pelacakan lintasan kejut dan aturan luas sama</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan PDB lintasan kejut $X(t)$ bagi pulsa kotak dan pulsa segitiga hingga waktu besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi evolusi waktu ke dalam beberapa tahap (sebelum interaksi, selama interaksi, dan peluruhan asimtotik) [S3].</p>
  <h4>Poin bahasan</h4><p>Pulsa kotak $u_0(x) = 1$ pada $[0,1]$ (kipas kiri mengejar kejut kanan); penentuan waktu kejar $t_c$; penyelesaian $\frac{dX}{dt} = \frac{X}{2t}$ untuk memperoleh $X(t) = \sqrt{2t}$ dan tinggi puncak $\sqrt{2/t}$; verifikasi kekekalan luas.</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi kipas-kejut terjadi ketika karakteristik dari kipas ekspansi menyusul sebuah gelombang kejut di depannya dan terus melemahkan amplitudo kejut tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa kotak $u_0(x)=1$ pada $[0,1]$ di Burgers: untuk $0 < t < 2$, kipas $u = x/t$ ($0 \le x \le t$) dan kejut $X(t) = 1 + t/2$. Pertemuan di $t_c = 2, x_c = 2$. Untuk $t > 2$, $\frac{dX}{dt} = \frac{X}{2t}$ dengan $X(2)=2$, menghasilkan $X(t) = \sqrt{2t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek luas pada $t = 8$ untuk pulsa kotak di atas: $X(8) = \sqrt{16} = 4$, tinggi di $X^-$ adalah $u = 4/8 = 0{,}5$. Luas segitiga pada $[0,4]$ adalah $\frac{1}{2} \times 4 \times 0{,}5 = 1$, sama persis dengan luas kotak awal $1 \times 1 = 1$. Latihan: ulangi untuk pulsa kotak tinggi $H = 2$ pada $[0,1]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk Burgers $u_t + u u_x = 0$ dengan satu pulsa positif terisolasi.</p>
  <h4>Keterkaitan</h4><p>Penerapan analitis langsung Bab 10 untuk memahami peluruhan sinyal dan kemacetan.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta integrasi $\frac{dX}{dt} = \frac{X}{2t}$ dari $t=0$ alih-alih dari syarat sambung $(t_c, x_c) = (2, 2)$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan kuasilinier dengan suku sumber linier</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis persaingan antara efek penajaman nonlinier dan efek peluruhan linier pada persamaan $u_t + u u_x + \gamma u = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung syarat ambang batas kemiringan awal agar gelombang kejut gagal terbentuk karena redaman [S3].</p>
  <h4>Poin bahasan</h4><p>Penyelesaian karakteristik $z(t) = u_0(r) e^{-\gamma t}$ dan $x(t) = r + \frac{u_0(r)}{\gamma}(1 - e^{-\gamma t})$; analisis turunan $\frac{\partial x}{\partial r} = 1 + \frac{u_0'(r)}{\gamma}(1 - e^{-\gamma t})$; kriteria global tanpa pecah $u_0'(r) \ge -\gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman kritis penajaman gelombang adalah batas minimum koefisien peluruhan $\gamma_c = -\min_r u_0'(r)$ yang mencegah perpotongan karakteristik selamanya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + u u_x + \gamma u = 0$ ($\gamma > 0$): karakteristik bertemu saat $1 - e^{-\gamma t} = -\frac{\gamma}{u_0'(r)}$. Karena $1 - e^{-\gamma t} \in [0, 1)$, solusi pecah jika dan hanya jika ada $r$ dengan $u_0'(r) < -\gamma$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $u_0(x) = -\tanh x$ (punya minimum kemiringan di $x = 0$ sebesar $\min u_0'(x) = -1$), maka jika $\gamma = 1{,}5 > 1$, gelombang tidak pernah pecah. Jika $\gamma = 0{,}5 < 1$, gelombang pecah saat $1 - e^{-0{,}5 t} = 0{,}5 \implies t_b = 2 \ln 2 \approx 1{,}386$. Latihan: cari $t_b$ jika $\gamma = 0{,}8$ dan $\min u_0' = -1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk redaman linier $\gamma > 0$ konstan; bila $\gamma < 0$ (pertumbuhan), gelombang selalu pecah lebih cepat.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan kuasilinier dengan menghubungkan suku sumber Bab 6 dan waktu pecah Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira keberadaan suku redaman $\gamma > 0$ selalu mencegah pembentukan gelombang kejut berapa pun kecilnya $\gamma$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal cerita rambatan gelombang air dangkal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisis rambatan gelombang banjir dan air dangkal sederhana (aproksimasi gelombang kinematik) ke dalam model PDP orde satu dan menyelesaikannya langkah demi langkah.</p>
  <details>
  <summary><h3>A. Aproksimasi gelombang kinematik pada kanal terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi persamaan Saint-Venant dengan mengabaikan suku inersia dan gradien tekanan sehingga tersisa hukum kekekalan orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan gelombang kinematik $h_t + (q(h))_x = 0$ untuk tinggi muka air kanal terbuka [S3].</p>
  <h4>Poin bahasan</h4><p>Variabel kedalaman air $h(x,t)$ (m) dan debit per satuan lebar $q(h)$ ($\text{m}^2/\text{s}$); hubungan Manning $q(h) = \alpha h^{5/3}$ dengan $\alpha = \frac{\sqrt{S_0}}{n}$; kecepatan gelombang kinematik $c(h) = q'(h) = \frac{5}{3} \alpha h^{2/3}$; perbandingan dengan kecepatan air rata-rata $v = q/h = \alpha h^{2/3}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang kinematik adalah pendekatan aliran air dangkal pada kemiringan kanal seragam $S_0$ ketika gaya gesek dasar tepat menyeimbangkan komponen gravitasi aliran [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\frac{\partial h}{\partial t} + \frac{\partial q(h)}{\partial x} = 0$ dengan $q(h) = \alpha h^m$ ($m = 5/3$ untuk Manning, $m = 3/2$ untuk Chezy), diperoleh $h_t + m \alpha h^{m-1} h_x = 0$. Kecepatan gelombang banjir adalah $c(h) = m v(h)$, lebih cepat daripada partikel air itu sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kanal Manning dengan $\alpha = 1{,}2\text{ m}^{1/3}/\text{s}$ dan kedalaman awal $h = 1$ m: kecepatan air rata-rata adalah $v = 1{,}2$ m/s, sedangkan kecepatan puncak gelombang banjir mencapai $c = \frac{5}{3}(1{,}2) = 2{,}0$ m/s. Latihan: hitung rasio $c/v$ untuk rumus Chezy ($m = 3/2$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi kinematik tidak berlaku pada kanal datar ($S_0 \approx 0$) atau gelombang air pasang yang memiliki pantulan balik kuat ke hulu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hukum kekekalan Bab 7 dengan soal cerita banjir subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan air rata-rata $v(h)$ alih-alih turunan fluks $c(h) = q'(h)$ untuk melacak waktu tiba puncak banjir.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung waktu tiba puncak banjir di stasiun hilir</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kecepatan karakteristik $c(h)$ untuk memprediksi kapan air bah dari pembukaan pintu air tiba di titik pengamatan hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu tiba muka air banjir dan memeriksa apakah puncak sempat membentuk gelombang kejut (bore) [S3].</p>
  <h4>Poin bahasan</h4><p>Pemodelan kenaikan muka air bertahap $h(0,t) = h_0 + \Delta h \sin(\omega t)$ pada batas masuk hulu; pelacakan karakteristik maju $x = c(h(0,\tau))(t - \tau)$; identifikasi kapan karakteristik yang membawa air lebih dalam menyusul air dangkal di depannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tiba karakteristik adalah $t_{\text{tiba}} = \tau + \frac{L}{c(h(0,\tau))}$ untuk elemen muka air yang dilepas dari $x=0$ pada waktu $\tau$ menuju stasiun hilir sejauh $L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $h_t + c(h) h_x = 0$ dengan $c'(h) > 0$, jika debit naik dari $h_1$ ke $h_2$ ($h_2 > h_1$) secara mendadak di $x=0$ pada $t=0$, terbentuk gelombang kejut (kinematic bore) dengan laju $s = \frac{q(h_2) - q(h_1)}{h_2 - h_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kanal Chezy $q(h) = 2 h^{3/2}$, muka air awal $h_1 = 1$ m ($q_1 = 2$) tiba-tiba dinaikkan menjadi $h_2 = 4$ m ($q_2 = 16$). Kecepatan rambat dinding air (bore) adalah $s = \frac{16 - 2}{4 - 1} = \frac{14}{3} \approx 4{,}67$ m/s. Untuk jarak hilir $L = 1.400$ m, dinding air tiba dalam $t = \frac{1400}{14/3} = 300$ detik (5 menit). Latihan: bandingkan dengan $c(1) = 3$ m/s dan $c(4) = 6$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Pada kejadian nyata, efek difusi hidrodinamik melandaikan dinding depan banjir sehingga tinggi loncatan tidak murni vertikal.</p>
  <h4>Keterkaitan</h4><p>Penerapan kondisi Rankine-Hugoniot Bab 7 dan Bab 10 pada hidraulika sungai.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan air dangkal dan air dalam merambat sama cepat sehingga mengabaikan penajaman muka depan banjir.</p>
  </details>
  <details>
  <summary><h3>C. Surutnya air kanal setelah pintu bendung ditutup</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan pengurangan muka air secara mendadak menggunakan solusi kipas ekspansi (wave of recession).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan profil kedalaman air $h(x,t)$ saat pintu bendung di $x=0$ menurunkan debit dari $h_2$ ke $h_1 < h_2$ [S3].</p>
  <h4>Poin bahasan</h4><p>Pembentukan kipas surut antara $c(h_1) t$ dan $c(h_2) t$; perhitungan kedalaman lokal di titik sensor $x = L$; pembandingan waktu surut awal dan waktu surut penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang surut (recession fan) adalah kipas ekspansi yang terjadi ketika air di hulu lebih dangkal (lebih lambat) daripada air di hilir sehingga karakteristik saling menjauh [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $q(h) = 2 h^{3/2}$ dengan $h_L = h_1 < h_R = h_2$, $c(h) = 3 h^{1/2} = x/t \implies h(x,t) = \frac{x^2}{9 t^2}$ pada rentang $3\sqrt{h_1}\,t \le x \le 3\sqrt{h_2}\,t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $h_2 = 4$ m diturunkan ke $h_1 = 1$ m di $x=0$ pada $t=0$, di sensor $x = 300$ m: air mulai surut saat $t_1 = 300/6 = 50$ detik, dan mencapai kedalaman baru $1$ m saat $t_2 = 300/3 = 100$ detik. Pada $t = 75$ detik, kedalaman adalah $h(300,75) = \frac{300^2}{9(75)^2} = \frac{16}{9} \approx 1{,}78$ m. Latihan: hitung kedalaman di $x=300$ m pada $t=60$ detik.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penyimpanan palung sungai atau aliran balik akibat kemiringan negatif lokal.</p>
  <h4>Keterkaitan</h4><p>Penerapan kipas ekspansi Bab 7 dan paralel langsung dengan lampu hijau lalu lintas Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai kecepatan kejut $s$ untuk kasus penurunan muka air ($h_L < h_R$) yang melanggar syarat entropi.</p>
  </details>
  <details>
  <summary><h3>D. Penambahan hujan merata sebagai suku sumber lateral</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan intensitas hujan efektif $r_0$ (m/s) ke dalam persamaan $h_t + q'(h) h_x = r_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem karakteristik dengan suku sumber konstan $r_0$ untuk memprediksi limpasan permukaan [S3].</p>
  <h4>Poin bahasan</h4><p>Penyusunan sistem $\frac{dh}{dt} = r_0$ dan $\frac{dx}{dt} = m \alpha h^{m-1}$; pertumbuhan kedalaman linier sepanjang karakteristik $h(t) = h_0 + r_0 t$; integrasi kurva karakteristik lengkung $x(t)$ akibat pertambahan kedalaman air.</p>
  <h4>Definisi &amp; notasi</h4><p>Limpasan hujan lateral $r_0$ adalah laju penambahan volume air per satuan luas permukaan tanah/kanal per satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $h(0)=0$ di $x=0$, $h(t) = r_0 t$. Substitusi ke $\frac{dx}{dt} = m \alpha (r_0 t)^{m-1}$ menghasilkan $x(t) = \alpha r_0^{m-1} t^m$. Untuk titik pengamatan $x = L$, waktu konsentrasi hujan adalah $t_c = \left(\frac{L}{\alpha r_0^{m-1}}\right)^{1/m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lereng Manning ($m=5/3$) dengan $\alpha = 0{,}5$, $L = 50$ m, dan hujan $r_0 = 10^{-4}$ m/s: $r_0^{2/3} = 2{,}154 \times 10^{-3}$, sehingga $t_c = \left(\frac{50}{0{,}5 \times 2{,}154 \times 10^{-3}}\right)^{3/5} \approx 624$ detik (10,4 menit). Latihan: hitung perubahan $t_c$ jika intensitas hujan $r_0$ naik dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk hujan seragam konstan tanpa infiltrasi tanah.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan suku sumber Bab 6 dengan gelombang kinematik subbab pertama.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan kecepatan $c(h(t))$ saat kedalaman air bertambah akibat hujan.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi satuan dan verifikasi dimensi hidraulika</h3></summary>
  <p><strong>Catatan:</strong> Memastikan konsistensi dimensi SI di seluruh persamaan gelombang kinematik dan hukum kekekalan air dangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit dimensi rumus $q(h)$, $c(h)$, dan $s$ agar bebas kesalahan konversi satuan [S3].</p>
  <h4>Poin bahasan</h4><p>Dimensi $[h]=\text{L}$, $[q]=\text{L}^2\text{T}^{-1}$, $[c]=[s]=\text{LT}^{-1}$, $[r_0]=\text{LT}^{-1}$; pemeriksaan homogenitas dimensi pada koefisien Manning $\alpha$; konversi mm/jam ke m/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan konsistensi dimensi adalah verifikasi bahwa seluruh suku yang dijumlahkan atau disamakan dalam PDP memiliki eksponen satuan panjang ($\text{L}$) dan waktu ($\text{T}$) yang identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: $[h_t] = \text{L}\text{T}^{-1}$; $[q_x] = (\text{L}^2\text{T}^{-1})/\text{L} = \text{L}\text{T}^{-1}$; $[s] = [q]/[h] = (\text{L}^2\text{T}^{-1})/\text{L} = \text{L}\text{T}^{-1}$. Semuanya cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi intensitas hujan $36$ mm/jam ke SI: $36 \times 10^{-3}$ m dibagi $3.600$ s $= 10^{-5}$ m/s. Kesalahan tidak mengonversi jam ke detik memicu galat waktu tiba sebesar faktor lebih dari 100. Latihan: cek dimensi konstanta $\alpha$ pada rumus $q = \alpha h^{5/3}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada satuan SI (meter, detik); konversi ke satuan imperial tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Standar kendali mutu fisika/teknik yang menyempurnakan soal cerita Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kedalaman dalam sentimeter dengan jarak stasiun dalam kilometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir bentuk profil</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi geometris untuk membaca evolusi bentuk profil gelombang $u(x,t)$ secara kualitatif langsung dari peta karakteristik dan grafik $u_0(x)$ tanpa menyelesaikan persamaan secara aljabar penuh.</p>
  <details>
  <summary><h3>A. Membaca pergeseran, penajaman, dan pelebaran dari $u_0(x)$</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi segmen kurva awal yang akan menajam menuju kejut dan segmen yang akan meregang membentuk kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menandai zona kompresi ($c' < 0$) dan zona ekspansi ($c' > 0$) pada sebarang grafik $u_0(x)$ [S3].</p>
  <h4>Poin bahasan</h4><p>Aturan cepat untuk fluks konveks ($f'' > 0$): lereng turun ($u_0' < 0$) menajam, lereng naik ($u_0' > 0$) melandai; aturan terbalik untuk fluks konkaf ($f'' < 0$); pelacakan posisi puncak maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona kompresi adalah selang $x$ tempat karakteristik saling mendekat ($\frac{d}{dx} c(u_0(x)) < 0$); zona ekspansi adalah selang tempat karakteristik saling menjauh ($\frac{d}{dx} c(u_0(x)) > 0$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup uji tanda $c'(x) = f''(u_0(x)) u_0'(x)$: bila negatif, kurva makin curam dan berpotensi membentuk kejut; bila positif, kurva makin landai dan stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pulsa lonceng $u_0(x) = e^{-x^2}$ pada Burgers ($f'' = 1 > 0$): sisi belakang ($x < 0$) melandai karena $u_0' > 0$, sedangkan sisi depan ($x > 0$) menajam karena $u_0' < 0$. Hasilnya gelombang miring ke kanan seperti ombak yang hendak pecah. Latihan: sketsa arah kemiringan pulsa yang sama pada $u_t - u u_x = 0$.</p>
  <h4>Batas Cakupan</h4><p>Taksiran kualitatif tidak menggantikan perhitungan eksak $t_b$ dan $s$ saat nilai numerik dibutuhkan.</p>
  <h4>Keterkaitan</h4><p>Menyintesis insting visual dari Bab 7, Bab 10, dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak pulsa pada fluks konkaf selalu miring ke depan (kanan); pada lalu lintas, kepadatan tinggi justru miring ke belakang (kiri).</p>
  </details>
  <details>
  <summary><h3>B. Menggambar profil solusi dari diagram karakteristik $(x,t)$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan irisan garis horizontal $t = t_k$ pada bidang $(x,t)$ untuk merekonstruksi grafik $u(x, t_k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak kurva profil spasial $u(x, t_k)$ secara manual dari sekelompok garis karakteristik berlabel nilai $u$ [S3].</p>
  <h4>Poin bahasan</h4><p>Teknik garis potong horizontal pada waktu $t_1, t_2, t_3$; pemindahan nilai label $u$ ke sumbu vertikal di posisi potong $x$; mengenali munculnya lompatan vertikal di tempat berkas garis karakteristik menyatu pada satu kurva kejut.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan waktu tetap (time slice) adalah kurva penampang $x \mapsto u(x, t^*)$ yang diperoleh dengan membaca nilai $u$ sepanjang garis horizontal $t = t^*$ pada diagram karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap garis karakteristik $k$ berlabel nilai $u_k$ yang memotong garis $t = t^*$ di posisi $x_k$, plot titik $(x_k, u_k)$ lalu hubungkan secara kontinu kecuali saat melintasi garis kejut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika karakteristik berlabel $u=0$ melalui $(0,0)$ menuju $(0,2)$, dan karakteristik $u=2$ melalui $(0,0)$ menuju $(4,2)$, maka irisan di $t^*=2$ menghubungkan $(0,0)$ ke $(4,2)$ berupa garis miring naik (kipas ekspansi). Latihan: sketsa irisan di $t=1$ dan $t=3$ untuk garis-garis tersebut.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan densitas garis karakteristik yang cukup rapat agar lengkungan nonlinier terlihat akurat.</p>
  <h4>Keterkaitan</h4><p>Keterampilan visual utama yang digunakan dalam menganalisis siklus lampu lalu lintas Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis vertikal pada kipas ekspansi atau menggambar garis miring melandai pada tempat dua karakteristik bertemu.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir perilaku asimtotik gelombang-N (N-wave)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan profil bentuk-N universal sebagai batas waktu besar ($t \to \infty$) dari sebarang data awal berintegral terbatas dengan tanda positif dan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pembentukan profil gelombang-N dengan dua kejut tepi dan lereng linier $x/t$ di tengah [S3].</p>
  <h4>Poin bahasan</h4><p>Peluruhan informasi rinci bentuk awal $u_0(x)$; dua besaran kekal utama $p = -\inf \int_{-\infty}^x u_0$ dan $q = \sup \int_x^\infty u_0$; hukum pelebaran tepi $O(\sqrt{t})$ dan peluruhan tinggi $O(t^{-1/2})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang-N (N-wave) adalah profil asimtotik persamaan Burgers inviskid berbentuk $u(x,t) \approx x/t$ pada $-\sqrt{2pt} < x < \sqrt{2qt}$ dan $0$ di luar itu untuk $t$ sangat besar [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_0(x)$ bertanda positif di kanan dan negatif di kiri dengan luas positif $A_+$ dan negatif $-A_-$: kejut kanan berada di $X_+(t) \approx \sqrt{2 A_+ t}$ dan kejut kiri di $X_-(t) \approx -\sqrt{2 A_- t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pulsa suara mirip $u_0(x) = \sin x$ pada $[-\pi, \pi]$ memiliki $A_+ = A_- = 2$. Untuk waktu besar, dua gelombang kejut merambat di $X_\pm(t) \approx \pm 2\sqrt{t}$ dengan tinggi loncatan $\frac{2}{\sqrt{t}}$. Latihan: cek luas segitiga kanan $\frac{1}{2} X_+ (X_+/t) = A_+$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk data awal dengan penyangga kompak (bernilai nol di luar interval terbatas) pada Burgers tanpa viskositas.</p>
  <h4>Keterkaitan</h4><p>Menyintesis evolusi pulsa segitiga dan penggabungan kejut Bab 10 ke gambaran jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pulsa berbeda bentuk awal selalu terlihat berbeda untuk $t \to \infty$; keduanya runtuh ke gelombang-N yang sama bila $A_+$ dan $A_-$ sama.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir profil dengan efek peluruhan dan batas domain</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan bagaimana suku redaman $-\gamma u$ dan syarat batas masuk mengubah bentuk profil terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penyusutan amplitudo eksponensial tanpa pelebaran versus peluruhan akibat penyebaran karakteristik [S3].</p>
  <h4>Poin bahasan</h4><p>Pengaruh $e^{-\gamma t}$ pada tinggi puncak; perbandingan laju peluruhan eksponensial ($u_t + c u_x = -\gamma u$) terhadap laju peluruhan aljabar $t^{-1/2}$ pada gelombang kejut Burgers; efek pemotongan profil di batas keluar.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluruhan eksponensial terjadi akibat suku sumber disipatif lokal $-\gamma u$, sedangkan peluruhan geometris/nonlinier terjadi akibat penyebaran kipas ekspansi yang menjaga luas total tetap konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $u_t + c u_x = -\gamma u$, luas total $\int u\,dx$ menyusut mengikuti $e^{-\gamma t}$. Untuk Burgers homogen $u_t + u u_x = 0$, luas total tetap konstan sementara tinggi puncak turun sebagai $O(t^{-1/2})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua profil sama-sama dimulai dari tinggi $1$ pada $t=0$, model redaman $\gamma = 0{,}5$ menurunkan tinggi menjadi $e^{-5} \approx 0{,}0067$ pada $t=10$, sedangkan pulsa kotak Burgers masih setinggi $\sqrt{2/10} \approx 0{,}447$. Latihan: mengapa kedua kurva sangat berbeda sifat jangka panjangnya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas difusi viskositas orde dua $\nu u_{xx}$ yang melembutkan sudut tajam gelombang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis suku sumber Bab 14 dan Bab 15 dalam sudut pandang visual.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluruhan puncak pada persamaan Burgers murni menghilangkan total massa/momentum gelombang.</p>
  </details>
  <details>
  <summary><h3>E. Uji kewajaran fisis profil taksiran</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa tiga detik untuk menguji apakah sketsa profil gelombang masuk akal secara matematis dan fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan minimal empat jenis kesalahan sketsa (multi-nilai, melanggar konservasi luas, arah salah, kejut entropi negatif) [S3].</p>
  <h4>Poin bahasan</h4><p>Uji tunggal nilai (vertical line test); uji kekekalan luas integral; uji tanda arah pergeseran puncak; uji arah masuk karakteristik pada garis lompatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit visual profil adalah pemeriksaan cepat kelayakan solusi gambar berdasarkan prinsip dasar fungsi, kekekalan, dan kausalitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 4 langkah: (1) Apakah setiap $x$ hanya punya satu nilai $u$? (2) Apakah luas di bawah kurva tetap sama (untuk hukum kekekalan homogen)? (3) Apakah segmen tergeser ke arah $c(u)$? (4) Apakah setiap lompatan memenuhi syarat Lax?</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sketsa menunjukkan pulsa positif Burgers bergeser ke kiri dan menyusut luasnya menjadi setengah tanpa suku redaman. Audit visual langsung menolak sketsa tersebut karena melanggar poin (2) dan (3). Latihan: audit sketsa pulsa segitiga yang meluncur ke kanan dengan puncak semakin tinggi.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk deteksi kesalahan kasar kualitatif; tidak menggantikan bukti analitis.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan audit kesalahan Bab 13 menjelang kajian kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa apakah bentuk gambar terlihat rapi tanpa menguji kekekalan luas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus aliran lalu lintas satu jalur</h2></summary>
<p><strong>Catatan:</strong> Bab puncak terpadu ini menerapkan seluruh konsep buku (karakteristik, hukum kekekalan, kipas ekspansi, gelombang kejut, penggabungan kejut, dan profil) pada satu studi kasus lengkap persimpangan berlampu merah-hijau dan zona hambatan jalan tol.</p>
  <details>
  <summary><h3>A. Definisi kasus, parameter jalan, dan diagram fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter terukur segmen jalan satu jalur sepanjang 2 km dengan satu lampu lalu lintas di $x=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan model matematis LWR lengkap beserta seluruh nilai parameter dan syarat batas operasional [S3].</p>
  <h4>Poin bahasan</h4><p>Parameter: $v_{\max} = 72$ km/jam ($20$ m/s), $\rho_{\max} = 160$ kend/km ($0{,}16$ kend/m); fluks Greenshields $q(\rho) = 20 \rho (1 - \rho/0{,}16)$ kend/s; kapasitas $q_{\max} = 0{,}8$ kend/s ($2.880$ kend/jam); kepadatan datang $\rho_L = 0{,}04$ kend/m ($40$ kend/km).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas jenuh (saturation flow) adalah arus maksimum $q_{\max} = \frac{1}{4} v_{\max} \rho_{\max}$ yang dapat dilepas di garis henti selama fase hijau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Satuan konsisten (meter dan detik): $c(\rho) = q'(\rho) = 20(1 - 2\rho/0{,}16) = 20 - 250 \rho$ m/s. Untuk $\rho_L = 0{,}04$ kend/m, arus datang $q_L = 20(0{,}04)(0{,}75) = 0{,}6$ kend/s ($2.160$ kend/jam) dan kecepatan datang $v_L = 15$ m/s ($54$ km/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek rezim lalu lintas datang: karena $\rho_L = 0{,}04 < \rho_c = 0{,}08$ kend/m, maka $c(\rho_L) = 20 - 250(0{,}04) = +10$ m/s (rezim arus bebas). Latihan: hitung arus datang jika $\rho_L = 0{,}06$ kend/m.</p>
  <h4>Batas Cakupan</h4><p>Satu jalur tanpa bahu jalan, tanpa kendaraan menyalip, dan tanpa pintu keluar/masuk di segmen tinjauan.</p>
  <h4>Keterkaitan</h4><p>Menyambung model dasar Bab 11 ke perhitungan siklus penuh pada subbab-subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan km/jam dengan meter dan detik saat menghitung posisi kejut $X(t)$.</p>
  </details>
  <details>
  <summary><h3>B. Fase lampu merah ($0 \le t \le 40$ s): pembentukan antrean</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan kejut belakang antrean, panjang maksimum antrean, dan jumlah kendaraan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan bidang $(x,t)$ selama fase merah dan menentukan panjang antrean pada $t = 40$ s [S3].</p>
  <h4>Poin bahasan</h4><p>Kondisi $x=0$ disetel $\rho = \rho_{\max} = 0{,}16$ selama $40$ detik; kecepatan kejut $s_1 = -v_{\max} \rho_L/\rho_{\max}$; posisi ujung antrean $X(40)$; total kendaraan terhenti $N = q_L \times 40$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pertumbuhan antrean selama lampu merah ditentukan oleh besarnya kecepatan kejut negatif $|s_1|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$s_1 = \frac{0 - q_L}{\rho_{\max} - \rho_L} = \frac{-0{,}6}{0{,}16 - 0{,}04} = -5$ m/s ($-18$ km/jam). Maka $X(t) = -5 t$ untuk $0 \le t \le 40$ s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada saat lampu berubah hijau ($t = 40$ s), ujung belakang antrean berada di $X(40) = -200$ m. Jumlah kendaraan yang mengantre adalah $N = 200 \times 0{,}16 = 32$ kendaraan. Verifikasi arus datang: dalam 40 s tiba $40 \times 0{,}6 = 24$ kendaraan, ditambah 8 kendaraan yang semula sudah menempati segmen $[-200, 0]$ ($200 \times 0{,}04 = 8$), total $= 32$ kendaraan. Latihan: berapa panjang antrean jika fase merah diperpanjang menjadi 60 s?</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan laju kedatangan $\rho_L$ konstan sebelum dan selama fase merah.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan kondisi awal bagi fase lampu hijau subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah mobil berhenti sama dengan $q_L \times 40 = 24$ tanpa menambahkan 8 mobil yang sebelumnya sudah berada di ruang $[-200, 0]$.</p>
  </details>
  <details>
  <summary><h3>C. Fase lampu hijau awal ($40 < t \le 53{,}3$ s): kipas bertemu kejut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perambatan kipas penguraian dari $(0, 40)$ dan menemukan titik kejar $(t_c, x_c)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan secara eksak saat kipas hijau menyentuh ujung belakang antrean merah [S3].</p>
  <h4>Poin bahasan</h4><p>Gelombang start-up paling belakang merambat mundur di $x_g(t) = -20(t - 40)$; perpotongan dengan $X(t) = -5 t$; verifikasi bahwa pada $t_c$, seluruh kendaraan di antrean sudah mulai bergerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi antrean berhenti total (stopped queue lifetime) adalah selang waktu dari lampu hijau menyala hingga mobil paling belakang mulai melaju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $-20(t_c - 40) = -5 t_c \implies 15 t_c = 800 \implies t_c = \frac{160}{3} \approx 53{,}33$ s, pada posisi $x_c = -5(53{,}33) = -266{,}67$ m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $t = 53{,}33$ s, jarak antrean terjauh mencapai $266{,}67$ m di belakang lampu lalu lintas meskipun lampu sudah hijau selama $13{,}33$ detik. Ini menjelaskan pengalaman nyata pengemudi yang masih berhenti sejenak setelah lampu hijau menyala. Latihan: berapa mobil total yang terdampak antara $x = -266{,}67$ dan $0$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan jeda reaksi pengemudi antar-mobil (biasanya sekitar 1 detik per mobil).</p>
  <h4>Keterkaitan</h4><p>Memperpanjang titik kejar Bab 11 dengan data numerik terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $t_c$ menggunakan jarak tetap $200$ m ($200/20 = 10$ s) padahal selama 10 detik itu antrean masih terus bertambah mundur.</p>
  </details>
  <details>
  <summary><h3>D. Lintasan kejut lengkung setelah $t_c$ dan peluruhan antrean</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDB lintasan kejut $X(t)$ saat bagian kiri bertemu arus datang $\rho_L$ dan bagian kanan bertemu kipas hijau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan PDB orde satu untuk menentukan lintasan $X(t)$ dan waktu saat ekor antrean melewati garis henti $x=0$ [S3].</p>
  <h4>Poin bahasan</h4><p>Di kanan kejut: kepadatan dari kipas $\rho_R(x,t) = 0{,}08\left(1 - \frac{x}{20(t-40)}\right)$; kecepatan kejut Rankine-Hugoniot Greenshields $s = v_{\max}(1 - \frac{\rho_L + \rho_R}{\rho_{\max}})$; integrasi PDB linier; waktu pembersihan total $t_{\text{bersih}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan kejut Greenshields antara dua keadaan $(\rho_L, \rho_R)$ adalah $X'(t) = v_{\max}\left(1 - \frac{\rho_L + \rho_R}{\rho_{\max}}\right)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\rho_L/\rho_{\max} = 1/4$ dan $\rho_R/\rho_{\max} = \frac{1}{2} - \frac{X}{40(t-40)}$ ke rumus kejut: $X'(t) = 20\left(\frac{1}{4} + \frac{X}{40(t-40)}\right) = 5 + \frac{X}{2(t-40)}$. Tetapkan $\tau = t - 40$, sehingga $X'(\tau) - \frac{1}{2\tau} X = 5$. Dengan $X(40/3) = -800/3$, diperoleh solusi $X(\tau) = 10\tau - C\sqrt{\tau}$ dengan $C = 20\sqrt{30} \approx 109{,}54$ (cek: $10(40/3) - C\sqrt{40/3} = -800/3 \implies C\sqrt{40/3} = 400 \implies C = 20\sqrt{30}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Antrean mencapai garis henti ($X = 0$) ketika $10\tau = 20\sqrt{30}\sqrt{\tau} \implies \sqrt{\tau} = 2\sqrt{30} \implies \tau = 120$ s, yaitu pada $t = 40 + 120 = 160$ detik. Selama $120$ detik fase hijau, antrean telah benar-benar terurai melewati persimpangan. Latihan: periksa apakah pada $\tau = 120$ s benar berlaku $X'(\tau) > 0$ (gelombang mulai bergerak maju melewati lampu).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk satu siklus merah-hijau terisolasi; tidak memperhitungkan siklus lampu merah berikutnya.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan analitis dari seluruh metode karakteristik kuasilinier buku ini.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa untuk $\tau$ kecil setelah $t_c$, nilai $X'(\tau)$ masih negatif sehingga ekor antrean sempat mundur lebih jauh dari $-266{,}67$ m sebelum berbalik maju.</p>
  </details>
  <details>
  <summary><h3>E. Rekapitulasi kapasitas dan optimasi durasi hijau</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arus total datang vs arus lepas untuk merancang durasi minimum lampu hijau agar antrean tidak menumpuk antar-siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rasio hijau minimum $T_g / (T_r + T_g) \ge q_L / q_{\max}$ dari hukum kekekalan kendaraan [S3].</p>
  <h4>Poin bahasan</h4><p>Neraca kendaraan satu siklus $T_r + T_g$: kedatangan $q_L(T_r + T_g)$ versus kapasitas maksimum lepas $q_{\max} T_g$; verifikasi hasil kasus ($T_r = 40$ s, $q_L = 0{,}6$, $q_{\max} = 0{,}8$ memberi $T_g \ge 120$ s); implikasi kejenuhan (oversaturation).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kestabilan siklus persimpangan adalah kondisi agar antrean yang terbentuk selama merah dapat terurai sepenuhnya sebelum lampu merah berikutnya menyala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setarakan kendaraan masuk dan keluar satu siklus: $q_L (T_r + T_g) = q_{\max} T_g \implies T_g = \frac{q_L}{q_{\max} - q_L} T_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $q_L = 0{,}6$ kend/s, $q_{\max} = 0{,}8$ kend/s, dan $T_r = 40$ s: $T_g = \frac{0{,}6}{0{,}8 - 0{,}6} (40) = 3 \times 40 = 120$ detik. Angka ini cocok secara eksak dengan hasil penyelesaian PDB lintasan kejut $\tau = 120$ s pada subbab sebelumnya. Latihan: hitung $T_g$ minimum jika $q_L$ turun menjadi $0{,}4$ kend/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan fluktuasi acak kedatangan kendaraan (teori antrean Poisson).</p>
  <h4>Keterkaitan</h4><p>Validasi silang paling elegan antara metode karakteristik (PDB $X(\tau)$) dan prinsip kekekalan global.</p>
  <h4>Kesalahan umum</h4><p>Menentukan durasi hijau lebih pendek dari 120 s pada tingkat arus $0{,}6$ kend/s, yang menyebabkan ekor antrean bertambah panjang tanpa batas dari satu siklus ke siklus berikutnya.</p>
  </details>
  <details>
  <summary><h3>F. Sintesis keterbatasan model LWR dan arah pengembangan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara kritis kelebihan serta kelemahan model PDP orde satu dalam rekayasa transportasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan keterbatasan fisik model LWR dan menyebutkan kelas model lanjut yang mengatasi tiap keterbatasan [S3].</p>
  <h4>Poin bahasan</h4><p>Percepatan tak hingga pada diskontinuitas kejut; ketiadaan waktu reaksi pengemudi; ketiadaan ketidakstabilan gelombang berhenti-jalan (stop-and-go waves); arah lanjut ke model orde dua (Payne-Whitham, Aw-Rascle-Zhang) dan skema numerik Godunov/Cell Transmission Model.</p>
  <h4>Definisi &amp; notasi</h4><p>Cell Transmission Model (CTM) adalah diskretisasi beda hingga orde satu berbasis hukum kekekalan dari model LWR yang dipakai luas dalam simulasi lalu lintas perkotaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kajian numerik CTM, langkah ruang $\Delta x$ dan waktu $\Delta t$ wajib memenuhi syarat stabilitas Courant-Friedrichs-Lewy (CFL): $v_{\max} \frac{\Delta t}{\Delta x} \le 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $v_{\max} = 20$ m/s dan panjang sel $\Delta x = 100$ m, langkah waktu maksimum yang stabil adalah $\Delta t \le 5$ detik. Latihan: mengapa model LWR murni tidak dapat memunculkan gelombang hantu (phantom traffic jam) dari kondisi kepadatan seragam tanpa gangguan eksternal?</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi peta orientasi ke model lanjut tanpa menurunkan sistem Aw-Rascle-Zhang.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian kasus terapan Bab 18 sebelum masuk ke daftar periksa induk Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil simulasi LWR sudah akurat untuk memodelkan perilaku menyalip dan pengereman mendadak di jalan multi-lajur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Daftar Periksa Induk dan Jembatan ke Buku 34</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyediakan daftar periksa penguasaan seluruh kompetensi PDP orde satu dan membangun jembatan konseptual menuju persamaan gelombang orde dua pada Buku 34.</p>
  <details>
  <summary><h3>A. Daftar periksa penguasaan PDP linier dan semilinier</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesiapan pembaca dalam menyelesaikan persamaan transpor, koefisien variabel, dan masalah Cauchy kurva umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi penguasaan teknis seluruh materi Bab 1 sampai Bab 6 dan Bab 14 sebelum lanjut ke tingkat berikutnya [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mampu menuliskan sistem karakteristik $(a,b,c)$; mampu membedakan integral pertama dan konstanta; mampu menguji transversalitas $J(r,0) \neq 0$; mampu menerapkan Duhamel untuk suku pemaksa; mampu menentukan domain inflow/outflow.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesiapan operasional berarti pembaca mampu menyelesaikan soal baku tanpa melihat contoh dan selalu memverifikasi substitusi serta domain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat mandiri: selesaikan $u_x + 2x u_y + u = 0$ dengan $u(0,y) = y$. Kunci hasil: $u(x,y) = (y - x^2) e^{-x}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa kunci di atas: $u_x = -2x e^{-x} - (y-x^2)e^{-x}$, $2x u_y = 2x e^{-x}$, $u = (y-x^2)e^{-x}$, jumlahnya tepat $0$, dan $u(0,y) = y$. Latihan: ulangi uji mandiri untuk $u_t + 3 u_x = 6$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menilai kompetensi PDP orde satu dua peubah bebas.</p>
  <h4>Keterkaitan</h4><p>Menyambung seluruh materi Bab 1 sampai Bab 6, Bab 9, Bab 12, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke persamaan gelombang orde dua tanpa mantap membedakan kurva karakteristik dan arah rambatan.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa penguasaan PDP kuasilinier dan kejut</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi pemahaman hukum kekekalan, waktu pecah gelombang, kipas ekspansi, Rankine-Hugoniot, dan syarat Lax.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit kemampuan dirinya sendiri pada seluruh kompetensi Bab 7, 10, 11, 15, dan 18 [S3].</p>
  <h4>Poin bahasan</h4><p>Mampu membedakan bentuk hukum kekekalan vs kuasilinier; mampu menghitung $t_b$; mampu menyusun kipas ekspansi untuk fluks konveks/konkaf; mampu menghitung $s = [f]/[u]$; mampu memverifikasi syarat entropi Lax.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan hukum kekekalan skalar mensyaratkan kemampuan beralih secara mulus antara solusi klasik (sebelum $t_b$) dan solusi lemah entropi (setelah $t_b$ atau pada data Riemann).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: pada Burgers $u_t + u u_x = 0$, bandingkan solusi Riemann $(u_L, u_R) = (3,1)$ (kejut $s=2$) dengan $(u_L, u_R) = (1,3)$ (kipas $x/t$ pada $t \le x \le 3t$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pastikan dapat membuktikan mengapa untuk $u_t + (u^2)_x = 0$ dengan $u_L = 2, u_R = 0$, kecepatan kejut adalah $s = 2$ (bukan $1$) dan memenuhi Lax $f'(2)=4 > 2 > f'(0)=0$. Latihan: buat soal tandingan sendiri untuk fluks konkaf.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada hukum kekekalan skalar 1D; sistem hiperbolik 2x2 dibahas di buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Merangkum inti lanjutan dari Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Hanya menghafal rumus Burgers tanpa memahami penurunan bentuk integral Rankine-Hugoniot.</p>
  </details>
  <details>
  <summary><h3>C. Audit kesiapan notasi, domain, dan validasi solusi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar kebiasaan verifikasi akhir yang wajib dibawa ke seluruh buku PDP berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan protokol verifikasi empat lapis pada setiap soal PDP yang dikerjakannya [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Lapis 1: Substitusi turunan parsial ke PDP. Lapis 2: Uji kecocokan syarat awal dan batas. Lapis 3: Verifikasi domain keabsahan dan tanda. Lapis 4: Uji dimensi dan kewajaran fisis.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol verifikasi empat lapis adalah rutinitas kendali mutu mandiri untuk menangkap kesalahan aljabar, tanda, dan domain sebelum menarik kesimpulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap jawaban $u(x,t)$, hitung ulang $u_t$ dan $u_x$, cek selisih ruas kiri minus ruas kanan $= 0$, lalu evaluasi batas $t \to 0^+$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada solusi lalu lintas Bab 18, kecocokan antara solusi PDB $X(\tau)=0$ pada $\tau = 120$ s dan neraca siklus $T_g = 120$ s adalah contoh nyata verifikasi silang yang kuat. Latihan: terapkan protokol 4 lapis pada salah satu soal Bab 14.</p>
  <h4>Batas Cakupan</h4><p>Protokol manual tidak menggantikan uji numerik untuk PDP non-elementer.</p>
  <h4>Keterkaitan</h4><p>Mengikat Bab 13 (kesalahan umum) dengan disiplin verifikasi Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Berhenti bekerja segera setelah menemukan bentuk tertutup tanpa menguji syarat awal $t=0$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan PDP orde satu dengan persamaan gelombang orde dua</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana faktorisasi operator d'Alembert $(\partial_t - c\partial_x)(\partial_t + c\partial_x) u = 0$ menghubungkan Buku 33 ke Buku 34.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan solusi d'Alembert sebagai dua langkah berurutan persamaan transpor orde satu [S3].</p>
  <h4>Poin bahasan</h4><p>Faktorisasi operator $u_{tt} - c^2 u_{xx} = 0$; pemisahan peubah $v = u_t + c u_x$; penyelesaian dua sistem karakteristik berlawanan arah ($x - ct$ dan $x + ct$); perubahan daerah ketergantungan dari satu titik menjadi selang $[x - ct, x + ct]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan gelombang 1D $u_{tt} - c^2 u_{xx} = 0$ adalah PDP hiperbolik orde dua dengan dua keluarga karakteristik: maju ($x - ct = C_1$) dan mundur ($x + ct = C_2$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan $v = u_t + c u_x$, maka $v_t - c v_x = 0 \implies v(x,t) = h(x + ct)$. Kemudian selesaikan $u_t + c u_x = h(x + ct)$ dengan metode karakteristik Bab 4 untuk memperoleh bentuk umum $u(x,t) = F(x - ct) + G(x + ct)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $u_{tt} - 9 u_{xx} = 0$, dua karakteristiknya adalah $x - 3t = C_1$ dan $x + 3t = C_2$. Sebuah gangguan di $(0,0)$ kini memengaruhi seluruh pita segitiga $|x| \le 3t$, berbeda dari satu garis pada transpor orde satu. Latihan: faktorkan $u_{tt} - 4 u_{xx} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lengkap rumus d'Alembert dengan syarat awal $(u_0, v_0)$ dan refleksi dinding dibahas tuntas pada Buku 34.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 1 Buku 34 (Persamaan Gelombang Orde Dua) [S3].</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan gelombang hanya punya satu arah rambatan sehingga melupakan salah satu fungsi $F$ atau $G$.</p>
  </details>
  <details>
  <summary><h3>E. Peta keterhubungan ke Buku 32, 34, 35, dan 36</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 33 secara tepat di dalam arsitektur cabang Pengantar Persamaan Diferensial Parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan prasyarat dari Buku 32 serta arah studi lanjutan menuju Buku 34, 35, dan 36 [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Dari Buku 32: klasifikasi PDP dan pemodelan fisis. Ke Buku 34: persamaan gelombang orde dua dan rumus d'Alembert. Ke Buku 35: pemisahan variabel dan masalah nilai batas. Ke Buku 36: transformasi Fourier/Laplace pada PDP.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta seri buku adalah panduan alur belajar berjenjang di dalam cabang Pengantar Persamaan Diferensial Parsial agar pembaca tidak melompati prasyarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur rekomendasi: Buku 32 (formulasi dan klasifikasi) $\to$ Buku 33 (orde satu dan karakteristik) $\to$ Buku 34 (gelombang orde dua) $\to$ Buku 35 (pemisahan variabel) $\to$ Buku 36 (metode transformasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat nanti mempelajari persamaan difusi dan gelombang pada Buku 35, intuisi kecepatan rambat berhingga dari Buku 33 membantu membedakan sifat gelombang (hiperbolik) dari sifat difusi (parabolik). Latihan: tinjau kembali tabel perbandingan tiga tipe PDP dari Buku 32.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan silabus terperinci buku-buku lain.</p>
  <h4>Keterkaitan</h4><p>Menutup kesatuan struktur cabang Pengantar Persamaan Diferensial Parsial.</p>
  <h4>Kesalahan umum</h4><p>Langsung melompat ke pemisahan variabel Buku 35 tanpa memahami konsep domain penentuan dan karakteristik hiperbolik.</p>
  </details>
  <details>
  <summary><h3>F. Referensi lanjutan dan latihan sintesis lintas topik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan satu soal sintesis menyeluruh dan rujukan bacaan mendalam bagi pembaca yang ingin melanjutkan ke analisis PDP lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber primer utama dan menguji diri dengan satu soal sintesis berintegrasi penuh [S1][S2][S3].</p>
  <h4>Poin bahasan</h4><p>Bacaan lanjut pada buku Strauss (2008) bab gelombang dan karakteristik [S3], Boyce-DiPrima-Meade (2021) pengantar PDP [S1], dan Zill (2018) pengantar masalah nilai batas [S2]; satu soal integrasi yang menggabungkan klasifikasi, karakteristik, waktu pecah, dan batas domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Soal sintesis adalah soal penutup yang memadukan tiga atau lebih sub-kompetensi dari bab-bab berbeda dalam satu konteks masalah tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Soal sintesis: diberikan $u_t + u u_x = 0$ pada $x \in \mathbb{R}, t > 0$ dengan $u_0(x) = 2$ ($x < 0$), $2 - x$ ($0 \le x \le 2$), dan $0$ ($x > 2$). (a) Tentukan $t_b$ dan $x_b$. (b) Tentukan kecepatan kejut $s$ dan posisinya $X(t)$ untuk $t > t_b$. (c) Gambarkan profil di $t = 0, 0{,}5, 1, 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci ringkas soal sintesis: (a) $u_0' = -1$ pada $[0,2]$, jadi $t_b = 1$ dan seluruh segmen miring bertemu tepat di satu titik fokus $(x_b, t_b) = (2, 1)$ (cek: dari $r=0$, $0 + 2(1) = 2$; dari $r=2$, $2 + 0(1) = 2$). (b) Untuk $t > 1$, terbentuk kejut Riemann $(2,0)$ dengan $s = 1$ dan $X(t) = 2 + (t - 1) = t + 1$. Latihan: cek kekekalan luas antara $t=0$ dan $t=2$ pada selang $[0,4]$.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan lanjut ke teori distribusi Sobolev atau hukum kekekalan sistem hiperbolik memerlukan buku teks tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab Blueprint Buku 33 secara utuh dan terukur.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan fakta bahwa seluruh garis karakteristik dari segmen miring $[0,2]$ bertemu tepat pada satu titik tunggal $(2,1)$.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>[S1] Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-12). Wiley. ISBN 978-1-119-77767-0. <a href="https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150">https://www.wiley.com/en-us/elementary-differential-equations-and-boundary-value-problems-12th-edition-p-9781119777670R150</a></li>
<li>[S2] Zill, D. G. (2018). <em>Differential Equations with Boundary-Value Problems</em> (ed. ke-9). Cengage Learning. ISBN 978-1-337-63251-5. <a href="https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061">https://www.vitalsource.com/en-uk/products/differential-equations-with-boundary-value-dennis-g-zill-v9781337515061</a></li>
<li>[S3] Strauss, W. A. (2008). <em>Partial Differential Equations: An Introduction</em> (ed. ke-2). Wiley. ISBN 978-0-470-05456-7. <a href="https://www.wiley.com/en-us/partial-differential-equations-an-introduction-2nd-edition-p-9780470054567">https://www.wiley.com/en-us/partial-differential-equations-an-introduction-2nd-edition-p-9780470054567</a></li>
</ul>
