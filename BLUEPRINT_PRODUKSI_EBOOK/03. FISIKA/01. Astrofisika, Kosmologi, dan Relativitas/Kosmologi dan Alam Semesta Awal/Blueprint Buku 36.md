<h1>Inflasi dan Semesta Awal: Menyemai Anisotropi</h1>
<p><strong>Bidang:</strong> 03. Fisika<br>
<strong>Cabang:</strong> 01. Astrofisika, Kosmologi, dan Relativitas<br>
<strong>Rumpun:</strong> Kosmologi dan Alam Semesta Awal<br>
<strong>Nomor &amp; Berkas:</strong> Buku 36 — <code>Blueprint Buku 36.md</code><br>
<strong>Level Pembaca:</strong> Mahasiswa fisika/astronomi tingkat sarjana atas, peneliti pemula, dan pembaca sains teknis yang menguasai kalkulus multivariabel, mekanika klasik, serta pengantar relativitas umum dan kosmologi.<br>
<strong>Pendekatan &amp; Bahasa:</strong> Bahasa Indonesia baku dengan istilah teknis astrofisika/kosmologi standar dalam kurung miring bila diperlukan; seluruh penurunan fisis menggunakan satuan SI atau satuan natural kosmologi ($c = \hbar = 1$, $M_\text{Pl} = (8\pi G)^{-1/2} \approx 2{,}435\times 10^{18}\text{ GeV}$) yang dinyatakan secara eksplisit.</p>
<h2>Daftar Bab Buku 36</h2>
<p><strong>Batas Cakupan:</strong> Buku ini membahas masalah horizon, kerataan, dan monopol pada Big Bang Panas standar; geometri de Sitter dan inflasi sebagai solusi terpadu; evolusi paradigma inflasi (Starobinsky, lama, baru, kaotik); dinamika medan skalar inflaton dan pendekatan <em>slow-roll</em> ($\epsilon, \eta, \xi^2, N$); skala energi inflasi; gambaran pengantar fluktuasi kuantum ruang de Sitter dan pembekuan perturbasi kelengkungan primordial $\mathcal{R}$; prediksi observabel utama ($n_s, \alpha_s, r, n_t$, batas Lyth, relasi konsistensi); pemanasan ulang (<em>reheating</em> dan <em>preheating</em>); katalog model utama (Starobinsky $R^2$, Higgs, $\alpha$-attractor, monomial, <em>natural</em>, <em>hilltop</em>); non-Gaussianitas primordial ($f_\text{NL}$) dan isokurvatur; inflasi medan jamak dan <em>curvaton</em>; isu konseptual (inflasi abadi, <em>measure problem</em>, teorema BGV, syarat awal); status observasi Planck 2018 dan BICEP/Keck (BK18); serta alternatif non-inflasi (ekpirotik, <em>matter bounce</em>, <em>string gas</em>) dan misi masa depan (LiteBIRD, CMB-S4). <strong>TIDAK</strong> membahas termodinamika relativistik abstrak (ranah Bidang 01 Matematika), <strong>TIDAK</strong> menurunkan teori medan kuantum penuh pada ruang melengkung (cabang Fisika Kuantum), <strong>TIDAK</strong> mengulang kronologi global era kosmik (Buku 33), bukti observasi Big Bang Panas dan <em>Hubble tension</em> penuh (Buku 34), fisika rekombinasi/spektrum sudut $C_\ell$ CMB (Buku 35), maupun reaksi nuklir ringan epoch ±100 detik (Buku 37).</p>
<details>
<summary><h2>Bab 1: Teka-Teki Kosmologi Big Bang Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif mengapa model Big Bang Panas standar memerlukan penyesuaian halus ekstrem pada syarat awal—masalah horizon, masalah kerataan, masalah monopol magnetik, dan ketiadaan mekanisme benih struktur—sebelum memperkenalkan inflasi sebagai solusi terpadu. Pembahasan kronologi global era kosmik diserahkan ke Buku 33, sedangkan bukti observasi Big Bang Panas tetap menjadi ranah Buku 34.</p>
  <details>
  <summary><h3>A. Masalah Horizon dan Kausalitas pada Permukaan Hamburan Terakhir</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ketidaksesuaian skala kausal saat rekombinasi dibandingkan sudut langit CMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran sudut horizon partikel saat rekombinasi dan membuktikan bahwa langit CMB terbagi atas ribuan wilayah yang secara kausal terpisah dalam Big Bang Panas standar.</p>
  <h4>Poin bahasan</h4><p>Jarak kausal komoving sejak awal ekspansi; ukuran sudut horizon suara dan horizon partikel di $z \approx 1090$; keseragaman suhu CMB pada orde $10^{-5}$ melintasi langit penuh (Guth 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Horizon partikel komoving $\chi_p(t) = \int_0^t c\,dt'/a(t')$; jarak diameter sudut komoving $D_A^c(z_\text{rec})$; sudut horizon $\theta_H \approx \chi_p(t_\text{rec})/D_A^c(z_\text{rec})$ dalam satuan radian atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan hubungan $a \propto t^{1/2}$ (era radiasi) dan $a \propto t^{2/3}$ (era materi) untuk menghitung $\chi_p(t_\text{rec}) \approx 280\text{ Mpc}$ (komoving). 2) Bandingkan dengan jarak ke permukaan hamburan terakhir $D_A^c \approx 14\text{ Gpc}$. 3) Hitung $\theta_H \approx 280/14000 = 0{,}02\text{ rad} \approx 1{,}15^\circ$ dan estimasi jumlah tambalan kausal $N \approx 4\pi / (\pi \theta_H^2/4) \approx 4\times 10^4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\chi_p(z_\text{rec}) = 280\text{ Mpc}$ dan $D_A^c = 14\,000\text{ Mpc}$, diperoleh $\theta_H = 0{,}020\text{ rad} \approx 1{,}15^\circ$. Latihan: Jika dua titik di CMB terpisah sudut $10^\circ$ ($0{,}175\text{ rad}$), berapa kali lebih besar jarak pisahnya dibanding diameter horizon kausal saat rekombinasi (gunakan $\theta_H \approx 1{,}15^\circ$)? Jawaban: $10^\circ / 1{,}15^\circ \approx 8{,}7$ kali.</p>
  <h4>Batas Cakupan</h4><p>Membahas geometri kausal masalah horizon saja; tidak membahas fisika rekombinasi maupun puncak akustik $C_\ell$ (milik Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama Bab 2 tentang bagaimana percepatan kosmik menyusutkan jari-jari Hubble komoving; dirujuk kembali pada Bab 5C saat menghitung $N_\text{min}$.</p>
  </details>
  <details>
  <summary><h3>B. Masalah Kerataan dan Ketidakstabilan Dinamis Kurvatur</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pertumbuhan penyimpangan $|\Omega(t)-1|$ pada era radiasi dan materi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dari persamaan Friedmann bahwa $\Omega = 1$ merupakan titik tetap tak stabil pada Big Bang Panas standar sehingga membutuhkan penyesuaian awal luar biasa presisi.</p>
  <h4>Poin bahasan</h4><p>Evolusi parameter densitas total $\Omega(t)$; faktor skala pada era radiasi ($w=1/3$) dan materi ($w=0$); batas observasi $|\Omega_k| \lt  0{,}005$ saat ini dan ekstrapolasi mundur ke BBN serta skala Planck (Guth 1981; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kerataan $\Omega - 1 = k c^2 / (a H)^2$; jari-jari Hubble komoving $(aH)^{-1}$; indeks persamaan keadaan $w = P/(\rho c^2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi $aH \propto a^{-1}$ (radiasi) dan $aH \propto a^{-1/2}$ (materi) ke $|\Omega - 1| = |k|c^2/(aH)^2$. 2) Dapatkan $|\Omega - 1| \propto a^2$ (radiasi) dan $|\Omega - 1| \propto a$ (materi). 3) Hitung faktor pertumbuhan dari $T_\text{BBN} \approx 1\text{ MeV}$ hingga $T_0 \approx 2{,}35\times 10^{-4}\text{ eV}$ dengan $T_\text{eq} \approx 0{,}8\text{ eV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan $|\Omega_0 - 1| \le 5\times 10^{-3}$ hari ini. Selama era materi sejak $z_\text{eq} \approx 3400$, penyimpangan tumbuh faktor $3400$, sehingga $|\Omega(t_\text{eq}) - 1| \le 1{,}5\times 10^{-6}$. Latihan: Pada era radiasi dari $T_\text{BBN} = 1\text{ MeV}$ ke $T_\text{eq} = 0{,}8\text{ eV}$ (faktor $1{,}25\times 10^6$), berapa batas atas $|\Omega(t_\text{BBN}) - 1|$? Jawaban: $1{,}5\times 10^{-6} / (1{,}25\times 10^6)^2 \approx 9{,}6\times 10^{-19}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dinamika skala latar kurvatur $k$; tidak menurunkan persamaan Einstein maupun termodinamika relativistik abstrak.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar syarat minimal jumlah <em>e-fold</em> inflasi pada Bab 5C; terkait batas atas $|\Omega_k|$ pada Buku 34.</p>
  </details>
  <details>
  <summary><h3>C. Masalah Monopol Magnetik dan Relik Transisi Fase GUT</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kelimpahan berlebih cacat topologis berat dalam skenario Big Bang Panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa teori penyatuan agung (GUT) memprediksi densitas monopol magnetik yang jauh melampaui kerapatan kritis alam semesta tanpa fase pengenceran inflasi.</p>
  <h4>Poin bahasan</h4><p>Transisi fase pemecahan simetri pada $T_\text{GUT} \sim 10^{16}\text{ GeV}$; mekanisme Kibble (kira-kira satu monopol per volume horizon saat transisi); kontradiksi terhadap batas observasi Parker dan densitas materi (Guth 1981; Linde 1982).</p>
  <h4>Definisi &amp; notasi</h4><p>Massa monopol tipikal $m_M \sim 10^{16}\text{–}10^{17}\text{ GeV}/c^2$; densitas jumlah awal $n_M \sim (d_H(t_\text{GUT}))^{-3}$; rasio entropi monopol $n_M/s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jarak horizon $d_H \sim c/(2H)$ pada era radiasi di $T_\text{GUT} \sim 10^{15}\text{–}10^{16}\text{ GeV}$. 2) Taksir densitas awal $n_M(T_\text{GUT}) \sim H^3/c^3$. 3) Karena monopol bersifat non-relativistik ($\rho_M \propto a^{-3}$), bandingkan dengan radiasi ($\rho_r \propto a^{-4}$) sehingga $\rho_M/\rho_r \propto a$ mendominasi alam semesta terlalu dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $n_M/s \sim 10^{-10}$ pada $T_\text{GUT}$ dengan $m_M c^2 \sim 10^{16}\text{ GeV}$, maka densitas energi monopol saat ini $\rho_M/\rho_c \sim (m_M c^2)(n_M/s)s_0/\rho_c \sim 10^{14}$. Latihan: Untuk menurunkan $\rho_M/\rho_c$ dari $10^{14}$ menjadi $\lt  10^{-6}$, minimal berapa faktor pengenceran volume $e^{3N}$ dan nilai $N$ yang diperlukan? Jawaban: $e^{3N} \gt  10^{20} \Rightarrow 3N \gt  46{,}1 \Rightarrow N \gt  15{,}4$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau implikasi kosmologis pengenceran relik GUT; tidak membahas fisika partikel GUT, teori grup gauge, atau detektor monopol.</p>
  <h4>Keterkaitan</h4><p>Melengkapi masalah horizon (1A) dan kerataan (1B) sebelum beralih ke benih anisotropi (1D) dan pengenalan inflasi di Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Benih Perturbasi Awal dan Korelasi Superhorizon</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perlunya mekanisme non-kausal dalam Big Bang Panas untuk menanam fluktuasi $\delta\rho/\rho \sim 10^{-5}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan korelasi akustik CMB di atas skala sudut $\theta_H \approx 1^\circ$ dari fluktuasi Poisson acak dan menjelaskan kebutuhan spektrum primordial mendekati invarian skala.</p>
  <h4>Poin bahasan</h4><p>Amplitudo fluktuasi kerapatan primordial $\Delta_\mathcal{R}^2 \approx 2{,}1\times 10^{-9}$; sifat adiabatik dan hampir Gaussian; ketidakmampuan kausalitas Big Bang Panas menghasilkan korelasi superhorizon pada $T$–$E$ (Mukhanov & Chibisov 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Kontras kerapatan $\delta = \delta\rho/\bar{\rho}$; spektrum daya primordial tak berdimensi $\mathcal{P}_\mathcal{R}(k) = A_s (k/k_*)^{n_s - 1}$; skala pivot $k_* = 0{,}05\text{ Mpc}^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi hubungan $\delta_\text{rms} \sim \sqrt{A_s}$. 2) Evaluasi orde magnitudo untuk $A_s \approx 2{,}1\times 10^{-9}$. 3) Bandingkan puncak anti-korelasi $TE$ pada $\ell \sim 150$ yang menuntut mode telah ada di luar horizon sebelum masuk kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $A_s = 2{,}1\times 10^{-9}$, amplitudo akar kuadrat rata-rata perturbasi kelengkungan adalah $\sqrt{2{,}1\times 10^{-9}} \approx 4{,}58\times 10^{-5}$. Latihan: Jika sebuah model memprediksi $A_s = 4{,}0\times 10^{-8}$, berapa faktor perbedaannya terhadap nilai amplitudo RMS observasi Planck? Jawaban: $\sqrt{4{,}0\times 10^{-8} / 2{,}1\times 10^{-9}} = \sqrt{19{,}05} \approx 4{,}36$ kali lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Menetapkan masalah benih perturbasi secara fenomenologis; penurunan kuantisasi fluktuasi dibahas di Bab 7 dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 7–9 dan membedakan Buku 36 dari pembahasan spektrum CMB penuh di Buku 35.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Syarat Awal dan Kriteria Solusi Kosmologis yang Sah</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria uji agar sebuah paradigma semesta awal layak menggantikan asumsi <em>fine-tuning</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa kuantitatif yang membedakan solusi dinamis sejati (inflasi maupun alternatifnya) dari sekadar penyetelan ulang syarat awal pada $t \to 0$.</p>
  <h4>Poin bahasan</h4><p>Empat syarat minimum: pemecahan kausalitas horizon, mekanisme atraktor menuju $\Omega \to 1$, pengenceran relik berlebih, serta pembangkitan spektrum hampir invarian skala yang falsifiabel (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter syarat solusi: $\ddot{a} \gt  0$, pertumbuhan $aH$ komoving, $N_\text{tot} \gtrsim 50\text{–}60$, $n_s \approx 0{,}965$, $r \lt  0{,}036$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan masing-masing dari empat teka-teki (1A–1D) ke syarat dinamisnya. 2) Nyatakan kondisi ekuivalen $\frac{d}{dt}(aH)^{-1} \lt  0$. 3) Evaluasi apakah penyetelan ulang pada $t_\text{Pl}$ memenuhi kriteria prediktabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mengubah $|\Omega(t_\text{Pl}) - 1| = 10^{-60}$ memang menghasilkan $|\Omega_0 - 1| \lt  10^{-2}$, tetapi tidak memprediksi nilai $n_s$ ataupun rasio $r$. Latihan: Jika suatu mekanisme mengurangi $|\Omega - 1|$ sebesar faktor $e^{-2N}$, berapa nilai minimum $N$ untuk menekan penyimpangan dari orde $1$ menjadi $10^{-60}$? Jawaban: $e^{-2N} = 10^{-60} \Rightarrow 2N = 60\ln 10 \approx 138{,}16 \Rightarrow N \approx 69{,}1$.</p>
  <h4>Batas Cakupan</h4><p>Kerangka kriteria evaluatif tingkat buku; belum membandingkan detail model alternatif ekpirotik atau <em>bounce</em> (dibahas Bab 18).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengarahkan langsung ke dinamika ruang-waktu de Sitter pada Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Geometri Ruang-Waktu de Sitter dan Kriteria Percepatan Kosmik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan syarat 'mengatasi masalah horizon dan kerataan' menjadi kondisi kinematis dan dinamis eksak pada metrik FLRW: penyusutan jari-jari Hubble komoving dan ekspansi eksponensial de Sitter. Derivasi gravitasi umum penuh di luar metrik FLRW menjadi wilayah cabang Relativitas Umum.</p>
  <details>
  <summary><h3>A. Penyusutan Jari-Jari Hubble Komoving sebagai Syarat Utama Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ekuivalensi antara percepatan ekspansi $\ddot{a}\gt 0$ dan penyusutan $(aH)^{-1}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tiga perumusan matematis yang ekuivalen bagi inflasi: $\frac{d}{dt}(aH)^{-1}\lt 0$, $\ddot{a}\gt 0$, dan $w \lt  -1/3$.</p>
  <h4>Poin bahasan</h4><p>Jari-jari Hubble fisik $R_H = c/H$ dan komoving $(aH)^{-1}$ dalam satuan Mpc; perbedaan konseptual antara horizon partikel dan bola Hubble; kondisi energi kuat yang dilanggar selama inflasi (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$a(t)$ faktor skala; $H = \dot{a}/a$; persamaan percepatan Friedmann $\frac{\ddot{a}}{a} = -\frac{4\pi G}{3}\left(\rho + \frac{3P}{c^2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Diferensialkan $(aH)^{-1} = \dot{a}^{-1}$ terhadap waktu: $\frac{d}{dt}(aH)^{-1} = -\ddot{a}/\dot{a}^2$. 2) Simpulkan bahwa penyusutan $(aH)^{-1}$ ekuivalen dengan $\ddot{a} \gt  0$. 3) Substitusi $P = w\rho c^2$ ke persamaan percepatan untuk memperoleh $1 + 3w \lt  0 \Rightarrow w \lt  -1/3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk era radiasi ($w = 1/3$), $1 + 3w = +2 \gt  0$ sehingga $\ddot{a} \lt  0$ dan $(aH)^{-1} \propto t^{1/2}$ terus membesar. Latihan: Tunjukkan nilai $(aH)^{-1}$ sebagai fungsi $a$ untuk fluida dengan $w = -1/2$. Jawaban: $\rho \propto a^{-3(1+w)} = a^{-3/2}$, $H \propto a^{-3/4}$, sehingga $(aH)^{-1} \propto a^{-1/4}$ yang menyusut saat $a$ bertambah.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada latar FLRW homogen-isotropik; belum memasukkan perturbasi spasial (Bab 7–8).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kriteria Bab 1E dan menjadi pijakan langsung bagi ruang de Sitter murni di Bab 2B.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Eksponensial de Sitter dan Waktu Konformal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi $a(t) = a_0 e^{Ht}$ dan hubungan waktu konformal $\tau = -1/(aH)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara waktu kosmik $t$, waktu konformal $\tau$, dan faktor skala $a(\tau)$ untuk kasus $H = \text{konstan}$ ($w = -1$).</p>
  <h4>Poin bahasan</h4><p>Sifat simetri de Sitter; interval waktu konformal bernilai negatif $\tau \in (-\infty, 0)$; makna fisis $\tau \to 0^-$ sebagai batas asimtotik masa depan de Sitter (Starobinsky 1980; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$d\tau = dt/a(t)$; $a(t) = a_0 e^{H(t - t_0)}$; $a(\tau) = -1/(H\tau)$ untuk $\tau \lt  0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Integralkan $d\tau = e^{-Ht}dt/a_0$ dengan memilih konstanta integrasi agar $\tau \to 0^-$ saat $t \to +\infty$. 2) Peroleh $\tau = -1/(a_0 H e^{Ht}) = -1/(aH)$. 3) Nyatakan $aH = -1/\tau$ yang berguna untuk persamaan mode perturbasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $H = 10^{37}\text{ s}^{-1}$, dalam selang $\Delta t = 6\times 10^{-36}\text{ s}$, jumlah <em>e-fold</em> adalah $N = H\Delta t = 60$, sehingga $a$ membesar faktor $e^{60} \approx 1{,}14\times 10^{26}$. Latihan: Untuk $H$ konstan dan $a(t_1) = 1$, pada waktu konformal $\tau_1 = -1/H$, berapa nilai $a(\tau)$ saat $\tau = -0{,}01/H$? Jawaban: $a = -1/(H\tau) = 100$.</p>
  <h4>Batas Cakupan</h4><p>Meninjau de Sitter murni dengan $w = -1$ tepat; tidak membahas entropi horizon Gibbons–Hawking secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Variabel waktu konformal $\tau$ dipakai langsung pada persamaan Mukhanov–Sasaki di Bab 7 dan Bab 8.</p>
  </details>
  <details>
  <summary><h3>C. Kuasi-de Sitter dan Parameter Laju Perubahan Hubble</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter $\epsilon_H = -\dot{H}/H^2$ untuk inflasi yang dapat berakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan de Sitter murni ($\epsilon_H = 0$) dari kuasi-de Sitter ($0 \lt  \epsilon_H \ll 1$) yang memungkinkan pengakhiran inflasi (<em>graceful exit</em>).</p>
  <h4>Poin bahasan</h4><p>Mengapa de Sitter murni tak bisa menghasilkan Big Bang Panas; makna fisis $\epsilon_H$ sebagai laju penurunan $H$ per waktu Hubble; transisi dari $\epsilon_H \ll 1$ menuju $\epsilon_H = 1$ (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\epsilon_H \equiv -\dot{H}/H^2$; $\ddot{a}/a = H^2(1 - \epsilon_H)$; hubungan $w_\text{eff} = -1 + \frac{2}{3}\epsilon_H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan identitas $\ddot{a}/a = \dot{H} + H^2 = H^2(1 - \dot{H}/(-H^2)) = H^2(1 - \epsilon_H)$. 2) Tetapkan syarat percepatan $\epsilon_H \lt  1$. 3) Samakan dengan persamaan Friedmann $w_\text{eff} = -1 + \frac{2}{3}\epsilon_H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\epsilon_H = 0{,}01$, maka $w_\text{eff} = -1 + 0{,}02/3 \approx -0{,}9933$, sangat dekat dengan konstanta kosmologis namun tidak abadi. Latihan: Pada nilai $\epsilon_H$ berapakah percepatan kosmik tepat berhenti ($\ddot{a} = 0$), dan berapa nilai $w_\text{eff}$ saat itu? Jawaban: $\epsilon_H = 1$ dan $w_\text{eff} = -1/3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mendefinisikan parameter kinematis $\epsilon_H$; hubungan dengan potensial medan $V(\phi)$ dibahas di Bab 5A.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke persyaratan <em>graceful exit</em> pada Bab 3 dan parameter <em>slow-roll</em> Bab 5.</p>
  </details>
  <details>
  <summary><h3>D. Evolusi Komoving Mode Gelombang: Keluar dan Masuk Kembali Horizon</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan diagram lintas-horizon mode Fourier $k$ dari era inflasi hingga rekombinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana skala panjang gelombang fisik $\lambda_\text{phys} = 2\pi a/k$ melintasi bola Hubble $R_H = c/H$ dua kali: keluar saat inflasi dan masuk kembali di era radiasi/materi.</p>
  <h4>Poin bahasan</h4><p>Hubungan bilangan gelombang komoving $k$ dengan $aH$ saat <em>horizon exit</em> ($k = aH$); mengapa mode besar (kecil $k$, skala galaksi/CMB) keluar paling awal dan masuk kembali paling akhir (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi <em>horizon crossing</em>: $k = aH/c$ (atau $k = aH$ dalam satuan natural $c=1$); subhorizon ($k \gg aH$) vs superhorizon ($k \ll aH$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan laju pertumbuhan $a(t) \propto e^{Ht}$ terhadap $R_H \approx \text{konstan}$ saat inflasi. 2) Saat radiasi ($a \propto t^{1/2}$), bandingkan terhadap $R_H = 2ct \propto a^2$. 3) Gunakan $\ln(k_2/k_1) = \Delta N$ untuk menghitung selisih <em>e-fold</em> antara dua skala kosmologis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antara skala horizon hari ini ($k_1 \approx 2{,}3\times 10^{-4}\text{ Mpc}^{-1}$) dan skala pivot Planck ($k_* = 0{,}05\text{ Mpc}^{-1}$), selisih <em>e-fold</em> saat keluar horizon adalah $\Delta N \approx \ln(0{,}05 / 2{,}3\times 10^{-4}) \approx 5{,}38$. Latihan: Berapa selisih <em>e-fold</em> antara skala pivot $k_* = 0{,}05\text{ Mpc}^{-1}$ dan skala gugus galaksi $k_g = 1\text{ Mpc}^{-1}$? Jawaban: $\ln(1/0{,}05) = \ln 20 \approx 3{,}00$ <em>e-fold</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung amplitudo kuantum mode (Bab 7) maupun fungsi transfer materi setelah masuk kembali horizon.</p>
  <h4>Keterkaitan</h4><p>Konsep $k = aH$ menjadi fondasi evaluasi $n_s$ dan $r$ pada Bab 8–10 serta simulasi <em>window</em> observasi Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Jumlah e-Fold Minimum untuk Memecahkan Horizon dan Kerataan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah $N_\text{tot} \gtrsim 50\text{–}60$ dari rasio suhu reheating hingga sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan antara jumlah <em>e-fold</em> yang dibutuhkan ($N_\text{min}$) dan skala energi inflasi $E_\text{inf}$ dengan asumsi <em>reheating</em> instan.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan $N_\text{min}$ pada skala energi GUT ($\sim 10^{16}\text{ GeV}$) maupun skala elektrolemah ($\sim 10^2\text{ GeV}$); asumsi ekspansi pasca-inflasi standar (Guth 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$N = \ln(a_\text{end}/a_\text{init})$; $a_0 H_0 \le a_\text{init} H_\text{inf}$; perkiraan $N_\text{min} \approx 62 + \ln(E_\text{inf}/10^{16}\text{ GeV})$ untuk <em>reheating</em> instan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan konservasi entropi $g_{*s}^{1/3} a T = \text{konstan}$ dari akhir inflasi ke hari ini. 2) Substitusi $H_\text{inf} \sim E_\text{inf}^2 / M_\text{Pl}$ (satuan natural). 3) Hitung $N_\text{min}$ untuk $E_\text{inf} = 10^{16}\text{ GeV}$ dan bandingkan dengan $E_\text{inf} = 10^{10}\text{ GeV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $E_\text{inf} = 10^{16}\text{ GeV}$ dan <em>reheating</em> instan, $N_\text{min} \approx 62$ <em>e-fold</em> diperlukan agar seluruh bola Hubble saat ini muat di dalam satu tambalan kausal awal. Latihan: Jika $E_\text{inf}$ diturunkan menjadi $10^{12}\text{ GeV}$ (dengan asumsi <em>reheating</em> instan), berapa estimasi $N_\text{min}$? Jawaban: $62 + \ln(10^{-4}) = 62 - 9{,}21 \approx 52{,}8$ <em>e-fold</em>.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan koreksi durasi <em>reheating</em> panjang yang dibahas spesifik pada Bab 12D.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan jumlah <em>e-fold</em> $N_* \in [50, 60]$ pada grafik $(n_s, r)$ Planck 2018 di Bab 13 dan Bab 17.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Paradigma Inflasi Lama, Baru, dan Jalan Keluar yang Mulus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri evolusi historis dari gagasan inflasi Starobinsky (1980) dan inflasi lama Guth (1981) menuju inflasi baru Linde (1982) serta Albrecht–Steinhardt (1982), dengan fokus pada masalah <em>graceful exit</em> dan kegagalan perkolasi gelembung.</p>
  <details>
  <summary><h3>A. Inflasi Starobinsky (1980): Koreksi Kelengkungan Kuantum Satu-Loop</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan model inflasi pertama berbasis koreksi gravitasi $R + R^2/(6M^2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana koreksi kuantum satu-loop medan materi konformal dalam persamaan Einstein menghasilkan solusi de Sitter nonsingular yang secara alami berakhir ke era osilasi materi.</p>
  <h4>Poin bahasan</h4><p>Aksi gravitasi diperluas dengan suku $R^2$; interpretasi geometris <em>scalaron</em> bermassa $M$; keunggulan prediktif model Starobinsky yang masih sangat sesuai dengan data Planck/BK18 (Starobinsky 1980; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku kelengkungan kuadratik $\frac{R^2}{6M^2}$; parameter massa <em>scalaron</em> $M \approx 1{,}3\times 10^{-5} M_\text{Pl}$ (dari normalisasi $A_s$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan aksi Einstein–Hilbert standar $\propto R$ dengan aksi Starobinsky $\propto R + R^2/(6M^2)$. 2) Identifikasi rezim $R \gg M^2$ yang memicu fase kuasi-de Sitter. 3) Catat transisi keluar ketika $R$ turun mendekati $M^2$ sehingga <em>scalaron</em> berosilasi seperti materi dingin ($w=0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $M_\text{Pl} \approx 2{,}435\times 10^{18}\text{ GeV}$ (massa Planck tereduksi), massa <em>scalaron</em> Starobinsky adalah $M \approx 1{,}3\times 10^{-5} \times 2{,}435\times 10^{18}\text{ GeV} \approx 3{,}17\times 10^{13}\text{ GeV}$. Latihan: Jika $M$ menjadi dua kali lebih besar, bagaimana kecenderungan amplitudo perturbasi skalar $A_s \propto (M/M_\text{Pl})^2$ berubah? Jawaban: $A_s$ membesar sebesar faktor $2^2 = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan transformasi konformal penuh dari kerangka Jordan ke Einstein (dibahas ringkas di Bab 13A).</p>
  <h4>Keterkaitan</h4><p>Menjadi penanda historis sebelum inflasi Guth (3B) dan kembali dianalisis secara presisi pada Bab 13A.</p>
  </details>
  <details>
  <summary><h3>B. Inflasi Lama Guth (1981): Supercooling dan Vakum Palsu</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji mekanisme transisi fase orde pertama yang memicu ekspansi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep <em>supercooling</em> di bawah suhu kritis GUT, terowongan kuantum dari vakum palsu ke vakum sejati, dan mengapa model ini memecahkan masalah horizon, kerataan, serta monopol secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Potensial dengan penghalang antara $\phi = 0$ (vakum palsu) dan $\phi = \sigma$ (vakum sejati); tekanan negatif $P = -\rho_\text{vac} c^2$; pelepasan kalor laten saat transisi selesai (Guth 1981).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju nukleasi gelembung per volume-waktu $\Gamma$; parameter efisiensi perkolasi $\epsilon_\text{perc} = \Gamma / H^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan kondisi <em>supercooling</em>: $\Gamma / H^4 \ll 1$ agar ekspansi mendominasi sebelum terowongan selesai. 2) Tunjukkan bahwa energi vakum konstan $\rho_\text{vac}$ menggerakkan $a(t) \propto e^{Ht}$. 3) Evaluasi probabilitas satu titik tetap berada di vakum palsu $P_\text{fv}(t) \propto \exp(-\frac{4\pi}{3}\epsilon_\text{perc} Ht)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar inflasi berlangsung minimal $N = 60$ <em>e-fold</em> di dalam vakum palsu, dibutuhkan $\Gamma/H^4 \ll 1$ (misalnya $\sim 10^{-3}$). Latihan: Jika sebuah alam semesta mengalami $N = 60$ <em>e-fold</em> pada $H$ konstan, berapa faktor peningkatan volume fisik suatu tambalan awal? Jawaban: $e^{3N} = e^{180} \approx 1{,}49\times 10^{78}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme vakum palsu klasik Guth; tidak membahas fisika nukleasi Coleman–de Luccia secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung mengapa kegagalan perkolasi memicu masalah <em>graceful exit</em> pada Bab 3C.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan Graceful Exit dan Paradoks Gelembung Kosmik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontradiksi antara syarat inflasi cukup lama dan syarat perkolasi gelembung yang seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa dalam inflasi lama, gelembung vakum sejati gagal bergabung untuk membentuk alam semesta homogen yang kita amati.</p>
  <h4>Poin bahasan</h4><p>Dua syarat bertentangan: $\Gamma/H^4$ harus sangat kecil agar $N \gtrsim 60$, namun harus cukup besar ($\gtrsim 0{,}24$) agar gelembung berkerumun dan berkolisi merata; akibatnya terbentuk lautan vakum palsu yang tak pernah berhenti mengembang (Guth 1981; Linde 1982).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kritis perkolasi gelembung $\Gamma/H^4 \gtrsim 0{,}24\text{–}1$; fraksi volume vakum palsu $f_\text{fv}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan waktu rata-rata antar-nukleasi $\tau_n \sim (\Gamma/H^3)^{-1}$ terhadap laju ekspansi ruang antar-gelembung. 2) Untuk $\Gamma/H^4 \ll 1$, jarak antar pusat gelembung tumbuh lebih cepat daripada radius cahaya gelembung. 3) Simpulkan ketiadaan termalisasi global yang mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $\Gamma/H^4 = 10^{-4}$, dua gelembung yang lahir terpisah sejauh $2H^{-1}$ tidak akan pernah bertemu karena ruang di antaranya mengembang eksponensial. Latihan: Mengapa menaikkan $\Gamma/H^4$ menjadi $10$ untuk memaksa kolisi justru merusak inflasi? Jawaban: Karena vakum palsu meluruh dalam kurang dari $1$ <em>e-fold</em> ($N \ll 60$), sehingga gagal memecahkan masalah horizon dan kerataan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada cacat konseptual inflasi lama; tidak membahas spektrum gelombang gravitasi dari kolisi gelembung modern.</p>
  <h4>Keterkaitan</h4><p>Secara historis dan logis memotivasi kelahiran skenario <em>new inflation</em> (<em>slow-roll</em>) di Bab 3D.</p>
  </details>
  <details>
  <summary><h3>D. Inflasi Baru (Linde 1982; Albrecht & Steinhardt 1982)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skenario <em>slow-roll</em> di atas dataran datar potensial tanpa bergantung pada kolisi banyak gelembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana seluruh alam semesta teramati dapat berada di dalam satu wilayah/gelembung tunggal yang mengembang perlahan menuruni bukit potensial Coleman–Weinberg.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kunci dengan inflasi lama: inflasi terjadi <em>selama</em> medan menggelinding perlahan (<em>slow-roll</em>) menuju minimum, diikuti osilasi dan pemanasan ulang alami tanpa masalah perkolasi (Linde 1982; Albrecht & Steinhardt 1982).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial Coleman–Weinberg skalar $V(\phi) \approx V_0 + \frac{\lambda}{4}\phi^4\left(\ln\frac{\phi}{v} - \frac{1}{4}\right)$; dataran datar dekat $\phi \approx 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Amati gradien sangat kecil $|V'(\phi)|$ di sekitar $\phi \approx 0$. 2) Selama medan mengguling lambat, energi potensial $V \approx V_0$ mendominasi energi kinetik $\frac{1}{2}\dot{\phi}^2$. 3) Setelah mencapai sisi curam dekat $\phi = v$, inflasi berhenti secara mulus dan medan berosilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika seluruh alam semesta teramati berada dalam satu gelembung yang mengembang $e^{60} \approx 10^{26}$ kali, dinding gelembung tersebut terdorong jauh ke luar horizon teramati ($R_\text{wall} \gg c/H_0$). Latihan: Sebutkan satu kelemahan teoretis awal <em>new inflation</em> berbasis potensial Coleman–Weinberg terkait amplitudo perturbasi. Jawaban: Nilai kopling $\lambda$ harus sangat kecil ($\sim 10^{-13}$) agar $\delta\rho/\rho \sim 10^{-5}$, jauh lebih kecil dari kopling GUT tipikal ($\sim 10^{-2}$).</p>
  <h4>Batas Cakupan</h4><p>Membahas mekanisme transisi <em>new inflation</em>; detail matematis <em>slow-roll</em> penuh diuraikan pada Bab 4 dan Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi titik transisi ke paradigma inflasi kaotik Linde (3E) dan formalisme medan skalar di Bab 4.</p>
  </details>
  <details>
  <summary><h3>E. Inflasi Kaotik dan Perluasan Paradigma Medan Skalar</h3></summary>
  <p><strong>Catatan:</strong> Menghapus keharusan keseimbangan termal awal sebelum inflasi melalui gagasan inflasi kaotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan usulan Linde bahwa nilai awal medan skalar $\phi$ dapat berfluktuasi secara acak di berbagai domain pada era Planck, dan domain dengan $\phi$ cukup besar secara alami memicu inflasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa tidak semua model membutuhkan simetri GUT atau transisi termal; peran potensial monomial sederhana $V(\phi) = \frac{1}{2}m^2\phi^2$ sebagai prototipe pedagogis (meskipun kini tersingkir data BK18); transisi ke klasifikasi potensial modern (Linde 1982; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial prototipe $V(\phi) = \frac{1}{2}m^2\phi^2$ dan $\frac{\lambda}{4}\phi^4$; syarat awal klasik $V(\phi_0) \le M_\text{Pl}^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari kondisi awal acak $\phi_0 \gg M_\text{Pl}$ di bawah kepadatan Planck. 2) Periksa bahwa suku gesekan Hubble $3H\dot{\phi}$ menahan laju jatuh medan. 3) Verifikasi bahwa domain yang mengembang paling lama mendominasi volume fisik alam semesta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada potensial $V(\phi) = \frac{1}{2}m^2\phi^2$, jumlah <em>e-fold</em> dari $\phi_i$ ke $\phi_\text{end} \approx \sqrt{2}M_\text{Pl}$ adalah $N \approx \phi_i^2 / (4 M_\text{Pl}^2)$, sehingga $\phi_i \approx 15{,}5 M_\text{Pl}$ menghasilkan $N \approx 60$. Latihan: Untuk $V(\phi) = \frac{1}{2}m^2\phi^2$, berapa nilai $\phi_i/M_\text{Pl}$ agar tercapai $N = 50$ <em>e-fold</em>? Jawaban: $\sqrt{4 \times 50} = \sqrt{200} \approx 14{,}14\,M_\text{Pl}$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar historis-konseptual inflasi kaotik; pembahasan status tersingkirnya model $m^2\phi^2$ oleh batas $r \lt  0{,}036$ ada di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup tinjauan evolusi model dan membuka kajian formalisme persamaan gerak inflaton di Bab 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dinamika Medan Skalar Inflaton dan Persamaan Klein–Gordon Kosmologis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dinamika latar sebuah medan skalar homogen tunggal $\phi(t)$ yang terkopel minimal pada gravitasi Einstein–Hilbert dalam metrik FLRW. Kita bekerja dalam tingkat klasik latar; kuantisasi penuh medan diserahkan ke Bab 7 dan teori kuantum medan formal di luar cakupan buku ini.</p>
  <details>
  <summary><h3>A. Densitas Energi dan Tekanan Medan Skalar Homogen</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan $\rho_\phi$ dan $P_\phi$ dari Lagrangian medan skalar kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspresi energi kinetik dan potensial medan inflaton homogen serta menunjukkan kondisi kapan medan berperilaku menyerupai konstanta kosmologis ($w_\phi \approx -1$).</p>
  <h4>Poin bahasan</h4><p>Lagrangian kanonik $\mathcal{L} = \frac{1}{2}\dot{\phi}^2 - V(\phi)$ (dalam satuan $c=\hbar=1$); pemisahan kontribusi kinetik $K = \frac{1}{2}\dot{\phi}^2$ dan potensial $V(\phi)$; syarat dominasi potensial $K \ll V(\phi)$ (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_\phi = \frac{1}{2}\dot{\phi}^2 + V(\phi)$; $P_\phi = \frac{1}{2}\dot{\phi}^2 - V(\phi)$; persamaan keadaan $w_\phi = P_\phi / \rho_\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $\phi(\mathbf{x}, t) = \phi(t)$ sehingga $\nabla\phi = 0$. 2) Evaluasi komponen tensor energi-momentum $T_{00} = \rho_\phi$ dan $T_{ii}/a^2 = P_\phi$. 3) Uji batas $K \to 0$ ($w_\phi \to -1$) dan batas $V \to 0$ (<em>kination</em>, $w_\phi \to +1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika energi kinetik hanya $1\%$ dari energi potensial ($K = 0{,}01 V$), maka $w_\phi = (0{,}01 - 1)/(0{,}01 + 1) = -0{,}99/1{,}01 \approx -0{,}980$. Latihan: Pada rasio $K/V$ berapakah medan skalar tepat mencapai batas percepatan $w_\phi = -1/3$? Jawaban: $(x - 1)/(x + 1) = -1/3 \Rightarrow 3x - 3 = -x - 1 \Rightarrow 4x = 2 \Rightarrow K/V = 1/2$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada medan skalar tunggal kanonik terkopel minimal; model non-kanonik ($c_s \lt  1$) hanya disinggung sepintas di Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan Friedmann-inflaton (4B) dan definisi parameter <em>slow-roll</em> Bab 5.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Friedmann dan Persamaan Klein–Gordon dengan Gesekan Hubble</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem ODE berpasangan untuk $H(t)$ dan $\phi(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan persamaan Friedmann dengan hukum kekekalan energi untuk memperoleh persamaan gerak medan inflaton beserta suku redaman Hubble $3H\dot{\phi}$.</p>
  <h4>Poin bahasan</h4><p>Peran suku $3H\dot{\phi}$ sebagai gesekan dinamis akibat ekspansi ruang; ketiadaan kehilangan energi lokal tetapi penurunan energi medan seiring ekspansi; analogi osilator teredam (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$H^2 = \frac{1}{3 M_\text{Pl}^2}\left(\frac{1}{2}\dot{\phi}^2 + V(\phi)\right)$; $\dot{H} = -\frac{\dot{\phi}^2}{2 M_\text{Pl}^2}$; $\ddot{\phi} + 3H\dot{\phi} + V'(\phi) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan kekekalan energi $\dot{\rho}_\phi + 3H(\rho_\phi + P_\phi) = 0$. 2) Substitusi $\rho_\phi + P_\phi = \dot{\phi}^2$ dan $\dot{\rho}_\phi = \dot{\phi}(\ddot{\phi} + V')$. 3) Bagi dengan $\dot{\phi} \neq 0$ untuk mendapatkan persamaan Klein–Gordon kosmologis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika medan berhenti sejenak di puncak potensial ($\dot{\phi} = 0$), $\dot{H} = 0$ dan percepatan medan murni mengikuti $\ddot{\phi} = -V'(\phi)$. Latihan: Buktikan dimensi $H$ terhadap $M_\text{Pl}$ pada persamaan $\dot{H} = -\dot{\phi}^2/(2M_\text{Pl}^2)$ dalam satuan natural ($c=\hbar=1$, $[M]=E$). Jawaban: $[\dot{H}] = E^2$, $[\phi] = E$, $[\dot{\phi}] = E^2$, sehingga $[\dot{\phi}^2/M_\text{Pl}^2] = E^4/E^2 = E^2$, cocok.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau ruang datar ($k=0$) karena suku $k/a^2$ cepat lenyap selama inflasi.</p>
  <h4>Keterkaitan</h4><p>Sistem persamaan ini langsung disederhanakan menggunakan pendekatan <em>slow-roll</em> pada Bab 5A.</p>
  </details>
  <details>
  <summary><h3>C. Solusi Eksak Power-Law untuk Potensial Eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Mempelajari satu kasus analitik eksak tanpa aproksimasi <em>slow-roll</em> sebagai tolok ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa potensial eksponensial $V(\phi) = V_0 \exp(-\sqrt{2/p}\,\phi/M_\text{Pl})$ memiliki solusi eksak $a(t) \propto t^p$ dengan $\epsilon_H = 1/p$ konstan.</p>
  <h4>Poin bahasan</h4><p>Kegunaan solusi eksak sebagai penguji konsistensi numerik dan perbandingan batas <em>slow-roll</em>; mengapa model ini tidak memiliki <em>graceful exit</em> alami karena $\epsilon_H$ tidak pernah membesar (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$a(t) \propto t^p$; $H = p/t$; $\epsilon_H = -\dot{H}/H^2 = 1/p$; parameter potensial $V(\phi) = V_0 e^{-\lambda \phi/M_\text{Pl}}$ dengan $\lambda = \sqrt{2/p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi $a \propto t^p$ ke $\dot{H} = -p/t^2 = -\dot{\phi}^2/(2M_\text{Pl}^2)$. 2) Integralkan untuk memperoleh $\phi(t)/M_\text{Pl} = \sqrt{2p}\ln(t/t_0)$. 3) Masukkan ke persamaan Friedmann untuk mengonfirmasi profil potensial eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $p = 50$, maka $\epsilon_H = 1/50 = 0{,}02$ dan $\lambda = \sqrt{2/50} = 0{,}20$. Latihan: Agar ekspansi berupa percepatan ($\ddot{a} \gt  0$), berapa rentang nilai $\lambda$ yang diizinkan? Jawaban: $p \gt  1 \Rightarrow \lambda = \sqrt{2/p} \lt  \sqrt{2} \approx 1{,}414$.</p>
  <h4>Batas Cakupan</h4><p>Solusi khusus tanpa akhir alami; dipakai sebagai uji validitas metode di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding analitik bagi hampiran <em>slow-roll</em> (Bab 5) dan kelas model atraktor (Bab 13).</p>
  </details>
  <details>
  <summary><h3>D. Ruang Fase Inflaton dan Perilaku Atraktor Hamilton–Jacobi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis stabilitas lintasan $(\phi, \dot{\phi})$ menuju solusi <em>slow-roll</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan melalui potret fase bahwa berbagai kondisi awal $\dot{\phi}$ akan dengan cepat teredam oleh gesekan Hubble menuju kurva atraktor <em>slow-roll</em> tunggal.</p>
  <h4>Poin bahasan</h4><p>Konsep atraktor dinamis dalam kosmologi; hilangnya ketergantungan pada kecepatan awal medan $\dot{\phi}_0$; formalisme Hamilton–Jacobi $H(\phi)$ sebagai cara eksak tanpa perlu mengasumsikan <em>slow-roll</em> (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Hamilton–Jacobi: $\dot{\phi} = -2 M_\text{Pl}^2 H'(\phi)$ dan $[H'(\phi)]^2 - \frac{3}{2M_\text{Pl}^2}H^2(\phi) = -\frac{V(\phi)}{2M_\text{Pl}^4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Anggap $H$ sebagai fungsi dari $\phi$ sepanjang lintasan monotonik. 2) Gunakan aturan rantai $\dot{H} = H'(\phi)\dot{\phi}$ ke dalam persamaan $\dot{H} = -\dot{\phi}^2/(2M_\text{Pl}^2)$. 3) Sederhanakan untuk mendapatkan $\dot{\phi} = -2M_\text{Pl}^2 H'(\phi)$ dan substitusi ke persamaan Friedmann.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan dua lintasan dimulai dari $\phi_0$ yang sama tetapi $\dot{\phi}_0$ berbeda faktor 5; dalam $\sim 2\text{–}3$ <em>e-fold</em>, gesekan $3H\dot{\phi}$ meredam deviasi kecepatan $\delta\dot{\phi} \propto e^{-3N}$ hingga tinggal $e^{-9} \approx 1{,}2\times 10^{-4}$ dari deviasi awal. Latihan: Berapa kali lipat deviasi $\delta\dot{\phi}$ menyusut setelah $N = 2$ <em>e-fold</em> dalam rezim redaman dominan? Jawaban: $e^{-6} \approx 2{,}48\times 10^{-3}$ (turun $\sim 403$ kali).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada evolusi monotonik $\dot{\phi} \neq 0$ untuk satu medan skalar; tidak membahas masalah ukuran ruang fase inflasi abadi (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Memperkuat justifikasi <em>slow-roll</em> sebagai atraktor sejati pada Bab 5.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Medan Skalar dari Inflasi ke Osilasi Pasca-Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani pengakhiran inflasi menuju fase materi koheren sebelum <em>reheating</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perilaku medan $\phi(t)$ ketika $\epsilon_H \ge 1$ dan energi kinetik mulai menyaingi potensial di sekitar minimum kuadratik $V(\phi) \approx \frac{1}{2}m^2\phi^2$.</p>
  <h4>Poin bahasan</h4><p>Rata-rata waktu teorema virial $\langle \frac{1}{2}\dot{\phi}^2 \rangle = \langle V \rangle$; persamaan keadaan efektif rata-rata $\langle w_\phi \rangle = 0$ (perilaku seperti materi dingin); peluruhan amplitudo $\Phi(t) \propto a^{-3/2}$ (Kofman, Linde & Starobinsky 1994; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Osilasi teredam $\phi(t) \approx \Phi(t)\sin(mt)$ saat $m \gg H$; energi rata-rata $\langle \rho_\phi \rangle = \frac{1}{2}m^2\Phi^2 \propto a^{-3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Asumsikan $m \gg H$ di dekat minimum kuadratik. 2) Rata-ratakan $\rho_\phi$ dan $P_\phi$ selama satu periode osilasi $2\pi/m$. 3) Karena $\langle \cos^2(mt) \rangle = \langle \sin^2(mt) \rangle = 1/2$, peroleh $\langle P_\phi \rangle = 0 \Rightarrow \langle w_\phi \rangle = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $a$ membesar faktor $4$ selama fase osilasi kuadratik, rapat energi rata-rata turun faktor $4^3 = 64$, dan amplitudo $\Phi$ turun faktor $4^{3/2} = 8$. Latihan: Jika minimum potensial berbentuk kuartik $V(\phi) = \frac{\lambda}{4}\phi^4$, berapa nilai $\langle w_\phi \rangle$ rata-rata menurut teorema virial? Jawaban: Karena $\langle K \rangle = 2\langle V \rangle$, maka $\langle w_\phi \rangle = (2 - 1)/(2 + 1) = +1/3$ (menyerupai radiasi).</p>
  <h4>Batas Cakupan</h4><p>Meninjau osilasi koheren bebas tanpa kopling ke medan lain; mekanisme transfer energi ke partikel standar dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup dinamika klasik latar dan menyiapkan landasan <em>slow-roll</em> Bab 5 serta <em>reheating</em> Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pendekatan Slow-Roll: Parameter ε, η, dan Jumlah e-fold</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengoperasionalkan pendekatan <em>slow-roll</em> yang menjadi tulang punggung penghubung antara bentuk potensial teoretis $V(\phi)$ dan besaran observabel CMB ($n_s, r, \alpha_s$). Semua definisi dibedakan secara eksplisit antara parameter Hubble ($\epsilon_H, \eta_H$) dan parameter potensial ($\epsilon_V, \eta_V$).</p>
  <details>
  <summary><h3>A. Syarat Slow-Roll dan Parameter Potensial ε_V serta η_V</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan definisi standar $\epsilon_V$ dan $\eta_V$ dari penyederhanaan Friedmann dan Klein–Gordon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah dua syarat fisis ($\frac{1}{2}\dot{\phi}^2 \ll V$ dan $|\ddot{\phi}| \ll 3H|\dot{\phi}|$) menjadi syarat geometris kemiringan dan kelengkungan potensial.</p>
  <h4>Poin bahasan</h4><p>Makna fisis $\epsilon_V \ll 1$ (kemiringan potensial datar) dan $|\eta_V| \ll 1$ (kelengkungan kecil agar inflasi bertahan cukup lama); catatan kehati-hatian bahwa syarat perlu belum tentu syarat cukup tanpa kondisi awal (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\epsilon_V = \frac{M_\text{Pl}^2}{2}\left(\frac{V'}{V}\right)^2$; $\eta_V = M_\text{Pl}^2 \frac{V''}{V}$; persamaan tereduksi $H^2 \approx \frac{V}{3M_\text{Pl}^2}$ dan $3H\dot{\phi} \approx -V'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\dot{\phi}^2/(2V) \approx \frac{1}{3}\epsilon_V$ sehingga $\epsilon_V \ll 1$ menjamin dominasi potensial. 2) Diferensialkan $3H\dot{\phi} \approx -V'$ terhadap waktu untuk mendapatkan $\ddot{\phi}/(3H\dot{\phi}) \approx \frac{1}{3}(\epsilon_V - \eta_V)$. 3) Syaratkan $\epsilon_V \ll 1$ dan $|\eta_V| \ll 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V(\phi) = \frac{1}{2}m^2\phi^2$, diperoleh $\epsilon_V = \eta_V = 2M_\text{Pl}^2/\phi^2$. Pada $\phi = 14 M_\text{Pl}$, $\epsilon_V = \eta_V = 2/196 \approx 0{,}0102$. Latihan: Hitung $\epsilon_V$ dan $\eta_V$ untuk $V(\phi) = \frac{\lambda}{4}\phi^4$ pada $\phi = 20 M_\text{Pl}$. Jawaban: $V'/V = 4/\phi \Rightarrow \epsilon_V = 8 M_\text{Pl}^2/\phi^2 = 8/400 = 0{,}020$; $V''/V = 12/\phi^2 \Rightarrow \eta_V = 12/400 = 0{,}030$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada orde pertama <em>slow-roll</em> untuk medan tunggal kanonik; koreksi orde tinggi hanya disinggung singkat pada Bab 5E.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kerja utama di Bab 8–11 serta evaluasi model di Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Parameter Slow-Roll Hubble (ε_H, η_H) dan Potensial (ε_V, η_V)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerancuan konvensi tanda dan definisi di berbagai literatur kosmologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan aproksimasi $\epsilon_H \approx \epsilon_V$ dan $\eta_H \approx \eta_V - \epsilon_V$ (konvensi $\eta_H = -\ddot{\phi}/(H\dot{\phi})$) serta membandingkannya dengan konvensi $\eta_{2H} = \dot{\epsilon}_H/(H\epsilon_H)$.</p>
  <h4>Poin bahasan</h4><p>Mengapa literatur menggunakan dua atau tiga konvensi $\eta$ berbeda (Baumann vs Planck Collaboration); risiko salah faktor 2 atau tanda saat menghitung $n_s = 1 - 6\epsilon_V + 2\eta_V$ vs $1 - 2\epsilon_H - \eta_{2H}$ (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\epsilon_H = -\dot{H}/H^2$; $\epsilon_2 = \dot{\epsilon}_H/(H\epsilon_H)$; $\eta_H = -\ddot{\phi}/(H\dot{\phi})$; relasi $\epsilon_2 \approx 4\epsilon_V - 2\eta_V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan $\dot{\phi} \approx -V'/(3H)$ dan $H^2 \approx V/(3M_\text{Pl}^2)$ untuk menunjukkan $\epsilon_H \approx \epsilon_V$. 2) Diferensialkan $\ln \epsilon_V$ terhadap $N$ ($dN = Hdt$) untuk memperoleh $\epsilon_2 = 4\epsilon_V - 2\eta_V$. 3) Verifikasi ekuivalensi $n_s - 1 = -2\epsilon_H - \epsilon_2 = -6\epsilon_V + 2\eta_V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\epsilon_V = 0{,}010$ dan $\eta_V = 0{,}002$, maka $\epsilon_2 \approx 4(0{,}010) - 2(0{,}002) = 0{,}036$, sehingga $n_s - 1 \approx -2(0{,}010) - 0{,}036 = -0{,}056$ (cocok dengan $-6(0{,}010) + 2(0{,}002) = -0{,}056$). Latihan: Hitung $\epsilon_2$ dan $n_s$ jika $\epsilon_V = 0{,}0002$ dan $\eta_V = -0{,}016$. Jawaban: $\epsilon_2 = 4(0{,}0002) - 2(-0{,}016) = 0{,}0328$; $n_s = 1 - 0{,}0012 - 0{,}032 = 0{,}9668$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau konvensi standar Hubble-flow dan potensial; tidak membahas hirarki tak hingga parameter <em>slow-roll</em>.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda saat membaca makalah Planck 2018 (Bab 17) dan menghitung $n_s$ (Bab 9).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung Jumlah e-Fold dari Bentuk Potensial V(φ)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus integral $N(\phi) = \frac{1}{M_\text{Pl}^2}\int_{\phi_\text{end}}^{\phi}\frac{V}{V'}\,d\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi variabel waktu $t$ menjadi nilai medan $\phi$ agar posisi keluar horizon $\phi_*$ dapat dihitung langsung untuk sembarang potensial analitik.</p>
  <h4>Poin bahasan</h4><p>Penentuan ujung inflasi $\phi_\text{end}$ dari kondisi $\epsilon_V(\phi_\text{end}) = 1$ (atau $|\eta_V| = 1$ pada <em>small-field</em>); tanda integral agar $N \gt  0$ baik saat $V' \gt  0$ maupun $V' \lt  0$ (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$N(\phi_*) = \int_{t_*}^{t_\text{end}} H\,dt \approx \frac{1}{M_\text{Pl}^2}\int_{\phi_\text{end}}^{\phi_*} \frac{V}{V'}\,d\phi = \int_{\phi_\text{end}}^{\phi_*} \frac{|d\phi|}{M_\text{Pl}\sqrt{2\epsilon_V}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $dN = H\,dt = (H/\dot{\phi})\,d\phi$. 2) Substitusi $\dot{\phi} \approx -V'/(3H)$ dan $3H^2 \approx V/M_\text{Pl}^2$. 3) Dapatkan $dN \approx -(V/V')\,d\phi/M_\text{Pl}^2$, lalu balik batas integral menjadi dari $\phi_\text{end}$ ke $\phi_*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V(\phi) = V_0 \phi^p$, $V/V' = \phi/p$, sehingga $N = (\phi_*^2 - \phi_\text{end}^2)/(2p M_\text{Pl}^2)$. Dengan $\epsilon_V = p^2 M_\text{Pl}^2/(2\phi^2) = 1$, diperoleh $\phi_\text{end}^2 = p^2 M_\text{Pl}^2/2$ dan $N \approx \phi_*^2/(2p M_\text{Pl}^2) - p/4$. Latihan: Untuk $p = 2$ dan $N = 60$, hitung $\phi_*/M_\text{Pl}$ eksak termasuk suku $\phi_\text{end}$. Jawaban: $\phi_*^2/M_\text{Pl}^2 = 4(60 + 0{,}5) = 242 \Rightarrow \phi_* \approx 15{,}56\,M_\text{Pl}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rezim <em>slow-roll</em> tunggal; untuk fitur tajam atau titik infleksi (<em>ultra-slow-roll</em>) dibutuhkan integrasi numerik penuh.</p>
  <h4>Keterkaitan</h4><p>Alat hitung utama untuk menurunkan prediksi $(n_s(N_*), r(N_*))$ di Bab 11 dan Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung Parameter Turunan Ketiga ξ²_V untuk Running Indeks Spektral</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan parameter orde kedua $\xi_V^2$ yang mengendalikan ketergantungan skala $n_s(k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan $\xi_V^2 = M_\text{Pl}^4 V' V'''/V^2$ dan menunjukkan mengapa <em>slow-roll</em> tunggal standar memprediksi $|\alpha_s| \sim (n_s - 1)^2 \sim 10^{-3}$.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\xi_V^2$ dengan <em>running</em> indeks spektral $\alpha_s = dn_s/d\ln k$; konsistensi terhadap batas observasi Planck 2018 ($\alpha_s = -0{,}0045 \pm 0{,}0067$); peran $\xi_V^2$ dalam mendeteksi fitur potensial (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\xi_V^2 = M_\text{Pl}^4 \frac{V' V'''}{V^2}$; $\alpha_s = \frac{dn_s}{d\ln k} \approx 16\epsilon_V \eta_V - 24\epsilon_V^2 - 2\xi_V^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan $d/d\ln k \approx -d/dN \approx M_\text{Pl}^2 (V'/V) d/d\phi$ (tanda sesuai konvensi $N$ dihitung mundur dari akhir inflasi). 2) Turunkan $n_s - 1 = -6\epsilon_V + 2\eta_V$. 3) Kumpulkan suku kuadratik $\epsilon_V^2, \epsilon_V\eta_V$ dan suku $\xi_V^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V \propto \phi^2$, $V''' = 0$ sehingga $\xi_V^2 = 0$; dengan $\epsilon_V = \eta_V = 1/(2N+1) \approx 0{,}0083$ ($N=60$), maka $\alpha_s \approx 16\epsilon^2 - 24\epsilon^2 = -8\epsilon^2 \approx -5{,}5\times 10^{-4}$. Latihan: Untuk $V \propto \phi^4$ pada $N = 60$, hitung $\alpha_s$ (gunakan $\epsilon_V = 0{,}0167$, $\eta_V = 0{,}0250$, $\xi_V^2 = 0{,}000417$). Jawaban: $16(0{,}0167)(0{,}0250) - 24(0{,}0167)^2 - 2(0{,}000417) \approx 0{,}00668 - 0{,}00669 - 0{,}000834 \approx -0{,}00085$ (orde $-10^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke <em>running of the running</em> $\beta_s = d^2 n_s/d(\ln k)^2$ secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Langsung terhubung ke analisis spektrum $n_s(k)$ di Bab 9C dan uji Planck 2018 di Bab 17A.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan Slow-Roll: Ultra-Slow-Roll dan Fitur Potensial Tajam</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi fisis ketika suku percepatan $\ddot{\phi}$ tidak lagi dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dinamika <em>ultra-slow-roll</em> ($V' \approx 0$ namun $\dot{\phi} \neq 0$) dan dampaknya terhadap pertumbuhan perturbasi pada skala kecil.</p>
  <h4>Poin bahasan</h4><p>Transisi ke rezim $\ddot{\phi} + 3H\dot{\phi} \approx 0 \Rightarrow \dot{\phi} \propto a^{-3}$; mengapa $|\eta_H| \approx 3$ melanggar hampiran <em>slow-roll</em> namun $\epsilon_H$ justru turun drastis $\propto a^{-6}$; aplikasi konseptual pada penguatan fluktuasi skala kecil (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rezim <em>ultra-slow-roll</em>: $\ddot{\phi} \approx -3H\dot{\phi}$, $\epsilon_H \propto a^{-6}$, $\epsilon_2 = \dot{\epsilon}_H/(H\epsilon_H) \approx -6$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Atur $V'(\phi) = 0$ pada persamaan Klein–Gordon (4B). 2) Integralkan $\dot{\phi} \propto a^{-3}$. 3) Hitung $\epsilon_H = \dot{\phi}^2/(2H^2 M_\text{Pl}^2) \propto a^{-6}$ dan verifikasi bahwa $\epsilon_2 = -6$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama $2$ <em>e-fold</em> dalam fase <em>ultra-slow-roll</em>, kecepatan medan $\dot{\phi}$ meluruh faktor $e^{-6} \approx 2{,}48\times 10^{-3}$ dan $\epsilon_H$ turun faktor $e^{-12} \approx 6{,}1\times 10^{-6}$. Latihan: Karena $\mathcal{P}_\mathcal{R} \propto H^2/\epsilon_H$, berapa faktor penguatan naif spektrum daya skala kecil selama $2$ <em>e-fold</em> tersebut? Jawaban: $e^{+12} \approx 1{,}63\times 10^5$ kali.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberikan gambaran pengantar pelanggaran <em>slow-roll</em>; tidak membahas distribusi massa <em>primordial black holes</em> secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas berlakunya hampiran Bab 5A–D sebelum beralih ke skala energi inflasi pada Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Skala Energi Inflasi, Potensial Efektif, dan Rezim Sub-Planckian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan besaran teramati ($A_s$ dan batas atas $r$) langsung dengan skala energi fisik inflasi $V^{1/4}$ serta laju ekspansi $H_*$ dalam satuan GeV, sekaligus memeriksa syarat konsistensi teori medan efektif (EFT) di bawah skala Planck.</p>
  <details>
  <summary><h3>A. Menentukan Skala Energi Inflasi dari Rasio Tensor-ke-Skalar r</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan langsung $V_*^{1/4} \approx 1{,}06\times 10^{16}\text{ GeV}\,(r/0{,}01)^{1/4}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan amplitudo skalar terukur $A_s \approx 2{,}1\times 10^{-9}$ untuk menerjemahkan batas atas observasi $r$ menjadi batas atas skala energi vakum inflasi.</p>
  <h4>Poin bahasan</h4><p>Signifikansi bahwa $r \sim 0{,}01\text{–}0{,}03$ menguji fisika pada skala penyatuan agung (GUT, $\sim 10^{16}\text{ GeV}$), sekitar $10^{12}$ kali energi LHC; implikasi ketiadaan deteksi $r$ terhadap batas atas $H_*$ (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_* = \frac{3\pi^2}{2} A_s r M_\text{Pl}^4$; $H_* = \pi M_\text{Pl}\sqrt{\frac{A_s r}{2}}$; batas BK18 $r_{0{,}05} \lt  0{,}036$ ($95\%$ CL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan $\mathcal{P}_t = 2H_*^2/(\pi^2 M_\text{Pl}^2) = r A_s$. 2) Pecahkan $H_*$ dalam satuan GeV menggunakan $M_\text{Pl} = 2{,}435\times 10^{18}\text{ GeV}$. 3) Gunakan $V_* = 3 M_\text{Pl}^2 H_*^2$ dan ambil akar pangkat empatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $A_s = 2{,}1\times 10^{-9}$ dan batas BK18 $r \lt  0{,}036$, diperoleh $V_*^{1/4} \lt  (1{,}5\pi^2 \times 2{,}1\times 10^{-9} \times 0{,}036)^{1/4} M_\text{Pl} \approx 1{,}46\times 10^{16}\text{ GeV}$. Latihan: Jika LiteBIRD kelak mendeteksi $r = 0{,}003$, berapa perkiraan skala energi inflasi $V_*^{1/4}$ (gunakan koefisien $1{,}06\times 10^{16}\text{ GeV}$ pada $r = 0{,}01$)? Jawaban: $1{,}06\times 10^{16} \times (0{,}3)^{1/4} \approx 7{,}85\times 10^{15}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada inflasi <em>slow-roll</em> tunggal dengan sumber gelombang gravitasi murni dari fluktuasi vakum metrik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan definisi $H_*$ (Bab 4) dengan deteksi mode-B (Bab 10) dan target LiteBIRD (Bab 18).</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi COBE/Planck pada Amplitudo Skalar A_s</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kendala $V/\epsilon_V$ dari pengukuran presisi $A_s \approx 2{,}1\times 10^{-9}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara tinggi potensial, parameter $\epsilon_V$, dan kopling bebas dalam model inflasi agar cocok dengan besar fluktuasi CMB.</p>
  <h4>Poin bahasan</h4><p>Mengapa <em>self-coupling</em> maupun massa inflaton harus sangat kecil dibandingkan skala Planck; konsekuensi penyetelan halus amplitudo pada berbagai kelas model (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_s = \frac{V_*}{24\pi^2 M_\text{Pl}^4 \epsilon_V} \approx 2{,}10\times 10^{-9}$; $\frac{V_*^{1/4}}{\epsilon_V^{1/4}} \approx 6{,}6\times 10^{16}\text{ GeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis $A_s = \frac{H_*^2}{8\pi^2 M_\text{Pl}^2 \epsilon_V}$. 2) Substitusi $H_*^2 = V_*/(3M_\text{Pl}^2)$. 3) Nyatakan syarat $V_*/M_\text{Pl}^4 = 24\pi^2 A_s \epsilon_V \approx 4{,}97\times 10^{-7}\epsilon_V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V(\phi) = \frac{1}{2}m^2\phi^2$ dengan $N_* = 60$ ($\epsilon_V \approx 0{,}0083$, $\phi_* \approx 15{,}5 M_\text{Pl}$), normalisasi $A_s$ memaksa $m/M_\text{Pl} \approx 6\times 10^{-6}$ ($m \approx 1{,}5\times 10^{13}\text{ GeV}$). Latihan: Jika suatu model <em>small-field</em> memiliki $\epsilon_V = 10^{-8}$, berapa skala energi $V_*^{1/4}$ yang dituntut oleh normalisasi $A_s$? Jawaban: $6{,}6\times 10^{16} \times (10^{-8})^{1/4} = 6{,}6\times 10^{14}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memanfaatkan nilai pusat $A_s$; mengabaikan degenerasi kecil dengan kedalaman optik reionisasi $\tau$.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menentukan nilai massa/kopling pada model-model Bab 13.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kerapatan Energi Sub-Planckian dan Keabsahan Gravitasi Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa syarat $V_* \ll M_\text{Pl}^4$ dan $H_* \ll M_\text{Pl}$ agar koreksi gravitasi kuantum tetap tertekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan skala energi inflasi yang diizinkan data dengan massa Planck tereduksi $M_\text{Pl} = 2{,}435\times 10^{18}\text{ GeV}$.</p>
  <h4>Poin bahasan</h4><p>Mengapa meskipun $\phi$ bisa super-Planckian ($\Delta\phi \gt  M_\text{Pl}$), kerapatan energi $V_*$ tetap jauh di bawah $M_\text{Pl}^4$; pembedaan penting antara <em>super-Planckian field excursion</em> dan <em>super-Planckian energy density</em> (Lyth 1997; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kerapatan energi $V_*/M_\text{Pl}^4$; rasio kelengkungan $H_*/M_\text{Pl} = \sqrt{V_*/(3M_\text{Pl}^4)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan batas $V_*^{1/4} \lt  1{,}46\times 10^{16}\text{ GeV}$ dari Bab 6A. 2) Hitung $(V_*^{1/4}/M_\text{Pl})^4$. 3) Hitung $H_*/M_\text{Pl}$ untuk mengonfirmasi bahwa kelengkungan ruang-waktu bersifat semiklasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $V_*^{1/4} = 1{,}46\times 10^{16}\text{ GeV}$ dan $M_\text{Pl} = 2{,}435\times 10^{18}\text{ GeV}$, diperoleh $V_*^{1/4}/M_\text{Pl} = 6{,}0\times 10^{-3}$, sehingga $V_*/M_\text{Pl}^4 \approx 1{,}3\times 10^{-9}$ dan $H_*/M_\text{Pl} \approx 2{,}1\times 10^{-5}$. Latihan: Untuk skala energi inflasi elektrolemah $V_*^{1/4} = 100\text{ GeV}$, berapa orde magnitudo rasio $H_*/M_\text{Pl}$? Jawaban: $(100/2{,}435\times 10^{18})^2 / \sqrt{3} \approx 9{,}7\times 10^{-34}$.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas validitas semiklasik; tidak mengkaji gravitasi kuantum penuh (string/LQG).</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks fisis bagi perdebatan <em>large-field</em> dan masalah $\eta$ pada Bab 6D–E serta Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Eta (η-Problem) dalam Teori Medan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sensitivitas kelengkungan potensial inflaton terhadap operator berdimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana suku koreksi tak teredam $c_6 \frac{V_0 \phi^2}{M_\text{Pl}^2}$ secara generik menggeser $\eta_V$ menjadi orde $\mathcal{O}(1)$ sehingga merusak inflasi.</p>
  <h4>Poin bahasan</h4><p>Asal usul operator dimensi-6 dari integrasi derajat kebebasan berat di skala Planck; mengapa perlindungan simetri (misalnya <em>shift symmetry</em> $\phi \to \phi + c$ atau simetri skala asimtotik) dibutuhkan agar <em>slow-roll</em> stabil (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial EFT: $V_\text{eff}(\phi) = V_0(\phi) + c\frac{V_0(\phi)}{M_\text{Pl}^2}\phi^2 + \dots$; pergeseran $\Delta\eta_V \approx 2c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung turunan kedua dari suku koreksi $\Delta V = c V_0 (\phi/M_\text{Pl})^2$: $\Delta V'' = 2c V_0 / M_\text{Pl}^2$. 2) Substitusi ke $\eta_V = M_\text{Pl}^2 V''/V$. 3) Simpulkan $\Delta\eta_V \approx 2c$; untuk $|\eta_V| \lesssim 0{,}02$, perlu $|c| \lesssim 0{,}01$ atau simetri pelindung.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika koefisien alamiah $c = 0{,}5$ tanpa simetri pelindung, maka $\Delta\eta_V = +1{,}0$, menyebabkan inflasi berhenti dalam kurang dari $1$ <em>e-fold</em>. Latihan: Berapa batas atas $|c|$ yang diizinkan agar kontribusi koreksi $\Delta\eta_V$ tidak melampaui $0{,}005$? Jawaban: $2|c| \le 0{,}005 \Rightarrow |c| \le 0{,}0025$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif EFT inflasi tanpa menurunkan deret lengkap operator Lagrangian supergravitasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca memahami keunggulan model dengan simetri (Starobinsky/Higgs/axion) di Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Waktu Kosmik Inflasi dengan Skala Energi Vakum</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi $H_*$ dari satuan energi (GeV) ke skala waktu fisik dalam detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi satu <em>e-fold</em> ($t_H = \hbar / H_*$) dan total durasi 60 <em>e-fold</em> untuk berbagai kandidat skala energi inflasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa buku teks populer menyebut inflasi berlangsung pada $10^{-36}\text{–}10^{-32}$ detik—dan menjelaskan bahwa angka tersebut bergantung pada asumsi $V_*^{1/4} \sim 10^{15}\text{–}10^{16}\text{ GeV}$ yang sebenarnya belum pasti (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi natural ke SI: $t_H = \hbar / E_H$, dengan $\hbar = 6{,}582\times 10^{-25}\text{ GeV}\cdot\text{s}$; total durasi $\Delta t = N t_H$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil $H_*$ dalam GeV dari Bab 6A. 2) Hitung waktu Hubble $t_H = \hbar / H_*$ dalam detik. 3) Kalikan dengan $N = 60$ untuk memperoleh durasi ekspansi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $H_* = 5\times 10^{13}\text{ GeV}$ ($r \approx 0{,}036$), diperoleh $t_H = 6{,}582\times 10^{-25} / (5\times 10^{13}) \approx 1{,}32\times 10^{-38}\text{ s}$, sehingga $60$ <em>e-fold</em> berlangsung selama $\sim 7{,}9\times 10^{-37}\text{ s}$. Latihan: Berapa durasi $60$ <em>e-fold</em> jika skala energi inflasi turun ke $V_*^{1/4} = 10^{10}\text{ GeV}$ (sehingga $H_* \approx 2{,}37\times 10^1\text{ GeV}$)? Jawaban: $t_H \approx 2{,}78\times 10^{-26}\text{ s}$ dan $60\,t_H \approx 1{,}67\times 10^{-24}\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada durasi era inflasi; posisi kronologis lengkap hingga sekarang berada pada Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menutup blok mekanisme latar (Bab 1–6) dan membuka asal usul kuantum anisotropi di Bab 7.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fluktuasi Kuantum pada Ruang de Sitter (Gambaran Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme fisik bagaimana osilasi titik-nol kuantum medan skalar tak bermassa dalam ruang-waktu de Sitter teregang melampaui horizon dan membeku menjadi fluktuasi klasik. Penurunan teori kuantum medan penuh pada ruang melengkung dibatasi sesuai cabang Fisika Kuantum.</p>
  <details>
  <summary><h3>A. Dekomposisi Medan Inflaton: Latar Homogen dan Perturbasi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan medan inflaton menjadi nilai latar $\bar{\phi}(t)$ dan fluktuasi spasial $\delta\phi(\mathbf{x}, t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspansi perturbasi orde linear dalam ruang Fourier dan mengidentifikasi peran mode komoving $k$ yang berevolusi independen.</p>
  <h4>Poin bahasan</h4><p>Linearitas selama $|\delta\phi| \ll \bar{\phi}$ (atau $\zeta \sim 10^{-5} \ll 1$); arti fisik ekspansi Fourier $\delta\phi_\mathbf{k}(t)$ sebagai osilator harmonik terpisah (Mukhanov & Chibisov 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi(\mathbf{x}, t) = \bar{\phi}(t) + \delta\phi(\mathbf{x}, t)$; transformasi Fourier $\delta\phi_\mathbf{k}(t) = \int d^3x\, e^{-i\mathbf{k}\cdot\mathbf{x}} \delta\phi(\mathbf{x}, t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $\phi = \bar{\phi} + \delta\phi$ ke persamaan Klein–Gordon. 2) Pisahkan suku orde ke-0 (latar) dan orde ke-1 (perturbasi). 3) Transformasikan ke ruang Fourier sehingga $\nabla^2 \to -k^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V(\phi) = \frac{1}{2}m^2\phi^2$, persamaan mode linear adalah $\ddot{\delta\phi}_k + 3H\dot{\delta\phi}_k + (k^2/a^2 + m^2)\delta\phi_k = 0$ (mengabaikan backreaction metrik pada pendekatan medan uji). Latihan: Ketika mode masih jauh di dalam horizon ($k/a \gg H$ dan $k/a \gg m$), suku mana yang mendominasi persamaan gerak tersebut? Jawaban: Suku osilasi $(k^2/a^2)\delta\phi_k$, sehingga mode berperilaku seperti gelombang datar biasa.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan pengantar pada batas de Sitter tanpa membahas <em>gauge</em> metrik penuh (masuk di Bab 8A).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika latar Bab 4 dengan persamaan mode waktu konformal di Bab 7B.</p>
  </details>
  <details>
  <summary><h3>B. Osilator Harmonik Kosmologis dalam Waktu Konformal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persamaan mode menjadi bentuk osilator berfrekuensi bergantung waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan variabel yang diskalakan $v_k = a\,\delta\phi_k$ dan waktu konformal $\tau$ untuk mereduksi suku gesekan Hubble menjadi massa efektif negatif $-2/\tau^2$.</p>
  <h4>Poin bahasan</h4><p>Analogi mekanika kuantum osilator harmonik dengan frekuensi $\omega_k^2(\tau) = k^2 - 2/\tau^2$; perbedaan rezim subhorizon ($|k\tau| \gg 1$) dan superhorizon ($|k\tau| \ll 1$) (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_k(\tau) \equiv a(\tau)\delta\phi_k(\tau)$; $v_k'' + \left(k^2 - \frac{a''}{a}\right)v_k = 0$; di ruang de Sitter $a''/a = 2/\tau^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan $dt = a\,d\tau$ dan definisi $' = d/d\tau$. 2) Substitusi $\delta\phi_k = v_k/a$ sehingga suku $v_k'$ saling menghilangkan. 3) Untuk $a(\tau) = -1/(H\tau)$, hitung $a'/a = -1/\tau$ dan $a''/a = 2/\tau^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika $-k\tau = 10$ (jauh di dalam horizon), $\omega_k^2/k^2 = 1 - 2/100 = 0{,}98$ (hampir osilator harmonik bebas). Saat $-k\tau = 0{,}5$ (di luar horizon), $\omega_k^2/k^2 = 1 - 8 = -7 \lt  0$ sehingga osilasi berhenti dan amplitudo mulai membesar. Latihan: Pada nilai $|k\tau|$ berapakah frekuensi kuadrat $\omega_k^2(\tau)$ tepat berubah tanda dari positif ke negatif? Jawaban: $k^2 = 2/\tau^2 \Rightarrow |k\tau| = \sqrt{2} \approx 1{,}414$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau medan skalar uji tak bermassa pada latar de Sitter; generalisasi ke variabel Mukhanov–Sasaki ada di Bab 8B.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung pemilihan kondisi awal vakum Bunch–Davies pada Bab 7C.</p>
  </details>
  <details>
  <summary><h3>C. Vakum Bunch–Davies dan Prinsip Ketidakpastian pada Subhorizon</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kondisi awal kuantum unik bagi mode jauh di dalam horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana batas $|k\tau| \gg 1$ memulihkan ruang Minkowski datar sehingga mode energi terendah memilih solusi gelombang bidang positif.</p>
  <h4>Poin bahasan</h4><p>Makna fisis vakum adiabatik terendah; mengapa tidak boleh mengosongkan fluktuasi titik-nol akibat prinsip ketidakpastian Heisenberg; pengantar bahwa amplitudo titik-nol proporsional terhadap $1/\sqrt{2k}$ (Mukhanov & Chibisov 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi batas Bunch–Davies: $v_k(\tau) \to \frac{1}{\sqrt{2k}} e^{-ik\tau}$ saat $k\tau \to -\infty$; solusi eksak de Sitter $v_k(\tau) = \frac{e^{-ik\tau}}{\sqrt{2k}}\left(1 - \frac{i}{k\tau}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil limit $|k\tau| \to \infty$ pada solusi eksak untuk mengonfirmasi pemulihan $e^{-ik\tau}/\sqrt{2k}$. 2) Verifikasi substitusi langsung solusi eksak ke $v_k'' + (k^2 - 2/\tau^2)v_k = 0$. 3) Amati perilaku ketika $|k\tau| \ll 1$: $|v_k| \approx 1/(\sqrt{2k}|k\tau|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena $a = -1/(H\tau)$, pada limit superhorizon $|k\tau| \ll 1$, amplitudo medan fisik adalah $|\delta\phi_k| = |v_k|/a \approx H/\sqrt{2k^3}$ yang konstan terhadap waktu. Latihan: Jika suatu mode berada di $|k\tau| = 100$, berapa rasio besar suku tambahan $|-i/(k\tau)|$ terhadap suku utama $1$? Jawaban: $1/100 = 0{,}01$ ($1\%$).</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif tanpa menurunkan operator kreasi-anihilasi QFT penuh maupun perdebatan vakum non-Bunch–Davies.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai di Bab 7D untuk menghitung amplitudo fluktuasi $H/(2\pi)$.</p>
  </details>
  <details>
  <summary><h3>D. Amplitudo Pembekuan Fluktuasi δφ ≈ H/(2π) di Luar Horizon</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan varians fluktuasi per interval logaritmik bilangan gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung spektrum daya medan uji tak bermassa $\mathcal{P}_{\delta\phi}(k) = \left(\frac{H}{2\pi}\right)^2$ saat mode melintasi horizon ($k = aH$).</p>
  <h4>Poin bahasan</h4><p>Mengapa amplitudo tipikal fluktuasi medan skalar ditentukan oleh suhu Hawking de Sitter $T_\text{dS} = H/(2\pi)$; independensi terhadap $k$ sebagai cikal bakal spektrum invarian skala (Mukhanov & Chibisov 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{P}_{\delta\phi}(k) = \frac{k^3}{2\pi^2} |\delta\phi_k|^2$; hasil de Sitter $\mathcal{P}_{\delta\phi}(k) = \left(\frac{H}{2\pi}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil limit $|k\tau| \ll 1$ dari Bab 7C: $|\delta\phi_k|^2 = \frac{H^2}{2k^3}$. 2) Kalikan dengan faktor ruang fase $\frac{k^3}{2\pi^2}$. 3) Faktor $k^3$ saling meniadakan sehingga diperoleh $\mathcal{P}_{\delta\phi}(k) = \frac{H^2}{4\pi^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $H_* = 10^{13}\text{ GeV}$, maka amplitudo RMS fluktuasi kuantum per interval logaritmik adalah $\delta\phi_\text{rms} = H_*/(2\pi) \approx 1{,}59\times 10^{12}\text{ GeV}$. Latihan: Jika $H_*$ meningkat tiga kali lipat, berapa faktor perubahan spektrum daya $\mathcal{P}_{\delta\phi}(k)$? Jawaban: $3^2 = 9$ kali lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk medan tak bermassa ($m \ll H$); medan berat ($m \gtrsim H$) mengalami peluruhan eksponensial yang hanya disinggung sepintas.</p>
  <h4>Keterkaitan</h4><p>Rumus $\delta\phi \approx H/(2\pi)$ langsung diterjemahkan menjadi perturbasi kelengkungan $\mathcal{R}$ pada Bab 8C.</p>
  </details>
  <details>
  <summary><h3>E. Transisi Kuantum-ke-Klasik dan Pemerasan Keadaan (Squeezing)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual mengapa fluktuasi kuantum diperlakukan sebagai medan stokastik klasik saat masuk kembali ke CMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan bagaimana pertumbuhan mode dominan (<em>growing mode</em>) dibandingkan mode meluruh (<em>decaying mode</em>) menekan efek komutator kuantum secara eksponensial di luar horizon.</p>
  <h4>Poin bahasan</h4><p>Konsep <em>quantum squeezing</em> dan <em>decoherence</em> lingkungan pada skala superhorizon; mengapa observabel CMB hanya mengukur pola korelasi Gaussian klasik dan sulit membuktikan sifat non-klasikal tanpa pengukuran <em>Bell-like</em> khusus (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pemerasan $\propto a^2 \propto e^{2N}$; rasio suku meluruh terhadap mode konstan $\sim a^{-3} \propto e^{-3N}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan solusi mode di luar horizon menjadi mode konstan dan mode meluruh $\propto \tau^3$. 2) Setelah $N$ <em>e-fold</em> di luar horizon, hitung penekanan mode meluruh $e^{-3N}$. 3) Karena kedua konjugat kanonik ($\delta\phi_k$ dan momentumnya) hampir sefasa, keadaan kuantum menjadi sangat terperas (<em>highly squeezed</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah hanya $N = 10$ <em>e-fold</em> di luar horizon, rasio mode meluruh terhadap mode konstan jatuh sebesar $e^{-30} \approx 9{,}36\times 10^{-14}$. Latihan: Berapa <em>e-fold</em> setelah keluar horizon agar faktor penekanan $e^{-3N}$ mencapai $10^{-6}$? Jawaban: $3N = 6\ln 10 \approx 13{,}82 \Rightarrow N \approx 4{,}61$ <em>e-fold</em>.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan konseptual fisika kosmologi; tidak membahas teori dekoherensi matriks densitas maupun informasi kuantum formal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan menyiapkan formalisme invarian <em>gauge</em> perturbasi kelengkungan pada Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perturbasi Kelengkungan Primordial dan Pembekuan di Luar Horizon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan fluktuasi medan inflaton $\delta\phi$ menjadi besaran metrik yang invarian terhadap perubahan koordinat (<em>gauge-invariant</em>), yakni perturbasi kelengkungan komoving $\mathcal{R}$ (atau $\zeta$), serta membuktikan kekekalannya pada skala superhorizon.</p>
  <details>
  <summary><h3>A. Masalah Gauge dan Perturbasi Kelengkungan Komoving ℛ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa $\delta\phi$ sendiri bergantung pada pilihan irisan waktu kosmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan irisan <em>spatially flat</em> dan irisan <em>comoving</em> ($\delta\phi = 0$) serta menunjukkan hubungan pergeseran waktu $\delta t = -\delta\phi/\dot{\phi}$ yang memunculkan perturbasi kelengkungan $\mathcal{R}$.</p>
  <h4>Poin bahasan</h4><p>Mengapa pergeseran waktu lokal di akhir inflasi menyebabkan berbagai wilayah masuk ke era radiasi pada waktu sedikit berbeda—sehingga memicu perbedaan suhu CMB (Mukhanov & Chibisov 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan datar: $\delta t = -\frac{\delta\phi}{\dot{\phi}}$; perturbasi kelengkungan $\mathcal{R} = -H\delta t = \frac{H}{\dot{\phi}}\delta\phi$ (tanda sesuai konvensi Baumann).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari wilayah di mana medan $\bar{\phi} + \delta\phi$ tertinggal atau lebih maju dalam waktu sebesar $\delta t = \delta\phi/\dot{\phi}$. 2) Hitung perbedaan ekspansi lokal $\delta N = H\delta t$. 3) Identifikasi $\mathcal{R} = -H\delta\phi/\dot{\phi}$ sebagai besaran invarian <em>gauge</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $\delta\phi_\text{rms} = H/(2\pi) = 1{,}6\times 10^{12}\text{ GeV}$ dan $|\dot{\phi}|/H = \sqrt{2\epsilon_H}M_\text{Pl} \approx 3{,}4\times 10^{17}\text{ GeV}$ ($\epsilon_H = 0{,}01$), maka $|\mathcal{R}_\text{rms}| \approx 1{,}6\times 10^{12}/(3{,}4\times 10^{17}) \approx 4{,}7\times 10^{-6}$ (per mode; faktor normalisasi spektrum menghasilkan $\sim 4{,}6\times 10^{-5}$). Latihan: Jika $\epsilon_H$ diperkecil menjadi $1/4$ dari semula pada $H$ yang tetap, berapa faktor perubahan amplitudo $|\mathcal{R}|$? Jawaban: Karena $|\mathcal{R}| \propto 1/\sqrt{\epsilon_H}$, amplitudo meningkat $\sqrt{4} = 2$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau intuisi geometris transformasi <em>gauge</em> linear; tidak menurunkan aksi orde kedua penuh Maldacena.</p>
  <h4>Keterkaitan</h4><p>Memberikan justifikasi geometris bagi rumus spektrum daya $\mathcal{P}_\mathcal{R}$ pada Bab 8C.</p>
  </details>
  <details>
  <summary><h3>B. Variabel Mukhanov–Sasaki dan Penggabungan Medan dengan Metrik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan perturbasi materi dan metrik dalam satu persamaan skalar eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan variabel kanonik $v = z\mathcal{R}$ dengan faktor latar $z = a\dot{\phi}/H$ yang menangkap penyimpangan dari de Sitter murni.</p>
  <h4>Poin bahasan</h4><p>Mengapa persamaan Mukhanov–Sasaki menjadi standar emas perhitungan numerik inflasi ketika <em>slow-roll</em> dilanggar (misalnya pada fitur potensial atau <em>ultra-slow-roll</em>); batas <em>slow-roll</em> yang memulihkan $z''/z \approx 2/\tau^2$ (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$z \equiv a\frac{\dot{\phi}}{H} = a M_\text{Pl}\sqrt{2\epsilon_H}$; $v_k'' + \left(k^2 - \frac{z''}{z}\right)v_k = 0$; $\mathcal{R}_k = v_k / z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $z''/z$ terhadap $a''/a$ untuk kasus <em>slow-roll</em> ketika $\epsilon_H$ dan $\eta_H$ hampir konstan. 2) Ekspansi orde pertama: $\frac{z''}{z} \approx \frac{\nu^2 - 1/4}{\tau^2}$ dengan $\nu \approx \frac{3}{2} + 2\epsilon_H - \eta_H$ (konvensi $\eta_H = -\ddot{\phi}/(H\dot{\phi})$). 3) Catat bahwa deviasi $\nu - 3/2$ inilah sumber kemiringan spektral $n_s - 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika $\epsilon_H = 0{,}01$ dan $\eta_H = 0{,}00$, diperoleh $\nu \approx 1{,}52$, sehingga indeks fungsi Hankel sedikit bergeser dari nilai de Sitter murni $3/2$. Latihan: Jika $z''/z = (\nu^2 - 1/4)/\tau^2$ dengan $\nu = 3/2$, berapa nilai numerik $\nu^2 - 1/4$? Jawaban: $(9/4) - (1/4) = 2$, tepat memulihkan kasus de Sitter $2/\tau^2$ pada Bab 7B.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan persamaan Mukhanov–Sasaki tanpa melakukan penurunan variasi aksi ADM orde kedua penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis dari Bab 7B–C ke spektrum daya $\mathcal{P}_\mathcal{R}(k)$ (8C) dan indeks spektral $n_s$ (Bab 9).</p>
  </details>
  <details>
  <summary><h3>C. Spektrum Daya Perturbasi Kelengkungan Primordial 𝒫_ℛ(k)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar $\mathcal{P}_\mathcal{R}(k) = \left.\frac{H^2}{8\pi^2 M_\text{Pl}^2 \epsilon_H}\right|_{k=aH}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan spektrum de Sitter $\mathcal{P}_{\delta\phi} = (H/2\pi)^2$ dengan faktor konversi $\mathcal{R} = (H/\dot{\phi})\delta\phi$ untuk memperoleh ekspresi utama kosmologi inflasi.</p>
  <h4>Poin bahasan</h4><p>Makna fisis evaluasi tepat di saat <em>horizon exit</em> $k = aH$; mengapa ekspresi $\mathcal{P}_\mathcal{R}$ dalam parameter potensial adalah $V/(24\pi^2 M_\text{Pl}^4 \epsilon_V)$; verifikasi konsistensi dimensi (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{P}_\mathcal{R}(k) = \frac{k^3}{2\pi^2}|\mathcal{R}_k|^2 = \left.\frac{H^2}{8\pi^2 M_\text{Pl}^2 \epsilon_H}\right|_{k=aH} \approx \left.\frac{V}{24\pi^2 M_\text{Pl}^4 \epsilon_V}\right|_{k=aH}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari $\mathcal{P}_\mathcal{R} = (H/\dot{\phi})^2 \mathcal{P}_{\delta\phi}$. 2) Substitusi $\mathcal{P}_{\delta\phi} = H^2/(4\pi^2)$ dan $\dot{\phi}^2 = 2 M_\text{Pl}^2 H^2 \epsilon_H$. 3) Sederhanakan menjadi $\frac{H^2}{8\pi^2 M_\text{Pl}^2 \epsilon_H}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $H_*/M_\text{Pl} = 1{,}0\times 10^{-5}$ dan $\epsilon_H = 6{,}0\times 10^{-4}$, diperoleh $\mathcal{P}_\mathcal{R} = 10^{-10} / (8\pi^2 \times 6\times 10^{-4}) \approx 2{,}11\times 10^{-9}$. Latihan: Buktikan bahwa substitusi $H^2 = V/(3M_\text{Pl}^2)$ mengubah penyebut $8\pi^2 M_\text{Pl}^2 \epsilon_H$ menjadi $24\pi^2 M_\text{Pl}^4 \epsilon_V$ (dengan $\epsilon_H \approx \epsilon_V$). Jawaban: $\frac{V/(3M_\text{Pl}^2)}{8\pi^2 M_\text{Pl}^2 \epsilon_V} = \frac{V}{24\pi^2 M_\text{Pl}^4 \epsilon_V}$, terbukti.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada inflasi medan tunggal dengan kecepatan suara $c_s = 1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus kunci yang dipakai langsung untuk menghitung $n_s$ (Bab 9A), rasio $r$ (Bab 10C), dan normalisasi model (Bab 13).</p>
  </details>
  <details>
  <summary><h3>D. Kekekalan Perturbasi Adiabatik di Luar Horizon</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa kita dapat meneruskan prediksi inflasi melewati era <em>reheating</em> yang kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa untuk perturbasi adiabatik medan tunggal, $\dot{\mathcal{R}}_k \to 0$ pada batas $k \ll aH$, sehingga nilai saat keluar horizon tetap utuh hingga masuk kembali di era radiasi/materi.</p>
  <h4>Poin bahasan</h4><p>Keajaiban praktis inflasi medan tunggal: ketidaktahuan detail mikroskopis <em>reheating</em> tidak menghapus informasi amplitudo $\mathcal{P}_\mathcal{R}(k)$ (meskipun menggeser $N_*$); kapan kekekalan ini dilanggar (misalnya pada inflasi medan jamak atau <em>ultra-slow-roll</em>) (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan konservasi superhorizon: $\dot{\mathcal{R}}_k = \frac{H}{\rho+P}\delta P_\text{nad} - \frac{k^2}{a^2}(\dots)$; untuk adiabatik murni $\delta P_\text{nad} = 0$, maka $\mathcal{R}_k = \text{konstan}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil limit $k/(aH) \to 0$ pada persamaan diferensial mode $\mathcal{R}_k'' + 2(z'/z)\mathcal{R}_k' + k^2\mathcal{R}_k = 0$. 2) Integralkan sekali: $\mathcal{R}_k' = C/z^2$. 3) Karena $z \propto a$ membesar eksponensial, suku $C/z^2$ cepat lenyap sehingga $\mathcal{R}_k \to \text{konstan}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $\delta P_\text{nad} = 0$ dan mode sudah berada di $k/(aH) = 10^{-3}$, suku gradien $(k/aH)^2$ tertekan hingga $10^{-6}$. Latihan: Pada inflasi medan tunggal standar, apakah proses peluruhan partikel <em>reheating</em> mengubah nilai $\mathcal{R}_k$ untuk skala CMB ($k \sim 0{,}05\text{ Mpc}^{-1}$)? Jawaban: Tidak selama tidak ada medan entropi tambahan dan mode masih jauh di luar horizon ($k \ll aH$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk mode adiabatik medan tunggal; pelanggaran oleh perturbasi entropi dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan utama mengapa syarat awal inflasi dapat langsung dihubungkan ke CMB di Buku 35.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Awal Perturbasi Kelengkungan dengan Anisotropi Suhu CMB (Efek Sachs–Wolfe)</h3></summary>
  <p><strong>Catatan:</strong> Menutup jembatan konseptual dari $\mathcal{R}$ menuju fluktuasi suhu $\Delta T/T \sim 10^{-5}$ pada skala sudut besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan taksiran Sachs–Wolfe $\Delta T/T \approx -\frac{1}{5}\mathcal{R}$ pada skala superhorizon saat rekombinasi untuk memverifikasi kecocokan orde magnitudo dengan data satelit.</p>
  <h4>Poin bahasan</h4><p>Mengapa buku teks membedakan antara amplitudo $\mathcal{R} \sim 4{,}6\times 10^{-5}$ dan anisotropi suhu skala besar $\Delta T/T \sim 10^{-5}$; peran potensi gravitasi Newtonian $\Phi = \frac{3}{5}\mathcal{R}$ pada era materi (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Era materi: $\Phi = \frac{3}{5}\mathcal{R}$; efek Sachs–Wolfe: $\frac{\Delta T}{T} \approx -\frac{1}{3}\Phi = -\frac{1}{5}\mathcal{R}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari nilai $\mathcal{R}_\text{rms} = \sqrt{A_s} \approx 4{,}58\times 10^{-5}$. 2) Hitung potensi gravitasi $\Phi = \frac{3}{5}\mathcal{R}_\text{rms}$. 3) Evaluasi $\Delta T/T = -\frac{1}{5}\mathcal{R}_\text{rms}$ sebagai orde magnitudo dataran Sachs–Wolfe.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\mathcal{R}_\text{rms} = 4{,}58\times 10^{-5}$, diperoleh $|\Delta T/T|_\text{SW} \approx 9{,}2\times 10^{-6} \approx 10^{-5}$ (setara $\Delta T \approx 25\,\mu\text{K}$ terhadap $T_0 = 2{,}725\text{ K}$). Latihan: Jika suatu model menghasilkan $A_s = 1{,}0\times 10^{-8}$, berapa taksiran $|\Delta T/T|_\text{SW}$ dan $\Delta T$ dalam $\mu\text{K}$? Jawaban: $\mathcal{R}_\text{rms} = 10^{-4}$, $|\Delta T/T|_\text{SW} = 2\times 10^{-5}$, dan $\Delta T \approx 54{,}5\,\mu\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengambil batas Sachs–Wolfe murni sebagai verifikasi orde; osilasi akustik, peredaman Silk, dan ISW menjadi wilayah penuh Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengarah ke karakteristik kemiringan spektrum ($n_s$) pada Bab 9.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Indeks Spektral Skalar n_s, Running α_s, dan Skala Pivot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah bagaimana ketergantungan ringan laju ekspansi $H$ dan parameter $\epsilon$ terhadap waktu selama inflasi menggeser spektrum primordial sedikit ke arah 'merah' ($n_s \lt  1$), sebuah prediksi khas inflasi kuasi-de Sitter yang telah terkonfirmasi kuat oleh Planck.</p>
  <details>
  <summary><h3>A. Definisi dan Penurunan n_s = 1 - 6ε_V + 2η_V</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus standar indeks spektral skalar dari ketergantungan skala <em>horizon exit</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung turunan logaritmik $n_s - 1 \equiv \frac{d\ln \mathcal{P}_\mathcal{R}}{d\ln k}$ baik dalam parameter Hubble maupun parameter potensial <em>slow-roll</em>.</p>
  <h4>Poin bahasan</h4><p>Makna fisis $n_s = 1$ (spektrum Harrison–Zel'dovich invarian skala), $n_s \lt  1$ (<em>red-tilted</em>, daya lebih besar di skala besar/kecil $k$), dan $n_s \gt  1$ (<em>blue-tilted</em>); signifikansi $\gt 8\sigma$ bahwa alam semesta kita <em>red-tilted</em> (Akrami et al. 2020; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_s - 1 = \frac{d\ln \mathcal{P}_\mathcal{R}}{d\ln k} \approx -2\epsilon_H - \epsilon_2 \approx -6\epsilon_V + 2\eta_V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil logaritma dari $\mathcal{P}_\mathcal{R} = H^2/(8\pi^2 M_\text{Pl}^2 \epsilon_H)$. 2) Gunakan $d\ln k = d\ln(aH) \approx H\,dt(1 - \epsilon_H) \approx H\,dt$. 3) Evaluasi $2\dot{H}/H^2 - \dot{\epsilon}_H/(H\epsilon_H) = -2\epsilon_H - \epsilon_2$, lalu substitusi $\epsilon_2 \approx 4\epsilon_V - 2\eta_V$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model Starobinsky pada $N_* = 55$, $\eta_V \approx -1/N_* \approx -0{,}0182$ dan $\epsilon_V \approx 3/(4N_*^2) \approx 2{,}48\times 10^{-4}$, menghasilkan $n_s \approx 1 - 6(0{,}000248) + 2(-0{,}0182) \approx 0{,}9621$ (sangat dekat dengan nilai Planck $0{,}9649 \pm 0{,}0042$). Latihan: Hitung $n_s$ untuk model potensial monomial $V \propto \phi^p$ sebagai fungsi $p$ dan $N_*$ (gunakan $\epsilon_V \approx p/(4N_*)$, $\eta_V \approx (p-1)/(2N_*)$). Jawaban: $n_s - 1 = -6\frac{p}{4N_*} + 2\frac{p-1}{2N_*} = -\frac{p+2}{2N_*}$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde pertama <em>slow-roll</em> untuk medan tunggal kanonik; koreksi orde kedua tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat seleksi model utama pada grafik $(n_s, r)$ di Bab 13 dan Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi Skala Pivot k_* dan Pengaruhnya pada Pengukuran A_s</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemilihan $k_* = 0{,}05\text{ Mpc}^{-1}$ (Planck) vs $k_* = 0{,}002\text{ Mpc}^{-1}$ (WMAP/referensi $r$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konversi nilai $A_s$ dan $n_s$ ketika skala pivot digeser, sehingga tidak terjadi kekeliruan saat membandingkan literatur lama dan baru.</p>
  <h4>Poin bahasan</h4><p>Mengapa pemilihan skala pivot mendekorrelasi ketidakpastian antara $A_s$ dan $n_s$; perbedaan konvensi $r_{0{,}05}$ vs $r_{0{,}002}$ ketika ada kemiringan tensor $n_t$ (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_s(k_2) = A_s(k_1)\left(\frac{k_2}{k_1}\right)^{n_s - 1}$ (dengan $\alpha_s = 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis spektrum daya yang sama pada dua pivot $k_1$ dan $k_2$. 2) Evaluasi rasio $(k_2/k_1)^{n_s-1}$. 3) Gunakan contoh numerik Planck $k_1 = 0{,}05\text{ Mpc}^{-1}$ ke $k_2 = 0{,}002\text{ Mpc}^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $n_s = 0{,}965$ dan $A_s(0{,}05) = 2{,}10\times 10^{-9}$, menggeser pivot ke $0{,}002\text{ Mpc}^{-1}$ ($k_2/k_1 = 0{,}04$) menghasilkan $A_s(0{,}002) = 2{,}10\times 10^{-9} \times (0{,}04)^{-0{,}035} \approx 2{,}35\times 10^{-9}$. Latihan: Jika $k_2 = 0{,}5\text{ Mpc}^{-1}$ dan $n_s = 0{,}965$, berapa nilai $A_s(0{,}5)$? Jawaban: $2{,}10\times 10^{-9} \times (10)^{-0{,}035} \approx 1{,}94\times 10^{-9}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau translasi skala pivot untuk <em>power-law</em> murni; <em>running</em> dibahas di Bab 9C.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca membandingkan batas $r_{0{,}05}$ BK18 (Bab 17B) dengan batas Planck sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Running Indeks Spektral α_s dan Batas Observasi</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkungan spektrum $\ln\mathcal{P}_\mathcal{R}$ terhadap $\ln k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ekspansi Taylor orde kedua $\ln\mathcal{P}_\mathcal{R}(k)$ dan membandingkan prediksi <em>slow-roll</em> standar $|\alpha_s| \sim 10^{-3}$ terhadap sensitivitas observasi.</p>
  <h4>Poin bahasan</h4><p>Signifikansi apabila kelak terdeteksi $|\alpha_s| \gtrsim 0{,}01$ (mengindikasikan pelanggaran <em>slow-roll</em> sederhana atau struktur potensial kaya); status Planck 2018 yang konsisten dengan $\alpha_s = 0$ (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{P}_\mathcal{R}(k) = A_s\left(\frac{k}{k_*}\right)^{n_s - 1 + \frac{1}{2}\alpha_s \ln(k/k_*)}$; $\alpha_s = \left.\frac{dn_s}{d\ln k}\right|_{k_*}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil logaritma natural dari bentuk parametrisasi di atas. 2) Turunkan dua kali terhadap $\ln k$ pada $k = k_*$ untuk memverifikasi faktor $1/2$. 3) Bandingkan suku $\frac{1}{2}\alpha_s[\ln(k/k_*)]^2$ terhadap $(n_s - 1)\ln(k/k_*)$ pada rentang observasi CMB ($|\ln(k/k_*)| \lesssim 4$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\alpha_s = -5\times 10^{-4}$ dan $k/k_* = e^4 \approx 54{,}6$, maka pergeseran indeks efektif hanyalah $\Delta n_s = \alpha_s \ln(k/k_*) = -0{,}002$. Latihan: Untuk $\alpha_s = -0{,}005$, pada nilai $\ln(k/k_*)$ berapakah pergeseran indeks $\Delta n_s = \alpha_s\ln(k/k_*)$ mencapai $-0{,}02$? Jawaban: $-0{,}02 / (-0{,}005) = 4$ (yakni $k/k_* = e^4 \approx 54{,}6$).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada <em>running</em> orde pertama $\alpha_s$; tidak membahas <em>running of the running</em> $\beta_s$ secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan parameter $\xi_V^2$ dari Bab 5D dan diuji oleh data Planck di Bab 17A.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Praktis n_s ≈ 1 - 2/N_* pada Kelas Model Atraktor</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap keteraturan universal prediksi $n_s$ bagi banyak model inflasi modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa model Starobinsky, Higgs, dan $\alpha$-attractor T/E semuanya berkumpul di sekitar $n_s \approx 1 - 2/N_* \approx 0{,}960\text{–}0{,}967$ untuk $N_* = 50\text{–}60$.</p>
  <h4>Poin bahasan</h4><p>Peran titik tarik kosmologis (<em>cosmological attractors</em>); mengapa ketidakpastian utama prediksi $n_s$ model-model ini justru berasal dari ketidakpastian $N_*$ (durasi <em>reheating</em>), bukan dari detail potensial (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_s \approx 1 - \frac{2}{N_*}$; rentang standar $N_* \in [50, 60]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi $1 - 2/N_*$ pada $N_* = 50, 55, 60$. 2) Bandingkan terhadap selang $1\sigma$ Planck 2018 ($0{,}9649 \pm 0{,}0042$). 3) Amati sensitivitas $\Delta n_s / \Delta N_* = +2/N_*^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $N_* = 50$, $n_s = 1 - 2/50 = 0{,}9600$; pada $N_* = 60$, $n_s = 1 - 2/60 = 0{,}9667$. Keduanya berada dalam rentang $1{,}2\sigma$ nilai pusat Planck. Latihan: Berapa perubahan $\Delta n_s$ apabila durasi <em>reheating</em> menggeser $N_*$ sebesar $+5$ dari $N_* = 55$? Jawaban: $(1 - 2/60) - (1 - 2/55) = 0{,}9667 - 0{,}9636 = +0{,}0030$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kelas atraktor plateau dengan $\epsilon_V \ll |\eta_V|$; model <em>hilltop</em> tertentu bisa memiliki koefisien berbeda.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis komparatif Starobinsky, Higgs, dan $\alpha$-attractor pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa Prediksi n_s < 1 Tidak Cukup Membuktikan Inflasi Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menjaga objektivitas ilmiah dengan memeriksa degenerasi prediksi spektral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa spektrum <em>red-tilted</em> saja juga dapat ditiru oleh beberapa model non-inflasi sehingga pengamatan tambahan ($r$, $f_\text{NL}$, isokurvatur) diperlukan.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara uji perlu (konsistensi $n_s$) dan uji pembeda (deteksi $r$, relasi konsistensi $r = -8n_t$, non-Gaussianitas lokal); sikap ilmiah terhadap falsifiabilitas (Khoury et al. 2001; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan observabel pembeda: $(n_s, \alpha_s, r, n_t, f_\text{NL}^\text{loc}, \beta_\text{iso})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan setiap observabel ke fitur fisisnya (misalnya $r$ mengukur skala energi $H_*$, $n_t \lt  0$ menguji relasi konsistensi inflasi). 2) Identifikasi parameter mana yang mampu membedakan inflasi dari ekpirotik (misalnya $n_t \gt  0$ pada ekpirotik). 3) Rumuskan skenario falsifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran $n_s = 0{,}965$ konsisten dengan inflasi Starobinsky sekaligus model ekpirotik dua-medan tertentu, tetapi hanya inflasi <em>large-field</em> yang menghasilkan gelombang gravitasi skala besar hampir invarian skala ($n_t \approx -r/8$). Latihan: Jika kelak terukur $r = 0{,}02$ dengan $n_t = +0{,}5$ (sangat <em>blue</em>), apakah inflasi <em>slow-roll</em> tunggal standar lulus uji? Jawaban: Tidak, karena <em>slow-roll</em> tunggal menuntut $n_t = -r/8 = -0{,}0025 \lt  0$.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan epistemologis singkat; perbandingan model alternatif mendalam diberikan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Membuka kebutuhan vital akan gelombang gravitasi primordial ($r, n_t$) pada Bab 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Gelombang Gravitasi Primordial dan Rasio Tensor-ke-Skalar r</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prediksi paling khas dari paradigma inflasi: pembangkitan gelombang gravitasi primordial dari fluktuasi vakum ruang-waktu sendiri, cara mendefinisikan rasio tensor-ke-skalar $r$, serta sidik jarinya pada polarisasi mode-B CMB.</p>
  <details>
  <summary><h3>A. Perturbasi Tensor Metrik dan Dua Polarisasi (+ dan ×)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan komponen tensor bebas-divergensi dan tanpa-jejak $h_{ij}$ pada metrik FLRW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa tiap polarisasi gelombang gravitasi ($h_+, h_\times$) memenuhi persamaan gerak identik dengan medan skalar tak bermassa dalam ruang de Sitter.</p>
  <h4>Poin bahasan</h4><p>Sifat <em>transverse-traceless</em> ($\partial_i h_{ij} = 0$, $h_{ii} = 0$); mengapa gelombang gravitasi hanya sensitif pada laju ekspansi $H_*$ dan tidak bergantung langsung pada $\epsilon_H$ maupun bentuk detail potensial (Baumann 2009; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>$ds^2 = a^2(\tau)[-d\tau^2 + (\delta_{ij} + h_{ij})dx^i dx^j]$; persamaan mode $h_k'' + 2\frac{a'}{a}h_k' + k^2 h_k = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dekomposisikan $h_{ij}$ menjadi dua basis polarisasi ortogonal $\lambda = +, \times$. 2) Normalisasi kanonik $v_k^\lambda = \frac{a M_\text{Pl}}{2} h_k^\lambda$. 3) Terapkan solusi de Sitter dari Bab 7D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena setiap polarisasi ekuivalen dengan $\delta\phi$ yang diskalakan oleh $2/M_\text{Pl}$, amplitudo kuadrat tiap polarisasi adalah $\frac{4}{M_\text{Pl}^2}\left(\frac{H}{2\pi}\right)^2 = \frac{H^2}{\pi^2 M_\text{Pl}^2}$. Latihan: Dengan menjumlahkan kedua polarisasi ($+$ dan $\times$), berapa rumus spektrum daya tensor total $\mathcal{P}_t(k)$? Jawaban: $2 \times \frac{H^2}{\pi^2 M_\text{Pl}^2} = \frac{2H^2}{\pi^2 M_\text{Pl}^2}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sumber gelombang gravitasi sekunder dari perturbasi skalar maupun transisi fase pasca-inflasi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung hasil medan uji de Sitter di Bab 7D untuk menghasilkan $\mathcal{P}_t(k)$ di Bab 10B.</p>
  </details>
  <details>
  <summary><h3>B. Spektrum Daya Tensor 𝒫_t(k) dan Indeks Spektral Tensor n_t</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $\mathcal{P}_t(k) = 2H^2/(\pi^2 M_\text{Pl}^2)$ dan kemiringan merah kecil $n_t = -2\epsilon_H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks spektral tensor $n_t \equiv d\ln\mathcal{P}_t/d\ln k$ dan menunjukkan mengapa <em>slow-roll</em> tunggal selalu memprediksi $n_t \lt  0$.</p>
  <h4>Poin bahasan</h4><p>Sifat universal bahwa $H$ harus menurun selama inflasi ($\dot{H} \lt  0$) memaksa spektrum tensor sedikit <em>red-tilted</em>; nilai tipikal $|n_t| \sim 10^{-3}$ yang sangat sulit diukur langsung oleh CMB saat ini (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathcal{P}_t(k) = \left.\frac{2H^2}{\pi^2 M_\text{Pl}^2}\right|_{k=aH}$; $n_t = \frac{d\ln \mathcal{P}_t}{d\ln k} = -2\epsilon_H \approx -2\epsilon_V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil logaritma dari $\mathcal{P}_t(k) \propto H^2$. 2) Gunakan $d\ln k \approx H\,dt$. 3) Dapatkan $n_t = 2\dot{H}/H^2 = -2\epsilon_H \lt  0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $\epsilon_H = 0{,}002$, maka $n_t = -0{,}004$, sehingga perubahan daya tensor per dekade bilangan gelombang sangat kecil ($10^{-0{,}004} \approx 0{,}991$). Latihan: Jika sebuah model <em>large-field</em> memiliki $\epsilon_H = 0{,}008$, berapa nilai prediksi $n_t$ dan $r$? Jawaban: $n_t = -2(0{,}008) = -0{,}016$ dan $r = 16\epsilon_H = 0{,}128$ (yang telah tersingkir BK18).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada gravitasi Einstein–Hilbert standar dengan kecepatan gelombang gravitasi $c_t = c$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan definisi rasio $r$ pada Bab 10C dan relasi konsistensi pada Bab 11B.</p>
  </details>
  <details>
  <summary><h3>C. Rasio Tensor-ke-Skalar r = 16ε_V dalam Slow-Roll Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan spektrum tensor dan skalar menjadi satu parameter utama $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $r \equiv \mathcal{P}_t(k_*)/\mathcal{P}_\mathcal{R}(k_*) = 16\epsilon_H \approx 16\epsilon_V$ pada skala pivot observasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa faktor angka $16$ muncul secara eksak dari rasio $(2/\pi^2) / (1/(8\pi^2))$; hubungan langsung $r$ dengan kecuraman potensial $(V'/V)^2$ (Baumann 2009; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>$r \equiv \frac{\mathcal{P}_t(k_*)}{\mathcal{P}_\mathcal{R}(k_*)} = 16\epsilon_H \approx 16\epsilon_V = 8 M_\text{Pl}^2\left(\frac{V'}{V}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagi $\mathcal{P}_t = 2H^2/(\pi^2 M_\text{Pl}^2)$ dengan $\mathcal{P}_\mathcal{R} = H^2/(8\pi^2 M_\text{Pl}^2 \epsilon_H)$. 2) Faktor $H^2/(\pi^2 M_\text{Pl}^2)$ saling menghilangkan. 3) Sederhanakan $2 / (1/8) = 16$ sehingga $r = 16\epsilon_H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batas atas BICEP/Keck BK18 $r_{0{,}05} \lt  0{,}036$ ($95\%$ CL) langsung menerjemahkan batas atas $\epsilon_V \lt  0{,}036/16 = 0{,}00225$. Latihan: Jika model Starobinsky memiliki $\epsilon_V = 3/(4N_*^2)$, hitung prediksi $r$ untuk $N_* = 55$. Jawaban: $r = 16 \times 3/(4 \times 55^2) = 12/3025 \approx 0{,}00397$ ($\approx 4\times 10^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada inflasi <em>slow-roll</em> tunggal kanonik; pada model dengan $c_s \lt  1$, rumusnya berubah menjadi $r = 16\epsilon_H c_s$.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter koordinat sumbu vertikal pada bidang $(n_s, r)$ di Bab 13 dan Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Sidik Jari Polarisasi Mode-B CMB dan Tantangan Foreground</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan secara ringkas mengapa pengamatan $r$ berfokus pada mode-B CMB dibandingkan suhu $TT$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan polarisasi mode-E (dihasilkan perturbasi skalar maupun tensor) dari mode-B primordial (pada orde linear hanya dihasilkan oleh gelombang gravitasi tensor).</p>
  <h4>Poin bahasan</h4><p>Puncak rekombinasi ($\ell \sim 80$) dan puncak reionisasi ($\ell \sim 5\text{–}10$) pada spektrum mode-B; dua penghalang eksperimental utama: emisi debu galaksi terpolarisasi (contoh kasus BICEP2 2014) dan pelensaan gravitasi (<em>lensing B-modes</em>) (Ade et al. 2021; Allys et al. 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum sudut $C_\ell^{BB} = C_\ell^{BB,\text{prim}}(r) + C_\ell^{BB,\text{lensing}} + C_\ell^{BB,\text{fg}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pisahkan sinyal debu galaksi menggunakan pengamatan multi-frekuensi (misalnya $95, 150, 220, 353\text{ GHz}$). 2) Terapkan prosedur <em>delensing</em> untuk menekan komponen $C_\ell^{BB,\text{lensing}}$. 3) Ekstraksi likelihood parameter $r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\ell \sim 80$, amplitudo RMS lensing B-mode setara dengan sinyal primordial dari $r \approx 0{,}05\text{–}0{,}06$; oleh karena itu, mencapai batas $\sigma(r) \sim 10^{-3}$ menuntut <em>delensing</em> dan pemisahan debu tingkat tinggi. Latihan: Jika suatu eksperimen memiliki galat total $\sigma(r) = 0{,}001$ untuk model $r = 0$, berapa kira-kira batas atas $95\%$ CL ($\approx 2\sigma$) satu sisi? Jawaban: $r \lt  0{,}002$ ($95\%$ CL).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau prinsip fisis deteksi $r$; rekayasa detektor bolometer dan analisis peta CMB penuh dibahas di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan status BK18 (Bab 17B) serta desain misi LiteBIRD dan CMB-S4 (Bab 18D).</p>
  </details>
  <details>
  <summary><h3>E. Densitas Energi Latar Gelombang Gravitasi Primordial Ω_GW(f)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung apakah sinyal inflasi dapat dideteksi langsung oleh interferometer ruang angkasa seperti LISA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan $\mathcal{P}_t(k)$ menjadi spektrum densitas energi $\Omega_\text{GW}(f)$ hari ini pada rentang frekuensi $10^{-18}\text{ Hz}$ (CMB) hingga $10^{-3}\text{ Hz}$ (LISA) dan $10^2\text{ Hz}$ (LIGO).</p>
  <h4>Poin bahasan</h4><p>Mengapa untuk inflasi <em>slow-roll</em> standar ($r \lt  0{,}036$, $n_t \le 0$), sinyal di pita LISA dan LIGO terlalu lemah ($\Omega_\text{GW} h^2 \lesssim 10^{-16}$) sehingga CMB mode-B tetap menjadi ujung tombak terbaik (Baumann 2009; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Perkiraan era radiasi: $\Omega_\text{GW}(f) h^2 \approx 10^{-15} \left(\frac{r}{0{,}1}\right) \left(\frac{f}{f_*}\right)^{n_t}$ (pada frekuensi $f \gg f_\text{eq} \sim 10^{-16}\text{ Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan batas $r = 0{,}036$ dan $n_t = -r/8 = -0{,}0045$. 2) Hitung $(f/f_*)^{n_t}$ untuk $f = 10^{-3}\text{ Hz}$ dan $f_* = 10^{-17}\text{ Hz}$. 3) Bandingkan terhadap sensitivitas puncak LISA ($\sim 10^{-12}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $r = 0{,}036$ dan $n_t = -0{,}0045$, pada $f = 10^{-3}\text{ Hz}$ ($f/f_* = 10^{14}$), faktor $(10^{14})^{-0{,}0045} \approx 0{,}86$, sehingga $\Omega_\text{GW} h^2 \approx 3{,}1\times 10^{-16}$, sekitar tiga hingga empat orde di bawah sensitivitas LISA. Latihan: Berapa batas atas $\Omega_\text{GW} h^2$ dataran datar apabila kelak $r = 0{,}003$ (abaikan $n_t$)? Jawaban: $10^{-15} \times (0{,}003/0{,}1) = 3{,}0\times 10^{-17}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan skenario <em>blue-tilted</em> eksotis atau sumber sekunder pasca-inflasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengarah pada konsekuensi teoretis batas Lyth di Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Batas Lyth, Relasi Konsistensi, dan Klasifikasi Model Large- vs Small-Field</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan nilai teramati rasio tensor-ke-skalar $r$ dengan jarak tempuh medan inflaton $\Delta\phi$ dalam ruang medan (batas Lyth), membedakan kelas model <em>large-field</em> dari <em>small-field</em>, serta merumuskan relasi konsistensi inflasi <em>slow-roll</em> tunggal.</p>
  <details>
  <summary><h3>A. Penurunan Batas Lyth Δφ / M_Pl ≥ √(r/8) ΔN</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio tensor $r$ langsung dengan pergeseran medan $\Delta\phi$ selama inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan definisi <em>e-fold</em> $dN = |d\phi|/(M_\text{Pl}\sqrt{2\epsilon_V})$ dan $r = 16\epsilon_V$ untuk menurunkan batas Lyth.</p>
  <h4>Poin bahasan</h4><p>Mengapa deteksi $r \gtrsim 0{,}01$ menuntut pergeseran medan super-Planckian ($\Delta\phi \gtrsim M_\text{Pl}$), dengan konsekuensi besar terhadap kepekaan operator gravitasi kuantum dan teori dawai (Lyth 1997; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta\phi}{M_\text{Pl}} = \int_{N_\text{end}}^{N_*} \sqrt{\frac{r(N)}{8}}\,dN$; batas bawah kira-kira $\frac{\Delta\phi}{M_\text{Pl}} \gtrsim \mathcal{O}(1)\times\left(\frac{r_*}{0{,}01}\right)^{1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi $\epsilon_V = r/16$ ke $dN = |d\phi|/(M_\text{Pl}\sqrt{2\epsilon_V})$. 2) Dapatkan $|d\phi|/M_\text{Pl} = \sqrt{r/8}\,dN$. 3) Integralkan sepanjang $\Delta N_\text{CMB} \approx 4$ (skala yang terlihat di CMB) atau $\Delta N_\text{tot} \approx 50\text{–}60$ (dengan asumsi $r$ monotonik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk rentang CMB $\Delta N \approx 4$ dan $r_* = 0{,}01$, pergeseran medan minimum adalah $\Delta\phi/M_\text{Pl} \approx 4\sqrt{0{,}01/8} \approx 0{,}14$; bila diintegralkan sepanjang $N \approx 50$ dengan $r$ konstan/meningkat, $\Delta\phi \gtrsim 50\sqrt{0{,}01/8} \approx 1{,}77\,M_\text{Pl}$ (super-Planckian). Latihan: Hitung batas Lyth sepanjang $\Delta N = 5$ untuk $r = 0{,}036$. Jawaban: $5\sqrt{0{,}036/8} = 5\sqrt{0{,}0045} \approx 0{,}335\,M_\text{Pl}$ (sedangkan bila sepanjang $N = 50$ konstan menghasilkan $\sim 3{,}35\,M_\text{Pl}$).</p>
  <h4>Batas Cakupan</h4><p>Batas Lyth mengasumsikan <em>slow-roll</em> tunggal kanonik dan variasi $r(N)$ monotonik; pengecualian kurva tajam hanya disinggung singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi klasifikasi teoretis utama bagi model <em>large-field</em> vs <em>small-field</em> pada Bab 11C dan Bab 13.</p>
  </details>
  <details>
  <summary><h3>B. Relasi Konsistensi Inflasi Slow-Roll Tunggal: r = -8 n_t</h3></summary>
  <p><strong>Catatan:</strong> Menguji kesatuan asal usul perturbasi skalar dan tensor dari satu derajat kebebasan inflaton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan $r = 16\epsilon_H$ (Bab 10C) dan $n_t = -2\epsilon_H$ (Bab 10B) untuk memperoleh relasi bebas-potensial $r = -8 n_t$.</p>
  <h4>Poin bahasan</h4><p>Mengapa relasi $r = -8 n_t$ menjadi 'uji sidik jari' paling tajam bagi inflasi <em>slow-roll</em> tunggal kanonik karena berlaku tanpa mempedulikan bentuk $V(\phi)$; kondisi pelanggaran ($c_s \lt  1$, medan jamak, atau sumber tensor non-vakum) (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi konsistensi: $r = -8 n_t$; untuk kecepatan suara umum: $r = -8 c_s n_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nyatakan $\epsilon_H = -n_t/2$ dari Bab 10B. 2) Substitusi ke $r = 16\epsilon_H$ dari Bab 10C. 3) Dapatkan $r = -8 n_t$ (atau $n_t = -r/8$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika eksperimen masa depan menemukan $r = 0{,}004$, relasi konsistensi memprediksi $n_t = -0{,}004/8 = -0{,}0005$. Latihan: Jika sebuah pengamatan kelak mengonfirmasi $r = 0{,}016$ dan $n_t = -0{,}008$, berapa nilai kecepatan suara efektif $c_s$ yang tersirat dari relasi $r = -8 c_s n_t$? Jawaban: $c_s = 0{,}016 / (8 \times 0{,}008) = 0{,}25$ (menandakan model non-kanonik).</p>
  <h4>Batas Cakupan</h4><p>Pengujian empiris langsung $n_t$ pada $r \ll 0{,}01$ sangat sulit secara observasional karena <em>cosmic variance</em> dan <em>foreground</em>.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke batas multi-medan ($r \le -8 n_t$) pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Model Large-Field, Small-Field, dan Hybrid</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan lanskap model inflasi berdasarkan pergeseran medan $\Delta\phi$ terhadap $M_\text{Pl}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan geometri potensial ($V'' \gt  0$ cembung vs $V'' \lt  0$ cekung) serta tanda relatif $\epsilon_V$ dan $\eta_V$ bagi ketiga kelas besar model inflasi.</p>
  <h4>Poin bahasan</h4><p>Mengapa kurva pemisah <em>convex</em> vs <em>concave</em> pada bidang $(n_s, r)$ Planck ditentukan oleh garis $V(\phi) \propto \phi$ ($r = \frac{8}{3}(1 - n_s)$); pergeseran preferensi data menuju model <em>concave</em> ($V'' \lt  0$) (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria geometri: <em>large-field</em> ($\Delta\phi \gtrsim M_\text{Pl}$, biasanya $r \gtrsim 10^{-3}$); <em>small-field</em> ($\Delta\phi \ll M_\text{Pl}$, $r \ll 10^{-3}$, $\eta_V \lt  0$); <em>hybrid</em> (dua medan, $\eta_V \gt  0$, dapat menghasilkan $n_s \gt  1$ bila tak dimodifikasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan hubungan $n_s - 1 = -6\epsilon_V + 2\eta_V$ dan $r = 16\epsilon_V$. 2) Evaluasi batas cekung/cembung $\eta_V = 0 \Rightarrow r = \frac{8}{3}(1 - n_s)$. 3) Bandingkan posisi model di atas ($\eta_V \gt  0$, cembung) vs di bawah ($\eta_V \lt  0$, cekung) garis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $n_s = 0{,}965$ ($1 - n_s = 0{,}035$), garis pemisah $\eta_V = 0$ berada pada $r = \frac{8}{3}(0{,}035) \approx 0{,}0933$. Karena batas BK18 adalah $r \lt  0{,}036$, seluruh wilayah yang masih diizinkan data pada $n_s = 0{,}965$ kini berada di area potensial cekung ($\eta_V \lt  0$). Latihan: Pada $n_s = 0{,}960$, berapa nilai $r$ pada garis pemisah cembung/cekung ($\eta_V = 0$)? Jawaban: $\frac{8}{3}(0{,}040) \approx 0{,}107$.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi geometris makro; studi kasus model spesifik dibahas detail di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca membaca plot $(n_s, r)$ Planck 2018 / BK18 pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>D. Masalah Sensitivitas UV dan Simetri Geser (Shift Symmetry)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tantangan membangun model <em>large-field</em> yang konsisten dalam fisika energi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa deret tak hingga operator $(\phi/M_\text{Pl})^n$ harus terkendali ketika $\Delta\phi \gt  M_\text{Pl}$ kecuali dilindungi oleh simetri.</p>
  <h4>Poin bahasan</h4><p>Peran <em>shift symmetry</em> kontinu/diskret (seperti pada <em>natural inflation</em> dan <em>axion monodromy</em>) serta dataran datar eksponensial pada <em>attractor</em>; mengapa batas atas $r$ mempersempit ruang model UV (Lyth 1997; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi EFT: $V(\phi) = V_0(\phi) + \sum_{n=5}^\infty c_n \frac{\phi^n}{\Lambda^{n-4}}$ dengan cutoff $\Lambda \le M_\text{Pl}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan rasio suku orde tinggi $c_6 \phi^2/\Lambda^2$ terhadap suku utama saat $\phi \ll \Lambda$ vs $\phi \gt  \Lambda$. 2) Evaluasi mengapa kopling $c_n$ harus sangat kecil atau terkait melalui simetri agar bentuk potensial tetap datar selama 60 <em>e-fold</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\phi = 3 M_\text{Pl}$ dan $\Lambda = M_\text{Pl}$, maka setiap suku berorde lebih tinggi $(\phi/\Lambda)^2 = 9$ tumbuh membesar sehingga ekspansi deret EFT tidak konvergen tanpa simetri pelindung. Latihan: Jika suatu model <em>small-field</em> hanya memiliki $\phi = 0{,}1 M_\text{Pl}$ dengan $\Lambda = M_\text{Pl}$, berapa besar rasio suku $(\phi/\Lambda)^4$ terhadap $1$? Jawaban: $(0{,}1)^4 = 10^{-4}$ (tertekan kuat).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema <em>Swampland</em> maupun <em>Weak Gravity Conjecture</em> secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi masalah $\eta$ (Bab 6D) sebelum masuk ke <em>reheating</em> (Bab 12) dan model-model Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Diagnostik Bidang (n_s, r) sebagai Peta Teori</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hubungan $N_*$, $n_s$, $r$, dan $\Delta\phi$ dalam satu kerangka diagnostik terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur membaca posisi suatu model pada bidang $(n_s, r)$ untuk menentukan apakah model tersebut <em>large-field</em>, cekung/cembung, dan masih layak terhadap data.</p>
  <h4>Poin bahasan</h4><p>Cara kerja jalur lintasan $N_* \in [50, 60]$ pada plot resmi Planck 2018; alasan mengapa titik <em>sweet spot</em> saat ini berpusat di $n_s \approx 0{,}965$ dan $r \lesssim 0{,}01$ (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan koordinat parametrik $(n_s(N_*), r(N_*))$ dengan $N_* \in [50, 60]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\epsilon_V(N_*)$ dan $\eta_V(N_*)$ dari potensial $V(\phi)$. 2) Evaluasi $n_s = 1 - 6\epsilon_V + 2\eta_V$ dan $r = 16\epsilon_V$. 3) Bandingkan dengan kontur $68\%$ dan $95\%$ CL Planck+BK18.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model Starobinsky memetakan segmen dari $(0{,}960, 0{,}0048)$ pada $N_* = 50$ hingga $(0{,}967, 0{,}0033)$ pada $N_* = 60$, tepat di pusat kontur $68\%$ CL Planck+BK18. Latihan: Untuk model potensial linear $V(\phi) \propto \phi$ ($p=1$), hitung $(n_s, r)$ pada $N_* = 55$ (gunakan $\epsilon_V = p/(4N_*)$, $\eta_V = (p-1)/(2N_*)$). Jawaban: $\epsilon_V = 1/220 \approx 0{,}00455$, $\eta_V = 0$, sehingga $n_s \approx 0{,}9727$ dan $r \approx 0{,}0727$ (tersingkir pada $\gt 95\%$ CL oleh BK18).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembacaan teoretis bidang $(n_s, r)$; detail statistik MCMC Planck+BK18 ada di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup blok prediksi linear inflasi dan membuka mekanisme transisi ke Big Bang Panas pada Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pemanasan Ulang (Reheating), Preheating, dan Jembatan ke Era Radiasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana alam semesta yang dingin dan kosong di akhir inflasi dipanaskan kembali menjadi plasma termal Big Bang Panas melalui peluruhan inflaton (<em>reheating</em> perturbatif) dan resonansi parametrik (<em>preheating</em>), sekaligus mengkuantifikasi dampaknya pada $N_*$.</p>
  <details>
  <summary><h3>A. Reheating Perturbatif dan Suhu Pemanasan Ulang T_reh</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perkiraan suhu termalisasi $T_\text{reh}$ dari laju peluruhan $\Gamma_\phi$ inflaton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa konversi efisien energi inflaton menjadi radiasi terjadi ketika laju ekspansi turun menyamai laju peluruhan ($H \approx \Gamma_\phi$).</p>
  <h4>Poin bahasan</h4><p>Syarat batas atas dan batas bawah $T_\text{reh}$: batas bawah wajib di atas BBN ($T_\text{reh} \gtrsim 4\text{ MeV}$), batas atas dibatasi oleh skala energi akhir inflasi dan masalah relik berat seperti gravitino ($T_\text{reh} \lesssim 10^9\text{ GeV}$ pada skenario SUSY tertentu) (Kofman, Linde & Starobinsky 1994; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Gamma_\phi \approx H(t_\text{reh}) = \sqrt{\frac{\pi^2 g_*}{90}}\frac{T_\text{reh}^2}{M_\text{Pl}}$; $T_\text{reh} \approx \left(\frac{90}{\pi^2 g_*}\right)^{1/4} \sqrt{\Gamma_\phi M_\text{Pl}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan densitas energi radiasi $\rho_r = \frac{\pi^2}{30} g_* T^4$. 2) Samakan $H^2 = \rho_r/(3M_\text{Pl}^2)$ dengan $\Gamma_\phi^2$. 3) Pecahkan $T_\text{reh}$ menggunakan $g_* \approx 106{,}75$ (Model Standar) dan $M_\text{Pl} = 2{,}435\times 10^{18}\text{ GeV}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $g_* = 106{,}75$, faktor $(90/(\pi^2 g_*))^{1/4} \approx 0{,}541$. Jika $\Gamma_\phi = 1\text{ GeV}$, maka $T_\text{reh} \approx 0{,}541\sqrt{2{,}435\times 10^{18}} \approx 8{,}44\times 10^8\text{ GeV}$. Latihan: Berapa laju peluruhan $\Gamma_\phi$ dalam GeV yang diperlukan untuk menghasilkan $T_\text{reh} = 10\text{ MeV} = 0{,}01\text{ GeV}$ (gunakan $g_* = 10{,}75$)? Jawaban: $(90/(\pi^2 \times 10{,}75))^{1/2} \approx 0{,}921$; $\Gamma_\phi \approx (0{,}01)^2 / (0{,}921 \times 2{,}435\times 10^{18}) \approx 4{,}46\times 10^{-23}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau <em>reheating</em> perturbatif dengan asumsi termalisasi instan saat $H = \Gamma_\phi$; efek koheren dibahas di Bab 12B.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat awal era radiasi sebelum nukleosintesis di Buku 37 dan menggeser nilai $N_*$ pada Bab 12D.</p>
  </details>
  <details>
  <summary><h3>B. Preheating dan Resonansi Parametrik Non-Perturbatif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan mekanisme produksi partikel eksplosif di awal fase osilasi inflaton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana osilasi koheren medan $\phi(t)$ memicu instabilitas resonansi parametrik (persamaan Mathieu) yang secara eksponensial memindahkan energi ke medan anak $\chi$.</p>
  <h4>Poin bahasan</h4><p>Mengapa pendekatan perturbatif tunggal gagal pada kopling sedang/kuat ($g \phi_0 \gg m$); pembedaan <em>narrow resonance</em> vs <em>broad resonance</em> dan tahapan fragmentasi medan sebelum termalisasi akhir (Kofman, Linde & Starobinsky 1994).</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi kuadratik $\frac{1}{2}g^2\phi^2\chi^2$; persamaan Mathieu $\chi_k'' + (A_k - 2q\cos 2z)\chi_k = 0$ dengan $q = \frac{g^2\Phi^2}{4m^2}$ dan $z = mt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusikan $\phi(t) = \Phi\cos(mt)$ ke persamaan gerak mode $\chi_k$ (abaikan ekspansi sementara). 2) Identifikasi parameter resonansi $q = g^2\Phi^2/(4m^2)$. 3) Rezim <em>broad resonance</em> ($q \gg 1$) menghasilkan pertumbuhan eksponensial jumlah partikel $n_k \propto e^{2\mu_k z}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika massa inflaton $m = 10^{13}\text{ GeV}$, amplitudo awal osilasi $\Phi = 0{,}1 M_\text{Pl} \approx 2{,}4\times 10^{17}\text{ GeV}$, dan kopling $g = 10^{-2}$, maka $q = (10^{-4} \times 5{,}76\times 10^{34}) / (4\times 10^{26}) = 1{,}44\times 10^4 \gg 1$, jauh di dalam rezim <em>broad resonance</em>. Latihan: Berapa nilai kopling $g$ agar $q = 1$ (ambang resonansi lebar) pada $m$ dan $\Phi$ yang sama? Jawaban: $g = 2m/\Phi = 2\times 10^{13}/(2{,}4\times 10^{17}) \approx 8{,}3\times 10^{-5}$.</p>
  <h4>Batas Cakupan</h4><p>Meninjau mekanisme dasar Mathieu; simulasi kisi non-linear 3D (<em>lattice simulations</em>) di luar cakupan pengantar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme perturbatif (12A) dan menjadi sumber potensial gelombang gravitasi frekuensi tinggi pasca-inflasi.</p>
  </details>
  <details>
  <summary><h3>C. Termalizasi dan Produksi Entropi Pasca-Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan dari distribusi partikel non-termal hasil <em>preheating</em> menuju keseimbangan Bose–Einstein/Fermi–Dirac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan peran hamburan elastis/inelastis serta pembentukan kembali suhu kosmik seragam $T_\text{reh}$ yang memicu produksi entropi sangat besar.</p>
  <h4>Poin bahasan</h4><p>Asal usul seluruh entropi teramati alam semesta ($S_0 \sim 10^{88} k_B$) dari peluruhan energi vakum inflaton; mengapa <em>reheating</em> bersifat ireversibel (Kofman, Linde & Starobinsky 1994; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Rapat entropi radiasi $s = \frac{2\pi^2}{45} g_{*s} T^3$; total entropi dalam volume Hubble saat ini $S_0 \sim 10^{88}$ (dalam satuan $k_B = 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan entropi mendekati nol dari vakum murni saat inflasi dengan $s(T_\text{reh})$. 2) Terapkan kekekalan entropi komoving $s a^3 = \text{konstan}$ pasca-<em>reheating</em> menuju $T_0 = 2{,}725\text{ K}$. 3) Verifikasi bahwa kondisi <em>thermal equilibrium</em> tercapai saat laju hamburan $\Gamma_\text{scat} \gt  H$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $T_0 = 2{,}725\text{ K}$, $g_{*s,0} \approx 3{,}91$, rapat entropi hari ini adalah $s_0 \approx 2{,}89\times 10^9\text{ m}^{-3}$ (satuan $k_B$). Latihan: Jika seluruh energi potensial inflasi ($V_\text{end}^{1/4} = 10^{15}\text{ GeV}$) berubah instan menjadi radiasi ($g_* = 106{,}75$), berapa suhu maksimum $T_\text{max}$ yang tercapai? Jawaban: $\rho = V_\text{end} = \frac{\pi^2}{30} g_* T^4 \Rightarrow T \approx (30/(106{,}75\pi^2))^{1/4} \times 10^{15}\text{ GeV} \approx 4{,}1\times 10^{14}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan Boltzmann penuh maupun mekanisme bariogenesis/leptogenesis (disinggung singkat di Bab 12E).</p>
  <h4>Keterkaitan</h4><p>Menyediakan basis termal bagi parameter $N_\text{reh}$ pada Bab 12D.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Durasi Reheating pada Ketidakpastian N_* dan Indeks n_s</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pergeseran $\Delta N_*$ akibat persamaan keadaan efektif $w_\text{reh} \neq 1/3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan koreksi $\Delta N_* = \frac{1 - 3w_\text{reh}}{12(1 + w_\text{reh})}\ln\left(\frac{\rho_\text{reh}}{\rho_\text{end}}\right)$ sehingga ketidakpastian <em>reheating</em> dapat dipetakan ke lebar pita prediksi $(n_s, r)$.</p>
  <h4>Poin bahasan</h4><p>Mengapa <em>reheating</em> panjang dengan $w_\text{reh} = 0$ (osilasi kuadratik) menurunkan $N_*$ (menggeser $n_s$ sedikit lebih kecil), sedangkan fase <em>kination</em> ($w_\text{reh} = 1$) justru menaikkan $N_*$; alasan mengapa plot Planck memakai rentang $N_* = 50\text{–}60$ (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$N_* \approx 61{,}4 - \ln\frac{k_*}{a_0 H_0} - \frac{1}{4}\ln\frac{\rho_\text{end}}{V_*} + \frac{1 - 3w_\text{reh}}{12(1 + w_\text{reh})}\ln\frac{\rho_\text{reh}}{\rho_\text{end}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil skenario <em>matter-like reheating</em> ($w_\text{reh} = 0$). 2) Evaluasi koefisien $\frac{1 - 0}{12(1 + 0)} = +\frac{1}{12}$. 3) Karena $\rho_\text{reh} \lt  \rho_\text{end}$, logaritmanya negatif sehingga $\Delta N_* \lt  0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $w_\text{reh} = 0$ dan suhu <em>reheating</em> $10^6$ kali lebih rendah dari akhir inflasi ($\rho_\text{reh}/\rho_\text{end} = 10^{-24}$), maka $\Delta N_* = \frac{1}{12}\ln(10^{-24}) = -2\ln 10 \approx -4{,}61$ <em>e-fold</em>. Latihan: Hitung $\Delta N_*$ apabila terjadi fase <em>kination</em> ($w_\text{reh} = 1$) dengan $\rho_\text{reh}/\rho_\text{end} = 10^{-12}$. Jawaban: $\frac{1 - 3}{12(2)}\ln(10^{-12}) = (-1/12)(-12\ln 10) = +\ln 10 \approx +2{,}30$ <em>e-fold</em>.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $w_\text{reh}$ konstan selama fase <em>reheating</em> untuk kemudahan analitik.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan pita ketidakpastian $N_* \in [50, 60]$ yang dipakai pada Bab 13 dan Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Akhir Reheating dengan Era Radiasi dan BBN</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat peralihan mulus dari era inflasi menuju nukleosintesis Big Bang (BBN).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada kekosongan termal, produksi berlebih relik berat (gravitino/moduli), atau perubahan densitas energi baryon yang mengganggu prediksi BBN dan CMB.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan observasi langsung terhadap suhu $T_\text{reh}$ selama $T_\text{reh} \gg 4\text{ MeV}$; bagaimana batas <em>effective number of relativistic species</em> ($\Delta N_\text{eff}$) membatasi radiasi gelap hasil peluruhan inflaton (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat aman BBN: $T_\text{reh} \gtrsim 4\text{ MeV}$ dan batas radiasi gelap $\Delta N_\text{eff} \lesssim 0{,}3$ ($95\%$ CL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan waktu kosmik akhir <em>reheating</em> $t_\text{reh} \sim H_\text{reh}^{-1}$ terhadap waktu BBN ($t_\text{BBN} \sim 1\text{ s}$). 2) Periksa rasio cabang peluruhan inflaton ke partikel Model Standar vs sektor gelap. 3) Tetapkan syarat awal bagi Buku 37.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar $T_\text{reh} \gtrsim 4\text{ MeV}$, pemanasan ulang harus selesai pada $t_\text{reh} \lesssim 0{,}05\text{ s}$, jauh sebelum rasio neutron-proton membeku pada $T \sim 0{,}8\text{ MeV}$ ($t \sim 1\text{ s}$). Latihan: Jika fraksi energi $\rho_\text{dark}/\rho_\text{SM} = 0{,}05$ setelah <em>reheating</em> dan bertahan hingga BBN, kira-kira berapa tambahan $\Delta N_\text{eff}$ (dengan 1 spesies neutrino $\approx 0{,}227\rho_\gamma$)? Jawaban: $\Delta N_\text{eff} \approx 0{,}05 \times 3{,}044 / 0{,}68 \approx 0{,}22$ (atau $\approx 0{,}37$ relatif terhadap neutrino saja).</p>
  <h4>Batas Cakupan</h4><p>Berhenti tepat sebelum reaksi nuklir BBN ($p + n \to d + \gamma$); seluruh detail BBN dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menutup blok <em>reheating</em> dan membuka katalog komparatif model inflasi utama pada Bab 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Model Inflasi Utama: Starobinsky R², Higgs, α-Attractor, dan Monomial</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif lima keluarga model inflasi medan tunggal paling berpengaruh—Starobinsky $R^2$, inflasi Higgs, $\alpha$-attractor, monomial $m^2\phi^2$/$\phi^p$, serta <em>natural inflation</em>/<em>hilltop</em>—berdasarkan prediksi $(n_s, r)$ terhadap data Planck 2018 dan BK18.</p>
  <details>
  <summary><h3>A. Model Starobinsky R² dalam Kerangka Einstein</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan potensial dataran datar eksponensial model Starobinsky dari aksi $R + R^2/(6M^2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\epsilon_V$, $\eta_V$, $n_s$, dan $r$ untuk model Starobinsky serta memverifikasi posisinya tepat di pusat daerah layak Planck/BK18.</p>
  <h4>Poin bahasan</h4><p>Keunggulan model Starobinsky: tanpa parameter bebas tambahan selain skala massa <em>scalaron</em> $M$ yang terkunci oleh $A_s$; mengapa nilai $r \approx 0{,}003\text{–}0{,}005$ menjadi sasaran utama misi LiteBIRD dan CMB-S4 (Starobinsky 1980; Akrami et al. 2020; Allys et al. 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>$V(\phi) = \frac{3}{4} M^2 M_\text{Pl}^2 \left(1 - e^{-\sqrt{2/3}\,\phi/M_\text{Pl}}\right)^2$; untuk $N_* \gg 1$: $n_s \approx 1 - \frac{2}{N_*}$, $r \approx \frac{12}{N_*^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan hampiran $e^{-\sqrt{2/3}\phi/M_\text{Pl}} \ll 1$ selama <em>slow-roll</em>. 2) Hitung $V'/V \approx \sqrt{8/3}\,M_\text{Pl}^{-1} e^{-\sqrt{2/3}\phi/M_\text{Pl}}$ dan $N_* \approx \frac{3}{4} e^{\sqrt{2/3}\phi_*/M_\text{Pl}}$. 3) Substitusi ke $\epsilon_V \approx 3/(4N_*^2)$ dan $\eta_V \approx -1/N_*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $N_* = 55$, $n_s = 1 - 2/55 \approx 0{,}9636$ dan $r = 12/55^2 \approx 0{,}00397$. Latihan: Hitung prediksi $(n_s, r)$ model Starobinsky pada $N_* = 60$ dan bandingkan terhadap sensitivitas LiteBIRD ($\sigma(r) \approx 0{,}001$). Jawaban: $n_s = 1 - 2/60 = 0{,}9667$, $r = 12/3600 = 0{,}00333$ (terdeteksi pada $\gtrsim 3{,}3\sigma$ oleh LiteBIRD).</p>
  <h4>Batas Cakupan</h4><p>Menyajikan bentuk potensial kerangka Einstein saja; derivasi transformasi Weyl penuh diserahkan ke referensi lanjutan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi latar historis Bab 3A dan dibandingkan langsung dengan inflasi Higgs pada Bab 13B.</p>
  </details>
  <details>
  <summary><h3>B. Inflasi Higgs dengan Kopling Non-Minimal ξ H† H R</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana boson Higgs Model Standar dapat berperan sebagai inflaton dengan kopling kurvatur $\xi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kemiripan asimtotik potensial Higgs pada $\xi h^2 \gg M_\text{Pl}^2$ dengan model Starobinsky $R^2$ sehingga keduanya memprediksi $(n_s, r)$ yang hampir identik.</p>
  <h4>Poin bahasan</h4><p>Peran kopling non-minimal $\xi \sim 10^4\sqrt{\lambda_H}$ dalam meratakan potensial kuartik $\frac{\lambda_H}{4}h^4$; isu skala <em>unitarity cutoff</em> ($M_\text{Pl}/\xi$) dan sensitivitas nilai $\lambda_H$ pada energi tinggi terhadap massa quark top (Bezrukov & Shaposhnikov 2008; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Aksi kerangka Jordan: $\mathcal{L}/\sqrt{-g} = -\frac{M_\text{Pl}^2 + \xi h^2}{2}R + \frac{1}{2}(\partial h)^2 - \frac{\lambda_H}{4}h^4$; prediksi $n_s \approx 1 - \frac{2}{N_*}$, $r \approx \frac{12}{N_*^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Definisikan medan kanonik $\phi$ melalui $d\phi/dh \approx \sqrt{6} M_\text{Pl}/h$ pada rezim $\xi h^2 \gg M_\text{Pl}^2$. 2) Konversi potensial ke kerangka Einstein: $V(\phi) \approx \frac{\lambda_H M_\text{Pl}^4}{4\xi^2}\left(1 - e^{-\sqrt{2/3}\phi/M_\text{Pl}}\right)^2$. 3) Cocokkan tinggi dataran dengan $A_s \approx 2{,}1\times 10^{-9}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar tinggi dataran $\frac{\lambda_H}{4\xi^2}$ cocok dengan normalisasi Starobinsky ($\approx 1{,}0\times 10^{-10}$), dibutuhkan $\xi/\sqrt{\lambda_H} \approx 5\times 10^4$; untuk $\lambda_H \approx 0{,}01$, diperoleh $\xi \approx 5\times 10^3$. Latihan: Jika $\lambda_H = 0{,}1$, berapa perkiraan nilai $\xi$ dan skala <em>unitarity cutoff</em> naif $\Lambda_U = M_\text{Pl}/\xi$? Jawaban: $\xi \approx 5\times 10^4\sqrt{0{,}1} \approx 1{,}58\times 10^4$, sehingga $\Lambda_U \approx 2{,}435\times 10^{18}/1{,}58\times 10^4 \approx 1{,}54\times 10^{14}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Membahas bentuk pohon (<em>tree-level</em>) inflasi Higgs klasik; tidak membahas koreksi kuantum dua-loop ataupun <em>Higgs metastability</em>.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan konvergensi universal ke atraktor $r \approx 12/N_*^2$ yang diperumum oleh $\alpha$-attractor di Bab 13C.</p>
  </details>
  <details>
  <summary><h3>C. Kelas Model α-Attractor (Model T dan E)</h3></summary>
  <p><strong>Catatan:</strong> Memperumum Starobinsky dan Higgs menjadi satu keluarga potensial dengan parameter kurvatur $\alpha$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan prediksi universal $n_s \approx 1 - 2/N_*$ dan $r \approx 12\alpha/N_*^2$ serta menunjukkan bagaimana nilai $\alpha$ menghubungkan dataran datar hingga limit monomial.</p>
  <h4>Poin bahasan</h4><p>Asal usul geometris parameter $\alpha$ dari kelengkungan ruang medan hiperbolik (supergravitasi); mengapa rentang $0 \lt  \alpha \lesssim 10$ mencakup target sensitivitas penuh LiteBIRD dan CMB-S4 dari $r \sim 10^{-3}$ hingga $r \sim 0{,}03$ (Akrami et al. 2020; Allys et al. 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Model T: $V(\phi) = V_0 \tanh^{2n}\!\left(\frac{\phi}{\sqrt{6\alpha}\,M_\text{Pl}}\right)$; prediksi universal ($\alpha \ll N_*$): $n_s \approx 1 - \frac{2}{N_*}$, $r \approx \frac{12\alpha}{N_*^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Perhatikan bahwa $\alpha = 1$ tepat memulihkan prediksi Starobinsky/Higgs ($r = 12/N_*^2$). 2) Evaluasi batas $\alpha \to 0$ ($r \to 0$, $n_s$ tetap $\approx 1 - 2/N_*$). 3) Evaluasi batas $\alpha \to \infty$ (potensial menyusut mendekati monomial $V \propto \phi^{2n}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $N_* = 55$, nilai $\alpha = 1/3$ memprediksi $r = 12(1/3)/55^2 = 4/3025 \approx 0{,}00132$, sedangkan $\alpha = 7/3$ memprediksi $r \approx 0{,}00926$. Latihan: Berapa batas atas nilai $\alpha$ yang masih diizinkan oleh batas BK18 $r \lt  0{,}036$ pada $N_* = 55$? Jawaban: $\alpha \lt  0{,}036 \times 55^2 / 12 \approx 9{,}08$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bentuk kanonik $T$-model; dinamika dua medan pada ruang hiperbolik dibahas ringkas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur utama untuk perbandingan sensitivitas eksperimen masa depan pada Bab 18D.</p>
  </details>
  <details>
  <summary><h3>D. Potensial Monomial (m²φ², λφ⁴, φ^p) dan Alasan Tersingkirnya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksak mengapa model klasik inflasi kaotik kini tidak lagi cocok dengan data CMB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi $(n_s, r)$ untuk $p = 2/3, 1, 2, 4$ dan membuktikan bahwa batas BK18 ($r \lt  0{,}036$) menyingkirkan seluruh model monomial dengan $p \ge 1$ pada tingkat kepercayaan tinggi.</p>
  <h4>Poin bahasan</h4><p>Nilai pedagogis model $V(\phi) = \frac{1}{2}m^2\phi^2$ sebagai latihan klasik vs status empirisnya yang telah gugur ($r \approx 0{,}13\text{–}0{,}16$ vs batas $0{,}036$); penekanan keras terhadap model $\phi^4$ yang sudah tersingkir sejak era WMAP (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>$V(\phi) = \mu^{4-p}\phi^p$; $n_s \approx 1 - \frac{p + 2}{2N_*}$; $r \approx \frac{4p}{N_*}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan $\epsilon_V = p/(4N_*)$ dan $\eta_V = (p-1)/(2N_*)$ (dari Bab 5C). 2) Substitusi ke $n_s = 1 - 6\epsilon_V + 2\eta_V$ dan $r = 16\epsilon_V$. 3) Bandingkan terhadap $r \lt  0{,}036$ pada $N_* = 50\text{–}60$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $V \propto \phi^2$ ($p=2$) pada $N_* = 55$, $n_s \approx 1 - 4/110 = 0{,}9636$ dan $r \approx 8/55 \approx 0{,}145$ (lebih dari $4\times$ di atas batas BK18). Untuk $V \propto \phi^4$ ($p=4$), $n_s \approx 0{,}945$ dan $r \approx 0{,}291$. Latihan: Pada $N_* = 60$, berapa nilai maksimum indeks $p$ agar $r = 4p/N_* \le 0{,}036$? Jawaban: $p \le 0{,}036 \times 60 / 4 = 0{,}54$ (hanya model sangat cekung seperti $p \lesssim 1/2$ yang masih menyentuh batas bawah).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau kopling minimal gravitasi; modifikasi dengan kopling non-minimal $\xi\phi^2 R$ mengubah perilaku menjadi tipe atraktor (13B).</p>
  <h4>Keterkaitan</h4><p>Menegaskan transisi historis dari Bab 3E menuju status observasi modern di Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Natural Inflation dan Model Hilltop (Small-Field)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji dua alternatif klasik berbasis simetri aksion dan puncak potensial cekung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan <em>natural inflation</em> ($V \propto 1 + \cos(\phi/f)$) yang semakin terdesak oleh data dengan model <em>hilltop</em> kuartik ($V \approx V_0[1 - (\phi/\mu)^4]$) yang menghasilkan $r$ sangat kecil.</p>
  <h4>Poin bahasan</h4><p>Mengapa <em>natural inflation</em> membutuhkan konstanta peluruhan aksion super-Planckian ($f \gtrsim 5 M_\text{Pl}$) dan kini berada di luar kontur $95\%$ CL Planck+BK18; keunggulan <em>hilltop</em> sebagai contoh model <em>small-field</em> dengan $r \ll 10^{-3}$ (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p><em>Natural</em>: $V(\phi) = \Lambda^4\left[1 + \cos(\phi/f)\right]$; <em>Hilltop</em>: $V(\phi) = V_0\left[1 - (\phi/\mu)^p\right]$ ($p \ge 3$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Untuk <em>hilltop</em> dengan $p = 4$ dan $\phi \ll \mu$, hitung $\eta_V \approx -12 M_\text{Pl}^2 \phi^2/\mu^4$ dan $\epsilon_V \approx 8 M_\text{Pl}^2 \phi^6/\mu^8$. 2) Karena $\epsilon_V \ll |\eta_V|$, diperoleh $n_s \approx 1 - \frac{3}{N_*}$ dan $r \ll 10^{-3}$. 3) Bandingkan $n_s$ untuk $N_* = 60$ ($0{,}950$) terhadap data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk <em>hilltop</em> kuartik ($p = 4$) di batas $\mu \ll M_\text{Pl}$, $n_s \approx 1 - \frac{2(p-1)}{(p-2)N_*} = 1 - \frac{3}{N_*}$; pada $N_* = 60$, $n_s = 0{,}950$, sedikit terlalu rendah dibanding pusat Planck ($0{,}965$), sehingga butuh $\mu \gtrsim 10 M_\text{Pl}$ untuk menggeser $n_s$ ke kanan. Latihan: Untuk <em>hilltop</em> dengan $p = 6$ pada batas $\mu \ll M_\text{Pl}$ dan $N_* = 60$, berapa prediksi $n_s$? Jawaban: $1 - \frac{2(5)}{4(60)} = 1 - \frac{10}{240} \approx 0{,}9583$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme <em>axion monodromy</em> yang memodifikasi potensial periodik menjadi <em>power-law</em> dengan modulasi.</p>
  <h4>Keterkaitan</h4><p>Menutup katalog model medan tunggal sebelum masuk ke non-Gaussianitas pada Bab 14.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Non-Gaussianitas Primordial (f_NL) dan Perturbasi Isokurvatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis di luar spektrum daya dua-titik ($\mathcal{P}_\mathcal{R}$) menuju fungsi korelasi tiga-titik (bispektrum, $f_\text{NL}$) serta mode non-adiabatik (isokurvatur) yang merupakan alat pembeda tajam antara inflasi medan tunggal dan skenario yang lebih kompleks.</p>
  <details>
  <summary><h3>A. Bispektrum Primordial dan Parameter Non-Gaussianitas f_NL</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan penyimpangan dari distribusi Gaussian murni melalui korelasi tiga-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspansi lokal $\mathcal{R}(\mathbf{x}) = \mathcal{R}_g(\mathbf{x}) + \frac{3}{5}f_\text{NL}^\text{loc}[\mathcal{R}_g^2(\mathbf{x}) - \langle\mathcal{R}_g^2\rangle]$ dan membedakan tiga bentuk utama bispektrum (lokal, ekilateral, ortogonal).</p>
  <h4>Poin bahasan</h4><p>Makna fisis bentuk <em>local</em> (korelasi antara mode panjang dan pendek, <em>squeezed limit</em>), <em>equilateral</em> (interaksi turunan / kecepatan suara rendah $c_s \ll 1$), dan <em>orthogonal</em>; faktor konvensi $3/5$ yang berasal dari $\Phi = \frac{3}{5}\mathcal{R}$ pada era materi (Akrami et al. 2019; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle \mathcal{R}_{\mathbf{k}_1}\mathcal{R}_{\mathbf{k}_2}\mathcal{R}_{\mathbf{k}_3}\rangle = (2\pi)^3\delta^{(3)}(\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3) B_\mathcal{R}(k_1, k_2, k_3)$; batas Planck 2018: $f_\text{NL}^\text{loc} = -0{,}9 \pm 5{,}1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi bahwa untuk medan Gaussian sempurna, seluruh fungsi korelasi ganjil (termasuk bispektrum) bernilai nol. 2) Gunakan aturan ekspansi kuadratik lokal untuk membandingkan amplitudo sinyal $\sim f_\text{NL} \sqrt{A_s}$. 3) Bandingkan batas Planck terhadap $f_\text{NL} \sim \mathcal{O}(1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\mathcal{R}_\text{rms} = 4{,}58\times 10^{-5}$ dan batas $|f_\text{NL}^\text{loc}| \lesssim 10$ ($95\%$ CL), kontribusi koreksi non-Gaussianitas lokal $\frac{3}{5}|f_\text{NL}|\mathcal{R}_\text{rms}$ tidak melampaui $2{,}7\times 10^{-4}$ (fraksi non-Gaussian $\lt  0{,}03\%$). Latihan: Jika sebuah model memprediksi $f_\text{NL}^\text{loc} = 50$, berapa besar fraksi relatif $\frac{3}{5} f_\text{NL}^\text{loc} \mathcal{R}_\text{rms}$ (dan bagaimana statusnya terhadap Planck 2018)? Jawaban: $0{,}6 \times 50 \times 4{,}58\times 10^{-5} \approx 1{,}37\times 10^{-3}$ ($0{,}14\%$); tersingkir keras pada $\gt 9\sigma$ oleh Planck 2018.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bispektrum tiga-titik; trispektrum ($\tau_\text{NL}, g_\text{NL}$) dibahas singkat sebagai penanda konsistensi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teorema konsistensi Maldacena (Bab 14B) dan model non-kanonik (Bab 14C).</p>
  </details>
  <details>
  <summary><h3>B. Teorema Konsistensi Maldacena: f_NL^loc ≈ -(5/12)(n_s - 1)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa inflasi medan tunggal kanonik memprediksi non-Gaussianitas lokal sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan besaran teoretis $f_\text{NL}^\text{loc}$ pada batas <em>squeezed</em> ($k_1 \ll k_2 \approx k_3$) untuk inflasi atraktor medan tunggal.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi revolusioner: jika survei struktur skala besar (LSS) atau CMB masa depan mendeteksi $|f_\text{NL}^\text{loc}| \gtrsim 1$, maka <strong>seluruh kelas model inflasi atraktor medan tunggal</strong> langsung gugur (Akrami et al. 2019; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas <em>squeezed</em> Maldacena: $f_\text{NL}^\text{loc} = \frac{5}{12}(1 - n_s)$ (konvensi tanda $\Phi$; dalam konvensi $\mathcal{R}$ berlawanan tanda).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan nilai pusat Planck $1 - n_s = 0{,}0351$. 2) Evaluasi $\frac{5}{12} \times 0{,}0351$. 3) Bandingkan terhadap presisi Planck saat ini ($\sigma(f_\text{NL}^\text{loc}) = 5{,}1$) dan target survei LSS masa depan ($\sigma(f_\text{NL}^\text{loc}) \sim 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $n_s = 0{,}9649$, teorema Maldacena memberikan $|f_\text{NL}^\text{loc}| \approx \frac{5}{12}(0{,}0351) \approx 0{,}0146 \sim 10^{-2}$, jauh di bawah batas deteksi Planck saat ini. Latihan: Jika suatu model menghasilkan $|f_\text{NL}^\text{loc}| = 0{,}02$, berapa besar faktor peningkatan sensitivitas yang dibutuhkan dibanding $\sigma = 5{,}1$ milik Planck 2018 untuk mencapainya pada tingkat $1\sigma$? Jawaban: $5{,}1 / 0{,}02 = 255$ kali lebih sensitif.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada inflasi atraktor medan tunggal dengan vakum Bunch–Davies; dapat dilanggar sementara pada <em>ultra-slow-roll</em> non-atraktor.</p>
  <h4>Keterkaitan</h4><p>Menjadi patokan pembanding bagi model kecepatan suara rendah (14C) dan multi-medan (Bab 15).</p>
  </details>
  <details>
  <summary><h3>C. Non-Gaussianitas Ekilateral dan Kecepatan Suara Rendah c_s < 1</h3></summary>
  <p><strong>Catatan:</strong> Menguji struktur kinetik non-kanonik inflaton (seperti inflasi DBI) melalui bispektrum ekilateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan batas observasi $f_\text{NL}^\text{eq} = -26 \pm 47$ (Planck 2018) menjadi batas bawah kecepatan suara efektif $c_s$.</p>
  <h4>Poin bahasan</h4><p>Mengapa interaksi turunan tinggi menekan $c_s \lt  1$ dan sekaligus menghasilkan $f_\text{NL}^\text{eq} \sim -1/c_s^2$; efek tambahan penurunan rasio tensor menjadi $r = 16\epsilon_H c_s$ (Akrami et al. 2019; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi orde utama: $f_\text{NL}^\text{eq} \approx -0{,}27\left(\frac{1}{c_s^2} - 1\right)$ (skala bergantung detail model); batas Planck 2018: $c_s \ge 0{,}021$ ($95\%$ CL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan hubungan $f_\text{NL}^\text{eq} \propto -1/c_s^2$. 2) Evaluasi besar $f_\text{NL}^\text{eq}$ ketika $c_s = 0{,}1$ vs $c_s = 0{,}02$. 3) Terapkan batas $95\%$ CL Planck pada $|f_\text{NL}^\text{eq}|$ dan $|f_\text{NL}^\text{orth}|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $c_s = 0{,}05$, maka $1/c_s^2 - 1 = 399$, menghasilkan $|f_\text{NL}^\text{eq}| \approx 0{,}27 \times 399 \approx 108$, yang mulai tertekan oleh batas Planck 2018 ($-26 \pm 47$). Latihan: Berapa nilai $r$ pada model non-kanonik dengan $\epsilon_H = 0{,}005$ dan $c_s = 0{,}2$? Jawaban: $r = 16\epsilon_H c_s = 16(0{,}005)(0{,}2) = 0{,}016$ (lima kali lebih kecil daripada kasus kanonik $c_s = 1$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau hasil EFT inflasi secara fenomenologis tanpa menurunkan Lagrangian DBI penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengecualian relasi konsistensi Bab 11B dengan uji statistik CMB.</p>
  </details>
  <details>
  <summary><h3>D. Perturbasi Isokurvatur (Entropi) dan Batas Pengamatan CMB</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mode adiabatik ($\delta n_i/n_i$ seragam untuk semua spesies) dari mode isokurvatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan definisi rasio isokurvatur $S_{i\gamma} = \delta(n_i/n_\gamma)/(n_i/n_\gamma)$ dan membandingkan fraksi $\beta_\text{iso}$ terhadap batas Planck 2018.</p>
  <h4>Poin bahasan</h4><p>Mengapa inflasi medan tunggal secara otomatis menghasilkan perturbasi adiabatik murni ($\beta_\text{iso} = 0$), sedangkan hadirnya medan tambahan ringan (seperti aksion QCD atau <em>curvaton</em>) dapat menanam mode isokurvatur materi dingin gelap (CDM) atau neutrino (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi daya isokurvatur: $\beta_\text{iso}(k_*) = \frac{\mathcal{P}_{\mathcal{I}\mathcal{I}}(k_*)}{\mathcal{P}_{\mathcal{R}\mathcal{R}}(k_*) + \mathcal{P}_{\mathcal{I}\mathcal{I}}(k_*)}$; batas Planck CDM tak berkorelasi: $\beta_\text{iso} \lesssim 0{,}038$ ($95\%$ CL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dekomposisikan perturbasi spesies menjadi $\delta\rho_i/(\rho_i + P_i) = \delta\rho_j/(\rho_j + P_j)$ (adiabatik) vs selisihnya $S_{ij} = 3(\zeta_i - \zeta_j)$ (isokurvatur). 2) Evaluasi batas $\mathcal{P}_\mathcal{I}/\mathcal{P}_\mathcal{R}$ dari $\beta_\text{iso} \lt  0{,}038$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\beta_\text{iso} \lt  0{,}038$, rasio $\mathcal{P}_\mathcal{I}/\mathcal{P}_\mathcal{R} \lt  0{,}038/(1 - 0{,}038) \approx 0{,}0395$ ($\lt  4\%$ dari total daya primordial). Latihan: Jika sebuah model memprediksi $\mathcal{P}_\mathcal{I} = 10^{-10}$ sementara $\mathcal{P}_\mathcal{R} = 2{,}1\times 10^{-9}$, berapa nilai $\beta_\text{iso}$? Jawaban: $0{,}1 / (2{,}1 + 0{,}1) \approx 0{,}0455$ (melampaui batas tak berkorelasi Planck $0{,}038$).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau mode CDM isokurvatur utama; tidak merinci seluruh kombinasi neutrino density/velocity isocurvature.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat batas penting bagi dinamika medan jamak pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Pengujian Statistik Awal: Gaussianitas dan Adiabatisitas</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan hasil $f_\text{NL}$ dan $\beta_\text{iso}$ dalam evaluasi kesederhanaan model awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks keputusan cepat untuk menyimpulkan kelas model yang tersisa apabila kelak terdeteksi non-Gaussianitas atau isokurvatur non-nol.</p>
  <h4>Poin bahasan</h4><p>Konvergensi empiris saat ini: kondisi awal alam semesta bersifat sangat sederhana (hampir Gaussian, adiabatik, dan <em>red-tilted</em>); target survei 3D LSS seperti SPHEREx/Euclid untuk mencapai $\sigma(f_\text{NL}^\text{loc}) \sim 1$ (Akrami et al. 2019; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks uji: $(f_\text{NL}^\text{loc}, f_\text{NL}^\text{eq}, \beta_\text{iso})$ terhadap ambang $\mathcal{O}(1)$ dan $0{,}04$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan masing-masing parameter terhadap batas nol Planck 2018. 2) Petakan implikasi setiap deteksi hipotesis (misalnya $f_\text{NL}^\text{loc} \sim 5 \Rightarrow$ multi-medan/<em>curvaton</em>). 3) Dokumentasikan konsekuensinya bagi <em>roadmap</em> observasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Skenario 'semesta paling sederhana' ($\beta_\text{iso} = 0$, $f_\text{NL}^\text{loc} \approx -0{,}015$, $n_s \approx 0{,}965$) sepenuhnya konsisten dengan semua data CMB hingga saat ini. Latihan: Jika suatu saat terdeteksi $f_\text{NL}^\text{loc} = +10 \pm 1$ sekaligus $\beta_\text{iso} = 0{,}02 \pm 0{,}005$, kelas model mana yang paling terindikasi? Jawaban: Model multi-medan (seperti <em>curvaton</em> atau inflasi dua-medan) karena melanggar sekaligus teorema Maldacena dan adiabatisitas murni.</p>
  <h4>Batas Cakupan</h4><p>Batas sintesis observasional; mekanisme fisik pembangkitan sinyal multi-medan diuraikan pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan langsung memotivasi kajian inflasi medan jamak di Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Inflasi Medan Jamak, Perturbasi Entropi, dan Curvaton</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas dinamika ke dua atau lebih medan skalar selama inflasi—di mana lintasan berbelok di ruang medan dapat mengonversi perturbasi isokurvatur menjadi perturbasi kelengkungan adiabatik, melanggar teorema Maldacena, serta menurunkan batas $r$. Bab ini mencakup enam subbab (A–F).</p>
  <details>
  <summary><h3>A. Geometri Ruang Medan dan Dekomposisi Adiabatik–Entropi</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perturbasi dua medan $(\delta\phi, \delta\chi)$ sejajar dan tegak lurus lintasan latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan basis kinematis vektor singgung $\hat{\sigma}$ (adiabatik) dan vektor normal $\hat{s}$ (entropi/isokurvatur) serta sudut belokan lintasan $\theta(t)$.</p>
  <h4>Poin bahasan</h4><p>Mengapa hanya belokan lintasan ($\dot{\theta} \neq 0$) yang dapat mengonversi fluktuasi entropi $\delta s$ menjadi perturbasi kelengkungan $\mathcal{R}$ pada skala superhorizon (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{\sigma} = \sqrt{\dot{\phi}^2 + \dot{\chi}^2}$; $\delta\sigma = \cos\theta\,\delta\phi + \sin\theta\,\delta\chi$; $\delta s = -\sin\theta\,\delta\phi + \cos\theta\,\delta\chi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan arah kecepatan latar $\cos\theta = \dot{\phi}/\dot{\sigma}$, $\sin\theta = \dot{\chi}/\dot{\sigma}$. 2) Proyeksikan vektor perturbasi $(\delta\phi, \delta\chi)$ ke basis terputar $(\hat{\sigma}, \hat{s})$. 3) Evaluasi laju belokan $\dot{\theta} = -V_s/\dot{\sigma}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika lintasan berupa garis lurus sejajar sumbu $\phi$ ($\dot{\chi} = 0$, $\theta = 0$), maka $\delta\sigma = \delta\phi$ dan $\delta s = \delta\chi$ sepenuhnya terpisah tanpa konversi. Latihan: Untuk lintasan berbelok pada sudut $\theta = 45^\circ$, bagaimana $\delta\sigma$ dan $\delta s$ dinyatakan dalam $\delta\phi$ dan $\delta\chi$? Jawaban: $\delta\sigma = (\delta\phi + \delta\chi)/\sqrt{2}$ dan $\delta s = (-\delta\phi + \delta\chi)/\sqrt{2}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau ruang medan Euclidean datar; metrik ruang medan melengkung hanya disinggung sepintas di Bab 15F.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar persamaan kopling evolusi superhorizon pada Bab 15B.</p>
  </details>
  <details>
  <summary><h3>B. Evolusi Superhorizon dan Pelanggaran Kekekalan ℛ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif bagaimana $\dot{\mathcal{R}} \neq 0$ ketika ada mode entropi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan sumber $\dot{\mathcal{R}} \approx \frac{2H}{\dot{\sigma}}\dot{\theta}\,\delta s$ pada batas superhorizon ($k \ll aH$) dan mendefinisikan fungsi transfer $\mathcal{T}_{\mathcal{R}\mathcal{S}}$.</p>
  <h4>Poin bahasan</h4><p>Mengapa kekekalan $\mathcal{R}$ di Bab 8D gagal pada inflasi medan jamak; implikasi langsung bahwa amplitudo akhir CMB bergantung pada dinamika belokan setelah mode keluar horizon (Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks transfer linear: $\mathcal{R}(t_f) = \mathcal{R}_* + \mathcal{T}_{\mathcal{R}\mathcal{S}}\mathcal{S}_*$; $\mathcal{S}(t_f) = \mathcal{T}_{\mathcal{S}\mathcal{S}}\mathcal{S}_*$; sudut korelasi $\cos\Delta = \mathcal{T}_{\mathcal{R}\mathcal{S}}/\sqrt{1 + \mathcal{T}_{\mathcal{R}\mathcal{S}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Mulai dari $\mathcal{P}_\mathcal{R}(t_f) = (1 + \mathcal{T}_{\mathcal{R}\mathcal{S}}^2)\mathcal{P}_{\mathcal{R},*}$. 2) Hitung bagaimana faktor $(1 + \mathcal{T}_{\mathcal{R}\mathcal{S}}^2)$ menekan rasio tensor-ke-skalar $r = r_* \sin^2\Delta$. 3) Evaluasi pelanggaran relasi konsistensi menjadi ketidaksamaan $r = -8 n_t \sin^2\Delta \le -8 n_t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika fungsi transfer mencapai $\mathcal{T}_{\mathcal{R}\mathcal{S}} = 2$, maka $\sin^2\Delta = 1/(1 + 4) = 0{,}20$, sehingga rasio tensor $r$ tertekan menjadi hanya $20\%$ dari nilai medan tunggal $r_* = 16\epsilon_*$. Latihan: Berapa nilai $\mathcal{T}_{\mathcal{R}\mathcal{S}}$ yang menyebabkan $50\%$ daya skalar akhir berasal dari konversi mode entropi? Jawaban: $\mathcal{T}_{\mathcal{R}\mathcal{S}}^2 = 1 \Rightarrow \mathcal{T}_{\mathcal{R}\mathcal{S}} = 1$ ($\cos\Delta = 1/\sqrt{2}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada evolusi linear orde pertama; pembangkitan non-Gaussianitas lokal dibahas di Bab 15D.</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan ketidaksamaan $r \le -8n_t$ sebagai generalisasi Bab 11B.</p>
  </details>
  <details>
  <summary><h3>C. Skenario Curvaton sebagai Alternatif Pembangkit Perturbasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan mekanisme di mana inflaton hanya menggerakkan ekspansi, sementara medan kedua (<em>curvaton</em> $\sigma$) menyemai anisotropi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan evolusi <em>curvaton</em>: fluktuasi $\delta\sigma \approx H/(2\pi)$ selama inflasi, osilasi pasca-inflasi sebagai materi ($\rho_\sigma \propto a^{-3}$), hingga meluruh sebelum BBN dan menanam $\mathcal{R}$.</p>
  <h4>Poin bahasan</h4><p>Bagaimana skenario <em>curvaton</em> melepaskan kaitan langsung antara $A_s$ dan kecuraman potensial inflaton $V(\phi)$; sifat khas bahwa <em>curvaton</em> dapat menghasilkan non-Gaussianitas lokal besar jika fraksi energinya saat meluruh ($r_\text{dec}$) kecil (Akrami et al. 2019; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi densitas saat peluruhan: $r_\text{dec} = \frac{3\rho_\sigma}{4\rho_r + 3\rho_\sigma}$; perkiraan $f_\text{NL}^\text{loc} \approx \frac{5}{4r_\text{dec}} - \frac{5}{3} - \frac{5}{6}r_\text{dec}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi limit $r_\text{dec} = 1$ (<em>curvaton</em> mendominasi penuh saat meluruh). 2) Evaluasi limit $r_\text{dec} \ll 1$ ($f_\text{NL}^\text{loc} \propto 1/r_\text{dec} \gg 1$). 3) Terapkan batas Planck $|f_\text{NL}^\text{loc}| \lesssim 10$ untuk membatasi $r_\text{dec}$ dari bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika $r_\text{dec} = 1$, diperoleh $f_\text{NL}^\text{loc} = 1{,}25 - 1{,}67 - 0{,}83 = -1{,}25$ (sepenuhnya konsisten dengan batas Planck $-0{,}9 \pm 5{,}1$). Latihan: Jika $r_\text{dec} = 0{,}05$, berapa prediksi nilai $f_\text{NL}^\text{loc}$ (abaikan suku $-5r_\text{dec}/6$)? Jawaban: $5/(4 \times 0{,}05) - 5/3 = 25 - 1{,}67 \approx +23{,}3$ (tersingkir pada $\gt 4\sigma$ oleh Planck 2018).</p>
  <h4>Batas Cakupan</h4><p>Meninjau potensial <em>curvaton</em> kuadratik sederhana tanpa mempertimbangkan koreksi <em>self-interaction</em>.</p>
  <h4>Keterkaitan</h4><p>Contoh konkret terpenting dari mekanisme pelanggaran teorema Maldacena (Bab 14B).</p>
  </details>
  <details>
  <summary><h3>D. Non-Gaussianitas Lokal pada Inflasi Multi-Medan (Formalisme δN)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara intuitif bagaimana non-linearitas jumlah <em>e-fold</em> $N(\phi_i)$ menghasilkan $f_\text{NL}^\text{loc}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan ekspansi Taylor $\mathcal{R} = \delta N = N_i \delta\phi^i + \frac{1}{2} N_{ij} \delta\phi^i \delta\phi^j$ untuk mengestimasi $f_\text{NL}^\text{loc}$ tanpa perhitungan Feynman rumit.</p>
  <h4>Poin bahasan</h4><p>Kelebihan formalisme $\delta N$ (<em>separate universe approach</em>) yang memperlakukan setiap tambalan superhorizon sebagai alam semesta FLRW terpisah; mengapa belokan tajam lintasan dapat meningkatkan $N_{ij}$ (Baumann 2009; Akrami et al. 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus $\delta N$: $f_\text{NL}^\text{loc} = \frac{5}{6} \frac{N^i N^j N_{ij}}{(N_k N^k)^2}$ (dengan indeks dinaikkan/diturunkan oleh metrik ruang medan datar).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Ambil ekspansi $\delta N$ hingga orde kedua dalam $\delta\phi^i$. 2) Evaluasi fungsi korelasi tiga-titik $\langle \delta N \delta N \delta N \rangle$. 3) Bandingkan dengan definisi standar $f_\text{NL}^\text{loc}$ pada Bab 14A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk satu medan dengan $N(\phi) = \phi^2/(4M_\text{Pl}^2)$, diperoleh $N_\phi = \phi/(2M_\text{Pl}^2)$ dan $N_{\phi\phi} = 1/(2M_\text{Pl}^2)$, sehingga kontribusi non-Gaussian lokal murni dari $\delta N$ adalah $\frac{5}{6} \frac{N_{\phi\phi}}{N_\phi^2} = \frac{5}{3} M_\text{Pl}^2 / \phi^2 = \frac{5}{6}\epsilon_V \ll 1$. Latihan: Untuk $V \propto \phi^2$ dengan $\epsilon_V = 0{,}0083$, berapa nilai $\frac{5}{6}\epsilon_V$ tersebut? Jawaban: $0{,}0069$ (orde $10^{-2}$, selaras dengan kecilnya hasil Maldacena).</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau <em>separate universe</em> tingkat pengantar dengan metrik ruang medan datar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teori non-Gaussianitas Bab 14 dan memberi alat hitung ringkas untuk <em>curvaton</em>.</p>
  </details>
  <details>
  <summary><h3>E. Inflasi Hibrida (Hybrid Inflation) dan Ketidakstabilan Air Terjun</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji skenario dua medan di mana medan kedua (<em>waterfall field</em>) mengakhiri inflasi secara tiba-tiba.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana inflaton $\phi$ mengguling menuju titik kritis $\phi_c$, lalu massa efektif medan <em>waterfall</em> $\chi$ berubah menjadi negatif sehingga inflasi berhenti tajam.</p>
  <h4>Poin bahasan</h4><p>Keunggulan awal <em>hybrid inflation</em> dalam memungkinkan inflasi <em>small-field</em> dengan kopling yang lebih natural; tantangan historis bahwa versi paling sederhana memprediksi $n_s \gt  1$ (spektrum <em>blue-tilted</em>) yang bertentangan dengan data Planck (Akrami et al. 2020; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial prototipe: $V(\phi, \chi) = \frac{1}{4\lambda}(M^2 - \lambda\chi^2)^2 + \frac{1}{2}m^2\phi^2 + \frac{1}{2}g^2\phi^2\chi^2$; titik kritis $\phi_c = M/g$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan massa efektif kuadrat medan $\chi$ di sekitar $\chi = 0$: $m_\chi^2(\phi) = g^2\phi^2 - M^2$. 2) Selama $\phi \gt  M/g$, $m_\chi^2 \gt  0$ sehingga $\chi$ terkunci di $0$ dan energi vakum $V_0 = M^4/(4\lambda)$ menggerakkan inflasi. 3) Saat $\phi \lt  M/g$, $m_\chi^2 \lt  0$ memicu transisi cepat ke minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $M = 10^{15}\text{ GeV}$ dan $g = 0{,}1$, maka titik kritis pengakhiran inflasi berada di $\phi_c = 10^{16}\text{ GeV} \approx 0{,}004 M_\text{Pl}$ (jauh sub-Planckian). Latihan: Pada potensial $V \approx V_0 + \frac{1}{2}m^2\phi^2$, apakah nilai $\eta_V = M_\text{Pl}^2 m^2 / V_0$ bernilai positif atau negatif, dan apa akibatnya bagi $n_s$ ketika $\epsilon_V \ll |\eta_V|$? Jawaban: Positif, sehingga $n_s \approx 1 + 2\eta_V \gt  1$ (<em>blue-tilted</em>), kecuali dimodifikasi oleh koreksi kuantum/supergravitasi.</p>
  <h4>Batas Cakupan</h4><p>Membahas struktur potensial dasar; tidak membahas pembentukan cacat topologis (<em>cosmic strings</em>) atau <em>primordial black holes</em> dari fase <em>waterfall</em>.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan klasifikasi <em>hybrid</em> yang diperkenalkan singkat pada Bab 11C.</p>
  </details>
  <details>
  <summary><h3>F. Batas Prediktabilitas Multi-Medan dan Pendekatan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Meninjau tantangan kehilangan daya prediksi ketika jumlah parameter bebas medan bertambah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum strategi ilmiah membedakan prediksi kokoh (seperti batas atas $r$ dan uji $f_\text{NL}^\text{loc}$) dari <em>overfitting</em> model multi-medan.</p>
  <h4>Poin bahasan</h4><p>Masalah ruang parameter besar dalam inflasi dua/multi-medan; peran <em>Occam's razor</em> dan seleksi model Bayesian (faktor Bayes) yang dipakai oleh Planck Collaboration; bagaimana <em>multifield attractors</em> mengembalikan kesederhanaan (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria seleksi statistik: perbedaan $\Delta\chi^2$ dan $\Delta\ln \mathcal{Z}$ (<em>Bayesian evidence</em>) terhadap model <em>baseline</em> Starobinsky/$\alpha$-attractor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan jumlah parameter bebas model medan tunggal ($1\text{–}2$) vs multi-medan ($4\text{–}10$). 2) Evaluasi apakah data Planck+BK18 saat ini menuntut tambahan parameter isokurvatur atau $f_\text{NL}$. 3) Tetapkan ambang bukti baru ($\sigma(f_\text{NL}^\text{loc}) \sim 1$ atau deteksi $\beta_\text{iso} \gt  0$) untuk menaikkan kompleksitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama $|f_\text{NL}^\text{loc}| \lt  5$, $\beta_\text{iso} \lt  0{,}038$, dan $n_s \approx 0{,}965$ cocok dengan satu parameter potensial Starobinsky, model multi-medan dengan 5 parameter bebas mendapat penalti bukti Bayesian meskipun dapat menghasilkan $\chi^2$ sedikit lebih rendah. Latihan: Jika model B memiliki $\chi^2$ lebih rendah sebesar $1{,}0$ dibanding model A tetapi menambah $3$ parameter bebas, berapa perubahan kriteria informasi Akaike $\Delta\text{AIC} = \Delta\chi^2 + 2\Delta k$? Jawaban: $-1{,}0 + 2(3) = +5{,}0$ (model B lebih lemah secara statistik).</p>
  <h4>Batas Cakupan</h4><p>Tinjauan metodologi seleksi model tingkat buku; tidak merinci algoritma nested sampling MCMC.</p>
  <h4>Keterkaitan</h4><p>Menutup blok ekstensi multi-medan (Bab 15) dan membuka isu konseptual mendasar pada Bab 16.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Inflasi Abadi, Initial Conditions, dan Batas Konseptual Paradigma Inflasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara jujur dan kritis sisi filosofis serta teoretis inflasi yang masih menjadi perdebatan terbuka: inflasi abadi (<em>eternal inflation</em>), masalah ukuran (<em>measure problem</em>), ketidaklengkapan geodesi masa lalu (teorema BGV), serta syarat awal sebelum inflasi dimulai.</p>
  <details>
  <summary><h3>A. Inflasi Abadi (Eternal Inflation) dari Dominasi Fluktuasi Kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan syarat fisis kapan lompatan kuantum $\delta\phi_q$ mengalahkan guliran klasik $\Delta\phi_\text{cl}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pergeseran klasik $\Delta\phi_\text{cl} = |\dot{\phi}|/H$ terhadap fluktuasi kuantum $\delta\phi_q = H/(2\pi)$ dalam satu waktu Hubble untuk mengidentifikasi ambang inflasi abadi.</p>
  <h4>Poin bahasan</h4><p>Konsekuensi bahwa di sebagian wilayah ruang-waktu, medan justru terdorong ke atas potensial sehingga inflasi tidak pernah berhenti secara global; lahirnya konsep <em>pocket universes</em> dan multiversa (Linde 1982; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria inflasi abadi: $\frac{\delta\phi_q}{\Delta\phi_\text{cl}} = \frac{H^2}{2\pi |\dot{\phi}|} = \sqrt{\mathcal{P}_\mathcal{R}} \gtrsim 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung $\Delta\phi_\text{cl} = |\dot{\phi}| H^{-1} = \sqrt{2\epsilon_H} M_\text{Pl}$. 2) Bandingkan terhadap $\delta\phi_q = H/(2\pi)$. 3) Catat bahwa rasio kuadratnya persis sama dengan spektrum daya $\mathcal{P}_\mathcal{R} = H^2/(8\pi^2 M_\text{Pl}^2 \epsilon_H) \sim 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk potensial $V(\phi) = \frac{1}{2}m^2\phi^2$ dengan $m = 6\times 10^{-6} M_\text{Pl}$, ambang $\mathcal{P}_\mathcal{R} \sim 1$ tercapai ketika $\phi \sim M_\text{Pl}\sqrt{M_\text{Pl}/m} \approx 408\,M_\text{Pl}$ (di mana kerapatan energi $V \approx 3 M_\text{Pl}^4$, mendekati batas Planck). Latihan: Pada skala CMB kita ($\mathcal{P}_\mathcal{R} \approx 2{,}1\times 10^{-9}$), berapa rasio $\delta\phi_q / \Delta\phi_\text{cl}$? Jawaban: $\sqrt{2{,}1\times 10^{-9}} \approx 4{,}58\times 10^{-5} \ll 1$, sehingga guliran klasik sepenuhnya mendominasi saat skala CMB terbentuk.</p>
  <h4>Batas Cakupan</h4><p>Analisis tingkat semiklasik sederhana; tidak membahas koreksi gravitasi kuantum di dekat densitas Planck.</p>
  <h4>Keterkaitan</h4><p>Memunculkan pertanyaan kritis masalah ukuran (<em>measure problem</em>) pada Bab 16B.</p>
  </details>
  <details>
  <summary><h3>B. Masalah Ukuran (Measure Problem) dan Prediktabilitas Multiversa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan paradoks menghitung probabilitas relatif di dalam ruang-waktu yang mengembang tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mengapa volume fisik total menuju tak hingga dalam inflasi abadi menyebabkan probabilitas hasil pengamatan bergantung pada pemilihan irisan waktu (<em>cutoff</em>).</p>
  <h4>Poin bahasan</h4><p>Perdebatan aktif di kalangan kosmolog teoretis: apakah inflasi kehilangan daya falsifikasi jika dapat melahirkan segala kemungkinan parameter (diskusi kritis Ijjas–Steinhardt–Loeb vs Guth–Kaiser–Linde); perlunya membedakan prediksi <em>slow-roll</em> lokal dari klaim multiversa global (Baumann 2009; Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio volume dua wilayah: $V_1/V_2 \propto e^{3(H_1 - H_2)t} \to \infty$ saat $t \to \infty$ jika tidak diatur oleh <em>cutoff</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan laju pertumbuhan volume dua <em>pocket universe</em> dengan $H_1$ dan $H_2$ berbeda sedikit. 2) Amati ketergantungan ekstrem hasil rasio probabilitas pada definisi waktu pengamat (<em>proper time</em> vs <em>scale-factor time</em>). 3) Tekankan status masalah ini sebagai persoalan terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika wilayah A memiliki $H_A$ hanya $1\%$ lebih besar dari $H_B$, setelah $t = 1000/H_B$, rasio volume menjadi $e^{3(0{,}01)(1000)} = e^{30} \approx 1{,}07\times 10^{13}$. Latihan: Berapa perbandingan volume kedua wilayah tersebut setelah hanya $t = 200/H_B$? Jawaban: $e^{3(0{,}01)(200)} = e^6 \approx 403$ kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Diskusi konseptual dan epistemologis; tidak mengambil posisi dogmatis atas perdebatan multiversa.</p>
  <h4>Keterkaitan</h4><p>Melengkapi isu inflasi abadi (16A) dan terhubung ke kritik alternatif di Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaklengkapan Geodesi Masa Lalu (Teorema BGV)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa inflasi tidak menggantikan kebutuhan akan teori awal semesta / gravitasi kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan kesimpulan teorema Borde–Guth–Vilenkin (BGV): setiap ruang-waktu yang rata-rata mengembang ($H_\text{avg} \gt  0$) sepanjang geodesi masa lalu bersifat tidak lengkap (<em>past-incomplete</em>).</p>
  <h4>Poin bahasan</h4><p>Arti fisik bahwa bahkan inflasi abadi hanya abadi ke <em>masa depan</em>, bukan ke masa lalu yang tak terhingga; peran teori gravitasi kuantum di era sebelum inflasi (Baumann 2009; Khoury et al. 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat rata-rata ekspansi: $H_\text{avg} \equiv \frac{1}{\tau}\int H\,d\tau \gt  0$ menyiratkan batas panjang afin geodesi ke masa lalu.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bedakan antara ekspansi eksponensial tak terbatas ke depan ($t \to +\infty$) dan ekstrapolasi mundur ($t \to -\infty$). 2) Evaluasi kasus de Sitter datar: pada koordinat datar FLRW, geodesi <em>null/timelike</em> mencapai batas koordinat dalam waktu berhingga. 3) Simpulkan perlunya kondisi batas awal atau model <em>bounce</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meskipun $a(t) = e^{Ht}$ tidak pernah bernilai nol pada waktu kosmik $t \in (-\infty, +\infty)$, pengamat yang bergerak dengan kecepatan pecular $v \neq 0$ mencapai batas ruang-waktu datar dalam waktu sejati (<em>proper time</em>) berhingga ke masa lalu. Latihan: Apakah teorema BGV melarang <em>seluruh</em> model semesta abadi ke masa lalu tanpa kecuali? Jawaban: Tidak; ia tidak berlaku untuk ruang-waktu yang mengalami fase kontraksi ($H_\text{avg} \le 0$) seperti model <em>bouncing</em> atau statis masa lalu.</p>
  <h4>Batas Cakupan</h4><p>Menyampaikan makna fisis teorema BGV tanpa membuktikan teorema diferensial geodesi lengkap.</p>
  <h4>Keterkaitan</h4><p>Secara alami membuka bahasan syarat awal inflasi (16D) dan model <em>bounce</em>/ekpirotik (Bab 18).</p>
  </details>
  <details>
  <summary><h3>D. Masalah Syarat Awal (Initial Conditions) dan Penyetelan Dataran</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji apakah inflasi sendiri membutuhkan kondisi awal yang 'tidak mungkin' pada era Planck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tingkat <em>fine-tuning</em> syarat awal homogenitas tambalan awal inflasi terhadap masalah horizon dan kerataan Big Bang Panas standar.</p>
  <h4>Poin bahasan</h4><p>Syarat bahwa tambalan awal minimal seukuran beberapa jari-jari Hubble ($R \gtrsim H_\text{inf}^{-1}$) harus didominasi potensial ($\frac{1}{2}(\nabla\phi)^2, \frac{1}{2}\dot{\phi}^2 \ll V$); perbedaan sensitivitas antara model <em>large-field</em> dan <em>plateau/small-field</em> (Guth 1981; Baumann 2009).</p>
  <h4>Definisi &amp; notasi</h4><p>Tambalan awal minimum: $L_0 \gtrsim H_\text{inf}^{-1}$; perbandingan rasio ukuran tambalan terhadap panjang Planck $L_0/L_\text{Pl} \sim M_\text{Pl}/H_\text{inf}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung rasio $M_\text{Pl}/H_\text{inf}$ untuk model <em>high-scale</em> ($H_\text{inf} \sim 10^{13}\text{ GeV}$) vs <em>low-scale</em> ($H_\text{inf} \sim 10^2\text{ GeV}$). 2) Bandingkan dengan skala keseragaman Big Bang Panas tanpa inflasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $H_\text{inf} = 10^{13}\text{ GeV}$ dan $M_\text{Pl} = 2{,}435\times 10^{18}\text{ GeV}$, ukuran tambalan awal homogen minimum adalah $L_0/L_\text{Pl} \sim 2{,}4\times 10^5$, jauh lebih kecil dibanding kebutuhan Big Bang Panas standar ($\sim 10^{30}$ pada $T_\text{BBN}$ atau $\sim 10^{60}$ pada $t_\text{Pl}$). Latihan: Jika $H_\text{inf}$ turun ke $10^5\text{ GeV}$, berapa orde $L_0/L_\text{Pl}$ yang diperlukan? Jawaban: $2{,}435\times 10^{18}/10^5 \approx 2{,}4\times 10^{13}$ panjang Planck.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan analitik sederhana; simulasi relativitas numerik 3D penuh (<em>initial inhomogeneities</em>) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membantu pembaca menilai secara seimbang kekuatan dan kelemahan inflasi terhadap alternatif di Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Status Ilmiah Inflasi: Prediksi Teruji vs Pertanyaan Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan secara tegas inti empiris inflasi yang terkonfirmasi dari ekstensi spekulatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan dua kolom: (a) prediksi sukses yang terukur (kerataan, $n_s \lt  1$, adiabatik, Gaussian), dan (b) aspek yang masih belum terbukti atau problematik (deteksi $r$, <em>measure problem</em>, <em>reheating</em>).</p>
  <h4>Poin bahasan</h4><p>Pendekatan sains yang sehat: mengapresiasi keberhasilan fenomenologis inflasi <em>slow-roll</em> sambil mengakui bahwa mekanisme mikroskopis inflaton belum teridentifikasi dan sinyal $r$ belum terdeteksi (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator keberhasilan empiris: $|\Omega_k| \lt  0{,}005$, $n_s = 0{,}9649 \pm 0{,}0042$, $|f_\text{NL}^\text{loc}| \lesssim 10$, $\beta_\text{iso} \lt  0{,}038$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi masing-masing parameter terukur terhadap data Planck/BK18. 2) Catat aspek yang masih berupa batas atas ($r \lt  0{,}036$, $\alpha_s = -0{,}0045 \pm 0{,}0067$). 3) Rangkum daftar pertanyaan terbuka utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi <em>red-tilt</em> $n_s \lt  1$ telah terkonfirmasi pada $\gt 8\sigma$, sementara pembuktian langsung gelombang gravitasi primordial ($r \gt  0$) masih menunggu eksperimen generasi berikut. Latihan: Sebutkan dua pengamatan masa depan yang masing-masing dapat (a) menguatkan inflasi <em>large-field</em> dan (b) menggugurkan inflasi atraktor medan tunggal. Jawaban: (a) Deteksi mode-B primordial $r \approx 0{,}003\text{–}0{,}01$ dengan $n_t \approx -r/8$; (b) Deteksi $|f_\text{NL}^\text{loc}| \gtrsim 1$ atau sinyal isokurvatur $\beta_\text{iso} \gt  0$.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok konseptual sebelum membahas data observasi terbaru Planck 2018 & BK18 di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Langsung mengarahkan pembaca pada audit data empiris Bab 17 dan alternatif Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Status Observasi Planck 2018 dan BICEP/Keck (BK18) serta Penyingkiran Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit angka observasi paling mutakhir dan kokoh bagi parameter inflasi dari rilis akhir Planck 2018 (Akrami et al. 2020) dan gabungan BICEP/Keck BK18 (Ade et al. 2021), sekaligus merinci bagaimana data tersebut secara drastis menyusutkan ruang model yang layak.</p>
  <details>
  <summary><h3>A. Hasil Planck 2018 (X): Kendala pada n_s, α_s, dan Kontur (n_s, r)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan angka presisi resmi Planck 2018 untuk spektrum primordial skalar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa nilai pusat, galat $1\sigma$, serta perbedaan ringan antara kombinasi data <em>TT,TE,EE+lowE+lensing</em> saja versus penambahan BAO.</p>
  <h4>Poin bahasan</h4><p>Stabilitas luar biasa hasil Planck 2013→2015→2018; pengukuran $n_s = 0{,}9649 \pm 0{,}0042$ ($68\%$ CL) yang menolak spektrum invarian skala ($n_s = 1$) lebih dari $8\sigma$; batas <em>running</em> $\alpha_s = -0{,}0045 \pm 0{,}0067$ (Akrami et al. 2020).</p>
  <h4>Definisi &amp; notasi</h4><p>Pivot $k_* = 0{,}05\text{ Mpc}^{-1}$: $\ln(10^{10} A_s) = 3{,}044 \pm 0{,}014$ ($A_s \approx 2{,}10\times 10^{-9}$); $n_s = 0{,}9649 \pm 0{,}0042$; batas Planck+BK15 awal $r_{0{,}002} \lt  0{,}056$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Konversikan $\ln(10^{10} A_s) = 3{,}044$ ke nilai $A_s = e^{3{,}044}\times 10^{-10}$. 2) Hitung signifikansi statistik penolakan $n_s = 1$: $(1 - 0{,}9649)/0{,}0042$. 3) Bandingkan batas <em>running</em> terhadap prediksi <em>slow-roll</em> ($\sim -5\times 10^{-4}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Evaluasi $e^{3{,}044}\times 10^{-10} = 2{,}099\times 10^{-9} \approx 2{,}10\times 10^{-9}$, dan jarak $n_s = 1$ dari nilai pusat adalah $0{,}0351/0{,}0042 \approx 8{,}36\sigma$. Latihan: Jika sebuah model <em>power-law</em> memprediksi $n_s = 0{,}945$, berapa simpangan baku ($\sigma$) jaraknya dari nilai pusat Planck 2018? Jawaban: $(0{,}9649 - 0{,}945)/0{,}0042 \approx 4{,}74\sigma$ (ditolak kuat).</p>
  <h4>Batas Cakupan</h4><p>Menyajikan hasil parameterisasi inflasi Planck 2018 X; pembahasan sistemik instrumen Planck ada di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan angka utama bagi seluruh perhitungan Bab 6, 9, 13, dan pembaruan BK18 di Bab 17B.</p>
  </details>
  <details>
  <summary><h3>B. BICEP/Keck XIII (BK18, 2021): Rekor Batas Atas r < 0,036</h3></summary>
  <p><strong>Catatan:</strong> Memperbarui kendala gelombang gravitasi primordial dengan pengamatan multi-frekuensi hingga musim 2018.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana gabungan data BICEP2, Keck Array, dan BICEP3 pada frekuensi $95, 150, 220\text{ GHz}$ bersama Planck/WMAP memangkas batas atas $r_{0{,}05}$ lebih dari dua kali lipat.</p>
  <h4>Poin bahasan</h4><p>Evolusi historis batas atas $r$ ($95\%$ CL): BKP ($\lt 0{,}12$) → BK14 ($\lt 0{,}09$) → BK15 ($\lt 0{,}06$) → <strong>BK18 ($r_{0{,}05} \lt  0{,}036$, dengan $\sigma(r) = 0{,}009$)</strong>; mengapa dominasi varians sampel <em>lensing B-mode</em> kini mulai menuntut <em>delensing</em> (Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas gabungan Planck+WMAP+BK18: $r_{0{,}05} \lt  0{,}036$ ($95\%$ CL); $\sigma(r) = 0{,}009$; batas skala energi $V_*^{1/4} \lt  1{,}46\times 10^{16}\text{ GeV}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan $\sigma(r) = 0{,}009$ BK18 terhadap target $\sigma(r) \approx 0{,}001$ LiteBIRD (peningkatan hampir satu orde magnitudo). 2) Gunakan $r \lt  0{,}036$ untuk memperbarui batas $\epsilon_V \lt  0{,}00225$ dan batas model monomial. 3) Identifikasi peran pita $220\text{ GHz}$ untuk mengunci spektrum debu galaksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran BK18 memiliki ketidakpastian $\sigma(r) = 0{,}009$; jika nilai benar $r$ adalah $0{,}004$ (Starobinsky), sinyal tersebut masih hanya $\sim 0{,}44\sigma$ di BK18 sehingga belum dapat dibedakan dari nol. Latihan: Berapa faktor pengurangan galat $\sigma(r)$ yang dibutuhkan untuk mendeteksi model Starobinsky ($r = 0{,}004$) pada signifikansi $4\sigma$ dibanding BK18? Jawaban: Diperlukan $\sigma(r) = 0{,}004/4 = 0{,}001$, yakni $9$ kali lebih kecil daripada BK18.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada hasil sains BK18; detail rekayasa penerima TES bolometer berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas atas energi Bab 6A dan menyingkirkan model monomial di Bab 17C.</p>
  </details>
  <details>
  <summary><h3>C. Peta Penyingkiran Model: Apa yang Gugur dan Apa yang Bertahan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nasib setiap keluarga model besar di hadapan data Planck 2018 + BK18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan model inflasi ke dalam tiga kategori status empiris: (1) tersingkir kuat ($\gt 2\sigma$), (2) tertekan/marginal, dan (3) sangat didukung ($\lt 1\sigma$).</p>
  <h4>Poin bahasan</h4><p>Daftar model tersingkir: $\phi^4$, $\phi^2$, $\phi$ (<em>linear</em>), <em>natural inflation</em> standar, dan <em>hybrid</em> sederhana ($n_s \gt  1$); model bertahan kuat: Starobinsky $R^2$, inflasi Higgs, $\alpha$-attractor ($\alpha \lesssim 9$), dan <em>hilltop</em> tertentu dengan $\mu$ cukup besar (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel status uji berdasarkan $(n_s, r)$ pada $N_* \in [50, 60]$ terhadap kontur $68\%$ dan $95\%$ CL Planck+BK18.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan posisi $(n_s, r)$ masing-masing model dari Bab 13 terhadap $n_s = 0{,}965 \pm 0{,}004$ dan $r \lt  0{,}036$. 2) Tandai model dengan potensi cembung ($V'' \gt  0$) yang kini tersingkir. 3) Identifikasi celah antara batas atas sekarang ($0{,}036$) dan zona Starobinsky ($0{,}003\text{–}0{,}005$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $N_* = 55$, model $m^2\phi^2$ ($r = 0{,}145$) berada sekitar $4\times$ di atas batas atas $95\%$ CL BK18 sehingga dinyatakan tersingkir. Sebaliknya, model Starobinsky ($r \approx 0{,}004$, $n_s \approx 0{,}964$) tepat berada di tengah kontur $68\%$ CL. Latihan: Mengapa data saat ini jauh lebih menyukai potensial datar cekung (<em>concave plateau</em>, $V'' \lt  0$) dibanding potensial cembung? Jawaban: Karena pada $n_s \approx 0{,}965$, semua potensial cembung ($\eta_V \gt  0$) memprediksi $r \gt  \frac{8}{3}(1-n_s) \approx 0{,}093$, jauh melampaui batas BK18 ($r \lt  0{,}036$).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan kontur standar $\Lambda$CDM$+r$ dengan $N_* = 50\text{–}60$; ekstensi $\Delta N_\text{eff}$ atau $\alpha_s$ bebas sedikit melonggarkan batas.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan empiris utama dari seluruh Bab 13.</p>
  </details>
  <details>
  <summary><h3>D. Pelajaran dari Kasus Debu Galaksi BICEP2 (2014)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau studi kasus klasik kehati-hatian ilmiah dalam memverifikasi sinyal mode-B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana klaim awal deteksi $r \approx 0{,}2$ oleh BICEP2 pada 2014 berubah menjadi batas atas setelah analisis gabungan multi-frekuensi bersama peta $353\text{ GHz}$ Planck (BKP 2015).</p>
  <h4>Poin bahasan</h4><p>Pelajaran metodologis krusial bagi kosmologi presisi: bahaya emisi <em>foreground</em> debu terpolarisasi di Bima Sakti, pentingnya pengamatan multi-frekuensi lebar, serta ketangguhan mekanisme koreksi diri dalam sains (Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pemantau: $95\text{ GHz}$ (dominan sinkrotron/CMB), $150\text{ GHz}$ (puncak CMB), $220\text{–}353\text{ GHz}$ (dominan emisi debu termal).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan kebergantungan frekuensi radiasi benda hitam CMB ($\propto \text{konstan}$ dalam satuan $T_\text{CMB}$) vs debu termal ($\propto \nu^{\beta_d}$, $\beta_d \approx 1{,}5\text{–}1{,}6$). 2) Terapkan korelasi silang $150 \times 353\text{ GHz}$ untuk mengisolasi sinyal debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena intensitas debu terpolarisasi naik tajam dengan frekuensi ($\propto \nu^{1{,}5}$ di atas $150\text{ GHz}$), membandingkan peta $150\text{ GHz}$ dengan $353\text{ GHz}$ langsung mengungkapkan apakah kelebihan mode-B bersifat kosmologis atau galaktik. Latihan: Jika suatu sinyal mode-B memiliki amplitudo sama di $95, 150,$ dan $220\text{ GHz}$ (dalam satuan suhu termodinamika $\mu\text{K}_\text{CMB}$), sumber manakah yang paling konsisten? Jawaban: Sinyal CMB primordial (atau <em>lensing</em> CMB), bukan debu termal maupun sinkrotron.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pelajaran metodologi <em>foreground</em>; detail pemodelan <em>dust decorrelation</em> tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Memperkuat justifikasi desain pita multi-frekuensi pada LiteBIRD dan CMB-S4 di Bab 18D.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan Parameter Inflasi dengan Ketegangan Kosmologi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah perubahan <em>baseline</em> $\Lambda$CDM (seperti <em>Hubble tension</em>) menggeser batas $n_s$ dan $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa sensitivitas nilai $n_s$ dan $r$ terhadap perluasan model latar seperti $N_\text{eff}$, kelengkungan $\Omega_k$, atau energi gelap awal (<em>Early Dark Energy</em>).</p>
  <h4>Poin bahasan</h4><p>Mengapa meskipun model EDE yang dirancang meredakan ketegangan $H_0$ dapat sedikit menaikkan $n_s$ (bahkan mendekati $n_s \approx 0{,}98\text{–}1{,}0$ dalam beberapa varian), batas atas $r$ dari polarisasi mode-B skala besar sebagian besar tetap kokoh (Akrami et al. 2020; Ade et al. 2021).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator degenerasi: korelasi parsial $(n_s, N_\text{eff})$ dan $(n_s, \tau)$ dalam matriks kovarians Planck.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan ketidakpastian $n_s$ dalam $\Lambda$CDM standar ($\pm 0{,}0042$) dengan saat $N_\text{eff}$ dibebaskan ($\pm 0{,}008\text{–}0{,}010$). 2) Evaluasi mengapa batas mode-B ($r$) relatif kebal terhadap degenerasi latar tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Membebaskan $N_\text{eff}$ umumnya melonggarkan galat $n_s$ sekitar faktor $2$, namun batas $r \lt  0{,}036$ tetap berlaku karena amplitudo mode-B diukur langsung dari polarisasi curl pada $\ell \sim 30\text{–}200$. Latihan: Jika suatu model EDE menggeser nilai inferensi $n_s$ dari $0{,}965$ menjadi $0{,}985$, jenis model inflasi manakah yang justru kembali masuk kontur layak? Jawaban: Model dengan $n_s$ lebih tinggi seperti sebagian varian <em>large-field</em> atau <em>hybrid</em> yang sebelumnya tertekan di sisi kanan plot $(n_s, r)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara penuh penyebab maupun solusi ketegangan $H_0$ (dibahas tuntas pada Buku 34).</p>
  <h4>Keterkaitan</h4><p>Menutup audit data masa kini dan mengarah ke alternatif non-inflasi serta misi masa depan di Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Alternatif Inflasi (Ekpirotik dan Bounce) dan Misi Masa Depan (LiteBIRD, CMB-S4)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan perbandingan objektif antara paradigma inflasi dan alternatif utamanya (alam semesta ekpirotik dan <em>bouncing</em>), kemudian merangkum peta jalan observasional generasi berikutnya—LiteBIRD, CMB-S4, serta survei LSS—yang akan menentukan nasib model-model primordial dalam dua dekade mendatang.</p>
  <details>
  <summary><h3>A. Alam Semesta Ekpirotik (Khoury et al. 2001): Kontraksi Lambat sebagai Solusi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan skenario kolisi <em>brane</em> yang mengatasi masalah horizon dan kerataan tanpa inflasi eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme fase kontraksi ultra-lambat dengan $w \gg 1$ (ekpirosis) sebagai alternatif untuk meratakan kelengkungan dan memperluas kausalitas sebelum <em>bounce</em>.</p>
  <h4>Poin bahasan</h4><p>Perbedaan fisik mendasar: inflasi memiliki $\ddot{a} \gt  0, w \lt  -1/3$, sedangkan ekpirosis memiliki $\dot{a} \lt  0, w \gg 1$; keberhasilan ekpirotik memecahkan masalah horizon dan kerataan secara klasik, tetapi tantangan besar tetap ada pada fisika transisi <em>bounce</em> melewati singularitas (Khoury et al. 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi penyusutan jari-jari Hubble komoving $|aH|^{-1}$ saat kontraksi: $w \gt  1/3$ (umumnya $w \gg 1$, misal $w \sim 10\text{–}100$); parameter $\epsilon = \frac{3}{2}(1 + w) \gg 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan hubungan $|aH|^{-1} \propto a^{(1+3w)/2}$. 2) Ketika $a$ menyusut (kontraksi) dan $w \gt  -1/3$, $|aH|^{-1}$ mengecil. 3) Agar kurvatur $|\Omega - 1| \propto a^{1+3w}$ juga tertekan saat $a \to 0$ (dan menaklukkan anisotropi BKL $\propto a^{-6}$), disyaratkan $w \gt  1$ (sehingga $\epsilon \gt  3$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $w = 10$, densitas energi medan ekpirotik tumbuh sebagai $\rho_\text{ekp} \propto a^{-3(1+10)} = a^{-33}$, jauh mengalahkan pertumbuhan anisotropi BKL ($\propto a^{-6}$) dan kerapatan kurvatur ($\propto a^{-2}$). Latihan: Untuk $w = 5$, hitung eksponen pertumbuhan $\rho_\text{ekp} \propto a^{-n}$ dan apakah sudah cukup menekan anisotropi BKL? Jawaban: $n = 3(1 + 5) = 18 \gt  6$, sehingga sudah cukup menekan anisotropi BKL.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau mekanisme kosmologis efektif; teori dawai M-theory 11-dimensi dan <em>no-go theorem</em> supergravitasi tidak diperluas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan langsung prediksi gelombang gravitasi ekpirotik vs inflasi pada Bab 18B.</p>
  </details>
  <details>
  <summary><h3>B. Sidik Jari Pembeda Ekpirotik: Spektrum Tensor Biru dan Amplitudo Sangat Lemah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ketiadaan deteksi $r$ pada misi masa depan lebih mendukung kelas <em>ekpirotik</em> daripada <em>large-field inflation</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan prediksi spektrum tensor ekpirotik ($n_t \approx +2$, sangat <em>blue-tilted</em> namun sangat lemah di skala CMB) terhadap inflasi <em>slow-roll</em> ($n_t = -r/8 \lt  0$).</p>
  <h4>Poin bahasan</h4><p>Mengapa pada ekpirotik standar, gelombang gravitasi skala CMB memiliki $r \ll 10^{-20}$ sehingga mustahil terdeteksi oleh eksperimen mode-B mana pun; peran krusial <em>bounce</em> dan <em>non-Gaussianitas</em> pada skenario <em>new ekpyrotic</em> (Khoury et al. 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum tensor ekpirotik klasik: $\mathcal{P}_t(k) \propto k^2$ ($n_t \approx +2$); amplitudo skala CMB tak teramati ($r \ll 10^{-10}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan tanda $n_t$: negatif pada inflasi <em>slow-roll</em>, sangat positif ($+2$) pada ekpirotik. 2) Evaluasi penurunan daya dari skala tinggi ($k_\text{bounce}$) ke skala CMB ($k_*$): $(k_*/k_\text{bounce})^2 \ll 1$. 3) Simpulkan nilai falsifikasi eksperimen mode-B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika skala CMB berjarak $10^{-20}$ kali bilangan gelombang saat akhir fase ekpirotik, maka penekanan amplitudo tensor adalah $(10^{-20})^2 = 10^{-40}$. Latihan: Seandainya misi LiteBIRD kelak mendeteksi secara meyakinkan polarisasi mode-B primordial dengan $r = 0{,}004$ ($\gt 4\sigma$), apa implikasinya terhadap model ekpirotik standar? Jawaban: Model ekpirotik standar langsung gugur secara tegas karena memprediksi $r$ jauh di bawah $10^{-10}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau ekpirotik standar; varian <em>matter bounce</em> dan <em>string gas cosmology</em> diringkas pada Bab 18C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kriteria falsifikasi Bab 9E dan Bab 16E dengan target misi masa depan di Bab 18D.</p>
  </details>
  <details>
  <summary><h3>C. Kosmologi Memantul (Matter Bounce) dan String Gas Cosmology</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi lanskap alternatif inflasi agar pembaca memahami variasi paradigma non-inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara ringkas mekanisme pembangkitan spektrum hampir invarian skala pada <em>matter bounce</em> (kontraksi dengan $w = 0$) dan <em>string gas cosmology</em>.</p>
  <h4>Poin bahasan</h4><p>Kelebihan <em>matter bounce</em> (spektrum skalar dan tensor datar secara alami) beserta kelemahannya (instabilitas anisotropi BKL dan prediksi $r$ serta $f_\text{NL}$ yang umumnya terlalu besar dibanding batas Planck/BK18); status <em>string gas</em> yang memprediksi $n_t \gt  0$ ringan (Khoury et al. 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat fase kontraksi <em>matter bounce</em>: $w = 0$, $\rho_m \propto a^{-3}$ vs anisotropi $\rho_\text{aniso} \propto a^{-6}$; prediksi <em>string gas</em>: $n_s \lt  1$ dan $n_t \gt  0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan laju pertumbuhan materi ($\propto a^{-3}$) terhadap anisotropi shear ($\propto a^{-6}$) saat $a$ menyusut. 2) Identifikasi instabilitas Belinski–Khalatnikov–Lifshitz (BKL). 3) Bandingkan tiga paradigma (inflasi, ekpirotik, <em>matter bounce</em>) pada tabel kriteria.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $a$ menyusut faktor $10$ dalam <em>matter bounce</em>, densitas anisotropi meningkat $10^6$ kali sedangkan materi hanya $10^3$ kali, sehingga anisotropi segera mendominasi ruang-waktu kecuali ada mekanisme khusus. Latihan: Mengapa kombinasi pengamatan $(n_s, r, n_t)$ pada prinsipnya mampu membedakan inflasi, ekpirotik, dan <em>string gas</em>? Jawaban: Inflasi <em>large-field</em> ($n_s\lt 1, r\gt 0, n_t\lt 0$), ekpirotik ($r \approx 0, n_t \approx +2$), <em>string gas</em> ($n_s\lt 1, n_t\gt 0$).</p>
  <h4>Batas Cakupan</h4><p>Ringkasan komparatif konseptual; tidak membahas formulasi loop quantum cosmology (LQC) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memberikan konteks pembanding yang adil sebelum meninjau instrumen masa depan (Bab 18D).</p>
  </details>
  <details>
  <summary><h3>D. Misi Masa Depan: Satelit LiteBIRD dan Observatorium Darat CMB-S4</h3></summary>
  <p><strong>Catatan:</strong> Memetakan eksperimen polarisasi CMB generasi 2030-an yang dirancang mengejar target $\sigma(r) \sim 10^{-3}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan strategi komplementer antara satelit ruang angkasa LiteBIRD (seluruh langit, skala sangat besar $\ell \sim 2\text{–}200$, bebas atmosfer) dan observatorium darat CMB-S4 (resolusi tinggi, <em>delensing</em> optimal di $\ell \sim 50\text{–}3000$).</p>
  <h4>Poin bahasan</h4><p>Target resmi keberhasilan penuh LiteBIRD (peluncuran sekitar FY 2032 oleh JAXA): mencapai ketidakpastian total $\delta r \lt  0{,}001$ (termasuk galat sistematik dan <em>foreground</em>) pada model $r = 0$; sinergi dengan <em>delensing</em> darat (Abazajian et al. 2016; Allys et al. 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Target presisi: LiteBIRD $\delta r \lt  0{,}001$ (cakupan $15$ pita frekuensi $34\text{–}448\text{ GHz}$); CMB-S4 menargetkan deteksi $r \gtrsim 0{,}003$ pada $5\sigma$ atau batas atas $r \lt  0{,}001$ ($95\%$ CL).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan puncak reionisasi ($\ell \sim 5\text{–}10$, hanya dapat diukur dari ruang angkasa) terhadap puncak rekombinasi ($\ell \sim 80$). 2) Hitung signifikansi deteksi model Starobinsky ($r = 0{,}0037$) jika $\delta r = 0{,}0008$. 3) Amati batas bawah model <em>large-field</em> ($r \gtrsim 0{,}001$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila $\delta r = 0{,}0008$ tercapai dan alam semesta benar mengikuti Starobinsky $R^2$ pada $N_* = 55$ ($r = 0{,}00397$), maka deteksi gelombang gravitasi primordial akan mencapai signifikansi $0{,}00397/0{,}0008 \approx 5{,}0\sigma$. Latihan: Jika LiteBIRD tidak melihat sinyal pada tingkat $\delta r = 0{,}001$ sehingga menetapkan batas atas $r \lt  0{,}002$ ($95\%$ CL), berapa batas atas skala energi inflasi $V_*^{1/4}$ yang baru (gunakan $1{,}06\times 10^{16}\text{ GeV}$ pada $r = 0{,}01$)? Jawaban: $1{,}06\times 10^{16} \times (0{,}2)^{1/4} \approx 7{,}09\times 10^{15}\text{ GeV}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan tujuan sains dan sensitivitas target $r$; tidak membahas desain kriogenik detektor secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan titik temu akhir antara seluruh prediksi Bab 6, 10, 13, dan 17 dengan eksperimen nyata.</p>
  </details>
  <details>
  <summary><h3>E. Sinergi Multi-Probe (CMB, LSS, 21 cm) dan Kesimpulan Akhir Buku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum gambaran besar bahwa pencarian fisika era $10^{-36}$ detik membutuhkan gabungan berbagai jendela observasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan peran survei CMB polarisasi ($r, n_s$), survei struktur skala besar 3D ($f_\text{NL}^\text{loc} \sim 1, \alpha_s$), dan potensi masa depan tomografi 21 cm dalam menguji fisika energi tinggi.</p>
  <h4>Poin bahasan</h4><p>Mengapa pencapaian target gabungan ($\sigma(r) \sim 10^{-3}$ dan $\sigma(f_\text{NL}^\text{loc}) \sim 1$) akan membawa kita melewati ambang bersejarah: menguji kelas model <em>Starobinsky/Higgs/α-attractor</em> serta teorema Maldacena secara definitif (Abazajian et al. 2016; Akrami et al. 2019; Allys et al. 2023).</p>
  <h4>Definisi &amp; notasi</h4><p>Tolok ukur masa depan gabungan: $\sigma(r) \sim 10^{-3}$, $\sigma(n_s) \sim 0{,}002$, $\sigma(f_\text{NL}^\text{loc}) \sim 1$, $\sigma(\alpha_s) \sim 0{,}002$.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Petakan setiap instrumen masa depan ke parameter inflasi sasarannya. 2) Rumuskan tiga skenario hasil abad ke-21 (deteksi $r \sim 0{,}004$, deteksi $|f_\text{NL}^\text{loc}| \gtrsim 1$, atau hasil nol pada keduanya). 3) Tutup benang merah menuju Buku 37 (BBN).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kombinasi $\sigma(r) = 0{,}001$ dan $\sigma(f_\text{NL}^\text{loc}) = 1$ menciptakan uji silang dua dimensi yang mampu memisahkan inflasi <em>plateau</em> medan tunggal, <em>curvaton</em>/multi-medan, dan ekpirotik. Latihan: Apabila dalam 15 tahun mendatang diperoleh batas $r \lt  0{,}002$ dan $f_\text{NL}^\text{loc} = 0{,}1 \pm 1{,}0$, kesimpulan paling jujur apa yang dapat ditarik? Jawaban: Inflasi <em>large-field</em> ($r \gtrsim 0{,}002$, termasuk Starobinsky/Higgs klasik $\alpha = 1$) tersingkir, sedangkan inflasi <em>small-field</em>/$\alpha$-attractor dengan $\alpha \ll 1$ dan alternatif ekpirotik tetap terbuka.</p>
  <h4>Batas Cakupan</h4><p>Penutup sintesis seluruh Buku 36; melanjutkan kronologi semesta awal langsung ke reaksi nuklir BBN pada Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 36 secara utuh dan menghubungkan kembali ke seri rumpun Kosmologi (Buku 33, 34, 35, dan 37).</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Starobinsky, A. A. (1980). A new type of isotropic cosmological models without singularity. <em>Physics Letters B</em>, 91(1), 99–102. doi:10.1016/0370-2693(80)90670-X.</li>
<li>Guth, A. H. (1981). The inflationary universe: A possible solution to the horizon and flatness problems. <em>Physical Review D</em>, 23(2), 347–356. doi:10.1103/PhysRevD.23.347.</li>
<li>Mukhanov, V. F., &amp; Chibisov, G. V. (1981). Quantum fluctuations and a nonsingular universe. <em>JETP Letters</em>, 33(10), 532–535 (Pis'ma Zh. Eksp. Teor. Fiz. 33, 549–553).</li>
<li>Linde, A. D. (1982). A new inflationary universe scenario: A possible solution of the horizon, flatness, homogeneity, isotropy and primordial monopole problems. <em>Physics Letters B</em>, 108(6), 389–393. doi:10.1016/0370-2693(82)91219-9.</li>
<li>Albrecht, A., &amp; Steinhardt, P. J. (1982). Cosmology for grand unified theories with radiatively induced symmetry breaking. <em>Physical Review Letters</em>, 48(17), 1220–1223. doi:10.1103/PhysRevLett.48.1220.</li>
<li>Kofman, L., Linde, A., &amp; Starobinsky, A. A. (1994). Reheating after inflation. <em>Physical Review Letters</em>, 73(24), 3195–3198. doi:10.1103/PhysRevLett.73.3195 (arXiv:hep-th/9405187).</li>
<li>Lyth, D. H. (1997). What would we learn by detecting a gravitational wave signal in the cosmic microwave background anisotropy? <em>Physical Review Letters</em>, 78(10), 1861–1863. doi:10.1103/PhysRevLett.78.1861 (arXiv:hep-ph/9606387).</li>
<li>Khoury, J., Ovrut, B. A., Steinhardt, P. J., &amp; Turok, N. (2001). The ekpyrotic universe: Colliding branes and the origin of the hot big bang. <em>Physical Review D</em>, 64, 123522. doi:10.1103/PhysRevD.64.123522 (arXiv:hep-th/0103239).</li>
<li>Bezrukov, F., &amp; Shaposhnikov, M. (2008). The Standard Model Higgs boson as the inflaton. <em>Physics Letters B</em>, 659, 703–706.</li>
<li>Baumann, D. (2009). <em>TASI Lectures on Inflation</em>. arXiv:0907.5424.</li>
<li>Abazajian, K. N., et al. (CMB-S4 Collaboration) (2016). <em>CMB-S4 Science Book, First Edition</em>. arXiv:1610.02743.</li>
<li>Akrami, Y., et al. (Planck Collaboration) (2019). Planck 2018 results. IX. Constraints on primordial non-Gaussianity. arXiv:1905.05697.</li>
<li>Akrami, Y., et al. (Planck Collaboration) (2020). Planck 2018 results. X. Constraints on inflation. <em>Astronomy &amp; Astrophysics</em>, 641, A10. doi:10.1051/0004-6361/201833887 (arXiv:1807.06211).</li>
<li>Ade, P. A. R., et al. (BICEP/Keck Collaboration) (2021). Improved constraints on primordial gravitational waves using Planck, WMAP, and BICEP/Keck observations through the 2018 observing season. <em>Physical Review Letters</em>, 127(15), 151301. doi:10.1103/PhysRevLett.127.151301 (arXiv:2110.00483).</li>
<li>Allys, E., et al. (LiteBIRD Collaboration) (2023). Probing cosmic inflation with the LiteBIRD cosmic microwave background polarization survey. <em>Progress of Theoretical and Experimental Physics</em>, 2023(4), 042F01. doi:10.1093/ptep/ptac150 (arXiv:2202.02773).</li>
</ol>
