<h1>Spektroskopi Fonon: Raman dan Neutron Inelastic Scattering</h1>

<p><strong>Bidang:</strong> 03. FISIKA &rsaquo; Fisika Zat Padat dan Material &rsaquo; Fonon dan Sifat Termal &rsaquo; <strong>Buku 14</strong></p>
<p><strong>Batas Cakupan:</strong> Spektroskopi Raman untuk mode fonon kristal dan aturan seleksi polarisasi; hamburan neutron tak elastis (INS) untuk pemetaan dispersi fonon dan kerapatan keadaan vibrasi (VDOS); serta hamburan Brillouin (BLS) untuk mode akustik dan konstanta elastik. <strong>TIDAK</strong> membahas Raman untuk molekul (berada pada cabang Fisika Atom, Molekul, dan Optik).</p>
<p><strong>Struktur:</strong> 18 bab, 93 subbab (variasi 5–6 subbab per bab). Seluruh angka contoh diverifikasi dengan Python dan dirujuk ke sumber primer otoritatif pada bagian Daftar Pustaka.</p>

<h2>Daftar Bab Buku 14</h2>

<details>
<summary><h2>Bab 1: Landasan Hamburan Tak Elastis dan Konservasi Energi-Momentum pada Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan fondasi kinematik bersama bagi hamburan Raman, Brillouin, dan neutron tak elastis (INS) dalam kisi periodik. Pembahasan membandingkan skala panjang gelombang foton tampak dan neutron termal untuk menjelaskan mengapa foton terbatas di sekitar titik Gamma sedangkan neutron mampu memetakan seluruh zona Brillouin.</p>
  <details>
  <summary><h3>A. Skala energi dan momentum foton tampak terhadap neutron termal</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kuantitatif $k$ dan $E$ antara probe foton dan neutron terhadap batas zona Brillouin kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar vektor gelombang transfer $q$ foton laser tampak dan neutron termal, lalu membandingkannya terhadap dimensi zona Brillouin kristal (Kittel, 2005; Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Hamburan hamburan balik foton $\lambda_L = 514{,}5\,\text{nm}$ pada silikon ($n=4{,}22$); dimensi zona Brillouin $\Gamma\text{--}X$ untuk $a=5{,}431\,\text{\AA}$; energi dan panjang gelombang de Broglie neutron termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_L = 2\pi n/\lambda_L$ (vektor gelombang foton dalam medium); $q = k_i - k_f$ (transfer momentum, $\text{\AA}^{-1}$); $a$ (konstanta kisi, $\text{\AA}$); $m_n = 1{,}6749\times 10^{-27}\,\text{kg}$ (massa neutron).</p>
  <h4>Rumus &amp; prosedur</h4><p>$q_{\text{Raman, maks}} \approx \frac{4\pi n}{\lambda_L}$; untuk neutron termal, $E_n = \frac{\hbar^2 k_n^2}{2m_n} \approx 2{,}07212\,k_n^2\,\text{meV}$ (dengan $k_n$ dalam $\text{\AA}^{-1}$). Bandingkan $q$ terhadap $q_{\text{BZ}} = 2\pi/a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si ($n=4{,}22$, $\lambda_L=514{,}5\,\text{nm}$), $q_{\text{Raman}} = 4\pi(4{,}22)/(514{,}5\times 10^{-9}\,\text{m}) = 1{,}031\times 10^8\,\text{m}^{-1} = 0{,}01031\,\text{\AA}^{-1}$, hanya $0{,}89\%$ dari $q_{\text{BZ}}=1{,}157\,\text{\AA}^{-1}$. Sebaliknya, neutron $\lambda_n=1{,}8\,\text{\AA}$ memiliki $k_n=3{,}491\,\text{\AA}^{-1}$ dan $E_n=25{,}25\,\text{meV}$. Latihan: hitung $q_{\text{Raman}}/q_{\text{BZ}}$ untuk laser $632{,}8\,\text{nm}$ pada Si ($n=3{,}88$).</p>
  <h4>Batas Cakupan</h4><p>Analisis terbatas pada kristal periodik tiga dimensi dengan refraksi isotropik; tidak mencakup hamburan cahaya permukaan atau gelombang evanesen logam.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kinematik bagi Bab 2 (teori Raman), Bab 8 (kinematika INS), dan Bab 12 (hamburan Brillouin).</p>
  <h4>Kesalahan umum</h4><p>Keliru mengonversi $\text{m}^{-1}$ ke $\text{\AA}^{-1}$ dengan membagi $10^8$ alih-alih $10^{10}$, sehingga melebih-lebihkan jangkauan Raman sebesar 100 kali.</p>
  </details>
  <details>
  <summary><h3>B. Hukum konservasi energi dan momentum kristal pada proses satu fonon</h3></summary>
  <p><strong>Catatan:</strong> Perumusan proses Stokes (penciptaan fonon) dan anti-Stokes (penyerapan fonon) beserta vektor kisi resiprokal $G$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan konservasi energi dan kuasi-momentum untuk proses penciptaan serta penyerapan satu fonon dalam kisi Bravais maupun non-Bravais (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Definisi momentum kristal $\hbar q$; peran vektor kisi resiprokal $G$ pada proses Umklapp; pemisahan cabang Stokes dan anti-Stokes; kesetimbangan energi pada suhu ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_i, \omega_f$ (frekuensi sudut probe datang dan terhambur, $\text{rad/s}$); $\omega_s(q)$ (frekuensi cabang fonon $s$); $G$ (vektor kisi resiprokal, $\text{\AA}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$\hbar\omega_i - \hbar\omega_f = \pm \hbar\omega_s(q)$ (tanda $+$ Stokes, $-$ anti-Stokes) dan $k_i - k_f = \pm q + G$. Identifikasi zona Brillouin pertama dengan memilih $G$ sehingga $q$ terletak di dalam Wigner-Seitz sel resiprokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fonon optik Si pada $520{,}5\,\text{cm}^{-1}$ ($\hbar\omega = 64{,}53\,\text{meV}$, $f = 15{,}60\,\text{THz}$), proses Stokes menurunkan energi foton sebesar $64{,}53\,\text{meV}$. Latihan: tentukan energi foton terhambur Stokes dan anti-Stokes untuk laser $532\,\text{nm}$ ($2{,}3305\,\text{eV}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan proses satu fonon orde pertama; hamburan dua fonon dan multifonon dibahas pada Bab 7 dan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk aturan seleksi Raman (Bab 4) dan pemetaan kurva dispersi TAS (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan vektor kisi resiprokal $G$ pada INS sehingga salah memetakan pengukuran di zona Brillouin tinggi ke cabang dispersi pertama.</p>
  </details>
  <details>
  <summary><h3>C. Statistik okupansi Bose-Einstein dan ketergantungan suhu intensitas</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara suhu sampel, okupansi fonon termal $n(\omega,T)$, serta rasio intensitas Stokes terhadap anti-Stokes.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor populasi Bose-Einstein untuk memprediksi rasio intensitas anti-Stokes terhadap Stokes dan mengekstrak suhu efektif kisi (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Fungsi distribusi Bose-Einstein; suku penciptaan $n+1$ dan penyerapan $n$; limit suhu rendah $k_B T \ll \hbar\omega$ dan suhu tinggi $k_B T \gg \hbar\omega$; termometri Raman.</p>
  <h4>Definisi &amp; notasi</h4><p>$n(\omega,T) = [\exp(\hbar\omega/k_B T) - 1]^{-1}$; $k_B = 1{,}380649\times 10^{-23}\,\text{J/K}$; $I_S, I_{\text{AS}}$ (intensitas terintegrasi puncak Stokes dan anti-Stokes).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\frac{n}{n+1} = \exp(-\hbar\omega/k_B T)$. Untuk Raman dengan deteksi laju foton (CCD), sertakan faktor frekuensi $(\omega_L+\omega)^4/(\omega_L-\omega)^4$ (atau $\omega^3$ untuk jumlah foton per detik). Langkah: ukur luas puncak, koreksi efisiensi detektor, lalu hitung $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $E=10\,\text{meV}$ dan $T=300\,\text{K}$, $n_{\text{BE}} = 2{,}12$. Untuk Si ($520{,}5\,\text{cm}^{-1}$, $\lambda_L=514{,}5\,\text{nm}$, $300\,\text{K}$), $I_{\text{AS}}/I_S = 0{,}1021$; untuk intan ($1332\,\text{cm}^{-1}$), rasio turun ke $0{,}00291$. Latihan: hitung $I_{\text{AS}}/I_S$ Si pada $500\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kesetimbangan termal tanpa pemanasan laser lokal berlebih; efek Raman resonan yang merusak rasio ideal dibahas di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan spektroskopi suhu-terkendali (Bab 15) dan faktor Bose pada $S(Q,\omega)$ neutron (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio $I_{\text{AS}}/I_S$ mentah sebagai termometer tanpa mengoreksi respons spektral kisi difraksi dan detektor CCD.</p>
  </details>
  <details>
  <summary><h3>D. Konversi satuan spektroskopi: cm^-1, THz, meV, dan panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Kesetaraan numerik dan konvensi pelaporan energi vibrasi kisi antar-komunitas Raman, Brillouin, dan neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan konversi bolak-balik yang tepat antara bilangan gelombang ($\text{cm}^{-1}$), frekuensi ($\text{THz}$, $\text{GHz}$), dan energi ($\text{meV}$) (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Konvensi bilangan gelombang spektroskopi $\tilde{\nu} = 1/\lambda$; perbedaan frekuensi sudut $\omega$ dan frekuensi linier $f$; standar pelaporan Raman ($\text{cm}^{-1}$), Brillouin ($\text{GHz}$), dan INS ($\text{meV}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$1\,\text{meV} \approx 8{,}06554\,\text{cm}^{-1} \approx 0{,}24180\,\text{THz}$; $1\,\text{THz} \approx 33{,}3564\,\text{cm}^{-1} \approx 4{,}13567\,\text{meV}$; $h = 6{,}62607\times 10^{-34}\,\text{J\,s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $E(\text{meV}) = hc(100\,\tilde{\nu})/\text{meV}$ dan $f(\text{THz}) = c(100\,\tilde{\nu})/10^{12}$. Untuk pergeseran Brillouin dalam $\text{GHz}$, konversikan ke $\text{cm}^{-1}$ dengan membagi $29{,}9792$.</p>
  <h4>Contoh &amp; latihan</h4><p>Puncak intan $1332\,\text{cm}^{-1}$ setara dengan $165{,}15\,\text{meV}$ dan $39{,}93\,\text{THz}$. Pergeseran Brillouin $\text{SiO}_2$ sebesar $32{,}71\,\text{GHz}$ setara dengan $1{,}091\,\text{cm}^{-1}$. Latihan: konversikan mode akustik $2{,}5\,\text{THz}$ ke $\text{meV}$ dan $\text{cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergeseran Doppler relativistik atau koreksi indeks bias udara ke vakum pada spektroskopi inframerah ultra-presisi.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab eksperimen (Bab 5–16) untuk menyandingkan data Raman dan INS dalam satu skala energi.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan satuan frekuensi sudut $\omega$ ($\text{rad/s}$) dengan frekuensi linier $\nu$ ($\text{Hz}$) saat menghitung faktor $2\pi$.</p>
  </details>
  <details>
  <summary><h3>E. Peta perbandingan metode Raman, Brillouin, dan INS dalam studi fonon</h3></summary>
  <p><strong>Catatan:</strong> Matriks keputusan pemilihan teknik spektroskopi berdasarkan resolusi energi, rentang $q$, ukuran sampel, dan selektivitas simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kombinasi teknik spektroskopi fonon yang paling sesuai untuk menjawab persoalan fisika zat padat tertentu (Brockhouse, 1995; Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Resolusi energi ($\mu\text{eV}$ pada Brillouin hingga $\text{meV}$ pada INS); kebutuhan volume sampel (mikrometer pada mikro-Raman vs. sentimeter kubik pada INS); kendala sampel opak dan absorpsi neutron.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E$ (resolusi energi penuh setengah maksimum); $V_s$ (volume sampel minimum); $\sigma_a$ (penampang absorpsi neutron).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kebutuhan: (1) mode optik $q\approx 0$ pada film tipis $\rightarrow$ Raman; (2) kecepatan bunyi dan mode akustik $\text{GHz}$ $\rightarrow$ Brillouin; (3) dispersi seluruh zona Brillouin $\rightarrow$ INS atau IXS.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kristal tunggal GaAs baru, Raman mengidentifikasi mode LO/TO di $\Gamma$, Brillouin menentukan konstanta elastik $C_{11}, C_{12}, C_{44}$ pada $63{,}13\,\text{GHz}$ ($\lambda=532\,\text{nm}$, $n=3{,}55$, $v_L=4730\,\text{m/s}$), dan INS memetakan cabang akustik/optik hingga batas $X$ dan $L$. Latihan: susun strategi karakterisasi untuk kristal tipis $\text{MoS}_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hamburan sinar-X tak elastis (IXS) secara rinci kecuali sebagai pembanding ringkas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi seluruh buku sebelum masuk ke pembahasan teoritis mendalam pada Bab 2–18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memetakan cabang fonon akustik di batas zona Brillouin menggunakan Raman orde pertama saja.</p>
  </details>
  <details>
  <summary><h3>F. Prinsip ketakpastian Heisenberg dan batas resolusi instrumen</h3></summary>
  <p><strong>Catatan:</strong> Hubungan mendasar antara lebar garis energi/frekuensi yang teramati, waktu hidup fonon, dan resolusi spektrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir batas waktu hidup minimum yang dapat diselesaikan berdasarkan lebar energi instrumen Raman, INS, dan BLS (Kittel, 2005; Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Ketakpastian energi-waktu $\Delta E\,\Delta t \ge \hbar/2$; batas waktu koherensi; perbandingan resolusi energi BLS ($\mu\text{eV}$), Raman ($\sim 0{,}05\,\text{meV}$), dan INS ($\sim 0{,}1$–$1\,\text{meV}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau = \hbar/\Delta E$ (untuk profil Lorentzian penuh $\Delta E = \text{FWHM}$); $\hbar = 0{,}65821\,\text{meV\,ps}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resolusi waktu dari FWHM instrumen: jika spektrometer memiliki $\text{FWHM} = 0{,}10\,\text{meV}$, maka waktu hidup lebih lama dari $\sim 6{,}6\,\text{ps}$ akan tampak dibatasi oleh instrumen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada INS resolusi $0{,}5\,\text{meV}$, fonon berumur $1{,}52\,\text{ps}$ (Si, $\Gamma \approx 0{,}43\,\text{meV}$) masih sebanding dengan lebar alat, sedangkan pada Raman ($\sim 0{,}05\,\text{meV}$) waktu hidup tersebut dapat diekstrak sangat akurat. Latihan: hitung lebar energi FWHM ($\text{meV}$) yang bersesuaian dengan waktu hidup fonon $10\,\text{ps}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelebaran Doppler termal gas karena seluruh sampel berupa kristal padat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan resolusi instrumen di Bab 1.E sebelum masuk ke analisis profil garis pada Bab 2.D dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim telah mengukur waktu hidup fonon $&gt;50\,\text{ps}$ langsung dari lebar puncak INS standar beresolusi $1\,\text{meV}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teori Klasik dan Kuantum Hamburan Raman pada Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan mekanisme fisis hamburan Raman pada kisi kristal dari pendekatan polarisabilitas klasik hingga teori perturbasi kuantum orde ketiga Loudon. Fokusnya adalah hubungan antara modulasi kerentanan listrik $\chi$ oleh koordinat normal fonon $Q_k$ dan intensitas cahaya terhambur.</p>
  <details>
  <summary><h3>A. Polarisabilitas makroskopis dan tensor kerentanan listrik termodulasi</h3></summary>
  <p><strong>Catatan:</strong> Ekspansi Taylor tensor kerentanan listrik $\chi_{ij}$ terhadap perpindahan atom dan kemunculan frekuensi samping $\omega_L \pm \omega_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan komponen medan polarisasi induksi untuk hamburan Rayleigh, Stokes, dan anti-Stokes pada kristal (Loudon, 1964).</p>
  <h4>Poin bahasan</h4><p>Polarisasi makroskopis $P = \varepsilon_0 \chi E$; ekspansi $\chi(Q) = \chi_0 + (\partial\chi/\partial Q)Q + \frac{1}{2}(\partial^2\chi/\partial Q^2)Q^2$; munculnya suku penjumlahan dan pengurangan frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\chi_{ij}$ (tensor kerentanan listrik nir-dimensi); $Q_s$ (koordinat normal fonon cabang $s$); $R_{ij} = (\partial\chi_{ij}/\partial Q_s)_0$ (tensor Raman orde pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $E(t) = E_0\cos(\omega_L t)$ dan $Q(t) = Q_0\cos(\omega_s t)$ ke $P = \varepsilon_0\chi E$, lalu gunakan identitas trigonometri hasil kali kosinus untuk memisahkan suku $\omega_L$, $\omega_L - \omega_s$, dan $\omega_L + \omega_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal Si ($O_h$), modulasi $\chi$ oleh mode $F_{2g}$ pada $520{,}5\,\text{cm}^{-1}$ menghasilkan komponen non-diagonal tensor $R$ yang memutar polarisasi cahaya terhambur sebesar $90^\circ$. Latihan: jabarkan suku orde dua yang menghasilkan frekuensi $2\omega_s$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan klasik gagal menjelaskan rasio intensitas Stokes terhadap anti-Stokes yang asimetris pada suhu rendah; koreksi kuantum diberikan di subbab B.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan definisi tensor Raman yang dipakai pada aturan seleksi geometri Porto (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua getaran kisi memodulasi momen dipol ($\partial\mu/\partial Q \neq 0$) padahal Raman ditentukan oleh modulasi polarisabilitas/kerentanan ($\partial\chi/\partial Q \neq 0$).</p>
  </details>
  <details>
  <summary><h3>B. Teori kuantum Loudon untuk hamburan Raman orde pertama</h3></summary>
  <p><strong>Catatan:</strong> Proses tiga langkah berbasis teori perturbasi ketergantungan waktu orde ketiga: absorpsi foton, interaksi elektron-fonon, dan emisi foton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan ekspresi amplitudo hamburan Raman Loudon dan peran keadaan antara elektronik virtual (Loudon, 1964; Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Hamiltonian interaksi elektron-radiasi $H_{\text{ER}}$ dan elektron-fonon $H_{\text{EP}}$; penjumlahan atas semua keadaan antara elektronik; penyebut resonansi energi.</p>
  <h4>Definisi &amp; notasi</h4><p>$|i\rangle, |a\rangle, |b\rangle, |f\rangle$ (keadaan awal, antara, dan akhir sistem elektron-fonon); $\hbar\omega_L$ (energi foton laser); $E_a, E_b$ (energi keadaan elektronik antara).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis amplitudo transisi orde ketiga: $R_{\text{fi}} \propto \sum_{a,b} \frac{\langle f|H_{\text{ER}}|b\rangle\langle b|H_{\text{EP}}|a\rangle\langle a|H_{\text{ER}}|i\rangle}{(E_b - \hbar\omega_s - E_i)(E_a - \hbar\omega_L - E_i)}$. Evaluasi enam urutan waktu diagram Feynman.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika $\hbar\omega_L$ jauh di bawah celah pita $E_g$ (mis. laser $1064\,\text{nm}$ pada intan $E_g=5{,}47\,\text{eV}$), penyebut energi hampir konstan sehingga $R$ independen terhadap $\lambda_L$. Latihan: identifikasi urutan diagram Feynman yang mendominasi saat $\hbar\omega_L \approx E_g$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengikutsertakan efek eksiton Wannier-Mott yang signifikan pada semikonduktor resonan (lihat Bab 7).</p>
  <h4>Keterkaitan</h4><p>Dasar matematis langsung untuk Raman resonan dan profil eksitasi pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan keadaan antara elektronik sebagai keadaan nyata berumur panjang seperti pada fotoluminesensi, bukan keadaan virtual sementara.</p>
  </details>
  <details>
  <summary><h3>C. Penampang hamburan diferensial dan ketergantungan frekuensi $\omega^4$</h3></summary>
  <p><strong>Catatan:</strong> Hubungan antara intensitas cahaya terhambur per satuan sudut ruang dan satuan frekuensi terhadap tensor Raman dan kerapatan keadaan fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan intensitas Raman relatif saat mengganti panjang gelombang laser eksitasi di luar daerah resonansi (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Radiasi dipol listrik $\propto \omega_s^4$; koreksi indeks bias medium $n_s/n_i$; faktor Bose-Einstein $n+1$ (Stokes) dan $n$ (anti-Stokes); perbedaan efisiensi deteksi energi vs. cacah foton.</p>
  <h4>Definisi &amp; notasi</h4><p>$d^2\sigma/(d\Omega\,d\omega_s)$ (penampang hamburan diferensial ganda, $\text{m}^2\,\text{sr}^{-1}\,\text{s}$); $e_i, e_s$ (vektor polarisasi foton datang dan terhambur).</p>
  <h4>Rumus &amp; prosedur</h4><p>$I_S \propto \omega_s^4 \frac{n_s}{n_i} |e_s \cdot R \cdot e_i|^2 (n(\omega,T) + 1) L(\omega_s)$, dengan $L(\omega_s)$ adalah profil bentuk garis Lorentzian. Gunakan $\omega_s \approx \omega_L$ untuk taksiran cepat non-resonan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti laser dari $785\,\text{nm}$ ke $532\,\text{nm}$ pada kristal transparan meningkatkan faktor hamburan non-resonan sebesar $(785/532)^4 \approx 4{,}74$ kali. Latihan: hitung rasio efisiensi hamburan antara laser $633\,\text{nm}$ dan $488\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kedalaman penetrasi optik $\delta = 1/\alpha(\omega_L)$ pada kristal opak yang membatasi volume hamburan efektif.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan kuantitatif kalibrasi intensitas Raman pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum $\omega^4$ secara buta pada bahan menyerap seperti Si tanpa memasukkan faktor absorpsi dan indeks bias kompleks.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk garis Lorentzian, lebar alami, dan waktu hidup fonon</h3></summary>
  <p><strong>Catatan:</strong> Kaitan antara anharmonisitas kisi, pelebaran homogen $\Gamma$, serta waktu hidup peluruhan fonon $\tau$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak waktu hidup fonon dari lebar penuh setengah maksimum (FWHM) puncak Raman setelah koreksi resolusi instrumen (Kittel, 2005; Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Transformasi Fourier peluruhan eksponensial teredam; profil Lorentzian vs. Gaussian (instrumental); konvolusi profil Voigt; mekanisme Klemens peluruhan fonon optik menjadi dua fonon akustik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Gamma$ (FWHM intrinsik, $\text{cm}^{-1}$ atau $\text{meV}$); $\tau$ (waktu hidup fonon, $\text{ps}$); $c = 2{,}99792\times 10^8\,\text{m/s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>De-konvolusi lebar instrumen (mis. $\Gamma_{\text{Voigt}}$), lalu hitung waktu hidup melalui $\tau = \frac{1}{2\pi c \Gamma_{\text{cm}^{-1}}}$. Jika $\Gamma$ dalam $\text{meV}$, gunakan $\tau = \hbar/\Gamma$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak optik Si pada $300\,\text{K}$ dengan $\Gamma = 3{,}5\,\text{cm}^{-1}$, diperoleh $\tau = 1/(2\pi \times 2{,}99792\times 10^8 \times 350) = 1{,}52\,\text{ps}$. Latihan: hitung $\tau$ intan jika FWHM intrinsiknya $1{,}6\,\text{cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi profil Lorentzian murni tidak berlaku jika terdapat ketidakseragaman regangan/cacat yang menimbulkan pelebaran tak homogen Gaussian.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan efek suhu anharmonik (Bab 15) dan karakterisasi kualitas kristal (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan FWHM mentah spektrum tanpa mengurangi resolusi spektrometer sehingga menaksir waktu hidup fonon terlalu pendek.</p>
  </details>
  <details>
  <summary><h3>E. Efek medan makroskopis dan pemisahan LO-TO pada kristal polar</h3></summary>
  <p><strong>Catatan:</strong> Interaksi gelombang fonon optik longitudinal dengan medan listrik makroskopis dan hubungan Lyddane-Sachs-Teller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme hamburan potensial deformasi (DP) dan interaksi Fröhlich pada mode optik polar seperti GaAs dan ZnO (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Muatan efektif Born $Z^*$; medan depolarisasi longitudinal; pergeseran $\omega_{\text{LO}} &gt; \omega_{\text{TO}}$; hukum Lyddane-Sachs-Teller $\omega_{\text{LO}}^2/\omega_{\text{TO}}^2 = \varepsilon_0/\varepsilon_\infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_0, \varepsilon_\infty$ (konstanta dielektrik statis dan frekuensi tinggi); $d_{\text{DP}}$ (potensial deformasi); $E_{\text{LO}}$ (medan listrik makroskopis fonon LO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tensor Raman efektif untuk mode LO dengan menambahkan suku elektro-optik $R_{\text{LO}} = R_{\text{TO}} + \frac{\partial\chi}{\partial E}E_{\text{LO}}$, serta cek rasio $\omega_{\text{LO}}/\omega_{\text{TO}} = \sqrt{\varepsilon_0/\varepsilon_\infty}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GaAs ($\omega_{\text{TO}}=268{,}6\,\text{cm}^{-1}$, $\omega_{\text{LO}}=292{,}0\,\text{cm}^{-1}$), rasio kuadrat frekuensi sebesar $1{,}182$, sesuai rasio dielektrik $\varepsilon_0/\varepsilon_\infty \approx 12{,}9/10{,}9 = 1{,}183$. Latihan: prediksi $\omega_{\text{LO}}$ bila $\omega_{\text{TO}}=200\,\text{cm}^{-1}$ dan $\varepsilon_0/\varepsilon_\infty=1{,}25$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pembentukan fonon-polariton pada sudut hamburan maju ($q \to 0$) yang dibahas terpisah sebagai kasus batas dispersi polar.</p>
  <h4>Keterkaitan</h4><p>Kritis untuk menafsirkan spektrum semikonduktor III-V/II-VI di Bab 4 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi mode LO dan TO pada kristal ionik identik di titik $\Gamma$ sebagaimana terjadi pada kristal kovalen nonpolar (Si, Ge, intan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Teori Grup Kristal untuk Klasifikasi Mode Vibrasi Titik Gamma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan algoritma sistematis teori grup untuk menentukan jumlah, degenerasi, dan aktivitas Raman/IR seluruh mode normal pada pusat zona Brillouin ($q=0$).</p>
  <details>
  <summary><h3>A. Grup titik kristalografi dan representasi tereduksi $\Gamma_{\text{tot}}$</h3></summary>
  <p><strong>Catatan:</strong> Konstruksi matriks transformasi perpindahan atom $(x,y,z)$ di bawah operasi simetri grup titik kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung karakter representasi total $\chi_{\text{tot}}(R)$ untuk setiap kelas operasi simetri pada sel primitif kristal (Loudon, 1964; Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Jumlah atom yang tidak berpindah $N_u(R)$; kontribusi karakter per atom tak berpindah untuk rotasi sejati ($1+2\cos\theta$) dan rotasi tak sejati ($-1+2\cos\theta$); tabel karakter.</p>
  <h4>Definisi &amp; notasi</h4><p>$N_u(R)$ (jumlah atom invarian terhadap operasi $R$); $\theta$ (sudut rotasi operasi simetri); $h$ (orde grup titik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap kelas $R$: tentukan $N_u(R)$, lalu hitung $\chi_{\text{tot}}(R) = N_u(R)(\pm 1 + 2\cos\theta)$ (tanda $+$ untuk $E, C_n$; tanda $-$ untuk $i, \sigma, S_n$). Verifikasi $\chi_{\text{tot}}(E) = 3N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sel primitif Si (2 atom, grup $O_h$), $N_u(E)=2\Rightarrow \chi(E)=6$; pada $C_3$ kedua atom tetap $\Rightarrow \chi(C_3)=0$. Reduksi menghasilkan $\Gamma_{\text{tot}} = F_{1u}$ (akustik) $+ F_{2g}$ (optik). Latihan: hitung $\chi_{\text{tot}}(R)$ untuk struktur zinc-blende GaAs ($T_d$, 2 atom).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada pusat zona Brillouin ($q=0$); untuk $q \neq 0$ diperlukan grup kecil vektor gelombang $G_k$.</p>
  <h4>Keterkaitan</h4><p>Masukan utama bagi reduksi mode akustik/optik di subbab B dan aturan seleksi Raman/IR di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sel satuan konvensional kubik berpusat muka (8 atom pada Si) alih-alih sel primitif (2 atom), sehingga memunculkan mode terlipat palsu.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi representasi tak tereduksi dan pemisahan mode akustik</h3></summary>
  <p><strong>Catatan:</strong> Rumus proyeksi ortogonal untuk mengurai $\Gamma_{\text{tot}}$ menjadi jumlah langsung representasi tak tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan tiga mode akustik translasi $\Gamma_{\text{ak}}$ dari $3N-3$ mode optik $\Gamma_{\text{opt}}$ secara eksak (Loudon, 1964).</p>
  <h4>Poin bahasan</h4><p>Rumus reduksi $a_\gamma = \frac{1}{h}\sum_R g_R \chi^{(\gamma)*}(R)\chi_{\text{tot}}(R)$; identifikasi mode akustik sebagai representasi vektor polar $(x,y,z)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a_\gamma$ (multiplisitas representasi tak tereduksi $\gamma$); $g_R$ (jumlah elemen dalam kelas simetri $R$); $d_\gamma$ (dimensi/degenerasi mode).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $a_\gamma$ untuk setiap baris tabel karakter, pastikan $\sum_\gamma a_\gamma d_\gamma = 3N$, lalu kurangkan representasi transformasi $(x,y,z)$ sebagai $\Gamma_{\text{ak}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GaAs ($T_d$, $h=24$, 2 atom), $\Gamma_{\text{tot}} = 2T_2$. Karena $(x,y,z)$ bertransformasi sebagai $T_2$, maka $\Gamma_{\text{ak}} = T_2$ dan $\Gamma_{\text{opt}} = T_2$ (terpecah menjadi LO dan TO oleh medan makroskopis). Latihan: urai $\Gamma_{\text{tot}}$ untuk struktur wurtzite ZnO ($C_{6v}$, 4 atom).</p>
  <h4>Batas Cakupan</h4><p>Tidak menentukan urutan energi antar-mode yang berbeda; nilai frekuensi tetap membutuhkan model gaya kisi atau DFPT.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk menentukan mode mana yang aktif Raman, IR, atau bisu di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengurangan mode akustik translasi sehingga melaporkan jumlah mode optik berlebih sebanyak 3.</p>
  </details>
  <details>
  <summary><h3>C. Aktivitas Raman, aktivitas inframerah, dan aturan eksklusi timbal balik</h3></summary>
  <p><strong>Catatan:</strong> Kriteria transformasi tensor kuadratik $(x^2, y^2, z^2, xy, xz, yz)$ untuk Raman dan vektor linear $(x,y,z)$ untuk IR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keaktifan Raman, IR, atau mode bisu (silent) serta menerapkan aturan eksklusi timbal balik pada kristal sentrosimetris (Loudon, 1964).</p>
  <h4>Poin bahasan</h4><p>Representasi basis kuadratik (tensor polarisabilitas simetris); paritas gerade ($g$) vs. ungerade ($u$); mode aktif ganda pada kristal non-sentrosimetris.</p>
  <h4>Definisi &amp; notasi</h4><p>$g$ (genap terhadap inversi $i$); $u$ (ganjil terhadap inversi $i$); $\Gamma_{\text{Raman}}$, $\Gamma_{\text{IR}}$ (himpunan mode aktif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tiap mode pada $\Gamma_{\text{opt}}$ dengan kolom fungsi basis tabel karakter: kolom $(x,y,z)$ $\Rightarrow$ aktif IR; kolom fungsi kuadratik $\Rightarrow$ aktif Raman; tidak keduanya $\Rightarrow$ mode bisu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si ($O_h$, sentrosimetris), mode $F_{2g}$ hanya aktif Raman (fungsi basis $xy,xz,yz$) dan tidak aktif IR. Pada GaAs ($T_d$, non-sentrosimetris), mode $T_2$ aktif Raman sekaligus aktif IR. Latihan: identifikasi mode bisu $B_1$ pada wurtzite ZnO ($C_{6v}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk hamburan Raman orde pertama non-resonan; mode terlarang dapat muncul karena cacat kristal, regangan, atau hamburan resonan Fröhlich.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simetri kisi ke pemilihan polarisasi eksperimen di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu mode sama sekali tidak dapat diukur secara optik hanya karena terlarang IR pada kristal sentrosimetris.</p>
  </details>
  <details>
  <summary><h3>D. Analisis situs (site-symmetry) Wyckoff dan metode korelasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan representasi mode optik tanpa menyusun matriks $3N\times 3N$ besar untuk kristal kompleks seperti perovskit dan garnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tabel situs Wyckoff untuk memperoleh dekomposisi mode kisi kristal beratom banyak (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Simetri situs atom; hubungan subgrup antara grup situs dan grup faktor kristal; peta korelasi; efisiensi analisis pada sel satuan besar.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{\text{site}}$ (grup simetri lokal atom); $G_{\text{factor}}$ (grup faktor isomorfik grup titik kristal); posisi Wyckoff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi grup situs tiap atom tak ekuivalen, petakan representasi vektor $(x,y,z)$ di grup situs tersebut, lalu induksikan ke grup faktor dengan tabel korelasi. Jumlahkan seluruh atom tak ekuivalen dan kurangi $\Gamma_{\text{ak}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal rutil $\text{TiO}_2$ ($D_{4h}$, 6 atom/sel), Ti berada di situs $D_{2h}$ dan O di $C_{2v}$, menghasilkan $\Gamma_{\text{opt}} = A_{1g} + A_{2g} + B_{1g} + B_{2g} + E_g + A_{2u} + 2B_{1u} + 3E_u$ (4 mode aktif Raman). Latihan: gunakan korelasi untuk $\text{CaF}_2$ ($O_h$, 3 atom).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemilihan transisi elektronik pita ke pita; fokus murni pada simetri vibrasi inti atom.</p>
  <h4>Keterkaitan</h4><p>Memperluas kapasitas pembaca dari kristal biner sederhana menuju material fungsional dan oksida kompleks di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan atom dengan unsur kimia sama selalu memiliki kontribusi simetri identik padahal bisa menempati situs Wyckoff berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Simetri non-simorfik dan perbedaan grup faktor terhadap grup titik</h3></summary>
  <p><strong>Catatan:</strong> Konsep bidang luncur (glide plane) dan sumbu ulir (screw axis) dalam pengklasifikasian mode optik kristal ruang nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pemetaan kelas operasi grup ruang ke grup faktor tetap sah pada $q=0$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Translasi fraksional $\mathbf{t}$; grup faktor $G/T$; kristal berlian ($Fd\bar{3}m$) dan heksagonal rapat ($P6_3/mmc$); degenerasi wajib pada batas zona Brillouin.</p>
  <h4>Definisi &amp; notasi</h4><p>$G$ (grup ruang); $T$ (subgrup translasi murni); $\{R|\mathbf{t}\}$ (notasi Seitz operasi simetri ruang).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di titik $\Gamma$ ($q=0$), faktor fase $e^{iq\cdot\mathbf{t}} = 1$ sehingga operasi luncur/ulir bertindak seperti operasi titik murni dalam grup faktor. Di batas zona Brillouin, gunakan grup ruang proyektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Si berstruktur intan ($Fd\bar{3}m$, non-simorfik) tetap memakai tabel karakter $O_h$ di $\Gamma$, tetapi operasi bidang luncur dan sumbu ulir menyebabkan penyatuan cabang fonon pada titik $X$. Latihan: jelaskan mengapa grafit ($P6_3/mmc$) memiliki mode geser antar-lapisan $E_{2g}$ berfrekuensi rendah.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan representasi proyektif pada batas zona BZ diberikan sebatas kebutuhan interpretasi neutron di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan simetri antara spektroskopi Raman ($\Gamma$) dan INS ($q$ sembarang).</p>
  <h4>Kesalahan umum</h4><p>Mengira grup titik saja selalu cukup untuk memprediksi seluruh degenerasi fonon pada batas zona Brillouin kristal non-simorfik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Aturan Seleksi Polarisasi Raman dan Notasi Porto</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori grup menjadi protokol eksperimen laboratorium dengan notasi Porto $k_i(e_i, e_s)k_s$ untuk memisahkan mode simetri berbeda melalui pengaturan polarisator dan analisator.</p>
  <details>
  <summary><h3>A. Notasi Porto $k_i(e_i, e_s)k_s$ dan geometri hamburan kristal</h3></summary>
  <p><strong>Catatan:</strong> Konvensi standar penulisan arah propagasi dan polarisasi cahaya relatif terhadap sumbu kristalografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dan menuliskan konfigurasi pengukuran Raman terpolarisasi secara tidak ambigu (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Geometri hamburan balik ($180^\circ$), sudut siku ($90^\circ$), dan transmisi ($0^\circ$); notasi $x,y,z$ dan $\bar{x},\bar{y},\bar{z}$; arah sumbu kristalografi $[100], [110], [111]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_i, k_s$ (arah rambat berkas datang dan terhambur); $e_i, e_s$ (vektor satuan polarisasi linear datang dan terhambur).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk geometri balik pada permukaan (001): sejajar ditulis $z(x,x)\bar{z}$, silang ditulis $z(x,y)\bar{z}$. Pastikan sumbu laboratorium berimpit dengan sumbu kristalografi atau terapkan matriks rotasi Euler.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran Raman balik pada wafer Si(001) dengan polarisasi paralel sejajar [100] ditulis $z(x,x)\bar{z}$; dengan rotasi sampel $45^\circ$ menjadi $z(x',x')\bar{z}$ di mana $x'=[110]/\sqrt{2}$. Latihan: tulis notasi Porto untuk hamburan $90^\circ$ pada kristal kubik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup geometri Raman eliptis/sirkular khusus untuk pemisahan kiralitas fonon (dibahas singkat pada subbab E).</p>
  <h4>Keterkaitan</h4><p>Digunakan pada analisis tensor Raman (subbab B–C) dan penyetelan optik laboratorium (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan indeks $(e_i, e_s)$ atau tidak mencantumkan orientasi permukaan wafer ketika melaporkan ketergantungan polarisasi.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk matriks tensor Raman Loudon untuk simetri utama</h3></summary>
  <p><strong>Catatan:</strong> Struktur komponen non-nol tensor Raman untuk kristal kubik ($O_h, T_d$), tetragonal ($D_{4h}$), dan heksagonal ($C_{6v}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi elemen matriks $|e_s^T R e_i|^2$ untuk memprediksi apakah suatu mode muncul atau padam pada konfigurasi polarisasi tertentu (Loudon, 1964).</p>
  <h4>Poin bahasan</h4><p>Tensor diagonal $A_{1g}/A_1$; tensor diagonal asimetris $B_{1g}$; tensor off-diagonal $F_{2g}/T_2/E_g$; tabel tensor Loudon baku.</p>
  <h4>Definisi &amp; notasi</h4><p>$a, b, c, d, e$ (elemen bebas tensor Raman kompleks yang nilainya ditentukan struktur pita elektronik kristal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil kali skalar-tensor $I \propto |\sum_{\alpha,\beta} e_{s,\alpha} R_{\alpha\beta} e_{i,\beta}|^2$. Mode muncul jika dan hanya jika hasilnya tidak nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mode $F_{2g}$ Si ($O_h$), matriks $R(z) = \begin{pmatrix}0&d&0\\d&0&0\\0&0&0\end{pmatrix}$. Pada $z(x,x)\bar{z}$, $I=0$ (terlarang); pada $z(x,y)\bar{z}$, $I\propto |d|^2$ (diizinkan). Latihan: buktikan bahwa pada $z(x',x')\bar{z}$ ($x'=[110]/\sqrt{2}$), mode $F_{2g}$ Si menjadi diizinkan!</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek kebocoran polarisasi akibat bukaan numerik tinggi ($\text{NA}&gt;0{,}5$) pada objektif mikro-Raman.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung untuk eksperimen Raman terpolarisasi sudut (subbab C) dan penentuan orientasi kristal.</p>
  <h4>Kesalahan umum</h4><p>Menguji keberadaan mode $F_{2g}$ pada Si(001) hanya dengan polarisasi sejajar [100] lalu menyimpulkan sampel bukan silikon.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan polarisasi sudut (angle-resolved polarized Raman)</h3></summary>
  <p><strong>Catatan:</strong> Rotasi sudut $\theta$ vektor polarisasi terhadap sumbu kristal untuk mengekstrak anisotropi dan fase kompleks elemen tensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kurva intensitas periodik $I(\theta)$ guna mengidentifikasi simetri mode dan orientasi kristal tak dikenal (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Konfigurasi sejajar ($e_i \parallel e_s$) dan silang ($e_i \perp e_s$); periodisitas lipat-2 ($\cos^2\theta$) dan lipat-4 ($\cos^2 2\theta$); ekstraksi rasio $|a/b|$ dan beda fase $\phi_{ab}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta$ (sudut polarisasi terhadap sumbu $a$ kristal); $R_{xx}=|a|e^{i\phi_a}, R_{yy}=|b|e^{i\phi_b}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rotasikan vektor $e_i=(\cos\theta,\sin\theta,0)$ terhadap tensor $R$. Untuk konfigurasi sejajar: $I_{\parallel}(\theta) = |a\cos^2\theta + b\sin^2\theta|^2$ pada mode $A_g$ ortorombik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si(001), mode $F_{2g}$ memberi $I_\parallel(\theta) \propto |d|^2 \sin^2(2\theta)$ dengan empat lobus maksimum pada $45^\circ, 135^\circ, 225^\circ, 315^\circ$. Latihan: turunkan $I_\perp(\theta)$ untuk mode $F_{2g}$ pada permukaan Si(001).</p>
  <h4>Batas Cakupan</h4><p>Pada material berlapis menyerap (mis. fosforen hitam), beda fase kompleks antara $a$ dan $b$ harus disertakan untuk mencocokkan bentuk kurva eksperimen.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dalam penentuan orientasi kristal 2D dan film tipis epitaksial di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap elemen tensor $a,b,d$ selalu bernilai riil pada kristal semikonduktor menyerap saat energi laser di atas celah pita.</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran polarisasi akibat bukaan numerik tinggi dan orientasi miring</h3></summary>
  <p><strong>Catatan:</strong> Sumber artefak polarisasi yang timbul dari komponen medan longitudinal $E_z$ di fokus ketat lensa mikroskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi dan meminimalkan kebocoran polarisasi dalam pengukuran mikro-Raman agar aturan seleksi tetap andal (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Bukaan numerik objektif ($\text{NA}$); sudut kerucut sinar $\alpha_{\text{maks}}$; efek refraksi permukaan kristal ($n$); koreksi diafragma iris.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{NA} = n_{\text{ud}}\sin\alpha_{\text{maks}}$; rasio kepunahan polarisator ($&gt;1000:1$); galat orientasi sampel $\Delta\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kebocoran menggunakan wafer Si(001) pada $z(x,x)\bar{z}$ vs. $z(x,y)\bar{z}$; turunkan $\text{NA}$ atau gunakan objektif perbesaran rendah ($10\times$–$20\times$, $\text{NA}\le 0{,}4$) saat melakukan aturan seleksi ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan lensa $100\times$ ($\text{NA}=0{,}90$), komponen sinar miring pada udara mencapai $64{,}2^\circ$ sehingga memicu sedikit kebocoran mode terlarang. Latihan: hitung sudut maksimum refraksi di dalam Si ($n=4{,}22$) untuk $\text{NA}=0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan analisis teori grup; fokusnya pada kendala optik eksperimental.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori seleksi (Bab 4) dengan desain instrumen mikro-Raman (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan adanya pelanggaran simetri intrinsik atau cacat kisi hanya karena muncul puncak lemah terlarang di bawah objektif $\text{NA}=0{,}95$.</p>
  </details>
  <details>
  <summary><h3>E. Polarisasi sirkular dan identifikasi mode kiral/degenerat</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan basis polarisasi sirkular kanan ($\sigma^+$) dan kiri ($\sigma^-$) untuk membedakan momentum sudut semu fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan seleksi helisitas dalam memisahkan fonon optik degenerat atau mode kiral pada kristal heksagonal/trigonal (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Vektor basis $\sigma^\pm = (\hat{x} \pm i\hat{y})/\sqrt{2}$; pelestarian momentum sudut semu ($m_{\text{ph}}$); pelat seperempat gelombang ($\lambda/4$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma^+, \sigma^-$ (polarisasi sirkular); $I(\sigma^+, \sigma^-)$ (konfigurasi helisitas terbalik); $\Delta m$ (perubahan momentum sudut foton).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi tensor Raman ke basis sirkular $U^\dagger R U$ dengan $U = \frac{1}{\sqrt{2}}\begin{pmatrix}1&1\\i&-i\end{pmatrix}$, lalu evaluasi elemen diagonal dan off-diagonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal trigonal $\text{Te}$ atau monolayer $\text{MoS}_2$, mode $A_{1g}$ mempertahankan helisitas ($\sigma^+ \to \sigma^+$) sedangkan mode $E$ membalikkan helisitas ($\sigma^+ \to \sigma^-$). Latihan: verifikasi elemen matriks sirkular untuk tensor $A_{1g}$ diagonal.</p>
  <h4>Batas Cakupan</h4><p>Analisis kiralitas fonon kuantum non-ekuilibrium (Efek Barnett/Zeeman fonon) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan seleksi polarisasi sebelum masuk ke instrumen Raman di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retensi fase cermin dikroik dan pembagi berkas yang dapat mengubah polarisasi sirkular menjadi eliptis.</p>
  </details>
  <details>
  <summary><h3>F. Studi polarisasi pada kristal biaxial dan penentuan orientasi sumbu</h3></summary>
  <p><strong>Catatan:</strong> Penerapan aturan seleksi tensor Raman pada kristal ortorombik atau monoklinik yang memiliki indeks bias dan polarisabilitas anisotropik di ketiga sumbu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orientasi sumbu kristalografi $a, b, c$ pada kristal biaxial dengan menggabungkan pemetaan sudut polarisasi dan tabel tensor Loudon (Loudon, 1964; Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Mode $A_g$ ortorombik ($R_{xx}=a, R_{yy}=b, R_{zz}=c$); perbedaan fase kompleks akibat penyerapan optik; pemisahan mode $B_{1g}, B_{2g}, B_{3g}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\parallel}^{A_g}(\theta) = |a\cos^2\theta + b\sin^2\theta|^2$ pada permukaan bidang $ab$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam kurva $I_\parallel(\theta)$ dan $I_\perp(\theta)$ sepanjang rotasi penuh $360^\circ$, lalu cocokkan rasio $|a/b|$ dan beda fase $\phi_{ab}$ untuk menetapkan posisi sumbu $a$ dan $b$ terhadap sumbu laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fosforen hitam ortorombik ($D_{2h}$), perbedaan arah zigzag vs. armchair terdeteksi langsung dari rasio puncak mode $A_g^2$ dan $B_{2g}$ sebagai fungsi sudut polarisasi laser. Latihan: tentukan sudut maksimum $I_\parallel(\theta)$ apabila $a=2$ dan $b=1$ (keduanya riil).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan efek birefringence kuat pada ketebalan sampel besar yang memutar polarisasi secara periodik sepanjang kedalaman penetrasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas subbab 4.C dari kristal kubik/uniaksial menuju kristal ber-simetri rendah yang dibahas pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek birefringence atau penyerapan dikroik pada kristal biaxial tebal ketika membandingkan intensitas puncak antar-sumbu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Instrumentasi Spektroskopi Raman Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen utama sistem spektroskopi Raman modern dari sumber laser, filter penolak garis Rayleigh, spektrograf kisi, hingga detektor CCD dan prosedur kalibrasi frekuensi/intensitas.</p>
  <details>
  <summary><h3>A. Sumber laser eksitasi dan kriteria pemilihan panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Trade-off antara intensitas $\omega^4$, kedalaman penetrasi optik $\delta$, fluoresensi latar, dan risiko pemanasan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih panjang gelombang dan daya laser optimal untuk karakterisasi kristal semikonduktor, karbon, maupun oksida (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Laser DPSS $532\,\text{nm}$, He-Ne $632{,}8\,\text{nm}$, $\text{Ar}^+$ $488/514{,}5\,\text{nm}$, dioda $785\,\text{nm}$, Nd:YAG $1064\,\text{nm}$; lebar garis spektral laser ($&lt;0{,}1\,\text{cm}^{-1}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_L$ (panjang gelombang laser); $P_0$ (daya di sampel, $\text{mW}$); $\alpha(\lambda)$ (koefisien absorpsi, $\text{cm}^{-1}$); $\delta = 1/(2\alpha)$ (kedalaman sampling Raman balik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedalaman sampling Raman $\delta = 1/(2\alpha)$ karena cahaya masuk dan terhambur sama-sama terabsorpsi. Bandingkan energi foton $hc/\lambda_L$ terhadap celah pita $E_g$ untuk menilai risiko fluoresensi dan pemanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si ($\lambda_L=532\,\text{nm}$, $\alpha\approx 1{,}0\times 10^4\,\text{cm}^{-1}$), $\delta \approx 0{,}5\,\mu\text{m}$; pada $785\,\text{nm}$, $\delta$ naik menjadi beberapa mikrometer sehingga cocok menembus lapisan atas tipis. Latihan: hitung kerapatan daya ($\text{kW/cm}^2$) jika daya $1\,\text{mW}$ difokuskan pada bercak berdiameter $1\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas laser pulsa ultrafast untuk spektroskopi Raman koheren terpicu waktu (CARS/SRS).</p>
  <h4>Keterkaitan</h4><p>Menentukan energi eksitasi yang memengaruhi kondisi resonansi (Bab 7) dan batas pemanasan lokal (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan daya laser terlalu tinggi pada sampel konduktivitas termal rendah sehingga menggeser puncak Stokes akibat pemanasan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Filter penolak Rayleigh: Notch, Edge, dan Bragg Volume Grating</h3></summary>
  <p><strong>Catatan:</strong> Teknik menekan sinyal elastis Rayleigh yang $10^6$–$10^{10}$ kali lebih kuat daripada sinyal Raman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi filter optik untuk mencapai rentang bilangan gelombang rendah ($&lt;50\,\text{cm}^{-1}$) maupun tinggi (Cardona &amp; Güntherodt, 1982) serta (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Optical density ($\text{OD}&gt;6$); cut-off wavenumber; filter notch (mengizinkan Stokes dan anti-Stokes) vs. edge (Stokes saja); filter BragGrate ultra-rendah ($5$–$10\,\text{cm}^{-1}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{OD} = -\log_{10}(T)$; $\tilde{\nu}_{\text{cut}}$ (batas potong $\text{cm}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung atenuasi sinyal Rayleigh $T = 10^{-\text{OD}}$. Untuk pengukuran mode geser antar-lapisan ($15$–$35\,\text{cm}^{-1}$) atau termometri anti-Stokes, wajibkan pasangan filter notch/Bragg volume grating.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua filter Bragg volume grating seri dengan $\text{OD}=4$ masing-masing memberikan $\text{OD}=8$ ($T=10^{-8}$) dengan ambang potong $\pm 8\,\text{cm}^{-1}$, memungkinkan pengamatan Stokes dan anti-Stokes sekaligus. Latihan: hitung berapa besar sinyal Rayleigh yang lolos pada $\text{OD}=6$.</p>
  <h4>Batas Cakupan</h4><p>Filter interferensi tipis dapat memantulkan ripple spektral lemah yang perlu dikalibrasi dengan lampu putih. Sumber: Cardona &amp; Güntherodt (1982).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk pengamatan mode optik frekuensi rendah pada material berlapis (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur pergeseran anti-Stokes menggunakan filter long-pass edge sehingga seluruh sinyal negatif terblokir total.</p>
  </details>
  <details>
  <summary><h3>C. Spektrograf kisi difraksi, celah masuk, dan resolusi spektral</h3></summary>
  <p><strong>Catatan:</strong> Peran panjang fokus $f$, kerapatan gores kisi ($\text{gr/mm}$), dan lebar celah konfokal terhadap dispersi serta resolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dispersi linier dan batas resolusi spektral instrumen untuk memisahkan dua mode fonon berdekatan (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Persamaan kisi $d(\sin\alpha + \sin\beta) = m\lambda$; kerapatan gores $600, 1800, 2400\,\text{gr/mm}$; spektrometer triple-stage untuk mode ultra-rendah; fungsi celah instrumental.</p>
  <h4>Definisi &amp; notasi</h4><p>$f$ (panjang fokus, $\text{mm}$); $N_g$ (kerapatan gores kisi, $\text{mm}^{-1}$); $w$ (lebar celah masuk, $\mu\text{m}$); $p_{\text{pix}}$ (ukuran piksel CCD, $\mu\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dispersi sudut $d\beta/d\lambda = m/(d\cos\beta)$. Resolusi piksel $\Delta\lambda \approx p_{\text{pix}} d\cos\beta/(m f)$, lalu konversikan ke bilangan gelombang via $\Delta\tilde{\nu} = \Delta\lambda/\lambda^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Kisi $1800\,\text{gr/mm}$ pada $f=800\,\text{mm}$ dan $\lambda=532\,\text{nm}$ menghasilkan resolusi $\sim 0{,}3$–$0{,}6\,\text{cm}^{-1}$, cukup memisahkan pelebaran intrinsik Si ($3{,}5\,\text{cm}^{-1}$). Latihan: bandingkan trade-off rentang spektral vs. resolusi saat beralih dari $600$ ke $2400\,\text{gr/mm}$.</p>
  <h4>Batas Cakupan</h4><p>Aberasi astigmatisme dan koma cermin Czerny-Turner hanya dibahas secara kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menentukan keakuratan pengukuran FWHM dan ekstraksi waktu hidup fonon (Bab 2.D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kisi $600\,\text{gr/mm}$ untuk mengukur pergeseran regangan kecil $&lt;0{,}2\,\text{cm}^{-1}$ tanpa memperhitungkan keterbatasan piksel.</p>
  </details>
  <details>
  <summary><h3>D. Detektor CCD, derau gelap, dan rasio sinyal terhadap derau (SNR)</h3></summary>
  <p><strong>Catatan:</strong> Karakteristik detektor silikon berpendingin, efisiensi kuantum, derau bacaan, dan sinar kosmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang waktu akuisisi dan jumlah akumulasi untuk mencapai SNR memadai tanpa saturasi detektor (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>CCD back-illuminated vs. front-illuminated; pendinginan termoelektrik ($-70^\circ\text{C}$); shot noise $\sqrt{N}$; read noise; penghapusan lonjakan sinar kosmik (cosmic ray spikes).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{QE}(\lambda)$ (efisiensi kuantum); $t_{\text{int}}$ (waktu integrasi, $\text{s}$); $N_{\text{acc}}$ (jumlah akumulasi); $\text{SNR} = S / \sqrt{S + B + D t_{\text{int}} + R^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $t_{\text{int}}$ agar puncak terkuat di bawah $70\%$ kapasitas sumur penuh CCD, lalu tingkatkan $N_{\text{acc}}$ karena $\text{SNR} \propto \sqrt{N_{\text{acc}}}$. Gunakan filter median antar-frame untuk membuang sinar kosmik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laju sinyal $S=100\,\text{cacah/s}$ dan latar $B=900\,\text{cacah/s}$ (derau gelap/baca diabaikan), dalam $t=10\,\text{s}$ diperoleh $\text{SNR} = 1000/\sqrt{10000} = 10$. Latihan: berapa kali lipat waktu akuisisi dibutuhkan untuk menaikkan SNR menjadi $30$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup detektor InGaAs untuk spektroskopi FT-Raman inframerah dekat ($1064\,\text{nm}$) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh pada kualitas pencocokan bentuk garis dan penentuan posisi puncak sub-piksel di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu kali paparan $100\,\text{s}$ selalu lebih baik daripada $10\times 10\,\text{s}$, padahal satu sinar kosmik dapat merusak seluruh spektrum.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi frekuensi, koreksi intensitas spektral, dan mikro-Raman konfokal</h3></summary>
  <p><strong>Catatan:</strong> Prosedur baku menggunakan lampu kalibrasi Ne/Ar, standar Si($520{,}5\,\text{cm}^{-1}$), dan pinhole konfokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjamin akurasi dan reprodusibilitas bilangan gelombang serta intensitas antar-sesi pengukuran (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Garis emisi lampu Ne/Ar sebagai acuan absolut; verifikasi puncak Si kristal tunggal $520{,}5\,\text{cm}^{-1}$; koreksi fungsi respons sistem dengan lampu halogen NIST; resolusi lateral dan aksial konfokal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta x \approx 0{,}61\lambda/\text{NA}$ (batas difraksi lateral); $T_{\text{corr}}(\tilde{\nu})$ (fungsi koreksi intensitas spektral).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam spektrum lampu Ne sebelum akuisisi, sesuaikan offset kisi, konfirmasi puncak Si di $520{,}5 \pm 0{,}2\,\text{cm}^{-1}$ dengan daya rendah ($&lt;1\,\text{mW}$), lalu bagi spektrum sampel dengan kurva respons sistem untuk analisis rasio Stokes/anti-Stokes.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\lambda=532\,\text{nm}$ dan objektif $\text{NA}=0{,}90$, resolusi lateral teoretis $\Delta x \approx 0{,}61(532)/0{,}90 = 361\,\text{nm}$. Latihan: hitung galat termometri jika efisiensi detektor pada anti-Stokes $15\%$ lebih tinggi dari Stokes tetapi tidak dikoreksi.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi Raman berstandar forensik/farmasi berada di luar cakupan fisika zat padat buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi eksperimen sebelum masuk ke analisis dan pemodelan spektrum pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi spektrometer hanya pada satu titik (Si $520{,}5\,\text{cm}^{-1}$) tanpa memeriksa linearitas dispersi menggunakan lampu Ne di seluruh jendela spektral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Analisis Spektrum, Pencocokan Kurva, dan Ekstraksi Parameter Fisika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas alur pengolahan data pasca-akuisisi: pengurangan latar, pencocokan fungsi Voigt/Fano, serta ekstraksi posisi puncak, FWHM, asimetri, dan ketidakpastian parameter.</p>
  <details>
  <summary><h3>A. Pengurangan latar fluoresensi dan artefak optik</h3></summary>
  <p><strong>Catatan:</strong> Metode polinomial terkendali, asymmetric least squares (ALS), dan pergeseran frekuensi eksitasi (SERDS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan sinyal fonon sejati dari latar kontinu tanpa mendistorsi bentuk maupun posisi puncak Raman (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Asal latar fluoresensi pengotor/cacat; pemotongan baseline linier lokal vs. polinomial derajat rendah; risiko over-subtraction yang menciptakan lembah negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{obs}}(\tilde{\nu}) = I_{\text{fonon}}(\tilde{\nu}) + B(\tilde{\nu}) + \eta(\tilde{\nu})$ (dekomposisi sinyal, latar, dan derau).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemilihan jendela fitting cukup lebar (minimal $5\times\text{FWHM}$ di kiri dan kanan puncak), lalu cocokkan baseline secara simultan bersama fungsi puncak agar parameter tidak bias.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak Si $520{,}5\,\text{cm}^{-1}$ dengan $\text{FWHM}=3{,}5\,\text{cm}^{-1}$, jendela analisis ideal mencakup $500$–$540\,\text{cm}^{-1}$. Latihan: evaluasi bias luas puncak jika baseline dipotong pada $\pm 5\,\text{cm}^{-1}$ saja.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrosesan deep learning untuk penghapusan latar spektral otomatis.</p>
  <h4>Keterkaitan</h4><p>Langkah wajib sebelum pencocokan fungsi puncak Lorentzian/Voigt (subbab B) dan Fano (subbab C).</p>
  <h4>Kesalahan umum</h4><p>Menarik baseline polinomial orde tinggi yang melengkung masuk ke sayap Lorentzian sehingga memangkas luas terintegrasi puncak hingga puluhan persen.</p>
  </details>
  <details>
  <summary><h3>B. Pencocokan puncak Lorentzian, Gaussian, dan Voigt</h3></summary>
  <p><strong>Catatan:</strong> Memilih profil fungsi berdasarkan dominasi mekanisme pelebaran homogen (waktu hidup) versus tak homogen (regangan/instrumen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak pusat puncak $\tilde{\nu}_0$, lebar intrinsik $\Gamma_L$, dan ketidakpastian parameter melalui regresi kuadrat terkecil non-linier (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Profil Lorentzian (redaman anharmonik); profil Gaussian (resolusi instrumen, distribusi ukuran/regangan); profil Voigt/pseudo-Voigt sebagai konvolusi keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>$L(\tilde{\nu}) = \frac{A}{\pi} \frac{\Gamma/2}{(\tilde{\nu}-\tilde{\nu}_0)^2 + (\Gamma/2)^2}$; $\Gamma_L, \Gamma_G$ (lebar komponen Lorentzian dan Gaussian).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan profil Voigt dengan mengunci $\Gamma_G$ sama dengan lebar instrumen terukur dari lampu kalibrasi Ne/Ar, sehingga parameter bebas $\Gamma_L$ mencerminkan pelebaran fisik intrinsik sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak terukur memiliki lebar Voigt total $3{,}8\,\text{cm}^{-1}$ dan resolusi instrumen $\Gamma_G=1{,}2\,\text{cm}^{-1}$, aproksimasi Olivero-Longbothum menghasilkan $\Gamma_L \approx 3{,}41\,\text{cm}^{-1}$ (bukan $2{,}6\,\text{cm}^{-1}$). Latihan: bandingkan hasil pengurangan linier vs. kuadratur untuk kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Pada kristal berbutir nano dengan kurungan fonon kuat, profil simetris tidak memadai (lihat model Richter-Campbell-Fauchet di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan parameter $\tilde{\nu}_0$ dan $\Gamma_L$ untuk ekstraksi waktu hidup (Bab 2) serta pemetaan tegangan-suhu (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan lebar instrumen secara linier dari FWHM total padahal konvolusi Gaussian-Lorentzian tidak bersifat aditif murni.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk garis asimetris Breit-Wigner-Fano (BWF)</h3></summary>
  <p><strong>Catatan:</strong> Interferensi kuantum antara fonon diskret dan kontinum eksitasi elektronik (mis. pada Si terdoping berat atau grafena logam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan profil Fano untuk mengidentifikasi kopling elektron-fonon kuat melalui parameter asimetri $1/q_F$ (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Profil Fano; pergeseran maksimum puncak relatif terhadap $\tilde{\nu}_0$; tanda asimetri $q_F$ positif vs. negatif; transisi menuju Lorentzian saat $|q_F| \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>$I(\tilde{\nu}) = I_0 \frac{(1 + \epsilon/q_F)^2}{1 + \epsilon^2}$ dengan $\epsilon = (\tilde{\nu}-\tilde{\nu}_0)/(\Gamma/2)$; $1/q_F$ (parameter kopling Fano).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan spektrum asimetris dengan fungsi BWF, catat $\tilde{\nu}_0$, $\Gamma$, dan $q_F$. Pastikan nilai puncak nyata terjadi pada $\tilde{\nu}_{\text{maks}} = \tilde{\nu}_0 + \Gamma/(2q_F)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si tipe-$p$ terdoping berat ($10^{20}\,\text{cm}^{-3}$), interferensi fonon optik $F_{2g}$ dengan kontinum lubang valensi menghasilkan asimetri sisi energi rendah ($q_F &lt; 0$). Latihan: hitung pergeseran $\tilde{\nu}_{\text{maks}} - \tilde{\nu}_0$ bila $\Gamma=12\,\text{cm}^{-1}$ dan $q_F=-4$.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dari asimetri kurungan kuantum nanokristal yang disebabkan oleh dispersi cabang fonon di sekitar $\Gamma$.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan interaksi elektron-fonon pada spektroskopi Raman resonan (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan dua puncak Lorentzian pada satu pita asimetris Fano lalu melaporkan keberadaan fase kristal kedua yang fiktif.</p>
  </details>
  <details>
  <summary><h3>D. Analisis residu dan estimasi ketidakpastian parameter fitting</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan plot residu, $\chi^2_{\text{red}}$, dan matriks kovariansi untuk menilai kecukupan model fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaporkan posisi dan lebar puncak beserta interval ketidakpastian statistik dan sistematis yang sahih (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Residu acak vs. residu berstruktur (tanda puncak tersembunyi); matriks kovariansi Jacobian; galat kalibrasi absolut vs. presisi relatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$\chi^2_{\text{red}} = \frac{1}{N-p}\sum_i \frac{(y_i - f_i)^2}{\sigma_i^2}$; $p$ (jumlah parameter bebas); $\sigma_{\tilde{\nu}_0}$ (galat standar posisi puncak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa plot residu $y_i - f_i$ setelah pencocokan. Tambah komponen puncak hanya jika ada struktur sistematis $&gt;3\sigma$ pada residu yang dapat dipertanggungjawabkan secara fisika/teori grup.</p>
  <h4>Contoh &amp; latihan</h4><p>Presisi penentuan pusat puncak Lorentzian dengan SNR tinggi dapat mencapai $\pm 0{,}05\,\text{cm}^{-1}$ secara relatif, meskipun akurasi absolut dibatasi kalibrasi lampu Ne ($\pm 0{,}2\,\text{cm}^{-1}$). Latihan: diagnosis arti pola residu berbentuk huruf 'S' di sekitar pusat puncak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pertimbangan fisika atau teori grup; $\chi^2$ kecil dapat dicapai lewat overfitting.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pelaporan hasil kuantitatif di seluruh aplikasi Raman (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan presisi statistik fitting ($0{,}01\,\text{cm}^{-1}$) dengan akurasi absolut instrumen tanpa menyertakan ketidakpastian kalibrasi.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja terpadu reproduksibel dari data mentah hingga laporan</h3></summary>
  <p><strong>Catatan:</strong> Dokumentasi metadata instrumen, penyaringan sinar kosmik, dan validasi lintas polarisasi/lokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pipeline analisis Raman kristal yang dapat diaudit dan direproduksi oleh peneliti lain (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Metadata wajib ($\lambda_L$, daya, $\text{NA}$, konfigurasi Porto, suhu, kisi); skrip pengolahan otomatis; perbandingan statistik antar-titik pada peta mikro-Raman.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu, s$ (rata-rata dan simpangan baku posisi puncak spasial); peta warna (hyperspectral mapping).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan data mentah tak termodifikasi, dokumentasikan parameter filter/baseline/model, uji sensitivitas terhadap perubahan jendela fitting, lalu sajikan peta spasial beserta histogram sebaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pemetaan wafer Si bertegangan, $1000$ titik spektra dicocokkan otomatis dengan fungsi Voigt untuk menghasilkan peta deviasi $\Delta\tilde{\nu}$ berketelitian $\sim 0{,}1\,\text{cm}^{-1}$. Latihan: susun daftar metadata minimal untuk sebuah dataset Raman kristal tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data spektroskopi skala industri.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Raman orde pertama sebelum beralih ke Raman resonan dan orde dua di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan hanya hasil gambar spektrum yang telah dihaluskan (smoothed) tanpa menyimpan data mentah untuk audit ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Raman Resonan dan Hamburan Raman Orde Kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini melampaui hamburan orde pertama non-resonan dengan membahas penguatan sinyal saat $\hbar\omega_L$ mendekati transisi elektronik nyata serta mekanisme hamburan dua fonon yang membuka informasi titik simetri tinggi di luar $\Gamma$.</p>
  <details>
  <summary><h3>A. Mekanisme resonansi masuk dan keluar (incoming & outgoing resonance)</h3></summary>
  <p><strong>Catatan:</strong> Penguatan penampang hamburan berorde besar ketika foton datang atau terhambur cocok dengan energi celah pita atau eksiton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan profil eksitasi Raman resonan (REP) dan perbedaan posisi puncak resonansi Stokes masuk vs. keluar (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Resonansi masuk ($\hbar\omega_L = E_g$); resonansi keluar ($\hbar\omega_L = E_g + \hbar\omega_{\text{ph}}$); resonansi ganda pada titik kritis Van Hove ($E_0, E_1, E_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_g$ (celah pita elektronik); $\gamma_e$ (parameter peredaman keadaan elektronik, $\text{meV}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan energi kompleks $E_a - i\gamma_e$ ke penyebut rumus Loudon (Bab 2.B). Puncak intensitas resonansi terjadi saat bagian riil penyebut bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GaAs, saat laser mendekati celah $E_0 \approx 1{,}42\,\text{eV}$ ($300\,\text{K}$), intensitas mode LO meningkat berorde besar dan resonansi keluar muncul $36{,}2\,\text{meV}$ di atas $E_0$. Latihan: hitung selisih energi resonansi masuk dan keluar untuk fonon optik $292\,\text{cm}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Model sederhana satu pita gagal mereproduksi profil eksitasi ketika banyak titik kritis pita berdekatan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Loudon dari Bab 2.B pada kondisi energi foton mendekati resonansi.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio intensitas $I_{\text{AS}}/I_S$ biasa di daerah resonansi tanpa mempertimbangkan beda faktor resonansi antara cabang Stokes dan anti-Stokes.</p>
  </details>
  <details>
  <summary><h3>B. Interaksi Fröhlich terlarang di bawah kondisi resonansi</h3></summary>
  <p><strong>Catatan:</strong> Mengapa mode LO muncul kuat pada geometri terlarang aturan seleksi tensor Loudon ketika mendekati resonansi eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kontribusi interaksi potensial deformasi (diizinkan) dan interaksi Fröhlich intraband (dipicu $q$ kecil dan cacat) (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Ketergantungan vektor gelombang $q$ pada elemen matriks Fröhlich; pembatalan suku elektron-lubang pada $q=0$; aktivasi resonan dan pengaruh cacat/pengotor.</p>
  <h4>Definisi &amp; notasi</h4><p>$H_{\text{F}} \propto \frac{1}{q}\left(e^{iq\cdot r_e} - e^{iq\cdot r_h}\right)$; indeks polarisasi sejajar $(e_i \parallel e_s)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan intensitas mode LO pada polarisasi sejajar $z(x,x)\bar{z}$ vs. silang $z(x,y)\bar{z}$ di dekat celah pita; penguatan tajam di polarisasi sejajar menandakan interaksi Fröhlich resonan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada semikonduktor polar CdS dan ZnO, hamburan LO orde pertama dan multifonon LO ($2\text{LO}, 3\text{LO}$) mendominasi spektrum saat $\hbar\omega_L \approx E_g$. Latihan: jelaskan mengapa interaksi Fröhlich memiliki pola polarisasi diagonal ($xx, yy$) bukan off-diagonal ($xy$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan kuantitatif polariton eksiton-fonon dalam rongga mikro optik tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemisahan LO-TO polar (Bab 2.E) dan karakterisasi semikonduktor III-V.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kebocoran optik untuk setiap munculnya mode LO terlarang pada Raman resonan tanpa memeriksa tanda polarisasi paralelnya.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan Raman orde kedua: overtone dan kombinasi dua fonon</h3></summary>
  <p><strong>Catatan:</strong> Konservasi momentum $q_1 + q_2 \approx 0$ yang mengizinkan akses ke seluruh zona Brillouin bagi pasangan fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menginterpretasikan fitur spektrum Raman orde kedua berdasarkan kerapatan keadaan dua fonon (DOS dua fonon) (Ashcroft &amp; Mermin, 1976; Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Overtone ($2\omega_s(q)$, $q_2=-q_1$); nada kombinasi ($\omega_1(q) + \omega_2(-q)$); nada selisih ($\omega_1(q) - \omega_2(q)$); puncak Van Hove titik $X, L, K$.</p>
  <h4>Definisi &amp; notasi</h4><p>$q_1 + q_2 \approx 0$; $\rho_2(\omega)$ (kerapatan keadaan dua fonon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi fitur lebar dan tajam pada rentang $2\omega_{\text{TA}}$ hingga $2\omega_{\text{LO}}$, lalu cocokkan dengan nilai dua kali energi cabang fonon di titik simetri tinggi hasil INS atau DFPT.</p>
  <h4>Contoh &amp; latihan</h4><p>Spektrum orde kedua Si menampilkan puncak $2\text{TA}(X)$ sekitar $303\,\text{cm}^{-1}$ dan bahu $2\text{TO}(\Gamma/L)$ sekitar $940$–$980\,\text{cm}^{-1}$, mencerminkan titik kritis kurva dispersi yang terpetakan langsung oleh INS. Latihan: bedakan ketergantungan suhu antara puncak kombinasi $\omega_1+\omega_2$ dan puncak selisih $\omega_1-\omega_2$.</p>
  <h4>Batas Cakupan</h4><p>Kontinum dua fonon sulit digunakan untuk mengekstrak kurva dispersi $\omega(q)$ unik tanpa model atau bantuan INS.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual yang membandingkan kekuatan akses zona Brillouin Raman terhadap INS (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menyebut puncak $303\,\text{cm}^{-1}$ pada Si sebagai mode fonon orde pertama atau pengotor permukaan tanpa mengecek peta $2\text{TA}$.</p>
  </details>
  <details>
  <summary><h3>D. Raman resonansi ganda pada material karbon dan kristal berlapis</h3></summary>
  <p><strong>Catatan:</strong> Peran hamburan elektron-fonon berintervalei pada munculnya pita D dan 2D (G') pada grafit dan grafena.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pergeseran dispersif posisi pita 2D terhadap energi laser eksitasi sebagai tanda khas resonansi ganda (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Pita G ($E_{2g}$ orde pertama); pita D (butuh cacat untuk konservasi momentum); pita 2D (dua fonon TO near-$K$ berlawanan momentum, bebas cacat).</p>
  <h4>Definisi &amp; notasi</h4><p>$q \approx 2k$ (vektor gelombang fonon near-$K$); kemiringan dispersif $d\tilde{\nu}_{2\text{D}}/dE_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran puncak D dan 2D pada minimal dua panjang gelombang laser berbeda; hitung laju pergeseran dalam $\text{cm}^{-1}/\text{eV}$ untuk mengonfirmasi mekanisme resonansi ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada grafena lapis tunggal, pita 2D bergeser sekitar $100\,\text{cm}^{-1}/\text{eV}$ ketika panjang gelombang laser diubah dari $514{,}5\,\text{nm}$ ($2{,}41\,\text{eV}$) ke $632{,}8\,\text{nm}$ ($1{,}96\,\text{eV}$). Latihan: taksir pergeseran posisi puncak 2D antara kedua laser tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas spektroskopi Raman untuk molekul hidrokarbon aromatik atau tabung karbon nano individual secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke aplikasi material 2D dan karakterisasi cacat kisi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pita 2D memerlukan cacat kisi sebagaimana pita D, padahal 2D adalah proses dua fonon yang secara otomatis memenuhi $q_1+q_2=0$.</p>
  </details>
  <details>
  <summary><h3>E. Komparasi efektivitas Raman resonan dan orde kedua terhadap INS</h3></summary>
  <p><strong>Catatan:</strong> Kapan penguatan resonan atau overtone sudah cukup dan kapan pemetaan dispersi penuh INS tak tergantikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batasan fisik ekstraksi dispersi dari Raman resonan dibandingkan hamburan neutron tak elastis (Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Akses titik simetri tinggi vs. dispersi penuh sepanjang arah $\Gamma\text{--}X\text{--}K\text{--}L$; informasi vektor polarisasi fonon; sensitivitas sampel tipis/2D.</p>
  <h4>Definisi &amp; notasi</h4><p>$S(Q,\omega)$ (fungsi hamburan dinamis neutron); dispersi $\omega_s(q)$ seluruh zona Brillouin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Raman resonan untuk film ultratipis/2D (di mana volume terlalu kecil bagi INS) dan gunakan INS untuk kristal tunggal bervolume cukup yang memerlukan cabang polarisasi lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Grafena monolayer tidak dapat diukur dengan INS konvensional, sehingga resonansi ganda menjadi andalan utama; sebaliknya, pemetaan anomali Kohn pada logam curah menuntut INS. Latihan: rangkum dua keunggulan masing-masing metode pada tabel perbandingan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan pada konteks dinamika kisi kristal.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi penuh menuju bagian kedua buku: Hamburan Neutron Tak Elastis (Bab 8–11).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim Raman orde kedua mampu menggantikan sepenuhnya data vektor eigen fonon yang disediakan INS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Dasar Teori Hamburan Neutron Tak Elastis (INS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka blok kedua buku dengan merumuskan interaksi neutron termal terhadap inti atom kristal melalui potensial semu Fermi, membedakan hamburan koheren dan inkoheren, serta menurunkan faktor struktur dinamis satu fonon.</p>
  <details>
  <summary><h3>A. Potensial semu Fermi dan panjang hamburan neutron nuklir</h3></summary>
  <p><strong>Catatan:</strong> Interaksi jarak pendek inti atom yang isotropik serta sifat panjang hamburan $b$ yang bervariasi tak monoton antar-isotop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa neutron sangat peka terhadap atom ringan seperti hidrogen dan litium dibandingkan sinar-X (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Potensial delta Fermi $V(r) = \frac{2\pi\hbar^2}{m_n} b \delta(r)$; ketergantungan spin dan isotop pada $b$; panjang hamburan negatif (mis. ${}^1\text{H}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$b$ (panjang hamburan nuklir, $\text{fm}$); $\sigma = 4\pi b^2$ (penampang hamburan total, $\text{barn}$ = $10^{-28}\,\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penampang hamburan koheren $\sigma_{\text{coh}} = 4\pi|\langle b\rangle|^2$ dan inkoheren $\sigma_{\text{inc}} = 4\pi(\langle |b|^2\rangle - |\langle b\rangle|^2)$ dari rata-rata isotop dan spin inti.</p>
  <h4>Contoh &amp; latihan</h4><p>Hidrogen (${}^1\text{H}$) memiliki $\sigma_{\text{inc}} \approx 80{,}3\,\text{barn}$ (sangat besar dan inkoheren), sedangkan deuterium (${}^2\text{H}$) memiliki $\sigma_{\text{coh}} \approx 5{,}59\,\text{barn}$ dan $\sigma_{\text{inc}} \approx 2{,}05\,\text{barn}$, alasan utama deuterasi sampel kristal molekuler pada eksperimen dispersi fonon. Latihan: hitung $\sigma_{\text{coh}}$ untuk Si ($b_{\text{coh}}=4{,}149\,\text{fm}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hamburan magnetik neutron akibat momen dipol magnetik elektron tak berpasangan.</p>
  <h4>Keterkaitan</h4><p>Fondasi bagi pemisahan spektrum dispersi koheren (Bab 9) dan kerapatan keadaan fonon inkoheren (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penampang hamburan neutron meningkat sebanding $Z^2$ seperti hamburan sinar-X.</p>
  </details>
  <details>
  <summary><h3>B. Penampang hamburan diferensial ganda dan fungsi hamburan $S(Q,\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Hubungan Van Hove antara penampang hamburan eksperimental dan fungsi korelasi ruang-waktu inti atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan kaitan langsung antara data cacah neutron terhadap fungsi hamburan dinamis $S(Q,\omega)$ (Squires, 2012; Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Faktor kinematik $k_f/k_i$; pemisahan suku koheren (interferensi pasangan atom berbeda) dan inkoheren (korelasi diri atom tunggal); transformasi Fourier korelasi Van Hove $G(r,t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q = k_i - k_f$ (vektor hamburan); $\hbar\omega = E_i - E_f$ (transfer energi); $S_{\text{coh}}(Q,\omega), S_{\text{inc}}(Q,\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis $\frac{d^2\sigma}{d\Omega\,dE_f} = \frac{k_f}{k_i} \left[ \frac{\sigma_{\text{coh}}}{4\pi} S_{\text{coh}}(Q,\omega) + \frac{\sigma_{\text{inc}}}{4\pi} S_{\text{inc}}(Q,\omega) \right]$. Gunakan kondisi kesetimbangan terperinci $S(-Q,-\omega) = e^{-\hbar\omega/k_B T} S(Q,\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $E_i=14{,}68\,\text{meV}$ dan $E_f=8{,}04\,\text{meV}$ ($k_i=2{,}662$, $k_f=1{,}970\,\text{\AA}^{-1}$), faktor kinematik $k_f/k_i = 0{,}740$ harus dibagi keluar saat mengekstrak $S(Q,\omega)$ murni. Latihan: hitung rasio intensitas pada $-\omega$ terhadap $+\omega$ untuk $\hbar\omega = 10\,\text{meV}$ di $300\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Hamburan ganda (multiple scattering) dalam sampel tebal diasumsikan dapat diabaikan atau dikoreksi terpisah (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan induk bagi semua pengukuran INS di Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan intensitas puncak penciptaan dan penyerapan fonon secara langsung tanpa memperhitungkan faktor $k_f/k_i$ dan faktor populasi Bose.</p>
  </details>
  <details>
  <summary><h3>C. Faktor struktur dinamis satu fonon dan aturan seleksi polarisasi $Q \cdot e$</h3></summary>
  <p><strong>Catatan:</strong> Ketergantungan intensitas cabang fonon koheren pada perkalian titik vektor hamburan $Q$ terhadap vektor eigen polarisasi atom $e_{j,s}(q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih zona Brillouin yang optimal untuk mengisolasi cabang fonon longitudinal (LA/LO) atau transversal (TA/TO) secara bersih (Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Faktor struktur dinamis $F_s(Q)$; suku interferensi fase $e^{iQ\cdot r_j}$; pembobotan massa $1/\sqrt{M_j}$; peran krusial faktor $|Q\cdot e_{j,s}(q)|^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$e_{j,s}(q)$ (vektor polarisasi atom basis ke-$j$ untuk cabang $s$); $M_j$ (massa atom ke-$j$); $W_j(Q)$ (faktor Debye-Waller).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $F_s(Q) = \sum_j \frac{\bar{b}_j}{\sqrt{M_j}} (Q \cdot e_{j,s}(q)) e^{iQ\cdot r_j - W_j(Q)}$. Untuk mengisolasi cabang longitudinal, arahkan $Q \parallel q$; untuk transversal, arahkan $Q \perp q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal kubik, untuk mengukur cabang LA sepanjang $[100]$, pilih $Q = (2+\xi, 0, 0)$ sehingga $Q\cdot e_{\text{TA}} = 0$. Untuk cabang TA terpolarisasi $[010]$, pilih $Q = (2, \xi, 0)$. Latihan: buktikan mengapa cabang TA tidak tampak pada pemindaian sepanjang $(2+\xi,0,0)$.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan murni LA/TA berlaku tepat di arah simetri tinggi; di arah umum terjadi hibridisasi polarisasi.</p>
  <h4>Keterkaitan</h4><p>Dasar strategi perencanaan pemindaian $Q$-konstan pada Triple-Axis Spectrometer (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengukur di zona Brillouin rendah (mis. $(0,0,0)$) di mana $|Q|^2$ terlalu kecil sehingga sinyal satu fonon tenggelam dalam derau.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Debye-Waller dan peredaman termal intensitas satu fonon</h3></summary>
  <p><strong>Catatan:</strong> Pengurangan amplitudo hamburan koheren akibat getaran termal rata-rata kuadrat $\langle u^2\rangle$ pada suhu dan $Q$ tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor pelemahan $\exp(-2W)$ untuk menentukan suhu dan vektor $Q$ optimum dalam eksperimen INS (Squires, 2012; Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Perpindahan rata-rata kuadrat $\langle u_Q^2\rangle$; ketergantungan eksponensial $-Q^2\langle u_Q^2\rangle$; persaingan antara faktor penguat $|Q|^2$ dan peredam $\exp(-Q^2\langle u_Q^2\rangle)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$2W(Q,T) = \langle (Q\cdot u)^2\rangle$; untuk kristal kubik isotropik, $2W = Q^2\langle u_Q^2\rangle = \frac{1}{3}Q^2\langle u^2\rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\exp(-2W)$ untuk pasangan $(Q,T)$ tertentu. Intensitas satu fonon mencapai maksimum kira-kira di sekitar $2W \approx 1$, lalu menurun cepat karena energi hamburan berpindah ke hamburan multifonon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $Q = 2{,}0\,\text{\AA}^{-1}$ dan $\langle u_Q^2\rangle = 0{,}0065\,\text{\AA}^2$, diperoleh $2W = 0{,}0260$ dan $\exp(-2W) = 0{,}9743$ (pelemahan hanya $2{,}6\%$). Latihan: hitung nilai $\exp(-2W)$ jika $Q$ dinaikkan ke $8{,}0\,\text{\AA}^{-1}$ pada suhu yang sama.</p>
  <h4>Batas Cakupan</h4><p>Formula Gaussian $e^{-2W}$ eksak dalam pendekatan harmonik; anharmonisitas kuat pada titik leleh menghasilkan suku orde lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam pemilihan zona Brillouin (Bab 9) dan koreksi latar multifonon (Bab 10–11).</p>
  <h4>Kesalahan umum</h4><p>Memilih zona Brillouin $Q$ setinggi mungkin hanya demi memaksimalkan faktor $|Q|^2$ tanpa memperhitungkan keruntuhan eksponensial $e^{-2W}$.</p>
  </details>
  <details>
  <summary><h3>E. Hamburan neutron tak elastis inkoheren dan kerapatan keadaan fonon</h3></summary>
  <p><strong>Catatan:</strong> Mengapa hamburan inkoheren menghilangkan syarat interferensi fase dan langsung mencerminkan kerapatan keadaan terboboti $g_{\text{nw}}(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan informasi yang diperoleh dari hamburan koheren (dispersi $\omega_s(q)$) vs. inkoheren (VDOS terboboti neutron) (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Korelasi diri atom; pembobotan penampang hamburan per massa $\sigma_j/M_j$; pengabaian syarat arah kristal tunggal (cocok untuk sampel serbuk).</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{inc}}^{\text{1-ph}}(Q,\omega) \propto \frac{Q^2}{2\omega} [n(\omega,T)+1] e^{-2W} \sum_j \frac{\sigma_j}{M_j} g_j(\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $S_{\text{inc}}$ terukur dengan faktor $Q^2(n+1)e^{-2W}/\omega$ untuk mengekstrak kerapatan keadaan fonon terboboti neutron $g_{\text{nw}}(\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Vanadium murni ($\sigma_{\text{coh}} \approx 0{,}018\,\text{barn}$, $\sigma_{\text{inc}} \approx 5{,}08\,\text{barn}$) menjadi sampel kalibrasi baku dan contoh klasik pengukur VDOS langsung secara inkoheren. Latihan: jelaskan mengapa vanadium sering dipakai untuk kalibrasi efisiensi detektor INS.</p>
  <h4>Batas Cakupan</h4><p>Rincian eksperimen sampel serbuk dan ekstraksi VDOS dibahas lengkap di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan teoretis menuju spektrometer waktu tempuh (TOF, Bab 10) dan metode GDOS (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim $g_{\text{nw}}(\omega)$ pada senyawa multi-unsur identik dengan DOS fonon sejati tanpa mengoreksi rasio $\sigma_j/M_j$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Spektrometer Tiga Sumbu (TAS) dan Pemetaan Kurva Dispersi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas instrumen penemuan Bertram Brockhouse yang paling ikonik dalam fisika zat padat: Triple-Axis Spectrometer (TAS), beserta kinematika segitiga hamburan, metode $Q$-konstan, dan fokus resolusi.</p>
  <details>
  <summary><h3>A. Arsitektur dan kinematika Triple-Axis Spectrometer (TAS)</h3></summary>
  <p><strong>Catatan:</strong> Tiga sumbu putar utama—monokromator, sampel, dan analisator—beserta sudut Bragg $\theta_M, \theta_A$ dan sudut hamburan sampel $2\theta_S$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaturan sudut Bragg kristal monokromator/analisator dan sudut sampel untuk mencapai titik $(Q,\omega)$ target (Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Monokromator PG(002) ($d=3{,}354\,\text{\AA}$), Si(111), atau Cu(220); hukum Bragg $\lambda = 2d\sin\theta$; segitiga momentum $Q = k_i - k_f$; filter PG/Be untuk menekan harmonik orde tinggi ($2k_i, 3k_i$).</p>
  <h4>Definisi &amp; notasi</h4><p>$d_M, d_A$ (jarak bidang kristal monokromator dan analisator, $\text{\AA}$); $\theta_M, \theta_A$ (sudut Bragg); $2\theta_S$ (sudut hamburan sampel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan $E_f$ konstan (umumnya $14{,}7\,\text{meV}$ agar filter PG optimal). Dari $\hbar\omega = E_i - E_f$, hitung $k_i = \sqrt{E_i/2{,}07212}$, $\lambda_i = 2\pi/k_i$, lalu $\theta_M = \arcsin(\lambda_i/(2d_M))$. Gunakan hukum kosinus untuk $2\theta_S$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $E_i = 14{,}68\,\text{meV}$ ($k_i=2{,}662\,\text{\AA}^{-1}$, $\lambda_i=2{,}360\,\text{\AA}$) pada PG(002) ($d=3{,}354\,\text{\AA}$), diperoleh $\theta_{\text{PG}} = \arcsin(2{,}360/6{,}708) = 20{,}60^\circ$. Jika $E_f = 8{,}04\,\text{meV}$ ($k_f=1{,}970\,\text{\AA}^{-1}$), maka $\Delta E = 6{,}64\,\text{meV}$. Latihan: hitung $2\theta_S$ jika target $|Q|=2{,}0\,\text{\AA}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain pemandu neutron (neutron guide) supermirror atau sumber spalasi berdenyut (lihat Bab 10).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk merancang mode pemindaian $Q$-konstan dan $E$-konstan di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasang filter pirolitik grafit (PG) atau berilium sehingga neutron harmonik $\lambda/2$ ($4E_i$) menghasilkan puncak hantu pada kurva dispersi.</p>
  </details>
  <details>
  <summary><h3>B. Pemindaian $Q$-konstan versus $E$-konstan dalam ruang $(Q,\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Strategi menentukan lintasan pemindaian terhadap kemiringan cabang dispersi untuk memperoleh puncak paling tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara pemindaian $Q$-konstan (untuk cabang datar/optik) dan $E$-konstan (untuk cabang curam/akustik) (Brockhouse, 1995; Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Kemiringan kecepatan grup $v_g = d\omega/dq$; perpotongan garis pemindaian dengan permukaan dispersi; konfigurasi $E_f$ tetap vs. $E_i$ tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta Q = 0$ (mode $Q$-konstan); $\Delta E = 0$ (mode $E$-konstan); sudut potong antara lintasan dan kurva dispersi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemindaian $Q$-konstan pada cabang optik atau dekat batas zona BZ (di mana $d\omega/dq \approx 0$). Gunakan pemindaian $E$-konstan pada lereng curam cabang akustik di dekat titik $\Gamma$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cabang LA Si dekat $\Gamma$, kecepatan bunyi sangat tinggi ($\sim 8400\,\text{m/s}$), sehingga pemindaian $Q$-konstan memotong kurva secara miring dan melebar; pemindaian $E$-konstan pada $E=15\,\text{meV}$ memotongnya hampir tegak lurus. Latihan: pilih mode optimal untuk mengukur puncak datar cabang TO pada batas zona $X$.</p>
  <h4>Batas Cakupan</h4><p>Diperlukan validasi konsistensi segitiga momentum yang tertutup untuk setiap titik pemindaian.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kinematika subbab A menuju analisis elipsoid resolusi (subbab C).</p>
  <h4>Kesalahan umum</h4><p>Memakai mode $Q$-konstan secara membabi buta pada cabang akustik curam di dekat $\Gamma$ sehingga puncak dispersi tampak melebar atau terdistorsi.</p>
  </details>
  <details>
  <summary><h3>C. Elipsoid resolusi 4D dan teknik focusing phonon</h3></summary>
  <p><strong>Catatan:</strong> Bentuk distribusi resolusi instrumen Cooper-Nathans dalam ruang 4D $(Q_x, Q_y, Q_z, \omega)$ dan cara memiringkannya sejajar dispersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan konfigurasi focusing vs. defocusing untuk mempertajam puncak fonon dan meningkatkan cacah secara drastis (Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Kolimator Soller (mis. $40'$-$40'$-$40'$-$40'$); konvensi tanda belok W-configuration vs. M-configuration; kemiringan elipsoid resolusi.</p>
  <h4>Definisi &amp; notasi</h4><p>$R(\Delta Q, \Delta\omega)$ (fungsi resolusi 4D); matriks resolusi $M_{ij}$; konfigurasi ($+,-,+,-$) atau 'W'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Atur arah hamburan sampel sehingga sumbu panjang elipsoid resolusi sejajar dengan kemiringan kurva dispersi $d\omega/dq$ (focusing). Jika tegak lurus (defocusing), puncak menjadi lebar dan lemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemilihan sisi $+Q$ vs. $-Q$ di sekitar titik kisi Bragg (2,0,0) dapat mempersempit FWHM puncak cabang LA hingga lebih dari faktor 2 tanpa mengorbankan fluks kolimator. Latihan: sketsakan orientasi elipsoid resolusi relatif terhadap dua sisi lereng cabang LA di sekitar Bragg.</p>
  <h4>Batas Cakupan</h4><p>Derivasi aljabar penuh matriks Cooper-Nathans/Popovici melampaui cakupan tingkat pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan sumber asimetri puncak yang terlihat saat membaca data TAS di subbab D dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resolusi energi TAS sebagai angka skalar tunggal independen terhadap vektor $Q$ dan sudut kemiringan dispersi.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi spurion (puncak palsu) pada spektrometer tiga sumbu</h3></summary>
  <p><strong>Catatan:</strong> Mengenali dan mengeliminasi puncak palsu akibat hamburan Bragg-inelastik tak sengaja di monokromator/sampel/analisator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji diagnostik standar untuk memisahkan fonon sejati dari spurion harmonik dan hamburan Currat-Axe (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Spurion orde tinggi ($\lambda/2$, $\lambda/3$); spurion Bragg tidak sengaja pada sampel (Currat-Axe); efek ekor elastis inkoheren; pergeseran saat mengubah $E_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_f = 14{,}7\,\text{meV}$ vs. $E_f = 13{,}5\,\text{meV}$ (uji pergeseran energi spurion).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika muncul puncak tak terduga, ubah $E_f$ sebesar $1$–$2\,\text{meV}$ atau pindah ke zona Brillouin ekuivalen: fonon sejati tetap pada $(q,\omega)$ yang sama, sedangkan spurion bergeser atau menghilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kristal silikon besar, pantulan Bragg tak sengaja dapat menghasilkan spurion Currat-Axe yang menyerupai cabang akustik tajam pada sudut tertentu. Latihan: rancang dua uji cepat untuk memverifikasi apakah puncak lemah di $18\,\text{meV}$ adalah fonon optik atau spurion.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pemodelan Monte Carlo (McStas) ray-tracing penuh tidak dicakup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis instrumen TAS sebelum beralih ke spektrometer waktu tempuh (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Langsung melaporkan cabang dispersi eksotis baru dari satu kali pemindaian $Q$-konstan tanpa menguji perubahan $E_f$ dan zona Brillouin.</p>
  </details>
  <details>
  <summary><h3>E. Contoh klasik pemetaan dispersi kristal kubik: Ge, Si, dan logam fcc</h3></summary>
  <p><strong>Catatan:</strong> Analisis struktur pita fonon hasil TAS sepanjang lintasan simetri tinggi $\Gamma\text{--}X\text{--}K\text{--}\Gamma\text{--}L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fitur dispersi hasil eksperimen TAS (kemiringan awal, pemisahan cabang, anomali Kohn) ke dinamika kisi (Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Pemetaan pionir Brockhouse pada germanium ($1955$); kemiringan linier akustik = kecepatan bunyi; cabang datar TA($X$) akibat gaya jarak jauh; pembanding terhadap DFPT (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_s = \lim_{q\to 0} d\omega_s/dq$; $\xi$ (koordinat tereduksi dalam satuan $2\pi/a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak konstanta elastik dari kemiringan linier di dekat $\Gamma$ ($C_{11} = \rho v_{\text{LA},[100]}^2$, $C_{44} = \rho v_{\text{TA},[100]}^2$) dan bandingkan energi optik di $\Gamma$ terhadap hasil Raman.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Ge, frekuensi cabang optik di $\Gamma$ hasil INS ($\sim 37{,}2\,\text{meV}$) bersesuaian tepat dengan pergeseran Raman ($300\,\text{cm}^{-1}$), sedangkan cabang akustik TA($X$) mendatar di sekitar $10\,\text{meV}$. Latihan: hitung $C_{11}$ jika $\rho = 2330\,\text{kg/m}^3$ dan $v_{\text{LA}} = 8433\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan kisi Born-von Kármán lanjutan untuk mengekstrak konstanta gaya antar-bidang dibahas ringkas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur verifikasi lintas metode antara Raman ($\Gamma$), Brillouin ($v_s$), dan INS (seluruh BZ).</p>
  <h4>Kesalahan umum</h4><p>Melupakan perubahan faktor polarisasi ketika berpindah segmen dari $\Gamma\text{--}X$ ke $\Gamma\text{--}L$ sehingga kehilangan cabang yang terdegenerasi.</p>
  </details>
  <details>
  <summary><h3>F. Optimalisasi waktu hitung statistik dan perbandingan dengan instrumen TOF</h3></summary>
  <p><strong>Catatan:</strong> Alokasi waktu berkas (beamtime) TAS yang efisien untuk mencapai galat energi puncak yang dibutuhkan pada setiap titik $q$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah puncak minimum yang diperlukan agar ketidakpastian posisi fonon memenuhi target fisika (Squires, 2012; Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Statistik Poisson ($\sigma_N = \sqrt{N}$); hubungan antara waktu monitor tetap vs. waktu tetap; dampak fluks neutron reaktor terhadap SNR.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_E \approx \frac{\text{FWHM}}{2\sqrt{S_{\text{tot}}/B_{\text{norm}}}}$ (estimasi orde pertama ketidakpastian pusat puncak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemindaian awal singkat untuk menaksir laju cacah puncak dan latar; tetapkan cacah monitor agar SNR puncak melebihi 5 pada titik-titik kunci.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah puncak optik lemah hanya menghasilkan $40$ cacah di atas latar $160$ cacah per titik dalam $5\,\text{menit}$, maka $\text{SNR} = 40/\sqrt{200} \approx 2{,}8$; menaikkan waktu hitung menjadi $20\,\text{menit}$ (faktor 4) menaikkan SNR menjadi $5{,}7$. Latihan: berapa waktu hitung yang dibutuhkan agar SNR mencapai $8{,}5$?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan statistik pemindaian titik tunggal TAS; manajemen frame sumber berdenyut dibahas di Bab 10.B.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional blok TAS sebelum memasuki spektrometer waktu tempuh TOF di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu monitor sama panjang di semua titik $q$ termasuk di zona datar ber-SNR tinggi sementara cabang lemah tetap tenggelam dalam derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Spektrometer Waktu Tempuh (TOF) dan Pemetaan 4D $S(Q,\omega)$</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas spektrometri neutron waktu tempuh modern pada sumber spalasi berdenyut yang memetakan volume besar ruang 4D $(Q_x, Q_y, Q_z, \omega)$ secara simultan menggunakan array detektor sudut lebar.</p>
  <details>
  <summary><h3>A. Prinsip direct-geometry vs. indirect-geometry TOF</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan pemilihan energi datang tetap ($E_i$) dengan chopper Fermi/disk versus energi akhir tetap ($E_f$) dengan analisator kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konfigurasi spektrometer TOF yang tepat sesuai rentang energi dan resolusi yang dibutuhkan (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Direct geometry ($E_i$ tetap, mis. ARCS/CNCS/LET); indirect geometry ($E_f$ tetap, mis. TOSCA/BASIS); hubungan kecepatan-waktu tempuh $v = L/t$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_1, L_2$ (jarak moderator-sampel dan sampel-detektor, $\text{m}$); $t_{\text{TOF}}$ (waktu tempuh, $\mu\text{s}$); $E = \frac{1}{2}m_n (L/t)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada direct-geometry, hitung waktu tiba neutron elastis $t_0 = (L_1+L_2)/v_i$, lalu konversi waktu tiba aktual $t$ menjadi energi akhir $E_f = \frac{1}{2}m_n L_2^2/(t - L_1/v_i)^2$ dan $\hbar\omega = E_i - E_f$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk neutron $\lambda=1{,}8\,\text{\AA}$ ($E_i=25{,}25\,\text{meV}$), kecepatannya $v_i = h/(m_n\lambda) \approx 2198\,\text{m/s}$. Pada jarak terbang sampel-detektor $L_2=3{,}0\,\text{m}$, waktu tempuh elastisnya $t_2 = 1{,}365\,\text{ms}$. Latihan: hitung $t_2$ jika neutron kehilangan $10\,\text{meV}$ saat menciptakan fonon.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan teknis target merkuri/tungsten atau moderator kriogenik sumber spalasi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep $S(Q,\omega)$ dari Bab 8 dan membandingkannya terhadap pemetaan titik demi titik TAS (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh rentang $(Q,\omega)$ tercapai bebas pada TOF padahal trayektori kinematik terikat oleh batas sudut detektor dan $E_i$.</p>
  </details>
  <details>
  <summary><h3>B. Repetition Rate Multiplication (RRM) dan manajemen frame</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan beberapa pulsa $E_i$ sekaligus dalam satu periode sumber spalasi untuk mempercepat pemetaan energi jamak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah tumpang tindih frame (frame overlap) antar-energi datang dalam eksperimen TOF modern (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Frekuensi chopper disk; lebar jendela waktu per pulsa; pemisahan pita energi resolusi tinggi vs. rentang lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>$f_s$ (frekuensi pulsa sumber, $\text{Hz}$); $\Delta t_{\text{frame}} = 1/f_s$; $N_{\text{rep}}$ (jumlah sub-pulsa $E_i$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa neutron paling lambat dari pulsa ke-$k$ tiba sebelum neutron paling cepat dari pulsa ke-$(k+1)$ untuk mencegah kontaminasi energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sumber berdenyut $30\,\text{Hz}$, periode antar-pulsa sebesar $33{,}3\,\text{ms}$ dapat menampung beberapa sub-pulsa $E_i$ (mis. $12, 25, 60\,\text{meV}$) sekaligus sehingga data akustik dan optik terkumpul dalam satu kali penayangan. Latihan: jelaskan trade-off RRM terhadap rapat cacah per energi.</p>
  <h4>Batas Cakupan</h4><p>Analisis desain rotor chopper kecepatan tinggi berada di luar cakupan teks fisika zat padat.</p>
  <h4>Keterkaitan</h4><p>Menentukan efisiensi pengumpulan data 4D yang diiris menjadi peta dispersi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontaminasi neutron cepat (fast neutron background) atau tumpang tindih frame saat memilih frekuensi chopper terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan 4D dan teknik slicing/folding data kristal tunggal</h3></summary>
  <p><strong>Catatan:</strong> Transformasi kumpulan cacah detektor menjadi histogram 4D $(H,K,L,\omega)$ dan pengirisan dua dimensi sepanjang arah simetri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengolah data TOF kristal tunggal dengan rotasi sampel kontinu (metode Horace) untuk memperoleh peta dispersi bersih (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Sudut putar sampel $\psi$; orientasi matriks UB; irisan energi-momentum $(q,\omega)$; penjumlahan atas zona Brillouin ekuivalen (folding).</p>
  <h4>Definisi &amp; notasi</h4><p>$UB$ (matriks orientasi kristalografis); $S(\mathbf{Q},\omega)$ dalam koordinat r.l.u. $(H,K,L)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan matriks UB dari puncak Bragg elastis, konversi $(2\theta, \phi, \psi, t)$ ke $(H,K,L,\omega)$, lakukan integrasi tipis tegak lurus lintasan simetri, lalu terapkan symmetrization berbasis grup ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu eksperimen rotasi $180^\circ$ dengan langkah $1^\circ$ pada TOF menghasilkan jutaan voxel data yang memetakan seluruh cabang akustik dan optik sekaligus sepanjang $\Gamma\text{--}X\text{--}M\text{--}\Gamma$. Latihan: mengapa lebar integrasi tegak lurus $\Delta K, \Delta L$ tidak boleh terlalu besar?</p>
  <h4>Batas Cakupan</h4><p>Perangkat lunak spesifik dibahas secara konseptual tanpa ketergantungan pada satu bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan peta $\omega_s(q)$ seluruh BZ yang dapat diuji langsung terhadap DFPT (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Melakukan integrasi (binning) terlalu lebar di sepanjang arah dispersi curam sehingga menghasilkan pelebaran artefak dan puncak ganda palsu.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi vanadium, pengurangan wadah kosong, dan hamburan ganda</h3></summary>
  <p><strong>Catatan:</strong> Tahapan reduksi data wajib agar intensitas relatif antar-piksel detektor benar-benar mencerminkan penampang hamburan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan koreksi efisiensi detektor, latar ruang, dan hamburan mandiri wadah aluminium/vanadium (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Pengukuran vanadium putih (kalibrasi efisiensi dan resolusi elastis); pengukuran sel kosong (empty can); koreksi absorpsi diri; estimasi hamburan ganda (multiple scattering).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{samp, corr}} = \frac{I_{\text{samp}} - T_s I_{\text{can}}}{I_V - I_{\text{bg}}}$; $T_s = e^{-n_a \sigma_t d}$ (transmisi sampel).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi spektrum wadah kosong yang diskalakan transmisi $T_s$, bagi dengan respons vanadium pada masing-masing piksel detektor, lalu cek ketebalan sampel (usahakan hamburan total $&lt;10\%$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sampel mengandung atom dengan absorpsi tinggi (seperti B, Cd, atau Gd), diperlukan kristal sangat tipis atau isotop non-absorben (${}^{11}\text{B}, {}^{160}\text{Gd}$) karena koreksi absorpsi bergantung kuat pada sudut. Latihan: mengapa ketebalan sampel dijaga agar transmisi neutron sekitar $90\%$?</p>
  <h4>Batas Cakupan</h4><p>Simulasi hamburan ganda berbasis Monte Carlo hanya diulas secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutu sebelum ekstraksi VDOS (Bab 11) dan analisis pelebaran anharmonik (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan intensitas mentah tanpa pengurangan wadah aluminium sehingga puncak fonon Al ($\sim 20$–$40\,\text{meV}$) salah ditafsirkan sebagai mode sampel.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan TAS versus TOF dalam proyek riset</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan efisiensi fluks, resolusi 4D, dan fleksibilitas pemantauan suhu/medan antara TAS dan TOF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merencanakan proposal waktu berkas (beamtime) neutron secara realistis berdasarkan tujuan ilmiah spesifik (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Keunggulan TAS (satu titik $(Q,\omega)$ presisi tinggi, fokus resolusi, pelacakan transisi fase); keunggulan TOF (survei penuh ruang 4D, sampel kecil, efek anhar/difus).</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu akuisisi efektif; cakupan sudut ruang detektor $\Omega_{\text{det}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih TAS jika tujuan utamanya melacak pergeseran satu mode lunak terhadap suhu ($T$); pilih TOF jika tujuan utamanya memetakan seluruh spektrum fonon dan DOS bahan baru sekaligus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengamati pelunakan cabang TA tertentu di dekat $T_c$ feroelektrik, TAS memberikan SNR cepat di titik target; untuk bahan termoelektrik baru dengan sel satuan besar, TOF lebih efisien. Latihan: tentukan instrumen pilihan untuk memetakan semua cabang fonon $\text{Bi}_2\text{Te}_3$ pada $300\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan instrumen hamburan neutron tanpa memasukkan biaya operasional fasilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemetaan dispersi kristal tunggal (Bab 9–10) dengan metode sampel serbuk VDOS di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengajukan pemindaian TAS penuh seluruh zona Brillouin untuk bahan beratom banyak yang seharusnya jauh lebih cepat diukur di TOF.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kerapatan Keadaan Fonon (VDOS) dan Koreksi Multifonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan ekstraksi kerapatan keadaan fonon terboboti neutron (GDOS/VDOS) dari sampel serbuk atau polikristalin menggunakan pendekatan inkoheren, termasuk eliminasi latar multifonon dan estimasi kapasitas panas.</p>
  <details>
  <summary><h3>A. Pendekatan inkoheren untuk sampel serbuk/polikristalin</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana perata-rataan orientasi serbuk pada $Q$ tinggi mengaburkan interferensi koheren sehingga memunculkan $g_{\text{nw}}(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara rata-rata sudut $S(Q,\omega)$ pada sampel serbuk dengan kerapatan keadaan fonon terboboti (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Rata-rata sudut $\langle e^{iQ\cdot(r_j-r_{j'})}\rangle$; limit $Q$ besar di mana osilasi $\sin(Qr)/Qr \to 0$ untuk $j\neq j'$; bobot $\sigma_j/M_j$.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{\text{nw}}(\omega) = \frac{\sum_j (\sigma_j/M_j) g_j(\omega)}{\sum_j (\sigma_j/M_j)}$ (kerapatan keadaan terboboti neutron).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan $S(Q,\omega)$ pada pita $Q$ tinggi yang lebar (minimal beberapa kali $2\pi/a$), pastikan suku koheren antar-atom saling meredam, lalu konversi ke $g_{\text{nw}}(\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada material termoelektrik $\text{PbTe}$ atau $\text{Cu}_2\text{Se}$, sampel serbuk memberikan VDOS bersih yang mengungkap puncak Einstein rendah ('rattling modes') di sekitar $4$–$8\,\text{meV}$. Latihan: jelaskan mengapa integrasi di $Q$ rendah ($&lt;2\,\text{\AA}^{-1}$) menyisakan osilasi Bragg yang merusak GDOS.</p>
  <h4>Batas Cakupan</h4><p>Tidak dapat memisahkan cabang longitudinal vs. transversal atau mengetahui arah $q$ puncak Van Hove.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan persamaan inkoheren Bab 8.E untuk aplikasi pada sampel non-kristal tunggal.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tinggi puncak GDOS langsung sama dengan jumlah mode sejati tanpa mengoreksi bobot $\sigma_j/M_j$ tiap unsur kimia.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi $g_{\text{nw}}(\omega)$ dan perilaku Debye pada energi rendah</h3></summary>
  <p><strong>Catatan:</strong> Koreksi faktor Bose, faktor kinematik, dan Debye-Waller serta pemeriksaan perilaku kuadratik $g(\omega) \propto \omega^2$ saat $\omega \to 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan ekstraksi kuantitatif $g_{\text{nw}}(\omega)$ dan memverifikasi konsistensi batas frekuensi rendahnya terhadap kecepatan bunyi (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Faktor pembagi $Q^2(n(\omega,T)+1)/\omega$; pelebaran puncak elastis yang menutupi $\omega &lt; 2\,\text{meV}$; ekstrapolasi hukum Debye $g(\omega) = \alpha \omega^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$g(\omega) \propto \frac{2\omega}{Q^2 [n(\omega,T)+1]} e^{2W} S(Q,\omega)$; $\alpha = 3\omega_D^{-3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi puncak elastis menggunakan profil resolusi vanadium, bagi dengan faktor termal dan kinematik, lalu cocokkan daerah energi rendah ($2$–$5\,\text{meV}$) dengan fungsi kuadratik $\alpha\omega^2$ untuk ekstrapolasi ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $T=300\,\text{K}$, rasio populasi $n+1$ untuk $\omega=10\,\text{meV}$ adalah $3{,}12$ ($n_{\text{BE}}=2{,}12$), jauh lebih besar dari $1{,}0$ pada $T=0\,\text{K}$. Latihan: mengapa sinyal fonon energi rendah tampak lebih kuat secara semu di suhu ruang dibanding $10\,\text{K}$?</p>
  <h4>Batas Cakupan</h4><p>Pada padatan amorf atau kaca, kelebihan kerapatan keadaan di atas $\omega^2$ (puncak boson) tidak mengikuti model Debye sederhana.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan validasi kapasitas panas kisi $C_V(T)$ (subbab E).</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi linier ke nol alih-alih hukum kuadratik Debye $\omega^2$ sehingga merusak estimasi kapasitas panas suhu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Hamburan multifonon dan iterasi pengurangan Sjölander</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan kontribusi hamburan 2, 3, hingga $n$-fonon yang mendominasi pada $Q$ dan suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode iteratif untuk membersihkan kontribusi multifonon agar VDOS satu fonon tidak melampaui ekor energi tinggi (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor faktor eksponensial Debye-Waller menjadi konvolusi berulang $S_1 * S_1$; dominasi multifonon $\propto Q^{2n} \langle u^2\rangle^n / n!$; metode iterasi pengurangan.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{inc}} = e^{-2W} \sum_{n=1}^{\infty} \frac{(2W)^n}{n!} T_n(\omega)$; $T_n = T_{n-1} * T_1$ (konvolusi energi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dengan $g^{(0)}(\omega)$ dari data mentah yang dinormalisasi luasnya menjadi 1; hitung suku multifonon $n\ge 2$ lewat konvolusi berulang, kurangi dari data mentah, perbarui $g^{(k)}(\omega)$, dan ulangi sampai konvergen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $2W = 0{,}5$, proporsi intensitas satu fonon sekitar $0{,}5/e^{0{,}5} \approx 30\%$, dua fonon $\sim 7{,}6\%$, sedangkan untuk $2W = 2{,}0$ sinyal multifonon langsung menguasai spektrum. Latihan: hitung rasio intensitas 2-fonon terhadap 1-fonon jika $2W=0{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Hamburan ganda spasial dalam sampel tidak otomatis hilang lewat iterasi multifonon energi; keduanya harus diperlakukan terpisah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali faktor Debye-Waller dari Bab 8.D untuk koreksi kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahu sinyal di atas batas energi fonon maksimum ($\omega &gt; \omega_{\text{maks}}$) sebagai mode optik baru padahal itu murni ekor multifonon.</p>
  </details>
  <details>
  <summary><h3>D. Validasi bobot neutron terhadap DFPT dan PDOS parsial</h3></summary>
  <p><strong>Catatan:</strong> Cara menggabungkan eksperimen serbuk dengan perhitungan *ab initio* untuk memisahkan kontribusi getaran tiap jenis atom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan $g_{\text{nw}}(\omega)$ eksperimental terhadap PDOS berbobot hasil DFPT secara langsung tanpa bias (Baroni et al., 2001).</p>
  <h4>Poin bahasan</h4><p>Kerapatan keadaan parsial $g_j(\omega)$; perataan resolusi Gaussian instrumen terhadap kurva DFPT; penyesuaian skala energi anharmonik.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{\text{calc}}(\omega) = \left[ \sum_j \frac{\sigma_j}{M_j} g_j^{\text{DFPT}}(\omega) \right] * R(\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PDOS masing-masing unsur via DFPT, boboti dengan $\sigma_j/M_j$, konvolusikan dengan fungsi resolusi energi TOF, lalu bandingkan posisi puncak dan intensitas relatif terhadap eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam oksida ringan $\text{LiFePO}_4$, oksigen dan litium bergetar di frekuensi tinggi tetapi memiliki bobot $\sigma/M$ berbeda jauh dari Fe, sehingga pembobotan mutlak wajib dilakukan sebelum perbandingan visual. Latihan: mengapa perbandingan GDOS terhadap total DOS tak berbobot sering terlihat 'tidak cocok'?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan DFPT dasar dilakukan pada $T=0\,\text{K}$ dalam pendekatan harmonik.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 14 (integrasi eksperimen dan DFPT).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung $g_{\text{nw}}(\omega)$ eksperimental dengan total DOS elektronik atau DOS fonon tak berbobot.</p>
  </details>
  <details>
  <summary><h3>E. Penghitungan kapasitas panas kisi $C_V(T)$ dan suhu Debye efektif</h3></summary>
  <p><strong>Catatan:</strong> Konversi VDOS hasil pengukuran neutron ke besaran termodinamika makroskopis untuk memverifikasi kalorimetri DSC/PPMS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $C_V(T)$ dan entropi vibrasi $S_{\text{vib}}(T)$ langsung dari $g(\omega)$ (Ashcroft &amp; Mermin, 1976; Kittel, 2005).</p>
  <h4>Poin bahasan</h4><p>Integrasi kernel Einstein atas $g(\omega)$; konsistensi batas Dulong-Petit $3NR$; perbedaan $C_P$ eksperimental terhadap $C_V$ teoretis akibat ekspansi termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_V(T) = 3Nk_B \int_0^{\omega_{\text{maks}}} g(\omega) \frac{(\hbar\omega/k_B T)^2 e^{\hbar\omega/k_B T}}{(e^{\hbar\omega/k_B T}-1)^2}\,d\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan normalisasi $\int g(\omega)\,d\omega = 1$ (setelah ekstrapolasi Debye di $\omega \to 0$ dan pemotongan multifonon di atas $\omega_{\text{maks}}$), lalu integrasikan secara numerik untuk rentang $T$ yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada material dengan mode lunak energi rendah, $C_V(T)$ hasil integrasi VDOS mengungkap penyimpangan awal di atas kurva Debye murni pada suhu $20$–$60\,\text{K}$ tanpa perlu parameter fitting tambahan. Latihan: periksa apakah $C_V(T)$ mendekati $3R = 24{,}94\,\text{J/(mol\,K)}$ per mol atom pada $T \gg \Theta_D$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontribusi elektronik ($\gamma T$) atau anomali magnetik (Schottky anomaly) yang muncul pada kalorimetri.</p>
  <h4>Keterkaitan</h4><p>Menautkan rumpun spektroskopi (Buku 14) dengan kajian kapasitas panas (Buku 10) dan termodinamika kisi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi dilatasi $C_P - C_V = B V \alpha_V^2 T$ saat membandingkan hasil VDOS terhadap data kalorimetri suhu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teori dan Instrumentasi Hamburan Brillouin (BLS)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka blok ketiga buku mengenai spektroskopi fonon akustik berfrekuensi GHz ($0{,}1$–$100\,\text{GHz}$) menggunakan hamburan Brillouin cahaya tampak dan interferometer Fabry-Pérot multipass tandem.</p>
  <details>
  <summary><h3>A. Mekanisme hamburan akustik-optik dan rumus pergeseran Brillouin</h3></summary>
  <p><strong>Catatan:</strong> Modulasi periodik indeks bias oleh gelombang akustik termal (elasto-optik) yang bertindak seperti kisi difraksi bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran frekuensi Brillouin $\Delta\nu_B$ dari indeks bias $n$, sudut hamburan $\theta$, dan kecepatan bunyi $v_s$ (Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>Konservasi momentum $q = 2k_i \sin(\theta/2)$; pergeseran Doppler dari kisi akustik bergerak; mode akustik longitudinal (LA) dan transversal (TA).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\nu_B = \pm \frac{2n v_s}{\lambda_L} \sin(\theta/2)$; $n$ (indeks bias pada $\lambda_L$); $v_s$ (kecepatan fase akustik, $\text{m/s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada geometri balik ($\theta = 180^\circ$), gunakan $\Delta\nu_B = 2n v_s / \lambda_L$. Untuk sampel pelat transparan pada geometri platelet $90A$, faktor $n$ saling meniadakan sehingga $\Delta\nu_B = \sqrt{2} v_s / \lambda_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kuarsa lebur $\text{SiO}_2$ ($n=1{,}460$, $v_L=5960\,\text{m/s}$, $\lambda_L=532\,\text{nm}$), hamburan balik memberi $\Delta\nu_B = 32{,}71\,\text{GHz}$ ($1{,}091\,\text{cm}^{-1}$). Pada GaAs ($n=3{,}55$, $v_L=4730\,\text{m/s}$), diperoleh $63{,}13\,\text{GHz}$. Latihan: hitung $\Delta\nu_B$ untuk air ($n=1{,}334$, $v=1497\,\text{m/s}$) pada $\lambda=532\,\text{nm}$ geometri balik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup hamburan Brillouin terstimulasi (SBS) berdaya laser tinggi pada serat optik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kinematik Bab 1 dengan aplikasi penentuan konstanta elastik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan indeks bias $n$ saat mengukur pada geometri hamburan balik $180^\circ$, sehingga salah menaksir kecepatan bunyi.</p>
  </details>
  <details>
  <summary><h3>B. Konstanta elasto-optik Pockels dan aturan seleksi polarisasi BLS</h3></summary>
  <p><strong>Catatan:</strong> Hubungan tensor fotoelastik $p_{ijkl}$ dengan intensitas relatif puncak Brillouin LA dan TA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi polarisasi mana yang mengizinkan mode akustik transversal (TA) atau longitudinal (LA) muncul pada kristal kubik (Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>Tensor fotoelastik orde keempat $p_{ijkl}$; komponen $p_{11}, p_{12}, p_{44}$; konfigurasi polarisasi VV (sejajar vertikal) vs. VH (silang).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta(\varepsilon^{-1})_{ij} = p_{ijkl} S_{kl}$; $S_{kl}$ (tensor regangan akustik); $C_{ijkl}$ (tensor elastik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gelombang LA pada arah $[100]$ kristal kubik, evaluasi intensitas VV ($\propto p_{12}^2$) dan VH ($=0$). Untuk TA, periksa komponen geser $p_{44}^2$ pada polarisasi VH.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kristal kubik transparan, mode LA muncul kuat di konfigurasi sejajar (VV), sedangkan mode TA paling bersih diamati di konfigurasi silang (VH) karena sinyal LA tertekan. Latihan: mengapa sinyal TA pada kaca isotropik kadang sangat lemah atau hilang di geometri hamburan balik murni?</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh persamaan Christoffel dan vektor eigen akustik dilanjutkan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Sejajar secara konseptual dengan aturan seleksi polarisasi Raman (Bab 4), tetapi pada energi 3 orde besaran lebih rendah.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendeteksi mode TA lemah hanya dalam konfigurasi VV di mana puncak LA yang sangat kuat mengaburkan sayap spektrum.</p>
  </details>
  <details>
  <summary><h3>C. Interferometer Fabry-Pérot tandem multipass (TFP-Sandercock)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa spektrograf kisi Raman tidak mampu menyelesaikan pergeseran GHz dan bagaimana TFP mencapai kontras $&gt;10^{10}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip free spectral range (FSR), finesse ($F$), dan penghilangan tumpang tindih orde pada interferometer tandem (Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>Jarak cermin $d_1, d_2$ dengan rasio tetap ($d_2/d_1 \approx 0{,}95$); multipass 3+3 lintasan; kontras transmisi $&gt;10^{10}$; stabilisasi piezoelektrik aktif.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FSR} = \frac{c}{2d}$; $F = \frac{\text{FSR}}{\delta\nu}$ (finesse); $C_{\text{tot}} \approx C_{\text{single}}^{p}$ ($p$ = jumlah lintasan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jarak cermin $d$ sehingga $\text{FSR} &gt; 2\Delta\nu_{\text{maks}}$ agar puncak Stokes dan anti-Stokes tidak tumpang tindih dengan orde transmisi berikutnya. Hitung resolusi $\delta\nu = \text{FSR}/F$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengamati GaAs ($\Delta\nu_B = 63{,}13\,\text{GHz}$), jika dipakai $\text{FSR} = 100\,\text{GHz}$, maka jarak cermin harus $d = c/(2\times 10^{11}) = 1{,}50\,\text{mm}$. Dengan finesse $F=100$, resolusi instrumen mencapai $1{,}0\,\text{GHz}$ ($\sim 4{,}1\,\mu\text{eV}$). Latihan: berapa $\text{FSR}$ minimum agar puncak $\text{SiO}_2$ ($32{,}71\,\text{GHz}$) tidak saling bertabrakan?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup spektroskopi Brillouin berbasis VIPA (Virtually Imaged Phased Array) berkecepatan tinggi secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rangkaian instrumen utama buku: Raman (Bab 5), TAS/TOF (Bab 9–10), dan BLS (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memilih jarak cermin $d$ terlalu besar sehingga puncak Stokes orde $m$ menumpuk di posisi anti-Stokes orde $m+1$ dan menimbulkan ambigu.</p>
  </details>
  <details>
  <summary><h3>D. Hamburan Brillouin permukaan (Surface Ripple Mechanism)</h3></summary>
  <p><strong>Catatan:</strong> Dominasi mekanisme riak permukaan dibanding mekanisme elasto-optik pada bahan opak dan logam tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gelombang akustik curah (bulk) dari gelombang akustik permukaan Rayleigh (SAW) dan mode Sezawa pada film tipis (Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>Vektor gelombang sejajar bidang $q_\parallel = (2k_i)\sin\theta_i$; ketergantungan sudut datang $\theta_i$ (independen terhadap $n$ untuk SAW!); peredaman sinyal bulk pada bahan menyerap.</p>
  <h4>Definisi &amp; notasi</h4><p>$q_\parallel = \frac{4\pi}{\lambda_L}\sin\theta_i$; $v_R$ (kecepatan gelombang Rayleigh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran Brillouin sebagai fungsi sudut datang $\theta_i$. Plot $\Delta\nu_R$ terhadap $\sin\theta_i$: garis lurus melalui titik nol dengan kemiringan $2v_R/\lambda_L$ mengonfirmasi mode permukaan Rayleigh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film logam tipis di atas Si, mode gelombang Rayleigh muncul di frekuensi lebih rendah daripada LA bulk Si dan tidak bergantung pada indeks bias kompleks logam dalam penentuan $v_R$. Latihan: hitung $\Delta\nu_R$ jika $v_R=3000\,\text{m/s}$, $\lambda_L=532\,\text{nm}$, dan $\theta_i=60^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Model gelombang akustik terpandu lanjutan (Lamb waves) pada membran bebas diulas singkat pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan penting menuju karakterisasi sifat mekanik film tipis dan struktur berlapis (Bab 13 &amp; 16).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus hamburan balik bulk ($2nv/\lambda$) pada puncak gelombang permukaan Rayleigh sehingga menghasilkan nilai kecepatan yang salah faktor $n$.</p>
  </details>
  <details>
  <summary><h3>E. Redaman akustik, lebar garis BLS, dan viskositas/atenuasi suara</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi koefisien atenuasi akustik $\alpha_s$ dan waktu hidup fonon GHz dari FWHM puncak Brillouin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pelebaran intrinsik puncak BLS untuk mempelajari relaksasi viskoelastik dan hamburan Akhiezer (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Bentuk garis osilator harmonik teredam (DHO); pelebaran akibat bukaan sudut koleksi lensa (aperture broadening); koefisien atenuasi $\alpha_s = \pi\Gamma_B / v_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Gamma_B$ (FWHM intrinsik puncak Brillouin, $\text{GHz}$); $\tau_B = 1/(2\pi\Gamma_B)$; $\alpha_s$ (atenuasi, $\text{m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>De-konvolusi fungsi resolusi interferometer TFP dan koreksi pelebaran bukaan sudut objektif, lalu hitung waktu hidup $\tau_B$ atau atenuasi $\alpha_s$ pada frekuensi GHz.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah puncak Brillouin dengan lebar intrinsik $\Gamma_B = 0{,}50\,\text{GHz}$ pada bahan dengan $v_L=5000\,\text{m/s}$ memiliki waktu hidup sekitar $\tau_B = 0{,}318\,\text{ns}$ dan koefisien atenuasi $\alpha_s \approx 3{,}14\times 10^5\,\text{m}^{-1}$. Latihan: hitung galat jika pelebaran lensa $\text{NA}$ tinggi tidak dikoreksi.</p>
  <h4>Batas Cakupan</h4><p>Untuk bahan dengan peredaman sangat kuat di dekat transisi gelas, profil DHO penuh wajib menggantikan Lorentzian sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup instrumen dasar BLS sebelum aplikasi elastisitas penuh pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelebaran geometris dari sudut koleksi lensa besar saat menafsirkan lebar garis BLS pada material bertransparansi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Penentuan Konstanta Elastik dan Aplikasi Lanjutan BLS</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan data kecepatan bunyi Brillouin terarah untuk menurunkan seluruh komponen tensor kekakuan elastik $C_{ijkl}$, menguji sifat film tipis, dan menjembatani akustik GHz ke batas $q\to 0$ INS.</p>
  <details>
  <summary><h3>A. Persamaan Christoffel dan kecepatan fase akustik anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Kaitan eksak antara tensor elastik $C_{ijkl}$, densitas $\rho$, arah propagasi $\hat{q}$, dan kecepatan ketiga cabang akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan nilai eigen Christoffel $3\times 3$ untuk memperoleh kecepatan LA, TA1, dan TA2 di arah simetri kubik (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Notasi Voigt ($C_{11}, C_{12}, C_{44}$); arah $[100], [110], [111]$; cabang kuasi-longitudinal vs. kuasi-transversal pada arah umum.</p>
  <h4>Definisi &amp; notasi</h4><p>$(\Gamma_{ik} - \rho v^2 \delta_{ik}) u_k = 0$ dengan $\Gamma_{ik} = C_{ijkl}\hat{q}_j\hat{q}_l$; rasio anisotropi Zener $A = 2C_{44}/(C_{11}-C_{12})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan arah $\hat{q}$ ke matriks Christoffel. Pada arah $[100]$ kristal kubik: $\rho v_{\text{LA}}^2 = C_{11}$ dan $\rho v_{\text{TA}}^2 = C_{44}$. Pada $[110]$: $\rho v_{\text{LA}}^2 = (C_{11}+C_{12}+2C_{44})/2$, $\rho v_{\text{TA1}}^2 = (C_{11}-C_{12})/2$, dan $\rho v_{\text{TA2}}^2 = C_{44}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk GaAs ($\rho=5317\,\text{kg/m}^3$), kecepatan LA sepanjang $[100]$ sebesar $4730\,\text{m/s}$ menghasilkan $C_{11} = 5317 \times 4730^2 \approx 118{,}9\,\text{GPa}$. Latihan: hitung rasio anisotropi Zener jika $C_{11}=118{,}9$, $C_{12}=53{,}8$, dan $C_{44}=59{,}4\,\text{GPa}$.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada elastisitas linier tanpa efek piezoelektrik kuat (yang menambah suku kaku piezoelektrik).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghubung antara kecepatan bunyi Brillouin (Bab 12) dan kemiringan akustik INS (Bab 9.E).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kristal kubik bersifat elastis isotropik ($A=1$) padahal banyak semikonduktor seperti GaAs atau Cu sangat anisotropik.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan modulus bulk, modulus geser, dan rasio Poisson dari BLS</h3></summary>
  <p><strong>Catatan:</strong> Konversi konstanta $C_{ij}$ hasil pengukuran BLS menjadi besaran mekanik makroskopis rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung modulus bulk $B$, modulus Young $E$, dan kriteria kestabilan mekanik Born pada kristal kubik (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Modulus bulk $B = (C_{11}+2C_{12})/3$; kriteria kestabilan Born ($C_{11}&gt;0$, $C_{44}&gt;0$, $C_{11}-C_{12}&gt;0$, $C_{11}+2C_{12}&gt;0$); perataan Voigt-Reuss-Hill.</p>
  <h4>Definisi &amp; notasi</h4><p>$B, G, E, \nu$ (modulus bulk, geser, Young dalam $\text{GPa}$, dan rasio Poisson nir-dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur minimal tiga cabang kecepatan independen (mis. pada arah $[100]$ dan $[110]$) untuk mengunci $C_{11}, C_{12}, C_{44}$, uji kriteria Born, lalu hitung $B$ dan aproksimasi Hill.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $C_{11}=118{,}9$ dan $C_{12}=53{,}8\,\text{GPa}$ pada GaAs, diperoleh $B = (118{,}9 + 107{,}6)/3 = 75{,}5\,\text{GPa}$. Seluruh kriteria Born terpenuhi. Latihan: uji kestabilan Born sebuah kristal hipotetis dengan $C_{11}=100$, $C_{12}=105$, $C_{44}=50\,\text{GPa}$.</p>
  <h4>Batas Cakupan</h4><p>Nilai modulus isotropik perataan Hill berbeda dengan respons searah kristal tunggal yang anisotropik.</p>
  <h4>Keterkaitan</h4><p>Menerjemahkan data spektroskopi ke parameter mekanik terpakai bagi ilmu material.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan modulus Young $E$ langsung dengan $C_{11}$ tanpa mengoreksi efek kontraksi lateral rasio Poisson.</p>
  </details>
  <details>
  <summary><h3>C. Karakterisasi film tipis dan struktur berlapis dengan mode terpandu</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan kecepatan gelombang Rayleigh dan Sezawa untuk mengekstrak kekakuan mekanik lapisan tipis sub-mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kurva dispersi kecepatan $v(q_\parallel h)$ guna menentukan $C_{ij}$ film tipis yang melekat pada substrat (Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>Parameter nir-dimensi $q_\parallel h$ ($h$ = ketebalan film); batas $q_\parallel h \to 0$ (didominasi substrat) dan $q_\parallel h \to \infty$ (sifat film murni); mode Sezawa orde tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$h$ (ketebalan film, $\text{nm}$); $v_R(q_\parallel h)$ (kurva dispersi gelombang permukaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\Delta\nu$ pada beberapa sudut datang $\theta_i$ (atau sampel dengan beberapa ketebalan $h$), lalu cocokkan data dengan solusi numerik elastodinamika berlapis untuk mengekstrak modulus film.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film DLC (diamond-like carbon) tebal $100\,\text{nm}$ di atas Si, gelombang Rayleigh bergerak naik dari kecepatan substrat menuju kecepatan film yang lebih kaku seiring bertambahnya $q_\parallel h$. Latihan: mengapa BLS unggul dibanding nanoindentasi untuk film ultra-tipis $&lt;50\,\text{nm}$?</p>
  <h4>Batas Cakupan</h4><p>Model berlapis mengasumsikan antarmuka terikat sempurna tanpa delaminasi atau kekasaran skala panjang gelombang cahaya.</p>
  <h4>Keterkaitan</h4><p>Aplikasi lanjutan subbab 12.D pada material rekayasa modern.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrak modulus film tipis langsung dari satu sudut pengukuran tanpa memperhitungkan kontribusi substrat yang masih besar.</p>
  </details>
  <details>
  <summary><h3>D. Indeks bias dan dispersi optik dari kombinasi geometri $90A$ dan $180^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Penentuan simultan $n$ dan $v_s$ tanpa perlu pengukuran elipsometri terpisah pada sampel transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan geometri hamburan $90A$ dan $180^\circ$ secara berpasangan untuk mengisolasi indeks bias optik kristal (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Geometri $90A$ ($\Delta\nu_{90A} = \sqrt{2}v_s/\lambda_L$, bebas $n$); geometri $180^\circ$ ($\Delta\nu_{180} = 2nv_s/\lambda_L$); rasio langsung kedua pergeseran.</p>
  <h4>Definisi &amp; notasi</h4><p>$n = \frac{\Delta\nu_{180}}{\sqrt{2}\,\Delta\nu_{90A}}$ (untuk kristal isotropik atau arah ekivalen).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran puncak LA pada geometri pelat sejajar $90A$ dan balik $180^\circ$ dengan arah $q$ yang sama, lalu hitung rasio untuk mendapatkan $n$ secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kristal isotropik memberikan $\Delta\nu_{90A} = 15{,}80\,\text{GHz}$ dan $\Delta\nu_{180} = 32{,}71\,\text{GHz}$, maka $n = 32{,}71 / (\sqrt{2} \times 15{,}80) = 1{,}464$. Latihan: hitung galat $n$ bila sudut datang pada geometri $90A$ meleset $2^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pelat sejajar transparan berkualitas optik dengan sumbu kristalografi sejajar.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan instrumen BLS yang sama (Bab 12) untuk validasi silang indeks bias.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus rasio sederhana tersebut pada arah $q$ berbeda dalam kristal anisotropik sehingga $v_s$ tidak lagi sama di kedua geometri.</p>
  </details>
  <details>
  <summary><h3>E. Konsistensi kecepatan bunyi BLS terhadap kemiringan INS dan ultrasonik</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan lintas skala frekuensi: ultrasonik ($\text{MHz}$), BLS ($\text{GHz}$), hingga INS ($\text{THz}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi dispersi akustik atau fenomena relaksasi yang muncul di antara rentang GHz dan THz (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Kesesuaian kemiringan linear pada padatan kristal biasa; penyimpangan akibat transisi relaksasi viskoelastik atau kopling magneto-elastik pada bahan kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{\text{ult}}$ ($\text{MHz}$) vs. $v_{\text{BLS}}$ ($\text{GHz}$) vs. $v_{\text{INS}}$ ($\text{THz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ketiga nilai kecepatan terhadap logaritma frekuensi. Pada kristal elastis murni tanpa relaksasi, ketiganya membentuk garis datar konstan dalam batas ketidakpastian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada GaAs suhu ruang, kecepatan LA $[100]$ hasil ultrasonik, BLS, dan kemiringan awal INS seluruhnya menyatu pada $\sim 4730\,\text{m/s}$. Sebaliknya, pada cairan superdingin dan kaca polimer, $v_{\text{BLS}}$ bisa lebih tinggi daripada $v_{\text{ult}}$. Latihan: jelaskan makna fisis jika $v_{\text{BLS}} &gt; v_{\text{ult}}$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi penutup bagian BLS sebelum sintesis lintas metode dengan DFPT pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 9 (INS), Bab 12–13 (BLS), dan validasi teori (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketidakcocokan antara $v_{\text{BLS}}$ dan kemiringan INS selalu disebabkan kesalahan alat tanpa mengecek adanya relaksasi atau dispersi cabang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Integrasi Spektroskopi dengan Perhitungan *Ab Initio* (DFPT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana metode Density-Functional Perturbation Theory (DFPT) melengkapi eksperimen Raman, BLS, dan INS dalam mengidentifikasi simetri mode, memvalidasi vektor polarisasi, dan memprediksi spektrum.</p>
  <details>
  <summary><h3>A. Konsep dasar Density-Functional Perturbation Theory (DFPT)</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan respons linear kerapatan elektron terhadap gangguan perpindahan atom $u$ pada vektor gelombang $q$ sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami keluaran matriks dinamik $D(q)$, frekuensi $\omega_s(q)$, dan vektor eigen $e_{j,s}(q)$ dari DFPT (Baroni et al., 2001).</p>
  <h4>Poin bahasan</h4><p>Teorema $2n+1$; tidak perlu supercell besar untuk menghitung $q$ rasional; muatan efektif Born $Z^*$ dan konstanta dielektrik $\varepsilon_\infty$ untuk pemisahan LO-TO non-analitik.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{ij}^{\alpha\beta}(q)$ (matriks dinamik); $C_{\alpha\beta}(R)$ (konstanta gaya antar-atom ruang nyata, IFC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung IFC melalui transformasi Fourier balik $D(q)$ dari kisi $q$ seragam (mis. $6\times 6\times 6$), lalu interpolasikan dispersi fonon pada lintasan simetri tinggi $\Gamma\text{--}X\text{--}K\text{--}\Gamma\text{--}L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal polar seperti GaAs atau ZnO, penyertaan suku non-analitik dari $Z^*$ dan $\varepsilon_\infty$ wajib agar celah pemisahan LO-TO di titik $\Gamma$ tereproduksi secara akurat sesuai eksperimen Raman. Latihan: mengapa perhitungan tanpa koreksi non-analitik menghasilkan $\omega_{\text{LO}} = \omega_{\text{TO}}$ di $\Gamma$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan anharmonisitas orde ketiga/keempat penuh (waktu hidup fonon) yang memerlukan metode supertensi/SSCHA.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan teoretis untuk memverifikasi hasil Raman (Bab 3–4), INS (Bab 9–11), dan BLS (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu kristal tidak stabil secara mekanis hanya karena muncul sedikit frekuensi imajiner dekat $\Gamma$ tanpa mengecek penegakan acoustic sum rule (ASR).</p>
  </details>
  <details>
  <summary><h3>B. Prediksi intensitas Raman dan pencocokan mode eksperimental</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan turunan ketiga energi total terhadap medan listrik dan perpindahan atom untuk memperoleh tensor Raman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan frekuensi dan pola polarisasi hasil DFPT terhadap spektrum Raman terpolarisasi eksperimen (Baroni et al., 2001).</p>
  <h4>Poin bahasan</h4><p>Tensor Raman $\partial\chi/\partial Q$; pemilihan fungsional LDA vs. GGA-PBE (tren overestimation/underestimation frekuensi); faktor skala empiris.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}_{\text{DFPT}}$ vs. $\tilde{\nu}_{\text{exp}}$; pergeseran sistematis $\sim 1$–$3\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvolusikan intensitas diskret DFPT dengan fungsi Lorentzian, cocokkan pola polarisasi terhadap data notasi Porto (Bab 4), lalu identifikasi setiap puncak eksperimen berdasarkan simetri eigenvectornya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kristal kompleks seperti $\text{TiO}_2$ atau perovskit hibrida, DFPT membantu membedakan dua mode Raman berdekatan ($&lt;5\,\text{cm}^{-1}$) yang sulit dipisahkan hanya lewat tabel karakter grup titik. Latihan: mengapa fungsional LDA cenderung memberi frekuensi fonon sedikit lebih tinggi dibanding PBE?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan intensitas Raman resonan berbasis eksiton memerlukan pendekatan GW/Bethe-Salpeter yang jauh lebih berat.</p>
  <h4>Keterkaitan</h4><p>Mengubah interpretasi spektrum Raman dari pencocokan tabel empiris menjadi penetapan berbasis prinsip pertama.</p>
  <h4>Kesalahan umum</h4><p>Memilih penetapan mode semata-mata berdasarkan urutan energi terdekat tanpa memeriksa aturan seleksi polarisasi hasil tensor DFPT.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi penampang hamburan INS $S(Q,\omega)$ dan panduan eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan vektor eigen DFPT untuk menghitung faktor struktur dinamis sebelum memulai pengukuran di fasilitas neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih zona Brillouin $Q$ terbaik untuk menguji suatu hipotesis fonon menggunakan peta simulasi $S(Q,\omega)$ (Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Perangkat bantu seperti Euphonic/OClimax; perkalian $|Q\cdot e_{j,s}|^2$ berbobot $b_j/\sqrt{M_j}$; efek resolusi energi dan faktor Debye-Waller.</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{sim}}(Q,\omega)$ dibandingkan terhadap $S_{\text{exp}}(Q,\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum beamtime, simulasikan beberapa zona Brillouin (mis. $(2,0,0), (2,2,0), (3,1,1)$) untuk mencari zona di mana cabang target terpisah bersih dengan intensitas maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi $S(Q,\omega)$ sering menyelamatkan waktu berkas berharga karena cabang optik lemah dapat tersembunyi akibat interferensi fase destruktif di zona Brillouin tertentu tetapi menyala terang di zona tetangga. Latihan: jelaskan peran faktor $e^{iQ\cdot r_j}$ dalam memadamkan cabang optik di titik Bragg tertentu.</p>
  <h4>Batas Cakupan</h4><p>Simulasi harmonik tidak memprediksi pelebaran anharmonik kuat atau mode kontinu magnon.</p>
  <h4>Keterkaitan</h4><p>Mengoptimalkan strategi TAS (Bab 9) dan TOF (Bab 10) di dunia nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan $S(Q,\omega)$ terlebih dahulu sehingga memilih zona Brillouin dengan faktor struktur nyaris nol.</p>
  </details>
  <details>
  <summary><h3>D. Validasi bersama kecepatan bunyi dan mode terpadu lintas teknik</h3></summary>
  <p><strong>Catatan:</strong> Pengujian konsistensi satu model IFC tunggal terhadap data Raman, BLS, dan INS sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai deviasi kuantitatif (RMSE energi) antara model kisi *ab initio* dan seluruh himpunan data eksperimen (Baroni et al., 2001).</p>
  <h4>Poin bahasan</h4><p>RMSE cabang akustik vs. optik; anomali pelunakan akibat korelasi elektron kuat (charge density wave / superkonduktor); koreksi volume ekspansi termal kuasi-harmonik (QHA).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{RMSE} = \sqrt{\frac{1}{M}\sum_{k=1}^M (\omega_k^{\text{DFPT}} - \omega_k^{\text{exp}})^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Overlaykan titik data Raman ($\Gamma$), garis miring BLS ($q\to 0$), dan peta dispersi INS (seluruh BZ) di atas satu grafik dispersi DFPT untuk mendiagnosis deviasi sistematis.</p>
  <h4>Contoh &amp; latihan</h4><p>Deviasi seragam $\sim 2\%$ di seluruh zona biasanya berasal dari kesalahan volume sel satuan fungsional DFT; sebaliknya, deviasi tajam di satu titik $q^*$ (mis. anomali Kohn) menandakan kopling elektron-fonon kuat. Latihan: bedakan tanda fisik antara kesalahan volume fungsional DFT vs. anomali Kohn.</p>
  <h4>Batas Cakupan</h4><p>Koreksi kuasi-harmonik (QHA) mengasumsikan pergeseran frekuensi murni akibat ekspansi kisi tanpa kontribusi langsung tumbukan fonon-fonon.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh metode pengukuran (Bab 1–13) dengan studi efek suhu anharmonik (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menerima deviasi lokal besar pada satu titik simetri sebagai 'kesalahan eksperimen' padahal itu indikasi fisika baru seperti instabilitas kisi.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja terpadu eksperimen-teori dalam riset material modern</h3></summary>
  <p><strong>Catatan:</strong> Standar praktik kolaborasi antara spektroskopis eksperimen dan teoretikus DFPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rencana validasi silang dua arah untuk material kristal baru (Baroni et al., 2001).</p>
  <h4>Poin bahasan</h4><p>Iterative refinement: prediksi DFPT $\to$ pemilihan kondisi eksperimen $\to$ verifikasi polarisasi $\to$ penyempurnaan model anharmonik/korelasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus umpan balik eksperimen-komputasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari struktur kristal XRD/ND terverifikasi, jalankan DFPT harmonik, lakukan eksperimen Raman/BLS cepat untuk validasi awal di $\Gamma$, lalu lanjutkan ke INS bila akses seluruh zona diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam karakterisasi material termoelektrik atau feroelektrik baru, protokol ini memangkas waktu penetapan mode dari hitungan bulan menjadi hitungan hari. Latihan: buat diagram alur ringkas 5 langkah dari sampel serbuk baru hingga verifikasi dispersi lengkap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan klaster HPC atau parameter paralelisasi kode DFT.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori-komputasi sebelum dua bab studi kasus tematik (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan DFPT dengan struktur sel teoretis tanpa membandingkan parameter kisi eksperimental dari difraksi sinar-X/neutron.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Efek Suhu, Anharmonisitas, dan Transisi Fase Struktural</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengeksplorasi bagaimana spektroskopi fonon mengungkap sifat di luar pendekatan harmonik: pergeseran frekuensi dan pelebaran puncak terhadap suhu, mode lunak (soft mode) feroelektrik, dan kopling magnet-kisi.</p>
  <details>
  <summary><h3>A. Pergeseran frekuensi dan pelebaran anharmonik terhadap suhu (Model Balkanski)</h3></summary>
  <p><strong>Catatan:</strong> Kontribusi ekspansi termal kuasi-harmonik serta peluruhan fonon tiga-fonon dan empat-fonon terhadap $\omega(T)$ dan $\Gamma(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan kurva $\omega(T)$ dan $\Gamma(T)$ hasil Raman/INS terhadap model anharmonik Balkanski untuk mengekstrak konstanta kopling anharmonik (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Peluruhan simetris Klemens (1 optik $\to$ 2 akustik berenergi $\omega_0/2$); proses empat-fonon ($\omega_0/3$); kontribusi ekspansi termal $\Delta\omega_{\text{QHA}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Gamma(T) = \Gamma_0 + A\left[1 + \frac{2}{e^{x}-1}\right] + B\left[1 + \frac{3}{e^{y}-1} + \frac{3}{(e^{y}-1)^2}\right]$ dengan $x = \hbar\omega_0/(2k_B T)$, $y = \hbar\omega_0/(3k_B T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam spektrum suhu dari $10\,\text{K}$ hingga suhu tinggi dengan daya laser rendah agar tidak memicu pemanasan lokal. Cocokkan $\Gamma(T)$ dengan suku tiga- dan empat-fonon terlebih dahulu sebelum memodelkan $\omega(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si ($\tilde{\nu}_0 = 528\,\text{cm}^{-1}$ di $0\,\text{K}$), kenaikan suhu hingga $300\,\text{K}$ menggeser puncak turun ke $520{,}5\,\text{cm}^{-1}$ dan melebarkan FWHM ke $3{,}5\,\text{cm}^{-1}$ terutama akibat peluruhan Klemens menjadi dua fonon akustik $264\,\text{cm}^{-1}$. Latihan: hitung rasio pertumbuhan suku $2/(e^x-1)$ antara $300\,\text{K}$ dan $600\,\text{K}$ untuk Si.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kanal peluruhan simetris ($\omega_0/2$) cukup memadai; material dengan celah fonon lebar membutuhkan kanal asimetris Ridley.</p>
  <h4>Keterkaitan</h4><p>Menerapkan ekstraksi FWHM (Bab 6.B) dan statistik Bose-Einstein (Bab 1.C) pada eksperimen suhu terkendali.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pemanasan lokal laser saat melakukan pengukuran suhu rendah di kriostat sehingga suhu sampel sesungguhnya jauh di atas pembacaan sensor.</p>
  </details>
  <details>
  <summary><h3>B. Termometri Raman non-kontak dan efek pemanasan laser</h3></summary>
  <p><strong>Catatan:</strong> Dua jalur penentuan suhu lokal: rasio $I_{\text{AS}}/I_S$ dan pergeseran frekuensi Stokes $\Delta\tilde{\nu}(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suhu lokal titik fokus laser pada perangkat semikonduktor atau material 2D tanpa gangguan kontak termokopel (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Perbandingan sensitivitas rasio Stokes/anti-Stokes vs. pergeseran puncak; koreksi kalibrasi efisiensi detektor; kopling regangan termal substrat.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{lokal}}$ dari $I_{\text{AS}}/I_S = (\frac{\omega_L+\omega}{\omega_L-\omega})^4 e^{-\hbar\omega/k_B T}$; koefisien suhu $\chi_T = d\tilde{\nu}/dT$ ($\text{cm}^{-1}/\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran puncak terhadap daya laser ($P \to 0$) untuk memastikan titik nol bebas pemanasan; gunakan kurva kalibrasi eksternal $\chi_T$ dari panggung pemanas (heating stage) pada sampel yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si curah, $\chi_T \approx -0{,}022\,\text{cm}^{-1}/\text{K}$ di sekitar suhu ruang, sehingga pergeseran $-1{,}1\,\text{cm}^{-1}$ akibat daya laser menandakan kenaikan suhu lokal sekitar $50\,\text{K}$. Latihan: mengapa termometri rasio $I_{\text{AS}}/I_S$ sangat tidak akurat untuk mode frekuensi tinggi seperti intan ($1332\,\text{cm}^{-1}$) pada suhu ruang?</p>
  <h4>Batas Cakupan</h4><p>Pada lapisan tipis yang terikat substrat berbeda, pergeseran frekuensi mengandung kontribusi ekspansi termal tak cocok (thermal mismatch strain).</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan validasi pemanasan laser di Bab 5.A dan pemetaan tegangan di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio $I_{\text{AS}}/I_S$ tanpa koreksi respons instrumen untuk mengukur kenaikan suhu pada perangkat mikroelektronik.</p>
  </details>
  <details>
  <summary><h3>C. Pelunakan mode (soft mode) pada transisi fase struktural feroelektrik</h3></summary>
  <p><strong>Catatan:</strong> Hukum Cochran $\omega_s^2(T) \propto |T - T_c|$ sebagai sidik jari langsung transisi fase pergeseran (displacive).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melacak perilaku mode lunak mendekati suhu kritis $T_c$ menggunakan Raman dan INS (Ashcroft &amp; Mermin, 1976; Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Transisi orde kedua vs. orde pertama; pelunakan mode optik di $\Gamma$ (feroelektrik) vs. pelunakan di batas zona BZ (antiferodistorsif, mis. $\text{SrTiO}_3$ pada $105\,\text{K}$); overdamping dekat $T_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_s^2(T) = A(T - T_c)$ (hukum Cochran untuk $T &gt; T_c$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot kuadrat frekuensi puncak lunak $\omega_s^2$ terhadap suhu $T$. Intersep sumbu suhu pada garis lurus memberi estimasi $T_c$. Bila puncak berubah menjadi bahu lebar di dekat $T_c$, cocokkan dengan profil DHO (damped harmonic oscillator).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\text{SrTiO}_3$, mode lunak batas zona titik $R$ melunak menuju nol saat suhu turun mendekati transisi kubik-tetragonal di $105\,\text{K}$—diamati klasik oleh INS karena Raman orde pertama terlarang di titik $R$. Latihan: jelaskan mengapa munculnya mode baru pada spektrum Raman di bawah $T_c$ menandakan pemecahan simetri inversi atau pelipatan zona BZ.</p>
  <h4>Batas Cakupan</h4><p>Transisi orde-ketakaturan (order-disorder) menampilkan puncak pusat (central peak) kuasi-elastis alih-alih pelunakan penuh mode optik.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan aturan seleksi simetri (Bab 3) dan INS titik simetri tinggi (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan fitting Lorentzian simetris saat mode lunak menjadi teredam kuat (overdamped) di dekat $T_c$ sehingga posisi frekuensi tampak salah naik.</p>
  </details>
  <details>
  <summary><h3>D. Efek tekanan hidrostatik dan parameter Grüneisen mode</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran spektroskopi dalam sel landasan intan (diamond anvil cell, DAC) untuk menentukan parameter Grüneisen spesifik mode $\gamma_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter Grüneisen $\gamma_i$ dari pergeseran frekuensi Raman/BLS terhadap tekanan hidrostatik $P$ (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Sel landasan intan (DAC) dengan kalibrasi fluoresensi rubi; efek pengerasan ikatan ($d\omega/dP &gt; 0$) vs. pelunakan anomali ekspansi termal negatif ($\gamma_i &lt; 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma_i = -\frac{d\ln\omega_i}{d\ln V} = \frac{B_0}{\omega_i}\frac{d\omega_i}{dP}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran $\omega_i(P)$ pada tekanan rendah-menengah (di daerah elastis linier sebelum transisi fase), gunakan modulus bulk $B_0$ (dari BLS/XRD), lalu hitung $\gamma_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si ($B_0 \approx 98\,\text{GPa}$, $\tilde{\nu}_0 = 520{,}5\,\text{cm}^{-1}$), kemiringan $d\tilde{\nu}/dP \approx 5{,}1\,\text{cm}^{-1}/\text{GPa}$ menghasilkan $\gamma_{\text{TO}} \approx 0{,}96$. Latihan: apa implikasi termodinamika bila suatu mode frekuensi rendah memiliki parameter Grüneisen bernilai negatif?</p>
  <h4>Batas Cakupan</h4><p>Tekanan tinggi di DAC memerlukan medium transmisi hidrostatik (mis. Ar, He, metanol-etanol) agar tidak timbul geseran uniaksial.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter anharmonisitas dengan modulus bulk hasil BLS (Bab 13.B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan puncak Raman intan $1332\,\text{cm}^{-1}$ dari anvil tanpa memperhatikan bahwa sinyal tersebut tumpang tindih dengan sampel karbon atau intan.</p>
  </details>
  <details>
  <summary><h3>E. Kopling spin-fonon dan anomali magnetostriksi di bawah $T_N/T_C$</h3></summary>
  <p><strong>Catatan:</strong> Penyimpangan frekuensi $\omega(T)$ dari kurva anharmonik Balkanski akibat keteraturan magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisolasi konstanta kopling spin-fonon $\lambda_{\text{sp}}$ dari anomali pergeseran frekuensi di bawah suhu Néel atau Curie (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Suku tambahan $\Delta\omega_{\text{sp}}(T) \propto \lambda_{\text{sp}} \langle S_i \cdot S_j \rangle$; fungsi korelasi spin; pemisahan dari anomali struktural melalui difraksi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\omega(T) = \Delta\omega_{\text{anh}}(T) + \Delta\omega_{\text{sp}}(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan data di atas suhu transisi magnetik ($T &gt; T_N$) dengan kurva anharmonik Balkanski, ekstrapolasikan ke suhu rendah, lalu ukur selisih $\omega_{\text{exp}}(T) - \omega_{\text{anh}}(T)$ sebagai fungsi parameter keteraturan magnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada oksida magnetik seperti $\text{MnO}$ atau $\text{CrI}_3$, muncul deviasi tajam posisi puncak Raman di bawah $T_N/T_C$ yang proporsional terhadap kuadrat magnetisasi subkisi. Latihan: mengapa analisis ini memerlukan konfirmasi tidak adanya perubahan grup ruang kristal di sekitar $T_N$?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan magnon (gelombang spin) secara langsung melalui hamburan neutron magnetik.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian fenomena suhu/tekanan sebelum aplikasi praktis material di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim setiap deviasi kecil di bawah $100\,\text{K}$ sebagai kopling spin-fonon tanpa membandingkan dengan kurva anharmonik Balkanski referensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aplikasi Spektroskopi Fonon pada Material Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penerapan terpadu Raman, INS, dan BLS pada empat kelas material strategis: semikonduktor bertegangan/nanokristal, material 2D berlapis, termoelektrik anhar, dan kristal energi/baterai.</p>
  <details>
  <summary><h3>A. Pemetaan tegangan/regangan dan kurungan fonon pada semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran frekuensi mode $F_{2g}$ Si akibat regangan uniaksial/biaksial dan model asimetri kurungan kuantum RCF untuk nanokristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tegangan residu $\sigma$ pada wafer mikroelektronika serta menaksir ukuran rata-rata nanokristal Si (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Regangan tarik (red-shift) vs. tekan (blue-shift); pemisahan degenerasi triplet $F_{2g}$ pada tegangan uniaksial; model Richter-Campbell-Fauchet (RCF) untuk nanokristal $&lt;10\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma\,(\text{MPa}) \approx -434\,\Delta\tilde{\nu}\,(\text{cm}^{-1})$ untuk regangan biaksial pada Si(001).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran puncak terhadap referensi Si bebas tegangan dengan kalibrasi Ne dan daya rendah ($&lt;0{,}5\,\text{mW}$), lalu petakan distribusi tegangan spasial di sekitar parit isolasi atau gerbang transistor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran ke bawah sebesar $\Delta\tilde{\nu} = -0{,}50\,\text{cm}^{-1}$ pada Si(001) menunjukkan tegangan tarik biaksial sekitar $+217\,\text{MPa}$. Untuk nanokristal berdiameter $d\approx 3$–$5\,\text{nm}$, puncak bergeser ke bawah dan membentuk ekor asimetris di sisi energi rendah. Latihan: sebutkan dua cara membedakan red-shift akibat regangan tarik versus pemanasan lokal laser.</p>
  <h4>Batas Cakupan</h4><p>Model RCF standar berasumsi bentuk nanokristal sferis atau kolom seragam dengan sebaran ukuran sempit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kalibrasi sub-piksel Bab 5–6 dan pemisahan efek termal Bab 15.B.</p>
  <h4>Kesalahan umum</h4><p>Menginterpretasikan setiap red-shift puncak Si langsung sebagai regangan tarik tanpa mengontrol pemanasan lokal laser.</p>
  </details>
  <details>
  <summary><h3>B. Material 2D berlapis: jumlah lapisan, geser, dan mode bernapas</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan mode frekuensi rendah antar-lapisan (shear dan layer breathing modes) serta jarak puncak $E_{2g}^1$–$A_{1g}$ untuk menentukan ketebalan lapisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jumlah lapisan $N$ pada $\text{MoS}_2$, $\text{WS}_2$, dan grafena secara cepat dan non-destruktif (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Mode geser (C mode) dan mode pernapasan lapisan (LB mode) pada $10$–$50\,\text{cm}^{-1}$; model rantai linear; pergeseran berlawanan arah $E_{2g}^1$ dan $A_{1g}$ pada TMDC.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_{\text{C}}(N) = \frac{\omega_{\text{C}}(\infty)}{\sqrt{2}}\sqrt{1 + \cos(\pi/N)}$ untuk rantai linear seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan filter Bragg volume grating (Bab 5.B) untuk merekam spektrum ultra-rendah $5$–$50\,\text{cm}^{-1}$, lalu cocokkan cabang C dan LB terhadap kurva model rantai linear untuk menetapkan $N$ secara eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\text{MoS}_2$, selisih frekuensi antara mode $A_{1g}$ dan $E_{2g}^1$ bertambah dari sekitar $19\,\text{cm}^{-1}$ pada monolayer menjadi $\sim 25\,\text{cm}^{-1}$ pada bulk, sedangkan mode LB langsung berubah tajam seiring jumlah lapisan $N=2,3,4,\dots$. Latihan: hitung rasio $\omega_{\text{C}}(2)/\omega_{\text{C}}(\infty)$ menurut model rantai linear.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup spektroskopi Raman untuk molekul organik yang teradsorpsi pada permukaan material 2D (SERS).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan teknologi filter ultra-rendah (Bab 5.B) dan aturan polarisasi (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan selisih $A_{1g}-E_{2g}^1$ pada sampel yang mengalami regangan/doping kuat tanpa memverifikasi mode antar-lapisan (C/LB).</p>
  </details>
  <details>
  <summary><h3>C. Material termoelektrik: mode 'rattling' dan penghambatan fonon akustik</h3></summary>
  <p><strong>Catatan:</strong> Deteksi mode optik lokal berenergi rendah (Einstein modes) dan pelunakan/pelebaran cabang akustik yang menekan konduktivitas termal kisi $\kappa_L$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan data VDOS dan dispersi INS untuk menjelaskan rendahnya $\kappa_L$ pada material termoelektrik berkinerja tinggi (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Skutterudite, clathrate, $\text{PbTe}$, dan $\text{SnSe}$; avoided crossing antara cabang LA dan mode optik lokal; pelebaran anharmonik ekstrem pada $Q$ tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_L = \frac{1}{3}\sum_{q,s} C_{q,s} v_{q,s}^2 \tau_{q,s}$ (model gas fonon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari puncak tajam non-dispersif pada peta INS $(Q,\omega)$ di bawah $10\,\text{meV}$ dan periksa apakah cabang akustik melengkung mendatar (penurunan kecepatan grup $v_g$) saat memotong mode tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\text{PbTe}$ dan skutterudite terisi, pengukuran INS menunjukkan cabang TO/lokal energi rendah yang melebar tajam saat suhu naik, menghasilkan waktu hidup fonon sangat pendek dan $\kappa_L &lt; 2\,\text{W/(m\,K)}$. Latihan: jelaskan dua mekanisme bagaimana mode optik rendah menurunkan $\kappa_L$.</p>
  <h4>Batas Cakupan</h4><p>Model gas fonon standar gagal saat waktu hidup sangat pendek (batas Ioffe-Regel) di mana transportasi termal difuson/koheren ikut berperan.</p>
  <h4>Keterkaitan</h4><p>Integrasi langsung antara INS dispersi (Bab 9–10), VDOS (Bab 11), dan anharmonisitas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rendahnya $\kappa_L$ semata-mata dari berat atom tinggi tanpa memeriksa bukti avoided crossing dan lebar garis anharmonik.</p>
  </details>
  <details>
  <summary><h3>D. Elektrolit padat baterai dan kristal perovskit halida</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan INS inkoheren/koheren dan Raman untuk memantau dinamika ion $\text{Li}^+$/$\text{Na}^+$, kekakuan kerangka, dan transisi fase perovskit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fitur fonon berenergi rendah dan pelebaran kuasi-elastis terhadap mobilitas ionik pada bahan penyimpanan energi (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Puncak vibrasi $\text{Li}^+$ dan kerangka sulfida/oksida; hamburan neutron kuasi-elastis (QENS) sebagai kelanjutan alami batas $\omega \approx 0$; ketidakstabilan dinamis kation organik perovskit.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FWHM}_{\text{QENS}}(Q) \propto D Q^2$ (difusi loncat sederhana pada $Q$ kecil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau perubahan VDOS terboboti neutron terhadap suhu di bawah dan di atas transisi fase superionik, serta uji pelebaran puncak elastis menggunakan resolusi tinggi TOF/backscattering.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada elektrolit padat berbasis $\text{Li}$, pelunakan mode kerangka anion (phonon softening) sering berkorelasi langsung dengan penurunan energi aktivasi difusi $\text{Li}^+$ menuju konduktivitas superionik. Latihan: mengapa neutron lebih peka terhadap getaran ion $\text{Li}^+$ dan proton daripada sinar-X?</p>
  <h4>Batas Cakupan</h4><p>Spektroskopi impedansi elektrokimia tidak dibahas secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan perluasan spektrum energi rendah dari fonon diskret menuju difusi kuasi-elastis (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pelebaran puncak elastis berasal dari resolusi instrumen tanpa membandingkannya dengan lebar vanadium standar.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan teknik komplementer untuk karakterisasi perangkat</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan praktik terbaik memilih Raman, BLS, atau INS dalam alur karakterisasi industri dan riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kombinasi pengujian spektroskopi fonon yang hemat biaya, cepat, dan memberikan bukti fisik paling tuntas (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Pemindaian cepat wafer (mikro-Raman); uji elastisitas film tipis tanpa merusak (BLS); verifikasi dinamika kisi menyeluruh (INS).</p>
  <h4>Definisi &amp; notasi</h4><p>Throughput, kedalaman sampling, resolusi energi, dan kebutuhan ukuran sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Raman untuk inspeksi lokal beresolusi sub-mikrometer ($&lt;1\,\mu\text{m}$), BLS untuk sifat elastik film/kristal pada $\text{GHz}$, dan ajukan waktu berkas INS hanya ketika data seluruh zona Brillouin atau mode tersembunyi optik benar-benar dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim pengembang MEMS mengombinasikan peta tegangan mikro-Raman (untuk melokalisasi titik rawan retak) dengan BLS (untuk mengkalibrasi modulus Young film tipis $\text{Si}_3\text{N}_4$). Latihan: susun strategi 3 tahap untuk mengarakterisasi lapisan baru semikonduktor tipis di atas kaca.</p>
  <h4>Batas Cakupan</h4><p>Analisis biaya layanan komersial atau akses fasilitas nasional bersifat tentatif dan bervariasi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi aplikasi material sebelum membahas batas metode dan instrumen pelengkap di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resolusi spasial saat mencoba memetakan antarmuka perangkat mikroskopis dengan INS yang membutuhkan kristal makroskopis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Batas Metode, Artefak Umum, dan Teknik Pelengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum keterbatasan fisik masing-masing metode spektroskopi fonon, mengatalogkan artefak eksperimental yang paling sering menyesatkan interpretasi, dan memperkenalkan teknik pelengkap utama.</p>
  <details>
  <summary><h3>A. Hamburan sinar-X tak elastis (IXS) sebagai pelengkap INS</h3></summary>
  <p><strong>Catatan:</strong> Kapan IXS berbasis sinkrotron beresolusi meV menggantikan INS untuk sampel mikroskopik atau penyerap neutron tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan trade-off resolusi energi, ukuran sampel, dan faktor bentuk atom antara IXS dan INS (Baroni et al., 2001; Squires, 2012).</p>
  <h4>Poin bahasan</h4><p>Ukuran berkas mikrometer untuk kristal $&lt;100\,\mu\text{m}$ atau sampel dalam DAC tekanan tinggi; penampang hamburan $\propto Z^2$ (dominan atom berat); ketiadaan batas kinematik neutron.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E_{\text{IXS}} \approx 1$–$3\,\text{meV}$ pada energi foton $\sim 17$–$25\,\text{keV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih IXS jika sampel hanya tersedia dalam ukuran puluhan mikrometer, berada di sel tekanan tinggi DAC, atau mengandung unsur absorben kuat seperti Sm, Gd, Cd, B alami.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada material superkonduktor berbasis besi atau oksida bertekanan $&gt;50\,\text{GPa}$, IXS berhasil memetakan dispersi fonon seluruh BZ dari kristal sub-milimeter yang mustahil diukur INS konvensional. Latihan: mengapa INS tetap lebih unggul daripada IXS untuk mempelajari hidrida logam atau material kaya hidrogen?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas secara rinci arsitektur monokromator backscattering kristal Si orde tinggi pada fasilitas sinkrotron.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta perbandingan metode dari Bab 1.E dan Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira IXS selalu dapat menggantikan INS untuk setiap jenis kristal, termasuk material kaya unsur ringan (H, Li) di dekat atom berat.</p>
  </details>
  <details>
  <summary><h3>B. Spektroskopi inframerah (IR/FTIR), EELS, dan komplementaritas simetri</h3></summary>
  <p><strong>Catatan:</strong> Sinergi mode aktif IR pada kristal sentrosimetris dan resolusi spasial nanometer dari Electron Energy Loss Spectroscopy (EELS).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan IR dan STEM-EELS untuk menangkap mode optik yang bisu atau terlarang Raman (Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Aturan eksklusi timbal balik (mode $u$ aktif IR vs. mode $g$ aktif Raman); resolusi spasial skala atom STEM-EELS; pemetaan polariton fonon permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Reflektivitas inframerah $R(\omega)$ dan parameter osilator Lorentz; resolusi EELS modern ($\sim 5$–$10\,\text{meV}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kristal sentrosimetris, gabungkan data Raman dan FTIR agar seluruh mode optik (kecuali mode bisu murni) teramati; gunakan STEM-EELS bila diperlukan resolusi spasial di bawah batas difraksi optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada oksida perovskit sentrosimetris, pita IR mengungkapkan mode polar TO/LO yang absen dari spektrum Raman, sementara EELS dalam mikroskop elektron mampu memetakan fonon antarmuka tunggal dengan resolusi nanometer. Latihan: mode jenis apa yang tetap tak terlihat baik di Raman maupun FTIR pada kristal sentrosimetris?</p>
  <h4>Batas Cakupan</h4><p>Fokus hanya pada komplementaritas fisis terhadap spektroskopi fonon; instrumen FTIR dan TEM tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali implikasi aturan eksklusi timbal balik dari Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencocokkan posisi puncak FTIR secara langsung ke puncak Raman pada kristal sentrosimetris dengan mengasumsikan keduanya mengukur mode yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Katalog artefak eksperimental Raman dan cara mendeteksikannya</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa artefak paling lazim: garis plasma laser, puncak kosmik, fluoresensi pengotor, pemanasan lokal, dan kebocoran polarisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring artefak instrumen sebelum melakukan interpretasi fisika atau pelaporan puncak baru (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Garis plasma $\text{Ar}^+$/He-Ne (hilang saat filter bandpass dipasang); puncak kosmik sempit (1–2 piksel); garis rotasi udara ($\text{O}_2, \text{N}_2$ pada daya tinggi); puncak substrat Si ($520{,}5\,\text{cm}^{-1}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar piksel vs. resolusi spektral; uji pemindaian ganda (2 akumulasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tampak puncak tajam baru: (1) ulangi akumulasi untuk menguji apakah itu sinar kosmik; (2) ubah panjang gelombang laser—puncak Raman sejati memiliki pergeseran $\text{cm}^{-1}$ tetap sedangkan fluoresensi bergeser posisi; (3) geser fokus ke luar sampel untuk menguji garis udara/substrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis emisi plasma He-Ne pada pergeseran $\sim 500$–$1200\,\text{cm}^{-1}$ sering menyerupai mode fonon tajam jika filter plasma laser tidak terpasang. Latihan: rancang uji 2 menit untuk memastikan suatu puncak baru di $850\,\text{cm}^{-1}$ bukan berasal dari fluoresensi atau substrat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup artefak pada spektroskopi Raman biologis/cairan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi manajemen mutu data Raman dari Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan puncak sempit 1 piksel sebagai 'mode fonon baru yang luar biasa tajam' tanpa mengonfirmasi keberadaannya pada akuisisi ulang.</p>
  </details>
  <details>
  <summary><h3>D. Katalog artefak INS dan BLS beserta protokol verifikasi silang</h3></summary>
  <p><strong>Catatan:</strong> Masalah khas neutron (spurion, harmonik, puncak wadah Al) dan BLS (pantulan berulang cermin, ghost peaks, kebocoran garis elastis).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan daftar periksa verifikasi independen terhadap puncak mencurigakan pada data INS maupun BLS (Squires, 2012; Sandercock, 1982).</p>
  <h4>Poin bahasan</h4><p>INS: uji ubah $E_f$, uji wadah kosong, simulasi jalur Bragg Currat-Axe; BLS: ubah jarak cermin $\text{FSR}$ (puncak sejati tetap di $\text{GHz}$ yang sama, ghost orde bergeser).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji invariansi $\Delta E$ (INS) dan $\Delta\nu$ (BLS) terhadap perubahan parameter instrumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada INS, pindahkan ke zona Brillouin ekuivalen atau geser $E_f$; pada BLS, ubah $\text{FSR}$ sebesar $20\%$ lalu amati apakah posisi puncak tetap konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada interferometer TFP, ketidaksejajaran kecil cermin kedua menghasilkan puncak bayangan (ghost peak) tepat di posisi tetap relatif terhadap $\text{FSR}$—segera terdeteksi saat $\text{FSR}$ diubah. Latihan: bedakan bagaimana cara kerja uji ubah $E_f$ pada TAS terhadap uji ubah $\text{FSR}$ pada BLS.</p>
  <h4>Batas Cakupan</h4><p>Prosedur perbaikan perangkat keras optik atau mekanis di luar cakupan teks.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan kendali mutu praktis bagi Bab 9–13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerbitkan fitur lemah pada spektrum BLS tanpa menguji apakah pergeseran frekuensinya tetap invarian saat jarak cermin diubah.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa ketidakpastian dan pelaporan ilmiah terstandar</h3></summary>
  <p><strong>Catatan:</strong> Aturan pelaporan lengkap parameter pengukuran, galat kalibrasi, serta model pencocokan agar data dapat dibandingkan lintas laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap angka frekuensi, kecepatan bunyi, waktu hidup, dan energi fonon disajikan bersama estimasi ketidakpastian yang transparan (Cardona &amp; Güntherodt, 1982).</p>
  <h4>Poin bahasan</h4><p>Pelaporan posisi puncak ($\tilde{\nu}_0 \pm u$), FWHM intrinsik setelah de-konvolusi, kondisi suhu/tekanan, daya laser/fluks, konfigurasi Porto/UB, serta rujukan kalibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian gabungan $u_c = \sqrt{u_{\text{stat}}^2 + u_{\text{kal}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan ketidakpastian fitting statistik dengan ketidakpastian kalibrasi standar (Ne/Ar, vanadium, rubi), lalu bulatkan angka signifikan secara konsisten sesuai besar galat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika posisi puncak Raman dari fitting adalah $520{,}52 \pm 0{,}04\,\text{cm}^{-1}$ dan galat kalibrasi lampu Ne adalah $\pm 0{,}20\,\text{cm}^{-1}$, ketidakpastian gabungan sebesar $u_c = 0{,}20\,\text{cm}^{-1}$, sehingga cukup dilaporkan $520{,}5 \pm 0{,}2\,\text{cm}^{-1}$. Latihan: evaluasi kelayakan pelaporan 4 angka desimal pada kecepatan bunyi BLS bila galat sudut hamburan sebesar $\pm 1^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan metrologi formal ISO GUM penuh; hanya prinsip pelaporan fisika zat padat.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar pengutipan data sebelum bab penutup sintesis (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan posisi puncak hingga $0{,}001\,\text{cm}^{-1}$ padahal kalibrasi absolut spektrometer hanya terjamin pada $\pm 0{,}5\,\text{cm}^{-1}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Strategis dan Studi Kasus Komprehensif Lintas Spektroskopi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh metode—Raman, INS (TAS/TOF/VDOS), BLS, dan DFPT—melalui tiga studi kasus kristal nyata dan kerangka kerja sistematis untuk merancang eksperimen dinamika kisi dari awal.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Silikon dan intan sebagai standar emas kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi lengkap konsistensi parameter fonon Si dan intan di seluruh metode Raman, Brillouin, INS, dan DFPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kesesuaian silang energi optik $\Gamma$, rasio Stokes/anti-Stokes, waktu hidup, dan kecepatan akustik pada dua kristal standar (Kittel, 2005; Yu &amp; Cardona, 2010).</p>
  <h4>Poin bahasan</h4><p>Si ($520{,}5\,\text{cm}^{-1}$, $64{,}53\,\text{meV}$, $15{,}60\,\text{THz}$, $\tau=1{,}52\,\text{ps}$); intan ($1332\,\text{cm}^{-1}$, $165{,}15\,\text{meV}$, $39{,}93\,\text{THz}$); perbandingan $I_{\text{AS}}/I_S$ di $300\,\text{K}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel tolok ukur lintas teknik untuk Si dan intan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu lembar referensi standar ini untuk menguji keselarasan alat baru: cek puncak Raman Si, cek rasio $I_{\text{AS}}/I_S$ setelah koreksi detektor, lalu cek kemiringan LA $[100]$ terhadap kecepatan bunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu ruang ($300\,\text{K}$, $\lambda_L=514{,}5\,\text{nm}$), rasio $I_{\text{AS}}/I_S$ teoritis Si sebesar $0{,}1021$ sedangkan intan hanya $0{,}00291$ akibat energi fonon yang $2{,}56$ kali lebih tinggi. Latihan: gunakan data ini untuk menghitung apakah laser $514{,}5\,\text{nm}$ cocok mengukur anti-Stokes intan pada $100\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan pada kristal tunggal murni bebas regangan dan bebas cacat.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kembali seluruh angka patokan yang muncul sepanjang Bab 1–16.</p>
  <h4>Kesalahan umum</h4><p>Memakai sampel Si tidak diketahui tingkat dopingnya (mis. tipe-$p$ berat yang menunjukkan pergeseran Fano) sebagai kalibrasi standar.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Semikonduktor polar GaAs — pemisahan LO-TO hingga dispersi penuh</h3></summary>
  <p><strong>Catatan:</strong> Integrasi aturan seleksi Porto ($T_d$), interaksi Fröhlich resonan, elasto-optik BLS, dan dispersi neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis seluruh spektrum vibrasi GaAs dari skala $\text{GHz}$ hingga $\text{THz}$ sebagai model prototipe semikonduktor III-V (Yu &amp; Cardona, 2010; Brockhouse, 1995).</p>
  <h4>Poin bahasan</h4><p>Pemisahan LO ($292{,}0\,\text{cm}^{-1}$) vs. TO ($268{,}6\,\text{cm}^{-1}$) di $\Gamma$; Brillouin balik $63{,}13\,\text{GHz}$ ($n=3{,}55$, $v_L=4730\,\text{m/s}$); konstanta elastik $C_{11}=118{,}9\,\text{GPa}$; peta INS penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum LST $\omega_{\text{LO}}^2/\omega_{\text{TO}}^2 = \varepsilon_0/\varepsilon_\infty$; persamaan Christoffel kubik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bagaimana Raman mengukur puncak optik polar dan batas zona dua fonon, BLS mengunci kecepatan bunyi dan $C_{ij}$ di $q\to 0$, sementara INS menghubungkan keduanya melintasi seluruh zona Brillouin.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga metode berpadu sempurna dalam satu peta dispersi DFPT tunggal untuk GaAs dengan koreksi non-analitik muatan Born $Z^*$. Latihan: prediksi pergeseran Brillouin GaAs jika laser diubah dari $532\,\text{nm}$ ke $632{,}8\,\text{nm}$ (asumsikan $n=3{,}86$ di $632{,}8\,\text{nm}$).</p>
  <h4>Batas Cakupan</h4><p>Efek plasmon-LO phonon coupling pada GaAs terdoping berat dibahas hanya sebagai catatan singkat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori polar Bab 2.E, seleksi Bab 4, BLS Bab 12–13, dan INS Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis kristal III-V polar menggunakan asumsi kristal nonpolar sehingga gagal memprediksi kemunculan mode LO terpisah dari TO.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Oksida kompleks / termoelektrik — sinergi serbuk dan DFPT</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan multi-teknik pada material baru ketika kristal tunggal besar sulit ditumbuhkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur investigasi lengkap dari sampel serbuk sintesis awal menuju pemahaman mekanisme termal dan elastik (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Pengukuran Raman mikroskopis + analisis situs Wyckoff; pengukuran GDOS serbuk pada TOF; pemodelan DFPT berbobot neutron; validasi $C_V(T)$ terhadap kalorimetri.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_{\text{nw}}(\omega)$, $C_V(T)$, dan daftar mode Raman teridentifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan identifikasi fase dengan Raman dan XRD, ekstrak VDOS pada TOF serbuk (dengan iterasi pengurangan multifonon), bandingkan dengan PDOS berbobot DFPT, lalu integrasikan $C_V(T)$ sebagai uji konsistensi termodinamika.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinergi ini mengungkap peran mode optik rendah terlokalisasi tanpa memerlukan kristal tunggal ukuran sentimeter kubik. Latihan: identifikasi satu pertanyaan fisika yang tetap tidak terjawab jika hanya data Raman dan GDOS serbuk yang tersedia.</p>
  <h4>Batas Cakupan</h4><p>Menyatakan keterbatasan bahwa arah propagasi cabang akustik tetap memerlukan kristal tunggal untuk INS atau IXS.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 3.D, Bab 11, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan anisotropi konduktivitas termal hanya dari data VDOS serbuk yang telah dirata-ratakan secara orientasi.</p>
  </details>
  <details>
  <summary><h3>D. Pohon keputusan perancangan eksperimen spektroskopi fonon</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis langkah demi langkah untuk memilih teknik, instrumen, konfigurasi polarisasi/suhu, dan strategi pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pohon keputusan terstruktur saat menghadapi persoalan penelitian fonon baru di laboratorium (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Pertanyaan kunci: (1) rentang energi ($\text{GHz}$ vs. $\text{meV}$); (2) jangkauan $q$ ($\Gamma$ vs. seluruh BZ); (3) ukuran/transparansi sampel; (4) kendala absorpsi/fluoresensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Alur keputusan berjenjang empat tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jawab keempat pertanyaan kunci secara berurutan untuk menetapkan teknik primer, teknik validasi silang, metode kalibrasi wajib, serta kebutuhan perhitungan DFPT.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur konstanta elastik film tipis $200\,\text{nm}$ transparan, pohon keputusan langsung mengarahkan ke BLS sudut jamak; untuk mengukur tegangan lokal $1\,\mu\text{m}$ wafer Si, diarahkan ke mikro-Raman konfokal. Latihan: gunakan pohon keputusan untuk merancang protokol eksperimen bagi kristal magnetik baru berukuran $50\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Bersifat heuristik fisik; akses aktual ke fasilitas sinkrotron atau reaktor neutron bergantung pada mekanisme proposal.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai rangkuman operasional bagi seluruh 17 bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih teknik yang paling populer atau tersedia di laboratorium tanpa memastikan kecocokan rentang $q$ dan resolusi energi terhadap hipotesis riset.</p>
  </details>
  <details>
  <summary><h3>E. Arah perkembangan terkini dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Tinjauan ringkas tren masa depan: spektroskopi fonon ultra-cepat terpicu waktu, Raman/EELS resolusi nanometer, dan optimasi DFPT berbantuan kecerdasan buatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali posisi spektroskopi fonon klasik dalam lanskap riset fisika material modern tanpa melampaui batas cakupan buku (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Perkembangan pemetaan fonon berkecepatan tinggi; peningkatan resolusi energi IXS/EELS ($&lt;5\,\text{meV}$); integrasi *machine learning interatomic potentials* (MLIP) untuk fonon anharmonik suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensi antarmuka antara spektroskopi eksperimen dan simulasi skala besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti perkembangan resolusi instrumen dengan tetap berpegang pada prinsip dasar konservasi energi-momentum, aturan seleksi simetri, dan validasi silang bebas artefak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi potensial antar-atom berbasis pembelajaran mesin dan data INS/Raman memungkinkan perhitungan pelebaran anharmonik material kompleks 100 kali lebih cepat daripada DFT konvensional. Latihan: pilih satu keterbatasan klasik yang dibahas di Bab 17 dan jelaskan bagaimana teknologi instrumen masa depan mulai mengatasinya.</p>
  <h4>Batas Cakupan</h4><p>Pengantar tingkat konseptual; tidak membahas detail arsitektur perangkat lunak AI atau instrumen optik pulsa femtodetik.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 14 dan menyambungkannya dengan kajian lanjutan transpor termal atau fisika zat padat terapan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi MLIP/DFPT mutakhir mampu menggantikan kebutuhan verifikasi eksperimen spektroskopi fonon sepenuhnya.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Ashcroft, N. W., &amp; Mermin, N. D. (1976). <em>Solid State Physics</em>. Holt, Rinehart and Winston. ISBN 0-03-083993-9.</li>
  <li>Baroni, S., de Gironcoli, S., Dal Corso, A., &amp; Giannozzi, P. (2001). Phonons and related crystal properties from density-functional perturbation theory. <em>Reviews of Modern Physics</em>, 73(2), 515–562. https://doi.org/10.1103/RevModPhys.73.515</li>
  <li>Brockhouse, B. N. (1995). Slow neutron spectroscopy and the grand atlas of the physical world. <em>Reviews of Modern Physics</em>, 67(4), 735–751. https://doi.org/10.1103/RevModPhys.67.735</li>
  <li>Cardona, M., &amp; Güntherodt, G. (Eds.). (1982). <em>Light Scattering in Solids II: Basic Concepts and Instrumentation</em> (Topics in Applied Physics, Vol. 50). Springer. ISBN 978-3-540-11380-5.</li>
  <li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
  <li>Loudon, R. (1964). The Raman effect in crystals. <em>Advances in Physics</em>, 13(52), 423–482. https://doi.org/10.1080/00018736400101051</li>
  <li>Sandercock, J. R. (1982). Trends in Brillouin scattering: Studies of opaque materials, supported films, and central modes. Dalam M. Cardona &amp; G. Güntherodt (Eds.), <em>Light Scattering in Solids III</em> (hlm. 173–206). Springer. ISBN 978-3-540-11513-7.</li>
  <li>Squires, G. L. (2012). <em>Introduction to the Theory of Thermal Neutron Scattering</em> (3rd ed.). Cambridge University Press. ISBN 978-1-107-64406-9.</li>
  <li>Yu, P. Y., &amp; Cardona, M. (2010). <em>Fundamentals of Semiconductors: Physics and Materials Properties</em> (4th ed.). Springer. ISBN 978-3-642-00709-5. https://doi.org/10.1007/978-3-642-00710-1</li>
</ul>
</details>
