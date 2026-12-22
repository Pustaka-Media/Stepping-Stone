<h1>Grup Pokok: Konstruksi dan Komputasi Dasar</h1>

<h2>Daftar Bab Buku 25</h2>

<p><strong>Batas Cakupan:</strong> konstruksi lintasan dan gelung berpangkal, homotopi lintasan relatif ujung, operasi gabung gelung, aksioma grup pokok, unsur identitas dan invers, grup pokok lingkaran melalui peta eksponensial dan pengangkatan, ruang kontraktibel, teorema hasil kali berhingga, sifat funktorial homomorfisma terinduksi, kebebasan pilihan titik pangkal, tabel grup pokok ruang baku, kesalahan umum, latihan komputasi, soal cerita bilangan lilitan, invariansi tipe homotopi, aplikasi (Teorema Dasar Aljabar dan Brouwer 2D), serta kajian kasus torus. Pembuktian umum Teorema Seifert–van Kampen dan klasifikasi umum ruang berkover dibahas di buku berikutnya.</p>

<p><strong>Rujukan Utama:</strong> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1). Cambridge University Press; Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51, §52, §54, §58, §60). Prentice Hall; Math3ma (2015). <em>The Fundamental Group of the Circle, Part 1</em>.</p>

<details>
<summary><h2>Bab 1: Gagasan gelung dan pangkal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Gagasan gelung dan pangkal secara runtut melalui: Lintasan dan gelung pada ruang topologis, Peran titik pangkal x0, Gelung konstan dan lintasan balik, Keterhubungan lintasan dan komponen, Reparameterisasi lintasan. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Lintasan dan gelung pada ruang topologis</h3></summary>

  <p><strong>Catatan:</strong> Memahami definisi lintasan kontinu dan gelung berbasis satu titik pangkal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami definisi lintasan kontinu dan gelung berbasis satu titik pangkal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Lintasan di ruang $X$ ialah peta kontinu $\gamma:[0,1]\to X$; ia menjadi gelung berpangkal di $x_0$ bila $\gamma(0)=\gamma(1)=x_0$.</li><li>Periksa kekontinuan $\gamma$ pada seluruh interval tertutup $[0,1]$, lalu verifikasi kesamaan kedua ujung $\gamma(0)=\gamma(1)=x_0$.</li><li>$\gamma(s)=(\cos 2\pi s,\sin 2\pi s)$ pada $S^1$ adalah gelung di $(1,0)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan di ruang $X$ ialah peta kontinu $\gamma:[0,1]\to X$; ia menjadi gelung berpangkal di $x_0$ bila $\gamma(0)=\gamma(1)=x_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kekontinuan $\gamma$ pada seluruh interval tertutup $[0,1]$, lalu verifikasi kesamaan kedua ujung $\gamma(0)=\gamma(1)=x_0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\gamma(s)=(\cos 2\pi s,\sin 2\pi s)$ pada $S^1$ adalah gelung di $(1,0)$. Latihan: uji $\alpha(s)=(\cos\pi s,\sin\pi s)$; kunci singkat: bukan gelung karena $\alpha(0)=(1,0)\neq(-1,0)=\alpha(1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Gelung sebagai peta berparameter; belum mengelompokkan kelas homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan konseptual yang langsung dilanjutkan oleh pembahasan <em>Peran titik pangkal x0</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva tertutup tanpa informasi arah dan kecepatan sebagai gelung yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Peran titik pangkal x0</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa titik pangkal $x_0$ wajib dikunci saat mendefinisikan gelung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa titik pangkal $x_0$ wajib dikunci saat mendefinisikan gelung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang berpangkal $(X,x_0)$ memasangkan ruang topologis $X$ dengan satu titik tetap $x_0\in X$ sebagai tempat mulai dan berakhir semua gelung.</li><li>Tentukan pasangan $(X,x_0)$, lalu batasi koleksi peta hanya pada $\{\gamma\in C([0,1],X):\gamma(0)=\gamma(1)=x_0\}$.</li><li>pada graf angka delapan $S^1\vee S^1$, titik simpul pusat alami sebagai $x_0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang berpangkal $(X,x_0)$ memasangkan ruang topologis $X$ dengan satu titik tetap $x_0\in X$ sebagai tempat mulai dan berakhir semua gelung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan pasangan $(X,x_0)$, lalu batasi koleksi peta hanya pada $\{\gamma\in C([0,1],X):\gamma(0)=\gamma(1)=x_0\}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf angka delapan $S^1\vee S^1$, titik simpul pusat alami sebagai $x_0$. Latihan: mengapa dua gelung di titik pangkal berbeda tak langsung dapat disambung? Kunci singkat: ujung pertama tak berimpit dengan awal kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi titik pangkal; kebebasan pilihan pangkal di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Lintasan dan gelung pada ruang topologis</em>, subbab ini membangun landasan langsung menuju <em>Gelung konstan dan lintasan balik</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur gelung berpangkal $x_0$ dengan gelung bebas tanpa titik acuan.</p>

  </details>

  <details>
  <summary><h3>C. Gelung konstan dan lintasan balik</h3></summary>

  <p><strong>Catatan:</strong> Mengonstruksi gelung konstan $c_{x_0}$ serta lintasan balik $\overline{\gamma}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi gelung konstan $c_{x_0}$ serta lintasan balik $\overline{\gamma}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Gelung konstan memenuhi $c_{x_0}(s)=x_0$ untuk semua $s\in[0,1]$, sedangkan lintasan balik didefinisikan oleh $\overline{\gamma}(s)=\gamma(1-s)$.</li><li>Balik orientasi parameter lewat substitusi $s\mapsto 1-s$ tanpa mengubah himpunan bayangan geometris lintasan.</li><li>kebalikan gelung $\gamma(s)=e^{2\pi i s}$ di $S^1$ ialah $\overline{\gamma}(s)=e^{-2\pi i s}$ berarah searah jarum jam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gelung konstan memenuhi $c_{x_0}(s)=x_0$ untuk semua $s\in[0,1]$, sedangkan lintasan balik didefinisikan oleh $\overline{\gamma}(s)=\gamma(1-s)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Balik orientasi parameter lewat substitusi $s\mapsto 1-s$ tanpa mengubah himpunan bayangan geometris lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebalikan gelung $\gamma(s)=e^{2\pi i s}$ di $S^1$ ialah $\overline{\gamma}(s)=e^{-2\pi i s}$ berarah searah jarum jam. Latihan: hitung $\overline{\overline{\gamma}}(s)$; kunci singkat: $\gamma(1-(1-s))=\gamma(s)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi dasar aljabar lintasan; sifat identitas dan invers di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peran titik pangkal x0</em>, subbab ini membangun landasan langsung menuju <em>Keterhubungan lintasan dan komponen</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis lintasan balik sebagai $-\gamma$ pada ruang umum yang tidak linear.</p>

  </details>

  <details>
  <summary><h3>D. Keterhubungan lintasan dan komponen</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan keberadaan lintasan antar titik dengan partisi komponen lintasan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan keberadaan lintasan antar titik dengan partisi komponen lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang $X$ terhubung lintasan bila untuk tiap $x,y\in X$ ada lintasan kontinu $\gamma$ dengan $\gamma(0)=x$ dan $\gamma(1)=y$.</li><li>Gunakan relasi ekivalensi $x\sim y$ jika ada lintasan dari $x$ ke $y$ untuk mempartisi $X$ menjadi komponen-komponen lintasan.</li><li>$\mathbb{R}^2\setminus\{0\}$ terhubung lintasan karena dua titik dapat dihubungkan melalui busur atau segmen patah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X$ terhubung lintasan bila untuk tiap $x,y\in X$ ada lintasan kontinu $\gamma$ dengan $\gamma(0)=x$ dan $\gamma(1)=y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan relasi ekivalensi $x\sim y$ jika ada lintasan dari $x$ ke $y$ untuk mempartisi $X$ menjadi komponen-komponen lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus\{0\}$ terhubung lintasan karena dua titik dapat dihubungkan melalui busur atau segmen patah. Latihan: sebut komponen lintasan $\mathbb{R}\setminus\{0\}$; kunci singkat: $(-\infty,0)$ dan $(0,\infty)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Peran komponen lintasan untuk $\pi_1(X,x_0)$; kurva pengisi ruang tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Gelung konstan dan lintasan balik</em>, subbab ini membangun landasan langsung menuju <em>Reparameterisasi lintasan</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang terhubung pasti terhubung lintasan (kontra-contoh: kurva sinus topolog).</p>

  </details>

  <details>
  <summary><h3>E. Reparameterisasi lintasan</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua gelung yang hanya berbeda kecepatan penelusuran parameter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan dua gelung yang hanya berbeda kecepatan penelusuran parameter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Reparameterisasi lintasan $\gamma$ adalah komposisi $\gamma\circ\varphi$ dengan peta kontinu $\varphi:[0,1]\to[0,1]$ memenuhi $\varphi(0)=0$ dan $\varphi(1)=1$.</li><li>Susun homotopi linear parameter $\Phi(s,t)=(1-t)s+t\varphi(s)$ di dalam $[0,1]$ lalu komposisikan dengan $\gamma$.</li><li>$\varphi(s)=s^2$ mempercepat penelusuran paruh akhir lingkaran $S^1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reparameterisasi lintasan $\gamma$ adalah komposisi $\gamma\circ\varphi$ dengan peta kontinu $\varphi:[0,1]\to[0,1]$ memenuhi $\varphi(0)=0$ dan $\varphi(1)=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun homotopi linear parameter $\Phi(s,t)=(1-t)s+t\varphi(s)$ di dalam $[0,1]$ lalu komposisikan dengan $\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\varphi(s)=s^2$ mempercepat penelusuran paruh akhir lingkaran $S^1$. Latihan: cek $\Phi(0,t)$ dan $\Phi(1,t)$; kunci singkat: selalu $0$ dan $1$ sehingga titik ujung tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Reparameterisasi ujung-tetap; belum membahas teori kurva halus diferensial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keterhubungan lintasan dan komponen</em>, subbab ini membangun landasan langsung menuju <em>Definisi homotopi lintasan relatif ujung</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut $\varphi$ harus bijektif atau diferensiabel agar homotopi lintasan berlaku.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Homotopi gelung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Homotopi gelung secara runtut melalui: Definisi homotopi lintasan relatif ujung, Sifat relasi ekivalensi, Kelas homotopi gelung [gamma], Homotopi garis lurus di ruang bintang, Beda homotopi bebas dan ujung-tetap. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Definisi homotopi lintasan relatif ujung</h3></summary>

  <p><strong>Catatan:</strong> Memformalkan kesetaraan deformasi dua lintasan dengan kedua titik ujung terkunci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memformalkan kesetaraan deformasi dua lintasan dengan kedua titik ujung terkunci.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua lintasan $\gamma_0,\gamma_1$ dari $x_0$ ke $x_1$ homotopik lintasan ($\gamma_0\simeq_p\gamma_1$) bila ada $H:I\times I\to X$ kontinu dengan $H(s,0)=\gamma_0(s)$, $H(s,1)=\gamma_1(s)$, serta $H(0,t)=x_0$ dan $H(1,t)=x_1$.</li><li>Verifikasi keempat syarat batas pada tepi persegi satuan $I\times I$ serta kekontinuan bersama $H$ pada $(s,t)$.</li><li>di ruang konveks $C\subset\mathbb{R}^n$, $H(s,t)=(1-t)\gamma_0(s)+t\gamma_1(s)$ mengunci kedua ujung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua lintasan $\gamma_0,\gamma_1$ dari $x_0$ ke $x_1$ homotopik lintasan ($\gamma_0\simeq_p\gamma_1$) bila ada $H:I\times I\to X$ kontinu dengan $H(s,0)=\gamma_0(s)$, $H(s,1)=\gamma_1(s)$, serta $H(0,t)=x_0$ dan $H(1,t)=x_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keempat syarat batas pada tepi persegi satuan $I\times I$ serta kekontinuan bersama $H$ pada $(s,t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ruang konveks $C\subset\mathbb{R}^n$, $H(s,t)=(1-t)\gamma_0(s)+t\gamma_1(s)$ mengunci kedua ujung. Latihan: cek $H(0,t)$ untuk rumus garis lurus; kunci singkat: $(1-t)x_0+tx_0=x_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Homotopi relatif $\{0,1\}$; homotopi bebas tanpa mengunci ujung dibedakan di subbab E.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Reparameterisasi lintasan</em>, subbab ini membangun landasan langsung menuju <em>Sifat relasi ekivalensi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan syarat $H(0,t)=x_0$ dan $H(1,t)=x_1$ pada deformasi gelung.</p>

  </details>

  <details>
  <summary><h3>B. Sifat relasi ekivalensi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan homotopi lintasan bersifat refleksif, simetris, dan transitif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan homotopi lintasan bersifat refleksif, simetris, dan transitif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Relasi $\simeq_p$ pada himpunan lintasan berujung sama membentuk relasi ekivalensi lewat $H(s,t)=\gamma(s)$, pembalikan $H(s,1-t)$, dan penempelan paruh waktu.</li><li>Untuk transitivitas, susun $H(s,t)=F(s,2t)$ pada $t\in[0,1/2]$ dan $G(s,2t-1)$ pada $t\in[1/2,1]$, lalu terapkan lema penempelan.</li><li>lema penempelan menjamin kekontinuan karena kedua domain tutup beririsan di $I\times\{1/2\}$ tempat $F(s,1)=\gamma_1(s)=G(s,0)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi $\simeq_p$ pada himpunan lintasan berujung sama membentuk relasi ekivalensi lewat $H(s,t)=\gamma(s)$, pembalikan $H(s,1-t)$, dan penempelan paruh waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk transitivitas, susun $H(s,t)=F(s,2t)$ pada $t\in[0,1/2]$ dan $G(s,2t-1)$ pada $t\in[1/2,1]$, lalu terapkan lema penempelan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lema penempelan menjamin kekontinuan karena kedua domain tutup beririsan di $I\times\{1/2\}$ tempat $F(s,1)=\gamma_1(s)=G(s,0)$. Latihan: tulis homotopi simetris dari $\gamma_1$ ke $\gamma_0$; kunci singkat: $\overline{H}(s,t)=H(s,1-t)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap lema penempelan dan relasi ekivalensi pada $I\times I$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi homotopi lintasan relatif ujung</em>, subbab ini membangun landasan langsung menuju <em>Kelas homotopi gelung [gamma]</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan transitivitas tanpa memeriksa kesesuaian nilai pada garis $t=1/2$.</p>

  </details>

  <details>
  <summary><h3>C. Kelas homotopi gelung [gamma]</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan gelung yang dapat saling dideformasi ke dalam satu kelas ekivalensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelompokkan gelung yang dapat saling dideformasi ke dalam satu kelas ekivalensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kelas homotopi $[\gamma]$ berisi semua gelung berpangkal di $x_0$ yang homotopik lintasan dengan $\gamma$.</li><li>Pilih satu perwakilan sederhana $\gamma$ untuk menghitung sifat kelas $[\gamma]$, dan pastikan operasi tak bergantung pilihan perwakilan.</li><li>pada $\mathbb{R}^2$, semua gelung di titik asal terhimpun dalam satu kelas tunggal $[c_0]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas homotopi $[\gamma]$ berisi semua gelung berpangkal di $x_0$ yang homotopik lintasan dengan $\gamma$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu perwakilan sederhana $\gamma$ untuk menghitung sifat kelas $[\gamma]$, dan pastikan operasi tak bergantung pilihan perwakilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\mathbb{R}^2$, semua gelung di titik asal terhimpun dalam satu kelas tunggal $[c_0]$. Latihan: bila $\gamma_1\in[\gamma_0]$, bagaimana hubungan $[\gamma_1]$ dan $[\gamma_0]$? Kunci singkat: $[\gamma_1]=[\gamma_0]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi himpunan kelas ekivalensi; struktur grup baru dibentuk di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat relasi ekivalensi</em>, subbab ini membangun landasan langsung menuju <em>Homotopi garis lurus di ruang bintang</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan objek peta $\gamma$ dengan kelas ekivalensinya $[\gamma]$.</p>

  </details>

  <details>
  <summary><h3>D. Homotopi garis lurus di ruang bintang</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan struktur konveks atau bintang untuk mematikan semua gelung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan struktur konveks atau bintang untuk mematikan semua gelung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang $X\subset\mathbb{R}^n$ berbentuk bintang terhadap $x_0$ bila segmen $(1-t)x+tx_0$ termuat di $X$ untuk tiap $x\in X$ dan $t\in[0,1]$.</li><li>Terapkan $H(s,t)=(1-t)\gamma(s)+tx_0$ untuk mendeformasi setiap gelung berpangkal di $x_0$ ke $c_{x_0}$.</li><li>bidang berlubang setengah-garis $\mathbb{R}^2\setminus(-\infty,0]$ berbentuk bintang terhadap $(1,0)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X\subset\mathbb{R}^n$ berbentuk bintang terhadap $x_0$ bila segmen $(1-t)x+tx_0$ termuat di $X$ untuk tiap $x\in X$ dan $t\in[0,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan $H(s,t)=(1-t)\gamma(s)+tx_0$ untuk mendeformasi setiap gelung berpangkal di $x_0$ ke $c_{x_0}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bidang berlubang setengah-garis $\mathbb{R}^2\setminus(-\infty,0]$ berbentuk bintang terhadap $(1,0)$. Latihan: apakah $S^1$ berbentuk bintang di $\mathbb{R}^2$? Kunci singkat: tidak, segmen antar titik antipodal lewat titik asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi homotopi garis lurus pada himpunan konveks dan bintang di $\mathbb{R}^n$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kelas homotopi gelung [gamma]</em>, subbab ini membangun landasan langsung menuju <em>Beda homotopi bebas dan ujung-tetap</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus kombinasi konveks pada ruang abstrak tanpa struktur vektor.</p>

  </details>

  <details>
  <summary><h3>E. Beda homotopi bebas dan ujung-tetap</h3></summary>

  <p><strong>Catatan:</strong> Membedakan deformasi gelung yang titik pangkalnya boleh bergerak dengan yang terkunci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan deformasi gelung yang titik pangkalnya boleh bergerak dengan yang terkunci.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada homotopi bebas, titik $H(0,t)=H(1,t)$ boleh melintasi jalur di $X$, sedangkan homotopi lintasan menuntut $H(0,t)=H(1,t)=x_0$ konstan.</li><li>Lacak lintasan pangkal $\beta(t)=H(0,t)$: bila $\beta$ tak konstan, kelas homotopi bebas sama tetapi kelas $\pi_1(X,x_0)$ dapat berkonjugasi oleh $[\beta]$.</li><li>pada graf angka delapan $a\vee b$, gelung $aba^{-1}$ bebas-homotopik dengan $b$, namun tidak sama di $\pi_1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada homotopi bebas, titik $H(0,t)=H(1,t)$ boleh melintasi jalur di $X$, sedangkan homotopi lintasan menuntut $H(0,t)=H(1,t)=x_0$ konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak lintasan pangkal $\beta(t)=H(0,t)$: bila $\beta$ tak konstan, kelas homotopi bebas sama tetapi kelas $\pi_1(X,x_0)$ dapat berkonjugasi oleh $[\beta]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf angka delapan $a\vee b$, gelung $aba^{-1}$ bebas-homotopik dengan $b$, namun tidak sama di $\pi_1$. Latihan: apa implikasi homotopi bebas pada grup abelian? Kunci singkat: konjugasi trivial sehingga kelas sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Kontras konseptual bebas versus relatif pangkal; teori konjugasi lengkap di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi garis lurus di ruang bintang</em>, subbab ini membangun landasan langsung menuju <em>Definisi perkalian lintasan alpha * beta</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kelas homotopi bebas selalu identik dengan unsur $\pi_1(X,x_0)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Operasi gabung gelung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi gabung gelung secara runtut melalui: Definisi perkalian lintasan alpha * beta, Keterdefinisi-baikan pada kelas homotopi, Sifat non-komutatif secara umum, Homotopi asosiatif (alpha * beta) * gamma, Diagram kotak parameter I x I. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Definisi perkalian lintasan alpha * beta</h3></summary>

  <p><strong>Catatan:</strong> Mengonstruksi penyambungan dua lintasan berujung serasi dengan laju ganda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi penyambungan dua lintasan berujung serasi dengan laju ganda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk $\alpha$ dari $x_0$ ke $x_1$ dan $\beta$ dari $x_1$ ke $x_2$, hasil sambung $(\alpha*\beta)(s)$ bernilai $\alpha(2s)$ pada $[0,1/2]$ dan $\beta(2s-1)$ pada $[1/2,1]$.</li><li>Pastikan syarat kompatibilitas $\alpha(1)=\beta(0)$, definisikan secara potong-potong, lalu buktikan kekontinuan memakai lema penempelan.</li><li>dua busur setengah lingkaran pada $S^1$ disambung menghasilkan satu putaran penuh $\gamma(s)=e^{2\pi i s}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\alpha$ dari $x_0$ ke $x_1$ dan $\beta$ dari $x_1$ ke $x_2$, hasil sambung $(\alpha*\beta)(s)$ bernilai $\alpha(2s)$ pada $[0,1/2]$ dan $\beta(2s-1)$ pada $[1/2,1]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan syarat kompatibilitas $\alpha(1)=\beta(0)$, definisikan secara potong-potong, lalu buktikan kekontinuan memakai lema penempelan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua busur setengah lingkaran pada $S^1$ disambung menghasilkan satu putaran penuh $\gamma(s)=e^{2\pi i s}$. Latihan: evaluasi $(\alpha*\beta)(1/2)$; kunci singkat: $\alpha(1)=\beta(0)=x_1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi biner pada tingkat peta; belum tentu asosiatif sebelum diambil kelas homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Beda homotopi bebas dan ujung-tetap</em>, subbab ini membangun landasan langsung menuju <em>Keterdefinisi-baikan pada kelas homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengalikan dua lintasan yang ujung pertamanya tidak sama dengan awal keduanya.</p>

  </details>

  <details>
  <summary><h3>B. Keterdefinisi-baikan pada kelas homotopi</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan operasi $[\alpha]\cdot[\beta]=[\alpha*\beta]$ bebas dari pemilihan wakil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan operasi $[\alpha]\cdot[\beta]=[\alpha*\beta]$ bebas dari pemilihan wakil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $\alpha_0\simeq_p\alpha_1$ lewat $F$ dan $\beta_0\simeq_p\beta_1$ lewat $G$, maka $(F*G)(s,t)$ memberikan homotopi lintasan dari $\alpha_0*\beta_0$ ke $\alpha_1*\beta_1$.</li><li>Definisikan $H(s,t)=F(2s,t)$ untuk $s\le 1/2$ dan $G(2s-1,t)$ untuk $s\ge 1/2$, lalu verifikasi kesamaan di garis $s=1/2$.</li><li>di $s=1/2$, $F(1,t)=x_1=G(0,t)$ sehingga dua persegi homotopi menempel mulus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\alpha_0\simeq_p\alpha_1$ lewat $F$ dan $\beta_0\simeq_p\beta_1$ lewat $G$, maka $(F*G)(s,t)$ memberikan homotopi lintasan dari $\alpha_0*\beta_0$ ke $\alpha_1*\beta_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan $H(s,t)=F(2s,t)$ untuk $s\le 1/2$ dan $G(2s-1,t)$ untuk $s\ge 1/2$, lalu verifikasi kesamaan di garis $s=1/2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $s=1/2$, $F(1,t)=x_1=G(0,t)$ sehingga dua persegi homotopi menempel mulus. Latihan: cek batas $H(s,0)$ dan $H(s,1)$; kunci singkat: $\alpha_0*\beta_0$ dan $\alpha_1*\beta_1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti keterdefinisi-baikan perkalian di tingkat kelas ekivalensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi perkalian lintasan alpha * beta</em>, subbab ini membangun landasan langsung menuju <em>Sifat non-komutatif secara umum</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan $[\alpha]\cdot[\beta]$ tanpa memeriksa ketidakbergantungan terhadap wakil.</p>

  </details>

  <details>
  <summary><h3>C. Sifat non-komutatif secara umum</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa urutan penyambungan gelung memengaruhi hasil kelas homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa urutan penyambungan gelung memengaruhi hasil kelas homotopi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Secara umum $\alpha*\beta$ tidak homotopik dengan $\beta*\alpha$, sehingga grup pokok tidak selalu bersifat abelian.</li><li>Bandingkan kata hasil sambung pada ruang berlubang ganda seperti $\mathbb{R}^2\setminus\{p,q\}$ atau $S^1\vee S^1$ lewat jejak mengelilingi tiap lubang.</li><li>mengelilingi lubang kiri lalu kanan berbeda dari kanan lalu kiri pada bidang berlubang dua.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum $\alpha*\beta$ tidak homotopik dengan $\beta*\alpha$, sehingga grup pokok tidak selalu bersifat abelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kata hasil sambung pada ruang berlubang ganda seperti $\mathbb{R}^2\setminus\{p,q\}$ atau $S^1\vee S^1$ lewat jejak mengelilingi tiap lubang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengelilingi lubang kiri lalu kanan berbeda dari kanan lalu kiri pada bidang berlubang dua. Latihan: mengapa $\alpha*\beta$ berbeda dari $\beta*\alpha$ di $S^1\vee S^1$? Kunci singkat: $\pi_1(S^1\vee S^1)\cong F_2$ grup bebas tak abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Peringatan non-komutativitas; kasus khusus abelian dibahas pada torus di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keterdefinisi-baikan pada kelas homotopi</em>, subbab ini membangun landasan langsung menuju <em>Homotopi asosiatif (alpha * beta) * gamma</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan perkalian gelung komutatif seperti penjumlahan bilangan real.</p>

  </details>

  <details>
  <summary><h3>D. Homotopi asosiatif (alpha * beta) * gamma</h3></summary>

  <p><strong>Catatan:</strong> Membangun reparameterisasi persegi untuk membuktikan hukum asosiatif kelas homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun reparameterisasi persegi untuk membuktikan hukum asosiatif kelas homotopi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Meskipun $(\alpha*\beta)*\gamma\neq\alpha*(\beta*\gamma)$ sebagai fungsi, terdapat reparameterisasi linier potong-potong sehingga keduanya homotopik lintasan.</li><li>Bagi interval $s$ di $t=0$ menjadi $[0,1/4],[1/4,1/2],[1/2,1]$ dan di $t=1$ menjadi $[0,1/2],[1/2,3/4],[3/4,1]$, lalu interpolasi garis lurus.</li><li>titik pemisah pertama bergerak sepanjang $s=\frac{1+t}{4}$ dan kedua sepanjang $s=\frac{2+t}{4}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun $(\alpha*\beta)*\gamma\neq\alpha*(\beta*\gamma)$ sebagai fungsi, terdapat reparameterisasi linier potong-potong sehingga keduanya homotopik lintasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi interval $s$ di $t=0$ menjadi $[0,1/4],[1/4,1/2],[1/2,1]$ dan di $t=1$ menjadi $[0,1/2],[1/2,3/4],[3/4,1]$, lalu interpolasi garis lurus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik pemisah pertama bergerak sepanjang $s=\frac{1+t}{4}$ dan kedua sepanjang $s=\frac{2+t}{4}$. Latihan: hitung panjang subinterval saat $t=1/2$; kunci singkat: $3/8$, $1/4$, dan $3/8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti geometris asosiatif lewat trapesium pada $I\times I$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat non-komutatif secara umum</em>, subbab ini membangun landasan langsung menuju <em>Diagram kotak parameter I x I</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §51 (Homotopy of Paths)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hukum asosiatif sudah berlaku secara eksak sebelum pengambilan kelas homotopi.</p>

  </details>

  <details>
  <summary><h3>E. Diagram kotak parameter I x I</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan visualisasi persegi satuan untuk merancang homotopi gabungan gelung secara akurat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan visualisasi persegi satuan untuk merancang homotopi gabungan gelung secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap homotopi lintasan $H:I\times I\to X$ digambarkan sebagai peta dari persegi satuan dengan sumbu datar $s$ dan sumbu tegak $t$.</li><li>Gambarkan tepi bawah ($\gamma_0$), tepi atas ($\gamma_1$), serta tepi kiri/kanan konstan $x_0$, lalu partisi persegi menjadi poligon sederhana tempat formula didefinisikan.</li><li>diagram tiga jalur trapesium memperjelas asosiatif tanpa kesalahan hitung koefisien batas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap homotopi lintasan $H:I\times I\to X$ digambarkan sebagai peta dari persegi satuan dengan sumbu datar $s$ dan sumbu tegak $t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan tepi bawah ($\gamma_0$), tepi atas ($\gamma_1$), serta tepi kiri/kanan konstan $x_0$, lalu partisi persegi menjadi poligon sederhana tempat formula didefinisikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diagram tiga jalur trapesium memperjelas asosiatif tanpa kesalahan hitung koefisien batas. Latihan: tepi mana yang selalu dipetakan ke titik tunggal pada homotopi gelung? Kunci singkat: tepi kiri $s=0$ dan kanan $s=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Alat bantu diagramatis standar Hatcher untuk membuktikan aksioma grupoid fundamental.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homotopi asosiatif (alpha * beta) * gamma</em>, subbab ini membangun landasan langsung menuju <em>Definisi formal grup pokok pi1(X, x0)</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menukar peran sumbu ruang-waktu antara parameter lintasan $s$ dan deformasi $t$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Membentuk grup pokok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Membentuk grup pokok secara runtut melalui: Definisi formal grup pokok pi1(X, x0), Grupoid fundamental pada banyak pangkal, Pengaruh komponen lintasan X, Ruang terhubung sederhana, Karakterisasi unik lintasan pada ruang terhubung sederhana. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Definisi formal grup pokok pi1(X, x0)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun himpunan kelas gelung berpangkal di $x_0$ beserta operasinya menjadi grup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun himpunan kelas gelung berpangkal di $x_0$ beserta operasinya menjadi grup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Grup pokok $\pi_1(X,x_0)$ adalah himpunan semua kelas homotopi lintasan gelung di $X$ berpangkal $x_0$ dengan operasi biner $[\alpha]\cdot[\beta]=[\alpha*\beta]$.</li><li>Verifikasi keempat aksioma grup: ketertutupan operasi, asosiatif, eksistensi unsur identitas $[c_{x_0}]$, dan eksistensi invers $[\overline{\alpha}]$.</li><li>untuk ruang satu titik $\{p\}$, himpunan gelung hanya memuat $c_p$ sehingga $\pi_1(\{p\},p)$ adalah grup trivial $\{e\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup pokok $\pi_1(X,x_0)$ adalah himpunan semua kelas homotopi lintasan gelung di $X$ berpangkal $x_0$ dengan operasi biner $[\alpha]\cdot[\beta]=[\alpha*\beta]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keempat aksioma grup: ketertutupan operasi, asosiatif, eksistensi unsur identitas $[c_{x_0}]$, dan eksistensi invers $[\overline{\alpha}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ruang satu titik $\{p\}$, himpunan gelung hanya memuat $c_p$ sehingga $\pi_1(\{p\},p)$ adalah grup trivial $\{e\}$. Latihan: tulis notasi grup pokok $\mathbb{R}^2$ di $(0,0)$; kunci singkat: $\pi_1(\mathbb{R}^2,(0,0))\cong\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi utama buku; grup homotopi berdimensi tinggi $\pi_n$ ($n\ge 2$) di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Diagram kotak parameter I x I</em>, subbab ini membangun landasan langsung menuju <em>Grupoid fundamental pada banyak pangkal</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan titik pangkal $x_0$ dari notasi sebelum memastikan $X$ terhubung lintasan.</p>

  </details>

  <details>
  <summary><h3>B. Grupoid fundamental pada banyak pangkal</h3></summary>

  <p><strong>Catatan:</strong> Memperluas gagasan grup pokok untuk mencakup lintasan antar dua titik pangkal berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas gagasan grup pokok untuk mencakup lintasan antar dua titik pangkal berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Grupoid fundamental $\Pi_1(X)$ memiliki titik-titik $X$ sebagai objek dan kelas homotopi lintasan dari $x$ ke $y$ sebagai morfisma.</li><li>Operasi komposisi hanya berlaku bila ujung lintasan pertama berimpit dengan pangkal lintasan kedua, dan setiap morfisma memiliki invers $[\overline{\gamma}]$.</li><li>himpunan endomorfisma dari objek $x_0$ di $\Pi_1(X)$ persis sama dengan $\pi_1(X,x_0)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grupoid fundamental $\Pi_1(X)$ memiliki titik-titik $X$ sebagai objek dan kelas homotopi lintasan dari $x$ ke $y$ sebagai morfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Operasi komposisi hanya berlaku bila ujung lintasan pertama berimpit dengan pangkal lintasan kedua, dan setiap morfisma memiliki invers $[\overline{\gamma}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan endomorfisma dari objek $x_0$ di $\Pi_1(X)$ persis sama dengan $\pi_1(X,x_0)$. Latihan: bila $x$ dan $y$ berbeda komponen lintasan, berapa morfisma dari $x$ ke $y$? Kunci singkat: nol (kosong).</p>

  <h4>Batas Cakupan</h4>
  <p>Perspektif kategorial singkat sebagai latar struktur grup pokok.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi formal grup pokok pi1(X, x0)</em>, subbab ini membangun landasan langsung menuju <em>Pengaruh komponen lintasan X</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua pasang morfisma di grupoid dapat selalu dikalikan.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh komponen lintasan X</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa $\pi_1(X,x_0)$ hanya bergantung pada komponen lintasan yang memuat $x_0$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa $\pi_1(X,x_0)$ hanya bergantung pada komponen lintasan yang memuat $x_0$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $C$ adalah komponen lintasan $x_0$ di $X$, maka inklusi $i:C\hookrightarrow X$ menginduksi isomorfisma $\pi_1(C,x_0)\cong\pi_1(X,x_0)$.</li><li>Perhatikan bahwa bayangan kontinu $[0,1]$ dan $I\times I$ terhubung lintasan, sehingga semua gelung dan homotopi di $x_0$ seluruhnya berada di dalam $C$.</li><li>untuk gabungan lepas $X=S^1\sqcup\mathbb{R}^2$, $\pi_1(X,x_0)\cong\mathbb{Z}$ bila $x_0\in S^1$ dan trivial bila $x_0\in\mathbb{R}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $C$ adalah komponen lintasan $x_0$ di $X$, maka inklusi $i:C\hookrightarrow X$ menginduksi isomorfisma $\pi_1(C,x_0)\cong\pi_1(X,x_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa bayangan kontinu $[0,1]$ dan $I\times I$ terhubung lintasan, sehingga semua gelung dan homotopi di $x_0$ seluruhnya berada di dalam $C$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk gabungan lepas $X=S^1\sqcup\mathbb{R}^2$, $\pi_1(X,x_0)\cong\mathbb{Z}$ bila $x_0\in S^1$ dan trivial bila $x_0\in\mathbb{R}^2$. Latihan: mengapa? Kunci singkat: gelung tak dapat melompat antar komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Reduksi perhitungan grup pokok ke ruang terhubung lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Grupoid fundamental pada banyak pangkal</em>, subbab ini membangun landasan langsung menuju <em>Ruang terhubung sederhana</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua komponen terpisah ruang berkontribusi bersama pada satu $\pi_1(X,x_0)$.</p>

  </details>

  <details>
  <summary><h3>D. Ruang terhubung sederhana</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan sifat terhubung sederhana dan menguji contoh ruang dasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan sifat terhubung sederhana dan menguji contoh ruang dasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang $X$ disebut terhubung sederhana (simply connected) bila $X$ terhubung lintasan dan $\pi_1(X,x_0)$ merupakan grup trivial untuk suatu (setiap) $x_0\in X$.</li><li>Cek dua syarat terpisah: keterhubungan lintasan $X$, lalu buktikan setiap pasangan lintasan berujung sama bersifat homotopik lintasan.</li><li>bola $S^n$ untuk $n\ge 2$ bersifat terhubung sederhana, sedangkan $S^1$ tidak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X$ disebut terhubung sederhana (simply connected) bila $X$ terhubung lintasan dan $\pi_1(X,x_0)$ merupakan grup trivial untuk suatu (setiap) $x_0\in X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dua syarat terpisah: keterhubungan lintasan $X$, lalu buktikan setiap pasangan lintasan berujung sama bersifat homotopik lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola $S^n$ untuk $n\ge 2$ bersifat terhubung sederhana, sedangkan $S^1$ tidak. Latihan: apakah $\mathbb{R}\setminus\{0\}$ terhubung sederhana? Kunci singkat: tidak, karena tidak terhubung lintasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ruang dengan grup pokok trivial; sifat ketunggalan kelas lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pengaruh komponen lintasan X</em>, subbab ini membangun landasan langsung menuju <em>Karakterisasi unik lintasan pada ruang terhubung sederhana</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $\pi_1(X,x_0)=\{e\}$ sambil melupakan syarat keterhubungan lintasan.</p>

  </details>

  <details>
  <summary><h3>E. Karakterisasi unik lintasan pada ruang terhubung sederhana</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kesetaraan antara terhubung sederhana dengan ketunggalan kelas homotopi lintasan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara terhubung sederhana dengan ketunggalan kelas homotopi lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang terhubung lintasan $X$ terhubung sederhana jika dan hanya jika untuk setiap pasang titik $x,y\in X$ terdapat tepat satu kelas homotopi lintasan dari $x$ ke $y$.</li><li>Jika $\alpha,\beta$ lintasan dari $x$ ke $y$, bentuk gelung $\alpha*\overline{\beta}$ di $x$; sifat trivial memaksa $[\alpha*\overline{\beta}]=[c_x]$, jadi $[\alpha]=[\beta]$.</li><li>di $\mathbb{R}^2$, dua kurva mana pun dari $(0,0)$ ke $(1,1)$ selalu satu kelas homotopi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang terhubung lintasan $X$ terhubung sederhana jika dan hanya jika untuk setiap pasang titik $x,y\in X$ terdapat tepat satu kelas homotopi lintasan dari $x$ ke $y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $\alpha,\beta$ lintasan dari $x$ ke $y$, bentuk gelung $\alpha*\overline{\beta}$ di $x$; sifat trivial memaksa $[\alpha*\overline{\beta}]=[c_x]$, jadi $[\alpha]=[\beta]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di $\mathbb{R}^2$, dua kurva mana pun dari $(0,0)$ ke $(1,1)$ selalu satu kelas homotopi. Latihan: di $S^1$, mengapa ketunggalan gagal? Kunci singkat: dua busur saling melengkapi berbeda kelas putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema ekuivalensi operasional untuk mendeteksi terhubung sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang terhubung sederhana</em>, subbab ini membangun landasan langsung menuju <em>Identitas kiri dan kanan [c_x0]</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur keunikan kelas homotopi dengan keunikan peta lintasan secara titik demi titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Unsur identitas dan invers</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Unsur identitas dan invers secara runtut melalui: Identitas kiri dan kanan [c_x0], Pembuktian invers [alpha] * [alpha_bar] = [c_x0], Rumus eksplisit homotopi pemendekan, Keunikan identitas dan invers grup, Hukum pencoretan pada kelas gelung. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Identitas kiri dan kanan [c_x0]</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan gelung konstan berperan sebagai unsur netral kiri dan kanan di $\pi_1(X,x_0)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan gelung konstan berperan sebagai unsur netral kiri dan kanan di $\pi_1(X,x_0)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk setiap lintasan $\alpha$ dari $x_0$ ke $x_1$, berlaku $c_{x_0}*\alpha\simeq_p\alpha$ dan $\alpha*c_{x_1}\simeq_p\alpha$.</li><li>Gunakan reparameterisasi $H(s,t)=\alpha(\min(1,2s/(1+t)))$ untuk identitas kanan dan bentuk simetrisnya untuk identitas kiri.</li><li>pada $\alpha*c_{x_1}$, di $t=0$ paruh akhir diam di $x_1$; saat $t$ menuju $1$, waktu diam menyusut ke nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap lintasan $\alpha$ dari $x_0$ ke $x_1$, berlaku $c_{x_0}*\alpha\simeq_p\alpha$ dan $\alpha*c_{x_1}\simeq_p\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan reparameterisasi $H(s,t)=\alpha(\min(1,2s/(1+t)))$ untuk identitas kanan dan bentuk simetrisnya untuk identitas kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\alpha*c_{x_1}$, di $t=0$ paruh akhir diam di $x_1$; saat $t$ menuju $1$, waktu diam menyusut ke nol. Latihan: evaluasi $H(1,t)$ pada identitas kanan; kunci singkat: $\min(1,2/(1+t))=1$ jadi $\alpha(1)=x_1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi eksplisit homotopi identitas kiri dan kanan pada persegi satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Karakterisasi unik lintasan pada ruang terhubung sederhana</em>, subbab ini membangun landasan langsung menuju <em>Pembuktian invers [alpha] * [alpha_bar] = [c_x0]</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $c_{x_0}*\alpha$ sama persis sebagai fungsi dengan $\alpha$ tanpa reparameterisasi.</p>

  </details>

  <details>
  <summary><h3>B. Pembuktian invers [alpha] * [alpha_bar] = [c_x0]</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa menyambung lintasan dengan kebalikannya dapat ditarik kembali ke pangkal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa menyambung lintasan dengan kebalikannya dapat ditarik kembali ke pangkal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk setiap lintasan $\alpha$ dari $x_0$ ke $x_1$, hasil sambung $\alpha*\overline{\alpha}$ homotopik lintasan dengan $c_{x_0}$.</li><li>Definisikan homotopi pemendekan $H(s,t)$ yang melaju sepanjang $\alpha$ hingga parameter $1-t$ lalu mundur kembali ke $x_0$ pada $s\in[1/2,1]$.</li><li>secara intuitif, berjalan di sepanjang tali sampai jarak $1-t$ lalu mundur menelusuri jejak sendiri menarik tali kembali ke $x_0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap lintasan $\alpha$ dari $x_0$ ke $x_1$, hasil sambung $\alpha*\overline{\alpha}$ homotopik lintasan dengan $c_{x_0}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan homotopi pemendekan $H(s,t)$ yang melaju sepanjang $\alpha$ hingga parameter $1-t$ lalu mundur kembali ke $x_0$ pada $s\in[1/2,1]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: secara intuitif, berjalan di sepanjang tali sampai jarak $1-t$ lalu mundur menelusuri jejak sendiri menarik tali kembali ke $x_0$. Latihan: apa nilai $H(s,1)$? Kunci singkat: selalu $\alpha(0)=x_0=c_{x_0}(s)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi rumus eksplisit invers kanan dan kiri dalam $\pi_1(X,x_0)$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Identitas kiri dan kanan [c_x0]</em>, subbab ini membangun landasan langsung menuju <em>Rumus eksplisit homotopi pemendekan</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik tali memotong ruang kosong di luar gambar $\alpha$ (sebenarnya seluruh homotopi tetap di gambar $\alpha$).</p>

  </details>

  <details>
  <summary><h3>C. Rumus eksplisit homotopi pemendekan</h3></summary>

  <p><strong>Catatan:</strong> Menuliskan formula potong-potong kontinu untuk homotopi pembatalan dan memverifikasi tepinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan formula potong-potong kontinu untuk homotopi pembatalan dan memverifikasi tepinya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ambil $H(s,t)=\alpha(2s(1-t))$ untuk $s\le 1/2$ dan $H(s,t)=\alpha((2-2s)(1-t))$ untuk $s\ge 1/2$ pada persegi $[0,1]^2$.</li><li>Periksa kesamaan di $s=1/2$ ($\alpha(1-t)$), tepi bawah $t=0$ ($\alpha*\overline{\alpha}$), tepi atas $t=1$ ($c_{x_0}$), dan sisi kiri/kanan ($x_0$).</li><li>substitusi $s=1/2,t=1/2$ menghasilkan $\alpha(1/2)$ dari kedua cabang rumus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambil $H(s,t)=\alpha(2s(1-t))$ untuk $s\le 1/2$ dan $H(s,t)=\alpha((2-2s)(1-t))$ untuk $s\ge 1/2$ pada persegi $[0,1]^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesamaan di $s=1/2$ ($\alpha(1-t)$), tepi bawah $t=0$ ($\alpha*\overline{\alpha}$), tepi atas $t=1$ ($c_{x_0}$), dan sisi kiri/kanan ($x_0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi $s=1/2,t=1/2$ menghasilkan $\alpha(1/2)$ dari kedua cabang rumus. Latihan: modifikasi rumus untuk membuktikan $\overline{\alpha}*\alpha\simeq_p c_{x_1}$; kunci singkat: $\alpha(1-2s(1-t))$ untuk $s\in[0,1/2]$ dan $\alpha(1-(2-2s)(1-t))$ untuk $s\in[1/2,1]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi aljabar presisi atas formula pemendekan standar Munkres.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pembuktian invers [alpha] * [alpha_bar] = [c_x0]</em>, subbab ini membangun landasan langsung menuju <em>Keunikan identitas dan invers grup</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda koefisien pada cabang kedua $s\ge 1/2$ sehingga fungsi tak kontinu di $s=1/2$.</p>

  </details>

  <details>
  <summary><h3>D. Keunikan identitas dan invers grup</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan hukum dasar teori grup untuk menjamin ketunggalan elemen identitas dan invers.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan hukum dasar teori grup untuk menjamin ketunggalan elemen identitas dan invers.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Karena $\pi_1(X,x_0)$ adalah grup, unsur identitas $[c_{x_0}]$ tunggal dan setiap $[\alpha]$ mempunyai tepat satu invers $[\overline{\alpha}]$.</li><li>Gunakan argumen standar: bila $e,e'$ identitas maka $e=e\cdot e'=e'$; bila $b,c$ invers $a$ maka $b=b(ac)=(ba)c=c$.</li><li>bila $[\beta]\cdot[\alpha]=[c_{x_0}]$ pada $S^1$, maka $[\beta]$ pasti sama dengan $[\overline{\alpha}]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\pi_1(X,x_0)$ adalah grup, unsur identitas $[c_{x_0}]$ tunggal dan setiap $[\alpha]$ mempunyai tepat satu invers $[\overline{\alpha}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen standar: bila $e,e'$ identitas maka $e=e\cdot e'=e'$; bila $b,c$ invers $a$ maka $b=b(ac)=(ba)c=c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $[\beta]\cdot[\alpha]=[c_{x_0}]$ pada $S^1$, maka $[\beta]$ pasti sama dengan $[\overline{\alpha}]$. Latihan: tulis invers dari $[\alpha*\beta]$; kunci singkat: $[\overline{\beta}*\overline{\alpha}]$ (urutan berbalik).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsekuensi aksiomatik langsung setelah seluruh aksioma grup terverifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Rumus eksplisit homotopi pemendekan</em>, subbab ini membangun landasan langsung menuju <em>Hukum pencoretan pada kelas gelung</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik invers hasil kali sebagai $[\overline{\alpha}*\overline{\beta}]$ tanpa menukar urutan.</p>

  </details>

  <details>
  <summary><h3>E. Hukum pencoretan pada kelas gelung</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan kelas gelung menggunakan aturan pencoretan kiri dan kanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan persamaan kelas gelung menggunakan aturan pencoretan kiri dan kanan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Di $\pi_1(X,x_0)$, $[\alpha*\beta]=[\alpha*\gamma]$ mengimplikasikan $[\beta]=[\gamma]$ (dan simetris di kanan).</li><li>Kalikan kedua ruas dengan $[\overline{\alpha}]$ dari sisi yang sama, terapkan asosiatif, identitas, dan invers.</li><li>dari $[\alpha*\beta]=[\alpha]$, pencoretan kiri memberi $[\beta]=[c_{x_0}]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di $\pi_1(X,x_0)$, $[\alpha*\beta]=[\alpha*\gamma]$ mengimplikasikan $[\beta]=[\gamma]$ (dan simetris di kanan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua ruas dengan $[\overline{\alpha}]$ dari sisi yang sama, terapkan asosiatif, identitas, dan invers.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari $[\alpha*\beta]=[\alpha]$, pencoretan kiri memberi $[\beta]=[c_{x_0}]$. Latihan: selesaikan $[\alpha]*x=[\beta]$; kunci singkat: $x=[\overline{\alpha}*\beta]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Manipulasi aljabar elementer kelas gelung; belum memakai penyajian grup.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keunikan identitas dan invers grup</em>, subbab ini membangun landasan langsung menuju <em>Peta pengangkat eksponensial p: R -> S1</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $[\alpha]$ dari sisi kiri pada satu ruas dan sisi kanan pada ruas lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Grup pokok lingkaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Grup pokok lingkaran secara runtut melalui: Peta pengangkat eksponensial p: R -> S1, Lema pengangkatan lintasan dan homotopi, Definisi bilangan lilitan (derajat), Bukti isomorfisma pi1(S1, b0) = Z, Aplikasi: ketiadaan retraksi D2 -> S1. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Peta pengangkat eksponensial p: R -> S1</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan proyeksi penutup universal $p(s)=(\cos 2\pi s,\sin 2\pi s)$ untuk menganalisis lingkaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan proyeksi penutup universal $p(s)=(\cos 2\pi s,\sin 2\pi s)$ untuk menganalisis lingkaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Peta kontinu surjektif $p:\mathbb{R}\to S^1$, $p(s)=(\cos 2\pi s,\sin 2\pi s)$, memetakan tiap bilangan bulat ke $(1,0)$ dan membuka lilitan $S^1$ ke garis real.</li><li>Identifikasi lingkungan buka terbagi rata (evenly covered) seperti $S^1\setminus\{(-1,0)\}$ yang prabayangannya adalah gabungan lepas interval $(n-1/2,n+1/2)$.</li><li>prabayangan titik $(1,0)$ adalah himpunan diskrit $\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta kontinu surjektif $p:\mathbb{R}\to S^1$, $p(s)=(\cos 2\pi s,\sin 2\pi s)$, memetakan tiap bilangan bulat ke $(1,0)$ dan membuka lilitan $S^1$ ke garis real.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi lingkungan buka terbagi rata (evenly covered) seperti $S^1\setminus\{(-1,0)\}$ yang prabayangannya adalah gabungan lepas interval $(n-1/2,n+1/2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prabayangan titik $(1,0)$ adalah himpunan diskrit $\mathbb{Z}$. Latihan: sebutkan $p^{-1}((0,1))$; kunci singkat: $\{n+1/4:n\in\mathbb{Z}\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan khusus peta eksponensial; teori umum ruang berkover di buku berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Hukum pencoretan pada kelas gelung</em>, subbab ini membangun landasan langsung menuju <em>Lema pengangkatan lintasan dan homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $p:\mathbb{R}\to S^1$ adalah homeomorfisma karena bersifat homeomorfisma lokal.</p>

  </details>

  <details>
  <summary><h3>B. Lema pengangkatan lintasan dan homotopi</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan sifat pengangkatan unik lintasan dan homotopi dari $S^1$ ke $\mathbb{R}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sifat pengangkatan unik lintasan dan homotopi dari $S^1$ ke $\mathbb{R}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap lintasan $f:I\to S^1$ dengan $f(0)=p(\tilde{x}_0)$ memiliki tepat satu pengangkat kontinu $\tilde{f}:I\to\mathbb{R}$ memenuhi $\tilde{f}(0)=\tilde{x}_0$ dan $p\circ\tilde{f}=f$.</li><li>Gunakan bilangan Lebesgue pada penutup buka terbagi rata untuk memecah $I$ (atau $I\times I$) menjadi subinterval/kotak kecil dan mengangkat satu per satu.</li><li>gelung $\omega_n(s)=e^{2\pi i n s}$ diangkat dari $\tilde{x}_0=0$ menjadi garis lurus $\tilde{\omega}_n(s)=ns$ berujung di $n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap lintasan $f:I\to S^1$ dengan $f(0)=p(\tilde{x}_0)$ memiliki tepat satu pengangkat kontinu $\tilde{f}:I\to\mathbb{R}$ memenuhi $\tilde{f}(0)=\tilde{x}_0$ dan $p\circ\tilde{f}=f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan bilangan Lebesgue pada penutup buka terbagi rata untuk memecah $I$ (atau $I\times I$) menjadi subinterval/kotak kecil dan mengangkat satu per satu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelung $\omega_n(s)=e^{2\pi i n s}$ diangkat dari $\tilde{x}_0=0$ menjadi garis lurus $\tilde{\omega}_n(s)=ns$ berujung di $n$. Latihan: apa ujung pengangkat jika $\tilde{x}_0=3$? Kunci singkat: $3+n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Lema teknis kunci pembuktian $\pi_1(S^1)\cong\mathbb{Z}$ versi Munkres §54.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peta pengangkat eksponensial p: R -> S1</em>, subbab ini membangun landasan langsung menuju <em>Definisi bilangan lilitan (derajat)</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan keunikan pengangkat setelah titik awal $\tilde{x}_0$ ditetapkan.</p>

  </details>

  <details>
  <summary><h3>C. Definisi bilangan lilitan (derajat)</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan peta homomorfisma $\Phi:\mathbb{Z}\to\pi_1(S^1,b_0)$ dan derajat gelung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan peta homomorfisma $\Phi:\mathbb{Z}\to\pi_1(S^1,b_0)$ dan derajat gelung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $\tilde{f}$ adalah pengangkat unik gelung $f$ di $S^1$ dengan $\tilde{f}(0)=0$, maka derajat (bilangan lilitan) $f$ adalah bilangan bulat $\deg(f)=\tilde{f}(1)\in\mathbb{Z}$.</li><li>Pastikan ketidaktergantungan terhadap wakil kelas lewat pengangkatan homotopi: ujung $\tilde{H}(1,t)\in\mathbb{Z}$ kontinu dalam $t$ sehingga harus konstan.</li><li>gelung yang berputar dua kali searah jarum jam memiliki pengangkat berakhir di $-2$, jadi derajatnya $-2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\tilde{f}$ adalah pengangkat unik gelung $f$ di $S^1$ dengan $\tilde{f}(0)=0$, maka derajat (bilangan lilitan) $f$ adalah bilangan bulat $\deg(f)=\tilde{f}(1)\in\mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ketidaktergantungan terhadap wakil kelas lewat pengangkatan homotopi: ujung $\tilde{H}(1,t)\in\mathbb{Z}$ kontinu dalam $t$ sehingga harus konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelung yang berputar dua kali searah jarum jam memiliki pengangkat berakhir di $-2$, jadi derajatnya $-2$. Latihan: berapa derajat $c_{b_0}$? Kunci singkat: $0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan analitik-topologis lewat pengangkatan; pendekatan derajat homologi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Lema pengangkatan lintasan dan homotopi</em>, subbab ini membangun landasan langsung menuju <em>Bukti isomorfisma pi1(S1, b0) = Z</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan panjang busur total dengan bilangan lilitan tanpa memperhatikan arah.</p>

  </details>

  <details>
  <summary><h3>D. Bukti isomorfisma pi1(S1, b0) = Z</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti lengkap bahwa peta $\Phi(n)=[\omega_n]$ adalah isomorfisma grup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun bukti lengkap bahwa peta $\Phi(n)=[\omega_n]$ adalah isomorfisma grup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Peta $\Phi:\mathbb{Z}\to\pi_1(S^1,b_0)$ dengan $\omega_n(s)=e^{2\pi i ns}$ memenuhi tiga sifat: homomorfisma, surjektif, dan injektif.</li><li>Buktikan surjektif dengan menarik $\tilde{f}$ ke garis lurus $\tilde{\omega}_n$ di $\mathbb{R}$, injektif lewat pengangkatan homotopi, dan homomorfisma lewat penyambungan pengangkat.</li><li>karena $\tilde{\omega}_m(s)=ms$ dan $\tilde{\omega}_n$ digeser ke $m+ns$, proyeksi $p$ menghasilkan $\omega_m*\omega_n\simeq_p\omega_{m+n}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta $\Phi:\mathbb{Z}\to\pi_1(S^1,b_0)$ dengan $\omega_n(s)=e^{2\pi i ns}$ memenuhi tiga sifat: homomorfisma, surjektif, dan injektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan surjektif dengan menarik $\tilde{f}$ ke garis lurus $\tilde{\omega}_n$ di $\mathbb{R}$, injektif lewat pengangkatan homotopi, dan homomorfisma lewat penyambungan pengangkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $\tilde{\omega}_m(s)=ms$ dan $\tilde{\omega}_n$ digeser ke $m+ns$, proyeksi $p$ menghasilkan $\omega_m*\omega_n\simeq_p\omega_{m+n}$. Latihan: mengapa $\mathbb{R}$ memungkinkan homotopi lurus antar dua pengangkat? Kunci singkat: $\mathbb{R}$ konveks.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema sentral Bab 6 dengan langkah pembuktian mandiri dan utuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi bilangan lilitan (derajat)</em>, subbab ini membangun landasan langsung menuju <em>Aplikasi: ketiadaan retraksi D2 -> S1</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menggambar lilitan secara intuitif tanpa membuktikan sifat injektif dan surjektif.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi: ketiadaan retraksi D2 -> S1</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan teorema ketiadaan retraksi cakram ke batasnya sebagai akibat langsung $\pi_1(S^1)\cong\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan teorema ketiadaan retraksi cakram ke batasnya sebagai akibat langsung $\pi_1(S^1)\cong\mathbb{Z}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tidak ada peta kontinu $r:D^2\to S^1$ yang memenuhi $r(x)=x$ untuk setiap $x\in S^1$, sehingga Teorema Titik Tetap Brouwer di $D^2$ berlaku.</li><li>Jika retraksi $r$ ada, komposisi $r\circ i=\mathrm{id}_{S^1}$ memaksa $\mathbb{Z}\to\{0\}\to\mathbb{Z}$ menjadi identitas, suatu kontradiksi.</li><li>ketiadaan retraksi $D^2\to S^1$ menjadi fondasi bukti Teorema Titik Tetap Brouwer 2D (konstruksi penarikan sinar penuh disajikan pada Bab 17D).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada peta kontinu $r:D^2\to S^1$ yang memenuhi $r(x)=x$ untuk setiap $x\in S^1$, sehingga Teorema Titik Tetap Brouwer di $D^2$ berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika retraksi $r$ ada, komposisi $r\circ i=\mathrm{id}_{S^1}$ memaksa $\mathbb{Z}\to\{0\}\to\mathbb{Z}$ menjadi identitas, suatu kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketiadaan retraksi $D^2\to S^1$ menjadi fondasi bukti Teorema Titik Tetap Brouwer 2D (konstruksi penarikan sinar penuh disajikan pada Bab 17D). Latihan: mengapa bukti ini gagal di $D^1$? Kunci singkat: $S^0$ tak terhubung lintasan dan $\pi_1(S^0)=\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi klasik pertama komputasi $\pi_1(S^1)$; kasus dimensi tinggi membutuhkan homologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Bukti isomorfisma pi1(S1, b0) = Z</em>, subbab ini membangun landasan langsung menuju <em>Definisi ruang kontraktibel</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa homomorfisma yang melalui grup trivial hanya dapat memetakan semua unsur ke $0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Grup pokok ruang kontraktibel</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Grup pokok ruang kontraktibel secara runtut melalui: Definisi ruang kontraktibel, Bukti pi1(X, x0) = {e} untuk ruang kontraktibel, Konvers yang tidak selalu berlaku (S2), Ruang konveks dan bola D^n, Kerucut topologis CX. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Definisi ruang kontraktibel</h3></summary>

  <p><strong>Catatan:</strong> Mengkarakterisasi ruang yang dapat disusutkan secara kontinu ke satu titik tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkarakterisasi ruang yang dapat disusutkan secara kontinu ke satu titik tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang $X$ disebut kontraktibel bila peta identitas $\mathrm{id}_X$ homotopik dengan peta konstan $c_{x_0}:X\to X$ untuk suatu $x_0\in X$.</li><li>Tulis homotopi $H:X\times I\to X$ dengan $H(x,0)=x$ dan $H(x,1)=x_0$ (catatan: $x_0$ tidak wajib tetap diam sepanjang $t$ kecuali kontraktibel kuat).</li><li>$\mathbb{R}^n$, bola $D^n$, dan setiap himpunan bintang bersifat kontraktibel lewat homotopi garis lurus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X$ disebut kontraktibel bila peta identitas $\mathrm{id}_X$ homotopik dengan peta konstan $c_{x_0}:X\to X$ untuk suatu $x_0\in X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis homotopi $H:X\times I\to X$ dengan $H(x,0)=x$ dan $H(x,1)=x_0$ (catatan: $x_0$ tidak wajib tetap diam sepanjang $t$ kecuali kontraktibel kuat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^n$, bola $D^n$, dan setiap himpunan bintang bersifat kontraktibel lewat homotopi garis lurus. Latihan: apakah $S^1$ kontraktibel? Kunci singkat: tidak, karena $\pi_1(S^1)\cong\mathbb{Z}\neq\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep kontraktibel bebas dan kuat; contoh patologis ruang sisir dibahas singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Aplikasi: ketiadaan retraksi D2 -> S1</em>, subbab ini membangun landasan langsung menuju <em>Bukti pi1(X, x0) = {e} untuk ruang kontraktibel</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang kontraktibel harus mempunyai deformasi-retraksi kuat ke titik.</p>

  </details>

  <details>
  <summary><h3>B. Bukti pi1(X, x0) = {e} untuk ruang kontraktibel</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan setiap ruang kontraktibel memiliki grup pokok trivial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan setiap ruang kontraktibel memiliki grup pokok trivial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $X$ memiliki tipe homotopi satu titik $\{p\}$, invariansi homotopi grup pokok langsung memberi $\pi_1(X,x_0)\cong\pi_1(\{p\},p)=\{e\}$.</li><li>Gunakan argumen homotopi bebas: gelung $\gamma$ berubah menjadi $c_{x_0}$ sementara pangkal menelusuri $\beta(t)=H(x_0,t)$, sehingga $[\gamma]=[\beta*c_{x_0}*\overline{\beta}]=[c_{x_0}]$.</li><li>ruang $\mathbb{R}^n\setminus\{\text{sinar}\}$ kontraktibel sehingga setiap gelung di dalamnya homotopik ke titik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ memiliki tipe homotopi satu titik $\{p\}$, invariansi homotopi grup pokok langsung memberi $\pi_1(X,x_0)\cong\pi_1(\{p\},p)=\{e\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen homotopi bebas: gelung $\gamma$ berubah menjadi $c_{x_0}$ sementara pangkal menelusuri $\beta(t)=H(x_0,t)$, sehingga $[\gamma]=[\beta*c_{x_0}*\overline{\beta}]=[c_{x_0}]$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang $\mathbb{R}^n\setminus\{\text{sinar}\}$ kontraktibel sehingga setiap gelung di dalamnya homotopik ke titik. Latihan: mengapa jalur pangkal $\beta$ tetap saling meniadakan? Kunci singkat: $\beta*c_{x_0}*\overline{\beta}\simeq_p c_{x_0}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap yang juga bekerja untuk kontraktibel non-kuat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Definisi ruang kontraktibel</em>, subbab ini membangun landasan langsung menuju <em>Konvers yang tidak selalu berlaku (S2)</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pergeseran titik pangkal $H(x_0,t)$ saat memakai homotopi kontraksi bebas.</p>

  </details>

  <details>
  <summary><h3>C. Konvers yang tidak selalu berlaku (S2)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa terhubung sederhana tidak cukup untuk menjamin kontraktibilitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan bahwa terhubung sederhana tidak cukup untuk menjamin kontraktibilitas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Terdapat ruang dengan $\pi_1(X,x_0)=\{e\}$ yang tidak kontraktibel; contoh paling terkenal adalah bola $S^2$.</li><li>Bandingkan informasi yang dilihat $\pi_1$ (hanya lubang 1-dimensi) dengan lubang 2-dimensi yang membungkus bagian dalam $S^2$.</li><li>semua gelung pada $S^2$ dapat disusutkan ke kutub utara, tetapi permukaan bola sendiri tak dapat disusutkan ke satu titik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat ruang dengan $\pi_1(X,x_0)=\{e\}$ yang tidak kontraktibel; contoh paling terkenal adalah bola $S^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan informasi yang dilihat $\pi_1$ (hanya lubang 1-dimensi) dengan lubang 2-dimensi yang membungkus bagian dalam $S^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua gelung pada $S^2$ dapat disusutkan ke kutub utara, tetapi permukaan bola sendiri tak dapat disusutkan ke satu titik. Latihan: sebut satu contoh ruang lain yang terhubung sederhana tapi tak kontraktibel; kunci singkat: $S^n$ untuk $n\ge 2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas kekuatan invarian $\pi_1$; bukti non-kontraktibilitas $S^2$ dirujuk ke teori homologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Bukti pi1(X, x0) = {e} untuk ruang kontraktibel</em>, subbab ini membangun landasan langsung menuju <em>Ruang konveks dan bola D^n</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\pi_1(X)=\{e\}$ setara dengan $X$ kontraktibel.</p>

  </details>

  <details>
  <summary><h3>D. Ruang konveks dan bola D^n</h3></summary>

  <p><strong>Catatan:</strong> Memverifikasi ke-trivialan grup pokok bagi seluruh keluarga ruang konveks di $\mathbb{R}^n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ke-trivialan grup pokok bagi seluruh keluarga ruang konveks di $\mathbb{R}^n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap subhimpunan konveks tak kosong $C\subset\mathbb{R}^n$ kontraktibel lewat homotopi garis lurus $H(x,t)=(1-t)x+tx_0$.</li><li>Verifikasi $H(x,t)\in C$ untuk semua $x\in C$ dan $t\in[0,1]$ langsung dari definisi himpunan konveks.</li><li>kubus $[0,1]^n$, cakram tertutup $D^n$, dan simplex standar $\Delta^n$ seluruhnya memiliki $\pi_1\cong\{0\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap subhimpunan konveks tak kosong $C\subset\mathbb{R}^n$ kontraktibel lewat homotopi garis lurus $H(x,t)=(1-t)x+tx_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi $H(x,t)\in C$ untuk semua $x\in C$ dan $t\in[0,1]$ langsung dari definisi himpunan konveks.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kubus $[0,1]^n$, cakram tertutup $D^n$, dan simplex standar $\Delta^n$ seluruhnya memiliki $\pi_1\cong\{0\}$. Latihan: apakah gabungan dua cakram yang saling bersentuhan di satu titik konveks? Kunci singkat: tidak, tetapi tetap kontraktibel.</p>

  <h4>Batas Cakupan</h4>
  <p>Keluarga ruang baku berdimensi $n$ yang paling sering muncul dalam pemodelan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Konvers yang tidak selalu berlaku (S2)</em>, subbab ini membangun landasan langsung menuju <em>Kerucut topologis CX</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan sifat tertutup atau kompak diperlukan agar ruang konveks kontraktibel.</p>

  </details>

  <details>
  <summary><h3>E. Kerucut topologis CX</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa konstruksi kerucut mengubah sembarang ruang menjadi ruang kontraktibel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa konstruksi kerucut mengubah sembarang ruang menjadi ruang kontraktibel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kerucut atas $X$ adalah ruang kuosien $CX=(X\times[0,1])/(X\times\{1\})$ dengan puncak tunggal $v=[X\times\{1\}]$.</li><li>Terapkan homotopi kontraksi $H([x,u],t)=[x,(1-t)u+t]$ yang menarik setiap titik naik menuju puncak $v$.</li><li>kerucut atas lingkaran $CS^1$ homeomorfik dengan cakram $D^2$ yang kontraktibel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut atas $X$ adalah ruang kuosien $CX=(X\times[0,1])/(X\times\{1\})$ dengan puncak tunggal $v=[X\times\{1\}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan homotopi kontraksi $H([x,u],t)=[x,(1-t)u+t]$ yang menarik setiap titik naik menuju puncak $v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut atas lingkaran $CS^1$ homeomorfik dengan cakram $D^2$ yang kontraktibel. Latihan: apa $\pi_1(CS^1)$? Kunci singkat: trivial $\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi topologis murni untuk mematikan grup pokok tanpa syarat metrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang konveks dan bola D^n</em>, subbab ini membangun landasan langsung menuju <em>Teorema pi1(X x Y) = pi1(X) x pi1(Y)</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi kekontinuan peta terinduksi dari sifat universal ruang kuosien.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Grup pokok hasil kali</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Grup pokok hasil kali secara runtut melalui: Teorema pi1(X x Y) = pi1(X) x pi1(Y), Sifat proyeksi koordinat p1 dan p2, Aplikasi pada torus T2 = S1 x S1, Perluasan ke produk n faktor berhingga, Membedakan ruang lewat faktor hasil kali. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Teorema pi1(X x Y) = pi1(X) x pi1(Y)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan grup pokok ruang produk berhingga isomorfik dengan hasil kali langsung grup pokoknya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan grup pokok ruang produk berhingga isomorfik dengan hasil kali langsung grup pokoknya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk ruang $(X,x_0)$ dan $(Y,y_0)$, peta $\Psi:\pi_1(X\times Y,(x_0,y_0))\to\pi_1(X,x_0)\times\pi_1(Y,y_0)$ oleh $\Psi([f])=([p_1\circ f],[p_2\circ f])$ adalah isomorfisma.</li><li>Manfaatkan sifat universal topologi produk: peta kontinu ke $X\times Y$ setara dengan pasangan peta kontinu ke $X$ dan $Y$.</li><li>pada silinder $S^1\times\mathbb{R}$, $\pi_1\cong\mathbb{Z}\times\{0\}\cong\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang $(X,x_0)$ dan $(Y,y_0)$, peta $\Psi:\pi_1(X\times Y,(x_0,y_0))\to\pi_1(X,x_0)\times\pi_1(Y,y_0)$ oleh $\Psi([f])=([p_1\circ f],[p_2\circ f])$ adalah isomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Manfaatkan sifat universal topologi produk: peta kontinu ke $X\times Y$ setara dengan pasangan peta kontinu ke $X$ dan $Y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silinder $S^1\times\mathbb{R}$, $\pi_1\cong\mathbb{Z}\times\{0\}\cong\mathbb{Z}$. Latihan: hitung $\pi_1(S^1\times S^2)$; kunci singkat: $\mathbb{Z}\times\{0\}\cong\mathbb{Z}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Produk Kartesius berhingga; produk tak hingga memerlukan perhatian khusus topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kerucut topologis CX</em>, subbab ini membangun landasan langsung menuju <em>Sifat proyeksi koordinat p1 dan p2</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil kali dua ruang memakai hasil kali bebas $G*H$ alih-alih hasil kali langsung $G\times H$.</p>

  </details>

  <details>
  <summary><h3>B. Sifat proyeksi koordinat p1 dan p2</h3></summary>

  <p><strong>Catatan:</strong> Menjabarkan verifikasi homomorfisma, injektif, dan surjektif bagi peta proyeksi terinduksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjabarkan verifikasi homomorfisma, injektif, dan surjektif bagi peta proyeksi terinduksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Karena $p_1(f*g)=(p_1\circ f)*(p_1\circ g)$ dan $p_2(f*g)=(p_2\circ f)*(p_2\circ g)$, peta $\Psi$ mempertahankan operasi grup.</li><li>Buktikan surjektif lewat pasangan $f(s)=(g(s),h(s))$, lalu injektif dengan menggabung dua homotopi komponen $H(s,t)=(F(s,t),G(s,t))$.</li><li>dua gelung di $S^1\times S^1$ homotopik tepat bila komponen lintang dan bujurnya sama-sama homotopik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $p_1(f*g)=(p_1\circ f)*(p_1\circ g)$ dan $p_2(f*g)=(p_2\circ f)*(p_2\circ g)$, peta $\Psi$ mempertahankan operasi grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan surjektif lewat pasangan $f(s)=(g(s),h(s))$, lalu injektif dengan menggabung dua homotopi komponen $H(s,t)=(F(s,t),G(s,t))$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua gelung di $S^1\times S^1$ homotopik tepat bila komponen lintang dan bujurnya sama-sama homotopik. Latihan: cek $H(0,t)$ saat $F,G$ homotopi lintasan; kunci singkat: $(x_0,y_0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap tiga langkah isomorfisma grup pokok produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Teorema pi1(X x Y) = pi1(X) x pi1(Y)</em>, subbab ini membangun landasan langsung menuju <em>Aplikasi pada torus T2 = S1 x S1</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §60 (Fundamental Groups of Some Surfaces)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi batas $H(0,t)$ dan $H(1,t)$ pada penggabungan homotopi komponen.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi pada torus T2 = S1 x S1</h3></summary>

  <p><strong>Catatan:</strong> Menghitung grup pokok torus langsung dari teorema hasil kali dan $\pi_1(S^1)\cong\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung grup pokok torus langsung dari teorema hasil kali dan $\pi_1(S^1)\cong\mathbb{Z}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Torus dua dimensi $T^2=S^1\times S^1$ memiliki grup pokok abelian bebas berpangkat dua: $\pi_1(T^2,(b_0,b_0))\cong\mathbb{Z}\times\mathbb{Z}$.</li><li>Identifikasi dua generator baku: $a=[\omega_1\times c_{b_0}]$ (meridian) dan $b=[c_{b_0}\times\omega_1]$ (longitudinal), yang saling komutatif.</li><li>kelas gelung yang melilit meridian $3$ kali dan longitudinal $-2$ kali direpresentasikan sebagai $(3,-2)\in\mathbb{Z}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torus dua dimensi $T^2=S^1\times S^1$ memiliki grup pokok abelian bebas berpangkat dua: $\pi_1(T^2,(b_0,b_0))\cong\mathbb{Z}\times\mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dua generator baku: $a=[\omega_1\times c_{b_0}]$ (meridian) dan $b=[c_{b_0}\times\omega_1]$ (longitudinal), yang saling komutatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelas gelung yang melilit meridian $3$ kali dan longitudinal $-2$ kali direpresentasikan sebagai $(3,-2)\in\mathbb{Z}^2$. Latihan: apa invers $(3,-2)$? Kunci singkat: $(-3,2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Komputasi cepat torus $T^2$; kajian kasus mendalam geometris di Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Sifat proyeksi koordinat p1 dan p2</em>, subbab ini membangun landasan langsung menuju <em>Perluasan ke produk n faktor berhingga</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan grup pokok torus $\mathbb{Z}^2$ dengan grup pokok angka delapan $F_2$.</p>

  </details>

  <details>
  <summary><h3>D. Perluasan ke produk n faktor berhingga</h3></summary>

  <p><strong>Catatan:</strong> Memperumum teorema produk untuk $n$ ruang sekaligus termasuk torus $n$-dimensi $T^n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperumum teorema produk untuk $n$ ruang sekaligus termasuk torus $n$-dimensi $T^n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dengan induksi matematika, $\pi_1(\prod_{i=1}^n X_i,(x_i))\cong\prod_{i=1}^n\pi_1(X_i,x_i)$ untuk setiap bilangan asli $n$.</li><li>Gunakan sifat asosiatif produk Kartesius $\prod_{i=1}^n X_i\cong(\prod_{i=1}^{n-1}X_i)\times X_n$ sebagai langkah induktif.</li><li>torus $n$-dimensi $T^n=(S^1)^n$ memiliki $\pi_1(T^n)\cong\mathbb{Z}^n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan induksi matematika, $\pi_1(\prod_{i=1}^n X_i,(x_i))\cong\prod_{i=1}^n\pi_1(X_i,x_i)$ untuk setiap bilangan asli $n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat asosiatif produk Kartesius $\prod_{i=1}^n X_i\cong(\prod_{i=1}^{n-1}X_i)\times X_n$ sebagai langkah induktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus $n$-dimensi $T^n=(S^1)^n$ memiliki $\pi_1(T^n)\cong\mathbb{Z}^n$. Latihan: hitung $\pi_1(S^1\times S^1\times\mathbb{R}^3)$; kunci singkat: $\mathbb{Z}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perluasan induktif berhingga; produk tak berhitung di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Aplikasi pada torus T2 = S1 x S1</em>, subbab ini membangun landasan langsung menuju <em>Membedakan ruang lewat faktor hasil kali</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §60 (Fundamental Groups of Some Surfaces)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menulis faktor $S^2$ atau $\mathbb{R}^k$ sebagai penyumbang faktor $\mathbb{Z}$.</p>

  </details>

  <details>
  <summary><h3>E. Membedakan ruang lewat faktor hasil kali</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan perbedaan grup pokok hasil kali untuk membuktikan non-homeomorfisma antar ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbedaan grup pokok hasil kali untuk membuktikan non-homeomorfisma antar ruang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua ruang berdimensi sama tidak homeomorfik bila grup pokoknya tidak isomorfik sebagai grup.</li><li>Hitung $\pi_1$ masing-masing ruang lalu bandingkan sifat aljabar seperti trivialitas, sifat abelian, atau peringkat bebas.</li><li>$S^1\times S^2$ ($\pi_1\cong\mathbb{Z}$) tidak homeomorfik dengan $S^3$ ($\pi_1\cong\{0\}$) maupun $T^2\times S^1$ ($\pi_1\cong\mathbb{Z}^3$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua ruang berdimensi sama tidak homeomorfik bila grup pokoknya tidak isomorfik sebagai grup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\pi_1$ masing-masing ruang lalu bandingkan sifat aljabar seperti trivialitas, sifat abelian, atau peringkat bebas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $S^1\times S^2$ ($\pi_1\cong\mathbb{Z}$) tidak homeomorfik dengan $S^3$ ($\pi_1\cong\{0\}$) maupun $T^2\times S^1$ ($\pi_1\cong\mathbb{Z}^3$). Latihan: apakah $S^1\times\mathbb{R}$ homeomorfik dengan $\mathbb{R}^2$? Kunci singkat: tidak, $\mathbb{Z}\not\cong\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik dasar pemisahan ruang menggunakan invarian aljabar produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Perluasan ke produk n faktor berhingga</em>, subbab ini membangun landasan langsung menuju <em>Homomorfisma terinduksi f*: pi1(X,x0) -> pi1(Y,y0)</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua ruang pasti homeomorfik hanya karena grup pokoknya sama (contoh: $\mathbb{R}^2$ vs $S^2$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat funktorial</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sifat funktorial secara runtut melalui: Homomorfisma terinduksi f*: pi1(X,x0) -> pi1(Y,y0), Aturan identitas dan komposisi funktor, Invariansi terhadap homeomorfisma, Peran retraksi dan retraksi deformasi, Diagram komutatif peta beruntun. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Homomorfisma terinduksi f*: pi1(X,x0) -> pi1(Y,y0)</h3></summary>

  <p><strong>Catatan:</strong> Mengonstruksi pemetaan grup yang diinduksi oleh peta kontinu berpangkal $f:(X,x_0)\to(Y,y_0)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi pemetaan grup yang diinduksi oleh peta kontinu berpangkal $f:(X,x_0)\to(Y,y_0)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk peta kontinu $f$ dengan $f(x_0)=y_0$, didefinisikan $f_*([\alpha])=[f\circ\alpha]$ sebagai homomorfisma dari $\pi_1(X,x_0)$ ke $\pi_1(Y,y_0)$.</li><li>Verifikasi keterdefinisi-baikan lewat $f\circ H$ bila $H$ homotopi lintasan, lalu buktikan $f_*([\alpha*\beta])=[(f\circ\alpha)*(f\circ\beta)]=f_*([\alpha])\cdot f_*([\beta])$.</li><li>peta pangkat $f_k:S^1\to S^1$, $z\mapsto z^k$, menginduksi $(f_k)_*:\mathbb{Z}\to\mathbb{Z}$ berupa perkalian dengan $k$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta kontinu $f$ dengan $f(x_0)=y_0$, didefinisikan $f_*([\alpha])=[f\circ\alpha]$ sebagai homomorfisma dari $\pi_1(X,x_0)$ ke $\pi_1(Y,y_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keterdefinisi-baikan lewat $f\circ H$ bila $H$ homotopi lintasan, lalu buktikan $f_*([\alpha*\beta])=[(f\circ\alpha)*(f\circ\beta)]=f_*([\alpha])\cdot f_*([\beta])$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta pangkat $f_k:S^1\to S^1$, $z\mapsto z^k$, menginduksi $(f_k)_*:\mathbb{Z}\to\mathbb{Z}$ berupa perkalian dengan $k$. Latihan: apa peta terinduksi dari peta konstan $c_{y_0}$? Kunci singkat: homomorfisma trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi dan verifikasi sifat dasar homomorfisma terinduksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Membedakan ruang lewat faktor hasil kali</em>, subbab ini membangun landasan langsung menuju <em>Aturan identitas dan komposisi funktor</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $f_*(\alpha)=f\circ\alpha$ tanpa kurung kelas homotopi atau lupa syarat $f(x_0)=y_0$.</p>

  </details>

  <details>
  <summary><h3>B. Aturan identitas dan komposisi funktor</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan dua aksioma utama funktor kovarian dari ruang berpangkal ke grup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan dua aksioma utama funktor kovarian dari ruang berpangkal ke grup.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk peta identitas berlaku $(\mathrm{id}_X)_*=\mathrm{id}_{\pi_1(X,x_0)}$ dan untuk komposisi berlaku $(g\circ f)_*=g_*\circ f_*$.</li><li>Evaluasi langsung pada wakil kelas $[\alpha]$: $((g\circ f)_*)([\alpha])=[(g\circ f)\circ\alpha]=[g\circ(f\circ\alpha)]=g_*(f_*([\alpha]))$.</li><li>jika $g\circ f=\mathrm{id}_X$, maka $g_*\circ f_*=\mathrm{id}_{\pi_1(X,x_0)}$ sehingga $f_*$ injektif dan $g_*$ surjektif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk peta identitas berlaku $(\mathrm{id}_X)_*=\mathrm{id}_{\pi_1(X,x_0)}$ dan untuk komposisi berlaku $(g\circ f)_*=g_*\circ f_*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi langsung pada wakil kelas $[\alpha]$: $((g\circ f)_*)([\alpha])=[(g\circ f)\circ\alpha]=[g\circ(f\circ\alpha)]=g_*(f_*([\alpha]))$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $g\circ f=\mathrm{id}_X$, maka $g_*\circ f_*=\mathrm{id}_{\pi_1(X,x_0)}$ sehingga $f_*$ injektif dan $g_*$ surjektif. Latihan: apakah urutan pada $(g\circ f)_*$ berbalik? Kunci singkat: tidak, karena $\pi_1$ funktor kovarian.</p>

  <h4>Batas Cakupan</h4>
  <p>Bahasa funktor dasar sesuai Hatcher §1.1 tanpa teori kategori abstrak berat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Homomorfisma terinduksi f*: pi1(X,x0) -> pi1(Y,y0)</em>, subbab ini membangun landasan langsung menuju <em>Invariansi terhadap homeomorfisma</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar urutan menjadi $f_*\circ g_*$ seperti pada funktor kontravarian.</p>

  </details>

  <details>
  <summary><h3>C. Invariansi terhadap homeomorfisma</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bahwa setiap homeomorfisma menginduksi isomorfisma antar grup pokok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan bahwa setiap homeomorfisma menginduksi isomorfisma antar grup pokok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila $h:(X,x_0)\to(Y,y_0)$ homeomorfisma dengan invers $h^{-1}$, maka $h_*\circ(h^{-1})_*=\mathrm{id}$ dan $(h^{-1})_*\circ h_*=\mathrm{id}$, jadi $h_*$ isomorfisma.</li><li>Gunakan aturan komposisi dan identitas tanpa perlu menyentuh ulang definisi gelung atau homotopi.</li><li>karena $\mathbb{R}^2\setminus\{0\}$ homeomorfik dengan $S^1\times(0,\infty)$, grup pokoknya isomorfik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $h:(X,x_0)\to(Y,y_0)$ homeomorfisma dengan invers $h^{-1}$, maka $h_*\circ(h^{-1})_*=\mathrm{id}$ dan $(h^{-1})_*\circ h_*=\mathrm{id}$, jadi $h_*$ isomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan komposisi dan identitas tanpa perlu menyentuh ulang definisi gelung atau homotopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $\mathbb{R}^2\setminus\{0\}$ homeomorfik dengan $S^1\times(0,\infty)$, grup pokoknya isomorfik. Latihan: apakah syarat bijektif kontinu saja cukup tanpa kekontinuan $h^{-1}$? Kunci singkat: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti ringkas sifat invariansi topologis grup pokok.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Aturan identitas dan komposisi funktor</em>, subbab ini membangun landasan langsung menuju <em>Peran retraksi dan retraksi deformasi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran kekontinuan $h^{-1}$ dalam membuktikan keberadaan homomorfisma invers.</p>

  </details>

  <details>
  <summary><h3>D. Peran retraksi dan retraksi deformasi</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis dampak inklusi subruang dan retraksi terhadap sifat injektif serta surjektif $i_*$ dan $r_*$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis dampak inklusi subruang dan retraksi terhadap sifat injektif serta surjektif $i_*$ dan $r_*$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $r:X\to A$ retraksi ($r\circ i=\mathrm{id}_A$), maka $i_*:\pi_1(A,a_0)\to\pi_1(X,a_0)$ injektif dan $r_*$ surjektif; bila retraksi deformasi, keduanya isomorfisma.</li><li>Susun diagram komposisi $A\xrightarrow{i}X\xrightarrow{r}A$ lalu aplikasikan funktor $\pi_1$ untuk mendapat $r_*\circ i_*=\mathrm{id}_{\pi_1(A,a_0)}$.</li><li>inklusi $S^1\hookrightarrow\mathbb{R}^2\setminus\{0\}$ adalah retraksi deformasi sehingga menginduksi isomorfisma $\mathbb{Z}\cong\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $r:X\to A$ retraksi ($r\circ i=\mathrm{id}_A$), maka $i_*:\pi_1(A,a_0)\to\pi_1(X,a_0)$ injektif dan $r_*$ surjektif; bila retraksi deformasi, keduanya isomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun diagram komposisi $A\xrightarrow{i}X\xrightarrow{r}A$ lalu aplikasikan funktor $\pi_1$ untuk mendapat $r_*\circ i_*=\mathrm{id}_{\pi_1(A,a_0)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inklusi $S^1\hookrightarrow\mathbb{R}^2\setminus\{0\}$ adalah retraksi deformasi sehingga menginduksi isomorfisma $\mathbb{Z}\cong\mathbb{Z}$. Latihan: mengapa $S^1$ bukan retrak dari $D^2$? Kunci singkat: $\mathbb{Z}$ tak dapat disuntikkan ke $\{0\}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penghubung praktis antara deformasi-retraksi Buku 24 dan komputasi $\pi_1$ Buku 25.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Invariansi terhadap homeomorfisma</em>, subbab ini membangun landasan langsung menuju <em>Diagram komutatif peta beruntun</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap retraksi selalu menginduksi isomorfisma (contoh penyangkal: $\{a\}\hookrightarrow S^1$).</p>

  </details>

  <details>
  <summary><h3>E. Diagram komutatif peta beruntun</h3></summary>

  <p><strong>Catatan:</strong> Memakai diagram komutatif sederhana untuk membuktikan ketiadaan atau keberadaan peta kontinu tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai diagram komutatif sederhana untuk membuktikan ketiadaan atau keberadaan peta kontinu tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap diagram segitiga atau persegi peta berpangkal kontinu yang komutatif tetap komutatif sesudah dikenai funktor $\pi_1$.</li><li>Terjemahkan kesamaan komposisi peta ruang menjadi kesamaan komposisi homomorfisma grup, lalu cek kontradiksi aljabar (seperti injektivitas atau citra).</li><li>tidak ada peta $f:D^2\to S^1$ yang membatasi peta berderajat $k\neq 0$ pada $S^1$ karena $k$ tidak bisa difaktorkan melalui $\{0\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap diagram segitiga atau persegi peta berpangkal kontinu yang komutatif tetap komutatif sesudah dikenai funktor $\pi_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terjemahkan kesamaan komposisi peta ruang menjadi kesamaan komposisi homomorfisma grup, lalu cek kontradiksi aljabar (seperti injektivitas atau citra).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada peta $f:D^2\to S^1$ yang membatasi peta berderajat $k\neq 0$ pada $S^1$ karena $k$ tidak bisa difaktorkan melalui $\{0\}$. Latihan: kapan peta $g:S^1\to S^1$ meluas ke $D^2$? Kunci singkat: tepat ketika $\deg(g)=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik pembuktian aljabar-topologi berbasis diagram komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Peran retraksi dan retraksi deformasi</em>, subbab ini membangun landasan langsung menuju <em>Isomorfisma ubah-pangkal beta_h</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar panah homomorfisma dengan titik pangkal yang tidak konsisten.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kebebasan dari pilihan pangkal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kebebasan dari pilihan pangkal secara runtut melalui: Isomorfisma ubah-pangkal beta_h, Ketergantungan isomorfisma pada kelas lintasan, Kemandirian kanonik pada grup abelian, Konvensi penulisan pi1(X) tanpa pangkal, Pengaruh homotopi bebas terhadap peta terinduksi. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Isomorfisma ubah-pangkal beta_h</h3></summary>

  <p><strong>Catatan:</strong> Mengonstruksi isomorfisma konjugasi antara $\pi_1(X,x_0)$ dan $\pi_1(X,x_1)$ lewat sebuah lintasan penghubung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonstruksi isomorfisma konjugasi antara $\pi_1(X,x_0)$ dan $\pi_1(X,x_1)$ lewat sebuah lintasan penghubung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $h$ lintasan dari $x_0$ ke $x_1$, maka peta ubah-pangkal $\beta_h:\pi_1(X,x_1)\to\pi_1(X,x_0)$ didefinisikan oleh $\beta_h([\gamma])=[h*\gamma*\overline{h}]$.</li><li>Periksa bahwa $h*\gamma*\overline{h}$ berawal dan berakhir di $x_0$, buktikan sifat homomorfisma lewat penyisipan $\overline{h}*h\simeq_p c_{x_1}$, dan inversnya adalah $\beta_{\overline{h}}$.</li><li>bila $x_0,x_1$ berada pada komponen lintasan sama di $X$, kedua grup pokok selalu isomorfik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $h$ lintasan dari $x_0$ ke $x_1$, maka peta ubah-pangkal $\beta_h:\pi_1(X,x_1)\to\pi_1(X,x_0)$ didefinisikan oleh $\beta_h([\gamma])=[h*\gamma*\overline{h}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa $h*\gamma*\overline{h}$ berawal dan berakhir di $x_0$, buktikan sifat homomorfisma lewat penyisipan $\overline{h}*h\simeq_p c_{x_1}$, dan inversnya adalah $\beta_{\overline{h}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $x_0,x_1$ berada pada komponen lintasan sama di $X$, kedua grup pokok selalu isomorfik. Latihan: hitung $\beta_h([\alpha])\cdot\beta_h([\gamma])$; kunci singkat: $[h*\alpha*\overline{h}*h*\gamma*\overline{h}]=[h*(\alpha*\gamma)*\overline{h}]=\beta_h([\alpha*\gamma])$. </p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap isomorfisma ubah-pangkal sesuai Hatcher §1.1 & Munkres §52.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Diagram komutatif peta beruntun</em>, subbab ini membangun landasan langsung menuju <em>Ketergantungan isomorfisma pada kelas lintasan</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan $h*\gamma*h$ tanpa membalik arah lintasan kedua menjadi $\overline{h}$.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan isomorfisma pada kelas lintasan</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa isomorfisma $\beta_h$ bergantung pada pilihan kelas homotopi lintasan $[h]$, bukan sembarang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa isomorfisma $\beta_h$ bergantung pada pilihan kelas homotopi lintasan $[h]$, bukan sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila $h_1,h_2$ dua lintasan dari $x_0$ ke $x_1$, maka $\beta_{h_1}$ dan $\beta_{h_2}$ berbeda oleh automorfisma dalam (konjugasi) oleh gelung $[h_1*\overline{h_2}]\in\pi_1(X,x_0)$.</li><li>Tulis $h_1*\gamma*\overline{h_1}\simeq_p (h_1*\overline{h_2})*(h_2*\gamma*\overline{h_2})*(h_2*\overline{h_1})$ untuk melihat faktor konjugasi secara langsung.</li><li>pada $S^1\vee S^1$, memindahkan pangkal lewat dua lintasan berbeda yang mengitari lubang $a$ mengubah generator $b$ menjadi $aba^{-1}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $h_1,h_2$ dua lintasan dari $x_0$ ke $x_1$, maka $\beta_{h_1}$ dan $\beta_{h_2}$ berbeda oleh automorfisma dalam (konjugasi) oleh gelung $[h_1*\overline{h_2}]\in\pi_1(X,x_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $h_1*\gamma*\overline{h_1}\simeq_p (h_1*\overline{h_2})*(h_2*\gamma*\overline{h_2})*(h_2*\overline{h_1})$ untuk melihat faktor konjugasi secara langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $S^1\vee S^1$, memindahkan pangkal lewat dua lintasan berbeda yang mengitari lubang $a$ mengubah generator $b$ menjadi $aba^{-1}$. Latihan: kapan $\beta_{h_1}=\beta_{h_2}$ untuk semua $\gamma$? Kunci singkat: bila $[h_1*\overline{h_2}]$ ada di pusat grup $\pi_1(X,x_0)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis kebergantungan non-kanonik terhadap pilihan lintasan $h$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Isomorfisma ubah-pangkal beta_h</em>, subbab ini membangun landasan langsung menuju <em>Kemandirian kanonik pada grup abelian</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap isomorfisma ubah-pangkal selalu tunggal/kanonik untuk grup non-abelian.</p>

  </details>

  <details>
  <summary><h3>C. Kemandirian kanonik pada grup abelian</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika $\pi_1(X,x_0)$ abelian, maka isomorfisma ubah-pangkal tidak bergantung pada lintasan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika $\pi_1(X,x_0)$ abelian, maka isomorfisma ubah-pangkal tidak bergantung pada lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila $\pi_1(X,x_0)$ abelian, maka setiap konjugasi $g\cdot x\cdot g^{-1}$ sama dengan $x$, sehingga $\beta_{h_1}=\beta_{h_2}$ untuk semua lintasan $h_1,h_2$.</li><li>Terapkan sifat komutatif pada $[h_1*\overline{h_2}]\cdot\beta_{h_2}([\gamma])\cdot[h_1*\overline{h_2}]^{-1}$ untuk menyederhanakan langsung menjadi $\beta_{h_2}([\gamma])$.</li><li>pada lingkaran $S^1$ atau torus $T^2$, pengidentifikasian $\pi_1(S^1,x)$ dengan $\mathbb{Z}$ bersifat kanonik di semua titik $x$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $\pi_1(X,x_0)$ abelian, maka setiap konjugasi $g\cdot x\cdot g^{-1}$ sama dengan $x$, sehingga $\beta_{h_1}=\beta_{h_2}$ untuk semua lintasan $h_1,h_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan sifat komutatif pada $[h_1*\overline{h_2}]\cdot\beta_{h_2}([\gamma])\cdot[h_1*\overline{h_2}]^{-1}$ untuk menyederhanakan langsung menjadi $\beta_{h_2}([\gamma])$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran $S^1$ atau torus $T^2$, pengidentifikasian $\pi_1(S^1,x)$ dengan $\mathbb{Z}$ bersifat kanonik di semua titik $x$. Latihan: apakah ini berlaku pada $S^1\vee S^1$? Kunci singkat: tidak, karena $F_2$ non-abelian.</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria kapan titik pangkal boleh dihilangkan secara aman dari notasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ketergantungan isomorfisma pada kelas lintasan</em>, subbab ini membangun landasan langsung menuju <em>Konvensi penulisan pi1(X) tanpa pangkal</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat kanonik pada ruang berlubang ganda seperti $\mathbb{R}^2\setminus\{p,q\}$.</p>

  </details>

  <details>
  <summary><h3>D. Konvensi penulisan pi1(X) tanpa pangkal</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan kapan penulisan singkat $\pi_1(X)$ sah dipakai dalam literatur topologi aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kapan penulisan singkat $\pi_1(X)$ sah dipakai dalam literatur topologi aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk ruang terhubung lintasan $X$, notasi $\pi_1(X)$ dipakai untuk menyatakan tipe isomorfisma grup pokok yang sama di seluruh titik $X$.</li><li>Selalu verifikasi keterhubungan lintasan $X$ terlebih dahulu sebelum menghapus titik pangkal; untuk pemetaan terinduksi $f_*$, titik pangkal tetap wajib eksplisit.</li><li>sah menulis $\pi_1(T^2)\cong\mathbb{Z}^2$ karena $T^2$ terhubung lintasan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ruang terhubung lintasan $X$, notasi $\pi_1(X)$ dipakai untuk menyatakan tipe isomorfisma grup pokok yang sama di seluruh titik $X$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu verifikasi keterhubungan lintasan $X$ terlebih dahulu sebelum menghapus titik pangkal; untuk pemetaan terinduksi $f_*$, titik pangkal tetap wajib eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sah menulis $\pi_1(T^2)\cong\mathbb{Z}^2$ karena $T^2$ terhubung lintasan. Latihan: mengapa $\pi_1(S^1\sqcup\mathbb{R}^2)$ tidak boleh ditulis tanpa titik pangkal? Kunci singkat: tipe grupnya berbeda di tiap komponen.</p>

  <h4>Batas Cakupan</h4>
  <p>Standar notasi akademik Hatcher & Munkres untuk ruang terhubung lintasan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Kemandirian kanonik pada grup abelian</em>, subbab ini membangun landasan langsung menuju <em>Pengaruh homotopi bebas terhadap peta terinduksi</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 (The Fundamental Group)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\pi_1(X)$ pada ruang tak terhubung lintasan.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh homotopi bebas terhadap peta terinduksi</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan dua peta bebas-homotopik $f\simeq g$ lewat isomorfisma ubah-pangkal sepanjang lintasan jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan dua peta bebas-homotopik $f\simeq g$ lewat isomorfisma ubah-pangkal sepanjang lintasan jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $H:X\times I\to Y$ adalah homotopi bebas dari $f$ ke $g$ dan $h(t)=H(x_0,t)$, maka $f_*=\beta_h\circ g_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$.</li><li>Aplikasikan persegi homotopi $H(\gamma(s),t)$ dengan tepi bawah $f\circ\gamma$, tepi atas $g\circ\gamma$, dan kedua tepi samping $h$.</li><li>konsekuensi langsungnya adalah setiap kesetaraan homotopi $f:X\to Y$ menginduksi isomorfisma $f_*:\pi_1(X,x_0)\xrightarrow{\sim}\pi_1(Y,f(x_0))$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $H:X\times I\to Y$ adalah homotopi bebas dari $f$ ke $g$ dan $h(t)=H(x_0,t)$, maka $f_*=\beta_h\circ g_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aplikasikan persegi homotopi $H(\gamma(s),t)$ dengan tepi bawah $f\circ\gamma$, tepi atas $g\circ\gamma$, dan kedua tepi samping $h$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konsekuensi langsungnya adalah setiap kesetaraan homotopi $f:X\to Y$ menginduksi isomorfisma $f_*:\pi_1(X,x_0)\xrightarrow{\sim}\pi_1(Y,f(x_0))$. Latihan: apa implikasinya bila $g$ peta konstan? Kunci singkat: $g_*$ trivial sehingga $f_*$ juga trivial.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan dari homotopi bebas ke invariansi tipe homotopi grup pokok.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Konvensi penulisan pi1(X) tanpa pangkal</em>, subbab ini membangun landasan langsung menuju <em>Ruang terhubung sederhana baku</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $f_*=g_*$ secara langsung ketika $f(x_0)\neq g(x_0)$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel grup pokok ruang baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Tabel grup pokok ruang baku secara runtut melalui: Ruang terhubung sederhana baku, Ruang ber-pi1 isomorfik Z, Ruang produk klasik (torus dan silinder), Ruang berlubang dan bidang projektif, Cara membaca dan memakai tabel invarian. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Ruang terhubung sederhana baku</h3></summary>

  <p><strong>Catatan:</strong> Merangkum seluruh ruang dasar yang memiliki grup pokok trivial $\{0\}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum seluruh ruang dasar yang memiliki grup pokok trivial $\{0\}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang baku dengan $\pi_1\cong\{0\}$ meliputi $\mathbb{R}^n$, bola tertutup $D^n$, bola buka, ruang konveks, bintang, kerucut $CX$, serta bola $S^n$ untuk $n\ge 2$.</li><li>Kelompokkan berdasarkan mekanisme pembuktian: kontraksi garis lurus (untuk ruang konveks/bintang), kerucut, atau argumen penutup terbuka (untuk $S^n$, $n\ge 2$).</li><li>$\mathbb{R}^3\setminus\{0\}$ berretraksi deformasi ke $S^2$ sehingga memiliki $\pi_1\cong\{0\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang baku dengan $\pi_1\cong\{0\}$ meliputi $\mathbb{R}^n$, bola tertutup $D^n$, bola buka, ruang konveks, bintang, kerucut $CX$, serta bola $S^n$ untuk $n\ge 2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan berdasarkan mekanisme pembuktian: kontraksi garis lurus (untuk ruang konveks/bintang), kerucut, atau argumen penutup terbuka (untuk $S^n$, $n\ge 2$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^3\setminus\{0\}$ berretraksi deformasi ke $S^2$ sehingga memiliki $\pi_1\cong\{0\}$. Latihan: sebutkan $\pi_1(\mathbb{R}^3\setminus\{\text{titik asal}\})$ dan bandingkan dengan $\mathbb{R}^2\setminus\{0\}$; kunci singkat: $\{0\}$ versus $\mathbb{Z}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Katalog referensi cepat ruang ber-$\pi_1$ trivial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pengaruh homotopi bebas terhadap peta terinduksi</em>, subbab ini membangun landasan langsung menuju <em>Ruang ber-pi1 isomorfik Z</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan $S^1$ atau $\mathbb{R}^2\setminus\{0\}$ ke daftar ruang terhubung sederhana.</p>

  </details>

  <details>
  <summary><h3>B. Ruang ber-pi1 isomorfik Z</h3></summary>

  <p><strong>Catatan:</strong> Mengumpulkan ruang-ruang klasik yang bergrup pokok siklik tak hingga $\mathbb{Z}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengumpulkan ruang-ruang klasik yang bergrup pokok siklik tak hingga $\mathbb{Z}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang dengan $\pi_1\cong\mathbb{Z}$ mencakup lingkaran $S^1$, bidang berlubang satu $\mathbb{R}^2\setminus\{p\}$, anulus, silinder $S^1\times\mathbb{R}$, pita Möbius, dan $\mathbb{R}^3\setminus\{\text{garis}\}$.</li><li>Identifikasi deformasi-retraksi masing-masing ruang ke $S^1$ sebagai lingkaran inti (core circle) untuk menyimpulkan $\pi_1\cong\mathbb{Z}$ seketika.</li><li>pita Möbius berretraksi deformasi ke lingkaran tengahnya $S^1$ sehingga $\pi_1\cong\mathbb{Z}$ meski tak orientabel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang dengan $\pi_1\cong\mathbb{Z}$ mencakup lingkaran $S^1$, bidang berlubang satu $\mathbb{R}^2\setminus\{p\}$, anulus, silinder $S^1\times\mathbb{R}$, pita Möbius, dan $\mathbb{R}^3\setminus\{\text{garis}\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi deformasi-retraksi masing-masing ruang ke $S^1$ sebagai lingkaran inti (core circle) untuk menyimpulkan $\pi_1\cong\mathbb{Z}$ seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pita Möbius berretraksi deformasi ke lingkaran tengahnya $S^1$ sehingga $\pi_1\cong\mathbb{Z}$ meski tak orientabel. Latihan: apakah pita Möbius punya tipe homotopi sama dengan silinder? Kunci singkat: ya, keduanya setara homotopi dengan $S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Daftar ruang ekuivalen homotopi dengan $S^1$ dan produknya dengan ruang kontraktibel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang terhubung sederhana baku</em>, subbab ini membangun landasan langsung menuju <em>Ruang produk klasik (torus dan silinder)</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pita Möbius memiliki grup pokok $\mathbb{Z}/2\mathbb{Z}$ karena putaran setengahnya.</p>

  </details>

  <details>
  <summary><h3>C. Ruang produk klasik (torus dan silinder)</h3></summary>

  <p><strong>Catatan:</strong> Memetakan grup pokok ruang-ruang hasil kali Kartesius yang paling sering dijumpai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan grup pokok ruang-ruang hasil kali Kartesius yang paling sering dijumpai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Silinder $S^1\times I$ memiliki $\mathbb{Z}$, torus $T^2=S^1\times S^1$ memiliki $\mathbb{Z}^2$, torus $T^n$ memiliki $\mathbb{Z}^n$, dan $S^1\times S^2$ memiliki $\mathbb{Z}$.</li><li>Faktorkan ruang menjadi komponen paling sederhana lalu terapkan teorema produk $\pi_1(X\times Y)\cong\pi_1(X)\times\pi_1(Y)$.</li><li>torus padat $D^2\times S^1$ memiliki $\pi_1\cong\{0\}\times\mathbb{Z}\cong\mathbb{Z}$, berbeda dari kulit torus $T^2$ ($\mathbb{Z}^2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Silinder $S^1\times I$ memiliki $\mathbb{Z}$, torus $T^2=S^1\times S^1$ memiliki $\mathbb{Z}^2$, torus $T^n$ memiliki $\mathbb{Z}^n$, dan $S^1\times S^2$ memiliki $\mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan ruang menjadi komponen paling sederhana lalu terapkan teorema produk $\pi_1(X\times Y)\cong\pi_1(X)\times\pi_1(Y)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus padat $D^2\times S^1$ memiliki $\pi_1\cong\{0\}\times\mathbb{Z}\cong\mathbb{Z}$, berbeda dari kulit torus $T^2$ ($\mathbb{Z}^2$). Latihan: hitung $\pi_1(T^2\times S^2)$; kunci singkat: $\mathbb{Z}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan sistematis ruang kulit vs ruang padat berdimensi 2–3.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang ber-pi1 isomorfik Z</em>, subbab ini membangun landasan langsung menuju <em>Ruang berlubang dan bidang projektif</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan grup pokok torus padat $D^2\times S^1$ dengan permukaan torus $T^2$.</p>

  </details>

  <details>
  <summary><h3>D. Ruang berlubang dan bidang projektif</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan ringkasan grup pokok ruang berlubang ganda dan permukaan klasik non-orientabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan ringkasan grup pokok ruang berlubang ganda dan permukaan klasik non-orientabel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang $\mathbb{R}^2\setminus\{p_1,\dots,p_n\}$ berretraksi ke buket $n$ lingkaran ($\pi_1\cong F_n$), sementara bidang projektif real $\mathbb{R}P^2$ memiliki $\pi_1(\mathbb{R}P^2)\cong\mathbb{Z}/2\mathbb{Z}$.</li><li>Catat generator dan sifat aljabarnya (bebas non-abelian untuk $n\ge 2$, torsi berorde $2$ untuk $\mathbb{R}P^2$); bukti penuh $F_n$ dan $\mathbb{R}P^2$ menyusul pada buku lanjutan (Seifert–van Kampen & ruang berkover).</li><li>$\mathbb{R}P^2$ adalah contoh pertama ruang kompak berdimensi $2$ yang grup pokoknya berhingga tak trivial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $\mathbb{R}^2\setminus\{p_1,\dots,p_n\}$ berretraksi ke buket $n$ lingkaran ($\pi_1\cong F_n$), sementara bidang projektif real $\mathbb{R}P^2$ memiliki $\pi_1(\mathbb{R}P^2)\cong\mathbb{Z}/2\mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat generator dan sifat aljabarnya (bebas non-abelian untuk $n\ge 2$, torsi berorde $2$ untuk $\mathbb{R}P^2$); bukti penuh $F_n$ dan $\mathbb{R}P^2$ menyusul pada buku lanjutan (Seifert–van Kampen & ruang berkover).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}P^2$ adalah contoh pertama ruang kompak berdimensi $2$ yang grup pokoknya berhingga tak trivial. Latihan: sebutkan sifat pembeda $\mathbb{Z}/2\mathbb{Z}$ dari $\mathbb{Z}$ dan $\mathbb{Z}^2$; kunci singkat: memiliki elemen non-trivial berorde $2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar tabel lanjutan tanpa mendahului pembuktian penuh Seifert–van Kampen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang produk klasik (torus dan silinder)</em>, subbab ini membangun landasan langsung menuju <em>Cara membaca dan memakai tabel invarian</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis $\pi_1(\mathbb{R}^2\setminus\{p,q\})\cong\mathbb{Z}^2$ (sebenarnya grup bebas $F_2$).</p>

  </details>

  <details>
  <summary><h3>E. Cara membaca dan memakai tabel invarian</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan tabel $\pi_1$ secara sistematis untuk membedakan ruang topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan tabel $\pi_1$ secara sistematis untuk membedakan ruang topologis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tabel invarian dipakai satu arah sebagai alat penolakan: bila $\pi_1(X)\not\cong\pi_1(Y)$, maka $X$ dan $Y$ pasti tidak homeomorfik dan tidak setara homotopi.</li><li>Langkah: (1) cek keterhubungan lintasan, (2) cari deformasi-retraksi ke ruang baku di tabel, (3) bandingkan kardinalitas, sifat abelian, torsi, atau peringkat.</li><li>$\mathbb{R}^2\setminus\{p,q\}$ ($\pi_1\cong F_2$, non-abelian) berbeda dari $T^2$ ($\pi_1\cong\mathbb{Z}^2$, abelian).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel invarian dipakai satu arah sebagai alat penolakan: bila $\pi_1(X)\not\cong\pi_1(Y)$, maka $X$ dan $Y$ pasti tidak homeomorfik dan tidak setara homotopi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cek keterhubungan lintasan, (2) cari deformasi-retraksi ke ruang baku di tabel, (3) bandingkan kardinalitas, sifat abelian, torsi, atau peringkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^2\setminus\{p,q\}$ ($\pi_1\cong F_2$, non-abelian) berbeda dari $T^2$ ($\pi_1\cong\mathbb{Z}^2$, abelian). Latihan: mengapa $\mathbb{Z}$ tak isomorfik dengan $\mathbb{Z}^2$? Kunci singkat: $\mathbb{Z}$ siklik (1 generator), $\mathbb{Z}^2$ bukan.</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur inferensi aljabar yang sah dari tabel invarian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Ruang berlubang dan bidang projektif</em>, subbab ini membangun landasan langsung menuju <em>Mengabaikan syarat titik pangkal x0</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan positif $X\cong Y$ hanya karena baris tabel menunjukkan $\pi_1$ yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum grup pokok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan umum grup pokok secara runtut melalui: Mengabaikan syarat titik pangkal x0, Menganggap grup pokok selalu komutatif, Mencampur peta gamma dengan kelas [gamma], Salah mengira pi1 sebagai invarian lengkap, Keliru memeriksa kekontinuan homotopi. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Mengabaikan syarat titik pangkal x0</h3></summary>

  <p><strong>Catatan:</strong> Mengenali kesalahan penulisan atau penyambungan gelung akibat melupakan titik pangkal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali kesalahan penulisan atau penyambungan gelung akibat melupakan titik pangkal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Menggabungkan dua gelung $\alpha$ dan $\beta$ hanya sah bila $\alpha(1)=\beta(0)$; jika berbeda komponen atau berbeda titik pangkal, perkalian tak terdefinisi.</li><li>Selalu tuliskan titik pangkal saat menerapkan $f_*$, $\beta_h$, atau mendefinisikan ruang tak terhubung lintasan.</li><li>pada $X=S^1\sqcup\{p\}$, menyebut $\pi_1(X)$ tanpa menentukan titik pangkal menimbulkan ambiguitas antara $\mathbb{Z}$ dan $\{0\}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan dua gelung $\alpha$ dan $\beta$ hanya sah bila $\alpha(1)=\beta(0)$; jika berbeda komponen atau berbeda titik pangkal, perkalian tak terdefinisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan titik pangkal saat menerapkan $f_*$, $\beta_h$, atau mendefinisikan ruang tak terhubung lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $X=S^1\sqcup\{p\}$, menyebut $\pi_1(X)$ tanpa menentukan titik pangkal menimbulkan ambiguitas antara $\mathbb{Z}$ dan $\{0\}$. Latihan: perbaiki pernyataan $f_*:\pi_1(X)\to\pi_1(Y)$ agar presisi; kunci singkat: tulis $f_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis kesalahan notasi paling sering di buku latihan topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Cara membaca dan memakai tabel invarian</em>, subbab ini membangun landasan langsung menuju <em>Menganggap grup pokok selalu komutatif</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambung dua gelung bebas yang hanya kebetulan berpotongan di suatu titik bukan pangkal.</p>

  </details>

  <details>
  <summary><h3>B. Menganggap grup pokok selalu komutatif</h3></summary>

  <p><strong>Catatan:</strong> Menghindari asumsi keliru bahwa $[\alpha*\beta]=[\beta*\alpha]$ berlaku di setiap ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari asumsi keliru bahwa $[\alpha*\beta]=[\beta*\alpha]$ berlaku di setiap ruang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sebagian besar ruang topologis menarik (seperti buket lingkaran $S^1\vee S^1$ atau permukaan genus $g\ge 2$) memiliki grup pokok non-abelian.</li><li>Uji urutan penyambungan dengan melihat apakah ada relasi komutator $[\alpha,\beta]=\alpha\beta\alpha^{-1}\beta^{-1}$ yang tak trivial di ruang tersebut.</li><li>pada graf angka delapan, $aba^{-1}b^{-1}$ adalah gelung Pochhammer yang tak homotopik ke titik meski tiap huruf berpasangan dengan inversnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar ruang topologis menarik (seperti buket lingkaran $S^1\vee S^1$ atau permukaan genus $g\ge 2$) memiliki grup pokok non-abelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji urutan penyambungan dengan melihat apakah ada relasi komutator $[\alpha,\beta]=\alpha\beta\alpha^{-1}\beta^{-1}$ yang tak trivial di ruang tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada graf angka delapan, $aba^{-1}b^{-1}$ adalah gelung Pochhammer yang tak homotopik ke titik meski tiap huruf berpasangan dengan inversnya. Latihan: mengapa ia tak batal? Kunci singkat: tidak ada pasangan bersebelahan yang saling menghilangkan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengingat kehati-hatian manipulasi kata aljabar pada grup non-abelian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengabaikan syarat titik pangkal x0</em>, subbab ini membangun landasan langsung menuju <em>Mencampur peta gamma dengan kelas [gamma]</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoret $a$ dan $a^{-1}$ yang terpisah oleh huruf $b$ dalam perkalian gelung.</p>

  </details>

  <details>
  <summary><h3>C. Mencampur peta gamma dengan kelas [gamma]</h3></summary>

  <p><strong>Catatan:</strong> Membedakan secara tegas objek analitik berupa fungsi dengan elemen grup berupa kelas ekivalensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan secara tegas objek analitik berupa fungsi dengan elemen grup berupa kelas ekivalensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Peta $\gamma:I\to X$ memenuhi sifat geometris (panjang, kecepatan), sedangkan $[\gamma]\in\pi_1(X,x_0)$ hanya menyimpan sifat deformasi topologisnya.</li><li>Gunakan kurung siku $[\cdot]$ setiap kali menerapkan hukum grup (asosiatif, identitas, invers), dan hilangkan kurung siku saat memeriksa kekontinuan titik demi titik.</li><li>menulis $(\alpha*\beta)*\gamma=\alpha*(\beta*\gamma)$ adalah salah, yang benar adalah $[(\alpha*\beta)*\gamma]=[\alpha*(\beta*\gamma)]$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta $\gamma:I\to X$ memenuhi sifat geometris (panjang, kecepatan), sedangkan $[\gamma]\in\pi_1(X,x_0)$ hanya menyimpan sifat deformasi topologisnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kurung siku $[\cdot]$ setiap kali menerapkan hukum grup (asosiatif, identitas, invers), dan hilangkan kurung siku saat memeriksa kekontinuan titik demi titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis $(\alpha*\beta)*\gamma=\alpha*(\beta*\gamma)$ adalah salah, yang benar adalah $[(\alpha*\beta)*\gamma]=[\alpha*(\beta*\gamma)]$. Latihan: mana yang tepat untuk menyatakan identitas: $c_{x_0}*\alpha=\alpha$ atau $[c_{x_0}*\alpha]=[\alpha]$? Kunci singkat: $[c_{x_0}*\alpha]=[\alpha]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Ketepatan semantik antara ruang lintasan dan grup kuosien homotopinya.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menganggap grup pokok selalu komutatif</em>, subbab ini membangun landasan langsung menuju <em>Salah mengira pi1 sebagai invarian lengkap</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut himpunan semua fungsi gelung itu sendiri sebagai sebuah grup.</p>

  </details>

  <details>
  <summary><h3>D. Salah mengira pi1 sebagai invarian lengkap</h3></summary>

  <p><strong>Catatan:</strong> Mengkritisi anggapan bahwa $\pi_1(X)\cong\pi_1(Y)$ menjamin $X$ dan $Y$ sama secara topologis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkritisi anggapan bahwa $\pi_1(X)\cong\pi_1(Y)$ menjamin $X$ dan $Y$ sama secara topologis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Grup pokok hanya mendeteksi lubang satu-dimensi (gelung) sehingga buta terhadap dimensi ruang dan rongga berdimensi dua ke atas.</li><li>Siapkan koleksi kontra-contoh pasangan ruang berbeda dengan $\pi_1$ sama: $(\mathbb{R}^2,\mathbb{R}^3)$, $(S^2,D^2)$, serta $(S^1,\text{silinder})$.</li><li>ruang $\mathbb{R}^2$ dan $S^2$ sama-sama punya $\pi_1=\{0\}$, tetapi $S^2$ kompak sedangkan $\mathbb{R}^2$ tidak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup pokok hanya mendeteksi lubang satu-dimensi (gelung) sehingga buta terhadap dimensi ruang dan rongga berdimensi dua ke atas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan koleksi kontra-contoh pasangan ruang berbeda dengan $\pi_1$ sama: $(\mathbb{R}^2,\mathbb{R}^3)$, $(S^2,D^2)$, serta $(S^1,\text{silinder})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang $\mathbb{R}^2$ dan $S^2$ sama-sama punya $\pi_1=\{0\}$, tetapi $S^2$ kompak sedangkan $\mathbb{R}^2$ tidak. Latihan: beri satu alasan topologi dasar mengapa $S^1$ tak homeomorfik dengan silinder $S^1\times\mathbb{R}$; kunci singkat: $S^1$ kompak, silinder tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas kekuatan metode grup pokok dalam klasifikasi ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mencampur peta gamma dengan kelas [gamma]</em>, subbab ini membangun landasan langsung menuju <em>Keliru memeriksa kekontinuan homotopi</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §52 &amp; §54). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan homeomorfisma dari kesamaan $\pi_1$ semata.</p>

  </details>

  <details>
  <summary><h3>E. Keliru memeriksa kekontinuan homotopi</h3></summary>

  <p><strong>Catatan:</strong> Menghindari kesalahan fatal hanya membuktikan kekontinuan $H$ untuk setiap $t$ tetap secara terpisah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal hanya membuktikan kekontinuan $H$ untuk setiap $t$ tetap secara terpisah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kekontinuan bersama $H:I\times I\to X$ jauh lebih kuat daripada kekontinuan terpisah terhadap $s$ dan terhadap $t$.</li><li>Gunakan lema penempelan pada himpunan tutup, komposisi peta kontinu baku, atau ketaksamaan $\varepsilon$-$\delta$ serentak untuk menjamin kekontinuan di $I\times I$.</li><li>peta loncatan parameter yang menelusuri $S^1$ secara tak kontinu pada titik sudut persegi tetap punya tiap irisan kontinu jika tak diperiksa serentak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekontinuan bersama $H:I\times I\to X$ jauh lebih kuat daripada kekontinuan terpisah terhadap $s$ dan terhadap $t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lema penempelan pada himpunan tutup, komposisi peta kontinu baku, atau ketaksamaan $\varepsilon$-$\delta$ serentak untuk menjamin kekontinuan di $I\times I$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta loncatan parameter yang menelusuri $S^1$ secara tak kontinu pada titik sudut persegi tetap punya tiap irisan kontinu jika tak diperiksa serentak. Latihan: syarat tambahan apa yang diperlukan pada dua subhimpunan tutup $A\cup B=I\times I$ agar lema penempelan berlaku? Kunci singkat: kedua rumus harus sepakat nilainya di irisan $A\cap B$.</p>

  <h4>Batas Cakupan</h4>
  <p>Audit ketelitian analitik dalam setiap bukti konstruksi homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Salah mengira pi1 sebagai invarian lengkap</em>, subbab ini membangun landasan langsung menuju <em>Menggambar dan melabeli gelung sederhana</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai domain terbuka yang gagal mencakup garis batas saat menempelkan homotopi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan kelas gelung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan kelas gelung secara runtut melalui: Menggambar dan melabeli gelung sederhana, Mengidentifikasi gelung homotopik secara visual, Menyederhanakan kata hasil kali gelung, Menentukan invers dan urutan pembalikan, Membedakan kelas gelung bebas vs berpangkal. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Menggambar dan melabeli gelung sederhana</h3></summary>

  <p><strong>Catatan:</strong> Melatih visualisasi gelung berarah beserta identifikasi titik pangkal pada ruang baku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih visualisasi gelung berarah beserta identifikasi titik pangkal pada ruang baku.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap gelung diwakili kurva berarah (panah orientasi) yang bermula dan berakhir pada titik bertanda $x_0$.</li><li>Berikan panah arah, nomor urutan lintasan, dan catat berapa kali gelung memotong garis acuan (cut line) beserta tandanya ($+1$ atau $-1$).</li><li>pada anulus $1\le r\le 2$ dengan sinar acuan $\theta=0$, gelung melintasi sinar berlawanan jarum jam bernilai $+1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gelung diwakili kurva berarah (panah orientasi) yang bermula dan berakhir pada titik bertanda $x_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan panah arah, nomor urutan lintasan, dan catat berapa kali gelung memotong garis acuan (cut line) beserta tandanya ($+1$ atau $-1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada anulus $1\le r\le 2$ dengan sinar acuan $\theta=0$, gelung melintasi sinar berlawanan jarum jam bernilai $+1$. Latihan: bila gelung memotong sinar dua kali ke arah $+1$ lalu sekali ke arah $-1$, berapa total bersihnya? Kunci singkat: $+1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan visualisasi orientasi sebelum komputasi formal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Keliru memeriksa kekontinuan homotopi</em>, subbab ini membangun landasan langsung menuju <em>Mengidentifikasi gelung homotopik secara visual</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva tertutup tanpa panah arah sehingga tanda kelas tak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi gelung homotopik secara visual</h3></summary>

  <p><strong>Catatan:</strong> Menentukan apakah dua gambar gelung dapat saling dideformasi tanpa memotong lubang ruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah dua gambar gelung dapat saling dideformasi tanpa memotong lubang ruang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua gelung sekelas bila terdapat sapuan kontinu yang menggeser satu kurva ke kurva lain sambil tetap menjaga kedua ujung di $x_0$ dan menghindari titik yang dibuang.</li><li>Tarik kurva seperti karet gelang yang terpaku di $x_0$; setiap bagian yang hanya berputar di luar lubang dapat dipendekkan hingga hilang.</li><li>pada bidang berlubang satu, gelung melingkar kecil di sekitar lubang homotopik dengan gelung persegi besar yang juga melingkari lubang searah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelung sekelas bila terdapat sapuan kontinu yang menggeser satu kurva ke kurva lain sambil tetap menjaga kedua ujung di $x_0$ dan menghindari titik yang dibuang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik kurva seperti karet gelang yang terpaku di $x_0$; setiap bagian yang hanya berputar di luar lubang dapat dipendekkan hingga hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada bidang berlubang satu, gelung melingkar kecil di sekitar lubang homotopik dengan gelung persegi besar yang juga melingkari lubang searah. Latihan: dapatkah gelung memutari lubang disusutkan ke $x_0$? Kunci singkat: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterampilan intuitif deformasi elastis yang terverifikasi aturan lubang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menggambar dan melabeli gelung sederhana</em>, subbab ini membangun landasan langsung menuju <em>Menyederhanakan kata hasil kali gelung</em>. <em>Sumber:</em> Math3ma (2015). <em>The Fundamental Group of the Circle, Part 1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan karet gelang melompati titik lubang saat membayangkan deformasi.</p>

  </details>

  <details>
  <summary><h3>C. Menyederhanakan kata hasil kali gelung</h3></summary>

  <p><strong>Catatan:</strong> Melatih reduksi aljabar kata lintasan melalui hukum invers, identitas, dan asosiatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih reduksi aljabar kata lintasan melalui hukum invers, identitas, dan asosiatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Reduksi kata dilakukan dengan mencoret pasangan huruf bersebelahan $a\cdot a^{-1}$ atau $a^{-1}\cdot a$ serta menghapus huruf identitas $e$.</li><li>Ulangi penyapuan dari kiri ke kanan sampai tidak tersisa lagi pasangan berlawanan yang berdampingan (bentuk tereduksi).</li><li>kata $a\cdot b\cdot b^{-1}\cdot a^{-1}\cdot c$ menyusut menjadi $a\cdot a^{-1}\cdot c=c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reduksi kata dilakukan dengan mencoret pasangan huruf bersebelahan $a\cdot a^{-1}$ atau $a^{-1}\cdot a$ serta menghapus huruf identitas $e$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi penyapuan dari kiri ke kanan sampai tidak tersisa lagi pasangan berlawanan yang berdampingan (bentuk tereduksi).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kata $a\cdot b\cdot b^{-1}\cdot a^{-1}\cdot c$ menyusut menjadi $a\cdot a^{-1}\cdot c=c$. Latihan: sederhanakan $x\cdot y\cdot z\cdot z^{-1}\cdot y^{-1}\cdot x$; kunci singkat: $x^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan komputasi kata pada grup bebas tanpa asumsi komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Mengidentifikasi gelung homotopik secara visual</em>, subbab ini membangun landasan langsung menuju <em>Menentukan invers dan urutan pembalikan</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi dua huruf berbeda untuk mencoba mencoret pasangan invers.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan invers dan urutan pembalikan</h3></summary>

  <p><strong>Catatan:</strong> Memastikan ketepatan penulisan invers hasil kali banyak gelung sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan ketepatan penulisan invers hasil kali banyak gelung sekaligus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Invers dari rangkaian $[\alpha_1*\alpha_2*\dots*\alpha_k]$ adalah $[\overline{\alpha_k}*\dots*\overline{\alpha_2}*\overline{\alpha_1}]$.</li><li>Balikkan urutan seluruh faktor dari belakang ke depan sekaligus balikkan orientasi setiap faktor tunggalnya.</li><li>invers dari $a\cdot b^2\cdot c^{-1}$ ialah $c\cdot b^{-2}\cdot a^{-1}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Invers dari rangkaian $[\alpha_1*\alpha_2*\dots*\alpha_k]$ adalah $[\overline{\alpha_k}*\dots*\overline{\alpha_2}*\overline{\alpha_1}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Balikkan urutan seluruh faktor dari belakang ke depan sekaligus balikkan orientasi setiap faktor tunggalnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: invers dari $a\cdot b^2\cdot c^{-1}$ ialah $c\cdot b^{-2}\cdot a^{-1}$. Latihan: cek hasil kali $(a\cdot b^2\cdot c^{-1})(c\cdot b^{-2}\cdot a^{-1})$; kunci singkat: semua faktor saling membatalkan dari tengah menjadi $e$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penguasaan hukum sepatu-kaus-kaki (socks-and-shoes) pada kelas gelung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menyederhanakan kata hasil kali gelung</em>, subbab ini membangun landasan langsung menuju <em>Membedakan kelas gelung bebas vs berpangkal</em>. <em>Sumber:</em> Math3ma (2015). <em>The Fundamental Group of the Circle, Part 1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis invers $ab^{-1}$ sebagai $a^{-1}b$ tanpa membalik urutan.</p>

  </details>

  <details>
  <summary><h3>E. Membedakan kelas gelung bebas vs berpangkal</h3></summary>

  <p><strong>Catatan:</strong> Melatih pembaca membedakan kesamaan kelas konjugasi dari kesamaan elemen di $\pi_1(X,x_0)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pembaca membedakan kesamaan kelas konjugasi dari kesamaan elemen di $\pi_1(X,x_0)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua elemen $g,h\in\pi_1(X,x_0)$ mewakili gelung bebas-homotopik yang sama tepat ketika $g$ dan $h$ saling konjugat ($h=kgk^{-1}$).</li><li>Periksa apakah kata $h$ dapat diperoleh dari $g$ melalui pergeseran siklik huruf setelah bentuk tereduksi.</li><li>di grup bebas $F_2$, kata $ab$ dan $ba$ saling konjugat ($ba=b(ab)b^{-1}$) sehingga homotopik bebas, meski berbeda di $\pi_1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua elemen $g,h\in\pi_1(X,x_0)$ mewakili gelung bebas-homotopik yang sama tepat ketika $g$ dan $h$ saling konjugat ($h=kgk^{-1}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kata $h$ dapat diperoleh dari $g$ melalui pergeseran siklik huruf setelah bentuk tereduksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di grup bebas $F_2$, kata $ab$ dan $ba$ saling konjugat ($ba=b(ab)b^{-1}$) sehingga homotopik bebas, meski berbeda di $\pi_1$. Latihan: apakah $a^2$ dan $a$ bebas-homotopik di $S^1$? Kunci singkat: tidak, karena grup abelian dan $2\neq 1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan analisis kelas konjugasi sebagai interpretasi geometris homotopi bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menentukan invers dan urutan pembalikan</em>, subbab ini membangun landasan langsung menuju <em>Menghitung pi1 lewat deformasi-retraksi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap pergeseran siklik selalu mempertahankan elemen $\pi_1$ pada grup non-abelian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan komputasi dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Latihan komputasi dasar secara runtut melalui: Menghitung pi1 lewat deformasi-retraksi, Menghitung pi1 ruang hasil kali berhingga, Menghitung peta terinduksi f* eksplisit, Menentukan sifat injektif dan surjektif f*, Membuktikan dua ruang tidak homeomorfik. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Menghitung pi1 lewat deformasi-retraksi</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan penyederhanaan ruang ke kerangka 1-dimensi sebelum membaca grup pokoknya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penyederhanaan ruang ke kerangka 1-dimensi sebelum membaca grup pokoknya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Bila $X$ berretraksi deformasi ke $A$, maka langsung diperoleh isomorfisma $\pi_1(X)\cong\pi_1(A)$.</li><li>Bangun rumus eksplisit retraksi $r$ dan homotopi $H:X\times I\to X$ dari $\mathrm{id}_X$ ke $i\circ r$ yang membiarkan $A$ diam.</li><li>ruang $\mathbb{R}^3\setminus\{\text{sumbu-}z\}$ berretraksi deformasi ke lingkaran satuan di bidang $xy$ lewat $H((x,y,z),t)=((1-t+t/\sqrt{x^2+y^2})(x,y),(1-t)z)$, jadi $\pi_1\cong\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila $X$ berretraksi deformasi ke $A$, maka langsung diperoleh isomorfisma $\pi_1(X)\cong\pi_1(A)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun rumus eksplisit retraksi $r$ dan homotopi $H:X\times I\to X$ dari $\mathrm{id}_X$ ke $i\circ r$ yang membiarkan $A$ diam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang $\mathbb{R}^3\setminus\{\text{sumbu-}z\}$ berretraksi deformasi ke lingkaran satuan di bidang $xy$ lewat $H((x,y,z),t)=((1-t+t/\sqrt{x^2+y^2})(x,y),(1-t)z)$, jadi $\pi_1\cong\mathbb{Z}$. Latihan: apa $\pi_1$ dari $D^2\setminus\{(0,0)\}$? Kunci singkat: $\mathbb{Z}$ (retraksi ke $S^1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Metode komputasi utama sebelum teorema Seifert–van Kampen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Membedakan kelas gelung bebas vs berpangkal</em>, subbab ini membangun landasan langsung menuju <em>Menghitung pi1 ruang hasil kali berhingga</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan proyeksi yang gagal menjaga titik di subruang $A$ tetap diam.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung pi1 ruang hasil kali berhingga</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan dekomposisi produk Kartesius untuk menghitung $\pi_1$ secara aljabar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan dekomposisi produk Kartesius untuk menghitung $\pi_1$ secara aljabar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pecah ruang kompleks menjadi faktor-faktor $X_1\times X_2\times\dots\times X_n$ lalu kalikan langsung grup pokok tiap faktor.</li><li>Verifikasi apakah ruang memang homeomorfik (atau setara homotopi) dengan produk Kartesius, bukan sekadar gabungan atau hasil kali baji.</li><li>$\pi_1((S^1\times S^1)\times(S^2\times\mathbb{R}))\cong\mathbb{Z}\times\mathbb{Z}\times\{0\}\times\{0\}\cong\mathbb{Z}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pecah ruang kompleks menjadi faktor-faktor $X_1\times X_2\times\dots\times X_n$ lalu kalikan langsung grup pokok tiap faktor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi apakah ruang memang homeomorfik (atau setara homotopi) dengan produk Kartesius, bukan sekadar gabungan atau hasil kali baji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\pi_1((S^1\times S^1)\times(S^2\times\mathbb{R}))\cong\mathbb{Z}\times\mathbb{Z}\times\{0\}\times\{0\}\cong\mathbb{Z}^2$. Latihan: hitung $\pi_1(\mathbb{C}^*\times\mathbb{C}^*)$; kunci singkat: $\mathbb{Z}^2$ karena $\mathbb{C}^*\simeq S^1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan hitung cepat kombinasi ruang produk dan homotopi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menghitung pi1 lewat deformasi-retraksi</em>, subbab ini membangun landasan langsung menuju <em>Menghitung peta terinduksi f* eksplisit</em>. <em>Sumber:</em> Math3ma (2015). <em>The Fundamental Group of the Circle, Part 1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru menuliskan $\pi_1(S^1\vee S^1)$ sebagai $\mathbb{Z}\times\mathbb{Z}$.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung peta terinduksi f* eksplisit</h3></summary>

  <p><strong>Catatan:</strong> Menentukan rumus homomorfisma $f_*$ pada tingkat bilangan bulat atau pasangan bulat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan rumus homomorfisma $f_*$ pada tingkat bilangan bulat atau pasangan bulat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk menghitung $f_*:\pi_1(S^1)\to\pi_1(S^1)$ cukup evaluasi citra generator $f_*([\omega_1])$, lalu tentukan derajat pengangkat $f\circ\omega_1$.</li><li>Substitusikan $\omega_1(s)=e^{2\pi i s}$ ke $f$, angkat hasilnya ke $\mathbb{R}$, dan baca selisih ujung $\tilde{g}(1)-\tilde{g}(0)$.</li><li>peta $f(z)=z^{-3}$ mengirim $\omega_1(s)=e^{2\pi i s}$ ke $e^{-6\pi i s}$, sehingga $f_*(n)=-3n$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menghitung $f_*:\pi_1(S^1)\to\pi_1(S^1)$ cukup evaluasi citra generator $f_*([\omega_1])$, lalu tentukan derajat pengangkat $f\circ\omega_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $\omega_1(s)=e^{2\pi i s}$ ke $f$, angkat hasilnya ke $\mathbb{R}$, dan baca selisih ujung $\tilde{g}(1)-\tilde{g}(0)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta $f(z)=z^{-3}$ mengirim $\omega_1(s)=e^{2\pi i s}$ ke $e^{-6\pi i s}$, sehingga $f_*(n)=-3n$. Latihan: hitung $f_*$ untuk $f(z)=\overline{z}$; kunci singkat: $f_*(n)=-n$.</p>

  <h4>Batas Cakupan</h4>
  <p>Komputasi eksplisit homomorfisma antara grup siklik dan abelian bebas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menghitung pi1 ruang hasil kali berhingga</em>, subbab ini membangun landasan langsung menuju <em>Menentukan sifat injektif dan surjektif f*</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi nilai titik $f(1)$ alih-alih derajat lintasan $f\circ\omega_1$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan sifat injektif dan surjektif f*</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis sifat aljabar $f_*$ untuk menguji keberadaan retraksi atau perluasan peta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis sifat aljabar $f_*$ untuk menguji keberadaan retraksi atau perluasan peta.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Peta perkalian $n\mapsto kn$ pada $\mathbb{Z}$ bersifat injektif bila $k\neq 0$, surjektif bila $k=\pm 1$, dan isomorfisma hanya bila $k=\pm 1$.</li><li>Gunakan sifat peta terinduksi bersama diagram komutatif untuk menentukan apakah $f_*$ memiliki invers kiri atau kanan.</li><li>peta $f(z)=z^2$ pada $S^1$ menginduksi $n\mapsto 2n$ yang injektif namun tidak surjektif sehingga $f$ bukan kesetaraan homotopi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta perkalian $n\mapsto kn$ pada $\mathbb{Z}$ bersifat injektif bila $k\neq 0$, surjektif bila $k=\pm 1$, dan isomorfisma hanya bila $k=\pm 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat peta terinduksi bersama diagram komutatif untuk menentukan apakah $f_*$ memiliki invers kiri atau kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peta $f(z)=z^2$ pada $S^1$ menginduksi $n\mapsto 2n$ yang injektif namun tidak surjektif sehingga $f$ bukan kesetaraan homotopi. Latihan: apakah $f(z)=z^2$ dapat diperluas kontinu ke $D^2$? Kunci singkat: tidak, karena $2\neq 0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji sifat aljabar peta kontinu antar lingkaran dan torus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menghitung peta terinduksi f* eksplisit</em>, subbab ini membangun landasan langsung menuju <em>Membuktikan dua ruang tidak homeomorfik</em>. <em>Sumber:</em> Math3ma (2015). <em>The Fundamental Group of the Circle, Part 1</em>.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta surjektif $f:S^1\to S^1$ harus menginduksi $f_*$ surjektif (kontra-contoh: $z\mapsto z^2$).</p>

  </details>

  <details>
  <summary><h3>E. Membuktikan dua ruang tidak homeomorfik</h3></summary>

  <p><strong>Catatan:</strong> Menyusun bukti lengkap ketidak-homeomorfisman berbasis perbandingan grup pokok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun bukti lengkap ketidak-homeomorfisman berbasis perbandingan grup pokok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk membuktikan $X\not\cong Y$, cukup tampilkan satu sifat aljabar yang dimiliki $\pi_1(X)$ tetapi gagal pada $\pi_1(Y)$.</li><li>Sifat pembeda baku: trivial vs tak trivial, berhingga vs tak hingga, abelian vs non-abelian, siklik vs tak siklik, atau ada/tiadanya unsur berorde $k$.</li><li>$\mathbb{R}P^2$ ($\mathbb{Z}/2\mathbb{Z}$) tidak homeomorfik dengan $S^2$ ($\{0\}$) maupun $S^1$ ($\mathbb{Z}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membuktikan $X\not\cong Y$, cukup tampilkan satu sifat aljabar yang dimiliki $\pi_1(X)$ tetapi gagal pada $\pi_1(Y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sifat pembeda baku: trivial vs tak trivial, berhingga vs tak hingga, abelian vs non-abelian, siklik vs tak siklik, atau ada/tiadanya unsur berorde $k$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}P^2$ ($\mathbb{Z}/2\mathbb{Z}$) tidak homeomorfik dengan $S^2$ ($\{0\}$) maupun $S^1$ ($\mathbb{Z}$). Latihan: mengapa $\mathbb{R}^2$ tidak homeomorfik dengan $\mathbb{R}^2\setminus\{0\}$? Kunci singkat: $\pi_1(\mathbb{R}^2)=\{0\}\not\cong\mathbb{Z}=\pi_1(\mathbb{R}^2\setminus\{0\})$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sintesis pembuktian ketidak-homeomorfisman dengan gaya penulisan baku.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menentukan sifat injektif dan surjektif f*</em>, subbab ini membangun landasan langsung menuju <em>Robot bergerak mengelilingi satu rintangan</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dua grup tak hingga selalu isomorfik tanpa memeriksa sifat siklik atau torsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menghitung lilitan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Soal cerita menghitung lilitan secara runtut melalui: Robot bergerak mengelilingi satu rintangan, Melacak lilitan kabel di sekitar dua tiang, Menghitung perubahan sudut total pada kurva polos, Navigasi lintasan tertutup pada gelang dan torus, Menguji apakah dua rute penjelajahan setara. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Robot bergerak mengelilingi satu rintangan</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan lintasan tertutup robot di bidang berlubang satu menjadi bilangan lilitan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan lintasan tertutup robot di bidang berlubang satu menjadi bilangan lilitan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Lintasan tertutup robot di $\mathbb{R}^2\setminus\{p\}$ memiliki kelas $\pi_1\cong\mathbb{Z}$ yang sama dengan total sudut bersih $\Delta\theta/(2\pi)$ mengelilingi tiang $p$.</li><li>Gunakan koordinat polar berpusat di $p$ untuk mengakumulasi perubahan sudut kontinu sepanjang lintasan.</li><li>robot memutari tiang $2$ kali berlawanan jarum jam lalu kembali $1$ kali searah jarum jam memberi bilangan lilitan $2-1=+1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan tertutup robot di $\mathbb{R}^2\setminus\{p\}$ memiliki kelas $\pi_1\cong\mathbb{Z}$ yang sama dengan total sudut bersih $\Delta\theta/(2\pi)$ mengelilingi tiang $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat polar berpusat di $p$ untuk mengakumulasi perubahan sudut kontinu sepanjang lintasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot memutari tiang $2$ kali berlawanan jarum jam lalu kembali $1$ kali searah jarum jam memberi bilangan lilitan $2-1=+1$. Latihan: apa makna bilangan lilitan $0$ bagi kabel robot? Kunci singkat: kabel dapat dilepas tanpa melilit tiang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan intuitif kabel dan tiang untuk memahami $\pi_1(\mathbb{R}^2\setminus\{p\})$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Membuktikan dua ruang tidak homeomorfik</em>, subbab ini membangun landasan langsung menuju <em>Melacak lilitan kabel di sekitar dua tiang</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai mutlak sudut sehingga arah putaran berlawanan tidak saling meniadakan.</p>

  </details>

  <details>
  <summary><h3>B. Melacak lilitan kabel di sekitar dua tiang</h3></summary>

  <p><strong>Catatan:</strong> Memodelkan masalah pelilitan kabel di sekitar dua penghalang dengan urutan kata non-komutatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan masalah pelilitan kabel di sekitar dua penghalang dengan urutan kata non-komutatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dengan dua tiang $p$ dan $q$, setiap lintasan kembali ke pangkal menghasilkan kata bebas dalam huruf $a$ (mengitari $p$) dan $b$ (mengitari $q$).</li><li>Catat setiap penyeberangan dua sinar acuan tak berpotongan dari $p$ dan $q$ ke tak hingga secara berurutan.</li><li>kabel melingkari $a$, lalu $b$, lalu kembali $a^{-1}$, lalu $b^{-1}$ membentuk kata $aba^{-1}b^{-1}$ yang tetap tersangkut di kedua tiang!.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dua tiang $p$ dan $q$, setiap lintasan kembali ke pangkal menghasilkan kata bebas dalam huruf $a$ (mengitari $p$) dan $b$ (mengitari $q$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat setiap penyeberangan dua sinar acuan tak berpotongan dari $p$ dan $q$ ke tak hingga secara berurutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kabel melingkari $a$, lalu $b$, lalu kembali $a^{-1}$, lalu $b^{-1}$ membentuk kata $aba^{-1}b^{-1}$ yang tetap tersangkut di kedua tiang! Latihan: apa yang terjadi jika tiang $p$ dicabut? Kunci singkat: $a$ menjadi $1$, kata runtuh menjadi $bb^{-1}=1$ (kabel lepas).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi klasik teka-teki penggantungan lukisan dua paku (picture hanging puzzle).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Robot bergerak mengelilingi satu rintangan</em>, subbab ini membangun landasan langsung menuju <em>Menghitung perubahan sudut total pada kurva polos</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §54 (The Fundamental Group of the Circle)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka kabel terbebas hanya karena jumlah putaran bersih pada masing-masing tiang nol.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung perubahan sudut total pada kurva polos</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan pengangkatan sudut $\tilde{\theta}(s)$ dengan integral garis diferensial sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan pengangkatan sudut $\tilde{\theta}(s)$ dengan integral garis diferensial sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Untuk kurva kontinu-sebagian-mulus $\gamma(s)=(x(s),y(s))$ di $\mathbb{R}^2\setminus\{0\}$, bilangan lilitannya sama dengan $\frac{1}{2\pi}\int_0^1 \frac{x(s)y'(s)-y(s)x'(s)}{x(s)^2+y(s)^2}\,ds$.</li><li>Gunakan turunan fungsi argumen $\theta'(s)=(xy'-yx')/(x^2+y^2)$ dan terapkan teorema dasar kalkulus pada pengangkat kontinu $\tilde{\theta}(s)$.</li><li>untuk $\gamma(s)=(2\cos 2\pi s,2\sin 2\pi s)$, integran konstan bernilai $2\pi$, menghasilkan lilitan $1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kurva kontinu-sebagian-mulus $\gamma(s)=(x(s),y(s))$ di $\mathbb{R}^2\setminus\{0\}$, bilangan lilitannya sama dengan $\frac{1}{2\pi}\int_0^1 \frac{x(s)y'(s)-y(s)x'(s)}{x(s)^2+y(s)^2}\,ds$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan turunan fungsi argumen $\theta'(s)=(xy'-yx')/(x^2+y^2)$ dan terapkan teorema dasar kalkulus pada pengangkat kontinu $\tilde{\theta}(s)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\gamma(s)=(2\cos 2\pi s,2\sin 2\pi s)$, integran konstan bernilai $2\pi$, menghasilkan lilitan $1$. Latihan: mengapa rumus tak berubah bila jari-jari menjadi $5$? Kunci singkat: faktor skala $5^2$ di pembilang dan penyebut saling meniadakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Jembatan antara derajat topologis dan integral kontur analisis kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Melacak lilitan kabel di sekitar dua tiang</em>, subbab ini membangun landasan langsung menuju <em>Navigasi lintasan tertutup pada gelang dan torus</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus sudut pada kurva yang melintasi titik asal $(0,0)$.</p>

  </details>

  <details>
  <summary><h3>D. Navigasi lintasan tertutup pada gelang dan torus</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan navigasi di permukaan gelang atau torus ke pasangan bilangan bulat $(m,n)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan navigasi di permukaan gelang atau torus ke pasangan bilangan bulat $(m,n)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Lintasan tertutup di permukaan torus dicirikan secara utuh oleh pasangan bilangan lilitan $(m,n)\in\mathbb{Z}^2$ terhadap arah meridian dan longitudinal.</li><li>Buka torus menjadi persegi $[0,1]^2$ dengan sisi berlawanan teridentifikasi; hitung selisih bersih penyeberangan tepi kanan-kiri ($m$) dan atas-bawah ($n$).</li><li>lintasan lurus bergradien $2/3$ di bidang penutup $\mathbb{R}^2$ dari $(0,0)$ ke $(3,2)$ menutup menjadi gelung kelas $(3,2)$ pada torus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lintasan tertutup di permukaan torus dicirikan secara utuh oleh pasangan bilangan lilitan $(m,n)\in\mathbb{Z}^2$ terhadap arah meridian dan longitudinal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buka torus menjadi persegi $[0,1]^2$ dengan sisi berlawanan teridentifikasi; hitung selisih bersih penyeberangan tepi kanan-kiri ($m$) dan atas-bawah ($n$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lintasan lurus bergradien $2/3$ di bidang penutup $\mathbb{R}^2$ dari $(0,0)$ ke $(3,2)$ menutup menjadi gelung kelas $(3,2)$ pada torus. Latihan: kapan garis bergradien $\alpha$ tak pernah menutup? Kunci singkat: bila $\alpha$ irasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi geometris langsung $\pi_1(T^2)\cong\mathbb{Z}^2$ pada peta permainan atau navigasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menghitung perubahan sudut total pada kurva polos</em>, subbab ini membangun landasan langsung menuju <em>Menguji apakah dua rute penjelajahan setara</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §54 (The Fundamental Group of the Circle)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung total perpotongan tanpa membedakan arah masuk dan arah keluar tepi.</p>

  </details>

  <details>
  <summary><h3>E. Menguji apakah dua rute penjelajahan setara</h3></summary>

  <p><strong>Catatan:</strong> Menentukan kesetaraan topologis dua rute tertutup dari pangkal sama di lingkungan berhalangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kesetaraan topologis dua rute tertutup dari pangkal sama di lingkungan berhalangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua rute $\gamma_1,\gamma_2$ dari basis $x_0$ dapat dialihkan secara kontinu tanpa menabrak halangan tepat bila $[\gamma_1]=[\gamma_2]$ di $\pi_1(X,x_0)$.</li><li>Konstruksikan gelung selisih $\gamma_1*\overline{\gamma_2}$ lalu periksa apakah kata lilitannya mereduksi ke identitas.</li><li>dua jalur robot berbeda melewati sisi kiri tiang tunggal sama-sama bernilai kelas $+1$ sehingga dapat dialihkan mulus satu sama lain.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua rute $\gamma_1,\gamma_2$ dari basis $x_0$ dapat dialihkan secara kontinu tanpa menabrak halangan tepat bila $[\gamma_1]=[\gamma_2]$ di $\pi_1(X,x_0)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksikan gelung selisih $\gamma_1*\overline{\gamma_2}$ lalu periksa apakah kata lilitannya mereduksi ke identitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua jalur robot berbeda melewati sisi kiri tiang tunggal sama-sama bernilai kelas $+1$ sehingga dapat dialihkan mulus satu sama lain. Latihan: apakah jalur lewat kiri tiang setara dengan lewat kanan? Kunci singkat: tidak, selisihnya mengitari tiang sekali ($+1$ atau $-1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi keputusan ekivalensi rute untuk perencana lintasan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Navigasi lintasan tertutup pada gelang dan torus</em>, subbab ini membangun landasan langsung menuju <em>Strategi mendeteksi lubang satu-dimensi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: The Fundamental Group of the Circle &amp; Induced Homomorphisms).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientasi segmen balik saat menghitung gelung selisih $\gamma_1*\overline{\gamma_2}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir grup pokok</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Menaksir grup pokok secara runtut melalui: Strategi mendeteksi lubang satu-dimensi, Prinsip deformasi-retraksi bertahap, Memperkirakan komutativitas dari ruang, Menguji batas bawah dan atas dengan peta, Memeriksa konsistensi hasil taksiran. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Strategi mendeteksi lubang satu-dimensi</h3></summary>

  <p><strong>Catatan:</strong> Mengenali secara cepat apakah sebuah ruang memuat gelung tak tersusutkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali secara cepat apakah sebuah ruang memuat gelung tak tersusutkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Langkah awal menaksir $\pi_1(X)$ adalah mencari struktur 1-dimensi (lingkaran, saluran berlubang, atau pegangan) yang menghalangi penyusutan gelung.</li><li>Tanyakan dua hal: (1) apakah ada celah tak tertutup yang dapat melingkari gelung, dan (2) apakah ada membran 2-dimensi yang menambal celah itu?.</li><li>permukaan bola $S^2$ tidak memiliki lubang 1-dimensi (seluruh gelung tertambal), tetapi memiliki rongga 2-dimensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Langkah awal menaksir $\pi_1(X)$ adalah mencari struktur 1-dimensi (lingkaran, saluran berlubang, atau pegangan) yang menghalangi penyusutan gelung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan dua hal: (1) apakah ada celah tak tertutup yang dapat melingkari gelung, dan (2) apakah ada membran 2-dimensi yang menambal celah itu?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan bola $S^2$ tidak memiliki lubang 1-dimensi (seluruh gelung tertambal), tetapi memiliki rongga 2-dimensi. Latihan: apakah $\mathbb{R}^3$ dikurangi satu titik memiliki lubang 1-dimensi? Kunci singkat: tidak, gelung dapat digeser melewati titik tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Heuristik geometris untuk menaksir struktur $\pi_1$ sebelum pembuktian formal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menguji apakah dua rute penjelajahan setara</em>, subbab ini membangun landasan langsung menuju <em>Prinsip deformasi-retraksi bertahap</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan keberadaan rongga 3-dimensi dalam bola berongga dengan lubang 1-dimensi.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip deformasi-retraksi bertahap</h3></summary>

  <p><strong>Catatan:</strong> Mereduksi ruang berdimensi tinggi secara bertahap menjadi kerangka graf sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi ruang berdimensi tinggi secara bertahap menjadi kerangka graf sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Deformasi-retraksi bertahap menjaga tipe homotopi sehingga membolehkan kita menipiskan dinding, lantai, atau bola solid tanpa mengubah $\pi_1$.</li><li>Lakukan penyusutan satu demi satu bagian kontraktibel (ekor, rambut, tabung buntung) sampai tersisa inti minimal berupa titik, lingkaran, atau buket lingkaran.</li><li>cangkir kopi dengan satu pegangan dapat ditipiskan menjadi torus padat lalu menjadi satu lingkaran $S^1$, jadi $\pi_1\cong\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deformasi-retraksi bertahap menjaga tipe homotopi sehingga membolehkan kita menipiskan dinding, lantai, atau bola solid tanpa mengubah $\pi_1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan penyusutan satu demi satu bagian kontraktibel (ekor, rambut, tabung buntung) sampai tersisa inti minimal berupa titik, lingkaran, atau buket lingkaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cangkir kopi dengan satu pegangan dapat ditipiskan menjadi torus padat lalu menjadi satu lingkaran $S^1$, jadi $\pi_1\cong\mathbb{Z}$. Latihan: menjadi apakah $\pi_1$ dari cangkir dengan dua pegangan? Kunci singkat: grup bebas $F_2$ (buket dua lingkaran).</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik reduksi topologis intuitif untuk menaksir rank generator.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Strategi mendeteksi lubang satu-dimensi</em>, subbab ini membangun landasan langsung menuju <em>Memperkirakan komutativitas dari ruang</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong bagian penghubung penting atau menyambungkan dua titik terpisah saat menipiskan ruang.</p>

  </details>

  <details>
  <summary><h3>C. Memperkirakan komutativitas dari ruang</h3></summary>

  <p><strong>Catatan:</strong> Menaksir apakah grup pokok suatu ruang bersifat abelian atau non-abelian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir apakah grup pokok suatu ruang bersifat abelian atau non-abelian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Ruang berbentuk produk lingkaran seperti $T^n$ cenderung abelian ($\mathbb{Z}^n$), sedangkan graf bercabang dan permukaan berlubang ganda cenderung non-abelian.</li><li>Periksa apakah dua gelung independen dapat digeser saling melewati melintasi sel 2-dimensi yang menghubungkan keduanya (seperti bidang torus).</li><li>pada $T^2$, komutator $aba^{-1}b^{-1}$ terisi oleh persegi 2-dimensi sehingga $ab=ba$; pada $S^1\vee S^1$ tak ada sel pengisi sehingga non-abelian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang berbentuk produk lingkaran seperti $T^n$ cenderung abelian ($\mathbb{Z}^n$), sedangkan graf bercabang dan permukaan berlubang ganda cenderung non-abelian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah dua gelung independen dapat digeser saling melewati melintasi sel 2-dimensi yang menghubungkan keduanya (seperti bidang torus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $T^2$, komutator $aba^{-1}b^{-1}$ terisi oleh persegi 2-dimensi sehingga $ab=ba$; pada $S^1\vee S^1$ tak ada sel pengisi sehingga non-abelian. Latihan: apakah $\mathbb{R}^2\setminus\{p,q\}$ abelian? Kunci singkat: tidak.</p>

  <h4>Batas Cakupan</h4>
  <p>Intuisi geometris hubungan sel 2-dimensi dan relasi komutatif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Prinsip deformasi-retraksi bertahap</em>, subbab ini membangun landasan langsung menuju <em>Menguji batas bawah dan atas dengan peta</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira adanya dua lubang otomatis membuat grup pokok menjadi $\mathbb{Z}^2$.</p>

  </details>

  <details>
  <summary><h3>D. Menguji batas bawah dan atas dengan peta</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan retraksi atau peta inklusi untuk menaksir ukuran minimum atau maksimum $\pi_1(X)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan retraksi atau peta inklusi untuk menaksir ukuran minimum atau maksimum $\pi_1(X)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $A$ retrak dari $X$, maka $\pi_1(A)$ tertanam sebagai subgrup di $\pi_1(X)$ sehingga bila $\pi_1(A)$ tak trivial maka $\pi_1(X)$ pasti tak trivial.</li><li>Cari subruang sederhana $A\subset X$ yang menerima retraksi $r:X\to A$; ini langsung memberi batas bawah aljabar bagi $\pi_1(X)$.</li><li>karena lingkaran meridian $S^1$ adalah retrak dari torus $T^2$, kita langsung tahu $\pi_1(T^2)$ memuat salinan $\mathbb{Z}$ dan tak trivial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A$ retrak dari $X$, maka $\pi_1(A)$ tertanam sebagai subgrup di $\pi_1(X)$ sehingga bila $\pi_1(A)$ tak trivial maka $\pi_1(X)$ pasti tak trivial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cari subruang sederhana $A\subset X$ yang menerima retraksi $r:X\to A$; ini langsung memberi batas bawah aljabar bagi $\pi_1(X)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena lingkaran meridian $S^1$ adalah retrak dari torus $T^2$, kita langsung tahu $\pi_1(T^2)$ memuat salinan $\mathbb{Z}$ dan tak trivial. Latihan: bisakah kita merevisi metode ini bila tidak ada retraksi? Kunci singkat: inklusi saja tak menjamin $i_*$ injektif.</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik penaksiran cepat memakai teorema retraksi Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Memperkirakan komutativitas dari ruang</em>, subbab ini membangun landasan langsung menuju <em>Memeriksa konsistensi hasil taksiran</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang inklusi $A\hookrightarrow X$ selalu menyuntikkan $\pi_1(A)$ ke dalam $\pi_1(X)$.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi hasil taksiran</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi taksiran $\pi_1$ terhadap sifat ruang seperti keterhubungan, kompak, dan kasus ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi taksiran $\pi_1$ terhadap sifat ruang seperti keterhubungan, kompak, dan kasus ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setiap taksiran grup pokok wajib diuji dengan kasus batas: mencabut lubang, mengisi rongga, dan mengecek apakah grupnya sesuai dengan tipe produk atau baji.</li><li>Gunakan daftar cek: apakah ruang terhubung lintasan? apakah invarian tak berubah saat diganti ruang ekuivalen homotopi? apakah dimensi sel sesuai?.</li><li>bila taksiran untuk $\mathbb{R}^2\setminus\{p_1,\dots,p_n\}$ memberi hasil abelian saat $n=2$, taksiran itu langsung gugur karena kasus dua paku non-abelian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap taksiran grup pokok wajib diuji dengan kasus batas: mencabut lubang, mengisi rongga, dan mengecek apakah grupnya sesuai dengan tipe produk atau baji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar cek: apakah ruang terhubung lintasan? apakah invarian tak berubah saat diganti ruang ekuivalen homotopi? apakah dimensi sel sesuai?</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila taksiran untuk $\mathbb{R}^2\setminus\{p_1,\dots,p_n\}$ memberi hasil abelian saat $n=2$, taksiran itu langsung gugur karena kasus dua paku non-abelian. Latihan: uji konsistensi $n=0$ pada rumus $F_n$; kunci singkat: $F_0=\{0\}=\pi_1(\mathbb{R}^2)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu konseptual sebelum melangkah ke pembuktian ketat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menguji batas bawah dan atas dengan peta</em>, subbab ini membangun landasan langsung menuju <em>Invariansi tipe homotopi grup pokok</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai tebakan visual tanpa menguji kasus batas $n=0$ atau $n=1$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Grup pokok dan invarian</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Grup pokok dan invarian secara runtut melalui: Invariansi tipe homotopi grup pokok, Pembedaan sifat invarian topologis vs homotopi, Aplikasi pada Teorema Dasar Aljabar, Aplikasi pada Teorema Titik Tetap Brouwer 2D, Pengantar invarian aljabar berikutnya. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Invariansi tipe homotopi grup pokok</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kesetaraan homotopi antar ruang selalu menginduksi isomorfisma grup pokok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa kesetaraan homotopi antar ruang selalu menginduksi isomorfisma grup pokok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Jika $f:X\to Y$ kesetaraan homotopi (ada $g:Y\to X$ dengan $g\circ f\simeq\mathrm{id}_X$ dan $f\circ g\simeq\mathrm{id}_Y$), maka $f_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$ adalah isomorfisma.</li><li>Terapkan hubungan homotopi bebas Bab 10 pada $g\circ f\simeq\mathrm{id}_X$ sehingga $g_*\circ f_*$ adalah isomorfisma ubah-pangkal; lakukan serupa untuk $f_*\circ g_*$.</li><li>karena $\mathbb{R}^n$ dan $\{0\}$ setara homotopi, keduanya wajib memiliki $\pi_1$ yang sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f:X\to Y$ kesetaraan homotopi (ada $g:Y\to X$ dengan $g\circ f\simeq\mathrm{id}_X$ dan $f\circ g\simeq\mathrm{id}_Y$), maka $f_*:\pi_1(X,x_0)\to\pi_1(Y,f(x_0))$ adalah isomorfisma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan hubungan homotopi bebas Bab 10 pada $g\circ f\simeq\mathrm{id}_X$ sehingga $g_*\circ f_*$ adalah isomorfisma ubah-pangkal; lakukan serupa untuk $f_*\circ g_*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $\mathbb{R}^n$ dan $\{0\}$ setara homotopi, keduanya wajib memiliki $\pi_1$ yang sama. Latihan: mengapa bukti harus memakai $\beta_h$ dan tidak langsung $g_*\circ f_*=\mathrm{id}$? Kunci singkat: karena homotopi $g\circ f\simeq\mathrm{id}_X$ mungkin memindahkan titik pangkal $x_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Teorema besar penghubung Buku 24 dan Buku 25 sesuai Hatcher Prop. 1.18.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Memeriksa konsistensi hasil taksiran</em>, subbab ini membangun landasan langsung menuju <em>Pembedaan sifat invarian topologis vs homotopi</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan $g(f(x_0))=x_0$ selalu terpenuhi pada kesetaraan homotopi umum.</p>

  </details>

  <details>
  <summary><h3>B. Pembedaan sifat invarian topologis vs homotopi</h3></summary>

  <p><strong>Catatan:</strong> Memisahkan invarian yang hanya terjaga oleh homeomorfisma dari yang terjaga oleh kesetaraan homotopi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan invarian yang hanya terjaga oleh homeomorfisma dari yang terjaga oleh kesetaraan homotopi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Grup pokok adalah invarian homotopi (lebih kuat dari sekadar invarian topologis), sedangkan kekompakan dan dimensi lokal adalah invarian topologis saja.</li><li>Bandingkan pasangan $S^1$ dan $S^1\times\mathbb{R}$: $\pi_1$ gagal membedakannya karena keduanya setara homotopi, tetapi kekompakan langsung memisahkan keduanya.</li><li>titik tunggal $\{p\}$ dan $\mathbb{R}^2$ punya $\pi_1$ sama, namun tak homeomorfik karena satu kompak dan satu tak kompak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup pokok adalah invarian homotopi (lebih kuat dari sekadar invarian topologis), sedangkan kekompakan dan dimensi lokal adalah invarian topologis saja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan $S^1$ dan $S^1\times\mathbb{R}$: $\pi_1$ gagal membedakannya karena keduanya setara homotopi, tetapi kekompakan langsung memisahkan keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik tunggal $\{p\}$ dan $\mathbb{R}^2$ punya $\pi_1$ sama, namun tak homeomorfik karena satu kompak dan satu tak kompak. Latihan: sebutkan satu invarian topologis selain kekompakan yang membedakan $\mathbb{R}$ dan $\mathbb{R}^2$; kunci singkat: menghapus satu titik memutus $\mathbb{R}$ tapi tidak $\mathbb{R}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hierarki invarian ruang: homeomorfisma $\Rightarrow$ kesetaraan homotopi $\Rightarrow$ isomorfisma $\pi_1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Invariansi tipe homotopi grup pokok</em>, subbab ini membangun landasan langsung menuju <em>Aplikasi pada Teorema Dasar Aljabar</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan $\pi_1$ mampu membedakan dua ruang yang saling setara homotopi.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi pada Teorema Dasar Aljabar</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan $\pi_1(S^1)\cong\mathbb{Z}$ untuk membuktikan setiap polinomial tak konstan di $\mathbb{C}$ punya akar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan $\pi_1(S^1)\cong\mathbb{Z}$ untuk membuktikan setiap polinomial tak konstan di $\mathbb{C}$ punya akar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Andai polinomial monik $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$ ($n\ge 1$) tak punya akar di $\mathbb{C}$, maka gelung $f_r(s)=p(re^{2\pi is})/|p(re^{2\pi is})|$ di $S^1$ memberi kontradiksi derajat.</li><li>Saat $r=0$, $f_0$ konstan sehingga $\deg(f_0)=0$; saat $r$ besar, suku $z^n$ mendominasi sehingga $f_r\simeq\omega_n$ berderajat $n\ge 1$.</li><li>untuk $p(z)=z^2+1$, pada $r=2$ suku $z^2$ dominan sehingga $|z^2|=4>1=|1|$, membuktikan putaran $2$ kali tidak dapat disusutkan tanpa melewati $0$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Andai polinomial monik $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$ ($n\ge 1$) tak punya akar di $\mathbb{C}$, maka gelung $f_r(s)=p(re^{2\pi is})/|p(re^{2\pi is})|$ di $S^1$ memberi kontradiksi derajat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $r=0$, $f_0$ konstan sehingga $\deg(f_0)=0$; saat $r$ besar, suku $z^n$ mendominasi sehingga $f_r\simeq\omega_n$ berderajat $n\ge 1$. Homotopi kontinu $r\mapsto f_r$ memaksa $n=0$, kontradiksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $p(z)=z^2+1$, pada $r=2$ suku $z^2$ dominan sehingga $|z^2|=4>1=|1|$, membuktikan putaran $2$ kali tidak dapat disusutkan tanpa melewati $0$. Latihan: apa batas $r$ aman untuk $p(z)=z^n+\sum_{k=0}^{n-1}a_kz^k$? Kunci singkat: $r>\max(1,\sum_{k=0}^{n-1}|a_k|)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti topologis klasik Hatcher/Munkres atas Teorema Dasar Aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pembedaan sifat invarian topologis vs homotopi</em>, subbab ini membangun landasan langsung menuju <em>Aplikasi pada Teorema Titik Tetap Brouwer 2D</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi bahwa $|z^n|>|\sum_{k=0}^{n-1}a_kz^k|$ berlaku di seluruh lingkaran berjari-jari $r$ besar.</p>

  </details>

  <details>
  <summary><h3>D. Aplikasi pada Teorema Titik Tetap Brouwer 2D</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan sintesis penuh pembuktian bahwa setiap peta kontinu $f:D^2\to D^2$ memiliki minimal satu titik tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan sintesis penuh pembuktian bahwa setiap peta kontinu $f:D^2\to D^2$ memiliki minimal satu titik tetap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Andaikan ada peta kontinu $f:D^2\to D^2$ tanpa titik tetap; konstruksikan retraksi kontinu $r:D^2\to S^1$, yang mustahil berdasarkan $\pi_1(S^1)\cong\mathbb{Z}$.</li><li>Untuk tiap $x\in D^2$, tarik sinar dari $f(x)$ melalui $x$ dan tentukan titik potong uniknya $r(x)$ dengan lingkaran batas $S^1$.</li><li>untuk $x\in S^1$, sinar dari $f(x)$ menuju $x$ langsung memotong $S^1$ di $x$ sendiri sehingga $r(x)=x$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Andaikan ada peta kontinu $f:D^2\to D^2$ tanpa titik tetap; konstruksikan retraksi kontinu $r:D^2\to S^1$, yang mustahil berdasarkan $\pi_1(S^1)\cong\mathbb{Z}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap $x\in D^2$, tarik sinar dari $f(x)$ melalui $x$ dan tentukan titik potong uniknya $r(x)$ dengan lingkaran batas $S^1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $x\in S^1$, sinar dari $f(x)$ menuju $x$ langsung memotong $S^1$ di $x$ sendiri sehingga $r(x)=x$. Latihan: mengapa rumus titik potong $r(x)$ kontinu? Kunci singkat: akar positif persamaan kuadrat $\|f(x)+u(x-f(x))\|^2=1$ memiliki diskriminan selalu positif.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap 2D; generalisasi $n$-dimensi dirujuk ke teori homologi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Aplikasi pada Teorema Dasar Aljabar</em>, subbab ini membangun landasan langsung menuju <em>Pengantar invarian aljabar berikutnya</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 (Deformation Retracts and Homotopy Type)). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan teorema berlaku juga pada ruang tak tertutup seperti bola buka $B^2$ (kontra-contoh: translasi kecil).</p>

  </details>

  <details>
  <summary><h3>E. Pengantar invarian aljabar berikutnya</h3></summary>

  <p><strong>Catatan:</strong> Memetakan posisi grup pokok dalam lanskap topologi aljabar menuju ruang berkover dan homologi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi grup pokok dalam lanskap topologi aljabar menuju ruang berkover dan homologi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Setelah $\pi_1$ dan komputasi dasarnya dikuasai, dua alat alami berikutnya ialah Teorema Seifert–van Kampen (untuk gabungan ruang) dan ruang berkover (untuk mengklasifikasikan subgrup $\pi_1$).</li><li>Hubungkan kebutuhan komputasi nyata: ruang kompleks dipecah menjadi potongan sederhana (van Kampen) atau dibuka lilitannya ke penutup universal (ruang berkover).</li><li>pada $\mathbb{R}P^2$, penutup universal $S^2\to\mathbb{R}P^2$ berlembar $2$ langsung membuktikan $\pi_1(\mathbb{R}P^2)\cong\mathbb{Z}/2\mathbb{Z}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah $\pi_1$ dan komputasi dasarnya dikuasai, dua alat alami berikutnya ialah Teorema Seifert–van Kampen (untuk gabungan ruang) dan ruang berkover (untuk mengklasifikasikan subgrup $\pi_1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungkan kebutuhan komputasi nyata: ruang kompleks dipecah menjadi potongan sederhana (van Kampen) atau dibuka lilitannya ke penutup universal (ruang berkover).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\mathbb{R}P^2$, penutup universal $S^2\to\mathbb{R}P^2$ berlembar $2$ langsung membuktikan $\pi_1(\mathbb{R}P^2)\cong\mathbb{Z}/2\mathbb{Z}$. Latihan: mana alat yang paling langsung menghitung $\pi_1(S^1\vee S^1)$? Kunci singkat: Teorema Seifert–van Kampen.</p>

  <h4>Batas Cakupan</h4>
  <p>Peta jalan singkat ke buku-buku lanjutan Rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Aplikasi pada Teorema Titik Tetap Brouwer 2D</em>, subbab ini membangun landasan langsung menuju <em>Model kuosien persegi I x I -> T2</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung seluruh grup pokok ruang kompleks hanya dengan definisi langsung tanpa alat dekomposisi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus grup pokok torus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kajian kasus grup pokok torus secara runtut melalui: Model kuosien persegi I x I -> T2, Generator meridian a dan longitudinal b, Bukti geometris komutativitas ab = ba, Menentukan kelas (m, n) lewat bidang penutup R2, Kurva tertutup sederhana dan syarat koprima, Sintesis komparatif torus, bola, dan angka delapan. Seluruh definisi, pembuktian, dan latihan merujuk literatur baku topologi aljabar.</p>

  <details>
  <summary><h3>A. Model kuosien persegi I x I -> T2</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan torus $T^2$ baik sebagai hasil kali $S^1\times S^1$ maupun hasil tempel tepi persegi satuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan torus $T^2$ baik sebagai hasil kali $S^1\times S^1$ maupun hasil tempel tepi persegi satuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Torus $T^2$ diperoleh dari $[0,1]^2$ dengan mengidentifikasi $(s,0)\sim(s,1)$ dan $(0,t)\sim(1,t)$, serta homeomorfik dengan $S^1\times S^1$.</li><li>Definisikan peta kuosien $q(s,t)=(e^{2\pi i s},e^{2\pi i t})$ lalu terapkan sifat kompak-Hausdorff untuk memastikan homeomorfisma ruang kuosien ke $S^1\times S^1$.</li><li>keempat sudut $(0,0),(1,0),(0,1),(1,1)$ seluruhnya runtuh menjadi satu titik pangkal $x_0=(1,1)$ pada torus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Torus $T^2$ diperoleh dari $[0,1]^2$ dengan mengidentifikasi $(s,0)\sim(s,1)$ dan $(0,t)\sim(1,t)$, serta homeomorfik dengan $S^1\times S^1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan peta kuosien $q(s,t)=(e^{2\pi i s},e^{2\pi i t})$ lalu terapkan sifat kompak-Hausdorff untuk memastikan homeomorfisma ruang kuosien ke $S^1\times S^1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keempat sudut $(0,0),(1,0),(0,1),(1,1)$ seluruhnya runtuh menjadi satu titik pangkal $x_0=(1,1)$ pada torus. Latihan: menjadi apa keempat sisi persegi setelah penempelan? Kunci singkat: dua lingkaran $a$ dan $b$ yang berpotongan di $x_0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Kesetaraan antara model produk dan model poligon fundamental torus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Pengantar invarian aljabar berikutnya</em>, subbab ini membangun landasan langsung menuju <em>Generator meridian a dan longitudinal b</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 &amp; §60: Fundamental Groups of Some Surfaces). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah menempelkan arah panah sehingga menghasilkan botol Klein atau bidang projektif.</p>

  </details>

  <details>
  <summary><h3>B. Generator meridian a dan longitudinal b</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi dua gelung pembangun utama $a$ dan $b$ pada model kuosien dan model permukaan 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi dua gelung pembangun utama $a$ dan $b$ pada model kuosien dan model permukaan 3D.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Dua generator $\pi_1(T^2,x_0)$ adalah $a(s)=q(s,0)$ (lingkaran mendatar) dan $b(s)=q(0,s)$ (lingkaran tegak) yang bertemu tepat di titik pangkal $x_0$.</li><li>Verifikasi melalui peta proyeksi $p_1,p_2:T^2\to S^1$ bahwa $\Psi(a)=(1,0)$ dan $\Psi(b)=(0,1)$, yakni basis baku $\mathbb{Z}^2$.</li><li>memutar sekeliling tabung torus sepanjang lubang tengah sesuai dengan generator $b$, sedangkan melingkari penampang pipa sesuai generator $a$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua generator $\pi_1(T^2,x_0)$ adalah $a(s)=q(s,0)$ (lingkaran mendatar) dan $b(s)=q(0,s)$ (lingkaran tegak) yang bertemu tepat di titik pangkal $x_0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi melalui peta proyeksi $p_1,p_2:T^2\to S^1$ bahwa $\Psi(a)=(1,0)$ dan $\Psi(b)=(0,1)$, yakni basis baku $\mathbb{Z}^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memutar sekeliling tabung torus sepanjang lubang tengah sesuai dengan generator $b$, sedangkan melingkari penampang pipa sesuai generator $a$. Latihan: apa citra $a*b$ di bawah $\Psi$? Kunci singkat: $(1,1)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Keterkaitan eksplisit antara geometri permukaan dan basis aljabar $\mathbb{Z}^2$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Model kuosien persegi I x I -> T2</em>, subbab ini membangun landasan langsung menuju <em>Bukti geometris komutativitas ab = ba</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar peran $(1,0)$ dan $(0,1)$ secara tidak konsisten di tengah perhitungan.</p>

  </details>

  <details>
  <summary><h3>C. Bukti geometris komutativitas ab = ba</h3></summary>

  <p><strong>Catatan:</strong> Melihat langsung relasi $a*b\simeq_p b*a$ dari isi dua-dimensi persegi satuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melihat langsung relasi $a*b\simeq_p b*a$ dari isi dua-dimensi persegi satuan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Pada persegi satuan $[0,1]^2$, jalur tepi bawah lalu kanan ($a*b$) dapat dideformasi lurus melintasi bagian dalam persegi menuju jalur tepi kiri lalu atas ($b*a$).</li><li>Tulis homotopi lurus di dalam $[0,1]^2$ antara dua lintasan patah tersebut, lalu proyeksikan melalui peta kuosien $q:[0,1]^2\to T^2$.</li><li>secara aljabar, kata batas persegi adalah $aba^{-1}b^{-1}$, yang membungkus cakram dalam sehingga homotopik dengan gelung konstan $c_{x_0}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada persegi satuan $[0,1]^2$, jalur tepi bawah lalu kanan ($a*b$) dapat dideformasi lurus melintasi bagian dalam persegi menuju jalur tepi kiri lalu atas ($b*a$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis homotopi lurus di dalam $[0,1]^2$ antara dua lintasan patah tersebut, lalu proyeksikan melalui peta kuosien $q:[0,1]^2\to T^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: secara aljabar, kata batas persegi adalah $aba^{-1}b^{-1}$, yang membungkus cakram dalam sehingga homotopik dengan gelung konstan $c_{x_0}$. Latihan: mengapa argumen ini gagal pada $S^1\vee S^1$? Kunci singkat: tidak ada isi 2-dimensi yang menambal persegi.</p>

  <h4>Batas Cakupan</h4>
  <p>Visualisasi paling jernih asal-usul relasi komutatif $ab=ba$ dalam topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Generator meridian a dan longitudinal b</em>, subbab ini membangun landasan langsung menuju <em>Menentukan kelas (m, n) lewat bidang penutup R2</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 &amp; §60: Fundamental Groups of Some Surfaces). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gelung $a*b$ dan $b*a$ sama persis sebagai kurva titik demi titik di permukaan torus.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan kelas (m, n) lewat bidang penutup R2</h3></summary>

  <p><strong>Catatan:</strong> Mengangkat gelung pada torus ke kisi bilangan bulat $\mathbb{Z}^2\subset\mathbb{R}^2$ untuk membaca kelasnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengangkat gelung pada torus ke kisi bilangan bulat $\mathbb{Z}^2\subset\mathbb{R}^2$ untuk membaca kelasnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Peta $p:\mathbb{R}^2\to T^2$, $p(x,y)=(e^{2\pi i x},e^{2\pi i y})$, adalah penutup universal torus dengan serat $p^{-1}(x_0)=\mathbb{Z}^2$.</li><li>Angkat sembarang gelung $\gamma$ di $T^2$ mulai dari $(0,0)\in\mathbb{R}^2$; koordinat ujung akhir $\tilde{\gamma}(1)=(m,n)\in\mathbb{Z}^2$ langsung memberi kelas $[\gamma]=(m,n)$.</li><li>gelung $p(3s,2s)=(e^{6\pi i s},e^{4\pi i s})$ pada $T^2$ diangkat dari $(0,0)$ menjadi segmen lurus $(3s,2s)$ di $\mathbb{R}^2$ berujung di $(3,2)$, jadi kelasnya $(3,2)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta $p:\mathbb{R}^2\to T^2$, $p(x,y)=(e^{2\pi i x},e^{2\pi i y})$, adalah penutup universal torus dengan serat $p^{-1}(x_0)=\mathbb{Z}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Angkat sembarang gelung $\gamma$ di $T^2$ mulai dari $(0,0)\in\mathbb{R}^2$; koordinat ujung akhir $\tilde{\gamma}(1)=(m,n)\in\mathbb{Z}^2$ langsung memberi kelas $[\gamma]=(m,n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gelung $p(3s,2s)=(e^{6\pi i s},e^{4\pi i s})$ pada $T^2$ diangkat dari $(0,0)$ menjadi segmen lurus $(3s,2s)$ di $\mathbb{R}^2$ berujung di $(3,2)$, jadi kelasnya $(3,2)$. Latihan: berapa kali gelung kelas $(2,5)$ dan kelas $(4,10)$ berbeda? Kunci singkat: $(4,10)=2\cdot(2,5)$ (dua kali lipat lilitan).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar geometris penutup universal torus sebagai pendamping teorema produk.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Bukti geometris komutativitas ab = ba</em>, subbab ini membangun landasan langsung menuju <em>Kurva tertutup sederhana dan syarat koprima</em>. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan ujung pengangkat berada di titik non-bulat untuk gelung yang tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Kurva tertutup sederhana dan syarat koprima</h3></summary>

  <p><strong>Catatan:</strong> Mengaitkan bilangan lilitan $(m,n)$ dengan keberadaan wakil kurva tertutup sederhana (tanpa potong-diri) pada torus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan bilangan lilitan $(m,n)$ dengan keberadaan wakil kurva tertutup sederhana (tanpa potong-diri) pada torus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Kelas non-trivial $(m,n)\in\pi_1(T^2)\setminus\{(0,0)\}$ memiliki wakil kurva tertutup sederhana jika dan hanya jika $\gcd(m,n)=1$.</li><li>Untuk $(m,n)$ koprima, proyeksi segmen garis lurus $s\mapsto (ms,ns)$ di $\mathbb{R}^2$ tidak memuat titik kisi di bagian dalamnya sehingga bebas perpotongan diri di $T^2$.</li><li>kelas $(2,3)$ terwakili kurva tertutup sederhana (trefoil pada torus di $\mathbb{R}^3$), sedangkan $(2,2)$ tidak sederhana.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas non-trivial $(m,n)\in\pi_1(T^2)\setminus\{(0,0)\}$ memiliki wakil kurva tertutup sederhana jika dan hanya jika $\gcd(m,n)=1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $(m,n)$ koprima, proyeksi segmen garis lurus $s\mapsto (ms,ns)$ di $\mathbb{R}^2$ tidak memuat titik kisi di bagian dalamnya sehingga bebas perpotongan diri di $T^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelas $(2,3)$ terwakili kurva tertutup sederhana (trefoil pada torus di $\mathbb{R}^3$), sedangkan $(2,2)$ tidak sederhana. Latihan: sebutkan kelas kurva torus $(p,q)$-knot yang sederhana; kunci singkat: setiap pasang $(p,q)$ dengan $\gcd(p,q)=1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup kajian kasus torus yang mengaitkan teori bilangan dasar dengan topologi permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan kerangka dari <em>Menentukan kelas (m, n) lewat bidang penutup R2</em>, subbab ini membangun landasan langsung menuju <em>Sintesis komparatif torus, bola, dan angka delapan</em>. <em>Sumber:</em> Munkres, J. R. (2000). <em>Topology</em> (2nd ed., §58 &amp; §60: Fundamental Groups of Some Surfaces). Prentice Hall.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kelipatan $(km,kn)$ untuk $k\ge 2$ dapat diwakili kurva sederhana pada torus.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis komparatif torus, bola, dan angka delapan</h3></summary>

  <p><strong>Catatan:</strong> Merangkum kontras lengkap tiga permukaan/ruang dasar berdasarkan grup pokoknya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum kontras lengkap tiga permukaan/ruang dasar berdasarkan grup pokoknya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Tiga model utama berbeda secara mendasar: bola $S^2$ ($\{0\}$, tanpa lubang 1D), torus $T^2$ ($\mathbb{Z}^2$, abelian berpangkat 2), dan angka delapan $S^1\vee S^1$ ($F_2$, non-abelian bebas berpangkat 2).</li><li>Bandingkan empat kriteria sekaligus: (1) generator, (2) ada/tiada relasi 2-sel, (3) sifat komutatif, dan (4) keberadaan subruang penutup sederhana.</li><li>meskipun $T^2$ dan $S^1\vee S^1$ sama-sama dibangun dari dua lingkaran $a,b$, tambahan satu sel persegi pada $T^2$ cukup untuk mengubah $F_2$ menjadi abelianisasi $\mathbb{Z}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga model utama berbeda secara mendasar: bola $S^2$ ($\{0\}$, tanpa lubang 1D), torus $T^2$ ($\mathbb{Z}^2$, abelian berpangkat 2), dan angka delapan $S^1\vee S^1$ ($F_2$, non-abelian bebas berpangkat 2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan empat kriteria sekaligus: (1) generator, (2) ada/tiada relasi 2-sel, (3) sifat komutatif, dan (4) keberadaan subruang penutup sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun $T^2$ dan $S^1\vee S^1$ sama-sama dibangun dari dua lingkaran $a,b$, tambahan satu sel persegi pada $T^2$ cukup untuk mengubah $F_2$ menjadi abelianisasi $\mathbb{Z}^2$. Latihan: apa hubungan grup antara $F_2$ dan $\mathbb{Z}^2$? Kunci singkat: $\mathbb{Z}^2\cong F_2/[F_2,F_2]$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku yang menjembatani $\pi_1$ dasar ke abelianisasi dan teori ruang berkover.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum seluruh alur pembahasan setelah <em>Kurva tertutup sederhana dan syarat koprima</em> sebagai jembatan ke Teorema Seifert–van Kampen dan ruang berkover. <em>Sumber:</em> Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 1, §1.1: Basic Constructions). Cambridge University Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah generator dengan kesamaan struktur grup pokok.</p>

  </details>

</details>
