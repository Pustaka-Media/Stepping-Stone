<h1>Aplikasi: Spektroskopi Molekul dan Struktur Zat Padat</h1>

<h2>Daftar Bab Buku 23</h2>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> Fisika Kuantum</li>
<li><strong>Rumpun:</strong> Metode Hampiran dan Aplikasi Mekanika Kuantum</li>
<li><strong>Nomor / Berkas:</strong> Buku 23 (Blueprint Buku 23.md)</li>
<li><strong>Judul:</strong> Aplikasi: Spektroskopi Molekul dan Struktur Zat Padat</li>
<li><strong>Target Pembaca:</strong> Mahasiswa S1 fisika/kimia fisika, peneliti pemula spektroskopi molekul dan fisika zat padat, serta pengajar mekanika kuantum terapan.</li>
<li><strong>Cakupan:</strong> Aproksimasi Born-Oppenheimer; rotor kaku dan non-kaku diatomik; spektroskopi gelombang mikro; osilator harmonik dan potensial Morse; spektroskopi IR ro-vibrasional (cabang P, Q, R); metode selisih kombinasi (studi kasus CO); efek isotop, statistik spin inti, dan Raman; transisi elektronik dan prinsip Franck-Condon; model elektron bebas; kisi resiprokal dan Zona Brillouin; teorema Bloch; model Kronig-Penney; elektron hampir bebas; model tight-binding 1D/2D/3D (termasuk pengantar grafena); dinamika semiklasik, massa efektif, hole, dan klasifikasi logam/semikonduktor/isolator.</li>
<li><strong>Batas Cakupan:</strong> TIDAK membahas ikatan kimia detail secara ab initio (ranah cabang Fisika Atom, Molekul, dan Optik), teori grup simetri molekul poliatomik, fisika divais semikonduktor (p-n junction), maupun perangkat lunak DFT.</li>
</ul>

<details>
<summary><h2>Bab 1: Aproksimasi Born-Oppenheimer dan Pemisahan Skala Energi Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan pemisahan gerak elektronik dan nuklir sebagai fondasi spektroskopi molekul diatomik tanpa membahas teori ikatan kimia secara rinci.</p>
  <details>
  <summary><h3>A. Hamiltonian molekul lengkap dan skala massa elektron-nukleus</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi seluruh suku energi kinetik dan potensial Coulomb pada molekul diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Hamiltonian molekul diatomik lengkap serta menjustifikasi mengapa rasio massa $m_e / M \ll 1$ memisahkan skala dinamika elektron dan inti [S-1].</p>
  <h4>Poin bahasan</h4><p>Energi kinetik nuklir $T_N$ dan elektronik $T_e$; interaksi Coulomb elektron-elektron, elektron-inti, dan inti-inti; urutan besar rasio massa $m_e/m_p \approx 5{,}45 \times 10^{-4}$; perbandingan waktu karakteristik gerak elektron dan getaran inti.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{\text{mol}} = T_N + T_e + V_{ee} + V_{eN} + V_{NN}$; $m_e = 9{,}109\times 10^{-31}\text{ kg}$; $m_p = 1{,}673\times 10^{-27}\text{ kg}$; parameter adiabatik $\kappa = (m_e / M)^{1/4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $H_{\text{mol}} = -\sum_I \frac{\hbar^2}{2M_I}\nabla_I^2 - \sum_i \frac{\hbar^2}{2m_e}\nabla_i^2 + V(r, R)$; evaluasi skala energi $E_N/E_e \sim (m_e/M)^{1/2}$ untuk vibrasi dan $\sim m_e/M$ untuk rotasi [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk molekul H$_2$, $M = m_p$ sehingga $(m_e/M)^{1/2} \approx 0{,}0233$ dan $m_e/M \approx 5{,}45\times 10^{-4}$; energi elektronik $\sim 4{,}5\text{ eV}$ menghasilkan skala vibrasi $\sim 0{,}5\text{ eV}$ dan rotasi $\sim 0{,}015\text{ eV}$. Latihan: Hitung $(m_e/\mu)^{1/2}$ dan $m_e/\mu$ untuk CO dengan $\mu = 6{,}857\text{ u}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memformulasi pemisahan skala Hamiltonian diatomik; tidak menghitung orbital molekul atau integrasi numerik energi ikatan (ranah Fisika Atom, Molekul, dan Optik).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemisahan gerak inti pada Bab 2 (rotasi) dan Bab 5 (vibrasi), serta permukaan energi potensial pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti diam mutlak berarti tidak ada energi kinetik inti sama sekali; kenyataannya posisi inti diperlakukan sebagai parameter dalam fungsi gelombang elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Schrödinger elektronik pada jarak inti tetap</h3></summary>
  <p><strong>Catatan:</strong> Pemfaktoran fungsi gelombang total menjadi hasil kali elektronik dan nuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan nilai eigen elektronik dengan jarak inti $R$ sebagai parameter dan mendefinisikan kurva energi potensial efektif $U(R)$ [S-1, S-4].</p>
  <h4>Poin bahasan</h4><p>Ansatz produk $\Psi(r, R) = \psi_e(r; R)\,\chi_N(R)$; definisi Hamiltonian elektronik $H_e = T_e + V_{ee} + V_{eN} + V_{NN}$; penafsiran $U_n(R) = E_{e,n}(R)$ sebagai permukaan energi potensial nuklir.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_e(r; R)\psi_{e,n}(r; R) = U_n(R)\psi_{e,n}(r; R)$; suku kopling non-adiabatik $\langle \psi_{e,m} | \nabla_R | \psi_{e,n}\rangle$ dan $\langle \psi_{e,m} | \nabla_R^2 | \psi_{e,n}\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi ansatz $\Psi = \psi_e \chi_N$ ke $H_{\text{mol}}\Psi = E\Psi$; terapkan aturan Leibniz pada $\nabla_R^2(\psi_e\chi_N)$; abaikan suku turunan terhadap $R$ pada $\psi_e$ untuk memperoleh persamaan nuklir $(T_N + U_n(R))\chi_N(R) = E\chi_N(R)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada keadaan dasar CO ($X^1\Sigma^+$), minimum kurva $U_0(R)$ berada pada $R_e = 112{,}8\text{ pm}$. Latihan: Jelaskan secara fisik mengapa suku $\nabla_R \psi_e$ menjadi besar di dekat perpotongan terhindarkan (avoided crossing) dua kurva $U_n(R)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memecahkan persamaan elektronik *ab initio* seperti Hartree-Fock atau DFT; fokus pada peran $U_n(R)$ sebagai potensial gerak inti.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1A. Menghubungkan langsung ke ekspansi Taylor $U(R)$ di sekitar $R_e$ pada Subbab 1C dan prinsip Franck-Condon pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi elektronik tanpa suku tolakan inti $V_{NN}$ dengan kurva energi potensial pengikat inti $U(R)$.</p>
  </details>
  <details>
  <summary><h3>C. Ekspansi kurva potensial dan pemisahan energi translasi, rotasi, vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Dekomposisi aditif energi molekul diatomik dalam satuan energi dan bilangan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan gerak pusat massa serta mengaproksimasi energi internal molekul diatomik sebagai jumlah energi elektronik, vibrasi, dan rotasi [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Transformasi koordinat pusat massa $\mathbf{R}_{\text{CM}}$ dan koordinat relatif $\mathbf{R} = \mathbf{R}_2 - \mathbf{R}_1$; massa tereduksi $\mu$; pemisahan radial dan sudut pada persamaan nuklir; dekomposisi $E \approx E_e + E_v + E_J$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu = m_1 m_2 / (m_1 + m_2)$; koordinat bola $(R, \theta, \phi)$; bilangan gelombang $\tilde{\nu} = E/(hc)$ dalam $\text{cm}^{-1}$; $1\text{ eV} = 8065{,}54\text{ cm}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $T_N = -\frac{\hbar^2}{2M}\nabla_{\text{CM}}^2 - \frac{\hbar^2}{2\mu}\nabla_R^2$; gunakan pemisahan variabel $\chi_N(R,\theta,\phi) = \frac{u(R)}{R} Y_{J,M_J}(\theta,\phi)$ sehingga muncul potensial sentrifugal $\frac{\hbar^2 J(J+1)}{2\mu R^2}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi total CO dinyatakan dalam suku $G(v) + F(J)$ dengan $\tilde{\nu}_e \approx 2170\text{ cm}^{-1}$ ($0{,}269\text{ eV}$) dan $B_e \approx 1{,}93\text{ cm}^{-1}$ ($0{,}239\text{ meV}$) [S-3]. Latihan: Konversikan transisi $2143\text{ cm}^{-1}$ ke dalam satuan Hz dan joule.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku kopling rotasi-vibrasi dan distorsi sentrifugal yang baru diuraikan pada Bab 4 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B. Menjadi kerangka pengelompokan Bab 2-4 (rotasi), Bab 5-6 (vibrasi), Bab 7-8 (ro-vibrasional), dan Bab 10 (elektronik).</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan $\text{cm}^{-1}$ dengan $\text{Hz}$ tanpa faktor kecepatan cahaya $c = 2{,}9979\times 10^{10}\text{ cm/s}$.</p>
  </details>
  <details>
  <summary><h3>D. Hierarki wilayah spektrum elektromagnetik dalam spektroskopi molekul</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan transisi kuantum molekul ke panjang gelombang dan frekuensi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan jenis transisi molekul (rotasi, vibrasi, elektronik) dengan pita spektrum elektromagnetik dan besaran energi karakteristiknya [S-1].</p>
  <h4>Poin bahasan</h4><p>Gelombang mikro dan milimeter ($1\text{-}100\text{ cm}^{-1}$) untuk rotasi murni; inframerah tengah ($400\text{-}4000\text{ cm}^{-1}$) untuk vibrasi dan ro-vibrasi; tampak dan UV ($10^4\text{-}10^5\text{ cm}^{-1}$) untuk transisi elektronik; perbandingan dengan energi termal $k_B T \approx 207\text{ cm}^{-1}$ pada $T = 300\text{ K}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E = h\nu = hc/\lambda = hc\tilde{\nu}$; $k_B T$ pada $298{,}15\text{ K}$ setara $25{,}69\text{ meV}$ atau $207{,}2\text{ cm}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio populasi Boltzmann $N_i/N_0 = (g_i/g_0)\exp(-\Delta E / k_B T)$ untuk masing-masing jenis transisi pada $T = 300\text{ K}$ guna menentukan apakah keadaan tereksitasi terisi secara termal [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $300\text{ K}$, banyak tingkat rotasi CO ($B \approx 1{,}93\text{ cm}^{-1} \ll 207\text{ cm}^{-1}$) terisi signifikan, sedangkan populasi vibrasi $v=1$ ($2143\text{ cm}^{-1}$) adalah $\exp(-2143/207) \approx 3{,}2\times 10^{-5}$. Latihan: Hitung suhu agar $N_{v=1}/N_{v=0} = 0{,}10$ bagi CO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik instrumen spektrometer atau detektor optik (lihat Optika Klasik Buku 39).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1C. Menjelaskan distribusi intensitas spektrum gelombang mikro (Bab 3) dan amplop cabang P/R (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan dasar $J=0$ selalu memiliki populasi terbesar pada suhu ruang dengan mengabaikan degenerasi $(2J+1)$.</p>
  </details>
  <details>
  <summary><h3>E. Momen dipol transisi dan aturan emas Fermi untuk absorpsi foton</h3></summary>
  <p><strong>Catatan:</strong> Asal kuantum aturan seleksi dalam spektroskopi absorpsi dan emisi terstimulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi tidak nol pada momen dipol transisi serta hubungannya dengan laju transisi foton melalui aturan emas Fermi [S-1, S-5].</p>
  <h4>Poin bahasan</h4><p>Gangguan medan listrik cahaya $\hat{V}(t) = -\hat{\boldsymbol{\mu}}\cdot \mathbf{E}_0\cos(\omega t)$; aturan emas Fermi $W_{i\to f} = \frac{2\pi}{\hbar}|\langle f|\hat{\boldsymbol{\mu}}\cdot\hat{\epsilon}|i\rangle|^2\rho(\omega)$; syarat dipol permanen untuk rotasi dan turunan dipol untuk vibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\boldsymbol{\mu}_{fi} = \langle f | \hat{\boldsymbol{\mu}} | i \rangle$; ekspansi Taylor $\mu(R) = \mu_e + (\partial\mu/\partial R)_e (R - R_e) + \dots$; laju transisi $W_{i\to f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teori gangguan bergantung waktu orde pertama dengan $\hat{V}(t)$; faktorkan integral matriks menjadi bagian elektronik, vibrasi, dan rotasi dalam kerangka Born-Oppenheimer [S-1, S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Molekul homonuklir seperti N$_2$ dan O$_2$ memiliki $\mu_e = 0$ dan $(\partial\mu/\partial R)_e = 0$, sehingga transisi rotasi dan vibrasi dipol-listrik terlarang. Latihan: Tunjukkan secara simbolik mengapa CO aktif pada spektroskopi gelombang mikro maupun inframerah.</p>
  <h4>Batas Cakupan</h4><p>Hanya mempertimbangkan interaksi dipol listrik orde pertama; transisi kuadrupol listrik dan dipol magnet tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B dan 1D. Dipakai langsung untuk menurunkan aturan seleksi $\Delta J = \pm 1$ (Bab 3), $\Delta v = \pm 1$ (Bab 5), dan faktor Franck-Condon (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan molekul aktif IR hanya karena memiliki momen dipol permanen; padahal syarat aktif IR adalah perubahan momen dipol terhadap koordinat vibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Model Rotor Kaku untuk Molekul Diatomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas solusi eksak persamaan Schrödinger untuk dua massa titik terikat pada jarak tetap $R_e$ beserta struktur tingkat energi dan degenerasinya.</p>
  <details>
  <summary><h3>A. Geometri rotor kaku dan reduksi menjadi partikel pada permukaan bola</h3></summary>
  <p><strong>Catatan:</strong> Transformasi sistem dua benda ke satu benda bermassa tereduksi dengan jari-jari tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan momen inersia $I = \mu R_e^2$ dan mereduksi Hamiltonian rotasi molekul diatomik ke operator momentum sudut kuadrat [S-2].</p>
  <h4>Poin bahasan</h4><p>Posisi relatif dua inti terhadap pusat massa; momen inersia terhadap sumbu tegak lurus ikatan; Hamiltonian rotasi klasik $H_{\text{rot}} = L^2 / (2I)$; penggantian kuantum $\hat{L}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I = m_1 r_1^2 + m_2 r_2^2 = \mu R_e^2$; $r_1 = \frac{m_2}{m_1+m_2}R_e$; $r_2 = \frac{m_1}{m_1+m_2}R_e$; $\hat{H}_{\text{rot}} = \frac{\hat{L}^2}{2I}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa tereduksi $\mu$ dari massa atomik dalam satuan kg; kalikan dengan $R_e^2$ dalam $\text{m}^2$ untuk memperoleh $I$ dalam $\text{kg}\cdot\text{m}^2$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl ($m_{\text{H}} = 1{,}008\text{ u}$, $m_{\text{Cl}} = 34{,}969\text{ u}$, $R_e = 127{,}5\text{ pm}$), diperoleh $\mu = 0{,}9796\text{ u} = 1{,}627\times 10^{-27}\text{ kg}$ dan $I = 2{,}645\times 10^{-47}\text{ kg}\cdot\text{m}^2$. Latihan: Hitung $I$ untuk $^{12}$C$^{16}$O dengan $R_e = 112{,}8\text{ pm}$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap ikatan benar-benar kaku dan inti sebagai massa titik tanpa spin.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 1C. Menjadi dasar penurunan nilai eigen energi pada Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa total $(m_1 + m_2)$ alih-alih massa tereduksi $\mu$ saat menghitung momen inersia diatomik.</p>
  </details>
  <details>
  <summary><h3>B. Harmonika bola sebagai fungsi eigen dan kuantisasi energi rotasi</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian persamaan nilai eigen momentum sudut pada bola satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi eigen $Y_{J,M_J}(\theta,\phi)$ dan rumus energi rotasi $E_J = B J(J+1)$ beserta degenerasinya [S-2].</p>
  <h4>Poin bahasan</h4><p>Operator $\hat{L}^2$ dalam koordinat bola; nilai eigen $\hbar^2 J(J+1)$ dengan $J = 0, 1, 2, \dots$; proyeksi azimut $M_J = -J, \dots, +J$; degenerasi $g_J = 2J + 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{L}^2 Y_{J,M_J}(\theta,\phi) = \hbar^2 J(J+1) Y_{J,M_J}(\theta,\phi)$; $E_J = \frac{\hbar^2}{2I}J(J+1) = h c B J(J+1)$; $B = \frac{\hbar^2}{2I}$ (satuan energi) atau $\tilde{B} = \frac{h}{8\pi^2 c I}$ (satuan $\text{cm}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai eigen $\hat{L}^2$ ke $\hat{H}_{\text{rot}} Y_{J,M_J} = E_J Y_{J,M_J}$; nyatakan $\tilde{B}$ dalam $\text{cm}^{-1}$ dengan memastikan $c$ dalam $\text{cm/s}$ [S-1, S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl dengan $I = 2{,}645\times 10^{-47}\text{ kg}\cdot\text{m}^2$, diperoleh $\tilde{B} = 10{,}59\text{ cm}^{-1}$, sehingga $E_0 = 0$, $E_1 = 21{,}18\text{ cm}^{-1}$, $E_2 = 63{,}54\text{ cm}^{-1}$. Latihan: Hitung energi dan degenerasi tingkat $J=4$ bagi $^{12}$C$^{16}$O ($\tilde{B} = 1{,}931\text{ cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang persamaan Legendre asosiatif dari awal (sudah di cabang mekanika kuantum dasar).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2A. Dipakai untuk menghitung jarak garis spektrum pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $2$ pada energi rotasi atau mengira energi nol rotasi tidak bernilai nol ($E_0 = 0$).</p>
  </details>
  <details>
  <summary><h3>C. Konstanta rotasi dan hubungan dengan panjang ikatan molekul</h3></summary>
  <p><strong>Catatan:</strong> Inversi data spektroskopi menjadi geometri ikatan kesetimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang ikatan $R_e$ secara langsung dari konstanta rotasi $\tilde{B}$ hasil pengukuran spektrum [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Konversi antara konstanta rotasi satuan joule ($B$), frekuensi ($B_\nu$ dalam Hz), dan bilangan gelombang ($\tilde{B}$ dalam $\text{cm}^{-1}$); perambatan ketidakpastian dari $\Delta \tilde{B}$ ke $\Delta R_e$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_e = \sqrt{\frac{h}{8\pi^2 c \mu \tilde{B}}}$; ketidakpastian relatif $\frac{\Delta R_e}{R_e} = \frac{1}{2}\frac{\Delta \tilde{B}}{\tilde{B}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ulang rumus $\tilde{B}$ untuk $I$, bagi dengan $\mu$, lalu tarik akar kuadrat; pastikan seluruh satuan dalam SI sebelum mengonversi hasil akhir ke pm atau angstrom [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $\tilde{B} = 1{,}9313\text{ cm}^{-1}$ untuk $^{12}$C$^{16}$O ($\mu = 6{,}8562\text{ u}$), diperoleh $I = 1{,}450\times 10^{-46}\text{ kg}\cdot\text{m}^2$ dan $R_e = 112{,}8\text{ pm}$. Latihan: Jika $\tilde{B}$ dari $^{1}$H$^{79}$Br adalah $8{,}465\text{ cm}^{-1}$, tentukan $R_e$.</p>
  <h4>Batas Cakupan</h4><p>Belum membedakan panjang ikatan kesetimbangan $R_e$ dari nilai rata-rata vibrasi $R_0$ (dibahas pada Bab 8).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Menghubungkan langsung ke efek isotop pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan faktor $100$ saat mengubah $c$ dari $\text{m/s}$ ke $\text{cm/s}$ atau menggunakan massa atom standar alih-alih massa isotop tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Orientasi spasial momentum sudut dan paritas fungsi gelombang rotasi</h3></summary>
  <p><strong>Catatan:</strong> Distribusi probabilitas sudut dan simetri inversi rotor diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan paritas $Y_{J,M_J}$ di bawah operasi inversi dan menafsirkan kerapatan probabilitas sudut $|Y_{J,M_J}(\theta,\phi)|^2$ [S-2].</p>
  <h4>Poin bahasan</h4><p>Transformasi inversi $\theta \to \pi - \theta$, $\phi \to \phi + \pi$; paritas $(-1)^J$; ketiadaan ketergantungan energi pada $M_J$ tanpa medan luar; pemecahan degenerasi dalam medan listrik eksternal (gambaran kualitatif Stark).</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{\mathcal{P}} Y_{J,M_J}(\theta,\phi) = (-1)^J Y_{J,M_J}(\theta,\phi)$; $\int_0^{2\pi}\int_0^\pi |Y_{J,M_J}|^2 \sin\theta\,d\theta\,d\phi = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $(-1)^J$ untuk tingkat genap ($J=0,2,4,\dots$, paritas $+1$) dan ganjil ($J=1,3,5,\dots$, paritas $-1$) untuk memprediksi sifat transisi dipol listrik [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi dari $J=0$ (paritas genap) ke $J=2$ (paritas genap) memiliki produk paritas genap dengan operator dipol (paritas ganjil), sehingga integralnya bernilai nol. Latihan: Evaluasi paritas produk $Y_{2,0}^* \cos\theta\, Y_{1,0}$ dan simpulkan kebolehan transisinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pergeseran energi efek Stark orde dua secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B. Memperjelas asal simetri aturan seleksi $\Delta J = \pm 1$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fungsi gelombang $J=0$ memiliki orientasi sumbu molekul tetap, padahal distribusinya isotropik sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi populasi Boltzmann pada tingkat-tingkat rotasi</h3></summary>
  <p><strong>Catatan:</strong> Kompetisi antara degenerasi yang naik linear dan peluruhan eksponensial energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan tingkat rotasi dengan populasi maksimum $J_{\max}$ pada suhu $T$ tertentu [S-1].</p>
  <h4>Poin bahasan</h4><p>Fungsi partisi rotasi $q_{\text{rot}} = \sum_J (2J+1)e^{-BJ(J+1)/k_B T} \approx k_B T / (\sigma B)$; populasi relatif $P(J)$; lokasi puncak populasi $J_{\max}$ sebagai fungsi suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(J) = \frac{(2J+1)\exp[-hc\tilde{B}J(J+1)/(k_B T)]}{q_{\text{rot}}}$; $J_{\max} = \sqrt{\frac{k_B T}{2hc\tilde{B}}} - \frac{1}{2}$ (dibulatkan ke bilangan bulat terdekat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $P(J)$ terhadap $J$ dan atur $dP/dJ = 0$ untuk memperoleh rumus $J_{\max}$; cek validitas aproksimasi integral $q_{\text{rot}} \approx k_B T / (hc\tilde{B})$ saat $k_B T \gg hc\tilde{B}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($\tilde{B} = 1{,}931\text{ cm}^{-1}$) pada $T = 300\text{ K}$ ($k_B T/hc = 208{,}5\text{ cm}^{-1}$), diperoleh $J_{\max} \approx \sqrt{208{,}5/3{,}862} - 0{,}5 = 6{,}85 \approx 7$. Latihan: Hitung $J_{\max}$ untuk HCl ($\tilde{B} = 10{,}59\text{ cm}^{-1}$) pada $T = 300\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan faktor simetri $\sigma = 1$ untuk molekul heteronuklir; pembatasan spin inti homonuklir ditunda ke Bab 9.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1D dan 2B. Langsung menjelaskan bentuk amplop intensitas spektrum rotasi murni dan cabang P/R (Bab 3 dan Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor simetri $\sigma = 2$ saat menghitung fungsi partisi rotasi molekul homonuklir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Spektroskopi Gelombang Mikro dan Aturan Seleksi Rotasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas interaksi radiasi gelombang mikro dengan rotor diatomik polar, aturan seleksi, dan ekstraksi pola garis berjarak seragam.</p>
  <details>
  <summary><h3>A. Syarat momen dipol permanen dan integral sudut aturan seleksi</h3></summary>
  <p><strong>Catatan:</strong> Penurunan aturan seleksi rotasi $\Delta J = \pm 1$ dan $\Delta M_J = 0, \pm 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan aturan seleksi dipol listrik rotasi murni menggunakan sifat rekurensi harmonisa bola [S-1, S-2].</p>
  <h4>Poin bahasan</h4><p>Syarat kasar $\mu_0 \neq 0$ (hanya molekul polar); syarat khusus integral $\langle Y_{J',M_J'} | \cos\theta | Y_{J,M_J}\rangle$; relasi rekurensi polinomial Legendre $(2J+1)\cos\theta\,Y_{J,M} \propto Y_{J+1,M} + Y_{J-1,M}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta J = \pm 1$; $\Delta M_J = 0$ (polarisasi sejajar $z$) atau $\Delta M_J = \pm 1$ (polarisasi melintang $x, y$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis operator dipol $\hat{\mu}_z = \mu_0 \cos\theta$; gunakan sifat ortogonalitas harmonisa bola setelah menerapkan relasi rekurensi untuk melihat hanya $J' = J \pm 1$ yang tidak nol [S-1, S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Transisi $J=2 \to 3$ diperbolehkan untuk CO ($\mu_0 = 0{,}112\text{ D}$), sedangkan $J=2 \to 4$ terlarang. Latihan: Mengapa molekul O$_2$ tidak menghasilkan spektrum absorpsi gelombang mikro dipol listrik meskipun bersifat paramagnetik?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transisi dipol magnet (seperti garis transisi halus O$_2$ pada 60 GHz).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1E dan 2D. Digunakan untuk menentukan frekuensi garis absorpsi pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\Delta J = 0$ diperbolehkan pada absorpsi rotasi murni karena tidak melanggar kekekalan energi; kenyataannya dilarang oleh paritas.</p>
  </details>
  <details>
  <summary><h3>B. Frekuensi garis absorpsi dan jarak antar-garis seragam</h3></summary>
  <p><strong>Catatan:</strong> Prediksi spektrum rotasi murni berbentuk deret garis berjarak $2\tilde{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi seluruh garis absorpsi rotasi murni dan menentukan $\tilde{B}$ dari spasi antar-garis [S-1].</p>
  <h4>Poin bahasan</h4><p>Transisi absorpsi $J \to J+1$; rumus posisi garis $\tilde{\nu}(J\to J+1) = 2\tilde{B}(J+1)$; jarak tetap antar-garis berturutan $\Delta\tilde{\nu} = 2\tilde{B}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_J = F(J+1) - F(J) = \tilde{B}[(J+1)(J+2) - J(J+1)] = 2\tilde{B}(J+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi deret $\tilde{\nu}_J$ untuk $J = 0, 1, 2, \dots$; dapatkan pola $2\tilde{B}, 4\tilde{B}, 6\tilde{B}, \dots$; tentukan kemiringan regresi linear $\tilde{\nu}_J$ terhadap $(J+1)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spektrum CO menunjukkan garis pertama ($J=0\to 1$) pada $3{,}86\text{ cm}^{-1}$ ($115{,}3\text{ GHz}$), kedua pada $7{,}73\text{ cm}^{-1}$ ($230{,}5\text{ GHz}$), dengan spasi $2\tilde{B} \approx 3{,}86\text{ cm}^{-1}$. Latihan: Tentukan frekuensi tiga garis pertama bagi HF ($\tilde{B} = 20{,}96\text{ cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan pergeseran kuadratik akibat distorsi sentrifugal (dibahas pada Bab 4).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3A. Menjadi basis pembanding saat menemukan penyimpangan spasi garis pada data eksperimen nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan posisi garis pertama ($J=0\to 1$) dengan nilai $\tilde{B}$, padahal nilainya adalah $2\tilde{B}$.</p>
  </details>
  <details>
  <summary><h3>C. Intensitas relatif garis rotasi murni dan faktor energi foton</h3></summary>
  <p><strong>Catatan:</strong> Gabungan populasi termal, elemen matriks transisi, dan faktor frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi secara kualitatif dan kuantitatif amplop intensitas spektrum gelombang mikro [S-1].</p>
  <h4>Poin bahasan</h4><p>Pengaruh populasi awal $P(J)$; kuadrat elemen matriks $|\mu_{J+1,J}|^2 \propto \frac{J+1}{2J+1}$; faktor absorpsi terstimulasi $(1 - e^{-hc\tilde{\nu}_J/k_B T})$; mengapa garis pertama ($J=0\to 1$) bukan garis terkuat pada suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{J\to J+1} \propto (J+1)\,e^{-hc\tilde{B}J(J+1)/(k_B T)}\left(1 - e^{-2hc\tilde{B}(J+1)/(k_B T)}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi populasi $P(J)$ dan probabilitas transisi ke laju absorpsi bersih; hitung rasio intensitas $I_{J\to J+1} / I_{0\to 1}$ pada suhu ruang [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO pada $T = 300\text{ K}$, intensitas absorpsi terus meningkat dari $J=0$ mencapai puncak sekitar $J \approx 7$ sebelum meluruh eksponensial. Latihan: Jelaskan mengapa pada suhu sangat rendah ($T = 10\text{ K}$), puncak intensitas CO bergeser mendekati $J = 1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas profil pelebaran garis (Doppler atau tekanan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2E dan 3B. Memberikan intuisi langsung untuk amplop intensitas cabang P dan R pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor emisi terstimulasi ketika $\tilde{\nu}_J \ll k_B T/hc$ pada wilayah gelombang mikro.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi spektroskopi gelombang mikro dalam astrofisika dan atmosfer</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi molekul polar di medium antarbintang dan troposfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pemanfaatan transisi rotasi murni CO untuk memetakan awan molekul antarbintang [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Garis ikonik CO $J=1\to 0$ pada $115{,}27\text{ GHz}$ ($\lambda = 2{,}6\text{ mm}$); alasan CO digunakan sebagai pelacak gas H$_2$ yang tidak memiliki dipol permanen; konsep suhu eksitasi dalam kesetimbangan termal lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda = c/\nu$; untuk $J=1\to 0$ CO, $\nu = 115{,}271\text{ GHz}$ dan $\lambda = 2{,}601\text{ mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan frekuensi transisi rotasi ke panjang gelombang radio/milimeter; bandingkan suhu ekuivalen $h\nu/k_B$ terhadap suhu khas awan molekul dingin ($10\text{-}50\text{ K}$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk transisi $J=1\to 0$ CO, $h\nu/k_B = 5{,}53\text{ K}$, sehingga awan molekul bersuhu $20\text{ K}$ cukup panas untuk mengeksitasi tingkat $J=1$. Latihan: Hitung suhu ekuivalen transisi $J=2\to 1$ CO pada $230{,}54\text{ GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai konteks aplikasi fisika kuantum; tidak membahas transfer radiatif astrofisika secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B dan 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap H$_2$ tidak terdeteksi karena jumlahnya sedikit di awan molekul, padahal penyebabnya adalah ketiadaan momen dipol listrik permanen.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan presisi konstanta rotasi dan kesalahan eksperimental</h3></summary>
  <p><strong>Catatan:</strong> Validasi model rotor kaku melalui uji residu spasi garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis apakah sekumpulan data garis rotasi murni masih sesuai dengan model rotor kaku atau memerlukan koreksi sentrifugal [S-1].</p>
  <h4>Poin bahasan</h4><p>Tabel selisih pertama $\Delta\tilde{\nu}_J = \tilde{\nu}_{J+1} - \tilde{\nu}_J$; tren penurunan sistematis $\Delta\tilde{\nu}_J$ pada $J$ tinggi; kriteria penyimpangan terhadap ketidakpastian alat ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu $r_J = \tilde{\nu}_J^{\text{obs}} - 2\tilde{B}(J+1)$; rasio $\tilde{\nu}_J / (J+1)$ sebagai indikator visual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\tilde{\nu}_J / (J+1)$ terhadap $(J+1)^2$; pada rotor kaku ideal grafik mendatar pada nilai $2\tilde{B}$, sedangkan kemiringan negatif menandakan distorsi sentrifugal [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\tilde{\nu}_0 = 115{,}271\text{ GHz}$ dan $\tilde{\nu}_9 = 1151{,}985\text{ GHz}$ pada CO, maka $\tilde{\nu}_9/10 = 115{,}199\text{ GHz} < 115{,}271\text{ GHz}$ (turun sebesar $72\text{ MHz}$). Latihan: Jelaskan makna fisis dari penurunan $\tilde{\nu}_J/(J+1)$ ketika $J$ membesar.</p>
  <h4>Batas Cakupan</h4><p>Estimasi parameter kuadrat terkecil non-linear tidak dibahas mendalam di sini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B. Langsung memotivasi pengenalan model rotor non-kaku pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi $\tilde{B}$ hanya dari satu garis pada $J$ tinggi lalu menyalahkan galat kalibrasi spektrometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Distorsi Sentrifugal dan Rotor Non-Kaku</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koreksi peregangan ikatan akibat rotasi cepat pada molekul diatomik melalui suku distorsi sentrifugal $D$.</p>
  <details>
  <summary><h3>A. Mekanisme fisis peregangan ikatan dan potensial efektif</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara gaya sentrifugal dan gaya pemulih pegas ikatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan koreksi energi kuadratik $-D J^2(J+1)^2$ dari keseimbangan gaya sentrifugal dan gaya harmonik [S-1].</p>
  <h4>Poin bahasan</h4><p>Gaya sentrifugal $F_c = L^2/(\mu R^3)$; gaya pemulih ikatan $F_k = -k(R - R_e)$; penambahan jarak ikatan $\Delta R$; penurunan energi efektif sebesar $-\frac{1}{2}k(\Delta R)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{rot}}(J) = \frac{L^2}{2\mu R^2} + \frac{1}{2}k(R - R_e)^2$; konstanta distorsi sentrifugal $\tilde{D} = \frac{4\tilde{B}^3}{\tilde{\nu}_e^2}$ (dalam $\text{cm}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi $1/R^2 = 1/(R_e + \Delta R)^2 \approx R_e^{-2}(1 - 2\Delta R/R_e)$; minimalkan energi terhadap $\Delta R$ untuk memperoleh $\Delta R = \frac{L^2}{\mu k R_e^3}$; substitusi kembali dan ganti $L^2 = \hbar^2 J(J+1)$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($\tilde{B} = 1{,}931\text{ cm}^{-1}$, $\tilde{\nu}_e = 2169{,}8\text{ cm}^{-1}$), rumus Kratzer memberi $\tilde{D} \approx 4(1{,}931)^3 / (2169{,}8)^2 = 6{,}12\times 10^{-6}\text{ cm}^{-1}$. Latihan: Hitung estimasi $\tilde{D}$ untuk HCl ($\tilde{B} = 10{,}59\text{ cm}^{-1}$, $\tilde{\nu}_e = 2991\text{ cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan aproksimasi pegas harmonik untuk gaya pemulih (hubungan Kratzer); koreksi anharmonik $H J^3(J+1)^3$ hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2B dan 3E. Memakai konstanta gaya vibrasi $k$ yang dibahas formal pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memberi tanda positif pada suku $D$, sehingga seolah-olah distorsi sentrifugal menaikkan energi rotasi.</p>
  </details>
  <details>
  <summary><h3>B. Suku koreksi energi dan pergeseran garis spektrum</h3></summary>
  <p><strong>Catatan:</strong> Persamaan posisi garis rotasi murni yang telah dikoreksi distorsi sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi garis transisi $J \to J+1$ dengan koreksi $-4\tilde{D}(J+1)^3$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Suku energi rotasi $F(J) = \tilde{B}J(J+1) - \tilde{D}J^2(J+1)^2$; penurunan selisih $F(J+1) - F(J)$; sifat bahwa pergeseran meningkat sebagai pangkat tiga $(J+1)^3$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_J = 2\tilde{B}(J+1) - 4\tilde{D}(J+1)^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas aljabar $(J+1)^2(J+2)^2 - J^2(J+1)^2 = (J+1)^2[(J+2)^2 - J^2] = 4(J+1)^3$ untuk menurunkan posisi garis absorpsi secara eksak [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CO ($\tilde{B} = 1{,}9313\text{ cm}^{-1}$, $\tilde{D} = 6{,}12\times 10^{-6}\text{ cm}^{-1}$), untuk $J=9\to 10$, koreksi $-4\tilde{D}(10)^3 = -0{,}0245\text{ cm}^{-1}$ ($-734\text{ MHz}$). Latihan: Hitung pergeseran dalam $\text{cm}^{-1}$ untuk $J=19\to 20$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku orde tinggi $H J^3(J+1)^3$ yang biasanya baru relevan untuk molekul ringan pada $J > 30$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4A. Dipakai untuk ekstraksi parameter eksperimental pada Subbab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menulis koefisien koreksi garis sebagai $-2\tilde{D}(J+1)^3$ atau $-4\tilde{D}(J+1)^2$.</p>
  </details>
  <details>
  <summary><h3>C. Metode linearisasi untuk menentukan $\tilde{B}$ dan $\tilde{D}$ dari data</h3></summary>
  <p><strong>Catatan:</strong> Analisis regresi linear sederhana pada data gelombang mikro resolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $\tilde{B}$ dan $\tilde{D}$ sekaligus melalui grafik linearisasi $\tilde{\nu}_J/(J+1)$ terhadap $(J+1)^2$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Penyusunan ulang persamaan $\frac{\tilde{\nu}_J}{J+1} = 2\tilde{B} - 4\tilde{D}(J+1)^2$; penentuan intersep $2\tilde{B}$ dan kemiringan $-4\tilde{D}$; pengecekan fisik $\tilde{D} > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$y = a + bx$ dengan $y = \tilde{\nu}_J / (J+1)$, $x = (J+1)^2$, $a = 2\tilde{B}$, $b = -4\tilde{D}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan $(x_J, y_J)$ dari data terukur; lakukan regresi linear kuadrat terkecil; konversi $\tilde{B} = a/2$ dan $\tilde{D} = -b/4$; periksa residu acak tanpa pola lengkung [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data CO memberi intersep $a = 3{,}8626\text{ cm}^{-1}$ dan kemiringan $b = -2{,}45\times 10^{-5}\text{ cm}^{-1}$, maka $\tilde{B} = 1{,}9313\text{ cm}^{-1}$ dan $\tilde{D} = 6{,}13\times 10^{-6}\text{ cm}^{-1}$. Latihan: Tentukan nilai $\tilde{D}$ jika kemiringan plot linear adalah $-2{,}12\times 10^{-3}\text{ cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku apabila gangguan vibrasi belum dicampur (rotasi murni dalam keadaan $v=0$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4B. Metode yang sama dipakai kembali pada metode selisih kombinasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi kemiringan grafik dengan $-4$ sehingga nilai $\tilde{D}$ terlalu besar empat kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Kratzer sebagai uji konsistensi rotasi-vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan data gelombang mikro murni dengan frekuensi getaran inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan frekuensi vibrasi molekul $\tilde{\nu}_e$ semata-mata dari parameter rotasi $\tilde{B}$ dan $\tilde{D}$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Penurunan identitas $\tilde{\nu}_e \approx \sqrt{4\tilde{B}^3 / \tilde{D}}$; evaluasi akurasi hubungan Kratzer untuk berbagai diatomik (CO, HCl, N$_2$); sumber ketidaksesuaian akibat anharmonisitas.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{D} = \frac{4\tilde{B}^3}{\tilde{\nu}_e^2} \iff \tilde{\nu}_e = \sqrt{\frac{4\tilde{B}^3}{\tilde{D}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi nilai eksperimental $\tilde{B}$ dan $\tilde{D}$ dari spektroskopi gelombang mikro ke rumus Kratzer, lalu bandingkan hasilnya dengan $\tilde{\nu}_e$ hasil spektroskopi IR [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl ($\tilde{B} = 10{,}593\text{ cm}^{-1}$, $\tilde{D} = 5{,}32\times 10^{-4}\text{ cm}^{-1}$), diperoleh $\tilde{\nu}_e \approx \sqrt{4(10{,}593)^3 / 5{,}32\times 10^{-4}} = 2989\text{ cm}^{-1}$, sangat dekat dengan nilai terukur $2991\text{ cm}^{-1}$. Latihan: Estimasikan $\tilde{\nu}_e$ untuk HF jika $\tilde{B} = 20{,}96\text{ cm}^{-1}$ dan $\tilde{D} = 2{,}15\times 10^{-3}\text{ cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Merupakan aproksimasi harmonik; tidak menggantikan pengukuran langsung frekuensi vibrasi pada Bab 5-7.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C. Menjembatani bagian rotasi (Bab 2-4) menuju bagian vibrasi (Bab 5-6).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konstanta gaya $k$ langsung tanpa konsistensi satuan energi atau bilangan gelombang.</p>
  </details>
  <details>
  <summary><h3>E. Batas kestabilan model dan orde tinggi koreksi rotasi</h3></summary>
  <p><strong>Catatan:</strong> Kapan deret ekspansi $F(J)$ mulai divergen dan memerlukan koreksi $H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas penerapan ekspansi $F(J)$ dan memeriksa rasio suku distorsi terhadap suku rotor kaku [S-1].</p>
  <h4>Poin bahasan</h4><p>Ekspansi polinomial $F(J) = \tilde{B}J(J+1) - \tilde{D}J^2(J+1)^2 + \tilde{H}J^3(J+1)^3$; kondisi validitas $\tilde{D}J(J+1) \ll \tilde{B}$; fenomena disosiasi rotasional pada $J$ ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio koreksi $\eta(J) = \frac{\tilde{D}J(J+1)}{\tilde{B}} \ll 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\eta(J)$ pada nilai $J$ maksimum yang teramati dalam spektrum; bila $\eta(J) > 0{,}01$, pertimbangkan memasukkan suku $\tilde{H}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CO ($J=20$), $\eta(20) = (6{,}12\times 10^{-6}\times 420)/1{,}931 = 1{,}33\times 10^{-3} \ll 1$, sehingga dua suku sangat akurat. Latihan: Tentukan nilai $J$ saat koreksi sentrifugal mencapai $1\%$ energi rotasi HCl.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghitungan potensial efektif lengkap sampai puncak penghalang sentrifugal (disosiasi rotasional).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4B. Menutup blok rotasi murni dan menyiapkan transisi ke model vibrasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap persamaan dua suku $\tilde{B}, \tilde{D}$ selalu konvergen untuk semua $J \to \infty$, padahal nilainya menjadi negatif untuk $J$ cukup besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Osilator Harmonik Kuantum untuk Vibrasi Molekul Diatomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan getaran regangan ikatan diatomik menggunakan potensial kuadratik di sekitar jarak kesetimbangan $R_e$.</p>
  <details>
  <summary><h3>A. Aproksimasi kuadratik kurva potensial dan konstanta gaya ikatan</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi Taylor $U(R)$ di sekitar minimum lokal $R_e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan konstanta gaya ikatan $k$ sebagai turunan kedua kurva energi potensial Born-Oppenheimer [S-1].</p>
  <h4>Poin bahasan</h4><p>Titik minimum kesetimbangan $(dU/dR)_{R_e} = 0$; suku kuadratik $\frac{1}{2}k(R-R_e)^2$; hubungan frekuensi sudut $\omega_e = \sqrt{k/\mu}$; satuan konstanta gaya dalam $\text{N/m}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$U(R) \approx U(R_e) + \frac{1}{2}\left(\frac{d^2 U}{dR^2}\right)_{R_e}(R - R_e)^2$; $x = R - R_e$; $k = (d^2 U/dR^2)_{R_e}$; $\tilde{\nu}_e = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah frekuensi vibrasi $\tilde{\nu}_e$ dari $\text{cm}^{-1}$ ke $\text{Hz}$; hitung $k = 4\pi^2 c^2 \tilde{\nu}_e^2 \mu$ dalam satuan $\text{N/m}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $^{12}$C$^{16}$O ($\mu = 1{,}1385\times 10^{-26}\text{ kg}$, $\tilde{\nu}_e = 2169{,}8\text{ cm}^{-1}$), diperoleh $k = 1902\text{ N/m}$. Latihan: Hitung konstanta gaya $k$ untuk HCl ($\mu = 1{,}627\times 10^{-27}\text{ kg}$, $\tilde{\nu}_e = 2991\text{ cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Valid hanya untuk amplitudo simpangan kecil di dekat $R_e$; tidak dapat memprediksi disosiasi ikatan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1C. Menjadi titik awal persamaan Schrödinger vibrasi pada Subbab 5B dan perbandingan anharmonik Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ikatan yang lebih berat selalu memiliki frekuensi lebih besar, padahal $k$ bergantung pada kekuatan ikatan elektronik sedangkan $\omega_e \propto 1/\sqrt{\mu}$.</p>
  </details>
  <details>
  <summary><h3>B. Tingkat energi terkuantisasi dan energi titik nol</h3></summary>
  <p><strong>Catatan:</strong> Spektrum energi berjarak seragam dan konsekuensi prinsip ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan nilai eigen energi vibrasi dan menjelaskan asal-usul energi titik nol $E_0 = \frac{1}{2}\hbar\omega_e$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Bilangan kuantum vibrasi $v = 0, 1, 2, \dots$; tingkat energi $E_v = \hbar\omega_e(v + 1/2)$; suku vibrasi $G(v) = \tilde{\nu}_e(v + 1/2)$; makna fisik $E_0 > 0$ dari ketidakpastian Heisenberg.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_v = h\nu_e(v + \frac{1}{2}) = hc\tilde{\nu}_e(v + \frac{1}{2})$; energi titik nol $ZPE = \frac{1}{2}hc\tilde{\nu}_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\tilde{\nu}_e$ ke $G(v)$; konversikan energi titik nol ke satuan $\text{eV}$ dan $\text{kJ/mol}$ ($1\text{ cm}^{-1} = 11{,}963\text{ J/mol}$) [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Energi titik nol HCl ($\tilde{\nu}_e = 2991\text{ cm}^{-1}$) adalah $G(0) = 1495{,}5\text{ cm}^{-1} = 0{,}185\text{ eV} = 17{,}9\text{ kJ/mol}$. Latihan: Hitung energi titik nol untuk $^{12}$C$^{16}$O dalam eV dan kJ/mol.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan koreksi anharmonik $-\tilde{\nu}_e x_e (v + 1/2)^2$ (dibahas pada Bab 6).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A. Penting untuk menjelaskan perbedaan energi disosiasi $D_0$ dan $D_e$ pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung energi disosiasi ikatan langsung dari minimum potensial tanpa mengurangkan energi titik nol.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi gelombang Hermite-Gauss dan kerapatan probabilitas vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Distribusi spasial panjang ikatan pada tingkat dasar dan tereksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan simpul, paritas, dan perilaku batas klasik pada fungsi gelombang vibrasi $\chi_v(x)$ [S-1, S-4].</p>
  <h4>Poin bahasan</h4><p>Fungsi gelombang $\chi_v(x) = N_v H_v(\sqrt{\alpha}x)e^{-\alpha x^2/2}$; parameter lebar $\alpha = \mu\omega_e/\hbar$; paritas $(-1)^v$; perbedaan distribusi kuantum ($v=0$, puncak di tengah) dan klasik ($v$ tinggi, puncak di titik balik).</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha = \frac{\mu\omega_e}{\hbar} = \frac{\sqrt{\mu k}}{\hbar}$; simpangan klasik maksimum $x_{\text{maks}} = \sqrt{\frac{2E_v}{k}} = \sqrt{\frac{2v+1}{\alpha}}$; jumlah simpul $= v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $1/\sqrt{\alpha}$ sebagai skala panjang getaran nol; evaluasi probabilitas penerowongan di luar titik balik klasik untuk $v=0$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($\mu = 1{,}139\times 10^{-26}\text{ kg}$, $\omega_e = 4{,}088\times 10^{14}\text{ rad/s}$), diperoleh $1/\sqrt{\alpha} = 4{,}76\text{ pm}$ ($\sim 4{,}2\%$ dari $R_e$). Latihan: Bandingkan $x_{\text{maks}}$ pada $v=0$ dengan $1/\sqrt{\alpha}$ untuk HCl.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan polinomial Hermite secara aljabrik dari persamaan diferensial.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5B. Sangat penting untuk memahami integral tumpang-tindih Franck-Condon pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo getaran molekul pada $v=0$ sama dengan nol atau titik balik klasik bersifat melarang mutlak keberadaan inti.</p>
  </details>
  <details>
  <summary><h3>D. Aturan seleksi vibrasi dipol listrik dan transisi fundamental</h3></summary>
  <p><strong>Catatan:</strong> Alasan dominannya pita fundamental $\Delta v = +1$ dalam absorpsi IR harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan aturan seleksi $\Delta v = \pm 1$ menggunakan sifat ortogonalitas dan rekurensi polinomial Hermite [S-1].</p>
  <h4>Poin bahasan</h4><p>Ekspansi momen dipol $\mu(x) = \mu_0 + (\partial\mu/\partial x)_0 x + \dots$; penghilangan suku konstan $\mu_0$ karena ortogonalitas; relasi rekurensi $x\chi_v \propto \sqrt{v+1}\chi_{v+1} + \sqrt{v}\chi_{v-1}$; syarat aktif IR $(\partial\mu/\partial x)_0 \neq 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle v' | \mu(x) | v \rangle \approx \left(\frac{\partial\mu}{\partial x}\right)_0 \langle v' | x | v \rangle$; $\Delta v = \pm 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa $\langle v' | \mu_0 | v \rangle = \mu_0 \delta_{v',v}$ sehingga tidak berkontribusi pada transisi vibrasi; hitung elemen matriks $\langle v+1 | x | v \rangle = \sqrt{\frac{v+1}{2\alpha}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada CO, hampir semua populasi pada $300\text{ K}$ berada di $v=0$, sehingga spektrum IR didominasi transisi fundamental $v=0\to 1$ di sekitar $2143\text{ cm}^{-1}$. Latihan: Buktikan bahwa transisi *overtone* $v=0\to 2$ terlarang pada model osilator harmonik dengan dipol linear.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi dipol linear; suku kelengkungan dipol $\frac{1}{2}(\partial^2\mu/\partial x^2)_0 x^2$ akan dibahas singkat di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1E dan 5C. Dasar kemunculan pita fundamental dan mengapa *overtone* lemah.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan syarat aktif IR dengan syarat aktif gelombang mikro (momen dipol permanen).</p>
  </details>
  <details>
  <summary><h3>E. Pita panas (hot bands) dan ketergantungan populasi vibrasi terhadap suhu</h3></summary>
  <p><strong>Catatan:</strong> Transisi dari tingkat $v=1$ ke $v=2$ dan perbedaannya terhadap fundamental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung intensitas relatif pita panas ($v=1\to 2$) terhadap pita fundamental ($v=0\to 1$) menggunakan distribusi Boltzmann [S-1].</p>
  <h4>Poin bahasan</h4><p>Definisi pita panas; rasio populasi $N_1/N_0 = e^{-hc\tilde{\nu}_e/k_B T}$; perbandingan $\tilde{\nu}(1\to 2)$ dan $\tilde{\nu}(0\to 1)$ pada osilator harmonik (identik) versus nyata (bergeser merah).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{I_{1\to 2}}{I_{0\to 1}} = \frac{|\langle 2|x|1\rangle|^2}{|\langle 1|x|0\rangle|^2} e^{-hc\tilde{\nu}_e/(k_B T)} = 2 e^{-hc\tilde{\nu}_e/(k_B T)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung faktor populasi Boltzmann dan kalikan dengan faktor bobot elemen matriks $(v+1) = 2$ untuk memprediksi visibilitas pita panas pada suhu tertentu [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk I$_2$ ($\tilde{\nu}_e = 214{,}5\text{ cm}^{-1}$) pada $T = 300\text{ K}$, $N_1/N_0 = e^{-214{,}5/208{,}5} = 0{,}357$, sehingga pita panas sangat kuat. Latihan: Hitung $N_1/N_0$ untuk CO pada $T = 1000\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pemompaan laser atau distribusi non-termal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5D. Menyiapkan motivasi pembedaan posisi pita fundamental, *overtone*, dan pita panas pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pita panas teramati di posisi frekuensi yang lebih tinggi daripada fundamental pada molekul nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anharmonisitas, Potensial Morse, dan Energi Disosiasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melampaui aproksimasi harmonik untuk menjelaskan konvergensi tingkat energi vibrasi, kemunculan pita overtone, dan pemutusan ikatan molekul.</p>
  <details>
  <summary><h3>A. Potensial Morse sebagai model realistis ikatan diatomik</h3></summary>
  <p><strong>Catatan:</strong> Bentuk analitik yang menampilkan tolakan tajam dan disosiasi asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi potensial Morse dan mengaitkan parameternya dengan energi disosiasi $D_e$ serta konstanta gaya $k$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Bentuk $V(x) = D_e(1 - e^{-ax})^2$; perilaku saat $x\to\infty$ (konvergen ke $D_e$) dan $x\to -\infty$ (naik eksponensial); hubungan parameter kekakuan $a = \sqrt{k/(2D_e)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$V(R) = D_e\left(1 - e^{-a(R - R_e)}\right)^2$; $a = \tilde{\nu}_e \sqrt{\frac{2\pi^2 c \mu}{D_e h}}$ (dengan $D_e$ dalam $\text{cm}^{-1}$ atau sesuaikan satuan SI).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi $V(x)$ dalam deret Taylor hingga orde empat di sekitar $x=0$; cocokkan suku orde dua dengan $\frac{1}{2}kx^2$ untuk menurunkan $k = 2 D_e a^2$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl ($D_e = 4{,}618\text{ eV} = 7{,}399\times 10^{-19}\text{ J}$, $k = 516{,}3\text{ N/m}$), diperoleh $a = \sqrt{516{,}3/(2\times 7{,}399\times 10^{-19})} = 1{,}868\times 10^{10}\text{ m}^{-1} = 1{,}868\text{ \AA}^{-1}$. Latihan: Hitung parameter $a$ untuk CO ($D_e = 11{,}23\text{ eV}$, $k = 1902\text{ N/m}$).</p>
  <h4>Batas Cakupan</h4><p>Model satu dimensi empiris; tidak menghitung kurva potensial dari prinsip pertama mekanika kuantum.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5A. Memberikan solusi nilai eigen eksak pada Subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan parameter $D_e$ (kedalaman sumur dari minimum) dengan energi disosiasi terukur $D_0$ (dari tingkat $v=0$).</p>
  </details>
  <details>
  <summary><h3>B. Suku energi vibrasi anharmonik dan konvergensi tingkat energi</h3></summary>
  <p><strong>Catatan:</strong> Penyempitan jarak antar-tingkat energi seiring naiknya bilangan kuantum $v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi tingkat vibrasi Morse $G(v)$ menggunakan parameter anharmonisitas $\tilde{\nu}_e x_e$ [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Rumus eksak nilai eigen potensial Morse; konstanta anharmonisitas $x_e = \tilde{\nu}_e / (4D_e)$; jarak antar-tingkat $\Delta G_{v+1/2} = G(v+1) - G(v) = \tilde{\nu}_e - 2\tilde{\nu}_e x_e (v+1)$ yang menurun linear.</p>
  <h4>Definisi &amp; notasi</h4><p>$G(v) = \tilde{\nu}_e\left(v + \frac{1}{2}\right) - \tilde{\nu}_e x_e\left(v + \frac{1}{2}\right)^2$; $x_e = \frac{hc\tilde{\nu}_e}{4D_e}$ (tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $v = 0, 1, 2, \dots$ ke $G(v)$; tentukan jarak transisi fundamental ($v=0\to 1$) sebagai $\tilde{\nu}_{01} = \tilde{\nu}_e - 2\tilde{\nu}_e x_e$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($\tilde{\nu}_e = 2169{,}8\text{ cm}^{-1}$, $\tilde{\nu}_e x_e = 13{,}29\text{ cm}^{-1}$), diperoleh $\tilde{\nu}_{01} = 2169{,}8 - 26{,}58 = 2143{,}2\text{ cm}^{-1}$, sesuai dengan pusat pita eksperimen [S-3]. Latihan: Hitung energi transisi *overtone* pertama ($v=0\to 2$) bagi CO.</p>
  <h4>Batas Cakupan</h4><p>Suku orde tiga $\tilde{\nu}_e y_e (v+1/2)^3$ biasanya kecil dan diabaikan pada analisis dasar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6A. Memungkinkan ekstraksi $D_0$ dan $D_e$ lewat metode Birge-Sponer (Subbab 6D).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai terukur pita fundamental IR ($2143\text{ cm}^{-1}$ pada CO) sama persis dengan frekuensi harmonik kesetimbangan $\tilde{\nu}_e$ ($2170\text{ cm}^{-1}$).</p>
  </details>
  <details>
  <summary><h3>C. Pelanggaran aturan seleksi: pita overtone dan anharmonisitas elektrik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa transisi $\Delta v = \pm 2, \pm 3, \dots$ muncul meski lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dua mekanisme fisik munculnya pita *overtone* dalam spektroskopi inframerah dekat (NIR) [S-1].</p>
  <h4>Poin bahasan</h4><p>Anharmonisitas mekanik (fungsi gelombang Morse bukan Hermite-Gauss simetris sehingga $\langle v+2|x|v\rangle \neq 0$); anharmonisitas elektrik (suku $\frac{1}{2}(\partial^2\mu/\partial x^2)_0 x^2$ dalam ekspansi dipol); penurunan tajam intensitas seiring $\Delta v$ naik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}(0\to 2) = 2\tilde{\nu}_e - 6\tilde{\nu}_e x_e$; $\tilde{\nu}(0\to 3) = 3\tilde{\nu}_e - 12\tilde{\nu}_e x_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan dua persamaan linear dari $\tilde{\nu}_{01}$ dan $\tilde{\nu}_{02}$ untuk memperoleh $\tilde{\nu}_e$ dan $\tilde{\nu}_e x_e$ secara langsung dari data IR [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada HCl, fundamental berada di $2885{,}9\text{ cm}^{-1}$ dan *overtone* pertama di $5668{,}0\text{ cm}^{-1}$. Dari $2\tilde{\nu}_{01} - \tilde{\nu}_{02} = 2\tilde{\nu}_e x_e$, diperoleh $\tilde{\nu}_e x_e = 51{,}9\text{ cm}^{-1}$ dan $\tilde{\nu}_e = 2989{,}7\text{ cm}^{-1}$. Latihan: Hitung prediksi posisi *overtone* kedua ($0\to 3$) bagi HCl.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rasio intensitas *overtone* secara numerik dengan fungsi gelombang Morse lengkap.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B. Langsung menjelaskan pemisahan pita *overtone* dari fundamental.</p>
  <h4>Kesalahan umum</h4><p>Menulis posisi *overtone* pertama sebagai tepat $2\tilde{\nu}_{01}$; kenyataannya sedikit lebih kecil karena suku $-2\tilde{\nu}_e x_e$.</p>
  </details>
  <details>
  <summary><h3>D. Metode Birge-Sponer untuk menentukan energi disosiasi</h3></summary>
  <p><strong>Catatan:</strong> Ekstrapolasi grafis jumlah total energi hingga batas konvergensi disosiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi disosiasi $D_0$ dan $D_e$ dari deret jarak tingkat vibrasi $\Delta G_{v+1/2}$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Hubungan $D_0 = \sum_{v=0}^{v_{\max}} \Delta G_{v+1/2}$; bilangan kuantum maksimum $v_{\max} = \lfloor (1/(2x_e)) - 1/2 \rfloor$; luas segitiga di bawah grafik Birge-Sponer $\Delta G_{v+1/2}$ terhadap $(v+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_e = \frac{\tilde{\nu}_e}{4 x_e} = \frac{\tilde{\nu}_e^2}{4\tilde{\nu}_e x_e}$; $D_0 = D_e - G(0) = D_e - \frac{1}{2}\tilde{\nu}_e + \frac{1}{4}\tilde{\nu}_e x_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\Delta G_{v+1/2}$ terhadap $(v+1)$; temukan perpotongan sumbu mendatar ($\Delta G = 0$) untuk memperoleh $v_{\max}+1$; hitung luas daerah di bawah kurva [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl ($\tilde{\nu}_e = 2990\text{ cm}^{-1}$, $\tilde{\nu}_e x_e = 52{,}8\text{ cm}^{-1}$), rumus Morse memberi $D_e = 2990^2 / (4\times 52{,}8) = 42.330\text{ cm}^{-1} = 5{,}25\text{ eV}$ (sedikit di atas nilai eksperimen $4{,}62\text{ eV}$ karena suku anharmonik orde tinggi). Latihan: Hitung $D_0$ untuk CO dari data Morse Subbab 6B.</p>
  <h4>Batas Cakupan</h4><p>Ekstrapolasi linear Birge-Sponer cenderung melebih-lebihkan energi disosiasi karena potensial nyata melengkung di dekat disosiasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B dan 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ekstrapolasi linear dari beberapa tingkat rendah sebagai nilai $D_0$ eksak tanpa mencatat keterbatasannya.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan potensial harmonik dan Morse dalam daerah energi rendah vs tinggi</h3></summary>
  <p><strong>Catatan:</strong> Diagnosis batas validitas aproksimasi osilator harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi secara kuantitatif kapan koreksi anharmonik menjadi krusial dalam pemodelan vibrasi [S-1].</p>
  <h4>Poin bahasan</h4><p>Simetri kurva harmonik versus asimetri Morse (nilai rata-rata jarak ikatan $\langle R \rangle_v$ membesar saat $v$ naik); konvergensi tingkat energi; sifat ikatan ionik vs kovalen pada jarak besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan fraksional jarak tingkat: $\frac{\Delta G_{v+1/2} - \tilde{\nu}_e}{\tilde{\nu}_e} = -2 x_e (v+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $x_e$ untuk molekul target; evaluasi pada $v$ berapa deviasi relatif terhadap model harmonik melampaui $10\%$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($x_e = 0{,}00612$), deviasi $10\%$ baru tercapai pada $v \approx 7$; sedangkan untuk H$_2$ ($x_e = 0{,}027$), deviasi $10\%$ sudah terjadi pada $v = 1$. Latihan: Jelaskan mengapa ikatan yang mengandung atom hidrogen selalu jauh lebih anharmonik dibanding CO atau N$_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kurva potensial non-analitik seperti Rydberg-Klein-Rees (RKR).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B. Mempersiapkan pemahaman mengapa $\alpha_e$ (perubahan $B_v$) muncul pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai rata-rata panjang ikatan $\langle R \rangle_v$ tetap sama pada semua $v$ di potensial Morse; nyatanya ikatan memanjang saat $v$ membesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Spektroskopi Inframerah Ro-Vibrasional: Cabang P, Q, dan R</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan gerak rotasi dan vibrasi dalam spektrum inframerah resolusi tinggi, membentuk struktur halus cabang P, Q, dan R.</p>
  <details>
  <summary><h3>A. Suku energi ro-vibrasional gabungan dan aturan seleksi</h3></summary>
  <p><strong>Catatan:</strong> Kombinasi transisi vibrasi $\Delta v = \pm 1$ dengan perubahan momentum sudut $\Delta J$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan suku energi gabungan $S(v,J)$ dan memetakan aturan seleksi untuk molekul diatomik tertutup ($\Lambda = 0$) [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Penjumlahan $S(v,J) = G(v) + F(J)$; aturan seleksi $\Delta v = \pm 1$ dan $\Delta J = \pm 1$ (untuk $\Sigma$-states tanpa momentum sudut elektron orbital); kondisi munculnya cabang Q ($\Delta J = 0$) pada NO ($^2\Pi$).</p>
  <h4>Definisi &amp; notasi</h4><p>$S(v,J) = \tilde{\nu}_e\left(v + \frac{1}{2}\right) - \tilde{\nu}_e x_e\left(v + \frac{1}{2}\right)^2 + \tilde{B}J(J+1)$ (rotor kaku sebagai pendekatan awal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih $\tilde{\nu} = S(v+1, J') - S(v, J)$ untuk $J' = J-1$ (cabang P), $J' = J$ (cabang Q), dan $J' = J+1$ (cabang R) [S-1, S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spektrum IR CO dan HCl tidak memiliki cabang Q pada pusat pita $\tilde{\nu}_0$ (celah kosong selebar $4\tilde{B}$), sedangkan spektrum NO memiliki cabang Q yang jelas. Latihan: Mengapa celah kosong di tengah spektrum IR CO disebut *null gap*?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $\tilde{B}$ sama untuk $v=0$ dan $v=1$; perbedaan $B_v$ dibahas tuntas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3 dan Bab 5. Menjadi fondasi langsung penomoran garis pada Subbab 7B-7D.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan cabang Q selalu hadir di setiap spektrum IR molekul diatomik.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan posisi garis cabang R ($\Delta J = +1$)</h3></summary>
  <p><strong>Catatan:</strong> Cabang frekuensi tinggi di atas pusat pita vibrasi $\tilde{\nu}_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung posisi seluruh garis pada cabang R [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Transisi $(v=0, J) \to (v=1, J+1)$ untuk $J = 0, 1, 2, \dots$; penomoran $R(J)$; rumus posisi $\tilde{\nu}_R(J) = \tilde{\nu}_0 + 2\tilde{B}(J+1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_R(J) = \tilde{\nu}_0 + 2\tilde{B}(J+1)$ dengan $J = 0, 1, 2, \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $F(J+1) - F(J) = 2\tilde{B}(J+1)$; tambahkan ke $\tilde{\nu}_0$ untuk memperoleh deret garis $\tilde{\nu}_0 + 2\tilde{B}, \tilde{\nu}_0 + 4\tilde{B}, \tilde{\nu}_0 + 6\tilde{B}, \dots$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $^{12}$C$^{16}$O ($\tilde{\nu}_0 = 2143{,}27\text{ cm}^{-1}$, $\tilde{B} \approx 1{,}922\text{ cm}^{-1}$), garis $R(0)$ berada di $2147{,}11\text{ cm}^{-1}$ dan $R(1)$ di $2150{,}96\text{ cm}^{-1}$. Latihan: Hitung posisi $R(0)$, $R(1)$, dan $R(2)$ untuk $^{1}$H$^{35}$Cl ($\tilde{\nu}_0 = 2885{,}9\text{ cm}^{-1}$, $\tilde{B} = 10{,}44\text{ cm}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Masih menggunakan $\tilde{B}$ konstan; konvergensi garis cabang R pada $J$ tinggi dijelaskan pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A. Berpasangan langsung dengan cabang P pada Subbab 7C.</p>
  <h4>Kesalahan umum</h4><p>Melabeli garis pertama cabang R sebagai $R(1)$, padahal berasal dari tingkat awal $J = 0$ sehingga disebut $R(0)$.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan posisi garis cabang P ($\Delta J = -1$)</h3></summary>
  <p><strong>Catatan:</strong> Cabang frekuensi rendah di bawah pusat pita vibrasi $\tilde{\nu}_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menghitung posisi seluruh garis pada cabang P serta membedakan penomorannya dari cabang R [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Transisi $(v=0, J) \to (v=1, J-1)$ untuk $J = 1, 2, 3, \dots$ (tidak ada $P(0)$); rumus posisi $\tilde{\nu}_P(J) = \tilde{\nu}_0 - 2\tilde{B}J$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_P(J) = \tilde{\nu}_0 - 2\tilde{B}J$ dengan $J = 1, 2, 3, \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $F(J-1) - F(J) = -2\tilde{B}J$; susun deret $\tilde{\nu}_0 - 2\tilde{B}, \tilde{\nu}_0 - 4\tilde{B}, \tilde{\nu}_0 - 6\tilde{B}, \dots$; catat jarak $R(0) - P(1) = 4\tilde{B}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $^{12}$C$^{16}$O, $P(1)$ berada di $2139{,}43\text{ cm}^{-1}$ dan $P(2)$ di $2135{,}58\text{ cm}^{-1}$; jarak $R(0) - P(1) = 7{,}68\text{ cm}^{-1} = 4\tilde{B}$. Latihan: Hitung posisi $P(1)$, $P(2)$, dan $P(3)$ untuk $^{1}$H$^{35}$Cl.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transisi cabang P dari pita panas ($v=1\to 2$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A dan 7B.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan garis $P(0)$ dalam daftar spektrum; mustahil secara fisik karena $J' = -1$ tidak eksis.</p>
  </details>
  <details>
  <summary><h3>D. Indeks tunggal $m$ dan representasi terpadu spektrum ro-vibrasional</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan cabang P dan R ke dalam satu kurva polinomial kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatukan cabang P dan R menggunakan indeks $m$ sehingga seluruh spektrum mudah dianalisis secara regresi [S-3].</p>
  <h4>Poin bahasan</h4><p>Definisi $m = J+1$ untuk cabang R ($m = +1, +2, \dots$) dan $m = -J$ untuk cabang P ($m = -1, -2, \dots$); tidak ada garis pada $m=0$; bentuk linear $\tilde{\nu}(m) = \tilde{\nu}_0 + 2\tilde{B}m$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}(m) = \tilde{\nu}_0 + (B_1 + B_0)m + (B_1 - B_0)m^2 - 4\tilde{D}m^3$ (bentuk lengkap termasuk Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh label garis $P(J)$ menjadi $m = -J$ dan $R(J)$ menjadi $m = J+1$; sesuaikan data ke polinomial dalam $m$ untuk mengekstrak pusat pita $\tilde{\nu}_0$ dan konstanta rotasi [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis $P(2)$ menjadi $m = -2$, $P(1)$ menjadi $m = -1$, $R(0)$ menjadi $m = +1$, $R(1)$ menjadi $m = +2$. Pada model rotor kaku, plot $\tilde{\nu}(m)$ terhadap $m$ menghasilkan garis lurus dengan intersep $\tilde{\nu}_0$ dan kemiringan $2\tilde{B}$. Latihan: Petakan $P(5)$ dan $R(4)$ ke nilai $m$ dan hitung jaraknya pada CO.</p>
  <h4>Batas Cakupan</h4><p>Representasi awal linear sebelum memperhitungkan $B_1 \neq B_0$ (lihat Bab 8).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7B dan 7C. Langsung menjadi alat analisis utama untuk data CO pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $m = 0$ ke cabang R ($R(0)$ harus $m = +1$, bukan $0$).</p>
  </details>
  <details>
  <summary><h3>E. Amplop intensitas cabang P dan R sebagai termometer gas</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan puncak intensitas cabang P dan R untuk mengukur suhu sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan suhu rotasi gas dari indeks $J_{\max}$ pada puncak amplop cabang R atau P [S-1].</p>
  <h4>Poin bahasan</h4><p>Bentuk dua lobus simetris di kiri dan kanan pusat pita $\tilde{\nu}_0$; lokasi puncak cabang R dan P yang sangat dekat dengan $J_{\max} = \sqrt{k_B T/(2hc\tilde{B})} - 1/2$; aplikasi termometri gas non-kontak.</p>
  <h4>Definisi &amp; notasi</h4><p>$T \approx \frac{2hc\tilde{B}}{k_B}\left(J_{\max} + \frac{1}{2}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi nomor garis paling intens pada cabang R; substitusi ke rumus suhu; bandingkan estimasi suhu dari cabang P dan R untuk memeriksa kesetimbangan termal lokal [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada spektrum IR CO, puncak intensitas cabang R muncul di $R(7)$ ($J_{\max}=7$), memberi $T \approx 2(1{,}4388\text{ cm}\cdot\text{K})(1{,}922\text{ cm}^{-1})(7{,}5)^2 = 311\text{ K}$. Latihan: Jika puncak cabang R HCl ($	ilde{B} = 10{,}44\text{ cm}^{-1}$) berada pada $R(3)$, estimasikan suhu gas.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat bila sampel optis tipis (tanpa kejenuhan absorpsi) dan berada dalam kesetimbangan termal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2E dan 7D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks $m$ atau frekuensi mutlak puncak alih-alih bilangan kuantum tingkat awal $J_{\max}$ saat menghitung suhu.</p>
  </details>
  <details>
  <summary><h3>F. Cabang Q pada molekul dengan momentum sudut elektronik $\Lambda \neq 0$</h3></summary>
  <p><strong>Catatan:</strong> Pengecualian aturan seleksi pada molekul radikal seperti NO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa oksida nitrat (NO) memperlihatkan cabang Q yang kuat di pusat pita IR [S-1].</p>
  <h4>Poin bahasan</h4><p>Momentum sudut orbital elektronik di sepanjang sumbu antarinukleus $\Lambda$; keadaan dasar NO berupa $^2\Pi$ ($\Lambda = 1$); aturan seleksi menjadi $\Delta J = 0, \pm 1$; posisi garis cabang Q yang menumpuk rapat di sekitar $\tilde{\nu}_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_Q(J) = \tilde{\nu}_0 + (B_1 - B_0)J(J+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\tilde{\nu}_Q(J)$ untuk $J=1, 2, 3, \dots$; perhatikan bahwa karena $|B_1 - B_0| \ll B_0$, seluruh garis cabang Q berkumpul membentuk puncak tajam tunggal di sekitar $\tilde{\nu}_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk NO ($\tilde{\nu}_0 \approx 1876\text{ cm}^{-1}$, $B_1 - B_0 \approx -0{,}0178\text{ cm}^{-1}$), pergeseran cabang Q dari $J=1$ sampai $J=10$ hanya sekitar $-1{,}9\text{ cm}^{-1}$. Latihan: Bandingkan bentuk tengah pita spektrum IR CO dan NO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemecahan *spin-orbit* ($^2\Pi_{1/2}$ dan $^2\Pi_{3/2}$) maupun *lambda-doubling* secara detail.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7A dan 7D. Melengkapi gambaran utuh tiga cabang P, Q, R dalam spektroskopi diatomik.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh molekul diatomik dengan cabang Q adalah molekul poliatomik bengkok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Interaksi Rotasi-Vibrasi dan Metode Selisih Kombinasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana anharmonisitas menyebabkan konstanta rotasi bergantung pada keadaan vibrasi ($B_v$) dan cara mengekstrak $B_0, B_1, B_e$, serta $\alpha_e$ secara presisi.</p>
  <details>
  <summary><h3>A. Ketergantungan konstanta rotasi terhadap keadaan vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa panjang ikatan efektif membesar ketika tingkat vibrasi meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan hubungan $\tilde{B}_v = \tilde{B}_e - \alpha_e(v + 1/2)$ dari asimetri potensial Morse [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Nilai rata-rata $\langle 1/R^2 \rangle_v$ yang berbeda dari $1/R_e^2$; efek anharmonisitas yang mendorong $\langle R \rangle_v$ membesar saat $v$ naik; definisi konstanta kopling rotasi-vibrasi $\alpha_e$; pembedaan $R_e$ dan $R_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{B}_v = \frac{h}{8\pi^2 c \mu}\left\langle \frac{1}{R^2}\right\rangle_v = \tilde{B}_e - \alpha_e\left(v + \frac{1}{2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\tilde{B}_0 = \tilde{B}_e - \frac{1}{2}\alpha_e$ dan $\tilde{B}_1 = \tilde{B}_e - \frac{3}{2}\alpha_e$; tentukan $\alpha_e = \tilde{B}_0 - \tilde{B}_1$ dan $\tilde{B}_e = \tilde{B}_0 + \frac{1}{2}\alpha_e$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $^{12}$C$^{16}$O, $\tilde{B}_0 = 1{,}9225\text{ cm}^{-1}$ dan $\tilde{B}_1 = 1{,}9050\text{ cm}^{-1}$, sehingga $\alpha_e = 0{,}0175\text{ cm}^{-1}$ dan $\tilde{B}_e = 1{,}9313\text{ cm}^{-1}$. Latihan: Hitung $\tilde{B}_2$ bagi $^{12}$C$^{16}$O dari nilai $\tilde{B}_e$ dan $\alpha_e$ tersebut.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku orde kuadrat $\gamma_e(v+1/2)^2$ yang sangat kecil pada kebanyakan diatomik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6E dan 7D. Memicu asimetri jarak garis cabang P dan R pada Subbab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\langle 1/R^2 \rangle_v = 1 / \langle R \rangle_v^2$; keduanya tidak sama akibat fluktuasi vibrasi kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Asimetri cabang P dan R serta pembentukan kepala pita (band head)</h3></summary>
  <p><strong>Catatan:</strong> Efek suku kuadratik $(\tilde{B}_1 - \tilde{B}_0)m^2$ pada jarak antar-garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perapatan garis di cabang R dan pelebaran di cabang P ketika $\tilde{B}_1 < \tilde{B}_0$ [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Persamaan lengkap $\tilde{\nu}(m) = \tilde{\nu}_0 + (\tilde{B}_1 + \tilde{B}_0)m + (\tilde{B}_1 - \tilde{B}_0)m^2$; mengapa karena $\tilde{B}_1 - \tilde{B}_0 = -\alpha_e < 0$, jarak garis cabang R menyempit dan dapat berbalik arah membentuk kepala pita (*band head*).</p>
  <h4>Definisi &amp; notasi</h4><p>$m_{\text{head}} = -\frac{\tilde{B}_1 + \tilde{B}_0}{2(\tilde{B}_1 - \tilde{B}_0)} = \frac{\tilde{B}_1 + \tilde{B}_0}{2\alpha_e}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $\tilde{\nu}(m)$ terhadap $m$ dan atur $d\tilde{\nu}/dm = 0$ untuk menemukan nilai $m$ di mana cabang R mulai melipat kembali ke bilangan gelombang lebih rendah [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO ($\tilde{B}_1 + \tilde{B}_0 = 3{,}8275\text{ cm}^{-1}$, $\alpha_e = 0{,}0175\text{ cm}^{-1}$), kepala pita cabang R diprediksi berada di $m_{\text{head}} \approx 109$. Latihan: Tentukan apakah kepala pita terbentuk di cabang P atau R apabila dalam suatu transisi elektronik $\tilde{B}' > \tilde{B}''$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $m_{\text{head}}$ sederhana belum memasukkan suku distorsi sentrifugal $-4\tilde{D}m^3$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 7D dan 8A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua kepala pita (*band head*) selalu muncul di cabang R; kenyataannya bila ikatan memendek pada keadaan atas, kepala pita muncul di cabang P.</p>
  </details>
  <details>
  <summary><h3>C. Metode selisih kombinasi untuk memisahkan $\tilde{B}_0$ dan $\tilde{B}_1$</h3></summary>
  <p><strong>Catatan:</strong> Trik aljabar brilian untuk mengisolasi tingkat energi bawah dan atas secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menerapkan selisih kombinasi $\Delta_2 F''(J)$ dan $\Delta_2 F'(J)$ guna menentukan $\tilde{B}_0, \tilde{B}_1$ secara independen [S-3].</p>
  <h4>Poin bahasan</h4><p>Pemilihan pasangan transisi dengan tingkat atas sama ($R(J-1) - P(J+1)$) untuk memperoleh selisih tingkat bawah $v=0$; pasangan dengan tingkat bawah sama ($R(J) - P(J)$) untuk tingkat atas $v=1$; pemisahan galat model.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta_2 F''(J) = \tilde{\nu}_R(J-1) - \tilde{\nu}_P(J+1) = (4\tilde{B}_0 - 6\tilde{D}_0)\left(J + \frac{1}{2}\right) - 8\tilde{D}_0\left(J + \frac{1}{2}\right)^3$; $\Delta_2 F'(J) = \tilde{\nu}_R(J) - \tilde{\nu}_P(J) = (4\tilde{B}_1 - 6\tilde{D}_1)\left(J + \frac{1}{2}\right) - 8\tilde{D}_1\left(J + \frac{1}{2}\right)^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tabel selisih kombinasi dari spektrum IR; lakukan regresi linear $\Delta_2 F / (J+1/2)$ terhadap $(J+1/2)^2$ untuk mendapatkan $\tilde{B}_v$ dan $\tilde{D}_v$ masing-masing tingkat vibrasi secara terpisah [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk CO, dari $\tilde{\nu}_R(0) = 2147{,}08\text{ cm}^{-1}$ dan $\tilde{\nu}_P(2) = 2135{,}55\text{ cm}^{-1}$, diperoleh $\Delta_2 F''(1) = 11{,}53\text{ cm}^{-1} \approx 6\tilde{B}_0$, sehingga $\tilde{B}_0 \approx 1{,}922\text{ cm}^{-1}$. Latihan: Tulis kombinasi garis mana yang mengisolasi selisih tingkat $J=4$ dan $J=2$ pada keadaan $v=1$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan identifikasi akurat kedua cabang P dan R dengan pasangan $J$ lengkap tanpa tumpang tindih isotop.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 4C dan 8A. Langsung dipakai pada analisis lengkap data spektrum CO (Subbab 8D).</p>
  <h4>Kesalahan umum</h4><p>Menukar rumus $R(J-1) - P(J+1)$ dengan $R(J) - P(J)$ sehingga tertukar antara konstanta keadaan dasar dan keadaan tereksitasi.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus lengkap: analisis spektrum IR karbon monoksida (CO)</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi seluruh parameter mekanika kuantum CO dari satu spektrum IR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur kerja terpadu untuk mengekstrak $\tilde{\nu}_0, \tilde{B}_0, \tilde{B}_1, \tilde{B}_e, \alpha_e, R_e$, dan $k$ dari spektrum IR CO [S-3].</p>
  <h4>Poin bahasan</h4><p>Pengumpulan puncak $P(J)$ dan $R(J)$ $^{12}$C$^{16}$O sekitar $2143\text{ cm}^{-1}$; pemasangan polinomial terhadap $m$; verifikasi konsistensi terhadap selisih kombinasi; perbandingan $R_e$ terhadap $R_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter acuan CO: $\tilde{\nu}_0 = 2143{,}27\text{ cm}^{-1}$, $\tilde{B}_e = 1{,}9313\text{ cm}^{-1}$, $\alpha_e = 0{,}0175\text{ cm}^{-1}$, $R_e = 112{,}8\text{ pm}$, $k = 1902\text{ N/m}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan fit $\tilde{\nu}(m) = c_0 + c_1 m + c_2 m^2 + c_3 m^3$; petakan $c_0 = \tilde{\nu}_0$, $c_1 = \tilde{B}_1 + \tilde{B}_0$, $c_2 = \tilde{B}_1 - \tilde{B}_0$, $c_3 = -4\tilde{D}$; hitung $\tilde{B}_e$ dan $R_e$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $c_1 = 3{,}8275\text{ cm}^{-1}$ dan $c_2 = -0{,}0175\text{ cm}^{-1}$, diperoleh $\tilde{B}_1 = (c_1+c_2)/2 = 1{,}9050\text{ cm}^{-1}$ dan $\tilde{B}_0 = (c_1-c_2)/2 = 1{,}9225\text{ cm}^{-1}$. Latihan: Hitung selisih $R_0 - R_e$ untuk CO dalam satuan pikometer (pm).</p>
  <h4>Batas Cakupan</h4><p>Menangani hanya isotopolog utama $^{12}$C$^{16}$O; puncak lemah $^{13}$C$^{16}$O dibahas pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8A-8C. Merangkum seluruh Bab 1-8 dalam satu aplikasi eksperimental nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku $-4\tilde{D}m^3$ pada data resolusi tinggi sehingga nilai $c_1$ sedikit bias.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan panjang ikatan $R_e$, $R_0$, dan interpretasi fisiknya</h3></summary>
  <p><strong>Catatan:</strong> Mengapa panjang ikatan terukur eksperimen sedikit bergeser akibat getaran titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan $R_0$ dan $R_e$ serta menjelaskan mengapa substitusi isotop mengubah $R_0$ tetapi bukan $R_e$ [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Definisi $R_e$ (minimum kurva Born-Oppenheimer, independen massa isotop) versus $R_0 = (h/(8\pi^2 c \mu \tilde{B}_0))^{1/2}$ (rata-rata vibrasi $v=0$, bergantung massa); konsekuensi pada penentuan struktur presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_0 = \left\langle \frac{1}{R^2}\right\rangle_0^{-1/2} > R_e$ pada potensial Morse asimetris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $R_e$ dari $\tilde{B}_e$ dan $R_0$ dari $\tilde{B}_0$; nyatakan selisih absolut dan relatif $(R_0 - R_e)/R_e$ dalam persen [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada HCl, $R_e = 127{,}46\text{ pm}$ sedangkan $R_0 = 128{,}39\text{ pm}$ (lebih panjang $0{,}93\text{ pm}$ atau $0{,}73\%$ karena getaran nol besar pada atom H ringan). Latihan: Bandingkan $(R_0 - R_e)/R_e$ antara HCl dan DCl secara kualitatif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi Born-Oppenheimer orde tinggi (*mass-independent* $r_e$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8D. Langsung mengantar ke efek isotop pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan $R_0$ antara HCl dan DCl membuktikan bahwa potensial ikatan kimianya berubah saat neutron ditambahkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Efek Isotop, Statistik Spin Inti, dan Spektroskopi Raman Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergeseran frekuensi akibat substitusi isotop, efek simetri fermion/boson pada molekul homonuklir, serta hamburan Raman untuk molekul nonpolar.</p>
  <details>
  <summary><h3>A. Pergeseran isotop pada spektrum rotasi dan vibrasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan invariansi konstanta gaya $k$ dan $R_e$ di bawah substitusi isotop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pergeseran frekuensi vibrasi $\tilde{\nu}_e$ dan rotasi $\tilde{B}_e$ akibat penggantian isotop [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Invariansi permukaan energi potensial Born-Oppenheimer; penskalaan $\tilde{B}'_e / \tilde{B}_e = \mu / \mu'$; penskalaan $\tilde{\nu}'_e / \tilde{\nu}_e = \sqrt{\mu / \mu'}$; identifikasi isotop dalam sampel gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor massa $\rho = \sqrt{\frac{\mu}{\mu'}}$; $\tilde{\nu}'_e = \rho\,\tilde{\nu}_e$; $\tilde{\nu}'_e x'_e = \rho^2\,\tilde{\nu}_e x_e$; $\tilde{B}'_e = \rho^2\,\tilde{B}_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung massa tereduksi kedua isotopolog menggunakan massa isotop murni (bukan massa rata-rata tabel periodik); terapkan faktor $\rho$ dan $\rho^2$ ke konstanta spektroskopi [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada substitusi $^{12}$C$^{16}$O ($\mu = 6{,}8562\text{ u}$) ke $^{13}$C$^{16}$O ($\mu' = 7{,}1724\text{ u}$), diperoleh $\rho = 0{,}9777$, sehingga $\tilde{\nu}'_{01} \approx 2096\text{ cm}^{-1}$ (turun $47\text{ cm}^{-1}$). Latihan: Hitung rasio frekuensi vibrasi dan rotasi antara $^{1}$H$^{35}$Cl dan $^{2}$D$^{35}$Cl.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi pemecahan non-adiabatik Born-Oppenheimer yang sangat kecil ($\sim 10^{-4}$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2C dan 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan frekuensi vibrasi dengan $\mu/\mu'$ alih-alih $\sqrt{\mu/\mu'}$.</p>
  </details>
  <details>
  <summary><h3>B. Statistik spin inti pada molekul diatomik homonuklir</h3></summary>
  <p><strong>Catatan:</strong> Konsekuensi prinsip Pauli pada rotasi molekul seperti H$_2$, D$_2$, N$_2$, dan O$_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan bobot statistik genap-ganjil $J$ pada molekul homonuklir dari spin inti $I$ [S-2].</p>
  <h4>Poin bahasan</h4><p>Simetri tukar dua inti identik: antisimetrik untuk fermion ($I$ setengah bulat, mis. H$_2$ dengan $I=1/2$) dan simetrik untuk boson ($I$ bulat, mis. D$_2$ dengan $I=1$, N$_2$ dengan $I=1$, $^{16}$O$_2$ dengan $I=0$); konsep *ortho* dan *para* hidrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio bobot statistik $g_{\text{sim}} / g_{\text{antisim}} = (I+1)/I$; untuk $^{16}$O$_2$ ($I=0$), hanya tingkat ganjil $J=1,3,5,\dots$ yang hadir pada keadaan dasar elektronik $^3\Sigma_g^-$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi paritas total $\Psi_{\text{tot}} = \psi_e \chi_v Y_{J,M_J} \chi_{\text{spin}}$ terhadap pertukaran dua inti; pasangkan paritas rotasi $(-1)^J$ dengan paritas spin inti yang diizinkan [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada H$_2$ ($I=1/2$, fermion, $\psi_e \chi_v$ simetrik), *para*-H$_2$ (spin singlet antisimetrik, $g=1$) hanya boleh menempati $J$ genap, sedangkan *ortho*-H$_2$ (spin triplet simetrik, $g=3$) hanya boleh menempati $J$ ganjil. Latihan: Tentukan rasio intensitas garis ganjil terhadap genap pada spektrum Raman N$_2$ ($I=1$, $^1\Sigma_g^+$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keadaan dasar elektronik simetri $\Sigma_g^+$, $\Sigma_g^-$, dan efek pada populasi rotasi; tidak membahas katalisis konversi *ortho-para*.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 2D dan pengetahuan dasar spin kuantum identik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan dasar elektronik O$_2$ simetrik seperti N$_2$, sehingga salah memprediksi tingkat $J$ genap yang ada pada $^{16}$O$_2$.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Raman rotasi murni dan aturan seleksi $\Delta J = 0, \pm 2$</h3></summary>
  <p><strong>Catatan:</strong> Cara mengukur konstanta rotasi molekul nonpolar homonuklir (N$_2$, O$_2$, H$_2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi garis Stokes dan anti-Stokes Raman rotasi serta membedakannya dari gelombang mikro [S-1].</p>
  <h4>Poin bahasan</h4><p>Polarisabilitas anisotropik $\Delta\alpha = \alpha_\parallel - \alpha_\perp \neq 0$; aturan seleksi $\Delta J = 0$ (Rayleigh), $+2$ (Stokes), $-2$ (anti-Stokes); jarak garis pertama $6\tilde{B}$ dan antar-garis $4\tilde{B}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\Delta\tilde{\nu}_J| = F(J+2) - F(J) = 4\tilde{B}\left(J + \frac{3}{2}\right)$ dengan $J = 0, 1, 2, \dots$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $F(J+2) - F(J)$ untuk $J=0, 1, 2, \dots$ sehingga diperoleh deret pergeseran $6\tilde{B}, 10\tilde{B}, 14\tilde{B}, \dots$; tentukan $\tilde{B}$ dari spasi $4\tilde{B}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Spektrum Raman rotasi $^{14}$N$_2$ ($\tilde{B} = 1{,}990\text{ cm}^{-1}$) memiliki pergeseran Stokes pertama pada $6\tilde{B} = 11{,}94\text{ cm}^{-1}$ dan spasi antar-garis $4\tilde{B} = 7{,}96\text{ cm}^{-1}$ dengan alternasi intensitas 2:1. Latihan: Hitung tiga pergeseran Stokes pertama untuk $^{16}$O$_2$ ($\tilde{B} = 1{,}438\text{ cm}^{-1}$, ingat hanya $J$ ganjil yang eksis).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik spektroskopi Raman non-linear (CARS/SRS).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 3B dan 9B.</p>
  <h4>Kesalahan umum</h4><p>Menulis spasi antar-garis Raman rotasi sebagai $2\tilde{B}$ seperti gelombang mikro, padahal nilainya $4\tilde{B}$.</p>
  </details>
  <details>
  <summary><h3>D. Spektroskopi Raman vibrasional dan cabang O, Q, S</h3></summary>
  <p><strong>Catatan:</strong> Alternatif komplementer bagi spektroskopi IR untuk getaran homonuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan syarat aktif Raman vibrasi ($(\partial\alpha/\partial x)_0 \neq 0$) dari aktif IR serta memahami struktur cabang O, Q, S [S-1].</p>
  <h4>Poin bahasan</h4><p>Perubahan polarisabilitas terhadap koordinat ikatan; aturan seleksi $\Delta v = \pm 1$ dan $\Delta J = 0, \pm 2$ (cabang O: $-2$, Q: $0$, S: $+2$); mengapa N$_2$ dan O$_2$ aktif Raman walau tidak aktif IR; prinsip saling eksklusif pada molekul bersimetri pusat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_S(J) = \tilde{\nu}_0 + 4\tilde{B}\left(J + \frac{3}{2}\right)$; $\tilde{\nu}_O(J) = \tilde{\nu}_0 - 4\tilde{B}\left(J - \frac{1}{2}\right)$ ($J \ge 2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan momen dipol dan perubahan polarisabilitas selama getaran regangan molekul homonuklir; hitung rasio intensitas anti-Stokes terhadap Stokes $\propto e^{-hc\tilde{\nu}_0/k_B T}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada N$_2$ ($	ilde{\nu}_0 = 2331\text{ cm}^{-1}$) pada $T = 300\text{ K}$, rasio populasi anti-Stokes terhadap Stokes adalah $e^{-2331/208{,}5} \approx 1{,}4\times 10^{-5}$. Latihan: Jelaskan secara kualitatif mengapa garis Stokes jauh lebih kuat daripada anti-Stokes pada suhu ruang.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas diatomik; analisis simetri teori grup untuk molekul poliatomik berada di ranah Fisika Molekul.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 5D dan 9C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan hamburan Raman adalah absorpsi foton diikuti emisi foton kedua melalui keadaan nyata; sebenarnya merupakan hamburan melalui keadaan virtual.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan isotop ganda pada pita ro-vibrasional resolusi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi kelimpahan isotop alami seperti $^{35}$Cl/$^{37}$Cl dalam satu spektrum HCl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pemisahan garis ganda (*doublet*) pada spektrum IR HCl akibat keberadaan $^{1}$H$^{35}$Cl dan $^{1}$H$^{37}$Cl [S-1, S-3].</p>
  <h4>Poin bahasan</h4><p>Kelimpahan alami $^{35}$Cl ($75{,}8\%$) vs $^{37}$Cl ($24{,}2\%$); rasio tinggi puncak sekitar $3:1$; pergeseran pusat pita $\tilde{\nu}_0$ dan perbedaan spasi garis rotasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\tilde{\nu}_0 = (1 - \rho)\tilde{\nu}_0$; untuk $^{1}$H$^{35}$Cl/$^{1}$H$^{37}$Cl, $\rho = 0{,}99924$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mu_{35}$ dan $\mu_{37}$, peroleh faktor $\rho = \sqrt{\mu_{35}/\mu_{37}}$, lalu kalikan $(1-\rho)$ dengan pusat pita $2885{,}9\text{ cm}^{-1}$ untuk memprediksi jarak *doublet* [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk HCl, $\Delta\tilde{\nu}_0 \approx (1 - 0{,}99924)\times 2885{,}9 \approx 2{,}2\text{ cm}^{-1}$, mudah dipisahkan oleh spektrometer IR standar dengan rasio tinggi $3:1$. Latihan: Hitung perkiraan pemisahan *doublet* pada HBr ($^{79}$Br vs $^{81}$Br).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemisahan hiperhalus akibat momen kuadrupol inti.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8D dan 9A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan spasi garis rotasi jauh lebih besar dari pergeseran pusat pita vibrasi pada *doublet* HCl.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transisi Elektronik Molekul dan Prinsip Franck-Condon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan transisi UV-tampak antar-kurva energi potensial elektronik yang menghasilkan struktur pita vibronik dan distribusi intensitas Franck-Condon.</p>
  <details>
  <summary><h3>A. Faktorisasi Born-Oppenheimer untuk momen dipol transisi elektronik</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan integral transisi menjadi bagian elektronik dan tumpang-tindih vibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan faktor Franck-Condon sebagai kuadrat integral tumpang-tindih fungsi gelombang vibrasi [S-4, S-5].</p>
  <h4>Poin bahasan</h4><p>Aproksimasi Condon (momen dipol elektronik $\mu_{eg}(R)$ dianggap tidak bergantung kuat pada $R$); pemfaktoran $\langle \psi_e' \chi_{v'} | \hat{\boldsymbol{\mu}} | \psi_e'' \chi_{v''} \rangle \approx \mu_{eg}(R_e) \langle \chi_{v'} | \chi_{v''} \rangle$; definisi *Franck-Condon Factor* (FCF).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{v' \leftarrow v''} \propto |\mu_{eg}|^2 \cdot \left|\langle \chi_{v'} | \chi_{v''} \rangle\right|^2$; aturan jumlah $\sum_{v'} |\langle \chi_{v'} | \chi_{v''} \rangle|^2 = 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi produk Born-Oppenheimer ke elemen matriks dipol; keluarkan $\mu_{eg}(R_e)$ dari integral nuklir berdasarkan aproksimasi Condon; kuadratkan integral tumpang-tindih $S_{v',v''} = \int \chi_{v'}^*(R)\chi_{v''}(R)\,dR$ [S-4, S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila dua kurva potensial identik ($R_e' = R_e''$, $\omega_e' = \omega_e''$), ortogonalitas memberi $S_{v',v''} = \delta_{v',v''}$ sehingga hanya transisi $0\to 0$ yang muncul. Latihan: Jelaskan arti fisik aturan jumlah $\sum_{v'} |S_{v',v''}|^2 = 1$ menggunakan kelengkapan basis vibrasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan efek *Herzberg-Teller* (ketergantungan kuat $\mu_{eg}(R)$ pada koordinat nuklir) untuk transisi terlarang simetri.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 1B, 1E, dan 5C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan aturan seleksi vibrasi murni ($\Delta v = \pm 1$) dengan transisi vibronik; pada transisi elektronik semua $\Delta v = 0, 1, 2, \dots$ dapat terjadi.</p>
  </details>
  <details>
  <summary><h3>B. Tafsiran klasik dan kuantum transisi vertikal</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jarak antarnukleus dianggap konstan selama lompatan elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kecepatan transisi elektronik ($\sim 10^{-15}\text{ s}$) terhadap periode getaran inti ($\sim 10^{-13}\text{ s}$) untuk menjelaskan transisi vertikal [S-4].</p>
  <h4>Poin bahasan</h4><p>Panah vertikal pada diagram kurva energi potensial $U(R)$; transisi dari maksimum probabilitas $\chi_{v''=0}(R)$ di $R = R_e''$ menuju kurva atas; kondisi kapan puncak terkuat adalah $0\to 0$ versus $0\to v' > 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu $\tau_e \sim 10^{-15}\text{ s} \ll \tau_{\text{vib}} \sim 10^{-13}\text{ s}$; pergeseran kesetimbangan $\Delta R_e = R_e' - R_e''$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan garis vertikal dari $R_e''$ pada kurva dasar memotong kurva atas; tentukan tingkat $v'$ yang titik balik klasiknya paling dekat dengan titik potong vertikal tersebut [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada O$_2$ ($X^3\Sigma_g^- \to B^3\Sigma_u^-$), panjang ikatan meningkat tajam dari $121\text{ pm}$ ke $160\text{ pm}$, sehingga transisi vertikal berakhir di daerah $v'$ tinggi bahkan kontinuum disosiasi. Latihan: Prediksikan secara kualitatif bentuk spektrum absorpsi jika $R_e' \approx R_e''$.</p>
  <h4>Batas Cakupan</h4><p>Representasi semi-klasik; perhitungan kuantitatif membutuhkan evaluasi analitik FCF (Subbab 10C).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menggambar panah transisi elektronik miring dari minimum dasar ke minimum keadaan tereksitasi.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Franck-Condon analitik untuk dua osilator harmonik tergeser</h3></summary>
  <p><strong>Catatan:</strong> Rumus distribusi Poisson untuk intensitas deret vibronik $0 \to n$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FCF $0 \to n$ menggunakan parameter pergeseran tak berdimensi Huang-Rhys $S = d^2$ [S-4, S-5].</p>
  <h4>Poin bahasan</h4><p>Dua kurva harmonik dengan frekuensi sama $\omega_e$ dan pergeseran $\Delta R_e$; integral tumpang-tindih $0\to 0$ sebesar $S_{00} = e^{-\alpha(\Delta R_e)^2/4}$; distribusi Poisson $|\langle n|0\rangle|^2 = e^{-S} S^n / n!$.</p>
  <h4>Definisi &amp; notasi</h4><p>$S = d^2 = \frac{\mu\omega_e}{2\hbar}(\Delta R_e)^2$; $|\langle n | 0 \rangle|^2 = \frac{e^{-S} S^n}{n!}$; nilai rata-rata $\langle n \rangle = S$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung parameter Huang-Rhys $S$ dari $\mu, \omega_e, \Delta R_e$; evaluasi probabilitas untuk $n = 0, 1, 2, 3, \dots$; pastikan jumlah mendekati 1 [S-4, S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $S = 2{,}0$, maka $P(0\to 0) = e^{-2} = 0{,}135$, $P(0\to 1) = 0{,}271$, $P(0\to 2) = 0{,}271$, $P(0\to 3) = 0{,}180$; puncaknya berada di $n = 1$ dan $2$. Latihan: Tentukan nilai $\Delta R_e$ yang diperlukan agar $P(0\to 0) = e^{-1} = 0{,}368$ untuk molekul dengan $\alpha = 4{,}0\times 10^{22}\text{ m}^{-2}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan frekuensi vibrasi sama ($\omega_e' = \omega_e''$); perbedaan frekuensi memerlukan faktor koreksi *Duschinsky/frequency shift*.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10A dan 10B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor eksponensial $e^{-\alpha(\Delta R_e)^2/2}$ langsung untuk probabilitas padahal itu adalah nilai kuadrat dari $e^{-\alpha(\Delta R_e)^2/4}$.</p>
  </details>
  <details>
  <summary><h3>D. Pergeseran Stokes antara spektrum absorpsi dan fluoresensi</h3></summary>
  <p><strong>Catatan:</strong> Cermin simetri vibronik dan hilangnya energi melalui relaksasi vibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal-usul *mirror image rule* dan besarnya pergeseran Stokes sebesar $2 S \hbar\omega_e$ [S-5].</p>
  <h4>Poin bahasan</h4><p>Absorpsi vertikal dari $v''=0$ ke $v'\approx S$; relaksasi non-radiatif cepat ke $v'=0$; emisi fluoresensi vertikal ke $v''\approx S$; kesimetrian bayangan cermin bila $\omega_e' = \omega_e''$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi reorganisasi $\lambda = S\hbar\omega_e$; pergeseran Stokes $\Delta E_{\text{Stokes}} = 2\lambda = 2S\hbar\omega_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih antara puncak absorpsi dan puncak fluoresensi dalam $\text{cm}^{-1}$; bagi dengan $2\tilde{\nu}_e$ untuk menaksir parameter Huang-Rhys $S$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu molekul dengan $\tilde{\nu}_e = 1000\text{ cm}^{-1}$ memiliki pergeseran Stokes $4000\text{ cm}^{-1}$, sehingga $S = 4000/(2\times 1000) = 2{,}0$. Latihan: Mengapa garis $0\to 0$ dalam absorpsi dan emisi seharusnya berimpit pada molekul terisolasi?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pergeseran Stokes akibat pelarut polar (solvatokromisme).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengira pergeseran Stokes terjadi semata-mata karena elektron melompat ke tingkat elektronik yang lebih rendah selain keadaan dasar.</p>
  </details>
  <details>
  <summary><h3>E. Progresi vibronik, rumus Deslandres, dan predissociation</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi konstanta keadaan elektronik tereksitasi dari tabel Deslandres.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca progresi $v'' = 0$ untuk mengekstrak frekuensi vibrasi $\tilde{\nu}_e'$ dan anharmonisitas keadaan atas [S-1].</p>
  <h4>Poin bahasan</h4><p>Persamaan $\tilde{\nu}(v', v'') = \tilde{\nu}_{el} + G'(v') - G''(v'')$; progresi absorpsi ($v''=0$, jarak antar-puncak memberi $\Delta G'_{v'+1/2}$); fenomena predissociation akibat perpotongan kurva ikatan dan kurva tolak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}(v', 0) = \tilde{\nu}_{00} + \tilde{\nu}_e' v' - \tilde{\nu}_e' x_e' v'(v'+1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun selisih berturutan $\tilde{\nu}(v'+1, 0) - \tilde{\nu}(v', 0) = \tilde{\nu}_e' - 2\tilde{\nu}_e' x_e'(v'+1)$; tentukan $\tilde{\nu}_e'$ dan $\tilde{\nu}_e' x_e'$ untuk keadaan elektronik tereksitasi [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika jarak puncak berturutan pada pita absorpsi adalah $1500\text{ cm}^{-1}$ ($0\to 1$), $1460\text{ cm}^{-1}$ ($1\to 2$), $1420\text{ cm}^{-1}$ ($2\to 3$), maka $2\tilde{\nu}_e' x_e' = 40\text{ cm}^{-1}$ sehingga $\tilde{\nu}_e' x_e' = 20\text{ cm}^{-1}$ dan $\tilde{\nu}_e' = 1540\text{ cm}^{-1}$. Latihan: Jelaskan perbedaan pita kontinu disosiasi langsung dengan pita kabur *predissociation*.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan seleksi spin elektronik atau klasifikasi simetri $\Sigma, \Pi, \Delta$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 6B dan 10D. Menutup bagian spektroskopi molekul (Bab 1-10) sebelum beralih ke zat padat (Bab 11-19).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak pita absorpsi vibronik untuk menentukan frekuensi vibrasi keadaan dasar ($v''$), padahal nilainya mengukur keadaan tereksitasi ($v'$).</p>
  </details>
  <details>
  <summary><h3>F. Struktur halus rotasi pada pita elektronik dan cabang Fortrat</h3></summary>
  <p><strong>Catatan:</strong> Penjelasan ringkas diagram Fortrat pada pita vibronik resolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan perubahan panjang ikatan besar pada transisi elektronik dengan pembentukan kepala pita tajam di diagram Fortrat [S-1].</p>
  <h4>Poin bahasan</h4><p>Karena $\Delta R_e$ sering besar pada transisi elektronik, $|\tilde{B}' - \tilde{B}''|$ dapat mencapai $10\text{-}30\%$ dari $\tilde{B}''$; parabola Fortrat $\tilde{\nu}(m)$; degradasi pita ke merah ($\tilde{B}' < \tilde{B}''$) atau ke ungu ($\tilde{B}' > \tilde{B}''$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}(m) = \tilde{\nu}_{v'v''} + (\tilde{B}' + \tilde{B}'')m + (\tilde{B}' - \tilde{B}'')m^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan tanda $(\tilde{B}' - \tilde{B}'')$ dari apakah ikatan melemah (memanjang) atau menguat (memendek) saat tereksitasi; identifikasi arah degradasi pita [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Eksitasi elektron ikatan ke anti-ikatan memperpanjang ikatan sehingga $\tilde{B}' < \tilde{B}''$ dan pita berdegradasi ke merah dengan kepala pita di cabang R pada $m$ rendah. Latihan: Prediksi nilai $m_{\text{head}}$ bila $\tilde{B}'' = 2{,}0\text{ cm}^{-1}$ dan $\tilde{B}' = 1{,}6\text{ cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji pita tunggal tanpa kopling *spin-orbit* kompleks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 8B dan 10E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kepala pita pada transisi elektronik berada di $m > 100$ seperti pita IR; kenyataannya sering muncul di $m < 10$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Model Elektron Bebas dalam Logam dan Ruang Gelombang Reciprocal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka bagian fisika zat padat dengan mengkaji gas Fermi elektron valensi bebas sebagai patokan dasar sebelum memasukkan potensial periodik kristal.</p>
  <details>
  <summary><h3>A. Kotak periodik Born-von Karman dan kuantisasi vektor gelombang</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan syarat batas periodik untuk merepresentasikan kristal makroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan kisi titik vektor gelombang $\mathbf{k}$ dan rapat keadaan di ruang-$k$ menggunakan syarat batas Born-von Karman [S-11].</p>
  <h4>Poin bahasan</h4><p>Hamiltonian elektron bebas $\hat{H} = -\frac{\hbar^2}{2m_e}\nabla^2$; solusi gelombang datar $\psi_{\mathbf{k}}(\mathbf{r}) = V^{-1/2}e^{i\mathbf{k}\cdot\mathbf{r}}$; syarat batas periodik $\psi(x+L, y, z) = \psi(x, y, z)$; volume satu keadaan $\Delta^3 k = (2\pi)^3 / V$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_i = \frac{2\pi}{L} n_i$ ($n_i \in \mathbb{Z}$); $E(\mathbf{k}) = \frac{\hbar^2 k^2}{2m_e}$; rapat keadaan per satuan volume ruang-$k$ (termasuk spin 2) $= \frac{2V}{(2\pi)^3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan syarat batas periodik pada $e^{ik_x L} = 1$ sehingga $k_x = 2\pi n_x / L$; hitung jumlah keadaan di dalam bola berjari-jari $k$ dengan membagi volume $\frac{4}{3}\pi k^3$ oleh $(2\pi)^3/V$ dan mengalikan faktor spin 2 [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kubus $L = 1\text{ cm}$, jarak antar-titik $\Delta k = 628\text{ m}^{-1}$, sangat rapat dibandingkan $k_F \sim 10^{10}\text{ m}^{-1}$. Latihan: Tunjukkan bahwa syarat batas dinding keras menghasilkan volume keadaan sama persis di ruang oktant positif.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan interaksi Coulomb antar-elektron dan potensial ion positif kisi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Mekanika kuantum dasar partikel bebas. Menjadi basis energi Fermi pada Subbab 11B dan perbandingan dengan pita tight-binding (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor degenerasi spin $g_s = 2$ saat menghitung rapat keadaan elektron.</p>
  </details>
  <details>
  <summary><h3>B. Bola Fermi, energi Fermi, dan kecepatan Fermi pada logam</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan skala energi elektronik tipikal pada logam monovalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $k_F$, $E_F$, $v_F$, dan suhu Fermi $T_F$ dari rapat elektron konduksi $n$ [S-11].</p>
  <h4>Poin bahasan</h4><p>Pengisian keadaan dari energi terendah hingga $k_F$ berdasarkan prinsip eksklusi Pauli; hubungan $n = k_F^3 / (3\pi^2)$; energi Fermi $E_F = \frac{\hbar^2}{2m_e}(3\pi^2 n)^{2/3}$; mengapa $T_F \gg 300\text{ K}$ berarti gas elektron terdegenerasi kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_F = (3\pi^2 n)^{1/3}$; $E_F = \frac{\hbar^2 k_F^2}{2m_e}$; $v_F = \frac{\hbar k_F}{m_e}$; $T_F = \frac{E_F}{k_B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rapat elektron $n = Z / V_{\text{atom}}$ dari massa jenis dan massa molar logam; substitusi ke rumus $k_F, E_F, v_F, T_F$ [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga (Cu, $n = 8{,}47\times 10^{28}\text{ m}^{-3}$), diperoleh $k_F = 1{,}36\times 10^{10}\text{ m}^{-1}$, $E_F = 7{,}00\text{ eV}$, $v_F = 1{,}57\times 10^6\text{ m/s}$, dan $T_F = 8{,}12\times 10^4\text{ K}$. Latihan: Hitung $E_F$ dan $v_F$ untuk natrium (Na, $n = 2{,}65\times 10^{28}\text{ m}^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Model elektron bebas Sommerfeld; tidak mampu menjelaskan semikonduktor atau isolator.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan rata-rata elektron konduksi logam pada suhu ruang diberikan oleh kecepatan termal Maxwell-Boltzmann $\sqrt{3k_B T/m_e}$.</p>
  </details>
  <details>
  <summary><h3>C. Rapat keadaan energi (DOS) dalam satu, dua, dan tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana dimensionalitas sistem membentuk kurva $g(E)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan membandingkan ketergantungan energi rapat keadaan $g(E)$ pada sistem 1D, 2D, dan 3D [S-11].</p>
  <h4>Poin bahasan</h4><p>Definisi $g(E) = \frac{1}{V}\frac{dN}{dE}$; hasil 3D ($g_{3D} \propto E^{1/2}$), 2D ($g_{2D} = \text{konstan}$), dan 1D ($g_{1D} \propto E^{-1/2}$); energi rata-rata per elektron $\frac{3}{5}E_F$ pada 3D.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{3D}(E) = \frac{1}{2\pi^2}\left(\frac{2m_e}{\hbar^2}\right)^{3/2} E^{1/2}$; $g_{2D}(E) = \frac{m_e}{\pi\hbar^2}$; $g_{1D}(E) = \frac{1}{\pi}\left(\frac{2m_e}{\hbar^2}\right)^{1/2} E^{-1/2}$ (sudah termasuk spin 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan $g(E)\,dE = \frac{2}{(2\pi)^d} d^d k$ dengan $E = \hbar^2 k^2/(2m_e)$; hitung $g(E_F) = \frac{3n}{2E_F}$ untuk 3D [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk Cu ($n = 8{,}47\times 10^{28}\text{ m}^{-3}$, $E_F = 7{,}00\text{ eV}$), $g(E_F) = 1{,}81\times 10^{28}\text{ m}^{-3}\text{eV}^{-1}$ ($\sim 0{,}21\text{ keadaan/eV/atom}$). Latihan: Tunjukkan bahwa $g_{2D}$ tidak bergantung pada energi $E$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk dispersi parabolik isotropik; singularitas van Hove pada pita periodik dibahas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $g(E) \propto E^{1/2}$ ke sumur kuantum 2D atau kawat kuantum 1D.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas panas elektronik dan konduktivitas listrik Drude-Sommerfeld</h3></summary>
  <p><strong>Catatan:</strong> Keberhasilan dan batas model elektron bebas dalam menjelaskan transport logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kontribusi linear kapasitas panas elektronik $C_{V,e} = \gamma T$ dan konduktivitas $\sigma = ne^2\tau/m_e$ [S-11].</p>
  <h4>Poin bahasan</h4><p>Hanya fraksi $k_B T / E_F$ elektron di sekitar permukaan Fermi yang dapat tereksitasi secara termal; hukum Wiedemann-Franz; keterbatasan utama: tidak menjelaskan tanda positif koefisien Hall beberapa logam.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{V,e} = \frac{\pi^2}{2} n k_B \left(\frac{T}{T_F}\right) = \gamma T$; $\sigma = \frac{n e^2 \tau}{m_e}$; bilangan Lorenz $L = \frac{\kappa}{\sigma T} = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\gamma$ dalam satuan $\text{mJ/(mol}\cdot\text{K}^2)$ untuk logam monovalen; bandingkan dengan kontribusi fonon $\beta T^3$ pada suhu rendah [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T = 300\text{ K}$, $T/T_F \approx 0{,}0037$ untuk Cu, sehingga panas jenis elektronik hanya sekitar $0{,}6\%$ dari prediksi klasik $\frac{3}{2}R$, menyelesaikan paradoks kapasitas panas logam. Latihan: Hitung waktu relaksasi $\tau$ dan lintasan bebas rata-rata $\ell = v_F\tau$ untuk Cu ($\sigma = 5{,}96\times 10^7\text{ S/m}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan transport Boltzmann secara formal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11B dan 11C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh elektron konduksi logam berpartisipasi menyerap kalor sebesar $\frac{3}{2}k_B$ per elektron pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan model elektron bebas: celah pita, isolator, dan koefisien Hall</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kita wajib memasukkan potensial periodik kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga kegagalan utama model elektron bebas yang menuntut teori pita energi [S-6, S-7].</p>
  <h4>Poin bahasan</h4><p>Ketidakmampuan membedakan logam (Cu), semikonduktor (Si), dan isolator (berlian); kegagalan menjelaskan koefisien Hall positif (Al, Be, Zn) yang mengindikasikan pembawa muatan berupa *hole*; rentang konduktivitas listrik $> 20$ orde besaran di zat padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas tipikal: logam $\sim 10^7\text{ S/m}$, semikonduktor $\sim 10^{-4}\text{-}10^2\text{ S/m}$, isolator $\sim 10^{-15}\text{ S/m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $n$ dan $\tau$ yang diperlukan model Drude untuk menjelaskan perbedaan konduktivitas antara Cu dan kuarsa; tunjukkan ketidakwajarannya tanpa konsep celah pita [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Elektron bebas memprediksi $R_H = -1/(ne) < 0$ untuk semua logam, tetapi Al pada medan kuat menunjukkan $R_H > 0$. Latihan: Jelaskan mengapa sifat optik transparan berlian ($E_g \approx 5{,}5\text{ eV}$) tidak dapat dijelaskan oleh gas elektron bebas.</p>
  <h4>Batas Cakupan</h4><p>Bersifat diagnostik dan transisional menuju teori kisi dan teorema Bloch.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11D. Membuka Bab 12-17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap isolator hanya merupakan logam dengan waktu hamburan $\tau$ yang sangat pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kisi Bravais, Sel Wigner-Seitz, dan Zona Brillouin Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan geometri ruang nyata dan ruang resiprokal yang menjadi panggung simetri translasi fungsi gelombang elektron dalam kristal.</p>
  <details>
  <summary><h3>A. Vektor translasi primitif dan kisi Bravais</h3></summary>
  <p><strong>Catatan:</strong> Representasi matematis keteraturan periodik kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan vektor kisi Bravais $\mathbf{R}$ dan membedakan kisi dari basis atom [S-9].</p>
  <h4>Poin bahasan</h4><p>Definisi translasi kisi $\mathbf{R} = n_1\mathbf{a}_1 + n_2\mathbf{a}_2 + n_3\mathbf{a}_3$; pembedaan struktur kristal = kisi Bravais + basis; contoh kubik sederhana (SC), BCC, FCC, dan kisi heksagonal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{R} = \sum_{i=1}^3 n_i \mathbf{a}_i$ ($n_i \in \mathbb{Z}$); periodisitas potensial $V(\mathbf{r} + \mathbf{R}) = V(\mathbf{r})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstruksi vektor primitif untuk kisi 1D, kisi persegi 2D, dan kisi kubik 3D (SC, BCC, FCC); hitung volume sel primitif $\Omega = |\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)|$ [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk FCC dengan konstanta kisi kubik $a$, vektor primitif adalah $\mathbf{a}_1 = \frac{a}{2}(\hat{y}+\hat{z})$, dst., dengan volume sel primitif $\Omega = a^3/4$ (satu atom per sel primitif). Latihan: Hitung volume sel primitif untuk kisi BCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengklasifikasikan 230 grup ruang kristalografi lengkap (fokus pada konsep ruang untuk teori pita).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11E. Dipakai untuk mendefinisikan kisi resiprokal pada Subbab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sel konvensional kubik FCC (4 atom) dengan sel primitif (1 atom).</p>
  </details>
  <details>
  <summary><h3>B. Kisi resiprokal dan vektor $\mathbf{G}$</h3></summary>
  <p><strong>Catatan:</strong> Ruang Fourier alami untuk menguraikan potensial periodik kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun vektor basis resiprokal $\mathbf{b}_i$ dan membuktikan syarat $e^{i\mathbf{G}\cdot\mathbf{R}} = 1$ [S-7, S-9].</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi\delta_{ij}$; konstruksi eksplisit $\mathbf{b}_1 = 2\pi\frac{\mathbf{a}_2\times\mathbf{a}_3}{\Omega}$; dualitas kisi resiprokal (FCC resiprokalnya BCC dan sebaliknya).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{G} = m_1\mathbf{b}_1 + m_2\mathbf{b}_2 + m_3\mathbf{b}_3$; $e^{i\mathbf{G}\cdot\mathbf{R}} = 1$; volume sel primitif resiprokal $= (2\pi)^3 / \Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi perkalian silang untuk menghitung $\mathbf{b}_1, \mathbf{b}_2, \mathbf{b}_3$; verifikasi $\mathbf{a}_i\cdot\mathbf{b}_j = 2\pi\delta_{ij}$ [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rantai 1D dengan jarak atom $a$, vektor resiprokalnya adalah $G_m = 2\pi m / a$. Pada kisi kubik sederhana berkonstanta $a$, kisi resiprokalnya adalah SC berkonstanta $2\pi/a$. Latihan: Tentukan vektor basis resiprokal untuk kisi persegi 2D dengan panjang sisi $a$ dan $b$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik difraksi sinar-X secara eksperimental.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A. Sangat penting untuk ekspansi Fourier potensial periodik pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2\pi$ pada definisi vektor resiprokal fisika zat padat sehingga bercampur dengan konvensi kristalografi.</p>
  </details>
  <details>
  <summary><h3>C. Sel Wigner-Seitz dan konstruksi Zona Brillouin Pertama</h3></summary>
  <p><strong>Catatan:</strong> Domain fundamental unik di ruang nyata dan ruang resiprokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi Zona Brillouin Pertama (1st BZ) sebagai sel Wigner-Seitz dari kisi resiprokal [S-7, S-9].</p>
  <h4>Poin bahasan</h4><p>Definisi bidang pembagi tegak lurus (*perpendicular bisector*) ke tetangga $\mathbf{G}$ terdekat; syarat batas zona $\mathbf{k}\cdot\hat{\mathbf{G}} = G/2$ (ekivalen kondisi Bragg); batas 1D $[-\pi/a, \pi/a]$ dan 2D persegi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi batas BZ: $2\mathbf{k}\cdot\mathbf{G} = G^2$ atau $|\mathbf{k}| = |\mathbf{k} - \mathbf{G}|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik vektor $\mathbf{G}$ pendek dari titik asal $\Gamma$; buat bidang pembagi tegak lurus pada $\mathbf{G}/2$; wilayah tertutup terkecil yang mengelilingi $\Gamma$ adalah Zona Brillouin Pertama [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kisi persegi 2D dengan sisi $a$, 1st BZ berupa persegi dengan $-\pi/a \le k_x, k_y \le \pi/a$, titik simetri tinggi $\Gamma=(0,0)$, $X=(\pi/a, 0)$, dan $M=(\pi/a, \pi/a)$. Latihan: Hitung luas 1st BZ bagi kisi persegi panjang $a \times b$ dan pastikan sama dengan $(2\pi)^2/(ab)$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada 1D, 2D persegi, dan gambaran konseptual 3D; tidak menguraikan seluruh indeks simetri titik 14 kisi Bravais.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B. Menjadi rentang plot energi pita $E(\mathbf{k})$ pada Bab 13-17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rentang Zona Brillouin Pertama 1D adalah $[0, \pi/a]$ alih-alih $[-\pi/a, \pi/a]$ (lebar total $2\pi/a$).</p>
  </details>
  <details>
  <summary><h3>D. Skema zona tereduksi, diperluas, dan periodik</h3></summary>
  <p><strong>Catatan:</strong> Tiga cara ekuivalen memvisualisasikan relasi dispersi $E_n(\mathbf{k})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan vektor gelombang $\mathbf{k}$ sembarang ke Zona Brillouin Pertama dengan menggeser sebesar vektor resiprokal $\mathbf{G}$ [S-7].</p>
  <h4>Poin bahasan</h4><p>Periodisitas $E_n(\mathbf{k} + \mathbf{G}) = E_n(\mathbf{k})$; kegunaan skema zona tereduksi (padat dan standar publikasi), diperluas (memperlihatkan asal parabola bebas), dan periodik (memudahkan visualisasi permukaan Fermi).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{k}' = \mathbf{k} - \mathbf{G} \in \text{1st BZ}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil titik $k$ di luar $[-\pi/a, \pi/a]$; kurangi atau tambah kelipatan bulat $2\pi/a$ hingga jatuh ke dalam $[-\pi/a, \pi/a]$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada rantai 1D, titik $k = 2{,}5\pi/a$ dilipat (*folded*) ke $k' = 2{,}5\pi/a - 2\pi/a = +0{,}5\pi/a$ pada pita yang lebih tinggi. Latihan: Lipat titik $k = -3{,}3\pi/a$ ke dalam Zona Brillouin Pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rekonstruksi permukaan Fermi logam kompleks.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12C. Digunakan langsung saat memplot pita Kronig-Penney (Bab 14) dan elektron hampir bebas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengira dua nilai $k$ yang berbeda sebesar vektor resiprokal $\mathbf{G}$ merepresentasikan dua keadaan kuantum yang berbeda di dalam kristal.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah keadaan per pita dalam satu Zona Brillouin</h3></summary>
  <p><strong>Catatan:</strong> Mengapa setiap pita energi mampu menampung tepat $2N$ elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa jumlah vektor gelombang $\mathbf{k}$ berbeda dalam satu Zona Brillouin sama dengan jumlah sel primitif $N$ [S-7, S-9].</p>
  <h4>Poin bahasan</h4><p>Pembagian volume BZ $(2\pi)^3/\Omega$ oleh volume per keadaan $(2\pi)^3/V$; hasil $N = V/\Omega$; kapasitas elektron per pita $= 2N$ (dengan spin); implikasi langsung bagi kriteria logam vs isolator.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_k = \frac{V_{\text{BZ}}}{\Delta^3 k} = \frac{(2\pi)^3/\Omega}{(2\pi)^3/V} = \frac{V}{\Omega} = N$; kapasitas elektron per pita $= 2N$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio volume BZ terhadap volume satu titik $k$ Born-von Karman; kalikan $2$ untuk spin elektron naik dan turun [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kristal monovalen (1 elektron valensi per sel primitif) memiliki $N$ elektron sehingga hanya mengisi separuh pita pertama (logam); kristal divalen (2 elektron per sel) dapat terisi penuh (isolator jika pita tidak tumpang tindih). Latihan: Hitung kapasitas elektron total dalam satu pita bagi rantai 1D berisi $N = 1000$ atom.</p>
  <h4>Batas Cakupan</h4><p>Asumsi satu atom/molekul per sel primitif untuk contoh sederhana; kasus banyak atom dibahas pada Bab 19.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11A dan 12C. Kunci klasifikasi logam vs isolator di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan kristal berjumlah elektron genap per sel primitif pasti merupakan isolator, mengabaikan kemungkinan tumpang tindih pita (*band overlap*).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Teorema Bloch dan Sifat Periodisitas Fungsi Gelombang Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan teorema Bloch dari simetri translasi Hamiltonian periodik dan mengenalkan konsep momentum kristal $\hbar\mathbf{k}$.</p>
  <details>
  <summary><h3>A. Operator translasi kisi dan komutasi dengan Hamiltonian periodik</h3></summary>
  <p><strong>Catatan:</strong> Bukti singkat dan tegas teorema Bloch berdasarkan simetri diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa fungsi eigen Hamiltonian periodik dapat dipilih sebagai fungsi eigen simultan operator translasi $\hat{T}_{\mathbf{R}}$ [S-7].</p>
  <h4>Poin bahasan</h4><p>Definisi $\hat{T}_{\mathbf{R}} f(\mathbf{r}) = f(\mathbf{r} + \mathbf{R})$; bukti $[\hat{H}, \hat{T}_{\mathbf{R}}] = 0$; sifat komutasi $[\hat{T}_{\mathbf{R}}, \hat{T}_{\mathbf{R}'}] = 0$; nilai eigen $c(\mathbf{R})$ bermodulus satu ($|c(\mathbf{R})| = 1$) akibat normalisasi Born-von Karman.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{T}_{\mathbf{R}} \psi(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{R}} \psi(\mathbf{r})$; syarat sifat grup $c(\mathbf{R}+\mathbf{R}') = c(\mathbf{R})c(\mathbf{R}')$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan $T_{\mathbf{R}}(H\psi) = H(T_{\mathbf{R}}\psi)$ karena $V(\mathbf{r}+\mathbf{R}) = V(\mathbf{r})$; terapkan syarat batas periodik $c(N_i\mathbf{a}_i) = 1$ untuk memperoleh $\mathbf{k}$ real dalam 1st BZ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk 1D dengan $N$ sel, $c(a)^N = 1$ sehingga $c(a) = e^{2\pi i m/N} = e^{ika}$ dengan $k = 2\pi m/(Na)$. Latihan: Mengapa $|c(\mathbf{R})|$ tidak boleh lebih besar atau lebih kecil dari $1$ untuk kristal tak hingga?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kristal ideal tanpa cacat, tanpa batas permukaan terbuka, dan tanpa medan magnet luar kuat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12A dan 12D. Memunculkan bentuk standar fungsi Bloch pada Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa fungsi gelombang elektron itu sendiri periodik ($\psi(\mathbf{r}+\mathbf{R}) = \psi(\mathbf{r})$); yang periodik adalah kerapatan probabilitas $|\psi|^2$.</p>
  </details>
  <details>
  <summary><h3>B. Dua bentuk setara fungsi Bloch dan bagian periodik $u_{n,\mathbf{k}}(\mathbf{r})$</h3></summary>
  <p><strong>Catatan:</strong> Faktorisasi fungsi gelombang kristal menjadi modulasi gelombang datar dan selubung periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan Schrödinger untuk fungsi periodik sel $u_{n,\mathbf{k}}(\mathbf{r})$ [S-6, S-7].</p>
  <h4>Poin bahasan</h4><p>Bentuk pertama $\psi_{n,\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}} u_{n,\mathbf{k}}(\mathbf{r})$ dengan $u_{n,\mathbf{k}}(\mathbf{r}+\mathbf{R}) = u_{n,\mathbf{k}}(\mathbf{r})$; bentuk kedua $\psi_{n,\mathbf{k}}(\mathbf{r}+\mathbf{R}) = e^{i\mathbf{k}\cdot\mathbf{R}}\psi_{n,\mathbf{k}}(\mathbf{r})$; indeks pita $n$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{H}_{\mathbf{k}} u_{n,\mathbf{k}}(\mathbf{r}) = \left[\frac{(\hat{\mathbf{p}} + \hbar\mathbf{k})^2}{2m_e} + V(\mathbf{r})\right] u_{n,\mathbf{k}}(\mathbf{r}) = E_n(\mathbf{k}) u_{n,\mathbf{k}}(\mathbf{r})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\psi_{n,\mathbf{k}} = e^{i\mathbf{k}\cdot\mathbf{r}}u_{n,\mathbf{k}}$ ke persamaan Schrödinger; gunakan identitas $-i\hbar\nabla(e^{i\mathbf{k}\cdot\mathbf{r}}u) = e^{i\mathbf{k}\cdot\mathbf{r}}(-i\hbar\nabla + \hbar\mathbf{k})u$ untuk memperoleh $\hat{H}_{\mathbf{k}}$ [S-6, S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada potensial nol ($V=0$), $u_{n,\mathbf{k}}$ adalah gelombang datar $e^{i\mathbf{G}\cdot\mathbf{r}}$ sehingga $E_n(\mathbf{k}) = \hbar^2|\mathbf{k}+\mathbf{G}|^2/(2m_e)$. Latihan: Buktikan bahwa $|\psi_{n,\mathbf{k}}(\mathbf{r}+\mathbf{R})|^2 = |\psi_{n,\mathbf{k}}(\mathbf{r})|^2$.</p>
  <h4>Batas Cakupan</h4><p>Menganggap interaksi elektron-elektron telah terangkum dalam potensial efektif periodik $V(\mathbf{r})$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A. Menjadi dasar langsung metode Kronig-Penney (Bab 14) dan elektron hampir bebas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa fungsi $u_{n,\mathbf{k}}(\mathbf{r})$ bergantung pada indeks $\mathbf{k}$ sehingga tidak sama untuk semua titik dalam satu pita.</p>
  </details>
  <details>
  <summary><h3>C. Makna momentum kristal $\hbar\mathbf{k}$ dan perbedaannya dari momentum sejati</h3></summary>
  <p><strong>Catatan:</strong> Mengapa elektron Bloch bukan fungsi eigen operator momentum $\hat{\mathbf{p}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara formal bahwa $\hbar\mathbf{k}$ bukan nilai eigen momentum mekanik elektron, melainkan momentum kristal [S-6].</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\hat{\mathbf{p}}\psi_{n,\mathbf{k}} = \hbar\mathbf{k}\psi_{n,\mathbf{k}} + e^{i\mathbf{k}\cdot\mathbf{r}}(-i\hbar\nabla u_{n,\mathbf{k}})$; hukum kekekalan momentum kristal modulo $\hbar\mathbf{G}$ dalam hamburan; peran momentum recoil yang diserap kisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle \hat{\mathbf{p}} \rangle_{n,\mathbf{k}} = \frac{m_e}{\hbar}\nabla_{\mathbf{k}} E_n(\mathbf{k})$; kekekalan $\mathbf{k}' = \mathbf{k} + \mathbf{q} + \mathbf{G}$ (proses *Umklapp*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan operator $\hat{\mathbf{p}} = -i\hbar\nabla$ ke fungsi Bloch; tunjukkan suku kedua hilang hanya apabila $u_{n,\mathbf{k}}$ konstan (elektron bebas sejati) [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas Zona Brillouin ($k = \pi/a$), elektron membentuk gelombang berdiri sehingga kecepatan grup $v_g = \frac{1}{\hbar}\frac{dE}{dk} = 0$ dan $\langle p \rangle = 0$ meskipun $\hbar k = \pi\hbar/a \neq 0$. Latihan: Jelaskan kemana selisih momentum $\hbar\mathbf{G}$ berpindah pada proses hamburan *Umklapp*.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan konsep dasar momentum kristal; aplikasi ke hamburan fonon-elektron rinci tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13B. Menjembatani dinamika semiklasik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elektron di dalam kristal bergerak dengan momentum rata-rata sebesar $\hbar\mathbf{k}$.</p>
  </details>
  <details>
  <summary><h3>D. Simetri pembalikan waktu dan indeks pita energi $E_n(\mathbf{k})$</h3></summary>
  <p><strong>Catatan:</strong> Alasan mengapa kurva pita energi selalu simetris terhadap $k = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat $E_n(-\mathbf{k}) = E_n(\mathbf{k})$ dari simetri pembalikan waktu (tanpa medan magnet) [S-7].</p>
  <h4>Poin bahasan</h4><p>Konjugasi kompleks persamaan Schrödinger $\hat{H}\psi^* = E\psi^*$ (untuk Hamiltonian real); transformasi $\psi^*_{n,\mathbf{k}}(\mathbf{r}+\mathbf{R}) = e^{-i\mathbf{k}\cdot\mathbf{R}}\psi^*_{n,\mathbf{k}}(\mathbf{r})$; konsekuensi bahwa kurva pita memiliki titik stasioner ($dE/dk=0$) di $k=0$ dan $k=\pm\pi/a$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_n(-\mathbf{k}) = E_n(\mathbf{k})$; $E_n(\mathbf{k}+\mathbf{G}) = E_n(\mathbf{k})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil konjugat kompleks dari syarat Bloch dan tunjukkan $\psi^*_{n,\mathbf{k}}$ memenuhi persamaan dengan vektor gelombang $-\mathbf{k}$ dan energi sama $E_n(\mathbf{k})$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada 1D, jika $E_n(k)$ kontinu dan terdiferensialkan, sifat genap $E_n(-k) = E_n(k)$ dan periodisitas $E_n(k+2\pi/a) = E_n(k)$ memaksa $dE_n/dk = 0$ di $k=0$ dan $k=\pi/a$. Latihan: Buktikan bahwa $dE_n/dk$ bernilai nol pada batas Zona Brillouin $k = \pi/a$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kopling *spin-orbit* kuat dalam kristal tanpa simetri inversi (efek Rashba/Dresselhaus).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $E_n(-\mathbf{k}) = E_n(\mathbf{k})$ tetap berlaku meskipun ada medan magnet eksternal kuat $\mathbf{B} \neq 0$ (medan magnet merusak simetri pembalikan waktu).</p>
  </details>
  <details>
  <summary><h3>E. Hubungan teorema Bloch dengan teorema Floquet dalam matematika</h3></summary>
  <p><strong>Catatan:</strong> Perspektif analitik persamaan diferensial biasa dengan koefisien periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali teorema Bloch 1D sebagai kasus khusus teorema Floquet untuk persamaan Hill [S-7].</p>
  <h4>Poin bahasan</h4><p>Persamaan Schrödinger 1D $-\frac{\hbar^2}{2m}\psi'' + V(x)\psi = E\psi$ dengan $V(x+a)=V(x)$; matriks transfer sel satuan; kriteria daerah pita yang diizinkan ($|\text{Tr}(M)| \le 2$) dan celah pita terlarang ($|\text{Tr}(M)| > 2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Tr}(M) = 2\cos(ka)$; pita terlarang terjadi bila $|\frac{1}{2}\text{Tr}(M)| > 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan solusi dalam satu sel sebagai matriks transfer $2\times 2$ dengan determinan $1$; tentukan nilai eigen $\lambda_\pm = e^{\pm ika}$ dari persamaan karakteristik $\lambda^2 - \text{Tr}(M)\lambda + 1 = 0$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\frac{1}{2}\text{Tr}(M) = 1{,}2 > 1$, maka $k$ harus bernilai kompleks sehingga solusi tumbuh atau meluruh secara eksponensial dan tidak memenuhi batas Born-von Karman (celah energi). Latihan: Tunjukkan bahwa determinan matriks transfer harus sama dengan $1$ dari kekekalan Wronskian.</p>
  <h4>Batas Cakupan</h4><p>Kerangka matematis ringkas; diselesaikan secara eksplisit untuk sumur persegi di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13A dan 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi gelombang di dalam celah pita tidak memiliki solusi matematika sama sekali; solusi ada tetapi tidak terbatas pada ruang kristal tak hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Model Kronig-Penney untuk Potensial Periodik Satu Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan secara analitik sebuah potensial periodik sumur-penghalang persegi guna memperlihatkan secara gamblang kemunculan pita energi dan celah pita terlarang.</p>
  <details>
  <summary><h3>A. Formulasi potensial periodik persegi dan syarat kontinuinitas sel</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan masalah nilai batas pada satu sel primitif berperiode $a = w + b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan fungsi gelombang umum di daerah sumur dan penghalang serta menerapkan syarat Bloch pada batas sel [S-6, S-10].</p>
  <h4>Poin bahasan</h4><p>Definisi potensial $V(x) = 0$ untuk $0 < x < w$ dan $V(x) = V_0$ untuk $-b < x < 0$; bilangan gelombang $q = \sqrt{2m_e E}/\hbar$ dan $\kappa = \sqrt{2m_e(V_0 - E)}/\hbar$ (untuk $E < V_0$); syarat kontinuitas $\psi$ dan $\psi'$ di $x=0$ dan $x=w$ dengan faktor fase $e^{ika}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a = w + b$; $q = \sqrt{\frac{2m_e E}{\hbar^2}}$; $\kappa = \sqrt{\frac{2m_e(V_0 - E)}{\hbar^2}}$; $\psi(w) = e^{ika}\psi(-b)$; $\psi'(w) = e^{ika}\psi'(-b)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis solusi umum $\psi_I(x) = A e^{iqx} + B e^{-iqx}$ di dalam sumur dan $\psi_{II}(x) = C e^{\kappa x} + D e^{-\kappa x}$ di penghalang; bentuk sistem linear homogen $4\times 4$ dari syarat batas dan atur determinannya nol [S-6, S-10].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal tipikal dengan $a = 0{,}5\text{ nm}$, batas zona berada di $k = \pi/a = 6{,}28\times 10^9\text{ m}^{-1}$. Latihan: Bagaimana bentuk solusi $\psi_{II}(x)$ apabila energi elektron $E > V_0$?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada energi di bawah puncak penghalang ($E < V_0$); kasus $E > V_0$ diperoleh dengan substitusi $\kappa \to iq_2$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13B dan 13E. Menurunkan persamaan dispersi implisit pada Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan syarat $\psi(w) = \psi(-b)$ tanpa faktor fase Bloch $e^{ika}$, sehingga hanya menemukan solusi di $k = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan dispersi implisit Kronig-Penney</h3></summary>
  <p><strong>Catatan:</strong> Hubungan eksak antara energi $E$ dan vektor gelombang kristal $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menginterpretasikan secara grafis persamaan implisit Kronig-Penney untuk $E < V_0$ [S-6, S-10].</p>
  <h4>Poin bahasan</h4><p>Persamaan implisit $\cos(ka) = \cos(qw)\cosh(\kappa b) + \frac{\kappa^2 - q^2}{2q\kappa}\sin(qw)\sinh(\kappa b)$; syarat adanya solusi real $|\text{RHS}(E)| \le 1$; batas pita pada $\text{RHS}(E) = \pm 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f(E) \equiv \cos(qw)\cosh(\kappa b) + \frac{\kappa^2 - q^2}{2q\kappa}\sin(qw)\sinh(\kappa b) = \cos(ka)$ [S-10].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $f(E)$ secara numerik sebagai fungsi $E$ dari $0$ ke $V_0$; tandai interval energi tempat $-1 \le f(E) \le +1$ sebagai pita yang diizinkan dan $|f(E)| > 1$ sebagai celah terlarang [S-6, S-10].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika $f(E) = +1$, diperoleh tepi pita di $k = 0$; ketika $f(E) = -1$, diperoleh tepi pita di $k = \pm\pi/a$. Latihan: Tunjukkan bahwa untuk $V_0 \to 0$ ($\kappa \to iq$), persamaan mereduksi ke $\cos(ka) = \cos(qa)$, yaitu dispersi elektron bebas $E = \hbar^2 k^2 / (2m_e)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi kode pemrograman komputasi lengkap (hanya algoritma numerik/grafis).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14A. Diselesaikan analitik lebih lanjut dalam limit penghalang delta pada Subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh nilai $E$ di bawah $V_0$ diperbolehkan selama ada energi ikat di sumur tunggal.</p>
  </details>
  <details>
  <summary><h3>C. Limit penghalang delta-Dirac dan parameter kekuatan penghalang $P$</h3></summary>
  <p><strong>Catatan:</strong> Penyederhanaan klasik Kronig-Penney menjadi satu persamaan transendental elegan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan $P\frac{\sin(qa)}{qa} + \cos(qa) = \cos(ka)$ dan memetakan pengaruh $P$ pada lebar pita dan celah [S-7].</p>
  <h4>Poin bahasan</h4><p>Limit $V_0 \to \infty$, $b \to 0$ dengan luas penghalang $V_0 b = \text{konstan}$; definisi parameter tak berdimensi $P = \frac{m_e V_0 b a}{\hbar^2}$; dua limit ekstrem: $P \to 0$ (elektron bebas) dan $P \to \infty$ (sumur tak hingga terisolasi).</p>
  <h4>Definisi &amp; notasi</h4><p>$P\frac{\sin(qa)}{qa} + \cos(qa) = \cos(ka)$ dengan $P = \frac{m_e V_0 b a}{\hbar^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\cosh(\kappa b) \approx 1$, $\sinh(\kappa b) \approx \kappa b$, dan $\kappa^2 b \approx 2m_e V_0 b/\hbar^2$ pada persamaan 14B untuk memperoleh bentuk limit delta; analisis perpotongan kurva LHS dengan pita horizontal $[-1, +1]$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $P \to \infty$, syarat $|\text{LHS}| \le 1$ memaksa $\sin(qa) = 0$, sehingga $qa = n\pi$ dan energi menjadi tingkat diskrit sumur tak hingga $E_n = \frac{n^2\pi^2\hbar^2}{2m_e a^2}$. Latihan: Untuk $P = 3\pi/2$, tentukan energi batas bawah dan atas pita pertama secara grafis/numerik.</p>
  <h4>Batas Cakupan</h4><p>Potensial delta adalah idealisasi matematis; tidak menggambarkan inti atom 3D yang bersifat Coulomb.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lebar penghalang $b$ bernilai nol berarti potensial hilang; di sini $V_0 \to \infty$ secara simultan agar $V_0 b$ konstan.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi lebar pita dan celah energi dari elektron bebas ke atom terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Jembatan konseptual antara model pita delokalisasi dan orbital atom terlokalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak bagaimana tingkat energi diskrit melebar menjadi pita saat penghalang diperkecil atau jarak antar-sumur dipersempit [S-7, S-10].</p>
  <h4>Poin bahasan</h4><p>Pelebaran pita melalui penerowongan kuantum antar-sumur; tren lebar pita yang membesar saat energi $E$ meningkat (mendekati puncak penghalang); penyempitan celah energi pada energi tinggi; kaitan jumlah keadaan dalam pita dengan $N$ sumur.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sumur terisolasi ($P \gg 1$): lebar pita $W_n \propto e^{-\kappa b}$; batas energi tinggi ($qa \gg P$): lebar celah $\Delta E_n \to \frac{2\hbar^2 P}{m_e a^2}$ (konstan pada delta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan lebar pita pertama ($n=1$) dan pita kedua ($n=2$) untuk suatu nilai $P$ tetap; amati bahwa pita lebih tinggi selalu lebih lebar karena penetrasi penghalang lebih kuat [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam limit $P = 10$, pita pertama sangat sempit di dekat $E_1$, sedangkan pita ketiga sudah menempati sebagian besar rentang antara $qa = 2\pi$ dan $3\pi$. Latihan: Jelaskan mengapa elektron kulit dalam (energi sangat rendah) hampir tidak membentuk pita konduksi.</p>
  <h4>Batas Cakupan</h4><p>Hanya menjelaskan pita 1D; hibridisasi antar-orbital $s$-$p$ tidak tercakup di Kronig-Penney.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14C. Menghubungkan langsung ke pemetaan tight-binding Kronig-Penney pada Subbab 14E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa semua pita energi pada satu kristal selalu memiliki lebar energi yang sama besar.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan limit sumur dalam Kronig-Penney dengan model tight-binding</h3></summary>
  <p><strong>Catatan:</strong> Penurunan analitik parameter *hopping* $t$ langsung dari parameter penghalang $V_0, b, w$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami bagaimana pemetaan aproksimasi sumur dalam Kronig-Penney menghasilkan dispersi kosinus khas *tight-binding* [S-10].</p>
  <h4>Poin bahasan</h4><p>Ekspansi orde pertama penerowongan $e^{-\kappa b}$ pada persamaan implisit Kronig-Penney untuk $V_0 \gg E$; munculnya bentuk dispersi $E(k) = E_b - 2t_1\cos(ka)$; penafsiran $t_1$ sebagai amplitudo penerowongan antar-sumur tetangga terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(k) = E_b - 2t_1\cos(ka) - 2t_2\cos(2ka) - \dots$ dengan $t_1 \propto e^{-\kappa b}$ dan $t_2 \propto e^{-2\kappa b}$ [S-10].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pita terendah hasil solusi eksak Kronig-Penney dengan kurva $E_b - 2t_1\cos(ka)$ saat rasio lebar penghalang $b/w$ membesar [S-10].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika penghalang sangat tebal ($\kappa b \gg 1$), $t_2 / t_1 \sim e^{-\kappa b} \ll 1$, sehingga aproksimasi tetangga terdekat *tight-binding* akurat hingga persen kecil. Latihan: Mengapa aproksimasi *tight-binding* orde pertama memburuk saat $V_0$ diperkecil?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan formulasi 1D Marsiglio [S-10] untuk satu pita terendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 14D. Memotivasi formulasi umum *tight-binding* pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap parameter *hopping* $t_1$ hanya dapat diperoleh melalui pencocokan data (*fitting*) tanpa dasar penerowongan kuantum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aproksimasi Elektron Hampir Bebas dan Pembukaan Celah Pita</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan teori gangguan stasioner pada gelombang datar bebas untuk menjelaskan secara fisis pembukaan celah pita di batas Zona Brillouin.</p>
  <details>
  <summary><h3>A. Ekspansi Fourier potensial periodik dan persamaan pusat</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan Schrödinger diferensial menjadi masalah matriks aljabrik di ruang resiprokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan pusat (*central equation*) dalam basis gelombang datar [S-7, S-9].</p>
  <h4>Poin bahasan</h4><p>Ekspansi $V(\mathbf{r}) = \sum_{\mathbf{G}} V_{\mathbf{G}} e^{i\mathbf{G}\cdot\mathbf{r}}$; realitas potensial $V_{-\mathbf{G}} = V_{\mathbf{G}}^*$; ekspansi Bloch $\psi_{\mathbf{k}}(\mathbf{r}) = \sum_{\mathbf{G}} C(\mathbf{k}-\mathbf{G}) e^{i(\mathbf{k}-\mathbf{G})\cdot\mathbf{r}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\left[\frac{\hbar^2}{2m_e}|\mathbf{k} - \mathbf{G}|^2 - E\right] C(\mathbf{k}-\mathbf{G}) + \sum_{\mathbf{G}'} V_{\mathbf{G}'-\mathbf{G}} C(\mathbf{k}-\mathbf{G}') = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi deret Fourier potensial dan fungsi Bloch ke persamaan Schrödinger; cocokkan koefisien dari setiap gelombang datar $e^{i(\mathbf{k}-\mathbf{G})\cdot\mathbf{r}}$; geser titik nol energi sehingga $V_0 = 0$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk potensial kosinus sederhana $V(x) = 2V_1\cos(2\pi x/a)$ (potensial Mathieu), hanya komponen $V_{\pm G_1} = V_1$ yang tidak nol. Latihan: Tunjukkan bahwa $V(\mathbf{r})$ bersifat simetris inversi ($V(-\mathbf{r}) = V(\mathbf{r})$) berimplikasi $V_{\mathbf{G}}$ bernilai real.</p>
  <h4>Batas Cakupan</h4><p>Pengantar formalisme persamaan gelombang datar; tidak mencakup metode *pseudopotential* numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12B dan 13B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung koefisien Fourier $V_G$ menggunakan panjang kristal $L$ alih-alih volume sel primitif $\Omega$.</p>
  </details>
  <details>
  <summary><h3>B. Teori gangguan tak terdegenerasi jauh dari batas zona</h3></summary>
  <p><strong>Catatan:</strong> Mengapa potensial lemah hampir tidak mengubah energi elektron di bagian dalam BZ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan koreksi energi orde dua bagi elektron hampir bebas yang jauh dari batas Zona Brillouin [S-7].</p>
  <h4>Poin bahasan</h4><p>Koreksi orde pertama hilang (karena $V_0 = 0$); koreksi orde kedua $E^{(2)}(k) = \sum_{G\neq 0} \frac{|V_G|^2}{\epsilon_k^0 - \epsilon_{k-G}^0}$; kondisi validitas $|V_G| \ll |\epsilon_k^0 - \epsilon_{k-G}^0|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(k) \approx \frac{\hbar^2 k^2}{2m_e} + \sum_{G\neq 0} \frac{|V_G|^2}{\epsilon_k^0 - \epsilon_{k-G}^0}$ dengan $\epsilon_k^0 = \frac{\hbar^2 k^2}{2m_e}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah ada vektor $G$ sehingga $\epsilon_k^0 \approx \epsilon_{k-G}^0$; bila tidak ada, terapkan deret gangguan non-degenerat standar [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jauh di pusat zona ($k \approx 0$), penyebut $\epsilon_0^0 - \epsilon_G^0 = -\frac{\hbar^2 G^2}{2m_e}$ besar sehingga pita pertama sedikit tertekan ke bawah sebesar $-2|V_{G_1}|^2 / \epsilon_{G_1}^0$. Latihan: Jelaskan mengapa deret gangguan non-degenerat meledak tepat di $k = \pm G/2$.</p>
  <h4>Batas Cakupan</h4><p>Gagal di sekitar batas Zona Brillouin di mana degenerasi dua gelombang datar terjadi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15A. Memicu penggunaan teori gangguan terdegenerasi pada Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengira koreksi energi orde pertama bernilai tidak nol ketika rata-rata spasial potensial belum disetel ke nol.</p>
  </details>
  <details>
  <summary><h3>C. Teori gangguan terdegenerasi dan besarnya celah pita $E_g = 2|V_G|$</h3></summary>
  <p><strong>Catatan:</strong> Pemecahan degenerasi tepat pada batas Zona Brillouin $k = \pm G/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagonalisasi matriks $2\times 2$ untuk menurunkan celah energi sebesar $2|V_G|$ di batas zona [S-7].</p>
  <h4>Poin bahasan</h4><p>Pasangan gelombang datar terdegenerasi $k$ dan $k-G$ di dekat $k = G/2$; determinan sekuler $2\times 2$; nilai eigen $E_\pm = \frac{1}{2}(\epsilon_k^0 + \epsilon_{k-G}^0) \pm \sqrt{\frac{1}{4}(\epsilon_k^0 - \epsilon_{k-G}^0)^2 + |V_G|^2}$; hasil tepat di batas zona $E_\pm = \epsilon_{G/2}^0 \pm |V_G|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_g = E_+(G/2) - E_-(G/2) = 2|V_G|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis matriks $2\times 2$: $\begin{pmatrix} \epsilon_k^0 & V_G \\ V_G^* & \epsilon_{k-G}^0 \end{pmatrix}$; hitung akar karakteristik pada $k = G/2$ untuk memperoleh $E_\pm$ dan lebar celah $2|V_G|$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk potensial $V(x) = 2V_1\cos(2\pi x/a)$ dengan $V_1 = 0{,}5\text{ eV}$, celah pita pertama yang terbuka di $k = \pm\pi/a$ adalah $E_g = 2|V_1| = 1{,}0\text{ eV}$. Latihan: Hitung energi $E_+$ dan $E_-$ tepat di $k = \pi/a$ jika $\epsilon_{\pi/a}^0 = 3{,}0\text{ eV}$ dan $V_1 = -0{,}4\text{ eV}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada orde pertama gangguan; pada potensial Mathieu murni ($V_{n>1}=0$), celah orde tinggi terbuka sebagai $\propto V_1^n$ [S-7].</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menulis besar celah pita sebagai $|V_G|$ alih-alih $2|V_G|$.</p>
  </details>
  <details>
  <summary><h3>D. Gelombang berdiri Bragg dan asal fisis pembelahan energi $E_+$ vs $E_-$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa satu kombinasi gelombang berdiri memiliki energi lebih rendah daripada yang lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan energi $2|V_G|$ secara intuitif dari kerapatan probabilitas elektron relatif terhadap posisi inti ion [S-7].</p>
  <h4>Poin bahasan</h4><p>Dua kombinasi di batas zona $k = \pi/a$: $\psi_+(x) \propto \cos(\pi x/a)$ (puncak kerapatan di inti $x = na$) dan $\psi_-(x) \propto \sin(\pi x/a)$ (puncak kerapatan di celah antar-inti $x = (n+1/2)a$); refleksi Bragg pada batas zona.</p>
  <h4>Definisi &amp; notasi</h4><p>$|\psi_+(x)|^2 \propto \cos^2(\pi x/a)$; $|\psi_-(x)|^2 \propto \sin^2(\pi x/a)$; selisih energi potensial harapan $= 2|V_G|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai ekspektasi $\int_0^a |\psi_\pm(x)|^2 V(x)\,dx$ untuk potensial menarik $V(x) = -2|V_1|\cos(2\pi x/a)$ untuk melihat mengapa $\psi_+$ berada di bawah celah [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk potensial ion menarik ($V_1 < 0$), elektron $\psi_+$ menghabiskan lebih banyak waktu dekat ion bermuatan positif sehingga energinya turun sebesar $-|V_1|$, sementara $\psi_-$ terdorong ke tengah antar-ion sehingga energinya naik sebesar $+|V_1|$. Latihan: Bagaimana tanda energi $\psi_+$ dan $\psi_-$ berubah jika potensial bersifat tolak ($V_1 > 0$)?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan kualitatif-analitik 1D; di 3D orientasi bidang Bragg mengikuti arah vektor $\mathbf{G}$.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mengira elektron tetap berupa gelombang berjalan murni di $k = \pm\pi/a$ dan celah pita muncul dari mekanisme lain.</p>
  </details>
  <details>
  <summary><h3>E. Kurva energi di dekat batas zona dan perbandingan dengan *tight-binding*</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkungan parabolik lokal (massa efektif) di tepi pita dan celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa kurva $E_\pm(k)$ menjadi mendatar dan parabolik di sekitar $k = G/2$ [S-7].</p>
  <h4>Poin bahasan</h4><p>Ekspansi $\delta k = k - G/2$ pada rumus nilai eigen $2\times 2$; munculnya kelengkungan berlawanan tanda pada pita atas (positif) dan pita bawah (negatif); perbandingan ranah validitas NFE (logam sederhana sp) vs TB (isolator, pita d sempit).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_\pm(\delta k) \approx \epsilon_{G/2}^0 \pm |V_G| \pm \frac{\hbar^2 (\delta k)^2}{2m_e}\left(\frac{2\epsilon_{G/2}^0}{|V_G|}\right)$ (untuk $\delta k$ kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi akar kuadrat dalam Subbab 15C untuk $(\epsilon_k^0 - \epsilon_{k-G}^0) = \frac{\hbar^2 G}{m_e}\delta k \ll 2|V_G|$; verifikasi $dE_\pm/d(\delta k) = 0$ di $\delta k = 0$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $|V_G| = 0{,}2\epsilon_{G/2}^0$, maka besar massa efektif di tepi celah menjadi $m^* \approx \pm 0{,}1 m_e$, jauh lebih ringan daripada massa elektron bebas. Latihan: Mengapa celah pita sangat kecil memperkecil massa efektif di tepi pita semikonduktor?</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai model dua-pita (*two-band model*) untuk mendekati tepi celah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15C. Langsung mengantar ke definisi massa efektif umum pada Bab 18 dan pendekatan komplementer *tight-binding* di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan massa efektif di tepi pita dengan massa elektron bebas $m_e$ pada logam alkali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Model Ikatan Kuat (Tight-Binding) Satu Dimensi dan LCAO Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun struktur pita dari arah sebaliknya dibandingkan elektron hampir bebas, yaitu mulai dari orbital atom terlokalisasi yang bertumpang-tindih membentuk pita energi.</p>
  <details>
  <summary><h3>A. Konsep LCAO kristal dan konstruksi jumlah Bloch dari orbital atom</h3></summary>
  <p><strong>Catatan:</strong> Membentuk fungsi gelombang yang memenuhi teorema Bloch dari basis atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun fungsi Bloch *tight-binding* dari orbital atom tunggal $\phi(\mathbf{r}-\mathbf{R})$ dan membuktikan sifat translasinya [S-8, S-9, S-12].</p>
  <h4>Poin bahasan</h4><p>Dekomposisi Hamiltonian kristal $\hat{H} = \hat{H}_{\text{at}} + \Delta U(\mathbf{r})$; jumlah Bloch $\psi_{\mathbf{k}}(\mathbf{r}) = \frac{1}{\sqrt{N}}\sum_{\mathbf{R}} e^{i\mathbf{k}\cdot\mathbf{R}}\phi(\mathbf{r}-\mathbf{R})$; kontras fisik terhadap model elektron bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi_{\mathbf{k}}(\mathbf{r}) = \frac{1}{\sqrt{N}} \sum_{\mathbf{R}} e^{i\mathbf{k}\cdot\mathbf{R}} \phi(\mathbf{r} - \mathbf{R})$ (dengan asumsi normalisasi awal $\langle\phi_i|\phi_j\rangle \approx \delta_{ij}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji operasi translasi $\hat{T}_{\mathbf{R}'}\psi_{\mathbf{k}}(\mathbf{r})$; geser indeks penjumlahan $\mathbf{R}'' = \mathbf{R} - \mathbf{R}'$ untuk membuktikan $\psi_{\mathbf{k}}(\mathbf{r}+\mathbf{R}') = e^{i\mathbf{k}\cdot\mathbf{R}'}\psi_{\mathbf{k}}(\mathbf{r})$ [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $k=0$, seluruh orbital atom berada dalam fase sama ($e^0 = +1$, karakter ikatan/*bonding*); pada $k=\pi/a$, fase bergantian $+1, -1, +1, \dots$ (karakter anti-ikatan/*antibonding*) [S-12]. Latihan: Verifikasi normalisasi $\langle\psi_{\mathbf{k}}|\psi_{\mathbf{k}}\rangle = 1$ apabila integral tumpang-tindih diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan satu orbital atom per situs (*single-band tight-binding*); basis multi-orbital disinggung singkat di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13B dan 14E. Menjadi titik awal perhitungan elemen matriks pada Subbab 16B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap istilah *tight-binding* berarti kopling antar-atom sangat kuat; istilah itu justru merujuk pada elektron yang terikat erat pada atom asalnya.</p>
  </details>
  <details>
  <summary><h3>B. Integral energi di situs, tumpang-tindih, dan transfer (hopping)</h3></summary>
  <p><strong>Catatan:</strong> Makna fisik dan tanda aljabrik parameter $\epsilon_0, \chi, \gamma$ (atau $t$), dan $S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan definisi matematis ketiga integral dasar *tight-binding* dan menjelaskan mengapa integral transfer bernilai negatif untuk orbital-$s$ [S-8, S-9, S-12].</p>
  <h4>Poin bahasan</h4><p>Energi situs atomik $\epsilon_0$; pergeseran medan kristal $\chi = \int \Delta U |\phi(\mathbf{r})|^2 d^3r$; integral transfer/hopping $\gamma(\mathbf{R}) = \int \phi^*(\mathbf{r})\Delta U(\mathbf{r})\phi(\mathbf{r}-\mathbf{R}) d^3r$; integral tumpang-tindih $S(\mathbf{R}) = \int \phi^*(\mathbf{r})\phi(\mathbf{r}-\mathbf{R}) d^3r$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\mathbf{k}) = \frac{\langle \psi_{\mathbf{k}} | \hat{H} | \psi_{\mathbf{k}} \rangle}{\langle \psi_{\mathbf{k}} | \psi_{\mathbf{k}} \rangle} = \epsilon_0 + \frac{\chi + \sum_{\mathbf{R}\neq 0} \gamma(\mathbf{R}) e^{i\mathbf{k}\cdot\mathbf{R}}}{1 + \sum_{\mathbf{R}\neq 0} S(\mathbf{R}) e^{i\mathbf{k}\cdot\mathbf{R}}}$ [S-9, S-12].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\hat{H} = \hat{H}_{\text{at}} + \Delta U$ ke pembilang ekspektasi energi; manfaatkan $\hat{H}_{\text{at}}\phi(\mathbf{r}-\mathbf{R}) = \epsilon_0\phi(\mathbf{r}-\mathbf{R})$ untuk memisahkan $\epsilon_0$ dari suku gangguan [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dua orbital-$s$ bertetangga, kedua fungsi gelombang bertanda positif di daerah antara dua inti sedangkan $\Delta U < 0$ (tarikan inti tetangga), sehingga $\gamma < 0$ (atau ditulis $-t$ dengan $t > 0$) [S-9]. Latihan: Bagaimana tanda $\gamma$ untuk dua orbital-$p_x$ yang disusun sepanjang sumbu-$x$ (*head-on* $\sigma$)?</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji interaksi dua-pusat sederhana; integral tiga-pusat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16A. Dipakai untuk menurunkan relasi dispersi 1D pada Subbab 16C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bahwa orbital-$p$ yang saling berhadapan ($\sigma$) menghasilkan tanda kebalikan dari orbital-$s$, sehingga membalik lokasi minimum pita.</p>
  </details>
  <details>
  <summary><h3>C. Relasi dispersi rantai linear 1D dan lebar pita $4t$</h3></summary>
  <p><strong>Catatan:</strong> Penurunan bentuk ikonik $E(k) = E_0 - 2t\cos(ka)$ beserta sifat-sifatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi dispersi 1D tetangga terdekat dengan maupun tanpa menyertakan integral tumpang-tindih $S$ [S-8, S-12].</p>
  <h4>Poin bahasan</h4><p>Aproksimasi tetangga terdekat ($\mathbf{R} = \pm a$); rumus ortogonal $E(k) = E_0 - 2t\cos(ka)$ (dengan $E_0 = \epsilon_0 + \chi$ dan $t = -\gamma > 0$); rumus non-ortogonal $E(k) = \frac{E_0 - 2\Delta\cos(ka)}{1 + 2S\cos(ka)}$; lebar pita $W = 4t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(k) = E_0 - 2t\cos(ka)$ untuk $-\frac{\pi}{a} \le k \le \frac{\pi}{a}$; lebar pita $W = E(\pi/a) - E(0) = 4t$ [S-8, S-12].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\sum_{\mathbf{R}=\pm a} e^{ikR} = e^{ika} + e^{-ika} = 2\cos(ka)$; tentukan energi di $k=0$ ($E_0 - 2t$), $k=\pi/(2a)$ ($E_0$), dan $k=\pi/a$ ($E_0 + 2t$) [S-8, S-12].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rantai atom dengan $E_0 = -5{,}0\text{ eV}$ dan $t = 1{,}0\text{ eV}$, pita energi terbentang dari $-7{,}0\text{ eV}$ (di $k=0$) hingga $-3{,}0\text{ eV}$ (di $k=\pm\pi/a$), dengan lebar pita $W = 4{,}0\text{ eV}$. Latihan: Jika $S = 0{,}15$ ikut dimasukkan (rumus non-ortogonal), apakah pita menjadi simetris terhadap $E_0$?</p>
  <h4>Batas Cakupan</h4><p>Hanya melibatkan interaksi tetangga terdekat ($|R|=a$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16B. Langsung dibandingkan dengan pita orbital-$p$ dan dihubungkan ke 2D/3D (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menulis lebar pita 1D sebagai $2t$ alih-alih $4t$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan pita-$s$ dan pita-$p$, kecepatan grup, dan massa efektif 1D</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana bentuk kosinus memengaruhi dinamika elektron di dasar dan puncak pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kecepatan grup $v_g(k)$ dan massa efektif $m^*(k)$ langsung dari relasi dispersi *tight-binding* 1D [S-8].</p>
  <h4>Poin bahasan</h4><p>Kecepatan grup $v_g = \frac{1}{\hbar}\frac{dE}{dk} = \frac{2ta}{\hbar}\sin(ka)$; kelengkungan pita $\frac{d^2 E}{dk^2} = 2ta^2\cos(ka)$; massa efektif $m^*(0) = +\frac{\hbar^2}{2ta^2}$ (di dasar) dan $m^*(\pi/a) = -\frac{\hbar^2}{2ta^2}$ (di puncak); sifat pita-$p$ yang membalik lokasi minimum dan maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_g(k) = \frac{2ta}{\hbar}\sin(ka)$; $m^*(k) = \frac{\hbar^2}{2ta^2\cos(ka)}$ [S-8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekspansi $\cos(ka) \approx 1 - \frac{1}{2}(ka)^2$ di sekitar $k=0$ untuk memperoleh $E(k) \approx (E_0 - 2t) + ta^2 k^2$; samakan dengan $\frac{\hbar^2 k^2}{2m^*}$ [S-8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $a = 0{,}4\text{ nm}$ dan $t = 1{,}0\text{ eV}$, diperoleh $m^*(0) = \frac{(1{,}055\times 10^{-34})^2}{2(1{,}602\times 10^{-19})(1{,}6\times 10^{-19})} = 2{,}17\times 10^{-31}\text{ kg} = 0{,}24\,m_e$. Latihan: Tentukan nilai $k$ di mana $|v_g|$ mencapai maksimum dan di mana $|m^*|$ menjadi tak hingga.</p>
  <h4>Batas Cakupan</h4><p>Satu pita terisolasi; tidak memasukkan efek hamburan atau efek non-parabolik medan tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16C. Menyiapkan konsep umum *hole* pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kecepatan grup elektron selalu maksimum pada batas Zona Brillouin ($k=\pi/a$), padahal maksimumnya di $k=\pi/(2a)$.</p>
  </details>
  <details>
  <summary><h3>E. Rapat keadaan pita tight-binding 1D dan singularitas van Hove</h3></summary>
  <p><strong>Catatan:</strong> Mengapa keadaan menumpuk padat di dasar dan puncak pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rapat keadaan $g(E)$ rantai 1D dan menunjukkan kemunculan divergensi pada tepi pita [S-8].</p>
  <h4>Poin bahasan</h4><p>Definisi $g(E) = \frac{2}{2\pi}\left|\frac{dE}{dk}\right|^{-1}$ (termasuk spin, faktor $2$ karena $\pm k$); rumus eksplisit $g(E) = \frac{1}{\pi a \sqrt{4t^2 - (E - E_0)^2}}$; puncak tajam di $E = E_0 \pm 2t$ (singularitas van Hove 1D).</p>
  <h4>Definisi &amp; notasi</h4><p>$g(E) = \frac{2}{\pi a \sqrt{4t^2 - (E - E_0)^2}}$ (per panjang $a$, termasuk spin 2 dan $\pm k$) [S-8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\sin(ka) = \sqrt{1 - \cos^2(ka)} = \sqrt{1 - ((E-E_0)/(2t))^2}$ dalam $g(E) = \frac{2}{\pi}\left|\frac{dk}{dE}\right|$; verifikasi integral $\int_{E_0-2t}^{E_0+2t} g(E)\,dE = 2/a$ [S-8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pusat pita ($E = E_0$), rapat keadaan mencapai minimum sebesar $\frac{1}{\pi a t}$ (per sel, termasuk spin), sedangkan di dekat tepi pita ($E = E_0 \pm 1{,}9t$), nilainya melonjak tajam. Latihan: Tunjukkan secara analitik bahwa luas di bawah kurva $g(E)$ tepat sama dengan $2$ elektron per atom.</p>
  <h4>Batas Cakupan</h4><p>Pada kristal nyata berdimensi tiga, singularitas van Hove tidak divergen melainkan berbentuk kink/sudut tajam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16C dan 16D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa normalisasi total $\int g(E)\,dE$ sehingga kehilangan faktor $2$ dari kontribusi cabang $-k$ dan $+k$.</p>
  </details>
  <details>
  <summary><h3>F. Hamiltonian kuantisasi kedua dan rantai dimer (model SSH singkat)</h3></summary>
  <p><strong>Catatan:</strong> Notasi modern Hamiltonian *tight-binding* dan bagaimana dimerisasi membuka celah pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan Hamiltonian *tight-binding* dalam notasi operator kreasi-anihilasi serta memahami secara singkat bagaimana perbedaan dua *hopping* ($t_1 \neq t_2$) membuka celah pita [S-12].</p>
  <h4>Poin bahasan</h4><p>Notasi $H = -t\sum_{\langle i,j\rangle, \sigma}(c_{i,\sigma}^\dagger c_{j,\sigma} + \text{h.c.})$; contoh dua atom per sel primitif (rantai dimerisasi *Su-Schrieffer-Heeger*): munculnya dua pita dengan celah $2|t_1 - t_2|$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H = -t \sum_{\langle i,j\rangle,\sigma} \left(c_{i,\sigma}^\dagger c_{j,\sigma} + c_{j,\sigma}^\dagger c_{i,\sigma}\right)$; dispersi dimer $E_\pm(k) = \pm\sqrt{t_1^2 + t_2^2 + 2t_1 t_2\cos(ka)}$ [S-12].</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi Fourier operator $c_j = N^{-1/2}\sum_k e^{ikja} c_k$ untuk mendapatkan $E(k) = -2t\cos(ka)$; pada kasus dimer, diagonalisasi matriks Bloch $2\times 2$ [S-12].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada poliasetilena terdimerisasi dengan $t_1 = 2{,}8\text{ eV}$ dan $t_2 = 2{,}2\text{ eV}$, celah pita yang terbuka di $k=\pi/a$ adalah $E_g = 2|2{,}8 - 2{,}2| = 1{,}2\text{ eV}$. Latihan: Tunjukkan bahwa saat $t_1 = t_2$, celah pita menutup kembali.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; sifat topologis invariants (*winding number*) SSH tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16C. Memberi pengantar elegan ke sistem dua-atom per sel pada grafena (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menulis celah pita dimerisasi sebagai $|t_1 - t_2|$ tanpa faktor $2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ekstensi Tight-Binding ke Kisi Dua dan Tiga Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model ikatan kuat tetangga terdekat ke kisi persegi 2D, kubik 3D (SC), serta pengantar struktur pita grafena.</p>
  <details>
  <summary><h3>A. Kisi persegi 2D: dispersi, lebar pita, dan kontur energi tetap</h3></summary>
  <p><strong>Catatan:</strong> Memahami geometri iso-energi dari pita energi dua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi dispersi kisi persegi 2D dan menggambarkan evolusi kontur Fermi dari pengisian rendah hingga separuh penuh [S-9].</p>
  <h4>Poin bahasan</h4><p>Empat tetangga terdekat $(\pm a, 0)$ dan $(0, \pm a)$; dispersi $E(k_x, k_y) = E_0 - 2t[\cos(k_x a) + \cos(k_y a)]$; lebar pita $W = 8t$; kontur melingkar di dekat $\Gamma$, berbentuk belah ketupat pada *half-filling* ($E = E_0$, efek *nesting*).</p>
  <h4>Definisi &amp; notasi</h4><p>$E(k_x, k_y) = E_0 - 2t\left[\cos(k_x a) + \cos(k_y a)\right]$; $W = E(M) - E(\Gamma) = 8t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $E$ di titik simetri tinggi $\Gamma=(0,0)$, $X=(\pi/a, 0)$, dan $M=(\pi/a, \pi/a)$; periksa bahwa $E(X) = E_0$ menjadi titik pelana (*saddle point*) [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $E_0 = 0$ dan $t = 1\text{ eV}$, $E(\Gamma) = -4\text{ eV}$, $E(X) = 0\text{ eV}$, $E(M) = +4\text{ eV}$, sehingga lebar pita total adalah $8\text{ eV}$. Latihan: Tunjukkan bahwa persamaan kontur $E = E_0$ menghasilkan garis lurus $k_x \pm k_y = \pm \pi/a$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan *hopping* tetangga kedua diagonal ($t'$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12C dan 16C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontur Fermi kisi persegi 2D tetap berbentuk lingkaran hingga pengisian separuh penuh (*half-filling*).</p>
  </details>
  <details>
  <summary><h3>B. Kisi kubik sederhana (SC) 3D dan koordinasi tetangga terdekat</h3></summary>
  <p><strong>Catatan:</strong> Peran bilangan koordinasi $z$ pada lebar pita elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dispersi kisi kubik sederhana 3D dan menghubungkan lebar pita dengan bilangan koordinasi $z$ [S-9].</p>
  <h4>Poin bahasan</h4><p>Enam tetangga terdekat $(\pm a, 0, 0), (0, \pm a, 0), (0, 0, \pm a)$; dispersi $E(\mathbf{k}) = E_0 - 2t[\cos(k_x a) + \cos(k_y a) + \cos(k_z a)]$; hubungan umum $W = 2zt$ untuk kisi simetris tetangga terdekat.</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\mathbf{k}) = E_0 - 2t[\cos(k_x a) + \cos(k_y a) + \cos(k_z a)]$; lebar pita $W = 12t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan faktor fase $e^{i\mathbf{k}\cdot\mathbf{R}}$ atas enam tetangga terdekat; evaluasi energi pada titik $\Gamma=(0,0,0)$, $X=(\pi/a,0,0)$, $M=(\pi/a,\pi/a,0)$, dan $R=(\pi/a,\pi/a,\pi/a)$ [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $t = 0{,}5\text{ eV}$, pita 1D memiliki lebar $2\text{ eV}$, 2D persegi $4\text{ eV}$, dan 3D kubik sederhana $6\text{ eV}$. Latihan: Hitung massa efektif isotropik $m^*$ di titik $\Gamma$ untuk kisi kubik sederhana 3D.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bentuk panjang 12-tetangga FCC atau 8-tetangga BCC (disebutkan sebagai perluasan aturan $W = 2zt$).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menulis lebar pita 3D kubik sederhana sebagai $6t$ karena lupa faktor $2$ dari setiap pasangan $\pm a$.</p>
  </details>
  <details>
  <summary><h3>C. Jalur simetri tinggi $\Gamma - X - M - \Gamma$ dan pembacaan diagram pita</h3></summary>
  <p><strong>Catatan:</strong> Standar penyajian grafik struktur pita zat padat dalam literatur fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan membuat sketsa diagram pita sepanjang jalur simetri tinggi Zona Brillouin 2D [S-9].</p>
  <h4>Poin bahasan</h4><p>Alasan memplot $E(\mathbf{k})$ sepanjang garis 1D yang menghubungkan titik simetri tinggi; segmentasi $\Gamma\to X$, $X\to M$, dan $M\to \Gamma$; mengidentifikasi celah langsung vs tak langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur persegi 2D: $\Gamma=(0,0) \to X=(\pi/a,0) \to M=(\pi/a,\pi/a) \to \Gamma=(0,0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi parametrisasi tiap segmen ke dalam $E(k_x, k_y)$: misalnya di $\Gamma\to X$, $k_y=0$ sehingga $E = E_0 - 2t[\cos(k_x a) + 1]$ [S-9].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sepanjang segmen $M\to \Gamma$ ($k_x = k_y = k$), energi turun secara tajam mengikuti $E(k) = E_0 - 4t\cos(ka)$ dari $+4t$ ke $-4t$. Latihan: Tulis rumus energi $E(k_y)$ sepanjang segmen $X\to M$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan jalur kisi persegi 2D sebagai model pengajaran.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis horizontal $E$ pada diagram pita merepresentasikan perubahan arah spasial di kristal nyata (padahal di ruang momentum $\mathbf{k}$).</p>
  </details>
  <details>
  <summary><h3>D. Pengantar grafena: kisi sarang lebah dan kerucut Dirac</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi *tight-binding* paling terkenal pada material dua dimensi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memahami struktur dua subkisi ($A$ dan $B$) pada grafena dan munculnya dispersi linear di sekitar titik $K$ [S-9, S-12].</p>
  <h4>Poin bahasan</h4><p>Kisi sarang lebah memiliki 2 atom per sel primitif (subkisi $A$ dan $B$); Hamiltonian Bloch $2\times 2$ off-diagonal $H(\mathbf{k}) = \begin{pmatrix} 0 & -t f(\mathbf{k}) \\ -t f^*(\mathbf{k}) & 0 \end{pmatrix}$; dispersi $E_\pm(\mathbf{k}) = \pm t|f(\mathbf{k})|$; dispersi linear $E_\pm(\mathbf{q}) \approx \pm \hbar v_F |\mathbf{q}|$ di titik Dirac $K, K'$.</p>
  <h4>Definisi &amp; notasi</h4><p>$f(\mathbf{k}) = \sum_{j=1}^3 e^{i\mathbf{k}\cdot\boldsymbol{\delta}_j}$; kecepatan Fermi grafena $v_F = \frac{3ta}{2\hbar} \approx 10^6\text{ m/s}$ ($a \approx 0{,}142\text{ nm}$, $t \approx 2{,}7\text{ eV}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagonalisasi matriks $2\times 2$ untuk mendapatkan $E_\pm = \pm t|f(\mathbf{k})|$; ekspansi di dekat titik $K$ tempat $f(\mathbf{K}) = 0$ untuk memperlihatkan dispersi kerucut linear [S-9, S-12].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $a = 0{,}142\text{ nm}$ dan $t = 2{,}7\text{ eV}$, diperoleh $v_F \approx 0{,}87\times 10^6\text{ m/s}$ ($\sim c/300$). Latihan: Mengapa grafena murni memiliki energi Fermi tepat di titik perpotongan kerucut Dirac (semilogam)?</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji orbital-$p_z$ ($\pi$-band) tanpa interaksi spin-orbit atau cacat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16F dan 17A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap grafena memiliki celah pita energi lebar seperti silikon; pada kenyataannya grafena murni adalah semilogam tanpa celah pita.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan dan keterbatasan model tight-binding semi-empiris</h3></summary>
  <p><strong>Catatan:</strong> Kapan pendekatan LCAO kristal unggul dan kapan memerlukan koreksi DFT/ab initio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara kritis antara model elektron hampir bebas dan *tight-binding* sesuai jenis material target [S-9, S-12].</p>
  <h4>Poin bahasan</h4><p>Keunggulan: cepat secara komputasi, intuisi kimiawi orbital kuat, akurat untuk pita-$d$ logam transisi, ikatan kovalen (Si, berlian, grafena), dan isolator; keterbatasan: sulit mengkuantifikasi pita konduksi tinggi yang terdelokalisasi tanpa basis besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria perbandingan kualitatif: parameter rasio lebar pita terhadap energi atomik $W / |\epsilon_0|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan parameter *tight-binding* sebagai titik awal deskripsi pita valensi semikonduktor atau pita-$d$ dan kombinasikan dengan NFE (*hybrid NFE-TB*) bila memerlukan pita konduksi tinggi [S-12].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pita valensi silikon dijelaskan sangat baik oleh basis *tight-binding* $sp^3$ (4 orbital per atom), sedangkan pita konduksi natrium lebih cocok dengan elektron hampir bebas. Latihan: Jelaskan mengapa model *tight-binding* satu-orbital saja tidak cukup menjelaskan pemisahan pita valensi dan konduksi di silikon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak DFT atau koreksi GW/BSE.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 15E dan 17D. Menyiapkan dinamika semiklasik pita pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model *tight-binding* orbital-$s$ tunggal untuk memprediksi sifat semikonduktor silikon atau germanium.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Dinamika Semiklasik, Massa Efektif, Hole, dan Rapat Keadaan Pita</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan kurva dispersi kuantum $E_n(\mathbf{k})$ dengan respons nyata elektron dan *hole* terhadap medan listrik eksternal.</p>
  <details>
  <summary><h3>A. Kecepatan grup paket gelombang Bloch dan teorema percepatan</h3></summary>
  <p><strong>Catatan:</strong> Hukum Newton semiklasik di dalam potensial periodik kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan gerak semiklasik $\hbar\dot{\mathbf{k}} = \mathbf{F}_{\text{eks}}$ untuk paket gelombang elektron Bloch [S-6, S-7, S-8].</p>
  <h4>Poin bahasan</h4><p>Kecepatan grup $\mathbf{v}_n(\mathbf{k}) = \frac{1}{\hbar}\nabla_{\mathbf{k}} E_n(\mathbf{k})$; kerja yang dilakukan medan listrik luar $dE = \mathbf{F}_{\text{eks}}\cdot \mathbf{v}_n\,dt$; pembatalan gaya kisi internal ke dalam struktur pita $E_n(\mathbf{k})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{v}_n(\mathbf{k}) = \frac{1}{\hbar}\nabla_{\mathbf{k}} E_n(\mathbf{k})$; $\hbar\frac{d\mathbf{k}}{dt} = -e(\mathbf{E} + \mathbf{v}_n \times \mathbf{B})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan laju perubahan energi $dE/dt = \nabla_{\mathbf{k}} E \cdot d\mathbf{k}/dt$ dengan daya gaya eksternal $\mathbf{F}_{\text{eks}}\cdot\mathbf{v}_n$ untuk menurunkan hukum percepatan momentum kristal [S-7, S-8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada medan listrik konstan $E_x$ tanpa hamburan, vektor gelombang bergerak seragam $k_x(t) = k_0 - eE_x t/\hbar$, memicu osilasi Bloch pada ruang nyata! Latihan: Mengapa osilasi Bloch jarang teramati pada logam biasa pada suhu ruang?</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya ketika medan luar cukup lemah agar tidak menyebabkan transisi antar-pita (terowongan Zener).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C dan 16D.</p>
  <h4>Kesalahan umum</h4><p>Menulis $\mathbf{F}_{\text{eks}} = m_e \mathbf{a}$ dengan mengabaikan gaya periodik ion kisi.</p>
  </details>
  <details>
  <summary><h3>B. Tensor massa efektif dan tanda negatif di puncak pita</h3></summary>
  <p><strong>Catatan:</strong> Makna fisik massa efektif negatif sebagai refleksi Bragg oleh kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tensor massa efektif kebalikan $(1/m^*)_{ij}$ dan menjelaskan mengapa massa efektif menjadi negatif di puncak pita valensi [S-6, S-8].</p>
  <h4>Poin bahasan</h4><p>Turunan kecepatan grup $\mathbf{a} = \frac{1}{\hbar^2}\nabla_{\mathbf{k}}(\nabla_{\mathbf{k}} E)\cdot\mathbf{F}_{\text{eks}}$; definisi tensor massa efektif $(m^{*-1})_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E}{\partial k_i\partial k_j}$; efek massa negatif saat kelengkungan ke bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E_n(\mathbf{k})}{\partial k_i \partial k_j}$; kasus isotropik $m^* = \hbar^2 \left(\frac{d^2 E}{dk^2}\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan dua kali relasi dispersi $E(\mathbf{k})$ terhadap komponen vektor gelombang di sekitar ekstremum pita; evaluasi tanda dan nilainya dalam satuan $m_e$ [S-8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dasar pita konduksi GaAs, kelengkungan tajam menghasilkan massa efektif sangat kecil $m_e^* \approx 0{,}067\,m_e$ sehingga mobilitas elektron sangat tinggi. Latihan: Jelaskan secara fisis mengapa elektron di dekat puncak pita mengalami percepatan berlawanan arah dengan gaya luar $\mathbf{F}_{\text{eks}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika *hot carrier* jauh dari tepi pita.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18A. Memotivasi definisi *hole* pada Subbab 18C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap massa efektif negatif berarti elektron memiliki massa gravitasi negatif; ini hanyalah ukuran respons inersia efektif akibat pantulan kisi.</p>
  </details>
  <details>
  <summary><h3>C. Konsep kuasipartikel hole pada pita yang hampir penuh</h3></summary>
  <p><strong>Catatan:</strong> Menggantikan deskripsi $(2N-1)$ elektron dengan satu kekosongan bermuatan $+e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat muatan ($+e$), vektor gelombang ($-\mathbf{k}_e$), dan massa efektif ($-m_e^*$) sebuah *hole* [S-8].</p>
  <h4>Poin bahasan</h4><p>Pita terisi penuh tidak menghantarkan arus ($\sum_{\text{BZ}} \mathbf{v}(\mathbf{k}) = 0$); arus akibat satu kekosongan di $\mathbf{k}_e$ sama dengan $-(-e)\mathbf{v}(\mathbf{k}_e) = +e\mathbf{v}(\mathbf{k}_e)$; energi *hole* $E_h(\mathbf{k}_h) = -E_e(-\mathbf{k}_h)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{k}_h = -\mathbf{k}_e$; $q_h = +e$; $m_h^* = -m_e^*(\mathbf{k}_e) > 0$; $\mathbf{v}_h(\mathbf{k}_h) = \mathbf{v}_e(\mathbf{k}_e)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari jumlah arus total semua elektron dalam pita penuh sama dengan nol; kurangkan satu elektron di $\mathbf{k}_e$ dan periksa tanda muatan serta percepatan dari persamaan $\hbar\dot{\mathbf{k}}_h = +e\mathbf{E}$ [S-8].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di dekat puncak pita valensi tempat $m_e^* = -0{,}5\,m_e$, kekosongan tersebut berperilaku persis seperti partikel bermuatan $+e$ bermassa efektif positif $m_h^* = +0{,}5\,m_e$. Latihan: Tunjukkan bahwa energi yang diperlukan untuk menciptakan pasangan elektron-hole adalah $E_c - E_v \ge E_g$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada *hole* bebas; keadaan terikat elektron-hole (eksiton) tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mengatakan *hole* memiliki massa efektif negatif karena berada di puncak pita valensi; massa efektif *hole* justru positif.</p>
  </details>
  <details>
  <summary><h3>D. Rapat keadaan energi umum dan singularitas van Hove di 3D</h3></summary>
  <p><strong>Catatan:</strong> Integrasi atas permukaan energi konstan di Zona Brillouin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus integral permukaan $g_n(E)$ dan memahami peran $|\nabla_{\mathbf{k}} E_n(\mathbf{k})|$ pada struktur pita nyata [S-8, S-11].</p>
  <h4>Poin bahasan</h4><p>Formula umum $g_n(E) = \frac{2}{(2\pi)^3}\oint_{E_n=E} \frac{dS_k}{|\nabla_{\mathbf{k}} E_n(\mathbf{k})|}$; titik kritis van Hove di mana $\nabla_{\mathbf{k}} E_n = 0$; perilaku tepi pita 3D ($g(E) \propto \sqrt{E - E_c}$ di pita konduksi).</p>
  <h4>Definisi &amp; notasi</h4><p>$g_n(E) = \frac{1}{4\pi^3} \int_{S_E} \frac{dS_k}{|\nabla_{\mathbf{k}} E_n(\mathbf{k})|}$ (termasuk spin 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi formula umum pada kasus parabolik isotropik $E = E_c + \frac{\hbar^2 k^2}{2m_e^*}$ untuk memulihkan kembali bentuk $\sqrt{E - E_c}$ [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di atas tepi pita konduksi semikonduktor, $g_c(E) = \frac{1}{2\pi^2}\left(\frac{2m_e^*}{\hbar^2}\right)^{3/2}\sqrt{E - E_c}$. Latihan: Jelaskan mengapa pada titik kritis 3D integral $g(E)$ tetap bernilai berhingga meskipun penyebutnya nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik integrasi numerik *tetrahedron method* pada DFT.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11C dan 16E.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan massa elektron bebas $m_e$ alih-alih massa efektif $m_e^*$ saat menghitung rapat keadaan pita konduksi semikonduktor.</p>
  </details>
  <details>
  <summary><h3>E. Kerapatan pembawa muatan intrinsik pada semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan struktur celah pita $E_g$ dengan konsentrasi elektron $n$ dan *hole* $p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rapat pembawa intrinsik $n_i$ sebagai fungsi suhu $T$ dan celah pita $E_g$ [S-8, S-11].</p>
  <h4>Poin bahasan</h4><p>Aproksimasi Boltzmann di tepi pita saat $E_g \gg k_B T$; rapat keadaan efektif $N_c$ dan $N_v$; hukum aksi massa $np = n_i^2 = N_c N_v e^{-E_g/(k_B T)}$; letak potensial kimia intrinsik $\mu_i$.</p>
  <h4>Definisi &amp; notasi</h4><p>$n_i = \sqrt{N_c N_v}\,\exp\left(-\frac{E_g}{2k_B T}\right)$; $N_c = 2\left(\frac{m_e^* k_B T}{2\pi\hbar^2}\right)^{3/2}$; $\mu_i = \frac{E_c + E_v}{2} + \frac{3}{4}k_B T\ln\left(\frac{m_h^*}{m_e^*}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integralkan hasil kali $g_c(E) f_{\text{FD}}(E)$ dengan aproksimasi $f_{\text{FD}} \approx e^{-(E-\mu)/(k_B T)}$; lakukan hal serupa untuk *hole* dan kalikan $n\cdot p$ agar $\mu$ tereliminasi [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk silikon pada $T = 300\text{ K}$ ($E_g = 1{,}12\text{ eV}$, $N_c \approx 2{,}8\times 10^{25}\text{ m}^{-3}$, $N_v \approx 1{,}0\times 10^{25}\text{ m}^{-3}$), diperoleh $n_i \approx 1{,}0\times 10^{16}\text{ m}^{-3}$. Latihan: Estimasikan faktor perubahan $n_i$ pada silikon jika suhu dinaikkan dari $300\text{ K}$ menjadi $350\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup semikonduktor intrinsik; fisika divais $p$-$n$ junction berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 18C dan 18D. Membawa langsung ke klasifikasi material pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eksponensial konsentrasi intrinsik adalah $e^{-E_g/(k_B T)}$ tanpa faktor $2$ di penyebut ($2k_B T$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Klasifikasi Logam, Semikonduktor, Isolator, dan Batas Model Satu-Elektron</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mensintesis seluruh teori pita zat padat untuk membedakan sifat elektronik material serta menggarisbawahi batas aproksimasi elektron independen.</p>
  <details>
  <summary><h3>A. Kriteria pengisian pita: logam, semilogam, semikonduktor, dan isolator</h3></summary>
  <p><strong>Catatan:</strong> Pengelompokan fisis material berdasarkan letak energi Fermi $E_F$ dan celah pita $E_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan material zat padat secara kuantitatif menggunakan pengisian pita, celah pita, dan tumpang-tindih pita [S-7, S-11].</p>
  <h4>Poin bahasan</h4><p>Logam: pita terisi sebagian atau tumpang-tindih pita ($E_g = 0$); semilogam: tumpang-tindih kecil (Bi, grafit); semikonduktor: pita penuh dan kosong terpisah celah $E_g \approx 0{,}2\text{-}3{,}0\text{ eV}$ (Ge, Si, GaAs); isolator: celah lebar $E_g > 3\text{-}4\text{ eV}$ (berlian, SiO$_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang termal relatif pada $T = 300\text{ K}$: $k_B T = 0{,}0257\text{ eV}$; logam ($E_F$ dalam pita), isolator ($E_g \gg k_B T$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jumlah elektron valensi per sel primitif; bila ganjil, material cenderung logam dalam model satu-elektron; bila genap, periksa apakah ada celah pita atau tumpang-tindih pita [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Natrium (1 elektron valensi per sel) adalah logam klasik; kalsium (2 elektron valensi per sel) tetap logam karena tumpang-tindih pita $4s$ dan $4p$; silikon (4 elektron per atom, 8 per sel primitif 2-atom) adalah semikonduktor ($E_g = 1{,}12\text{ eV}$). Latihan: Mengapa karbon dalam bentuk berlian adalah isolator sedangkan dalam bentuk grafit bersifat konduktor?</p>
  <h4>Batas Cakupan</h4><p>Berdasarkan teori pita satu-elektron; kegagalan aturan ganjil pada isolator Mott dibahas pada Subbab 19D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 12E dan 18E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas energi antara semikonduktor dan isolator bersifat mutlak secara matematis; sebenarnya bersifat konvensi berdasarkan eksitasi termal dan aplikasi.</p>
  </details>
  <details>
  <summary><h3>B. Celah pita langsung versus tak langsung dan absorpsi optik</h3></summary>
  <p><strong>Catatan:</strong> Konsekuensi kekekalan momentum kristal pada transisi antar-pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan material bercelah langsung (GaAs) dan tak langsung (Si) berdasarkan diagram $E(\mathbf{k})$ [S-7, S-8].</p>
  <h4>Poin bahasan</h4><p>Foton cahaya tampak memiliki momentum sangat kecil ($k_{\text{foton}} \approx 10^7\text{ m}^{-1} \ll \pi/a \approx 10^{10}\text{ m}^{-1}$) sehingga transisi optik bersifat vertikal di ruang-$k$; peran fonon pada celah tak langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah langsung: $\mathbf{k}_{\text{VBM}} = \mathbf{k}_{\text{CBM}}$; celah tak langsung: $\mathbf{k}_{\text{VBM}} \neq \mathbf{k}_{\text{CBM}}$, $\hbar\omega \ge E_g \pm \hbar\Omega_{\text{fonon}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi posisi energi minimum pita konduksi (CBM) dan maksimum pita valensi (VBM) di dalam BZ; hitung ambang panjang gelombang absorpsi optik $\lambda_{\text{maks}} = hc/E_g$ [S-7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada GaAs ($E_g = 1{,}42\text{ eV}$, langsung), $\lambda_{\text{maks}} = 873\text{ nm}$ dan efisiensi emisi LED tinggi; pada Si ($E_g = 1{,}12\text{ eV}$, tak langsung), $\lambda_{\text{maks}} = 1107\text{ nm}$ namun emisi cahaya sangat tidak efisien karena memerlukan fonon. Latihan: Bandingkan besar $k_{\text{foton}}$ ($\lambda = 500\text{ nm}$) terhadap $\pi/a$ ($a = 0{,}543\text{ nm}$ untuk Si).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transisi optik eksitonik secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 13C dan 17C.</p>
  <h4>Kesalahan umum</h4><p>Menggambar transisi absorpsi optik miring pada diagram $E(\mathbf{k})$ tanpa menyertakan keterlibatan fonon.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan konduktivitas listrik terhadap suhu: logam vs semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Tanda berlawanan pada $d\rho/dT$ sebagai sidik jari eksperimental teori pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa resistivitas logam naik sedangkan resistivitas semikonduktor turun secara eksponensial saat dipanaskan [S-11].</p>
  <h4>Poin bahasan</h4><p>Pada logam: rapat pembawa $n$ konstan, hamburan fonon meningkat ($\tau \propto T^{-1}$), sehingga $\rho \propto T$; pada semikonduktor intrinsik: kenaikan eksponensial $n_i \propto e^{-E_g/(2k_B T)}$ mendominasi penurunan mobilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma = n e \mu_e + p e \mu_h$; $\rho = 1/\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung turunan logaritmik $\frac{d\ln\sigma}{dT}$ untuk semikonduktor intrinsik dan tunjukkan bagaimana plot $\ln\sigma$ terhadap $1/T$ (plot Arrhenius) menghasilkan kemiringan $-E_g/(2k_B)$ [S-11].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari plot $\ln\sigma$ terhadap $1/T$ suatu semikonduktor intrinsik diperoleh kemiringan $-6500\text{ K}$, maka $E_g = 2 k_B (6500\text{ K}) = 1{,}12\text{ eV}$. Latihan: Jelaskan mengapa pada suhu mendekati nol mutlak, konduktivitas semikonduktor murni mendekati nol sedangkan logam mencapai nilai residu berhingga.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rezim ekstrinsik (*freeze-out* dan kejenuhan dopan).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 11D dan 18E.</p>
  <h4>Kesalahan umum</h4><p>Menentukan celah pita langsung dari kemiringan $\ln\sigma$ vs $1/T$ sebagai $-E_g/k_B$ (lupa faktor $2$).</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan teori pita satu-elektron: isolator Mott dan efek korelasi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa beberapa oksida logam transisi berjumlah elektron ganjil bersifat isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara konseptual mekanisme isolator Mott akibat tolakan Coulomb di-situs $U$ yang lebih besar dari lebar pita $W$ [S-12].</p>
  <h4>Poin bahasan</h4><p>Batasan model elektron independen; model Hubbard: kompetisi antara energi kinetik delokalisasi ($t$, lebar pita $W$) dan tolakan Coulomb di satu atom ($U$); ketika $U \gg W$, elektron terlokalisasi meski pita setengah penuh (contoh: NiO, CoO).</p>
  <h4>Definisi &amp; notasi</h4><p>Hamiltonian Hubbard: $H = -t\sum_{\langle i,j\rangle,\sigma}(c_{i,\sigma}^\dagger c_{j,\sigma} + \text{h.c.}) + U\sum_i n_{i\uparrow} n_{i\downarrow}$; kriteria transisi Mott $U/W \sim 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi energi energi delokalisasi ($\sim -t$) dengan penalti energi penggandaan okupansi satu situs ($\sim +U$) pada pengisian satu elektron per atom [S-12].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Teori pita sederhana memprediksi NiO (kulit $3d$ terisi sebagian) adalah logam, tetapi eksperimen menunjukkan ia isolator dengan celah optik $\approx 4\text{ eV}$ akibat korelasi elektron kuat. Latihan: Mengapa material bersistem pita-$s$ lebar seperti Na jarang mengalami efek isolator Mott?</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar batas teori pita satu-elektron; tidak memecahkan model Hubbard atau DMFT.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Subbab 16F dan 19A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teori pita satu-elektron selalu berhasil menjelaskan semua kristal periodik tanpa cacat.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis komparatif: spektroskopi molekul hingga pita energi zat padat</h3></summary>
  <p><strong>Catatan:</strong> Merangkai garis merah kuantum dari dua atom terikat (diatomik) hingga $10^{23}$ atom (kristal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meringkas bagaimana konsep diskritisasi, tumpang-tindih orbital, aturan seleksi, dan pemisahan skala energi berevolusi dari molekul diatomik menuju zat padat [S-1, S-8, S-10].</p>
  <h4>Poin bahasan</h4><p>Evolusi dari 2 sumur potensial (ikatan/anti-ikatan) $\to$ $N$ sumur (*tight-binding*, pita lebar $4t$); analogi transisi Franck-Condon molekul dengan pergeseran Stokes dan eksiton zat padat; batas transisi antara fisika molekul dan fisika zat padat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tingkat energi: molekul diatomik ($E_{v,J}$ diskrit) $\to$ kristal ($E_n(\mathbf{k})$ kuasi-kontinu dalam BZ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pemisahan energi ikatan/anti-ikatan dimer ($2t$) dengan lebar pita rantai 1D ($4t$) dan kisi 3D ($2zt$) untuk menegaskan kesatuan prinsip mekanika kuantum [S-8, S-10].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas $N=2$ (*double well* Marsiglio [S-10]), celah antara keadaan genap dan ganjil adalah $2t$; saat $N\to\infty$, kedua tingkat itu menjadi batas bawah dan atas pita energi selebar $4t$. Latihan: Susun tabel perbandingan 4 kolom (Skala Energi, Fungsi Gelombang, Aturan Seleksi, Contoh Aplikasi) antara rotasi-vibrasi diatomik dan pita energi kristal.</p>
  <h4>Batas Cakupan</h4><p>Penutup konseptual buku; tidak membuka topik fisika divais semikonduktor atau kimia kuantum komputasi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Seluruh Bab 1-18.</p>
  <h4>Kesalahan umum</h4><p>Memandang spektroskopi molekul dan fisika zat padat sebagai dua teori kuantum yang sama sekali terpisah tanpa hubungan limit $N \to \infty$.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer, buku ajar universitas terbuka, catatan kuliah akademik, dan makalah ilmiah yang dirujuk oleh Brief Bab 1 sampai Bab 19.</p>
<ul>
<li><strong>[S-1]</strong> Tokmakoff, A. (2025). Time-Dependent Quantum Mechanics and Spectroscopy, 15.3: Vibrational and Rotational Spectroscopy. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Time-Dependent_Quantum_Mechanics_and_Spectroscopy_2025e_(Tokmakoff)/15%3A_Time-Domain_Spectroscopy/15.03%3A_Vibrational_and_Rotational_Spectroscopy</li>
<li><strong>[S-2]</strong> Simons, J., & Nichols, J. Quantum Mechanics in Chemistry, 1.8: Rotational Motion for a Rigid Diatomic Molecule. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Quantum_Mechanics__in_Chemistry_(Simons_and_Nichols)/01%3A_The_Basic_Tools_of_Quantum_Mechanics/1.08%3A_Rotational_Motion_for_a_Rigid_Diatomic_Molecule</li>
<li><strong>[S-3]</strong> Chemistry LibreTexts. Analysis of the IR Spectrum of Carbon Monoxide (Data-Driven Exercises). https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Exercises%3A_Physical_and_Theoretical_Chemistry/Data-Driven_Exercises/Analysis_of_the_IR_Spectrum_of_Carbon_Monoxide</li>
<li><strong>[S-4]</strong> Chemistry LibreTexts. Quantum Chemistry, 13.7: The Franck-Condon Principle. Pacific Union College. https://chem.libretexts.org/Courses/Pacific_Union_College/Quantum_Chemistry/13%3A_Molecular_Spectroscopy/13.07%3A_The_Franck-Condon_Principle</li>
<li><strong>[S-5]</strong> Tokmakoff, A. (2025). Time-Dependent Quantum Mechanics and Spectroscopy, 10.3: Molecular Electronic Spectroscopy and Franck-Condon Factors. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Time-Dependent_Quantum_Mechanics_and_Spectroscopy_2025e_(Tokmakoff)/10%3A_Transition_Dipole_Moment_and_Selection_Rules/10.03%3A_Molecular_Electronic_Spectroscopy_and_Franck_Condon_Factors</li>
<li><strong>[S-6]</strong> Ackland, G. (2020). Quantum Physics, 4.5: The Kronig-Penney Model. University of Edinburgh / Physics LibreTexts. https://phys.libretexts.org/Bookshelves/Quantum_Mechanics/Quantum_Physics_(Ackland)/04%3A_Degeneracy_Symmetry_and_Conservation_Laws/4.05%3A_The_Kronig-Penney_Model</li>
<li><strong>[S-7]</strong> Likharev, K. K. (2022). Essential Graduate Physics: Quantum Mechanics, 2.8: Periodic Systems - Energy Bands and Gaps. Stony Brook University / Physics LibreTexts. https://phys.libretexts.org/Bookshelves/Quantum_Mechanics/Essential_Graduate_Physics_-_Quantum_Mechanics_(Likharev)/02%3A_1D_Wave_Mechanics/2.08%3A_Periodic_Systems-_Energy_Bands_and_Gaps</li>
<li><strong>[S-8]</strong> Tokmakoff, A. (2025). Time-Dependent Quantum Mechanics and Spectroscopy, 20.6: Tight-Binding Model. Chemistry LibreTexts. https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Time-Dependent_Quantum_Mechanics_and_Spectroscopy_2025e_(Tokmakoff)/20%3A_Excitons/20.06%3A_Tight-binding_model</li>
<li><strong>[S-9]</strong> Manini, N. (2002). The Tight-Binding Model for Electronic Band Structure. Universita degli Studi di Milano. https://materia.fisica.unimi.it/manini/dida/tight.binding.notes.html</li>
<li><strong>[S-10]</strong> Marsiglio, F. (2017). The tight-binding formulation of the Kronig-Penney model. Journal of Physics Communications / arXiv:1706.09437v1. https://arxiv.org/html/1706.09437v1</li>
<li><strong>[S-11]</strong> Wikipedia. Free electron model. https://en.wikipedia.org/wiki/Free_electron_model</li>
<li><strong>[S-12]</strong> Wikipedia. Tight binding. https://en.wikipedia.org/wiki/Tight_binding</li>
</ul>
</details>
