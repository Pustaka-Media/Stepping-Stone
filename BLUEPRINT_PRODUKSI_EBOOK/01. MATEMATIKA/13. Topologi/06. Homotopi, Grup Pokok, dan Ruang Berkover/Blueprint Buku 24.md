<h1>Homotopi, Tipe Homotopi, dan Deformasi-Retraksi</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang 13. Topologi | Rumpun 06. Homotopi, Grup Pokok, dan Ruang Berkover | Blueprint Buku 24</p>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> Homotopi antar-pemetaan kontinu, homotopi relatif terhadap subruang dan titik ujung, relasi ekuivalensi homotopi, kesetaraan tipe homotopi, retraksi dan deformasi-retraksi, ruang kontraktif, sifat perpanjangan homotopi (HEP), dan invarian homotopi dasar. Homotopi ordo tinggi beserta koherensinya menjadi milik jenjang lanjut, dan teori grup dasar yang dipakai dalam grup pokok menjadi milik cabang Aljabar Buku 12–16.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press. ISBN 978-0-521-79540-1 (Chapter 0: Some Underlying Geometric Notions, hlm. 1–23).</li>
  <li><strong>[S2]</strong> May, J. P. (1999). <em>A Concise Course in Algebraic Topology</em>. University of Chicago Press. ISBN 978-0-226-51183-2 (Bab 1 &amp; Bab 6).</li>
  <li><strong>[S3]</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Prentice Hall. §51 Homotopy of Paths &amp; §58 Deformation Retracts.</li>
  <li><strong>[S4]</strong> Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em>. Dover Publications (cetak ulang ed. ke-2, 1978). ISBN 978-0-486-68735-3.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan deformasi kontinu antara dua pemetaan $f,g:X\to Y$ sebagai bahasa formal untuk menangkap kesamaan "bentuk" yang lebih lentur daripada homeomorfisma.</p>

  <details>
  <summary><h3>A. Dua pemetaan yang dapat diubah secara kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan definisi formal homotopi pada ruang produk $X\times I$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi homotopi $H:X\times[0,1]\to Y$ dan memverifikasi ketiga syarat utamanya.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan peran parameter waktu $t\in I=[0,1]$ yang menginterpolasi pemetaan awal $f=H(\cdot,0)$ ke pemetaan akhir $g=H(\cdot,1)$. Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pemetaan kontinu $f,g:X\to Y$ disebut <em>homotopik</em> ($f\simeq g$) jika ada pemetaan kontinu $H:X\times I\to Y$ sedemikian sehingga $H(x,0)=f(x)$ dan $H(x,1)=g(x)$ untuk semua $x\in X$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan rumus $H(x,t)$; 2) Periksa kekontinuan serentak terhadap pasangan $(x,t)$ di topologi produk $X\times I$; 3) Verifikasi syarat batas $H(x,0)=f(x)$ dan $H(x,1)=g(x)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: homotopi garis lurus $H(x,t)=(1-t)f(x)+tg(x)$ menghubungkan sebarang dua fungsi kontinu $f,g:X\to\mathbb{R}^n$; latihan: buktikan $f(x)=x^2$ dan $g(x)=\sin x$ homotopik sebagai pemetaan $\mathbb{R}\to\mathbb{R}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas homotopi kontinu ($C^0$), bukan isotopi atau homotopi diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan studi pemetaan kontinu dari Topologi Umum (Buku 11–18) dan mengantar ke Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kekontinuan $H(x,t)$ terhadap $x$ saja untuk tiap $t$ tetap, dan lupa mengecek kekontinuan terhadap pasangan $(x,t)$.</p>
  </details>

  <details>
  <summary><h3>B. Homotopi garis lurus pada ruang konveks</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan geometri konveks sebagai sumber homotopi paling mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa setiap dua pemetaan kontinu ke himpunan konveks $C\subset\mathbb{R}^n$ selalu homotopik.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah syarat konveksitas: $(1-t)y_1+ty_2\in C$ untuk semua $y_1,y_2\in C$ dan $t\in[0,1]$. Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $C\subset\mathbb{R}^n$ disebut <em>konveks</em> bila ruas garis penghubung sebarang dua titiknya termuat utuh di $C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $f(X)\subset C$ dan $g(X)\subset C$; 2) Susun $H(x,t)=(1-t)f(x)+tg(x)$; 3) Gunakan konveksitas agar citra tetap di $C$ dan kekontinuan aljabar untuk memverifikasi $H$ kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap dua pemetaan ke cakram tertutup $D^2$ atau bola terbuka $B^n$ saling homotopik; latihan: jelaskan mengapa homotopi garis lurus gagal pada lingkaran $S^1$ untuk $f(x)=x$ dan $g(x)=-x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan kodomain yang tertanam sebagai subhimpunan konveks di $\mathbb{R}^n$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pembuktian sifat kontraktif cakram dan selang di Bab 5 dan 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $H(x,t)=(1-t)f(x)+tg(x)$ pada ruang berlubang seperti $\mathbb{R}^2\setminus\{0\}$ tanpa mengecek titik asal.</p>
  </details>

  <details>
  <summary><h3>C. Homotopi geodetik pada bola $S^n$ untuk peta tak antipodal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menormalisasi homotopi garis lurus agar tetap berada di permukaan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi homotopi kontinu antara $f,g:X\to S^n$ bila $f(x)\ne -g(x)$ untuk semua $x\in X$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan kapan penyebut $\|(1-t)f(x)+tg(x)\|$ tidak pernah bernilai nol. Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua vektor satuan $u,v\in S^n$ bersifat <em>antipodal</em> jika $u=-v$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa $(1-t)f(x)+tg(x)=0$ hanya terjadi bila $t=1/2$ dan $f(x)=-g(x)$; 2) Karena tidak ada titik antipodal, norma selalu positif; 3) Definisikan $H(x,t)=\frac{(1-t)f(x)+tg(x)}{\|(1-t)f(x)+tg(x)\|}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $f:S^n\to S^n$ bukan pemetaan surjektif (melewatkan satu titik $p$), maka $f$ homotopik ke pemetaan konstan $-p$ karena $f(x)\ne -(-p)=p$ di mana-mana; latihan: buktikan setiap pemetaan kontinu $S^1\to S^2$ tak surjektif bersifat nulhomotopik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila terdapat titik $x$ dengan $f(x)=-g(x)$.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas teknik konveks Bab 1.B ke ruang lengkung $S^n$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek kemungkinan vektor $(1-t)f(x)+tg(x)$ melewati titik asal sebelum membagi dengan normanya.</p>
  </details>

  <details>
  <summary><h3>D. Pemetaan nulhomotopik dan ruang target sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan istilah pemetaan yang dapat diciutkan menjadi satu titik konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah suatu pemetaan kontinu $f:X\to Y$ homotopik ke pemetaan konstan $c_{y_0}(x)=y_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa nulhomotopik memisahkan pemetaan "trivial secara topologis" dari pemetaan esensial (seperti $\text{id}_{S^1}$). Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $f:X\to Y$ disebut <em>nulhomotopik</em> bila $f\simeq c_{y_0}$ untuk suatu $y_0\in Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih titik target $y_0\in Y$; 2) Bangun homotopi $H:X\times I\to Y$ dengan $H(x,0)=f(x)$ dan $H(x,1)=y_0$; 3) Uji keterhubungan lintasan bila $c_{y_0}\simeq c_{y_1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemetaan inklusi $i:S^1\hookrightarrow\mathbb{R}^2$ nulhomotopik lewat $H(z,t)=(1-t)z$; latihan: buktikan bahwa jika $Y$ terhubung lintasan, sifat nulhomotopik tidak bergantung pada pilihan $y_0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fakta bahwa $\text{id}_{S^1}$ tidak nulhomotopik dibuktikan pada cabang grup pokok (Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke definisi ruang kontraktif di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pemetaan konstan ke $y_0$ dan ke $y_1$ selalu homotopik bahkan saat $Y$ tidak terhubung lintasan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun homotopi eksplisit pada lintasan dan bidang</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan rumus $H(x,t)$ bebas loncatan dan verifikasi syarat batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rumus homotopi eksplisit antara dua lintasan berbeda yang memetakan $[0,1]\to\mathbb{R}^2\setminus\{0\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Mencoba interpolasi sudut polar ketika lintasan berada di setengah bidang kanan $x\gt 0$. Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $\mathbb{R}^2\setminus\{0\}$, lintasan dalam koordinat polar $(r(s),\theta(s))$ dapat dideformasi terpisah pada komponen jari-jari dan sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $f(s)=(r_1(s),\theta_1(s))$ dan $g(s)=(r_2(s),\theta_2(s))$; 2) Interpolasi linier $r(s,t)=(1-t)r_1(s)+tr_2(s)\gt 0$ dan $\theta(s,t)=(1-t)\theta_1(s)+t\theta_2(s)$; 3) Periksa kekontinuan pada $[0,1]\times[0,1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada setengah bidang kanan $x>0$, busur $f(s)=e^{i\frac{\pi}{2}(s-1/2)}$ ($r_0=1$) dideformasikan secara polar ke $g(s)=2e^{i\frac{\pi}{2}(s-1/2)}$ ($r_1=2$) lewat $r(s,t)=1+t$ dan $\theta(s,t)=\frac{\pi}{2}(s-1/2)$, menghindari titik asal. Latihan: konstruksikan homotopi polar antara $f(s)=e^{i\pi s/4}$ dan $g(s)=3e^{i\pi s/3}$ di $x>0$ (kunci singkat: $r(s,t)=1+2t$, $\theta(s,t)=(1-t)\frac{\pi s}{4}+t\frac{\pi s}{3}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lilitan mengelilingi titik asal yang mengubah indeks lilitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pembuka bagi homotopi relatif titik ujung di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi linier dua sudut $0$ dan $2\pi$ padahal kedua sudut merepresentasikan titik yang sama di $S^1$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah deformasi menjaga seluruh titik tetap di kodomain</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan paling sering saat menulis rumus homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan suatu rumus homotopi "keluar" dari ruang target $Y$.</p>
  <h4>Poin bahasan</h4>
  <p>Memeriksa titik-titik nol penyebut, batas kuadran, atau lubang yang dilarang pada $Y$. Konsep dasar deformasi kontinu merujuk pada [S1] Ch. 0 hlm. 3 dan [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homotopi $H:X\times I\to Y$ sah hanya jika citra $H(X\times I)\subset Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Selesaikan persamaan titik terlarang (mis. $H(x,t)=0$ untuk $Y=\mathbb{R}^2\setminus\{0\}$); 2) Periksa apakah solusi $(x,t)$ jatuh di dalam $X\times[0,1]$; 3) Jika ya, rumus gagal dan wajib dimodifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H(s,t)=(1-t)e^{i\pi s}+te^{-i\pi s}$ pada $S^1$ (atau $\mathbb{C}\setminus\{0\}$) gagal karena di $s=1/2, t=1/2$, $H=0$; latihan: periksa apakah $H(s,t)=(1-t)(1,0)+t(0,1)$ tetap di $\mathbb{R}^2\setminus\{0\}$ (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada setiap kodomain dengan lubang atau kendala persamaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mencegah kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa $t=0$ dan $t=1$ tanpa menguji titik antara $0\lt t\lt 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Homotopi relatif titik ujung</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperketat definisi homotopi dengan mengunci nilai pemetaan pada suatu subruang $A\subset X$—terutama kedua titik ujung lintasan $A=\{0,1\}$.</p>

  <details>
  <summary><h3>A. Definisi homotopi relatif subruang $A$ ($\text{rel } A$)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sebagian titik domain tetap diam sepanjang proses deformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi $f\simeq g\;(\text{rel }A)$ dan membedakannya dari homotopi bebas.</p>
  <h4>Poin bahasan</h4>
  <p>Menambahkan syarat ketiga $H(a,t)=f(a)=g(a)$ untuk semua $a\in A$ dan semua $t\in[0,1]$. Homotopi relatif titik ujung mengikuti definisi path-homotopy pada [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $f,g:X\to Y$ yang sepakat pada $A\subset X$ disebut <em>homotopik relatif $A$</em> jika ada homotopi $H:X\times I\to Y$ dengan $H(a,t)=f(a)$ untuk seluruh $(a,t)\in A\times I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $f|_A=g|_A$ terlebih dahulu; 2) Tulis rumus $H(x,t)$; 3) Verifikasi syarat awal, akhir, serta kestabilan $H(a,t)=f(a)$ untuk seluruh $t\in I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $X=[0,1]$ dan $A=\{0,1\}$, homotopi ini disebut <em>path-homotopy</em> ($f\simeq_p g$); latihan: tunjukkan setiap <em>homotopi rel $A$</em> juga merupakan homotopi bebas, tetapi tidak sebaliknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subruang $A$ boleh berupa himpunan kosong (yang kembali ke homotopi bebas).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk deformasi-retraksi di Bab 7 dan grup pokok di Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyusun homotopi rel $A$ ketika $f(a)\ne g(a)$ pada suatu $a\in A$.</p>
  </details>

  <details>
  <summary><h3>B. Reparametrisasi lintasan sebagai homotopi titik ujung</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengubah kecepatan tempuh lintasan tidak mengubah kelas homotopinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $f\circ\varphi\simeq_p f$ untuk sebarang pemetaan kontinu $\varphi:I\to I$ dengan $\varphi(0)=0, \varphi(1)=1$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan sifat konveks $I=[0,1]$ untuk menginterpolasi $\varphi$ ke fungsi identitas $\text{id}_I$. Homotopi relatif titik ujung mengikuti definisi path-homotopy pada [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Reparametrisasi lintasan adalah komposisi $f\circ\varphi$ dengan $\varphi(0)=0$ dan $\varphi(1)=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk homotopi pada domain $G(s,t)=(1-t)s+t\varphi(s)$ di dalam $I$; 2) Verifikasi $G(0,t)=0$ dan $G(1,t)=1$; 3) Definisikan $H(s,t)=f(G(s,t))$ dan pastikan kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melintasi garis lurus dengan kecepatan $s^2$ vs kecepatan konstan $s$ homotopik rel $\{0,1\}$ lewat $H(s,t)=(1-t)s+ts^2$; latihan: buktikan hal yang sama untuk $\varphi(s)=\sin(\frac{\pi}{2}s)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah arah lintasan; pembalikan $\varphi(s)=1-s$ bukan reparametrisasi berujung tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sifat dasar penyusunan hukum asosiatif dan identitas di grup pokok.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $f\circ\varphi$ harus memiliki kecepatan konstan atau monoton untuk bisa homotopik ke $f$.</p>
  </details>

  <details>
  <summary><h3>C. Mengunci simpul <em>loop</em> (<em>based homotopy</em>)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan homotopi bebas dua lingkaran dari homotopi berdasar titik pangkal $x_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa dua <em>loop</em> dapat homotopik bebas meski berbeda pada homotopi berdasar titik pangkal.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah syarat $H(0,t)=H(1,t)=x_0$ pada <em>loop</em> $\gamma:[0,1]\to Y$ dengan $\gamma(0)=\gamma(1)=x_0$. Homotopi relatif titik ujung mengikuti definisi path-homotopy pada [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>based homotopy</em>, titik pangkal $x_0$ tidak boleh bergeser meninggalkan posisi awalnya selama waktu $t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi $A=\{0,1\}$ dan $x_0=\gamma(0)$; 2) Periksa apakah deformasi yang diusulkan menggeser titik $\gamma(0)$ sepanjang kurva $\beta(t)=H(0,t)$; 3) Jika $\beta$ tidak konstan, deformasi hanya bebas (bukan <em>rel $\{0,1\}$</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada anulus, <em>loop</em> mengelilingi lubang secara searah dan versi tergeser $180^\circ$ adalah homotopik bebas, sementara pada buket dua lingkaran $S^1\vee S^1$, konjugasi $aba^{-1}$ homotopik bebas dengan $b$ tetapi tidak homotopik rel titik pangkal; latihan: periksa $H(s,t)=e^{2\pi i(s+t)}$ pada $S^1$ (homotopi bebas, bukan <em>rel</em>!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan konjugasi kelas grup $\pi_1$ dibahas penuh di Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung pada peringatan kesalahan umum Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rotasi penuh $e^{2\pi i(s+t)}$ untuk mengklaim dua <em>loop</em> sama di grup pokok $\pi_1$.</p>
  </details>

  <details>
  <summary><h3>D. Homotopi garis lurus yang mengunci titik ujung</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa interpolasi konveks otomatis menjaga syarat $\text{rel }A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa jika $f|_A=g|_A$ pada ruang konveks $C\subset\mathbb{R}^n$, maka homotopi garis lurus otomatis relatif $A$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung $(1-t)f(a)+tg(a)=(1-t)f(a)+tf(a)=f(a)$. Homotopi relatif titik ujung mengikuti definisi path-homotopy pada [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homotopi garis lurus adalah <em>fixed-endpoint homotopy</em> setiap kali kedua fungsi sepakat di titik ujung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $a\in A$; 2) Substitusikan $g(a)=f(a)$ ke $(1-t)f(a)+tg(a)$; 3) Simpulkan nilainya tepat $f(a)$ tak bergantung $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap dua lintasan di $\mathbb{R}^2$ dengan titik awal $(0,0)$ dan titik akhir $(1,1)$ selalu <em>path-homotopic</em>; latihan: verifikasi untuk $f(s)=(s,s)$ dan $g(s)=(s,s^3)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila kodomain konveks atau berbentuk bintang tepat terhadap titik yang diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 1.B dan Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat <em>rel $A$</em> tidak terpenuhi jika $A$ memuat lebih dari dua titik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membedakan homotopi bebas dan relatif</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketelitian membaca syarat $H(a,t)=f(a)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tiga rumus $H(x,t)$ dan memutuskan apakah ia homotopi bebas, homotopi relatif $A$, atau bukan homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Menguji kasus $A=\{0,1\}$ pada lintasan di $\mathbb{R}^2$ dan $S^1$. Homotopi relatif titik ujung mengikuti definisi path-homotopy pada [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria tiga cek: (1) kontinu di $X\times I$, (2) batas $t=0,1$, (3) konstan di $A\times I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi $H(x,0)$ dan $H(x,1)$; 2) Evaluasi $H(a,t)$ untuk semua $a\in A$; 3) Tentukan kategori yang paling tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H(s,t)=(s, t\sin(\pi s))$ untuk $s\in[0,1]$ memberi $H(0,t)=(0,0)$ dan $H(1,t)=(1,0)$ (sah <em>rel $\{0,1\}$</em>!); sebaliknya $H(s,t)=(s+t,0)$ menggeser titik ujung (hanya homotopi bebas); latihan: uji $H(s,t)=(s, t(s-1/2))$ terhadap $A=\{0,1\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji eksistensi homotopi jika rumus belum diberikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan verifikasi sifat ekuivalensi pada Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah $H(a,t)$ bergantung pada $t$ di salah satu titik $a\in A$ saja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat homotopi sebagai kesetaraan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa relasi homotopi (baik bebas maupun relatif $A$) merupakan relasi ekuivalensi dan lestari terhadap komposisi pemetaan.</p>

  <details>
  <summary><h3>A. Pembuktian sifat refleksif dan simetris</h3></summary>
  <p><strong>Catatan:</strong> Menjamin setiap pemetaan homotopik ke dirinya sendiri dan arah waktu dapat dibalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis homotopi identitas dan homotopi balik secara lengkap dan kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun $H_{\text{ref}}(x,t)=f(x)$ dan $H_{\text{sym}}(x,t)=H(x,1-t)$ serta memeriksa syarat relatif $A$. Pembuktian refleksif, simetris, dan transitif serta sifat komposisi bersumber pada [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi simetris memanfaatkan homeomorfisma pembalik waktu $\rho:I\to I$, $\rho(t)=1-t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Refleksif: definisikan $H(x,t)=f(x)$ (komposisi proyeksi $X\times I\to X$ dengan $f$, kontinu); 2) Simetris: jika $H$ dari $f$ ke $g$, definisikan $\widetilde{H}(x,t)=H(x,1-t)$; 3) Verifikasi batas $t=0,1$ dan kestabilan $A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $H(x,t)=(1-t)f(x)+tg(x)$ menghubungkan $f\to g$, maka $\widetilde{H}(x,t)=tf(x)+(1-t)g(x)$ menghubungkan $g\to f$; latihan: periksa apakah $\widetilde{H}$ tetap relatif $A$ bila $H$ relatif $A$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada <em>seluruh</em> ruang topologi tanpa syarat metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan bersama subbab B untuk mendefinisikan kelas homotopi $[X,Y]$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjelaskan mengapa $H_{\text{ref}}(x,t)=f(x)$ kontinu sebagai fungsi dua variabel $(x,t)$.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian sifat transitif melalui lema perekatan</h3></summary>
  <p><strong>Catatan:</strong> Menyambung dua homotopi berurutan dengan mempercepat laju waktu masing-masing dua kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $f\simeq g$ dan $g\simeq h$ berimplikasi $f\simeq h$ memakai <em>Pasting Lemma</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Membagi selang waktu $[0,1]$ menjadi dua potongan tertutup $[0,1/2]$ dan $[1/2,1]$. Pembuktian refleksif, simetris, dan transitif serta sifat komposisi bersumber pada [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homotopi gabungan: $K(x,t)=H_1(x,2t)$ untuk $t\in[0,1/2]$ dan $K(x,t)=H_2(x,2t-1)$ untuk $t\in[1/2,1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan dua himpunan tertutup $C_1=X\times[0,1/2]$ dan $C_2=X\times[1/2,1]$; 2) Periksa kesepakatan pada irisan $X\times\{1/2\}$: $H_1(x,1)=g(x)=H_2(x,0)$; 3) Terapkan <em>Pasting Lemma</em> untuk menyimpulkan $K$ kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyambung homotopi $f(s)=s\to g(s)=s^2$ lalu $g\to h(s)=s^3$ menghasilkan fungsi sepotong-sepotong kontinu; latihan: buktikan sifat transitif tetap berlaku untuk homotopi <em>rel $A$</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan syarat $C_1,C_2$ keduanya <em>tertutup</em> di $X\times I$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan bukti bahwa $\simeq$ dan $\simeq\text{rel }A$ adalah relasi ekuivalensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi kesepakatan rumus pada $t=1/2$ saat memakai <em>Pasting Lemma</em>.</p>
  </details>

  <details>
  <summary><h3>C. Himpunan kelas homotopi $[X,Y]$</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan pemetaan kontinu ke dalam kelas-kelas deformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan notasi $[f]$ dan $[X,Y]$ serta arti kardinalitas $[X,Y]=1$.</p>
  <h4>Poin bahasan</h4>
  <p>Memperlihatkan bagaimana $[\{pt\}, Y]$ identik dengan himpunan komponen lintasan $\pi_0(Y)$. Pembuktian refleksif, simetris, dan transitif serta sifat komposisi bersumber pada [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$[X,Y]=C(X,Y)/\simeq$ adalah himpunan seluruh kelas ekuivalensi homotopi dari pemetaan kontinu $X\to Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil himpunan $C(X,Y)$; 2) Partisi berdasarkan relasi $\simeq$; 3) Tafsirkan setiap elemen $[f]$ sebagai "jenis deformasi" peta $X\to Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika $Y$ konveks, maka $[X,Y]$ hanya memiliki satu elemen untuk sebarang $X$ tak kosong; untuk $X=\{pt\}$, $[\{pt\},Y]=\pi_0(Y)$; latihan: hitung $|[S^0, \mathbb{R}\setminus\{0\}]|$ ($2\times 2=4$ kelas!).</p>
  <h4>Batas Cakupan</h4>
  <p>Himpunan $[X,Y]$ umumnya bukan grup kecuali $X=S^n$ atau ada struktur tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi notasi baku untuk tipe homotopi (Bab 4) dan $\pi_1$ (Buku 25).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $[X,Y]$ selalu memiliki struktur grup alami.</p>
  </details>

  <details>
  <summary><h3>D. Keserasian homotopi terhadap komposisi pemetaan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika $f_0\simeq f_1$ dan $g_0\simeq g_1$, maka $g_0\circ f_0\simeq g_1\circ f_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat <em>pre-composition</em> dan <em>post-composition</em> homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun dua homotopi sederhana $H_1(x,t)=g_0(F(x,t))$ dan $H_2(x,t)=G(f_1(x),t)$, lalu menyambungnya dengan transitivitas. Pembuktian refleksif, simetris, dan transitif serta sifat komposisi bersumber pada [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat komposisi ini memastikan kategori homotopi $\mathbf{hTop}$ terdefinisi dengan baik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Buktikan $g_0\circ f_0\simeq g_0\circ f_1$ melalui $g_0\circ F$; 2) Buktikan $g_0\circ f_1\simeq g_1\circ f_1$ melalui $G\circ(f_1\times\text{id}_I)$; 3) Gabungkan dengan sifat transitif Bab 3.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $f\simeq g$ pemetaan $X\to Y$ dan $h:Y\to Z$ kontinu, maka $h\circ f\simeq h\circ g$ langsung melalui $h\circ H$; latihan: periksa apakah syarat $\text{rel }A$ bertahan di bawah komposisi kiri $g_0\circ f_0\simeq g_0\circ f_1\;(\text{rel }A)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas abstraksi teori kategori penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung pembuktian kesetaraan tipe homotopi di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat $\text{rel } A$ otomatis berlaku pada komposisi $G(F(x,t),t)$ tanpa mengecek apakah $F(A\times I)$ dipetakan ke himpunan tempat $g_0$ dan $g_1$ sepakat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun bukti ekuivalensi untuk homotopi pasangan</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan teknik <em>Pasting Lemma</em> dan komposisi pada struktur baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa relasi homotopi pasangan $(X,A)\to(Y,B)$ merupakan relasi ekuivalensi.</p>
  <h4>Poin bahasan</h4>
  <p>Menuntut $H(a,t)\in B$ untuk seluruh $a\in A$ dan $t\in[0,1]$ sepanjang deformasi. Pembuktian refleksif, simetris, dan transitif serta sifat komposisi bersumber pada [S3] §51.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Homotopi pasangan $(X,A)\to(Y,B)$ adalah homotopi $H:X\times I\to Y$ dengan $H(A\times I)\subset B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa refleksif $f(A)\subset B\implies H(A\times I)\subset B$; 2) Periksa simetris dengan $1-t$; 3) Periksa transitif memakai <em>Pasting Lemma</em> dan pastikan citra $A\times I$ tetap di dalam $B$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: homotopi pasangan pada $(D^2,S^1)\to(D^2,S^1)$ menjaga tepi tetap di tepi meski titik boleh bergeser di $S^1$; latihan: bedakan homotopi pasangan $(X,A)\to(Y,B)$ dari homotopi relatif $A$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sebarang pasangan ruang topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sifat perpanjangan homotopi (HEP) di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan homotopi pasangan (syarat $H(A\times I)\subset B$) dengan homotopi <em>rel $A$</em> (syarat $H(a,t)=f(a)$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Kesetaraan tipe homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat relasi homotopi dari tingkat <em>pemetaan</em> ke tingkat <em>ruang</em>, mendefinisikan kapan dua ruang topologi dianggap "memiliki bentuk sama" secara homotopi ($X\simeq Y$).</p>

  <details>
  <summary><h3>A. Definisi ekuivalensi homotopi antar-ruang</h3></summary>
  <p><strong>Catatan:</strong> Mengendurkan syarat $g\circ f=\text{id}_X$ dan $f\circ g=\text{id}_Y$ menjadi homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi <em>homotopy equivalence</em> dan menulis kedua syarat komposisinya.</p>
  <h4>Poin bahasan</h4>
  <p>Menekankan perbedaan antara kesamaan titik demi titik (homeomorfisma) dan kesamaan hingga deformasi kontinu. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ruang $X,Y$ <em>bertipe homotopi sama</em> ($X\simeq Y$) jika ada pemetaan kontinu $f:X\to Y$ dan $g:Y\to X$ sehingga $g\circ f\simeq\text{id}_X$ dan $f\circ g\simeq\text{id}_Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rancang pemetaan maju $f:X\to Y$ dan pemetaan balik $g:Y\to X$; 2) Hitung komposisi $g\circ f$ lalu bangun homotopi ke $\text{id}_X$; 3) Hitung $f\circ g$ lalu bangun homotopi ke $\text{id}_Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $X=\mathbb{R}^2$ dan $Y=\{0\}$, ambil $f(x)=0$ dan $g(0)=0$; maka $f\circ g=\text{id}_Y$ dan $g\circ f=0\simeq\text{id}_X$ lewat $H(x,t)=tx$; latihan: buktikan setiap homeomorfisma adalah ekuivalensi homotopi.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengulas kriteria lemah Whitehead (<em>weak homotopy equivalence</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas langsung sifat komposisi Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu komposisi ($g\circ f\simeq\text{id}_X$) dan melupakan komposisi kedua ($f\circ g\simeq\text{id}_Y$).</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian tipe homotopi adalah relasi ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan klasifikasi "bertipe sama" membagi semesta ruang topologi secara rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat refleksif, simetris, dan transitif dari relasi $X\simeq Y$.</p>
  <h4>Poin bahasan</h4>
  <p>Menerapkan kompatibilitas komposisi Bab 3.D untuk membuktikan transitivitas. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X\simeq Y$ lewat $(f_1,g_1)$ dan $Y\simeq Z$ lewat $(f_2,g_2)$, maka pasangan kandidat untuk $X\simeq Z$ adalah $(f_2\circ f_1, g_1\circ g_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Refleksif: pakai $\text{id}_X$; 2) Simetris: tukar peran $f$ dan $g$; 3) Transitif: hitung $(g_1\circ g_2)\circ(f_2\circ f_1)=g_1\circ(g_2\circ f_2)\circ f_1\simeq g_1\circ\text{id}_Y\circ f_1=g_1\circ f_1\simeq\text{id}_X$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena silinder $\simeq S^1$ dan $S^1\simeq\mathbb{R}^2\setminus\{0\}$, maka silinder $\simeq\mathbb{R}^2\setminus\{0\}$; latihan: buktikan arah balik $(f_2\circ f_1)\circ(g_1\circ g_2)\simeq\text{id}_Z$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memakai sifat dasar kategori homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari tabel pengelompokan ruang pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menukar urutan invers komposisi menjadi $g_2\circ g_1$ alih-alih $g_1\circ g_2$.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa ekuivalensi homotopi lebih longgar dari homeomorfisma?</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan sifat topologis apa saja yang <em>gugur</em> di bawah tipe homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi contoh dua ruang bertipe homotopi sama yang berbeda dimensi, kekompakan, dan sifat lokal-Euklides.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan pasangan $([0,1], \{0\})$ dan $(S^1, \mathbb{R}^2\setminus\{0\})$. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat <em>kompak</em>, <em>dimensi topologis</em>, dan <em>lokal-Euklides</em> <strong>bukan</strong> invarian homotopi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih pasangan $X=[0,1], Y=\{0\}$; 2) Periksa bahwa $X\simeq Y$ walau $\dim(X)=1\ne 0=\dim(Y)$; 3) Bandingkan $S^1$ (kompak) dengan $\mathbb{R}^2\setminus\{0\}$ (tak kompak) namun $S^1\simeq\mathbb{R}^2\setminus\{0\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh garis $\mathbb{R}$, bidang $\mathbb{R}^2$, dan cakram pejal $D^3$ semuanya bertipe homotopi sama (yakni satu titik $\{pt\}$); latihan: berikan contoh dua ruang bertipe sama di mana yang satu <em>bukan</em> manifold.</p>
  <h4>Batas Cakupan</h4>
  <p>Membuka jalan bagi invarian yang <em>tahan</em> homotopi di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tepat perbedaan Buku 23 (dimensi/homeomorfisma) dan Buku 24 (homotopi).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua ruang bertipe homotopi sama pasti memiliki dimensi topologis sama.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi homotopi dan produk Kartesius</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan jika $X_1\simeq Y_1$ dan $X_2\simeq Y_2$, maka $X_1\times X_2\simeq Y_1\times Y_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun ekuivalensi homotopi produk $f_1\times f_2$ dan homotopi produknya.</p>
  <h4>Poin bahasan</h4>
  <p>Menjalankan dua homotopi secara bersamaan pada kedua koordinat produk. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $H_1:X_1\times I\to Y_1$ dan $H_2:X_2\times I\to Y_2$ homotopi, maka $H((x_1,x_2),t)=(H_1(x_1,t),H_2(x_2,t))$ kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan $f=f_1\times f_2$ dan $g=g_1\times g_2$; 2) Hitung $g\circ f=(g_1\circ f_1)\times(g_2\circ f_2)$; 3) Gunakan homotopi produk ke $\text{id}_{X_1}\times\text{id}_{X_2}=\text{id}_{X_1\times X_2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder $S^1\times[0,1]\simeq S^1\times\{0\}\cong S^1$; torus pejal $S^1\times D^2\simeq S^1$; latihan: tentukan ruang sederhana yang bertipe homotopi sama dengan $S^1\times\mathbb{R}^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada produk berhingga (maupun tak hingga dengan topologi produk).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung pada contoh-contoh di Bab 5 dan studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika $X\times I\simeq Y\times I$ maka $X$ harus homeomorfik ke $Y$ (salah!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membuktikan ekuivalensi homotopi melalui konstruksi eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan keempat komponen: $f$, $g$, $H_1$, dan $H_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara formal bahwa $\mathbb{R}^3\setminus\{(0,0,0)\}\simeq S^2$ dan $\mathbb{R}^2\setminus\{0\}\simeq S^1$.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai proyeksi radial $f(x)=x/\|x\|$ dan inklusi $g(u)=u$. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi radial $f:\mathbb{R}^n\setminus\{0\}\to S^{n-1}$ memenuhi $f\circ g=\text{id}_{S^{n-1}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $f(x)=x/\|x\|$ dan inklusi $g(u)=u$; 2) Verifikasi $f(g(u))=u/\|u\|=u$ (identitas tepat!); 3) Bangun $H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ dan cek penyebut $(1-t)+t/\|x\|\gt 0$ selalu positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $t\in[0,1]$ dan $\|x\|\gt 0$, faktor skalar $(1-t)+\frac{t}{\|x\|}$ adalah kombinasi konveks dua bilangan positif sehingga tak pernah nol; latihan: buktikan $\mathbb{R}^2\setminus\{(0,0)\}\simeq S^1$ dengan rumus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi contoh prototipe deformasi-retraksi di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan metode normalisasi Bab 1.C dan definisi Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengklaim $(1-t)x+t(x/\|x\|)$ selalu berada di $\mathbb{R}^n\setminus\{0\}$ tanpa membuktikan koefisien skalarnya positif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah pemetaan balik merupakan invers homotopi</h3></summary>
  <p><strong>Catatan:</strong> Mengecek konsistensi kedua arah pada dugaan ekuivalensi homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak kandidat $(f,g)$ yang hanya memenuhi <em>homotopy domination</em> (satu arah saja).</p>
  <h4>Poin bahasan</h4>
  <p>Membedakan $g\circ f\simeq\text{id}_X$ (<em>$Y$ mendominasi $X$</em>) dari kesetaraan penuh. Kesetaraan tipe homotopi dan perbandingan terhadap homeomorfisma merujuk pada [S1] Ch. 0 hlm. 3–4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X$ adalah <em>retraksi homotopi</em> dari $Y$ jika hanya diketahui $g\circ f\simeq\text{id}_X$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa $g\circ f\simeq\text{id}_X$; 2) Periksa terpisah $f\circ g\simeq\text{id}_Y$; 3) Jika hanya syarat pertama terpenuhi, nyatakan $Y$ mendominasi $X$, bukan setara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap ruang $Y$ tak kosong mendominasi titik $\{pt\}$ (ambil $f(pt)=y_0, g(y)=pt$), namun tidak setiap $Y$ setara dengan titik!; latihan: periksa apakah $S^1$ mendominasi $D^2$ (tidak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan penting sebelum membahas retraksi di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan umum pada pembuktian kesetaraan ruang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $X\simeq Y$ hanya dari eksistensi retraksi $r:X\to A$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Contoh ruang bertipe sama</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi geometris melalui deretan contoh klasik ruang yang tampak berbeda secara ukuran atau dimensi namun identik dalam dunia homotopi.</p>

  <details>
  <summary><h3>A. Selang, cakram, dan titik tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan seluruh himpunan konveks ke dalam kelas homotopi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $[0,1]$, $(0,1)$, $\mathbb{R}^n$, dan $D^n$ semuanya bertipe homotopi $\{pt\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan homotopi penyusutan linier ke titik pusat $x_0$. Contoh ruang bertipe homotopi sama disusun berdasarkan ilustrasi geometris [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang yang bertipe homotopi satu titik disebut <em>kontraktif</em> (dibahas formal di Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih satu titik $x_0\in C$; 2) Definisikan $f(x)=x_0$ dan $g(x_0)=x_0$; 3) Susun $H(x,t)=(1-t)x+tx_0$ di dalam $C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski $[0,1]$ kompak, $(0,1)$ tak kompak, dan $\mathbb{R}^{100}$ berdimensi 100, ketiganya identik secara homotopi; latihan: buktikan silinder tertutup berbatas $D^2\times[0,1]$ bertipe homotopi titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bagi himpunan berlubang seperti anulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira batas titik ujung pada $[0,1]$ menghalanginya diruntuhkan menjadi satu titik.</p>
  </details>

  <details>
  <summary><h3>B. Huruf-huruf alfabet sebagai kelas homotopi graf</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan contoh visual terkenal dari Hatcher [S1] Ch. 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan huruf kapital (tanpa ketebalan) seperti $A, B, C, D, E, O, P, T, X$ ke dalam kelas homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Mengempiskan cabang ujung bebas dan menebalkan/menipiskan garis hingga tersisa titik, $S^1$, atau buket dua lingkaran $S^1\vee S^1$. Contoh ruang bertipe homotopi sama disusun berdasarkan ilustrasi geometris [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf terhubung dengan $V$ simpul dan $E$ sisi bertipe homotopi buket sebanyak $E-V+1$ lingkaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Potong/runtuhkan seluruh cabang pohon yang bebas; 2) Hitung jumlah lubang independen $k=E-V+1$; 3) Klasifikasikan sebagai titik ($k=0$), $S^1$ ($k=1$), atau $\bigvee_k S^1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $C,E,F,G,H,I,J,K,L,M,N,S,T,U,V,W,X,Y,Z\simeq\{pt\}$; $A,D,O,P,Q,R\simeq S^1$; $B\simeq S^1\vee S^1$; latihan: tentukan tipe homotopi huruf-huruf tebal 2D seperti huruf <strong>O</strong> dan <strong>A</strong> bertinta tebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model huruf standar satu garis (bukan font serif aneh).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan intuisi meruntuhkan bentuk sebelum Bab 6–7 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap huruf <strong>A</strong> dan huruf <strong>O</strong> berbeda tipe homotopi karena <strong>A</strong> memiliki dua kaki.</p>
  </details>

  <details>
  <summary><h3>C. Silinder, pita Möbius, dan bidang tertusuk</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan tiga ruang 2D berbeda (satu tak orientabel!) yang seluruhnya setara dengan lingkaran $S^1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa silinder $S^1\times I$, pita Möbius $M$, dan $\mathbb{R}^2\setminus\{0\}$ semuanya bertipe homotopi $S^1$.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusutkan serat linier menuju lingkaran tengah (<em>core circle</em>). Contoh ruang bertipe homotopi sama disusun berdasarkan ilustrasi geometris [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pita Möbius $M$ dan silinder keduanya merupakan bundel garis atas $S^1$ sehingga sama-sama runtuh ke $S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada silinder: $H((\theta,s),t)=(\theta,(1-t)s)$; 2) Pada pita Möbius kuotien $[0,1]\times[-1,1]/\sim$: pastikan $H((x,y),t)=(x,(1-t)y)$ menghormati $(0,y)\sim(1,-y)$!; 3) Pada $\mathbb{R}^2\setminus\{0\}$: normalisasi radial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa konsistensi di sambungan pita Möbius: $H((0,y),t)=(0,(1-t)y)\sim(1,-(1-t)y)=H((1,-y),t)$! Terbukti terdefinisi baik; latihan: buktikan torus tertusuk satu titik $T^2\setminus\{p\}$ bertipe homotopi angka-8 ($S^1\vee S^1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap pita Möbius dan anulus diulas mendalam pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa <em>orientabilitas</em> pun bukan invarian homotopi untuk ruang tak tertutup!</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena pita Möbius tidak homeomorfik ke silinder maka tipe homotopinya juga harus berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Ruang $\mathbb{R}^3$ dikurangi garis atau lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Mengasah imajinasi deformasi 3D untuk komplemen kurva di ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi tipe homotopi $\mathbb{R}^3\setminus L$ (satu garis) dan $\mathbb{R}^3\setminus S^1$ (satu lingkaran).</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan $\mathbb{R}^3\setminus L\simeq S^1$ (seperti $\mathbb{R}^2\setminus\{0\}\times\mathbb{R}$) dan $\mathbb{R}^3\setminus S^1\simeq S^1\vee S^2$. Contoh ruang bertipe homotopi sama disusun berdasarkan ilustrasi geometris [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum, $\mathbb{R}^3\setminus L\cong(\mathbb{R}^2\setminus\{0\})\times\mathbb{R}\simeq S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk garis $L$ sumbu-$z$: pakai hasil produk Bab 4.D pada $(\mathbb{R}^2\setminus\{0\})\times\mathbb{R}$; 2) Untuk lingkaran $S^1$: bungkus lingkaran dengan torus tipis dan perlihatkan dua bola terpisah meruntuh menjadi $S^1\vee S^2$ (ilustrasi [S1] Ch. 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komplemen dua garis sejajar di $\mathbb{R}^3$ bertipe homotopi $(\mathbb{R}^2\setminus\{p,q\})\times\mathbb{R}\simeq S^1\vee S^1$; latihan: tentukan tipe homotopi $\mathbb{R}^3$ dikurangi satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti ketat $\mathbb{R}^3\setminus S^1\simeq S^1\vee S^2$ bersifat geometris intuitif dalam [S1] Ch. 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan lanjutan menuju klasifikasi ruang berkover.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka $\mathbb{R}^3\setminus L$ bertipe homotopi sama dengan $\mathbb{R}^3\setminus\{0\}\simeq S^2$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan tipe homotopi dua ruang majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketepatan intuisi pada ruang hasil gabungan (<em>wedge</em>) dan silang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah pasangan ruang berikut bertipe sama: (a) bola $S^2$ dan $\mathbb{R}^3\setminus\{0\}$; (b) $D^2\setminus\{0\}$ dan $S^1$; (c) $S^1\cup[-1,1]$ (lingkaran + diameter) dan $S^1\vee S^1$.</p>
  <h4>Poin bahasan</h4>
  <p>Memeriksa apakah mengempiskan ruas garis diameter menghasilkan buket dua lingkaran. Contoh ruang bertipe homotopi sama disusun berdasarkan ilustrasi geometris [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengempiskan subkompleks kontraktif (seperti diameter $[-1,1]$) mempertahankan tipe homotopi ruang kompleks CW.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada (a): proyeksi radial; 2) Pada (b): deformasi ke tepi $S^1$; 3) Pada (c): ciutkan diameter ke satu titik pusat $\to$ dua lingkaran bertemu di satu titik ($S^1\vee S^1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gambar huruf $\theta$ (lingkaran + diameter) bertipe homotopi sama dengan angka-8 ($S^1\vee S^1$); latihan: buktikan secara geometris bahwa <em>double torus</em> tertusuk bertipe homotopi buket 4 lingkaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema umum menciutkan subkompleks kontraktif dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke topik retraksi di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuang satu titik di tepi cakram ($D^2\setminus\{(1,0)\}$) juga bertipe homotopi $S^1$ (salah! itu masih kontraktif!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Retraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji pemetaan $r:X\to A$ yang mengunci subruang $A\subset X$ pada tempatnya, sebagai prasyarat langsung menuju deformasi-retraksi di Bab 7.</p>

  <details>
  <summary><h3>A. Definisi retraksi dan retrak</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan konsep "memproyeksikan ruang ke subruangnya tanpa menggerakkan subruang tersebut".</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dua syarat definisi retraksi $r:X\to A$ melalui inklusi $i:A\hookrightarrow X$.</p>
  <h4>Poin bahasan</h4>
  <p>Menekankan syarat aljabar $r\circ i=\text{id}_A$ (secara ekuivalen $r(a)=a$ untuk semua $a\in A$). Definisi retraksi dan contoh penghalang retraksi cakram ke lingkaran merujuk pada [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subruang $A\subset X$ disebut <em>retrak</em> dari $X$ jika ada pemetaan kontinu $r:X\to A$ sedemikian hingga $r(a)=a$ untuk setiap $a\in A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan rumus $r(x)$ dengan citra di $A$; 2) Verifikasi kekontinuan $r$; 3) Verifikasi identitas $r(a)=a$ untuk seluruh $a\in A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap titik tunggal $\{x_0\}\subset X$ selalu merupakan retrak via fungsi konstan $r(x)=x_0$; latihan: buktikan $\mathbb{R}\times\{0\}$ adalah retrak dari $\mathbb{R}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Retraksi tidak mewajibkan adanya homotopi $i\circ r\simeq\text{id}_X$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke deformasi-retraksi Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira retraksi selalu menghasilkan ekuivalensi homotopi antara $X$ dan $A$ (bantahan: $r:S^1\to\{1\}$).</p>
  </details>

  <details>
  <summary><h3>B. Sifat pewarisan dari retrak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat topologis apa saja yang diwarisi subruang $A$ dari ruang induk $X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan jika $A$ retrak dari $X$, maka sifat keterhubungan, keterhubungan lintasan, kekompakan, dan <em>fixed-point property</em> diwariskan ke $A$.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai fakta bahwa retraksi $r:X\to A$ adalah surjeksi kontinu. Definisi retraksi dan contoh penghalang retraksi cakram ke lingkaran merujuk pada [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ memiliki <em>fixed-point property</em> (setiap $f:X\to X$ kontinu punya titik tetap) dan $A$ retrak dari $X$, maka $A$ juga punya <em>fixed-point property</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil sembarang peta kontinu $g:A\to A$; 2) Bentuk komposisi $f=i\circ g\circ r:X\to X$; 3) Dapatkan titik tetap $f(x_0)=x_0$; 4) Karena $x_0=f(x_0)\in A$, peroleh $g(x_0)=x_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $[0,1]$ memiliki <em>fixed-point property</em> (teorema nilai antara), setiap retrak dari $[0,1]$ wajib berupa selang tertutup $[a,b]$; latihan: buktikan jika $X$ terhubung lintasan maka retrak $A$ juga terhubung lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pewarisan sifat grup pokok (injeksi $i_*:\pi_1(A)\hookrightarrow\pi_1(X)$ dibahas di Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk membuktikan tidak adanya retraksi $D^2\to S^1$ di subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa retraksi $r$ tidak perlu injektif saat mencoba mewariskan sifat Hausdorff secara keliru (sifat Hausdorff sudah otomatis diwarisi subruang!).</p>
  </details>

  <details>
  <summary><h3>C. Ketidaksamaan retraksi dan masalah $D^2\to S^1$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan antara <em>tidak adanya retraksi</em> $D^2\to S^1$ dan Teorema Titik Tetap Brouwer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara ketiadaan retraksi $r:D^2\to S^1$ dan eksistensi titik tetap pada $D^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Memperlihatkan konstruksi geometris terkenal: bila $f:D^2\to D^2$ tanpa titik tetap, tarik sinar dari $f(x)$ melalui $x$ hingga memotong $S^1$. Definisi retraksi dan contoh penghalang retraksi cakram ke lingkaran merujuk pada [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada retraksi kontinu dari cakram tertutup $D^2$ ke lingkaran batasnya $S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan ada $f:D^2\to D^2$ tanpa titik tetap ($f(x)\ne x$); 2) Definisikan $r(x)$ sebagai titik potong sinar $\vec{f(x)x}$ dengan $S^1$; 3) Verifikasi $r$ kontinu dan $r(a)=a$ untuk $a\in S^1$; 4) Kontradiksikan dengan ketiadaan retraksi $D^2\to S^1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebaliknya, <em>ada</em> retraksi kontinu dari $D^2\setminus\{0\}$ ke $S^1$ yaitu $r(x)=x/\|x\|$!; latihan: tunjukkan mengapa syarat <em>non-empty</em> dan <em>closed</em> pada $D^2$ penting bagi teorema titik tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti analitis bahwa tak ada retraksi $D^2\to S^1$ menggunakan grup pokok $\pi_1$ (Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi klasik terindah dari konsep retraksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun retraksi $D^2\to S^1$ memakai $x/\|x\|$ sambil lupa titik $(0,0)$ membuat penyebut nol.</p>
  </details>

  <details>
  <summary><h3>D. Retrak sebagai syarat perluasan pemetaan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan definisi retraksi ke bahasa perluasan fungsi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $A$ retrak dari $X$ jika dan hanya jika setiap pemetaan kontinu $f:A\to Y$ dapat diperluas menjadi $\tilde{f}:X\to Y$.</p>
  <h4>Poin bahasan</h4>
  <p>Memanfaatkan komposisi $\tilde{f}=f\circ r$ untuk arah maju, dan memilih $f=\text{id}_A$ untuk arah balik. Definisi retraksi dan contoh penghalang retraksi cakram ke lingkaran merujuk pada [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah perluasan: diberi $f:A\to Y$, carilah $\tilde{f}:X\to Y$ kontinu dengan $\tilde{f}|_A=f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) ($\Rightarrow$) Bila $r:X\to A$ retraksi, definisikan $\tilde{f}=f\circ r$ sehingga $\tilde{f}(a)=f(r(a))=f(a)$; 2) ($\Leftarrow$) Pilih $Y=A$ dan $f=\text{id}_A$, maka perluasan $\tilde{f}:X\to A$ adalah retraksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $S^1$ bukan retrak dari $D^2$, ada fungsi $S^1\to S^1$ (yakni $\text{id}_{S^1}$) yang tidak bisa diperluas ke $D^2$; latihan: buktikan setiap fungsi kontinu $\{0,1\}\to Y$ pada ruang $Y$ terhubung lintasan selalu dapat diperluas ke $[0,1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sebarang ruang topologi $X,Y$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan sifat perpanjangan homotopi (HEP) di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $\mathbb{R}$ memiliki teorema perluasan Tietze, maka $S^1$ juga mewarisi perluasan serupa.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari retraksi dan retrak tertutup</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan rumus eksplisit retraksi pada ruang hasil kali dan ruang berlubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi retraksi dari: (a) $\mathbb{R}^2\to [0,1]^2$, (b) $S^1\times[0,1]\to S^1\times\{0\}$, (c) $S^1\times[0,1]\to(\{1\}\times[0,1])$, dan (d) $D^2\setminus\{0\}\to S^1$.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai fungsi jepit (<em>clamp</em>) $\text{clamp}(x,0,1)=\min(\max(x,0),1)$ pada proyeksi ke kotak tertutup. Definisi retraksi dan contoh penghalang retraksi cakram ke lingkaran merujuk pada [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap subruang retrak di dalam ruang Hausdorff selalu merupakan subruang <em>tertutup</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi terlebih dahulu apakah $A$ tertutup di $X$ (jika $X$ Hausdorff dan $A$ tak tertutup, retraksi mustahil ada!); 2) Tulis rumus proyeksi kontinu; 3) Cek $r(a)=a$ pada seluruh $a\in A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada retraksi dari $[0,1]$ ke $(0,1)$ karena $(0,1)$ tidak tertutup di $[0,1]$ Hausdorff; latihan: buktikan secara singkat fakta umum: <em>retrak dari ruang Hausdorff pasti tertutup</em> (gunakan equalizer $r(x)=x$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji retraksi sederhana tanpa sifat homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan langkah tambahan menuju deformasi-retraksi di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari rumus retraksi ke subruang yang belum dicek ketertutupannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Deformasi retraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan konsep homotopi (Bab 1–2) dan retraksi (Bab 6) menjadi alat utama penyederhanaan ruang dalam topologi aljabar.</p>

  <details>
  <summary><h3>A. Definisi deformasi-retraksi kuat dan lemah</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konvensi Hatcher [S1] dan Munkres [S3] mengenai kestabilan subruang $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi <em>deformation retraction</em> dan menunjukkan implikasinya terhadap tipe homotopi $X\simeq A$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan syarat $H(x,0)=x$, $H(x,1)\in A$, dan $H(a,t)=a$ untuk semua $a\in A$ (definisi kuat/standar [S1]). Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan $H:X\times I\to X$ adalah <em>deformasi-retraksi</em> dari $X$ ke $A\subset X$ jika $H(x,0)=x$, $H(x,1)\in A$, dan $H(a,t)=a$ untuk semua $(a,t)\in A\times I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan retraksi $r(x)=H(x,1)$; 2) Pastikan inklusi $i:A\hookrightarrow X$ memenuhi $r\circ i=\text{id}_A$; 3) Pastikan $i\circ r\simeq\text{id}_X$ (rel $A$) lewat $H$; 4) Simpulkan $X\simeq A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada anulus $A=\{1\le\|x\|\le 2\}$, $H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ adalah deformasi-retraksi kuat ke lingkaran satuan $S^1$; latihan: bedakan versi lemah (hanya $H(a,1)=a$ tanpa mengunci $H(a,t)$ selama $0\lt t\lt 1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Ikuti konvensi [S1] Ch. 0 yang menyebut versi <em>rel $A$</em> sebagai deformasi-retraksi baku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan retraksi Bab 6 menjadi ekuivalensi homotopi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>deformasi-retraksi</em> hanya butuh $H(x,1)\in A$ tanpa mengunci $H(a,t)=a$ (atau tanpa $H(a,1)=a$).</p>
  </details>

  <details>
  <summary><h3>B. Contoh deformasi-retraksi pada ruang klasik</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan rumus eksplisit untuk anulus, cakram, dan ruang tertusuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun deformasi-retraksi dari $D^n\to\{0\}$, $\mathbb{R}^n\setminus\{0\}\to S^{n-1}$, dan $D^2\times[0,1]\to D^2\times\{0\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Memverifikasi keempat syarat ($H$ kontinu, $H(\cdot,0)=\text{id}$, $H(\cdot,1)\in A$, $H|_{A\times I}=\text{id}_A$). Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $A$ adalah <em>deformation retract</em> dari $X$, maka $X$ dan $A$ selalu bertipe homotopi sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Susun interpolasi linier menuju $r(x)$; 2) Evaluasi pada $t=0$ dan $t=1$; 3) Substitusi $x=a\in A$ untuk memastikan titik tidak bergeser sedikit pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $S^1\times[0,1]\to S^1\times\{0\}$, $H((u,s),t)=(u,(1-t)s)$ mengunci $s=0$ untuk semua $t$; latihan: buktikan sebuah cakram dengan dua lubang kecil ($D^2\setminus\{p,q\}$) dapat di-deformasi-retraksi ke angka-8 ($S^1\vee S^1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup konstruksi geometris langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pokok pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah interpolasi linier menuju batas melanggar lubang interior.</p>
  </details>

  <details>
  <summary><h3>C. Deformasi-retraksi bertahap (komposisi dua langkah)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan ruang rumit dengan membuang bagian satu per satu secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat transitif: jika $B$ deformasi-retrak dari $A$ dan $A$ deformasi-retrak dari $X$, maka $B$ deformasi-retrak dari $X$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjalankan deformasi $H_1:X\to A$ pada $t\in[0,1/2]$, lalu $H_2:A\to B$ pada $t\in[1/2,1]$. Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi: $K(x,t)=H_1(x,2t)$ untuk $t\le 1/2$, dan $K(x,t)=H_2(H_1(x,1),2t-1)$ untuk $t\ge 1/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $H_1(x,1)\in A$ agar $H_2$ terdefinisi; 2) Periksa kesepakatan di $t=1/2$: $H_1(x,1)=H_2(H_1(x,1),0)$; 3) Periksa $b\in B\subset A$ tetap terkunci untuk seluruh $t\in[0,1]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyusutkan silinder pejal $D^2\times[0,1]$ ke cakram alas $D^2\times\{0\}$ lalu ke titik pusat $(0,0,0)$; latihan: susun deformasi-retraksi bertahap dari torus tertusuk $T^2\setminus\{p\}$ ke kerangka tepi $S^1\vee S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sangat berguna untuk membuktikan tipe homotopi ruang komposit tanpa satu rumus raksasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali <em>Pasting Lemma</em> Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $H_2(x,2t-1)$ alih-alih $H_2(H_1(x,1),2t-1)$ sehingga gagal menyambung di $t=1/2$.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan deformasi-retraksi dan ekuivalensi homotopi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua hubungan yang saling terkait namun tidak sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa <em>setiap deformasi-retraksi adalah ekuivalensi homotopi</em>, tetapi <em>ada</em> dua ruang bertipe homotopi sama di mana yang satu bukan deformasi-retrak dari yang lain.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah bahwa untuk deformasi-retraksi, $A$ wajib berupa <em>subruang</em> dari $X$ yang terikat kuat. Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ruang $X$ dan $Y$ bertipe homotopi sama jika dan hanya jika keduanya deformasi-retrak dari suatu ruang ketiga $Z$ (<em>mapping cylinder</em> — dibahas lanjut di [S1] Ch. 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah $A$ merupakan subruang $X$; 2) Bila ya dan ada $H$ rel $A$, ia deformasi-retrak; 3) Bila kedua ruang saling terpisah atau saling memuat lubang dengan posisi berbeda, gunakan ekuivalensi homotopi umum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua titik berlainan $\{p\}$ dan $\{q\}$ pada $\mathbb{R}$ setara homotopi, namun tak satu pun memuat yang lain; latihan: sebutkan contoh <em>mapping cylinder</em> sederhana antara $S^1$ dan $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema umum <em>mapping cylinder</em> dibahas sekilas tanpa pembuktian teknis panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat kembali Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $X\simeq A$ selalu menjamin adanya deformasi-retraksi $X\to A$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa syarat deformasi-retraksi pada graf</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan teknik <em>collapsing</em> tepi bebas pada pohon dan graf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun deformasi-retraksi dari graf beranting (pohon + lingkaran) ke lingkarannya.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusutkan setiap sisi ujung bebas (derajat 1) ke simpul tetangganya satu per satu. Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $e=[u,v]$ adalah sisi dengan $v$ berderajat 1, maka mengempiskan $e$ ke $u$ adalah deformasi-retraksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi simpul berderajat 1; 2) Definisikan $H$ yang menyusutkan sisi $e$ sepanjang parameter linier ke $u$ sambil mengunci sisa graf; 3) Ulangi hingga tidak ada lagi sisi bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: huruf <strong>P</strong> (lingkaran + satu tangkai) dapat di-deformasi-retraksi ke lingkarannya $O$; latihan: susun langkah <em>collapsing</em> bagi huruf <strong>A</strong> menjadi segitiga tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bagi graf berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan contoh graf Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengempiskan sisi yang merupakan bagian dari siklus (merusak sifat <em>rel $A$</em> atau melubangi graf!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah subruang bertipe <em>strong</em> vs <em>weak</em> deformasi-retrak</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan contoh halus di mana ruang dapat diruntuhkan lemah ke satu titik namun tidak kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan gagasan <em>comb space</em> (sisir topologi) sebagai contoh tandingan klasik [S1] Ch. 0.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa sisir dapat ditarik turun ke alasnya lalu ke titik pangkal $(0,0)$, namun tidak dapat ditarik kuat ke titik gigi puncak $(0,1)$. Deformasi-retraksi kuat dan lemah mengikuti kerangka [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p><em>Comb space</em> adalah $([0,1]\times\{0\})\cup(\{0\}\times[0,1])\cup\bigcup_{n=1}^\infty(\{1/n\}\times[0,1])$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa bahwa sisir kontraktif (turunkan gigi ke alas $y=0$, lalu geser ke $(0,0)$); 2) Coba kunci titik $(0,1)$ selama deformasi; 3) Tunjukkan titik gigi tetangga $(1/n,1)$ terpaksa turun ke alas melewati loncatan jauh sehingga melanggar kekontinuan di $(0,1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap deformasi-retraksi kuat ke titik puncak $(0,1)$ mustahil ada, walaupun sisir bertipe homotopi $\{pt\}$; latihan: buktikan secara ringkas sisir adalah deformasi-retrak <em>kuat</em> ke $(0,0)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Detail bukti kekontinuan di $(0,1)$ tersedia di [S1] Ch. 0.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke ruang kontraktif di Bab 8 dan sifat HEP di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jika suatu ruang kontraktif maka ia dapat di-deformasi-retraksi <em>kuat</em> ke <em>sembarang</em> titiknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Ruang yang dapat runtuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus ruang kontraktif (<em>contractible spaces</em>): ruang yang bertipe homotopi satu titik, lengkap dengan kriteria karakterisasinya.</p>

  <details>
  <summary><h3>A. Definisi ruang kontraktif (<em>contractible</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan dua definisi ekuivalen yang paling sering dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $X$ kontraktif $\iff\text{id}_X$ nulhomotopik $\iff X\simeq\{pt\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghubungkan definisi nulhomotopik (Bab 1.D) dan tipe homotopi (Bab 4.A). Karakterisasi ruang kontraktif dan contoh ruang berbentuk bintang mengacu pada [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $X$ disebut <em>kontraktif</em> jika pemetaan identitas $\text{id}_X:X\to X$ homotopik ke suatu pemetaan konstan $c_{x_0}:X\to X$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) ($\Rightarrow$) Jika ada $H:X\times I\to X$ dari $\text{id}_X$ ke $c_{x_0}$, ambil $f:X\to\{x_0\}$ dan inklusi $g:\{x_0\}\hookrightarrow X$; 2) Cek $f\circ g=\text{id}$ dan $g\circ f=c_{x_0}\simeq\text{id}_X$; 3) ($\Leftarrow$) Sebaliknya dari $g\circ f\simeq\text{id}_X$ langsung diperoleh $\text{id}_X\simeq c_{g(pt)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh ruang konveks tak kosong (termasuk $\mathbb{R}^n$, $D^n$, $[a,b]$) bersifat kontraktif; latihan: buktikan ruang yang tidak terhubung lintasan mustahil kontraktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mewajibkan titik $x_0$ diam selama $t\in(0,1)$ (kecuali untuk <em>strong deformation retract</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 1.D, 4.A, dan 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang kontraktif harus kompak atau berdimensi berhingga.</p>
  </details>

  <details>
  <summary><h3>B. Ruang berbentuk bintang (<em>star-shaped</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas sifat konveksitas menjadi kelas ruang kontraktif yang jauh lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap himpunan <em>star-shaped</em> di $\mathbb{R}^n$ selalu kontraktif.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan syarat cukup: terdapat <em>satu</em> titik pusat $x_0\in S$ yang dapat "melihat" seluruh titik lain melalui ruas garis di dalam $S$. Karakterisasi ruang kontraktif dan contoh ruang berbentuk bintang mengacu pada [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan $S\subset\mathbb{R}^n$ <em>star-shaped</em> terhadap $x_0\in S$ jika $\forall x\in S,\;\forall t\in[0,1],\;(1-t)x+tx_0\in S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih pusat bintang $x_0\in S$; 2) Definisikan $H(x,t)=(1-t)x+tx_0$; 3) Pastikan citra tetap di $S$ dan periksa $H(x,0)=x$, $H(x,1)=x_0$, $H(x_0,t)=x_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bentuk bintang 5 sudut, huruf <strong>X</strong>, dan huruf <strong>T</strong> bersifat <em>star-shaped</em> walau tidak konveks; latihan: buktikan bidang $\mathbb{R}^2$ yang dipotong satu sinar negatif $\{x\le 0, y=0\}$ bersifat <em>star-shaped</em> terhadap $(1,0)$ (sehingga kontraktif!).</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat <em>star-shaped</em> tidak perlu; misalnya kurva spiral tak konveks tetap bisa kontraktif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1.B dengan rumus identik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sebuah ruang harus konveks agar dapat diruntuhkan dengan garis lurus ke satu titik.</p>
  </details>

  <details>
  <summary><h3>C. Kerucut $CX$ atas sebarang ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mesin universal untuk menghasilkan ruang kontraktif dari <em>apa pun</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonstruksi kerucut $CX=(X\times[0,1])/(X\times\{1\})$ dan membuktikan $CX$ selalu kontraktif.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan bagaimana puncak kerucut $v=[X\times\{1\}]$ menarik seluruh lapisan ke atas. Karakterisasi ruang kontraktif dan contoh ruang berbentuk bintang mengacu pada [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut atas $X$ adalah ruang kuotien $CX=(X\times I)/(X\times\{1\})$ dengan titik puncak $v$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan $\widetilde{H}:(X\times I)\times I\to CX$ oleh $\widetilde{H}((x,s),t)=q(x,(1-t)s+t)$; 2) Pastikan pada $s=1$, nilai selalu $q(x,1)=v$ tak bergantung $x$ maupun $t$; 3) Turunkan ke $H:CX\times I\to CX$ menggunakan sifat universal topologi kuotien (karena $I$ kompak lokal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut atas lingkaran $CS^1$ homeomorfik ke cakram $D^2$ (kontraktif!); kerucut atas $D^2$ adalah bola pejal $B^3$; latihan: buktikan bahwa $X$ tertanam di dasar $CX$ dan setiap pemetaan $f:X\to Y$ nulhomotopik jika dan hanya jika dapat diperluas ke kerucut $CX\to Y$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan sifat kuotien memerlukan fakta bahwa $q\times\text{id}_I$ adalah pemetaan kuotien (karena $I$ kompak lokal Hausdorff).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada latihan Bab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah $\widetilde{H}$ konsisten di puncak kerucut $s=1$.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria pemetaan ke dan dari ruang kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sifat kategoris super berguna bagi pembuktian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan: jika $X$ kontraktif maka setiap pemetaan $f:X\to Y$ nulhomotopik (jika $X$ kontraktif, setiap peta kontinu $f:X\to Y$ nulhomotopik karena homotopik ke $c_{f(x_0)}$); dan jika $Y$ kontraktif maka setiap $f:X\to Y$ nulhomotopik.</p>
  <h4>Poin bahasan</h4>
  <p>Menggabungkan sifat komposisi homotopi Bab 3.D dengan definisi kontraktif. Karakterisasi ruang kontraktif dan contoh ruang berbentuk bintang mengacu pada [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X$ atau $Y$ kontraktif, maka setiap dua pemetaan kontinu $f,g:X\to Y$ (dengan syarat komponen target sama bila $X$ kontraktif) homotopik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila $Y$ kontraktif ($\text{id}_Y\simeq c_{y_0}$), maka $f=\text{id}_Y\circ f\simeq c_{y_0}\circ f=c_{y_0}$; 2) Bila $X$ kontraktif ($\text{id}_X\simeq c_{x_0}$), maka $f=f\circ\text{id}_X\simeq f\circ c_{x_0}=c_{f(x_0)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap peta kontinu $S^1\to\mathbb{R}^2$ nulhomotopik karena $\mathbb{R}^2$ kontraktif; setiap peta kontinu $[0,1]\to S^1$ nulhomotopik karena $[0,1]$ kontraktif; latihan: jelaskan mengapa bila $X$ kontraktif, <em>semua</em> $f:X\to Y$ tetap homotopik hanya jika $Y$ terhubung lintasan.</p>
  <h4>Batas Cakupan</h4>
  <p>Prinsip universal untuk memeriksa kekosongan $[X,Y]$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori dasar kontraktif sebelum sifat HEP di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $f\simeq g$ untuk sebarang $f,g:X\to Y$ saat $X$ kontraktif walau $Y$ memiliki dua komponen terpisah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membuktikan atau menyangkal sifat kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketelitian membedakan ruang kontraktif dari ruang tak kontraktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan: $D^n$, $S^n$, $D^2\setminus\{0\}$, $\mathbb{R}^2\setminus\text{sinar}$, dan kerucut atas huruf-8.</p>
  <h4>Poin bahasan</h4>
  <p>Menerapkan alat: <em>star-shaped</em>, kerucut $CX$, keterhubungan lintasan, dan pengenalan lubang ($S^1$). Karakterisasi ruang kontraktif dan contoh ruang berbentuk bintang mengacu pada [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut atas ruang <em>apa pun</em> (bahkan atas $S^1\vee S^1$) selalu kontraktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji apakah ruang <em>star-shaped</em> atau berupa kerucut $CX$; 2) Jika tidak, cek keterhubungan lintasan (bila gagal $\implies$ tak kontraktif); 3) Jika memuat lubang seperti $S^1$, gunakan fakta $\pi_1(S^1)=\mathbb{Z}\ne 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $D^2\setminus\{(0,0)\}\simeq S^1$ (tak kontraktif), sedangkan $D^2\setminus\{(1,0)\}$ masih konveks sehingga kontraktif!; latihan: buktikan hasil kali dua ruang kontraktif selalu kontraktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian lengkap non-kontraktivitas bola $S^n$ ($n\ge 2$) membutuhkan homologi atau $\pi_n$.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 9–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>terhubung sederhana</em> ($\pi_1=0$) otomatis berarti kontraktif (bantahan: bola $S^2$!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat perpanjangan homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan <em>Homotopy Extension Property</em> (HEP)—konsep sentral dalam teori homotopi yang menjelaskan kapan deformasi pada subruang $A\subset X$ dapat diperluas ke seluruh $X$.</p>

  <details>
  <summary><h3>A. Definisi Homotopy Extension Property (HEP)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat perluasan homotopi melalui diagram atau syarat silinder $(X\times\{0\})\cup(A\times I)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan definisi HEP untuk pasangan $(X,A)$ dan membuktikan ekuivalensinya dengan eksistensi retraksi $X\times I\to(X\times\{0\})\cup(A\times I)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan analogi langsung dengan sifat retraksi sebagai masalah perluasan di Bab 6.D. Sifat perpanjangan homotopi (HEP) dan pasangan CW/kofibrasi merujuk pada [S1] Ch. 0 hlm. 14–16 dan [S2] Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan $(X,A)$ memenuhi <em>HEP</em> jika untuk setiap ruang $Y$, setiap pemetaan $f_0:X\to Y$, dan setiap homotopi $h:A\times I\to Y$ dengan $h(\cdot,0)=f_0|_A$, terdapat perluasan homotopi $H:X\times I\to Y$ yang sepakat pada $X\times\{0\}$ dan $A\times I$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bentuk subruang $M=(X\times\{0\})\cup(A\times I)\subset X\times I$; 2) ($\Rightarrow$) Terapkan HEP pada $Y=M$ dan $\text{id}_M$ untuk memperoleh retraksi $r:X\times I\to M$; 3) ($\Leftarrow$) Diberi peta pada $M$, perluas dengan komposisi ke $r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan $(D^n, S^{n-1})$ memenuhi HEP karena silinder $D^n\times I$ mudah diretraksikan ke alas dan dindingnya (proyeksi radial dari titik pusat $(0,2)$ di atas tutup silinder!); latihan: tulis rumus proyeksi dari titik $(0,2)$ di $\mathbb{R}^n\times\mathbb{R}$ untuk pasangan $(D^1, \{0,1\})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam istilah teori homotopi lanjut, pasangan $(X,A)$ ber-HEP disebut <em>kofibrasi</em> (lihat [S2] Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas langsung konsep retraksi perluasan Bab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek syarat kecocokan awal $h(a,0)=f_0(a)$ pada irisan $A\times\{0\}$.</p>
  </details>

  <details>
  <summary><h3>B. Teorema menciutkan subruang kontraktif</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aplikasi terindah dari HEP dalam menyederhanakan tipe homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema [S1] Prop. 0.17: jika $(X,A)$ memenuhi HEP dan $A$ kontraktif, maka peta kuotien $q:X\to X/A$ adalah ekuivalensi homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana menciutkan garis, cakram, atau pohon kontraktif ke satu titik mempertahankan seluruh informasi homotopi ruang. Sifat perpanjangan homotopi (HEP) dan pasangan CW/kofibrasi merujuk pada [S1] Ch. 0 hlm. 14–16 dan [S2] Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh klasik: menciutkan satu segmen garis di antara dua ruang atau menciutkan diameter $I$ dalam lingkaran berdiameter $\theta\to S^1\vee S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi pasangan $(X,A)$ memenuhi HEP; 2) Verifikasi $A$ kontraktif lewat $h_t:A\to A$; 3) Perluas $h_t$ ke $f_t:X\to X$ dengan HEP; 4) Gunakan fakta $f_1(A)=\{a_0\}$ untuk menurunkan peta balik $g:X/A\to X$ dan buktikan $q\circ g\simeq\text{id}$, $g\circ q\simeq\text{id}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasangan $(T^2, S^1)$ di mana $A$? ($S^1$ tidak kontraktif! jadi salah!). Contoh benar: pada silinder dengan dua tutupan atau huruf $\theta$ dengan $A=$ diameter $[-1,1]$ kontraktif $\implies \theta/A=S^1\vee S^1\simeq\theta$; latihan: terapkan pada pasangan $(D^2, [0,1])$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh dua homotopi dapat diperiksa di [S1] Ch. 0 Prop. 0.17.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi legitimasi formal bagi langkah <em>collapsing</em> Bab 5.E dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menciutkan subruang yang <em>tidak</em> kontraktif (seperti $S^1\subset D^2$, menghasilkan $D^2/S^1=S^2\not\simeq D^2$!).</p>
  </details>

  <details>
  <summary><h3>C. Mengapa pasangan tidak memenuhi HEP dapat gagal?</h3></summary>
  <p><strong>Catatan:</strong> Memberikan contoh tandingan nyata ketika syarat HEP hilang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa <em>comb space</em> dengan titik gigi puncak $A=\{(0,1)\}$ gagal memenuhi HEP.</p>
  <h4>Poin bahasan</h4>
  <p>Menelaah kegagalan HEP pada pasangan standar $([0,1], \{0\}\cup\{1/n:n\in\mathbb{N}\})$ (Hatcher hlm. 15) akibat tiadanya retraksi silinder. Sifat perpanjangan homotopi (HEP) dan pasangan CW/kofibrasi merujuk pada [S1] Ch. 0 hlm. 14–16 dan [S2] Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh Hatcher [S1] hlm. 15: pada ruang $X=[0,1]$ dan $A=\{0\}\cup\{1/n:n\in\mathbb{N}\}$, pasangan $(X,A)$ gagal memenuhi HEP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Andaikan ada retraksi $r:X\times I\to (X\times\{0\})\cup(A\times I)$; 2) Perhatikan titik $(0,1)\in A\times I$ dipetakan ke dirinya sendiri; 3) Di dekatnya, celah terbuka antara $1/n$ dan $1/(n+1)$ memaksa $r$ turun ke $t=0$, menciptakan diskontinuitas di $(0,1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun $A=\{0\}\cup\{1/n\}$ tertutup di $[0,1]$, ia tidak memiliki lingkungan teratur untuk HEP; latihan: periksa apakah pasangan $(\mathbb{R}, \{0\})$ memenuhi HEP (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan bahwa syarat "$A$ tertutup" saja tidak cukup untuk menjamin HEP.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kewaspadaan contoh tandingan [S1] Ch. 0 dan [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang tertutup $A\subset X$ otomatis memenuhi sifat perpanjangan homotopi.</p>
  </details>

  <details>
  <summary><h3>D. Ketergantungan tipe homotopi pada pemetaan <em>attaching</em></h3></summary>
  <p><strong>Catatan:</strong> Menyambung HEP ke gagasan kompleks CW tanpa mendalami seluruh teorinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa jika $f\simeq g:A\to Y$ dan $(X,A)$ ber-HEP, maka ruang tempel $Y\cup_f X$ bertipe homotopi sama dengan $Y\cup_g X$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara intuitif bahwa menggeser tempat menempelkan lembaran $D^2$ secara kontinu tidak mengubah tipe homotopi ruang hasil. Sifat perpanjangan homotopi (HEP) dan pasangan CW/kofibrasi merujuk pada [S1] Ch. 0 hlm. 14–16 dan [S2] Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip ini menjadi alasan utama mengapa kita bebas menggambar sel dan merekatkan busur secara elastis dalam topologi aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi $(X,A)$ memenuhi HEP (misal $(D^n, S^{n-1})$); 2) Pastikan peta perekat $f$ dan $g$ homotopik; 3) Simpulkan $Y\cup_f X\simeq Y\cup_g X$ ([S1] Prop. 0.18).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menempelkan cakram $D^2$ pada $S^1$ melalui peta konstan menghasilkan $S^1\vee S^2$; menempelkannya melalui peta nulhomotopik lain tetap bertipe homotopi $S^1\vee S^2$; latihan: identifikasi hasil jika ditempelkan via $\text{id}_{S^1}$ (menghasilkan $D^2\simeq\{pt\}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyatakan prinsip dan ilustrasi tanpa pembuktian penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan teknis HEP sebelum invarian homotopi di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggeser peta penempelan $f$ ke $g$ menghasilkan ruang yang selalu <em>homeomorfik</em> (hanya <em>setara homotopi</em>!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji HEP pada pasangan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuatan retraksi $r:X\times I\to(X\times\{0\})\cup(A\times I)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan pasangan $([0,1], \{0\})$ dan $([0,1], \{0,1\})$ memenuhi HEP dengan rumus eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Menerapkan proyeksi radial dari satu titik di atas persegi $[0,1]\times[0,1]$. Sifat perpanjangan homotopi (HEP) dan pasangan CW/kofibrasi merujuk pada [S1] Ch. 0 hlm. 14–16 dan [S2] Bab 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $([0,1],\{0,1\})$, proyeksi dari titik $(1/2, 2)$ memetakan setiap titik $(x,t)$ ke alas bawah atau salah satu dinding samping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan garis hubung dari $(1/2,2)$ melalui $(x,t)$; 2) Cari titik potong pertamanya dengan tiga sisi: $t=0$, $x=0$, dan $x=1$; 3) Tulis rumus sepotong-sepotong dan pastikan cocok pada sudut $(0,0)$ dan $(1,0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pasangan $([0,1],\{0\})$, proyeksikan dari titik $(2,2)$ ke dua sisi $t=0$ dan $x=0$; latihan: cek titik $(1/2, 1)$ di bawah proyeksi $(1/2,2)$ (tepat jatuh di $(1/2,0)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pasangan 1D dan 2D sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih pusat proyeksi di dalam persegi $[0,1]^2$ sehingga garis memotong batas lebih dari satu kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Invarian homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan sifat-sifat yang <em>lestari</em> di bawah ekuivalensi homotopi dari sifat yang hanya lestari di bawah homeomorfisma.</p>

  <details>
  <summary><h3>A. Keterhubungan dan keterhubungan lintasan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan invarian homotopi paling elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika $X\simeq Y$, maka $X$ terhubung lintasan $\iff Y$ terhubung lintasan (dan hal sama untuk terhubung).</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bijeksi antara himpunan komponen lintasan $\pi_0(X)\leftrightarrow\pi_0(Y)$. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah sifat topologis $P$ disebut <em>invarian homotopi</em> jika $X\simeq Y\implies(X\text{ memenuhi }P\iff Y\text{ memenuhi }P)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil $f:X\to Y, g:Y\to X$ dengan $g\circ f\simeq\text{id}_X$ dan $f\circ g\simeq\text{id}_Y$; 2) Jika $Y$ terhubung lintasan, ambil $x_1,x_2\in X$; 3) Hubungkan $x_1$ ke $g(f(x_1))$ via homotopi, $g(f(x_1))$ ke $g(f(x_2))$ via $g(\text{lintasan di }Y)$, dan kembali ke $x_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena $[0,1]$ terhubung lintasan dan $\{0,1\}$ tidak, maka $[0,1]\not\simeq\{0,1\}$; latihan: buktikan secara ringkas bahwa jika $X\simeq Y$ maka $|\pi_0(X)|=|\pi_0(Y)|$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keterhubungan lokal (yang <em>bukan</em> invarian homotopi!).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembandingan dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keterhubungan <em>lokal</em> juga invarian homotopi (gagal! ruang kontraktif tertentu seperti <em>comb</em> + variasi dapat tak terhubung lokal).</p>
  </details>

  <details>
  <summary><h3>B. Sekilas grup pokok $\pi_1$ sebagai invarian homotopi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa kita bersusah payah mempelajari homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan teorema bahwa ekuivalensi homotopi $f:X\to Y$ menginduksi isomorfisma grup $f_*:\pi_1(X,x_0)\xrightarrow{\cong}\pi_1(Y,f(x_0))$.</p>
  <h4>Poin bahasan</h4>
  <p>Menyajikan gambaran besar: lubang 1-dimensi tidak bisa dihilangkan oleh deformasi kontinu. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\pi_1(X,x_0)$ adalah himpunan kelas homotopi <em>rel $\{0,1\}$ dari loop</em> berpusat di $x_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila $\pi_1(X)\not\cong\pi_1(Y)$, langsung simpulkan $X\not\simeq Y$ (dan otomatis $X\not\cong Y$!); 2) Misalnya $\pi_1(S^1)=\mathbb{Z}$ dan $\pi_1(D^2)=0$, sehingga $S^1\not\simeq D^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anulus dan $S^1$ sama-sama memiliki $\pi_1=\mathbb{Z}$, konsisten dengan anulus $\simeq S^1$; sebaliknya torus $T^2$ punya $\pi_1=\mathbb{Z}^2$, sehingga $T^2\not\simeq S^1$ dan $T^2\not\simeq S^2$; latihan: gunakan $\pi_1$ untuk membuktikan $\mathbb{R}^2\setminus\{0\}\not\simeq\mathbb{R}^3\setminus\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi detail dan bukti isomorfisma $\pi_1$ menjadi materi utama Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Buku 24 ke Buku 25 dalam Kelompok 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $X\simeq Y$ hanya karena $\pi_1(X)\cong\pi_1(Y)$ (bantahan: $S^2$ dan $\{pt\}$ sama-sama punya $\pi_1=0$!).</p>
  </details>

  <details>
  <summary><h3>C. Karakteristik Euler $\chi$ dan invarian homologi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan secara singkat bahwa jumlah berganti-ganti sel $V-E+F$ tahan terhadap homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung karakteristik Euler $\chi=V-E+F$ pada graf/permukaan sederhana untuk membedakan tipe homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan $\chi(\{pt\})=1$, $\chi(S^1)=0$, $\chi(S^1\vee S^1)=-1$, $\chi(S^2)=2$, dan $\chi(T^2)=0$. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kompleks CW berhingga, $\chi(X)=\sum_k (-1)^k c_k$ dengan $c_k$ jumlah sel berdimensi $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah simpul $V$, sisi $E$, dan muka $F$ dari dekomposisi sel; 2) Hitung $\chi=V-E+F$; 3) Bandingkan: jika $\chi(X)\ne\chi(Y)$, simpulkan $X\not\simeq Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: huruf <strong>O</strong> ($V=1,E=1\implies\chi=0$) berbeda dari huruf <strong>B</strong> ($V=1,E=2\implies\chi=-1$) dan huruf <strong>T</strong> ($V=4,E=3\implies\chi=1$); latihan: hitung $\chi$ untuk torus tertusuk satu titik ($\chi=-1$, sama dengan $S^1\vee S^1$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh invariansi homotopi $\chi$ berada di cabang Homologi (Buku 29–33).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan alasan di balik rumus $k=E-V+1$ pada Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\chi(X)=\chi(Y)$ menjamin $X\simeq Y$ (bantahan: $\chi(S^1)=0=\chi(T^2)$ namun $S^1\not\simeq T^2$).</p>
  </details>

  <details>
  <summary><h3>D. Daftar sifat yang <em>bukan</em> invarian homotopi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah penggunaan alat yang keliru saat menguji $X\simeq Y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan lima sifat topologis yang gagal bertahan di bawah ekuivalensi homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Mencantumkan: kekompakan, dimensi topologis, sifat lokal-Euklides, keterbatasan, dan <em>metrizabilitas</em>/kardinalitas. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah sifat yang gagal dipertahankan oleh pasangan $([0,1],\{0\})$ otomatis bukan invarian homotopi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji sifat $P$ pada pasangan $[0,1]\simeq\{0\}$ (mematahkan dimensi, kardinalitas, jumlah titik potong); 2) Uji pada pasangan $[0,1]\simeq\mathbb{R}$ (mematahkan kekompakan dan keterbatasan); 3) Catat sebagai sifat terlarang untuk menolak $X\simeq Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menghapus satu titik memisahkan $\mathbb{R}$ namun tidak memisahkan $D^2$, padahal keduanya bertipe homotopi sama!; latihan: berikan contoh pasangan $X\simeq Y$ di mana $X$ Hausdorff dan $Y$ tidak Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat lokal-kompak juga bukan invarian homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi koreksi silang antara Buku 23 dan Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan argumen titik potong atau kekompakan untuk mengklaim dua ruang tidak bertipe homotopi sama.</p>
  </details>

  <details>
  <summary><h3>E. Strategi dua arah: membuktikan vs menyangkal $X\simeq Y$</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh metode buku ke dalam satu alur keputusan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alat yang tepat tergantung apakah dugaan awalnya $X\simeq Y$ (positif) atau $X\not\simeq Y$ (negatif).</p>
  <h4>Poin bahasan</h4>
  <p>Dugaan positif dijawab dengan <em>konstruksi eksplisit</em> (homotopi, deformasi-retraksi, HEP), sedangkan dugaan negatif dijawab dengan <em>invarian homotopi</em>. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pola kerja standar topologi aljabar: konstruksi untuk <em>setara</em>, invarian untuk <em>berbeda</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jika menduga $X\simeq Y$, coba deformasi-retraksi atau ciutkan subruang kontraktif ber-HEP; 2) Jika gagal, coba cari invarian pemisah ($|\pi_0|$, $\pi_1$, $\chi$, atau homologi); 3) Pastikan invarian yang dipakai benar-benar tahan homotopi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan $S^1\times I\simeq S^1$ memakai konstruksi deformasi; membuktikan $S^1\not\simeq T^2$ memakai $\pi_1$ ($\mathbb{Z}\not\cong\mathbb{Z}^2$); latihan: susun rencana bukti untuk $S^1\vee S^1$ vs $S^1\vee S^1\vee S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bersifat kerangka kerja strategis untuk seluruh topologi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke tabel pasangan ruang di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyangkal $X\simeq Y$ dengan menunjukkan satu kandidat peta $f$ gagal menjadi ekuivalensi homotopi.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah sifat terhubung sederhana tahan homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan secara tegas sifat <em>simply connected</em> sebagai invarian penting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa jika $X\simeq Y$, maka $X$ terhubung sederhana $\iff Y$ terhubung sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau definisi <em>simply connected</em>: terhubung lintasan dan setiap <em>loop</em> nulhomotopik rel titik ujung. Tinjauan invarian homotopi (keterhubungan lintasan, $\pi_0$, $\pi_1$, dan $\chi$) bersandar pada [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang kontraktif selalu terhubung sederhana, tetapi kebalikannya gagal ($S^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan invarian keterhubungan lintasan (Bab 10.A); 2) Gunakan isomorfisma $\pi_1(X)\cong\pi_1(Y)$ (Bab 10.B) sehingga $\pi_1(X)=0\iff\pi_1(Y)=0$; 3) Simpulkan invarian terhubung sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^3\setminus\{0\}$ terhubung sederhana karena $\simeq S^2$; latihan: mengapa $S^1\times S^2$ <em>tidak</em> terhubung sederhana?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh tentang $\pi_2(S^2)=\mathbb{Z}$ berada pada teori homotopi ordo tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Buku 25 (<em>Grup Pokok</em>).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>simply connected</em> berarti <em>contractible</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel pasangan ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun matriks referensi pasangan ruang untuk membedakan secara cepat: homeomorfisma, tipe homotopi, deformasi-retraksi, dan ketidaksetaraan.</p>

  <details>
  <summary><h3>A. Merancang kolom pasangan ruang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan deskripsi pasangan $(X,Y)$ yang jelas termasuk posisi subruang bila ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis entri pasangan secara spesifik tanpa membiarkan posisi lubang atau titik ambigu.</p>
  <h4>Poin bahasan</h4>
  <p>Membedakan status <em>subruang</em> ($Y\subset X$) dari <em>pasangan abstrak terpisah</em> ($X$ dan $Y$). Sintesis tabel pasangan ruang merangkum contoh di [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga jenis hubungan utama: $\cong$ (homeomorfik), $\simeq$ (setara homotopi), dan $X\searrow Y$ (deformasi-retrak).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $X$ dan $Y$ dengan simbol lengkap; 2) Tandai apakah $Y\subset X$; 3) Catat sifat dasar masing-masing (kompak, terhubung, dimensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan $(D^2, S^1)$ (bukan $\simeq$) terhadap $(D^2\setminus\{0\}, S^1)$ (deformasi-retrak!); latihan: tulis pasangan untuk torus tertusuk dan buket dua lingkaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup ruang yang telah dibahas di Bab 1–10.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke pengisian kolom tipe homotopi di subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis "cakram dan titik" tanpa menyebut apakah cakram terbuka atau tertutup.</p>
  </details>

  <details>
  <summary><h3>B. Merancang kolom tipe homotopi dan alat bukti</h3></summary>
  <p><strong>Catatan:</strong> Mewajibkan setiap baris mencantumkan <em>mekanisme</em> pembuktian atau invarian pemisahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi kolom: <em>Status $\cong$</em>, <em>Status $\simeq$</em>, <em>Deformasi-retrak</em>, dan <em>Alat Bukti / Invarian</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Menjamin tidak ada entri "Ya" atau "Tidak" tanpa rujukan konstruksi atau invarian yang tepat. Sintesis tabel pasangan ruang merangkum contoh di [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan hirarkis: $X\cong Y\implies X\simeq Y$ dan $Y\text{ def.-retrak }X\implies X\simeq Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Isi status homeomorfisma ($\cong$); 2) Isi status tipe homotopi ($\simeq$); 3) Cantumkan rumus deformasi jika Ya, atau invarian ($\pi_0, \pi_1, \chi$) jika Tidak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(\mathbb{R}^2\setminus\{0\}, S^1)$ $\to$ $\cong$ Tidak (kompak), $\simeq$ Ya, Def.-retrak Ya ($H(x,t)=(1-t)x+tx/\|x\|$); latihan: isi kolom untuk $(S^1\times I, M)$ (silinder dan pita Möbius).</p>
  <h4>Batas Cakupan</h4>
  <p>Status $\cong$ boleh memakai invarian Buku 23 (dimensi/kekompakan).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan subbab A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan "dimensi berbeda" di kolom alasan untuk status $\simeq$ Tidak.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian sepuluh pasangan ruang kunci</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan blok tabel terisi dari kasus konveks hingga permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan menverifikasi tabel 10 pasangan standar dari [S1] dan [S3].</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan pasangan yang setara ($(I,\{0\})$, $(S^1\times I, S^1)$, $(M, S^1)$, $(T^2\setminus\{p\}, S^1\vee S^1)$) dan yang tidak setara ($(S^1, D^2)$, $(S^1, S^2)$, $(S^1, T^2)$, $([0,1],\{0,1\})$). Sintesis tabel pasangan ruang merangkum contoh di [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap entri harus konsisten dengan hasil Bab 4–10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Kelompokkan pasangan positif ($\simeq$) di blok atas; 2) Kelompokkan pasangan negatif ($\not\simeq$) di blok bawah; 3) Periksa silang terhadap sifat transitif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: $(T^2\setminus\{p\}, S^1\vee S^1)$ — $\cong$ Tidak, $\simeq$ Ya, $\chi=-1$, Def.-retrak Ya; latihan: tambahkan baris untuk $(\mathbb{R}^3\setminus\{0\}, S^2)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pasangan berdimensi tinggi yang memerlukan homologi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan referensi bagi latihan Bab 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi status homeomorfisma silinder dan pita Möbius sebagai Ya.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi silang memakai sifat transitif</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah kombinasi beberapa baris tabel memunculkan kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi entri salah ketik melalui rantai transitivitas $X\simeq Y\simeq Z$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan relasi ekuivalensi Bab 4.B untuk memvalidasi baris-baris tabel. Sintesis tabel pasangan ruang merangkum contoh di [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tabel menulis $A\simeq B$ dan $B\simeq C$, maka entri $(A,C)$ wajib bernilai <em>Ya</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tarik graf hubungan positif dari tabel; 2) Cari siklus yang menggabungkan rantai positif dengan satu klaim negatif; 3) Jika ditemukan, audit segera salah satu baris pada siklus itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila tabel menulis $S^1\simeq M$ dan $M\simeq S^1\times I$, maka klaim $S^1\times I\not\simeq S^1$ langsung terdeteksi salah; latihan: periksa rantai $\mathbb{R}^2\setminus\{0\}\simeq S^1\simeq\text{huruf O}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji logis sederhana atas konsistensi matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat standar ketelitian sebelum Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji transitivitas saat menyusun klasifikasi ruang majemuk.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa apakah kesetaraan memakai deformasi yang sah</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada klaim "Ya" yang bersandar pada deformasi ilegal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu baris positif dengan mengecek tiga syarat deformasi-retraksi atau dua komposisi homotopi.</p>
  <h4>Poin bahasan</h4>
  <p>Mengecek khusus kasus lubang, titik terhapus, dan sambungan kuotien. Sintesis tabel pasangan ruang merangkum contoh di [S1] Ch. 0 dan [S3] §58.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klaim "deformasi-retrak Ya" wajib menyertakan pengecekan tidak melewati lubang dan mengunci subruang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji domain dan kodomain $H$; 2) Cek nilai di $t=0$ dan $t=1$; 3) Cek penguncian $A$ (bila diklaim deformasi-retraksi); 4) Pastikan $H$ kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim "$D^2$ deformasi-retrak ke $S^1$" gagal pada titik $(0,0)$ sehingga harus langsung ditolak; latihan: audit klaim "$\mathbb{R}^2\setminus\{(0,0),(1,0)\}$ deformasi-retrak ke $S^1$".</p>
  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai daftar periksa akhir Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kesalahan umum di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan deformasi yang memiliki pembagian nol di satu titik tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah miskonsepsi klasik seputar homotopi, titik ujung, dan retraksi beserta protokol koreksi yang tajam.</p>

  <details>
  <summary><h3>A. Mencampur homeomorfisma dan homotopi</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kekeliruan menggunakan alat homeomorfisma untuk soal homotopi (dan sebaliknya).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan klaim $\cong$ dari klaim $\simeq$ secara tepat dalam pembuktian.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan dua arah kesalahan: (1) mengira $X\not\cong Y\implies X\not\simeq Y$; (2) mengira $X\simeq Y\implies X\cong Y$. Koreksi miskonsepsi ruang kontraktif dan <em>comb space</em> merujuk pada [S1] Ch. 0 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya implikasi $X\cong Y\implies X\simeq Y$ dan kontraposisinya $X\not\simeq Y\implies X\not\cong Y$ yang sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek simbol soal ($\cong$ vs $\simeq$); 2) Bila soal menanyakan $\simeq$, buang argumen kekompakan dan dimensi; 3) Bila soal menanyakan $\cong$, invarian dimensi dan titik potong kembali berlaku penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan "$\mathbb{R}^2\not\simeq\mathbb{R}$ karena dimensinya berbeda" (keduanya kontraktif!); latihan: perbaiki klaim "karena $S^1$ dan anulus bertipe sama, keduanya homeomorfik".</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku lintas seluruh Buku 23 dan 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4.C dan 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda $\cong$ ketika sebenarnya hanya berhasil membuktikan $\simeq$.</p>
  </details>

  <details>
  <summary><h3>B. Lupa memasang syarat titik ujung (<em>rel $A$</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kebingungan antara homotopi bebas dan homotopi berdasar titik pangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan sebuah homotopi merusak syarat $H(0,t)=H(1,t)=x_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan contoh rotasi pada $S^1$ atau geseran titik pangkal pada <em>loop</em>. Koreksi miskonsepsi ruang kontraktif dan <em>comb space</em> merujuk pada [S1] Ch. 0 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kelas di $\pi_1(X,x_0)$, syarat $H(0,t)=x_0$ dan $H(1,t)=x_0$ wajib berlaku untuk <em>seluruh</em> $t\in[0,1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi rumus $H(s,t)$ pada $s=0$ dan $s=1$; 2) Jika hasilnya bergantung pada $t$, nyatakan homotopi tersebut <em>bukan</em> homotopi relatif titik ujung; 3) Modifikasi rumus atau laporkan hanya sebagai homotopi bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $H(s,t)=e^{i(2\pi s + \pi t)}$ sah sebagai homotopi bebas $\text{id}_{S^1}\simeq\text{id}_{S^1}$ namun menggeser titik pangkal $1$ mengelilingi lingkaran; latihan: periksa apakah $H(s,t)=(1-t)\gamma(s)+t\gamma(0)$ di $\mathbb{R}^2$ mengunci titik ujung $\gamma(0)=\gamma(1)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk analisis <em>path-homotopy</em> dan <em>based homotopy</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua <em>loop</em> di $\pi_1$ sama hanya karena salah satunya dapat digeser sepanjang lingkaran.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan dari satu kegagalan deformasi</h3></summary>
  <p><strong>Catatan:</strong> Menolak kesimpulan "tidak ada homotopi" hanya karena satu rumus tertentu macet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gagalnya homotopi garis lurus tidak membuktikan dua pemetaan tidak homotopik.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan kegagalan rumus lurus pada $S^1$ dengan keberhasilan homotopi sudut melingkar. Koreksi miskonsepsi ruang kontraktif dan <em>comb space</em> merujuk pada [S1] Ch. 0 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim negatif $\neg(f\simeq g)$ adalah kuantor universal ($\forall H$ gagal) sehingga butuh <em>invarian</em>, bukan satu percobaan gagal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bila rumus pertama gagal (mis. melewati titik asal), coba koordinat polar/geodetik; 2) Bila masih gagal, curigai $f\not\simeq g$ dan cari invarian (mis. derajat/lilitan atau $\pi_1$); 3) Jangan pernah menulis "karena garis lurus gagal, $f$ dan $g$ tidak homotopik".</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $S^1$, $f(z)=z$ dan $g(z)=-z$ gagal dihubungkan homotopi garis lurus (melewati $0$), namun <em>berhasil</em> dihubungkan lewat rotasi $H(z,t)=e^{i\pi t}z$!; latihan: cari homotopi lain antara $f(z)=1$ dan $g(z)=-1$ di $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada pembuktian semua pernyataan eksistensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi Bab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua peta antipodal di $S^1$ tidak homotopik karena homotopi garis lurus melewati pusat lingkaran.</p>
  </details>

  <details>
  <summary><h3>D. Strategi sistematis memperbaiki kesalahan pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Memberi protokol pemeriksaan diri bagi pembuktian homotopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi empat jenis cacat: penyebut nol, kegagalan <em>rel $A$</em>, komposisi terbalik, dan salah kuantor.</p>
  <h4>Poin bahasan</h4>
  <p>Menerapkan format <em>identifikasi cacat $\to$ contoh gagal $\to$ perbaikan sah</em>. Koreksi miskonsepsi ruang kontraktif dan <em>comb space</em> merujuk pada [S1] Ch. 0 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rumus homotopi harus lulus <em>uji 4 titik</em>: $t=0$, $t=1$, $t=1/2$, dan batas $a\in A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Uji $H(x,0)=f(x)$ dan $H(x,1)=g(x)$; 2) Uji titik tengah $t=1/2$ di kodomain $Y$; 3) Uji semua $a\in A$; 4) Pastikan kekontinuan serentak di $X\times I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji $t=1/2$ langsung menangkap kesalahan $H(s,t)=(1-t)\gamma_1(s)+t\gamma_2(s)$ dengan $\gamma_1(s)=(2\cos\pi s,2\sin\pi s)$ dan $\gamma_2(s)=(2\cos\pi s,-2\sin\pi s)$ di $\mathbb{C}\setminus\{0\}$ karena $H(1/2,1/2)=\frac{1}{2}(0,2)+\frac{1}{2}(0,-2)=(0,0)\notin\mathbb{C}\setminus\{0\}$; latihan: koreksi rumus itu agar tetap berada di $\mathbb{C}\setminus\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar verifikasi ringkas sebelum menyerahkan bukti.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada latihan Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan pengecekan titik tengah $t=1/2$ yang paling sering menyentuh titik terlarang.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat miskonsepsi seputar ruang kontraktif dan <em>retrak</em></h3></summary>
  <p><strong>Catatan:</strong> Melengkapi log kesalahan dengan dua kasus halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengingat perbedaan: (1) kontraktif vs <em>strong deformation retract</em> ke sebarang titik; (2) retraksi vs deformasi-retraksi.</p>
  <h4>Poin bahasan</h4>
  <p>Mencatat <em>comb space</em> dan peta konstan $r:S^1\to\{1\}$ sebagai pengingat permanen. Koreksi miskonsepsi ruang kontraktif dan <em>comb space</em> merujuk pada [S1] Ch. 0 dan [S4].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki satu contoh tandingan tajam lebih efektif daripada menghafal lima kalimat peringatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Catat pasangan ruang pengingat (<em>comb space</em> untuk kuat vs lemah; $S^1\to\{1\}$ untuk retraksi vs deformasi-retraksi); 2) Tulis alasan gagal dalam satu kalimat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh log: <em>Tidak semua retraksi adalah deformasi-retraksi</em> — bukti: $r:S^1\to\{1\}$ adalah retraksi tetapi $\text{id}_{S^1}\not\simeq c_1$; latihan: buat satu entri log untuk <em>simply connected $\not\implies$ contractible</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi penutup Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca masuk ke blok latihan Bab 13–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap retraksi selalu dapat diangkat menjadi homotopi ke identitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan menyusun homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji keterampilan langsung menulis rumus $H(x,t)$ secara akurat pada cakram, lingkaran, ruang tertusuk, dan ruang fungsi.</p>

  <details>
  <summary><h3>A. Soal peta pada cakram dan bidang konveks</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuatan homotopi linier dan variasi non-linier pada $D^2$ dan $\mathbb{R}^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun homotopi eksplisit antara dua pemetaan kontinu $f,g:S^1\to D^2$ dan antara dua fungsi $\mathbb{R}\to\mathbb{R}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menguji kasus $f(z)=z$ ke $g(z)=z^2$ di dalam $D^2$ serta penyusutan ke titik tertentu $p=(1/2,0)$. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam $D^2$, kombinasi konveks $(1-t)f(z)+tg(z)$ selalu tetap memenuhi $\|\cdot\|\le 1$ oleh ketaksamaan segitiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis $H(z,t)=(1-t)f(z)+tg(z)$; 2) Verifikasi $\|H(z,t)\|\le(1-t)\|f(z)\|+t\|g(z)\|\le(1-t)+t=1$; 3) Evaluasi batas $t=0$ dan $t=1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $f(z)=z$ dan $g(z)=z^2$ pada $S^1\to D^2$, $H(z,t)=(1-t)z+tz^2$ sah; latihan: buat homotopi dari $f(z)=z$ ke peta konstan $g(z)=i/2$ di $D^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika kodomain diganti menjadi $S^1$ saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai kombinasi $(1-t)z+tz^2$ lalu mengira citranya tetap berada di lingkaran tepi $S^1$.</p>
  </details>

  <details>
  <summary><h3>B. Soal peta pada lingkaran $S^1$</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan homotopi sudut pada kodomain tak konveks $S^1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun homotopi antara $f(z)=z$ dan $g(z)=-z$ di $S^1$, serta antara $z\mapsto z$ dan $z\mapsto z e^{i\alpha}$ untuk sudut $\alpha$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan perkalian bilangan kompleks satuan $e^{it\alpha}$ agar citra selalu berjarak 1 dari titik asal. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian oleh $e^{i\theta(t)}$ mengawetkan modulus: $|z\cdot e^{i\theta(t)}|=|z|=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Nyatakan transformasi sudut sebagai $\theta(t)=t\alpha$; 2) Definisikan $H(z,t)=z\cdot e^{it\alpha}$; 3) Pastikan $|H(z,t)|=1$ untuk semua $t\in[0,1]$ dan verifikasi batas $t=0,1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $f(z)=z$ dan $g(z)=-z=ze^{i\pi}$, ambil $H(z,t)=z e^{i\pi t}$ (rotasi $180^\circ$); latihan: buktikan setiap rotasi $R_\alpha:S^1\to S^1$ homotopik ke identitas $\text{id}_{S^1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan berderajat berbeda seperti $z\mapsto z$ dan $z\mapsto z^2$ <em>tidak</em> homotopik di $S^1$ (dibuktikan di Buku 25).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan solusi bagi masalah kegagalan garis lurus Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menginterpolasi sudut dengan $f(z)=z$ dan $g(z)=\bar{z}$ (refleksi tidak homotopik ke identitas di $S^1$!).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran <em>path-homotopy</em> dan <em>based homotopy</em></h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat $\text{rel }\{0,1\}$ pada bidang tertusuk dan ruang bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun <em>path-homotopy</em> antara dua lintasan berbeda dari $(-1,0)$ ke $(1,0)$ di belahan atas $\mathbb{R}^2\setminus\{0\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menginterpolasi busur setengah lingkaran atas dengan segmen garis melengkung melalui $(0,2)$. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua lintasan berada di dalam belahan terbuka $\{(x,y):y\gt 0\}$ (atau tertutup tanpa $(0,0)$) yang konveks!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis rumus parametrik $f(s)$ dan $g(s)$ untuk $s\in[0,1]$; 2) Pastikan $f(0)=g(0)$ dan $f(1)=g(1)$; 3) Gunakan homotopi linier dan buktikan $H(s,t)\ne(0,0)$ untuk seluruh $(s,t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $f(s)=(\cos(\pi(1-s)),\sin(\pi(1-s)))$ dan $g(s)=(2s-1, 4s(1-s))$ sama-sama punya $y\gt 0$ untuk $s\in(0,1)$; latihan: cek bahwa homotopi garis lurus keduanya tidak pernah menyentuh titik asal $(0,0)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Lintasan atas dan lintasan bawah <em>tidak</em> homotopik rel titik ujung di $\mathbb{R}^2\setminus\{0\}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 2.A–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghubungkan lintasan atas dan lintasan bawah memakai interpolasi linier (langsung menabrak $(0,0)$!).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan langkah demi langkah soal homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan verifikasi lengkap bagi latihan A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bukti norma, modulus, dan kestabilan titik ujung di solusinya.</p>
  <h4>Poin bahasan</h4>
  <p>Menjabarkan pengecekan $H(s,t)\ne(0,0)$ di subbab C dengan memisahkan kasus ujung $s\in\{0,1\}$ dan interior $s\in(0,1)$. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi konveks dua titik di $\mathbb{R}^2$ yang keduanya memiliki $y\gt 0$ pasti tetap memiliki $y\gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk $s=0$, $H(0,t)=(-1,0)\ne(0,0)$; 2) Untuk $s=1$, $H(1,t)=(1,0)\ne(0,0)$; 3) Untuk $s\in(0,1)$, komponen-$y$ adalah $(1-t)\sin(\pi(1-s))+t\cdot 4s(1-s)\gt 0$ sehingga tidak mungkin $(0,0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi: seluruh pengecekan selesai dalam tiga baris tanpa aljabar rumit; latihan: ulangi verifikasi serupa untuk $f(s)=e^{i\pi s}$ dan $g(s)=2e^{i\pi s}$ di $\mathbb{C}\setminus\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada keterbacaan dan ketelitian argumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim komponen-$y\gt 0$ untuk <em>seluruh</em> $s\in[0,1]$ padahal di $s=0,1$ nilainya $0$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membuktikan ketak-kosongan atau kesamaan kelas $[S^n, S^m]$</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan normalisasi Bab 1.C pada pemetaan antar-bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan setiap pemetaan kontinu tak surjektif $f:S^n\to S^n$ bersifat nulhomotopik.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai proyeksi stereografik dari titik $p\in S^n\setminus f(S^n)$ ke $\mathbb{R}^n$ yang kontraktif. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S^n\setminus\{p\}\cong\mathbb{R}^n$ bersifat kontraktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ambil titik $p\notin f(S^n)$; 2) Anggap $f$ sebagai pemetaan $S^n\to S^n\setminus\{p\}$; 3) Komposisikan dengan homeomorfisma stereografik ke $\mathbb{R}^n$ lalu ciutkan ke titik asal; 4) Kembalikan ke $S^n$ lewat inklusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap pemetaan $f:S^1\to S^1$ yang melewatkan kutub utara $N$ dapat diruntuhkan ke kutub selatan $S$; latihan: apakah setiap pemetaan $f:S^1\to S^2$ <em>mulus</em> (tak menutupi $S^2$ oleh teorema Sard) bersifat nulhomotopik?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus surjektif yang memerlukan derajat Brouwer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan proyeksi stereografik Buku 23 Bab 9.A–B dengan homotopi Buku 24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengklaim setiap peta <em>kontinu</em> $S^1\to S^2$ melewatkan satu titik (salah! kurva Peano dari Buku 22 dapat surjektif ke $S^2$, jadi perlu hampiran selular!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah deformasi menjaga orientasi atau kelas lilitan</h3></summary>
  <p><strong>Catatan:</strong> Menutup Bab 13 dengan peringatan intuitif menuju derajat pemetaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji secara intuitif apakah dua pemetaan $S^1\to S^1$ dapat dideformasi satu sama lain.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan pemetaan $z\mapsto z^n$ untuk $n=0, 1, 2, -1$ dari jumlah putaran mengelilingi titik asal. Latihan konstruksi rumus homotopi eksplisit mengikuti gaya [S3] §51 dan [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah putaran (<em>winding number</em>) adalah invarian homotopi pada $[S^1,S^1]\cong\mathbb{Z}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Lacak perubahan sudut saat $z$ berputar satu kali berlawanan arah jarum jam; 2) Catat bilangan bulat putaran $n$; 3) Simpulkan dua peta dengan $n$ berbeda tidak bisa saling dideformasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $z\mapsto z$ ($n=1$) dan $z\mapsto\bar{z}=z^{-1}$ ($n=-1$) tidak homotopik di $S^1$; latihan: prediksi apakah $z\mapsto z^2$ dan $z\mapsto -z^2$ homotopik di $S^1$ (ya, keduanya $n=2$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti formal melalui pengangkatan (<em>lifting</em>) ruang berkover berada di Buku 26–27.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pratinjau langsung menuju Kelompok 06 lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $\deg(-z)=-1$ pada refleksi, maka peta antipodal $-z$ di $S^1$ juga berderajat $-1$ (salah! $-z=e^{i\pi}z$ berderajat $+1$!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan retraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan rumus retraksi dan deformasi-retraksi pada cakram, kerucut, silinder, dan ruang berlubang.</p>

  <details>
  <summary><h3>A. Soal retraksi cakram dan bola pejal</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuatan retraksi ke subruang dalam dan subruang batas yang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun retraksi dari $D^2$ ke: (a) titik pusat, (b) diameter $[-1,1]\times\{0\}$, (c) subcakram tertutup $\{r\le 1/2\}$, serta menjelaskan mengapa $S^1$ bukan retrak dari $D^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan proyeksi ortogonal untuk diameter dan pemotongan jari-jari untuk subcakram. Latihan pembuktian retraksi dan kerucut bersandar pada [S1] Ch. 0 hlm. 8–10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan jepit radial: $r(x)=x$ bila $\|x\|\le 1/2$, dan $r(x)=\frac{x}{2\|x\|}$ bila $\|x\|\gt 1/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan $r$ kontinu pada lingkaran sambungan $\|x\|=1/2$ (<em>Pasting Lemma</em>); 2) Verifikasi $r(a)=a$ pada subcakram $\|a\|\le 1/2$; 3) Uji apakah ia juga dapat diangkat menjadi deformasi-retraksi kuat ($H(x,t)=(1-t)x+tr(x)$!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi $(x,y)\mapsto(x,0)$ meretraksi $D^2$ ke diameternya sekaligus merupakan deformasi-retraksi lewat $H((x,y),t)=(x,(1-t)y)$; latihan: buktikan tidak ada retraksi $B^3\to S^2$ (dengan mengandaikan teorema titik tetap Brouwer 3D).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas retraksi <em>lemah</em> non-kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6 dan 7 secara berdampingan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba meretraksi $D^2$ ke <em>anulus</em> $1/2\le\|x\|\le 1$ (mustahil! sebab jika ada, lalu dikomposisikan dengan proyeksi anulus ke $S^1$, akan tercipta retraksi $D^2\to S^1$!).</p>
  </details>

  <details>
  <summary><h3>B. Soal retraksi dan deformasi pada kerucut</h3></summary>
  <p><strong>Catatan:</strong> Menguji konstruksi pemetaan turun ke alas atau naik ke puncak kerucut $CX$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa kerucut $CX$ selalu ter-deformasi-retraksi kuat ke titik puncaknya $v$, dan $CX\setminus\{v\}$ ter-deformasi-retraksi ke alasnya $X\times\{0\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan koordinat parameter tinggi $s\in[0,1]$ pada kerucut. Latihan pembuktian retraksi dan kerucut bersandar pada [S1] Ch. 0 hlm. 8–10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $CX=(X\times I)/(X\times\{1\})$, alas adalah $s=0$ dan puncak adalah $s=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Menuju puncak $v$: $H([x,s],t)=[x,(1-t)s+t]$ (selalu kontinu dan mengunci $s=1$); 2) Menuju alas dari $CX\setminus\{v\}$: $G([x,s],t)=[x,(1-t)s]$ (terdefinisi baik karena $s\lt 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerucut berlubang puncak $CS^1\setminus\{v\}\cong D^2\setminus\{0\}$ langsung ter-deformasi-retraksi ke lingkaran alas $S^1$; latihan: terapkan pada kerucut atas persegi $CD^2$ yang dikurangi titik puncaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Alas $X\times\{0\}$ tidak bisa menjadi retrak dari kerucut penuh $CX$ bila $X$ tidak kontraktif (contoh: $D^2\not\to S^1$!).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7.A dan Bab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menarik seluruh kerucut $CS^1$ ke alasnya $S^1$ dengan $G$ sambil lupa bahwa di puncak $s=1$ nilainya bergantung pada $x$!</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran retraksi ruang berlubang dan hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Melatih kreativitas menentukan retrak paling sederhana dari ruang 2D dan 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari deformasi-retrak berdimensi rendah untuk: (a) $\mathbb{R}^2\setminus D^2_o$, (b) $S^1\times\mathbb{R}$, (c) $\mathbb{R}^3\setminus\text{sumbu }z$, dan (d) $D^2\times S^1$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi faktor kontraktif dan menyusutkannya menjadi satu titik. Latihan pembuktian retraksi dan kerucut bersandar pada [S1] Ch. 0 hlm. 8–10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang $\mathbb{R}^2\setminus\text{cakram terbuka}$ ter-deformasi-retraksi ke batas $S^1$ lewat $r(x)=x/\|x\|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi inti ruang (biasanya $S^1$ atau $S^1\vee S^1$); 2) Tulis pemetaan penyusutan komponen berlebih; 3) Verifikasi seluruh syarat deformasi-retraksi kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus pejal $D^2\times S^1$ menyusut ke lingkaran inti $\{0\}\times S^1$ via $H((u,z),t)=((1-t)u,z)$; latihan: cari deformasi-retrak sederhana untuk $T^2\times[0,1]$ dan untuk $(\mathbb{R}^2\setminus\{(0,0)\})\times[0,1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ruang standar yang sering muncul dalam topologi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4.D dan 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menganggap $\mathbb{R}^3\setminus\text{sumbu }z$ ter-deformasi-retraksi ke bola $S^2$ (ia runtuh ke $S^1$!).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan langkah demi langkah soal retraksi</h3></summary>
  <p><strong>Catatan:</strong> Memberi rujukan pemeriksaan lengkap untuk latihan A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kekontinuan pada sambungan batas dan ketakterdefinisian di titik terlarang.</p>
  <h4>Poin bahasan</h4>
  <p>Menguraikan bukti singkat mengapa $D^2$ tak bisa diretraksi ke anulus $1/2\le\|x\|\le 1$ menggunakan komposisi retraksi. Latihan pembuktian retraksi dan kerucut bersandar pada [S1] Ch. 0 hlm. 8–10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat <em>menjadi retrak</em> bersifat transitif: jika $B$ retrak dari $A$ dan $A$ retrak dari $X$, maka $B$ retrak dari $X$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Misalkan $r_1:D^2\to A$ retraksi ke anulus; 2) Gunakan $r_2:A\to S^1$, $r_2(x)=x/\|x\|$; 3) Komposisi $r_2\circ r_1:D^2\to S^1$ adalah retraksi kontinu, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: trik komposisi retraksi ini sering dipakai untuk menyangkal eksistensi retraksi pada ruang berlubang tanpa menghitung ulang $\pi_1$; latihan: gunakan trik sama untuk membuktikan $D^2$ tidak bisa diretraksi ke $D^2\setminus\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sebarang rantai subruang $B\subset A\subset X$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian latihan Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah $r_2(r_1(a))=a$ untuk setiap $a\in B$.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa apakah deformasi menjaga keutuhan batas $A$</h3></summary>
  <p><strong>Catatan:</strong> Melakukan audit akhir pada rumus deformasi-retraksi sebelum dipakai di buku lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah suatu rumus $H(x,t)$ mengunci setiap titik $a\in A$ sepanjang waktu $t\in[0,1]$.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan rumus yang benar mengunci $A$ versus rumus yang hanya memetakan $A$ kembali ke $A$ di $t=1$. Latihan pembuktian retraksi dan kerucut bersandar pada [S1] Ch. 0 hlm. 8–10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kuat: $\forall a\in A,\;\forall t\in[0,1],\;H(a,t)=a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Substitusikan titik generik $a\in A$ ke dalam $H(x,t)$; 2) Sederhanakan hingga seluruh suku $t$ saling meniadakan; 3) Jika variabel $t$ masih tersisa, rumus gagal menjadi deformasi-retraksi kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $X=[0,1]$ dan $A=[0,1/2]$, rumus $H(x,t)=(1-t)x+t\min(x,1/2)$ memberi $H(a,t)=(1-t)a+ta=a$ (variabel $t$ hilang! Sah!); latihan: uji $H(x,t)=(1-t)x+t(x/2)$ terhadap $A=\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji aljabar langsung untuk keketatan definisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung ke soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $H(a,1)=a$, maka $H(a,t)=a$ otomatis terpenuhi di tengah jalan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita meruntuhkan bentuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep deformasi-retraksi dan tipe homotopi untuk menyederhanakan model bentuk fisik, kerangka kawat, dan lintasan robotik.</p>

  <details>
  <summary><h3>A. Membaca spesifikasi bentuk menjadi model ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan benda 3D atau pola datar sehari-hari menjadi ruang matematika ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan cangkir bertangkai, gantungan kunci, pipa bercabang-T, dan jaring kawat.</p>
  <h4>Poin bahasan</h4>
  <p>Mengabaikan ketebalan kecil untuk mereduksi benda menjadi <em>kerangka</em> berdimensi 1 atau 2. Pemodelan penyederhanaan bentuk mekanis dan huruf memakai ilustrasi [S1] Ch. 0 hlm. 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh klasik: cangkir kopi padat bertangkai satu (<em>solid torus</em>!) memiliki tipe homotopi yang sama dengan donat pejal dan lingkaran $S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi apakah benda <em>berongga</em> (permukaan) atau <em>pejal</em> (volume padat); 2) Hitung rongga tembus (<em>tunnel</em>) dan rongga tertutup (<em>cavity</em>); 3) Nyatakan model topologi standarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mug bertangkai pejal $\simeq S^1$, sedangkan mug bertangkai berongga berdinding tipis (torus dengan satu cakram buka dibuang berretraksi ke baji dua lingkaran) berbeda; latihan: modelkan kerangka meja 4 kaki (permukaan atas + 4 batang kaki).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyederhanaan homotopi, bukan analisis kekuatan struktur.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 5.B dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan cangkir pejal dengan permukaan cangkir berongga tanpa mengecek tebal dinding.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun langkah deformasi meruntuhkan bentuk</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan <em>collapsing</em> yang legal secara topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan 2–4 langkah untuk meruntuhkan benda pejal seperti mug, kunci, atau bingkai kacamata menjadi graf.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusutkan bagian pejal bebas (seperti badan cangkir, pegangan kunci, atau gagang kacamata) tanpa memotong lubang tembus. Pemodelan penyederhanaan bentuk mekanis dan huruf memakai ilustrasi [S1] Ch. 0 hlm. 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap tahap penyusutan harus mempertahankan sifat deformasi-retraksi kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Empiskan seluruh cabang/batang berujung bebas ke badan utama; 2) Tipiskan dinding tebal menjadi permukaan atau kurva inti; 3) Sisakan <em>kerangka</em> minimal berupa titik, $S^1$, atau $\bigvee_k S^1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bingkai kacamata (dua lingkaran bingkai + jembatan hidung + dua gagang bebas): (1) runtuhkan dua gagang ke bingkai, (2) ciutkan jembatan hidung yang kontraktif $\to$ tersisa angka-8 ($S^1\vee S^1$)!; latihan: runtuhkan bentuk <em>pretzel</em> tiga lubang pejal.</p>
  <h4>Batas Cakupan</h4>
  <p>Langkah tidak perlu ditulis sebagai rumus analitis koordinat penuh bila struktur CW jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung prinsip <em>collapsing</em> Bab 7.C dan 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memotong jembatan di antara dua bingkai alih-alih menciutkannya menjadi satu titik.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan jumlah lubang esensial dari tipe homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung invariansi bentuk untuk membedakan dua objek fisik yang tampak mirip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kerangka kawat berbentuk kubus, bola berongga, dan donat pejal dari tipe homotopinya.</p>
  <h4>Poin bahasan</h4>
  <p>Mencatat bahwa kerangka kawat kubus pejal/kosong memiliki $V=8, E=12\implies\chi=-4$, sehingga bertipe homotopi buket 5 lingkaran ($\bigvee_5 S^1$). Pemodelan penyederhanaan bentuk mekanis dan huruf memakai ilustrasi [S1] Ch. 0 hlm. 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus graf terhubung: jumlah lingkaran pada buket adalah $k=E-V+1=1-\chi$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung simpul dan rusuk dari kerangka kawat; 2) Terapkan $k=E-V+1$; 3) Nyatakan tipe homotopi sebagai $\bigvee_k S^1$ (atau $\{pt\}$ bila $k=0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kerangka tetrahedron ($V=4,E=6$) memiliki $k=6-4+1=3$, sehingga bertipe homotopi $\bigvee_3 S^1$; latihan: hitung tipe homotopi kerangka prisma segitiga ($V=6,E=9$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kerangka 1D (hanya rusuk, tanpa dinding muka tertutup).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan kembali rumus karakteristik Euler Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $k=E-V+1$ pada <em>permukaan tertutup</em> kubus (yang bertipe homotopi $S^2$, bukan $\bigvee_5 S^1$!).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kembali apakah ada rongga tertutup yang terlewat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal meruntuhkan bola berongga menjadi titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan lubang tembus ($S^1$) dari rongga tertutup di dalam objek ($S^2$).</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan bola tenis pejal ($B^3\simeq\{pt\}$) terhadap bola tenis berongga ($S^2\not\simeq\{pt\}$). Pemodelan penyederhanaan bentuk mekanis dan huruf memakai ilustrasi [S1] Ch. 0 hlm. 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rongga tertutup 3D menghasilkan faktor $S^2$ yang tidak bisa diciutkan tanpa merobek permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah ruang memiliki dinding tertutup tanpa lubang kecil; 2) Jika tertutup utuh (seperti balon terikat), pertahankan sebagai $S^2$ atau $T^2$; 3) Jika tertusuk satu lubang saja (seperti bola kempis bocor), ia langsung runtuh ke titik/graf!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola $S^2$ dikurangi 1 titik homeomorfik ke $\mathbb{R}^2$ (kontraktif!), sedangkan bola $S^2$ utuh tidak kontraktif; latihan: tentukan tipe homotopi bola berongga dengan 2 lubang jarum.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti homologi $H_2(S^2)=\mathbb{Z}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kembali peringatan Bab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira balon tertutup berisi udara dapat diruntuhkan menjadi titik seperti bola pejal.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil penyederhanaan dalam ringkasan klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh temuan skenario dalam format yang mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat daftar klasifikasi benda menurut tipe homotopi: <em>Titik</em>, $S^1$, $\bigvee_k S^1$, dan $S^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Menyertakan alasan singkat dan jumlah lubang untuk setiap benda. Pemodelan penyederhanaan bentuk mekanis dan huruf memakai ilustrasi [S1] Ch. 0 hlm. 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi homotopi mengelompokkan benda-benda yang tampak sangat berbeda ke dalam sedikit kelas baku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis nama benda dan model idealnya; 2) Tulis urutan <em>collapsing</em> singkat; 3) Masukkan ke kelas baku akhir beserta nilai $\chi$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mug pejal, sedotan, dan cincin $\to$ kelas $S^1$ ($\chi=0$); latihan: tambahkan 2 benda rumah tangga baru ke setiap kelas.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada tingkat pemodelan intuitif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok soal cerita sebelum penaksiran cepat Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan asumsi <em>pejal</em> vs <em>berongga</em> pada tabel klasifikasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir tipe homotopi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih strategi estimasi cepat untuk menebak tipe homotopi sebuah ruang kompleks sebelum menulis bukti deformasi formal.</p>

  <details>
  <summary><h3>A. Menggunakan ruang model pembanding baku</h3></summary>
  <p><strong>Catatan:</strong> Membangun perpustakaan mental berisi $\{pt\}, S^1, S^2, T^2, \bigvee_k S^1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan ruang baru dengan model baku paling sederhana berdasarkan dimensi inti dan lubangnya.</p>
  <h4>Poin bahasan</h4>
  <p>Menilai berapa dimensi inti terendah setelah semua bagian "tebal" ditekan habis. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tipe homotopi suatu ruang terhubung dengan sedikit lubang biasanya jatuh pada titik, $S^n$, $T^2$, atau buket bola $\bigvee S^{n_i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tekan semua bagian berketebalan seragam; 2) Pangkas seluruh ujung bebas; 3) Cocokkan sisa <em>kerangka</em> ke perpustakaan model baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang $\mathbb{R}^2$ dikurangi satu cakram tertutup dan satu titik lain memiliki 2 lubang tembus sehingga ditaksir sebagai $S^1\vee S^1$; latihan: taksir tipe homotopi dari $\mathbb{R}^3$ dikurangi dua bola pejal terpisah ($S^2\vee S^2$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merupakan tebakan terarah untuk memandu bukti formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan pengalaman Bab 5, 11, dan 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak $\mathbb{R}^3$ dikurangi dua bola pejal sebagai $S^1\vee S^1$ karena menyamakan lubang 3D dengan lubang 2D.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran memakai karakteristik Euler</h3></summary>
  <p><strong>Catatan:</strong> Memakai hitungan cepat $\chi$ untuk menolak tebakan yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah tebakan $X\simeq Y$ konsisten dengan $\chi(X)=\chi(Y)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung $\chi$ secara kasar dari dekomposisi sel untuk menyingkirkan kandidat yang salah. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu: jika $X\simeq Y$, maka $\chi(X)=\chi(Y)$ (bila keduanya memiliki sel berhingga).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\chi$ ruang asli dari simpul, sisi, muka; 2) Hitung $\chi$ ruang tebakan; 3) Jika berbeda, tebakan pasti salah dan harus direvisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seseorang menebak torus tertusuk satu titik ($T^2\setminus\{p\}$) bertipe homotopi $S^1$ ($\chi=0$); padahal membuang satu muka dari dekomposisi $T^2$ ($V=1,E=2,F=0$) memberi $\chi=-1\ne 0$ (sebenarnya $S^1\vee S^1$!); latihan: cek kewajaran tebakan bahwa kubus pejal dikurangi satu garis tembus bertipe $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya valid untuk ruang yang memiliki dekomposisi kompleks sel berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji $\chi$ sebelum menghabiskan waktu mencari deformasi yang tidak ada.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan pengaruh penghapusan titik atau subruang</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi dampak topologis saat melubangi manifold dengan satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir tipe homotopi dari $S^n\setminus\{p\}$, $T^2\setminus\{p\}$, dan $D^n\setminus\{p\}$.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan penghapusan titik interior versus titik batas. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan satu titik interior dari manifold tertutup berdimensi 2 selalu membolehkan ia diruntuhkan ke kerangka 1-dimensi (buket lingkaran).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah titik yang dihapus berada di interior atau di batas; 2) Bila di batas (seperti $D^2\setminus\{(1,0)\}$), ruang tetap kontraktif; 3) Bila di interior, ruang melubangi muka 2D sehingga runtuh ke kerangka tepinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}P^2\setminus\{p\}$ (kuotien cakram dengan antipodal tepi ditempel) runtuh ke garis proyektif tepinya $\mathbb{R}P^1\cong S^1$!; latihan: prediksi tipe homotopi botol Klein tertusuk satu titik ($S^1\vee S^1$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada ruang non-manifold seperti <em>topologist's sine curve</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang kuotien Buku 23 Bab 18 dengan homotopi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka menghapus satu titik dari $S^2$ menghasilkan ruang berlubang seperti $\mathbb{R}^2\setminus\{0\}$ (salah! $S^2\setminus\{p\}\cong\mathbb{R}^2$ kontraktif!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat batas penaksiran heuristik pada ruang patologis</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan kapan intuisi <em>collapsing</em> bisa menipu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebut dua ruang yang menipu penaksiran visual: <em>comb space</em> dan <em>topologist's sine curve</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa ruang tak terhubung lokal dapat terlihat "satu kesatuan" namun gagal memiliki deformasi sederhana. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Intuisi <em>collapsing</em> paling aman diterapkan pada kompleks CW berhingga dan manifold halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa apakah ruang memiliki akumulasi tak hingga lengkungan/gigi; 2) Bila ya, jangan gunakan taksiran visual; 3) Periksa langsung syarat kekontinuan di titik akumulasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Warsaw circle</em> terlihat seperti lingkaran tetapi terhubung sederhana secara homotopi ($\pi_1=0$) namun <em>tidak</em> kontraktif (bukan $\simeq\{pt\}$)!; latihan: catat mengapa <em>Warsaw circle</em> berbeda dari $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menyebut <em>Warsaw circle</em> sebagai peringatan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan kehati-hatian [S1] dan [S4].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kurva tertutup di bidang bertipe homotopi $S^1$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menaksir tipe homotopi empat ruang baru</h3></summary>
  <p><strong>Catatan:</strong> Menguji kecepatan dan ketepatan estimasi pada contoh bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir tipe homotopi dan menulis 1 kalimat alasan bagi: (a) $\mathbb{R}^2$ dikurangi dua sinar sejajar, (b) silinder tanpa tutup dikurangi satu titik tengah, (c) $S^2$ ditempeli satu tangkai luar, dan (d) $D^3$ dikurangi dua titik interior.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai kombinasi pemangkasan bebas, penghapusan titik, dan hitungan rongga. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap taksiran wajib diikuti <em>uji kewajaran</em> menggunakan $\pi_0$, $\chi$, atau keterhubungan sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Prediksi ruang model baku; 2) Sketsa langkah <em>collapsing</em> dalam satu kalimat; 3) Lakukan cek cepat invarian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (c) $S^2$ ditempeli tangkai garis memiliki tangkai bebas yang dapat diruntuhkan ke titik tempel sehingga $\simeq S^2$; latihan: selesaikan estimasi untuk (a), (b), dan (d).</p>
  <h4>Batas Cakupan</h4>
  <p>Taksiran diarahkan menjadi bukti penuh di latihan terstruktur atau Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan jembatan menuju Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuang satu titik dari silinder tetap memberi $S^1$ (faktanya ia menjadi $S^1\vee S^1$!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa apakah dua ruang yang ditaksir sama benar-benar berdimensi inti sama</h3></summary>
  <p><strong>Catatan:</strong> Menyaring taksiran memakai batas dimensi <em>kerangka homotopi</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak taksiran ketika rongga berdimensi lebih tinggi diabaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Membedakan rongga 1D ($S^1$) dari rongga 2D ($S^2$) pada taksiran awal. Teknik penaksiran tipe homotopi merujuk pada kerangka deformasi [S1] Ch. 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghapusan titik interior dari $\mathbb{R}^n$ menyisakan bola $S^{n-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung dimensi ruang induk $n$ dan dimensi objek yang dibuang $k$; 2) Jika $k=0$ (titik), bola penghalang berdimensi $n-1$; 3) Jangan pernah mengganti $S^2$ dengan $S^1$ dalam taksiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\mathbb{R}^4\setminus\{0\}\simeq S^3$, bukan $S^2$ maupun $S^1$; latihan: prediksi ruang penghalang ketika sebuah <em>bidang</em> dihapus dari $\mathbb{R}^3$ (dua komponen kontraktif $\{p,q\}$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada subruang bersih di dalam $\mathbb{R}^n$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamaratakan setiap "lubang di ruang" sebagai salinan lingkaran $S^1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Homotopi dan invarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum peran sentral homotopi dalam arsitektur topologi aljabar sebagai fondasi bagi grup pokok (Buku 25), ruang berkover (Buku 26–28), dan homologi (Buku 29–33).</p>

  <details>
  <summary><h3>A. Fungtor dari ruang topologi ke aljabar</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa topologi aljabar mengubah masalah geometri menjadi masalah grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan skema umum <em>ruang $\to$ invarian aljabar</em> dan <em>peta kontinu $\to$ homomorfisma</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana sifat komposisi (Bab 3.D) memastikan pemetaan homotopik menghasilkan homomorfisma yang sama. Peran homotopi sebagai jembatan menuju $\pi_1$ dan homologi mengacu pada [S2] Bab 1 dan [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Invarian homotopi aljabar bersifat <em>functorial</em>: $f\simeq g\implies F(f)=F(g)$ dan $X\simeq Y\implies F(X)\cong F(Y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Mulai dari dua ruang $X,Y$ yang sulit dibandingkan geometrinya; 2) Terapkan invarian $F$ (seperti $\pi_1$ atau $H_n$); 3) Bila $F(X)\not\cong F(Y)$, simpulkan pasti $X\not\simeq Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan $S^1$ dan $D^2$ tak setara menjadi sepele setelah diubah menjadi $\mathbb{Z}\not\cong 0$; latihan: terapkan pola logika serupa untuk membuktikan tidak ada retraksi $D^2\to S^1$ dari fakta $\text{id}_\mathbb{Z}$ tak bisa difaktorkan lewat $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma Eilenberg–Steenrod atau definisi kategori formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan langsung menuju Buku 25–33.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kegagalan invarian membedakan dua ruang berarti kedua ruang pasti setara.</p>
  </details>

  <details>
  <summary><h3>B. Jembatan ke grup pokok $\pi_1(X,x_0)$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tepat materi Bab 24 mana yang langsung dipakai di Buku 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tiga bahan utama grup pokok: <em>loop</em>, <em>path-homotopy</em> (Bab 2), dan sifat ekuivalensi (Bab 3).</p>
  <h4>Poin bahasan</h4>
  <p>Memperlihatkan operasi penggabungan (<em>concatenation</em>) dua <em>loop</em> yang hanya menjadi asosiatif <em>setelah</em> mengambil kelas homotopi. Peran homotopi sebagai jembatan menuju $\pi_1$ dan homologi mengacu pada [S2] Bab 1 dan [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkalian dua lintasan $\gamma_1*\gamma_2$ memenuhi $(\gamma_1\ast\gamma_2)\ast\gamma_3\simeq_p\gamma_1\ast(\gamma_2\ast\gamma_3)$ melalui reparametrisasi (Bab 2.B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Definisikan elemen sebagai kelas $[\gamma]$ dari <em>loop</em> berdasar $x_0$ (Bab 2.C); 2) Definisikan identitas $[c_{x_0}]$ dan invers $[\bar{\gamma}]$; 3) Verifikasi seluruh aksioma grup melalui homotopi eksplisit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lingkaran $S^1$, kelas lilitan $[z\mapsto z^m]$ dan $[z\mapsto z^n]$ menghasilkan $[z\mapsto z^{m+n}]$, membentuk grup $(\mathbb{Z},+)$; latihan: catat mengapa <em>based homotopy</em> (bukan homotopi bebas) wajib dipakai agar $\gamma_1*\gamma_2$ terdefinisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Seifert–van Kampen dan perhitungan penuh $\pi_1$ berada di Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan erat Bab 2–3 ke Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendefinisikan grup pokok dengan homotopi bebas tanpa mengunci $x_0$.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa batas cakupan kita berhenti sebelum homotopi ordo tinggi?</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin ekspektasi jenjang pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cakupan $\pi_0$ (komponen), $\pi_1$ (<em>loop</em> dari $S^1$), dan $\pi_n$ (peta dari $S^n$ untuk $n\ge 2$).</p>
  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara singkat mengapa menghitung $\pi_n(S^m)$ untuk $n\gt m$ jauh lebih rumit (misalnya $\pi_3(S^2)=\mathbb{Z}$!). Peran homotopi sebagai jembatan menuju $\pi_1$ dan homologi mengacu pada [S2] Bab 1 dan [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup homotopi tinggi $\pi_n(X,x_0)=[(S^n,s_0),(X,x_0)]_*$ bersifat abelian untuk seluruh $n\ge 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pahami bahwa seluruh konsep <em>homotopi, rel $A$, ekuivalensi, dan HEP</em> di Buku 24 berlaku umum; 2) Fokuskan aplikasi pada $\pi_1$ (Buku 25) dan homologi (Buku 29); 3) Tunda perhitungan $\pi_n$ ke jenjang pascasarjana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak seperti $\pi_1(S^1)=\mathbb{Z}$ dan $\pi_k(S^1)=0$ untuk $k\ge 2$, bola $S^2$ memiliki $\pi_3(S^2)=\mathbb{Z}$ (fibrasi Hopf); latihan: identifikasi satu invarian dasar Buku 24 yang membedakan $S^0$ dan $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan fibrasi Hopf maupun urutan eksak panjang fibrasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan resmi di bagian kepala Blueprint.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\pi_n(S^m)=0$ untuk semua $n\gt m$ sebagaimana intuisi dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir kekuatan gabungan dimensi dan homotopi</h3></summary>
  <p><strong>Catatan:</strong> Memadukan dua senjata dari Buku 23 dan Buku 24.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan dimensi topologis dan tipe homotopi secara komplementer dalam mengklasifikasikan ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan contoh pasangan ruang yang gagal dibedakan oleh salah satu alat tetapi terpisah tegas oleh alat lainnya. Peran homotopi sebagai jembatan menuju $\pi_1$ dan homologi mengacu pada [S2] Bab 1 dan [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi alat: $\dim$ memisahkan $\mathbb{R}^m$ vs $\mathbb{R}^n$ (keduanya kontraktif!); $\pi_1/\chi$ memisahkan $S^2$ vs $T^2$ (keduanya $\dim=2$!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Untuk menguji <em>homeomorfisma</em> ($\cong$), uji invarian dimensi (Buku 23) <strong>dan</strong> invarian homotopi (Buku 24); 2) Untuk menguji <em>tipe homotopi</em> ($\simeq$), hanya gunakan invarian homotopi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(D^2, S^1)$ dipisahkan oleh $\pi_1$ maupun $\dim$; $(D^2, D^3)$ hanya dipisahkan oleh $\dim$; $(S^2, T^2)$ hanya dipisahkan oleh $\pi_1/\chi$; latihan: cari alat yang memisahkan $S^1\times I$ dari pita Möbius (bukan $\dim$ dan bukan $\simeq$ — gunakan orientabilitas atau batas 2 vs 1 komponen!).</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis lintas buku antara Kelompok 05 dan 06.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan strategis sebelum studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan orientabilitas atau jumlah komponen batas ketika $\dim$ dan $\simeq$ keduanya bernilai sama.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa kesiapan menuju Buku 25</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh prasyarat teknis telah dikuasai sebelum melangkah ke Grup Pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi 4 kompetensi inti: rumus homotopi, <em>rel $A$</em>, ekuivalensi homotopi, dan deformasi-retraksi.</p>
  <h4>Poin bahasan</h4>
  <p>Merangkum skill yang langsung dieksekusi saat mengerjakan <em>path-homotopy</em> di Buku 25. Peran homotopi sebagai jembatan menuju $\pi_1$ dan homologi mengacu pada [S2] Bab 1 dan [S1] Ch. 0–1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberhasilan mempelajari Grup Pokok bergantung pada kelancaran <em>Pasting Lemma</em> dan penguncian titik pangkal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan mampu menulis $H$ balik dan gabungan (Bab 3.A–B); 2) Pastikan mampu memeriksa <em>rel $\{0,1\}$</em> (Bab 2.C); 3) Pastikan mampu menghitung deformasi-retraksi ke <em>kerangka</em> (Bab 7); 4) Lanjutkan ke studi kasus cincin Bab 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh uji cepat: tulis homotopi eksplisit dari lintasan $\gamma(s)=e^{i\pi s}$ ke $\gamma_2(s)=e^{i\pi s^2}$ rel $\{0,1\}$ (cukup $H(s,t)=e^{i\pi((1-t)s+ts^2)}$!); Latihan: tunjukkan mengapa lintasan $e^{2\pi i s}$ tidak dapat dihubungkan ke $c_1$ di $S^1$ rel $\{0,1\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan evaluasi mandiri tanpa skoring numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke teorema Seifert–van Kampen tanpa fasih menggunakan <em>Pasting Lemma</em> pada homotopi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus tipe homotopi cincin</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membedah secara utuh satu studi kasus integratif: membuktikan bahwa cincin/anulus tertutup, cincin terbuka, bidang tertusuk, dan pita Möbius semuanya bertipe homotopi sama dengan lingkaran $S^1$.</p>

  <details>
  <summary><h3>A. Membaca spesifikasi keempat ruang keluarga cincin</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan domain eksplisit keempat ruang sehingga tidak ada kerancuan batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi himpunan bagi anulus tertutup $A$, anulus terbuka $A^\circ$, bidang tertusuk $\mathbb{R}^2\setminus\{0\}$, dan pita Möbius $M$.</p>
  <h4>Poin bahasan</h4>
  <p>Menandai mana yang kompak, mana yang tak kompak, dan mana yang merupakan ruang kuotien. Studi kasus anulus, pita Möbius, dan cincin $S^1\times I$ merujuk pada [S1] Ch. 0 hlm. 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat ruang: $A=\{x\in\mathbb{R}^2:1\le\|x\|\le 2\}$, $A^\circ=\{1\lt\|x\|\lt 2\}$, $P=\mathbb{R}^2\setminus\{0\}$, dan $M=([0,1]\times[-1,1])/((0,y)\sim(1,-y))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi lingkaran inti $S^1$ (atau garis tengah $y=0$ pada $M$) di dalam masing-masing ruang; 2) Periksa bahwa $A, A^\circ, P$ semuanya berdimensi 2 dan saling berbeda sifat kekompakan atau batasnya; 3) Catat bahwa $M$ juga berdimensi 2 dan non-orientabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A$ memuat dua lingkaran batas, $A^\circ$ tak memuat batas, dan $M$ hanya memuat <em>satu</em> lingkaran batas; latihan: pastikan lingkaran tengah $y=0$ di $M$ benar-benar homeomorfik ke $S^1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan definisi baku $\mathbb{R}^2$ dan kuotien persegi dari Buku 23 Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh contoh keluarga $S^1$ dari Bab 5.C dan 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara jari-jari dalam $r=1$ pada $A$ vs jari-jari $r=3/2$ sebagai lingkaran tengah pada $A^\circ$.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis deformasi-retraksi eksak menuju $S^1$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan memverifikasi keempat rumus deformasi-retraksi secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara lengkap bahwa $S^1$ (atau lingkaran tengahnya) adalah deformasi-retrak kuat dari $A$, $A^\circ$, $P$, dan $M$.</p>
  <h4>Poin bahasan</h4>
  <p>Menjalankan uji 4 titik ($t=0$, $t=1$, interior, dan penguncian lingkaran inti) untuk keempat ruang. Studi kasus anulus, pita Möbius, dan cincin $S^1\times I$ merujuk pada [S1] Ch. 0 hlm. 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $A^\circ=\{1\lt\|x\|\lt 2\}$, gunakan lingkaran tengah $C_{3/2}=\{\|x\|=3/2\}$ lewat $H(x,t)=(1-t)x+t\frac{3x}{2\|x\|}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pada $A$ dan $P$: gunakan $H(x,t)=(1-t)x+t\frac{x}{\|x\|}$ menuju $S^1$; 2) Pada $A^\circ$: gunakan $H_{3/2}(x,t)=(1-t)x+t\frac{3x}{2\|x\|}$ menuju $C_{3/2}\cong S^1$; 3) Pada $M$: gunakan $\widetilde{H}((x,y),t)=(x,(1-t)y)$ lalu turunkan via sifat universal kuotien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh verifikasi $A^\circ$: karena $1\lt\|x\|\lt 2$ dan $1\lt 3/2\lt 2$, kombinasi konveks jari-jari $(1-t)\|x\|+t(3/2)$ selalu terletak di $(1,2)$! Sehingga $H_{3/2}$ tidak pernah keluar dari $A^\circ$; latihan: cek kekonsistenan $\widetilde{H}$ pada $(0,y)\sim(1,-y)$ di pita Möbius $M$.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi kekontinuan pada ruang kuotien $M$ memakai fakta $I$ kompak lokal Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 7.A dan 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mendeformasikan $A^\circ=\{1\lt\|x\|\lt 2\}$ ke lingkaran $\|x\|=1$ padahal $S^1$ bahkan bukan himpunan bagian dari $A^\circ$!</p>
  </details>

  <details>
  <summary><h3>C. Menyusun bukti transitivitas bahwa keempat ruang saling setara homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keempat hasil ke dalam satu pernyataan ekuivalensi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $A\simeq A^\circ\simeq P\simeq M\simeq S^1$ tanpa menulis 6 pasang homotopi terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Memanfaatkan fakta bahwa setiap ruang setara homotopi dengan $S^1$, lalu menggunakan sifat simetris dan transitif Bab 4.B. Studi kasus anulus, pita Möbius, dan cincin $S^1\times I$ merujuk pada [S1] Ch. 0 hlm. 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X_i\simeq S^1$ untuk $i=1,2,3,4$, maka $X_i\simeq X_j$ untuk seluruh pasangan $i,j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Simpulkan $A\simeq S^1, A^\circ\simeq S^1, P\simeq S^1, M\simeq S^1$ dari deformasi-retraksi; 2) Gunakan sifat simetris dan transitif untuk menghubungkan $A\simeq M$ dan $A^\circ\simeq P$; 3) Tuliskan secara eksplisit satu peta komposit $A\to M$ sebagai ilustrasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh peta langsung $A\to M$: petakan $x\in A$ ke $x/\|x\|\in S^1$, lalu inklusikan ke lingkaran tengah $y=0$ pada pita Möbius $M$; latihan: tulis peta balik $M\to A$ dan periksa komposisinya homotopik ke identitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi homeomorfisma penuh atas keempat ruang (sudah jelas berbeda!).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan efisiensi sifat ekuivalensi Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membangun enam pasang rumus terpisah dari awal padahal cukup merujuk ke ruang pusat $S^1$.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan perbandingan homeomorfisma vs homotopi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan sintesis akhir mengapa keempat ruang ini adalah contoh emas perbedaan $\cong$ dan $\simeq$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis laporan analitis satu halaman yang membandingkan: kekompakan, jumlah komponen batas, orientabilitas, dimensi, tipe homotopi, dan $\pi_1$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengkontraskan kolom yang <em>berbeda</em> (kompak, batas, orientabilitas) dengan kolom yang <em>identik</em> (tipe homotopi $S^1$, $\pi_1=\mathbb{Z}$, $\chi=0$). Studi kasus anulus, pita Möbius, dan cincin $S^1\times I$ merujuk pada [S1] Ch. 0 hlm. 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari keempat ruang terdapat 3 kelas homeomorfisma ($\{A\}, \{M\}, \{A^\circ, P\}$) dan 1 kelas homotopi ($S^1$), namun semuanya jatuh pada <em>satu</em> kelas homotopi $S^1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Sajikan tabel ringkas 4 ruang terhadap 6 atribut; 2) Buktikan tidak ada pasangan yang homeomorfik ($A$ vs $M$: 2 vs 1 batas; $A$ vs $A^\circ$: kompak vs tak kompak; $A^\circ$ dan $P$ homeomorfik melalui pemetaan radial $r\mapsto\tan(\frac{\pi}{2}(r-1))$, sehingga hanya ada tiga kelas homeomorfisma); 3) Simpulkan kekuatan invarian homotopi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh temuan jujur laporan: <strong>$A^\circ$ dan $\mathbb{R}^2\setminus\{0\}$ sebenarnya homeomorfik</strong> (lewat fungsi jari-jari $r\mapsto\tan(\frac{\pi}{2}(r-1))$!), sehingga dari 4 ruang terdapat tepat 3 kelas homeomorfisma ($\{A\}, \{M\}, \{A^\circ, P\}$) dan tepat 1 kelas homotopi ($S^1$)!; latihan: tuliskan rumus homeomorfisma eksplisit $A^\circ\xrightarrow{\cong}\mathbb{R}^2\setminus\{0\}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi tajam ini memvalidasi pentingnya verifikasi ulang atas asumsi intuitif!</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pelajaran Buku 23 dan Buku 24 dalam satu klimaks yang memuaskan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira anulus terbuka $A^\circ$ dan bidang tertusuk $P$ tidak homeomorfik hanya karena salah satunya terbatas.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat batas kajian dan penghubung ke Buku 25</h3></summary>
  <p><strong>Catatan:</strong> Menutup Blueprint Buku 24 dan menyiapkan transisi ke Grup Pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum prasyarat yang telah tuntas dan menentukan langkah berikutnya dalam Kelompok 06.</p>
  <h4>Poin bahasan</h4>
  <p>Meninjau bahwa untuk membedakan $S^1$ dari $T^2$, kita kini membutuhkan alat aljabar $\pi_1$ di Buku 25. Studi kasus anulus, pita Möbius, dan cincin $S^1\times I$ merujuk pada [S1] Ch. 0 hlm. 2–3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Blueprint Buku 24 menuntaskan fondasi geometris homotopi; perhitungan grup aljabar dimulai pada Buku 25.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rekapitulasi kompetensi inti (homotopi, <em>rel $A$</em>, tipe homotopi, retraksi, deformasi-retraksi, kontraktif, HEP); 2) Tandai pertanyaan yang belum terjawab (bukti $\pi_1(S^1)=\mathbb{Z}$ dan ketiadaan retraksi $D^2\to S^1$); 3) Melangkah ke Buku 25 (<em>Grup Pokok dan Loop</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh jembatan ke Buku 25: kini ketika Anda membaca "$\pi_1(A)\cong\pi_1(S^1)$ karena $A$ ter-deformasi-retraksi ke $S^1$", seluruh landasan geometrisnya telah tersedia utuh di buku ini; latihan: tulis 2 perbedaan antara <em>homotopi bebas</em> dan <em>path-homotopy</em> tanpa melihat catatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasuki konstruksi ruang berkover ($\mathbb{R}\to S^1$) yang merupakan materi Buku 26–27.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Blueprint Buku 24 dan pembuka langsung menuju Buku 25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti ketiadaan retraksi $D^2\to S^1$ telah tuntas di Buku 24 (ia baru dibuktikan tuntas melalui $\pi_1(S^1)=\mathbb{Z}$ di Buku 25!).</p>
  </details>

</details>
