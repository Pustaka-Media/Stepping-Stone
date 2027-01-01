<h1>Kapasitas Panas: Dulong-Petit, Einstein, dan Debye</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Identitas Buku:</strong> Bidang 03. FISIKA &rsaquo; 06. Fisika Zat Padat dan Material &rsaquo; Fonon dan Sifat Termal &rsaquo; Blueprint Buku 10.md (No. 242).</p>

<p><strong>Batas Cakupan:</strong> Hukum Dulong-Petit 3R; model Einstein (tunggal frekuensi); model Debye (spektrum penuh); T³ pada suhu rendah. TIDAK membahas superkonduktor (dibahas di cabang Magnetisme dan Superkonduktivitas).</p>

<p><strong>Struktur:</strong> 19 bab, 97 subbab (17&times;5 + 2&times;6). Seluruh perhitungan numerik diverifikasi dengan konstanta CODATA/SI ($R = 8{,}314462618\,\mathrm{J\,mol^{-1}\,K^{-1}}$, $3R = 24{,}943\,\mathrm{J\,mol^{-1}\,K^{-1}}$).</p>

<details>
<summary><h2>Bab 1: Fondasi Termodinamika Kapasitas Panas Zat Padat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun kerangka makroskopis definisi kapasitas panas molar $C_V$ dan $C_p$, pembedaan besaran intensif–ekstensif, serta relasi termodinamika dasar sebelum memasuki model mikroskopis kisi.</p>
  <details>
  <summary><h3>A. Definisi $C_V$, $C_p$, dan kapasitas panas jenis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kapasitas panas molar, kapasitas panas jenis, dan kapasitas panas total pada benda padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $C_V$, $C_p$, dan kapasitas panas jenis $c_p$ dari data kalor dan perubahan suhu.</p>
  <h4>Poin bahasan</h4><p>Definisi diferensial $C_V = (\partial U/\partial T)_V$ dan $C_p = (\partial H/\partial T)_p$; konversi antar satuan $\mathrm{J\,mol^{-1}\,K^{-1}}$, $\mathrm{J\,kg^{-1}\,K^{-1}}$, dan $\mathrm{cal\,mol^{-1}\,K^{-1}}$; peran massa molar $M$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$U$ energi dalam (J), $H = U + pV$ entalpi (J), $T$ suhu mutlak (K), $n$ jumlah zat (mol), $C_V = n c_{V,m}$ kapasitas panas isokorik, $C_p = n c_{p,m}$ kapasitas panas isobarik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $C_V = (\partial U/\partial T)_V$ dan $c_{p,m} = M c_p$. Untuk perubahan suhu kecil $\Delta T$, taksir kalor reversibel isobarik dengan $Q_p \approx n C_p \Delta T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang tembaga $M = 63{,}546\,\mathrm{g\,mol^{-1}}$ bermassa $127{,}09\,\mathrm{g}$ ($n = 2{,}00\,\mathrm{mol}$) dipanaskan $5{,}0\,\mathrm{K}$ dengan kalor $Q_p = 244{,}4\,\mathrm{J}$, menghasilkan $C_p = 24{,}44\,\mathrm{J\,mol^{-1}\,K^{-1}}$ dan $c_p = 0{,}385\,\mathrm{J\,g^{-1}\,K^{-1}}$ (Kittel, 2005). Latihan: Hitung kalor untuk menaikkan suhu $3{,}0\,\mathrm{mol}$ aluminium ($C_p \approx 24{,}2\,\mathrm{J\,mol^{-1}\,K^{-1}}$) sebesar $12\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan fasa laten atau transisi superkonduktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kuantitatif bagi Hukum Dulong–Petit di Bab 2 dan pembandingan $C_p - C_V$ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kapasitas panas jenis (per kg) dengan kapasitas panas molar (per mol) saat membandingkan terhadap batas $3R$.</p>
  </details>
  <details>
  <summary><h3>B. Derajat kebebasan mekanis dan energi dalam kisi kristal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gerak termal ion di sekitar titik setimbang dengan fungsi energi dalam $U(T)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan jumlah modus vibrasi normal untuk kristal 3D berjumlah $N$ atom dan basis $p$ atom.</p>
  <h4>Poin bahasan</h4><p>Koordinat posisi dan momentum ion pada kisi Bravais; jumlah derajat kebebasan $3N$ untuk kristal monoatomik dan $3pN$ untuk sel primitif berbasis $p$ atom; aproksimasi harmonik (Born &amp; von Kármán, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$N$ jumlah sel primitif, $p$ jumlah atom per sel primitif, $q_i$ koordinat normal, $\omega_\lambda$ frekuensi sudut modus ke-$\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Total modus vibrasi kristal 3D adalah $3pN$. Dalam pendekatan harmonik, Hamiltonian terpisah menjadi jumlah osilator independen $H = \sum_\lambda (\frac{p_\lambda^2}{2} + \frac{1}{2}\omega_\lambda^2 q_\lambda^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kristal NaCl memiliki $p = 2$ atom per sel primitif; untuk $N = 10^{22}$ sel terdapat $6 \times 10^{22}$ modus (setengah akustik, setengah optik) (Ashcroft &amp; Mermin, 1976). Latihan: Tentukan jumlah modus akustik dan optik untuk $1\,\mathrm{mol}$ sel primitif intan ($p = 2$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi rotasi molekul atau derajat kebebasan magnetik internal.</p>
  <h4>Keterkaitan</h4><p>Mendahului teorema ekipartisi pada Subbab 1.C dan model Born–von Kármán di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan jumlah modus akustik selalu setengah total modus padahal cabang akustik selalu berjumlah 3 dan optik berjumlah $3p - 3$.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan $C_p - C_V$ melalui koefisien muai dan kompresibilitas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan selisih termodinamika eksak antara pengukuran isobarik di laboratorium dan perhitungan isokorik teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koreksi $C_p - C_V$ dari data eksperimen $\alpha_V$, $V_m$, dan $\kappa_T$.</p>
  <h4>Poin bahasan</h4><p>Identitas Maxwell dan aturan rantai turunan parsial; ekspresi $C_p - C_V = T V_m \alpha_V^2 / \kappa_T$; alasan mengapa $C_p \ge C_V$ selalu berlaku pada kesetimbangan stabil (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_V = V^{-1}(\partial V/\partial T)_p$ koefisien muai volume ($\mathrm{K^{-1}}$), $\kappa_T = -V^{-1}(\partial V/\partial p)_T$ kompresibilitas isotermal ($\mathrm{Pa^{-1}}$), $V_m$ volume molar ($\mathrm{m^3\,mol^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas eksak $C_p - C_V = \frac{\alpha_V^2 V_m T}{\kappa_T} = \alpha_V^2 B_T V_m T$, dengan modulus ruah isotermal $B_T = 1/\kappa_T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga pada $300\,\mathrm{K}$ ($\alpha_V = 4{,}95\times 10^{-5}\,\mathrm{K^{-1}}$, $V_m = 7{,}11\times 10^{-6}\,\mathrm{m^3\,mol^{-1}}$, $\kappa_T = 7{,}14\times 10^{-12}\,\mathrm{Pa^{-1}}$), diperoleh $C_p - C_V = 0,732\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (sekitar $3\,\%$ dari $3R$) (Tari, 2003). Latihan: Hitung selisih pada $100\,\mathrm{K}$ jika $\alpha_V$ turun menjadi $3{,}1\times 10^{-5}\,\mathrm{K^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan ab initio $\alpha_V(T)$ yang dibahas lebih jauh di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Digunakan saat menguji batas Dulong–Petit $C_V = 3R$ terhadap data $C_p$ terukur di Bab 2 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai koefisien muai linier $\alpha_L$ alih-alih muai volume $\alpha_V \approx 3\alpha_L$ untuk kristal isotropik.</p>
  </details>
  <details>
  <summary><h3>D. Entropi, energi bebas Helmholtz, dan hukum ketiga termodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan integral kapasitas panas terhadap fungsi potensial termodinamika dan perilaku $T \to 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $S(T)$ dan $F(T)$ dari data $C_V(T)$ serta memverifikasi syarat konvergensi $C_V/T$.</p>
  <h4>Poin bahasan</h4><p>Definisi $S(T) = \int_0^T (C_V/T')\,dT'$; energi bebas Helmholtz $F = U - TS$; konsekuensi hukum ketiga termodinamika terhadap keharusan $C_V(T) \to 0$ saat $T \to 0$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$S$ entropi molar ($\mathrm{J\,mol^{-1}\,K^{-1}}$), $F$ energi bebas Helmholtz, $Z$ fungsi partisi kanonik dengan $F = -k_B T \ln Z$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan kapasitas panas dari fungsi partisi melalui $C_V = -T(\partial^2 F/\partial T^2)_V$. Konvergensi integral $S(T)$ mensyaratkan $C_V(T)$ menuju nol lebih cepat daripada $1/|\ln T|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $C_V = \beta T^3$ pada suhu rendah, maka $S(T) = \frac{1}{3}\beta T^3 = \frac{1}{3}C_V(T)$ (Tari, 2003). Latihan: Buktikan bahwa ketergantungan linier $C_V = \gamma T$ memberikan $S(T) = \gamma T$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas paradoks Gibbs atau sistem kaca spin non-ergodik.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan statistik menuju derivasi model Einstein (Bab 4) dan Debye (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $C_V = \text{konstan}$ hingga $T = 0$ masih kompatibel dengan entropi berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Peta kontribusi kapasitas panas pada zat padat nyata</h3></summary>
  <p><strong>Catatan:</strong> Memetakan seluruh mekanisme penyumbang $C_V(T)$ dari mili-Kelvin hingga titik leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan rezim suhu dominan untuk kontribusi kisi, elektron, dan anomali magnetik/nuklir.</p>
  <h4>Poin bahasan</h4><p>Superposisi aditif $C_V = C_{\text{lat}} + C_{\text{el}} + C_{\text{mag}} + C_{\text{anh}}$; pembagian skala suhu (kriogenik, menengah, Debye, suhu tinggi); batas cakupan buku terhadap fase superkonduktor (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{lat}}$ kontribusi fonon, $C_{\text{el}}$ elektron konduksi, $C_{\text{mag}}$ eksitasi spin/Schottky, $C_{\text{anh}}$ efek anharmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada logam normal suhu sangat rendah ($T \ll \Theta_D$), berlaku $C_V(T) \approx \gamma T + \beta T^3$. Plot $C_V/T$ terhadap $T^2$ memisahkan $\gamma$ (intersep) dan $\beta$ (gradien).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga, $\gamma \approx 0{,}695\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ dan $\beta \approx 0{,}048\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$ sehingga kontribusi elektron dan kisi setara di sekitar $T \approx \sqrt{\gamma/\beta} \approx 3{,}8\,\mathrm{K}$ (Ashcroft &amp; Mermin, 1976). Latihan: Tentukan suhu kesetaraan bila $\gamma = 1{,}35\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ dan $\beta = 0{,}025\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas lompatan kapasitas panas pada transisi superkonduktor BCS (dicakup di cabang Magnetisme dan Superkonduktivitas).</p>
  <h4>Keterkaitan</h4><p>Menjadi peta navigasi bagi seluruh bab dari Bab 2 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan kapasitas panas insulator dan logam pada $T < 4\,\mathrm{K}$ tanpa mengurangkan suku elektronik $\gamma T$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Hukum Dulong–Petit dan Teorema Ekipartisi Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penemuan empiris Petit dan Dulong (1819), landasan mekanika statistik klasiknya, serta kegagalan sistematiknya pada unsur ringan dan suhu rendah.</p>
  <details>
  <summary><h3>A. Penemuan empiris Petit dan Dulong (1819)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri data historis yang menyatukan kapasitas panas berbagai unsur padat melalui hasil kali massa atom dan kalor jenis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan isi hukum empiris Dulong–Petit beserta akurasi historisnya (Petit &amp; Dulong, 1819; Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Pengukuran $13$ unsur logam dan padatan oleh Petit dan Dulong (1819); aturan hasil kali $M c_p \approx 6{,}2\,\mathrm{cal\,mol^{-1}\,K^{-1}} \approx 25\,\mathrm{J\,mol^{-1}\,K^{-1}}$; dampaknya terhadap penentuan massa atom abad ke-19 (Petit &amp; Dulong, 1819).</p>
  <h4>Definisi &amp; notasi</h4><p>$A_r$ massa atom relatif, $c_p$ kalor jenis spesifik ($\mathrm{J\,kg^{-1}\,K^{-1}}$), $C_m = M c_p$ kapasitas panas molar atomik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk empiris modern: $C_m \approx 3R = 24{,}94\,\mathrm{J\,mol^{-1}\,K^{-1}}$ pada suhu ruang untuk banyak unsur padat berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Besi ($M = 55{,}85\,\mathrm{g\,mol^{-1}}$) dengan $c_p = 0{,}449\,\mathrm{J\,g^{-1}\,K^{-1}}$ memberi $C_p = 25{,}08\,\mathrm{J\,mol^{-1}\,K^{-1}}$, hanya berbeda $0{,}5\,\%$ dari $3R = 24,94\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Petit &amp; Dulong, 1819). Latihan: Hitung $C_p$ molar untuk timbal ($M = 207{,}2$, $c_p = 0{,}129\,\mathrm{J\,g^{-1}\,K^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas sejarah kalorimetri es abad ke-18 secara panjang lebar.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke penurunan statistik klasik di Subbab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Menyebut hukum Dulong–Petit berlaku persis untuk semua padatan pada suhu ruang tanpa mengecek $\Theta_D$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan $C_V = 3R$ dari teorema ekipartisi energi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nilai batas klasik $3R$ menggunakan statistik Maxwell–Boltzmann bagi osilator harmonik 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan energi rata-rata per mol dan $C_V = 3R$ dari integral fungsi partisi klasik.</p>
  <h4>Poin bahasan</h4><p>Kontribusi energi kinetik dan potensial kuadratik; 6 suku kuadratik per atom (3 kinetik, 3 potensial); masing-masing menyumbang $\frac{1}{2}k_B T$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$k_B = 1{,}380649\times 10^{-23}\,\mathrm{J\,K^{-1}}$, $N_A = 6{,}02214076\times 10^{23}\,\mathrm{mol^{-1}}$, $R = N_A k_B = 8{,}314462618\,\mathrm{J\,mol^{-1}\,K^{-1}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 1 osilator harmonik 3D klasik, $Z_1 = (2\pi k_B T / \hbar \omega)^3$, sehingga $\langle E \rangle = 3k_B T$, $U_m = 3 N_A k_B T = 3RT$, dan $C_V = (\partial U_m/\partial T)_V = 3R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $1\,\mathrm{mol}$ atom kisi klasik, $C_V = 3 \times 8{,}31446 = 24,94\,\mathrm{J\,mol^{-1}\,K^{-1}}$ dan untuk senyawa biner $AB$ ($p = 2$) menjadi $6R = 49,89\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Kittel, 2005). Latihan: Tentukan nilai Dulong–Petit molar untuk $\mathrm{CaF_2}$ ($p = 3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya sah dalam batas energi termal jauh di atas kuantum vibrasi ($k_B T \gg \hbar \omega$).</p>
  <h4>Keterkaitan</h4><p>Diperbandingkan langsung dengan hasil kuantum Einstein di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan hanya $3 \times \frac{1}{2}R = \frac{3}{2}R$ (hanya energi kinetik seperti gas ideal monoatomik).</p>
  </details>
  <details>
  <summary><h3>C. Hukum Kopp–Neumann untuk senyawa dan paduan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas aturan Dulong–Petit ke padatan majemuk seperti oksida, halida, dan logam paduan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir kapasitas panas molar suhu ruang senyawa ionik maupun paduan logam.</p>
  <h4>Poin bahasan</h4><p>Aditivitas kapasitas panas atomik penyusun (aturan Kopp–Neumann); penyimpangan pada unsur ringan (C, B, Be, Si, O, H) dalam senyawa (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\nu_i$ koefisien stoikiometri unsur ke-$i$ dalam rumus kimia, $C_{m,i}$ kapasitas panas molar unsur ke-$i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan taksiran $C_m(\text{senyawa}) \approx \sum_i \nu_i C_{m,i} \approx 3R \sum_i \nu_i$ bila seluruh unsur sudah dekat rezim klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\mathrm{KBr}$ ($p = 2$), batas klasik memberi $6R = 49,89\,\mathrm{J\,mol^{-1}\,K^{-1}}$, sangat dekat dengan nilai eksperimen suhu ruang $\approx 52{,}3\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Taksir $C_p$ molar untuk $\mathrm{NaCl}$ dan bandingkan dengan nilai terukur $\approx 50{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan energi ikatan kimia baru atau modus vibrasi internal molekul poliatomik.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan awal sebelum koreksi optik/akustik pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aturan $3pR$ mentah-mentah pada oksida ringan seperti $\mathrm{Al_2O_3}$ pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Anomali intan, boron, berilium, dan silikon pada suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa unsur-unsur kovalen ringan melanggar hukum Dulong–Petit secara mencolok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan rasio kekakuan ikatan terhadap massa ($\kappa/m$) dengan rendahnya $C_V$ suhu ruang.</p>
  <h4>Poin bahasan</h4><p>Nilai $C_p(300\,\mathrm{K})$ intan ($\approx 6{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}$), boron ($\approx 11{,}1$), berilium ($\approx 16{,}4$), dan silikon ($\approx 20{,}0$); hubungan frekuensi vibrasi $\omega = \sqrt{\kappa/m}$ (Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa$ konstanta pegas ikatan ($\mathrm{N\,m^{-1}}$), $m$ massa atom (kg), $\Theta_D$ suhu Debye karakteristik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi vibrasi kisi sebanding dengan $\sqrt{\kappa/m}$. Pada intan, ikatan kovalen $sp^3$ sangat kaku dan massa karbon kecil, menghasilkan $\Theta_D \approx 2230\,\mathrm{K} \gg 300\,\mathrm{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perbandingan $C_p(300\,\mathrm{K})/3R$ untuk intan hanya $\approx 0{,}245$, sedangkan untuk timbal ($\Theta_D \approx 105\,\mathrm{K}$) sudah mencapai $\approx 1{,}06$ (Kittel, 2005). Latihan: Urutkan Be, Si, Al, dan Pb menurut kenaikan $C_p/3R$ di suhu $300\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi alotropi karbon seperti grafit anisotropik secara mendalam (dibahas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi historis langsung bagi model kuantum Einstein di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan rendahnya $C_p$ intan dengan alasan ketidakmurnian sampel alih-alih pembekuan modus vibrasi kuantum.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan prinsipil fisika klasik pada suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kontradiksi tajam antara prediksi klasik dan data kalorimetri kriogenik akhir abad ke-19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan dua kegagalan utama fisika klasik: penurunan $C_V \to 0$ dan tidak adanya kontribusi elektron bebas.</p>
  <h4>Poin bahasan</h4><p>Fakta eksperimen Nernst–Dewar bahwa $C_V(T) \to 0$ saat $T \to 0$; kegagalan model Drude klasik yang meramalkan tambahan $\frac{3}{2}R$ dari elektron bebas pada logam (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{el}}^{\text{klasik}} = \frac{3}{2}R$ per mol elektron bebas, $T_F$ suhu Fermi logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model klasik memprediksi logam monovalen memiliki $C_V = 3R + \frac{3}{2}R = \frac{9}{2}R$, bertentangan dengan observasi $C_V \approx 3R$ di suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga $300\,\mathrm{K}$, $C_p$ terukur sekitar $24{,}44\,\mathrm{J\,mol^{-1}\,K^{-1}}$, jauh di bawah $\frac{9}{2}R = 37{,}41\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Ashcroft &amp; Mermin, 1976). Latihan: Hitung persentase kesalahan prediksi klasik Drude terhadap nilai eksperimen Cu pada $300\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Mekanika kuantum gas elektron bebas terdegenerasi diringkas khusus pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mendorong transisi konseptual ke kuantisasi Planck–Einstein di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu-satunya kegagalan ekipartisi hanyalah tidak memadainya aproksimasi harmonik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kuantisasi Energi Osilator Harmonik dan Statistik Bose–Einstein</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan perangkat mekanika kuantum dan statistik yang diperlukan untuk menurunkan kapasitas panas Einstein maupun Debye tanpa melompati langkah matematis.</p>
  <details>
  <summary><h3>A. Spektrum energi osilator harmonik kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi partisi satu modus vibrasi terkuantisasi beserta energi titik nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $Z_1$, energi rata-rata $\langle \varepsilon \rangle$, dan energi titik nol satu modus.</p>
  <h4>Poin bahasan</h4><p>Nilai eigen $\varepsilon_n = (n + \frac{1}{2})\hbar\omega$; deret geometri fungsi partisi kanonik; pemisahan energi titik nol $\frac{1}{2}\hbar\omega$ yang tidak memengaruhi $C_V$ (Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta = (k_B T)^{-1}$, $\omega$ frekuensi sudut osilator, $n = 0,1,2,\dots$ bilangan kuantum okupansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi partisi: $Z_1 = \sum_{n=0}^{\infty} e^{-\beta\hbar\omega(n+1/2)} = \frac{e^{-\beta\hbar\omega/2}}{1 - e^{-\beta\hbar\omega}}$, sehingga $\langle \varepsilon \rangle = \hbar\omega(\frac{1}{2} + \frac{1}{e^{\beta\hbar\omega}-1})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\hbar\omega/k_B = 300\,\mathrm{K}$ pada $T = 300\,\mathrm{K}$, faktor okupansi rata-rata adalah $\langle n \rangle = (e^1 - 1)^{-1} = 0{,}582$ (Kittel, 2005). Latihan: Hitung $\langle n \rangle$ pada $T = 100\,\mathrm{K}$ dan $T = 1000\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan suku anharmonik kuartik maupun kubik.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menurunkan rumus Einstein di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $\frac{1}{2}\hbar\omega$ seolah-olah bergantung pada suhu ketika menghitung $C_V = \partial U/\partial T$.</p>
  </details>
  <details>
  <summary><h3>B. Konsep fonon sebagai kuasipartikel bosonik</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan eksitasi terkuantisasi gelombang kisi sebagai gas boson tak berinteraksi dengan potensial kimia nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa jumlah fonon tidak lestari dan $\mu = 0$.</p>
  <h4>Poin bahasan</h4><p>Analogi kuantisasi medan elektromagnetik (foton) dan medan elastik (fonon); distribusi Bose–Einstein dengan $\mu = 0$; sifat gelombang dan partikel fonon (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$n_{\mathrm{BE}}(\omega, T) = [\exp(\hbar\omega / k_B T) - 1]^{-1}$, $\mu$ potensial kimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena fonon dapat diciptakan dan dimusnahkan bebas dalam kesetimbangan termal pada volume dan suhu tetap, minimisasi $F(T,V,\{N_\lambda\})$ memberikan $\mu = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat suhu sebuah kristal berfrekuensi tunggal $\omega = 4\times 10^{13}\,\mathrm{rad\,s^{-1}}$ naik dari $150\,\mathrm{K}$ ke $300\,\mathrm{K}$, jumlah fonon rata-rata per modus meningkat lebih dari dua kali lipat. Latihan: Buktikan bahwa untuk $\hbar\omega \ll k_B T$, berlaku $n_{\mathrm{BE}} \approx k_B T/\hbar\omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hamburan fonon–fonon atau konduktivitas termal (dibahas di buku lain dalam rumpun yang sama).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan osilator lokal (Bab 4) dengan gelombang elastik terdelokalisasi (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan suku potensial kimia tak nol pada distribusi Bose–Einstein fonon dalam kesetimbangan.</p>
  </details>
  <details>
  <summary><h3>C. Rapat keadaan modus vibrasi $g(\omega)$</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan peralihan dari penjumlahan diskrit atas vektor gelombang $\mathbf{k}$ menjadi integral kontinu atas frekuensi $\omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan energi dalam dan $C_V$ dalam bentuk integral terhadap rapat keadaan fonon $g(\omega)$.</p>
  <h4>Poin bahasan</h4><p>Syarat normalisasi $\int_0^{\omega_{\max}} g(\omega)\,d\omega = 3pN$; bentuk umum integral kapasitas panas kisi harmonik; bobot fungsi jendela termal (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$g(\omega)$ rapat keadaan fonon ($\mathrm{rad^{-1}\,s}$), $x = \hbar\omega / k_B T$ variabel tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan umum harmonik: $C_V(T) = k_B \int_0^{\infty} g(\omega) \frac{x^2 e^x}{(e^x - 1)^2}\,d\omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Fungsi bobot $W(x) = x^2 e^x/(e^x - 1)^2$ bernilai $1$ saat $x \to 0$, $0{,}921$ saat $x = 1$, dan hanya $0{,}0045$ saat $x = 10$ (modus beku). Latihan: Hitung nilai $W(x)$ pada $x = 2$ dan $x = 5$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sistem harmonik tanpa pergeseran frekuensi bergantung suhu.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka pemersatu bagi $g(\omega) = 3N\delta(\omega - \omega_E)$ (Einstein) dan $g(\omega) \propto \omega^2$ (Debye).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor normalisasi total $3pN$ saat mendefinisikan $g(\omega)$ untuk kristal dengan lebih dari satu atom per sel.</p>
  </details>
  <details>
  <summary><h3>D. Energi bebas Helmholtz kisi kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk analitik $F(T,V)$ dan entropi $S(T,V)$ dari spektrum modus vibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $U$, $S$, dan $C_V$ secara konsisten dari $F(T,V)$.</p>
  <h4>Poin bahasan</h4><p>Rumus $F = \sum_\lambda [\frac{1}{2}\hbar\omega_\lambda + k_B T \ln(1 - e^{-\beta\hbar\omega_\lambda})]$; turunan terhadap suhu untuk entropi dan kapasitas panas (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{vib}}$ energi bebas vibrasional, $S_{\text{vib}} = -(\partial F_{\text{vib}}/\partial T)_V$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $F_{\text{vib}}$, diferensiasi memberi $S_{\text{vib}} = k_B \sum_\lambda [\frac{x_\lambda}{e^{x_\lambda}-1} - \ln(1 - e^{-x_\lambda})]$ dengan $x_\lambda = \hbar\omega_\lambda/(k_B T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas klasik $x_\lambda \ll 1$, suku pertama mendekati $1$ dan suku kedua mendekati $-\ln x_\lambda$, menghasilkan $S_{\text{vib}} \approx 3R[1 + \ln(T/\Theta_{\text{log}})]$. Latihan: Verifikasi $\partial U/\partial T = C_V$ untuk satu modus tunggal.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kontribusi entropi konfigurasi cacat kristal.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada analisis termodinamika quasi-harmonik di Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada suku logaritma di ekspresi $F_{\text{vib}}$.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pembekuan modus vibrasi (freeze-out)</h3></summary>
  <p><strong>Catatan:</strong> Memahami secara fisis bagaimana perbandingan $\hbar\omega$ terhadap $k_B T$ mematikan kontribusi modus tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan suhu transisi aktif–beku suatu modus optik maupun akustik.</p>
  <h4>Poin bahasan</h4><p>Definisi suhu karakteristik $\Theta = \hbar\omega/k_B$; kriteria $T \ll \Theta$ (beku), $T \approx \Theta$ (aktif sebagian), dan $T \gg \Theta$ (klasik) (Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>$x = \Theta/T$; ambang praktis $W(x) < 0{,}05$ tercapai saat $x > 7{,}3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $x = \frac{h\nu}{k_B T}$; dengan $1\,\mathrm{THz} \leftrightarrow 47{,}99\,\mathrm{K}$ dan $1\,\mathrm{meV} \leftrightarrow 11{,}60\,\mathrm{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modus optik intan pada $40\,\mathrm{THz}$ memiliki $\Theta \approx 1920\,\mathrm{K}$; pada $T = 300\,\mathrm{K}$ ($x = 6{,}40$), kontribusinya hanya $6{,}8\,\%$ dari batas klasik. Latihan: Tentukan faktor $W(x)$ bagi modus $10\,\mathrm{THz}$ pada $T = 300\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena pelunakan modus (soft mode) dekat transisi struktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi intuisi fisik kunci sebelum membedah model Einstein (Bab 4) dan Debye (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Mengonversi energi fonon dari meV ke K memakai faktor terbalik atau salah satuan $\mathrm{cm^{-1}}$ vs THz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Model Einstein: Osilator Kuantum Berfrekuensi Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model kuantum pertama kapasitas panas zat padat (Einstein, 1907), termasuk penurunan eksak, batas asimtotik, dan keunggulan serta keterbatasannya.</p>
  <details>
  <summary><h3>A. Asumsi dasar dan rapat keadaan delta Dirac</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan hipotesis Einstein bahwa seluruh atom bergetar independen pada satu frekuensi tunggal $\omega_E$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan seluruh asumsi fisis model Einstein dan bentuk $g_E(\omega)$.</p>
  <h4>Poin bahasan</h4><p>Pengabaian kopling elastik antar-atom tetangga; frekuensi tunggal $\omega_E$; suhu Einstein $\Theta_E = \hbar\omega_E/k_B$; representasi $g_E(\omega) = 3N\delta(\omega - \omega_E)$ (Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_E$ frekuensi sudut Einstein, $\Theta_E$ suhu Einstein (K), $\delta$ fungsi delta Dirac.</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi: $\int_0^\infty 3N\delta(\omega - \omega_E)\,d\omega = 3N$ untuk kristal monoatomik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada intan, Einstein (1907) mencocokkan data eksperimen memakai $\Theta_E \approx 1320\,\mathrm{K}$ ($\nu_E \approx 27{,}5\,\mathrm{THz}$). Latihan: Hitung $\omega_E$ dan energi kuantum $\hbar\omega_E$ (dalam meV) untuk $\Theta_E = 240\,\mathrm{K}$ (Cu).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan dispersi frekuensi gelombang akustik.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus khusus paling sederhana dari kerangka umum Subbab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model Einstein salah sama sekali padahal sangat baik memodelkan cabang optik terlokalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan fungsi kapasitas panas Einstein $C_V^E(T)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup kapasitas panas molar Einstein dari energi dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan mengevaluasi fungsi Einstein $E(x)$ pada berbagai nilai $x = \Theta_E/T$.</p>
  <h4>Poin bahasan</h4><p>Energi dalam $U_m = 3R\Theta_E/(e^{\Theta_E/T} - 1)$ (mengabaikan energi titik nol); diferensiasi terhadap $T$; definisi fungsi Einstein $E(x) = x^2 e^x/(e^x - 1)^2$ (Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_V^E(T) = 3R(\Theta_E/T)^2 \frac{e^{\Theta_E/T}}{(e^{\Theta_E/T} - 1)^2}$, $x = \Theta_E/T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan rantai $\frac{d}{dT} = -\frac{\Theta_E}{T^2}\frac{d}{dx}$ pada $U_m = U_0 + 3R\Theta_E(e^x - 1)^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga dengan $\Theta_E = 240\,\mathrm{K}$ pada $T = 100\,\mathrm{K}$ ($x = 2{,}40$), diperoleh $C_V^E = 15,76\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Ashcroft &amp; Mermin, 1976). Latihan: Hitung $C_V^E$ pada $T = 200\,\mathrm{K}$ dan $T = 500\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu jenis atom dengan frekuensi tunggal isotropik.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan langsung dengan nilai Debye $C_V^D(100\,\mathrm{K})$ pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\sinh$ yang keliru atau melupakan kuadrat pada $(e^x - 1)^2$ di penyebut.</p>
  </details>
  <details>
  <summary><h3>C. Batas suhu tinggi ($T \gg \Theta_E$) dan ekspansi deret</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi pemulihan hukum Dulong–Petit beserta suku koreksi kuantum pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspansi deret $C_V^E(T)$ hingga orde $(\Theta_E/T)^2$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $e^x = 1 + x + x^2/2 + \dots$; pemulihan $C_V^E \to 3R[1 - \frac{1}{12}(\Theta_E/T)^2 + \dots]$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kecil $x = \Theta_E/T \ll 1$, koefisien koreksi $-1/12$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan $\frac{x^2 e^x}{(e^x - 1)^2} = (\frac{x/2}{\sinh(x/2)})^2 \approx 1 - \frac{x^2}{12} + \frac{x^4}{240}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T = 3\Theta_E$ ($x = 1/3$), pendekatan orde kedua memberi $C_V^E/3R \approx 1 - 1/108 = 0{,}9907$, sangat dekat dengan nilai eksak $0{,}9908$. Latihan: Tentukan rasio $T/\Theta_E$ minimal agar $C_V^E$ mencapai $95\,\%$ dari $3R$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencantumkan koreksi anharmonik yang justru menaikkan $C_p$ melewati $3R$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas klasik Bab 2 dengan pendekatan Debye pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada koreksi pertama (menulis $+x^2/12$ alih-alih $-x^2/12$).</p>
  </details>
  <details>
  <summary><h3>D. Batas suhu rendah ($T \ll \Theta_E$) dan peluruhan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa model Einstein turun terlalu cepat mendekati nol mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk asimtotik $C_V^E \sim 3R(\Theta_E/T)^2 e^{-\Theta_E/T}$ dan menjelaskan akar fisiknya.</p>
  <h4>Poin bahasan</h4><p>Batas $x \gg 1$: $e^x - 1 \approx e^x$; peluruhan eksponensial; ketidaksesuaian tajam dengan hukum eksperimen $T^3$ (Einstein, 1907; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$x = \Theta_E/T \gg 1$, faktor aktivasi Boltzmann $e^{-\Theta_E/T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $(e^x - 1)^2 \approx e^{2x}$, diperoleh $C_V^E(T) \approx 3R(\Theta_E/T)^2 e^{-\Theta_E/T}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($\Theta_E = 240\,\mathrm{K}$) pada $T = 20\,\mathrm{K}$ ($x = 12$), nilai Einstein hanya $0,0221\,\mathrm{J\,mol^{-1}\,K^{-1}}$, jauh lebih kecil dari prediksi Debye $0,385\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Ashcroft &amp; Mermin, 1976). Latihan: Hitung rasio $C_V^E/C_V^D$ pada $T = 10\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Menyoroti kegagalan pada modus akustik panjang, bukan pada modus optik.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan ilmiah lahirnya model kontinum Debye di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktor $(\Theta_E/T)^2$ mendominasi sehingga $C_V^E$ meledak saat $T \to 0$.</p>
  </details>
  <details>
  <summary><h3>E. Fitting historis Einstein pada intan dan peranan modern</h3></summary>
  <p><strong>Catatan:</strong> Menilai keberhasilan Einstein (1907) pada intan serta aplikasi kontemporer untuk modus optik dan efek rattling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan keberhasilan kualitatif model Einstein dan kapan ia justru dipakai bersama model Debye.</p>
  <h4>Poin bahasan</h4><p>Perbandingan data intan Weber dengan kurva $\Theta_E = 1320\,\mathrm{K}$; kegagalan pada $T < 200\,\mathrm{K}$; pemakaian suku Einstein pada padatan klatrat/termoelektrik dan modus optik (Einstein, 1907; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Model campuran Debye–Einstein: $C_V = C_V^D(\Theta_D) + \sum_j w_j C_V^E(\Theta_{E,j})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan regresi nonlinear kuadrat terkecil untuk menentukan $\Theta_E$ optimal terhadap data $C_V(T)$ rentang menengah–tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T = 300\,\mathrm{K}$, model Einstein ($\Theta_E = 1320\,\mathrm{K}$) memberi $C_V^E = 6,08\,\mathrm{J\,mol^{-1}\,K^{-1}}$, dekat dengan eksperimen intan $\approx 6{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Einstein, 1907). Latihan: Jelaskan mengapa atom tamu di dalam sangkar skutterudite cocok dimodelkan sebagai osilator Einstein.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika kisi molekul organik kompleks.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 dengan model hibrida pada Bab 13 dan studi kasus material Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio $\Theta_E / \Theta_D$ selalu tepat bernilai $1$ (faktanya $\Theta_E \approx 0{,}75\,\Theta_D$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kegagalan Model Einstein dan Peran Gelombang Kolektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan secara konseptual mengapa anggapan osilator independen gagal pada suhu rendah dan bagaimana kopling antar-atom melahirkan spektrum kontinu.</p>
  <details>
  <summary><h3>A. Anomali logaritmik data kriogenik vs peluruhan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kemiringan data eksperimen suhu rendah terhadap kurva Einstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan ketidaksesuaian orde besaran antara prediksi Einstein dan data kalorimetri pada $T < \Theta_D/10$.</p>
  <h4>Poin bahasan</h4><p>Plot $\ln(C_V T^2)$ terhadap $1/T$ untuk menguji peluruhan eksponensial; plot $\ln C_V$ terhadap $\ln T$ yang mengungkap kemiringan $3$ pada isolator (Debye, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan log–log $p = d(\ln C_V)/d(\ln T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk hukum pangkat $C_V \propto T^p$, grafik log–log berupa garis lurus bergradien $p$; model Einstein menghasilkan gradien yang terus membesar $\Theta_E/T - 2$ saat $T \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada KCl atau Ag di suhu $10\,\mathrm{K}$, gradien terukur mendekati $3$, bukan eksponensial curam seperti yang diprediksi Einstein. Perhitungan cepat: pada perak (Ag, $\Theta_D = 225\,\mathrm{K}$, $\Theta_E = 175\,\mathrm{K}$) di suhu kriogenik $T = 10\,\mathrm{K}$, model Einstein memberi $C_V^E \approx 1{,}9\times 10^{-4}\,\mathrm{J\,mol^{-1}\,K^{-1}}$, sedangkan hukum $T^3$ Debye memberi $0{,}171\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (mendekati data eksperimen). Latihan: Tunjukkan bahwa untuk $C_V = A T^2 e^{-\Theta_E/T}$, $\ln(C_V T^2)$ linier terhadap $1/T$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpangan pada suhu sangat rendah akibat cacat atau elektron.</p>
  <h4>Keterkaitan</h4><p>Menguatkan motivasi peralihan dari Bab 4 ke Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Menilai kecocokan model hanya dari deviasi absolut kecil di suhu rendah alih-alih deviasi relatif.</p>
  </details>
  <details>
  <summary><h3>B. Kopling antar-atom dan munculnya modus panjang gelombang besar</h3></summary>
  <p><strong>Catatan:</strong> Memahami secara fisis bahwa getaran satu atom menarik atom tetangga membentuk gelombang elastik kolektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa energi kuantum minimum bisa sekecil mungkin pada kristal makroskopis.</p>
  <h4>Poin bahasan</h4><p>Gaya pemulih harmonik antar-tetangga; hubungan dispersi linier $\omega \approx v_s k$ untuk $k \to 0$; konsekuensi tidak adanya celah energi minimum bagi modus akustik (Born &amp; von Kármán, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_s$ kecepatan bunyi ($\mathrm{m\,s^{-1}}$), $k = 2\pi/\lambda$ bilangan gelombang ($\mathrm{m^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada batas panjang gelombang besar ($\lambda \gg a$), berlaku $\omega(k) = v_s k$ sehingga energi eksitasi terkecil adalah $\hbar v_s (2\pi/L) \to 0$ saat ukuran kristal $L \to \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal berdimensi $L = 1\,\mathrm{cm}$ dengan $v_s = 4000\,\mathrm{m\,s^{-1}}$, frekuensi akustik terendah sekitar $0{,}4\,\mathrm{MHz}$, setara suhu hanya $1{,}9\times 10^{-5}\,\mathrm{K}$. Latihan: Hitung frekuensi minimum jika $L = 100\,\mathrm{nm}$ (nanopartikel).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kuantisasi ukuran nanokristal secara mendalam (diringkas di Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke rantai atomik Bab 6 dan batas kontinum Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan modus kolektif akustik dengan osilator atom lokal yang terisolasi.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum vibrasi akustik versus optik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua jenis cabang fonon berdasarkan gerak relatif atom dalam sel primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku $\omega(k)$ saat $k \to 0$ pada cabang akustik dan cabang optik.</p>
  <h4>Poin bahasan</h4><p>Cabang akustik ($\omega \to 0$ saat $k \to 0$, gerak sefase); cabang optik ($\omega \to \omega_0 > 0$ saat $k \to 0$, gerak berlawanan fase); polarisasi longitudinal (LA, LO) dan transversal (TA, TO) (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$3$ cabang akustik, $3p - 3$ cabang optik untuk basis $p$ atom.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi cabang: jika $\lim_{k \to 0} \omega_s(k) = 0$ maka cabang akustik; selain itu optik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silikon (kisi intan, $p = 2$) memiliki 3 cabang akustik (1 LA, 2 TA) dan 3 cabang optik (1 LO, 2 TO) dengan frekuensi optik di titik $\Gamma$ sekitar $15{,}6\,\mathrm{THz}$ (Kittel, 2005). Latihan: Hitung jumlah cabang akustik dan optik untuk $\mathrm{Al_2O_3}$ ($p = 10$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aturan seleksi spektroskopi Raman/IR.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan mengapa model Debye–Einstein gabungan (Bab 13) akurat untuk senyawa poliatomik.</p>
  <h4>Kesalahan umum</h4><p>Mengira cabang optik tidak pernah berkontribusi pada kapasitas panas padahal sangat penting di suhu menengah–tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Born–von Kármán terhadap kapasitas panas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sejarah paralel makalah Born &amp; von Kármán (1912) yang memodelkan kristal diskrit sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan filosofis antara pendekatan diskrit Born–von Kármán dan kontinum Debye.</p>
  <h4>Poin bahasan</h4><p>Syarat batas periodik Born–von Kármán; penentuan spektrum $\omega_s(\mathbf{k})$ dari konstanta gaya antar-atom; kelebihan akurasi dibanding Debye (Born &amp; von Kármán, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks dinamik $\mathbf{D}(\mathbf{k})$, nilai eigen $\omega_s^2(\mathbf{k})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diskretisasi vektor gelombang dalam ruang resiprokal: $\Delta k_i = 2\pi / L_i$ dengan $N$ titik $\mathbf{k}$ di dalam zona Brillouin pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kubus $L = 1\,\mathrm{cm}$, volume satu keadaan di ruang-$\mathbf{k}$ adalah $(2\pi/L)^3 = 2{,}48\times 10^8\,\mathrm{m^{-3}}$. Latihan: Buktikan bahwa jumlah titik $\mathbf{k}$ dalam zona Brillouin pertama tepat sama dengan $N$ sel primitif.</p>
  <h4>Batas Cakupan</h4><p>Formalisme matriks dinamik 3D lengkap dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kegagalan Einstein (Bab 4) dengan dinamika kisi modern (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran penting syarat batas periodik dalam menghitung kerapatan titik $\mathbf{k}$.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria perbandingan model Einstein dan Debye</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metrik kuantitatif perbandingan kedua model pada seluruh rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara model Einstein, Debye, atau gabungan sesuai kebutuhan analisis dan rentang suhu.</p>
  <h4>Poin bahasan</h4><p>Perbandingan jumlah parameter bebas, perilaku $T \to 0$, perilaku $T \gg \Theta$, dan kemampuan merepresentasikan puncak optik (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif $\delta C = (C_{\text{model}} - C_{\text{eksp}})/C_{\text{eksp}}$, suhu karakteristik efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria $\chi^2$ tereduksi dan inspeksi residual di tiga rezim: $T < \Theta_D/10$, $\Theta_D/10 \le T \le \Theta_D$, dan $T > \Theta_D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($T = 20\,\mathrm{K}$, $\Theta_D = 343\,\mathrm{K}$, $\Theta_E = 267\,\mathrm{K}$), prediksi Debye ($0{,}385\,\mathrm{J\,mol^{-1}\,K^{-1}}$) jauh lebih dekat terhadap data eksperimen tembaga ($\approx 0{,}47\,\mathrm{J\,mol^{-1}\,K^{-1}}$) dibanding prediksi Einstein ($0{,}007\,\mathrm{J\,mol^{-1}\,K^{-1}}$) yang meleset satu orde besaran akibat peluruhan eksponensial. Latihan: Rancang tabel keputusan pemilihan model untuk (a) argon padat $T=5\,\mathrm{K}$, (b) NaCl $T=300\,\mathrm{K}$, dan (c) skutterudite.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan DFPT penuh untuk desain material presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan evaluasi sebelum memasuki konstruksi teknis Bab 6–8.</p>
  <h4>Kesalahan umum</h4><p>Menilai kedua model hanya dari nilai batas suhu tinggi karena keduanya sama-sama memberi $3R$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Dinamika Rantai Atomik 1D: Monoatomik dan Diatomik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi dispersi fonon dan rapat keadaan secara analitik dari sistem 1D paling sederhana sebelum digeneralisasi ke 3D.</p>
  <details>
  <summary><h3>A. Persamaan gerak dan dispersi rantai monoatomik 1D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan relasi dispersi $\omega(k) = 2\sqrt{\kappa/m}\,|\sin(ka/2)|$ dan zona Brillouin pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan relasi dispersi rantai 1D serta menentukan frekuensi potong maksimum dan kecepatan bunyi.</p>
  <h4>Poin bahasan</h4><p>Hukum Hooke tetangga terdekat; substitusi gelombang berjalan $u_n = A e^{i(kna - \omega t)}$; batas zona Brillouin $-\pi/a \le k \le \pi/a$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$a$ konstanta kisi (m), $m$ massa atom (kg), $\kappa$ konstanta pegas ($\mathrm{N\,m^{-1}}$), $\omega_{\max} = 2\sqrt{\kappa/m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi memberi $-m\omega^2 = \kappa(e^{ika} + e^{-ika} - 2) = -4\kappa\sin^2(ka/2)$, sehingga $\omega(k) = \omega_{\max}|\sin(ka/2)|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $m = 10^{-25}\,\mathrm{kg}$, $\kappa = 25\,\mathrm{N\,m^{-1}}$, dan $a = 3\,\text{\AA}$, maka $\omega_{\max} = 3{,}16\times 10^{13}\,\mathrm{rad\,s^{-1}}$ dan $v_s = a\sqrt{\kappa/m} = 4743\,\mathrm{m\,s^{-1}}$. Latihan: Hitung kecepatan grup $v_g = d\omega/dk$ di titik $k = \pi/(2a)$ dan $k = \pi/a$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mempertimbangkan interaksi tetangga terdekat.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan analitik menuju rantai diatomik (Subbab 6.B) dan kisi 3D (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $v_g$ tetap sama dengan $v_s$ hingga tepi zona Brillouin (faktanya $v_g(\pi/a) = 0$).</p>
  </details>
  <details>
  <summary><h3>B. Rantai diatomik 1D dan celah frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dua cabang dispersi (akustik dan optik) akibat perbedaan massa $M_1 \neq M_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung frekuensi tepi zona dan lebar celah frekuensi pada rantai diatomik.</p>
  <h4>Poin bahasan</h4><p>Persamaan gerak terkopel dua subkisi; determinan sekuler $2\times 2$; akar $\omega_{\pm}^2$; munculnya celah frekuensi antara $\sqrt{2\kappa/M_1}$ dan $\sqrt{2\kappa/M_2}$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$M_1 > M_2$ dua massa dalam sel primitif sepanjang $a$, $\mu_{\text{red}} = M_1 M_2/(M_1 + M_2)$ massa tereduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi: $\omega_{\pm}^2 = \kappa(\frac{1}{M_1}+\frac{1}{M_2}) \pm \kappa\sqrt{(\frac{1}{M_1}+\frac{1}{M_2})^2 - \frac{4\sin^2(ka/2)}{M_1 M_2}}$. Di $k=0$, $\omega_+ = \sqrt{2\kappa/\mu_{\text{red}}}$ dan $\omega_- = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $M_1 = 2M_2$, frekuensi tepi zona $k = \pi/a$ adalah $\omega_- = \sqrt{2\kappa/M_1}$ dan $\omega_+ = \sqrt{2\kappa/M_2} = \sqrt{2}\,\omega_-$. Latihan: Tunjukkan bahwa bila $M_1 = M_2$, celah frekuensi lenyap dan kembali ke rantai monoatomik.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan perbedaan konstanta pegas antar-pasangan ikatan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara transparan asal-usul cabang optik pada senyawa seperti NaCl (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Salah menetapkan panjang sel primitif menjadi jarak antar-atom $a/2$ alih-alih periode pengulangan $a$.</p>
  </details>
  <details>
  <summary><h3>C. Rapat keadaan 1D dan singularitas van Hove</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $g_{1D}(\omega)$ analitik dan memahami divergensi di tepi pita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $g_{1D}(\omega) = \frac{2N}{\pi}\frac{1}{\sqrt{\omega_{\max}^2 - \omega^2}}$ dan memverifikasi normalisasinya.</p>
  <h4>Poin bahasan</h4><p>Hubungan $g(\omega) = \frac{L}{\pi}|dk/d\omega|$; perilaku konstan di $\omega \to 0$; divergensi terintegralkan di $\omega \to \omega_{\max}$ (singularitas van Hove 1D) (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_g = d\omega/dk$ kecepatan grup, $g_{1D}(\omega)$ rapat keadaan 1D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rantai monoatomik, $|d\omega/dk| = \frac{a}{2}\sqrt{\omega_{\max}^2 - \omega^2}$, menghasilkan $g_{1D}(\omega) = \frac{2N}{\pi\sqrt{\omega_{\max}^2 - \omega^2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Verifikasi normalisasi $\int_0^{\omega_{\max}} g_{1D}(\omega)\,d\omega = \frac{2N}{\pi}\arcsin(1) = N$. Latihan: Hitung fraksi modus dengan frekuensi $\omega \le 0{,}5\,\omega_{\max}$ (jawaban: $1/3$).</p>
  <h4>Batas Cakupan</h4><p>Singularitas 1D bersifat dapat diintegralkan dan tidak menyebabkan kapasitas panas divergen.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan rapat keadaan 2D ($g \propto \omega$) dan 3D ($g \propto \omega^2$) pada Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap divergensi $g(\omega_{\max})$ berarti kapasitas panas menjadi tak hingga pada suhu tertentu.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas panas linier 1D ($C_V \propto T$) pada suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kaitan langsung antara dimensi $d$ dan eksponen hukum pangkat suhu rendah $C_V \propto T^d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan perilaku $C_V^{1D} \propto T$ pada batas suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Integral energi dalam 1D dengan $g_{1D} \approx \frac{L}{\pi v_s}$; substitusi $x = \hbar\omega/k_B T$; nilai $\int_0^\infty \frac{x^2 e^x}{(e^x - 1)^2}\,dx = \frac{\pi^2}{3}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Theta_{1D} = \pi\hbar v_s / (a k_B)$ suhu Debye 1D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $T \ll \Theta_{1D}$, diperoleh $C_V^{1D}(T) = \frac{\pi^2}{3} R \frac{T}{\Theta_{1D}} = \frac{\pi k_B^2 L}{3\hbar v_s} T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem rantai polimer kaku atau kawat karbon satu dimensi menunjukkan kontribusi kisi linier $C_V^{1D} = \frac{\pi^2}{3}R(T/\Theta_{1D})$; untuk $\Theta_{1D} = 1000\,\mathrm{K}$ pada $T = 20\,\mathrm{K}$, diperoleh $C_V^{1D} = 0{,}547\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Turunkan integral $C_V^{2D} \propto T^2$ untuk lapisan grafena 2D.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila tidak ada kopling elastik antar-rantai yang mengubah perilaku ke 3D.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan konteks dimensi rendah pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua zat padat harus mengikuti $T^3$ tanpa mengecek dimensi elastiknya.</p>
  </details>
  <details>
  <summary><h3>E. Efek interaksi tetangga kedua terhadap dispersi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana gaya jangkauan lebih panjang mengubah lengkungan kurva dispersi dan kecepatan bunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku $\kappa_2$ pada persamaan gerak rantai 1D.</p>
  <h4>Poin bahasan</h4><p>Suku $\kappa_2(u_{n+2} + u_{n-2} - 2u_n)$; modifikasi $\omega^2(k)$; perubahan posisi puncak frekuensi dan penurunan frekuensi tepi zona relatif terhadap model Debye (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_1$ konstanta tetangga pertama, $\kappa_2$ konstanta tetangga kedua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relasi dispersi: $\omega^2(k) = \frac{4\kappa_1}{m}\sin^2(ka/2) + \frac{4\kappa_2}{m}\sin^2(ka)$, dengan kecepatan bunyi $v_s = a\sqrt{(\kappa_1 + 4\kappa_2)/m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\kappa_2 = 0{,}25\,\kappa_1$, kecepatan bunyi naik $\sqrt{2}$ kali sementara frekuensi di tepi zona $k = \pi/a$ tidak berubah. Latihan: Tentukan rasio $\kappa_2/\kappa_1$ yang menyebabkan ketidakstabilan (frekuensi imajiner) di dalam zona Brillouin.</p>
  <h4>Batas Cakupan</h4><p>Hanya ilustratif untuk analisis kestabilan fonon harmonik 1D.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pemahaman dispersi nyata dari hamburan neutron di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda negatif $\kappa_2$ yang dapat muncul pada interaksi logam dan menyebabkan pelunakan pita.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gelombang Elastik dalam Kristal 3D dan Rapat Keadaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas gelombang kisi dari 1D ke 3D dalam aproksimasi kontinum elastik sebagai fondasi langsung model Debye.</p>
  <details>
  <summary><h3>A. Persamaan elastisitas Christoffel dalam media kontinum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tensor konstanta elastik $C_{ijkl}$ dengan kecepatan gelombang bunyi 3D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan Christoffel dan menghitung kecepatan longitudinal ($v_L$) dan transversal ($v_T$) pada medium isotropik.</p>
  <h4>Poin bahasan</h4><p>Hukum Hooke tensorial; persamaan gerak elastik; tiga polarisasi (1 LA, 2 TA) per arah propagasi; rumus $v_L$ dan $v_T$ dari modulus Lamé atau $B$ dan $G$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho$ rapat massa ($\mathrm{kg\,m^{-3}}$), $B$ modulus ruah (Pa), $G$ modulus geser (Pa), $v_L$, $v_T$ kecepatan gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada padatan isotropik: $v_L = \sqrt{\frac{B + 4G/3}{\rho}}$ dan $v_T = \sqrt{\frac{G}{\rho}}$. Selalu berlaku $v_L > v_T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($\rho = 8960\,\mathrm{kg\,m^{-3}}$, $B = 140\,\mathrm{GPa}$, $G = 48\,\mathrm{GPa}$), diperoleh $v_L = 4772\,\mathrm{m\,s^{-1}}$ dan $v_T = 2315\,\mathrm{m\,s^{-1}}$. Latihan: Hitung $v_L$ dan $v_T$ aluminium ($\rho = 2700$, $B = 76\,\mathrm{GPa}$, $G = 26\,\mathrm{GPa}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gelombang permukaan Rayleigh atau panduan gelombang.</p>
  <h4>Keterkaitan</h4><p>Menyediakan nilai kecepatan rata-rata $v_m$ bagi suhu Debye elastik di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $v_L = v_T$ dalam menghitung suhu Debye dari data elastik.</p>
  </details>
  <details>
  <summary><h3>B. Penghitungan modus di ruang-$\mathbf{k}$ dan definisi $v_m$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rapat keadaan 3D per cabang dan mendefinisikan kecepatan bunyi rata-rata harmonik pangkat tiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $g_D(\omega) = \frac{3V}{2\pi^2 v_m^3}\omega^2$ dari volume bola di ruang-$\mathbf{k}$.</p>
  <h4>Poin bahasan</h4><p>Volume elemen $4\pi k^2 dk$ dibagi $(2\pi)^3/V$; penjumlahan atas 1 polarisasi longitudinal dan 2 transversal; definisi $3/v_m^3 = 1/v_L^3 + 2/v_T^3$ (Debye, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$v_m$ kecepatan bunyi efektif Debye ($\mathrm{m\,s^{-1}}$), $V$ volume kristal ($\mathrm{m^3}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $N_s(\omega) = \frac{V}{(2\pi)^3}\frac{4\pi}{3}(\omega/v_s)^3$, turunan $dN_s/d\omega$ menghasilkan $g_D(\omega) = \frac{V\omega^2}{2\pi^2}(\frac{1}{v_L^3} + \frac{2}{v_T^3}) = \frac{3V\omega^2}{2\pi^2 v_m^3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $v_L = 4772\,\mathrm{m\,s^{-1}}$ dan $v_T = 2315\,\mathrm{m\,s^{-1}}$ (Cu), diperoleh $v_m = 2601\,\mathrm{m\,s^{-1}}$ (didominasi modus transversal yang lebih lambat). Latihan: Buktikan bahwa modus transversal menyumbang lebih dari $85\,\%$ pada $3/v_m^3$ untuk $v_L \approx 2v_T$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi isotropik tidak berlaku presisi pada kristal sangat anisotropik seperti grafit.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti matematika dari model Debye di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetik $(v_L + 2v_T)/3$ alih-alih rata-rata harmonik pangkat tiga $v_m$.</p>
  </details>
  <details>
  <summary><h3>C. Anisotropi elastik dan kecepatan bunyi rata-rata arah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kristal kubik maupun heksagonal memerlukan integrasi sudut atas seluruh bola arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor anisotropi Zener $A$ dan memahami dampaknya terhadap $\Theta_D^{\text{el}}$.</p>
  <h4>Poin bahasan</h4><p>Konstanta elastik kubik $C_{11}, C_{12}, C_{44}$; rasio anisotropi Zener $A = 2C_{44}/(C_{11}-C_{12})$; integrasi sudut $\langle v_s^{-3}\rangle_{\Omega}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{11}, C_{12}, C_{44}$ dalam GPa; $A = 1$ untuk medium isotropik sempurna.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara umum, $\frac{3}{v_m^3} = \frac{1}{4\pi}\int \sum_{s=1}^3 \frac{1}{v_s^3(\theta,\phi)}\,d\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tembaga memiliki $C_{11}=168$, $C_{12}=121$, $C_{44}=75\,\mathrm{GPa}$, sehingga $A = 3{,}19$ (cukup anisotropik), sedangkan tungsten ($A \approx 1{,}01$) hampir isotropik. Latihan: Hitung $A$ untuk aluminium ($C_{11}=107$, $C_{12}=61$, $C_{44}=28\,\mathrm{GPa}$).</p>
  <h4>Batas Cakupan</h4><p>Tabel integrasi numerik untuk sistem triklinik tidak disajikan di sini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih kecil antara $\Theta_D^{\text{el}}$ dan $\Theta_D^{\text{cal}}$ pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $C_{44} = (C_{11}-C_{12})/2$ pada kristal kubik nyata tanpa menguji nilai $A$.</p>
  </details>
  <details>
  <summary><h3>D. Batas potong Debye $k_D$ dan frekuensi Debye $\omega_D$</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi zona Brillouin poliedris menjadi bola bervolume sama agar jumlah modus tepat $3N$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $k_D$, $\omega_D$, dan $\Theta_D$ dari kerapatan atom $n = N/V$ dan $v_m$.</p>
  <h4>Poin bahasan</h4><p>Syarat normalisasi $\int_0^{\omega_D} g_D(\omega)\,d\omega = 3N$; jari-jari bola Debye $k_D = (6\pi^2 n)^{1/3}$; definisi $\omega_D = v_m k_D$ dan $\Theta_D = \hbar\omega_D/k_B$ (Debye, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$n = N/V$ kerapatan jumlah atom ($\mathrm{m^{-3}}$), $k_D$ bilangan gelombang Debye ($\mathrm{m^{-1}}$), $\Theta_D$ suhu Debye (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\Theta_D = \frac{\hbar v_m}{k_B}(6\pi^2 N/V)^{1/3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($n = 8{,}49\times 10^{28}\,\mathrm{m^{-3}}$, $\Theta_D = 343\,\mathrm{K}$), frekuensi potongnya adalah $\nu_D = 7,15\,\mathrm{THz}$ dan $k_D = 1{,}71\times 10^{10}\,\mathrm{m^{-1}}$ (Kittel, 2005). Latihan: Hitung $k_D$ untuk aluminium ($n = 6{,}02\times 10^{28}\,\mathrm{m^{-3}}$).</p>
  <h4>Batas Cakupan</h4><p>Untuk kristal dengan $p$ atom per sel, $n$ menyatakan kerapatan atom total (atau sel dengan modifikasi yang konsisten).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada integral Debye di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang gelombang lebih pendek daripada dua kali jarak atom karena bola Debye memotong zona Brillouin secara aproksimatif.</p>
  </details>
  <details>
  <summary><h3>E. Rapat keadaan 3D: kontinum Debye versus kisi nyata</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva parabola $g_D(\omega) \propto \omega^2$ dengan puncak-puncak van Hove 3D hasil dinamika kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan di mana $g_D(\omega)$ tepat dan di mana ia meleset secara tajam.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian eksak $g(\omega) \to g_D(\omega)$ saat $\omega \to 0$; kegagalan di frekuensi tinggi akibat pendataran pita TA di tepi zona Brillouin; pemotongan tiba-tiba pada $\omega_D$ (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen frekuensi $\langle \omega^n \rangle$ untuk mengkarakterisasi bentuk $g(\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan momen ke-2 dan ke-($-3$): perilaku $T \to 0$ dikendalikan koefisien $\omega^2$ di dekat $\omega = 0$, sedangkan suhu tinggi dikendalikan $\langle \omega^2 \rangle$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga, puncak TA muncul di sekitar $5\,\mathrm{THz}$, sedangkan frekuensi potong Debye $\nu_D \approx 7{,}15\,\mathrm{THz}$ terlalu tinggi bagi cabang TA dan justru menimpa pita LA (Ashcroft &amp; Mermin, 1976). Latihan: Jelaskan secara kualitatif mengapa $\Theta_D(T)$ menunjukkan nilai minimum di sekitar $T \approx \Theta_D/10$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan DFT matriks dinamik dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan fenomena ketergantungan suhu $\Theta_D(T)$ di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira potongan tajam $g_D(\omega) = 0$ untuk $\omega > \omega_D$ mencerminkan sifat fisis riil kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Debye: Spektrum Penuh dan Integral Kapasitas Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan penurunan lengkap model Debye (1912), evaluasi fungsi Debye $D_3(x)$, serta kedua batas asimtotiknya.</p>
  <details>
  <summary><h3>A. Penurunan integral energi dalam dan $C_V^D(T)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus integral standar model Debye dengan variabel tak berdimensi $x = \hbar\omega / k_B T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan ekspresi integral Debye untuk $U_m(T)$ dan $C_V^D(T)$ langkah demi langkah.</p>
  <h4>Poin bahasan</h4><p>Substitusi $g_D(\omega) = 9N\omega^2/\omega_D^3$ ke integral Bose–Einstein; batas atas $x_D = \Theta_D/T$; definisi $C_V^D(T) = 9R(T/\Theta_D)^3 \int_0^{x_D} \frac{x^4 e^x}{(e^x - 1)^2}\,dx$ (Debye, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$x_D = \Theta_D/T$, fungsi Debye orde tiga $D_3(x_D) = \frac{3}{x_D^3}\int_0^{x_D} \frac{x^3}{e^x - 1}\,dx$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi dalam: $U_m = U_0 + 9RT(T/\Theta_D)^3 \int_0^{x_D} \frac{x^3}{e^x - 1}\,dx$. Diferensiasi terhadap $T$ menghasilkan rumus standar $C_V^D(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($\Theta_D = 343\,\mathrm{K}$), evaluasi numerik memberikan $C_V^D(100\,\mathrm{K}) = 14,77\,\mathrm{J\,mol^{-1}\,K^{-1}}$ dan $C_V^D(300\,\mathrm{K}) = 23,39\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Ashcroft &amp; Mermin, 1976). Latihan: Verifikasi bentuk ekuivalen $C_V^D/3R = 4 D_3(x_D) - \frac{3x_D}{e^{x_D} - 1}$ dengan integrasi parsial.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat untuk kristal monoatomik isotropik dengan $\Theta_D$ konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan komputasi bagi Bab 9 (hukum $T^3$) dan Bab 11 (analisis $\Theta_D(T)$).</p>
  <h4>Kesalahan umum</h4><p>Keliru memakai batas atas $\infty$ pada suhu menengah atau tinggi alih-alih $x_D = \Theta_D/T$.</p>
  </details>
  <details>
  <summary><h3>B. Batas suhu tinggi ($T \gg \Theta_D$) dan koreksi Thirring</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan pendekatan deret $C_V^D(T)$ menuju batas Dulong–Petit $3R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung deviasi kuantum $C_V^D$ dari $3R$ pada suhu $T \ge \Theta_D$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $x^2 e^x/(e^x - 1)^2 \approx 1 - x^2/12$; integrasi suku demi suku memberi $C_V^D(T) \approx 3R[1 - \frac{1}{20}(\Theta_D/T)^2 + \frac{1}{560}(\Theta_D/T)^4]$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien $-1/20$ untuk Debye dibanding $-1/12$ untuk Einstein.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\frac{x^4 e^x}{(e^x-1)^2} \approx x^2 - \frac{x^4}{12} + \frac{x^6}{240}$, lalu integralkan dari $0$ hingga $x_D$ dan kalikan $3/x_D^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga $300\,\mathrm{K}$ ($\Theta_D/T = 343/300 = 1{,}143$), deret orde dua memberi $C_V^D/3R \approx 1 - 1{,}307/20 = 0{,}935$, sangat dekat dengan nilai integral eksak $0,938$. Latihan: Hitung suhu $T/\Theta_D$ agar $C_V^D$ mencapai $99\,\%$ dari $3R$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengikutsertakan kontribusi ekspansi termal $C_p - C_V$.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kecocokan rasio $\Theta_E/\Theta_D = \sqrt{3/5} \approx 0{,}775$ pada suhu tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien $-1/12$ milik model Einstein ke dalam deret Debye.</p>
  </details>
  <details>
  <summary><h3>C. Hukum pangkat tiga $T^3$ pada suhu rendah ($T \ll \Theta_D$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum terkenal Debye $C_V^D = \frac{12\pi^4}{5}R(T/\Theta_D)^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan prefactor $12\pi^4 R/5$ dan menghitung $\beta$ untuk berbagai unsur.</p>
  <h4>Poin bahasan</h4><p>Perluasan batas atas integral $x_D \to \infty$; nilai eksak $\int_0^\infty \frac{x^4 e^x}{(e^x - 1)^2}\,dx = \frac{4\pi^4}{15}$; substitusi menghasilkan $C_V^D = \beta T^3$ (Debye, 1912).</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta = \frac{12\pi^4 R}{5\Theta_D^3} \approx \frac{1943,77}{\Theta_D^3}\,\mathrm{J\,mol^{-1}\,K^{-4}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi parsial: $\int_0^\infty \frac{x^4 e^x}{(e^x - 1)^2}\,dx = 4\int_0^\infty \frac{x^3}{e^x - 1}\,dx = 4\Gamma(4)\zeta(4) = 4(6)(\pi^4/90) = 4\pi^4/15$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($\Theta_D = 343\,\mathrm{K}$), diperoleh $\beta = 0,0482\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$; untuk intan ($\Theta_D = 2230\,\mathrm{K}$), $\beta = 0,000175\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$ (Tari, 2003). Latihan: Hitung $\beta$ untuk aluminium ($\Theta_D = 428\,\mathrm{K}$) dan silikon ($\Theta_D = 645\,\mathrm{K}$).</p>
  <h4>Batas Cakupan</h4><p>Validasi eksperimen dan batas ketat rezim $T^3$ diuraikan lengkap pada Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi pilar utama pengujian eksperimen kriogenik pada Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $p$ (jumlah atom per sel primitif) saat membandingkan $\beta$ per mol rumus senyawa vs per mol atom.</p>
  </details>
  <details>
  <summary><h3>D. Tabel nilai fungsi Debye dan evaluasi numerik Python/kuadratur</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan strategi numerik cepat dan akurat untuk menghitung $C_V^D(T/\Theta_D)$ tanpa tabel kertas usang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan kuadratur Gauss–Legendre atau aturan titik tengah untuk mengevaluasi integral Debye.</p>
  <h4>Poin bahasan</h4><p>Penghindaran overflow eksponensial untuk $x > 500$; penghindaran pembagian nol di $x \to 0$; tabel referensi nilai $C_V^D/3R$ pada $T/\Theta_D = 0{,}05; 0{,}1; 0{,}2; 0{,}5; 1{,}0; 2{,}0$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$T^* = T/\Theta_D$ suhu tereduksi Debye.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di Python, evaluasi $f(x) = x^4 e^x/(e^x-1)^2$ dengan batas aman: kembalikan $x^2$ untuk $x < 10^{-6}$ dan $0$ untuk $x > 500$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T^* = 0{,}1$, $C_V^D/3R \approx 0{,}076$; pada $T^* = 0{,}5$, $C_V^D/3R \approx 0{,}826$; pada $T^* = 1{,}0$, $C_V^D/3R \approx 0{,}952$. Latihan: Tulis skrip singkat untuk menentukan $T/\Theta_D$ di mana $C_V^D = 0{,}5 \times 3R$ (jawaban: sekitar $T/\Theta_D \approx 0{,}25$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi vektorisasi GPU.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pemetaan data laboratorium ke $\Theta_D(T)$ pada Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalami OverflowError atau NaN karena mengevaluasi exp(x) mentah saat $T \ll \Theta_D$.</p>
  </details>
  <details>
  <summary><h3>E. Hukum keadaan bersesuaian (law of corresponding states)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kurva $C_V/3R$ berbagai padatan monoatomik jatuh pada satu kurva universal jika diplot terhadap $T/\Theta_D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan kurva universal Debye untuk menaksir $C_V(T)$ suatu unsur dari satu titik data.</p>
  <h4>Poin bahasan</h4><p>Skalabilitas tunggal parameter $\Theta_D$; kolaps data eksperimen Ag, Al, C, Cu, Pb pada satu kurva $C_V/3R$ vs $T/\Theta_D$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel universal $T/\Theta_D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $C_V(T_1)$ diketahui untuk unsur A dengan $\Theta_{D,A}$, maka unsur B memiliki nilai $C_V/3R$ sama pada $T_2 = T_1 (\Theta_{D,B}/\Theta_{D,A})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium ($\Theta_D = 428\,\mathrm{K}$) pada $50\,\mathrm{K}$ ($T^* = 0{,}117$) memiliki $C_V^D = 2,89\,\mathrm{J\,mol^{-1}\,K^{-1}}$, setara dengan tembaga ($\Theta_D = 343\,\mathrm{K}$) pada $40{,}1\,\mathrm{K}$. Latihan: Cari suhu padanan pada intan ($\Theta_D = 2230\,\mathrm{K}$).</p>
  <h4>Batas Cakupan</h4><p>Kolaps tidak sempurna pada unsur dengan struktur kristal atau ikatan kimia sangat berbeda.</p>
  <h4>Keterkaitan</h4><p>Membuka diskusi batas validitas satu-parameter $\Theta_D$ pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua logam berbeda pada suhu Kelvin mutlak yang sama tanpa menormalisasi terhadap $\Theta_D$.</p>
  </details>
  <details>
  <summary><h3>F. Energi titik nol Debye dan entropi pada batas Debye</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan energi titik nol kisi kontinum dan fungsi entropi molar Debye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $U_0 = \frac{9}{8}R\Theta_D$ dan $S_D(T)$ pada batas suhu rendah maupun tinggi.</p>
  <h4>Poin bahasan</h4><p>Integrasi $\frac{1}{2}\hbar\omega g_D(\omega)$ dari $0$ hingga $\omega_D$; makna $U_0 = \frac{9}{8}R\Theta_D$; entropi suhu rendah $S_D = \frac{1}{3}C_V^D$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$U_0$ energi titik nol molar ($\mathrm{J\,mol^{-1}}$), $S_D(T)$ entropi Debye.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $U_0 = \frac{9N_A\hbar}{2\omega_D^3}\int_0^{\omega_D} \omega^3\,d\omega = \frac{9}{8}R\Theta_D$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($\Theta_D = 343\,\mathrm{K}$), energi titik nolnya adalah $U_0 = 3{,}21\,\mathrm{kJ\,mol^{-1}}$; untuk intan ($\Theta_D = 2230\,\mathrm{K}$), $U_0 = 20{,}86\,\mathrm{kJ\,mol^{-1}}$. Latihan: Hitung entropi Debye tembaga pada $T = 10\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung energi kohesif total kristal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi formulasi termodinamika dari Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $U_0$ berkontribusi pada kapasitas panas terukur karena nilainya besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hukum $T^3$ Debye pada Suhu Rendah: Bukti dan Batas Keabsahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus domain validitas hukum $T^3$ yang kerap salah diterapkan pada suhu terlalu tinggi.</p>
  <details>
  <summary><h3>A. Kriteria suhu sejati hukum $T^3$ ($T \le \Theta_D / 50$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa hukum $T^3$ murni hanya berlaku jauh di bawah $\Theta_D/10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah suatu rentang suhu eksperimen benar-benar berada di rezim $T^3$ sejati (Debye, 1912; Kittel, 2005).</p>
  <h4>Poin bahasan</h4><p>Pengaruh pendataran pita TA akibat dispersi diskrit kisi; aturan praktis $T < \Theta_D/50$ untuk kesesuaian $<1\,\%$ antara $\Theta_D^{\text{cal}}$ dan $\Theta_D^{\text{el}}$ (Ashcroft &amp; Mermin, 1976; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi relatif $\Delta = (\beta_{\text{eksp}} - \beta_{\text{el}})/\beta_{\text{el}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah ekor atas integral $x_D = \Theta_D/T > 15$ dan apakah energi fonon dominan $3\text{–}4\,k_B T$ masih berada di daerah linier kurva dispersi TA.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($\Theta_D = 343\,\mathrm{K}$), rezim $T^3$ murni tercapai di bawah $\sim 7\,\mathrm{K}$, sedangkan pada argon padat ($\Theta_D = 92\,\mathrm{K}$) di bawah $\sim 1{,}8\,\mathrm{K}$. Latihan: Tentukan batas atas suhu $T^3$ murni untuk intan dan silikon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyimpangan di bawah $0{,}1\,\mathrm{K}$ akibat efek ukuran sampel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 8.C dengan teknik plot Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan fitting $T^3$ pada data $20\text{–}50\,\mathrm{K}$ lalu menganggap nilai $\Theta_D$ yang didapat sebagai konstanta sejati.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi suhu rendah lanjutan: suku $T^5$ dan $T^7$</h3></summary>
  <p><strong>Catatan:</strong> Memperluas hukum pangkat tiga dengan suku koreksi dispersi kisi $\beta T^3 + \delta T^5 + \dots$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan tanda dan asal fisis suku $T^5$ dari kelengkungan dispersi $\omega(k) = v_s k - c k^3$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $g(\omega) = a_2\omega^2 + a_4\omega^4 + \dots$; munculnya suku $C_{\text{lat}} = \beta T^3 + \beta_5 T^5 + \beta_7 T^7$; koefisien $\beta_5 > 0$ karena dispersi melengkung ke bawah (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta_5$ koefisien kuartik kisi ($\mathrm{J\,mol^{-1}\,K^{-6}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada plot $C_{\text{lat}}/T^3$ terhadap $T^2$, intersep adalah $\beta$ dan kemiringan awal adalah $\beta_5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan kurva $C_{\text{lat}}/T^3$ pada banyak kristal kubik di atas $\Theta_D/50$ menandakan $\beta_5 > 0$ (ekivalen dengan penurunan awal $\Theta_D(T)$). Latihan: Buktikan secara dimensi bahwa suku $a_4\omega^4$ pada $g(\omega)$ menghasilkan $C_V \propto T^5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek anharmonik suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung bentuk kurva $\Theta_D(T)$ di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan kenaikan $C/T^3$ di suhu menengah sebagai anomali magnetik tanpa memeriksa dispersi fonon.</p>
  </details>
  <details>
  <summary><h3>C. Uji kesetaraan $\Theta_D$ kalorimetrik versus $\Theta_D$ elastik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan suhu Debye hasil ekstrapolasi $T \to 0$ dengan prediksi murni kecepatan bunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan kecocokan maupun selisih antara $\Theta_D(0)^{\text{cal}}$ dan $\Theta_D^{\text{el}}$.</p>
  <h4>Poin bahasan</h4><p>Bukti historis bahwa saat $T \to 0$, $\Theta_D^{\text{cal}} \to \Theta_D^{\text{el}}$ dalam batas galat eksperimen $\pm 1\,\%$ (contoh Cu, Al, KCl, NaCl); deteksi kontribusi non-kisi tersembunyi bila keduanya berbeda jauh (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Theta_D^{\text{cal}}$ dari kalorimetri, $\Theta_D^{\text{el}}$ dari konstanta elastik ultrasonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih persentase $\delta = \frac{|\Theta_D^{\text{cal}} - \Theta_D^{\text{el}}|}{\Theta_D^{\text{el}}} \times 100\,\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga pada $T \to 0$, baik pengukuran kalorimetri maupun elastik konvergen ke $\Theta_D \approx 343\text{–}345\,\mathrm{K}$ (selisih $<1\,\%$). Perhitungan cepat: untuk perak (Ag, $\Theta_D = 225\,\mathrm{K}$), $\beta = 1943{,}76/225^3 = 0{,}171\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$; pada $T = 4\,\mathrm{K}$, $C_L = 10{,}9\,\mathrm{mJ\,mol^{-1}\,K^{-1}}$. Latihan: Jika suatu isolator memberikan $\Theta_D^{\text{cal}} = 180\,\mathrm{K}$ namun $\Theta_D^{\text{el}} = 240\,\mathrm{K}$, sebutkan dua penyebab fisik yang mungkin (mis. anomali Schottky atau modus lokal rendah).</p>
  <h4>Batas Cakupan</h4><p>Metode pengukuran ultrasonik dibahas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Merupakan salah satu konfirmasi paling meyakinkan bagi teori Debye (1912).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $\Theta_D^{\text{el}}$ yang diukur pada $300\,\mathrm{K}$ dengan $\Theta_D^{\text{cal}}$ di $4\,\mathrm{K}$ tanpa koreksi pengerasan modulus.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan kapasitas panas (boson peak) pada padatan amorf</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kaca dan polimer amorf menunjukkan puncak $C_V/T^3$ yang jauh melampaui batas Debye.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tanda eksperimen boson peak pada plot $C_V/T^3$ terhadap $T$.</p>
  <h4>Poin bahasan</h4><p>Penyimpangan universal gelas silika ($\mathrm{SiO_2}$) di sekitar $5\text{–}15\,\mathrm{K}$; tambahan kontribusi kuasi-linier $C_V \propto T$ di bawah $1\,\mathrm{K}$ akibat sistem dua-tingkat (TLS) (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kelebihan $(C_V - C_V^D)/T^3$, suhu puncak boson $T_{\text{peak}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $C_V/T^3$ terhadap $\ln T$ menonjolkan puncak boson dengan jelas dibanding plot $C_V$ linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada silika amorf $\mathrm{SiO_2}$ di suhu $\sim 10\,\mathrm{K}$, nilai $C_V/T^3$ mencapai beberapa kali lipat nilai yang diprediksi dari kecepatan bunyi (Tari, 2003). Perhitungan cepat: pada gelas silika ($\mathrm{SiO_2}$), plot $C_V/T^3$ memuncak (*boson peak*) di sekitar $T \approx 10\,\mathrm{K}$ dengan amplitudo sekitar $4$ hingga $5$ kali batas Debye akustik. Latihan: Bandingkan bentuk plot $C_V/T^3$ kristal kuarsa dengan kaca silika.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan model teoretis sistem dua-tingkat amorf dibatasi pada pengantar konseptual.</p>
  <h4>Keterkaitan</h4><p>Memberi peringatan batas cakupan saat menganalisis sampel non-kristalin.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\Theta_D$ kaca dari kemiringan $C_V/T$ tanpa menyadari keberadaan kontribusi linier TLS.</p>
  </details>
  <details>
  <summary><h3>E. Efek ketebalan/ukuran sampel pada panjang gelombang fonon</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan panjang gelombang termal dominan sebanding dengan dimensi fisik sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung panjang gelombang fonon dominan $\lambda_{\text{dom}}$ pada suhu $T$.</p>
  <h4>Poin bahasan</h4><p>Kriteria $\lambda_{\text{dom}} \approx h v_m / (3 k_B T)$; pemotongan modus rendah pada nanopartikel atau film tipis sub-mikrometer; deviasi ke bawah dari hukum $T^3$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{dom}}$ panjang gelombang dominan (m), $d$ ukuran karakteristik sampel (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan taksiran $\lambda_{\text{dom}} \approx \frac{h v_m}{3 k_B T}$. Efek ukuran penting bila $\lambda_{\text{dom}} \gtrsim d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($v_m = 2601\,\mathrm{m\,s^{-1}}$) di $T = 1\,\mathrm{K}$, $\lambda_{\text{dom}} \approx 41\,\mathrm{nm}$; sehingga nanopartikel berukuran $20\,\mathrm{nm}$ sudah mulai menyimpang dari hukum $T^3$. Latihan: Hitung suhu mulai munculnya efek ukuran pada nanopartikel $10\,\mathrm{nm}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap sistem dimensi rendah dilanjutkan di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas ukuran di Subbab 5.B dengan eksperimen nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan luas permukaan spesifik saat menafsirkan kapasitas panas bubuk nano.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemisahan Kontribusi Elektronik dan Kisi di Suhu Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teknik standar analisis grafik $C/T = \gamma + \beta T^2$ pada logam normal serta sumber gangguan yang harus diwaspadai.</p>
  <details>
  <summary><h3>A. Persamaan gabungan $C(T) = \gamma T + \beta T^3$ pada logam normal</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan suku fermion terdegenerasi dan boson akustik dalam satu hukum sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan parameter $\gamma$ (Sommerfeld) dan $\beta$ (Debye) dari regresi linier data $C/T$ terhadap $T^2$.</p>
  <h4>Poin bahasan</h4><p>Model $C/T = \gamma + \beta T^2$; ekstraksi $\gamma$ dari intersep $T^2 \to 0$ dan $\beta$ dari kemiringan; konversi $\beta \to \Theta_D$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma$ koefisien Sommerfeld ($\mathrm{mJ\,mol^{-1}\,K^{-2}}$), $\beta$ koefisien kisi ($\mathrm{mJ\,mol^{-1}\,K^{-4}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari kemiringan $m = \beta$, hitung $\Theta_D = (12\pi^4 R / 5\beta)^{1/3} = (1943{,}76 / \beta_{\text{SI}})^{1/3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data logam menunjukkan intersep $\gamma = 0{,}695\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ dan gradien $\beta = 0{,}0481\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$, menghasilkan $\Theta_D = (1943{,}76 / 4{,}81\times 10^{-5})^{1/3} = 343\,\mathrm{K}$ (Cu) (Ashcroft &amp; Mermin, 1976). Latihan: Hitung $\Theta_D$ dari gradien $\beta = 0{,}0248\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$ (Al).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk logam berat fermion berat dengan massa efektif sangat bergantung suhu atau superkonduktor di bawah $T_c$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung menuju pembahasan gas elektron Sommerfeld di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan mJ untuk $\beta$ namun memasukkan $1943{,}76$ dalam J saat menghitung akar pangkat tiga $\Theta_D$.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan suhu persilangan elektron–fonon $T^*$</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ambang suhu di mana kontribusi kisi mulai mengalahkan kontribusi elektron konduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $T^* = \sqrt{\gamma/\beta}$ dan menilai dominasi pada rentang pengukuran.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rasio $C_{\text{el}}/C_{\text{lat}} = \gamma/(\beta T^2)$; dominasi elektron pada $T \ll T^*$ dan fonon pada $T \gg T^*$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$T^* = \sqrt{\gamma/\beta}$ (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setarakan $\gamma T^* = \beta (T^*)^3 \Rightarrow T^* = \sqrt{\gamma/\beta}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aluminium ($\gamma = 1{,}35\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$, $\beta = 0{,}0248\,\mathrm{mJ\,mol^{-1}\,K^{-4}}$), diperoleh $T^* = \sqrt{1{,}35/0{,}0248} = 7{,}38\,\mathrm{K}$. Latihan: Tentukan suhu di mana $C_{\text{el}}$ hanya $1\,\%$ dari $C_{\text{lat}}$ pada tembaga.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila logam berada dalam fase normal (tidak superkonduktif).</p>
  <h4>Keterkaitan</h4><p>Memperkuat navigasi rezim di Subbab 1.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kontribusi elektron dapat diabaikan pada $T = 2\,\mathrm{K}$ hanya karena sangat kecil pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian regresi $C/T$ terhadap $T^2$ dan pemilihan rentang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana titik terlalu tinggi (efek $T^5$) atau terlalu rendah (ekor Schottky) membiaskan $\gamma$ dan $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan uji sensitivitas rentang fitting dengan membandingkan residual.</p>
  <h4>Poin bahasan</h4><p>Pengaruh pembobotan galat tak seragam (heteroskedastisitas); uji penambahan suku $\beta_5 T^4$; diagnosis kelengkungan ke atas maupun ke bawah pada grafik $C/T$ vs $T^2$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Model kuadratik dalam $T^2$: $C/T = \gamma + \beta T^2 + \beta_5 T^4$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $\gamma$ berubah $>2\,\%$ saat batas atas rentang suhu diturunkan dari $10\,\mathrm{K}$ ke $5\,\mathrm{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika terdapat kenaikan tiba-tiba $C/T$ saat $T^2 \to 0$, regresi linier naif pada $2\text{–}10\,\mathrm{K}$ akan melebih-lebihkan $\gamma$ dan meremehkan $\beta$. Perhitungan cepat: untuk elektron dengan $E_F = 7{,}0\,\mathrm{eV}$ ($T_F = 81\,200\,\mathrm{K}$), $\gamma_{\text{fe}} = 0{,}506\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ sehingga pada $T = 1\,\mathrm{K}$, $C_e = 0{,}506\,\mathrm{mJ\,mol^{-1}\,K^{-1}}$. Latihan: Jelaskan strategi pemilihan rentang suhu optimal memakai analisis residual.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma MCMC Bayesian.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori ekspansi $T^5$ (Bab 9.B) dengan praktik olah data laboratorium (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menjalankan regresi kuadrat terkecil tanpa bobot ketika ketidakpastian relatif $\delta C/C$ konstan.</p>
  </details>
  <details>
  <summary><h3>D. Ekor Schottky nuklir ($A/T^2$) dan anomali pengotor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tambahan suku $A T^{-2}$ yang muncul di bawah $1\,\mathrm{K}$ akibat pemisahan tingkat energi inti atau ion paramagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan dan memisahkan ekor Schottky dari kontribusi elektron dan kisi.</p>
  <h4>Poin bahasan</h4><p>Rumus $C_{\text{tot}} = A T^{-2} + \gamma T + \beta T^3$; asal-usul fisika pemisahan Zeeman/hiperhalus; contoh pada Cu dan logam tanah jarang (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$A$ koefisien ekor Schottky suhu tinggi ($\mathrm{J\,K\,mol^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada batas $k_B T \gg \Delta$ (celah energi tingkat terendah), berlaku $C_{\text{Sch}} \propto (\Delta/k_B T)^2$, sehingga $C T^2 \approx A + \gamma T^3 + \beta T^5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Plot $C T^2$ terhadap $T^3$ membantu menentukan $A$ langsung dari intersep sebelum mengurangkannya dari data. Perhitungan cepat: dengan $A = 0{,}02\,\mathrm{mJ\,K\,mol^{-1}}$, $C_{\text{Sch}}(0{,}2\,\mathrm{K}) = 0{,}500\,\mathrm{mJ\,mol^{-1}\,K^{-1}}$ dan $C_{\text{Sch}}(0{,}5\,\mathrm{K}) = 0{,}080\,\mathrm{mJ\,mol^{-1}\,K^{-1}}$, jauh melampaui $\gamma T$ pada $T < 0{,}5\,\mathrm{K}$. Latihan: Tunjukkan secara matematis bahwa fungsi Schottky dua-level memiliki ekor $T^{-2}$ saat $T \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika relaksasi spin–kisi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi identifikasi anomali pada Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Membuang titik data $T < 1\,\mathrm{K}$ secara sembarangan tanpa memodelkan kemungkinan adanya ekor Schottky.</p>
  </details>
  <details>
  <summary><h3>E. Efek medan magnet pada pemisahan kontribusi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana medan magnet luar $B$ menggeser anomali paramagnetik tanpa mengubah $\beta$ kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang uji perbandingan data medan nol ($B=0$) versus bermedan ($B>0$).</p>
  <h4>Poin bahasan</h4><p>Ketidaktergantungan $C_{\text{lat}}$ pada medan magnet $B$ pada padatan non-magnetostriktif; pergeseran puncak Schottky paramagnetik proporsional terhadap $B$; pemeriksaan konsistensi $\beta$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$B$ induksi magnetik (T), $\mu_B$ magneton Bohr, $g_J$ faktor Landé.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva $C(T, B_1)$ dan $C(T, B_2)$; bila $\Delta C$ bergeser mengikuti skala $B/T$, maka penyumbangnya bersifat paramagnetik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Puncak Schottky ion spin-$1/2$ ($g=2$) pada $B = 2\,\mathrm{T}$ muncul di sekitar $T_{\max} \approx 0{,}417\,g\mu_B B/k_B \approx 1{,}12\,\mathrm{K}$. Latihan: Hitung lokasi puncak bila medan magnet dinaikkan menjadi $5\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek de Haas–van Alphen atau fase superkonduktor.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai protokol kendali eksperimen sebelum publikasi nilai $\Theta_D$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh ketergantungan $C(T,B)$ selalu berasal dari elektron konduksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Suhu Debye Efektif $\Theta_D(T)$ sebagai Diagnostik Spektrum Fonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara membaca deviasi padatan nyata terhadap model Debye ideal melalui kurva $\Theta_D(T)$.</p>
  <details>
  <summary><h3>A. Definisi dan ekstraksi $\Theta_D(T)$ dari data eksperimen</h3></summary>
  <p><strong>Catatan:</strong> Mengubah setiap titik data $C_V(T)$ menjadi satu nilai suhu Debye efektif melalui inversi numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak kurva $\Theta_D(T)$ dari tabel eksperimen $C_V(T)$.</p>
  <h4>Poin bahasan</h4><p>Persamaan implisit $C_V^{\text{eksp}}(T) = C_V^D(T/\Theta_D(T))$; metode pencarian akar (bisection atau Newton–Raphson); sensitivitas besar di dekat batas Dulong–Petit (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Theta_D(T)$ suhu Debye efektif (K), $f(\Theta_D) = C_V^D(T/\Theta_D) - C_V^{\text{eksp}}(T) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $C_V^D$ fungsi monoton naik terhadap $T/\Theta_D$, akar unik selalu ada selama $0 < C_V^{\text{eksp}}(T) < 3R$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $C_V(100\,\mathrm{K}) = 16{,}0\,\mathrm{J\,mol^{-1}\,K^{-1}}$ ($0{,}641 \times 3R$), inversi fungsi Debye memberikan $\Theta_D(100\,\mathrm{K}) \approx 315\,\mathrm{K}$. Latihan: Jelaskan mengapa galat $\pm 0{,}5\,\%$ pada $C_V$ dapat menyebabkan ketidakpastian $\Theta_D$ melebihi $10\,\%$ saat $T > \Theta_D$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku ketika $C_V$ sudah melampaui $3R$ akibat efek anharmonik atau kontribusi non-kisi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik utama untuk Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menginversi data $C_p$ langsung tanpa mengurangkan $C_p - C_V$ dan $C_{\text{el}}$ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi cekungan (minimum) $\Theta_D(T)$</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa hampir semua kristal kubik menunjukkan penurunan $\Theta_D(T)$ di sekitar $T \approx \Theta_D/15\text{–}\Theta_D/10$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan minimum $\Theta_D(T)$ dengan dispersi akustik transversal (TA) yang melandai.</p>
  <h4>Poin bahasan</h4><p>Batas $\Theta_D(0)$ dikendalikan $v_m$; kenaikan cepat populasi pita TA datar meningkatkan $C_V$ di atas prediksi Debye; pemulihan ke $\Theta_D(\infty)$ di suhu tinggi (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\min}$ suhu lokasi minimum $\Theta_D(T)$, $\Theta_D(\infty)$ batas harmonik suhu tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu tinggi harmonik, $\Theta_D(\infty) = \frac{\hbar}{k_B}\sqrt{\frac{5}{3}\langle \omega^2 \rangle}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga, $\Theta_D(T)$ turun dari $\sim 343\,\mathrm{K}$ (di $T \to 0$) menjadi minimum $\sim 312\,\mathrm{K}$ di sekitar $30\text{–}40\,\mathrm{K}$, lalu naik kembali mendekati $\sim 320\,\mathrm{K}$ (Tari, 2003). Latihan: Bandingkan bentuk kurva $\Theta_D(T)$ antara kristal FCC (Cu) dan kristal intan (Si, Ge).</p>
  <h4>Batas Cakupan</h4><p>Bukan pertanda transisi fasa struktural apabila perubahannya halus dan kontinu.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan analisis suku $T^5$ pada Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap variasi $10\,\%$ pada $\Theta_D(T)$ berarti model Debye rusak total atau data eksperimen salah.</p>
  </details>
  <details>
  <summary><h3>C. Korelasi antara $\Theta_D(0)$ dan sifat makroskopis (kekerasan, titik leleh)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan skala energi fonon dengan parameter ikatan dan rumus Lindemann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir $\Theta_D$ secara kasar dari titik leleh $T_m$, massa molar $M$, dan volume molar $V_m$.</p>
  <h4>Poin bahasan</h4><p>Korelasi kualitatif: padatan kaku/ringan (intan, Be) memiliki $\Theta_D$ tinggi, sedangkan lunak/berat (Pb, In) memiliki $\Theta_D$ rendah; rumus empiris Lindemann (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_m$ titik leleh (K), $c_L$ konstanta Lindemann.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Lindemann: $\Theta_D \approx c_L \sqrt{\frac{T_m}{M V_m^{2/3}}}$ (dengan $c_L \approx 120\text{–}140$ dalam satuan cgs/konvensional).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan tembaga ($T_m = 1358\,\mathrm{K}$, $\Theta_D = 343\,\mathrm{K}$) sebagai kalibrasi, unsur lebih berat seperti emas ($M$ lebih besar, $T_m = 1337\,\mathrm{K}$) terprediksi memiliki $\Theta_D \approx 170\,\mathrm{K}$ (eksperimen: $165\,\mathrm{K}$). Latihan: Taksir $\Theta_D$ perak dari data $T_m$ dan $V_m$ relatif terhadap Cu.</p>
  <h4>Batas Cakupan</h4><p>Bersifat heuristik dan dapat meleset pada kristal ikatan kovalen terarah yang sangat kaku.</p>
  <h4>Keterkaitan</h4><p>Membantu pengecekan cepat kewajaran nilai $\Theta_D$ hasil eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus Lindemann memiliki akurasi sejajar pengukuran kalorimetri atau ultrasonik.</p>
  </details>
  <details>
  <summary><h3>D. Peran momen frekuensi $\Theta_D(n)$ dalam dinamika kisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan variasi suhu Debye dengan momen ke-$n$ dari rapat keadaan fonon $g(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti fisis dari $\Theta_D(-3)$, $\Theta_D(0)$, dan $\Theta_D(2)$.</p>
  <h4>Poin bahasan</h4><p>Definisi Barron–Berg–Morrison $\omega_D(n) = [\frac{n+3}{3}\langle \omega^n \rangle]^{1/n}$; $\Theta_D(-3) = \Theta_D(0)$; $\Theta_D(2) = \Theta_D(\infty)$ (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle \omega^n \rangle = \frac{\int \omega^n g(\omega)\,d\omega}{\int g(\omega)\,d\omega}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga momen langsung dari $g(\omega)$ hasil DFPT atau hamburan neutron untuk merekonstruksi profil $\Theta_D(T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk model Debye ideal dengan spektrum $\omega^2$, berlaku identitas $\omega_D(n) = \omega_D$ untuk semua $n > -3$. Latihan: Tunjukkan bahwa $\langle \omega^2 \rangle = \frac{3}{5}\omega_D^2$ pada distribusi Debye ideal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas momen negatif $n \le -3$ yang divergen di 3D.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis antara eksperimen kalorimetri (Bab 17) dan perhitungan DFT (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu Debye suhu tinggi ($n=2$) dengan rata-rata frekuensi $\langle \omega \rangle$ ($n=1$).</p>
  </details>
  <details>
  <summary><h3>E. Pendeteksian transisi fasa struktural melalui anomali $\Theta_D(T)$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lonjakan tajam atau diskontinuitas $\Theta_D(T)$ menyingkap perubahan simetri kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil halus dispersi fonon dari anomali transisi fasa orde satu/dua.</p>
  <h4>Poin bahasan</h4><p>Pelunakan modus menjelang transisi martensitik atau feroelektrik; puncak tajam $C_p(T)$ yang membuat $\Theta_D(T)$ anjlok drastis; metode kurva latar (baseline) (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta S_{\text{tr}} = \int \frac{C_{\text{eks}}}{T}\,dT$ entropi transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun latar belakang Debye/Einstein dari daerah jauh di atas dan bawah transisi, lalu integralkan kelebihan $C_{\text{eks}}/T$ untuk menghitung $\Delta S_{\text{tr}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah kristal mengalami puncak kapasitas panas berkelebihan $15\,\mathrm{J\,mol^{-1}\,K^{-1}}$ dengan lebar efektif $4\,\mathrm{K}$ di sekitar $T = 120\,\mathrm{K}$, taksiran $\Delta S_{\text{tr}} \approx 0{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Bandingkan $\Delta S_{\text{tr}}$ ini terhadap entropi konfigurasi $R\ln 2 = 5{,}76\,\mathrm{J\,mol^{-1}\,K^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksponen kritis universal Ising/Heisenberg secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada Bab 18 (studi kasus anomali nyata).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan ekstraksi $\Theta_D$ di puncak transisi fasa tempat $C_V$ melampaui $3R$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kapasitas Panas pada Sistem Dimensi Rendah dan Anisotropik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas hukum pangkat Debye ke material 2D (grafena, lapisan tipis), 1D (nanotube), serta padatan berlapis sangat anisotropik.</p>
  <details>
  <summary><h3>A. Hukum $T^2$ pada kristal 2D isotropik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kapasitas panas lapisan atom tunggal dengan cabang akustik dalam-bidang linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $C_V^{2D} \propto R(T/\Theta_{2D})^2$ dari rapat keadaan $g_{2D}(\omega) \propto \omega$.</p>
  <h4>Poin bahasan</h4><p>Jumlah keadaan 2D $N_s(\omega) \propto \omega^2$; turunan $g_{2D}(\omega) \propto \omega$; substitusi $x = \hbar\omega/k_B T$; integral $\int_0^\infty \frac{x^3 e^x}{(e^x - 1)^2}\,dx = 6\zeta(3)$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\zeta(3) \approx 1{,}20206$ konstanta Apéry, $\Theta_{2D}$ suhu Debye 2D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 2 cabang dalam-bidang linier ($\omega = v k$): $C_V^{2D}(T) = 12\zeta(3) R (T/\Theta_{2D})^2$ (normalisasi $2N$ modus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di bawah batas suhu tinggi, kapasitas panas kisi 2D dengan dua cabang akustik dalam bidang memenuhi $C_V^{2D} = 12\zeta(3)R(T/\Theta_{2D})^2$; untuk $\Theta_{2D} = 1000\,\mathrm{K}$ pada $T = 20\,\mathrm{K}$, diperoleh $C_V^{2D} = 0{,}048\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (jauh lebih besar dari hukum $T^3$ pada suhu sangat rendah). Latihan: Buktikan bahwa $\int_0^\infty \frac{x^3 e^x}{(e^x - 1)^2}\,dx = 3\int_0^\infty \frac{x^2}{e^x - 1}\,dx = 6\zeta(3)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan modus lentur kuadratik di luar bidang yang dibahas di Subbab 12.B.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi dimensi 1D (Bab 6.D) dan 3D (Bab 8.C).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum $T^3$ secara otomatis pada lapisan monolayer atom tanpa mengecek dimensi rapat keadaan.</p>
  </details>
  <details>
  <summary><h3>B. Modus lentur (flexural ZA) dan hukum $T$ pada grafena</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan anomali termal khas membran 2D yang memiliki dispersi kuadratik $\omega_{ZA}(k) = \alpha k^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $g_{ZA}(\omega) = \text{konstan}$ dan konsekuensinya $C_V^{ZA} \propto T$.</p>
  <h4>Poin bahasan</h4><p>Simetri rotasi membran 2D menghasilkan $\omega_{ZA} = \alpha k^2$; kerapatan keadaan konstan $g_{ZA}(\omega) = \frac{A}{4\pi\alpha}$; kontribusi linier $C_V^{ZA} \propto T$ mendominasi grafena pada suhu rendah (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha = \sqrt{\kappa_b/\rho_{2D}}$ kekakuan lentur efektif ($\mathrm{m^2\,s^{-1}}$), $A$ luas sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $k = \sqrt{\omega/\alpha}$, maka $k\,dk = d\omega/(2\alpha)$ sehingga $g_{ZA}$ konstan dan integral kapasitas panas memberi $C_V^{ZA} = \frac{\pi k_B^2 A}{12\hbar\alpha} T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada grafena bebas ($\kappa \approx 1{,}1\,\mathrm{eV}$, $\rho_{2D} \approx 7{,}6\times 10^{-7}\,\mathrm{kg\,m^{-2}}$, sehingga $\alpha = \sqrt{\kappa/\rho_{2D}} \approx 4{,}82\times 10^{-7}\,\mathrm{m^2\,s^{-1}}$ dan luas molar $A_m \approx 15\,780\,\mathrm{m^2\,mol^{-1}}$), modus lentur ZA memberikan $C_V^{ZA} = A_m \frac{\pi k_B^2 T}{12\hbar\alpha} \approx 0{,}465\,\mathrm{J\,mol^{-1}\,K^{-1}}$ pada $30\,\mathrm{K}$ (dan $1{,}551\,\mathrm{J\,mol^{-1}\,K^{-1}}$ pada $100\,\mathrm{K}$), mendominasi kapasitas panas suhu rendah. Latihan: Tunjukkan secara umum bahwa untuk $\omega \propto k^s$ di dimensi $d$, berlaku $C_V \propto T^{d/s}$.</p>
  <h4>Batas Cakupan</h4><p>Efek interaksi substrat yang membuka celah kecil pada ZA tidak dihitung secara detail.</p>
  <h4>Keterkaitan</h4><p>Mengecek kembali validitas aturan umum dimensi–dispersi $T^{d/s}$.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan seluruh kapasitas panas grafena pada suhu rendah murni $\propto T^2$.</p>
  </details>
  <details>
  <summary><h3>C. Grafit dan padatan berlapis (model Tarasov)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peralihan bertahap $T^3 \to T^2 \to T^1$ pada material sangat anisotropik seperti grafit dan heksagonal BN.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan dua suhu Debye ($\Theta_{\perp}$ antar-lapisan dan $\Theta_{\parallel}$ dalam-bidang) pada grafit (Ashcroft &amp; Mermin, 1976; Kittel, 2005).</p>
  <h4>Poin bahasan</h4><p>Ikatan kovalen kuat dalam bidang karbon dan ikatan van der Waals lemah antar-lapisan; pada $T < 1\,\mathrm{K}$ berlaku $T^3$, pada $10\text{–}100\,\mathrm{K}$ mendekati $T^2$; model Tarasov (Kittel, 2005; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Theta_{\parallel}$ suhu karakteristik dalam-bidang, $\Theta_{\perp}$ antar-lapisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kriteria peralihan: ketika $k_B T \gg \hbar\omega_{\perp}^{\max}$, modus antar-lapisan jenuh secara klasik dan perilaku termal dikendalikan lapisan 2D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berbeda dengan intan ($C_p \approx 6{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}$ di $300\,\mathrm{K}$), grafit memiliki $C_p \approx 8{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}$ karena modus antar-lapisan berfrekuensi rendah sudah aktif di suhu ruang. Latihan: Jelaskan perbedaan kurva $C_p(T)$ intan vs grafit pada $50\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interkalasi grafit atau superkonduktivitas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi studi perbandingan alotrop karbon dari Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai $\Theta_D$ isotropik tunggal untuk grafit dari $1\,\mathrm{K}$ hingga $1000\,\mathrm{K}$.</p>
  </details>
  <details>
  <summary><h3>D. Nanotube karbon dan rantai kuasi-1D</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perilaku kapasitas panas tabung nano karbon dinding tunggal (SWCNT) dan kristal kuasi-1D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kontribusi modus akustik 1D dari modus optik sub-pita melingkar.</p>
  <h4>Poin bahasan</h4><p>Kuantisasi vektor gelombang keliling menghasilkan sub-pita 1D; hukum linier $T$ pada suhu rendah; pelengkungan ke atas saat sub-pita optik pertama mulai aktif (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$d_t$ diameter nanotube (nm), $\Delta E_{\text{sub}}$ celah energi sub-pita melingkar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di bawah $k_B T \ll \Delta E_{\text{sub}}$, hanya 4 cabang akustik dasar (1 LA, 1 TW, 2 flex) yang aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Berkas (bundle) SWCNT memperlihatkan peralihan $T^3$ (antar-tabung) menuju $T^1$ di atas beberapa Kelvin ketika interaksi van der Waals antar-tabung teratasi. Perhitungan cepat: pada *single-walled carbon nanotube* (SWCNT) terisolasi dengan kecepatan bunyi akustik $v_L \approx 20\,\mathrm{km\,s^{-1}}$, kontribusi fonon 1D linier mendominasi di bawah $T \approx 10\,\mathrm{K}$ sebelum modus antar-tabung ikut aktif. Latihan: Hitung perkiraan energi sub-pita pertama untuk $d_t = 1{,}4\,\mathrm{nm}$ dan $v_s = 20\,\mathrm{km\,s^{-1}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek pengikatan molekul gas di dalam pori tabung.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan analisis rantai 1D pada Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kopling antar-tabung saat menafsirkan eksperimen bubuk CNT pada $T < 2\,\mathrm{K}$.</p>
  </details>
  <details>
  <summary><h3>E. Film tipis dan batas efek permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tambahan kapasitas panas permukaan proporsional terhadap luas permukaan $A$ ($\propto T^2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan kontribusi ruah ($\propto V T^3$) dari kontribusi permukaan ($\propto A T^2$).</p>
  <h4>Poin bahasan</h4><p>Gelombang permukaan Rayleigh; rasio luas terhadap volume $A/V \propto 1/d$; ekspresi total $C_V = b_3 V T^3 + b_2 A T^2$ pada film tipis atau bubuk kristal nano (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$b_3$ koefisien ruah, $b_2$ koefisien permukaan ($\mathrm{J\,m^{-2}\,K^{-3}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio kontribusi permukaan terhadap ruah sebanding dengan $(A/V) T^{-1} \propto (d T)^{-1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada film tipis berketebalan $d = 10\,\mathrm{nm}$, suku permukaan $T^2$ menjadi sangat signifikan di bawah $10\,\mathrm{K}$. Perhitungan cepat: untuk nanopartikel Ag berdiameter $d = 15\,\mathrm{nm}$ ($v_m \approx 1890\,\mathrm{m\,s^{-1}}$), pemotongan frekuensi bawah $\nu_{\min} \approx v_m/(2d) = 63\,\mathrm{GHz}$ ($T^* = h\nu_{\min}/k_B \approx 3{,}0\,\mathrm{K}$). Latihan: Tunjukkan cara menentukan $b_2$ dan $b_3$ dari serangkaian sampel dengan variasi diameter $d$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas efek tegangan permukaan intrinsik atau rekonstruksi atomik spesifik.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pembahasan ukuran dan dimensi setelah Bab 9.E.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan kapasitas panas sampel bubuk mikro/nano tanpa menyatakan luas permukaan spesifiknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Model Gabungan Debye–Einstein untuk Padatan Majemuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi pemodelan praktis bagi oksida, halida, keramik, dan material klatrat yang memiliki cabang akustik dan optik terpisah.</p>
  <details>
  <summary><h3>A. Alasan kegagalan model Debye tunggal pada senyawa poliatomik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa 3 cabang akustik dan $3p - 3$ cabang optik tidak cocok dipaksa ke satu suhu $\Theta_D$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kapan satu parameter $\Theta_D$ tidak cukup memodelkan data $C_V(T)$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan energi besar antara akustik dan optik pada kristal berbasis massa kontras tinggi (mis. $\mathrm{MgO}$, $\mathrm{Al_2O_3}$, $\mathrm{UO_2}$); batas suhu tinggi $3pR$ (Ashcroft &amp; Mermin, 1976; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$p$ jumlah atom per sel primitif, $3$ derajat akustik, $3p - 3$ derajat optik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rasio massa $M_{\text{berat}}/M_{\text{ringan}} > 3$, celah frekuensi optik–akustik lebar sehingga satu $\Theta_D$ menghasilkan kesalahan sistematik $>10\,\%$ di suhu menengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada oksida logam berat seperti $\mathrm{CeO_2}$ ($p=3$), getaran oksigen ringan memiliki frekuensi jauh lebih tinggi daripada kation serium. Perhitungan cepat: untuk $\mathrm{NaCl}$ ($p = 2$, $\Theta_D = 321\,\mathrm{K}$), batas Dulong–Petit molar adalah $3pR = 6R = 49{,}89\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Jelaskan perbedaan kurva $C_p(T)$ antara KCl ($M_K \approx M_{Cl}$) dan LiI ($M_{Li} \ll M_I$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transisi feroelektrik atau orde–tak orde.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rantai diatomik (Bab 6.B) dengan formulasi gabungan (Subbab 13.B).</p>
  <h4>Kesalahan umum</h4><p>Menormalisasi $C_p$ senyawa $AB$ terhadap $3R$ alih-alih $6R$ saat memeriksa hukum Dulong–Petit.</p>
  </details>
  <details>
  <summary><h3>B. Formulasi hibrida Debye–Einstein</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ekspresi aditif satu suku Debye (3 modus akustik) plus satu atau lebih suku Einstein ($3p-3$ modus optik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan dan menormalisasi model gabungan Debye–Einstein untuk basis $p$ atom.</p>
  <h4>Poin bahasan</h4><p>Rumus $C_V(T) = s_D C_V^D(T/\Theta_D) + \sum_j s_{E,j} C_V^E(T/\Theta_{E,j})$; aturan jumlah bobot $s_D + \sum_j s_{E,j} = p$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$s_D = 1$ (untuk 3 cabang akustik per sel primitif), $s_{E,j}$ bobot cabang optik ke-$j$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan batas suhu tinggi $\lim_{T \to \infty} C_V(T) = 3R(s_D + \sum_j s_{E,j}) = 3pR$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk senyawa biner $AB$ ($p = 2$), gunakan $s_D = 1$ ($\Theta_D$ untuk 3 akustik) dan $s_E = 1$ ($\Theta_E$ untuk 3 optik), sehingga total $6R$ saat $T \to \infty$. Perhitungan cepat: untuk senyawa biner $AB$ ($p = 2$, $\Theta_D = 300\,\mathrm{K}$, $\Theta_E = 600\,\mathrm{K}$) pada $T = 200\,\mathrm{K}$, $C_V = 22{,}35 + 12{,}38 = 34{,}73\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Susun pembagian bobot yang masuk akal untuk $\mathrm{CaF_2}$ ($p = 3$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan lebar pita cabang optik yang sangat lebar.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada analisis termodinamika keramik dan termoelektrik di Subbab 13.D.</p>
  <h4>Kesalahan umum</h4><p>Melanggar aturan jumlah bobot sehingga batas $T \to \infty$ tidak lagi tepat sama dengan $3pR$.</p>
  </details>
  <details>
  <summary><h3>C. Modus vibrasi internal molekul dalam kristal molekuler</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan vibrasi eksternal (translasional/librasional) dari vibrasi ikatan kovalen internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kapasitas panas kristal molekuler seperti $\mathrm{CO_2}$ padat atau benzena padat.</p>
  <h4>Poin bahasan</h4><p>Frekuensi librasi rendah (model Debye/Einstein rendah) versus vibrasi regang C–H/C–O sangat tinggi (data spektroskopi IR/Raman) (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{\nu}$ bilangan gelombang spektroskopi ($\mathrm{cm^{-1}}$), konversi $1\,\mathrm{cm^{-1}} \leftrightarrow 1{,}4388\,\mathrm{K}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $C_V = C_V^{\text{ekst}} + R \sum_{k=1}^{3n_{\text{int}}-6} E(\Theta_{E,k}/T)$ dengan $\Theta_{E,k} = 1{,}4388\,\tilde{\nu}_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Modus regang O=C=O pada $2349\,\mathrm{cm^{-1}}$ memiliki $\Theta_E = 3380\,\mathrm{K}$ sehingga sepenuhnya beku di suhu ruang. Latihan: Hitung kontribusi modus tekuk $\mathrm{CO_2}$ ($667\,\mathrm{cm^{-1}}$, degenerasi 2) pada $T = 200\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rotasi bebas (rotator plastik) menjelang titik leleh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan spektroskopi optik dengan data kalorimetri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh $3n_{\text{atom}}$ derajat kebebasan dalam kristal molekuler terisi pada suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Atom tamu rattling pada klatrat dan skutterudite</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis puncak kapasitas panas Einstein rendah yang menekan konduktivitas termal material termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak $\Theta_E$ dan jumlah atom tamu dari kelebihan $C_V/T^3$.</p>
  <h4>Poin bahasan</h4><p>Atom tamu (mis. La, Yb, Ba) bergetar hampir independen dalam sangkar atom besar; puncak lonceng khas pada plot $C_V/T^3$ terhadap $\ln T$; nilai $\Theta_E \sim 50\text{–}100\,\mathrm{K}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\max} \approx \Theta_E / 4{,}93$ posisi puncak kontribusi Einstein pada plot $C_V^E / T^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Theta_E \approx 4{,}93\,T_{\max}$ langsung dari puncak kelebihan $C_V/T^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika puncak kelebihan $C_V/T^3$ muncul di $T_{\max} = 14\,\mathrm{K}$, maka frekuensi osilator Einstein atom tamu setara $\Theta_E \approx 69\,\mathrm{K}$ ($\nu_E \approx 1{,}44\,\mathrm{THz}$). Latihan: Verifikasi secara numerik bahwa fungsi $E(x) x^3 = x^5 e^x/(e^x - 1)^2$ mencapai maksimum di $x \approx 4{,}93$.</p>
  <h4>Batas Cakupan</h4><p>Konduktivitas termal fonon dibahas pada buku terpisah dalam rumpun Fonon dan Sifat Termal.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi modern model Einstein (Bab 4) dalam rekayasa material energi.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan puncak lebar pada plot $C_V/T^3$ sebagai transisi fasa magnetik padahal merupakan modus Einstein murni.</p>
  </details>
  <details>
  <summary><h3>E. Identifiability dan pencegahan overfitting parameter</h3></summary>
  <p><strong>Catatan:</strong> Membahas risiko korelasi antar-parameter saat menambahkan terlalu banyak suku Einstein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membatasi jumlah suku Einstein menggunakan kriteria statistik (AIC/BIC) dan data independen.</p>
  <h4>Poin bahasan</h4><p>Degenerasi solusi saat menggabungkan 3+ suku Einstein; panduan memakai data hamburan neutron/IR untuk mengunci $\Theta_{E,j}$; uji matriks kovariansi parameter (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathrm{BIC} = \chi^2 + k\ln n_{\text{data}}$, $k$ jumlah parameter bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan suku Einstein baru hanya bila menurunkan $\chi^2$ secara signifikan dan parameter memiliki makna fisis terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua suku Einstein berdekatan ($200\,\mathrm{K}$ dan $220\,\mathrm{K}$) hampir selalu berkorelasi sangat kuat dan tidak dapat dipisahkan hanya dari $C_p(T)$. Perhitungan cepat: saat menambah suku Einstein kedua pada $N = 50$ titik data ($k = 2 \to 4$), jika $\chi^2$ hanya turun dari $48{,}0$ ke $46{,}5$, nilai $\mathrm{BIC} = \chi^2 + k\ln N$ justru naik dari $55{,}8$ ke $62{,}1$, menandakan *overfitting*. Latihan: Jelaskan mengapa data $C_p(T)$ saja tidak unik untuk merekonstruksi seluruh $g(\omega)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan algoritma dekonvolusi maksimum entropi.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri pemodelan analitik multi-cabang sebelum membahas elektron (Bab 14) dan anharmonisitas (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengejar kecocokan sempurna $R^2 = 0{,}99999$ dengan menambah 6 suhu Einstein fiktif tanpa dasar spektral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kapasitas Panas Elektronik Gas Fermi Normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa elektron konduksi menyumbang sangat kecil di suhu ruang namun mendominasi suhu sangat rendah (tidak membahas superkonduktor).</p>
  <details>
  <summary><h3>A. Paradoks elektron bebas dan solusi Fermi–Dirac</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan kontradiksi klasik model Drude dengan statistik kuantum fermion terdegenerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara fisis mengapa hanya elektron dalam pita selebar $\sim k_B T$ di dekat $E_F$ yang menyerap kalor.</p>
  <h4>Poin bahasan</h4><p>Fungsi distribusi Fermi–Dirac $f(E)$; prinsip larangan Pauli; taksiran kasar $C_{\text{el}} \sim R (T/T_F)$ yang menjelaskan kecilnya kontribusi di suhu ruang (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_F$ energi Fermi (eV), $T_F = E_F/k_B$ suhu Fermi ($10^4\text{–}10^5\,\mathrm{K}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hanya fraksi $T/T_F$ dari seluruh elektron yang dapat tereksitasi secara termal, masing-masing menyerap energi $\sim k_B T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($T_F \approx 8{,}16\times 10^4\,\mathrm{K}$), pada $T = 300\,\mathrm{K}$ hanya $\sim 0{,}37\,\%$ elektron yang aktif secara termal sehingga $C_{\text{el}}$ jauh di bawah $3R$. Latihan: Bandingkan taksiran kasar $C_{\text{el}}/C_{\text{lat}}$ pada $300\,\mathrm{K}$ dan $1\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada logam normal (tidak mencakup celah energi BCS superkonduktor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi jawaban atas kegagalan model klasik pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut elektron bebas tidak memiliki kapasitas panas sama sekali (faktanya mendominasi di bawah $\sim 4\,\mathrm{K}$).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan eksak koefisien Sommerfeld $\gamma$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan ekspansi Sommerfeld untuk menurunkan $C_{\text{el}} = \frac{\pi^2}{3} k_B^2 D(E_F) T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $\gamma$ teoritis dari kerapatan keadaan di tingkat Fermi $D(E_F)$ atau $T_F$.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Sommerfeld pada integral energi elektron; hasil $\gamma = \frac{\pi^2}{3} k_B^2 D(E_F)$; khusus elektron bebas 3D $\gamma_{\text{FE}} = \frac{\pi^2 R}{2 T_F}$ per mol elektron (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$D(E_F)$ rapat keadaan elektronik per satuan energi di $E_F$ (termasuk faktor spin 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $D(E_F) = 3N/(2E_F)$ ke $\gamma = \frac{\pi^2}{3} k_B^2 D(E_F)$ memberi $\gamma_{\text{FE}} = \frac{\pi^2 k_B^2 N}{2 E_F} = \frac{\pi^2 R}{2 T_F}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga ($T_F = 8{,}16\times 10^4\,\mathrm{K}$), nilai elektron bebas adalah $\gamma_{\text{FE}} = 0{,}503\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$, dibanding eksperimen $\gamma_{\text{eksp}} = 0{,}695\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ (rasio massa efektif $m^*/m_e = 1{,}38$) (Ashcroft &amp; Mermin, 1976). Latihan: Hitung $\gamma_{\text{FE}}$ untuk natrium ($T_F = 3{,}77\times 10^4\,\mathrm{K}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $T \ll T_F$ dan pita energi kontinu di sekitar $E_F$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori mikroskopis dengan intersep regresi Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor spin 2 pada $D(E_F)$ atau mencampur jumlah elektron valensi $Z$ per atom dengan mol atom.</p>
  </details>
  <details>
  <summary><h3>C. Massa efektif termal dan penguatan elektron–fonon $(1 + \lambda_{\text{ep}})$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan selisih antara $\gamma_{\text{eksp}}$ dan prediksi struktur pita $\gamma_{\text{band}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor penguatan massa $\gamma_{\text{eksp}}/\gamma_{\text{band}} = 1 + \lambda_{\text{ep}}$.</p>
  <h4>Poin bahasan</h4><p>Renormalisasi massa efektif di dekat $E_F$ akibat interaksi elektron–fonon; nilai $\gamma_{\text{eksp}}$ sangat besar pada logam transisi pita-$d$ (Pt, Pd, Fe) (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$m_{\text{th}}^*$ massa efektif termal, $\lambda_{\text{ep}}$ konstanta kopling elektron–fonon tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan $\frac{\gamma_{\text{eksp}}}{\gamma_{\text{band}}} = \frac{m_{\text{th}}^*}{m_{\text{band}}^*} = 1 + \lambda_{\text{ep}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aluminium, $\gamma_{\text{band}} \approx 0{,}91$ dan $\gamma_{\text{eksp}} \approx 1{,}35\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$, mengindikasikan $\lambda_{\text{ep}} \approx 0{,}48$. Latihan: Taksir $\lambda_{\text{ep}}$ jika $\gamma_{\text{eksp}} = 2{,}5\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$ dan $\gamma_{\text{band}} = 1{,}8\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hubungan $\lambda_{\text{ep}}$ dengan suhu kritis superkonduktor $T_c$ diserahkan ke cabang Magnetisme dan Superkonduktivitas.</p>
  <h4>Keterkaitan</h4><p>Membantu menafsirkan parameter $\gamma$ hasil laboratorium Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan selisih $\gamma_{\text{eksp}} > \gamma_{\text{FE}}$ selalu berarti kesalahan eksperimen.</p>
  </details>
  <details>
  <summary><h3>D. Kapasitas panas semikonduktor intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketiadaan suku linier $\gamma T$ pada isolator dan semikonduktor murni akibat celah pita $E_g$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa pembawa muatan teraktivasi termal memberi kontribusi eksponensial yang dapat diabaikan di suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan $D(E_F)$ pada celah pita; konsentrasi pembawa $n_i \propto e^{-E_g/2k_B T}$; perbandingan Si/Ge murni versus terdoping degenerat (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_g$ celah pita energi (eV), $n_i$ konsentrasi pembawa intrinsik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di suhu rendah ($k_B T \ll E_g$), $C_{\text{el}} \propto E_g^2 e^{-E_g/2k_B T} \approx 0$ sehingga kapasitas panas murni bersifat kisi ($\beta T^3$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada silikon ($E_g = 1{,}12\,\mathrm{eV}$), $E_g/(2k_B T) \approx 21{,}7$ pada $300\,\mathrm{K}$, sehingga elektron bebas tak berperan pada $C_p$. Latihan: Jelaskan kemunculan kembali suku $\gamma T$ pada silikon terdoping berat di atas transisi logam–insulator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas eksiton atau keadaan permukaan topologis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kontras logam vs isolator pada Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencari intersep $\gamma > 0$ pada isolator murni tanpa menduga kontaminasi pengotor logam atau TLS.</p>
  </details>
  <details>
  <summary><h3>E. Suhu tinggi: peralihan $C_{\text{el}}$ di luar batas $\gamma T$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas keabsahan ekspansi Sommerfeld pada suhu tinggi ($T > 1000\,\mathrm{K}$) bagi logam transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan turunan $D'(E_F)$ dan $D''(E_F)$ memengaruhi $C_{\text{el}}(T)$.</p>
  <h4>Poin bahasan</h4><p>Pengaruh bentuk tajam puncak pita-$d$ di dekat $E_F$; penyebab $C_p$ logam transisi tertentu jauh melampaui $3R$ di dekat titik leleh (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku koreksi orde lanjut pada ekspansi Sommerfeld: $\propto T^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu tinggi, $C_{\text{el}}$ tidak lagi eksak linier dan wajib dievaluasi secara numerik dari $\int E D(E)(\partial f/\partial T)\,dE$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada platina di $T = 1500\,\mathrm{K}$, kontribusi elektronik menyumbang beberapa $\mathrm{J\,mol^{-1}\,K^{-1}}$, menambah nilai di atas batas Dulong–Petit. Latihan: Jelaskan secara kualitatif mengapa pergeseran potensial kimia $\mu(T)$ harus dijaga tetap menjaga jumlah elektron konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup plasma terionisasi pada suhu sangat tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi kontribusi anharmonik suhu tinggi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi $\gamma T$ secara membabi buta ke $2000\,\mathrm{K}$ pada logam transisi pita-$d$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Efek Anharmonik, Ekspansi Termal, dan Kapasitas Panas Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa kapasitas panas terukur $C_p(T)$ terus naik melampaui batas harmonik $3R$ pada suhu tinggi.</p>
  <details>
  <summary><h3>A. Ketidaksimetrisan potensial antar-atom dan batas harmonik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan suku kubik ($g x^3$) dan kuartik ($h x^4$) dalam ekspansi potensial pasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif mengapa potensial harmonik murni meramalkan ekspansi termal nol.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $V(r) = V_0 + \frac{1}{2}k(r-r_0)^2 - g(r-r_0)^3 - h(r-r_0)^4$; pergeseran posisi rata-rata $\langle x \rangle \propto T$; koreksi anharmonik pada energi dalam (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$g$ koefisien asimetri kubik, $h$ koefisien kuartik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari mekanika statistik klasik, $\langle x \rangle \approx \frac{3g k_B T}{k^2}$, menghasilkan ekspansi termal konstan di batas klasik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika jarak antar-atom membesar karena pemanasan, kekakuan ikatan efektif melunak (frekuensi fonon turun). Perhitungan cepat: pada Tungsten (W, $\Theta_D = 400\,\mathrm{K}$, $T = 1000\,\mathrm{K}$), koreksi ekspansi $C_p - C_V = TV\alpha_V^2 B \approx 0{,}41\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (sekitar $1{,}6\,\%$ dari $3R$). Latihan: Buktikan bahwa jika $g = 0$ (potensial simetris), $\langle x \rangle = 0$ pada semua suhu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan diagram Feynman fonon–fonon.</p>
  <h4>Keterkaitan</h4><p>Melengkapi landasan $C_p - C_V$ di Bab 1.C secara mikroskopis.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap kenaikan $C_p > 3R$ otomatis berasal dari cacat vakansi atau elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi quasi-harmonik (QHA) dan parameter Grüneisen</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ketergantungan frekuensi fonon terhadap volume kristal melalui $\gamma_G = -\frac{d\ln\omega}{d\ln V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan hukum Grüneisen $\alpha_V = \gamma_G \kappa_T C_V / V_m$.</p>
  <h4>Poin bahasan</h4><p>Energi bebas $F(T,V)$ dalam QHA; turunan silang tekanan termal; parameter Grüneisen modus $\gamma_\lambda$ dan rata-rata termodinamika $\gamma_G \approx 1\text{–}3$ untuk sebagian besar padatan (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma_G$ parameter Grüneisen tak berdimensi, $B_T = 1/\kappa_T$ modulus ruah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi hukum Grüneisen ke identitas Bab 1.C menghasilkan $C_p - C_V = \gamma_G \alpha_V T C_V = (\frac{\gamma_G^2 C_V^2 T}{B_T V_m})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga ($\gamma_G \approx 1{,}96$, $\alpha_V = 4{,}95\times 10^{-5}\,\mathrm{K^{-1}}$, $T = 300\,\mathrm{K}$), taksiran $C_p - C_V \approx 0{,}029\,C_V \approx 0{,}71\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (sesuai Bab 1.C). Latihan: Jelaskan arti fisis parameter Grüneisen negatif pada silikon pada suhu rendah.</p>
  <h4>Batas Cakupan</h4><p>QHA mulai gagal sangat dekat titik leleh ketika interaksi fonon–fonon eksplisit dominan.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama data DFT pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\gamma_G$ selalu bernilai positif untuk semua kristal dan semua modus.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi anharmonik intrinsik pada $C_V$ suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa bahkan pada volume konstan ($C_V$), suhu tinggi tetap menampilkan penyimpangan linier $A_{\text{anh}} T$ dari $3R$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan suku dilatasi ($C_p - C_V$) dari suku anharmonik intrinsik $C_V^{\text{anh}}$.</p>
  <h4>Poin bahasan</h4><p>Kontribusi kuartik dan kuadrat-kubik dalam teori perturbasi klasik; ekspresi $C_V = 3R(1 + c_1 T)$ (dapat positif maupun negatif); penggabungan dengan $C_p - C_V$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$c_1$ koefisien anharmonik linier ($\mathrm{K^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di batas klasik, tulis $C_p(T) = 3R + (C_p - C_V) + C_V^{\text{anh}} + C_{\text{el}} + C_{\text{vac}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tembaga di $1000\,\mathrm{K}$, $C_p \approx 29{,}3\,\mathrm{J\,mol^{-1}\,K^{-1}}$ ($4{,}4\,\mathrm{J\,mol^{-1}\,K^{-1}}$ di atas $3R$), sebagian besar berasal dari dilatasi $C_p - C_V$ dan sebagian kecil dari elektronik/anharmonik intrinsik. Latihan: Rancang metode memisahkan $C_p - C_V$ dari $C_V^{\text{anh}}$ memakai data $\alpha_V(T)$ dan $B_T(T)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi dinamika molekuler klasik penuh.</p>
  <h4>Keterkaitan</h4><p>Menguji batas atas validitas hukum Dulong–Petit (Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh selisih $C_p - 3R$ sama persis dengan $C_p - C_V$ tanpa memeriksa anharmonisitas intrinsik.</p>
  </details>
  <details>
  <summary><h3>D. Pembentukan vakansi termal dekat titik leleh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kenaikan eksponensial kapasitas panas tepat sebelum padatan meleleh akibat cacat titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan kontribusi vakansi $C_{\text{vac}}(T)$ dan menaksir energi pembentukan vakansi $E_v$.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi kesetimbangan $c_v = A_v e^{-E_v/k_B T}$; energi total vakansi $U_{\text{vac}} = N E_v c_v$; turunan memberikan $C_{\text{vac}} = R A_v (E_v/k_B T)^2 e^{-E_v/k_B T}$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_v$ energi pembentukan vakansi (eV), $A_v = e^{S_v/k_B}$ faktor entropi vibrasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\ln(T^2 \Delta C_{\text{vac}})$ terhadap $1/T$ berupa garis lurus bergradien $-E_v/k_B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aluminium ($E_v \approx 0{,}67\,\mathrm{eV}$, $T_m = 933\,\mathrm{K}$), konsentrasi vakansi mendekati $10^{-3}$ tepat di bawah titik leleh dan menimbulkan kenaikan tajam $C_p$. Latihan: Hitung nilai $E_v/(k_B T_m)$ untuk logam tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dislokasi atau batas butir non-kesetimbangan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali akhir pada kurva $C_p(T)$ suhu tinggi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan kenaikan eksponensial dekat $T_m$ menggunakan polinomial Debye suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Hukum Kopp dan pemodelan termokimia empiris (Shomate)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fisika suhu tinggi dengan persamaan empiris praktis yang dipakai teknik material dan basis data termokimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan mengevaluasi persamaan Shomate untuk $C_p(T)$ di atas $300\,\mathrm{K}$.</p>
  <h4>Poin bahasan</h4><p>Format polinomial $C_p(t) = A + Bt + Ct^2 + Dt^3 + E/t^2$ dengan $t = T/1000$; peran suku $E/t^2$ dalam meniru penurunan kuantum suhu menengah (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$t = T(\mathrm{K})/1000$, koefisien $A,B,C,D,E$ spesifik rentang suhu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengekstrapolasi polinomial Shomate di luar rentang validitasnya, khususnya ke arah $T \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk tembaga padat ($298\text{–}1358\,\mathrm{K}$), polinomial suhu tinggi memberikan pendekatan halus bagi transisi dari mendekati $3R$ ke kenaikan anharmonik linier. Perhitungan cepat: pada $T = 600\,\mathrm{K}$ untuk Al, suku anharmonik $\Delta C_{\text{anh}} = 3R \cdot c T$ dengan $c = 1{,}5\times 10^{-4}\,\mathrm{K^{-1}}$ memberi tambahan $+2{,}24\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Jelaskan mengapa suku $E/t^2$ harus bernilai negatif pada kristal harmonik.</p>
  <h4>Batas Cakupan</h4><p>Persamaan empiris tidak menggantikan fisika model Debye–Einstein untuk suhu kriogenik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dunia fisika zat padat dengan aplikasi rekayasa termodinamika.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi persamaan Shomate hingga $T = 10\,\mathrm{K}$ sehingga menghasilkan nilai kapasitas panas negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Dinamika Kisi Ab Initio dan Perbandingan dengan Eksperimen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode modern berbasis Density Functional Perturbation Theory (DFPT) untuk menghitung $g(\omega)$ dan $C_V(T)$ langsung dari prinsip pertama.</p>
  <details>
  <summary><h3>A. Pengantar DFPT dan matriks dinamik prinsip pertama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana konstanta gaya antar-atom dihitung secara kuantum tanpa parameter empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan alur kerja perhitungan $C_V(T)$ dari struktur kristal hingga integral fonon.</p>
  <h4>Poin bahasan</h4><p>Respons linier kerapatan elektron terhadap pergeseran atom; matriks konstanta gaya (IFC); diagonalisasi $\mathbf{D}(\mathbf{q})$ pada kisi $\mathbf{q}$ padat (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{q}$ vektor gelombang fonon, $C_{\alpha\beta}(l\kappa; l'\kappa')$ konstanta gaya harmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\mathbf{D}(\mathbf{q})$ pada grid kasar, transformasi Fourier balik ke ruang nyata (IFC), lalu interpolasi ke grid $\mathbf{q}$ rapat untuk konvergensi $g(\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada silikon, grid $\mathbf{q}$ $4\times 4\times 4$ untuk DFPT cukup untuk menginterpolasi rapat keadaan akurat pada grid $24\times 24\times 24$ (Baroni et al., 2001). Perhitungan cepat: jika $\alpha_V = 4{,}95\times 10^{-5}\,\mathrm{K^{-1}}$, $B = 140\,\mathrm{GPa}$, $V_m = 7{,}11\times 10^{-6}\,\mathrm{m^3\,mol^{-1}}$, dan $C_V = 23{,}7\,\mathrm{J\,mol^{-1}\,K^{-1}}$, maka $\gamma_G = \alpha_V B V_m / C_V = 2{,}08$. Latihan: Sebutkan syarat simetri translasi (acoustic sum rule) yang harus dipenuhi IFC agar $\omega_{\text{akustik}}(\mathbf{q}=0) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas instalasi atau sintaks kode perangkat lunak tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjawab keterbatasan model isotropik Debye pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $g(\omega)$ langsung pada grid $\mathbf{q}$ yang terlalu jarang sehingga menghasilkan histogram kasar penuh galat.</p>
  </details>
  <details>
  <summary><h3>B. Konvergensi $g(\omega)$ dan stabilitas dinamik (frekuensi imajiner)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa kristal stabil secara mekanis sebelum menghitung besaran termodinamika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketidakstabilan fonon dari frekuensi negatif/imajiner dalam dispersi (Tari, 2003; Ashcroft &amp; Mermin, 1976).</p>
  <h4>Poin bahasan</h4><p>Pengaruh fungsional XC (LDA vs PBE); pelebaran Gaussian/tetrahedron; aturan bahwa munculnya $\omega^2 < 0$ membatalkan validitas $C_V$ harmonik (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode tetrahedron linier untuk integrasi zona Brillouin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa $\omega_s(\mathbf{q}) \ge 0$ di seluruh zona Brillouin sebelum mengevaluasi integral Bose–Einstein.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada perovskit kubik suhu tinggi, modus lunak dengan $\omega^2 < 0$ pada perhitungan $0\,\mathrm{K}$ menandakan struktur tersebut baru stabil secara dinamis akibat efek anharmonik suhu tinggi. Perhitungan cepat: untuk kristal kubik dengan dua modus transversal ($\gamma_T = -0{,}5$, bobot $0{,}6$) dan satu longitudinal ($\gamma_L = +1{,}8$, bobot $0{,}4$), $\gamma_G = 0{,}6(-0{,}5) + 0{,}4(1{,}8) = +0{,}42$. Latihan: Jelaskan perbedaan dampak galat $2\,\%$ pada frekuensi fonon terhadap $C_V$ di $T = 20\,\mathrm{K}$ vs $T = 500\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Metode fonon dependen-suhu anharmonik dibatasi pada pengantar konseptual.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan stabilitas kristal dengan deteksi transisi fasa pada Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan mode imajiner kecil di sekitar titik $\Gamma$ saat menghitung $C_V(T)$ suhu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Validasi terhadap hamburan neutron inelastik (INS)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kurva dispersi $\omega_s(\mathbf{q})$ dan $g(\omega)$ hasil perhitungan dengan data hamburan neutron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan neutron termal dibanding foton untuk memetakan seluruh zona Brillouin.</p>
  <h4>Poin bahasan</h4><p>Kekekalan energi dan momentum hamburan neutron; penampang lintang koheren (dispersi) dan inkoheren ($g(\omega)$ tertimbang); kecocokan eksperimen dengan teori pada Al, Cu, dan Si (Ashcroft &amp; Mermin, 1976; Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta E = E_i - E_f = \pm \hbar\omega$, $\mathbf{Q} = \mathbf{k}_i - \mathbf{k}_f = \mathbf{G} + \mathbf{q}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hamburan neutron tunggal menghasilkan puncak intensitas tepat pada relasi dispersi $\omega_s(\mathbf{q})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panjang gelombang de Broglie neutron termal ($25\,\mathrm{meV}$) sekitar $1{,}8\,\text{\AA}$, sangat cocok dengan jarak kisi atom sekaligus memiliki energi sebanding dengan energi fonon. Latihan: Jelaskan mengapa spektroskopi Raman/IR umumnya hanya mengamati fonon dekat $\mathbf{q} \approx 0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instrumen reaktor neutron atau koreksi multi-fonon secara teknis.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran verifikasi antara teori mikroskopis (Bab 16) dan kalorimetri makroskopis (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $g(\omega)$ tertimbang neutron secara langsung dengan $g(\omega)$ sejati tanpa koreksi faktor $\sigma_i/M_i$.</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi $C_V(T)$ dan $C_p(T)$ menggunakan QHA</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beberapa volume sel kristal untuk memperoleh $\alpha_V(T)$, $B_T(T)$, dan $C_p(T)$ penuh dari DFT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun alur QHA: $F(T,V) = E_{\text{el}}(V) + F_{\text{vib}}(T,V)$ dan meminimalkan terhadap $V$ pada setiap $T$.</p>
  <h4>Poin bahasan</h4><p>Persamaan keadaan Birch–Murnaghan; kurva kesetimbangan $V(T)$; ekstraksi $\alpha_V(T)$ dan $C_p(T) = C_V(T) + \alpha_V^2 B_T V T$ (Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>$V_0(T)$ volume kesetimbangan, $F(T,V)$ energi bebas Helmholtz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan perhitungan DFPT pada $5\text{–}7$ variasi volume di sekitar $V_0$ ($\pm 3\,\%$), lalu cocokkan $F(T,V)$ pada tiap suhu $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada aluminium dan tembaga, QHA mereproduksi data eksperimen $C_p(T)$ hingga sekitar $70\,\%$ dari titik leleh dengan galat di bawah $2\text{–}3\,\%$. Perhitungan cepat: saat $\gamma_G$ berubah dari $+1{,}8$ ke $-0{,}4$ di bawah $50\,\mathrm{K}$ pada Si, $\alpha_V = \gamma_G C_V / (BV_m)$ langsung berbalik tanda menjadi negatif. Latihan: Jelaskan mengapa fungsional LDA cenderung meramalkan $\Theta_D$ sedikit lebih tinggi daripada PBE.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengikutsertakan kontribusi elektron tereksitasi secara simultan pada logam panas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan QHA (Bab 15.B) dengan DFPT (Bab 16.A).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $C_V$ hasil perhitungan harmonik $0\,\mathrm{K}$ langsung dengan $C_p$ eksperimen pada $1000\,\mathrm{K}$.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan akurasi: Einstein vs Debye vs DFPT</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hierarki model dari satu-parameter sederhana hingga simulasi prinsip pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kompromi biaya komputasi dan akurasi di seluruh rezim suhu.</p>
  <h4>Poin bahasan</h4><p>Tabel komparatif: kebutuhan input, ketepatan $T \to 0$, ketepatan $T \sim \Theta_D/10$, ketepatan $T > \Theta_D$, dan kemampuan prediksi tanpa sampel (Baroni et al., 2001; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat akar rata-rata kuadrat (RMSE) terhadap data kalorimetri standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih model paling sederhana yang galatnya sudah berada di bawah ambang ketidakpastian eksperimen untuk tujuan analisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk penapisan awal (screening) bahan termoelektrik baru, Debye dari konstanta elastik memadai; untuk studi transisi fasa presisi, DFPT+QHA wajib digunakan. Perhitungan cepat: untuk logam dengan $B = 100\,\mathrm{GPa}$, $V_m = 10^{-5}\,\mathrm{m^3\,mol^{-1}}$, dan $C_V = 24{,}9\,\mathrm{J\,mol^{-1}\,K^{-1}}$, ketidakpastian $\pm 5\,\%$ pada $\alpha_V$ merambat menjadi $\pm 5\,\%$ pada $\gamma_G$. Latihan: Tentukan model paling efisien untuk memetakan kapasitas panas $500$ senyawa kandidat.</p>
  <h4>Batas Cakupan</h4><p>Model pembelajaran mesin potensial antar-atom tidak diulas rinci.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman metodologis sebelum masuk ke teknik eksperimen Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi DFPT super-berat hanya untuk menghitung $3R$ pada padatan sederhana di suhu ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Teknik Eksperimen Kalorimetri dan Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode utama pengukuran kapasitas panas dari mili-Kelvin hingga suhu tinggi beserta sumber galat sistematiknya.</p>
  <details>
  <summary><h3>A. Kalorimetri adiabatik presisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip pengukuran suhu langsung dengan isolasi termal aktif (adiabatic shield).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $C_p$ dari pulsa daya $P\,\Delta t$ dan kenaikan suhu $\Delta T$ dengan koreksi kapasitas panas adenda.</p>
  <h4>Poin bahasan</h4><p>Perisai radiasi terkendali; perhitungan $C_{\text{sampel}} = \frac{P\Delta t}{\Delta T} - C_{\text{adenda}}$; keunggulan akurasi $\pm 0{,}1\text{–}0{,}5\,\%$ pada rentang $10\text{–}400\,\mathrm{K}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{adenda}}$ kapasitas panas dudukan sampel + pemanas + termometer.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan drift suhu sebelum dan sesudah pulsa linier dan diekstrapolasi ke titik tengah pulsa pemanasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika pulsa $10\,\mathrm{mW}$ selama $5{,}0\,\mathrm{s}$ menaikkan suhu sampel+adenda sebesar $0{,}20\,\mathrm{K}$, kapasitas totalnya $0{,}250\,\mathrm{J\,K^{-1}}$; setelah dikurangi adenda $0{,}030\,\mathrm{J\,K^{-1}}$ diperoleh $C_{\text{sampel}} = 0{,}220\,\mathrm{J\,K^{-1}}$. Latihan: Hitung ketidakpastian relatif bila $\Delta T$ hanya $0{,}02\,\mathrm{K}$ dengan resolusi termometer $0{,}001\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Kurang ideal untuk sampel sangat kecil ($<1\,\mathrm{mg}$).</p>
  <h4>Keterkaitan</h4><p>Menjadi standar primer yang mendasari data referensi $\Theta_D$ di Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi gemuk termal (grease) sebagai bagian dari adenda.</p>
  </details>
  <details>
  <summary><h3>B. Metode relaksasi termal (PPMS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik standar laboratorium modern untuk sampel berukuran miligram pada suhu kriogenik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan $C_p = K \tau$ dari konstanta waktu relaksasi termal $\tau$ dan konduktansi kawat $K$.</p>
  <h4>Poin bahasan</h4><p>Model satu-tau dan dua-tau (memperhitungkan konduktansi sampel–platform $K_g$); respons eksponensial terhadap pulsa panas kecil ($\Delta T/T \approx 1\text{–}2\,\%$); rentang kerja $0{,}05\text{–}400\,\mathrm{K}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau$ konstanta waktu (s), $K$ konduktansi termal ke bak ($\mathrm{W\,K^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika kopling sampel–platform sempurna ($K_g \gg K$), berlaku $T(t) = T_0 + \Delta T e^{-t/\tau}$ dengan $\tau = (C_{\text{sampel}} + C_{\text{plat}})/K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $K = 2\times 10^{-5}\,\mathrm{W\,K^{-1}}$ dan $\tau = 12{,}5\,\mathrm{s}$, kapasitas panas total adalah $2{,}5\times 10^{-4}\,\mathrm{J\,K^{-1}}$. Latihan: Jelaskan gejala ketidakcocokan kurva eksponensial tunggal bila kontak termal antara sampel dan platform buruk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi termometer cernox/RuO2 secara pabrikan.</p>
  <h4>Keterkaitan</h4><p>Merupakan metode utama untuk menghasilkan grafik $C/T$ vs $T^2$ pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kapasitas panas dari model satu-tau ketika kurva pemanasan menunjukkan keterlambatan akibat kontak lemah.</p>
  </details>
  <details>
  <summary><h3>C. Kalorimetri pemindaian diferensial (DSC) di suhu ruang dan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip perbandingan aliran kalor sampel terhadap referensi pada laju pemanasan konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $c_p(T)$ dengan metode tiga kurva (blanko, safir standar, sampel).</p>
  <h4>Poin bahasan</h4><p>Rumus rasio aliran kalor terhadap standar safir ($\mathrm{Al_2O_3}$); laju sapuan $5\text{–}20\,\mathrm{K\,min^{-1}}$; akurasi khas $\pm 1\text{–}3\,\%$ untuk rentang $150\text{–}1000\,\mathrm{K}$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{Q}$ aliran kalor (mW), $m_s$ massa sampel, $m_r$ massa standar safir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $c_p^s(T) = c_p^r(T) \cdot \frac{m_r}{m_s} \cdot \frac{\dot{Q}_s - \dot{Q}_0}{\dot{Q}_r - \dot{Q}_0}$ dengan $\dot{Q}_0$ garis dasar kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penggunaan safir sintetis sebagai acuan memanfaatkan kurva $C_p(T)$ standar yang sudah terkarakterisasi sangat presisi. Perhitungan cepat: dengan $\dot{Q}_s - \dot{Q}_0 = 12{,}0\,\mathrm{mW}$, $\dot{Q}_r - \dot{Q}_0 = 10{,}5\,\mathrm{mW}$, $m_s = 10{,}0\,\mathrm{mg}$, $m_r = 12{,}0\,\mathrm{mg}$, dan $c_p^r = 0{,}880\,\mathrm{J\,g^{-1}\,K^{-1}}$ (safir pada $500\,\mathrm{K}$), diperoleh $c_p^s = 1{,}21\,\mathrm{J\,g^{-1}\,K^{-1}}$. Latihan: Jelaskan mengapa laju pemanasan terlalu cepat dapat menggeser puncak transisi fasa ke suhu lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk pengukuran presisi hukum $T^3$ di bawah $50\,\mathrm{K}$.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data suhu tinggi untuk menguji efek anharmonik Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai cawan sampel dengan massa tutup berbeda antara pengukuran blanko, safir, dan sampel.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran ultrasonik dan ekstraksi $\Theta_D^{\text{el}}$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengukuran waktu tempuh pulsa ultrasonik untuk menentukan konstanta elastik $C_{ij}$ dan kecepatan bunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $v_L$, $v_T$, dan $\Theta_D^{\text{el}}$ dari ketebalan sampel dan waktu gema.</p>
  <h4>Poin bahasan</h4><p>Metode gema pulsa (pulse-echo); penentuan kecepatan sepanjang sumbu kristal $[100]$, $[110]$, dan $[111]$; penggunaan pada uji silang $\Theta_D^{\text{el}} = \Theta_D(0)^{\text{cal}}$ (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{echo}}$ waktu tempuh bolak-balik ($2d/v$), $d$ ketebalan sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $v = 2d / t_{\text{echo}}$ dan konstanta elastik efektif $C_{\text{eff}} = \rho v^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pulsa longitudinal menempuh sampel Cu setebal $10{,}0\,\mathrm{mm}$ bolak-balik dalam $4{,}19\,\mu\mathrm{s}$, memberi $v_L = 4773\,\mathrm{m\,s^{-1}}$. Latihan: Sebutkan dua sumber galat utama pengukuran ultrasonik suhu rendah (mis. ketebalan ikatan transduser).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas resonansi ultrasonik spektroskopi (RUS) secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menutup verifikasi silang yang dirujuk di Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan koreksi penyusutan termal ketebalan sampel $d(T)$ dan massa jenis $\rho(T)$ pada suhu kriogenik.</p>
  </details>
  <details>
  <summary><h3>E. Propagasi ketidakpastian dari data mentah hingga $\Theta_D$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perambatan galat standar untuk $\beta$, $\gamma$, dan $\Theta_D$ sesuai kaidah analisis ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaporkan nilai $\Theta_D \pm u(\Theta_D)$ secara kuantitatif.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian massa, kemurnian kimia, adenda, dan regresi; hubungan $u(\Theta_D)/\Theta_D = \frac{1}{3} u(\beta)/\beta$ pada batas $T^3$ (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$u(\cdot)$ ketidakpastian baku, $k = 2$ faktor cakupan untuk interval kepercayaan $\approx 95\,\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena $\Theta_D \propto \beta^{-1/3}$, diferensiasi logaritmik menghasilkan $\frac{\Delta \Theta_D}{\Theta_D} = \frac{1}{3}\frac{\Delta \beta}{\beta}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila ketidakpastian relatif kemiringan $\beta$ sebesar $3\,\%$, maka ketidakpastian relatif $\Theta_D$ hanyalah $1\,\%$ (mis. $343 \pm 3{,}4\,\mathrm{K}$). Latihan: Hitung pengaruh kesalahan $2\,\%$ pada massa molar sampel terhadap $\Theta_D$.</p>
  <h4>Batas Cakupan</h4><p>Format sertifikasi ISO GUM penuh tidak disajikan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis regresi dari Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Menulis terlalu banyak angka penting (mis. $\Theta_D = 343{,}1847\,\mathrm{K}$) padahal ketidakpastiannya $\pm 3\,\mathrm{K}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Perbandingan Material Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh konsep dari Bab 1–17 pada lima kelas padatan nyata yang mewakili perbedaan massa atom, ikatan, dan struktur elektronik.</p>
  <details>
  <summary><h3>A. Logam mulia sederhana: Tembaga (Cu, FCC)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri profil lengkap $C_p(T)$, $\gamma$, $\beta$, dan $\Theta_D(T)$ tembaga sebagai tolok ukur standar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mereproduksi dan menafsirkan fitur kunci kapasitas panas Cu dari $1\,\mathrm{K}$ hingga $1000\,\mathrm{K}$.</p>
  <h4>Poin bahasan</h4><p>Parameter referensi $\Theta_D = 343\,\mathrm{K}$, $\gamma = 0{,}695\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$, $T^* \approx 3{,}8\,\mathrm{K}$, $C_p(300\,\mathrm{K}) = 24{,}44\,\mathrm{J\,mol^{-1}\,K^{-1}}$; cekungan $\Theta_D(T)$ di $\sim 35\,\mathrm{K}$ (Ashcroft &amp; Mermin, 1976; Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Cu (FCC, $M = 63{,}546\,\mathrm{g\,mol^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva eksperimen terhadap jumlah $C_{\text{lat}}^D + \gamma T + (C_p - C_V)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $300\,\mathrm{K}$, model Debye harmonik memberi $23,39$ ditambah $C_p - C_V \approx 0,73$ dan $C_{\text{el}} \approx 0{,}21$, menghasilkan total $\approx 24,33\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (sangat dekat eksperimen $24{,}44$). Latihan: Hitung perkiraan nilai $C_p$ tembaga pada $100\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas paduan Cu–Zn atau pengotor magnetik seperti efek Kondo Cu(Fe).</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus acuan logam normal yang dirujuk sejak Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku elektronik $0{,}21\,\mathrm{J\,mol^{-1}\,K^{-1}}$ saat menguji akurasi $0{,}5\,\%$ pada $300\,\mathrm{K}$.</p>
  </details>
  <details>
  <summary><h3>B. Kristal kovalen kaku: Intan (C) versus Silikon (Si)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua kristal berstruktur sama (intan, $p=2$) namun dengan massa dan kekakuan ikatan sangat berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pergeseran skala suhu $3{,}46\times$ antara $\Theta_D$ intan dan silikon.</p>
  <h4>Poin bahasan</h4><p>Intan ($\Theta_D \approx 2230\,\mathrm{K}$, $C_p(300) \approx 6{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}$) vs Silikon ($\Theta_D \approx 645\,\mathrm{K}$, $C_p(300) \approx 20{,}0\,\mathrm{J\,mol^{-1}\,K^{-1}}$); cekungan $\Theta_D(T)$ khas struktur intan (Kittel, 2005; Einstein, 1907).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $\Theta_D(\text{C})/\Theta_D(\text{Si}) = 2230/645 = 3{,}46$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum keadaan bersesuaian (Bab 8.E) untuk memetakan sifat silikon pada $300\,\mathrm{K}$ ke intan pada $1038\,\mathrm{K}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model Debye tunggal memberi $C_V^D(300\,\mathrm{K}) = 4,13$ (intan) dan $20,01\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (Si). Latihan: Jelaskan mengapa celah kecil $C_p^{\text{eksp}} - C_V^D$ pada intan $300\,\mathrm{K}$ berkaitan dengan bentuk datar cabang TA.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas doping elektronik pada silikon.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan anomali Bab 2.D dengan analisis Debye–Einstein penuh.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan intan melanggar mekanika statistik kuantum karena $C_p(300)$ hanya seperempat $3R$.</p>
  </details>
  <details>
  <summary><h3>C. Logam lunak dan berat: Timbal (Pb, FCC) vs Aluminium (Al, FCC)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontras efek massa atom besar dan ikatan lemah terhadap nilai $\Theta_D$ dan batas suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan pencapaian batas Dulong–Petit kedua logam FCC pada $300\,\mathrm{K}$.</p>
  <h4>Poin bahasan</h4><p>Aluminium ($\Theta_D = 428\,\mathrm{K}$, $M = 26{,}98$) masih di bawah $3R$ pada $300\,\mathrm{K}$ vs Timbal ($\Theta_D = 105\,\mathrm{K}$, $M = 207{,}2$) yang sudah melewati $3R$ karena $C_p - C_V$ dan anharmonisitas (Ashcroft &amp; Mermin, 1976).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio $\Theta_D(\text{Al})/\Theta_D(\text{Pb}) \approx 4{,}08$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $T/\Theta_D > 2$: untuk Pb di $300\,\mathrm{K}$ ($T/\Theta_D = 2{,}86$) sudah klasik; untuk Al ($0{,}70$) belum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nilai Debye harmonik aluminium di $300\,\mathrm{K}$ adalah $22,58\,\mathrm{J\,mol^{-1}\,K^{-1}}$, sedangkan timbal sudah di atas $24{,}5$ dan $C_p$ terukurnya $\approx 26{,}4\,\mathrm{J\,mol^{-1}\,K^{-1}}$. Latihan: Hitung koefisien $\beta$ timbal pada fase normal (tekanan/medan menekan superkonduktivitas).</p>
  <h4>Batas Cakupan</h4><p>Fase superkonduktor Pb di bawah $7{,}2\,\mathrm{K}$ dan Al di bawah $1{,}18\,\mathrm{K}$ tidak dibahas (dicakup cabang Magnetisme dan Superkonduktivitas).</p>
  <h4>Keterkaitan</h4><p>Memperjelas pengaruh massa terhadap $\Theta_D$ yang dirujuk di Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Pb di suhu $2\,\mathrm{K}$ sebagai logam normal tanpa medan magnet kritis untuk menekan superkonduktivitas.</p>
  </details>
  <details>
  <summary><h3>D. Isolator ionik biner: NaCl dan KCl</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh kesetaraan massa kation–anion terhadap keberhasilan pendekatan Debye pada kristal ionik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $C_p$ per mol rumus ($6R$ klasik) dan menjelaskan mengapa KCl lebih dekat ke model Debye tunggal dibanding LiF.</p>
  <h4>Poin bahasan</h4><p>KCl ($M_K=39{,}1$, $M_{Cl}=35{,}5$; $\Theta_D \approx 235\,\mathrm{K}$) vs LiF ($M_{Li}=6{,}9$, $M_F=19{,}0$; $\Theta_D \approx 732\,\mathrm{K}$); tidak adanya suku elektronik $\gamma T$ (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas klasik $6R = 49{,}89\,\mathrm{J\,mol^{-1}\,K^{-1}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk KCl, perlakukan $1\,\mathrm{mol}$ KCl sebagai $2\,\mathrm{mol}$ atom rata-rata saat menerapkan model Debye tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $300\,\mathrm{K}$, KCl mencapai $C_p \approx 51{,}3\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (sedikit di atas $6R$ akibat $C_p - C_V$), sehingga sering dipakai sebagai standar kalibrasi kalorimetri. Latihan: Taksir $C_V$ KCl pada $100\,\mathrm{K}$ memakai $\Theta_D = 235\,\mathrm{K}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pusat warna (F-center) atau konduktivitas ionik suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan model gabungan (Bab 13) pada kristal ionik nyata.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan faktor $2$ saat membandingkan data per mol rumus KCl dengan tabel Debye per mol atom.</p>
  </details>
  <details>
  <summary><h3>E. Logam feromagnetik: Besi (Fe, BCC) dan anomali Curie</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan superposisi kontribusi kisi, elektron, dan magnon/spin pada logam transisi magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan komponen tambahan spin di sekitar titik Curie $T_C = 1043\,\mathrm{K}$ dan suku magnon $T^{3/2}$ di suhu rendah.</p>
  <h4>Poin bahasan</h4><p>Nilai $C_p(300\,\mathrm{K}) \approx 25{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}}$; $\Theta_D \approx 470\,\mathrm{K}$; $\gamma \approx 4{,}98\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$; puncak tajam lambda pada transisi feromagnetik–paramagnetik (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>$T_C = 1043\,\mathrm{K}$ suhu Curie Fe, suku gelombang spin $C_{\text{mag}} \propto T^{3/2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu rendah, tulis $C_V(T) = \gamma T + \alpha_m T^{3/2} + \beta T^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $300\,\mathrm{K}$, kontribusi kisi Debye Fe adalah $22{,}13\,\mathrm{J\,mol^{-1}\,K^{-1}}$ dan elektronik $\gamma T \approx 1{,}49\,\mathrm{J\,mol^{-1}\,K^{-1}}$ (jumlah keduanya $23{,}62\,\mathrm{J\,mol^{-1}\,K^{-1}}$, masih di bawah $3R = 24{,}94\,\mathrm{J\,mol^{-1}\,K^{-1}}$); selisih hingga mencapai nilai eksperimen $C_p(300\,\mathrm{K}) \approx 25{,}1\,\mathrm{J\,mol^{-1}\,K^{-1}} > 3R$ berasal dari kontribusi eksitasi magnon/spin serta selisih $C_p - C_V$. Latihan: Jelaskan bagaimana membedakan suku $T^{3/2}$ magnon dari $T^3$ fonon dengan memplot $(C - \gamma T)/T^{3/2}$ terhadap $T^{3/2}$.</p>
  <h4>Batas Cakupan</h4><p>Transisi struktural $\alpha$-Fe (BCC) ke $\gamma$-Fe (FCC) di $1185\,\mathrm{K}$ hanya dicatat sebagai konteks.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan batas nyata model kisi murni saat berhadapan dengan tatanan spin.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh puncak tajam $T_C$ ke dalam perhitungan $\Theta_D(T)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis, Peta Konsep, dan Pertanyaan Terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan evolusi konsep Dulong–Petit, Einstein, dan Debye dalam satu peta utuh, sekaligus mengarahkan pembaca ke topik lanjutan di luar cakupan buku.</p>
  <details>
  <summary><h3>A. Peta evolusi Dulong–Petit → Einstein → Debye → DFPT</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan benang merah historis dan konseptual dari 1819 hingga simulasi ab initio modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum apa yang ditambahkan dan apa yang tetap dipertahankan pada setiap loncatan teori.</p>
  <h4>Poin bahasan</h4><p>Dulong–Petit (batas klasik $3R$); Einstein (kuantisasi tunggal $\Theta_E$); Debye (spektrum kontinum $\omega^2$, hukum $T^3$); Born–von Kármán &amp; DFPT ($g(\omega)$ diskrit penuh) (Petit &amp; Dulong, 1819; Einstein, 1907; Debye, 1912; Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum hierarki model berdasarkan resolusi $g(\omega)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan reduksi: DFPT $\xrightarrow{\text{linier isotropik}}$ Debye $\xrightarrow{\text{satu }\omega_E}$ Einstein $\xrightarrow{k_B T \gg \hbar\omega}$ Dulong–Petit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Semua model kuantum di atas wajib memulihkan nilai $3R$ (per mol atom) pada batas harmonik suhu tinggi. Perhitungan cepat: pada padatan ionik dengan $\kappa = 10\,\mathrm{W\,m^{-1}\,K^{-1}}$, $\rho = 3000\,\mathrm{kg\,m^{-3}}$, dan $c_p = 800\,\mathrm{J\,kg^{-1}\,K^{-1}}$, kapasitas panas volumetriknya $C_v = \rho c_p = 2{,}40\,\mathrm{MJ\,m^{-3}\,K^{-1}}$. Latihan: Susun diagram alur pemilihan model untuk pembaca baru.</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum domain buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh narasi dari Bab 1 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memandang model Einstein dan Debye sekadar sejarah usang yang tidak lagi dipakai di riset modern.</p>
  </details>
  <details>
  <summary><h3>B. Panduan praktis membaca dan memvalidasi data $C_p(T)$ di literatur</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa audit mutu sebelum memakai angka $\Theta_D$, $\gamma$, atau $C_p$ dari artikel riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali potensi kesalahan satuan, normalisasi mol atom vs mol rumus, dan efek kontak buruk.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa 6 butir: satuan ($\mathrm{mol^{-1}}$ atom vs rumus), $C_p$ vs $C_V$, rentang suhu fitting $\beta$, kontribusi elektron/magnetik, pembanding $\Theta_D^{\text{el}}$, dan pelaporan ketidakpastian (Tari, 2003).</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi standar: $\mathrm{J\,mol\text{-}atom^{-1}\,K^{-1}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji batas atas: jika $C_p$ senyawa $p$-atom pada $300\,\mathrm{K}$ jauh melampaui $3pR$ tanpa transisi fasa, curigai kesalahan massa atau normalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah makalah melaporkan $\Theta_D = 150\,\mathrm{K}$ untuk oksida $ABO_3$ ($p=5$) dengan memakai $R$ per mol rumus; setelah dibagi $5$ pada $\beta$, nilai sejatinya adalah $150 \times 5^{1/3} = 256\,\mathrm{K}$. Latihan: Koreksi nilai $\Theta_D$ jika bobot sel salah faktor $2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan review sejawat eksperimental penuh.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna sebagai alat kerja sehari-hari mahasiswa dan peneliti.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai $\Theta_D$ lintas paper tanpa mengecek apakah penulis menormalisasi per mol atom atau per mol rumus.</p>
  </details>
  <details>
  <summary><h3>C. Keterkaitan kapasitas panas dengan konduktivitas termal dan sifat lain</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani besaran statis $C_V$ dengan transpor panas dinamis dan difusivitas termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan hubungan $\kappa_{\text{ph}} = \frac{1}{3} C_V v_m \ell$ dan $D_{\text{th}} = \kappa / (\rho c_p)$.</p>
  <h4>Poin bahasan</h4><p>Konduktivitas termal fonon; difusivitas termal hasil laser flash; peran $C_V$ pada pendinginan kriogenik dan desain peredam termal (Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>$\kappa_{\text{ph}}$ konduktivitas termal ($\mathrm{W\,m^{-1}\,K^{-1}}$), $\ell$ lintasan bebas rata-rata fonon (m), $D_{\text{th}}$ difusivitas ($\mathrm{m^2\,s^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada suhu rendah di mana $\ell$ dibatasi ukuran kristal ($\ell \approx d$), konduktivitas termal insulator mengikuti $C_V \propto T^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan tajam $\kappa_{\text{ph}} \propto T^3$ pada kristal safir murni di bawah $20\,\mathrm{K}$ adalah cerminan langsung hukum $T^3$ Debye. Perhitungan cepat: untuk tembaga ($\kappa = 401\,\mathrm{W\,m^{-1}\,K^{-1}}$, $\rho = 8960\,\mathrm{kg\,m^{-3}}$, $c_p = 385\,\mathrm{J\,kg^{-1}\,K^{-1}}$), diperoleh $D_{\text{th}} = \kappa/(\rho c_p) = 1{,}16\times 10^{-4}\,\mathrm{m^2\,s^{-1}}$. Latihan: Hitung difusivitas termal aluminium ($\kappa = 237\,\mathrm{W\,m^{-1}\,K^{-1}}$, $\rho = 2700\,\mathrm{kg\,m^{-3}}$, $c_p = 897\,\mathrm{J\,kg^{-1}\,K^{-1}}$).</p>
  <h4>Batas Cakupan</h4><p>Mekanisme hamburan Umklapp dibahas di buku konduktivitas termal terpisah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 10 dengan buku tetangga dalam rumpun *Fonon dan Sifat Termal*.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan difusivitas termal $D_{\text{th}}$ langsung ke $C_V$ tanpa mengonversi ke kapasitas panas volumetrik $\rho c_p$.</p>
  </details>
  <details>
  <summary><h3>D. Pertanyaan terbuka: amorf, anharmonisitas kuat, dan material kuantum</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti batas pemahaman kontemporer di tepi depan fisika kapasitas panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga topik riset aktif terkait kapasitas panas zat padat modern.</p>
  <h4>Poin bahasan</h4><p>Teori universal boson peak pada gelas; kapasitas panas material ferroelektrik/hidrida sangat anharmonik; pemisahan kontribusi fonon–spin–kiralitas pada kandidat spin liquid (Tari, 2003; Baroni et al., 2001).</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu transisi gelas $T_g$, pergeseran entropi non-ergodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau literatur mutakhir dengan selalu memeriksa pemisahan latar belakang Debye/Einstein yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada beberapa kandidat cairan spin kuantum, keberadaan suku linier $\gamma T$ di insulator memicu perdebatan apakah berasal dari fermion netral (spinon) atau pengotor acak. Perhitungan cepat: untuk silikon ($\rho = 2{,}33\,\mathrm{g\,cm^{-3}}$, $c_p = 710\,\mathrm{J\,kg^{-1}\,K^{-1}}$), energi termal yang tersimpan per $\mathrm{cm^3}$ untuk $\Delta T = 10\,\mathrm{K}$ adalah $\Delta Q = 16{,}5\,\mathrm{J\,cm^{-3}}$. Latihan: Cari satu jurnal terbaru mengenai boson peak dan periksa bagaimana mereka mendefinisikan tingkat Debye acuan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas secara teknis metode DMFT atau QMC.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke topik riset lanjutan pascasarjana.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fisika kapasitas panas sudah tuntas sepenuhnya sejak 1912.</p>
  </details>
  <details>
  <summary><h3>E. Rujukan ke topik superkonduktor di luar cakupan buku</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan buku terhadap lompatan kapasitas panas pada transisi BCS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui ke cabang mana harus beralih untuk mempelajari $C_s(T)$ di bawah suhu kritis $T_c$ (Ashcroft &amp; Mermin, 1976; Tari, 2003).</p>
  <h4>Poin bahasan</h4><p>Ciri umum superkonduktor (lompatan $\Delta C/\gamma T_c = 1{,}43$ BCS dan peluruhan eksponensial di bawah $T_c$) hanya disebutkan sebagai penunjuk batas; seluruh teori dan eksperimen diserahkan ke cabang *Magnetisme dan Superkonduktivitas*.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_c$ suhu kritis superkonduktor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji dasar: di atas $T_c$ logam superkonduktor berperilaku sebagai logam normal sesuai Bab 10 dan Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat memetakan $\Theta_D$ timbal atau aluminium dari data $T < T_c$, terapkan medan magnet melebihi $H_c(0)$ atau gunakan data di atas $T_c$. Perhitungan cepat: pada aluminium ($T_c = 1{,}18\,\mathrm{K}$, $\gamma = 1{,}35\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$), lonjakan kapasitas panas BCS tepat di $T_c$ sebesar $\Delta C = 1{,}43\gamma T_c = 2{,}28\,\mathrm{mJ\,mol^{-1}\,K^{-1}}$. Latihan: Identifikasi mana bagian analisis yang termasuk cakupan Buku 10 dan mana yang masuk cabang Magnetisme dan Superkonduktivitas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan celah energi BCS maupun teori Ginzburg–Landau.</p>
  <h4>Keterkaitan</h4><p>Menjaga kepatuhan ketat terhadap *Batas Cakupan* pada kepala berkas Blueprint.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan diskusi panjang mekanisme pasangan Cooper di dalam buku fonon dasar.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan rumus kunci dan latihan sintesis akhir</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun formula pokok beserta soal integratif lintas-bab untuk menguji penguasaan utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh persamaan utama secara mandiri pada satu dataset sintetis padatan.</p>
  <h4>Poin bahasan</h4><p>Ringkasan satu halaman: $C_p - C_V$, $3R$, $E(x)$, $D_3(x)$, $\beta = 12\pi^4 R/(5\Theta_D^3)$, $\gamma + \beta T^2$, dan $u(\Theta_D)/\Theta_D$ (Petit &amp; Dulong, 1819; Einstein, 1907; Debye, 1912; Ashcroft &amp; Mermin, 1976; Kittel, 2005).</p>
  <h4>Definisi &amp; notasi</h4><p>Semua simbol konsisten dalam satuan SI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sintesis: cek normalisasi $\to$ kurangi $C_{\text{el}}$ $\to$ cocokkan $T^3$ dan uji $\Theta_D^{\text{el}}$ $\to$ plot $\Theta_D(T)$ $\to$ tambahkan koreksi Einstein/anharmonik bila perlu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Soal integratif logam monoatomik dengan $\gamma = 1{,}0\,\mathrm{mJ\,mol^{-1}\,K^{-2}}$, $\Theta_D = 300\,\mathrm{K}$, dan $C_p - C_V = 0{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}$ di $300\,\mathrm{K}$: hitung $T^* = 3,73\,\mathrm{K}$ serta bandingkan $C_V^D(300)$ terhadap $3R$. Latihan: Ulangi langkah tersebut untuk padatan biner $\mathrm{MgO}$ ($p=2$) dengan membedakan cabang akustik dan optik.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyediakan kunci jawaban naskah panjang karena buku berformat Blueprint.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 19 bab dan mengaitkan kembali ke Daftar Pustaka Utama.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan formula akhir tanpa memeriksa batas keabsahan ($T \ll \Theta_D$, $T \gg \Theta_D$, harmonik vs anharmonik).</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Petit, A.-T., &amp; Dulong, P.-L. (1819). Recherches sur quelques points importants de la théorie de la chaleur. <em>Annales de Chimie et de Physique</em>, 10, 395–413.</li>
<li>Einstein, A. (1907). Die Plancksche Theorie der Strahlung und die Theorie der spezifischen Wärme. <em>Annalen der Physik</em>, 327(1), 180–190. https://doi.org/10.1002/andp.19063270110</li>
<li>Debye, P. (1912). Zur Theorie der spezifischen Wärmen. <em>Annalen der Physik</em>, 344(14), 789–839. https://doi.org/10.1002/andp.19123441404</li>
<li>Born, M., &amp; von Kármán, T. (1912). Über Schwingungen in Raumgittern. <em>Physikalische Zeitschrift</em>, 13, 297–309.</li>
<li>Ashcroft, N. W., &amp; Mermin, N. D. (1976). <em>Solid State Physics</em>. New York: Holt, Rinehart and Winston.</li>
<li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). Hoboken: John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
<li>Tari, A. (2003). <em>The Specific Heat of Matter at Low Temperatures</em>. London: Imperial College Press. ISBN 978-1-86094-314-0. https://doi.org/10.1142/p254</li>
<li>Baroni, S., de Gironcoli, S., Dal Corso, A., &amp; Giannozzi, P. (2001). Phonons and related crystal properties from density-functional perturbation theory. <em>Reviews of Modern Physics</em>, 73(2), 515–562. https://doi.org/10.1103/RevModPhys.73.515</li>
</ol>
