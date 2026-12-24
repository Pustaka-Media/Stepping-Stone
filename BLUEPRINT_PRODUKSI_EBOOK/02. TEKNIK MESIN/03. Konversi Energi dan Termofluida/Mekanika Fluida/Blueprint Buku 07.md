<h1>Blueprint Buku 07: Aliran Pipa: Laminar, Transisi, dan Turbulen</h1>

<p><strong>Batas Cakupan:</strong> Buku 07 membahas aliran fluida viskos di dalam pipa dan saluran tertutup: daerah masuk (entrance region) dan panjang masuk hidrodinamik, profil kecepatan laminar parabolik Hagen-Poiseuille, bilangan Reynolds kritis dan transisi, struktur aliran turbulen dan profil kecepatan universal (sublapisan viskos, buffer, log-law), faktor gesekan Darcy (f = 64/Re untuk laminar, Blasius, Colebrook, Swamee-Jain, Haaland, Moody), pengaruh kekasaran pipa relatif, aliran pada saluran non-lingkaran, anulus, dan celah sempit, pengaruh suhu pada viskositas dan jatuh tekanan, serta tiga tipe soal desain pipa lurus. Tidak membahas kehilangan minor katup dan sambungan (Buku 08), aliran eksternal dan lapisan batas (Buku 09), atau jaringan pipa kompleks Hardy-Cross.</p>

<h2>Daftar Rujukan Utama</h2>
<ol>
  <li>White, F. M., & Xue, H. (2021). <em>Fluid Mechanics</em> (ed. ke-9). McGraw-Hill Education. ISBN <code>978-1-260-25831-8</code>. https://www.mheducation.com/highered/product/fluid-mechanics-white.html</li>
  <li>Çengel, Y. A., & Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (ed. ke-4). McGraw-Hill Education. ISBN <code>978-1-259-69653-4</code>. https://www.mheducation.com/highered/product/fluid-mechanics-fundamentals-and-applications-cengel.html</li>
  <li>Gerhart, A. L., Hochstein, J. I., & Gerhart, P. M. (2021). <em>Munson, Young and Okiishi's Fundamentals of Fluid Mechanics</em> (ed. ke-9). John Wiley & Sons. ISBN <code>978-1-119-59811-4</code>. https://www.wiley.com/en-us/shop/general-introductory-mechanical-engineering/munson-young-and-okiishi%27s-fundamentals-of-fluid-mechanics-9th-edition-p-9781119598114</li>
</ol>

<h2>Daftar Bab Buku 07</h2>

<details>
<summary><h2>Bab 1: Karakteristik Dasar Aliran Internal dan Daerah Masuk</h2></summary>
<p><strong>Catatan:</strong> Bab 1 mencakup 6 subbab (A s.d. F) dengan fokus pada Karakteristik Dasar Aliran Internal dan Daerah Masuk: Membedakan sifat fisik aliran terkungkung dinding pipa dari aliran bebas di sekitar benda hingga Menghindari kesalahan fatal tertukar faktor $4$ antara konvensi teknik mesin dan teknik kimia.</p>
<details>
<summary><h3>A. Aliran internal vs eksternal dan batas cakupan Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.A: Membedakan sifat fisik aliran terkungkung dinding pipa dari aliran bebas di sekitar benda. Batas: Tidak membahas aliran eksternal pelat datar atau sayap (Buku 09).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat fisik aliran terkungkung dinding pipa dari aliran bebas di sekitar benda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aliran internal: seluruh penampang dibatasi dinding padat sehingga lapisan batas akhirnya bertemu</li>
    <li>Kecepatan rata-rata penampang $V = Q / A$</li>
    <li>Peran kekekalan massa untuk pipa berpenampang tetap ($V$ konstan sepanjang $x$)</li>
    <li>Peta hubungan Buku 06 (dimensi), Buku 07 (rugi gesek utama), dan Buku 08 (rugi minor)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran internal di dalam pipa, kehilangan energi tekan ($\Delta p$) selalu muncul sepanjang arah aliran akibat gesekan viskos dinding meskipun diameter pipa tetap seragam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q = A V = \frac{\pi D^2}{4} V \Rightarrow V = \frac{4 Q}{\pi D^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir dengan debit $Q = 0,02\,\text{m}^3/\text{s}$ dalam pipa berdiameter dalam $D = 0,10$ m ($A = 7,854 \times 10^{-3}\,\text{m}^2$), sehingga kecepatan rata-rata $V = 0,02 / 0,007854 \approx 2,55$ m/s. Latihan: jika diameter pipa diperkecil menjadi setengahnya ($0,05$ m) pada debit sama, bagaimana kecepatan rata-ratanya? Jawaban: naik $4$ kali lipat menjadi $10,2$ m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran eksternal pelat datar atau sayap (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan langsung gugus tak berdimensi Buku 06. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter luar pipa (OD) nominal alih-alih diameter dalam aktual (ID) saat menghitung $A$ dan $V$.</p>
</details>
<details>
<summary><h3>B. Kecepatan rata-rata, profil kecepatan, dan faktor koreksi energi kinetik ($\alpha$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.B: Menjelaskan mengapa suku energi kinetik pada persamaan energi memerlukan faktor koreksi $\alpha$. Batas: Tidak membahas faktor koreksi momentum $\beta$ secara mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa suku energi kinetik pada persamaan energi memerlukan faktor koreksi $\alpha$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $V_{\text{avg}} = \frac{1}{A} \int_A u(r)\,dA$</li>
    <li>Definisi faktor koreksi energi kinetik $\alpha = \frac{1}{A} \int_A (u/V)^3\,dA$</li>
    <li>Nilai $\alpha = 2,0$ untuk aliran laminar parabolik penuh</li>
    <li>Nilai $\alpha \approx 1,04\text{--}1,11$ untuk aliran turbulen penuh (sering diambil $1,0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kecepatan fluida di dinding nol (no-slip) dan maksimum di sumbu pipa, energi kinetik rata-rata aktual lebih besar dari $\frac{1}{2} V_{\text{avg}}^2$, terutama pada aliran laminar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan energi: $\frac{p_1}{\rho g} + \alpha_1 \frac{V_1^2}{2g} + z_1 = \frac{p_2}{\rho g} + \alpha_2 \frac{V_2^2}{2g} + z_2 + h_L$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk aliran laminar di pipa dengan $V = 1,0$ m/s, head kecepatan terkoreksi adalah $\alpha V^2/(2g) = 2,0(1^2)/(2 \cdot 9,81) = 0,102$ m (dua kali lipat nilai naive $0,051$ m). Latihan: mengapa pada pipa turbulen panjang berdiameter konstan pengaruh $\alpha$ sering hilang? Jawaban: karena $\alpha_1 = \alpha_2$ dan $V_1 = V_2$ sehingga kedua suku saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas faktor koreksi momentum $\beta$ secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada neraca energi pipa lurus Bab 7-15. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $\alpha = 1,0$ pada perhitungan pipa pendek atau sambungan berkecepatan tinggi dengan aliran laminar.</p>
</details>
<details>
<summary><h3>C. Daerah masuk hidrodinamik (entrance region) dan berkembang penuh</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.C: Membedakan zona pertumbuhan lapisan batas di dekat mulut pipa dari aliran berkembang penuh. Batas: Tidak membahas daerah masuk termal (thermal entrance length).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan zona pertumbuhan lapisan batas di dekat mulut pipa dari aliran berkembang penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebal lapisan batas $\delta$ tumbuh dari $0$ di mulut masuk hingga bertemu di $r = 0$</li>
    <li>Di daerah berkembang penuh, profil kecepatan $u(r)$ tidak berubah lagi terhadap $x$</li>
    <li>Tegangan geser dinding $\tau_w$ lebih besar di daerah masuk sehingga gradien tekanan lebih curam</li>
    <li>Ciri berkembang penuh: $\partial u / \partial x = 0$ dan $dp/dx = \text{konstan}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama profil kecepatan masih berubah sepanjang sumbu pipa, aliran berada di daerah masuk; begitu kedua sisi lapisan batas menyatu di garis tengah, aliran disebut berkembang penuh secara hidrodinamik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat aliran berkembang penuh: $\frac{\partial u(r, x)}{\partial x} = 0$, sehingga $\frac{dp}{dx} = \text{konstan}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pipa berdiameter $D = 0,05$ m, gradien tekanan di $5$ cm pertama dekat tangki jauh lebih curam daripada $1$ meter di tengah pipa karena percepatan inti aliran. Latihan: mengapa tekanan tetap turun di daerah berkembang penuh walau kecepatan rata-rata $V$ konstan? Jawaban: energi tekanan habis dipakai melawan gaya gesekan viskos dinding.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas daerah masuk termal (thermal entrance length).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemilihan panjang minimum uji laboratorium Bab 4. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap profil kecepatan langsung berbentuk parabolik sempurna tepat di mulut pipa ($x = 0$).</p>
</details>
<details>
<summary><h3>D. Rumus panjang masuk hidrodinamik ($L_h$) laminar dan turbulen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.D: Menghitung jarak $L_h$ yang dibutuhkan agar aliran menjadi berkembang penuh. Batas: Tidak membahas rumus empiris rugi tekan daerah masuk Churchill penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak $L_h$ yang dibutuhkan agar aliran menjadi berkembang penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang masuk laminar: $L_{h,\text{lam}} / D \approx 0,05 Re_D$ (sebagian buku memakai $0,06 Re_D$)</li>
    <li>Panjang masuk turbulen: $L_{h,\text{turb}} / D \approx 4,4 Re_D^{1/6}$ atau aturan praktis $10 D$</li>
    <li>Perbandingan drastis: pada $Re = 2000$, laminar butuh $100 D$!</li>
    <li>Kapan efek daerah masuk boleh diabaikan ($L \gg L_h$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran turbulen mengalami pencampuran momentum jauh lebih kuat sehingga berkembang penuh jauh lebih cepat ($10 D\text{--}25 D$) dibandingkan aliran laminar yang bisa memanjang hingga $100 D$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{h,\text{lam}} \approx 0,05 Re_D D$; $L_{h,\text{turb}} \approx 10 D$ (praktis).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak mengalir laminar ($Re = 2000$) dalam pipa $D = 0,04$ m. Panjang masuknya mencapai $L_h = 0,05(2000)(0,04) = 4,0$ m. Untuk air turbulen pada $Re = 10^5$ di pipa sama, $L_h \approx 4,4(10^5)^{1/6}(0,04) \approx 1,2$ m ($30 D$). Latihan: jika panjang pipa air turbulen hanya $0,4$ m ($10 D$), apakah sudah berkembang penuh? Jawaban: baru mendekati batas minimum praktis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus empiris rugi tekan daerah masuk Churchill penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk menentukan lokasi sensor aliran Bab 3. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $0,05 Re D$ pada aliran turbulen $Re = 10^5$, yang akan menghasilkan nilai absurd $5000 D$.</p>
</details>
<details>
<summary><h3>E. Definisi tegangan geser dinding ($\tau_w$) dan hubungannya ke jatuh tekanan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.E: Menurunkan keseimbangan gaya silinder fluida pada pipa horizontal untuk mengaitkan $\Delta p$ dan $\tau_w$. Batas: Tidak mencakup aliran transien water hammer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan keseimbangan gaya silinder fluida pada pipa horizontal untuk mengaitkan $\Delta p$ dan $\tau_w$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaya tekanan pada penampang: $\Delta p \cdot (\pi D^2 / 4)$</li>
    <li>Gaya geser dinding pada selimut: $\tau_w \cdot (\pi D L)$</li>
    <li>Keseimbangan gaya tunak: $\tau_w = \frac{\Delta p D}{4 L}$</li>
    <li>Berlaku universal baik untuk aliran laminar maupun turbulen!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan linear antara jatuh tekanan sepanjang pipa dan tegangan geser dinding murni berasal dari keseimbangan gaya Newton dan tidak bergantung pada apakah aliran laminar atau turbulen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\tau_w = \frac{D}{4}\left(-\frac{dp}{dx}\right) = \frac{\Delta p D}{4 L} = f \frac{\rho V^2}{8}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pipa $D = 0,10$ m sepanjang $L = 50$ m diukur jatuh tekanan $\Delta p = 10$ kPa. Tegangan geser dinding adalah $\tau_w = 10000(0,10)/(4 \cdot 50) = 5,0$ Pa. Latihan: bila jatuh tekanan sama tetapi pipa diperpanjang dua kali menjadi $100$ m, berapa $\tau_w$? Jawaban: turun menjadi $2,5$ Pa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aliran transien water hammer.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan langsung persamaan Darcy-Weisbach dan kecepatan gesek $u^{\ast}$ Bab 4. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $4$ pada penyebut ketika menghitung $\tau_w$ dari $\Delta p D / L$.</p>
</details>
<details>
<summary><h3>F. Peta notasi Buku 07: faktor Darcy ($f$) vs Fanning ($C_f$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 1.F: Menghindari kesalahan fatal tertukar faktor $4$ antara konvensi teknik mesin dan teknik kimia. Batas: Tidak membahas korelasi rugi gesek aliran dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan fatal tertukar faktor $4$ antara konvensi teknik mesin dan teknik kimia.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor gesekan Darcy (Moody): $f = 4 C_f = 64/Re$ (laminar)</li>
    <li>Faktor gesekan Fanning: $C_f = \tau_w / (\frac{1}{2}\rho V^2) = 16/Re$ (laminar)</li>
    <li>Persamaan Darcy-Weisbach memakai $f$ (tanpa angka 4 tambahan)</li>
    <li>Buku 07 selalu memakai faktor gesekan Darcy $f$ secara konsisten</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling umum saat membandingkan literatur teknik mesin dan teknik kimia adalah tertukar antara $f$ (Darcy) dan $C_f$ (Fanning) yang berbeda tepat faktor $4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f = 4 C_f$; $h_f = f \frac{L}{D} \frac{V^2}{2g} = 4 C_f \frac{L}{D} \frac{V^2}{2g}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah manual teknik kimia mencantumkan $C_f = 0,005$ untuk pipa turbulen, maka nilai faktor Darcy yang dimasukkan ke diagram Moody atau persamaan Darcy-Weisbach adalah $f = 4 \times 0,005 = 0,020$. Latihan: pada $Re = 1000$, berapa nilai $f$ (Darcy) dan $C_f$ (Fanning)? Jawaban: $f = 0,064$ dan $C_f = 0,016$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi rugi gesek aliran dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan notasi tunggal seluruh Buku 07. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka $C_f = 16/Re$ langsung ke rumus $h_f = f (L/D)(V^2/2g)$.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Aliran Laminar dalam Pipa: Hagen-Poiseuille</h2></summary>
<p><strong>Catatan:</strong> Bab 2 mencakup 5 subbab (A s.d. E) dengan fokus pada Aliran Laminar dalam Pipa: Hagen-Poiseuille: Menurunkan distribusi kecepatan laminar berkembang penuh dari keseimbangan gaya cincin fluida hingga Menghitung kebutuhan daya poros pompa untuk mengatasi gesekan pipa laminar.</p>
<details>
<summary><h3>A. Penurunan profil kecepatan parabolik $u(r)$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.A: Menurunkan distribusi kecepatan laminar berkembang penuh dari keseimbangan gaya cincin fluida. Batas: Tidak berlaku di daerah masuk atau saat $Re > 2300$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan distribusi kecepatan laminar berkembang penuh dari keseimbangan gaya cincin fluida.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum viskositas Newton silinder: $\tau = -\mu \frac{du}{dr}$</li>
    <li>Distribusi tegangan geser linear: $\tau(r) = \frac{r}{2}\left(-\frac{dp}{dx}\right)$</li>
    <li>Integrasi dengan kondisi batas no-slip $u(R) = 0$</li>
    <li>Profil kecepatan akhir: $u(r) = u_{\max}\left(1 - \frac{r^2}{R^2}\right)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran laminar yang tenang, fluida meluncur dalam lapisan-lapisan silinder konsentris sehingga profil kecepatannya membentuk parabola simetris sempurna terhadap sumbu pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u(r) = \frac{R^2}{4\mu}\left(-\frac{dp}{dx}\right)\left(1 - \frac{r^2}{R^2}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kecepatan maksimum di tengah pipa ($r = 0$) adalah $u_{\max} = 2,0$ m/s, maka pada setengah jari-jari ($r = 0,5 R$), kecepatannya adalah $u = 2,0(1 - 0,25) = 1,5$ m/s. Latihan: di jari-jari berapa kecepatan tepat sama dengan kecepatan rata-rata $V = 0,5 u_{\max}$? Jawaban: $1 - (r/R)^2 = 0,5 \Rightarrow r/R = 1/\sqrt{2} \approx 0,707$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku di daerah masuk atau saat $Re > 2300$.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari debit Hagen-Poiseuille Bab 2.B. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengintegrasikan $\tau = -\mu du/dr$ sehingga menghasilkan kecepatan negatif di tengah pipa.</p>
</details>
<details>
<summary><h3>B. Hubungan $u_{\max} = 2 V$ dan debit Hagen-Poiseuille</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.B: Mengintegrasikan profil parabolik untuk menghitung debit $Q$ dan jatuh tekanan laminar. Batas: Hanya sah untuk fluida Newton, tak kompresibel, laminar berkembang penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan profil parabolik untuk menghitung debit $Q$ dan jatuh tekanan laminar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi $Q = \int_0^R u(r) (2\pi r\,dr) = \frac{\pi R^4 \Delta p}{8\mu L} = \frac{\pi D^4 \Delta p}{128\mu L}$</li>
    <li>Perbandingan $V = Q/(\pi R^2) = u_{\max} / 2$</li>
    <li>Kepekaan luar biasa terhadap diameter: $Q \propto D^4$!</li>
    <li>Dampak penyumbatan tipis pada pembuluh darah atau pipa kapiler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Hagen-Poiseuille menunjukkan bahwa memperkecil diameter pipa laminar menjadi setengahnya menuntut kenaikan beda tekanan sebesar $16$ kali lipat agar debit tetap sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q = \frac{\pi D^4 \Delta p}{128 \mu L}$; $\Delta p = \frac{128 \mu L Q}{\pi D^4} = \frac{32 \mu L V}{D^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak ($\mu = 0,1\,\text{Pa}\cdot\text{s}$) mengalir laminar dengan $V = 1,0$ m/s di pipa $D = 0,02$ m sepanjang $L = 10$ m. Jatuh tekanannya adalah $\Delta p = 32(0,1)(10)(1,0)/(0,02^2) = 80.000$ Pa ($80$ kPa). Latihan: jika diameter tersumbat menjadi $0,01$ m pada debit sama, berapa jatuh tekanan baru? Jawaban: $80 \times 2^4 = 1280$ kPa!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk fluida Newton, tak kompresibel, laminar berkembang penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan $f = 64/Re$ di Bab 2.C. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $D^2$ alih-alih $D^4$ ketika membandingkan dua diameter pipa pada debit laminar tetap.</p>
</details>
<details>
<summary><h3>C. Penurunan faktor gesekan Darcy laminar $f = 64 / Re$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.C: Menyatukan persamaan Hagen-Poiseuille dengan persamaan Darcy-Weisbach. Batas: Tidak berlaku untuk pipa non-lingkaran (konstanta 64 berubah, lihat Bab 8).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan persamaan Hagen-Poiseuille dengan persamaan Darcy-Weisbach.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Samakan $\Delta p = \frac{32 \mu L V}{D^2}$ dengan $\Delta p = f \frac{L}{D} \frac{\rho V^2}{2}$</li>
    <li>Penyederhanaan menghasilkan $f = \frac{64 \mu}{\rho V D} = \frac{64}{Re_D}$</li>
    <li>Fakta penting: pada laminar, $f$ <strong>tidak bergantung</strong> pada kekasaran permukaan $\varepsilon/D$!</li>
    <li>Alasan fisis: lapisan fluida dekat dinding tenang dan menutup tonjolan mikro</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakbergantungan faktor gesekan laminar terhadap kekasaran dinding menjelaskan mengapa pipa besi kasar dan pipa kaca halus memiliki jatuh tekanan persis sama selama $Re < 2300$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f = \frac{64}{Re_D}$ (untuk pipa lingkaran penuh, $Re_D < 2300$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada aliran minyak $Re_D = 800$, faktor gesekan Darcy adalah $f = 64/800 = 0,080$. Latihan: apakah memoles dinding dalam pipa laminar akan menghemat daya pompa? Jawaban: tidak, selama kekasaran tidak menyempitkan diameter dalam secara berarti.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk pipa non-lingkaran (konstanta 64 berubah, lihat Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Garis miring paling kiri pada diagram Moody Bab 6. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mencari kurva $\varepsilon/D$ di diagram Moody untuk aliran dengan $Re < 2300$.</p>
</details>
<details>
<summary><h3>D. Pengaruh kemiringan pipa dan gravitasi pada aliran laminar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.D: Menyertakan perbedaan ketinggian ($z_1 - z_2$) dalam perhitungan jatuh tekanan dan arah aliran. Batas: Tidak mencakup aliran siphon dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyertakan perbedaan ketinggian ($z_1 - z_2$) dalam perhitungan jatuh tekanan dan arah aliran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggantian tekanan statis $p$ dengan tekanan piezometrik $p + \rho g z$</li>
    <li>Bentuk umum: $\Delta(p + \rho g z) = \frac{128 \mu L Q}{\pi D^4}$</li>
    <li>Aliran akibat gravitasi murni ($p_1 = p_2$) pada pipa miring bersudut $\theta$</li>
    <li>Menentukan arah aliran selalu dari nilai $(p + \rho g z)$ tinggi ke rendah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluida dapat mengalir naik melawan gravitasi selama penurunan tekanan statisnya lebih besar daripada kenaikan tekanan hidrostatik $\rho g \Delta z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q = \frac{\pi D^4}{128 \mu L} [(p_1 - p_2) + \rho g (z_1 - z_2)]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air dalam pipa miring sepanjang $L = 10$ m naik $\Delta z = 2$ m. Agar aliran tetap bergerak ke atas, beda tekanan $(p_1 - p_2)$ harus melebihi $\rho g \Delta z = 998(9,81)(2) \approx 19,58$ kPa. Latihan: jika $(p_1 - p_2) = 15$ kPa, ke mana arah aliran? Jawaban: ke bawah (dari titik 2 ke titik 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aliran siphon dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2.B untuk pipa miring nyata. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan arah aliran hanya dengan membandingkan $p_1$ dan $p_2$ tanpa memasukkan $\rho g z$.</p>
</details>
<details>
<summary><h3>E. Daya pompa teoritis dan efisiensi mekanik pada aliran laminar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 2.E: Menghitung kebutuhan daya poros pompa untuk mengatasi gesekan pipa laminar. Batas: Tidak mencakup kerugian minor fitting (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan daya poros pompa untuk mengatasi gesekan pipa laminar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya hidraulik: $P_h = Q \Delta p = \rho g Q h_f$</li>
    <li>Daya poros pompa: $P_{\text{shaft}} = P_h / \eta_p$</li>
    <li>Peningkatan daya secara kuadrat terhadap debit: $P_h \propto Q^2$ (laminar)</li>
    <li>Perbandingan terhadap turbulen ($P_h \propto Q^{2,75\text{--}3}$!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran laminar, kenaikan debit sebesar $2$ kali lipat menaikkan daya pompa menjadi $4$ kali lipat; jauh lebih hemat dibandingkan turbulen yang naik hingga hampir $8$ kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{pompa}} = \frac{Q \Delta p}{\eta_p} = \frac{128 \mu L Q^2}{\pi D^4 \eta_p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memompa minyak laminar $Q = 0,001\,\text{m}^3/\text{s}$ dengan $\Delta p = 80$ kPa memakai pompa ber-efisiensi $\eta_p = 0,80$ memerlukan daya poros $P = (0,001 \times 80000)/0,80 = 100$ W. Latihan: bila debit dinaikkan $3$ kali pada aliran laminar, berapa daya poros baru? Jawaban: $100 \times 3^2 = 900$ W.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kerugian minor fitting (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan perhitungan daya sistem pipa. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi daya hidraulik dengan efisiensi pompa $\eta_p$ saat memilih rating motor listrik.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Bilangan Reynolds Kritis dan Rezim Transisi</h2></summary>
<p><strong>Catatan:</strong> Bab 3 mencakup 5 subbab (A s.d. E) dengan fokus pada Bilangan Reynolds Kritis dan Rezim Transisi: Memahami bukti visual perubahan aliran tenang menjadi kacau melalui injeksi zat warna hingga Melatih pengecekan ulang $Re$ setiap kali laju aliran atau fluida diubah.</p>
<details>
<summary><h3>A. Eksperimen klasik Osborne Reynolds (1883)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.A: Memahami bukti visual perubahan aliran tenang menjadi kacau melalui injeksi zat warna. Batas: Tidak membahas teori stabilitas hidrodinamik linier Orr-Sommerfeld.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami bukti visual perubahan aliran tenang menjadi kacau melalui injeksi zat warna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peralatan tangki tenang, pipa kaca, katup pengatur, dan jarum injeksi tinta</li>
    <li>Benang tinta lurus sempurna (laminar) pada kecepatan rendah</li>
    <li>Benang tinta bergelombang dan pecah sesekali (transisi)</li>
    <li>Tinta tercampur memenuhi seluruh pipa secara acak (turbulen)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen sederhana Osborne Reynolds membuktikan bahwa transisi bukan dikendalikan oleh kecepatan semata, melainkan oleh kombinasi tak berdimensi $Re_D = \rho V D / \mu$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re_D = \frac{\rho V D}{\mu} = \frac{V D}{\nu}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada eksperimen pipa kaca $D = 0,02$ m dengan air suhu $20\,^\circ$C ($\nu = 1,004 \times 10^{-6}\,\text{m}^2/\text{s}$), transisi mulai tampak pada kecepatan sekitar $V = 2300 \times 1,004\times 10^{-6} / 0,02 \approx 0,115$ m/s! Latihan: berapa kecepatan transisi bila air diganti minyak ($\nu = 5 \times 10^{-5}\,\text{m}^2/\text{s}$)? Jawaban: $50\times$ lebih cepat, yakni $\approx 5,75$ m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori stabilitas hidrodinamik linier Orr-Sommerfeld.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 5 dengan aliran pipa. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aliran air pelan di pipa rumah sudah pasti laminar (nyatanya keran rumah sering $Re > 5000$!).</p>
</details>
<details>
<summary><h3>B. Ambang batas laminar, transisi, dan turbulen pipa standar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.B: Menggunakan nilai standar teknik untuk menentukan rezim aliran dalam perancangan pipa. Batas: Tidak membahas transisi khusus pada pipa berbelok tajam (bilangan Dean).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan nilai standar teknik untuk menentukan rezim aliran dalam perancangan pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laminar: $Re_D < 2300$ (sebagian buku lama menyebut $2000$ atau $2100$)</li>
    <li>Transisi: $2300 \le Re_D \le 4000$</li>
    <li>Turbulen: $Re_D > 4000$</li>
    <li>Alasan batas atas transisi tidak pernah tajam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam perancangan pipa praktis, zona $2300\text{--}4000$ dianggap tidak menentu karena aliran dapat berpindah-pindah secara intermiten antara laminar dan turbulen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi teknik baku: $Re < 2300$ laminar; $2300\text{--}4000$ transisi; $Re > 4000$ turbulen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air ($\nu = 10^{-6}\,\text{m}^2/\text{s}$) mengalir $V = 0,15$ m/s di pipa $D = 0,02$ m memiliki $Re = 3000$ (zona transisi). Latihan: untuk tujuan desain konservatif (menjamin pompa cukup kuat), apakah desainer sebaiknya memakai $f$ laminar atau $f$ turbulen pada $Re = 3000$? Jawaban: selalu pakai $f$ turbulen yang lebih tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi khusus pada pipa berbelok tajam (bilangan Dean).</p>
  <h4>Keterkaitan</h4>
  <p>Acuan utama pemilihan persamaan pada Bab 5-6. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik garis lurus tajam di $Re = 2300$ seolah-olah sifat aliran berubah dalam satu angka eksak.</p>
</details>
<details>
<summary><h3>C. Faktor pemicu yang menggeser titik transisi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.C: Menjelaskan mengapa getaran, mulut pipa tajam, dan kekasaran mempercepat timbulnya turbulensi. Batas: Tidak membahas perancangan peredam aliran khusus (flow conditioner).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa getaran, mulut pipa tajam, dan kekasaran mempercepat timbulnya turbulensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gangguan di saluran masuk (sudut tajam vs mulut lonceng halus)</li>
    <li>Getaran mekanis pompa atau struktur pipa</li>
    <li>Kekasaran dinding dalam pipa</li>
    <li>Bukti laboratorium: aliran laminar dapat dipertahankan hingga $Re > 40.000$ di lingkungan sangat tenang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $Re \approx 2300$ adalah batas bawah stabilitas di instalasi industri nyata yang penuh getaran dan katup; dengan isolasi ekstrem, laminar bisa bertahan jauh di atas itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sensitivitas: gangguan besar $\Rightarrow Re_{\text{crit}} \approx 2000\text{--}2300$; gangguan nol $\Rightarrow Re_{\text{crit}}$ dapat mencapai $> 10^4$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika mulut pipa masuk berupa tepi tajam tanpa pembulatan, pusaran langsung terbentuk dan menjatuhkan $Re_{\text{crit}}$ ke sekitar $2000$. Latihan: mengapa desainer pipa tetap memakai ambang $2300$ meski laboratorium bisa mencapai $40.000$? Jawaban: karena sistem pipa nyata di pabrik selalu memiliki sambungan, siku, dan getaran pompa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan peredam aliran khusus (flow conditioner).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.A dan 3.B. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berharap aliran laminar akan bertahan di $Re = 10.000$ hanya karena pipa baru sangat halus.</p>
</details>
<details>
<summary><h3>D. Ketidakpastian jatuh tekanan di zona transisi ($2300\text{--}4000$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.D: Menjelaskan mengapa daerah transisi dihindari dalam desain pipa industri dan instrumen ukur debit. Batas: Tidak membahas persamaan transisi Churchill secara rinci (disinggung di Bab 5.E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa daerah transisi dihindari dalam desain pipa industri dan instrumen ukur debit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lompatan faktor gesekan $f$ dari $\approx 0,028$ (laminar $Re=2300$) ke $\approx 0,040$ (turbulen $Re=4000$)</li>
    <li>Osilasi intermiten (puff/slug) memicu fluktuasi tekanan</li>
    <li>Kesulitan kalibrasi meter aliran di daerah transisi</li>
    <li>Strategi desain: ubah diameter $D$ agar $Re$ keluar dari zona $2300\text{--}4000$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada zona transisi, nilai $f$ dapat melompat $40\%$ secara tidak terduga sehingga pompa bisa mengalami fluktuasi arus dan sensor tekanan menjadi berisik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan di $Re = 2300$: $f_{\text{lam}} = 64/2300 = 0,0278$ vs $f_{\text{turb,halus}}(Re=4000) \approx 0,0399$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah jalur oli pelumas kebetulan bekerja pada $Re = 3100$. Saat suhu ruang turun $5\,^\circ$C di malam hari, viskositas naik sehingga aliran kembali ke laminar ($Re = 2100$) dan tekanan tiba-tiba berubah tajam! Latihan: mengapa hal ini merugikan kontrol debit otomatis? Jawaban: karakteristik penguatan proses berubah drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan transisi Churchill secara rinci (disinggung di Bab 5.E).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan pengaruh suhu Bab 9. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pipa permanen tepat di tengah zona transisi ($Re = 3000$).</p>
</details>
<details>
<summary><h3>E. Contoh perhitungan cepat perpindahan rezim saat debit berubah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 3.E: Melatih pengecekan ulang $Re$ setiap kali laju aliran atau fluida diubah. Batas: Tidak membahas kontrol PID kecepatan pompa (Buku 74).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pengecekan ulang $Re$ setiap kali laju aliran atau fluida diubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan debit $2\times$ menaikkan $Re$ menjadi $2\times$ lipat</li>
    <li>Pengecekan batas laminar sebelum memakai $Q \propto \Delta p$</li>
    <li>Contoh transisi pompa berkecepatan variabel (VFD)</li>
    <li>Verifikasi perpindahan kurva jatuh tekanan $\Delta p$ vs $Q$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat sebuah sistem pipa memakai VFD (Variable Frequency Drive) untuk mengatur debit dari $10\%$ hingga $100\%$, aliran dapat berpindah dari laminar ke turbulen di tengah rentang kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re_2 = Re_1 \cdot (Q_2 / Q_1)$ pada fluida dan diameter tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cairan di pipa $D = 0,05$ m memiliki $Re = 1800$ saat debit $Q = 10$ L/menit. Jika debit dinaikkan menjadi $30$ L/menit, maka $Re = 1800 \times 3 = 5400$ (kini turbulen!). Latihan: jika sebelumnya pada $Q = 10$ L/menit jatuh tekanannya $5$ kPa, apakah pada $30$ L/menit hanya $15$ kPa? Jawaban: jauh lebih besar dari $15$ kPa karena aliran sudah berubah turbulen!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol PID kecepatan pompa (Buku 74).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan masuk ke struktur turbulen Bab 4. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan jatuh tekanan laminar secara linier saat debit dinaikkan melewati $Re = 2300$.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Struktur Aliran Turbulen dan Profil Kecepatan Universal</h2></summary>
<p><strong>Catatan:</strong> Bab 4 mencakup 5 subbab (A s.d. E) dengan fokus pada Struktur Aliran Turbulen dan Profil Kecepatan Universal: Memahami cara memodelkan aliran turbulen yang kacau melalui perataan waktu hingga Menjelaskan secara fisik kapan pipa mulai terasa 'kasar' secara hidrodinamik.</p>
<details>
<summary><h3>A. Dekomposisi Reynolds: kecepatan rata-rata dan fluktuasi acak</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.A: Memahami cara memodelkan aliran turbulen yang kacau melalui perataan waktu. Batas: Tidak membahas model turbulensi $k$-$\varepsilon$ atau LES (Buku 12).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami cara memodelkan aliran turbulen yang kacau melalui perataan waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi $u(t) = \bar{u} + u'(t)$ dengan rata-rata fluktuasi $\overline{u'} = 0$</li>
    <li>Tegangan geser total: $\tau = \tau_{\text{lam}} + \tau_{\text{turb}} = \mu \frac{d\bar{u}}{dy} - \rho \overline{u' v'}$</li>
    <li>Arti fisik tegangan Reynolds ($-\rho \overline{u' v'}$): transfer momentum oleh pusaran (eddies)</li>
    <li>Alasan pencampuran turbulen menaikkan gesekan dinding jauh di atas laminar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam aliran turbulen, gumpalan fluida (eddy) terus-menerus bertukar tempat antar lapisan sehingga membawa momentum cepat dari tengah pipa mendekat ke dinding dan memicu gradien kecepatan sangat curam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u(t) = \bar{u} + u'(t)$; $\tau_{\text{turb}} = -\rho \overline{u' v'}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila nilai sesaat $u(t)$ berfluktuasi antara $1,8$ dan $2,2$ m/s secara simetris, maka $\bar{u} = 2,0$ m/s dan $u'$ berosilasi sekitar $\pm 0,2$ m/s. Meskipun rata-rata $u'$ nol, rata-rata perkalian $u' v'$ <strong>tidak nol</strong> sehingga menghasilkan tegangan geser tambahan besar! Latihan: mengapa viskositas pusaran $\mu_t$ bukan sifat fluida murni? Jawaban: karena bergantung pada keadaan aliran (kecepatan dan geometri), bukan hanya molekul fluida.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model turbulensi $k$-$\varepsilon$ atau LES (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar fisika profil universal Bab 4.B-4.D. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena $\overline{u'} = 0$ maka tegangan Reynolds juga bernilai nol.</p>
</details>
<details>
<summary><h3>B. Kecepatan gesek ($u^{\ast}$) dan koordinat dinding tak berdimensi ($y^+, u^+$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.B: Menormalkan jarak dari dinding dan kecepatan rata-rata memakai tegangan geser dinding $\tau_w$. Batas: Tidak membahas skala Kolmogorov pusaran terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menormalkan jarak dari dinding dan kecepatan rata-rata memakai tegangan geser dinding $\tau_w$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kecepatan gesek: $u^{\ast} = \sqrt{\tau_w / \rho}$ (satuan m/s)</li>
    <li>Jarak dinding tak berdimensi: $y^+ = y u^{\ast} / \nu$</li>
    <li>Kecepatan tak berdimensi: $u^+ = \bar{u} / u^{\ast}$</li>
    <li>Makna fisik $y^+$: bilangan Reynolds lokal berbasis jarak dari dinding</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat $(y^+, u^+)$ menyatukan seluruh profil kecepatan aliran turbulen dari berbagai pipa dan fluida ke dalam satu kurva universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u^{\ast} = \sqrt{\frac{\tau_w}{\rho}}$; $y^+ = \frac{y u^{\ast}}{\nu}$; $u^+ = \frac{\bar{u}}{u^{\ast}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air ($\rho = 1000, \nu = 10^{-6}$) mengalir dengan $\tau_w = 4,0$ Pa. Maka $u^{\ast} = \sqrt{4/1000} \approx 0,0632$ m/s. Pada jarak $y = 0,1$ mm dari dinding, $y^+ = 0,0001(0,0632)/10^{-6} = 6,32$. Latihan: apakah $u^{\ast}$ adalah kecepatan nyata yang dapat diukur dengan tabung Pitot? Jawaban: tidak, ia adalah skala kecepatan matematis berbasis tegangan geser dinding.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skala Kolmogorov pusaran terkecil.</p>
  <h4>Keterkaitan</h4>
  <p>Wajib dikuasai untuk membaca hukum dinding Bab 4.C-4.D. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur $y$ dari pusat pipa ($r = 0$) alih-alih dari dinding pipa ($y = R - r$).</p>
</details>
<details>
<summary><h3>C. Tiga lapisan dekat dinding: viskos, buffer, dan logaritmik</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.C: Memetakan rentang $y^+$ dan persamaan profil kecepatan pada tiap lapisan. Batas: Tidak membahas koreksi wake Coles di pusat pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan rentang $y^+$ dan persamaan profil kecepatan pada tiap lapisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sublapisan viskos ($0 \le y^+ \le 5$): profil linier $u^+ = y^+$</li>
    <li>Lapisan penyangga / buffer ($5 < y^+ < 30$): peralihan viskos dan turbulen</li>
    <li>Lapisan logaritmik / log-law ($y^+ \ge 30$): $u^+ = \frac{1}{\kappa} \ln y^+ + B$ ($\kappa \approx 0,41, B \approx 5,0$)</li>
    <li>Kaitan ketebalan sublapisan viskos dengan kekasaran pipa $\varepsilon$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bahkan pada pipa yang sangat turbulen, tepat di dinding terdapat lapisan super tipis bernama sublapisan viskos di mana fluktuasi pusaran padam dan gesekan kembali dikuasai viskositas murni.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Log-law (pipa halus): $u^+ = 2,44 \ln y^+ + 5,0$ (atau $\kappa = 0,41, B = 5,0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $y^+ = 100$, kecepatan tak berdimensi adalah $u^+ = 2,44 \ln(100) + 5,0 \approx 11,24 + 5,0 = 16,24$. Jika $u^{\ast} = 0,0632$ m/s, maka kecepatan rata-rata lokal $\bar{u} = 16,24 \times 0,0632 \approx 1,03$ m/s. Latihan: berapa tebal fisik sublapisan viskos ($y^+ = 5$) untuk contoh tersebut? Jawaban: $y = 5 \times 10^{-6} / 0,0632 \approx 0,079$ mm (sangat tipis!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi wake Coles di pusat pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai menjelaskan pipa halus vs kasar di Bab 6. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $u^+ = y^+$ untuk menghitung kecepatan pada $y^+ = 50$.</p>
</details>
<details>
<summary><h3>D. Profil kecepatan hukum pangkat (power-law profile) praktis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.D: Menggunakan pendekatan sederhana $u/u_{\max} = (1 - r/R)^{1/n}$ untuk estimasi cepat. Batas: Tidak akurat tepat di dinding ($du/dr \rightarrow \infty$ secara matematis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pendekatan sederhana $u/u_{\max} = (1 - r/R)^{1/n}$ untuk estimasi cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan empiris: $\frac{\bar{u}}{u_{\max}} = \left(1 - \frac{r}{R}\right)^{1/n}$</li>
    <li>Nilai tipikal $n = 7$ (hukum sepertujuh) untuk $Re \approx 10^5$</li>
    <li>Rasio kecepatan rata-rata terhadap maksimum: $V / u_{\max} = \frac{2 n^2}{(n+1)(2n+1)}$ (sekitar $0,82$ untuk $n=7$)</li>
    <li>Perbandingan profil tumpul turbulen vs parabolik runcing laminar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Profil turbulen jauh lebih tumpul (datar di tengah dan curam dekat dinding) dibanding parabola laminar, sehingga kecepatan rata-rata turbulen bernilai sekitar $82\%$ dari kecepatan maksimum sumbu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $n = 7$: $\frac{V}{u_{\max}} = \frac{2(49)}{(8)(15)} = \frac{98}{120} \approx 0,817$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sensor Pitot di sumbu pipa turbulen ($n = 7$) membaca $u_{\max} = 3,0$ m/s, maka kecepatan rata-rata diperkirakan $V \approx 0,817 \times 3,0 = 2,45$ m/s. Latihan: bandingkan dengan aliran laminar pada $u_{\max} = 3,0$ m/s! Jawaban: pada laminar $V = 0,5 \times 3,0 = 1,50$ m/s (jauh lebih kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak akurat tepat di dinding ($du/dr \rightarrow \infty$ secara matematis).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa $\alpha_{\text{turb}} \approx 1,06$ jauh lebih kecil daripada $\alpha_{\text{lam}} = 2,0$. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan pembacaan tabung Pitot di sumbu pipa turbulen dengan $0,5$.</p>
</details>
<details>
<summary><h3>E. Efek kekasaran dinding terhadap sublapisan viskos ($\varepsilon^+$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 4.E: Menjelaskan secara fisik kapan pipa mulai terasa 'kasar' secara hidrodinamik. Batas: Tidak membahas pemodelan korosi dan kerak pipa tua secara kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara fisik kapan pipa mulai terasa 'kasar' secara hidrodinamik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekasaran tak berdimensi: $\varepsilon^+ = \varepsilon u^{\ast} / \nu$</li>
    <li>Hidraulik halus ($\varepsilon^+ < 5$): tonjolan terkubur di dalam sublapisan viskos</li>
    <li>Transisi kasar ($5 \le \varepsilon^+ \le 70$): sebagian tonjolan menembus sublapisan</li>
    <li>Kasar penuh ($\varepsilon^+ > 70$): gesekan dikuasai hambatan bentuk tonjolan (independen $Re$!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah pipa yang tampak kasar saat diraba tangan bisa tetap bersifat 'halus secara hidrodinamik' pada $Re$ rendah apabila sublapisan viskos masih cukup tebal untuk menutupi seluruh tonjolannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon^+ = \frac{\varepsilon u^{\ast}}{\nu} = Re \left(\frac{\varepsilon}{D}\right) \sqrt{\frac{f}{8}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $Re = 10^4$, sublapisan viskos cukup tebal sehingga pipa ber-kekasaran kecil ($\varepsilon/D = 0,0002$) tetap mengikuti kurva pipa halus. Saat $Re$ dinaikkan menjadi $10^7$, sublapisan viskos menipis drastis sehingga tonjolan sama mencuat keluar dan pipa berubah menjadi kasar penuh! Latihan: mengapa pipa plastik baru pun suatu saat bisa bersifat kasar? Jawaban: bila kecepatan/$Re$ sangat tinggi sehingga $\delta_{\text{sub}} < \varepsilon$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan korosi dan kerak pipa tua secara kimia.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci memahami bentuk datar kurva diagram Moody Bab 6. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pipa baja komersial tidak pernah mengikuti kurva pipa halus pada kecepatan rendah.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Persamaan Darcy-Weisbach dan Korelasi Faktor Gesekan</h2></summary>
<p><strong>Catatan:</strong> Bab 5 mencakup 5 subbab (A s.d. E) dengan fokus pada Persamaan Darcy-Weisbach dan Korelasi Faktor Gesekan: Menulis dan menerapkan persamaan kehilangan gesek utama paling penting dalam teknik mesin hingga Mengetahui adanya satu rumus kontinu tunggal untuk laminar, transisi, dan turbulen dalam kode program.</p>
<details>
<summary><h3>A. Persamaan Darcy-Weisbach dalam bentuk head loss dan jatuh tekanan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.A: Menulis dan menerapkan persamaan kehilangan gesek utama paling penting dalam teknik mesin. Batas: Hanya untuk kerugian mayor (gesekan dinding), belum mencakup katup/siku (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis dan menerapkan persamaan kehilangan gesek utama paling penting dalam teknik mesin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk jatuh tekanan: $\Delta p = f \frac{L}{D} \frac{\rho V^2}{2}$</li>
    <li>Bentuk head loss: $h_f = f \frac{L}{D} \frac{V^2}{2g}$</li>
    <li>Bentuk berbasis debit $Q$: $h_f = \frac{8 f L Q^2}{\pi^2 g D^5}$</li>
    <li>Kepekaan luar biasa terhadap diameter ($h_f \propto 1/D^5$!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Darcy-Weisbach berlaku untuk semua rezim (laminar, transisi, turbulen), semua fluida Newton, dan semua bentuk penampang (dengan mengganti $D$ menjadi diameter hidraulik $D_h$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_f = f \frac{L}{D} \frac{V^2}{2g} = \frac{8 f L Q^2}{\pi^2 g D^5}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir $V = 2,0$ m/s dalam pipa $D = 0,10$ m sepanjang $L = 100$ m dengan $f = 0,020$. Maka $h_f = 0,020(100/0,10)(4/(2 \cdot 9,81)) \approx 4,08$ m (setara $\Delta p = 4,08 \times 998 \times 9,81 \approx 39,9$ kPa). Latihan: jika diameter pipa digandakan ($0,20$ m) pada debit sama dan $f$ dianggap tetap, berapa penurunan $h_f$? Jawaban: turun menjadi $1/2^5 = 1/32$ bagian ($0,127$ m)!</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk kerugian mayor (gesekan dinding), belum mencakup katup/siku (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh Bab 6-18. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguadratkan kecepatan $V$ atau salah memasukkan jari-jari $R$ alih-alih diameter $D$.</p>
</details>
<details>
<summary><h3>B. Korelasi pipa halus: Blasius dan Prandtl (Karman-Prandtl)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.B: Menghitung faktor gesekan turbulen untuk pipa plastik/kaca/tembaga halus tanpa grafik. Batas: Tidak mencakup efek kekasaran $\varepsilon/D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor gesekan turbulen untuk pipa plastik/kaca/tembaga halus tanpa grafik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksplisit Blasius: $f = 0,316 Re^{-0,25}$ (akurat untuk $4000 < Re < 10^5$)</li>
    <li>Alternatif Blasius: $f = 0,184 Re^{-0,20}$ (hingga $Re \approx 3 \times 10^6$)</li>
    <li>Rumus implisit Prandtl (pipa halus): $\frac{1}{\sqrt{f}} = 2,0 \log_{10}(Re\sqrt{f}) - 0,8$</li>
    <li>Batas galat bila Blasius dipakai di luar $10^5$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus Blasius sangat disukai untuk perhitungan tangan cepat dan penurunan rumus analitis karena bersifat eksplisit, sedangkan rumus Prandtl akurat untuk seluruh rentang pipa halus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Blasius: $f = 0,316 Re^{-1/4}$ ($4\times 10^3 \le Re \le 10^5$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $Re = 10^4$, Blasius memberi $f = 0,316 (10^4)^{-0,25} = 0,0316$. Pada $Re = 10^5$, $f = 0,316 (10^5)^{-0,25} \approx 0,0178$. Latihan: mengapa rumus Prandtl memerlukan iterasi (atau tebakan awal Blasius)? Jawaban: karena variabel $f$ muncul di kedua ruas persamaan (di dalam $\log_{10}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek kekasaran $\varepsilon/D$.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke Buku 06 Bab 14.B. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Blasius pada pipa besi tua yang kasar ($\varepsilon/D = 0,005$).</p>
</details>
<details>
<summary><h3>C. Persamaan implisit Colebrook-White (standar emas industri)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.C: Menghitung faktor gesekan turbulen umum untuk pipa halus, transisi kasar, hingga kasar penuh. Batas: Hanya berlaku untuk aliran turbulen ($Re > 4000$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor gesekan turbulen umum untuk pipa halus, transisi kasar, hingga kasar penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku: $\frac{1}{\sqrt{f}} = -2,0 \log_{10}\left(\frac{\varepsilon/D}{3,7} + \frac{2,51}{Re\sqrt{f}}\right)$</li>
    <li>Menggabungkan batas halus (Prandtl saat $\varepsilon \rightarrow 0$) dan kasar penuh (von Kármán saat $Re \rightarrow \infty$)</li>
    <li>Prosedur iterasi titik tetap 2-3 kali hingga konvergen $4$ desimal</li>
    <li>Akurasi referensi diagram Moody</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Colebrook-White merupakan tulang punggung hampir semua perangkat lunak teknik pipa komersial dan sumber matematis resmi bagi kurva diagram Moody.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{1}{\sqrt{f}} = -2,0 \log_{10}\left(\frac{\varepsilon/D}{3,7} + \frac{2,51}{Re\sqrt{f}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Re = 10^5$ dan $\varepsilon/D = 0,002$, dengan tebakan awal $f = 0,025$ ($\sqrt{f} = 0,1581$), ruas kanan memberi $-2\log_{10}(0,0005405 + 0,0001588) = 6,311 \Rightarrow f = 1/6,311^2 = 0,0251$. Satu iterasi lagi sudah konvergen tepat ke $f = 0,0251$! Latihan: periksa suku mana yang dominan saat $Re = 10^8$! Jawaban: suku $2,51/(Re\sqrt{f}) \approx 0$, sehingga $f$ hanya bergantung pada $\varepsilon/D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk aliran turbulen ($Re > 4000$).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai dalam pembuatan diagram Moody Bab 6. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai logaritma natural <code>ln</code> alih-alih <code>log10</code> di dalam persamaan Colebrook.</p>
</details>
<details>
<summary><h3>D. Korelasi eksplisit akurat: Haaland dan Swamee-Jain</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.D: Menghitung nilai $f$ langsung dalam satu langkah tanpa iterasi dengan galat di bawah $2\%$. Batas: Tidak berlaku pada aliran laminar ($Re < 2300$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai $f$ langsung dalam satu langkah tanpa iterasi dengan galat di bawah $2\%$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan Haaland (1983): $\frac{1}{\sqrt{f}} = -1,8 \log_{10}\left[\left(\frac{\varepsilon/D}{3,7}\right)^{1,11} + \frac{6,9}{Re}\right]$</li>
    <li>Persamaan Swamee-Jain (1976): $f = \frac{0,25}{\left[\log_{10}\left(\frac{\varepsilon/D}{3,7} + \frac{5,74}{Re^{0,9}}\right)\right]^2}$</li>
    <li>Rentang validitas Swamee-Jain: $5000 \le Re \le 10^8$ dan $10^{-6} \le \varepsilon/D \le 10^{-2}$</li>
    <li>Keunggulan besar untuk spreadsheet Excel dan kode mikrokontroler</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Haaland dan Swamee-Jain menghilangkan kerumitan iterasi Colebrook sambil tetap menjaga galat terhadap diagram Moody di bawah $1,5\text{--}2\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Haaland: $f = \left\{-1,8 \log_{10}\left[\left(\frac{\varepsilon/D}{3,7}\right)^{1,11} + \frac{6,9}{Re}\right]\right\}^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Re = 10^5$ dan $\varepsilon/D = 0,002$, Haaland memberi $\left(\frac{0,002}{3,7}\right)^{1,11} = 2,34\times 10^{-4}$ dan $6,9/10^5 = 6,9\times 10^{-5}$. Jumlah $= 3,03\times 10^{-4}$, $-1,8 \log_{10}(3,03\times 10^{-4}) = 6,333$, sehingga $f = 1/6,333^2 = 0,0249$ (selisih $< 0,8\%$ dari Colebrook $0,0251$!). Latihan: mana yang lebih akurat di dekat daerah pipa halus, Haaland atau Swamee-Jain? Jawaban: keduanya dalam $1\text{--}2\%$, dan Haaland sangat konsisten di seluruh rentang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada aliran laminar ($Re < 2300$).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada pemecahan tipe soal pipa Bab 11. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan logaritma natural <code>ln</code> atau lupa memangkatkan hasil Haaland dengan $-2$.</p>
</details>
<details>
<summary><h3>E. Persamaan gabungan semua rezim (Churchill, pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 5.E: Mengetahui adanya satu rumus kontinu tunggal untuk laminar, transisi, dan turbulen dalam kode program. Batas: Tidak menurunkan konstanta empiris eksponen 12 dan 16 Churchill.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui adanya satu rumus kontinu tunggal untuk laminar, transisi, dan turbulen dalam kode program.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa perangkat lunak simulasi menyukai persamaan kontinu tanpa percabangan <code>if</code> tajam</li>
    <li>Konsep interpolasi halus Churchill (1977) antara $f = 64/Re$ dan kurva Colebrook</li>
    <li>Kelebihan untuk solver optimasi berbasis gradien</li>
    <li>Tetap perlunya peringatan hati-hati di daerah transisi $2300\text{--}4000$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Churchill memudahkan pembuatan fungsi <code>friction_factor(Re, rel_rough)</code> satu rumus yang berjalan mulus dari $Re = 1$ hingga $Re = 10^8$ tanpa lompatan diskontinuitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f = 8\left[\left(\frac{8}{Re}\right)^{12} + \frac{1}{(A + B)^{3/2}}\right]^{1/12}$ (dengan $A$ suku logaritmik turbulen fungsi $Re$ dan $\varepsilon/D$, serta $B = (37530/Re)^{16}$ suku transisi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $Re = 500$, suku $(8/500)^{12}$ mendominasi penuh sehingga $f$ kembali tepat ke $8(8/Re) = 64/Re = 0,128$. Latihan: kapan sebaiknya kita tetap memisahkan cabang <code>if Re < 2300</code>? Jawaban: saat perhitungan manual di kelas atau spreadsheet agar nilai mudah diperiksa langkah demi langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan konstanta empiris eksponen 12 dan 16 Churchill.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian korelasi gesekan sebelum diagram Moody Bab 6. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus Churchill pada aliran gas supersonik kompresibel.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Diagram Moody dan Kekasaran Pipa Relatif</h2></summary>
<p><strong>Catatan:</strong> Bab 6 mencakup 5 subbab (A s.d. E) dengan fokus pada Diagram Moody dan Kekasaran Pipa Relatif: Membaca struktur lengkap diagram Moody mulai dari laminar hingga turbulen kasar penuh hingga Melatih pembacaan visual tanpa salah interpolasi skala logaritmik.</p>
<details>
<summary><h3>A. Anatomi empat zona pada diagram Moody</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.A: Membaca struktur lengkap diagram Moody mulai dari laminar hingga turbulen kasar penuh. Batas: Tidak berlaku untuk aliran kompresibel kecepatan tinggi ($Ma > 0,3$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca struktur lengkap diagram Moody mulai dari laminar hingga turbulen kasar penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu horizontal: bilangan Reynolds $Re_D$ (skala logaritmik $10^3$ s.d. $10^8$)</li>
    <li>Sumbu vertikal kiri: faktor gesekan Darcy $f$ (skala logaritmik/linier)</li>
    <li>Sumbu vertikal kanan: kekasaran relatif $\varepsilon/D$ ($0$ s.d. $0,05$)</li>
    <li>Empat zona: laminar, kritis/transisi, transisi kasar, dan turbulen kasar penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Moody (1944) adalah grafik teknik paling terkenal dalam sejarah mekanika fluida karena merangkum persamaan $64/Re$ dan Colebrook-White dalam satu lembar peta visual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laminar: $f = 64/Re$. Kasar penuh: $\frac{1}{\sqrt{f}} = -2 \log_{10}(\varepsilon / (3,7 D))$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tarik garis vertikal dari $Re = 10^6$ ke atas hingga memotong kurva $\varepsilon/D = 0,004$, lalu tarik ke kiri: terbaca $f \approx 0,0285$. Latihan: pada $Re = 10^6$, apakah nilai $f$ untuk $\varepsilon/D = 0,004$ masih banyak berubah bila $Re$ naik ke $10^7$? Jawaban: hampir tidak berubah karena kurva sudah mendatar (zona kasar penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk aliran kompresibel kecepatan tinggi ($Ma > 0,3$).</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan hubungan Bab 5 secara grafis. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca garis miring paling kiri ($64/Re$) menggunakan kurva $\varepsilon/D$ di kanan.</p>
</details>
<details>
<summary><h3>B. Nilai kekasaran ekivalen ($\varepsilon$) untuk material pipa komersial</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.B: Memilih nilai $\varepsilon$ realistis bagi baja komersial, besi tuang, PVC, tembaga, dan beton. Batas: Tidak membahas korelasi penuaan laju korosi kimia per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih nilai $\varepsilon$ realistis bagi baja komersial, besi tuang, PVC, tembaga, dan beton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa halus (kaca, plastik/PVC, tembaga): $\varepsilon \approx 0,0015$ mm (sering dianggap $0$)</li>
    <li>Baja komersial baru: $\varepsilon \approx 0,045$ mm</li>
    <li>Besi galvanis: $\varepsilon \approx 0,15$ mm; besi tuang: $\varepsilon \approx 0,26$ mm</li>
    <li>Beton: $\varepsilon \approx 0,3\text{--}3,0$ mm tergantung kehalusan cetakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kekasaran $\varepsilon$ dalam tabel buku teks adalah kekasaran <em>ekivalen</em> pipa baru hasil uji dibandingkan kekasaran butir pasir seragam Nikuradse, bukan sekadar pembacaan profilometer optik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kekasaran relatif: $\frac{\varepsilon}{D}$ (keduanya wajib dalam satuan sama, misal mm/mm atau m/m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa baja komersial baru ($\varepsilon = 0,045$ mm) berdiameter dalam $D = 150$ mm memiliki $\varepsilon/D = 0,045/150 = 0,0003$. Untuk pipa baja kecil $D = 15$ mm, $\varepsilon/D = 0,045/15 = 0,003$ (sepuluh kali lebih kasar secara relatif!). Latihan: mengapa pipa diameter kecil lebih peka terhadap kekasaran material yang sama? Jawaban: karena $\varepsilon/D$ berbanding terbalik dengan $D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi penuaan laju korosi kimia per tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada perhitungan Colebrook Bab 5.C. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyamakan satuan $\varepsilon$ (mm) dengan $D$ (m) sehingga meleset faktor $1000$.</p>
</details>
<details>
<summary><h3>C. Mengapa kurva menjadi datar di zona turbulen kasar penuh</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.C: Memahami makna fisis batas garis putus-putus Nikuradse pada diagram Moody. Batas: Tidak membahas aliran pipa bergelombang makroskopik (corrugated pipe).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami makna fisis batas garis putus-putus Nikuradse pada diagram Moody.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penipisan ekstrem sublapisan viskos pada $Re$ tinggi</li>
    <li>Seluruh tonjolan dinding mencuat keluar ($\varepsilon^+ > 70$)</li>
    <li>Hambatan bentuk (form drag) tonjolan jauh melampaui gesekan viskos kulit</li>
    <li>Konsekuensi praktis: $h_f$ menjadi murni sebanding lurus dengan $V^2$ ($f$ konstan!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di sebelah kanan garis batas kasar penuh, viskositas fluida tidak lagi memengaruhi faktor gesekan; nilai $f$ hanya dikendalikan oleh geometri kekasaran relatif $\varepsilon/D$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kasar penuh (von Kármán): $\frac{1}{\sqrt{f}} = -2,0 \log_{10}\left(\frac{\varepsilon/D}{3,7}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa kasar $\varepsilon/D = 0,01$ pada zona kasar penuh memberi $1/\sqrt{f} = -2\log_{10}(0,01/3,7) = 5,137 \Rightarrow f = 0,0379$. Nilai ini tetap $0,0379$ baik pada $Re = 10^6$ maupun $Re = 10^8$. Latihan: apa yang terjadi pada jatuh tekanan bila kecepatan $V$ digandakan di zona ini? Jawaban: $\Delta p$ naik tepat $4$ kali lipat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran pipa bergelombang makroskopik (corrugated pipe).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.E dan Bab 6.A. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mencari efek viskositas/suhu terhadap $f$ pada aliran yang sudah berada di zona kasar penuh.</p>
</details>
<details>
<summary><h3>D. Dampak penuaan pipa, kerak, dan korosi pada $\varepsilon/D$ dan $D$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.D: Memperhitungkan kenaikan rugi gesek drastis pada pipa tua selama masa pakai $10\text{--}30$ tahun. Batas: Tidak membahas metode kimia descaling atau pigging pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperhitungkan kenaikan rugi gesek drastis pada pipa tua selama masa pakai $10\text{--}30$ tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penumpukan kerak kapur (scaling), biofilm, dan karat (tuberculation)</li>
    <li>Efek ganda: kekasaran $\varepsilon$ meningkat $5\text{--}50\times$ DAN diameter efektif $D$ menyempit!</li>
    <li>Mengapa kapasitas pompa pabrik menurun seiring umur instalasi</li>
    <li>Praktik desain: menyisakan margin keamanan (fouling factor) untuk pipa tua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pipa tua yang kehilangan $10\%$ diameter dalamnya akibat kerak sekaligus naik kekasarannya sepuluh kali dapat mengalami peningkatan jatuh tekanan lebih dari dua kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Efek gabungan: $\Delta p \propto \frac{f(\varepsilon/D)}{D^5}$; bila $D$ turun $10\%$ ($0,9 D$), faktor $1/0,9^5 \approx 1,69$ ($+69\%$!) bahkan sebelum $f$ naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa baja baru ($\varepsilon = 0,045$ mm, $D = 100$ mm) memiliki $\varepsilon/D = 0,00045$ ($f \approx 0,019$ pada $Re = 2\times 10^5$). Setelah 15 tahun berkarat ($\varepsilon = 0,9$ mm, $D = 90$ mm), $\varepsilon/D = 0,01$ ($f \approx 0,038$, naik $2\times$) dan $1/0,9^5 = 1,69$, sehingga $h_f$ melonjak <strong>$3,4$ kali lipat</strong>! Latihan: mengapa membersihkan kerak pipa sering jauh lebih hemat daripada mengganti pompa? Jawaban: karena memulihkan $D^5$ dan menurunkan $f$ secara drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kimia descaling atau pigging pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi nilai tabel $\varepsilon$ Bab 6.B. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pompa hanya memakai nilai $\varepsilon$ pipa baru tanpa memperhitungkan penuaan sistem.</p>
</details>
<details>
<summary><h3>E. Latihan cepat membaca diagram Moody dengan ketelitian $\pm 5\%$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 6.E: Melatih pembacaan visual tanpa salah interpolasi skala logaritmik. Batas: Tidak membahas nomogram Hazen-Williams.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembacaan visual tanpa salah interpolasi skala logaritmik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara membaca tanda minor di antara $10^4$ dan $10^5$ (jarak tidak merata!)</li>
    <li>Menentukan posisi kurva $\varepsilon/D$ yang berada di antara dua garis tercetak</li>
    <li>Verifikasi silang hasil baca grafik dengan rumus Haaland</li>
    <li>Memahami bahwa pembacaan grafik hanya akurat sekitar $\pm 5\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun perangkat lunak memakai Haaland/Colebrook, kemampuan membaca diagram Moody tetap wajib agar insinyur langsung melihat di rezim mana sebuah titik kerja berada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selalu hasil baca Moody dengan Haaland: selisih yang wajar $< 3\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Re = 5 \times 10^4$ dan $\varepsilon/D = 0,001$, titik berada di antara garis $0,0008$ dan $0,001$, kira-kira di $f \approx 0,024$. Uji dengan Haaland: $f = 0,0239$ (sangat akurat!). Latihan: apakah $Re = 5 \times 10^4$ terletak tepat di tengah secara jarak kertas antara $10^4$ dan $10^5$? Jawaban: tidak! Karena $\log_{10}(5) \approx 0,699$, posisinya sekitar $70\%$ ke arah kanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nomogram Hazen-Williams.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan masuk ke aplikasi tipe soal pipa Bab 7. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginterpolasi posisi angka $5 \times 10^4$ di titik tengah $50\%$ pada sumbu logaritmik.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Tiga Tipe Masalah Klasik Desain Pipa Lurus</h2></summary>
<p><strong>Catatan:</strong> Bab 7 mencakup 5 subbab (A s.d. E) dengan fokus pada Tiga Tipe Masalah Klasik Desain Pipa Lurus: Menyelesaikan masalah aliran pipa paling langsung tanpa memerlukan iterasi hingga Menyatukan ketiga tipe masalah dalam satu lembar perbandingan cepat.</p>
<details>
<summary><h3>A. Tipe 1: Mencari jatuh tekanan ($\Delta p$ atau $h_f$) dari $Q, D, L$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.A: Menyelesaikan masalah aliran pipa paling langsung tanpa memerlukan iterasi. Batas: Belum mencakup kerugian minor sambungan (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah aliran pipa paling langsung tanpa memerlukan iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diketahui: $Q$ (atau $V$), $D$, $L$, $\varepsilon$, $\rho$, $\mu$</li>
    <li>Langkah 1: hitung $V = 4Q/(\pi D^2)$ dan $Re_D = \rho V D / \mu$</li>
    <li>Langkah 2: hitung $f$ ($64/Re$ bila laminar; Haaland/Colebrook bila turbulen)</li>
    <li>Langkah 3: hitung $h_f = f (L/D)(V^2/2g)$ dan $\Delta p = \rho g h_f$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah Tipe 1 bersifat eksplisit karena nilai $Re_D$ dan $\varepsilon/D$ dapat langsung dihitung di awal untuk menemukan faktor gesekan $f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_f = f \frac{L}{D} \frac{V^2}{2g}$; $\Delta p = f \frac{L}{D} \frac{\rho V^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air ($\rho = 998, \mu = 10^{-3}$) mengalir $Q = 0,0157\,\text{m}^3/\text{s}$ di pipa baja ($\varepsilon = 0,045$ mm) $D = 0,10$ m, $L = 80$ m. Didapat $V = 2,0$ m/s, $Re = 1,996\times 10^5$, $\varepsilon/D = 0,00045$. Haaland memberi $f \approx 0,0189$. Maka $h_f = 0,0189(800)(4/19,62) \approx 3,08$ m ($\Delta p \approx 30,2$ kPa). Latihan: hitung daya hidraulik pompa! Jawaban: $P_h = Q \Delta p = 0,0157 \times 30200 \approx 474$ W.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup kerugian minor sambungan (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Tipe dasar untuk memahami Tipe 2 dan Tipe 3. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan apakah $Re$ sudah laminar atau turbulen sebelum memakai Haaland.</p>
</details>
<details>
<summary><h3>B. Tipe 2: Mencari debit $Q$ dari jatuh tekanan ($\Delta p$ atau $h_f$), $D, L$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.B: Menyelesaikan masalah ketika kecepatan $V$ (dan karenanya $Re$) belum diketahui di awal. Batas: Tidak berlaku untuk jaringan pipa bercabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah ketika kecepatan $V$ (dan karenanya $Re$) belum diketahui di awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode 1 (iteratif): tebak $f$ awal (misal zona kasar penuh), hitung $V$, hitung $Re$, perbarui $f$</li>
    <li>Metode 2 (eksplisit Swamee-Jain untuk $Q$)</li>
    <li>Mengapa biasanya cukup 2-3 kali iterasi agar konvergen</li>
    <li>Pemeriksaan akhir: pastikan rezim benar (laminar vs turbulen)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kecepatan $V$ belum diketahui, bilangan Reynolds tidak bisa dihitung di awal; cara tercepat adalah mengasumsikan $f$ pada batas kasar penuh sebagai tebakan pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Swamee-Jain eksplisit untuk debit $Q$ (turbulen): $Q = -2,22 D^{5/2} \sqrt{\frac{g h_f}{L}} \log_{10}\left(\frac{\varepsilon}{3,7 D} + \frac{1,78 \nu}{D^{3/2} \sqrt{g h_f / L}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa $D = 0,10$ m, $L = 100$ m, $\varepsilon/D = 0,00045$ memiliki $h_f = 4,0$ m. Tebak $f = 0,020$: $V = \sqrt{2(9,81)(4)(0,1)/(0,020 \cdot 100)} = 1,98$ m/s $\Rightarrow Re = 1,98 \times 10^5$. Perbarui $f$ dengan Haaland: $f = 0,0189 \Rightarrow V = 2,04$ m/s ($Q = 0,0160\,\text{m}^3/\text{s}$). Latihan: bila ternyata hasil iterasi memberi $Re = 1200$, apa yang harus dilakukan? Jawaban: buang iterasi turbulen dan hitung langsung memakai Hagen-Poiseuille $Q = \pi D^4 \Delta p / (128\mu L)$!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk jaringan pipa bercabang.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai konsep $f Re^2$ yang diperkenalkan di Buku 06 Bab 16.C. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tebakan awal $f = 0,02$ sudah cukup akurat tanpa memperbarui $f$.</p>
</details>
<details>
<summary><h3>C. Tipe 3: Mencari diameter minimum $D$ dari $Q, h_f, L$</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.C: Menentukan ukuran pipa ekonomis agar jatuh tekanan tidak melampaui batas rancangan. Batas: Belum mencakup optimasi biaya modal pipa vs biaya listrik pompa tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan ukuran pipa ekonomis agar jatuh tekanan tidak melampaui batas rancangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesulitan utama: $D$ muncul di dalam $V$, $Re$, $\varepsilon/D$, dan $D^5$!</li>
    <li>Metode iteratif: tebak $f \approx 0,02$, hitung $D = \left(\frac{8 f L Q^2}{\pi^2 g h_f}\right)^{1/5}$, lalu perbarui $Re, \varepsilon/D, f$</li>
    <li>Metode eksplisit Swamee-Jain untuk $D$</li>
    <li>Langkah akhir industri: bulatkan $D$ ke atas ke ukuran nominal pipa komersial (NPS/DN) terdekat!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam perancangan pipa pabrik, insinyur hampir tidak pernah memesan pipa berdiameter $83,4$ mm; hasil perhitungan $D$ selalu dibulatkan naik ke ukuran standar terdekat (misal DN100).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D = \left(\frac{8 f L Q^2}{\pi^2 g h_f}\right)^{1/5}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diinginkan mengalirkan air $Q = 0,02\,\text{m}^3/\text{s}$ melalui pipa $L = 100$ m dengan batas $h_f \le 5,0$ m. Tebak $f = 0,02$: $D = [8(0,02)(100)(0,0004)/(9,87 \cdot 9,81 \cdot 5)]^{1/5} = (1,32 \times 10^{-5})^{0,2} \approx 0,106$ m ($106$ mm). Verifikasi ulang dengan $D = 0,106$ m ($V = 2,27$ m/s, $Re = 2,4\times 10^5$, $f \approx 0,0186$) memberi $D \approx 0,104$ m. Latihan: ukuran standar pipa mana yang dipilih? Jawaban: DN125 (atau pipa ID $> 104$ mm) agar $h_f$ tetap di bawah $5$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup optimasi biaya modal pipa vs biaya listrik pompa tahunan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7.A dan 7.B. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $D = 104$ mm ke bawah menjadi $100$ mm tanpa mengecek ulang apakah $h_f$ melampaui batas.</p>
</details>
<details>
<summary><h3>D. Kompromi desain: diameter ekonomis vs kecepatan aliran maksimum</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.D: Menjelaskan batas praktis kecepatan fluida untuk menghindari erosi, kavitasi, dan bising. Batas: Tidak membahas perhitungan NPV/LCCA ekonomi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan batas praktis kecepatan fluida untuk menghindari erosi, kavitasi, dan bising.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kecepatan air tipikal pipa hisap pompa: $0,9\text{--}1,5$ m/s</li>
    <li>Kecepatan air tipikal pipa tekan/distribusi: $1,5\text{--}3,0$ m/s</li>
    <li>Kecepatan udara ducting HVAC: $4\text{--}10$ m/s</li>
    <li>Konsekuensi kecepatan terlalu kecil (pengendapan partikel) vs terlalu besar (erosi & rugi tekan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun memperbesar diameter pipa memangkas biaya listrik pompa secara dramatis ($h_f \propto 1/D^5$), biaya pembelian pipa, katup, dan penyangga naik pesat seiring diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas praktis cepat untuk air bersih: $1,5 \le V \le 3,0$ m/s pada saluran tekan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk debit air $Q = 0,02\,\text{m}^3/\text{s}$, memilih pipa ID $0,05$ m menghasilkan $V = 10,2$ m/s (bising, erosi, $h_f$ sangat besar!), sedangkan ID $0,10$ m menghasilkan $V = 2,55$ m/s (ideal!). Latihan: mengapa pipa hisap pompa dijaga lebih lambat ($< 1,5$ m/s)? Jawaban: untuk menekan jatuh tekanan di sisi hisap agar tidak memicu kavitasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan NPV/LCCA ekonomi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik langsung setelah menghitung Tipe 3 di Bab 7.C. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengejar diameter sekecil mungkin untuk menekan biaya awal material.</p>
</details>
<details>
<summary><h3>E. Ringkasan tabel alur penyelesaian Tipe 1, 2, dan 3</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 7.E: Menyatukan ketiga tipe masalah dalam satu lembar perbandingan cepat. Batas: Tidak mencakup sistem pipa seri/paralel majemuk (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan ketiga tipe masalah dalam satu lembar perbandingan cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe 1 (cari $h_f$): non-iteratif, hitung $Re$ langsung</li>
    <li>Tipe 2 (cari $Q$): iteratif pada $f$ atau pakai $f Re^2$ / Swamee-Jain</li>
    <li>Tipe 3 (cari $D$): iteratif pada $f$ atau Swamee-Jain, lalu bulatkan naik ke standar NPS</li>
    <li>Catatan: selalu validasi hasil terhadap asumsi laminar/turbulen awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menentukan apakah soal termasuk Tipe 1, 2, atau 3 pada 10 detik pertama langsung memberi tahu kita apakah diperlukan iterasi atau tidak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek yang tidak diketahui: $\Delta p \rightarrow$ Tipe 1; $Q \rightarrow$ Tipe 2; $D \rightarrow$ Tipe 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal menanyakan 'berapa laju aliran maksimum jika pompa hanya sanggup $15$ m head pada pipa $2$ inci?' langsung dikenali sebagai Tipe 2. Latihan: soal menanyakan 'pilih ukuran pipa agar daya pompa tidak melebihi $2$ kW' masuk tipe mana? Jawaban: Tipe 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem pipa seri/paralel majemuk (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup inti perhitungan pipa lingkaran sebelum Bab 8 (non-lingkaran). Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan iterasi pada soal Tipe 1 yang sebenarnya tidak membutuhkan iterasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Saluran Non-Lingkaran, Anulus, dan Celah Sempit</h2></summary>
<p><strong>Catatan:</strong> Bab 8 mencakup 5 subbab (A s.d. E) dengan fokus pada Saluran Non-Lingkaran, Anulus, dan Celah Sempit: Memperluas penggunaan persamaan Darcy-Weisbach dan diagram Moody pada saluran tak bundar hingga Menjelaskan mengapa pipa lingkaran selalu memiliki rugi gesek terkecil dibanding saluran persegi untuk luas sama.</p>
<details>
<summary><h3>A. Konsep diameter hidraulik ($D_h$) untuk saluran persegi dan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.A: Memperluas penggunaan persamaan Darcy-Weisbach dan diagram Moody pada saluran tak bundar. Batas: Tidak akurat untuk aliran laminar di saluran sangat pipih (lihat Bab 8.B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperluas penggunaan persamaan Darcy-Weisbach dan diagram Moody pada saluran tak bundar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $D_h = 4 A / P_w$ (luas penampang aliran dibagi keliling basah)</li>
    <li>Saluran persegi panjang $a \times b$: $D_h = \frac{2 a b}{a + b}$</li>
    <li>Bujur sangkar sisi $a$: $D_h = a$</li>
    <li>Segitiga sama sisi sisi $a$: $D_h = a / \sqrt{3}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada aliran turbulen, mengganti diameter pipa $D$ dengan diameter hidraulik $D_h$ di dalam $Re$, $\varepsilon/D_h$, dan Darcy-Weisbach memberi ketelitian yang sangat baik ($\pm 10\text{--}15\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D_h = \frac{4 A}{P_w}$; $Re_{D_h} = \frac{\rho V D_h}{\mu}$; $h_f = f \frac{L}{D_h} \frac{V^2}{2g}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara AC persegi panjang $0,60\,\text{m} \times 0,30\,\text{m}$ memiliki $D_h = 2(0,60)(0,30)/(0,60+0,30) = 0,40$ m. Jika $V = 5$ m/s dan udara $\nu = 1,5 \times 10^{-5}$, maka $Re_{D_h} = 5(0,40)/(1,5\times 10^{-5}) = 1,33 \times 10^5$. Latihan: apa keliling basah $P_w$ pada saluran tertutup penuh tersebut? Jawaban: $2(0,60 + 0,30) = 1,80$ m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak akurat untuk aliran laminar di saluran sangat pipih (lihat Bab 8.B).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai ulang definisi $D_h$ dari Buku 06 Bab 5.B. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai hanya sisi terpendek atau rata-rata $(a+b)/2$ sebagai $D_h$.</p>
</details>
<details>
<summary><h3>B. Faktor gesekan laminar pada saluran non-lingkaran ($f Re_{D_h} = C$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.B: Menggunakan konstanta bentuk $C = f Re_{D_h}$ yang benar untuk aliran laminar non-bundar. Batas: Tidak mencakup penurunan analitis deret Fourier saluran persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan konstanta bentuk $C = f Re_{D_h}$ yang benar untuk aliran laminar non-bundar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta $f Re_{D_h}$ berbeda-beda menurut geometri penampang</li>
    <li>Lingkaran penuh: $64$; bujur sangkar: $56,9$; persegi panjang $2:1$: $62,2$; $8:1$: $82,3$</li>
    <li>Dua pelat sejajar sangat lebar (celah $h$): $D_h = 2h$, $f Re_{D_h} = 96$</li>
    <li>Alasan: pada aliran laminar, distribusi tegangan dinding tidak seragam (berkurang di sudut!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari turbulen, pada aliran laminar nilai $f Re_{D_h}$ tidak selalu $64$; memakai angka $64$ pada celah pelat sejajar akan meleset $50\%$!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{lam}} = \frac{C}{Re_{D_h}}$ ($C = 64$ lingkaran, $56,9$ bujur sangkar, $96$ pelat sejajar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: aliran laminar oli mengalir di saluran bujur sangkar dengan $Re_{D_h} = 1000$. Faktor gesekan yang tepat adalah $f = 56,9/1000 = 0,0569$ (bukan $0,064$). Latihan: mengapa rumus $D_h$ kurang akurat untuk saluran sangat memanjang ($a/b = 20$) pada rezim laminar? Jawaban: sudut-sudut tajam memengaruhi keseluruhan distribusi tegangan geser viskos.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan analitis deret Fourier saluran persegi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas rumus $64/Re$ Bab 2.C. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka $64/Re$ untuk menghitung rugi tekan laminar pada celah sempit.</p>
</details>
<details>
<summary><h3>C. Aliran di dalam anulus konsentris (pipa di dalam pipa)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.C: Menghitung diameter hidraulik dan kehilangan gesek pada penukar kalor pipa ganda (double-pipe). Batas: Tidak membahas perhitungan perpindahan panas penukar kalor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung diameter hidraulik dan kehilangan gesek pada penukar kalor pipa ganda (double-pipe).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri: diameter luar pipa dalam $D_i$, diameter dalam pipa luar $D_o$</li>
    <li>Luas $A = \frac{\pi}{4}(D_o^2 - D_i^2)$ dan keliling basah $P_w = \pi(D_o + D_i)$</li>
    <li>Penyederhanaan diameter hidraulik: $D_h = D_o - D_i$</li>
    <li>Koreksi laminar anulus ($f Re_{D_h}$ naik dari $64$ menuju $96$ saat $D_i/D_o \rightarrow 1$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penukar kalor pipa ganda yang umum di industri kimia, fluida luar mengalir di ruang cincin (anulus) dengan diameter hidraulik sederhana sebesar selisih kedua diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D_h = \frac{4 \cdot \frac{\pi}{4}(D_o^2 - D_i^2)}{\pi(D_o + D_i)} = D_o - D_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anulus dibentuk oleh $D_o = 0,10$ m dan $D_i = 0,06$ m. Maka $D_h = 0,10 - 0,06 = 0,04$ m, dan luas penampang aliran $A = \frac{\pi}{4}(0,01 - 0,0036) = 5,03 \times 10^{-3}\,\text{m}^2$. Latihan: apa akibatnya jika kedua pipa tidak konsentris (eksentris)? Jawaban: pada aliran laminar, hambatan gesek turun signifikan karena fluida cenderung memilih celah yang lebih lebar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan perpindahan panas penukar kalor.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8.A dan 8.B. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keliling basah anulus hanya dinding luar $\pi D_o$ tanpa menambahkan dinding dalam $\pi D_i$.</p>
</details>
<details>
<summary><h3>D. Aliran Poiseuille di antara dua pelat sejajar (celah sempit)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.D: Menurunkan profil kecepatan dan debit aliran di celah tipis $h$ seperti gasket, seal, atau bantalan. Batas: Tidak membahas aliran Couette akibat pelat bergerak (rumpun Tribologi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan profil kecepatan dan debit aliran di celah tipis $h$ seperti gasket, seal, atau bantalan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebal celah $h$, lebar $b \gg h$, panjang $L$</li>
    <li>Profil kecepatan parabolik: $u(y) = \frac{\Delta p}{2 \mu L} y (h - y)$</li>
    <li>Kecepatan rata-rata $V = \frac{h^2 \Delta p}{12 \mu L} = \frac{2}{3} u_{\max}$</li>
    <li>Debit bocor: $Q = \frac{b h^3 \Delta p}{12 \mu L}$ (hukum kubik $h^3$!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kubik ($Q \propto h^3$) menjelaskan mengapa kebocoran fluida lewat celah seal yang membesar dua kali lipat akan melonjak $8$ kali lebih deras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q = \frac{b h^3 \Delta p}{12 \mu L}$; $u_{\max} = \frac{3}{2} V$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: minyak ($\mu = 0,05\,\text{Pa}\cdot\text{s}$) bocor melalui celah pelat setebal $h = 0,5$ mm, lebar $b = 0,2$ m, panjang $L = 0,05$ m akibat $\Delta p = 100$ kPa. Debit bocornya adalah $Q = 0,2(0,0005^3)(100000)/(12 \cdot 0,05 \cdot 0,05) = 8,33 \times 10^{-5}\,\text{m}^3/\text{s}$ ($5$ L/menit!). Latihan: bila celah dirapatkan menjadi $0,25$ mm, berapa debit bocor baru? Jawaban: turun menjadi $1/8$ bagian ($0,625$ L/menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran Couette akibat pelat bergerak (rumpun Tribologi).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hukum laminar pada celah tipis. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rasio $V/u_{\max} = 0,5$ (pipa bundar) alih-alih $2/3$ (pelat sejajar).</p>
</details>
<details>
<summary><h3>E. Rasio aspek dan pemilihan saluran paling efisien secara gesekan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 8.E: Menjelaskan mengapa pipa lingkaran selalu memiliki rugi gesek terkecil dibanding saluran persegi untuk luas sama. Batas: Tidak membahas desain insulasi akustik ducting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa pipa lingkaran selalu memiliki rugi gesek terkecil dibanding saluran persegi untuk luas sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lingkaran memiliki keliling basah minimum untuk luas penampang tertentu</li>
    <li>Perbandingan $P_w$ antara lingkaran dan persegi panjang $4:1$ berluas sama</li>
    <li>Mengapa ducting AC tetap dibuat persegi panjang walau sedikit lebih boros energi</li>
    <li>Aturan praktis HVAC: jaga rasio aspek saluran persegi $a/b \le 4:1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun secara hidraulik lingkaran paling unggul, saluran udara bangunan sering dibuat persegi panjang agar dapat menyelip rapi di ruang plafon yang terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada luas tetap $A = 1\,\text{m}^2$: lingkaran ($D = 1,128$ m, $P_w = 3,54$ m); persegi panjang $2\,\text{m} \times 0,5\,\text{m}$ ($P_w = 5,0$ m, $+41\%$ lebih besar!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengganti pipa bundar $A = 1\,\text{m}^2$ dengan saluran $2\times 0,5$ m menurunkan diameter hidraulik dari $1,13$ m ke $0,80$ m, sehingga rugi gesek meningkat tajam. Latihan: mengapa saluran persegi bujur sangkar ($1:1$) lebih efisien daripada $4:1$? Jawaban: keliling basahnya lebih kecil ($4,0$ m vs $5,0$ m).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain insulasi akustik ducting.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum pengaruh temperatur Bab 9. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai saluran persegi super pipih ($10:1$) di sistem HVAC berkecepatan tinggi tanpa menghitung kenaikan rugi tekan.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Pengaruh Temperatur pada Viskositas dan Jatuh Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab 9 mencakup 5 subbab (A s.d. E) dengan fokus pada Pengaruh Temperatur pada Viskositas dan Jatuh Tekanan: Menjelaskan perubahan $\mu$ akibat suhu pada minyak/air dibandingkan udara/gas hingga Membandingkan jatuh tekanan pipa air pada suhu $5\,^\circ$C (dingin) vs $60\,^\circ$C (panas).</p>
<details>
<summary><h3>A. Perilaku berlawanan: viskositas cairan vs viskositas gas saat dipanaskan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.A: Menjelaskan perubahan $\mu$ akibat suhu pada minyak/air dibandingkan udara/gas. Batas: Tidak membahas variasi densitas fluida pada aliran mendidih dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perubahan $\mu$ akibat suhu pada minyak/air dibandingkan udara/gas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cairan: gaya kohesi antar molekul melemah saat panas $\Rightarrow \mu$ <strong>turun tajam</strong></li>
    <li>Gas: tumbukan termal antar molekul meningkat saat panas $\Rightarrow \mu$ <strong>naik</strong></li>
    <li>Perubahan drastis air: $\mu(0\,^\circ\text{C}) = 1,79$ mPa·s turun ke $\mu(80\,^\circ\text{C}) = 0,35$ mPa·s ($5\times$ lebih encer!)</li>
    <li>Dampak pada minyak mentah: memanaskan pipa minyak memangkas daya pompa drastis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Salah satu jebakan klasik dalam pemompaan fluida adalah tidak menyadari bahwa perubahan suhu $20\,^\circ$C saja dapat mengubah viskositas air hampir dua kali lipat dan viskositas oli hingga puluhan kali lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cairan (Andrade): $\mu(T) \approx A e^{B/T}$. Gas (Sutherland): $\mu(T) \propto T^{3/2} / (T + S)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air pada $10\,^\circ$C ($\mu = 1,31$ mPa·s) dipanaskan menjadi $50\,^\circ$C ($\mu = 0,55$ mPa·s). Pada kecepatan dan pipa sama, $Re$ langsung naik $2,38$ kali lipat! Latihan: bila udara dipanaskan dari $20\,^\circ$C ke $120\,^\circ$C, apakah viskositasnya naik atau turun? Jawaban: naik (sekitar $+24\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi densitas fluida pada aliran mendidih dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan dampak $Re$ pada Bab 3 dan Bab 5. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua fluida (termasuk udara) menjadi lebih encer saat suhu dinaikkan.</p>
</details>
<details>
<summary><h3>B. Dampak suhu dingin terhadap lonjakan daya pompa minyak (cold start)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.B: Menghitung perubahan jatuh tekanan ketika oli/minyak kental dihidupkan pada suhu pagi hari. Batas: Tidak membahas perhitungan daya kabel heat tracing termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung perubahan jatuh tekanan ketika oli/minyak kental dihidupkan pada suhu pagi hari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat cold start ($10\,^\circ$C), viskositas oli bisa $10\times$ lebih besar dari suhu kerja ($60\,^\circ$C)</li>
    <li>Jika aliran menjadi laminar, $\Delta p \propto \mu$ melonjak $10\times$ lipat!</li>
    <li>Risiko motor trip atau segel pipa pecah akibat tekanan berlebih</li>
    <li>Solusi industri: pemanas tangki, insulasi pipa (heat tracing), dan katup bypass relief</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa minyak berat atau oli pelumas, motor pompa selalu paling tersiksa saat start-up dingin, bukan pada saat operasi panas normal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laminar: $\frac{\Delta p_{\text{dingin}}}{\Delta p_{\text{panas}}} = \frac{\mu_{\text{dingin}}}{\mu_{\text{panas}}}$ (pada debit tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa pelumas ($D = 0,04$ m, $L = 20$ m) bekerja laminar pada $60\,^\circ$C ($\mu = 0,02$ Pa·s) dengan $\Delta p = 15$ kPa. Saat start dingin di $10\,^\circ$C, viskositas naik ke $\mu = 0,20$ Pa·s. Jatuh tekanan langsung melonjak menjadi <strong>$150$ kPa</strong> ($10\times$)! Latihan: bagaimana cara mencegah pipa melebihi tekanan aman saat start dingin? Jawaban: jalankan pompa pada kecepatan rendah (VFD) atau panaskan oli terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan daya kabel heat tracing termal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Hagen-Poiseuille Bab 2.B pada kondisi operasional nyata. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang rating tekanan pipa dan pompa minyak hanya berdasarkan suhu operasi panas $60\,^\circ$C.</p>
</details>
<details>
<summary><h3>C. Koreksi viskositas dinding untuk fluida berpemanasan kuat (rasio $\mu/\mu_w$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.C: Memperkenalkan efek perbedaan suhu antara inti aliran dan dinding pipa pada penukar kalor. Batas: Tidak membahas perhitungan koefisien perpindahan panas konveksi Nusselt.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan efek perbedaan suhu antara inti aliran dan dinding pipa pada penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada pendinginan/pemanasan kuat, suhu dinding $T_w$ jauh berbeda dari suhu bulk $T_b$</li>
    <li>Saat minyak dipanaskan ($T_w > T_b$), lapisan dekat dinding lebih encer sehingga profil lebih tumpul dan gesekan turun</li>
    <li>Saat minyak didinginkan ($T_w < T_b$), lapisan dekat dinding lebih kental sehingga gesekan naik</li>
    <li>Faktor koreksi Sieder-Tate: $f_{\text{koreksi}} = f (\mu_w / \mu_b)^m$ ($m \approx 0,14\text{--}0,25$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sebuah pipa sekaligus berfungsi sebagai penukar kalor, viskositas di dekat dinding sangat menentukan tegangan geser $\tau_w$ sehingga profil kecepatan sedikit menyimpang dari kasus isotermal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Koreksi praktis cair: $f_{\text{non-iso}} \approx f_{\text{iso}} \left(\frac{\mu_w}{\mu_b}\right)^{0,14}$ (turbulen); pangkat lebih besar untuk laminar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila oli sedang dipanaskan sehingga viskositas di dinding hanya $0,25$ kali viskositas di inti ($\mu_w / \mu_b = 0,25$), faktor koreksi turbulen adalah $0,25^{0,14} \approx 0,82$ (rugi gesek turun $18\%$!). Latihan: bagaimana jika oli sedang didinginkan sehingga $\mu_w / \mu_b = 4,0$? Jawaban: faktor koreksi $4^{0,14} \approx 1,21$ (rugi gesek naik $21\%$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan koefisien perpindahan panas konveksi Nusselt.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.A untuk aplikasi penukar kalor. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai viskositas suhu masuk saja untuk seluruh panjang pipa pemanas minyak yang suhunya naik $60\,^\circ$C.</p>
</details>
<details>
<summary><h3>D. Pengaruh suhu pada pipa yang sudah berada di zona kasar penuh</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.D: Membedakan sensitivitas suhu pada aliran laminar, pipa halus, dan pipa kasar penuh. Batas: Tidak mencakup perubahan viskositas akibat tekanan ultra tinggi (piezoviskositas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sensitivitas suhu pada aliran laminar, pipa halus, dan pipa kasar penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laminar: perubahan $\mu$ berdampak penuh 100% pada $\Delta p$ ($\Delta p \propto \mu$)</li>
    <li>Turbulen halus (Blasius): $\Delta p \propto \mu^{0,25}$ (dampak sedang)</li>
    <li>Turbulen kasar penuh: $f$ tidak bergantung pada $Re$, sehingga $\mu$ tidak memengaruhi $\Delta p$!</li>
    <li>Implikasi: memanaskan air di pipa beton kasar hampir tidak menurunkan head loss (kecuali efek kecil $\rho$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seberapa besar keuntungan energi yang didapat dari memanaskan fluida sangat bergantung pada di zona diagram Moody mana aliran tersebut berada.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pipa kasar penuh: $\Delta p = f(\varepsilon/D) \frac{L}{D} \frac{\rho V^2}{2}$ (bebas dari $\mu$!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air dalam pipa baja tua kasar beroperasi di zona kasar penuh ($Re = 2\times 10^6$). Jika air dipanaskan dari $20\,^\circ$C ke $60\,^\circ$C, nilai $f$ tidak berubah sedikit pun! Latihan: mengapa memanaskan minyak mentah sangat menguntungkan? Jawaban: karena aliran minyak biasanya berada di zona laminar atau turbulen halus yang sangat peka terhadap $\mu$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perubahan viskositas akibat tekanan ultra tinggi (piezoviskositas).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pemahaman Bab 6.C dan Bab 9.A. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan penghematan daya besar lewat pemanasan air pada jaringan pipa beton kasar penuh.</p>
</details>
<details>
<summary><h3>E. Contoh perhitungan pengaruh suhu musiman pada sistem air dingin/panas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 9.E: Membandingkan jatuh tekanan pipa air pada suhu $5\,^\circ$C (dingin) vs $60\,^\circ$C (panas). Batas: Tidak membahas ekspansi termal panjang pipa baja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jatuh tekanan pipa air pada suhu $5\,^\circ$C (dingin) vs $60\,^\circ$C (panas).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat air $5\,^\circ$C: $\rho = 1000, \mu = 1,52 \times 10^{-3}$ Pa·s</li>
    <li>Sifat air $60\,^\circ$C: $\rho = 983, \mu = 0,467 \times 10^{-3}$ Pa·s</li>
    <li>Hitung $Re$, $f$ (Haaland), dan $\Delta p$ untuk pipa baja $D = 0,10$ m, $L = 200$ m, $V = 2$ m/s</li>
    <li>Evaluasi selisih daya pompa antara kedua suhu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada instalasi pemanas distrik maupun pendingin sentral, menguji kondisi suhu terdingin memastikan pompa sanggup memenuhi debit penuh sepanjang tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat aktual $\rho(T)$ dan $\mu(T)$ pada tiap suhu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): pada $5\,^\circ$C, $Re = 1000(2)(0,1)/0,00152 = 1,32 \times 10^5$, $\varepsilon/D = 0,00045 \Rightarrow f \approx 0,0198$, $\Delta p = 0,0198(2000)(2000) = 79,2$ kPa. Pada $60\,^\circ$C, $Re = 4,21 \times 10^5 \Rightarrow f \approx 0,0178$, $\Delta p = 0,0178(2000)(1966) = 70,0$ kPa (turun $11,6\%$!). Latihan: mana yang menjadi acuan pemilihan motor pompa? Jawaban: kondisi $5\,^\circ$C yang lebih berat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspansi termal panjang pipa baja.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan temperatur Bab 9. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu tabel sifat air $20\,^\circ$C untuk semua sistem pemanas air $80\,^\circ$C.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Profil Kecepatan Pengukuran dan Penentuan Debit di Pipa</h2></summary>
<p><strong>Catatan:</strong> Bab 10 mencakup 5 subbab (A s.d. E) dengan fokus pada Profil Kecepatan Pengukuran dan Penentuan Debit di Pipa: Mengukur profil kecepatan sepanjang diameter pipa untuk memverifikasi apakah aliran laminar atau turbulen hingga Menghindari pembacaan debit meleset akibat aliran berputar (swirl) atau asimetris.</p>
<details>
<summary><h3>A. Pengukuran kecepatan lokal menggunakan tabung Pitot-statis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.A: Mengukur profil kecepatan sepanjang diameter pipa untuk memverifikasi apakah aliran laminar atau turbulen. Batas: Tidak membahas koreksi efek kompresibilitas tabung Pitot supersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur profil kecepatan sepanjang diameter pipa untuk memverifikasi apakah aliran laminar atau turbulen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip Bernoulli lokal: $V(r) = \sqrt{2 (p_0 - p_s) / \rho}$</li>
    <li>Menggeser posisi probe melintasi $r = 0$ hingga dekat dinding</li>
    <li>Mengetahui bentuk profil dari rasio $V_{\text{avg}} / u_{\max}$</li>
    <li>Panjang lurus minimum di hulu sensor ($10\text{--}20 D$) agar aliran berkembang penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran langsung dengan tabung Pitot melintasi garis tengah pipa merupakan cara klasik paling terpercaya untuk mengaudit aliran di saluran udara HVAC maupun cerobong pabrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$u(r) = \sqrt{\frac{2 \Delta p_{\text{dyn}}(r)}{\rho}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika beda tekanan dinamis di sumbu pipa udara ($\rho = 1,2\,\text{kg/m}^3$) terbaca $150$ Pa, kecepatan maksimum adalah $u_{\max} = \sqrt{300/1,2} = \sqrt{250} \approx 15,8$ m/s. Latihan: jika aliran tersebut adalah aliran turbulen ($n = 7$), berapa estimasi kecepatan rata-ratanya? Jawaban: $0,817 \times 15,8 \approx 12,9$ m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi efek kompresibilitas tabung Pitot supersonik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan profil Bab 4.D pada instrumen lapangan. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang tabung Pitot tepat setelah siku $90^\circ$ di mana profil kecepatan sangat miring.</p>
</details>
<details>
<summary><h3>B. Integrasi debit dari beberapa titik pengukuran (traverse log-linear)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.B: Menghitung debit aktual dengan akurat dari beberapa titik ukur melintang pipa. Batas: Tidak membahas metode laser Doppler (LDV) atau PIV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung debit aktual dengan akurat dari beberapa titik ukur melintang pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Membagi penampang pipa menjadi cincin-cincin konsentris berluas sama (equal-area rings)</li>
    <li>Pengukuran di pusat tiap cincin untuk pipa bundar</li>
    <li>Menghitung $V_{\text{avg}}$ sebagai rata-rata kecepatan tiap cincin sama luas</li>
    <li>Untuk saluran persegi: grid titik persegi panjang sama luas (log-Chebyshev)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menempatkan titik ukur di pusat cincin yang luasnya sama, kecepatan rata-rata penampang cukup dihitung sebagai rata-rata aritmetika biasa tanpa integral rumit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cincin sama luas (misal 3 cincin): $r_i / R = \sqrt{(2i - 1)/6} = 0,408; 0,707; 0,913$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembacaan kecepatan pada ketiga jari-jari sama luas di sebuah pipa adalah $2,8; 2,5;$ dan $2,1$ m/s. Kecepatan rata-ratanya adalah $(2,8+2,5+2,1)/3 = 2,47$ m/s. Latihan: mengapa titik ukur lebih rapat di dekat dinding? Jawaban: karena luas keliling cincin di dekat dinding lebih besar daripada di dekat sumbu!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode laser Doppler (LDV) atau PIV.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjang validasi profil eksperimen. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan titik ukur yang diambil dengan spasi jari-jari sama tanpa pembobotan luas cincin.</p>
</details>
<details>
<summary><h3>C. Mengukur faktor gesekan $f$ langsung dari dua tap tekanan statis</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.C: Prosedur laboratorium untuk mengukur $\Delta p / L$ dan memvalidasi diagram Moody. Batas: Tidak mencakup kalibrasi transduser tekanan diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Prosedur laboratorium untuk mengukur $\Delta p / L$ dan memvalidasi diagram Moody.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan tap tekanan pertama berada di hilir daerah masuk ($x_1 > L_h$)</li>
    <li>Jaga kedua lubang tap rata permukaan (tanpa burr/tonjolan tajam)</li>
    <li>Hitung $f = \frac{2 D \Delta p}{\rho L V^2}$ dari debit $Q$ dan $\Delta p$</li>
    <li>Bandingkan hasil plot $(Re, f)$ terhadap kurva $64/Re$ dan Colebrook</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen pipa lurus dengan dua tap tekanan dan satu manometer diferensial adalah percobaan wajib laboratorium mekanika fluida untuk membuktikan langsung teori Darcy-Weisbach.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$f_{\text{eksperimen}} = \frac{2 D \Delta p}{\rho L V^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa $D = 0,025$ m sepanjang $L = 1,5$ m di antara dua tap menghasilkan $\Delta p = 3,6$ kPa saat air ($\rho = 998$) mengalir $V = 2,0$ m/s. Maka $f = 2(0,025)(3600)/(998 \cdot 1,5 \cdot 4) = 0,0301$. Latihan: apa yang terjadi jika lubang tap memiliki tonjolan kecil di sisi dalam pipa? Jawaban: menimbulkan error tekanan dinamis lokal yang merusak pembacaan $\Delta p$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalibrasi transduser tekanan diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung persamaan Bab 5.A. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan tap tekanan hulu terlalu dekat dengan katup masuk sehingga efek daerah masuk masih kuat.</p>
</details>
<details>
<summary><h3>D. Estimasi cepat kecepatan aliran dari daya listrik pompa</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.D: Metode pemeriksaan lapangan (sanity check) ketika flowmeter tidak terpasang di pipa. Batas: Tidak membahas kurva efisiensi pompa pabrikan penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Metode pemeriksaan lapangan (sanity check) ketika flowmeter tidak terpasang di pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran tekanan hisap dan tekan pompa ($\Delta p_{\text{pump}}$)</li>
    <li>Estimasi daya hidraulik $P_h \approx \eta_{\text{motor}} \eta_{\text{pump}} P_{\text{listrik}}$</li>
    <li>Perkiraan debit $Q \approx P_h / \Delta p_{\text{pump}}$</li>
    <li>Verifikasi ulang terhadap perhitungan $h_f$ pipa lurus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teknik sanity check silang antara daya listrik, beda tekan pompa, dan rugi gesek pipa sering mengungkap katup yang tertutup sebagian atau sumbatan di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Q \approx \frac{\eta_{\text{total}} \cdot P_{\text{listrik}}}{\Delta p_{\text{pump}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: motor pompa menarik $P_{\text{listrik}} = 5$ kW ($\eta_{\text{total}} = 0,60 \Rightarrow P_h = 3$ kW) dan menghasilkan beda tekan $\Delta p = 300$ kPa. Maka debit diperkirakan $Q = 3000 / 300000 = 0,01\,\text{m}^3/\text{s}$ ($10$ L/s). Latihan: jika meteran aliran hanya membaca $2$ L/s pada beda tekan sama, apa yang perlu dicurigai? Jawaban: kalibrasi flowmeter salah atau kebocoran besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva efisiensi pompa pabrikan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu diagnosis instalasi pipa nyata. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan daya listrik langsung tanpa mengalikan efisiensi motor dan pompa.</p>
</details>
<details>
<summary><h3>E. Daftar periksa validasi alat ukur dan syarat panjang lurus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 10.E: Menghindari pembacaan debit meleset akibat aliran berputar (swirl) atau asimetris. Batas: Tidak membahas standar ISO 5167 secara menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pembacaan debit meleset akibat aliran berputar (swirl) atau asimetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimal $10 D\text{--}20 D$ pipa lurus di hulu flowmeter (dan $5 D$ di hilir)</li>
    <li>Pasang flow straightener (tabung pembagi) jika ruang pipa sempit</li>
    <li>Pastikan pipa terisi penuh tanpa kantung udara (air pockets)</li>
    <li>Periksa keselarasan suhu fluida dan kalibrasi nol transduser</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian besar keluhan 'flowmeter tidak akurat' di industri sebenarnya disebabkan oleh jarak pipa lurus yang terlalu pendek setelah siku atau pompa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Standar umum: hulu $\ge 10 D$ (ideal $20 D$ pasca katup/siku ganda), hilir $\ge 5 D$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk pipa $D = 0,15$ m ($6$ inci), jarak pipa lurus ideal di hulu orifice meter atau electromagnetic flowmeter setidaknya $10 \times 0,15 = 1,5$ m hingga $3,0$ m. Latihan: mengapa gelembung udara di bagian atas pipa horizontal mengganggu sensor debit? Jawaban: mengurangi luas penampang basah aktual dan merusak prinsip kontinuitas cairan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar ISO 5167 secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan eksperimen Bab 10. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang flowmeter tepat di keluaran siku $90^\circ$ untuk menghemat ruang.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Perbandingan Komputasi Faktor Gesekan dan Pemrograman</h2></summary>
<p><strong>Catatan:</strong> Bab 11 mencakup 5 subbab (A s.d. E) dengan fokus pada Perbandingan Komputasi Faktor Gesekan dan Pemrograman: Menulis prosedur iterasi bersih dan cepat untuk menghitung $f$ dengan ketelitian $10^{-8}$ hingga Memvisualisasikan penurunan tekanan sepanjang pipa lurus memakai kemiringan garis energi.</p>
<details>
<summary><h3>A. Algoritma numerik iterasi titik tetap Colebrook di Python/Excel</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.A: Menulis prosedur iterasi bersih dan cepat untuk menghitung $f$ dengan ketelitian $10^{-8}$. Batas: Tidak membahas metode Newton-Raphson pada jaringan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis prosedur iterasi bersih dan cepat untuk menghitung $f$ dengan ketelitian $10^{-8}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan awal aman: gunakan hasil Haaland sebagai titik mulai $f_0$</li>
    <li>Iterasi: $x_{k+1} = -2 \log_{10}(\frac{\varepsilon/D}{3,7} + \frac{2,51}{Re} x_k)$ dengan $x = 1/\sqrt{f}$</li>
    <li>Kondisi berhenti: $|x_{k+1} - x_k| &lt; 10^{-8}$</li>
    <li>Kecepatan konvergensi luar biasa (cukup 2-3 iterasi!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memulai iterasi Colebrook dari persamaan Haaland membuat fungsi hanya butuh 2 sampai 3 putaran untuk mencapai ketelitian mesin ganda ($10^{-10}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan $x = 1/\sqrt{f}$: $x_{k+1} = -2,0 \log_{10}\left(\frac{\varepsilon/D}{3,7} + \frac{2,51 x_k}{Re}\right)$; $f = 1 / x^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $Re = 2\times 10^5$ dan $\varepsilon/D = 0,0005$, Haaland memberi $f_0 = 0,0192$ ($x_0 = 7,217$). Iterasi 1 memberi $x_1 = 7,210$ ($f_1 = 0,01924$); iterasi 2 langsung konvergen tepat! Latihan: mengapa memakai <code>math.log10</code> bukan <code>math.log</code> di Python? Jawaban: <code>math.log</code> di Python adalah logaritma natural (<code>ln</code>), yang akan memberikan hasil salah besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Newton-Raphson pada jaringan besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mengotomatisasi Bab 5.C. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>log()</code> (basis $e$) alih-alih <code>log10()</code> dalam kode Colebrook.</p>
</details>
<details>
<summary><h3>B. Membandingkan galat relatif Blasius, Haaland, dan Swamee-Jain</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.B: Memilih korelasi eksplisit paling akurat sesuai rentang $Re$ dan $\varepsilon/D$ yang dihadapi. Batas: Tidak membandingkan rumus Chen, Serghides, atau Zigrang-Sylvester.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih korelasi eksplisit paling akurat sesuai rentang $Re$ dan $\varepsilon/D$ yang dihadapi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel perbandingan terhadap Colebrook pada $Re = 10^4, 10^5, 10^6, 10^7$</li>
    <li>Haaland umumnya memiliki galat $< 1,5\%$ pada rentang sangat luas</li>
    <li>Swamee-Jain memiliki galat $< 1,5\text{--}2\%$ di rentang $5000 \le Re \le 10^8$</li>
    <li>Blasius hanya akurat di pipa halus ($\varepsilon/D = 0$) dan $Re &lt; 10^5$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui besarnya galat maksimum tiap rumus eksplisit membuat kita percaya diri memilih formula yang paling sederhana tanpa mengorbankan ketepatan rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat relatif: $\epsilon_r = \frac{|f_{\text{aproks}} - f_{\text{Colebrook}}|}{f_{\text{Colebrook}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $Re = 10^5$ dan pipa halus ($\varepsilon/D = 0$), Colebrook memberi $0,0180$, Blasius $0,0178$ ($-1,1\%$), dan Haaland $0,0178$ ($-1,1\%$). Tetapi pada $Re = 10^7$ pipa halus, Colebrook $0,0081$, Haaland $0,0081$ ($0\%$), sedangkan Blasius $0,0056$ ($-31\%$!). Latihan: rumus mana yang terbaik untuk spreadsheet sederhana pipa baja umum? Jawaban: Haaland atau Swamee-Jain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan rumus Chen, Serghides, atau Zigrang-Sylvester.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.B-5.D. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Blasius pada pipa industri besar dengan $Re = 5 \times 10^6$.</p>
</details>
<details>
<summary><h3>C. Uji unit otomatis fungsi <code>friction_factor(Re, eps_D)</code></h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.C: Menjamin fungsi faktor gesekan tidak mengalami crash pada kasus batas ($Re \le 0$, $\varepsilon = 0$). Batas: Tidak mencakup pustaka Python CFD khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjamin fungsi faktor gesekan tidak mengalami crash pada kasus batas ($Re \le 0$, $\varepsilon = 0$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penanganan $Re &lt; 2300$: kembalikan $64 / Re$ langsung</li>
    <li>Penanganan $Re$ di zona transisi ($2300\text{--}4000$): beri peringatan atau mode konservatif turbulen</li>
    <li>Penanganan $\varepsilon/D = 0$ (pipa halus sempurna) tanpa pembagian nol</li>
    <li>Penanganan input tidak valid (<code>Re <= 0</code>, <code>eps_D &lt; 0</code>)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi perhitungan pipa yang dipakai berulang di berbagai proyek harus dilengkapi validasi batas sehingga tidak menghasilkan <code>ZeroDivisionError</code> atau <code>NaN</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga kasus uji wajib: (1) <code>Re=1000</code> $\rightarrow 0,064$; (2) <code>Re=1e5, eps_D=0.002</code> $\rightarrow 0,0251$; (3) <code>Re=1e7, eps_D=0.01</code> $\rightarrow 0,0379$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah script lupa cabang <code>if Re &lt; 2300</code>, memasukkan <code>Re = 500</code> ke rumus Haaland akan menghasilkan $f \approx 0,06$ (bukan $0,128$ yang benar, salah lebih dari $50\%$!). Latihan: mengapa pengujian kasus ekstrem <code>eps_D = 0</code> penting? Jawaban: memastikan tidak ada kesalahan logaritma <code>log10(0)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pustaka Python CFD khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan komputasi desain pipa. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan cabang laminar saat menulis rumus Swamee-Jain tunggal di Excel.</p>
</details>
<details>
<summary><h3>D. Menghitung debit $Q$ dan diameter $D$ dengan rumus eksplisit Swamee-Jain</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.D: Menyelesaikan masalah Tipe 2 dan Tipe 3 dalam satu baris rumus spreadsheet. Batas: Tidak berlaku jika kerugian minor mendominasi (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah Tipe 2 dan Tipe 3 dalam satu baris rumus spreadsheet.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk eksplisit debit $Q$ tanpa menebak $f$</li>
    <li>Bentuk eksplisit diameter $D$ tanpa menebak $f$</li>
    <li>Ketelitian khas $\pm 2\%$ untuk $D$ dan $Q$ dibanding iterasi penuh Colebrook</li>
    <li>Selalu lakukan 1 langkah verifikasi silang $Re$ setelah hasil diperoleh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada perencanaan awal puluhan jalur pipa, rumus eksplisit Swamee-Jain menghemat waktu luar biasa dibanding menjalankan iterasi manual untuk setiap segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D = 0,66 \left[\varepsilon^{1,25}\left(\frac{L Q^2}{g h_f}\right)^{4,75} + \nu Q^{9,4}\left(\frac{L}{g h_f}\right)^{5,2}\right]^{0,04}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggunakan parameter Bab 7.C ($Q = 0,02, L = 100, h_f = 5, \varepsilon = 0,000045, \nu = 10^{-6}$), rumus Swamee-Jain langsung menghasilkan $D \approx 0,104$ m dalam satu kali hitung! Latihan: mengapa langkah verifikasi <code>Re</code> akhir tetap wajib? Jawaban: untuk memastikan aliran benar-benar turbulen ($Re &gt; 4000$) dan nilai $\varepsilon/D$ berada dalam rentang valid Swamee-Jain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku jika kerugian minor mendominasi (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat Bab 7.B dan 7.C. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengetik tanda kurung atau pangkat pecahan <code>0,04</code> di Excel.</p>
</details>
<details>
<summary><h3>E. Penggunaan praktis diagram garis energi (EGL) dan gradien hidrolik (HGL)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 11.E: Memvisualisasikan penurunan tekanan sepanjang pipa lurus memakai kemiringan garis energi. Batas: Tidak membahas lonjakan EGL akibat pompa dan jatuh mendadak akibat katup secara lengkap (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvisualisasikan penurunan tekanan sepanjang pipa lurus memakai kemiringan garis energi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>EGL (Energy Grade Line): $z + p/(\rho g) + V^2/(2g)$</li>
    <li>HGL (Hydraulic Grade Line): $z + p/(\rho g)$</li>
    <li>Selisih vertikal EGL dan HGL adalah head kecepatan $V^2/(2g)$</li>
    <li>Pada pipa lurus seragam, kemiringan EGL dan HGL sejajar sebesar $h_f / L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menggambar EGL dan HGL membuat kita langsung melihat di titik mana tekanan pipa turun di bawah tekanan atmosfer (risiko kavitasi atau terhisapnya kotoran).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kemiringan gesekan: $S_f = \frac{h_f}{L} = f \frac{V^2}{2 g D}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah pipa panjang naik melewati puncak bukit sehingga garis elevasi pipa menembus ke atas garis HGL, tekanan di puncak bukit bernilai vakum (negatif gauge)! Latihan: bagaimana arah kemiringan EGL sepanjang arah aliran jika tidak ada pompa? Jawaban: selalu menurun ke arah aliran karena energi mekanik selalu berkurang oleh gesekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lonjakan EGL akibat pompa dan jatuh mendadak akibat katup secara lengkap (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca ke studi kasus penuh Bab 14-15. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar HGL naik sendiri ke arah aliran di pipa lurus tanpa adanya pompa.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Fluida Non-Newtonian dan Pengantar Aliran Khusus di Pipa</h2></summary>
<p><strong>Catatan:</strong> Bab 12 mencakup 5 subbab (A s.d. E) dengan fokus pada Fluida Non-Newtonian dan Pengantar Aliran Khusus di Pipa: Membedakan perilaku viskositas fluida industri nyata yang tidak mematuhi hukum Newton sederhana hingga Menerapkan hukum Hagen-Poiseuille pada saluran berdiameter puluhan hingga ratusan mikrometer.</p>
<details>
<summary><h3>A. Pengenalan fluida Bingham plastic, pseudoplastik, dan dilatan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.A: Membedakan perilaku viskositas fluida industri nyata yang tidak mematuhi hukum Newton sederhana. Batas: Tidak membahas fluida viskoelastik Weissenberg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perilaku viskositas fluida industri nyata yang tidak mematuhi hukum Newton sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Newtonian ($n = 1$): air, udara, oli mineral murni ($\tau = \mu \dot{\gamma}$)</li>
    <li>Pseudoplastik / shear-thinning ($n &lt; 1$): cat, saus, darah, polimer</li>
    <li>Dilatan / shear-thickening ($n &gt; 1$): campuran pati jagung pekat</li>
    <li>Bingham plastic: pasta gigi, lumpur pengeboran ($\tau = \tau_y + \mu_p \dot{\gamma}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak fluida industri seperti bubur kertas, lumpur tambang, dan produk pangan memiliki tegangan geser yang tidak sebanding lurus dengan laju geser sehingga butuh model aliran khusus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Power-law: $\tau = K \dot{\gamma}^n$. Bingham: $\tau = \tau_y + \mu_p \dot{\gamma}$ (untuk $\tau &gt; \tau_y$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pasta gigi tidak mengalir keluar dari pipa tegak saat $\tau &lt; \tau_y$ (yield stress). Begitu ditekan melewati $\tau_y$, ia mulai mengalir seperti cairan kental. Latihan: mengapa cat mudah disapu oleh kuas tetapi tidak menetes dari dinding? Jawaban: cat bersifat shear-thinning ($n &lt; 1$): encer saat digeser cepat kuas, mengental kembali saat diam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fluida viskoelastik Weissenberg.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengantar Buku 06 Bab 16.D. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Hagen-Poiseuille murni pada lumpur pengeboran atau pasta pekat.</p>
</details>
<details>
<summary><h3>B. Profil kecepatan dan jatuh tekanan aliran laminar power-law</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.B: Mengetahui bahwa profil kecepatan fluida shear-thinning lebih tumpul dari parabola Newton. Batas: Tidak membahas korelasi turbulen Dodge-Metzner penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui bahwa profil kecepatan fluida shear-thinning lebih tumpul dari parabola Newton.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus profil: $u(r) = u_{\max}\left[1 - (r/R)^{(n+1)/n}\right]$</li>
    <li>Saat $n = 1$: kembali ke parabola $(1 - (r/R)^2)$</li>
    <li>Saat $n &lt; 1$: profil makin rata di tengah (mendekati plug flow)</li>
    <li>Faktor gesekan laminar tetap $f = 64 / Re_{\text{MR}}$ menggunakan Reynolds Metzner-Reed</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mendefinisikan ulang bilangan Reynolds secara tepat ($Re_{\text{MR}}$), persamaan Darcy-Weisbach dan $f = 64/Re$ tetap dapat digunakan untuk fluida power-law laminar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$Re_{\text{MR}} = \frac{\rho V^{2-n} D^n}{8^{n-1} K \left(\frac{3n+1}{4n}\right)^n}$; $f_{\text{lam}} = \frac{64}{Re_{\text{MR}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fluida pseudoplastik $n = 0,5$, pangkat $(n+1)/n = 3$, sehingga profilnya $1 - (r/R)^3$ (lebih rata di tengah dibandingkan $1 - (r/R)^2$!). Latihan: periksa nilai pangkat saat $n = 0,25$! Jawaban: $(1,25)/0,25 = 5$, profil makin menyerupai sumbat datar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi turbulen Dodge-Metzner penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Buku 06 Bab 16.D di dalam pipa. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $n$ lebih kecil membuat profil kecepatan makin lancip.</p>
</details>
<details>
<summary><h3>C. Aliran gas kecepatan rendah di pipa (batas pendekatan tak kompresibel)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.C: Menentukan kapan rumus Darcy-Weisbach cair boleh dipakai untuk pipa udara atau gas alam. Batas: Tidak membahas penuh persamaan aliran Fanno supersonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan rumus Darcy-Weisbach cair boleh dipakai untuk pipa udara atau gas alam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat aman: jatuh tekanan relatif $\Delta p / p_1 &lt; 10\%$ dan $Ma &lt; 0,3$</li>
    <li>Pada $\Delta p / p_1 &lt; 10\%$, variasi rapat massa gas kecil sehingga $\rho_{\text{avg}}$ akurat</li>
    <li>Jika $\Delta p / p_1 &gt; 10\text{--}20\%$, wajib memakai korelasi aliran gas isotermal atau adiabatik (Fanno)</li>
    <li>Contoh umum: saluran HVAC dan udara tekan tekanan tinggi pipa pendek</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada saluran udara gedung, $\Delta p$ biasanya hanya ratusan pascal dibandingkan tekanan atmosfer $101.325$ Pa ($< 0,5\%$), sehingga pendekatan tak kompresibel sangat akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: jika $\Delta p / p_1 &lt; 0,10$, gunakan $\Delta p = f \frac{L}{D} \frac{\rho_{\text{avg}} V^2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa udara tekan $p_1 = 800$ kPa absolut mengalami jatuh tekanan $\Delta p = 40$ kPa. Rasio $\Delta p/p_1 = 40/800 = 0,05$ ($5\% &lt; 10\%$), sehingga rumus Darcy-Weisbach tak kompresibel tetap akurat! Latihan: jika pipa gas yang sama memanjang hingga $\Delta p = 300$ kPa ($37,5\%$), apakah rumus cair masih sah? Jawaban: tidak, karena gas mengembang dan kecepatannya naik tajam di hilir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penuh persamaan aliran Fanno supersonik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan batas Mach 0,3 dari Buku 06 Bab 7.B dengan aliran pipa. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rapat massa tekanan masuk pada pipa gas panjang yang tekanannya turun separuh.</p>
</details>
<details>
<summary><h3>D. Pengaruh kecepatan erosi dan batas pengangkutan padatan (slurry)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.D: Mengetahui adanya rentang kecepatan aman bila fluida membawa partikel padat tersuspensi. Batas: Tidak membahas perhitungan numerik aliran multifasa CFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengetahui adanya rentang kecepatan aman bila fluida membawa partikel padat tersuspensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Terlalu lambat: partikel mengendap di dasar pipa dan menyumbat penampang</li>
    <li>Terlalu cepat: erosi abrasif dinding siku dan kenaikan tajam rugi tekan</li>
    <li>Kecepatan tipikal pengendapan slurry: sekitar $1,5\text{--}2,5$ m/s tergantung ukuran butir</li>
    <li>Pentingnya menjaga kecepatan di atas kecepatan kritis deposisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa air bersih, makin lambat makin hemat listrik; tetapi pada pipa lumpur tambang atau limbah padat, terlalu lambat justru mematikan aliran akibat endapan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target operasi: $V_{\text{deposisi}} &lt; V &lt; V_{\text{erosi}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa air limbah mengandung pasir halus harus dirancang mengalir minimal $\approx 0,9\text{--}1,2$ m/s agar pasir tetap terbawa suspensi dan tidak menumpuk di bagian dasar pipa horizontal. Latihan: mengapa kemiringan pipa ke bawah membantu mencegah pengendapan? Jawaban: gravitasi ikut mendorong partikel sepanjang dasar pipa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan numerik aliran multifasa CFD.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kompromi kecepatan Bab 7.D. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbesar diameter pipa slurry terlalu besar demi menghemat daya pompa tanpa memeriksa risiko sedimentasi.</p>
</details>
<details>
<summary><h3>E. Aliran laminar pada pipa mikrofluida dan kapiler</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 12.E: Menerapkan hukum Hagen-Poiseuille pada saluran berdiameter puluhan hingga ratusan mikrometer. Batas: Tidak membahas gaya elektro-osmotik (EOF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan hukum Hagen-Poiseuille pada saluran berdiameter puluhan hingga ratusan mikrometer.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada skala mikro ($D &lt; 1$ mm), nilai $Re$ hampir selalu sangat rendah ($< 100$)</li>
    <li>Jatuh tekanan sangat besar akibat faktor $1/D^4$</li>
    <li>Kapan efek slip dinding gas ($Kn &gt; 0,01$) mulai muncul</li>
    <li>Aplikasi: perangkat lab-on-a-chip dan jarum injeksi medis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam chip mikrofluida berdiameter $100\,\mu\text{m}$, aliran air hampir selalu laminar murni sehingga dua cairan yang bertemu dapat mengalir berdampingan tanpa bercampur turbulen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p = \frac{128 \mu L Q}{\pi D^4}$ (untuk cairan kontinum $D \gg 1\,\mu\text{m}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air mengalir $Q = 1\,\mu\text{L/s}$ ($10^{-9}\,\text{m}^3/\text{s}$) melewati saluran mikro $D = 100\,\mu\text{m}$ ($10^{-4}$ m), $L = 0,02$ m. Nilai $Re = 4\rho Q/(\pi \mu D) \approx 12,7$ (laminar murni!). Jatuh tekanan: $\Delta p = 128(10^{-3})(0,02)(10^{-9})/(\pi \cdot 10^{-16}) \approx 8,15$ kPa. Latihan: apakah kekasaran dinding $1\,\mu\text{m}$ memengaruhi $f$ di sana? Jawaban: tidak pada rumus laminar biasa, kecuali menyempitkan diameter efektif $D$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gaya elektro-osmotik (EOF).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 06 Bab 9.C ($Kn$) dengan Buku 07. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari pencampuran cepat turbulen pada saluran chip mikro ber-Reynolds $10$.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Pipa Seri Sederhana dan Transisi ke Jaringan Kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab 13 mencakup 5 subbab (A s.d. E) dengan fokus pada Pipa Seri Sederhana dan Transisi ke Jaringan Kompleks: Menghitung kehilangan gesekan mayor total dari beberapa segmen pipa lurus yang disambung seri hingga Langkah praktis 5 tahap menentukan diameter dan daya pompa untuk proyek pipa lurus.</p>
<details>
<summary><h3>A. Prinsip pipa seri lurus berdiameter bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.A: Menghitung kehilangan gesekan mayor total dari beberapa segmen pipa lurus yang disambung seri. Batas: Tidak membahas kehilangan minor ekspansi/kontraksi tiba-tiba (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung kehilangan gesekan mayor total dari beberapa segmen pipa lurus yang disambung seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Debit sama di seluruh segmen: $Q_1 = Q_2 = Q_3 = Q$</li>
    <li>Total head loss mayor: $h_{f,\text{total}} = \sum h_{f,i} = \sum f_i \frac{L_i}{D_i} \frac{V_i^2}{2g}$</li>
    <li>Perhitungan $Re_i, \varepsilon_i/D_i,$ dan $f_i$ secara terpisah untuk tiap segmen</li>
    <li>Batas cakupan: rugi perubahan diameter (minor) dibahas di Buku 08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa seri berdiameter berbeda, segmen yang paling kecil diameternya hampir selalu menyumbang porsi jatuh tekanan terbesar karena faktor $1/D^5$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_{f,\text{total}} = \frac{8 Q^2}{\pi^2 g} \sum_{i=1}^n \frac{f_i L_i}{D_i^5}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pipa sama panjang ($L = 50$ m) dan sama $f = 0,02$ disambung seri: segmen A berdiameter $D_A = 0,10$ m dan segmen B $D_B = 0,05$ m. Karena $(0,10/0,05)^5 = 32$, segmen B menyumbang <strong>$32$ kali lebih besar</strong> head loss daripada segmen A ($97\%$ dari total!). Latihan: bagaimana cara paling cepat memangkas rugi tekan jalur tersebut? Jawaban: ganti segmen B yang sempit terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kehilangan minor ekspansi/kontraksi tiba-tiba (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Darcy-Weisbach berulang. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira segmen A dan B memiliki nilai $Re$ dan $f$ yang sama padahal diameternya berbeda.</p>
</details>
<details>
<summary><h3>B. Konsep panjang ekivalen ($L_{\text{eq}}$) secara pengantar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.B: Memahami gagasan menyetarakan hambatan lokal atau segmen berbeda ke satu panjang pipa acuan. Batas: Tidak membahas tabel panjang ekivalen katup/fitting (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami gagasan menyetarakan hambatan lokal atau segmen berbeda ke satu panjang pipa acuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menulis $h_f$ segmen 2 sebagai panjang ekivalen pipa 1: $L_{\text{eq},1} = L_2 (f_2/f_1)(D_1/D_2)^5$</li>
    <li>Menyederhanakan perhitungan manual pipa seri panjang</li>
    <li>Menyiapkan intuisi untuk koefisien $K_L$ dan $L_{\text{eq}}$ katup di Buku 08</li>
    <li>Batas: berlaku akurat jika $f$ tidak berubah banyak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsep panjang ekivalen membantu insinyur membayangkan seberapa besar hambatan sebuah pipa sempit jika diterjemahkan ke dalam meter pipa utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{\text{eq},1} = L_2 \frac{f_2}{f_1} \left(\frac{D_1}{D_2}\right)^5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $10$ m pipa berdiameter $0,05$ m ($f$ sama) memiliki hambatan gesek setara dengan $10 \times (0,10/0,05)^5 = 320$ m pipa berdiameter $0,10$ m! Latihan: mengapa panjang ekivalen ini bukan angka tetap jika rezim aliran berubah? Jawaban: karena rasio $f_2/f_1$ dapat berubah terhadap $Re$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel panjang ekivalen katup/fitting (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan menuju kehilangan minor Buku 08. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat $2$ alih-alih $5$ pada perbandingan $(D_1/D_2)$.</p>
</details>
<details>
<summary><h3>C. Konsep pipa paralel sederhana (pengantar pembagian debit)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.C: Memahami syarat keseimbangan debit dan kesamaan jatuh tekanan pada dua cabang pipa identik atau berbeda. Batas: Tidak membahas metode iterasi Hardy-Cross untuk jaringan pipa kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami syarat keseimbangan debit dan kesamaan jatuh tekanan pada dua cabang pipa identik atau berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekekalan massa: $Q_{\text{total}} = Q_1 + Q_2$</li>
    <li>Kesamaan jatuh tekanan antar dua titik simpul: $h_{f,1} = h_{f,2}$</li>
    <li>Implikasi: cabang yang lebih besar/pendek menerima debit lebih besar</li>
    <li>Batas cakupan: tidak membahas jaringan multi-lup Hardy-Cross</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memasang satu pipa baru secara paralel di samping pipa lama dapat melipatgandakan kapasitas aliran dengan jatuh tekanan yang tetap sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_{f,1} = h_{f,2} \Rightarrow \frac{f_1 L_1 Q_1^2}{D_1^5} = \frac{f_2 L_2 Q_2^2}{D_2^5}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika dua pipa identik ($L, D, f$ sama) dipasang paralel, masing-masing membawa $Q/2$ sehingga jatuh tekanan turun menjadi $(1/2)^2 = 1/4$ dari nilai pipa tunggal! Latihan: jika salah satu cabang berdiameter $2\times$ lebih besar ($L, f$ sama), cabang mana yang lebih banyak dialiri? Jawaban: cabang besar menerima $2^{2,5} \approx 5,66\times$ lebih banyak debit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode iterasi Hardy-Cross untuk jaringan pipa kota.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup gambaran aliran pipa majemuk dasar. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap debit selalu terbagi rata $50:50$ pada dua pipa paralel yang berbeda diameter.</p>
</details>
<details>
<summary><h3>D. Menghitung titik kerja sistem pipa dan pompa (kurva sistem)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.D: Menyusun kurva $H_{\text{sistem}}(Q) = \Delta z + c Q^2$ untuk dicocokkan dengan kurva pompa. Batas: Tidak membahas kavitasi NPSH atau pemodelan pompa seri/paralel penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kurva $H_{\text{sistem}}(Q) = \Delta z + c Q^2$ untuk dicocokkan dengan kurva pompa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Head statis ($H_s = z_2 - z_1 + (p_2 - p_1)/(\rho g)$)</li>
    <li>Head dinamis gesekan ($c Q^2$ dari Darcy-Weisbach)</li>
    <li>Titik operasi: perpotongan kurva sistem dan kurva pompa pabrikan</li>
    <li>Dampak penuaan pipa: kurva sistem makin curam sehingga titik kerja bergeser ke debit lebih kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perpotongan antara kurva tahanan pipa dan kurva karakteristik pompa secara langsung menentukan debit nyata yang akan mengalir di lapangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$H_{\text{sistem}}(Q) = H_{\text{statis}} + \left(\frac{8 f L}{\pi^2 g D^5}\right) Q^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tinggi angkat statis $H_s = 10$ m dan rugi gesek pada $Q = 0,02\,\text{m}^3/\text{s}$ adalah $5$ m, maka $H_{\text{sistem}} = 10 + 5 = 15$ m. Pada $Q = 0,04\,\text{m}^3/\text{s}$, rugi gesek naik $4\times$ menjadi $20$ m sehingga $H_{\text{sistem}} = 30$ m. Latihan: mengapa pompa yang dipasang pada sistem dengan $H_s$ besar sulit digantikan oleh pompa kecil meski $Q$ kecil? Jawaban: karena pompa wajib mengatasi $H_s$ minimum sebelum ada satu tetes pun yang mengalir.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kavitasi NPSH atau pemodelan pompa seri/paralel penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi desain paling sering dijumpai di industri. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan rugi gesek secara linier terhadap $Q$ saat membuat kurva sistem.</p>
</details>
<details>
<summary><h3>E. Daftar periksa pemilihan ukuran pipa awal untuk insinyur</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 13.E: Langkah praktis 5 tahap menentukan diameter dan daya pompa untuk proyek pipa lurus. Batas: Tidak mencakup analisis tegangan termal dan penyangga pipa (pipe stress analysis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Langkah praktis 5 tahap menentukan diameter dan daya pompa untuk proyek pipa lurus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Tetapkan debit desain $Q$, panjang $L$, beda elevasi $\Delta z$, dan suhu terdingin/terpanas</li>
    <li>2. Pilih perkiraan diameter awal dari batas kecepatan aman ($1,5\text{--}3,0$ m/s untuk air)</li>
    <li>3. Hitung $Re$, $\varepsilon/D$, $f$, dan $h_f$ (pastikan di luar zona transisi $2300\text{--}4000$)</li>
    <li>4. Periksa daya poros pompa $P = \rho g Q H / \eta_p$ dan daya saat startup dingin</li>
    <li>5. Tambahkan margin rugi minor (Buku 08) dan penuaan pipa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa berurutan ini memastikan tidak ada aspek fisika, mulai dari rezim transisi, suhu dingin, hingga ukuran nominal pipa, yang terlewat sebelum gambar konstruksi disetujui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan inti: <code>Q, L, T -> D_awal -> Re & eps/D -> f & h_f -> H_total & P_pompa</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk air $Q = 0,02\,\text{m}^3/\text{s}$, kecepatan awal $V = 2$ m/s memberi $D = \sqrt{4(0,02)/(2\pi)} = 0,113$ m (DN100 atau DN125). Dari sana baru dihitung $Re$ dan $h_f$ akurat. Latihan: mengapa margin penuaan pipa penting sebelum memesan motor listrik? Jawaban: supaya daya motor tetap mencukupi 10 tahun kemudian saat kerak mulai menebal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tegangan termal dan penyangga pipa (pipe stress analysis).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan masuk ke studi kasus penuh Bab 14. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan motor listrik tepat sama persis dengan daya teoritis pipa baru tanpa faktor keamanan.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Studi Kasus 1: Perancangan Pipa Distribusi Air Bersih</h2></summary>
<p><strong>Catatan:</strong> Bab 14 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus 1: Perancangan Pipa Distribusi Air Bersih: Menetapkan data rancangan lengkap jalur pipa distribusi air dari tandon bawah ke tangki atas hingga Menyusun tabel ringkas akhir sebagai standar serah terima rekayasa.</p>
<details>
<summary><h3>A. Deskripsi kasus, spesifikasi geometri, dan sifat fluida</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.A: Menetapkan data rancangan lengkap jalur pipa distribusi air dari tandon bawah ke tangki atas. Batas: Tidak mencakup kalkulasi katup/siku (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan data rancangan lengkap jalur pipa distribusi air dari tandon bawah ke tangki atas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Debit desain: $Q = 0,025\,\text{m}^3/\text{s}$ ($90\,\text{m}^3/\text{jam}$)</li>
    <li>Panjang pipa baja komersial baru: $L = 250$ m ($\varepsilon = 0,045$ mm)</li>
    <li>Beda elevasi statis: $\Delta z = 18$ m; kedua tangki terbuka ke atmosfer ($p_1 = p_2$)</li>
    <li>Suhu operasi air: $20\,^\circ$C ($\rho = 998\,\text{kg/m}^3, \mu = 1,002 \times 10^{-3}$ Pa·s)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Studi kasus lengkap ini menelusuri setiap angka mulai dari pemilihan diameter awal hingga perhitungan daya motor dan evaluasi kondisi pipa tua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Energi total: $H_{\text{pump}} = \Delta z + h_f$ (kerugian minor diabaikan pada buku ini dan ditambahkan di Buku 08).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan target awal $V \approx 2,0$ m/s, luas yang dibutuhkan $A = 0,025/2,0 = 0,0125\,\text{m}^2 \Rightarrow D \approx 0,126$ m ($126$ mm). Maka kita bandingkan opsi pipa DN100 (ID $\approx 0,102$ m) dan DN125 (ID $\approx 0,128$ m). Latihan: mengapa kedua tangki terbuka menyederhanakan suku tekanan pada persamaan energi? Jawaban: karena $p_1 = p_2 = p_{\text{atm}}$ dan $V_1 \approx V_2 \approx 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi katup/siku (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan alur Bab 13.E secara nyata. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $V_1 = V_2$ berbeda tinggi pada tangki berdiameter sangat besar.</p>
</details>
<details>
<summary><h3>B. Perhitungan lengkap $Re, \varepsilon/D, f,$ dan $h_f$ untuk DN100 vs DN125</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.B: Membandingkan secara kuantitatif lonjakan rugi gesek jika memilih pipa satu ukuran lebih kecil. Batas: Belum mencakup biaya awal pembelian pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan secara kuantitatif lonjakan rugi gesek jika memilih pipa satu ukuran lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>DN100 ($D = 0,102$ m): $V = 3,06$ m/s, $Re = 3,11 \times 10^5$, $\varepsilon/D = 0,00044$</li>
    <li>DN125 ($D = 0,128$ m): $V = 1,94$ m/s, $Re = 2,48 \times 10^5$, $\varepsilon/D = 0,00035$</li>
    <li>Hitung $f$ menggunakan Haaland dan $h_f$ dengan Darcy-Weisbach</li>
    <li>Bandingkan nilai $h_f$ dan rasio kecepatannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan diameter dalam sebesar hanya $26$ mm (antara DN100 dan DN125) berdampak sangat besar pada head loss dan biaya listrik pompa selama bertahun-tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Haaland: $f = \{-1,8\log_{10}[(\frac{\varepsilon/D}{3,7})^{1,11} + \frac{6,9}{Re}]\}^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): pada <strong>DN100</strong>, $f \approx 0,0178 \Rightarrow h_f = 0,0178(250/0,102)(3,06^2/19,62) \approx 20,8$ m! Pada <strong>DN125</strong>, $f \approx 0,0175 \Rightarrow h_f = 0,0175(250/0,128)(1,94^2/19,62) \approx 6,55$ m! Latihan: berapa meter head loss yang dihemat dengan memilih DN125? Jawaban: $20,8 - 6,55 = 14,25$ m (turun $68\%$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup biaya awal pembelian pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.D dan Bab 7.A secara langsung. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih DN100 hanya karena harga pipanya sedikit lebih murah tanpa menghitung selisih $h_f$.</p>
</details>
<details>
<summary><h3>C. Pemilihan daya pompa dan evaluasi efisiensi energi tahunan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.C: Menghitung penghematan biaya listrik per tahun dari keputusan memilih DN125. Batas: Tidak membahas suku bunga diskonto NPV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penghematan biaya listrik per tahun dari keputusan memilih DN125.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total head DN100: $18 + 20,8 = 38,8$ m; total head DN125: $18 + 6,55 = 24,55$ m</li>
    <li>Daya poros ($\eta_p = 0,75$): $P = \rho g Q H / \eta_p$</li>
    <li>Selisih daya listrik bila beroperasi $4000$ jam/tahun</li>
    <li>Kenaikan nilai investasi jangka panjang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam siklus hidup instalasi pompa industri, biaya listrik sering kali menyumbang lebih dari $80\%$ total biaya kepemilikan dibandingkan harga beli pompa dan pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{shaft}} = \frac{\rho g Q H}{\eta_p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan $\rho g Q = 998(9,81)(0,025) = 244,8$ N/s: <strong>DN100</strong> membutuhkan $P = 244,8(38,8)/0,75 \approx 12,66$ kW. <strong>DN125</strong> membutuhkan $P = 244,8(24,55)/0,75 \approx 8,01$ kW (hemat $4,65$ kW!). Dalam $4000$ jam/tahun, penghematan energi mencapai <strong>$18.600$ kWh/tahun</strong>! Latihan: jika tarif listrik Rp $1.500$/kWh, berapa penghematan tahunan? Jawaban: Rp $27,9$ juta setiap tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku bunga diskonto NPV.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.E dan Bab 7.D. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jam operasi pompa per tahun saat membandingkan dua diameter pipa.</p>
</details>
<details>
<summary><h3>D. Uji kepekaan penuaan pipa DN125 setelah 15 tahun</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.D: Menghitung ulang head loss DN125 bila kekasaran meningkat $10\times$ ($\varepsilon = 0,45$ mm). Batas: Tidak menghitung penyempitan diameter akibat kerak kapur tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung ulang head loss DN125 bila kekasaran meningkat $10\times$ ($\varepsilon = 0,45$ mm).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekasaran baru $\varepsilon/D = 0,45/128 = 0,00352$</li>
    <li>Hitung faktor gesekan baru $f_{\text{tua}}$ dengan Haaland</li>
    <li>Hitung $h_{f,\text{tua}}$ dan total head baru</li>
    <li>Verifikasi apakah motor pompa awal tetap mencukupi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa kondisi pipa tua memastikan pompa tidak kekurangan head sepuluh tahun setelah proyek selesai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $\varepsilon/D$ baru ke rumus Haaland pada $Re = 2,48 \times 10^5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\varepsilon/D = 0,00352$ dan $Re = 2,48\times 10^5$, Haaland memberi $f_{\text{tua}} \approx 0,0279$ (naik $59\%$ dari $0,0175$!). Maka $h_{f,\text{tua}} = 6,55 \times (0,0279/0,0175) \approx 10,44$ m, sehingga head total menjadi $18 + 10,44 = 28,44$ m ($P \approx 9,28$ kW). Latihan: jika kita memesan motor $11$ kW sejak awal (bukan $8$ kW pas-pasan), apakah motor aman setelah 15 tahun? Jawaban: ya, masih ada margin daya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung penyempitan diameter akibat kerak kapur tebal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 6.D. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan motor $7,5$ kW yang langsung overload saat kekasaran pipa mulai naik.</p>
</details>
<details>
<summary><h3>E. Ringkasan laporan desain dan rekomendasi akhir</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 14.E: Menyusun tabel ringkas akhir sebagai standar serah terima rekayasa. Batas: Tidak mencakup dokumen tender pengadaan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun tabel ringkas akhir sebagai standar serah terima rekayasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi final: pilih DN125 baja komersial (atau PVC halus bila tekanan sesuai)</li>
    <li>Kecepatan $1,94$ m/s (berada di rentang ideal $1,5\text{--}3,0$ m/s)</li>
    <li>Head desain awal $24,6$ m, cadangan pipa tua $28,4$ m (motor $11$ kW)</li>
    <li>Tindak lanjut wajib: tambahkan kerugian minor katup/siku menggunakan Buku 08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan desain yang baik memuat asumsi fluida, hasil baru vs tua, margin motor, dan batasan perhitungan (belum mencakup kerugian minor) secara transparan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arsip parameter: <code>[Q | L | ID | eps | Re | f | hf | H_total | P_motor]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencantumkan catatan 'belum termasuk rugi minor 6 siku dan 2 katup; lihat Buku 08' menghindarkan salah paham saat gambar dilanjutkan oleh tim pemipaan. Latihan: mengapa pipa PVC halus bertekanan cukup sering dipertimbangkan untuk air dingin $20\,^\circ$C? Jawaban: kekasarannya nyaris nol dan tahan korosi sehingga nilai $f$ tetap rendah sepanjang umur pakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dokumen tender pengadaan pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 1. Rujukan: Çengel &amp; Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan angka total head tanpa mencantumkan apakah kerugian minor sudah termasuk.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Studi Kasus 2: Aliran Minyak Kental dan Pengaruh Suhu</h2></summary>
<p><strong>Catatan:</strong> Bab 15 mencakup 5 subbab (A s.d. E) dengan fokus pada Studi Kasus 2: Aliran Minyak Kental dan Pengaruh Suhu: Menetapkan data sistem oli pada suhu operasi normal ($60\,^\circ$C) dan start dingin ($15\,^\circ$C) hingga Merangkum kontras desain pipa fluida encer ber-Re tinggi dan fluida kental ber-Re rendah.</p>
<details>
<summary><h3>A. Spesifikasi jalur pipa oli pelumas dan perubahan viskositas</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.A: Menetapkan data sistem oli pada suhu operasi normal ($60\,^\circ$C) dan start dingin ($15\,^\circ$C). Batas: Tidak membahas pemodelan konduksi panas dinding pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan data sistem oli pada suhu operasi normal ($60\,^\circ$C) dan start dingin ($15\,^\circ$C).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Debit target: $Q = 0,004\,\text{m}^3/\text{s}$ ($240$ L/menit)</li>
    <li>Pipa baja horizontal: $D = 0,060$ m, $L = 60$ m</li>
    <li>Sifat oli panas ($60\,^\circ$C): $\rho = 870\,\text{kg/m}^3, \mu = 0,020$ Pa·s</li>
    <li>Sifat oli dingin ($15\,^\circ$C): $\rho = 890\,\text{kg/m}^3, \mu = 0,160$ Pa·s ($8\times$ lebih kental!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari air, sistem oli pelumas wajib dianalisis di dua ekstrem suhu karena perbedaan viskositasnya dapat mengubah rezim maupun melambungkan tekanan pompa berlipat-lipat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kecepatan rata-rata: $V = 4(0,004)/(\pi \cdot 0,060^2) \approx 1,415$ m/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suhu $60\,^\circ$C, nilai $Re = 870(1,415)(0,060)/0,020 \approx 3693$ (zona transisi!). Pada suhu $15\,^\circ$C, $Re = 890(1,415)(0,060)/0,160 \approx 472$ (laminar murni!). Latihan: mengapa kasus ini sangat menarik untuk perancang pipa? Jawaban: dalam satu tahun, pipa yang sama melintasi dua rezim aliran berbeda!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan konduksi panas dinding pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 3.D dan Bab 9.B. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung kondisi suhu panas $60\,^\circ$C tanpa memeriksa start dingin $15\,^\circ$C.</p>
</details>
<details>
<summary><h3>B. Perhitungan jatuh tekanan dan daya saat start dingin ($15\,^\circ$C)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.B: Menghitung $\Delta p$ laminar menggunakan Hagen-Poiseuille dan mengecek rating pompa. Batas: Tidak membahas viskositas non-Newtonian oli pada suhu sub-nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\Delta p$ laminar menggunakan Hagen-Poiseuille dan mengecek rating pompa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada $Re = 472$ (laminar murni), $f = 64/472 = 0,1356$</li>
    <li>Perhitungan $\Delta p = 32 \mu L V / D^2$</li>
    <li>Perhitungan panjang masuk laminar $L_h = 0,05 Re D$</li>
    <li>Kebutuhan daya poros pompa pada start dingin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat oli masih dingin, panjang masuk laminar memanjang hingga $0,05(472)(0,060) = 1,42$ m (masih sangat kecil dibanding $L = 60$ m), sehingga rumus berkembang penuh sangat akurat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p_{\text{dingin}} = \frac{32(0,160)(60)(1,415)}{0,060^2} \approx 120,7$ kPa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: daya hidraulik saat start dingin adalah $P_h = Q \Delta p = 0,004 \times 120700 \approx 483$ W. Dengan efisiensi pompa gear di oli kental ($\eta_p = 0,65$), daya poros mencapai $483/0,65 \approx 743$ W. Latihan: periksa apakah rumus Darcy-Weisbach dengan $f = 0,1356$ memberi $\Delta p$ yang persis sama! Jawaban: $0,1356(1000)(890 \cdot 1,415^2 / 2) \approx 120,8$ kPa (identik!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas viskositas non-Newtonian oli pada suhu sub-nol.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2.B dan 2.C secara penuh. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $f$ dari Haaland pada $Re = 472$.</p>
</details>
<details>
<summary><h3>C. Perhitungan konservatif di zona transisi ($60\,^\circ$C, $Re = 3693$)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.C: Membandingkan estimasi laminar vs turbulen di $Re = 3693$ untuk menjamin keputusan desain aman. Batas: Tidak membahas pemanas listrik dalam tangki oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan estimasi laminar vs turbulen di $Re = 3693$ untuk menjamin keputusan desain aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bila dipaksa laminar: $f = 64/3693 = 0,0173 \Rightarrow \Delta p \approx 15,1$ kPa</li>
    <li>Bila diperlakukan turbulen halus (Blasius): $f = 0,316(3693)^{-0,25} = 0,0405 \Rightarrow \Delta p \approx 35,3$ kPa</li>
    <li>Selisih faktor lebih dari $2,3\times$ antara dua asumsi!</li>
    <li>Rekomendasi: perbaiki ukuran pipa atau gunakan nilai konservatif turbulen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena pada $Re = 3693$ aliran berada tepat di ujung atas zona transisi, memakai nilai turbulen ($35,3$ kPa) mencegah pompa kehabisan tekanan bila getaran pabrik memicu turbulensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selisih: $\Delta p_{\text{turb}} = 35,3$ kPa vs $\Delta p_{\text{lam}} = 15,1$ kPa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan memakai $35,3$ kPa (dan membandingkannya terhadap $120,7$ kPa saat dingin), terlihat bahwa bahkan jika $60\,^\circ$C menjadi turbulen, kondisi start dingin $15\,^\circ$C tetap merupakan kasus terberat. Latihan: bila diameter diperbesar ke $0,08$ m, ke mana nilai $Re$ bergeser? Jawaban: turun menjadi $3693 \times (0,06/0,08) = 2770$ (masih transisi; perlu $0,10$ m agar aman laminar $2216$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemanas listrik dalam tangki oli.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara nyata bahaya Bab 3.D. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus laminar di $Re = 3693$ dan mengira itu adalah jatuh tekanan maksimum.</p>
</details>
<details>
<summary><h3>D. Strategi mitigasi cold start pada instalasi minyak industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.D: Menerapkan rekayasa praktis untuk melindungi pompa dan pipa saat fluida sangat kental. Batas: Tidak membahas standar perpipaan ASME B31.3 penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rekayasa praktis untuk melindungi pompa dan pipa saat fluida sangat kental.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemanasan awal tangki (immersion heater) hingga suhu minimum kerja ($35\,^\circ$C)</li>
    <li>Penggunaan katup relief bypass (PRV) pada pompa perpindahan positif</li>
    <li>Penggunaan VFD untuk menaikkan kecepatan pompa perlahan saat oli mulai hangat</li>
    <li>Pembesaran ukuran pipa hisap agar tidak terjadi kavitasi atau starvation</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pompa oli perpindahan positif (gear pump), penyumbatan viskos saat start dingin akan menaikkan tekanan tanpa batas hingga memecahkan pipa atau memutus kopling bila tanpa katup relief.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Target start aman: batasi tekanan $< P_{\max,\text{rating}}$ dengan PRV + VFD ramping.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menyetel katup relief pada $150$ kPa memastikan meskipun oli membeku di pagi hari $5\,^\circ$C, tekanan pipa tidak pernah melewati batas aman segel. Latihan: mengapa pompa sentrifugal kurang efisien daripada gear pump untuk oli sangat kental ($\mu > 0,1$ Pa·s)? Jawaban: gesekan viskos di dalam impeller memakan energi sangat besar sehingga efisiensi pompa sentrifugal anjlok drastis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar perpipaan ASME B31.3 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Studi Kasus 2. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang pompa gear tanpa katup relief tekanan di jalur oli kental.</p>
</details>
<details>
<summary><h3>E. Evaluasi perbedaan signifikan antara desain air vs oli</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 15.E: Merangkum kontras desain pipa fluida encer ber-Re tinggi dan fluida kental ber-Re rendah. Batas: Tidak membahas fluida kriogenik gas alam cair (LNG).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kontras desain pipa fluida encer ber-Re tinggi dan fluida kental ber-Re rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Air umumnya turbulen, sensitif pada $\varepsilon/D$ dan $1/D^5$, kurang peka pada suhu kecil</li>
    <li>Oli umumnya laminar/transisi, kebal terhadap $\varepsilon/D$, sangat peka pada suhu dan $1/D^4$</li>
    <li>Strategi penghematan listrik air: perbesar $D$ dan jaga kehalusan dinding</li>
    <li>Strategi penghematan listrik oli: jaga suhu operasi hangat dan hindari zona transisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui mana tuas penghematan terbesar untuk setiap jenis fluida menghindarkan insinyur dari investasi salah sasaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Air (turbulen kasar): $\Delta p \propto f(\varepsilon/D) L Q^2 / D^5$. Oli (laminar): $\Delta p \propto \mu(T) L Q / D^4$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memoles bagian dalam pipa oli laminar tidak menurunkan jatuh tekanan sedikit pun, tetapi memanaskan oli $15\,^\circ$C dapat memangkas jatuh tekanan hingga separuhnya! Latihan: sebaliknya, apa yang lebih efektif untuk pipa air beton kasar: memanaskan air atau memperbesar diameter $25\%$? Jawaban: memperbesar diameter $25\%$ memangkas $h_f$ sebesar $1/1,25^5 \approx 0,33$ (turun $67\%$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fluida kriogenik gas alam cair (LNG).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terpadu Bab 16. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan intuisi desain pipa air secara mentah pada jalur minyak berat.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Ringkasan Lintas Rezim dan Diagnosis Masalah Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab 16 mencakup 5 subbab (A s.d. E) dengan fokus pada Ringkasan Lintas Rezim dan Diagnosis Masalah Lapangan: Menyajikan seluruh rumus profil, $L_h$, $f$, $\alpha$, dan sensitivitas dalam satu tabel hingga Menjelaskan secara jelas bahwa total head loss instalasi nyata adalah $h_{L,\text{total}} = h_f + \sum h_{m}$.</p>
<details>
<summary><h3>A. Matriks perbandingan penuh laminar vs transisi vs turbulen</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.A: Menyajikan seluruh rumus profil, $L_h$, $f$, $\alpha$, dan sensitivitas dalam satu tabel. Batas: Tidak mencakup aliran gas supersonik atau aliran dua fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan seluruh rumus profil, $L_h$, $f$, $\alpha$, dan sensitivitas dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria $Re$: $< 2300$, $2300\text{--}4000$, $> 4000$</li>
    <li>Profil $u(r)$: parabola ($V/u_{\max} = 0,5$) vs tumpul ($V/u_{\max} \approx 0,82$)</li>
    <li>Faktor gesekan $f$: $64/Re$ vs tidak tentu vs Haaland/Colebrook/Moody</li>
    <li>Sensitivitas $\Delta p$: $\propto Q$ (laminar) vs $\propto Q^{1,75\text{--}2}$ (turbulen)</li>
    <li>Sensitivitas $\varepsilon/D$: nol (laminar) vs sangat tinggi (kasar penuh)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks perbandingan ini merupakan rangkuman inti seluruh Buku 07 yang siap ditempel sebagai referensi cepat di meja kerja rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu mulai setiap analisis dengan menghitung $Re_D$ dan $\varepsilon/D$ sebelum membuka rumus lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $Re = 1000$ ($\varepsilon/D = 0,01$), nilai $f = 64/1000 = 0,064$ (tidak peduli kekasaran); pada $Re = 10^6$ ($\varepsilon/D = 0,01$), $f \approx 0,0379$ (hanya bergantung pada kekasaran). Latihan: mengapa rumus $\Delta p \propto Q^2$ meleset pada aliran laminar? Jawaban: karena pada laminar, $f = 64/Re \propto 1/Q$ sehingga $\Delta p \propto Q$ saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aliran gas supersonik atau aliran dua fasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1-9. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $\alpha = 2,0$ atau $V/u_{\max} = 0,5$ pada pipa turbulen.</p>
</details>
<details>
<summary><h3>B. Pohon keputusan diagnosis ketika debit aktual di lapangan terlalu kecil</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.B: Melacak penyebab turunnya debit tanpa langsung menyalahkan pompa. Batas: Tidak membahas diagnosis getaran bantalan pompa mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak penyebab turunnya debit tanpa langsung menyalahkan pompa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala 1: tekanan tekan pompa sangat tinggi $\Rightarrow$ curigai sumbatan, kerak tebal, atau katup belum terbuka penuh</li>
    <li>Gejala 2: tekanan tekan normal tetapi arus motor rendah $\Rightarrow$ curigai udara terjebak atau arah putaran terbalik</li>
    <li>Gejala 3: debit turun tajam hanya saat pagi hari $\Rightarrow$ curigai kenaikan viskositas akibat suhu dingin</li>
    <li>Gejala 4: bunyi gemeretak seperti kerikil $\Rightarrow$ curigai kavitasi atau rugi tekan pipa hisap tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan tekanan aktual di lapangan dengan prediksi Darcy-Weisbach memungkinkan identifikasi akar masalah dalam hitungan menit tanpa membongkar pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat: ukur <code>p_in</code>, <code>p_out</code>, <code>T_fluida</code>, dan <code>I_motor</code>; bandingkan terhadap kurva desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalur air pendingin baru tiba-tiba hanya mengalir $60\%$ dari debit rencana sementara tekanan keluar pompa malah lebih tinggi dari spesifikasi. Penyebab paling mungkin adalah sumbatan lokal atau katup cek setengah macet, bukan pompa lemah. Latihan: bila tekanan pipa panjang turun tajam pada suhu dingin, fluida jenis apa yang paling mungkin mengalir? Jawaban: minyak atau cairan berviskositas sensitif suhu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis getaran bantalan pompa mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan seluruh konsep Bab 6-9. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti pompa lebih besar sebelum memeriksa apakah ada sumbatan atau katup tertutup sebagian.</p>
</details>
<details>
<summary><h3>C. Mengatasi kebisingan, erosi, dan getaran pada pipa berkecepatan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.C: Menghubungkan kecepatan berlebih dengan kerusakan dinding dan keausan instalasi. Batas: Tidak membahas perancangan peredam suara silencer HVAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kecepatan berlebih dengan kerusakan dinding dan keausan instalasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Erosi mekanis akibat kecepatan tinggi (terutama bila ada pasir halus atau gelembung)</li>
    <li>Kebisingan turbulen dan getaran aliran pada kecepatan $> 4\text{--}5$ m/s untuk air</li>
    <li>Koreksi praktis: naikkan satu ukuran diameter pipa ($V$ turun cepat menurut $1/D^2$)</li>
    <li>Batas kecepatan rekomendasi untuk air, minyak, dan udara HVAC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan diameter satu ukuran saja (misal DN80 ke DN100) memangkas kecepatan aliran hampir $40\%$ dan memotong kebisingan serta erosi secara dramatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kecepatan: $\frac{V_2}{V_1} = \left(\frac{D_1}{D_2}\right)^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pipa air berdiameter $0,05$ m mengalami kebisingan hebat pada $V_1 = 5,0$ m/s. Menaikkan diameter menjadi $0,075$ m menurunkan kecepatan menjadi $5,0(0,05/0,075)^2 \approx 2,22$ m/s (aman dan tenang!). Latihan: berapa kali lipat turunnya head loss pada perubahan tersebut (anggap $f$ tetap)? Jawaban: $(0,075/0,05)^5 = 7,59$ kali lebih kecil!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan peredam suara silencer HVAC.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.D. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lapisan peredam suara luar tanpa memperbaiki kecepatan air yang melampaui batas erosi.</p>
</details>
<details>
<summary><h3>D. Kesalahan fatal paling sering dalam perhitungan pipa industri</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.D: Mendaftar 5 jebakan nomor satu yang paling sering menyebabkan salah desain di lapangan. Batas: Tidak membahas kesalahan pemasangan baut flensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar 5 jebakan nomor satu yang paling sering menyebabkan salah desain di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1. Tertukar faktor gesekan Darcy ($f$) dan Fanning ($C_f = f/4$)</li>
    <li>2. Memakai diameter nominal (NPS) atau OD alih-alih diameter dalam aktual (ID)</li>
    <li>3. Lupa menyamakan satuan kekasaran $\varepsilon$ (mm) dengan diameter $D$ (m)</li>
    <li>4. Menggunakan <code>ln</code> alih-alih <code>log10</code> pada persamaan Colebrook/Haaland</li>
    <li>5. Melupakan efek suhu dingin pada minyak atau melupakan kerugian minor Buku 08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui kelima jebakan klasik ini dan mengeceknya satu per satu sebelum menandatangani laporan mencegah kesalahan bernilai puluhan hingga ratusan juta rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu: <code>[Darcy f | ID aktual | satuan sama | log10 | T ekstrem]</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pipa baja Schedule 40 ukuran 2 inci, diameter luarnya $60,3$ mm tetapi diameter dalamnya hanya $52,5$ mm. Memakai $60,3$ mm alih-alih $52,5$ mm pada rumus $1/D^5$ membuat estimasi head loss terlalu rendah sebesar <strong>50%</strong>! Latihan: mengapa memakai <code>ln</code> dalam Colebrook memberi jawaban meleset? Jawaban: karena $\ln(x) = 2,3026 \log_{10}(x)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan pemasangan baut flensa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sintesis sebelum bank soal Bab 17. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya pada hasil hitungan software tanpa mengecek satuan input ID dan $\varepsilon$.</p>
</details>
<details>
<summary><h3>E. Ringkasan batas cakupan menuju Buku 08 (Kehilangan Minor)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 16.E: Menjelaskan secara jelas bahwa total head loss instalasi nyata adalah $h_{L,\text{total}} = h_f + \sum h_{m}$. Batas: Tidak mencantumkan tabel $K_L$ katup atau sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara jelas bahwa total head loss instalasi nyata adalah $h_{L,\text{total}} = h_f + \sum h_{m}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi mayor ($h_f$): dikupas tuntas di Buku 07</li>
    <li>Rugi minor ($h_m = K_L V^2/(2g)$): milik Buku 08 (katup, siku, tee, ekspansi, kontraksi)</li>
    <li>Kapan rugi minor kecil ($L/D > 1000$, pipa panjang) vs dominan ($L/D < 50$, ruang mesin)</li>
    <li>Persiapan memasuki Buku 08 dengan penguasaan $V$ dan $f$ yang mantap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Buku 07 menuntaskan seluruh perhitungan gesekan sepanjang pipa lurus; di instalasi nyata seperti ruang pompa, puluhan siku dan katup dapat menyamai atau melampaui rugi pipa lurus sehingga wajib dilengkapi Buku 08.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_{L,\text{total}} = f \frac{L}{D} \frac{V^2}{2g} + \sum K_L \frac{V^2}{2g}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jaringan pipa air minum sepanjang $1000$ m ($L/D = 10.000$), rugi mayor ($f L/D \approx 200$) jauh mengalahkan beberapa siku ($\sum K_L \approx 5$). Sebaliknya, pada instalasi ruang pompa sepanjang $5$ m ($L/D = 50$), $\sum K_L$ bisa melebihi $f L/D$! Latihan: di mana Anda mencari nilai $K_L$ katup gerbang dan siku $90^\circ$? Jawaban: di <strong>Buku 08</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan tabel $K_L$ katup atau sambungan.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi ke Buku 08. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $h_f$ pipa lurus ruang mesin pendek sebagai total head loss penuh.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Bank Soal dan Latihan Terpadu Aliran Pipa</h2></summary>
<p><strong>Catatan:</strong> Bab 17 mencakup 5 subbab (A s.d. E) dengan fokus pada Bank Soal dan Latihan Terpadu Aliran Pipa: Melatih ketepatan menghitung kecepatan lokal, debit, jatuh tekanan, dan daya pada $Re < 2300$ hingga Membedakan konversi $u_{\max} \rightarrow V_{\text{avg}}$ pada aliran laminar vs turbulen.</p>
<details>
<summary><h3>A. Latihan aliran laminar: profil parabolik, Hagen-Poiseuille, dan daya</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.A: Melatih ketepatan menghitung kecepatan lokal, debit, jatuh tekanan, dan daya pada $Re < 2300$. Batas: Tidak menyertakan kehilangan minor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih ketepatan menghitung kecepatan lokal, debit, jatuh tekanan, dan daya pada $Re < 2300$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Oli ($\rho = 880, \mu = 0,08$ Pa·s) mengalir $Q = 0,002\,\text{m}^3/\text{s}$ dalam pipa $D = 0,05$ m, $L = 25$ m</li>
    <li>Hitung $V, u_{\max}, Re_D, L_h,$ dan $f$</li>
    <li>Hitung $\Delta p$, $h_f$, dan tegangan geser dinding $\tau_w$</li>
    <li>Hitung daya poros pompa jika $\eta_p = 0,70$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal terpadu ini memverifikasi penguasaan seluruh rumus Bab 1 dan Bab 2 dalam satu alur berurutan tanpa celah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $V = 4Q/(\pi D^2)$, $u_{\max} = 2V$, $\Delta p = 32 \mu L V / D^2$, dan $\tau_w = \Delta p D / (4L)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $A = 1,963\times 10^{-3}\,\text{m}^2$, $V = 1,019$ m/s, $u_{\max} = 2,037$ m/s, $Re = 880(1,019)(0,05)/0,08 = 560$ (laminar!), $L_h = 0,05(560)(0,05) = 1,40$ m, $f = 64/560 = 0,1143$. $\Delta p = 32(0,08)(25)(1,019)/0,0025 = 26.086$ Pa ($26,1$ kPa). $\tau_w = 26086(0,05)/100 = 13,0$ Pa. Daya poros $= 0,002(26086)/0,70 \approx 74,5$ W. Latihan: berapa $u$ pada $r = 0,5 R$? Jawaban: $2,037(1 - 0,25) = 1,528$ m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kehilangan minor.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1 dan Bab 2 secara utuh. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah $Re < 2300$ sebelum menggunakan rumus Hagen-Poiseuille.</p>
</details>
<details>
<summary><h3>B. Latihan soal Tipe 1: air turbulen di pipa baja kasar</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.B: Melatih perhitungan $Re, \varepsilon/D,$ Haaland/Colebrook, dan Darcy-Weisbach. Batas: Tidak mencakup kalkulasi fitting (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan $Re, \varepsilon/D,$ Haaland/Colebrook, dan Darcy-Weisbach.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Air $20\,^\circ$C ($\rho = 998, \mu = 10^{-3}$ Pa·s) mengalir $V = 3,0$ m/s di pipa $D = 0,08$ m, $L = 120$ m</li>
    <li>Kekasaran pipa baja komersial: $\varepsilon = 0,045$ mm</li>
    <li>Hitung $Re_D, \varepsilon/D,$ dan $f$ (Haaland)</li>
    <li>Hitung $h_f$, $\Delta p$, dan kecepatan gesek $u^{\ast}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan ini melatih alur paling umum dalam desain perpipaan industri ketika ukuran pipa dan kecepatan sudah diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $u^{\ast} = \sqrt{\tau_w / \rho} = V \sqrt{f/8}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $Re = 998(3)(0,08)/10^{-3} = 2,395\times 10^5$ (turbulen!), $\varepsilon/D = 0,045/80 = 0,0005625$. Haaland memberi $f \approx 0,0194$. Maka $h_f = 0,0194(120/0,08)(9/19,62) \approx 13,35$ m ($\Delta p \approx 130,7$ kPa). Kecepatan gesek: $u^{\ast} = 3,0 \sqrt{0,0194/8} \approx 0,148$ m/s. Latihan: cek ketebalan sublapisan viskos ($y^+ = 5$)! Jawaban: $y = 5 \times 10^{-6}/0,148 \approx 33,8\,\mu\text{m}$ (lebih tipis dari $\varepsilon = 45\,\mu\text{m}$, sehingga tonjolan sudah mulai mencuat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kalkulasi fitting (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 4, Bab 5, dan Bab 7.A. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengubah $\varepsilon = 0,045$ mm menjadi meter ($0,000045$ m).</p>
</details>
<details>
<summary><h3>C. Latihan soal Tipe 2: mencari debit $Q$ dari jatuh tekanan yang diketahui</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.C: Melatih penyelesaian iteratif 2-3 langkah untuk menemukan $V$ dan $Q$. Batas: Tidak mencakup pompa sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penyelesaian iteratif 2-3 langkah untuk menemukan $V$ dan $Q$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa PVC halus ($\varepsilon = 0$): $D = 0,10$ m, $L = 150$ m, $h_f = 6,0$ m (air $20\,^\circ$C)</li>
    <li>Tebak awal $f = 0,020$, hitung $V_1$ dan $Re_1$</li>
    <li>Perbarui $f_1$ dengan Blasius atau Haaland lalu hitung $V_2$ dan $Q$</li>
    <li>Bandingkan dengan rumus eksplisit Swamee-Jain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Iterasi Tipe 2 melatih kepekaan numerik bahwa nilai $f$ berubah sangat lambat terhadap perubahan kecil $V$, sehingga konvergensi tercapai cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V = \sqrt{\frac{2 g D h_f}{f L}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): tebak $f_0 = 0,020 \Rightarrow V_1 = \sqrt{2(9,81)(0,1)(6)/(0,02 \cdot 150)} = 1,98$ m/s, $Re_1 = 1,98\times 10^5$. Haaland ($\varepsilon=0$) memberi $f_1 = 0,0157$. Perbarui: $V_2 = 1,98 \sqrt{0,020/0,0157} = 2,235$ m/s ($Re_2 = 2,23\times 10^5$). Perbarui sekali lagi: $f_2 = 0,0153 \Rightarrow V_3 = 2,26$ m/s ($Q \approx 0,0178\,\text{m}^3/\text{s}$). Latihan: mengapa $V$ naik saat $f$ diperkecil? Jawaban: karena hambatan gesek mengecil pada energi $h_f$ tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pompa sentrifugal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7.B dan Bab 11.D. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada $V_1$ tanpa memperbarui $f$.</p>
</details>
<details>
<summary><h3>D. Latihan saluran non-lingkaran: saluran udara persegi panjang dan anulus</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.D: Melatih perhitungan $D_h$, $Re_{D_h}$, dan $h_f$ untuk saluran HVAC dan penukar kalor. Batas: Tidak mencakup rugi belokan ducting (Buku 08).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih perhitungan $D_h$, $Re_{D_h}$, dan $h_f$ untuk saluran HVAC dan penukar kalor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran udara persegi panjang $0,50\,\text{m} \times 0,25\,\text{m}$, $L = 40$ m, $Q = 0,75\,\text{m}^3/\text{s}$ ($\rho = 1,2, \nu = 1,5\times 10^{-5}$)</li>
    <li>Hitung $A, P_w, D_h, V, Re_{D_h}$</li>
    <li>Anggap saluran halus ($\varepsilon = 0$); hitung $f$ (Haaland) dan jatuh tekanan $\Delta p$ (Pa)</li>
    <li>Hitung pula $D_h$ untuk anulus $D_o = 0,12$ m dan $D_i = 0,08$ m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan diameter hidraulik membuat rumus yang sama bekerja akurat untuk saluran udara gedung maupun ruang cincin penukar kalor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$D_h = 4A/P_w$; anulus: $D_h = D_o - D_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $A = 0,125\,\text{m}^2$, $P_w = 1,50$ m, $D_h = 4(0,125)/1,50 = 0,333$ m. $V = 0,75/0,125 = 6,0$ m/s. $Re_{D_h} = 6(0,333)/(1,5\times 10^{-5}) = 1,33\times 10^5$. Haaland ($\varepsilon=0$) memberi $f \approx 0,0170$. $\Delta p = 0,0170(40/0,333)(1,2 \cdot 36 / 2) \approx 44,1$ Pa! Untuk anulus: $D_h = 0,12 - 0,08 = 0,04$ m. Latihan: bila aliran laminar di celah sangat lebar ($h = 2$ mm), berapa $D_h$ dan $f Re_{D_h}$? Jawaban: $D_h = 2h = 4$ mm dan $f Re_{D_h} = 96$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi belokan ducting (Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8 secara menyeluruh. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kecepatan $V$ memakai $\pi D_h^2/4$ alih-alih luas aktual $A = a \cdot b$.</p>
</details>
<details>
<summary><h3>E. Latihan konversi kecepatan maksimum sumbu ke debit aliran</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 17.E: Membedakan konversi $u_{\max} \rightarrow V_{\text{avg}}$ pada aliran laminar vs turbulen. Batas: Tidak membahas koreksi dinding tabung Pitot mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konversi $u_{\max} \rightarrow V_{\text{avg}}$ pada aliran laminar vs turbulen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sebuah tabung Pitot di sumbu pipa $D = 0,20$ m membaca $u_{\max} = 4,0$ m/s</li>
    <li>Kasus 1: minyak kental (aliran diketahui laminar)</li>
    <li>Kasus 2: air (aliran diketahui turbulen dengan profil pangkat $n = 7$)</li>
    <li>Bandingkan debit $Q$ dan faktor koreksi energi kinetik $\alpha$ untuk keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fluida dengan pembacaan sensor sumbu yang sama persis dapat membawa debit yang jauh berbeda tergantung bentuk profil kecepatannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laminar: $V = 0,5 u_{\max}$; turbulen ($n=7$): $V = 0,817 u_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (penyelesaian): $A = \pi(0,20)^2/4 = 0,03142\,\text{m}^2$. Pada laminar: $V = 2,0$ m/s $\Rightarrow Q = 0,0628\,\text{m}^3/\text{s}$ ($\alpha = 2,0$). Pada turbulen: $V = 3,27$ m/s $\Rightarrow Q = 0,1027\,\text{m}^3/\text{s}$ ($\alpha \approx 1,06$)! Latihan: mengapa aliran turbulen membawa $63\%$ lebih banyak debit pada $u_{\max}$ yang sama? Jawaban: karena profilnya jauh lebih penuh dan datar di sebagian besar penampang pipa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi dinding tabung Pitot mikro.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1.B, Bab 2.B, dan Bab 4.D. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $u_{\max}$ langsung dengan luas penampang $A$ untuk mencari debit.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Checklist Akhir Penguasaan dan Glosarium Ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab 18 mencakup 5 subbab (A s.d. E) dengan fokus pada Checklist Akhir Penguasaan dan Glosarium Ringkas: Panduan ringkas 6 langkah sebelum mengunci desain atau laporan proyek pipa hingga Mengarahkan pembaca melengkapi perhitungan head loss pipa nyata pada buku berikutnya.</p>
<details>
<summary><h3>A. Daftar periksa eksekusi perhitungan aliran pipa bebas salah</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.A: Panduan ringkas 6 langkah sebelum mengunci desain atau laporan proyek pipa. Batas: Tidak menggantikan kode perancangan bejana tekan dan pipa ASME.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Panduan ringkas 6 langkah sebelum mengunci desain atau laporan proyek pipa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan ID aktual (bukan NPS/OD) dan satuan konsisten SI</li>
    <li>Cek $\rho(T)$ dan $\mu(T)$ pada suhu kerja terdingin maupun terpanas</li>
    <li>Hitung $Re_D$ dan pastikan tidak terjebak di zona transisi $2300\text{--}4000$</li>
    <li>Gunakan faktor gesekan Darcy $f$ ($64/Re$ laminar; Haaland/Colebrook turbulen)</li>
    <li>Cek kecepatan terhadap batas erosi/bising dan margin penuaan pipa</li>
    <li>Tambahkan kerugian minor katup/siku dari Buku 08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menjalankan keenam pemeriksaan ini memangkas hampir seluruh kekeliruan yang lazim terjadi baik di ujian akademik maupun di meja proyek industri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Formula pamungkas: $h_f = f \frac{L}{D} \frac{V^2}{2g}$; pastikan <code>log10</code> dipakai di Colebrook/Haaland.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pemeriksaan akhir sebelum memesan pompa, konfirmasi dua angka kunci: (1) apakah ID pipa sudah benar? (2) apakah kerugian minor dari Buku 08 sudah ditambahkan? Latihan: mengapa pemeriksaan <code>T_terdingin</code> penting pada pipa minyak? Jawaban: viskositas melonjak tajam sehingga daya start bisa berkali lipat lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan kode perancangan bejana tekan dan pipa ASME.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1-17. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perhitungan selesai hanya dengan satu kali hitung pada suhu $20\,^\circ$C.</p>
</details>
<details>
<summary><h3>B. Tabel ringkas rumus utama Buku 07 untuk acuan cepat</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.B: Menyatukan persamaan inti laminar, turbulen, kekasaran, dan saluran non-lingkaran. Batas: Tidak mencantumkan persamaan Fanno gas kompresibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan persamaan inti laminar, turbulen, kekasaran, dan saluran non-lingkaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$Re_D = \rho V D / \mu$; $D_h = 4A/P_w$; $L_{h,\text{lam}} = 0,05 Re D$</li>
    <li>Laminar: $u_{\max} = 2V$; $Q = \pi D^4 \Delta p / (128\mu L)$; $f = 64/Re$; $\alpha = 2$</li>
    <li>Turbulen: $h_f = f(L/D)(V^2/2g)$; Colebrook & Haaland; Blasius $0,316 Re^{-0,25}$</li>
    <li>Universal: $\tau_w = \Delta p D / (4L) = f \rho V^2 / 8$; $u^{\ast} = \sqrt{\tau_w/\rho}$; $y^+ = y u^{\ast} / \nu$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu halaman rumus terpadu ini mempercepat perhitungan lapangan maupun verifikasi silang keluaran perangkat lunak pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ingat selalu rasio konversi: $f_{\text{Darcy}} = 4 C_{f,\text{Fanning}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk mengecek cepat apakah aliran pipa air berada di laminar atau turbulen, cukup ingat pada $D = 0,02$ m air $20\,^\circ$C ($\nu \approx 10^{-6}$), batas $Re = 2300$ hanyalah $V \approx 0,115$ m/s! Latihan: tulis rumus debit celah sejajar Poiseuille! Jawaban: $Q = b h^3 \Delta p / (12\mu L)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan persamaan Fanno gas kompresibel.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan cepat lintas seluruh Buku 07. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur rumus $f = 64/Re$ dengan konstanta $f = 16/Re$.</p>
</details>
<details>
<summary><h3>C. Glosarium istilah utama aliran pipa (Indonesia-Inggris)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.C: Menyelaraskan istilah teknis Buku 07 dengan literatur internasional. Batas: Tidak menjadi kamus teknik hidrolika menyeluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelaraskan istilah teknis Buku 07 dengan literatur internasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Entrance region / daerah masuk hidrodinamik</li>
    <li>Fully developed flow / aliran berkembang penuh</li>
    <li>Darcy friction factor / faktor gesekan Darcy</li>
    <li>Relative roughness / kekasaran relatif ($\varepsilon/D$)</li>
    <li>Hydraulic diameter / diameter hidraulik ($D_h$)</li>
    <li>Viscous sublayer / sublapisan viskos</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseragaman terminologi memudahkan pembaca beralih lancar antara buku teks Indonesia, dokumen standar internasional, dan perangkat lunak pemodelan pipa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujukan notasi: $h_f$ (head loss mayor), $EGL$ (garis energi), $HGL$ (garis gradien hidrolik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: istilah <em>hydraulically smooth</em> berarti kekasaran dinding terkubur di dalam sublapisan viskos ($\varepsilon^+ < 5$). Latihan: apa arti <em>wall shear stress</em> dalam simbol? Jawaban: $\tau_w$ (satuan Pa).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjadi kamus teknik hidrolika menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi istilah menuju Buku 08. Rujukan: Gerhart dkk. (2021), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan <em>head loss</em> sebagai kehilangan kepala tanpa konteks energi per berat fluida.</p>
</details>
<details>
<summary><h3>D. Tabel nilai praktis kekasaran $\varepsilon$ dan sifat fluida acuan</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.D: Memberi nilai awal siap pakai untuk latihan mandiri dan perhitungan kasar di lapangan. Batas: Tidak menggantikan tabel properti termodinamika NIST penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberi nilai awal siap pakai untuk latihan mandiri dan perhitungan kasar di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pipa halus (PVC, kaca, tembaga): $\varepsilon \approx 0,0015$ mm</li>
    <li>Baja komersial baru: $0,045$ mm; besi galvanis: $0,15$ mm; besi tuang: $0,26$ mm</li>
    <li>Air $20\,^\circ$C: $\rho = 998\,\text{kg/m}^3, \mu = 1,002\times 10^{-3}$ Pa·s</li>
    <li>Udara $20\,^\circ$C, 1 atm: $\rho = 1,204\,\text{kg/m}^3, \mu = 1,825\times 10^{-5}$ Pa·s</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memiliki patokan angka $\varepsilon, \rho,$ dan $\mu$ yang tepat di kepala mempercepat pengecekan kewajaran (sanity check) saat rapat desain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu konversi $\varepsilon$ ke satuan yang sama dengan $D$ sebelum membagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk baja komersial $D = 100$ mm, langsung ingat $\varepsilon/D \approx 0,00045$ sehingga $f$ turbulen tipikal berada di kisaran $0,018\text{--}0,022$. Latihan: jika seseorang menghitung $f = 0,25$ pada aliran air turbulen pipa baja normal, apa reaksi pertama Anda? Jawaban: pasti ada kesalahan perhitungan (nilai wajar $0,015\text{--}0,040$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tabel properti termodinamika NIST penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu latihan cepat Bab 17. Rujukan: White & Xue (2021), Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\varepsilon = 0,045$ dalam meter ($45$ mm!) bukan milimeter.</p>
</details>
<details>
<summary><h3>E. Jembatan ke Buku 08 (Kehilangan Minor, Sambungan, dan Katup)</h3></summary>
  <p><strong>Catatan:</strong> Cakupan subbab 18.E: Mengarahkan pembaca melengkapi perhitungan head loss pipa nyata pada buku berikutnya. Batas: Tidak membahas aliran eksternal lapisan batas (Buku 09).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengarahkan pembaca melengkapi perhitungan head loss pipa nyata pada buku berikutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 07 menghitung rugi mayor ($h_f$) di seluruh segmen pipa lurus</li>
    <li>Buku 08 menambahkan rugi minor ($h_m = K_L V^2/(2g)$) untuk siku, tee, ekspansi, kontraksi, dan katup</li>
    <li>Penggabungan keduanya pada persamaan energi lengkap sistem pompa</li>
    <li>Persiapan analisis instalasi ruang pompa dan jaringan sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tuntasnya Buku 07, Anda telah menguasai separuh utama perhitungan instalasi pipa; langkah logis berikutnya adalah mempelajari kehilangan energi lokal di katup dan sambungan pada Buku 08.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$h_{L,\text{total}} = \sum f_i \frac{L_i}{D_i} \frac{V_i^2}{2g} + \sum K_{L,j} \frac{V_j^2}{2g} \longrightarrow$ <strong>Buku 08</strong>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah menghitung $h_f = 6,55$ m pada jalur DN125 di Studi Kasus 1, pada Buku 08 Anda cukup menjumlahkan $K_L$ seluruh siku dan katup lalu mengalikannya dengan $V^2/(2g) = 1,94^2/19,62 = 0,192$ m! Latihan: berapa tambahan head loss bila total $\sum K_L = 8$? Jawaban: $8 \times 0,192 = 1,54$ m (sekitar $+23\%$ di atas $h_f$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aliran eksternal lapisan batas (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Penutup resmi Buku 07 dan penghubung ke Buku 08. Rujukan: Çengel & Cimbala (2018), Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti belajar di Buku 07 tanpa menambahkan rugi minor pada instalasi pipa pendek.</p>
</details>
</details>
