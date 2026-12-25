<h1>Relativitas Umum Lanjut: Solusi Kerr dan Rotasi</h1>

<h2>Daftar Bab Buku 54</h2>

<p><strong>Bidang:</strong> 03. FISIKA &nbsp;|&nbsp; <strong>Cabang:</strong> Astrofisika, Kosmologi, dan Relativitas &nbsp;|&nbsp; <strong>Rumpun:</strong> Relativitas Umum dan Gravitasi &nbsp;|&nbsp; <strong>Jumlah Bab/Subbab:</strong> 18 bab / 93 subbab.</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ruang-waktu stasioner-aksisimetrik vakum berotasi (solusi Kerr) dalam satuan geometris dan SI: metrik Boyer–Lindquist dan Kerr–Schild, horizon peristiwa dan horizon Cauchy, ergosfer dan efek seret-kerangka (Lense–Thirring serta uji empiris Gravity Probe B dan LAGEOS), geodesik, konstanta Carter, ISCO, bola foton dan asimetri bayangan Kerr, ekstraksi energi (proses Penrose, superradiansi, bom lubang hitam, dan mekanisme Blandford–Znajek), batas spin Thorne ($a_* \le 0{,}998$), teorema <em>no-hair</em> dan ekstensi Kerr–Newman, teorema singularitas Penrose–Hawking, singularitas cincin, kurva bak-waktu tertutup (CTC), <em>Cosmic Censorship</em>, diagram Penrose Kerr, lubang putih dan <em>wormhole</em> pengantar, termodinamika Kerr, serta pengukuran spin observasional. Buku ini <strong>TIDAK</strong> mengulang relativitas khusus dan relativitas umum dasar (Buku 48–53), <strong>TIDAK</strong> membahas studi kasus uji lapangan umum seperti pulsar ganda dan GPS (Buku 55), serta <strong>TIDAK</strong> mengulang rincian observasi VLBI/EHT Sagittarius A* dan fisika plasma GRMHD (Buku 45–47 pada rumpun Lubang Hitam dan Bintang Neutron).</p>

<p><strong>Prasyarat &amp; Konvensi:</strong> Pembaca disarankan menguasai Buku 48–50 (tensor, kelengkungan, persamaan Einstein). Konvensi tanda tangan metrik adalah $(-,+,+,+)$, panjang gravitasi $r_g = GM/c^2$, waktu gravitasi $t_g = GM/c^3$, parameter putaran spesifik $a = J/(Mc)$, dan parameter putaran tak berdimensi $a_* = a/r_g = cJ/(GM^2)$.</p>

<h3>Tabel Ringkasan Parameter Kunci Lubang Hitam Kerr (satuan $r_g = GM/c^2$)</h3>
<table>
<thead><tr><th>$a_*$</th><th>$r_+$</th><th>$r_-$</th><th>$\Omega_H r_g$</th><th>$\kappa r_g$</th><th>$M_{\mathrm{irr}}/M$</th><th>$\eta_P$</th><th>$r_{\mathrm{ISCO,pro}}$</th><th>$r_{\mathrm{ISCO,ret}}$</th><th>$\eta_{\mathrm{acc}}$</th><th>$r_{\mathrm{ph}}^-$</th><th>$r_{\mathrm{ph}}^+$</th></tr></thead>
<tbody>
<tr><td>0,000</td><td>2,0000</td><td>0,0000</td><td>0,0000</td><td>0,2500</td><td>1,0000</td><td>0,00%</td><td>6,000</td><td>6,000</td><td>5,72%</td><td>3,000</td><td>3,000</td></tr>
<tr><td>0,500</td><td>1,8660</td><td>0,1340</td><td>0,1340</td><td>0,2321</td><td>0,9659</td><td>3,41%</td><td>4,233</td><td>7,555</td><td>8,21%</td><td>2,347</td><td>3,532</td></tr>
<tr><td>0,700</td><td>1,7141</td><td>0,2859</td><td>0,2042</td><td>0,2083</td><td>0,9258</td><td>7,42%</td><td>3,393</td><td>8,143</td><td>10,36%</td><td>2,013</td><td>3,725</td></tr>
<tr><td>0,900</td><td>1,4359</td><td>0,5641</td><td>0,3134</td><td>0,1518</td><td>0,8473</td><td>15,27%</td><td>2,321</td><td>8,717</td><td>15,58%</td><td>1,558</td><td>3,910</td></tr>
<tr><td>0,998</td><td>1,0632</td><td>0,9368</td><td>0,4693</td><td>0,0297</td><td>0,7291</td><td>27,09%</td><td>1,237</td><td>8,994</td><td>32,10%</td><td>1,074</td><td>3,998</td></tr>
<tr><td>1,000</td><td>1,0000</td><td>1,0000</td><td>0,5000</td><td>0,0000</td><td>0,7071</td><td>29,29%</td><td>1,000</td><td>9,000</td><td>42,26%</td><td>1,000</td><td>4,000</td></tr>
</tbody>
</table>

<details>
<summary><h2>Bab 1: Peta Kedudukan, Prasyarat, dan Lingkup Solusi Kerr</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan posisi Buku 54 di dalam rumpun Relativitas Umum dan Gravitasi, merangkum transisi geometris dari solusi statis Schwarzschild menuju ruang-waktu stasioner-aksisimetrik Kerr, serta menetapkan batas cakupan tegas terhadap Buku 48–53, Buku 55, dan rumpun Lubang Hitam dan Bintang Neutron.</p>
  <details>
  <summary><h3>A. Posisi Buku 54 dalam rumpun Relativitas Umum dan Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan solusi vakum berotasi sebagai puncak analitik setelah fondasi relativitas khusus, kelengkungan, persamaan Einstein, lensing, GPS, dan gelombang gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan prasyarat matematis dan konseptual dari Buku 48–53 yang dibutuhkan sebelum menganalisis metrik Kerr.</p>
  <h4>Poin bahasan</h4><p>Rangkuman arsitektur Buku 48 (relativitas khusus), Buku 49 (prinsip kesetaraan dan kelengkungan), Buku 50 (persamaan medan Einstein), Buku 51 (lensing gravitasi), Buku 52 (jam GPS dan presesi Merkurius), dan Buku 53 (gelombang gravitasi); pemisahan tegas dari Buku 55 (studi kasus uji lapangan dan langit).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik ruang-waktu $g_{\mu\nu}$ bertanda tangan $(-,+,+,+)$; satuan geometris $G = c = 1$ dengan panjang gravitasi $r_g = GM/c^2$; parameter massa $M$ (kg atau m) dan momentum sudut $J$ ($\mathrm{kg\,m^2/s}$ atau $\mathrm{m^2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi cepat satuan SI ke geometris: $r_g = GM/c^2$, $t_g = GM/c^3$, dan parameter putaran spesifik $a = J/(Mc)$ (satuan meter) dengan parameter tak berdimensi $a_* = a/r_g = cJ/(GM^2) \in [0,1]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Matahari ($M_\odot = 1{,}9885\times 10^{30}\,\mathrm{kg}$, $J_\odot \approx 1{,}92\times 10^{41}\,\mathrm{kg\,m^2/s}$), hitung $r_g = 1476{,}7\,\mathrm{m}$ dan $a_* \approx 0{,}218$. Latihan: Hitung $r_g$, $a$, dan $a_*$ untuk Bumi ($M_\oplus = 5{,}972\times 10^{24}\,\mathrm{kg}$, $J_\oplus = 5{,}847\times 10^{33}\,\mathrm{kg\,m^2/s}$) lalu tafsirkan mengapa $a_* \approx 736{,}4$ tidak melanggar batas Kerr.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang penurunan persamaan Einstein dari prinsip aksi (milik Buku 50) maupun detail interferometer LIGO/Virgo (milik Buku 53).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi organisasi untuk seluruh bab berikutnya serta merujuk silang ke Buku 45 pada rumpun Lubang Hitam dan Bintang Neutron untuk pencitraan Sgr A*.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas $a_* \le 1$ berlaku untuk bintang biasa atau planet; batas tersebut hanya berlaku untuk solusi vakum lubang hitam Kerr tanpa materi pendukung.</p>
  <p><strong>Sumber:</strong> Misner, Thorne & Wheeler (1973), Gravitation, Bab 33; Wald (1984), General Relativity, Bab 12.</p>
  </details>
  <details>
  <summary><h3>B. Batas cakupan terhadap Buku 45 dan observasi lubang hitam</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kajian geometri-matematis solusi Kerr dari kajian astrofisika observasional Sagittarius A* dan kolaborasi EHT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilah topik mana yang dibahas secara analitik di buku ini dan mana yang dirujuk ke rumpun Lubang Hitam dan Bintang Neutron.</p>
  <h4>Poin bahasan</h4><p>Pemilahan antara struktur kausal, horizon, ergosfer, geodesik, serta ekstraksi energi rotasi (fokus Buku 54) melawan detail kalibrasi VLBI, plasma accretion modeling GRMHD, dan kampanye pencitraan EHT Sgr A* (Buku 45).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio jarak sudut $\theta_g = GM/(c^2 D)$ dengan jarak pengamat $D$; parameter putaran Kerr $a_*$; bayangan lubang hitam (black hole shadow) sebagai kurva batas parameter tumbukan kritis foton.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilahan ruang lingkup: (1) identifikasi apakah klaim bergantung pada metrik vakum eksak $R_{\mu\nu}=0$; (2) jika melibatkan fisika plasma radiatif, magnetohidrodinamika piringan, atau instrumen radio, cukup sajikan parameter keluaran yang relevan dan rujuk ke Buku 45–47.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Buku 54, Sgr A* ($M \approx 4{,}297\times 10^6 M_\odot$) dipakai untuk mengilustrasikan skala temperatur Hawking $T_H \sim 10^{-14}\text{--}10^{-15}\,\mathrm{K}$ (perhitungan rinci untuk $a_*=0$ dan $a_*=0{,}998$ disajikan di Bab 16B). Latihan: Susun tabel tiga kolom yang memisahkan parameter geometris, observabel plasma, dan instrumen antara Buku 54 dan Buku 45.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reduksi data interferometri EHT, pemrosesan citra eht-imaging, maupun evolusi bintang masif.</p>
  <h4>Keterkaitan</h4><p>Menautkan prasyarat konteks ke Bab 7 (asimetri bayangan Kerr) dan Bab 17 (pengukuran spin observasional).</p>
  <h4>Kesalahan umum</h4><p>Menyalin uraian panjang sejarah observasi Sgr A* atau detail bintang S2 yang seharusnya tetap berada di Buku 45.</p>
  <p><strong>Sumber:</strong> Event Horizon Telescope Collaboration (2022), ApJL 930, L12; Kerr (1963), PRL 11, 237–238.</p>
  </details>
  <details>
  <summary><h3>C. Dari simetri bola Schwarzschild ke simetri aksial Kerr</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik mengapa rotasi memecah simetri bola menjadi simetri sumbu dan memunculkan suku silang $dt\,d\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk simetri minimum ruang-waktu stasioner-aksisimetrik dari vektor Killing $\xi_{(t)}^\mu$ dan $\xi_{(\phi)}^\mu$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ruang-waktu statis (invarian terhadap pembalikan waktu $t \to -t$) versus stasioner (hanya invarian terhadap pergeseran $t \to t + c$ dan pembalikan simultan $(t,\phi) \to (-t,-\phi)$); makna fisik suku metrik $g_{t\phi}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor Killing $\xi^\mu$ memenuhi $\nabla_\mu \xi_\nu + \nabla_\nu \xi_\mu = 0$; simetri statis berarti $\xi_{(t)}$ ortogonal terhadap permukaan $t = \text{konstan}$; simetri stasioner tidak memiliki ortogonalitas permukaan tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $ds^2$ invarian terhadap $t \to t + \delta t$ dan $\phi \to \phi + \delta\phi$, maka $g_{\mu\nu}$ bebas dari $t$ dan $\phi$. Pembalikan simultan $(t,\phi) \to (-t,-\phi)$ melenyapkan suku $dt\,dr, dt\,d\theta, d\phi\,dr, d\phi\,d\theta$, menyisakan suku silang tunggal $2 g_{t\phi}(r,\theta)\,dt\,d\phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji invariansi suku $g_{t\phi}\,dt\,d\phi$: di bawah $t\to -t$ saja tanda berbalik (melanggar statisitas), tetapi di bawah $(t,\phi)\to(-t,-\phi)$ tanda tetap ($+$). Latihan: Buktikan bahwa suku $g_{tr}\,dt\,dr$ hilang bila ruang-waktu invarian terhadap pembalikan $(t,\phi)\to(-t,-\phi)$.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap teorema Papapetrou dan koordinat Weyl–Lewis–Papapetrou diserahkan ke pustaka lanjut; fokus bab ini hanya pada konsekuensi fisisnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 2 (metrik Kerr dalam koordinat Boyer–Lindquist).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata 'stasioner' dengan 'statis'; ruang-waktu Kerr bersifat stasioner tetapi tidak statis karena momentum sudut massa sumber.</p>
  <p><strong>Sumber:</strong> Boyer & Lindquist (1967), J. Math. Phys. 8, 265–281; Wald (1984), General Relativity, Bab 7.1.</p>
  </details>
  <details>
  <summary><h3>D. Sejarah penemuan Kerr (1963) dan signifikansi fisika teoretis</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri lompatan historis 48 tahun dari solusi Schwarzschild (1916) menuju solusi eksak vakum berotasi oleh Roy P. Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan solusi Kerr sulit ditemukan dan mengapa metode aljabar Petrov tipe D menjadi kunci keberhasilannya.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi Petrov ruang-waktu vakum aljabar khusus (tipe D); peran dua kongruensi null utama bebas-geser (shear-free principal null congruences); penerbitan makalah ringkas 1,5 halaman Roy Kerr tahun 1963; pengembangan koordinat Boyer–Lindquist (1967).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor null utama $k^\mu$ ($k_\mu k^\mu = 0$); tensor Weyl $C_{\mu\nu\rho\sigma}$ yang memenuhi kondisi aljabar khusus $k^\nu k^\sigma C_{\mu\nu\rho[\alpha}k_{\beta]} = 0$ untuk tipe D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kronologi metodologis: (1) reduksi simetri gagal akibat nonlinieritas persamaan Einstein tanpa ortogonalitas hipersupermukaan; (2) ansatz Kerr–Schild $g_{\mu\nu} = \eta_{\mu\nu} + 2H k_\mu k_\nu$ melinierkan masalah secara efektif untuk metrik tipe D; (3) transformasi koordinat mengubah bentuk Kerr–Schild menjadi bentuk diagonal blok Boyer–Lindquist.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi bahwa pada batas $M \to 0$ dengan $a \neq 0$, metrik Kerr mereduksi ke metrik Minkowski dalam koordinat sferoidal oblat: $x + iy = \sqrt{r^2 + a^2}\sin\theta\,e^{i\phi}$, $z = r\cos\theta$. Latihan: Hitung permukaan $r = \text{konstan}$ pada batas $M=0$ dan tunjukkan berbentuk elipsoid pipih.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan formalisme spinor Newman–Penrose secara penuh; cukup menandai kegunaannya dalam literatur lanjutan.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan bentuk asli Kerr–Schild ke Bab 2F dan teorema keunikan ke Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa solusi Kerr ditemukan dengan mengabaikan suku $g_{t\phi}$ terlebih dahulu atau memakai metode gangguan orde pertama saja.</p>
  <p><strong>Sumber:</strong> Kerr (1963), Phys. Rev. Lett. 11, 237–238, doi:10.1103/PhysRevLett.11.237.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi notasi, tanda tangan metrik, dan verifikasi dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan simbol geometri, indeks tensor, satuan SI versus geometris, dan tabel konversi praktis di seluruh Buku 54.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu berpindah bebas antara notasi geometris ($G=c=1$) dan satuan SI untuk menghitung radius, kecepatan sudut, energi, dan temperatur.</p>
  <h4>Poin bahasan</h4><p>Konvensi $(-,+,+,+)$ MTW/Carroll/Wald; perbedaan indeks Yunani $\mu,\nu \in \{0,1,2,3\}$ dan Latin spasial $i,j \in \{1,2,3\}$; tabel simbol tetap: $\Sigma$, $\Delta$, $r_+$, $r_-$, $r_E$, $\Omega_H$, $\kappa$, $M_{\mathrm{irr}}$, $a_*$, $\mathcal{Q}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang gravitasi $r_g = GM/c^2$; radius Schwarzschild $r_s = 2r_g$; konstanta Planck tereduksi $\hbar = 1{,}0546\times 10^{-34}\,\mathrm{J\,s}$; konstanta Boltzmann $k_B = 1{,}3806\times 10^{-23}\,\mathrm{J/K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dimensi eksplisit: $\Omega_H^{\mathrm{SI}} = (c/r_g)\,\Omega_H^{\mathrm{geom}}$ ($\mathrm{rad/s}$); $\kappa^{\mathrm{SI}} = (c^2/r_g)\,\kappa^{\mathrm{geom}}$ ($\mathrm{m/s^2}$); $T_H = \hbar\kappa^{\mathrm{SI}}/(2\pi c k_B)$ (K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $M = 100\,M_\odot$ ($r_g = 147{,}67\,\mathrm{km}$), pada $a_*=0$ diperoleh $\kappa^{\mathrm{geom}} = 0{,}2500$ dan $T_H = 6{,}170\times 10^{-10}\,\mathrm{K}$ (berbanding terbalik terhadap $M$; bandingkan kasus $10\,M_\odot$ di Bab 16B). Latihan: Konversikan $\Omega_H^{\mathrm{geom}} = 0{,}4693$ pada $a_* = 0{,}998$ untuk lubang hitam $10\,M_\odot$ menjadi frekuensi putaran dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengganti konvensi tanda tangan ke $(+,-,-,-)$ di tengah buku; rujukan makalah fisika partikel bertanda sebaliknya diberi catatan penyesuaian.</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi konvensi tunggal bagi seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan $r_s = 2GM/c^2$ dengan $r_g = GM/c^2$ dalam rumus $\Delta = r^2 - 2Mr + a^2$, yang menggandakan massa efektif secara keliru.</p>
  <p><strong>Sumber:</strong> Carroll (2004), Spacetime and Geometry, Bab 6.6; Misner, Thorne & Wheeler (1973), Gravitation, Bab 33.2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metrik Kerr dan Koordinat Boyer–Lindquist</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur aljabar metrik Kerr dalam koordinat Boyer–Lindquist, fungsi bantu $\Sigma$ dan $\Delta$, batas-batas fisiknya, sifat simetri dan vektor Killing, serta representasi koordinat alternatif Kerr–Schild dan Eddington–Finkelstein terputar.</p>
  <details>
  <summary><h3>A. Bentuk eksplisit elemen garis Boyer–Lindquist</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan komponen penuh metrik Kerr $g_{\mu\nu}$ dalam koordinat $(t, r, \theta, \phi)$ dan memeriksa konsistensi tensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan setiap komponen kovarian $g_{\mu\nu}$ dan kontravarian $g^{\mu\nu}$ dari metrik Kerr tanpa kesalahan tanda.</p>
  <h4>Poin bahasan</h4><p>Struktur blok $2\times 2$ pada bidang $(t,\phi)$ dan diagonal pada $(r,\theta)$; makna geometris fungsi $\Sigma(r,\theta)$ dan $\Delta(r)$; identitas determinan $\sqrt{-g} = \Sigma\sin\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Sigma = r^2 + a^2\cos^2\theta$; $\Delta = r^2 - 2Mr + a^2$; $A = (r^2+a^2)^2 - a^2\Delta\sin^2\theta$ (dalam satuan $G=c=1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$ds^2 = -\left(1 - \frac{2Mr}{\Sigma}\right)dt^2 - \frac{4Mar\sin^2\theta}{\Sigma}dt\,d\phi + \frac{\Sigma}{\Delta}dr^2 + \Sigma\,d\theta^2 + \left(r^2 + a^2 + \frac{2Ma^2 r\sin^2\theta}{\Sigma}\right)\sin^2\theta\,d\phi^2$. Invers komponen $(t,\phi)$ menggunakan $g_{tt}g_{\phi\phi} - g_{t\phi}^2 = -\Delta\sin^2\theta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ekuator ($\theta = \pi/2$), $\Sigma = r^2$, sehingga $g_{tt} = -(1 - 2M/r)$ dan $g_{t\phi} = -2Ma/r$. Latihan: Verifikasi secara aljabar bahwa $g_{tt}g_{\phi\phi} - g_{t\phi}^2 = -\Delta\sin^2\theta$ untuk sembarang sudut $\theta$.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi penuh bahwa tensor Ricci $R_{\mu\nu}=0$ melalui simbol Christoffel dilakukan secara simbolik di literatur komputasi, bukan seluruh komponen ditulis manual.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fungsi $\Sigma$ dan $\Delta$ sebagai landasan Bab 3 (horizon), Bab 4 (ergosfer), dan Bab 6 (geodesik).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2$ pada suku silang: menulis $-2Mar\sin^2\theta\,dt\,d\phi$ sehingga $g_{t\phi}$ benar tetapi elemen garis meleset faktor dua.</p>
  <p><strong>Sumber:</strong> Boyer & Lindquist (1967), J. Math. Phys. 8, 265–281, doi:10.1063/1.1705193.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi geometris fungsi Sigma, Delta, dan singularitas koordinat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tempat $\Delta = 0$ (singularitas koordinat horizon) dari tempat $\Sigma = 0$ (singularitas kelengkungan sejati).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan tanda komponen metrik ketika melintasi $\Delta = 0$ dan memahami sifat cincin $\Sigma = 0$.</p>
  <h4>Poin bahasan</h4><p>Evaluasi invarian Kretschmann $K = R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$; analisis perilaku $g_{rr} = \Sigma/\Delta$ saat $\Delta \to 0$; pemetaan geometris $\Sigma = 0 \iff (r=0,\,\theta=\pi/2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Invarian Kretschmann Kerr: $K = \frac{48 M^2 (r^2 - a^2\cos^2\theta)(\Sigma^2 - 16 a^2 r^2 \cos^2\theta)}{\Sigma^6}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik singularitas: (1) periksa lokasi komponen $g_{\mu\nu} \to \infty$ atau $\det(g) = 0$; (2) evaluasi skalar invarian kelengkungan $K$; (3) jika $K$ hingga, lokasi tersebut hanya singularitas koordinat; jika $K \to \infty$, ia singularitas fisis sejati.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada horizon $r = r_+$ ($\Delta = 0$), di ekuator ($\theta = \pi/2$), $K = 48M^2/r_+^6$ yang bernilai hingga (mis. untuk $a_*=0$, $K = 3/(4M^4)$). Latihan: Hitung $K$ pada kutub ($\theta = 0$) saat $r \to 0$ dan tunjukkan nilainya tetap hingga ($-48M^2/a^6$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menganalisis struktur kausal perpanjangan ke $r \lt 0$ secara mendalam; hal tersebut ditempatkan di Bab 14–15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akar $\Delta = 0$ langsung ke Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $r=0$ selalu berupa singularitas titik seperti di Schwarzschild; pada Kerr, $r=0$ di luar ekuator berupa cakram datar tanpa kelengkungan tak hingga.</p>
  <p><strong>Sumber:</strong> Wald (1984), General Relativity, Bab 12.3; Carroll (2004), Spacetime and Geometry, Bab 6.6.</p>
  </details>
  <details>
  <summary><h3>C. Uji batas: Schwarzschild, Minkowski oblat, dan medan lemah</h3></summary>
  <p><strong>Catatan:</strong> Menguji validitas solusi Kerr pada tiga limit fisika penting untuk mengidentifikasi arti fisik parameter $M$ dan $a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara eksplisit bagaimana metrik Kerr tereduksi pada batas $a \to 0$, $M \to 0$, dan $r \gg M, a$.</p>
  <h4>Poin bahasan</h4><p>Reduksi ke metrik Schwarzschild saat $a = 0$; transformasi koordinat sferoidal oblat saat $M = 0$; identifikasi momen multipol asimptotik ADM massa $M$ dan momentum sudut $J = Ma$ pada $r \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi oblat: $x = \sqrt{r^2+a^2}\sin\theta\cos\phi$, $y = \sqrt{r^2+a^2}\sin\theta\sin\phi$, $z = r\cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ekspansi asimptotik orde $1/r$ dan $1/r^2$: $g_{tt} = -1 + \frac{2M}{r} + \mathcal{O}(r^{-3})$, $g_{t\phi} = -\frac{2J\sin^2\theta}{r} + \mathcal{O}(r^{-3})$, $g_{rr} = 1 + \frac{2M}{r} + \mathcal{O}(r^{-2})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Buktikan bahwa untuk $M=0$, $dr^2\frac{r^2+a^2\cos^2\theta}{r^2+a^2} + (r^2+a^2\cos^2\theta)d\theta^2 + (r^2+a^2)\sin^2\theta\,d\phi^2 = dx^2+dy^2+dz^2$. Latihan: Hitung komponen $g_{t\phi}$ pada jarak $r = 100M$ untuk $a_* = 0{,}9$ dan bandingkan dengan orde terdepannya.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi multipol Geroch–Hansen orde tinggi ($M_2 = -Ma^2$, $S_3 = -Ma^3$) hanya disebut sebagai pengantar ke teorema <em>no-hair</em> Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan limit medan lemah ke efek Lense–Thirring pada Bab 4D dan eksperimen Gravity Probe B pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira parameter $a$ sekadar jari-jari bola fisik bintang; sebenarnya $a$ adalah momentum sudut per satuan massa.</p>
  <p><strong>Sumber:</strong> Misner, Thorne & Wheeler (1973), Gravitation, Bab 33.2; Boyer & Lindquist (1967), J. Math. Phys. 8, 265.</p>
  </details>
  <details>
  <summary><h3>D. Vektor Killing, besaran lestari, dan tensor Killing–Yano</h3></summary>
  <p><strong>Catatan:</strong> Memetakan simetri kontinu eksplisit dan simetri tersembunyi ruang-waktu Kerr yang memungkinkan integrasi geodesik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi $E$ dan momentum sudut aksial $L_z$ dari vektor Killing, serta mengenali peran tensor Killing simetris $K_{\mu\nu}$.</p>
  <h4>Poin bahasan</h4><p>Dua vektor Killing eksplisit $\xi_{(t)} = \partial_t$ dan $\xi_{(\phi)} = \partial_\phi$; hukum kekekalan sepanjang geodesik; pengantar simetri tersembunyi melalui tensor Killing orde dua yang menghasilkan konstanta Carter $\mathcal{Q}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E = -g_{\mu\nu}\xi_{(t)}^\mu p^\nu = -p_t$; $L_z = g_{\mu\nu}\xi_{(\phi)}^\mu p^\nu = p_\phi$; tensor Killing memenuhi $\nabla_{(\rho}K_{\mu\nu)} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk partikel bermassa $m$ (atau foton $m=0$), $p_t = -E$ dan $p_\phi = L_z$ konstan sepanjang geodesik. Kombinasi linear $\chi^\mu = \xi_{(t)}^\mu + \Omega_H \xi_{(\phi)}^\mu$ juga merupakan vektor Killing yang menjadi null tepat di horizon peristiwa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tunjukkan dari $E = -g_{tt}p^t - g_{t\phi}p^\phi$ bahwa partikel dengan $p^\phi = 0$ tetap memiliki momentum sudut kanonik $L_z = g_{t\phi}p^t \neq 0$ (pengantar ZAMO). Latihan: Verifikasi bahwa $\chi^\mu = \partial_t + \Omega\partial_\phi$ memenuhi persamaan Killing untuk sembarang konstanta $\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan aljabar tensor Killing–Yano antisimetris $f_{\mu\nu}$ dari persamaan separabilitas Hamilton–Jacobi disajikan secara ringkas; implementasi penuh integrasi orbit dibahas di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat matematis langsung untuk Bab 6 (konstanta Carter) dan Bab 8 (proses Penrose).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $L_z = p_\phi$ dengan $m r^2 \sin^2\theta\, (d\phi/d\tau)$ tanpa memperhitungkan suku silang $g_{t\phi}\,(dt/d\tau)$.</p>
  <p><strong>Sumber:</strong> Carter (1968), Phys. Rev. 174, 1559–1571; Walker & Penrose (1970), Commun. Math. Phys. 18, 265–274.</p>
  </details>
  <details>
  <summary><h3>E. Koordinat Kerr–Schild dan Eddington–Finkelstein terputar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sistem koordinat yang reguler di horizon peristiwa sehingga pergerakan masuk cahaya dan partikel dapat ditelusuri tanpa divergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah metrik Kerr ke bentuk Kerr–Schild serta koordinat Kerr masuk (ingoing) $(v, r, \theta, \tilde{\phi})$.</p>
  <h4>Poin bahasan</h4><p>Struktur dekomposisi $g_{\mu\nu} = \eta_{\mu\nu} + 2H\ell_\mu\ell_\nu$; transformasi diferensial $dv = dt + \frac{r^2+a^2}{\Delta}dr$ dan $d\tilde{\phi} = d\phi + \frac{a}{\Delta}dr$; keteraturan metrik melintasi $r = r_+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Skalar $H = Mr/\Sigma$; vektor null $\ell_\mu$ memenuhi $\eta^{\mu\nu}\ell_\mu\ell_\nu = 0$ dan $g^{\mu\nu}\ell_\mu\ell_\nu = 0$; koordinat waktu maju $v$ dan sudut terputar $\tilde{\phi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $dt = dv - \frac{r^2+a^2}{\Delta}dr$ dan $d\phi = d\tilde{\phi} - \frac{a}{\Delta}dr$ ke metrik Boyer–Lindquist melenyapkan suku singular $\frac{\Sigma}{\Delta}dr^2$, menghasilkan elemen garis yang halus di $r = r_+$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di sepanjang kurva masuk dengan $dr/d\lambda \lt 0$ pada ekuator, komponen $dv/d\lambda$ tetap hingga saat melintasi $r_+$. Latihan: Substitusikan $dv$ dan $d\tilde{\phi}$ untuk kasus $a = 0$ dan buktikan reduksinya ke koordinat Eddington–Finkelstein Schwarzschild.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi numerik 3+1 BSSN berbasis Kerr–Schild untuk simulasi penggabungan lubang hitam.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk membuktikan sifat searah horizon peristiwa (Bab 3) dan membangun diagram Penrose (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koordinat Boyer–Lindquist untuk menyimpulkan bahwa partikel berhenti secara fisik di $r = r_+$.</p>
  <p><strong>Sumber:</strong> Kerr (1963), PRL 11, 237; Chruściel, Lopes Costa & Heusler (2012), Living Rev. Relativ. 15, 7.</p>
  </details>
  <details>
  <summary><h3>F. Invarian kelengkungan Petrov tipe D dan orientasi geometri</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi pemahaman geometris metrik Kerr dengan analisis tensor Weyl, skalar kompleks $\Psi_2$, dan sifat bebas-geser berkas cahaya utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skalar Weyl $\Psi_2$ Kerr dan menafsirkan sifat aljabar khusus tipe D.</p>
  <h4>Poin bahasan</h4><p>Tetrad null Kinnersley $(l^\mu, n^\mu, m^\mu, \bar{m}^\mu)$; hanya satu komponen Weyl tak nol yaitu $\Psi_2 = -M/(r - ia\cos\theta)^3$; makna fisik tidak adanya radiasi gravitasi keluar-masuk (Petrov tipe D).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Psi_2 = C_{\mu\nu\rho\sigma}l^\mu m^\nu \bar{m}^\rho n^\sigma = -M/(r - ia\cos\theta)^3$; kondisi aljabar tipe D: $\Psi_0 = \Psi_1 = \Psi_3 = \Psi_4 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\Psi_2$, invarian Kretschmann vakum diperoleh ringkas sebagai $K = 48\,\mathrm{Re}(\Psi_2^2)$. Substitusi $\Psi_2$ mereproduksi rumus Kretschmann pada Bab 2B dengan jauh lebih efisien.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ekuator ($\theta = \pi/2$), $\Psi_2 = -M/r^3$ sehingga $K = 48M^2/r^6$, identik dengan Schwarzschild. Latihan: Buktikan bahwa $\mathrm{Re}((r - ia\cos\theta)^{-6}) = \frac{(r^2-a^2\cos^2\theta)(\Sigma^2 - 16a^2r^2\cos^2\theta)}{\Sigma^6}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formalisme Newman–Penrose lengkap untuk gangguan metrik (persamaan Teukolsky) diserahkan ke Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan $\Psi_2$ dengan sifat separabilitas dan stabilitas ruang-waktu Kerr.</p>
  <h4>Kesalahan umum</h4><p>Menyangka $\Psi_2$ bersifat riil di seluruh ruang-waktu Kerr; bagian imajinernya membawa informasi rotasi sumber gravitasi.</p>
  <p><strong>Sumber:</strong> Teukolsky (1973), ApJ 185, 635–647; Carroll (2004), Spacetime and Geometry, Bab 6.6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Horizon Peristiwa dan Horizon Cauchy</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur dua horizon konsentris pada lubang hitam Kerr ($0 \lt a_* \lt 1$), kasus ekstrem ($a_* = 1$), batas terlarang singularitas telanjang ($a_* \gt 1$), serta sifat pembangkit Killing dan gravitasi permukaan $\kappa$.</p>
  <details>
  <summary><h3>A. Persamaan horizon dari akar Delta = 0</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jari-jari horizon luar ($r_+$) dan horizon dalam ($r_-$) serta ketergantungannya pada parameter spin $a_*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $r_+$, $r_-$, dan selisihnya untuk sembarang $a_* \in [0,1]$ serta mengenali tiga rezim solusi Kerr.</p>
  <h4>Poin bahasan</h4><p>Akar persamaan kuadrat $\Delta(r) = r^2 - 2Mr + a^2 = 0$; horizon peristiwa $r_+$, horizon Cauchy $r_-$; tiga rezim: sub-ekstrem ($a_* \lt 1$), ekstrem ($a_* = 1$), dan hiper-ekstrem ($a_* \gt 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$r_\pm = M \pm \sqrt{M^2 - a^2} = r_g(1 \pm \sqrt{1 - a_*^2})$; lebar antarhorizon $\delta r = r_+ - r_- = 2\sqrt{M^2 - a^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi numerik: substitusikan $a_* = a/r_g$. Untuk $a_* = 0{,}500$: $r_+ = 1{,}8660\,r_g$, $r_- = 0{,}1340\,r_g$; untuk $a_* = 0{,}700$: $r_+ = 1{,}7141\,r_g$, $r_- = 0{,}2859\,r_g$; untuk $a_* = 0{,}900$: $r_+ = 1{,}4359\,r_g$, $r_- = 0{,}5641\,r_g$; untuk $a_* = 0{,}998$: $r_+ = 1{,}0632\,r_g$, $r_- = 0{,}9368\,r_g$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sisa penggabungan GW150914 ($M = 62\,M_\odot$, $a_* = 0{,}67$, $r_g = 91{,}55\,\mathrm{km}$), diperoleh $r_+ = 159{,}52\,\mathrm{km}$ (lebih kecil dari Schwarzschild $183{,}10\,\mathrm{km}$). Latihan: Hitung $r_+$ dan $r_-$ untuk $a_* = 0{,}80$ dalam satuan $r_g$ dan km bagi massa $20\,M_\odot$.</p>
  <h4>Batas Cakupan</h4><p>Pengujian observasional keberadaan horizon peristiwa (bayangan dan emisi termal) dirujuk ke Buku 45 dan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan luas permukaan horizon $A_H$ (Bab 3C), ergosfer (Bab 4), dan termodinamika (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyangka rotasi selalu memperbesar jari-jari horizon; sebaliknya, pada massa $M$ tetap, penambahan spin memperkecil $r_+$ dari $2r_g$ menuju $r_g$.</p>
  <p><strong>Sumber:</strong> Wald (1984), General Relativity, Bab 12.3; Boyer & Lindquist (1967), J. Math. Phys. 8, 265.</p>
  </details>
  <details>
  <summary><h3>B. Sifat kausal hipersupermukaan null dan peran horizon Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa permukaan $r = r_+$ bersifat satu arah ke dalam, sedangkan $r = r_-$ membatasi keterprediksian data awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa $r = r_+$ dan $r = r_-$ adalah hipersupermukaan null serta membedakan fungsi fisiknya.</p>
  <h4>Poin bahasan</h4><p>Vektor normal $n_\mu = \partial_\mu r$ dengan norma $g^{\mu\nu}n_\mu n_\nu = g^{rr} = \Delta/\Sigma$; perubahan karakter koordinat $r$ (bak-ruang di luar $r_+$, bak-waktu di $r_- \lt r \lt r_+$, kembali bak-ruang di $r \lt r_-$); ketidakstabilan <em>mass inflation</em> di dekat horizon Cauchy.</p>
  <h4>Definisi &amp; notasi</h4><p>Hipersupermukaan null: $g^{\mu\nu}(\partial_\mu f)(\partial_\nu f) = 0$; horizon Cauchy adalah batas masa depan domain ketergantungan $D^+(\Sigma_0)$ dari permukaan awal Cauchy $\Sigma_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda $g^{rr} = \frac{(r-r_+)(r-r_-)}{\Sigma}$: positif untuk $r \gt r_+$ dan $r \lt r_-$, negatif di antara $r_-$ dan $r_+$, serta nol tepat pada $r_+$ dan $r_-$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dalam $r_- \lt r \lt r_+$, setiap kurva bak-waktu masa depan wajib memiliki $dr/d\tau \lt 0$ (bergerak menuju $r_-$). Di dalam $r \lt r_-$, $r$ kembali bak-ruang sehingga partikel secara teoretis dapat menghindari $r=0$. Latihan: Tentukan tanda $g^{rr}$ pada $r = 1{,}2\,r_g$ dan $r = 0{,}2\,r_g$ untuk $a_* = 0{,}9$.</p>
  <h4>Batas Cakupan</h4><p>Analisis perturbatif nonlinier <em>mass inflation</em> Poisson–Israel dirangkum secara konseptual tanpa menurunkan solusi metrik Vaidya ganda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ketidakstabilan horizon Cauchy ke hipotesis <em>Strong Cosmic Censorship</em> pada Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bagian dalam $r \lt r_-$ pada lubang hitam astrofisika nyata pasti mulus dan dapat dilintasi seperti solusi vakum ideal.</p>
  <p><strong>Sumber:</strong> Poisson & Israel (1990), Phys. Rev. D 41, 1796–1809; Chruściel et al. (2012), Living Rev. Relativ. 15, 7.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan sudut horizon Omega_H dan luas permukaan A_H</h3></summary>
  <p><strong>Catatan:</strong> Menghitung putaran intrinsik horizon peristiwa sebagai benda kaku (rigid rotation) serta luas geometris permukaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\Omega_H$ dan $A_H$ dari metrik terinduksi pada irisan $t = \text{konstan}$, $r = r_+$.</p>
  <h4>Poin bahasan</h4><p>Sifat rotasi kaku horizon ($\Omega_H$ bebas dari $\theta$); metrik 2-dimensi terinduksi pada $(t=\text{konst}, r=r_+)$; ketidaksamaan luas horizon $A_H \le 16\pi M^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Omega_H = \frac{a}{r_+^2 + a^2} = \frac{a}{2Mr_+}$; $A_H = \int_0^{2\pi}\int_0^\pi \sqrt{g_{\theta\theta}g_{\phi\phi}}\,d\theta\,d\phi = 4\pi(r_+^2 + a^2) = 8\pi M r_+$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $a_* = 0$: $\Omega_H = 0$, $A_H = 16\pi M^2$. Pada $a_* = 0{,}500$: $\Omega_H = 0{,}1340/r_g$. Pada $a_* = 0{,}700$: $\Omega_H = 0{,}2042/r_g$. Pada $a_* = 0{,}900$: $\Omega_H = 0{,}3134/r_g$. Pada $a_* = 0{,}998$: $\Omega_H = 0{,}4693/r_g$. Pada $a_* = 1{,}000$: $\Omega_H = 0{,}5000/r_g$, $A_H = 8\pi M^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hitung keliling ekuator horizon $C_{\mathrm{eq}} = \int_0^{2\pi}\sqrt{g_{\phi\phi}(r_+, \pi/2)}\,d\phi = 4\pi M$ (tidak bergantung pada $a$!), sedangkan jarak kutub-ke-kutub $L_{\mathrm{mer}} \lt 2\pi M$ (pipih). Latihan: Verifikasi $\Omega_H = 0{,}4693/r_g$ untuk $a_* = 0{,}998$ dan hitung $A_H/(16\pi M^2)$.</p>
  <h4>Batas Cakupan</h4><p>Implikasi kuantum $A_H$ sebagai entropi Bekenstein–Hawking dibahas mendalam di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan $\Omega_H$ ke pembangkit Killing horizon (Bab 3D) dan ekstraksi energi superradiansi (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas horizon Kerr sebagai $4\pi r_+^2$ (rumus bola Euklides), padahal geometri intrinsiknya oblat dan bernilai $4\pi(r_+^2 + a^2)$.</p>
  <p><strong>Sumber:</strong> Smarr (1973), Phys. Rev. Lett. 30, 71–73; Misner, Thorne & Wheeler (1973), Gravitation, Bab 33.4.</p>
  </details>
  <details>
  <summary><h3>D. Gravitasi permukaan kappa dan sifat konstanta pada horizon</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan gravitasi permukaan $\kappa$ melalui vektor Killing pembangkit horizon $\chi^\mu$ dan membuktikan nilainya seragam di seluruh horizon (Hukum ke-0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $\kappa$ Kerr dan memeriksa perilakunya saat mendekati limit ekstrem $a_* \to 1$.</p>
  <h4>Poin bahasan</h4><p>Pembangkit Killing $\chi^\mu = \xi_{(t)}^\mu + \Omega_H \xi_{(\phi)}^\mu$; persamaan inafinitas $\chi^\nu\nabla_\nu\chi^\mu = \kappa\chi^\mu$; pembuktian bahwa $\kappa$ tidak bergantung pada $\theta$ (hukum ke-0 mekanika lubang hitam).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = \frac{r_+ - r_-}{2(r_+^2 + a^2)} = \frac{\sqrt{M^2 - a^2}}{2Mr_+} = \frac{\sqrt{1 - a_*^2}}{2r_g(1 + \sqrt{1 - a_*^2})}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai geometris $\kappa\,r_g$: $a_*=0 \to 0{,}2500$; $a_*=0{,}500 \to 0{,}2321$; $a_*=0{,}700 \to 0{,}2083$; $a_*=0{,}900 \to 0{,}1518$; $a_*=0{,}998 \to 0{,}0297$; $a_*=1{,}000 \to 0{,}0000$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhatikan bahwa antara $a_* = 0{,}900$ dan $a_* = 0{,}998$, $\kappa$ anjlok lebih dari lima kali lipat ($0{,}1518 \to 0{,}0297$). Latihan: Hitung $\kappa$ untuk sisa GW150914 ($62\,M_\odot$, $a_*=0{,}67$) dalam satuan $\mathrm{m/s^2}$.</p>
  <h4>Batas Cakupan</h4><p>Tafsiran kuantum $\kappa$ sebagai temperatur Hawking dibahas terperinci di Bab 16B.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 3E (horizon ekstrem) dan Bab 16 (termodinamika Kerr).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $\kappa = 0$ pada lubang hitam ekstrem berarti tidak ada gaya pasang surut gravitasi di horizon; kelengkungan Weyl tetap tak nol.</p>
  <p><strong>Sumber:</strong> Bardeen, Carter & Hawking (1973), Commun. Math. Phys. 31, 161–170.</p>
  </details>
  <details>
  <summary><h3>E. Lubang hitam ekstrem (a* = 1) dan batas hiper-ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Membedah sifat unik horizon ganda saat $r_+ = r_- = r_g$, geometri <em>throat</em> asimptotik, serta larangan fisik atas $a_* \gt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sifat degenerat horizon ekstrem dan mengapa pengamatan $a_* \gt 1$ tidak konsisten dengan lubang hitam Kerr vakum.</p>
  <h4>Poin bahasan</h4><p>Penggabungan $r_+$ dan $r_-$ pada $a_* = 1$; jarak spasial tepat (proper radial distance) menuju horizon ekstrem bernilai tak hingga pada $t = \text{konstan}$; geometri <em>near-horizon extremal Kerr</em> (NHEK); ketiadaan horizon dan kemunculan singularitas telanjang untuk $a_* \gt 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Limit ekstrem: $\Delta = (r - M)^2$, $r_+ = r_- = M$, $\kappa = 0$, $\Omega_H = 1/(2M)$, $M_{\mathrm{irr}}/M = 1/\sqrt{2} \approx 0{,}7071$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi jarak radial pada $a_* = 1$: $\int_{M+\epsilon}^{r_0} \frac{\sqrt{\Sigma}}{r-M}\,dr \sim \sqrt{M^2+a^2\cos^2\theta}\,\ln(1/\epsilon) \to \infty$ saat $\epsilon \to 0$ (berbeda dari kasus $a_* \lt 1$ yang hingga).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bumi memiliki $a_* \approx 736{,}4 \gg 1$ dan tetap stabil karena ditopang materi padat; jika seluruh massanya dipadatkan tanpa kehilangan momentum sudut, ia tidak membentuk lubang hitam Kerr. Latihan: Hitung jarak radial tepat di ekuator dari $r = 3M$ ke $r_+ + 0{,}01M$ untuk $a_* = 0$ vs $a_* = 1$.</p>
  <h4>Batas Cakupan</h4><p>Korespondensi dualitas kuantum Kerr/CFT untuk geometri NHEK hanya disinggung sebagai topik riset mutakhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $a_* = 1$ ke batas spin astrofisika Thorne $a_* \le 0{,}998$ (Bab 11) dan Hukum ke-3 termodinamika (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak radial koordinat $r - r_+ = 0$ berarti jarak fisik nol pada kasus ekstrem.</p>
  <p><strong>Sumber:</strong> Bardeen & Horowitz (1999), Phys. Rev. D 60, 104030; Thorne (1974), ApJ 191, 507–519.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ergosfer, Frame Dragging, dan Efek Lense–Thirring</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas daerah unik di luar horizon peristiwa tempat ruang-waktu terseret melampaui kecepatan cahaya relatif terhadap pengamat jauh, mendefinisikan permukaan batas statis $r_E(\theta)$, serta merumuskan kecepatan sudut seret-kerangka $\omega$ dan efek Lense–Thirring.</p>
  <details>
  <summary><h3>A. Permukaan batas statis (ergosurface) dari g_tt = 0</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi tepat tempat vektor Killing waktu $\xi_{(t)}^\mu$ berubah dari bak-waktu menjadi bak-ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bentuk 3-dimensi ergosfer $r_E(\theta)$ dan membuktikan bahwa ia menyentuh horizon peristiwa di kutub.</p>
  <h4>Poin bahasan</h4><p>Persamaan $g_{tt} = -(1 - 2Mr/\Sigma) = 0$; akar luar $r_E(\theta) = M + \sqrt{M^2 - a^2\cos^2\theta}$; perbedaan tebal ergosfer antara ekuator ($r_E = 2M$) dan kutub ($r_E = r_+$).</p>
  <h4>Definisi &amp; notasi</h4><p>$r_E(\theta) = r_g\left(1 + \sqrt{1 - a_*^2\cos^2\theta}\right)$; definisi ergosfer: wilayah $r_+ \lt r \lt r_E(\theta)$ dengan $g_{tt} \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian tanda $g_{tt}$: untuk $r \gt r_E(\theta)$, $g_{tt} \lt 0$ (pengamat statis $dr=d\theta=d\phi=0$ mungkin ada). Di dalam $r_+ \lt r \lt r_E(\theta)$, $g_{tt} \gt 0$ sehingga $ds^2 \gt 0$ untuk kurva statis (mustahil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $a_* = 0{,}900$, di ekuator $r_E = 2{,}000\,r_g$ dan $r_+ = 1{,}4359\,r_g$ (tebal $0{,}5641\,r_g$); di kutub $\theta = 0$, $r_E = r_+ = 1{,}4359\,r_g$ (tebal nol). Latihan: Hitung sudut $\theta$ tempat $r_E(\theta) = 1{,}75\,r_g$ bagi $a_* = 0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Akar dalam $r_{E,-}(\theta) = M - \sqrt{M^2 - a^2\cos^2\theta}$ berada di dalam horizon Cauchy dan hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Menjadi arena geometris tempat proses Penrose (Bab 8) dan superradiansi (Bab 9) bekerja.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas statis $r_E$ dengan horizon peristiwa $r_+$; di antara keduanya cahaya dan materi masih dapat meloloskan diri ke tak hingga.</p>
  <p><strong>Sumber:</strong> Penrose (1969), Riv. Nuovo Cimento 1, 252–276; Carroll (2004), Spacetime and Geometry, Bab 6.6.</p>
  </details>
  <details>
  <summary><h3>B. Kecepatan sudut seret-kerangka omega dan pengamat ZAMO</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan keluarga pengamat lokal tanpa momentum sudut (Zero-Angular-Momentum Observers) yang bergerak bersama putaran ruang-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\omega(r,\theta)$ dan rentang kecepatan sudut yang diizinkan $[\Omega_{\min}, \Omega_{\max}]$ di luar horizon.</p>
  <h4>Poin bahasan</h4><p>Pengamat ZAMO memenuhi $L_z = p_\phi = 0$; derivasi $\omega = -g_{t\phi}/g_{\phi\phi}$; batas kecepatan cahaya lokal bagi sembarang pengamat dengan $dr=d\theta=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega(r,\theta) = -\frac{g_{t\phi}}{g_{\phi\phi}} = \frac{2Mar}{(r^2+a^2)^2 - a^2\Delta\sin^2\theta}$; batas $\Omega_{\pm} = \omega \pm \sqrt{\omega^2 - g_{tt}/g_{\phi\phi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kurva melingkar bak-waktu ($ds^2 \lt 0$), diperlukan $g_{tt} + 2g_{t\phi}\Omega + g_{\phi\phi}\Omega^2 \lt 0$, yang ekuivalen dengan $\Omega_- \lt \Omega \lt \Omega_+$. Di dalam ergosfer ($g_{tt} \gt 0$), kedua batas $\Omega_-$ dan $\Omega_+$ bertanda positif sehingga seluruh pengamat wajib berputar searah lubang hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di horizon $r = r_+$, $\Delta = 0$ sehingga $\omega(r_+, \theta) = \frac{2Mar_+}{(r_+^2+a^2)^2} = \frac{a}{2Mr_+} = \Omega_H$ (tak bergantung $\theta$). Latihan: Hitung $\omega$ di ekuator pada $r = 2r_g$ untuk $a_* = 0{,}80$ dan bandingkan dengan $\Omega_H$.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi tetrad ortonormal lokal ZAMO secara penuh dirujuk ke makalah Bardeen, Press & Teukolsky (1972).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $\Omega_-$ dan $\Omega_+$ ke kondisi orbit foton serta energi negatif di Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seret-kerangka merupakan gaya gesek mekanis terhadap eter atau fluida; ia adalah efek murni geometri metrik ruang-waktu vakum.</p>
  <p><strong>Sumber:</strong> Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan rotasi lokal dan energi negatif dalam ergosfer</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara aljabar bahwa vektor Killing waktu $\xi_{(t)}^\mu$ yang menjadi bak-ruang memungkinkan partikel memiliki energi total $E = -p_\mu\xi_{(t)}^\mu \lt 0$ relatif terhadap pengamat jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa energi lokal terukur oleh ZAMO selalu positif sekalipun energi Killing $E$ bernilai negatif.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara energi Killing asimptotik $E = -p_t$ dan energi lokal terukur $E_{\mathrm{lokal}} = -p_\mu u_{\mathrm{ZAMO}}^\mu \gt 0$; syarat kinematik $E \lt 0$ menuntut $L_z \lt 0$ (gerak mundur relatif terhadap putaran lubang hitam).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan energi: $E_{\mathrm{lokal}} = \alpha^{-1}(E - \omega L_z)$, dengan faktor lapse ZAMO $\alpha = \sqrt{\Delta\Sigma / A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $E_{\mathrm{lokal}} \gt 0$ dan $\alpha \gt 0$, diperoleh $E \gt \omega L_z$. Untuk mendapatkan $E \lt 0$, momentum sudut partikel wajib memenuhi $L_z \lt E/\omega \lt 0$ (retrograde), sambil tetap memenuhi $d\phi/dt \gt 0$ relatif terhadap pengamat jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $a_* = 0{,}998$ di $r = 1{,}2\,r_g$ ($\theta=\pi/2$), $\omega \approx 0{,}36\,r_g^{-1}$; partikel dengan $L_z = -4\,m r_g$ dapat memiliki $E = -0{,}5\,m$ sementara $E_{\mathrm{lokal}} \gt 0$. Latihan: Tunjukkan bahwa di luar ergosfer ($g_{tt} \lt 0$), dua vektor bak-waktu masa depan $p^\mu$ dan $\xi_{(t)}^\mu$ wajib memenuhi $p_\mu\xi_{(t)}^\mu \lt 0$ sehingga $E \gt 0$.</p>
  <h4>Batas Cakupan</h4><p>Proses tumbukan/peluruhan yang menghasilkan partikel $E \lt 0$ dibahas secara penuh di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat $E \lt 0$ ke efisiensi proses Penrose (Bab 8B).</p>
  <h4>Kesalahan umum</h4><p>Mengira partikel berenergi negatif $E \lt 0$ melanggar relativitas khusus secara lokal; energi kinetik lokalnya di kerangka inersia bebas selalu positif.</p>
  <p><strong>Sumber:</strong> Penrose (1969), Riv. Nuovo Cimento 1, 252–276; Wald (1984), General Relativity, Bab 12.4.</p>
  </details>
  <details>
  <summary><h3>D. Limit medan lemah: presesi Lense–Thirring (1918)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju presesi gravitomagnetik sebuah giroskop yang mengorbit benda bermassa dan berotasi perlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung vektor laju presesi Lense–Thirring $\vec{\Omega}_{\mathrm{LT}}$ dari momen sudut sumber $\vec{J}$ dan posisi $\vec{r}$.</p>
  <h4>Poin bahasan</h4><p>Analogi gravitoelektromagnetisme (GEM) linear; perbedaan laju presesi geodetis (de Sitter) akibat massa $M$ versus presesi Lense–Thirring akibat momentum sudut $J$; ketergantungan $1/r^3$ dan faktor sudut $(3(\hat{r}\cdot\vec{J})\hat{r} - \vec{J})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\vec{\Omega}_{\mathrm{LT}} = \frac{G}{c^2 r^3}\left[3(\vec{J}\cdot\hat{r})\hat{r} - \vec{J}\right]$; rata-rata orbit polar melingkar berjari-jari $R$: $\langle\Omega_{\mathrm{LT}}\rangle = \frac{GJ}{2c^2 R^3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan presesi giroskop: (1) tentukan $J = I\omega_B$ benda pusat dan jari-jari orbit $R$; (2) hitung $\Omega_{\mathrm{LT}}$ dalam rad/s; (3) konversikan ke milidetik busur per tahun (mas/yr) memakai $1\,\mathrm{rad/s} = 6{,}509\times 10^{15}\,\mathrm{mas/yr}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada orbit polar Bumi setinggi $642\,\mathrm{km}$ ($R = 7027{,}4\,\mathrm{km}$, $J_\oplus = 5{,}847\times 10^{33}\,\mathrm{kg\,m^2/s}$), rumus analitik orbit lingkaran memberi $\Omega_{\mathrm{LT}} = 40{,}72\,\mathrm{mas/yr}$ (koreksi bentuk elips dan multipol Bumi menghasilkan $-39{,}2\,\mathrm{mas/yr}$). Latihan: Bandingkan nilai $\Omega_{\mathrm{LT}}$ pada orbit GEO ($R = 42164\,\mathrm{km}$) terhadap orbit LEO $642\,\mathrm{km}$.</p>
  <h4>Batas Cakupan</h4><p>Detail desain instrumen eksperimen ruang angkasa disajikan di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ekspansi medan lemah Kerr (Bab 2C) ke uji empiris Gravity Probe B dan LAGEOS (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Melupakan ketergantungan $1/r^3$ atau menyamakannya dengan presesi geodetis yang berskala $1/r^{5/2}$.</p>
  <p><strong>Sumber:</strong> Lense & Thirring (1918), Phys. Z. 19, 156–163; Everitt et al. (2011), Phys. Rev. Lett. 106, 221101.</p>
  </details>
  <details>
  <summary><h3>E. Analogi fluida gravitomagnetik dan presesi bidang orbit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan presesi nodal bidang orbit partikel miring (efek Bardeen–Petterson) akibat <em>frame dragging</em> di sekitar benda berotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju presesi garis simpul naik (nodal precession) $\Omega_{\mathrm{nodal}}$ bagi orbit miring lemah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan presesi sumbu spin giroskop (Lense–Thirring) dan presesi bidang orbit (nodal precession $\dot{\Omega} = 2GJ/(c^2 R^3 (1-e^2)^{3/2})$); penyelarasan piringan akresi miring menuju bidang ekuator lubang hitam.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju presesi nodal: $\dot{\Omega}_{\mathrm{LT}} = \frac{2GJ}{c^2 a_{\mathrm{orb}}^3 (1-e^2)^{3/2}}$ (tidak bergantung pada inklinasi $i$ pada orde terdepan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem astrofisika di sekitar bintang neutron atau lubang hitam, rasio $\dot{\Omega}_{\mathrm{LT}}/\Omega_{\mathrm{orb}} \approx 2 a_* (r_g/R)^{3/2}$ menunjukkan kapan efek seret-kerangka menjadi dominan dalam dinamika piringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada satelit LAGEOS ($a_{\mathrm{orb}} \approx 12270\,\mathrm{km}$, $e \approx 0{,}0045$), $\dot{\Omega}_{\mathrm{LT}} \approx 31\,\mathrm{mas/yr}$. Latihan: Hitung rasio $\dot{\Omega}_{\mathrm{LT}}/\Omega_{\mathrm{orb}}$ untuk partikel di $R = 10\,r_g$ pada $a_* = 0{,}9$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan viskositas turbulen MRI dalam efek Bardeen–Petterson dirujuk ke literatur astrofisika plasma.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke uji satelit LAGEOS/LARES di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan faktor $1/2$ pada presesi giroskop kutub dengan faktor $2$ pada presesi nodal bidang orbit.</p>
  <p><strong>Sumber:</strong> Bardeen & Petterson (1975), ApJ 195, L65–L67; Ciufolini & Pavlis (2004), Nature 431, 958–960.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Uji Empiris Frame Dragging: Gravity Probe B dan LAGEOS</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas verifikasi eksperimental utama atas efek geodetis dan <em>frame dragging</em> Lense–Thirring di medan gravitasi Bumi melalui misi satelit Gravity Probe B (GP-B) dan pelacakan laser satelit LAGEOS/LARES.</p>
  <details>
  <summary><h3>A. Arsitektur eksperimen dan geometri orbit Gravity Probe B</h3></summary>
  <p><strong>Catatan:</strong> Membedah rancangan orbit polar melingkar GP-B untuk memisahkan sinyal geodetis (utara–selatan) dan sinyal Lense–Thirring (timur–barat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan pemilihan orbit polar, bintang pemandu IM Pegasi, dan orientasi saling tegak lurus kedua efek presesi.</p>
  <h4>Poin bahasan</h4><p>Parameter orbit: ketinggian $642\,\mathrm{km}$ ($R = 7027{,}4\,\mathrm{km}$, $v = 7531{,}3\,\mathrm{m/s}$); empat giroskop kuarsa lebur superkonduktor; sistem teleskop kriogenik berpendingin helium cair $1{,}8\,\mathrm{K}$ yang terkunci pada bintang IM Pegasi (HR 8703).</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor presesi geodetis $\vec{\Omega}_G = \frac{3GM}{2c^2 R^3}(\vec{r}\times\vec{v})$ (di bidang orbit, arah utara–selatan); vektor Lense–Thirring $\vec{\Omega}_{\mathrm{LT}}$ (tegak lurus bidang orbit, arah timur–barat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan inklinasi orbit $i = 90^\circ$ memaksa sumbu momentum sudut orbit tegak lurus terhadap sumbu rotasi Bumi $\vec{J}_\oplus$, sehingga proyeksi drift geodetis dan frame-dragging terpisah ortogonal pada bola langit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $M_\oplus = 5{,}972\times 10^{24}\,\mathrm{kg}$ dan $R = 7027{,}4\,\mathrm{km}$, rumus analitik orbit polar lingkaran memberi $\Omega_G = 6603{,}9\,\mathrm{mas/yr}$ dan $\Omega_{\mathrm{LT}} = 40{,}72\,\mathrm{mas/yr}$. Latihan: Tentukan seberapa besar pergeseran sudut dalam mikroradian setelah 1 tahun untuk kedua efek.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail manufaktur lapisan tipis niobium atau perisai magnetik superkonduktor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori medan lemah Bab 4D langsung ke data empiris misi NASA/Stanford.</p>
  <h4>Kesalahan umum</h4><p>Mengira sinyal <em>frame dragging</em> lebih besar daripada presesi geodetis; faktanya $\Omega_G$ sekitar 168 kali lebih besar daripada $\Omega_{\mathrm{LT}}$.</p>
  <p><strong>Sumber:</strong> Everitt et al. (2011), Phys. Rev. Lett. 106, 221101, doi:10.1103/PhysRevLett.106.221101.</p>
  </details>
  <details>
  <summary><h3>B. Hasil akhir GP-B (2011) dan analisis ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan angka resmi hasil pengukuran GP-B setelah pemodelan <em>patch effect</em> elektrostatis, serta membandingkannya terhadap prediksi GR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung simpangan baku (z-score) dan ketelitian relatif antara data eksperimen GP-B dan prediksi teoretis relativitas umum.</p>
  <h4>Poin bahasan</h4><p>Prediksi GR untuk GP-B: geodetis $-6606{,}1\,\mathrm{mas/yr}$ dan <em>frame dragging</em> $-39{,}2\,\mathrm{mas/yr}$; hasil terukur: geodetis $-6601{,}8 \pm 18{,}3\,\mathrm{mas/yr}$ dan <em>frame dragging</em> $-37{,}2 \pm 7{,}2\,\mathrm{mas/yr}$; identifikasi sumber kesalahan utama berupa torsi <em>patch effect</em> permukaan rotor–rumah giroskop.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif: $\delta_{\mathrm{rel}} = \sigma / |\text{prediksi}|$; deviasi terstandardisasi: $z = (x_{\mathrm{ukur}} - x_{\mathrm{GR}})/\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi statistik: geodetis $z_G = (-6601{,}8 - (-6606{,}1))/18{,}3 = +0{,}23\,\sigma$ (akurasi $0{,}28\%$); frame-dragging $z_{\mathrm{LT}} = (-37{,}2 - (-39{,}2))/7{,}2 = +0{,}28\,\sigma$ (akurasi $19\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kedua hasil berada jauh di dalam interval kepercayaan $1\sigma$ prediksi Einstein, dengan <em>frame dragging</em> menolak nilai nol pada taraf $\approx 5{,}2\sigma$. Latihan: Hitung selang kepercayaan $95\%$ untuk kedua pengukuran dan periksa apakah prediksi GR tercakup.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian sistematis penuh dari laporan teknis Stanford tahun 2015.</p>
  <h4>Keterkaitan</h4><p>Memberikan bukti langsung untuk suku metrik silang $g_{t\phi}$ yang menjadi jantung solusi Kerr.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan GP-B gagal menguji <em>frame dragging</em> karena galat $19\%$; taraf signifikansi $5{,}2\sigma$ secara tegas memverifikasi keberadaan efek tersebut.</p>
  <p><strong>Sumber:</strong> Everitt et al. (2011), Phys. Rev. Lett. 106, 221101; Everitt et al. (2015), Class. Quantum Grav. 32, 224001.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan gerak diri bintang pemandu dan koreksi multipol Bumi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa akurasi mas/yr menuntut koreksi gerak diri bintang acuan IM Pegasi dan bentuk non-bola medan gravitasi Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mengapa presisi $J_2$ Bumi jauh lebih besar dibandingkan efek <em>frame dragging</em> dan bagaimana koreksinya dilakukan.</p>
  <h4>Poin bahasan</h4><p>Pengukuran VLBI radio untuk posisi serta gerak diri IM Pegasi; harmonik zonal medan gravitasi Bumi ($J_2 \approx 1{,}0826\times 10^{-3}$) dari misi GRACE; kompensasi aberasi cahaya tahunan akibat orbit Bumi mengelilingi Matahari.</p>
  <h4>Definisi &amp; notasi</h4><p>Besar gerak diri IM Pegasi $\sim 20\text{--}30\,\mathrm{mas/yr}$ dengan ketidakpastian sub-mas/yr dari VLBI; koreksi orbit elips $a_{\mathrm{orb}}, e, i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur reduksi sinyal: $\vec{\Omega}_{\mathrm{GR}} = \vec{\Omega}_{\mathrm{terukur}} - \vec{\mu}_{\mathrm{IM\,Peg}} - \vec{\Omega}_{\mathrm{torsi}} - \vec{\Omega}_{\mathrm{klasik}}$, dengan setiap komponen membawa propagasi ketidakpastian kuadratik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ketidakpastian gerak diri bintang adalah $0{,}15\,\mathrm{mas/yr}$, ia hanya menyumbang $(0{,}15/7{,}2)^2 \approx 0{,}04\%$ terhadap varians total pengukuran <em>frame dragging</em>. Latihan: Hitung kontribusi ketidakpastian gerak diri jika angkanya naik menjadi $2\,\mathrm{mas/yr}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma korelasi sinyal VLBI radio astronomi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas akurasi GP-B ke metode komplementer satelit LAGEOS/LARES di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bintang pemandu di bola langit benar-benar diam pada ketelitian milidetik busur per tahun.</p>
  <p><strong>Sumber:</strong> Ransom et al. (2011), ApJ 734, L36; Everitt et al. (2011), PRL 106, 221101.</p>
  </details>
  <details>
  <summary><h3>D. Pelacakan laser satelit LAGEOS, LAGEOS 2, dan LARES</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pendekatan orbit pasif bola padat bermassa jenis tinggi untuk mengukur presesi nodal Lense–Thirring tanpa giroskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan strategi kombinasi linear dua atau tiga satelit guna membatalkan galat dominan harmonik zonal $J_2$.</p>
  <h4>Poin bahasan</h4><p>Pengukuran <em>Satellite Laser Ranging</em> (SLR) berketelitian milimeter; strategi Ciufolini–Pavlis (2004) menggabungkan simpul LAGEOS dan LAGEOS 2; penambahan LARES (2012) berdensitas sangat tinggi (paduan tungsten) untuk menekan efek non-gravitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi linear: $\delta\dot{\Omega}_{\mathrm{L1}} + c_1 \delta\dot{\Omega}_{\mathrm{L2}} \approx (1 + c_1\frac{\dot{\Omega}_{\mathrm{LT,2}}}{\dot{\Omega}_{\mathrm{LT,1}}})\dot{\Omega}_{\mathrm{LT,1}}$ dengan $c_1$ dipilih agar koefisien $\delta J_2$ nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur eliminasi: (1) tulis residu presesi nodal tiap satelit sebagai fungsi linear $\delta J_2, \delta J_4, \mu_{\mathrm{LT}}$; (2) pecahkan koefisien bobot $c_k$ untuk menghilangkan suku dominan $\delta J_2$ berdasarkan model geopotensial GRACE; (3) estimasi faktor normalisasi $\mu_{\mathrm{LT}}$ ($\mu_{\mathrm{LT}}=1$ untuk GR).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kombinasi LAGEOS dan LAGEOS 2 oleh Ciufolini & Pavlis melaporkan $\mu_{\mathrm{LT}} = 0{,}99 \pm 0{,}05$ (10% dengan batas sistematik konservatif), sementara GP-B memberi verifikasi independen pada orbit polar. Latihan: Jika galat $\delta J_2$ menghasilkan presesi $50\,\mathrm{mas/yr}$ pada satelit A dan $-40\,\mathrm{mas/yr}$ pada satelit B, cari nilai $c_1$ yang membatalkannya.</p>
  <h4>Batas Cakupan</h4><p>Kontroversi estimasi galat sistematik harmonik zonal orde tinggi (mis. $J_4, J_6$) hanya diringkas secara berimbang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bukti <em>frame dragging</em> untuk dibandingkan dengan uji astrofisika kuat pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu satelit saja sudah cukup untuk memisahkan sinyal Lense–Thirring dari ketidakpastian kebulatan pepat Bumi.</p>
  <p><strong>Sumber:</strong> Ciufolini & Pavlis (2004), Nature 431, 958–960; Ciufolini et al. (2016), Eur. Phys. J. C 76, 120.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan GP-B, LAGEOS, dan uji pulsar ganda</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis tiga rezim uji efek gravito-magnetik dan menempatkan uji medan lemah terhadap uji lubang hitam medan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi parameter kekuatan medan $\Phi/c^2$ dan akurasi relatif dari masing-masing eksperimen.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kuantitatif $\Phi/c^2 = GM/(c^2 R)$ di sekitar Bumi ($\sim 7\times 10^{-10}$), pulsar ganda ($\sim 10^{-6}\text{--}10^{-1}$), dan horizon Kerr ($\sim 0{,}5\text{--}1$); keterbatasan ekstrapolasi medan lemah ke medan kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pasca-Newtonian berparameter (PPN) $\gamma$ dan $\alpha_1, \alpha_2$; presesi Lense–Thirring berskala $(1 + \gamma)/2$ sehingga GR memprediksi faktor tepat $1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel perbandingan terukur: GP-B menguji efek gravitomagnetik secara langsung dari satu benda (Bumi) dengan ketelitian $\sim 19\%$; LAGEOS/LARES menguji presesi nodal dengan model GRACE; keduanya mengonfirmasi tanda dan orde magnitudo suku $g_{t\phi}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rasio kekuatan medan $\Phi/c^2$ antara GP-B dan horizon Kerr adalah $\sim 10^{-9}$, menunjukkan mengapa uji astrofisika gelombang gravitasi (Buku 53 & Bab 17) tetap diperlukan. Latihan: Hitung nilai $\Phi/c^2$ pada orbit ISS ($400\,\mathrm{km}$) dan orbit bintang S2 di pericenter ($\sim 120\,\mathrm{AU}$ dari Sgr A*).</p>
  <h4>Batas Cakupan</h4><p>Detail presesi spin pulsar PSR J0737-3039 diserahkan ke Buku 55 (studi kasus uji lapangan dan langit).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian medan lemah dan membuka bagian dinamika medan kuat pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa verifikasi GP-B di medan lemah otomatis membuktikan ketiadaan modifikasi gravitasi di sekitar horizon lubang hitam.</p>
  <p><strong>Sumber:</strong> Will (2014), Living Rev. Relativ. 17, 4, doi:10.12942/lrr-2014-4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Geodesik Kerr, Konstanta Carter, dan Orbit ISCO</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dinamika partikel uji bermassa dan foton di ruang-waktu Kerr melalui pemisahan persamaan Hamilton–Jacobi, menurunkan konstanta Carter $\mathcal{Q}$, serta menghitung jari-jari orbit melingkar stabil terdalam (ISCO) prograde dan retrograde beserta efisiensi radiasi akresi.</p>
  <details>
  <summary><h3>A. Pemisahan persamaan Hamilton–Jacobi dan konstanta Carter</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana aksi Hamilton–Jacobi terpisah sempurna ke koordinat $r$ dan $\theta$ untuk menghasilkan empat integral gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ansatz aksi $S$ dan mengidentifikasi konstanta pemisah Carter $\mathcal{K}$ serta $\mathcal{Q}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan Hamilton–Jacobi $g^{\mu\nu}(\partial_\mu S)(\partial_\nu S) = -\mu^2$; ansatz separasi $S = -\frac{1}{2}\mu^2\lambda - Et + L_z\phi + S_r(r) + S_\theta(\theta)$; definisi konstanta Carter $\mathcal{Q} = \mathcal{K} - (L_z - aE)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat konstanta gerak: massa diam $\mu$, energi $E$, momentum sudut aksial $L_z$, dan konstanta Carter $\mathcal{Q}$ (dengan $\mathcal{Q} = 0$ tepat untuk orbit bidang ekuator $\theta = \pi/2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi ansatz $S$ menghasilkan dua persamaan terpisah: $\Sigma\frac{dr}{d\lambda} = \pm\sqrt{\mathcal{R}(r)}$ dan $\Sigma\frac{d\theta}{d\lambda} = \pm\sqrt{\Theta(\theta)}$, dengan $\Theta(\theta) = \mathcal{Q} - \cos^2\theta\left[a^2(\mu^2 - E^2) + L_z^2/\sin^2\theta\right]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Periksa bahwa untuk orbit ekuator ($\theta = \pi/2, \dot{\theta} = 0$), $\Theta(\pi/2) = \mathcal{Q} = 0$. Latihan: Verifikasi bahwa pada batas $a = 0$, konstanta $\mathcal{K}$ mereduksi tepat menjadi kuadrat momentum sudut total $L^2 = L_x^2 + L_y^2 + L_z^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan integrasi fungsi eliptik Jacobi Weierstrass untuk orbit eksentrik umum yang melintasi kutub.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan simetri tersembunyi tensor Killing (Bab 2D) ke orbit foton bola (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengira konstanta Carter selalu positif; untuk orbit vortikal di sekitar ekuator tertentu, $\mathcal{Q}$ dapat bernilai negatif sementara $\mathcal{K} \ge 0$.</p>
  <p><strong>Sumber:</strong> Carter (1968), Phys. Rev. 174, 1559–1571; Chandrasekhar (1983), The Mathematical Theory of Black Holes, Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan gerak radial-sudut dalam waktu Mino</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter waktu Mino $\tilde{\lambda}$ yang memisahkan laju perubahan $r$ dan $\theta$ secara penuh untuk analisis numerik dan orbit terikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan diferensial terpisah untuk $t, r, \theta, \phi$ dan mengenali frekuensi fundamental orbit terikat.</p>
  <h4>Poin bahasan</h4><p>Definisi parameter waktu Mino $d\tilde{\lambda} = d\lambda / \Sigma$; bentuk eksplisit potensial radial $\mathcal{R}(r) = [E(r^2+a^2) - aL_z]^2 - \Delta[\mu^2 r^2 + (L_z - aE)^2 + \mathcal{Q}]$; ketiga frekuensi dasar $\Omega_r, \Omega_\theta, \Omega_\phi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial radial $\mathcal{R}(r)$ berderajat 4 dalam $r$; titik balik orbit terjadi pada akar $\mathcal{R}(r) = 0$ dan $\Theta(\theta) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam waktu Mino: $\frac{dr}{d\tilde{\lambda}} = \pm\sqrt{\mathcal{R}(r)}$, $\frac{d\theta}{d\tilde{\lambda}} = \pm\sqrt{\Theta(\theta)}$, $\frac{dt}{d\tilde{\lambda}} = T_r(r) + T_\theta(\theta)$, $\frac{d\phi}{d\tilde{\lambda}} = \Phi_r(r) + \Phi_\theta(\theta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ekuator pada batas Schwarzschild ($a=0, \mathcal{Q}=0$), $\mathcal{R}(r) = E^2 r^4 - r(r-2M)(\mu^2 r^2 + L_z^2)$, mereproduksi potensial efektif klasik $V_{\mathrm{eff}}$. Latihan: Tuliskan syarat akar ganda $\mathcal{R}(r) = 0$ dan $\mathcal{R}'(r) = 0$ untuk orbit melingkar ekuator.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan orbit EMRI (<em>extreme mass-ratio inspiral</em>) dengan gaya diri gravitasi diserahkan ke pustaka riset LISA.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan jari-jari ISCO (Bab 6C) dan bola foton (Bab 7A).</p>
  <h4>Kesalahan umum</h4><p>Menganggap orbit di Kerr dapat direduksi ke satu bidang tetap; akibat $a \neq 0$, presesi Lense–Thirring membuat frekuensi $\Omega_\theta \neq \Omega_\phi$ sehingga orbit miring berbentuk pra-simetris tiga dimensi.</p>
  <p><strong>Sumber:</strong> Mino (2003), Phys. Rev. D 67, 084027; Drasco & Hughes (2004), Phys. Rev. D 69, 044015.</p>
  </details>
  <details>
  <summary><h3>C. Orbit melingkar ekuator dan rumus ISCO Bardeen–Press–Teukolsky</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan jari-jari orbit melingkar stabil terdalam ($r_{\mathrm{ISCO}}$) untuk gerakan searah (prograde) dan berlawanan arah (retrograde) terhadap putaran lubang hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $r_{\mathrm{ISCO}}$ menggunakan persamaan aljabar Bardeen–Press–Teukolsky untuk sembarang spin $a_*$.</p>
  <h4>Poin bahasan</h4><p>Kondisi orbit melingkar stabil marginal: $\mathcal{R} = \mathcal{R}' = \mathcal{R}'' = 0$; pemisahan tanda $+$ (prograde) dan $-$ (retrograde); pergerakan drastis ISCO prograde dari $6r_g$ menuju $r_g$ saat $a_* \to 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel bantu: $Z_1 = 1 + (1 - a_*^2)^{1/3}[(1 + a_*)^{1/3} + (1 - a_*)^{1/3}]$; $Z_2 = \sqrt{3a_*^2 + Z_1^2}$; $r_{\mathrm{ISCO}}/r_g = 3 + Z_2 \mp \sqrt{(3 - Z_1)(3 + Z_1 + 2Z_2)}$ (tanda $-$ untuk prograde, $+$ untuk retrograde).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai terverifikasi (dalam $r_g$): $a_*=0{,}000 \to (6{,}000,\,6{,}000)$; $a_*=0{,}500 \to (4{,}233,\,7{,}555)$; $a_*=0{,}700 \to (3{,}393,\,8{,}143)$; $a_*=0{,}900 \to (2{,}321,\,8{,}717)$; $a_*=0{,}998 \to (1{,}237,\,8{,}994)$; $a_*=1{,}000 \to (1{,}000,\,9{,}000)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lubang hitam berputar sangat cepat ($a_* = 0{,}998$) memungkinkan tepi dalam piringan akresi prograde mendekat hampir lima kali lebih rapat ke pusat ($1{,}237\,r_g$ vs $6{,}000\,r_g$), sedangkan piringan retrograde terdorong mundur ke $8{,}994\,r_g$. Latihan: Hitung $Z_1, Z_2$, dan $r_{\mathrm{ISCO}}$ secara manual untuk $a_* = 0{,}500$.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh tekanan radiasi dan tebal vertikal piringan (<em>slim disk</em>) yang dapat mendorong tepi dalam sedikit di bawah ISCO dirujuk ke literatur akresi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan efisiensi energi akresi (Bab 6D) dan metode pengukuran spin dari profil garis Fe K$\alpha$ (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $r_{\mathrm{ISCO}}$ untuk $a_* = 1$ dengan menyamakannya dengan jarak fisik nol ke horizon; dalam koordinat Boyer–Lindquist $r_{\mathrm{ISCO}} = r_+ = r_g$, namun jarak spasial tepat antaranya tetap besar.</p>
  <p><strong>Sumber:</strong> Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369, doi:10.1086/151796.</p>
  </details>
  <details>
  <summary><h3>D. Energi ikat ISCO dan efisiensi radiasi akresi Novikov–Thorne</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi spesifik $E/\mu$ pada orbit ISCO untuk menentukan batas atas efisiensi pengubahan massa diam menjadi radiasi piringan akresi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan efisiensi radiasi $\eta_{\mathrm{acc}} = 1 - E_{\mathrm{ISCO}}/\mu$ dan menjelaskan mengapa lubang hitam Kerr jauh lebih efisien daripada fusi nuklir.</p>
  <h4>Poin bahasan</h4><p>Energi orbital spesifik prograde $E_{\mathrm{pro}}/\mu = \frac{r^{3/2} - 2Mr^{1/2} + aM^{1/2}}{r^{3/4}\sqrt{r^{3/2} - 3Mr^{1/2} + 2aM^{1/2}}}$; perbandingan efisiensi akresi Schwarzschild ($5{,}72\%$), Thorne ($32{,}10\%$), dan Kerr ekstrem ($42{,}26\%$) terhadap fusi hidrogen ($\sim 0{,}7\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi radiasi akresi tipis: $\eta_{\mathrm{acc}} = 1 - E_{\mathrm{ISCO}}/\mu$. Pada $a_* = 1$, $E_{\mathrm{ISCO}}/\mu = 1/\sqrt{3} \approx 0{,}5774$ sehingga $\eta_{\mathrm{acc}} = 1 - 1/\sqrt{3} \approx 42{,}26\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai terverifikasi $\eta_{\mathrm{acc}}$: $a_*=0{,}000 \to 5{,}72\%$; $a_*=0{,}500 \to 8{,}21\%$; $a_*=0{,}700 \to 10{,}36\%$; $a_*=0{,}900 \to 15{,}58\%$; $a_*=0{,}998 \to 32{,}10\%$; $a_*=1{,}000 \to 42{,}26\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan laju akresi $\dot{M} = 1\,M_\odot/\mathrm{yr}$ pada $a_* = 0{,}998$, luminositas piringan mencapai $L = 0{,}321\,\dot{M}c^2 \approx 1{,}82\times 10^{39}\,\mathrm{W}$ (setara $\sim 4{,}8\times 10^{12}\,L_\odot$). Latihan: Hitung peningkatan luminositas bila lubang hitam berpindah dari $a_* = 0$ ke $a_* = 0{,}9$ pada laju $\dot{M}$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pada praktik $a_* = 1$, rumus prograde $E_{\mathrm{pro}}$ berbentuk $0/0$ pada substitusi langsung $r = M$; evaluasi dilakukan melalui limit $a_* \to 1^-$.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami evolusi batas spin Thorne pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh $42{,}26\%$ massa yang jatuh langsung berubah menjadi sinar gamma di horizon; energi tersebut dipancarkan bertahap dari piringan akresi di luar ISCO.</p>
  <p><strong>Sumber:</strong> Page & Thorne (1974), ApJ 191, 499–506; Thorne (1974), ApJ 191, 507–519.</p>
  </details>
  <details>
  <summary><h3>E. Orbit miring, orbit bola, dan stabilitas marginal (MBCO)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan orbit terikat paling dalam (marginally bound circular orbit, $r_{\mathrm{MB}}$) dari ISCO serta menguraikan orbit sferis non-ekuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $r_{\mathrm{MB}}$ di ekuator dan menjelaskan mengapa partikel tak terikat jatuh dari $r_{\mathrm{MB}}$ tanpa hambatan.</p>
  <h4>Poin bahasan</h4><p>Syarat orbit melingkar terikat marginal: $E/\mu = 1$ (energi tepat sama dengan partikel diam di tak hingga); rumus analitik $r_{\mathrm{MB}}/r_g = 2 \mp a_* + 2\sqrt{1 \mp a_*}$; pergerakan orbit bola berjari-jari konstan dengan $\mathcal{Q} \gt 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{\mathrm{MB}}$ prograde: $r_g(2 - a_* + 2\sqrt{1 - a_*})$; $r_{\mathrm{MB}}$ retrograde: $r_g(2 + a_* + 2\sqrt{1 + a_*})$. Urutan radial: $r_+ \lt r_{\mathrm{ph}} \lt r_{\mathrm{MB}} \lt r_{\mathrm{ISCO}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $a_* = 0$: $r_{\mathrm{MB}} = 4r_g$ dan $r_{\mathrm{ISCO}} = 6r_g$. Untuk $a_* = 1$: $r_{\mathrm{MB,pro}} = r_g$ dan $r_{\mathrm{MB,ret}} = (3 + 2\sqrt{2})r_g \approx 5{,}828\,r_g$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di sekitar lubang hitam Schwarzschild, piringan akresi tebal bertekanan gas tinggi dapat memiliki tepi dalam antara $4r_g$ dan $6r_g$. Latihan: Hitung $r_{\mathrm{MB}}$ prograde dan retrograde untuk $a_* = 0{,}80$ dan susun urutan terhadap $r_+$ dan $r_{\mathrm{ISCO}}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis penuh orbit bola miring stabil di dekat horizon (Wilkins 1972) dirujuk tanpa menurunkan persamaan akar polinomial derajat 6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $r_{\mathrm{MB}}$ ke batas penangkapan foton $r_{\mathrm{ph}}$ pada Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan batas orbit terikat ($E=\mu$) dengan batas orbit stabil ($\mathcal{R}''=0$); antara $r_{\mathrm{MB}}$ dan $r_{\mathrm{ISCO}}$ masih ada orbit melingkar tetapi tidak stabil terhadap gangguan kecil.</p>
  <p><strong>Sumber:</strong> Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369; Wilkins (1972), Phys. Rev. D 5, 814–822.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan frekuensi Kepler, episklik, dan nodal (QPO)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tiga frekuensi orbital dasar di sekitar orbit melingkar ekuator sebagai jembatan menuju osilasi kuasi-periodik sinar-X (QPO).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi orbital $\Omega_\phi$, episklik radial $\Omega_r$, dan episklik vertikal $\Omega_\theta$ pada metrik Kerr.</p>
  <h4>Poin bahasan</h4><p>Rumus eksak $\Omega_\phi = \pm\frac{M^{1/2}}{r^{3/2} \pm aM^{1/2}}$; pemecahan degenerasi $\Omega_\phi \neq \Omega_\theta \neq \Omega_r$ akibat $a \neq 0$; keterkaitan $\Omega_r = 0$ tepat di $r = r_{\mathrm{ISCO}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Omega_r^2 = \Omega_\phi^2\left(1 - \frac{6M}{r} \pm \frac{8aM^{1/2}}{r^{3/2}} - \frac{3a^2}{r^2}\right)$; $\Omega_\theta^2 = \Omega_\phi^2\left(1 \mp \frac{4aM^{1/2}}{r^{3/2}} + \frac{3a^2}{r^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi presesi periastron didefinisikan sebagai $\Omega_{\mathrm{per}} = \Omega_\phi - \Omega_r$, sedangkan frekuensi presesi nodal adalah $\Omega_{\mathrm{nod}} = \Omega_\phi - \Omega_\theta$ (menggeneralisasi rumus Lense–Thirring Bab 4E ke medan kuat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $a_* = 0$, $\Omega_\theta = \Omega_\phi$ sehingga tidak ada presesi nodal, tetapi $\Omega_r = \Omega_\phi\sqrt{1 - 6M/r} \lt \Omega_\phi$ (presesi periastron tetap ada). Latihan: Verifikasi bahwa pada $a_* = 0{,}5$, substitusi $r = 4{,}233\,r_g$ (prograde ISCO) membuat $\Omega_r^2 \approx 0$.</p>
  <h4>Batas Cakupan</h4><p>Identifikasi model resonansi QPO astrofisika tertentu pada sistem biner sinar-X (seperti GRS 1915+105) dibahas seperlunya di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika orbit Kerr ke presesi medan lemah (Bab 4) dan uji spektroskopi/variabilitas (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\Omega_\theta = \Omega_\phi$ selalu berlaku di medan gravitasi berotasi; perbedaan keduanya inilah yang memicu presesi nodal Lense–Thirring medan kuat.</p>
  <p><strong>Sumber:</strong> Okazaki, Kato & Fukue (1987), PASJ 39, 457–473; Stella & Vietri (1998), ApJ 492, L59–L62.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bola Foton dan Asimetri Bayangan Kerr</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan geodesik null ($\mu = 0$) di ruang-waktu Kerr, orbit foton melingkar ekuator prograde dan retrograde, parameter tumbukan kritis $(\xi, \eta)$, serta bentuk bayangan asimetris berbentuk huruf D tanpa mengulang rincian observasi VLBI EHT yang berada di Buku 45.</p>
  <details>
  <summary><h3>A. Orbit foton ekuator prograde dan retrograde</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan jari-jari orbit foton tidak stabil di bidang ekuator dari potensial null $\mathcal{R}(r) = 0$ dan $\mathcal{R}'(r) = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $r_{\mathrm{ph}}^-$ (prograde) dan $r_{\mathrm{ph}}^+$ (retrograde) untuk sembarang spin $a_*$.</p>
  <h4>Poin bahasan</h4><p>Kondisi $\mu = 0, \mathcal{Q} = 0$; pemisahan jari-jari foton searah putaran dan berlawanan arah putaran lubang hitam; batas Schwarzschild $r_{\mathrm{ph}} = 3r_g$ dan batas ekstrem $r_{\mathrm{ph}}^- = r_g$, $r_{\mathrm{ph}}^+ = 4r_g$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus eksak Bardeen: $r_{\mathrm{ph}}^{\mp} = 2r_g\left\{1 + \cos\left[\frac{2}{3}\arccos(\mp |a_*|)\right]\right\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai terverifikasi (satuan $r_g$): $a_*=0{,}000 \to (3{,}000,\,3{,}000)$; $a_*=0{,}500 \to (2{,}347,\,3{,}532)$; $a_*=0{,}700 \to (2{,}013,\,3{,}725)$; $a_*=0{,}900 \to (1{,}558,\,3{,}910)$; $a_*=0{,}998 \to (1{,}074,\,3{,}998)$; $a_*=1{,}000 \to (1{,}000,\,4{,}000)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $a_* = 0{,}900$, foton prograde mengorbit pada $1{,}558\,r_g$ (nyaris menempel pada horizon $1{,}436\,r_g$), sedangkan foton retrograde berada di $3{,}910\,r_g$. Latihan: Evaluasi rumus kosinus untuk $a_* = 0{,}500$ dan buktikan selisih kedua radius mencapai $1{,}185\,r_g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika plasma bercahaya yang mengisi wilayah di sekitar bola foton (milik Buku 45).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas foton ke parameter tumbukan bayangan lubang hitam (Bab 7B) dan mode <em>quasinormal</em> ringdown (Bab 17D).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan orbit foton dengan orbit ISCO partikel bermassa; seluruh orbit foton melingkar Kerr bersifat tidak stabil terhadap gangguan radial.</p>
  <p><strong>Sumber:</strong> Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369; Chandrasekhar (1983), Mathematical Theory of Black Holes, Bab 7.63.</p>
  </details>
  <details>
  <summary><h3>B. Orbit foton bola dan parameter tumbukan kritis (xi, eta)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas analisis ke lintasan foton miring ($\mathcal{Q} \gt 0$) yang membentuk selubung <em>photon shell</em> tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pasangan parameter tumbukan kritis $\xi(r) = L_z/E$ dan $\eta(r) = \mathcal{Q}/E^2$ sebagai fungsi radius $r$.</p>
  <h4>Poin bahasan</h4><p>Normalisasi konstanta gerak oleh energi foton $E$; syarat $\mathcal{R}(r) = 0$ dan $\mathcal{R}'(r) = 0$ menghasilkan kurva parametrik $(\xi(r), \eta(r))$ sepanjang interval $r \in [r_{\mathrm{ph}}^-, r_{\mathrm{ph}}^+]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\xi(r) = -\frac{r^2(r - 3M) + a^2(r + M)}{a(r - M)}$; $\eta(r) = -\frac{r^3[r(r - 3M)^2 - 4a^2 M]}{a^2(r - M)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan kurva bayangan: (1) tetapkan sudut inklinasi pengamat $\theta_o$; (2) tentukan rentang $r$ yang memenuhi $\eta + a^2\cos^2\theta_o - \xi^2\cot^2\theta_o \ge 0$; (3) petakan ke koordinat langit $(\alpha, \beta)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas $a_* = 0$, syarat $\eta + \xi^2 = 27M^2$ memberikan radius bayangan melingkar $\sqrt{27}\,r_g \approx 5{,}196\,r_g$. Latihan: Substitusikan $r = 3M$ ke rumus $\xi(r)$ untuk $a_* = 0{,}5$ dan periksa tanda $\eta(r)$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan lanjutan sub-cincin foton orde $n=1,2,3$ (<em>photon rings</em>) dan indeks Lyapunov merujuk pada pustaka interferometri antariksa lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 6A (konstanta Carter) ke bentuk bayangan D (Bab 7C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap parameter tumbukan $\xi$ saja cukup untuk melukis batas bayangan; untuk pengamat non-polar, $\eta$ wajib dipakai secara simultan.</p>
  <p><strong>Sumber:</strong> Bardeen (1973), dalam Black Holes (Les Houches 1972); Teo (2003), Gen. Relativ. Gravit. 35, 1909–1926.</p>
  </details>
  <details>
  <summary><h3>C. Asimetri bayangan Kerr berbentuk huruf D</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana seret-kerangka mendistorsi tepi bayangan prograde menjadi lebih datar sementara tepi retrograde membulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat langit $(\alpha, \beta)$ pengamat jauh dan membedakan pergeseran sentroid bayangan terhadap spin $a_*$ dan inklinasi $\theta_o$.</p>
  <h4>Poin bahasan</h4><p>Koordinat kartesian pada bidang langit: $\alpha = -\xi/\sin\theta_o$ dan $\beta = \pm\sqrt{\eta + a^2\cos^2\theta_o - \xi^2\cot^2\theta_o}$; efek perataan tepi kiri (prograde) pada inklinasi ekuator $\theta_o = 90^\circ$ yang mencapai maksimum di $a_* \to 1$; ketiadaan asimetri saat pengamat berada tepat di kutub ($\theta_o = 0^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter pergeseran bayangan $\Delta\alpha = \alpha_{\mathrm{pro}} + \alpha_{\mathrm{ret}}$ dan rasio kebundaran (diameter vertikal dibagi horizontal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\theta_o = 90^\circ$ dan $a_* = 1$, tepi prograde terpotong lurus di $\alpha = -2M$ sementara tepi retrograde mencapai $\alpha = +7M$ (diameter horizontal tetap $9M$ namun bergeser ke kanan sebesar $2{,}5M$ dari pusat koordinat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran diameter sudut bayangan Sgr A* oleh EHT ($\approx 51{,}8\,\mu\mathrm{as}$) konsisten dengan skala $2\sqrt{27}\,\theta_g$, namun ketelitiannya belum cukup untuk mengunci $a_*$ secara tunggal tanpa pemodelan polarisasi. Latihan: Evaluasi $\alpha$ dan $\beta$ pada titik ekstrem $\theta_o = 90^\circ$ untuk $a_* = 0{,}9$ dan $r = 1{,}558\,r_g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rekonstruksi citra eht-imaging, interferometri baseline bumi, atau variabilitas 10 menit Sgr A* (dibahas di Buku 45).</p>
  <h4>Keterkaitan</h4><p>Merujuk silang langsung ke Buku 45 untuk pengamatan astrofisika EHT serta ke Bab 17 untuk batasan uji teorema <em>no-hair</em>.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bayangan lubang hitam berputar pada sumbu kutub ($\theta_o = 0^\circ$) juga berbentuk huruf D; pada garis pandang kutub bayangan tetap berupa lingkaran sempurna.</p>
  <p><strong>Sumber:</strong> Bardeen (1973), Les Houches 1972; Johannsen & Psaltis (2010), ApJ 718, 446–454.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran merah gravitasi dan efek Doppler relativistik</h3></summary>
  <p><strong>Catatan:</strong> Membedah kontribusi gabungan <em>frame dragging</em>, kecepatan orbit, dan potensial gravitasi terhadap warna serta kecerahan cahaya yang keluar dari dekat horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor pergeseran merah $g_{\mathrm{red}} = E_{\mathrm{obs}}/E_{\mathrm{emit}}$ bagi pengamat di tak hingga dari sumber di orbit melingkar ekuator.</p>
  <h4>Poin bahasan</h4><p>Definisi faktor pergeseran frekuensi $g_{\mathrm{red}} = \frac{(p_\mu u^\mu)_{\mathrm{obs}}}{(p_\mu u^\mu)_{\mathrm{emit}}}$; penguatan kecerahan (<em>Doppler beaming</em>) mengikuti hukum $I_{\mathrm{obs}}/I_{\mathrm{emit}} = g_{\mathrm{red}}^3$ (intensitas spesifik $I_\nu/\nu^3$ invarian).</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{\mathrm{red}} = \frac{\sqrt{-g_{tt} - 2\Omega_\phi g_{t\phi} - \Omega_\phi^2 g_{\phi\phi}}}{1 - \Omega_\phi \xi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) masukkan $\Omega_\phi$ dari Bab 6F untuk orbit prograde atau retrograde; (2) masukkan parameter tumbukan foton $\xi = L_z/E$; (3) evaluasi $g_{\mathrm{red}}$ untuk sisi mendekat ($\xi \gt 0$) dan sisi menjauh ($\xi \lt 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di piringan akresi tipis, sisi yang bergerak mendekati pengamat tampak berkali-kali lebih terang dan bergeser biru dibandingkan sisi yang menjauh, menghasilkan asimetri sabit terang khas citra lubang hitam. Latihan: Evaluasi $g_{\mathrm{red}}$ untuk sumber diam di $r = 3M$ pada $a_* = 0$ ($\Omega_\phi = 0$) dan bandingkan dengan nilai $1/\sqrt{3} \approx 0{,}577$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transportasi radiasi terpolarisasi penuh (parameter Stokes $Q, U, V$) dalam plasma termagnetisasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spektrum energi foton keluar ke metode profil garis Fe K$\alpha$ pada Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek <em>frame dragging</em> dalam rumus $g_{\mathrm{red}}$ atau memakai rumus Doppler klasik $1 + v/c$ di dekat $r_{\mathrm{ISCO}}$.</p>
  <p><strong>Sumber:</strong> Cunningham (1975), ApJ 202, 788–802; Luminet (1979), A&A 75, 228–235.</p>
  </details>
  <details>
  <summary><h3>E. Efek lensa gravitasi medan kuat dan rotasi Faraday gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Meringkas penyimpangan sudut pembelokan cahaya orde tinggi di sekitar Kerr serta perputaran bidang polarisasi cahaya (efek Skrotskii).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pembelokan prograde versus retrograde pada pendekatan medan kuat serta memahami prinsip rotasi bidang polarisasi akibat $g_{t\phi}$.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan sudut defleksi asimptotik pada tanda $a\cdot b$ (pembelokan lebih besar pada foton retrograde dibandingkan prograde untuk parameter tumbukan sama); paralel transport vektor polarisasi linear menghasilkan rotasi sudut Skrotskii.</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi spin orde terdepan sudut defleksi Einstein di ekuator: $\Delta\hat{\alpha} = \frac{4GM}{c^2 b} \mp \frac{4GMa}{c^2 b^2}$ (tanda $-$ prograde, $+$ retrograde).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan kuantitatif pada $b = 10\,r_g$ dan $a_* = 0{,}9$: suku Schwarzschild $0{,}400\,\mathrm{rad}$, koreksi Kerr $\mp 0{,}036\,\mathrm{rad}$ ($\sim 9\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Foton prograde yang melintas sangat dekat melewati <em>frame dragging</em> terseret searah sehingga mengalami sudut belok lebih kecil untuk nilai $|b|$ yang sama dibandingkan foton retrograde. Latihan: Hitung persentase selisih sudut defleksi prograde dan retrograde pada $b = 20\,r_g$ untuk $a_* = 0{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Teori lensa gravitasi medan lemah umum (kurva kritis, Einstein ring, mikrolensing) tidak diulang karena merupakan cakupan Buku 51.</p>
  <h4>Keterkaitan</h4><p>Menautkan Buku 51 (lensing) dengan geometri rotasi penuh Buku 54.</p>
  <h4>Kesalahan umum</h4><p>Menganggap efek pembelokan cahaya gravitasi murni simetris kiri-kanan di sekitar sumber berputar.</p>
  <p><strong>Sumber:</strong> Bozza (2003), Phys. Rev. D 67, 103006; Sereno & De Luca (2006), Phys. Rev. D 74, 123009.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Proses Penrose dan Massa Tak Tereduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mekanisme ekstraksi energi rotasi murni dari ergosfer lubang hitam Kerr yang diajukan Roger Penrose (1969), menurunkan teorema luas dan massa tak tereduksi Christodoulou (1970), serta menghitung batas efisiensi maksimum teoretis $29{,}29\%$.</p>
  <details>
  <summary><h3>A. Mekanisme pemecahan partikel di dalam ergosfer</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan eksperimen pikiran Penrose saat satu partikel masuk ke ergosfer lalu terpecah menjadi dua fragmen dengan salah satunya berenergi Killing negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan hukum kekekalan 4-momentum lokal $p_0^\mu = p_1^\mu + p_2^\mu$ untuk membuktikan $E_2 \gt E_0$.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi kinematik: partikel masuk ($E_0 \gt 0$) masuk ke wilayah $r_+ \lt r \lt r_E(\theta)$, terbelah menjadi fragmen 1 ($E_1 \lt 0, L_{z1} \lt 0$ jatuh ke horizon) dan fragmen 2 ($E_2 = E_0 - E_1 \gt E_0$ lolos ke tak hingga).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekekalan energi dan momentum sudut asimptotik: $E_0 = E_1 + E_2$, $L_{z0} = L_{z1} + L_{z2}$; perubahan parameter lubang hitam $\delta M = E_1 \lt 0$ dan $\delta J = L_{z1} \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas rasio perubahan dari syarat melintasi horizon ($E_{\mathrm{lokal}} \gt 0$): $\delta M - \Omega_H \delta J \ge 0$. Karena $\delta J \lt 0$, dimungkinkan $\delta M \lt 0$ selama $\delta M \ge \Omega_H \delta J$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika fragmen 1 memiliki $\delta M = -0{,}1\,m$ dan $\delta J = -1\,m r_g$ pada $a_* = 0{,}998$ ($\Omega_H = 0{,}4693/r_g$), cek bahwa $\delta M - \Omega_H \delta J = -0{,}1 + 0{,}4693 = +0{,}3693 \gt 0$ (sah secara fisis!), dan fragmen 2 keluar membawa $E_2 = 1{,}1\,m$. Latihan: Tentukan nilai minimum $L_{z1}$ untuk menghasilkan $E_1 = -0{,}2\,m$ pada $a_* = 0{,}900$ ($\Omega_H = 0{,}3134/r_g$).</p>
  <h4>Batas Cakupan</h4><p>Kesulitan astrofisika praktis (batas Wald bahwa kecepatan pecah harus mencapai $v \gt 0{,}5c$) dibahas di Bab 8D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat energi negatif Bab 4C langsung ke penurunan massa tak tereduksi Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proses Penrose menyedot energi dari dalam horizon peristiwa; seluruh pemecahan wajib terjadi di luar $r_+$, yaitu di dalam ergosfer.</p>
  <p><strong>Sumber:</strong> Penrose (1969), Riv. Nuovo Cimento 1, 252–276; Penrose & Floyd (1971), Nature Phys. Sci. 229, 177–179.</p>
  </details>
  <details>
  <summary><h3>B. Massa tak tereduksi (irreducible mass) Christodoulou</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan adanya batas bawah massa lubang hitam yang tidak pernah dapat berkurang dalam proses klasik apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $M_{\mathrm{irr}}$ dan mengonfirmasi hubungannya dengan luas permukaan horizon $A_H$.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial $dM_{\mathrm{irr}} \ge 0$ dari ketidaksamaan $\delta M \ge \Omega_H \delta J$; pemisahan energi total menjadi massa tak tereduksi dan energi rotasi; hubungan $A_H = 16\pi M_{\mathrm{irr}}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\mathrm{irr}} = \sqrt{\frac{M^2 + \sqrt{M^4 - J^2}}{2}} = M\sqrt{\frac{1 + \sqrt{1 - a_*^2}}{2}}$; persamaan energi rotasi: $M^2 = M_{\mathrm{irr}}^2 + \frac{J^2}{4M_{\mathrm{irr}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proses reversibel memenuhi $\delta M = \Omega_H \delta J$ sehingga $\delta M_{\mathrm{irr}} = 0$ (luas horizon konstan). Proses ireversibel memenuhi $\delta M \gt \Omega_H \delta J$ sehingga $M_{\mathrm{irr}}$ bertambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk sisa penggabungan GW150914 ($M = 62\,M_\odot$, $a_* = 0{,}67$), diperoleh $M_{\mathrm{irr}} = 57{,}87\,M_\odot$, sehingga energi rotasi maksimum yang dapat diekstraksi mencapai $E_{\mathrm{rot,max}} = M - M_{\mathrm{irr}} = 4{,}13\,M_\odot c^2$. Latihan: Verifikasi identitas $M^2 = M_{\mathrm{irr}}^2 + J^2/(4M_{\mathrm{irr}}^2)$ untuk $a_* = 0{,}900$.</p>
  <h4>Batas Cakupan</h4><p>Pengurangan massa melalui penguapan kuantum Hawking (melanggar teorema luas klasik) dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstansi $M_{\mathrm{irr}}$ ke Hukum ke-2 mekanika lubang hitam (Bab 16A).</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh massa $M$ lubang hitam Kerr dapat dikonversi menjadi energi lewat proses Penrose; paling sedikit $70{,}71\%$ massanya terkunci sebagai $M_{\mathrm{irr}}$.</p>
  <p><strong>Sumber:</strong> Christodoulou (1970), Phys. Rev. Lett. 25, 1596–1597; Christodoulou & Ruffini (1971), Phys. Rev. D 4, 3552–3555.</p>
  </details>
  <details>
  <summary><h3>C. Batas efisiensi ekstraksi energi maksimum 29,29%</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi energi rotasi maksimum $\eta_P = (M - M_{\mathrm{irr}})/M$ di sepanjang rentang spin $a_* \in [0, 1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan angka batas atas $\eta_{P,\max} = 1 - 1/\sqrt{2} \approx 29{,}29\%$ serta membacanya pada kasus astrofisika.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan monoton $\eta_P(a_*)$ terhadap putaran; perbandingan tajam antara efisiensi ekstraksi spin Kerr ($29{,}29\%$), efisiensi akresi tipis ($32{,}10\%$ pada $a_*=0{,}998$), dan fusi nuklir bintang ($\sim 0{,}7\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_P(a_*) = 1 - \frac{M_{\mathrm{irr}}}{M} = 1 - \sqrt{\frac{1 + \sqrt{1 - a_*^2}}{2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel nilai terverifikasi: $a_*=0{,}000 \to 0{,}00\%$; $a_*=0{,}500 \to 3{,}41\%$; $a_*=0{,}700 \to 7{,}42\%$; $a_*=0{,}900 \to 15{,}27\%$; $a_*=0{,}998 \to 27{,}09\%$; $a_*=1{,}000 \to 29{,}29\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perhatikan bahwa $\eta_P$ melonjak sangat curam mendekati $a_* = 1$ (dari $15{,}27\%$ di $0{,}900$ menjadi $27{,}09\%$ di $0{,}998$). Latihan: Hitung energi rotasi dalam Joule untuk lubang hitam supermasif $M = 10^9\,M_\odot$ dengan $a_* = 0{,}900$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggabungkan energi akresi gas (Bab 6D) dengan energi rotasi Penrose tanpa menyatakan sumber energinya secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur efisiensi teoretis bagi superradiansi (Bab 9) dan mekanisme Blandford–Znajek (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyangka efisiensi satu peristiwa pemecahan partikel bebas bisa langsung mencapai $29{,}29\%$; angka $29{,}29\%$ adalah total akumulatif hingga seluruh spin habis menjadi $a_* = 0$.</p>
  <p><strong>Sumber:</strong> Christodoulou (1970), PRL 25, 1596; Misner, Thorne & Wheeler (1973), Gravitation, Bab 33.7.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakefisienan astrofisika dan batas kecepatan Wald</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kendala kinematik mekanisme Penrose partikel murni (batas Wald 1974) dan mengapa alam memilih versi elektromagnetiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan syarat kecepatan pecah $v \gt 0{,}5c$ pada kerangka pusat massa partikel awal.</p>
  <h4>Poin bahasan</h4><p>Analisis Wald (1974) dan Bardeen–Press–Teukolsky (1972) bahwa untuk menghasilkan fragmen $E_1 \lt 0$ dari partikel netral yang jatuh dari tak hingga, kecepatan pecah lokal harus melampaui $c/2$; ketidakmungkinan reaksi kimia atau tumbukan gas biasa mencapai batas ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas energi fragmen: $\frac{E_1}{\mu_1} \ge \gamma\left(\frac{E_0}{\mu_0} - v\sqrt{\left(\frac{E_0}{\mu_0}\right)^2 - 1 - \dots}\right)$; kondisi $E_1 \lt 0$ menuntut $\gamma v \gt 1/\sqrt{3}$, yakni $v \gt 0{,}5c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batas kecepatan: untuk reaksi nuklir tipikal ($v \sim 0{,}05c$), $E_1$ tetap positif; hanya proses relativistik ekstrem seperti peluruhan pasangan foton/medan magnet kuat (proses Penrose magnetik) yang dapat melampaui batas Wald.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembentukan jet astrofisika berdaya $10^{39}\,\mathrm{W}$ dari lubang hitam kuasar tidak menggunakan pemecahan batu/gas di ergosfer, melainkan medan elektromagnetik (Blandford–Znajek, Bab 10). Latihan: Hitung faktor Lorentz $\gamma$ yang sesuai dengan batas minimum $v = 0{,}5c$.</p>
  <h4>Batas Cakupan</h4><p>Rincian simulasi PIC (<em>particle-in-cell</em>) rekoneksi magnetik di ergosfer dirujuk ke literatur astrofisika plasma mutakhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keterbatasan mekanisme partikel murni ke gelombang superradiansi (Bab 9) dan medan magnetik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan proses Penrose mekanis merupakan mesin utama jet kuasar di alam semesta.</p>
  <p><strong>Sumber:</strong> Wald (1974), ApJ 191, 231–233; Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369.</p>
  </details>
  <details>
  <summary><h3>E. Proses Penrose magnetik dan tumbukan energi tinggi (BSW)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perluasan mekanisme Penrose ke partikel bermuatan listrik dan fenomena energi pusat massa tinggi (efek Bañados–Silk–West).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kontribusi potensial elektrostatik $-qA_t$ pada energi kanonik dan syarat efek BSW di dekat horizon ekstrem.</p>
  <h4>Poin bahasan</h4><p>Energi kanonik partikel bermuatan $E = -(p_t + qA_t)$ yang menurunkan ambang kecepatan Wald; akselerator lubang hitam Bañados–Silk–West (2009) saat $a_* \to 1$ dan salah satu partikel memiliki momentum sudut kritis $L_z = E/\Omega_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pusat massa dua partikel: $E_{\mathrm{cm}} = \sqrt{2m_0^2(1 - u_1^\mu u_{2\mu})}$, yang divergen saat $r \to r_+$ bila $a_* = 1$ dan $L_{z1} = 2M E_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan efek BSW: (1) pastikan partikel 1 berparameter kritis $\omega L_{z1} = E_1$; (2) evaluasi waktu jatuh koordinat (yang divergen secara logaritmik); (3) pertimbangkan batas spin Thorne ($a_* \le 0{,}998$) yang memangkas $E_{\mathrm{cm}}$ menjadi hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan keberadaan muatan dan medan magnet luar $B$, suku $qA_t$ dapat menembus syarat $E \lt 0$ jauh lebih mudah daripada partikel netral. Latihan: Tunjukkan bahwa untuk $a_* = 0{,}998$, momentum sudut kritis foton/partikel adalah $L_z/E = 1/\Omega_H \approx 2{,}131\,r_g$.</p>
  <h4>Batas Cakupan</h4><p>Isu pergeseran merah ekstrem yang meredam energi partikel produk BSW yang lolos ke tak hingga dicatat sebagai batas teoretis.</p>
  <h4>Keterkaitan</h4><p>Menautkan proses Penrose ke batas fisik Thorne (Bab 11) dan ekstraksi energi gelombang (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira efek BSW membuat lubang hitam astrofisika nyata memiliki energi tumbukan tak hingga; batas Thorne dan radiasi gravitasi membatasinya.</p>
  <p><strong>Sumber:</strong> Bañados, Silk & West (2009), Phys. Rev. Lett. 103, 111102; Wagh, Dhurandhar & Dadhich (1985), ApJ 290, 12–14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Superradiansi dan Bom Lubang Hitam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan analogi gelombang dari proses Penrose yaitu hamburan superradiant (Zel'dovich 1971; Misner 1972; Starobinsky 1973), persamaan master Teukolsky, serta mekanisme ketidakstabilan 'bom lubang hitam' bagi medan boson bermassa.</p>
  <details>
  <summary><h3>A. Syarat superradiansi gelombang di sekitar Kerr</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi frekuensi $\omega \lt m\Omega_H$ tempat gelombang boson yang terhambur dari lubang hitam Kerr kembali dengan amplitudo lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan hubungan kekekalan fluks energi–momentum sudut untuk mode harmonik $e^{-i\omega t + im\phi}$.</p>
  <h4>Poin bahasan</h4><p>Kenaikan amplitudo pantulan ($|\mathcal{R}|^2 \gt 1$) pada mode berfrekuensi rendah; hubungan kuantitatif antara fluks energi ke horizon $\dot{E}_H$ dan fluks momentum sudut $\dot{J}_H = (m/\omega)\dot{E}_H$; ketiadaan superradiansi pada medan fermion (akibat prinsip larangan Pauli).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat superradiansi Kerr: $0 \lt \omega \lt m\Omega_H$, dengan $m \in \mathbb{Z}^+$ bilangan kuantum azimut dan $\Omega_H = a/(2Mr_+)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari hukum luas $\delta A_H \propto \delta M - \Omega_H \delta J \ge 0$ dan rasio kuantum $\delta J / \delta M = m/\omega$, diperoleh $\delta M(1 - m\Omega_H/\omega) \ge 0$. Saat $0 \lt \omega \lt m\Omega_H$, tanda faktor $(1 - m\Omega_H/\omega)$ negatif sehingga $\delta M \lt 0$ (energi terekstraksi ke gelombang pantul).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $m = 1$ dan $a_* = 0{,}998$ ($\Omega_H = 0{,}4693/r_g$), amplifikasi terjadi bagi seluruh mode $0 \lt \omega r_g \lt 0{,}4693$. Gelombang gravitasi ($s=2, l=m=2$) dapat teramplifikasi maksimum hingga $\sim 138\%$! Latihan: Tentukan frekuensi maksimum (dalam Hz) bagi superradiansi mode $m = 1$ pada lubang hitam $10\,M_\odot$ dengan $a_* = 0{,}900$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan detail potensial hamburan untuk spin $s = 0, 1, 2$ dirangkum di Bab 9B tanpa menurunkan seluruh deret sferoidal spin-terbobot.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat $\omega \lt m\Omega_H$ ke batas energi negatif Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka elektron/fermion juga mengalami superradiansi; sifat positif-definit arus Dirac melarang amplifikasi tersebut di lubang hitam Kerr.</p>
  <p><strong>Sumber:</strong> Zel'dovich (1971), JETP Lett. 14, 180; Starobinsky (1973), Sov. Phys. JETP 37, 28; Brito, Cardoso & Pani (2020), Superradiance.</p>
  </details>
  <details>
  <summary><h3>B. Pengantar persamaan master Teukolsky untuk gangguan spin-s</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan persamaan gelombang linier terpisah yang mengatur gangguan medan skalar ($s=0$), elektromagnetik ($s=1$), dan gravitasi ($s=2$) pada latar belakang Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali pemisahan radial–sudut persamaan Teukolsky dan fungsi harmonik sferoidal berbobot-spin.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan formalisme Newman–Penrose untuk memperoleh satu persamaan diferensial parsial terpisah bagi gangguan $\psi_s = e^{-i\omega t + im\phi} R_{slm}(r)\,{}_sS_{lm}(\theta)$; arti fisik indeks bobot spin $s = 0, \pm 1, \pm 2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai $\Psi_0$ ($s=+2$) dan $\rho^{-4}\Psi_4$ ($s=-2$) menggambarkan radiasi gravitasi masuk dan keluar dari latar belakang Kerr.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi radial menggunakan koordinat kura-kura (<em>tortoise</em>) $dr_*/dr = (r^2+a^2)/\Delta$ memetakan horizon $r_+ \to -\infty$ dan asimptotik jauh $r \to +\infty$, sehingga kondisi batas gelombang masuk murni di horizon menjadi $R \sim e^{-i(\omega - m\Omega_H)r_*}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Periksa tanda kecepatan fase di horizon pada mode superradiant ($\omega \lt m\Omega_H$): bagi pengamat ZAMO gelombang bergerak masuk ke horizon, tetapi bagi pengamat jauh fluks energi mengarah keluar. Latihan: Integrasikan $dr_*/dr = (r^2+a^2)/\Delta$ secara analitik untuk batas $a = 0$ ($r_* = r + 2M\ln|r/2M - 1|$).</p>
  <h4>Batas Cakupan</h4><p>Solusi numerik <em>continued fraction</em> Leaver untuk frekuensi kuasi-normal hanya disebut pada konteks analisis spektrum Bab 17D.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat matematis utama bagi ketidakstabilan bom lubang hitam (Bab 9C) dan stabilitas linier Kerr (Bab 9E).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan Regge–Wheeler atau Zerilli milik Schwarzschild untuk menganalisis lubang hitam Kerr; keduanya gagal terpisah saat $a \neq 0$.</p>
  <p><strong>Sumber:</strong> Teukolsky (1973), ApJ 185, 635–647, doi:10.1086/152444.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakstabilan bom lubang hitam (black hole bomb)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana cermin pemantul di sekeliling lubang hitam Kerr memerangkap gelombang superradiant sehingga amplitudonya tumbuh eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung mekanisme umpan balik positif pada konsep Press–Teukolsky (1972) dan padanan alaminya pada medan boson bermassa $\mu_b$.</p>
  <h4>Poin bahasan</h4><p>Eksperimen pikiran cermin sferis Press–Teukolsky; peran alami suku massa boson $\mu_b^2$ sebagai sumur potensial pemantul di $r \gg r_g$ (<em>gravitational atom</em>); kondisi resonansi kopling gravitasi $\alpha_g = GM\mu_b / (\hbar c) \sim 0{,}1\text{--}0{,}5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi keadaan terikat mirip atom hidrogen: $\omega_n \approx \mu_b c^2/\hbar \left(1 - \frac{\alpha_g^2}{2n^2}\right)$; syarat pertumbuhan eksponensial: $\omega_R \lt m\Omega_H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan ekstraksi: (1) gelombang boson terperangkap antara penghalang sentrifugal dan penghalang massa $\mu_b$; (2) tiap pantulan di dekat ergosfer memicu amplifikasi superradiant; (3) momentum sudut lubang hitam turun hingga $\Omega_H \to \omega_R/m$ (<em>spin-down</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lubang hitam bermassa $M = 10\,M_\odot$, resonansi maksimum $\alpha_g \approx 0{,}4$ bersesuaian dengan partikel aksion ultralight bermassa $\mu_b c^2 \approx 5\times 10^{-12}\,\mathrm{eV}$. Latihan: Hitung massa aksion yang beresonansi dengan lubang hitam supermasif $M = 10^6\,M_\odot$ pada $\alpha_g = 0{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Deteksi langsung awan boson melalui radiasi gelombang gravitasi kontinu LISA/LIGO berada pada ranah riset masa depan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori murni Kerr ke batas pengamatan distribusi spin lubang hitam (Bab 11 dan Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bom lubang hitam dapat meledakkan lubang hitam dalam hitungan detik untuk sembarang massa; proses ini hanya menyedot energi rotasi dan berhenti otomatis saat $m\Omega_H = \omega_R$.</p>
  <p><strong>Sumber:</strong> Press & Teukolsky (1972), Nature 238, 211–212; Arvanitaki & Dubovsky (2011), Phys. Rev. D 83, 044026.</p>
  </details>
  <details>
  <summary><h3>D. Batas amplifikasi skalar, elektromagnetik, dan gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi pantulan maksimum superradiansi untuk tiga jenis medan boson tak bermassa di sekitar Kerr ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan magnitudo amplifikasi maksimum bagi spin $s = 0, 1, 2$ dan memahami peran efek <em>frame dragging</em> pada angka tersebut.</p>
  <h4>Poin bahasan</h4><p>Nilai amplifikasi energi maksimum pada $a_* \to 1$ ($l = m = 1$ atau $2$): skalar ($s=0$) sekitar $0{,}3\text{--}0{,}4\%$, elektromagnetik ($s=1$) sekitar $4{,}4\%$, gravitasi ($s=2$) sekitar $138\%$ (Teukolsky & Press 1974).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor penguatan energi: $Z_{slm} = |\mathcal{R}|^2 - 1$ (persentase energi tambahan dibandingkan gelombang datang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan fisis menunjukkan bahwa kopling spin-lapangan dengan rotasi ruang-waktu menguat tajam seiring naiknya spin medan $s$, dengan radiasi gravitasi mendominasi ekstraksi superradiant.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gelombang gravitasi berfrekuensi $\omega \approx 0{,}99\,m\Omega_H$ yang menghambur dari lubang hitam Kerr berputar ekstrem keluar dengan lebih dari dua kali lipat energi asalnya ($1 + 1{,}38 = 2{,}38$). Latihan: Bandingkan syarat $\omega \lt m\Omega_H$ antara mode $m=1$ dan $m=2$ pada $a_* = 0{,}998$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam koreksi hamburan gelombang bermassa besar ($\alpha_g \gg 1$) yang tertekan eksponensial.</p>
  <h4>Keterkaitan</h4><p>Memperkuat peran radiasi dan medan spin tinggi menuju mekanisme jet Blandford–Znajek (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyangka seluruh jenis gelombang selalu mengalami amplifikasi lebih dari $100\%$; untuk medan skalar penguatannya kurang dari setengah persen.</p>
  <p><strong>Sumber:</strong> Teukolsky & Press (1974), ApJ 193, 443–461; Brito, Cardoso & Pani (2020), Lecture Notes in Physics 971.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas linier ruang-waktu Kerr tak terganggu</h3></summary>
  <p><strong>Catatan:</strong> Meringkas status matematis pembuktian bahwa lubang hitam Kerr sub-ekstrem ($a_* \lt 1$) stabil terhadap gangguan gravitasi tanpa cermin pemantul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ketiadaan mode pertumbuhan eksponensial tanpa batas (Whiting 1989) dari ketidakstabilan superradiant bermassa.</p>
  <h4>Poin bahasan</h4><p>Teorema Whiting (1989) mengenai ketiadaan mode pertumbuhan bebas pada gangguan Teukolsky untuk $a_* \lt 1$; perkembangan mutakhir pembuktian stabilitas nonlinier kecil untuk Kerr berotasi lambat (Klainerman & Szeftel 2022–2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas mode: seluruh frekuensi eigen kuasi-normal $\omega = \omega_R + i\omega_I$ memenuhi $\omega_I \lt 0$ (meluruh secara eksponensial terhadap waktu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta status pembuktian: (1) Schwarzschild stabil linier dan nonlinier (Dafermos–Holzegel–Rodnianski); (2) Kerr sub-ekstrem tanpa massa bebas dari ketidakstabilan mode linier (Whiting); (3) kasus Kerr ekstrem ($a_* = 1$) memiliki ketidakstabilan Aretakis di sepanjang horizon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika dua lubang hitam bergabung membentuk Kerr (mis. GW150914), osilasi <em>ringdown</em> meluruh mulus mengikuti $\omega_I \lt 0$ menuju keadaan stasioner Kerr murni. Latihan: Jika suatu mode kuasi-normal memiliki $\omega_I = -0{,}08/t_g$, hitung waktu peluruhan $e$-folding $\tau = 1/|\omega_I|$ untuk massa $62\,M_\odot$ ($t_g = 0{,}305\,\mathrm{ms}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan estimasi Sobolev analisis PDE dalam makalah Klainerman–Szeftel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas Kerr ke keunikan <em>no-hair</em> (Bab 12) dan analisis <em>ringdown</em> (Bab 17D).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan superradiansi gelombang bebas (sekali pantul lalu pergi) dengan ketidakstabilan struktural lubang hitam Kerr.</p>
  <p><strong>Sumber:</strong> Whiting (1989), J. Math. Phys. 30, 1301–1305; Klainerman & Szeftel (2023), Comm. Pure Appl. Math. 76.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanisme Blandford–Znajek dan Jet Relativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah mesin elektromagnetik astrofisika utama yang mengekstraksi energi rotasi lubang hitam Kerr melalui garis medan magnet yang menembus ergosfer dan horizon, menghubungkan fisika ruang-waktu vakum dengan semburan jet relativistik pada inti galaksi aktif (AGN) dan GRB.</p>
  <details>
  <summary><h3>A. Elektrodinamika bebas-gaya (force-free) di sekitar Kerr</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prasyarat magnetosfer plasma encer yang ditembus medan magnet poloidal kuat di sekitar lubang hitam berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kondisi <em>force-free</em> $F_{\mu\nu}J^\nu = 0$ dan menjelaskan mengapa rotasi menciptakan medan listrik induksi di sekitar horizon.</p>
  <h4>Poin bahasan</h4><p>Kondisi plasma ideal konduktivitas tak hingga ($\vec{E}\cdot\vec{B} = 0$); <em>frame dragging</em> memelintir garis medan magnet poloidal menjadi komponen toroidal; pembangkitan potensial listrik raksasa (tegangan serupa dinamo unipolar) di antara kutub dan ekuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan <em>force-free</em>: $F_{\mu\nu}J^\nu = 0$ dengan tensor Faraday $F_{\mu\nu}$ dan rapat arus 4-vektor $J^\nu$; kecepatan sudut garis medan magnet $\Omega_F$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan energi menuntut kondisi pencocokan impedansi (<em>impedance matching</em>) di horizon peristiwa: $\Omega_F \approx \frac{1}{2}\Omega_H$, yang memaksimalkan ekstraksi daya elektromagnetik dari lubang hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk lubang hitam supermasif $M = 10^9\,M_\odot$ dengan medan magnet $B \sim 10^4\,\mathrm{G}$ ($1\,\mathrm{T}$) dan $a_* = 0{,}9$, beda potensial induksi melampaui $10^{20}\,\mathrm{V}$. Latihan: Tunjukkan secara fisis mengapa jika $\Omega_F = 0$ atau $\Omega_F = \Omega_H$, fluks daya Blandford–Znajek menghilang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan magnetohidrodinamika relativistik penuh (GRMHD) atau skema numerik HARM.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan astrofisika langsung dari keterbatasan proses Penrose mekanis (Bab 8D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi jet berasal dari 'keluarnya materi' menembus horizon; yang diekstraksi adalah energi rotasi ergosfer/horizon melalui vektor Poynting elektromagnetik.</p>
  <p><strong>Sumber:</strong> Blandford & Znajek (1977), MNRAS 179, 433–456, doi:10.1093/mnras/179.3.433.</p>
  </details>
  <details>
  <summary><h3>B. Rumus daya Blandford–Znajek dan pencocokan impedansi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan daya jet $P_{\mathrm{BZ}}$ terhadap fluks magnetik $\Phi_{\mathrm{BH}}$, massa $M$, dan kecepatan sudut horizon $\Omega_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran daya jet $P_{\mathrm{BZ}}$ dalam satuan SI maupun CGS serta menguji skalanya terhadap $a_*^2$.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan kuadratik $P_{\mathrm{BZ}} \propto \Omega_H^2 \Phi_{\mathrm{BH}}^2$; faktor geometri kopling $\kappa_g$ ($\approx 0{,}044\text{--}0{,}053$ untuk geometri monopol/parabolik); perluasan Tchekhovskoy untuk spin tinggi ($P_{\mathrm{BZ}} \propto \Omega_H^2 + c_1 \Omega_H^4 + c_2 \Omega_H^6$).</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\mathrm{BZ}} = \frac{\kappa_g}{4\pi c}\Omega_H^2 \Phi_{\mathrm{BH}}^2$; fluks magnetik yang menembus satu belahan horizon $\Phi_{\mathrm{BH}} = \int_{r_+} |B^r|\,dA$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi cepat: (1) hitung $\Omega_H = \frac{a_* c}{2 r_g(1 + \sqrt{1 - a_*^2})}$; (2) estimasi $\Phi_{\mathrm{BH}} \sim 2\pi r_+^2 B_H$ (satuan CGS Maxwell); (3) masukkan $\kappa_g \approx 0{,}05$ ke rumus $P_{\mathrm{BZ}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas spin rendah hingga sedang ($a_* \le 0{,}5$), $P_{\mathrm{BZ}} \propto a_*^2$; antara $a_* = 0{,}1$ dan $a_* = 0{,}99$, daya jet melonjak lebih dari 100 kali lipat! Latihan: Hitung rasio $P_{\mathrm{BZ}}(a_*=0{,}998) / P_{\mathrm{BZ}}(a_*=0{,}500)$ pada fluks magnetik $\Phi_{\mathrm{BH}}$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Rincian variasi geometri <em>split-monopole</em> versus parabolik dalam simulasi GRMHD dirujuk ke literatur Tchekhovskoy et al. (2011).</p>
  <h4>Keterkaitan</h4><p>Menautkan $\Omega_H$ (Bab 3C) dengan batas evolusi spin astrofisika (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $P_{\mathrm{BZ}} \propto a_*^2$ tanpa koreksi orde tinggi saat $a_* \to 1$, yang memprediksi daya jauh lebih rendah daripada nilai sebenarnya.</p>
  <p><strong>Sumber:</strong> Blandford & Znajek (1977), MNRAS 179, 433–456; Tchekhovskoy, Narayan & McKinney (2011), MNRAS 418, L79–L83.</p>
  </details>
  <details>
  <summary><h3>C. Paradigma membran (membrane paradigm) horizon</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan interpretasi fisis yang memperlakukan horizon peristiwa seolah-olah sebuah membran konduktor tipis berhambatan $377\,\Omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hambatan permukaan efektif $R_H$ horizon dan menafsirkan daya jet memakai analogi baterai–beban listrik.</p>
  <h4>Poin bahasan</h4><p>Model Thorne–Price–MacDonald (1986); kondisi batas arus permukaan pada horizon yang terealisasi sebagai hambatan vakum $R_H = 4\pi/c$ (CGS) $= \sqrt{\mu_0/\epsilon_0} \approx 377\,\Omega$ (SI); efisiensi maksimum saat hambatan beban plasma astrofisika $R_L \approx R_H$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hambatan permukaan horizon: $R_H = \frac{1}{\epsilon_0 c} = 376{,}73\,\Omega$; daya keluaran rangkaian ekivalen: $P_{\mathrm{jet}} = \mathcal{E}^2 \frac{R_L}{(R_H + R_L)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan $dP_{\mathrm{jet}}/dR_L = 0$ menghasilkan syarat $R_L = R_H$, sehingga setengah energi rotasi terdisipasi sebagai panas di horizon (menambah $M_{\mathrm{irr}}$) dan setengahnya mengalir keluar sebagai daya jet ($\Omega_F = \Omega_H/2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Analogi ini menjelaskan secara langsung mengapa proses Blandford–Znajek bersifat ireversibel: $50\%$ energi keluar ke jet dan $50\%$ meningkatkan entropi/luas horizon pada titik efisiensi maksimum. Latihan: Hitung persentase energi yang hilang ke horizon jika $R_L = 2R_H$.</p>
  <h4>Batas Cakupan</h4><p>Menekankan bahwa membran $377\,\Omega$ hanyalah analogi matematis efektif bagi pengamat luar, bukan materi padat fisik di horizon.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep disipasi horizon ke Hukum ke-2 termodinamika lubang hitam (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ada cangkang logam atau plasma statis berhambatan $377\,\Omega$ yang secara fisik berdiri di permukaan $r = r_+$.</p>
  <p><strong>Sumber:</strong> Thorne, Price & MacDonald (1986), Black Holes: The Membrane Paradigm, Yale University Press.</p>
  </details>
  <details>
  <summary><h3>D. Magnetically Arrested Disk (MAD) dan efisiensi jet melebihi 100%</h3></summary>
  <p><strong>Catatan:</strong> Mengulas temuan simulasi modern saat fluks magnetik menumpuk maksimum di sekitar lubang hitam Kerr sehingga daya jet melampaui $100\%\,\dot{M}c^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa efisiensi jet $\eta_{\mathrm{jet}} \gt 100\%$ tidak melanggar hukum kekekalan energi.</p>
  <h4>Poin bahasan</h4><p>Rezim MAD versus SANE (<em>Standard and Normal Evolution</em>); penumpukan fluks $\Phi_{\mathrm{BH}} \sim 50\sqrt{\dot{M}r_g^2 c}$ (CGS); ekstraksi langsung cadangan energi rotasi lubang hitam yang menghasilkan $\eta_{\mathrm{jet}} \approx 140\%$ pada $a_* = 0{,}99$ (Tchekhovskoy et al. 2011).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi daya jet: $\eta_{\mathrm{jet}} = P_{\mathrm{jet}} / (\dot{M}c^2)$; parameter fluks tak berdimensi $\phi_{\mathrm{BH}} = \Phi_{\mathrm{BH}} / \sqrt{\dot{M}r_g^2 c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selama $\phi_{\mathrm{BH}}$ mencapai nilai jenuh MAD ($\approx 50$), gaya tekanan magnetik menahan aliran gas masuk dan memanen energi rotasi $M - M_{\mathrm{irr}}$ sehingga energi bersih yang keluar lebih besar daripada laju massa diam yang jatuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lubang hitam berputar pada $a_* = 0{,}99$, energi jet $1{,}4\,\dot{M}c^2$ berarti $100\%$ dipasok setara massa akresi (dalam neraca) dan $40\%$ tambahan (bahkan lebih jika memperhitungkan energi panas) berasal dari perlambatan spin lubang hitam itu sendiri. Latihan: Tentukan penurunan spin $\Delta a_*$ yang dibutuhkan bila sistem $10^9\,M_\odot$ memancarkan daya jet $10^{40}\,\mathrm{W}$ selama $10^8$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Detail mekanisme ketidakstabilan <em>magnetic Rayleigh–Taylor</em> pada tepi dalam MAD dirujuk ke literatur GRMHD.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pembahasan batas spin astrofisika pada Bab 11 (pengaruh torsi magnetik terhadap batas Thorne).</p>
  <h4>Kesalahan umum</h4><p>Menyangka $\eta_{\mathrm{jet}} \gt 100\%$ melanggar hukum kekekalan energi; energi ekstra tersebut jelas berasal dari cadangan energi rotasi lubang hitam Kerr.</p>
  <p><strong>Sumber:</strong> Tchekhovskoy, Narayan & McKinney (2011), MNRAS 418, L79–L83; Narayan et al. (2022), MNRAS 511, 3795.</p>
  </details>
  <details>
  <summary><h3>E. Pembeda Blandford–Znajek versus Blandford–Payne</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua mekanisme peluncuran jet astrofisika yang sering disamakan: satu bertenaga spin lubang hitam (BZ) dan satu bertenaga rotasi piringan akresi (BP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi ciri fisis dan parameter penentu yang memisahkan mekanisme BZ dari BP.</p>
  <h4>Poin bahasan</h4><p>Sumber energi: BZ memanen spin ergosfer/horizon (Blandford–Znajek 1977); BP memanen energi ikat gravitasi piringan akresi melalui efek sentrifugal magnetik dengan sudut garis medan $\le 60^\circ$ terhadap bidang piringan (Blandford–Payne 1982); profil jet tulang belakang (<em>spine</em>, BZ, $\Gamma \gg 1$) versus selubung (<em>sheath</em>, BP).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat sudut peluncuran BP: $\theta_{\mathrm{B}} \lt 60^\circ$ terhadap bidang ekuator piringan; syarat BZ: garis medan harus menembus ergosfer/horizon dengan $a_* \neq 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel komparatif: BZ menghasilkan jet sempit sangat relativistik di sumbu putar yang bergantung kuat pada $a_*$; BP menghasilkan angin piringan yang lebih lebar dan berkecepatan sedang yang dapat bekerja bahkan pada bintang muda atau lubang hitam Schwarzschild ($a_* = 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada M87* (dan banyak kuasar keras-radio), inti jet sangat terkolimasi yang meluncur dengan faktor Lorentz $\Gamma \sim 10$ membutuhkan daya BZ dari lubang hitam berputar cepat. Latihan: Mengapa mekanisme BP tetap bisa bekerja pada objek bintang muda T Tauri sedangkan BZ tidak bisa?</p>
  <h4>Batas Cakupan</h4><p>Observasi polarisasi VLBI rinci dari M87* dirujuk ke publikasi EHT terkait tanpa mengulang teknik interferometrinya.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan ekstraksi energi rotasi (Bab 8–10) menuju keseimbangan evolusi spin (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua jet astrofisika membutuhkan lubang hitam berputar; angin piringan BP dapat muncul di sekitar bintang proto maupun lubang hitam statis.</p>
  <p><strong>Sumber:</strong> Blandford & Payne (1982), MNRAS 199, 883–903; Blandford & Znajek (1977), MNRAS 179, 433–456.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Batas Spin Thorne (a* ≤ 0,998)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa lubang hitam astrofisika yang tumbuh lewat akresi piringan tipis tidak pernah mencapai nilai ekstrem $a_* = 1$, membedah penurunan Kip Thorne (1974), serta mengevaluasi modifikasi batas tersebut oleh medan magnet dan penggabungan biner.</p>
  <details>
  <summary><h3>A. Evolusi spin melalui akresi piringan tipis (Bardeen 1970)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tanpa efek radiasi, gas yang jatuh dari ISCO terus meningkatkan spin lubang hitam hingga mencapai batas ekstrem $a_* = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan evolusi $da_*/d\ln M$ untuk piringan tipis ideal.</p>
  <h4>Poin bahasan</h4><p>Pertambahan massa $\delta M = E_{\mathrm{ISCO}}$ dan momentum sudut $\delta J = L_{\mathrm{ISCO}}$ dari setiap paket gas; derivasi Bardeen (1970) bahwa lubang hitam Schwarzschild yang mengakresi massa hingga $\sqrt{6} \approx 2{,}449$ kali massa awalnya mencapai $a_* = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan diferensial evolusi spin: $\frac{da_*}{d\ln M} = \frac{1}{M}\frac{L_{\mathrm{ISCO}}}{E_{\mathrm{ISCO}}} - 2a_*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanpa torsi radiasi, suku kanan selalu positif untuk $0 \le a_* \lt 1$ dan menuju nol tepat di $a_* = 1$. Rasio $M_{\mathrm{akhir}}/M_{\mathrm{awal}} = \sqrt{6} \approx 2{,}449$ diperoleh dengan mengintegrasikan dari $a_* = 0$ ke $a_* = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lubang hitam $10\,M_\odot$ tidak berputar mengakresi gas secara mulus dari piringan tipis, pada massa $24{,}49\,M_\odot$ ia akan mencapai batas ekstrem teoritis bila efek foton diabaikan. Latihan: Periksa nilai $\frac{da_*}{d\ln M}$ pada $a_* = 0$ ($E_{\mathrm{ISCO}} = \sqrt{8/9}$, $L_{\mathrm{ISCO}} = 2\sqrt{3}\,r_g$) dan tunjukkan nilainya $\sqrt{27/2} \approx 3{,}674$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan akresi bersifat koheren satu arah (prograde tetap), bukan episode akresi acak (<em>chaotic accretion</em>).</p>
  <h4>Keterkaitan</h4><p>Menjadi garis dasar sebelum memasukkan torsi pengereman foton Thorne pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menyangka lubang hitam harus mengakresi puluhan kali lipat massanya untuk berputar cepat; hanya diperlukan pertambahan $\sim 145\%$ massa untuk mencapai $a_* = 1$ secara ideal.</p>
  <p><strong>Sumber:</strong> Bardeen (1970), Nature 226, 64–65, doi:10.1038/226064a0.</p>
  </details>
  <details>
  <summary><h3>B. Torsi pengereman foton dan nilai kanonik a* = 0,998</h3></summary>
  <p><strong>Catatan:</strong> Membedah mekanisme fisika Kip Thorne (1974) yang membatasi spin maksimum akibat penangkapan selektif foton bermomentum sudut negatif oleh horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa lubang hitam lebih mudah menangkap foton retrograde daripada foton prograde saat $a_*$ mendekati $1$.</p>
  <h4>Poin bahasan</h4><p>Radiasi termal dari tepi dalam piringan akresi memancar isotropik; akibat asimetri penampang lintang tangkapan Kerr (sejalan dengan asimetri bayangan Bab 7C), foton bermomentum sudut berlawanan ($L_z \lt 0$) memiliki penampang lintang lebih besar daripada foton searah ($L_z \gt 0$); keseimbangan torsi tercapai tepat di $a_* = 0{,}998$.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kesetimbangan Thorne: $\left(\frac{dM}{dt}\right)_{\mathrm{gas}} + \left(\frac{dM}{dt}\right)_{\mathrm{rad}}$ dan $\left(\frac{dJ}{dt}\right)_{\mathrm{gas}} + \left(\frac{dJ}{dt}\right)_{\mathrm{rad}}$ menghasilkan $a_{*,\mathrm{eq}} = 0{,}998$ (rentang model $0{,}997\text{--}0{,}999$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $a_* = 0{,}998$, efisiensi radiasi akresi $\eta_{\mathrm{acc}}$ mencapai $32{,}10\%$ (turun dari batas teoritis $42{,}26\%$) dan ISCO bergeser ke $1{,}237\,r_g$ (tetap di luar horizon $1{,}063\,r_g$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selisih kecil $\Delta a_* = 0{,}002$ dari $1{,}000$ menimbulkan dampak besar pada geometri: gravitasi permukaan $\kappa$ naik dari $0$ ke $0{,}0297/r_g$ dan efisiensi radiasi turun lebih dari $10$ poin persentase ($42{,}26\% \to 32{,}10\%$). Latihan: Bandingkan nilai $r_+$, $r_{\mathrm{ISCO}}$, dan $\eta_{\mathrm{acc}}$ pada $a_* = 0{,}998$ versus $a_* = 1{,}000$.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh radiasi korona panas non-termal dan penyerapan ulang foton terbelok (<em>returning radiation</em>) dapat menggeser angka kesetimbangan sedikit di bawah $0{,}998$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan asimetri bayangan (Bab 7C) dan efisiensi radiasi (Bab 6D) menjadi batas alamiah fisika lubang hitam.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $a_* = 0{,}998$ adalah hukum fundamental relativitas umum seperti kecepatan cahaya; angka ini adalah batas astrofisika model piringan tipis Novikov–Thorne.</p>
  <p><strong>Sumber:</strong> Thorne (1974), ApJ 191, 507–519, doi:10.1086/152991; Page & Thorne (1974), ApJ 191, 499–506.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi magnetohidrodinamika (MHD) dan torsi piringan MAD</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana medan magnet yang menjembatani piringan akresi dan horizon (<em>plunging region</em> serta jet BZ) menurunkan batas spin maksimum jauh di bawah $0{,}998$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme torsi magnetik pada rezim <em>plunge</em> dan ekstraksi spin oleh jet BZ.</p>
  <h4>Poin bahasan</h4><p>Torsi elektromagnetik oleh garis medan yang mengikat horizon dan piringan; temuan simulasi GRMHD (Gammie et al. 2004; McKinney et al. 2012) bahwa kesetimbangan spin pada piringan tebal termagnetisasi berada pada rentang $a_* \approx 0{,}90\text{--}0{,}95$ (bahkan bisa lebih rendah pada rezim MAD).</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan torsi total: $\tau_{\mathrm{total}} = \tau_{\mathrm{gas}} + \tau_{\mathrm{rad}} + \tau_{\mathrm{mag}} + \tau_{\mathrm{BZ}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan model: (1) akresi hidrodinamik murni memberi $a_* = 1{,}000$; (2) tambah foton memberi $0{,}998$; (3) tambah magnetosfer jet BZ/MAD memangkas batas ke $\sim 0{,}90\text{--}0{,}95$ bergantung tebal piringan $H/R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika daya jet BZ memanen energi rotasi sebesar $P_{\mathrm{BZ}} \sim \dot{M}c^2$, laju perlambatan spin $\tau_{\mathrm{BZ}} = -P_{\mathrm{BZ}}/\Omega_F$ sanggup menghentikan percepatan gas jauh sebelum $a_*$ menyentuh $0{,}998$. Latihan: Tunjukkan bahwa pada $a_* = 0{,}900$, nilai $\eta_P = 15{,}27\%$ telah lebih dari separuh cadangan maksimum $29{,}29\%$.</p>
  <h4>Batas Cakupan</h4><p>Hasil simulasi bergantung pada topologi medan magnet awal (poloidal satu arah versus banyak loop).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D (MAD) ke batas pengamatan spin sistem biner sinar-X (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh klaim pengukuran spin $a_* \gt 0{,}98$ membantah simulasi MHD; ketidakpastian pemodelan piringan tebal sering kali masih cukup lebar.</p>
  <p><strong>Sumber:</strong> Gammie, Shapiro & McKinney (2004), ApJ 602, 312–319; McKinney, Tchekhovskoy & Blandford (2012), MNRAS 423, 3083.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi spin akibat penggabungan biner lubang hitam</h3></summary>
  <p><strong>Catatan:</strong> Mengulas nilai tipikal spin sisa penggabungan biner lubang hitam bermassa sebanding dari simulasi relativitas numerik dan data LIGO/Virgo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan mengapa penggabungan dua lubang hitam tanpa spin menghasilkan sisa berputar cepat $a_* \approx 0{,}67\text{--}0{,}69$.</p>
  <h4>Poin bahasan</h4><p>Konversi momentum sudut orbital biner sesaat sebelum penggabungan menjadi momentum sudut spin sisa; contoh nyata GW150914 ($a_* = 0{,}67$); batas atas spin sisa dari dua lubang hitam bermassa sama dengan spin paralel penuh ($a_* \approx 0{,}95$).</p>
  <h4>Definisi &amp; notasi</h4><p>Energi dan momentum sudut sisa: $M_f = M_1 + M_2 - E_{\mathrm{GW}}/c^2$, $J_f = L_{\mathrm{orb}} + S_1 + S_2 - J_{\mathrm{GW}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penggabungan biner tanpa spin bermassa sama ($q = 1$), sekitar $3\text{--}5\%$ massa total terpancar sebagai gelombang gravitasi, dan sisa membentuk lubang hitam Kerr dengan $a_* \approx 0{,}686$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada peristiwa GW150914 ($36\,M_\odot + 29\,M_\odot \to 62\,M_\odot$), sekitar $3\,M_\odot c^2$ terpancar sebagai gelombang gravitasi dan spin akhir mencapai $a_* = 0{,}67$ ($r_+ = 159{,}52\,\mathrm{km}$). Latihan: Bandingkan $M_{\mathrm{irr}}/M$ sisa GW150914 ($0{,}9334$) dengan $M_{\mathrm{irr}}/M$ lubang hitam ekstrem ($0{,}7071$).</p>
  <h4>Batas Cakupan</h4><p>Detail analisis gelombang detektor interferometer LIGO tetap berada di Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan solusi Kerr ke observasi <em>ringdown</em> gelombang gravitasi (Bab 17D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggabungan dua lubang hitam tak berputar menghasilkan lubang hitam Schwarzschild tak berputar.</p>
  <p><strong>Sumber:</strong> Abbott et al. (2016), Phys. Rev. Lett. 116, 061102; Rezzolla et al. (2008), ApJ 674, L29–L32.</p>
  </details>
  <details>
  <summary><h3>E. Apakah lubang hitam dapat diputar melampaui ekstremitas (overspinning)?</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis eksperimen pikiran menjatuhkan partikel atau gelombang ke lubang hitam mendekati ekstrem ($a_* \approx 1$) untuk menguji <em>Weak Cosmic Censorship</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum argumen Hubeny (1999) dan penyelesaian Sorce–Wald (2017) bahwa koreksi orde kedua mencegah <em>overspinning</em>.</p>
  <h4>Poin bahasan</h4><p>Percobaan pikiran Wald (1974) pada Kerr ekstrem ($a_*=1$) gagal melampaui batas; percobaan Hubeny (1999) dan Jacobson–Sotiriou (2009) pada Kerr nyaris ekstrem ($a_* = 1 - \epsilon$) tampak memungkinkan pelampauan orde pertama; koreksi orde kedua (<em>self-force</em> dan radiasi gravitasi) Sorce–Wald (2017) memulihkan perlindungan horizon.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat <em>overspinning</em>: $(M + \delta E)^2 \lt J + \delta J$ (atau $M + \delta E \lt \sqrt{J + \delta J}$), yang pada orde linear terhadap $\delta E$ menjadi $\delta J \gt (M^2 - J) + 2M\delta E$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam eksperimen Sorce–Wald (2017), selama materi penjatuh memenuhi <em>Null Energy Condition</em> ($T_{\mu\nu}k^\mu k^\nu \ge 0$), inklusi suku koreksi gravitasi orde kedua secara umum menjamin $(M + \delta M)^2 \ge (J + \delta J)^2 / M^2_{\mathrm{skala}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Partikel bermomentum sudut cukup besar untuk memicu <em>overspinning</em> justru mengalami tolakan sentrifugal gravitomagnetik sehingga terpental sebelum mencapai horizon. Latihan: Tunjukkan bahwa untuk $a_* = 1$, syarat $\delta E \ge \Omega_H \delta J = \delta J/(2M)$ secara langsung melarang $J + \delta J \gt (M + \delta E)^2$ pada orde pertama.</p>
  <h4>Batas Cakupan</h4><p>Keterbatasan pembuktian apabila melibatkan medan kuantum yang melanggar kondisi energi null dicatat untuk Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas fisik <em>overspinning</em> ke hipotesis <em>Cosmic Censorship</em> pada Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari hitungan orde linear bahwa menembakkan peluru cepat dapat membuka horizon lubang hitam menjadi singularitas telanjang.</p>
  <p><strong>Sumber:</strong> Wald (1974), Ann. Phys. 82, 548–556; Sorce & Wald (2017), Phys. Rev. D 96, 104014.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teorema No-Hair dan Ekstensi Kerr–Newman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah teorema keunikan klasik (<em>no-hair theorem</em>) karya Israel, Carter, Hawking, dan Robinson yang membuktikan bahwa lubang hitam stasioner vakum sepenuhnya ditentukan oleh massa $M$ dan spin $J$, serta memperluasnya ke kasus bermuatan listrik Kerr–Newman.</p>
  <details>
  <summary><h3>A. Pernyataan formal teorema keunikan Israel–Carter–Robinson</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rangkaian pembuktian matematis bahwa setiap lubang hitam asimptotik datar, stasioner, dan vakum wajib berbentuk metrik Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan seluruh asumsi matematis yang diperlukan agar teorema <em>no-hair</em> berlaku sah.</p>
  <h4>Poin bahasan</h4><p>Tahapan sejarah pembuktian: Israel (1967, statis vakum $\to$ Schwarzschild), Carter (1971, aksisimetrik vakum dengan dua keluarga solusi), Hawking (1972, stasioner $\to$ aksisimetrik dan topologi horizon bola $S^2$), Robinson (1975, keunikan penuh keluarga Kerr); penguatan keteraturan analitik oleh Chruściel–Lopes Costa–Heusler (2012).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar asumsi inti: (1) solusi vakum $R_{\mu\nu} = 0$; (2) ruang-waktu asimptotik datar 4-dimensi; (3) stasioner dan analitik riil; (4) memiliki horizon peristiwa terhubung dan reguler tanpa kurva bak-waktu tertutup di luar horizon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi implikasi: selama empat asumsi terpenuhi, seluruh momen multipol massa $M_\ell$ dan arus $S_\ell$ terkunci tunggal oleh relasi Geroch–Hansen $M_\ell + i S_\ell = M(ia)^\ell$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Relasi Geroch–Hansen memprediksi momen kuadrupol massa $M_2 = -Ma^2 = -J^2/M$ dan oktupol arus $S_3 = -Ma^3$ secara mutlak tanpa parameter bebas ketiga. Latihan: Hitung nilai tak berdimensi $M_2/M^3$ dan $S_3/M^4$ untuk $a_* = 0{,}800$ dan periksa apakah berbeda dari bintang neutron.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyajikan pembuktian identitas divergensi Robinson atau teori harmonik <em>Ernst potential</em> baris demi baris.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat multipol unik ini ke metode uji <em>no-hair</em> astrofisika pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema <em>no-hair</em> menyatakan lubang hitam tidak dapat menyimpan informasi medan magnet luar; medan magnet yang ditahan plasma piringan di luar horizon tetap diizinkan karena tidak melanggar kondisi vakum murni.</p>
  <p><strong>Sumber:</strong> Carter (1971), Phys. Rev. Lett. 26, 331–332; Robinson (1975), Phys. Rev. Lett. 34, 905–906; Chruściel et al. (2012), Living Rev. Relativ. 15, 7.</p>
  </details>
  <details>
  <summary><h3>B. Tiga parameter klasik: massa, spin, dan muatan (Kerr–Newman)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas keluarga solusi vakum Kerr menuju solusi elektrovakum Einstein–Maxwell yang membawa muatan listrik total $Q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan modifikasi fungsi $\Delta_{\mathrm{KN}}(r)$ pada metrik Kerr–Newman dan menguji batas-batasnya.</p>
  <h4>Poin bahasan</h4><p>Algoritma kompleks Newman–Janis (1965) yang menurunkan Kerr dari Schwarzschild dan Kerr–Newman dari Reissner–Nordström; perubahan $\Delta = r^2 - 2Mr + a^2 + Q^2$; tiga parameter global: $(M, J, Q)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik Kerr–Newman (unit $G=c=4\pi\epsilon_0=1$): identik dengan Boyer–Lindquist kecuali $\Delta_{\mathrm{KN}} = r^2 - 2Mr + a^2 + Q^2$; potensial vektor $A_\mu\,dx^\mu = -\frac{Qr}{\Sigma}(dt - a\sin^2\theta\,d\phi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jari-jari horizon: $r_\pm = M \pm \sqrt{M^2 - a^2 - Q^2}$. Kondisi keberadaan horizon: $a^2 + Q^2 \le M^2$. Uji batas: $Q=0 \to$ Kerr; $a=0 \to$ Reissner–Nordström; $a=Q=0 \to$ Schwarzschild.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk muatan maksimum $Q = 0{,}6M$ dan spin $a = 0{,}8M$, lubang hitam Kerr–Newman bersifat ekstrem ($r_+ = r_- = M$). Latihan: Hitung $r_+$ dan $r_-$ untuk $a = 0{,}5M$ dan $Q = 0{,}5M$ dalam satuan $r_g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan interaksi medan magnetik dipole intrinsik yang jauh lebih kompleks untuk bintang neutron pulsar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas $(M, J, Q)$ ke hukum pertama termodinamika penuh Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka muatan listrik $Q$ pada lubang hitam astrofisika nyata bernilai besar ($Q \sim M$); netralisasi plasma di sekitar lubang hitam memaksa $Q/M \ll 10^{-18}$.</p>
  <p><strong>Sumber:</strong> Newman et al. (1965), J. Math. Phys. 6, 918–919; Chruściel, Lopes Costa & Heusler (2012), Living Rev. Relativ. 15, 7.</p>
  </details>
  <details>
  <summary><h3>C. Rasio giromagnetik g = 2 pada lubang hitam Kerr–Newman</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti sifat teoretis menakjubkan bahwa momen dipol magnetik solusi Kerr–Newman memiliki rasio giromagnetik tepat $g = 2$, sama dengan elektron Dirac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan momen dipol magnetik $\mu_B^{\mathrm{KN}} = Qa$ dari perilaku asimptotik $A_\phi$ pada $r \to \infty$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $A_\phi = \frac{Qar\sin^2\theta}{r^2 + a^2\cos^2\theta} \approx \frac{Qa\sin^2\theta}{r}$; identifikasi momen dipol magnetik $\mu_{\mathrm{mag}} = Qa = \frac{Q}{M}J$; perbandingan $g = 2$ (elektron Dirac dan Kerr–Newman) terhadap $g = 1$ (benda bermuatan klasik homogen).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan giromagnetik: $\mu_{\mathrm{mag}} = g \frac{Q}{2M} J$. Membandingkan dengan $\mu_{\mathrm{mag}} = Qa = \frac{Q}{M}J$ menghasilkan tepat $g = 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) ekspansikan potensial vektor $A_\phi$ hingga orde $r^{-1}$; (2) cocokkan dengan bentuk standar dipol magnetik $\frac{\mu_{\mathrm{mag}}\sin^2\theta}{r}$; (3) bandingkan $\mu_{\mathrm{mag}}/J$ terhadap $Q/(2M)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fakta bahwa lubang hitam klasik Kerr–Newman memiliki $g = 2$ sempat memicu spekulasi fisika teoretis tentang hubungan struktural antara partikel dasar bermuatan dan lubang hitam. Latihan: Tunjukkan bahwa untuk bola bermuatan berputar dengan distribusi massa dan muatan identik, faktor $g$ bernilai tepat $1$.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan bahwa kemiripan $g = 2$ tidak berarti elektron benar-benar sebuah lubang hitam (rasio muatan-massa elektron $Q/M \sim 10^{21} \gg 1$ melampaui batas Kerr–Newman).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat aljabar elektromagnetik Kerr–Newman (Bab 12B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesamaan faktor $g = 2$ membuktikan elektron adalah singularitas telanjang Kerr–Newman.</p>
  <p><strong>Sumber:</strong> Carter (1968), Phys. Rev. 174, 1559–1571; Newman (2002), Phys. Rev. D 65, 104005.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa lubang hitam astrofisika secara efektif netral (Q ≈ 0)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme fisik pelucutan muatan listrik sangat cepat oleh plasma antarbintang dan produksi pasangan Schwinger.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan gaya Coulomb terhadap gaya gravitasi pada satu elektron di dekat lubang hitam bermuatan.</p>
  <h4>Poin bahasan</h4><p>Rasio gaya listrik terhadap gravitasi bagi elektron: $\frac{e}{\sqrt{4\pi\epsilon_0 G}\,m_e} \approx 2{,}04\times 10^{21}$; penarikan selektif muatan berlawanan dari plasma sekitar; batas efek Wald untuk muatan induksi magnetosfer $Q_{\mathrm{Wald}} = 2B_0 J$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas muatan maksimum dalam medan magnet luar $B_0$: $Q_{\mathrm{Wald}}/M \sim 10^{-18}$ untuk parameter khas lubang hitam supermasif $M \sim 10^9\,M_\odot, B_0 \sim 10^4\,\mathrm{G}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi: hitung gaya bersih $F = qE - GMm/r^2$. Bahkan muatan relatif $Q/M \sim 10^{-21}$ sudah menghasilkan gaya elektrostatik setara gaya gravitasi pada elektron.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena rasio $Q/M \ll 10^{-18}$, koreksi $Q^2$ pada $\Delta_{\mathrm{KN}}$ bernilai $\lt 10^{-36}$, sehingga metrik Kerr vakum ($Q=0$) menjadi pendekatan yang sangat akurat bagi seluruh lubang hitam astrofisika. Latihan: Hitung besar muatan $Q$ (dalam Coulomb) untuk lubang hitam $10\,M_\odot$ agar gaya elektrostatik pada satu elektron tepat sama dengan gaya gravitasi yang dialaminya, lalu bandingkan dengan batas muatan ekstrem Kerr–Newman ($Q_{\max} = \sqrt{4\pi\epsilon_0 G}\,M$).</p>
  <h4>Batas Cakupan</h4><p>Pengecualian hipotetis lubang hitam bermuatan magnetik (<em>magnetic monopole</em>) atau muatan gelap tersembunyi hanya disinggung sebagai catatan teori alternatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembenaran fisis mengapa seluruh bab astrofisika (Bab 6, 7, 10, 11, 17) memakai $Q = 0$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keberadaan muatan induksi Wald $Q_{\mathrm{Wald}} = 2B_0 J$ mengubah jari-jari horizon $r_+$ secara terukur.</p>
  <p><strong>Sumber:</strong> Wald (1974), Phys. Rev. D 10, 1680–1685; Gibbons (1975), Commun. Math. Phys. 44, 245–264.</p>
  </details>
  <details>
  <summary><h3>E. Pengecualian teorema no-hair: dimensi tinggi, medan Yang–Mills, dan rambut lunak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas sah teorema keunikan dengan menampilkan sistem teoretis yang secara resmi memiliki <em>hair</em> non-trivial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pelanggaran klasik (mis. lubang hitam berwarna Yang–Mills, dimensi $D \ge 5$ <em>black ring</em>) dari rambut lunak (<em>soft hair</em>) kuantum.</p>
  <h4>Poin bahasan</h4><p>Lubang hitam berambut <em>scalar</em> (awan boson superradiant Bab 9C); solusi <em>black ring</em> ber-topologi $S^1\times S^2$ pada dimensi $D = 5$ (Emparan–Reall 2002); medan non-Abelian Einstein–Yang–Mills (Bartnik–McKinnon); muatan asimptotik BMS / <em>soft hair</em> (Hawking–Perry–Strominger 2016).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelanggaran asumsi teorema: menambah dimensi ($D \gt 4$), melonggarkan kondisi vakum ($T_{\mu\nu} \neq 0$), mengubah topologi asimptotik (mis. anti-de Sitter), atau mengizinkan ketergantungan waktu periodik ($\Phi \propto e^{-i\omega t}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis status: tidak ada satu pun pengecualian klasik stabil yang ditemukan mengganggu status Kerr pada ruang-waktu vakum 4-dimensi asimptotik datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Solusi lubang hitam berputar 5-dimensi dapat memiliki massa dan spin yang sama namun berbentuk cincin ($S^1\times S^2$) alih-alih bola ($S^3$), secara eksplisit membuktikan teorema keunikan bergantung tajam pada $D = 4$. Latihan: Cocokkan tiap contoh pengecualian dengan asumsi teorema Bab 12A yang dilanggar.</p>
  <h4>Batas Cakupan</h4><p>Diskusi <em>soft hair</em> dalam konteks resolusi paradoks informasi Hawking dirujuk ke literatur gravitasi kuantum.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar kritis menuju pembahasan teori modifikasi gravitasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penemuan awan aksion atau <em>black ring</em> berarti teorema Robinson salah secara matematis; kasus tersebut berada di luar hipotesis awal teorema.</p>
  <p><strong>Sumber:</strong> Emparan & Reall (2002), Phys. Rev. Lett. 88, 101101; Hawking, Perry & Strominger (2016), Phys. Rev. Lett. 116, 231301.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Teorema Singularitas Penrose–Hawking dan Permukaan Terperangkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah definisi formal singularitas sebagai ketidaklengkapan geodesik, konsep permukaan terperangkap (<em>trapped surface</em>), persamaan Raychaudhuri, serta bagaimana teorema Penrose (1965) membuktikan keruntuhan asimetris berotasi tetap berakhir pada ketidaklengkapan geodesik.</p>
  <details>
  <summary><h3>A. Ketidaklengkapan geodesik sebagai definisi singularitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa definisi naif 'kelengkungan tak hingga' tidak cukup dan digantikan oleh kriteria ketidaklengkapan geodesik bak-waktu atau null.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan singularitas koordinat, singularitas kelengkungan skalar, dan ketidaklengkapan geodesik pada ruang-waktu Lorentzian.</p>
  <h4>Poin bahasan</h4><p>Alasan fisis: partikel jatuh bebas yang sejarahnya berakhir pada parameter afine hingga ($\lambda_{\max} \lt \infty$); pembedaan <em>b-incompleteness</em>, <em>g-incompleteness</em> (bak-waktu dan null), dan singularitas <em>quasi-regular</em> (seperti kerucut).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang-waktu $(M, g)$ disebut singular secara geodesik bila terdapat minimal satu geodesik bak-waktu atau null yang tak dapat diperpanjang melampaui nilai parameter afine hingga $\lambda_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria diagnostik: (1) pastikan titik batas bukan sekadar artefak pemotongan buatan (periksa ekstensi maksimal); (2) uji apakah berkas geodesik tetap berhenti pada $\lambda$ hingga; (3) periksa perilaku invarian Kretschmann sebagai indikator tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Singularitas horizon $r = r_+$ pada koordinat Boyer–Lindquist tidak memenuhi definisi ini karena koordinat Eddington–Finkelstein memperpanjang geodesik dengan mulus melewati $r_+$. Latihan: Jelaskan mengapa membuang satu titik $p$ dari ruang Minkowski datar menghasilkan ruang-waktu tak lengkap geodesik yang tidak fisis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan konstruksi batas abstrak <em>Schmidt b-boundary</em> secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis invarian Kretschmann Bab 2B ke teorema singularitas Penrose Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh singularitas dalam relativitas umum wajib berupa ledakan densitas energi atau skalar Ricci tak hingga.</p>
  <p><strong>Sumber:</strong> Hawking & Ellis (1973), The Large Scale Structure of Space-Time, Bab 8; Senovilla & Garfinkle (2015), Class. Quantum Grav. 32, 124008.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Raychaudhuri dan kondisi energi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan evolusi pemekaran (<em>expansion</em>) $\theta$ bagi kongruensi geodesik null dan merumuskan peran fokus gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kondisi <em>null convergence</em> ($R_{\mu\nu}k^\mu k^\nu \ge 0$) dan membuktikan bahwa gravitasi bersifat menarik bagi cahaya.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi turunan kovarian vektor null $B_{\mu\nu} = \nabla_\nu k_\mu$ menjadi ekspansi $\theta$, geser (<em>shear</em>) $\sigma_{\mu\nu}$, dan putaran (<em>twist</em>) $\omega_{\mu\nu}$; suku negatif $-\frac{1}{2}\theta^2 - \sigma_{\mu\nu}\sigma^{\mu\nu} - R_{\mu\nu}k^\mu k^\nu$; hubungan dengan <em>Null Energy Condition</em> (NEC).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Raychaudhuri null: $\frac{d\theta}{d\lambda} = -\frac{1}{2}\theta^2 - \sigma_{\mu\nu}\sigma^{\mu\nu} + \omega_{\mu\nu}\omega^{\mu\nu} - R_{\mu\nu}k^\mu k^\nu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kongruensi ortogonal permukaan ($\omega_{\mu\nu} = 0$) dengan NEC ($T_{\mu\nu}k^\mu k^\nu \ge 0 \iff R_{\mu\nu}k^\mu k^\nu \ge 0$), diperoleh $\frac{d\theta}{d\lambda} \le -\frac{1}{2}\theta^2$. Integrasi menghasilkan divergensi fokus (<em>caustic</em>) $\theta \to -\infty$ pada $\lambda \le 2/|\theta_0|$ bila $\theta_0 \lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seberkas cahaya konvergen memiliki $\theta_0 = -0{,}2\,\mathrm{m}^{-1}$, maka tanpa rotasi berkas cahaya itu pasti memfokus ke titik kaustik sebelum parameter afine $\lambda = 10\,\mathrm{m}$. Latihan: Buktikan dengan persamaan Einstein bahwa untuk kongruensi null ($k_\mu k^\mu = 0$), suku konstanta kosmologis $\Lambda g_{\mu\nu} k^\mu k^\nu$ lenyap sehingga NEC tidak terganggu oleh $\Lambda$.</p>
  <h4>Batas Cakupan</h4><p>Versi bak-waktu ($-\frac{1}{3}\theta^2$) yang memerlukan <em>Strong Energy Condition</em> untuk teorema kosmologi Hawking disinggung sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin pembuktian utama bagi teorema Penrose 1965 (Bab 13D).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kemunculan titik kaustik $\theta \to -\infty$ otomatis merupakan singularitas ruang-waktu; kaustik hanyalah persilangan lintasan cahaya kecuali dikombinasikan dengan topologi permukaan terperangkap.</p>
  <p><strong>Sumber:</strong> Raychaudhuri (1955), Phys. Rev. 98, 1123; Senovilla & Garfinkle (2015), arXiv:1410.5226.</p>
  </details>
  <details>
  <summary><h3>C. Permukaan terperangkap (trapped surface) menurut Penrose</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan inovasi konseptual terbesar Roger Penrose (1965): permukaan 2-dimensi tertutup kompak tempat baik berkas cahaya keluar maupun masuk sama-sama menyusut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tanda ekspansi null $\theta_+$ (keluar) dan $\theta_-$ (masuk) pada bola berjari-jari tetap di dalam horizon.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ruang datar ($\theta_+ \gt 0, \theta_- \lt 0$), horizon peristiwa ($\theta_+ = 0, \theta_- \lt 0$, <em>marginally outer trapped</em>), dan bagian dalam horizon ($\theta_+ \lt 0, \theta_- \lt 0$, <em>closed trapped surface</em>); kestabilan topologi permukaan terperangkap terhadap gangguan asimetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan 2-dimensi tertutup kompak $\mathcal{T}$ disebut <em>trapped</em> jika di setiap titiknya $\theta_+ \lt 0$ dan $\theta_- \lt 0$ secara serentak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji pada Kerr ($r_- \lt r \lt r_+$): hitung turunan luas $A = 4\pi(r^2 + a^2)$ sepanjang dua vektor null masa depan yang menghadap keluar ($l^\mu$) dan masuk ($n^\mu$). Karena $\Delta \lt 0$, keduanya memiliki komponen $dr/d\lambda \lt 0$ sehingga $\theta_+ \lt 0$ dan $\theta_- \lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lubang hitam Kerr dengan $a_* = 0{,}8$, bola koordinat $r = 1{,}0\,r_g$ berada di antara $r_- = 0{,}4\,r_g$ dan $r_+ = 1{,}6\,r_g$; seluruh foton yang dipancarkan dari permukaan itu, meski 'mengarah keluar', memiliki luas penampang gelombang yang terus mengecil. Latihan: Tentukan selang radius $r$ keberadaan permukaan terperangkap untuk $a_* = 0{,}900$.</p>
  <h4>Batas Cakupan</h4><p>Konsep kuasi-lokal <em>apparent horizon</em> dan <em>dynamical horizon</em> untuk simulasi relativitas numerik hanya diperkenalkan singkat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda $g^{rr} \lt 0$ (Bab 3B) ke teorema singularitas Penrose (Bab 13D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap permukaan terperangkap hanya bisa berbentuk bola simetris sempurna; kekuatan utama konsep ini adalah sifatnya yang bertahan di bawah gangguan bentuk asimetris.</p>
  <p><strong>Sumber:</strong> Penrose (1965), Phys. Rev. Lett. 14, 57–59, doi:10.1103/PhysRevLett.14.57.</p>
  </details>
  <details>
  <summary><h3>D. Teorema singularitas Penrose (1965) dan buktinya secara garis besar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan logika pembuktian <em>reductio ad absurdum</em> Roger Penrose yang mengantar pada Penghargaan Nobel Fisika 2020.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkai lima premis teorema Penrose dan menjelaskan di mana letak kontradiksi kompak versus non-kompak.</p>
  <h4>Poin bahasan</h4><p>Premis teorema: (1) kondisi energi null $R_{\mu\nu}k^\mu k^\nu \ge 0$; (2) keberadaan hipersupermukaan Cauchy non-kompak $\Sigma$; (3) keberadaan permukaan terperangkap tertutup $\mathcal{T}$. Alur bukti: jika seluruh geodesik null lengkap, batas masa depan $\partial J^+(\mathcal{T})$ harus kompak (akibat fokus Raychaudhuri $\lambda \le 2/|\theta_0|$), tetapi pemetaan ke permukaan Cauchy non-kompak $\Sigma$ memaksanya non-kompak — kontradiksi!</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan masa depan kronologis $J^+(\mathcal{T})$ dan batas achronal $\partial J^+(\mathcal{T})$ yang dibangkitkan oleh geodesik null bebas titik konjugat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah alur bukti: (1) andaikan seluruh geodesik null lengkap; (2) $\theta_\pm \lt 0$ memicu titik fokus pada $\lambda \le 2/|\theta_0|$ sehingga pembangkit meninggalkan $\partial J^+(\mathcal{T})$; (3) hal itu memaksa $\partial J^+(\mathcal{T})$ kompak; (4) proyeksi sepanjang aliran bak-waktu ke $\Sigma$ bersifat homeomorfik dan tidak dapat memetakan himpunan kompak ke batas dari ruang non-kompak tanpa batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena rotasi tidak melenyapkan permukaan terperangkap pada keruntuhan bintang masif yang cukup padat, teorema Penrose membuktikan ketidaklengkapan geodesik tetap tak terhindarkan bahkan tanpa simetri bola ideal. Latihan: Identifikasi premis mana yang gagal pada lubang hitam Kerr vakum jika kita memperhitungkan sifat horizon Cauchy $r_-$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan lemma topologi diferensial penuh tentang struktur <em>global hyperbolicity</em> (dirujuk ke Wald Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ini ke sifat fisik singularitas cincin Kerr pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan teorema Penrose membuktikan keberadaan singularitas kelengkungan titik di pusat; teorema ini hanya membuktikan ketidaklengkapan geodesik null masa depan.</p>
  <p><strong>Sumber:</strong> Penrose (1965), PRL 14, 57–59; Senovilla & Garfinkle (2015), Class. Quantum Grav. 32, 124008, arXiv:1410.5226.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan Hawking–Penrose (1970) dan batas energi kuantum</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teorema Penrose (1965) dengan versi umum Hawking–Penrose (1970) serta menunjukkan celah pelanggaran oleh efek kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi energi mana yang dapat dilanggar oleh fluktuasi vakum kuantum dan efek gravitasi kuantum.</p>
  <h4>Poin bahasan</h4><p>Teorema Hawking–Penrose (1970) menggantikan asumsi hipersupermukaan Cauchy dengan ketiadaan kurva bak-waktu tertutup (<em>chronology condition</em>) dan <em>generic condition</em>; pelanggaran NEC oleh energi Casimir, radiasi Hawking, dan medan skalar <em>inflation</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi energi kuat (SEC): $(T_{\mu\nu} - \frac{1}{2}T g_{\mu\nu})u^\mu u^\nu \ge 0$; kondisi energi null (NEC): $T_{\mu\nu}k^\mu k^\nu \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta batas berlaku: teorema klasik sah selama gravitasi terdeskripsikan oleh persamaan Einstein klasik dan materi memenuhi kondisi energi positif. Pada skala Planck ($\ell_P \approx 1{,}62\times 10^{-35}\,\mathrm{m}$), koreksi gravitasi kuantum diperkirakan menggantikan singularitas klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pembentukan lubang hitam tanpa singularitas (<em>regular black holes</em>, seperti metrik Bardeen atau Hayward) menghindari teorema Penrose dengan melanggar NEC atau mengganti bagian dalam dengan inti de Sitter. Latihan: Mengapa eksistensi CTC pada ruang-waktu Kerr ($r \lt 0$) berinteraksi dengan syarat <em>chronology condition</em> Hawking–Penrose?</p>
  <h4>Batas Cakupan</h4><p>Rincian teori <em>loop quantum gravity</em> atau teori dawai untuk resolusi singularitas berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan reflektif menuju singularitas cincin Kerr dan CTC pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema singularitas membuktikan alam semesta secara harfiah memiliki titik berdensitas tak hingga; ia justru menandai batas akhir wilayah berlakunya relativitas umum klasik.</p>
  <p><strong>Sumber:</strong> Hawking & Penrose (1970), Proc. R. Soc. Lond. A 314, 529–548; Bardeen (1968), GR5 Proceedings.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Singularitas Cincin, Kurva Bak-Waktu Tertutup, dan Cosmic Censorship</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas struktur bagian dalam terdalam solusi Kerr ($r \le 0$): geometri singularitas cincin ekuator, kelengkungan reguler di cakram $r=0$, wilayah kurva bak-waktu tertutup (CTC) <em>Carter time machine</em>, serta hipotesis <em>Weak</em> dan <em>Strong Cosmic Censorship</em>.</p>
  <details>
  <summary><h3>A. Geometri singularitas cincin (r = 0, theta = pi/2)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bentuk topologi singularitas sejati solusi Kerr menggunakan koordinat sferoidal oblat dan Cartesian Kerr–Schild.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa $\Sigma = 0$ berupa cincin berjari-jari $a$ di bidang ekuator, bukan sebuah titik.</p>
  <h4>Poin bahasan</h4><p>Transformasi Cartesian $x^2 + y^2 = (r^2 + a^2)\sin^2\theta$, $z = r\cos\theta$; pada $r = 0$, koordinat menutupi cakram datar $x^2 + y^2 \le a^2, z = 0$; tepi luar cakram ($\theta = \pi/2$) adalah singularitas cincin $x^2 + y^2 = a^2, z = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lokasi singularitas sejati: $\Sigma = r^2 + a^2\cos^2\theta = 0 \iff (r = 0,\,\theta = \pi/2)$; invarian Kretschmann $K \to \pm\infty$ bergantung pada arah pendekatan sudut $\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mendekati cincin dari luar ($r \to 0^+$): di bidang ekuator ($\theta = \pi/2$), $K = +48M^2/r^6 \to +\infty$; sepanjang garis miring ($r = a\cos\theta$), tanda $K$ dapat berbalik menjadi negatif (sifat gravitasi tolak efektif!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Geodesik yang melintas tegak lurus melewati bagian dalam cakram ($\theta \neq \pi/2$) tidak membentur singularitas kelengkungan karena $K = -48M^2/a^6$ bernilai hingga di kutub ($r=0, \theta=0$). Latihan: Hitung radius cincin singularitas dalam km untuk lubang hitam $10\,M_\odot$ dengan $a_* = 0{,}900$ ($r_g = 14{,}77\,\mathrm{km}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas stabilitas fisis melintasi cakram $r=0$ saat ada materi/gangguan astrofisika nyata.</p>
  <h4>Keterkaitan</h4><p>Menautkan invarian Kretschmann Bab 2B ke ekstensi analitik wilayah $r \lt 0$ (Bab 14B dan Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh partikel yang menembus horizon peristiwa Kerr pasti hancur di sebuah titik pusat seperti di lubang hitam Schwarzschild.</p>
  <p><strong>Sumber:</strong> Boyer & Lindquist (1967), J. Math. Phys. 8, 265–281; Carroll (2004), Spacetime and Geometry, Bab 6.6.</p>
  </details>
  <details>
  <summary><h3>B. Wilayah r < 0 dan mesin waktu Carter (Closed Timelike Curves)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perpanjangan analitik ke $r \lt 0$ mengubah tanda komponen $g_{\phi\phi}$ dan melahirkan kurva bak-waktu tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan syarat $g_{\phi\phi} \lt 0$ di dekat cincin singularitas untuk $r \lt 0$ serta menafsirkan efeknya pada kausalitas.</p>
  <h4>Poin bahasan</h4><p>Analisis komponen $g_{\phi\phi} = \left(r^2 + a^2 + \frac{2Ma^2 r\sin^2\theta}{\Sigma}\right)\sin^2\theta$ saat $r \lt 0$ sangat kecil dan $\theta \approx \pi/2$; lingkaran tertutup $t, r, \theta = \text{konst}$ menjadi bak-waktu ($ds^2 \lt 0$); perluasan Carter (1968) bahwa CTC dapat menghubungkan dua titik sembarang di wilayah $r \lt r_-$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat wilayah CTC lokal: $g_{\phi\phi} \lt 0 \iff (r^2 + a^2)\Sigma + 2Ma^2 r\sin^2\theta \lt 0$ (hanya terpenuhi bila $r \lt 0$ dan $M \gt 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan di ekuator ($\theta = \pi/2, \Sigma = r^2$): $g_{\phi\phi} \lt 0 \iff r^3 + a^2 r + 2Ma^2 \lt 0$. Untuk $r$ negatif kecil ($|r| \ll a$), evaluasi fungsi ekuator $r^2 + a^2 + 2Ma^2/r$: karena $r \lt 0$, suku $2Ma^2/r$ bernilai negatif sangat besar sehingga mendominasi dan memaksa $g_{\phi\phi} \lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di ekuator untuk $a = 0{,}8M$, saat $r = -0{,}1M$, $r^2 + a^2 + 2Ma^2/r = 0{,}01 + 0{,}64 - 12{,}8 = -12{,}15\,M^2 \lt 0$ (lingkaran $\phi$ adalah mesin waktu tertutup!). Latihan: Cari batas akar negatif $r_{\mathrm{CTC}}$ di ekuator untuk $a_* = 0{,}500$.</p>
  <h4>Batas Cakupan</h4><p>Menekankan bahwa keberadaan CTC di $r \lt 0$ merupakan sifat solusi vakum ideal yang sangat diragukan keawetannya akibat ketidakstabilan horizon Cauchy.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan CTC ke <em>chronology protection conjecture</em> Hawking dan <em>Strong Cosmic Censorship</em> (Bab 14C).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan lubang hitam Kerr di galaksi nyata dapat dipakai sebagai mesin waktu praktis; wilayah CTC tersembunyi di balik horizon Cauchy yang secara fisis tidak stabil.</p>
  <p><strong>Sumber:</strong> Carter (1968), Phys. Rev. 174, 1559–1571; Hawking (1992), Phys. Rev. D 46, 603–611.</p>
  </details>
  <details>
  <summary><h3>C. Hipotesis Sensor Kosmik Lemah dan Kuat (Penrose 1969)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan <em>Weak Cosmic Censorship</em> (tidak ada singularitas telanjang yang terlihat dari tak hingga) dan <em>Strong Cosmic Censorship</em> (determinisme penuh di dalam horizon).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan perbedaan kedua hipotesis dan menjelaskan hubungannya dengan ketidakstabilan horizon Cauchy Kerr.</p>
  <h4>Poin bahasan</h4><p>WCC (Penrose 1969): singularitas keruntuhan gravitasi dari data awal generik selalu tersembunyi di balik horizon peristiwa; SCC: perpanjangan maksimal ruang-waktu dari data awal generik tidak dapat diperluas secara reguler melampaui horizon Cauchy (menjaga determinisme fisika).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji SCC pada Kerr: radiasi gravitasi dan materi yang jatuh mengalami pergeseran biru tak hingga (<em>infinite blueshift</em>) saat mendekati $r_-$ sehingga memicu singularitas <em>mass inflation</em> (Poisson–Israel 1990).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan fisis: bila SCC benar, pengamat yang jatuh ke lubang hitam Kerr akan bertemu singularitas batas kuat di $r_-$ dan tidak pernah dapat memasuki wilayah $r \lt r_-$ apalagi mencapai mesin waktu $r \lt 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Upaya <em>overspinning</em> (Bab 11E) adalah pengujian langsung terhadap WCC; keberhasilan ketidakstabilan <em>mass inflation</em> menghancurkan keteraturan $r_-$ adalah bukti pendukung kuat bagi SCC. Latihan: Jelaskan mengapa lubang hitam Schwarzschild memenuhi baik WCC maupun SCC, sedangkan Kerr vakum ideal melanggar SCC.</p>
  <h4>Batas Cakupan</h4><p>Status pembuktian matematis SCC pada ruang-waktu Kerr–de Sitter (pengaruh $\Lambda \gt 0$) masih menjadi bidang penelitian aktif.</p>
  <h4>Keterkaitan</h4><p>Menautkan Bab 3B (horizon Cauchy) dan Bab 11E (batas spin) ke kerangka determinisme relativitas umum.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan WCC dengan SCC; SCC jauh lebih ketat karena melarang ketidakpastian data bahkan bagi pengamat yang sudah masuk ke dalam horizon peristiwa.</p>
  <p><strong>Sumber:</strong> Penrose (1969), Riv. Nuovo Cimento 1, 252; Poisson & Israel (1990), Phys. Rev. D 41, 1796–1809; Dafermos & Luk (2017), arXiv:1710.01722.</p>
  </details>
  <details>
  <summary><h3>D. Indikator keanehan koordinat r < 0: gravitasi tolak dan massa negatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa sisi 'negatif' dari cakram $r = 0$ tampak bagi pengamat di $r \to -\infty$ seperti memiliki massa negatif $-M$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi komponen $g_{tt}$ untuk $r \lt 0$ dan menjelaskan munculnya tolakan gravitasi efektif.</p>
  <h4>Poin bahasan</h4><p>Substitusi $r = -|r|$ pada $g_{tt} = -(1 - 2Mr/\Sigma) = -(1 + 2M|r|/\Sigma)$; kemiripan dengan ruang-waktu asimptotik datar bermassa ADM $-M$; sifat batas asimptotik kedua yang terpisah dari alam semesta kita.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial Newtonian efektif untuk $|r| \gg a$ di sisi $r \lt 0$: $\Phi_{\mathrm{eff}} \approx +GM/|r| \gt 0$ (gaya tolak radial).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tanda $g_{tt}$ saat $r \lt 0$: karena $-2Mr/\Sigma = +2M|r|/\Sigma \gt 0$, nilai $g_{tt} \lt -1$ di seluruh wilayah $r \lt 0$ sehingga partikel uji mengalami percepatan menjauhi cakram $r = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengamat yang berhasil (secara murni matematis) melintasi cakram $r = 0$ menuju $r \to -\infty$ tidak kembali ke alam semesta awal, melainkan menuju semesta asimptotik datar terpisah di mana lubang hitam tampak sebagai objek bermassa negatif. Latihan: Evaluasi $g_{tt}$ di ekuator pada $r = -10\,r_g$ untuk $a_* = 0{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk ekstensi analitik vakum ideal; runtuh bila <em>mass inflation</em> menutup pintu masuk di $r_-$.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk membaca diagram Penrose Kerr maksimal di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menembus cakram $r = 0$ mengantar pengamat ke sisi belakang lubang hitam yang sama di alam semesta kita.</p>
  <p><strong>Sumber:</strong> Carroll (2004), Spacetime and Geometry, Bab 6.6; Misner, Thorne & Wheeler (1973), Gravitation, Bab 33.5.</p>
  </details>
  <details>
  <summary><h3>E. Chronology Protection Conjecture Hawking</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan argumen fisika semiklasik Hawking (1992) bahwa fluktuasi vakum kuantum menghancurkan setiap batas kausal tempat CTC hendak terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meringkas bagaimana divergensi tensor energi-momentum renormalisasi $\langle T_{\mu\nu}\rangle$ di batas horizon kronologi memicu proteksi kausal.</p>
  <h4>Poin bahasan</h4><p>Divergensi kepadatan energi fluktuasi vakum sepanjang geodesik null tertutup di horizon kronologi; pembentukan umpan balik balik (<em>backreaction</em>) gravitasi sebelum mesin waktu dapat dipakai; prinsip fisika bahwa hukum alam mencegah paradoks kakek (<em>grandfather paradox</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Tensor energi-momentum kuantum yang direnormalisasi: $\langle T_{\mu\nu}\rangle_{\mathrm{ren}}$ yang nilainya membengkak mendekati batas CTC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi konseptual: meskipun geometri Kerr vakum memiliki CTC di $r \lt 0$, gabungan efek klasik (<em>mass inflation</em>) dan kuantum (fluktuasi vakum) menutup akses fisis ke wilayah tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas horizon Cauchy di lubang hitam Kerr, pergeseran biru frekuensi foton kuantum melengkapi ketidakstabilan klasik Poisson–Israel dalam mengaburkan ruang-waktu di skala Planck. Latihan: Bedakan pendekatan klasik (SCC) dari pendekatan semiklasik (CPC Hawking) dalam melarang CTC.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian definitif CPC memerlukan teori gravitasi kuantum penuh yang belum selesai dirumuskan.</p>
  <h4>Keterkaitan</h4><p>Menutup diskusi patologi bagian dalam Kerr dan membuka kajian topologi diagram Penrose pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bahwa CPC sudah terbukti sebagai teorema matematis setara teorema Penrose; saat ini ia masih berstatus konjektur kuat.</p>
  <p><strong>Sumber:</strong> Hawking (1992), Phys. Rev. D 46, 603–611, doi:10.1103/PhysRevD.46.603.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Diagram Penrose Kerr, Lubang Putih, dan Wormhole Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teknik pemetaan konformal Penrose–Carter untuk menyusun ekstensi analitik maksimal ruang-waktu Kerr (rantai tak hingga blok-blok alam semesta), menjelaskan konsep lubang putih (<em>white hole</em>), serta membedakan jembatan Einstein–Rosen (<em>wormhole</em>) non-traversable dari <em>wormhole</em> traversable Morris–Thorne.</p>
  <details>
  <summary><h3>A. Prinsip pemetaan konformal dan diagram Penrose–Carter</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode visualisasi struktur kausal global ruang-waktu tak hingga pada bidang datar berhingga sambil menjaga sudut kerucut cahaya $45^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca batas asimptotik $\mathscr{I}^+, \mathscr{I}^-, i^+, i^-, i^0$ serta mengidentifikasi arah kausal masa depan pada diagram konformal.</p>
  <h4>Poin bahasan</h4><p>Transformasi konformal $\tilde{g}_{\mu\nu} = \Omega^2 g_{\mu\nu}$ yang melestarikan struktur null ($ds^2 = 0 \iff d\tilde{s}^2 = 0$); arti fisik tak hingga null masa depan ($\mathscr{I}^+$), masa lalu ($\mathscr{I}^-$), tak hingga bak-waktu ($i^\pm$), dan tak hingga bak-ruang ($i^0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kerucut cahaya lokal pada diagram Penrose selalu miring $45^\circ$: setiap partikel bermassa bergerak di dalam kerucut cahaya (kemiringan lebih curam dari $45^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembangunan: (1) definisikan koordinat kura-kura $r_*$ dan koordinat null $(u, v)$; (2) lakukan pemampatan $\arctan$ agar rentang $(-\infty, +\infty)$ masuk ke $(-\pi/2, +\pi/2)$; (3) tempelkan blok koordinat secara analitik melintasi horizon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada diagram Penrose ruang Minkowski, seluruh garis bak-waktu berawal di $i^-$ dan berakhir di $i^+$, sedangkan semua cahaya berawal di $\mathscr{I}^-$ dan berakhir di $\mathscr{I}^+$. Latihan: Gambarkan secara skematis lintasan pengamat diam pada $r = \text{konstan}$ di diagram Schwarzschild luar.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggambar diagram 3D lengkap termasuk dimensi sudut $\theta, \phi$; diagram Penrose Kerr biasanya disajikan untuk dua irisan tetap (mis. sepanjang sumbu $\theta = 0$ dan ekuator $\theta = \pi/2$).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa grafis bagi seluruh blok ekstensi Kerr di Bab 15B dan 15C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak garis pada diagram Penrose proporsional terhadap jarak fisik; pemampatan konformal mendistorsi panjang dan luas namun mempertahankan kausalitas.</p>
  <p><strong>Sumber:</strong> Carter (1966), Phys. Rev. 141, 1242–1247; Penrose (1964), Relativity, Groups and Topology.</p>
  </details>
  <details>
  <summary><h3>B. Ekstensi analitik maksimal blok Kerr (menara blok tak hingga)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri struktur rantai blok berulang pada diagram Penrose Kerr sub-ekstrem ($0 \lt a_* \lt 1$) dari $r \gt r_+$ hingga $r \lt 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan tiga jenis blok dasar (I: $r \gt r_+$, II: $r_- \lt r \lt r_+$, III: $r \lt r_-$) dan melacak lintasan valid penjelajah menembus horizon.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mendasar dari Schwarzschild (yang hanya punya 4 wilayah lalu berakhir di singularitas $r=0$): di Kerr, karena singularitas cincin berbentuk garis vertikal bak-waktu (bukan garis horizontal bak-ruang!), rantai ekstensi berulang tak hingga ke atas dan ke bawah melewati blok I, II, III, II', I', dan seterusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jenis blok: Blok I ($r \gt r_+$, eksterior asimptotik datar), Blok II ($r_- \lt r \lt r_+$, wilayah jatuh satu arah), Blok III ($r \lt r_-$, memuat singularitas cincin vertikal di $r=0, \theta=\pi/2$ dan ekstensi $r \lt 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan lintasan: pengamat dari Blok I dapat melintasi $r_+$ ke Blok II, lalu melintasi $r_-$ ke Blok III; di Blok III ia boleh memilih menghindari cincin (menuju $r \lt 0$) atau melintasi horizon $r_-$ berikutnya menuju wilayah lubang putih (Blok II') lalu keluar ke alam semesta baru (Blok I').</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis singularitas cincin di ekuator digambar vertikal (bak-waktu) sehingga dapat dihindari secara kausal — berlawanan dengan garis zigzag horizontal Schwarzschild yang pasti ditabrak. Latihan: Mengapa tidak ada perjalanan satu arah kembali ke Blok I semula dari Blok II?</p>
  <h4>Batas Cakupan</h4><p>Mengingatkan secara tegas bahwa diagram maksimal vakum ini hancur pada garis $r_-$ ketika kita memperhitungkan keruntuhan bintang nyata (Bab 15C).</p>
  <h4>Keterkaitan</h4><p>Menautkan geometri Blok III ke singularitas cincin dan CTC pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diagram Penrose Kerr menggambarkan lubang hitam hasil keruntuhan bintang nyata; bintang yang runtuh mengganti sebagian besar wilayah masa lalu dan lubang putih dengan materi bintang.</p>
  <p><strong>Sumber:</strong> Carter (1966), Phys. Rev. 141, 1242–1247; Hawking & Ellis (1973), Large Scale Structure, Bab 5.6.</p>
  </details>
  <details>
  <summary><h3>C. Lubang putih (white hole) sebagai solusi kebalikan waktu</h3></summary>
  <p><strong>Catatan:</strong> Membedah konsep lubang putih secara matematis sebagai wilayah masa lalu tempat horizon hanya dapat dilewati ke luar, dan mengevaluasi ketiadaan buktinya di alam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa lubang putih melanggar Hukum ke-2 termodinamika secara praktis dan tidak stabil terhadap akresi gas sekecil apa pun.</p>
  <h4>Poin bahasan</h4><p>Definisi matematis dari pembalikan waktu ($t \to -t$) metrik Kerr/Schwarzschild; horizon anti-peristiwa yang menolak seluruh materi/cahaya masuk; ketidakstabilan Eardley (1974) karena cahaya dan gas sekitar langsung menumpuk di horizon lubang putih lalu memicu keruntuhan menjadi lubang hitam.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas lubang putih: $dr/d\tau \gt 0$ wajib bagi semua kurva bak-waktu masa depan di dalam Blok II'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi fisis: (1) bintang yang runtuh membentuk lubang hitam tanpa lubang putih; (2) bila pun lubang putih primordial ada, akresi foton CMB saja sudah cukup mengacaukan horizonnya dan mengubahnya menjadi lubang hitam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sampai saat ini belum ada satu pun kandidat observasional terverifikasi bagi lubang putih astrofisika di katalog survei langit modern. Latihan: Jelaskan mengapa pada diagram Penrose Schwarzschild lubang putih terletak di kuadran bawah sedangkan lubang hitam di kuadran atas.</p>
  <h4>Batas Cakupan</h4><p>Spekulasi gravitasi kuantum (<em>planck star bounce</em> Rovelli et al.) hanya dicatat singkat sebagai hipotesis teoretis belum teruji.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas keteraturan lubang putih ke sifat satu arah lubang hitam pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lubang putih dengan kuasar aktif atau Big Bang tanpa menyertakan perbedaan geometri asimptotik serta kondisi awal termodinamikanya.</p>
  <p><strong>Sumber:</strong> Eardley (1974), Phys. Rev. Lett. 33, 442–444; Hawking & Ellis (1973), Large Scale Structure, Bab 5.5.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan Einstein–Rosen dan batas non-traversability</h3></summary>
  <p><strong>Catatan:</strong> Membedah struktur topologi <em>wormhole</em> klasik yang menghubungkan dua wilayah eksterior asimptotik datar pada ekstensi maksimal Kruskal dan Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa jembatan Einstein–Rosen Schwarzschild menutup lebih cepat daripada kecepatan cahaya sehingga tidak dapat dilintasi.</p>
  <h4>Poin bahasan</h4><p>Jembatan Einstein–Rosen (1935) pada irisan $t = \text{konstan}$ solusi Schwarzschild/Kruskal; perbandingan topologi terowongan dengan rantai blok Kerr yang tampak memiliki lorong namun terhalang ketidakstabilan horizon Cauchy $r_-$.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik radial jembatan pada irisan $T = 0$ Kruskal memiliki jari-jari minimum (<em>throat</em>) $r = 2M$ yang hanya sesaat terbuka sebelum runtuh ke singularitas $r = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengujian kausal pada diagram Penrose Kruskal: tidak ada kurva bak-waktu maupun null yang dapat melintas dari wilayah eksterior I ke wilayah eksterior III; setiap percobaan melintas akan berakhir di singularitas masa depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Walaupun pada <em>slice</em> spasial $t=0$ kedua alam semesta tampak terhubung mulus, dinamika ruang-waktu menjepit leher <em>wormhole</em> tersebut menjadi nol seiring majunya waktu pengamat. Latihan: Buktikan pada diagram Penrose Schwarzschild bahwa setiap garis kemiringan $\ge 45^\circ$ dari wilayah I tidak pernah menembus wilayah III.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konjektur <em>ER = EPR</em> Maldacena–Susskind secara mendalam (cukup dicatat sebagai riset gravitasi kuantum).</p>
  <h4>Keterkaitan</h4><p>Memisahkan jembatan klasik Einstein–Rosen dari <em>wormhole</em> traversable pada Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan lubang hitam Kerr secara otomatis adalah portal perjalanan antargalaksi yang aman.</p>
  <p><strong>Sumber:</strong> Einstein & Rosen (1935), Phys. Rev. 48, 73–77; Fuller & Wheeler (1962), Phys. Rev. 128, 919–929.</p>
  </details>
  <details>
  <summary><h3>E. Wormhole traversable Morris–Thorne dan syarat materi eksotik</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan syarat fisis ketat yang harus dipenuhi agar sebuah <em>wormhole</em> dapat dilintasi manusia (Morris & Thorne 1988), menegaskan sifatnya yang melampaui solusi Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan metrik Morris–Thorne serta membuktikan syarat <em>flare-out</em> menuntut pelanggaran <em>Null Energy Condition</em> (materi eksotik).</p>
  <h4>Poin bahasan</h4><p>Syarat geometris leher terbuka ($b(r_0) = r_0$, $b'(r_0) \lt 1$); ketiadaan horizon peristiwa ($\Phi(r)$ hingga di mana-mana); turunan komponen tensor Einstein menghasilkan $\rho + p_r \lt 0$ tepat di leher (<em>flare-out condition</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen garis Morris–Thorne: $ds^2 = -e^{2\Phi(r)}c^2 dt^2 + \frac{dr^2}{1 - b(r)/r} + r^2(d\theta^2 + \sin^2\theta\,d\phi^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari persamaan Einstein di leher $r = r_0$: $8\pi G(\rho c^2 + p_r)/c^4 = \frac{b'(r_0) - 1}{r_0^2} \lt 0$. Jadi materi biasa ($\rho + p_r \ge 0$) tidak pernah dapat menahan leher <em>wormhole</em> tetap terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk membuka <em>wormhole</em> berjari-jari leher $1\,\mathrm{m}$ dalam kerangka klasik, dibutuhkan kepadatan energi negatif setara massa negatif sekitar $\sim -1\,M_{\mathrm{Jupiter}}$ atau sejenisnya bergantung profil $b(r)$. Latihan: Periksa syarat $b'(r_0) \lt 1$ pada profil $b(r) = r_0^2/r$.</p>
  <h4>Batas Cakupan</h4><p>Model <em>wormhole</em> traversable skala mikro dalam konteks <em>double-trace deformation</em> atau medan fermion Dirac tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian ekstensi dan topologi eksotik dengan batas bukti empiris yang tegas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi Casimir laboratorium sudah mencukupi untuk membangun <em>wormhole</em> makroskopik; total energi negatif Casimir berorde sangat kecil dibandingkan kebutuhan kelengkungan ruang-waktu makro.</p>
  <p><strong>Sumber:</strong> Morris & Thorne (1988), Am. J. Phys. 56, 395–412, doi:10.1119/1.15620.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Termodinamika Lubang Hitam Kerr</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan analogi mendalam dan kesetaraan fisis antara mekanika lubang hitam Kerr dan empat hukum termodinamika (Bardeen–Carter–Hawking 1973; Bekenstein 1973; Hawking 1974), menghitung entropi Bekenstein–Hawking $S_{\mathrm{BH}}$ dan temperatur Hawking $T_H$ pada skala astrofisika nyata.</p>
  <details>
  <summary><h3>A. Empat hukum mekanika lubang hitam Kerr (Hukum 0–III)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun padanan lengkap antara besaran geometri horizon ($\kappa, A_H, \Omega_H$) dan besaran termodinamika ($T, S, \mu$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Hukum I dan rumus Smarr untuk lubang hitam Kerr dan Kerr–Newman.</p>
  <h4>Poin bahasan</h4><p>Hukum ke-0: gravitasi permukaan $\kappa$ konstan di seluruh horizon peristiwa; Hukum ke-I: $dM = \frac{\kappa}{8\pi G}dA_H + \Omega_H dJ + \Phi_H dQ$; Hukum ke-II: $\delta A_H \ge 0$ (teorema luas Hawking 1971); Hukum ke-III: tidak mungkin menurunkan $\kappa \to 0$ (mencapai $a_* = 1$) dalam sejumlah langkah proses berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus massa integral Smarr (1973): $M = \frac{\kappa}{4\pi G}A_H + 2\Omega_H J + \Phi_H Q$ (berasal dari teorema fungsi homogen Euler).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Kerr vakum ($Q=0$), substitusi $\kappa = \frac{r_+ - r_-}{4Mr_+}$, $A_H = 8\pi M r_+$, dan $\Omega_H = \frac{a}{2Mr_+}$ ke rumus Smarr menghasilkan $\frac{r_+ - r_-}{2} + \frac{a^2}{r_+} = M$ (identitas eksak!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggabungan dua lubang hitam GW150914 memenuhi Hukum ke-II Hawking karena luas horizon akhir $A_f = 8\pi M_f r_{+,f}$ secara nyata lebih besar daripada jumlah luas kedua lubang hitam awal ($A_1 + A_2$). Latihan: Verifikasi identitas Smarr secara numerik untuk $a_* = 0{,}700$.</p>
  <h4>Batas Cakupan</h4><p>Termodinamika <em>extended phase space</em> (memperlakukan $\Lambda$ sebagai tekanan) tidak dibahas karena di luar fokus Kerr asimptotik datar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan $\kappa$ (Bab 3D) dan $M_{\mathrm{irr}}$ (Bab 8B) ke efek kuantum Hawking (Bab 16B).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $2$ pada suku $2\Omega_H J$ dalam rumus Smarr sehingga identitas massa gagal seimbang.</p>
  <p><strong>Sumber:</strong> Bardeen, Carter & Hawking (1973), Commun. Math. Phys. 31, 161–170; Smarr (1973), PRL 30, 71–73.</p>
  </details>
  <details>
  <summary><h3>B. Temperatur Hawking Kerr dan efek penekanan oleh rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung temperatur radiasi termal kuantum $T_H$ pada lubang hitam Kerr serta membandingkan angkanya terhadap temperatur latar belakang CMB ($2{,}725\,\mathrm{K}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $T_H(M, a_*)$ dalam Kelvin untuk lubang hitam bermassa bintang maupun supermasif.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kuantum Hawking (1974) $T_H = \frac{\hbar\kappa}{2\pi c k_B}$; penekanan tajam $T_H \to 0$ saat spin mendekati $a_* = 1$ (lubang hitam ekstrem bersifat 'dingin' secara termal meski berputar cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_H = \frac{\hbar c^3}{4\pi G M k_B} \cdot \frac{\sqrt{1 - a_*^2}}{1 + \sqrt{1 - a_*^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Angka terverifikasi Python: untuk $M = 10\,M_\odot$: $T_H(a_*=0) = 6{,}170\times 10^{-9}\,\mathrm{K}$ dan $T_H(a_*=0{,}998) = 7{,}337\times 10^{-10}\,\mathrm{K}$. Untuk Sgr A* ($M = 4{,}297\times 10^6\,M_\odot$): $T_H(a_*=0) = 1{,}436\times 10^{-14}\,\mathrm{K}$ dan $T_H(a_*=0{,}998) = 1{,}707\times 10^{-15}\,\mathrm{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bahkan untuk lubang hitam bermassa bintang ($10\,M_\odot$), temperatur Hawking $6{,}17\,\mathrm{nK}$ lebih dari 400 juta kali lebih dingin daripada CMB ($2{,}725\,\mathrm{K}$), sehingga saat ini lubang hitam astrofisika terus menyerap radiasi bersih alih-alih menguap. Latihan: Tentukan pada massa berapa $T_H$ untuk $a_* = 0$ tepat sama dengan $2{,}725\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh transformasi Bogoliubov medan skalar di latar belakang bintang runtuh dirujuk ke makalah Hawking (1975).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat $T_H \to 0$ ke Hukum ke-III dan superradiansi spontan (Bab 16D).</p>
  <h4>Kesalahan umum</h4><p>Mengira lubang hitam berputar makin cepat memiliki temperatur Hawking makin tinggi; justru penambahan spin memperkecil gravitasi permukaan $\kappa$ sehingga mendinginkan lubang hitam.</p>
  <p><strong>Sumber:</strong> Hawking (1975), Commun. Math. Phys. 43, 199–220, doi:10.1007/BF02345020.</p>
  </details>
  <details>
  <summary><h3>C. Entropi Bekenstein–Hawking dan skala mikroskopis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung entropi termodinamika lubang hitam Kerr yang sebanding dengan luas permukaan horizon $A_H$ dalam satuan luas Planck $\ell_P^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $S_{\mathrm{BH}}$ dalam satuan tak berdimensi ($S/k_B$) maupun J/K dan menjelaskan penurunan entropi saat spin meningkat pada $M$ tetap.</p>
  <h4>Poin bahasan</h4><p>Karya Bekenstein (1973) dan penentuan konstanta $1/4$ oleh Hawking (1975); hubungan proporsional terhadap luas (bukan volume!) yang menjadi cikal bakal <em>holographic principle</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\mathrm{BH}} = \frac{k_B c^3 A_H}{4G\hbar} = k_B \frac{A_H}{4\ell_P^2} = \frac{2\pi k_B G M^2}{\hbar c}\left(1 + \sqrt{1 - a_*^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada massa tetap $M$, rasio entropi ekstrem terhadap Schwarzschild adalah $S_{\mathrm{BH}}(a_*=1)/S_{\mathrm{BH}}(a_*=0) = 1/2$ (karena $A_H$ turun dari $16\pi M^2$ menjadi $8\pi M^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lubang hitam $10\,M_\odot$ tak berputar memiliki entropi $S/k_B \approx 1{,}05\times 10^{79}$, jauh melampaui entropi seluruh gas bintang seperti Matahari ($\sim 10^{58}$). Latihan: Hitung perbandingan $S_{\mathrm{BH}}$ antara Sgr A* ($4{,}297\times 10^6\,M_\odot, a_*=0$) dan lubang hitam $10\,M_\odot$.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan mikrostate melalui teori dawai (Strominger–Vafa) atau <em>loop quantum gravity</em> dirujuk di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar Hukum ke-II yang diperumum (<em>Generalized Second Law</em>) pada Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan entropi lubang hitam sebanding dengan volume interior $\frac{4}{3}\pi r_+^3$.</p>
  <p><strong>Sumber:</strong> Bekenstein (1973), Phys. Rev. D 7, 2333–2346; Hawking (1975), Commun. Math. Phys. 43, 199.</p>
  </details>
  <details>
  <summary><h3>D. Spektrum emisi termal Kerr dan penguapan spin (greybody factors)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana rotasi lubang hitam menggeser spektrum Hawking menjadi mirip radiasi benda hitam dengan potensial kimia $\Omega_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan faktor Bose–Einstein / Fermi–Dirac bagi emisi Hawking dari lubang hitam Kerr.</p>
  <h4>Poin bahasan</h4><p>Bentuk distribusi emisi mode $(s, l, m, \omega)$ dengan faktor eksponensial $\exp\left(\frac{\hbar(\omega - m\Omega_H)}{k_B T_H}\right) \mp 1$; peran <em>greybody factor</em> $\Gamma_{slm}(\omega)$ sebagai peluang transmisi menembus penghalang potensial; kecenderungan lubang hitam Kerr primordial kehilangan spin lebih cepat daripada massanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju emisi partikel per mode: $\frac{d^2 N}{dt\,d\omega} = \frac{1}{2\pi}\frac{\Gamma_{slm}(\omega)}{\exp[\hbar(\omega - m\Omega_H)/(k_B T_H)] \mp 1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan pada mode boson ($-$) saat $\omega \lt m\Omega_H$: baik $\Gamma_{slm}(\omega)$ maupun penyebutnya bernilai negatif sehingga hasil bagi tetap positif — inilah manifestasi kuantum dari <strong>superradiansi spontan</strong> (Bab 9A) bahkan pada $T_H \to 0$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bahkan sebuah lubang hitam Kerr ekstrem ($a_* = 1, T_H = 0$) tetap memancarkan partikel boson secara spontan pada pita $0 \lt \omega \lt m\Omega_H$ hingga momentum sudutnya berkurang (Page 1976). Latihan: Tunjukkan secara aljabar tanda faktor $(\omega - m\Omega_H)$ saat $T_H \to 0^+$ untuk mode $\omega \lt m\Omega_H$ vs $\omega \gt m\Omega_H$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik menyeluruh <em>greybody factors</em> untuk berbagai spesies partikel Standar Model dirujuk ke Page (1976).</p>
  <h4>Keterkaitan</h4><p>Menyatukan mekanika gelombang superradiansi (Bab 9) dan radiasi Hawking kuantum (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menganggap lubang hitam Kerr ekstrem tidak memancarkan radiasi kuantum apa pun hanya karena $T_H = 0$.</p>
  <p><strong>Sumber:</strong> Page (1976), Phys. Rev. D 14, 3260–3273; Hawking (1975), Commun. Math. Phys. 43, 199.</p>
  </details>
  <details>
  <summary><h3>E. Hukum ke-II diperumum (GSL) dan pengantar kapasitas panas negatif</h3></summary>
  <p><strong>Catatan:</strong> Meringkas keterpaduan entropi luar dan entropi horizon ($S_{\mathrm{total}} = S_{\mathrm{luar}} + S_{\mathrm{BH}}$) serta sifat kapasitas panas lubang hitam Kerr.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan tanda kapasitas panas $C_J = (\partial M/\partial T_H)_J$ pada ruang-waktu Kerr.</p>
  <h4>Poin bahasan</h4><p>Hukum ke-II diperumum (<em>Generalized Second Law</em> Bekenstein): $\Delta S_{\mathrm{luar}} + \Delta S_{\mathrm{BH}} \ge 0$; perubahan tanda kapasitas panas Kerr pada nilai kritis spin $a_{*,c} = \sqrt{2\sqrt{3} - 3} \approx 0{,}6812$ (negatif untuk $a_* \lt 0{,}6812$, positif untuk $a_* \gt 0{,}6812$!).</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas panas pada momentum sudut tetap: $C_J = T_H\left(\frac{\partial S_{\mathrm{BH}}}{\partial T_H}\right)_J$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis fisis Davies (1977): saat lubang hitam Schwarzschild ($a_*=0$) memancarkan energi, suhunya naik ($C_J \lt 0$). Sebaliknya, pada Kerr berputar cepat ($a_* \gt 0{,}6812$), kehilangan energi menurunkan suhunya ($C_J \gt 0$) sehingga perilaku termalnya lebih stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sisa penggabungan GW150914 ($a_* = 0{,}67$) berada tepat di bawah titik Davies ($0{,}6812$) sehingga memiliki kapasitas panas negatif tipis. Latihan: Verifikasi nilai numerik $\sqrt{2\sqrt{3} - 3}$ dengan empat angka desimal.</p>
  <h4>Batas Cakupan</h4><p>Perdebatan titik Davies sebagai 'transisi fase' versus ketidakstabilan termodinamika lokal dibahas singkat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas termal ke perkembangan fisika kuantum pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas panas semua lubang hitam selalu negatif; penambahan spin mengubah tanda $C_J$ pada $a_* \approx 0{,}6812$.</p>
  <p><strong>Sumber:</strong> Davies (1977), Proc. R. Soc. Lond. A 353, 499–521; Bekenstein (1974), Phys. Rev. D 9, 3292.</p>
  </details>
  <details>
  <summary><h3>F. Pengantar paradoks informasi Hawking pada Kerr</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rumusan dasar pertanyaan evolusi uniter kuantum pada penguapan lubang hitam tanpa mengklaim penyelesaian tunggal yang belum disepakati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan inti ketegangan antara evolusi uniter mekanika kuantum dan sifat termal murni radiasi Hawking.</p>
  <h4>Poin bahasan</h4><p>Masalah: keadaan murni runtuh menjadi lubang hitam lalu menguap menjadi radiasi termal campuran (<em>mixed state</em>); peran kurva Page (<em>Page curve</em>); ringkasan singkat arah riset modern (komplementaritas, <em>firewall</em> AMPS, <em>replica wormholes</em> / <em>islands</em>, dan <em>soft hair</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Entropi keterbelitan von Neumann $S_{\mathrm{vN}} = -\mathrm{Tr}(\rho\ln\rho)$ yang meningkat hingga <em>Page time</em> lalu seharusnya turun kembali ke nol bila evolusi bersifat uniter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak terdapat prosedur perhitungan baku yang disepakati seluruh komunitas; bab ini memetakan asumsi mana (lokalitas, unitaritas, prinsip kesetaraan di horizon, atau <em>effective field theory</em>) yang diuji oleh tiap proposal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <em>Page time</em> bagi lubang hitam $10\,M_\odot$ berorde $10^{67}$ tahun — jauh melampaui usia alam semesta ($1{,}38\times 10^{10}$ tahun). Latihan: Bandingkan waktu penguapan terhadap skala usia alam semesta saat ini.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada pengantar konseptual; tidak membahas perhitungan integral lintasan gravitasi Euclidean <em>replica trick</em> secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup dimensi termodinamika-kuantum sebelum beralih ke pengukuran spin astrofisika pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan salah satu proposal (mis. <em>island formula</em> atau <em>firewall</em>) sebagai konsensus eksperimental yang telah terbukti.</p>
  <p><strong>Sumber:</strong> Page (1993), Phys. Rev. Lett. 71, 3743–3746; Almheiri et al. (2013), JHEP 02 (2013) 062.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran Spin Observasional dan Uji Teorema No-Hair</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan parameter abstrak $a_*$ dengan observabel astrofisika nyata: refleksi sinar-X garis besi Fe K$\alpha$, fitting kontinum termal piringan akresi, variasi QPO, serta spektroskopi <em>ringdown</em> gelombang gravitasi.</p>
  <details>
  <summary><h3>A. Spektroskopi refleksi sinar-X dan pelebaran garis Fe K-alpha</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana profil energi asimetris garis emisi besi fluoresen ($6{,}4\,\mathrm{keV}$) digunakan untuk menaksir lokasi $r_{\mathrm{ISCO}}$ dan spin $a_*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan pengaruh Doppler relativistik, <em>beaming</em>, dan pergeseran merah gravitasi terhadap sayap merah garis Fe K$\alpha$.</p>
  <h4>Poin bahasan</h4><p>Mekanisme iluminasi korona sinar-X ke piringan akresi dingin; pergeseran panjang gelombang dari tepi dalam piringan; makin besar spin $a_*$, makin kecil $r_{\mathrm{ISCO}}$ sehingga sayap merah garis makin panjang menjulur ke energi rendah ($\sim 3\text{--}4\,\mathrm{keV}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan pemetaan terukur: lebar sayap merah $\Delta E_{\mathrm{red}} \to r_{\mathrm{in}} = r_{\mathrm{ISCO}} \to a_*$ melalui rumus Bardeen–Press–Teukolsky (Bab 6C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan standar (mis. paket `relxill`): (1) asumsikan tepi dalam piringan tepat di $r_{\mathrm{ISCO}}$; (2) modelkan profil emisivitas korona; (3) sesuaikan inklinasi piringan dan kelimpahan besi; (4) fit spektrum <em>XMM-Newton</em>/<em>NuSTAR</em> untuk mendapatkan selang $a_*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran lubang hitam supermasif pada galaksi aktif NGC 1365 atau biner sinar-X Cygnus X-1 sering menunjukkan sayap merah sangat dalam yang mengindikasikan putaran cepat ($a_* \gtrsim 0{,}9$). Latihan: Bandingkan nilai $g_{\mathrm{red}}$ di tepi dalam piringan pada $a_* = 0$ ($r=6r_g$) versus $a_* = 0{,}9$ ($r=2{,}32r_g$).</p>
  <h4>Batas Cakupan</h4><p>Sistematika pemisahan serapan hangat (<em>warm absorbers</em>) dan kontribusi emisi gas luar di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus $r_{\mathrm{ISCO}}$ (Bab 6C) dan $g_{\mathrm{red}}$ (Bab 7D) ke katalog astrofisika.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemodelan garis Fe K$\alpha$ bebas dari asumsi; hasil $a_*$ sangat peka terhadap pemodelan tepi <em>plunge</em> dan geometri korona.</p>
  <p><strong>Sumber:</strong> Fabian et al. (1989), MNRAS 238, 729–736; Reynolds (2021), Annu. Rev. Astron. Astrophys. 59, 117–154.</p>
  </details>
  <details>
  <summary><h3>B. Metode Continuum-Fitting (CF) pada biner sinar-X</h3></summary>
  <p><strong>Catatan:</strong> Membedah teknik pengukuran spin berdasarkan luminositas dan temperatur termal puncak spektrum piringan akresi tipis Novikov–Thorne.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga parameter bebas eksternal wajib ($M, D, i$) yang dibutuhkan metode <em>continuum-fitting</em>.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan efisiensi radiasi $\eta_{\mathrm{acc}}$ (Bab 6D) dengan temperatur efektif puncak $T_{\mathrm{eff}}$ piringan; makin tinggi $a_*$, makin dekat $r_{\mathrm{ISCO}}$, sehingga spektrum termal tampak lebih panas dan terang pada massa $M$ yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks radiatif lokal: $F(r) = \sigma_{\mathrm{SB}} T_{\mathrm{eff}}^4(r)$; luminositas total piringan: $L = \eta_{\mathrm{acc}}(a_*)\dot{M}c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur wajib CF: (1) ukur massa $M$, jarak $D$, dan inklinasi $i$ secara independen (mis. fotometri/spektroskopi optik bintang pasangan); (2) pilih data saat piringan berada di keadaan dominan termal (<em>thermal state</em>, $L/L_{\mathrm{Edd}} \approx 0{,}05\text{--}0{,}30$); (3) sesuaikan spektrum dengan model `kerrbb` untuk mengisolasi $a_*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran spin pada Cygnus X-1 (dengan jarak dan massa yang diperbarui via VLBI oleh Miller-Jones et al. 2021) menempatkan $a_* \gt 0{,}99$ dalam model CF piringan tipis. Latihan: Jelaskan mengapa metode CF sangat sulit diterapkan pada kuasar supermasif dibandingkan biner sinar-X bermassa bintang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas koreksi spektral pengaburan atmosfer plasma (<em>color correction factor</em> $f_{\mathrm{col}}$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas efisiensi akresi Bab 6D dan koreksi Thorne Bab 11B ke pengukuran empiris.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metode CF tidak memerlukan ukuran jarak $D$ dan massa $M$ sebelumnya; ketidakpastian jarak $D$ sering kali mendominasi galat akhir $a_*$.</p>
  <p><strong>Sumber:</strong> McClintock et al. (2014), Space Sci. Rev. 183, 295–322; Miller-Jones et al. (2021), Science 371, 1046–1049.</p>
  </details>
  <details>
  <summary><h3>C. Osilasi kuasi-periodik sinar-X (QPO) dan frekuensi episklik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tiga frekuensi orbital fundamental Kerr (Bab 6F) dengan fitur puncak daya pada deret waktu sinar-X sistem biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio frekuensi resonansi episklik untuk menafsirkan pasangan QPO berfrekuensi tinggi (mis. rasio 3:2).</p>
  <h4>Poin bahasan</h4><p>Model presesi relativistik Stella–Vietri (1998) dan model resonansi parametrik Abramowicz–Kluźniak (2001); pengamatan rasio $3:2$ pada pasangan QPO frekuensi tinggi (HFQPO) di mikrokuasar seperti GRO J1655-40 ($300$ dan $450\,\mathrm{Hz}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Identifikasi frekuensi: $\nu_{\mathrm{atas}} = \nu_\phi$ atau $\nu_\theta$, $\nu_{\mathrm{bawah}} = \nu_r$ (atau kombinasi $\nu_\phi - \nu_r$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika massa $M$ diketahui independen dan dua frekuensi HFQPO terukur bersama, pasangan $(\nu_\phi, \nu_r)$ pada rumus Bab 6F dapat dipecahkan secara simultan untuk menentukan $(r, a_*)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada lubang hitam $M = 10\,M_\odot$, frekuensi Kepler di ISCO Schwarzschild ($6r_g$) bernilai $\nu_\phi \approx 220\,\mathrm{Hz}$, sedangkan di ISCO Kerr ekstrem ($1r_g$) melesat ke $\approx 1615\,\mathrm{Hz}$. Latihan: Hitung $\nu_\phi = \frac{c}{2\pi r_g(r^{3/2} + a_*)}$ untuk $M = 6{,}3\,M_\odot$ dan $a_* = 0{,}7$ di $r = 3{,}393\,r_g$.</p>
  <h4>Batas Cakupan</h4><p>Menekankan bahwa konsensus fisis pemicu tunggal HFQPO masih terbuka sehingga estimasi spin berbasis QPO belum se-mapan CF atau refleksi sinar-X.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus analitik Bab 6F secara langsung ke data deret waktu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio $3:2$ QPO membuktikan model resonansi tertentu tanpa menyertakan alternatif dinamika piringan MHD.</p>
  <p><strong>Sumber:</strong> Stella & Vietri (1998), ApJ 492, L59–L62; Abramowicz & Kluźniak (2001), A&A 374, L19–L20.</p>
  </details>
  <details>
  <summary><h3>D. Spektroskopi ringdown gelombang gravitasi (QNM)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pengujian paling murni terhadap ruang-waktu vakum Kerr melalui frekuensi dan waktu peluruhan osilasi <em>ringdown</em> pasca-penggabungan biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa deteksi dua mode kuasi-normal (QNM) berbeda sekaligus menguji teorema <em>no-hair</em> secara langsung.</p>
  <h4>Poin bahasan</h4><p>Mode fundamental $(l, m, n) = (2, 2, 0)$ dan nada atas (<em>overtone</em>) $(2, 2, 1)$ atau mode harmonik $(3, 3, 0)$; setiap pasangan $(\omega_{lmn}, \tau_{lmn})$ dalam metrik Kerr hanya bergantung pada dua angka $(M_f, a_{*,f})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk gelombang <em>ringdown</em>: $h(t) = \sum_{lmn} A_{lmn} e^{-t/\tau_{lmn}} \cos(\omega_{lmn}t + \phi_{lmn})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji <em>no-hair</em> langsung: (1) ukur $\omega_{220}$ dan $\tau_{220}$ untuk mengekstrak $(M_f, a_{*,f})$; (2) ukur satu frekuensi/waktu peluruhan kedua (mis. $\omega_{330}$ atau $\omega_{221}$); (3) periksa apakah nilainya jatuh tepat di atas prediksi Kerr untuk $(M_f, a_{*,f})$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran <em>ringdown</em> GW150914 oleh LIGO memberi konsistensi dengan sisa Kerr bermassa $62\,M_\odot$ dan $a_* = 0{,}67$; misi detektor masa depan (LISA, Einstein Telescope) diproyeksikan mampu melakukan uji <em>no-hair</em> pada tingkat presisi sub-persen. Latihan: Mengapa satu mode QNM saja ($\omega_{220}, \tau_{220}$) cukup untuk mengukur $M_f$ dan $a_{*,f}$, namun belum cukup untuk menguji teorema <em>no-hair</em>?</p>
  <h4>Batas Cakupan</h4><p>Detail instrumen detektor dan metode pencarian gelombang <em>matched filtering</em> berada di Buku 53.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas linier Teukolsky (Bab 9E) dan teorema <em>no-hair</em> (Bab 12A) ke pengamatan langsung.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu frekuensi gelombang gravitasi puncak sebelum penggabungan sama dengan frekuensi <em>ringdown</em> QNM pasca-penggabungan.</p>
  <p><strong>Sumber:</strong> Berti, Cardoso & Will (2006), Phys. Rev. D 73, 064030; Isi et al. (2019), Phys. Rev. Lett. 123, 111102.</p>
  </details>
  <details>
  <summary><h3>E. Komparasi sistematika lintas metode pengukuran spin</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis kelebihan, keterbatasan, dan kesesuaian skala massa dari empat metode utama penentuan spin lubang hitam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode pengukuran spin yang tepat sesuai kelas massa objek (bintang versus supermasif) dan sumber ketidakpastian utamanya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan menyeluruh: (1) Refleksi Fe K$\alpha$ (berlaku untuk semua massa, bergantung pemodelan korona); (2) <em>Continuum-fitting</em> (utama untuk biner sinar-X, butuh $M, D, i$); (3) HFQPO (sangat potensial namun mekanisme pemicu masih diperdebatkan); (4) QNM <em>ringdown</em> (murni vakum bebas plasma, namun butuh SNR sangat tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter evaluasi: ketergantungan astrofisika plasma (tinggi/sedang/nol), rentang massa target, dan potensi uji <em>no-hair</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan silang: bandingkan nilai $a_*$ dari dua metode independen pada sistem yang sama (seperti Cygnus X-1 atau GX 339-4) guna mengenali galat sistematik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada Cygnus X-1, baik metode <em>continuum-fitting</em> maupun refleksi sinar-X sama-sama mengindikasikan putaran sangat cepat ($a_* \gt 0{,}95$), meningkatkan keyakinan atas hasil meski model fisika keduanya berbeda. Latihan: Susun tabel perbandingan 4 metode menurut kriteria ketergantungan plasma dan kebutuhan parameter eksternal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian sistematis penuh katalog LIGO/Virgo (GWTC) maupun katalog AGN NuSTAR.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pijakan evaluatif menuju sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan nilai $a_*$ dari dua metode berbeda tanpa membandingkan asumsi geometris piringan maupun inklinasi keduanya.</p>
  <p><strong>Sumber:</strong> Reynolds (2021), Annu. Rev. Astron. Astrophys. 59, 117–154; Bambi (2017), Rev. Mod. Phys. 89, 025001.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Alternatif Non-Kerr, dan Salah Tafsir Umum</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai kausal dan dinamika solusi Kerr, meninjau singkat metrik alternatif/modifikasi gravitasi yang diuji melawan Kerr, serta menuntaskan daftar salah tafsir konseptual paling sering ditemui pembaca dan mahasiswa.</p>
  <details>
  <summary><h3>A. Sintesis peta parameter ruang-waktu Kerr dari a* = 0 ke a* = 1</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun seluruh metrik karakter kunci dalam satu tabel sintesis terverifikasi lintas rentang spin $a_* \in [0, 1]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan secara utuh bagaimana $r_+, r_-, \Omega_H, \kappa, M_{\mathrm{irr}}/M, \eta_P, r_{\mathrm{ISCO}}, \eta_{\mathrm{acc}}, r_{\mathrm{ph}}$ berubah bersama saat spin dinaikkan.</p>
  <h4>Poin bahasan</h4><p>Pola evolusi monoton: kenaikan $a_*$ menyusutkan $r_+$ ($2 \to 1$), mempersempit $\kappa$ ($0{,}25 \to 0$), menaikkan $\Omega_H$ ($0 \to 0{,}5$), memisahkan orbit prograde dari retrograde, dan menaikkan efisiensi ekstraksi energi ($\eta_P: 0 \to 29{,}29\%$, $\eta_{\mathrm{acc}}: 5{,}72 \to 42{,}26\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Enam titik referensi utama dalam satuan $r_g$: $a_* \in \{0{,}000;\,0{,}500;\,0{,}700;\,0{,}900;\,0{,}998;\,1{,}000\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan laju perubahan lintas rezim (merujuk Tabel Ringkasan di awal berkas): lonjakan $a_*$ dari $0$ ke $0{,}900$ menyusutkan $r_+$ sebesar $28{,}2\%$ dan menurunkan $\kappa$ sebesar $39{,}3\%$, sementara langkah tipis dari $0{,}900$ ke $0{,}998$ saja memangkas $\kappa$ sebesar $80{,}4\%$ tambahan dan menggandakan efisiensi akresi ($15{,}58\% \to 32{,}10\%$). Langkah terakhir $\Delta a_* = 0{,}002$ menuju ekstrem ($0{,}998 \to 1{,}000$) memicu lonjakan tambahan $+10{,}16$ poin persentase pada $\eta_{\mathrm{acc}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rentang tipis $\Delta a_* = 0{,}002$ antara $0{,}998$ dan $1{,}000$ menyumbang hampir seperempat dari keseluruhan lonjakan efisiensi akresi ($32{,}10\% \to 42{,}26\%$). Latihan: Gunakan tabel referensi bab ini untuk memperkirakan nilai $r_+$ dan $\eta_P$ bagi objek ber-spin $a_* = 0{,}75$ melalui interpolasi linear dan bandingkan dengan rumus eksaknya.</p>
  <h4>Batas Cakupan</h4><p>Seluruh angka dalam tabel sintesis berlaku untuk lubang hitam vakum Kerr murni ($Q = 0$, $\Lambda = 0$).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan seluruh Bab 2–17 ke satu lembar acuan kuantitatif terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap parameter $r_+$ dan $r_{\mathrm{ISCO}}$ berubah secara linear terhadap $a_*$; keduanya berubah sangat curam mendekati $a_* \to 1$.</p>
  <p><strong>Sumber:</strong> Bardeen, Press & Teukolsky (1972), ApJ 178, 347–369; Chandrasekhar (1983), Mathematical Theory of Black Holes.</p>
  </details>
  <details>
  <summary><h3>B. Metrik modifikasi gravitasi dan mimicker lubang hitam</h3></summary>
  <p><strong>Catatan:</strong> Mengulas pendekatan parametrik untuk menguji apakah objek kompak astrofisika benar-benar metrik Kerr atau merupakan solusi teori gravitasi modifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan metrik parametrik Johannsen–Psaltis (model uji fenomenologis) dari solusi teori fundamental seperti <em>dynamical Chern–Simons</em>.</p>
  <h4>Poin bahasan</h4><p>Parametrisasi deviasi non-Kerr (Johannsen 2013; Johannsen–Psaltis 2011); lubang hitam berputar pada gravitasi <em>Einstein–dilaton–Gauss–Bonnet</em> (EdGB) dan <em>dynamical Chern–Simons</em> (dCS); objek eksotik pengganti (<em>black hole mimickers</em> seperti bintang boson dan <em>gravastar</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter deviasi kuadrupol massa: $\delta M_2 = M_2 - (-J^2/M)$; nilai $\delta M_2 = 0$ tepat untuk Kerr murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji fenomenologis: (1) masukkan metrik berparameter $(\alpha_{13}, \alpha_{22}, \epsilon_3)$ ke prediksi bayangan EHT, garis Fe K$\alpha$, atau QNM; (2) cocokkan dengan data observasi; (3) periksa apakah nilai nol (Kerr) selalu tercakup dalam kontur kepercayaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengamatan <em>ringdown</em> LIGO/Virgo dan diameter bayangan Sgr A*/M87* saat ini konsisten dengan parameter deviasi bernilai nol dalam batas galat pengukuran. Latihan: Mengapa pengujian $\delta M_2$ menggunakan bayangan EHT saja sering kali terdegenerasi dengan variasi massa dan jarak?</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam persamaan aksi penuh EdGB, Horndeski, atau teori <em>massive gravity</em>.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas teorema <em>no-hair</em> (Bab 12) dan uji observasional (Bab 17) ke agenda riset masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap metrik parametrik Johannsen–Psaltis merupakan solusi eksak dari suatu teori aksi gravitasi tertentu; ia adalah kerangka uji fenomenologis agnostik.</p>
  <p><strong>Sumber:</strong> Johannsen (2013), Phys. Rev. D 88, 044002; Cardoso & Pani (2019), Living Rev. Relativ. 22, 4.</p>
  </details>
  <details>
  <summary><h3>C. Agenda riset terbuka: LISA, Einstein Telescope, dan ngEHT</h3></summary>
  <p><strong>Catatan:</strong> Memetakan eksperimen generasi berikutnya yang akan menguji metrik Kerr pada rezim medan sangat kuat dengan presisi beberapa orde lebih baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan masing-masing fasilitas masa depan dengan besaran spesifik ruang-waktu Kerr yang paling tajam diujinya.</p>
  <h4>Poin bahasan</h4><p>LISA (gelombang gravitasi ruang angkasa untuk EMRI dan pemetaan multipol $M_2, S_3$ hingga akurasi $\lt 1\%$); Einstein Telescope / Cosmic Explorer (SNR <em>ringdown</em> $\gt 100$ untuk uji QNM banyak nada); ngEHT / VLBI ruang angkasa (resolusi cincin foton orde $n = 1$ dan polarisasi dekat horizon).</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi pengukuran parameter <em>no-hair</em> melalui EMRI (Ryan 1995): $\Delta (M_2/M^3) \sim 10^{-3}\text{--}10^{-4}$ untuk SNR $\sim 100$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan target uji: (1) LISA memetakan geometri luar Kerr melalui orbit jangka panjang; (2) ET/CE menguji spektrum osilasi horizon dan ketiadaan <em>echoes</em> pasca-<em>ringdown</em>; (3) ngEHT memisahkan bayangan geometris dari emisi plasma variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran rasio <em>ringdown</em> pada detektor generasi ketiga dapat langsung membedakan lubang hitam Kerr sejati dari bintang boson atau objek berpermukaan padat (<em>membrane echo</em>). Latihan: Mengapa sistem EMRI sangat ideal untuk menguji teorema <em>no-hair</em> dibandingkan penggabungan bermassa sama?</p>
  <h4>Batas Cakupan</h4><p>Jadwal peluncuran wahana ruang angkasa dapat berubah dan merujuk pada dokumen misi ESA/NASA mutakhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori eksak Buku 54 dengan garis depan observasi astrofisika dekade 2030-an.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penemuan awal GW150914 atau citra EHT 2022 sudah menutup seluruh uji relativitas umum medan kuat.</p>
  <p><strong>Sumber:</strong> Berti et al. (2015), Class. Quantum Grav. 32, 243001; Amaro-Seoane et al. (2017), LISA Proposal.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa salah tafsir konseptual utama solusi Kerr</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan perbaikan tegas atas sembilan kekeliruan paling sering muncul saat mempelajari lubang hitam berotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali dan membetulkan miskonsepsi klasik terkait horizon, ergosfer, singularitas cincin, CTC, batas Thorne, dan radiasi Hawking.</p>
  <h4>Poin bahasan</h4><p>Sembilan pasangan miskonsepsi versus koreksi: (1) stasioner vs statis; (2) ergosfer vs horizon peristiwa; (3) $a_* \le 1$ untuk planet vs lubang hitam; (4) rotasi memperbesar $r_+$ vs memperkecil; (5) energi negatif melanggar SR lokal vs hanya energi Killing asimptotik; (6) batas Thorne hukum GR vs astrofisika akresi tipis; (7) <em>no-hair</em> melarang medan magnet luar vs vakum; (8) singularitas cincin pasti tertabrak vs bisa dihindari secara vakum namun terhalang SCC; (9) spin tinggi memanaskan $T_H$ vs mendinginkannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel diagnostik cepat dua kolom: pernyataan salah (gejala konseptual) dan koreksi matematis/fisis disertai rujukan bab asal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi mandiri: setiap kali menjumpai klaim populer tentang lubang hitam berputar, periksa apakah ia berlaku di $r_+$, $r_E$, $r_{\mathrm{ISCO}}$, atau $r_-$, serta apakah ia memakai asumsi vakum ideal atau astrofisika plasma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Klaim 'Ergosfer adalah tempat tidak ada yang bisa keluar' dikoreksi dengan rujukan Bab 4A: batas satu arah ada di $r_+$, bukan di $r_E(\theta)$. Latihan: Identifikasi mana dari sembilan miskonsepsi di atas yang paling sering muncul pada artikel berita sains populer dan susun koreksi dua kalimatnya.</p>
  <h4>Batas Cakupan</h4><p>Daftar difokuskan pada konsep solusi Kerr; miskonsepsi kosmologi atau relativitas khusus umum berada di Buku 36 dan Buku 48.</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali seluruh label `Kesalahan umum` dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ambiguitas istilah 'permukaan lubang hitam' tanpa membedakan $r_+$, $r_E$, $r_{\mathrm{ISCO}}$, dan $r_{\mathrm{ph}}$.</p>
  <p><strong>Sumber:</strong> Wald (1984), General Relativity, Bab 12; Carroll (2004), Spacetime and Geometry, Bab 6.6.</p>
  </details>
  <details>
  <summary><h3>E. Penghubung menuju Buku 55 dan proyek lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 54 dengan menjelaskan keterkaitan materi rotasi medan kuat terhadap studi kasus uji lapangan dan langit pada buku penutup rumpun (Buku 55).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum kontribusi unik Buku 54 dan mengidentifikasi pertanyaan uji eksperimental apa saja yang dilanjutkan di Buku 55.</p>
  <h4>Poin bahasan</h4><p>Ringkasan jejak belajar Buku 48 $\to$ 54; transisi ke Buku 55 (<em>Studi Kasus Relativitas: Uji Teori di Lapangan dan di Langit</em>) yang memadukan uji sistem tata surya, GPS, pulsar ganda, lensa gravitasi, gelombang gravitasi, dan <em>frame dragging</em> dalam satu kerangka uji eksperimental lintas skala.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta lintas buku rumpun `Relativitas Umum dan Gravitasi` (Buku 48–55) serta rujukan silang ke rumpun `Lubang Hitam dan Bintang Neutron` (Buku 45–47).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa kesiapan menuju Buku 55: (1) menguasai perbedaan $r_+, r_-, r_E$; (2) mampu menghitung efek <em>frame dragging</em> medan lemah (GP-B) dan kuat ($\Omega_H$, ISCO); (3) memahami batas $a_* = 0{,}998$ dan cara pengukuran spin observasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di Buku 55, hasil GP-B (Bab 5) dan <em>ringdown</em> LIGO (Bab 17D) dibandingkan berdampingan dengan uji presesi Merkurius (Buku 52) dan pembelokan cahaya (Buku 51). Latihan: Buat satu diagram alir (dalam catatan belajar) yang menghubungkan metrik Kerr ke lima uji eksperimental utamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang studi kasus pulsar ganda Hulse–Taylor maupun uji kesetaraan lemah MICROSCOPE milik Buku 55.</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Blueprint Buku 54 dalam kurikulum rumpun `Relativitas Umum dan Gravitasi`.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Buku 54 menggantikan kebutuhan Buku 55; Buku 54 berfokus pada struktur teoretis dan dinamika solusi Kerr, bukan protokol uji komparatif seluruh relativitas umum.</p>
  <p><strong>Sumber:</strong> Will (2014), Living Rev. Relativ. 17, 4; Misner, Thorne & Wheeler (1973), Gravitation, Bab 33 & 40.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
  <li>Abbott, B. P. et al. (2016). Observation of Gravitational Waves from a Binary Black Hole Merger. <em>Physical Review Letters</em>, 116, 061102.</li>
  <li>Abramowicz, M. A. &amp; Kluźniak, W. (2001). A precise determination of angular momentum in the black hole candidate GRO J1655-40. <em>Astronomy &amp; Astrophysics</em>, 374, L19–L20.</li>
  <li>Almheiri, A., Marolf, D., Polchinski, J. &amp; Sully, J. (2013). Black holes: complementarity or firewalls? <em>JHEP</em>, 02 (2013) 062.</li>
  <li>Amaro-Seoane, P. et al. (2017). Laser Interferometer Space Antenna (LISA Proposal). arXiv:1702.00786.</li>
  <li>Arvanitaki, A. &amp; Dubovsky, S. (2011). Exploring the string axiverse with precision black hole physics. <em>Physical Review D</em>, 83, 044026.</li>
  <li>Bambi, C. (2017). Testing black hole candidates with electromagnetic radiation. <em>Reviews of Modern Physics</em>, 89, 025001.</li>
  <li>Bañados, M., Silk, J. &amp; West, S. M. (2009). Kerr Black Holes as Particle Accelerators to Arbitrarily High Energy. <em>Physical Review Letters</em>, 103, 111102.</li>
  <li>Bardeen, J. M. (1968). Non-singular general-relativistic gravitational collapse. <em>Proceedings of GR5</em>, Tbilisi.</li>
  <li>Bardeen, J. M. (1970). Kerr Metric Black Holes. <em>Nature</em>, 226, 64–65, doi:10.1038/226064a0.</li>
  <li>Bardeen, J. M. (1973). Timelike and null geodesics in the Kerr metric. Dalam C. DeWitt &amp; B. S. DeWitt (Ed.), <em>Black Holes (Les Houches 1972)</em>.</li>
  <li>Bardeen, J. M., Carter, B. &amp; Hawking, S. W. (1973). The four laws of black hole mechanics. <em>Communications in Mathematical Physics</em>, 31, 161–170.</li>
  <li>Bardeen, J. M. &amp; Horowitz, G. T. (1999). Extreme Kerr throat geometry: A vacuum analog of AdS2 x S2. <em>Physical Review D</em>, 60, 104030.</li>
  <li>Bardeen, J. M. &amp; Petterson, J. A. (1975). The Lense–Thirring Effect and Accretion Disks around Kerr Black Holes. <em>Astrophysical Journal</em>, 195, L65–L67.</li>
  <li>Bardeen, J. M., Press, W. H. &amp; Teukolsky, S. A. (1972). Rotating Black Holes: Locally Nonrotating Frames, Energy Extraction, and Scalar Synchrotron Radiation. <em>Astrophysical Journal</em>, 178, 347–369, doi:10.1086/151796.</li>
  <li>Bekenstein, J. D. (1973). Black Holes and Entropy. <em>Physical Review D</em>, 7, 2333–2346.</li>
  <li>Bekenstein, J. D. (1974). Generalized second law of thermodynamics in black-hole physics. <em>Physical Review D</em>, 9, 3292–3300.</li>
  <li>Berti, E., Cardoso, V. &amp; Will, C. M. (2006). On gravitational-wave spectroscopy of massive black holes with the space interferometer LISA. <em>Physical Review D</em>, 73, 064030.</li>
  <li>Berti, E. et al. (2015). Testing general relativity with present and future astrophysical observations. <em>Classical and Quantum Gravity</em>, 32, 243001.</li>
  <li>Blandford, R. D. &amp; Payne, D. G. (1982). Hydromagnetic flows from accretion discs and the production of radio jets. <em>MNRAS</em>, 199, 883–903.</li>
  <li>Blandford, R. D. &amp; Znajek, R. L. (1977). Electromagnetic extraction of energy from Kerr black holes. <em>MNRAS</em>, 179, 433–456, doi:10.1093/mnras/179.3.433.</li>
  <li>Boyer, R. H. &amp; Lindquist, R. W. (1967). Maximal Analytic Extension of the Kerr Metric. <em>Journal of Mathematical Physics</em>, 8, 265–281, doi:10.1063/1.1705193.</li>
  <li>Bozza, V. (2003). Quasiequatorial gravitational lensing by spinning black holes in the strong field limit. <em>Physical Review D</em>, 67, 103006.</li>
  <li>Brito, R., Cardoso, V. &amp; Pani, P. (2020). <em>Superradiance: New Frontiers in Black Hole Physics</em>. Lecture Notes in Physics 971, Springer.</li>
  <li>Cardoso, V. &amp; Pani, P. (2019). Testing the nature of dark compact objects: a status report. <em>Living Reviews in Relativity</em>, 22, 4.</li>
  <li>Carroll, S. M. (2004). <em>Spacetime and Geometry: An Introduction to General Relativity</em>. Addison-Wesley.</li>
  <li>Carter, B. (1966). Complete Analytic Extension of the Symmetry Axis of Kerr's Solution of Einstein's Equations. <em>Physical Review</em>, 141, 1242–1247.</li>
  <li>Carter, B. (1968). Global Structure of the Kerr Family of Gravitational Fields. <em>Physical Review</em>, 174, 1559–1571.</li>
  <li>Carter, B. (1971). Axisymmetric Black Hole Has Only Two Degrees of Freedom. <em>Physical Review Letters</em>, 26, 331–332.</li>
  <li>Chandrasekhar, S. (1983). <em>The Mathematical Theory of Black Holes</em>. Oxford University Press.</li>
  <li>Christodoulou, D. (1970). Reversible and Irreversible Transformations in Black-Hole Physics. <em>Physical Review Letters</em>, 25, 1596–1597.</li>
  <li>Christodoulou, D. &amp; Ruffini, R. (1971). Reversible Transformations of a Charged Black Hole. <em>Physical Review D</em>, 4, 3552–3555.</li>
  <li>Chruściel, P. T., Lopes Costa, J. &amp; Heusler, M. (2012). Stationary Black Holes: Uniqueness and Beyond. <em>Living Reviews in Relativity</em>, 15, 7, https://arxiv.org/abs/1205.6112.</li>
  <li>Ciufolini, I. &amp; Pavlis, E. C. (2004). A confirmation of the general relativistic prediction of the Lense–Thirring effect. <em>Nature</em>, 431, 958–960.</li>
  <li>Ciufolini, I. et al. (2016). A test of general relativity using the LARES and LAGEOS satellites and a GRACE Earth gravity model. <em>European Physical Journal C</em>, 76, 120.</li>
  <li>Cunningham, C. T. (1975). The effects of redshifts and focusing on the spectrum of an accretion disk around a Kerr black hole. <em>Astrophysical Journal</em>, 202, 788–802.</li>
  <li>Dafermos, M. &amp; Luk, J. (2017). The interior of dynamical vacuum black holes I: The C0-stability of the Kerr Cauchy horizon. arXiv:1710.01722.</li>
  <li>Davies, P. C. W. (1977). The thermodynamic theory of black holes. <em>Proceedings of the Royal Society of London A</em>, 353, 499–521.</li>
  <li>Drasco, S. &amp; Hughes, S. A. (2004). Rotating black hole orbit functionals in the frequency domain. <em>Physical Review D</em>, 69, 044015.</li>
  <li>Eardley, D. M. (1974). Death of White Holes in the Early Universe. <em>Physical Review Letters</em>, 33, 442–444.</li>
  <li>Einstein, A. &amp; Rosen, N. (1935). The Particle Problem in the General Theory of Relativity. <em>Physical Review</em>, 48, 73–77.</li>
  <li>Emparan, R. &amp; Reall, H. S. (2002). A Rotating Black Ring Solution in Five Dimensions. <em>Physical Review Letters</em>, 88, 101101.</li>
  <li>Event Horizon Telescope Collaboration (2022). First Sagittarius A* Event Horizon Telescope Results. I. <em>ApJL</em>, 930, L12.</li>
  <li>Everitt, C. W. F. et al. (2011). Gravity Probe B: Final Results of a Space Experiment to Test General Relativity. <em>Physical Review Letters</em>, 106, 221101, doi:10.1103/PhysRevLett.106.221101.</li>
  <li>Everitt, C. W. F. et al. (2015). The Gravity Probe B test of general relativity. <em>Classical and Quantum Gravity</em>, 32, 224001.</li>
  <li>Fabian, A. C. et al. (1989). X-ray fluorescence from the inner disc in Cygnus X-1. <em>MNRAS</em>, 238, 729–736.</li>
  <li>Fuller, R. W. &amp; Wheeler, J. A. (1962). Causality and Multiply Connected Space-Time. <em>Physical Review</em>, 128, 919–929.</li>
  <li>Gammie, C. F., Shapiro, S. L. &amp; McKinney, J. C. (2004). Black Hole Spin Evolution. <em>Astrophysical Journal</em>, 602, 312–319.</li>
  <li>Gibbons, G. W. (1975). Vacuum polarization and the spontaneous loss of charge by black holes. <em>Communications in Mathematical Physics</em>, 44, 245–264.</li>
  <li>Hawking, S. W. (1975). Particle creation by black holes. <em>Communications in Mathematical Physics</em>, 43, 199–220, doi:10.1007/BF02345020.</li>
  <li>Hawking, S. W. (1992). Chronology protection conjecture. <em>Physical Review D</em>, 46, 603–611, doi:10.1103/PhysRevD.46.603.</li>
  <li>Hawking, S. W. &amp; Ellis, G. F. R. (1973). <em>The Large Scale Structure of Space-Time</em>. Cambridge University Press.</li>
  <li>Hawking, S. W. &amp; Penrose, R. (1970). The Singularities of Gravitational Collapse and Cosmology. <em>Proc. R. Soc. Lond. A</em>, 314, 529–548.</li>
  <li>Hawking, S. W., Perry, M. J. &amp; Strominger, A. (2016). Soft Hair on Black Holes. <em>Physical Review Letters</em>, 116, 231301.</li>
  <li>Isi, M. et al. (2019). Testing the No-Hair Theorem with GW150914. <em>Physical Review Letters</em>, 123, 111102.</li>
  <li>Johannsen, T. (2013). Regular black hole metric with three constants of motion. <em>Physical Review D</em>, 88, 044002.</li>
  <li>Johannsen, T. &amp; Psaltis, D. (2010). Testing the No-Hair Theorem with Observations in the Electromagnetic Spectrum. II. Black-Hole Images. <em>Astrophysical Journal</em>, 718, 446–454.</li>
  <li>Kerr, R. P. (1963). Gravitational Field of a Spinning Mass as an Example of Algebraically Special Metrics. <em>Physical Review Letters</em>, 11, 237–238, doi:10.1103/PhysRevLett.11.237.</li>
  <li>Klainerman, S. &amp; Szeftel, J. (2023). Kerr stability for small angular momentum. <em>Communications on Pure and Applied Mathematics</em>, 76, 1126–1240.</li>
  <li>Lense, J. &amp; Thirring, H. (1918). Über den Einfluss der Eigenrotation der Zentralkörper auf die Bewegung der Planeten und Monde nach der Einsteinschen Gravitationstheorie. <em>Physikalische Zeitschrift</em>, 19, 156–163.</li>
  <li>Luminet, J.-P. (1979). Image of a spherical black hole with thin accretion disk. <em>Astronomy &amp; Astrophysics</em>, 75, 228–235.</li>
  <li>McClintock, J. E., Narayan, R. &amp; Steiner, J. F. (2014). Black Hole Spin via Continuum Fitting and the Role of Spin in Powering Transient Jets. <em>Space Science Reviews</em>, 183, 295–322.</li>
  <li>McKinney, J. C., Tchekhovskoy, A. &amp; Blandford, R. D. (2012). General relativistic magnetohydrodynamic simulations of magnetically choked accretion flows around black holes. <em>MNRAS</em>, 423, 3083–3117.</li>
  <li>Miller-Jones, J. C. A. et al. (2021). Cygnus X-1 contains a 21-solar mass black hole—Implications for massive star winds. <em>Science</em>, 371, 1046–1049.</li>
  <li>Mino, Y. (2003). Perturbative approach to an orbital evolution around a supermassive black hole. <em>Physical Review D</em>, 67, 084027.</li>
  <li>Misner, C. W., Thorne, K. S. &amp; Wheeler, J. A. (1973). <em>Gravitation</em>. W. H. Freeman.</li>
  <li>Morris, M. S. &amp; Thorne, K. S. (1988). Wormholes in spacetime and their use for interstellar travel. <em>American Journal of Physics</em>, 56, 395–412, doi:10.1119/1.15620.</li>
  <li>Narayan, R. et al. (2022). Jets from magnetically arrested hot accretion flows: geometry, power, and black hole spin-down. <em>MNRAS</em>, 511, 3795–3813.</li>
  <li>Newman, E. T. (2002). Classical, geometric origin of magnetic moments, spin-angular momentum, and the Dirac gyromagnetic ratio. <em>Physical Review D</em>, 65, 104005.</li>
  <li>Newman, E. T. et al. (1965). Metric of a Rotating, Charged Mass. <em>Journal of Mathematical Physics</em>, 6, 918–919.</li>
  <li>Okazaki, A. T., Kato, S. &amp; Fukue, J. (1987). Global trapped oscillations of relativistic accretion disks. <em>PASJ</em>, 39, 457–473.</li>
  <li>Page, D. N. (1976). Particle emission rates from a black hole. II. Massless particles from a rotating hole. <em>Physical Review D</em>, 14, 3260–3273.</li>
  <li>Page, D. N. (1993). Information in black hole radiation. <em>Physical Review Letters</em>, 71, 3743–3746.</li>
  <li>Page, D. N. &amp; Thorne, K. S. (1974). Disk-Accretion onto a Black Hole. I. Time-Averaged Structure of Accretion Disk. <em>Astrophysical Journal</em>, 191, 499–506.</li>
  <li>Penrose, R. (1964). Conformal treatment of infinity. Dalam <em>Relativity, Groups and Topology</em>, Gordon and Breach.</li>
  <li>Penrose, R. (1965). Gravitational Collapse and Space-Time Singularities. <em>Physical Review Letters</em>, 14, 57–59, doi:10.1103/PhysRevLett.14.57.</li>
  <li>Penrose, R. (1969). Gravitational Collapse: The Role of General Relativity. <em>Rivista del Nuovo Cimento</em>, 1, 252–276.</li>
  <li>Penrose, R. &amp; Floyd, R. M. (1971). Extraction of Rotational Energy from a Black Hole. <em>Nature Physical Science</em>, 229, 177–179.</li>
  <li>Poisson, E. &amp; Israel, W. (1990). Internal structure of black holes. <em>Physical Review D</em>, 41, 1796–1809.</li>
  <li>Press, W. H. &amp; Teukolsky, S. A. (1972). Floating Orbits, Superradiant Scattering and the Black-hole Bomb. <em>Nature</em>, 238, 211–212.</li>
  <li>Ransom, R. R. et al. (2011). VLBI Astrometry of the Gravity Probe B Guide Star IM Pegasi. <em>Astrophysical Journal</em>, 734, L36.</li>
  <li>Raychaudhuri, A. (1955). Relativistic Cosmology. I. <em>Physical Review</em>, 98, 1123–1126.</li>
  <li>Reynolds, C. S. (2021). Observational Constraints on Black Hole Spin. <em>Annual Review of Astronomy and Astrophysics</em>, 59, 117–154.</li>
  <li>Rezzolla, L. et al. (2008). On the Final Spin from the Coalescence of Two Black Holes. <em>Astrophysical Journal</em>, 674, L29–L32.</li>
  <li>Robinson, D. C. (1975). Uniqueness of the Kerr Black Hole. <em>Physical Review Letters</em>, 34, 905–906.</li>
  <li>Senovilla, J. M. M. &amp; Garfinkle, D. (2015). The 1965 Penrose singularity theorem. <em>Classical and Quantum Gravity</em>, 32, 124008, https://arxiv.org/pdf/1410.5226.</li>
  <li>Sereno, M. &amp; De Luca, F. (2006). Analytical Kerr black hole lensing in the weak deflection limit. <em>Physical Review D</em>, 74, 123009.</li>
  <li>Smarr, L. (1973). Mass Formula for Kerr Black Holes. <em>Physical Review Letters</em>, 30, 71–73.</li>
  <li>Sorce, J. &amp; Wald, R. M. (2017). Gedanken experiments to destroy a black hole. II. Kerr–Newman black holes cannot be overcharged or overspun. <em>Physical Review D</em>, 96, 104014.</li>
  <li>Starobinsky, A. A. (1973). Amplification of waves during reflection from a rotating 'black hole'. <em>Soviet Physics JETP</em>, 37, 28–32.</li>
  <li>Stella, L. &amp; Vietri, M. (1998). Lense–Thirring Precession and Quasi-periodic Oscillations in Low-Mass X-Ray Binaries. <em>Astrophysical Journal</em>, 492, L59–L62.</li>
  <li>Tchekhovskoy, A., Narayan, R. &amp; McKinney, J. C. (2011). Efficient generation of jets from magnetically arrested accretion on a rapidly spinning black hole. <em>MNRAS</em>, 418, L79–L83.</li>
  <li>Teo, E. (2003). Spherical Photon Orbits Around a Kerr Black Hole. <em>General Relativity and Gravitation</em>, 35, 1909–1926.</li>
  <li>Teukolsky, S. A. (1973). Perturbations of a Rotating Black Hole. I. Fundamental Equations for Gravitational, Electromagnetic, and Neutrino-Field Perturbations. <em>Astrophysical Journal</em>, 185, 635–647, doi:10.1086/152444.</li>
  <li>Teukolsky, S. A. &amp; Press, W. H. (1974). Perturbations of a Rotating Black Hole. III. Interaction of the Hole with Gravitational and Electromagnetic Radiation. <em>Astrophysical Journal</em>, 193, 443–461.</li>
  <li>Thorne, K. S. (1974). Disk-Accretion onto a Black Hole. II. Evolution of the Hole. <em>Astrophysical Journal</em>, 191, 507–519, doi:10.1086/152991.</li>
  <li>Thorne, K. S., Price, R. H. &amp; MacDonald, D. A. (1986). <em>Black Holes: The Membrane Paradigm</em>. Yale University Press.</li>
  <li>Wagh, S. M., Dhurandhar, S. V. &amp; Dadhich, N. (1985). Revival of the Penrose process for astrophysical applications. <em>Astrophysical Journal</em>, 290, 12–14.</li>
  <li>Wald, R. M. (1974). Black hole in a uniform magnetic field. <em>Physical Review D</em>, 10, 1680–1685.</li>
  <li>Wald, R. M. (1974). Energy limits on the Penrose process. <em>Astrophysical Journal</em>, 191, 231–233.</li>
  <li>Wald, R. M. (1974). Gedanken experiments to destroy a black hole. <em>Annals of Physics</em>, 82, 548–556.</li>
  <li>Wald, R. M. (1984). <em>General Relativity</em>. University of Chicago Press.</li>
  <li>Walker, M. &amp; Penrose, R. (1970). On quadratic first integrals of the geodesic equations for type {22} spacetimes. <em>Communications in Mathematical Physics</em>, 18, 265–274.</li>
  <li>Whiting, B. F. (1989). Mode stability of the Kerr black hole. <em>Journal of Mathematical Physics</em>, 30, 1301–1305.</li>
  <li>Wilkins, D. C. (1972). Bound Geodesics in the Kerr Metric. <em>Physical Review D</em>, 5, 814–822.</li>
  <li>Will, C. M. (2014). The Confrontation between General Relativity and Experiment. <em>Living Reviews in Relativity</em>, 17, 4, doi:10.12942/lrr-2014-4.</li>
  <li>Zel'dovich, Ya. B. (1971). Generation of Waves by a Rotating Body. <em>JETP Letters</em>, 14, 180–181.</li>
</ol>
