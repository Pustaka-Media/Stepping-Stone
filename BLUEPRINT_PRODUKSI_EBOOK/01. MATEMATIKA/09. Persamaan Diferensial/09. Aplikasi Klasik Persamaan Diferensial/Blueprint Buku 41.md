<h1>Gerak Partikel dengan Hambatan: Lontaran dan Orbit Elementer</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA / 09. Persamaan Diferensial / 09. Aplikasi Klasik Persamaan Diferensial / Buku 41</p>

<h2>Daftar Bab Buku 41</h2>

<p><strong>Batas Cakupan:</strong> Buku 41 membahas penerapan persamaan diferensial biasa pada mekanika partikel: gaya hambat linier (Stokes) dan kuadratik, kecepatan terminal, gerak jatuh bebas dan vertikal ke atas, lontaran 2D berhambatan, gerak roket sederhana (Tsiolkovsky), serta pengantar orbit elementer Kepler dan kecepatan lepas. Sirkuit RLC dibahas pada Buku 39 dan model termal/kimia pada Buku 40.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Taylor, J. R. (2005). <em>Classical Mechanics</em>. University Science Books (Ch. 2, Projectiles and Charged Particles; Ch. 8, Two-Body Central-Force Problems).</li>
  <li><strong>[S2]</strong> Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2021). <em>Elementary Differential Equations and Boundary Value Problems</em> (12th ed.). Wiley (Ch. 2.3, Modeling with First-Order Equations).</li>
  <li><strong>[S3]</strong> Thornton, S. T., &amp; Marion, J. B. (2004). <em>Classical Dynamics of Particles and Systems</em> (5th ed.). Brooks/Cole.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan Gerak dengan Hambatan</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan hukum Newton II dengan gaya gesek fluida ke dalam PD orde satu.</p>

  <details>
  <summary><h3>A. Gaya melawan arah gerak</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Tanda gaya hambat selalu berlawanan dengan vektor kecepatan $\mathbf{v}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan gerak $m\,d\mathbf{v}/dt = m\mathbf{g} + \mathbf{F}_{\text{drag}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda gaya hambat selalu berlawanan dengan vektor kecepatan $\mathbf{v}$. Menulis persamaan gerak $m\,d\mathbf{v}/dt = m\mathbf{g} + \mathbf{F}_{\text{drag}}$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada gerak jatuh ke bawah (sumbu $+y$ ke bawah), berat $+mg$ sedangkan hambatan bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$m\frac{d\mathbf{v}}{dt} = m\mathbf{g} - f(v)\hat{\mathbf{v}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat benda jatuh ke bawah pada $m=1$ kg ($mg=9,81$ N) dengan gaya hambat $4,0$ N ke atas, percepatan bersihnya $a = 9,81 - 4,0 = 5,81\text{ m/s}^2$. Latihan: Berapa percepatan saat benda <em>bergerak naik</em> dengan hambatan $4,0$ N?</p>
  <h4>Batas Cakupan</h4>
  <p>Model partikel titik tanpa efek putaran (Magnus).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung Bab 2–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis tanda hambatan tetap sama baik saat naik maupun turun.</p>
  </details>

  <details>
  <summary><h3>B. Hambatan linier vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Kapan memakai $-b\mathbf{v}$ (Stokes) vs $-cv\mathbf{v}$ (turbulen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan rezim kecepatan rendah/benda kecil dari kecepatan tinggi/benda besar.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan memakai $-b\mathbf{v}$ (Stokes) vs $-cv\mathbf{v}$ (turbulen). Membedakan rezim kecepatan rendah/benda kecil dari kecepatan tinggi/benda besar. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya hambat fluida umumnya berupa gabungan $f(v) = bv + cv^2$, di mana satu suku mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{lin}} = -b\mathbf{v}, \qquad F_{\text{quad}} = -c |\mathbf{v}|\mathbf{v}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bola debu halus di udara lambat tunduk pada suku linier; bola sepak atau penerjun payung didominasi suku kuadratik. Latihan: Tentukan rasio $F_{\text{quad}}/F_{\text{lin}}$ bila $v$ digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Dipakai sebagai penentu metode penyelesaian (analitik linier vs hiperbolik).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan langsung [S1] Ch. 2.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus linier pada peluru atau mobil melaju cepat.</p>
  </details>

  <details>
  <summary><h3>C. Bilangan Reynolds sebagai penentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Parameter tak berdimensi $Re = \rho v D / \mu$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami ambang $Re \ll 1$ (laminer/linier) vs $Re \gg 1$ (turbulen/kuadratik).</p>
  <h4>Poin bahasan</h4>
  <p>Parameter tak berdimensi $Re = \rho v D / \mu$. Memahami ambang $Re \ll 1$ (laminer/linier) vs $Re \gg 1$ (turbulen/kuadratik). Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds membandingkan gaya inersia fluida terhadap gaya viskosnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re = \frac{\rho v D}{\mu}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tetesan kabut ($D=10\,\mu$m, $v=3$ mm/s) memiliki $Re \ll 1$ (linier murni), sedangkan bola tenis ($D=6,7$ cm, $v=20$ m/s) memiliki $Re \sim 10^5$ (kuadratik). Latihan: Sebutkan dua parameter yang menaikkan $Re$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria pemilihan model fisis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan PD ke mekanika fluida.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal ukuran benda saja tanpa memeriksa kecepatan $v$.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan ruang lingkup dari Buku 39 & 40</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Ciri khas percepatan yang bergantung kecepatan $a = a(v)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa PD orde dua $y''=g-f(y')/m$ dapat diturunkan ke orde satu dalam $v$.</p>
  <h4>Poin bahasan</h4>
  <p>Ciri khas percepatan yang bergantung kecepatan $a = a(v)$. Memahami mengapa PD orde dua $y''=g-f(y')/m$ dapat diturunkan ke orde satu dalam $v$. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi $v = dy/dt$ mengubah PD posisi orde dua menjadi PD kecepatan orde satu yang mudah dipisahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y'' = g - \frac{f(y')}{m} \xrightarrow{v = y'} v' = g - \frac{f(v)}{m}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cukup selesaikan $v(t)$ lebih dulu lalu integralkan sekali untuk memperoleh posisi $y(t)$. Latihan: Apakah trik reduksi orde ini tetap sah bila gaya bergantung posisi $y$?</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada gaya hambat yang hanya bergantung pada kecepatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik reduksi orde ke kinematika.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengintegralkan kembali untuk mencari posisi $y(t)$.</p>
  </details>

  <details>
  <summary><h3>E. Satuan dan analisis dimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Memverifikasi $[b] = \text{kg/s}$ dan $[c] = \text{kg/m}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan konsistensi dimensi di seluruh suku PD gerak.</p>
  <h4>Poin bahasan</h4>
  <p>Memverifikasi $[b] = \text{kg/s}$ dan $[c] = \text{kg/m}$. Memastikan konsistensi dimensi di seluruh suku PD gerak. Rujukan bab: [S1] Ch. 2.1, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis dimensi memastikan koefisien $b$ dan $c$ tidak tertukar satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$[b] = \frac{\text{N}}{\text{m/s}} = \text{kg/s}, \qquad [c] = \frac{\text{N}}{\text{m}^2/\text{s}^2} = \text{kg/m}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $m=1$ kg, $b=0,5$ kg/s menghasilkan konstanta waktu $\tau = m/b = 2,0$ s. Latihan: Tentukan dimensi rasio $m/c$.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib dicek sebelum memasukkan angka ke rumus.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari galat konversi gram/kg atau cm/m.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $b$ dan $c$ memiliki satuan yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Jatuh Vertikal dengan Hambatan Linier</h2></summary>
<p><strong>Catatan:</strong> Solusi analitik lengkap $v(t)$ dan $y(t)$ untuk $m v' = mg - bv$.</p>

  <details>
  <summary><h3>A. Kecepatan terminal $v_t = mg/b$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Kondisi kesetimbangan saat percepatan $dv/dt = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan maksimum jatuh $v_t$ tanpa menyelesaikan PD penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi kesetimbangan saat percepatan $dv/dt = 0$. Menghitung kecepatan maksimum jatuh $v_t$ tanpa menyelesaikan PD penuh. Rujukan bab: [S1] Ch. 2.2, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan terminal tercapai saat gaya hambat tepat mengimbangi berat benda ($bv_t = mg$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_t = \frac{mg}{b}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m=1$ kg, $g=9,81\text{ m/s}^2$, $b=0,5$ kg/s: diperoleh $v_t = 19,62$ m/s. Latihan: Hitung $v_t$ bila massa digandakan menjadi 2 kg.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku asimtotik saat $t \to \infty$.</p>
  <h4>Keterkaitan</h4>
  <p>Titik tetap stabil persamaan kecepatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan terminal bergantung pada ketinggian jatuh.</p>
  </details>

  <details>
  <summary><h3>B. Solusi kecepatan $v(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Bentuk eksponensial identik dengan pengisian kapasitor RC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $v(t) = v_t(1 - e^{-t/\tau})$ dengan $\tau = m/b$.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk eksponensial identik dengan pengisian kapasitor RC. Menurunkan $v(t) = v_t(1 - e^{-t/\tau})$ dengan $\tau = m/b$. Rujukan bab: [S1] Ch. 2.2, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari keadaan diam, kecepatan naik cepat dengan kemiringan awal $g$ lalu melandai ke $v_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v(t) = v_t \left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{m}{b}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=\tau=2,0$ s, kecepatan mencapai $v(2) = 12,40$ m/s (63,2% dari $v_t$). Latihan: Hitung $v(4)$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus syarat awal $v(0)=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Analogi persis dengan Buku 39 Bab 2 dan Buku 40 Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $v(t)=gt$ tetap akurat jauh setelah $t \gt \tau$.</p>
  </details>

  <details>
  <summary><h3>C. Posisi jatuh $y(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Integrasi langsung $v(t)$ terhadap waktu dari $0$ ke $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak jatuh dengan rumus $y(t) = v_t t - v_t \tau(1 - e^{-t/\tau})$.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi langsung $v(t)$ terhadap waktu dari $0$ ke $t$. Menghitung jarak jatuh dengan rumus $y(t) = v_t t - v_t \tau(1 - e^{-t/\tau})$. Rujukan bab: [S1] Ch. 2.2, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $t \gg \tau$, posisi mendekati garis lurus $y(t) \approx v_t(t - \tau)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y(t) = v_t t - v_t \tau\left(1 - e^{-t/\tau}\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=2$ s, jarak jatuh berhambatan linier adalah $y(2) = 14,44$ m (bandingkan jatuh bebas vakum: $0,5(9,81)(4) = 19,62$ m). Latihan: Hitung jarak jatuh di $t=10$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi arah sumbu $+y$ ke bawah dan $y(0)=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengonfirmasi hambatan memperlambat jatuh secara nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $y = v_t t$ sejak $t=0$.</p>
  </details>

  <details>
  <summary><h3>D. Limit $b \to 0$ (kembali ke vakum)</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Ekspansi Taylor $e^{-u} \approx 1 - u + u^2/2$ untuk uji konsistensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan rumus berhambatan menyusut tepat ke $v=gt$ dan $y=\frac{1}{2}gt^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Ekspansi Taylor $e^{-u} \approx 1 - u + u^2/2$ untuk uji konsistensi. Membuktikan rumus berhambatan menyusut tepat ke $v=gt$ dan $y=\frac{1}{2}gt^2$. Rujukan bab: [S1] Ch. 2.2, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji limit parameter nol adalah verifikasi kebenaran fisik paling kuat pada setiap rumus mekanika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v(t) \xrightarrow{b \to 0} gt, \qquad y(t) \xrightarrow{b \to 0} \frac{1}{2} g t^2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $u=t/\tau=bt/m \ll 1$: $v_t(1-(1-u)) = (mg/b)(bt/m) = gt$ persis! Latihan: Lakukan uji serupa pada $y(t)$ memakai suku orde dua Taylor.</p>
  <h4>Batas Cakupan</h4>
  <p>Jaring pengaman aljabar wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan ulang pada gerak lontaran Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memakai suku linear Taylor saat memeriksa $y(t)$.</p>
  </details>

  <details>
  <summary><h3>E. Waktu mencapai 95% kecepatan terminal</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membalik rumus eksponensial untuk $t_{95\%} = \tau\ln 20$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{95\%} \approx 3\tau$ dan membandingkan dengan $5\tau$ (99,3%).</p>
  <h4>Poin bahasan</h4>
  <p>Membalik rumus eksponensial untuk $t_{95\%} = \tau\ln 20$. Menghitung $t_{95\%} \approx 3\tau$ dan membandingkan dengan $5\tau$ (99,3%). Rujukan bab: [S1] Ch. 2.2, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah tiga konstanta waktu, benda praktis sudah jatuh pada kecepatan hampir konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$t_{95\%} = \tau \ln 20 \approx 3,00\,\tau$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\tau=2,0$ s, 95% $v_t$ tercapai pada $t \approx 5,99$ s ($v \approx 18,64$ m/s). Latihan: Hitung waktu mencapai 99% $v_t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berguna menilai kapan jatuh berubah menjadi gerak beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait aturan $5\tau$ Buku 39.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $v_t$ tercapai tepat pada waktu berhingga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Jatuh Vertikal dengan Hambatan Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Solusi fungsi hiperbolik ($\tanh$ dan $\ln\cosh$) untuk $m v' = mg - cv^2$.</p>

  <details>
  <summary><h3>A. Kecepatan terminal kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Akar kuadrat $v_t = \sqrt{mg/c}$ dari $cv_t^2 = mg$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ketergantungan massa ($\propto \sqrt{m}$ vs $\propto m$).</p>
  <h4>Poin bahasan</h4>
  <p>Akar kuadrat $v_t = \sqrt{mg/c}$ dari $cv_t^2 = mg$. Membedakan ketergantungan massa ($\propto \sqrt{m}$ vs $\propto m$). Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena hambatan kuadratik, menggandakan massa hanya menaikkan $v_t$ sebesar $\sqrt{2} \approx 1,41\times$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_t = \sqrt{\frac{mg}{c}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $m=1$ kg, $c=0,025$ kg/m: $v_t = \sqrt{9,81/0,025} \approx 19,81$ m/s. Latihan: Hitung $v_t$ bila $c$ naik menjadi $0,10$ kg/m (parasut).</p>
  <h4>Batas Cakupan</h4>
  <p>Lebih realistis untuk gerak di udara pada kecepatan sehari-hari.</p>
  <h4>Keterkaitan</h4>
  <p>Diperbandingkan terhadap linier di Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $v_t$ kuadratik juga berbanding lurus dengan $m$.</p>
  </details>

  <details>
  <summary><h3>B. Solusi kecepatan $v(t) = v_t\tanh(gt/v_t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Integrasi dengan pecahan parsial atau substitusi $\operatorname{artanh}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v(t)$ dari diam menggunakan fungsi tangen hiperbolik.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi dengan pecahan parsial atau substitusi $\operatorname{artanh}$. Menghitung $v(t)$ dari diam menggunakan fungsi tangen hiperbolik. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat $\tanh(u) \to 1$ lebih cepat daripada $1-e^{-u}$, sehingga benda cepat mencapai $v_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v(t) = v_t \tanh\left(\frac{gt}{v_t}\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\tau_q = v_t/g \approx 2,02$ s, pada $t=2$ s diperoleh $v(2) = 15,01$ m/s (sudah 75,8% dari $v_t$!). Latihan: Bandingkan persen pencapaian ini terhadap model linier (63,2%).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk benda jatuh ke bawah ($v \ge 0$) dari diam.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil standar [S1] Ch. 2.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\tanh$ saat benda masih bergerak <em>naik</em>.</p>
  </details>

  <details>
  <summary><h3>C. Posisi jatuh $y(t) = \frac{v_t^2}{g}\ln\cosh(gt/v_t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Integrasi $\int \tanh(u)\,du = \ln\cosh(u)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak jatuh kuadratik untuk $t$ tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi $\int \tanh(u)\,du = \ln\cosh(u)$. Menghitung jarak jatuh kuadratik untuk $t$ tertentu. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $u$ besar, $\ln\cosh(u) \approx u - \ln 2$ sehingga $y(t) \approx v_t t - (v_t^2/g)\ln 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y(t) = \frac{v_t^2}{g} \ln\left[\cosh\left(\frac{gt}{v_t}\right)\right]$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=2$ s, diperoleh $y(2) = 17,06$ m (lebih jauh daripada linier 14,44 m karena drag kuadratik kecil saat $v$ masih rendah). Latihan: Hitung asimtot $y(10)$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan memakai fungsi <code>cosh</code> yang tidak overflow pada $t$ besar.</p>
  <h4>Keterkaitan</h4>
  <p>Gunakan aproksimasi $u - \ln 2$ bila $u \gt 20$.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan $v_t$ di depan $\ln\cosh$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan linier vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menjajarkan kedua model dengan kecepatan terminal hampir sama ($pprox 20$ m/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis mengapa drag kuadratik lebih lemah di awal namun mengunci kecepatan lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Menjajarkan kedua model dengan kecepatan terminal hampir sama ($pprox 20$ m/s). Menganalisis mengapa drag kuadratik lebih lemah di awal namun mengunci kecepatan lebih cepat. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $v \lt v_t$, berlaku $(v/v_t)^2 \lt (v/v_t)$ sehingga gaya hambat kuadratik awalnya lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{v}{v_t} \lt 1 \implies \left(\frac{v}{v_t}\right)^2 \lt \frac{v}{v_t}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=2$ s: $v_{\text{quad}}=15,01$ m/s vs $v_{\text{lin}}=12,40$ m/s, dan $y_{\text{quad}}=17,06$ m vs $y_{\text{lin}}=14,44$ m. Latihan: Jelaskan perbedaan ini secara fisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan adil dengan $v_t$ serupa.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu memilih model tepat untuk eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira drag kuadratik selalu memperlambat lebih kuat di seluruh waktu.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan kecepatan vs jarak $v(y)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Memakai aturan rantai $v\,dv/dy = g - cv^2/m$ tanpa mencari $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan jatuh setelah menempuh jarak $y$ langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Memakai aturan rantai $v\,dv/dy = g - cv^2/m$ tanpa mencari $t$. Menghitung kecepatan jatuh setelah menempuh jarak $y$ langsung. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Trik $v\,dv/dy$ langsung memisahkan variabel $v$ dan $y$ menjadi logaritma sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v(y) = v_t \sqrt{1 - e^{-2gy / v_t^2}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $y=20$ m dan $v_t=19,81$ m/s: $2gy/v_t^2 = 1,00$, sehingga $v = 19,81\sqrt{1-e^{-1}} \approx 15,75$ m/s. Latihan: Cek limit saat $y \to \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari perhitungan waktu jika hanya kecepatan tumbukan yang dicari.</p>
  <h4>Keterkaitan</h4>
  <p>Tersedia sangat bersih pada drag kuadratik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $v(y) = \sqrt{2gy}$ masih berlaku saat ada hambatan udara.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gerak Vertikal ke Atas (Naik–Turun)</h2></summary>
<p><strong>Catatan:</strong> Asimetri waktu naik vs waktu turun akibat pembalikan arah gaya hambat.</p>

  <details>
  <summary><h3>A. PD fase naik (gaya searah ke bawah)</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Berat dan hambatan sama-sama memperlambat benda: $mv' = -mg - cv^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan fase naik dari fase turun saat $v=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Berat dan hambatan sama-sama memperlambat benda: $mv' = -mg - cv^2$. Memisahkan fase naik dari fase turun saat $v=0$. Rujukan bab: [S1] Ch. 2.4, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena dua gaya searah ke bawah, perlambatan fase naik selalu lebih besar dari $g$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$m\frac{dv}{dt} = -mg - c v^2 \quad (v \gt 0)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila dilempar naik pada $v_0=v_t=19,81$ m/s, perlambatan awal tepat $2g = 19,62\text{ m/s}^2$! Latihan: Mengapa solusi kuadratik fase naik menggunakan fungsi $\tan$ bukan $\tanh$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tanda hambatan wajib dibalik saat melewati puncak $v=0$.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan melanjutkan persamaan naik ke fase turun.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu persamaan tunggal untuk naik dan turun.</p>
  </details>

  <details>
  <summary><h3>B. Waktu mencapai puncak dan tinggi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Solusi $\arctan$ untuk waktu naik dan $\ln$ untuk tinggi puncak kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{\text{naik}}$ dan $H_{\max}$ dari kecepatan lempar $v_0$.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi $\arctan$ untuk waktu naik dan $\ln$ untuk tinggi puncak kuadratik. Menghitung $t_{\text{naik}}$ dan $H_{\max}$ dari kecepatan lempar $v_0$. Rujukan bab: [S1] Ch. 2.4, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hambatan udara memangkas tinggi puncak jauh di bawah nilai vakum $v_0^2/(2g)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$t_{\text{naik}} = \frac{v_t}{g}\arctan\left(\frac{v_0}{v_t}\right), \quad H_{\max} = \frac{v_t^2}{2g}\ln\left(1 + \frac{v_0^2}{v_t^2}\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v_0=v_t=19,81$ m/s: $t_{\text{naik}} = (\pi/4)(2,019) \approx 1,59$ s dan $H_{\max} = 20\ln 2 \approx 13,86$ m (vakum: 2,02 s dan 20,0 m!). Latihan: Hitung $t_{\text{naik}}$ bila $v_0=2v_t$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus hambatan kuadratik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan efek dramatis drag pada lemparan kuat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus tinggi vakum tanpa koreksi drag.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa waktu turun lebih lama dari waktu naik</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Bukti fisis dan matematis asimetri lintasan vertikal berhambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa energi hilang terus selama naik dan turun sehingga kecepatan rata-rata turun lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti fisis dan matematis asimetri lintasan vertikal berhambatan. Menunjukkan bahwa energi hilang terus selama naik dan turun sehingga kecepatan rata-rata turun lebih kecil. Rujukan bab: [S1] Ch. 2.4, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekekalan energi tidak berlaku; laju saat kembali ke titik asal $v_{\text{akhir}} \lt v_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$t_{\text{turun}} \gt t_{\text{naik}}, \qquad v_{\text{kembali}} \lt v_0$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh 4.B ($H_{\max}=13,86$ m), waktu turun memenuhi $\ln\cosh(gt/v_t)=\ln 2$, memberi $t_{\text{turun}} \approx 2,19$ s — jelas lebih lama dari $t_{\text{naik}}=1,59$ s! Latihan: Hitung selisih $t_{\text{turun}} - t_{\text{naik}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada drag linier maupun kuadratik.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil intuitif paling menarik di mekanika dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $t_{\text{total}} = 2 t_{\text{naik}}$ seperti pada kasus vakum.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan saat kembali ke tanah</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menghitung $v_{\text{kembali}} = v_0 v_t / \sqrt{v_0^2 + v_t^2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa $v_{\text{kembali}}$ selalu lebih kecil daripada baik $v_0$ maupun $v_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung $v_{\text{kembali}} = v_0 v_t / \sqrt{v_0^2 + v_t^2}$. Menunjukkan bahwa $v_{\text{kembali}}$ selalu lebih kecil daripada baik $v_0$ maupun $v_t$. Rujukan bab: [S1] Ch. 2.4, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus harmonik indah ini merangkum hubungan langsung antara energi awal dan hambatan udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_{\text{kembali}} = \frac{v_0 v_t}{\sqrt{v_0^2 + v_t^2}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v_0=v_t=19,81$ m/s, $v_{\text{kembali}} = v_t/\sqrt{2} \approx 14,01$ m/s (separuh energi kinetik awal hilang ke panas udara!). Latihan: Cek limit bila $v_0 \to \infty$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk hambatan kuadratik murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menarik untuk studi keselamatan peluru jatuh vertikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka kecepatan jatuh kembali sama dengan kecepatan tembak.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan naik vs turun</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membandingkan tanda gaya, rumus $v(t)$, dan durasi kedua fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu tabel rujukan cepat untuk mencegah kesalahan tanda.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan tanda gaya, rumus $v(t)$, dan durasi kedua fase. Tabel rujukan cepat untuk mencegah kesalahan tanda. Rujukan bab: [S1] Ch. 2.4, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kali salah tanda di puncak langsung merusak seluruh perhitungan fase turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Naik: } -mg - cv^2 \quad \text{vs} \quad \text{Turun: } +mg - cv^2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan $t_{\text{turun}} \gt t_{\text{naik}}$ dan $v_{\text{kembali}} \lt v_0$ selalu digunakan sebagai cek kewajaran hasil. Latihan: Ulangi verifikasi untuk kasus linier.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup gerak 1D vertikal sebelum masuk ke gerak 2D lontaran.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pembalikan kondisi awal $v=0$ saat pindah fase.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Gerak Horizontal dan Lontaran Linier</h2></summary>
<p><strong>Catatan:</strong> Persamaan kopel 2D yang terpisah sempurna pada hambatan linier.</p>

  <details>
  <summary><h3>A. Pemisahan komponen $x$ dan $y$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Pada drag linier, $x'' = -(b/m)x'$ dan $y'' = -g - (b/m)y'$ independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan gerak horizontal dan vertikal secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Pada drag linier, $x'' = -(b/m)x'$ dan $y'' = -g - (b/m)y'$ independen. Menyelesaikan gerak horizontal dan vertikal secara terpisah. Rujukan bab: [S1] Ch. 2.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemudahan analitik drag linier adalah tidak adanya perkalian silang antara $v_x$ dan $v_y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$x(t) = v_{x0}\tau\left(1 - e^{-t/\tau}\right), \quad y(t) = (v_{y0} + v_t)\tau\left(1 - e^{-t/\tau}\right) - v_t t$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v_0=20$ m/s di $45^\circ$ ($v_{x0}=14,14$ m/s) dan $\tau=2$ s, asimtot jarak horizontal maksimum adalah $x_{\max} = 28,28$ m! Latihan: Bandingkan terhadap jangkauan vakum 40,77 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Sumbu $+y$ mengarah ke atas pada pembahasan lontaran.</p>
  <h4>Keterkaitan</h4>
  <p>Tidak berlaku lagi pada drag kuadratik (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gerak horizontal tetap $x=v_{x0}t$ saat ada hambatan.</p>
  </details>

  <details>
  <summary><h3>B. Asimtot vertikal (dinding tak terlihat)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Bukti mengapa lintasan jatuh jauh lebih curam daripada sudut tembak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan $x(t) \to v_{x0}\tau$ saat $t \to \infty$.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti mengapa lintasan jatuh jauh lebih curam daripada sudut tembak. Menunjukkan $x(t) \to v_{x0}\tau$ saat $t \to \infty$. Rujukan bab: [S1] Ch. 2.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari parabola vakum simetris, lontaran berhambatan cepat kehilangan laju horizontal dan akhirnya jatuh hampir vertikal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\lim_{t \to \infty} x(t) = v_{x0}\tau$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Setelah $t=3\tau=6$ s, 95% jarak maksimum horizontal sudah terlampaui sementara benda terus turun lurus ke bawah. Latihan: Gambarkan sketsa asimetri kurva lontaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Ciri visual khas lintasan bola atau shuttlecock.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar optimasi sudut tembak Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar lintasan berhambatan tetap berupa parabola simetris.</p>
  </details>

  <details>
  <summary><h3>C. Waktu tempuh dan jangkauan mendatar</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menentukan akar $y(T)=0$ lalu substitusi ke $R=x(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi jangkauan horizontal secara numerik/pendekatan.</p>
  <h4>Poin bahasan</h4>
  <p>Menentukan akar $y(T)=0$ lalu substitusi ke $R=x(T)$. Mengestimasi jangkauan horizontal secara numerik/pendekatan. Rujukan bab: [S1] Ch. 2.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena memuat campuran $t$ dan $e^{-t/\tau}$, waktu tempuh $T$ diselesaikan dengan metode Newton atau biseksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R = x(T), \qquad y(T) = 0$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai pembanding cepat pada vakum $T_0=2,88$ s, substitusi $x(T_0)$ memberi $R_{\text{est}}=21,59$ m (vs vakum 40,77 m). Latihan: Apakah $T$ aktual lebih kecil atau lebih besar dari $T_0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi eksak $T$ memerlukan fungsi Lambert-$W$ atau numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Dihitung presisi di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $T_{\text{vakum}}$ tanpa sadar ia mengestimasi lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Sudut tembak optimal di bawah $45^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengapa sudut jangkauan maksimum selalu kurang dari $45^\circ$ saat ada drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami trade-off antara waktu terbang dan sisa kecepatan horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa sudut jangkauan maksimum selalu kurang dari $45^\circ$ saat ada drag. Memahami trade-off antara waktu terbang dan sisa kecepatan horizontal. Rujukan bab: [S1] Ch. 2.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menembak sedikit lebih landai ($\lt 45^\circ$) memperbesar $v_{x0}$ awal dan memangkas waktu hilang akibat drag.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\theta_{\text{opt}} \lt 45^\circ \quad (\text{saat drag } \gt 0)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk lemparan baseball dan bola golf, sudut optimal riil berkisar antara $30^\circ$–$38^\circ$ (golf bahkan lebih rendah akibat gaya angkat Magnus). Latihan: Apa yang terjadi pada $\theta_{\text{opt}}$ saat $b \to 0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil klasik balistika [S1] Ch. 2.2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan teori SMA dengan lapangan olahraga.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa $\theta=45^\circ$ sebagai sudut paling jauh di udara nyata.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan parabola vs drag linier</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Perbandingan simetri, jangkauan, sudut optimal, dan kecepatan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu tabel cepat pemetaan vakum vs hambatan linier.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan simetri, jangkauan, sudut optimal, dan kecepatan akhir. Tabel cepat pemetaan vakum vs hambatan linier. Rujukan bab: [S1] Ch. 2.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat ciri utama berubah serentak begitu hambatan udara dinyalakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_{\text{drag}} \lt R_{\text{vakum}}, \quad \theta_{\text{opt}} \lt 45^\circ$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jangkauan vakum $v_0=20$ m/s adalah 40,77 m ($\theta=45^\circ$), sedangkan dengan drag linier $\tau=2$ s anjlok drastis ke sekitar 21 m. Latihan: Sebutkan 2 olahraga di mana drag sangat dominan.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup model lontaran analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke lontaran kuadratik 2D Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus jangkauan $v_0^2\sin 2\theta/g$ saat ada angin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Gerak Lontaran 2D dengan Hambatan Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Sistem PD non-linier terkopel melalui kelajuan $v = \sqrt{v_x^2 + v_y^2}$.</p>

  <details>
  <summary><h3>A. Persamaan kopel melalui kelajuan $v$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menulis $v_x' = -(c/m)v v_x$ dan $v_y' = -g - (c/m)v v_y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa kedua komponen tidak lagi bisa dipisahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Menulis $v_x' = -(c/m)v v_x$ dan $v_y' = -g - (c/m)v v_y$. Mengenali mengapa kedua komponen tidak lagi bisa dipisahkan. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kehadiran akar $\sqrt{v_x^2 + v_y^2}$ mengkopel komponen $x$ dan $y$ secara tak linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{dv_x}{dt} = -\frac{c}{m}\sqrt{v_x^2 + v_y^2}\, v_x, \quad \frac{dv_y}{dt} = -g - \frac{c}{m}\sqrt{v_x^2 + v_y^2}\, v_y$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $v_x=14$ dan $v_y=14$ m/s, kelajuan total $v=19,8$ m/s; mengabaikan $v_y$ dalam koefisien drag akan mengecilkan hambatan horizontal sebesar $29\%$! Latihan: Hitung komponen $F_x$ saat $c=0,025$ kg/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Wajib diselesaikan secara numerik (Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kebutuhan komputasi balistika.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan $v_x' = -(c/m)v_x^2$ secara salah.</p>
  </details>

  <details>
  <summary><h3>B. Gerak horizontal murni ($g=0$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Solusi tertutup $v_x(t) = v_0 / (1 + t/\tau_h)$ dan $x(t) = v_0\tau_h\ln(1+t/\tau_h)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa benda melambat sangat lambat tanpa batas jarak asimtotik.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi tertutup $v_x(t) = v_0 / (1 + t/\tau_h)$ dan $x(t) = v_0\tau_h\ln(1+t/\tau_h)$. Menunjukkan bahwa benda melambat sangat lambat tanpa batas jarak asimtotik. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara matematis, $\ln(1+t/\tau_h)$ tumbuh tanpa batas karena drag kuadratik memudar terlalu cepat saat $v$ kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_x(t) = \frac{v_0}{1 + t/\tau_h}, \qquad x(t) = v_0 \tau_h \ln\left(1 + \frac{t}{\tau_h}\right), \quad \tau_h = \frac{m}{c v_0}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $m=1, c=0,025, v_0=20$ m/s, diperoleh $\tau_h = 2,0$ s; di $t=2$ s laju turun separuh (10 m/s) dan jarak tempuh $40\ln 2 \approx 27,73$ m. Latihan: Mengapa di udara nyata benda tetap berhenti?</p>
  <h4>Batas Cakupan</h4>
  <p>Artefak pengabaian suku linear Stokes pada $v$ sangat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan benda nyata akan meluncur selamanya di udara.</p>
  </details>

  <details>
  <summary><h3>C. Dampak angin belakang dan depan</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Mengganti $\mathbf{v}$ dengan kecepatan relatif terhadap udara $\mathbf{v}_{\text{rel}} = \mathbf{v} - \mathbf{w}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengaruh angin terhadap gaya hambat total.</p>
  <h4>Poin bahasan</h4>
  <p>Mengganti $\mathbf{v}$ dengan kecepatan relatif terhadap udara $\mathbf{v}_{\text{rel}} = \mathbf{v} - \mathbf{w}$. Menghitung pengaruh angin terhadap gaya hambat total. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena gaya hambat sebanding kuadrat kecepatan relatif, angin depan kecil sangat memangkas jangkauan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}_{\text{drag}} = -c |\mathbf{v} - \mathbf{w}| (\mathbf{v} - \mathbf{w})$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bola bergerak 20 m/s melawan angin 5 m/s, laju relatif naik ke 25 m/s sehingga gaya hambat melonjak $(25/20)^2 = 1,56\times$ (+56%!). Latihan: Hitung penurunan drag saat angin belakang 5 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Penting pada olahraga luar ruang dan penerbangan.</p>
  <h4>Keterkaitan</h4>
  <p>Mudah dimasukkan ke fungsi RK4 Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan kecepatan angin langsung ke $x(t)$ alih-alih ke $\mathbf{F}_{\text{drag}}$.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan lintasan dengan solver RK4</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengubah PD 2D menjadi sistem orde satu 4 variabel $(x, y, v_x, v_y)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan syarat berhenti (event detection) tepat saat $y=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah PD 2D menjadi sistem orde satu 4 variabel $(x, y, v_x, v_y)$. Menetapkan syarat berhenti (event detection) tepat saat $y=0$. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat variabel keadaan $(x, y, v_x, v_y)$ lengkap menentukan evolusi partikel 2D di setiap saat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{u} = [x, y, v_x, v_y]^T, \qquad \mathbf{u}' = [v_x, v_y, a_x, a_y]^T$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kondisi awal $v_0=20$ m/s sudut $45^\circ$ adalah $[0, 0, 14,14, 14,14]^T$. Integrasikan sampai $y$ memotong nol dari atas. Latihan: Tulis vektor $\mathbf{u}'(0)$ jika $c=0,025$ kg/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Format standar Python <code>scipy.integrate.solve_ivp</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Siap dijalankan untuk simulasi sudut optimal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan simulasi di waktu tetap tanpa mendeteksi $y=0$.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan vakum vs drag pada bola nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menilai seberapa jauh kenyataan melenceng dari rumus SMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan pentingnya menyertakan drag saat $v_0 \gtrsim v_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Menilai seberapa jauh kenyataan melenceng dari rumus SMA. Menyimpulkan pentingnya menyertakan drag saat $v_0 \gtrsim v_t$. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kecepatan tembak jauh melebihi kecepatan terminal benda, rumus parabola tidak lagi akurat sama sekali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{v_0}{v_t} \ll 1 \implies \text{vakum akurat}; \qquad \frac{v_0}{v_t} \gtrsim 1 \implies \text{wajib drag}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila bola bermassa ringan punya $v_t=10$ m/s namun ditembak $v_0=20$ m/s ($v_0/v_t=2$), jangkauannya dapat anjlok lebih dari 50%. Latihan: Tentukan rasio $v_0/v_t$ bagi contoh utama ($v_0=20, v_t=19,81$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan emas penilaian cepat balistika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok hambatan udara.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan parabola untuk peluru meriam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Gerak Massa Berubah dan Roket</h2></summary>
<p><strong>Catatan:</strong> Pengantar persamaan roket Tsiolkovsky dari kekekalan momentum.</p>

  <details>
  <summary><h3>A. Prinsip dorong dan massa berkurang</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Roket kehilangan massa $dm \lt 0$ sambil melontarkan gas kecepatan relatif $v_{\text{ex}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan $m\,dv/dt = -v_{\text{ex}}\,dm/dt - mg$.</p>
  <h4>Poin bahasan</h4>
  <p>Roket kehilangan massa $dm \lt 0$ sambil melontarkan gas kecepatan relatif $v_{\text{ex}}$. Menuliskan persamaan $m\,dv/dt = -v_{\text{ex}}\,dm/dt - mg$. Rujukan bab: [S1] Ch. 3.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya dorong (<em>thrust</em>) sama dengan laju massa gas keluar dikali kecepatan buang relatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$m\frac{dv}{dt} = -v_{\text{ex}} \frac{dm}{dt} - mg$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan laju bakar $10$ kg/s dan $v_{\text{ex}}=2.500$ m/s, gaya dorong yang dihasilkan adalah $25.000$ N (mampu mengangkat beban hingga ~2,5 ton). Latihan: Berapa laju bakar agar gaya dorong 50 kN?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi gas keluar seragam tanpa hambatan udara dulu.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan indah PD orde satu di luar drag.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $F=d(mv)/dt = ma + v\,dm/dt$ dengan tanda salah.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan roket Tsiolkovsky</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Integrasi di ruang bebas gravitasi menghasilkan $\Delta v = v_{\text{ex}}\ln(m_0 / m_f)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio massa awal terhadap akhir untuk target $\Delta v$.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi di ruang bebas gravitasi menghasilkan $\Delta v = v_{\text{ex}}\ln(m_0 / m_f)$. Menghitung rasio massa awal terhadap akhir untuk target $\Delta v$. Rujukan bab: [S1] Ch. 3.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena bergantung logaritmik pada rasio massa, menambah $\Delta v$ menuntut bahan bakar tumbuh eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta v = v_{\text{ex}} \ln\left(\frac{m_0}{m_f}\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencapai $\Delta v = 7.700$ m/s (orbit rendah) dengan $v_{\text{ex}}=3.000$ m/s, rasio massa harus $m_0/m_f = e^{7700/3000} \approx 13,0$ (lebih dari 92% massa adalah bahan bakar!). Latihan: Hitung $\Delta v$ jika $m_0/m_f = e$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dasar seluruh perancangan misi luar angkasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan gerak vertikal ke orbit (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah 2× bahan bakar otomatis menggandakan $\Delta v$.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi gravitasi selama peluncuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menambahkan suku $-g t_{\text{bakar}}$ pada peluncuran vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>gravity loss</em> ketika roket meluncur lamban ke atas.</p>
  <h4>Poin bahasan</h4>
  <p>Menambahkan suku $-g t_{\text{bakar}}$ pada peluncuran vertikal. Menghitung <em>gravity loss</em> ketika roket meluncur lamban ke atas. Rujukan bab: [S1] Ch. 3.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu pembakaran yang terlalu lama memboroskan bahan bakar hanya untuk melawan gravitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v(t) = v_{\text{ex}} \ln\left(\frac{m_0}{m(t)}\right) - gt$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pembakaran selama 100 s ke atas, <em>gravity loss</em> memakan sekitar $981$ m/s dari $\Delta v$ total! Latihan: Mengapa roket sebaiknya punya akselerasi awal di atas $1g$?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi $g$ konstan pada fase awal dekat permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar menuju peluncuran orbit.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $gt$ pada peluncuran vertikal.</p>
  </details>

  <details>
  <summary><h3>D. Keuntungan roket bertingkat (<em>staging</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Membuang tangki kosong agar $m_f$ tiap tahap jauh lebih kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah $\Delta v$ dua tahap dibandingkan satu tahap tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Membuang tangki kosong agar $m_f$ tiap tahap jauh lebih kecil. Menghitung jumlah $\Delta v$ dua tahap dibandingkan satu tahap tunggal. Rujukan bab: [S1] Ch. 3.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membuang massa struktur mati di tengah jalan, total $\Delta v$ meningkat drastis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta v_{\text{tot}} = \Delta v_1 + \Delta v_2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Membagi beban menjadi dua tahap berasio massa 4 masing-masing memberi $\Delta v = 2 v_{\text{ex}}\ln 4 = v_{\text{ex}}\ln 16$, mengalahkan satu tahap yang terbebani tangki mati. Latihan: Mengapa roket modern memakai 2–3 tahap?</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan arsitektur seluruh roket orbital.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bab massa berubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio massa tahap 2 dengan ikut membawa tangki tahap 1.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas daya dorong</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Syarat awal agar roket benar-benar lepas landas ($T \gt m_0 g$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio dorong-berat (<em>thrust-to-weight ratio</em>, TWR).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat awal agar roket benar-benar lepas landas ($T \gt m_0 g$). Menghitung rasio dorong-berat (<em>thrust-to-weight ratio</em>, TWR). Rujukan bab: [S1] Ch. 3.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanpa $TWR \gt 1$, roket hanya membakar bahan bakar di landasan sampai massanya turun di bawah $T/g$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$TWR = \frac{T}{m_0 g} \gt 1$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roket bermassa 100 ton butuh dorong minimal $981$ kN (umumnya $1.200$–$1.500$ kN agar $TWR \approx 1,2$–$1,5$). Latihan: Hitung percepatan awal bila $TWR = 1,4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecekan awal wajib desain peluncuran.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju gaya sentral dan orbit.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan batas $TWR \gt 1$ saat menghitung $\Delta v$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Gaya Sentral dan Kekekalan Momentum Sudut</h2></summary>
<p><strong>Catatan:</strong> Fondasi matematis menuju gerak planet dan orbit satelit.</p>

  <details>
  <summary><h3>A. Gaya gravitasi Newton</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Hukum kuadrat terbalik $\mathbf{F} = -\frac{GMm}{r^2}\hat{\mathbf{r}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan gerak radial dan menjelaskan parameter $\mu = GM$.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum kuadrat terbalik $\mathbf{F} = -\frac{GMm}{r^2}\hat{\mathbf{r}}$. Menulis persamaan gerak radial dan menjelaskan parameter $\mu = GM$. Rujukan bab: [S1] Ch. 8.1–8.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya sentral selalu mengarah ke titik pusat sehingga tidak menimbulkan torsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}(r) = -\frac{GMm}{r^2} \hat{\mathbf{r}}, \qquad \mu = GM$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bumi, $\mu = GM \approx 3,986\times 10^{14}\text{ m}^3/\text{s}^2$. Pada ketinggian 400 km ($r=6.771$ km), percepatan gravitasi masih $8,69\text{ m/s}^2$ (88,6% gravitasi permukaan!). Latihan: Mengapa astronot tampak melayang?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi massa satelit jauh lebih kecil dari massa Bumi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar Bab 9–11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira di ketinggian 400 km gravitasi sudah nol.</p>
  </details>

  <details>
  <summary><h3>B. Kekekalan momentum sudut spesifik $h$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Karena torsi nol, $h = r^2\dot{\theta}$ konstan sepanjang orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kekekalan $h$ dengan Hukum Kepler II (luas sama dalam waktu sama).</p>
  <h4>Poin bahasan</h4>
  <p>Karena torsi nol, $h = r^2\dot{\theta}$ konstan sepanjang orbit. Menghubungkan kekekalan $h$ dengan Hukum Kepler II (luas sama dalam waktu sama). Rujukan bab: [S1] Ch. 8.1–8.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satelit bergerak lebih cepat saat dekat (perigee) dan lebih lambat saat jauh (apogee).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h = r^2 \dot{\theta} = \text{konstan}, \qquad \frac{dA}{dt} = \frac{h}{2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila jarak perigee separuh apogee ($r_p = r_a/2$), kecepatan di perigee tepat dua kali lebih cepat daripada di apogee ($v_p = 2v_a$). Latihan: Hitung $h$ untuk orbit lingkaran 400 km ($v_c = 7.673$ m/s).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjamin seluruh orbit terbatas pada satu bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Reduksi dimensi dari 3D ke 1D radial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan tangensial konstan pada orbit elips.</p>
  </details>

  <details>
  <summary><h3>C. Substitusi Binet $u = 1/r$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Mengubah PD radial non-linier menjadi PD osilator harmonik linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan $d^2u/d\theta^2 + u = GM/h^2$.</p>
  <h4>Poin bahasan</h4>
  <p>Mengubah PD radial non-linier menjadi PD osilator harmonik linier. Menurunkan persamaan $d^2u/d\theta^2 + u = GM/h^2$. Rujukan bab: [S1] Ch. 8.1–8.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi cerdik Binet membuktikan langsung bahwa solusi orbit gravitasi adalah irisan kerucut!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{d^2 u}{d\theta^2} + u = \frac{GM}{h^2}, \qquad u = \frac{1}{r}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Solusi umumnya $u(\theta) = \frac{GM}{h^2}(1 + e\cos\theta)$, yaitu persamaan kutub elips, parabola, atau hiperbola sesuai eksentrisitas $e$! Latihan: Apa bentuk lintasan jika $e=0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Salah satu transformasi PD paling elegan dalam sejarah sains.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembuktian Hukum Kepler I.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti turunan waktu $dt$ menjadi sudut $d\theta$.</p>
  </details>

  <details>
  <summary><h3>D. Energi mekanik spesifik $\varepsilon$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Jumlah energi kinetik dan potensial per satuan massa $\varepsilon = v^2/2 - \mu/r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasi jenis orbit dari tanda energi: $\varepsilon \lt 0$ (elips), $=0$ (parabola), $\gt 0$ (hiperbola).</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah energi kinetik dan potensial per satuan massa $\varepsilon = v^2/2 - \mu/r$. Mengklasifikasi jenis orbit dari tanda energi: $\varepsilon \lt 0$ (elips), $=0$ (parabola), $\gt 0$ (hiperbola). Rujukan bab: [S1] Ch. 8.1–8.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda energi total langsung memastikan apakah benda terikat gravitasi atau lolos selamanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon = \frac{v^2}{2} - \frac{\mu}{r} = -\frac{\mu}{2a}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada orbit lingkaran 400 km ($v=7.673$ m/s), $\varepsilon = -\mu/(2r) \approx -29,43$ MJ/kg (negatif, artinya terikat). Latihan: Berapa energi yang dibutuhkan agar tepat mencapai $\varepsilon = 0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum kekekalan energi berlaku di seluruh orbit tanpa drag atmosfer.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan kecepatan lepas Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada energi potensial gravitasi.</p>
  </details>

  <details>
  <summary><h3>E. Potensial efektif dan penghalang sentrifugal</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Visualisasi $U_{\text{eff}}(r) = -\mu/r + h^2/(2r^2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan jari-jari orbit lingkaran di titik minimum $U_{\text{eff}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Visualisasi $U_{\text{eff}}(r) = -\mu/r + h^2/(2r^2)$. Menemukan jari-jari orbit lingkaran di titik minimum $U_{\text{eff}}$. Rujukan bab: [S1] Ch. 8.1–8.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku $h^2/(2r^2)$ menciptakan 'dinding tolak' yang mencegah planet jatuh lurus ke matahari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$U_{\text{eff}}(r) = -\frac{GM}{r} + \frac{h^2}{2r^2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Minimum terjadi saat $dU_{\text{eff}}/dr = 0 \implies r_0 = h^2/(GM)$, tepat sesuai orbit lingkaran! Latihan: Jelaskan bentuk sumur potensial untuk orbit elips.</p>
  <h4>Batas Cakupan</h4>
  <p>Intuisi kualitatif kuat sebelum simulasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung ke kestabilan orbit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya sentrifugal adalah gaya luar nyata di kerangka inersia.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Orbit Lingkaran dan Hukum Kepler</h2></summary>
<p><strong>Catatan:</strong> Menghitung kelajuan orbit, periode, dan ketinggian orbit geostasioner.</p>

  <details>
  <summary><h3>A. Kelajuan orbit lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menyeimbangkan gaya sentripetal $v^2/r = GM/r^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v_c = \sqrt{GM/r}$ pada berbagai ketinggian.</p>
  <h4>Poin bahasan</h4>
  <p>Menyeimbangkan gaya sentripetal $v^2/r = GM/r^2$. Menghitung $v_c = \sqrt{GM/r}$ pada berbagai ketinggian. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi orbit, semakin <em>lambat</em> kecepatan linier yang dibutuhkan satelit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_c = \sqrt{\frac{GM}{r}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada orbit Bumi rendah ($h=400$ km, $r=6.771$ km), diperoleh $v_c = 7.672,6$ m/s ($\approx 27.621$ km/jam). Latihan: Hitung $v_c$ pada ketinggian 20.200 km (GPS).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi orbit melingkar sempurna tanpa hambatan atmosfer sisa.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jari-jari Bumi $R_E$ saja tanpa menambahkan ketinggian $h$.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Kepler III (Periode Orbit)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Hubungan kuadrat periode sebanding pangkat tiga setengah sumbu panjang: $T^2 = \frac{4\pi^2}{GM}a^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung periode revolusi satelit dalam menit atau jam.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan kuadrat periode sebanding pangkat tiga setengah sumbu panjang: $T^2 = \frac{4\pi^2}{GM}a^3$. Menghitung periode revolusi satelit dalam menit atau jam. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Kepler III memungkinkan penentuan jarak orbit dari pengukuran periode saja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T = 2\pi \sqrt{\frac{a^3}{GM}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk orbit 400 km ($a=6.771$ km), periode revolusinya adalah $T = 92,41$ menit (sekitar 15,6 kali mengitari Bumi tiap hari!). Latihan: Hitung tinggi orbit dengan periode 12 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Sah untuk orbit lingkaran maupun elips.</p>
  <h4>Keterkaitan</h4>
  <p>Konsekuensi langsung persamaan Binet.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan km bersama $GM$ bersatuan $\text{m}^3/\text{s}^2$.</p>
  </details>

  <details>
  <summary><h3>C. Orbit geostasioner (GEO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Satelit berperiode tepat 23 jam 56 menit agar tampak diam di atas khatulistiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jari-jari $r_{\text{GEO}} \approx 42.164$ km (ketinggian $\approx 35.786$ km).</p>
  <h4>Poin bahasan</h4>
  <p>Satelit berperiode tepat 23 jam 56 menit agar tampak diam di atas khatulistiwa. Menghitung jari-jari $r_{\text{GEO}} \approx 42.164$ km (ketinggian $\approx 35.786$ km). Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu periode sideris Bumi membuat satelit berputar serentak dengan rotasi Bumi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$r_{\text{GEO}} = \left(\frac{GM T_{\text{sid}}^2}{4\pi^2}\right)^{1/3}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $T_{\text{sid}}=86.164$ s, diperoleh $r_{\text{GEO}} \approx 42.164$ km atau $h \approx 35.786$ km di atas khatulistiwa (kecepatan $3.075$ m/s). Latihan: Mengapa satelit GEO wajib berada di bidang khatulistiwa?</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung untuk satelit telekomunikasi dan cuaca.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan LEO vs GEO.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai 24 jam penuh (86.400 s) alih-alih hari sideris.</p>
  </details>

  <details>
  <summary><h3>D. Orbit elips dan eksentrisitas $e$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Jarak perigee $r_p = a(1-e)$ dan apogee $r_a = a(1+e)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan eksentrisitas dari titik terdekat dan terjauh orbit.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak perigee $r_p = a(1-e)$ dan apogee $r_a = a(1+e)$. Menentukan eksentrisitas dari titik terdekat dan terjauh orbit. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas mengukur seberapa lonjong orbit ($e=0$ lingkaran, $0 \lt e \lt 1$ elips).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$e = \frac{r_a - r_p}{r_a + r_p}, \qquad a = \frac{r_a + r_p}{2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika perigee 7.000 km dan apogee 14.000 km, maka $a=10.500$ km dan $e = 7/21 = 1/3 \approx 0,333$. Latihan: Hitung rasio kecepatan perigee terhadap apogee.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak selalu diukur dari <em>pusat</em> Bumi, bukan permukaan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar transfer orbit Hohmann Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $e$ memakai ketinggian $h_a, h_p$ tanpa menambah $R_E$.</p>
  </details>

  <details>
  <summary><h3>E. Persamaan vis-viva</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Rumus serbaguna $v = \sqrt{GM(2/r - 1/a)}$ di setiap titik orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kelajuan satelit di perigee maupun apogee tanpa perlu waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus serbaguna $v = \sqrt{GM(2/r - 1/a)}$ di setiap titik orbit. Menghitung kelajuan satelit di perigee maupun apogee tanpa perlu waktu. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan vis-viva hanyalah penulisan ulang kekekalan energi mekanik untuk irisan kerucut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v = \sqrt{GM\left(\frac{2}{r} - \frac{1}{a}\right)}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat $r=a$ (lingkaran), rumus langsung menyusut menjadi $v=\sqrt{GM/a}$. Untuk orbit elips $r_p=7.000, a=10.500$ km, $v_p \approx 8,71$ m/s? (8,71 km/s!). Latihan: Cek kecepatan di $r_a=14.000$ km.</p>
  <h4>Batas Cakupan</h4>
  <p>Senjata utama analisis astrodinamika elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi km ke meter saat menghitung di bawah akar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kecepatan Lepas dan Orbit Terbuka</h2></summary>
<p><strong>Catatan:</strong> Syarat energi nol untuk melepaskan diri dari sumur gravitasi planet.</p>

  <details>
  <summary><h3>A. Penurunan kecepatan lepas $v_{\text{esc}}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menyetel energi total $\frac{1}{2}v^2 - GM/r = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hubungan universal $v_{\text{esc}} = \sqrt{2}\,v_c$.</p>
  <h4>Poin bahasan</h4>
  <p>Menyetel energi total $\frac{1}{2}v^2 - GM/r = 0$. Membuktikan hubungan universal $v_{\text{esc}} = \sqrt{2}\,v_c$. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan lepas selalu sekitar 41,4% lebih cepat daripada kecepatan orbit lingkaran di ketinggian yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_{\text{esc}} = \sqrt{\frac{2GM}{r}} = \sqrt{2}\, v_c$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari orbit 400 km ($v_c=7.672,6$ m/s), kecepatan lepas adalah $v_{\text{esc}} = 10.850,7$ m/s (dari permukaan Bumi $\approx 11,19$ km/s). Latihan: Berapa tambahan $\Delta v$ minimum dari orbit 400 km untuk lepas?</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada hambatan udara maupun tarikan benda langit lain.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep fundamental misi antarplanet.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $v_{\text{esc}}$ bergantung pada massa satelit atau sudut peluncuran.</p>
  </details>

  <details>
  <summary><h3>B. Orbit parabola ($e=1$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Lintasan batas energi tepat nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kecepatan melambat menuju nol saat $r \to \infty$.</p>
  <h4>Poin bahasan</h4>
  <p>Lintasan batas energi tepat nol. Mengenali kecepatan melambat menuju nol saat $r \to \infty$. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada lintasan parabola, benda berhasil lolos dari Bumi namun sisa kecepatannya di jarak jauh mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon = 0 \iff e = 1 \;(\text{parabola})$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Wahana yang meluncur tepat pada $11,19$ km/s dari Bumi idealnya berhenti di jarak tak hingga. Latihan: Mengapa misi antarplanet selalu memakai $v \gt v_{\text{esc}}$ (hiperbola)?</p>
  <h4>Batas Cakupan</h4>
  <p>Kondisi batas teoretis antara terikat dan bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Pemisah orbit tertutup dan terbuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka benda berkecepatan lepas terus melaju tanpa melambat.</p>
  </details>

  <details>
  <summary><h3>C. Kecepatan berlebih hiperbolik $v_{\infty}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Sisa kecepatan jauh dari planet saat $v_0 \gt v_{\text{esc}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $v_{\infty} = \sqrt{v_0^2 - v_{\text{esc}}^2}$.</p>
  <h4>Poin bahasan</h4>
  <p>Sisa kecepatan jauh dari planet saat $v_0 \gt v_{\text{esc}}$. Menghitung $v_{\infty} = \sqrt{v_0^2 - v_{\text{esc}}^2}$. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena energi kinetik kuadratik, sedikit kelebihan di atas $v_{\text{esc}}$ menghasilkan $v_{\infty}$ yang besar!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_{\infty} = \sqrt{v_0^2 - v_{\text{esc}}^2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila diluncurkan dari permukaan dengan $v_0=12$ km/s ($v_{\text{esc}}=11,19$ km/s), sisa kecepatannya di luar gravitasi Bumi adalah $\sqrt{144-125,2} \approx 4,33$ km/s! Latihan: Cek efek Oberth di perigee.</p>
  <h4>Batas Cakupan</h4>
  <p>Inti perencanaan misi ke Mars dan planet luar.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait transfer antarplanet.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $v_{\infty} = v_0 - v_{\text{esc}}$ secara salah.</p>
  </details>

  <details>
  <summary><h3>D. Peran atmosfer pada peluncuran nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengapa roket tidak menembak $11,2$ km/s langsung dari tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan hambatan udara (Bab 3) dengan orbit (Bab 9–10).</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa roket tidak menembak $11,2$ km/s langsung dari tanah. Menggabungkan hambatan udara (Bab 3) dengan orbit (Bab 9–10). Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peluncuran langsung di udara padat memicu pemanasan ekstrem dan drag kuadratik raksasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{drag}} \propto \rho_{\text{udara}}(h)\, v^2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roket naik perlahan menembus lapisan udara tebal dulu (<em>gravity turn</em>), baru berakselerasi penuh di atas 100 km. Latihan: Sebutkan mengapa titik <em>Max-Q</em> penting bagi struktur roket.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyatukan tema pertama dan kedua Buku 41.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan dengan desain dirgantara modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kerapatan atmosfer terhadap kecepatan lepas.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan klasifikasi energi orbit</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Pemetaan lengkap $\varepsilon$, $e$, dan bentuk irisan kerucut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu tabel empat baris: lingkaran, elips, parabola, hiperbola.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan lengkap $\varepsilon$, $e$, dan bentuk irisan kerucut. Tabel empat baris: lingkaran, elips, parabola, hiperbola. Rujukan bab: [S1] Ch. 8.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu tanda aljabar menentukan nasib lintasan selamanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon \lt 0: e \lt 1; \; \varepsilon = 0: e = 1; \; \varepsilon \gt 0: e \gt 1$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk satelit cuaca kita inginkan $\varepsilon \lt 0$ ($e \approx 0$); untuk wahana Voyager kita pilih $\varepsilon \gt 0$ ($e \gt 1$). Latihan: Klasifikasikan orbit dengan $v = 1,2\,v_c$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan orbit terbuka.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk manuver Hohmann Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar batas $e=0$ dan $e=1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Transfer Orbit Hohmann Elementer</h2></summary>
<p><strong>Catatan:</strong> Dua impuls dorong paling hemat bahan bakar untuk berpindah antar-orbit lingkaran sebidang.</p>

  <details>
  <summary><h3>A. Gagasan elips transfer</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Elips yang menyinggung orbit dalam ($r_1$) di perigee dan orbit luar ($r_2$) di apogee.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung setengah sumbu panjang $a_t = (r_1 + r_2)/2$.</p>
  <h4>Poin bahasan</h4>
  <p>Elips yang menyinggung orbit dalam ($r_1$) di perigee dan orbit luar ($r_2$) di apogee. Menghitung setengah sumbu panjang $a_t = (r_1 + r_2)/2$. Rujukan bab: [S1] Ch. 8.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transfer Hohmann memanfaatkan sifat elips agar kedua perubahan kecepatan sejajar dengan arah gerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$a_t = \frac{r_1 + r_2}{2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Transfer dari LEO ($r_1=6.771$ km) ke GEO ($r_2=42.164$ km) memakai elips ber-$a_t = 24.467,5$ km. Latihan: Hitung waktu tempuh setengah periode transfer $T_t/2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membutuhkan 2 impuls sesaat.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung persamaan vis-viva Bab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata geometrik alih-alih aritmetik untuk $a_t$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung $\Delta v_1$ dan $\Delta v_2$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Pemakaian rumus vis-viva di titik $r_1$ dan $r_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan total kebutuhan $\Delta v_{\text{tot}} = |\Delta v_1| + |\Delta v_2|$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian rumus vis-viva di titik $r_1$ dan $r_2$. Menentukan total kebutuhan $\Delta v_{\text{tot}} = |\Delta v_1| + |\Delta v_2|$. Rujukan bab: [S1] Ch. 8.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Impuls pertama memperpanjang orbit ke apogee; impuls kedua membulatkan orbit agar tidak jatuh kembali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta v_1 = \sqrt{\frac{\mu}{r_1}}\left(\sqrt{\frac{2r_2}{r_1+r_2}} - 1\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk transfer LEO ke GEO, $\Delta v_1 \approx 2,42$ km/s dan $\Delta v_2 \approx 1,46$ km/s (total $\approx 3,88$ km/s). Latihan: Bandingkan $\Delta v_1$ terhadap kecepatan orbit awal 7,67 km/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi dua-impuls paling efisien untuk rasio $r_2/r_1 \lt 11,94$.</p>
  <h4>Keterkaitan</h4>
  <p>Dipergunakan di hampir semua satelit komunikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan impuls kedua $\Delta v_2$ di apogee.</p>
  </details>

  <details>
  <summary><h3>C. Waktu tempuh transfer</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Tepat setengah periode elips transfer $t_H = \pi\sqrt{a_t^3 / \mu}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung durasi perjalanan dari orbit awal ke target.</p>
  <h4>Poin bahasan</h4>
  <p>Tepat setengah periode elips transfer $t_H = \pi\sqrt{a_t^3 / \mu}$. Menghitung durasi perjalanan dari orbit awal ke target. Rujukan bab: [S1] Ch. 8.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena efisien bahan bakar, transfer Hohmann memakan waktu jauh lebih lama dibanding lintasan langsung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$t_H = \pi \sqrt{\frac{a_t^3}{\mu}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perjalanan LEO ke GEO menempuh waktu sekitar $5,26$ jam (perjalanan Bumi ke Mars sekitar 8,5 bulan!). Latihan: Hitung $t_H$ untuk menaikkan orbit dari 400 km ke 1.000 km.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan kembali Hukum Kepler III.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk penjadwalan jendela peluncuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $2\pi$ (periode penuh) alih-alih $\pi$ (setengah elips).</p>
  </details>

  <details>
  <summary><h3>D. Peluruhan orbit akibat drag tipis</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Penggabungan drag atmosfer tipis dengan orbit LEO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa satelit 400 km (seperti ISS) perlu <em>reboost</em> berkala.</p>
  <h4>Poin bahasan</h4>
  <p>Penggabungan drag atmosfer tipis dengan orbit LEO. Memahami mengapa satelit 400 km (seperti ISS) perlu <em>reboost</em> berkala. Rujukan bab: [S1] Ch. 8.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa molekul udara di ketinggian 400 km mengikis energi mekanik $\varepsilon$ secara perlahan sehingga satelit turun dan makin cepat!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{d\varepsilon}{dt} = -\frac{F_{\text{drag}} v}{m} \lt 0 \implies r \text{ turun, } v \text{ naik!}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paradoks satelit: gaya hambat justru membuat kecepatan orbit <em>meningkat</em> saat ketinggian merosot (karena $v_c \propto 1/\sqrt{r}$). Latihan: Jelaskan paradoks ini dengan kekekalan energi.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggabungan elegan Bab 3 dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan nyata pada operasi ISS.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya hambat atmosfer selalu memperlambat kelajuan satelit.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan biaya $\Delta v$ misi nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Membandingkan $\Delta v$ ke LEO, GEO, dan lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengapresiasi anggaran kecepatan roket sebagai 'mata uang' luar angkasa.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan $\Delta v$ ke LEO, GEO, dan lepas. Mengapresiasi anggaran kecepatan roket sebagai 'mata uang' luar angkasa. Rujukan bab: [S1] Ch. 8.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kilometer per detik tambahan membutuhkan rasio bahan bakar eksponensial (Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta v_{\text{LEO}} \approx 9,4\text{ km/s}; \; \Delta v_{\text{LEO}\to\text{GEO}} \approx 3,9\text{ km/s}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Berangkat dari tanah ke orbit rendah jauh lebih 'mahal' daripada melanjutkan dari orbit rendah ke geostasioner. Latihan: Mengapa LEO disebut 'setengah jalan ke mana saja'?</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok orbit elementer.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk metode numerik dan studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\Delta v$ tanpa memperhitungkan rugi gravitasi dan drag.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Metode Numerik untuk Gerak dan Orbit</h2></summary>
<p><strong>Catatan:</strong> Integrasi numerik RK4 untuk sistem lontaran kuadratik 2D dan orbit dua benda.</p>

  <details>
  <summary><h3>A. Vektor keadaan 4D</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Mengemas $(x, y, v_x, v_y)$ untuk baik lontaran maupun orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan fungsi turunan <code>deriv(t, u)</code> yang seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Mengemas $(x, y, v_x, v_y)$ untuk baik lontaran maupun orbit. Menuliskan fungsi turunan <code>deriv(t, u)</code> yang seragam. Rujukan bab: [S1] Ch. 2.4 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu kerangka kode 4D mampu mensimulasikan baik bola di udara maupun satelit mengitari Bumi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{u}' = [v_x,\; v_y,\; a_x(\mathbf{u}),\; a_y(\mathbf{u})]^T$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cukup ganti formula <code>(ax, ay)</code>: pada lontaran <code>(-k<em>v</em>vx, -g - k<em>v</em>vy)</code>, pada orbit <code>(-GM<em>x/r^3, -GM</em>y/r^3)</code>. Latihan: Pastikan pangkat $r^3$ benar saat mengalikan vektor posisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur bersih dan modular.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pembandingan antar-model.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis $r^2$ alih-alih $r^3$ pada komponen percepatan orbit.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa Euler gagal pada orbit</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Energi mekanik total tumbuh palsu sehingga satelit terlempar keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengamati <em>drift</em> energi pada metode Euler biasa vs RK4.</p>
  <h4>Poin bahasan</h4>
  <p>Energi mekanik total tumbuh palsu sehingga satelit terlempar keluar. Mengamati <em>drift</em> energi pada metode Euler biasa vs RK4. Rujukan bab: [S1] Ch. 2.4 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Euler eksplisit menambahkan energi semu di setiap langkah pada sistem konservatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta E_{\text{Euler}} \gt 0 \text{ (orbit spiral keluar!)}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam beberapa putaran orbit saja, Euler dengan langkah besar membuat lingkaran berubah menjadi spiral meluas tak stabil. Latihan: Mengapa metode <em>symplectic</em> (Velocity Verlet) unggul untuk orbit panjang?</p>
  <h4>Batas Cakupan</h4>
  <p>Pelajaran krusial simulasi fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konservasi energi jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rumus gravitasi saat simulasi Euler melenceng keluar.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi tumbukan ($y=0$) pada lontaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menggunakan <em>event</em> atau interpolasi linier antar-langkah saat tanda $y$ berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan jangkauan $R$ dan waktu tempuh $T$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan <em>event</em> atau interpolasi linier antar-langkah saat tanda $y$ berubah. Menemukan jangkauan $R$ dan waktu tempuh $T$ secara akurat. Rujukan bab: [S1] Ch. 2.4 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $y_n \gt 0$ dan $y_{n+1} \le 0$, fraksi interpolasi $\alpha = y_n / (y_n - y_{n+1})$ memberi titik jatuh presisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R \approx x_n + \alpha (x_{n+1} - x_n), \qquad \alpha = \frac{y_n}{y_n - y_{n+1}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $(x_n, y_n) = (20,0; 0,4)$ dan $(x_{n+1}, y_{n+1}) = (20,5; -0,1)$, maka $\alpha = 0,8$ sehingga $R \approx 20,4$ m. Latihan: Hitung waktu tempuh interpolasi bila $\Delta t=0,05$ s.</p>
  <h4>Batas Cakupan</h4>
  <p>Jauh lebih akurat daripada sekadar mengambil $x_{n+1}$.</p>
  <h4>Keterkaitan</h4>
  <p>Mudah diterapkan tanpa pustaka berat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sisa langkah terakhir di bawah tanah.</p>
  </details>

  <details>
  <summary><h3>D. Validasi konservasi energi dan $h$</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Cek numerik bahwa $\varepsilon(t)$ dan $h(t)$ tetap konstan di sepanjang orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung deviasi relatif maksimum sepanjang 10 putaran.</p>
  <h4>Poin bahasan</h4>
  <p>Cek numerik bahwa $\varepsilon(t)$ dan $h(t)$ tetap konstan di sepanjang orbit. Menghitung deviasi relatif maksimum sepanjang 10 putaran. Rujukan bab: [S1] Ch. 2.4 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta gerak ($\varepsilon, h$) menjadi detektor kesalahan kode paling ampuh untuk simulasi orbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{|\varepsilon(t) - \varepsilon(0)|}{|\varepsilon(0)|} \lt 10^{-6}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila energi bergeser lebih dari 0,1% setelah satu putaran, perkecil $\Delta t$ atau ganti ke Velocity Verlet/RK45. Latihan: Tulis rumus <code>h = x<em>vy - y</em>vx</code> untuk pemeriksaan momentum sudut 2D.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar kendali mutu komputasi astrodinamika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi audit numerik Buku 39 dan 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat gambar elips terlihat mulus tanpa cek angka energi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan analitik vs numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Kapan rumus tertutup cukup dan kapan wajib memakai solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu panduan memilih alat sesuai kompleksitas gaya.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan rumus tertutup cukup dan kapan wajib memakai solver. Panduan memilih alat sesuai kompleksitas gaya. Rujukan bab: [S1] Ch. 2.4 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi uji kasus analitik sederhana dan eksekusi numerik kasus penuh adalah praktik terbaik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Analitik (linier/1D/Kepler murni) vs Numerik (drag 2D/angin/reboost)}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan rumus eksak untuk validasi awal, lalu beralih ke RK4 saat menambahkan angin, variasi $\rho(h)$, atau gaya dorong. Latihan: Tentukan pendekatan tepat untuk lontaran roket air.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok komputasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 13–18 (aplikasi dan studi kasus).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai numerik untuk soal dasar yang punya solusi eksak 1 baris.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Variasi Kerapatan Atmosfer terhadap Ketinggian</h2></summary>
<p><strong>Catatan:</strong> Model atmosfer eksponensial $\rho(h) = \rho_0 e^{-h/H}$ untuk lintasan tinggi.</p>

  <details>
  <summary><h3>A. Profil eksponensial kerapatan udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Skala tinggi Bumi $H \approx 8,5$ km menyebabkan $\rho$ anjlok cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\rho(h)$ pada ketinggian 8,5 km, 20 km, dan 100 km.</p>
  <h4>Poin bahasan</h4>
  <p>Skala tinggi Bumi $H \approx 8,5$ km menyebabkan $\rho$ anjlok cepat. Menghitung $\rho(h)$ pada ketinggian 8,5 km, 20 km, dan 100 km. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiap naik 8,5 km, kerapatan udara menyusut menjadi $1/e \approx 36,8\%$ nilai sebelumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\rho(h) = \rho_0 e^{-h/H}, \qquad H \approx 8,5\text{ km}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $h=17$ km ($2H$), kerapatan udara hanya $e^{-2} \approx 13,5\%$ permukaan; di $h=85$ km ($10H$), tinggal $0,0045\%$! Latihan: Hitung fraksi kerapatan di puncak Everest ($8,85$ km).</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi isotermal atmosfer bawah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan peluruhan eksponensial ke model drag.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kerapatan udara berkurang linier hingga ruang angkasa.</p>
  </details>

  <details>
  <summary><h3>B. Koefisien drag $c(h) = \frac{1}{2}\rho(h) C_d A$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Memasukkan ketergantungan ketinggian ke dalam persamaan terjun bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa kecepatan terjun dari stratosfer bisa melampaui kecepatan suara.</p>
  <h4>Poin bahasan</h4>
  <p>Memasukkan ketergantungan ketinggian ke dalam persamaan terjun bebas. Memahami mengapa kecepatan terjun dari stratosfer bisa melampaui kecepatan suara. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ketinggian 30 km, udara tipis membuat $v_t$ lokal sangat besar sehingga penerjun melesat supersonik sebelum melambat di bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_t(h) = \sqrt{\frac{2mg}{\rho(h) C_d A}}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $h=17$ km ($\rho = 0,135\rho_0$), kecepatan terminal lokal melonjak $1/\sqrt{0,135} \approx 2,72\times$ kecepatan terminal dekat tanah! Latihan: Apa yang terjadi pada gaya hambat saat penerjun memasuki udara padat?</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan peristiwa nyata terjun stratosfer (Baumgartner 2012).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan model atmosfer dan drag kuadratik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $v_t$ konstan sejak ketinggian 35 km.</p>
  </details>

  <details>
  <summary><h3>C. Pemanasan saat masuk kembali atmosfer (<em>re-entry</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Pengubahan energi kinetik raksasa orbit menjadi panas di lapisan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan energi kinetik spesifik $v^2/2$ terhadap kalor lebur logam.</p>
  <h4>Poin bahasan</h4>
  <p>Pengubahan energi kinetik raksasa orbit menjadi panas di lapisan atas. Membandingkan energi kinetik spesifik $v^2/2$ terhadap kalor lebur logam. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satelit di 7,7 km/s menyimpan energi kinetik sekitar 30 MJ/kg — cukup untuk menguapkan seluruh badannya bila tidak dilindungi perisai panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$e_k = \frac{1}{2} v^2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $v=7.673$ m/s, $e_k \approx 29,4$ MJ/kg (bandingkan energi listrik baterai hanya ~0,9 MJ/kg!). Latihan: Mengapa kapsul re-entry dibuat berhidung tumpul bukan runcing?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual termodinamika re-entry.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitkan dengan model panas Buku 40.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hidung runcing selalu lebih dingin saat <em>re-entry</em>.</p>
  </details>

  <details>
  <summary><h3>D. Batas Kármán (100 km)</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Garis transisi praktis antara penerbangan aerodinamis dan orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kerapatan udara di 100 km terhadap permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Garis transisi praktis antara penerbangan aerodinamis dan orbit. Membandingkan kerapatan udara di 100 km terhadap permukaan. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di atas 100 km, gaya angkat sayap praktis lenyap kecuali kendaraan melaju hampir secepat orbit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\rho(100\text{ km}) \approx \rho_0 e^{-100/8,5} \approx 7,8 \times 10^{-6}\,\rho_0$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kerapatan tinggal kurang dari seperatus-ribu permukaan, cukup tipis untuk orbit jangka pendek namun tetap memicu peluruhan bertahap. Latihan: Mengapa ISS berada di 400 km bukan 150 km?</p>
  <h4>Batas Cakupan</h4>
  <p>Standar internasional batas luar angkasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap atmosfer berhenti mendadak di tepat 100 km.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi numerik tinggi dengan $\rho(h)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menambah satu baris fungsi <code>rho(y)</code> di dalam <code>deriv</code> RK4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan simulasi terjun stratosfer atau balistika jarak jauh.</p>
  <h4>Poin bahasan</h4>
  <p>Menambah satu baris fungsi <code>rho(y)</code> di dalam <code>deriv</code> RK4. Menjalankan simulasi terjun stratosfer atau balistika jarak jauh. Rujukan bab: [S1] Ch. 2.4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena struktur modular kode Bab 12, memasukkan $\rho(y)$ hanya butuh mengganti konstanta $c$ menjadi fungsi $c(y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$c(y) = c_0 \, e^{-y/H}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tembakan jarak jauh yang mencapai puncak $y=8,5$ km, drag di puncak berkurang 63% sehingga jangkauan aktual lebih jauh daripada hitungan $\rho$ konstan! Latihan: Uji dampak variasi $\rho$ pada lemparan bola biasa ($H_{\max}=10$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk lemparan rendah ($y \lt 100$ m), $\rho$ aman dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok atmosfer tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung variasi $\rho$ untuk lemparan bola basket setinggi 5 meter.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Koefisien Drag $C_d$ dan Luas Penampang</h2></summary>
<p><strong>Catatan:</strong> Menghubungkan parameter abstrak $b, c$ ke besaran fisik benda nyata.</p>

  <details>
  <summary><h3>A. Rumus fisik $c = \frac{1}{2} \rho C_d A$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Memecah koefisien kuadratik menjadi kerapatan udara, bentuk ($C_d$), dan luas ($A$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $c$ bagi bola, silinder, dan parasut.</p>
  <h4>Poin bahasan</h4>
  <p>Memecah koefisien kuadratik menjadi kerapatan udara, bentuk ($C_d$), dan luas ($A$). Menghitung $c$ bagi bola, silinder, dan parasut. Rujukan bab: [S1] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $C_d$ bergantung pada bentuk aerodinamis: bola halus $\approx 0,47$, pelat datar $\approx 1,2$, tetesan ramping $\approx 0,04$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$c = \frac{1}{2} \rho C_d A$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bola berdiameter 10 cm ($A = \pi(0,05)^2 = 0,00785\text{ m}^2$), $C_d=0,47$, $\rho=1,225\text{ kg/m}^3$, diperoleh $c \approx 0,00226$ kg/m. Latihan: Hitung $c$ jika diameter digandakan menjadi 20 cm.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta standar udara permukaan $\rho \approx 1,225\text{ kg/m}^3$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadikan simulasi realistis untuk benda nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai luas permukaan total bola ($4\pi r^2$) alih-alih penampang lintang ($\pi r^2$).</p>
  </details>

  <details>
  <summary><h3>B. Hukum Stokes untuk bola kecil ($b = 6\pi\eta r$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Menghubungkan koefisien linier dengan viskositas fluida $\eta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan jatuh butiran air di udara maupun kelereng di madu.</p>
  <h4>Poin bahasan</h4>
  <p>Menghubungkan koefisien linier dengan viskositas fluida $\eta$. Menghitung kecepatan jatuh butiran air di udara maupun kelereng di madu. Rujukan bab: [S1] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola berjari-jari $r$ di fluida berviskositas $\eta$ menghasilkan drag linier proporsional $r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$b = 6\pi \eta r, \qquad v_t = \frac{2(\rho_b - \rho_f) g r^2}{9 \eta}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $v_t \propto r^2$, menggandakan jari-jari tetes air hujan membuat kecepatan jatuhnya naik <strong>4 kali lipat</strong>! Latihan: Hitung rasio $v_t$ antara tetes berjari-jari 10 $\mu$m dan 20 $\mu$m.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus rezim laminer $Re \ll 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gaya apung $(\rho_b - \rho_f)$ saat benda tenggelam di cairan.</p>
  </details>

  <details>
  <summary><h3>C. Efek skala ukuran (<em>square-cube law</em>)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Mengapa semut tahan jatuh dari gedung sementara manusia tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $v_t \propto \sqrt{L}$ pada kuadratik dan $\propto L^2$ pada linier.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa semut tahan jatuh dari gedung sementara manusia tidak. Membuktikan $v_t \propto \sqrt{L}$ pada kuadratik dan $\propto L^2$ pada linier. Rujukan bab: [S1] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa tumbuh seperti $L^3$ sedangkan luas penampang hanya tumbuh $L^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{m}{A} \propto \frac{L^3}{L^2} = L \implies v_t \propto \sqrt{L}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mengecilkan ukuran makhluk sebesar 100 kali (tetap massa jenis sama) memangkas kecepatan terminal kuadratiknya menjadi $1/\sqrt{100} = 1/10$! Latihan: Hitung rasio energi tumbukan per satuan massa.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan biologis dan teknis yang memikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pemahaman dimensi fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hewan kecil jatuh lebih lambat karena gaya gravitasinya berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Peran parasut (memperbesar $C_d A$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menghitung luas kanopi minimum untuk kecepatan mendarat aman ($v_t \le 5$ m/s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendesain diameter parasut dari massa beban $m$.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung luas kanopi minimum untuk kecepatan mendarat aman ($v_t \le 5$ m/s). Mendesain diameter parasut dari massa beban $m$. Rujukan bab: [S1] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Membuka parasut menaikkan $C_d A$ ratusan kali lipat sehingga $v_t$ jatuh drastis dari 55 m/s ke ~5 m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$A = \frac{2mg}{\rho C_d v_t^2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk beban 80 kg, target $v_t=5$ m/s ($C_d=1,3, \rho=1,225$) butuh $A \approx 39,4\text{ m}^2$ (diameter $\approx 7,1$ m). Latihan: Hitung diameter bila target $v_t=7$ m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi langsung hukum kuadratik Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh rekayasa keselamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pangkat dua pada $v_t$ saat menghitung luas kanopi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tabel parameter benda umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Panduan estimasi cepat $b$ dan $c$ bagi simulasi mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan acuan realistis sebelum praktik simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Panduan estimasi cepat $b$ dan $c$ bagi simulasi mandiri. Menyediakan acuan realistis sebelum praktik simulasi. Rujukan bab: [S1] Ch. 2.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter yang realistis membuat hasil simulasi cocok dengan video gerak lambat nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$C_d: \text{ bola } (0,47), \text{ silinder } (1,0), \text{ parasut } (1,3)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji simulasi bola kasti ($m=0,145$ kg, $d=7,3$ cm, $C_d=0,35$) memberi $v_t \approx 40$ m/s — sangat sesuai data bisbol nyata! Latihan: Cek estimasi $v_t$ bola pingpong ($m=2,7$ g, $d=4$ cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan parameter fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 15–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pengaruh suhu/ketinggian terhadap $\rho$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Kalibrasi Eksperimen dan Uji Video</h2></summary>
<p><strong>Catatan:</strong> Menarik data $(t, y)$ dari rekaman video gerak lambat untuk mengukur $b$ atau $c$.</p>

  <details>
  <summary><h3>A. Pengambilan data posisi per frame</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Menggunakan kamera 60–240 fps dan penggaris skala di bidang gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan hampiran $v_n \approx (y_{n+1} - y_{n-1})/(2\Delta t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Menggunakan kamera 60–240 fps dan penggaris skala di bidang gerak. Menghitung kecepatan hampiran $v_n \approx (y_{n+1} - y_{n-1})/(2\Delta t)$. Rujukan bab: [S1] Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda hingga pusat (<em>central difference</em>) meredam galat dibanding beda maju sederhana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_n \approx \frac{y_{n+1} - y_{n-1}}{2\Delta t}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada video 60 fps ($\Delta t = 1/60$ s), bila $y_1=0,50$ m dan $y_3=0,58$ m, maka $v_2 \approx 0,08/(2/60) = 2,40$ m/s. Latihan: Jelaskan mengapa kamera wajib tegak lurus bidang jatuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Hindari distorsi perspektif paralaks.</p>
  <h4>Keterkaitan</h4>
  <p>Teknik populer praktikum fisika modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur skala penggaris jauh di belakang bidang benda jatuh.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan $v_t$ dari kemiringan lurus akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Saat grafik $y(t)$ menjadi garis lurus, gradiennya langsung memberi $v_t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $c = mg / v_t^2$ dari data eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Saat grafik $y(t)$ menjadi garis lurus, gradiennya langsung memberi $v_t$. Menghitung $c = mg / v_t^2$ dari data eksperimen. Rujukan bab: [S1] Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperoleh $v_t$ dari ujung grafik menghindari kerumitan menghitung turunan kedua $a(t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$c = \frac{mg}{v_t^2}, \qquad b = \frac{mg}{v_t}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika saringan kertas kopi ($m=1$ g) jatuh mantap $1,0$ m dalam $1,0$ s ($v_t=1,0$ m/s), maka $c = 0,00981$ kg/m! Latihan: Hitung $v_t$ bila dua saringan ditumpuk ($m=2$ g).</p>
  <h4>Batas Cakupan</h4>
  <p>Percobaan sederhana klasik penentuan hukum drag.</p>
  <h4>Keterkaitan</h4>
  <p>Mengecek kuadratik ($v_t \propto \sqrt{m}$) vs linier ($v_t \propto m$).</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak memberi cukup jarak jatuh agar kecepatan mendekati tunak.</p>
  </details>

  <details>
  <summary><h3>C. Uji log-log massa vs $v_t$</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menentukan pangkat drag $n$ dari kemiringan $\ln v_t$ vs $\ln m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu kemiringan 1 berarti drag linier; kemiringan 0,5 berarti drag kuadratik.</p>
  <h4>Poin bahasan</h4>
  <p>Menentukan pangkat drag $n$ dari kemiringan $\ln v_t$ vs $\ln m$. Kemiringan 1 berarti drag linier; kemiringan 0,5 berarti drag kuadratik. Rujukan bab: [S1] Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot log-log menjadi uji eksperimen paling bersih untuk menentukan hukum hambatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_t \propto m^{1/n} \implies \ln v_t = \frac{1}{n}\ln m + C$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menumpuk 1, 2, 4 saringan kopi menaikkan $v_t$ sekitar $1, 1,4, 2,0$ m/s (kemiringan $\approx 0,5$) membuktikan drag kuadratik! Latihan: Berapa rasio $v_t$ untuk 4 saringan bila drag bersifat linier?</p>
  <h4>Batas Cakupan</h4>
  <p>Eksperimen elegan berbiaya murah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah pemilihan model Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji hanya dua titik massa saja tanpa kontrol derau.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung galat model terhadap video</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengevaluasi RMSE antara kurva posisi $y_{\text{model}}(t_k)$ dan $y_{\text{video}}(t_k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan vakum, linier, dan kuadratik pada rekaman sama.</p>
  <h4>Poin bahasan</h4>
  <p>Mengevaluasi RMSE antara kurva posisi $y_{\text{model}}(t_k)$ dan $y_{\text{video}}(t_k)$. Membandingkan vakum, linier, dan kuadratik pada rekaman sama. Rujukan bab: [S1] Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model terbaik menghasilkan RMSE terkecil sekaligus residual tersebar acak di sekitar nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{RMSE} = \sqrt{\frac{1}{N}\sum (y_k - \hat{y}_k)^2}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada jatuh 2 m di udara untuk bola ringan, model kuadratik biasanya memangkas RMSE hingga 5–10× dibanding model vakum. Latihan: Apa tanda visual di residual jika $c$ ditaksir terlalu besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Sejalan dengan validasi Buku 40 Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Standar penyajian hasil eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyesuaikan $c$ sampai satu titik saja cocok.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa ketidakpastian ukur</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Mencatat batas galat massa, laju frame, dan resolusi piksel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyertakan rentang toleransi pada nilai $C_d$ hasil eksperimen.</p>
  <h4>Poin bahasan</h4>
  <p>Mencatat batas galat massa, laju frame, dan resolusi piksel. Menyertakan rentang toleransi pada nilai $C_d$ hasil eksperimen. Rujukan bab: [S1] Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transparansi ketidakpastian membuat hasil praktikum dapat dibandingkan secara jujur dengan tabel buku teks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$C_d = C_{d,\text{ukur}} \pm \Delta C_d$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan terminal memiliki galat $\pm 3\%$, maka $C_d \propto 1/v_t^2$ memiliki galat sekitar $\pm 6\%$! Latihan: Mengapa galat $v_t$ berlipat dua pada $C_d$?</p>
  <h4>Batas Cakupan</h4>
  <p>Propagasi galat relatif pangkat dua.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $C_d = 0,473812$ dengan 6 desimal semu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis Sensitivitas dan Stabilitas Lintasan</h2></summary>
<p><strong>Catatan:</strong> Mengukur kepekaan jangkauan, $v_t$, dan orbit terhadap perubahan kondisi awal.</p>

  <details>
  <summary><h3>A. Kepekaan $v_t$ terhadap massa dan $C_d$</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Turunan logaritmik menunjukkan perubahan 1% pada $m$ mengubah $v_t$ sebesar +0,5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai faktor dominan dalam perancangan parasut dan aerodinamika.</p>
  <h4>Poin bahasan</h4>
  <p>Turunan logaritmik menunjukkan perubahan 1% pada $m$ mengubah $v_t$ sebesar +0,5%. Menilai faktor dominan dalam perancangan parasut dan aerodinamika. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada drag kuadratik, $v_t$ memiliki sensitivitas $+1/2$ terhadap $m$ dan $-1/2$ terhadap $C_d A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\Delta v_t}{v_t} \approx \frac{1}{2}\left(\frac{\Delta m}{m} - \frac{\Delta C_d}{C_d} - \frac{\Delta A}{A}\right)$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kenaikan beban parasut sebesar 10% menaikkan kecepatan mendarat hanya sekitar 5% (bukan 10%). Latihan: Berapa perubahan $A$ untuk memangkas $v_t$ sebesar 10%?</p>
  <h4>Batas Cakupan</h4>
  <p>Akurat untuk perubahan parameter kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan analisis sensitivitas Buku 39 Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sensitivitas linear 1:1 pada rumus akar.</p>
  </details>

  <details>
  <summary><h3>B. Sensitivitas jangkauan lontaran terhadap sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Di sekitar sudut optimal $\theta^*$, turunan $dR/d\theta = 0$ sehingga jangkauan sangat stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan variasi sudut $\pm 2^\circ$ di dekat $\theta^*$ vs di sudut rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Di sekitar sudut optimal $\theta^*$, turunan $dR/d\theta = 0$ sehingga jangkauan sangat stabil. Membandingkan variasi sudut $\pm 2^\circ$ di dekat $\theta^*$ vs di sudut rendah. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kemiringan kurva datar di puncak, kesalahan bidik sudut kecil di dekat optimal hampir tidak mengubah jarak jatuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\left.\frac{dR}{d\theta}\right|_{\theta^*} = 0$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada lontaran vakum, menembak di $43^\circ$ atau $47^\circ$ masih memberi $\sin(86^\circ) = 0,9976$ (99,76% jarak maksimum!). Latihan: Bandingkan pada sudut $15^\circ \pm 2^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Wawasan praktis dalam balistika dan olahraga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kalkulus ekstrem ke fisik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kesalahan $2^\circ$ di sudut optimal menurunkan jarak secara drastis.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas orbit terhadap kecepatan suntik</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Perubahan kecil $\Delta v$ di perigee menggeser tinggi apogee secara signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dampak galat 1% kecepatan suntik orbit LEO.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan kecil $\Delta v$ di perigee menggeser tinggi apogee secara signifikan. Menilai dampak galat 1% kecepatan suntik orbit LEO. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $\varepsilon = v^2/2 - \mu/r$ dekat dengan batas orbit, galat kecil $\Delta v$ sangat mengubah setengah sumbu panjang $a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\Delta a}{a} \approx \frac{2a}{r}\frac{\Delta v}{v}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada orbit lingkaran ($a=r$), galat kecepatan $+1\%$ memperbesar setengah sumbu panjang $a$ sekitar $+2\%$ dan mengangkat apogee sekitar $+4\%$! Latihan: Mengapa presisi waktu mati mesin roket sangat kritis?</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan ketatnya sistem pemandu roket (<em>guidance</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait transfer Hohmann Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat 1% kecepatan hanya menggeser orbit 1%.</p>
  </details>

  <details>
  <summary><h3>D. Batas kestabilan model tanpa efek Coriolis</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Kapan rotasi Bumi ($\omega_E \approx 7,29\times 10^{-5}$ rad/s) boleh diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan waktu terbang $T$ terhadap skala waktu $1/\omega_E$.</p>
  <h4>Poin bahasan</h4>
  <p>Kapan rotasi Bumi ($\omega_E \approx 7,29\times 10^{-5}$ rad/s) boleh diabaikan. Membandingkan waktu terbang $T$ terhadap skala waktu $1/\omega_E$. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk waktu terbang beberapa detik (lemparan bola), efek Coriolis hanya menggeser lintasan beberapa milimeter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta x_{\text{Cor}} \sim \omega_E v_0 T^2$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila $v_0=20$ m/s dan $T=3$ s, pergeseran Coriolis $\sim 7,3\times 10^{-5} (20)(9) \approx 1,3$ cm (dapat diabaikan). Latihan: Mengapa efek ini wajib dihitung pada tembakan artileri 20 km?</p>
  <h4>Batas Cakupan</h4>
  <p>Menetapkan batas cakupan mekanika non-inersia.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga model tetap proporsional.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan koreksi rotasi Bumi untuk lemparan pendek.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan uji sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Tiga pertanyaan cepat sebelum mempercayai prediksi lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu cek kepekaan sudut, kepekaan parameter $c$, dan batas kerangka inersia.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pertanyaan cepat sebelum mempercayai prediksi lintasan. Cek kepekaan sudut, kepekaan parameter $c$, dan batas kerangka inersia. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui parameter mana yang paling sensitif mengarahkan anggaran pengukuran dengan tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Fokus ukur pada parameter dengan } |S_p^Y| \text{ terbesar}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada terjun payung, akurasi $C_d$ dan $A$ sama pentingnya dengan massa total; pada orbit, akurasi kecepatan suntik jauh paling kritis. Latihan: Sebutkan 2 sumber galat terbesar pada lontaran roket air.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup blok analisis sensitivitas.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan masuk Bab 17 (perluasan gerak).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hingga banyak desimal sementara parameter input meleset 10%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Perluasan Gerak dan Efek Tambahan</h2></summary>
<p><strong>Catatan:</strong> Pengenalan singkat gaya angkat Magnus dan orbit tiga benda (<em>Lagrange points</em>).</p>

  <details>
  <summary><h3>A. Gaya Magnus pada bola berputar</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Gaya tegak lurus $\mathbf{F}_M \propto \boldsymbol{\omega} \times \mathbf{v}$ yang membelokkan lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami efek <em>backspin</em> (memperpanjang jangkauan) dan <em>topspin</em> (menukik cepat).</p>
  <h4>Poin bahasan</h4>
  <p>Gaya tegak lurus $\mathbf{F}_M \propto \boldsymbol{\omega} \times \mathbf{v}$ yang membelokkan lintasan. Memahami efek <em>backspin</em> (memperpanjang jangkauan) dan <em>topspin</em> (menukik cepat). Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Putaran bola menciptakan perbedaan kecepatan udara di kedua sisi sehingga memunculkan gaya angkat melintang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}_M = S\, (\boldsymbol{\omega} \times \mathbf{v})$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tendangan pisang sepak bola dan pukulan <em>backspin</em> golf membelokkan lintasan secara dramatis melampaui model partikel titik tanpa spin. Latihan: Ke arah mana gaya Magnus mendorong bola dengan <em>topspin</em>?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual di luar PD partikel titik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan selisih model bola olahraga vs nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memodelkan tendangan melengkung hanya dengan gaya hambat.</p>
  </details>

  <details>
  <summary><h3>B. Efek oblateness Bumi ($J_2$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Bumi agak pipih di kutub sehingga bidang orbit satelit mengalami presesi lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal orbit <em>Sun-Synchronous</em> (SSO) yang memanfaatkan presesi $J_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Bumi agak pipih di kutub sehingga bidang orbit satelit mengalami presesi lambat. Mengenal orbit <em>Sun-Synchronous</em> (SSO) yang memanfaatkan presesi $J_2$. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satelit observasi Bumi sengaja memanfaatkan ketakbulatan Bumi agar selalu melintasi lokasi pada jam matahari yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{\Omega} \propto -J_2 \left(\frac{R_E}{a}\right)^{7/2} \cos i$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan inklinasi retrograde sekitar $98^\circ$ di ketinggian 700 km, bidang orbit berputar tepat $0,986^\circ$/hari mengikuti Matahari! Latihan: Mengapa orbit ini ideal bagi satelit pemetaan?</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi nyata perturbasi orbit.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi model Kepler murni Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh gangguan orbit selalu merugikan.</p>
  </details>

  <details>
  <summary><h3>C. Lima titik keseimbangan Lagrange ($L_1$–$L_5$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Posisi di sistem dua benda (Bumi–Matahari) di mana satelit bergerak selaras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenal fungsi $L_1$ (pantau Matahari) dan $L_2$ (teleskop Webb).</p>
  <h4>Poin bahasan</h4>
  <p>Posisi di sistem dua benda (Bumi–Matahari) di mana satelit bergerak selaras. Mengenal fungsi $L_1$ (pantau Matahari) dan $L_2$ (teleskop Webb). Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik Lagrange adalah solusi keseimbangan khusus pada masalah tiga benda terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Gaya gravitasi Bumi + Matahari = Gaya sentripetal di } L_1..L_5$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Teleskop James Webb ditempatkan di $L_2$ (sekitar 1,5 juta km di belakang Bumi) agar terlindung dari panas Bumi dan Matahari sekaligus. Latihan: Apa keunggulan orbit halo dibanding diam tepat di $L_2$?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar astrodinamika lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekayaan solusi PD di luar dua benda.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $L_1$ dan $L_2$ stabil alami tanpa koreksi bahan bakar.</p>
  </details>

  <details>
  <summary><h3>D. Ketakmampuan solusi tertutup pada 3 benda</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Mengapa masalah 3 benda umumnya bersifat kaotik dan butuh integrasi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kembali kebutuhan RK4/symplectic pada Bab 12.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa masalah 3 benda umumnya bersifat kaotik dan butuh integrasi numerik. Menghubungkan kembali kebutuhan RK4/symplectic pada Bab 12. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun hukum gravitasinya sederhana, interaksi tiga benda sekaligus memicu sensitivitas ekstrem terhadap kondisi awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{2 benda: solusi Kepler eksak} \;\text{vs}\; \text{3 benda: umumnya numerik}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misi Apollo ke Bulan harus dihitung secara numerik karena tarikan Bumi dan Bulan bekerja serentak pada wahana. Latihan: Apa peran <em>slingshot</em> gravitasi dalam misi antarplanet?</p>
  <h4>Batas Cakupan</h4>
  <p>Menghubungkan Buku 41 dengan cabang sistem nonlinier dan kekacauan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup wawasan mekanika lanjut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persamaan Binet dapat menyelesaikan sistem 3 benda.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas model elementer</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menutup perbandingan model dasar vs efek dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kapan efek Magnus, $J_2$, atau 3 benda perlu diaktifkan.</p>
  <h4>Poin bahasan</h4>
  <p>Menutup perbandingan model dasar vs efek dunia nyata. Memilih kapan efek Magnus, $J_2$, atau 3 benda perlu diaktifkan. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahkan efek baru hanya bila deviasi terhadap observasi melebihi toleransi kebutuhan proyek.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Prinsip model bertingkat: sederhana} \to \text{uji} \to \text{perkaya bila perlu}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pelajaran dan perkiraan awal, model drag + Kepler murni sudah menangkap 90–95% perilaku fisis utama. Latihan: Sebutkan satu efek tambahan terpenting untuk penerbangan pesawat kertas.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup pengembangan konsep sebelum studi kasus akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan 5 efek perturbasi sebelum memvalidasi model dasar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Jatuh, Lontaran, dan Orbit</h2></summary>
<p><strong>Catatan:</strong> Tiga skenario lengkap terverifikasi Python menutup seluruh seri Aplikasi Klasik Persamaan Diferensial.</p>

  <details>
  <summary><h3>A. Kasus 1: Jatuh linier vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Fokus A: Merekap $m=1$ kg, $g=9,81\text{ m/s}^2$, $b=0,5$ kg/s, dan $c=0,025$ kg/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $v_t$, $v(2)$, dan $y(2)$ kedua model secara berdampingan.</p>
  <h4>Poin bahasan</h4>
  <p>Merekap $m=1$ kg, $g=9,81\text{ m/s}^2$, $b=0,5$ kg/s, dan $c=0,025$ kg/m. Membandingkan $v_t$, $v(2)$, dan $y(2)$ kedua model secara berdampingan. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua model dirancang memiliki $v_t$ hampir sama agar perbandingan bentuk transien adil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_{t,\text{lin}}=19,62\text{ m/s}, \qquad v_{t,\text{quad}}=19,81\text{ m/s}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil terverifikasi Python di $t=2$ s: linier ($v=12,40$ m/s, $y=14,44$ m); kuadratik ($v=15,01$ m/s, $y=17,06$ m). Latihan: Bandingkan dengan jatuh vakum di $t=2$ s ($v=19,62$ m/s, $y=19,62$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Semua nilai disinkronkan otomatis dari Python.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis penuh Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencantumkan satuan $\text{kg/s}$ vs $\text{kg/m}$.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Lontaran $20$ m/s sudut $45^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Fokus B: Membandingkan parameter vakum terhadap estimasi hambatan linier ($\tau=2$ s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $t_{\text{terbang}}, H_{\max}, R_{\text{vakum}},$ dan batas asimtot $x_{\max}$.</p>
  <h4>Poin bahasan</h4>
  <p>Membandingkan parameter vakum terhadap estimasi hambatan linier ($\tau=2$ s). Menghitung $t_{\text{terbang}}, H_{\max}, R_{\text{vakum}},$ dan batas asimtot $x_{\max}$. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan menunjukkan besarnya reduksi jangkauan horizontal akibat hambatan udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_{\text{vakum}}=40,77\text{ m}, \qquad H_{\max,0}=10,19\text{ m}, \qquad x_{\max,\text{lin}}=28,28\text{ m}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu terbang vakum $2,88$ s; estimasi jangkauan linier pada waktu itu $R_{\text{est}}=21,59$ m (turun hampir separuh!). Latihan: Jelaskan mengapa sudut optimal turun di bawah $45^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menguatkan intuisi Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan mudah bagi simulasi Python.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $R_{\text{vakum}}$ sebagai perkiraan di udara padat.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Orbit Bumi rendah (400 km)</h3></summary>
  <p><strong>Catatan:</strong> Fokus C: Menghitung $v_c$, periode $T$, dan kecepatan lepas $v_{\text{esc}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi hubungan $v_{\text{esc}} = \sqrt{2}\,v_c$ dengan angka nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Menghitung $v_c$, periode $T$, dan kecepatan lepas $v_{\text{esc}}$. Memvalidasi hubungan $v_{\text{esc}} = \sqrt{2}\,v_c$ dengan angka nyata. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model dua benda Newton memprediksi orbit ISS dengan ketelitian tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$v_c=7.672,6\text{ m/s}, \qquad T=92,41\text{ mnt}, \qquad v_{\text{esc}}=10.850,7\text{ m/s}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kebutuhan tambahan kecepatan dari orbit 400 km untuk lepas dari Bumi adalah $\Delta v = 3.178,1$ m/s. Latihan: Cek ulang apakah $\sqrt{2} \times 7.672,6 = 10.850,7$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis penuh Bab 8–10.</p>
  <h4>Keterkaitan</h4>
  <p>Angka cocok dengan data NASA/ISS aktual.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan jari-jari Bumi 6.371 km pada 400 km.</p>
  </details>

  <details>
  <summary><h3>D. Tabel rekap dimensi dan satuan</h3></summary>
  <p><strong>Catatan:</strong> Fokus D: Menyusun pengecekan satuan seluruh variabel penting Buku 41.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit $b, c, v_t, \tau, GM, h, \varepsilon$.</p>
  <h4>Poin bahasan</h4>
  <p>Menyusun pengecekan satuan seluruh variabel penting Buku 41. Mengaudit $b, c, v_t, \tau, GM, h, \varepsilon$. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi satuan SI mutlak menjaga akurasi perhitungan lintas tiga skala (detik, menit, dan ribuan km).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{SI baku: m, kg, s, N, J}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Semua perhitungan utama di atas memakai m, kg, dan s; konversi ke menit/km hanya dilakukan saat pelaporan akhir. Latihan: Periksa satuan $GM = 3,986\times 10^{14}\text{ m}^3/\text{s}^2$ terhadap $g R_E^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit dimensi akhir seluruh buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah galat faktor $10^3$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur km dan m dalam rumus $\sqrt{GM/r}$.</p>
  </details>

  <details>
  <summary><h3>E. Benang merah seluruh Rumpun 09 (Buku 39–41)</h3></summary>
  <p><strong>Catatan:</strong> Fokus E: Menunjukkan kesatuan pola PD orde satu dan dua pada listrik, termal, kimia, dan gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan RC (39), Pendinginan/Campuran (40), dan Drag Linier (41).</p>
  <h4>Poin bahasan</h4>
  <p>Menunjukkan kesatuan pola PD orde satu dan dua pada listrik, termal, kimia, dan gerak. Membandingkan RC (39), Pendinginan/Campuran (40), dan Drag Linier (41). Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat fenomena berbeda tersebut tunduk pada <strong>satu</strong> persamaan diferensial tunggal $y' + ky = b$!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$y' + k y = b \iff \text{RC} \equiv \text{Newton} \equiv \text{Tangki} \equiv \text{Drag Linier}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan konstanta waktu $\tau=1/k$: $RC$ (listrik), $mc/(hA)$ (termal), $V/r$ (campuran), dan $m/b$ (gerak). Latihan: Sebutkan satu kesamaan lain antara RLC seri (39) dan gerak harmonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Sintesis puncak seluruh Rumpun 09.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun intuisi lintas disiplin yang langgeng.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari tiap bidang seolah rumus matematikanya terpisah total.</p>
  </details>

  <details>
  <summary><h3>F. Penutup dan tuntas Rumpun 09</h3></summary>
  <p><strong>Catatan:</strong> Fokus F: Menutup Buku 41 sekaligus menuntaskan seluruh Rumpun <code>09. Aplikasi Klasik Persamaan Diferensial</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan seluruh daftar periksa verifikasi fisik, matematis, dan numerik terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <p>Menutup Buku 41 sekaligus menuntaskan seluruh Rumpun <code>09. Aplikasi Klasik Persamaan Diferensial</code>. Memastikan seluruh daftar periksa verifikasi fisik, matematis, dan numerik terpenuhi. Rujukan bab: [S1] Ch. 2 &amp; Ch. 8, [S2] Ch. 2.3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan selesainya Buku 39, 40, dan 41, seluruh Cabang <code>09. Persamaan Diferensial</code> kini memasuki garis finis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\text{Buku 39 + Buku 40 + Buku 41} \implies \text{Rumpun 09 Tuntas 100\%}$</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh 3 skenario Buku 41 telah diverifikasi otomatis Python tanpa galat. Latihan: Simpan satu lembar kode RK4 modular untuk menyelesaikan proyek mekanika pilihan Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup tuntas Rumpun 09 Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Siap melangkah ke cabang <code>Probabilitas</code> berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup pemodelan tanpa memverifikasi konsistensi nilai batas.</p>
  </details>

</details>
