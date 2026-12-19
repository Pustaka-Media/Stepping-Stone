<h1>Metode Khusus dan Solusi Eksak Persamaan Orde Satu</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 09. Persamaan Diferensial | <strong>Rumpun:</strong> 01. Teori Keberadaan dan Metode Lanjutan Orde Satu | <strong>Berkas:</strong> Blueprint Buku 01.md</p>

<p><strong>Batas Cakupan:</strong> metode khusus persamaan diferensial orde satu (substitusi homogen, persamaan eksak, faktor integrasi satu peubah dan umum, Bernoulli, Riccati, Clairaut, Lagrange/d'Alembert, solusi singular, koefisien hampir-homogen, serta lintasan ortogonal); teori keberadaan serta keunikan menjadi milik Buku 02, pengantar formulasi serta model dasar menjadi milik cabang Calculus Buku 35, dan metode numerik penyelesaiannya menjadi milik cabang Ilmu Komputer [S1][S2][S3].</p>

<details>
<summary><h2>Bab 1: Substitusi untuk Persamaan Homogen</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedah persamaan diferensial orde satu homogen berderajat nol melalui substitusi rasio $v = y/x$ hingga tereduksi menjadi persamaan terpisah [S1][S2].</p>
  <details>
  <summary><h3>A. Fungsi homogen berderajat $n$ dan uji skala</h3></summary>
  <p><strong>Catatan:</strong> Menilai keseragaman derajat tiap suku sebelum memilih substitusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah $f(tx, ty) = t^n f(x, y)$ dan menentukan derajat homogenitasnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $f(tx, ty) = t^n f(x, y)$</li>
    <li>Kasus penting $n=0$ untuk $y' = F(y/x)$</li>
    <li>Uji rasio $M(x,y)$ dan $N(x,y)$ berderajat sama</li>
    <li>Contoh fungsi tak homogen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $f(x,y)$ disebut homogen berderajat $n$ bila $f(tx,ty) = t^n f(x,y)$ untuk setiap $t > 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $x \to tx$ dan $y \to ty$, faktorkan pangkat $t$, lalu periksa apakah seluruh suku memiliki pangkat $t$ identik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $M(x,y)=x^2+y^2$ dan $N(x,y)=xy$, keduanya berderajat $n=2$ sehingga $y' = -(x^2+y^2)/(xy)$ homogen berderajat $0$. Latihan: uji $f(x,y)=x^3+2xy^2+1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keberadaan serta keunikan Picard-Lindelöf menjadi milik Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan bagi Bab 1B dan Bab 10 (reduksi ke homogen) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira istilah <em>homogen</em> di orde satu sama artinya dengan ruas kanan nol pada persamaan linear [S1].</p>
  </details>
  <details>
  <summary><h3>B. Substitusi baku $v = y/x$ dan bentuk terpisah</h3></summary>
  <p><strong>Catatan:</strong> Mengubah $y' = F(y/x)$ menjadi persamaan variabel terpisah dalam $(x, v)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $x\,dv/dx = F(v) - v$ dan mengintegralkannya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y = vx$</li>
    <li>Aturan hasil kali $y' = v + x\,dv/dx$</li>
    <li>Pemisahan $dv/(F(v)-v) = dx/x$</li>
    <li>Substitusi balik $v = y/x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $y = vx$ ($x \ne 0$), persamaan $y' = F(y/x)$ berubah menjadi $x \frac{dv}{dx} = F(v) - v$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $y$ dan $y'$, pisahkan $v$ ke kiri dan $x$ ke kanan, integralkan kedua sisi, lalu kembalikan $v = y/x$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (x^2+y^2)/(xy) = v^{-1} + v$, substitusi memberi $x\,dv/dx = 1/v \Rightarrow v\,dv = dx/x \Rightarrow \frac{1}{2}v^2 = \ln|x| + C$, sehingga $y^2 = 2x^2(\ln|x|+C)$. Latihan: selesaikan $y' = (y-x)/(y+x)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis numerik arah medan tidak dibahas di sini melainkan di cabang Ilmu Komputer [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali pada Bab 1C–F dan Bab 17 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan suku $v$ saat menurunkan $y = vx$ sehingga menulis $y' = x\,dv/dx$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Solusi hilang saat membagi $F(v) - v = 0$</h3></summary>
  <p><strong>Catatan:</strong> Menjaga solusi garis lurus $y = v_0 x$ yang bisa lenyap saat pemisahan variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari seluruh akar $F(v_0) - v_0 = 0$ dan mengujinya sebagai solusi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Akar $v_0$ dari $F(v) - v = 0$</li>
    <li>Solusi garis lurus $y = v_0 x$</li>
    <li>Pemeriksaan apakah termasuk keluarga umum</li>
    <li>Syarat domain $x \ne 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar riil $v_0$ dari $F(v) - v = 0$ menghasilkan solusi konstan $v(x)=v_0$, yakni $y = v_0 x$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum membagi dengan $F(v)-v$, catat seluruh akarnya dan uji langsung ke persamaan diferensial awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (y/x) + (y/x)^2 - 1$, $F(v)-v = v^2 - 1 = 0$ memberi dua solusi garis $y = x$ dan $y = -x$. Latihan: cek apakah $y=x$ memenuhi persamaan [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Amplop solusi singular umum dibahas penuh pada Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kelengkapan solusi Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan $F(v)-v$ tanpa mencatat akar-akar yang membuat penyebut nol [S2].</p>
  </details>
  <details>
  <summary><h3>D. Alternatif substitusi $u = x/y$ saat aljabar lebih ringkas</h3></summary>
  <p><strong>Catatan:</strong> Memilih $x = uy$ ketika fungsi memuat $x/y$ di argumen transenden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan $x=uy$ lebih sederhana dari $y=vx$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $dx/dy = G(x/y)$</li>
    <li>Turunan $dx/dy = u + y\,du/dy$</li>
    <li>Pemisahan $du/(G(u)-u) = dy/y$</li>
    <li>Pengembalian $u = x/y$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $dx/dy = G(x/y)$ ($y \ne 0$), substitusi $x = uy$ memberi $y \frac{du}{dy} = G(u) - u$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah $dx/dy$ lebih sederhana daripada $dy/dx$; jika ya, gunakan $x=uy$ dan kembalikan ke $x/y$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x + y e^{x/y})\,dy - y\,dx = 0$, tulis $dx/dy = x/y + e^{x/y} = u + e^u$, memberi $y\,du/dy = e^u \Rightarrow -e^{-u} = \ln|y| + C$, yakni $e^{-x/y} + \ln|y| = C_1$. Latihan: selesaikan $x\,dy - (y + xe^{y/x})\,dx = 0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral tak elementer non-standar [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap langsung Bab 1B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa memakai $y=vx$ pada argumen $e^{x/y}$ hingga muncul integral rumit [S2].</p>
  </details>
  <details>
  <summary><h3>E. Koordinat polar untuk persamaan homogen tertentu</h3></summary>
  <p><strong>Catatan:</strong> Trik substitusi $x = r\cos\theta, y = r\sin\theta$ pada ekspresi $x^2+y^2$ dan $x\,dy - y\,dx$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $x\,dy - y\,dx = r^2 d\theta$ dan $x\,dx + y\,dy = r\,dr$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas $x\,dx + y\,dy = r\,dr$</li>
    <li>Identitas $x\,dy - y\,dx = r^2 d\theta$</li>
    <li>Bentuk spiral logaritmik</li>
    <li>Pengembalian ke $(x,y)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam koordinat polar, $x^2+y^2 = r^2$, $x\,dx+y\,dy = r\,dr$, dan $x\,dy-y\,dx = r^2 d\theta$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan suku menjadi kombinasi $x\,dx+y\,dy$ dan $x\,dy-y\,dx$, ubah ke $(r,\theta)$, lalu integralkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x-y)\,dx + (x+y)\,dy = 0$, susun $(x\,dx+y\,dy) + (x\,dy-y\,dx) = 0 \Rightarrow r\,dr + r^2 d\theta = 0 \Rightarrow dr/r = -d\theta$, menghasilkan $r = C e^{-\theta}$. Latihan: selesaikan $(x+y)\,dx + (y-x)\,dy = 0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan lintasan gaya sentral penuh berada di Fisika [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai kembali pada Bab 18 (keluarga kurva polar) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $x\,dy - y\,dx = r\,d\theta$ (kurang pangkat dua pada $r$) [S2].</p>
  </details>
  <details>
  <summary><h3>F. Masalah nilai awal (IVP) dan batas interval solusi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan konstanta $C$ dan domain terluas memuat $x_0$ tanpa singularitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $C$ dan menyebutkan interval validitas solusi homogen [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $(x_0, y_0)$ ke solusi implisit</li>
    <li>Pengecekan $x \ne 0$ di titik awal</li>
    <li>Pemilihan cabang akar tanda $\pm$</li>
    <li>Uji turunan balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval validitas adalah selang terbuka terluas memuat $x_0$ tempat solusi terdiferensialkan tanpa membagi nol [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $(x_0, y_0)$ ke hasil integrasi untuk mengunci $C$, lalu periksa batas $x=0$ atau $F(v)=v$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari solusi Bab 1B $y^2 = 2x^2(\ln|x|+C)$ dengan $y(1) = -2$: didapat $4 = 2C \Rightarrow C=2$, maka $y = -x\sqrt{2(\ln x + 2)}$ valid pada $x > e^{-2}$. Latihan: ulangi bila $y(-1)=2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema perpanjangan maksimal formal dibahas di Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju persamaan eksak Bab 2 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y = \pm x\sqrt{\dots}$ tanpa memilih tanda negatif sesuai $y(1)=-2$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Eksak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas diferensial total $d\psi = M\,dx + N\,dy = 0$, syarat uji eksak, serta konstruksi fungsi potensial $\psi(x,y) = C$ [S1].</p>
  <details>
  <summary><h3>A. Diferensial total dan syarat perlu-cukup keeksakan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan uji $M_y = N_x$ pada daerah terhubung sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keeksakan persamaan $M(x,y)\,dx + N(x,y)\,dy = 0$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensial total $d\psi = \psi_x dx + \psi_y dy$</li>
    <li>Teorema Clairaut $\psi_{xy} = \psi_{yx}$</li>
    <li>Syarat domain terhubung sederhana</li>
    <li>Kasus gagal $M_y \ne N_x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah persegi panjang $R$ dengan $M, N, M_y, N_x$ kontinu, persamaan $M\,dx + N\,dy = 0$ eksak jika dan hanya jika $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\partial M/\partial y$ dan $\partial N/\partial x$ secara terpisah; jika identik pada domain $R$, lanjutkan ke pencarian potensial $\psi$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(2xy + 3)\,dx + (x^2 - 1)\,dy = 0$: $M_y = 2x$ dan $N_x = 2x$ (eksak!). Sebaliknya, $(x+y)\,dx + x^2 dy = 0$ memberi $M_y=1 \ne 2x=N_x$ (tidak eksak). Latihan: uji $(e^y + 2x)\,dx + (xe^y - 4y)\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Domain berlubang (bukan terhubung sederhana) seperti $\frac{-y\,dx+x\,dy}{x^2+y^2}$ hanya eksak lokal [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung Bab 3 dan Bab 4 (faktor integrasi) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar uji menjadi $M_x = N_y$ sehingga salah menilai persamaan eksak [S1].</p>
  </details>
  <details>
  <summary><h3>B. Mencari fungsi potensial $\psi(x,y)$ lewat integrasi bertahap</h3></summary>
  <p><strong>Catatan:</strong> Langkah baku mengintegralkan $M$ terhadap $x$ lalu menurunkan terhadap $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $\psi(x,y) = C$ lengkap dengan fungsi sisa $h(y)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$\psi(x,y) = \int M(x,y)\,dx + h(y)$</li>
    <li>Turunkan terhadap $y$ dan samakan dengan $N$</li>
    <li>Pembatalan seluruh suku yang memuat $x$</li>
    <li>Penulisan solusi implisit $\psi(x,y) = C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\psi_x = M$ dan $\psi_y = N$, maka $\psi(x,y) = \int M\,dx + h(y)$ dengan $h'(y) = N - \frac{\partial}{\partial y}\int M\,dx$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan $M$ terhadap $x$ (tahan $y$ konstan), turunkan hasilnya terhadap $y$, cocokkan dengan $N$ untuk mencari $h'(y)$, lalu integralkan $h'(y)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $(2xy+3)\,dx + (x^2-1)\,dy = 0$: $\psi = x^2y + 3x + h(y)$; $\psi_y = x^2 + h'(y) = x^2 - 1 \Rightarrow h'(y)=-1 \Rightarrow h(y)=-y$. Solusi: $x^2y + 3x - y = C$. Latihan: cari potensial $(e^y+2x)\,dx + (xe^y-4y)\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral garis medan vektor 3D (Kalkulus Vektor) [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai penuh di Bab 13 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan konstanta fungsi $h(y)$ dan hanya menulis $+ C$ saat mengintegralkan $M$ terhadap $x$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Metode pengelompokan pasangan diferensial eksak</h3></summary>
  <p><strong>Catatan:</strong> Cara cepat mengenali pola $d(xy), d(x/y), d(x^2+y^2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan eksak sederhana dalam satu baris [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$x\,dy + y\,dx = d(xy)$</li>
    <li>$(y\,dx - x\,dy)/y^2 = d(x/y)$</li>
    <li>$2x\,dx + 2y\,dy = d(x^2+y^2)$</li>
    <li>Kelebihan untuk pemeriksaan cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengelompokan menyusun ulang $M\,dx + N\,dy$ menjadi jumlah diferensial elementer $\sum d\phi_j = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan suku silang yang simetris, tulis dalam bentuk $d(\cdots)$, lalu integralkan serempak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(y + 2x)\,dx + (x - 3y^2)\,dy = 0$: kelompokkan $(y\,dx + x\,dy) + 2x\,dx - 3y^2 dy = 0 \Rightarrow d(xy + x^2 - y^3) = 0 \Rightarrow xy + x^2 - y^3 = C$. Latihan: kelompokkan $(y\cos x + 2)\,dx + \sin x\,dy = 0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk ekspresi panjang, gunakan metode sistematis Bab 2B [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan Bab 4 (faktor integrasi umum) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda ketika menulis $d(x/y)$ sebagai $(x\,dy - y\,dx)/y^2$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi solusi implisit melalui penurunan implisit</h3></summary>
  <p><strong>Catatan:</strong> Bukti satu baris bahwa $\psi(x,y)=C$ benar-benar menyelesaikan persamaan asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ulang ketepatan solusi implisit tanpa mengulang integrasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $\psi_x\,dx + \psi_y\,dy = 0$</li>
    <li>Cocokkan kembali terhadap $M$ dan $N$</li>
    <li>Deteksi suku $x$ atau $y$ yang tertinggal</li>
    <li>Uji syarat awal $(x_0, y_0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi $\psi(x,y) = C$ terverifikasi bila $\partial\psi/\partial x = M$ dan $\partial\psi/\partial y = N$ (hingga faktor tak nol sama) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $\psi(x,y)$ secara parsial terhadap $x$ dan $y$; jika satu saja tidak cocok, periksa ulang perhitungan $h'(y)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\psi = x^2y + 3x - y$: $\psi_x = 2xy+3 = M$ dan $\psi_y = x^2-1 = N$ (lulus tepat!). Latihan: verifikasi solusi Bab 2C [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pembuktian domain validitas [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin audit untuk Bab 13 dan Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis konstanta $C$ di sisi kiri dan membiarkan turunan konstanta tidak menjadi nol [S1].</p>
  </details>
  <details>
  <summary><h3>E. Masalah nilai awal dan solusi eksplisit bila memungkinkan</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi $y(x)$ dari $\psi(x,y)=C$ saat aljabar memungkinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $C$ dan menyatakan $y$ eksplisit bila kuadratik atau linear [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $(x_0, y_0)$ ke $\psi(x,y)=C$</li>
    <li>Penarikan rumus kuadratik untuk $y(x)$</li>
    <li>Pemilihan cabang tanda yang memuat $y_0$</li>
    <li>Peringatan titik di mana $N(x_0, y_0) = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Teorema Fungsi Implisit, $\psi(x,y)=C$ mendefinisikan fungsi lokal $y(x)$ dekat $(x_0, y_0)$ bila $N(x_0, y_0) \ne 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $(x_0, y_0)$ ke $\psi$ untuk mengunci $C$, lalu periksa apakah $y$ dapat diisolasi secara aljabar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $xy + x^2 - y^3 = C$ dengan $(1,1)$: $C = 1+1-1 = 1$. Di titik ini $N(1,1) = x - 3y^2 = -2 \ne 0$, sehingga kurva lokal $y(x)$ terjamin halus. Latihan: cari $y(x)$ eksplisit pada $y^2 + 2xy + x = 4$ melalui $(1,1)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Fungsi Implisit umum berada pada Kalkulus Lanjut [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju faktor integrasi Bab 3 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa $N(x_0, y_0) = 0$ yang menghasilkan garis singgung vertikal [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Faktor Integrasi Satu Peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah persamaan tak eksak menjadi eksak melalui faktor integrasi $\mu(x)$ atau $\mu(y)$ [S1].</p>
  <details>
  <summary><h3>A. Konsep faktor integrasi $\mu(x,y)$ dan syarat keeksakan baru</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan seluruh persamaan dengan $\mu \ne 0$ agar $(\mu M)_y = (\mu N)_x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan parsial bagi faktor integrasi $\mu$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan baru $\mu M\,dx + \mu N\,dy = 0$</li>
    <li>Ekspansi $(\mu M)_y = (\mu N)_x$</li>
    <li>Penyederhanaan $M\mu_y - N\mu_x = (N_x - M_y)\mu$</li>
    <li>Kewaspadaan terhadap akar $\mu = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor integrasi $\mu(x,y)$ memenuhi $M \mu_y - N \mu_x = (N_x - M_y)\mu$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji syarat khusus apakah $\mu$ bergantung hanya pada $x$ atau hanya pada $y$ sebelum mencoba bentuk umum [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $M=3xy+y^2, N=x^2+xy$: $M_y - N_x = (3x+2y)-(2x+y) = x+y \ne 0$ (tak eksak), sehingga perlu dicari $\mu$ [S1]. Latihan: hitung $M_y - N_x$ untuk $(y^2+2x)\,dx + xy\,dy = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk faktor integrasi dua peubah dibahas pada Bab 4 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung Bab 3B–E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus ketika mengurangkan $N_x - M_y$ vs $M_y - N_x$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Syarat dan rumus faktor integrasi $\mu(x)$</h3></summary>
  <p><strong>Catatan:</strong> Kasus saat $(M_y - N_x)/N$ hanya berupa fungsi dari $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\mu(x) = \exp\left(\int \frac{M_y - N_x}{N}\,dx\right)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $p(x) = (M_y - N_x)/N$ bebas $y$</li>
    <li>Rumus $\mu(x) = \exp(\int p(x)\,dx)$</li>
    <li>Tidak perlu menambahkan $+C$ pada integral</li>
    <li>Uji ulang keeksakan sesudah dikali $\mu(x)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p(x) = \frac{M_y - N_x}{N}$ hanya bergantung pada $x$, maka $\mu(x) = \exp\left(\int p(x)\,dx\right)$ adalah faktor integrasi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $(M_y - N_x)/N$, pastikan seluruh variabel $y$ lenyap, integralkan terhadap $x$, lalu ambil eksponensialnya [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(3xy+y^2)\,dx + (x^2+xy)\,dy = 0$: $(M_y-N_x)/N = (x+y)/(x(x+y)) = 1/x$, sehingga $\mu(x) = e^{\ln x} = x$. Setelah dikali $x$: $(3x^2y+xy^2)\,dx + (x^3+x^2y)\,dy = 0$ eksak dengan solusi $x^3y + \frac{1}{2}x^2y^2 = C$. Latihan: cari $\mu(x)$ bagi $(2x+y^2)\,dx + xy\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta pengali sembarang pada $\mu$ tidak mengubah solusi [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas faktor integrasi persamaan linear $y'+py=q$ [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah membagi $(M_y - N_x)$ dengan $M$ alih-alih $N$ ketika mencari $\mu(x)$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Syarat dan rumus faktor integrasi $\mu(y)$</h3></summary>
  <p><strong>Catatan:</strong> Kasus simetris saat $(N_x - M_y)/M$ hanya berupa fungsi dari $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\mu(y) = \exp\left(\int \frac{N_x - M_y}{M}\,dy\right)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $q(y) = (N_x - M_y)/M$ bebas $x$</li>
    <li>Rumus $\mu(y) = \exp(\int q(y)\,dy)$</li>
    <li>Perhatikan urutan tanda pembilang $N_x - M_y$</li>
    <li>Pengujian ulang keeksakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $q(y) = \frac{N_x - M_y}{M}$ hanya bergantung pada $y$, maka $\mu(y) = \exp\left(\int q(y)\,dy\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila uji $\mu(x)$ gagal (masih memuat $y$), balik menjadi $(N_x - M_y)/M$ dan periksa apakah seluruh $x$ lenyap [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y\,dx + (2x - ye^y)\,dy = 0$: $(N_x - M_y)/M = (2-1)/y = 1/y$, sehingga $\mu(y) = y$. Persamaan menjadi $y^2\,dx + (2xy - y^2 e^y)\,dy = 0$ yang eksak dengan solusi $xy^2 - (y^2-2y+2)e^y = C$. Latihan: cari $\mu(y)$ bagi $(2xy+y)\,dx + (x^2+2x+y)\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila kedua uji gagal, beralih ke Bab 4 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan simetris Bab 3B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pembilang $M_y - N_x$ untuk $\mu(y)$ sehingga memperoleh pangkat terbalik $1/\mu(y)$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Kaitan dengan faktor integrasi persamaan linear orde satu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa $\mu(x) = e^{\int p(x)\,dx}$ untuk $y'+p(x)y=q(x)$ adalah kasus khusus Bab 3B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan dua metode orde satu ke dalam satu kerangka eksak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis ulang $(p(x)y - q(x))\,dx + 1\,dy = 0$</li>
    <li>$M_y = p(x)$ dan $N_x = 0$</li>
    <li>$(M_y - N_x)/N = p(x)$</li>
    <li>Konsistensi kedua rumus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $M=p(x)y-q(x)$ dan $N=1$, berlaku $\frac{M_y - N_x}{N} = p(x)$ sehingga $\mu(x) = e^{\int p(x)\,dx}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi rumus linear klasik sebagai akibat langsung dari uji keeksakan Bab 3B [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' + 2y = 4x$: tulis $(2y-4x)\,dx + dy = 0$; $p(x)=(2-0)/1=2$, maka $\mu(x)=e^{2x}$ dan persamaan menjadi eksak $d(ye^{2x}) = 4xe^{2x}\,dx$. Latihan: terapkan pada $y' + (1/x)y = x^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Latihan lengkap persamaan linear dasar ada di Calculus Buku 35 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penyatuan konseptual dalam cabang Persamaan Diferensial [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap faktor integrasi persamaan linear berbeda konsep dari Bab 3B [S1].</p>
  </details>
  <details>
  <summary><h3>E. Solusi ekstra atau hilang saat mengalikan dengan $\mu$</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa titik-titik tempat $\mu = 0$ atau $\mu$ tak terdefinisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji secara terpisah garis $\mu = 0$ terhadap persamaan awal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemungkinan munculnya solusi asing saat $\mu=0$</li>
    <li>Kehilangan garis akibat domain $\mu$ tak terdefinisi</li>
    <li>Uji substitusi langsung ke persamaan awal</li>
    <li>Catatan batas domain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan dengan $\mu(x,y)$ mempertahankan kesetaraan hanya pada daerah di mana $\mu$ berhingga dan $\mu \ne 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat himpunan nol dan singularitas $\mu$, lalu substitusikan garis-garis itu langsung ke PD awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 3C dengan $\mu(y) = y$, cek $y=0$ pada $y\,dx + (2x-ye^y)\,dy = 0$: terpenuhi ($0=0$), sehingga $y=0$ tetap solusi sah! Latihan: cek $x=0$ pada contoh Bab 3B [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis singularitas lanjut dibahas pada Bab 9 dan Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju Bab 4 (faktor integrasi umum) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus solusi $y=0$ tanpa memeriksa apakah memenuhi persamaan awal [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Faktor Integrasi Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas faktor integrasi ke fungsi gabungan seperti $\mu(x+y)$, $\mu(xy)$, $\mu(x^2+y^2)$, dan bentuk monom $x^a y^b$ [S2].</p>
  <details>
  <summary><h3>A. Faktor integrasi berbentuk fungsi $\mu(z)$ dengan $z = z(x,y)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat satu peubah untuk gabungan $z(x,y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\frac{1}{\mu}\frac{d\mu}{dz} = \frac{M_y - N_x}{N z_x - M z_y}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan rantai $\mu_x = \mu'(z)z_x$, $\mu_y = \mu'(z)z_y$</li>
    <li>Substitusi ke $M\mu_y - N\mu_x = (N_x - M_y)\mu$</li>
    <li>Syarat ruas kanan hanya fungsi $z$</li>
    <li>Integrasi eksponensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $r(z) = \frac{M_y - N_x}{N z_x - M z_y}$ hanya bergantung pada $z(x,y)$, maka $\mu(z) = \exp(\int r(z)\,dz)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih kandidat $z$ alami dari tampilan persamaan (seperti $xy$, $x+y$, atau $x^2+y^2$), hitung $r(z)$, dan cek apakah tersisa $z$ saja [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $z = xy$: $z_x = y, z_y = x$, sehingga uji menjadi $\frac{M_y - N_x}{Ny - Mx}$. Untuk $z = x+y$: $z_x=1, z_y=1$, menjadi $\frac{M_y - N_x}{N - M}$. Latihan: turunkan syarat untuk $z = x^2 + y^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada algoritma tunggal untuk menebak $z$ pada PD acak [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3B–C secara langsung [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda di penyebut ($Mz_y - Nz_x$) sehingga menghasilkan $1/\mu(z)$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Penerapan faktor integrasi $\mu(xy)$ dan $\mu(x+y)$</h3></summary>
  <p><strong>Catatan:</strong> Dua bentuk paling sering dijumpai pada persamaan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan dengan $\mu(xy)$ atau $\mu(x+y)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y f(xy)\,dx + x g(xy)\,dy = 0$</li>
    <li>Evaluasi $r(z)$ untuk $z=xy$</li>
    <li>Bentuk bergantung $x+y$</li>
    <li>Uji keeksakan ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $z = x+y$, syaratnya $\frac{M_y-N_x}{N-M} = r(x+y)$; pada $z = xy$, syaratnya $\frac{M_y-N_x}{Ny-Mx} = r(xy)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $z$, sederhanakan rasio sampai tinggal $z$, hitung $\mu(z)$, lalu selesaikan eksaknya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(y + xy^2)\,dx + (x - x^2y)\,dy = 0$ (coba $z=xy$): $M_y-N_x = 1+2xy - (1-2xy) = 4xy$, $Ny-Mx = -2x^2y^2 = -2z^2$, sehingga $r(z) = -2/z$ dan $\mu = (xy)^{-2}$. Latihan: selesaikan persamaan eksak hasilnya [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus non-integrabel di luar bahasan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4A dalam praktik [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji ulang apakah $M_y^{\text{baru}} = N_x^{\text{baru}}$ setelah dikalikan $\mu(z)$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Faktor integrasi monom $\mu(x,y) = x^a y^b$</h3></summary>
  <p><strong>Catatan:</strong> Mencari pasangan eksponen $(a, b)$ dengan menyamakan koefisien suku sejenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $(a, b)$ lewat sistem linear $2\times 2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $\mu = x^a y^b$</li>
    <li>Bentuk $(x^a y^b M)_y = (x^a y^b N)_x$</li>
    <li>Penyamaan koefisien tiap monom</li>
    <li>Solusi SPL untuk $(a,b)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan persamaan polinomial dengan $\mu = x^a y^b$ menghasilkan syarat $(x^a y^b M)_y = (x^a y^b N)_x$ berupa identitas polinomial dalam $(a,b)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua turunan parsial, cocokkan pangkat $(x,y)$ seletak, lalu selesaikan SPL $2\times 2$ untuk $a$ dan $b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(3y + 4xy^2)\,dx + (2x + 3x^2y)\,dy = 0$: mengalikan $x^a y^b$ dan menyamakan koefisien memberi $3(b+1)=2(a+1)$ dan $4(b+2)=3(a+2)$, menghasilkan $a=2, b=1$, jadi $\mu = x^2 y$. Solusi: $x^3 y^2 + x^4 y^3 = C$. Latihan: cek ulang keeksakan [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efektif untuk persamaan berbentuk jumlah suku-suku pangkat (monom) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Trik klasik kuat pada Bab 13 dan Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan konstanta $(a+1)$ terbalik di sisi $x$ dan $y$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Faktor integrasi bagi persamaan homogen $M\,dx + N\,dy = 0$</h3></summary>
  <p><strong>Catatan:</strong> Rumus langsung $\mu(x,y) = \frac{1}{xM + yN}$ ketika $xM + yN \ne 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $\mu = 1/(xM+yN)$ tanpa mencari substitusi $v=y/x$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Euler untuk fungsi homogen $xM_x+yM_y = nM$</li>
    <li>Bukti $(M/(xM+yN))_y = (N/(xM+yN))_x$</li>
    <li>Kasus $xM + yN = 0$ (langsung $y = Cx$)</li>
    <li>Perbandingan cepat vs Bab 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $M$ dan $N$ homogen berderajat sama dan $xM + yN \ne 0$, maka $\mu(x,y) = \frac{1}{xM + yN}$ adalah faktor integrasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $xM+yN$; jika tak nol, bagi persamaan dengannya lalu integralkan sebagai persamaan eksak [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x^2 + y^2)\,dx - xy\,dy = 0$: $xM + yN = x^3 + xy^2 - xy^2 = x^3$, sehingga $\mu = 1/x^3$ mengubah persamaan menjadi $(1/x + y^2/x^3)\,dx - (y/x^2)\,dy = 0$, eksak dengan solusi $\ln|x| - \frac{y^2}{2x^2} = C$. Latihan: cocokkan dengan metode Bab 1B [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $xM+yN \equiv 0$, maka $M\,dx+N\,dy=0$ langsung memberi $y\,dx-x\,dy=0 \Rightarrow y=Cx$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1 dan Bab 2–3 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\mu=1/(xM+yN)$ ketika derajat homogen $M$ dan $N$ tidak sama [S2].</p>
  </details>
  <details>
  <summary><h3>E. Ketidakunikan faktor integrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa satu persamaan diferensial dapat memiliki tak hingga banyak faktor integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk faktor integrasi baru $\tilde{\mu} = \mu \cdot g(\psi)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $\mu$ faktor integrasi dan $\psi=C$ solusi, maka $\mu g(\psi)$ juga faktor integrasi</li>
    <li>Bukti satu baris memakai $d(\psi)=0$</li>
    <li>Pilihan paling sederhana bagi hitungan</li>
    <li>Alasan dua mahasiswa bisa mendapat $\mu$ berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang fungsi terdiferensialkan $g$ tak nol, $\tilde{\mu} = \mu(x,y)\,g(\psi(x,y))$ juga merupakan faktor integrasi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup temukan satu faktor integrasi paling sederhana agar integrasi potensial cepat selesai [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y\,dx - x\,dy = 0$, empat faktor integrasi sah sekaligus ialah $1/x^2$, $1/y^2$, $1/(xy)$, dan $1/(x^2+y^2)$, semuanya menghasilkan $y/x = C$. Latihan: verifikasi $1/(x^2+y^2)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian faktor integrasi umum melalui simetri Lie dibahas pada cabang lanjutan [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju Bernoulli Bab 5 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu jawaban faktor integrasi salah hanya karena berbeda dari buku kunci [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Persamaan Bernoulli</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas persamaan non-linear $y' + P(x)y = Q(x)y^n$ yang dapat dilinearkan tepat melalui substitusi $v = y^{1-n}$ [S1].</p>
  <details>
  <summary><h3>A. Bentuk baku Bernoulli dan identifikasi eksponen $n$</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola non-linear $y^n$ di ruas kanan beserta kasus khusus $n=0$ dan $n=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah $P(x), Q(x),$ dan eksponen riil $n$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y' + P(x)y = Q(x)y^n$</li>
    <li>Kasus $n=0$ (linear biasa)</li>
    <li>Kasus $n=1$ (terpisah)</li>
    <li>Boleh untuk $n$ pecahan maupun negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Bernoulli berbentuk $y' + P(x)y = Q(x)y^n$ dengan $n \in \mathbb{R}$, $n \ne 0, 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Normalisasi koefisien $y'$ menjadi $1$, kelompokkan suku linear $y$ di kiri, lalu baca pangkat $n$ pada $y^n$ di kanan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $xy' + y = x^2 y^2$, bagi dengan $x$ menjadi $y' + \frac{1}{x}y = xy^2$, sehingga $P=1/x, Q=x, n=2$. Latihan: tentukan $P, Q, n$ untuk $y' - 2y = e^x \sqrt{y}$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ada suku $Q(x)$ bebas $y$ tambahan, bentuk berubah menjadi Riccati (Bab 6) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan Bab 5B–E dan Bab 12 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat membaca $n$ pada $y' + y = 1/y^2$ (sebenarnya $n=-2$, bukan $n=2$) [S1].</p>
  </details>
  <details>
  <summary><h3>B. Linearisasi via substitusi $v = y^{1-n}$</h3></summary>
  <p><strong>Catatan:</strong> Membagi seluruh persamaan dengan $y^n$ lalu memakai aturan rantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan linear $v' + (1-n)P(x)v = (1-n)Q(x)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagi kedua ruas dengan $y^n$</li>
    <li>Substitusi $v = y^{1-n}$</li>
    <li>Turunan $v' = (1-n)y^{-n} y'$</li>
    <li>Persamaan linear baru dalam $v$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $v = y^{1-n}$ mereduksi Bernoulli menjadi linear orde satu: $v' + (1-n)P(x)v = (1-n)Q(x)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $1-n$, kalikan ke $P(x)$ dan $Q(x)$, selesaikan PD linear untuk $v(x)$, lalu kembalikan ke $y = v^{1/(1-n)}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $y' + \frac{1}{x}y = xy^2$ ($n=2 \Rightarrow 1-n=-1$, $v=y^{-1}$): didapat $v' - \frac{1}{x}v = -x$. Faktor integrasi $\mu=1/x$ memberi $(v/x)' = -1 \Rightarrow v = -x^2 + Cx$, sehingga $y = \frac{1}{Cx - x^2}$. Latihan: selesaikan $y' - 2y = e^x \sqrt{y}$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji solusi $y=0$ untuk $n>0$ dibahas di Bab 5D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3D dengan metode Bernoulli [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $(1-n)$ ke ruas kanan $Q(x)$ atau ke $P(x)$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Contoh Bernoulli sebagai model pertumbuhan logistik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi klasik $dP/dt = rP(1 - P/K)$ ($n=2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan solusi tertutup logistik memakai substitusi Bernoulli [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $P' - rP = -(r/K)P^2$</li>
    <li>Substitusi $v = P^{-1}$</li>
    <li>Solusi $P(t) = \frac{K}{1 + C e^{-rt}}$</li>
    <li>Batas asimptotik $P(t) \to K$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model logistik $P' = rP - \frac{r}{K}P^2$ adalah persamaan Bernoulli dengan $n=2$ dan solusi $P(t) = \frac{K}{1 + \left(\frac{K}{P_0}-1\right)e^{-rt}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $v = 1/P$ hingga menjadi linear $v' + rv = r/K$, selesaikan, lalu balikkan lagi ke $P$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $K=1.000, r=0{,}5, P_0=200$: $(K/P_0 - 1) = 4$, sehingga $P(t) = \frac{1.000}{1+4e^{-0{,}5t}}$; di $t=0$ tepat $200$ dan saat $t \to \infty$ menuju $1.000$. Latihan: cari $t$ saat $P(t)=500$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis bifurkasi dan pemanenan logistik dibahas di Buku 02 / cabang Sistem Nonlinier [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan penting menuju pemodelan populasi [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada eksponen $e^{+rt}$ sehingga populasi tidak menuju daya dukung $K$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Penanganan solusi trivial $y \equiv 0$ dan domain $y$</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kehilangan $y=0$ saat membagi dengan $y^n$ ($n>0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kapan $y \equiv 0$ merupakan solusi dan kapan terlarang ($n<0$) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat $n>0$: $y \equiv 0$ selalu solusi trivial</li>
    <li>Saat $n<0$: $y=0$ membuat $y^n$ tak terdefinisi</li>
    <li>Batas singularitas pada $v(x)=0$ jika $n>1$</li>
    <li>Pencatatan interval validitas IVP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n>0$, $y \equiv 0$ selalu merupakan solusi persamaan Bernoulli yang hilang saat pembagian oleh $y^n$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji syarat $n>0$ dan catat $y \equiv 0$ secara eksplisit; untuk IVP dengan $y_0=0$ dan $n \ge 1$, solusi uniknya ialah $y \equiv 0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' + y = xy^2$ ($n=2$), $y(0)=0$ tidak bisa disubstitusikan ke $v=1/y$, namun langsung memberi solusi unik $y(x) \equiv 0$. Latihan: cek kasus $n=1/2$ dengan $y(0)=0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakunikan saat $0 < n < 1$ dibahas penuh di Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menopang kelengkapan solusi Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan substitusi $v=1/y$ saat syarat awal $y(0)=0$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Generalisasi pola Bernoulli $f'(y)y' + P(x)f(y) = Q(x)$</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bentuk mirip Bernoulli dengan $e^y, \ln y,$ atau $\sin y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi $v = f(y)$ untuk melinearkan persamaan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan $f'(y)y' = dv/dx$</li>
    <li>Contoh $v = e^y$ dan $v = \ln y$</li>
    <li>Langkah linearisasi identik Bernoulli</li>
    <li>Substitusi balik fungsi invers</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu persamaan berbentuk $f'(y)y' + P(x)f(y) = Q(x)$, substitusi $v = f(y)$ langsung menghasilkan $v' + P(x)v = Q(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati apakah koefisien di depan $y'$ tepat berupa turunan dari fungsi $y$ pada suku kedua [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\cos(y)\,y' + \sin(y) = e^x$: tetapkan $v = \sin(y) \Rightarrow v' + v = e^x \Rightarrow v = \frac{1}{2}e^x + Ce^{-x}$, sehingga $\sin(y) = \frac{1}{2}e^x + Ce^{-x}$. Latihan: selesaikan $y'/y + 2\ln y = 4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Reduksi ke Riccati dibahas pada Bab 6 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keluwesan substitusi Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencocokkan apakah turunan $f(y)$ benar-benar sama dengan faktor di depan $y'$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Persamaan Riccati</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas persamaan kuadratik non-linear $y' = P(x) + Q(x)y + R(x)y^2$ dan reduksinya menjadi Bernoulli saat satu solusi khusus diketahui [S2].</p>
  <details>
  <summary><h3>A. Struktur baku Riccati dan keterkaitannya dengan Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa suku bebas $P(x)$ membuat Riccati tak terpecahkan oleh $v=y^{-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali koefisien $P(x), Q(x), R(x)$ dalam bentuk baku [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y' = P(x) + Q(x)y + R(x)y^2$</li>
    <li>Kasus $P=0$ turun menjadi Bernoulli ($n=2$)</li>
    <li>Kasus $R=0$ turun menjadi linear</li>
    <li>Ketidaktersediaan rumus elementer umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Riccati berbentuk $y' = P(x) + Q(x)y + R(x)y^2$ dengan $R(x) \not\equiv 0$ dan $P(x) \not\equiv 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi ketiga fungsi koefisien $P, Q, R$ lalu periksa apakah ada solusi khusus sederhana $y_1(x)$ (konstan, $ax$, atau $x^k$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = 1 - x^2 + 2xy - y^2$: $P=1-x^2, Q=2x, R=-1$. Menguji $y_1(x) = x$ memberi $1 = 1-x^2+2x^2-x^2$ (cocok!). Latihan: cek apakah $y_1 = 1/x$ memenuhi $y' = -y^2 + 2/x^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi Riccati ke ODE linear orde dua ($y = -u'/(Ru)$) disinggung ringkas pada Bab 6D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan langsung Bab 5 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan Riccati dengan substitusi $v=y^{-1}$ tanpa mengetahui satu solusi khusus lebih dulu [S2].</p>
  </details>
  <details>
  <summary><h3>B. Reduksi Riccati ke Bernoulli via $y = y_1 + u$</h3></summary>
  <p><strong>Catatan:</strong> Menggeser variabel menggunakan satu solusi khusus $y_1(x)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan Bernoulli $u' = (Q+2Ry_1)u + Ru^2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y = y_1 + u$</li>
    <li>Pembatalan suku bebas $y_1' = P + Qy_1 + Ry_1^2$</li>
    <li>Bentuk Bernoulli $u' - (Q+2Ry_1)u = Ru^2$</li>
    <li>Solusi umum $y = y_1 + 1/v$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y_1(x)$ satu solusi khusus Riccati, substitusi $y = y_1 + 1/v$ langsung memberi persamaan linear $v' + (Q + 2Ry_1)v = -R$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi $y_1$ terlebih dulu, hitung koefisien $Q+2Ry_1$ dan $-R$, selesaikan linear untuk $v$, lalu tulis $y = y_1 + 1/v$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 6A ($y_1=x, Q=2x, R=-1$): $Q+2Ry_1 = 2x - 2x = 0$, sehingga $v' = 1 \Rightarrow v = x + C$. Solusi umum: $y = x + \frac{1}{x+C}$. Latihan: selesaikan $y' = 2/x^2 - y^2$ dengan $y_1=1/x$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan lupa menguji apakah $y_1$ sendiri termasuk sebagai limit $C \to \infty$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa suku ganda $2Ry_1 u$ saat menjabarkan $R(y_1+u)^2$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mencari solusi khusus sederhana dengan tebakan terarah</h3></summary>
  <p><strong>Catatan:</strong> Teknik menguji $y_1 = c$, $y_1 = ax+b$, atau $y_1 = a/x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan satu solusi khusus untuk Riccati berkoefisien polinomial/rasional [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji konstanta $y_1 = c$ (bila $P,Q,R$ konstan)</li>
    <li>Uji linear $y_1 = ax + b$</li>
    <li>Uji pangkat $y_1 = a x^k$</li>
    <li>Verifikasi identik untuk semua $x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat $y_1(x)$ sah bila substitusi ke $y_1' - P - Qy_1 - Ry_1^2$ bernilai nol identik di seluruh domain [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seimbangkan pangkat tertinggi $x$ antara $P(x)$ dan $R(x)y^2$ untuk menebak derajat $y_1(x)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = -x^2 + y^2 + 1$: keseimbangan $x^2$ dan $y^2$ menyarankan $y_1 = \pm x$; uji $y_1 = x$ memberi $1 = -x^2 + x^2 + 1$ (berhasil!). Latihan: cari solusi khusus $y' = y^2 - 4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak semua Riccati memiliki solusi khusus elementer [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan praktis Bab 12 (latihan Riccati) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai $y_1$ yang hanya memenuhi di satu titik $x$ bukan identitas fungsi [S2].</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Riccati dengan ODE linear orde dua</h3></summary>
  <p><strong>Catatan:</strong> Substitusi logaritmik $y = -\frac{u'}{R u}$ menghilangkan suku kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah Riccati menjadi persamaan linear orde dua $u'' + \cdots = 0$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $y = -u'/(Ru)$</li>
    <li>Pembatalan suku $(u')^2$</li>
    <li>Contoh Riccati koefisien konstan</li>
    <li>Jembatan ke cabang Orde Tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $y = -\frac{u'}{Ru}$ memetakan Riccati menjadi ODE linear orde dua $R u'' - (R' + QR) u' + P R^2 u = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan substitusi ini bila solusi khusus $y_1$ sulit ditebak tetapi persamaan orde dua yang dihasilkan mudah diselesaikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = 1 - y^2$ ($P=1, Q=0, R=-1$), gunakan $y = u'/u$: didapat $u'' - u = 0 \Rightarrow u = C_1 e^x + C_2 e^{-x}$, sehingga $y = \frac{C_1 e^x - C_2 e^{-x}}{C_1 e^x + C_2 e^{-x}}$. Latihan: terapkan pada $y' = -1 - y^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian umum ODE linear orde dua ada di Rumpun 02 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Koneksi penting antar-rumpun [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menurunkan $y = -u'/(Ru)$ dengan aturan hasil bagi [S2].</p>
  </details>
  <details>
  <summary><h3>E. Rasio silang (<em>cross-ratio</em>) empat solusi Riccati</h3></summary>
  <p><strong>Catatan:</strong> Sifat geometris klasik bahwa rasio silang empat solusi berbeda selalu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun solusi umum Riccati apabila tiga solusi khusus diketahui [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio silang $(y-y_1)(y_2-y_3)/[(y-y_3)(y_2-y_1)] = C$</li>
    <li>Penerapan aljabar tanpa satu pun integrasi</li>
    <li>Contoh verifikasi dengan tiga solusi</li>
    <li>Kelebihan teoretis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y_1, y_2, y_3$ tiga solusi berbeda Riccati, maka solusi umum memenuhi $\frac{(y-y_1)(y_2-y_3)}{(y-y_3)(y_2-y_1)} = C$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ketiga solusi khusus ke rumus rasio silang lalu isolasi $y$ secara aljabar [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y' = y^2 - 1$ dengan $y_1=1, y_2=-1, y_3=\tanh x$, rasio silang langsung memberi keluarga solusi umum tanpa integrasi ulang. Latihan: verifikasi bahwa $y_1, y_2$ tercapai saat $C=0$ dan $C\to\infty$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian geometri projektif di luar cakupan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju Clairaut Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan indeks $y_1, y_2, y_3$ secara tidak konsisten di pembilang dan penyebut [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persamaan Clairaut</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan implisit $y = x y' + f(y')$ yang melahirkan keluarga garis lurus beserta amplop singularnya [S2].</p>
  <details>
  <summary><h3>A. Bentuk baku Clairaut dan penurunan terhadap $x$</h3></summary>
  <p><strong>Catatan:</strong> Memakai $p = y'$ dan menurunkan terhadap $x$ agar muncul faktor $p'(x + f'(p)) = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dua cabang solusi persamaan Clairaut [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $p = y'$</li>
    <li>Bentuk $y = xp + f(p)$</li>
    <li>Turunan menghasilkan $(x + f'(p))\frac{dp}{dx} = 0$</li>
    <li>Pemisahan cabang umum vs singular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $p=y'$, turunan terhadap $x$ dari $y = xp + f(p)$ selalu terfaktorisasi menjadi $(x + f'(p))\frac{dp}{dx} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan kedua ruas terhadap $x$, coret $p$ di kedua sisi, lalu pecahkan kedua faktor menjadi nol secara terpisah [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = xy' + (y')^2$ ($f(p)=p^2$), diperoleh $(x + 2p)p' = 0$. Cabang 1: $p'=0 \Rightarrow p=C$. Cabang 2: $x+2p=0 \Rightarrow p=-x/2$. Latihan: turunkan kedua faktor bagi $y = xy' - e^{y'}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi geometris penuh titik cusp dibahas di Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung bagi Lagrange Bab 8 dan singular Bab 9 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor $x + f'(p) = 0$ sehingga kehilangan solusi amplop singular [S2].</p>
  </details>
  <details>
  <summary><h3>B. Keluarga solusi umum garis lurus $y = Cx + f(C)$</h3></summary>
  <p><strong>Catatan:</strong> Cabang pertama $p'=0$ menghasilkan garis lurus cukup dengan mengganti $y'$ menjadi $C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan keluarga garis solusi umum secara instan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi langsung $p = C$</li>
    <li>Interpretasi keluarga satu-parameter garis</li>
    <li>Syarat melalui satu titik $(x_0, y_0)$</li>
    <li>Jumlah garis melalui satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga solusi umum persamaan Clairaut $y = xp + f(p)$ selalu berupa keluarga garis lurus $y = Cx + f(C)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti setiap kemunculan $y'$ dengan konstanta sebarang $C$ lalu periksa kembali ke PD asal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y = xy' + (y')^2$, keluarga umumnya ialah $y = Cx + C^2$. Melalui titik $(0, 4)$ didapat $C = \pm 2$, sehingga dua garis $y = 2x + 4$ dan $y = -2x + 4$ keduanya solusi! Latihan: cari garis melalui $(2, 0)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakunikan solusi di titik singgung dirujuk ke Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menopang konstruksi amplop Bab 7C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira melalui satu titik $(x_0, y_0)$ hanya boleh ada satu garis solusi [S2].</p>
  </details>
  <details>
  <summary><h3>C. Solusi singular (amplop) dalam bentuk parametrik dan kartesius</h3></summary>
  <p><strong>Catatan:</strong> Cabang kedua $x = -f'(p)$ membentuk kurva yang menyinggung setiap garis solusi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengeliminasi $p$ untuk memperoleh persamaan amplop [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk parametrik $x = -f'(p)$, $y = f(p) - p f'(p)$</li>
    <li>Eliminasi parameter $p$ bila mungkin</li>
    <li>Uji singgung terhadap garis $y = Cx + f(C)$</li>
    <li>Pengecekan non-inklusi di keluarga umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi singular parametrik Clairaut ialah $x(p) = -f'(p)$ dan $y(p) = f(p) - p f'(p)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $x = -f'(p)$ kembali ke persamaan awal $y = xp + f(p)$, lalu eliminasi $p$ jika aljabarnya memungkinkan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $y = xy' + (y')^2$: $x = -2p \Rightarrow p = -x/2$, sehingga $y = -x^2/2 + x^2/4 = -x^2/4$ (parabola terbalik, bukan garis lurus!). Latihan: cari amplop dari $y = xy' + 1/y'$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi titik singgung tingkat tinggi dibahas di Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Contoh paling jernih dari amplop Bab 9 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mensubstitusi balik $x=-f'(p)$ ke persamaan awal sehingga memperoleh rumus $y(p)$ salah [S2].</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi geometris sifat amplop</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan setiap garis $y = Cx + f(C)$ menyinggung kurva amplop tepat di satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan gradien garis sama dengan turunan kurva amplop di titik temu [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik singgung pada $p = C$</li>
    <li>Kesamaan nilai $y$ di titik temu</li>
    <li>Kesamaan gradien $dy/dx = C$</li>
    <li>Visualisasi keluarga garis membentuk parabola</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik $x_0 = -f'(C)$, nilai dan gradien garis umum $y = Cx+f(C)$ tepat sama dengan nilai dan gradien amplop [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi nilai $y$ dan $y'$ kedua kurva di $x_0 = -f'(C)$ lalu cocokkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = -x^2/4$ dan garis $y = Cx + C^2$: titik temu di $x=-2C$ sama-sama bernilai $y=-C^2$, dan turunan amplop $y' = -x/2 = C$ tepat sama dengan gradien garis. Latihan: uji untuk $C=1$ dan $C=-2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Gambar kurva terkomputerisasi dibuat pada modul grafik terpisah [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara visual ketidakunikan IVP [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka amplop hanya memotong melintang garis-garis keluarga umum [S2].</p>
  </details>
  <details>
  <summary><h3>E. Persamaan yang dapat direduksi ke bentuk Clairaut</h3></summary>
  <p><strong>Catatan:</strong> Mengenali substitusi $u = x^2$ atau $v = y^2$ yang mengubah persamaan ke Clairaut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah bentuk seperti $y = 2px + f(p)$ atau $(y')^2$ tersamar ke Clairaut [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji substitusi $X = x^2, Y = y^2$</li>
    <li>Contoh $x y p^2 + (x^2 - y^2)p - xy = 0$</li>
    <li>Penyelesaian via $Y = X P + g(P)$</li>
    <li>Substitusi balik ke $(x,y)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $X = x^2$ dan $Y = y^2$, turunan baru adalah $P = dY/dX = (y/x)(dy/dx) = (y/x)p$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji transformasi kuadrat jika seluruh suku mengandung kombinasi $x^2, y^2,$ dan $xy\,y'$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y^2 = 2xyy' + (y')^2$? Perhatikan yang klasik $y^2 - 2xy p = p^2$: substitusikan $Y=y^2, X=x^2$ hanya bila struktur simetris $p'$; contoh baku $y = x y' + \sqrt{1+(y')^2}$ langsung Clairaut dengan amplop lingkaran $x^2+y^2=1$. Latihan: cek amplop $x^2+y^2=1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus lebih umum masuk ke Lagrange Bab 8 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju Lagrange Bab 8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menganggap $y = 2xy' + (y')^2$ sebagai Clairaut padahal koefisien $x y'$ bukan $1$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Persamaan Lagrange (d'Alembert)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas Clairaut ke bentuk $y = x g(p) + f(p)$ dengan $g(p) \not\equiv p$ sehingga muncul persamaan linear dalam $x(p)$ [S2].</p>
  <details>
  <summary><h3>A. Bentuk baku Lagrange $y = x g(p) + f(p)$</h3></summary>
  <p><strong>Catatan:</strong> Membedakan Lagrange dari Clairaut melalui koefisien $g(p) \ne p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali $g(p)$ dan $f(p)$ serta menurunkan syarat $g(p) \ne p$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $p = y'$</li>
    <li>Bentuk $y = xg(p) + f(p)$</li>
    <li>Kasus $g(p)=p$ kembali ke Clairaut</li>
    <li>Pengaruh $g(p) - p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Lagrange (d'Alembert) berbentuk $y = x g(p) + f(p)$ dengan $g(p) \not\equiv p$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isolasi $y$ di ruas kiri, tulis $y'$ sebagai $p$, lalu pisahkan bagian yang mengalikan $x$ sebagai $g(p)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = 2xy' + (y')^2$: $g(p) = 2p \ne p$ dan $f(p) = p^2$ (Lagrange, bukan Clairaut!). Latihan: identifikasi $g(p)$ dan $f(p)$ pada $y = x(p^2+1) + p$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan tak linear implisit $F(x,y,p)=0$ umum disinggung pada Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 7A [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan $y=2xy'+(y')^2$ dengan mengganti $y'$ langsung menjadi $C$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Reduksi ke persamaan linear orde satu bagi $x(p)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan terhadap $x$ lalu membalik $dp/dx$ menjadi $dx/dp$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $\frac{dx}{dp} + \frac{g'(p)}{g(p)-p} x = \frac{f'(p)}{p - g(p)}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan: $p = g(p) + [xg'(p) + f'(p)]dp/dx$</li>
    <li>Balik menjadi linear dalam $x(p)$</li>
    <li>Faktor integrasi $\mu(p)$</li>
    <li>Solusi parametrik $(x(p), y(p))$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurunkan $y = xg(p)+f(p)$ terhadap $x$ dan membalik $dx/dp$ menghasilkan PD linear $\frac{dx}{dp} + \frac{g'(p)}{g(p)-p}x = \frac{f'(p)}{p-g(p)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan PD linear untuk $x(p)$ memakai faktor integrasi $\mu(p)$, lalu substitusikan kembali ke $y(p) = x(p)g(p)+f(p)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = 2xp + p^2$ ($g=2p, f=p^2$): didapat $dx/dp + (2/p)x = -2$. Faktor $\mu(p)=p^2$ memberi $(xp^2)' = -2p^2 \Rightarrow x(p) = -\frac{2}{3}p + \frac{C}{p^2}$. Latihan: tuliskan $y(p)$ lengkapnya [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Eliminasi $p$ tidak selalu mungkin dilakukan secara elementer [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali Bab 3D dalam peubah $p$ [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik tanda saat memindahkan $p - g(p)$ ke penyebut [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menemukan solusi garis lurus khusus dari $g(p) = p$</h3></summary>
  <p><strong>Catatan:</strong> Akar-akar $p_0$ dari $g(p_0) = p_0$ yang hilang saat membagi $(p - g(p))$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan seluruh solusi garis $y = p_0 x + f(p_0)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selesaikan $g(p) - p = 0$</li>
    <li>Substitusi $p = p_0$ ke PD awal</li>
    <li>Uji apakah termasuk di solusi parametrik</li>
    <li>Beda dengan solusi singular Clairaut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akar riil $p_0$ dari $g(p) = p$ menghasilkan solusi garis lurus $y = p_0 x + f(p_0)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan $g(p)=p$ sebelum membagi dengan $p - g(p)$ lalu uji langsung ke PD awal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = 2xp + p^2$: akar $2p = p$ ialah $p_0 = 0$, memberi solusi $y = 0$. Latihan: cari solusi garis dari $y = xp^2 + p$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak selalu menjadi amplop kurva seperti di Clairaut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kelengkapan solusi Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan solusi $y=0$ akibat pembagian oleh $p$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Membaca dan memeriksa solusi parametrik $(x(p), y(p))$</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi $dy/dx = (dy/dp)/(dx/dp) = p$ untuk menguji jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kebenaran solusi parametrik tanpa eliminasi $p$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $dx/dp$ dan $dy/dp$</li>
    <li>Buktikan rasio $(dy/dp)/(dx/dp) = p$</li>
    <li>Uji titik $(x(p_0), y(p_0))$ ke PD awal</li>
    <li>Interpretasi kurva parametrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(x(p), y(p))$ sah apabila $y'(x) = \frac{dy/dp}{dx/dp} = p$ untuk setiap $p$ dengan $dx/dp \ne 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan $x(p)$ dan $y(p)$ terhadap $p$, lalu bagi keduanya untuk memastikan hasilnya tepat $p$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $x = -2p/3 + C/p^2$ dan $y = 2xp + p^2 = -p^2/3 + 2C/p$: $dx/dp = -2/3 - 2C/p^3$ dan $dy/dp = -2p/3 - 2C/p^2 = p(dx/dp)$ (terbukti!). Latihan: cek titik $C=0$ ($y = -3x^2/4$) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Menggambar kurva parametrik dilakukan pada alat plot grafik [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Uji kendali mutu bagi Bab 8B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan $(x(p), y(p))$ tanpa menguji rasio $(dy/dp)/(dx/dp)$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan praktis Clairaut vs Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Tabel pembeda cepat sebelum memilih metode penyelesaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah kedua persamaan dan memprediksi bentuk solusi umumnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Clairaut: $g(p)=p$, solusi umum garis + amplop</li>
    <li>Lagrange: $g(p)\ne p$, solusi parametrik + garis khusus</li>
    <li>Waktu hitung relatif</li>
    <li>Penggunaan di Bab 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kunci pemilah adalah nilai selisih $g(p) - p$: identik nol berarti Clairaut, selain itu Lagrange [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek $g(p) - p$ terlebih dulu agar tidak membuang langkah integrasi yang tak perlu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan $y=xp+p^3$ (Clairaut, langsung $y=Cx+C^3$) vs $y=-xp+p^3$ (Lagrange, perlu PD linear dalam $x(p)$). Latihan: klasifikasikan tiga persamaan bentuk $y = x\phi(p)+\psi(p)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 8 menuju solusi singular umum Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 7–8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur rumus parametrik Clairaut ke dalam persamaan Lagrange [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Solusi Singular</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas amplop keluarga kurva satu-parameter, metode $c$-diskriminan, dan metode $p$-diskriminan [S2].</p>
  <details>
  <summary><h3>A. Pengertian solusi umum, khusus, dan singular</h3></summary>
  <p><strong>Catatan:</strong> Tiga kategori solusi persamaan diferensial orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan solusi singular dari solusi khusus biasa [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi umum: memuat konstanta $C$</li>
    <li>Solusi khusus: diperoleh dengan memilih nilai $C$</li>
    <li>Solusi singular: tak diperoleh dari nilai $C$ mana pun</li>
    <li>Konteks amplop geometris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi singular adalah solusi PD yang tidak dapat diperoleh dari solusi umum $\Phi(x,y,C)=0$ untuk nilai konstanta $C$ mana pun (termasuk $\pm\infty$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kandidat solusi bisa dihasilkan dengan menyetel $C$ tetap atau mengambil limit $C \to \pm\infty$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = xy' + (y')^2$, parabola $y = -x^2/4$ bukan garis lurus sehingga mustahil diperoleh dari keluarga garis $y = Cx + C^2$. Latihan: cek apakah $y=0$ pada $y'=y^2$ merupakan solusi singular atau khusus [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi titik ekstrem (<em>tac-locus, cusp-locus</em>) dirujuk singkat pada Bab 9D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mengangkat hasil Bab 7C ke teori umum [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap solusi yang hilang saat membagi nol sebagai singular padahal sering kali hanya solusi khusus [S2].</p>
  </details>
  <details>
  <summary><h3>B. Metode $c$-diskriminan dari keluarga kurva $\Phi(x,y,C)=0$</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi $C$ dari $\Phi=0$ dan $\partial\Phi/\partial C = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari kandidat amplop dari solusi umum [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $\Phi(x,y,C) = 0$</li>
    <li>Turunan parsial $\partial\Phi/\partial C = 0$</li>
    <li>Eliminasi $C$ menghasilkan $c$-diskriminan</li>
    <li>Wajib uji kembali ke PD awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lokus $c$-diskriminan diperoleh dengan mengeliminasi $C$ dari sistem $\Phi(x,y,C) = 0$ dan $\frac{\partial \Phi}{\partial C} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan solusi umum terhadap $C$, pecahkan $C$ dalam $(x,y)$, substitusikan kembali, lalu uji ke PD awal [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\Phi = y - Cx - C^2 = 0$: $\Phi_C = -x - 2C = 0 \Rightarrow C = -x/2$, sehingga diperoleh $y + x^2/2 - x^2/4 = 0 \Rightarrow y = -x^2/4$. Uji ke PD awal: cocok! Latihan: cari $c$-diskriminan $(x-C)^2 + y^2 = 1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Lokus $c$-diskriminan juga dapat memuat lokus simpul/cusp bukan amplop [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai bersama $p$-diskriminan Bab 9C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyatakan hasil eliminasi $C$ sebagai solusi singular tanpa mengujinya ke PD awal [S2].</p>
  </details>
  <details>
  <summary><h3>C. Metode $p$-diskriminan langsung dari $F(x,y,p)=0$</h3></summary>
  <p><strong>Catatan:</strong> Mengeliminasi $p$ dari $F=0$ dan $\partial F/\partial p = 0$ tanpa mencari solusi umum dulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kandidat solusi singular langsung dari PD aslinya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $F(x,y,p) = 0$</li>
    <li>Turunan parsial $\partial F/\partial p = 0$</li>
    <li>Eliminasi $p$ menghasilkan $p$-diskriminan</li>
    <li>Wajib uji substitusi balik ke PD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lokus $p$-diskriminan diperoleh dengan mengeliminasi $p$ dari $F(x,y,p)=0$ dan $\frac{\partial F}{\partial p} = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $F(x,y,p)=0$, cari akar $F_p = 0$ untuk $p$, substitusikan ke $F=0$, lalu cek apakah benar solusi PD [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $F = p^2 + xp - y = 0$: $F_p = 2p + x = 0 \Rightarrow p = -x/2$, menghasilkan $x^2/4 - x^2/2 - y = 0 \Rightarrow y = -x^2/4$. Latihan: cari $p$-diskriminan $y = px + p^3$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat menghasilkan <em>tac-locus</em> yang bukan solusi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Alat verifikasi cepat sebelum menyelesaikan PD implisit [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan langkah uji balik sehingga memasukkan lokus bukan solusi [S2].</p>
  </details>
  <details>
  <summary><h3>D. Membedakan amplop asli dari lokus ekstraneous</h3></summary>
  <p><strong>Catatan:</strong> Mengenal <em>cusp-locus</em>, <em>node-locus</em>, dan <em>tac-locus</em> secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring lokus palsu hasil diskriminan dengan satu uji substitusi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplop muncul di kedua diskriminan dan memenuhi PD</li>
    <li>Lokus cusp/node tidak memenuhi PD</li>
    <li>Lokus singgung (<em>tac-locus</em>) tidak memenuhi PD</li>
    <li>Aturan emas: uji substitusi ke PD</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kandidat dari $c$- atau $p$-diskriminan merupakan solusi singular hanya bila memenuhi $F(x, y, y') = 0$ identik dan tidak termuat pada keluarga umum [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $y'(x)$ dari kurva kandidat lalu masukkan $(x, y, y')$ ke PD awal; tolak segera bila tidak menghasilkan $0=0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada keluarga kubik $y = (x-C)^3$, $c$-diskriminan memberi $y=0$ (uji ke $y' = 3y^{2/3}$: sah!), namun pada keluarga parabola tertentu garis cusp dapat gagal saat diuji balik. Latihan: uji kandidat $(x-C)^2 - y^3 = 0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori singularitas manifold penuh di luar Buku 01 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh faktor dalam $p$-diskriminan otomatis merupakan solusi singular [S2].</p>
  </details>
  <details>
  <summary><h3>E. Implikasi solusi singular pada ketidakunikan masalah nilai awal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua solusi berbeda dapat melewati satu titik pada amplop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan hubungan solusi singular dengan kegagalan syarat Lipschitz [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pada amplop memiliki gradien $F_p = 0$</li>
    <li>Kegagalan syarat $\partial f/\partial y$ terbatas</li>
    <li>Contoh dua solusi melalui $(0,0)$</li>
    <li>Jembatan ke Buku 02</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di sepanjang amplop berlaku $F_p = 0$, sehingga turunan $\partial f/\partial y$ biasanya tak terbatas dan syarat keunikan Lipschitz gagal [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara eksplisit dua solusi berbeda yang sama-sama memenuhi $(x_0, y_0)$ pada amplop [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = 2\sqrt{|y|}$ dengan $y(0)=0$: baik $y \equiv 0$ (amplop/singular) maupun $y = x^2$ (untuk $x \ge 0$) memenuhi IVP tersebut. Latihan: sebutkan dua solusi pada $y = xy' + (y')^2$ melalui $(2, -1)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Teorema Picard-Lindelöf berada di Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan memberi jembatan resmi ke Buku 02 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan IVP orde satu selalu memiliki solusi tunggal di semua titik [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Persamaan dengan Koefisien Berbentuk Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas reduksi persamaan hampir-homogen $y' = F\left(\frac{ax+by+c}{dx+ey+f}\right)$ melalui translasi atau substitusi linear [S2].</p>
  <details>
  <summary><h3>A. Kasus garis berpotongan ($ae - bd \ne 0$)</h3></summary>
  <p><strong>Catatan:</strong> Translasi titik potong $(h, k)$ ke titik asal baru $(X, Y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan konstanta $c$ dan $f$ agar persamaan menjadi homogen [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem $ah + bk + c = 0$, $dh + ek + f = 0$</li>
    <li>Uji determinan $ae - bd \ne 0$</li>
    <li>Pergeseran $x = X + h, y = Y + k$</li>
    <li>Penyelesaian memakai Bab 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $ae - bd \ne 0$, translasi $x = X + h, y = Y + k$ dengan $(h,k)$ titik potong kedua garis mengubah persamaan menjadi homogen murni $\frac{dY}{dX} = F\left(\frac{aX+bY}{dX+eY}\right)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan SPL $2\times 2$ untuk $(h,k)$, ganti $(x,y)$ dengan $(X,Y)$, selesaikan sebagai homogen Bab 1, lalu kembalikan $X=x-h, Y=y-k$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (x+y-3)/(x-y-1)$: $h+k=3, h-k=1 \Rightarrow (h,k)=(2,1)$. Menjadi $dY/dX = (X+Y)/(X-Y)$ yang homogen! Latihan: selesaikan hingga kembali ke $(x,y)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila $ae - bd = 0$, gunakan kasus garis sejajar Bab 10B [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas langsung Bab 1 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda ketika mengembalikan $X = x - h$ menjadi $X = x + h$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Kasus garis sejajar ($ae - bd = 0$)</h3></summary>
  <p><strong>Catatan:</strong> Substitusi linear $u = ax + by$ langsung memisahkan variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi kasus sejajar menjadi persamaan terpisah tanpa translasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio $d/a = e/b = m$</li>
    <li>Substitusi $u = ax + by$</li>
    <li>Turunan $u' = a + b y'$</li>
    <li>Pemisahan variabel $(u, x)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $dx+ey = m(ax+by)$, substitusi $u = ax+by$ memberi $\frac{du}{dx} = a + b F\left(\frac{u+c}{mu+f}\right)$ yang terpisah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik keluar faktor $m$, terapkan $u = ax+by$, pisahkan variabel, lalu kembalikan $u$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (x+y+1)/(2x+2y-1)$: tetapkan $u=x+y$, maka $u'-1 = (u+1)/(2u-1) \Rightarrow u' = 3u/(2u-1)$, terpisah! Latihan: integralkan hingga selesai [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila $b = 0$ (sudah terpisah sejak awal) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap langsung Bab 10A [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa mencari titik potong SPL saat determinan nol [S2].</p>
  </details>
  <details>
  <summary><h3>C. Persamaan isobarik (bobot pangkat berbeda bagi $x$ dan $y$)</h3></summary>
  <p><strong>Catatan:</strong> Substitusi $y = v x^m$ ketika skala $x \to tx, y \to t^m y$ menjaga derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari bobot $m$ sehingga persamaan tereduksi ke terpisah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji skala $x \to tx, y \to t^m y$</li>
    <li>Bobot $y' \to t^{m-1} y'$</li>
    <li>Penyetaraan derajat semua suku</li>
    <li>Substitusi $y = v x^m$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan disebut isobarik berbobot $m$ bila penugasan $y = v x^m$ menghasilkan persamaan terpisah dalam $(x, v)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pangkat $t$ pada tiap suku saat $x \to tx, y \to t^m y, dy \to t^m dy$, lalu pecahkan $m$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (y^2 + x)/x^2$: coba $y = v x^m$; derajat suku $y' \sim m-1$, $y^2/x^2 \sim 2m-2$, $x/x^2 \sim -1$. Samakan $m-1 = -1$ memberi $m=0$; uji $y' = (y^2+x^{-2})$ cocok dengan $m=-1$ ($y=v/x$). Latihan: uji $m$ pada $y' = (2xy + 1)/x^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode simetri Lie penuh berada di mata kuliah lanjut [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Generalisasi Bab 1B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pangkat $t^{m-1}$ milik $dy/dx$ saat menyeimbangkan derajat [S2].</p>
  </details>
  <details>
  <summary><h3>D. Substitusi linear $u = ax + by + c$ pada $y' = f(ax+by+c)$</h3></summary>
  <p><strong>Catatan:</strong> Mengubah langsung menjadi persamaan otonom terpisah dalam $u$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $y' = f(ax+by+c)$ dalam tiga langkah [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $u = ax+by+c$</li>
    <li>$du/dx = a + b f(u)$</li>
    <li>Integrasi $du/(a+bf(u)) = dx$</li>
    <li>Cek solusi konstan $a+bf(u_0)=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $u = ax+by+c$ mengubah $y' = f(ax+by+c)$ menjadi persamaan terpisah $u' = a + bf(u)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Differensialkan $u$, substitusi $y'=f(u)$, pisahkan $u$ dan $x$, lalu catat pula akar $a+bf(u_0)=0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (x+y+1)^2$: $u=x+y+1 \Rightarrow u' = 1+u^2 \Rightarrow \arctan u = x + C \Rightarrow x+y+1 = \tan(x+C)$. Latihan: selesaikan $y' = \sin(x-y)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bentuk tak linear di luar argumen tunggal [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan di Bab 17 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan $u' = f(u)$ tanpa menambahkan konstanta $a$ atau mengalikan $b$ [S1].</p>
  </details>
  <details>
  <summary><h3>E. Uji cepat mengenali kelas reduksi sebelum menghitung</h3></summary>
  <p><strong>Catatan:</strong> Alur keputusan singkat dari tampilan persamaan ke substitusi tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih substitusi paling pendek dalam satu menit [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek rasio linear: hitung $ae-bd$</li>
    <li>Cek argumen tunggal $f(ax+by+c)$</li>
    <li>Cek isobarik $y=vx^m$</li>
    <li>Verifikasi satu turunan balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan substitusi mengikuti urutan usaha terendah: $f(ax+by+c) \to$ sejajar $\to$ berpotongan $\to$ isobarik [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba bentuk paling sederhana terlebih dulu dan hindari aljabar panjang yang tidak perlu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = \cos(2x+y)$, langsung pilih $u=2x+y$ (bukan translasi titik potong!). Latihan: pilih metode bagi $y'=(2x-y+1)/(4x-2y+3)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 10 menuju kesalahan umum Bab 11 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan tabel klasifikasi Bab 16 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan translasi titik potong pada persamaan yang hanya memuat $f(ax+by+c)$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Metode Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kekeliruan paling sering muncul saat menyelesaikan persamaan diferensial orde satu beserta koreksinya [S1].</p>
  <details>
  <summary><h3>A. Salah membedakan eksak, homogen, dan Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Gejala memaksakan metode yang tidak memenuhi syarat uji awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan tiga uji awal 10 detik sebelum berhitung [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji homogen: skala $tx, ty$</li>
    <li>Uji eksak: $M_y = N_x$</li>
    <li>Uji Bernoulli: $y'+Py=Qy^n$</li>
    <li>Tindakan berhenti bila uji gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap metode khusus mempunyai syarat perlu eksplisit yang wajib lulus sebelum integrasi dimulai [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis hasil uji awal satu baris (misal '$M_y=2x=N_x$, lulus eksak') [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x^2+y)\,dx + (x-y^2)\,dy = 0$: bukan homogen (derajat 2 vs 1), melainkan eksak ($M_y=1=N_x$)! Latihan: klasifikasikan $xy' + 2y = x y^3$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tabel lengkap klasifikasi ada di Bab 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman kritis Bab 1–10 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengintegralkan $M$ terhadap $x$ tanpa mengecek apakah $M_y = N_x$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Lupa menambahkan fungsi sisa $h(y)$ pada persamaan eksak</h3></summary>
  <p><strong>Catatan:</strong> Menulis $\psi = \int M\,dx + C$ sehingga suku murni $y$ hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi keberadaan $h(y)$ lewat penurunan balik $\psi_y = N$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta integrasi parsial terhadap $x$ adalah fungsi $h(y)$</li>
    <li>Pengecekan $\psi_y$ wajib sama dengan $N$</li>
    <li>Deteksi suku murni $y$ terlewat</li>
    <li>Koreksi cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Integral parsial $\int M(x,y)\,dx$ selalu menyisakan fungsi sebarang $h(y)$ yang hanya ditentukan oleh $\psi_y = N$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $+ h(y)$ dengan tegas di setiap baris hingga selesai diturunkan dan dicocokkan terhadap $N$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(2x)\,dx + (3y^2)\,dy = 0$, menulis $\psi = x^2 + C$ kehilangan suku $y^3$ dari $h(y)$. Latihan: cek solusi $\psi=x^2+y^3=C$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Sama untuk kasus terbalik $\int N\,dy + g(x)$ [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pengingat Bab 2B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus $y^3$ karena dianggap bukan bagian dari integral terhadap $x$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Kehilangan solusi trivial atau solusi garis saat membagi</h3></summary>
  <p><strong>Catatan:</strong> Pembagian oleh $y^n$, $F(v)-v$, atau $p-g(p)$ tanpa mencatat akar nolnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar kandidat solusi hilang sebelum membagi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Catat akar penyebut $= 0$</li>
    <li>Uji langsung tiap akar ke PD awal</li>
    <li>Gabungkan ke laporan akhir</li>
    <li>Cek kasus IVP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi pembagian $A/B$ hanya sah pada himpunan $B \ne 0$; setiap cabang $B = 0$ wajib diuji terpisah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri kotak kecil berlabel <code>Cek nol:</code> tepat di sebelah setiap langkah pemisahan variabel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bernoulli $y' = y^2$ ($y(0)=0$), pembagian $y^2$ menghilangkan solusi unik $y \equiv 0$. Latihan: cari solusi hilang pada $y' = (y-1)(y+2)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kelengkapan teoretis dibahas di Bab 15 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1C, 3E, 5D, dan 8C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembagian oleh ekspresi variabel aman untuk semua nilai $x$ dan $y$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Salah tanda dan lupa faktor $(1-n)$ pada Bernoulli/Riccati</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan aljabar khas saat mengubah $v = y^{1-n}$ atau $y = y_1 + 1/v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ulang tanda $v'$ sebelum mengintegralkan PD linear [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bernoulli: $v' + (1-n)Pv = (1-n)Q$</li>
    <li>Riccati: $v' + (Q+2Ry_1)v = -R$</li>
    <li>Uji satu titik turunan balik</li>
    <li>Pencegahan salah balik pangkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda negatif dari $(1-n)$ saat $n>1$ membalik tanda koefisien $P$ sekaligus $Q$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis aturan rantai $v' = (1-n)y^{-n}y'$ di baris tersendiri sebelum mengganti $y'$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' + 3y = xy^2$ ($n=2$), menulis $v' + 3v = -x$ keliru; benar adalah $v' - 3v = -x$. Latihan: cek tanda pada Riccati $y' = 1 + y^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas galat aritmetika simbolik komputer [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Pengingat langsung Bab 5B dan 6B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengalikan $(1-n)$ ke ruas kanan $Q(x)$ dan lupa ke $P(x)$ [S1].</p>
  </details>
  <details>
  <summary><h3>E. Lupa mengembalikan peubah substitusi ke $(x, y)$</h3></summary>
  <p><strong>Catatan:</strong> Berhenti pada jawaban dalam $(x, v)$ atau $(X, Y)$ tanpa substitusi balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan cek akhir variabel sesuai pertanyaan awal [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogen: $v = y/x$</li>
    <li>Bernoulli: $y = v^{1/(1-n)}$</li>
    <li>Translasi: $X = x-h, Y = y-k$</li>
    <li>Uji titik awal $(x_0, y_0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban akhir PD dalam $(x,y)$ tidak boleh lagi memuat variabel bantu ($v, u, X, Y$) kecuali parameter parametrik $p$ yang dinyatakan jelas [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari variabel asli yang diminta di soal dan cocokkan dengan ekspresi akhir [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $v = -x^2 + Cx$ pada Bab 5B ($v=y^{-1}$), wajib ditulis $y = 1/(Cx - x^2)$. Latihan: kembalikan $Y^2 = C X$ dengan $(h,k)=(2,1)$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 11 menuju latihan Bab 12–13 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Disiplin akhir sebelum masuk ke latihan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan syarat awal $(x_0, y_0)$ langsung ke $v(x)$ tanpa mengonversi $y_0$ menjadi $v_0$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Bernoulli dan Riccati</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima paket latihan berjenjang untuk mengasah kefasihan substitusi Bernoulli dan Riccati [S1][S2].</p>
  <details>
  <summary><h3>A. Latihan Bernoulli dengan eksponen positif bulat ($n=2, 3$)</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembagian $y^n$ dan penentuan $v = y^{-1}$ atau $y^{-2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua persamaan Bernoulli klasik sampai solusi eksplisit [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus $n=2$: $v=y^{-1}$</li>
    <li>Kasus $n=3$: $v=y^{-2}$</li>
    <li>Cek solusi trivial $y \equiv 0$</li>
    <li>Substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $n=2, 3$, $v' + (1-n)Pv = (1-n)Q$ menghasilkan persamaan linear standar [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $P, Q, n$, konversi ke linear $v$, selesaikan, lalu balikkan ke $y$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' + y = y^3$ ($n=3, v=y^{-2}$): $v' - 2v = -2 \Rightarrow v = 1 + Ce^{2x} \Rightarrow y = \pm (1+Ce^{2x})^{-1/2}$. Latihan: selesaikan $xy' + y = y^2 \ln x$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $n$ pecahan ada di subbab B [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan cabang $\pm$ saat mengambil akar kuadrat dari $v = y^{-2}$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Latihan Bernoulli dengan eksponen pecahan dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Kasus $n = 1/2$ dan $n = -1$ yang sering muncul pada model fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $1-n$ dengan tepat untuk pecahan dan negatif [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus $n=1/2$: $v = \sqrt{y}$</li>
    <li>Kasus $n=-1$: $v = y^2$</li>
    <li>Periksa domain $y > 0$ untuk $n=1/2$</li>
    <li>Verifikasi titik awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n=-1$, $1-n = 2$ dan $v = y^2$ memberi $v' + 2Pv = 2Q$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati dengan tanda $1-(-1)=2$ dan pembatasan $y \ge 0$ saat ada $\sqrt{y}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' + \frac{1}{x}y = \frac{1}{y}$ ($n=-1, v=y^2$): $v' + \frac{2}{x}v = 2 \Rightarrow (x^2 v)' = 2x^2 \Rightarrow y^2 = \frac{2}{3}x + \frac{C}{x^2}$. Latihan: selesaikan $y' + y = xy^{1/2}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakunikan $y(0)=0$ untuk $n=1/2$ masuk ke Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5A–D [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $y=0$ adalah solusi untuk $n=-1$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Latihan Riccati dengan solusi khusus diberikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada reduksi bersih $y = y_1 + 1/v$ ke linear orde satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua soal Riccati hingga solusi umum tertutup [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kebenaran $y_1$ terlebih dulu</li>
    <li>Hitung $Q + 2Ry_1$</li>
    <li>Selesaikan PD linear $v$</li>
    <li>Tulis $y = y_1 + 1/v$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan linear hasil reduksi ialah $v' + (Q + 2Ry_1)v = -R$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $P, Q, R, y_1$ di satu baris sebelum menghitung koefisien persamaan $v$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = y^2 - 2xy + x^2 + 1$ ($y_1 = x$): $Q=-2x, R=1 \Rightarrow Q+2Ry_1 = 0$, sehingga $v' = -1 \Rightarrow v = C-x$, memberi $y = x + \frac{1}{C-x}$. Latihan: selesaikan $y' = \frac{1}{x^2} + \frac{y}{x} - y^2$ dengan $y_1 = 1/x$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pencarian $y_1$ mandiri dilatih di Bab 12D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali $y_1$ ke $1/v$ di akhir jawaban [S2].</p>
  </details>
  <details>
  <summary><h3>D. Latihan menebak solusi khusus Riccati sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mencari $y_1$ berbentuk konstanta, linear, atau $a/x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan $y_1$ dan menuntaskan solusinya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan $y_1 = c$</li>
    <li>Tebakan $y_1 = ax+b$</li>
    <li>Tebakan $y_1 = a/x$</li>
    <li>Penyelesaian penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat $y_1$ harus menyamakan koefisien seluruh pangkat $x$ di kedua ruas [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba bentuk paling sederhana terlebih dulu, uji substitusi, baru jalankan Bab 12C [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = 2x^2 - y^2 + 1$: uji $y_1 = ax$ memberi $a = 2x^2 - a^2 x^2 + 1 \Rightarrow a = \sqrt{2}$ tidak cocok dengan $1$; ganti contoh $y' = x^2 - y^2 + 1$ memberi $y_1 = x$. Latihan: cari $y_1$ konstan untuk $y' = y^2 - 3y + 2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Riccati Bessel yang tak ber-solusi elementer di luar Bab 12 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa sesudah hanya menyamakan suku berpangkat tertinggi [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan masalah nilai awal Bernoulli dan Riccati</h3></summary>
  <p><strong>Catatan:</strong> Menentukan $C$ dan interval validitas terbuka maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengunci $C$ dan mengidentifikasi asimtot vertikal solusi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $(x_0, y_0)$</li>
    <li>Deteksi titik penyebut nol</li>
    <li>Interval terbuka memuat $x_0$</li>
    <li>Verifikasi turunan di $x_0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval validitas maksimum terbatas pada titik tempat penyebut solusi meledak ($\to \pm\infty$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai $x$ yang membuat penyebut $y$ nol lalu pilih selang terbuka yang memuat $x_0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = x + \frac{1}{2-x}$ dengan $y(0) = 0{,}5$: penyebut nol di $x=2$, sehingga interval validitas memuat $0$ ialah $(-\infty, 2)$. Latihan: cari interval untuk $y = \frac{1}{1-x}$ dengan $y(2)=-1$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema ledakan waktu terbatas penuh dibahas di Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan domain $(-\infty, \infty)$ meski penyebut menjadi nol di $x=2$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Eksak dan Faktor Integrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih uji keeksakan, konstruksi potensial $\psi$, serta pencarian $\mu(x)$, $\mu(y)$, dan $\mu = x^a y^b$ [S1][S2].</p>
  <details>
  <summary><h3>A. Latihan uji eksak dan pencarian fungsi potensial</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan dua persamaan eksak dengan metode integrasi bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\psi(x,y) = C$ dan memverifikasi $\psi_x=M, \psi_y=N$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $M_y = N_x$</li>
    <li>Integrasi $\int M\,dx + h(y)$</li>
    <li>Cari $h'(y)$ dari $N$</li>
    <li>Verifikasi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi potensial tepat bila $\psi_x = M$ dan $\psi_y = N$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan uji eksak lebih dulu lalu verifikasi turunan parsial akhir [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(3x^2 + 2y^2)\,dx + (4xy - 1)\,dy = 0$: $M_y=4y=N_x$; didapat $\psi = x^3 + 2xy^2 - y = C$. Latihan: selesaikan $(y\cos xy + 2x)\,dx + (x\cos xy + 1)\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan medan 3D [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2A–B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menurunkan $\sin(xy)$ terhadap $y$ sehingga lupa faktor $x$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Latihan faktor integrasi $\mu(x)$</h3></summary>
  <p><strong>Catatan:</strong> Menemukan $\mu(x)$ dari $(M_y - N_x)/N$ lalu menuntaskan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keeksakan sesudah dikali $\mu(x)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $(M_y-N_x)/N$</li>
    <li>Integralkan untuk $\mu(x)$</li>
    <li>Kalikan ke PD</li>
    <li>Cari $\psi(x,y)=C$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku: $\mu(x) = \exp\left(\int \frac{M_y - N_x}{N}\,dx\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh variabel $y$ hilang pada rasio sebelum mengintegralkan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x^2+y^2+x)\,dx + xy\,dy = 0$: $(M_y-N_x)/N = (2y-y)/(xy) = 1/x \Rightarrow \mu(x)=x$. Hasil: $\frac{x^4}{4} + \frac{x^2 y^2}{2} + \frac{x^3}{3} = C$. Latihan: cek $x=0$ sebagai solusi [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk $\mu(y)$ dilatih pada subbab C [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor $\mu(x)$ pada suku ketiga $+x\,dx$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Latihan faktor integrasi $\mu(y)$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $(N_x - M_y)/M$ ketika uji $\mu(x)$ gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda dan penyebut $\mu(y)$ dengan tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $\mu(x)$ gagal dulu</li>
    <li>Hitung $(N_x-M_y)/M$</li>
    <li>Cari $\mu(y)$</li>
    <li>Selesaikan eksaknya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku: $\mu(y) = \exp\left(\int \frac{N_x - M_y}{M}\,dy\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh persamaan dengan $\mu(y)$ lalu cek ulang $M_y = N_x$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y\,dx + (x^2 y - x)\,dy = 0$: $(N_x-M_y)/M = (2xy - 1 - 1)/y$ gagal; coba $\mu(x,y) = x^{-2}$ di subbab D atau balik $M,N$ untuk uji lain: pada $(y^2)\,dx + (xy - 1)\,dy = 0$, $(N_x-M_y)/M = (y-2y)/y^2 = -1/y \Rightarrow \mu(y)=1/y$. Hasil: $xy - \ln|y| = C$. Latihan: uji $y=0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pola gabungan $x^a y^b$ ada di subbab D [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 3C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\mu(y)=e^{\int (1/y)dy}=y$ padahal tanda minus menghasilkan $1/y$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Latihan faktor integrasi monom $\mu = x^a y^b$</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pasangan $(a,b)$ lewat penyamaan koefisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecahkan SPL $2\times 2$ untuk $(a,b)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalikan $x^a y^b$ ke PD</li>
    <li>Bandingkan $(x^ay^bM)_y$ dan $(x^ay^bN)_x$</li>
    <li>Selesaikan $(a,b)$</li>
    <li>Cari potensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien setiap suku $x^p y^q$ wajib identik di kedua sisi syarat keeksakan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu persamaan linear untuk tiap kelompok monom sejenis [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y(1+xy)\,dx + x(1-xy)\,dy = 0$: uji $x^a y^b$ atau $z=xy$ memberi $\mu = 1/(xy)^2$ ($a=-2, b=-2$). Hasil: $-1/(xy) + \ln|x/y| = C$. Latihan: verifikasi keeksakan sesudah dikali $x^{-2}y^{-2}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk suku-suku aljabar berpangkat [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 4C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menjumlahkan eksponen $y^{b+1}$ saat diturunkan menjadi $(b+1)y^b$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan pengelompokan cepat dan verifikasi IVP</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pola $d(xy), d(x/y)$ untuk mengunci $C$ dari $(x_0, y_0)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalan tercepat dan mengaudit jawabannya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola $d(xy), d(x/y), d(\ln(x/y))$</li>
    <li>Substitusi $(x_0, y_0)$</li>
    <li>Cek garis singularitas</li>
    <li>Turunan implisit verifikasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi balik turunan implisit menjamin solusi bebas galat tanda [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan dulu suku simetris sebelum mengambil jalur integrasi panjang [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(y + 2xy^2)\,dx + (x + 2x^2y)\,dy = 0$: langsung terlihat $d(xy) + 2xy\,d(xy) = 0 \Rightarrow xy + x^2 y^2 = C$. Untuk $(1,1)$, $C=2$. Latihan: verifikasi dengan $M_y=N_x$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 menuju lintasan ortogonal Bab 14 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2C–E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Terburu-buru memakai rumus $\mu(x)$ pada persamaan yang sejak awal sudah eksak [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita Lintasan Ortogonal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan diferensial orde satu pada pencarian keluarga kurva yang memotong tegak lurus keluarga kurva asal [S2].</p>
  <details>
  <summary><h3>A. Eliminasi parameter $C$ dari keluarga kurva awal</h3></summary>
  <p><strong>Catatan:</strong> Langkah pertama sebelum membalik kemiringan: hapus $C$ dari sistem $F=0, F'=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh PD orde satu bagi keluarga kurva awal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunkan $F(x,y,C)=0$ secara implisit terhadap $x$</li>
    <li>Eliminasi $C$ menggunakan persamaan awal</li>
    <li>Tulis sebagai $y' = f(x,y)$</li>
    <li>Cek nilai di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PD keluarga kurva diperoleh dengan mengeliminasi konstanta $C$ dari $F(x,y,C)=0$ dan $\frac{d}{dx}F(x,y,C)=0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan langsung membalik gradien sebelum konstanta $C$ benar-benar lenyap [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk keluarga parabola $y = Cx^2$: $y' = 2Cx$, eliminasi $C = y/x^2$ memberi $y' = 2y/x$. Latihan: cari PD bagi keluarga lingkaran $x^2+y^2 = C^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus keluarga dua parameter menghasilkan ODE orde dua [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 14B–E dan Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik kemiringan $y' = 2Cx$ menjadi $-1/(2Cx)$ tanpa mengeliminasi $C$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Syarat tegak lurus $y'_{\perp} = -1/f(x,y)$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun PD bagi lintasan ortogonal dengan kebalikan negatif gradien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk dan menyelesaikan PD lintasan ortogonal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian dua gradien $= -1$</li>
    <li>Ganti $y'$ menjadi $-1/y'$ (atau $f \to -1/f$)</li>
    <li>Selesaikan PD baru (terpisah/eksak/homogen)</li>
    <li>Interpretasi bentuk kurva</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan ortogonal bagi keluarga $y' = f(x,y)$ memenuhi $y' = -\frac{1}{f(x,y)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Balikkan pecahan ruas kanan dan ganti tandanya, lalu pilih metode orde satu yang tepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 14A ($y' = 2y/x$): lintasan ortogonal memenuhi $y' = -x/(2y) \Rightarrow 2y\,dy = -x\,dx \Rightarrow \frac{1}{2}x^2 + y^2 = K$ (keluarga elips!). Latihan: cari ortogonal bagi $x^2 + y^2 = C^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Lintasan isogonal (sudut $\alpha \ne 90^\circ$) hanya disinggung singkat di Bab 18 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi geometris utama orde satu [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan tanda minus saat membalik gradien [S2].</p>
  </details>
  <details>
  <summary><h3>C. Lintasan ortogonal dalam koordinat polar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan syarat $r\,d\theta/dr = -1/(r\,d\theta/dr)$ menjadi $(dr/d\theta)_{\perp} = -r^2 (d\theta/dr)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari ortogonal bagi kardioida $r = C(1+\cos\theta)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus sudut $\tan\psi = r/(dr/d\theta)$</li>
    <li>Syarat tegak lurus $\cot\psi_{\perp} = -\tan\psi$</li>
    <li>Ganti $dr/d\theta$ dengan $-r^2/(dr/d\theta)$</li>
    <li>Substitusi kembali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam koordinat polar, keluarga ortogonal diperoleh dengan mengganti $\frac{dr}{d\theta}$ menjadi $-r^2 \frac{d\theta}{dr}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi $C$ terlebih dulu di $(r,\theta)$, ganti $dr/d\theta \to -r^2/(dr/d\theta)$, lalu selesaikan PD terpisah [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $r = C(1-\cos\theta)$: $dr/d\theta = C\sin\theta = r\sin\theta/(1-\cos\theta)$; ortogonalnya $dr/d\theta = -r(1-\cos\theta)/\sin\theta$ yang menghasilkan $r = K(1+\cos\theta)$ (swadual!). Latihan: cari ortogonal $r = C\cos\theta$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan konformal kompleks dibahas di Analisis Kompleks [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1E ke Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan Kartesius $-1/(dr/d\theta)$ pada koordinat polar tanpa faktor $r^2$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Keluarga swadual (<em>self-orthogonal</em>)</h3></summary>
  <p><strong>Catatan:</strong> Keluarga kurva yang lintasan ortogonalnya berbentuk keluarga serupa itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan parabola kofokal $y^2 = 4C(x+C)$ bersifat swadual [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengertian swadual</li>
    <li>Uji kesamaan bentuk PD asal dan PD ortogonal</li>
    <li>Contoh parabola kofokal</li>
    <li>Kaitan dengan medan listrik-ekipotensial</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu keluarga disebut swadual bila PD ortogonalnya ekuivalen dengan PD keluarga asalnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bentuk eksplisit $F(x,y,y')=0$ sebelum dan sesudah substitusi $y' \to -1/y'$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada parabola kofokal $y^2 = 4C(x+C)$: eliminasi $C$ memberi $y = 2xy' + y(y')^2$. Mengganti $y' \to -1/y'$ memberi $y = -2x/y' + y/(y')^2 \Rightarrow y(y')^2 + 2xy' = y$ (persis sama!). Latihan: uji $xy=C$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai contoh verifikasi elegan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan pada Bab 18 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva yang tampak mirip selalu swadual tanpa memeriksa PD-nya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi fisik: garis arus dan garis ekipotensial</h3></summary>
  <p><strong>Catatan:</strong> Kaitan langsung dengan perpindahan panas 2D dan elektrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan keluarga solusi sebagai isoterm dan aliran kalor [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isoterm ($T = C$) vs arah aliran kalor</li>
    <li>Ekipotensial ($V = C$) vs garis medan listrik</li>
    <li>Tafsir gradien $\nabla\psi$ tegak lurus kurva level</li>
    <li>Uji satu titik potong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gradien $\nabla \psi = (\psi_x, \psi_y)$ selalu tegak lurus terhadap kurva level $\psi(x,y) = C$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan salah satu keluarga dari pengukuran/rumus fisik lalu cari pasangan ortogonalnya lewat Bab 14B [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika garis ekipotensial berupa lingkaran konsentris $x^2+y^2 = C^2$, garis medan listriknya adalah sinar radial $y = Kx$. Latihan: tafsirkan keluarga hiperbola $xy=C$ dan ortogonalnya $x^2-y^2=K$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Laplace penuh berada pada cabang PDP (Rumpun 08) [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 menuju kelengkapan solusi Bab 15 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar garis medan listrik memotong miring garis ekipotensial [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir Kelengkapan Solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit apakah solusi yang diperoleh sudah memuat keluarga umum, solusi hilang, dan solusi singular secara utuh [S2][S3].</p>
  <details>
  <summary><h3>A. Definisi himpunan solusi lengkap orde satu</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan seluruh solusi umum, khusus yang hilang, dan singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan solusi lengkap tanpa celah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluarga satu-parameter $C$</li>
    <li>Solusi batas $C \to \pm\infty$</li>
    <li>Solusi yang hilang saat pembagian</li>
    <li>Solusi singular (amplop)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan solusi lengkap memuat seluruh fungsi terdiferensialkan $y(x)$ yang memenuhi PD pada suatu interval terbuka [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan ketiga sumber: (1) solusi umum, (2) akar pembagi nol, dan (3) kandidat diskriminan yang lulus uji PD [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = xy' + (y')^2$: solusi lengkap terdiri atas keluarga garis $y = Cx + C^2$ ditambah amplop singular $y = -x^2/4$. Latihan: susun solusi lengkap untuk $y' = y(1-y)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keberadaan formal berada di Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1C, 3E, 5D, 8C, dan 9 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menulis sesudah menemukan ekspresi dengan huruf $C$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Mengecek solusi konstan (ekuilibrium) pada persamaan otonom</h3></summary>
  <p><strong>Catatan:</strong> Mencari semua $y = y_0$ yang membuat $f(y_0) = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kestabilan kualitatif sederhana titik ekuilibrium [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $y' = f(y)$</li>
    <li>Titik setimbang $f(y_0) = 0$</li>
    <li>Tanda $f(y)$ di atas dan bawah $y_0$</li>
    <li>Pemisah daerah naik/turun</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $y_0$ merupakan solusi ekuilibrium dari $y' = f(y)$ bila $f(y_0) = 0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis fase satu dimensi bertanda $+$ atau $-$ di antara akar-akar $f(y)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = y(2-y)$: ekuilibrium di $y=0$ (tak stabil) dan $y=2$ (stabil). Solusi $y \equiv 0$ dan $y \equiv 2$ wajib dicantumkan. Latihan: gambar garis fase $y' = y^2 - 4$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi bifurkasi lanjut berada di Rumpun 06 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung kuat ke Hirsch-Smale-Devaney [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencatat $y=2$ sebagai solusi karena terbuang saat membagi $(2-y)$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Uji silang batas $C \to \pm\infty$ pada keluarga solusi</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui apakah garis 'hilang' sebenarnya adalah limit $C \to \infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang solusi dalam parameter $c_1, c_2$ agar batas ikut tercakup [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh $y = 1/(x+C)$ dan $y=0$</li>
    <li>Bentuk homogen $c_1 \Phi_1 + c_2 \Phi_2 = 0$</li>
    <li>Identifikasi solusi tercapai di limit</li>
    <li>Pembeda dari solusi singular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi $y^*$ yang muncul sebagai $\lim_{C \to \pm\infty} y(x; C)$ merupakan bagian dari keluarga solusi, bukan solusi singular [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $C = 1/k$ lalu evaluasi $k = 0$ untuk melihat solusi limitnya [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = \frac{C e^x}{1 + C e^x}$, ganti $C = 1/k$ menjadi $y = \frac{e^x}{k + e^x}$; di $k=0$ muncul solusi $y \equiv 1$ (jadi $y \equiv 1$ sebenarnya anggota batas keluarga!). Latihan: cek $y = \frac{1}{C-x}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi ruang projektif parameter di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas Bab 9A [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melabeli $y=1$ sebagai solusi singular pada model logistik [S2].</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi satu titik uji untuk mencegah solusi palsu</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan kembali setiap solusi khusus dan amplop ke PD awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring kandidat ekstraneous secara cepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $y'$ kandidat</li>
    <li>Substitusi $(x, y, y')$ ke kedua ruas PD</li>
    <li>Cek interval $x$ yang memenuhi</li>
    <li>Tolak kandidat gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu fungsi diterima dalam daftar solusi hanya bila menghasilkan identitas $0=0$ pada seluruh interval validnya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tampilkan satu baris substitusi untuk tiap solusi khusus/singular [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menguji $y = x$ pada $y = xy' + (y')^2$: ruas kiri $x$, ruas kanan $x(1) + 1 = x+1$ (gagal! bukan solusi). Latihan: uji $y = -x^2/4$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian numerik dijalankan pada perangkat lunak terpisah [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penjaga mutu Bab 11C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $x=0$ ke $y = x\ln x$ tanpa memperhatikan domain $x > 0$ [S1].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kelengkapan jawaban orde satu</h3></summary>
  <p><strong>Catatan:</strong> Empat langkah audit akhir sebelum menyerahkan jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum status solusi umum, hilang, singular, dan interval validitas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tulis solusi umum (eksplisit/implisit)</li>
    <li>Tulis solusi dari pembagi nol</li>
    <li>Tulis solusi singular yang lolos uji</li>
    <li>Sebutkan interval validitas IVP</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban dinyatakan lengkap bila keempat komponen di atas telah diuji dan dilaporkan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang keempat baris secara berurutan pada tiap soal ujian atau kajian [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y' = y^2$ dengan $y(1)=1$: solusi umum $y=1/(C-x)$, batas $y=0$, singular tidak ada, IVP $y=1/(2-x)$ pada $(-\infty, 2)$. Latihan: susun audit lengkap untuk $y=xy'+(y')^2$ dengan $y(0)=1$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 menuju tabel klasifikasi Bab 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 1–14 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $y=1/(2-x)$ tanpa menyatakan batas $x < 2$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Tabel Jenis Persamaan Orde Satu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun peta keputusan dan tabel rujukan cepat untuk mengenali sembilan kelas persamaan orde satu [S1][S2].</p>
  <details>
  <summary><h3>A. Tabel ciri visual terpisah, linear, dan eksak</h3></summary>
  <p><strong>Catatan:</strong> Tiga kelas utama pertama beserta uji identifikasi dan rumusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ketiga kelas dalam sekali pandang [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terpisah: $y' = g(x)h(y)$</li>
    <li>Linear: $y' + P(x)y = Q(x)$</li>
    <li>Eksak: $M_y = N_x$</li>
    <li>Rumus kunci tiap kelas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga kelas fundamental orde satu mencakup terpisah, linear, dan eksak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah variabel mudah dipisah, lalu uji linearitas $y$, lalu uji $M_y = N_x$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $y' = (x^2+1)/y$: langsung terpisah. Dari $y' + 3xy = x$: linear. Dari $(2xy)\,dx + (x^2+1)\,dy = 0$: eksak. Latihan: klasifikasikan tiga contoh acak [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian metode terpisah dasar ada di Calculus Buku 35 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Referensi cepat Bab 17 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari faktor integrasi untuk persamaan yang sejak awal sudah terpisah [S1].</p>
  </details>
  <details>
  <summary><h3>B. Tabel ciri homogen, hampir-homogen, dan isobarik</h3></summary>
  <p><strong>Catatan:</strong> Kelas substitusi rasio dan translasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara $v=y/x$, $u=x/y$, translasi, dan $u=ax+by$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homogen: $y'=F(y/x)$</li>
    <li>Sejajar: $ae-bd=0 \Rightarrow u=ax+by$</li>
    <li>Berpotongan: $ae-bd\ne 0 \Rightarrow (h,k)$</li>
    <li>Isobarik: $y=vx^m$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat kelas ini mengubah bentuk rasio menjadi persamaan terpisah [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keseragaman derajat dan determinan $ae-bd$ untuk memilih baris tabel [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y'=(x-y+2)/(x+y-4)$, determinan $1(1)-(-1)(1)=2\ne 0$ mengarah ke translasi titik potong $(1,3)$. Latihan: pilih baris tabel untuk $y'=(2x+2y)/(x+y+1)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan diferensial parsial [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman Bab 1 dan Bab 10 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih $y=vx$ untuk persamaan yang memuat konstanta bebas $+2$ dan $-4$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Tabel ciri Bernoulli dan Riccati</h3></summary>
  <p><strong>Catatan:</strong> Dua kelas non-linear kuadratik/berpangkat beserta substitusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu segera membedakan Bernoulli dari Riccati lewat ada tidaknya suku $P(x)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bernoulli: tanpa suku bebas $y$</li>
    <li>Riccati: ada suku bebas $P(x)$ dan $R(x)y^2$</li>
    <li>Substitusi $v=y^{1-n}$ vs $y=y_1+1/v$</li>
    <li>Jalur orde dua $y=-u'/(Ru)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan suku bebas $P(x)$ bersama $R(x)y^2$ memisahkan Riccati dari Bernoulli [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dalam $y'$ di kiri lalu cek apakah ada tiga suku ($P$, $Qy$, $Ry^2$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan $y' + xy = y^2$ (Bernoulli) vs $y' + xy = y^2 + 1$ (Riccati). Latihan: klasifikasikan $y' = (y+1)^2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $(y+1)^2$ justru lebih cepat diselesaikan sebagai terpisah! [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman Bab 5–6 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa $y' = (y+1)^2$ dapat dipisah langsung tanpa Riccati [S2].</p>
  </details>
  <details>
  <summary><h3>D. Tabel ciri Clairaut dan Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Dua kelas implisit dalam $p = y'$ beserta struktur solusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilah Clairaut dan Lagrange dari nilai $g(p)-p$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Clairaut: $y = xp + f(p)$</li>
    <li>Lagrange: $y = xg(p) + f(p)$, $g(p)\ne p$</li>
    <li>Keluarga garis vs parametrik</li>
    <li>Cek amplop singular</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $y$ linear terhadap $x$, nilai $g(p)$ langsung menentukan Clairaut atau Lagrange [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah koefisien $x$ tepat sama dengan $p$ atau fungsi lain dari $p$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan $y = xy' - \ln(y')$ adalah Clairaut; $y = 3xy' - \ln(y')$ adalah Lagrange. Latihan: sebutkan bentuk solusi umum keduanya [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>PD implisit umum non-linear dalam $x$ dan $y$ di luar tabel [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman Bab 7–9 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengisolasi $y'$ memakai rumus kuadratik sebelum mengecek apakah bentuknya Clairaut [S2].</p>
  </details>
  <details>
  <summary><h3>E. Diagram alir keputusan (<em>triase</em>) cepat satu halaman</h3></summary>
  <p><strong>Catatan:</strong> Urutan pemeriksaan paling hemat waktu dari terpisah sampai faktor integrasi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti 6 langkah triase untuk memilih metode tepat pada soal gabungan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Terpisah / $f(ax+by+c)$</li>
    <li>2. Linear / Bernoulli</li>
    <li>3. Eksak / $\mu(x), \mu(y)$</li>
    <li>4. Homogen / hampir-homogen</li>
    <li>5. Clairaut / Lagrange</li>
    <li>6. Riccati / $\mu(x,y)$ umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur triase mengurutkan uji dari biaya hitung paling rendah ke paling tinggi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan alur ini sebagai kebiasaan pembuka setiap soal Bab 17 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = (x+y)^2$, langkah 1 langsung menyelesaikannya tanpa menyentuh Riccati. Latihan: jalankan triase pada tiga soal acak dari Bab 1–10 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 16 menuju gabungan Bab 17 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Alat bantu utama seluruh buku [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melompat ke langkah 6 sebelum menguji langkah 1–3 [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan Metode Khusus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih soal multi-tahap yang menggabungkan dua substitusi berturut-turut untuk mencapai solusi eksak [S2].</p>
  <details>
  <summary><h3>A. Gabungan translasi hampir-homogen dan faktor integrasi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan PD rasional dengan memindah $(h,k)$ lalu memakai $\mu=1/(XM+YN)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan dua jalur berbeda dan mencocokkan hasilnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Translasi $(h,k)$ ke $(X,Y)$</li>
    <li>Uji homogen derajat sama</li>
    <li>Pakai $\mu = 1/(XM+YN)$ atau $V=Y/X$</li>
    <li>Substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan translasi Bab 10A dengan faktor integrasi homogen Bab 4D sering kali lebih cepat dari substitusi $V=Y/X$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan translasi terlebih dulu, lalu pilih jalur terpendek (Bab 1 atau Bab 4D) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(x+y-2)\,dx + (x-y)\,dy = 0$: sudah eksak ($M_y=1=N_x$)! Sebaliknya $(2x+y-3)\,dx + (x-y)\,dy = 0$ pun eksak. Untuk $(x+y-2)\,dx + (2x-y-1)\,dy = 0$ (tak eksak), translasi $(1,1)$ lalu pakai $\mu = 1/(XM+YN)$. Latihan: selesaikan hingga kembali ke $(x,y)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu cek keeksakan lebih dulu agar tak melakukan translasi percuma [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 4D dan Bab 10A [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan $(X,Y)$ menjadi $(x-h, y-k)$ di akhir [S2].</p>
  </details>
  <details>
  <summary><h3>B. Gabungan substitusi fungsi $v=f(y)$ dan Bernoulli</h3></summary>
  <p><strong>Catatan:</strong> Menangani persamaan berbentuk $f'(y)y' + P(x)f(y) = Q(x)[f(y)]^n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merantai dua substitusi menjadi persamaan linear [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi pertama $v = f(y)$</li>
    <li>Identifikasi Bernoulli dalam $v$</li>
    <li>Substitusi kedua $w = v^{1-n}$</li>
    <li>Kembalikan bertahap $w \to v \to y$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai substitusi $v=f(y)$ diikuti $w=v^{1-n}$ melinearkan seluruh kelas Bernoulli umum [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap pergantian variabel secara jelas agar tidak tertukar saat substitusi balik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\sec^2(y)\,y' + \tan(y) = x\tan^2(y)$: misal $v=\tan y$ memberi $v'+v=xv^2$ (Bernoulli $n=2$), lalu $w=v^{-1}$ memberi $w'-w=-x$. Latihan: selesaikan sampai $\tan y$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila tidak ada solusi elementer, gunakan metode numerik [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 5B dan Bab 5E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua substitusi sekaligus di kepala hingga salah tanda pangkat [S2].</p>
  </details>
  <details>
  <summary><h3>C. Gabungan Riccati dan reduksi ke orde dua</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi $y=y_1+1/v$ vs $y=-u'/(Ru)$ pada satu soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalur lebih cepat ketika $y_1$ tidak terlihat jelas [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jalur 1: cari $y_1$ lalu $v$ linear</li>
    <li>Jalur 2: $y=-u'/(Ru)$ ke orde dua</li>
    <li>Kecocokan solusi akhir</li>
    <li>Perbandingan langkah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua jalur selalu menghasilkan keluarga satu-parameter yang ekuivalen secara aljabar [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba cari $y_1$ sederhana selama 1 menit; bila buntu, beralih ke transformasi $y=-u'/(Ru)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y' = 4 - y^2$: $y_1 = 2$ memberi $v' + 4v = 1 \Rightarrow y = 2 + \frac{4}{1+Ce^{4x}}$, identik dengan hasil $u'' - 4u = 0$. Latihan: cocokkan kedua konstanta $C$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode deret Frobenius (Rumpun 03) [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 6B dan Bab 6D [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menurunkan aturan hasil bagi pada $y = -u'/(Ru)$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Gabungan faktor integrasi dan uji kelengkapan solusi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan PD non-eksak lalu memeriksa semua cabang solusi yang hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan $\mu=0$ tidak menyembunyikan solusi sah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari $\mu$ lalu integralkan $\psi=C$</li>
    <li>Kumpulkan semua garis $\mu=0$</li>
    <li>Uji substitusi ke PD awal</li>
    <li>Tulis himpunan solusi lengkap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian dengan $\mu(x,y)$ dapat menambah atau menyembunyikan cabang solusi pada lokus $\mu=0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan checklist Bab 15E setelah setiap penyelesaian memakai faktor integrasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y\,dx + (2x-ye^y)\,dy = 0$ ($\mu=y$), cek $y=0$: memenuhi PD awal sehingga wajib dilaporkan bersama keluarga umum. Latihan: audit satu soal Bab 13B [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan solusi lemah (<em>weak solutions</em>) [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 3–4 dan Bab 15 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil $\psi=C$ tanpa pernah mengecek titik tempat $\mu$ bernilai nol [S2].</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan satu metode terbaik dari dua opsi sah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jumlah langkah antara dua metode pada soal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai efisiensi aljabar antar-metode orde satu [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal bisa diselesaikan sebagai homogen maupun eksak</li>
    <li>Bandingkan jumlah integral</li>
    <li>Bandingkan kemudahan isolasi $y$</li>
    <li>Uji kesetaraan kedua hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan homogen yang sekaligus eksak diselesaikan paling cepat memakai pengelompokan eksak Bab 2C [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih metode yang memberi paling sedikit integrasi pecahan parsial [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(2x+y)\,dx + (x+2y)\,dy = 0$: baik homogen maupun eksak sah, tetapi eksak langsung memberi $x^2+xy+y^2=C$ dalam satu baris. Latihan: bandingkan dua metode pada $(x+y)\,dx + x\,dy = 0$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 menuju kajian kasus akhir Bab 18 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 1–16 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan metode paling panjang hanya karena terbiasa dengannya [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Keluarga Kurva dan Ortogonalnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan berbagai metode khusus (eksak, homogen, polar, Clairaut, faktor integrasi) pada kajian lengkap keluarga kurva dan lintasan ortogonalnya [S2].</p>
  <details>
  <summary><h3>A. Kasus keluarga elips dan hiperbola sepusat</h3></summary>
  <p><strong>Catatan:</strong> Menemukan lintasan ortogonal dari $\frac{x^2}{a^2} + \frac{y^2}{b^2} = C$ atau keluarga $y = Cx^k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memverifikasi keluarga kurva pangkat ortogonal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi $C$ dari $y = Cx^k$</li>
    <li>PD ortogonal $y' = -x/(ky)$</li>
    <li>Solusi keluarga elips $x^2 + k y^2 = K$</li>
    <li>Uji tegak lurus di satu titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan ortogonal keluarga kurva pangkat $y = Cx^k$ ($k > 0$) adalah keluarga elips $x^2 + k y^2 = K$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Eliminasi $C$, balik gradien $-1/y'$, integralkan sebagai terpisah, lalu uji dot product gradien di satu titik temu [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k=3$ ($y=Cx^3$), didapat $y' = 3y/x \Rightarrow y'_{\perp} = -x/(3y) \Rightarrow x^2 + 3y^2 = K$. Di $(1,1)$ ($C=1, K=4$), gradien $3$ dan $-1/3$ berproduk $-1$. Latihan: cek kasus $k=-1$ ($xy=C$) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan elips orbital benda langit ada di Fisika [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan penuh Bab 14A–B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan $k x^2 + y^2 = K$ (posisi $k$ tertukar) [S2].</p>
  </details>
  <details>
  <summary><h3>B. Kasus keluarga lingkaran melalui titik asal dan bersinggungan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan PD homogen/eksak yang muncul dari ortogonal lingkaran $(x-C)^2+y^2=C^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan ortogonal berbentuk lingkaran $x^2+(y-K)^2=K^2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi $C$ dari $x^2+y^2 = 2Cx$</li>
    <li>PD asal $y' = (y^2-x^2)/(2xy)$</li>
    <li>PD ortogonal $y' = 2xy/(x^2-y^2)$ (homogen!)</li>
    <li>Solusi via $\mu=1/y^2$ atau $v=y/x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga lingkaran menyinggung sumbu-$y$ di $(0,0)$ memiliki lintasan ortogonal berupa lingkaran menyinggung sumbu-$x$ di $(0,0)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan PD ortogonal homogen memakai Bab 1B atau faktor integrasi Bab 3C ($\mu = 1/y^2$) [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $2xy\,dx + (y^2-x^2)\,dy = 0$ (ortogonal): $\mu(y) = 1/y^2$ memberi $\frac{2x}{y}\,dx + (1 - \frac{x^2}{y^2})\,dy = 0 \Rightarrow \frac{x^2}{y} + y = 2K \Rightarrow x^2 + (y-K)^2 = K^2$. Latihan: uji tegak lurus di $(1,1)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi inversi kompleks dibahas di cabang lanjutan [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 1, Bab 3C, dan Bab 14 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa $x=0$ atau $y=0$ adalah garis batas saat $C \to \infty$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Kasus keluarga kardioida polar dan sifat swadual</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan lintasan ortogonal penuh dalam koordinat polar $(r,\theta)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kardioida $r=C(1+\cos\theta)$ dan $r=K(1-\cos\theta)$ saling ortogonal [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi $C$ di $(r,\theta)$</li>
    <li>Ganti $dr/d\theta \to -r^2/(dr/d\theta)$</li>
    <li>Integrasi trigonometri $\tan(\theta/2)$</li>
    <li>Verifikasi di $\theta = \pi/2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga $r = C(1+\cos\theta)$ memiliki lintasan ortogonal $r = K(1-\cos\theta)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas $1+\cos\theta = 2\cos^2(\theta/2)$ untuk mengintegralkan tanpa kerumitan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $\theta=\pi/2$, kedua kurva berpotongan pada sudut $90^\circ$ ($\tan\psi_1 = -1, \tan\psi_2 = +1$). Latihan: selesaikan ortogonal dari $r = C\sin\theta$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi animasi polar [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 1E dan Bab 14C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda pada integral $\int \frac{1-\cos\theta}{\sin\theta}\,d\theta$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Kasus garis singgung amplop Clairaut dan trajektorinya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan ortogonal dari keluarga garis singgung parabola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan amplop singular Clairaut dengan geometri trajektori [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keluarga garis $y = Cx + C^2$ (Clairaut)</li>
    <li>Bandingkan dengan ortogonal $y' = -1/C$</li>
    <li>Amplop parabola $y = -x^2/4$</li>
    <li>Interpretasi sudut potong</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $y = Cx + f(C)$, lintasan ortogonal memenuhi keluarga kurva sejajar yang memotong amplop secara tegak lurus [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $C$ dalam $(x,y)$ dari $y=Cx+C^2$ (atau gunakan parameter $C$), balik gradien ke $-1/C$, lalu integralkan [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam parameter $p=-1/C$, kurva ortogonal memotong garis $y=Cx+C^2$ tepat $90^\circ$ dan berakhir tegak lurus pada parabola amplop $y=-x^2/4$. Latihan: cari ortogonal bagi keluarga garis $y=Cx$ (lingkaran!) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis geometri diferensial lanjut di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 7, Bab 9, dan Bab 14 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan keluarga ortogonal langsung dengan amplop singularnya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir metode khusus orde satu</h3></summary>
  <p><strong>Catatan:</strong> Tujuh uji mutu penutup Buku 01 sebelum beralih ke teori keberadaan Buku 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh proses klasifikasi, penyelesaian, dan verifikasi PD orde satu [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: klasifikasi triase tepat dan syarat awal terpenuhi</li>
    <li>Cek 3–4: aljabar substitusi dan tanda eksponen/faktor integrasi benar</li>
    <li>Cek 5–6: substitusi balik ke $(x,y)$ dan cek akar pembagi nol</li>
    <li>Cek 7: verifikasi turunan balik dan batas interval validitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi PD orde satu lulus audit bila memenuhi persamaan awal secara identik pada interval validnya dan seluruh solusi khusus/singular telah diuji [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketujuh butir secara berurutan pada tiap pengerjaan mandiri [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Bab 18B: (1) homogen/eksak; (2) $\mu=1/y^2$ lolos $M_y=N_x$; (3) integrasi benar; (4) kembali ke $(x,y)$; (5) cek $y=0$; (6) cocok di $(1,1)$; (7) interval valid dicatat. Latihan: audit Bab 18A dengan 7 cek ini [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 01; teori keberadaan serta keunikan dilanjutkan pada Buku 02 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh Bab 1–18 Buku 01 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan solusi akhir tanpa melakukan satu kali pun verifikasi turunan implisit [S1].</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ul>
  <li><strong>[S1]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (ed. ke-11). John Wiley &amp; Sons. ISBN: 978-1-119-44376-6. (Rujukan utama untuk persamaan eksak, faktor integrasi, substitusi homogen, persamaan Bernoulli, dan analisis interval validitas IVP.)</li>
  <li><strong>[S2]</strong> Tenenbaum, M., &amp; Pollard, H. (1985). <em>Ordinary Differential Equations: An Elementary Textbook for Students of Mathematics, Engineering, and the Sciences</em>. Dover Publications. ISBN: 978-0-486-64940-5. (Rujukan utama untuk faktor integrasi umum, Riccati, Clairaut, Lagrange, solusi singular/amplop, reduksi hampir-homogen, dan lintasan ortogonal.)</li>
  <li><strong>[S3]</strong> Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (ed. ke-3). Academic Press. ISBN: 978-0-12-382010-5. (Rujukan konteks geometris solusi ekuilibrium, ketidakunikan pada amplop, serta batas menuju teori keberadaan Buku 02.)</li>
</ul>
