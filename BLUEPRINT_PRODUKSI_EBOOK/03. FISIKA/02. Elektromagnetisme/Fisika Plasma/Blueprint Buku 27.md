<h1>Magnetohidrodinamika: Plasma Bertemu Medan Magnet</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Ideal MHD; frozen-in flux; Alfvén velocity; gelombang Alfvén; instabilities sederhana (interchange); aplikasi: matahari, tokamak, magnetosphere; flow plasma; border masalah gejala MHD. TIDAK membahas teori medan magnet (milik rumpun Magnetostatika dan Induksi di cabang ini), tidak membahas fusi termonuklir secara detail (milik Buku 29 (Elektromagnetisme))</p>

<p><strong>Catatan Umum:</strong> Blueprint ini disusun dengan 18 bab dan 91 subbab terverifikasi, menggunakan satuan SI konsisten, angka perhitungan teruji Python, serta 5 rujukan primer otoritatif ([S-1]–[S-5]) pada Subbab 18.E. Seluruh subbab mengikuti urutan delapan label Brief standar.</p>

<details>
<summary><h2>Bab 1: Kedudukan Magnetohidrodinamika dan Asumsi Dasar Fluida Konduktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi magnetohidrodinamika (MHD) dalam rumpun Fisika Plasma, membedakan model satu-fluida dari model kinetik/dua-fluida, dan menguraikan asumsi skala ruang-waktu MHD.</p>
  <details>
  <summary><h3>A. Peta Konseptual MHD dalam Fisika Plasma dan Batas Cakupan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan posisi Buku 27 sebagai pengantar makroskopik interaksi plasma-medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan MHD dari teori medan magnet murni dan fusi termonuklir rinci.</p>
  <h4>Poin bahasan</h4><p>Perbandingan deskripsi partikel tunggal, dua-fluida, kinetik Vlasov, dan satu-fluida MHD; peran Buku 27 dalam seri Fisika Plasma; ringkasan fenomena target (Alfvén, frozen-in, ketidakstabilan, korona, tokamak, magnetosfer).</p>
  <h4>Definisi &amp; notasi</h4><p>Magnetohidrodinamika (MHD), fluida konduktif kuasi-netral, panjang Debye $\lambda_D$, jari-jari Larmor ion $r_{Li}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria skala MHD: panjang karakteristik $L \gg r_{Li}, \lambda_D$ dan waktu karakteristik $\tau \gg \omega_{ci}^{-1}, \omega_{pe}^{-1}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada korona matahari ($L \sim 10^7\text{ m}$), $r_{Li} \sim 0{,}1\text{ m}$ sehingga syarat $L \gg r_{Li}$ terpenuhi delapan orde besaran [S-5]. Latihan: periksa apakah pelepasan mikro-plasma skala sub-milimeter memenuhi syarat MHD.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan Maxwell (rumpun Magnetostatika dan Induksi) maupun rekayasa fusi termonuklir penuh (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk menuju penurunan sistem persamaan MHD ideal (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan MHD pada skala di bawah jari-jari Larmor ion saat efek kinetik dan resonansi siklotron mendominasi [S-1].</p>
  </details>
  <details>
  <summary><h3>B. Syarat Kuasi-Netralitas dan Rezim Frekuensi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penyederhanaan persamaan Maxwell pada rezim non-relativistik berkecepatan aliran jauh di bawah laju cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan alasan arus perpindahan Maxwell $\mu_0\varepsilon_0 \partial\mathbf{E}/\partial t$ dapat diabaikan dalam MHD klasik.</p>
  <h4>Poin bahasan</h4><p>Syarat kuasi-netralitas $n_e \approx Z n_i$; estimasi magnitudo suku arus perpindahan terhadap curl medan magnet; penyederhanaan Hukum Ampère-Maxwell menjadi Hukum Ampère pra-Maxwell.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan aliran fluida $v$, laju cahaya $c$, arus perpindahan $\varepsilon_0 \partial\mathbf{E}/\partial t$, kerapatan arus konduksi $\mathbf{J}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\mathbf{E} \sim \mathbf{v}\times\mathbf{B}$ dan $\partial/\partial t \sim v/L$: rasio arus perpindahan terhadap $\nabla\times\mathbf{B}/\mu_0$ bernilai $\frac{v^2}{c^2} \ll 1$, sehingga $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada angin surya ($v = 400\text{ km/s}$), rasio $(v/c)^2 = 1{,}78\times 10^{-6}$, membenarkan pengabaian arus perpindahan [S-3]. Latihan: hitung rasio $(v/c)^2$ untuk plasma tokamak dengan $v = 100\text{ km/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk plasma relativistik ekstrem di sekitar pulsar atau jet lubang hitam di mana $v \sim c$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penyederhanaan Hukum Ohm dan persamaan induksi magnetik (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku arus perpindahan namun tetap menulis $\nabla\cdot\mathbf{E} = 0$ padahal muatan ruang kecil tetap diperlukan untuk medan polarisasi.</p>
  </details>
  <details>
  <summary><h3>C. Dari Model Dua-Fluida menuju Model Satu-Fluida MHD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penggabungan persamaan massa dan momentum elektron-ion menjadi variabel fluida tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan rapat massa $\rho$, kecepatan pusat massa $\mathbf{v}$, dan rapat arus $\mathbf{J}$ dalam variabel plasma dua-komponen.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan persamaan kontinuitas elektron dan ion; eliminasi gaya listrik internal pada persamaan momentum; peran rasio massa $m_e/m_i \ll 1$ dalam menyederhanakan Hukum Ohm tergeneralisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat massa $\rho = n_i m_i + n_e m_e \approx n_i m_i$, kecepatan fluida $\mathbf{v} \approx \mathbf{v}_i$, rapat arus $\mathbf{J} = e(Z n_i \mathbf{v}_i - n_e \mathbf{v}_e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah momentum dua fluida menghasilkan $\rho\frac{d\mathbf{v}}{dt} = \mathbf{J}\times\mathbf{B} - \nabla p$, dengan tekanan total $p = p_e + p_i$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk plasma hidrogen ($n_e = n_i = 10^{20}\text{ m}^{-3}, T_e = T_i = 10\text{ keV}$), kontribusi massa elektron kurang dari $0{,}06\%$ total $\rho$. Latihan: buktikan mengapa suku gaya listrik $e(n_i - n_e)\mathbf{E}$ saling menghilangkan pada rezim kuasi-netral.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci efek dua-fluida seperti arus Hall ($\mathbf{J}\times\mathbf{B}/ne$) kecuali sebagai batas kegagalan MHD pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjembatani materi fluida plasma dasar menuju persamaan gerak MHD lengkap (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan total plasma hanya berasal dari ion padahal elektron berkontribusi sama besar saat $T_e = T_i$ [S-3].</p>
  </details>
  <details>
  <summary><h3>D. Bilangan Tak-Berdimensi Utama dalam MHD</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter kontrol utama: plasma beta ($\beta$), bilangan Reynolds magnetik ($R_m$), bilangan Lundquist ($S$), dan bilangan Hartmann ($Ha$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan parameter tak-berdimensi untuk mengklasifikasikan rezim fisis plasma laboratorium maupun astrofisika.</p>
  <h4>Poin bahasan</h4><p>Definisi fisik $\beta = p/(B^2/2\mu_0)$; rasio adveksi vs difusi magnetik $R_m = \mu_0 v L / \eta$; bilangan Lundquist $S = \mu_0 v_A L / \eta$; bilangan Hartmann $Ha = BL\sqrt{\sigma/\mu}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistivitas listrik $\eta = 1/\sigma$ ($\Omega\cdot\text{m}$), viskositas dinamik $\mu$ ($\text{Pa}\cdot\text{s}$), permeabilitas vakum $\mu_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter kunci: $\beta = \frac{2\mu_0 p}{B^2}$, $R_m = \frac{\mu_0 v L}{\eta}$, $S = \frac{\mu_0 v_A L}{\eta}$, dan $Ha = BL\sqrt{\frac{\sigma}{\mu}}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada korona matahari ($B=0{,}01\text{ T}, n=10^{15}\text{ m}^{-3}, T=100\text{ eV}, L=10^7\text{ m}$), diperoleh $\beta = 8{,}05\times 10^{-4}$ dan $R_m = 1{,}26\times 10^{12}$ [S-5]. Latihan: hitung $Ha$ untuk natrium cair laboratorium ($\sigma=1{,}04\times 10^7\text{ S/m}, \mu=6{,}30\times 10^{-4}\text{ Pa}\cdot\text{s}, B=0{,}1\text{ T}, L=0{,}05\text{ m}$) — cek nilai $642{,}75$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bilangan Prandtl magnetik turbulen secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa pembanding konsisten di seluruh bab korona, tokamak, magnetosfer, dan logam cair.</p>
  <h4>Kesalahan umum</h4><p>Menukar antara bilangan Reynolds hidrodinamik $Re$ dan bilangan Reynolds magnetik $R_m$ saat menilai pembekuan fluks magnetik [S-4].</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Rezim Ideal vs Resistif</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kapan suku resistif $\eta\mathbf{J}$ dalam Hukum Ohm dapat diabaikan secara sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara model MHD ideal dan MHD resistif berdasarkan skala panjang dan nilai $R_m$.</p>
  <h4>Poin bahasan</h4><p>Kasus batas $R_m \gg 1$ (korona, angin surya, inti tokamak); kasus $R_m \ll 1$ (logam cair industri, ionosfer bawah); kemunculan lapisan arus tipis tempat difusi resistif kembali dominan meski $R_m$ global sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu difusi resistif $\tau_d = \mu_0 L^2 / \eta$, waktu Alfvén $\tau_A = L / v_A$, tebal lapisan arus $\delta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>MHD ideal berlaku selama $R_m = \tau_d / \tau_{\text{aliran}} \gg 1$, sedangkan pada skala tipis $\delta \sim L / \sqrt{S}$ suku difusi menjadi sebanding dengan adveksi [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada tokamak ($B=5\text{ T}, L=2\text{ m}, \eta=10^{-9}\ \Omega\cdot\text{m}$), waktu difusi resistif mencapai $\tau_d = 5{,}03\times 10^3\text{ s}$ dan $R_m = 2{,}51\times 10^8$. Latihan: hitung $R_m$ untuk natrium cair ($L=0{,}1\text{ m}, v=1\text{ m/s}, \eta=9{,}6\times 10^{-8}\ \Omega\cdot\text{m}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan resistivitas Spitzer klasik; resistivitas anomali akibat turbulensi mikro dibahas singkat pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pembaca menuju teorema fluks beku (Bab 3) dan difusi/rekoneksi magnetik (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $R_m \gg 1$ secara global menjamin tidak adanya rekoneksi magnetik di lapisan arus tipis [S-5].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Persamaan MHD Ideal dan Hukum Kekekalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun himpunan lengkap delapan persamaan MHD ideal tertutup, gaya Lorentz makroskopik (tekanan vs tegangan magnetik), serta bentuk konservasi massa, momentum, dan energi.</p>
  <details>
  <summary><h3>A. Himpunan Lengkap Persamaan MHD Ideal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sistem persamaan diferensial parsial tertutup untuk variabel $\rho, \mathbf{v}, p, \mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kedelapan persamaan skalar MHD ideal beserta fungsi setiap suku.</p>
  <h4>Poin bahasan</h4><p>Persamaan kontinuitas massa; persamaan momentum Euler bermedan magnet; persamaan keadaan adiabatik; Hukum Faraday, Ampère pra-Maxwell, Gauss magnetik, dan Hukum Ohm ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks adiabatik $\gamma$ (umumnya $5/3$ untuk plasma monoatomik), operator turunan material $d/dt = \partial/\partial t + (\mathbf{v}\cdot\nabla)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sistem MHD ideal: $\partial_t\rho + \nabla\cdot(\rho\mathbf{v})=0$; $\rho\frac{d\mathbf{v}}{dt} = -\nabla p + \mathbf{J}\times\mathbf{B}$; $\frac{d}{dt}(p\rho^{-\gamma})=0$; $\partial_t\mathbf{B} = \nabla\times(\mathbf{v}\times\mathbf{B})$; $\nabla\cdot\mathbf{B}=0$; $\mu_0\mathbf{J}=\nabla\times\mathbf{B}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung jumlah variabel tak-diketahui ($\rho, p, v_x, v_y, v_z, B_x, B_y, B_z$ = 8) dan verifikasi bahwa terdapat tepat 8 persamaan evolusi skalar ditambah syarat awal $\nabla\cdot\mathbf{B}=0$. Latihan: buktikan bahwa jika $\nabla\cdot\mathbf{B}=0$ di $t=0$, persamaan induksi menjaganya tetap nol untuk semua $t>0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan gravitasi atau rotasi Coriolis kecuali ditambahkan eksplisit pada bab astrofisika.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi utama seluruh penurunan gelombang, kesetimbangan, dan ketidakstabilan Bab 3–16.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathbf{E} + \mathbf{v}\times\mathbf{B} = 0$ lalu melupakan tanda negatif saat menyubstitusikannya ke Hukum Faraday $\partial_t\mathbf{B} = -\nabla\times\mathbf{E}$ [S-1].</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Magnetik dan Tegangan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan gaya volumetrik Lorentz $\mathbf{J}\times\mathbf{B}$ menjadi dua efek fisis yang intuitif: tekanan isotropik dan gaya pegas kelengkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan $\mathbf{J}\times\mathbf{B}$ menjadi gradien tekanan magnetik dan tegangan sepanjang garis medan.</p>
  <h4>Poin bahasan</h4><p>Identitas vektor $(\nabla\times\mathbf{B})\times\mathbf{B} = (\mathbf{B}\cdot\nabla)\mathbf{B} - \nabla(B^2/2)$; komponen tegak lurus vs sejajar garis medan; analogi pita karet elastis pada garis medan magnet.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan magnetik $p_m = B^2/(2\mu_0)$ (Pa), vektor kelengkungan garis medan $\boldsymbol{\kappa} = (\hat{\mathbf{b}}\cdot\nabla)\hat{\mathbf{b}}$, jari-jari kelengkungan $R_c = 1/|\boldsymbol{\kappa}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya Lorentz: $\mathbf{J}\times\mathbf{B} = -\nabla\left(\frac{B^2}{2\mu_0}\right) + \frac{1}{\mu_0}(\mathbf{B}\cdot\nabla)\mathbf{B}$. Komponen tegak lurusnya adalah $-\nabla_\perp\left(\frac{B^2}{2\mu_0}\right) + \frac{B^2}{\mu_0}\boldsymbol{\kappa}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: medan magnet tokamak $B = 5{,}0\text{ T}$ menghasilkan tekanan magnetik $p_m = 9{,}947\text{ MPa}$ ($99{,}47\text{ bar}$), hampir 100 kali tekanan atmosfer! Latihan: hitung kuat medan $B$ yang diperlukan agar $p_m = 1\text{ atm}$ ($101{,}3\text{ kPa}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi komponen gaya Lorentz volumetrik murni tanpa efek polarisasi dielektrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci intuisi gelombang Alfvén (Bab 5), kesetimbangan pinch (Bab 7), dan ketidakstabilan *interchange* (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap suku $(\mathbf{B}\cdot\nabla)\mathbf{B}/\mu_0$ masih bekerja pada garis medan lurus seragam; suku tegangan lenyap bila tidak ada variasi sepanjang garis medan [S-2].</p>
  </details>
  <details>
  <summary><h3>C. Tensor Tegangan Maxwell dalam Plasma MHD</h3></summary>
  <p><strong>Catatan:</strong> Menulis persamaan momentum MHD dalam bentuk divergensi fluks momentum total yang menggabungkan fluida dan medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan bentuk konservatif tensor tegangan untuk menganalisis lompatan tekanan di batas plasma.</p>
  <h4>Poin bahasan</h4><p>Definisi tensor tegangan Maxwell magnetik $T_{ij}$; bentuk konservatif $\partial_t(\rho v_i) + \partial_j \Pi_{ij} = 0$; penerapan teorema divergensi pada volume kontrol melintasi lapisan batas plasma.</p>
  <h4>Definisi &amp; notasi</h4><p>Tensor fluks momentum $\Pi_{ij} = \rho v_i v_j + (p + \frac{B^2}{2\mu_0})\delta_{ij} - \frac{B_i B_j}{\mu_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada keadaan tunak tanpa aliran ($\mathbf{v}=0$), keseimbangan lintas antarmuka tipis menuntut kekontinuitas tekanan total $[p + B^2/(2\mu_0)] = 0$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di batas magnetopause bumi, tekanan dinamik angin surya $\rho v_{\text{sw}}^2$ diseimbangkan langsung oleh tekanan magnetik dipol bumi $B_{\text{mp}}^2/(2\mu_0)$ [S-5]. Latihan: verifikasi bahwa pada antarmuka tangensial tanpa medan normal, $[p + p_m] = 0$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan komponen tensor tegangan listrik $\varepsilon_0 E_i E_j$ karena kecil orde $(v/c)^2$.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung dalam kondisi lompatan kejut MHD (Bab 11) dan pemodelan magnetopause (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada suku $-B_i B_j/\mu_0$ sehingga gagal menunjukkan sifat tegangan tarikan sepanjang garis medan.</p>
  </details>
  <details>
  <summary><h3>D. Kekekalan Energi Total dalam MHD Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kekekalan energi yang menggabungkan energi kinetik fluida, energi termal dalam, dan energi magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rapat energi total dan vektor fluks energi (Poynting + entalpi + kinetik).</p>
  <h4>Poin bahasan</h4><p>Perkalian titik momentum dengan $\mathbf{v}$; perkalian titik Faraday dengan $\mathbf{B}/\mu_0$; pembatalan suku kerja gaya Lorentz $\mathbf{v}\cdot(\mathbf{J}\times\mathbf{B}) = -\mathbf{J}\cdot\mathbf{E}$; identifikasi vektor Poynting MHD.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi total $u = \frac{1}{2}\rho v^2 + \frac{p}{\gamma-1} + \frac{B^2}{2\mu_0}$, vektor Poynting $\mathbf{S} = \frac{\mathbf{E}\times\mathbf{B}}{\mu_0} = \frac{B^2}{\mu_0}\mathbf{v}_\perp$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hukum kekekalan: $\partial_t\left(\frac{1}{2}\rho v^2 + \frac{p}{\gamma-1} + \frac{B^2}{2\mu_0}\right) + \nabla\cdot\left[\left(\frac{1}{2}\rho v^2 + \frac{\gamma p}{\gamma-1}\right)\mathbf{v} + \frac{\mathbf{E}\times\mathbf{B}}{\mu_0}\right] = 0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada plasma diam ($\mathbf{v}=0$) dengan medan magnet seragam, energi magnetik tersimpan $u_m = B^2/(2\mu_0)$ tepat sama besar dengan tekanan magnetik $p_m$. Latihan: buktikan identitas $\mathbf{E}\times\mathbf{B} = B^2\mathbf{v} - (\mathbf{v}\cdot\mathbf{B})\mathbf{B} = B^2\mathbf{v}_\perp$ untuk MHD ideal.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sistem tertutup adiabatik tanpa rugi Ohmik ($\eta = 0$), viskositas, maupun radiasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar prinsip energi ketidakstabilan MHD $\delta W$ (Bab 9) dan analisis fluks energi gelombang Alfvén (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menulis $\frac{p}{\gamma-1}$ sebagai fluks entalpi alih-alih $\frac{\gamma p}{\gamma-1}$ pada suku divergensi energi [S-5].</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Keadaan Adiabatik dan Entropi Plasma</h3></summary>
  <p><strong>Catatan:</strong> Membahas penutupan termodinamika sistem MHD melalui hukum gas ideal adiabatik serta kasus isotermal dan tak-termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih persamaan keadaan yang sesuai: adiabatik ($\gamma=5/3$), isotermal ($\gamma=1$), atau inkompresibel ($\nabla\cdot\mathbf{v}=0$).</p>
  <h4>Poin bahasan</h4><p>Penurunan $d(p\rho^{-\gamma})/dt = 0$; interpretasi fisis $\gamma = 5/3$ (tiga derajat kebebasan translasi); kondisi validitas aproksimasi tak-termampatkan saat $v \ll c_s, v_A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Entropi spesifik $s \propto \ln(p\rho^{-\gamma})$, laju bunyi akustik $c_s = \sqrt{\gamma p/\rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk setara persamaan tekanan: $\partial_t p + \mathbf{v}\cdot\nabla p + \gamma p\nabla\cdot\mathbf{v} = 0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada korona matahari ($T=100\text{ eV}$), laju bunyi ion-akustik adalah $c_s = 178{,}7\text{ km/s}$, jauh di bawah $v_A = 6897{,}6\text{ km/s}$. Latihan: periksa bagaimana persamaan energi menyederhana jika plasma dianggap isotermal ($p = c_s^2\rho$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model tekanan anisotropik Chew–Goldberger–Low ($p_\parallel \neq p_\perp$) untuk plasma tak-bertumbukan.</p>
  <h4>Keterkaitan</h4><p>Menutup sistem persamaan Bab 2 dan digunakan langsung untuk menurunkan gelombang magnetosonik (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memakai $\gamma = 7/5$ (udara diatomik) untuk plasma hidrogen terionisasi penuh alih-alih $\gamma = 5/3$ [S-3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teorema Fluks Beku (Frozen-In Flux) dan Persamaan Induksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsep paling ikonik dalam MHD: hukum pembekuan fluks magnetik Alfvén, keterikatan garis medan pada elemen fluida, dan kekekalan helisitas magnetik.</p>
  <details>
  <summary><h3>A. Persamaan Induksi Magnetik: Adveksi vs Difusi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan evolusi medan magnet dari Hukum Faraday, Ampère, dan Ohm resistif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan induksi $\partial_t\mathbf{B} = \nabla\times(\mathbf{v}\times\mathbf{B}) + \eta_m\nabla^2\mathbf{B}$ dan menafsirkan kedua sukunya.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm bergerak $\mathbf{E} + \mathbf{v}\times\mathbf{B} = \eta\mathbf{J}$; substitusi $\mathbf{J} = (\nabla\times\mathbf{B})/\mu_0$; penggunaan identitas vektor curl dari curl untuk memperoleh suku difusi Laplacian.</p>
  <h4>Definisi &amp; notasi</h4><p>Difusivitas magnetik $\eta_m = \eta/\mu_0$ ($\text{m}^2/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $\eta$ konstan dan $\nabla\cdot\mathbf{B}=0$: $\frac{\partial\mathbf{B}}{\partial t} = \nabla\times(\mathbf{v}\times\mathbf{B}) + \frac{\eta}{\mu_0}\nabla^2\mathbf{B}$ [S-4]. Rasio suku adveksi terhadap difusi tepat sebesar $R_m = vL/\eta_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada logam cair natrium ($\eta_m = 0{,}0764\text{ m}^2/\text{s}$), aliran skala $10\text{ cm}$ berkecepatan $1\text{ m/s}$ memiliki $R_m = 1{,}31$ sehingga adveksi dan difusi sama penting. Latihan: turunkan kembali bentuk persamaan induksi jika resistivitas $\eta(\mathbf{r})$ tidak seragam.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan resistivitas skalar isotropik tanpa efek Hall maupun efek baterai Biermann.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem persamaan ideal (Bab 2) dengan teori difusi dan rekoneksi magnetik (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan $\eta$ dari dalam operator curl saat resistivitas bervariasi kuat terhadap suhu ($\eta \propto T_e^{-3/2}$ Spitzer) [S-1].</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Teorema Alfvén (Frozen-In Flux)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa fluks magnetik menembus permukaan material $S(t)$ yang ikut bergerak bersama plasma tetap konstan dalam MHD ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $d\Phi_B/dt = 0$ menggunakan teorema transport Reynolds atau kalkulus permukaan bergerak.</p>
  <h4>Poin bahasan</h4><p>Definisi fluks magnetik $\Phi_B = \iint_{S(t)} \mathbf{B}\cdot d\mathbf{A}$; tiga kontribusi perubahan fluks (perubahan $\mathbf{B}$, ekspansi area, dan sapuan tepi kontur); pembatalan eksak oleh Hukum Faraday + Ohm ideal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks magnetik $\Phi_B$ (Wb), elemen kontur tertutup $C(t)$ bergerak dengan kecepatan $\mathbf{v}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunan total fluks: $\frac{d\Phi_B}{dt} = \iint_{S} \left[\frac{\partial\mathbf{B}}{\partial t} - \nabla\times(\mathbf{v}\times\mathbf{B})\right]\cdot d\mathbf{A} = -\oint_{C} \eta\mathbf{J}\cdot d\mathbf{l}$ [S-4]. Untuk $\eta = 0$, diperoleh $\frac{d\Phi_B}{dt} = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika plasma bintang neutron atau inti matahari mengembang secara sferis dari jari-jari $R_1$ ke $R_2$, kekekalan fluks menuntut $B_2 = B_1 (R_1/R_2)^2$ [S-5]. Latihan: tunjukkan mengapa sebuah tabung fluks yang diregangkan sepanjang garis medan akan mengalami peningkatan kuat medan $B \propto L$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan sifat makroskopik ideal; tidak melarang difusi skala tipis atau slip partikel tunggal saat terjadi gradien curam.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi visualisasi garis medan magnet yang terbawa oleh angin surya (Bab 14) dan korona matahari (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan garis medan magnet sebagai benda fisik padat yang tidak bisa dipotong dalam kondisi nyata; pelanggaran lokal terjadi saat $\eta\mathbf{J}$ signifikan [S-1].</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Walén: Penguatan Medan oleh Peregangan Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan evolusi vektor $\mathbf{B}/\rho$ untuk menunjukkan kesamaan matematisnya dengan persamaan pemanjangan elemen fluida $\delta\mathbf{l}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\frac{d}{dt}(\mathbf{B}/\rho) = (\mathbf{B}/\rho\cdot\nabla)\mathbf{v}$ dan menjelaskan mekanisme amplifikasi dinamo sederhana.</p>
  <h4>Poin bahasan</h4><p>Penggabungan persamaan kontinuitas dengan persamaan induksi ideal; perbandingan dengan persamaan evolusi garis material $d(\delta\mathbf{l})/dt = (\delta\mathbf{l}\cdot\nabla)\mathbf{v}$; pemampatan tegak lurus vs peregangan sejajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio medan terhadap rapat massa $\mathbf{B}/\rho$ ($\text{T}\cdot\text{m}^3/\text{kg}$), elemen garis material $\delta\mathbf{l}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Walén: $\frac{d}{dt}\left(\frac{\mathbf{B}}{\rho}\right) = \left(\frac{\mathbf{B}}{\rho}\cdot\nabla\right)\mathbf{v}$ [S-4]. Untuk aliran kompresi 1D tegak lurus medan, $B \propto \rho$; untuk peregangan 1D sejajar medan inkompresibel, $B \propto L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika plasma inkompresibel meregangkan tabung fluks menjadi $3$ kali panjang semula, luas penampang turun $1/3$ sehingga medan magnet menguat $3$ kali dan energi magnetik naik $9$ kali lipat! Latihan: hitung kenaikan tekanan magnetik pada kompresi isotropik 2D sebesar faktor $4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid pada MHD ideal ($R_m \to \infty$) tanpa hambatan balik gaya Lorentz (batas kinematik).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penguatan medan pada putaran diferensial matahari (efek $\Omega$) pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $B \propto \rho$ berlaku universal; relasi eksak bergantung pada arah deformasi terhadap arah vektor $\mathbf{B}$.</p>
  </details>
  <details>
  <summary><h3>D. Kekekalan Topologi dan Helisitas Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kuantitas helisitas magnetik sebagai ukuran keterkaitan (*linkage*) dan puntiran (*twist*) garis-garis medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan helisitas magnetik global $H_m$ dan menjelaskan mengapa topologi garis medan awet dalam MHD ideal.</p>
  <h4>Poin bahasan</h4><p>Definisi $H_m = \int_V \mathbf{A}\cdot\mathbf{B}\,dV$; invarian gauge pada domain tertutup dengan $\mathbf{B}\cdot\hat{\mathbf{n}} = 0$; kekekalan $dH_m/dt = 0$ pada $\eta = 0$; perbedaan laju peluruhan $H_m$ vs energi magnetik pada MHD resistif.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial vektor magnetik $\mathbf{A}$ ($\mathbf{B} = \nabla\times\mathbf{A}$), helisitas magnetik $H_m$ ($\text{Wb}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evolusi helisitas resistif: $\frac{dH_m}{dt} = -2\int_V \eta\mathbf{J}\cdot\mathbf{B}\,dV$ [S-4]. Karena hanya sebanding dengan $\eta\mathbf{J}\cdot\mathbf{B}$, pada rekoneksi cepat helisitas jauh lebih awet dibanding energi magnetik (prinsip relaksasi Taylor).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cincin fluks magnetik tertaut dengan fluks $\Phi_1$ dan $\Phi_2$ memiliki helisitas tepat $H_m = \pm 2\Phi_1\Phi_2$ [S-5]. Latihan: tunjukkan bahwa $H_m$ tidak berubah di bawah transformasi gauge $\mathbf{A} \to \mathbf{A} + \nabla\chi$ bila $\mathbf{B}\cdot\hat{\mathbf{n}} = 0$ di batas volume.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan lengkap teori relaksasi Taylor pada *Reversed-Field Pinch* (RFP).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konsep fluks beku (Subbab 3.B) dan memberi konteks pelanggaran topologi pada rekoneksi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $H_m$ pada volume terbuka di mana $\mathbf{B}\cdot\hat{\mathbf{n}} \neq 0$ tanpa memakai definisi helisitas relatif.</p>
  </details>
  <details>
  <summary><h3>E. Analogi dengan Teorema Vortisitas Kelvin–Helmholtz</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara berdampingan perilaku garis medan magnet dalam MHD ideal dengan garis pusaran (*vortex lines*) dalam fluida Euler ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kesamaan struktural dan satu perbedaan krusial (umpan balik aktif gaya Lorentz) antara $\mathbf{B}$ dan $\boldsymbol{\omega}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan vortisitas $\partial_t\boldsymbol{\omega} = \nabla\times(\mathbf{v}\times\boldsymbol{\omega})$ vs persamaan induksi $\partial_t\mathbf{B} = \nabla\times(\mathbf{v}\times\mathbf{B})$; perbedaan bahwa $\boldsymbol{\omega} = \nabla\times\mathbf{v}$ terikat pasif pada aliran sedangkan $\mathbf{B}$ merupakan medan bebas dengan gaya balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Vortisitas fluida $\boldsymbol{\omega} = \nabla\times\mathbf{v}$ ($\text{s}^{-1}$), sirkulasi fluida $\Gamma = \oint \mathbf{v}\cdot d\mathbf{l}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua persamaan memiliki struktur Lie-drag identik: $\partial_t \mathbf{F} = \nabla\times(\mathbf{v}\times\mathbf{F})$ untuk $\mathbf{F} = \mathbf{B}$ atau $\boldsymbol{\omega}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam aliran geser kuat, kedua kuantitas mengalami peregangan garis (*line stretching*), tetapi peregangan $\mathbf{B}$ segera dibatasi oleh tegangan balik magnetik ketika $p_m$ mendekati energi kinetik. Latihan: sebutkan satu perbedaan fisis akibat sifat bebas $\mathbf{B}$ terhadap $\mathbf{v}$.</p>
  <h4>Batas Cakupan</h4><p>Analogi bersifat struktural-matematis dan tidak menggantikan penyelesaian sistem kopel momentum-induksi.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca berlatar mekanika fluida memahami MHD ideal dengan cepat sebelum masuk ke resistivitas (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa kesamaan bentuk persamaan induksi dan vortisitas berarti seluruh fenomena turbulensi MHD identik dengan turbulensi fluida biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Difusi Magnetik, Resistivitas, dan Pengantar Rekoneksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memeriksa situasi ketika asumsi MHD ideal runtuh akibat resistivitas hingga, memunculkan difusi medan magnet, lapisan arus tipis, dan rekoneksi magnetik.</p>
  <details>
  <summary><h3>A. Difusi Magnetik Murni pada Plasma Diam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan difusi medan magnet saat kecepatan aliran $\mathbf{v} = 0$ dan membandingkannya dengan difusi panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu peluruhan difusi $\tau_d = \mu_0 L^2 / \eta$ untuk skala laboratorium maupun astrofisika.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\partial_t\mathbf{B} = \eta_m \nabla^2\mathbf{B}$; analogi persamaan konduksi kalor; evolusi pelat arus tunggal; skala waktu peluruhan eksponensial mode Fourier.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta difusi magnetik $\eta_m = \eta/\mu_0$, bilangan gelombang $k \sim \pi/L$, waktu difusi $\tau_d = \mu_0 L^2 / \eta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu mode ruang $B(x,t) = B_0\sin(kx)e^{-t/\tau}$, waktu peluruhan adalah $\tau = \frac{\mu_0}{\eta k^2} = \frac{\mu_0 L^2}{\pi^2 \eta}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada korona matahari ($L=10^7\text{ m}, \eta=10^{-6}\ \Omega\cdot\text{m}$), $\tau_d = 1{,}26\times 10^{14}\text{ s}$ (~4 juta tahun), jauh lebih lama daripada durasi *solar flare* (~menit)! Latihan: hitung $\tau_d$ untuk lempeng tembaga tebal $1\text{ cm}$ ($\eta = 1{,}7\times 10^{-8}\ \Omega\cdot\text{m}$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek gerakan fluida ($R_m \ll 1$) dan variasi resistivitas terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Memunculkan paradoks skala waktu *solar flare* yang menuntut mekanisme lapisan arus tipis/rekoneksi (Subbab 4.C).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $\tau_d$ berbanding lurus dengan kuadrat ukuran $L^2$, sehingga memperkecil skala lapisan arus sebesar $10^6$ mempercepat difusi sebesar $10^{12}$ kali [S-5].</p>
  </details>
  <details>
  <summary><h3>B. Lapisan Arus (Current Sheet) dan Ketidakdiskontinuitasan Medan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis struktur batas antara dua daerah medan magnet berlawanan arah yang membentuk lembaran arus tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat arus $J$ di dalam lapisan arus tebal $\delta$ dan memverifikasi keseimbangan tekanan profil Harris.</p>
  <h4>Poin bahasan</h4><p>Pembentukan lapisan arus dari kompresi dua plasma berlawanan polaritas; profil *Harris sheet* $B_x(y) = B_0\tanh(y/\delta)$; keseimbangan tekanan total $p(y) + B_x^2(y)/(2\mu_0) = \text{konst}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal karakteristik lapisan arus $\delta$, rapat arus puncak $J_0 = B_0/(\mu_0\delta)$, tekanan puncak pusat $p_0 = B_0^2/(2\mu_0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil kesetimbangan Harris: $B_x(y) = B_0\tanh(y/\delta)$, $J_z(y) = \frac{B_0}{\mu_0\delta}\operatorname{sech}^2(y/\delta)$, dan $p(y) = p_\infty + \frac{B_0^2}{2\mu_0}\operatorname{sech}^2(y/\delta)$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $B_0 = 20\text{ nT}$ (ekor magnetosfer bumi) dan tebal lapisan $\delta = 1000\text{ km}$, diperoleh $J_0 = 15{,}9\text{ nA/m}^2$ dan tekanan plasma pusat $p_0 = 0{,}159\text{ nPa}$. Latihan: verifikasi secara aljabar bahwa $J_z B_x = dp/dy$ untuk profil Harris.</p>
  <h4>Batas Cakupan</h4><p>Profil Harris 1D merupakan solusi kesetimbangan ideal sebelum diganggu oleh ketidakstabilan *tearing mode*.</p>
  <h4>Keterkaitan</h4><p>Menjadi geometri awal model rekoneksi Sweet–Parker (Subbab 4.C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan plasma sama di luar dan di dalam pusat lapisan arus tempat $B_x = 0$; pusat lapisan wajib memiliki tekanan termal tertinggi untuk menahan tekanan magnetik luar.</p>
  </details>
  <details>
  <summary><h3>C. Model Rekoneksi Sweet–Parker</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju rekoneksi tunak dua dimensi dari kekekalan massa, energi, dan Hukum Ohm di lapisan arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju aliran masuk $v_{\text{in}}$ dan bilangan Mach Alfvén rekoneksi $M_A = S^{-1/2}$.</p>
  <h4>Poin bahasan</h4><p>Geometri kotak difusi panjang $2L$ dan tebal $2\delta$; kecepatan aliran keluar $v_{\text{out}} \approx v_A$; kontinuitas $v_{\text{in}} L = v_A \delta$; keseimbangan adveksi-difusi $v_{\text{in}} \approx \eta/(\mu_0\delta)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Lundquist $S = \mu_0 v_A L / \eta$, rasio aspek lapisan $\delta/L$, laju rekoneksi tak-berdimensi $M_A = v_{\text{in}}/v_A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi $\delta$ menghasilkan $\frac{\delta}{L} = S^{-1/2}$ dan laju rekoneksi Sweet–Parker $M_A = \frac{v_{\text{in}}}{v_A} = S^{-1/2}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada korona matahari ($S = 8{,}67\times 10^{13}$), model Sweet–Parker memprediksi $M_A = 1{,}07\times 10^{-7}$, terlalu lambat beberapa orde besaran dibandingkan pengamatan *solar flare* ($M_A \sim 0{,}01$–$0{,}1$). Latihan: hitung nilai $\delta$ jika $L = 10^7\text{ m}$ dan $S = 10^{12}$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan model MHD resistif tunak paling sederhana; tidak memasukkan rekoneksi cepat Petschek, plasmoid, maupun efek Hall.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa batas MHD resistif sederhana memicu penelitian rekoneksi modern (Bab 12 & 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan aliran $v$ alih-alih kecepatan Alfvén $v_A$ saat menghitung bilangan Lundquist $S$ [S-2].</p>
  </details>
  <details>
  <summary><h3>D. Energi Ohmik dan Konversi Energi Magnetik menjadi Panas/Kinetik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis distribusi energi selama rekoneksi magnetik: setengah menjadi energi kinetik aliran keluar, setengah lagi menjadi pemanasan Ohmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keseimbangan fluks energi Poynting masuk melawan fluks energi kinetik dan termal keluar pada lapisan arus.</p>
  <h4>Poin bahasan</h4><p>Fluks Poynting masuk $2L \cdot (B_0^2/\mu_0) v_{\text{in}}$; disipasi Ohmik $\eta J^2 (4L\delta)$; percepatan jet plasma $\frac{1}{2}\rho v_A^2$; perbandingan dengan ledakan energi korona.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pemanasan Ohmik per satuan volume $Q_{\text{Ohm}} = \eta J^2$ ($\text{W/m}^3$), vektor Poynting masuk $S_{\text{in}} = E B_0 / \mu_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di lapisan Sweet–Parker: fluks energi masuk per satuan panjang sebanding dengan $\frac{B_0^2}{\mu_0} v_{\text{in}} L = \rho v_A^2 (v_A \delta)$. Setengah energi diubah menjadi energi kinetik jet keluar $\frac{1}{2}\rho v_A^2$ dan setengahnya menjadi panas Ohmik [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam *solar flare* besar, konversi medan $B_0 = 0{,}01\text{ T}$ pada volume $V = (10^7\text{ m})^3$ melepaskan energi $E \sim \frac{B_0^2}{2\mu_0}V \approx 4\times 10^{22}\text{ J}$ (ratusan kali energi gempa bumi besar). Latihan: hitung rapat daya Ohmik lokal jika $\eta=10^{-6}\ \Omega\cdot\text{m}$ dan $J=10\text{ A/m}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup percepatan partikel non-termal (sinar-X keras dan elektron relativistik) yang memerlukan model kinetik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori rekoneksi dengan aplikasi pemanasan korona matahari (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh energi magnetik yang hilang berubah menjadi panas termal tanpa memperhitungkan energi kinetik jet plasma keluar.</p>
  </details>
  <details>
  <summary><h3>E. Resistivitas Spitzer dan Ketergantungan Kuat pada Suhu Plasma</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rumus resistivitas klasik Spitzer pada plasma terionisasi penuh dan dampaknya pada dinamika MHD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tren resistivitas Spitzer $\eta \propto Z \ln\Lambda\, T_e^{-3/2}$ dan membandingkan plasma panas dengan logam padat.</p>
  <h4>Poin bahasan</h4><p>Tumbukan Coulomb elektron-ion; logaritma Coulomb $\ln\Lambda \approx 10$–$20$; fakta mengejutkan bahwa plasma fusi jauh lebih konduktif daripada tembaga suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Resistivitas Spitzer $\eta_\parallel \approx 5{,}2\times 10^{-5} \frac{Z\ln\Lambda}{T_e[\text{eV}]^{3/2}}\ \Omega\cdot\text{m}$, logaritma Coulomb $\ln\Lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skala klasik (Spitzer): $\eta_\perp \approx 2\eta_\parallel \propto T_e^{-3/2}$ [S-1]. Semakin panas plasma, semakin rendah resistivitasnya, dan semakin kuat berlakunya kondisi fluks beku.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada plasma tokamak inti ($T_e = 10\text{ keV}, Z=1, \ln\Lambda=17$), diperoleh $\eta_\parallel \approx 8{,}8\times 10^{-10}\ \Omega\cdot\text{m}$, sekitar **19 kali lebih kecil** daripada resistivitas tembaga ($1{,}7\times 10^{-8}\ \Omega\cdot\text{m}$)! Latihan: hitung $\eta_\parallel$ untuk korona matahari ($T_e = 100\text{ eV}, \ln\Lambda = 18$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup resistivitas anomali akibat turbulensi gelombang mikro maupun hambatan partikel netral pada plasma terionisasi sebagian.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan resistivitas Bab 4 dan memperkuat validitas MHD ideal untuk gelombang Alfvén (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyangka resistivitas plasma naik terhadap suhu seperti kawat logam padat; pada plasma terionisasi penuh, resistivitas justru turun drastis sebagai $T_e^{-3/2}$ [S-1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kecepatan Alfvén dan Gelombang Alfvén Murni</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan gelombang transversal inkompresibel yang unik bagi plasma bermagnet: gelombang Alfvén geser (*shear Alfvén wave*), lengkap dengan sifat dispersi, polarisasi, dan ekuipartisi energi.</p>
  <details>
  <summary><h3>A. Linearisasi Persamaan MHD Ideal di Sekitar Keadaan Tunak</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan metodologi gangguan kecil (*small-amplitude perturbation*) untuk seluruh analisis gelombang MHD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melinearkan persamaan kontinuitas, momentum, energi, dan induksi di sekitar plasma homogen diam bermedan $\mathbf{B}_0$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan besaran menjadi nilai dasar + gangguan orde pertama ($\rho = \rho_0 + \rho_1$, $\mathbf{B} = \mathbf{B}_0 + \mathbf{B}_1$, $\mathbf{v} = \mathbf{v}_1$); pengabaian suku kuadratik; substitusi gelombang bidang $\exp[i(\mathbf{k}\cdot\mathbf{r}-\omega t)]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor gelombang $\mathbf{k}$, frekuensi sudut $\omega$, sudut rambat $\theta$ terhadap $\mathbf{B}_0$, kecepatan fase $\mathbf{v}_p = (\omega/k)\hat{\mathbf{k}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan terlinearisasi: $-\omega\rho_1 + \rho_0(\mathbf{k}\cdot\mathbf{v}_1)=0$; $-\omega\rho_0\mathbf{v}_1 = -\mathbf{k}p_1 + \frac{1}{\mu_0}[(\mathbf{k}\times\mathbf{B}_1)\times\mathbf{B}_0]$; $-\omega\mathbf{B}_1 = \mathbf{k}\times(\mathbf{v}_1\times\mathbf{B}_0)$; $p_1 = c_s^2\rho_1$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa syarat $\nabla\cdot\mathbf{B}_1 = 0$ berubah menjadi $\mathbf{k}\cdot\mathbf{B}_1 = 0$, artinya gangguan medan magnet selalu tegak lurus arah rambat gelombang. Latihan: gabungkan persamaan di atas untuk menuliskan satu persamaan gelombang vektor hanya dalam $\mathbf{v}_1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk amplitudo kecil ($|B_1| \ll B_0, |v_1| \ll v_A$); gelombang kejut amplitudo besar dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi teknik standar bersama bagi gelombang Alfvén (Bab 5) dan gelombang magnetosonik (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menyisakan suku orde dua seperti $\mathbf{v}_1\cdot\nabla\mathbf{v}_1$ atau mencampur $\mathbf{B}_0$ dengan turunan spasial saat plasma diasumsikan homogen.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Kecepatan Alfvén dan Analogi Dawai Elastis</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju rambat gelombang transversal sepanjang garis medan magnet dan menghubungkannya dengan analogi tegangan dawai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan Alfvén $v_A = B_0 / \sqrt{\mu_0\rho_0}$ untuk berbagai lingkungan plasma dalam satuan SI.</p>
  <h4>Poin bahasan</h4><p>Gangguan tegak lurus bidang $(\mathbf{k}, \mathbf{B}_0)$; ketiadaan kompresi ($\nabla\cdot\mathbf{v}_1 = 0, \rho_1 = 0, p_1 = 0$); analogi tegangan dawai $v = \sqrt{T/\mu_L}$ dengan $T = B_0^2/\mu_0$ dan $\mu_L = \rho_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan Alfvén $v_A = \frac{B_0}{\sqrt{\mu_0\rho_0}}$ (m/s), nomor massa ion $A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi dispersi gelombang Alfvén geser: $\omega^2 = (\mathbf{k}\cdot\mathbf{v}_A)^2 = k^2 v_A^2\cos^2\theta$, dengan $\mathbf{v}_A = \mathbf{B}_0/\sqrt{\mu_0\rho_0}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada korona matahari ($B=0{,}01\text{ T}, n=10^{15}\text{ m}^{-3}$ proton) dan inti tokamak DT ($B=5\text{ T}, n=10^{20}\text{ m}^{-3}, A=2{,}5$), keduanya sama-sama memiliki $v_A = 6897{,}6\text{ km/s}$! Sementara natrium cair ($B=0{,}1\text{ T}, \rho=927\text{ kg/m}^3$) hanya $v_A = 2{,}93\text{ m/s}$. Latihan: hitung $v_A$ di angin surya ($B=5\text{ nT}, n=5\times 10^6\text{ m}^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fluida non-relativistik ($v_A \ll c$); pada pulsar diperlukan koreksi $v_A / \sqrt{1 + v_A^2/c^2}$ [S-1].</p>
  <h4>Keterkaitan</h4><p>Menjadi konsep inti bagi transportasi energi korona (Bab 12) dan gelombang *magnetopause* (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor nomor massa ion $A$ (misal deuteron $A=2$ atau DT $A=2{,}5$) dalam $\rho_0 = A m_p n_i$ [S-3].</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi, Relasi Fase, dan Kecepatan Grup Terpandu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sifat gelombang Alfvén yang unik: kecepatannya selalu terpandu tepat sejajar garis medan $\mathbf{B}_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung vektor kecepatan grup $\mathbf{v}_g = \nabla_\mathbf{k}\omega$ dan membandingkan fase antara $\mathbf{v}_1$ dan $\mathbf{B}_1$.</p>
  <h4>Poin bahasan</h4><p>Polarisasi linear tegak lurus $(\mathbf{k}, \mathbf{B}_0)$; sifat relasi Walén $\mathbf{v}_1 = \mp \mathbf{B}_1/\sqrt{\mu_0\rho_0}$; penurunan $\mathbf{v}_g = \pm \mathbf{v}_A$ terlepas dari sudut $\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan grup $\mathbf{v}_g = \partial\omega/\partial\mathbf{k}$, tanda $(-)$ untuk rambat searah $\mathbf{B}_0$ dan $(+)$ untuk berlawanan arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $\omega = \pm \mathbf{k}\cdot\mathbf{v}_A$: kecepatan fase adalah $v_p = v_A|\cos\theta|$, tetapi kecepatan grup selalu tepat $\mathbf{v}_g = \pm\mathbf{v}_A$ [S-5]. Hubungan gangguan adalah $\mathbf{B}_1 = \mp \sqrt{\mu_0\rho_0}\,\mathbf{v}_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun muka gelombang Alfvén miring membentuk sudut $\theta = 60^\circ$ terhadap $\mathbf{B}_0$, paket energi gelombang tetap merambat lurus sepanjang garis medan $\mathbf{B}_0$ pada kecepatan penuh $v_A$! Latihan: buktikan bahwa pada rambat tegak lurus ($\theta = 90^\circ$), gelombang Alfvén geser tidak merambat ($\omega = 0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup redaman kinetik Landau atau siklotron yang dapat menyerap gelombang pada skala pendek.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pengamatan gelombang Alfvén sepanjang lengkung korona matahari dan garis medan geomagnetik.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan arah rambat energi ($\mathbf{v}_g$) dengan arah vektor gelombang ($\mathbf{k}$); pada gelombang Alfvén keduanya umumnya berbeda sudut [S-5].</p>
  </details>
  <details>
  <summary><h3>D. Ekuipartisi Energi Kinetik dan Energi Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dalam gelombang Alfvén murni, energi selalu terbagi tepat 50:50 antara energi kinetik fluida dan energi magnetik gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat energi rata-rata waktu dan fluks Poynting gelombang Alfvén.</p>
  <h4>Poin bahasan</h4><p>Substitusi $|\mathbf{B}_1| = \sqrt{\mu_0\rho_0}|\mathbf{v}_1|$ ke rapat energi; kesamaan $\frac{1}{2}\rho_0 v_1^2 = \frac{B_1^2}{2\mu_0}$; kecepatan transpor energi $S / u = v_A$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat energi kinetik $\langle u_k \rangle = \frac{1}{4}\rho_0 |\hat{\mathbf{v}}_1|^2$, energi magnetik $\langle u_m \rangle = \frac{|\hat{\mathbf{B}}_1|^2}{4\mu_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\mathbf{v}_1 = \mp \mathbf{B}_1/\sqrt{\mu_0\rho_0}$, maka tepat berlaku $\langle u_k \rangle = \langle u_m \rangle$, sehingga energi total $\langle u \rangle = \frac{1}{2}\rho_0|\hat{\mathbf{v}}_1|^2$ dan fluks energi rata-rata $\langle \mathbf{S} \rangle = \langle u \rangle \mathbf{v}_A$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di korona matahari ($\rho = 1{,}67\times 10^{-12}\text{ kg/m}^3, v_A = 6898\text{ km/s}$), gelombang Alfvén dengan amplitudo kecepatan $v_1 = 20\text{ km/s}$ membawa fluks energi $S \approx \frac{1}{2}\rho v_1^2 v_A = 2{,}31\times 10^3\text{ W/m}^2$ [S-5]. Latihan: hitung amplitudo medan $B_1$ yang bersesuaian dengan $v_1 = 20\text{ km/s}$ di korona tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada plasma homogen tak-terredam; gradien rapat massa menimbulkan pemantulan sebagian dan ketidakseimbangan ekuipartisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar estimasi anggaran energi pemanasan korona (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor rata-rata waktu $1/2$ dari fungsi $\cos^2(\mathbf{k}\cdot\mathbf{r}-\omega t)$ sehingga fluks energi terhitung dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>E. Redaman Resistif dan Viskos Gelombang Alfvén</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis peluruhan gelombang Alfvén ketika resistivitas $\eta$ atau viskositas kinematik $\nu$ tidak diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung laju redaman $\gamma_{\text{damp}}$ dan panjang atenuasi gelombang Alfvén di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Substitusi suku difusi $\eta_m\nabla^2\mathbf{B}_1$ dan viskositas $\nu\nabla^2\mathbf{v}_1$ ke persamaan terlinearisasi; dispersi kompleks $\omega = \omega_r + i\gamma$; syarat perambatan lemah terredam (bilangan Lundquist tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Viskositas kinematik $\nu = \mu/\rho$ ($\text{m}^2/\text{s}$), difusivitas magnetik $\eta_m = \eta/\mu_0$, bilangan Lundquist gelombang $S_k = v_A / (k\eta_m)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang Alfvén dengan redaman lemah: $\omega \approx \pm k_\parallel v_A - \frac{i}{2}(\eta_m + \nu)k^2$ [S-4]. Rasio redaman terhadap frekuensi adalah $|\gamma|/\omega_r = \frac{(\eta_m+\nu)k^2}{2k_\parallel v_A}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada percobaan logam cair natrium ($\eta_m \approx 0{,}0764\text{ m}^2/\text{s} \gg \nu$), redaman resistif jauh mendominasi redaman viskos (bilangan Prandtl magnetik $Pm = \nu/\eta_m \ll 1$) [S-4]. Latihan: hitung panjang peluruhan gelombang Alfvén $f = 1\text{ Hz}$ dalam natrium cair bermedan $B = 0{,}1\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup redaman ambipolar akibat tumbukan ion-netral pada plasma kromosfer terionisasi sebagian.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan gelombang Alfvén murni sebelum masuk ke mode kompresibel magnetosonik (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa redaman viskos selalu lebih besar daripada redaman Ohmik; pada logam cair berlaku sebaliknya ($Pm \sim 10^{-5}$–$10^{-6}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gelombang Magnetosonik Cepat dan Lambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi spektrum tiga mode gelombang MHD ideal dengan menambahkan efek kompresibilitas tekanan termal, sehingga muncul gelombang magnetosonik cepat dan lambat serta diagram Friedrichs.</p>
  <details>
  <summary><h3>A. Relasi Dispersi Umum Tiga Mode Gelombang MHD</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan karakteristik kubik dalam $\omega^2/k^2$ untuk gangguan dengan sudut rambat sebarang $\theta$ terhadap $\mathbf{B}_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan relasi dispersi penuh menjadi satu mode Alfvén geser dan dua mode magnetosonik (cepat dan lambat).</p>
  <h4>Poin bahasan</h4><p>Pemilihan sumbu koordinat dengan $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ dan $\mathbf{k} = k_\perp\hat{\mathbf{x}} + k_\parallel\hat{\mathbf{z}}$; dekopling komponen $v_{1y}$ dari bidang $(v_{1x}, v_{1z})$; pemfaktoran determinan matriks $3\times 3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan bunyi $c_s = \sqrt{\gamma p_0/\rho_0}$, kecepatan Alfvén $v_A$, sudut rambat $\theta$ ($\cos\theta = k_\parallel/k$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor magnetosonik: $\left(\frac{\omega}{k}\right)^4 - (v_A^2 + c_s^2)\left(\frac{\omega}{k}\right)^2 + v_A^2 c_s^2\cos^2\theta = 0$, sehingga $v_{f,s}^2 = \frac{1}{2}\left[(v_A^2+c_s^2) \pm \sqrt{(v_A^2+c_s^2)^2 - 4v_A^2c_s^2\cos^2\theta}\right]$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada tokamak ($v_A = 6897{,}6\text{ km/s}, c_s = 1130{,}1\text{ km/s}$) di sudut $\theta = 60^\circ$, diperoleh urutan $v_{\text{slow}} = 559{,}4 < v_A\cos\theta = 3448{,}8 < v_{\text{fast}} = 6967{,}1\text{ km/s}$. Latihan: verifikasi ketidaksamaan universal $v_s \le v_A|\cos\theta| \le v_f$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk plasma homogen ideal tanpa rotasi maupun stratifikasi gravitasi.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi mode tunggal Bab 5 menjadi spektrum lengkap gelombang MHD ideal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur mode Alfvén geser ($v_{1y}$) dengan dua mode kompresibel ($v_{1x}, v_{1z}$) padahal keduanya terpisah sempurna pada geometri homogen [S-5].</p>
  </details>
  <details>
  <summary><h3>B. Rambat Tegak Lurus: Gelombang Magnetosonik Murni</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus khusus $\theta = 90^\circ$ di mana tekanan termal dan tekanan magnetik bekerja sefase menekan plasma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan laju gelombang magnetosonik tegak lurus $v_f = \sqrt{v_A^2 + c_s^2}$ dan membuktikan mode lambat menghilang.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\cos\theta = 0$ ke relasi dispersi umum; osilasi sefase $\delta p$ dan $\delta p_m$; mengapa gelombang Alfvén geser dan mode lambat memiliki $\omega = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju magnetosonik tegak lurus $v_{\text{ms}} = \sqrt{v_A^2 + c_s^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $\theta = 90^\circ$: $v_f = \sqrt{v_A^2 + c_s^2}$ dan $v_s = 0$ [S-1]. Hubungan gangguan adalah $\frac{B_1}{B_0} = \frac{\rho_1}{\rho_0}$ (tekanan termal dan magnetik menguat bersamaan).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada angin surya ($v_A = 48{,}8\text{ km/s}, c_s = 56{,}5\text{ km/s}$), gelombang magnetosonik tegak lurus merambat pada $v_f = 74{,}6\text{ km/s}$. Latihan: buktikan bahwa untuk $\beta \to 0$, mode cepat tegak lurus merambat tepat di $v_A$ meski bersifat kompresibel.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek frekuensi mendekati frekuensi siklotron ion maupun frekuensi hibrid bawah.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi pembentukan gelombang kejut tegak lurus pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gelombang yang merambat tegak lurus $\mathbf{B}_0$ tidak dapat dimampatkan; justru mode cepat di $\theta=90^\circ$ adalah gelombang kompresi penuh.</p>
  </details>
  <details>
  <summary><h3>C. Rambat Sejajar: Dekopling Gelombang Akustik dan Alfvén</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa batas $\theta = 0^\circ$ di mana tekanan magnetik tidak terganggu dan gelombang suara terpisah dari gelombang Alfvén.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi bahwa pada $\theta = 0^\circ$, mode cepat dan lambat bergantung pada perbandingan nilai $\beta$ (yakni $v_A$ vs $c_s$).</p>
  <h4>Poin bahasan</h4><p>Substitusi $\cos\theta = 1$; akar-akar $v^2 = v_A^2$ dan $v^2 = c_s^2$; pergantian identitas mode cepat/lambat saat $c_s = v_A$ ($\beta = 2/\gamma = 1{,}2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi degenerasi $v_A = c_s \iff \beta = 2/\gamma$ (untuk $\gamma=5/3$, $\beta = 1{,}2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat $\theta = 0^\circ$: $v_f = \max(v_A, c_s)$ dan $v_s = \min(v_A, c_s)$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di korona ($\beta \ll 1, v_A \gg c_s$), mode cepat adalah Alfvén dan mode lambat adalah akustik; sebaliknya di angin surya ($\beta = 1{,}61 > 1{,}2$), mode cepat di $\theta=0^\circ$ justru gelombang akustik ($c_s > v_A$)! Latihan: hitung nilai $\beta$ kritis jika $\gamma = 1$ (isotermal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interaksi resonansi non-linear saat $v_A \approx c_s$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan peralihan karakteristik gelombang antara lapisan kromosfer dan korona matahari (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $v_A > c_s$ selalu berlaku di semua plasma sehingga keliru mengidentifikasi mode cepat di plasma $\beta > 1{,}2$.</p>
  </details>
  <details>
  <summary><h3>D. Batas Plasma Beta Rendah dan Polarisasi Cepat vs Lambat</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perilaku kedua mode magnetosonik dalam plasma bermedan sangat kuat ($\beta \ll 1$) seperti korona dan tokamak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fisis fase antara tekanan termal dan magnetik pada mode cepat vs mode lambat.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $c_s^2 / v_A^2 \ll 1$; mode cepat isotropik $v_f \approx v_A$ (gangguan $\delta p$ dan $\delta p_m$ sefase); mode lambat terpandu $v_s \approx c_s|\cos\theta|$ (gangguan $\delta p$ dan $\delta p_m$ berlawanan fase).</p>
  <h4>Definisi &amp; notasi</h4><p>Fase relatif $\delta p$ vs $\delta p_m$, parameter kecil $\epsilon = c_s^2/v_A^2 = \frac{\gamma}{2}\beta \ll 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\beta \ll 1$: $v_f \approx v_A\left(1 + \frac{c_s^2}{2v_A^2}\sin^2\theta\right)$ dan $v_s \approx c_s|\cos\theta|$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tokamak ($\beta = 0{,}032$), koreksi termal pada laju mode cepat tegak lurus hanya sekitar $+1{,}3\%$, sementara mode lambat merambat hampir seperti gelombang suara murni yang terpandu sepanjang garis medan. Latihan: buktikan bahwa pada mode lambat $\beta \ll 1$, $\delta p + \delta p_m \approx 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek kelengkungan garis medan magnet pada mode lambat terpandu.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemahaman gelombang korona dan diagnostik seismologi korona (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengira mode cepat hanya merambat sejajar $\mathbf{B}_0$; berbeda dari gelombang Alfvén geser, mode cepat pada $\beta \ll 1$ merambat hampir isotropik ke segala arah.</p>
  </details>
  <details>
  <summary><h3>E. Diagram Fase dan Grup Friedrichs</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan anisotropi kecepatan fase dan penyebaran paket energi (grup) ketiga mode MHD melalui diagram kutub Friedrichs.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca bentuk kurva *cusp* mode lambat, titik fokus mode Alfvén, dan elips/lingkaran mode cepat pada diagram Friedrichs.</p>
  <h4>Poin bahasan</h4><p>Konstruksi polar $v_p(\theta)$ dan amplop wavefront $v_g(\alpha)$; sifat tajam (*cusp*) mode lambat yang terkurung dalam sudut sempit di sekitar $\mathbf{B}_0$; perbandingan kasus $\beta < 1$ dan $\beta > 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fase $\theta$, sudut grup $\alpha$ terhadap $\mathbf{B}_0$, sudut batas kerucut (*cusp angle*) $\sin\alpha_c = \frac{v_A c_s}{v_A^2 + c_s^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan parametrik kurva grup diperoleh dari transformasi amplop $x = (v_p\cos\theta - \frac{dv_p}{d\theta}\sin\theta)t$ dan $y = (v_p\sin\theta + \frac{dv_p}{d\theta}\cos\theta)t$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika gangguan titik meledak di plasma korona ($\beta \ll 1$), muka gelombang cepat membentuk bola hampir simetris, sedangkan gangguan mode lambat hanya menyebar di dalam dua kerucut sempit searah dan berlawanan $\mathbf{B}_0$. Latihan: hitung sudut maksimum $\alpha_c$ untuk plasma dengan $c_s = v_A / 2$.</p>
  <h4>Batas Cakupan</h4><p>Diagram disajikan untuk plasma homogen tak-terbatas; refleksi dan pembiasan pada batas lapisan memerlukan analisis hukum Snell MHD.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori gelombang (Bab 5–6) sebelum beralih ke kesetimbangan magnetohidrostati (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Mengira kurva kecepatan fase $v_p(\theta)$ berbentuk angka delapan milik Alfvén merupakan bentuk muka gelombang yang terlihat dari sumber titik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kesetimbangan Magnetohidrostatik Satu Dimensi (Pinch)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan kondisi keseimbangan $\mathbf{J}\times\mathbf{B} = \nabla p$ pada konfigurasi silinder dasar: *theta-pinch*, *Z-pinch*, dan *screw-pinch*.</p>
  <details>
  <summary><h3>A. Persamaan Kesetimbangan Umum dan Permukaan Fluks</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sifat geometris fundamental dari $\mathbf{J}\times\mathbf{B} = \nabla p$ bahwa garis medan magnet dan garis arus selalu terletak di permukaan isobarik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan $\mathbf{B}\cdot\nabla p = 0$ dan $\mathbf{J}\cdot\nabla p = 0$ serta menafsirkan maknanya bagi pengurungan magnetik.</p>
  <h4>Poin bahasan</h4><p>Perkalian titik persamaan kesetimbangan dengan $\mathbf{B}$ dan $\mathbf{J}$; pembentukan permukaan magnetik bersarang (*nested magnetic flux surfaces*); konsekuensi topologi torus bagi reaktor fusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan isobarik $p(\mathbf{r}) = \text{konst}$, garis arus $\mathbf{J}$, garis medan magnet $\mathbf{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi kesetimbangan statik: $\mathbf{J}\times\mathbf{B} = \nabla p$, yang langsung menyiratkan $\mathbf{B}\cdot\nabla p = 0$ dan $\mathbf{J}\cdot\nabla p = 0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tekanan plasma bernilai seragam di sepanjang satu garis medan magnet tertutup sehingga untuk menahan plasma panas jauh dari dinding, garis medan harus dililit membentuk permukaan torus. Latihan: tunjukkan mengapa tabung silinder lurus tak dapat mengurung plasma secara sempurna tanpa kerugian ujung.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada plasma statik ($\mathbf{v}=0$) bertekanan isotropik; rotasi toroidal cepat dibahas sebagai catatan tambahan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi konfigurasi *pinch* (Subbab 7.B–7.E) dan kesetimbangan tokamak (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathbf{B}$ dan $\mathbf{J}$ selalu saling tegak lurus dalam kesetimbangan; hanya komponen arus tegak lurus $\mathbf{J}_\perp$ yang menghasilkan gaya pengurung.</p>
  </details>
  <details>
  <summary><h3>B. Konfigurasi Theta-Pinch ($\theta$-Pinch)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis plasma silinder dengan medan magnet aksial $B_z(r)$ yang dikurung oleh arus azimutal diamagnetik $J_\theta(r)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung keseimbangan tekanan radial $p(r) + B_z^2(r)/(2\mu_0) = B_0^2/(2\mu_0)$.</p>
  <h4>Poin bahasan</h4><p>Geometri koil solenoida; tiadanya kelengkungan garis medan ($\boldsymbol{\kappa} = 0$); efek diamagnetisme plasma; definisi $\beta(r)$ lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan aksial eksternal $B_0$, medan dalam plasma $B_z(r)$, arus azimutal $J_\theta(r) = -\frac{1}{\mu_0}\frac{dB_z}{dr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan keseimbangan radial: $\frac{d}{dr}\left(p + \frac{B_z^2}{2\mu_0}\right) = 0 \implies p(r) = \frac{B_0^2 - B_z^2(r)}{2\mu_0}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk plasma $\beta = 0{,}50$ pada medan luar $B_0 = 2{,}0\text{ T}$, tekanan pusat adalah $p(0) = 0{,}796\text{ MPa}$ dan medan di pusat teredam menjadi $B_z(0) = \sqrt{0{,}5}\,B_0 = 1{,}414\text{ T}$. Latihan: hitung profil $B_z(r)$ jika profil tekanan berupa parabola $p(r) = p_0(1 - r^2/a^2)$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kehilangan plasma aksial dari kedua ujung terbuka solenoida.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding stabil bagi *Z-pinch* (Subbab 7.C) yang memiliki tegangan kelengkungan.</p>
  <h4>Kesalahan umum</h4><p>Melupakan sifat diamagnetik sehingga keliru menggambar medan $B_z(r)$ lebih kuat di pusat plasma daripada di luar.</p>
  </details>
  <details>
  <summary><h3>C. Konfigurasi Z-Pinch dan Relasi Bennett</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengurungan mandiri (*self-confinement*) plasma silinder oleh arus listrik aksial $I_z$ yang melaluinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi Bennett $I_z^2 = \frac{8\pi}{\mu_0} N k_B (T_e + T_i)$.</p>
  <h4>Poin bahasan</h4><p>Medan magnet azimutal $B_\theta(r)$; peran bersamaan tekanan dan tegangan kelengkungan magnetik; integrasi keseimbangan radial dengan *integration by parts* untuk memperoleh arus Bennett.</p>
  <h4>Definisi &amp; notasi</h4><p>Arus aksial total $I_z$ (A), kerapatan partikel per satuan panjang $N = \int_0^a 2\pi r n(r)\,dr$ ($\text{m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan radial: $\frac{dp}{dr} + \frac{B_\theta}{\mu_0 r}\frac{d(rB_\theta)}{dr} = 0$, yang terintegrasi menjadi Relasi Bennett $\frac{\mu_0 I_z^2}{8\pi} = \int_0^a 2\pi r p(r)\,dr = N k_B (T_e + T_i)$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plasma Z-pinch seragam dengan $N = 10^{19}\text{ m}^{-1}$ dan $T_e = T_i = 1\text{ keV}$ membutuhkan arus aksial tepat $I_z = 253{,}1\text{ kA}$. Latihan: buktikan bahwa untuk Z-pinch dengan rapat arus seragam $J_0$, profil tekanan berbentuk parabola $p(r) = \frac{\mu_0 I_z^2}{4\pi^2 a^2}(1 - r^2/a^2)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci dinamika *Z-pinch* cepat atau target fusi inersia (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar fisik bagi ketidakstabilan *sausage* dan *kink* yang menghancurkan Z-pinch (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku tegangan kelengkungan $B_\theta^2/(\mu_0 r)$ sehingga gagal memperoleh faktor $8\pi$ eksak pada relasi Bennett [S-2].</p>
  </details>
  <details>
  <summary><h3>D. Screw-Pinch dan Profil Kesetimbangan Umum Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kedua komponen medan $B_z(r)$ dan $B_\theta(r)$ untuk menstabilkan plasma sekaligus mengurung tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan keseimbangan umum silinder dan mendefinisikan *safety factor* silinder $q(r)$.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gabungan $\theta$-pinch dan $Z$-pinch; garis medan heliks; panjang lilitan $L = 2\pi R_0$; definisi faktor keamanan $q(r) = \frac{r B_z}{R_0 B_\theta}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan (*safety factor*) $q(r)$, jari-jari mayor ekuivalen $R_0$, jari-jari minor plasma $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan radial screw-pinch: $\frac{d}{dr}\left(p + \frac{B_z^2 + B_\theta^2}{2\mu_0}\right) + \frac{B_\theta^2}{\mu_0 r} = 0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silinder periodik $R_0 = 2\text{ m}, a = 0{,}5\text{ m}, B_z = 4\text{ T}$, untuk menjaga $q(a) = 3$, medan azimutal tepi maksimum adalah $B_\theta(a) = 0{,}333\text{ T}$. Latihan: verifikasi bahwa persamaan di atas tereduksi menjadi $\theta$-pinch saat $B_\theta=0$ dan menjadi Z-pinch saat $B_z=0$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan geometri silinder periodik lurus tanpa koreksi toroidalitas $R_0/a$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari *pinch* 1D menuju tokamak toroidal (Bab 8) dan batas Kruskal–Shafranov (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara medan toroidal $B_\phi$ ($\approx B_z$) dan medan poloidal $B_\theta$ pada pembilang dan penyebut faktor keamanan $q$ [S-3].</p>
  </details>
  <details>
  <summary><h3>E. Medan Bebas-Gaya (Force-Free Fields)</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari keadaan khusus plasma bertekanan sangat rendah ($\beta \ll 1$) di mana arus listrik mengalir sejajar penuh dengan garis medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan persamaan Beltrami $\nabla\times\mathbf{B} = \alpha\mathbf{B}$ dan memeriksa syarat konstanitas $\alpha$ sepanjang garis medan.</p>
  <h4>Poin bahasan</h4><p>Kondisi $\mathbf{J}\times\mathbf{B} = 0 \implies \nabla\times\mathbf{B} = \alpha(\mathbf{r})\mathbf{B}$; bukti $\mathbf{B}\cdot\nabla\alpha = 0$; medan linier-force-free (Beltrami) dengan $\alpha = \text{konst}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter puntiran *force-free* $\alpha$ ($\text{m}^{-1}$), medan potensial ($\alpha = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mengambil divergensi $\nabla\times\mathbf{B} = \alpha\mathbf{B}$ menghasilkan $\mathbf{B}\cdot\nabla\alpha = 0$ [S-5]. Solusi silinder liniernya melibatkan fungsi Bessel $B_z = B_0 J_0(\alpha r)$ dan $B_\theta = B_0 J_1(\alpha r)$ (model Lundquist).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: struktur medan magnet di korona matahari di atas daerah aktif sangat mendekati keadaan *force-free* karena $\beta \sim 10^{-3}$ [S-5]. Latihan: tunjukkan bahwa medan potensial vakum ($\mathbf{J}=0$) merupakan kasus khusus $\alpha = 0$ dengan energi magnetik minimum.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan numerik ekstrapolasi medan korona non-linear.</p>
  <h4>Keterkaitan</h4><p>Menyediakan model struktur medan lengkung korona yang dipakai kembali pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $\alpha$ boleh berubah bebas di sepanjang satu garis medan tunggal; itu melanggar syarat $\nabla\cdot\mathbf{B}=0$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kesetimbangan Toroidal dan Pengantar Tokamak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kesetimbangan MHD ke geometri toroidal aksisimetris melalui persamaan Grad–Shafranov serta menjelaskan konsep *hoop force* dan keseimbangan vertikal.</p>
  <details>
  <summary><h3>A. Efek Kelengkungan Toroidal dan Gaya Mengembang (Hoop Force)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa plasma toroidal murni dengan $B_\phi \propto 1/R$ tidak bisa berada dalam kesetimbangan tanpa medan poloidal dan vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan mekanisme *drift* pemisahan muatan ($\nabla B$ + kelengkungan) serta tiga sumber gaya ekspansi radial mayor.</p>
  <h4>Poin bahasan</h4><p>Peluruhan medan toroidal $B_\phi(R) = B_0 R_0 / R$; gaya ekspansi tekanan plasma (*tire-tube force*), gaya *hoop* arus toroidal $I_p$, dan ketidakseimbangan tekanan $B_\phi$; kebutuhan medan vertikal luar $B_V$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari mayor $R$, jari-jari minor $a$, rasio aspek $A = R_0/a$, medan magnet vertikal luar $B_V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan gaya *hoop* per satuan panjang pada tokamak berasio aspek besar: $F_R \approx \frac{\mu_0 I_p^2}{4\pi R_0}\left(\ln\frac{8R_0}{a} + \beta_p + \frac{l_i}{2} - \frac{3}{2}\right)$, diseimbangkan oleh gaya Lorentz $-I_p B_V$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tokamak dengan $I_p = 1\text{ MA}, R_0 = 2\text{ m}, a = 0{,}5\text{ m}, \beta_p = 0{,}5, l_i = 1$, diperoleh medan vertikal penyeimbang $B_V \approx 0{,}25$–$0{,}35\text{ T}$. Latihan: jelaskan ke arah mana gaya $I_p \hat{\boldsymbol{\phi}} \times B_V \hat{\mathbf{z}}$ bekerja agar menahan plasma ke dalam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kumparan superkonduktor atau sistem pendinginan tokamak (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Mengangkat screw-pinch 1D (Bab 7.D) ke konfigurasi reaktor toroidal nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan toroidal $B_\phi$ saja sudah cukup mengurung plasma toroidal tanpa arus poloidal/toroidal $I_p$ [S-3].</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Fluks Poloidal $\psi$ dan Persamaan Grad–Shafranov</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial parsial eliptik 2D utama bagi kesetimbangan MHD toroidal aksisimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan $\mathbf{B}$ dalam fungsi fluks poloidal $\psi(R,Z)$ dan menuliskan persamaan Grad–Shafranov secara tepat.</p>
  <h4>Poin bahasan</h4><p>Definisi koordinat silinder $(R, \phi, Z)$; syarat $\partial/\partial\phi = 0$; konstruksi $\mathbf{B} = \frac{1}{R}(\nabla\psi\times\hat{\boldsymbol{\phi}}) + \frac{F(\psi)}{R}\hat{\boldsymbol{\phi}}$; penurunan operator $\Delta^*\psi$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi fluks poloidal $\psi(R,Z)$ ($\text{Wb/rad}$), fungsi arus poloidal $F(\psi) = R B_\phi$, operator Grad–Shafranov $\Delta^*\psi = R\frac{\partial}{\partial R}\left(\frac{1}{R}\frac{\partial\psi}{\partial R}\right) + \frac{\partial^2\psi}{\partial Z^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Grad–Shafranov: $\Delta^*\psi = -\mu_0 R^2 \frac{dp}{d\psi} - F\frac{dF}{d\psi}$ [S-2]. Kedua fungsi bebas profil $p(\psi)$ dan $F(\psi)$ menentukan seluruh kesetimbangan tokamak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa bahwa garis medan magnet selalu menempel pada permukaan $\psi = \text{konst}$ karena $\mathbf{B}\cdot\nabla\psi = 0$. Latihan: tunjukkan bahwa rapat arus toroidal diberikan langsung oleh $J_\phi = -\frac{1}{\mu_0 R}\Delta^*\psi$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk konfigurasi aksisimetris 2D tanpa aliran makroskopik maupun tekanan anisotropik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan standar seluruh simulasi dan pemetaan kesetimbangan tokamak modern (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda operator $\Delta^*$ dengan Laplacian silinder biasa $\nabla^2$; terdapat tanda minus pada suku turunan pertama $-\frac{1}{R}\frac{\partial\psi}{\partial R}$ [S-2].</p>
  </details>
  <details>
  <summary><h3>C. Solusi Analitis Solov'ev untuk Tokamak Penampang-D</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan solusi analitis eksak sederhana dari persamaan Grad–Shafranov ketika $dp/d\psi$ dan $F\,dF/d\psi$ konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi bentuk kontur permukaan fluks $\psi(R,Z)$ termasuk elongasi $\kappa$ dan triangularitas $\delta$.</p>
  <h4>Poin bahasan</h4><p>Asumsi profil linier $p'(\psi) = c_1$ dan $FF'(\psi) = c_2$; bentuk polinomial tertutup $\psi(R,Z)$; interpretasi titik-X (*X-point*) divertor dan bentuk penampang-D.</p>
  <h4>Definisi &amp; notasi</h4><p>Elongasi vertikal $\kappa = b/a$, triangularitas $\delta$, fluks ternormalisasi $\psi_n = (\psi-\psi_{\text{axis}})/(\psi_{\text{edge}}-\psi_{\text{axis}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi klasik Solov'ev: $\psi(R,Z) = \frac{\psi_0}{a^2 R_0^2}\left[\frac{R^2 Z^2}{\kappa^2} + \frac{1}{4}(R^2 - R_0^2)^2\right]$ (untuk kasus $c_2 = 0$) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: hitung nilai $\psi$ di pusat magnetik $(R_0, 0)$ (tepat bernilai $0$) dan di batas luar $(R_0 \pm a, 0)$ untuk memeriksa kesimetrisan kontur. Latihan: turunkan nilai $dp/d\psi$ yang bersesuaian dengan solusi Solov'ev di atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mampu memodelkan profil tekanan dan arus tepi realistis tanpa menambah suku solusi homogen tambahan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan cara menghubungkan persamaan abstrak Grad–Shafranov dengan bentuk penampang tokamak nyata (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bentuk elongasi $\kappa > 1$ stabil secara otomatis; penampang memanjang justru memunculkan ketidakstabilan vertikal yang butuh kendali umpan balik aktif.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Shafranov pada Plasma Bertekanan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran keluar sumbu magnetik plasma ke arah jari-jari mayor $R$ yang lebih besar saat tekanan $\beta$ dinaikkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal fisis pergeseran Shafranov $\Delta_S$ dan memperkirakan ketergantungannya pada $\beta_p$.</p>
  <h4>Poin bahasan</h4><p>Kompresi permukaan fluks magnetik di sisi luar ($R > R_0$) oleh gaya ekspansi tekanan; peningkatan kerapatan garis medan poloidal di sisi luar; definisi $\beta$ toroidal vs poloidal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran Shafranov $\Delta_S$, beta poloidal $\beta_p = \frac{2\mu_0\langle p\rangle}{B_\theta(a)^2}$, induktansi internal $l_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi orde pertama: $\frac{\Delta_S}{a} \approx \frac{a}{2R_0}\left(\beta_p + \frac{l_i}{2} - \frac{1}{2}\right)$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $a/R_0 = 0{,}30$, $\beta_p = 1{,}0$, dan $l_i = 1{,}0$, pergeseran pusat magnetik mencapai $\Delta_S/a \approx 0{,}15$ (sekitar $15\%$ dari jari-jari minor plasma). Latihan: jelaskan batas *equilibrium beta limit* ketika $\Delta_S$ memicu munculnya titik-X di sisi dalam torus.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan aproksimasi rasio aspek besar ($a/R_0 \ll 1$) untuk intuisi fisis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa profil suhu dan kerapatan tokamak tidak tepat simetris terhadap pusat geometris bejana.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pergeseran Shafranov saat membaca profil diagnostik *Thomson scattering* di sepanjang jari-jari mayor.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Kinerja Pengurungan: $\beta_T$, $\beta_N$, dan Faktor Keamanan $q$</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga angka pencapaian utama yang memantau kestabilan kesetimbangan MHD di reaktor tokamak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\beta$ toroidal, batas Troyon $\beta_N$, dan faktor keamanan tepi $q_{95}$.</p>
  <h4>Poin bahasan</h4><p>Definisi $\beta_T = 2\mu_0\langle p\rangle / B_0^2$; skala batas operasional Troyon $\beta_N = \beta_T[\%]\frac{a B_0}{I_p[\text{MA}]}$; kaitan langsung dengan stabilitas MHD Bab 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Beta toroidal $\beta_T$, beta ternormalisasi Troyon $\beta_N$, arus plasma $I_p$ (MA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas empiris/teoretis Troyon: $\beta_{T,\text{maks}}[\%] \approx g\frac{I_p[\text{MA}]}{a[\text{m}]B_0[\text{T}]}$ dengan faktor $g \approx 2{,}8$–$3{,}5$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada tokamak sekelas ITER ($I_p = 15\text{ MA}, a = 2\text{ m}, B_0 = 5{,}3\text{ T}$), nilai $I_p/(aB_0) = 1{,}42$, sehingga batas Troyon $g=2{,}8$ memberi $\beta_{T,\text{maks}} \approx 4{,}0\%$. Latihan: hitung nilai $\beta_N$ jika sebuah tokamak $I_p=2\text{ MA}, a=0{,}6\text{ m}, B_0=2{,}5\text{ T}$ beroperasi pada $\beta_T = 3{,}0\%$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan parameter ringkasan MHD tanpa membahas kinerja energi fusi $Q$ atau waktu pengurungan energi $\tau_E$ (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari kesetimbangan (Bab 8) menuju ketidakstabilan makroskopik (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai $\beta_p$ (poloidal) dengan $\beta_T$ (toroidal); pada tokamak nilai $\beta_p$ bisa orde 1 sementara $\beta_T$ hanya beberapa persen [S-3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ketidakstabilan MHD Sederhana: Interchange dan Rayleigh–Taylor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas prinsip energi potensial $\delta W$ dalam MHD ideal dan menurunkan dua ketidakstabilan paling mendasar akibat interaksi gradien tekanan dengan kelengkungan medan atau gravitasi.</p>
  <details>
  <summary><h3>A. Metode Mode Normal dan Prinsip Energi $\delta W$</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua kerangka kerja utama untuk menguji apakah suatu kesetimbangan MHD stabil atau tidak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat stabilitas menurut perubahan energi potensial $\delta W$ dan sifat *self-adjoint* operator gaya MHD.</p>
  <h4>Poin bahasan</h4><p>Konsep vektor perpindahan plasma $\boldsymbol{\xi}(\mathbf{r}, t)$; persamaan gerak terlinearisasi $\rho\ddot{\boldsymbol{\xi}} = \mathbf{F}(\boldsymbol{\xi})$; sifat bilangan eigen real $\omega^2$; teorema energi Bernstein.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor perpindahan Lagrangian $\boldsymbol{\xi}$ (m), energi potensial gangguan $\delta W = -\frac{1}{2}\int \boldsymbol{\xi}\cdot\mathbf{F}(\boldsymbol{\xi})\,dV$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat perlu dan cukup kestabilan MHD ideal: $\delta W[\boldsymbol{\xi}] \ge 0$ untuk seluruh perpindahan $\boldsymbol{\xi}$ yang memenuhi syarat batas; jika terdapat satu saja $\boldsymbol{\xi}$ dengan $\delta W < 0$, plasma tidak stabil [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: energi kinetik positif memastikan $\omega^2 = \delta W / K$, sehingga $\delta W < 0 \implies \omega = \pm i\gamma$ memicu pertumbuhan eksponensial $\exp(\gamma t)$. Latihan: jelaskan mengapa MHD ideal tidak mengenal *overstability* (osilasi yang bertumbuh) murni pada sistem statik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan integral permukaan vakum untuk mode *free-boundary* penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat ukur kestabilan bagi seluruh bab ketidakstabilan (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap sistem stabil hanya karena satu pola perpindahan tebakan menghasilkan $\delta W > 0$; kestabilan menuntut $\delta W \ge 0$ untuk **semua** pola yang diizinkan [S-2].</p>
  </details>
  <details>
  <summary><h3>B. Ketidakstabilan Rayleigh–Taylor Bermedan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fluida berat yang ditahan oleh fluida ringan di bawah pengaruh gravitasi $\mathbf{g}$ dan medan magnet horizontal stabilisator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan laju pertumbuhan $\gamma$ termasuk efek penstabil tegangan garis medan magnet.</p>
  <h4>Poin bahasan</h4><p>Peran gaya gravitasi efektif pada plasma melengkung ($g_{\text{eff}} \sim v_{th}^2/R_c$); pemisahan mode *interchange* ($\mathbf{k}\cdot\mathbf{B}_0 = 0$) vs mode melengkungkan garis medan ($\mathbf{k}\cdot\mathbf{B}_0 \neq 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Percepatan gravitasi $g$, beda rapat massa $\Delta\rho = \rho_2 - \rho_1$, panjang gelombang gangguan $k = 2\pi/\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk antarmuka tajam dengan medan horizontal seragam $B_0$: $\omega^2 = -gk\frac{\rho_2-\rho_1}{\rho_2+\rho_1} + \frac{2(\mathbf{k}\cdot\mathbf{B}_0)^2}{\mu_0(\rho_2+\rho_1)}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mode gangguan yang melintang sejajar medan ($\mathbf{k}\perp\mathbf{B}_0$) tidak mendapat gaya pemulih tegangan sehingga tumbuh murni dengan $\gamma = \sqrt{gk A_T}$ (bilangan Atwood $A_T$). Latihan: hitung panjang gelombang kritis $\lambda_c$ yang mulai terstabilkan oleh medan $B_0$ jika $\mathbf{k}\parallel\mathbf{B}_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan antarmuka tajam tak-terbatas; efek gradien kerapatan halus (kriteria Suydam/Newcomb) tidak diturunkan lengkap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan intuisi gravitasi dengan ketidakstabilan *interchange* pada medan magnet lengkung (Subbab 9.C).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan medan magnet seragam mampu menstabilkan gangguan yang memiliki $\mathbf{k}\cdot\mathbf{B}_0 = 0$ [S-1].</p>
  </details>
  <details>
  <summary><h3>C. Ketidakstabilan Interchange (Flute Mode) dan Kriteria Kelengkungan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketidakstabilan pertukaran dua tabung fluks magnetik bermuatan plasma bertekanan tinggi dan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu geometri medan magnet memiliki kelengkungan 'baik' (*good curvature*) atau 'buruk' (*bad curvature*).</p>
  <h4>Poin bahasan</h4><p>Konsep pertukaran adiabatik dua tabung fluks bervolume $V = \oint dl/B$; energi plasma $\delta W_p$ dan energi magnetik; kriteria stabilitas $\nabla p \cdot \boldsymbol{\kappa} < 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor kelengkungan $\boldsymbol{\kappa} = (\hat{\mathbf{b}}\cdot\nabla)\hat{\mathbf{b}}$, volume spesifik tabung fluks $U = \oint dl/B$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada *good curvature*, pusat kelengkungan menjauhi plasma bertekanan tinggi ($\nabla p\cdot\boldsymbol{\kappa} < 0$); pada *bad curvature* (seperti sisi luar tokamak dan *mirror*), $\nabla p\cdot\boldsymbol{\kappa} > 0$ sehingga pertukaran menurunkan energi sistem (tidak stabil) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada bejana *magnetic mirror* sederhana, garis medan melengkung cembung ke luar sehingga tekanan pusat mendorong plasma keluar melalui mode *flute*. Latihan: gambarkan arah $\nabla p$ dan $\boldsymbol{\kappa}$ pada sisi dalam (*high-field side*) dan sisi luar (*low-field side*) tokamak.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek stabilisasi *finite Larmor radius* (FLR) pada mode gelombang pendek.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci perancangan sumur magnetik (*minimum-B*) dan pemahaman mode *ballooning* (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menukar makna *good* dan *bad curvature*: medan cekung ke arah plasma (minimum-B) adalah **baik/stabil**, bukan buruk [S-2].</p>
  </details>
  <details>
  <summary><h3>D. Energi Pergeseran Tabung Fluks Secara Kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perubahan energi total $\delta W$ akibat pertukaran dua tabung fluks bertekanan $p$ dan volume $V = \oint dl/B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan kriteria stabilitas $\delta(pV^\gamma)\,\delta V > 0$ untuk memeriksa profil tekanan plasma.</p>
  <h4>Poin bahasan</h4><p>Konservasi fluks $\Phi = B\,dA$; perubahan energi dalam $W = \frac{pV}{\gamma-1}$; perhitungan ekspansi adiabatik saat dua tabung bertukar tempat; reduksi ke kriteria $\frac{dp}{dr} + \gamma p\frac{1}{V}\frac{dV}{dr} > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume tabung fluks persatuan fluks $V = \oint \frac{dl}{B}$, indeks adiabatik $\gamma = 5/3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan energi pertukaran sebanding dengan $\delta W \propto \delta p\,\delta V + \gamma\frac{p}{V}(\delta V)^2 = V^{-\gamma}\delta(pV^\gamma)\,\delta V$ [S-1]. Stabilitas tercapai jika $\delta p / p > -\gamma\,\delta V / V$ (bila $\delta V > 0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dalam magnetosfer dipol bumi ($B \propto r^{-3}, L \propto r$), volume tabung fluks tumbuh cepat sebagai $V \propto r^4$, sehingga stabilitas *interchange* menuntut tekanan meluruh tidak lebih curam daripada $p \propto r^{-4\gamma} = r^{-20/3} \approx r^{-6{,}67}$ [S-5]! Latihan: periksa apakah profil tekanan $p \propto r^{-4}$ di sabuk radiasi bumi stabil terhadap *interchange*.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada plasma ideal yang memenuhi kompresi adiabatik tanpa pertukaran panas ke dinding.</p>
  <h4>Keterkaitan</h4><p>Mengkaitkan langsung konsep stabilitas *interchange* dengan fisika magnetosfer bumi pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gradien tekanan negatif $dp/dr < 0$ pasti memicu *interchange*; jika kompresibilitas adiabatik cukup kuat ($V$ bertambah cepat), plasma tetap dapat stabil.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Stabilitas Z-Pinch terhadap Mode Sausage ($m=0$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat stabilitas mode *sausage* aksisimetris yang mencekik kolom plasma Z-pinch menjadi seperti untaian sosis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peningkatan tekanan magnetik pada leher cekikan dan menjelaskan mekanisme penguatan instabilitas.</p>
  <h4>Poin bahasan</h4><p>Mekanisme cekikan: jari-jari mengecil $\to B_\theta \propto 1/r$ melonjak $\to p_m \propto 1/r^2$ mencekik makin kuat; fungsi medan aksial $B_z$ internal sebagai tulang punggung penstabil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan mode azimutal $m = 0$ (*sausage*), rasio jari-jari plasma terhadap dinding, medan aksial penstabil $B_z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada *Z-pinch* dengan kulit tipis bertekanan seragam, penambahan medan aksial internal $B_z$ menstabilkan mode $m=0$ jika memenuhi $B_z^2 > \frac{1}{2} B_\theta(a)^2$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah Z-pinch memiliki medan azimutal permukaan $B_\theta(a) = 1{,}0\text{ T}$, dibutuhkan medan aksial minimal $B_z = 0{,}707\text{ T}$ untuk meredam mode *sausage* $m=0$. Latihan: jelaskan mengapa peningkatan tekanan termal adiabatik saat plasma terceklik ($p \propto r^{-2\gamma}$) tidak cukup mengimbangi kenaikan $p_m \propto r^{-2}$ tanpa $B_z$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mode $m=0$ pada model permukaan arus tipis; mode $m=1$ dibahas tuntas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama peralihan dari Z-pinch murni menuju screw-pinch dan tokamak (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira mode *sausage* dapat distabilkan hanya dengan menaikkan arus aksial $I_z$; arus yang makin besar justru mempercepat laju pertumbuhan cekikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Ketidakstabilan Kink, Ballooning, dan Batas Kruskal–Shafranov</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas ketidakstabilan makroskopik utama yang didorong arus listrik (kink $m=1$) serta kombinasi tekanan-kelengkungan (ballooning) yang menentukan batas operasi reaktor fusi.</p>
  <details>
  <summary><h3>A. Ketidakstabilan Kink ($m=1$) pada Kolom Plasma Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa kolom plasma beraliran arus listrik melengkung ke samping (*kink*) saat diganggu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan peran kepadatan garis medan $B_\theta$ di sisi cekung dibandingkan sisi cembung tekukan.</p>
  <h4>Poin bahasan</h4><p>Gangguan heliks $\exp[i(m\theta - kz)]$; konsentrasi $B_\theta$ di sisi dalam tekukan mendorong tekukan makin parah; peran tegangan medan aksial $B_z$ menahan pembengkokan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan mode poloidal $m=1$, bilangan mode toroidal $n$, panjang gelombang aksial $\lambda = 2\pi R_0 / n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi penggerak *kink* sebanding dengan gradien arus toroidal $J_\parallel$; stabilisasi muncul bila panjang lilitan garis medan melebihi panjang kolom plasma ($q > 1$) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila kolom plasma $Z$-pinch menekuk dengan jari-jari kelengkungan lokal $R_c$, tekanan magnetik di sisi dalam melonjak sedangkan di sisi luar melemah, mendorong pertumbuhan eksponensial dalam skala waktu Alfvén ($\sim \mu\text{s}$). Latihan: gambarkan distribusi kerapatan garis $B_\theta$ di sisi cekung dan cembung suatu kolom plasma yang melengkung.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas mode *kink* ideal; ketidakstabilan *resistive tearing mode* dibahas singkat pada Subbab 10.D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis *sausage* $m=0$ dari Bab 9.E ke mode pengganggu paling berbahaya $m=1$.</p>
  <h4>Kesalahan umum</h4><p>Mengira penambahan dinding konduktor jauh dapat menstabilkan *kink* secara penuh; dinding hanya efektif bila dipasang sangat dekat ke tepi plasma ($b/a \lesssim 1{,}2$–$1{,}5$) [S-2].</p>
  </details>
  <details>
  <summary><h3>B. Batas Keamanan Kruskal–Shafranov ($q > 1$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas atas arus plasma toroidal maksimum yang boleh mengalir dalam silinder periodik/tokamak sebelum mode $m=1, n=1$ meledak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung arus Kruskal–Shafranov maksimum $I_{\text{KS}}$ untuk dimensi tokamak tertentu.</p>
  <h4>Poin bahasan</h4><p>Syarat resonansi heliks $m = n q(a)$; kasus paling berbahaya $m=1, n=1$; ungkapan eksak $I_{\text{KS}} = \frac{2\pi a^2 B_z}{\mu_0 R_0}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan tepi $q(a) = \frac{a B_z}{R_0 B_\theta(a)}$, arus batas Kruskal–Shafranov $I_{\text{KS}}$ (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria stabilitas eksternal *kink* $m=1, n=1$: $q(a) > 1 \iff I_p < I_{\text{KS}} = \frac{2\pi a^2 B_0}{\mu_0 R_0}$ [S-3]. Dalam praktik tokamak, margin aman operasional adalah $q(a) \gtrsim 2$–$3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tokamak berjari-jari $a=0{,}5\text{ m}, R_0=2{,}0\text{ m}, B_0=4{,}0\text{ T}$, batas Kruskal–Shafranov adalah $I_{\text{KS}} = \frac{2\pi(0{,}25)(4{,}0)}{(4\pi\times 10^{-7})(2{,}0)} = 2{,}50\text{ MA}$, sehingga arus aman pada $q=3$ sekitar $0{,}83\text{ MA}$. Latihan: hitung $I_{\text{KS}}$ untuk ITER ($a=2{,}0\text{ m}, R_0=6{,}2\text{ m}, B_0=5{,}3\text{ T}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Menggunakan aproksimasi penampang lingkaran dan rasio aspek besar; faktor elongasi $\kappa$ menaikkan kapasitas arus secara nyata.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal fisis faktor keamanan $q$ yang sebelumnya diperkenalkan pada Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Melanggar batas $q(a) < 1$ lalu menyalahkan ketidakstabilan termal; *disruption* akibat $q(a) < 2$ adalah ketidakstabilan MHD keras [S-3].</p>
  </details>
  <details>
  <summary><h3>C. Ketidakstabilan Ballooning di Sisi Medan Lemah Tokamak</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan ketidakstabilan yang terlokalisasi di sisi luar (*low-field side*) tokamak tempat tekanan plasma mendorong garis medan melengkung cembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan persaingan antara dorongan *bad curvature* dan gaya pemulih pelengkungan garis medan pada mode *ballooning*.</p>
  <h4>Poin bahasan</h4><p>Kontras sisi dalam (*good curvature*) dan sisi luar (*bad curvature*); modulasi amplitudo gangguan sepanjang garis medan; kaitan dengan batas $\beta_T$ Troyon.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan gelombang toroidal tinggi $n \gg 1$, parameter *shear* magnetik $s = \frac{r}{q}\frac{dq}{dr}$, parameter tekanan ternormalisasi $\alpha = -\frac{2\mu_0 R_0 q^2}{B^2}\frac{dp}{dr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter dorongan *ballooning*: $\alpha = -\frac{2\mu_0 R_0 q^2}{B^2}\frac{dp}{dr}$ [S-2]. Ketika $\alpha$ melampaui ambang kritis bergantung *shear* $s$, mode tumbuh terlokalisasi di sisi luar torus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada penampang tepi tokamak mode-H (*pedestal*), gradien tekanan $dp/dr$ sangat curam sehingga batas *peeling-ballooning* memicu letusan periodik *Edge Localized Modes* (ELM). Latihan: jelaskan mengapa *magnetic shear* tinggi $s > 0$ memperbesar energi pelengkungan garis medan dan membantu menstabilkan mode *ballooning*.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi *ballooning* penuh maupun persamaan diferensial ordinernya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kelengkungan Bab 9.C dengan batas kinerja $\beta$ Bab 8.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira mode *ballooning* merata mengelilingi seluruh torus seperti mode *interchange*; amplitudonya terkonsentrasi kuat di sisi luar ($\theta \approx 0$).</p>
  </details>
  <details>
  <summary><h3>D. Ketidakstabilan Resistif: Tearing Mode dan Pulau Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana resistivitas kecil memungkinkan garis medan putus dan tersambung ulang membentuk pulau magnetik (*magnetic islands*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan topologi permukaan fluks di sekitar permukaan rasional $q = m/n$ dan akibatnya bagi pengurungan.</p>
  <h4>Poin bahasan</h4><p>Definisi permukaan resonansi $\mathbf{k}\cdot\mathbf{B}_0 = 0 \iff q(r_s) = m/n$; parameter indeks stabilitas $\Delta'$; hubungan lebar pulau magnetik $w \propto \sqrt{B_{1r}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan resonansi $r_s$, lebar pulau magnetik $w$, parameter loncatan logaritmik $\Delta'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar penuh pulau magnetik pada permukaan rasional $q = m/n$: $w = 4\sqrt{\frac{r_s B_{1r}}{m B_\theta (q'/q)}}$ [S-3]. Jika $\Delta' > 0$, mode *tearing* tumbuh tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembentukan pulau magnetik $m=2, n=1$ di tokamak menyambungkan daerah panas dalam dengan daerah dingin luar sehingga suhu lokal mendatar (*temperature flattening*) dan memicu risiko *disruption*. Latihan: hitung perbandingan lebar pulau jika amplitudo medan radial gangguan $B_{1r}$ naik $4$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas skala dasar tanpa menurunkan persamaan Rutherford non-linear.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep difusi/rekoneksi Bab 4 dengan stabilitas tokamak Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju pertumbuhan *tearing mode* secepat waktu Alfvén $\tau_A$; skala waktunya adalah hibrid $\tau_A^{2/5}\tau_R^{3/5}$ (jauh lebih lambat dari mode ideal) [S-2].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Stabilitas MHD: Ideal vs Resistif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta klasifikasi terpadu bagi seluruh ketidakstabilan MHD yang dibahas pada Bab 9–10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumber energi penggerak (*pressure-driven* vs *current-driven*) dan mekanisme penstabil utama tiap mode.</p>
  <h4>Poin bahasan</h4><p>Tabel taksonomi mode *Rayleigh–Taylor*, *interchange*, *sausage*, *kink*, *ballooning*, dan *tearing*; perbandingan skala waktu pertumbuhan $\tau_A$ vs $\tau_R$.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode berbasis tekanan (*pressure-driven*), mode berbasis arus (*current-driven*), skala waktu Alfvén $\tau_A = L/v_A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus baru; protokol diagnostik membedakan (1) apakah terjadi perubahan topologi permukaan fluks? (ya = resistif), (2) apakah pemicu utamanya $J_\parallel$ atau $\nabla p\cdot\boldsymbol{\kappa}$? [S-2], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mode *kink* eksternal ($m=1, n=1$) adalah *current-driven ideal*, mode *ballooning* adalah *pressure-driven ideal*, dan *tearing* adalah *current-driven resistif*. Latihan: klasifikasikan ketidakstabilan Rayleigh–Taylor bermedan magnet dan *sausage* $m=0$ ke dalam matriks tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketidakstabilan kinetik (*microinstabilities*) seperti ITG atau ETG yang mengatur transpor turbulen mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Menutup inti teori stabilitas sebelum beralih ke gelombang kejut (Bab 11) dan aplikasi astrofisika/laboratorium (Bab 12–15).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan *instability* magnetosfer atau matahari sebagai gangguan termal biasa tanpa memeriksa peran topologi dan arus listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Diskontinuitas dan Gelombang Kejut MHD</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeneralisasi kondisi lompatan Rankine–Hugoniot dari gas dinamika ke fluida bermedan magnet, membedakan empat jenis diskontinuitas MHD serta gelombang kejut tegak lurus dan miring.</p>
  <details>
  <summary><h3>A. Kondisi Lompatan Rankine–Hugoniot MHD</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kekekalan lintas permukaan kejut tipis stasioner dalam kerangka diam kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan keenam kondisi lompatan massa, momentum, energi, serta kekontinuitas $B_n$ dan $\mathbf{E}_t$.</p>
  <h4>Poin bahasan</h4><p>Integrasi bentuk konservatif Bab 2 melintasi ketebalan tipis $\epsilon \to 0$; notasi lompatan $[f] = f_2 - f_1$; peran kecepatan normal $v_n$ dan tangensial $\mathbf{v}_t$.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi lompatan $[f] = f_2 - f_1$, komponen normal $n$ dan tangensial $t$, fluks massa $m = \rho v_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Enam syarat lompatan MHD: $[\rho v_n] = 0$; $[B_n] = 0$; $[v_n\mathbf{B}_t - B_n\mathbf{v}_t] = 0$; $[\rho v_n^2 + p + \frac{B_t^2}{2\mu_0}] = 0$; $[\rho v_n\mathbf{v}_t - \frac{B_n\mathbf{B}_t}{\mu_0}] = 0$; kekekalan fluks energi total [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: syarat $[B_n] = 0$ langsung berasal dari $\nabla\cdot\mathbf{B} = 0$, sementara $[v_n\mathbf{B}_t - B_n\mathbf{v}_t] = 0$ berasal dari kekontinuitas medan listrik tangensial $\mathbf{E}_t$. Latihan: tunjukkan bahwa pada batas $B = 0$, sistem kembali tepat ke persamaan Rankine–Hugoniot gas biasa.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan lebar zona disipasi kejut sangat tipis dibandingkan skala makroskopik aliran.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi diskontinuitas (Subbab 11.B) dan analisis *bow shock* bumi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat lompatan adiabatik $p\rho^{-\gamma} = \text{konst}$ melintasi kejut kuat; entropi wajib naik ($s_2 > s_1$) di dalam gelombang kejut [S-5].</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Diskontinuitas: Kontak, Tangensial, dan Rotasional</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga jenis diskontinuitas non-kejut yang tidak mengompresi plasma ($[\rho v_n] = 0$ dengan $v_n = 0$ atau $[\rho] = 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan ciri terukur dari diskontinuitas kontak, tangensial, dan rotasional (Alfvén).</p>
  <h4>Poin bahasan</h4><p>Diskontinuitas kontak ($v_n = 0, B_n \neq 0$): hanya kerapatan dan suhu yang melompat; diskontinuitas tangensial ($v_n = 0, B_n = 0$): $[p + p_m] = 0$; diskontinuitas rotasional ($v_n = \pm v_{An}$): vektor $\mathbf{B}_t$ berputar tanpa mengubah besarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Diskontinuitas kontak, diskontinuitas tangensial (seperti magnetopause ideal), diskontinuitas rotasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada diskontinuitas tangensial: $[p + B^2/(2\mu_0)] = 0$ [S-5]. Pada diskontinuitas rotasional: $[\rho] = 0, [p] = 0, [B_t^2] = 0$, dan $v_{n1} = \pm B_n / \sqrt{\mu_0\rho_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: batas magnetopause bumi pada rezim tertutup sering dimodelkan sebagai diskontinuitas tangensial di mana tekanan magnetosheath seimbang dengan tekanan magnetosfer. Latihan: bagaimana cara membedakan diskontinuitas rotasional dari tangensial dengan data satelit magnetometer?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidakstabilan Kelvin–Helmholtz yang dapat merobek diskontinuitas tangensial.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembedaan terhadap gelombang kejut sejati (Subbab 11.C–11.D).</p>
  <h4>Kesalahan umum</h4><p>Mengira perubahan arah vektor $\mathbf{B}$ di ruang antarplanet selalu merupakan gelombang kejut; jika $|B|$ dan $\rho$ konstan, itu adalah diskontinuitas rotasional.</p>
  </details>
  <details>
  <summary><h3>C. Gelombang Kejut Tegak Lurus (Perpendicular Shock)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kondisi lompatan Rankine–Hugoniot ketika medan magnet sepenuhnya sejajar bidang kejut ($B_n = 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio kompresi $r = \rho_2/\rho_1 = B_2/B_1$ pada batas kejut kuat ($M_f \to \infty$).</p>
  <h4>Poin bahasan</h4><p>Reduksi enam persamaan ke satu variabel $r = \rho_2/\rho_1$; hukum pembekuan fluks $B_2/B_1 = r$; batas atas rasio kompresi $r_{\text{maks}} = \frac{\gamma+1}{\gamma-1} = 4$ (untuk $\gamma=5/3$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompresi $r = \rho_2/\rho_1$, bilangan Mach magnetosonik hulu $M_{\text{ms}} = v_1 / \sqrt{v_{A1}^2 + c_{s1}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kejut tegak lurus: $v_1/v_2 = B_2/B_1 = \rho_2/\rho_1 = r$, dan batas kuat ($M_1 \gg 1$) tetap dibatasi $r \le \frac{\gamma+1}{\gamma-1} = 4$ untuk gas monoatomik $\gamma = 5/3$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: *bow shock* di depan bumi saat angin surya membawa medan magnet tegak lurus (IMF $B_z$) memampatkan kerapatan dan medan magnet sekitar faktor $3$ hingga $4$ kali lipat. Latihan: buktikan bahwa pada kejut tegak lurus, kecepatan hulu harus memenuhi $v_1 > \sqrt{v_{A1}^2 + c_{s1}^2}$ agar rasio kompresi $r > 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mekanisme disipasi mikroskopis tak-bertumbukan (seperti refleksi ion) di dalam struktur kejut tipis.</p>
  <h4>Keterkaitan</h4><p>Memberikan model analitis sederhana bagi *bow shock* bumi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan medan magnet menguat tanpa batas saat bilangan Mach naik sangat tinggi; rasio kompresi MHD adiabatik $\gamma=5/3$ berhenti di angka $4$.</p>
  </details>
  <details>
  <summary><h3>D. Gelombang Kejut Miring: Cepat, Lambat, dan Intermediate</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan gelombang kejut ketika medan magnet memotong bidang kejut secara miring ($B_n \neq 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kejut cepat (*fast shock*) di mana $B_t$ membesar dari kejut lambat (*slow shock*) di mana $B_t$ melemah.</p>
  <h4>Poin bahasan</h4><p>Keterkaitan dengan kecepatan karakteristik $v_f, v_{An}, v_s$; sifat *fast shock* (menjauhkan $\mathbf{B}$ dari normal); sifat *slow shock* (mendekatkan $\mathbf{B}$ ke normal); konsep *switch-on* dan *switch-off shock*.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Mach Alfvén normal $M_{An} = v_n / v_{An}$, sudut kejut $\theta_{Bn}$ antara normal kejut dan $\mathbf{B}_1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pembelokan medan: pada *fast shock*, $v_{n1} &gt; v_{f1}$ dan $B_{t2} &gt; B_{t1}$; pada *slow shock*, $v_{s1} &lt; v_{n1} &lt; v_{An1}$ dan $B_{t2} &lt; B_{t1}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kejut cepat muncul pada *bow shock* planet dan ejeksi massa korona (CME); sementara sepasang kejut lambat mendefinisikan batas aliran keluar rekoneksi Petschek di lapisan arus matahari. Latihan: tentukan jenis kejut jika satelit mencatat lonjakan kerapatan namun penurunan besar medan magnet $|\mathbf{B}_2| &lt; |\mathbf{B}_1|$. [S-5]</p>
  <h4>Batas Cakupan</h4><p>Kejut *intermediate* (melintasi $v_{An}$) bersifat tidak stabil secara evolusioner pada banyak rezim dan tidak dibahas rinci. [S-5]</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi gelombang kejut sebelum aplikasi astrofisika dan antariksa (Bab 12 & 14).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh gelombang kejut MHD selalu memperkuat besar medan magnet $|\mathbf{B}|$; *slow shock* justru mengonversi energi magnetik menjadi energi termal/kinetik.</p>
  </details>
  <details>
  <summary><h3>E. Pembentukan Kejut dari Gelombang Amplitudo Besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana puncak gelombang magnetosonik cepat merambat lebih cepat daripada lembahnya (*wave steepening*) hingga membentuk kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir waktu pembentukan kejut dari profil gangguan gelombang awal.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan kecepatan lokal $v_f + v_1$ pada amplitudo; penajaman muka gelombang non-linear; keseimbangan antara *steepening* dan disipasi resistif/viskos.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu penajaman (*steepening time*) $\tau_s$, amplitudo kecepatan awal $\delta v$, panjang gelombang $\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi orde pertama waktu penajaman kejut akustik/magnetosonik cepat pada $\beta \ll 1$: $\tau_s \sim \frac{\lambda}{2\pi\,\delta v}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: letusan korona menimbulkan gangguan dengan $\lambda = 10^8\text{ m}$ dan amplitudo $\delta v = 200\text{ km/s}$, yang menajam menjadi gelombang kejut korona dalam waktu $\tau_s \sim 80\text{ s}$ (memicu semburan radio Tipe II). Latihan: hitung ulang $\tau_s$ jika amplitudo gangguan diperkecil menjadi $20\text{ km/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan penyelesaian analitis Burgers bermedan magnet.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gelombang linier Bab 6 dengan kejut interplaneter Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang Alfvén geser murni menajam menjadi kejut dengan cepat; karena bersifat inkompresibel, ia tidak mengalami *steepening* kompresif seperti mode cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Aplikasi Astrofisika I: MHD pada Matahari dan Korona</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori MHD pada fenomena matahari: struktur fluks beku fotosfer, bintik matahari (*sunspots*), lengkung korona, *solar flare*, dan pemanasan korona.</p>
  <details>
  <summary><h3>A. Bintik Matahari dan Keseimbangan Tekanan Termal–Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa bintik matahari tampak lebih gelap dan dingin dibandingkan fotosfer di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan tekanan magnetik dan tekanan gas antara *umbra* bintik matahari dan fotosfer sekitar.</p>
  <h4>Poin bahasan</h4><p>Medan magnet kuat vertikal ($B \sim 0{,}2$–$0{,}4\text{ T}$) menekan konveksi; keseimbangan tekanan horizontal $p_{\text{umbra}} + B^2/(2\mu_0) = p_{\text{fotosfer}}$; depresi Wilson.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuat medan umbra $B$, tekanan fotosfer $p_{\text{ext}} \approx 10^4\text{ Pa}$, suhu umbra (~4000 K) vs fotosfer (~5800 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan lateral tabung fluks vertikal: $p_{\text{int}} + \frac{B^2}{2\mu_0} = p_{\text{ext}}$ [S-5]. Nilai medan maksimum ditentukan oleh tekanan gas fotosfer: $B_{\text{maks}} = \sqrt{2\mu_0 p_{\text{ext}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk tekanan fotosfer $p_{\text{ext}} = 1{,}6\times 10^4\text{ Pa}$, diperoleh batas medan magnet $B_{\text{maks}} = 0{,}20\text{ T}$ ($2000\text{ G}$), sangat selaras dengan pengamatan Zeeman umbra! Latihan: hitung tekanan magnetik di dalam bintik matahari bermedan $0{,}30\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek radiasi transfer penuh maupun struktur filamentasi *penumbra*.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keseimbangan tekanan Bab 2.B secara langsung pada astrofisika pengamatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bintik matahari gelap karena kekurangan energi total; energi tertahan di bawah permukaan oleh tekanan magnetik yang menghambat konveksi vertikal [S-4].</p>
  </details>
  <details>
  <summary><h3>B. Tabung Fluks Apung (Magnetic Buoyancy) Parker</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme munculnya pasangan bintik matahari bipolar dari dalam zona konveksi ke permukaan matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa tabung fluks magnetik horizontal menjadi lebih ringan daripada plasma di sekitarnya.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan tekanan lateral di kedalaman sama ($p_{\text{int}} < p_{\text{ext}}$); kondisi isotermal $T_{\text{int}} = T_{\text{ext}}$ menyiratkan $\rho_{\text{int}} < \rho_{\text{ext}}$; gaya apung Archimedes mengangkat lengkung $\Omega$ (*omega loop*).</p>
  <h4>Definisi &amp; notasi</h4><p>Defisit rapat massa $\Delta\rho = \rho_{\text{ext}} - \rho_{\text{int}}$, gaya apung per satuan volume $f_b = g\,\Delta\rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kesetimbangan suhu: $\frac{\Delta\rho}{\rho_{\text{ext}}} = \frac{B^2}{2\mu_0 p_{\text{ext}}} = \frac{1}{\beta}$ [S-4]. Semakin kuat medan magnetnya, semakin cepat tabung fluks terangkat ke permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di dasar zona konveksi matahari ($\beta \sim 10^5$), defisit kerapatan hanya $10^{-5}$ namun karena gravitasi dan skala panjang besar, tabung fluks tetap naik ke permukaan membentuk daerah aktif dalam hitungan minggu hingga bulan. Latihan: turunkan percepatan awal ke atas suatu tabung fluks horizontal jika gaya hambatan aerodinamika diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek rotasi Coriolis yang memiringkan sudut sumbu pasangan bintik (Hukum Joy).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal mula struktur lengkung korona (*coronal loops*) pada Subbab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya apung magnetik hanya berasal dari pemanasan tabung fluks; bahkan pada suhu seragam sekalipun, tekanan magnetik internal tetap mengosongkan sebagian massa.</p>
  </details>
  <details>
  <summary><h3>C. Lengkung Korona dan Seismologi Korona Gelombang Alfvén</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan periode osilasi transversal lengkung korona untuk mengukur kuat medan magnet korona secara tak-langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan kuat medan magnet korona $B$ dari panjang lengkung $L$ dan periode osilasi *kink* $P$.</p>
  <h4>Poin bahasan</h4><p>Lengkung korona sebagai dawai magnetik berujung tetap (*line-tied* di fotosfer); mode fundamental berdiri $\lambda = 2L$; hubungan periode $P = 2L / c_k$ dengan kecepatan *kink* $c_k \approx \sqrt{2} v_{A,\text{int}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang lengkung $L$, periode osilasi $P$, rasio kerapatan dalam/luar $\rho_e / \rho_i \ll 1$, kecepatan *kink* $c_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tabung korona tipis padat ($\rho_e \ll \rho_i$): $c_k = \sqrt{\frac{\rho_i v_{Ai}^2 + \rho_e v_{Ae}^2}{\rho_i + \rho_e}} \approx \sqrt{2}\,v_{Ai}$ sehingga $B_i \approx \frac{\sqrt{2\mu_0\rho_i}\,L}{P}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengamatan satelit TRACE/SDO mendeteksi lengkung $L = 2\times 10^8\text{ m}$ berosilasi dengan periode $P = 300\text{ s}$ pada rapat massa $\rho_i = 1{,}67\times 10^{-12}\text{ kg/m}^3$, memberikan taksiran $B_i \approx 1{,}37\text{ mT}$ ($13{,}7\text{ G}$). Latihan: periksa bagaimana faktor $c_k$ berubah jika $\rho_e = 0{,}2\rho_i$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan aproksimasi tabung lurus homogen tanpa stratifikasi gravitasi vertikal.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan rumus kecepatan Alfvén Bab 5.B sebagai alat ukur astronomi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\lambda = L$ untuk mode fundamental berujung terikat; mode fundamental memiliki setengah panjang gelombang ($\lambda = 2L$).</p>
  </details>
  <details>
  <summary><h3>D. Rekoneksi pada Letusan Surya (Solar Flare) dan CME</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran perubahan topologi magnetik dan pelepasan energi bebas magnetik dalam memicu *solar flare* dan ejeksi massa korona.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung skala energi magnetik tersimpan pada daerah aktif matahari dan membedakannya dari medan potensial vakum.</p>
  <h4>Poin bahasan</h4><p>Peran geseran kaki garis medan (*photospheric footpoint shearing*); energi magnetik bebas $\Delta E = E_B - E_{\text{pot}}$; pembentukan lembar arus di belakang *flux rope* yang terlempar (model standar CSHKP).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan potensial energi minimum $\mathbf{B}_{\text{pot}}$, energi bebas magnetik $\Delta E = \int \frac{B^2 - B_{\text{pot}}^2}{2\mu_0}\,dV$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi tersimpan karakteristik pada daerah aktif volume $L^3$: $E_B \sim \frac{B^2}{2\mu_0}L^3$ [S-5]. Karena medan potensial tidak bisa melepaskan energi, *flare* wajib menggunakan energi bebas dari arus korona $\mathbf{J}\neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk daerah aktif $L = 5\times 10^7\text{ m}$ dan $B = 0{,}02\text{ T}$, energi total mencapai $\sim 2\times 10^{25}\text{ J}$; pelepasan hanya $1\%$ energi bebas sudah cukup untuk *flare* kelas-X ($\sim 10^{23}$–$10^{25}\text{ J}$). Latihan: hitung mengapa laju Sweet–Parker terlalu lambat untuk menjelaskan durasi *impulsive phase* selama 5 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail spektrum sinar-X keras maupun partikel energetik surya (SEP).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori *force-free fields* (Bab 7.E) dan rekoneksi (Bab 4.C–4.D) dalam satu studi kasus bintang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *solar flare* disebabkan oleh reaksi fusi nuklir di atmosfer korona; sumber energinya murni adalah energi magnetik bebas korona.</p>
  </details>
  <details>
  <summary><h3>E. Teori Pemanasan Korona: Gelombang Alfvén vs Nanoflares</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua mekanisme kandidat utama yang menjelaskan mengapa suhu korona ($\sim 10^6\text{ K}$) jauh lebih panas daripada fotosfer ($\sim 5800\text{ K}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi anggaran fluks energi minimum korona dan peran *phase mixing* gelombang vs rekoneksi mikro (*nanoflares*).</p>
  <h4>Poin bahasan</h4><p>Kebutuhan fluks pemanasan korona aktif ($\sim 10^4\text{ W/m}^2$) dan korona tenang ($\sim 300\text{ W/m}^2$); disipasi gelombang AC (*phase mixing* / turbulensi Alfvén); model pemanasan DC Parker (*nanoflares*).</p>
  <h4>Definisi &amp; notasi</h4><p>Fluks energi Poynting korona $S = \frac{1}{2}\rho v_1^2 v_A$, skala waktu *driving* $\tau_{\text{conv}}$ vs waktu transit Alfvén $\tau_A = L/v_A$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan skala waktu: jika $\tau_{\text{conv}} \ll \tau_A$ maka muncul pemanasan gelombang (AC); jika $\tau_{\text{conv}} \gg \tau_A$ maka garis medan terpilin perlahan membentuk lembar arus *nanoflare* (DC) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di korona tenang, amplitudo osilasi gelombang Alfvén $v_1 \approx 20\text{ km/s}$ membawa fluks $S \approx 2{,}31\times 10^3\text{ W/m}^2$ (seperti dihitung di Bab 5.D), mencukupi kebutuhan energi jika sebagian besar terdisipasi. Latihan: bandingkan $\tau_A$ untuk lengkung $L = 10^8\text{ m}$ ($v_A = 1000\text{ km/s}$) terhadap waktu gerak granulasi fotosfer ($\tau \sim 300\text{ s}$).</p>
  <h4>Batas Cakupan</h4><p>Masalah pemanasan korona tetap merupakan riset terbuka; buku menyajikan kerangka fisik kedua mekanisme secara seimbang.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus matahari sebelum beralih ke plasma laboratorium tokamak (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan secara dogmatis bahwa hanya gelombang Alfvén atau hanya *nanoflares* yang memanaskan seluruh korona; keduanya kemungkinan bekerja dominan pada wilayah berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Laboratorium I: Tokamak dan Reaktor Pengurungan Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan seluruh hasil kesetimbangan Grad–Shafranov, stabilitas *kink/ballooning/tearing*, serta dinamika tepi plasma ke dalam operasi tokamak.</p>
  <details>
  <summary><h3>A. Arsitektur Magnetik Tokamak dan Profil $q(r)$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran kumparan medan toroidal (TF), solenoida pusat (CS), dan kumparan medan poloidal (PF) dari sudut pandang MHD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan fungsi setiap kumparan terhadap syarat kesetimbangan dan stabilitas MHD.</p>
  <h4>Poin bahasan</h4><p>TF menghasilkan $B_\phi \propto 1/R$; CS menginduksikan arus plasma $I_p$ (menghasilkan $B_\theta$); PF menghasilkan $B_V$ penyeimbang *hoop force* dan membentuk penampang-D; profil $q(r)$ monoton naik dari $q(0)\approx 1$ ke $q_{95}\approx 3$–$4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Kumparan TF/PF/CS, faktor keamanan sumbu $q_0$, faktor keamanan tepi $q_{95}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil arus parabolik $J(r) = J_0(1 - r^2/a^2)^\nu$ menghasilkan rasio $q(a)/q(0) = \nu + 1$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menjaga $q(0) \approx 1{,}0$ dan $q(a) \approx 3{,}0$ pada tokamak lingkaran, profil arus tipikal memiliki pangkat $\nu \approx 2{,}0$ (lebih memuncak di pusat). Latihan: hitung nilai $q(r)$ di tengah radius $r = a/2$ jika $q(0) = 1$ dan $\nu = 2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstruksi kriostat, selimut tritium, atau netronik reaktor (milik Buku 29).</p>
  <h4>Keterkaitan</h4><p>Merangkum geometri Bab 8 dan batas stabilitas Bab 10 dalam wujud perangkat eksperimental nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap solenoida pusat hanya berfungsi untuk memanaskan plasma secara Ohmik tanpa memahami perannya membentuk $B_\theta$ untuk mengimbangi *drift* toroidal.</p>
  </details>
  <details>
  <summary><h3>B. Osilasi Sawtooth dan Kriteria $q(0) < 1$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan relaksasi periodik suhu pusat tokamak yang muncul akibat ketidakstabilan *internal kink* $m=1, n=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan siklus pemanasan Ohmik $\to q_0 < 1 \to$ *crash* rekoneksi Kadomtsev $\to$ perataan suhu inti.</p>
  <h4>Poin bahasan</h4><p>Mekanisme memuncaknya arus di pusat panas ($\eta \propto T_e^{-3/2}$); penurunan $q(0)$ di bawah $1$; pertumbuhan cepat *internal kink* dan rekoneksi cepat model Kadomtsev; pencegahan *sawtooth* monster.</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan resonansi $q = 1$, mode *internal kink* ($m=1, n=1$), periode *sawtooth*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kemunculan *sawtooth*: ketika $q(0) < 1$, di dalam permukaan $r_1$ tempat $q(r_1) = 1$, mode $m=1, n=1$ menggeser inti panas dan meratakan profil suhu serta menaikkan kembali $q(0) \ge 1$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada grafik suhu elektron pusat tokamak, grafik terlihat naik miring perlahan lalu jatuh tajam secara periodik seperti gigi gergaji (*sawtooth*). Latihan: jelaskan kaitan antara resistivitas Spitzer $\eta \propto T_e^{-3/2}$ (Bab 4.E) dengan kecenderungan arus listrik menumpuk di pusat plasma [S-3].</p>
  <h4>Batas Cakupan</h4><p>Model penuh *sawtooth* modern melibatkan partikel alfa/cepat dan efek kinetik dua-fluida yang berada di luar cakupan MHD ideal dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan resistivitas Spitzer (Bab 4.E) dan batas $q=1$ (Bab 10.B) dalam fenomena laboratorium terkenal.</p>
  <h4>Kesalahan umum</h4><p>Mengira *sawtooth* selalu menghancurkan seluruh plasma; ini adalah osilasi inti internal yang umumnya terlokalisasi, berbeda dari *major disruption*.</p>
  </details>
  <details>
  <summary><h3>C. Disruption Besar dan Gaya Halo</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kegagalan pengurungan MHD paling ekstrem di tokamak: *thermal quench*, *current quench*, dan gaya elektromagnetik pada dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan waktu dua tahap *disruption* serta risiko arus *halo* bagi struktur bejana vakum.</p>
  <h4>Poin bahasan</h4><p>Pemicu *disruption* (batas kerapatan Greenwald, batas $q < 2$, pulau $m=2/1$ terkunci); *thermal quench* (~ms) disusul *current quench* (~10–100 ms); arus induksi *eddy* dan arus *halo* di dinding logam.</p>
  <h4>Definisi &amp; notasi</h4><p>*Thermal quench*, *current quench*, arus *halo* ($I_{\text{halo}}$), batas Greenwald $n_G = I_p[\text{MA}]/(\pi a^2)$ ($10^{20}\text{ m}^{-3}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya vertikal puncak pada struktur penyangga selama *Vertical Displacement Event* (VDE) berskala $F \sim I_p B_0 L$ — mencapai ratusan ton gaya pada reaktor besar [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tokamak $I_p = 15\text{ MA}, a = 2\text{ m}$ memiliki batas kerapatan Greenwald $n_G = \frac{15}{4\pi} = 1{,}19\times 10^{20}\text{ m}^{-3}$; melampaui batas ini menaikkan pendinginan radiasi tepi dan memicu pulau $m=2/1$. Latihan: hitung tegangan listrik loop induksi sesaat jika arus $10\text{ MA}$ turun dalam $20\text{ ms}$ dengan induktansi plasma $L \approx 5\ \mu\text{H}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci pembentukan elektron *runaway* maupun sistem mitigasi injeksi gas masif (MGI).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konsekuensi rekayasa paling serius dari ketidakstabilan MHD Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus plasma menghilang seketika saat suhu jatuh; pada kenyataannya pelepasan energi panas terjadi lebih dulu (*thermal quench*), lalu penurunan arus menyusul akibat resistivitas melonjak.</p>
  </details>
  <details>
  <summary><h3>D. Edge Localized Modes (ELM) dan Batas Peeling–Ballooning</h3></summary>
  <p><strong>Catatan:</strong> Mengulas ketidakstabilan tepi kuasi-periodik pada mode pengurungan tinggi (*H-mode*) di tokamak modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan antara gradien tekanan curam di *pedestal*, arus *bootstrap* tepi, dan letusan ELM.</p>
  <h4>Poin bahasan</h4><p>Struktur *pedestal* mode-H; dorongan *ballooning* dari $\nabla p$ dan dorongan *peeling* (*kink* tepi) dari arus *bootstrap*; beban panas transien pada pelat divertor tungsten.</p>
  <h4>Definisi &amp; notasi</h4><p>Lapisan *pedestal*, arus *bootstrap*, mode *peeling-ballooning*, energi ELM $\Delta W_{\text{ELM}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Stabilitas tepi ditentukan oleh diagram 2D $(\alpha, J_{\text{edge}})$ tempat batas *ballooning* ($\alpha_{\text{maks}}$) bertemu batas *peeling* ($J_{\text{maks}}$) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: letusan ELM Tipe-I dapat membuang $5$–$10\%$ energi plasma tepi dalam waktu sub-milidetik ke divertor, sehingga membatasi umur pelat target pada reaktor masa depan. Latihan: sebutkan dua strategi kontrol MHD untuk meredam ELM (misalnya koil RMP).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan fisika atomik pelepasan tungsten atau radiasi divertor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung ketidakstabilan *ballooning* (Bab 10.C) pada masalah terdepan riset tokamak.</p>
  <h4>Kesalahan umum</h4><p>Mengira *H-mode* berarti seluruh plasma bebas dari ketidakstabilan MHD; justru tepi plasma beroperasi tepat menempel pada batas stabilitas *peeling-ballooning*.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Geometri: Stellarator dan Reversed-Field Pinch (RFP)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas cara *stellarator* dan *RFP* menyelesaikan masalah kesetimbangan dan stabilitas MHD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan sumber lilitan transformasi rotasional (*rotational transform* $\iota = 1/q$) pada tokamak, stellarator, dan RFP.</p>
  <h4>Poin bahasan</h4><p>Tokamak (arus plasma internal $I_p$); Stellarator (kumparan 3D eksternal tanpa arus bersih, bebas *disruption* arus); RFP (medan toroidal lemah yang berbalik arah di tepi akibat relaksasi Taylor).</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi rotasional $\iota = 1/q$, relaksasi Taylor ($\nabla\times\mathbf{B} = \alpha\mathbf{B}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip perbandingan: tokamak menjaga $q > 1$, RFP bekerja di $q < 1$ dengan banyak resonansi yang berelaksasi menuju keadaan energi minimum berhelisitas tetap $\nabla\times\mathbf{B} = \alpha\mathbf{B}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: stellarator Wendelstein 7-X menggunakan kumparan 3D teroptimasi untuk menghasilkan medan heliks stabil tanpa perlu arus plasma induktif, sehingga secara alami menghindari *disruption* arus Kruskal–Shafranov. Latihan: bandingkan keunggulan dan kekurangan utama stellarator vs tokamak ditinjau dari kesetimbangan MHD.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan terbatas pada aspek MHD tanpa menilai biaya manufaktur magnet 3D atau pencapaian fusi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus laboratorium fusi dan memperlihatkan keberagaman solusi kesetimbangan toroidal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan Grad–Shafranov 2D berlaku langsung bagi *stellarator*; geometri 3D membutuhkan kode kesetimbangan MHD 3D penuh (seperti VMEC) [S-2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Aplikasi Astrofisika II: Angin Surya dan Magnetosfer Bumi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan aliran plasma supersonik, keseimbangan tekanan total, *bow shock*, serta konsep fluks beku pada sistem interaksi angin surya–magnetosfer bumi.</p>
  <details>
  <summary><h3>A. Angin Surya Parker dan Spiral Interplaneter</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kecepatan aliran angin surya dan bentuk spiral Archimedes medan magnet antarplanet akibat rotasi matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa garis medan magnet matahari melengkung membentuk spiral saat terbawa angin surya.</p>
  <h4>Poin bahasan</h4><p>Kombinasi aliran keluar radial $v_r \approx v_{\text{sw}}$ dan rotasi matahari $\Omega_\odot$; konsekuensi teorema fluks beku; sudut kemiringan spiral Parker ($\approx 45^\circ$) di orbit bumi (1 AU).</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan angin surya $v_{\text{sw}}$, kecepatan sudut rotasi matahari $\Omega_\odot \approx 2{,}7\times 10^{-6}\text{ rad/s}$, jarak 1 AU ($1{,}496\times 10^{11}\text{ m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Komponen medan spiral Parker: $B_r(r) = B_0(r_0/r)^2$ dan $B_\phi(r) = -B_r(r)\frac{\Omega_\odot r\sin\theta}{v_{\text{sw}}}$, sehingga $\tan\psi_P = \frac{\Omega_\odot r\sin\theta}{v_{\text{sw}}}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di bidang ekuator 1 AU dengan $v_{\text{sw}} = 400\text{ km/s}$, diperoleh $\tan\psi_P = \frac{2{,}7\times 10^{-6}\times 1{,}496\times 10^{11}}{4\times 10^5} = 1{,}01 \implies \psi_P \approx 45{,}3^\circ$. Latihan: hitung nilai $\psi_P$ di orbit Mars ($1{,}52\text{ AU}$) dan Jupiter ($5{,}2\text{ AU}$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kecepatan angin surya konstan di atas jarak beberapa jari-jari matahari.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung teorema fluks beku Bab 3.B pada skala tata surya.</p>
  <h4>Kesalahan umum</h4><p>Mengira partikel angin surya ikut berputar mengikuti lintasan spiral; partikel sebenarnya bergerak hampir lurus secara radial, sementara **garis medan magnet** yang membentuk spiral [S-5].</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan Chapman–Ferraro dan Posisi Magnetopause</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak batas depan magnetosfer bumi (*magnetopause standoff distance*) dari keseimbangan tekanan dinamik angin surya dan tekanan magnetik bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan skala $R_{\text{mp}} \propto (\rho v_{\text{sw}}^2)^{-1/6}$ dan menghitung pergeserannya saat terjadi badai matahari.</p>
  <h4>Poin bahasan</h4><p>Tekanan dinamik angin surya $p_{\text{dyn}} = \rho_{\text{sw}} v_{\text{sw}}^2$; medan dipol bumi $B(r) = B_E(R_E/r)^3$; faktor kompresi arus magnetopause; mengapa magnetosfer menyusut saat CME menghantam.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan ekuator bumi $B_E \approx 3{,}12\times 10^{-5}\text{ T}$, jari-jari bumi $R_E = 6371\text{ km}$, jarak magnetopause $R_{\text{mp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan tekanan (tanpa faktor kompresi permukaan): $\rho_{\text{sw}} v_{\text{sw}}^2 = \frac{B(R_{\text{mp}})^2}{2\mu_0} \implies \frac{R_{\text{mp}}}{R_E} = \left(\frac{B_E^2}{2\mu_0\rho_{\text{sw}}v_{\text{sw}}^2}\right)^{1/6}$ (dengan faktor kompresi batas $2B$, pembagi $2$ hilang sehingga faktornya $(B_E^2/\mu_0\rho_{\text{sw}}v_{\text{sw}}^2)^{1/6}$) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python (memakai faktor kompresi batas $2B$): untuk angin surya tenang ($n = 5\times 10^6\text{ m}^{-3}, v_{\text{sw}} = 400\text{ km/s}$), diperoleh $R_{\text{mp}} = 9{,}13\,R_E$ (mendekati nilai pengamatan tipikal $9$–$11\,R_E$). Latihan: hitung $R_{\text{mp}}$ jika saat badai matahari $n$ naik $10$ kali dan $v_{\text{sw}}$ menjadi $800\text{ km/s}$ (apakah menyusut mendekati orbit geostasioner $6{,}6\,R_E$?).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan tekanan termal internal magnetosfer dan efek erosi rekoneksi di sisi siang (*dayside*).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan keseimbangan tekanan tensor Maxwell Bab 2.C pada perlindungan magnetik planet bumi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pangkat $-1/2$ atau $-1/3$ alih-alih $-1/6$ akibat lupa bahwa tekanan magnetik dipol meluruh sebagai $B^2 \propto r^{-6}$.</p>
  </details>
  <details>
  <summary><h3>C. Bow Shock Bumi dan Daerah Magnetosheath</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan gelombang kejut busur (*bow shock*) di depan magnetopause akibat angin surya yang bergerak lebih cepat daripada gelombang magnetosonik cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Mach magnetosonik angin surya dan menjelaskan perubahan plasma setelah melewati *bow shock*.</p>
  <h4>Poin bahasan</h4><p>Kecepatan angin surya super-Alfvénik dan supersonik ($M_f \sim 5$–$10$); perlambatan, pemanasan, dan kompresi plasma di *magnetosheath*; pembelokan aliran mengelilingi magnetopause.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Mach cepat $M_f = v_{\text{sw}}/v_f$, *magnetosheath*, titik stagnasi subsolar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $v_f = \sqrt{v_A^2 + c_s^2}$, angin surya tenang ($v_A = 48{,}8\text{ km/s}, c_s = 56{,}5\text{ km/s}, v_{\text{sw}} = 400\text{ km/s}$) memiliki $M_f = 400 / 74{,}6 = 5{,}36$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena $M_f \approx 5{,}4 > 1$, gelombang peringatan tidak dapat merambat melawan arus ke hulu sehingga terbentuk *bow shock* di jarak sekitar $12$–$14\,R_E$ yang memanaskan ion hingga beberapa ratus eV. Latihan: taksir ketebalan *magnetosheath* jika kompresi di *bow shock* bernilai faktor $r = 3{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan pendekatan kejut fluida; struktur tipis *bow shock* tak-bertumbukan dikendalikan oleh fisika kinetik ion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori kejut tegak lurus/miring Bab 11 ke lingkungan antariksa sekitar bumi.</p>
  <h4>Kesalahan umum</h4><p>Mengira aliran angin surya berhenti total menabrak bumi tanpa mengalami kejut busur terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>D. Rekoneksi Sisi Siang dan Siklus Dungey</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran arah komponen $B_z$ medan magnet antarplanet (IMF) dalam mengendalikan badai geomagnetik dan aurora.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa IMF mengarah ke selatan ($B_z < 0$) membuka magnetosfer dan memicu siklus konveksi Dungey.</p>
  <h4>Poin bahasan</h4><p>Posisi medan bumi di magnetopause sisi siang (mengarah ke utara); kondisi antiparalel saat IMF $B_z < 0$; rekoneksi sisi siang, seretan garis terbuka melintasi kutub, dan rekoneksi kedua di ekor magnetosfer (*magnetotail*).</p>
  <h4>Definisi &amp; notasi</h4><p>Medan magnet antarplanet (IMF $B_z$), siklus Dungey, *substorm* geomagnetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perkiraan laju transfer energi/fluks magnetik oleh medan listrik konveksi melintasi lebar celah rekoneksi $L_y$: $\Phi_E \approx v_{\text{sw}} |B_{z,\text{selatan}}| L_y$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika CME menghantam dengan $B_z = -20\text{ nT}$ dan $v_{\text{sw}} = 700\text{ km/s}$, medan listrik konveksi antarplanet mencapai $E_y = 14\text{ mV/m}$, memicu badai geomagnetik besar dan aurora hingga lintang menengah. Latihan: jelaskan mengapa saat $B_z > 0$ (utara), transfer energi angin surya ke magnetosfer menurun drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail arus cincin (*ring current*) maupun fisika tumbukan aurora di termosfer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rekoneksi magnetik (Bab 4) dengan cuaca antariksa (*space weather*).</p>
  <h4>Kesalahan umum</h4><p>Mengira badai geomagnetik hanya bergantung pada kecepatan angin surya $v_{\text{sw}}$; orientasi $B_z$ ke selatan sering jauh lebih menentukan.</p>
  </details>
  <details>
  <summary><h3>E. Aliran Plasma pada Ekor Magnetosfer dan Lapisan Arus Netral</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan struktur memanjang ekor magnetosfer di sisi malam bumi serta keseimbangan tekanan antara *lobes* dan lembar plasma (*plasma sheet*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keseimbangan tekanan $p_{\text{ps}} = B_{\text{lobe}}^2/(2\mu_0)$ di ekor magnetosfer.</p>
  <h4>Poin bahasan</h4><p>Medan seragam berlawanan arah di *north/south lobe* ($B_{\text{lobe}} \sim 20\text{ nT}$); lembaran arus netral profil Harris (Bab 4.B); pemicu *substorm* oleh rekoneksi di jarak $\sim 20$–$30\,R_E$.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan lobus ekor $B_{\text{lobe}}$, lembar plasma (*plasma sheet*), *substorm* magnetosfer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan tekanan lateral di ekor malam: $p_{\text{plasma sheet}} = \frac{B_{\text{lobe}}^2}{2\mu_0}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $B_{\text{lobe}} = 20\text{ nT}$, tekanan magnetik lobus adalah $0{,}159\text{ nPa}$; bila suhu plasma di *plasma sheet* $k_B(T_e+T_i) \approx 3\text{ keV}$, kerapatan plasma yang dibutuhkan adalah $n \approx 3{,}3\times 10^5\text{ m}^{-3}$ ($0{,}33\text{ cm}^{-3}$). Latihan: hubungkan hasil ini dengan rumus profil Harris pada Bab 4.B.</p>
  <h4>Batas Cakupan</h4><p>Model ideal 1D tanpa variasi tiga dimensi maupun gangguan gelombang ULF.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus antariksa dan menyiapkan diskusi aliran fluida konduktif/logam cair (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ekor magnetosfer kosong sama sekali; lembar plasma panas pusatnya mutlak ada untuk menahan tekanan magnetik kedua lobus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aliran Plasma dan Fluida Konduktif pada Rezim Rendah $R_m$</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas aspek aliran (*flow plasma*) dan MHD inkompresibel pada bilangan Reynolds magnetik kecil ($R_m \ll 1$) yang relevan bagi generator MHD, aliran Hartmann, dan eksperimen logam cair.</p>
  <details>
  <summary><h3>A. Pendekatan Rendah $R_m$ dan Hukum Ohm Elektrostatik</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan persamaan MHD ketika medan magnet terinduksi $\mathbf{b}$ sangat kecil dibanding medan magnet terpasang $\mathbf{B}_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan gaya pengereman magnetik (*magnetic damping*) $\mathbf{J}\times\mathbf{B}_0 = \sigma(-\nabla\phi + \mathbf{v}\times\mathbf{B}_0)\times\mathbf{B}_0$.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi $\mathbf{B} = \mathbf{B}_0 + \mathbf{b}$ dengan $|\mathbf{b}|/B_0 \sim R_m \ll 1$; medan listrik konservatif $\mathbf{E} = -\nabla\phi$; persamaan Poisson potensial $\nabla^2\phi = \nabla\cdot(\mathbf{v}\times\mathbf{B}_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan interaksi Stuart $N = \frac{\sigma B_0^2 L}{\rho v}$, medan terpasang $\mathbf{B}_0$, potensial elektrostatik $\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk aliran tegak lurus medan seragam tanpa gradien potensial ($\mathbf{E}=0$), gaya Lorentz menjadi gaya hambat linier: $\mathbf{f}_L = -\sigma B_0^2 \mathbf{v}_\perp$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: logam cair yang mengalir melintasi medan magnet kuat mengalami pengereman proporsional terhadap kecepatan, dimanfaatkan untuk meredam turbulensi pada pengecoran baja kontinu (*electromagnetic braking*). Latihan: hitung rasio gaya pengereman magnetik terhadap gaya inersia (bilangan Stuart $N$) untuk natrium cair ($L=0{,}1\text{ m}, v=0{,}5\text{ m/s}, B_0=0{,}2\text{ T}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila $R_m \gtrsim 1$ di mana medan magnet induksi ikut memodifikasi $\mathbf{B}_0$ secara signifikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan analitis bagi aliran Hartmann (Subbab 15.B) dan generator MHD (Subbab 15.C).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan gaya Lorentz $\mathbf{J}\times\mathbf{B}_0$ dengan $-\sigma B_0^2 \mathbf{v}_\perp$ tanpa mengecek apakah dinding saluran bersifat isolator (yang dapat menimbulkan potensial Hall/$\phi$ penahan arus) [S-4].</p>
  </details>
  <details>
  <summary><h3>B. Aliran Hartmann di Antara Dua Pelat Sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan profil kecepatan eksak Poiseuille–Hartmann untuk fluida konduktif yang mengalir di celah sempit bermedan magnet tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan profil kecepatan datar (*flat core*) dan tebal lapisan batas Hartmann $\delta_H = a / Ha$.</p>
  <h4>Poin bahasan</h4><p>Geometri saluran celah lebar $2a$ dengan medan $\mathbf{B}_0 = B_0\hat{\mathbf{y}}$; keseimbangan gradien tekanan, viskositas, dan gaya Lorentz; perbandingan profil parabola Poiseuille ($Ha=0$) vs profil datar Hartmann ($Ha \gg 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Hartmann $Ha = B_0 a \sqrt{\sigma/\mu}$, tebal lapisan batas Hartmann $\delta_H = a / Ha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Profil kecepatan eksak (dinding isolator): $v_x(y) = v_{\text{maks}}\frac{\cosh(Ha) - \cosh(Ha\,y/a)}{\cosh(Ha) - 1}$ [S-4]. Saat $Ha \gg 1$, kecepatan di tengah saluran menjadi hampir seragam dan hanya turun tajam di lapisan tipis $\delta_H = a/Ha$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terverifikasi Python: pada aliran natrium cair di saluran $a = 0{,}05\text{ m}$ dengan $B_0 = 0{,}1\text{ T}$ ($Ha = 642{,}75$), tebal lapisan batas Hartmann menyusut sangat tipis menjadi hanya $\delta_H = 77{,}8\ \mu\text{m}$! Latihan: hitung ulang tebal $\delta_H$ bila medan magnet dinaikkan menjadi $B_0 = 1{,}0\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada aliran laminar tunak tanpa efek tepi dinding samping (*sidewall Shercliff layers*).</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur klasik bagi perpindahan panas logam cair selimut pendingin reaktor fusi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap medan magnet menebalkan lapisan batas aliran; sebaliknya, gaya pengereman magnetik meratakan inti dan **menipiskan** lapisan batas sebanding dengan $1/Ha$.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip Generator MHD dan Pompa Elektromagnetik</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan konversi langsung energi kinetik plasma/logam cair menjadi listrik melalui gaya Lorentz $\mathbf{v}\times\mathbf{B}$ tanpa bagian bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tegangan rangkaian terbuka $V_{\text{oc}} = v B d$ dan kondisi daya listrik maksimum pada saluran Faraday.</p>
  <h4>Poin bahasan</h4><p>Prinsip saluran Faraday berjarak elektroda $d$; faktor beban listrik $K = E / (vB)$; perbandingan rezim generator ($0 < K < 1$), hubung singkat ($K=0$), dan pompa/akselerator ($K > 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor beban $K = E_y / (v B_0)$, rapat arus $J_y = \sigma v B_0 (1 - K)$, daya listrik per volume $P_e = -\mathbf{J}\cdot\mathbf{E}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat daya listrik yang diekstraksi generator MHD: $P_e = \sigma v^2 B_0^2 K(1 - K)$ [S-4]. Nilai maksimum tercapai tepat pada $K = 0{,}5$ sebesar $P_{e,\text{maks}} = \frac{1}{4}\sigma v^2 B_0^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: plasma gas pembakaran bermuatan ($\sigma = 10\text{ S/m}$) mengalir pada $v = 1000\text{ m/s}$ melewati medan $B_0 = 5{,}0\text{ T}$ menghasilkan rapat daya maksimum $P_{e,\text{maks}} = 62{,}5\text{ MW/m}^3$! Latihan: hitung tegangan $V_{\text{oc}}$ dan rapat arus di $K=0{,}5$ bila jarak elektroda $d = 0{,}5\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci ketidakhomogenan busur elektroda maupun efek arus Hall pada gas rendah kerapatan.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan aplikasi rekayasa konversi energi langsung dari persamaan Ohm bergerak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap daya listrik maksimum tercapai pada hubung singkat ($K=0$); saat $K=0$ tegangan $E=0$ sehingga daya keluar tepat nol.</p>
  </details>
  <details>
  <summary><h3>D. Aliran Plasma Sejajar Medan dan Efek Nozzle Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi aliran plasma supersonik dengan garis medan magnet yang melebar pada pendorong roket plasma (*magnetic nozzle*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan konversi energi termal menjadi energi kinetik terarah tanpa dinding material padat.</p>
  <h4>Poin bahasan</h4><p>Hubungan kontinuitas tabung fluks $\rho v A = \text{konst}$ dan $B A = \text{konst}$; analogi nosel de Laval; lepasnya plasma (*detachment*) dari garis medan di daerah jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ekspansi magnetik $B_0/B$, bilangan Mach aliran $M = v/c_s$, titik sonik $M = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam aliran MHD ideal sejajar medan ($\mathbf{v}\parallel\mathbf{B}$): $\frac{\rho v}{B} = \text{konst}$, dan persamaan percepatan identik dengan nosel gas: $(M^2 - 1)\frac{dv}{v} = \frac{dA}{A} = -\frac{dB}{B}$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada *throat* nosel magnetik (kuat medan $B$ maksimum, luas $A$ minimum), plasma mencapai $M = 1$; setelah melewati leher ke medan melemah ($dB < 0$), plasma supersonik terus dipercepat. Latihan: jelaskan mengapa *detachment* plasma menjadi masalah utama agar gaya dorong tidak ditarik balik oleh garis medan yang menutup kembali.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara mendalam desain pendorong VASIMR atau Hall thruster.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan *flow plasma* dalam `Batas Cakupan` buku.</p>
  <h4>Kesalahan umum</h4><p>Menganggap plasma berkecepatan subsonik ($M < 1$) dipercepat saat medan melemah ($dA > 0$); aliran subsonik justru melambat di saluran yang melebar.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Turbulensi MHD dan Peredaman 2D</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara konseptual perbedaan penting antara turbulensi hidrodinamik 3D isotropik dan turbulensi MHD yang sangat anisotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa medan magnet kuat menekan variasi kecepatan sejajar $\mathbf{B}_0$ sehingga aliran cenderung menjadi dua dimensi.</p>
  <h4>Poin bahasan</h4><p>Difusi momentum sejajar medan (*Joule dissipation* pada gradien $\partial_\parallel$); pemanjangan pusaran (*eddies*) sepanjang $\mathbf{B}_0$; perbandingan spektrum energi Iroshnikov–Kraichnan vs Kolmogorov.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu disipasi Joule $\tau_J = \rho / (\sigma B_0^2)$, bilangan gelombang sejajar $k_\parallel$ dan tegak lurus $k_\perp$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada rezim rendah $R_m$, laju peredaman pusaran sebanding dengan $\tau_J^{-1}\frac{k_\parallel^2}{k^2}$ — sehingga hanya pusaran seragam sepanjang medan ($k_\parallel \approx 0$) yang bertahan lama [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pengecoran logam cair di medan vertikal kuat, pusaran turbulen berputar memanjang membentuk kolom-kolom tegak hampir 2D di sepanjang arah medan magnet. Latihan: bandingkan mekanisme penekanan gradien paralel ini dengan teorema Taylor–Proudman pada fluida berotasi.</p>
  <h4>Batas Cakupan</h4><p>Merupakan pengantar kualitatif/skala; teori statistik turbulensi MHD lengkap merupakan topik tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aliran plasma Bab 15 sebelum masuk ke batas masalah gejala MHD Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model turbulensi isotropik Kolmogorov tanpa koreksi anisotropi saat terdapat medan magnet eksternal kuat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Batas Masalah (Boundary Value Problems) pada Gejala MHD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara khusus masalah syarat batas yang muncul dalam berbagai gejala MHD: batas konduktor sempurna, antarmuka plasma–vakum, kondisi dinding resistif, serta teknik pemetaan batas.</p>
  <details>
  <summary><h3>A. Syarat Batas Plasma terhadap Dinding Konduktor Sempurna</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat batas fisis dan matematis saat plasma MHD bersentuhan dengan dinding logam ideal tak-bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menurunkan syarat batas kecepatan normal $\mathbf{v}\cdot\hat{\mathbf{n}} = 0$ dan medan magnet normal $\mathbf{B}_1\cdot\hat{\mathbf{n}} = 0$.</p>
  <h4>Poin bahasan</h4><p>Larangan penembusan fluida ke dinding padat; kontinuitas medan listrik tangensial $\mathbf{E}_t = 0$; pembuktian bahwa $\mathbf{B}_1\cdot\hat{\mathbf{n}} = 0$ otomatis mengikuti $\mathbf{v}\cdot\hat{\mathbf{n}} = 0$ melalui Hukum Faraday.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor normal permukaan dinding $\hat{\mathbf{n}}$, perpindahan plasma $\boldsymbol{\xi}$, medan listrik tangensial $\mathbf{E}_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada dinding konduktor ideal: $\mathbf{v}\cdot\hat{\mathbf{n}} = 0$, $\boldsymbol{\xi}\cdot\hat{\mathbf{n}} = 0$, dan $\partial_t(\mathbf{B}\cdot\hat{\mathbf{n}}) = 0 \implies \mathbf{B}_1\cdot\hat{\mathbf{n}} = 0$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada eksperimen gelombang Alfvén di dalam tabung logam ideal, dinding memantulkan gelombang dengan simpul kecepatan normal $v_n = 0$ dan membentuk mode rongga berdiri diskret. Latihan: tunjukkan bagaimana syarat batas $\mathbf{E}_t = 0$ pada permukaan logam menyiratkan $\mathbf{v}\cdot\hat{\mathbf{n}} = 0$ bila $\mathbf{B}_0$ menembus dinding.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk batas dinding konduktor sempurna ($\sigma_w \to \infty$); dinding logam nyata dibahas di Subbab 16.C.</p>
  <h4>Keterkaitan</h4><p>Menjawab langsung topik `border masalah gejala MHD` pada `Batas Cakupan` buku.</p>
  <h4>Kesalahan umum</h4><p>Memasang syarat batas *no-slip* ($\mathbf{v} = 0$) pada MHD ideal tak-viskos; dalam model ideal, komponen tangensial $\mathbf{v}_t$ tetap boleh meluncur bebas di dinding [S-2].</p>
  </details>
  <details>
  <summary><h3>B. Syarat Batas Antarmuka Plasma–Vakum (Free Boundary)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kondisi perpindahan batas antara kolom plasma panas bermagnet dan wilayah vakum pengisolasi di sekitarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan ketiga syarat batas *free-boundary*: keseimbangan tekanan total, kontinuitas $\mathbf{B}\cdot\hat{\mathbf{n}}$, dan kontinuitas $\mathbf{E}_t$.</p>
  <h4>Poin bahasan</h4><p>Definisi normal batas yang ikut bergeser $\hat{\mathbf{n}} = \hat{\mathbf{n}}_0 + \hat{\mathbf{n}}_1$; keseimbangan tekanan total $[p + B^2/(2\mu_0)] = 0$; pemisahan wilayah plasma dari wilayah vakum ($\nabla\times\hat{\mathbf{B}}_1 = 0, \nabla\cdot\hat{\mathbf{B}}_1 = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Gangguan medan vakum $\hat{\mathbf{B}}_1$, normal permukaan terganggu $\hat{\mathbf{n}}_1$, lompatan tekanan total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat terlinearisasi pada batas terganggu $r = a$: $\left[p_1 + \frac{\mathbf{B}_0\cdot\mathbf{B}_1}{\mu_0} + \boldsymbol{\xi}\cdot\nabla\left(p_0 + \frac{B_0^2}{2\mu_0}\right)\right] = \left[\frac{\hat{\mathbf{B}}_0\cdot\hat{\mathbf{B}}_1}{\mu_0} + \boldsymbol{\xi}\cdot\nabla\left(\frac{\hat{B}_0^2}{2\mu_0}\right)\right]_{\text{vac}}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada analisis stabilitas *kink* tokamak (Bab 10.A), wilayah vakum di luar plasma tidak menghasilkan gaya pemulih tekanan, sehingga memperkecil energi stabilisasi dibanding batas *fixed-boundary*. Latihan: tunjukkan mengapa suku turunan $\boldsymbol{\xi}\cdot\nabla p_m$ wajib dipertahankan saat menghitung keseimbangan di permukaan yang baru bergeser.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan wilayah di luar plasma adalah vakum sempurna bebas arus tanpa lapisan plasma tipis (*scrape-off layer*).</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode prinsip energi $\delta W$ (Bab 9.A) untuk mode batas bebas.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi tekanan total pada posisi batas awal tanpa menyertakan koreksi Taylor orde pertama $\boldsymbol{\xi}\cdot\nabla(p + p_m)$ [S-2].</p>
  </details>
  <details>
  <summary><h3>C. Dinding Resistif dan Mode Dinding Resistif (RWM)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kebocoran medan magnet melintasi dinding logam berkonduktivitas hingga $\sigma_w$ dan kemunculan *Resistive Wall Mode*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu penetrasi medan magnet dinding $\tau_w$ dan menjelaskan perlambatan pertumbuhan mode *kink*.</p>
  <h4>Poin bahasan</h4><p>Pendekatan dinding tipis tebal $d_w$; persamaan loncatan turunan radial $\Delta[B_r']$; waktu difusi dinding $\tau_w = \mu_0 \sigma_w a d_w$; perubahan laju pertumbuhan *kink* dari $\tau_A$ menjadi $\tau_w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal dinding $d_w$, konduktivitas dinding $\sigma_w$, waktu penetrasi dinding $\tau_w = \mu_0 \sigma_w a d_w$ (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat batas dinding tipis: $[B_r] = 0$ dan $\left[\frac{\partial B_r}{\partial r}\right] = \mu_0 \sigma_w d_w \frac{\partial B_r}{\partial t}$ [S-2]. Akibatnya, mode *kink* yang tak-stabil tanpa dinding tumbuh lambat pada skala waktu $\gamma \sim \tau_w^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dinding vakum baja tahan karat tokamak setebal $d_w = 1\text{ cm}$ ($\sigma_w \approx 10^6\text{ S/m}, a = 1\text{ m}$) memiliki $\tau_w \approx 12{,}6\text{ ms}$ — cukup lambat bagi sistem koil umpan balik aktif elektronik untuk menstabilkan RWM! Latihan: hitung $\tau_w$ jika dinding diganti tembaga ($\sigma_w = 5{,}8\times 10^7\text{ S/m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara mendalam stabilisasi RWM oleh rotasi plasma toroidal cepat.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung realistis antara dinding ideal (Subbab 16.A) dan operasi reaktor fusi (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dinding logam tebal tidak bisa ditembus mode MHD frekuensi rendah; medan selalu menembus dinding nyata dalam waktu $\tau_w$.</p>
  </details>
  <details>
  <summary><h3>D. Syarat Batas Line-Tying pada Korona Matahari</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana rapat massa fotosfer yang jutaan kali lebih besar mengunci pergerakan kaki garis medan lengkung korona.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan syarat batas *line-tying* ($\mathbf{v}_\perp = 0$) pada kaki lengkung korona dan menjelaskan peningkatan kestabilan *kink*.</p>
  <h4>Poin bahasan</h4><p>Kontras kerapatan $\rho_{\text{fotosfer}}/\rho_{\text{korona}} \sim 10^6$–$10^8$; pemantulan gelombang Alfvén di fotosfer; stabilisasi mode *kink* pada lengkung korona dibanding kolom plasma bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi batas *line-tying*, sudut lilitan kritis $\Phi_{\text{krit}}$, rasio inersia kaki garis medan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kaki garis medan di fotosfer ($z = 0, L$): $\boldsymbol{\xi}_\perp = 0$ [S-5]. Syarat ini menaikkan batas puntiran kritis *kink* lengkung korona menjadi $\Phi_{\text{krit}} \approx 2{,}5\pi$–$3{,}3\pi$ (lebih tinggi dari batas Kruskal–Shafranov $2\pi$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lengkung korona yang terpilin kurang dari sekitar $1{,}25$ putaran penuh ($\Phi < 2{,}5\pi$) cenderung bertahan stabil meski terus digeser oleh turbulensi fotosfer sebelum akhirnya meletus menjadi CME. Latihan: bandingkan syarat batas *line-tying* di fotosfer dengan syarat batas periodik pada silinder tokamak.</p>
  <h4>Batas Cakupan</h4><p>Asumsi *line-tying* sempurna mengabaikan sedikit slip resistif di lapisan kromosfer yang terionisasi sebagian.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung syarat batas matematis dengan stabilitas lengkung korona (Bab 12.C–12.D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat batas periodik tokamak untuk menghitung batas puntiran *kink* lengkung korona yang tertanam di fotosfer.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pemetaan Syarat Batas pada Masalah Nilai Batas MHD</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel panduan cepat pemilihan syarat batas bagi keempat konteks fisis utama MHD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi syarat batas yang tepat ketika merumuskan model atau memvalidasi simulasi MHD.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dinding konduktor ideal, dinding isolator, dinding resistif, antarmuka plasma–vakum, dan batas *line-tying*; pemeriksaan konsistensi matematis (tidak *over-determined*).</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah terdefinisi baik (*well-posed problem*), syarat batas Dirichlet/Neumann/Robin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: setiap satu syarat batas kinematik pada $\mathbf{v}_n$ atau $B_n$ harus konsisten dengan Hukum Faraday dan Ohm pada batas tersebut [S-2], [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada saluran logam cair berdinding isolator (Subbab 15.B), arus normal wajib nol ($J_n = 0$); sedangkan pada elektroda generator MHD (Subbab 15.C), potensial tangensial seragam ($\phi = \text{konst}$). Latihan: sebutkan syarat batas tepat untuk *magnetopause* bumi pada model ideal tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas syarat batas serapan (*outflow / non-reflecting boundary*) untuk simulasi komputasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan inti `border masalah gejala MHD` sebelum mengulas batas validitas teori MHD (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memasang syarat batas $J_n = 0$ pada elektroda logam generator MHD sehingga menghalangi arus listrik keluar ke beban eksternal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Keabsahan, Efek Non-Ideal, dan Keterbatasan Model MHD</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit secara jujur situasi fisis tempat model MHD satu-fluida berhenti akurat, mencakup efek Hall, panjang inersia ion, anisotropi tekanan, dan efek kinetik.</p>
  <details>
  <summary><h3>A. Efek Hall dan Panjang Inersia Ion ($d_i$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan elektron dan ion tidak lagi bergerak bersama sehingga suku Hall $\mathbf{J}\times\mathbf{B}/(ne)$ wajib dipertahankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang inersia ion $d_i = c/\omega_{pi}$ dan menilai apakah efek Hall penting pada lapisan arus tipis.</p>
  <h4>Poin bahasan</h4><p>Hukum Ohm tergeneralisasi lengkap; perbandingan magnitudo suku Hall terhadap suku adveksi $\mathbf{v}\times\mathbf{B}$; peran efek Hall pada rekoneksi cepat tanpa tumbukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang inersia ion (*ion skin depth*) $d_i = c/\omega_{pi} = \sqrt{\frac{m_i}{\mu_0 n e^2}}$, frekuensi siklotron ion $\omega_{ci} = eB/m_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio suku Hall terhadap suku konveksi adalah $\frac{|\mathbf{J}\times\mathbf{B}/(ne)|}{|\mathbf{v}\times\mathbf{B}|} \sim \frac{d_i}{L}\frac{v_A}{v}$ [S-4]. Saat ketebalan lapisan arus $\delta \le d_i$, MHD satu-fluida gagal dan elektron/ion terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada magnetopause bumi ($n \approx 10^7\text{ m}^{-3}$), panjang inersia ion bernilai $d_i \approx 72\text{ km}$ — sebanding dengan tebal lapisan arus magnetopause! Akibatnya, rekoneksi magnetosfer bersifat *Hall MHD / kinetik*. Latihan: hitung nilai $d_i$ untuk inti tokamak ($n = 10^{20}\text{ m}^{-3}$, proton).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan dispersi gelombang *whistler* yang muncul pada Hall MHD.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan rekoneksi nyata berlangsung jauh lebih cepat daripada prediksi Sweet–Parker (Bab 4.C).</p>
  <h4>Kesalahan umum</h4><p>Menganggap MHD ideal tetap berlaku selama $R_m \gg 1$ meskipun ketebalan struktur telah menyusut di bawah $d_i$ [S-5].</p>
  </details>
  <details>
  <summary><h3>B. Efek Jari-Jari Larmor Hingga (FLR) dan Plasma Tanpa Tumbukan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan keterbatasan asumsi fluida isotropik ketika laju tumbukan Coulomb jauh lebih rendah daripada frekuensi gerak partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung jari-jari Larmor ion $r_{Li}$ dan menjelaskan stabilisasi FLR pada ketidakstabilan panjang gelombang pendek.</p>
  <h4>Poin bahasan</h4><p>Definisi jari-jari Larmor ion termal $r_{Li} = v_{ti}/\omega_{ci}$; parameter $k_\perp r_{Li}$; perata-rataan medan listrik oleh orbit siklotron ion; perbedaan antara model MHD dan *drift/gyrokinetic*.</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari Larmor ion $r_{Li}$, kecepatan termal ion $v_{ti} = \sqrt{2 k_B T_i / m_i}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat fluida MHD valid untuk gangguan gelombang dengan $k_\perp r_{Li} \ll 1$; saat $k_\perp r_{Li} \sim 1$, efek FLR meredam ketidakstabilan *interchange* skala kecil secara alami [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada inti tokamak DT ($B=5\text{ T}, T_i=10\text{ keV}$), $r_{Li} \approx 4{,}6\text{ mm}$ — sangat kecil dibanding radius minor $a = 2\text{ m}$, namun sebanding dengan skala turbulensi mikro ITG. Latihan: hitung nilai $r_{Li}$ untuk angin surya ($B=5\text{ nT}, T_i=10\text{ eV}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan persamaan girokinetik maupun tensor viskositas Braginskii lengkap.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali asumsi skala MHD yang pertama kali dinyatakan di Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan plasma tanpa tumbukan dengan gas vakum; meski tanpa tumbukan Coulomb, medan magnet tetap mengopling gerak tegak lurus partikel sehingga MHD sering tetap akurat pada arah $\perp\mathbf{B}$ [S-3].</p>
  </details>
  <details>
  <summary><h3>C. Anisotropi Tekanan ($p_\parallel \neq p_\perp$) dan Ketidakstabilan Kinetik</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa plasma antariksa tanpa tumbukan dapat memiliki tekanan berbeda sejajar dan tegak lurus medan magnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan syarat terjadinya ketidakstabilan *firehose* dan *mirror* akibat anisotropi tekanan.</p>
  <h4>Poin bahasan</h4><p>Konsep dua konstanta adiabatik Chew–Goldberger–Low (CGL); pemicu *firehose* saat $p_\parallel > p_\perp + B^2/\mu_0$; pemicu *mirror* saat $p_\perp / p_\parallel > 1 + 1/\beta_\perp$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan sejajar $p_\parallel$ dan tegak lurus $p_\perp$, parameter anisotropi $A = p_\perp/p_\parallel - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang ketidakstabilan *firehose*: $p_\parallel - p_\perp > \frac{B^2}{\mu_0}$ (tegangan efektif garis medan menjadi negatif sehingga gelombang Alfvén berubah tumbuh eksponensial) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di angin surya jauh (1 AU), ekspansi radial cenderung membuat $p_\parallel > p_\perp$, namun ketidakstabilan *firehose* secara otomatis membatasi anisotropi agar tidak melampaui ambang kritis tersebut. Latihan: periksa apakah plasma bertekanan sangat rendah ($\beta \ll 1$) rentan terhadap *firehose* jika $p_\parallel = 2p_\perp$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi distribusi bi-Maxwellian Vlasov penuh.</p>
  <h4>Keterkaitan</h4><p>Memperluas pandangan pembaca dari persamaan keadaan isotropik (Bab 2.E) menuju realitas plasma antariksa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan plasma dalam ruang antarplanet selalu berupa skalar tunggal seperti gas udara di laboratorium.</p>
  </details>
  <details>
  <summary><h3>D. Difusi Ambipolar pada Plasma Terionisasi Sebagian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selip relatif antara ion-elektron bermagnet dan gas netral yang tidak merasakan gaya Lorentz di kromosfer matahari dan awan molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguraikan makna fisis difusi ambipolar sebagai mekanisme pelepasan energi tanpa pemotongan garis medan.</p>
  <h4>Poin bahasan</h4><p>Tumbukan ion-netral $\nu_{in}$; pergerakan garis medan magnet bersama ion melintasi lautan atom netral diam; peredaman gelombang Alfvén frekuensi tinggi di kromosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi tumbukan ion-netral $\nu_{in}$, difusivitas ambipolar $\eta_{AD} = \frac{B^2}{\mu_0 \rho_i \nu_{in}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suku tambahan pada persamaan induksi: $\mathbf{E}_{AD} = \frac{1}{\rho_i \nu_{in}}(\mathbf{J}\times\mathbf{B})\times\mathbf{B}$ [S-5], yang menghasilkan difusi medan magnet di arah tegak lurus $\mathbf{B}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada awan molekul pembentuk bintang (ionisasi rendah $\sim 10^{-7}$), difusi ambipolar memungkinkan gravitasi menarik massa netral ke dalam untuk membentuk bintang meski medan magnet tertahan di luar. Latihan: jelaskan mengapa difusi ambipolar tidak mengubah topologi keterkaitan garis medan secara langsung.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada plasma terionisasi lemah; di korona dan inti tokamak ionisasi hampir $100\%$ sehingga efek ini diabaikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batasan MHD ideal di kromosfer matahari (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan difusi ambipolar (gesekan ion-netral) dengan resistivitas Ohmik (gesekan elektron-ion).</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Diagnostik Sebelum Memakai Model MHD</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 uji cepat kuantitatif bagi mahasiswa dan peneliti untuk memutuskan apakah model MHD satu-fluida layak dipakai pada suatu kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan verifikasi validitas skala panjang, waktu, relativitas, tumbukan, dan ionisasi sebelum menyelesaikan soal MHD.</p>
  <h4>Poin bahasan</h4><p>Lima uji: (1) $L \gg \lambda_D, r_{Li}, d_i$; (2) $v, v_A \ll c$; (3) $\omega \ll \omega_{ci}, \omega_{pe}$; (4) $R_m \gg 1$ (ideal) vs $R_m \lesssim 1$ (resistif); (5) derajat ionisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria validitas model, rezim Hall MHD, rezim MHD resistif, rezim kinetik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan lima langkah: hitung $(r_{Li}, d_i, v_A/c, R_m, \beta)$ dari parameter $(B, n, T, L, v, \eta)$ lalu periksa mana asumsi yang terpenuhi [S-1], [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada *plasma sheet* bumi ($L \sim 10^6\text{ m}, d_i \sim 500\text{ km}$), $L$ hanya $\sim 2 d_i$, sehingga MHD ideal cocok untuk struktur global tetapi gagal memodelkan zona rekoneksi pusat. Latihan: jalankan 5 uji diagnostik pada plasma busur las listrik ($B=1\text{ mT}, n=10^{22}\text{ m}^{-3}, T=1\text{ eV}, L=5\text{ mm}$).</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai protokol pemodelan konseptual sebelum memilih perangkat lunak simulasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup analitis utama sebelum bab sintesis dan daftar pustaka primer (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan rumus MHD pada suatu kasus plasma tanpa mengecek terlebih dahulu apakah $L \gg d_i$ dan $v_A \ll c$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Peta Rujukan, dan Daftar Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta konsep MHD dari Buku 27, menyusun evaluasi terpadu lintas bab, memetakan tautan ke buku tetangga dalam rumpun Fisika Plasma, dan menyajikan daftar pustaka primer terverifikasi.</p>
  <details>
  <summary><h3>A. Peta Konsep Terpadu Buku 27</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis alur keilmuan MHD dalam empat klaster utama dari persamaan dasar hingga aplikasi dan keterbatasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan konsep fluks beku, gelombang Alfvén/magnetosonik, kesetimbangan, stabilitas, dan kejut dalam satu kerangka utuh.</p>
  <h4>Poin bahasan</h4><p>Klaster 1: Fondasi & Fluks Beku (Bab 1–4); Klaster 2: Gelombang MHD (Bab 5–6); Klaster 3: Kesetimbangan & Stabilitas (Bab 7–10); Klaster 4: Kejut, Aplikasi Astrofisika/Tokamak/Aliran & Batas Masalah (Bab 11–17).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsitektur konseptual MHD satu-fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Benang merah pemodelan: dari $(\rho, p, \mathbf{v}, \mathbf{B})$ + Hukum Ohm $\to$ parameter $(v_A, c_s, \beta, R_m, S, Ha) \to$ dinamika gelombang, kesetimbangan, stabilitas, atau kejut [S-2], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan bagaimana parameter tunggal $v_A$ muncul di hampir seluruh bab — laju gelombang (Bab 5–6), bilangan Lundquist rekoneksi (Bab 4), skala waktu pertumbuhan *kink* (Bab 10), hingga *bow shock* angin surya (Bab 14). Latihan: gambar peta hubungan rumus utama Bab 2–16.</p>
  <h4>Batas Cakupan</h4><p>Tidak menambah persamaan atau topik baru di luar Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pemahaman menyeluruh Buku 27 sebelum evaluasi akhir (Subbab 18.B).</p>
  <h4>Kesalahan umum</h4><p>Mempelajari gejala tokamak dan matahari secara terpisah tanpa menyadari keduanya diatur oleh persamaan MHD yang persis sama.</p>
  </details>
  <details>
  <summary><h3>B. Paket Latihan Evaluasi Komprehensif Lintas Bab</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan struktur evaluasi akhir yang menggabungkan verifikasi numerik SI dan interpretasi fisis lintas bab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji penguasaan materi MHD secara menyeluruh melalui soal terpadu bertingkat.</p>
  <h4>Poin bahasan</h4><p>Tiga tingkat soal: (1) perhitungan parameter $v_A, c_s, \beta, R_m, Ha$; (2) penurunan relasi dispersi, *pinch*, dan syarat lompatan kejut; (3) analisis studi kasus korona, tokamak, dan magnetosfer.</p>
  <h4>Definisi &amp; notasi</h4><p>Rubrik penilaian: verifikasi satuan SI, pemeriksaan syarat validitas ($L \gg d_i, v_A \ll c$), dan konsistensi fisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap jawaban soal evaluasi wajib menyertakan: (a) verifikasi rezim (ideal vs resistif, $\beta < 1$ vs $> 1$), (b) persamaan dasar MHD yang dipakai, (c) perhitungan numerik satuan SI, dan (d) satu cek limit ekstrem [S-1], [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal terpadu: sebuah plasma tokamak ($B=5\text{ T}, n=10^{20}\text{ m}^{-3}, T=10\text{ keV}, A=2{,}5$) memiliki $R_0=2\text{ m}, a=0{,}5\text{ m}$; hitung (a) tekanan magnetik vs termal dan $\beta$, (b) kecepatan $v_A$ dan $c_s$, (c) batas arus Kruskal–Shafranov $I_{\text{KS}}$, dan (d) apakah syarat MHD ideal terpenuhi. Latihan: selesaikan variasi serupa untuk korona matahari.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyusun blueprint paket soal; kunci jawaban penuh berada pada naskah buku jadi.</p>
  <h4>Keterkaitan</h4><p>Mengukur ketercapaian seluruh tujuan pembelajaran Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil perhitungan kecepatan gelombang atau tekanan magnetik tanpa satuan SI atau verifikasi validitas rezim.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Jalur Membaca Sesuai Latar Belakang Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan tiga jalur studi terfokus bagi pembaca fisika antariksa, teknik fusi/tokamak, dan mekanika fluida/logam cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menavigasi Buku 27 secara efisien sesuai tujuan riset atau perkuliahan masing-masing.</p>
  <h4>Poin bahasan</h4><p>Jalur Fusi & Tokamak (Bab 1–3, 5, 7–10, 13, 16–17); Jalur Astrofisika & Cuaca Antariksa (Bab 1–6, 9, 11–12, 14, 16–17); Jalur Fluida Konduktif & Logam Cair (Bab 1–3, 5, 15–17).</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat: kalkulus vektor, persamaan Maxwell dasar, dan mekanika fluida pengantar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua jalur wajib menuntaskan Bab 1–3 terlebih dahulu agar pemahaman tentang asumsi skala, gaya Lorentz ($\mathbf{J}\times\mathbf{B}$), dan teorema fluks beku tetap kokoh [S-1], [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: insinyur metalurgi yang hanya perlu merancang rem elektromagnetik baja cair dapat fokus pada Bab 1, 2, 3, 5, dan 15 tanpa wajib mendalami Grad–Shafranov Bab 8. Latihan: tentukan bab prioritas yang paling relevan bagi proyek atau minat Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan silabus resmi program sarjana/pascasarjana fisika plasma.</p>
  <h4>Keterkaitan</h4><p>Memudahkan orientasi pembaca terhadap buku lanjutan rumpun Fisika Plasma (Subbab 18.D).</p>
  <h4>Kesalahan umum</h4><p>Langsung membaca aplikasi tokamak Bab 13 tanpa menguasai arti fisis $q(r)$ (Bab 7.D) dan mode *kink* (Bab 10.A).</p>
  </details>
  <details>
  <summary><h3>D. Tautan Kurikuler ke Buku Tetangga dalam Seri Elektromagnetisme</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas tegas antara Buku 27 dengan buku teori medan magnet dan buku fusi termonuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi kurikuler Buku 27 dalam jalur `03. FISIKA › 02. Elektromagnetisme › Fisika Plasma`.</p>
  <h4>Poin bahasan</h4><p>Prasyarat: rumpun Magnetostatika dan Induksi (persamaan Maxwell, gaya Lorentz, induksi Faraday) serta pengantar plasma Buku 25–26. Lanjutan: teori kinetik plasma lanjut, gelombang plasma frekuensi tinggi, dan rekayasa fusi termonuklir penuh (Buku 29).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan lintas buku, prasyarat, topik penerus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan estafet: Magnetostatika & Induksi $\to$ Pengantar Plasma (Buku 25–26) $\to$ **MHD (Buku 27)** $\to$ Fusi Termonuklir (Buku 29) [S-1], [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin mempelajari reaksi fusi D–T, kriteria Lawson, selimut tritium, dan desain reaktor ITER secara menyeluruh dapat melanjutkan ke Buku 29. Latihan: sebutkan satu topik dari proyek Anda yang tepat dibahas di Buku 27 dan satu topik yang seharusnya dirujuk ke Buku 29.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang materi teori medan magnet statis atau perhitungan penampang lintang reaksi fusi nuklir.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi `Batas Cakupan` global seri `03. FISIKA › 02. Elektromagnetisme`.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan perhitungan penampang lintang fusi D–T atau desain kumparan superkonduktor penuh ke dalam cakupan Buku 27.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer Terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan lima rujukan buku teks otoritatif `[S-1]` sampai `[S-5]` yang menjadi dasar teori, notasi SI, dan verifikasi parameter Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dan editor memperoleh daftar pustaka lengkap, akurat, dan dapat ditelusuri untuk setiap bab.</p>
  <h4>Poin bahasan</h4><p>Rincian penulis, tahun, judul, edisi, penerbit, ISBN, DOI, dan tautan resmi penerbit/repositori akademik.</p>
  <h4>Definisi &amp; notasi</h4><p>Penanda sitasi inline `[S-1]`–`[S-5]`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar pustaka resmi: [S-1] Chen, F. F. (2016). *Introduction to Plasma Physics and Controlled Fusion* (3rd ed.). Springer. ISBN: `978-3-319-22308-7`. DOI: `10.1007/978-3-319-22309-4`. URL: https://www.ipp.mpg.de/3815254/chen | [S-2] Freidberg, J. P. (2014). *Ideal MHD*. Cambridge University Press. ISBN: `978-1-107-00625-6`. DOI: `10.1017/CBO9780511795046`. URL: https://www.cambridge.org/core/books/ideal-mhd/EB82D616B5CBE1748E8D85C9F2ED2ACD | [S-3] Freidberg, J. P. (2007). *Plasma Physics and Fusion Energy*. Cambridge University Press. ISBN: `978-0-521-85107-7`. DOI: `10.1017/CBO9780511755705`. URL: https://www.cambridge.org/core/books/plasma-physics-and-fusion-energy/CD7B530D2889F70446F34E14EE0EF703 | [S-4] Davidson, P. A. (2017). *Introduction to Magnetohydrodynamics* (2nd ed.). Cambridge University Press. ISBN: `978-1-107-16016-3`. DOI: `10.1017/9781316672853`. URL: https://www.cambridge.org/core/books/introduction-to-magnetohydrodynamics/45D3577CF0FF4E21AECA55131BC1A4CB | [S-5] Goedbloed, J. P., & Poedts, S. (2004). *Principles of Magnetohydrodynamics: With Applications to Laboratory and Astrophysical Plasmas*. Cambridge University Press. ISBN: `978-0-521-62347-6`. URL: https://www.cambridge.org/core/books/principles-of-magnetohydrodynamics/847AF12C94451B41D8F71C1F11EB308A</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penelusuran: `[S-1]` mendukung dasar fluida plasma, resistivitas Spitzer, dan kecepatan Alfvén; `[S-2]` mendukung persamaan ideal MHD, Grad–Shafranov, prinsip energi $\delta W$, dan syarat batas dinding resistif; `[S-3]` mendukung relasi Bennett, batas Kruskal–Shafranov, dan *sawtooth*/disruption tokamak; `[S-4]` mendukung teorema Alfvén/Walén, helisitas, aliran Hartmann, dan generator MHD; `[S-5]` mendukung gelombang magnetosonik Friedrichs, kejut MHD, korona matahari, dan magnetosfer bumi. Latihan: bandingkan perbedaan notasi $\mu_0$ antara literatur SI `[S-1]`–`[S-5]` dan artikel astrofisika lama bersatuan CGS-Gaussian.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencantumkan lima karya teks utama terverifikasi tanpa sumber sekunder fiktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi jangkar keterlacakan bibliografis bagi seluruh sitasi `[S-1]`–`[S-5]` pada Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus $v_A = B/\sqrt{4\pi\rho}$ (CGS) ke dalam buku teks bersatuan SI tanpa mengganti faktor $4\pi$ menjadi $\mu_0$.</p>
  </details>
  <details>
  <summary><h3>F. Pedoman Editorial dan Kesiapan Ilustrasi Naskah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar penulisan satuan SI, notasi vektor, serta daftar figur kunci saat penulisan naskah penuh Buku 27.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penulis dan tim produksi memiliki panduan seragam untuk menjaga kejelasan teknis selama produksi ebook.</p>
  <h4>Poin bahasan</h4><p>Standar SI mutlak (T, Pa, m/s, $\Omega\cdot\text{m}$, Wb); penandaan angka desimal koma; daftar 12 figur wajib (diagram Friedrichs, profil Harris, *pinch*, Grad–Shafranov penampang-D, *sawtooth*, magnetosfer Chapman–Ferraro, aliran Hartmann).</p>
  <h4>Definisi &amp; notasi</h4><p>EYD V Bahasa Indonesia baku, notasi vektor tebal ($\mathbf{B}, \mathbf{v}, \mathbf{J}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa produksi: (1) setiap rumus menampilkan satuan SI secara konsisten; (2) setiap gambar membedakan arah arus $\mathbf{J}$, medan $\mathbf{B}$, dan gaya $\mathbf{J}\times\mathbf{B}$ memakai warna/simbol tegas; (3) semua rujukan konsisten dengan Subbab 18.E [S-1], [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada ilustrasi *kink* ($m=1$), tunjukkan dengan panah tegas bahwa konsentrasi garis medan $B_\theta$ di sisi cekung selalu lebih rapat dibanding sisi cembung. Latihan: susun daftar simbol global (*nomenclature*) sebelum mulai menyusun Bab 1 naskah penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup proses desain sampul atau tata letak percetakan akhir.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri Blueprint Produksi Buku 27 dengan standar siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan satuan tesla (SI) dan gauss (CGS) di satu bab yang sama tanpa konversi eksplisit $1\text{ T} = 10^4\text{ G}$.</p>
  </details>
</details>
