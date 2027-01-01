<h1>Phonon di Nanostruktur: Quantum Dots dan Nanowires</h1>

<p><strong>Bidang:</strong> 03. FISIKA &rsaquo; Fisika Zat Padat dan Material &rsaquo; Fonon dan Sifat Termal &rsaquo; <strong>Buku 15</strong></p>
<p><strong>Batas Cakupan:</strong> Efek ukuran (<em>size effect</em>) pada sifat termal; kurungan fonon (<em>phonon confinement</em>) pada titik kuantum dan kawat nano; hamburan batas (<em>boundary scattering</em>) dan resistansi antarmuka Kapitza; serta aplikasi manajemen termal pada chip semikonduktor. <strong>TIDAK</strong> membahas fonon pada grafena lebih lanjut (berada pada cabang Nanosains dan Nanomaterial).</p>
<p><strong>Struktur:</strong> 20 bab, 104 subbab (variasi 5–6 subbab per bab). Seluruh angka contoh diverifikasi dengan Python dan dirujuk ke sumber primer otoritatif pada Daftar Pustaka.</p>

<h2>Daftar Bab Buku 15</h2>

<details>
<summary><h2>Bab 1: Rezim Panjang Skala dan Efek Ukuran pada Transpor Fonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga skala panjang fundamental—panjang gelombang termal fonon $\lambda_{\text{th}}$, lintasan bebas rata-rata $\Lambda$, dan ukuran karakteristik struktur $L$—untuk menentukan kapan hukum Fourier runtuh.</p>
  <details>
  <summary><h3>A. Tiga skala panjang: $\lambda_{\text{th}}$, $\Lambda$, dan dimensi $L$</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi rezim difusif, balistik, dan koheren/kurungan berdasarkan perbandingan skala panjang fisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan rezim efek ukuran klasik (hamburan batas) dari efek ukuran kuantum (kurungan dispersi) pada nanostruktur (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Panjang gelombang termal dominan $\lambda_{\text{th}} = hv_s/(k_B T)$; lintasan bebas rata-rata $\Lambda$; ukuran karakteristik $L$ (diameter kawat nano atau titik kuantum).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{th}}$ (nm); $\Lambda$ (nm); $L$ (nm); $v_s$ (kecepatan bunyi rata-rata, m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lambda_{\text{th}} = h v_s / (k_B T)$ dan $\Lambda_{\text{abu-abu}} = 3\kappa/(C_V v_s)$. Jika $L \sim \Lambda \gg \lambda_{\text{th}}$, rezim klasik partikel berlaku; jika $L \sim \lambda_{\text{th}}$, efek gelombang dan kurungan kuantum muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silikon ($v_s = 6400\,\text{m/s}$), $\lambda_{\text{th}} = 1{,}02\,\text{nm}$ ($300\,\text{K}$), $6{,}14\,\text{nm}$ ($50\,\text{K}$), dan $30{,}72\,\text{nm}$ ($10\,\text{K}$). Sementara $\Lambda_{\text{abu-abu}} = 41{,}79\,\text{nm}$ di $300\,\text{K}$. Latihan: klasifikasikan rezim transpor pada kawat nano Si berdiameter $50\,\text{nm}$ di suhu $300\,\text{K}$ vs. $10\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model kecepatan bunyi isotropik tunggal; tidak membahas fonon pada lembaran grafena 2D.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta konseptual bagi Bab 2–4 (efek ukuran klasik) dan Bab 5–7 (kurungan kuantum).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan panjang gelombang termal $\lambda_{\text{th}}$ (~1 nm) dengan lintasan bebas rata-rata $\Lambda$ (~40–300 nm) pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan Knudsen fonon dan batas keruntuhan hukum Fourier</h3></summary>
  <p><strong>Catatan:</strong> Kriteria kuantitatif $\text{Kn} = \Lambda/L$ untuk menilai keabsahan persamaan difusi panas Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bilangan Knudsen dan menentukan kapan transportasi berubah dari difusif ke balistik (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{Kn} = \Lambda/L$; rezim difusif ($\text{Kn} \ll 1$), transisi ($\text{Kn} \sim 1$), dan balistik ($\text{Kn} \gg 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Kn} = \Lambda/L$ (nir-dimensi); $q'' = -\kappa \nabla T$ (hukum Fourier).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\text{Kn}$ menggunakan nilai $\Lambda$ spektral atau abu-abu terhadap ukuran $L$. Jika $\text{Kn} \ge 0{,}1$, hukum Fourier lokal mulai melebih-lebihkan laju perpindahan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\Lambda_{\text{abu-abu}} = 41{,}79\,\text{nm}$ pada Si ($300\,\text{K}$), kawat nano berdiameter $d = 20, 50, 100, 1000\,\text{nm}$ memiliki $\text{Kn} = 2{,}09; 0{,}84; 0{,}42; 0{,}04$. Latihan: tentukan diameter kritis ketika $\text{Kn} = 1{,}0$ pada $300\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup persamaan transpor Boltzmann penuh (dibahas pada Bab 3).</p>
  <h4>Keterkaitan</h4><p>Dasar penentuan model konduktivitas termal efektif pada Bab 2 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum Fourier curah secara buta pada transistor sub-20 nm tanpa memasukkan koreksi Knudsen atau hamburan batas.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum lintasan bebas rata-rata lebar pada kristal semikonduktor</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pendekatan $\Lambda$ abu-abu (tunggal) sering terlalu meremehkan efek ukuran di silikon suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep fungsi akumulasi konduktivitas termal $\kappa(\Lambda)$ dan perannya dalam nanostruktur (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Rentang $\Lambda$ di Si suhu ruang dari nanometer hingga beberapa mikrometer; kontribusi besar fonon akustik frekuensi rendah; perbedaan $\Lambda_{\text{abu-abu}}$ vs. $\Lambda_{\text{spektral}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{akum}}(\Lambda_0) = \int_0^{\Lambda_0} \kappa(\Lambda)\,d\Lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir penurunan konduktivitas pada dimensi $L$ dengan membandingkan $\Lambda$ tiap mode terhadap $L$, bukan hanya nilai rata-rata $41{,}79\,\text{nm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun $\Lambda_{\text{abu-abu}} = 41{,}79\,\text{nm}$, sebagian besar panas di Si $300\,\text{K}$ dibawa oleh fonon ber-$\Lambda$ antara $100\,\text{nm}$ hingga $10\,\mu\text{m}$, sehingga struktur $100\,\text{nm}$ sudah memangkas $\kappa$ jauh lebih besar daripada prediksi model abu-abu ($70{,}5\%$). Latihan: mengapa perangkat Si tipis $1\,\mu\text{m}$ tetap mengalami pengurangan $\kappa$?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan spektral rinci berbasis DFT/BTE dirangkum secara konseptual (fokus buku pada nanostruktur).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih antara taksiran Matthiessen abu-abu (Bab 2.A) dan eksperimen kawat nano Si (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh fonon pembawa panas memiliki satu lintasan bebas tunggal sebesar $42\,\text{nm}$.</p>
  </details>
  <details>
  <summary><h3>D. Taksonomi nanostruktur: titik kuantum (0D), kawat nano (1D), dan film tipis (2D)</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan derajat kebebasan kurungan dan rasio luas permukaan terhadap volume ($S/V$) antar-dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio $S/V$ untuk membandingkan dominasi hamburan permukaan pada struktur 0D, 1D, dan 2D (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Kurungan tiga arah (titik kuantum), dua arah (kawat nano), satu arah (film tipis); perbandingan $S/V = 6/d, 4/d, 2/d$.</p>
  <h4>Definisi &amp; notasi</h4><p>$S/V$ (rasio luas permukaan terhadap volume, $\text{nm}^{-1}$); $d$ (diameter atau ketebalan, nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $S/V$: bola (0D) $= 6/d$, silinder (1D) $= 4/d$, pelat (2D) $= 2/d$. Semakin besar $S/V$, semakin kuat peranan antarmuka dan kekasaran permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter $d = 20\,\text{nm}$, titik kuantum memiliki $S/V = 0{,}30\,\text{nm}^{-1}$, kawat nano $0{,}20\,\text{nm}^{-1}$, dan film tipis $0{,}10\,\text{nm}^{-1}$ (tiga kali lipat lebih rendah dari titik kuantum). Latihan: hitung fraksi atom permukaan jika tebal lapisan luar sekitar $0{,}5\,\text{nm}$ pada titik kuantum $d=5\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas topologi nanostruktur berpori tak beraturan atau karbon tabung nano/grafena.</p>
  <h4>Keterkaitan</h4><p>Menentukan struktur bab buku: titik kuantum (Bab 5–6), kawat nano (Bab 7–9), dan antarmuka/chip (Bab 11–16).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan penurunan konduktivitas termal film tipis tebal $d$ langsung terhadap kawat nano berdiameter $d$ tanpa mengoreksi geometri $S/V$.</p>
  </details>
  <details>
  <summary><h3>E. Definisi suhu non-ekuilibrium pada skala nanometer</h3></summary>
  <p><strong>Catatan:</strong> Kapan suhu lokal kehilangan makna termodinamika klasik di dalam piranti balistik atau hot-spot transistor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterbatasan konsep suhu efektif dan perlunya rapat energi fonon lokal (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Ekuilibrium termal lokal vs. distribusi okupansi non-Planck; suhu mode-spesifik ($T_{\text{optik}}$ vs. $T_{\text{akustik}}$); ketaksetimbangan elektron-fonon.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{eff}}$ (suhu efektif ekuivalen energi); $n_s(q,x,t)$ (okupansi fonon non-ekuilibrium).</p>
  <h4>Rumus &amp; prosedur</h4><p>Definisikan suhu efektif lokal dengan mencocokkan rapat energi lokal $u(x)$ terhadap integral Bose-Einstein kesetimbangan; pisahkan suhu cabang optik panas dari akustik dingin pada arus listrik tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kanal transistor Si nanometer, elektron panas melepaskan energi ke fonon optik (LO) terlebih dahulu sehingga suhu efektif optik dapat jauh melampaui suhu kisi akustik sebelum meluruh menjadi panas difusif. Latihan: sebutkan dua konsekuensi jika termokopel makroskopis diasumsikan membaca suhu fonon LO.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran termometri optik ultra-cepat tidak diuraikan penuh secara eksperimental.</p>
  <h4>Keterkaitan</h4><p>Penting bagi pemodelan titik panas (*hotspot*) manajemen termal chip pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan suhu rata-rata permukaan chip sebagai suhu maksimum lokal fonon optik di dekat saluran drain transistor.</p>
  </details>
  <details>
  <summary><h3>F. Uji dimensi dan taksiran cepat orde besaran transpor nano</h3></summary>
  <p><strong>Catatan:</strong> Membiasakan pemeriksaan konsistensi satuan SI dan batas asimtotik sebelum menjalankan simulasi numerik kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan verifikasi dimensi pada besaran kunci $\kappa, G_K, R_K, L_K$, dan $\text{Kn}$ (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Satuan $\kappa$ ($\text{W/(m\,K)}$), $G_K$ ($\text{W/(m}^2\text{K)}$), $R_K$ ($\text{m}^2\text{K/W}$), $L_K = \kappa R_K$ (m).</p>
  <h4>Definisi &amp; notasi</h4><p>$[\kappa R_K] = \frac{\text{W}}{\text{m}\cdot\text{K}}\cdot\frac{\text{m}^2\cdot\text{K}}{\text{W}} = \text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa satuan setiap ekspresi baru dan uji batas $L\to\infty$ (harus kembali ke nilai curah) serta batas $R_K\to 0$ (tidak ada lompatan suhu).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si/SiO$_2$, $\kappa=148\,\text{W/(m\,K)}$ dikalikan $R_K=1\times 10^{-8}\,\text{m}^2\text{K/W}$ menghasilkan tepat $1{,}48\times 10^{-6}\,\text{m} = 1{,}48\,\mu\text{m}$. Latihan: periksa dimensi besaran $C_V v_s \Lambda / 3$.</p>
  <h4>Batas Cakupan</h4><p>Metode heuristik pemeriksaan cepat; tidak menggantikan kalkulasi analitis eksak.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan konversi satuan nm vs. $\mu\text{m}$ vs. m di seluruh bab buku.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan $\text{cm}^2$ dan $\text{m}^2$ saat menghitung $R_K$ dari daya per luas hotspot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Teori Kinetik, Aturan Matthiessen, dan Batas Casimir</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan model analitis pertama untuk memprediksi penurunan konduktivitas termal akibat hamburan batas permukaan dari aturan Matthiessen hingga batas difus Casimir.</p>
  <details>
  <summary><h3>A. Pendekatan waktu relaksasi dan aturan Matthiessen efektif</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan laju hamburan curah (Umklapp, pengotor) dengan laju hamburan batas geometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lintasan bebas efektif $\Lambda_{\text{eff}}$ dan penurunan rasio $\kappa/\kappa_{\text{curah}}$ pada kawat nano (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Hamburan Umklapp ($\tau_U^{-1}$), pengotor isotop/cacat ($\tau_I^{-1}$), dan batas ($\tau_B^{-1} = v_s/L_B$); keabsahan aditivitas laju hamburan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{\Lambda_{\text{eff}}} = \frac{1}{\Lambda_{\text{curah}}} + \frac{1}{L_B}$; $\kappa_{\text{eff}} = \frac{1}{3}C_V v_s \Lambda_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\Lambda_{\text{curah}}$ dan panjang batas $L_B = d$ (difus penuh) ke aturan Matthiessen, lalu hitung $\kappa/\kappa_{\text{curah}} = \Lambda_{\text{eff}}/\Lambda_{\text{curah}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Si abu-abu ($\Lambda_{\text{curah}} = 41{,}79\,\text{nm}$, $\kappa_{\text{curah}} = 148\,\text{W/(m\,K)}$), model Matthiessen memberi $\Lambda_{\text{eff}} = 13{,}53\,\text{nm}$ ($47{,}9\,\text{W/(m\,K)}$) pada $d=20\,\text{nm}$, dan $29{,}47\,\text{nm}$ ($104{,}4\,\text{W/(m\,K)}$) pada $d=100\,\text{nm}$. Latihan: hitung $\kappa_{\text{abu-abu}}$ untuk $d = 50\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan Matthiessen gagal jika mekanisme hamburan saling berkorelasi kuat atau tidak isotropik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur sederhana sebelum model Callaway penuh (subbab D) dan BTE (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai konduktivitas atau lintasan bebas secara langsung alih-alih menjumlahkan kebalikannya (laju hamburan).</p>
  </details>
  <details>
  <summary><h3>B. Batas Casimir untuk hamburan batas difus penuh</h3></summary>
  <p><strong>Catatan:</strong> Dominasi geometri penampang pada suhu sangat rendah ketika hamburan Umklapp membeku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum skala Casimir $\kappa \propto T^3 d$ untuk memprediksi konduktivitas termal kawat nano suhu rendah (Li et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Hamburan difus penuh ($p=0$); faktor geometri Casimir $L_C = d$ (silinder) dan $1{,}12\,s$ (persegi sisi $s$); ketergantungan $T^3$ Debye.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_C(T) = \frac{1}{3} C_V(T) v_s L_C$; $L_C$ (panjang Casimir, nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu rendah ($T \ll \Theta_D$), substitusi $C_V \propto T^3$ dan $L_B = L_C$ ke persamaan kinetik sehingga $\kappa \propto T^3 d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen pada kawat nano Si tunggal berdiameter $115, 56,$ dan $37\,\text{nm}$ memperlihatkan penurunan puncak $\kappa$ yang dramatis dan pergeseran puncak dari $\sim 25\,\text{K}$ (curah) ke suhu di atas $100\,\text{K}$ karena batas Casimir menahan pertumbuhan $\Lambda$. Latihan: jelaskan mengapa kawat $22\,\text{nm}$ mulai menyimpang dari hukum $T^3$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada asumsi permukaan kasar sempurna sehingga fonon terpantul secara acak kosinus (Lambertian).</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan langsung terhadap hasil eksperimen Li et al. (2003) di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum skala Casimir $\kappa \propto d$ tetap berlaku pada kawat nano super-halus beratom tunggal dengan pantulan spekular kuat.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran puncak konduktivitas termal terhadap suhu</h3></summary>
  <p><strong>Catatan:</strong> Persaingan antara pertumbuhan populasi fonon ($C_V$) di sisi suhu rendah dan penguatan hamburan Umklapp di sisi suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa puncak $\kappa(T)$ berpindah ke suhu lebih tinggi saat ukuran struktur mengecil (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Dominasi $C_V \propto T^3$ vs. $\Lambda_U \propto e^{\Theta_D/(bT)}$; pergeseran suhu puncak $T_{\text{maks}}$; penurunan tinggi puncak beberapa orde besaran.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{maks}}$ (suhu ketika $\Lambda_U(T) \approx L_B$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kondisi perpotongan antara lintasan bebas Umklapp yang menurun eksponensial dan batas konstan $L_B$: makin kecil $L_B$, makin tinggi $T$ yang diperlukan agar $\Lambda_U$ menjadi lebih pendek dari $L_B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si curah, $\kappa$ memuncak di $\sim 25\,\text{K}$ ($&gt;3000\,\text{W/(m\,K)}$). Pada kawat nano Si $37\,\text{nm}$, puncak turun drastis di bawah $25\,\text{W/(m\,K)}$ dan bergeser ke suhu sekitar $150$–$200\,\text{K}$. Latihan: sketsakan perbandingan kualitatif kurva $\kappa(T)$ untuk $d=\infty$, $100\,\text{nm}$, dan $20\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pergeseran akibat perubahan spektrum dispersi akibat kurungan kuantum ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kinetik ke analisis kurva eksperimental Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahan menjadi lebih amorf hanya karena puncak $\kappa(T)$ rata dan bergeser ke suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Model Callaway dan pemisahan proses Normal vs. Umklapp</h3></summary>
  <p><strong>Catatan:</strong> Mengapa proses Normal ($N$) yang melestarikan momentum kristal tidak langsung menghasilkan hambatan termal kecuali dipasangkan dengan proses $U$ atau batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan formulasi integral Callaway untuk memasukkan koreksi aliran kolektif proses Normal pada kawat nano (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Suku utama $\kappa_1$ dan suku koreksi momentum $\kappa_2$; waktu relaksasi gabungan $\tau_C^{-1} = \tau_N^{-1} + \tau_U^{-1} + \tau_I^{-1} + \tau_B^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = \kappa_1 + \kappa_2$; $\tau_C$ (waktu relaksasi gabungan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan energi Debye dengan bobot $\tau_C$, lalu tambahkan suku koreksi $\kappa_2$ apabila laju hamburan Normal cukup besar (mis. kristal ultra-murni suhu rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silikon murni suhu rendah, pengabaian suku koreksi Callaway dapat menghasilkan deviasi perhitungan hingga puluhan persen; namun di nanostruktur kasar suhu ruang, $\tau_B^{-1}$ dan $\tau_U^{-1}$ mendominasi sehingga $\kappa_2$ kecil. Latihan: kapan proses Normal sendiri justru memperkuat efek aliran Poiseuille fonon?</p>
  <h4>Batas Cakupan</h4><p>Model Callaway mengasumsikan dispersi Debye isotropik tanpa cabang optik polar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi model Matthiessen sederhana pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan hamburan Normal sebagai mekanisme pembuangan momentum langsung setara dengan hamburan Umklapp.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi ukuran pada film tipis: kerangka Fuchs-Sondheimer</h3></summary>
  <p><strong>Catatan:</strong> Solusi analitis satu dimensi persamaan Boltzmann untuk transportasi sejajar bidang (in-plane) dan tegak lurus bidang (cross-plane).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan faktor reduksi konduktivitas sejajar bidang dan tegak lurus bidang pada lapisan film tipis nanometer (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Konduktivitas sejajar bidang (hamburan batas samping) vs. tegak lurus bidang (hamburan antarmuka atas/bawah dan hamburan balistik); parameter $\xi = h/\Lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\kappa_{\parallel}}{\kappa_{\text{curah}}} = 1 - \frac{3}{2\xi}\int_0^1 (\mu - \mu^3)(1 - e^{-\xi/\mu})\,d\mu$ (difus penuh $p=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio $\xi = h/\Lambda$ untuk menentukan apakah transportasi sejajar bidang lebih kuat daripada tegak lurus bidang pada film tipis silikon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film tipis Si di atas oksida (SOI) setebal $100\,\text{nm}$, nilai $\kappa_\parallel$ terukur sekitar $60$–$75\,\text{W/(m\,K)}$ (turun ~50% dari curah $148\,\text{W/(m\,K)}$), sedangkan $\kappa_\perp$ tereduksi lebih drastis akibat hambatan Kapitza di kedua antarmuka. Latihan: jelaskan mengapa reduksi $\kappa$ selalu bersifat anisotropik pada film tipis.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perambatan gelombang terpandu koheren pada superkisi periodik ultra-tipis.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemodelan penyebaran panas lateral pada chip SOI di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai skalar $\kappa$ isotropik untuk memodelkan pembuangan panas vertikal dan lateral pada lapisan semikonduktor ultra-tipis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Transpor Boltzmann (BTE) untuk Fonon Nanometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini melampaui aturan Matthiessen dengan merumuskan persamaan transpor Boltzmann (BTE) dalam pendekatan waktu relaksasi guna memodelkan perpindahan panas kuasi-balistik.</p>
  <details>
  <summary><h3>A. Persamaan transpor Boltzmann fonon dalam ruang fase</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan antara adveksi kelompok kecepatan $v_g$, ketergantungan posisi/waktu, dan suku tumbukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan BTE fonon dalam bentuk fungsi distribusi $f(x,k,t)$ maupun bentuk intensitas energi fonon $I_\omega$ (EPRT) (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>BTE keadaan tunak $v_g \cdot \nabla f = (f_0 - f)/\tau$; keserupaan matematis dengan persamaan perpindahan radiasi (EPRT).</p>
  <h4>Definisi &amp; notasi</h4><p>$f(r,q,s)$ (distribusi okupansi fonon); $v_g = \nabla_q \omega$ (kecepatan grup, m/s); $\tau$ (waktu relaksasi, s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah variabel dari distribusi $f$ ke deviasi energi $e_\omega = \hbar\omega (f - f_0)$ untuk memperoleh persamaan perpindahan intensitas radiatif fonon yang dapat diselesaikan secara numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kanal transistor sepanjang $30\,\text{nm}$, penyelesaian BTE mengungkapkan profil suhu melompat di dekat batas sumber/saluran (temperature jump) yang tidak mungkin diprediksi hukum difusi Fourier. Latihan: jelaskan analogi fisis antara foton dalam gas panas dan fonon balistik dalam silikon dingin.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek fase gelombang/interferensi koheren yang muncul jika $L \le \lambda_{\text{th}}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar simulasi kuasi-balistik chip (Bab 15) dan verifikasi terhadap model hibrida balistik-difusif (subbab B).</p>
  <h4>Kesalahan umum</h4><p>Mengira hukum Fourier tetap berlaku tepat pada jarak $&lt;\Lambda$ hanya karena profil suhu tampak mulus secara rata-rata.</p>
  </details>
  <details>
  <summary><h3>B. Konduktansi balistik Landauer dan hambatan kontak termal</h3></summary>
  <p><strong>Catatan:</strong> Batas atas perpindahan panas ketika tidak ada hamburan sama sekali di dalam nanostruktur ($\Lambda \gg L$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktansi termal balistik $G_{\text{bal}}$ dari jumlah kanal transmisi mode fonon $M(\omega)$ (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Kuantum konduktansi termal $g_0 = \pi^2 k_B^2 T / (3h)$; batas temperatur tinggi klasik; munculnya hambatan antarmuka bahkan pada kontak sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{\text{bal}}(T) = \frac{1}{2\pi}\int_0^\infty \hbar\omega M(\omega) \mathcal{T}(\omega) \frac{\partial n}{\partial T}\,d\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada batas suhu sangat rendah di mana hanya 4 cabang akustik ($M=4$) terisi dengan transmisi sempurna $\mathcal{T}=1$, kalikan $4 \times g_0$ untuk memperoleh konduktansi balistik total.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu $T = 1\,\text{K}$, satu kuantum konduktansi termal bernilai $g_0 = 9{,}456\times 10^{-13}\,\text{W/K}$, sehingga kawat nano 1D murni dengan 4 mode akustik memiliki $G = 4g_0 \approx 3{,}78\,\text{pW/K}$. Latihan: hitung $G_{\text{bal}}$ jika hanya satu mode akustik 1D yang lolos pada $T = 0{,}5\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Batas kuantum $4g_0$ diamati hanya pada suhu kriogenik ($\sim 1\,\text{K}$); di suhu ruang ratusan mode terisi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan BTE ke kajian kuantisasi fonon kawat nano ultra-tipis di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan resistansi termal mendekati nol saat panjang kawat nano diperpendek menuju nol, padahal hambatan kontak balistik tetap berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Rezim transpor kuasi-balistik dari titik panas (hotspot) nanometer</h3></summary>
  <p><strong>Catatan:</strong> Mengapa efisiensi pendinginan titik panas berdiameter lebih kecil dari $\Lambda$ jauh lebih buruk dibanding prediksi Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengurangan konduktivitas termal efektif di sekitar sumber panas berdiameter $d_h$ pada permukaan chip (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Efek supresi balistik lokal; ketidaksesuaian ukuran titik panas vs. $\Lambda$; peningkatan suhu puncak transistor melampaui model makroskopis.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{eff}}(d_h) / \kappa_{\text{curah}} \approx S(\text{Kn}_h)$ (fungsi penekanan balistik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan radius titik panas $r_h$ terhadap spektrum $\Lambda$ substrat; bila $r_h \ll \Lambda$, gunakan penyelesaian BTE atau koreksi hambatan penyebaran kuasi-balistik (ballistic spreading resistance).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada piranti daya GaN dan transistor Si FinFET, pemanasan terlokalisasi pada pita selebar $10$–$50\,\text{nm}$ memicu kenaikan suhu lokal 30–100% lebih tinggi daripada prediksi simulasi elemen hingga (FEM) Fourier biasa. Latihan: mengapa pelebaran konduktor panas (heat spreader) dari intan tetap mengalami hambatan balistik jika ukuran hotspot terlalu kecil?</p>
  <h4>Batas Cakupan</h4><p>Model numerik tiga dimensi penuh BTE dibahas hanya secara prinsip kerja.</p>
  <h4>Keterkaitan</h4><p>Langsung terhubung ke manajemen termal chip (Bab 15–16) dan karakterisasi TDTR/FDTR (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $\kappa_{\text{curah}}$ silikon $148\,\text{W/(m\,K)}$ dalam simulasi FEM termal untuk hotspot transistor selebar $20\,\text{nm}$.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi Monte Carlo BTE untuk geometri kompleks</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan stokastik pelacakan paket energi fonon melalui batas kasar, pori, dan sambungan kawat nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kerangka simulasi Monte Carlo fonon untuk memprediksi $\kappa$ pada geometri berpori atau bercabang (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Pencacahan paket energi fonon; sampling acak sudut hamburan batas (difus/spekular); evaluasi konvergensi statistik terhadap jumlah paket.</p>
  <h4>Definisi &amp; notasi</h4><p>Probabilitas hamburan $P_{\text{scat}} = 1 - \exp(-\Delta t/\tau)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangkitkan paket fonon dari batas panas, gerakkan sepanjang $v_g \Delta t$, uji probabilitas hamburan internal dan batas secara acak, lalu hitung fluks bersih dibagi beda suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode Monte Carlo mampu menangani kawat nano bergerigi atau membran berlubang (phononic mesh) yang sulit diselesaikan secara analitis dengan Fuchs-Sondheimer. Latihan: sebutkan satu keunggulan dan satu kelemahan utama Monte Carlo dibanding penyelesaian diskret ordinat BTE.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rincian algoritma paralelisasi GPU atau pustaka perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan komputasi antara BTE (Bab 3) dan desain rekayasa nanostruktur (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan statistik derau Monte Carlo pada langkah waktu terlalu pendek sehingga melaporkan osilasi numerik sebagai fitur fisis.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria validasi model BTE terhadap data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana menguji konsistensi prediksi BTE terhadap pengukuran $\kappa(T)$ dan profil TDTR tanpa overfitting parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter bebas minimal pada model BTE (kekasaran $\eta$ atau konstanta Umklapp) dan memvalidasinya di lintas diameter/suhu (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Uji prediktabilitas lintas ukuran (kalibrasi di satu diameter $d_1$, prediksi di $d_2, d_3$); sensitivitas terhadap pemotongan frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi relatif $|\kappa_{\text{BTE}} - \kappa_{\text{exp}}|/\kappa_{\text{exp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data $\kappa_{\text{curah}}(T)$ untuk mengunci parameter intrinsik ($U, I$), lalu kunci kekasaran permukaan $\eta$ dari pengukuran mikroskopi TEM agar model tidak memiliki parameter bebas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika parameter kekasaran $\eta$ diekstrak dari gambar HRTEM kawat nano Si, model BTE spektral berhasil mereproduksi penurunan $\kappa$ dari diameter $115\,\text{nm}$ ke $37\,\text{nm}$ secara konsisten. Latihan: mengapa mencocokkan $\kappa$ hanya pada satu suhu ($300\,\text{K}$) rawan menghasilkan parameter fitting tak unik?</p>
  <h4>Batas Cakupan</h4><p>Model BTE tidak menggantikan verifikasi eksperimental mikro-jembatan atau TDTR.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori klasik BTE sebelum beralih ke fisika kekasaran permukaan (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Mengubah-ubah nilai parameter kekasaran dan kecepatan bunyi secara bebas pada tiap diameter berbeda demi mengejar kecocokan visual kurva.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hamburan Batas Permukaan dan Parameter Spekularitas Ziman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah interaksi fonon terhadap permukaan kasar, lapisan oksida alami, dan ketidakaturan antarmuka melalui parameter spekularitas Ziman $p(\lambda, \eta)$.</p>
  <details>
  <summary><h3>A. Rumus spekularitas Ziman dan ketergantungan panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Mengapa permukaan yang tampak halus bagi fonon frekuensi rendah (panjang gelombang panjang) tampak kasar bagi fonon frekuensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung parameter spekularitas $p$ sebagai fungsi kekasaran rms $\eta$ dan panjang gelombang fonon $\lambda$ (Chen, 2005; Ziman)</p>
  <h4>Poin bahasan</h4><p>Pantulan spekular ($p=1$, melestarikan momentum sejajar) vs. difus ($p=0$, mengacak arah); ketergantungan kuat pada rasio $\eta/\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p(\lambda, \eta) = \exp\left(-\frac{16\pi^2 \eta^2}{\lambda^2}\right)$ (untuk datang normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $p$ untuk beberapa nilai kekasaran $\eta$ dan panjang gelombang $\lambda$ yang relevan dengan suhu operasi sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\eta = 0{,}5\,\text{nm}$, fonon ber-$\lambda = 10\,\text{nm}$ (suhu rendah) masih cukup spekular ($p = 0{,}6738$), tetapi fonon $\lambda = 5\,\text{nm}$ turun ke $p = 0{,}2062$. Pada $\eta = 1{,}0\,\text{nm}$ dan $\lambda = 5\,\text{nm}$, hamburan nyaris difus penuh ($p = 0{,}0018$). Latihan: hitung $p$ untuk $\eta = 2{,}0\,\text{nm}$ dan $\lambda = 10\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus Ziman mengasumsikan tinggi kekasaran terdistribusi Gaussian tanpa korelasi panjang lateral spesifik.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar faktor pengali batas efektif di subbab B dan penjelasan eksperimen kawat nano kasar di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai konstanta $p$ independen suhu dan frekuensi padahal fonon energi tinggi selalu jauh lebih mudah terhambur difus.</p>
  </details>
  <details>
  <summary><h3>B. Panjang batas efektif $L_B = d(1+p)/(1-p)$</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pantulan spekular sebagian memperpanjang lintasan bebas rata-rata batas melampaui diameter kawat nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kenaikan drastis $L_B$ ketika permukaan dipoles menjadi atomik halus ($p \to 1$) (Hochbaum et al., 2008).</p>
  <h4>Poin bahasan</h4><p>Limit difus penuh ($p=0 \Rightarrow L_B = d$); amplifikasi $(1+p)/(1-p)$ saat $p$ mendekati $1$; batas kegagalan model ketika $p=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_B = d \frac{1+p}{1-p}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $p$ hasil rumus Ziman ke persamaan $L_B$, lalu masukkan ke aturan Matthiessen untuk mengevaluasi kenaikan $\kappa$ pada suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p=0$, diperoleh $L_B/d = 1{,}00$; untuk $p=0{,}5$, naik menjadi $L_B/d = 3{,}00$; dan untuk $p=0{,}8$, melonjak menjadi $L_B/d = 9{,}00$. Ini menjelaskan mengapa kawat nano berpermukaan halus sangat peka terhadap sedikit oksidasi atau kekasaran. Latihan: berapa nilai $p$ yang dibutuhkan agar $L_B = 5d$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek hamburan balik (backscattering) melebihi batas difus yang dijumpai pada kawat nano sangat kasar ($L_B \lt d$).</p>
  <h4>Keterkaitan</h4><p>Menerapkan subbab A ke dalam konduktivitas termal kawat nano.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim batas Casimir $L_B = d$ adalah batas bawah mutlak yang tidak mungkin ditembus oleh kekasaran permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Melampaui batas Casimir: kekasaran multi-skala dan hamburan balik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kawat nano silikon kasar hasil etsa kimia (EE-SiNW) mampu mencapai $\kappa$ 5–8 kali lebih rendah daripada prediksi batas difus Casimir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme panjang korelasi kekasaran dan *backscattering* fonon pada permukaan bergerigi (Hochbaum et al., 2008)</p>
  <h4>Poin bahasan</h4><p>Struktur permukaan bergelombang skala 1–5 nm; perangkap rongga akustik lokal; penurunan $\kappa$ hingga $\sim 1{,}6\,\text{W/(m\,K)}$ (mendekati batas amorf $\text{SiO}_2$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{EE}} \approx 1{,}6\,\text{W/(m\,K)}$ untuk kawat nano Si kasar berdiameter $\sim 50\,\text{nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $\kappa$ eksperimen terhadap batas Casimir $p=0$ pada diameter yang sama; defisit di bawah batas Casimir mengindikasikan hamburan balik koheren atau perubahan dispersi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat nano Si hasil etsa kimia (Hochbaum et al., 2008) berdiameter $\sim 50\,\text{nm}$ memangkas $\kappa$ sekitar 100 kali lipat dari Si curah ($148\,\text{W/(m\,K)}$) sementara koefisien Seebeck dan resistivitas listriknya tetap mendekati curah terdoping. Latihan: sebutkan mengapa kekasaran permukaan $3\,\text{nm}$ lebih mengganggu fonon termal daripada pembawa muatan listrik.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme mikroskopik pasti (koheren vs. geometris *backscattering*) masih menjadi objek penelitian aktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi studi kasus unggulan aplikasi termoelektrik di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan $\kappa$ hingga $1{,}6\,\text{W/(m\,K)}$ terjadi semata-mata karena diameter rata-rata kawat lebih kecil daripada kawat VLS halus.</p>
  </details>
  <details>
  <summary><h3>D. Peran lapisan oksida alami amorf (native oxide) di permukaan</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana selubung tipis $\text{SiO}_2$ amorf setebal 1–3 nm memengaruhi hamburan batas dan sifat akustik kawat nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek ketidakcocokan akustik dan redaman permukaan oleh lapisan oksida alami (Li et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Lapisan amorf permukaan ($\kappa \approx 1{,}4\,\text{W/(m\,K)}$); penghapusan spekularitas oleh antarmuka tak beraturan Si/$\text{SiO}_2$; pergeseran luas penampang efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{eff}} = \frac{\pi}{4} d_{\text{inti}}^2$ (koreksi penampang konduktif kristal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur ketebalan lapisan oksida via TEM, lalu hitung kontribusi konduktansi paralel inti kristal vs. selubung amorf: $G_{\text{tot}} = (\kappa_{\text{inti}} A_{\text{inti}} + \kappa_{\text{oks}} A_{\text{oks}})/L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kawat nano Si berdiameter total $20\,\text{nm}$ memiliki oksida alami setebal $2\,\text{nm}$, diameter inti kristalnya tinggal $16\,\text{nm}$ (luas inti hanya $64\%$ dari luas total!). Latihan: hitung fraksi kesalahan penentuan $\kappa$ jika lapisan oksida tidak dikurangkan dari diameter TEM.</p>
  <h4>Batas Cakupan</h4><p>Reaktivitas kimia permukaan dan pasivasi berbasis hidrogen tidak dibahas secara kimiawi.</p>
  <h4>Keterkaitan</h4><p>Krusial untuk akurasi metrologi eksperimental pada Bab 8 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diameter luar total SEM (termasuk lapisan oksida amorf) dalam menghitung luas penampang konduksi termal kristal silikon.</p>
  </details>
  <details>
  <summary><h3>E. Rekayasa kekasaran dan karakterisasi mikrostruktur HRTEM</h3></summary>
  <p><strong>Catatan:</strong> Korelasi kuantitatif antara parameter kekasaran yang terukur pada gambar HRTEM ($\eta, L_c$) dengan data transpor termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak spektrum daya kekasaran permukaan untuk menjadi masukan model hamburan fonon (Hochbaum et al., 2008).</p>
  <h4>Poin bahasan</h4><p>Simpangan baku tinggi $\eta$; panjang korelasi lateral $L_c$; perbedaan profil sinusoidal periodik vs. acak fraktal.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi autokorelasi tinggi $C(x) = \eta^2 e^{-x^2/L_c^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil profil tepi kawat nano dari citra HRTEM beresolusi tinggi, kurangi garis tren lurus, hitung simpangan baku $\eta$ dan panjang korelasi $L_c$ untuk perbandingan lintas sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan VLS umumnya memiliki $\eta \lt 0{,}5\,\text{nm}$, sedangkan proses etsa basah menghasilkan $\eta \sim 1$–$3\,\text{nm}$ dengan modulasi tinggi tajam di sepanjang sumbu kawat. Latihan: mengapa dua permukaan dengan $\eta$ sama tetapi $L_c$ berbeda menghasilkan laju hamburan fonon berbeda?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur operasi teknis mikroskop elektron transmisi (TEM).</p>
  <h4>Keterkaitan</h4><p>Menutup blok hamburan batas klasik sebelum memasuki fisika kurungan kuantum titik kuantum (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan klaim kualitatif 'permukaan halus/kasar' dari gambar SEM resolusi rendah tanpa verifikasi HRTEM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kurungan Fonon pada Titik Kuantum (0D) dan Nanokristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka blok fisika gelombang kuantum dengan membahas diskretisasi mode akustik (mode Lamb) serta pelebaran dan pergeseran asimetris mode optik akibat kurungan ruang pada titik kuantum.</p>
  <details>
  <summary><h3>A. Diskretisasi mode akustik bola: model elastik Lamb</h3></summary>
  <p><strong>Catatan:</strong> Solusi persamaan elastodinamika Navier pada bola homogen bebas tegangan yang menghasilkan mode sferoidal dan torsional diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami ketergantungan skala frekuensi $1/d$ untuk mode akustik terkurung pada nanopartikel dan titik kuantum (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Mode sferoidal ($S_{lm}$, termasuk mode pernapasan radial $l=0$) dan mode torsional ($T_{lm}$); penskalaan $\omega \propto v_s/d$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_{\text{Lamb}} = \frac{2\pi \xi_{l,n} v_s}{d}$ (dengan $\xi_{l,n}$ akar persamaan transendental Lamb).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi nilai eigen terendah (mis. mode bernapas $l=0, n=0$) yang frekuensinya berbanding terbalik terhadap diameter bola $d$, lalu ukur melalui Raman frekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nanopartikel semikonduktor (mis. CdSe atau Si) berdiameter $d = 3$–$10\,\text{nm}$, mode akustik terkurung muncul pada rentang beberapa hingga puluhan $\text{cm}^{-1}$ dan bergeser ke frekuensi lebih tinggi seiring mengecilnya ukuran. Latihan: jika diameter titik kuantum diperkecil dari $6\,\text{nm}$ ke $3\,\text{nm}$, berapa kali lipat kenaikan frekuensi mode pernapasan radial?</p>
  <h4>Batas Cakupan</h4><p>Asumsi batas bebas tegangan berbeda dengan titik kuantum yang tertanam kaku di matriks kaca/polimer.</p>
  <h4>Keterkaitan</h4><p>Berbeda dengan mode akustik curah kontinu, menjadi dasar spektroskopi ukuran titik kuantum di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi getaran akustik paling rendah pada titik kuantum bernilai nol sebagaimana cabang $\omega(q=0)=0$ pada kristal tak terhingga.</p>
  </details>
  <details>
  <summary><h3>B. Model kurungan fonon optik Richter-Campbell-Fauchet (RCF)</h3></summary>
  <p><strong>Catatan:</strong> Pelanggaran aturan seleksi $q \approx 0$ pada hamburan Raman akibat pelokalan fungsi gelombang fonon oleh batas nanokristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran merah dan pelebaran asimetris puncak optik Raman untuk menaksir ukuran nanokristal Si (Richter et al., 1981)</p>
  <h4>Poin bahasan</h4><p>Fungsi pelokalan Gaussian $W(r,d) = \exp(-8\pi^2 r^2/d^2)$; integrasi atas dispersi fonon $\omega(q)$ di sekitar $\Gamma$; rumus empiris pergeseran $\Delta\tilde{\nu}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\tilde{\nu}(d) = -A\left(\frac{a}{d}\right)^\gamma$; untuk Si ($a=0{,}543\,\text{nm}$): $A=47{,}41\,\text{cm}^{-1}$, $\gamma=1{,}44$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung integral profil RCF $I(\omega) \propto \int \frac{|C(0,q)|^2}{[\omega-\omega(q)]^2 + (\Gamma_0/2)^2}\,d^3q$ atau gunakan aproksimasi pangkat $\Delta\tilde{\nu}$ untuk estimasi cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk nanokristal/titik kuantum Si terhadap curah $520{,}5\,\text{cm}^{-1}$: $d = 10\,\text{nm} \Rightarrow \Delta\tilde{\nu} = -0{,}71\,\text{cm}^{-1}$ ($519{,}79\,\text{cm}^{-1}$); $d = 5\,\text{nm} \Rightarrow -1{,}94\,\text{cm}^{-1}$ ($518{,}56\,\text{cm}^{-1}$); $d = 3\,\text{nm} \Rightarrow -4{,}05\,\text{cm}^{-1}$ ($516{,}45\,\text{cm}^{-1}$). Latihan: taksir diameter rata-rata jika puncak terukur di $518{,}5\,\text{cm}^{-1}$ (bebas regangan dan pemanasan).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi kurva dispersi tunggal gagal untuk nanokristal sangat kecil ($d \lt 2\,\text{nm}$) di mana struktur ikatan permukaan mendominasi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan kajian spektroskopi Raman dari konteks kristal curah ke nanostruktur 0D.</p>
  <h4>Kesalahan umum</h4><p>Memakai model RCF secara langsung pada sampel yang juga mengalami regangan matriks atau pemanasan lokal laser tanpa pemisahan efek.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi elektron-fonon dan pelebaran homogen titik kuantum</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh kurungan bersama elektron dan fonon terhadap efisiensi emisi cahaya dan relaksasi pembawa muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme kopling potensial deformasi (akustik) dan Fröhlich (LO) pada pelebaran garis optik titik kuantum (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Faktor Huang-Rhys $S$; replika fonon LO pada spektrum fotoluminesensi; bottleneck fonon (*phonon bottleneck*) dalam pendinginan pembawa panas.</p>
  <h4>Definisi &amp; notasi</h4><p>$S$ (faktor Huang-Rhys, ukuran kekuatan kopling elektron-fonon); $E_n = E_0 - n\hbar\omega_{\text{LO}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak faktor Huang-Rhys dari rasio intensitas puncak replika satu fonon terhadap garis nol-fonon ($S \approx I_1/I_0$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik kuantum polar (CdSe, ZnO), jarak tingkat energi elektronik bisa melebihi $\hbar\omega_{\text{LO}}$ sehingga secara teoretis memperlambat relaksasi satu fonon (*phonon bottleneck*), meskipun jalur Auger atau multifonon sering membuka kanal cepat. Latihan: mengapa efek polar Fröhlich penting pada QD III-V/II-VI tetapi absen pada Si murni?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika fotoluminesensi molekuler atau titik kuantum karbon.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara kurungan fonon (Bab 5) dan aplikasi optoelektronika titik kuantum (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak tingkat energi fonon tetap kontinu saat ukuran titik kuantum diperkecil hingga 3 nm.</p>
  </details>
  <details>
  <summary><h3>D. Efek matriks pembungkus dan fonon antarmuka permukaan (SO modes)</h3></summary>
  <p><strong>Catatan:</strong> Pergeseran frekuensi mode optik permukaan (surface optical, SO) akibat konstanta dielektrik medium sekitar $\varepsilon_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi posisi frekuensi mode SO di antara $\omega_{\text{TO}}$ dan $\omega_{\text{LO}}$ pada nanopartikel polar (Richter et al., 1981).</p>
  <h4>Poin bahasan</h4><p>Ketergantungan pada $\varepsilon_m$ matriks kaca/polimer/pelarut; kemunculan bahu ekstra di antara puncak TO dan LO.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_{\text{SO}}^2 = \omega_{\text{TO}}^2 \frac{\varepsilon_0 + 2\varepsilon_m}{\varepsilon_\infty + 2\varepsilon_m}$ (batas bola kecil polar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $\varepsilon_0, \varepsilon_\infty$ bahan titik kuantum dan $\varepsilon_m$ medium sekitar untuk menentukan frekuensi mode SO (Fröhlich mode).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat titik kuantum polar dipindahkan dari udara ($\varepsilon_m=1$) ke matriks polimer ($\varepsilon_m \approx 2{,}5$), frekuensi mode SO bergeser mendekati $\omega_{\text{TO}}$. Latihan: periksa batas $\omega_{\text{SO}}$ ketika $\varepsilon_m \to 0$ dan $\varepsilon_m \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan elektrostatik ($d \ll \lambda_{\text{IR}}$).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pemisahan LO-TO kristal polar dan diagnostik antarmuka titik kuantum.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan puncak mode SO sebagai fase pengotor kimia asing yang menempel pada permukaan nanopartikel.</p>
  </details>
  <details>
  <summary><h3>E. Distribusi ukuran dan bentuk titik kuantum pada spektrum fonon</h3></summary>
  <p><strong>Catatan:</strong> Konvolusi kurva RCF dengan distribusi log-normal ukuran partikel untuk mencocokkan spektrum ansambel secara realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana polidispersitas melebarkan dan menggeser puncak rata-rata dibanding perhitungan diameter tunggal (Richter et al., 1981).</p>
  <h4>Poin bahasan</h4><p>Distribusi log-normal vs. Gaussian ukuran diameter; perbedaan model kurungan bola (3D) vs. kolom (2D) vs. lempeng (1D).</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{ans}}(\omega) = \int P(d) I(\omega, d)\,dd$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan distribusi ukuran $P(d)$ hasil TEM untuk mengintegrasikan model RCF dan bandingkan kesesuaian ekor energi rendah terhadap data Raman.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam ansambel titik kuantum dengan rata-rata $4\,\text{nm}$ dan simpangan baku $1\,\text{nm}$, fraksi partikel kecil ($\sim 2$–$3\,\text{nm}$) mendominasi ekor frekuensi rendah asimetris sehingga taksiran ukuran satu-diameter kerap meleset. Latihan: mengapa partikel terkecil dalam ansambel memberi dampak pergeseran paling besar pada rumus $\Delta\tilde{\nu} \propto -d^{-1{,}44}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik sintesis koloidal untuk mempersempit polidispersitas.</p>
  <h4>Keterkaitan</h4><p>Menutup teori kurungan 0D sebelum membahas aplikasi termal dan optik titik kuantum pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan diameter hasil pencocokan RCF tunggal dengan diameter rata-rata aritmetika ansambel partikel yang polidispers.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sifat Termal dan Transpor pada Superkisi Titik Kuantum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas efek kolektif kumpulan titik kuantum—kristal fotonik/fononik 3D atau nanokomposit—sebagai penghalang panas efektif dalam termoelektrik dan isolasi termal.</p>
  <details>
  <summary><h3>A. Hamburan fonon Rayleigh pada inklusi nanopartikel tertanam</h3></summary>
  <p><strong>Catatan:</strong> Skala ketergantungan frekuensi $\tau_p^{-1} \propto \omega^4$ untuk hamburan partikel kecil berdiameter jauh di bawah $\lambda_{\text{th}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penampang hamburan fonon pada nanokomposit berisi inklusi titik kuantum berdasarkan kontras massa dan kekakuan (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Batas Rayleigh ($qR \ll 1$) vs. batas geometris ($qR \gg 1$); interpolasi mulus cross-over; efisiensi menghambur fonon frekuensi menengah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_R \propto R^6 q^4 (\Delta\rho/\rho)^2$; batas geometris $\sigma_G = 2\pi R^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan interpolasi Matthiessen antara laju Rayleigh dan laju geometris untuk menemukan ukuran optimum inklusi $d_{\text{opt}}$ yang paling efektif menurunkan $\kappa_L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada paduan SiGe atau PbTe yang diisi nanoinclusion berdiameter $2$–$10\,\text{nm}$, fonon frekuensi menengah-tinggi dihambur kuat oleh inklusi titik kuantum sedangkan cacat atom menghambur fonon terpendek dan batas butir menghambur fonon terpanjang (pendekatan hierarkis). Latihan: mengapa inklusi berukuran $500\,\text{nm}$ kurang efektif menghambur fonon dibanding $5\,\text{nm}$ pada fraksi volume sama?</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan hamburan independen (fraksi volume inklusi rendah $\lt 10\%$).</p>
  <h4>Keterkaitan</h4><p>Menjadi strategi pelengkap terhadap kekasaran kawat nano (Bab 4 &amp; 9).</p>
  <h4>Kesalahan umum</h4><p>Mencampur nanopartikel tanpa mempertimbangkan ukuran $\lambda_{\text{th}}$ sehingga frekuensi fonon pembawa panas utama lolos tanpa terhambur.</p>
  </details>
  <details>
  <summary><h3>B. Modifikasi kerapatan keadaan dan kecepatan grup pada padatan QD</h3></summary>
  <p><strong>Catatan:</strong> Pembentukan zona Brillouin mini akibat susunan periodik superkisi titik kuantum (QDSL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme perataan cabang dispersi (*band flattening*) yang menurunkan kecepatan grup fonon (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Superkisi 3D; celah pita fononik (*phononic band gaps*); penurunan kecepatan grup $v_g = d\omega/dq$ akibat pelipatan zona mini.</p>
  <h4>Definisi &amp; notasi</h4><p>$q_{\text{mini}} = \pi / L_{\text{period}}$ (batas zona Brillouin mini).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas zona mini untuk periode kisi titik kuantum $L_{\text{period}}$; amati perpotongan cabang akustik yang menciptakan pita datar dan celah energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam superkisi titik kuantum Ge/Si dengan periode $\sim 5$–$10\,\text{nm}$, pelipatan zona Brillouin memperlambat perambatan akustik dan memangkas konduktivitas termal di bawah nilai paduan acak (alloy limit). Latihan: hitung besar $q_{\text{mini}}$ jika periode susunan QD sebesar $6\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Keteraturan posisi harus tinggi untuk menjaga koherensi gelombang; ketakaturan posisi justru mengembalikan mekanisme hamburan inkoheren.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kurungan 0D (Bab 5) dengan kristal fononik (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira efek celah pita fononik selalu tercapai meskipun variasi ukuran dan jarak titik kuantum sangat acak.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka titik kuantum-matriks dan batas konduktivitas termal minimum</h3></summary>
  <p><strong>Catatan:</strong> Peran dominan kerapatan antarmuka pada batas konduktivitas amorf Cahill-Watson-Pohl.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan nilai $\kappa$ nanokomposit QD terhadap batas minimum amorf teoretis (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Model getaran terlokalisasi Cahill-Pohl; nilai batas minimum Si amorf ($\sim 1\,\text{W/(m\,K)}$) dan $\text{SiO}_2$ ($\sim 1{,}4\,\text{W/(m\,K)}$); efek pelolosan melewati batas melalui rongga/pori.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{min}} = \left(\frac{\pi}{6}\right)^{1/3} k_B n_a^{2/3} \sum_i v_i \left(\frac{T}{\Theta_i}\right)^2 \int_0^{\Theta_i/T} \frac{x^3 e^x}{(e^x-1)^2}\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung atau rujuk $\kappa_{\text{min}}$ bahan penyusunnya sebagai batas patokan saat menilai keberhasilan reduksi $\kappa$ oleh struktur QD.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film superkisi titik kuantum Si dalam matriks oksida, $\kappa$ dapat ditekan di bawah $\kappa_{\text{min}}$ kristal Si padat karena tingginya resistansi Kapitza di ribuan antarmuka serta porositas nano. Latihan: sebutkan dua alasan fisis mengapa suatu material padat dapat memiliki $\kappa \lt \kappa_{\text{min}}$ Cahill-Pohl.</p>
  <h4>Batas Cakupan</h4><p>Bukan batas untuk struktur berpori tinggi seperti aerogel di mana fraksi padat jauh di bawah 1.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur pada aplikasi termoelektrik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung $\kappa$ nanokomposit berpori terhadap $\kappa_{\text{min}}$ kristal padat murni tanpa mengoreksi fraksi volume padat.</p>
  </details>
  <details>
  <summary><h3>D. Peran ligan permukaan pada transpor panas padatan titik kuantum koloidal</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana molekul ligan organik penghubung (seperti oleat atau tiol pendek) menentukan konduktansi antar-partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara panjang rantai dan kekuatan ikatan ligan terhadap $\kappa$ lapisan film titik kuantum (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Ligan rantai panjang (isolator termal ekstrem, $\kappa \sim 0{,}1\,\text{W/(m\,K)}$) vs. ligan anorganik pendek (mis. $\text{S}^{2-}$, halida); pencocokan impedansi vibrasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_K^{\text{ligan}}$ (konduktansi antarmuka efektif yang dimediasi ligan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi hambatan seri total pada satu periode array QD: $R_{\text{tot}} = R_{\text{QD}} + 2R_{\text{antarmuka}} + R_{\text{ligan}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti ligan organik panjang pada film titik kuantum PbSe atau CdSe dengan ligan pendek atau anorganik dapat meningkatkan konduktivitas termal efektif dan mobilitas listrik secara dramatis. Latihan: mengapa ligan yang sangat pendek dengan ikatan kovalen kuat meningkatkan transmisi fonon energi rendah antar-QD?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kimia sintesis pertukaran ligan secara prosedural.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan konsep resistansi termal antarmuka Kapitza di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi ligan organik sisa ketika memodelkan film titik kuantum koloidal sebagai susunan kristal padat sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi titik kuantum untuk manajemen panas terarah dan laser</h3></summary>
  <p><strong>Catatan:</strong> Tantangan pembuangan panas sendiri (self-heating) pada dioda pemancar cahaya (QLED) dan laser titik kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir kenaikan suhu lokal inti titik kuantum akibat rendahnya $\kappa$ matriks polimer/ligan di sekitarnya (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Kerapatan daya tinggi pada emitor QD; pergeseran spektrum emisi akibat suhu (*thermal droop*); penguatan pembuangan panas lewat matriks semikonduktor kristalin.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T = P_{\text{panas}} R_{\text{th}}$ (anggaran termal paket QLED/laser).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi hambatan termal terbesar (bottleneck) dalam tumpukan lapisan QLED: biasanya lapisan polimer/organik ber-$\kappa$ rendah atau antarmuka QD-matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan konduktivitas matriks sebesar 10 kali lipat dari polimer ($0{,}2\,\text{W/(m\,K)}$) ke komposit oksida/nitride memangkas kenaikan suhu inti titik kuantum secara drastis dan memperpanjang umur pakai optik. Latihan: sebutkan dua efek optik yang terjadi saat suhu titik kuantum meningkat tajam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika fonon dan termal, bukan perancangan rangkaian penggerak LED.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke manajemen termal chip (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mendesain laser titik kuantum berdaya tinggi hanya berfokus pada efisiensi kuantum optik tanpa memeriksa anggaran resistansi termal matriks.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kurungan Fonon dan Transpor pada Kawat Nano (1D)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada struktur satu dimensi (kawat nano Si, Ge, GaAs, $\text{Bi}_2\text{Te}_3$): perubahan dispersi fonon akibat batas silinder, kecepatan grup tereduksi, dan kuantisasi konduktansi.</p>
  <details>
  <summary><h3>A. Modifikasi dispersi akustik pada kawat nano silinder (cabang terlipat)</h3></summary>
  <p><strong>Catatan:</strong> Munculnya empat cabang akustik dasar (1 longitudinal, 1 torsional, 2 fleksural lentur $\omega \propto q^2$) dan cabang terkuantisasi di atasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku dispersi cabang fleksural kuadratik terhadap cabang longitudinal linier pada kawat nano bebas (Chen, 2005) (Li et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Cabang fleksural ($\omega \propto q^2$); penurunan kecepatan grup rata-rata saat diameter turun di bawah $20\,\text{nm}$; celah pemisahan sub-pita fonon $\Delta\omega \sim \pi v_s/d$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_{\text{flex}}(q) \propto d\,q^2$ (kawat nano elastis tipis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah diameter kawat nano cukup kecil sehingga energi jarak antar-subpita $\hbar\pi v_s/d$ sebanding dengan $k_B T$ (syarat efek kuantisasi nyata).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kawat nano Si berdiameter $d = 20\,\text{nm}$, jarak sub-pita sekitar $\sim 0{,}66\,\text{meV}$ (setara $\sim 7{,}7\,\text{K}$), sehingga pada suhu di bawah $20\,\text{K}$ efek dispersi terkuantisasi mulai menggeser perilaku $C_V$ dan $\kappa(T)$ dari hukum $T^3$ klasik (seperti terlihat pada kawat $22\,\text{nm}$ Li et al., 2003). Latihan: hitung jarak sub-pita energi jika $d = 5\,\text{nm}$ ($v_s=6400\,\text{m/s}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kawat nano berdiri bebas (*free-standing*); kontak kaku dengan substrat menekan cabang fleksural.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan penyimpangan suhu rendah pada data eksperimen Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh cabang akustik 1D memiliki dispersi linier $\omega = v_s q$ seperti pada kristal 3D curah.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan kecepatan grup dan peningkatan hamburan Umklapp</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pelandaian kurva dispersi (*flattening*) di dalam kawat nano ultra-tipis ($d \lt 10\,\text{nm}$) memangkas konduktivitas termal bahkan sebelum hamburan batas diperhitungkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi peran $v_g^2$ dalam rumus konduktivitas termal kawat nano ultra-tipis (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Faktor $v_g^2$ pada $\kappa = \sum C_s v_{g,s}^2 \tau_s$; tumpang tindih sub-pita yang membuka kanal hamburan tiga-fonon baru.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{1D} = \frac{1}{L}\sum_{q,s} C_{q,s} v_{g,s}^2 \tau_{q,s}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rata-rata kuadrat kecepatan grup efektif $\langle v_g^2\rangle$ kawat nano $d \lt 10\,\text{nm}$ terhadap nilai curah untuk memisahkan efek dispersi dari efek hamburan batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi dinamika kisi pada kawat nano Si ultra-tipis menunjukkan bahwa di bawah $d \sim 10\,\text{nm}$, pelandaian cabang akustik dapat menekan kecepatan grup efektif hingga lebih dari $30$–$50\%$, secara intrinsik menekan $\kappa$ tanpa kekasaran ekstrem. Latihan: mengapa penurunan $v_g$ sebesar $50\%$ menurunkan kontribusi $\kappa$ hingga faktor 4 (pada $\tau$ tetap)?</p>
  <h4>Batas Cakupan</h4><p>Dominasi efek ini terjadi terutama pada $d \lt 15\,\text{nm}$; untuk $d \gt 30\,\text{nm}$, hamburan batas tetap menjadi pemeran utama.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis hamburan batas di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengaitkan seluruh penurunan $\kappa$ kawat nano $5\,\text{nm}$ murni kepada hamburan batas klasik tanpa memperhitungkan perubahan kecepatan grup.</p>
  </details>
  <details>
  <summary><h3>C. Transpor balistik dan kuantisasi konduktansi termal 1D</h3></summary>
  <p><strong>Catatan:</strong> Langkah diskret konduktansi termal $G = 4 g_0$ pada suhu mendekati nol Kelvin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kuantum konduktansi termal universal $g_0 = \pi^2 k_B^2 T / (3h)$ dan syarat pengamatannya (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Eksperimen klasik Schwab et al. (2000) pada jembatan nano $\text{Si}_3\text{N}_4$; keuniversalan $g_0$ independen terhadap jenis material.</p>
  <h4>Definisi &amp; notasi</h4><p>$g_0 = \frac{\pi^2 k_B^2 T}{3h} \approx 9{,}456\times 10^{-13}\,T\,\text{W/K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan suhu $T$ (dalam Kelvin) ke rumus $g_0$, lalu kalikan 4 untuk mendapatkan batas bawah konduktansi 1D ideal pada $T \ll \hbar v_s/(k_B d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $T = 0{,}5\,\text{K}$, 4 mode akustik dasar memberikan $G = 4 g_0 = 1{,}89\times 10^{-12}\,\text{W/K}$. Latihan: pada suhu berapa satu kuantum $g_0$ tepat bernilai $1{,}0\times 10^{-12}\,\text{W/K}$?</p>
  <h4>Batas Cakupan</h4><p>Sulit diamati pada suhu di atas beberapa Kelvin karena terisinya banyak cabang terkuantisasi di atas 4 mode dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Landauer (Bab 3.B) dengan kawat nano 1D.</p>
  <h4>Kesalahan umum</h4><p>Mencari tangga kuantisasi $4g_0$ pada pengukuran kawat nano silikon pada suhu ruang $300\,\text{K}$.</p>
  </details>
  <details>
  <summary><h3>D. Struktur inti-kulit (core-shell) pada kawat nano Si/Ge</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan selubung epitaksial Ge di atas inti Si untuk merekayasa ketidakcocokan akustik dan menekan $\kappa$ secara terarah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan konduktivitas termal kawat nano inti-kulit Si/Ge terhadap kawat nano homogen (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Ketidakcocokan massa Si ($28{,}09\,\text{u}$) vs. Ge ($72{,}63\,\text{u}$); pergeseran energi mode akustik ke kulit; hamburan antarmuka radial.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta Z/Z$ (kontras impedansi akustik antara inti dan kulit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio impedansi akustik $Z = \rho v_s$ inti vs. kulit; semakin besar kontrasnya, semakin kuat lokalisasi mode fonon dan supresi transportasi aksial.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan selubung Ge setebal beberapa nanometer di sekitar inti Si memangkas $\kappa$ secara signifikan melebihi kawat Si murni berdiameter sama berkat kombinasi hamburan antarmuka radial dan efek kekasaran. Latihan: sebutkan mengapa kawat inti-kulit Si/Ge juga menarik untuk elektronik berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme pembentukan dislokasi akibat ketegangan kisi di atas ketebalan kritis.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep selubung amorf (Bab 4.D) menuju struktur kristalin terepitaksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan lapisan kulit konduktif termal di luar inti selalu meningkatkan total konduktansi aksial kawat nano.</p>
  </details>
  <details>
  <summary><h3>E. Efek anisotropi orientasi kristal pada kawat nano</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan kecepatan bunyi dan struktur pita fonon pada arah pertumbuhan $[100], [110],$ dan $[111]$ di silikon dan germanium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa orientasi pertumbuhan kristal memengaruhi konduktivitas termal kawat nano berdiameter identik (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Anisotropi elastik Zener; perbedaan kecepatan fase LA dan TA sepanjang sumbu aksial; orientasi bidang faset permukaan.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{\text{LA},[100]} \neq v_{\text{LA},[110]} \neq v_{\text{LA},[111]}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kecepatan grup aksial sepanjang arah pertumbuhan kawat nano sebagai faktor penentu awal $\kappa$ pada rezim balistik maupun difusif.</p>
  <h4>Contoh &amp; latihan</h4><p>Simulasi BTE dan pengukuran menunjukkan kawat nano Si arah $[110]$ memiliki fokus fonon akustik berbeda dibanding $[100]$ dan $[111]$, yang memengaruhi seberapa sering fonon menabrak dinding samping. Latihan: jelaskan makna efek *phonon focusing* pada kristal anisotropik.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kawat nano kristal tunggal tanpa batas butir transversal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis data eksperimen lintas sampel pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan data $\kappa$ kawat nano $[110]$ dan $[111]$ seolah-olah sifat elastis silikon sepenuhnya isotropik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Eksperimen Konduktivitas Termal Kawat Nano Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua terobosan eksperimen penting dalam sejarah termal skala nano—jembatan mikro terfabrikasi (Li et al., 2003) dan kawat nano kasar etsa kimia (Hochbaum et al., 2008)—beserta sumber galat pengukuran.</p>
  <details>
  <summary><h3>A. Metode jembatan mikro terfabrikasi (suspended microdevice)</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur dua pulau membran $\text{SiN}_x$ tergantung yang bertindak sebagai pemanas dan sensor termometer resistansi platinum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktansi termal kawat nano tunggal $G_s$ dari beda suhu $\Delta T_h$ dan $\Delta T_s$ pada metode jembatan mikro (Li et al., 2003)</p>
  <h4>Poin bahasan</h4><p>Dua pulau $\text{SiN}_x$ terhubung enam balok penyangga; pemanasan Joule $Q_h$ pada sisi pemanas; pengukuran beda suhu dengan jembatan Wheatstone/lock-in.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_s = G_b \frac{\Delta T_s}{\Delta T_h - \Delta T_s}$; $G_b = \frac{Q_h}{\Delta T_h + \Delta T_s}$ (konduktansi balok penyangga).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kenaikan suhu sisi panas ($\Delta T_h$) dan sisi sensor ($\Delta T_s$) akibat daya $Q_h$ di ruang vakum tinggi ($\lt 10^{-5}\,\text{Torr}$), lalu hitung $G_s$ dan konversi ke $\kappa = G_s L / A$.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode ini memungkinkan pengukuran kawat nano Si tunggal berdiameter hingga $22\,\text{nm}$ ($G_s \sim \text{nW/K}$) di rentang suhu $20$–$320\,\text{K}$. Latihan: hitung $G_s$ jika $G_b = 100\,\text{nW/K}$, $\Delta T_h = 5{,}0\,\text{K}$, dan $\Delta T_s = 0{,}5\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Sensitif terhadap hambatan kontak termal di kedua ujung kawat nano (dibahas di subbab C).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat bukti utama bagi prediksi teori batas Casimir di Bab 2 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengukuran di udara atmosfer alih-alih vakum tinggi sehingga konveksi/konduksi gas menenggelamkan sinyal konduksi kawat nano.</p>
  </details>
  <details>
  <summary><h3>B. Hasil ikonik SiNW VLS halus vs. EE kasar</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan kuantitatif kurva $\kappa(T)$ kawat nano Si kristal tunggal dari diameter $115\,\text{nm}$ hingga $22\,\text{nm}$ dan kawat kasar etsa kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perbedaan besar antara konduktivitas termal kawat nano VLS ($115, 56, 37, 22\,\text{nm}$) dan etsa kimia (Hochbaum et al., 2008)</p>
  <h4>Poin bahasan</h4><p>Pengukuran Li et al. (2003) pada kawat VLS: penurunan dari $\sim 40\,\text{W/(m\,K)}$ ($115\,\text{nm}$) ke $\sim 7\,\text{W/(m\,K)}$ ($22\,\text{nm}$) di $300\,\text{K}$; hasil Hochbaum et al. (2008): $\sim 1{,}6\,\text{W/(m\,K)}$ pada $\sim 50\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{300\,\text{K}}$ (nilai suhu ruang) dan suhu puncak $T_{\text{maks}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\kappa/\kappa_{\text{curah}}$ terhadap diameter $d$; pisahkan tren penurunan geometris klasik (VLS) dari penurunan ekstra akibat kekasaran permukaan (EE).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter serupa ($\sim 50\,\text{nm}$), kawat nano Si kasar etsa kimia menunjukkan $\kappa$ 5 hingga 8 kali lebih rendah dibanding kawat nano VLS yang permukaannya halus. Latihan: hitung persen reduksi $\kappa$ kawat nano EE ($1{,}6\,\text{W/(m\,K)}$) terhadap Si curah ($148\,\text{W/(m\,K)}$).</p>
  <h4>Batas Cakupan</h4><p>Hasil absolut sedikit bervariasi antar-laboratorium bergantung pada kualitas kontak dan riwayat oksidasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perancangan perangkat termoelektrik SiNW di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kawat nano silikon berdiameter $50\,\text{nm}$ memiliki nilai konduktivitas termal tunggal tanpa menyebutkan metode sintesis dan kekasarannya.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi resistansi kontak termal ujung kawat nano</h3></summary>
  <p><strong>Catatan:</strong> Pemisahan hambatan intrinsik kawat nano dari hambatan kontak di kedua titik tumpu membran $\text{SiN}_x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode variasi panjang ($L_1, L_2$) untuk mengekstrak resistansi kontak termal $R_c$ secara eksperimental (Li et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Pengendapan lokal Pt/C via berkas ion terfokus (FIB) atau berkas elektron (EBID) untuk memperbaiki kontak; hubungan linier $R_{\text{tot}}(L) = R_c + L/(\kappa A)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{tot}} = \frac{1}{G_s} = R_c + \frac{L}{\kappa A}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kawat nano dari batch yang sama pada minimal tiga panjang segmen berbeda; intersep garis lurus terhadap sumbu-y memberi $R_c$ dan kemiringannya memberi $1/(\kappa A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tidak direkatkan dengan EBID/FIB, hambatan kontak van der Waals dapat menyumbang lebih dari $30$–$50\%$ dari total resistansi terukur sehingga meremehkan nilai $\kappa$ sejati kawat nano. Latihan: hitung galat $\kappa$ jika $R_c$ ternyata sama besarnya dengan resistansi intrinsik kawat tetapi diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Pemanasan atau kerusakan ion FIB berisiko mengamorfisasi permukaan kawat nano jika dosis terlalu tinggi.</p>
  <h4>Keterkaitan</h4><p>Terhubung dengan kajian resistansi antarmuka Kapitza di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai $\kappa$ kawat nano sangat rendah dari satu sampel tunggal tanpa mengecek atau mengurangi kontribusi $R_c$.</p>
  </details>
  <details>
  <summary><h3>D. Batas deteksi derau radiasi latar dan ketelitian pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi kebocoran panas radiatif antar-pulau membran panas dan dingin pada suhu di atas ruang ($T \gt 300\,\text{K}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktansi radiasi latar $G_{\text{rad}}$ guna menjamin sinyal kawat nano tidak tercemar (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Persamaan Stefan-Boltzmann terlinierisasi; pengujian jembatan kosong (*blank device*); penyaringan frekuensi *lock-in* untuk menekan derau termal $1/f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{\text{rad}} \approx 4\varepsilon \sigma_{\text{SB}} A_{\text{rad}} T^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan kalibrasi *blank device* tanpa kawat nano di seluruh rentang suhu untuk mengukur $G_{\text{latar}}(T)$, lalu pastikan $G_s \gg G_{\text{latar}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu $300\,\text{K}$, kebocoran radiasi antar-pulau $\text{SiN}_x$ biasanya berada di kisaran ratusan $\text{pW/K}$, cukup kecil untuk kawat nano $\gt 20\,\text{nm}$ ($G_s \sim \text{nW/K}$), tetapi menjadi sumber galat signifikan pada kawat sangat panjang atau suhu $\gt 500\,\text{K}$. Latihan: berapa kali lipat kenaikan $G_{\text{rad}}$ saat suhu naik dari $300\,\text{K}$ ke $600\,\text{K}$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rincian skema elektronik penguat *lock-in*.</p>
  <h4>Keterkaitan</h4><p>Melengkapi validasi metrologi eksperimental jembatan mikro sebelum masuk ke aplikasi termoelektrik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan koreksi $G_{\text{latar}}$ pada suhu tinggi sehingga nilai $\kappa(T)$ tampak naik kembali secara semu.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif pengukuran: Raman termometri dan 3-omega pada kawat nano</h3></summary>
  <p><strong>Catatan:</strong> Kapan metode optik non-kontak (mikro-Raman) lebih praktis dibanding jembatan mikro untuk pemindaian cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan sensitivitas, resolusi spasial, dan keterbatasan pemodelan antara jembatan mikro dan Raman termometri (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Metode optotermal Raman (pemanasan oleh sinar laser di tengah kawat nano tergantung); kebutuhan absorpsi optik akurat; pemodelan 1D.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = \frac{P_{\text{abs}} L}{2 A \Delta T}$ (kawat nano tergantung dipanaskan tepat di titik tengah).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran puncak Raman sebagai fungsi daya laser terabsorpsi $P_{\text{abs}}$, pastikan batas daya cukup rendah untuk menghindari leleh atau oksidasi, lalu hitung $\kappa$.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode optotermal Raman unggul karena tidak memerlukan kontak Pt rumit, tetapi ketidakpastian absorpsi optik $P_{\text{abs}}$ kawat nano sering menimbulkan galat $20$–$40\%$ lebih besar daripada jembatan mikro. Latihan: sebutkan satu keunggulan utama metode jembatan mikro dibanding Raman optotermal.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan kembali metode Raman (Buku 14) dengan karakterisasi nanostruktur (Buku 15).</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai pengantar menuju karakterisasi film tipis (TDTR/FDTR) di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai koefisien absorpsi silikon curah untuk menghitung daya laser terserap pada kawat nano berdiameter sub-panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>F. Studi variabilitas antar-kawat nano dalam satu batch sintesis</h3></summary>
  <p><strong>Catatan:</strong> Mengapa dua kawat nano berdiameter tampak sama dapat memberikan $\kappa$ berbeda hingga 30–50%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi variasi statistik kekasaran permukaan, ketebalan oksida, dan densitas cacat antar-spesimen (Li et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Pentingnya mengukur $N \ge 3$–$5$ kawat nano per diameter; pemisahan variasi intrinsik sampel vs. ketidakpastian alat.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan baku relatif $\text{RSD} = s/\bar{\kappa}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beberapa kawat nano dengan diameter berdekatan, verifikasi masing-masing dengan HRTEM setelah uji termal, lalu laporkan rentang dan nilai rata-rata beserta sebarannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam eksperimen Li et al. (2003) dan Hochbaum et al. (2008), penyajian beberapa kurva diameter berbeda menunjukkan tren monoton yang kuat meski terdapat fluktuasi kecil antar-individu akibat perbedaan kekasaran lokal. Latihan: sebutkan dua parameter mikrostruktural selain diameter yang memicu variabilitas $\kappa$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi statistik laboratorium dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol pelaporan ketidakpastian pada Bab 18.E.</p>
  <h4>Kesalahan umum</h4><p>Mengeneralisasi performa seluruh batch produksi dari pengukuran satu kawat nano terisolasi yang paling ekstrem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Aplikasi Kawat Nano untuk Konversi Energi Termoelektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep 'kaca fonon – kristal elektron' (*phonon-glass electron-crystal*, PGEC) pada kawat nano silikon dan semikonduktor berat guna memaksimalkan angka keunggulan termoelektrik $ZT$.</p>
  <details>
  <summary><h3>A. Angka keunggulan termoelektrik $ZT$ dan konsep PGEC</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penurunan $\kappa_L$ secara selektif tanpa merusak faktor daya $S^2\sigma$ adalah kunci efisiensi termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan $ZT$ ketika $\kappa_L$ kawat nano ditekan jauh di bawah nilai curah (Hochbaum et al., 2008)</p>
  <h4>Poin bahasan</h4><p>Definisi $ZT = S^2 \sigma T / (\kappa_e + \kappa_L)$; pemisahan skala panjang bebas elektron ($\sim 10\,\text{nm}$) vs. fonon ($\sim 100$–$1000\,\text{nm}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$ZT = \frac{S^2 \sigma T}{\kappa_e + \kappa_L}$ (nir-dimensi); hukum Wiedemann-Franz $\kappa_e = L_0 \sigma T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi porsi $\kappa_e$ dari resistivitas listrik via hukum Wiedemann-Franz ($L_0 = 2{,}44\times 10^{-8}\,\text{W\,\Omega\,K}^{-2}$), lalu hitung potensi lonjakan $ZT$ ketika $\kappa_L$ ditekan mendekati $\kappa_{\text{min}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Silikon curah memiliki $ZT \approx 0{,}01$ di $300\,\text{K}$ akibat $\kappa_L \approx 148\,\text{W/(m\,K)}$ yang terlalu tinggi. Ketika kawat nano Si kasar menekan $\kappa$ ke $\sim 1{,}6\,\text{W/(m\,K)}$ dengan $S^2\sigma$ hampir tetap, $ZT$ melonjak mendekati $\sim 0{,}6$ di suhu ruang. Latihan: hitung batas atas $ZT$ jika $\kappa_L \to 0$ dan $S = 200\,\mu\text{V/K}$ pada batas Wiedemann-Franz.</p>
  <h4>Batas Cakupan</h4><p>Nilai $ZT$ diukur pada skala perangkat mikro; skalabilitas manufaktur massal memiliki tantangan biaya tambahan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil penurunan $\kappa$ dari Bab 4 dan Bab 8 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan $\kappa_L$ otomatis menguntungkan jika dilakukan dengan cara merusak kristalinitas yang turut menghancurkan konduktivitas listrik $\sigma$.</p>
  </details>
  <details>
  <summary><h3>B. Jendela selektivitas skala panjang elektron vs. fonon</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang diameter kawat nano optimum di mana fonon kuat terhambur tetapi elektron tetap bebas bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang diameter kawat nano optimum berbasis perbandingan $\Lambda_{\text{el}}$ dan $\Lambda_{\text{ph}}$ (Hochbaum et al., 2008).</p>
  <h4>Poin bahasan</h4><p>Pada Si terdoping berat ($10^{19}$–$10^{20}\,\text{cm}^{-3}$), $\Lambda_{\text{el}} \sim 5$–$20\,\text{nm}$ sedangkan $\Lambda_{\text{ph}} \sim 40$–$1000\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat PGEC: $\Lambda_{\text{el}} \ll d \ll \Lambda_{\text{ph}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih diameter $d$ sedikit di atas $2\Lambda_{\text{el}}$ agar resistivitas listrik tetap rendah, namun jauh di bawah $\Lambda_{\text{ph}}$ agar hamburan batas maksimal memotong aliran panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada diameter $d = 30$–$60\,\text{nm}$, kawat nano Si memenuhi jendela PGEC dengan sangat baik: mobilitas pembawa muatan mendekati curah, sedangkan konduktivitas termal kisi jatuh puluhan hingga ratusan kali lipat. Latihan: apa yang terjadi pada faktor daya $S^2\sigma$ jika diameter kawat nano diperkecil hingga $d = 3\,\text{nm}$?</p>
  <h4>Batas Cakupan</h4><p>Jendela ini sangat bergantung pada tingkat doping dan jenis material (semikonduktor vs. logam).</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan hukum skala Bab 1 dan desain nanostruktur Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih diameter sekecil mungkin (mis. $2\,\text{nm}$) tanpa memperhitungkan munculnya efek perangkap permukaan elektronik yang melumpuhkan $\sigma$.</p>
  </details>
  <details>
  <summary><h3>C. Doping, hamburan pengotor terionisasi, dan *phonon drag*</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh konsentrasi pembawa muatan tinggi terhadap konduktivitas termal kisi maupun koefisien Seebeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kompensasi antara peningkatan $\sigma$ dan penurunan $\kappa_L$ akibat doping berat pada kawat nano Si (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Hamburan fonon-pengotor dan fonon-elektron; kontribusi *phonon drag* pada koefisien Seebeck suhu rendah; optimasi konsentrasi doping.</p>
  <h4>Definisi &amp; notasi</h4><p>$S = S_{\text{diff}} + S_{\text{drag}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kurva $S(T)$ pada kawat nano Si terdoping: hilangnya puncak *phonon drag* di suhu rendah mengonfirmasi penguatan hamburan batas yang mempersingkat $\Lambda_{\text{ph}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Si curah ber-doping ringan, efek *phonon drag* dapat menggandakan $S$ di sekitar $100\,\text{K}$, tetapi pada kawat nano berdiameter kecil hamburan dinding cepat mematikan drag sehingga $S$ kembali didominasi kontribusi difusi elektron. Latihan: mengapa hamburan pengotor lebih kuat menekan fonon frekuensi tinggi daripada frekuensi rendah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan pita elektronik (band convergence) untuk mendongkrak $S$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis termoelektrik subbab A dan B.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan efek *phonon drag* raksasa tetap utuh di dalam kawat nano kasar ber-$\kappa$ ultra-rendah.</p>
  </details>
  <details>
  <summary><h3>D. Susunan array kawat nano dan tantangan resistansi kontak parasitik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa efisiensi modul makroskopis array SiNW sering jauh lebih rendah daripada nilai $ZT$ kawat nano individual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan efisiensi akibat resistansi kontak listrik dan kebocoran panas paralel melalui matriks pengisi (Hochbaum et al., 2008).</p>
  <h4>Poin bahasan</h4><p>Faktor pengisian volume (fill factor); resistansi kontak listrik ujung; kebocoran panas via matriks polimer/oksida penyangga.</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_{\text{modul}} \propto \frac{R_{\text{NW}}}{R_{\text{NW}} + R_{\text{kontak}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan resistansi kontak listrik ujung jauh di bawah resistansi intrinsik kawat nano dan pilih matriks pengisi dengan $\kappa$ sangat rendah ($\lt 0{,}2\,\text{W/(m\,K)}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah array kawat nano dengan fill factor $30\%$ dan kawat kasar ($\kappa=1{,}6\,\text{W/(m\,K)}$) mampu mempertahankan konduktivitas termal efektif modul rendah asalkan celah antar-kawat dibiarkan vakum/udara atau diisi aerogel isolator. Latihan: hitung persen daya yang hilang jika $R_{\text{kontak}}$ sama dengan $25\%$ dari $R_{\text{NW}}$.</p>
  <h4>Batas Cakupan</h4><p>Aspek pengemasan termomekanis modul jangka panjang berada di luar cakupan teks ini.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan desain sistem manajemen termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengalikan nilai $ZT$ satu kawat nano dengan jumlah kawat tanpa memperhitungkan resistansi kontak dan shunt termal matriks.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan SiNW terhadap material termoelektrik klasik ($\text{Bi}_2\text{Te}_3$, $\text{PbTe}$)</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan ketersediaan unsur melimpah dan kompatibilitas CMOS silikon dibanding material tradisional beracun atau langka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off performa $ZT$, kestabilan suhu tinggi, dan keberlanjutan lingkungan antara SiNW dan kalkogenida berat (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Ketersediaan Si vs. Te/Pb; suhu operasi maksimum; integrasi langsung pada wafer chip untuk pemanen energi mikro (energy harvesting).</p>
  <h4>Definisi &amp; notasi</h4><p>$ZT(300\,\text{K})$ vs. $ZT(700\,\text{K})$ dan stabilitas oksidasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks kriteria (kinerja $ZT$, kelimpahan unsur, kompatibilitas CMOS, rentang suhu) untuk memilih material optimum bagi aplikasi sensor IoT mikro vs. pembangkit limbah panas industri.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun $\text{Bi}_2\text{Te}_3$ unggul pada suhu ruang ($ZT \approx 1{,}0$), kawat nano Si bebas racun dan dapat langsung diintegrasikan dengan proses litografi CMOS untuk pendinginan atau pemanen energi *on-chip*. Latihan: sebutkan dua skenario di mana kawat nano Si lebih dipilih meskipun $ZT$-nya sedikit di bawah $\text{Bi}_2\text{Te}_3$.</p>
  <h4>Batas Cakupan</h4><p>Analisis ekonomi/rantai pasok logam tanah jarang bersifat kualitatif.</p>
  <h4>Keterkaitan</h4><p>Menutup blok kawat nano sebelum membahas rekayasa kristal fononik berlubang (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menilai keberhasilan material termoelektrik semata-mata dari angka puncak $ZT$ laboratorium tanpa memeriksa toksisitas dan kompatibilitas integrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Nanomesh, Kristal Fononik, dan Superkisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas manipulasi fonon dari kawat nano 1D ke struktur periodik 2D (nanomesh berlubang) dan 1D vertikal (superkisi lapisan tipis), membedakan mekanisme koheren dan inkoheren.</p>
  <details>
  <summary><h3>A. Membran berlubang periodik (phononic nanomesh) pada silikon</h3></summary>
  <p><strong>Catatan:</strong> Penciptaan pola lubang nanometer periodik pada film tipis Si untuk membentuk penghalang panas ultra-efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penurunan $\kappa$ pada nanomesh silikon jauh melampaui prediksi pengurangan luas penampang geometris (faktor Eucken) (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Diameter lubang $d_p$ dan jarak antar-leher (neck width) $w_n$; penurunan $\kappa$ hingga mendekati batas amorf ($\sim 1{,}9\,\text{W/(m\,K)}$) pada periode $34\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{eff}} / \kappa_{\text{padat}} \ll \frac{1-\phi}{1+\phi}$ (batas Maxwell-Eucken klasik untuk porositas $\phi$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\kappa$ nanomesh terhadap prediksi geometri porositas klasik; deviasi besar ke bawah membuktikan dominasi hamburan batas di sepanjang leher sempit $w_n$ dan potensi efek interferensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika jarak antar-lubang dipersempit ke skala puluhan nanometer ($w_n \approx 10$–$20\,\text{nm}$), konduktivitas termal membran Si jatuh hingga hampir 100 kali lipat dari curah sambil tetap menjaga kekakuan mekanik dan integritas listrik film kontinu. Latihan: mengapa faktor koreksi Eucken gagal memprediksi $\kappa$ nanomesh pada skala $w_n \ll \Lambda$?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perambatan gelombang akustik makroskopis (skala milimeter) untuk peredam suara.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif manufaktur planar yang lebih mudah diskalakan dibanding kawat nano vertikal (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan $\kappa$ membran berpori nanometer hanya disebabkan oleh berkurangnya massa bahan padat yang menghantarkan panas.</p>
  </details>
  <details>
  <summary><h3>B. Konduktivitas termal minimum pada superkisi lapisan tipis</h3></summary>
  <p><strong>Catatan:</strong> Transisi antara rezim koheren (pelipatan pita/miniband pada periode tipis) dan rezim inkoheren (dominasi resistansi antarmuka Kapitza pada periode tebal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kurva bentuk huruf 'V' (minimum $\kappa$) terhadap ketebalan periode superkisi $L_p$ (Cahill et al., 2014; Chen, 2005)</p>
  <h4>Poin bahasan</h4><p>Superkisi Si/Ge atau GaAs/AlAs; kenaikan $\kappa$ saat $L_p \to 0$ (pembentukan gelombang koheren menembus antarmuka) vs. kenaikan saat $L_p$ besar (kerapatan antarmuka turun).</p>
  <h4>Definisi &amp; notasi</h4><p>$N_{\text{int}} = 2 / L_p$ (kerapatan antarmuka per satuan panjang); posisi minimum $L_{p,\text{min}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi lokasi minimum $\kappa(L_p)$: titik transisi terjadi kira-kira ketika periode superkisi $L_p$ sebanding dengan panjang gelombang koherensi fonon termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada superkisi oksida epitaksial maupun Si/Ge, minimum konduktivitas termal muncul pada periode sangat tipis ($\sim 2$–$5\,\text{nm}$), menandai peralihan dari transportasi berbasis partikel (hamburan antarmuka) ke transportasi berbasis gelombang koheren. Latihan: mengapa pada periode besar ($L_p \gt 10\,\text{nm}$) penambahan lebih banyak lapisan dalam tebal tetap menurunkan $\kappa$?</p>
  <h4>Batas Cakupan</h4><p>Kekasaran antarmuka acak cepat merusak cabang koheren sehingga kurva minimum kadang mendatar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori gelombang (Bab 6.B) dengan resistansi antarmuka Kapitza (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim semakin tipis periode superkisi selalu semakin rendah konduktivitas termalnya tanpa batas.</p>
  </details>
  <details>
  <summary><h3>C. Koherensi vs. inkoherensi fonon pada batas periode nanometer</h3></summary>
  <p><strong>Catatan:</strong> Kriteria panjang koherensi $l_c$ dan cara membedakan rezim gelombang vs. partikel secara eksperimental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang uji eksperimen ketergantungan ketebalan total $H_{\text{tot}}$ untuk mengidentifikasi transportasi fonon koheren pada superkisi (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Pada rezim inkoheren, $\kappa$ independen terhadap ketebalan total $H_{\text{tot}}$; pada rezim koheren balistik, $\kappa$ naik linier terhadap $H_{\text{tot}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$l_c$ (panjang koherensi temporal/spasial fonon).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\kappa_\perp(H_{\text{tot}})$ untuk beberapa sampel superkisi dengan periode $L_p$ tetap tetapi jumlah periode $N$ bertambah; pertumbuhan linier $\kappa_\perp$ membuktikan transportasi koheren melintasi antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran superkisi GaAs/AlAs epitaksial berkualitas atomik membuktikan kenaikan linier $\kappa$ terhadap tebal total pada suhu rendah hingga beberapa ratus nanometer, mengonfirmasi perambatan gelombang koheren melintasi puluhan antarmuka. Latihan: mengapa efek ini menghilang saat suhu naik ke suhu ruang pada periode sedang?</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan kualitas epitaksi MBE/MOCVD tingkat tinggi bebas cacat difusi antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar verifikasi fisika gelombang modern pada struktur 1D periodik.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh panas pada superkisi selalu terhambur secara tak koheren di setiap bidang batas lapisan.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol keteraturan vs. ketakaturan periode (aperiodic superlattices)</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan urutan acak ketebalan lapisan untuk memutus kanal koheren dan menekan panas lebih jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa superkisi aperiodik (acak) kadang memiliki $\kappa$ lebih rendah daripada superkisi periodik pada komposisi rata-rata sama (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Lokalisasi Anderson ringan untuk fonon; penghancuran gelombang Bloch periodik; efisiensi pada rentang lebar frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Variansi ketebalan lapisan $\sigma_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan struktur periodik ($L_p$ tetap) terhadap aperiodik (distribusi $L_p$ acak di sekitar rata-rata yang sama) untuk menguji kontribusi kanal gelombang koheren.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada simulasi dan eksperimen superkisi GaAs/AlAs aperiodik, pengacakan ketebalan menghancurkan kanal transmisi koheren sehingga memicu penurunan $\kappa$ lebih lanjut dibandingkan struktur periodik. Latihan: mengapa ketakaturan atomik (*alloy*) berbeda skala dari ketakaturan lapisan nanometer?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada transportasi termal; aplikasi akustik ultrasonik MHz di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup blok rekayasa fononik sebelum memasuki kajian antarmuka tunggal Kapitza di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan keteraturan periodik sempurna selalu optimum untuk menghasilkan isolator termal terbaik.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan nanomesh, kawat nano, atau superkisi</h3></summary>
  <p><strong>Catatan:</strong> Panduan praktis membandingkan keunggulan mekanis, konduksi listrik, dan kemudahan fabrikasi ketiga arsitektur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur nanostruktur terbaik untuk target rekayasa termoelektrik atau isolasi termal tertentu (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Kawat nano (reduksi ekstrem, rapuh secara mekanis); nanomesh (planar CMOS, stabil); superkisi (isolator arah vertikal $\kappa_\perp$ untuk DBR/laser).</p>
  <h4>Definisi &amp; notasi</h4><p>Anisotropi $\kappa_\parallel$ vs. $\kappa_\perp$; kompatibilitas fabrikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan superkisi bila hambatan dibutuhkan arah vertikal (*cross-plane*), nanomesh bila diperlukan penghalang lateral (*in-plane*) di wafer planar, dan kawat nano untuk fleksibilitas maksimum dan etsa murah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menjaga panas tetap terkurung di bawah sensor gas mikro berbasis silikon, membran nanomesh jauh lebih kokoh daripada jembatan kawat nano tipis. Latihan: pilih arsitektur optimum untuk mengurangi konduksi panas vertikal dari laser VCSEL ke substrat.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan bersifat rekayasa konseptual tingkat riset.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju blok ketiga buku: antarmuka dan manajemen termal chip (Bab 11–16).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang superkisi horizontal hanya untuk menghambat aliran panas lateral sejajar bidang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Resistansi Termal Antarmuka (Kapitza) dan Model AMM/DMM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah hambatan aliran panas diskret di bidang batas antar-material yang kerap mendominasi anggaran termal film tipis dan chip modern.</p>
  <details>
  <summary><h3>A. Definisi resistansi Kapitza $R_K$ dan panjang Kapitza $L_K$</h3></summary>
  <p><strong>Catatan:</strong> Lompatan suhu diskret $\Delta T$ di antarmuka padat-padat akibat perbedaan spektrum vibrasi kedua material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang Kapitza $L_K = \kappa R_K$ untuk menilai kapan resistansi antarmuka mengalahkan resistansi curah film tipis (Swartz &amp; Pohl, 1989)</p>
  <h4>Poin bahasan</h4><p>Konduktansi antarmuka $G_K = 1/R_K$ ($\text{MW/(m}^2\text{K)}$); resistansi total seri $R_{\text{tot}} = L/\kappa + R_K$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_K = \frac{\Delta T}{q''}$ ($\text{m}^2\text{K/W}$); $L_K = \kappa R_K$ (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $L_K = \kappa R_K$ dan bandingkan terhadap ketebalan film $L$. Bila $L \ll L_K$, resistansi antarmuka sepenuhnya mendominasi pembuangan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk antarmuka $\text{Si/SiO}_2$ khas dengan $R_K = 1{,}0\times 10^{-8}\,\text{m}^2\text{K/W}$ ($G_K = 100\,\text{MW/(m}^2\text{K)}$) dan $\kappa_{\text{Si}} = 148\,\text{W/(m\,K)}$, diperoleh $L_K = 1480\,\text{nm}$ ($1{,}48\,\mu\text{m}$). Untuk film Si setebal $100\,\text{nm}$, $R_{\text{film}} = 6{,}76\times 10^{-10}\,\text{m}^2\text{K/W}$, sehingga $R_K$ **14,8 kali lebih besar** daripada resistansi film itu sendiri! Latihan: hitung $L_K$ pada intan ($\kappa = 2000\,\text{W/(m\,K)}$) dengan $R_K$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Definisi lokal mengasumsikan perpindahan panas satu dimensi tegak lurus bidang antarmuka.</p>
  <h4>Keterkaitan</h4><p>Fondasi kuantitatif bagi manajemen termal chip (Bab 15–16) dan karakterisasi TDTR (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi Kapitza pada tumpukan lapisan tipis sub-mikrometer sehingga menaksir efisiensi pendinginan terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Model Ketakcocokan Akustik (AMM) pada suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Analogi optik hukum Snellius untuk gelombang bunyi pada antarmuka mulus atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien transmisi energi fonon $\alpha_{12}$ menggunakan impedansi akustik $Z = \rho v_s$ pada datang normal (Swartz &amp; Pohl, 1989)</p>
  <h4>Poin bahasan</h4><p>Impedansi akustik $Z_i = \rho_i v_i$; sudut kritis refleksi total internal; keakuratan AMM pada suhu rendah ($\lambda_{\text{th}} \gg \eta$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{12} = \frac{4 Z_1 Z_2}{(Z_1 + Z_2)^2}$ (datang normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $Z_1 = \rho_1 v_1$ dan $Z_2 = \rho_2 v_2$, lalu evaluasi $\alpha_{12}$ untuk menilai tingkat kecocokan akustik kedua padatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Antarmuka $\text{Si}$ ($Z = 1{,}491\times 10^7\,\text{kg/(m}^2\text{s)}$) terhadap $\text{SiO}_2$ ($Z = 1{,}311\times 10^7$) memberi $\alpha_{12} = 0{,}9959$ (sangat cocok secara akustik). Sebaliknya, terhadap $\text{Cu}$ ($Z = 4{,}265\times 10^7$), $\alpha_{12}$ turun ke $0{,}7678$. Latihan: hitung $\alpha_{12}$ untuk antarmuka Si dengan material sangat berat jika $Z_2 = 5 Z_1$.</p>
  <h4>Batas Cakupan</h4><p>Gagal pada suhu tinggi di mana kekasaran skala atom memicu hamburan difus dan saluran tak elastis.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung terhadap model DMM pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan AMM murni pada suhu ruang untuk antarmuka logam/dielektrik yang kasar secara atomik.</p>
  </details>
  <details>
  <summary><h3>C. Model Ketakcocokan Difus (DMM) pada suhu ruang dan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan batas berlawanan AMM: setiap fonon yang menabrak antarmuka kehilangan seluruh memori arah dan terbagi berdasarkan kerapatan keadaan DOS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koefisien transmisi difus $\alpha_{12}^{\text{DMM}}$ dan membandingkannya terhadap AMM (Swartz &amp; Pohl, 1989).</p>
  <h4>Poin bahasan</h4><p>Hamburan difus penuh pada antarmuka kasar; prinsip kesetimbangan terperinci; rasio kerapatan keadaan vibrasi sisi 1 dan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{12}^{\text{DMM}}(\omega) = \frac{\sum_j v_{2,j}^{-2}}{\sum_j v_{1,j}^{-2} + \sum_j v_{2,j}^{-2}}$ (dalam pendekatan Debye).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan kecepatan bunyi longitudinal dan transversal kedua material ke rumus DMM, lalu integrasikan terhadap fluks energi fonon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada antarmuka logam/semikonduktor seperti $\text{Al/Si}$ atau $\text{Au/Si}$, DMM memberikan taksiran orde besaran jauh lebih dekat ke eksperimen suhu ruang dibanding AMM, meski sering meleset faktor 2 karena mengabaikan hamburan tak elastis dan kualitas ikatan kimia. Latihan: mengapa $\alpha_{12}^{\text{DMM}} + \alpha_{21}^{\text{DMM}} = 1$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan peran kekuatan ikatan kimia antarmuka (kovalen vs. van der Waals).</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis batas AMM (subbab B).</p>
  <h4>Kesalahan umum</h4><p>Menganggap DMM selalu memberikan nilai eksak tanpa memperhitungkan kopling elektron-fonon di sisi logam maupun kualitas ikatan.</p>
  </details>
  <details>
  <summary><h3>D. Saluran tak elastis dan efek kekasaran ikatan kimia antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Mengapa banyak antarmuka dengan ketakcocokan suhu Debye tinggi (seperti $\text{Pb/intan}$) tetap menghantarkan panas melebihi prediksi DMM elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme hamburan multifonon antarmuka dan efek lapisan perantara tipis (interlayer) (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Pengukuran klasik pada antarmuka ber-rasio suhu Debye besar; jembatan akustik (*bridging layer*) berimpedansi antara; peran energi adhesi kimia.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_K^{\text{tot}} = G_K^{\text{el}} + G_K^{\text{inel}}$ (kontribusi elastis dan tak elastis).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperbaiki antarmuka ber-rasio $\Theta_{D,1}/\Theta_{D,2}$ sangat besar, sisipkan lapisan perekat tipis ($\sim 1$–$5\,\text{nm}$) dengan impedansi akustik menengah atau ikatan kovalen kuat (mis. Ti/Cr tipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan lapisan perekat titanium (Ti) setebal beberapa nanometer di antara film logam emas (Au) dan substrat silikon atau intan secara dramatis meningkatkan konduktansi termal $G_K$ hingga berkali-kali lipat akibat perbaikan ikatan kimia antarmuka. Latihan: sebutkan dua mekanisme fisis bagaimana lapisan Ti meningkatkan $G_K$.</p>
  <h4>Batas Cakupan</h4><p>Simulasi dinamika molekul (MD) atau AGF penuh tidak diturunkan langkah demi langkah.</p>
  <h4>Keterkaitan</h4><p>Kunci praktis rekayasa antarmuka termal pada chip Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penambahan lapisan tipis apa pun selalu menambah resistansi seri total tanpa mempertimbangkan perbaikan jembatan akustik.</p>
  </details>
  <details>
  <summary><h3>E. Kopling elektron-fonon di antarmuka logam-dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Proses dua langkah perpindahan panas dari elektron panas di logam menuju fonon di substrat isolator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketaksetimbangan elektron-fonon lokal dapat menimbulkan hambatan termal antarmuka tambahan pada film logam sangat tipis (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Model dua suhu (TTM); konduktansi elektron-fonon $g_{ep}$ di dalam logam; panjang kopling $L_{ep} = \sqrt{\kappa_e/g_{ep}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{K,\text{eff}} = R_{K,\text{ph-ph}} + \frac{1}{\sqrt{\kappa_e g_{ep}}}$ (estimasi orde pertama).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketebalan film logam terhadap panjang kopling $L_{ep}$ ($\sim 5$–$20\,\text{nm}$ pada banyak logam); bila tebal film tipis, evaluasi apakah kopling elektron-fonon menjadi hambatan seri tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada antarmuka logam-silikon atau logam-intan, panas yang dibawa elektron di dalam logam harus berpindah terlebih dahulu ke fonon logam sebelum melintasi antarmuka ke fonon isolator, menambah komponen hambatan termal efektif. Latihan: mengapa efek ini lebih terasa pada emas ($g_{ep}$ kecil) daripada platinum ($g_{ep}$ besar)?</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan pada rezim tunak/ekuilibrium kuasi.</p>
  <h4>Keterkaitan</h4><p>Penting bagi interpretasi data TDTR dengan transduser logam Al/Au (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran transduser elektron-fonon saat mengukur $G_K$ antarmuka logam ber-kopling lemah seperti Au/dielektrik.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh suhu terhadap resistansi Kapitza $R_K(T)$</h3></summary>
  <p><strong>Catatan:</strong> Transisi ketergantungan suhu dari hukum $R_K \propto T^{-3}$ di suhu sangat rendah menuju nilai mendekati konstan di atas suhu Debye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi perilaku kualitatif kurva $G_K(T)$ dari suhu kriogenik hingga suhu operasi chip ($300$–$500\,\text{K}$) (Swartz &amp; Pohl, 1989).</p>
  <h4>Poin bahasan</h4><p>Keterkaitan langsung dengan kapasitas panas kisi $C_V(T)$: di suhu rendah $G_K \propto T^3$; di suhu tinggi $G_K$ mendatar (*saturates*) karena seluruh mode elastis terisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_K(T) \approx \frac{1}{4} C_V(T) v_s \bar{\alpha}_{12}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $G_K(T)$ terhadap $T$: kenaikan di atas tren mendatar pada $T \gt \Theta_D$ mengindikasikan terbukanya kanal hamburan tak elastis multifonon.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada banyak antarmuka logam/dielektrik, $G_K$ meningkat cepat dari $10\,\text{K}$ hingga $150\,\text{K}$ mengikuti pertumbuhan $C_V(T)$, lalu berubah landai mendekati suhu ruang $300\,\text{K}$. Latihan: mengapa $G_K$ tidak turun menuju nol pada suhu tinggi?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transisi fasa struktural atau leleh antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan model AMM/DMM (Bab 11.B–C) dengan aplikasi kriogenik di Bab 20.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai $R_K$ suhu ruang saat memodelkan transfer panas perangkat kriogenik di suhu $4\,\text{K}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Simulasi Skala Atom: Dinamika Molekul dan Fungsi Green</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan gambaran praktis dua alat komputasi utama untuk memprediksi konduktivitas termal dan transmisi antarmuka pada nanostruktur: dinamika molekul (MD) dan Atomistic Green's Functions (AGF).</p>
  <details>
  <summary><h3>A. Dinamika molekul non-ekuilibrium (NEMD) untuk kawat nano dan film</h3></summary>
  <p><strong>Catatan:</strong> Metode langsung memasang termostat panas dan dingin di kedua ujung struktur dan mengukur gradien suhu keadaan tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktivitas termal efektif dari kemiringan profil suhu linear dan fluks panas pada simulasi NEMD (Chen, 2005) (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Algoritma Müller-Plathe atau termostat Langevin; lompatan suhu di ujung termostat; ketergantungan terbalik $1/\kappa(L) = 1/\kappa_\infty + c/L$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa = -\frac{Q}{A\,(dT/dx)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan simulasi hingga profil suhu mencapai keadaan tunak, buang daerah lompatan suhu dekat termostat saat mencocokkan gradien linier $dT/dx$, lalu ekstrapolasi plot $1/\kappa$ vs. $1/L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Plot $1/\kappa$ terhadap $1/L$ pada kawat nano Si panjang $10$–$100\,\text{nm}$ membentuk garis lurus yang memungkinkan pemisahan nilai batas balistik dan difusif. Latihan: mengapa NEMD klasik kurang akurat jauh di bawah suhu Debye $\Theta_D$?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan simulasi kuantum pada suhu rendah di mana statistik Bose-Einstein berbeda jauh dari ekwipartisi klasik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penyelesaian BTE numerik (Bab 3.D) tanpa asumsi waktu relaksasi.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik suhu tepat di sebelah termostat ke dalam regresi linier $dT/dx$ sehingga menaksir gradien terlalu curam.</p>
  </details>
  <details>
  <summary><h3>B. Metode Green-Kubo kesetimbangan (EMD)</h3></summary>
  <p><strong>Catatan:</strong> Ekstraksi seluruh komponen tensor konduktivitas termal dari fluktuasi arus panas pada kesetimbangan termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan dan tantangan konvergensi metode Green-Kubo dibanding NEMD (Cahill et al., 2003).</p>
  <h4>Poin bahasan</h4><p>Autokorelasi arus panas $\langle J(0)\cdot J(t)\rangle$; waktu korelasi dan panjang kotak simulasi periodik; tidak adanya lompatan suhu termostat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\alpha\beta} = \frac{V}{k_B T^2}\int_0^\infty \langle J_\alpha(0) J_\beta(t)\rangle\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan fungsi autokorelasi arus panas hingga mencapai daerah datar (*plateau*) konvergen dan rata-ratakan minimal beberapa lintasan acak independen untuk menekan derau statistik.</p>
  <h4>Contoh &amp; latihan</h4><p>EMD sangat efisien untuk kristal anisotropik dan padatan amorf tanpa memerlukan geometri panjang bervariasi, namun membutuhkan waktu simulasi panjang untuk kristal murni ber-$\Lambda$ panjang. Latihan: sebutkan satu keunggulan utama EMD atas NEMD untuk kristal kubik vs. satu kelemahan utamanya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fisis tanpa menulis kode sumber simulator MD tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding komputasi terhadap hasil NEMD (subbab A).</p>
  <h4>Kesalahan umum</h4><p>Memotong batas atas integral Green-Kubo terlalu dini pada saat autokorelasi masih berosilasi kuat.</p>
  </details>
  <details>
  <summary><h3>C. Atomistic Green's Functions (AGF) untuk antarmuka balistik</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan mekanika gelombang penuh untuk menghitung fungsi transmisi fonon spektral $\mathcal{T}(\omega)$ melintasi antarmuka atomik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja metode AGF dalam menghitung konduktansi termal antarmuka $G_K$ dalam batas harmonik (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Matriks gaya antar-atom (IFC) sisi kiri, daerah sambungan antarmuka, dan sisi kanan; fungsi transmisi Caroli $\mathcal{T}(\omega)$; statistik kuantum Bose-Einstein penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>$G_K(T) = \frac{1}{2\pi}\int_0^\infty \hbar\omega \mathcal{T}(\omega) \frac{\partial n(\omega,T)}{\partial T}\,d\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fungsi transmisi spektral $\mathcal{T}(\omega)$ dari matriks dinamik daerah antarmuka lalu integrasikan dengan bobot kapasitas panas mode untuk mendapatkan $G_K(T)$ yang sah di suhu rendah maupun tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari AMM/DMM kontinu, AGF menangkap langsung efek ketebalan lapisan perantara atomik dan geometri kekasaran presisi tingkat atom pada antarmuka $\text{Si/Ge}$. Latihan: mengapa AGF harmonik dasar mengabaikan hamburan tak elastis di suhu tinggi?</p>
  <h4>Batas Cakupan</h4><p>Derivasi aljabar matriks *self-energy* penuh melampaui cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menjembatani model AMM/DMM klasik (Bab 11) menuju desain antarmuka presisi atom.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan AGF harmonik murni pada suhu mendekati titik leleh tanpa memasukkan koreksi anharmonik.</p>
  </details>
  <details>
  <summary><h3>D. Pilihan potensial antar-atom: klasik empiris vs. MLIP</h3></summary>
  <p><strong>Catatan:</strong> Peran akurasi potensial gaya atom (Stillinger-Weber, Tersoff, hingga *machine learning interatomic potentials*) dalam keandalan prediksi $\kappa$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai trade-off kecepatan komputasi terhadap akurasi dispersi fonon dan anharmonisitas saat memilih potensial simulasi (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Potensial klasik empiris (SW, Tersoff untuk Si/Ge); kesalahan prediksi frekuensi optik atau kecepatan grup; kemajuan *MLIP* terlatih DFT.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif prediksi $\kappa_{\text{sim}}$ dibanding eksperimen curah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji terlebih dahulu apakah potensial yang dipilih mampu mereproduksi kurva dispersi fonon eksperimen dan $\kappa_{\text{curah}}(T)$ sebelum menerapkannya pada nanostruktur kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Potensial Tersoff pada Si terkadang memberikan perbedaan hingga 30–50% pada $\kappa_{\text{curah}}$ dibanding eksperimen karena ketidaktepatan suku anharmonik, sedangkan MLIP terlatih DFT memangkas selisih tersebut di bawah 10%. Latihan: mengapa verifikasi $\kappa_{\text{curah}}$ wajib dilakukan sebelum mensimulasikan kawat nano?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pelatihan jaringan saraf untuk MLIP.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan validasi teori DFPT di Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi kawat nano jutaan atom menggunakan potensial empiris yang tidak pernah divalidasi dispersi fononnya.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi kuantum dan pemilihan alat simulasi lintas skala</h3></summary>
  <p><strong>Catatan:</strong> Peta pemilihan antara MD, BTE, AGF, dan FEM sesuai ukuran sistem ($1\,\text{nm}$ hingga $1\,\text{cm}$) dan suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode simulasi termal paling efisien berdasarkan dimensi fisik struktur dan rezim transpor (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Skala $1$–$10\,\text{nm}$ (AGF/DFT/MD); skala $10\,\text{nm}$–$10\,\mu\text{m}$ (BTE/Monte Carlo); skala $&gt;10\,\mu\text{m}$ (FEM Fourier).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks panjang skala vs. metode numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode terkecil yang tetap menangkap fisika dominan; gunakan *multiscale coupling* (mis. $G_K$ dari AGF/MD sebagai syarat batas dalam simulasi BTE/FEM chip).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transistor FinFET $7\,\text{nm}$, simulasi chip skala penuh mustahil dijalankan dengan MD, sehingga tim riset mengekstrak $R_K$ dari MD/TDTR lalu memasukkannya ke pemodelan BTE/FEM piranti. Latihan: pilih metode paling tepat untuk memodelkan transpor panas melintasi sambungan $\text{Si/Ge}$ sepanjang $3\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok teori-simulasi sebelum masuk ke metrologi film tipis eksperimental (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori BTE (Bab 3), Kapitza (Bab 11), dan manajemen termal chip (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan geometri paket chip skala sentimeter menggunakan simulasi dinamika molekul atomistik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Metrologi Termal Skala Nano: TDTR, FDTR, dan Metode 3-Omega</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga teknik standar emas eksperimental untuk mengukur konduktivitas termal film tipis ($\kappa_\perp, \kappa_\parallel$) dan konduktansi antarmuka Kapitza ($G_K$).</p>
  <details>
  <summary><h3>A. Time-Domain Thermoreflectance (TDTR) dan prinsip pump-probe</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran peluruhan suhu permukaan film logam transduser pada skala waktu pikosekon hingga nanosekon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana rasio sinyal in-phase/out-of-phase ($-V_{\text{in}}/V_{\text{out}}$) pada TDTR memisahkan $G_K$ dan $\kappa$ (Cahill et al., 2003; 2014)</p>
  <h4>Poin bahasan</h4><p>Laser pulsa femtodetik pump dan probe; transduser Al/Au ($80$–$100\,\text{nm}$); modulasi MHz (*lock-in*); kedalaman penetrasi termal $d_p = \sqrt{\kappa/(\pi C_V f_{\text{mod}})}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_p = \sqrt{\frac{\kappa}{\pi C_V f_{\text{mod}}}}$ (panjang penetrasi termal, nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur rasio $-V_{\text{in}}/V_{\text{out}}$ terhadap waktu tunda $t_d$ (0–4 ns) lalu cocokkan dengan model difusi panas berlapis dalam ruang Hankel untuk mengekstrak $G_K$ dan $\kappa_\perp$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film $\text{SiO}_2$ ($\kappa \approx 1{,}4\,\text{W/(m\,K)}$, $C_V \approx 1{,}66\times 10^6\,\text{J/(m}^3\text{K)}$) dengan frekuensi modulasi $f_{\text{mod}} = 10\,\text{MHz}$, kedalaman penetrasi termalnya hanya $d_p \approx 164\,\text{nm}$, membuat TDTR sangat peka terhadap sifat lapisan ultra-tipis dan antarmuka. Latihan: hitung $d_p$ jika frekuensi modulasi diturunkan ke $1\,\text{MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan permukaan rata reflektif dan ketebalan lapisan transduser yang diukur akurat via pikosekon akustik.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat validasi utama nilai $G_K$ (Bab 11) dan $\kappa$ film tipis chip (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sensitivitas TDTR terhadap $\kappa$ dan $G_K$ sama besar tanpa memeriksa plot koefisien sensitivitas sebelum fitting.</p>
  </details>
  <details>
  <summary><h3>B. Frequency-Domain Thermoreflectance (FDTR) tanpa delay line</h3></summary>
  <p><strong>Catatan:</strong> Variasi termoreflektansi menggunakan laser gelombang kontinu termodulasi (CW) dengan penyapuan frekuensi luas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keunggulan operasional FDTR (mudah dioperasikan, frekuensi fleksibel) terhadap TDTR (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Laser CW dioda murah; penyapuan frekuensi dari $\text{kHz}$ hingga puluhan $\text{MHz}$; pengukuran pergeseran fase termal $\phi(f)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi(f) = \arg[\Delta T(f)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur pergeseran fase antara berkas pump dan probe di rentang frekuensi lebar; gunakan frekuensi rendah untuk menggali lapisan dalam/substrat dan frekuensi tinggi untuk mengisolasi antarmuka teratas.</p>
  <h4>Contoh &amp; latihan</h4><p>FDTR mampu memetakan pergeseran fase dari $10\,\text{kHz}$ hingga $50\,\text{MHz}$ dalam satu penyapuan cepat, ideal untuk pengukuran simultan $\kappa_\perp$, $\kappa_\parallel$, dan $G_K$ dengan mengganti ukuran berkas (*spot size*). Latihan: jelaskan mengapa memperkecil ukuran berkas laser meningkatkan sensitivitas terhadap $\kappa_\parallel$.</p>
  <h4>Batas Cakupan</h4><p>Rentang frekuensi maksimum dibatasi bandwidth detektor dan penguat *lock-in*.</p>
  <h4>Keterkaitan</h4><p>Pelengkap langsung bagi TDTR (subbab A) pada pengujian skala wafer.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi pergeseran fase intrinsik instrumen elektronik/optik saat kalibrasi awal.</p>
  </details>
  <details>
  <summary><h3>C. Metode 3-omega listrik untuk film tipis dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan strip kawat pemanas-sensor logam di permukaan sampel untuk mendeteksi respon suhu harmonik ketiga ($V_{3\omega}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konduktivitas termal film dielektrik $\kappa_f$ menggunakan metode selisih diferensial $3\omega$ (Cahill et al., 2003)</p>
  <h4>Poin bahasan</h4><p>Arus bolak-balik $I(\omega) \to$ panas $2\omega \to$ resistansi $2\omega \to$ tegangan $3\omega$; metode diferensial film vs. referensi substrat; bebas galat radiasi besar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_f = \frac{P}{2\pi L \kappa_f} \cdot \frac{h_f}{w}$ (aproksimasi 1D ketika lebar strip $2w \gg h_f$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $\Delta T$ terhadap $\ln(2\omega)$ pada sampel berfilm tipis dan sampel referensi tanpa film; selisih konstan kenaikan suhu memberikan resistansi seri $h_f/\kappa_f + R_K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Metode $3\omega$ menjadi acuan paling andal untuk film oksida/nitride setebal $50\,\text{nm}$–$10\,\mu\text{m}$ karena sinyal $V_{3\omega}$ hampir kebal terhadap kebocoran radiasi permukaan. Latihan: mengapa lebar strip pemanas $2w$ harus jauh lebih besar dari tebal film $h_f$ agar aliran panas murni 1D vertikal?</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan proses litografi mikro untuk mencetak jalur pemanas logam di atas sampel isolator listrik.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding bebas-optik bagi TDTR/FDTR.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus 1D diferensial untuk film tebal di mana lebar strip $2w$ sebanding atau lebih kecil daripada ketebalan film.</p>
  </details>
  <details>
  <summary><h3>D. Scanning Thermal Microscopy (SThM) untuk pemetaan spasial sub-100 nm</h3></summary>
  <p><strong>Catatan:</strong> Integrasi ujung jarum AFM termal untuk memetakan distribusi suhu hotspot dan ketidakhomogenan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan batas resolusi spasial dan kesulitan kalibrasi kontak ujung jarum-sampel pada SThM (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Ujung jarum AFM ber-termokopel/termistor; transfer panas parasitik melalui udara lembap (meniscus air); kebutuhan operasi vakum tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta x_{\text{SThM}} \sim 20$–$100\,\text{nm}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasi resistansi kontak jarum pada permukaan acuan ber-$\kappa$ diketahui, lalu pindai hotspot transistor dalam kondisi vakum agar jembatan air tidak mengaburkan citra suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>SThM modern di ruang vakum mampu menyelesaikan lokasi hotspot pada transistor FinFET berdimensi sub-100 nm jauh melampaui batas difraksi kamera inframerah biasa ($\sim 3$–$5\,\mu\text{m}$). Latihan: mengapa kamera inframerah konvensional gagal memetakan suhu kanal transistor nanometer?</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi suhu absolut masih menantang karena variasi gaya kontak mekanis jarum.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam diagnosis titik panas chip (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan peta tegangan mentah SThM sebagai suhu mutlak Kelvin tanpa mengkalibrasi hambatan kontak jarum-sampel.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan metode metrologi termal skala nano</h3></summary>
  <p><strong>Catatan:</strong> Panduan ringkas memilih TDTR, FDTR, 3-omega, jembatan mikro, atau SThM berdasarkan bentuk sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik pengukuran paling tepat dan meminimalkan ketidakpastian sistematis (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Kawat nano tunggal (jembatan mikro); film tipis berlapis/antarmuka (TDTR/FDTR); dielektrik tebal sedang (3-omega); peta hotspot perangkat hidup (SThM/mikro-Raman).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketidakpastian khas $\sim 5$–$15\%$ pada TDTR/$3\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi bentuk geometri sampel, transparansi optik, konduktivitas listrik, dan parameter utama ($G_K, \kappa_\perp, \kappa_\parallel$) sebelum menentukan teknik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur $G_K$ antarmuka $\text{GaN/SiC}$, TDTR paling unggul; untuk memetakan profil suhu piranti sedang beroperasi, gunakan SThM atau Raman termometri. Latihan: pilih metode terbaik untuk mengukur konduktivitas termal lapisan $\text{HfO}_2$ setebal $15\,\text{nm}$ di atas Si.</p>
  <h4>Batas Cakupan</h4><p>Menutup blok metrologi sebelum memasuki studi aplikasi manajemen termal chip (Bab 14–16).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 1–12 dengan validasi data laboratorium nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengukur $G_K$ antarmuka tunggal sub-nanometer menggunakan metode $3\omega$ pada frekuensi kHz rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Transpor Fonon dan Disipasi Panas pada Transistor Skala Nano</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan fisika fonon dengan sumber utama pembangkitan panas di dalam chip modern: interaksi elektron-fonon optik, pemanasan diri (self-heating), dan pembatasan daya perangkat.</p>
  <details>
  <summary><h3>A. Mekanisme pemanasan Joule non-lokal pada kanal transistor</h3></summary>
  <p><strong>Catatan:</strong> Mengapa puncak panas dalam transistor MOSFET/FinFET tidak merata di sepanjang kanal melainkan menumpuk di dekat ujung *drain*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rantai konversi energi: elektron panas $\to$ fonon optik (LO) $\to$ peluruhan anharmonik $\to$ fonon akustik (LA/TA) (Pop, 2010)</p>
  <h4>Poin bahasan</h4><p>Medan listrik tinggi di daerah pinch-off; waktu emisi fonon optik ($\sim 0{,}1\,\text{ps}$) vs. waktu peluruhan LO ke akustik ($\sim 1$–$10\,\text{ps}$); efek *phonon bottleneck* lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>$q''' = \mathbf{J}\cdot\mathbf{E}$ (disipasi lokal, namun terjadi penundaan ruang akibat lintasan bebas elektron).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan laju emisi energi ke cabang optik dan laju transfer energi dari cabang optik ke akustik untuk memprediksi lokasi dan besarnya puncak suhu lokal (*hotspot*).</p>
  <h4>Contoh &amp; latihan</h4><p>Di dalam transistor Si berkanal puluhan nanometer, energi kinetik elektron yang dipercepat di ujung *drain* dilepaskan sebagai fonon optik terlokalisasi berenergi $\sim 64\,\text{meV}$, menciptakan lonjakan suhu lokal ekstrem di area kurang dari $50\,\text{nm}$. Latihan: mengapa pemanasan maksimum tidak berada tepat di tengah kanal?</p>
  <h4>Batas Cakupan</h4><p>Model transportasi pembawa muatan Monte Carlo penuh berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal titik panas yang dikelola pada Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh panas langsung muncul seketika sebagai panas difusif merata di seluruh volume silikon kanal.</p>
  </details>
  <details>
  <summary><h3>B. Efek pemanasan diri (self-heating) pada arsitektur FinFET dan GAA</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana transisi dari MOSFET planar menuju FinFET dan *Gate-All-Around* (GAA) nanosheet memperparah kurungan termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembungkusan oksida $\text{SiO}_2$ ber-$\kappa$ rendah dan penyempitan fin menekan jalur pembuangan panas (Pop, 2010)</p>
  <h4>Poin bahasan</h4><p>Geometri fin sempit ($w_{\text{fin}} \lt 10\,\text{nm}$); isolasi dielektrik keliling ($\kappa_{\text{SiO}_2} \approx 1{,}4$ vs. $\kappa_{\text{Si}} \approx 148\,\text{W/(m\,K)}$); efek ukuran ganda pada fin tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{th}} = R_{\text{fin}} + R_{\text{K, ox}} + R_{\text{spread}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi penurunan $\kappa$ efektif di dalam fin akibat ketebalan sub-10 nm ditambah resistansi selubung oksida gerbang di ketiga sisi (FinFET) atau keempat sisi (GAA).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada transistor GAA nanosheet setebal $5$–$8\,\text{nm}$, konduktivitas termal efektif silikon di dalam lembar nano turun drastis ke sekitar $10$–$25\,\text{W/(m\,K)}$ dan terkurung penuh oleh dielektrik gerbang, memicu lonjakan suhu operasi yang mempercepat degradasi keandalan perangkat. Latihan: mengapa GAA nanosheet lebih rentan terhadap *self-heating* dibanding MOSFET planar lama?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika fonon dan resistansi termal struktural, bukan perancangan tata letak sirkuit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hasil film tipis dan kawat nano (Bab 2 &amp; 7) ke perangkat elektronik modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai konduktivitas termal silikon curah $148\,\text{W/(m\,K)}$ saat menghitung suhu puncak kanal GAA nanosheet setebal $6\,\text{nm}$.</p>
  </details>
  <details>
  <summary><h3>C. Dampak kenaikan suhu lokal terhadap mobilitas dan keandalan chip</h3></summary>
  <p><strong>Catatan:</strong> Umpan balik elektro-termal positif: kenaikan suhu meningkatkan hamburan fonon, menurunkan mobilitas pembawa, dan memperpendek umur interkoneksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penurunan arus *drive* dan percepatan kegagalan elektromigrasi akibat kenaikan suhu lokal (*hotspot*) (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Ketergantungan mobilitas $\mu(T) \propto T^{-\alpha}$; hukum Arrhenius laju degradasi/elektromigrasi ($\propto e^{-E_a/k_B T}$); kebocoran arus statis.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTTF} \propto J^{-n} \exp\left(\frac{E_a}{k_B T}\right)$ (persamaan Black untuk keandalan interkoneksi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan kenaikan suhu lokal $\Delta T_{\text{hotspot}}$ ke persamaan Black untuk melihat penurunan eksponensial umur pakai rata-rata menuju kegagalan (MTTF).</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan suhu hotspot sebesar $10$–$15^\circ\text{C}$ di atas nilai rancangan dapat memangkas umur pakai interkoneksi logam (elektromigrasi) hingga separuhnya sekaligus meningkatkan arus bocor statis secara eksponensial. Latihan: mengapa suhu hotspot lebih kritis daripada suhu rata-rata paket chip?</p>
  <h4>Batas Cakupan</h4><p>Analisis statistik keandalan manufaktur chip berada di luar cakupan teks.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan urgensi manajemen termal skala nano (Bab 15–16).</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau batas suhu maksimum kemasan luar (case temperature) tanpa memodelkan lonjakan suhu mikroskopis di dalam kanal transistor.</p>
  </details>
  <details>
  <summary><h3>D. Transistor daya lebar-celah pita (GaN dan SiC)</h3></summary>
  <p><strong>Catatan:</strong> Tantangan pembuangan kerapatan fluks panas ekstrem ($&gt;1000\,\text{W/cm}^2$) pada piranti elektronika daya HEMT AlGaN/GaN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan peran resistansi Kapitza pada antarmuka GaN/Si, GaN/SiC, dan GaN/intan dalam meredam suhu puncak (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Kerapatan fluks panas ekstrem di saluran 2DEG; perbandingan konduktivitas substrat Si ($148$), SiC ($370$–$490$), dan intan ($\sim 1500$–$2000\,\text{W/(m\,K)}$); peran lapisan nukleasi AlN ber-$R_K$ tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{\text{int}} = q'' R_K$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lompatan suhu di antarmuka untuk kerapatan daya $q'' = 1000\,\text{W/cm}^2 = 10^7\,\text{W/m}^2$ across berbagai nilai $R_K$ lapisan nukleasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fluks hotspot $1000\,\text{W/cm}^2$ ($10^7\,\text{W/m}^2$), antarmuka ideal dengan $R_K = 1{,}0\times 10^{-8}\,\text{m}^2\text{K/W}$ memberi lompatan $\Delta T = 0{,}10\,\text{K}$, sedangkan antarmuka terdegradasi dengan $R_K = 5{,}0\times 10^{-8}$ memberi $0{,}50\,\text{K}$; pada hotspot puncak transistor lokal ($10^8$–$10^9\,\text{W/m}^2$), $\Delta T$ melonjak mencapai puluhan Kelvin! Latihan: hitung $\Delta T$ jika $q'' = 5\times 10^8\,\text{W/m}^2$ dan $R_K = 3\times 10^{-8}\,\text{m}^2\text{K/W}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan modul inverter daya makroskopis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung resistansi Kapitza (Bab 11) ke piranti daya modern.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan substrat intan otomatis menyelesaikan panas GaN bila lapisan perekat/nukleasi amorf di antaranya memiliki $R_K$ sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Interkoneksi logam skala nano: hamburan elektron dan disipasi panas</h3></summary>
  <p><strong>Catatan:</strong> Efek ukuran ganda pada kabel interkoneksi tembaga (Cu) selebar sub-30 nm: lonjakan resistivitas listrik dan penurunan konduktivitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan hukum Wiedemann-Franz dan hamburan batas butir/dinding pada interkoneksi mikroelektronika (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Lapisan barrier TaN/TiN ber-$\kappa$ rendah; pemanasan Joule kabel interkoneksi; peralihan panas ke dielektrik *low-$k$* berpori di sekitarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_e = L_0 \sigma T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan $\kappa_e$ saat resistivitas kabel Cu naik akibat hamburan dinding/batas butir pada lebar $w \lt 30\,\text{nm}$, lalu evaluasi dampaknya terhadap pembuangan panas ke dielektrik *low-$k$*.</p>
  <h4>Contoh &amp; latihan</h4><p>Dielektrik berpori *low-$k$* ($\kappa \approx 0{,}2$–$0{,}5\,\text{W/(m\,K)}$) yang dipasang untuk menurunkan kapasitansi parasitik justru bertindak sebagai selimut isolator termal bagi interkoneksi atas. Latihan: mengapa penurunan konstanta dielektrik hampir selalu berbanding lurus dengan penurunan konduktivitas termal?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mekanisme elektromigrasi kimiawi tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian sumber panas piranti sebelum masuk ke strategi manajemen termal chip pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganalisis pembuangan panas chip hanya dari sisi substrat silikon bawah tanpa memperhitungkan jaringan interkoneksi dan dielektrik *low-$k$* atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Manajemen Termal Chip dan Strategi Penyebaran Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan strategi rekayasa termal pada tingkat die dan kemasan chip: penyebar panas (*heat spreader*), tumpukan 3D-IC, pendinginan mikrofluida terintegrasi, dan antarmuka termal (TIM).</p>
  <details>
  <summary><h3>A. Hierarki resistansi termal dari junction hingga lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan anggaran resistansi termal seri: kanal transistor $\to$ die Si $\to$ antarmuka (TIM) $\to$ *heat spreader* $\to$ pendingin udara/cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi hambatan dominan (*bottleneck*) menggunakan rangkaian ekuivalen resistansi termal satu dimensi (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Resistansi *junction-to-case* ($R_{jc}$), *case-to-sink* ($R_{cs}$), dan *sink-to-ambient* ($R_{sa}$); dominasi resistansi penyebaran dan antarmuka pada kerapatan daya tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_j - T_a = P (R_{\text{nanoscale}} + R_{\text{spread}} + R_{\text{TIM}} + R_{\text{sink}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung persentase kontribusi masing-masing segmen terhadap total $\Delta T$ agar upaya rekayasa difokuskan pada hambatan terbesar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada prosesor berdaya $200\,\text{W}$ dengan hotspot $1000\,\text{W/cm}^2$, perbaikan pendingin eksternal sebesar $50\%$ tidak akan menurunkan suhu *hotspot* kanal secara berarti bila resistansi penyebaran lokal dan TIM mendominasi selisih suhu di dalam die. Latihan: jelaskan perbedaan strategi menurunkan suhu rata-rata die vs. suhu puncak *hotspot*.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fisika antarmuka dan penyebaran skala mikro/nano; desain kipas atau radiator eksternal di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks perangkat Bab 14 dengan solusi material Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Berinvestasi pada pendingin cair eksternal berukuran raksasa untuk memadamkan *hotspot* sub-mikrometer yang terkunci di bawah lapisan oksida isolasi.</p>
  </details>
  <details>
  <summary><h3>B. Hambatan penyebaran panas (spreading resistance) kuasi-balistik</h3></summary>
  <p><strong>Catatan:</strong> Mengapa rumus hambatan penyebaran Kennedy/Fourier klasik meremehkan kenaikan suhu untuk sumber panas seukuran $\Lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koreksi resistansi penyebaran pada substrat silikon dan intan untuk ukuran hotspot sub-mikrometer (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Rumus Fourier $R_{\text{spread}} = 1/(4\kappa r_h)$ untuk sumber sirkular radius $r_h$; koreksi kuasi-balistik saat $r_h \sim \Lambda$; keunggulan *heat spreader* intan.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{spread, eff}} = \frac{1}{4\kappa_{\text{eff}}(r_h) r_h}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti $\kappa_{\text{curah}}$ dengan $\kappa_{\text{eff}}(r_h)$ yang telah memperhitungkan supresi fonon lintasan bebas panjang di bawah radius $r_h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sumber panas radius $r_h = 100\,\text{nm}$ di atas Si, sebagian besar fonon akustik pembawa panas bergerak balistik melewati zona panas tanpa menyebarkan energi, meningkatkan $R_{\text{spread}}$ secara nyata dibanding nilai prediksi Fourier. Latihan: mengapa efek kuasi-balistik pada *spreading resistance* lebih besar di intan murni daripada di $\text{SiO}_2$?</p>
  <h4>Batas Cakupan</h4><p>Model analitis 3D penuh memerlukan bantuan simulasi BTE (Bab 3.C).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori BTE (Bab 3.C) dengan rekayasa *heat spreader* chip.</p>
  <h4>Kesalahan umum</h4><p>Menganggap *heat spreader* ber-$\kappa$ sangat tinggi menghilangkan seluruh efek kuasi-balistik pada radius hotspot $50\,\text{nm}$.</p>
  </details>
  <details>
  <summary><h3>C. Tantangan termal pada tumpukan chip 3D-IC dan Through-Silicon Via</h3></summary>
  <p><strong>Catatan:</strong> Penumpukan beberapa lapis die logika/memori secara vertikal melipatgandakan kerapatan daya per satuan luas jejak (footprint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jalur perpindahan panas vertikal melalui *Through-Silicon Via* (TSV) dan lapisan perekat tipis (*inter-die bonding*) (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Efek tumpukan panas antar-lapisan aktif; peran TSV tembaga sebagai pipa panas vertikal; resistansi lapisan oksida isolasi tipis di sekitar TSV.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{eff}, \perp}$ komposit TSV tembaga dalam die silikon + perekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resistansi vertikal efektif satu lapisan 3D-IC sebagai kombinasi paralel jalur Si/perekat dan jalur TSV tembaga beserta hambatan antarmuka *liner* oksidanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Penempatan TSV tembaga terarah di dekat area hotspot lapisan atas dapat mengurangi lonjakan suhu puncak die secara signifikan, asalkan resistansi lapisan perekat dan antarmuka *liner* tidak terlalu tinggi. Latihan: mengapa penataan daya dinamis (thermal-aware floorplanning) penting pada chip 3D-IC?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan arsitektur komunikasi memori HBM.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung model antarmuka seri (Bab 11) dan konduksi anisotropik (Bab 2.E).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan resistansi lapisan oksida tipis *liner* di dinding TSV sehingga menaksir efektivitas pendinginan vertikal terlalu optimis.</p>
  </details>
  <details>
  <summary><h3>D. Material Antarmuka Termal (TIM) dan komposit nanostruktur</h3></summary>
  <p><strong>Catatan:</strong> Mengapa celah udara mikroskopis di antara die dan *heat spreader* harus diisi TIM berkonduktivitas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran batas resistansi kontak ($R_c$) dibanding konduktivitas curah ($\kappa_{\text{TIM}}$) pada ketebalan garis perekat (BLT) (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>BLT (*bond line thickness*); pasta termal, solder logam cair, dan komposit nanostruktur; persamaan $R_{\text{TIM}} = \text{BLT}/\kappa_{\text{TIM}} + R_{c1} + R_{c2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{TIM}} = \frac{\text{BLT}}{\kappa_{\text{TIM}}} + R_{c1} + R_{c2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi TIM tidak hanya dengan menaikkan $\kappa_{\text{TIM}}$, tetapi juga menekan BLT sekecil mungkin dan mengurangi $R_{c1}, R_{c2}$ melalui pembasahan permukaan yang baik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasta termal komposit berpengisi nanopartikel, jika kontak antarmuka dengan permukaan chip kasar, suku $R_{c1}+R_{c2}$ dapat mendominasi lebih dari separuh $R_{\text{TIM}}$ total meskipun $\kappa_{\text{TIM}}$ tinggi. Latihan: berapa kali lipat penghematan resistansi jika BLT dipangkas dari $50\,\mu\text{m}$ ke $10\,\mu\text{m}$ (dengan asumsi $R_c$ kecil)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia perekat polimer atau ketahanan siklus termal jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan kajian Kapitza (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memilih TIM hanya berdasarkan angka $\kappa$ katalog tanpa memeriksa BLT minimum dan kualitas pembasahan antarmuka.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan aktif: pendinginan termoelektrik terlokalisasi dan mikrofluida</h3></summary>
  <p><strong>Catatan:</strong> Strategi membawa pendingin langsung ke dalam die silikon (embedded cooling) untuk mengatasi batas konduksi padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pendinginan mikrofluida terintegrasi pada belakang die vs. pendingin termoelektrik mikro (micro-TEC) untuk pemadaman *hotspot* (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Saluran mikrofluida langsung di belakang chip (*backside microfluidic cooling*); micro-TEC untuk menekan suhu puncak lokal secara selektif; kendala *pumping power*.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta T_{\text{maks}}$ reduksi hotspot vs. daya parasitik pompa/TEC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kapan pendinginan pasif padat tidak lagi memadai (fluks lokal $&gt;500$–$1000\,\text{W/cm}^2$) dan integrasi pendinginan aktif mikrofluida menjadi keharusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukiran saluran mikrofluida langsung ke bagian belakang substrat silikon memangkas jalur resistansi termal antarmuka TIM dan menurunkan suhu junction prosesor secara drastis dibanding pendingin luar biasa. Latihan: sebutkan satu keunggulan dan satu tantangan utama *microfluidic cooling* langsung di dalam chip.</p>
  <h4>Batas Cakupan</h4><p>Mekanika fluida perpindahan panas konvektif dua fasa tidak dibahas secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan rekayasa termal chip sebelum meninjau material canggih Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan daya pompa tambahan atau beban panas Joule balik yang dihasilkan oleh micro-TEC ketika dipasang pada hotspot.</p>
  </details>
  <details>
  <summary><h3>F. Rekapitulasi metrik efisiensi pendinginan: COP dan hambatan termal</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan objektif solusi pendinginan pasif dan aktif dari sisi daya parasitik dan kenaikan suhu junction.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung *coefficient of performance* (COP) atau rasio pengurangan $\Delta T$ per watt daya tambahan pada sistem pendingin chip (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Pendinginan pasif (*heat spreader*, TIM) tanpa daya listrik tambahan vs. pendinginan aktif (mikrofluida, TEC); trade-off ruang dan keandalan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{COP} = Q_{\text{dingin}} / P_{\text{aktif}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan setiap kandidat solusi termal dengan menghitung penurunan $\Delta T_{\text{maks}}$ yang dicapai per tambahan biaya volume dan daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pusat data berkapasitas besar, memotong resistansi antarmuka $R_{\text{TIM}}$ sebesar $30\%$ secara pasif sering memberikan penghematan energi pendinginan jauh lebih besar dibanding menaikkan daya pompa fluida. Latihan: mengapa solusi pasif di dekat die selalu diprioritaskan sebelum menambah pendingin aktif eksternal?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis biaya modal (CAPEX) fasilitas pusat data.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi rekayasa sistem termal chip di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan daya pendinginan aktif secara ekstrem untuk mengkompensasi TIM yang buruk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Material Penyebar Panas Canggih dan Rekayasa Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini meninjau kandidat material penghantar panas ekstrem—intan, boron arsenida kubik (c-BAs), SiC, dan AlN—serta rekayasa antarmuka untuk menghubungkannya ke silikon atau GaN.</p>
  <details>
  <summary><h3>A. Kriteria konduktivitas termal ultra-tinggi Slack</h3></summary>
  <p><strong>Catatan:</strong> Empat aturan kristalografi klasik Slack yang memprediksi material non-logam dengan konduktivitas termal tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa intan, c-BN, dan c-BAs memiliki konduktivitas termal kisi luar biasa tinggi (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Massa atom ringan; ikatan kovalen sangat kuat ($\Theta_D$ tinggi); struktur kristal sederhana (sedikit atom/sel primitif); anharmonisitas rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{Slack}} \propto \frac{\bar{M} \delta \Theta_D^3}{\gamma^2 T n^{2/3}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan keempat kriteria Slack untuk menyaring kandidat material penyebar panas baru sebelum pengujian eksperimental atau perhitungan DFPT.</p>
  <h4>Contoh &amp; latihan</h4><p>Intan memenuhi keempat kriteria dengan sempurna ($\kappa \approx 2000\,\text{W/(m\,K)}$), sedangkan penemuan boron arsenida kubik (c-BAs, $\kappa \approx 1000$–$1300\,\text{W/(m\,K)}$) menambahkan syarat kelima berupa celah pita fonon akustik-optik lebar yang menghambat hamburan tiga-fonon. Latihan: mengapa senyawa ionik kompleks dengan 20 atom per sel hampir pasti ber-$\kappa$ rendah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup mekanisme konduksi panas elektronik pada logam murni seperti perak atau tembaga.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan seleksi material penyebar panas di subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap massa atom ringan saja menjamin $\kappa$ tinggi tanpa memeriksa celah pita fonon dan anharmonisitas kisi.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi intan pada silikon dan GaN untuk peredaman hotspot</h3></summary>
  <p><strong>Catatan:</strong> Tantangan pertumbuhan film intan polikristalin (CVD) langsung di atas substrat elektronik tanpa lapisan antarmuka amorf tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pengaruh ukuran butir film intan CVD dan resistansi batas nukleasi ($R_K$) terhadap efektivitas penyebaran panas (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Zona nukleasi berbutir halus ber-$\kappa$ rendah dekat antarmuka; pertumbuhan kolom polikristalin; trade-off antara $\kappa$ film intan vs. $R_K$ lapisan perekat.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{eff}} = R_K + \int_0^h \frac{dz}{\kappa_{\text{intan}}(z)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketebalan lapisan nukleasi amorf awal diminimalkan dan ukuran butir kolumnar cukup besar agar $\kappa$ vertikal mendekati nilai intan kristal tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun intan kristal tunggal memiliki $\kappa \approx 2000\,\text{W/(m\,K)}$, film tipis intan polikristalin setebal $&lt;1\,\mu\text{m}$ dapat memiliki $\kappa$ efektif jauh di bawah $500\,\text{W/(m\,K)}$ akibat hamburan batas butir dan lapisan nukleasi awal. Latihan: mengapa orientasi butir kolumnar menghasilkan $\kappa_\perp &gt; \kappa_\parallel$ pada film intan CVD?</p>
  <h4>Batas Cakupan</h4><p>Prosedur kimia plasma CVD tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan studi HEMT GaN-on-Diamond dari Bab 14.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan film intan CVD sub-mikrometer langsung memiliki konduktivitas termal $2000\,\text{W/(m\,K)}$ merata di seluruh ketebalan.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka berikatan kovalen vs. van der Waals (peran *interlayer*)</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan konduktansi Kapitza $G_K$ antara kontak kovalen epitaksial kuat dan kontak van der Waals lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rentang nilai $G_K$ yang realistis untuk rekayasa antarmuka termal chip (Swartz &amp; Pohl, 1989).</p>
  <h4>Poin bahasan</h4><p>Antarmuka kovalen/epitaksial ($G_K \sim 100$–$500\,\text{MW/(m}^2\text{K)}$); antarmuka van der Waals ($G_K \sim 10$–$50\,\text{MW/(m}^2\text{K)}$); peran molekul penghubung (SAM).</p>
  <h4>Definisi &amp; notasi</h4><p>$G_K = 1/R_K$ dalam $\text{MW/(m}^2\text{K)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $G_K$ target dengan persyaratan fluks panas piranti; jika kontak van der Waals terlalu lemah, pertimbangkan aktivasi kimia permukaan atau lapisan perekat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Antarmuka epitaksial $\text{Si/Ge}$ atau $\text{TiN/MgO}$ mencapai $G_K &gt; 200\,\text{MW/(m}^2\text{K)}$, sedangkan antarmuka lemah seperti logam di atas polimer atau oksida tak teraktivasi kerap jatuh di bawah $30\,\text{MW/(m}^2\text{K)}$. Latihan: ubah $G_K = 250\,\text{MW/(m}^2\text{K)}$ ke satuan resistansi Kapitza $R_K$ ($\text{m}^2\text{K/W}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup antarmuka cair-padat atau pendidihan mikrofluida.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Kapitza (Bab 11) ke praktik penyambungan material canggih.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan dua permukaan datar hasil pemolesan yang sekadar ditempelkan memiliki $G_K$ setara dengan antarmuka epitaksial kovalen.</p>
  </details>
  <details>
  <summary><h3>D. Rekayasa gradasi komposisi (graded interfaces) sebagai jembatan impedansi</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan lapisan transisi bergradasi dari material A ke B untuk memuluskan perubahan impedansi akustik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan lapisan gradasi meningkatkan transmisi fonon dibanding antarmuka tajam tunggal (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Lapisan gradasi $\text{Si}_{1-x}\text{Ge}_x$; pencocokan impedansi bertahap vs. hamburan paduan (*alloy scattering*) di dalam lapisan transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Trade-off $R_{\text{gradasi}} = R_{\text{alloy}} + R_{K,\text{berkurang}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan lapisan gradasi cukup tipis agar tambahan resistansi hamburan paduan di dalamnya tidak melebihi penghematan penurunan $R_K$ antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Optimasi ketebalan lapisan transisi bergradasi berhasil meningkatkan $G_K$ efektif di sejumlah sistem semikonduktor-oksida, tetapi pada ketebalan berlebih hamburan paduan justru mulai merugikan aliran panas. Latihan: mengapa hamburan paduan memiliki puncak efektivitas menghambat fonon frekuensi tinggi?</p>
  <h4>Batas Cakupan</h4><p>Model optimasi profil gradien kontinu kompleks berada di luar cakupan teks.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan rekayasa antarmuka padat-padat.</p>
  <h4>Kesalahan umum</h4><p>Menambah ketebalan lapisan paduan perantara tanpa batas dengan harapan impedansi akustik semakin mulus.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan terhadap material 2D (grafena dan h-BN)</h3></summary>
  <p><strong>Catatan:</strong> Catatan singkat batas disiplin antara buku ini (titik kuantum, kawat nano, chip) dan cabang Nanosains dan Nanomaterial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan peran grafena dan h-BN secara tepat sebagai pembanding kontekstual tanpa mengulang materi cabang lain (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Rujukan ringkas terhadap $\kappa_\parallel$ tinggi pada grafena dan sifat isolator h-BN; fokus utama tetap pada fonon 0D/1D, efek ukuran Si/semikonduktor, dan manajemen termal chip.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan cabang Fisika Zat Padat dan Material vs. Nanosains dan Nanomaterial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika desain chip melibatkan penyebar panas lembaran 2D grafena/h-BN, rujuk ke literatur khusus cabang Nanosains untuk interaksi fonon lentur ZA dan efek substrat 2D.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai catatan perbandingan, meskipun grafena bebas memiliki konduktivitas termal sejajar bidang sangat tinggi, saat menempel pada substrat $\text{SiO}_2$ performanya turun drastis akibat hamburan antarmuka—selaras dengan prinsip resistansi Kapitza di Bab 11. Latihan: sebutkan satu alasan mengapa grafena bukan pengganti langsung substrat struktural tebal pada piranti daya tinggi.</p>
  <h4>Batas Cakupan</h4><p>Secara eksplisit TIDAK membahas teori fonon grafena lebih lanjut sesuai Batas Cakupan Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin anti-duplikasi lintas cabang sesuai pedoman repository.</p>
  <h4>Kesalahan umum</h4><p>Mengulang secara panjang lebar dispersi fonon grafena atau tabung karbon nano di dalam buku titik kuantum dan kawat nano.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Ukuran pada Kapasitas Panas, Ekspansi Termal, dan Sifat Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi fokus utama konduktivitas termal dengan mengulas bagaimana batas nanometer dan rasio $S/V$ tinggi turut mengubah kapasitas panas $C_V(T)$, suhu leleh, serta modulus elastik.</p>
  <details>
  <summary><h3>A. Penyimpangan kapasitas panas $C_V(T)$ nanostruktur dari hukum Debye $T^3$</h3></summary>
  <p><strong>Catatan:</strong> Peran mode permukaan berfrekuensi rendah dan dimensi efektif ($d=0, 1, 2$) terhadap pertumbuhan $C_V(T)$ di suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan hukum skala kapasitas panas suhu rendah untuk kawat nano 1D ($C_V \propto T$), pelat 2D ($C_V \propto T^2$), dan curah 3D ($C_V \propto T^3$) (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Kontribusi mode permukaan; penurunan energi vibrasi rata-rata atom permukaan; celah kuantisasi rendah pada titik kuantum 0D.</p>
  <h4>Definisi &amp; notasi</h4><p>$C_V(T) \propto T^D$ untuk fonon akustik linier dalam dimensi $D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kemiringan plot $\ln C_V$ terhadap $\ln T$ di suhu rendah; transisi dari $T^3$ menuju $T^1$ (atau pelemahan eksponensial pada QD 0D) menandai peralihan dimensi efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nanopartikel logam dan semikonduktor berdiameter $&lt;10\,\text{nm}$, kapasitas panas spesifik pada suhu rendah terukur sedikit lebih tinggi daripada curah karena melemahnya ikatan atom permukaan (penurunan suhu Debye efektif permukaan). Latihan: bagaimana perilaku $C_V(T)$ pada titik kuantum terisolasi saat $k_B T$ jauh lebih kecil daripada energi mode akustik Lamb terendah?</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kontribusi elektronik Schottky atau magnetik pada kapasitas panas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 15 dengan Buku 10 (Kapasitas Panas).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan nilai kapasitas panas volumetrik $C_V$ curah selalu tepat untuk titik kuantum berukuran $2$–$3\,\text{nm}$ di suhu kriogenik.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan titik leleh skala nano (Persamaan Gibbs-Thomson)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa nanopartikel dan kawat nano sangat tipis meleleh jauh di bawah suhu leleh material curah akibat dominasi energi permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran suhu leleh $\Delta T_m$ nanopartikel sebagai fungsi diameter $d$ (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Rasio atom permukaan kurang terkoordinasi; energi antarmuka padat-cair $\gamma_{sl}$; stabilitas termal nanopartikel dalam aplikasi suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta T_m}{T_m^0} = -\frac{4 \gamma_{sl}}{\Delta H_f \rho_s d}$ (partikel bola bebas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio penurunan suhu leleh terhadap $1/d$; pastikan suhu operasi chip atau sintering nanostruktur berada jauh di bawah $T_m(d)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada nanopartikel emas atau timah berdiameter $3$–$5\,\text{nm}$, titik leleh turun ratusan derajat di bawah nilai curah, dimanfaatkan dalam sintering suhu rendah pasta perak/tembaga untuk kemasan elektronik (TIM/interkoneksi). Latihan: mengapa efek Gibbs-Thomson hampir tak teramati pada butir berukuran $1\,\mu\text{m}$?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada partikel bebas; partikel yang tertanam di matriks kaku dapat mengalami kenaikan titik leleh (*superheating*).</p>
  <h4>Keterkaitan</h4><p>Penting bagi batas kestabilan termal nanostruktur pada aplikasi suhu tinggi Bab 9 &amp; 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu leleh curah sebagai batas aman pemrosesan termal untuk nanopartikel diameter sub-5 nm.</p>
  </details>
  <details>
  <summary><h3>C. Pelunakan modulus elastik dan perubahan kecepatan bunyi skala nano</h3></summary>
  <p><strong>Catatan:</strong> Pengaruh tegangan permukaan (*surface stress*) dan pelunakan ikatan luar terhadap konstanta elastik efektif kawat nano tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan efek permukaan meningkatkan atau menurunkan modulus Young efektif $E_{\text{eff}}$ kawat nano (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Modulus elastik permukaan $S_e$; rasio $S_e/(E_0 d)$; penyimpangan teramati umumnya pada $d \lt 30\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\text{eff}} = E_0 + \frac{4 S_e}{d}$ (untuk kawat nano silinder).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda parameter permukaan $S_e$ dan bandingkan koreksi terhadap nilai curah $E_0$ untuk menilai stabilitas mekanis jembatan mikro atau fin transistor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelunakan elastik di dekat permukaan turut menurunkan kecepatan bunyi efektif $v_s$, yang secara tak langsung memperkuat penurunan konduktivitas termal kawat nano ultra-tipis melalui suku $v_g^2$. Latihan: mengapa efek modulus permukaan dapat diabaikan untuk kawat berdiameter $500\,\text{nm}$?</p>
  <h4>Batas Cakupan</h4><p>Pengaruh dislokasi dan cacat internal tidak dibahas dalam model ideal ini.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan perubahan kecepatan grup fonon (Bab 7.B).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan konstanta elastik kawat nano $5\,\text{nm}$ identik dengan wafer curah.</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi termal dan tegangan antarmuka pada kemasan chip</h3></summary>
  <p><strong>Catatan:</strong> Ketidakcocokan koefisien ekspansi termal (CTE mismatch) antara Si, GaN, intan, tembaga, dan oksida selama siklus panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan termal elastis akibat perbedaan CTE di antarmuka lapisan tipis chip (Pop, 2010).</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi termal linier $\alpha$; tegangan termal $\sigma = E \Delta\alpha \Delta T$; risiko delaminasi dan retak mikro yang merusak $G_K$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{th}} \approx \frac{E_f}{1 - \nu_f} (\alpha_f - \alpha_s) \Delta T$ (film tipis pada substrat tebal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selisih $\Delta\alpha$ pada antarmuka material penyebar panas (mis. Cu vs. Si) dan pastikan siklus termal tidak memicu delaminasi yang melonjakkan $R_K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketidakcocokan CTE besar antara tembaga ($\alpha \approx 16{,}5\times 10^{-6}\,\text{K}^{-1}$) dan silikon ($2{,}6\times 10^{-6}\,\text{K}^{-1}$) dapat memicu retak kelelahan pada sambungan TIM maupun TSV selama ribuan siklus daya. Latihan: mengapa SiC atau AlN lebih cocok secara termomekanis terhadap Si/GaN dibanding Cu?</p>
  <h4>Batas Cakupan</h4><p>Analisis plastisitas dan creep mekanik solder tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat termal anharmonik ke keandalan fisik kemasan chip Bab 15–16.</p>
  <h4>Kesalahan umum</h4><p>Memilih penyebar panas hanya berdasarkan nilai $\kappa$ tanpa memeriksa kecocokan CTE terhadap substrat semikonduktor.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis kopling termo-mekanik pada nanostruktur</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bagaimana efek ukuran memengaruhi konduktivitas termal, kapasitas panas, elastisitas, dan kestabilan fasa secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi desain nanostruktur secara holistik menggunakan empat indikator termomekanik sekaligus (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Keseimbangan antara $\kappa$, $C_V$, $E_{\text{eff}}$, dan $T_m(d)$ pada rentang $d = 2$–$100\,\text{nm}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks sifat termomekanik skala nano.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan rekayasa penurunan $\kappa$ (mis. lewat kekasaran atau porositas) tidak menurunkan kekuatan mekanik atau titik leleh hingga melampaui batas operasi perangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kawat nano termoelektrik Si berdiameter $50\,\text{nm}$, titik leleh dan kapasitas panas masih mendekati curah sementara $\kappa$ sudah turun hingga 100 kali lipat—titik temu rekayasa yang sangat optimal. Latihan: jelaskan trade-off termomekanik saat ukuran pori pada nanomesh diperbesar melampaui $70\%$ porositas.</p>
  <h4>Batas Cakupan</h4><p>Menutup kajian sifat pendukung sebelum beralih ke blok diagnostik, artefak, dan studi kasus (Bab 18–20).</p>
  <h4>Keterkaitan</h4><p>Menautkan kembali Bab 1–16 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Mendesain struktur termal berkinerja ekstrem dengan mengabaikan kerapuhan mekanik dan siklus kelelahan CTE.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Batas Model, Artefak Eksperimental, dan Daftar Periksa Metrologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kesalahan pemodelan dan artefak pengukuran yang paling sering terjadi dalam riset fonon skala nano serta cara mendeteksinya sebelum publikasi.</p>
  <details>
  <summary><h3>A. Artefak kontak dan radiasi dalam pengukuran kawat nano tunggal</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi tanda-tanda dominasi resistansi kontak $R_c$ dan kebocoran panas radiasi latar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan uji validasi panjang bervariasi dan uji *blank device* pada metode jembatan mikro (Li et al., 2003; Cahill et al., 2014)</p>
  <h4>Poin bahasan</h4><p>Pergeseran intersep $R_{\text{tot}}(L)$; lonjakan palsu $\kappa$ di suhu tinggi ($T \gt 400\,\text{K}$); oksidasi parsial di ruang vakum buruk.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria $R_c / R_{\text{tot}} \lt 10\%$ dan $G_{\text{rad}} / G_s \lt 5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur minimal 3 panjang segmen berbeda untuk mengunci $R_c$ dan jalankan kalibrasi *blank device* di seluruh rentang suhu pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kawat nano dengan kontak mekanik van der Waals sederhana dapat menghasilkan pembacaan $\kappa$ yang seolah-olah 5 kali lebih rendah daripada nilai sebenarnya hingga kontak diperkuat dengan pengendapan Pt lokal. Latihan: diagnosis penyebab apabila kurva $\kappa(T)$ tiba-tiba menanjak tajam di atas $450\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbaikan perangkat keras MEMS jembatan mikro.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur eksperimental Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai $\kappa$ ultra-rendah dari satu sampel tunggal tanpa verifikasi kontak ujung dan pengukuran radiasi latar.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas parameter dan overfitting pada pencocokan TDTR/FDTR</h3></summary>
  <p><strong>Catatan:</strong> Risiko korelasi kuat antara $\kappa$ film tipis dan $G_K$ antarmuka ketika hanya satu frekuensi modulasi digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan analisis sensitivitas diferensial $S_\alpha = \partial \ln R / \partial \ln \alpha$ untuk memastikan parameter terpisah secara unik (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Plot koefisien sensitivitas terhadap waktu tunda $t_d$; parameter pengganggu (tebal transduser Al, kapasitas panas $C_V$, radius berkas $w_0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$S_\alpha = \frac{\partial \ln (-V_{\text{in}}/V_{\text{out}})}{\partial \ln \alpha}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah kurva sensitivitas $G_K$ dan $\kappa$ memiliki bentuk fungsional berbeda terhadap $t_d$ atau $f_{\text{mod}}$; jika saling proporsional, kombinasikan beberapa frekuensi modulasi atau ketebalan sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada film tipis setebal $20\,\text{nm}$, TDTR sangat peka terhadap resistansi seri total $h/\kappa + R_K$, tetapi tidak mampu memisahkan keduanya tanpa sampel bervariasi ketebalan ($20, 50, 100\,\text{nm}$). Latihan: mengapa galat $5\%$ pada tebal transduser Al dapat menggeser nilai $G_K$ hasil fitting secara signifikan?</p>
  <h4>Batas Cakupan</h4><p>Derivasi matriks Kovarians Monte Carlo ketidakpastian diuraikan secara konseptual.</p>
  <h4>Keterkaitan</h4><p>Menjaga kualitas ekstraksi data dari Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan 4 parameter bebas sekaligus ke algoritma pencocokan TDTR satu frekuensi lalu mengklaim semua nilai akurat.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan pemisahan efek ukuran, regangan, dan pemanasan lokal Raman</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pergeseran merah puncak optik Raman pada titik kuantum dan kawat nano bersifat ambigu jika dianalisis terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol tiga langkah untuk memisahkan kurungan RCF dari regangan mekanik dan pemanasan laser lokal (Richter et al., 1981)</p>
  <h4>Poin bahasan</h4><p>Uji daya laser ($P \to 0$); uji rasio $I_{\text{AS}}/I_S$; konfirmasi ukuran partikel via TEM/XRD.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\tilde{\nu}_{\text{tot}} = \Delta\tilde{\nu}_{\text{RCF}} + \Delta\tilde{\nu}_{\text{regangan}} + \Delta\tilde{\nu}_{\text{suhu}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi terlebih dahulu suku suhu dengan pemindaian daya bertingkat rendah, lalu kunci ukuran diameter $d$ dari TEM untuk mengisolasi kontribusi regangan matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemanasan lokal laser hanya $50\,\text{K}$ menggeser puncak Si sekitar $-1{,}1\,\text{cm}^{-1}$, hampir sama besarnya dengan efek kurungan titik kuantum Si berdiameter $7$–$8\,\text{nm}$! Latihan: rancang eksperimen cepat 5 menit untuk memastikan pergeseran $-2{,}0\,\text{cm}^{-1}$ bukan akibat pemanasan laser.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas metode spektroskopi Raman dari Buku 14 dalam konteks nanostruktur.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan validasi Bab 5.B dengan standar metrologi termal.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung diameter titik kuantum dari posisi puncak Raman pada satu daya laser tinggi tanpa mengecek pemanasan sampel.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan konseptual umum dalam pemodelan transpor fonon nano</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan jebakan teoretis klasik: ekstrapolasi Fourier, salah kaprah $\Lambda$ abu-abu, dan pengabaian statistik Bose di MD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa model analitis/simulasi terhadap daftar periksa lima validasi fisik wajib (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Lima cek: (1) nilai $\text{Kn}$; (2) ketebalan oksida alami; (3) sifat spektral $\Lambda$; (4) efek kuantum suhu rendah pada MD; (5) keberadaan $R_K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa pra-simulasi dan pra-publikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lalui kelima cek fisik secara berurutan sebelum menerima angka keluaran perangkat lunak simulasi FEM, BTE, atau MD.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam literatur perangkat chip, kesalahan paling sering ditemukan adalah membandingkan hasil eksperimen transistor $10\,\text{nm}$ terhadap simulasi FEM Fourier curah tanpa memasukkan $R_K$ dan pengurangan $\kappa$ efektif. Latihan: pilih satu kesalahan dari daftar cek yang paling berdampak pada film SiO$_2$ vs. Si.</p>
  <h4>Batas Cakupan</h4><p>Bersifat sintesis metodologis lintas bab.</p>
  <h4>Keterkaitan</h4><p>Merangkum peringatan kesalahan umum dari Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan keluaran warna peta suhu simulasi komersial tanpa memeriksa validitas asumsi hukum Fourier di skala nanometer.</p>
  </details>
  <details>
  <summary><h3>E. Standar pelaporan ilmiah dan propagasi ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Parameter metadata wajib yang harus menyertai publikasi nilai $\kappa$ dan $G_K$ nanostruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan hasil karakterisasi termal skala nano yang transparan, lengkap, dan dapat direproduksi (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Diameter inti dan tebal oksida (TEM), kekasaran $\eta$, orientasi kristal, tingkat doping, suhu, vakum, metode koreksi kontak, dan ketidakpastian gabungan $u_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_c = \sqrt{u_{\text{stat}}^2 + u_{\text{kal}}^2 + u_{\text{geom}}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung propagasi galat geometri (mis. $\Delta A/A = 2\Delta d/d$ pada kawat nano) dan gabungkan dengan galat kalibrasi termometer/daya.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat pengukuran diameter kawat nano sebesar $\pm 10\%$ pada mikroskop SEM langsung menimbulkan ketidakpastian sebesar $\pm 20\%$ pada luas penampang $A$ dan nilai $\kappa$ akhir! Latihan: hitung ketidakpastian gabungan $\kappa$ jika galat $G_s$ sebesar $5\%$, $L$ sebesar $3\%$, dan diameter $d$ sebesar $8\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pedoman metrologi ISO GUM formal penuh.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk studi kasus terpadu di Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $\kappa$ kawat nano hingga 3 angka desimal tanpa mencantumkan ketidakpastian diameter inti kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Komprehensif Lintas Struktur dan Skala</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh perangkat teori, simulasi, dan eksperimen buku pada tiga studi kasus nyata yang mewakili pilar 0D, 1D, dan chip modern.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Diagnostik titik kuantum Si ($d = 3, 5, 10\,\text{nm}$)</h3></summary>
  <p><strong>Catatan:</strong> Integrasi kurungan optik RCF, mode akustik Lamb, pengaruh polidispersitas, dan stabilitas termal titik leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran spektrum Raman, rasio $S/V$, dan koreksi suhu leleh secara seragam untuk tiga ukuran titik kuantum Si (Richter et al., 1981)</p>
  <h4>Poin bahasan</h4><p>Ukuran $d = 3, 5, 10\,\text{nm}$; pergeseran RCF ($-4{,}05; -1{,}94; -0{,}71\,\text{cm}^{-1}$); rasio $S/V$ ($2{,}0; 1{,}2; 0{,}6\,\text{nm}^{-1}$); pemisahan efek regangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel tolok ukur nanokristal Si bebas regangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan karakterisasi ganda: ukur ukuran via HRTEM untuk mengunci $d$, bandingkan terhadap pergeseran RCF terukur, lalu evaluasi selisih sisanya sebagai indikasi regangan matriks.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah sampel titik kuantum Si berdiameter TEM $5{,}0\,\text{nm}$ menunjukkan puncak Raman di $518{,}56\,\text{cm}^{-1}$ (geser $-1{,}94\,\text{cm}^{-1}$), sampel bebas regangan; jika terbaca di $517{,}5\,\text{cm}^{-1}$, terdapat indikasi regangan tarik atau pemanasan lokal sekitar $1\,\text{cm}^{-1}$. Latihan: hitung perbandingan fraksi atom permukaan terhadap total jika ukuran turun dari $10\,\text{nm}$ ke $3\,\text{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memfokuskan pada kristal Si murni berpermukaan pasivasi baik.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1.D, Bab 5, dan Bab 17.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi HRTEM saat menafsirkan pergeseran puncak titik kuantum Si yang tertanam di kaca oksida.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Desain generator termoelektrik mikro kawat nano Si</h3></summary>
  <p><strong>Catatan:</strong> Rekapitulasi dari efek ukuran Kn, parameter Ziman $p$, eksperimen Li et al. / Hochbaum et al., hingga array kontak listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang spesifikasi diameter, kekasaran permukaan, dan panjang kawat nano Si untuk memaksimalkan $ZT$ di suhu ruang (Hochbaum et al., 2008).</p>
  <h4>Poin bahasan</h4><p>Diameter optimum $40$–$60\,\text{nm}$; kekasaran rms $\eta \sim 1$–$3\,\text{nm}$; target $\kappa \approx 1{,}6$–$5\,\text{W/(m\,K)}$; pengendalian $R_{\text{kontak}}$ array.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran performa $ZT$, resistansi kontak, dan *fill factor*.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa diameter memenuhi syarat PGEC ($\Lambda_{\text{el}} \ll d \ll \Lambda_{\text{ph}}$), periksa rasio oksida alami via TEM, dan pilih matriks pengisi isolator rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menekan $\kappa$ dari $148$ ke $1{,}6\,\text{W/(m\,K)}$ sementara resistivitas listrik dijaga mendekati curah terdoping, efisiensi pemanen panas mikro naik puluhan kali lipat. Latihan: identifikasi hambatan rekayasa terbesar saat mengubah satu kawat nano Si tunggal menjadi modul $1\,\text{cm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain konverter DC-DC elektronika daya.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2, Bab 4, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghiraukan kebocoran panas melalui matriks polimer penyangga saat membangun array vertikal kawat nano.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: Manajemen termal hotspot pada FinFET/GaN-on-Diamond</h3></summary>
  <p><strong>Catatan:</strong> Integrasi sumber panas non-lokal, resistansi penyebaran kuasi-balistik, hambatan Kapitza $L_K$, dan pendinginan belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran resistansi termal lengkap dari saluran transistor hingga *heat spreader* intan (Pop, 2010; Cahill et al., 2014)</p>
  <h4>Poin bahasan</h4><p>Fluks hotspot ekstrem ($10^7$–$10^9\,\text{W/m}^2$); lompatan $\Delta T = q'' R_K$; pemangkasan lapisan nukleasi amorf; perbandingan Si vs. SiC vs. intan.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{maks}} = T_{\text{sink}} + \Delta T_{\text{kanal}} + \Delta T_{\text{K}} + \Delta T_{\text{spread}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $R_K$ antarmuka menggunakan TDTR, hitung koreksi kuasi-balistik untuk lebar hotspot target, lalu evaluasi apakah peningkatan substrat atau pengurangan $R_K$ memberi penurunan $T_{\text{maks}}$ lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada piranti daya GaN berfluks lokal $1000\,\text{W/cm}^2$, antarmuka ber-$R_K = 1\times 10^{-8}\,\text{m}^2\text{K/W}$ hanya menyumbang $0{,}10\,\text{K}$, sedangkan di zona saluran sub-mikrometer ($10^9\,\text{W/m}^2$) menyumbang $10\,\text{K}$—setara selisih suhu di seluruh substrat! Latihan: susun urutan prioritas rekayasa antara mengganti substrat SiC ke intan versus memangkas $R_K$ lapisan nukleasi sebesar faktor 3.</p>
  <h4>Batas Cakupan</h4><p>Angka fluks bervariasi antar-node teknologi semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3.C, Bab 11, Bab 13, Bab 14, Bab 15, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan hambatan antarmuka lapisan perekat saat memasang *heat spreader* berkonduktivitas tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan lintas paradigma: menekan $\kappa$ vs. memaksimalkan $\kappa$</h3></summary>
  <p><strong>Catatan:</strong> Sintesis filosofis buku: alat fisika yang sama (hamburan batas, $R_K$, dispersi) dipakai untuk dua tujuan berlawanan secara presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum strategi berpasangan untuk aplikasi termoelektrik/isolasi (tekan $\kappa$) vs. manajemen termal chip (naikkan $\kappa$) (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Tekan $\kappa$: perbanyak antarmuka, tingkatkan kekasaran $\eta$, perkecil $d$, acak periode. Naikkan $\kappa$: perbesar butir, perhalus antarmuka ($p \to 1$), pilih ikatan kovalen ringan (intan/c-BAs), kurangi $R_K$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel dua kutub rekayasa fonon skala nano.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan terlebih dahulu apakah tujuan sistem adalah mengurung panas (termoelektrik/sensor) atau membuang panas (transistor/laser), lalu terapkan tuas fisik pada arah yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam satu chip yang sama, pemanen energi mikro memanfaatkan kawat nano kasar ($\kappa \sim 1{,}6\,\text{W/(m\,K)}$), sementara tepat di sebelahnya titik panas prosesor dialirkan keluar lewat *heat spreader* berikatan kovalen ($\kappa \gt 1000\,\text{W/(m\,K)}$). Latihan: rancang pasangan satu chip terintegrasi yang memanfaatkan kedua ekstrem ini.</p>
  <h4>Batas Cakupan</h4><p>Merangkum konsep seluruh buku secara operasional.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan menuju bab penutup (Bab 20).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan strategi isolasi dan disipasi dalam perancangan struktur komposit hibrida.</p>
  </details>
  <details>
  <summary><h3>E. Pohon keputusan desain dan verifikasi nanostruktur termal</h3></summary>
  <p><strong>Catatan:</strong> Panduan empat tahap untuk merancang, mensimulasikan, mengukur, dan memvalidasi sistem fonon nano baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pohon keputusan untuk memilih metode teori, simulasi, dan metrologi tanpa kebingungan skala (Chen, 2005).</p>
  <h4>Poin bahasan</h4><p>Tahap 1: hitung $\text{Kn}$ dan $\lambda_{\text{th}}$; Tahap 2: pilih model (Fourier/BTE/MD/AGF); Tahap 3: pilih karakterisasi (TDTR/3-omega/jembatan mikro/Raman); Tahap 4: audit artefak &amp; $u_c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram alur logika empat tahap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan tahap tanpa melompati evaluasi bilangan Knudsen dan panjang Kapitza sebelum menetapkan perangkat lunak simulasi maupun teknik ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Alur kerja terstruktur ini menghindarkan peneliti dari penggunaan hukum Fourier pada piranti $15\,\text{nm}$ sekaligus memastikan pilihan metode eksperimental tepat sasaran. Latihan: jalankan keempat tahap untuk masalah lapisan $\text{MoO}_3$ tipis $80\,\text{nm}$ di atas kaca.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan biaya maupun manajemen proyek laboratorium.</p>
  <h4>Keterkaitan</h4><p>Penutup operasional seluruh seri Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan eksperimen atau simulasi berat tanpa memetakan rezim $\text{Kn}$ dan $L_K$ terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Arah Masa Depan Riset Fonon Skala Nano dan Penutup</h2></summary>
<p><strong>Catatan:</strong> Bab penutup meninjau secara ringkas batas depan penelitian modern—fonon hidrodinamik, koreksi koheren, c-BAs, dan integrasi AI—sebagai lanjutan alami dari cetak biru ini.</p>
  <details>
  <summary><h3>A. Aliran fonon hidrodinamik dan gelombang bunyi kedua (second sound)</h3></summary>
  <p><strong>Catatan:</strong> Fenomena kolektif ketika hamburan Normal melampaui hamburan Umklapp dan batas dalam kristal ultra-murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami syarat kemunculan aliran Poiseuille fonon dan *second sound* sebagai batas baru di luar difusi Fourier (Cahill et al., 2014)</p>
  <h4>Poin bahasan</h4><p>Syarat $\tau_N \ll \tau_B \ll \tau_U$; profil kecepatan fluks panas parabolik dalam saluran; pengamatan pada grafit dan kristal ultra-murni.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_N^{-1} \gg \tau_R^{-1}$ (laju Normal mendominasi laju resistif).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jendela suhu tempat laju hamburan Normal jauh melampaui laju Umklapp dan hamburan batas untuk mengidentifikasi potensi transpor hidrodinamik.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dengan aliran difusif yang meredam gradien panas secara monoton, *second sound* memungkinkan gelombang panas merambat seperti pulsa akustik pada suhu cryogenik hingga di atas $100\,\text{K}$ pada material ultra-kaku tertentu. Latihan: mengapa kawat nano kasar menghancurkan fenomena aliran Poiseuille fonon?</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar konseptual; tidak membahas teori hidrodinamika fonon pada lembaran grafena.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diskusi proses Normal di Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan efek hidrodinamik muncul otomatis di dalam silikon terdoping berat bersuhu ruang.</p>
  </details>
  <details>
  <summary><h3>B. Penemuan dan integrasi material konduktivitas tinggi baru (c-BAs)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penemuan boron arsenida kubik (c-BAs) membuka peluang pendinginan semikonduktor generasi mendatang melampaui SiC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme celah pita fonon akustik-optik lebar yang melumpuhkan hamburan tiga-fonon dan peran hamburan empat-fonon (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal c-BAs ($\sim 1000$–$1300\,\text{W/(m\,K)}$); kontribusi penting hamburan empat-fonon pada suhu ruang; tantangan pertumbuhan kristal tunggal bebas cacat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan energi $\Delta E_{a\text{-}o} &gt; E_{a,\text{maks}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah celah energi antara cabang akustik dan optik melebihi energi cabang akustik tertinggi sehingga peluruhan dua-akustik menjadi satu-optik terlarang oleh konservasi energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Penemuan c-BAs membuktikan bahwa teori *ab initio* yang memasukkan hamburan empat-fonon mampu memprediksi material penyebar panas revolusioner yang terlewat oleh aturan empiris Slack klasik. Latihan: mengapa kristal c-BAs juga memiliki koefisien ekspansi termal yang cocok dekat dengan silikon dan GaN?</p>
  <h4>Batas Cakupan</h4><p>Ketersediaan komersial wafer c-BAs masih dalam tahap riset awal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kajian material penyebar panas Bab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran hamburan empat-fonon pada material yang memiliki celah pita akustik-optik sangat lebar.</p>
  </details>
  <details>
  <summary><h3>C. Desain invers nanostruktur berbasis kecerdasan buatan (AI)</h3></summary>
  <p><strong>Catatan:</strong> Pemanfaatan optimasi Bayesian dan pembelajaran mesin untuk merancang tata letak lubang nanomesh dan superkisi aperiodik optimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana optimasi otomatis menemukan pola nanostruktur tak terduga yang memaksimalkan hambatan panas (Cahill et al., 2014)</p>
  <h4>Poin bahasan</h4><p>Optimalisasi topologi lubang tak periodik; percepatan prediksi $G_K$ dengan jaringan saraf terlatih MD; verifikasi wajib terhadap eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi objektif $\min \kappa$ (isolator) atau $\max G_K$ (antarmuka).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan generator geometri otomatis dengan evaluator cepat (BTE/MLIP) untuk menyaring ribuan kandidat sebelum fabrikasi litografi e-beam.</p>
  <h4>Contoh &amp; latihan</h4><p>Pendekatan desain invers pada superkisi aperiodik Si/Ge telah menemukan susunan ketebalan acak terstruktur yang mengalahkan kinerja superkisi periodik standar dalam menghambat aliran panas. Latihan: sebutkan satu risiko utama bila model AI dilatih hanya pada data MD dengan potensial empiris tidak akurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas arsitektur kode *deep learning* secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi skala atom (Bab 12) dengan rekayasa nanomesh (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil desain optimum AI tanpa memvalidasi kelayakan toleransi fabrikasi litografi aktual.</p>
  </details>
  <details>
  <summary><h3>D. Antarmuka kuantum dan manajemen panas komputer kuantum/krio-CMOS</h3></summary>
  <p><strong>Catatan:</strong> Tantangan baru pada suhu milikelvin hingga 4 K di mana panjang gelombang termal $\lambda_{\text{th}}$ mencapai skala mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kembali seluruh konsep resistansi Kapitza dan efek ukuran ketika $\lambda_{\text{th}} \gg L$ pada piranti kriogenik (Swartz &amp; Pohl, 1989).</p>
  <h4>Poin bahasan</h4><p>Pertumbuhan $\lambda_{\text{th}} \propto 1/T$; dominasi mutlak resistansi Kapitza ($\propto T^{-3}$) di suhu ultra-rendah; batas pendinginan qubit dan penguat krio-CMOS.</p>
  <h4>Definisi &amp; notasi</h4><p>$R_K(T) \propto T^{-3}$ (batas suhu rendah Debye).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\lambda_{\text{th}}$ pada $T = 1\,\text{K}$ dan $100\,\text{mK}$: perhatikan bagaimana struktur ratusan nanometer kini sepenuhnya berada dalam rezim gelombang murni.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suhu $1\,\text{K}$, panjang gelombang fonon termal di silikon melonjak menjadi sekitar $\sim 307\,\text{nm}$ ($300$ kali lebih panjang dari suhu ruang!), membuat hampir seluruh antarmuka halus tampak seperti cermin spekular bagi fonon pembawa panas. Latihan: hitung perkiraan $\lambda_{\text{th}}$ silikon pada $T = 0{,}1\,\text{K}$.</p>
  <h4>Batas Cakupan</h4><p>Pengantar tingkat konseptual; tidak membahas fisika qubit superkonduktor secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali skala panjang Bab 1.A dengan aplikasi teknologi masa depan.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi nilai $G_K$ suhu ruang ke suhu 4 K tanpa memasukkan penurunan tajam $T^3$.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan transisi lintas buku dalam rumpun Fonon dan Sifat Termal</h3></summary>
  <p><strong>Catatan:</strong> Rangkuman utuh pencapaian Buku 15 dan kaitannya dengan buku-buku tetangga dalam rumpun Fonon dan Sifat Termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan pemahaman efek ukuran 0D/1D, hamburan batas, antarmuka Kapitza, dan manajemen termal chip sebagai fondasi utuh (Cahill et al., 2014).</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi kaitan: Buku 10 (kapasitas panas) $\to$ Buku 14 (spektroskopi Raman/INS/BLS) $\to$ Buku 15 (nanostruktur &amp; chip) $\to$ cabang Nanosains (grafena/2D).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keterkaitan rumpun Fonon dan Sifat Termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemahaman terpadu dari kedua ekstrem (kaca fonon vs. penyebar panas ultra-tinggi) saat merancang perangkat elektronik atau energi generasi mendatang.</p>
  <h4>Contoh &amp; latihan</h4><p>Buku 15 menutup jembatan antara teori vibrasi kisi fundamental dan rekayasa manajemen panas piranti nyata yang berdimensi sub-100 nm. Latihan: identifikasi satu topik dari Buku 14 (seperti pelebaran Raman atau INS VDOS) yang dapat memperkaya karakterisasi material di Buku 15.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup topik fonon pada grafena/material 2D lebih lanjut (berada pada cabang Nanosains dan Nanomaterial).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 20 bab Buku 15 secara kohesif.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan studi fonon nanostruktur sebagai teori terpisah dari metrologi termal maupun kendala desain chip nyata.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Cahill, D. G., Ford, W. K., Goodson, K. E., Mahan, G. D., Majumdar, A., Maris, H. J., Merlin, R., &amp; Phillpot, S. R. (2003). Nanoscale thermal transport. <em>Journal of Applied Physics</em>, 93(2), 793–818. https://doi.org/10.1063/1.1524305</li>
  <li>Cahill, D. G., Braun, P. V., Chen, G., Clarke, D. R., Fan, S., Goodson, K. E., Keblinski, P., King, W. P., Mahan, G. D., Majumdar, A., Maris, H. J., Phillpot, S. R., Pop, E., &amp; Shi, L. (2014). Nanoscale thermal transport. II. 2003–2012. <em>Applied Physics Reviews</em>, 1(1), 011305. https://doi.org/10.1063/1.4832615</li>
  <li>Chen, G. (2005). <em>Nanoscale Energy Transport and Conversion: A Parallel Treatment of Electrons, Molecules, Phonons, and Photons</em>. Oxford University Press. ISBN 978-0-19-515942-4.</li>
  <li>Hochbaum, A. I., Chen, R., Delgado, R. D., Liang, W., Garnett, E. C., Najarian, M., Majumdar, A., &amp; Yang, P. (2008). Enhanced thermoelectric performance of rough silicon nanowires. <em>Nature</em>, 451(7175), 163–167. https://doi.org/10.1038/nature06381</li>
  <li>Li, D., Wu, Y., Kim, P., Shi, L., Yang, P., &amp; Majumdar, A. (2003). Thermal conductivity of individual silicon nanowires. <em>Applied Physics Letters</em>, 83(14), 2934–2936. https://doi.org/10.1063/1.1616981</li>
  <li>Pop, E. (2010). Energy dissipation and transport in nanoscale devices. <em>Nano Research</em>, 3(3), 147–169. https://doi.org/10.1007/s12274-010-1019-z</li>
  <li>Richter, H., Wang, Z. P., &amp; Ley, L. (1981). The one phonon Raman spectrum in microcrystalline silicon. <em>Solid State Communications</em>, 39(5), 625–629. https://doi.org/10.1016/0038-1098(81)90337-9</li>
  <li>Swartz, E. T., &amp; Pohl, R. O. (1989). Thermal boundary resistance. <em>Reviews of Modern Physics</em>, 61(3), 605–668. https://doi.org/10.1103/RevModPhys.61.605</li>
</ul>
</details>
