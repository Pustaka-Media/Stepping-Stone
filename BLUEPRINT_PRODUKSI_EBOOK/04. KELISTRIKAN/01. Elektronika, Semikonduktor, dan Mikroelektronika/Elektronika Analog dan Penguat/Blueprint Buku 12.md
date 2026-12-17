<h1>Op-Amp Aplikasi: Filter Aktif dan Oscillator</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>04. KELISTRIKAN</code> &rsaquo; Cabang <code>01. Elektronika, Semikonduktor, dan Mikroelektronika</code> &rsaquo; Rumpun <code>Elektronika Analog dan Penguat</code> &rsaquo; <code>Blueprint Buku 12.md</code>.</p>
<p><strong>Ringkasan &amp; Batas Cakupan:</strong> Blueprint ini merancang buku panduan teknis komprehensif mengenai teori, sintesis, simulasi, dan pengujian praktis filter aktif berbasis penguat operasional (Sallen-Key, Multiple Feedback, DABP, State-Variable/KHN, Tow-Thomas, Notch, All-Pass, Anti-Aliasing, Audio EQ, Switched-Capacitor, dan OTA) serta osilator elektronik (Wien Bridge, Phase-Shift, Bubba, Quadrature, Twin-T, LC Colpitts/Hartley/Clapp, Kristal Kuarsa, dan Relaksasi/555/VCO). Demarkasi ketat dijaga terhadap buku tetangga: fondasi op-amp ideal dibahas di Buku 09, penguat daya audio Kelas AB/D di Buku 11, analisis stabilitas loop/Bode di Buku 13, penguat instrumentasi sensor dan isolasi medis di Buku 14, derau fisika di Buku 15, dan penguat RF LNA di Buku 16.</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa teknik elektro/elektronika, teknisi laboratorium, dan perancang sirkuit analog pemula hingga menengah yang telah memahami analisis rangkaian AC/fasor, hukum Kirchhoff, dan dasar op-amp.</p>

<h2>Daftar Bab Buku 12</h2>
<ul>
  <li>Bab 1: Fondasi Fungsi Alih dan Aproksimasi Respons Filter Analog (5 subbab)</li>
  <li>Bab 2: Arsitektur Filter Sallen-Key (Voltage-Controlled Voltage Source) (5 subbab)</li>
  <li>Bab 3: Arsitektur Multiple Feedback (MFB) dan Filter Pita Lebar (5 subbab)</li>
  <li>Bab 4: Filter State-Variable (KHN), Tow-Thomas Biquad, dan All-Pass (5 subbab)</li>
  <li>Bab 5: Desain Filter Orde Tinggi, Kaskade Biquad, dan Transien (5 subbab)</li>
  <li>Bab 6: Filter Notch, Band-Stop, dan Penolakan Interferensi 50/60 Hz (5 subbab)</li>
  <li>Bab 7: Filter Anti-Aliasing (AAF) dan Rekonstruksi untuk ADC/DAC (5 subbab)</li>
  <li>Bab 8: Filter Aktif Audio: Equalizer Grafis, Parametrik, dan Tone Control (5 subbab)</li>
  <li>Bab 9: Filter Aktif yang Dapat Disetel (Switched-Capacitor & OTA) (5 subbab)</li>
  <li>Bab 10: Matriks Perbandingan dan Pemilihan Topologi Filter Aktif (5 subbab)</li>
  <li>Bab 11: Fondasi Osilator Sinusoidal dan Kriteria Barkhausen (5 subbab)</li>
  <li>Bab 12: Wien Bridge Oscillator dan Teknik Stabilisasi Amplitudo (6 subbab)</li>
  <li>Bab 13: Osilator Phase-Shift, Quadrature, dan Bubba (5 subbab)</li>
  <li>Bab 14: Twin-T Oscillator dan Osilator RC Frekuensi Tunggal (5 subbab)</li>
  <li>Bab 15: Osilator LC Frekuensi Tinggi (Colpitts, Hartley, Clapp) (5 subbab)</li>
  <li>Bab 16: Osilator Kristal Kuarsa dan Stabilitas Frekuensi Tinggi (5 subbab)</li>
  <li>Bab 17: Osilator Relaksasi: Gelombang Kotak, Segitiga, dan VCO (5 subbab)</li>
  <li>Bab 18: Integrasi Proyek Filter dan Osilator Terpadu (6 subbab)</li>
  <li>Bab 19: Simulasi SPICE, Tata Letak PCB, dan Troubleshooting (5 subbab)</li>
  <li>Bab 20: Referensi Cepat, Tabel Komponen, dan Verifikasi Datasheet (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Fondasi Fungsi Alih dan Aproksimasi Respons Filter Analog</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan anatomi respons frekuensi filter aktif pada domain Laplace, konvensi faktor kualitas Q, dan demarkasi terhadap buku tetangga (Buku 09 fondasi op-amp, Buku 13 stabilitas Bode/loop, Buku 14 penguat instrumentasi).</p>
  <details>
  <summary><h3>A. Peta Fungsi Alih Domain-s dan Klasifikasi Topologi Filter</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan bentuk kanonik fungsi alih orde-1 dan orde-2 (LPF, HPF, BPF, BSF, APF) serta letak buku dalam rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi alih rasional $H(s)$ untuk lima keluarga filter dasar (low-pass, high-pass, band-pass, band-stop/notch, dan all-pass) serta mengidentifikasi posisi kutub dan nol pada bidang-s.</p>
  <h4>Poin bahasan</h4><p>Bentuk umum $H(s)=N(s)/D(s)$; frekuensi sudut alami $\omega_0=2\pi f_0$ dan faktor kualitas $Q$; efek posisi kutub kompleks konjugat pada bidang kiri ($\text{Re}(s)<0$); peta demarkasi Buku 12 terhadap Buku 09 (op-amp dasar), Buku 13 (stabilitas lingkar Bode), dan Buku 14 (penguat instrumentasi sensor).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi alih $H(s)=V_{out}(s)/V_{in}(s)$ pada syarat awal nol; frekuensi alami $\omega_0$ (rad/s); redaman $\zeta = 1/(2Q)$; orde filter $n$ sama dengan derajat polinomial penyebut $D(s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>LPF orde-2: $H_{LP}(s)=\frac{H_0\omega_0^2}{s^2+(\omega_0/Q)s+\omega_0^2}$; HPF: $H_{HP}(s)=\frac{H_0 s^2}{s^2+(\omega_0/Q)s+\omega_0^2}$; BPF: $H_{BP}(s)=\frac{H_0(\omega_0/Q)s}{s^2+(\omega_0/Q)s+\omega_0^2}$; Notch: $H_{BS}(s)=\frac{H_0(s^2+\omega_0^2)}{s^2+(\omega_0/Q)s+\omega_0^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk LPF orde-2 dengan $f_0=1{,}0\text{ kHz}$ ($\omega_0=6283{,}2\text{ rad/s}$), $Q=0{,}7071$, dan $H_0=1$, besar magnitudo pada $f=f_0$ adalah $|H(j\omega_0)| = Q = 0{,}7071$ ($-3{,}01\text{ dB}$) dengan geseran fasa $-90^\circ$. Latihan: Hitung magnitudo (dalam dB) dan fasa dari BPF orde-2 dengan $f_0=2\text{ kHz}$, $Q=5$, dan $H_0=1$ pada frekuensi $f=1{,}8\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada sistem linear time-invariant (LTI) kausal waktu-kontinu; desain filter digital IIR/FIR dan domain-$z$ dibahas di bidang pengolahan sinyal digital.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fondasi op-amp ideal dari Buku 09 dan menjadi prasyarat sintesis Sallen-Key pada Bab 2 serta Multiple Feedback pada Bab 3. Sumber: Analog Devices Basic Linear Design Bab 8 (Analog Filters); Sedra, Smith, Chan Carusone, & Gaudet (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi kutub $f_0$ dengan frekuensi potong $-3\text{ dB}$ ($f_c$) untuk semua nilai $Q$; kedua nilai hanya identik pada respons Butterworth ($Q=1/\sqrt{2}$).</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Butterworth, Chebyshev, Bessel, dan Eliptik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pertukaran antara kerataan pita lolos (passband flatness), kecuraman transisi (roll-off), dan linearitas fasa (group delay).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis aproksimasi filter (Butterworth, Chebyshev Tipe I, Bessel-Thomson, atau Eliptik/Cauer) berdasarkan spesifikasi pita lolos, pita henti, dan distorsi pulsa.</p>
  <h4>Poin bahasan</h4><p>Butterworth (maximally flat, kemiringan $-20n\text{ dB/dek}$); Chebyshev Tipe I (riak pita lolos $R_p$ dalam dB, transisi lebih tajam); Bessel (group delay konstan, respons langkah bebas overshoot); Eliptik (riak di kedua pita dengan nol transmisi berhingga).</p>
  <h4>Definisi &amp; notasi</h4><p>Group delay $\tau_g(\omega)=-d\phi(\omega)/d\omega$ (detik); riak pita lolos $A_{\max}$ (dB); redaman pita henti $A_{\min}$ (dB); faktor selektivitas $\Omega_s = \omega_s/\omega_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Butterworth: $|H(j\omega)|^2 = \frac{1}{1+(\omega/\omega_c)^{2n}}$, sehingga orde minimum $n \ge \frac{\log_{10}[(10^{A_{\min}/10}-1)/(10^{A_{\max}/10}-1)]}{2\log_{10}(\omega_s/\omega_p)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Spesifikasi LPF $A_{\max}=3\text{ dB}$ pada $f_p=1\text{ kHz}$ dan $A_{\min}=40\text{ dB}$ pada $f_s=4\text{ kHz}$ memberi $n \ge \frac{\log_{10}((10^4-1)/(10^{0{,}3}-1))}{2\log_{10}(4)} = \frac{4{,}001}{1{,}204} = 3{,}32$, sehingga dipilih orde $n=4$ (dua tahap biquad). Latihan: Tentukan orde minimum Butterworth untuk $A_{\max}=1\text{ dB}$ pada $f_p=3\text{ kHz}$ dan $A_{\min}=35\text{ dB}$ pada $f_s=9\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan polinomial Chebyshev dan fungsi Jacobi eliptik disajikan sebagai tabel koefisien siap pakai sesuai Analog Devices Basic Linear Design Bab 8, bukan pembuktian aljabar penuh.</p>
  <h4>Keterkaitan</h4><p>Menyediakan pasangan $(\omega_0, Q)$ bagi kaskade orde tinggi di Bab 5. Sumber: Analog Devices Basic Linear Design Bab 8 (Analog Filters); Sedra, Smith, Chan Carusone, & Gaudet (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai filter Chebyshev ber-riak $3\text{ dB}$ untuk sinyal EKG atau data langkah digital tanpa mengecek overshoot respons transien.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kualitas Q, Pole-Q, dan Sensitivitas Komponen</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak toleransi resistor dan kapasitor terhadap pergeseran frekuensi kutub dan lonjakan peaking resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas klasik $S_x^y$ untuk frekuensi sudut $f_0$ dan faktor kualitas $Q$ terhadap toleransi nilai komponen pasif $R$, $C$, dan penguatan $K$.</p>
  <h4>Poin bahasan</h4><p>Definisi sensitivitas diferensial relatif; sensitivitas ideal pasif $|S_x^{\omega_0}|=0{,}5$; sensitivitas $Q$ terhadap $K$ pada Sallen-Key; toleransi kapasitor film ($\pm 1\%\text{--}5\%$) vs resistor film logam ($\pm 0{,}1\%\text{--}1\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas Bode: $S_x^y = \frac{x}{y}\frac{\partial y}{\partial x}$. Nilai $|S_x^Q| \gg 1$ menandakan rangkaian rentan terhadap osilasi atau pergeseran peaking akibat toleransi komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perubahan kecil: $\frac{\Delta y}{y} \approx \sum_i S_{x_i}^y \frac{\Delta x_i}{x_i}$. Galat kasus terburuk (worst-case): $|\Delta y/y|_{\max} \le \sum_i |S_{x_i}^y| \cdot \text{tol}(x_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada Sallen-Key equal-component ($R_1=R_2=R$, $C_1=C_2=C$) dengan $Q=1/(3-K)$, dipilih $K=2{,}8$ sehingga $Q=5{,}0$. Sensitivitas $S_K^Q = K/(3-K) = 2{,}8/0{,}2 = 14$. Jika $K$ bergeser $+1\%$, maka $Q$ melonjak sekitar $+14\%$ menjadi $5{,}7$. Latihan: Hitung sensitivitas $S_K^Q$ pada $Q=10$ dan tentukan batas toleransi $K$ agar pergeseran $Q$ tidak melebihi $5\%$.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas terbatas pada deviasi linear orde pertama di sekitar titik desain nominal; analisis Monte Carlo penuh ditangani pada simulasi SPICE di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria utama saat memilih antara Sallen-Key (Bab 2), MFB (Bab 3), dan State-Variable/KHN (Bab 4). Sumber: Analog Devices Basic Linear Design Bab 8 (Analog Filters); Sedra, Smith, Chan Carusone, & Gaudet (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitor keramik X7R atau Y5V (perubahan kapasitansi terhadap tegangan DC dan suhu sangat besar) pada jaringan penentu $f_0$ presisi.</p>
  </details>
  <details>
  <summary><h3>D. Skalasi Impedansi, Skalasi Frekuensi, dan Tabel Normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah desain prototipe ternormalisasi ($\omega_0=1\text{ rad/s}$, $R=1\ \Omega$) menjadi nilai komponen nyata di deret standar E24/E96.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan skalasi frekuensi $k_f$ dan skalasi impedansi $k_m$ dari prototipe ternormalisasi ke nilai resistor dan kapasitor praktis.</p>
  <h4>Poin bahasan</h4><p>Faktor skalasi frekuensi $k_f = 2\pi f_c$; faktor skalasi impedansi $k_m$; menjaga rentang resistor pada $1\text{ k}\Omega\text{--}100\text{ k}\Omega$ agar bebas derau termal maupun beban arus op-amp; pemilihan kapasitor standar C0G/NP0 atau polipropilena.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{baru}} = k_m R_{\text{norm}}$ dan $C_{\text{baru}} = C_{\text{norm}}/(k_m k_f)$ dengan satuan $\Omega$ dan F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dipilih kapasitor referensi $C_{\text{pilih}}$ untuk $C_{\text{norm}}=1\text{ F}$, maka $k_m = 1/(k_f C_{\text{pilih}})$ sehingga seluruh resistor dihitung dari $R_i = k_m R_{i,\text{norm}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Prototipe Butterworth orde-2 ($R_1=R_2=1\ \Omega$, $C_1=1{,}4142\text{ F}$, $C_2=0{,}7071\text{ F}$ pada unity-gain Sallen-Key) hendak disetel ke $f_c=1{,}0\text{ kHz}$ dengan $C_2=10\text{ nF}$. Diperoleh $k_f = 6283{,}2\text{ rad/s}$ dan $k_m = 0{,}7071/(6283{,}2\times 10^{-8}) = 11{,}254\text{ k}\Omega$, sehingga $R_1=R_2\approx 11{,}3\text{ k}\Omega$ (E96) dan $C_1=20\text{ nF}$ (dua $10\text{ nF}$ paralel). Latihan: Lakukan skalasi prototipe yang sama ke $f_c=5\text{ kHz}$ menggunakan $C_2=4{,}7\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan ukuran SMD atau derating tegangan kapasitor di atas $100\text{ V}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke prosedur perhitungan nilai komponen Bab 2 sampai Bab 5. Sumber: Analog Devices Basic Linear Design Bab 8 (Analog Filters); Sedra, Smith, Chan Carusone, & Gaudet (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai resistor $R < 500\ \Omega$ yang membebani tahap keluaran op-amp (mis. batas arus TL072) atau $R > 1\text{ M}\Omega$ yang memicu derau Johnson dan galat arus bias.</p>
  </details>
  <details>
  <summary><h3>E. Dampak GBW, Slew Rate, dan Impedansi Keluaran Op-Amp</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi batas praktis rangkaian filter aktif akibat karakteristik non-ideal op-amp nyata (TI TL072, NE5532, OPA2134).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelayakan op-amp untuk spesifikasi filter $(f_0, Q, H_0, V_p)$ berdasarkan Gain-Bandwidth Product (GBW) dan Slew Rate (SR).</p>
  <h4>Poin bahasan</h4><p>Pergeseran $f_0$ dan lonjakan $Q$ akibat kutub dominan op-amp; aturan praktis $\text{GBW} \ge 100 Q f_0$; batas frekuensi daya penuh $f_{p,\max} = \text{SR}/(2\pi V_p)$; fenomena *stopband feedthrough* akibat impedansi keluaran $Z_o$ pada frekuensi tinggi (sesuai TI SLOA024B).</p>
  <h4>Definisi &amp; notasi</h4><p>GBW (Hz) adalah produk penguatan lingkar terbuka dan frekuensi; SR ($\text{V}/\mu\text{s}$) adalah laju perubahan tegangan keluaran maksimum; $V_p$ (V) adalah amplitudo puncak keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat GBW konservatif: $\text{GBW} \ge 20\text{ s.d. }100 \cdot Q \cdot f_0 \cdot |H_0|$. Syarat Slew Rate: $\text{SR} \ge 2\pi f_{\max} V_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk filter audio BPF $f_0=10\text{ kHz}$, $Q=5$, $H_0=1$, dan ayunan keluaran $V_p=10\text{ V}$, dibutuhkan $\text{GBW} \ge 100\times 5\times 10\text{ kHz} = 5{,}0\text{ MHz}$ dan $\text{SR} \ge 2\pi(10^4)(10)=0{,}628\text{ V}/\mu\text{s}$. Op-amp TI NE5532 (GBW $10\text{ MHz}$, SR $9\text{ V}/\mu\text{s}$) dan OPA2134 (GBW $8\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$) memenuhi, sedangkan TL072 standar (GBW $3\text{ MHz}$) kurang ideal untuk margin ketat. Latihan: Evaluasi TL072H (GBW $5{,}25\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$) untuk LPF $f_0=25\text{ kHz}$, $Q=1{,}5$, $V_p=8\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Model loop-gain terperinci untuk kompensasi stabilitas fasa op-amp dibahas mendalam pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang verifikasi komponen aktif pada Bab 2–5 dan Bab 11–18 (osilator). Sumber: Analog Devices Basic Linear Design Bab 8 (Analog Filters); Sedra, Smith, Chan Carusone, & Gaudet (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan *high-frequency feedthrough* pada Sallen-Key LPF: saat penguatan lingkar terbuka op-amp turun di atas $1\text{ MHz}$, impedansi keluaran $Z_o$ naik dan sinyal lolos langsung ke keluaran melalui kapasitor umpan balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Arsitektur Filter Sallen-Key (Voltage-Controlled Voltage Source)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah topologi Sallen-Key LPF dan HPF berujuk langsung pada catatan aplikasi TI SLOA024B, termasuk penyederhanaan rasio komponen, efek non-ideal, dan pemilihan kapasitor.</p>
  <details>
  <summary><h3>A. Penurunan Fungsi Alih Umum Sallen-Key</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $H(s)$ Sallen-Key tergeneralisasi dengan empat impedansi $Z_1, Z_2, Z_3, Z_4$ dan penguatan non-inverting $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih Sallen-Key secara analitis dengan KCL pada simpul masukan non-inverting dan simpul perantara.</p>
  <h4>Poin bahasan</h4><p>Model ideal op-amp non-inverting $K=1+R_4/R_3$; persamaan simpul pada $V_A$ dan $V_+$; substitusi $V_{out}=K V_+$; interpretasi umpan balik positif melalui $Z_3$ di dekat $f_0$ yang menghasilkan peningkatan $Q$.</p>
  <h4>Definisi &amp; notasi</h4><p>$K = 1+R_4/R_3$ (tak berdimensi); $Z_1, Z_2$ impedansi seri; $Z_3$ impedansi umpan balik dari keluaran ke simpul perantara; $Z_4$ impedansi shunt ke ground.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \frac{K Z_3 Z_4}{Z_1 Z_2 + Z_3(Z_1+Z_2) + Z_3 Z_4(1-K) + Z_4(Z_1+Z_2)}$. Untuk LPF ($Z_1=R_1, Z_2=R_2, Z_3=1/(sC_1), Z_4=1/(sC_2)$): $\omega_0 = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}$ dan $\frac{1}{Q} = \sqrt{\frac{R_2 C_2}{R_1 C_1}} + \sqrt{\frac{R_1 C_2}{R_2 C_1}} + (1-K)\sqrt{\frac{R_1 C_1}{R_2 C_2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan $R_1=R_2=10\text{ k}\Omega$, $C_1=C_2=10\text{ nF}$, dan $K=1$ (unity-gain follower), diperoleh $f_0 = 1/(2\pi \times 10^4 \times 10^{-8}) = 1591{,}5\text{ Hz}$ dan $1/Q = 1+1+0 = 2 \Rightarrow Q = 0{,}5$ (critically damped). Latihan: Hitung $f_0$ dan $Q$ jika $R_1=20\text{ k}\Omega$, $R_2=10\text{ k}\Omega$, $C_1=C_2=10\text{ nF}$, dan $K=1$.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan impedansi keluaran op-amp $Z_o = 0$ dan arus bias masukan dapat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi teknik penyederhanaan LPF (Subbab 2.B–2.C) dan dualitas HPF (Subbab 2.D). Sumber: Karki, J. (2002), Analysis of the Sallen-Key Architecture (TI SLOA024B); TI OPA2134 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $Q$ pada topologi unity-gain ($K=1$) dengan mengabaikan suku $(1-K)$ ketika kelak resistor $R_3, R_4$ ditambahkan.</p>
  </details>
  <details>
  <summary><h3>B. Desain Sallen-Key LPF Unity-Gain (Rasio Kapasitor 2:1)</h3></summary>
  <p><strong>Catatan:</strong> Merancang LPF Butterworth, Bessel, dan Chebyshev berimpedansi keluaran rendah tanpa resistor penentu penguatan $R_3/R_4$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Sallen-Key LPF unity-gain ($K=1$) dengan memilih rasio kapasitor $n=C_1/C_2$ dan rasio resistor $m=R_1/R_2$ untuk mencapai target $Q$.</p>
  <h4>Poin bahasan</h4><p>Eliminasi noise dan galat offset resistor $R_3, R_4$ saat $K=1$; rumus rasio $m, n$ dari TI SLOA024B; kondisi keberadaan solusi real $n \ge 4Q^2$; contoh desain Butterworth ($Q=0{,}7071$, $C_1=2C_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_1 = mR$, $R_2 = R$, $C_1 = nC$, $C_2 = C$ (konvensi TI SLOA024B disesuaikan agar $Q = \frac{\sqrt{mn}}{m+1}$ saat $K=1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $K=1$: $f_0 = \frac{1}{2\pi R C \sqrt{mn}}$, $Q = \frac{\sqrt{mn}}{m+1}$. Jika $m=1$ ($R_1=R_2=R$), maka $n = 4Q^2$ dan $R = \frac{1}{2\pi f_0 C \sqrt{n}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Desain LPF Butterworth orde-2 ($Q=0{,}7071$) pada $f_c=2{,}0\text{ kHz}$ dengan $K=1$ dan $R_1=R_2=R$: $n = 4(0{,}7071)^2 = 2{,}0$. Pilih $C_2 = 10\text{ nF}$ sehingga $C_1 = 20\text{ nF}$ (standar $2\times 10\text{ nF}$ paralel). Maka $R = \frac{1}{2\pi(2000)(10^{-8})\sqrt{2}} = 5{,}627\text{ k}\Omega \approx 5{,}62\text{ k}\Omega$ (E96). Latihan: Rancang Bessel orde-2 ($Q=0{,}5774$) pada $f_0=3\text{ kHz}$ dengan $C_2=4{,}7\text{ nF}$ dan $K=1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak efisien untuk $Q > 3$ karena rasio kapasitor $n=4Q^2 > 36$ memperbesar sebaran nilai komponen dan arus pengisian kapasitor.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok dasar anti-aliasing ADC pada antarmuka sensor sebelum tahap pengolahan digital. Sumber: Karki, J. (2002), Analysis of the Sallen-Key Architecture (TI SLOA024B); TI OPA2134 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Membalik posisi $C_1$ (umpan balik ke keluaran) dan $C_2$ (shunt ke ground) sehingga $Q$ turun jauh di bawah target.</p>
  </details>
  <details>
  <summary><h3>C. Desain Sallen-Key LPF Equal-Component dengan Penguatan K</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan logistik komponen ($R_1=R_2=R, C_1=C_2=C$) dengan mengendalikan $Q$ lewat penguatan $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pasangan resistor penguatan $R_3, R_4$ untuk mengontrol $Q$ pada arsitektur Sallen-Key equal-component serta mengevaluasi batas sensitivitasnya.</p>
  <h4>Poin bahasan</h4><p>Persamaan $K = 3 - 1/Q$; keunggulan pengurangan jenis komponen (BOM); trade-off penguatan pita lolos yang terikat dengan $Q$ ($H_0 = K$); risiko osilasi saat $K \ge 3$.</p>
  <h4>Definisi &amp; notasi</h4><p>$K = 1 + R_4/R_3$ pada rentang $1 \le K < 3$; pada $K=3$, kutub berada tepat di sumbu imajiner ($Q\to\infty$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi R C}$, $Q = \frac{1}{3-K}$, $K = 3 - \frac{1}{Q}$, sehingga rasio resistor $\frac{R_4}{R_3} = 2 - \frac{1}{Q}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk Butterworth orde-2 ($Q=0{,}7071$) pada $f_c=1{,}0\text{ kHz}$ dengan $R=15\text{ k}\Omega$, $C = 1/(2\pi\times 1000\times 15000) = 10{,}61\text{ nF}$ (atau pilih $C=10\text{ nF}$, $R=15{,}9\text{ k}\Omega$). Penguatan $K = 3 - \sqrt{2} = 1{,}586$, sehingga $R_4/R_3 = 0{,}586$. Pilih $R_3=10\text{ k}\Omega$ dan $R_4=5{,}90\text{ k}\Omega$ (E96, error $+0{,}7\%$). Latihan: Hitung $K, R_3, R_4$ untuk Chebyshev 1 dB orde-2 ($Q=0{,}9565$).</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan bila dibutuhkan penguatan pita lolos bebas (mis. $H_0=1$ atau $H_0=10$) secara independen dari $Q$.</p>
  <h4>Keterkaitan</h4><p>Konsep kondisi $K=3$ terhubung langsung ke osilator jembatan Wien pada Bab 12. Sumber: Karki, J. (2002), Analysis of the Sallen-Key Architecture (TI SLOA024B); TI OPA2134 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor toleransi $5\%$ pada $R_3/R_4$ saat merancang $Q \ge 5$, sehingga kombinasi deviasi mendorong $K \ge 3$ dan rangkaian berubah menjadi osilator.</p>
  </details>
  <details>
  <summary><h3>D. Dualitas Sallen-Key High-Pass Filter (HPF)</h3></summary>
  <p><strong>Catatan:</strong> Menukar resistor dan kapasitor untuk memperoleh respons high-pass orde-2 sambil memantau beban sumber dan kebocoran frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Sallen-Key HPF dari dualitas LPF dan memverifikasi pengaruh impedansi sumber serta keterbatasan GBW op-amp.</p>
  <h4>Poin bahasan</h4><p>Pertukaran elemen $Z_1=1/(sC_1), Z_2=1/(sC_2), Z_3=R_1, Z_4=R_2$; rumus $f_0$ dan $Q$ untuk HPF; respons high-pass sebenarnya menjadi band-pass pada frekuensi tinggi akibat penurunan open-loop gain $A_{OL}(f)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{HP} = \frac{1}{\sqrt{\frac{R_1 C_1}{R_2 C_2}} + \sqrt{\frac{R_1 C_2}{R_2 C_1}} + (1-K)\sqrt{\frac{R_2 C_2}{R_1 C_1}}}$; pada equal-component ($C_1=C_2=C, R_1=R_2=R$), $Q=1/(3-K)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi\sqrt{R_1 R_2 C_1 C_2}}$; untuk $K=1$ dan $C_1=C_2=C$, pilih $R_2/R_1 = 4Q^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: HPF Butterworth orde-2 ($Q=0{,}7071$) pada $f_c=100\text{ Hz}$ dengan $K=1$ dan $C_1=C_2=100\text{ nF}$ (film polipropilena): $R_2/R_1 = 4(0{,}5) = 2$. Dengan $\sqrt{R_1 R_2} = 1/(2\pi\times 100\times 10^{-7}) = 15{,}915\text{ k}\Omega$, diperoleh $R_1 = 11{,}25\text{ k}\Omega$ ($11{,}3\text{ k}\Omega$ E96) dan $R_2 = 22{,}51\text{ k}\Omega$ ($22{,}6\text{ k}\Omega$ E96). Latihan: Rancang subsonic HPF $f_c=20\text{ Hz}$ menggunakan $C_1=C_2=470\text{ nF}$ dan $K=1$.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok hingga frekuensi beberapa puluh kHz pada op-amp audio standar karena penurunan $A_{OL}(f)$ membatasi pita lolos atas.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan pemblokiran DC (AC coupling) pada preamplifier audio dan sensor getaran piezoelektrik. Sumber: Karki, J. (2002), Analysis of the Sallen-Key Architecture (TI SLOA024B); TI OPA2134 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sumber tegangan dengan impedansi tinggi $R_s \approx 1\text{ k}\Omega$ langsung di depan $C_1$ tanpa buffer, sehingga $f_0$ dan $Q$ melenceng.</p>
  </details>
  <details>
  <summary><h3>E. Efek Non-Ideal, Feedthrough, dan Pemilihan Kapasitor Sallen-Key</h3></summary>
  <p><strong>Catatan:</strong> Membahas keterbatasan praktis Sallen-Key LPF/HPF yang dibuktikan secara laboratorium dalam TI SLOA024B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis *stopband feedthrough* akibat impedansi keluaran $Z_o$ op-amp dan memilih dielektrik kapasitor serta op-amp yang tepat.</p>
  <h4>Poin bahasan</h4><p>Mekanisme kopling langsung lewat $C_1$ saat $Z_o$ naik pada frekuensi tinggi; penambahan resistor seri kecil atau tahap RC pasif pra-filter (1-pole RC) untuk menekan feedthrough; perbandingan dielektrik C0G/NP0, polipropilena (MKP), poliester (MKT) terhadap THD; rekomendasi op-amp FET-input (OPA2134/TL072) untuk meminimalkan offset arus bias.</p>
  <h4>Definisi &amp; notasi</h4><p>Stopband feedthrough: kenaikan kembali magnitudo $|H(j\omega)|$ di pita henti pada frekuensi $f \gg f_0$ ketika $Z_o > 1/(2\pi f C_1)$. Total Harmonic Distortion (THD) akibat non-linearitas dielektrik kapasitor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasi titik belok feedthrough pada Sallen-Key LPF: $f_{\text{belok}} \approx \text{GBW} / |H_0|$ atau saat $|Z_o(j\omega)|$ menyamai impedansi jalur sinyal menuju beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah Sallen-Key LPF $f_c=10\text{ kHz}$ memakai $C_1=20\text{ nF}$ dan op-amp dengan $Z_o$ lingkar terbuka $100\ \Omega$ serta $\text{GBW}=3\text{ MHz}$. Pada $f=1\text{ MHz}$, reaktansi $X_{C1}=1/(2\pi\times 10^6\times 2\times 10^{-8})=7{,}96\ \Omega \ll Z_o$, sehingga sinyal menembus langsung ke keluaran. Menambahkan pra-filter pasif $R_p=1\text{ k}\Omega, C_p=1{,}5\text{ nF}$ ($f_p=106\text{ kHz}$) meredam sinyal $1\text{ MHz}$ sekitar $-19{,}5\text{ dB}$ tambahan. Latihan: Hitung reaktansi $C_1=10\text{ nF}$ pada $f=500\text{ kHz}$ dan bandingkan terhadap $Z_o=50\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi tata letak RF di atas $50\text{ MHz}$ atau penggunaan CFB amplifier seperti THS3001 secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pilihan menuju topologi Multiple Feedback (Bab 3) yang memiliki karakteristik pita henti jauh lebih bersih. Sumber: Karki, J. (2002), Analysis of the Sallen-Key Architecture (TI SLOA024B); TI OPA2134 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk tiga tahap Sallen-Key tanpa pra-filter RC pasif di masukan sistem DAC audio ber-frekuensi tinggi (MHz).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arsitektur Multiple Feedback (MFB) dan Filter Pita Lebar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas topologi Multiple Feedback (Rauch) yang bersifat inverting, tahan terhadap stopband feedthrough, dan unggul untuk penguatan bebas serta desain band-pass.</p>
  <details>
  <summary><h3>A. Struktur dan Fungsi Alih MFB Low-Pass Filter</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi alih inverting MFB LPF dan membandingkan sensitivitas $Q$ terhadap Sallen-Key.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $H(s)$ untuk MFB LPF orde-2 dengan tiga resistor ($R_1, R_2, R_3$) dan dua kapasitor ($C_1, C_2$) serta memetakan parameter $H_0, \omega_0, Q$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan masukan inverting (tegangan common-mode $V_{cm}=0$, distorsi non-linearitas CM hilang); tidak mengalami feedthrough di frekuensi tinggi karena $C_1$ terhubung ke ground; nilai penguatan DC independen $H_0=-R_2/R_1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_0 = -R_2/R_1$ (penguatan DC negatif); $\omega_0 = 1/\sqrt{R_2 R_3 C_1 C_2}$; $C_1$ kapasitor shunt simpul tengah ke ground; $C_2$ kapasitor umpan balik.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H(s) = \frac{-\frac{1}{R_1 R_3 C_1 C_2}}{s^2 + s\frac{1}{C_1}\left(\frac{1}{R_1}+\frac{1}{R_2}+\frac{1}{R_3}\right) + \frac{1}{R_2 R_3 C_1 C_2}}$. Syarat eksistensi nilai resistor real: $\frac{C_1}{C_2} \ge 4Q^2(1+|H_0|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Desain MFB LPF Butterworth ($Q=0{,}7071$) pada $f_c=1\text{ kHz}$ dengan $|H_0|=1$. Rasio minimum $C_1/C_2 \ge 4(0{,}5)(2) = 4$. Pilih $C_2=10\text{ nF}$ dan $C_1=47\text{ nF}$. Menggunakan persamaan kuadratik koefisien $R_1, R_2, R_3$ standar (TI SLOA049B), diperoleh $R_2 \approx 6{,}6\text{ k}\Omega$, $R_1=R_2=6{,}6\text{ k}\Omega$, dan $R_3\approx 8{,}16\text{ k}\Omega$. Latihan: Hitung batas rasio minimum $C_1/C_2$ untuk MFB LPF dengan $|H_0|=4$ dan $Q=1{,}2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk nilai $Q$ rendah hingga menengah ($Q \le 10$); pada $Q$ tinggi, sebaran rasio kapasitor menjadi terlalu lebar.</p>
  <h4>Keterkaitan</h4><p>Alternatif utama bagi Sallen-Key LPF (Bab 2) ketika spesifikasi mensyaratkan penolakan EMI frekuensi tinggi dan penguatan $|H_0|>1$. Sumber: Mancini, R. (2002), Op Amps for Everyone Bab 16 (TI SLOA049B); Zumbahlen, H. (2008), Analog Devices MT-209.</p>
  <h4>Kesalahan umum</h4><p>Memilih $C_1/C_2 < 4Q^2(1+|H_0|)$ yang menghasilkan akar diskriminan negatif saat menghitung nilai resistor.</p>
  </details>
  <details>
  <summary><h3>B. MFB High-Pass Filter dan Batas Impedansi Masukan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis konfigurasi dualitas MFB HPF beserta trade-off kapasitansi masukan dan derau arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang MFB HPF orde-2 dan menentukan impedansi masukan efektif $Z_{in}(s)$ pada pita lolos.</p>
  <h4>Poin bahasan</h4><p>Dualitas elemen ($C_1, C_2, C_3$ menggantikan $R_1, R_2, R_3$); penguatan pita lolos $H_0=-C_1/C_3$; masalah tiga kapasitor yang memerlukan toleransi ketat; impedansi masukan yang turun pada frekuensi tinggi sebesar $1/(j\omega C_1)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_0 = -C_1/C_3$; $\omega_0 = 1/\sqrt{R_1 R_2 C_2 C_3}$; $Q = \frac{\sqrt{R_2/R_1}}{\frac{C_1+C_2+C_3}{\sqrt{C_2 C_3}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk penyederhanaan $C_1=C_2=C_3=C$ ($|H_0|=1$): $R_1 = \frac{1}{6\pi Q f_0 C}$ dan $R_2 = \frac{3Q}{2\pi f_0 C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: MFB HPF Butterworth ($Q=0{,}7071$) pada $f_c=500\text{ Hz}$ dengan $C_1=C_2=C_3=22\text{ nF}$ memberi $R_1 = 1/(6\pi\times 0{,}7071\times 500\times 22\times 10^{-9}) = 6{,}82\text{ k}\Omega$ ($6{,}81\text{ k}\Omega$ E96) dan $R_2 = 3(0{,}7071)/(2\pi\times 500\times 22\times 10^{-9}) = 30{,}69\text{ k}\Omega$ ($30{,}9\text{ k}\Omega$ E96). Latihan: Hitung $R_1$ dan $R_2$ untuk $f_c=1\text{ kHz}$ dengan $C=10\text{ nF}$ dan $Q=0{,}7071$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk aplikasi $Q > 5$ karena sebaran rasio $R_2/R_1 = 9Q^2$ memicu $R_2$ terlalu besar atau $R_1$ terlalu kecil.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan prafilter pembuang DC pada jalur mikrofon dan instrumentasi getaran. Sumber: Mancini, R. (2002), Op Amps for Everyone Bab 16 (TI SLOA049B); Zumbahlen, H. (2008), Analog Devices MT-209.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sumber berimpedansi tinggi tanpa buffer karena impedansi masukan MFB HPF bersifat kapasitif.</p>
  </details>
  <details>
  <summary><h3>C. MFB Band-Pass Filter (Satu Op-Amp)</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter band-pass sempit hingga sedang menggunakan satu op-amp dan mengevaluasi syarat GBW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung komponen MFB BPF ($R_1, R_2, R_3, C_1, C_2$) untuk frekuensi tengah $f_0$, lebar pita $\text{BW}$, dan penguatan puncak $H_0$.</p>
  <h4>Poin bahasan</h4><p>Persamaan desain dengan kapasitor sama $C_1=C_2=C$; hubungan $Q=f_0/\text{BW}$; batas maksimum penguatan $|H_0| < 2Q^2$ agar $R_2 > 0$; evaluasi batas GBW op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandwidth $\text{BW} = f_H - f_L = f_0/Q$; frekuensi tengah geometris $f_0 = \sqrt{f_L f_H}$; penguatan tengah $H_0 = -R_3/(2R_1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C_1=C_2=C$: $R_1 = \frac{Q}{|H_0|\omega_0 C}$, $R_2 = \frac{Q}{(2Q^2 - |H_0|)\omega_0 C}$, $R_3 = \frac{2Q}{\omega_0 C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: MFB BPF dengan $f_0=1{,}0\text{ kHz}$, $Q=5$ ($\text{BW}=200\text{ Hz}$), $|H_0|=4$ ($12\text{ dB}$), dan $C=10\text{ nF}$ ($\omega_0 C = 6{,}283\times 10^{-5}\text{ S}$): $R_1 = 5/(4\times 6{,}283\times 10^{-5}) = 19{,}89\text{ k}\Omega$, $R_2 = 5/((50-4)\times 6{,}283\times 10^{-5}) = 1{,}73\text{ k}\Omega$, $R_3 = 10/(6{,}283\times 10^{-5}) = 159{,}15\text{ k}\Omega$. Latihan: Hitung $R_1, R_2, R_3$ untuk $f_0=2\text{ kHz}$, $Q=4$, $|H_0|=2$, $C=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Praktis digunakan hingga $Q \approx 10$; di atas itu gunakan DABP (Subbab 3.E) atau State-Variable (Bab 4).</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pendahulu bagi filter audio equalizer dan detektor nada (*tone decoder*). Sumber: Mancini, R. (2002), Op Amps for Everyone Bab 16 (TI SLOA049B); Zumbahlen, H. (2008), Analog Devices MT-209.</p>
  <h4>Kesalahan umum</h4><p>Memasang $|H_0| \ge 2Q^2$ yang menyebabkan penyebut $R_2$ bernilai nol atau negatif.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas dan Derau Termal pada Topologi MFB</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa derau dan stabilitas suhu MFB terhadap Sallen-Key pada frekuensi audio dan instrumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat derau tegangan keluaran yang disumbangkan oleh $R_1, R_2, R_3$ serta derau tegangan op-amp pada MFB LPF.</p>
  <h4>Poin bahasan</h4><p>Noise gain MFB yang naik di dekat $f_0$; perbandingan rapat derau NE5532 ($5\text{ nV}/\sqrt{\text{Hz}}$) vs TL072 ($37\text{ nV}/\sqrt{\text{Hz}}$); kontribusi derau resistor $e_R = \sqrt{4k_B T R}$; sensitivitas pasif $S_x^Q \le 0{,}5$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat derau termal Johnson-Nyquist $e_n = \sqrt{4k_B T R}$ ($\text{nV}/\sqrt{\text{Hz}}$) dengan $k_B=1{,}38\times 10^{-23}\text{ J/K}$ dan $T=300\text{ K}$ ($4k_B T = 1{,}656\times 10^{-20}\text{ J}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $R=10\text{ k}\Omega$ pada $300\text{ K}$: $e_R = \sqrt{1{,}656\times 10^{-20}\times 10^4} = 12{,}87\text{ nV}/\sqrt{\text{Hz}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f=1\text{ kHz}$, jika resistor $R_1=10\text{ k}\Omega$ dipasang di depan NE5532 ($5\text{ nV}/\sqrt{\text{Hz}}$), total derau masukan didominasi resistor: $\sqrt{12{,}87^2 + 5^2} = 13{,}81\text{ nV}/\sqrt{\text{Hz}}$. Jika dipakai OPA2134 ($8\text{ nV}/\sqrt{\text{Hz}}$), total menjadi $15{,}15\text{ nV}/\sqrt{\text{Hz}}$. Latihan: Hitung total derau masukan bila $R_1$ diturunkan menjadi $1\text{ k}\Omega$ dengan NE5532.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup derau $1/f$ (flicker) di bawah $100\text{ Hz}$ atau derau arus masukan pada sumber impedansi $>100\text{ k}\Omega$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke optimasi derau pada Buku 15 (Derau Fisika pada Rangkaian Analog). Sumber: Mancini, R. (2002), Op Amps for Everyone Bab 16 (TI SLOA049B); Zumbahlen, H. (2008), Analog Devices MT-209.</p>
  <h4>Kesalahan umum</h4><p>Memilih op-amp ultra-low-noise ($<2\text{ nV}/\sqrt{\text{Hz}}$) tetapi tetap memakai resistor $100\text{ k}\Omega$ yang menyumbang derau $40{,}7\text{ nV}/\sqrt{\text{Hz}}$.</p>
  </details>
  <details>
  <summary><h3>E. Dual Amplifier Band-Pass Filter (DABP) untuk Q Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan arsitektur DABP dari Analog Devices MT-209 untuk penyetelan $f_0$ dan $Q$ independen dengan dua op-amp serasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter band-pass ber-faktor kualitas tinggi ($Q=10\text{--}50$) menggunakan topologi DABP dengan penyetelan $f_0$ dan $Q$ yang terpisah.</p>
  <h4>Poin bahasan</h4><p>Skema DABP berbasis dua op-amp (ideal dalam kemasan ganda seperti OPA2134 atau NE5532); penguatan resonansi tetap $H_0=2$ (dapat diturunkan lewat pembagi tegangan $R_{1A}, R_{1B}$); penyetelan $f_0$ dengan $R_2$ dan $Q$ dengan $R_1$; sensitivitas rendah terhadap GBW jika kedua op-amp cocok (matched).</p>
  <h4>Definisi &amp; notasi</h4><p>DABP: topologi biquad dua op-amp dengan $R_3=R_4=R_5=R$ (umumnya $10\text{ k}\Omega$), dua kapasitor sama $C_1=C_2=C$, penguatan puncak $H_0=2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuai Analog Devices MT-209: $f_0 = \frac{1}{2\pi R_2 C}$ (jika $R_3=R_4=R_5=R$) dan $R_1 = Q R_2$. Untuk menurunkan penguatan puncak menjadi $H_0 < 2$, pecah $R_1$ menjadi $R_{1A}=\frac{2}{H_0}R_1$ dan $R_{1B}=\frac{2}{2-H_0}R_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang DABP pada $f_0=1{,}0\text{ kHz}$ dengan $Q=20$ ($\text{BW}=50\text{ Hz}$) dan $C=10\text{ nF}$. Diperoleh $R_2 = 1/(2\pi\times 1000\times 10^{-8}) = 15{,}915\text{ k}\Omega$ ($15{,}8\text{ k}\Omega$ E96), $R_3=R_4=R_5=10\text{ k}\Omega$, dan $R_1 = 20\times 15{,}8\text{ k}\Omega = 316\text{ k}\Omega$. Latihan: Tentukan nilai pembagi $R_{1A}$ dan $R_{1B}$ jika diinginkan penguatan puncak $H_0=1$ ($0\text{ dB}$).</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi resonansi tinggi, ketidaksesuaian GBW antar-op-amp dari paket berbeda dapat menggeser $Q$ secara drastis.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju arsitektur State-Variable dan Tow-Thomas Biquad di Bab 4. Sumber: Mancini, R. (2002), Op Amps for Everyone Bab 16 (TI SLOA049B); Zumbahlen, H. (2008), Analog Devices MT-209.</p>
  <h4>Kesalahan umum</h4><p>Memakai dua op-amp tunggal yang berbeda tipe (mis. TL071 dan NE5534) alih-alih satu paket ganda (dual op-amp).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Filter State-Variable (KHN), Tow-Thomas Biquad, dan All-Pass</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah arsitektur multi-op-amp yang menyediakan keluaran LPF, HPF, dan BPF secara simultan dengan kontrol independen atas $f_0$, $Q$, dan penguatan.</p>
  <details>
  <summary><h3>A. Arsitektur State-Variable (Kerwin-Huelsman-Newcomb / KHN)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan blok integrator kaskade dan pengurang penjumlah yang menghasilkan tiga fungsi filter serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ketiga fungsi alih ($V_{HP}, V_{BP}, V_{LP}$) pada topologi State-Variable tiga op-amp serta menyetel $f_0$ dan $Q$ tanpa saling memengaruhi.</p>
  <h4>Poin bahasan</h4><p>Struktur satu summing amplifier diikuti dua integrator inverting; sifat tuning ortogonal ($f_0$ lewat $R$ integrator, $Q$ lewat rasio $R_Q/R_f$); sensitivitas sangat rendah $S_x^Q \le 1$ bahkan untuk $Q=50$; keluaran keempat (Notch) dengan menambahkan op-amp keempat.</p>
  <h4>Definisi &amp; notasi</h4><p>Integrator: $V_{out}/V_{in} = -1/(sRC)$. Pada KHN standar dengan $R_{int1}=R_{int2}=R$ dan $C_1=C_2=C$, $\omega_0 = 1/(RC)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{V_{HP}}{V_{in}} = \frac{s^2}{D(s)}$, $\frac{V_{BP}}{V_{in}} = \frac{-s\omega_0}{D(s)}$, $\frac{V_{LP}}{V_{in}} = \frac{\omega_0^2}{D(s)}$ dengan $D(s) = s^2 + \frac{\omega_0}{Q}s + \omega_0^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang KHN pada $f_0=1{,}0\text{ kHz}$ dengan $Q=10$ dan $C=10\text{ nF}$. Kedua resistor integrator bernilai $R = 1/(2\pi\times 1000\times 10^{-8}) = 15{,}9\text{ k}\Omega$. Dengan resistor penjumlah $R_1=R_2=R_3=10\text{ k}\Omega$, penguatan loop redaman disetel oleh $R_Q = (3Q-1)\times 10\text{ k}\Omega$ atau $R_4/R_5 = (1/2)\times\dots$ (pada konfigurasi standar KHN $Q = \frac{1}{3}(1+R_4/R_5) \Rightarrow R_4/R_5 = 29$, mis. $R_5=10\text{ k}\Omega, R_4=290\text{ k}\Omega$). Latihan: Hitung ulang $R_4$ untuk $Q=5$ dan $Q=20$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan 3–4 op-amp per orde-2 sehingga konsumsi daya dan luas PCB lebih tinggi daripada Sallen-Key/MFB.</p>
  <h4>Keterkaitan</h4><p>Menjadi arsitektur favorit untuk generator fungsi analog dan equalizer parametrik studio (terhubung ke osilator kuadratur Bab 13). Sumber: Analog Devices Basic Linear Design Bab 8; Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran integrator pertama ke masukan negatif penjumlah alih-alih masukan positif, sehingga umpan balik menjadi tidak stabil.</p>
  </details>
  <details>
  <summary><h3>B. Tow-Thomas Biquad untuk Equalizer dan Instrumentasi</h3></summary>
  <p><strong>Catatan:</strong> Mengulas biquad tiga op-amp berimpedansi keluaran rendah dengan kendali penguatan BP/LP yang sangat bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Tow-Thomas biquad untuk respons LPF atau BPF serta memanfaatkan resistor tuning $R_Q$ terpisah.</p>
  <h4>Poin bahasan</h4><p>Perbedaan Tow-Thomas dibanding KHN (tanpa keluaran HPF, tetapi semua simpul masukan op-amp berstatus virtual ground sehingga bebas distorsi common-mode); sensitivitas pasif minimal; kemudahan konversi ke biquad digital/switched-capacitor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga tahap: integrator teredam (damped integrator), integrator ideal, dan inverter unity-gain ($-1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\omega_0 = \frac{1}{RC}$, $Q = \frac{R_Q}{R}$, $|H_{BP}(j\omega_0)| = \frac{R_Q}{R_g}$, $|H_{LP}(0)| = \frac{R}{R_g}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Tow-Thomas BPF pada $f_0=5{,}0\text{ kHz}$, $Q=8$, $|H_{BP}|=2$, dan $C=3{,}3\text{ nF}$. Diperoleh $R = 1/(2\pi\times 5000\times 3{,}3\times 10^{-9}) = 9{,}65\text{ k}\Omega$ ($9{,}76\text{ k}\Omega$ E96), $R_Q = 8R = 78{,}1\text{ k}\Omega$ ($78{,}7\text{ k}\Omega$ E96), dan $R_g = R_Q/2 = 39{,}3\text{ k}\Omega$ ($39{,}2\text{ k}\Omega$ E96). Latihan: Tentukan nilai $R_Q$ dan $R_g$ baru jika diinginkan $Q=15$ dan $|H_{LP}(0)|=1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghasilkan keluaran high-pass secara langsung tanpa menambahkan resistor feed-forward tambahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi pilihan utama di antara biquad untuk sistem audio profesional karena distorsi common-mode nol. Sumber: Analog Devices Basic Linear Design Bab 8; Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai toleransi kapasitor berbeda pada kedua integrator yang menyebabkan pergeseran $\omega_0$ tak simetris.</p>
  </details>
  <details>
  <summary><h3>C. Efek Q-Enhancement akibat Pergeseran Fasa Integrator</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi lonjakan $Q$ aktual (Q-enhancement) akibat keterbatasan GBW op-amp pada integrator frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor koreksi $Q_{\text{aktual}}$ akibat keterlambatan fasa integrator dan merancang kompensasi kapasitor lead kecil.</p>
  <h4>Poin bahasan</h4><p>Penyebab fasa berlebih $\Delta\phi \approx 2\omega_0/\text{GBW}$ pada loop dua integrator; rumus $Q_{\text{aktual}} = Q/(1 - 4Q f_0/\text{GBW})$; teknik kompensasi *active compensation* atau kapasitor kecil $C_c$ paralel dengan resistor inverter.</p>
  <h4>Definisi &amp; notasi</h4><p>Q-enhancement: kenaikan $Q$ efektif di atas nilai desain teoretis karena fasa loop mendekati $180^\circ$ lebih cepat dari model ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q_{\text{aktual}} \approx \frac{Q}{1 - \frac{4Q f_0}{\text{GBW}}}$. Jika $\frac{4Q f_0}{\text{GBW}} \ge 1$, filter biquad berosilasi mandiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tow-Thomas biquad dirancang pada $f_0=20\text{ kHz}$ dan $Q=10$ memakai TL072 ($\text{GBW}=3\text{ MHz}$). Faktor $\frac{4\times 10\times 20000}{3\times 10^6} = 0{,}267$, sehingga $Q_{\text{aktual}} = 10/(1-0{,}267) = 13{,}64$ ($+36{,}4\%$ meleset!). Mengganti dengan OPA2134 ($\text{GBW}=8\text{ MHz}$) menurunkan galat menjadi $Q_{\text{aktual}} = 11{,}11$ ($+11{,}1\%$). Latihan: Hitung $Q_{\text{aktual}}$ bila dipakai NE5532 ($\text{GBW}=10\text{ MHz}$) pada spesifikasi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan orde pertama valid selama $f_0 \ll \text{GBW}$ dan beban kapasitif keluaran kecil.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik margin fasa dan stabilitas lingkar pada Buku 13. Sumber: Analog Devices Basic Linear Design Bab 8; Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Membuat desain biquad $Q=20$ pada $f_0=50\text{ kHz}$ dengan op-amp umum tanpa menghitung ulang rasio $4Qf_0/\text{GBW}$.</p>
  </details>
  <details>
  <summary><h3>D. Filter All-Pass Orde-1 dan Orde-2 (Penggeser Fasa & Delay)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan rangkaian all-pass bermagnitudo datar ($|H(j\omega)|=1$) untuk penyetaraan fasa dan penundaan grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter all-pass orde-1 dan orde-2 untuk menghasilkan geseran fasa $-90^\circ$ atau $-180^\circ$ pada frekuensi target tanpa mengubah amplitudo.</p>
  <h4>Poin bahasan</h4><p>Pole-zero simetris cermin terhadap sumbu imajiner; geseran fasa orde-1 ($0^\circ \to -180^\circ$); aplikasi *phase equalizer* (koreksi fasa crossover speaker dan kabel telepon) serta *Hilbert transform* audio $90^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Filter all-pass ideal memiliki $|H(j\omega)|=1$ untuk seluruh $\omega$; fungsi alih orde-1: $H(s)=\frac{1-sRC}{1+sRC}$ atau $\frac{sRC-1}{sRC+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk all-pass orde-1: $\phi(\omega) = -2\arctan(\omega RC)$, bernilai tepat $-90^\circ$ saat $\omega = 1/(RC)$, dan group delay $\tau_g(\omega) = \frac{2RC}{1+(\omega RC)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diinginkan penggeser fasa $-90^\circ$ tepat pada $f=1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$. Diperoleh $R = 1/(2\pi\times 1000\times 10^{-8}) = 15{,}9\text{ k}\Omega$. Dengan resistor penyeimbang $R_a=R_b=10\text{ k}\Omega$, magnitudo terukur $1{,}00$ ($0\text{ dB}$) dan group delay pada $1\text{ kHz}$ adalah $\tau_g = 2(159\,\mu\text{s})/2 = 159\,\mu\text{s}$. Latihan: Hitung fasa dan $\tau_g$ pada $f=500\text{ Hz}$ dan $f=2\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi mendekati GBW op-amp, magnitudo mulai turun sehingga asumsi datar tidak lagi berlaku.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan *phase-shift oscillator* Bab 13 dan jaringan koreksi fasa sinyal kuadratur. Sumber: Analog Devices Basic Linear Design Bab 8; Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor penyeimbang $R_a \ne R_b$ sehingga magnitudo pita rendah dan pita tinggi menjadi tidak sama.</p>
  </details>
  <details>
  <summary><h3>E. Penjumlahan State-Variable untuk Notch dan Elliptic Biquad</h3></summary>
  <p><strong>Catatan:</strong> Membentuk nol transmisi di sumbu imajiner untuk penolakan frekuensi mengganggu secara sangat tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter notch dan biquad eliptik (low-pass notch / high-pass notch) dengan menjumlahkan keluaran LPF dan HPF dari State-Variable.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembatalan fasa $180^\circ$ antara LPF dan HPF pada $\omega_0$; rumus lokasi nol transmisi $\omega_z$ terhadap $\omega_0$; keunggulan kedalaman notch $>40\text{ dB}$ bila memakai resistor toleransi $0{,}1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Low-pass notch ($\omega_z > \omega_0$): redaman tinggi di pita henti atas; High-pass notch ($\omega_z < \omega_0$): redaman tajam di pita henti bawah; Notch simetris ($\omega_z = \omega_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$V_{out} = -R_f\left(\frac{V_{LP}}{R_{LP}} + \frac{V_{HP}}{R_{HP}}\right) \Rightarrow \omega_z = \omega_0 \sqrt{\frac{R_{HP}}{R_{LP}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diinginkan filter notch $50\text{ Hz}$ (penolak dengung jala-jala listrik) dengan $Q=10$ ($\text{BW}=5\text{ Hz}$). Dari KHN $f_0=50\text{ Hz}$, dipilih $R_{LP}=R_{HP}=10\text{ k}\Omega$ ($\omega_z=\omega_0$). Jika dipakai resistor $1\%$, ketidaksesuaian $R_{LP}/R_{HP}$ sebesar $2\%$ membatasi kedalaman notch sekitar $-40\text{ dB}$ alih-alih tak hingga. Latihan: Tentukan rasio $R_{HP}/R_{LP}$ untuk menempatkan nol transmisi di $f_z=100\text{ Hz}$ pada $f_0=50\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup filter notch pasif Twin-T yang dibahas terpisah di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penekanan dengung $50/60\text{ Hz}$ pada antarmuka biomedis (Buku 14) dan Bab 6. Sumber: Analog Devices Basic Linear Design Bab 8; Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor toleransi $5\%$ pada penggabung $V_{LP}$ dan $V_{HP}$ yang membuat nol transmisi bergeser keluar dari $50\text{ Hz}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Desain Filter Orde Tinggi, Kaskade Biquad, dan Transien</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu sintesis filter orde-3 hingga orde-8 dengan mengkaskadekan tahap orde-1 dan orde-2 secara optimal demi dinamika sinyal dan kestabilan.</p>
  <details>
  <summary><h3>A. Faktorisasi Polinomial dan Strategi Pemasangan Pole-Zero</h3></summary>
  <p><strong>Catatan:</strong> Memecah fungsi alih orde tinggi menjadi produk biquad serta menentukan urutan kaskade berdasarkan nilai $Q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan polinomial Butterworth/Chebyshev orde-4 dan orde-6 menjadi tahap orde-2 serta mengurutkan tahap dari $Q$ rendah ke $Q$ tinggi.</p>
  <h4>Poin bahasan</h4><p>Tabel faktor $Q$ Butterworth (orde 4: $0{,}5412$ dan $1{,}3066$; orde 6: $0{,}5176, 0{,}7071, 1{,}9319$); alasan menempatkan tahap $Q$ rendah di depan (mencegah saturasi/kliping di simpul antara oleh sinyal out-of-band); alasan menaruh tahap $Q$ tinggi di belakang (atau sebaliknya untuk optimasi SNR noise-floor).</p>
  <h4>Definisi &amp; notasi</h4><p>Dynamic range optimization: urutan kaskade yang memaksimalkan ayunan tegangan tanpa kliping sekaligus meminimalkan derau terintegrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Orde-4 Butterworth: $D_4(s) = (s^2 + 0{,}7654 s + 1)(s^2 + 1{,}8478 s + 1)$ dengan $Q_1 = 1/1{,}8478 = 0{,}5412$ dan $Q_2 = 1/0{,}7654 = 1{,}3066$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada LPF Butterworth orde-4 ($f_c=1\text{ kHz}$), tahap 1 disetel $Q_1=0{,}5412$ (peaking $0\text{ dB}$, bebas kliping) dan tahap 2 disetel $Q_2=1{,}3066$ (peaking $+2{,}7\text{ dB}$). Jika tahap 2 ditaruh di depan, sinyal $1\text{ kHz}$ sebesar $8\text{ V}_p$ akan teramplifikasi menjadi $10{,}9\text{ V}_p$ dan memicu kliping pada catu $\pm 10\text{ V}$. Latihan: Tentukan ketiga nilai $Q$ untuk Butterworth orde-6 dan susun urutan kaskadenya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sintesis filter tangga LC (ladder) berujung resistif ganda.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan tabel aproksimasi Bab 1 ke implementasi multi-tahap di Bab 2–4. Sumber: Analog Devices Basic Linear Design Bab 8; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Membuat LPF orde-4 dengan mengkaskadekan dua filter Butterworth orde-2 identik ($Q=0{,}7071$), yang menghasilkan respons Linkwitz-Riley ($-6\text{ dB}$ di $f_c$) bukan Butterworth ($-3\text{ dB}$).</p>
  </details>
  <details>
  <summary><h3>B. Orde Ganjil: Kombinasi Tahap Orde-1 Pasif/Aktif dan Biquad</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter orde-3 dan orde-5 dengan menggabungkan kutub real tunggal dan biquad kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter Butterworth orde-3 ($f_c=1\text{ kHz}$) dengan mengombinasikan satu kutub real ($Q\text{ tak terdefinisi}$) dan satu tahap Sallen-Key ($Q=1{,}0$).</p>
  <h4>Poin bahasan</h4><p>Posisi kutub real tunggal pada $s = -\omega_c$; kombinasi RC pasif terbuffer vs op-amp inverting orde-1; penempatan tahap orde-1 di depan biquad untuk menekan RFI frekuensi tinggi sebelum memasuki op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde-3 Butterworth: $D_3(s) = (s+1)(s^2+s+1)$ dengan $f_0 = f_c$ untuk kedua tahap dan $Q=1{,}0$ untuk tahap orde-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap 1 (RC pasif): $R_p C_p = 1/(2\pi f_c)$. Tahap 2 (Sallen-Key $K=1$): $n = 4Q^2 = 4$ ($C_1=4C_2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Butterworth orde-3 pada $f_c=1{,}0\text{ kHz}$: Tahap 1 RC pasif $R_p=15{,}9\text{ k}\Omega$, $C_p=10\text{ nF}$ diikuti buffer; Tahap 2 Sallen-Key $K=1$ dengan $C_2=10\text{ nF}$, $C_1=40\text{ nF}$ ($39\text{ nF}$ E24), $R_1=R_2=7{,}96\text{ k}\Omega$ ($7{,}87\text{ k}\Omega$ E96). Latihan: Verifikasi impedansi keluaran tahap 1 terhadap impedansi masukan tahap 2 jika buffer dihilangkan.</p>
  <h4>Batas Cakupan</h4><p>Jika buffer antara RC pasif dan Sallen-Key dihilangkan, wajib dihitung ulang sebagai jaringan orde-3 terkopel (bukan faktorisasi bebas).</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi paling hemat biaya untuk anti-aliasing ADC 12–16 bit. Sumber: Analog Devices Basic Linear Design Bab 8; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan RC pasif $R_p=15{,}9\text{ k}\Omega$ langsung ke Sallen-Key $R_1=7{,}96\text{ k}\Omega$ tanpa buffer sehingga terjadi pembebanan berat.</p>
  </details>
  <details>
  <summary><h3>C. Crossover Audio Linkwitz-Riley (LR2 & LR4)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan filter crossover pembagi frekuensi speaker yang menghasilkan penjumlahan magnitudo datar $0\text{ dB}$ dan fasa serasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang crossover aktif Linkwitz-Riley orde-4 (LR4, $24\text{ dB/okt}$) untuk jalur woofer dan tweeter pada $f_x=2{,}5\text{ kHz}$.</p>
  <h4>Poin bahasan</h4><p>Pengertian LR4 sebagai kaskade dua Butterworth orde-2 ($Q=0{,}7071$); redaman $-6\text{ dB}$ tepat pada $f_x$; perbedaan fasa $360^\circ$ (se-fasa penuh) antara LPF dan HPF sehingga tidak timbul cekungan amplitudo (dip) saat dijumlahkan secara akustik; perbandingan terhadap LR2 ($180^\circ$, perlu balik polaritas tweeter).</p>
  <h4>Definisi &amp; notasi</h4><p>LR4: $H_{LP,LR4}(s) = [H_{LP,BW2}(s)]^2$, sehingga $|H_{LP}(j\omega_x)| = |H_{HP}(j\omega_x)| = 0{,}5$ ($-6\text{ dB}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f_x=2{,}5\text{ kHz}$: dua tahap identik Sallen-Key $K=1$ ($Q=0{,}7071$, $C_1=2C_2$) disetel ke $f_0=f_x$ untuk LPF, dan dua tahap HPF identik untuk jalur tweeter.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f_x=2{,}5\text{ kHz}$ dengan $C_2=10\text{ nF}$ dan $C_1=20\text{ nF}$ (LPF), resistor adalah $R = 1/(2\pi\times 2500\times 10^{-8}\sqrt{2}) = 4{,}50\text{ k}\Omega$ ($4{,}53\text{ k}\Omega$ E96). Untuk jalur HPF dengan $C=10\text{ nF}$, $R_1=4{,}50\text{ k}\Omega$ dan $R_2=9{,}00\text{ k}\Omega$ ($9{,}09\text{ k}\Omega$ E96). Latihan: Hitung komponen crossover LR4 untuk $f_x=1{,}8\text{ kHz}$ menggunakan $C=15\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup koreksi waktu tunda akustik (time alignment) antar-posisi driver speaker.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan penguat daya audio kelas AB/D pada Buku 11. Sumber: Analog Devices Basic Linear Design Bab 8; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan LPF dan HPF Butterworth orde-3 secara paralel dengan polaritas sama tanpa memverifikasi respon sumbu tengah yang bisa membentuk puncak $+3\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>D. Respons Langkah, Overshoot, dan Waktu Menetap (Settling Time)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi perilaku domain waktu filter saat menerima sinyal pulsa, gelombang kotak, atau keluaran multiplexed ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan overshoot persen ($\%OS$) dan waktu menetap $1\%$ antara aproksimasi Bessel, Butterworth, dan Chebyshev pada orde-2 dan orde-4.</p>
  <h4>Poin bahasan</h4><p>Hubungan $Q$ dengan overshoot; nilai teoretis orde-2 ($\%OS = 4{,}3\%$ untuk Butterworth, $0{,}4\%$ untuk Bessel, $>10\%$ untuk Chebyshev 1 dB); fenomena *ringing* pada sinyal radar dan ultrasonik.</p>
  <h4>Definisi &amp; notasi</h4><p>Overshoot $\%OS = 100 \cdot \exp\left(-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}\right)$ dengan $\zeta = 1/(2Q)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi osilasi teredam: $\omega_d = \omega_0\sqrt{1-\zeta^2}$; waktu puncak $t_p = \pi/\omega_d$; estimasi settling time $2\%$: $t_s \approx 4/(\zeta\omega_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk Butterworth orde-2 ($Q=0{,}7071 \Rightarrow \zeta=0{,}7071$) pada $f_0=1\text{ kHz}$ ($\omega_0=6283\text{ rad/s}$): $\%OS = 100\exp(-\pi\times 0{,}7071/0{,}7071) = 4{,}32\%$, $t_p = \pi/(6283\times 0{,}7071) = 0{,}707\text{ ms}$, dan $t_s(2\%) \approx 0{,}90\text{ ms}$. Latihan: Hitung $\%OS$ dan $t_s(2\%)$ untuk Chebyshev dengan $Q=1{,}30$ pada $f_0=1\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksponensial analitis berlaku eksak untuk orde-2; untuk orde $\ge 4$ diverifikasi menggunakan simulasi <code>.tran</code> SPICE (Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menentukan pemilihan tipe filter pada Bab 7 (anti-aliasing ADC). Sumber: Analog Devices Basic Linear Design Bab 8; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memilih Chebyshev ber-orde tinggi untuk menyaring pulsa enkoder atau step sensor beban yang membutuhkan waktu menetap cepat tanpa ringing.</p>
  </details>
  <details>
  <summary><h3>E. Topologi Filter Catu Tunggal (Single-Supply) dan Virtual Ground</h3></summary>
  <p><strong>Catatan:</strong> Mengadaptasi desain filter aktif dua catu ($\pm 15\text{ V}$) menjadi operasi catu tunggal ($3{,}3\text{ V}/5\text{ V}/12\text{ V}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian pembangkit virtual ground ($V_{CC}/2$) berimpedansi rendah dan kopling AC yang tepat untuk filter catu tunggal.</p>
  <h4>Poin bahasan</h4><p>Pembagi tegangan $R-R$ dengan kapasitor bypass besar vs buffer op-amp; pemilihan op-amp rail-to-rail I/O (RRIO) pada catu $3{,}3\text{ V}/5\text{ V}$; perhitungan kapasitor kopling masukan $C_{in}$ agar tidak mengganggu $f_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Virtual ground $V_{ref} = V_{CC}/2$ (DC) yang bertindak sebagai acuan AC ($0\text{ V}$ sinyal) untuk semua titik ground jaringan filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembagi $R_a=R_b=10\text{ k}\Omega$ dengan kapasitor bypass $C_b$: $f_{ref} = \frac{1}{2\pi (R_a\parallel R_b) C_b}$. Jika dibuffer op-amp, impedansi AC turun ke orde miliohm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Filter audio catu tunggal $12\text{ V}$ membutuhkan $V_{ref}=6\text{ V}$. Pembagi $R_a=R_b=47\text{ k}\Omega$ ($R_{eq}=23{,}5\text{ k}\Omega$) dipasangkan dengan $C_b=10\,\mu\text{F}$ memberi $f_{ref} = 0{,}68\text{ Hz}$, sehingga dengung rendah $20\text{ Hz}$ teredam $-29\text{ dB}$ dari rel catu. Untuk beban multi-tahap, keluaran $V_{ref}$ wajib melewati buffer op-amp. Latihan: Hitung kapasitor $C_b$ agar $f_{ref} \le 0{,}5\text{ Hz}$ dengan $R_a=R_b=10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Pada catu tunggal $3{,}3\text{ V}$, op-amp klasik seperti NE5532 (minimum $10\text{ V}$) dan TL072 (minimum $7\text{ V}$) tidak dapat digunakan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain preamplifier catu baterai pada Buku 10 dan Buku 14. Sumber: Analog Devices Basic Linear Design Bab 8; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai pembagi tegangan pasif tanpa buffer sebagai acuan bersama bagi dua atau tiga tahap filter, yang memicu kopling silang dan osilasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Filter Notch, Band-Stop, dan Penolakan Interferensi 50/60 Hz</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada arsitektur penolak frekuensi sempit (notch) baik pasif Twin-T yang diboost aktif maupun topologi Bainter dan Fliege.</p>
  <details>
  <summary><h3>A. Twin-T Notch Filter Pasif dan Aktif (Bootstrapped)</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan $Q$ jaringan Twin-T pasif dari nilai intrinsik $Q=0{,}25$ menjadi $Q=5\text{--}25$ lewat umpan balik bootstrap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Twin-T notch filter aktif pada $50\text{ Hz}$ atau $60\text{ Hz}$ dengan kendali lebar pita ($Q$) yang dapat disetel.</p>
  <h4>Poin bahasan</h4><p>Kelemahan Twin-T pasif ($Q=0{,}25$, terlalu lebar sehingga mengikis sinyal berguna di sekitar $50\text{ Hz}$); bootstrap menggunakan op-amp kedua dengan rasio pembagi $m$ ($Q = \frac{1}{4(1-m)}$); persyaratan pencocokan komponen $R, 2R, C, 2C$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan Twin-T terdiri atas cabang T low-pass ($R, R, 2C$) dan cabang T high-pass ($C, C, R/2$); frekuensi takik $f_n = 1/(2\pi R C)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_n = \frac{1}{2\pi R C}$; dengan faktor bootstrap $m = \frac{R_b}{R_a+R_b} < 1$, maka $Q = \frac{1}{4(1-m)}$ dan $\text{BW} = f_n/Q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang notch aktif $50\text{ Hz}$ dengan $Q=10$ ($\text{BW}=5\text{ Hz}$). Pilih $C=100\text{ nF}$ ($2C=200\text{ nF}$), diperoleh $R = 1/(2\pi\times 50\times 10^{-7}) = 31{,}83\text{ k}\Omega$ ($R/2=15{,}9\text{ k}\Omega$). Untuk $Q=10$, butuh $1-m = 1/40 = 0{,}025 \Rightarrow m = 0{,}975$. Pilih $R_b=39\text{ k}\Omega$ dan $R_a=1\text{ k}\Omega$. Latihan: Hitung komponen Twin-T aktif $60\text{ Hz}$ dengan $Q=8$ dan $C=47\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas pencocokan $R$ dan $C$ sangat tinggi; komponen toleransi $5\%$ bisa mengikis kedalaman takik hingga di bawah $-20\text{ dB}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi klasik penolakan jala-jala listrik pada EEG/EKG (dibandingkan dengan penguatan CMRR pada Buku 14). Sumber: Analog Devices Basic Linear Design Bab 8 (60 Hz Notch Filter); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor bootstrap terlalu besar ($m\to 1$) sehingga filter berubah menjadi osilator gelombang sinus $50\text{ Hz}$.</p>
  </details>
  <details>
  <summary><h3>B. Fliege dan Boctor Notch Filter</h3></summary>
  <p><strong>Catatan:</strong> Mengulas arsitektur notch dua op-amp (Fliege) yang memungkinkan penyetelan frekuensi takik $f_n$ secara mudah dengan dua resistor sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Fliege notch filter untuk frekuensi takik $f_n$ dan mengatur faktor kualitas $Q$ lewat satu resistor $R_Q$.</p>
  <h4>Poin bahasan</h4><p>Keunggulan Fliege (memakai hanya dua kapasitor sama $C$ dan tidak butuh rasio $2C$ atau $R/2$); penentuan $f_n$ lewat pasangan $R_1=R_2=R$; penyetelan $Q$ secara independen lewat $R_Q$; ketahanan terhadap toleransi dibanding Twin-T.</p>
  <h4>Definisi &amp; notasi</h4><p>Fliege notch: dua op-amp dengan $C_1=C_2=C$, $R_3=R_4=R$, $R_1=R_2=R_f$, dan resistor kendali $R_Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_n = \frac{1}{2\pi R_f C}$; pada konfigurasi standar dengan $R_3=R_4=R$, $Q = \frac{R_Q}{2R_f}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Fliege notch pada $f_n=50\text{ Hz}$ dengan $Q=5$ ($\text{BW}=10\text{ Hz}$) dan $C=100\text{ nF}$. Diperoleh $R_f = 1/(2\pi\times 50\times 10^{-7}) = 31{,}83\text{ k}\Omega$, $R_3=R_4=10\text{ k}\Omega$, dan $R_Q = 2(5)(31{,}83\text{ k}\Omega) = 318{,}3\text{ k}\Omega$. Latihan: Hitung ulang $R_f$ dan $R_Q$ bila $f_n=1\text{ kHz}$, $Q=15$, dan $C=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk aplikasi $f_n > 100\text{ kHz}$ dengan op-amp audio standar karena pergeseran fasa op-amp mendangkalkan notch.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan penyaringan harmonisa audio untuk pengukuran THD (Bab 19). Sumber: Analog Devices Basic Linear Design Bab 8 (60 Hz Notch Filter); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor elektrolit terpolarisasi pada jalur AC tanpa bias DC yang benar.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Toleransi Komponen terhadap Kedalaman Notch</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi hubungan antara toleransi resistor/kapasitor ($\pm 0{,}1\%, \pm 1\%, \pm 5\%$) dan redaman maksimum di titik takik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan kedalaman redaman minimum (*notch depth*) yang dapat dijamin pada produksi massal berdasarkan toleransi komponen.</p>
  <h4>Poin bahasan</h4><p>Konsep ketidakseimbangan jembatan nol; rumus perkiraan kedalaman takik vs toleransi relatif $\epsilon$; penggunaan potensiometer trim ($10$-turn cermet) atau kapasitor terpilah (matched bins); trade-off biaya komponen presisi vs notch digital DSP.</p>
  <h4>Definisi &amp; notasi</h4><p>Notch depth: $|H(j\omega_n)|_{\text{dB}} = 20\log_{10}|H(j\omega_n)|$ pada frekuensi takik terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi kasus terburuk Twin-T dengan galat relatif total $\epsilon$: $|H(j\omega_n)| \approx \frac{\epsilon}{4}$ (pasif) hingga $\sim Q\epsilon$ pada konfigurasi aktif ber-$Q$ tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk komponen toleransi $\pm 1\%$ ($\epsilon=0{,}01$), ketidakseimbangan jembatan menyebabkan kedalaman takik praktis Twin-T pasif terbatas sekitar $20\log_{10}(0{,}01/2) \approx -46\text{ dB}$ dan bisa memburuk menjadi $-26\text{ dB}$ bila digabungkan dengan $Q=10$. Latihan: Tentukan toleransi komponen maksimum untuk menjamin kedalaman takik $\le -40\text{ dB}$ pada $Q=5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pergeseran suhu jangka panjang (drift ppm/$^\circ$C).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria pemilihan komponen presisi C0G/film logam Bab 1 dan Bab 19. Sumber: Analog Devices Basic Linear Design Bab 8 (60 Hz Notch Filter); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mendesain spesifikasi notch analog $-80\text{ dB}$ tetap di jalur produksi tanpa trim atau kalibrasi pabrik.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Gyrator (Simulasi Induktor Aktif) untuk Band-Stop</h3></summary>
  <p><strong>Catatan:</strong> Mengganti induktor besar bernilai Henry pada filter audio/notch dengan simulasi induktor berbasis op-amp (Antoniou GIC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang induktor aktif Antoniou Generalized Impedance Converter (GIC) untuk membentuk filter notch atau band-pass pada frekuensi rendah ($<1\text{ kHz}$).</p>
  <h4>Poin bahasan</h4><p>Kelemahan induktor fisik pada $50\text{ Hz}$ (besar, berat, kopling medan magnet, resistansi kawat tinggi); skema Antoniou GIC dua op-amp; rumus induktansi ekuivalen $L_{eq}$; keterbatasan catu dan salah satu kaki harus terhubung ke ground.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi ekuivalen Antoniou GIC: $L_{eq} = \frac{R_1 R_3 R_5 C_4}{R_2}$ (dalam Henry).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $R_1=R_2=R_3=R_5=R$, maka $L_{eq} = R^2 C_4$. Saat dipasangkan seri dengan $C_s$ dan $R_s$, frekuensi resonansi $f_n = \frac{1}{2\pi\sqrt{L_{eq} C_s}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk mensimulasikan induktor $L_{eq}=1{,}0\text{ H}$ (sebesar transformator kecil bila dibuat fisik), pilih $C_4=10\text{ nF}$ dan $R = \sqrt{L_{eq}/C_4} = \sqrt{1/10^{-8}} = 10\text{ k}\Omega$. Bersama $C_s=10{,}13\,\mu\text{F}$ terbentuk resonansi $50\text{ Hz}$. Latihan: Hitung nilai $R$ untuk mensimulasikan $L_{eq}=100\text{ mH}$ memakai $C_4=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>GIC Antoniou standar hanya membentuk *grounded inductor*; induktor mengambang (floating) membutuhkan dua GIC berpasangan.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan teori pasif RLC (Buku 09/dasar rangkaian) ke implementasi aktif ber-IC. Sumber: Analog Devices Basic Linear Design Bab 8 (60 Hz Notch Filter); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kedua terminal GIC di antara dua simpul non-ground (floating) sehingga rangkaian gagal bekerja.</p>
  </details>
  <details>
  <summary><h3>E. Distorsi Fasa Notch pada Sinyal Biomedis dan Audio</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efek samping geseran fasa curam di dekat frekuensi takik terhadap bentuk gelombang EKG atau transien audio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana $Q$ notch yang terlalu rendah mendistorsi kompleks QRS atau segmen ST sinyal EKG dan menentukan strategi pemilihan $Q$.</p>
  <h4>Poin bahasan</h4><p>Lebar pita terpotong pada $Q=1$ vs $Q=15$; distorsi *ringing* setelah pulsa tajam melewati notch $Q$ terlalu tinggi; alasan standar biomedis sering memakai notch $50/60\text{ Hz}$ hanya sebagai opsi sakelar (selectable).</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fasa cepat di sekitar $f_n$ ($\pm 90^\circ$ melompat menjadi $\pm 180^\circ$) yang menghasilkan *group delay* tajam di pita henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar pita $-3\text{ dB}$: $\text{BW} = f_n / Q$. Pada $f_n=50\text{ Hz}$ dan $Q=1$, seluruh pita $29{,}6\text{--}84{,}4\text{ Hz}$ teredam $>3\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Membandingkan notch $50\text{ Hz}$ dengan $Q=1$ ($\text{BW}=50\text{ Hz}$) terhadap $Q=15$ ($\text{BW}=3{,}33\text{ Hz}$): pada $f=40\text{ Hz}$, respons magnitudo $Q=1$ sudah turun $-1{,}9\text{ dB}$, sedangkan $Q=15$ hanya turun $-0{,}01\text{ dB}$. Latihan: Hitung redaman (dB) pada $f=45\text{ Hz}$ untuk notch $50\text{ Hz}$ dengan $Q=5$ dan $Q=20$.</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan pasien dan batas arus bocor perangkat medis dibahas pada Buku 14 (IEC 60601-1).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan sinyal sensor rendah pada Buku 14. Sumber: Analog Devices Basic Linear Design Bab 8 (60 Hz Notch Filter); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan notch $50/60\text{ Hz}$ ber-$Q$ rendah secara permanen saat merekam sinyal diagnostik EKG.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Filter Anti-Aliasing (AAF) dan Rekonstruksi untuk ADC/DAC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan filter aktif analog dengan sistem konversi data campuran (mixed-signal) sesuai teorema pencuplikan Nyquist-Shannon.</p>
  <details>
  <summary><h3>A. Teorema Nyquist dan Anggaran Redaman Pita Henti</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan resolusi ADC ($N$ bit) dan laju pencuplikan ($f_s$) menjadi spesifikasi redaman filter anti-aliasing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kebutuhan redaman pita henti $A_{\min}$ pada frekuensi aliasing pertama $f_s - f_{\max}$ dari target resolusi ADC (12/16/24 bit).</p>
  <h4>Poin bahasan</h4><p>Fenomena *aliasing* (pelipatan spektrum); dynamic range ideal ADC $6{,}02N + 1{,}76\text{ dB}$; konsep *oversampling* untuk melonggarkan orde filter analog.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Nyquist $f_N = f_s/2$; sinyal pengganggu pada $f_s - f_{\max}$ akan terlipat ke ujung atas pita berguna $f_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{SNR}_{\text{ideal}} = 6{,}02N + 1{,}76\text{ dB}$. Orde minimum Butterworth untuk menekan aliasing di bawah lantai derau ADC: $n \ge \frac{A_{\min,\text{dB}}}{20\log_{10}((f_s - f_{\max})/f_{\max})}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC 12-bit ($\text{SNR} \approx 74\text{ dB}$) mencuplik sinyal sensor $f_{\max}=1\text{ kHz}$ pada $f_s=10\text{ kHz}$ (oversampling $5\times$). Frekuensi aliasing pertama adalah $f_a = 10-1 = 9\text{ kHz}$. Redaman yang dibutuhkan $A_{\min}=74\text{ dB}$ pada rasio frekuensi $9/1=9$. Diperoleh $n \ge 74/(20\log_{10}9) = 74/19{,}08 = 3{,}88 \Rightarrow n = 4$ (dua tahap biquad). Latihan: Hitung orde minimum bila $f_s$ dinaikkan menjadi $20\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain filter desimasi digital di dalam sigma-delta ADC.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke desain kaskade orde tinggi Bab 5 dan penguat sensor Buku 14. Sumber: Mancini, R. (2002), TI SLOA049B; TI OPA2134 & NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menyetel $f_c = f_s/2$ pada LPF orde-2 lalu berharap tidak terjadi aliasing pada $f_s/2$ (pada titik itu sinyal baru teredam $-3\text{ dB}$).</p>
  </details>
  <details>
  <summary><h3>B. Antarmuka Driver ADC SAR: Charge Kickback dan RC Shunt</h3></summary>
  <p><strong>Catatan:</strong> Merancang tahap RC terakhir antara keluaran op-amp filter aktif dan masukan kapasitor pencuplik ADC SAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai resistor seri $R_{\text{iso}}$ dan kapasitor penampung $C_{\text{sh}}$ untuk meredam lonjakan *charge kickback* ADC SAR serta menjaga kestabilan op-amp.</p>
  <h4>Poin bahasan</h4><p>Mekanisme *switched-capacitor sampling* pada ADC SAR; fungsi $C_{\text{sh}}$ sebagai reservoir muatan cepat ($C_{\text{sh}} \ge 10\text{--}20 C_{\text{in,ADC}}$); fungsi $R_{\text{iso}}$ untuk mengisolasi beban kapasitif dari op-amp; syarat settling time sebelum akhir waktu akuisisi $t_{\text{acq}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu RC kickback $\tau = R_{\text{iso}} C_{\text{sh}}$; syarat galat di bawah $0{,}5\text{ LSB}$ untuk $N$-bit memerlukan $\sim (N+1)\ln 2 \cdot \tau$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$t_{\text{acq}} \ge \tau \cdot \ln(2^{N+1}) = 0{,}693(N+1) R_{\text{iso}} C_{\text{sh}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ADC SAR 12-bit memiliki $C_{\text{in,ADC}}=20\text{ pF}$ dan $t_{\text{acq}}=500\text{ ns}$. Dipilih $C_{\text{sh}}=470\text{ pF}$ ($\approx 23{,}5\times C_{\text{in}}$). Syarat settling $12$-bit: $0{,}693(13) = 9{,}0\tau \le 500\text{ ns} \Rightarrow \tau \le 55{,}5\text{ ns}$, sehingga $R_{\text{iso}} \le 55{,}5\text{ ns}/470\text{ pF} = 118\ \Omega$ (pilih $47\ \Omega\text{--}100\ \Omega$). Latihan: Hitung batas maksimum $R_{\text{iso}}$ untuk ADC 16-bit ($C_{\text{sh}}=1\text{ nF}$, $t_{\text{acq}}=800\text{ ns}$).</p>
  <h4>Batas Cakupan</h4><p>Verifikasi stabilitas fasa op-amp akibat $R_{\text{iso}}$ dan $C_{\text{sh}}$ dibahas detail pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menjembatani filter aktif dengan modul mikrokontroler dan sistem akuisisi data. Sumber: Mancini, R. (2002), TI SLOA049B; TI OPA2134 & NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kapasitor $10\text{ nF}$ langsung ke keluaran op-amp tanpa $R_{\text{iso}}$, yang memicu osilasi parasitik pada driver ADC.</p>
  </details>
  <details>
  <summary><h3>C. Filter Rekonstruksi (Smoothing) untuk Keluaran DAC</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan replika spektral (image frequencies) dan *glitches* transisi dari keluaran bertangga DAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter rekonstruksi low-pass untuk menekan citra frekuensi $f_s - f_{\max}$ pada keluaran DAC audio dan kontrol analog.</p>
  <h4>Poin bahasan</h4><p>Spektrum fungsi $\text{sinc}(\pi f/f_s)$ dari Zero-Order Hold (ZOH) DAC; pelemahan *droop* frekuensi tinggi ($-3{,}92\text{ dB}$ di $f_s/2$); penggunaan MFB LPF agar kebal feedthrough noise clock DAC.</p>
  <h4>Definisi &amp; notasi</h4><p>Image frequency: pantulan sinyal pada $k f_s \pm f_{\text{sig}}$; aperture droop $20\log_{10}|\sin(\pi f/f_s)/(\pi f/f_s)|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $f = 20\text{ kHz}$ dan $f_s = 48\text{ kHz}$: $\text{droop} = 20\log_{10}\left(\frac{\sin(\pi\cdot 20/48)}{\pi\cdot 20/48}\right) = -2{,}77\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada DAC audio $f_s=48\text{ kHz}$ tanpa oversampling, citra pertama dari nada $20\text{ kHz}$ muncul di $28\text{ kHz}$ (hanya $0{,}48$ oktaf di atas pita lolos!). Dengan DAC oversampling $8\times$ ($f_s=384\text{ kHz}$), citra pertama bergeser ke $364\text{ kHz}$, sehingga MFB LPF Butterworth orde-2 ($f_c=50\text{ kHz}$) meredam citra sebesar $-34{,}5\text{ dB}$ sambil menjaga fasa audio tetap bersih. Latihan: Hitung redaman MFB orde-2 ($f_c=40\text{ kHz}$) pada $f_s=768\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kompensasi digital FIR $\text{sinc}^{-1}$ di dalam DSP audio.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan tata letak PCB sinyal campuran (mixed-signal) Bab 19. Sumber: Mancini, R. (2002), TI SLOA049B; TI OPA2134 & NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai Sallen-Key LPF ber-GBW rendah pada keluaran DAC current-output yang kaya pulsa harmonik MHz sehingga terjadi *intermodulation distortion*.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Slew Rate dan Noise Op-Amp pada ENOB Sistem</h3></summary>
  <p><strong>Catatan:</strong> Memastikan filter anti-aliasing tidak menjadi leher botol yang menurunkan Effective Number of Bits (ENOB) ADC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat derau total yang diizinkan pada filter aktif agar degradasi ENOB ADC tidak melebihi $0{,}5\text{ bit}$.</p>
  <h4>Poin bahasan</h4><p>Konversi SNR ke ENOB; *Equivalent Noise Bandwidth* (ENBW) untuk Butterworth (orde-1: $1{,}57 f_c$; orde-2: $1{,}11 f_c$; orde-4: $1{,}025 f_c$); perbandingan OPA2134 ($8\text{ nV}/\sqrt{\text{Hz}}$) vs NE5532 ($5\text{ nV}/\sqrt{\text{Hz}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{ENOB} = (\text{SINAD} - 1{,}76)/6{,}02$. $\text{ENBW}$ adalah lebar pita persegi ideal yang menghasilkan daya derau yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tegangan derau RMS terintegrasi: $v_{n,\text{rms}} = e_{n,\text{tot}} \sqrt{\text{ENBW}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah AAF Butterworth orde-2 ($f_c=20\text{ kHz}$) memiliki $\text{ENBW} = 1{,}11\times 20\text{ kHz} = 22{,}2\text{ kHz}$. Dengan NE5532 dan resistor ekivalen sehingga $e_{n,\text{tot}}=10\text{ nV}/\sqrt{\text{Hz}}$, derau keluaran filter adalah $v_{n,\text{rms}} = 10\times 10^{-9}\sqrt{22200} = 1{,}49\,\mu\text{V}_{\text{rms}}$. Untuk skala penuh $V_{FS}=4{,}0\text{ V}_{pp}$ ($1{,}41\text{ V}_{\text{rms}}$), SNR filter mencapai $119{,}5\text{ dB}$, jauh melampaui ADC 16-bit ($98\text{ dB}$). Latihan: Hitung SNR filter jika $e_{n,\text{tot}}=50\text{ nV}/\sqrt{\text{Hz}}$ pada $f_c=100\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Diasumsikan sinyal berada jauh di bawah batas slew rate sehingga distorsi harmonik THD tidak mendominasi SINAD.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke anggaran derau total sistem di Buku 15. Sumber: Mancini, R. (2002), TI SLOA049B; TI OPA2134 & NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $\text{ENBW}=1{,}57 f_c$ pada filter orde-1 ketika menghitung derau terintegrasi.</p>
  </details>
  <details>
  <summary><h3>E. Studi Desain Lengkap: AAF Butterworth Orde-4 untuk Akuisisi 16-Bit</h3></summary>
  <p><strong>Catatan:</strong> Merakit seluruh perhitungan Bab 1–7 menjadi satu skema AAF MFB orde-4 siap simulasi SPICE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar nilai komponen standar E96/C0G dan anggaran daya/derau untuk AAF Butterworth orde-4 ($f_c=5\text{ kHz}$, $f_s=100\text{ kHz}$).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi sistem (SNR $\ge 92\text{ dB}$, $A_{\min}$ di $95\text{ kHz}$); pemilihan topologi MFB dua tahap ($Q_1=0{,}5412$, $Q_2=1{,}3066$); proteksi dioda Schottky klem di masukan ADC; verifikasi anggaran GBW NE5532/OPA2134.</p>
  <h4>Definisi &amp; notasi</h4><p>Kaskade MFB-1 ($Q=0{,}5412$, inverting) diikuti MFB-2 ($Q=1{,}3066$, inverting) menghasilkan penguatan DC total positif ($H_0=+1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Redaman Butterworth orde-4 pada $f_a=95\text{ kHz}$ ($f_a/f_c=19$): $A = -10\log_{10}(1 + 19^8) = -102{,}3\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan $f_c=5\text{ kHz}$, $f_a=95\text{ kHz}$ teredam $-102{,}3\text{ dB}$, mengungguli lantai derau teoritis ADC 16-bit ($98{,}1\text{ dB}$). Kebutuhan GBW tahap 2: $100\times Q_2\times f_c = 100\times 1{,}3066\times 5\text{ kHz} = 653\text{ kHz}$, terpenuhi luas oleh OPA2134 ($8\text{ MHz}$) maupun NE5532 ($10\text{ MHz}$). Latihan: Modifikasi target menjadi $f_c=10\text{ kHz}$ dan hitung redaman baru pada $f_a=90\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan perancangan PCB 4-layer atau penempatan bidang ground terpisah (dibahas di Bab 19).</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus referensi bagian pertama (Filter Aktif) sebelum beralih ke filter khusus Bab 8–10. Sumber: Mancini, R. (2002), TI SLOA049B; TI OPA2134 & NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan tahap $Q_2=1{,}3066$ sebelum tahap $Q_1=0{,}5412$ sehingga rawan kliping pada transien pita transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Filter Aktif Audio: Equalizer Grafis, Parametrik, dan Tone Control</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan filter aktif orde-1 dan orde-2 pada sistem kendali nada audio (Baxandall, shelving, peaking/bell) dengan acuan op-amp audio nyata.</p>
  <details>
  <summary><h3>A. Tone Control Baxandall Aktif (Bass dan Treble Shelving)</h3></summary>
  <p><strong>Catatan:</strong> Membedah topologi umpan balik aktif Peter Baxandall (1952) untuk penguatan/peredaman rendah dan tinggi secara simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian Baxandall aktif ($\pm 12\text{ dB}$ boost/cut) pada titik sudut bass ($100\text{ Hz}$) dan treble ($10\text{ kHz}$).</p>
  <h4>Poin bahasan</h4><p>Penggunaan potensiometer linier ($B$-taper) pada umpan balik inverting; keunggulan respons datar $0\text{ dB}$ saat kedua potensiometer di posisi tengah; fungsi kapasitor isolasi bass/treble agar kedua kontrol tidak saling menarik.</p>
  <h4>Definisi &amp; notasi</h4><p>Shelving filter: filter yang menaikkan atau menurunkan seluruh pita di bawah $f_L$ (bass) atau di atas $f_H$ (treble) menuju plateau konstan ($\pm G_{\max}$ dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas penguatan/peredaman maksimum bass: $G_{\text{bass}} \approx 1 + R_{\text{pot}}/(R_1)$ (boost) dan kebalikannya (cut); frekuensi sudut transisi $f_L = 1/(2\pi R_1 C_1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk boost/cut $\pm 12\text{ dB}$ ($4\times$ tegangan), pilih $R_{\text{pot}}=100\text{ k}\Omega$ linier dan $R_1=33\text{ k}\Omega$ (rasio $1+100/33=4{,}03 \approx 12{,}1\text{ dB}$). Agar transisi bass mulai sekitar $f_L=100\text{ Hz}$, pilih $C_1 = 1/(2\pi\times 33000\times 100) = 48{,}2\text{ nF}$ ($47\text{ nF}$ film). Latihan: Hitung kapasitor $C_2$ untuk kontrol treble $f_H=10\text{ kHz}$ dengan $R_2=10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup versi Baxandall pasif atau kontrol nada gitar Fender/Marshall.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain preamplifier audio pada Buku 10. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); TI OPA2134, NE5532 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai potensiometer logaritmik ($A$-taper) pada rangkaian Baxandall sehingga posisi tengah tidak menghasilkan respons datar $0\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>B. Equalizer Grafis Berbasis Gyrator dan Multi-Band BPF</h3></summary>
  <p><strong>Catatan:</strong> Merancang equalizer grafis 5 hingga 10 pita pada frekuensi oktaf ISO ($31{,}5\text{ Hz}\text{--}16\text{ kHz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai $Q$ dan frekuensi tengah ISO untuk equalizer 1 oktaf dan $1/3$ oktaf serta merancang satu pita gyrator.</p>
  <h4>Poin bahasan</h4><p>Pilihan arsitektur: gyrator paralel pada umpan balik vs penjumlahan BPF paralel; faktor kualitas standar $Q=1{,}41$ (1 oktaf) atau $Q=4{,}32$ ($1/3$ oktaf); interaksi antar-pita (ripple saat semua slider di-boost).</p>
  <h4>Definisi &amp; notasi</h4><p>Filter $1$ oktaf: $f_H = 2 f_L$, $f_0 = \sqrt{f_L f_H} \Rightarrow Q = \frac{f_0}{f_H-f_L} = \frac{\sqrt{2}}{2-1} = 1{,}414$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $1/k$ oktaf: $Q = \frac{\sqrt{2^{1/k}}}{2^{1/k}-1}$. Pada $k=3$ ($1/3$ oktaf), $Q = 4{,}318$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pita $1\text{ kHz}$ pada equalizer $1$ oktaf ($Q=1{,}414$, $\text{BW}=707\text{ Hz}$) memiliki $f_L=707\text{ Hz}$ dan $f_H=1414\text{ Hz}$. Jika memakai gyrator $L_{eq}=R^2 C_4$ dengan $C_s=47\text{ nF}$, untuk $f_0=1\text{ kHz}$ dibutuhkan $L_{eq}=1/((2\pi\times 1000)^2\times 47\times 10^{-9}) = 0{,}539\text{ H}$. Dengan $C_4=10\text{ nF}$, maka $R = \sqrt{0{,}539/10^{-8}} = 7{,}34\text{ k}\Omega$. Latihan: Hitung $L_{eq}$ dan $R$ untuk pita $250\text{ Hz}$ dengan $C_s=100\text{ nF}$ dan $C_4=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi equalizer digital biquad IIR pada prosesor DSP.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung simulasi induktor aktif (Antoniou GIC) dari Subbab 6.D. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); TI OPA2134, NE5532 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai toleransi kapasitor $20\%$ antar-pita sehingga titik tengah bergeser dan menimbulkan celah frekuensi.</p>
  </details>
  <details>
  <summary><h3>C. Equalizer Parametrik dengan Kendali f0, Q, dan Gain Terpisah</h3></summary>
  <p><strong>Catatan:</strong> Mengulas arsitektur Bell/Peaking EQ berbasis State-Variable atau Tow-Thomas yang memungkinkan kontrol penuh ketiga parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang blok EQ parametrik satu pita ($f_0$ variabel, $Q=0{,}5\text{--}10$, boost/cut $\pm 15\text{ dB}$) memakai dual-ganged potentiometer.</p>
  <h4>Poin bahasan</h4><p>Penyuntikan sinyal BPF ke simpul penjumlah (boost) atau pengurang (cut); penggunaan potensiometer ganda (dual-gang) untuk menyapu $f_0$ tanpa mengubah $Q$; konsep *constant-Q* vs *proportional-Q*.</p>
  <h4>Definisi &amp; notasi</h4><p>Constant-Q: lebar pita relatif tetap saat gain diubah; Proportional-Q: $Q$ meningkat tajam saat boost/cut diperbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>$H_{EQ}(s) = 1 + k \cdot H_{BP}(s)$ di mana $k$ disetel oleh slider boost/cut ($k > 0$ boost, $-1 < k < 0$ cut).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk boost $+12\text{ dB}$ ($4\times$) pada $f_0=1\text{ kHz}$ dengan $|H_{BP}(j\omega_0)|=1$, diperlukan $k = 4-1 = 3$. Untuk cut $-12\text{ dB}$ ($0{,}25\times$), diperlukan $k = 0{,}25-1 = -0{,}75$. Latihan: Tentukan nilai $k$ untuk boost $+6\text{ dB}$ dan cut $-6\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup implementasi potensiometer digital (digipot) SPI/I2C.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan arsitektur State-Variable/Tow-Thomas dari Bab 4. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); TI OPA2134, NE5532 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur cut tanpa kompensasi fasa sehingga respons pada posisi tengah tidak datar.</p>
  </details>
  <details>
  <summary><h3>D. Filter Subsonik (Rumble) dan Ultrasonik untuk Jalur Audio</h3></summary>
  <p><strong>Catatan:</strong> Merancang batas pita audio ($20\text{ Hz}\text{--}20\text{ kHz}$) untuk melindungi subwoofer dan amplifier daya dari sinyal tak terdengar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pasangan HPF subsonik ($20\text{ Hz}$, orde-3/4) dan LPF ultrasonik ($30\text{--}50\text{ kHz}$, orde-2) untuk sistem audio hi-fi.</p>
  <h4>Poin bahasan</h4><p>Bahaya frekuensi subsonik ($<15\text{ Hz}$) pada kerucut speaker (over-excursion); perlindungan amplifier terhadap RFI dan osilasi di atas $50\text{ kHz}$; pemilihan Bessel vs Butterworth agar fasa audio tetap bersih.</p>
  <h4>Definisi &amp; notasi</h4><p>Subsonic/rumble filter: HPF curam di sekitar $15\text{--}25\text{ Hz}$; Ultrasonic filter: LPF halus di $30\text{--}80\text{ kHz}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Redaman Butterworth orde-3 di $5\text{ Hz}$ untuk $f_c=20\text{ Hz}$: $A = -10\log_{10}(1 + (20/5)^6) = -36{,}1\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $f_c=20\text{ Hz}$ HPF Sallen-Key orde-2 ($K=1$, $Q=0{,}7071$) menggunakan kapasitor film $C_1=C_2=220\text{ nF}$, diperoleh $R_1 = 25{,}6\text{ k}\Omega$ ($25{,}5\text{ k}\Omega$ E96) dan $R_2 = 51{,}2\text{ k}\Omega$ ($51{,}1\text{ k}\Omega$ E96). Latihan: Hitung komponen LPF ultrasonik Bessel orde-2 ($Q=0{,}5774$) pada $f_c=40\text{ kHz}$ dengan $C_2=1\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rangkaian proteksi DC speaker berbasis relai.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan proteksi masukan penguat daya pada Buku 11. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); TI OPA2134, NE5532 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor elektrolit terpolarisasi pada HPF $20\text{ Hz}$ yang menimbulkan distorsi harmonik rendah akibat variasi kapasitansi terhadap tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi Headroom, THD, dan Pemilihan Op-Amp Audio</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan TL072, NE5532, dan OPA2134 dari sisi distorsi harmonik, derau, dan kemampuan menggerakkan beban rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih op-amp optimal untuk tahap equalizer audio berdasarkan data primer pabrikan TI.</p>
  <h4>Poin bahasan</h4><p>Tabel komparasi TI TL072 (GBW $3\text{ MHz}$, SR $13\text{ V}/\mu\text{s}$, $V_n=37\text{ nV}/\sqrt{\text{Hz}}$), NE5532 (GBW $10\text{ MHz}$, SR $9\text{ V}/\sqrt{\text{Hz}}$, $V_n=5\text{ nV}/\sqrt{\text{Hz}}$), dan OPA2134 (GBW $8\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$, THD $0{,}00008\%$, $V_n=8\text{ nV}/\sqrt{\text{Hz}}$); batasan arus keluaran terhadap beban $600\ \Omega$ vs $2\text{ k}\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Headroom audio: margin (dB) antara level nominal sinyal ($+4\text{ dBu} = 1{,}228\text{ V}_{\text{rms}}$) dan batas kliping catu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada catu $\pm 15\text{ V}$ dengan ayunan aman $\pm 12\text{ V}_p$ ($8{,}49\text{ V}_{\text{rms}}$): $\text{Headroom} = 20\log_{10}(8{,}49/1{,}228) = +16{,}8\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sinyal audio berimpedansi sumber $100\ \Omega$ dan penguatan EQ $+12\text{ dB}$, NE5532 menghasilkan derau tegangan lebih rendah ($5\text{ nV}/\sqrt{\text{Hz}}$) dibanding OPA2134 ($8\text{ nV}/\sqrt{\text{Hz}}$), namun untuk impedansi sumber tinggi ($>20\text{ k}\Omega$), OPA2134 unggul mutlak karena input FET ($I_B=5\text{ pA}$) bebas derau arus. Latihan: Hitung headroom dB pada catu $\pm 9\text{ V}$ (ayunan $\pm 6{,}5\text{ V}_p$) terhadap level $-10\text{ dBV}$ ($0{,}316\text{ V}_{\text{rms}}$).</p>
  <h4>Batas Cakupan</h4><p>Angka spesifikasi mengacu pada datasheet TI pada suhu $25^\circ\text{C}$; periksa kondisi beban masing-masing revisi datasheet.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria pemilihan komponen pada Bab 19. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); TI OPA2134, NE5532 & TL072 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai TL072 untuk mendorong beban saluran profesional $600\ \Omega$ secara langsung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Filter Aktif yang Dapat Disetel (Switched-Capacitor & OTA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan arsitektur filter yang frekuensi potongnya dapat diprogram secara elektronik menggunakan clock digital (switched-capacitor) atau arus bias (OTA).</p>
  <details>
  <summary><h3>A. Prinsip Resistor Ekuivalen Switched-Capacitor (SC)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kapasitor tersaklar oleh jam digital ($f_{clk}$) meniru perilaku resistor presisi pada IC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan resistansi ekuivalen $R_{eq}$ dari sakelar kapasitor tanpa tumpang tindih (*non-overlapping clock*) dan menghitung frekuensi potong yang dikendalikan clock.</p>
  <h4>Poin bahasan</h4><p>Prinsip transfer muatan $Q = C_s \Delta V$; dua fasa clock $\phi_1, \phi_2$ non-overlapping; integrasi penuh $R_{eq}C_i$ hanya bergantung pada rasio kapasitor $C_i/C_s$ (akurasi silikon $<0{,}5\%$) dan frekuensi clock.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{eq} = 1/(f_{clk} C_s)$ dengan syarat $f_{\text{sig}} \ll f_{clk}$ (umumnya $f_{clk}/f_c = 50$ atau $100$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk integrator switched-capacitor: $\omega_0 = \frac{1}{R_{eq} C_i} = f_{clk} \frac{C_s}{C_i} \Rightarrow f_0 \propto f_{clk}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $C_s=2\text{ pF}$ dan $f_{clk}=100\text{ kHz}$, resistansi ekuivalennya adalah $R_{eq} = 1/(10^5 \times 2\times 10^{-12}) = 5{,}0\text{ M}\Omega$ — nilai raksasa yang mustahil dibuat ringkas di silikon tanpa area besar. Jika $C_i=31{,}8\text{ pF}$, maka $f_0 = 10^5 \times (2/31{,}8)/(2\pi) = 1{,}0\text{ kHz}$. Latihan: Hitung $f_0$ baru jika $f_{clk}$ dinaikkan ke $250\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata letak switch CMOS untuk menekan *charge injection* di level fabrikasi IC.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke filter anti-aliasing Bab 7 (wajib dipasang pra-filter kontinu di depan filter SC). Sumber: Franco, S. (2015), Design with Operational Amplifiers (4th ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasang filter switched-capacitor tanpa pra-filter RC kontinu sehingga sinyal di dekat $f_{clk}$ ter-alias ke pita lolos.</p>
  </details>
  <details>
  <summary><h3>B. IC Filter Switched-Capacitor Universal (MAX7400/LMF100)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan IC filter SC orde-2/8 praktis untuk desain ber-rasio clock $100:1$ atau $50:1$ yang hemat ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter LPF terprogram menggunakan IC filter switched-capacitor komersial lengkap dengan pra-filter kontinu.</p>
  <h4>Poin bahasan</h4><p>Rasio clock-to-corner $100:1$ (contoh famili MAX7400/MAX7404 orde-8); kebutuhan pra-filter anti-aliasing pasif RC ($f_p \ll f_{clk}$); *clock feedthrough* di keluaran yang memerlukan pasca-filter RC halus; keterbatasan rentang dinamis (~80 dB).</p>
  <h4>Definisi &amp; notasi</h4><p>Clock feedthrough: residu tegangan frekuensi clock $f_{clk}$ (orde beberapa mV$_{pp}$) yang muncul di keluaran filter SC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rasio $100:1$: $f_c = f_{clk} / 100$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk menyapu filter LPF orde-8 dari $100\text{ Hz}$ hingga $5\text{ kHz}$, frekuensi clock disapu dari $10\text{ kHz}$ hingga $500\text{ kHz}$. Saat $f_c=1\text{ kHz}$ ($f_{clk}=100\text{ kHz}$), pasca-filter RC $R=1\text{ k}\Omega, C=10\text{ nF}$ ($f_p=15{,}9\text{ kHz}$) meredam clock feedthrough $100\text{ kHz}$ sebesar $-16\text{ dB}$. Latihan: Tentukan rentang $f_{clk}$ untuk $f_c=500\text{ Hz}\text{--}2{,}5\text{ kHz}$ pada rasio $50:1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk aplikasi ultra-low-noise ($>100\text{ dB}$ SNR) dibanding filter RC diskrit OPA2134/NE5532.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan filter anti-aliasing variabel pada instrumen laboratorium. Sumber: Franco, S. (2015), Design with Operational Amplifiers (4th ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai kabel sinyal clock TTL berkecepatan tinggi dekat jalur masukan analog sensitif tanpa bidang ground pelindung.</p>
  </details>
  <details>
  <summary><h3>C. Transkonduktansi OTA ($g_m$-C Filter) dan Kontrol Arus</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter aktif terkendali tegangan/arus tanpa resistor (khususnya untuk synthesizer analog dan frekuensi MHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan frekuensi potong filter $g_m$-C berbasis Operational Transconductance Amplifier (OTA) seperti LM13700.</p>
  <h4>Poin bahasan</h4><p>Model ideal OTA $I_{out} = g_m (V_+ - V_-)$; hubungan linear $g_m = I_{abc}/(2V_T)$ terhadap arus bias kontrol $I_{abc}$; rentang tuning lebar hingga 4–6 dekade; keterbatasan ayunan masukan diferensial ($v_{id} \le 20\text{ mV}_p$ tanpa linearisasi).</p>
  <h4>Definisi &amp; notasi</h4><p>OTA: penguat masukan tegangan keluaran arus; $V_T = k_B T/q \approx 25{,}85\text{ mV}$ pada $300\text{ K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Filter LPF orde-1 OTA: $f_c = \frac{g_m}{2\pi C} = \frac{I_{abc}}{4\pi V_T C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan $C=1\text{ nF}$ dan $I_{abc}=100\,\mu\text{A}$ pada $300\text{ K}$ ($2V_T=51{,}7\text{ mV}$), diperoleh $g_m = 1{,}934\text{ mS}$ dan $f_c = 1{,}934\times 10^{-3}/(2\pi\times 10^{-9}) = 307{,}8\text{ kHz}$. Menurunkan $I_{abc}$ ke $1\,\mu\text{A}$ menurunkan $f_c$ ke $3{,}08\text{ kHz}$. Latihan: Hitung $I_{abc}$ yang dibutuhkan untuk $f_c=10\text{ kHz}$ dengan $C=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Rentang linear masukan tanpa dioda linearisasi sangat sempit; wajib memakai pembagi atenuasi masukan pada sinyal audio.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke sintesis VCF (Voltage-Controlled Filter) dan osilator terkendali tegangan VCO (Bab 17). Sumber: Franco, S. (2015), Design with Operational Amplifiers (4th ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sinyal audio $1\text{ V}_{pp}$ langsung ke pin masukan diferensial OTA tanpa pembagi tegangan sehingga timbul distorsi berat.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan Potensiometer Digital (Digipot) pada Filter Aktif</h3></summary>
  <p><strong>Catatan:</strong> Mengatur $f_0$ atau $Q$ secara digital via I2C/SPI pada topologi Sallen-Key dan State-Variable klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan potensiometer digital secara aman ke dalam filter aktif dengan mempertimbangkan kapasitansi parasitik dan batas tegangan.</p>
  <h4>Poin bahasan</h4><p>Batas tegangan sinyal ($0\text{ s.d. }V_{DD}$); toleransi resistansi ujung-ke-ujung ($\pm 20\%$) dibanding rasio ($<1\%$); kapasitansi parasitik wiper ($10\text{--}50\text{ pF}$); efek *zipper noise* saat nilai kode diubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Zipper noise: bunyi klik atau transien kecil saat resistansi digipot melompat antar-tap kode diskrit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi langkah untuk digipot $N$-bit: $\Delta R = R_{AB}/(2^N - 1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Digipot 8-bit ($256$ langkah) bernilai $R_{AB}=10\text{ k}\Omega$ memberi langkah $\Delta R = 39{,}2\ \Omega$. Pada State-Variable $f_0 = 1/(2\pi R C)$ dengan $C=10\text{ nF}$, menggeser $R$ dari $10\text{ k}\Omega$ ke $1\text{ k}\Omega$ menyapu $f_0$ dari $1{,}59\text{ kHz}$ ke $15{,}9\text{ kHz}$, tetapi resolusi frekuensi menjadi tidak linier di ujung bawah $R$. Latihan: Hitung persentase lompatan frekuensi dari kode 10 ke kode 11.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk tegangan sinyal di luar rel catu digipot (kecuali tipe dual-supply khusus).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke antarmuka mikrokontroler dan sistem kontrol otomatis. Sumber: Franco, S. (2015), Design with Operational Amplifiers (4th ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai sinyal audio bipolar $\pm 5\text{ V}$ langsung pada digipot catu tunggal $+5\text{ V}$ yang merusak dioda ESD internal.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Filter Kontinu Diskrit, SC, dan OTA</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan rekayasa untuk memilih teknologi filter yang paling tepat berdasarkan SNR, rentang tuning, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih di antara filter RC diskrit, switched-capacitor, OTA ($g_m$-C), dan filter digital DSP berdasarkan kebutuhan proyek.</p>
  <h4>Poin bahasan</h4><p>Perbandingan SNR/THD, kemudahan tuning, konsumsi daya, luas PCB, dan kebutuhan pra-filter; skenario penggunaan terbaik masing-masing teknologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off analog: kemudahan tuning biasanya berbanding terbalik dengan linearitas THD dan lantai derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kriteria bobot: pilih SC untuk tuning luas presisi tinggi ($f_c/f_{clk}$ eksak); pilih RC diskrit untuk SNR $>100\text{ dB}$; pilih $g_m$-C untuk synthesizer analog/frekuensi MHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sistem analisis getaran beresolusi 24-bit ($110\text{ dB}$ SNR) dengan $f_c$ tetap, filter MFB RC diskrit (OPA2134 + kapasitor C0G) mutlak unggul dibanding SC ($\sim 80\text{ dB}$). Untuk generator fungsi sweep 10 dekade hemat biaya, filter $g_m$-C/OTA lebih praktis. Latihan: Tentukan teknologi filter terbaik untuk instrumen portable uji audio otomatis 12-bit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemilihan tahap analog front-end, bukan arsitektur DSP penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan filter analog terprogram sebelum masuk ke fondasi osilator pada Bab 11. Sumber: Franco, S. (2015), Design with Operational Amplifiers (4th ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memilih filter SC semata-mata karena jumlah komponen kecil pada papan audio hi-fi tanpa menyadari residu clock feedthrough.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Matriks Perbandingan dan Pemilihan Topologi Filter Aktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh keluarga filter aktif (Bab 1–9) dalam satu kerangka keputusan terpadu sebelum beralih ke bagian kedua buku: Oscillator.</p>
  <details>
  <summary><h3>A. Matriks Evaluasi Sallen-Key vs MFB vs KHN vs Tow-Thomas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan parameter kuantitatif utama keempat arsitektur biquad paling populer di industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur biquad yang paling memenuhi kendala $Q$, penguatan, jumlah op-amp, dan kekebalan EMI.</p>
  <h4>Poin bahasan</h4><p>Perbandingan jumlah op-amp (1 vs 3), rentang $Q$ praktis, impedansi masukan/keluaran, pembalikan fasa, kemampuan *stopband feedthrough*, dan kemudahan tuning.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasa keluaran DC: Sallen-Key ($0^\circ$), MFB ($180^\circ$), KHN (menyediakan ketiganya), Tow-Thomas ($0^\circ/180^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat pemilihan: $Q < 3$ & $H_0=1$ $\to$ Sallen-Key; $Q \le 10$ & butuh tolak EMI $\to$ MFB; $Q > 10$ atau tuning independen $\to$ DABP/KHN/Tow-Thomas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Proyek membutuhkan BPF $f_0=1{,}2\text{ kHz}$, $Q=18$, dan $H_0=2$ dengan dua op-amp tersisa pada paket quad TL074/OPA4134. Sallen-Key dan MFB gagal karena $Q$ terlalu tinggi dan sensitivitas buruk; DABP (Subbab 3.E) memenuhi tepat dengan 2 op-amp dan gain bawaan $H_0=2$. Latihan: Tentukan topologi terbaik untuk AAF ADC orde-2 $f_c=20\text{ kHz}$, $Q=0{,}707$, $H_0=1$ di dekat konverter DC-DC switching.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup filter aktif berbasis Current-Feedback Amplifier (CFA) kecepatan tinggi $>50\text{ MHz}$.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan seluruh materi Bab 2, 3, dan 4. Sumber: Analog Devices Basic Linear Design Bab 8; Karki, J. (2002), TI SLOA024B.</p>
  <h4>Kesalahan umum</h4><p>Memilih Sallen-Key karena paling dikenal untuk semua proyek tanpa mengecek risiko feedthrough atau batas $Q$.</p>
  </details>
  <details>
  <summary><h3>B. Panduan Cepat Pemilihan Kapasitor dan Resistor Presisi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum spesifikasi komponen pasif yang menentukan kestabilan frekuensi dan distorsi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi dielektrik kapasitor (C0G/NP0, MKP, MKT) dan jenis resistor (thin-film, metal-film) sesuai target akurasi dan THD.</p>
  <h4>Poin bahasan</h4><p>Perbandingan koefisien suhu (ppm/$^\circ$C), koefisien tegangan (VCR), absorpsi dielektrik (DA), dan toleransi standar; larangan memakai keramik Kelas 2 (X7R/Z5U) pada jalur sinyal presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>C0G/NP0: kapasitor keramik Kelas 1 dengan drift $\le \pm 30\text{ ppm}/^\circ\text{C}$ dan hampir nol koefisien tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pergeseran frekuensi akibat drift $T$: $\Delta f_0/f_0 \approx -(\text{TC}_R + \text{TC}_C)\Delta T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Filter memakai resistor metal-film $50\text{ ppm}/^\circ\text{C}$ dan kapasitor C0G $30\text{ ppm}/^\circ\text{C}$. Pada kenaikan suhu $\Delta T = 40^\circ\text{C}$, pergeseran total $f_0$ hanya $(80\times 10^{-6})\times 40 = 0{,}32\%$. Sebaliknya dengan X7R ($\pm 15\%$), $f_0$ bisa bergeser jauh melampaui lebar pita filter $Q=10$. Latihan: Hitung pergeseran $f_0$ pada $\Delta T = 60^\circ\text{C}$ untuk kombinasi thin-film $15\text{ ppm}/^\circ\text{C}$ dan C0G $30\text{ ppm}/^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai C0G praktis terbatas hingga sekitar $100\text{ nF}$ (SMD) sehingga untuk $C \ge 100\text{ nF}$ dipakai film polipropilena (MKP).</p>
  <h4>Keterkaitan</h4><p>Berlaku untuk seluruh rangkaian filter (Bab 1–9) maupun jaringan penentu frekuensi osilator (Bab 11–18). Sumber: Analog Devices Basic Linear Design Bab 8; Karki, J. (2002), TI SLOA024B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan biaya BOM dengan mengganti kapasitor film/C0G menjadi X7R pada filter audio/notch.</p>
  </details>
  <details>
  <summary><h3>C. Validasi Domain Frekuensi (AC) dan Stabilitas (Transient)</h3></summary>
  <p><strong>Catatan:</strong> Prosedur cek silang di laboratorium menggunakan generator sinyal, osiloskop, atau bode plotter sebelum masuk produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan protokol pengukuran kurva magnitudo, titik $-3\text{ dB}$, fasa, dan overshoot langkah pada prototipe filter aktif.</p>
  <h4>Poin bahasan</h4><p>Pengukuran sapuan sinus (frequency sweep) manual maupun otomatis; pengukuran step-response dengan gelombang kotak $f_{\text{sq}} \ll f_c$; cara membedakan *ringing* akibat $Q$ desain vs osilasi parasitik op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>Bode magnitude error: selisih (dB) antara respons terukur dan fungsi alih ideal pada frekuensi kunci ($0{,}1 f_c, f_c, 2 f_c, 10 f_c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Butterworth orde-2, pada $f=f_c$ wajib terukur $-3{,}0\text{ dB}$ dan fasa $-90^\circ$; pada $f=10 f_c$ wajib terukur $-40\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Prototipe Sallen-Key $f_c=1{,}0\text{ kHz}$ diuji dengan gelombang kotak $100\text{ Hz}$ ($1\text{ V}_{pp}$). Terukur overshoot $4{,}5\%$ (sesuai teori $4{,}3\%$) dan tidak ada riak berfrekuensi tinggi (MHz) pada tepi naik. Latihan: Susun tabel uji 5 titik frekuensi untuk memverifikasi BPF $f_0=2\text{ kHz}$, $Q=4$ ($f_L=1{,}76\text{ kHz}, f_H=2{,}26\text{ kHz}$).</p>
  <h4>Batas Cakupan</h4><p>Prosedur uji produksi massal otomatis (ATE) tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 19 (Simulasi SPICE, Layout, dan Troubleshooting). Sumber: Analog Devices Basic Linear Design Bab 8; Karki, J. (2002), TI SLOA024B.</p>
  <h4>Kesalahan umum</h4><p>Memakai probe osiloskop $1\times$ (kapasitansi kabel $\sim 100\text{ pF}$) langsung pada simpul berimpedansi tinggi sehingga memicu osilasi.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Anggaran Biaya, Daya, dan Luas PCB</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan jejak desain filter orde-4 diskrit vs IC terintegrasi untuk produksi skala kecil hingga menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat analisis trade-off biaya komponen, konsumsi arus diam ($I_q$), dan luas PCB antara arsitektur dual/quad op-amp.</p>
  <h4>Poin bahasan</h4><p>Keuntungan pemakaian paket quad (OPA4134/TL074) untuk menghemat luas papan; perhitungan disipasi daya $P = V_{cc}\cdot I_q$; pertimbangan ketersediaan stok komponen (second-source).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya statis paket: $P_q = (V_+ - V_-) \times (N_{\text{kanal}} \times I_{q,\text{kanal}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2 saluran OPA2134 ($I_q\approx 4\text{ mA/ch}$) pada $\pm 15\text{ V}$ ($30\text{ V}$ total): $P_q = 30 \times 8\text{ mA} = 240\text{ mW}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Membandingkan filter orde-4 memakai dua tahap Sallen-Key dengan satu TL072 ($I_q=1{,}4\text{ mA/ch}$ pada $\pm 15\text{ V} \Rightarrow 84\text{ mW}$) melawan satu NE5532 ($I_q=4\text{ mA/ch} \Rightarrow 240\text{ mW}$). TL072 menghemat $156\text{ mW}$ daya statis, sedangkan NE5532 unggul pada rapat derau ($5\text{ nV}/\sqrt{\text{Hz}}$ vs $37\text{ nV}/\sqrt{\text{Hz}}$). Latihan: Hitung daya statis 2 paket TL072H ($I_q=0{,}94\text{ mA/ch}$) pada $\pm 12\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Harga satuan komponen tidak dibahas secara spesifik karena fluktuasi pasar distributor.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke spesifikasi komponen primer di Bab 19. Sumber: Analog Devices Basic Linear Design Bab 8; Karki, J. (2002), TI SLOA024B.</p>
  <h4>Kesalahan umum</h4><p>Memakai paket dual/quad op-amp yang pinnya tidak terpakai dalam kondisi mengambang (floating) tanpa dirangkai sebagai buffer ke virtual ground.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Menuju Osilator: Menggeser Kutub ke Sumbu Imajiner</h3></summary>
  <p><strong>Catatan:</strong> Jembatan konseptual yang menunjukkan bagaimana filter aktif menjadi osilator ketika $Q\to\infty$ atau umpan balik positif mendominasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan transisi matematis dari filter aktif stabil ($\text{Re}(s) < 0$) menuju osilator sinus ($\text{Re}(s) = 0$) melalui peningkatan umpan balik positif.</p>
  <h4>Poin bahasan</h4><p>Pergerakan kutub pada bidang-s saat $K$ pada Sallen-Key atau $R_Q$ pada KHN dinaikkan; kesamaan matematis kriteria Barkhausen dan titik kutub imajiner murni; perlunya mekanisme pembatas amplitudo non-linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi batas osilasi: $\text{Re}(s_p) = 0$ ($s_p = \pm j\omega_0$), identik dengan $Q \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada Sallen-Key equal-component, saat $K = 3$, penyebut menjadi $s^2 + \omega_0^2 = 0$, sehingga akar berada di $s = \pm j\omega_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada State-Variable/KHN dengan frekuensi tengah $f_0=1\text{ kHz}$, menaikkan faktor $Q$ dari $1$ ke $10$ ke $\infty$ menggeser bagian real kutub $\sigma = -\omega_0/(2Q)$ dari $-3142\text{ rad/s}$ ke $-314\text{ rad/s}$ hingga $0\text{ rad/s}$. Latihan: Hitung lokasi pasangan kutub kompleks $s = -\sigma \pm j\omega_d$ untuk $f_0=2\text{ kHz}$ dan $Q=0{,}7071, 5, \infty$.</p>
  <h4>Batas Cakupan</h4><p>Detail dinamika awal osilasi (*start-up*) dan stabilisasi amplitudo dikupas lengkap mulai Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bagian I (Filter Aktif, Bab 1–10) dan membuka Bagian II (Oscillator, Bab 11–18). Sumber: Analog Devices Basic Linear Design Bab 8; Karki, J. (2002), TI SLOA024B.</p>
  <h4>Kesalahan umum</h4><p>Mengira osilator sinus cukup disetel tepat di $K=3{,}000$ tanpa rangkaian AGC/pembatas non-linear (toleransi komponen nyata akan membuat osilasi mati atau kliping keras).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Fondasi Osilator Sinusoidal dan Kriteria Barkhausen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah prinsip dasar pembangkitan gelombang periodik tanpa sinyal masukan eksternal berdasarkan catatan aplikasi TI SLOA060.</p>
  <details>
  <summary><h3>A. Kriteria Osilasi Barkhausen pada Domain Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penguatan lingkar terbuka $A\beta(j\omega)$ sebagai syarat perlu untuk osilasi berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan memverifikasi kriteria Barkhausen ($|A\beta(j\omega_0)| = 1$ dan $\angle A\beta(j\omega_0) = 0^\circ$ atau $360^\circ$) pada loop umpan balik positif.</p>
  <h4>Poin bahasan</h4><p>Model blok penguat $A$ dan jaringan umpan balik $\beta$; persamaan fungsi alih lingkar tertutup $A_{CL}=A/(1-A\beta)$; pembedaan antara *start-up* ($|A\beta|>1$) dan kondisi tunak ($|A\beta|=1$); catatan bahwa Barkhausen adalah syarat perlu, bukan selalu cukup (sesuai TI SLOA060).</p>
  <h4>Definisi &amp; notasi</h4><p>Loop gain $T(j\omega) = A(j\omega)\beta(j\omega)$; frekuensi osilasi $\omega_0$ adalah frekuensi saat geseran fasa total tepat kelipatan $360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk umpan balik positif: $A\beta(j\omega_0) = 1\angle 0^\circ$. Untuk penguat inverting ($-180^\circ$): jaringan $\beta$ wajib menyumbang $-180^\circ$ sehingga $A\beta(j\omega_0) = 1\angle -180^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika jaringan umpan balik RC menghasilkan atenuasi $\beta = 1/3$ dan fasa $0^\circ$ pada $f_0=1\text{ kHz}$, maka penguatan penguat non-inverting $A$ wajib bernilai sedikit di atas $3{,}0$ (mis. $3{,}15$) saat start-up agar osilasi tumbuh dari derau termal, lalu turun tepat ke $3{,}00$ saat amplitudo tunak. Latihan: Tentukan nilai $|A|$ minimum untuk start-up jika $\beta = -1/29$ pada $f_0=2\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis ruang keadaan (state-space) non-linear penuh atau teori bifurkasi Hopf secara formal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kutub imajiner pada Subbab 10.E menuju implementasi osilator Wien (Bab 12), Phase-Shift (Bab 13), dan LC (Bab 15). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mendesain $|A\beta| = 1{,}000$ tepat di nilai teoretis tanpa margin start-up; toleransi komponen menyebabkan osilasi gagal dimulai.</p>
  </details>
  <details>
  <summary><h3>B. Dinamika Start-Up, Pertumbuhan Amplitudo, dan Derau Awal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana osilasi tumbuh dari derau termal atau transien catu daya dan mengapa waktu tunak dipengaruhi oleh $|A\beta|-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan perilaku pertumbuhan eksponensial amplitudo awal osilator berdasarkan posisi kutub bidang kanan ($\sigma > 0$).</p>
  <h4>Poin bahasan</h4><p>Posisi kutub kompleks $s = +\sigma \pm j\omega_0$; hubungan margin gain start-up (umumnya $5\%\text{--}15\%$) terhadap waktu bangun (*start-up time*) dan distorsi THD tunak; pengaruh transien power-on.</p>
  <h4>Definisi &amp; notasi</h4><p>Envelope pertumbuhan eksponensial: $v(t) = V_{\text{init}} e^{+\sigma t} \cos(\omega_0 t)$ selama tahap linear.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai amplitudo $V_p$ dari derau awal $V_{\text{init}}$, waktu start-up linier $t_{\text{start}} \approx \frac{1}{\sigma}\ln\left(\frac{V_p}{V_{\text{init}}}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika osilator $f_0=1\text{ kHz}$ memiliki margin start-up yang memberi $\sigma=100\text{ s}^{-1}$, waktu untuk tumbuh dari derau $V_{\text{init}}=10\,\mu\text{V}$ ke $V_p=5\text{ V}$ adalah $t_{\text{start}} \approx \frac{1}{100}\ln(5\times 10^5) = 0{,}131\text{ s}$. Jika margin terlalu kecil ($\sigma=10\text{ s}^{-1}$), start-up memakan waktu $1{,}3\text{ s}$. Latihan: Hitung $t_{\text{start}}$ jika $\sigma=250\text{ s}^{-1}$ untuk $V_p=3\text{ V}$ dari $V_{\text{init}}=50\,\mu\text{V}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus hanya berlaku pada daerah linear sebelum rangkaian pembatas amplitudo aktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat untuk memahami tradeoff stabilisasi AGC (Bab 12). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasang margin start-up $|A\beta|=2{,}0$ pada osilator sinus presisi sehingga gelombang keluaran membentur rel catu menjadi gelombang kotak.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Slew Rate dan GBW Op-Amp terhadap Kemurnian Sinus</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi batas frekuensi dan amplitudo keluaran maksimum sebelum sinus mengalami distorsi segitiga (slew-rate limiting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi pemilihan op-amp pada osilator berdasarkan syarat Slew Rate ($\text{SR} > 2\pi V_p f_0$) dan GBW (sesuai TI SLOA060).</p>
  <h4>Poin bahasan</h4><p>Mekanisme *slewing* saat turunan maksimum gelombang sinus melebihi SR op-amp; pergeseran frekuensi osilasi akibat fasa ekstra dari kutub dominan op-amp; komparasi TL072, NE5532, dan OPA2134.</p>
  <h4>Definisi &amp; notasi</h4><p>Full-power bandwidth (FPBW): frekuensi sinus tertinggi yang dapat diayunkan op-amp pada amplitudo puncak $V_p$ tanpa distorsi slew-rate.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{FPBW} = \frac{\text{SR}}{2\pi V_p}$ atau syarat $\text{SR} \ge 2\pi V_p f_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Osilator sinus $f_0=100\text{ kHz}$ dengan amplitudo $V_p=10\text{ V}$ memerlukan $\text{SR} \ge 2\pi(10^5)(10) = 6{,}28\text{ V}/\mu\text{s}$. Op-amp NE5532 ($9\text{ V}/\mu\text{s}$) berada di batas tipis, sedangkan TL072 ($13\text{ V}/\mu\text{s}$) dan OPA2134 ($20\text{ V}/\mu\text{s}$) menyediakan margin aman. Latihan: Hitung FPBW untuk NE5532 ($9\text{ V}/\mu\text{s}$) pada $V_p=5\text{ V}$ dan $V_p=12\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas op-amp video/RF kecepatan tinggi di atas $100\text{ MHz}$.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan evaluasi THD di Bab 12 dan Bab 19. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai LM358 (SR $\approx 0{,}3\text{--}0{,}6\text{ V}/\mu\text{s}$) untuk osilator $20\text{ kHz}$ $10\text{ V}_p$ yang langsung mendistorsi sinus menjadi segitiga.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Osilator: RC, LC, Kristal, dan Relaksasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan domain frekuensi kerja, kestabilan frekuensi, dan akurasi dari setiap keluarga osilator elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih keluarga osilator yang tepat (RC, LC, kristal kuarsa, atau relaksasi) berdasarkan rentang frekuensi dan toleransi ppm.</p>
  <h4>Poin bahasan</h4><p>RC audio/sub-MHz (Wien, Phase-Shift, Quadrature); LC RF/menengah ($100\text{ kHz}\text{--}500\text{ MHz}$, Colpitts, Hartley, Clapp); kristal kuarsa (akurasi tinggi $10\text{--}50\text{ ppm}$); relaksasi (gelombang kotak/segitiga non-sinusoidal).</p>
  <h4>Definisi &amp; notasi</h4><p>Kestabilan frekuensi jangka pendek (phase noise / jitter) dan jangka panjang (drift ppm/$^\circ$C dan aging ppm/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor kualitas efektif $Q$ menentukan laju perubahan fasa terhadap frekuensi: $S_F = \left|\frac{d\phi}{d\omega/\omega_0}\right| = 2Q$ (semakin tinggi $Q$, semakin kecil jitter dan drift).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada Wien Bridge ($Q\approx 1/3$), kemiringan fasa hanya $S_F \approx 0{,}67\text{ rad}$; pada LC ($Q=50$), $S_F=100\text{ rad}$; sedangkan kristal kuarsa ($Q=50.000$) mencapai $S_F=100.000\text{ rad}$. Karena itu, kristal kuarsa puluhan ribu kali lebih kebal terhadap gangguan fasa op-amp dibanding osilator RC. Latihan: Tentukan keluarga osilator terbaik untuk (a) generator audio $20\text{ Hz}\text{--}20\text{ kHz}$, (b) jam RTC $32{,}768\text{ kHz}$, dan (c) pemancar lokal $100\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Osilator PLL (Phase-Locked Loop) dan sintesis digital langsung (DDS) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi bagi Bab 12 (Wien), Bab 13 (Phase-Shift & Quadrature), Bab 15 (LC), Bab 16 (Kristal), dan Bab 17 (Relaksasi). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai osilator RC sebagai referensi baud rate komunikasi UART tanpa kalibrasi karena drift suhu melebihi toleransi $\pm 2\%$.</p>
  </details>
  <details>
  <summary><h3>E. Metode Pemutusan Loop (Loop-Breaking) untuk Analisis Simulasi</h3></summary>
  <p><strong>Catatan:</strong> Teknik simulasi SPICE dan analisis analitis untuk memprediksi frekuensi serta margin gain osilator sebelum perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik *loop-breaking* dengan sumber uji $V_{\text{test}}$ (sesuai TI SLOA060) untuk membaca plot Bode $T(j\omega)=A\beta(j\omega)$.</p>
  <h4>Poin bahasan</h4><p>Aturan pemutusan loop di titik berimpedansi keluaran rendah agar tidak mengganggu pembebanan; penyisipan injeksi AC (atau metode Middlebrook); pembacaan titik lintasan fasa $0^\circ$ (atau $-180^\circ$) serta nilai $|T(j\omega_0)|$ di titik itu.</p>
  <h4>Definisi &amp; notasi</h4><p>Return ratio / loop gain $T(s) = -V_{\text{ret}}(s)/V_{\text{test}}(s)$ pada titik pemutusan loop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat osilasi: pada $f_0$ di mana $\angle T(j\omega_0) = 0^\circ$ (loop positif), wajib terukur $|T(j\omega_0)| > 1$ ($>0\text{ dB}$) untuk start-up.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada analisis Wien Bridge yang diputus tepat di keluaran op-amp, injeksi $V_{\text{test}}=1\text{ V}_{ac}$ menghasilkan fasa $0^\circ$ tepat di $f_0=1{,}59\text{ kHz}$ dengan magnitudo $+0{,}8\text{ dB}$ ($1{,}10\times$). Artinya, osilasi akan tumbuh stabil hingga rangkaian AGC menekan penguatan turun sebesar $-0{,}8\text{ dB}$. Latihan: Jelaskan mengapa titik pemutusan loop tidak boleh diletakkan tepat di simpul masukan inverting yang berimpedansi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis harmonik balance untuk RF daya tinggi.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke simulasi SPICE <code>.ac</code> dan <code>.tran</code> pada Bab 19. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memutus loop di simpul berimpedansi tinggi sehingga memutus jalur pembebanan asli dan menghasilkan prediksi $f_0$ yang keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Wien Bridge Oscillator dan Teknik Stabilisasi Amplitudo</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas arsitektur osilator audio paling klasik — Wien Bridge — beserta enam metode praktis menjaga kemurnian sinus (THD rendah).</p>
  <details>
  <summary><h3>A. Penurunan Fungsi Alih Jaringan Lead-Lag Jembatan Wien</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi resonansi $\omega_0$ dan faktor atenuasi $\beta=1/3$ dari kombinasi RC seri dan RC paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi alih $\beta(s)$ jaringan jembatan Wien dan membuktikan syarat penguatan minimum $A = 3$.</p>
  <h4>Poin bahasan</h4><p>Impedansi lengan seri $Z_s = R_1 + 1/(sC_1)$ dan lengan paralel $Z_p = R_2 \parallel 1/(sC_2)$; kondisi khusus sama komponen ($R_1=R_2=R, C_1=C_2=C$); respons band-pass ber-$Q$ rendah ($Q=1/3$); geseran fasa $0^\circ$ tepat di $\omega_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta(s) = \frac{Z_p}{Z_s + Z_p}$; pada $s=j\omega_0$, $\beta(j\omega_0) = 1/3 \angle 0^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Umum: $\omega_0 = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}$. Untuk $R_1=R_2=R, C_1=C_2=C$: $f_0 = \frac{1}{2\pi R C}$ dan syarat $A = 1 + R_f/R_g = 3 \Rightarrow R_f = 2 R_g$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Wien Bridge pada $f_0=1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$. Diperoleh $R = 1/(2\pi\times 1000\times 10^{-8}) = 15{,}915\text{ k}\Omega$ ($15{,}8\text{ k}\Omega$ E96). Penguatan disetel sedikit di atas 3 untuk start-up: pilih $R_g=10\text{ k}\Omega$ dan $R_f=21{,}5\text{ k}\Omega$ ($A=3{,}15$). Latihan: Hitung $f_0$ dan $\beta(j\omega_0)$ jika $R_1=2R_2=20\text{ k}\Omega$ dan $C_1=C_2=10\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kompensasi fasa op-amp di atas $100\text{ kHz}$.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung dari syarat Barkhausen Bab 11 dan kembaran Sallen-Key $K=3$ Bab 2. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memilih $R_f=20\text{ k}\Omega$ dan $R_g=10\text{ k}\Omega$ toleransi $1\%$ tanpa pembatas amplitudo (bila rasio jatuh di $2{,}98$, osilasi mati; bila naik ke $3{,}02$, gelombang kliping).</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi Amplitudo Menggunakan Lampu Pijar (Hewlett-Packard 200A)</h3></summary>
  <p><strong>Catatan:</strong> Mengulas prinsip klasik termal resistansi positif (PTC) dari filamen tungsten lampu pijar mini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva $R(I)$ filamen tungsten dan memilih rasio $R_f/R_{\text{lamp}}$ agar amplitudo stabil dengan THD sangat rendah.</p>
  <h4>Poin bahasan</h4><p>Konstanta waktu termal filamen ($\tau_{\text{th}} \gg 1/f_0$ sehingga tidak mengikuti siklus instan AC); penggunaan lampu tipe #327 atau #7381; kelemahan pada frekuensi sangat rendah ($<20\text{ Hz}$ di mana filamen ikut berkedip termal dan menaikkan THD) serta konsumsi daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Positive Temperature Coefficient (PTC): resistansi lampu naik seiring naiknya suhu filamen akibat daya RMS yang diserap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat tunak, $R_{\text{lamp}} = R_f/2$, sehingga $A = 1 + R_f/R_{\text{lamp}} = 3{,}00$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah lampu pijar mini memiliki resistansi dingin $R_{\text{dingin}} \approx 45\ \Omega$ dan mencapai $R_{\text{panas}} = 250\ \Omega$ pada arus RMS $10\text{ mA}$. Dengan memilih $R_f = 500\ \Omega$ ($510\ \Omega$ E24), saat start-up $A = 1 + 510/45 = 12{,}3$ (start-up cepat), lalu melandai hingga tepat $A=3$ saat arus lewat lampu mencapai $\sim 10\text{ mA}$ ($V_p \approx 3{,}6\text{ V}$). Latihan: Hitung tegangan RMS keluaran saat $R_f=1\text{ k}\Omega$ dan lampu mencapai $500\ \Omega$ pada $15\text{ mA}_{\text{rms}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk sistem baterai berdaya ultra-rendah atau frekuensi subsonik $<20\text{ Hz}$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke teknik elektronik modern seperti pembatas dioda (Subbab 12.C) dan JFET AGC (Subbab 12.D). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai lampu pijar terlalu besar sehingga op-amp audio tidak sanggup memasok arus RMS pemanasan filamen.</p>
  </details>
  <details>
  <summary><h3>C. Pembatas Amplitudo dengan Dioda Anti-Paralel (Soft Clipping)</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian pembatas dioda cepat dan murah pada cabang umpan balik $R_f$ untuk menjaga amplitudo konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pasangan resistor seri-paralel bersama dua dioda 1N4148 agar amplitudo keluaran terkunci di level yang diinginkan dengan THD kompromi.</p>
  <h4>Poin bahasan</h4><p>Pecah $R_f$ menjadi $R_{f1}$ (start-up, memberi $A > 3$) dan cabang paralel $R_{f2}$ yang diseri dengan dioda anti-paralel; kompromi THD ($\sim 0{,}5\%\text{--}2\%$) vs kesederhanaan biaya dan kecepatan tanggap.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan lutut (knee voltage) dioda silikon $V_D \approx 0{,}6\text{--}0{,}65\text{ V}$ pada arus kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat dioda menghantar, penguatan puncak turun menjadi $A_{\text{clip}} = 1 + (R_{f1} + (R_{f2}\parallel R_{\text{din}}))/R_g < 3$. Untuk batas lembut, pilih $R_{f2} \approx 3\text{--}5 \times R_{f1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan $R_g=10\text{ k}\Omega$, $R_{f1}=22\text{ k}\Omega$ ($A_{\text{start}}=3{,}20$), dan $R_{f2}=100\text{ k}\Omega$ seri dengan sepasang 1N4148. Saat tegangan di atas $R_{f1}$ melampaui $\sim 0{,}65\text{ V}$ ($V_{out,p} \approx 0{,}65\times(3{,}2/2{,}2) \approx 0{,}95\text{ V}$ atau dinaikkan lewat divider/resistor seri), $R_{f1}\parallel R_{f2} = 18{,}03\text{ k}\Omega$ sehingga $A_{\text{clip}}=2{,}80 < 3$. Latihan: Tentukan berapa pasang dioda seri untuk mendapatkan amplitudo puncak sekitar $V_p \approx 3{,}0\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>THD tidak dapat turun di bawah $\sim 0{,}1\%$ karena pembatas memotong puncak sinus secara langsung setiap siklus.</p>
  <h4>Keterkaitan</h4><p>Menjadi versi hemat biaya dibanding AGC JFET pada Subbab 12.D. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dioda anti-paralel langsung melintasi $R_f$ tanpa resistor seri $R_{f2}$, yang menghasilkan *hard clipping* dan THD $>5\%$.</p>
  </details>
  <details>
  <summary><h3>D. AGC Berbasis JFET sebagai Resistor Terkendali Tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mencapai THD ultra-rendah ($<0{,}01\%$) dengan memanfaatkan kanal drain-source JFET pada daerah triode/ohmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang loop AGC penyearah puncak + integrator lambat yang mengemudikan gate JFET (mis. J113 atau 2N5457) sebagai elemen kendali penguatan.</p>
  <h4>Poin bahasan</h4><p>Pengoperasian JFET di daerah ohmik ($V_{DS} \ll |V_P|$); linearisasi umpan balik dengan resistor $R_{lin}$ menghubungkan $V_D$ ke $V_G$ (membagi dua $V_{DS}$); penentuan konstanta waktu integrator agar riak DC di gate tidak memodulasi amplitudo.</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{ds} \approx \frac{r_{ds(on)}}{1 - V_{GS}/V_P}$ untuk $V_{GS} < 0$ (n-channel JFET) dan $V_{DS} \approx 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menekan distorsi harmonik genap ($HD_2$), tambahkan dua resistor bernilai sama (mis. $100\text{ k}\Omega$) dari drain dan source ke gate agar $v_{gs} = v_{ds}/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $R_f = 20\text{ k}\Omega$, $R_g = 9{,}1\text{ k}\Omega$ diseri dengan JFET n-channel ($r_{ds(on)} \approx 100\ \Omega$). Pada saat start-up ($V_{GS}=0$), $A = 1 + 20/9{,}2 = 3{,}17$. Setelah keluaran mencapai target $V_p=5\text{ V}$, penyearah mengatur $V_{GS}$ negatif hingga $r_{ds}=900\ \Omega$, menghasilkan $R_g+r_{ds}=10{,}0\text{ k}\Omega$ dan $A=3{,}00$. Latihan: Hitung konstanta waktu $RC$ penapis AGC jika frekuensi osilasi minimum $f_{\min}=20\text{ Hz}$ (target $\tau \ge 10/f_{\min}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas AGC digital menggunakan potensiometer I2C.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pengujian THD laboratorium pada Bab 19. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Melupakan linearisasi $v_{ds}/2$ ke gate JFET sehingga distorsi harmonik kedua ($HD_2$) tetap di atas $0{,}2\%$.</p>
  </details>
  <details>
  <summary><h3>E. Wien Bridge Ter-tuning Lebar dengan Potensiometer Ganda</h3></summary>
  <p><strong>Catatan:</strong> Merancang generator sinyal audio $20\text{ Hz}\text{--}20\text{ kHz}$ yang disapu melalui pergantian sakelar kapasitor dekade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang jaringan penyapu frekuensi 3 dekade menggunakan dual-ganged potentiometer dan sakelar range kapasitor.</p>
  <h4>Poin bahasan</h4><p>Penggunaan resistor pengaman seri $R_{\min}$ agar $f_{\max}$ tetap terbatas dan op-amp tidak terbebani saat pot di posisi nol; efek ketidakcocokan (tracking error) antara kedua jalur potensiometer ganda terhadap syarat $A=3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tracking error potensiometer ganda: rasio resistansi $k = R_1/R_2$ yang berubah sepanjang sudut putar; pada $R_1=kR_2, C_1=C_2$, syarat penguatan menjadi $A = 2 + k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_{\max} = \frac{1}{2\pi R_{\min} C}$, $f_{\min} = \frac{1}{2\pi (R_{\min}+R_{\text{pot}}) C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk satu dekade $200\text{ Hz}\text{--}2\text{ kHz}$ dengan $C=10\text{ nF}$: $R_{\min} = 1/(2\pi\times 2000\times 10^{-8}) = 7{,}96\text{ k}\Omega$, dan $R_{\max} = 79{,}6\text{ k}\Omega$, sehingga $R_{\text{pot}} \approx 72\text{ k}\Omega$ (standar $100\text{ k}\Omega$). Untuk berpindah ke $20\text{--}200\text{ Hz}$ cukup ganti $C$ menjadi $100\text{ nF}$. Latihan: Tentukan nilai $R_{\text{min}}$ dan $C$ untuk rentang $1\text{ kHz}\text{--}10\text{ kHz}$ dengan $R_{\text{pot}}=10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas motorisasi servo atau kontrol digital untuk penyapuan frekuensi.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan penggunaan op-amp berimpedansi masukan FET tinggi (TL072/OPA2134). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai resistor potensiometer $1\text{ M}\Omega$ tanpa buffer yang rawan menangkap dengung $50/60\text{ Hz}$ dan menggeser $f_0$ akibat kapasitansi tangan.</p>
  </details>
  <details>
  <summary><h3>F. Termistor NTC dan Stabilisasi Amplitudo Presisi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penggunaan termistor NTC (ditempatkan di lengan umpan balik $R_f$) sebagai alternatif modern dari lampu pijar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang loop penstabil amplitudo Wien Bridge menggunakan termistor NTC pada lengan $R_f$ dan membandingkan kestabilannya terhadap suhu lingkungan.</p>
  <h4>Poin bahasan</h4><p>Kebalikan lampu pijar (PTC di $R_g$), termistor NTC ditempatkan paralel atau menggantikan $R_f$; konstanta waktu termal NTC; risiko sensitivitas terhadap suhu ruang (ambient temperature drift) yang menyebabkan amplitudo ikut berubah saat papan memanas.</p>
  <h4>Definisi &amp; notasi</h4><p>Negative Temperature Coefficient (NTC): $R(T) = R_0 \exp[B(1/T - 1/T_0)]$, resistansi turun saat arus pemanasan naik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat amplitudo naik, daya di NTC naik $\to$ suhu NTC naik $\to$ $R_f$ turun $\to$ penguatan $A = 1 + R_f/R_g$ turun kembali ke $3{,}00$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah termistor NTC bead memiliki resistansi $R_f = 2{,}5\text{ k}\Omega$ pada kondisi dingin ($R_g=1\text{ k}\Omega \Rightarrow A_{\text{start}}=3{,}5$) dan turun ke $2{,}0\text{ k}\Omega$ saat menyerap daya $10\text{ mW}$ ($V_{\text{rms}} = \sqrt{0{,}01\times 2000} = 4{,}47\text{ V}_{\text{rms}}$ pada $R_f$, atau $V_{out,\text{rms}} = 6{,}71\text{ V}_{\text{rms}}$). Latihan: Bandingkan pengaruh kenaikan suhu ruang $+20^\circ\text{C}$ pada amplitudo osilator NTC dibanding pembatas dioda.</p>
  <h4>Batas Cakupan</h4><p>Tidak dianjurkan untuk alat ukur lapangan dengan rentang suhu ekstrem ($-20^\circ\text{C}\text{--}60^\circ\text{C}$) tanpa kompensasi suhu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum metode AGC Wien Bridge (Subbab 12.B–12.D). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan termistor NTC di dekat regulator tegangan panas pada PCB sehingga amplitudo keluaran merosot seiring waktu pemanasan alat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Osilator Phase-Shift, Quadrature, dan Bubba</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah keluarga osilator RC inverting dan multi-op-amp yang menghasilkan gelombang sinus tunggal maupun pasangan fasa $90^\circ$ (sin/cos).</p>
  <details>
  <summary><h3>A. RC Phase-Shift Oscillator Tiga Seksi (Op-Amp Inverting)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan frekuensi osilasi dan faktor atenuasi $1/29$ dari tiga tangga RC terkopel tanpa buffer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang RC Phase-Shift Oscillator tiga seksi identik ($R, C$) lengkap dengan kompensasi pembebanan $R_{\text{in}}$ tahap inverting.</p>
  <h4>Poin bahasan</h4><p>Kesalahpahaman umum ($60^\circ$ per tahap hanya berlaku bila dibuffer); pembebanan timbal balik tiga jaringan RC menghasilkan $f_0 = 1/(2\pi RC\sqrt{6})$ dan $|A|=29$; keharusan menjadikan $R_1$ (input inverting) sebagai bagian dari resistor terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan CR (high-pass) tiga tingkat identik menghasilkan geseran fasa $-180^\circ$ tepat pada $\omega_0 = \frac{1}{\sqrt{6} RC}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi R C \sqrt{6}}$; penguatan inverting minimum $|A| = \frac{R_f}{R_1} = 29$ (disarankan $30\text{--}33$ saat start-up dengan pembatas dioda).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Phase-Shift Oscillator pada $f_0=1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$. Diperoleh $R = 1/(2\pi\times 1000\times 10^{-8}\sqrt{6}) = 6{,}497\text{ k}\Omega$ ($6{,}49\text{ k}\Omega$ E96). Pasang $R_1 = 6{,}49\text{ k}\Omega$ sebagai masukan inverting sekaligus elemen terakhir tangga RC, dan $R_f = 30\times 6{,}49\text{ k}\Omega = 194{,}7\text{ k}\Omega$ ($200\text{ k}\Omega$ E24). Latihan: Hitung $f_0$ dan $R_f$ untuk $C=4{,}7\text{ nF}$ dan $R=10\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak efisien pada frekuensi di atas $50\text{ kHz}$ karena kebutuhan $|A|=29$ menuntut $\text{GBW} \gg 29 f_0$.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perbedaan nyata antara jaringan pasif terkopel dan terbuffer (Subbab 13.B). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor ketiga bernilai $R$ lalu menghubungkannya ke masukan inverting dengan $R_1 = R$ lagi tanpa membuang resistor ketiga, sehingga resistansi efektif menjadi $2R$.</p>
  </details>
  <details>
  <summary><h3>B. Buffered Phase-Shift Oscillator dan Bubba Oscillator (4 Seksi)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan empat op-amp dalam satu paket quad (TL074/OPA4134) untuk menurunkan syarat penguatan dan THD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Bubba Oscillator 4 seksi ($45^\circ$ per seksi) dengan THD rendah berkat efek penyaringan bertingkat.</p>
  <h4>Poin bahasan</h4><p>Keuntungan penyanggaan antar-tahap RC ($f_0=1/(2\pi RC\tan(\pi/n))$); Bubba oscillator ($n=4$, fasa $45^\circ$ per tahap, $|A|=4$); keluaran ganda kuadratur ($0^\circ, 90^\circ, 180^\circ, 270^\circ$) tersedia langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Bubba Oscillator: loop tertutup empat tahap RC terbuffer; tiap tahap menyumbang $-45^\circ$ sehingga total $-180^\circ$ ditambah penguat inverting $-180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n=4$ seksi RC terbuffer: $\tan(45^\circ)=1 \Rightarrow f_0 = \frac{1}{2\pi R C}$; atenuasi tiap seksi $1/\sqrt{2}$, sehingga atenuasi total $(1/\sqrt{2})^4 = 1/4$ dan $|A| = 4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Bubba Oscillator pada $f_0=1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$. Keempat jaringan RC identik bernilai $R = 1/(2\pi\times 1000\times 10^{-8}) = 15{,}9\text{ k}\Omega$. Tahap penguat disetel $|A|=4{,}2$ ($R_f=42{,}2\text{ k}\Omega, R_1=10\text{ k}\Omega$) agar start-up aman. Sinyal paling murni (THD terendah) diambil tepat dari keluaran seksi RC keempat. Latihan: Hitung penguatan $|A|$ minimum jika dibuat versi 3 seksi terbuffer ($60^\circ$ per seksi).</p>
  <h4>Batas Cakupan</h4><p>Memerlukan 1 IC quad op-amp utuh meski hanya menghasilkan satu frekuensi tetap.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan prinsip State-Variable/Quadrature (Subbab 13.C). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mengambil keluaran sinyal dari tahap penguat (yang terpotong pembatas dioda) alih-alih dari tahap penapis RC terakhir.</p>
  </details>
  <details>
  <summary><h3>C. Quadrature Oscillator (Penghasil Sinus dan Kosinus 90°)</h3></summary>
  <p><strong>Catatan:</strong> Merancang osilator dua integrator (satu inverting, satu non-inverting) untuk sistem modulasi IQ dan pengujian lock-in amplifier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang osilator kuadratur berbasis dua op-amp dan memverifikasi kesamaan amplitudo serta kesalahan fasa ($90^\circ \pm \Delta\phi$).</p>
  <h4>Poin bahasan</h4><p>Pasangan keluaran ortogonal $\sin(\omega_0 t)$ dan $\cos(\omega_0 t)$; stabilitas fasa tinggi karena dua integrator memotong harmonik orde tinggi; penambahan resistor redaman kecil atau pembatas dioda di integrator untuk stabilisasi amplitudo.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal kuadratur: dua gelombang sinus berfrekuensi sama dengan beda fasa tepat $90^\circ$ ($\pi/2\text{ rad}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $R_1=R_2=R_3=R$ dan $C_1=C_2=C_3=C$: $f_0 = \frac{1}{2\pi R C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Quadrature Oscillator pada $f_0=5{,}0\text{ kHz}$ dengan $C=3{,}3\text{ nF}$. Diperoleh $R = 1/(2\pi\times 5000\times 3{,}3\times 10^{-9}) = 9{,}65\text{ k}\Omega$ ($9{,}76\text{ k}\Omega$ E96). Penguatan start-up dicapai dengan sedikit mengecilkan resistor umpan balik $R_1$ sebesar $3\text{--}5\%$ (mis. $9{,}31\text{ k}\Omega$). Latihan: Hitung pengaruh ketidaksesuaian $C_1$ vs $C_2$ sebesar $+2\%$ terhadap perbandingan amplitudo sinus/kosinus.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyapu frekuensi selebar Wien Bridge tanpa mengubah tiga resistor atau kapasitor secara serentak.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan filter all-pass $90^\circ$ (Subbab 4.D) dan arsitektur State-Variable (Bab 4). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan margin start-up pada $R_1$ sehingga toleransi komponen membuat osilasi meredup hingga mati.</p>
  </details>
  <details>
  <summary><h3>D. State-Variable Sinusoidal Oscillator</h3></summary>
  <p><strong>Catatan:</strong> Mengubah filter KHN (Bab 4) menjadi osilator sinus murni ber-distorsi sangat rendah dengan dua titik tuning.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang osilator State-Variable ber-amplitudo terkendali yang menyediakan keluaran $\sin$ dan $\cos$ serentak.</p>
  <h4>Poin bahasan</h4><p>Menghilangkan jalur redaman ($R_Q\to\infty$) pada Tow-Thomas/KHN sehingga kutub berpindah ke sumbu imajiner; penambahan pembatas amplitudo lembut pada integrator kedua; kemudahan penyapuan frekuensi linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Osilator bebas redaman: $s^2 + \omega_0^2 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi R C}$ dengan $R$ pada kedua integrator identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f_0=1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$, kedua integrator memakai $R=15{,}9\text{ k}\Omega$. Jalur umpan balik negatif kecil dari integrator pertama ke penjumlah diberi dua dioda anti-paralel seri $100\text{ k}\Omega$ untuk mengunci amplitudo di $V_p \approx 4\text{ V}$. Latihan: Jelaskan mengapa THD di keluaran integrator kedua selalu jauh lebih kecil daripada di keluaran integrator pertama.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan 3 op-amp menambah daya statis dibanding Wien Bridge 1 op-amp.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke Bab 4 (State-Variable Filter). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan resistansi shunt bocor PCB di sekitar kapasitor integrator yang merusak kesimetrian amplitudo.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Kesalahan Fasa dan THD pada Osilator Multi-Fasa</h3></summary>
  <p><strong>Catatan:</strong> Prosedur uji osiloskop mode XY (pola Lissajous) dan FFT untuk menilai kualitas keluaran kuadratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur beda fasa aktual ($\Delta\phi$) dan THD osilator kuadratur menggunakan pola Lissajous serta FFT osiloskop.</p>
  <h4>Poin bahasan</h4><p>Pola Lissajous lingkaran sempurna ($90^\circ$, amplitudo sama) vs elips miring; rumus sinus kesalahan fasa dari perpotongan sumbu; pengecekan harmonik ke-2 dan ke-3 via FFT.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan kuadratur $\delta = |90^\circ - \Delta\phi|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mode XY dengan amplitudo $A$ dan perpotongan sumbu $Y$ di $y_0$: $\sin(\Delta\phi) = y_0/A$. Jika $y_0 = 0{,}998 A$, maka $\Delta\phi = 86{,}4^\circ$ ($\delta = 3{,}6^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Uji FFT osilator Bubba menunjukkan nada fundamental $1\text{ kHz}$ di $0\text{ dBV}$, harmonik ke-2 di $-68\text{ dBV}$, dan harmonik ke-3 di $-72\text{ dBV}$. Daya harmonik total memberi $\text{THD} \approx \sqrt{10^{-6{,}8}+10^{-7{,}2}} = 0{,}047\%$. Latihan: Hitung kesalahan fasa bila perpotongan sumbu $Y$ terukur $y_0 = 0{,}985 A$.</p>
  <h4>Batas Cakupan</h4><p>Ketelitian pengukuran THD menggunakan osiloskop 8-bit terbatas sekitar $-50\text{ dB}$; untuk THD $<0{,}01\%$ diperlukan audio analyzer 24-bit.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke prosedur uji laboratorium Bab 19. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua kanal osiloskop dengan faktor attenuasi atau panjang kabel probe berbeda saat menilai kesalahan fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Twin-T Oscillator dan Osilator RC Frekuensi Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi keluarga osilator RC dengan memanfaatkan jaringan notch Twin-T di dalam jalur umpan balik negatif.</p>
  <details>
  <summary><h3>A. Prinsip Twin-T dalam Umpan Balik Negatif</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana filter band-stop (notch) pada jalur umpan balik negatif berubah menjadi osilator selektif di $f_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang Twin-T Oscillator dengan jaringan notch pada jalur negatif dan pembagi kecil pada jalur positif.</p>
  <h4>Poin bahasan</h4><p>Pada semua frekuensi selain $f_0$, umpan balik negatif kuat ($\beta_- \approx 1$) menekan penguatan; tepat di $f_0$, jaringan Twin-T memblokir umpan balik negatif sehingga umpan balik positif mendominasi dan rangkaian berosilasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jaringan Twin-T: $R_1=R_2=R$, $R_3=R/2$, $C_1=C_2=C$, $C_3=2C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi R C}$. Kondisi start-up tercapai dengan menempatkan umpan balik positif kecil ($k = R_b/(R_a+R_b) \approx 0{,}05\text{--}0{,}1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang Twin-T Oscillator $1{,}0\text{ kHz}$ dengan $C=10\text{ nF}$ ($2C=20\text{ nF}$). Diperoleh $R=15{,}9\text{ k}\Omega$ dan $R/2=7{,}96\text{ k}\Omega$. Jalur positif menggunakan $R_a=100\text{ k}\Omega$ dan $R_b=10\text{ k}\Omega$ ($k=0{,}091$). Latihan: Hitung komponen Twin-T Oscillator untuk $f_0=400\text{ Hz}$ dengan $C=47\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk penyapuan frekuensi lebar karena membutuhkan perubahan serentak tiga resistor atau tiga kapasitor.</p>
  <h4>Keterkaitan</h4><p>Penerapan terbalik dari Twin-T notch filter (Bab 6). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio $C_3=2C$ dan $R_3=R/2$ yang menyebabkan takik meleset dari nol transmisi sehingga gagal berosilasi.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas Frekuensi dan Kemurnian Gelombang Twin-T</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi mengapa Twin-T Oscillator sering memiliki harmonik rendah tanpa perlu jaringan AGC rumit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan THD dan kepekaan komponen Twin-T Oscillator terhadap Wien Bridge dan Phase-Shift.</p>
  <h4>Poin bahasan</h4><p>Efek penekanan harmonik ke-2 dan ke-3 oleh umpan balik negatif penuh di $2f_0, 3f_0$; penggunaan kapasitor film polipropilena matched untuk kestabilan; sensitivitas start-up terhadap toleransi $R_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Harmonic rejection factor: seberapa kuat jalur negatif menekan harmonik keluaran $2f_0, 3f_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $f=2f_0$, transmisi Twin-T $|T(j2\omega_0)| = 0{,}6$, memberi umpan balik negatif substansial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dibanding Phase-Shift Oscillator (harmonisa $2f_0$ sering di $-35\text{ dB}$ tanpa AGC), Twin-T Oscillator dengan op-amp audio baik mencapai $-55\text{ dB}$ hingga $-65\text{ dB}$ karena loop negatif tetap aktif di frekuensi harmonik. Latihan: Hitung magnitudo transmisi Twin-T pasif pada $f=3f_0$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan trimming $R_3$ bila memakai komponen toleransi standar $5\%$.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 6 (dampak toleransi pada Twin-T). Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai kapasitor keramik X7R sehingga THD dan drift suhu memburuk drastis.</p>
  </details>
  <details>
  <summary><h3>C. Osilator Jembatan Gyrator / Resonator Aktif</h3></summary>
  <p><strong>Catatan:</strong> Membangun osilator sinus frekuensi rendah dengan memanfaatkan selektivitas tinggi dari Antoniou GIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang osilator resonan paralel frekuensi audio berbasis induktor aktif GIC ($L_{eq}$) dan pembatas dioda.</p>
  <h4>Poin bahasan</h4><p>Rangkaian tangki LC aktif ($L_{eq} \parallel C_s$) di jalur umpan balik positif; kestabilan frekuensi dan kemurnian tinggi akibat $Q$ tangki besar; penghematan ruang fisik dibanding induktor inti besi.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{eq} = R^2 C_4$ (Subbab 6.D).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi\sqrt{L_{eq} C_s}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menggunakan $L_{eq}=100\text{ mH}$ ($R=3{,}16\text{ k}\Omega, C_4=10\text{ nF}$) bersama $C_s=100\text{ nF}$ diperoleh $f_0 = 1/(2\pi\sqrt{0{,}1\times 10^{-7}}) = 1591{,}5\text{ Hz}$. Latihan: Hitung $C_s$ yang diperlukan untuk menggeser frekuensi ke $1{,}0\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tunduk pada batas GBW kedua op-amp di dalam GIC.</p>
  <h4>Keterkaitan</h4><p>Menerapkan materi GIC dari Subbab 6.D ke pembangkitan sinyal. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan resistor redaman paralel $R_p$ sehingga amplitudo memantul keras ke rel catu.</p>
  </details>
  <details>
  <summary><h3>D. Osilator Nada Tunggal untuk Uji Audio & Alarm Industri</h3></summary>
  <p><strong>Catatan:</strong> Contoh praktis penerapan osilator frekuensi tetap ($1\text{ kHz}$ uji audio, nada peringatan) dengan catu tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengadaptasi Twin-T Oscillator ke operasi catu tunggal $+5\text{ V}/+12\text{ V}$ dengan acuan $V_{CC}/2$.</p>
  <h4>Poin bahasan</h4><p>Bias virtual ground; kopling AC keluaran untuk menghilangkan offset DC; penggerak beban headphone/buzzer piezo.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan offset keluaran tanpa kopling AC = $V_{CC}/2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk beban $R_L=10\text{ k}\Omega$ dan $f_0=1\text{ kHz}$, kapasitor kopling $C_{out} \ge 10/(2\pi f_0 R_L) = 159\text{ nF}$ (pilih $1\,\mu\text{F}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Twin-T Oscillator $1\text{ kHz}$ catu tunggal $+12\text{ V}$ menghasilkan sinus $V_{pp} \approx 6\text{ V}$ menumpang di $+6\text{ V}$ DC. Melalui $C_{out}=1\,\mu\text{F}$ ke beban $10\text{ k}\Omega$, keluaran berayun simetris $\pm 3\text{ V}_p$. Latihan: Tentukan ukuran $C_{out}$ jika beban diturunkan ke $600\ \Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk mengemudikan speaker $8\ \Omega$ secara langsung tanpa tahap penguat daya (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip virtual ground Subbab 5.E. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan keluaran osilator catu tunggal langsung ke trafo audio tanpa kapasitor blokir DC sehingga inti trafo jenuh.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting Start-Up Gagal pada Osilator RC</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa terstruktur saat osilator Twin-T, Wien, atau Phase-Shift diam di nilai DC saat dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis dan memperbaiki penyebab umum osilator RC gagal berosilasi di meja kerja.</p>
  <h4>Poin bahasan</h4><p>Pengecekan titik DC (output jenuh di $+V_{sat}/-V_{sat}$ vs terkunci di $0\text{ V}$); pengukuran nilai $|A|$ aktual terhadap syarat minimum; verifikasi polaritas umpan balik positif/negatif; pengecekan kebocoran PCB.</p>
  <h4>Definisi &amp; notasi</h4><p>Lock-up DC: kondisi saat op-amp terjebak di salah satu rel catu karena ketidakseimbangan arus bias atau kesalahan polaritas pin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tegangan $V_+$ dan $V_-$: bila $|V_+ - V_-| > 10\text{ mV}$, op-amp berada dalam kondisi saturasi DC, bukan mode linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada Wien Bridge $R_f=20\text{ k}\Omega, R_g=10\text{ k}\Omega$ ($A=3{,}00$), jika ternyata terukur $R_f=19{,}6\text{ k}\Omega$ ($-2\%$), maka $A=2{,}96 < 3$ sehingga osilasi gagal mulai. Mengganti $R_f$ ke $22\text{ k}\Omega$ ($A=3{,}20$) memulihkan osilasi seketika. Latihan: Susun 4 langkah diagnosis untuk osilator Phase-Shift yang diam di $0\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Kasus kerusakan IC akibat ESD atau catu terbalik dibahas di Bab 19.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke pohon keputusan troubleshooting Bab 19. Sumber: Texas Instruments (2001), Sine-Wave Oscillator (SLOA060); Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti op-amp tanpa mengukur tegangan DC pin masukan dan nilai resistor aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Osilator LC Frekuensi Tinggi (Colpitts, Hartley, Clapp)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari jaringan RC menuju jaringan tangki resonan LC ber-$Q$ tinggi untuk aplikasi RF, pemancar, dan lokal osilator (LO).</p>
  <details>
  <summary><h3>A. Prinsip Tangki LC dan Osilator Tiga-Titik (Colpitts & Hartley)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis syarat osilasi umum dari jaringan $\pi$ tiga reaktansi ($X_1, X_2, X_3$) untuk topologi BJT/FET/Op-Amp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dan menurunkan frekuensi resonansi serta syarat penguatan untuk osilator Colpitts (pembagi kapasitif) dan Hartley (pembagi induktif).</p>
  <h4>Poin bahasan</h4><p>Aturan tanda reaktansi ($X_1, X_2$ sejenis, $X_3$ berlawanan); keunggulan Colpitts (tidak butuh tap induktor sehingga mudah diproduksi); stabilitas frekuensi terhadap perubahan kapasitansi parasitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Colpitts: $X_1, X_2$ kapasitor ($C_1, C_2$), $X_3$ induktor ($L$). Hartley: $X_1, X_2$ induktor ($L_1, L_2$), $X_3$ kapasitor ($C$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Colpitts: $f_0 = \frac{1}{2\pi\sqrt{L C_{\text{eq}}}}$ dengan $C_{\text{eq}} = \frac{C_1 C_2}{C_1+C_2}$, syarat penguatan $g_m R_p \ge \frac{C_1}{C_2}$. Hartley: $f_0 = \frac{1}{2\pi\sqrt{L_{\text{eq}} C}}$ dengan $L_{\text{eq}} = L_1 + L_2 + 2M$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Colpitts $L=1\,\mu\text{H}$, $C_1=220\text{ pF}$, $C_2=100\text{ pF}$ memberi $C_{\text{eq}} = (220\times 100)/320 = 68{,}75\text{ pF}$ dan $f_0 = 1/(2\pi\sqrt{10^{-6}\times 68{,}75\times 10^{-12}}) = 19{,}19\text{ MHz}$. Rasio umpan balik $C_2/C_1 = 0{,}455$ sehingga butuh penguatan minimal $2{,}2$. Latihan: Hitung $f_0$ osilator Hartley dengan $L_1=2\,\mu\text{H}, L_2=4\,\mu\text{H}, M=0$, dan $C=47\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis menggunakan model elemen terkonsentrasi (lumped-element), bukan jalur transmisi gelombang mikro (microstrip).</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan perilaku transistor frekuensi tinggi pada Buku 10 dan penguat RF LNA pada Buku 16. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kapasitansi parasitik PCB ($\sim 2\text{--}5\text{ pF}$) dan $C_{be}/C_{ce}$ transistor saat menghitung $f_0$ di atas $30\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Osilator Clapp: Mengisolasi Drift Kapasitansi Aktif</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kapasitor kecil $C_3$ seri dengan induktor $L$ untuk mendongkrak kestabilan frekuensi Colpitts.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang osilator Clapp dan membuktikan mengapa pemilihan $C_3 \ll C_1, C_2$ menekan pergeseran frekuensi akibat perubahan tegangan/suhu transistor.</p>
  <h4>Poin bahasan</h4><p>Modifikasi seri $C_3$ pada cabang $L$; peningkatan kekebalan terhadap variasi $C_{cb}, C_{ce}$; kehati-hatian terhadap penyusutan ayunan tegangan bila $C_3$ terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitansi seri efektif: $C_{\text{eq}} = \left(\frac{1}{C_1}+\frac{1}{C_2}+\frac{1}{C_3}\right)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_0 = \frac{1}{2\pi\sqrt{L C_{\text{eq}}}}$. Jika $C_3 \ll C_1, C_2$, maka $C_{\text{eq}} \approx C_3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada Colpitts $L=2\,\mu\text{H}$, $C_1=C_2=220\text{ pF}$, ditambahkan seri $C_3=22\text{ pF}$. Diperoleh $C_{\text{eq}} = (1/220+1/220+1/22)^{-1} = 18{,}33\text{ pF}$ dan $f_0=26{,}28\text{ MHz}$. Jika $C_1$ bergeser $+10\%$ akibat suhu transistor, $C_{\text{eq}}$ hanya bergeser $+0{,}76\%$ ($f_0$ hanya bergeser $-0{,}38\%$). Latihan: Hitung sensitivitas pergeseran $f_0$ jika $C_3$ diperbesar menjadi $100\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup versi Clapp ber-tuning varaktor ganda.</p>
  <h4>Keterkaitan</h4><p>Penerus langsung dari arsitektur Colpitts (Subbab 15.A). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai induktor tanpa inti/toroid yang tepat (mis. ferrit lossy) sehingga $Q$ tangki terlalu rendah untuk mulai berosilasi.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Kualitas Q Tangki LC dan Phase Noise</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dampak resistansi seri induktor (ESR) dan pembebanan tahap berikutnya terhadap kemurnian spektral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung unloaded $Q$ vs loaded $Q$ tangki LC dan efeknya terhadap kestabilan frekuensi dan *phase noise* (rumus Leeson secara kualitatif).</p>
  <h4>Poin bahasan</h4><p>Kerugian rugi-rugi tembaga (skin effect) dan inti induktor; pemilihan toroid besi karbonil (T-series Micrometals) atau air-core untuk VHF; pemasangan buffer emiter-follower/JFET agar beban tidak menjatuhkan $Q_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_u = \omega_0 L / R_s$ (unloaded); $1/Q_L = 1/Q_u + 1/Q_{\text{beban}}$ (loaded).</p>
  <h4>Rumus &amp; prosedur</h4><p>Resistansi paralel ekuivalen tangki: $R_p = Q_u^2 R_s = Q_u \omega_0 L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Induktor $L=1\,\mu\text{H}$ pada $f_0=10\text{ MHz}$ ($\omega_0 L = 62{,}83\ \Omega$) memiliki $R_s=1{,}0\ \Omega$, sehingga $Q_u=62{,}8$ dan $R_p=3{,}95\text{ k}\Omega$. Jika langsung dibebani penguat berimpedansi $1\text{ k}\Omega$, maka $Q_L$ jatuh menjadi $Q_L = Q_u (R_p\parallel R_L)/R_p = 62{,}8\times 0{,}202 = 12{,}7$. Latihan: Hitung $Q_L$ baru jika dipasang buffer berimpedansi masukan $20\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh persamaan Leeson phase noise dibahas lanjut pada Buku 16 (RF LNA & Sistem RF).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke prinsip isolasi beban Subbab 18.A. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Mengambil sinyal RF langsung dari simpul panas tangki LC tanpa buffer isolasi sehingga frekuensi bergeser tiap kali beban disentuh.</p>
  </details>
  <details>
  <summary><h3>D. Tuning Frekuensi dengan Dioda Varaktor (VCO LC)</h3></summary>
  <p><strong>Catatan:</strong> Merancang osilator LC yang frekuensinya dikontrol oleh tegangan balik DC melalui dioda varaktor (BB132/1SV149).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kapasitansi varaktor dan rentang penyapuan frekuensi ($f_{\min}\text{--}f_{\max}$) pada VCO LC.</p>
  <h4>Poin bahasan</h4><p>Hubungan kapasitansi sambungan PN terbalik $C_j(V_R)$; kopling kapasitor blokir DC ($C_b$); resistor isolasi RF ($R_b$ atau RF choke) pada jalur tegangan kontrol; trade-off rentang tuning vs sensitivitas $K_{VCO}$ (MHz/V).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_j(V_R) = \frac{C_{j0}}{(1 + V_R/\phi_B)^\gamma}$ dengan $\gamma \approx 0{,}5$ (abrupt) hingga $1{,}5\text{--}2{,}0$ (hyperabrupt).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi: $\frac{f_{\max}}{f_{\min}} = \sqrt{\frac{C_{\max}}{C_{\min}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah varaktor memiliki $C_{\max}=45\text{ pF}$ pada $V_R=1\text{ V}$ dan $C_{\min}=10\text{ pF}$ pada $V_R=10\text{ V}$. Dengan parasitik papan $C_p=5\text{ pF}$ dan $L=1\,\mu\text{H}$: $f_{\min}=22{,}5\text{ MHz}$ ($C=50\text{ pF}$) dan $f_{\max}=41{,}1\text{ MHz}$ ($C=15\text{ pF}$), sehingga rasio tuning $1{,}83:1$. Latihan: Hitung sensitivitas rata-rata $K_{VCO}$ dalam MHz/V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas loop pengunci fasa (PLL) pengendali tegangan varaktor.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke VCO relaksasi Bab 17. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tegangan kontrol DC varaktor tanpa resistor isolasi $\ge 10\text{ k}\Omega$ atau RFC sehingga tangki LC ter-short ke sumber DC.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan Tata Letak PCB dan Shielding untuk LC</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis meminimalkan induktansi jalur, kopling magnetik, dan efek tangan pada osilator LC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan layout RF dasar (jalur pendek, bidang ground utuh, pelindung kaleng logam) pada prototipe osilator LC.</p>
  <h4>Poin bahasan</h4><p>Induktansi parasitik jalur PCB ($\sim 1\text{ nH/mm}$); orientasi tegak lurus dua induktor berdekatan untuk mencegah kopling mutual; pemisahan catu daya memakai manik ferit (ferrite bead) dan decoupling keramik ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Induktansi jalur mikrostrip perkiraan cepat: $L_{\text{trace}} \approx 0{,}8\text{--}1{,}0\text{ nH/mm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Reaktansi induktansi jalur $10\text{ mm}$ ($10\text{ nH}$) pada $f=100\text{ MHz}$ adalah $X_L = 2\pi(10^8)(10^{-8}) = 6{,}28\ \Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika desain Colpitts $L=100\text{ nH}$ menggunakan kaki komponen dan jalur PCB total sepanjang $20\text{ mm}$ ($\approx 20\text{ nH}$), induktansi total melonjak $+20\%$ sehingga $f_0$ anjlok sekitar $-9\%$ dari hitungan ideal. Latihan: Hitung pergeseran $f_0$ jika induktansi jalur $10\text{ nH}$ menyumbang pada $L=500\text{ nH}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain simulasi elektromagnetik 3D (HFSS/CST).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan panduan layout PCB Bab 19. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Merakit osilator LC di atas breadboard plastik berlobang (kapasitansi antar-baris $2\text{--}5\text{ pF}$ dan induktansi kabel jumper merusak stabilitas).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Osilator Kristal Kuarsa dan Stabilitas Frekuensi Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan model listrik ekuivalen kristal kuarsa (BVD), desain Pierce Oscillator untuk mikrokontroler/clock, dan kontrol kapasitansi beban.</p>
  <details>
  <summary><h3>A. Model Butterworth-Van Dyke (BVD) Kristal Kuarsa</h3></summary>
  <p><strong>Catatan:</strong> Memahami resonansi seri ($f_s$) dan resonansi paralel ($f_p$) serta mengapa kristal memiliki $Q$ puluhan ribu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis parameter $C_0, C_m, L_m, R_m$ model BVD dan menghitung celah sempit antara $f_s$ dan $f_p$.</p>
  <h4>Poin bahasan</h4><p>Mekanisme piezoelektrik; induktansi motional sangat besar ($L_m$ orde mH–H) dan $C_m$ orde femtofarad; daerah induktif sempit antara $f_s$ dan $f_p$ (tempat kristal beroperasi dalam mode paralel); perbedaan kristal fundamental vs overtone (ke-3, ke-5).</p>
  <h4>Definisi &amp; notasi</h4><p>$R_m$: resistansi motional (ESR); $C_0$: kapasitansi statis elektroda (shunt); $C_m, L_m$: elemen resonansi mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f_s = \frac{1}{2\pi\sqrt{L_m C_m}}$; $f_p = f_s\sqrt{1 + \frac{C_m}{C_0}} \approx f_s\left(1 + \frac{C_m}{2C_0}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kristal $8\text{ MHz}$ tipikal memiliki $L_m=20\text{ mH}, C_m=19{,}8\text{ fF}, C_0=5\text{ pF}, R_m=40\ \Omega$. Faktor kualitas $Q = 2\pi(8\times 10^6)(0{,}02)/40 = 25.133$. Celah frekuensi: $f_p - f_s \approx 8\times 10^6 \times (0{,}0198 / 10) = 15{,}84\text{ kHz}$. Latihan: Hitung $f_p - f_s$ jika $C_0=3\text{ pF}$ dan $C_m=15\text{ fF}$ pada kristal $16\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas osilator terkendali oven (OCXO) atau referensi atomik Rubidium.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke desain Pierce Oscillator (Subbab 16.B). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memaksa kristal overtone ke-3 ($48\text{ MHz}$) berosilasi di rangkaian fundamental tanpa filter jebakan LC sehingga kristal malah berosilasi di $16\text{ MHz}$.</p>
  </details>
  <details>
  <summary><h3>B. Desain Pierce Oscillator dan Kapasitansi Beban ($C_L$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pasangan kapasitor beban $C_1, C_2$, resistor umpan balik $R_f$, dan resistor pembatas daya $R_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai $C_1, C_2$ yang tepat agar cocok dengan spesifikasi $C_L$ datasheet kristal dan menghitung *drive level* agar kristal tidak pecah.</p>
  <h4>Poin bahasan</h4><p>Peran gerbang inverter CMOS linear (mis. 74HCU04 unbuffered); peran $R_f$ ($1\text{ M}\Omega\text{--}10\text{ M}\Omega$) mem-bias inverter di titik linear; rumus $C_L = (C_1 C_2)/(C_1+C_2) + C_{\text{stray}}$; fungsi $R_s$ untuk membatasi daya disipasi kristal ($P_{\text{drive}} \le P_{\text{max}}$, mis. $100\,\mu\text{W}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{stray}}$: jumlah kapasitansi pin IC dan jalur PCB (umumnya $2\text{--}5\text{ pF}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C_1=C_2=C$: $C = 2(C_L - C_{\text{stray}})$. Resistansi negatif margin minimum disarankan $|-R_{\text{neg}}| \ge 5\cdot R_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kristal $16\text{ MHz}$ mensyaratkan $C_L=12\text{ pF}$ dan PCB memiliki $C_{\text{stray}}=4\text{ pF}$. Nilai kedua kapasitor beban adalah $C_1=C_2=2(12-4)=16\text{ pF}$ (pilih $15\text{ pF}$ atau $18\text{ pF}$ C0G). Latihan: Hitung $C_1, C_2$ jika $C_L=18\text{ pF}$ dan $C_{\text{stray}}=3\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konfigurasi kristal osilator internal mikrokontroler khusus (seperti RTC ultra-low-power $<1\,\mu\text{W}$).</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi sistem digital dan mikrokontroler (Bidang 08). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai gerbang *buffered* 74HC04 (tiga inverter seri, fasa lambat dan gain terlalu tinggi) alih-alih *unbuffered* 74HCU04 sehingga memicu osilasi harmonik palsu.</p>
  </details>
  <details>
  <summary><h3>C. Pullability dan Kontrol Drive Level Kristal</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar frekuensi kristal dapat ditarik oleh deviasi kapasitansi beban $C_L$ dan mencegah penuaan dini akibat over-drive.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi (ppm) akibat kesalahan $C_L$ dan mengevaluasi disipasi daya motional kristal.</p>
  <h4>Poin bahasan</h4><p>Sensitivitas tarikan (*pullability*, ppm/pF); batas daya maksimum kristal SMD modern ($100\text{--}500\,\mu\text{W}$, khusus $32{,}768\text{ kHz}$ hanya $1\,\mu\text{W}$); gejala over-drive (lonjakan frekuensi, keausan cepat, bahkan pecah mekanis).</p>
  <h4>Definisi &amp; notasi</h4><p>Pullability: $P = \frac{1}{f_s}\frac{df}{dC_L} \approx -\frac{C_m}{2(C_0+C_L)^2}$ (dalam ppm/pF).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya disipasi kristal: $P_x = I_{\text{rms}}^2 R_m \approx 2(\pi f C_{\text{tot}} V_{\text{rms}})^2 R_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kristal $16\text{ MHz}$ ($C_m=15\text{ fF}, C_0=4\text{ pF}, C_L=12\text{ pF}$) memiliki pullability $P \approx -\frac{15\times 10^{-15}}{2(16\times 10^{-12})^2} = -29{,}3\text{ ppm/pF}$. Jika salah memilih $C_L$ sebesar $+4\text{ pF}$, frekuensi bergeser $-117\text{ ppm}$ ($-1{,}87\text{ kHz}$). Latihan: Hitung pergeseran frekuensi (Hz) bila $C_L$ salah sebesar $-2\text{ pF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup VCXO khusus komunikasi serat optik.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke kriteria pemilihan resistor seri $R_s$ di Subbab 16.B. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghapus resistor seri $R_s$ pada kristal garpu tala $32{,}768\text{ kHz}$ sehingga daya melampaui $1\,\mu\text{W}$ dan osilasi berhenti saat suhu berubah.</p>
  </details>
  <details>
  <summary><h3>D. Osilator Colpitts Kristal dan Pengoperasian Overtone</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan BJT tunggal dalam konfigurasi Colpitts untuk mendorong kristal frekuensi tinggi ($20\text{--}100\text{ MHz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang osilator kristal berbasis BJT (2N3904/PN2222A) dan membedakan tata letak mode seri vs paralel.</p>
  <h4>Poin bahasan</h4><p>Penggantian induktor $L$ pada Colpitts dengan kristal kuarsa; penambahan tangki LC ter-tuned di kolektor untuk memilih overtone ke-3 atau ke-5 secara bersih; kopling buffer ke tahap RF berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Overtone ke-$k$ ($k=3,5,7$): frekuensi resonansi mekanis ganjil di sekitar $k \times f_{\text{fund}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menekan fundamental pada kristal overtone ke-3, tangki kolektor disetel di antara $f_{\text{fund}}$ dan $3 f_{\text{fund}}$ atau tepat di $3 f_{\text{fund}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kristal overtone ke-3 $45\text{ MHz}$ (fundamental $\approx 15\text{ MHz}$), tangki kolektor LC disetel pada $45\text{ MHz}$ menggunakan $L=470\text{ nH}$ dan $C=26{,}6\text{ pF}$ ($27\text{ pF}$ C0G). Pada $15\text{ MHz}$, impedansi tangki jatuh rendah sehingga fundamental gagal berosilasi. Latihan: Hitung kapasitor tangki LC untuk overtone ke-3 $60\text{ MHz}$ dengan $L=220\text{ nH}$.</p>
  <h4>Batas Cakupan</h4><p>Di atas $100\text{ MHz}$, praktis dipakai modul MEMS/SAW oscillator atau PLL.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan Buku 10 (bias BJT 2N3904) dan Bab 15 (Colpitts). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kristal overtone ke-3 di rangkaian osilator broadband tanpa seleksi LC.</p>
  </details>
  <details>
  <summary><h3>E. Tata Letak PCB Kristal, Guard Ring, dan Masalah EMC</h3></summary>
  <p><strong>Catatan:</strong> Aturan fisik agar jam sistem berkecepatan tinggi kebal gangguan serta tidak memancarkan emisi EMI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak zona kristal (keep-out, guard ring, jarak ke IC) yang memenuhi praktik EMC.</p>
  <h4>Poin bahasan</h4><p>Jarak seminimal mungkin ke pin OSC_IN/OSC_OUT; *ground island* khusus tepat di bawah kristal yang dihubungkan di satu titik ke ground utama; larangan melewatkan jalur sinyal digital lain di bawah kristal; meminimalkan luas loop arus.</p>
  <h4>Definisi &amp; notasi</h4><p>Guard ring: jalur tembaga ground mengelilingi komponen kristal di lapisan atas untuk menangkal kopling kapasitif dari sinyal tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Emisi radiasi medan magnetik sebanding dengan luas loop arus $A_{\text{loop}}$ dan kuadrat frekuensi ($E \propto A_{\text{loop}} f^2$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Memperkecil luas loop antara kristal dan pin IC dari $2\text{ cm}^2$ menjadi $0{,}2\text{ cm}^2$ menurunkan emisi radiasi EMI harmonik sekitar $20\log_{10}(10) = 20\text{ dB}$. Latihan: Identifikasi 3 kesalahan tata letak kristal paling sering ditemukan pada papan mikrokontroler.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pengujian kepatuhan kamar anechoic CISPR/FCC.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke praktik layout PCB Bab 19. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Franco, S. (2015), Design with Operational Amplifiers (4th ed.).</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur clock kristal keluar papan melalui kabel pita atau pin header tanpa buffer isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Osilator Relaksasi: Gelombang Kotak, Segitiga, dan VCO</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas pembangkit gelombang non-sinusoidal berbasis histeresis Schmitt trigger, integrator, serta IC timer 555 klasik.</p>
  <details>
  <summary><h3>A. Multivibrator Astable Berbasis Op-Amp (Schmitt Trigger)</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembangkit gelombang kotak berfrekuensi audio menggunakan 1 op-amp, 3 resistor, dan 1 kapasitor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan periode dan frekuensi osilator relaksasi op-amp berdasarkan ambang tegangan histeresis ($V_{UTP}, V_{LTP}$).</p>
  <h4>Poin bahasan</h4><p>Umpan balik positif melalui pembagi $R_1, R_2$ membentuk *Schmitt trigger*; pengisian/pengosongan RC lewat $R_f$; simetri duty cycle $50\%$ (bila catu simetris); batas frekuensi akibat Slew Rate op-amp.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor umpan balik $\beta = R_1/(R_1+R_2)$; ambang atas $V_{UTP} = +\beta V_{\text{sat}}$; ambang bawah $V_{LTP} = -\beta V_{\text{sat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$T = 2 R_f C \ln\left(\frac{1+\beta}{1-\beta}\right) = 2 R_f C \ln\left(1 + \frac{2R_1}{R_2}\right)$, dan $f = 1/T$. Untuk kasus khusus $\beta = 0{,}462$ ($R_2 \approx 1{,}16 R_1$), diperoleh $T \approx 2 R_f C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rancang gelombang kotak $1{,}0\text{ kHz}$ dengan $R_1=10\text{ k}\Omega$, $R_2=10\text{ k}\Omega$ ($\beta=0{,}5$), dan $C=10\text{ nF}$. Karena $\ln(1+2) = \ln(3) = 1{,}0986$, maka $R_f = T/(2C\times 1{,}0986) = 10^{-3}/(2\times 10^{-8}\times 1{,}0986) = 45{,}5\text{ k}\Omega$ ($45{,}3\text{ k}\Omega$ E96). Latihan: Hitung $f$ jika $R_1=10\text{ k}\Omega, R_2=100\text{ k}\Omega, R_f=10\text{ k}\Omega, C=100\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak disarankan memakai op-amp berkecepatan rendah sebagai komparator pada $f > 10\text{ kHz}$; gunakan komparator khusus (LM393/LM311) untuk tepi naik tajam.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke generator gelombang segitiga (Subbab 17.B). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai op-amp dengan dioda klem masukan internal (seperti NE5532) yang langsung mengganggu siklus pengisian kapasitor saat $|V_+ - V_-|$ melebihi $0{,}7\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>B. Generator Gelombang Segitiga dan Kotak (Integrator + Schmitt)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan integrator linear dan Schmitt trigger non-inverting untuk menghasilkan gelombang segitiga ber-linearitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang generator fungsi dua op-amp yang memproduksi gelombang kotak dan segitiga serentak dengan amplitudo dan frekuensi terkendali.</p>
  <h4>Poin bahasan</h4><p>Pengisian arus konstan integrator menghasilkan ramp lurus sempurna (berbeda dari kurva eksponensial RC biasa); perhitungan rasio $R_1/R_2$ untuk menentukan amplitudo puncak segitiga; pengaturan duty cycle asimetris (gelombang gigi gergaji).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo puncak segitiga: $V_{\text{tri},p} = \frac{R_1}{R_2} V_{\text{sat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi osilasi: $f = \frac{R_2}{4 R_1 R_t C}$ (untuk gelombang simetris $50\%$ duty cycle).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan catu $\pm 12\text{ V}$ ($V_{\text{sat}} \approx 10\text{ V}$), diinginkan $V_{\text{tri},p} = 5\text{ V}$ pada $f=2\text{ kHz}$. Pilih $R_1=10\text{ k}\Omega$ dan $R_2=20\text{ k}\Omega$ ($V_{\text{tri},p}=5\text{ V}$). Dengan $C=10\text{ nF}$, diperoleh $R_t = R_2/(4 R_1 f C) = 20000/(4\times 10000\times 2000\times 10^{-8}) = 25{,}0\text{ k}\Omega$ ($24{,}9\text{ k}\Omega$ E96). Latihan: Hitung $R_t$ untuk $f=500\text{ Hz}$ dan $f=10\text{ kHz}$ dengan rangkaian yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pada frekuensi tinggi, keterlambatan propagasi komparator menyebabkan puncak segitiga sedikit melampaui (overshoot) nilai teoretis.</p>
  <h4>Keterkaitan</h4><p>Menjadi blok pembangkit utama untuk modulasi PWM dan pembentukan sinus (Bab 18). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai satu resistor $R_t$ saja untuk menyapu lebih dari 2 dekade tanpa memikirkan offset arus bias integrator pada frekuensi rendah.</p>
  </details>
  <details>
  <summary><h3>C. Timer 555 Astable: Mode Standar dan Duty Cycle 50%</h3></summary>
  <p><strong>Catatan:</strong> Mengulas desain praktis IC NE555/ICM7555 (versi CMOS) dengan perhitungan akurat dan pencegahan lonjakan arus rel catu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian NE555 astable standar dan modifikasi dioda/50% duty cycle serta memilih kapasitor decoupling yang memadai.</p>
  <h4>Poin bahasan</h4><p>Arsitektur pembagi internal $1/3 V_{CC}$ dan $2/3 V_{CC}$; perbedaan arus *shoot-through* NE555 bipolar ($100\text{--}400\text{ mA}$ spike) vs LMC555/ICM7555 CMOS; pemisahan jalur isi ($R_A$) dan buang ($R_B$) memakai dioda untuk mencapai duty cycle $\le 50\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_H = 0{,}693(R_A+R_B)C$, $t_L = 0{,}693 R_B C$, $T = t_H + t_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$f = \frac{1{,}44}{(R_A + 2R_B) C}$ dan duty cycle $D = \frac{R_A + R_B}{R_A + 2R_B} > 50\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Diinginkan $f=1\text{ kHz}$ dengan $D \approx 55\%$ memakai $C=100\text{ nF}$. Pilih $R_A=1{,}5\text{ k}\Omega$ dan $R_B=6{,}8\text{ k}\Omega$, menghasilkan $f = 1{,}44/((1500+13600)\times 10^{-7}) = 953{,}6\text{ Hz}$ dan $D = 8{,}3/15{,}1 = 55{,}0\%$. Pasang kapasitor $10\text{ nF}$ pada pin CTRL (pin 5) ke ground serta decoupling $100\,\mu\text{F}$ + $100\text{ nF}$ dekat pin $V_{CC}$. Latihan: Hitung $R_A$ dan $R_B$ untuk $f=2\text{ kHz}$, $D=75\%$, $C=47\text{ nF}$.</p>
  <h4>Batas Cakupan</h4><p>NE555 bipolar tidak andal di atas $\sim 100\text{--}300\text{ kHz}$; versi CMOS mencapai $\sim 1\text{--}3\text{ MHz}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi solusi murah untuk clock uji, timer watchdog, dan penggerak charge pump. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pin 5 (Control Voltage) mengambang dan melupakan decoupling besar dekat pin $V_{CC}$ sehingga lonjakan arus NE555 mereset IC digital di papan yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Voltage-Controlled Oscillator (VCO) Relaksasi Linier</h3></summary>
  <p><strong>Catatan:</strong> Merancang pembangkit frekuensi ber-linearitas tinggi yang proporsional terhadap tegangan kontrol $V_{\text{ctrl}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang VCO linier (frekuensi berbanding lurus $V_{\text{ctrl}}$) menggunakan integrator sumber arus + sakelar reset (atau JFET).</p>
  <h4>Poin bahasan</h4><p>Pengisian kapasitor dengan arus $I = V_{\text{ctrl}}/R$; pengosongan cepat oleh sakelar analog/transistor atau pembalikan polaritas lewat jembatan/inverter; sensitivitas $K_{VCO}$ (Hz/V).</p>
  <h4>Definisi &amp; notasi</h4><p>Linearitas VCO: penyimpangan kurva $f(V_{\text{ctrl}})$ dari garis lurus ($\text{Hz/V}$ konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f = \frac{V_{\text{ctrl}}}{4 R_t C V_{\text{tri},p}}$ (pada tipe integrator+sakelar polaritas).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk rentang kontrol $V_{\text{ctrl}} = 0{,}5\text{--}5{,}0\text{ V}$ yang menghasilkan $f=1\text{--}10\text{ kHz}$ dengan $V_{\text{tri},p}=2{,}5\text{ V}$ dan $C=10\text{ nF}$, diperlukan $K_{VCO}=2\text{ kHz/V}$. Maka $R_t = 1/(4\times 2000\times 10^{-8}\times 2{,}5) = 5{,}0\text{ k}\Omega$ ($4{,}99\text{ k}\Omega$ E96). Latihan: Hitung $f$ pada $V_{\text{ctrl}}=1{,}2\text{ V}$ dan $3{,}7\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup VCO LC RF frekuensi tinggi (lihat Subbab 15.D).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aplikasi modulator FM audio dan konverter tegangan-ke-frekuensi (V/F). Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu pengosongan reset yang tidak diabaikan pada frekuensi tinggi sehingga linearitas melandai di ujung atas rentang.</p>
  </details>
  <details>
  <summary><h3>E. Pembentukan Gelombang Sinus dari Segitiga (Diode Shaper)</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi gelombang segitiga menjadi gelombang sinus menggunakan jaringan pembentuk kurva (breakpoint shaper) atau transkonduktansi diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami prinsip *piecewise-linear diode shaping* untuk menghasilkan sinus THD $\sim 1\%\text{--}2\%$ di seluruh rentang frekuensi yang sangat lebar (hingga 5 dekade).</p>
  <h4>Poin bahasan</h4><p>Keunggulan utama dibanding Wien Bridge: dapat disapu 1000:1 tanpa rangkaian AGC lambat; kompromi THD ($\sim 1\%\text{--}2\%$ pada dioda shaper, $\sim 0{,}2\%$ pada pasangan diferensial BJT/OTA); contoh klasik arsitektur generator fungsi XR-2206/ICL8038.</p>
  <h4>Definisi &amp; notasi</h4><p>Breakpoint voltage: tegangan di mana sepasang dioda pembias mulai menghantar dan melandaikan kemiringan kurva segitiga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai sinus ideal $V_p\sin(\theta)$ dari segitiga linier, kemiringan pada $\theta=0$ adalah $1$ dan melandai ke $0$ di $\theta=90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rangkaian *diode shaper* dengan 3 titik tekuk (breakpoint) per setengah siklus (total 6 dioda + jaringan pembagi) memotong harmonik ke-3 gelombang segitiga ($-19\text{ dB}$ asli) menjadi sekitar $-40\text{ dB}$, menghasilkan THD total sekitar $1{,}2\%$. Latihan: Jelaskan mengapa gelombang segitiga murni tidak mengandung harmonik genap (hanya ganjil $1/n^2$).</p>
  <h4>Batas Cakupan</h4><p>Untuk THD $<0{,}01\%$, wajib memakai Wien Bridge + AGC (Bab 12) atau DDS beresolusi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pembangkit sinyal non-sinusoidal sebelum masuk ke integrasi sistem Bab 18. Sumber: Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.); Sedra et al. (2020), Microelectronic Circuits (8th ed.).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gelombang segitiga ber-offset DC atau amplitudo meleset ke diode shaper sehingga distorsi harmonik genap muncul mendadak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Proyek Filter dan Osilator Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan materi filter aktif (Bab 1–10) dan osilator (Bab 11–17) dalam tiga proyek perancangan utuh yang terhitung dari spesifikasi awal hingga BOM.</p>
  <details>
  <summary><h3>A. Proyek 1: Penguji THD Audio Sederhana (Wien 1 kHz + Notch 1 kHz)</h3></summary>
  <p><strong>Catatan:</strong> Merancang sepasang osilator sinus ultra-bersih $1\text{ kHz}$ dan filter penolak fundamental $1\text{ kHz}$ untuk mengukur distorsi penguat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan merakit sistem uji THD $1\text{ kHz}$ yang terdiri atas sumber Wien Bridge (OPA2134 + AGC JFET) dan Twin-T/Fliege Notch aktif ($Q=10$).</p>
  <h4>Poin bahasan</h4><p>Spesifikasi sumber (THD $<0{,}01\%$, $V_{out}=1\text{ V}_{\text{rms}}$); spesifikasi notch (redaman fundamental $\ge 60\text{ dB}$, lolos harmonik $2\text{ kHz}$ di $\ge -0{,}5\text{ dB}$); penguat residu $+20\text{ dB}$ untuk pembacaan osiloskop/multimeter.</p>
  <h4>Definisi &amp; notasi</h4><p>THD terukur = $\frac{V_{\text{residu,rms}}}{V_{\text{total,rms}}}\times 100\%$ setelah fundamental $1\text{ kHz}$ ditolak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Fliege notch $Q=10$ di $f_n=1\text{ kHz}$, pada harmonik kedua ($f=2\text{ kHz}$): $|H(j2\omega_n)| = \frac{3}{\sqrt{9 + (0{,}2)^2}} = 0{,}9978$ ($-0{,}02\text{ dB}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika DUT menghasilkan THD $0{,}1\%$ ($V_{\text{residu}}=1\text{ mV}_{\text{rms}}$ pada sinyal $1\text{ V}_{\text{rms}}$), setelah fundamental diredam $-60\text{ dB}$ ($1\text{ mV}_{\text{rms}}$ sisa), total RMS terukur $\sqrt{1^2+1^2}=1{,}41\text{ mV}_{\text{rms}}$ (menunjukkan pentingnya notch minimal $-70\text{ dB}$ untuk mengukur THD $0{,}1\%$ secara akurat). Latihan: Tentukan redaman fundamental minimum untuk mengukur THD $0{,}05\%$ dengan galat $<5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalibrasi NIST atau antarmuka akuisisi audio USB.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 6 (Notch) dan Bab 12 (Wien Bridge). Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai sumber osilator pembatas dioda (THD $1\%$) untuk menguji penguat audio hi-fi (THD $0{,}05\%$).</p>
  </details>
  <details>
  <summary><h3>B. Proyek 2: Equalizer Sub-Sistem Sensor Ultrasonik 40 kHz</h3></summary>
  <p><strong>Catatan:</strong> Merancang rangkaian pemancar dan penerima ultrasonik udara menggunakan osilator $40\text{ kHz}$ serta DABP BPF ber-$Q$ tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pembangkit sinyal $40\text{ kHz}$ dan filter band-pass selektif $f_0=40\text{ kHz}$, $Q=10$ untuk menolak derau lingkungan.</p>
  <h4>Poin bahasan</h4><p>Pembangkit kotak $40\text{ kHz}$ (timer CMOS/multivibrator); penerima penguat pra-amp ber-gain $+40\text{ dB}$ + DABP ($Q=10$, $\text{BW}=4\text{ kHz}$); verifikasi batas GBW op-amp pada $40\text{ kHz}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat GBW DABP: $\text{GBW} \ge 20 Q f_0$ (minimal $8\text{ MHz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $f_0=40\text{ kHz}$, $Q=10$, $C=1\text{ nF}$: $R_2 = 1/(2\pi\times 40000\times 10^{-9}) = 3{,}98\text{ k}\Omega$ ($3{,}92\text{ k}\Omega$ E96), $R_1 = 39{,}2\text{ k}\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan OPA2134 ($\text{GBW}=8\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$), margin GBW pada $40\text{ kHz}$ adalah $200\times$, sehingga $Q=10$ tetap stabil tanpa peaking berlebih. Sinyal gangguan mesin $10\text{ kHz}$ teredam $>30\text{ dB}$ oleh DABP. Latihan: Evaluasi apakah TL072 standar ($3\text{ MHz}$) memadai untuk spesifikasi $40\text{ kHz}, Q=10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rangkaian pengukur Time-of-Flight (ToF) mikrokontroler.</p>
  <h4>Keterkaitan</h4><p>Menerapkan DABP (Subbab 3.E) dan multivibrator (Subbab 17.A). Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memasang resistor besar ($>100\text{ k}\Omega$) pada frekuensi $40\text{ kHz}$ sehingga kapasitansi parasitik PCB $5\text{ pF}$ menggeser $f_0$ secara signifikan.</p>
  </details>
  <details>
  <summary><h3>C. Proyek 3: Front-End Akuisisi Sinyal Audio/Getaran Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan HPF subsonik, AAF MFB Butterworth orde-4, dan driver ADC SAR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun diagram blok, nilai komponen, dan anggaran SNR/daya untuk front-end akuisisi data $20\text{ Hz}\text{--}20\text{ kHz}$ pada $f_s=192\text{ kHz}$.</p>
  <h4>Poin bahasan</h4><p>HPF $20\text{ Hz}$ orde-2 (buang DC/drift); AAF MFB orde-4 $f_c=25\text{ kHz}$; driver RC kickback ADC SAR; klem proteksi dioda Schottky ke rel catu ADC.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur sinyal end-to-end: $V_{\text{sensor}} \to \text{HPF} \to \text{AAF Orde-4} \to R_{\text{iso}}/C_{\text{sh}} \to \text{ADC}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Redaman Butterworth orde-4 pada $f_a=192-20=172\text{ kHz}$ ($f_a/f_c=6{,}88$): $A = -10\log_{10}(1 + 6{,}88^8) = -67{,}0\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika diinginkan redaman pita henti $\ge 80\text{ dB}$ pada $172\text{ kHz}$, turunkan $f_c$ ke $20\text{ kHz}$ ($8{,}6\times$): $A = -10\log_{10}(1 + 8{,}6^8) = -74{,}8\text{ dB}$ (atau tambah RC pasif pra-filter $1\text{ pole}$ di $40\text{ kHz}$ menjadi $-87{,}7\text{ dB}$). Latihan: Hitung nilai $R_p, C_p$ untuk tambahan 1 kutub RC di $40\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kode firmware pembacaan SPI ADC.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan Bab 2, 3, 5, dan 7. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai dioda klem 1N4148 biasa ($V_F=0{,}7\text{ V}$) yang terlambat melindungi pin masukan ADC ber-batas $V_{DD}+0{,}3\text{ V}$ (wajib Schottky).</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Kebutuhan Catu Daya dan Regulasi Rendah Derau</h3></summary>
  <p><strong>Catatan:</strong> Merancang distribusi catu $\pm 12\text{ V}$ atau $\pm 15\text{ V}$ ber-riak rendah agar PSRR op-amp tidak menjadi sumber dengung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung anggaran arus total dan merancang filter catu daya RC/ferrite bead untuk papan filter+osilator analog.</p>
  <h4>Poin bahasan</h4><p>Pengurangan PSRR op-amp pada frekuensi tinggi ($100\text{ kHz}\text{--}1\text{ MHz}$); isolasi lokal menggunakan *decoupling* $100\text{ nF}$ keramik X7R + $10\,\mu\text{F}$ elektrolit/tantalum per IC; pemisahan catu osilator relaksasi digital dari filter presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Power Supply Rejection Ratio (PSRR): kemampuan op-amp menolak riak pada rel catu (umumnya $80\text{--}100\text{ dB}$ di DC, jatuh ke $20\text{--}40\text{ dB}$ di $100\text{ kHz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan aman riak di keluaran: $v_{\text{out,ripple}} = v_{\text{supply,ripple}} \times 10^{-\text{PSRR}(f)/20}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Konverter DC-DC menghasilkan riak $50\text{ mV}_{pp}$ pada $f=200\text{ kHz}$. Bila PSRR op-amp turun ke $30\text{ dB}$ di $200\text{ kHz}$, residu riak di keluaran mencapai $50\times 10^{-1{,}5} = 1{,}58\text{ mV}_{pp}$. Penambahan filter LC/RC ($10\ \Omega + 10\,\mu\text{F}$, $f_p=1{,}59\text{ kHz}$) meredam riak $-42\text{ dB}$ tambahan sehingga residu turun ke $12{,}5\,\mu\text{V}_{pp}$. Latihan: Hitung jatuh tegangan DC pada resistor seri $10\ \Omega$ bila arus total dua OPA2134 adalah $16\text{ mA}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan topologi SMPS flyback atau buck converter.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke perlindungan layout papan campuran Bab 19. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan jalur rel daya osilator NE555 tanpa RC isolasi ke rel daya op-amp filter OPA2134.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Desain Pra-Layout</h3></summary>
  <p><strong>Catatan:</strong> Daftar verifikasi 8 butir yang wajib lulus sebelum mengirim skematik ke tahap desain PCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan audit menyeluruh skematik filter aktif dan osilator untuk mencegah kegagalan silikon atau revisi papan berulang.</p>
  <h4>Poin bahasan</h4><p>Pengecekan margin GBW & SR; pengecekan toleransi/dielektrik kapasitor ($C_0G$/MKP); polaritas umpan balik & kestabilan DC; pemutusan pin op-amp tak terpakai; decoupling dekat pin catu; proteksi masukan ESD/klem; verifikasi start-up osilator.</p>
  <h4>Definisi &amp; notasi</h4><p>Design Review Checklist: gerbang mutu teknik pra-pabrikasi PCB.</p>
  <h4>Rumus &amp; prosedur</h4><p>Semua parameter diverifikasi terhadap *worst-case* (suhu ekstrem, toleransi maksimum, tegangan catu minimum).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Audit menemukan 1 kanal cadangan pada TL074 dibiarkan mengambang (berpotensi berosilasi dan menarik arus besar); perbaikan dilakukan dengan menghubungkan sebagai voltage follower ke virtual ground $0\text{ V}$/($V_{CC}/2$). Latihan: Gunakan checklist ini untuk mengaudit skematik Proyek 1 (Wien + Fliege Notch).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk papan kelas tegangan rendah ($\le 40\text{ V}$ DC); perangkat tegangan jala-jala wajib audit keselamatan IEC terpisah.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang menuju simulasi, layout, dan pengujian laboratorium Bab 19. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan pinout paket SOIC-8 vs PDIP-8 atau salah mencocokkan nomor pin saat migrasi dari NE5532 ke op-amp tunggal.</p>
  </details>
  <details>
  <summary><h3>F. Kalibrasi Pabrik dan Prosedur Penyetelan Trimmer</h3></summary>
  <p><strong>Catatan:</strong> Menyusun instruksi kerja penyetelan (trimming) potensiometer presisi untuk aplikasi notch dan osilator referensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun SOP penyetelan trimmer multi-putaran (cermet 10–25 putaran) agar tercapai $f_0$, kedalaman notch, dan amplitudo osilator yang presisi.</p>
  <h4>Poin bahasan</h4><p>Urutan penyetelan bebas interaksi (setel $f_0$ dulu, baru $Q$ atau kedalaman notch, terakhir amplitudo AGC); pemilihan trimmer bertoleransi drift suhu rendah ($\le 100\text{ ppm}/^\circ\text{C}$); penguncian mekanis dengan *nail polish/threadlock* anti-getar.</p>
  <h4>Definisi &amp; notasi</h4><p>Iterasi konvergensi trimming: dua sampai tiga putaran penyesuaian hingga perubahan $<0{,}1\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk trimmer $20$ putaran bernilai $10\text{ k}\Omega$, resolusi per putaran adalah $500\ \Omega$ (dan sekitar $14\ \Omega$ per sudut $10^\circ$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Saat menyetel notch $50\text{ Hz}$ dengan trimmer $1\text{ k}\Omega$ seri resistor tetap $31{,}6\text{ k}\Omega$ ($\pm 1{,}5\%$ rentang trim), operator menginjeksi sinyal $50{,}00\text{ Hz}$ $1\text{ V}_{\text{rms}}$ lalu memutar trimmer hingga tegangan RMS keluaran jatuh di bawah $1\text{ mV}_{\text{rms}}$ ($-60\text{ dB}$). Latihan: Tentukan rentang trimmer optimal untuk mengoreksi toleransi kapasitor $\pm 2\%$ pada osilator $10\text{ kHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi laser-trimming pada wafer IC.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus integrasi proyek sebelum verifikasi akhir Bab 19. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Analog Devices MT-209; TI OPA2134/TL072/NE5532 Datasheet.</p>
  <h4>Kesalahan umum</h4><p>Memakai trimmer $100\%$ dari nilai resistor (mis. pot $50\text{ k}\Omega$ alih-alih $47\text{ k}\Omega + 5\text{ k}\Omega$ trimmer) sehingga penyetelan menjadi terlalu kasar dan rentan bergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Simulasi SPICE, Tata Letak PCB, dan Troubleshooting</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan teknik simulasi domain frekuensi/waktu di LTspice, panduan layout PCB sinyal rendah, dan diagnosis kerusakan meja kerja.</p>
  <details>
  <summary><h3>A. Simulasi Filter Aktif: Analisis .ac, .step, dan Monte Carlo</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan direktif LTspice untuk memvalidasi respons Bode dan dampak sebaran toleransi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis simulasi <code>.ac</code>, <code>.step param</code>, dan <code>.mc()</code> (Monte Carlo) untuk mengevaluasi sensitivitas produksi filter aktif.</p>
  <h4>Poin bahasan</h4><p>Penggunaan model makromodel SPICE resmi pabrikan (TI OPA2134/NE5532/TL072); pengecekan fasa serta *group delay* langsung di penampil kurva; menjalankan 100 iterasi Monte Carlo untuk melihat amplop sebaran $f_c$ dan $Q$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi LTspice <code>mc(val, tol)</code> mengambil sampel seragam dalam rentang $[\text{val}(1-\text{tol}), \text{val}(1+\text{tol})]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh sintaks: <code>.ac dec 200 10 10Meg</code> dan <code>.step param run 1 50 1</code> dengan nilai <code>{mc(10k,0.01)}</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Simulasi 50 iterasi Monte Carlo pada Sallen-Key $Q=5$ dengan resistor $\pm 1\%$ dan kapasitor $\pm 5\%$ menunjukkan puncak resonansi menyebar dari $+10\text{ dB}$ hingga $+22\text{ dB}$ (termasuk 4 iterasi yang tidak stabil). Mengganti kapasitor ke C0G $\pm 1\%$ menyempitkan sebaran menjadi $+13\text{ dB}\text{--}+15\text{ dB}$. Latihan: Tuliskan direktif <code>.ac</code> dan <code>.meas</code> untuk mencatat frekuensi $-3\text{ dB}$ otomatis di LTspice.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi perangkat lunak komersial lain (ADS/PSpice) secara sintaksis penuh.</p>
  <h4>Keterkaitan</h4><p>Validasi langsung teori sensitivitas Subbab 1.C dan Bab 2–5. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Memakai model *universal opamp* ideal tanpa batas GBW/SR untuk simulasi akhir sehingga masalah *Q-enhancement* tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>B. Simulasi Osilator: .tran, Initial Condition, dan .four</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi jebakan klasik osilator tidak mau mulai di simulasi SPICE yang bebas derau termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan simulasi transien osilator hingga kondisi tunak dan mengukur THD menggunakan direktif <code>.four</code> atau FFT.</p>
  <h4>Poin bahasan</h4><p>Penyebab osilator diam di simulator (tidak ada derau termal); penggunaan <code>.tran ... startup</code>, <code>.ic</code> (kondisi awal tegangan kapasitor), atau injeksi pulsa arus pendek; penetapan <code>max timestep</code> kecil ($\le T/100$) dan <code>.options plotwinsize=0</code> agar hasil FFT bersih.</p>
  <h4>Definisi &amp; notasi</h4><p><code>.four 1k V(out)</code>: analisis Fourier harmonik pada nada dasar $1\text{ kHz}$ selama periode terakhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk akurasi THD di bawah $0{,}01\%$, wajib dipasang <code>plotwinsize=0</code> (matikan kompresi gelombang) dan <code>max timestep</code> $\le 1/(1000 f_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk osilator Wien $1\text{ kHz}$, jalankan <code>.tran 0 200m 180m 1u</code> dengan <code>.options plotwinsize=0</code> dan <code>.four 1k 10 V(out)</code>. Dua puluh milidetik terakhir ($20$ siklus penuh) diambil setelah stabilisasi AGC tuntas. Latihan: Tentukan direktif <code>.tran</code> dan <code>.four</code> untuk osilator $20\text{ kHz}$ dengan waktu start-up sekitar $50\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Hasil <code>.four</code> dapat terlihat lebih baik dari alat nyata jika model SPICE tidak menyertakan distorsi kapasitor atau derau.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Loop-Breaking Subbab 11.E dan evaluasi THD Bab 12. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kompresi bawaan LTspice aktif (<code>plotwinsize</code> default) sehingga lantai FFT tampak penuh harmonik palsu sekitar $-50\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>C. Panduan Layout PCB Sinyal Rendah dan Decoupling</h3></summary>
  <p><strong>Catatan:</strong> Menyusun komponen, jalur ground bintang/plane, serta decoupling agar rangkaian terhindar dari osilasi parasitik dan dengung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tata letak PCB 2-layer untuk rangkaian filter aktif dan osilator bebas osilasi liar.</p>
  <h4>Poin bahasan</h4><p>Penempatan kapasitor decoupling $100\text{ nF}$ tepat di sebelah pin catu IC; meminimalkan luas simpul masukan inverting (*summing node*) yang sangat sensitif terhadap kapasitansi parasitik; pemakaian *solid ground plane* di sisi bawah; penghindaran kopling kapasitif jalur keluaran ke masukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Summing node: simpul impedansi tinggi pada pin inverting (<code>-</code>) op-amp tempat resistor dan kapasitor umpan balik bertemu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kapasitansi parasitik pad SMD + jalur ke ground plane sekitar $C_p \approx 1\text{--}3\text{ pF}$; bersama $R_f=100\text{ k}\Omega$, terbentuk kutub parasitik di $f_p = 1/(2\pi\times 10^5\times 2\times 10^{-12}) = 796\text{ kHz}$ yang bisa memicu *ringing*.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Menghilangkan *ground plane* tepat di bawah simpul inverting (<code>ground cutout</code>) menurunkan $C_p$ dari $2{,}5\text{ pF}$ ke $0{,}5\text{ pF}$, menggeser kutub parasitik dari $637\text{ kHz}$ naik ke $3{,}18\text{ MHz}$ — jauh di atas frekuensi kerja filter audio. Latihan: Identifikasi 3 aturan posisi komponen terpenting untuk layout Sallen-Key LPF.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan routing diferensial berkecepatan tinggi (USB/PCIe/DDR).</p>
  <h4>Keterkaitan</h4><p>Menyambung ke prinsip isolasi PCB Subbab 15.E dan 16.E. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Meletakkan jalur keluaran osilator gelombang kotak berayun cepat tepat paralel di sebelah simpul masukan filter berimpedansi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Komparasi Primer: Hitungan vs SPICE vs Pengukuran Lab</h3></summary>
  <p><strong>Catatan:</strong> Protokol verifikasi rekayasa untuk memvalidasi selisih antara teori, simulasi, dan perangkat keras nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat tabel rekonsiliasi tiga kolom (Hitungan Analitis, Hasil SPICE, Terukur Lab) dan menafsirkan sumber penyimpangan.</p>
  <h4>Poin bahasan</h4><p>Batas deviasi wajar ($\pm 2\%$ untuk $f_0$ C0G/E96, $\pm 5\%$ untuk $Q$ menengah); cara memisahkan kesalahan skematik dari efek probe osiloskop ($10\times$, $10\text{ M}\Omega \parallel 10\text{ pF}$) dan toleransi komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif persen: $\delta = \frac{|x_{\text{ukur}} - x_{\text{teori}}|}{x_{\text{teori}}}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat frekuensi $-3\text{ dB}$, penguatan pita lolos, $f_0$, $Q$, amplitudo puncak, THD, dan konsumsi arus diam $I_q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada prototipe MFB LPF $f_c=1{,}0\text{ kHz}$: Hitungan $1000\text{ Hz}$, SPICE (OPA2134) $996\text{ Hz}$ ($-0{,}4\%$), Terukur Lab $985\text{ Hz}$ ($-1{,}5\%$). Deviasi masih wajar dalam toleransi gabungan resistor $\pm 1\%$ dan kapasitor film $\pm 2\%$. Latihan: Tentukan penyebab paling mungkin bila $f_c$ terukur justru melesat $-25\%$ di bawah hitungan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi uji getar/thermal-shock industri.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke prosedur pengukuran Subbab 10.C dan 13.E. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan pengukuran lab terhadap teori ideal tanpa menyertakan pembacaan nilai aktual LCR meter dari kapasitor yang terpasang.</p>
  </details>
  <details>
  <summary><h3>E. Pohon Keputusan Troubleshooting Filter dan Osilator</h3></summary>
  <p><strong>Catatan:</strong> Panduan diagnosis langkah demi langkah untuk menangani lima gejala kerusakan paling sering di laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak akar masalah kerusakan menggunakan alur sistematis: catu daya $\to$ bias DC $\to$ sinyal AC $\to$ beban parasitik.</p>
  <h4>Poin bahasan</h4><p>Gejala 1: Filter berosilasi liar di frekuensi MHz (cek beban kapasitif, decoupling, ground loop). Gejala 2: Keluaran filter kliping asimetris (cek catu daya & virtual ground). Gejala 3: Titik $f_c$ meleset jauh (cek satuan nF vs pF atau pin kapasitor). Gejala 4: Osilator diam (cek margin start-up & bias). Gejala 5: Gelombang sinus rata di puncak (cek pembatas/AGC & slew rate).</p>
  <h4>Definisi &amp; notasi</h4><p>Isolasi tahap: memutus jalur sinyal antar-blok untuk memastikan apakah gangguan berasal dari tahap depan atau belakang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan pertama wajib selalu tegangan rel DC ($V_+$ dan $V_-$) serta arus diam ($I_q$); lonjakan $I_q > 2\times$ spesifikasi menandakan osilasi parasitik atau hubungan singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah rangkaian Sallen-Key LPF dengan TL072 seharusnya menarik $2{,}8\text{ mA}$ ($1{,}4\text{ mA/ch}$), tetapi amperemeter catu menunjukkan $18\text{ mA}$ dan IC terasa hangat. Pengecekan osiloskop pada bandwidth penuh menemukan osilasi liar $12\text{ MHz}$ karena kapasitor beban $100\text{ nF}$ terhubung langsung ke keluaran tanpa resistor isolasi. Latihan: Susun alur diagnosis untuk filter audio yang mengeluarkan dengung $100\text{ Hz}$ (bukan $50\text{ Hz}$).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis kerusakan IC internal tingkat die berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis start-up osilator Subbab 14.E. Sumber: Karki, J. (2002), TI SLOA024B; TI SLOA060; Horowitz, P., & Hill, W. (2015), The Art of Electronics (3rd ed.).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan osiloskop di mode <code>BW Limit 20 MHz</code> saat melacak osilasi parasitik RF yang menyebabkan IC memanas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Referensi Cepat, Tabel Komponen, dan Verifikasi Datasheet</h2></summary>
<p><strong>Catatan:</strong> Bab penutup yang merangkum tabel desain cepat, matriks komponen op-amp primer, dan rujukan literatur standar untuk produksi ebook.</p>
  <details>
  <summary><h3>A. Tabel Perbandingan Datasheet Op-Amp Primer (TI)</h3></summary>
  <p><strong>Catatan:</strong> Komparasi spesifikasi kunci TL072, TL072H, NE5532, dan OPA2134 bersumber langsung dari datasheet resmi Texas Instruments.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih op-amp yang tepat langsung dari matriks parameter tegangan catu, GBW, SR, rapat derau, arus bias, dan offset.</p>
  <h4>Poin bahasan</h4><p>Verifikasi sumber primer TI (TL072 Rev. W, TL072H, NE5532, OPA2134 Rev. B); perbedaan arsitektur input JFET (TL072/OPA2134) vs BJT (NE5532); kesesuaian terhadap aplikasi filter presisi vs audio vs catu rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh nilai mengacu pada kondisi uji datasheet resmi TI (suhu $25^\circ\text{C}$); periksa nilai min/typ/max untuk desain kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sumber data: <a href="https://www.ti.com/product/OPA2134">TI OPA2134</a>, <a href="https://www.ti.com/product/TL072">TI TL072</a>, <a href="https://www.ti.com/product/TL072H">TI TL072H</a>, dan <a href="https://www.ti.com/product/NE5532">TI NE5532</a>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan terverifikasi: OPA2134 (GBW $8\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$, $V_n=8\text{ nV}/\sqrt{\text{Hz}}$, THD $0{,}00008\%$, $I_B=5\text{ pA}$, catu $\pm 2{,}5\text{--}\pm 18\text{ V}$); NE5532 (GBW $10\text{ MHz}$, SR $9\text{ V}/\mu\text{s}$, $V_n=5\text{ nV}/\sqrt{\text{Hz}}$ @ $1\text{ kHz}$, $I_q=4\text{ mA/ch}$, catu $10\text{--}30\text{ V}$); TL072 (GBW $3\text{ MHz}$, SR $13\text{ V}/\mu\text{s}$, $V_n=37\text{ nV}/\sqrt{\text{Hz}}$, $V_{os}=6\text{ mV}$ max, $I_q=1{,}4\text{ mA/ch}$, catu $7\text{--}30\text{ V}$); TL072H (GBW $5{,}25\text{ MHz}$, SR $20\text{ V}/\mu\text{s}$, $V_{os}=4\text{ mV}$ max, $I_q=0{,}94\text{ mA/ch}$, catu $4{,}5\text{--}40\text{ V}$). Latihan: Pilih satu op-amp terbaik untuk filter EEG/audio berimpedansi sumber $100\text{ k}\Omega$ pada catu $\pm 5\text{ V}$.</p>
  <h4>Batas Cakupan</h4><p>Harga satuan dan stok distributor berubah mengikuti pasar; tidak dicantumkan sebagai angka tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi seluruh perhitungan GBW/SR/noise Bab 1–19. Sumber: TI OPA2134, TL072, TL072H & NE5532 Datasheet; TI SLOA024B & SLOA060; Analog Devices MT-209 & Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka spesifikasi TL072 klasik ($3\text{ MHz}$, $13\text{ V}/\mu\text{s}$) dengan revisi modern TL072H ($5{,}25\text{ MHz}$, $20\text{ V}/\mu\text{s}$).</p>
  </details>
  <details>
  <summary><h3>B. Tabel Koefisien Aproksimasi Orde 2–6 (Butterworth, Bessel, Chebyshev)</h3></summary>
  <p><strong>Catatan:</strong> Kumpulan konstanta $(f_0/f_c, Q)$ siap pakai untuk mempercepat sintesis filter aktif kaskade.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel nilai $Q$ dan faktor skala frekuensi $k_f$ untuk merancang filter orde-2 hingga orde-6 tanpa menurunkan ulang akar polinomial.</p>
  <h4>Poin bahasan</h4><p>Butterworth (semua $k_f=1$); Bessel (faktor normalisasi $f_0/f_c$ untuk $-3\text{ dB}$); Chebyshev $0{,}5\text{ dB}$ dan $1{,}0\text{ dB}$ ripple.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_f = f_0/f_c$: pengali frekuensi kutub tahap biquad terhadap frekuensi potong $-3\text{ dB}$ keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Butterworth: orde-2 ($Q=0{,}7071$); orde-3 ($1$ kutub + $Q=1{,}0000$); orde-4 ($Q_1=0{,}5412, Q_2=1{,}3066$); orde-6 ($Q_1=0{,}5176, Q_2=0{,}7071, Q_3=1{,}9319$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk LPF Bessel orde-4 ($f_c=1\text{ kHz}$), tahap 1 memiliki $k_{f1}=1{,}432, Q_1=0{,}5219$ ($f_{01}=1432\text{ Hz}$) dan tahap 2 memiliki $k_{f2}=1{,}606, Q_2=0{,}8055$ ($f_{02}=1606\text{ Hz}$). Latihan: Hitung frekuensi kutub tahap 1 dan 2 untuk LPF Chebyshev $1\text{ dB}$ orde-4 ($f_c=2\text{ kHz}$) dari tabel referensi Analog Devices Basic Linear Design Bab 8.</p>
  <h4>Batas Cakupan</h4><p>Untuk spesifikasi khusus (Cauer/Eliptik atau orde $>6$), gunakan skrip Python <code>scipy.signal</code> atau perangkat lunak perancangan resmi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Bab 1 (aproksimasi) dan Bab 5 (kaskade). Sumber: TI OPA2134, TL072, TL072H & NE5532 Datasheet; TI SLOA024B & SLOA060; Analog Devices MT-209 & Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengali $k_f > 1$ pada desain Bessel orde-4 sehingga titik $-3\text{ dB}$ keseluruhan meleset terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Deret Nilai Standar E24 dan E96 untuk Desain Praktis</h3></summary>
  <p><strong>Catatan:</strong> Panduan pembulatan hasil perhitungan analitis ke resistor dan kapasitor komersial yang mudah dibeli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih nilai resistor E96 ($1\%$) dan kombinasi paralel/seri kapasitor E12/E24 ($1\%\text{--}2\%$) untuk meminimalkan galat $f_0$ dan $Q$.</p>
  <h4>Poin bahasan</h4><p>Perbedaan langkah resolusi E24 ($\sim 10\%$) vs E96 ($\sim 2{,}4\%$); strategi paralel dua kapasitor identik untuk rasio $2:1$ (Sallen-Key Butterworth) dan $2C$ (Twin-T).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat pembulatan E96 maksimum $\le 1{,}2\%$ per nilai tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membentuk nilai $R$ dengan galat $<0{,}2\%$, gabungkan dua nilai E96 seri atau paralel bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hasil hitungan resistor $R=15{,}915\text{ k}\Omega$ dibulatkan ke E96 terdekat $15{,}8\text{ k}\Omega$ (galat $-0{,}72\%$) atau $16{,}0\text{ k}\Omega$ pada E24 (galat $+0{,}53\%$). Pada kasus $15{,}915\text{ k}\Omega$, nilai E24 $16\text{ k}\Omega$ ternyata sedikit lebih dekat secara nominal! Latihan: Cari nilai E96 terdekat dan hitung galat persennya untuk $R=7{,}234\text{ k}\Omega$ dan $R=31{,}831\text{ k}\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketersediaan ukuran kemasan SMD 0402/0603/0805.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada seluruh contoh perhitungan Bab 1–18. Sumber: TI OPA2134, TL072, TL072H & NE5532 Datasheet; TI SLOA024B & SLOA060; Analog Devices MT-209 & Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mencetak daftar BOM dengan nilai ideal non-standar seperti $15{,}915\text{ k}\Omega$ atau $20{,}37\text{ nF}$ yang tidak dijual di distributor.</p>
  </details>
  <details>
  <summary><h3>D. Daftar Pustaka Kunci dan Sumber Primer Industri</h3></summary>
  <p><strong>Catatan:</strong> Katalog lengkap catatan aplikasi resmi pabrikan dan buku teks akademik yang menopang seluruh perhitungan buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri setiap klaim rumus, batas komponen, dan grafik desain ke literatur primer yang sahih.</p>
  <h4>Poin bahasan</h4><p>Catatan aplikasi Texas Instruments (SLOA024B, SLOA060, SLOA049B); tutorial & handbook Analog Devices (MT-209, Basic Linear Design Ch. 8); datasheet TI (OPA2134, TL072, TL072H, NE5532); buku teks standar (Sedra/Smith, Horowitz/Hill, Franco, Mancini).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh rujukan dipilih berdasarkan otoritas teknis dan keterlacakan edisi/URL.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan produksi naskah: setiap angka karakteristik op-amp dan batas desain wajib dikutip dari sumber primer yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh verifikasi: Klaim $Q=1/(3-K)$ dan *stopband feedthrough* Sallen-Key terverifikasi langsung pada TI SLOA024B; syarat $SR > 2\pi V_p f_0$ dan *loop-breaking* osilator terverifikasi pada TI SLOA060; penyetelan independen $f_0$ dan $Q$ pada DABP terverifikasi pada Analog Devices MT-209. Latihan: Unduh SLOA024B dan cocokkan gambar kurva THS3001 dengan pembahasan Subbab 2.E.</p>
  <h4>Batas Cakupan</h4><p>Daftar ini berfokus pada literatur analog waktu-kontinu dan osilator dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup keterlacakan bibliografis seluruh Blueprint Buku 12. Sumber: TI OPA2134, TL072, TL072H & NE5532 Datasheet; TI SLOA024B & SLOA060; Analog Devices MT-209 & Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengutip blog anonim tanpa referensi revisi datasheet saat menetapkan batas tegangan atau Slew Rate.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Keselamatan Laboratorium dan Transisi ke Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Protokol kerja aman saat menguji rangkaian catu ganda $\pm 15\text{ V}$ serta jembatan ke buku berikutnya dalam rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur keselamatan listrik dasar di meja kerja dan memetakan transisi ke Buku 13 (*Feedback dan Stabilitas: Bode Plot dan Margin*).</p>
  <h4>Poin bahasan</h4><p>Batas arus pada catu daya lab (current limit $50\text{--}100\text{ mA}$ saat penyalaan pertama); bahaya pembalikan polaritas catu $\pm 15\text{ V}$ (IC cepat terbakar); pemakaian probe isolasi bila mengukur sinyal terkait jala-jala; keterkaitan langsung ke analisis stabilitas lingkar/margin fasa pada Buku 13.</p>
  <h4>Definisi &amp; notasi</h4><p>Current-limiting bench supply: catu daya laboratorium dengan pembatas arus otomatis untuk mencegah kerusakan katastropik saat salah pasang kabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada penyalaan awal filter dual OPA2134 ($I_q\approx 8\text{ mA}$ total), atur *current limit* di $50\text{ mA}$; jika arus langsung menyentuh batas, segera matikan catu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pemasangan terbalik satu kapasitor elektrolit decoupling $100\,\mu\text{F}/25\text{ V}$ pada rel $+15\text{ V}$ dapat memicu panas dan letupan kecil dalam hitungan detik bila *current limit* catu dibiarkan di $2\text{ A}$. Membatasi arus di $50\text{ mA}$ melindungi papan maupun mata teknisi. Latihan: Susun urutan aman penyalaan prototipe baru dari kondisi mati hingga pengukuran sinyal AC.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan keselamatan tegangan tinggi jala-jala AC ($>50\text{ V}_{\text{rms}}$); patuhi standar K3 dan IEC terkait.</p>
  <h4>Keterkaitan</h4><p>Menyambung langsung ke <strong>Blueprint Buku 13</strong> (*Feedback dan Stabilitas: Bode Plot dan Margin*) di rumpun Elektronika Analog dan Penguat. Sumber: TI OPA2134, TL072, TL072H & NE5532 Datasheet; TI SLOA024B & SLOA060; Analog Devices MT-209 & Basic Linear Design Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai klip ground probe osiloskop di dua titik berpotensi berbeda sehingga menimbulkan hubung singkat lewat kabel ground listrik gedung.</p>
  </details>
</details>

<h2>Daftar Pustaka Kunci &amp; Sumber Datasheet Primer</h2>
<ol>
  <li>Karki, J. (2002). <em>Analysis of the Sallen-Key Architecture</em> (Application Report SLOA024B). Texas Instruments. <a href="https://www.ti.com/lit/pdf/sloa024">https://www.ti.com/lit/pdf/sloa024</a></li>
  <li>Texas Instruments. (2001). <em>Sine-Wave Oscillator</em> (Application Report SLOA060). <a href="https://www.ti.com.cn/lit/pdf/SLOA060">https://www.ti.com.cn/lit/pdf/SLOA060</a></li>
  <li>Mancini, R. (Ed.). (2002). <em>Op Amps for Everyone — Chapter 16: Active Filter Design Techniques</em> (SLOA049B). Texas Instruments.</li>
  <li>Zumbahlen, H. (2008). <em>Mini Tutorial MT-209: Dual Amplifier Band-Pass Filter</em>. Analog Devices. <a href="https://www.analog.com/media/en/training-seminars/tutorials/MT-209.pdf">https://www.analog.com/media/en/training-seminars/tutorials/MT-209.pdf</a></li>
  <li>Analog Devices. (2008). <em>Basic Linear Design — Chapter 8: Analog Filters</em>. <a href="https://www.analog.com/media/en/training-seminars/design-handbooks/basic-linear-design/chapter8.pdf">https://www.analog.com/media/en/training-seminars/design-handbooks/basic-linear-design/chapter8.pdf</a></li>
  <li>Texas Instruments. <em>OPA134, OPA2134, OPA4134 High-Performance SoundPlus Audio Operational Amplifiers</em> (Rev. B). <a href="https://www.ti.com/product/OPA2134">https://www.ti.com/product/OPA2134</a></li>
  <li>Texas Instruments. <em>TL072 / TL07xx Low-Noise, FET-Input Operational Amplifiers</em> (Rev. W). <a href="https://www.ti.com/product/TL072">https://www.ti.com/product/TL072</a></li>
  <li>Texas Instruments. <em>TL072H Low-Noise, FET-Input Operational Amplifier</em>. <a href="https://www.ti.com/product/TL072H">https://www.ti.com/product/TL072H</a></li>
  <li>Texas Instruments. <em>NE5532x, SA5532x Dual Low-Noise Operational Amplifiers</em>. <a href="https://www.ti.com/product/NE5532">https://www.ti.com/product/NE5532</a></li>
  <li>Sedra, A. S., Smith, K. C., Chan Carusone, T., &amp; Gaudet, V. (2020). <em>Microelectronic Circuits</em> (8th ed.). Oxford University Press.</li>
  <li>Horowitz, P., &amp; Hill, W. (2015). <em>The Art of Electronics</em> (3rd ed.). Cambridge University Press.</li>
  <li>Franco, S. (2015). <em>Design with Operational Amplifiers and Analog Integrated Circuits</em> (4th ed.). McGraw-Hill Education.</li>
</ol>
