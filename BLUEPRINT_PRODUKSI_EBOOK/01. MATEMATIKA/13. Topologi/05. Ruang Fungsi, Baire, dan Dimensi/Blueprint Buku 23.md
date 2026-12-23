<h1>Teori Dimensi dan Ruang Lokal-Euklides</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Batas Cakupan:</strong> dimensi topologis, pewarisan sifat dimensi, dan ruang lokal-Euklides sebagai pendukungnya; definisi serta klasifikasi manifold menjadi milik Buku 34, dan kelengkungan beserta geometri Riemann menjadi milik cabang Geometri Buku 22.</p>

<details>
<summary><h2>Bab 1: Gagasan dimensi topologis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gagasan dimensi topologis secara runtut melalui: Ukuran kebebasan memisahkan suatu ruang, Dimensi induktif kecil (ind X), Dimensi peliputan Lebesgue (dim X), Kesetaraan ind = Ind = dim pada metrik separabel, Invariansi topologis dimensi. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Ukuran kebebasan memisahkan suatu ruang</h3></summary>

  <p><strong>Catatan:</strong> Intuisi Poincaré: dimensi ditentukan batas pemisah minimal dalam kerangka Gagasan dimensi topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami intuisi Poincaré: dimensi ditentukan batas pemisah minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menurut Poincaré (1912), ruang berdimensi $n$ bila pemisah dua bagiannya membutuhkan objek berdimensi $n-1$.</li><li>1. Periksa apakah ruang kosong ($\dim=-1$); 2. Pilih dua titik berbeda dan cari himpunan pemisah tertutup minimal $S$; 3. Evaluasi dimensi $S$ secara induktif untuk menetapkan $\dim(X)=\dim(S)+1$.</li><li>$\mathbb{R}$ terpisah oleh $1$ titik ($\dim=1$); $\mathbb{R}^2$ terpisah oleh $S^1$ ($\dim=2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menurut Poincaré (1912), ruang berdimensi $n$ bila pemisah dua bagiannya membutuhkan objek berdimensi $n-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ruang kosong ($\dim=-1$); 2. Pilih dua titik berbeda dan cari himpunan pemisah tertutup minimal $S$; 3. Evaluasi dimensi $S$ secara induktif untuk menetapkan $\dim(X)=\dim(S)+1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}$ terpisah oleh $1$ titik ($\dim=1$); $\mathbb{R}^2$ terpisah oleh $S^1$ ($\dim=2$). Latihan: pemisah minimal di silinder $\mathbb{R}\times S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi pemisahan; tanpa dimensi Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan konseptual yang langsung dilanjutkan oleh pembahasan <em>Dimensi induktif kecil (ind X)</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan dimensi topologis dengan jumlah koordinat mentah.</p>

  </details>

  <details>
  <summary><h3>B. Dimensi induktif kecil (ind X)</h3></summary>

  <p><strong>Catatan:</strong> Definisi rekursif $\operatorname{ind}(X)$ lewat batas lingkungan buka dalam kerangka Gagasan dimensi topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi rekursif $\operatorname{ind}(X)$ lewat batas lingkungan buka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada ruang reguler $X$: $\operatorname{ind}(\emptyset)=-1$; $\operatorname{ind}(X)\le n$ bila tiap $x\in V$ buka memuat $U$ buka dengan $\operatorname{ind}(\partial U)\le n-1$.</li><li>Bentuk basis lingkungan buka $U$ di sekitar $x$ lalu evaluasi batas tertutup $\partial U = \overline{U}\setminus U$.</li><li>Di $\mathbb{R}$, batas $(x-\varepsilon,x+\varepsilon)$ berupa $2$ titik diskrit ($\operatorname{ind}=0$), jadi $\operatorname{ind}(\mathbb{R})\le 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang reguler $X$: $\operatorname{ind}(\emptyset)=-1$; $\operatorname{ind}(X)\le n$ bila tiap $x\in V$ buka memuat $U$ buka dengan $\operatorname{ind}(\partial U)\le n-1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk basis lingkungan buka $U$ di sekitar $x$ lalu evaluasi batas tertutup $\partial U = \overline{U}\setminus U$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $\mathbb{R}$, batas $(x-\varepsilon,x+\varepsilon)$ berupa $2$ titik diskrit ($\operatorname{ind}=0$), jadi $\operatorname{ind}(\mathbb{R})\le 1$. Latihan: batas bola buka di $\mathbb{R}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi Menger-Urysohn pada ruang reguler.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ukuran kebebasan memisahkan suatu ruang</em>, subbab ini membangun landasan langsung menuju <em>Dimensi peliputan Lebesgue (dim X)</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\partial U$ berupa himpunan buka.</p>

  </details>

  <details>
  <summary><h3>C. Dimensi peliputan Lebesgue (dim X)</h3></summary>

  <p><strong>Catatan:</strong> Definisi $\dim(X)$ via penghalusan liputan buka berhingga dalam kerangka Gagasan dimensi topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi $\dim(X)$ via penghalusan liputan buka berhingga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\dim(X)\le n$ bila tiap liputan buka berhingga punya penghalusan buka berhingga berorde $\le n$ (irisan $n+2$ anggota selalu kosong).</li><li>Ambil liputan $\mathcal{U}$, bentuk penghalusan $\mathcal{V}$ di mana tiap titik tercakup paling banyak $n+1$ anggota.</li><li>$[0,1]$ diliput rantai interval beririsan hanya dengan tetangga (orde $1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dim(X)\le n$ bila tiap liputan buka berhingga punya penghalusan buka berhingga berorde $\le n$ (irisan $n+2$ anggota selalu kosong).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil liputan $\mathcal{U}$, bentuk penghalusan $\mathcal{V}$ di mana tiap titik tercakup paling banyak $n+1$ anggota.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $[0,1]$ diliput rantai interval beririsan hanya dengan tetangga (orde $1$). Latihan: liputan bata orde $2$ pada $[0,1]^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi peliputan Lebesgue.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi induktif kecil (ind X)</em>, subbab ini membangun landasan langsung menuju <em>Kesetaraan ind = Ind = dim pada metrik separabel</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis orde $n+1$ alih-alih $n$.</p>

  </details>

  <details>
  <summary><h3>D. Kesetaraan ind = Ind = dim pada metrik separabel</h3></summary>

  <p><strong>Catatan:</strong> Teorema Hurewicz-Wallman tentang kesamaan tiga definisi dalam kerangka Gagasan dimensi topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami teorema Hurewicz-Wallman tentang kesamaan tiga definisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk setiap ruang metrik separabel $X$, berlaku tepat $\operatorname{ind}(X)=\operatorname{Ind}(X)=\dim(X)$.</li><li>Verifikasi sifat metrisabel dan separabel sebelum memilih definisi termudah untuk perhitungan.</li><li>$\mathbb{R}^n, S^n, C, \mathbb{Q}$ semuanya metrik separabel sehingga ketiga definisi identik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap ruang metrik separabel $X$, berlaku tepat $\operatorname{ind}(X)=\operatorname{Ind}(X)=\dim(X)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi sifat metrisabel dan separabel sebelum memilih definisi termudah untuk perhitungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^n, S^n, C, \mathbb{Q}$ semuanya metrik separabel sehingga ketiga definisi identik. Latihan: alasan buku memakai simbol tunggal $\dim$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kelas metrik separabel; tak separabel di luar inti.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi peliputan Lebesgue (dim X)</em>, subbab ini membangun landasan langsung menuju <em>Invariansi topologis dimensi</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiganya sama untuk semua ruang topologi.</p>

  </details>

  <details>
  <summary><h3>E. Invariansi topologis dimensi</h3></summary>

  <p><strong>Catatan:</strong> Bukti dua ruang homeomorfis wajib berdimensi sama dalam kerangka Gagasan dimensi topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti dua ruang homeomorfis wajib berdimensi sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $h:X\to Y$ homeomorfisma, maka $h$ mempertahankan batas $\partial U$ dan orde liputan sehingga $\dim(X)=\dim(Y)$.</li><li>Induksi pada $n$: tarik $V\ni h(x)$ lewat $h^{-1}$, pilih $U$ berbatas $\le n-1$, dorong ke $h(U)$.</li><li>$(0,1)\cong\mathbb{R}$ lewat $x\mapsto\tan(\pi(x-1/2))$, sehingga $\dim=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $h:X\to Y$ homeomorfisma, maka $h$ mempertahankan batas $\partial U$ dan orde liputan sehingga $\dim(X)=\dim(Y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi pada $n$: tarik $V\ni h(x)$ lewat $h^{-1}$, pilih $U$ berbatas $\le n-1$, dorong ke $h(U)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(0,1)\cong\mathbb{R}$ lewat $x\mapsto\tan(\pi(x-1/2))$, sehingga $\dim=1$. Latihan: buktikan $\dim((0,1)^2)=\dim(\mathbb{R}^2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Invariansi homeomorfisma.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kesetaraan ind = Ind = dim pada metrik separabel</em>, subbab ini membangun landasan langsung menuju <em>Basis himpunan buka-tutup (clopen)</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peta kontinu surjektif menjaga dimensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dimensi nol</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dimensi nol secara runtut melalui: Basis himpunan buka-tutup (clopen), Rasional Q dan irasional R\Q, Himpunan Cantor C, Dimensi nol vs terputus total, Teorema jumlah terhitung dimensi nol, Pembenaman ke ruang Cantor. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Basis himpunan buka-tutup (clopen)</h3></summary>

  <p><strong>Catatan:</strong> Karakterisasi $\operatorname{ind}(X)=0$ lewat basis clopen dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami karakterisasi $\operatorname{ind}(X)=0$ lewat basis clopen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang reguler tak kosong $X$ berdimensi $0$ tepat bila tiap $x\in V$ buka memuat $U$ yang sekaligus buka dan tutup.</li><li>Pastikan $\partial U = \emptyset$ sehingga $\operatorname{ind}(\partial U) = -1$ untuk semua lingkungan basis.</li><li>Setiap ruang diskrit dan setiap ruang hingga $T_1$ berdimensi $0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang reguler tak kosong $X$ berdimensi $0$ tepat bila tiap $x\in V$ buka memuat $U$ yang sekaligus buka dan tutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan $\partial U = \emptyset$ sehingga $\operatorname{ind}(\partial U) = -1$ untuk semua lingkungan basis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap ruang diskrit dan setiap ruang hingga $T_1$ berdimensi $0$. Latihan: buktikan basis singleton pada ruang diskrit.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi ruang berdimensi nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Invariansi topologis dimensi</em>, subbab ini membangun landasan langsung menuju <em>Rasional Q dan irasional R\Q</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi nol wajib diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Rasional Q dan irasional R\Q</h3></summary>

  <p><strong>Catatan:</strong> Bukti $\dim(\mathbb{Q})=\dim(\mathbb{R}\setminus\mathbb{Q})=0$ dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti $\dim(\mathbb{Q})=\dim(\mathbb{R}\setminus\mathbb{Q})=0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Interval $(\alpha,\beta)\cap\mathbb{Q}$ dengan ujung irasional bersifat clopen di $\mathbb{Q}$.</li><li>Pilih dua titik di komplemen ruang sebagai ujung kiri dan kanan lingkungan kecil.</li><li>$(\sqrt{2}-1,\sqrt{2}+1)\cap\mathbb{Q}$ clopen di $\mathbb{Q}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval $(\alpha,\beta)\cap\mathbb{Q}$ dengan ujung irasional bersifat clopen di $\mathbb{Q}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua titik di komplemen ruang sebagai ujung kiri dan kanan lingkungan kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(\sqrt{2}-1,\sqrt{2}+1)\cap\mathbb{Q}$ clopen di $\mathbb{Q}$. Latihan: lingkungan clopen dari $\pi$ di $\mathbb{R}\setminus\mathbb{Q}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ruang padat tak diskrit berdimensi $0$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Basis himpunan buka-tutup (clopen)</em>, subbab ini membangun landasan langsung menuju <em>Himpunan Cantor C</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanpa titik terisolasi tidak ada himpunan clopen.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan Cantor C</h3></summary>

  <p><strong>Catatan:</strong> Bukti ruang kompak sempurna tak terhitung tetap berdimensi nol dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti ruang kompak sempurna tak terhitung tetap berdimensi nol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$C\cong\{0,2\}^{\mathbb{N}}$ memiliki basis silinder prefix hingga yang clopen.</li><li>Pilih langkah $k$ dengan $3^{-k}<\varepsilon$; irisan $C\cap I_k$ bersifat clopen dan berdiameter $<\varepsilon$.</li><li>$C\cap[0,1/3]$ dan $C\cap[2/3,1]$ mempartisi $C$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$C\cong\{0,2\}^{\mathbb{N}}$ memiliki basis silinder prefix hingga yang clopen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih langkah $k$ dengan $3^{-k}<\varepsilon$; irisan $C\cap I_k$ bersifat clopen dan berdiameter $<\varepsilon$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $C\cap[0,1/3]$ dan $C\cap[2/3,1]$ mempartisi $C$. Latihan: mengapa $|C|=|\mathbb{R}|$ namun $\dim(C)=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontras dimensi dan kardinalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Rasional Q dan irasional R\Q</em>, subbab ini membangun landasan langsung menuju <em>Dimensi nol vs terputus total</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang berdimensi nol wajib terhitung.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi nol vs terputus total</h3></summary>

  <p><strong>Catatan:</strong> Membedakan ind(X)=0 dari totally disconnected dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan ind(X)=0 dari totally disconnected.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\dim(X)=0$ selalu mengimplikasikan terputus total; kebalikannya berlaku pada ruang kompak Hausdorff.</li><li>Untuk $x\neq y$, pilih $U$ clopen berisi $x$ tanpa $y$ agar $\{x,y\}$ terpisah oleh $U$ dan $X\setminus U$.</li><li>$\mathbb{Q}$ dan $C$ keduanya terputus total; ruang Erdős adalah contoh terputus total berdimensi $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dim(X)=0$ selalu mengimplikasikan terputus total; kebalikannya berlaku pada ruang kompak Hausdorff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $x\neq y$, pilih $U$ clopen berisi $x$ tanpa $y$ agar $\{x,y\}$ terpisah oleh $U$ dan $X\setminus U$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{Q}$ dan $C$ keduanya terputus total; ruang Erdős adalah contoh terputus total berdimensi $1$. Latihan: buktikan versi kompak Hausdorff.</p>

  <h4>Batas Cakupan</h4>
  <p>Distingsi halus keterputusan total.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Himpunan Cantor C</em>, subbab ini membangun landasan langsung menuju <em>Teorema jumlah terhitung dimensi nol</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan keduanya pada ruang metrik tak kompak.</p>

  </details>

  <details>
  <summary><h3>E. Teorema jumlah terhitung dimensi nol</h3></summary>

  <p><strong>Catatan:</strong> Gabungan terhitung subruang tertutup berdimensi nol dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gabungan terhitung subruang tertutup berdimensi nol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $X=\bigcup_{k=1}^\infty F_k$ metrik separabel dengan $F_k$ tertutup dan $\dim(F_k)=0$, maka $\dim(X)=0$.</li><li>Pisahkan titik dan tutup secara bertahap sepanjang barisan $F_k$ memakai normalitas ruang.</li><li>$\mathbb{Q}=\bigcup_{q\in\mathbb{Q}}\{q\}$ berdimensi $0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X=\bigcup_{k=1}^\infty F_k$ metrik separabel dengan $F_k$ tertutup dan $\dim(F_k)=0$, maka $\dim(X)=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan titik dan tutup secara bertahap sepanjang barisan $F_k$ memakai normalitas ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{Q}=\bigcup_{q\in\mathbb{Q}}\{q\}$ berdimensi $0$. Latihan: uji mengapa $\mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q})$ melanggar syarat tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penjumlahan $n=0$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi nol vs terputus total</em>, subbab ini membangun landasan langsung menuju <em>Pembenaman ke ruang Cantor</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat tertutup pada $F_k$.</p>

  </details>

  <details>
  <summary><h3>F. Pembenaman ke ruang Cantor</h3></summary>

  <p><strong>Catatan:</strong> Universalitas himpunan Cantor untuk ruang metrik separabel 0-dimensi dalam kerangka Dimensi nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami universalitas himpunan Cantor untuk ruang metrik separabel 0-dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Basis clopen terhitung $\{U_k\}$ mendefinisikan pembenaman $x\mapsto(\mathbf{1}_{U_k}(x))\in\{0,1\}^{\mathbb{N}}\cong C$.</li><li>Uji kontinuitas tiap koordinat indikator (dari clopen) dan injektivitas (dari basis pemisah).</li><li>$\mathbb{Q}$ dan $\mathbb{R}\setminus\mathbb{Q}$ keduanya terbenam di $C\subset[0,1]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Basis clopen terhitung $\{U_k\}$ mendefinisikan pembenaman $x\mapsto(\mathbf{1}_{U_k}(x))\in\{0,1\}^{\mathbb{N}}\cong C$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kontinuitas tiap koordinat indikator (dari clopen) dan injektivitas (dari basis pemisah).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{Q}$ dan $\mathbb{R}\setminus\mathbb{Q}$ keduanya terbenam di $C\subset[0,1]$. Latihan: alasan gagal jika $U_k$ tidak tertutup.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembenaman kasus $n=0$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema jumlah terhitung dimensi nol</em>, subbab ini membangun landasan langsung menuju <em>Ruang R, [0,1], dan S^1</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang 0-dimensi harus terisolasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Dimensi satu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dimensi satu secara runtut melalui: Ruang R, [0,1], dan S^1, Graf topologis hingga dan simpul cabang, Ruang 1-dimensi tak lokal Euklides, Liputan batu bata berorde 1, Pembenaman ke R^3 (Menger-Nobeling n=1). Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Ruang R, [0,1], dan S^1</h3></summary>

  <p><strong>Catatan:</strong> Bukti batas atas dan bawah untuk ruang 1-dimensi dasar dalam kerangka Dimensi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti batas atas dan bawah untuk ruang 1-dimensi dasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Terhubung tak trivial memberi $\dim\ge 1$; batas interval/busur berisi $2$ titik diskrit memberi $\dim\le 1$.</li><li>Berikan dua bukti terpisah: batas atas via lingkungan berbatas diskrit dan batas bawah via keterhubungan.</li><li>Busur buka di $S^1$ berbatas $2$ titik ($\dim=0$), sehingga $\dim(S^1)=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terhubung tak trivial memberi $\dim\ge 1$; batas interval/busur berisi $2$ titik diskrit memberi $\dim\le 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan dua bukti terpisah: batas atas via lingkungan berbatas diskrit dan batas bawah via keterhubungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: busur buka di $S^1$ berbatas $2$ titik ($\dim=0$), sehingga $\dim(S^1)=1$. Latihan: buktikan $\dim((0,1])=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap prototipe kurva.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pembenaman ke ruang Cantor</em>, subbab ini membangun landasan langsung menuju <em>Graf topologis hingga dan simpul cabang</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan batas atas tanpa batas bawah.</p>

  </details>

  <details>
  <summary><h3>B. Graf topologis hingga dan simpul cabang</h3></summary>

  <p><strong>Catatan:</strong> Dimensi huruf T, Y, angka 8, dan graf terhubung dalam kerangka Dimensi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dimensi huruf T, Y, angka 8, dan graf terhubung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Di simpul berderajat $d$, batas bola kecil terdiri tepat dari $d$ titik diskrit ($\dim=0$).</li><li>Ambil jari-jari $\varepsilon$ lebih kecil dari setengah panjang rusuk terpendek.</li><li>Huruf Y memiliki batas $3$ titik di pusat sehingga $\dim(Y)=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di simpul berderajat $d$, batas bola kecil terdiri tepat dari $d$ titik diskrit ($\dim=0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil jari-jari $\varepsilon$ lebih kecil dari setengah panjang rusuk terpendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: huruf Y memiliki batas $3$ titik di pusat sehingga $\dim(Y)=1$. Latihan: batas lingkungan kecil di pusat angka 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi graf 1-dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang R, [0,1], dan S^1</em>, subbab ini membangun landasan langsung menuju <em>Ruang 1-dimensi tak lokal Euklides</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira derajat simpul tinggi menaikkan dimensi ke $2$.</p>

  </details>

  <details>
  <summary><h3>C. Ruang 1-dimensi tak lokal Euklides</h3></summary>

  <p><strong>Catatan:</strong> Pembeda dim(X)=1 dari 1-manifold dalam kerangka Dimensi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pembeda dim(X)=1 dari 1-manifold.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Graf bercabang dan kurva sinus topolog berdimensi $1$ namun gagal lokal Euklides.</li><li>Gunakan uji penghapusan satu titik atau uji keterhubungan lokal di titik singular.</li><li>Kurva sinus topolog $\dim=1$ tetapi gagal terhubung lokal di $\{0\}\times[-1,1]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Graf bercabang dan kurva sinus topolog berdimensi $1$ namun gagal lokal Euklides.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji penghapusan satu titik atau uji keterhubungan lokal di titik singular.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva sinus topolog $\dim=1$ tetapi gagal terhubung lokal di $\{0\}\times[-1,1]$. Latihan: mengapa huruf T tak homeomorfis dengan $[0,1]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembeda awal 1-manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Graf topologis hingga dan simpul cabang</em>, subbab ini membangun landasan langsung menuju <em>Liputan batu bata berorde 1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan seluruh ruang 1-dimensi dengan kurva halus.</p>

  </details>

  <details>
  <summary><h3>D. Liputan batu bata berorde 1</h3></summary>

  <p><strong>Catatan:</strong> Bukti $\dim([0,1])\le 1$ lewat Lebesgue dalam kerangka Dimensi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti $\dim([0,1])\le 1$ lewat Lebesgue.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bagi $[0,1]$ memakai bilangan Lebesgue $\delta>0$ lalu perlebar $\eta<\frac{1}{4N}$ agar tak ada $3$ interval beririsan.</li><li>Pilih $N>2/\delta$, bentuk $V_k=(\frac{k-1}{N}-\eta,\frac{k}{N}+\eta)$ dan cek $V_i\cap V_j\cap V_k=\emptyset$.</li><li>Untuk $\delta=0{,}3$, $N=10,\eta=0{,}01$ memberi interval panjang $0{,}12$ berorde $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagi $[0,1]$ memakai bilangan Lebesgue $\delta>0$ lalu perlebar $\eta<\frac{1}{4N}$ agar tak ada $3$ interval beririsan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $N>2/\delta$, bentuk $V_k=(\frac{k-1}{N}-\eta,\frac{k}{N}+\eta)$ dan cek $V_i\cap V_j\cap V_k=\emptyset$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\delta=0{,}3$, $N=10,\eta=0{,}01$ memberi interval panjang $0{,}12$ berorde $1$. Latihan: liputan orde $1$ pada $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti eksplisit definisi Lebesgue.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang 1-dimensi tak lokal Euklides</em>, subbab ini membangun landasan langsung menuju <em>Pembenaman ke R^3 (Menger-Nobeling n=1)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih $\eta$ terlalu besar sehingga orde menjadi $2$.</p>

  </details>

  <details>
  <summary><h3>E. Pembenaman ke R^3 (Menger-Nobeling n=1)</h3></summary>

  <p><strong>Catatan:</strong> Batas universal $2(1)+1=3$ untuk ruang 1-dimensi dalam kerangka Dimensi satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami batas universal $2(1)+1=3$ untuk ruang 1-dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap ruang metrik separabel berdimensi $1$ terbenam di $\mathbb{R}^3$; graf non-planar gagal di $\mathbb{R}^2$.</li><li>Gunakan teorema Kuratowski ($K_5, K_{3,3}$) untuk menolak pembenaman planar.</li><li>$K_5$ berdimensi $1$ namun wajib ditanam minimal di $\mathbb{R}^3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang metrik separabel berdimensi $1$ terbenam di $\mathbb{R}^3$; graf non-planar gagal di $\mathbb{R}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teorema Kuratowski ($K_5, K_{3,3}$) untuk menolak pembenaman planar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $K_5$ berdimensi $1$ namun wajib ditanam minimal di $\mathbb{R}^3$. Latihan: cek dimensi dan pembenaman $K_{3,3}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembenaman kasus $n=1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Liputan batu bata berorde 1</em>, subbab ini membangun landasan langsung menuju <em>Bidang R^2, [0,1]^2, dan S^2</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang 1-dimensi planar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Dimensi dua</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dimensi dua secara runtut melalui: Bidang R^2, [0,1]^2, dan S^2, Batas bawah dim([0,1]^2)>=2 (Sperner/Brouwer), Permukaan dasar: T^2, silinder, dan Mobius, Subruang padat 2-dimensi tanpa interior, Karakterisasi interior di R^2. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Bidang R^2, [0,1]^2, dan S^2</h3></summary>

  <p><strong>Catatan:</strong> Bukti batas atas $\dim\le 2$ lewat liputan bata bergeser dalam kerangka Dimensi dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti batas atas $\dim\le 2$ lewat liputan bata bergeser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tiap cakram buka di $\mathbb{R}^2$ berbatas $S^1$ ($\dim=1$); kisi bata bergeser menjamin maksimal $3$ bata bertemu.</li><li>Susun persegi baris genap bergeser setengah lebar agar tidak ada pertemuan $4$ sudut.</li><li>Papan catur punya pertemuan $4$ persegi (orde $3$), tembok bata hanya $3$ (orde $2\implies\dim\le 2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiap cakram buka di $\mathbb{R}^2$ berbatas $S^1$ ($\dim=1$); kisi bata bergeser menjamin maksimal $3$ bata bertemu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persegi baris genap bergeser setengah lebar agar tidak ada pertemuan $4$ sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: papan catur punya pertemuan $4$ persegi (orde $3$), tembok bata hanya $3$ (orde $2\implies\dim\le 2$). Latihan: liputan bata pada $D^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas atas ruang 2-dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pembenaman ke R^3 (Menger-Nobeling n=1)</em>, subbab ini membangun landasan langsung menuju <em>Batas bawah dim([0,1]^2)>=2 (Sperner/Brouwer)</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kisi persegi lurus berorde $2$.</p>

  </details>

  <details>
  <summary><h3>B. Batas bawah dim([0,1]^2)>=2 (Sperner/Brouwer)</h3></summary>

  <p><strong>Catatan:</strong> Mengapa argumen batas bawah 2-dimensi tidak sepele dalam kerangka Dimensi dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa argumen batas bawah 2-dimensi tidak sepele.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Mustahil menghaluskan liputan kecil $[0,1]^2$ ke orde $1$ karena setara dengan tidak adanya retraksi $D^2\to S^1$.</li><li>Gunakan kontradiksi Lema Sperner atau Teorema Titik Tetap Brouwer.</li><li>Kurva Peano $[0,1]\twoheadrightarrow[0,1]^2$ kontinu surjektif namun tak injektif sehingga tak menurunkan dimensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mustahil menghaluskan liputan kecil $[0,1]^2$ ke orde $1$ karena setara dengan tidak adanya retraksi $D^2\to S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kontradiksi Lema Sperner atau Teorema Titik Tetap Brouwer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Peano $[0,1]\twoheadrightarrow[0,1]^2$ kontinu surjektif namun tak injektif sehingga tak menurunkan dimensi. Latihan: alasan Peano bukan homeomorfisma.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah non-elementer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Bidang R^2, [0,1]^2, dan S^2</em>, subbab ini membangun landasan langsung menuju <em>Permukaan dasar: T^2, silinder, dan Mobius</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kurva Peano membuktikan $\dim(I^2)=1$.</p>

  </details>

  <details>
  <summary><h3>C. Permukaan dasar: T^2, silinder, dan Mobius</h3></summary>

  <p><strong>Catatan:</strong> Dimensi permukaan kompak, tak kompak, dan tak berorientasi dalam kerangka Dimensi dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dimensi permukaan kompak, tak kompak, dan tak berorientasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Semua permukaan memiliki titik interior $\sim\mathbb{R}^2$ dan tepi $\sim\mathbb{H}^2$, sehingga $\dim=2$.</li><li>Periksa lingkungan lokal titik interior dan titik tepi secara terpisah.</li><li>Pita Möbius dan botol Klein tetap berdimensi $2$ meski tak berorientasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua permukaan memiliki titik interior $\sim\mathbb{R}^2$ dan tepi $\sim\mathbb{H}^2$, sehingga $\dim=2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lingkungan lokal titik interior dan titik tepi secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita Möbius dan botol Klein tetap berdimensi $2$ meski tak berorientasi. Latihan: dimensi $\mathbb{R}^2\setminus\{(0,0)\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi dimensi permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Batas bawah dim([0,1]^2)>=2 (Sperner/Brouwer)</em>, subbab ini membangun landasan langsung menuju <em>Subruang padat 2-dimensi tanpa interior</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tak berorientasi menaikkan dimensi ke $3$ atau $4$.</p>

  </details>

  <details>
  <summary><h3>D. Subruang padat 2-dimensi tanpa interior</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan $\mathbb{Q}^2$, $(\mathbb{R}\setminus\mathbb{Q})^2$, dan $\mathbb{R}^2\setminus\mathbb{Q}^2$ dalam kerangka Dimensi dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbandingan $\mathbb{Q}^2$, $(\mathbb{R}\setminus\mathbb{Q})^2$, dan $\mathbb{R}^2\setminus\mathbb{Q}^2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\dim(\mathbb{Q}^2)=0$, $\dim((\mathbb{R}\setminus\mathbb{Q})^2)=0$, namun $\dim(\mathbb{R}^2\setminus\mathbb{Q}^2)=1$.</li><li>Uji keberadaan garis vertikal/horizontal utuh serta basis persegi berbatas di komplemen.</li><li>$\mathbb{R}^2\setminus\mathbb{Q}^2$ masih memuat garis irasional sehingga $\dim=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dim(\mathbb{Q}^2)=0$, $\dim((\mathbb{R}\setminus\mathbb{Q})^2)=0$, namun $\dim(\mathbb{R}^2\setminus\mathbb{Q}^2)=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keberadaan garis vertikal/horizontal utuh serta basis persegi berbatas di komplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus\mathbb{Q}^2$ masih memuat garis irasional sehingga $\dim=1$. Latihan: dimensi titik dengan tepat $1$ koordinat rasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Subruang rapat berdimensi lebih rendah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Permukaan dasar: T^2, silinder, dan Mobius</em>, subbab ini membangun landasan langsung menuju <em>Karakterisasi interior di R^2</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira subruang rapat di $\mathbb{R}^2$ pasti berdimensi $2$.</p>

  </details>

  <details>
  <summary><h3>E. Karakterisasi interior di R^2</h3></summary>

  <p><strong>Catatan:</strong> Teorema: subruang $A\subset\mathbb{R}^2$ berdimensi $2$ tepat bila berinterior tak kosong dalam kerangka Dimensi dua.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami teorema: subruang $A\subset\mathbb{R}^2$ berdimensi $2$ tepat bila berinterior tak kosong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk $A\subset\mathbb{R}^n$, $\dim(A)=n\iff\operatorname{int}_{\mathbb{R}^n}(A)\neq\emptyset$.</li><li>Cari satu bola buka di $A$ untuk $\dim=2$, atau buktikan interior kosong untuk $\dim\le 1$.</li><li>$\mathbb{R}^2\setminus(\text{garis})$ berinterior tak kosong ($\dim=2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A\subset\mathbb{R}^n$, $\dim(A)=n\iff\operatorname{int}_{\mathbb{R}^n}(A)\neq\emptyset$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari satu bola buka di $A$ untuk $\dim=2$, atau buktikan interior kosong untuk $\dim\le 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus(\text{garis})$ berinterior tak kosong ($\dim=2$). Latihan: dimensi $\mathbb{R}^2\setminus S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi dimensi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Subruang padat 2-dimensi tanpa interior</em>, subbab ini membangun landasan langsung menuju <em>Teorema fundamental dim(R^n)=dim(I^n)=n</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kriteria interior untuk dimensi antara $1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Invarian dimensi ruang Euklides</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Invarian dimensi ruang Euklides secara runtut melalui: Teorema fundamental dim(R^n)=dim(I^n)=n, Teorema invariansi domain Brouwer (1912), Akibat R^n homeomorfis R^m tepat bila n=m, Mengapa aljabar linear tidak cukup, Teorema titik tetap Brouwer sebagai ekuivalen, Pemisahan R^n oleh tertutup berdimensi <= n-2. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Teorema fundamental dim(R^n)=dim(I^n)=n</h3></summary>

  <p><strong>Catatan:</strong> Dua bagian bukti untuk setiap bilangan asli $n$ dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dua bagian bukti untuk setiap bilangan asli $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk semua $n\ge 1$, $\operatorname{ind}(\mathbb{R}^n)=\operatorname{Ind}(\mathbb{R}^n)=\dim(\mathbb{R}^n)=n$.</li><li>Batas atas lewat liputan bata $n$-dimensi (orde $n$); batas bawah lewat pemisahan muka berlawanan kubus $I^n$.</li><li>Pada $n=3$, liputan bata 3D maksimal $4$ balok bertemu (orde $3$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua $n\ge 1$, $\operatorname{ind}(\mathbb{R}^n)=\operatorname{Ind}(\mathbb{R}^n)=\dim(\mathbb{R}^n)=n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas atas lewat liputan bata $n$-dimensi (orde $n$); batas bawah lewat pemisahan muka berlawanan kubus $I^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=3$, liputan bata 3D maksimal $4$ balok bertemu (orde $3$). Latihan: bandingkan $2^n$ vs $n+1$ sudut pertemuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema fundamental teori dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Karakterisasi interior di R^2</em>, subbab ini membangun landasan langsung menuju <em>Teorema invariansi domain Brouwer (1912)</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap batas bawah otomatis dari aljabar linear.</p>

  </details>

  <details>
  <summary><h3>B. Teorema invariansi domain Brouwer (1912)</h3></summary>

  <p><strong>Catatan:</strong> Injeksi kontinu dari buka $U\subset\mathbb{R}^n$ ke $\mathbb{R}^n$ adalah peta buka dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami injeksi kontinu dari buka $U\subset\mathbb{R}^n$ ke $\mathbb{R}^n$ adalah peta buka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $U\subset\mathbb{R}^n$ terbuka dan $f:U\to\mathbb{R}^n$ kontinu injektif, maka $f(U)$ terbuka dan $f:U\to f(U)$ homeomorfisma.</li><li>Cek empat syarat: $U$ terbuka, $f$ kontinu, $f$ injektif, dan dimensi domain = kodomain.</li><li>$f:(0,1)\to\mathbb{R}^2$, $t\mapsto(t,0)$ tak terbuka karena dimensi berbeda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $U\subset\mathbb{R}^n$ terbuka dan $f:U\to\mathbb{R}^n$ kontinu injektif, maka $f(U)$ terbuka dan $f:U\to f(U)$ homeomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek empat syarat: $U$ terbuka, $f$ kontinu, $f$ injektif, dan dimensi domain = kodomain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f:(0,1)\to\mathbb{R}^2$, $t\mapsto(t,0)$ tak terbuka karena dimensi berbeda. Latihan: cek $f:[0,1)\to\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema inti Brouwer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema fundamental dim(R^n)=dim(I^n)=n</em>, subbab ini membangun landasan langsung menuju <em>Akibat R^n homeomorfis R^m tepat bila n=m</em>. <em>Sumber:</em> Hatcher, A. (2002). Algebraic Topology, Thm. 2B.3; Lee, J. M. (2011). Introduction to Topological Manifolds. <em>Invariance of domain</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan Brouwer pada ruang Banach tak hingga seperti $\ell^\infty$.</p>

  </details>

  <details>
  <summary><h3>C. Akibat R^n homeomorfis R^m tepat bila n=m</h3></summary>

  <p><strong>Catatan:</strong> Ketidakmungkinan homeomorfisma beda dimensi dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ketidakmungkinan homeomorfisma beda dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila $n>m$ dan $f:U\subset\mathbb{R}^n\to\mathbb{R}^m$ injeksi kontinu, inklusi $\iota\circ f:U\to\mathbb{R}^n$ berinterior kosong (melanggar Brouwer).</li><li>Gunakan kontradiksi komposisi dengan inklusi standar $\mathbb{R}^m\hookrightarrow\mathbb{R}^n$.</li><li>$\mathbb{R}^2\not\cong\mathbb{R}^3$ dan $B^4\not\cong B^5$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $n>m$ dan $f:U\subset\mathbb{R}^n\to\mathbb{R}^m$ injeksi kontinu, inklusi $\iota\circ f:U\to\mathbb{R}^n$ berinterior kosong (melanggar Brouwer).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kontradiksi komposisi dengan inklusi standar $\mathbb{R}^m\hookrightarrow\mathbb{R}^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\not\cong\mathbb{R}^3$ dan $B^4\not\cong B^5$. Latihan: buktikan tak ada injeksi kontinu $B^2\to\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Invariansi dimensi ruang Euklides.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema invariansi domain Brouwer (1912)</em>, subbab ini membangun landasan langsung menuju <em>Mengapa aljabar linear tidak cukup</em>. <em>Sumber:</em> Tao, T. (2011), <em>Brouwer&rsquo;s fixed point and invariance of domain theorems</em> (<a href="https://terrytao.wordpress.com/2011/06/13/brouwers-fixed-point-and-invariance-of-domain-theorems-and-hilberts-fifth-problem/">terrytao.wordpress.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $|\mathbb{R}^2|=|\mathbb{R}^3|$ menjamin homeomorfisma.</p>

  </details>

  <details>
  <summary><h3>D. Mengapa aljabar linear tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Pembeda dimensi Hamel/vektor vs dimensi topologis dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pembeda dimensi Hamel/vektor vs dimensi topologis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Homeomorfisma tidak wajib linear sehingga dimensi ruang vektor tidak membuktikan invariansi topologis.</li><li>Bandingkan homeomorfisma tak linear $(x,y)\mapsto(x^3,y+x^2)$ dengan dimensi Hamel $\mathbb{R}$ atas $\mathbb{Q}$.</li><li>$\mathbb{Q}$ berdimensi vektor $1$ atas $\mathbb{Q}$ tetapi berdimensi topologis $0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisma tidak wajib linear sehingga dimensi ruang vektor tidak membuktikan invariansi topologis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan homeomorfisma tak linear $(x,y)\mapsto(x^3,y+x^2)$ dengan dimensi Hamel $\mathbb{R}$ atas $\mathbb{Q}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{Q}$ berdimensi vektor $1$ atas $\mathbb{Q}$ tetapi berdimensi topologis $0$. Latihan: jelaskan perbedaan keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Klarifikasi aljabar vs topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Akibat R^n homeomorfis R^m tepat bila n=m</em>, subbab ini membangun landasan langsung menuju <em>Teorema titik tetap Brouwer sebagai ekuivalen</em>. <em>Sumber:</em> Tao, T. (2011), <em>Brouwer&rsquo;s fixed point and invariance of domain theorems</em> (<a href="https://terrytao.wordpress.com/2011/06/13/brouwers-fixed-point-and-invariance-of-domain-theorems-and-hilberts-fifth-problem/">terrytao.wordpress.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuktikan $\dim_{\text{top}}(\mathbb{R}^n)=n$ hanya dari basis standar.</p>

  </details>

  <details>
  <summary><h3>E. Teorema titik tetap Brouwer sebagai ekuivalen</h3></summary>

  <p><strong>Catatan:</strong> Rantai implikasi Brouwer -> stabilitas nol -> invariansi domain dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami rantai implikasi Brouwer -> stabilitas nol -> invariansi domain.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tao (2011) merangkai bukti Brouwer dari tidak adanya retraksi $D^n\to S^{n-1}$.</li><li>Komposisikan retraksi hipotetis $r:D^n\to S^{n-1}$ dengan $x\mapsto -x$ untuk mendapat peta tanpa titik tetap.</li><li>Pada $n=1$, $[-1,1]\to\{-1,1\}$ mustahil karena Teorema Nilai Antara.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tao (2011) merangkai bukti Brouwer dari tidak adanya retraksi $D^n\to S^{n-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Komposisikan retraksi hipotetis $r:D^n\to S^{n-1}$ dengan $x\mapsto -x$ untuk mendapat peta tanpa titik tetap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $n=1$, $[-1,1]\to\{-1,1\}$ mustahil karena Teorema Nilai Antara. Latihan: uji mengapa $x\mapsto -x$ menghancurkan titik tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Rantai konseptual Brouwer.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengapa aljabar linear tidak cukup</em>, subbab ini membangun landasan langsung menuju <em>Pemisahan R^n oleh tertutup berdimensi <= n-2</em>. <em>Sumber:</em> Tao, T. (2011), <em>Brouwer&rsquo;s fixed point and invariance of domain theorems</em> (<a href="https://terrytao.wordpress.com/2011/06/13/brouwers-fixed-point-and-invariance-of-domain-theorems-and-hilberts-fifth-problem/">terrytao.wordpress.com</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik tetap Brouwer berlaku pada bola buka $B^n$.</p>

  </details>

  <details>
  <summary><h3>F. Pemisahan R^n oleh tertutup berdimensi <= n-2</h3></summary>

  <p><strong>Catatan:</strong> Generalisasi Poincaré untuk komplemen himpunan tertutup dalam kerangka Invarian dimensi ruang Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami generalisasi Poincaré untuk komplemen himpunan tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Himpunan tertutup $F\subset\mathbb{R}^n$ dengan $\dim(F)\le n-2$ tidak pernah memisahkan $\mathbb{R}^n$.</li><li>Bandingkan dimensi penghalang dengan ambang $n-2$ sebelum menyimpulkan keterhubungan komplemen.</li><li>$\mathbb{R}^3\setminus(\text{sumbu } z)$ tetap terhubung karena $1\le 3-2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan tertutup $F\subset\mathbb{R}^n$ dengan $\dim(F)\le n-2$ tidak pernah memisahkan $\mathbb{R}^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dimensi penghalang dengan ambang $n-2$ sebelum menyimpulkan keterhubungan komplemen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^3\setminus(\text{sumbu } z)$ tetap terhubung karena $1\le 3-2$. Latihan: apakah $S^1$ memisahkan $\mathbb{R}^3$?</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema pemisahan Engelking.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema titik tetap Brouwer sebagai ekuivalen</em>, subbab ini membangun landasan langsung menuju <em>Monotonisitas subruang</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan Cantor tertutup dapat memutus $\mathbb{R}^2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pewarisan dimensi pada subruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pewarisan dimensi pada subruang secara runtut melalui: Monotonisitas subruang, Teorema penjumlahan tertutup terhitung, Pertidaksamaan Urysohn, Subruang terbuka tak kosong di R^n, Pewarisan pada irisan. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Monotonisitas subruang</h3></summary>

  <p><strong>Catatan:</strong> $Y\subset X\implies\dim(Y)\le\dim(X)$ tanpa syarat tertutup dalam kerangka Pewarisan dimensi pada subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $Y\subset X\implies\dim(Y)\le\dim(X)$ tanpa syarat tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada ruang metrik separabel, setiap subruang $Y\subset X$ memenuhi $\dim(Y)\le\dim(X)$.</li><li>Induksi via inklusi batas relatif $\partial_Y(Y\cap U)\subset Y\cap\partial_X U$.</li><li>Seluruh subruang $\mathbb{R}^2$ berdimensi $\le 2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik separabel, setiap subruang $Y\subset X$ memenuhi $\dim(Y)\le\dim(X)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi via inklusi batas relatif $\partial_Y(Y\cap U)\subset Y\cap\partial_X U$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dim(S^1\setminus\{(1,0)\})\le\dim(S^1)=1$ dan $\dim(\mathbb{Q}\times\{0\})\le\dim(\mathbb{R}^2)=2$. Latihan: buktikan inklusi batas relatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Pewarisan ke bawah mutlak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pemisahan R^n oleh tertutup berdimensi <= n-2</em>, subbab ini membangun landasan langsung menuju <em>Teorema penjumlahan tertutup terhitung</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\partial_Y(Y\cap U)=Y\cap\partial_X U$.</p>

  </details>

  <details>
  <summary><h3>B. Teorema penjumlahan tertutup terhitung</h3></summary>

  <p><strong>Catatan:</strong> Gabungan terhitung $F_k$ tertutup berdimensi $\le n$ dalam kerangka Pewarisan dimensi pada subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami gabungan terhitung $F_k$ tertutup berdimensi $\le n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $X=\bigcup_{k=1}^\infty F_k$ metrik separabel dengan $F_k$ tertutup dan $\dim(F_k)\le n$, maka $\dim(X)\le n$.</li><li>Pecah ruang menjadi potongan tertutup sederhana lalu ambil maksimum dimensinya.</li><li>$\bigcup_{k\in\mathbb{Z}}(\{k\}\times\mathbb{R})$ berdimensi $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X=\bigcup_{k=1}^\infty F_k$ metrik separabel dengan $F_k$ tertutup dan $\dim(F_k)\le n$, maka $\dim(X)\le n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah ruang menjadi potongan tertutup sederhana lalu ambil maksimum dimensinya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\bigcup_{k\in\mathbb{Z}}(\{k\}\times\mathbb{R})$ berdimensi $1$. Latihan: dimensi $\bigcup_n S^1(0,1/n)\cup\{(0,0)\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penjumlahan klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Monotonisitas subruang</em>, subbab ini membangun landasan langsung menuju <em>Pertidaksamaan Urysohn</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai teorema tanpa mengecek ketertutupan relatif $F_k$.</p>

  </details>

  <details>
  <summary><h3>C. Pertidaksamaan Urysohn</h3></summary>

  <p><strong>Catatan:</strong> $\dim(A\cup B)\le\dim A+\dim B+1$ untuk subruang sembarang dalam kerangka Pewarisan dimensi pada subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim(A\cup B)\le\dim A+\dim B+1$ untuk subruang sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk sembarang dua subruang metrik separabel, $\dim(A\cup B)\le\dim(A)+\dim(B)+1$.</li><li>Gunakan batas $+1$ saat salah satu himpunan gagal tertutup di gabungannya.</li><li>$\mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q})$ mencapai tepat $0+0+1=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang dua subruang metrik separabel, $\dim(A\cup B)\le\dim(A)+\dim(B)+1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas $+1$ saat salah satu himpunan gagal tertutup di gabungannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q})$ mencapai tepat $0+0+1=1$. Latihan: batas atas bila $\dim A=1, \dim B=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema dekomposisi Urysohn.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema penjumlahan tertutup terhitung</em>, subbab ini membangun landasan langsung menuju <em>Subruang terbuka tak kosong di R^n</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $+1$ pada rumus gabungan tak tertutup.</p>

  </details>

  <details>
  <summary><h3>D. Subruang terbuka tak kosong di R^n</h3></summary>

  <p><strong>Catatan:</strong> Setiap open set tak kosong di $\mathbb{R}^n$ tepat berdimensi $n$ dalam kerangka Pewarisan dimensi pada subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami setiap open set tak kosong di $\mathbb{R}^n$ tepat berdimensi $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bola buka $B(x,\varepsilon)\subset U\subset\mathbb{R}^n$ memberi jepitan $n\le\dim(U)\le n$.</li><li>Tampilkan satu bola buka di dalam $U$ untuk batas bawah langsung.</li><li>$\mathrm{GL}_n(\mathbb{R})$ terbuka di $\mathbb{R}^{n^2}$ sehingga $\dim=n^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bola buka $B(x,\varepsilon)\subset U\subset\mathbb{R}^n$ memberi jepitan $n\le\dim(U)\le n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan satu bola buka di dalam $U$ untuk batas bawah langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathrm{GL}_n(\mathbb{R})$ terbuka di $\mathbb{R}^{n^2}$ sehingga $\dim=n^2$. Latihan: dimensi $\mathbb{R}^3\setminus\mathbb{Q}^3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jepitan himpunan buka.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pertidaksamaan Urysohn</em>, subbab ini membangun landasan langsung menuju <em>Pewarisan pada irisan</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuang titik terhitung menurunkan dimensi $\mathbb{R}^n$.</p>

  </details>

  <details>
  <summary><h3>E. Pewarisan pada irisan</h3></summary>

  <p><strong>Catatan:</strong> $\dim(A\cap B)\le\min(\dim A,\dim B)$ dalam kerangka Pewarisan dimensi pada subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim(A\cap B)\le\min(\dim A,\dim B)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dari monotonisitas pada $A\cap B\subset A$ dan $A\cap B\subset B$, diperoleh $\dim(A\cap B)\le\min(\dim A,\dim B)$.</li><li>Gunakan nilai minimum sebagai batas atas mutlak sebelum analisis transversal khusus.</li><li>Irisan dua bidang di $\mathbb{R}^3$ berdimensi $-1, 1,$ atau $2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari monotonisitas pada $A\cap B\subset A$ dan $A\cap B\subset B$, diperoleh $\dim(A\cap B)\le\min(\dim A,\dim B)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai minimum sebagai batas atas mutlak sebelum analisis transversal khusus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: irisan dua bidang di $\mathbb{R}^3$ berdimensi $-1, 1,$ atau $2$. Latihan: kemungkinan dimensi irisan $S^2$ dengan bidang datar.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas atas irisan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Subruang terbuka tak kosong di R^n</em>, subbab ini membangun landasan langsung menuju <em>Teorema produk subaditif</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira irisan dua permukaan di $\mathbb{R}^3$ wajib selalu garis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Dimensi hasil kali</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dimensi hasil kali secara runtut melalui: Teorema produk subaditif, Kasus kesamaan tepat produk, Kejutan Pontryagin (1930), Produk dengan ruang 0-dimensi, Produk terhitung dan kubus Hilbert. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Teorema produk subaditif</h3></summary>

  <p><strong>Catatan:</strong> $\dim(X\times Y)\le\dim X+\dim Y$ untuk ruang tak kosong dalam kerangka Dimensi hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim(X\times Y)\le\dim X+\dim Y$ untuk ruang tak kosong.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk ruang metrik separabel tak kosong $X,Y$, berlaku $\dim(X\times Y)\le\dim(X)+\dim(Y)$.</li><li>Induksi memakai $\partial(U\times V)=(\partial U\times\overline{V})\cup(\overline{U}\times\partial V)$.</li><li>$\dim(S^1\times\mathbb{R})\le 2$ dan $\dim(T^2)\le 2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang metrik separabel tak kosong $X,Y$, berlaku $\dim(X\times Y)\le\dim(X)+\dim(Y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Induksi memakai $\partial(U\times V)=(\partial U\times\overline{V})\cup(\overline{U}\times\partial V)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dim(S^1\times\mathbb{R})\le 2$ dan $\dim(T^2)\le 2$. Latihan: cek rumus batas pada $[0,1]^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subaditivitas produk berhingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pewarisan pada irisan</em>, subbab ini membangun landasan langsung menuju <em>Kasus kesamaan tepat produk</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan kasus $Y=\emptyset$ ($\dim=-1$).</p>

  </details>

  <details>
  <summary><h3>B. Kasus kesamaan tepat produk</h3></summary>

  <p><strong>Catatan:</strong> Kapan $\dim(X\times Y)=\dim X+\dim Y$ berlaku dalam kerangka Dimensi hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kapan $\dim(X\times Y)=\dim X+\dim Y$ berlaku.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kesamaan selalu berlaku bila salah satu faktor adalah $[0,1], \mathbb{R}, S^k$, atau manifold.</li><li>Pastikan satu faktor adalah ruang interval/bola/manifold sebelum mengganti $\le$ dengan $=$.</li><li>$\dim(C\times[0,1])=1$ dan $\dim(S^2\times S^1)=3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesamaan selalu berlaku bila salah satu faktor adalah $[0,1], \mathbb{R}, S^k$, atau manifold.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan satu faktor adalah ruang interval/bola/manifold sebelum mengganti $\le$ dengan $=$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dim(C\times[0,1])=1$ dan $\dim(S^2\times S^1)=3$. Latihan: hitung $\dim(T^n)$ dan $\dim(\mathbb{R}^m\times S^n)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kondisi cukup kesamaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema produk subaditif</em>, subbab ini membangun landasan langsung menuju <em>Kejutan Pontryagin (1930)</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kesamaan berlaku untuk seluruh pasangan kompak.</p>

  </details>

  <details>
  <summary><h3>C. Kejutan Pontryagin (1930)</h3></summary>

  <p><strong>Catatan:</strong> Dua ruang kompak $2$-dimensi berproduk $3$-dimensi dalam kerangka Dimensi hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dua ruang kompak $2$-dimensi berproduk $3$-dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pontryagin membangun $P_2, P_3$ kompak dengan $\dim P_2=\dim P_3=2$ namun $\dim(P_2\times P_3)=3$.</li><li>Gunakan selalu tanda $\le$ pada pembuktian umum tanpa hipotesis faktor.</li><li>Interaksi torsi mod $2$ dan mod $3$ menurunkan dimensi produk dari $4$ ke $3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pontryagin membangun $P_2, P_3$ kompak dengan $\dim P_2=\dim P_3=2$ namun $\dim(P_2\times P_3)=3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan selalu tanda $\le$ pada pembuktian umum tanpa hipotesis faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interaksi torsi mod $2$ dan mod $3$ menurunkan dimensi produk dari $4$ ke $3$. Latihan: mengapa $\mathbb{R}^2\times\mathbb{R}^2$ tetap $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas tajam teorema produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kasus kesamaan tepat produk</em>, subbab ini membangun landasan langsung menuju <em>Produk dengan ruang 0-dimensi</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\dim(X\times Y)=\dim X+\dim Y$ tanpa syarat.</p>

  </details>

  <details>
  <summary><h3>D. Produk dengan ruang 0-dimensi</h3></summary>

  <p><strong>Catatan:</strong> $\dim(X\times Z)=\dim X$ bila $Z\neq\emptyset, \dim Z=0$ dalam kerangka Dimensi hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim(X\times Z)=\dim X$ bila $Z\neq\emptyset, \dim Z=0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jepitan $\dim(X)=\dim(X\times\{z\})\le\dim(X\times Z)\le\dim X+0$ memberi kesamaan tepat.</li><li>Pakai monotonisitas dari bawah dan subaditivitas dari atas.</li><li>$\dim(\mathbb{R}\times C)=1$ dan $\dim(S^2\times\mathbb{Q})=2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jepitan $\dim(X)=\dim(X\times\{z\})\le\dim(X\times Z)\le\dim X+0$ memberi kesamaan tepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai monotonisitas dari bawah dan subaditivitas dari atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dim(\mathbb{R}\times C)=1$ dan $\dim(S^2\times\mathbb{Q})=2$. Latihan: hitung $\dim(\mathbb{R}^2\times(\mathbb{R}\setminus\mathbb{Q}))$.</p>

  <h4>Batas Cakupan</h4>
  <p>Produk dengan faktor nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kejutan Pontryagin (1930)</em>, subbab ini membangun landasan langsung menuju <em>Produk terhitung dan kubus Hilbert</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathbb{R}\times C$ berdimensi $2$.</p>

  </details>

  <details>
  <summary><h3>E. Produk terhitung dan kubus Hilbert</h3></summary>

  <p><strong>Catatan:</strong> $\dim([0,1]^\mathbb{N})=\dim(\ell^2)=\infty$ dalam kerangka Dimensi hasil kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim([0,1]^\mathbb{N})=\dim(\ell^2)=\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kubus Hilbert $Q=[0,1]^{\mathbb{N}}$ memuat salinan $[0,1]^n$ untuk semua $n$, sehingga $\dim(Q)=\infty$.</li><li>Benamkan $[0,1]^n$ untuk sembarang $n$ lalu terapkan monotonisitas.</li><li>$C([0,1])$ memuat ruang polinom derajat $<n$ ($\cong\mathbb{R}^n$), jadi $\dim=\infty$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kubus Hilbert $Q=[0,1]^{\mathbb{N}}$ memuat salinan $[0,1]^n$ untuk semua $n$, sehingga $\dim(Q)=\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Benamkan $[0,1]^n$ untuk sembarang $n$ lalu terapkan monotonisitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $C([0,1])$ memuat ruang polinom derajat $<n$ ($\cong\mathbb{R}^n$), jadi $\dim=\infty$. Latihan: cek pembenaman $[0,1]^n\hookrightarrow C([0,1])$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Produk dengan ruang 0-dimensi</em>, subbab ini membangun landasan langsung menuju <em>Definisi lokal-Euklides n-dimensi</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang metrik kompak wajib berdimensi hingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ruang lokal Euklides</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ruang lokal Euklides secara runtut melalui: Definisi lokal-Euklides n-dimensi, Peta lokal (chart) dan atlas topologis, Keunikan dimensi lokal, Syarat Hausdorff dan basis terhitung, Ruang lokal-Euklides berbatas (H^n). Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Definisi lokal-Euklides n-dimensi</h3></summary>

  <p><strong>Catatan:</strong> Setiap titik punya lingkungan buka homeomorfis $\mathbb{R}^n$ dalam kerangka Ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami setiap titik punya lingkungan buka homeomorfis $\mathbb{R}^n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$X$ lokal-Euklides $n$-dimensi bila tiap $x\in X$ punya $U$ buka dengan $\varphi:U\to V\subset\mathbb{R}^n$ homeomorfisma.</li><li>Persempit $V$ menjadi bola buka $B(x,\varepsilon)\cong\mathbb{R}^n$ bila diperlukan.</li><li>$S^1$ lokal-Euklides $1$-dimensi via busur buka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$X$ lokal-Euklides $n$-dimensi bila tiap $x\in X$ punya $U$ buka dengan $\varphi:U\to V\subset\mathbb{R}^n$ homeomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Persempit $V$ menjadi bola buka $B(x,\varepsilon)\cong\mathbb{R}^n$ bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1$ lokal-Euklides $1$-dimensi via busur buka. Latihan: buktikan $B(0,1)\cong\mathbb{R}^n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi murni lokal-Euklides.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Produk terhitung dan kubus Hilbert</em>, subbab ini membangun landasan langsung menuju <em>Peta lokal (chart) dan atlas topologis</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $X$ harus homeomorfis global dengan $\mathbb{R}^n$.</p>

  </details>

  <details>
  <summary><h3>B. Peta lokal (chart) dan atlas topologis</h3></summary>

  <p><strong>Catatan:</strong> Keluarga peta peliput beserta peta transisi dalam kerangka Ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keluarga peta peliput beserta peta transisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Atlas topologis $\{(U_\alpha,\varphi_\alpha)\}$ memenuhi $\bigcup U_\alpha=X$ dengan transisi $\varphi_\beta\circ\varphi_\alpha^{-1}$ homeomorfisma.</li><li>Cek liputan penuh, homeomorfisma tiap peta, dan kontinuitas peta transisi serta inversnya.</li><li>Dua proyeksi stereografis meliput penuh $S^n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Atlas topologis $\{(U_\alpha,\varphi_\alpha)\}$ memenuhi $\bigcup U_\alpha=X$ dengan transisi $\varphi_\beta\circ\varphi_\alpha^{-1}$ homeomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek liputan penuh, homeomorfisma tiap peta, dan kontinuitas peta transisi serta inversnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua proyeksi stereografis meliput penuh $S^n$. Latihan: tulis transisi $\varphi_S\circ\varphi_N^{-1}$ di $\mathbb{R}^n\setminus\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasa atlas topologis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi lokal-Euklides n-dimensi</em>, subbab ini membangun landasan langsung menuju <em>Keunikan dimensi lokal</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $S^n$ bisa diliput satu peta tunggal.</p>

  </details>

  <details>
  <summary><h3>C. Keunikan dimensi lokal</h3></summary>

  <p><strong>Catatan:</strong> Bukti via invariansi domain Brouwer dalam kerangka Ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti via invariansi domain Brouwer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika satu titik berada di peta ke $\mathbb{R}^n$ dan $\mathbb{R}^m$, transisi memaksa $n=m$ lewat Brouwer (Bab 5C).</li><li>Pada $X$ terhubung, himpunan titik berdimensi lokal $n$ bersifat buka dan saling lepas sehingga hanya satu $n$ tak kosong.</li><li>$\mathbb{R}\sqcup\mathbb{R}^2$ punya dua komponen berbeda dimensi; manifold menuntut $n$ seragam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu titik berada di peta ke $\mathbb{R}^n$ dan $\mathbb{R}^m$, transisi memaksa $n=m$ lewat Brouwer (Bab 5C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $X$ terhubung, himpunan titik berdimensi lokal $n$ bersifat buka dan saling lepas sehingga hanya satu $n$ tak kosong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}\sqcup\mathbb{R}^2$ punya dua komponen berbeda dimensi; manifold menuntut $n$ seragam. Latihan: buktikan tak ada irisan peta $\mathbb{R}^2$ dan $\mathbb{R}^3$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keunikan dimensi ruang lokal-Euklides.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peta lokal (chart) dan atlas topologis</em>, subbab ini membangun landasan langsung menuju <em>Syarat Hausdorff dan basis terhitung</em>. <em>Sumber:</em> Hatcher, A. (2002). Algebraic Topology, Thm. 2B.3; Lee, J. M. (2011). Introduction to Topological Manifolds. <em>Invariance of domain</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap keunikan otomatis tanpa Brouwer.</p>

  </details>

  <details>
  <summary><h3>D. Syarat Hausdorff dan basis terhitung</h3></summary>

  <p><strong>Catatan:</strong> Menutup celah patologi menuju manifold topologis dalam kerangka Ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami menutup celah patologi menuju manifold topologis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menambahkan Hausdorff dan basis terhitung mencegah garis dua asal dan garis panjang.</li><li>Uji ketiga aksioma terpisah: lokal-Euklides, Hausdorff, dan basis terhitung.</li><li>Garis dengan dua asal lokal-Euklides namun gagal Hausdorff.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambahkan Hausdorff dan basis terhitung mencegah garis dua asal dan garis panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga aksioma terpisah: lokal-Euklides, Hausdorff, dan basis terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis dengan dua asal lokal-Euklides namun gagal Hausdorff. Latihan: alasan subruang $\mathbb{R}^k$ otomatis Hausdorff dan berbasis terhitung.</p>

  <h4>Batas Cakupan</h4>
  <p>Transisi ke definisi manifold Buku 34.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keunikan dimensi lokal</em>, subbab ini membangun landasan langsung menuju <em>Ruang lokal-Euklides berbatas (H^n)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan lokal-Euklides dengan manifold.</p>

  </details>

  <details>
  <summary><h3>E. Ruang lokal-Euklides berbatas (H^n)</h3></summary>

  <p><strong>Catatan:</strong> Peta ke setengah-ruang $\mathbb{H}^n=\{x_n\ge 0\}$ dalam kerangka Ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peta ke setengah-ruang $\mathbb{H}^n=\{x_n\ge 0\}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Akibat Brouwer, titik interior ($\{x_n>0\}$) tak pernah dipetakan homeomorfis ke titik batas ($\{x_n=0\}$).</li><li>Klasifikasikan tiap titik melalui citra petanya di $\mathbb{H}^n$.</li><li>$D^2$ memiliki interior $B^2$ dan batas $S^1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akibat Brouwer, titik interior ($\{x_n>0\}$) tak pernah dipetakan homeomorfis ke titik batas ($\{x_n=0\}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan tiap titik melalui citra petanya di $\mathbb{H}^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $D^2$ memiliki interior $B^2$ dan batas $S^1$. Latihan: batas dari $S^1\times[0,1]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar ruang berbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Syarat Hausdorff dan basis terhitung</em>, subbab ini membangun landasan langsung menuju <em>Ruang Euklides, open set, dan bola S^n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut persegi bukan titik batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Contoh ruang lokal Euklides</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Contoh ruang lokal Euklides secara runtut melalui: Ruang Euklides, open set, dan bola S^n, Produk: silinder dan torus T^n, Ruang proyektif real RP^n, Grup matriks GL_n(R) dan SO(2), Grafik fungsi kontinu di R^{n+1}. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Ruang Euklides, open set, dan bola S^n</h3></summary>

  <p><strong>Catatan:</strong> Atlas eksplisit proyeksi stereografis dalam kerangka Contoh ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami atlas eksplisit proyeksi stereografis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\varphi_N(x_1,\dots,x_{n+1})=\frac{1}{1-x_{n+1}}(x_1,\dots,x_n)$ memetakan $S^n\setminus\{N\}\xrightarrow{\sim}\mathbb{R}^n$.</li><li>Gunakan dua peta dari kutub utara $N$ dan kutub selatan $S$ untuk meliputi seluruh $S^n$.</li><li>Pada $S^1$, $(-1,0)\mapsto -1$ dan $(0,-1)\mapsto 0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\varphi_N(x_1,\dots,x_{n+1})=\frac{1}{1-x_{n+1}}(x_1,\dots,x_n)$ memetakan $S^n\setminus\{N\}\xrightarrow{\sim}\mathbb{R}^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dua peta dari kutub utara $N$ dan kutub selatan $S$ untuk meliputi seluruh $S^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $S^1$, $(-1,0)\mapsto -1$ dan $(0,-1)\mapsto 0$. Latihan: hitung invers $\varphi_N^{-1}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Atlas bola $S^n$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang lokal-Euklides berbatas (H^n)</em>, subbab ini membangun landasan langsung menuju <em>Produk: silinder dan torus T^n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan kutub proyeksi $N$.</p>

  </details>

  <details>
  <summary><h3>B. Produk: silinder dan torus T^n</h3></summary>

  <p><strong>Catatan:</strong> Hasil kali peta lokal tetap peta lokal dalam kerangka Contoh ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami hasil kali peta lokal tetap peta lokal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Produk peta $(U\times V,\varphi\times\psi)$ mendarat di $\mathbb{R}^{m+n}$.</li><li>Kalikan seluruh peta dari atlas faktor pertama dan kedua.</li><li>$T^2=S^1\times S^1$ diliput $4$ peta produk ($\dim=2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk peta $(U\times V,\varphi\times\psi)$ mendarat di $\mathbb{R}^{m+n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh peta dari atlas faktor pertama dan kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T^2=S^1\times S^1$ diliput $4$ peta produk ($\dim=2$). Latihan: $\mathbb{R}^2\times S^3$ berdimensi $5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Produk ruang lokal-Euklides.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang Euklides, open set, dan bola S^n</em>, subbab ini membangun landasan langsung menuju <em>Ruang proyektif real RP^n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\dim(T^2)=3$ karena gambar di $\mathbb{R}^3$.</p>

  </details>

  <details>
  <summary><h3>C. Ruang proyektif real RP^n</h3></summary>

  <p><strong>Catatan:</strong> Atlas koordinat homogen standar dalam kerangka Contoh ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami atlas koordinat homogen standar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$U_i=\{[x_0:\dots:x_n]:x_i\neq 0\}$ dengan peta membagi oleh $x_i$ mendarat di $\mathbb{R}^n$.</li><li>Tunjukkan $\bigcup U_i=\mathbb{R}P^n$ dan invers $\varphi_i^{-1}$ kontinu.</li><li>$\mathbb{R}P^1\cong S^1$ dan $\mathbb{R}P^2$ diliput $3$ peta ($\dim=2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$U_i=\{[x_0:\dots:x_n]:x_i\neq 0\}$ dengan peta membagi oleh $x_i$ mendarat di $\mathbb{R}^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan $\bigcup U_i=\mathbb{R}P^n$ dan invers $\varphi_i^{-1}$ kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}P^1\cong S^1$ dan $\mathbb{R}P^2$ diliput $3$ peta ($\dim=2$). Latihan: transisi $\varphi_1\circ\varphi_0^{-1}$ pada $\mathbb{R}P^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh kuotien klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Produk: silinder dan torus T^n</em>, subbab ini membangun landasan langsung menuju <em>Grup matriks GL_n(R) dan SO(2)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathbb{R}P^2$ berdimensi $3$ karena tak muat di $\mathbb{R}^3$.</p>

  </details>

  <details>
  <summary><h3>D. Grup matriks GL_n(R) dan SO(2)</h3></summary>

  <p><strong>Catatan:</strong> Himpunan matriks sebagai lokal-Euklides dalam kerangka Contoh ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami himpunan matriks sebagai lokal-Euklides.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\mathrm{GL}_n(\mathbb{R})=\det^{-1}(\mathbb{R}\setminus\{0\})$ buka di $\mathbb{R}^{n^2}$, sehingga lokal-Euklides berdimensi $n^2$.</li><li>Gunakan kontinuitas determinan untuk $\mathrm{GL}_n$ dan sudut $(\cos\theta,\sin\theta)$ untuk $\mathrm{SO}(2)$.</li><li>$\mathrm{GL}_2(\mathbb{R})$ berdimensi $4$ dan $\mathrm{SO}(2)\cong S^1$ berdimensi $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{GL}_n(\mathbb{R})=\det^{-1}(\mathbb{R}\setminus\{0\})$ buka di $\mathbb{R}^{n^2}$, sehingga lokal-Euklides berdimensi $n^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kontinuitas determinan untuk $\mathrm{GL}_n$ dan sudut $(\cos\theta,\sin\theta)$ untuk $\mathrm{SO}(2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathrm{GL}_2(\mathbb{R})$ berdimensi $4$ dan $\mathrm{SO}(2)\cong S^1$ berdimensi $1$. Latihan: dimensi $\mathrm{SL}_2(\mathbb{R})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar grup matriks Lie.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang proyektif real RP^n</em>, subbab ini membangun landasan langsung menuju <em>Grafik fungsi kontinu di R^{n+1}</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\dim(\mathrm{GL}_2(\mathbb{R}))=2$.</p>

  </details>

  <details>
  <summary><h3>E. Grafik fungsi kontinu di R^{n+1}</h3></summary>

  <p><strong>Catatan:</strong> Homeomorfisma proyeksi vertikal untuk grafik kontinu dalam kerangka Contoh ruang lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami homeomorfisma proyeksi vertikal untuk grafik kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\Gamma_f=\{(x,f(x)):x\in U\}\cong U$ via $\pi(x,f(x))=x$ dengan invers kontinu $x\mapsto(x,f(x))$.</li><li>1. Definisikan $\pi(x,f(x))=x$ dan invers $\sigma(x)=(x,f(x))$; 2. Pastikan $\pi$ kontinu sebagai restriksi proyeksi koordinat; 3. Pastikan $\sigma$ kontinu karena kedua komponennya ($\mathrm{id}$ dan $f$) kontinu.</li><li>$y=|x|$ di $\mathbb{R}^2$ tetap lokal-Euklides $1$-dimensi meski tajam di $0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Gamma_f=\{(x,f(x)):x\in U\}\cong U$ via $\pi(x,f(x))=x$ dengan invers kontinu $x\mapsto(x,f(x))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan $\pi(x,f(x))=x$ dan invers $\sigma(x)=(x,f(x))$; 2. Pastikan $\pi$ kontinu sebagai restriksi proyeksi koordinat; 3. Pastikan $\sigma$ kontinu karena kedua komponennya ($\mathrm{id}$ dan $f$) kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $y=|x|$ di $\mathbb{R}^2$ tetap lokal-Euklides $1$-dimensi meski tajam di $0$. Latihan: $z=x^2+y^2$ berdimensi $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Grafik kontinu vs diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Grup matriks GL_n(R) dan SO(2)</em>, subbab ini membangun landasan langsung menuju <em>Titik percabangan: huruf T, salib, dan kerucut ganda</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak $y=|x|$ sebagai lokal-Euklides karena tak terdiferensialkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Ruang bukan lokal Euklides</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ruang bukan lokal Euklides secara runtut melalui: Titik percabangan: huruf T, salib, dan kerucut ganda, Ruang 0-dimensi tak diskrit (Q dan Cantor), Ruang tak terhubung lokal, Dimensi heterogen (lollipop), Ruang Banach tak hingga (l^2, C([0,1])). Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Titik percabangan: huruf T, salib, dan kerucut ganda</h3></summary>

  <p><strong>Catatan:</strong> Uji penghapusan titik (cut-point) dalam kerangka Ruang bukan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami uji penghapusan titik (cut-point).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada $\mathbb{R}^n\setminus\{0\}$, ada $2$ komponen ($n=1$) atau $1$ komponen ($n\ge 2$).</li><li>Hapus titik $x$ dari lingkungan kecil $U$: jika komponen $>2$ (atau $2$ pada $n=2$), gagal lokal-Euklides.</li><li>Pusat huruf T memberi $3$ komponen; puncak kerucut ganda memberi $2$ komponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathbb{R}^n\setminus\{0\}$, ada $2$ komponen ($n=1$) atau $1$ komponen ($n\ge 2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus titik $x$ dari lingkungan kecil $U$: jika komponen $>2$ (atau $2$ pada $n=2$), gagal lokal-Euklides.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pusat huruf T memberi $3$ komponen; puncak kerucut ganda memberi $2$ komponen. Latihan: uji pusat angka 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji penyangkal cut-point.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Grafik fungsi kontinu di R^{n+1}</em>, subbab ini membangun landasan langsung menuju <em>Ruang 0-dimensi tak diskrit (Q dan Cantor)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangkal tanpa argumen komponen.</p>

  </details>

  <details>
  <summary><h3>B. Ruang 0-dimensi tak diskrit (Q dan Cantor)</h3></summary>

  <p><strong>Catatan:</strong> Keterhubungan lokal wajib untuk n>=1 dalam kerangka Ruang bukan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keterhubungan lokal wajib untuk n>=1.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap ruang lokal-Euklides ($n\ge 1$) terhubung lokal; $\mathbb{Q}$ dan $C$ terputus total.</li><li>Buktikan tiada lingkungan buka terhubung berisi $>1$ titik.</li><li>$(a,b)\cap\mathbb{Q}$ terputus oleh bilangan irasional.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang lokal-Euklides ($n\ge 1$) terhubung lokal; $\mathbb{Q}$ dan $C$ terputus total.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan tiada lingkungan buka terhubung berisi $>1$ titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(a,b)\cap\mathbb{Q}$ terputus oleh bilangan irasional. Latihan: uji $\mathbb{R}^2\setminus(\mathbb{Q}\times\mathbb{R})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan ruang 0-dimensi rapat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Titik percabangan: huruf T, salib, dan kerucut ganda</em>, subbab ini membangun landasan langsung menuju <em>Ruang tak terhubung lokal</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\mathbb{Q}$ adalah 0-manifold.</p>

  </details>

  <details>
  <summary><h3>C. Ruang tak terhubung lokal</h3></summary>

  <p><strong>Catatan:</strong> Kurva sinus topolog dan ruang sisir dalam kerangka Ruang bukan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kurva sinus topolog dan ruang sisir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada kurva sinus topolog, setiap bola di sekitar $(0,0)$ memuat tak hingga cabang terpisah.</li><li>Tunjukkan tidak adanya basis lingkungan buka terhubung lintasan.</li><li>Kurva sinus topolog terhubung dan $\dim=1$, namun bukan 1-manifold.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva sinus topolog, setiap bola di sekitar $(0,0)$ memuat tak hingga cabang terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tidak adanya basis lingkungan buka terhubung lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva sinus topolog terhubung dan $\dim=1$, namun bukan 1-manifold. Latihan: titik gagal ruang sisir.</p>

  <h4>Batas Cakupan</h4>
  <p>Terhubung global vs lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang 0-dimensi tak diskrit (Q dan Cantor)</em>, subbab ini membangun landasan langsung menuju <em>Dimensi heterogen (lollipop)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keterhubungan global cukup.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi heterogen (lollipop)</h3></summary>

  <p><strong>Catatan:</strong> Cakram ditempeli antena ruas garis dalam kerangka Ruang bukan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami cakram ditempeli antena ruas garis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Titik sambung memiliki potongan 2D sekaligus 1D sehingga tidak homeomorfis $\mathbb{R}^1$ maupun $\mathbb{R}^2$.</li><li>Uji penghapusan titik di dekat titik sambung pada kedua cabang.</li><li>$D^2\cup(\{0\}\times[0,1])$ berdimensi $2$ namun gagal lokal-Euklides di $(0,0)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik sambung memiliki potongan 2D sekaligus 1D sehingga tidak homeomorfis $\mathbb{R}^1$ maupun $\mathbb{R}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji penghapusan titik di dekat titik sambung pada kedua cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $D^2\cup(\{0\}\times[0,1])$ berdimensi $2$ namun gagal lokal-Euklides di $(0,0)$. Latihan: uji bidang plus sumbu $z\ge 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kegagalan akibat dimensi tak seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang tak terhubung lokal</em>, subbab ini membangun landasan langsung menuju <em>Ruang Banach tak hingga (l^2, C([0,1]))</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh titik ruang berdimensi $2$ berlingkungan 2D.</p>

  </details>

  <details>
  <summary><h3>E. Ruang Banach tak hingga (l^2, C([0,1]))</h3></summary>

  <p><strong>Catatan:</strong> Ketidakkompakan lokal bola satuan (teorema Riesz) dalam kerangka Ruang bukan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ketidakkompakan lokal bola satuan (teorema Riesz).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang lokal-Euklides wajib lokal kompak; bola tertutup satuan di $\ell^2$ tidak kompak.</li><li>Gunakan barisan ortonormal $\{e_k\}$ berjarak $\sqrt{2}$ tanpa subbarisan konvergen.</li><li>$\ell^2$ dan $C([0,1])$ gagal lokal-Euklides untuk semua $n$ hingga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang lokal-Euklides wajib lokal kompak; bola tertutup satuan di $\ell^2$ tidak kompak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan barisan ortonormal $\{e_k\}$ berjarak $\sqrt{2}$ tanpa subbarisan konvergen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\ell^2$ dan $C([0,1])$ gagal lokal-Euklides untuk semua $n$ hingga. Latihan: $f_k(x)=x^k$ di $C([0,1])$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ruang berdimensi tak hingga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi heterogen (lollipop)</em>, subbab ini membangun landasan langsung menuju <em>Katalog ruang 0D dan 1D</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba proyeksi berhingga ke $\mathbb{R}^n$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel ruang dan dimensinya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel ruang dan dimensinya secara runtut melalui: Katalog ruang 0D dan 1D, Katalog ruang 2D dan 3D, Perbandingan ind, Ind, dim, Tabel subruang R^2 dan R^3, Pohon keputusan lokal-Euklides. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Katalog ruang 0D dan 1D</h3></summary>

  <p><strong>Catatan:</strong> Tabel ringkas sifat kunci ruang dimensi rendah dalam kerangka Tabel ruang dan dimensinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tabel ringkas sifat kunci ruang dimensi rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kolom baku: Ruang, $\dim$, Kompak?, Lokal-Euklides?, dan ciri utama.</li><li>1. Tentukan apakah ruang memenuhi metrik separabel; 2. Bandingkan nilai $\operatorname{ind}$, $\operatorname{Ind}$, dan $\dim$ mulai dari $\emptyset$, diskrit, $\mathbb{Q}$, Cantor, hingga $[0,1], \mathbb{R}, S^1$, graf Y.</li><li>Cantor ($0$, kompak, bukan lokal-Euklides); $S^1$ ($1$, kompak, 1-mfd).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom baku: Ruang, $\dim$, Kompak?, Lokal-Euklides?, dan ciri utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah ruang memenuhi metrik separabel; 2. Bandingkan nilai $\operatorname{ind}$, $\operatorname{Ind}$, dan $\dim$ mulai dari $\emptyset$, diskrit, $\mathbb{Q}$, Cantor, hingga $[0,1], \mathbb{R}, S^1$, graf Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cantor ($0$, kompak, bukan lokal-Euklides); $S^1$ ($1$, kompak, 1-mfd). Latihan: tambah $[0,1)$ dan angka 8.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan cepat 0D/1D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang Banach tak hingga (l^2, C([0,1]))</em>, subbab ini membangun landasan langsung menuju <em>Katalog ruang 2D dan 3D</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\mathbb{Q}$ lokal-Euklides.</p>

  </details>

  <details>
  <summary><h3>B. Katalog ruang 2D dan 3D</h3></summary>

  <p><strong>Catatan:</strong> Tabel permukaan dan 3-manifold dasar dalam kerangka Tabel ruang dan dimensinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tabel permukaan dan 3-manifold dasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kolom mencakup orientabilitas dan ruang pembenaman minimal $\mathbb{R}^k$.</li><li>Bandingkan $S^2, T^2, \mathbb{R}P^2$, botol Klein, $S^3, T^3$, dan $\mathrm{SO}(3)$.</li><li>Botol Klein ($2$, tak orientabel, $\mathbb{R}^4$); $\mathrm{SO}(3)$ ($3$, orientabel, $\mathbb{R}^5$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom mencakup orientabilitas dan ruang pembenaman minimal $\mathbb{R}^k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $S^2, T^2, \mathbb{R}P^2$, botol Klein, $S^3, T^3$, dan $\mathrm{SO}(3)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: botol Klein ($2$, tak orientabel, $\mathbb{R}^4$); $\mathrm{SO}(3)$ ($3$, orientabel, $\mathbb{R}^5$). Latihan: tambah pita Möbius.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan cepat 2D/3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Katalog ruang 0D dan 1D</em>, subbab ini membangun landasan langsung menuju <em>Perbandingan ind, Ind, dim</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dimensi botol Klein $4$.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan ind, Ind, dim</h3></summary>

  <p><strong>Catatan:</strong> Kelas kesetaraan vs perbedaan ketiga fungsi dimensi dalam kerangka Tabel ruang dan dimensinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kelas kesetaraan vs perbedaan ketiga fungsi dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Metrik separabel: $\operatorname{ind}=\operatorname{Ind}=\dim$; metrik non-separabel bisa berbeda.</li><li>Catat hipotesis masing-masing definisi (reguler, normal, metrik separabel).</li><li>Ruang Roy memiliki $\operatorname{ind}=0<\operatorname{Ind}=\dim=1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik separabel: $\operatorname{ind}=\operatorname{Ind}=\dim$; metrik non-separabel bisa berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hipotesis masing-masing definisi (reguler, normal, metrik separabel).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang Roy memiliki $\operatorname{ind}=0<\operatorname{Ind}=\dim=1$. Latihan: kelas terbesar untuk kesetaraan.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas ketiga definisi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Katalog ruang 2D dan 3D</em>, subbab ini membangun landasan langsung menuju <em>Tabel subruang R^2 dan R^3</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiganya identik tanpa syarat.</p>

  </details>

  <details>
  <summary><h3>D. Tabel subruang R^2 dan R^3</h3></summary>

  <p><strong>Catatan:</strong> Ringkasan diagnostik subruang rapat, buka, tutup dalam kerangka Tabel ruang dan dimensinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ringkasan diagnostik subruang rapat, buka, tutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kardinalitas dan kerapatan bukan penentu dimensi topologis.</li><li>Kelompokkan menurut ruang induk beserta alasan satu baris.</li><li>$\mathbb{Q}^2$ ($0$); $(\mathbb{R}\setminus\mathbb{Q})^2$ ($0$); $\mathbb{R}^2\setminus\mathbb{Q}^2$ ($1$); $\mathbb{R}^2\setminus S^1$ ($2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kardinalitas dan kerapatan bukan penentu dimensi topologis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan menurut ruang induk beserta alasan satu baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{Q}^2$ ($0$); $(\mathbb{R}\setminus\mathbb{Q})^2$ ($0$); $\mathbb{R}^2\setminus\mathbb{Q}^2$ ($1$); $\mathbb{R}^2\setminus S^1$ ($2$). Latihan: versi 3D.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan diagnostik subruang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Perbandingan ind, Ind, dim</em>, subbab ini membangun landasan langsung menuju <em>Pohon keputusan lokal-Euklides</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\dim((\mathbb{R}\setminus\mathbb{Q})^2)=2$.</p>

  </details>

  <details>
  <summary><h3>E. Pohon keputusan lokal-Euklides</h3></summary>

  <p><strong>Catatan:</strong> Alur 4 uji dari termurah hingga konstruksi peta dalam kerangka Tabel ruang dan dimensinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alur 4 uji dari termurah hingga konstruksi peta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Urutan: keterhubungan lokal -> kekompakan lokal -> cut-point -> peta eksplisit.</li><li>Hentikan di uji pertama yang gagal untuk membuktikan bukan lokal-Euklides.</li><li>$\ell^2$ gugur di uji 2; huruf T gugur di uji 3.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Urutan: keterhubungan lokal -> kekompakan lokal -> cut-point -> peta eksplisit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan di uji pertama yang gagal untuk membuktikan bukan lokal-Euklides.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\ell^2$ gugur di uji 2; huruf T gugur di uji 3. Latihan: uji $y^2=x^3$ di $\mathbb{R}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan identifikasi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel subruang R^2 dan R^3</em>, subbab ini membangun landasan langsung menuju <em>Dimensi topologis vs Hausdorff</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun peta sebelum uji cut-point.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum dimensi secara runtut melalui: Dimensi topologis vs Hausdorff, Peta kontinu surjektif menaikkan dimensi, Mengabaikan ketertutupan pada penjumlahan, Dimensi intrinsik vs ambient, Lokal-Euklides vs global Euklides. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Dimensi topologis vs Hausdorff</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan bilangan bulat vs fraktal desimal dalam kerangka Kesalahan umum dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perbandingan bilangan bulat vs fraktal desimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Aturan Szpilrajn: $\dim_{\text{top}}(X)\le\dim_H(X)$ untuk ruang metrik separabel.</li><li>Selalu nyatakan apakah yang diminta dimensi topologis (bulat) atau Hausdorff (bisa pecahan).</li><li>Kurva Koch $\dim_{\text{top}}=1$ namun $\dim_H=\ln 4/\ln 3\approx 1{,}26$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Szpilrajn: $\dim_{\text{top}}(X)\le\dim_H(X)$ untuk ruang metrik separabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu nyatakan apakah yang diminta dimensi topologis (bulat) atau Hausdorff (bisa pecahan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Koch $\dim_{\text{top}}=1$ namun $\dim_H=\ln 4/\ln 3\approx 1{,}26$. Latihan: segitiga Sierpiński.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembeda fraktal vs topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pohon keputusan lokal-Euklides</em>, subbab ini membangun landasan langsung menuju <em>Peta kontinu surjektif menaikkan dimensi</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis dimensi topologis Cantor $0{,}63$.</p>

  </details>

  <details>
  <summary><h3>B. Peta kontinu surjektif menaikkan dimensi</h3></summary>

  <p><strong>Catatan:</strong> Contoh penyangkal kurva Peano dalam kerangka Kesalahan umum dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami contoh penyangkal kurva Peano.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kurva Peano $f:[0,1]\twoheadrightarrow[0,1]^2$ kontinu surjektif tetapi gagal injektif.</li><li>Wajib periksa injektivitas dan kontinuitas invers.</li><li>$\dim([0,1])=1<2=\dim([0,1]^2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva Peano $f:[0,1]\twoheadrightarrow[0,1]^2$ kontinu surjektif tetapi gagal injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib periksa injektivitas dan kontinuitas invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva Peano $f:[0,1]\twoheadrightarrow[0,1]^2$ surjektif kontinu tetapi gagal injektif (ada titik dikunjungi $\ge 3$ kali), sehingga tidak melanggar $\dim([0,1])=1<2=\dim([0,1]^2)$. Latihan: syarat bijeksi kontinu kompak-Hausdorff menjadi homeomorfisma.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas peta kontinu biasa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi topologis vs Hausdorff</em>, subbab ini membangun landasan langsung menuju <em>Mengabaikan ketertutupan pada penjumlahan</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\dim(f(X))\le\dim(X)$.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan ketertutupan pada penjumlahan</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan max dim untuk gabungan tak tertutup dalam kerangka Kesalahan umum dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kegagalan max dim untuk gabungan tak tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Teorema penjumlahan menuntut $F_k$ tertutup relatif; selain itu pakai batas Urysohn.</li><li>Uji ketertutupan setiap potongan sebelum mengambil $\max$.</li><li>$\mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q})$ melonjak $0\to 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema penjumlahan menuntut $F_k$ tertutup relatif; selain itu pakai batas Urysohn.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketertutupan setiap potongan sebelum mengambil $\max$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}=\mathbb{Q}\cup(\mathbb{R}\setminus\mathbb{Q})$ melonjak $0\to 1$. Latihan: uji $[0,1)\cup[1,2]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat ketertutupan penjumlahan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peta kontinu surjektif menaikkan dimensi</em>, subbab ini membangun landasan langsung menuju <em>Dimensi intrinsik vs ambient</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua ruang 0D sembarang jadi 0D.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi intrinsik vs ambient</h3></summary>

  <p><strong>Catatan:</strong> Tidak tergantung ruang tempat menggambar dalam kerangka Kesalahan umum dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami tidak tergantung ruang tempat menggambar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dimensi topologis bersifat intrinsik, tidak berubah oleh ruang pembenaman $\mathbb{R}^k$.</li><li>Cari batas atau peta relatif di dalam ruang $X$ itu sendiri.</li><li>$S^2\subset\mathbb{R}^3$ tetap berdimensi $2$; helix di $\mathbb{R}^3$ tetap $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dimensi topologis bersifat intrinsik, tidak berubah oleh ruang pembenaman $\mathbb{R}^k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari batas atau peta relatif di dalam ruang $X$ itu sendiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2\subset\mathbb{R}^3$ tetap berdimensi $2$; helix di $\mathbb{R}^3$ tetap $1$. Latihan: $S^1\subset\mathbb{R}^{10}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Koreksi dimensi ambient.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengabaikan ketertutupan pada penjumlahan</em>, subbab ini membangun landasan langsung menuju <em>Lokal-Euklides vs global Euklides</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung jumlah koordinat ruang luar.</p>

  </details>

  <details>
  <summary><h3>E. Lokal-Euklides vs global Euklides</h3></summary>

  <p><strong>Catatan:</strong> Sifat lokal tidak menuntut homeomorfisma global dalam kerangka Kesalahan umum dimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami sifat lokal tidak menuntut homeomorfisma global.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$S^n$ kompak tidak mungkin homeomorfis dengan $\mathbb{R}^n$ tak kompak, namun tetap lokal-Euklides.</li><li>Pisahkan uji atlas lokal dari uji sifat global (kekompakan, $\pi_1$).</li><li>$S^1\not\cong\mathbb{R}$ namun keduanya lokal-Euklides $1$-dimensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S^n$ kompak tidak mungkin homeomorfis dengan $\mathbb{R}^n$ tak kompak, namun tetap lokal-Euklides.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan uji atlas lokal dari uji sifat global (kekompakan, $\pi_1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1\not\cong\mathbb{R}$ namun keduanya lokal-Euklides $1$-dimensi. Latihan: dua pembeda $S^2$ vs $\mathbb{R}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan lokal vs global.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi intrinsik vs ambient</em>, subbab ini membangun landasan langsung menuju <em>Ruang kompak {0} U {1/n}</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak $T^2$ karena berlubang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan dimensi nol dan satu</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan dimensi nol dan satu secara runtut melalui: Ruang kompak {0} U {1/n}, Garis Sorgenfrey R_l, Jaring padat (Q x I) U (I x Q), Kerangka graf roda W_n dan kubus Q_3, Dekomposisi I^1 dan S^1 menjadi dua ruang 0D, Garis paralel plus titik limit. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Ruang kompak {0} U {1/n}</h3></summary>

  <p><strong>Catatan:</strong> Basis clopen pada ruang dengan titik limit dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami basis clopen pada ruang dengan titik limit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$K=\{0\}\cup\{1/n:n\ge 1\}$ memiliki basis clopen $(-\alpha,\alpha)\cap K$ ($\alpha$ irasional).</li><li>Gunakan singleton untuk titik terisolasi dan ujung irasional di sekitar $0$.</li><li>$(-0{,}15,0{,}15)\cap K=\{0\}\cup\{1/n:n\ge 7\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$K=\{0\}\cup\{1/n:n\ge 1\}$ memiliki basis clopen $(-\alpha,\alpha)\cap K$ ($\alpha$ irasional).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan singleton untuk titik terisolasi dan ujung irasional di sekitar $0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(-0{,}15,0{,}15)\cap K=\{0\}\cup\{1/n:n\ge 7\}$. Latihan: kaitan dengan ordinal $\omega+1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan 0D tak diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Lokal-Euklides vs global Euklides</em>, subbab ini membangun landasan langsung menuju <em>Garis Sorgenfrey R_l</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik limit menaikkan dimensi.</p>

  </details>

  <details>
  <summary><h3>B. Garis Sorgenfrey R_l</h3></summary>

  <p><strong>Catatan:</strong> Bukti $\operatorname{ind}(\mathbb{R}_l)=0$ tanpa basis terhitung dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti $\operatorname{ind}(\mathbb{R}_l)=0$ tanpa basis terhitung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Interval $[a,b)$ terbuka sekaligus tertutup di $\mathbb{R}_l$.</li><li>Tunjukkan $\partial[a,b)=\emptyset$ dan catat ketiadaan basis terhitung.</li><li>$[0,1)$ clopen di $\mathbb{R}_l$, berbeda dari $\mathbb{R}$ baku.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Interval $[a,b)$ terbuka sekaligus tertutup di $\mathbb{R}_l$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan $\partial[a,b)=\emptyset$ dan catat ketiadaan basis terhitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $[0,1)$ clopen di $\mathbb{R}_l$, berbeda dari $\mathbb{R}$ baku. Latihan: uji keterputusan total $\mathbb{R}_l$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perubahan topologi mengubah dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang kompak {0} U {1/n}</em>, subbab ini membangun landasan langsung menuju <em>Jaring padat (Q x I) U (I x Q)</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi hanya bergantung himpunan titik.</p>

  </details>

  <details>
  <summary><h3>C. Jaring padat (Q x I) U (I x Q)</h3></summary>

  <p><strong>Catatan:</strong> Teorema penjumlahan pada gabungan terhitung garis dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami teorema penjumlahan pada gabungan terhitung garis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$X=\bigcup_{q\in\mathbb{Q}\cap[0,1]}((\{q\}\times I)\cup(I\times\{q\}))$.</li><li>Tunjukkan tiap potongan tertutup berdimensi $1$ lalu pakai teorema penjumlahan.</li><li>Rapat di $I^2$ tetapi tepat berdimensi $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$X=\bigcup_{q\in\mathbb{Q}\cap[0,1]}((\{q\}\times I)\cup(I\times\{q\}))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan tiap potongan tertutup berdimensi $1$ lalu pakai teorema penjumlahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rapat di $I^2$ tetapi tepat berdimensi $1$. Latihan: dimensi $I^2\setminus X$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penjumlahan terhitung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Garis Sorgenfrey R_l</em>, subbab ini membangun landasan langsung menuju <em>Kerangka graf roda W_n dan kubus Q_3</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menebak $\dim(X)=2$ karena rapat.</p>

  </details>

  <details>
  <summary><h3>D. Kerangka graf roda W_n dan kubus Q_3</h3></summary>

  <p><strong>Catatan:</strong> Dimensi 1-skeleton polihedron dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dimensi 1-skeleton polihedron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Batas $B(v,\varepsilon)$ di simpul derajat $d$ berupa $d$ titik diskrit.</li><li>Pilih $\varepsilon$ lebih kecil dari setengah panjang rusuk terpendek.</li><li>Tiap simpul $Q_3$ berderajat $3$ ($\dim=1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas $B(v,\varepsilon)$ di simpul derajat $d$ berupa $d$ titik diskrit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $\varepsilon$ lebih kecil dari setengah panjang rusuk terpendek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiap simpul $Q_3$ berderajat $3$ ($\dim=1$). Latihan: kerangka oktahedron derajat $4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan 1-skeleton.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Jaring padat (Q x I) U (I x Q)</em>, subbab ini membangun landasan langsung menuju <em>Dekomposisi I^1 dan S^1 menjadi dua ruang 0D</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur rusuk, permukaan, dan isi.</p>

  </details>

  <details>
  <summary><h3>E. Dekomposisi I^1 dan S^1 menjadi dua ruang 0D</h3></summary>

  <p><strong>Catatan:</strong> Praktik kebalikan pertidaksamaan Urysohn dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami praktik kebalikan pertidaksamaan Urysohn.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Partisi $S^1$ menjadi sudut rasional dan irasional terhadap $2\pi$.</li><li>Uji tiga syarat: lepas, gabungan penuh, dan masing-masing $\dim=0$.</li><li>$A=\{e^{2\pi iq}:q\in\mathbb{Q}\}$ terhitung ($\dim=0$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partisi $S^1$ menjadi sudut rasional dan irasional terhadap $2\pi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tiga syarat: lepas, gabungan penuh, dan masing-masing $\dim=0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A=\{e^{2\pi iq}:q\in\mathbb{Q}\}$ terhitung ($\dim=0$). Latihan: pecah $I^2$ jadi $3$ ruang 0D.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dekomposisi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kerangka graf roda W_n dan kubus Q_3</em>, subbab ini membangun landasan langsung menuju <em>Garis paralel plus titik limit</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang terhubung tak terpecah jadi 0D.</p>

  </details>

  <details>
  <summary><h3>F. Garis paralel plus titik limit</h3></summary>

  <p><strong>Catatan:</strong> Status tertutup relatif di dalam ruang Y dalam kerangka Latihan dimensi nol dan satu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami status tertutup relatif di dalam ruang Y.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$Y=(\bigcup_{k=1}^\infty I\times\{1/k\})\cup\{(0,0)\}$: tiap potongan tertutup relatif di $Y$.</li><li>Terapkan teorema penjumlahan terhitung tertutup untuk $\dim(Y)=1$.</li><li>Tak tertutup di $\mathbb{R}^2$ namun tiap bagian tertutup di $Y$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Y=(\bigcup_{k=1}^\infty I\times\{1/k\})\cup\{(0,0)\}$: tiap potongan tertutup relatif di $Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema penjumlahan terhitung tertutup untuk $\dim(Y)=1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tak tertutup di $\mathbb{R}^2$ namun tiap bagian tertutup di $Y$. Latihan: ganti ruas dengan lingkaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan ketertutupan relatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dekomposisi I^1 dan S^1 menjadi dua ruang 0D</em>, subbab ini membangun landasan langsung menuju <em>Atlas stereografis S^1 dan transisi</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tiap $F_k$ wajib kompak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan lokal Euklides</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan lokal Euklides secara runtut melalui: Atlas stereografis S^1 dan transisi, Homeomorfisma R^2\{0} dan S^1 x R, Garis dengan dua titik asal, Kerucut satu sisi vs kerucut ganda, Peta lokal kuotien torus T^2. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Atlas stereografis S^1 dan transisi</h3></summary>

  <p><strong>Catatan:</strong> Perhitungan lengkap dua peta lingkaran dalam kerangka Latihan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami perhitungan lengkap dua peta lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\varphi_N(x,y)=x/(1-y)$ dan $\varphi_S(x,y)=x/(1+y)$.</li><li>Hitung invers $\varphi_N^{-1}(t)$ lalu evaluasi $\varphi_S\circ\varphi_N^{-1}(t)$.</li><li>Transisinya $t\mapsto 1/t$ pada $\mathbb{R}\setminus\{0\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\varphi_N(x,y)=x/(1-y)$ dan $\varphi_S(x,y)=x/(1+y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung invers $\varphi_N^{-1}(t)$ lalu evaluasi $\varphi_S\circ\varphi_N^{-1}(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisinya $t\mapsto 1/t$ pada $\mathbb{R}\setminus\{0\}$. Latihan: versi $S^2$ dengan inversi $v/\|v\|^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan atlas eksplisit.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Garis paralel plus titik limit</em>, subbab ini membangun landasan langsung menuju <em>Homeomorfisma R^2\{0} dan S^1 x R</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan $t=0$ dari domain transisi.</p>

  </details>

  <details>
  <summary><h3>B. Homeomorfisma R^2\{0} dan S^1 x R</h3></summary>

  <p><strong>Catatan:</strong> Koordinat Kartesius bebas lompatan sudut dalam kerangka Latihan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami koordinat Kartesius bebas lompatan sudut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$h(x,y)=(x/r, y/r, \ln r)$ dengan $r=\sqrt{x^2+y^2}$.</li><li>Tunjukkan $h$ dan $h^{-1}((u,v),z)=e^z(u,v)$ keduanya kontinu.</li><li>Lingkaran jari-jari $e^z$ dipetakan ke ketinggian $z$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$h(x,y)=(x/r, y/r, \ln r)$ dengan $r=\sqrt{x^2+y^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan $h$ dan $h^{-1}((u,v),z)=e^z(u,v)$ keduanya kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkaran jari-jari $e^z$ dipetakan ke ketinggian $z$. Latihan: generalisasi ke $\mathbb{R}^n\setminus\{0\}\cong S^{n-1}\times\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan homeomorfisma silinder.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Atlas stereografis S^1 dan transisi</em>, subbab ini membangun landasan langsung menuju <em>Garis dengan dua titik asal</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $\theta\in[0,2\pi)$ yang tak kontinu.</p>

  </details>

  <details>
  <summary><h3>C. Garis dengan dua titik asal</h3></summary>

  <p><strong>Catatan:</strong> Bukti formal gagal Hausdorff dalam kerangka Latihan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti formal gagal Hausdorff.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tiap lingkungan $U\ni 0_A$ dan $V\ni 0_B$ memuat $(-\varepsilon,\varepsilon)\setminus\{0\}$.</li><li>Pilih titik $x=\varepsilon/2$ untuk menunjukkan $U\cap V\neq\emptyset$.</li><li>Memiliki dua peta $\mathbb{R}$ namun bukan Hausdorff.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiap lingkungan $U\ni 0_A$ dan $V\ni 0_B$ memuat $(-\varepsilon,\varepsilon)\setminus\{0\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik $x=\varepsilon/2$ untuk menunjukkan $U\cap V\neq\emptyset$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memiliki dua peta $\mathbb{R}$ namun bukan Hausdorff. Latihan: cek peta lokal $0_A$ dan $0_B$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penyangkal Hausdorff.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homeomorfisma R^2\{0} dan S^1 x R</em>, subbab ini membangun landasan langsung menuju <em>Kerucut satu sisi vs kerucut ganda</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lokal-Euklides otomatis metrisabel.</p>

  </details>

  <details>
  <summary><h3>D. Kerucut satu sisi vs kerucut ganda</h3></summary>

  <p><strong>Catatan:</strong> Grafik kontinu vs singularitas sejati dalam kerangka Latihan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami grafik kontinu vs singularitas sejati.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$z=\sqrt{x^2+y^2}$ adalah grafik kontinu atas $\mathbb{R}^2$; $z^2=x^2+y^2$ gagal cut-point.</li><li>Gunakan proyeksi vertikal untuk satu sisi dan penghapusan puncak untuk dua sisi.</li><li>Puncak $z=\sqrt{x^2+y^2}$ tetap lokal-Euklides $2$-dimensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$z=\sqrt{x^2+y^2}$ adalah grafik kontinu atas $\mathbb{R}^2$; $z^2=x^2+y^2$ gagal cut-point.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan proyeksi vertikal untuk satu sisi dan penghapusan puncak untuk dua sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: puncak $z=\sqrt{x^2+y^2}$ tetap lokal-Euklides $2$-dimensi. Latihan: uji $z=|x|+|y|$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan sudut tajam topologis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Garis dengan dua titik asal</em>, subbab ini membangun landasan langsung menuju <em>Peta lokal kuotien torus T^2</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak kerucut satu sisi karena runcing.</p>

  </details>

  <details>
  <summary><h3>E. Peta lokal kuotien torus T^2</h3></summary>

  <p><strong>Catatan:</strong> Pemeriksaan interior, tepi, dan empat sudut dalam kerangka Latihan lokal Euklides.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami pemeriksaan interior, tepi, dan empat sudut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada $[0,1]^2/\sim$, empat seperempat-cakram sudut menyatu menjadi satu cakram penuh.</li><li>Uji ketiga kelas titik melalui translasi lokal di $\mathbb{R}^2/\mathbb{Z}^2$.</li><li>Sudut $[(0,0)]$ berlingkungan $(-\varepsilon,\varepsilon)^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $[0,1]^2/\sim$, empat seperempat-cakram sudut menyatu menjadi satu cakram penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga kelas titik melalui translasi lokal di $\mathbb{R}^2/\mathbb{Z}^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sudut $[(0,0)]$ berlingkungan $(-\varepsilon,\varepsilon)^2$. Latihan: tiga kelas titik botol Klein.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan peta kuotien.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kerucut satu sisi vs kerucut ganda</em>, subbab ini membangun landasan langsung menuju <em>Dua titik tak terurut di S^1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kelas titik sudut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita mengenali ruang berdimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Soal cerita mengenali ruang berdimensi secara runtut melalui: Dua titik tak terurut di S^1, Lengan robot dua sendi planar, Jaringan pipa dan persimpangan, Orientasi satelit SO(3), Layar permainan melingkar. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Dua titik tak terurut di S^1</h3></summary>

  <p><strong>Catatan:</strong> Ruang konfigurasi pita Mobius buka dalam kerangka Soal cerita mengenali ruang berdimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ruang konfigurasi pita Mobius buka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$(S^1\times S^1\setminus\Delta)/\mathbb{Z}_2$ lokal-Euklides $2$-dimensi dan tak berorientasi.</li><li>Parametrisasi lewat titik tengah busur dan jarak $0<d<\pi$.</li><li>Dua satelit pada satu orbit lingkaran tanpa tabrakan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$(S^1\times S^1\setminus\Delta)/\mathbb{Z}_2$ lokal-Euklides $2$-dimensi dan tak berorientasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Parametrisasi lewat titik tengah busur dan jarak $0<d<\pi$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua satelit pada satu orbit lingkaran tanpa tabrakan. Latihan: $2$ titik berbeda di $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi ruang konfigurasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peta lokal kuotien torus T^2</em>, subbab ini membangun landasan langsung menuju <em>Lengan robot dua sendi planar</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kuotien $\mathbb{Z}_2$ mengubah dimensi.</p>

  </details>

  <details>
  <summary><h3>B. Lengan robot dua sendi planar</h3></summary>

  <p><strong>Catatan:</strong> Ruang konfigurasi sudut adalah torus T^2 dalam kerangka Soal cerita mengenali ruang berdimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami ruang konfigurasi sudut adalah torus T^2.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$(\theta_1,\theta_2)\in S^1\times S^1=T^2$ ($\dim=2$, kompak).</li><li>Pisahkan ruang konfigurasi sendi dari daerah jangkauan ujung lengan di $\mathbb{R}^2$.</li><li>$L_1=L_2=1$ punya ruang ujung cakram $D^2$ berjari-jari $2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$(\theta_1,\theta_2)\in S^1\times S^1=T^2$ ($\dim=2$, kompak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan ruang konfigurasi sendi dari daerah jangkauan ujung lengan di $\mathbb{R}^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L_1=L_2=1$ punya ruang ujung cakram $D^2$ berjari-jari $2$. Latihan: lengan $3$ sendi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan robotika.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dua titik tak terurut di S^1</em>, subbab ini membangun landasan langsung menuju <em>Jaringan pipa dan persimpangan</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan ruang sendi dan posisi ujung.</p>

  </details>

  <details>
  <summary><h3>C. Jaringan pipa dan persimpangan</h3></summary>

  <p><strong>Catatan:</strong> Model 1-dimensi vs gagal lokal-Euklides dalam kerangka Soal cerita mengenali ruang berdimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami model 1-dimensi vs gagal lokal-Euklides.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Simpul berderajat $\ge 3$ menghancurkan sifat lokal-Euklides jaringan.</li><li>Hitung derajat simpul untuk membedakan $S^1$ dari graf bercabang.</li><li>Jalan lingkar adalah $S^1$; pertigaan adalah huruf T.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpul berderajat $\ge 3$ menghancurkan sifat lokal-Euklides jaringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung derajat simpul untuk membedakan $S^1$ dari graf bercabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalan lingkar adalah $S^1$; pertigaan adalah huruf T. Latihan: analisis jaringan huruf P.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi jaringan fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Lengan robot dua sendi planar</em>, subbab ini membangun landasan langsung menuju <em>Orientasi satelit SO(3)</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jalan lingkar bukan 1-manifold.</p>

  </details>

  <details>
  <summary><h3>D. Orientasi satelit SO(3)</h3></summary>

  <p><strong>Catatan:</strong> Identifikasi SO(3) dengan RP^3 (3-manifold) dalam kerangka Soal cerita mengenali ruang berdimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami identifikasi SO(3) dengan RP^3 (3-manifold).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sumbu $S^2$ dan sudut $[0,\pi]$ dengan identifikasi antipodal di $\pi$ memberi $\mathbb{R}P^3$.</li><li>Kaitkan gimbal lock sudut Euler dengan kebutuhan atlas lebih dari satu peta.</li><li>$\mathrm{SO}(3)$ berdimensi $3$, bukan $9$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu $S^2$ dan sudut $[0,\pi]$ dengan identifikasi antipodal di $\pi$ memberi $\mathbb{R}P^3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaitkan <em>gimbal lock</em> sudut Euler dengan kebutuhan atlas lebih dari satu peta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathrm{SO}(3)$ berdimensi $3$, bukan $9$. Latihan: dimensi posisi plus orientasi benda kaku ($\mathbb{R}^3\times\mathrm{SO}(3)$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi kedirgantaraan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Jaringan pipa dan persimpangan</em>, subbab ini membangun landasan langsung menuju <em>Layar permainan melingkar</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi $\mathrm{SO}(3)$ adalah $9$.</p>

  </details>

  <details>
  <summary><h3>E. Layar permainan melingkar</h3></summary>

  <p><strong>Catatan:</strong> Visualisasi torus datar T^2 dalam kerangka Soal cerita mengenali ruang berdimensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami visualisasi torus datar T^2.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menyambung tepi kanan-kiri dan atas-bawah membentuk kuotien $[0,1]^2/\sim=T^2$.</li><li>Uji jarak lokal lintas tepi: $(0{,}99,0{,}5)$ dekat dengan $(0{,}01,0{,}5)$.</li><li>Seluruh sudut layar bersifat halus seperti interior.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyambung tepi kanan-kiri dan atas-bawah membentuk kuotien $[0,1]^2/\sim=T^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji jarak lokal lintas tepi: $(0{,}99,0{,}5)$ dekat dengan $(0{,}01,0{,}5)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh sudut layar bersifat halus seperti interior. Latihan: sambungan terbalik (botol Klein).</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi kuotien sehari-hari.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Orientasi satelit SO(3)</em>, subbab ini membangun landasan langsung menuju <em>Derajat kebebasan parameter lokal</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut layar titik singular.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir dimensi lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menaksir dimensi lokal secara runtut melalui: Derajat kebebasan parameter lokal, Uji pemisah minimal Poincare, Orde liputan bercak kecil, Dimensi lokal titik-demi-titik, Taksiran cepat grup matriks. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Derajat kebebasan parameter lokal</h3></summary>

  <p><strong>Catatan:</strong> Heuristik n ≈ k - r dalam kerangka Menaksir dimensi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami heuristik n ≈ k - r.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kurangkan jumlah kendala independen $r$ dari jumlah koordinat ambient $k$.</li><li>Pastikan persamaan kendala bebas secara fungsional.</li><li>$S^2\subset\mathbb{R}^3$ punya $3-1=2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurangkan jumlah kendala independen $r$ dari jumlah koordinat ambient $k$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan persamaan kendala bebas secara fungsional.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2\subset\mathbb{R}^3$ punya $3-1=2$. Latihan: taksir dimensi $\mathrm{O}(3)$ ($9-6=3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik parameter bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Layar permainan melingkar</em>, subbab ini membangun landasan langsung menuju <em>Uji pemisah minimal Poincare</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memeriksa redundansi persamaan.</p>

  </details>

  <details>
  <summary><h3>B. Uji pemisah minimal Poincare</h3></summary>

  <p><strong>Catatan:</strong> Estimasi cepat dari objek pemisah dalam kerangka Menaksir dimensi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami estimasi cepat dari objek pemisah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kosong ($0$), titik ($1$), kurva ($2$), permukaan ($3$).</li><li>Bayangkan pemisah terkecil bagi bola kecil di sekitar $x$.</li><li>Tiang 1D gagal memisahkan kamar 3D; dinding 2D berhasil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kosong ($0$), titik ($1$), kurva ($2$), permukaan ($3$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bayangkan pemisah terkecil bagi bola kecil di sekitar $x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiang 1D gagal memisahkan kamar 3D; dinding 2D berhasil. Latihan: pemisah pada kerucut satu sisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi batas pemisah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Derajat kebebasan parameter lokal</em>, subbab ini membangun landasan langsung menuju <em>Orde liputan bercak kecil</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kurva tertutup memisahkan $\mathbb{R}^3$.</p>

  </details>

  <details>
  <summary><h3>C. Orde liputan bercak kecil</h3></summary>

  <p><strong>Catatan:</strong> Taksiran batas bawah via tumpang tindih dalam kerangka Menaksir dimensi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami taksiran batas bawah via tumpang tindih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jumlah maksimal bercak beririsan dikurangi $1$ memberi taksiran dimensi.</li><li>Gunakan susunan bata untuk meminimalkan pertemuan sudut.</li><li>$3$ koin menutup celah segitiga di meja 2D ($\dim\ge 2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah maksimal bercak beririsan dikurangi $1$ memberi taksiran dimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan susunan bata untuk meminimalkan pertemuan sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $3$ koin menutup celah segitiga di meja 2D ($\dim\ge 2$). Latihan: orde minimal huruf T.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi Lebesgue.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Uji pemisah minimal Poincare</em>, subbab ini membangun landasan langsung menuju <em>Dimensi lokal titik-demi-titik</em>. <em>Sumber:</em> Hurewicz, W., &amp; Wallman, H. (1948), <em>Dimension Theory</em>, Princeton University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi $1$ dari jumlah bercak.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi lokal titik-demi-titik</h3></summary>

  <p><strong>Catatan:</strong> $\dim_x(X)$ dan $\dim(X)=\sup_x\dim_x(X)$ dalam kerangka Menaksir dimensi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim_x(X)$ dan $\dim(X)=\sup_x\dim_x(X)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang heterogen seperti lollipop punya $\dim_x=1$ di antena dan $\dim_x=2$ di cakram.</li><li>Evaluasi $\dim_x$ pada tiap kelas titik lalu ambil supremum.</li><li>Dimensi global lollipop adalah $2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang heterogen seperti lollipop punya $\dim_x=1$ di antena dan $\dim_x=2$ di cakram.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $\dim_x$ pada tiap kelas titik lalu ambil supremum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dimensi global lollipop adalah $2$. Latihan: $\dim_x$ pada $\mathbb{Q}\sqcup S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Dimensi lokal vs global.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Orde liputan bercak kecil</em>, subbab ini membangun landasan langsung menuju <em>Taksiran cepat grup matriks</em>. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ruang heterogen tak berdimensi.</p>

  </details>

  <details>
  <summary><h3>E. Taksiran cepat grup matriks</h3></summary>

  <p><strong>Catatan:</strong> Rumus $\mathrm{GL}_n, \mathrm{SL}_n, \mathrm{SO}(n)$ dalam kerangka Menaksir dimensi lokal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami rumus $\mathrm{GL}_n, \mathrm{SL}_n, \mathrm{SO}(n)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\mathrm{GL}_n: n^2$; $\mathrm{SL}_n: n^2-1$; $\mathrm{O}(n), \mathrm{SO}(n): n(n-1)/2$.</li><li>Hitung dimensi matriks simetris/miring-simetris pada ruang singgung identitas.</li><li>$\mathrm{SO}(3)\to 3$, $\mathrm{SL}_3\to 8$, $\mathrm{GL}_3\to 9$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{GL}_n: n^2$; $\mathrm{SL}_n: n^2-1$; $\mathrm{O}(n), \mathrm{SO}(n): n(n-1)/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dimensi matriks simetris/miring-simetris pada ruang singgung identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathrm{SO}(3)\to 3$, $\mathrm{SL}_3\to 8$, $\mathrm{GL}_3\to 9$. Latihan: $\mathrm{SO}(4)$ dan $\mathrm{SL}_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran grup klasik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi lokal titik-demi-titik</em>, subbab ini membangun landasan langsung menuju <em>Dimensi n-manifold tepat n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah hitung syarat $A^TA=I$ sebagai $n^2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Dimensi dan manifold</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dimensi dan manifold secara runtut melalui: Dimensi n-manifold tepat n, Pembenaman Menger/Whitney ke R^{2n+1}, Produk dua manifold M^m x N^n, Dimensi batas manifold, Batas cakupan ke Buku 34 dan Geometri. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Dimensi n-manifold tepat n</h3></summary>

  <p><strong>Catatan:</strong> Bukti lewat basis terhitung bola tutup dalam kerangka Dimensi dan manifold.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bukti lewat basis terhitung bola tutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap $n$-manifold metrisabel separabel; liputan terhitung $\overline{B_k}\cong D^n$ memberi $\dim(M)=n$.</li><li>Gabungkan teorema penjumlahan terhitung tertutup dan monotonisitas satu peta.</li><li>Seluruh permukaan kompak bergenus $g$ berdimensi $2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap $n$-manifold metrisabel separabel; liputan terhitung $\overline{B_k}\cong D^n$ memberi $\dim(M)=n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan teorema penjumlahan terhitung tertutup dan monotonisitas satu peta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh permukaan kompak bergenus $g$ berdimensi $2$. Latihan: bukti batas bawah $\dim(M)\ge n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan ke Buku 34.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Taksiran cepat grup matriks</em>, subbab ini membangun landasan langsung menuju <em>Pembenaman Menger/Whitney ke R^{2n+1}</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat basis terhitung.</p>

  </details>

  <details>
  <summary><h3>B. Pembenaman Menger/Whitney ke R^{2n+1}</h3></summary>

  <p><strong>Catatan:</strong> Hasil Munkres §50 untuk manifold tertutup dalam kerangka Dimensi dan manifold.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami hasil Munkres §50 untuk manifold tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap $n$-manifold terbenam sebagai subruang tertutup dari $\mathbb{R}^{2n+1}$.</li><li>Verifikasi lokal kompak, Hausdorff, basis terhitung, dan dimensi $\le n$.</li><li>Semua 2-manifold terbenam tertutup di $\mathbb{R}^5$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap $n$-manifold terbenam sebagai subruang tertutup dari $\mathbb{R}^{2n+1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi lokal kompak, Hausdorff, basis terhitung, dan dimensi $\le n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua 2-manifold terbenam tertutup di $\mathbb{R}^5$. Latihan: batas Menger untuk 3-manifold.</p>

  <h4>Batas Cakupan</h4>
  <p>Akibat pembenaman manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi n-manifold tepat n</em>, subbab ini membangun landasan langsung menuju <em>Produk dua manifold M^m x N^n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $2n+1$ selalu minimal.</p>

  </details>

  <details>
  <summary><h3>C. Produk dua manifold M^m x N^n</h3></summary>

  <p><strong>Catatan:</strong> Bebas anomali Pontryagin dalam kerangka Dimensi dan manifold.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bebas anomali Pontryagin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Produk peta $\varphi\times\psi$ memberi $(m+n)$-manifold langsung tanpa penurunan dimensi.</li><li>Kalikan seluruh peta dari atlas $M$ dan atlas $N$.</li><li>$S^2\times S^1$ adalah 3-manifold.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk peta $\varphi\times\psi$ memberi $(m+n)$-manifold langsung tanpa penurunan dimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh peta dari atlas $M$ dan atlas $N$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2\times S^1$ adalah 3-manifold. Latihan: batas dari $[0,1]\times S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kestabilan produk manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pembenaman Menger/Whitney ke R^{2n+1}</em>, subbab ini membangun landasan langsung menuju <em>Dimensi batas manifold</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan anomali Pontryagin ke manifold.</p>

  </details>

  <details>
  <summary><h3>D. Dimensi batas manifold</h3></summary>

  <p><strong>Catatan:</strong> $\dim(\partial M)=n-1$ untuk $\partial M\neq\emptyset$ dalam kerangka Dimensi dan manifold.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami $\dim(\partial M)=n-1$ untuk $\partial M\neq\emptyset$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Batas $n$-manifold berbatas selalu $(n-1)$-manifold tanpa batas.</li><li>Cek citra peta di $\{x_n=0\}\subset\mathbb{H}^n$.</li><li>$\partial D^3=S^2$ ($\dim=2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas $n$-manifold berbatas selalu $(n-1)$-manifold tanpa batas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek citra peta di $\{x_n=0\}\subset\mathbb{H}^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\partial D^3=S^2$ ($\dim=2$). Latihan: batas dari $D^2\times S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur dimensi batas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Produk dua manifold M^m x N^n</em>, subbab ini membangun landasan langsung menuju <em>Batas cakupan ke Buku 34 dan Geometri</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\dim(\partial D^2)=2$.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan ke Buku 34 dan Geometri</h3></summary>

  <p><strong>Catatan:</strong> Peran Buku 23 dalam peta cabang Topologi dalam kerangka Dimensi dan manifold.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami peran Buku 23 dalam peta cabang Topologi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Klasifikasi manifold dan atlas halus ada di Buku 34–38; kelengkungan Riemann di Geometri.</li><li>Selesaikan soal Buku 23 dengan topologi titik-himpunan dan Brouwer saja.</li><li>$S^2\not\cong S^3$ cukup via $\dim=2\neq 3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi manifold dan atlas halus ada di Buku 34–38; kelengkungan Riemann di Geometri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal Buku 23 dengan topologi titik-himpunan dan Brouwer saja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2\not\cong S^3$ cukup via $\dim=2\neq 3$. Latihan: bedakan $T^2$ vs $S^1\times S^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penegasan batas antar-buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dimensi batas manifold</em>, subbab ini membangun landasan langsung menuju <em>Baji S^1 v S^1 dan S^2 v S^1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Gauss-Bonnet untuk dimensi topologis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus dimensi pada ruang hasil kuotien</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus dimensi pada ruang hasil kuotien secara runtut melalui: Baji S^1 v S^1 dan S^2 v S^1, Menguncupkan batas D^n / S^{n-1} = S^n, Menguncupkan garis tak kompak di R^2, Identifikasi tepi poligon persegi, Kuotien aksi grup hingga C/Z_k, Protokol audit 5 langkah ruang kuotien. Seluruh definisi dan contoh merujuk literatur baku teori dimensi.</p>

  <details>
  <summary><h3>A. Baji S^1 v S^1 dan S^2 v S^1</h3></summary>

  <p><strong>Catatan:</strong> Dimensi bertahan, lokal-Euklides rusak dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami dimensi bertahan, lokal-Euklides rusak dengan argumentasi topologi titik-himpunan yang runtut dan bebas celah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\dim(X\vee Y)=\max(\dim X,\dim Y)$ namun gagal lokal-Euklides di titik rekat.</li><li>Lakukan uji penjumlahan tertutup lalu uji cut-point di titik rekat.</li><li>Batasan: Perekatan satu titik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dim(X\vee Y)=\max(\dim X,\dim Y)$ namun gagal lokal-Euklides di titik rekat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji penjumlahan tertutup lalu uji cut-point di titik rekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: angka 8 berdimensi $1$, gagal lokal-Euklides ($4$ ujung). Latihan: uji $S^2\vee S^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perekatan satu titik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Batas cakupan ke Buku 34 dan Geometri</em>, subbab ini membangun landasan langsung menuju <em>Menguncupkan batas D^n / S^{n-1} = S^n</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira baji manifold tetap manifold.</p>

  </details>

  <details>
  <summary><h3>B. Menguncupkan batas D^n / S^{n-1} = S^n</h3></summary>

  <p><strong>Catatan:</strong> Kuotien yang mempertahankan manifold dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kuotien yang mempertahankan manifold serta menghindari kesalahpahaman antara dimensi intrinsik dan ruang ambient.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menguncupkan $S^{n-1}$ ke satu titik menghasilkan $S^n$ yang kompak dan lokal-Euklides.</li><li>Gunakan peta kontinu bijektif dari kompak $D^n/S^{n-1}$ ke Hausdorff $S^n$.</li><li>Batasan: Kuotien ideal manifold.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menguncupkan $S^{n-1}$ ke satu titik menghasilkan $S^n$ yang kompak dan lokal-Euklides.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta kontinu bijektif dari kompak $D^n/S^{n-1}$ ke Hausdorff $S^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $D^2/S^1\cong S^2$ ($\dim=2$). Latihan: tentukan $D^3/S^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kuotien ideal manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Baji S^1 v S^1 dan S^2 v S^1</em>, subbab ini membangun landasan langsung menuju <em>Menguncupkan garis tak kompak di R^2</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua kuotien merusak lokal-Euklides.</p>

  </details>

  <details>
  <summary><h3>C. Menguncupkan garis tak kompak di R^2</h3></summary>

  <p><strong>Catatan:</strong> Kegagalan lokal kompak dan metrisasi dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami kegagalan lokal kompak dan metrisasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\mathbb{R}^2/(\mathbb{R}\times\{0\})$ gagal lokal kompak di titik rekat.</li><li>Cek apakah subruang yang dikuncupkan kompak sebelum mengklaim sifat manifold.</li><li>Batasan: Bahaya kuotien tak kompak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbb{R}^2/(\mathbb{R}\times\{0\})$ gagal lokal kompak di titik rekat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah subruang yang dikuncupkan kompak sebelum mengklaim sifat manifold.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lingkungan titik rekat memuat pita terbuka $|y|<\varepsilon/(1+x^2)$ yang tetap memanjang tak terbatas sepanjang sumbu-$x$, sehingga gagal memiliki basis lingkungan kompak terhitung. Latihan: bandingkan dengan $[0,1]\times\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahaya kuotien tak kompak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menguncupkan batas D^n / S^{n-1} = S^n</em>, subbab ini membangun landasan langsung menuju <em>Identifikasi tepi poligon persegi</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menguncupkan garis sama seperti titik.</p>

  </details>

  <details>
  <summary><h3>D. Identifikasi tepi poligon persegi</h3></summary>

  <p><strong>Catatan:</strong> Torus, Mobius, botol Klein, dan RP^2 dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami torus, Mobius, botol Klein, dan RP^2.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Semua kuotien persegi berdimensi $2$; pastikan jumlah sektor sudut penuh $2\pi$ (atau $\pi$).</li><li>Lacak siklus identitas titik sudut pada setiap pola perekatan tepi.</li><li>Batasan: Klasifikasi kuotien persegi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua kuotien persegi berdimensi $2$; pastikan jumlah sektor sudut penuh $2\pi$ (atau $\pi$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak siklus identitas titik sudut pada setiap pola perekatan tepi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiap kelas sudut $\mathbb{R}P^2$ dari persegi $[0,1]^2$ terdiri atas $2$ sudut $\pi/2$ (berjumlah $\pi$); dua tepi bebas dari gabungan dua seperempat-cakram saling direkatkan membentuk cakram penuh secara topologis (lokal-Euklides). Latihan: sektor sudut botol Klein.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi kuotien persegi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menguncupkan garis tak kompak di R^2</em>, subbab ini membangun landasan langsung menuju <em>Kuotien aksi grup hingga C/Z_k</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira balik orientasi mengubah dimensi.</p>

  </details>

  <details>
  <summary><h3>E. Kuotien aksi grup hingga C/Z_k</h3></summary>

  <p><strong>Catatan:</strong> Titik tetap yang tetap lokal-Euklides dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami titik tetap yang tetap lokal-Euklides dan memverifikasinya pada contoh ruang maupun contoh penyangkal klasik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>$\mathbb{C}/\mathbb{Z}_k\cong\mathbb{C}$ lewat peta $z\mapsto z^k$ meski $0$ titik tetap.</li><li>Bandingkan kerucut sudut $2\pi/k$ pada bidang datar vs cermin pada garis $\mathbb{R}$.</li><li>Batasan: Titik tetap aksi grup.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbb{C}/\mathbb{Z}_k\cong\mathbb{C}$ lewat peta $z\mapsto z^k$ meski $0$ titik tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kerucut sudut $2\pi/k$ pada bidang datar vs cermin pada garis $\mathbb{R}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2/\{\pm 1\}\cong\mathbb{R}^2$. Latihan: status $\mathbb{R}/\{\pm 1\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Titik tetap aksi grup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Identifikasi tepi poligon persegi</em>, subbab ini membangun landasan langsung menuju <em>Protokol audit 5 langkah ruang kuotien</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;50, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik tetap merusak lokal-Euklides.</p>

  </details>

  <details>
  <summary><h3>F. Protokol audit 5 langkah ruang kuotien</h3></summary>

  <p><strong>Catatan:</strong> Checklist final Buku 23 dalam kerangka Kajian kasus dimensi pada ruang hasil kuotien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami checklist final Buku 23.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Lima uji wajib: Hausdorff, lokal kompak, dimensi tiap bagian, cut-point, dan peta lokal.</li><li>Susun tabel kesimpulan kelima uji sebelum menyatakan manifold atau bukan.</li><li>Batasan: Sintesis penutup Buku 23.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima uji wajib: Hausdorff, lokal kompak, dimensi tiap bagian, cut-point, dan peta lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kesimpulan kelima uji sebelum menyatakan manifold atau bukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: protokol pada $D^2/S^1$ mengonfirmasi $S^2$ (2-manifold). Latihan: uji $S^2/(\text{ekuator})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum seluruh alur pembahasan setelah <em>Kuotien aksi grup hingga C/Z_k</em> sebagai jembatan ke buku berikutnya. <em>Sumber:</em> Engelking, R. (1978), <em>Dimension Theory</em>, North-Holland (<a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\dim(X/\sim)=\dim(X)$ selalu benar.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hurewicz, W., &amp; Wallman, H. (1948). <em>Dimension Theory</em>. Princeton University Press.</li>
  <li>Engelking, R. (1978). <em>Dimension Theory</em>. North-Holland. <a href="https://webhomes.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf">maths.ed.ac.uk</a>.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed., &sect;50). Prentice Hall.</li>
  <li>Hatcher, A. (2002). Algebraic Topology, Thm. 2B.3; Lee, J. M. (2011). Introduction to Topological Manifolds. <em>Invariance of domain</em> (Brouwer, 1912).</li>
  <li>Tao, T. (2011). <em>Brouwer&rsquo;s fixed point and invariance of domain theorems, and Hilbert&rsquo;s fifth problem</em>. <a href="https://terrytao.wordpress.com/2011/06/13/brouwers-fixed-point-and-invariance-of-domain-theorems-and-hilberts-fifth-problem/">terrytao.wordpress.com</a>.</li>
</ul>
