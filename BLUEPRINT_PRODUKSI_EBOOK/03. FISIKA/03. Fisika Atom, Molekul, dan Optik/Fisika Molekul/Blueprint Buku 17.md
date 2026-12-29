<h1>Molekul di Medan: Zeeman Molekul dan Spektroskopi Elektron Spin</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA — Cabang 03. Fisika Atom, Molekul, dan Optik — Rumpun Fisika Molekul — Buku 17.</p>
<p><strong>Batas Cakupan:</strong> Tunalaras molekul paramagnetik dalam medan magnet eksternal; pembelahan tingkat energi Zeeman molekul; faktor g dan interaksi hiperhalus isotropik/anisotropik; dasar spektroskopi resonansi spin elektron (ESR/EPR) untuk radikal bebas. TIDAK membahas detail instrumen spektrometer ESR (dibahas di cabang Spektroskopi) dan tidak membahas pembentukan molekul ultradingin (Buku 16).</p>

<p><strong>Pustaka Acuan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Banwell, C. N., &amp; McCash, E. M. (1994). <em>Fundamentals of Molecular Spectroscopy</em> (4th ed.). McGraw-Hill Education, ISBN <code>978-0-07-707976-5</code>.</li>
  <li><strong>[S2]</strong> Haken, H., &amp; Wolf, H. C. (1995). <em>Molecular Physics and Elements of Quantum Chemistry</em>. Springer Berlin Heidelberg, ISBN <code>978-3-662-03077-6</code>.</li>
</ul>

<details>
<summary><h2>Bab 1: Molekul Paramagnetik dan Peta Spektroskopi Spin</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memetakan perbedaan molekul diamagnetik vs paramagnetik serta posisi efek Zeeman molekul dan ESR/EPR dalam rumpun Fisika Molekul.</p>
  <details>
  <summary><h3>A. Diamagnetisme vs Paramagnetisme pada Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan suatu molekul memiliki momen magnetik permanen akibat elektron tak berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan molekul contoh (N2, O2, NO, radikal CH3) berdasarkan jumlah elektron tak berpasangan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Spin total $S$; momen magnetik spin $\mu_s=-g_e\mu_B\mathbf{S}/\hbar$; kerentanan magnetik $\chi$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mu_{\text{eff}}=\mu_B\sqrt{4S(S+1)}$ (pendekatan <em>spin-only</em>) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan konfigurasi orbital molekul (MO) untuk menghitung jumlah elektron tak berpasangan $n=2S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: molekul O$_2$ memiliki 2 elektron tak berpasangan ($S=1$), sehingga $\mu_{\text{eff}}=\mu_B\sqrt{8}\approx 2{,}83\ \mu_B$ (paramagnetik) [S2]. Latihan: hitung $\mu_{\text{eff}}$ untuk radikal NO ($S=1/2$) (jawaban: $\sqrt{3}\approx 1{,}73\ \mu_B$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kontribusi gerak orbital ($L$) ditambahkan pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh pembahasan Zeeman dan ESR Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira O$_2$ bersifat diamagnetik karena memiliki jumlah elektron genap (16).</p>
  </details>
  <details>
  <summary><h3>B. Magneton Bohr dan Skala Energi Zeeman</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besarnya pemisahan energi magnetik pada medan laboratorium standar 0,3 T–1,5 T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi $\mu_B B$ ke satuan GHz, $\text{cm}^{-1}$, eV, dan Kelvin [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Magneton Bohr $\mu_B=9{,}274\times 10^{-24}$ J/T; faktor $g_e=2{,}002319$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E=g_e\mu_B B\approx (28{,}02\ \text{GHz/T})\,B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan $B$ (Tesla) dengan $28{,}02$ GHz/T untuk cepat mendapat frekuensi resonansi ESR pita X/Q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada medan $B=0{,}34$ T (3400 G), pemisahan energi adalah $\Delta E/h\approx 9{,}53$ GHz ($\approx 0{,}318\ \text{cm}^{-1}$, pita X) [S1]. Latihan: hitung $\Delta E/h$ pada $B=1{,}2$ T (jawaban: $\approx 33{,}6$ GHz, pita Q).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan $g=g_e$ elektron bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di hampir semua contoh Bab 2–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan Gauss dan Tesla (1 T = $10^4$ G) tanpa konversi.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Skala ESR dengan NMR dan Spektroskopi Optik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan frekuensi resonansi ESR ($\sim$ GHz) terhadap NMR ($\sim$ MHz) dan transisi elektronik ($\sim$ PHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio $\gamma_e/\gamma_p\approx 658$ untuk medan magnet yang sama [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Magneton inti $\mu_N=\mu_B/1836$; rasio Boltzmann populasi tingkat atas–bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{N_\uparrow}{N_\downarrow}=\exp\left(-\frac{g\mu_B B}{k_B T}\right)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih energi $g\mu_B B$ terhadap energi termal $k_B T$ pada 300 K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $B=0{,}34$ T dan $T=300$ K, $h\\nu/(k_B T)\\approx 1{,}52\\times 10^{-3}$, sehingga kelebihan populasi sekitar $0{,}15\\%$ (jauh lebih besar dari NMR) [S1]. Latihan: berapa rasio kelebihan populasi pada suhu 4,2 K? (jawaban: $\\approx 10{,}3\\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan konseptual, bukan pembahasan mendalam NMR.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keunggulan sensitivitas ESR atas NMR.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap elektron dan proton beresonansi pada frekuensi yang sama di medan magnet identik.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip Dasar Resonansi Spin Elektron (ESR/EPR)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat resonansi ketika foton gelombang mikro diserap untuk membalik orientasi spin elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung medan resonansi $B_{\text{res}}$ untuk frekuensi gelombang mikro tetap $\nu$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan seleksi $\Delta m_s=\pm 1$; konfigurasi medan statis $\mathbf{B}_0\perp\mathbf{B}_1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{res}}=\frac{h\nu}{g\mu_B}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan frekuensi sumber tetap (mis. $9{,}5$ GHz) dan faktor $g$ sampel untuk menghitung posisi garis resonansi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal bebas dengan $g=2{,}0036$ di pita X ($\\nu=9{,}500$ GHz) beresonansi di $B_{\\text{res}}=0{,}3389$ T ($3389$ G) [S1]. Latihan: bila $g$ naik menjadi $2{,}100$, apakah $B_{\\text{res}}$ naik atau turun? (jawaban: turun menjadi $0{,}3233$ T).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain klystron, jembatan gelombang mikro, atau rongga fisik (cabang Spektroskopi).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi Bab 7–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan medan gelombang mikro $\mathbf{B}_1$ sejajar $\mathbf{B}_0$ sehingga transisi $\Delta m_s=\pm 1$ tidak terpicu.</p>
  </details>
  <details>
  <summary><h3>E. Radikal Bebas sebagai Sistem Uji Utama</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan contoh radikal organik (metil, DPPH, nitroksida) dan ion logam transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi pusat elektron tak berpasangan dari rumus struktur radikal [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Radikal stabil (DPPH, TEMPO) vs radikal transien; delokalisasi spin pada cincin aromatik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan spin lokal: $\rho_i$ dengan $\sum_i \rho_i=1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung perkiraan jumlah garis hiperhalus dasar dari aturan $2nI+1$ untuk proton ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal metil $\cdot\text{CH}_3$ memiliki 3 proton ekuivalen ($I=1/2$) sehingga menghasilkan $2(3)(1/2)+1=4$ garis (kuartet $1:3:3:1$) [S2]. Latihan: berapa garis hiperhalus untuk radikal anion benzena $\text{C}_6\text{H}_6^{\bullet-}$ (6 proton ekuivalen)? (jawaban: 7 garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Mekanisme sintesis kimia radikal berada di bidang 07 KIMIA.</p>
  <h4>Keterkaitan</h4>
  <p>Siap diperdalam di Bab 5–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh radikal bebas selalu berumur milidetik dan tidak bisa dipakai sebagai standar kalibrasi (seperti DPPH).</p>
  </details>
  <details>
  <summary><h3>F. Batas Cakupan Buku 17 terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara fisika Zeeman/ESR radikal bebas (Buku 17) dan instrumen spektrometer (cabang Spektroskopi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai cakupan topik yang termasuk Buku 17 vs buku tetangga [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Termasuk: efek Zeeman molekul, faktor $g$, hiperhalus, ESR dasar, dinamika relaksasi; dikecualikan: perangkat keras rongga ESR dan pendinginan molekul ultradingin (Buku 16).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta batas: Buku 16 (ultradingin) $\to$ Buku 17 (Zeeman/ESR) $\to$ cabang Spektroskopi (instrumen) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap contoh di Bab 2–17 berfokus pada fisika tingkat energi dan interpretasi spektrum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perhitungan posisi garis hiperhalus radikal metil masuk Buku 17; kalibrasi sirkulator gelombang mikro masuk cabang Spektroskopi [S1]. Latihan: apakah tunalaras molekul NO dalam medan magnet masuk Buku 17? (jawaban: ya, inti Bab 3–4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi NMR resolusi tinggi atau MRI medis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas rumpun Fisika Molekul.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan bab perancangan klystron atau magnet superkonduktor penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Momentum Sudut Elektron dan Spin dalam Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penyusunan momentum sudut orbital, spin, dan rotasi inti pada molekul diatomik serta kopling Hund.</p>
  <details>
  <summary><h3>A. Proyeksi Momentum Sudut pada Sumbu Inti</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan angka kuantum $\Lambda$, $\Sigma$, dan $\Omega=\Lambda+\Sigma$ pada molekul diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan simbol suku molekul $^{2S+1}\Lambda_\Omega$ (mis. $^2\Pi_{1/2}$, $^2\Pi_{3/2}$, $^3\Sigma_g^-$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Simetri silinder $D_{\infty h}/C_{\infty v}$; $\Lambda=0,1,2$ ($\Sigma,\Pi,\Delta$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Omega=|\Lambda+\Sigma|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $\Lambda$ dari jumlah proyeksi orbital, $S$ dari spin total, lalu gabungkan untuk daftar nilai $\Omega$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal NO memiliki satu elektron pada orbital $\pi^*$ ($\\Lambda=1, S=1/2$), melahirkan dua subtingkat spin-orbit $^2\Pi_{1/2}$ dan $^2\Pi_{3/2}$ [S2]. Latihan: sebutkan semua nilai $\Omega$ untuk suku $^3\Delta$ ($\Lambda=2, S=1$) (jawaban: $\Omega=1,2,3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Molekul poliatomik non-linear memakai simetri grup titik (tanpa $\Lambda$ baik).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar efek Zeeman molekul di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai huruf kapital atom ($S,P,D$) alih-alih huruf Yunani ($\Sigma,\Pi,\Delta$) untuk simbol molekul.</p>
  </details>
  <details>
  <summary><h3>B. Kopling Spin-Orbit dan Pembelahan Halus Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pemisahan energi antara subtingkat $^2\Pi_{1/2}$ dan $^2\Pi_{3/2}$ akibat konstanta spin-orbit $A$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan energi $E_{\text{SO}}=A\Lambda\Sigma$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta spin-orbit $A$ ($\text{cm}^{-1}$); urutan reguler ($A>0$) vs terbalik ($A<0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_{\text{SO}}=A\Lambda\Sigma$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih energi antara $\Sigma=+1/2$ dan $\Sigma=-1/2$ untuk $\Lambda\ge 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada radikal NO ($A\\approx +123\ \text{cm}^{-1}$, $\Lambda=1$), pemisahan $^2\Pi_{3/2}-{}^2\Pi_{1/2}$ adalah tepat $A=123\ \text{cm}^{-1}$ ($\approx 3{,}69$ THz) [S2]. Latihan: pada radikal OH ($A\approx -139\ \text{cm}^{-1}$), subtingkat mana yang berenergi lebih rendah? (jawaban: $^2\Pi_{3/2}$, karena $A<0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Model orde satu tanpa gangguan antar-keadaan elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa $^2\Pi_{1/2}$ memiliki momen magnetik kecil di Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua keadaan $\Pi$ berenergi terendah adalah $\Omega=1/2$.</p>
  </details>
  <details>
  <summary><h3>C. Kasus Kopling Hund (a) dan (b)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua rezim utama penyusunan momentum sudut pada molekul diatomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah molekul berada di kasus Hund (a) ($|A\Lambda|\gg B J$) atau Hund (b) ($|A\Lambda|\ll B J$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Angka kuantum baik $(J,\Omega,M_J)$ pada kasus (a) vs $(N,J,M_J)$ pada kasus (b).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio pembanding: $\frac{|A\Lambda|}{B J}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio spin-orbit terhadap jarak rotasi untuk menentukan basis eigen yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada NO suhu ruang ($A=123\ \text{cm}^{-1}$, $B=1{,}70\ \text{cm}^{-1}$), pada $J=3/2$ rasio $A/(BJ)=48\gg 1$ (jelas kasus Hund a) [S2]. Latihan: pada molekul $^2\Sigma$ ($\Lambda=0$), kasus Hund mana yang berlaku? (jawaban: kasus Hund b).</p>
  <h4>Batas Cakupan</h4>
  <p>Keadaan antara (a)–(b) memerlukan diagonalisasi matriks $2\times 2$.</p>
  <h4>Keterkaitan</h4>
  <p>Kunci perhitungan faktor $g_J$ di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $g_J$ kasus (a) pada molekul $^2\Sigma$ yang sebenarnya kasus (b).</p>
  </details>
  <details>
  <summary><h3>D. Pembelahan Lambda-Doubling</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung pemisahan halus paritas ($+$ vs $-$) akibat interaksi rotasi dengan keadaan $\Sigma$ jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana setiap tingkat $J$ keadaan $\Pi$ terpecah menjadi dua komponen berparitas berlawanan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Transisi dipol listrik $\Delta J=0, +\leftrightarrow -$; orde MHz–GHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $^2\Pi_{1/2}$: $\Delta E_\Lambda\propto p(J+1/2)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa aturan seleksi paritas saat menggabungkan $\Lambda$-doubling dengan efek Zeeman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisi $\Lambda$-doubling radikal OH pada $J=3/2$ berada di $1{,}665$ dan $1{,}667$ GHz (sinyal astronomi terkenal!) [S2]. Latihan: mengapa transisi tersebut diizinkan secara dipol listrik? (jawaban: karena menghubungkan dua keadaan berparitas berlawanan).</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi perturbasi orde dua penuh tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Muncul kembali pada spektrum rotasi–Zeeman Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan $\Lambda$-doubling saat menganalisis spektrum gelombang mikro NO/OH.</p>
  </details>
  <details>
  <summary><h3>E. Efek Pauli dan Simetri Spin Inti</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pengaruh nuklei identik terhadap bobot statistik tingkat rotasi molekul homonuklir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tingkat rotasi yang hilang pada $^{16}\text{O}_2$ ($I=0$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Boson ($I$ bulat) vs fermion ($I$ setengah bulat); orto vs para.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $^{16}\text{O}_2$ ($^3\Sigma_g^-, I=0$): hanya $N$ ganjil ($1,3,5,\dots$) yang diizinkan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan simetri elektronik, vibrasi, rotasi, dan spin inti untuk menguji total simetri fungsi gelombang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $^{16}\text{O}_2$, tidak ada tingkat rotasi $N=0$ sehingga keadaan dasar sebenarnya berada di $N=1$ [S2]. Latihan: pada gas hidrogen H$_2$ ($I=1/2$), berapa rasio bobot statistik spin orto terhadap para? (jawaban: $3:1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Molekul heteronuklir tidak memiliki larangan simetri pertukaran inti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan tidak adanya garis tertentu di spektrum O$_2$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan garis $N=0\to 1$ muncul pada spektrum ESR gas $^{16}\text{O}_2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Efek Zeeman Molekul pada Keadaan Elektronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan pergeseran energi molekul paramagnetik di dalam medan magnet statis untuk kasus Hund (a) dan (b).</p>
  <details>
  <summary><h3>A. Hamiltonian Zeeman Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan interaksi medan magnet $\mathbf{B}$ dengan momentum sudut orbital $\mathbf{L}$, spin $\mathbf{S}$, dan rotasi inti $\mathbf{R}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan orde besar kontribusi elektronik ($\mu_B$) vs rotasi ($\mu_N$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor $g_L\approx 1$, $g_e\approx 2{,}0023$, dan faktor rotasi kecil $g_r\sim 10^{-3}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$H_Z=\mu_B(g_L L_z+g_e S_z)B_z-g_r\mu_N R_z B_z$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Abaikan suku rotasi $\mu_N$ untuk estimasi pertama pemisahan GHz, namun pertahankan untuk presisi kHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $B=1$ T, suku elektronik $\mu_B B/h\approx 14{,}0$ GHz sedangkan suku rotasi $\sim g_r\mu_N B/h\approx 10$ kHz (tiga orde lebih kecil) [S2]. Latihan: berapa faktor rasio $\mu_B/\mu_N$? (jawaban: $1836$).</p>
  <h4>Batas Cakupan</h4>
  <p>Suku diamagnetik kuadratik $\propto B^2$ diabaikan di medan $<1$ T.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan rumus $g_J$ Bab 3.B dan 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap momen magnetik rotasi molekul sama besar dengan momen magnetik spin elektron.</p>
  </details>
  <details>
  <summary><h3>B. Faktor gLande Molekul pada Kasus Hund (a)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran Zeeman linear $\Delta E=g_J\mu_B M_J B$ pada molekul ber-spin-orbit kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mengapa $^2\Pi_{1/2}$ hampir non-magnetik ($g_J\approx 0$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Proyeksi $(\Lambda+2\Sigma)\Omega/[J(J+1)]$; pembatalan orbital–spin pada $^2\Pi_{1/2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_J=\frac{(\Lambda+g_e\Sigma)\Omega}{J(J+1)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\Lambda,\Sigma,\Omega,J$ ke rumus Hund (a) dengan $g_e\approx 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk NO ($^2\Pi_{1/2}, \Lambda=1, \Sigma=-1/2$), $\Lambda+2\Sigma=1-1=0$ sehingga $g_J\approx 0$ (sangat lemah!) [S2]. Latihan: hitung $g_J$ untuk NO $^2\Pi_{3/2}$ di $J=3/2$ ($\Lambda=1,\Sigma=+1/2,\Omega=3/2$) (jawaban: $(2)(1{,}5)/(1{,}5\times 2{,}5)=0{,}80$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pencampuran non-adiabatik memberi nilai residu kecil $g_J\approx 0{,}002$ pada $^2\Pi_{1/2}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa spektrum ESR gas NO didominasi subtingkat $^2\Pi_{3/2}$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka semua keadaan bermultiplitas ganda $^2\Pi$ memiliki faktor $g\approx 2$.</p>
  </details>
  <details>
  <summary><h3>C. Efek Zeeman pada Kasus Hund (b) dan Transisi Paschen–Back</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pembelahan energi untuk radikal $^2\Sigma$ ketika medan magnet mengalahkan kopling spin-rotasi $\gamma\mathbf{N}\cdot\mathbf{S}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rezim medan lemah ($\mu_B B\ll\gamma N$) dan kuat ($\mu_B B\gg\gamma N$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Kopling spin-rotasi $\gamma$; pemutusan kopling $\mathbf{N}$ dan $\mathbf{S}$ di medan kuat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Medan lemah: $g_J=\pm\frac{g_e}{2N+1}$; medan kuat: $\Delta E\approx g_e\mu_B m_s B$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\mu_B B$ dengan $\gamma N$ untuk memilih apakah $J$ atau $m_s$ yang menjadi angka kuantum baik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal $^2\Sigma$ dengan $\gamma=100$ MHz pada $B=0{,}34$ T ($\mu_B B/h\approx 4{,}76$ GHz $\gg 100$ MHz) berada jauh di rezim Paschen–Back sehingga $m_s=\pm 1/2$ adalah angka kuantum baik [S2]. Latihan: hitung $g_J$ medan lemah untuk $N=1, J=3/2$ (jawaban: $+2/3\approx 0{,}67$).</p>
  <h4>Batas Cakupan</h4>
  <p>Diagonalisasi matriks $2\times 2$ diperlukan di rezim peralihan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa spektrum ESR banyak radikal memiliki $g\approx 2{,}00$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $g_J$ medan lemah di dalam spektrometer pita X standar.</p>
  </details>
  <details>
  <summary><h3>D. Efek Zeeman Kuadratik dan Percampuran Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan pergeseran orde dua $\propto B^2$ yang muncul dari pencampuran subtingkat rotasi tetangga $J$ dan $J\pm 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung orde besar pergeseran kuadratik $\Delta E^{(2)}=|\langle J'|H_Z|J\rangle|^2/(E_J-E_{J'})$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Energi celah rotasi $2B(J+1)$; pergeseran pusat garis pada medan tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E^{(2)}\approx\frac{(\mu_B B)^2}{\Delta E_{\text{rot}}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kuadrat energi Zeeman dengan selisih energi tingkat rotasi terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila $\mu_B B/h=5$ GHz dan $\Delta E_{\text{rot}}/h=100$ GHz, maka pergeseran orde dua $\Delta E^{(2)}/h\approx 25/100=250$ MHz [S2]. Latihan: jika medan magnet digandakan menjadi 2 kali lipat, berapa kali lipat pergeseran kuadratik? (jawaban: $4\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Signifikan pada molekul berkonstanta rotasi kecil atau medan tinggi $>1$ T.</p>
  <h4>Keterkaitan</h4>
  <p>Menyebabkan ketidaksimetrian kecil pada multiplet ESR.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh pergeseran garis terhadap medan $B$ selalu linear.</p>
  </details>
  <details>
  <summary><h3>E. Tunalaras Tingkat Molekul untuk Pengendalian Medan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana medan magnet digunakan untuk menyetel posisi tingkat energi molekul paramagnetik dalam eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung medan $B$ yang diperlukan untuk menyejajarkan dua tingkat dari keadaan $J$ berbeda [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Persilangan energi (*level crossing*); gradien $dE/dB=\mu_{\text{eff}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{silang}}=\frac{\Delta E_0}{|\mu_1-\mu_2|}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih energi nol-medan $\Delta E_0$ dibagi selisih kemiringan momen magnetik kedua tingkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua tingkat terpisah nol-medan $1{,}4$ GHz dengan selisih momen $1\\,\\mu_B$ ($14$ GHz/T) bersilangan pada $B=0{,}10$ T ($1000$ G) [S2]. Latihan: bila selisih momen $2\\,\\mu_B$, di medan mana persilangan terjadi? (jawaban: $0{,}05$ T).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan asosiasi Feshbach (sudah dituntaskan di Buku 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 ke Bab 4 (diagram energi).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan anti-persilangan bila ada kopling sisa antar kedua tingkat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pembelahan Tingkat dan Aturan Seleksi Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun diagram energi Zeeman untuk transisi yang diizinkan oleh gelombang mikro dan mengulas aturan seleksi dipol magnetik.</p>
  <details>
  <summary><h3>A. Aturan Seleksi Dipol Magnetik $\Delta m_s = \pm 1$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aturan seleksi transisi ESR dari operator dipol magnetik $\hat{\boldsymbol{\mu}}\cdot\mathbf{B}_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan transisi terizinkan ($\sigma^+,\sigma^-$) dari terlarang ($\pi$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Transisi $\Delta M_J=\pm 1$ ($\mathbf{B}_1\perp\mathbf{B}_0$) vs $\Delta M_J=0$ ($\mathbf{B}_1\parallel\mathbf{B}_0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta m_s=\pm 1,\quad \Delta m_I=0$ (aturan utama ESR) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek perubahan proyeksi spin elektron dan spin inti untuk setiap pasangan tingkat pada diagram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk sistem $S=1/2, I=1/2$ (4 tingkat), hanya ada 2 transisi terizinkan utama ($\Delta m_s=\pm 1, \Delta m_I=0$) [S1]. Latihan: berapa transisi terizinkan utama untuk $S=1/2, I=1$ (nitrogen $^{14}$N)? (jawaban: 3 garis sama kuat).</p>
  <h4>Batas Cakupan</h4>
  <p>Kopling anisotropik kuat dapat mengizinkan transisi lemah $\Delta m_I=\pm 1$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pemetaan spektrum hiperhalus Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap transisi dipol magnetik memiliki aturan seleksi identik dengan dipol listrik.</p>
  </details>
  <details>
  <summary><h3>B. Diagram Breit–Rabi untuk S=1/2, I=1/2</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan energi eksak keempat subtingkat sistem elektron-proton (seperti atom hidrogen atau radikal sederhana) di semua medan $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi energi dan celah transisi dari medan nol ke medan kuat [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta hiperhalus $a_{\text{iso}}$; parameter tak berdimensi $x=g_e\mu_B B/a_{\text{iso}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E(F=1,m_F=\pm 1)=\frac{a}{4}\pm\frac{1}{2}g_e\mu_B B$; $E_\pm=-\frac{a}{4}\pm\frac{a}{2}\sqrt{1+x^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi nilai $x$ untuk memetakan kelengkungan tingkat $m_F=0$ di medan menengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada atom H ($a/h=1420$ MHz), pada $B=0{,}34$ T didapat $x=9520/1420\\approx 6{,}70$ sehingga kedua garis ESR terpisah tepat $a/h\\approx 1420$ MHz (507 G) [S1]. Latihan: pada $B=0$, berapa jarak antara $F=1$ dan $F=0$? (jawaban: tepat $a$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan momen magnetik inti kecil pada suku linear luar.</p>
  <h4>Keterkaitan</h4>
  <p>Model klasik tepat untuk memahami radikal di medan menengah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua garis hiperhalus di medan lemah selalu terpisah linear terhadap $a$.</p>
  </details>
  <details>
  <summary><h3>C. Intensitas Garis Transisi dan Peluang Transisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung intensitas relatif antar subtingkat $M_J$ menggunakan elemen matriks $|\langle M_J+1|S_+|M_J\rangle|^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa garis untuk $S=1/2$ sama kuat, sedangkan $S=1$ punya bobot $S(S+1)-m(m+1)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Operator tangga $S_+$; faktor intensitas relatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_{m\to m+1}\propto S(S+1)-m(m+1)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rumus untuk semua nilai $m=-S,\dots,S-1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $S=3/2$, transisi $-3/2\to -1/2$, $-1/2\to 1/2$, dan $1/2\to 3/2$ memiliki rasio intensitas $3:4:3$ [S1]. Latihan: hitung rasio untuk $S=1$ (jawaban: $2:2$, sama kuat).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada suhu tinggi ($g\mu_B B\ll k_B T$) tanpa kejenuhan daya.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk identifikasi spektrum triplet Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua garis struktur halus pada $S\ge 1$ memiliki tinggi yang sama persis.</p>
  </details>
  <details>
  <summary><h3>D. Spektrum Molekul Gas NO di Pita X</h3></summary>
  <p><strong>Catatan:</strong> Mengaplikasikan rumus Hund (a) dan aturan seleksi pada molekul nyata gas NO ($^2\Pi_{3/2}, J=3/2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kemunculan 3 garis utama akibat $I(^{14}\text{N})=1$ dan pembelahan $\Lambda$-doubling [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Faktor $g_J=0{,}80$; posisi medan tinggi ($B\sim 0{,}85$ T pada 9,5 GHz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{res}}=\frac{h\nu}{0{,}80\mu_B}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $g_J=0{,}80$ ke rumus resonansi standar untuk melihat pergeseran medan jauh di atas $g=2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\nu=9{,}50$ GHz dan $g_J=0{,}80$, resonansi NO berada di $B_{\text{res}}\approx 0{,}848$ T ($8480$ G) [S1]. Latihan: berapa $B_{\text{res}}$ jika $g_J=2{,}00$? (jawaban: $0{,}339$ T).</p>
  <h4>Batas Cakupan</h4>
  <p>Pelebaran tekanan gas membatasi resolusi garis pada tekanan tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 3 ke observasi eksperimental nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari sinyal gas NO di sekitar $3400$ G ($g=2$) lalu menyimpulkan sampel tidak aktif ESR.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Sinyal Absorpsi vs Turunan Pertama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konvensi penyajian spektrum ESR dalam bentuk turunan pertama $dA/dB$ akibat deteksi modulasi medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan posisi pusat garis $B_{\text{res}}$ (titik potong nol) dan lebar garis $\Delta B_{pp}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Titik *zero-crossing*; jarak puncak-ke-puncak $\Delta B_{pp}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lorentzian: $\Delta B_{1/2}=\sqrt{3}\,\Delta B_{pp}$; Gaussian: $\Delta B_{1/2}=\sqrt{2\ln 2}\,\Delta B_{pp}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca pusat garis tepat pada perpotongan garis dasar di antara puncak positif dan negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis Lorentzian dengan jarak puncak-ke-puncak $\Delta B_{pp}=1{,}0$ G memiliki lebar setengah tinggi (FWHM) $\Delta B_{1/2}\approx 1{,}73$ G [S1]. Latihan: berapa FWHM untuk garis Gaussian dengan $\Delta B_{pp}=1{,}0$ G? (jawaban: $\approx 1{,}18$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian pengunci fase (*lock-in amplifier*) secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Standar pembacaan semua spektrum Bab 5–15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca puncak positif turunan pertama sebagai pusat garis resonansi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Interaksi Hiperhalus Isotropik dan Pola Multiplet</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kopling kontak Fermi antara elektron tak berpasangan dan spin inti, yang menjadi sidik jari struktur kimia radikal.</p>
  <details>
  <summary><h3>A. Kopling Kontak Fermi dan Kerapatan Elektron di Inti</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa hanya orbital-$s$ (yang memiliki $|\psi(0)|^2\neq 0$) memberi kontribusi langsung pada kopling isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung konstanta hiperhalus $a_{\text{iso}}$ dari kerapatan spin orbital-$s$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi $\hat{H}_{\text{HF}}=a_{\text{iso}}\mathbf{I}\cdot\mathbf{S}$; satuan MHz vs Gauss.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_{\text{iso}}=\frac{2}{3}\mu_0 g_e\mu_B g_I\mu_N |\psi(0)|^2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi $a_{\text{iso}}$ antar satuan: untuk $g=2$, $1$ G $\approx 2{,}802$ MHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: atom hidrogen bebas memiliki $a_{\text{iso}}=1420$ MHz $\approx 507$ G; radikal yang memiliki 4% karakter $1s$ pada H memiliki $a_H\approx 20$ G [S2]. Latihan: konversi $a=23$ G (radikal metil) ke MHz (jawaban: $\approx 64{,}5$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Polarisasi spin $\pi$–$\sigma$ menjelaskan mengapa proton aromatik tetap memiliki $a_{\text{iso}}\neq 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat pembacaan multiplet Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira orbital $p$ murni memberikan kopling kontak Fermi isotropik langsung.</p>
  </details>
  <details>
  <summary><h3>B. Aturan $2nI+1$ dan Segitiga Pascal untuk Inti Ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pola intensitas dan posisi garis untuk kelompok proton atau nitrogen ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memprediksi rasio intensitas multiplet untuk $n$ inti ber-spin $I=1/2$ dan $I=1$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi binomial untuk $I=1/2$; jumlah garis total $2nI+1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_{\text{garis}}=2nI+1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan pemecahan berturut-turut (*splitting tree*) untuk inti tak ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 inti $^{14}$N ekuivalen ($I=1$) menghasilkan $2(2)(1)+1=5$ garis dengan rasio $1:2:3:2:1$ (contoh: DPPH) [S1]. Latihan: berapa total garis untuk 1 inti $^{14}$N dan 2 proton ekuivalen? (jawaban: $3\times 3=9$ garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tumpang tindih garis terjadi bila rasio dua konstanta kopling berupa bilangan bulat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai luas di Bab 8 (studi radikal bebas).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan segitiga Pascal untuk inti ber-spin $I=1$ (seharusnya segitiga trinomial).</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Polarisasi Spin pada Radikal $\pi$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan McConnell yang menghubungkan konstanta hiperhalus proton aromatik $a_H$ dengan kerapatan spin karbon $\rho_C$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\rho_C$ dari spektrum ESR radikal aromatik [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta McConnell $Q\approx -23$ G ($-65$ MHz); tanda negatif kopling.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_H=Q\,\rho_C$ ($Q\approx -2{,}3\ \text{mT}$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi konstanta $a_H$ yang terukur pada spektrum dengan $|Q|=23$ G untuk menaksir $\rho_C$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada radikal anion benzena (6 karbon identik), $\rho_C=1/6$, sehingga $|a_H|=23/6\approx 3{,}8$ G (nilai ukur 3,75 G!) [S2]. Latihan: hitung $|a_H|$ pada radikal metil $\cdot\text{CH}_3$ ($\rho_C=1$) (jawaban: $\approx 23$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku perkiraan pertama untuk karbon $sp^2$ planar.</p>
  <h4>Keterkaitan</h4>
  <p>Alat utama pemetaan awan elektron radikal bebas.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa jumlah seluruh $\rho_C$ harus sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Pembelahan Hiperhalus Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemisahan kecil sub-garis pada radikal dengan $a_{\text{iso}}$ besar ketika berada di medan pita X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran orde dua $\Delta B^{(2)}\propto a^2/(2B_0)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Efek kecil pada radikal organik ($a\sim 20$ G), besar pada ion Mn$^{2+}$ ($a\sim 90$ G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B^{(2)}\approx\frac{a^2}{2B_0}[I(I+1)-m_I^2]$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah jarak antar-garis di sisi medan rendah sedikit lebih sempit dibanding sisi medan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ion dengan $a=90$ G di pita X ($B_0=3400$ G), orde dua menggeser garis sekitar $8100/6800\approx 1{,}2$ G [S1]. Latihan: bila frekuensi dinaikkan ke pita Q ($B_0=12\,000$ G), berapa pergeseran orde dua tersebut? (jawaban: turun ke $\approx 0{,}34$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Penting saat mengekstrak faktor $g$ presisi tinggi dari radikal dengan $a>50$ G.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi koreksi Breit–Rabi Bab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jarak antar garis hiperhalus selalu tepat sama di seluruh spektrum.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi Peta Kerapatan Spin dari Spektrum Terukur</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur bertahap: tentukan jumlah garis, cari jarak terbesar ($a_1$), ulangi pada sub-multiplet, lalu cek simetri total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memecahkan pohon pemisahan (*splitting tree*) sederhana dari data jarak puncak [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Lebar spektrum total $W=\sum_k 2n_k I_k a_k$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$W=\sum_k 2n_k I_k a_k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek apakah jumlah seluruh jarak yang diperoleh sama dengan jarak garis terluar kiri–kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spektrum radikal dengan 1 garis N ($a_N=15$ G) dan 2 proton ($a_H=5$ G) memiliki lebar total $W=2(15)+2(5)=40$ G [S1]. Latihan: berapa lebar total bila ada 3 proton ekuivalen dengan $a_H=10$ G? (jawaban: $30$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Spektrum tumpang tindih kompleks memerlukan simulasi komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan praktis utama analisis radikal Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan garis terluar yang berintensitas rendah (rasio 1) saat mengukur $W$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anisotropi Tensor g dan Hiperhalus pada Keadaan Padat</h2></summary>
<p><strong>Catatan:</strong> Ketika radikal membeku dalam kristal atau matriks beku, orientasi acak mengubah garis tajam menjadi pola bubuk (*powder pattern*) yang khas.</p>
  <details>
  <summary><h3>A. Tensor g Anisotropik dan Kopling Spin-Orbit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pergeseran faktor $g$ dari nilai bebas $g_e$ dengan pencampuran orbital tereksitasi oleh spin-orbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $\Delta g\propto -2\lambda/\Delta E$ secara kualitatif dan kuantitatif [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Sumbu utama $(g_x,g_y,g_z)$; nilai isotropik $g_{\text{iso}}=(g_x+g_y+g_z)/3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_{ii}=g_e-2\lambda\sum_{n\neq 0}\frac{|\langle n|L_i|0\rangle|^2}{E_n-E_0}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $g_{\text{iso}}$ dari tiga komponen sumbu utama dan bandingkan dengan nilai fase cair.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kompleks dengan $g_\\parallel=2{,}25$ dan $g_\\perp=2{,}05$ memiliki $g_{\\text{iso}}=(2{,}25+2\times 2{,}05)/3\approx 2{,}117$ [S2]. Latihan: mengapa orbital setengah penuh ($\\lambda>0$) cenderung memberi $g<g_e$ sedangkan lebih dari setengah penuh memberi $g>g_e$? (jawaban: perubahan tanda efektif $\lambda$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan teori medan ligan penuh tidak diuraikan.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar pola bubuk Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $g$ selalu skalar isotropik pada radikal dalam kristal padat.</p>
  </details>
  <details>
  <summary><h3>B. Interaksi Hiperhalus Dipolar Anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan suku dipol–dipol magnetik elektron–inti yang bergantung pada sudut $\theta$ terhadap medan $\mathbf{B}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran dipolar $\propto (3\cos^2\theta-1)/r^3$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tensor $\mathbf{A}=a_{\text{iso}}\mathbf{I}+\mathbf{T}$ dengan jejak $\operatorname{Tr}(\mathbf{T})=0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T(\theta)=B_{\text{dip}}(3\cos^2\theta-1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rata-ratakan $(3\cos^2\theta-1)$ atas bola penuh untuk membuktikan hilangnya suku ini dalam larutan encer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada $\theta=0^\circ$, suku $(3\cos^2\theta-1)=+2$, sedangkan pada $\theta=90^\circ$ bernilai $-1$ [S2]. Latihan: pada sudut berapa interaksi dipolar tepat nol? (jawaban: sudut ajaib $54{,}7^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak signifikan pada larutan encer viskositas rendah (gerak cepat).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk mengukur jarak dan geometri radikal beku.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kopling anisotropik dapat dihilangkan dengan menaikkan medan magnet.</p>
  </details>
  <details>
  <summary><h3>C. Pola Bubuk (Powder Pattern) Aksial dan Rombik</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bentuk spektrum serapan dan turunan pertama untuk sampel terorientasi acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali posisi $g_\parallel$ (bahu lemah) dan $g_\perp$ (puncak kuat) pada simetri aksial [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi orientasi $\sin\theta\,d\theta$; kasus aksial ($g_x=g_y=g_\perp, g_z=g_\parallel$) vs rombik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_{\text{eff}}(\theta)=\sqrt{g_\parallel^2\cos^2\theta+g_\perp^2\sin^2\theta}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung posisi medan $B_\parallel=h\nu/(g_\parallel\mu_B)$ dan $B_\perp=h\nu/(g_\perp\mu_B)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pita X (9,5 GHz) dengan $g_\\parallel=2{,}20$ dan $g_\\perp=2{,}05$, didapat $B_\\parallel=3085$ G dan $B_\\perp=3311$ G (rentang 226 G) [S1]. Latihan: jika frekuensi dinaikkan ke pita Q (34 GHz), berapa rentang $B_\\perp-B_\\parallel$? (jawaban: naik $3{,}58\\times$, menjadi $\approx 809$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi numerik penuh pola bubuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keuntungan medan tinggi (pita Q/W) dalam memisahkan komponen $g$.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca puncak terkuat pola bubuk aksial sebagai $g_{\text{iso}}$.</p>
  </details>
  <details>
  <summary><h3>D. Pembelahan Medan Nol (Zero-Field Splitting) untuk S>=1</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter $D$ dan $E$ yang membelah subtingkat spin bahkan saat $B=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi garis halus triplet ($S=1$) dari parameter aksial $D$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Hamiltonian $\hat{H}_{\text{ZFS}}=D[S_z^2-S(S+1)/3]+E(S_x^2-S_y^2)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $S=1, E=0$: $\Delta B(\theta)=D(3\cos^2\theta-1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur pemisahan maksimum antara dua transisi yang diizinkan pada $\theta=0^\circ$ ($2D$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila parameter $D=300$ G pada kristal berorientasi $\theta=0^\circ$, kedua garis muncul di $B_0-300$ G dan $B_0+300$ G (terpisah 600 G) [S2]. Latihan: pada sudut berapa kedua garis tersebut saling bertumpuk? (jawaban: $54{,}7^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus $D\gg h\nu$ memicu transisi terlarang $\Delta m_s=2$ pada setengah medan ($g\approx 4$).</p>
  <h4>Keterkaitan</h4>
  <p>Penting pada studi triplet organik dan O$_2$.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan hanya satu garis ESR untuk molekul triplet dalam keadaan padat.</p>
  </details>
  <details>
  <summary><h3>E. Perataan Gerak (Motional Narrowing) dari Padat ke Cair</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana rotasi cepat molekul ($\tau_c\ll\Delta\omega^{-1}$) meruntuhkan pola bubuk lebar menjadi garis isotropik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan waktu korelasi rotasi $\tau_c$ terhadap lebar anisotropi $\Delta\omega$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rezim kaku (*rigid limit*), lambat, dan cepat (*fast motion*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perataan penuh: $\tau_c\,\Delta\omega \ll 1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta\omega=\Delta g\,\mu_B B/\hbar$ untuk mengetahui batas $\tau_c$ maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal nitroksida dengan anisotropi $\Delta\omega\approx 10^8\ \text{s}^{-1}$ memperlihatkan garis tajam saat $\tau_c<10^{-9}$ s (air suhu ruang) dan pola kaku saat $\tau_c>10^{-7}$ s (gliserol beku) [S1]. Latihan: bila suhu dinaikkan, apakah $\tau_c$ membesar atau mengecil? (jawaban: mengecil karena viskositas turun).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi spin-labeling biologi hanya disinggung singkat di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 (cair) dan Bab 6 (padat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelebaran garis saat sampel didinginkan berarti radikal mengalami dekomposisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Relaksasi Spin, Lebar Garis, dan Kejenuhan Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme kembalinya sistem spin ke keseimbangan termal ($T_1$) dan hilangnya koherensi fase ($T_2$).</p>
  <details>
  <summary><h3>A. Relaksasi Spin-Kisi ($T_1$) dan Spin-Spin ($T_2$)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pertukaran energi dengan lingkungan termal ($T_1$) dari pertukaran fase antar-spin ($T_2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan hubungan ketaksamaan umum $T_2\le 2T_1$ (sering $T_2\le T_1$ di padatan) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Bloch; waktu relaksasi longitudinal $T_1$ dan transversal $T_2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{1}{T_2}=\frac{1}{2T_1}+\frac{1}{T_2'}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah mekanisme yang ada membalik populasi spin ($T_1$) atau hanya mengacak fase ($T_2'$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada larutan radikal encer, $T_1\\sim 1\ \mu\text{s}$ dan $T_2\\sim 0{,}2\ \mu\text{s}$ (terbatas oleh dephasing murni $T_2'$) [S1]. Latihan: apakah $T_2$ boleh bernilai lebih besar dari $2T_1$? (jawaban: tidak, secara fisis mustahil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas urutan pulsa spin-echo tingkat lanjut secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar lebar garis homogen di Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $T_1$ dan $T_2$ selalu bernilai sama di semua suhu.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Garis Lorentzian, Gaussian, dan Lebar Garis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan waktu hidup $T_2$ dengan lebar garis homogen Lorentzian serta pelebaran inhomogen Gaussian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $T_2$ dari lebar garis puncak-ke-puncak $\Delta B_{pp}$ Lorentzian [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta giromagnetik elektron $\gamma_e=1{,}761\times 10^{11}\ \text{rad}/(\text{s}\cdot\text{T})$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B_{pp}=\frac{2}{\sqrt{3}\,\gamma_e T_2}$ (Lorentzian) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi $\Delta B_{pp}$ dari Gauss ke Tesla lalu evaluasi $T_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis Lorentzian homogen dengan $\Delta B_{pp}=1{,}0$ G ($10^{-4}$ T) sesuai dengan $T_2=2/(\sqrt{3}\times 1{,}761\times 10^7)\approx 65{,}6$ ns [S1]. Latihan: bila lebar garis menyempit setengahnya menjadi $0{,}5$ G, berapa $T_2$? (jawaban: $131$ ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Spektrum nyata sering berupa konvolusi Voigt (gabungan keduanya).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada analisis kejenuhan daya Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $T_2$ homogen pada garis Gaussian yang melebar akibat hiperhalus tak teresolusi.</p>
  </details>
  <details>
  <summary><h3>C. Kejenuhan Daya Gelombang Mikro</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa daya $P$ terlalu tinggi meratakan populasi spin atas–bawah sehingga sinyal justru melemah dan melebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung parameter saturasi $S=\gamma_e^2 B_1^2 T_1 T_2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rezim linear ($I\propto\sqrt{P}$) vs rezim jenuh ($I$ mendatar atau turun).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I(P)\propto\frac{\sqrt{P}}{(1+\alpha P)^{b/2}}$ ($b=1$ inhomogen, $b=3$ homogen) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot tinggi sinyal dibagi $\sqrt{P}$ terhadap $\log P$ untuk memilih daya ukur aman jauh di bawah titik puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sampel padat dengan $T_1$ panjang di 10 K, daya 1 mW sudah cukup memicu kejenuhan dan pelebaran garis [S1]. Latihan: jika daya dinaikkan 4 kali lipat di rezim linear (tanpa jenuh), berapa kali lipat amplitudo sinyal ESR? (jawaban: $2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perilaku fisis dasar, bukan kalibrasi faktor $Q$ rongga.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat penentuan jumlah spin kuantitatif Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memakai daya maksimum sumber untuk meningkatkan rasio sinyal terhadap derau.</p>
  </details>
  <details>
  <summary><h3>D. Pelebaran Pertukaran (Exchange Broadening & Narrowing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak konsentrasi radikal tinggi maupun oksigen terlarut ($\text{O}_2$) terhadap lebar garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah sampel mengalami pelebaran tumbukan akibat konsentrasi $>1$ mM [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tumbukan pertukaran spin Heisenberg; efek gas O$_2$ paramagnetik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B_{\text{ex}}=k_{\text{ex}}\,[\text{R}]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Encerkan sampel atau degas oksigen dengan gas nitrogen/argon untuk mengecek apakah garis menajam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melarutkan radikal organik di udara terbuka sering kali menambah lebar garis $\sim 0{,}5$–$2$ G akibat tumbukan dengan O$_2$ paramagnetik [S2]. Latihan: mengapa kristal DPPH pekat justru memiliki satu garis amat sempit? (jawaban: efek <em>exchange narrowing</em> kuat antar-spin rapat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model Anderson–Weiss penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik rutin eksperimen radikal larutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pelebaran garis oleh O$_2$ adalah bukti munculnya kopling hiperhalus baru.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Kuantitatif Konsentrasi Spin</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral ganda spektrum turunan pertama dengan jumlah total elektron tak berpasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio konsentrasi radikal sampel terhadap standar terkalibrasi (mis. DPPH) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Luas kurva serapan $A=\iint (dI/dB)\,dB\,dB$; koreksi suhu Curie ($1/T$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N_x=N_{\text{std}}\frac{A_x}{A_{\text{std}}}\frac{g_{\text{std}}^2 S_{\text{std}}(S_{\text{std}}+1)}{g_x^2 S_x(S_x+1)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan integrasi ganda setelah memastikan garis dasar datar dan daya jauh di bawah titik jenuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sampel ($S=1/2, g=2$) memiliki luas integral ganda 3,0 kali standar DPPH ($N=10^{15}$ spin), maka $N_x=3{,}0\times 10^{15}$ spin [S1]. Latihan: apakah tinggi puncak-ke-puncak saja boleh dipakai bila lebar garis kedua sampel berbeda? (jawaban: tidak, luas sebanding dengan $I_{pp}\\cdot\\Delta B_{pp}^2$).</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor pengisian rongga diasumsikan sama untuk kedua tabung.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju studi kasus radikal Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu kali integrasi atau hanya tinggi puncak untuk menghitung jumlah spin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Radikal Bebas Organik dan Anorganik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep Bab 1–7 untuk membaca spektrum empat keluarga radikal bebas penting.</p>
  <details>
  <summary><h3>A. Radikal Karbon: Metil dan Trifenilmetil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pola kuartet $1:3:3:1$ radikal metil $\cdot\text{CH}_3$ serta delokalisasi pada trifenilmetil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi empat garis $\cdot\text{CH}_3$ dengan $a_H=23$ G [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Geometri planar $sp^2$; kerapatan spin $\rho_C\approx 1$ pada metil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_k=B_0+m_I a_H$ ($m_I=-3/2,-1/2,+1/2,+3/2$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi dan tambahkan $0{,}5 a_H$ dan $1{,}5 a_H$ dari pusat $B_0=3390$ G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat garis $\cdot\text{CH}_3$ muncul di $3355{,}5$; $3378{,}5$; $3401{,}5$; dan $3424{,}5$ G [S1]. Latihan: berapa rasio tinggi keempat garis tersebut? (jawaban: $1:3:3:1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi spektrum dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tiga proton pada gugus metil memberikan 3 garis (seharusnya $3+1=4$).</p>
  </details>
  <details>
  <summary><h3>B. Radikal Nitroksida (TEMPO) sebagai Label Spin</h3></summary>
  <p><strong>Catatan:</strong> Membahas tiga garis khas $^{14}$N ($I=1$) pada label spin stabil dan ketergantungannya pada gerak rotasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan asimetri tinggi tiga garis nitroksida pada larutan kental [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Kopling $a_N\approx 15$–$17$ G; variasi lebar garis antara $m_I=+1, 0, -1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$T_2^{-1}(m_I)=A+B m_I+C m_I^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio tinggi puncak $m_I=+1$ dan $m_I=-1$ untuk memperkirakan mobilitas lokal lingkungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ketiga garis memiliki jarak $16{,}0$ G dan tinggi yang hampir sama ($1:1:1$), radikal berotasi bebas di larutan encer [S1]. Latihan: bila garis $m_I=-1$ jauh lebih pendek dan lebar, apa artinya? (jawaban: gerak rotasi melambat / lingkungan lebih kental).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi biofisika membran hanya diulas sekilas.</p>
  <h4>Keterkaitan</h4>
  <p>Integrasi Bab 5 dan Bab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka ketidaksimetrian tinggi 3 garis nitroksida selalu akibat kerusakan detektor.</p>
  </details>
  <details>
  <summary><h3>C. Radikal Semikuinon dan Anion Aromatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengurangan $a_H$ akibat delokalisasi elektron $\pi$ pada cincin aromatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan konstanta $a_H$ pada benzena ($3{,}75$ G) vs naftalena ($4{,}95$ G & $1{,}83$ G) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Posisi $\alpha$ vs $\beta$ pada naftalena; total $\sum\rho_i=1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Naftalena: $4\times\alpha$ ($a_\alpha=4{,}95$ G) + $4\times\beta$ ($a_\beta=1{,}83$ G) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah garis total dan cek lebar spektrum menggunakan rumus Bab 5.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal anion naftalena memiliki $(4+1)(4+1)=25$ garis dengan lebar total $W=4(4{,}95)+4(1{,}83)=27{,}12$ G [S2]. Latihan: taksir kerapatan spin $\rho_\alpha$ memakai $Q=23$ G (jawaban: $\approx 0{,}215$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek korelasi elektron negatif kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Verifikasi hukum McConnell Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan semua konstanta kopling tanpa mengalikan jumlah proton ekuivalen.</p>
  </details>
  <details>
  <summary><h3>D. Radikal Bebas Anorganik dan Ion Logam Transisi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau singkat spektrum ion $\text{Cu}^{2+}$ ($S=1/2, I=3/2$) dan $\text{Mn}^{2+}$ ($S=5/2, I=5/2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jumlah garis hiperhalus dan pergeseran $g$ besar ($g>2$) akibat kopling spin-orbit logam [S2].</p>
  <h4>Poin bahasan</h4>
  <p>$\text{Cu}^{2+}$: 4 garis aksial ($g_\parallel>g_\perp>2{,}00$); $\text{Mn}^{2+}$: 6 garis tajam isotropik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Mn}^{2+}$: $2I+1=2(5/2)+1=6$ garis [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan posisi 6 garis $\text{Mn}^{2+}$ ($a\approx 86$–$95$ G) sebagai referensi kalibrasi medan magnet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pita X merekam 4 garis terbelah besar di $g_\\parallel=2{,}26$ dan tumpang tindih di $g_\\perp=2{,}06$, itu pola khas $\text{Cu}^{2+}$ tetragonal [S2]. Latihan: berapa garis hiperhalus utama ion $\text{Mn}^{2+}$? (jawaban: 6 garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori medan kristal tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan dari radikal organik ke kompleks anorganik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari sinyal $\text{Cu}^{2+}$ tepat di $g=2{,}0023$.</p>
  </details>
  <details>
  <summary><h3>E. Radikal Oksigen dan Molekul Gas Paramagnetik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keunikan spektrum gas $\text{O}_2$, $\text{NO}$, dan $\text{NO}_2$ dibandingkan radikal terlarut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah garis dan skala lebar medan antara $\text{NO}_2$ ($S=1/2$) dan $\text{O}_2$ ($S=1$) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Gas $\text{O}_2$: banyak garis tersebar di 0,4–1,2 T; $\text{NO}_2$: 3 garis $^{14}$N ($a\approx 50$ G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{NO}_2$: $g\approx 2{,}000$; $\text{NO}$ ($^2\Pi_{3/2}$): $g_J\approx 0{,}80$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan peran interaksi rotasi kuat pada molekul kecil fasa gas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal bengkok $\text{NO}_2$ memiliki 3 garis hiperhalus terpisah $\approx 50$ G di sekitar $g=2{,}000$ [S2]. Latihan: mengapa spektrum $\text{O}_2$ fasa gas jauh lebih rumit dibanding radikal DPPH? (jawaban: karena $S=1$ berkopling kuat dengan rotasi molekul $N$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spektroskopi atmosferik jarak jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke Bab 2 dan Bab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gas O$_2$ memberikan satu garis tunggal tajam di $g=2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Dasar Spektroskopi Resonansi Spin Elektron (ESR) Terapan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konsep kerja dasar pengukuran ESR dan perbandingan pita frekuensi tanpa masuk ke rekayasa instrumen detail.</p>
  <details>
  <summary><h3>A. Pemilihan Pita Frekuensi (S, X, Q, W)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan resolusi faktor $g$ terhadap kebutuhan medan magnet di pita X (9,5 GHz), Q (34 GHz), dan W (94 GHz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pemisahan medan $\Delta B=\frac{h\nu}{\mu_B}\left(\frac{1}{g_1}-\frac{1}{g_2}\right)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Skala linear $\Delta B_g\propto\nu$; pemisahan konstan hiperhalus $a$ tidak bergantung pada $\nu$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B_g=\frac{h\nu}{\mu_B}\left|\frac{1}{g_1}-\frac{1}{g_2}\right|$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pita tinggi (Q/W) untuk memisahkan garis anisotropi $g$ yang bertumpuk pada pita X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua komponen $g_1=2{,}002$ dan $g_2=2{,}008$ terpisah $10{,}2$ G di pita X (9,5 GHz), namun melebar menjadi $101$ G di pita W (94 GHz) [S1]. Latihan: apakah jarak hiperhalus $a=20$ G ikut membesar 10 kali di pita W? (jawaban: tidak, tetap 20 G).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya perbandingan fisika; desain komponen gelombang mikro ada di cabang Spektroskopi.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu interpretasi spektrum Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan frekuensi memperbesar pemisahan hiperhalus secara proporsional.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Amplitudo Modulasi dan Kecepatan Sapuan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan efek artefak pemrosesan sinyal: distorsi garis akibat modulasi terlalu besar atau sapuan terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih batas aman amplitudo modulasi $B_{\text{mod}}\le 0{,}2\,\Delta B_{pp}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pelebaran modulasi (*overmodulation*); distorsi asimetris sapuan cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat resolusi garis murni: $B_{\text{mod}}\lesssim 0{,}2\,\Delta B_{pp}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan amplitudo modulasi bertahap hingga lebar garis $\Delta B_{pp}$ berhenti menyempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk garis tajam berlebar $\Delta B_{pp}=1{,}0$ G, gunakan modulasi maksimum $0{,}2$ G [S1]. Latihan: apa yang terjadi jika $B_{\text{mod}}=5{,}0$ G dipakai pada garis 1,0 G? (jawaban: garis terdistorsi dan lebar terbaca mendekati 5 G).</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan praktis eksperimen, bukan rangkaian elektronik modulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi akurasi pengukuran Bab 4.E dan Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan modulasi setinggi mungkin demi memperbesar sinyal tanpa memeriksa pelebaran garis.</p>
  </details>
  <details>
  <summary><h3>C. Standar Kalibrasi g dan Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sampel acuan dengan nilai $g$ eksak (mis. DPPH $g=2{,}0036$) untuk mengoreksi pergeseran medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung faktor $g_x$ sampel dari posisi relatif terhadap standar [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan terbalik $g_x B_x=g_{\text{std}} B_{\text{std}}$ pada frekuensi yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$g_x=g_{\text{std}}\frac{B_{\text{std}}}{B_x}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur standar tepat sebelum atau bersamaan dengan sampel pada frekuensi gelombang mikro identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika standar DPPH ($g=2{,}0036$) beresonansi di $3390{,}0$ G dan sampel di $3350{,}0$ G, maka $g_x=2{,}0036(3390/3350)\\approx 2{,}0275$ [S1]. Latihan: bila sampel muncul di medan lebih tinggi ($3420$ G), apakah $g_x$ lebih besar atau lebih kecil dari 2,0036? (jawaban: lebih kecil, $\approx 1{,}9860$).</p>
  <h4>Batas Cakupan</h4>
  <p>Kalibrasi presisi tertinggi memakai gaussmeter NMR.</p>
  <h4>Keterkaitan</h4>
  <p>Keterampilan dasar analisis spektrum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $B_{\text{std}}$ dan $B_x$ dalam rumus rasio.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Pelarut dan Dielektrik terhadap Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pelarut polar (air, etanol) mengurangi sensitivitas ESR karena serapan gelombang mikro dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih geometri tabung kapiler tipis untuk sampel berair [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Rugi dielektrik $\varepsilon''$; efek posisi simpul medan listrik $\mathbf{E}$ vs perut magnetik $\mathbf{B}_1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Disipasi daya dielektrik: $P_{\text{rugi}}\propto\omega\varepsilon'' E^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan diameter tabung ($\sim 1$ mm atau *flat cell*) untuk sampel berair agar tidak memanaskan larutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: air murni pada 9,5 GHz menyerap kuat gelombang mikro sehingga volume efektif dalam tabung silinder biasa hanya beberapa puluh mikroliter [S1]. Latihan: mengapa pelarut non-polar seperti benzena/heksana lebih mudah diukur? (jawaban: karena rugi dielektrik $\varepsilon''$ sangat kecil).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain rongga dielektrik fisik.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik dasar penyiapan sampel larutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan tabung kuarsa besar berisi air penuh ke dalam rongga pita X.</p>
  </details>
  <details>
  <summary><h3>E. Efek Suhu Rendah (4 K–77 K) pada Spektrum ESR</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan sensitivitas Curie ($\propto 1/T$) dan pengaruhnya terhadap $T_1$ saat sampel didinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai rasio kenaikan populasi Boltzmann dari 300 K ke 77 K dan 4,2 K [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Hukum Curie $\chi\propto 1/T$; risiko kejenuhan daya lebih besar di suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{S(T_2)}{S(T_1)}\approx\frac{T_1}{T_2}$ (asumsi tanpa kejenuhan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu turunkan daya gelombang mikro saat mendinginkan sampel agar tidak terjadi saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mendinginkan sampel dari 300 K ke 77 K meningkatkan sinyal kesetimbangan sebesar $300/77\\approx 3{,}9\\times$ [S1]. Latihan: berapa faktor peningkatan ideal pada 4,2 K dibanding 300 K? (jawaban: $\approx 71{,}4\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pendinginan juga membekukan gerak molekul sehingga mengubah spektrum menjadi pola bubuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6.E dan Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendinginkan sampel ke 4 K tanpa menurunkan daya gelombang mikro.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengantar ESR Berpulsa dan Resonansi Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberi pengenalan konseptual singkat mengenai teknik berpulsa (spin-echo) dan ENDOR untuk menyelesaikan struktur hiperhalus yang sangat rapat.</p>
  <details>
  <summary><h3>A. Konsep Gema Spin (Hahn Echo)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan pulsa $\pi/2$–$\tau$–$\pi$–$\tau$ untuk membalikkan dephasing inhomogen dan mengukur $T_2$ murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung waktu munculnya gema spin dan meluruhnya amplitudo $V(2\tau)=V_0 e^{-2\tau/T_2}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Waktu tunda $\tau$; peluruhan koherensi fase $T_m$ (atau $T_2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$V(2\tau)=V_0\exp(-2\tau/T_2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah waktu $\tau$ secara bertahap dan fit logaritma tinggi gema terhadap $2\tau$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tinggi gema turun menjadi $e^{-1}$ pada $\tau=1{,}5\ \mu\text{s}$ ($2\tau=3{,}0\ \mu\text{s}$), maka $T_2=3{,}0\ \mu\text{s}$ [S1]. Latihan: pada $2\tau=6{,}0\ \mu\text{s}$, berapa fraksi tinggi gema yang tersisa? (jawaban: $e^{-2}\approx 0{,}135$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya konsep dasar; elektronik pulsa nanodetik milik cabang Spektroskopi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan batas lebar garis inhomogen Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur kemiringan terhadap $\tau$ alih-alih $2\tau$ sehingga salah faktor 2 pada $T_2$.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran T1 dengan Inversion Recovery</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan urutan pulsa $\pi$–$T$–$\pi/2$–$\tau$–$\pi$ untuk memetakan pemulihan magnetisasi longitudinal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $T_1$ dari titik potong nol (*null point*) $T_{\text{null}}=T_1\ln 2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pembalikan populasi awal; kurva pemulihan $1-2e^{-T/T_1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$M_z(T)=M_0\left(1-2e^{-T/T_1}\right)\implies T_{\text{null}}=T_1\ln 2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari jeda $T$ saat sinyal tepat nol, lalu bagi dengan $\ln 2\approx 0{,}693$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila sinyal gema melewati nol tepat di $T=34{,}7\ \mu\text{s}$, maka $T_1=34{,}7/0{,}693\\approx 50{,}1\ \mu\text{s}$ [S1]. Latihan: berapa nilai $M_z/M_0$ saat $T=T_1$? (jawaban: $1-2e^{-1}\approx 0{,}264$).</p>
  <h4>Batas Cakupan</h4>
  <p>Difusi spektral dapat mengaburkan pemulihan monoeksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $T_{\text{null}}=T_1$ (lupa faktor $\ln 2$).</p>
  </details>
  <details>
  <summary><h3>C. Dasar ENDOR (Electron Nuclear Double Resonance)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan gelombang mikro (ESR) dan radiofrekuensi (NMR) untuk memisahkan garis hiperhalus kecil yang saling bertumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung posisi pasangan garis ENDOR di $\nu_\pm=|\nu_I\pm a/2|$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Frekuensi Larmor inti $\nu_I$; resolusi dua orde lebih tinggi dibanding ESR biasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nu_{\text{ENDOR}}=\left|\nu_I\pm\frac{a}{2}\right|$ (untuk $a/2<\nu_I$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah sistem berada di kopling lemah ($
u_I>a/2$) atau kuat ($a/2>
u_I$) dari pusat pasangan garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proton pada $B=0{,}35$ T memiliki $\nu_I\approx 14{,}9$ MHz; bila $a=6{,}0$ MHz, garis ENDOR muncul di $11{,}9$ MHz dan $17{,}9$ MHz (terpisah tepat $a$) [S2]. Latihan: berapa jarak kedua garis pada kopling lemah? (jawaban: tepat $a=6{,}0$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya uraian fisis tingkat energi.</p>
  <h4>Keterkaitan</h4>
  <p>Solusi untuk spektrum hiperhalus terlalu padat di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua garis ENDOR di kopling kuat masih berpusat di $\nu_I$.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Jarak Nanometer (DEER/PELDOR)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep penggunaan interaksi dipol–dipol antar dua label spin untuk mengukur jarak $r=2$–$8$ nm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung frekuensi dipolar $\nu_{dd}\propto 1/r^3$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $\nu_{dd}=(52{,}04\ \text{MHz}\cdot\text{nm}^3)/r^3$ (untuk $g=2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\nu_{dd}=\frac{\mu_0 g_e^2\mu_B^2}{4\pi h r^3}$ (pada $\theta=90^\circ$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak $r$ dari frekuensi osilasi dipolar yang diekstrak dari kurva peluruhan gema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua radikal nitroksida berjarak $r=3{,}0$ nm berinteraksi pada $\nu_{dd}=52{,}04/27\\approx 1{,}93$ MHz [S2]. Latihan: jika jarak membesar menjadi $6{,}0$ nm, berapa $\nu_{dd}$? (jawaban: $\approx 0{,}24$ MHz, turun $8\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rekonstruksi distribusi jarak Tikhonov penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke aplikasi biologi struktural.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa pangkat tiga jarak $1/r^3$ saat memperkirakan jangkauan maksimum DEER.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan ESR Gelombang Kontinu (CW) vs Berpulsa</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan kapan cukup memakai ESR kontinu (CW) dan kapan perlu ESR berpulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan resolusi, lebar garis, dan kebutuhan suhu [S1].</p>
  <h4>Poin bahasan</h4>
  <p>CW: mudah, sensitif, untuk $T_2$ pendek di suhu ruang; Pulsa: resolusi hiperhalus & pengukuran $T_1/T_2$ langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria waktu mati pulsa: $T_2\gtrsim 100$ ns (ideal untuk pulsa) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek nilai $T_2$ sampel dari lebar garis CW sebelum memutuskan menggunakan metode berpulsa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: garis lebar 50 G ($T_2\approx 1{,}3$ ns) terlalu cepat meluruh untuk gema spin pulsa standar, sehingga lebih sesuai diukur dengan mode CW [S1]. Latihan: mode mana yang tepat untuk mengukur jarak 4 nm antar dua nitroksida? (jawaban: berpulsa DEER).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan perbandingan konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian teknik lanjutan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode berpulsa untuk sampel dengan $T_2$ sub-nanodetik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Molekul Paramagnetik dalam Medan Listrik dan Efek Stark</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyinggung secara ringkas gabungan medan magnet dan listrik (efek Zeeman–Stark) pada molekul polar paramagnetik.</p>
  <details>
  <summary><h3>A. Kombinasi Efek Zeeman dan Efek Stark pada Radikal Polar</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan Hamiltonian gabungan untuk radikal diatomik polar ($\text{OH}, \text{NO}, \text{YbF}$) di medan $\mathbf{B}$ dan $\mathbf{E}$ sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pergeseran total energi untuk dua subtingkat berparitas berlawanan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Momen dipol listrik $d$; momen magnetik $\mu_{\text{eff}}$; medan sejajar vs tegak lurus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E=\pm\sqrt{\left(\frac{\Delta_\Lambda}{2}\right)^2+(dE)^2}+g_J\mu_B M_J B$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi suku $\Lambda$-doubling–Stark lalu tambahkan pergeseran linear Zeeman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat $dE\gg\Delta_\Lambda/2$, pergeseran Stark menjadi linear $\pm dE$ dan molekul terpolarisasi penuh [S2]. Latihan: pada $E=0$, apa bentuk rumus di atas? (jawaban: $\pm\Delta_\Lambda/2+g_J\mu_B M_J B$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada medan sejajar ($\mathbf{E}\parallel\mathbf{B}$).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke aplikasi presisi dan molekul dingin.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek Stark dan Zeeman selalu berinteraksi tanpa tergantung paritas.</p>
  </details>
  <details>
  <summary><h3>B. Pengendalian Frekuensi Resonansi dengan Medan Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa besar pergeseran frekuensi transisi ESR akibat perubahan kecil medan listrik pada molekul polar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai sensitivitas tunalaras listrik $df/dE$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Beda momen dipol efektif antar-tingkat $\Delta d_{\text{eff}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta f=\frac{\Delta d_{\text{eff}} E}{h}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah $d$ ke C·m dan $E$ ke V/m untuk mencari pergeseran dalam MHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: radikal dengan $\Delta d_{\\text{eff}}=0{,}5$ D ($\approx 1{,}67\times 10^{-30}$ C·m) pada $E=1$ kV/cm ($10^5$ V/m) bergeser sebesar $\Delta f\approx 252$ MHz [S2]. Latihan: berapa pergeseran pada $E=100$ V/cm? (jawaban: $25{,}2$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elektroda tegangan tinggi (lihat Buku 16 Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 16 dan Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radikal nonpolar ($d=0$) mengalami efek Stark linear.</p>
  </details>
  <details>
  <summary><h3>C. Efek Paschen–Back Ganda dan Persilangan Tingkat</h3></summary>
  <p><strong>Catatan:</strong> Mengamati kemunculan persilangan tingkat baru ketika efek Zeeman dan Stark sama kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan rasio $dE/(\mu_B B)$ untuk kondisi kompetisi seimbang [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan skala: $1$ D $\cdot$ $1$ kV/cm $\approx 503$ MHz; $1\,\mu_B\cdot 1$ G $\approx 1{,}40$ MHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$dE\approx\mu_B B\iff E(\text{kV/cm})\approx 2{,}78\times 10^{-3}\,B(\text{G})$ (untuk $d=1$ D) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan praktis kV/cm vs Gauss untuk memperkirakan titik kompetisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $d=1$ D dan $B=1000$ G, efek Stark menyamai efek Zeeman di $E\approx 2{,}78$ kV/cm [S2]. Latihan: bila $d=2$ D, berapa medan listrik yang diperlukan untuk menyamai $B=1000$ G? (jawaban: $1{,}39$ kV/cm).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan eksak membutuhkan diagonalisasi matriks Hamiltonian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka efek listrik selalu jauh lebih kecil dari efek magnetik pada molekul polar.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Sinyal Radikal Polar dalam Matriks Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran kecil nilai $g$ dan $a_{\text{iso}}$ akibat medan listrik lokal polaritas pelarut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan konstanta $a_N$ nitroksida di pelarut air (polar) vs heksana (non-polar) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh polaritas pelarut pada struktur resonansi N–O·.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a_N(\text{air})\approx 17{,}1\text{ G};\quad a_N(\text{heksana})\approx 15{,}2\text{ G}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbedaan $a_N$ sebagai indikator polaritas lingkungan mikro radikal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pergeseran $a_N$ sebesar $+1{,}9$ G saat berpindah dari heksana ke air menunjukkan peningkatan kerapatan spin pada nitrogen [S1]. Latihan: jika terukur $a_N=15{,}4$ G, lingkungan lebih bersifat hidrofobik atau hidrofilik? (jawaban: hidrofobik/non-polar).</p>
  <h4>Batas Cakupan</h4>
  <p>Efek ikatan hidrogen juga ikut berkontribusi pada pergeseran $a_N$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi studi nitroksida Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai $a_N$ satu radikal benar-benar tetap di segala jenis pelarut.</p>
  </details>
  <details>
  <summary><h3>E. Peran Radikal Molekul dalam Uji Simetri Fundamental</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung sekilas penggunaan spektrum Zeeman–Stark radikal berat dalam pengukuran batas eEDM (melanjutkan Buku 16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan pemisahan Zeeman presisi tinggi dengan batas uji simetri waktu (T) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Koreksi medan magnet sisa; pembalikan arah medan listrik untuk membedakan $d_e$ dari $\mu_B B$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta E_\pm=2(\mu_{\text{eff}}B\pm d_e E_{\text{eff}})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $\Delta E_+ - \Delta E_-$ untuk mengisolasi sinyal eEDM dari derau medan magnet.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila medan listrik dibalik tanda, kontribusi $\mu_{\text{eff}}B$ tetap sedangkan $d_e E_{\text{eff}}$ berbalik tanda [S2]. Latihan: mengapa eksperimen eEDM memilih molekul dengan $g_J$ sangat kecil? (jawaban: untuk menekan sensitivitas derau medan magnet latar).</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian mendalam berada di Buku 16 Bab 14.B.</p>
  <h4>Keterkaitan</h4>
  <p>Kaitan silang Buku 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peran pembalikan medan listrik dalam memisahkan sinyal simetri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dinamika Reaksi Radikal dan Deteksi In-Situ</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana ESR memantau laju pembentukan dan peluruhan radikal bebas secara waktu-nyata.</p>
  <details>
  <summary><h3>A. Pemantauan Kinetika Peluruhan Orde Satu dan Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti tinggi puncak ESR terhadap waktu pada medan tetap ($B=B_{\text{res}}$) saat reaksi berlangsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan peluruhan orde satu vs rekombinasi dua radikal (orde dua) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Orde satu: $\ln[R]$ linear terhadap $t$; orde dua: $1/[R]$ linear terhadap $t$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orde 1: $[R](t)=[R]_0 e^{-kt}$; Orde 2: $\frac{1}{[R](t)}=\frac{1}{[R]_0}+2k_2 t$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat tinggi sinyal $I(t)$ pada puncak positif turunan pertama selama lebar garis konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika waktu paruh awal $t_{1/2}=10$ s berubah menjadi $20$ s saat konsentrasi awal dipotong setengah, itu tanda khas reaksi orde dua [S1]. Latihan: pada reaksi orde satu dengan $t_{1/2}=10$ s, berapa sisa konsentrasi setelah $30$ s? (jawaban: $12{,}5\\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat wajib: lebar garis tidak berubah sepanjang reaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tinggi sinyal untuk kinetika padahal lebar garis ikut menyempit saat konsentrasi turun.</p>
  </details>
  <details>
  <summary><h3>B. Teknik Penjebakan Spin (Spin Trapping)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan molekul diamagnetik (seperti DMPO atau PBN) untuk menangkap radikal berumur sangat pendek menjadi radikal nitroksida stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi radikal $\cdot\text{OH}$ vs $\cdot\text{OOH}$ dari pasangan $a_N$ dan $a_H$ aduk DMPO [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Aduk DMPO-OH ($1:2:2:1$, $a_N=a_H\approx 14{,}9$ G).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DMPO-OH: $a_N\approx a_H\approx 14{,}9$ G (kuartet $1:2:2:1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio tinggi puncak dan nilai $a_N, a_H$ dengan tabel referensi standar aduk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu nitrogen ($1:1:1$) dan satu proton dengan $a_H=a_N=14{,}9$ G saling bertumpuk menghasilkan tepat 4 garis berasio $1:2:2:1$ [S1]. Latihan: mengapa kuartet DMPO-OH berasio $1:2:2:1$ dan bukan $1:3:3:1$? (jawaban: karena berasal dari tumpang tindih triplet $1:1:1$ dan doublet $1:1$).</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi samping dapat menghasilkan aduk DMPO-OH semu.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pola $1:2:2:1$ selalu berarti 3 proton ekuivalen.</p>
  </details>
  <details>
  <summary><h3>C. Radikal dalam Polimerisasi dan Degradasi Material</h3></summary>
  <p><strong>Catatan:</strong> Menyinggung penggunaan ESR untuk mendeteksi radikal berumur panjang akibat iradiasi UV/gamma pada polimer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung umur simpan atau laju peluruhan radikal terperangkap [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Peran kristalinitas polimer; difusi oksigen masuk matriks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju difusi oksigen membatasi reaksi $\text{R}\cdot+\text{O}_2\to\text{ROO}\cdot$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pantau perubahan faktor $g$ dari radikal alkil ($g\approx 2{,}0025$) ke radikal peroksil ($g_\parallel\approx 2{,}035$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perubahan dari sinyal isotropik sempit ke pola bubuk aksial dengan $g_\\parallel\\approx 2{,}035$ menandakan oksidasi radikal menjadi peroksil [S2]. Latihan: mengapa radikal lebih tahan lama di daerah kristalin dibanding amorf polimer? (jawaban: difusi O$_2$ dan mobilitas rantai jauh lebih lambat).</p>
  <h4>Batas Cakupan</h4>
  <p>Aplikasi industri dibahas ringkas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6.C ke ilmu material.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira radikal yang terbentuk dari UV selalu hilang seketika saat lampu dimatikan.</p>
  </details>
  <details>
  <summary><h3>D. Efek CIDEP (Polarisasi Spin Dinamis Kimiawi)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena langka di mana garis ESR sesaat memancarkan gelombang mikro (emisi) alih-alih menyerap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali inversi populasi transien akibat pasangan radikal (RPM) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Pola A/E (absorpsi medan rendah / emisi medan tinggi) atau E/A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala waktu: $\mu$s sesaat pasca-pulsa laser fotolisis [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dengan menunda waktu baca beberapa pulsa setelah penyinaran untuk melihat kembalinya sinyal absorpsi normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spektrum kuartet metil yang awalnya menunjukkan emisi di sisi kiri dan absorpsi di sisi kanan menandakan polarisasi non-Boltzmann [S2]. Latihan: apakah pola emisi sesaat melanggar hukum termodinamika? (jawaban: tidak, sistem masih jauh dari keseimbangan termal).</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan resolusi waktu cepat (TR-ESR).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya pemahaman dinamika spin non-keseimbangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal negatif sesaat sebagai kesalahan fase instrumen.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan Penanganan Radikal, Pelarut, dan Cryogen</h3></summary>
  <p><strong>Catatan:</strong> Merangkum standar K3 saat menangani sampel radikal bebas, pelarut organik mudah terbakar, nitrogen cair, dan magnet kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bahaya utama ruang laboratorium ESR [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya proyektil logam feromagnetik dekat magnet; bahaya asfiksia N$_2$/He cair; pelindung mata/sarung tangan kriogenik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan dasar: zona bebas logam feromagnetik pada jarak $\ge 1$–$2$ m dari magnet kuat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pemeriksaan saku dan peralatan sebelum mendekati magnet serta pastikan ventilasi ruangan aktif saat mengisi nitrogen cair.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kunci pas baja biasa dapat tertarik kuat ke celah magnet 0,5–1,2 T dan melukai operator atau merusak probe. Latihan: mengapa tabung kuarsa tidak boleh diisi penuh hingga tutup saat dibekukan di N$_2$ cair? (jawaban: pemuaian/tekanan gas terperangkap dapat meledakkan tabung saat dicairkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan edukatif umum; patuhi SOP resmi laboratorium.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi bab terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa ponsel atau kartu magnetik tepat di samping celah magnet.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis Data dan Pemodelan Spektrum Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan alur kerja praktis untuk mengubah data mentah ESR $(B, dI/dB)$ menjadi parameter fisis $g, A, \Delta B_{pp}$.</p>
  <details>
  <summary><h3>A. Koreksi Garis Dasar dan Pengurangan Sinyal Latar</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan sinyal rongga kosong dan kemiringan garis dasar linear sebelum integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai rasio sinyal-terhadap-derau (SNR) spektrum mentah [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan spektrum tabung kosong; koreksi polinomial orde 1–2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{SNR}=\frac{I_{\text{puncak-ke-puncak}}}{\sigma_{\text{derau}}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur tabung kuarsa kosong identik, lalu kurangkan dari spektrum sampel sebelum menghitung integral ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika tinggi sinyal 120 satuan dan simpangan baku derau garis dasar 4 satuan, maka $\\text{SNR}=30$ [S1]. Latihan: berapa kali pengulangan sapuan (*signal averaging*) yang dibutuhkan untuk menaikkan SNR dari 30 ke 60? (jawaban: $4\\times$, karena $\\text{SNR}\\propto\\sqrt{N}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengurangan latar tidak memperbaiki artefak saturasi.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah awal wajib sebelum Bab 7.E dan Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengintegrasi ganda spektrum miring tanpa koreksi garis dasar.</p>
  </details>
  <details>
  <summary><h3>B. Fit Bentuk Garis Lorentzian, Gaussian, dan Voigt</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan model matematis turunan pertama dengan data eksperimental untuk memisahkan dua garis yang bertumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih model garis berdasarkan mekanisme pelebaran dominan [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Turunan Lorentzian $\propto -x/(1+x^2)^2$; turunan Gaussian $\propto -x e^{-x^2/2}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lorentzian: $Y'(x)=-\frac{16x}{(3+x^2)^2}$ (dengan $x=2(B-B_0)/\Delta B_{pp}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa perilaku ekor garis: ekor yang turun lambat menandakan karakter Lorentzian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jarak $x=3$ ($1{,}5\\,\\Delta B_{pp}$ dari pusat), ekor Gaussian turun hampir nol ($\sim 0{,}01$), sedangkan Lorentzian masih nyata ($\sim 0{,}33$) [S1]. Latihan: mekanisme mana yang dominan bila ekor spektrum sangat panjang? (jawaban: homogen/Lorentzian).</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter optimasi kuadrat terkecil dilakukan dengan perangkat lunak analisis standar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kualitas fit hanya dari tinggi puncak tanpa memeriksa residu ekor.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Spektrum Isotropik Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Membangun daftar posisi dan bobot garis hiperhalus dari daftar nilai $a_k$, lalu mengonvolusikannya dengan fungsi bentuk garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kecocokan posisi dan intensitas puncak antara model dan eksperimen [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Daftar inti $(n_k, I_k, a_k)$; konvolusi dengan garis turunan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$Y'_{\text{sim}}(B)=\sum_j w_j\,L'(B-B_j,\Delta B_{pp})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari konstanta terbesar ke terkecil, lalu sesuaikan $\Delta B_{pp}$ hingga puncak kecil teresolusi cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spektrum radikal dengan 1 garis N (15 G) dan 1 garis H (15 G) yang bertumpuk menghasilkan 4 garis berasio $1:2:2:1$ [S1]. Latihan: bila $a_H$ diubah menjadi 10 G, berapa jumlah garis yang terpisah sempurna? (jawaban: 6 garis sama kuat).</p>
  <h4>Batas Cakupan</h4>
  <p>Batas pada simulasi orde satu isotropik.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keabsahan interpretasi Bab 5 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah terlalu banyak parameter bebas sehingga terjadi *overfitting*.</p>
  </details>
  <details>
  <summary><h3>D. Perambatan Ketidakpastian pada Faktor g dan Konstanta A</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat $\delta g$ dari ketidakpastian pembacaan medan $\delta B$ dan frekuensi $\delta\nu$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan rumus ralat relatif $\delta g/g=\sqrt{(\delta\nu/\nu)^2+(\delta B/B)^2}$ [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ralat sistematis kalibrasi medan vs ralat acak SNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\frac{\delta g}{g}=\sqrt{\left(\frac{\delta\nu}{\nu}\right)^2+\left(\frac{\delta B}{B}\right)^2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan galat instrumen masing-masing dan tentukan sumber galat dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di pita X ($\nu=9{,}5000\pm 0{,}0005$ GHz, $B=3390{,}0\pm 0{,}5$ G), $\delta\nu/\nu\approx 5\times 10^{-5}$ dan $\delta B/B\approx 1{,}5\times 10^{-4}$, sehingga $\delta g\approx 0{,}0003$ [S1]. Latihan: sumber mana yang dominan? (jawaban: ketidakpastian medan magnet $\delta B$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup galat pemodelan Hamiltonian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin pelaporan data ilmiah yang jujur.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan faktor $g$ hingga 6 angka desimal padahal $\delta B=1$ G.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Cek Kewarasan Interpretasi Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lima cek cepat sebelum menyimpulkan struktur radikal dari spektrum ESR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan cek: (1) posisi $g$ wajar, (2) jumlah garis & rasio, (3) lebar total $W$, (4) simetri pusat, (5) efek modulasi/daya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Checklist validasi lima langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan cepat: radikal organik umumnya $g=2{,}002$–$2{,}006$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan checklist pada setiap spektrum baru yang dianalisis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah radikal karbon organik tampak di $g=2{,}30$, curigai kontaminasi ion logam transisi seperti $\text{Cu}^{2+}$ atau kesalahan baca frekuensi [S1]. Latihan: apa yang harus dicek pertama kali jika semua garis tampak tumpul dan datar? (jawaban: amplitudo modulasi dan kejenuhan daya).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan umum analisis spektrum CW.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan Bab 14–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil otomatis perangkat lunak tanpa memeriksa kewarasan nilai $g$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Molekul Paramagnetik dan Radikal Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tabel pembanding parameter fisik penting ($S$, $g$, $a_{\text{iso}}$, $\Delta B_{pp}$, dan kestabilan) antar-kelompok sistem.</p>
  <details>
  <summary><h3>A. Perbandingan Radikal Organik Stabil vs Transien</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan DPPH, TEMPO, radikal metil, dan radikal hidroksil dalam hal umur hidup dan bentuk garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih radikal acuan yang cocok untuk kalibrasi vs percobaan kinetika [S1].</p>
  <h4>Poin bahasan</h4>
  <p>DPPH (padat stabil, 1 garis sempit); TEMPO (larutan, 3 garis); $\cdot\text{OH}$ (transien, perlu DMPO).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DPPH: $g=2{,}0036$; $\Delta B_{pp}\approx 1{,}5\text{–}2$ G (padat) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kebutuhan eksperimen (kalibrasi $g$, spin-labeling, atau deteksi stres oksidatif) dengan radikal yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: DPPH dalam larutan encer menunjukkan 5 garis ($1:2:3:2:1$) akibat dua nitrogen hampir ekuivalen, sedangkan serbuk padatnya satu garis tajam karena <em>exchange narrowing</em> [S1]. Latihan: radikal mana yang dipakai untuk menangkap $\cdot\text{OH}$ berumur pendek? (jawaban: DMPO).</p>
  <h4>Batas Cakupan</h4>
  <p>Data kisaran tipikal suhu ruang.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan DPPH padat yang terlalu lama terpapar cahaya sebagai standar jumlah spin absolut.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Ion Logam Transisi S=1/2 hingga S=5/2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan nilai $g$, konstanta $A$, dan kebutuhan suhu ukur bagi $\text{VO}^{2+}$, $\text{Cu}^{2+}$, $\text{Fe}^{3+}$, dan $\text{Mn}^{2+}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa $\text{VO}^{2+}$ ($S=1/2, I=7/2$) memiliki 8 garis sedangkan $\text{Mn}^{2+}$ memiliki 6 garis [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Aturan $2I+1$: $^{51}$V ($I=7/2$, 8 garis), $^{63}$Cu ($I=3/2$, 4 garis), $^{55}$Mn ($I=5/2$, 6 garis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah garis hiperhalus: $N=2I+1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah garis utama untuk membedakan spesies ion logam dalam sampel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika teramati 8 garis berjarak $\sim 100$ G pada suhu ruang, itu tanda kuat ion vanadil $\text{VO}^{2+}$ [S2]. Latihan: berapa garis hiperhalus untuk $^{63}\text{Cu}^{2+}$ ($I=3/2$)? (jawaban: 4 garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Isotop berbeda dengan kelimpahan signifikan dapat menggandakan garis (mis. $^{63}$Cu/$^{65}$Cu).</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan Bab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah garis ditentukan oleh spin elektron $S$ alih-alih spin inti $I$.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Kasus Hund (a) vs (b) dalam Medan Magnet</h3></summary>
  <p><strong>Catatan:</strong> Merangkum beda respons Zeeman antara NO ($^2\Pi$), OH ($^2\Pi$), dan radikal $^2\Sigma$ seperti CN/CaF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan di sekitar medan berapa resonansi pita X muncul pada masing-masing molekul [S2].</p>
  <h4>Poin bahasan</h4>
  <p>NO $^2\Pi_{3/2}$ ($g_J=0{,}80$); radikal $^2\Sigma$ ($g\approx 2{,}00$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{res}}=\frac{h\nu}{g_{\text{eff}}\mu_B}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $g_J$ kasus (a) untuk $\Pi$ dan $g_e\approx 2$ untuk $\Sigma$ pada medan pita X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada 9,5 GHz, radikal CN ($^2\Sigma$) beresonansi di $339$ mT sedangkan NO ($^2\Pi_{3/2}, J=3/2$) di $848$ mT [S2]. Latihan: mengapa subtingkat NO $^2\Pi_{1/2}$ tidak tampak di 848 mT? (jawaban: karena $g_J\approx 0$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan percampuran keadaan jauh.</p>
  <h4>Keterkaitan</h4>
  <p>Ringkasan Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu nilai $g=2$ untuk semua radikal fasa gas.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Satuan Medan dan Energi dalam Literatur ESR</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan tabel konversi tepat antara G, mT, MHz, dan $\text{cm}^{-1}$ untuk $g=g_e$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi secara akurat antara satuan jurnal kimia (mT/G) dan fisika (MHz/$\text{cm}^{-1}$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>1 mT = 10 G; 1 G $\approx 2{,}802$ MHz; 1 mT $\approx 28{,}02$ MHz; 1 $\text{cm}^{-1}\approx 29{,}979$ GHz.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$a(\text{MHz})=13{,}996\,g\,a(\text{mT})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu faktor $g/2$ bila $g$ jauh berbeda dari $2{,}0023$ saat mengonversi mT ke MHz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk $\text{Cu}^{2+}$ dengan $g_\parallel=2{,}26$, kopling $A_\parallel=18$ mT setara $13{,}996\times 2{,}26\times 18\approx 569$ MHz [S1]. Latihan: konversi 10 mT pada $g=2{,}00$ ke MHz (jawaban: $\approx 280$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $28{,}02$ MHz/mT hanya tepat saat $g=2{,}0023$.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan konversi di seluruh bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor 28 MHz/mT untuk ion logam dengan $g=2{,}26$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Batas Keabsahan Model Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengulas kondisi ketika pendekatan *spin Hamiltonian* standar perlu diperluas dengan suku orde tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi gejala anomali (garis terlarang, pergeseran ekstrem, relaksasi terlalu cepat) [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Tanda kegagalan model sederhana: $D\sim h\nu$, $A\sim h\nu$, atau kopling pertukaran kuat antar-molekul.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria model sederhana: $A, D \ll h
u$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio $A/(h\nu)$ dan $D/(h\nu)$ sebelum memakai rumus perturbasi orde satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pita X (9,5 GHz $\approx 3400$ G), ion dengan $D=5000$ G ($D>h\nu$) tidak bisa diperlakukan dengan perturbasi orde satu [S2]. Latihan: cara eksperimental apa yang mengembalikan kondisi $D\ll h\nu$? (jawaban: pindah ke pita frekuensi lebih tinggi seperti pita W atau 240 GHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi batas konseptual Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menuju studi kesalahan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus orde satu pada sistem $D>h\nu$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Konseptual dan Studi Diagnostik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas jebakan analisis spektrum Zeeman molekul dan ESR yang paling sering muncul di buku teks dan laboratorium.</p>
  <details>
  <summary><h3>A. Salah Membaca Pusat Garis dan Lebar Garis Turunan Pertama</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan mengambil puncak positif sebagai $B_{\text{res}}$ atau mengambil FWHM sebagai $\Delta B_{pp}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung koreksi faktor $\sqrt{3}$ (Lorentzian) antara $\Delta B_{pp}$ dan FWHM [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Titik potong nol = pusat garis; puncak positif–negatif = $\Delta B_{pp}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B_{\text{FWHM}}=\sqrt{3}\,\Delta B_{pp}$ (Lorentzian) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu apakah grafik yang diberikan berupa serapan $A(B)$ atau turunan pertama $dA/dB$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila puncak positif di 3389 G dan negatif di 3391 G, maka $B_{\\text{res}}=3390$ G dan $\Delta B_{pp}=2{,}0$ G (FWHM $=3{,}46$ G) [S1]. Latihan: berapa $g$ bila frekuensi 9,500 GHz dan $B_{\\text{res}}=3390$ G? (jawaban: $2{,}0030$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asimetri fasa atau *dispersion mixing* dapat menggeser titik potong nol.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur nilai $\Delta B_{pp}$ langsung ke rumus FWHM tanpa faktor $\sqrt{3}$.</p>
  </details>
  <details>
  <summary><h3>B. Mengira Sinyal Negatif atau Sinyal Tabung sebagai Radikal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi garis latar kuarsa ($\text{E}'$ center akibat radiasi) atau pengotor besi/mangan dalam rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sinyal sejati sampel dari artefak dengan uji tabung kosong [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Garis latar sangat tajam ($g\approx 2{,}0005$) dari kaca kuarsa iradiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji wajib: spektrum bersih = spektrum sampel $-$ spektrum tabung kosong [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Putar posisi tabung sampel di dalam rongga untuk melihat apakah artefak berubah bentuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal tajam tunggal di $g=2{,}0005$ yang tidak hilang setelah sampel dikeluarkan berasal dari pusat cacat kuarsa [S1]. Latihan: bagaimana cara mencegah kontaminasi $\text{O}_2$ cair saat pendinginan? (jawaban: tutup rapat tabung dan bilas dengan gas N$_2$ atau Ar kering).</p>
  <h4>Batas Cakupan</h4>
  <p>Kebersihan tabung sangat penting untuk sampel berkonsentrasi nanomolar.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganalisis sinyal latar rongga seolah-olah radikal biologis baru.</p>
  </details>
  <details>
  <summary><h3>C. Salah Menghitung Konstanta Hiperhalus pada Multiplet Bertumpuk</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kebingungan ketika dua atau lebih konstanta kopling hampir sama atau kelipatan bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pola kuartet $1:3:3:1$ (3 H ekuivalen) dari $1:2:2:1$ (1 N + 1 H dengan $a_N=a_H$) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Analisis rasio tinggi puncak dan uji simulasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Triplet $1:1:1$ $\otimes$ doublet $1:1$ = kuartet $1:2:2:1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa perbandingan tinggi puncak dalam terhadap puncak luar (2:1 vs 3:1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika rasio tinggi keempat garis sama-jarak terukur $1{,}0 : 2{,}1 : 2{,}0 : 0{,}9$, lebih mungkin berasal dari 1 N + 1 H daripada 3 H ekuivalen [S1]. Latihan: bagaimana memastikan dengan pita frekuensi berbeda? (ganti isotop $^{14}$N ke $^{15}$N yang mengubah 3 garis menjadi 2 garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Substitusi isotop ($\text{H}\to\text{D}$) adalah cara paling pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 5.B dan Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh kuartet sama-jarak harus berasio $1:3:3:1$.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan Pelebaran Modulasi dan Kejenuhan Daya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana daya atau modulasi berlebih menyembunyikan struktur hiperhalus halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun uji cepat penurunan daya (20 dB) dan modulasi ($0{,}1$ G) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Uji resolusi: jika garis pecah menjadi multiplet baru saat modulasi diturunkan, sebelumnya terjadi *overmodulation*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{mod,aman}}\le 0{,}2\,\Delta B_{pp}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lakukan satu sapuan uji berdaya rendah dan modulasi kecil pada sampel baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sinyal singlet lebar 3 G pada $B_{\\text{mod}}=2$ G bisa terpecah menjadi 5 garis terpisah saat $B_{\\text{mod}}$ diturunkan ke $0{,}1$ G [S1]. Latihan: bila $T_1$ meningkat $10\\times$ saat didinginkan, daya maksimum aman harus diturunkan berapa kali? (jawaban: $10\\times$, atau $-10$ dB).</p>
  <h4>Batas Cakupan</h4>
  <p>Trade-off antara SNR dan resolusi garis.</p>
  <h4>Keterkaitan</h4>
  <p>Koreksi langsung Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan daya dan modulasi sekaligus lalu melaporkan spektrum sebagai singlet murni.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Kegagalan Interpretasi Zeeman Molekul</h3></summary>
  <p><strong>Catatan:</strong> Merangkum 5 kesalahan terbesar pada teori efek Zeeman molekul dan solusinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa: (1) kasus Hund (a) vs (b), (2) faktor $g_J$ vs $g_e$, (3) konversi G/mT/MHz, (4) efek orde dua, (5) pelanggaran batas cakupan [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Checklist konseptual 5 butir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek utama: $g_J$ kasus (a) untuk $^2\Pi$ dan $g_e$ Paschen–Back untuk $^2\Sigma$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa lima butir ini sebelum menyelesaikan latihan terpadu Bab 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memakai $g=2{,}00$ untuk menghitung $B_{\\text{res}}$ molekul NO $^2\\Pi_{3/2}$ akan meleset sekitar 5090 G di pita X [S2]. Latihan: berapa faktor rasio kesalahan tersebut? (jawaban: $2{,}00/0{,}80=2{,}5\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist untuk teori dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi menuju Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah molekul dalam keadaan $\Pi$ atau $\Sigma$ sebelum memakai $g=2$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan Terpadu dan Soal Uji Pemahaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan lima paket latihan numerik lengkap beserta kunci jawaban eksplisit untuk menguji seluruh konsep Buku 17.</p>
  <details>
  <summary><h3>A. Latihan 1: Skala Energi Zeeman dan Faktor g Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi resonansi ESR pita X dan Q serta faktor $g_J$ NO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung $B_{\text{res}}$ untuk radikal $g=2{,}005$ pada 9,5 GHz dan 34 GHz serta $g_J$ keadaan $^2\Pi_{5/2}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan $\mu_B/h=13{,}996$ GHz/T dan rumus Hund (a).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{res}}=\frac{h\nu}{g\mu_B}$; $g_J=\frac{(\Lambda+2\Sigma)\Omega}{J(J+1)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berturut-turut untuk kedua frekuensi lalu bandingkan selisih medan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: pada 9,5 GHz, $B_{\text{res}}=9{,}5/(2{,}005\times 13{,}996)=0{,}3385$ T ($3385$ G); pada 34 GHz, $B_{\text{res}}=1{,}2116$ T ($12\,116$ G) [S2]. Latihan: hitung $g_J$ untuk $^2\Pi_{3/2}$ di $J=5/2$ ($\Lambda=1,\Sigma=+1/2,\Omega=3/2$) (jawaban: $3/(2{,}5\times 3{,}5)=0{,}343$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan suku rotasi inti $\mu_N$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasukkan $J$ atau $\Omega$ pada penyebut $J(J+1)$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan 2: Analisis Pola Hiperhalus Radikal Organik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah garis, lebar total, dan posisi puncak dari daftar konstanta kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis radikal dengan 1 inti $^{14}$N ($a_N=16{,}0$ G) dan 3 proton ekuivalen ($a_H=4{,}0$ G) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Pusat medan $B_0=3390$ G.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$N=(2I_N+1)(2n_H I_H+1)$; $W=2a_N+3a_H$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah garis, lebar total $W$, dan posisi garis terluar kiri dan kanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $N=3\times 4=12$ garis; $W=2(16{,}0)+3(4{,}0)=44{,}0$ G; garis terluar di $3390-22=3368$ G dan $3390+22=3412$ G [S1]. Latihan: berapa jarak antara garis ke-1 dan ke-2 dari kiri? (jawaban: $a_H=4{,}0$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi resolusi sempurna tanpa tumpang tindih.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengalikan faktor $2I$ untuk $^{14}$N ($I=1$) dengan proton ($I=1/2$).</p>
  </details>
  <details>
  <summary><h3>C. Latihan 3: Pola Bubuk Aksial dan Konversi Satuan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi $B_\parallel$ dan $B_\perp$ serta $g_{\text{iso}}$ dari spektrum padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi kompleks dengan $g_\parallel=2{,}240$, $g_\perp=2{,}060$ pada pita X (9,500 GHz) [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Konversi 1 T = $10^4$ G; $g_{\text{iso}}=(g_\parallel+2g_\perp)/3$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_\parallel=\frac{h\nu}{g_\parallel\mu_B}$; $B_\perp=\frac{h\nu}{g_\perp\mu_B}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $B_\parallel$, $B_\perp$, rentang $\Delta B$, dan $g_{\text{iso}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $B_\parallel=3030$ G, $B_\perp=3295$ G, rentang $265$ G, dan $g_{\text{iso}}=2{,}120$ [S1]. Latihan: berapa rentang $\Delta B$ bila diukur pada pita Q (34,0 GHz)? (jawaban: $\approx 948$ G).</p>
  <h4>Batas Cakupan</h4>
  <p>Pola aksial murni tanpa kopling hiperhalus logam.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6 dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $g_{\text{iso}}=(g_\parallel+g_\perp)/2$ (lupa bobot 2 untuk $g_\perp$).</p>
  </details>
  <details>
  <summary><h3>D. Latihan 4: Relaksasi T2, FWHM, dan Gema Spin</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $T_2$ dari garis Lorentzian CW dan memeriksa peluruhan gema pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis garis Lorentzian $\Delta B_{pp}=0{,}50$ G [S1].</p>
  <h4>Poin bahasan</h4>
  <p>$\gamma_e=1{,}761\times 10^{11}$ rad/(s·T).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B_{\text{FWHM}}=\sqrt{3}\,\Delta B_{pp}$; $T_2=\frac{2}{\sqrt{3}\,\gamma_e\Delta B_{pp}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung FWHM dan $T_2$, lalu tentukan waktu $2\tau$ saat tinggi gema turun ke $1/e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: FWHM $=0{,}866$ G; $T_2=131$ ns; titik $1/e$ gema terjadi pada $2\tau=131$ ns ($\tau=65{,}5$ ns) [S1]. Latihan: bila lebar garis naik menjadi $2{,}0$ G (akibat O$_2$), berapa $T_2$ baru? (jawaban: $\approx 32{,}8$ ns).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi garis murni homogen Lorentzian.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7 dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik $1/e$ gema terjadi pada $\tau=T_2$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan 5: Konsentrasi Spin dan Perhitungan Jarak DEER</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak antar dua radikal dari frekuensi osilasi dipolar DEER.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jarak $r$ untuk $\nu_{dd}=0{,}813$ MHz [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta $\nu_{dd}r^3=52{,}04$ MHz·nm³.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r=\left(\frac{52{,}04\ \text{MHz}\cdot\text{nm}^3}{\nu_{dd}(\text{MHz})}\right)^{1/3}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $52{,}04$ dengan $\nu_{dd}$ lalu tarik akar pangkat tiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh &amp; kunci: $52{,}04/0{,}813=64{,}0\ \text{nm}^3$, akarnya $r=4{,}00$ nm [S2]. Latihan: berapa $\nu_{dd}$ jika jarak menyempit menjadi $2{,}00$ nm? (jawaban: $6{,}51$ MHz).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sudut $\theta=90^\circ$ (puncak utama pola Pake).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar kuadrat alih-alih akar pangkat tiga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Rangkuman Rumus Kunci dan Glosarium Istilah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun seluruh persamaan inti Zeeman molekul serta glosarium resmi Bahasa Indonesia–Inggris.</p>
  <details>
  <summary><h3>A. Lembar Rumus Ringkas Zeeman Molekul dan ESR</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun delapan rumus paling sering dipakai dari Bab 1 hingga Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan rumus resonansi CW, $g_J$ Hund (a), hiperhalus, dan relaksasi [S1].</p>
  <h4>Poin bahasan</h4>
  <p>$\Delta E=g\mu_B B$, $g_J$, $a_{\text{iso}}$, $g_{\text{eff}}(\theta)$, $\Delta B_{pp}$, $T_2$, $V(2\tau)$, $\nu_{dd}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_{\text{res}}=\frac{h\nu}{g\mu_B}$; $g_x=g_{\text{std}}\frac{B_{\text{std}}}{B_x}$; $T_2=\frac{2}{\sqrt{3}\gamma_e\Delta B_{pp}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan lembar ini sebagai acuan cepat saat menganalisis data atau ujian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji cepat $13{,}996\times 2{,}0023\times 0{,}34=9{,}53$ GHz [S1]. Latihan: sebutkan syarat modulasi aman CW (jawaban: $B_{\text{mod}}\le 0{,}2\,\Delta B_{pp}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan penurunan rinci di bab terkait.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus $g=2$ untuk kasus Hund (a) $\Pi$.</p>
  </details>
  <details>
  <summary><h3>B. Glosarium Istilah Inti Bahasa Indonesia–Inggris</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan istilah standar agar pembaca lancar membaca literatur jurnal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan istilah *hyperfine splitting*, *zero-field splitting*, *motional narrowing*, dan *spin trapping* [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Resonansi spin elektron (ESR/EPR), pembelahan hiperhalus, pembelahan medan nol, perataan gerak, penjebakan spin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format: istilah baku — <em>istilah Inggris</em> — simbol/satuan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan glosarium secara konsisten dalam penulisan naskah buku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perataan gerak (<em>motional narrowing</em>) terjadi ketika $\tau_c\Delta\omega\ll 1$. Latihan: apa padanan Inggris untuk pembelahan medan nol? (jawaban: <em>zero-field splitting</em>, ZFS).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada istilah utama Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung seluruh bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerjemahkan *zero-field splitting* tanpa menyertakan konteks $S\ge 1$.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Kesiapan Pembaca</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan 5 kriteria penguasaan inti sebelum beralih ke cabang Fotonika dan Serat Optik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengecek penguasaan perhitungan $B_{\text{res}}$, pola hiperhalus, $g_{\text{iso}}$, $T_2$, dan jarak DEER [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambang kesiapan: minimal 4 dari 5 latihan Bab 16 terjawab benar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor = jumlah soal Bab 16 benar (0–5) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali bab yang masih memunculkan kesalahan faktor $\sqrt{3}$ atau $\ln 2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila salah menghitung $g_x$ dengan membalik rasio $B_x/B_{\text{std}}$, ulangi Bab 9.C. Latihan: sebutkan dua konsep Bab 17 yang paling berguna bagi spektroskopi instrumen (jawaban: saturasi daya dan modulasi medan).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat evaluasi diri mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan menuju Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melangkah ke instrumen ESR tanpa memahami fisika $T_1, T_2$, dan bentuk garis.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Referensi Cepat Inti Spin Umum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai spin $I$, kelimpahan alami, dan jumlah garis $2I+1$ untuk inti yang paling sering muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih nilai $I$ yang benar untuk $^1$H, $^2$D, $^{13}$C, $^{14}$N, $^{15}$N, $^{19}$F, $^{31}$P, $^{63}$Cu, $^{55}$Mn [S2].</p>
  <h4>Poin bahasan</h4>
  <p>$^1$H, $^{13}$C, $^{15}$N, $^{19}$F, $^{31}$P ($I=1/2$); $^2$D, $^{14}$N ($I=1$); $^{63}$Cu ($I=3/2$); $^{55}$Mn ($I=5/2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inti $I=0$ ($^{12}$C, $^{16}$O, $^{32}$S) tidak memberikan pembelahan hiperhalus [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kelimpahan isotop alami untuk memahami kemunculan garis satelit lemah (mis. $^{13}$C 1,1%).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satelit $^{13}$C di sekitar garis organik kuat hanya memiliki intensitas $\sim 0{,}55\%$ per sisi (setengah dari 1,1%) [S2]. Latihan: berapa garis hiperhalus bila $^{14}$N diganti $^{15}$N? (jawaban: dari 3 menjadi 2 garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya inti paling umum di kimia/fisika molekul.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung Bab 5 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $^{12}$C dan $^{16}$O memecah garis ESR.</p>
  </details>
  <details>
  <summary><h3>E. Panduan Mengatasi Spektrum Kompleks Secara Sistematis</h3></summary>
  <p><strong>Catatan:</strong> Memberi resep empat langkah: identifikasi simetri, kelompokkan garis besar ke kecil, verifikasi $W$, lalu simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan alur dekomposisi multiplet pada spektrum nyata [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Tahap 1: pusat $g$; Tahap 2: $a_{\max}$; Tahap 3: $a_{\text{kecil}}$; Tahap 4: lebar garis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan konsistensi: $\sum w_k = 100\%$ intensitas total [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pensil/kertas untuk membangun pohon pemisahan dari garis terluar sebelum memakai perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak dua garis paling luar di sisi kiri langsung mengungkapkan konstanta kopling terkecil yang teresolusi [S1]. Latihan: dari mana asal konstanta terbesar pada pola 6 garis ($3\\times 2$)? (jawaban: selisih pusat triplet atau separuh rentang dua doublet terluar).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada spektrum isotropik teresolusi baik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teknis sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak konstanta kecil terlebih dulu sebelum memisahkan multiplet terbesar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis, Estafet Bidang, dan Pustaka Primer</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menandai tuntasnya rumpun Fisika Molekul dan menjembatani pembaca menuju cabang Fotonika dan Serat Optik serta cabang Spektroskopi.</p>
  <details>
  <summary><h3>A. Peta Sintesis Rumpun Fisika Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 17 sebagai penutup rumpun Fisika Molekul setelah pembahasan ikatan, rotasi–vibrasi, dan molekul ultradingin (Buku 16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun keterkaitan antar-buku dalam rumpun Fisika Molekul [S2].</p>
  <h4>Poin bahasan</h4>
  <p>Ikatan &amp; struktur $\to$ spektroskopi rovibrasional $\to$ molekul ultradingin (Buku 16) $\to$ Zeeman &amp; ESR (Buku 17).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur rumpun: Buku 10–15 $\to$ Buku 16 $\to$ Buku 17 (selesai) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta ini untuk meninjau kesinambungan konsep di seluruh seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konstanta rotasi $B_0$ dari awal rumpun terus digunakan baik pada kontrol dipol Buku 16 maupun kopling spin-rotasi Buku 17 [S2]. Latihan: buku mana yang membahas pembentukan molekul polar ultradingin lewat STIRAP? (jawaban: Buku 16).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum struktur rumpun.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rumpun Fisika Molekul.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang pembahasan mekanisme ikatan kovalen dasar.</p>
  </details>
  <details>
  <summary><h3>B. Jembatan ke Cabang Spektroskopi (Instrumen ESR)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan topik instrumentasi yang sengaja disisihkan Buku 17 untuk cabang Spektroskopi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan perbedaan cakupan teori spin (Buku 17) vs perangkat keras spektrometer [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Cabang Spektroskopi: sumber gelombang mikro, rongga resonansi, deteksi <em>lock-in</em>, dan ESR pulsa lanjutan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas jelas: fisika tingkat energi di Buku 17; rekayasa alat di cabang Spektroskopi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk cabang Spektroskopi ketika merancang atau mengoperasikan alat fisik di laboratorium.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan cara menghitung faktor kualitas $Q$ rongga TE$_{102}$ masuk cabang Spektroskopi, bukan Buku 17 [S1]. Latihan: apakah perhitungan $g_x$ dari DPPH masuk Buku 17? (jawaban: ya, Bab 9.C).</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan antarcabang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ke cabang terkait.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur fisika spin dengan manual operasional satu merek alat.</p>
  </details>
  <details>
  <summary><h3>C. Transisi ke Rumpun Berikutnya: Fotonika dan Serat Optik (Buku 18)</h3></summary>
  <p><strong>Catatan:</strong> Menandai perpindahan estafet menuju buku pertama rumpun Fotonika dan Serat Optik (`Buku 18`).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan pergeseran fokus dari resonansi spin GHz ke foton optik dan pandu gelombang [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Dari energi spin ($\sim 10$ GHz) menuju foton optik ($\sim 200$–$700$ THz) dan mode pandu gelombang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet resmi: Buku 17 (Fisika Molekul) $\to$ Buku 18 (Fotonika dan Serat Optik) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Siapkan kembali konsep gelombang EM vakum dan indeks bias sebelum membuka Buku 18.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila Buku 17 memakai gelombang mikro untuk membalik spin elektron, Buku 18 memakai foton inframerah $\sim 1550$ nm untuk membawa informasi melalui serat optik [S1]. Latihan: berapa rasio frekuensi 193 THz (1550 nm) terhadap pita X 9,5 GHz? (jawaban: $\approx 20\,300\\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengambil alih materi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Penanda tuntasnya Rumpun Fisika Molekul.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fotonika adalah kelanjutan langsung spektroskopi ESR.</p>
  </details>
  <details>
  <summary><h3>D. Rekomendasi Topik Proyek Akhir Mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyarankan tiga mini-proyek analisis data menggunakan rumus Bab 1–16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang proyek simulasi pola hiperhalus, pola bubuk aksial, atau kurva kejenuhan daya [S1].</p>
  <h4>Poin bahasan</h4>
  <p>Proyek 1: pohon pemisahan naftalena; Proyek 2: plot pola bubuk $g_\parallel, g_\perp$; Proyek 3: regresi $T_1, T_2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target luaran: laporan analisis 3 halaman lengkap dengan ralat $\delta g$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu mini-proyek sesuai minat (kimia radikal, material padat, atau fisika spin).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Proyek 1, hitung posisi ke-25 garis anion naftalena dan cocokkan lebar total $27{,}12$ G [S1]. Latihan: besaran apa yang wajib dilaporkan bersama nilai $g$ hasil proyek? (jawaban: ketidakpastian $\delta g$ dan frekuensi ukur $\nu$).</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek edukatif berbasis data literatur/simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan praktis pembaca.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun laporan tanpa memeriksa satuan mT vs G.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Bacaan Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Mencantumkan dua rujukan utama terverifikasi yang menjadi tulang punggung seluruh Buku 17.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjuk bab yang sesuai di `[S1]` dan `[S2]` untuk pendalaman [S1][S2].</p>
  <h4>Poin bahasan</h4>
  <p>[S1] Banwell &amp; McCash (1994) bab ESR/Spin Resonance; [S2] Haken &amp; Wolf (1995) bab ESR dan Zeeman.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pustaka terverifikasi: [S1] ISBN <code>978-0-07-707976-5</code>; [S2] ISBN <code>978-3-662-03077-6</code> [S1][S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari [S1] untuk intuisi pola garis hiperhalus, lanjutkan ke [S2] untuk perumusan tensor dan kopling Hund.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk memperdalam aturan seleksi dan pola multiplet radikal organik, baca bab <em>Spin Resonance Spectroscopy</em> pada [S1]. Latihan: rujukan mana yang paling lengkap membahas efek Zeeman molekul diatomik? (jawaban: [S2] Haken &amp; Wolf).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencantumkan buku teks yang benar-benar dirujuk di seluruh subbab.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Blueprint Buku 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan nomor ISBN atau tahun terbit yang tidak terverifikasi.</p>
  </details>
</details>
