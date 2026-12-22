<h1>Homotopi, Tipe Homotopi, dan Deformasi-Retraksi</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> homotopi antar-pemetaan, kesetaraan tipe homotopi, retraksi-runtuh, dan sifat perpanjangan homotopi; homotopi ordo tinggi beserta koherensinya menjadi milik jenjang lanjut, dan teori grup dasar yang dipakai menjadi milik cabang Aljabar Buku 12–16.</p>

<details>
<summary><h2>Bab 1: Gagasan homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gagasan homotopi secara runtut melalui: Deformasi kontinu antar dua pemetaan, Homotopi garis lurus pada ruang konveks, Pemetaan nol-homotopik, Menangani kodomain berlubang, Tafsiran kurva sebagai irisan waktu. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Deformasi kontinu antar dua pemetaan</h3></summary>

  <p><strong>Catatan:</strong> Definisi homotopi H: X x I -> Y dalam kerangka Gagasan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Definisi homotopi H: X x I -> Y serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep deformasi kontinu antar dua pemetaan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan deformasi kontinu antar dua pemetaan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi homotopi bebas tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua peta kontinu $f,g:X\to Y$ homotopik ($f\simeq g$) bila ada peta kontinu $H:X\times[0,1]\to Y$ dengan $H(x,0)=f(x)$ dan $H(x,1)=g(x)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $H(x,t)$, cek tiga hal wajib: $H(x,0)=f(x)$, $H(x,1)=g(x)$, dan $H$ kontinu serentak terhadap $(x,t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $\mathbb{R}^n$, homotopi garis lurus $H(x,t)=(1-t)f(x)+tg(x)$ selalu menghubungkan dua peta mana pun. Latihan: uji $f(x)=x$ dan $g(x)=x^2$ di $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi homotopi bebas; homotopi relatif titik ujung di Bab 2.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan konseptual yang langsung dilanjutkan oleh pembahasan <em>Homotopi garis lurus pada ruang konveks</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kekontinuan tiap irisan $t$ tetap tanpa kekontinuan bersama.</p>

  </details>

  <details>
  <summary><h3>B. Homotopi garis lurus pada ruang konveks</h3></summary>

  <p><strong>Catatan:</strong> Konstruksi standar pada himpunan konveks dan bintang dalam kerangka Gagasan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Konstruksi standar pada himpunan konveks dan bintang lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep homotopi garis lurus pada ruang konveks beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan homotopi garis lurus pada ruang konveks dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks konstruksi utama di ruang konveks tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Y\subset\mathbb{R}^n$ konveks, maka $H(x,t)=(1-t)f(x)+tg(x)$ tetap berada di dalam $Y$ untuk seluruh $t\in[0,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan titik ujung $f(x),g(x)\in Y$ lalu cek keanggotaan kombinasi konveksnya di $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua dua peta ke cakram $D^n$ atau bola buka $B^n$ saling homotopik. Latihan: cek gagalnya homotopi garis lurus di $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi utama di ruang konveks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Deformasi kontinu antar dua pemetaan</em>, subbab ini membangun landasan langsung menuju <em>Pemetaan nol-homotopik</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai $(1-t)f+tg$ saat kodomain berlubang (mis. $\mathbb{R}^2\setminus\{0\}$).</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan nol-homotopik</h3></summary>

  <p><strong>Catatan:</strong> Peta yang homotopik dengan fungsi konstan dalam kerangka Gagasan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peta yang homotopik dengan fungsi konstan dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep pemetaan nol-homotopik beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan pemetaan nol-homotopik dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi nol-homotopik dasar tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta $f:X\to Y$ disebut nol-homotopik bila $f\simeq c_{y_0}$ untuk suatu fungsi konstan $c_{y_0}(x)=y_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun homotopi dari $f$ menuju satu titik tetap $y_0\in Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap peta $f:X\to\mathbb{R}^n$ nol-homotopik via $H(x,t)=(1-t)f(x)$. Latihan: buktikan $f:S^1\to S^1$ tak surjektif selalu nol-homotopik.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi nol-homotopik dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi garis lurus pada ruang konveks</em>, subbab ini membangun landasan langsung menuju <em>Menangani kodomain berlubang</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nol-homotopik berarti fungsi bernilai nol di semua titik.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kodomain berlubang</h3></summary>

  <p><strong>Catatan:</strong> Normalisasi radial di R^n\{0} dan S^{n-1} dalam kerangka Gagasan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Normalisasi radial di R^n\{0} dan S^{n-1} sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menangani kodomain berlubang beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menangani kodomain berlubang dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks konstruksi homotopi di bola objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(1-t)f(x)+tg(x)\neq 0$ untuk semua $(x,t)$, normalisasi $H(x,t)=\frac{(1-t)f(x)+tg(x)}{\|(1-t)f(x)+tg(x)\|}$ sah di $S^{n-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan tidak ada pasangan antipodal $g(x)=-f(x)$ agar penyebut tak pernah nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua peta ke $S^1$ yang tidak pernah antipodal selalu homotopik. Latihan: uji $f(z)=z$ vs $g(z)=iz$ pada $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi homotopi di bola $S^{n-1}$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pemetaan nol-homotopik</em>, subbab ini membangun landasan langsung menuju <em>Tafsiran kurva sebagai irisan waktu</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek penyebut $\|v\|
eq 0$ saat menormalisasi.</p>

  </details>

  <details>
  <summary><h3>E. Tafsiran kurva sebagai irisan waktu</h3></summary>

  <p><strong>Catatan:</strong> Melihat H(x,t) sebagai keluarga kontinu peta f_t dalam kerangka Gagasan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat H(x,t) sebagai keluarga kontinu peta f_t dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tafsiran kurva sebagai irisan waktu beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tafsiran kurva sebagai irisan waktu dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks intuisi keluarga satu-parameter tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $f_t(x)=H(x,t)$ memandang homotopi sebagai lintasan di ruang peta $Y^X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan foto-foto $f_0, f_{0.5}, f_1$ untuk memvisualisasikan deformasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusutkan lingkaran $f_t(\theta)=(1-t)(\cos\theta,\sin\theta)$ ke pusat $(0,0)$ di $\mathbb{R}^2$. Latihan: visualisasi $f_t(x)=e^{it}x$ di $\mathbb{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi keluarga satu-parameter.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menangani kodomain berlubang</em>, subbab ini membangun landasan langsung menuju <em>Definisi homotopi rel A</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira titik $x$ diam saat $t$ bergerak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Homotopi relatif titik ujung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Homotopi relatif titik ujung secara runtut melalui: Definisi homotopi rel A, Homotopi lintasan di Y, Menempel dua homotopi dengan lema tempel, Peran titik dasar x_0 pada ruang berpangkalan, Mengubah peta bebas menjadi relatif lewat jalan kecil. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi homotopi rel A</h3></summary>

  <p><strong>Catatan:</strong> Mempertahankan nilai peta pada subruang A dalam kerangka Homotopi relatif titik ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempertahankan nilai peta pada subruang A serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi homotopi rel a beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi homotopi rel a dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks konsep homotopi relatif umum tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H:X\times I\to Y$ adalah homotopi rel $A$ ($f\simeq g\text{ rel }A$) bila $H(a,t)=f(a)$ untuk semua $a\in A$ dan $t\in I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan syarat verifikasi $H(a,t)=f(a)$ sepanjang seluruh $t\in[0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: deformasi $D^n$ ke pusat rel $\{0\}$ menahan titik asal tetap di $0$. Latihan: uji apakah $H(x,t)=x+t$ homotopi rel $\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep homotopi relatif umum.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tafsiran kurva sebagai irisan waktu</em>, subbab ini membangun landasan langsung menuju <em>Homotopi lintasan di Y</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $H(a,0)=H(a,1)$ tanpa $H(a,t)$ di tengah.</p>

  </details>

  <details>
  <summary><h3>B. Homotopi lintasan di Y</h3></summary>

  <p><strong>Catatan:</strong> Kasus khusus X=[0,1] dan A={0,1} dalam kerangka Homotopi relatif titik ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kasus khusus X=[0,1] dan A={0,1} serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep homotopi lintasan di y beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan homotopi lintasan di y dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks landasan langsung grup fundamental tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lintasan $\alpha,\beta:I\to Y$ bertitik ujung sama homotopik rel $\{0,1\}$ bila ada $H:I\times I\to Y$ menahan $H(0,t)=\alpha(0)$ dan $H(1,t)=\alpha(1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan keempat sisi persegi parameter $I\times I$ konsisten nilainya di sudut-sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua busur berbeda di $\mathbb{R}^2$ dengan ujung $(0,0)$ dan $(1,0)$ homotopik via garis lurus. Latihan: cek sudut $I\times I$.</p>

  <h4>Batas Cakupan</h4>
  <p>Landasan langsung grup fundamental.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi homotopi rel A</em>, subbab ini membangun landasan langsung menuju <em>Menempel dua homotopi dengan lema tempel</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai homotopi bebas pada lintasan sehingga ujung ikut bergeser.</p>

  </details>

  <details>
  <summary><h3>C. Menempel dua homotopi dengan lema tempel</h3></summary>

  <p><strong>Catatan:</strong> Paste lemma untuk homotopi bersambung dalam kerangka Homotopi relatif titik ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Paste lemma untuk homotopi bersambung lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menempel dua homotopi dengan lema tempel beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menempel dua homotopi dengan lema tempel dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks alat penyambung homotopi terpenting tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $F(x,1)=G(x,0)$, maka $H(x,t)=F(x,2t)$ ($t\le 1/2$) dan $G(x,2t-1)$ ($t\ge 1/2$) kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dua domain tutup $X\times[0,1/2]$ dan $X\times[1/2,1]$ cocok di $t=1/2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggabungkan penyusutan ke tepi lalu sepanjang tepi ke sudut. Latihan: gabungkan $3$ homotopi berurutan.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat penyambung homotopi terpenting.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi lintasan di Y</em>, subbab ini membangun landasan langsung menuju <em>Peran titik dasar x_0 pada ruang berpangkalan</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek kecocokan nilai pada sambungan $t=1/2$.</p>

  </details>

  <details>
  <summary><h3>D. Peran titik dasar x_0 pada ruang berpangkalan</h3></summary>

  <p><strong>Catatan:</strong> Homotopi bertitik dasar (based homotopy) dalam kerangka Homotopi relatif titik ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Homotopi bertitik dasar (based homotopy) dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep peran titik dasar x_0 pada ruang berpangkalan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan peran titik dasar x_0 pada ruang berpangkalan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks persiapan grup fundamental objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada $(X,x_0)\to(Y,y_0)$, homotopi bertitik dasar adalah homotopi rel $\{x_0\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat selalu titik dasar agar komposisi loop menjadi terdefinisi baik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua loop di $S^1$ berbasis $(1,0)$ tak dapat diputar titik pangkalnya pada homotopi rel $\{(1,0)\}$. Latihan: bandingkan homotopi bebas vs bertitik dasar pada loop konstan.</p>

  <h4>Batas Cakupan</h4>
  <p>Persiapan grup fundamental $\pi_1(X,x_0)$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menempel dua homotopi dengan lema tempel</em>, subbab ini membangun landasan langsung menuju <em>Mengubah peta bebas menjadi relatif lewat jalan kecil</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur kelas homotopi bebas dan kelas bertitik dasar.</p>

  </details>

  <details>
  <summary><h3>E. Mengubah peta bebas menjadi relatif lewat jalan kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjaga lintasan tidak melompati lubang dalam kerangka Homotopi relatif titik ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga lintasan tidak melompati lubang sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengubah peta bebas menjadi relatif lewat jalan kecil beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengubah peta bebas menjadi relatif lewat jalan kecil dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks intuisi halangan topologis homotopi lintasan tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat kodomain berlubang seperti $\mathbb{R}^2\setminus\{0\}$, homotopi dua lintasan se-ujung perlu diuji dengan sudut angkat (winding).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan persegi $I\times I$ dan periksa citranya menghindari titik lubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setengah lingkaran atas dan bawah di $\mathbb{R}^2\setminus\{0\}$ tidak homotopik rel ujung. Latihan: bandingkan dengan $\mathbb{R}^3\setminus\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi halangan topologis homotopi lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peran titik dasar x_0 pada ruang berpangkalan</em>, subbab ini membangun landasan langsung menuju <em>Refleksivitas, simetri, dan transitivitas</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua dua lintasan se-ujung selalu homotopik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat homotopi sebagai kesetaraan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sifat homotopi sebagai kesetaraan secara runtut melalui: Refleksivitas, simetri, dan transitivitas, Himpunan kelas homotopi [X, Y], Kompatibilitas terhadap komposisi fungsi, Sifat terhadap peta produk (f1, f2), Kategori homotopi hTop. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Refleksivitas, simetri, dan transitivitas</h3></summary>

  <p><strong>Catatan:</strong> Bukti relasi homotopi adalah relasi ekuivalensi dalam kerangka Sifat homotopi sebagai kesetaraan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bukti relasi homotopi adalah relasi ekuivalensi dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep refleksivitas, simetri, dan transitivitas beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan refleksivitas, simetri, dan transitivitas dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks sifat aljabar relasi objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Refleksif: $H(x,t)=f(x)$. Simetris: $\overline{H}(x,t)=H(x,1-t)$. Transitif: tempelkan $H_1$ dan $H_2$ di $t=1/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ketiga rumus eksplisit dan cek kekontinuan masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebalikan penyusutan $(1-t)x$ adalah pengembangan $tx$. Latihan: buktikan relasi homotopi rel $A$ juga ekuivalensi.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat aljabar relasi $\simeq$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengubah peta bebas menjadi relatif lewat jalan kecil</em>, subbab ini membangun landasan langsung menuju <em>Himpunan kelas homotopi [X, Y]</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan invers waktu sebagai $-H(x,t)$ alih-alih $H(x,1-t)$.</p>

  </details>

  <details>
  <summary><h3>B. Himpunan kelas homotopi [X, Y]</h3></summary>

  <p><strong>Catatan:</strong> Pengelompokan pemetaan berdasarkan kelas ekuivalensi dalam kerangka Sifat homotopi sebagai kesetaraan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pengelompokan pemetaan berdasarkan kelas ekuivalensi serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep himpunan kelas homotopi [x, y] beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan himpunan kelas homotopi [x, y] dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks notasi kategori homotopi htop tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$[X,Y]$ menyatakan himpunan seluruh kelas homotopi $[f]$ dari peta kontinu $X\to Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan wakil paling sederhana dari tiap kelas (mis. peta konstan atau identitas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk setiap $X$, $[X,\mathbb{R}^n]$ hanya punya $1$ elemen (kelas konstan). Latihan: hitung $|[X,D^n]|$ untuk sembarang $X$.</p>

  <h4>Batas Cakupan</h4>
  <p>Notasi kategori homotopi hTop.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Refleksivitas, simetri, dan transitivitas</em>, subbab ini membangun landasan langsung menuju <em>Kompatibilitas terhadap komposisi fungsi</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $[X,Y]$ adalah ruang fungsi bertopologi.</p>

  </details>

  <details>
  <summary><h3>C. Kompatibilitas terhadap komposisi fungsi</h3></summary>

  <p><strong>Catatan:</strong> $f\simeq f', g\simeq g' \implies g\circ f \simeq g'\circ f'$ dalam kerangka Sifat homotopi sebagai kesetaraan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>$f\simeq f', g\simeq g' \implies g\circ f \simeq g'\circ f'$ serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep kompatibilitas terhadap komposisi fungsi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan kompatibilitas terhadap komposisi fungsi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks landasan kategori homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bangun $g\circ f \simeq g\circ f'$ via $g(H_1(x,t))$, lalu $g\circ f' \simeq g'\circ f'$ via $H_2(f'(x),t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan transitivitas untuk menggabungkan kedua homotopi antara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komposisi sembarang peta dengan peta nol-homotopik tetap nol-homotopik. Latihan: buktikan $H(x,t)=H_2(H_1(x,t),t)$ juga sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Landasan kategori homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Himpunan kelas homotopi [X, Y]</em>, subbab ini membangun landasan langsung menuju <em>Sifat terhadap peta produk (f1, f2)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan komposisi hanya pada salah satu sisi.</p>

  </details>

  <details>
  <summary><h3>D. Sifat terhadap peta produk (f1, f2)</h3></summary>

  <p><strong>Catatan:</strong> Dua komponen homotopik memberi pasangan homotopik dalam kerangka Sifat homotopi sebagai kesetaraan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Dua komponen homotopik memberi pasangan homotopik lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep sifat terhadap peta produk (f1, f2) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan sifat terhadap peta produk (f1, f2) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks prinsip universal produk pada homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H(x,t)=(H_1(x,t), H_2(x,t))$ kontinu ke $Y_1\times Y_2$ tepat bila $H_1,H_2$ kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji homotopi pada tiap faktor proyeksi secara terpisah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua peta ke torus $T^2=S^1\times S^1$ homotopik tepat bila proyeksi ke masing-masing $S^1$ homotopik. Latihan: versi produk $n$ faktor.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip universal produk pada homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kompatibilitas terhadap komposisi fungsi</em>, subbab ini membangun landasan langsung menuju <em>Kategori homotopi hTop</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa titik awal/akhir cocok di kedua faktor sekaligus.</p>

  </details>

  <details>
  <summary><h3>E. Kategori homotopi hTop</h3></summary>

  <p><strong>Catatan:</strong> Objek ruang topologi, morfisma kelas [f] dalam kerangka Sifat homotopi sebagai kesetaraan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Objek ruang topologi, morfisma kelas [f] dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep kategori homotopi htop beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan kategori homotopi htop dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks perspektif kategoris ringkas (may, 1999) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam $\mathbf{hTop}$, isomorfisma tepat adalah kesetaraan tipe homotopi (Bab 4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek aksioma identitas $[\mathrm{id}_X]$ dan asosiatif $[h]([g][f])=([h][g])[f]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbf{hTop}$ menyatukan $\mathbb{R}^n$ dan $\{0\}$ menjadi objek isomorfik. Latihan: cek sifat nol dari objek satu titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif kategoris ringkas (May, 1999).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat terhadap peta produk (f1, f2)</em>, subbab ini membangun landasan langsung menuju <em>Definisi f: X -> Y dan invers homotopi g: Y -> X</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira isomorfisma di $\mathbf{hTop}$ sama dengan homeomorfisma.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kesetaraan tipe homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesetaraan tipe homotopi secara runtut melalui: Definisi f: X -> Y dan invers homotopi g: Y -> X, Mengapa homeomorfisma lebih kuat dari tipe homotopi, Tipe homotopi sebagai relasi ekuivalensi, Invers kiri dan invers kanan terpisah, Pelestarian tipe homotopi terhadap produk. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi f: X -> Y dan invers homotopi g: Y -> X</h3></summary>

  <p><strong>Catatan:</strong> Syarat g o f ~ id_X dan f o g ~ id_Y dalam kerangka Kesetaraan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Syarat g o f ~ id_X dan f o g ~ id_Y sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi f: x -> y dan invers homotopi g: y -> x beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi f: x -> y dan invers homotopi g: y -> x dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi kesetaraan tipe homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$X\simeq Y$ bila ada peta kontinu $f:X\to Y$ dan $g:Y\to X$ sehingga $g\circ f\simeq\mathrm{id}_X$ dan $f\circ g\simeq\mathrm{id}_Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis keempat elemen wajib: $f$, $g$, homotopi $g\circ f\simeq\mathrm{id}_X$, dan homotopi $f\circ g\simeq\mathrm{id}_Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^n\simeq\{0\}$ lewat $f(x)=0$, $g(0)=0$, dan $H(x,t)=(1-t)x$. Latihan: cek $f(x)=x/\|x\|$ antara $\mathbb{R}^2\setminus\{0\}$ dan $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi kesetaraan tipe homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kategori homotopi hTop</em>, subbab ini membangun landasan langsung menuju <em>Mengapa homeomorfisma lebih kuat dari tipe homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa salah satu dari $g\circ f$ atau $f\circ g$.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa homeomorfisma lebih kuat dari tipe homotopi</h3></summary>

  <p><strong>Catatan:</strong> Setiap homeomorfisma adalah kesetaraan homotopi dalam kerangka Kesetaraan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setiap homeomorfisma adalah kesetaraan homotopi dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengapa homeomorfisma lebih kuat dari tipe homotopi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengapa homeomorfisma lebih kuat dari tipe homotopi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks hierarki kekuatan kesetaraan ruang tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada homeomorfisma, $g\circ f = \mathrm{id}_X$ dan $f\circ g = \mathrm{id}_Y$ secara tepat (homotopi konstan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan contoh pembanding: $\mathbb{R}\simeq\{0\}$ tetapi $\mathbb{R}
ot\cong\{0\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita Möbius $\simeq S^1$ namun tak homeomorfis (satu berbatas, satu tanpa batas). Latihan: bandingkan $S^1\times[0,1]$ dan $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hierarki kekuatan kesetaraan ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi f: X -> Y dan invers homotopi g: Y -> X</em>, subbab ini membangun landasan langsung menuju <em>Tipe homotopi sebagai relasi ekuivalensi</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $X\simeq Y$ berarti $\dim(X)=\dim(Y)$ (salah!).</p>

  </details>

  <details>
  <summary><h3>C. Tipe homotopi sebagai relasi ekuivalensi</h3></summary>

  <p><strong>Catatan:</strong> Refleksif, simetris, transitif antar ruang dalam kerangka Kesetaraan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Refleksif, simetris, transitif antar ruang serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tipe homotopi sebagai relasi ekuivalensi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tipe homotopi sebagai relasi ekuivalensi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks sifat ekuivalensi antar ruang tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f:X\to Y$ (invers $f'$) dan $g:Y\to Z$ (invers $g'$), maka $f'\circ g'$ adalah invers homotopi bagi $g\circ f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan kompatibilitas komposisi Bab 3C pada $(f'g')(gf)=f'(g'g)f\simeq f'f\simeq\mathrm{id}_X$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder $\simeq S^1\simeq\mathbb{R}^2\setminus\{0\}$, jadi silinder $\simeq\mathbb{R}^2\setminus\{0\}$. Latihan: buktikan $f$ homotopik ke kesetaraan juga kesetaraan.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat ekuivalensi antar ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengapa homeomorfisma lebih kuat dari tipe homotopi</em>, subbab ini membangun landasan langsung menuju <em>Invers kiri dan invers kanan terpisah</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis invers komposisi dalam urutan salah $g'\circ f'$.</p>

  </details>

  <details>
  <summary><h3>D. Invers kiri dan invers kanan terpisah</h3></summary>

  <p><strong>Catatan:</strong> Cukup f o g ~ id_Y dan h o f ~ id_X dalam kerangka Kesetaraan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Cukup f o g ~ id_Y dan h o f ~ id_X serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep invers kiri dan invers kanan terpisah beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan invers kiri dan invers kanan terpisah dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks teorema hatcher soal 0.11 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f\circ g\simeq\mathrm{id}_Y$ dan $h\circ f\simeq\mathrm{id}_X$, maka $h\simeq h(fg)=(hf)g\simeq g$ sehingga keduanya menjadi invers dua sisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan asosiatifitas komposisi di $\mathbf{hTop}$ untuk menyamakan $h$ dan $g$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: trik standar saat konstruksi invers kiri dan kanan berbeda bentuknya. Latihan: perluas jika $fg$ dan $hf$ hanya kesetaraan homotopi.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Hatcher Soal 0.11.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tipe homotopi sebagai relasi ekuivalensi</em>, subbab ini membangun landasan langsung menuju <em>Pelestarian tipe homotopi terhadap produk</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $h$ dan $g$ harus identik titik-demi-titik.</p>

  </details>

  <details>
  <summary><h3>E. Pelestarian tipe homotopi terhadap produk</h3></summary>

  <p><strong>Catatan:</strong> $X\simeq X', Y\simeq Y' \implies X\times Y\simeq X'\times Y'$ dalam kerangka Kesetaraan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>$X\simeq X', Y\simeq Y' \implies X\times Y\simeq X'\times Y'$ lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep pelestarian tipe homotopi terhadap produk beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan pelestarian tipe homotopi terhadap produk dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks sifat produk tipe homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi $(f\times g)\circ(f'\times g')=(ff')\times(gg')\simeq\mathrm{id}_{X'}\times\mathrm{id}_{Y'}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun homotopi komponen demi komponen di masing-masing faktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $T^2\times\mathbb{R}\simeq T^2$ dan $\mathbb{R}^2\times S^1\simeq S^1$. Latihan: tipe homotopi $D^3\times S^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat produk tipe homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Invers kiri dan invers kanan terpisah</em>, subbab ini membangun landasan langsung menuju <em>Huruf-huruf alfabet sebagai tipe homotopi</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa produk tidak menghilangkan perbedaan orientabilitas bila salah satu bukan kontraksibel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh ruang bertipe sama</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Contoh ruang bertipe sama secara runtut melalui: Huruf-huruf alfabet sebagai tipe homotopi, Cakram berlubang dua dan angka delapan, Ruang R^n\{0} dan bola S^{n-1}, Torus berlubang satu dan baji dua lingkaran, Pita Mobius dan lingkaran inti S^1, Silinder pemetaan M_f dan kodomain Y. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Huruf-huruf alfabet sebagai tipe homotopi</h3></summary>

  <p><strong>Catatan:</strong> Klasifikasi huruf tebal sebagai graf tipis dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Klasifikasi huruf tebal sebagai graf tipis dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep huruf-huruf alfabet sebagai tipe homotopi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan huruf-huruf alfabet sebagai tipe homotopi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks intuisi visual hatcher bab 0 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Huruf tebal A, D, O, P, Q, R bertipe $S^1$; huruf B bertipe angka 8 ($S^1\vee S^1$); huruf C, E, F, I, T, X bertipe titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kempiskan ketebalan garis ke sumbu tengah lalu kerutkan semua cabang ujung bebas (<em>tree</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>P</code> $\simeq$ lingkaran $S^1$ (ekor dikempiskan ke simpul). Latihan: klasifikasikan huruf <code>H</code>, <code>K</code>, dan <code>8</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi visual Hatcher Bab 0.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pelestarian tipe homotopi terhadap produk</em>, subbab ini membangun landasan langsung menuju <em>Cakram berlubang dua dan angka delapan</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sudut tajam huruf <code>L</code> atau <code>V</code> berbeda tipe dari <code>I</code>.</p>

  </details>

  <details>
  <summary><h3>B. Cakram berlubang dua dan angka delapan</h3></summary>

  <p><strong>Catatan:</strong> D^2 \ {p, q} ~ S^1 v S^1 ~ huruf theta dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>D^2 \ {p, q} ~ S^1 v S^1 ~ huruf theta sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep cakram berlubang dua dan angka delapan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan cakram berlubang dua dan angka delapan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks contoh klasik kesetaraan tanpa deformasi-retraksi timbal balik tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakram dengan dua lubang, huruf angka $8$, dan huruf $\Theta$ ketiganya memiliki tipe homotopi yang sama persis!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kedua arah: $D^2\setminus\{p,q\}$ berdeformasi-retraksi ke angka $8$, dan huruf $\Theta$ menyusutkan satu busur tengah menjadi angka $8$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhatikan $\Theta$ punya $2$ simpul dan $3$ busur; menguncupkan satu busur memberi $1$ simpul dan $2$ loop ($S^1\vee S^1$). Latihan: tipe homotopi $S^2\setminus\{3\text{ titik}\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh klasik kesetaraan tanpa deformasi-retraksi timbal balik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Huruf-huruf alfabet sebagai tipe homotopi</em>, subbab ini membangun landasan langsung menuju <em>Ruang R^n\{0} dan bola S^{n-1}</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua ruang bertipe sama harus salah satunya subruang dari lainnya.</p>

  </details>

  <details>
  <summary><h3>C. Ruang R^n\{0} dan bola S^{n-1}</h3></summary>

  <p><strong>Catatan:</strong> Deformasi radial x -> x/||x|| dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Deformasi radial x -> x/||x|| dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep ruang r^n\{0} dan bola s^{n-1} beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan ruang r^n\{0} dan bola s^{n-1} dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks keluarga kesetaraan paling penting tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ selalu berada di $\mathbb{R}^n\setminus\{0\}$ karena faktor skala positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan vektor $x
eq 0$ menjamin $\|x\|>0$ sepanjang $t\in[0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus\{0\}\simeq S^1$ dan $\mathbb{R}^3\setminus\{0\}\simeq S^2$. Latihan: tipe homotopi $\mathbb{R}^3\setminus(\text{sumbu } z)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keluarga kesetaraan paling penting.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Cakram berlubang dua dan angka delapan</em>, subbab ini membangun landasan langsung menuju <em>Torus berlubang satu dan baji dua lingkaran</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menormalisasi dengan rumus tanpa memeriksa faktor $(1-t)+t/\|x\|>0$.</p>

  </details>

  <details>
  <summary><h3>D. Torus berlubang satu dan baji dua lingkaran</h3></summary>

  <p><strong>Catatan:</strong> T^2 \ {p} ~ S^1 v S^1 dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>T^2 \ {p} ~ S^1 v S^1 serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep torus berlubang satu dan baji dua lingkaran beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan torus berlubang satu dan baji dua lingkaran dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks contoh hatcher soal 0.1 / munkres §58 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buang satu titik di tengah persegi kuotien torus $[0,1]^2/\sim$, lalu dorong keluar secara radial menuju bingkai batasnya!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sisa bingkai batas setelah identifikasi tepi tepat berupa dua lingkaran bertumpu di satu titik ($S^1\vee S^1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi radial dari pusat $(1/2,1/2)$ kontinu ke tepi persegi. Latihan: tipe homotopi botol Klein dikurangi satu titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh Hatcher Soal 0.1 / Munkres §58.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang R^n\{0} dan bola S^{n-1}</em>, subbab ini membangun landasan langsung menuju <em>Pita Mobius dan lingkaran inti S^1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira torus utuh $T^2$ bertipe $S^1\vee S^1$ (salah, sel-2 belum dibuang!).</p>

  </details>

  <details>
  <summary><h3>E. Pita Mobius dan lingkaran inti S^1</h3></summary>

  <p><strong>Catatan:</strong> Tipe homotopi tak membedakan orientabilitas dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Tipe homotopi tak membedakan orientabilitas serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep pita mobius dan lingkaran inti s^1 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan pita mobius dan lingkaran inti s^1 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks bukti tajam keterbatasan tipe homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius $M$ menyusut ke lingkaran tengahnya $S^1$ lewat $H((x,s),t)=(x,(1-t)s)$ meski $M$ tak berorientasi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kompatibilitas identifikasi tepi: $(x,s)\sim(1-x,-s)$ konsisten karena $(1-t)(-s)=-(1-t)s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baik silinder $S^1\times[-1,1]$ maupun pita Möbius sama-sama bertipe $S^1$! Latihan: mengapa kedua ruang tidak homeomorfis.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti tajam keterbatasan tipe homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Torus berlubang satu dan baji dua lingkaran</em>, subbab ini membangun landasan langsung menuju <em>Silinder pemetaan M_f dan kodomain Y</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua ruang bertipe homotopi sama punya orientabilitas sama.</p>

  </details>

  <details>
  <summary><h3>F. Silinder pemetaan M_f dan kodomain Y</h3></summary>

  <p><strong>Catatan:</strong> Setiap peta kontinu f: X -> Y berubah menjadi inklusi dalam kerangka Contoh ruang bertipe sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setiap peta kontinu f: X -> Y berubah menjadi inklusi lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep silinder pemetaan m_f dan kodomain y beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan silinder pemetaan m_f dan kodomain y dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks konstruksi standar hatcher bab 0 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$M_f=((X\times I)\sqcup Y)/\sim$ dengan $(x,1)\sim f(x)$ selalu berdeformasi-retraksi ke $Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Geser tiap titik $(x,s)$ menuju $(x,1)=f(x)$ sepanjang ruas $I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $f:S^1\to S^1$, $M_f\simeq S^1$ tanpa bergantung derajat $f$. Latihan: tipe homotopi kerucut $CX=M_{X\to\{*\}}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi standar Hatcher Bab 0.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pita Mobius dan lingkaran inti S^1</em>, subbab ini membangun landasan langsung menuju <em>Definisi retraksi r: X -> A</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $M_f\simeq X$ (yang selalu benar hanyalah $M_f\simeq Y$!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Retraksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Retraksi secara runtut melalui: Definisi retraksi r: X -> A, Sifat aljabar: retrak memicu monomorfisma / epimorfisma, Retrak dari ruang Hausdorff selalu tertutup, Retrak mempertahankan keterhubungan dan kekompakan, Retrak dari ruang kontraksibel pasti kontraksibel. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi retraksi r: X -> A</h3></summary>

  <p><strong>Catatan:</strong> Syarat r o i = id_A (r^2 = r) dalam kerangka Retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Syarat r o i = id_A (r^2 = r) dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi retraksi r: x -> a beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi retraksi r: x -> a dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi retraksi murni (belum tentu deformasi-retraksi) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subruang $A\subset X$ adalah <em>retrak</em> bila ada peta kontinu $r:X\to A$ dengan $r(a)=a$ untuk setiap $a\in A$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dua syarat: $r$ kontinu dan $r|_A = \mathrm{id}_A$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap titik $x_0\in X$ adalah retrak lewat peta konstan $r(x)=x_0$. Latihan: cek $r(x,y)=x$ dari $\mathbb{R}^2$ ke sumbu-$x$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi retraksi murni (belum tentu deformasi-retraksi).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Silinder pemetaan M_f dan kodomain Y</em>, subbab ini membangun landasan langsung menuju <em>Sifat aljabar: retrak memicu monomorfisma / epimorfisma</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap retrak otomatis bertipe homotopi sama dengan $X$.</p>

  </details>

  <details>
  <summary><h3>B. Sifat aljabar: retrak memicu monomorfisma / epimorfisma</h3></summary>

  <p><strong>Catatan:</strong> Faktorisasi r o i = id_A pada invarian dalam kerangka Retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Faktorisasi r o i = id_A pada invarian sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep sifat aljabar: retrak memicu monomorfisma / epimorfisma beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan sifat aljabar: retrak memicu monomorfisma / epimorfisma dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks teorema penolak retraksi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $r\circ i=\mathrm{id}_A$, tiap funktor kovarian $F$ memenuhi $F(r)\circ F(i)=\mathrm{id}_{F(A)}$ sehingga $F(i)$ injektif dan $F(r)$ surjektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ini sebagai alat penolak retraksi bila $F(A)$ lebih besar dari $F(X)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1$ tidak bisa menjadi retrak dari $D^2$ karena $\pi_1(S^1)=\mathbb{Z}$ tak bisa masuk injektif ke $\pi_1(D^2)=0$. Latihan: perluas argumen ke $D^n\to S^{n-1}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema penolak retraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi retraksi r: X -> A</em>, subbab ini membangun landasan langsung menuju <em>Retrak dari ruang Hausdorff selalu tertutup</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $i\circ r = \mathrm{id}_X$ (itu hanya terjadi bila $A=X$!).</p>

  </details>

  <details>
  <summary><h3>C. Retrak dari ruang Hausdorff selalu tertutup</h3></summary>

  <p><strong>Catatan:</strong> Bukti via himpunan titik tetap dalam kerangka Retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bukti via himpunan titik tetap dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retrak dari ruang hausdorff selalu tertutup beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retrak dari ruang hausdorff selalu tertutup dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks syarat perlu topologis retrak tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ Hausdorff dan $r:X\to X$ retraksi ke $A$, maka $A=\{x\in X: r(x)=x\}$ adalah penyama dua peta kontinu sehingga tertutup!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ruang Hausdorff bahwa diagonal $\Delta\subset X\times X$ tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interval buka $(0,1)$ tidak mungkin menjadi retrak dari $\mathbb{R}$ karena tidak tertutup. Latihan: cek $(0,1]$ sebagai retrak dari $\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat perlu topologis retrak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat aljabar: retrak memicu monomorfisma / epimorfisma</em>, subbab ini membangun landasan langsung menuju <em>Retrak mempertahankan keterhubungan dan kekompakan</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba membuat retraksi kontinu dari $[0,1]$ ke $(0,1)$.</p>

  </details>

  <details>
  <summary><h3>D. Retrak mempertahankan keterhubungan dan kekompakan</h3></summary>

  <p><strong>Catatan:</strong> Citra kontinu dari ruang terhubung/kompak dalam kerangka Retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Citra kontinu dari ruang terhubung/kompak serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retrak mempertahankan keterhubungan dan kekompakan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retrak mempertahankan keterhubungan dan kekompakan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks sifat pewarisan retrak tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $r:X\twoheadrightarrow A$ kontinu surjektif, bila $X$ kompak/terhubung/terhubung lintasan, maka retraknya $A$ wajib ikut memilikinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji cepat: $S^0=\{-1,1\}$ tak mungkin retrak dari $[0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $D^2$ terhubung dan kompak sehingga setiap retraknya terhubung dan kompak. Latihan: apakah $\mathbb{R}$ retrak dari $S^1$?</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat pewarisan retrak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retrak dari ruang Hausdorff selalu tertutup</em>, subbab ini membangun landasan langsung menuju <em>Retrak dari ruang kontraksibel pasti kontraksibel</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan arah implikasi (retrak terhubung tidak menjamin $X$ terhubung!).</p>

  </details>

  <details>
  <summary><h3>E. Retrak dari ruang kontraksibel pasti kontraksibel</h3></summary>

  <p><strong>Catatan:</strong> Bukti satu baris memakai komposisi r o H dalam kerangka Retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bukti satu baris memakai komposisi r o H serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retrak dari ruang kontraksibel pasti kontraksibel beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retrak dari ruang kontraksibel pasti kontraksibel dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks teorema munkres §58 soal 9 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $H:X\times I\to X$ kontraksi ke $x_0\in A$, maka $K(a,t)=r(H(a,t))$ mengontraksikan $A$ ke $x_0$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan titik pusat kontraksi dipilih di dalam $A$ (bisa via lintasan di $X$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $D^2$ kontraksibel, $S^1$ yang tak kontraksibel mustahil retrak dari $D^2$. Latihan: buktikan retrak dari $\mathbb{R}^n$ selalu terhubung lintasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Munkres §58 Soal 9.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retrak mempertahankan keterhubungan dan kekompakan</em>, subbab ini membangun landasan langsung menuju <em>Deformasi retraksi lemah vs kuat</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengembalikan titik $H(a,t)$ ke dalam $A$ lewat $r$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Deformasi retraksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Deformasi retraksi secara runtut melalui: Deformasi retraksi lemah vs kuat, Setiap deformasi-retraksi menginduksi kesetaraan homotopi, Transitivitas deformasi-retraksi berurutan, Contoh klasik: C - {0}, annulus, dan silinder, Contoh ruang bertipe sama namun tanpa DR langsung. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Deformasi retraksi lemah vs kuat</h3></summary>

  <p><strong>Catatan:</strong> Syarat H(a,t)=a sepanjang waktu t dalam kerangka Deformasi retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Syarat H(a,t)=a sepanjang waktu t lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep deformasi retraksi lemah vs kuat beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan deformasi retraksi lemah vs kuat dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pembeda definisi hatcher & munkres tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deformasi-retraksi (kuat, standar Hatcher/Munkres) menuntut $H(x,0)=x$, $H(x,1)\in A$, dan $H(a,t)=a$ untuk semua $a\in A, t\in I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $H(a,t)=a$ hanya dituntut di $t=0$ dan $t=1$, ia disebut deformasi-retraksi lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $D^2$ ke $\{0\}$, $H(x,t)=(1-t)x$ menahan $0$ tetap diam (kuat). Latihan: bandingkan kedua definisi pada ruang sisir.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembeda definisi Hatcher & Munkres.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retrak dari ruang kontraksibel pasti kontraksibel</em>, subbab ini membangun landasan langsung menuju <em>Setiap deformasi-retraksi menginduksi kesetaraan homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap deformasi ke $A$ otomatis menahan titik $A$ diam.</p>

  </details>

  <details>
  <summary><h3>B. Setiap deformasi-retraksi menginduksi kesetaraan homotopi</h3></summary>

  <p><strong>Catatan:</strong> Bukti ri = id_A dan ir ~ id_X dalam kerangka Deformasi retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bukti ri = id_A dan ir ~ id_X dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep setiap deformasi-retraksi menginduksi kesetaraan homotopi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan setiap deformasi-retraksi menginduksi kesetaraan homotopi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks kaitan inti retraksi-runtuh ke tipe homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $r(x)=H(x,1)$ dan inklusi $i:A\hookrightarrow X$, berlaku $r\circ i=\mathrm{id}_A$ dan $i\circ r\simeq\mathrm{id}_X$ lewat $H$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kedua arah secara eksplisit agar kesetaraan $A\simeq X$ tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1\hookrightarrow S^1\times\mathbb{R}$ adalah kesetaraan homotopi lewat $H((z,s),t)=(z,(1-t)s)$. Latihan: buktikan untuk $B^2\times S^1$ ke $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kaitan inti retraksi-runtuh ke tipe homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Deformasi retraksi lemah vs kuat</em>, subbab ini membangun landasan langsung menuju <em>Transitivitas deformasi-retraksi berurutan</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kebalikannya juga benar (lihat Bab 5B: angka 8 dan $\Theta$).</p>

  </details>

  <details>
  <summary><h3>C. Transitivitas deformasi-retraksi berurutan</h3></summary>

  <p><strong>Catatan:</strong> Bila A DR dari B dan B DR dari X maka A DR dari X dalam kerangka Deformasi retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bila A DR dari B dan B DR dari X maka A DR dari X sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep transitivitas deformasi-retraksi berurutan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan transitivitas deformasi-retraksi berurutan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks komposisi deformasi bertahap tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Susun homotopi $H_1$ (dari $X$ ke $B$) diikuti $H_2$ (dari $B$ ke $A$); karena $H_2$ menahan $A$, hasil tempelnya menahan $A$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai lema tempel di $t=1/2$ dan pastikan $H_2(H_1(x,1),2t-1)$ kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^3\setminus\{0\}\to S^2$ dan $\mathbb{R}^3\setminus(\text{tiga sinar})\to S^2\setminus\{3\text{ titik}\}\to S^1\vee S^1$. Latihan: terapkan pada $\mathbb{R}^3\setminus(\text{sumbu } z)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Komposisi deformasi bertahap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Setiap deformasi-retraksi menginduksi kesetaraan homotopi</em>, subbab ini membangun landasan langsung menuju <em>Contoh klasik: C - {0}, annulus, dan silinder</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $H_2$ hanya terdefinisi pada $B$, jadi $H_1(x,1)$ harus di $B$.</p>

  </details>

  <details>
  <summary><h3>D. Contoh klasik: C - {0}, annulus, dan silinder</h3></summary>

  <p><strong>Catatan:</strong> Menyusutkan ketebalan menjadi inti lingkaran dalam kerangka Deformasi retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusutkan ketebalan menjadi inti lingkaran dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep contoh klasik: c - {0}, annulus, dan silinder beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan contoh klasik: c - {0}, annulus, dan silinder dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pola deformasi radial tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada annulus $\{1\le \|x\|\le 2\}$, $H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ berdeformasi-retraksi kuat ke $S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jari-jari $(1-t)r+t$ tetap berada di $[1,2]$ sepanjang $t\in[0,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $t=0.5$, jari-jari $1.5$ tetap di $[1,2]$ dan $r=1$ tetap $1$. Latihan: versi $S^1\times[a,b]$ ke $S^1\times\{c\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pola deformasi radial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Transitivitas deformasi-retraksi berurutan</em>, subbab ini membangun landasan langsung menuju <em>Contoh ruang bertipe sama namun tanpa DR langsung</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah arah penyusutan sehingga titik keluar dari domain.</p>

  </details>

  <details>
  <summary><h3>E. Contoh ruang bertipe sama namun tanpa DR langsung</h3></summary>

  <p><strong>Catatan:</strong> Kasus dua huruf atau dua baji dalam kerangka Deformasi retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kasus dua huruf atau dua baji serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep contoh ruang bertipe sama namun tanpa dr langsung beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan contoh ruang bertipe sama namun tanpa dr langsung dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks batas penggunaan deformasi-retraksi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Huruf <code>X</code> dan huruf <code>I</code> bertipe homotopi sama (titik), tetapi tidak ada deformasi-retraksi langsung <code>X</code> ke salinan <code>I</code> yang bukan cabang lurus tanpa penataan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan metode penyusutan ke subruang bersama (atau pakai kesetaraan homotopi langsung).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>D^2\\{p,q}</code> tidak mengandung $\Theta$ dan $\Theta$ tak mengandung angka 8 tanpa identifikasi. Latihan: cari dua subruang $S^1\vee S^1$ berbeda di $D^2\setminus\{p,q\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas penggunaan deformasi-retraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Contoh klasik: C - {0}, annulus, dan silinder</em>, subbab ini membangun landasan langsung menuju <em>Definisi ruang kontraksibel (X ~ {*})</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $X\simeq Y$ menjamin adanya deformasi-retraksi $X\to Y$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Ruang yang dapat runtuh</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ruang yang dapat runtuh secara runtut melalui: Definisi ruang kontraksibel (X ~ {*}), Semua peta ke/dari ruang kontraksibel nol-homotopik, Kerucut CX selalu kontraksibel, Ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1), Rumah dengan dua kamar (house with two rooms). Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi ruang kontraksibel (X ~ {*})</h3></summary>

  <p><strong>Catatan:</strong> Ekuivalensi id_X ~ c_{x_0} dalam kerangka Ruang yang dapat runtuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Ekuivalensi id_X ~ c_{x_0} serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi ruang kontraksibel (x ~ {*}) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi ruang kontraksibel (x ~ {*}) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi ruang dapat runtuh (contractible) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$X$ kontraksibel bila bertipe homotopi sama dengan ruang satu titik $\{*\}$, ekuivalen dengan $\mathrm{id}_X\simeq c_{x_0}$ untuk suatu $x_0\in X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis homotopi eksplisit $H(x,0)=x$ dan $H(x,1)=x_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^n$, $D^n$, dan setiap himpunan berbentuk bintang (<em>star-convex</em>) kontraksibel. Latihan: buktikan $\mathbb{R}^2\setminus(\mathbb{R}_{\ge 0}\times\{0\})$ kontraksibel.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi ruang dapat runtuh (contractible).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Contoh ruang bertipe sama namun tanpa DR langsung</em>, subbab ini membangun landasan langsung menuju <em>Semua peta ke/dari ruang kontraksibel nol-homotopik</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kontraksibel berarti berdeformasi-retraksi kuat ke satu titik (lebih ketat!).</p>

  </details>

  <details>
  <summary><h3>B. Semua peta ke/dari ruang kontraksibel nol-homotopik</h3></summary>

  <p><strong>Catatan:</strong> Ciri kategoris [X, Y] singleton dalam kerangka Ruang yang dapat runtuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Ciri kategoris [X, Y] singleton lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep semua peta ke/dari ruang kontraksibel nol-homotopik beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan semua peta ke/dari ruang kontraksibel nol-homotopik dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks karakterisasi kuat ruang kontraksibel tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $Y$ kontraksibel, tiap $f:X\to Y$ memenuhi $f=\mathrm{id}_Y\circ f\simeq c_{y_0}\circ f=c_{y_0}$. Jika $X$ kontraksibel, tiap $g:X\to Y$ juga nol-homotopik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ini untuk membuktikan $|[X,Y]|=1$ tanpa membangun homotopi baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh peta $S^n\to\mathbb{R}^k$ dan seluruh peta $\mathbb{R}^k\to S^n$ nol-homotopik. Latihan: apakah $\pi_1(X,x_0)=0$ untuk semua $X$ kontraksibel?</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi kuat ruang kontraksibel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi ruang kontraksibel (X ~ {*})</em>, subbab ini membangun landasan langsung menuju <em>Kerucut CX selalu kontraksibel</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek peta keluar dan lupa peta masuk.</p>

  </details>

  <details>
  <summary><h3>C. Kerucut CX selalu kontraksibel</h3></summary>

  <p><strong>Catatan:</strong> Konstruksi X x [0,1] / (X x {1}) dalam kerangka Ruang yang dapat runtuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Konstruksi X x [0,1] / (X x {1}) dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep kerucut cx selalu kontraksibel beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan kerucut cx selalu kontraksibel dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks mesin penghasil ruang kontraksibel universal tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap ruang $X$ tak peduli seberapa rumitnya, kerucut $CX$ kontraksibel ke titik puncak $v=[X\times\{1\}]$ lewat $H([x,s],t)=[x,(1-t)s+t]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa $H$ terdefinisi baik saat $s=1$ karena $(1-t)(1)+t=1$ tetap di puncak $v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $CS^1\cong D^2$ dan bahkan kerucut atas himpunan Cantor $CC$ tetap kontraksibel! Latihan: cek $H([x,0],t)$ dan $H([x,s],1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Mesin penghasil ruang kontraksibel universal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Semua peta ke/dari ruang kontraksibel nol-homotopik</em>, subbab ini membangun landasan langsung menuju <em>Ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menguji kekontinuan di titik puncak saat $X$ tidak kompak.</p>

  </details>

  <details>
  <summary><h3>D. Ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1)</h3></summary>

  <p><strong>Catatan:</strong> Contoh penyangkal terkenal Hatcher Bab 0 dalam kerangka Ruang yang dapat runtuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Contoh penyangkal terkenal Hatcher Bab 0 sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks contoh penyangkal klasik hatcher tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang sisir dapat runtuh ke $(0,0)$ dalam dua tahap (turun ke alas lalu geser ke kiri), namun <em>tidak</em> berdeformasi-retraksi kuat ke titik $(0,1)$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan setiap lingkungan kecil di sekitar $(0,1)$ terputus sehingga tak bisa mempertahankan $(0,1)$ tetap diam sepanjang homotopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang sisir memperlihatkan perbedaan tajam antara kontraksibel ($\simeq\{*\}$) dan deformasi-retraksi kuat ke tiap titik. Latihan: tulis dua tahap kontraksi ruang sisir ke $(0,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh penyangkal klasik Hatcher.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kerucut CX selalu kontraksibel</em>, subbab ini membangun landasan langsung menuju <em>Rumah dengan dua kamar (house with two rooms)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kontraksibel = deformasi-retraksi kuat ke setiap titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Rumah dengan dua kamar (house with two rooms)</h3></summary>

  <p><strong>Catatan:</strong> Kontraksibel namun tidak dapat diciutkan secara kombinatoris dalam kerangka Ruang yang dapat runtuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kontraksibel namun tidak dapat diciutkan secara kombinatoris dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep rumah dengan dua kamar (house with two rooms) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan rumah dengan dua kamar (house with two rooms) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks wawasan batas intuisi geometris (hatcher bab 0) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hatcher menyajikan contoh kompleks-2 yang kontraksibel secara topologis tetapi tidak mempunyai tepi bebas untuk diciutkan satu per satu (<em>not collapsible</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan konsep <em>contractible</em> (topologis kontinu) dari <em>collapsible</em> (runtuh kombinatoris/PL).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mempertebal rumah dua kamar menjadi 3-bola padat membuktikan rumah dua kamar kontraksibel karena menjadi deformasi-retraksi dari $D^3$. Latihan: mengapa ia tak punya sisi bebas untuk mulai runtuh?</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan batas intuisi geometris (Hatcher Bab 0).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang sisir (comb space): kontraksibel tapi tak kuat di (0,1)</em>, subbab ini membangun landasan langsung menuju <em>Definisi HEP untuk pasangan (X, A)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang kontraksibel pasti punya titik ujung bebas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat perpanjangan homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sifat perpanjangan homotopi secara runtut melalui: Definisi HEP untuk pasangan (X, A), Pasangan CW selalu memenuhi HEP, Akibat utama: jika (X,A) HEP dan A kontraksibel maka X ~ X/A, Contoh penyangkal kegagalan HEP, Dualitas kofibrasi dan fibrasi (gambaran singkat). Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi HEP untuk pasangan (X, A)</h3></summary>

  <p><strong>Catatan:</strong> Homotopy Extension Property via retraksi silinder dalam kerangka Sifat perpanjangan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Homotopy Extension Property via retraksi silinder serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi hep untuk pasangan (x, a) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi hep untuk pasangan (x, a) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi standar hep (hatcher bab 0, brown) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(X,A)$ memenuhi HEP bila tiap peta $(X\times\{0\})\cup(A\times I)\to Y$ dapat diperluas menjadi peta kontinu $X\times I\to Y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ekuivalensi kunci: $(X,A)$ memenuhi HEP tepat bila $(X\times\{0\})\cup(A\times I)$ adalah retrak dari $X\times I$!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan $(D^n, S^{n-1})$ memenuhi HEP melalui proyeksi radial dari titik $(0, 2)$ di atas silinder $D^n\times I$. Latihan: cek rumus proyeksi dari $(0,2)$ pada $n=1$ ($I\times I$).</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi standar HEP (Hatcher Bab 0, Brown).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Rumah dengan dua kamar (house with two rooms)</em>, subbab ini membangun landasan langsung menuju <em>Pasangan CW selalu memenuhi HEP</em>. <em>Sumber:</em> Wikipedia, <em>Homotopy extension property</em> (<a href="https://en.wikipedia.org/wiki/Homotopy_extension_property">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang tertutup $A\subset X$ otomatis memenuhi HEP.</p>

  </details>

  <details>
  <summary><h3>B. Pasangan CW selalu memenuhi HEP</h3></summary>

  <p><strong>Catatan:</strong> Sifat utama pasangan kompleks sel dalam kerangka Sifat perpanjangan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sifat utama pasangan kompleks sel serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep pasangan cw selalu memenuhi hep beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan pasangan cw selalu memenuhi hep dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks alat teknis utama topologi aljabar tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pasangan $(X, A)$ di mana $X$ kompleks CW dan $A$ subkompleksnya selalu memenuhi HEP (Hatcher, Prop. 0.16).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun retraksi $X\times I\to (X\times\{0\})\cup(A\times I)$ secara induktif satu dimensi sel demi satu dimensi sel memakai retraksi $(D^n\times I)\to (D^n\times\{0\})\cup(\partial D^n\times I)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(S^1, \{p\})$, $(D^2, S^1)$, dan $(T^2, S^1\vee S^1)$ semuanya pasangan CW sehingga otomatis HEP. Latihan: identifikasi sel-sel pada pasangan $(S^2, S^1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat teknis utama topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi HEP untuk pasangan (X, A)</em>, subbab ini membangun landasan langsung menuju <em>Akibat utama: jika (X,A) HEP dan A kontraksibel maka X ~ X/A</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek bahwa $A$ merupakan subkompleks tertutup dari $X$.</p>

  </details>

  <details>
  <summary><h3>C. Akibat utama: jika (X,A) HEP dan A kontraksibel maka X ~ X/A</h3></summary>

  <p><strong>Catatan:</strong> Teorema penguncupan Hatcher Prop. 0.17 dalam kerangka Sifat perpanjangan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Teorema penguncupan Hatcher Prop. 0.17 lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep akibat utama: jika (x,a) hep dan a kontraksibel maka x ~ x/a beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan akibat utama: jika (x,a) hep dan a kontraksibel maka x ~ x/a dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks teorema hatcher paling sering dipakai tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $(X,A)$ memiliki HEP dan $A$ kontraksibel, peta kuotien $q:X\to X/A$ adalah kesetaraan homotopi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perluas kontraksi $A\times I\to A\subset X$ dan $\mathrm{id}_X$ ke $H:X\times I\to X$; $H_1$ konstan pada $A$ sehingga terfaktor lewat $X/A$ memberi invers homotopi $g$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $(S^2, \text{busur } [a,b])$, menguncupkan busur menghasilkan ruang yang tetap bertipe homotopi $S^2$! Latihan: periksa $(D^2, \text{jari-jari})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema Hatcher paling sering dipakai.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pasangan CW selalu memenuhi HEP</em>, subbab ini membangun landasan langsung menuju <em>Contoh penyangkal kegagalan HEP</em>. <em>Sumber:</em> Johns Hopkins Univ. notes, <em>The Homotopy Extension Property</em> (<a href="https://math.jhu.edu/~jmb/note/hep.pdf">math.jhu.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan $X/A\simeq X$ saat $(X,A)$ gagal HEP (lihat Subbab D!).</p>

  </details>

  <details>
  <summary><h3>D. Contoh penyangkal kegagalan HEP</h3></summary>

  <p><strong>Catatan:</strong> Lingkaran Warsaw / ruang sisir tanpa titik dalam kerangka Sifat perpanjangan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Lingkaran Warsaw / ruang sisir tanpa titik dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep contoh penyangkal kegagalan hep beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan contoh penyangkal kegagalan hep dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks batas penting teorema penguncupan tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ adalah ruang sisir dan $A=\{(0,1)\}$ (titik yang gagal HEP meski $\{*\}$ kontraksibel!), menguncupkan $A$ tidak mengubah apa-apa, tetapi pada pasangan ruang sisir dan gigi vertikal terakumulasi $A$, $(X,A)$ gagal HEP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan ketiadaan retraksi kontinu dari $X\times I$ ke $(X\times\{0\})\cup(A\times I)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang $X=(\{0\}\times I)\cup\bigcup_n([0,1/n]\times\{1/n\})$ dan $A$ tutup subruang, $(X,A)$ gagal HEP sehingga teorema penguncupan tak berlaku. Latihan: bandingkan dengan pasangan $(D^n, \{p\})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas penting teorema penguncupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Akibat utama: jika (X,A) HEP dan A kontraksibel maka X ~ X/A</em>, subbab ini membangun landasan langsung menuju <em>Dualitas kofibrasi dan fibrasi (gambaran singkat)</em>. <em>Sumber:</em> Johns Hopkins Univ. notes, <em>The Homotopy Extension Property</em> (<a href="https://math.jhu.edu/~jmb/note/hep.pdf">math.jhu.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan $A$ kontraksibel saja sudah cukup tanpa mengecek HEP.</p>

  </details>

  <details>
  <summary><h3>E. Dualitas kofibrasi dan fibrasi (gambaran singkat)</h3></summary>

  <p><strong>Catatan:</strong> HEP sebagai kofibrasi vs HLP sebagai fibrasi dalam kerangka Sifat perpanjangan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>HEP sebagai kofibrasi vs HLP sebagai fibrasi sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep dualitas kofibrasi dan fibrasi (gambaran singkat) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan dualitas kofibrasi dan fibrasi (gambaran singkat) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks koneksi ke ruang berkover buku 26–27 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bahasa kategori lanjutan, inklusi yang memenuhi HEP disebut <em>kofibrasi</em>, dual dari <em>fibrasi</em> (memenuhi <em>Homotopy Lifting Property</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan diagram: HEP memperluas peta keluar dari $X\times\{0\}\cup A\times I$; HLP mengangkat homotopi ke ruang berkover.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi $S^{n-1}\hookrightarrow D^n$ adalah kofibrasi; proyeksi ruang berkover $\mathbb{R}\to S^1$ adalah fibrasi. Latihan: sebutkan perbedaan arah panah diagram keduanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Koneksi ke ruang berkover Buku 26–27.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Contoh penyangkal kegagalan HEP</em>, subbab ini membangun landasan langsung menuju <em>Definisi invarian homotopi F(X)</em>. <em>Sumber:</em> Wikipedia, <em>Homotopy extension property</em> (<a href="https://en.wikipedia.org/wiki/Homotopy_extension_property">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar istilah kofibrasi (HEP) dan fibrasi (HLP).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Invarian homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Invarian homotopi secara runtut melalui: Definisi invarian homotopi F(X), Banyaknya komponen lintasan pi_0(X), Grup fundamental pi_1(X, x_0) sekilas, Sifat yang BUKAN invarian homotopi, Karakteristik Euler chi(X) sebagai invarian homotopi. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi invarian homotopi F(X)</h3></summary>

  <p><strong>Catatan:</strong> Jika $X\simeq Y$ maka $F(X)\cong F(Y)$ dalam kerangka Invarian homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Jika $X\simeq Y$ maka $F(X)\cong F(Y)$ dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi invarian homotopi f(x) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi invarian homotopi f(x) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks definisi umum invarian homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu kuantitas/struktur $F$ adalah invarian homotopi bila setiap kesetaraan homotopi $X\simeq Y$ memicu isomorfisma $F(X)\cong F(Y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan invarian homotopi secara kontrapositif: bila $F(X)\not\cong F(Y)$, maka $X\not\simeq Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\pi_0$, $\pi_1$, dan grup homologi $H_n$ semuanya invarian homotopi. Latihan: mengapa $|\mathbb{R}|\neq|\{0\}|$ bukan alasan menolak $\mathbb{R}\simeq\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi umum invarian homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Dualitas kofibrasi dan fibrasi (gambaran singkat)</em>, subbab ini membangun landasan langsung menuju <em>Banyaknya komponen lintasan pi_0(X)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap invarian topologis (mis. kekompakan, $\dim$) otomatis invarian homotopi.</p>

  </details>

  <details>
  <summary><h3>B. Banyaknya komponen lintasan pi_0(X)</h3></summary>

  <p><strong>Catatan:</strong> Invarian paling dasar terhadap tipe homotopi dalam kerangka Invarian homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Invarian paling dasar terhadap tipe homotopi serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep banyaknya komponen lintasan pi_0(x) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan banyaknya komponen lintasan pi_0(x) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks invarian homotopi orde nol tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Homotopi $H:gf\simeq\mathrm{id}_X$ membangun lintasan dari $x$ ke $gf(x)$ sehingga $f$ memicu bijeksi $\pi_0(X)\xrightarrow{\sim}\pi_0(Y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah komponen terhubung lintasan masing-masing ruang untuk uji pembeda cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus L$ ($2$ komponen) tak bertipe homotopi sama dengan $\mathbb{R}^2\setminus\{0\}$ ($1$ komponen). Latihan: uji $\mathbb{R}\setminus\{0\}$ vs $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Invarian homotopi orde nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi invarian homotopi F(X)</em>, subbab ini membangun landasan langsung menuju <em>Grup fundamental pi_1(X, x_0) sekilas</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan komponen terhubung biasa dengan komponen lintasan pada ruang sinus topolog.</p>

  </details>

  <details>
  <summary><h3>C. Grup fundamental pi_1(X, x_0) sekilas</h3></summary>

  <p><strong>Catatan:</strong> Invarian utama untuk membedakan lingkaran, titik, dan angka 8 dalam kerangka Invarian homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Invarian utama untuk membedakan lingkaran, titik, dan angka 8 serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep grup fundamental pi_1(x, x_0) sekilas beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan grup fundamental pi_1(x, x_0) sekilas dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pengantar sekilas invarian objek terkait (rinciannya di buku 25) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesetaraan homotopi $f:X\to Y$ menginduksi isomorfisma $\pi_1(X,x_0)\cong\pi_1(Y,f(x_0))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\pi_1$: titik ($0$), $S^1$ ($\mathbb{Z}$), $T^2$ ($\mathbb{Z}^2$), $S^1\vee S^1$ ($F_2$), dan $S^2$ ($0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1\not\simeq\{*\}$ karena $\mathbb{Z}\not\cong 0$, dan $T^2\not\simeq S^1\vee S^1$ karena $\mathbb{Z}^2$ abelian sedangkan $F_2$ tak abelian. Latihan: bedakan $S^2$ vs $S^1$ memakai $\pi_1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar sekilas invarian $\pi_1$ (rinciannya di Buku 25).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Banyaknya komponen lintasan pi_0(X)</em>, subbab ini membangun landasan langsung menuju <em>Sifat yang BUKAN invarian homotopi</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memindahkan titik dasar $x_0$ ke $f(x_0)$ saat menyatakan isomorfisma.</p>

  </details>

  <details>
  <summary><h3>D. Sifat yang BUKAN invarian homotopi</h3></summary>

  <p><strong>Catatan:</strong> Kekompakan, dimensi, Hausdorff, dan lokal kompak dalam kerangka Invarian homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kekompakan, dimensi, Hausdorff, dan lokal kompak lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep sifat yang bukan invarian homotopi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan sifat yang bukan invarian homotopi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pemisahan tegas invarian topologis vs homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $\mathbb{R}^n$ dan $\{*\}$ bertipe homotopi sama tetapi berbeda dalam kekompakan, dimensi, dan lokal kompak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji suatu sifat pada pasangan $(\mathbb{R}, \{*\})$ sebagai penyaring pertama apakah ia invarian homotopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\dim(\mathbb{R})=1\neq 0=\dim(\{*\})$; kekompakan: $\{*\}$ kompak, $\mathbb{R}$ tidak. Latihan: uji apakah keterpisahan (separabel) merupakan invarian homotopi.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan tegas invarian topologis vs homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Grup fundamental pi_1(X, x_0) sekilas</em>, subbab ini membangun landasan langsung menuju <em>Karakteristik Euler chi(X) sebagai invarian homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $X\simeq Y$ mempertahankan dimensi atau kekompakan.</p>

  </details>

  <details>
  <summary><h3>E. Karakteristik Euler chi(X) sebagai invarian homotopi</h3></summary>

  <p><strong>Catatan:</strong> Sifat chi(X) = chi(Y) pada kompleks CW berhingga dalam kerangka Invarian homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sifat chi(X) = chi(Y) pada kompleks CW berhingga dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep karakteristik euler chi(x) sebagai invarian homotopi beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan karakteristik euler chi(x) sebagai invarian homotopi dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks tinjauan singkat invarian numerik objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks hingga, $\chi(X)=\sum (-1)^k c_k$ (jumlah sel) tidak berubah di bawah kesetaraan homotopi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $V - E + F$ pada model sederhana lalu bandingkan dua ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\chi(S^1)=0, \chi(D^2)=1, \chi(S^2)=2, \chi(T^2)=0, \chi(S^1\vee S^1)=-1$. Latihan: cek bahwa $\chi(D^2\setminus\{p,q\})=\chi(S^1\vee S^1)=-1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tinjauan singkat invarian numerik $\chi(X)$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat yang BUKAN invarian homotopi</em>, subbab ini membangun landasan langsung menuju <em>Tabel pasangan kontraksibel vs tak kontraksibel</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\chi(X)=\chi(Y)$ menjamin $X\simeq Y$ (gagal pada $S^1$ dan $T^2$!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel pasangan ruang</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel pasangan ruang secara runtut melalui: Tabel pasangan kontraksibel vs tak kontraksibel, Tabel contoh deformasi-retraksi klasik, Tabel pasangan bertipe sama namun tak homeomorfis, Tabel pasangan (X,A) HEP vs non-HEP, Tabel invarian pembeda (pi_0, pi_1, chi). Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Tabel pasangan kontraksibel vs tak kontraksibel</h3></summary>

  <p><strong>Catatan:</strong> Perbandingan cepat ruang-ruang dasar dalam kerangka Tabel pasangan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Perbandingan cepat ruang-ruang dasar sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tabel pasangan kontraksibel vs tak kontraksibel beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tabel pasangan kontraksibel vs tak kontraksibel dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks rujukan cepat tipe homotopi dasar tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom: Ruang, Kontraksibel?, Tipe homotopi, Bukti kunci.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan ruang konveks, bintang, kerucut, bola $S^n$, dan ruang berlubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>R^n | Ya | {*} | garis lurus</code>; <code>S^n | Tidak | S^n | pi_n != 0</code>. Latihan: tambah baris untuk <code>R^2 \\ (sinar)</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan cepat tipe homotopi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Karakteristik Euler chi(X) sebagai invarian homotopi</em>, subbab ini membangun landasan langsung menuju <em>Tabel contoh deformasi-retraksi klasik</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $S^2$ kontraksibel karena $\pi_1(S^2)=0$.</p>

  </details>

  <details>
  <summary><h3>B. Tabel contoh deformasi-retraksi klasik</h3></summary>

  <p><strong>Catatan:</strong> Rangkuman rumus H(x,t) paling sering dipakai dalam kerangka Tabel pasangan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Rangkuman rumus H(x,t) paling sering dipakai dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tabel contoh deformasi-retraksi klasik beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tabel contoh deformasi-retraksi klasik dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks lembar rujukan rumus homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom: Ruang induk X, Retrak A, Rumus H(x,t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat rumus normalisasi radial, proyeksi vertikal, dan penyusutan koordinat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>R^n\\{0} -> S^{n-1} | (1-t)x + t x/||x||</code>; <code>S^1 x R -> S^1 | (z, (1-t)s)</code>. Latihan: tambah <code>D^2\\{0} -> S^1</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Lembar rujukan rumus homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel pasangan kontraksibel vs tak kontraksibel</em>, subbab ini membangun landasan langsung menuju <em>Tabel pasangan bertipe sama namun tak homeomorfis</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menyalin faktor $(1-t)$ dan $t$.</p>

  </details>

  <details>
  <summary><h3>C. Tabel pasangan bertipe sama namun tak homeomorfis</h3></summary>

  <p><strong>Catatan:</strong> Koleksi pembeda paling tajam dalam kerangka Tabel pasangan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Koleksi pembeda paling tajam serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tabel pasangan bertipe sama namun tak homeomorfis beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tabel pasangan bertipe sama namun tak homeomorfis dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pengingat hierarki homeomorfisma vs homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom: Pasangan (X, Y), Tipe sama, Pembeda topologis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan alasan mengapa tak homeomorfis (batas, kompak, $\dim$, orientabilitas).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>(R, {*}) | {*} | dimensi</code>; <code>(Mobius, S^1) | S^1 | batas & dimensi</code>. Latihan: tambah <code>(T^2\\{p}, S^1 v S^1)</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat hierarki homeomorfisma vs homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel contoh deformasi-retraksi klasik</em>, subbab ini membangun landasan langsung menuju <em>Tabel pasangan (X,A) HEP vs non-HEP</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pembeda dimensi menolak kesetaraan homotopi.</p>

  </details>

  <details>
  <summary><h3>D. Tabel pasangan (X,A) HEP vs non-HEP</h3></summary>

  <p><strong>Catatan:</strong> Memetakan ruang CW vs ruang patologis dalam kerangka Tabel pasangan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan ruang CW vs ruang patologis serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tabel pasangan (x,a) hep vs non-hep beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tabel pasangan (x,a) hep vs non-hep dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks rujukan cepat kondisi teorema penguncupan tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom: Pasangan (X,A), HEP?, Alasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan CW $(D^n, S^{n-1}), (S^1, \{p\})$ dengan pasangan sisir non-HEP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>(D^2, S^1) | Ya | CW pair</code>; <code>(sisir, {(0,1)}) | Tidak | gagal retraksi silinder</code>. Latihan: tambah <code>(T^2, S^1)</code>.</p>

  <h4>Batas Cakupan</h4>
  <p>Rujukan cepat kondisi teorema penguncupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel pasangan bertipe sama namun tak homeomorfis</em>, subbab ini membangun landasan langsung menuju <em>Tabel invarian pembeda (pi_0, pi_1, chi)</em>. <em>Sumber:</em> Wikipedia, <em>Homotopy extension property</em> (<a href="https://en.wikipedia.org/wiki/Homotopy_extension_property">en.wikipedia.org</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua subruang tertutup otomatis HEP.</p>

  </details>

  <details>
  <summary><h3>E. Tabel invarian pembeda (pi_0, pi_1, chi)</h3></summary>

  <p><strong>Catatan:</strong> Ringkasan alat pembeda ruang standar dalam kerangka Tabel pasangan ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Ringkasan alat pembeda ruang standar lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep tabel invarian pembeda (pi_0, pi_1, chi) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan tabel invarian pembeda (pi_0, pi_1, chi) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks katalog invarian homotopi awal tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom: Ruang, $\pi_0$, $\pi_1$, $\chi$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Isi untuk $\{*\}, S^0, S^1, S^2, T^2, S^1\vee S^1, \mathbb{R}P^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>$T^2$: 1, $\mathbb{Z}^2$, 0</code>; <code>$S^1\vee S^1$: 1, $F_2$, -1</code>. Latihan: tambah botol Klein.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog invarian homotopi awal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel pasangan (X,A) HEP vs non-HEP</em>, subbab ini membangun landasan langsung menuju <em>Gagal memeriksa kekontinuan bersama pada X x I</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan $\chi(\mathbb{R}P^2)=0$ alih-alih $1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum homotopi secara runtut melalui: Gagal memeriksa kekontinuan bersama pada X x I, Keluar dari kodomain saat memakai homotopi garis lurus, Hanya membuktikan g o f ~ id_X tanpa f o g ~ id_Y, Mengira A kontraksibel otomatis memberi X ~ X/A, Mengira pi_1(X)=0 berarti X kontraksibel. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Gagal memeriksa kekontinuan bersama pada X x I</h3></summary>

  <p><strong>Catatan:</strong> Bahaya hanya memeriksa irisan t tetap dalam kerangka Kesalahan umum homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bahaya hanya memeriksa irisan t tetap dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep gagal memeriksa kekontinuan bersama pada x x i beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan gagal memeriksa kekontinuan bersama pada x x i dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks disiplin kekontinuan produk objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi $H(x,t)$ bisa kontinu untuk tiap $t$ tetap dan tiap $x$ tetap namun gagal kontinu bersama di $X\times I$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aljabar fungsi dasar, lema tempel domain tertutup, atau batas $\varepsilon$-$\delta$ produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H(x,t)$ dengan lonjakan di $t=1/n$ dekat $x=0$ harus ditolak. Latihan: uji $H(x,t)=\frac{xt}{x^2+t^2}$ di $(0,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Disiplin kekontinuan produk $X\times I$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Tabel invarian pembeda (pi_0, pi_1, chi)</em>, subbab ini membangun landasan langsung menuju <em>Keluar dari kodomain saat memakai homotopi garis lurus</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $H_t$ kontinu untuk tiap $t$ cukup.</p>

  </details>

  <details>
  <summary><h3>B. Keluar dari kodomain saat memakai homotopi garis lurus</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan pada ruang berlubang atau bola S^n dalam kerangka Kesalahan umum homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kesalahan pada ruang berlubang atau bola S^n sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep keluar dari kodomain saat memakai homotopi garis lurus beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan keluar dari kodomain saat memakai homotopi garis lurus dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks pencegahan error kodomain berlubang tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi $(1-t)f(x)+tg(x)$ bisa menyentuh titik lubang seperti $0\in\mathbb{R}^2\setminus\{0\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu buktikan $(1-t)f(x)+tg(x)\in Y$ untuk semua $(x,t)\in X\times I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(z)=z$ dan $g(z)=-z$ di $S^1$ memotong $0$ tepat di $t=0.5$. Latihan: cara aman menghindari $0$ lewat putaran $e^{i\pi t}z$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pencegahan error kodomain berlubang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Gagal memeriksa kekontinuan bersama pada X x I</em>, subbab ini membangun landasan langsung menuju <em>Hanya membuktikan g o f ~ id_X tanpa f o g ~ id_Y</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis homotopi garis lurus pada $S^n$ tanpa proyeksi radial.</p>

  </details>

  <details>
  <summary><h3>C. Hanya membuktikan g o f ~ id_X tanpa f o g ~ id_Y</h3></summary>

  <p><strong>Catatan:</strong> Kesalahan klasik kesetaraan homotopi satu sisi dalam kerangka Kesalahan umum homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kesalahan klasik kesetaraan homotopi satu sisi dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep hanya membuktikan g o f ~ id_x tanpa f o g ~ id_y beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan hanya membuktikan g o f ~ id_x tanpa f o g ~ id_y dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks kelengkapan dua sisi kesetaraan tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu sisi saja hanya membuktikan $X$ adalah retrak homotopi (dominasi) dari $Y$, belum setara homotopi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Wajib cantumkan kedua bukti homotopi (atau teorema invers kiri-kanan Bab 4D).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $X=\{0\}\subset Y=S^1$ memenuhi $r\circ i=\mathrm{id}_{\{0\}}$ tetapi $i\circ r\not\simeq\mathrm{id}_{S^1}$. Latihan: sebutkan syarat agar keduanya terpenuhi.</p>

  <h4>Batas Cakupan</h4>
  <p>Kelengkapan dua sisi kesetaraan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keluar dari kodomain saat memakai homotopi garis lurus</em>, subbab ini membangun landasan langsung menuju <em>Mengira A kontraksibel otomatis memberi X ~ X/A</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah mengecek $r\circ i=\mathrm{id}_A$.</p>

  </details>

  <details>
  <summary><h3>D. Mengira A kontraksibel otomatis memberi X ~ X/A</h3></summary>

  <p><strong>Catatan:</strong> Melupakan syarat HEP pada pasangan (X, A) dalam kerangka Kesalahan umum homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melupakan syarat HEP pada pasangan (X, A) serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengira a kontraksibel otomatis memberi x ~ x/a beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengira a kontraksibel otomatis memberi x ~ x/a dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks kewaspadaan terhadap hipotesis tersembunyi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teorema penguncupan Hatcher Prop. 0.17 mewajibkan $(X,A)$ memiliki HEP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi struktur pasangan CW atau retraksi silinder sebelum menguncupkan $A$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pasangan non-HEP ruang sisir, menguncupkan subruang kontraksibel dapat merusak tipe homotopi. Latihan: uji kapan $X/A$ gagal Hausdorff.</p>

  <h4>Batas Cakupan</h4>
  <p>Kewaspadaan terhadap hipotesis tersembunyi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Hanya membuktikan g o f ~ id_X tanpa f o g ~ id_Y</em>, subbab ini membangun landasan langsung menuju <em>Mengira pi_1(X)=0 berarti X kontraksibel</em>. <em>Sumber:</em> Johns Hopkins Univ. notes, <em>The Homotopy Extension Property</em> (<a href="https://math.jhu.edu/~jmb/note/hep.pdf">math.jhu.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menulis $X/A\simeq X$ untuk setiap $A$ kontraksibel.</p>

  </details>

  <details>
  <summary><h3>E. Mengira pi_1(X)=0 berarti X kontraksibel</h3></summary>

  <p><strong>Catatan:</strong> Contoh penyangkal bola S^2 dan S^n (n>=2) dalam kerangka Kesalahan umum homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Contoh penyangkal bola S^2 dan S^n (n>=2) serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengira pi_1(x)=0 berarti x kontraksibel beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengira pi_1(x)=0 berarti x kontraksibel dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks batas kekuatan grup fundamental tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bola $S^2$ terhubung sederhana ($\pi_1(S^2)=0$) tetapi <em>tidak</em> kontraksibel karena $\pi_2(S^2)=\mathbb{Z}\neq 0$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat bahwa $\pi_1=0$ hanya merupakan syarat perlu untuk kontraksibel, bukan syarat cukup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh bola $S^n$ untuk $n\ge 2$ punya $\pi_1=0$ namun tak kontraksibel. Latihan: sebutkan invarian yang membedakan $S^2$ dari $\{*\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas kekuatan grup fundamental.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengira A kontraksibel otomatis memberi X ~ X/A</em>, subbab ini membangun landasan langsung menuju <em>Homotopi dua peta polinomial di R dan R^2</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis jadi $X$ kontraksibel hanya dari $\pi_1(X)=0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan menyusun homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan menyusun homotopi secara runtut melalui: Homotopi dua peta polinomial di R dan R^2, Homotopi rotasi pada lingkaran S^1, Homotopi peta tak surjektif ke bola S^n, Menyusun homotopi rel {0,1} untuk dua busur di cakram, Menempel tiga homotopi berurutan secara kontinu, Menunjukkan dua peta ke torus T^2 homotopik. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Homotopi dua peta polinomial di R dan R^2</h3></summary>

  <p><strong>Catatan:</strong> Latihan rumus eksplisit H(x,t) linear dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Latihan rumus eksplisit H(x,t) linear lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep homotopi dua peta polinomial di r dan r^2 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan homotopi dua peta polinomial di r dan r^2 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan dasar penyusunan rumus tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $f,g:\mathbb{R}\to\mathbb{R}^2$, selalu pakai $H(x,t)=(1-t)f(x)+tg(x)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek evaluasi batas $t=0$ dan $t=1$ secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(x)=(x,x^2)$ dan $g(x)=(2x,1)$ dihubungkan oleh $H(x,t)=((1+t)x, (1-t)x^2+t)$. Latihan: uji di $x=1, t=0.5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan dasar penyusunan rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengira pi_1(X)=0 berarti X kontraksibel</em>, subbab ini membangun landasan langsung menuju <em>Homotopi rotasi pada lingkaran S^1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis $H(x,0)=g(x)$ dan $H(x,1)=f(x)$ (terbalik).</p>

  </details>

  <details>
  <summary><h3>B. Homotopi rotasi pada lingkaran S^1</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan z -> z dan z -> -z di S^1 dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan z -> z dan z -> -z di S^1 dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep homotopi rotasi pada lingkaran s^1 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan homotopi rotasi pada lingkaran s^1 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan homotopi rotasi di objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan perkalian bilangan kompleks $H(z,t)=e^{i\pi t}z$ yang selalu bermodulus $|e^{i\pi t}z|=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang dalam koordinat real $(\cos,\sin)$ bila diperlukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H(z,0)=z$, $H(z,1)=-z$, dan $|H(z,t)|=1$ di seluruh waktu. Latihan: homotopi antara rotasi $90^\circ$ dan identitas di $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan homotopi rotasi di $S^1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi dua peta polinomial di R dan R^2</em>, subbab ini membangun landasan langsung menuju <em>Homotopi peta tak surjektif ke bola S^n</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba garis lurus yang jatuh ke $0$ di $t=1/2$.</p>

  </details>

  <details>
  <summary><h3>C. Homotopi peta tak surjektif ke bola S^n</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan stereografis dari titik kosong p dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan stereografis dari titik kosong p sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep homotopi peta tak surjektif ke bola s^n beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan homotopi peta tak surjektif ke bola s^n dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks trik emas untuk bola objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $p\notin f(X)$, maka $f(X)\subset S^n\setminus\{p\}\cong\mathbb{R}^n$ yang kontraksibel!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun komposisi: stereografis $\varphi_p$, kontraksi garis lurus di $\mathbb{R}^n$, lalu $\varphi_p^{-1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap peta $f:S^1\to S^2$ yang melewatkan kutub utara nol-homotopik. Latihan: tuliskan rumus homotopi lengkap via $\varphi_N$.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik emas untuk bola $S^n$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi rotasi pada lingkaran S^1</em>, subbab ini membangun landasan langsung menuju <em>Menyusun homotopi rel {0,1} untuk dua busur di cakram</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat $p\notin f(X)$ di luar citra.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun homotopi rel {0,1} untuk dua busur di cakram</h3></summary>

  <p><strong>Catatan:</strong> Uji empat sisi persegi parameter I x I dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Uji empat sisi persegi parameter I x I dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menyusun homotopi rel {0,1} untuk dua busur di cakram beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menyusun homotopi rel {0,1} untuk dua busur di cakram dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan homotopi lintasan rel ujung tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan $H(s,0)=\alpha(s)$, $H(s,1)=\beta(s)$, $H(0,t)=x_0$, dan $H(1,t)=x_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan homotopi garis lurus bila kedua busur berada di dalam $D^2$ yang konveks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: busur atas dan diameter pada $D^2$ antara $(-1,0)$ dan $(1,0)$. Latihan: cek keempat sisi pada $H(s,t)=(1-t)(\cos\pi(1-s),\sin\pi(1-s))+t(2s-1,0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan homotopi lintasan rel ujung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi peta tak surjektif ke bola S^n</em>, subbab ini membangun landasan langsung menuju <em>Menempel tiga homotopi berurutan secara kontinu</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah titik ujung $(0,t)$ dan $(1,t)$ diam.</p>

  </details>

  <details>
  <summary><h3>E. Menempel tiga homotopi berurutan secara kontinu</h3></summary>

  <p><strong>Catatan:</strong> Partisi interval waktu menjadi [0,1/3], [1/3,2/3], [2/3,1] dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Partisi interval waktu menjadi [0,1/3], [1/3,2/3], [2/3,1] serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menempel tiga homotopi berurutan secara kontinu beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menempel tiga homotopi berurutan secara kontinu dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan lema tempel bertingkat tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reskala waktu tiap segmen $t\mapsto 3t, 3t-1, 3t-2$ agar masing-masing berakhir tepat di $0$ atau $1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kecocokan nilai di dua titik sambungan $t=1/3$ dan $t=2/3$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusutkan kotak persegi ke sisi kanan, lalu ke sudut kanan bawah, lalu ke titik asal. Latihan: tulis rumus piecewise ketiga tahap.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan lema tempel bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menyusun homotopi rel {0,1} untuk dua busur di cakram</em>, subbab ini membangun landasan langsung menuju <em>Menunjukkan dua peta ke torus T^2 homotopik</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah mereskala parameter waktu sehingga melompat keluar dari $[0,1]$.</p>

  </details>

  <details>
  <summary><h3>F. Menunjukkan dua peta ke torus T^2 homotopik</h3></summary>

  <p><strong>Catatan:</strong> Uji proyeksi masing-masing koordinat S^1 dalam kerangka Latihan menyusun homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Uji proyeksi masing-masing koordinat S^1 serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menunjukkan dua peta ke torus t^2 homotopik beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menunjukkan dua peta ke torus t^2 homotopik dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan homotopi di ruang produk tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan sifat universal produk $T^2=S^1\times S^1$ dari Bab 3D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun $H_1$ pada faktor pertama dan $H_2$ pada faktor kedua lalu pasangkan $(H_1,H_2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(z)=(z, z^2)$ dan $g(z)=(iz, -z^2)$ homotopik lewat $(e^{i\pi t/2}z, e^{i\pi t}z^2)$. Latihan: uji $f(z)=(z,1)$ vs $g(z)=(z,z)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan homotopi di ruang produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menempel tiga homotopi berurutan secara kontinu</em>, subbab ini membangun landasan langsung menuju <em>Membuktikan S^1 bukan retrak dari D^2</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menggabungkan koordinat sebelum memisahkan faktor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan retraksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan retraksi secara runtut melalui: Membuktikan S^1 bukan retrak dari D^2, Retraksi eksplisit dari D^2\{0} ke S^1, Retraksi R^3\(sumbu z) ke lingkaran satuan bidang xy, Retraksi dari X ke dua titik ujung (gagal jika terhubung), Deformasi-retraksi dari R^3\(sumbu z U sumbu x) ke baji. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Membuktikan S^1 bukan retrak dari D^2</h3></summary>

  <p><strong>Catatan:</strong> Bukti klasik berbasis pi_1 dalam kerangka Latihan retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Bukti klasik berbasis pi_1 lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep membuktikan s^1 bukan retrak dari d^2 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan membuktikan s^1 bukan retrak dari d^2 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan penolak retraksi paling terkenal tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Andaikan ada retraksi $r:D^2\to S^1$; maka $r_*\circ i_*=\mathrm{id}_{\mathbb{Z}}$ harus melalui $\pi_1(D^2)=0$, mustahil!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis diagram segitiga $S^1\xrightarrow{i}D^2\xrightarrow{r}S^1$ dan terapkan funktor $\pi_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: akibat langsungnya adalah Teorema Titik Tetap Brouwer di $D^2$! Latihan: selesaikan bukti Brouwer dari ketiadaan retraksi ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penolak retraksi paling terkenal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menunjukkan dua peta ke torus T^2 homotopik</em>, subbab ini membangun landasan langsung menuju <em>Retraksi eksplisit dari D^2\{0} ke S^1</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memilih titik dasar $x_0\in S^1$ untuk $\pi_1$.</p>

  </details>

  <details>
  <summary><h3>B. Retraksi eksplisit dari D^2\{0} ke S^1</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi deformasi-retraksi kuat radial dalam kerangka Latihan retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Verifikasi deformasi-retraksi kuat radial dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retraksi eksplisit dari d^2\{0} ke s^1 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retraksi eksplisit dari d^2\{0} ke s^1 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan inti deformasi radial tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ selalu berada di $D^2\setminus\{0\}$ karena jari-jari $(1-t)r+t\in(0,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keempat syarat: $H(x,0)=x$, $H(x,1)\in S^1$, $H(a,t)=a$ untuk $a\in S^1$, dan kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik $(0.2, 0)$ bergerak lurus menuju $(1,0)$. Latihan: modifikasi rumus agar berdeformasi ke lingkaran jari-jari $1/2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan inti deformasi radial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Membuktikan S^1 bukan retrak dari D^2</em>, subbab ini membangun landasan langsung menuju <em>Retraksi R^3\(sumbu z) ke lingkaran satuan bidang xy</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan $(0,0)$ di dalam domain sehingga $\|x\|=0$.</p>

  </details>

  <details>
  <summary><h3>C. Retraksi R^3\(sumbu z) ke lingkaran satuan bidang xy</h3></summary>

  <p><strong>Catatan:</strong> Gabungan proyeksi vertikal dan normalisasi radial dalam kerangka Latihan retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Gabungan proyeksi vertikal dan normalisasi radial sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retraksi r^3\(sumbu z) ke lingkaran satuan bidang xy beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retraksi r^3\(sumbu z) ke lingkaran satuan bidang xy dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan deformasi dua sumbu sekaligus tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tulis $H((x,y,z),t)=\left((1-t)(x,y)+t\frac{(x,y)}{\sqrt{x^2+y^2}}, (1-t)z\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan syarat $(x,y)
eq(0,0)$ menjamin penyebut selalu positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik $(3,4,5)$ bergerak ke $(3/5, 4/5, 0)$ di $t=1$. Latihan: buktikan $S^1$ dan $\mathbb{R}^3\setminus(\text{sumbu } z)$ setara homotopi.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan deformasi dua sumbu sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retraksi eksplisit dari D^2\{0} ke S^1</em>, subbab ini membangun landasan langsung menuju <em>Retraksi dari X ke dua titik ujung (gagal jika terhubung)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\|x,y,z\|$ alih-alih $\sqrt{x^2+y^2}$ (salah!).</p>

  </details>

  <details>
  <summary><h3>D. Retraksi dari X ke dua titik ujung (gagal jika terhubung)</h3></summary>

  <p><strong>Catatan:</strong> Penolakan cepat memakai keterhubungan dalam kerangka Latihan retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Penolakan cepat memakai keterhubungan dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep retraksi dari x ke dua titik ujung (gagal jika terhubung) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan retraksi dari x ke dua titik ujung (gagal jika terhubung) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan uji cepat retraksi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ terhubung, citra retraksi $r(X)$ wajib terhubung sehingga $S^0=\{-1,1\}$ tak bisa menjadi retrak dari $[0,1]$ atau $S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat pewarisan keterhubungan Bab 6D tanpa perlu $\pi_1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $[0,1]$ tidak punya retraksi ke $\{0,1\}$. Latihan: apakah $\{0,1\}$ retrak dari $[0,1]\cup[2,3]$?</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan uji cepat retraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retraksi R^3\(sumbu z) ke lingkaran satuan bidang xy</em>, subbab ini membangun landasan langsung menuju <em>Deformasi-retraksi dari R^3\(sumbu z U sumbu x) ke baji</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $\pi_1$ padahal keterhubungan sudah cukup.</p>

  </details>

  <details>
  <summary><h3>E. Deformasi-retraksi dari R^3\(sumbu z U sumbu x) ke baji</h3></summary>

  <p><strong>Catatan:</strong> Analisis bertahap menuju ruang baji lingkaran dalam kerangka Latihan retraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Analisis bertahap menuju ruang baji lingkaran serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep deformasi-retraksi dari r^3\(sumbu z u sumbu x) ke baji beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan deformasi-retraksi dari r^3\(sumbu z u sumbu x) ke baji dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks latihan visualisasi hatcher tingkat lanjut tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertama retraksikan secara radial ke bola $S^2\setminus\{4\text{ titik}\}$, lalu kembangkan lubang ke graf planar $S^1\vee S^1\vee S^1$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan transitivitas deformasi-retraksi Bab 7C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola $S^2$ dikurangi $4$ titik homeomorfis dengan $\mathbb{R}^2$ dikurangi $3$ titik, yang berdeformasi-retraksi ke baji $3$ lingkaran! Latihan: versi sumbu $z$ saja ($S^2\setminus\{2\text{ titik}\}\simeq S^1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan visualisasi Hatcher tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Retraksi dari X ke dua titik ujung (gagal jika terhubung)</em>, subbab ini membangun landasan langsung menuju <em>Meruntuhkan pipa silinder berongga menjadi gelang</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa 1 garis memotong $S^2$ di tepat $2$ titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita meruntuhkan bentuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Soal cerita meruntuhkan bentuk secara runtut melalui: Meruntuhkan pipa silinder berongga menjadi gelang, Meruntuhkan donat padat (solid torus) menjadi lingkaran, Meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran, Meruntuhkan bola padat berlubang rongga dalam, Memodelkan jaringan selang air dengan sambungan T dan O. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Meruntuhkan pipa silinder berongga menjadi gelang</h3></summary>

  <p><strong>Catatan:</strong> Aplikasi deformasi silinder ke lingkaran inti dalam kerangka Soal cerita meruntuhkan bentuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Aplikasi deformasi silinder ke lingkaran inti serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep meruntuhkan pipa silinder berongga menjadi gelang beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan meruntuhkan pipa silinder berongga menjadi gelang dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks visualisasi teknik meruntuhkan benda 3d tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pipa berongga berbentuk $S^1\times[0,L]\times[r_1,r_2]$ dapat diruntuhkan dalam tinggi dan tebal menjadi satu lingkaran $S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sempitkan dua dimensi ketebalan secara simultan memakai proyeksi linear ke $(z, L/2, r_1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin kawin dan pipa panjang memiliki tipe homotopi identik ($S^1$). Latihan: tipe homotopi blok padat berlubang $2$ saluran tembus.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi teknik meruntuhkan benda 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Deformasi-retraksi dari R^3\(sumbu z U sumbu x) ke baji</em>, subbab ini membangun landasan langsung menuju <em>Meruntuhkan donat padat (solid torus) menjadi lingkaran</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tebal pipa mengubah tipe homotopi.</p>

  </details>

  <details>
  <summary><h3>B. Meruntuhkan donat padat (solid torus) menjadi lingkaran</h3></summary>

  <p><strong>Catatan:</strong> Perbedaan donat padat S^1 x D^2 vs permukaan donat T^2 dalam kerangka Soal cerita meruntuhkan bentuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Perbedaan donat padat S^1 x D^2 vs permukaan donat T^2 lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep meruntuhkan donat padat (solid torus) menjadi lingkaran beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan meruntuhkan donat padat (solid torus) menjadi lingkaran dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks contoh paling ikonik topologi (cangkir = donat) tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Donat padat $S^1\times D^2$ menyusutkan cakram $D^2$ ke titik pusatnya menjadi $S^1$, berbeda jauh dari kulit donat $T^2$ ($\pi_1=\mathbb{Z}^2$)!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa apakah benda yang diruntuhkan padat (berisi) atau berongga (hanya kulit).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: donat padat $\simeq S^1$ ($\pi_1=\mathbb{Z}$), kulit donat $= T^2$ ($\pi_1=\mathbb{Z}^2$). Latihan: tipe homotopi cangkir kopi padat bertangkai.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh paling ikonik topologi (cangkir = donat).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Meruntuhkan pipa silinder berongga menjadi gelang</em>, subbab ini membangun landasan langsung menuju <em>Meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan solid torus dengan permukaan torus.</p>

  </details>

  <details>
  <summary><h3>C. Meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran</h3></summary>

  <p><strong>Catatan:</strong> Menghitung banyaknya loop independen dari graf V-E+1 dalam kerangka Soal cerita meruntuhkan bentuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung banyaknya loop independen dari graf V-E+1 dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks aplikasi menakjubkan teorema penguncupan cw tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap graf terhubung hingga $(V,E)$, runtuhkan pohon rentang (<em>spanning tree</em>) menjadi satu titik; sisanya tepat $E - V + 1$ lingkaran ($\bigvee_{E-V+1} S^1$)!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema Hatcher Prop. 0.17 karena pohon rentang kontraksibel dan pasangan graf memenuhi HEP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerangka kubus $Q_3$ ($V=8, E=12$) bertipe homotopi baji $12-8+1 = 5$ lingkaran! Latihan: hitung jumlah lingkaran baji pada kerangka prisma segitiga ($V=6, E=9$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi menakjubkan teorema penguncupan CW.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Meruntuhkan donat padat (solid torus) menjadi lingkaran</em>, subbab ini membangun landasan langsung menuju <em>Meruntuhkan bola padat berlubang rongga dalam</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan $+1$ pada rumus $E - V + 1$.</p>

  </details>

  <details>
  <summary><h3>D. Meruntuhkan bola padat berlubang rongga dalam</h3></summary>

  <p><strong>Catatan:</strong> D^3 \ B^3(0, 1/2) berdeformasi ke kulit bola S^2 dalam kerangka Soal cerita meruntuhkan bentuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>D^3 \ B^3(0, 1/2) berdeformasi ke kulit bola S^2 sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep meruntuhkan bola padat berlubang rongga dalam beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan meruntuhkan bola padat berlubang rongga dalam dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks visualisasi ruang 3d berongga tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rongga bola di dalam $D^3$ dapat dikembangkan secara radial hingga seluruh benda menyusut ke kulit luar $S^2$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $D^3\setminus\{p\}$ ($\simeq S^2$) dengan $D^3\setminus\{p,q\}$ ($\simeq S^2\vee S^2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang di antara dua dinding bola konsentris bertipe homotopi $S^2$ ($\pi_1=0, \pi_2=\mathbb{Z}$). Latihan: tipe homotopi balok padat dengan $2$ gelembung udara terpisah di dalamnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi ruang 3D berongga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Meruntuhkan kerangka gedung bertingkat menjadi baji lingkaran</em>, subbab ini membangun landasan langsung menuju <em>Memodelkan jaringan selang air dengan sambungan T dan O</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelembung udara tertutup menghasilkan $S^1$ seperti lubang tembus.</p>

  </details>

  <details>
  <summary><h3>E. Memodelkan jaringan selang air dengan sambungan T dan O</h3></summary>

  <p><strong>Catatan:</strong> Mengabaikan cabang buntu saat mencari tipe homotopi dalam kerangka Soal cerita meruntuhkan bentuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengabaikan cabang buntu saat mencari tipe homotopi dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep memodelkan jaringan selang air dengan sambungan t dan o beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan memodelkan jaringan selang air dengan sambungan t dan o dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks prinsip <em>pruning</em> graf untuk tipe homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pipa berujung buntu (pohon cabang) dapat ditarik mundur ke titik simpulnya tanpa mengubah tipe homotopi jaringan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus berulang semua daun (simpul derajat $1$) hingga tersisa hanya siklus-siklus utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jaringan bercabang huruf <code>A</code> dengan $2$ kaki buntu menyusut tepat menjadi satu lingkaran $S^1$. Latihan: runtuhkan gambar jaringan kacamata (dua lingkaran terhubung jembatan).</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip <em>pruning</em> graf untuk tipe homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Meruntuhkan bola padat berlubang rongga dalam</em>, subbab ini membangun landasan langsung menuju <em>Heuristik menghitung lubang 1D (rank bebas / Betti-1)</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira panjang jembatan penghubung dua lingkaran menambah loop baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir tipe homotopi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menaksir tipe homotopi secara runtut melalui: Heuristik menghitung lubang 1D (rank bebas / Betti-1), Mengidentifikasi bagian kontraksibel untuk dipangkas, Uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal, Menaksir efek membuang satu titik dari n-manifold tertutup, Kapan taksiran gagal dan perlu bukti CW/homotopi formal. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Heuristik menghitung lubang 1D (rank bebas / Betti-1)</h3></summary>

  <p><strong>Catatan:</strong> Menaksir baji lingkaran dari pengamatan cepat dalam kerangka Menaksir tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir baji lingkaran dari pengamatan cepat serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep heuristik menghitung lubang 1d (rank bebas / betti-1) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan heuristik menghitung lubang 1d (rank bebas / betti-1) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks heuristik cepat identifikasi objek terkait tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang graf planar atau cakram berlubang $k$, tipe homotopinya langsung ditaksir sebagai $\bigvee_{k} S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyaknya lubang tembus (bukan rongga tertutup) dan cek rumus $E - V + 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kue pretzel 3 lubang bertipe $\bigvee_3 S^1$. Latihan: taksir tipe homotopi pelat besi dengan $4$ lubang baut.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik cepat identifikasi $\bigvee_k S^1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Memodelkan jaringan selang air dengan sambungan T dan O</em>, subbab ini membangun landasan langsung menuju <em>Mengidentifikasi bagian kontraksibel untuk dipangkas</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rongga bola tertutup sebagai lubang 1D.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi bagian kontraksibel untuk dipangkas</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan teorema penguncupan mental sebelum menghitung dalam kerangka Menaksir tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan teorema penguncupan mental sebelum menghitung serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengidentifikasi bagian kontraksibel untuk dipangkas beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengidentifikasi bagian kontraksibel untuk dipangkas dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks trik visualisasi tercepat hatcher tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cari subruang kontraksibel (ruas, pohon, cakram yang menempel di satu sisi) lalu bayangkan menguncupkannya menjadi satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan subruang tersebut memenuhi HEP (biasanya subkompleks tertutup CW).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguncupkan jembatan lurus pada kacamata langsung menghasilkan angka $8$ ($S^1\vee S^1$). Latihan: pangkas pohon rentang pada graf roda $W_4$.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik visualisasi tercepat Hatcher.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Heuristik menghitung lubang 1D (rank bebas / Betti-1)</em>, subbab ini membangun landasan langsung menuju <em>Uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menguncupkan lingkaran $S^1$ seolah-olah kontraksibel.</p>

  </details>

  <details>
  <summary><h3>C. Uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal</h3></summary>

  <p><strong>Catatan:</strong> Menolak kesamaan tipe sedini mungkin dalam kerangka Menaksir tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menolak kesamaan tipe sedini mungkin lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks urutan saringan invarian termurah tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa berurutan: apakah jumlah komponen $\pi_0$ sama? Apakah $\pi_1$ sama (trivial, abelian, tak abelian)? Apakah $\chi$ sama?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berhenti segera begitu satu invarian berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2$ ($\chi=2$) vs $T^2$ ($\chi=0$) langsung terpisah; $T^2$ ($\pi_1$ abelian) vs $S^1\vee S^1$ ($\pi_1$ tak abelian) langsung terpisah. Latihan: pisahkan $S^1, S^2, T^2, \mathbb{R}P^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Urutan saringan invarian termurah.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengidentifikasi bagian kontraksibel untuk dipangkas</em>, subbab ini membangun landasan langsung menuju <em>Menaksir efek membuang satu titik dari n-manifold tertutup</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung grup homologi tinggi sebelum mengecek $\pi_0$ dan $\chi$.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir efek membuang satu titik dari n-manifold tertutup</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan struktur seluler satu sel-n atas dalam kerangka Menaksir tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan struktur seluler satu sel-n atas dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep menaksir efek membuang satu titik dari n-manifold tertutup beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan menaksir efek membuang satu titik dari n-manifold tertutup dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks trik cepat luar biasa untuk permukaan berlubang tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membuang satu titik dari permukaan tertutup ($T^2, K, \mathbb{R}P^2$) selalu meruntuhkan sel-2 menjadi kerangka-1!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus $1$ dari karakteristik Euler dan nyatakan ruang tersisa sebagai baji $1 - \chi$ lingkaran (untuk permukaan kompak terhubung selain $S^2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^2\setminus\{p\}\cong\mathbb{R}^2\simeq\{*\}$; $T^2\setminus\{p\}\simeq S^1\vee S^1$; $\mathbb{R}P^2\setminus\{p\}\simeq S^1$. Latihan: taksir tipe homotopi permukaan genus-$2$ dikurangi satu titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Trik cepat luar biasa untuk permukaan berlubang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Uji cepat pemisahan lewat pi_0 dan pi_1 yang sudah dikenal</em>, subbab ini membangun landasan langsung menuju <em>Kapan taksiran gagal dan perlu bukti CW/homotopi formal</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $\bigvee_{1-\chi} S^1$ untuk $S^2$ tanpa mengecek kasus $1-2=-1$ ($S^2\setminus\{p\}$ adalah titik!).</p>

  </details>

  <details>
  <summary><h3>E. Kapan taksiran gagal dan perlu bukti CW/homotopi formal</h3></summary>

  <p><strong>Catatan:</strong> Waspada pada ruang patologis dan non-CW dalam kerangka Menaksir tipe homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Waspada pada ruang patologis dan non-CW sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep kapan taksiran gagal dan perlu bukti cw/homotopi formal beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan kapan taksiran gagal dan perlu bukti cw/homotopi formal dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks batas aman penggunaan heuristik visual tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik pemangkasan dan penguncupan aman pada kompleks CW berhingga, namun rawan menipu pada anting Hawaii (<em>Hawaiian earring</em>) atau ruang sisir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konfirmasi apakah ruang memiliki struktur CW atau lokal terhubung sederhana sebelum memakai heuristik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anting Hawaii tampak seperti baji tak hingga lingkaran, tetapi gagal lokal terhubung sederhana di titik asal sehingga <em>tidak</em> bertipe homotopi sama dengannya! Latihan: bedakan anting Hawaii dari $\bigvee_{n=1}^\infty S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas aman penggunaan heuristik visual.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menaksir efek membuang satu titik dari n-manifold tertutup</em>, subbab ini membangun landasan langsung menuju <em>Funktorisitas dari Top ke hTop dan ke Grup</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan anting Hawaii dengan baji terhitung lingkaran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Homotopi dan invarian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Homotopi dan invarian secara runtut melalui: Funktorisitas dari Top ke hTop dan ke Grup, Mengaitkan Buku 24 ke Grup Fundamental (Buku 25), Teorema Whitehead sekilas (jembatan ke homotopi tinggi), Perbedaan tipe homotopi vs tipe homeomorfisma pada manifold, Batas cakupan ke Buku 25 dan Aljabar. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Funktorisitas dari Top ke hTop dan ke Grup</h3></summary>

  <p><strong>Catatan:</strong> Mengapa kesetaraan homotopi menginduksi isomorfisma grup dalam kerangka Homotopi dan invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengapa kesetaraan homotopi menginduksi isomorfisma grup dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep funktorisitas dari top ke htop dan ke grup beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan funktorisitas dari top ke htop dan ke grup dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks landasan aljabar seluruh topologi aljabar tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap funktor invarian homotopi $F:\mathbf{hTop}\to\mathbf{Grp}$ mengubah invers dua sisi $([f],[g])$ menjadi pasangan isomorfisma $(F(f), F(g))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat $F(g\circ f)=F(g)\circ F(f)=\mathrm{id}_{F(X)}$ dan $F(f\circ g)=\mathrm{id}_{F(Y)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $X\simeq Y$, maka $\pi_1(X)\cong\pi_1(Y)$ dan $H_k(X)\cong H_k(Y)$ untuk semua $k$. Latihan: buktikan $F(\text{kontraksibel})$ isomorfik ke $F(\{*\})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Landasan aljabar seluruh topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kapan taksiran gagal dan perlu bukti CW/homotopi formal</em>, subbab ini membangun landasan langsung menuju <em>Mengaitkan Buku 24 ke Grup Fundamental (Buku 25)</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa funktor $\pi_1$ memerlukan pasangan berpangkalan $(X,x_0)$.</p>

  </details>

  <details>
  <summary><h3>B. Mengaitkan Buku 24 ke Grup Fundamental (Buku 25)</h3></summary>

  <p><strong>Catatan:</strong> Persiapan langsung definisi pi_1 sebagai kelas homotopi loop dalam kerangka Homotopi dan invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Persiapan langsung definisi pi_1 sebagai kelas homotopi loop serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep mengaitkan buku 24 ke grup fundamental (buku 25) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan mengaitkan buku 24 ke grup fundamental (buku 25) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks penghubung organik ke buku 25 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 24 menyediakan dua mesin utama Buku 25: homotopi lintasan rel $\{0,1\}$ (Bab 2B) dan invariansi $\pi_1$ di bawah deformasi-retraksi (Bab 7B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum bahwa $\pi_1(X,x_0)$ tak lain adalah himpunan kelas homotopi bertitik dasar $[(S^1,1),(X,x_0)]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan $\pi_1(\mathbb{R}^2\setminus\{0\})\cong\pi_1(S^1)$ cukup merujuk deformasi radial Bab 5C! Latihan: sebutkan dua teorema Buku 24 yang langsung dipakai menghitung $\pi_1(T^2\setminus\{p\})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghubung organik ke Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Funktorisitas dari Top ke hTop dan ke Grup</em>, subbab ini membangun landasan langsung menuju <em>Teorema Whitehead sekilas (jembatan ke homotopi tinggi)</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung $\pi_1$ langsung tanpa meruntuhkan ruang terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Whitehead sekilas (jembatan ke homotopi tinggi)</h3></summary>

  <p><strong>Catatan:</strong> Peran kesetaraan homotopi lemah pada kompleks CW dalam kerangka Homotopi dan invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Peran kesetaraan homotopi lemah pada kompleks CW serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep teorema whitehead sekilas (jembatan ke homotopi tinggi) beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan teorema whitehead sekilas (jembatan ke homotopi tinggi) dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks wawasan lanjutan ke homotopi orde tinggi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika peta $f:X\to Y$ antar kompleks CW menginduksi isomorfisma pada <em>seluruh</em> grup homotopi $\pi_n$ ($n\ge 0$), maka $f$ adalah kesetaraan homotopi sejati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat batasnya: untuk ruang umum non-CW, kesetaraan homotopi lemah tidak selalu menjamin kesetaraan homotopi sejati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kompleks CW terhubung sederhana dengan semua $\pi_n=0$, Whitehead langsung menjamin ruang tersebut kontraksibel! Latihan: sebutkan mengapa syarat $n\ge 0$ semua perlu.</p>

  <h4>Batas Cakupan</h4>
  <p>Wawasan lanjutan ke homotopi orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengaitkan Buku 24 ke Grup Fundamental (Buku 25)</em>, subbab ini membangun landasan langsung menuju <em>Perbedaan tipe homotopi vs tipe homeomorfisma pada manifold</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan teorema Whitehead berlaku untuk ruang metrik umum tanpa syarat CW.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan tipe homotopi vs tipe homeomorfisma pada manifold</h3></summary>

  <p><strong>Catatan:</strong> Contoh ruang lensa dan produk dengan R dalam kerangka Homotopi dan invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Contoh ruang lensa dan produk dengan R lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep perbedaan tipe homotopi vs tipe homeomorfisma pada manifold beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan perbedaan tipe homotopi vs tipe homeomorfisma pada manifold dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks batas filosofis invarian homotopi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski $\mathbb{R}\times S^1$ dan $S^1$ bertipe sama, keduanya berbeda dimensi. Pada dimensi sama, terdapat pula ruang lensa $L(7,1)$ dan $L(7,2)$ yang <em>bertipe homotopi sama</em> namun <em>tidak homeomorfis</em>!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan keduanya secara tegas agar tidak melampaui kekuatan invarian homotopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invarian homotopi saja tidak bisa membedakan $L(7,1)$ dari $L(7,2)$; diperlukan torsi Reidemeister atau pengklasifikasi PL. Latihan: sebutkan pasangan berdimensi sama lainnya yang bertipe homotopi sama tapi tak homeomorfis.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas filosofis invarian homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema Whitehead sekilas (jembatan ke homotopi tinggi)</em>, subbab ini membangun landasan langsung menuju <em>Batas cakupan ke Buku 25 dan Aljabar</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira untuk manifold berdimensi sama, $X\simeq Y \iff X\cong Y$.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan ke Buku 25 dan Aljabar</h3></summary>

  <p><strong>Catatan:</strong> Posisi Buku 24 dalam arsitektur cabang Topologi dalam kerangka Homotopi dan invarian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Posisi Buku 24 dalam arsitektur cabang Topologi dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep batas cakupan ke buku 25 dan aljabar beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan batas cakupan ke buku 25 dan aljabar dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks penegasan batas antar-buku tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 24 berhenti pada homotopi dasar, tipe homotopi, retraksi, dan HEP; konstruksi grup dasar $\pi_1$, van Kampen, serta ruang berkover dibahas di Buku 25–28.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan teori grup dari cabang Aljabar Buku 12–16 hanya sebagai alat pendukung saat menyebut isomorfisma $\mathbb{Z}, \mathbb{Z}^2, F_2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membedakan $S^1$ dari $D^2$ di Buku 24 bertumpu pada sifat ketiadaan retraksi dan invariansi homotopi. Latihan: identifikasi buku lanjutan untuk menghitung $\pi_1(\mathbb{R}P^2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penegasan batas antar-buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Perbedaan tipe homotopi vs tipe homeomorfisma pada manifold</em>, subbab ini membangun landasan langsung menuju <em>Definisi cincin (annulus) A = {1 <= ||x|| <= 2} dan versi buka</em>. <em>Sumber:</em> May, J. P. (1999), <em>A Concise Course in Algebraic Topology</em>, University of Chicago Press (<a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat jauh ke barisan eksak panjang homotopi tinggi di luar cakupan buku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus tipe homotopi cincin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus tipe homotopi cincin secara runtut melalui: Definisi cincin (annulus) A = {1 <= ||x|| <= 2} dan versi buka, Konstruksi deformasi-retraksi radial eksplisit ke S^1, Membuktikan kesetaraan homotopi A_c ~ A_b ~ S^1 ~ R^2\{0}, Perbandingan cincin A_c dengan pita Mobius M, Analisis cincin dengan satu atau dua lubang tambahan, Laporan audit final kajian kasus cincin. Seluruh definisi, contoh, dan batas teorema merujuk Hatcher (2002), Munkres (2000), dan May (1999).</p>

  <details>
  <summary><h3>A. Definisi cincin (annulus) A = {1 <= ||x|| <= 2} dan versi buka</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan annulus tutup, buka, dan bidang berlubang dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan annulus tutup, buka, dan bidang berlubang sehingga siap dipakai langsung sebagai landasan grup fundamental di Buku 25.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep definisi cincin (annulus) a = {1 <= ||x|| <= 2} dan versi buka beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan definisi cincin (annulus) a = {1 <= ||x|| <= 2} dan versi buka dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks spesifikasi kajian kasus cincin tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baik cincin tutup $A_c=\{1\le\|x\|\le 2\}$, cincin buka $A_b=\{1<\|x\|<2\}$, maupun $\mathbb{R}^2\setminus\{0\}$ ketiganya bertipe homotopi $S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan masing-masing memuat $S^1$ (atau salinannya $r=1.5$) dan menyusut secara radial padanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gunakan lingkaran tengah $C_{1.5}=\{\|x\|=1.5\}$ agar sekaligus bekerja untuk $A_c$ maupun $A_b$! Latihan: mengapa $A_c\not\cong A_b$.</p>

  <h4>Batas Cakupan</h4>
  <p>Spesifikasi kajian kasus cincin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Batas cakupan ke Buku 25 dan Aljabar</em>, subbab ini membangun landasan langsung menuju <em>Konstruksi deformasi-retraksi radial eksplisit ke S^1</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan cincin tutup (kompak) dan cincin buka (tak kompak) secara homeomorfisma.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi deformasi-retraksi radial eksplisit ke S^1</h3></summary>

  <p><strong>Catatan:</strong> Verifikasi kontinu, batas waktu, dan sifat menahan S^1 dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Verifikasi kontinu, batas waktu, dan sifat menahan S^1 dengan argumentasi topologi aljabar dasar yang presisi dan terukur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep konstruksi deformasi-retraksi radial eksplisit ke s^1 beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan konstruksi deformasi-retraksi radial eksplisit ke s^1 dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks bukti penuh deformasi-retraksi cincin tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan $H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ untuk $x\in A_c, t\in[0,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa norm $\|H(x,t)\|=(1-t)\|x\|+t$: karena $1\le\|x\|\le 2$, rata-rata tertimbang selalu di $[1,2]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $x=(2,0)$ dan $t=0.5$, $H(x,0.5)=(1.5,0)\in A_c$; di $x=(1,0)$, $H(x,t)=(1,0)$ untuk seluruh $t$. Latihan: sesuaikan rumus untuk cincin $\{a\le\|x\|\le b\}$ ke lingkaran jari-jari $c\in[a,b]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh deformasi-retraksi cincin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi cincin (annulus) A = {1 <= ||x|| <= 2} dan versi buka</em>, subbab ini membangun landasan langsung menuju <em>Membuktikan kesetaraan homotopi A_c ~ A_b ~ S^1 ~ R^2\{0}</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa citra $H(x,t)$ tidak keluar dari $[1,2]$.</p>

  </details>

  <details>
  <summary><h3>C. Membuktikan kesetaraan homotopi A_c ~ A_b ~ S^1 ~ R^2\{0}</h3></summary>

  <p><strong>Catatan:</strong> Merangkai transitivitas dan membedakan homeomorfismanya dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkai transitivitas dan membedakan homeomorfismanya serta menghindari jebakan umum pada ruang berlubang dan non-HEP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep membuktikan kesetaraan homotopi a_c ~ a_b ~ s^1 ~ r^2\{0} beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan membuktikan kesetaraan homotopi a_c ~ a_b ~ s^1 ~ r^2\{0} dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks perbandingan menyeluruh empat varian cincin tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $S^1\hookrightarrow A_c$, $S^1\hookrightarrow \mathbb{R}^2\setminus\{0\}$, dan $C_{1.5}\hookrightarrow A_b$ semuanya deformasi-retraksi, transitivitas Bab 4C menyamakan seluruh empat ruang!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas diagram bintang menuju $S^1$ beserta sifat homeomorfisma vs tak homeomorfisma di antara mereka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A_b\cong S^1\times(1,2)\cong S^1\times\mathbb{R}\cong\mathbb{R}^2\setminus\{0\}$, sedangkan $A_c\cong S^1\times[1,2]$ kompak (tidak homeomorfis dengan tiga lainnya!). Latihan: buktikan $A_b\cong\mathbb{R}^2\setminus\{0\}$ lewat $\ln$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan menyeluruh empat varian cincin.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Konstruksi deformasi-retraksi radial eksplisit ke S^1</em>, subbab ini membangun landasan langsung menuju <em>Perbandingan cincin A_c dengan pita Mobius M</em>. <em>Sumber:</em> Munkres, J. R. (2000), <em>Topology</em>, ed. ke-2, &sect;51 &amp; &sect;58, Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $A_c$ dan $A_b$ tidak mungkin bertipe homotopi sama karena satu tutup satu buka.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan cincin A_c dengan pita Mobius M</h3></summary>

  <p><strong>Catatan:</strong> Kedua ruang bertipe S^1 namun berbeda orientabilitas dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kedua ruang bertipe S^1 namun berbeda orientabilitas serta membedakannya secara tegas dari homeomorfisma penuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep perbandingan cincin a_c dengan pita mobius m beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan perbandingan cincin a_c dengan pita mobius m dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks perbandingan klasik yang memperkaya intuisi tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baik $A_c\cong S^1\times[0,1]$ maupun pita Möbius $M$ berdeformasi-retraksi kuat ke lingkaran inti $S^1$, sehingga $A_c\simeq M$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan keduanya secara topologis melalui jumlah komponen batas: $\partial A_c = S^1\sqcup S^1$ ($2$ komponen), sedangkan $\partial M = S^1$ ($1$ komponen)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cincin dan pita Möbius membuktikan batas dan orientabilitas bukan invarian homotopi. Latihan: hitung $\chi(A_c)$ dan $\chi(M)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan klasik yang memperkaya intuisi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Membuktikan kesetaraan homotopi A_c ~ A_b ~ S^1 ~ R^2\{0}</em>, subbab ini membangun landasan langsung menuju <em>Analisis cincin dengan satu atau dua lubang tambahan</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $A_c\cong M$ hanya karena keduanya 2-manifold berbatas dengan $\pi_1=\mathbb{Z}$.</p>

  </details>

  <details>
  <summary><h3>E. Analisis cincin dengan satu atau dua lubang tambahan</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan tipe homotopi ke baji S^1 v S^1 dan S^1 v S^1 v S^1 dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan tipe homotopi ke baji S^1 v S^1 dan S^1 v S^1 v S^1 lengkap dengan pemeriksaan seluruh domain dan kekontinuan bersama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep analisis cincin dengan satu atau dua lubang tambahan beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan analisis cincin dengan satu atau dua lubang tambahan dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks generalisasi cincin berlubang tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membuang $k$ titik interior dari cincin $A_c$ setara dengan membuang $k+1$ titik dari cakram $D^2$, sehingga bertipe $\bigvee_{k+1} S^1$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus Hatcher / Euler: $A_c\setminus\{p\}$ berdeformasi ke angka $8$ ($S^1\vee S^1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuang $2$ titik dari $A_c$ menghasilkan baji $3$ lingkaran dengan $\chi = -2$. Latihan: tentukan tipe homotopi bila titik $p$ yang dibuang berada di batas luar cincin (bukan di interior!).</p>

  <h4>Batas Cakupan</h4>
  <p>Generalisasi cincin berlubang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Perbandingan cincin A_c dengan pita Mobius M</em>, subbab ini membangun landasan langsung menuju <em>Laporan audit final kajian kasus cincin</em>. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira membuang titik di <em>batas luar</em> cincin menaikkan jumlah loop (tidak — tetap $S^1$!).</p>

  </details>

  <details>
  <summary><h3>F. Laporan audit final kajian kasus cincin</h3></summary>

  <p><strong>Catatan:</strong> Checklist lengkap verifikasi kesetaraan tipe homotopi dalam kerangka Kajian kasus tipe homotopi cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Checklist lengkap verifikasi kesetaraan tipe homotopi dan memverifikasinya pada contoh ruang maupun contoh penyangkal Hatcher.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Inti konsep laporan audit final kajian kasus cincin beserta posisi teoretisnya dalam bab.</li><li>Kerangka formal dan operasional: mengaitkan gagasan laporan audit final kajian kasus cincin dengan prosedur verifikasi yang terukur.</li><li>Batasan pembahasan difokuskan pada konteks sintesis penutup seluruh buku 24 tanpa melebar ke cabang lanjutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima bukti wajib: (1) definisi inklusi $i$ dan retraksi $r$; (2) bukti $r\circ i=\mathrm{id}$; (3) homotopi eksplisit $H$ tetap di domain; (4) kekontinuan dan batas waktu; (5) perbandingan invarian ($\pi_0,\pi_1,\chi$) dan sifat non-homotopi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan seluruh temuan dalam satu ringkasan padat yang siap direplikasi untuk ruang lain seperti torus berlubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk cincin $A_c$: $\pi_0=1, \pi_1=\mathbb{Z}, \chi=0$, kompak, $2$ komponen batas, orientabel, setara $S^1$. Latihan: tulis laporan audit serupa untuk silinder $S^1\times\mathbb{R}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis penutup seluruh Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum seluruh alur pembahasan setelah <em>Analisis cincin dengan satu atau dua lubang tambahan</em> sebagai jembatan ke buku berikutnya. <em>Sumber:</em> Hatcher, A. (2002), <em>Algebraic Topology</em>, Bab 0, Cambridge University Press (<a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembuktian bahwa $H(x,t)$ berada di dalam domain sepanjang $t\in[0,1]$.</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 0). Cambridge University Press. <a href="https://people.dm.unipi.it/benedett/HATCHER.pdf">dm.unipi.it</a>.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed., &sect;51 &amp; &sect;58). Prentice Hall.</li>
  <li>May, J. P. (1999). <em>A Concise Course in Algebraic Topology</em>. University of Chicago Press. <a href="https://www.math.uchicago.edu/~may/CONCISE/ConciseRevised.pdf">math.uchicago.edu</a>.</li>
  <li>Wikipedia. <em>Homotopy extension property</em>. <a href="https://en.wikipedia.org/wiki/Homotopy_extension_property">en.wikipedia.org</a>.</li>
  <li>Johns Hopkins Univ. notes. <em>The Homotopy Extension Property</em>. <a href="https://math.jhu.edu/~jmb/note/hep.pdf">math.jhu.edu</a>.</li>
</ul>
