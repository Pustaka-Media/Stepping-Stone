<h1>Bahan Dielektrik: Polaritas dan Respons</h1>

<p><strong>Identitas Buku:</strong> Bidang 03 (Fisika) &mdash; Cabang 02: Elektromagnetisme &mdash; Rumpun: Elektromagnetisme dalam Bahan Dielektrik dan Magnetik &mdash; Buku 10.</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa fisika dan teknik tingkat sarjana serta pembaca teknis yang membutuhkan pemahaman elektrostatik dan dinamik bahan dielektrik linear maupun semi-klasik dalam satuan SI (CODATA 2022).</p>
<p><strong>Prasyarat:</strong> Elektrostatika ruang hampa, kalkulus vektor dasar, dan bilangan kompleks untuk analisis respons frekuensi.</p>

<details>
<summary><h2>Daftar Bab Buku 10</h2></summary>
<ol>
<li>Bab 1: Peta Dielektrik: Isolator, Polaritas, dan Batas dengan Konduktor (5 subbab)</li>
<li>Bab 2: Dipol Listrik Mikroskopis dan Polaritas Molekul (5 subbab)</li>
<li>Bab 3: Polarisasi Elektronik dan Model Atom Klasik (5 subbab)</li>
<li>Bab 4: Polarisasi Ionik pada Kisi Kristal (5 subbab)</li>
<li>Bab 5: Polarisasi Orientasional dan Fungsi Langevin (5 subbab)</li>
<li>Bab 6: Polarisasi Antarmuka (Maxwell–Wagner) dan Hirarki Mekanisme (5 subbab)</li>
<li>Bab 7: Vektor Polarisasi P dan Muatan Terikat (ρ_b, σ_b) (5 subbab)</li>
<li>Bab 8: Medan Listrik Makroskopis dan Vektor Pergeseran D (5 subbab)</li>
<li>Bab 9: Dielektrik Linear, Isotropik, Homogen (LIH), Suseptibilitas, dan Konstanta Dielektrik (6 subbab)</li>
<li>Bab 10: Hukum Coulomb dan Masalah Nilai Batas di Antarmuka Dielektrik (5 subbab)</li>
<li>Bab 11: Medan Lokal Lorentz dan Rongga Bola (5 subbab)</li>
<li>Bab 12: Persamaan Clausius–Mossotti dan Lorentz–Lorenz (5 subbab)</li>
<li>Bab 13: Keterbatasan Clausius–Mossotti dan Medan Reaksi Onsager (5 subbab)</li>
<li>Bab 14: Respons Dinamis AC: Relaksasi Debye dan Plot Cole–Cole (6 subbab)</li>
<li>Bab 15: Dielektrik Rugi, Sudut Rugi (tan δ), dan Disipasi Panas (5 subbab)</li>
<li>Bab 16: Energi Elektrostatik Tersimpan dan Gaya pada Dielektrik (5 subbab)</li>
<li>Bab 17: Kekuatan Dielektrik, Tembus Listrik, dan Pengukuran ε_r (5 subbab)</li>
<li>Bab 18: Peran Dielektrik dalam Isolasi Peralatan Listrik dan Sintesis Sistem (5 subbab)</li>
</ol>
</details>

<details>
<summary><h2>Batas Cakupan</h2></summary>
<p>Buku 10 berfokus pada fisika bahan dielektrik linear dan semi-klasik: mekanisme polarisasi mikroskopik, muatan terikat, medan pergeseran listrik $\mathbf{D}$, syarat batas antarmuka, medan lokal (Clausius–Mossotti, Onsager, Kirkwood), masalah nilai batas elektrostatik, dispersi frekuensi kompleks (Debye, Cole–Cole, Lorentz), rugi dielektrik, kausalitas Kramers–Kronig, mekanisme tembus listrik (termasuk protokol pengujian IEC 60243-1), energi dan gaya elektrostatik, serta metode karakterisasi eksperimental.</p>
<p><strong>Di luar cakupan Buku 10 (diserahkan ke buku tetangga):</strong></p>
<ul>
<li><em>Blueprint Buku 11 (Kapasitor dan Kondensator dengan Dielektrik):</em> rangkaian kapasitor seri/paralel, transien RC, dan perancangan komponen komersial.</li>
<li><em>Blueprint Buku 12 (Ferroelektrik dan Piezoelektrik: Bahan dengan Memori):</em> histeresis ferroelektrik, polarisasi spontan, dan efek piezoelektrik.</li>
<li><em>Blueprint Buku 13–17:</em> bahan magnetik, histeresis dan kerugian inti, superkonduktor, induktor/transformator, serta studi kasus pemilihan inti transformator.</li>
</ul>
</details>

<details>
<summary><h2>Bab 1: Peta Dielektrik: Isolator, Polaritas, dan Batas dengan Konduktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan definisi fisis bahan dielektrik, membedakan respons muatan terikat terhadap muatan bebas pada konduktor, serta menetapkan cakupan buku ini terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Definisi Fisis Dielektrik dan Muatan Terikat vs. Muatan Bebas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme respons medan listrik pada isolator dielektrik dibandingkan konduktor logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan perilaku muatan terikat pada dielektrik dan muatan bebas pada konduktor saat diberi medan listrik statis.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan pembawa muatan bebas dalam dielektrik ideal; pergeseran kecil inti dan awan elektron dari posisi setimbang; munculnya medan internal penahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dielektrik adalah bahan isolator dengan konduktivitas $\sigma \approx 0$ (celah pita besar). Muatan terikat $q_b$ hanya dapat bergeser seukuran skala atomik $\Delta x \ll 1\,\mathrm{nm}$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kondisi elektrostatik: konduktor ideal $\mathbf{E}_{\mathrm{dalam}} = 0$, sedangkan dielektrik ideal $0 \lt |\mathbf{E}_{\mathrm{dalam}}| \lt |\mathbf{E}_0|$ (untuk $\varepsilon_r \gt 1$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pelat tembaga ($\sigma \approx 5{,}8\times 10^7\,\mathrm{S/m}$) menyeimbangkan muatan bebas di permukaan dalam $10^{-19}\,\mathrm{s}$, sedangkan kaca silika ($\sigma \approx 10^{-14}\,\mathrm{S/m}$) mempertahankan medan listrik terreduksi oleh polarisasi. Latihan: Kelompokkan air murni, grafit, PTFE, dan Si intrinsik berdasarkan sifat muatan bebas vs. terikat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori pita energi semikonduktor secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi konseptual sebelum mendefinisikan momen dipol listrik pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua isolator tidak bereaksi sama sekali terhadap medan listrik luar.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Dielektrik: Gas, Cairan, dan Padatan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun taksonomi dielektrik berdasarkan wujud zat, densitas bilangan $N$, dan kebebasan rotasi molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengklasifikasikan bahan dielektrik nyata beserta rentang orde besar konstanta dielektrik statis $\varepsilon_r$.</p>
  <h4>Poin bahasan</h4><p>Dielektrik gas ($N \sim 10^{25}\,\mathrm{m}^{-3}$), cairan polar dan nonpolar ($N \sim 10^{28}\,\mathrm{m}^{-3}$), serta padatan ionik, kovalen, dan polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>Densitas bilangan $N = \rho N_A / M$ dalam $\mathrm{m}^{-3}$; permitivitas ruang hampa $\varepsilon_0 = 8{,}854\,187\,8188\times 10^{-12}\,\mathrm{F/m}$ (Sumber: NIST, 2024, CODATA 2022; Kao, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: (1) identifikasi fasa materi, (2) periksa simetri molekul (polar vs. nonpolar), (3) perkirakan interaksi antarmolekul (encer vs. rapat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Udara kering pada STP memiliki $\varepsilon_r \approx 1{,}00059$, minyak transformator nonpolar $\varepsilon_r \approx 2{,}2$, dan air cair polar ($298\,\mathrm{K}$) $\varepsilon_r \approx 78{,}4$. Latihan: Hitung $N$ untuk air cair jika $\rho = 997\,\mathrm{kg/m}^3$ dan $M = 18{,}015\,\mathrm{g/mol}$ (hasil sekitar $3{,}33\times 10^{28}\,\mathrm{m}^{-3}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dielektrik ferroelektrik dengan polarisasi spontan permanen (dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data orde besar untuk perhitungan polarisabilitas pada Bab 3–5.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan pendekatan gas encer pada cairan padat atau kristal ionik.</p>
  </details>

  <details>
  <summary><h3>C. Polar vs. Nonpolar: Peran Simetri Molekul</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan geometri titik molekul dengan keberadaan momen dipol permanen intrinsik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan apakah sebuah molekul bersifat polar atau nonpolar berdasarkan simetri distribusi muatan.</p>
  <h4>Poin bahasan</h4><p>Pusat muatan positif dan negatif; momen dipol permanen $\mathbf{p}_0$; molekul simetris ($\mathrm{CO}_2$, $\mathrm{CH}_4$, $\mathrm{Ar}$) versus asimetris ($\mathrm{H}_2\mathrm{O}$, $\mathrm{HCl}$, $\mathrm{NH}_3$).</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan praktis momen dipol: $1\,\mathrm{D}\text{ (Debye)} = 3{,}33564\times 10^{-30}\,\mathrm{C\cdot m}$. Momen dipol $\mathbf{p}_0 = \sum_i q_i \mathbf{r}_i$ (Sumber: Debye, 1929; Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan: (1) gambar geometri 3D molekul, (2) petakan vektor dipol tiap ikatan berdasarkan elektronegativitas, (3) jumlahkan secara vektorial; hasil nol berarti nonpolar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $\mathrm{CO}_2$ linear memiliki dua ikatan polar $\mathrm{C=O}$ yang saling meniadakan ($p_0 = 0$), sedangkan $\mathrm{H}_2\mathrm{O}$ bersudut $\approx 104{,}5^\circ$ memiliki $p_0 \approx 1{,}85\,\mathrm{D} = 6{,}171\times 10^{-30}\,\mathrm{C\cdot m}$. Latihan: Tentukan sifat polar $\mathrm{CCl}_4$ tetrahedral dan $\mathrm{CHCl}_3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan orbital molekul ab initio (DFT/Hartree–Fock).</p>
  <h4>Keterkaitan</h4><p>Mendasari pembedaan mekanisme polarisasi terinduksi (Bab 3–4) dan orientasional (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan molekul dengan ikatan polar otomatis memiliki momen dipol permanen neto.</p>
  </details>

  <details>
  <summary><h3>D. Skala Panjang dan Waktu dalam Respons Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang skala mikroskopis (atom, kisi, molekul) terhadap skala makroskopis dan rentang frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengaitkan masing-masing mekanisme polarisasi dengan rentang frekuensi karakteristiknya (statis hingga optik/UV).</p>
  <h4>Poin bahasan</h4><p>Skala waktu elektronik ($\sim 10^{-15}\,\mathrm{s}$), ionik/fonon optik ($\sim 10^{-13}\,\mathrm{s}$), orientasional ($10^{-11}$–$10^{-6}\,\mathrm{s}$), dan antarmuka ($10^{-3}$–$10^2\,\mathrm{s}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut karakteristik $\omega_c \sim 1/\tau_c$ dengan $f_c = \omega_c/(2\pi)$ dalam $\mathrm{Hz}$ (Sumber: Kao, 2004, Bab 2; Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: identifikasi inersia pembawa (elektron, ion, molekul, atau ruang muatan) lalu urutkan dari frekuensi terendah ke tertinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi gelombang mikro $2{,}45\,\mathrm{GHz}$ ($\tau \sim 6{,}5\times 10^{-11}\,\mathrm{s}$), dipol $\mathrm{H}_2\mathrm{O}$ mulai tertinggal fasa sehingga menyerap energi, sedangkan polarisasi elektroniknya tetap instan. Latihan: Tentukan mekanisme mana saja yang aktif pada $10^{14}\,\mathrm{Hz}$ (inframerah dekat).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan mekanika kuantum transisi vibrasi atau eksitasi elektronik pita konduksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan yang menghubungkan Bab 3–6 dengan respons AC Debye pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai $\varepsilon_r$ statis berlaku pada frekuensi optik ($n^2$).</p>
  </details>

  <details>
  <summary><h3>E. Posisi Buku 10 dalam Rumpun Bahan Dielektrik dan Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas tegas antara materi polarisasi/respons dielektrik buku ini dan buku-buku tetangga dalam rumpun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menavigasi prasyarat dari rumpun Elektrostatika dan batas serah terima ke Buku 11 serta Buku 12.</p>
  <h4>Poin bahasan</h4><p>Prasyarat elektrostatika ruang hampa; batas terhadap rangkaian kapasitor (Buku 11); batas terhadap ferroelektrik/piezoelektrik (Buku 12); batas terhadap bahan magnetik (Buku 13–17).</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur cakupan: Buku 10 = $\mathbf{P}, \mathbf{D}, \varepsilon_r(\omega), E_{\mathrm{bd}}$; Buku 11 = $C_{\mathrm{seri}}, C_{\mathrm{paralel}}, RC$; Buku 12 = histeresis $P(E)$ &amp; piezoelektrik $d_{ij}$ (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan rujukan: gunakan hasil hukum Gauss dan potensial ruang hampa sebagai masukan tanpa mengulang pembuktian dasarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kapasitor pelat sejajar tunggal digunakan di Buku 10 semata sebagai alat uji medan $\mathbf{E}$, $\mathbf{P}$, $\mathbf{D}$, dan rapat energi $u_e$, bukan untuk optimasi rangkaian seri–paralel atau pemilihan kapasitor elektrolit komersial (Buku 11). Latihan: Tentukan buku mana yang tepat untuk membahas efek piezoelektrik kuarsa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat magnetik, superkonduktor, atau rangkaian arus bolak-balik kompleks.</p>
  <h4>Keterkaitan</h4><p>Mengunci ruang lingkup seluruh Bab 2–18 dalam buku ini.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan pembahasan panjang histeresis ferroelektrik atau jaringan kapasitor ke dalam Buku 10.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dipol Listrik Mikroskopis dan Polaritas Molekul</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan sifat fisis dipol listrik ideal dan nyata sebagai unit penyusun terkecil bahan dielektrik, termasuk torsi dan energi potensialnya dalam medan listrik luar.</p>
  <details>
  <summary><h3>A. Momen Dipol Listrik Diskret dan Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan vektor momen dipol untuk sistem muatan titik dan distribusi muatan kontinu netral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung vektor momen dipol $\mathbf{p}$ beserta arah konvensi fisikanya.</p>
  <h4>Poin bahasan</h4><p>Pasangan muatan $+q$ dan $-q$ terpisah jarak $\mathbf{d}$; independensi titik asal untuk sistem netral; momen dipol distribusi muatan $\rho(\mathbf{r})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua muatan: $\mathbf{p} = q\mathbf{d}$ (vektor $\mathbf{d}$ mengarah dari $-q$ ke $+q$). Sistem kontinu: $\mathbf{p} = \int \mathbf{r}' \rho(\mathbf{r}')\,d\tau'$ dalam $\mathrm{C\cdot m}$ (Sumber: Griffiths, 2023, Bab 3 &amp; 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa total muatan $Q = \sum q_i = 0$, (2) pilih titik asal sembarang, (3) hitung jumlah vektor $\sum q_i \mathbf{r}_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua muatan $+2\,\mathrm{nC}$ di $(0,0,1\,\mathrm{mm})$ dan $-2\,\mathrm{nC}$ di $(0,0,-1\,\mathrm{mm})$ menghasilkan $\mathbf{p} = 4{,}0\times 10^{-12}\hat{\mathbf{z}}\,\mathrm{C\cdot m}$. Latihan: Buktikan bahwa menggeser titik asal sejauh $\mathbf{a}$ mengubah $\mathbf{p}$ sebesar $-Q\mathbf{a}$, sehingga $\mathbf{p}$ invarian bila $Q=0$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas suku kuadrupol atau oktupol orde lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi besaran dasar bagi definisi vektor polarisasi $\mathbf{P}$ pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah $\mathbf{p}$ dari positif ke negatif (konvensi kimia vs. fisika).</p>
  </details>

  <details>
  <summary><h3>B. Medan Listrik dan Potensial Dipol Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan medan dan potensial listrik di zona jauh ($r \gg d$) dalam koordinat sferis dan vektor bebas-koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengevaluasi potensi $V_{\mathrm{dip}}$ dan medan $\mathbf{E}_{\mathrm{dip}}$ di sumbu maupun bidang ekuatorial.</p>
  <h4>Poin bahasan</h4><p>Ekspansi potensial dipol $V \propto r^{-2}$; peluruhan medan $E \propto r^{-3}$; pola garis medan aksial versus ekuatorial.</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\mathrm{dip}}(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\frac{\mathbf{p}\cdot\hat{\mathbf{r}}}{r^2}$ dan $\mathbf{E}_{\mathrm{dip}}(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0 r^3}\left[3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{p}\right]$ (Sumber: Jackson, 1998, Bab 4; Griffiths, 2023, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: ambil gradien negatif $-\nabla V_{\mathrm{dip}}$ dalam koordinat bola untuk mendapatkan komponen $E_r = \frac{2p\cos\theta}{4\pi\varepsilon_0 r^3}$ dan $E_\theta = \frac{p\sin\theta}{4\pi\varepsilon_0 r^3}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jarak $r = 1\,\mathrm{nm}$ sepanjang sumbu dipol $\mathrm{H}_2\mathrm{O}$ ($p_0 = 6{,}171\times 10^{-30}\,\mathrm{C\cdot m}$), medan aksial bernilai $E = 2p_0/(4\pi\varepsilon_0 r^3) \approx 1{,}11\times 10^8\,\mathrm{V/m}$. Latihan: Hitung perbandingan besar medan aksial terhadap ekuatorial pada jarak $r$ yang sama (rasio $2:1$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas suku fungsi delta Dirac di $r = 0$ secara mendalam (diulas singkat pada Bab 11).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung interaksi antar-dipol dan medan rongga Lorentz pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum Coulomb $1/r^2$ untuk medan dipol.</p>
  </details>

  <details>
  <summary><h3>C. Torsi pada Dipol dalam Medan Listrik Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis momen gaya yang cenderung menyejajarkan dipol dengan medan luar $\mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung torsi $\boldsymbol{\tau}$ dan titik setimbang stabil maupun tak stabil.</p>
  <h4>Poin bahasan</h4><p>Gaya pada $+q$ dan $-q$ yang sama besar berlawanan arah sehingga gaya neto nol; torsi $\boldsymbol{\tau} = \mathbf{p}\times\mathbf{E}$; osilasi harmonik sudut kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$\boldsymbol{\tau} = \mathbf{p}\times\mathbf{E}$, besar $\tau = pE\sin\theta$ dalam $\mathrm{N\cdot m}$ (Sumber: Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan sudut $\theta$ antara $\mathbf{p}$ dan $\mathbf{E}$, (2) hitung $\tau = pE\sin\theta$, (3) tentukan arah putar dengan kaidah tangan kanan menuju $\theta = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dipol $\mathrm{H}_2\mathrm{O}$ ($p_0 = 6{,}171\times 10^{-30}\,\mathrm{C\cdot m}$) pada $E = 10^5\,\mathrm{V/m}$ dengan sudut $30^\circ$ mengalami torsi $\tau = 3{,}085\times 10^{-25}\,\mathrm{N\cdot m}$. Latihan: Tentukan sudut tempat torsi maksimum dan arah gaya neto jika medan seragam.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila ukuran dipol jauh lebih kecil dari skala variasi medan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kinetika rotasi dipol Debye (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Mengira dipol mengalami translasi neto di dalam medan listrik seragam.</p>
  </details>

  <details>
  <summary><h3>D. Energi Potensial Dipol dan Gaya dalam Medan Tidak Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan orientasi dipol dengan energi potensial serta menurunkan gaya translasi pada gradien medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung energi potensial $U(\theta)$ dan gaya $\mathbf{F}$ dalam medan tak seragam.</p>
  <h4>Poin bahasan</h4><p>Integrasi usaha torsi menghasilkan $U = -\mathbf{p}\cdot\mathbf{E}$; gaya gradien $\mathbf{F} = (\mathbf{p}\cdot\nabla)\mathbf{E}$; efek dielektroforesis kualitatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$U = -\mathbf{p}\cdot\mathbf{E}$ (dalam $\mathrm{J}$); $\mathbf{F} = \nabla(\mathbf{p}\cdot\mathbf{E}) = (\mathbf{p}\cdot\nabla)\mathbf{E}$ (Sumber: Griffiths, 2023, Bab 4; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) nyatakan $U(\theta) = -pE\cos\theta$, (2) bandingkan $U(0)$ dan $U(\pi)$ untuk kerja pembalikan $2pE$, (3) untuk medan tak seragam, hitung turunan spasial komponen medan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $E = 10^5\,\mathrm{V/m}$, energi minimum dipol $\mathrm{H}_2\mathrm{O}$ adalah $U_{\min} = -6{,}171\times 10^{-25}\,\mathrm{J}$, sehingga rasio $|U_{\min}|/(k_B T)$ pada $300\,\mathrm{K}$ hanya $\approx 1{,}49\times 10^{-4}$ (jauh di bawah energi termal). Latihan: Jelaskan mengapa dipol permanen tidak langsung sejajar sempurna pada medan laboratorium biasa.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan dipol kaku (momen $p_0$ konstan) saat diturunkan terhadap posisi.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada statistik Boltzmann-Langevin di Bab 5 dan gaya pada dielektrik di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada $U = -\mathbf{p}\cdot\mathbf{E}$ atau menulis $U = +pE\cos\theta$.</p>
  </details>

  <details>
  <summary><h3>E. Interaksi Dipol–Dipol dan Skala Energi Antarmolekul</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan energi interaksi antara dua dipol tetap terhadap energi termal $k_B T$ pada jarak cair/padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan kekuatan interaksi dipol–dipol dan dampaknya terhadap sifat kolektif dielektrik polar.</p>
  <h4>Poin bahasan</h4><p>Energi interaksi $U_{12} = -\mathbf{p}_2\cdot\mathbf{E}_1 \propto p_1 p_2 / (4\pi\varepsilon_0 r^3)$; korelasi orientasi jarak dekat; pengaruh suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>$U_{12} = \frac{1}{4\pi\varepsilon_0 r^3}\left[\mathbf{p}_1\cdot\mathbf{p}_2 - 3(\mathbf{p}_1\cdot\hat{\mathbf{r}})(\mathbf{p}_2\cdot\hat{\mathbf{r}})\right]$ (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan konfigurasi sejajar kepala-ke-ekor (atraktif) dengan sejajar berdampingan (repulsif) untuk dua dipol identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua dipol $\mathrm{H}_2\mathrm{O}$ kepala-ke-ekor terpisah $r = 0{,}30\,\mathrm{nm}$ memiliki $|U_{12}| \approx 2{,}5\times 10^{-20}\,\mathrm{J} \approx 6\,k_B T$ pada $300\,\mathrm{K}$, menjelaskan kuatnya korelasi lokal pada air cair. Latihan: Hitung $U_{12}$ bila keduanya sejajar berdampingan pada jarak yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ikatan hidrogen kuantum atau gaya dispersi van der Waals secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi mengapa teori Clausius–Mossotti sederhana gagal pada air cair (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua dipol dalam cairan polar bergerak independen tanpa interaksi tetangga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Polarisasi Elektronik dan Model Atom Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana awan elektron atom atau molekul nonpolar terdistorsi oleh medan listrik, memunculkan momen dipol terinduksi dan polarisabilitas elektronik $\alpha_e$.</p>
  <details>
  <summary><h3>A. Distorsi Awan Elektron dan Polarisabilitas Atomik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan linear antara momen dipol terinduksi dan medan listrik lokal melalui model bola muatan seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $\alpha_e = 4\pi\varepsilon_0 a^3$ untuk model atom bola seragam klasik dan memaknai dimensi volumenya.</p>
  <h4>Poin bahasan</h4><p>Pergeseran inti $+q$ relatif terhadap awan elektron $-q$ berjari-jari $a$; keseimbangan gaya Coulomb pemulih dengan gaya luar $qE$; konsep volume polarisabilitas $\alpha' = \alpha_e/(4\pi\varepsilon_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{p} = \alpha_e \mathbf{E}$ dengan satuan SI $\alpha_e$ adalah $\mathrm{C\cdot m^2/V} = \mathrm{F\cdot m^2}$. Model klasik bola seragam: $\alpha_e = 4\pi\varepsilon_0 a^3$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah derivasi: (1) terapkan hukum Gauss pada bola seragam berjari-jari $d$, $E_{\mathrm{awan}} = \frac{qd}{4\pi\varepsilon_0 a^3}$, (2) setarakan $E_{\mathrm{awan}} = E$, (3) substitusi $p = qd = 4\pi\varepsilon_0 a^3 E$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan jari-jari Bohr $a_0 = 5{,}292\times 10^{-11}\,\mathrm{m}$, model klasik memberi $\alpha_e(\mathrm{H}) = 1{,}649\times 10^{-41}\,\mathrm{C\cdot m^2/V}$, sedangkan nilai kuantum eksak $4{,}5\times 4\pi\varepsilon_0 a_0^3 = 7{,}419\times 10^{-41}\,\mathrm{C\cdot m^2/V}$. Latihan: Hitung pergeseran $d$ atom hidrogen klasik saat $E = 10^6\,\mathrm{V/m}$.</p>
  <h4>Batas Cakupan</h4><p>Model bola seragam tidak memodelkan orbital kuantum atau tingkat eksitasi diskret.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat atom tunggal dengan indeks bias optik pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan satuan polarisabilitas SI ($\mathrm{C\cdot m^2/V}$) dengan satuan CGS/volume ($\mathrm{m}^3$).</p>
  </details>

  <details>
  <summary><h3>B. Model Osilator Harmonik Lorentz untuk Elektron Terikat</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan respons frekuensi elektron terikat menggunakan persamaan gerak osilator teredam yang digerakkan medan AC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan polarisabilitas elektronik bergantung frekuensi $\alpha_e(\omega)$ dan mengenali frekuensi resonansi optik/UV.</p>
  <h4>Poin bahasan</h4><p>Konstanta pegas efektif $k = m_e\omega_0^2$; redaman radiasi/tumbukan $\gamma$; solusi keadaan tunak harmonik $x(t) = x_0 e^{-i\omega t}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_e(\omega) = \frac{e^2/m_e}{\omega_0^2 - \omega^2 - i\gamma\omega}$ (Sumber: Zangwill, 2013, Bab 6; Jackson, 1998, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tulis $m_e(\ddot{x} + \gamma\dot{x} + \omega_0^2 x) = -eE_0 e^{-i\omega t}$, (2) selesaikan amplitudo $x_0$, (3) nyatakan $p = -ex = \alpha_e(\omega)E$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas statis $\omega \ll \omega_0$, $\alpha_e(0) = e^2/(m_e\omega_0^2)$ bersifat riil dan konstan hingga daerah inframerah/tampak. Untuk $\omega_0 \approx 1{,}5\times 10^{16}\,\mathrm{rad/s}$ (UV jauh), $\alpha_e(0) \approx 1{,}25\times 10^{-40}\,\mathrm{C\cdot m^2/V}$. Latihan: Tunjukkan bahwa bagian imajiner $\alpha_e(\omega)$ memuncak dekat $\omega \approx \omega_0$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gaya magnetik Lorentz karena $v \ll c$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi model relaksasi Debye (Bab 14) pada pita frekuensi optik–ultraviolet.</p>
  <h4>Kesalahan umum</h4><p>Menukar tanda imajiner $-i\gamma\omega$ dengan $+i\gamma\omega$ tanpa konsistensi konvensi $e^{-i\omega t}$.</p>
  </details>

  <details>
  <summary><h3>C. Dispersi Normal, Dispersi Anomali, dan Pita Serapan</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan perilaku bagian riil dan imajiner $\alpha_e(\omega)$ di sekitar frekuensi resonansi $\omega_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan daerah dispersi normal ($d\alpha'_e/d\omega \gt 0$) dan dispersi anomali ($d\alpha'_e/d\omega \lt 0$).</p>
  <h4>Poin bahasan</h4><p>Bagian riil $\alpha'_e(\omega)$ menentukan refraksi; bagian imajiner $\alpha''_e(\omega)$ menentukan absorpsi optik; lebar garis resonansi $\Delta\omega \approx \gamma$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha'_e(\omega) = \frac{e^2}{m_e}\frac{\omega_0^2 - \omega^2}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}$ dan $\alpha''_e(\omega) = \frac{e^2}{m_e}\frac{\gamma\omega}{(\omega_0^2 - \omega^2)^2 + \gamma^2\omega^2}$ (Sumber: Kittel, 2005, Bab 16; Jackson, 1998, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sifat optik dari tanda $(\omega_0^2 - \omega^2)$: positif di bawah resonansi, negatif di atas resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kaca silika transparan di spektrum tampak ($400$–$700\,\mathrm{nm}$), resonansi elektronik terletak di UV sehingga indeks bias naik perlahan saat panjang gelombang memendek (dispersi normal). Latihan: Hitung nilai $\alpha'_e$ tepat saat $\omega = \omega_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas satu osilator tunggal tanpa penjumlahan kekuatan osilator $f_j$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju hubungan Kramers–Kronig kualitatif dan relaksasi rugi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap indeks bias selalu lebih besar dari 1 pada semua frekuensi termasuk sinar-X.</p>
  </details>

  <details>
  <summary><h3>D. Independensi Suhu pada Polarisasi Elektronik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa polarisabilitas elektronik $\alpha_e$ tidak bergantung secara langsung pada temperatur $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan ketergantungan suhu mikroskopis $\alpha_e$ (independen $T$) dan makroskopis $\varepsilon_r(T)$ (dipengaruhi ekspansi termal $N(T)$).</p>
  <h4>Poin bahasan</h4><p>Skala energi eksitasi elektronik ($\sim \mathrm{eV}$) vs. energi termal $k_B T \approx 0{,}026\,\mathrm{eV}$ pada $300\,\mathrm{K}$; peran densitas $N(T)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk bahan nonpolar murni: $\alpha_e(T) \approx \text{konstan}$, sedangkan $\varepsilon_r(T) - 1 \propto N(T) \approx N_0(1 - \beta\Delta T)$ dengan $\beta$ koefisien muai volum (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji eksperimental: plot $(\varepsilon_r - 1)/(\varepsilon_r + 2)$ terhadap $1/T$; gradien nol menandakan polarisasi elektronik/ionik murni tanpa dipol permanen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minyak hidrokarbon nonpolar menunjukkan penurunan kecil $\varepsilon_r$ saat dipanaskan semata-mata karena massa jenisnya turun, bukan karena $\alpha_e$ melemah. Latihan: Jika $\beta = 7\times 10^{-4}\,\mathrm{K}^{-1}$ dan $\Delta T = 50\,\mathrm{K}$, hitung persentase penurunan densitas $N$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk bahan mendekati transisi fasa struktural atau ionisasi termal plasma.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding utama saat menelaah ketergantungan $1/T$ polarisasi orientasional pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $\varepsilon_r$ bahan nonpolar mutlak konstan terhadap suhu.</p>
  </details>

  <details>
  <summary><h3>E. Tensor Polarisabilitas pada Molekul Anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas skalar $\alpha_e$ menjadi matriks simetris $3\times 3$ untuk molekul memanjang atau kristal non-kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan hubungan vektor-tensor $\mathbf{p} = \boldsymbol{\alpha}\mathbf{E}$ dan menjelaskan arah $\mathbf{p}$ yang tidak sejajar $\mathbf{E}$.</p>
  <h4>Poin bahasan</h4><p>Polarisabilitas longitudinal $\alpha_\parallel$ vs. transversal $\alpha_\perp$; sumbu utama tensor; keterkaitan dengan birefringence optik.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_i = \sum_{j=1}^3 \alpha_{ij} E_j$, dengan $\boldsymbol{\alpha} = \mathrm{diag}(\alpha_\perp, \alpha_\perp, \alpha_\parallel)$ pada kerangka sumbu utama (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung komponen $p_x, p_y, p_z$ dari proyeksi medan pada sumbu simetri molekul, lalu tentukan sudut antara $\mathbf{p}$ dan $\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada molekul linear $\mathrm{N}_2$ atau $\mathrm{CO}_2$, awan elektron lebih mudah bergeser sepanjang sumbu ikatan ($\alpha_\parallel \gt \alpha_\perp$), sehingga medan pada sudut miring menginduksi dipol yang miring ke arah sumbu molekul. Latihan: Hitung sudut antara $\mathbf{p}$ dan $\mathbf{E}$ jika $\alpha_\parallel = 2\alpha_\perp$ dan $\mathbf{E}$ bersudut $45^\circ$ terhadap sumbu $z$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optika kristal tensor penuh atau efek elektro-optik nonlinear (Pockels/Kerr).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi anisotropi sebelum membahas tensor permitivitas pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathbf{p}$ selalu sejajar dengan $\mathbf{E}$ untuk segala jenis molekul dan kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Polarisasi Ionik pada Kisi Kristal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pergeseran relatif subkisi kation dan anion dalam kristal ionik seperti NaCl, termasuk kaitannya dengan mode fonon optik dan hubungan Lyddane–Sachs–Teller.</p>
  <details>
  <summary><h3>A. Mekanisme Pergeseran Subkisi Kation–Anion</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya momen dipol per sel satuan akibat pergeseran berlawanan antara ion positif dan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merumuskan polarisabilitas ionik $\alpha_i$ dari konstanta gaya antar-ion efektif $k_s$.</p>
  <h4>Poin bahasan</h4><p>Pasangan ion bermuatan $+q_i$ dan $-q_i$; massa tereduksi $\mu = m_+ m_-/(m_+ + m_-)$; keseimbangan gaya Coulomb dan gaya tolak Pauli jarak pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_i = \frac{q_i^2}{k_s} = \frac{q_i^2}{\mu \omega_T^2}$ dengan $\omega_T$ frekuensi fonon optik transversal (Sumber: Kittel, 2005, Bab 16; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung massa tereduksi $\mu$, (2) tentukan $\omega_T$ dari spektrum serapan inframerah, (3) hitung $\alpha_i = q_i^2/(\mu\omega_T^2)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NaCl ($m_{\mathrm{Na}} \approx 23\,u$, $m_{\mathrm{Cl}} \approx 35{,}5\,u$), massa tereduksi $\mu \approx 2{,}32\times 10^{-26}\,\mathrm{kg}$; dengan $\omega_T \approx 3{,}1\times 10^{13}\,\mathrm{rad/s}$ dan $q_i = e$, diperoleh $\alpha_i \approx 1{,}15\times 10^{-39}\,\mathrm{C\cdot m^2/V}$. Latihan: Bandingkan orde $\alpha_i$ terhadap $\alpha_e$ atom hidrogen.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek polarisasi deformasi awan elektron ion (shell model) pada tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi polarisabilitas elektronik Bab 3 untuk menghitung permitivitas statis kristal ionik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ion pada kristal kovalen murni (seperti Si atau berlian) memiliki polarisasi ionik.</p>
  </details>

  <details>
  <summary><h3>B. Frekuensi Resonansi Inframerah dan Getaran Kisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa resonansi polarisasi ionik berada di rentang inframerah jauh ($10^{12}$–$10^{13}\,\mathrm{Hz}$), jauh di bawah resonansi elektronik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menaksir pergeseran frekuensi resonansi akibat rasio massa ion terhadap massa elektron.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\omega_T/\omega_{0,e} \sim \sqrt{m_e/\mu}$; pita serapan inframerah (reststrahlen band); pemisahan daerah statis $\varepsilon_r(0)$ dan optik $\varepsilon_r(\infty)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\omega_T}{\omega_{0,e}} \approx \sqrt{\frac{m_e}{\mu}} \sim 10^{-2}\text{–}10^{-3}$ (Sumber: Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: substitusi massa tereduksi ion dan bandingkan dengan $m_e = 9{,}109\times 10^{-31}\,\mathrm{kg}$ untuk menaksir rentang panjang gelombang inframerah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk NaCl, rasio $\sqrt{m_e/\mu} \approx 6{,}3\times 10^{-3}$, menggeser resonansi dari daerah UV ($\sim 10^{16}\,\mathrm{rad/s}$) ke daerah inframerah jauh ($\sim 3\times 10^{13}\,\mathrm{rad/s}$, panjang gelombang $\approx 61\,\mu\mathrm{m}$). Latihan: Taksir panjang gelombang serapan ionik bila massa tereduksi meningkat empat kali dengan $k_s$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dispersi kurva fonon $q \neq 0$ di luar pusat zona Brillouin.</p>
  <h4>Keterkaitan</h4><p>Memperjelas tangga spektrum $\varepsilon_r(\omega)$ yang disatukan pada Bab 6 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira ion mampu mengikuti medan cahaya tampak ($\sim 5\times 10^{14}\,\mathrm{Hz}$).</p>
  </details>

  <details>
  <summary><h3>C. Hubungan Lyddane–Sachs–Teller (LST)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio konstanta dielektrik statis terhadap frekuensi tinggi dengan rasio frekuensi fonon longitudinal dan transversal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggunakan hubungan LST untuk menguji konsistensi data optik dan frekuensi fonon kristal ionik.</p>
  <h4>Poin bahasan</h4><p>Mode fonon optik longitudinal (LO) vs. transversal (TO); medan depolarisasi makroskopis pada mode LO; penguatan $\omega_L \gt \omega_T$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\varepsilon_r(0)}{\varepsilon_r(\infty)} = \left(\frac{\omega_L}{\omega_T}\right)^2$ (Sumber: Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: ukur $\varepsilon_r(\infty) = n^2$ di spektrum tampak, ukur $\omega_T$ dan $\omega_L$ via refleksi IR/Raman, lalu verifikasi $\varepsilon_r(0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada NaCl, $\varepsilon_r(\infty) \approx 2{,}25$ dan $\varepsilon_r(0) \approx 5{,}62$, sehingga hubungan LST memprediksi $\omega_L/\omega_T = \sqrt{5{,}62/2{,}25} \approx 1{,}58$. Latihan: Hitung $\varepsilon_r(0)$ untuk GaAs jika $\varepsilon_r(\infty) = 10{,}9$ dan $\omega_L/\omega_T \approx 1{,}087$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kristal ionik diatotik tanpa rugi (redaman $\gamma = 0$).</p>
  <h4>Keterkaitan</h4><p>Memberi jembatan konseptual ke pelunakan mode fonon (*soft mode*) pada ferroelektrik di Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $\omega_L$ dan $\omega_T$ sehingga menghasilkan $\varepsilon_r(0) \lt \varepsilon_r(\infty)$.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi Relatif Elektronik vs. Ionik pada Kristal Nyata</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan $\varepsilon_r(0)$ dengan $n^2$ pada berbagai kristal ionik dan kovalen untuk memisahkan kedua mekanisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menilai besar sumbangan polarisasi ionik dibanding elektronik dari selisih $\varepsilon_r(0) - n^2$.</p>
  <h4>Poin bahasan</h4><p>Nilai $\varepsilon_r(0) \approx n^2$ pada padatan nonpolar/kovalen; selisih besar $\varepsilon_r(0) - n^2$ pada kristal ionik seperti NaCl, LiF, dan MgO.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\varepsilon_{\mathrm{ion}} = \varepsilon_r(0) - \varepsilon_r(\infty) \approx \varepsilon_r(0) - n^2$ (Sumber: Kao, 2004, Bab 2; Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) peroleh $n$ pada frekuensi tampak, (2) kuadratkan untuk mendapatkan $\varepsilon_r(\infty)$, (3) kurangkan dari $\varepsilon_r(0)$ frekuensi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Silikon (kovalen nonpolar) memiliki $n \approx 3{,}42$ ($n^2 \approx 11{,}7$) dan $\varepsilon_r(0) \approx 11{,}9$ sehingga hampir seluruh polarisasinya bersifat elektronik; sebaliknya LiF (ionik) memiliki $n^2 \approx 1{,}92$ dan $\varepsilon_r(0) \approx 8{,}9$. Latihan: Hitung fraksi polarisasi ionik pada MgO jika $n = 1{,}74$ dan $\varepsilon_r(0) = 9{,}8$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bahan tanpa dipol permanen yang bebas berputar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemisahan $\varepsilon_s$ dan $\varepsilon_\infty$ pada relaksasi Debye Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung $\varepsilon_r(0)$ dengan $n$ alih-alih $n^2$.</p>
  </details>

  <details>
  <summary><h3>E. Efek Suhu dan Muatan Efektif Born (Pengantar)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau secara kualitatif pengaruh anharmonisitas kisi dan polarisasi muatan terdistribusi pada $\alpha_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa muatan efektif dalam kisi ionik tidak selalu persis sama dengan muatan ion formal $\pm Ze$.</p>
  <h4>Poin bahasan</h4><p>Anharmonisitas termal mengubah $k_s(T)$; muatan efektif transversal Born $Z^*$; keterbatasan model ion kaku.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_i = \frac{(Z^* e)^2}{\mu \omega_T^2}$ (Sumber: Zangwill, 2013, Bab 6; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai muatan efektif Born yang diekstrak dari $\varepsilon_r(0) - \varepsilon_r(\infty)$ dengan bilangan oksidasi kimia nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada oksida ionik berat seperti $\mathrm{TiO}_2$ (rutil), pergeseran hibridisasi ikatan meningkatkan $Z^*$ jauh di atas nilai formalnya sehingga $\varepsilon_r(0)$ dapat melebihi $80$ tanpa menjadi ferroelektrik. Latihan: Jelaskan dampak fisis bila $Z^*$ meningkat dua kali pada $\omega_T$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teori Berry-phase modern untuk polarisasi kristal.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan polarisasi terinduksi kisi sebelum beralih ke dipol permanen (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kristal ionik memiliki $Z^*$ identik dengan valensi nominalnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Polarisasi Orientasional dan Fungsi Langevin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesetimbangan statistik dipol permanen yang bebas berotasi di bawah persaingan antara medan listrik penyearah $\mathbf{E}$ dan pengacakan termal $k_B T$.</p>
  <details>
  <summary><h3>A. Distribusi Boltzmann untuk Orientasi Dipol Permanen</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan probabilitas orientasi sudut polar $\theta$ dipol kaku $p_0$ dalam penangas termal pada suhu $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan fungsi kerapatan probabilitas sudut $f(\theta)$ dalam medan listrik statis.</p>
  <h4>Poin bahasan</h4><p>Energi $U(\theta) = -p_0 E\cos\theta$; faktor Boltzmann $\exp(p_0 E\cos\theta / k_B T)$; elemen sudut ruang $d\Omega = 2\pi\sin\theta\,d\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle\cos\theta\rangle = \frac{\int_0^\pi \cos\theta\,e^{x\cos\theta}\sin\theta\,d\theta}{\int_0^\pi e^{x\cos\theta}\sin\theta\,d\theta}$ dengan $x = \frac{p_0 E}{k_B T}$ (Sumber: Debye, 1929; Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan substitusi $u = \cos\theta$ sehingga integral menjadi $\int_{-1}^{1} u e^{xu}\,du / \int_{-1}^{1} e^{xu}\,du$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $x = 0$, $e^{x\cos\theta} = 1$ sehingga $\langle\cos\theta\rangle = 0$ (tidak ada polarisasi makroskopis tanpa medan luar). Latihan: Tunjukkan secara simetri bahwa $\langle\sin\theta\cos\phi\rangle = 0$ untuk semua $x$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan dipol bebas berotasi tanpa halangan kisi atau ikatan hidrogen.</p>
  <h4>Keterkaitan</h4><p>Menggunakan $U = -\mathbf{p}\cdot\mathbf{E}$ dari Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan faktor Jacobian $\sin\theta$ dalam elemen sudut ruang bola.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Fungsi Langevin dan Makna Limitnya</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi integral Boltzmann secara eksak untuk memperoleh fungsi Langevin $L(x)$ beserta dua limit ekstremnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menerapkan aproksimasi medan lemah ($L(x) \approx x/3$) dan memahami saturasi medan ekstrem ($L(x) \to 1$).</p>
  <h4>Poin bahasan</h4><p>Fungsi Langevin $L(x) = \coth(x) - 1/x$; ekspansi Taylor $L(x) \approx x/3 - x^3/45$; saturasi orientasi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>$\langle\cos\theta\rangle = L(x) = \coth x - \frac{1}{x}$, dengan limit $x \ll 1 \Rightarrow L(x) \approx \frac{x}{3}$ (Sumber: Debye, 1929; Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung parameter tak berdimensi $x = p_0 E/(k_B T)$, (2) pilih ekspansi linear bila $x \lt 0{,}3$ atau bentuk eksak bila $x$ besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada suhu $300\,\mathrm{K}$ dan $E = 10^5\,\mathrm{V/m}$, dipol $\mathrm{H}_2\mathrm{O}$ memberi $x = 1{,}49\times 10^{-4}$, sehingga $L(x) \approx x/3 = 4{,}97\times 10^{-5}$ (hanya $\sim 0{,}005\%$ terarah rata-rata). Latihan: Hitung medan $E$ yang diperlukan agar $x = 1$ pada $300\,\mathrm{K}$ (orde $6{,}7\times 10^8\,\mathrm{V/m}$, jauh di atas batas tembus listrik).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kuantum dua-tingkat atau rotator kaku diskret.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan polarisabilitas orientasional $\alpha_{\mathrm{or}}$ pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dipol mudah mencapai saturasi linear pada medan listrik laboratorium biasa.</p>
  </details>

  <details>
  <summary><h3>C. Polarisabilitas Orientasional dan Hukum Curie Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $\alpha_{\mathrm{or}}$ pada limit linear dan menunjukkan kebergantungan terbalik terhadap suhu $1/T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\alpha_{\mathrm{or}}(T)$ untuk molekul polar encer.</p>
  <h4>Poin bahasan</h4><p>Momen dipol rata-rata $\langle p_z\rangle = p_0 L(x) \approx \frac{p_0^2}{3k_B T} E$; analogi hukum Curie pada paramagnetisme.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{\mathrm{or}}(T) = \frac{p_0^2}{3k_B T}$ dalam $\mathrm{C\cdot m^2/V}$ (Sumber: Debye, 1929; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) konversi $p_0$ dari Debye ke $\mathrm{C\cdot m}$, (2) kalikan $k_B = 1{,}380649\times 10^{-23}\,\mathrm{J/K}$ dengan $T$ dalam Kelvin, (3) evaluasi $p_0^2/(3k_B T)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\mathrm{H}_2\mathrm{O}$ ($p_0 = 6{,}171\times 10^{-30}\,\mathrm{C\cdot m}$) pada $T = 300\,\mathrm{K}$, diperoleh $\alpha_{\mathrm{or}} = 3{,}065\times 10^{-39}\,\mathrm{C\cdot m^2/V}$ — lebih dari $40\times$ lebih besar dari $\alpha_e$ atom hidrogen. Latihan: Taksir $\varepsilon_r$ uap air pada $373{,}15\,\mathrm{K}$, $1\,\mathrm{atm}$ (hasil sekitar $1{,}00547$ dari kontribusi orientasional).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fase gas encer atau larutan encer non-asosiatif.</p>
  <h4>Keterkaitan</h4><p>Digabungkan dengan $\alpha_e + \alpha_i$ dalam persamaan Debye (subbab D).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suhu dalam derajat Celsius alih-alih Kelvin pada $\alpha_{\mathrm{or}} \propto 1/T$.</p>
  </details>

  <details>
  <summary><h3>D. Polarisabilitas Total Debye dan Plot Linear terhadap $1/T$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan polarisasi elektronik, ionik, dan orientasional untuk ekstraksi eksperimental momen dipol permanen $p_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan $p_0$ dari kemiringan grafik polarisabilitas total terhadap $1/T$.</p>
  <h4>Poin bahasan</h4><p>Hukum aditivitas polarisabilitas $\alpha_{\mathrm{tot}}(T) = \alpha_e + \alpha_i + p_0^2/(3k_B T)$; pemisahan intersep dan gradien.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{\mathrm{tot}}(T) = (\alpha_e + \alpha_i) + \frac{p_0^2}{3k_B}\left(\frac{1}{T}\right)$ (Sumber: Debye, 1929; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah regresi: plot $\alpha_{\mathrm{tot}}$ (diperoleh dari $\varepsilon_r$ gas) terhadap $1/T$; intersep = $\alpha_e + \alpha_i$, gradien $m = p_0^2/(3k_B) \Rightarrow p_0 = \sqrt{3k_B m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika gas polar menunjukkan $\alpha_{\mathrm{tot}}$ turun linear saat $T$ naik dari $300\,\mathrm{K}$ ke $400\,\mathrm{K}$ dengan gradien $m = 9{,}20\times 10^{-37}\,\mathrm{C\cdot m^2\cdot K/V}$, maka $p_0 = \sqrt{3k_B m} \approx 6{,}17\times 10^{-30}\,\mathrm{C\cdot m} = 1{,}85\,\mathrm{D}$. Latihan: Jelaskan bentuk grafik untuk gas argon.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila terjadi asosiasi kimia atau kondensasi pada rentang suhu ukur.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan metode eksperimen polarisabilitas yang dipakai ulang bersama Clausius–Mossotti (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan intersep $\alpha_e + \alpha_i$ saat menghitung $p_0$ dari satu titik suhu.</p>
  </details>

  <details>
  <summary><h3>E. Hambatan Rotasi pada Padatan Polar dan Transisi Pembekuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hilangnya polarisasi orientasional ketika molekul polar membeku dalam kisi kristal kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan penurunan drastis $\varepsilon_r$ air saat membeku menjadi es pada frekuensi radio/mikro.</p>
  <h4>Poin bahasan</h4><p>Potensial penghalang rotasi pada kristal; pembekuan orientasi dipol; perbandingan waktu relaksasi air cair vs. es.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju loncatan orientasi Arrhenius: $\tau(T) = \tau_0 \exp(E_a / k_B T)$ dengan $E_a$ energi aktivasi penghalang rotasi (Sumber: Kao, 2004, Bab 2; Debye, 1929).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\omega\tau(T)$ terhadap $1$: bila $\omega\tau \gg 1$, dipol terasa 'membeku' terhadap medan AC.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi $2{,}45\,\mathrm{GHz}$ (oven gelombang mikro), air cair memiliki $\varepsilon_r' \approx 76$ dan menyerap kuat, sedangkan es (waktu relaksasi $\sim 10^{-5}\,\mathrm{s}$) hampir transparan dengan $\varepsilon_r' \approx 3{,}2$. Latihan: Hitung mengapa air cair cepat memanas di microwave sementara es lambat mencair.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kaca dipol (*dipolar glass*) atau ferroelektrik teratur (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5 dengan relaksasi termal Debye pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\varepsilon_r$ statis es selalu sama kecilnya dengan nilai optik $n^2$ pada frekuensi ultra-rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Polarisasi Antarmuka (Maxwell–Wagner) dan Hirarki Mekanisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas akumulasi muatan di batas dua medium heterogen dan merangkum seluruh spektrum mekanisme polarisasi dalam satu hierarki frekuensi terpadu.</p>
  <details>
  <summary><h3>A. Mekanisme Akumulasi Muatan Ruang (Maxwell–Wagner)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan polarisasi makroskopis yang muncul pada dielektrik berlapis dengan rasio $\sigma/\varepsilon$ berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan syarat munculnya muatan bebas antarmuka $\sigma_f$ pada model kapasitor dua lapis.</p>
  <h4>Poin bahasan</h4><p>Kapasitor pelat sejajar berisi dua lapisan $(d_1, \varepsilon_1, \sigma_1)$ dan $(d_2, \varepsilon_2, \sigma_2)$; kontinuitas arus normal DC vs. kontinuitas $D_n$ pada $t = 0^+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat munculnya muatan antarmuka: $\varepsilon_1 \sigma_2 \neq \varepsilon_2 \sigma_1$; waktu relaksasi Maxwell–Wagner $\tau_{\mathrm{MW}} = \frac{\varepsilon_1 d_2 + \varepsilon_2 d_1}{\sigma_1 d_2 + \sigma_2 d_1}$ (Sumber: Kao, 2004, Bab 2; Cole &amp; Cole, 1941).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $E_1/E_2 = \varepsilon_2/\varepsilon_1$ sesaat $t=0^+$, (2) hitung $E_1/E_2 = \sigma_2/\sigma_1$ tunak DC, (3) evaluasi $\sigma_f = \varepsilon_2 E_2 - \varepsilon_1 E_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan kertas kering yang disisipi kantong udara atau uap air dalam isolasi transformator memiliki $\tau_{\mathrm{MW}}$ pada orde detik hingga milidetik, sehingga menaikkan $\varepsilon_r'$ efektif pada frekuensi sangat rendah ($\lt 1\,\mathrm{Hz}$). Latihan: Tunjukkan bahwa $\sigma_f = 0$ bila $\varepsilon_1/\sigma_1 = \varepsilon_2/\sigma_2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transpor difusi ionik elektrokimia (impedansi Warburg).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan mengapa bahan isolator komposit atau lembap menunjukkan kenaikan $\varepsilon_r$ di frekuensi rendah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya bahan bermolekul polar yang dapat menunjukkan dispersi dielektrik.</p>
  </details>

  <details>
  <summary><h3>B. Model Sirkuit R–C Dua Lapis untuk Dielektrik Heterogen</h3></summary>
  <p><strong>Catatan:</strong> Merepresentasikan dua lapisan dielektrik rugi sebagai dua cabang RC paralel yang dirangkai seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung permitivitas kompleks efektif frekuensi rendah $\varepsilon_{s,\mathrm{eff}}$ dan tinggi $\varepsilon_{\infty,\mathrm{eff}}$ dari parameter lapisan.</p>
  <h4>Poin bahasan</h4><p>Konduktansi $G_k = \sigma_k A/d_k$; kapasitansi $C_k = \varepsilon_k A/d_k$; ekuivalensi bentuk dispersi Debye satu waktu relaksasi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_\infty = \frac{d_1 + d_2}{d_1/\varepsilon_1 + d_2/\varepsilon_2}$; $\tau_{\mathrm{MW}} = \frac{\varepsilon_1 d_2 + \varepsilon_2 d_1}{\sigma_1 d_2 + \sigma_2 d_1}$ (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan impedansi seri $Z = (G_1 + i\omega C_1)^{-1} + (G_2 + i\omega C_2)^{-1}$ untuk mengekstrak $\varepsilon'(\omega)$ dan $\varepsilon''(\omega)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi $\omega \gg 1/\tau_{\mathrm{MW}}$, kapasitor mendominasi sehingga pembagian tegangan mengikuti $1/\varepsilon$; pada $\omega \ll 1/\tau_{\mathrm{MW}}$, hambatan $1/\sigma$ mengambil alih. Latihan: Tentukan rasio tegangan $V_1/V_2$ pada batas DC dan frekuensi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain jaringan kapasitor komersial (milik Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh konkret pertama sistem dispersif sebelum persamaan umum Debye (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\varepsilon_{\mathrm{eff}}$ lapisan seri sebagai rata-rata aritmetika biasa.</p>
  </details>

  <details>
  <summary><h3>C. Polarisasi Muatan Ruang pada Inhomogenitas & Batas Butir</h3></summary>
  <p><strong>Catatan:</strong> Mengulas peran ketidakteraturan mikrostruktur, pengotor ionik, dan batas butir keramik pada respons frekuensi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi tanda-tanda kontaminasi kelembapan atau ion pada spektrum dielektrik bahan.</p>
  <h4>Poin bahasan</h4><p>Rongga udara (*voids*); batas butir berhambatan tinggi vs. butir konduktif; peningkatan palsu $\varepsilon_r$ (*colossal permittivity* semu).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan $\varepsilon_r'$ pada $f \lt 100\,\mathrm{Hz}$ yang disertai lonjakan $\tan\delta$ menandakan kontribusi polarisasi antarmuka/konduktivitas (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik: bandingkan respons sampel kering vs. lembap serta sampel tebal vs. tipis untuk membedakan sifat curah (*bulk*) dari efek elektroda/antarmuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Keramik polikristalin semikonduktif dengan batas butir isolasi tipis dapat memperlihatkan $\varepsilon_{r,\mathrm{eff}} \gt 10^3$ akibat efek Maxwell–Wagner, bukan karena polarisabilitas atomik intrinsik yang besar. Latihan: Usulkan pengujian frekuensi untuk memisahkan efek elektroda dari respons bulk.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika piranti batas butir varistor.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk interpretasi pengukuran $\varepsilon_r$ dan $\tan\delta$ pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim nilai $\varepsilon_r'$ tinggi di frekuensi rendah otomatis sebagai sifat ferroelektrik intrinsik.</p>
  </details>

  <details>
  <summary><h3>D. Sintesis Empat Mekanisme Polarisasi dalam Satu Spektrum</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan polarisasi antarmuka, orientasional, ionik, dan elektronik dalam satu diagram $\varepsilon_r'(\omega)$ dan $\varepsilon_r''(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membaca kurva spektrum dielektrik penuh dari $10^{-2}\,\mathrm{Hz}$ hingga $10^{16}\,\mathrm{Hz}$.</p>
  <h4>Poin bahasan</h4><p>Penurunan bertahap $\varepsilon_r'(\omega)$ setiap kali melampaui frekuensi karakteristik masing-masing mekanisme; puncak rugi $\varepsilon_r''(\omega)$ di setiap transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\alpha_{\mathrm{tot}} = \alpha_e + \alpha_i + \alpha_{\mathrm{or}} + \alpha_{\mathrm{MW}}$ (pada daerah frekuensi di mana mekanisme terkait aktif) (Sumber: Kao, 2004, Bab 2; Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi tiap anak tangga penurunan $\varepsilon_r'$ dari kanan ke kiri: optik ($n^2$) $\to$ IR (ionik) $\to$ MW/RF (orientasional) $\to$ sub-Hz (antarmuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Air cair menunjukkan penurunan dari $\approx 78$ (statis) ke $\approx 5$ (relaksasi orientasional $\sim 18\,\mathrm{GHz}$), lalu ke $n^2 \approx 1{,}78$ di spektrum tampak setelah mode vibrasi IR terlampaui. Latihan: Urutkan empat mekanisme berdasarkan besar inersia efektif pembawanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas efek relaksasi kuantum spin atau plasmon logam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bagian Mikroskopis (Bab 2–6) dan membuka Bagian Makroskopis (Bab 7–10).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan keempat mekanisme polarisasi pada frekuensi optik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Parameter Empat Mekanisme</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks karakteristik komparatif: pembawa, frekuensi batas, kebergantungan suhu, dan contoh bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih mekanisme dominan untuk sembarang bahan dan frekuensi kerja.</p>
  <h4>Poin bahasan</h4><p>Tabel mental perbandingan $\alpha_e$, $\alpha_i$, $\alpha_{\mathrm{or}}$, dan $\alpha_{\mathrm{MW}}$ mencakup orde waktu $\tau$, ketergantungan $T$, dan sifat rugi.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu: $\alpha_e, \alpha_i$ lemah terhadap $T$; $\alpha_{\mathrm{or}} \propto 1/T$; $\alpha_{\mathrm{MW}}$ meningkat eksponensial melalui $\sigma(T)$ (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan saringan 3 langkah: (1) wujud/simetri bahan, (2) frekuensi kerja $f$, (3) suhu operasi $T$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk substrat PCB frekuensi tinggi ($10\,\mathrm{GHz}$), dipilih polimer nonpolar seperti PTFE ($\varepsilon_r \approx 2{,}1$, $\tan\delta \lt 0{,}001$) guna menghindari rugi orientasional. Latihan: Jelaskan mengapa bahan polar dihindari untuk isolator tegangan tinggi frekuensi RF.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai kerangka kualitatif–semi-kuantitatif tanpa data lembar pabrik spesifik.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai acuan desain aplikasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih bahan berdasarkan $\varepsilon_r$ statis saja tanpa meninjau rugi frekuensi kerjanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Vektor Polarisasi P dan Muatan Terikat (ρ_b, σ_b)</h2></summary>
<p><strong>Catatan:</strong> Bab ini melakukan perata-rataan makroskopis dipol listrik menjadi vektor polarisasi $\mathbf{P}$ dan menurunkan rapat muatan terikat volume maupun permukaan secara eksak.</p>
  <details>
  <summary><h3>A. Definisi Vektor Polarisasi Makroskopis P</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rapat momen dipol per satuan volume pada elemen volume makroskopis $\Delta\tau$ yang memuat banyak molekul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung besar dan arah vektor $\mathbf{P}$ beserta satuan SI-nya.</p>
  <h4>Poin bahasan</h4><p>Elemen volume perata-rataan makroskopis (skala $10^{-8}$–$10^{-6}\,\mathrm{m}$); hubungan $\mathbf{P} = N\langle\mathbf{p}\rangle$; satuan $\mathrm{C/m}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{P}(\mathbf{r}) = \lim_{\Delta\tau \to \Delta\tau_{\mathrm{mak}}} \frac{\sum_{i \in \Delta\tau} \mathbf{p}_i}{\Delta\tau}$ dalam $\mathrm{C/m}^2$ (Sumber: Griffiths, 2023, Bab 4; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan bahan dapat dianggap kontinu secara makroskopis, (2) kalikan kerapatan bilangan $N$ dengan momen dipol rata-rata per molekul.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $N = 3{,}0\times 10^{28}\,\mathrm{m}^{-3}$ dan momen dipol rata-rata tiap molekul sejajar $\hat{\mathbf{z}}$ sebesar $1{,}0\times 10^{-31}\,\mathrm{C\cdot m}$, maka $\mathbf{P} = 3{,}0\times 10^{-3}\hat{\mathbf{z}}\,\mathrm{C/m}^2$. Latihan: Buktikan bahwa satuan $\mathrm{C/m}^2$ setara dengan satuan rapat muatan permukaan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas polarisasi multikutub (rapat kuadrupol).</p>
  <h4>Keterkaitan</h4><p>Mentransformasi deskripsi diskret (Bab 2) menjadi medan kontinu yang siap diintegrasikan.</p>
  <h4>Kesalahan umum</h4><p>Mengambil limit matematis murni $\Delta\tau \to 0$ ke dalam ruang kosong antar-atom.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Potensial Listrik dari Distribusi Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan kontribusi dipol elementer $d\mathbf{p} = \mathbf{P}\,d\tau'$ menggunakan teorema divergensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan rumus potensial dielektrik terpolarisasi yang memisahkan suku permukaan dan volume.</p>
  <h4>Poin bahasan</h4><p>Identitas $\nabla'\left(\frac{1}{\mathcal{R}}\right) = \frac{\hat{\boldsymbol{\mathcal{R}}}}{\mathcal{R}^2}$; integrasi parsial vektor; teorema divergensi Gauss.</p>
  <h4>Definisi &amp; notasi</h4><p>$V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\oint_{\mathcal{S}} \frac{\mathbf{P}\cdot\hat{\mathbf{n}}'}{\mathcal{R}}\,da' + \frac{1}{4\pi\varepsilon_0}\int_{\mathcal{V}} \frac{-\nabla'\cdot\mathbf{P}}{\mathcal{R}}\,d\tau'$ (Sumber: Griffiths, 2023, Bab 4; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) tulis $V = \frac{1}{4\pi\varepsilon_0}\int \frac{\mathbf{P}\cdot\hat{\boldsymbol{\mathcal{R}}}}{\mathcal{R}^2}\,d\tau'$, (2) ganti dengan $\nabla'(1/\mathcal{R})$, (3) terapkan identitas $\nabla'\cdot(\mathbf{P}/\mathcal{R}) = (\nabla'\cdot\mathbf{P})/\mathcal{R} + \mathbf{P}\cdot\nabla'(1/\mathcal{R})$, (4) gunakan teorema divergensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hasil ini menunjukkan bahwa secara elektrostatik di luar (dan rata-rata di dalam) dielektrik, polarisasi $\mathbf{P}$ identik dengan sebaran muatan permukaan dan muatan volume efektif. Latihan: Tunjukkan bahwa untuk $\mathbf{P}$ seragam, integral volume hilang dan hanya tersisa kontribusi permukaan.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada elektrostatika (medan magnet akibat $\partial\mathbf{P}/\partial t$ tidak dibahas di sini).</p>
  <h4>Keterkaitan</h4><p>Langsung melahirkan definisi $\sigma_b$ dan $\rho_b$ pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda minus pada suku volume $-\nabla'\cdot\mathbf{P}$.</p>
  </details>

  <details>
  <summary><h3>C. Rapat Muatan Terikat Permukaan (σ_b) dan Volume (ρ_b)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal fisis kedua muatan terikat dan kekekalan total muatan terikat $\oint\sigma_b\,da + \int\rho_b\,d\tau = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\sigma_b$ dan $\rho_b$ untuk geometri silinder, pelat, atau bola terpolarisasi.</p>
  <h4>Poin bahasan</h4><p>Muatan permukaan $\sigma_b = \mathbf{P}\cdot\hat{\mathbf{n}}$; muatan volume $\rho_b = -\nabla\cdot\mathbf{P}$; pembuktian netralitas total lewat teorema divergensi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_b = \mathbf{P}\cdot\hat{\mathbf{n}}$ ($\mathrm{C/m}^2$); $\rho_b = -\nabla\cdot\mathbf{P}$ ($\mathrm{C/m}^3$) (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan $\hat{\mathbf{n}}$ adalah vektor normal satuan **keluar** dari dielektrik, (2) hitung $\sigma_b$ pada setiap permukaan batas, (3) hitung $\rho_b = -\nabla\cdot\mathbf{P}$ di dalam volume.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bola berjari-jari $R$ dengan polarisasi seragam $\mathbf{P} = P_0\hat{\mathbf{z}}$ memiliki $\rho_b = 0$ dan $\sigma_b = P_0\cos\theta$. Total muatan pada belahan atas ($\pi P_0 R^2$) tepat meniadakan belahan bawah ($-\pi P_0 R^2$). Latihan: Hitung $\rho_b$ dan $\sigma_b$ untuk bola dengan polarisasi radial $\mathbf{P} = k\mathbf{r}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada dielektrik yang netral secara elektrik sebelum terpolarisasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan masukan untuk hukum Gauss di dalam bahan pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil arah $\hat{\mathbf{n}}$ masuk ke dalam dielektrik saat menghitung $\sigma_b$.</p>
  </details>

  <details>
  <summary><h3>D. Interpretasi Fisis Muatan Terikat vs. Muatan Semu</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa $\rho_b$ dan $\sigma_b$ adalah akumulasi muatan nyata (ujung-ujung dipol yang tak terkompensasi), bukan sekadar trik matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menggambarkan secara skematis mengapa ujung permukaan slab terpolarisasi bermuatan nyata sementara interiornya saling menetralkan jika $\mathbf{P}$ seragam.</p>
  <h4>Poin bahasan</h4><p>Kompensasi muatan dalam sel interior; ketidakseimbangan di permukaan batas; penguatan medan depolarisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada polarisasi tak seragam, jumlah muatan yang masuk ke dalam kotak kecil melalui sisi belakang berbeda dari yang keluar melalui sisi depan sebesar $-\nabla\cdot\mathbf{P}\,d\tau$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ilustrasi deretan dipol 1D dengan panjang panah yang makin memanjang ke $+x$ untuk melihat kelebihan muatan negatif tertinggal di volume.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pelat sejajar dengan $\mathbf{P} = 6{,}641\times 10^{-8}\hat{\mathbf{z}}\,\mathrm{C/m}^2$ ($\varepsilon_r = 4$, $E_0 = 10^4\,\mathrm{V/m}$), permukaan atas menyimpan $+6{,}641\times 10^{-8}\,\mathrm{C/m}^2$ dan permukaan bawah $-6{,}641\times 10^{-8}\,\mathrm{C/m}^2$. Latihan: Jelaskan mengapa muatan terikat ini tidak dapat dipisahkan dengan memotong pelat menjadi dua.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus polarisasi $\mathbf{J}_p = \partial\mathbf{P}/\partial t$ secara mendalam (diulas singkat pada Bab 14).</p>
  <h4>Keterkaitan</h4><p>Memperjelas makna fisis medan yang dihasilkan dielektrik terpolarisasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\sigma_b$ hanya ada secara matematis dan tidak menghasilkan medan listrik nyata.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Perhitungan Medan Bola Terpolarisasi Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kasus klasik bola dielektrik berpolarisasi seragam sebagai model dasar rongga Lorentz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyatakan medan listrik konstan di dalam bola terpolarisasi seragam $\mathbf{E} = -\mathbf{P}/(3\varepsilon_0)$.</p>
  <h4>Poin bahasan</h4><p>Superposisi dua bola muatan $+\rho$ dan $-\rho$ yang digeser sejauh $\mathbf{d}$; medan homogen internal; medan dipol murni di luar bola.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{dalam}} = -\frac{\mathbf{P}}{3\varepsilon_0}$ (untuk bola berpolarisasi seragam tanpa medan luar) (Sumber: Griffiths, 2023, Bab 4; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) buat dua bola identik $\pm\rho$ bergeser $\mathbf{d}$ dengan $\mathbf{P} = \rho\mathbf{d}$, (2) jumlahkan $\mathbf{E}_+ + \mathbf{E}_- = \frac{\rho}{3\varepsilon_0}(\mathbf{r}_+ - \mathbf{r}_-) = -\frac{\mathbf{P}}{3\varepsilon_0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sebuah bola terpolarisasi beku (elektret bola) memiliki $P_0 = 3{,}0\times 10^{-6}\,\mathrm{C/m}^2$, maka medan internalnya adalah $E = -P_0/(3\varepsilon_0) \approx -1{,}13\times 10^5\,\mathrm{V/m}$ berlawanan arah dengan $\mathbf{P}$. Latihan: Tentukan tanda medan tepat di luar kutub utara bola tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk geometri elipsoid (khususnya bola); bukan untuk kubus.</p>
  <h4>Keterkaitan</h4><p>Hasil $-\mathbf{P}/(3\varepsilon_0)$ ini dipakai langsung untuk menurunkan medan lokal Lorentz pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan di dalam bola terpolarisasi seragam searah dengan $\mathbf{P}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Medan Listrik Makroskopis dan Vektor Pergeseran D</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan muatan bebas dan muatan terikat ke dalam hukum Gauss, memperkenalkan vektor pergeseran listrik $\mathbf{D}$, serta membedakan kapan $\mathbf{D}$ ditentukan semata oleh $\rho_f$.</p>
  <details>
  <summary><h3>A. Hukum Gauss dalam Bahan dan Definisi Pergeseran Listrik D</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk diferensial dan integral hukum Gauss makroskopis dengan memisahkan $\rho = \rho_f + \rho_b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan definisi $\mathbf{D}$ beserta hukum Gauss dalam bentuk diferensial dan integralnya.</p>
  <h4>Poin bahasan</h4><p>Pemisahan $\rho = \rho_f + (-\nabla\cdot\mathbf{P})$; definisi $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$; satuan SI $\mathrm{C/m}^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{D} \equiv \varepsilon_0\mathbf{E} + \mathbf{P}$; $\nabla\cdot\mathbf{D} = \rho_f$; $\oint_{\mathcal{S}} \mathbf{D}\cdot d\mathbf{a} = Q_{f,\mathrm{enc}}$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) substitusi $\rho_b = -\nabla\cdot\mathbf{P}$ ke $\varepsilon_0\nabla\cdot\mathbf{E} = \rho_f + \rho_b$, (2) pindahkan suku polarisasi ke ruas kiri, (3) beri nama $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam pelat sejajar bermuatan bebas $\sigma_f = 8{,}854\times 10^{-8}\,\mathrm{C/m}^2$ berisi dielektrik $\varepsilon_r = 4$, diperoleh $D = \sigma_f = 8{,}854\times 10^{-8}\,\mathrm{C/m}^2$, $E = 2500\,\mathrm{V/m}$, dan $P = 6{,}641\times 10^{-8}\,\mathrm{C/m}^2$. Latihan: Periksa kesamaan $\varepsilon_0 E + P = D$ dari angka di atas.</p>
  <h4>Batas Cakupan</h4><p>Belum mengasumsikan hubungan linear antara $\mathbf{P}$ dan $\mathbf{E}$ (berlaku umum untuk semua dielektrik).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat utama untuk menghitung medan pada simetri tinggi (Bab 9) dan syarat batas (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\mathbf{D}$ hanya merupakan perkalian konstan dari $\mathbf{E}$ tanpa menghiraukan bahan nonlinear.</p>
  </details>

  <details>
  <summary><h3>B. Curl dari D dan Batas Penggunaan Hukum Gauss untuk D</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jebakan konseptual klasik: mengapa $\nabla\cdot\mathbf{D} = \rho_f$ saja **tidak** cukup menentukan $\mathbf{D}$ secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengidentifikasi situasi ketika $\nabla\times\mathbf{D} \neq 0$ sehingga $\mathbf{D}$ tidak dapat dicari langsung dari muatan bebas saja.</p>
  <h4>Poin bahasan</h4><p>Teorema Helmholtz; $\nabla\times\mathbf{E} = 0$ elektrostatika vs. $\nabla\times\mathbf{D} = \nabla\times\mathbf{P}$; kegagalan analogi hukum Coulomb untuk $\mathbf{D}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla\times\mathbf{D} = \nabla\times(\varepsilon_0\mathbf{E} + \mathbf{P}) = \nabla\times\mathbf{P}$ (Sumber: Griffiths, 2023, Bab 4; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa simetri dan batas bahan: bila permukaan batas memotong garis medan secara miring atau polarisasi tak homogen, $\nabla\times\mathbf{P} \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada elektret batang silinder terpolarisasi seragam sejajar sumbu ($\rho_f = 0$ di mana-mana), $\nabla\times\mathbf{P} \neq 0$ di dinding samping silinder sehingga $\mathbf{D} \neq 0$ meskipun tidak ada satu pun muatan bebas! Latihan: Jelaskan mengapa tidak ada hukum 'Coulomb' universal untuk $\mathbf{D}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada elektrostatika ($\nabla\times\mathbf{E} = 0$).</p>
  <h4>Keterkaitan</h4><p>Mencegah penyalahgunaan hukum Gauss pada batas dielektrik asimetris di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa bila $Q_f = 0$ maka $\mathbf{D}$ pasti nol di seluruh ruang.</p>
  </details>

  <details>
  <summary><h3>C. Medan Listrik Makroskopis sebagai Rata-Rata Ruang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan medan listrik mikroskopis yang berfluktuasi tajam antar-atom dengan medan makroskopis mulus $\mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan medan makroskopis $\mathbf{E}$ dari medan mikroskopis $\mathbf{e}$ dan medan lokal $\mathbf{E}_{\mathrm{loc}}$.</p>
  <h4>Poin bahasan</h4><p>Perata-rataan ruang Lorentz pada bola mesoskopik; pemisahan skala atomik vs. kontinu; keseragaman potensial makroskopis.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}(\mathbf{r}) = \frac{1}{\Delta\tau}\int_{\Delta\tau} \mathbf{e}(\mathbf{r} + \mathbf{s})\,d^3s$ (Sumber: Jackson, 1998, Bab 6; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau perbandingan orde besar: di dalam atom medan $\mathbf{e} \sim 10^{11}\,\mathrm{V/m}$, sedangkan rata-rata makroskopis $\mathbf{E}$ biasanya $10^3$–$10^7\,\mathrm{V/m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bola rata-rata berjari-jari $10\,\mathrm{nm}$ dalam kristal NaCl memuat ribuan sel satuan sehingga fluktuasi medan antar-ion merata menjadi medan kontinu mulus $\mathbf{E}$. Latihan: Jelaskan mengapa sebuah atom tunggal di dalam bahan tidak merasakan $\mathbf{E}$ makroskopis semata.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi bobot Gaussian Lorentz secara formal.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembedaan konseptual tajam saat memasuki Bab 11 (medan lokal).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan medan listrik yang dirasakan sebuah molekul dengan medan makroskopis $\mathbf{E}$.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan $\mathbf{D}$, $\mathbf{E}$, dan $\mathbf{P}$ pada Geometri Pelat, Silinder, dan Bola</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Gauss untuk $\mathbf{D}$ pada tiga geometri bersimetri penuh tempat $\nabla\times\mathbf{P} = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\mathbf{D}$, $\mathbf{E}$, $\mathbf{P}$, dan $\sigma_b$ secara berurutan pada pelat, kabel koaksial, dan bola konsentris.</p>
  <h4>Poin bahasan</h4><p>Kesesuaian arah permukaan batas dengan garis medan; prosedur berurutan: $Q_f \to \mathbf{D} \to \mathbf{E} \to \mathbf{P} \to \sigma_b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola: $D(r) = \frac{Q_f}{4\pi r^2}$; Silinder koaksial: $D(s) = \frac{\lambda_f}{2\pi s}$; Pelat sejajar: $D = \sigma_f$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baku: (1) pastikan $\mathbf{D}$ sejajar simetri dan permukaan dielektrik, (2) cari $\mathbf{D}$ dari $Q_f$, (3) bagi dengan $\varepsilon = \varepsilon_0\varepsilon_r$ untuk $\mathbf{E}$, (4) hitung $\mathbf{P} = \mathbf{D} - \varepsilon_0\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel koaksial dengan muatan linear $\lambda_f = 10\,\mathrm{nC/m}$ dan isolasi polietilena ($\varepsilon_r = 2{,}3$) pada radius $s = 5\,\mathrm{mm}$ memiliki $D = 3{,}18\times 10^{-7}\,\mathrm{C/m}^2$ dan $E = 1{,}56\times 10^4\,\mathrm{V/m}$. Latihan: Hitung rapat muatan terikat $\sigma_b$ pada permukaan dalam isolasi jika $a = 2\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika dielektrik mengisi penuh ruang simetris atau memiliki batas sejajar ekipotensial.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perhitungan rapat energi tersimpan di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hukum Gauss untuk $\mathbf{E}$ secara langsung sebelum mengetahui muatan terikat $\sigma_b$.</p>
  </details>

  <details>
  <summary><h3>E. Sifat Tak-Konservatif Lokal vs. Konservatif Global</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana hukum $\nabla\times\mathbf{E} = 0$ tetap utuh di dalam dielektrik statis sementara $\mathbf{D}$ tidak selalu konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menentukan keberadaan potensial skalar elektrostatik $V$ di dalam bahan dielektrik.</p>
  <h4>Poin bahasan</h4><p>Keberadaan potensial $V$ sehingga $\mathbf{E} = -\nabla V$; kontinuitas $V$ melintasi antarmuka dielektrik.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla\times\mathbf{E} = 0 \Rightarrow \mathbf{E} = -\nabla V$ selalu sah pada kondisi statis, sedangkan $\mathbf{D} = -\nabla\Phi_D$ gagal bila $\nabla\times\mathbf{P} \neq 0$ (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\mathbf{E} = -\nabla V$ untuk merumuskan persamaan Poisson/Laplace dalam dielektrik (Bab 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menyelidiki bola dielektrik homogen dalam medan seragam luar, kita memecahkan persamaan Laplace untuk $V$ — bukan untuk potensial fiktif $\mathbf{D}$. Latihan: Berikan satu contoh bahan yang menghasilkan $\nabla\times\mathbf{P} \neq 0$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kondisi elektrostatika murni.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 8 dengan perumusan nilai batas di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan potensial skalar universal bagi vektor $\mathbf{D}$ di semua batas bahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Dielektrik Linear, Isotropik, Homogen (LIH), Suseptibilitas, dan Konstanta Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan hubungan konstitutif paling penting dalam elektrostatika bahan, termasuk generalisasi ke bahan anisotropik dan tak-homogen.</p>
  <details>
  <summary><h3>A. Hubungan Konstitutif Linear dan Suseptibilitas Listrik χ_e</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kesebandingan linear antara polarisasi dan medan listrik makroskopis pada medan lemah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengonversi timbal balik antara $\chi_e$, $\varepsilon_r$, dan $\varepsilon$.</p>
  <h4>Poin bahasan</h4><p>Persamaan $\mathbf{P} = \varepsilon_0\chi_e\mathbf{E}$; hubungan $\mathbf{D} = \varepsilon\mathbf{E}$; besaran tak berdimensi $\chi_e$ dan $\varepsilon_r$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{P} = \varepsilon_0\chi_e\mathbf{E}$; $\mathbf{D} = \varepsilon_0(1+\chi_e)\mathbf{E} = \varepsilon_0\varepsilon_r\mathbf{E} = \varepsilon\mathbf{E}$; $\varepsilon_r = 1 + \chi_e$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan medan di bawah ambang nonlinearitas, (2) tentukan $\chi_e = \varepsilon_r - 1$, (3) hitung $\mathbf{P} = \varepsilon_0\chi_e\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kaca kuarsa dengan $\varepsilon_r = 3{,}8$, suseptibilitas listriknya adalah $\chi_e = 2{,}8$, sehingga polarisasi menyumbang $2{,}8/3{,}8 \approx 73{,}7\%$ dari besar vektor $\mathbf{D}$. Latihan: Hitung fraksi $\mathbf{P}/\mathbf{D}$ untuk bahan dengan $\varepsilon_r = 80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk bahan ferroelektrik (Buku 12) atau medan optik laser ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan persamaan Maxwell dalam bahan untuk seluruh Bab 10–18.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan angka $1$ dalam hubungan $\varepsilon_r = 1 + \chi_e$ atau memberi satuan pada $\varepsilon_r$.</p>
  </details>

  <details>
  <summary><h3>B. Definisi Tiga Syarat: Linear, Isotropik, dan Homogen (LIH)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga sifat material secara tegas beserta konsekuensi matematis bila salah satunya dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mendiagnosis jenis penyimpangan dari sifat LIH pada contoh bahan rekayasa nyata.</p>
  <h4>Poin bahasan</h4><p>Linear ($\varepsilon$ bebas $E$), Isotropik ($\varepsilon$ skalar tak bergantung arah), Homogen ($\varepsilon$ tak bergantung posisi $\mathbf{r}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika LIH dilanggar: nonlinear $\varepsilon(E)$; anisotropik $\varepsilon_{ij}$; tak-homogen $\varepsilon(\mathbf{r})$ (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga uji: (1) apakah menggandakan $E$ menggandakan $P$? (2) apakah memutar sampel mengubah $\varepsilon_r$? (3) apakah menggeser titik ukur mengubah $\varepsilon_r$?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kaca kuarsa amorf bersifat LIH; kristal kalsit bersifat linear-homogen tetapi anisotropik; atmosfer bumi bersifat linear-isotropik tetapi tak-homogen ($\varepsilon_r(z)$). Latihan: Klasifikasikan bahan komposit serat-kaca/epoksi terhadap ketiga syarat LIH.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat dispersi waktu (memori temporal, dibahas di Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menentukan validitas penyederhanaan $\rho_b = 0$ (subbab C).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kata *homogen* dengan *isotropik*.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Muatan Terikat Volume dalam Dielektrik LIH</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa di dalam dielektrik LIH, rapat muatan terikat volume sebanding dengan rapat muatan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f$ dan menafsirkan mengapa $\rho_b = 0$ bila $\rho_f = 0$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathbf{P} = \varepsilon_0\chi_e\mathbf{E} = \frac{\chi_e}{1+\chi_e}\mathbf{D}$ ke dalam $\rho_b = -\nabla\cdot\mathbf{P}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f = -\left(1 - \frac{1}{\varepsilon_r}\right)\rho_f$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) anggap $\chi_e$ konstan sehingga boleh keluar dari operator divergensi, (2) gunakan $\nabla\cdot\mathbf{D} = \rho_f$, (3) interpretasikan reduksi muatan neto $\rho = \rho_f/\varepsilon_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah ion bebas $+e$ yang terendam dalam air ($\varepsilon_r = 80$) segera dilingkungi muatan terikat efektif sebesar $q_b = -(79/80)e = -0{,}9875e$, menyisakan muatan tampak neto hanya $+e/80$. Latihan: Hitung $\rho_b$ jika bahan tak-homogen sehingga $\nabla\chi_e \neq 0$ (muncul suku tambahan $-\varepsilon_0\mathbf{E}\cdot\nabla\chi_e$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila bahan homogen ($\nabla\chi_e = 0$).</p>
  <h4>Keterkaitan</h4><p>Langsung menjelaskan reduksi gaya Coulomb pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\rho_b = 0$ tetap benar di dalam bahan dielektrik gradasi (*graded permittivity*).</p>
  </details>

  <details>
  <summary><h3>D. Tensor Permitivitas untuk Dielektrik Anisotropik</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi permitivitas skalar menjadi matriks simetris $3\times 3$ pada kristal non-kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan hubungan komponen $D_i = \sum_j \varepsilon_{ij} E_j$ pada sumbu utama kristal.</p>
  <h4>Poin bahasan</h4><p>Simetri $\varepsilon_{ij} = \varepsilon_{ji}$ (dari kekekalan energi elektrostatik); kristal uniaxialis ($\varepsilon_1 = \varepsilon_2 \neq \varepsilon_3$) dan biaxialis.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_i = \sum_{j=1}^3 \varepsilon_{ij} E_j$, dengan $\varepsilon_{ij} = \varepsilon_0(\delta_{ij} + \chi_{e,ij})$ (Sumber: Jackson, 1998, Bab 4; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasikan vektor $\mathbf{E}$ ke kerangka sumbu utama, kalikan tiap komponen dengan $\varepsilon_x, \varepsilon_y, \varepsilon_z$, lalu hitung sudut deviasi antara $\mathbf{D}$ dan $\mathbf{E}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kalsit uniaxialis ($n_o = 1{,}658$, $n_e = 1{,}486$), $\varepsilon_{\perp} = 2{,}75$ berbeda dari $\varepsilon_\parallel = 2{,}21$, sehingga $\mathbf{D}$ umumnya tidak sejajar $\mathbf{E}$. Latihan: Tunjukkan bahwa $\mathbf{D}\parallel\mathbf{E}$ hanya terjadi jika $\mathbf{E}$ berada di sepanjang salah satu sumbu utama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas medium gyrotropik/magneto-optik dengan bagian anti-simetris.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tensor polarisabilitas mikroskopis Bab 3E ke besaran makroskopis.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mathbf{D}$ dan $\mathbf{E}$ selalu searah pada semua padatan kristal.</p>
  </details>

  <details>
  <summary><h3>E. Dielektrik Tak-Homogen dan Persamaan Poisson Umum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial potensial untuk medium dengan permitivitas berubah terhadap posisi $\varepsilon(\mathbf{r})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $\nabla\cdot(\varepsilon\nabla V) = -\rho_f$ dan membedakannya dari bentuk homogen $\nabla^2 V = -\rho_f/\varepsilon$.</p>
  <h4>Poin bahasan</h4><p>Aturan rantai divergensi $\varepsilon\nabla^2 V + \nabla\varepsilon\cdot\nabla V = -\rho_f$; pemunculan muatan terikat ruang akibat gradasi $\nabla\varepsilon$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nabla\cdot\left[\varepsilon(\mathbf{r})\nabla V\right] = -\rho_f(\mathbf{r})$ (Sumber: Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\mathbf{D} = -\varepsilon(\mathbf{r})\nabla V$ ke dalam $\nabla\cdot\mathbf{D} = \rho_f$; gunakan $\nabla^2 V = -\rho_f/\varepsilon$ hanya bila $\nabla\varepsilon = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kabel tegangan tinggi berisolasi gradasi (*capacitively graded insulation*), variasi $\varepsilon_r(r) \propto 1/r$ meratakan medan listrik radial sehingga mencegah tembus dini di dekat konduktor inti. Latihan: Buktikan bahwa jika $\varepsilon(r) = k/r$ di ruang bebas muatan, besar medan $E(r)$ menjadi konstan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode elemen hingga (FEM) untuk penyelesaian numerik 3D.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam perancangan isolasi peralatan listrik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan fungsi $\varepsilon(\mathbf{r})$ dari dalam operator divergensi.</p>
  </details>

  <details>
  <summary><h3>F. Dielektrik Nonlinear dan Pendahuluan Suseptibilitas Orde Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas berlakunya hubungan linear dan menuliskan ekspansi deret Taylor polarisasi terhadap medan kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memaknai suku $\chi^{(2)}$ dan $\chi^{(3)}$ serta batas simetri inversi kristal.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $P_i = \varepsilon_0(\chi^{(1)} E + \chi^{(2)} E^2 + \chi^{(3)} E^3 + \cdots)$; hilangnya $\chi^{(2)}$ pada bahan bersimetri inversi.</p>
  <h4>Definisi &amp; notasi</h4><p>$P = \varepsilon_0\left(\chi^{(1)} E + \chi^{(2)} E^2 + \chi^{(3)} E^3 + \cdots\right)$ (Sumber: Zangwill, 2013, Bab 6; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji simetri inversi $\mathbf{E} \to -\mathbf{E}$: bila polarisasi harus berbalik $\mathbf{P} \to -\mathbf{P}$, maka seluruh koefisien orde genap ($\chi^{(2)}, \chi^{(4)}, \dots$) wajib nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kaca amorf dan gas memiliki simetri inversi sehingga nonlinearitas terendahnya adalah orde tiga ($\chi^{(3)}$, efek Kerr), sedangkan kristal non-sentrosimetris dapat menghasilkan $\chi^{(2)}$. Latihan: Jelaskan orde magnitude perbandingan $\chi^{(2)} E$ terhadap $\chi^{(1)}$ jika $E \ll E_{\mathrm{atom}} \sim 10^{11}\,\mathrm{V/m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencampuran frekuensi optik (SHG/THG) atau histeresis ferroelektrik (Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menutup cakupan konstitutif statis sebelum menerapkan hukum batas di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bahan dielektrik mampu menghasilkan efek orde dua $\chi^{(2)}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hukum Coulomb dan Masalah Nilai Batas di Antarmuka Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum Gauss makroskopis untuk merumuskan hukum Coulomb di dalam medium dielektrik, syarat batas antarmuka, pembiasan garis medan, serta masalah nilai batas klasik.</p>
  <details>
  <summary><h3>A. Hukum Coulomb dan Perisai Muatan dalam Medium Dielektrik Tak Hingga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan reduksi gaya elektrostatik dua muatan titik yang terendam dalam medium LIH tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung gaya Coulomb di dalam medium dielektrik beserta faktor perisai $\varepsilon_r$.</p>
  <h4>Poin bahasan</h4><p>Reduksi muatan efektif $q_{\mathrm{eff}} = q/\varepsilon_r$; gaya $F = F_0/\varepsilon_r$; konsekuensi bagi pelarutan garam ionik dalam air.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{F} = \frac{1}{4\pi\varepsilon_0\varepsilon_r}\frac{q_1 q_2}{r^2}\hat{\mathbf{r}} = \frac{\mathbf{F}_{\mathrm{vakum}}}{\varepsilon_r}$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan medium LIH mengisi seluruh ruang tanpa batas dekat, (2) hitung gaya Coulomb vakum $F_0$, (3) bagi dengan $\varepsilon_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua muatan elementer $+e$ dan $-e$ terpisah $r = 1\,\mathrm{nm}$ mengalami gaya tarik $F_0 = 2{,}307\times 10^{-10}\,\mathrm{N}$ di vakum, tetapi turun menjadi $F = 2{,}884\times 10^{-12}\,\mathrm{N}$ di air ($\varepsilon_r = 80$). Latihan: Jelaskan mengapa kristal NaCl mudah larut dalam air tetapi sukar larut dalam minyak nonpolar ($\varepsilon_r \approx 2{,}2$).</p>
  <h4>Batas Cakupan</h4><p>Gagal bila salah satu muatan berada sangat dekat dengan antarmuka dielektrik lain atau rongga atomik.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teorema muatan terikat $\rho_b = -(1 - 1/\varepsilon_r)\rho_f$ dari Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $\mathbf{F} = q_1 q_2/(4\pi\varepsilon_0\varepsilon_r r^2)$ pada dua muatan yang dipisahkan slab dielektrik tipis.</p>
  </details>

  <details>
  <summary><h3>B. Syarat Batas Komponen Normal D dan Tangensial E</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat batas universal di bidang antarmuka dua dielektrik menggunakan kotak Gauss pipih dan lintasan tertutup Amperian-elektrostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan dan menerapkan keempat syarat batas elektrostatik pada antarmuka dua bahan dielektrik.</p>
  <h4>Poin bahasan</h4><p>Kontinuitas $V$; kontinuitas komponen tangensial $E_{1,\parallel} = E_{2,\parallel}$; diskontinuitas $D_{1,\perp} - D_{2,\perp} = \sigma_f$; diskontinuitas $E_{1,\perp} - E_{2,\perp} = (\sigma_f + \sigma_b)/\varepsilon_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{1,\perp} - D_{2,\perp} = \sigma_f$; $\mathbf{E}_{1,\parallel} = \mathbf{E}_{2,\parallel}$; $V_1 = V_2$ di antarmuka (Sumber: Griffiths, 2023, Bab 4; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan normal satuan $\hat{\mathbf{n}}$ dari medium 2 ke medium 1, (2) bila tak ada muatan bebas di antarmuka ($\sigma_f = 0$), pakai $\varepsilon_1 E_{1,\perp} = \varepsilon_2 E_{2,\perp}$ dan $E_{1,\parallel} = E_{2,\parallel}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika antarmuka kaca ($\varepsilon_{r1} = 4$) dan udara ($\varepsilon_{r2} = 1$) bebas muatan ($\sigma_f = 0$) diberi medan tegak lurus di dalam kaca $E_1 = 2{,}5\times 10^4\,\mathrm{V/m}$, maka medan di dalam udara melonjak empat kali lipat menjadi $E_2 = 1{,}0\times 10^5\,\mathrm{V/m}$. Latihan: Jelaskan bahaya rongga udara mikro di dalam isolasi kabel tegangan tinggi berdasarkan hasil ini.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi elektrostatika tanpa arus permukaan konduktif.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi hukum pembiasan garis medan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $E_{1,\perp} = E_{2,\perp}$ atau $D_{1,\parallel} = D_{2,\parallel}$ di antarmuka dua dielektrik.</p>
  </details>

  <details>
  <summary><h3>C. Hukum Pembiasan Garis Medan Listrik di Antarmuka</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan sudut tangen antara garis medan listrik di kedua sisi antarmuka dielektrik bebas muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung arah dan besar vektor medan yang menembus bidang batas miring.</p>
  <h4>Poin bahasan</h4><p>Perbandingan $\tan\theta_1 / \tan\theta_2 = \varepsilon_1 / \varepsilon_2$; pembelokan menjauhi normal saat memasuki bahan $\varepsilon_r$ lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_{r1}}{\varepsilon_{r2}}$ (dengan $\theta_k$ sudut terhadap garis normal) (Sumber: Griffiths, 2023, Bab 4; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) uraikan $\mathbf{E}_1$ menjadi $E_{1,\perp} = E_1\cos\theta_1$ dan $E_{1,\parallel} = E_1\sin\theta_1$, (2) pakai $E_{2,\parallel} = E_{1,\parallel}$ dan $E_{2,\perp} = (\varepsilon_{r1}/\varepsilon_{r2}) E_{1,\perp}$, (3) hitung $\theta_2 = \arctan(E_{2,\parallel}/E_{2,\perp})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Garis medan memasuki dielektrik $\varepsilon_{r2} = 3$ dari udara ($\varepsilon_{r1} = 1$) pada sudut $\theta_1 = 45^\circ$ akan dibiaskan menjadi $\theta_2 = \arctan(3\tan 45^\circ) = 71{,}57^\circ$ (menjauhi normal). Latihan: Tentukan perbandingan besar $E_2/E_1$ pada kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila $\sigma_f = 0$ di permukaan batas.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari hukum Snell gelombang optik yang menggunakan sinus sudut; ini murni elektrostatika.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\sin\theta$ alih-alih $\tan\theta$ pada pembiasan garis medan elektrostatik.</p>
  </details>

  <details>
  <summary><h3>D. Bola Dielektrik LIH dalam Medan Listrik Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan Laplace $\nabla^2 V = 0$ dalam koordinat bola untuk bola dielektrik di dalam medan luar $\mathbf{E}_0 = E_0\hat{\mathbf{z}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan medan seragam internal $\mathbf{E}_{\mathrm{dalam}}$ dan momen dipol efektif bola dielektrik.</p>
  <h4>Poin bahasan</h4><p>Ekspansi polinomial Legendre $l = 1$; syarat batas $V$ dan $\varepsilon\partial V/\partial r$ di $r = a$; medan terreduksi seragam di dalam bola.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{dalam}} = \frac{3}{\varepsilon_r + 2}\mathbf{E}_0$; momen dipol total $\mathbf{p} = 4\pi\varepsilon_0 a^3 \frac{\varepsilon_r - 1}{\varepsilon_r + 2}\mathbf{E}_0$ (Sumber: Griffiths, 2023, Bab 4; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan: (1) tulis $V_{\mathrm{in}} = Ar\cos\theta$ dan $V_{\mathrm{out}} = -E_0 r\cos\theta + (B/r^2)\cos\theta$, (2) samakan $V$ dan $\varepsilon\partial_r V$ di $r = a$, (3) selesaikan $A$ dan $B$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bola kaca ($\varepsilon_r = 4$) di udara dalam medan $E_0 = 1000\,\mathrm{V/m}$ merasakan medan internal seragam $E_{\mathrm{in}} = (3/6)\times 1000 = 500\,\mathrm{V/m}$, tepat separuh medan luar. Latihan: Periksa limit $\varepsilon_r \to \infty$ dan bandingkan dengan bola konduktor.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bola LIH tunggal tanpa interaksi bola tetangga.</p>
  <h4>Keterkaitan</h4><p>Rumus faktor $(\varepsilon_r - 1)/(\varepsilon_r + 2)$ menggemakan bentuk Clausius–Mossotti pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor $3/(\varepsilon_r + 2)$ dan mengira medan internal bola sama dengan $E_0/\varepsilon_r$.</p>
  </details>

  <details>
  <summary><h3>E. Metode Muatan Bayangan pada Antarmuka Dielektrik Planar</h3></summary>
  <p><strong>Catatan:</strong> Menentukan medan akibat muatan titik $q$ di depan setengah-ruang dielektrik datar menggunakan satu muatan bayangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung muatan bayangan $q'$ dan gaya tarik/tolak muatan $q$ terhadap dinding dielektrik.</p>
  <h4>Poin bahasan</h4><p>Konfigurasi dua wilayah: $q$ di medium 1 ($\varepsilon_1$) berjarak $d$ dari medium 2 ($\varepsilon_2$); dua potensial efektif $V_1$ (dengan $q'$) dan $V_2$ (dengan $q''$).</p>
  <h4>Definisi &amp; notasi</h4><p>$q' = -\frac{\varepsilon_2 - \varepsilon_1}{\varepsilon_2 + \varepsilon_1} q$; $q'' = \frac{2\varepsilon_2}{\varepsilon_2 + \varepsilon_1} q$ (dengan $V_2 = \frac{1}{4\pi\varepsilon_2}\frac{q''}{r_+}$); gaya $F = \frac{qq'}{4\pi\varepsilon_1(2d)^2}$ (Sumber: Griffiths, 2023, Bab 4; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah muatan $q$ tertarik ($\varepsilon_2 \gt \varepsilon_1$) atau tertolak ($\varepsilon_2 \lt \varepsilon_1$), (2) hitung $q'$, (3) evaluasi gaya Coulomb di dalam medium 1 pada jarak $2d$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Muatan $+q$ di udara ($\varepsilon_1 = \varepsilon_0$) berjarak $d$ dari lempeng air ($\varepsilon_{r2} = 80$) melihat bayangan $q' = -(79/81)q \approx -0{,}975q$, hampir sekuat bayangan pada cermin logam sempurna! Latihan: Tentukan tanda gaya jika muatan $+q$ berada di dalam air dekat permukaan udara.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk batas bidang datar tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mekanisme gaya polarisasi permukaan tanpa menghitung integral $\sigma_b$ secara eksplisit.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan muatan bayangan $q'$ di dalam perhitungan medan wilayah 2 (yang seharusnya memakai $q''$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Medan Lokal Lorentz dan Rongga Bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini memecahkan jurang antara medan makroskopis rata-rata $\mathbf{E}$ dan medan lokal sesungguhnya $\mathbf{E}_{\mathrm{loc}}$ yang dirasakan satu molekul di dalam dielektrik padat atau cair.</p>
  <details>
  <summary><h3>A. Mengapa Medan Lokal Berbeda dari Medan Makroskopis?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis mengapa sebuah atom tidak merasakan rata-rata medan yang sudah mencakup kontribusi singular dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan konsep pengecualian dipol sendiri (*self-field exclusion*) dalam perata-rataan makroskopis.</p>
  <h4>Poin bahasan</h4><p>Perbedaan medan rata-rata $\mathbf{E}$ (termasuk rata-rata dipol sendiri) vs. $\mathbf{E}_{\mathrm{loc}}$ (hanya dari sumber luar dan semua dipol **lain**).</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{loc}} = \mathbf{E}_0 + \mathbf{E}_{\mathrm{dep}} + \mathbf{E}_{\mathrm{cavity}} + \mathbf{E}_{\mathrm{near}}$ (Sumber: Kittel, 2005, Bab 16; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gas encer (jarak antar-molekul besar, $\mathbf{E}_{\mathrm{loc}} \approx \mathbf{E}$) terhadap padatan/cairan rapat ($\mathbf{E}_{\mathrm{loc}} \gt \mathbf{E}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada gas nitrogen bertekanan $1\,\mathrm{atm}$, koreksi medan lokal hanya orde $10^{-4}$, tetapi pada kristal ionik atau cairan rapat koreksinya dapat memperbesar polarisasi hingga puluhan persen. Latihan: Sebutkan empat komponen penyusun medan lokal Lorentz.</p>
  <h4>Batas Cakupan</h4><p>Belum mengulas medan reaksi spesifik molekul polar (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjembatani definisi $\mathbf{E}$ (Bab 8C) menuju persamaan Clausius–Mossotti (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan medan atom itu sendiri ke dalam rumus $\mathbf{p} = \alpha \mathbf{E}_{\mathrm{loc}}$.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi Rongga Bola Lorentz</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan eksperimen pikiran Lorentz: membuang semua molekul di dalam bola imajiner mesoskopik $R$ di sekitar molekul uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memisahkan kontribusi medium luar (kontinu) dari dipol-dipol diskret di dalam rongga.</p>
  <h4>Poin bahasan</h4><p>Ukuran bola rongga: $a_{\mathrm{atom}} \ll R \ll L_{\mathrm{makro}}$; permukaan batas rongga membawa rapat muatan terikat $\sigma_b = \mathbf{P}\cdot(-\hat{\mathbf{r}}) = -P\cos\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{loc}} = \mathbf{E} + \mathbf{E}_{\mathrm{Lorentz}} + \mathbf{E}_{\mathrm{near}}$, dengan $\mathbf{E}_{\mathrm{Lorentz}} = -\mathbf{E}_{\mathrm{bola}}$ (Sumber: Kittel, 2005, Bab 16; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan tanda normal permukaan rongga: normal keluar dari dielektrik mengarah **masuk** ke dalam rongga, membalik tanda $\sigma_b$ dibandingkan bola padat Bab 7E.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Karena muatan permukaan dinding rongga berlawanan tanda terhadap bola padat berpolarisasi seragam, maka medan yang ditimbulkan dinding rongga justru searah dengan $\mathbf{P}$ dan memperkuat medan lokal. Latihan: Gambar tanda $+$ dan $-$ pada dinding bola rongga bila $\mathbf{P}$ mengarah ke atas.</p>
  <h4>Batas Cakupan</h4><p>Mengharuskan polarisasi $\mathbf{P}$ seragam di seluruh volume rongga.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali hasil bola terpolarisasi seragam Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menggambar tanda muatan permukaan rongga sama persis dengan tanda permukaan bola dielektrik padat.</p>
  </details>

  <details>
  <summary><h3>C. Penurunan Medan Rongga E_Lorentz = P / (3ε_0)</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan secara langsung kontribusi muatan permukaan rongga $\sigma_b = -P\cos\theta$ di pusat rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan $\mathbf{E}_{\mathrm{Lorentz}} = +\frac{\mathbf{P}}{3\varepsilon_0}$ secara eksak dalam koordinat bola.</p>
  <h4>Poin bahasan</h4><p>Elemen luas $da = R^2\sin\theta\,d\theta\,d\phi$; proyeksi sumbu $z$ memberi $\cos^2\theta$; integral $\int_0^\pi \cos^2\theta\sin\theta\,d\theta = 2/3$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\mathrm{Lorentz}} = \frac{1}{4\pi\varepsilon_0}\int_0^\pi \frac{(P\cos\theta)\cos\theta}{R^2}(2\pi R^2\sin\theta\,d\theta) = \frac{P}{3\varepsilon_0}$ (Sumber: Kittel, 2005, Bab 16; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan jari-jari $R$ saling meniadakan ($R^2/R^2 = 1$), (2) verifikasi komponen $x,y$ nol karena simetri azimut, (3) evaluasi integral $\int_{-1}^1 u^2\,du = 2/3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dielektrik berpolarisasi $P = 1{,}0\times 10^{-5}\,\mathrm{C/m}^2$, tambahan medan rongga bernilai $P/(3\varepsilon_0) \approx 3{,}76\times 10^5\,\mathrm{V/m}$. Latihan: Buktikan bahwa $\mathbf{E}_{\mathrm{Lorentz}}$ tidak bergantung pada jari-jari rongga $R$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk rongga berbentuk bola (geometri jarum atau pelat pipih menghasilkan faktor depolarisasi berbeda).</p>
  <h4>Keterkaitan</h4><p>Suku inti dalam rumus medan lokal subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memperoleh tanda negatif $-\mathbf{P}/(3\varepsilon_0)$ karena keliru arah gaya dari $\sigma_b$.</p>
  </details>

  <details>
  <summary><h3>D. Bukti Hilangnya Medan Dipol Tetangga (E_near = 0) pada Kisi Kubik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa penjumlahan medan dari seluruh dipol diskret identik di dalam rongga bola tepat nol untuk simetri kubik sederhana, BCC, dan FCC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memeriksa simetri kristal mana yang menjamin $\mathbf{E}_{\mathrm{near}} = 0$.</p>
  <h4>Poin bahasan</h4><p>Rumus penjumlahan kisi $\sum_j \frac{3(\mathbf{p}\cdot\mathbf{r}_j)\mathbf{r}_j - r_j^2\mathbf{p}}{r_j^5}$; simetri pertukaran sumbu $x \leftrightarrow y \leftrightarrow z$ sehingga $\sum x_j^2/r_j^5 = \frac{1}{3}\sum r_j^2/r_j^5$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{near}} = 0$ untuk kisi kubik (SC, BCC, FCC) dan medium isotropik tak berkorelasi (Sumber: Kittel, 2005, Bab 16; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa syarat: semua situs kisi ekivalen dan dipol seragam $\mathbf{p}_j = \mathbf{p}$; jumlahkan simetri kuadrat koordinat $x^2 + y^2 + z^2 = r^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal intan, argon padat (FCC), dan garam NaCl (FCC dengan dua basis), $\mathbf{E}_{\mathrm{near}} = 0$ di setiap situs atom/ion sehingga rumus Lorentz berlaku akurat. Latihan: Jelaskan mengapa pada kristal tetragonal memanjang ($c \neq a$), $\mathbf{E}_{\mathrm{near}}$ umumnya tidak nol.</p>
  <h4>Batas Cakupan</h4><p>Gagal bila terdapat korelasi orientasi jarak dekat kuat (seperti ikatan hidrogen pada air cair).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan syarat sahnya relasi Clausius–Mossotti (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Mengklaim $\mathbf{E}_{\mathrm{near}} = 0$ selalu benar untuk semua struktur kristal padat tanpa memandang simetri.</p>
  </details>

  <details>
  <summary><h3>E. Rumus Medan Lokal Lorentz Lengkap dan Faktor Penguatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kontribusi menjadi hubungan $\mathbf{E}_{\mathrm{loc}} = \mathbf{E} + \mathbf{P}/(3\varepsilon_0) = \frac{\varepsilon_r + 2}{3}\mathbf{E}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rasio penguatan medan lokal terhadap medan makroskopis untuk berbagai nilai $\varepsilon_r$.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathbf{P} = \varepsilon_0(\varepsilon_r - 1)\mathbf{E}$ ke dalam medan Lorentz; perbandingan dengan medan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{loc}} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0} = \frac{\varepsilon_r + 2}{3}\mathbf{E}$ (Sumber: Kittel, 2005, Bab 16; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) masukkan $\mathbf{P} = \varepsilon_0(\varepsilon_r - 1)\mathbf{E}$, (2) sederhanakan $1 + (\varepsilon_r - 1)/3 = (\varepsilon_r + 2)/3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk argon cair ($\varepsilon_r = 1{,}504$), $\mathbf{E}_{\mathrm{loc}}/\mathbf{E} = 3{,}504/3 \approx 1{,}168$ ($16{,}8\%$ lebih kuat dari medan makroskopis). Untuk kaca ($\varepsilon_r = 4$), rasionya tepat $2{,}0$. Latihan: Hitung rasio $\mathbf{E}_{\mathrm{loc}}/\mathbf{E}$ pada $\varepsilon_r = 10$ dan diskusikan apakah nilainya masuk akal jika $\varepsilon_r = 80$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bahan nonpolar isotropik atau kristal kubik tanpa korelasi polar kuat.</p>
  <h4>Keterkaitan</h4><p>Masukan langsung untuk menurunkan Clausius–Mossotti di Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan $\mathbf{E}_{\mathrm{loc}}$ lebih kecil daripada $\mathbf{E}$ karena efek perisai dielektrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Persamaan Clausius–Mossotti dan Lorentz–Lorenz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan secara kuantitatif sifat mikroskopis ($N, \alpha$) dengan besaran makroskopis terukur ($\varepsilon_r$ atau indeks bias $n$), beserta fenomena batas katastrof polarisasi.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan Clausius–Mossotti</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan $\mathbf{P} = N\alpha\mathbf{E}_{\mathrm{loc}}$ dengan medan lokal Lorentz untuk memperoleh relasi Clausius–Mossotti dalam satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menurunkan dan membalikkan rumus Clausius–Mossotti untuk mencari $\varepsilon_r$ dari $(N, \alpha)$ maupun sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Substitusi $\mathbf{E}_{\mathrm{loc}} = \frac{\varepsilon_r+2}{3}\mathbf{E}$ dan $\mathbf{P} = \varepsilon_0(\varepsilon_r - 1)\mathbf{E}$; penghapusan $\mathbf{E}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{N\alpha}{3\varepsilon_0}$ (SI) (Sumber: Clausius, 1879; Mossotti, 1850; Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi $\alpha$: (1) ukur $\varepsilon_r$ dan kerapatan massa $\rho$, (2) hitung $N = \rho N_A/M$, (3) evaluasi $\alpha = \frac{3\varepsilon_0}{N}\frac{\varepsilon_r - 1}{\varepsilon_r + 2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Argon cair memiliki $\varepsilon_r = 1{,}504$ dan $N = 2{,}11\times 10^{28}\,\mathrm{m}^{-3}$, menghasilkan $\alpha = 1{,}811\times 10^{-40}\,\mathrm{C\cdot m^2/V}$ (atau volume polarisabilitas $\alpha/(4\pi\varepsilon_0) = 1{,}627\times 10^{-30}\,\mathrm{m}^3$). Latihan: Hitung kembali $\varepsilon_r$ gas argon pada STP ($N = 2{,}687\times 10^{25}\,\mathrm{m}^{-3}$) dengan $\alpha$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak akurat untuk cairan polar berikatan hidrogen (ditinjau di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Menjadi puncak penggabungan Bagian Mikroskopis dan Makroskopis buku ini.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor $3$ pada penyebut atau mencampur bentuk SI dan CGS ($4\pi/3$).</p>
  </details>

  <details>
  <summary><h3>B. Limit Gas Encer vs. Koreksi Rapat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bagaimana Clausius–Mossotti tereduksi menjadi relasi linear sederhana $\varepsilon_r - 1 \approx N\alpha/\varepsilon_0$ pada tekanan rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memperkirakan ambang densitas tempat koreksi medan lokal mulai signifikan ($\gt 1\%$).</p>
  <h4>Poin bahasan</h4><p>Limit $N\alpha/(3\varepsilon_0) \ll 1 \Rightarrow \varepsilon_r + 2 \approx 3$; perbandingan galat model linear sederhana vs. Clausius–Mossotti.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gas encer: $\varepsilon_r - 1 \approx \frac{N\alpha}{\varepsilon_0}$, atau refraktivitas molar $A = \frac{N_A \alpha}{3\varepsilon_0}$ (Sumber: Kittel, 2005, Bab 16; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih relatif $(1 + \chi_e/3)$ terhadap $1$: koreksi melewati $1\%$ ketika $\varepsilon_r \gt 1{,}03$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Udara pada $1\,\mathrm{atm}$ memiliki $\varepsilon_r \approx 1{,}00059$, sehingga galat aproksimasi linear kurang dari $0{,}02\%$. Sebaliknya pada gas $\mathrm{N}_2$ bertekanan $1000\,\mathrm{atm}$ atau argon cair, koreksi Clausius–Mossotti wajib digunakan. Latihan: Tentukan nilai $\varepsilon_r$ saat aproksimasi linear menyimpang $5\%$ dari Clausius–Mossotti.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk molekul nonpolar atau frekuensi tinggi di atas relaksasi orientasional.</p>
  <h4>Keterkaitan</h4><p>Memperjelas kapan buku teks fisika dasar memakai $\chi_e = N\alpha/\varepsilon_0$.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus gas encer $\varepsilon_r - 1 = N\alpha/\varepsilon_0$ untuk kristal padat atau cairan rapat.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Lorentz–Lorenz pada Frekuensi Optik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan indeks bias optik $n$ dengan polarisabilitas elektronik melalui hubungan Maxwell nonmagnetik $\varepsilon_r(\omega) = n^2(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung indeks bias suatu bahan dari massa jenis dan polarisabilitas elektronik molekulnya.</p>
  <h4>Poin bahasan</h4><p>Bentuk optik Lorentz–Lorenz; refraktivitas molar konstan lintas fasa gas–cair; dominasi $\alpha_e$ pada frekuensi tampak.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{n^2 - 1}{n^2 + 2} = \frac{N\alpha_e}{3\varepsilon_0}$ (Sumber: Kittel, 2005, Bab 16; Jackson, 1998, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan bahan nonmagnetik ($\mu_r \approx 1$) dan transparan di frekuensi ukur, (2) substitusikan $\varepsilon_r = n^2$, (3) hitung refraktivitas molar $R_M = \frac{M}{\rho}\frac{n^2 - 1}{n^2 + 2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Apabila uap dan cairan nonpolar memiliki $\alpha_e$ sama, maka nilai $\frac{1}{\rho}\frac{n^2 - 1}{n^2 + 2}$ hampir identik antara fasa gas ($n \approx 1{,}0003$) dan fasa cair ($n \approx 1{,}23$ untuk argon cair). Latihan: Prediksi indeks bias suatu cairan jika $\rho$ meningkat $5\%$ akibat pendinginan.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku dekat pita serapan resonansi ketika $n$ bernilai kompleks ($\tilde{n} = n + ik$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 (polarisabilitas elektronik) dengan optika gelombang elektromagnetik.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai indeks bias optik $n^2$ untuk memprediksi konstanta dielektrik statis cairan polar.</p>
  </details>

  <details>
  <summary><h3>D. Aditivitas Polarisabilitas Campuran dan Padatan Ionik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Clausius–Mossotti ke bahan multikomponen (mis. NaCl dengan $\alpha_+ + \alpha_-$ atau campuran gas ideal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjumlahkan kontribusi $N_j \alpha_j$ setiap jenis ion atau spesies molekul.</p>
  <h4>Poin bahasan</h4><p>Hukum aditivitas Lorentz; $\sum_j N_j \alpha_j$; ekstraksi polarisabilitas ion individual dari seri kristal alkali halida.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{1}{3\varepsilon_0}\sum_j N_j \alpha_j$ (Sumber: Kittel, 2005, Bab 16; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) tentukan densitas masing-masing subkisi $N_j$, (2) kalikan dengan $\alpha_j$, (3) jumlahkan sebelum menyelesaikan $\varepsilon_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk kristal NaCl kubik, kerapatan pasangan ion adalah $N$ sehingga suku kanan memuat $N(\alpha_{\mathrm{Na}^+} + \alpha_{\mathrm{Cl}^-})/(3\varepsilon_0)$. Dengan membandingkan pasangan NaCl, KCl, NaBr, dan KBr, selisih $\alpha_{\mathrm{K}^+} - \alpha_{\mathrm{Na}^+}$ konsisten lintas garam. Latihan: Tulis rumus untuk campuran dua gas nonpolar dengan fraksi mol $x_1, x_2$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan polarisabilitas ion tidak terganggu drastis oleh lingkungan kimia tetangganya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode analisis keramik komposit dielektrik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai $\varepsilon_{r,j}$ secara langsung alih-alih menjumlahkan suku $N_j\alpha_j$.</p>
  </details>

  <details>
  <summary><h3>E. Katastrof Polarisasi (Mosotti Catastrophe) Menuju Ferroelektrik</h3></summary>
  <p><strong>Catatan:</strong> Membedah singularitas matematis $\varepsilon_r \to \infty$ saat $N\alpha/(3\varepsilon_0) \to 1$ sebagai petunjuk fisis munculnya polarisasi spontan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan makna fisis divergensi Clausius–Mossotti dan batas stabilitas keadaan paraelektrik.</p>
  <h4>Poin bahasan</h4><p>Penulisan ulang $\varepsilon_r = \frac{1 + 2y}{1 - y}$ dengan $y = N\alpha/(3\varepsilon_0)$; divergensi di $y = 1$; umpan balik positif medan lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r = 1 + \frac{N\alpha/\varepsilon_0}{1 - N\alpha/(3\varepsilon_0)}$; singularitas pada $T_C$ ketika $\frac{N\alpha(T_C)}{3\varepsilon_0} = 1$ (Sumber: Kittel, 2005, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kestabilan: bila $y = N\alpha/(3\varepsilon_0)$ mendekati $1$, sedikit fluktuasi medan lokal langsung menginduksi polarisasi raksasa yang saling menguatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kristal kubik $\mathrm{BaTiO}_3$ di atas suhu Curie $T_C$, ketergantungan polarisabilitas efektif terhadap suhu menghasilkan perilaku Curie–Weiss $\chi_e \propto 1/(T - T_C)$ sebagai pendahuluan transisi ferroelektrik. Latihan: Hitung nilai $\varepsilon_r$ bila $y = 0{,}95$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termodinamika Landau atau domain histeresis ferroelektrik (diserahkan penuh ke Buku 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan perpisahan yang bersih menuju Buku 12 (*Ferroelektrik dan Piezoelektrik*).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $\varepsilon_r$ nyata benar-benar bernilai tak hingga saat $y = 1$ (mengabaikan suku nonlinear dan gaya tolak kisi).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Keterbatasan Clausius–Mossotti dan Medan Reaksi Onsager</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kritis mengapa Clausius–Mossotti gagal memprediksi konstanta dielektrik cairan polar seperti air dan memperkenalkan koreksi Onsager (1936) serta faktor Kirkwood.</p>
  <details>
  <summary><h3>A. Kegagalan Clausius–Mossotti pada Cairan Polar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara numerik bahwa penerapan langsung rumus Debye–Clausius–Mossotti pada air cair menghasilkan prediksi tak fisis (negatif/katastrof).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung parameter $y = N\alpha_{\mathrm{tot}}/(3\varepsilon_0)$ untuk air cair dan menjelaskan sumber kegagalannya.</p>
  <h4>Poin bahasan</h4><p>Nilai $p_0 = 1{,}85\,\mathrm{D}$ dan $N = 3{,}34\times 10^{28}\,\mathrm{m}^{-3}$ pada $298\,\mathrm{K}$; prediksi suhu Curie palsu air $\approx 1150\,\mathrm{K}$ (padahal air mendidih di $373\,\mathrm{K}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$y = \frac{N}{3\varepsilon_0}\left(\alpha_e + \frac{p_0^2}{3k_B T}\right) \gt 1$ untuk air pada suhu ruang (Sumber: Onsager, 1936; Zangwill, 2013, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung $\alpha_{\mathrm{or}} = p_0^2/(3k_B T)$, (2) kalikan $N/(3\varepsilon_0)$, (3) periksa apakah hasilnya melampaui $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada air cair ($298\,\mathrm{K}$), suku orientasional saja sudah memberi $y_{\mathrm{or}} = 3{,}877 \gt 1$! Ini berarti model Lorentz memprediksi air seharusnya menjadi ferroelektrik spontan pada suhu ruang, yang jelas salah secara eksperimen. Latihan: Jelaskan secara fisis mengapa dipol permanen tidak semestinya ikut mengarahkan dirinya sendiri melalui medan rongga Lorentz.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada diagnosis kegagalan model klasik tanpa korelasi kuantum.</p>
  <h4>Keterkaitan</h4><p>Memotivasi perumusan medan rongga dan medan reaksi Onsager pada subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pemakaian Clausius–Mossotti pada cairan polar kuat seperti air, etanol, atau aseton.</p>
  </details>

  <details>
  <summary><h3>B. Konsep Rongga Molekuler dan Medan Reaksi Onsager</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan terobosan Onsager (1936): memisahkan medan rongga $\mathbf{G}$ (akibat medan luar) dari medan reaksi $\mathbf{R}$ (akibat polarisasi lingkungan oleh dipol molekul itu sendiri).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa medan reaksi $\mathbf{R}$ tidak menghasilkan torsi penyearah pada dipol permanen.</p>
  <h4>Poin bahasan</h4><p>Rongga bola seukuran satu molekul berjari-jari $a$; medan rongga $\mathbf{G} = \frac{3\varepsilon_r}{2\varepsilon_r + 1}\mathbf{E}$; medan reaksi $\mathbf{R} = \frac{2(\varepsilon_r - 1)}{(2\varepsilon_r + 1)4\pi\varepsilon_0 a^3}\mathbf{p}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\mathrm{loc}} = \mathbf{G} + \mathbf{R}$, dengan $\mathbf{R} \parallel \mathbf{p}_0 \Rightarrow \mathbf{p}_0 \times \mathbf{R} = 0$ (Sumber: Onsager, 1936; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi torsi total: $\boldsymbol{\tau} = \mathbf{p}_0 \times (\mathbf{G} + \mathbf{R}) = \mathbf{p}_0 \times \mathbf{G}$, sehingga medan reaksi menguatkan besar momen dipol efektif tetapi tidak menimbulkan umpan balik orientasi palsu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam air ($\varepsilon_r \approx 80$), medan rongga $\mathbf{G} \approx 1{,}49\mathbf{E}$ — jauh lebih kecil daripada medan lokal Lorentz $(\varepsilon_r+2)/3 \approx 27{,}3\mathbf{E}$ — sehingga bencana ferroelektrik palsu langsung terhapus. Latihan: Hitung limit $\mathbf{G}/\mathbf{E}$ saat $\varepsilon_r \to \infty$ (mendekati $3/2$).</p>
  <h4>Batas Cakupan</h4><p>Menganggap molekul berbentuk bola ideal dan medium luar berupa kontinu homogen tanpa ikatan hidrogen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi dan memperbaiki Bab 11 khusus untuk molekul polar.</p>
  <h4>Kesalahan umum</h4><p>Mengira medan reaksi $\mathbf{R}$ memberi torsi yang menyejajarkan dipol permanen.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Onsager untuk Cairan Polar Murni</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan dan menguji persamaan Onsager yang menghubungkan $\varepsilon_r$, $\varepsilon_\infty = n^2$, $N$, $p_0$, dan $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menyelesaikan persamaan Onsager secara numerik atau analitik kuadratik untuk menaksir $\varepsilon_r$ cairan polar.</p>
  <h4>Poin bahasan</h4><p>Bentuk baku Onsager dalam satuan SI; penghapusan singularitas Curie palsu; akurasi tinggi pada cairan polar tak berasosiasi (mis. kloroform, nitrobenzena).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{(\varepsilon_r - \varepsilon_\infty)(2\varepsilon_r + \varepsilon_\infty)}{\varepsilon_r(\varepsilon_\infty + 2)^2} = \frac{N p_0^2}{9\varepsilon_0 k_B T}$ (Sumber: Onsager, 1936).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) hitung $\varepsilon_\infty = n^2$, (2) hitung ruas kanan $C = Np_0^2/(9\varepsilon_0 k_B T)$, (3) selesaikan akar positif $\varepsilon_r \gt \varepsilon_\infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk air cair ($n = 1{,}333 \Rightarrow \varepsilon_\infty = 1{,}777$, $p_0 = 1{,}85\,\mathrm{D}$, $N = 3{,}34\times 10^{28}\,\mathrm{m}^{-3}$, $T = 298{,}15\,\mathrm{K}$), ruas kanan bernilai $3{,}8774$ dan solusi numerik menghasilkan $\varepsilon_r \approx 28{,}60$ — jauh lebih masuk akal daripada bencana Clausius–Mossotti! Latihan: Diskusikan mengapa hasil $28{,}60$ masih di bawah nilai ukur air ($78{,}4$).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan korelasi orientasi jarak dekat antar-tetangga (ikatan hidrogen).</p>
  <h4>Keterkaitan</h4><p>Langsung melatarbelakangi faktor korelasi Kirkwood pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira persamaan Onsager selalu menghasilkan nilai eksak untuk semua cairan termasuk air dan alkohol.</p>
  </details>

  <details>
  <summary><h3>D. Korelasi Jarak Dekat dan Faktor Kirkwood g_K</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan faktor korelasi orientasi Kirkwood $g_K = 1 + \sum_j \langle\cos\theta_{ij}\rangle$ untuk menangkap asosiasi ikatan hidrogen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menafsirkan arti fisis $g_K \gt 1$, $g_K \approx 1$, dan $g_K \lt 1$.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan paralel tetangga ($g_K \gt 1$, menaikkan $\varepsilon_r$) vs. antiparalel ($g_K \lt 1$, menurunkan $\varepsilon_r$); kasus air cair ($g_K \approx 2{,}7\text{–}2{,}8$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{(\varepsilon_r - \varepsilon_\infty)(2\varepsilon_r + \varepsilon_\infty)}{\varepsilon_r(\varepsilon_\infty + 2)^2} = g_K \frac{N p_0^2}{9\varepsilon_0 k_B T}$ (Sumber: Kao, 2004, Bab 2; Onsager, 1936).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $\varepsilon_r$ eksperimen dengan prediksi Onsager ($g_K = 1$): rasio ruas kiri eksperimen terhadap ruas kanan Onsager langsung memberikan $g_K$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada air cair ($298\,\mathrm{K}$), jejaring ikatan hidrogen tetrahedral mendorong dipol molekul tetangga sedikit searah sehingga $g_K \approx 2{,}7$–$2{,}8$, mengangkat prediksi $\varepsilon_r$ dari $\approx 28{,}6$ ke nilai eksperimen $\approx 78{,}4$. Latihan: Apa yang terjadi pada $g_K$ bila dua molekul polar cenderung berpasangan antiparalel (dimer)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi dinamika molekuler (MD) untuk menghitung $g_K(T)$ dari awal.</p>
  <h4>Keterkaitan</h4><p>Menutup teori statis mikro–makro sebelum beralih ke dinamika AC (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menganggap $g_K$ adalah konstanta universal yang sama untuk semua cairan polar.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Pemilihan Model: Gas Encer vs. Clausius–Mossotti vs. Onsager</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan keputusan praktis memilih model konstanta dielektrik paling tepat bagi suatu bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memilih model teoritis yang sah tanpa membuang akurasi ataupun melanggar asumsi fisik.</p>
  <h4>Poin bahasan</h4><p>Matriks kriteria: kerapatan (gas vs. cair/padat), polaritas ($p_0 = 0$ vs. $p_0 \neq 0$), dan asosiasi ikatan hidrogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan: Gas encer $\to$ Debye linear; Nonpolar rapat/kubik $\to$ Clausius–Mossotti; Polar tak berasosiasi $\to$ Onsager; Polar berikatan hidrogen $\to$ Onsager–Kirkwood (Sumber: Zangwill, 2013, Bab 6; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: cek tekanan/fasa, cek momen dipol permanen, lalu cek keberadaan ikatan hidrogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memodelkan minyak transformator nonpolar, Clausius–Mossotti sudah memadai; untuk nitrobenzena cair polar, gunakan Onsager; untuk air atau gliserol, wajib sertakan faktor Kirkwood. Latihan: Tentukan model paling tepat untuk uap etanol bertekanan rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan dielektrik nonlinear medan kuat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11–13 dan mengantar masuk ke respons waktu/frekuensi (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu rumus tunggal untuk semua fasa dan polaritas tanpa memeriksa asumsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Respons Dinamis AC: Relaksasi Debye dan Plot Cole–Cole</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan respons dielektrik terhadap medan bolak-balik sinusoidal $E(t) = E_0 e^{-i\omega t}$, memperkenalkan permitivitas kompleks $\varepsilon^*(\omega)$, relaksasi Debye, dan diagram Cole–Cole.</p>
  <details>
  <summary><h3>A. Permitivitas Kompleks dan Pergeseran Fasa D terhadap E</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan permitivitas relatif kompleks $\varepsilon_r^*(\omega) = \varepsilon_r'(\omega) + i\varepsilon_r''(\omega)$ dan maknanya terhadap penyimpanan dan rugi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu memisahkan respons sefasa ($\varepsilon_r'$) dan berbeda fasa $90^\circ$ ($\varepsilon_r''$) pada medan AC.</p>
  <h4>Poin bahasan</h4><p>Medan $E(t) = E_0 e^{-i\omega t}$; konvensi tanda $\varepsilon_r^* = \varepsilon_r' + i\varepsilon_r''$ (untuk $e^{-i\omega t}$, sedangkan $e^{+j\omega t}$ memakai $\varepsilon_r' - j\varepsilon_r''$); arus pergeseran kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{D}(\omega) = \varepsilon_0\left[\varepsilon_r'(\omega) + i\varepsilon_r''(\omega)\right]\mathbf{E}(\omega)$; $\varepsilon_r''(\omega) \ge 0$ (Sumber: Jackson, 1998, Bab 7; Cole &amp; Cole, 1941).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa konvensi waktu sebelum menentukan tanda imajiner: pada konvensi fisika $e^{-i\omega t}$, rugi positif selalu berkorespondensi dengan $+i\varepsilon_r''$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\varepsilon_r^* = 75{,}75 + 17{,}33i$, maka vektor $\mathbf{D}$ tertinggal fasa terhadap $\mathbf{E}$ sebesar $\delta = \arctan(17{,}33/75{,}75) \approx 12{,}89^\circ$. Latihan: Konversikan nilai tersebut ke konvensi teknik elektro $e^{+j\omega t}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas medium aktif dengan gain optik ($\varepsilon_r'' \lt 0$).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahasa dasar untuk seluruh Bab 14–15 dan teknik pengukuran Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mencampur tanda $+i\varepsilon''$ dan $-j\varepsilon''$ di dalam satu penurunan yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Model Relaksasi Eksponensial Debye dalam Domain Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respons langkah (*step response*) polarisasi orientasional yang meluruh secara eksponensial dengan waktu relaksasi $\tau$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menuliskan persamaan diferensial relaksasi Debye orde satu beserta solusi impuls dan langkahnya.</p>
  <h4>Poin bahasan</h4><p>Polarisasi instan $\mathbf{P}_\infty = \varepsilon_0(\varepsilon_\infty - 1)\mathbf{E}$ vs. polarisasi lambat $\mathbf{P}_{\mathrm{or}}(t)$; konstanta waktu relaksasi $\tau$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau\frac{d\mathbf{P}_{\mathrm{or}}}{dt} + \mathbf{P}_{\mathrm{or}}(t) = \varepsilon_0(\varepsilon_s - \varepsilon_\infty)\mathbf{E}(t)$ (Sumber: Debye, 1929; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan saat medan dimatikan tiba-tiba ($t \gt 0$): $\mathbf{P}_{\mathrm{or}}(t) = \mathbf{P}_{\mathrm{or}}(0)e^{-t/\tau}$; saat medan dinyalakan: $\mathbf{P}_{\mathrm{or}}(t) = \varepsilon_0(\varepsilon_s - \varepsilon_\infty)\mathbf{E}_0(1 - e^{-t/\tau})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika air cair memiliki $\tau \approx 15{,}9\,\mathrm{ps}$, setelah waktu $3\tau \approx 47{,}7\,\mathrm{ps}$ sejak medan dipadamkan, polarisasi orientasionalnya tinggal $e^{-3} \approx 5{,}0\%$ dari nilai awal. Latihan: Tentukan fraksi polarisasi tersisa setelah $t = \tau\ln 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sistem dengan satu waktu relaksasi tunggal (tanpa interaksi kompleks).</p>
  <h4>Keterkaitan</h4><p>Langsung ditransformasi ke domain frekuensi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap polarisasi elektronik ikut meluruh lambat pada skala waktu $\tau$ orientasional.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Debye dalam Domain Frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Mentransformasi persamaan relaksasi Debye menggunakan $d/dt \to -i\omega$ untuk memperoleh $\varepsilon_r'(\omega)$ dan $\varepsilon_r''(\omega)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\varepsilon_r'(\omega)$, $\varepsilon_r''(\omega)$, dan puncak serapan tepat saat $\omega\tau = 1$.</p>
  <h4>Poin bahasan</h4><p>Bentuk kompleks Debye; dekomposisi riil–imajiner; sifat simetri logaritmik $\varepsilon_r''(\omega)$ terhadap $\ln(\omega\tau)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r^*(\omega) = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 - i\omega\tau}$; $\varepsilon_r' = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 + \omega^2\tau^2}$; $\varepsilon_r'' = \frac{(\varepsilon_s - \varepsilon_\infty)\omega\tau}{1 + \omega^2\tau^2}$ (Sumber: Debye, 1929; Cole &amp; Cole, 1941).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $\tau = 1/(2\pi f_r)$ bila diketahui frekuensi puncak $f_r$, (2) hitung $\omega\tau = f/f_r$, (3) substitusi ke $\varepsilon_r'$ dan $\varepsilon_r''$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Misalkan dielektrik model Debye memiliki $\varepsilon_s = 80$, $\varepsilon_\infty = 5$, dan $f_r = 10\,\mathrm{GHz}$ ($\tau = 1{,}592\times 10^{-11}\,\mathrm{s}$). Tepat di $f = 10\,\mathrm{GHz}$ ($\omega\tau = 1$), diperoleh $\varepsilon_r' = 42{,}50$ dan puncak $\varepsilon_r'' = 37{,}50$; di $2{,}45\,\mathrm{GHz}$ ($\omega\tau = 0{,}245$), diperoleh $\varepsilon_r' = 75{,}75$ dan $\varepsilon_r'' = 17{,}33$. Latihan: Hitung nilai $\varepsilon_r'$ dan $\varepsilon_r''$ pada $f = 20\,\mathrm{GHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk resonansi osilator teredam (elektronik/ionik pada Bab 3–4).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan daya disipasi panas pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira frekuensi puncak $\tan\delta$ identik dengan frekuensi puncak $\varepsilon_r''$ (sebenarnya bergeser oleh $\sqrt{\varepsilon_s/\varepsilon_\infty}$).</p>
  </details>

  <details>
  <summary><h3>D. Waktu Relaksasi Debye–Stokes untuk Molekul Bola</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan waktu relaksasi mikroskopis $\tau$ dengan viskositas makroskopis cairan $\eta$, jari-jari molekul $a$, dan suhu $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menaksir orde waktu relaksasi $\tau$ cairan polar dari viskositas dan ukuran molekulnya.</p>
  <h4>Poin bahasan</h4><p>Hukum Stokes rotasi $\xi = 8\pi\eta a^3$; $\tau = \xi/(2k_B T) = 4\pi\eta a^3/(k_B T)$; alasan naiknya $f_r$ saat cairan dipanaskan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau = \frac{4\pi\eta a^3}{k_B T}$ (Sumber: Debye, 1929).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: masukkan viskositas $\eta$ dalam $\mathrm{Pa\cdot s}$, jari-jari efektif $a$ dalam $\mathrm{m}$, dan $T$ dalam $\mathrm{K}$ untuk memperoleh $\tau$ dalam detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk molekul air ($a \approx 1{,}4\times 10^{-10}\,\mathrm{m}$, $\eta \approx 1{,}0\times 10^{-3}\,\mathrm{Pa\cdot s}$ pada $293\,\mathrm{K}$), rumus Stokes–Debye memberi $\tau \approx 8{,}5\,\mathrm{ps}$ — tepat pada orde gelombang mikro puluhan GHz. Latihan: Jelaskan mengapa peningkatan suhu mempercepat relaksasi air dan menggeser puncak $\varepsilon_r''$ ke frekuensi lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan hidrodinamika kontinu untuk molekul seukuran pelarut hanya akurat hingga faktor orde satu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat mekanik fluida ($\eta$) dengan spektrum dielektrik.</p>
  <h4>Kesalahan umum</h4><p>Memakai satuan centipoise (cP) tanpa mengonversinya ke $\mathrm{Pa\cdot s}$ ($1\,\mathrm{cP} = 10^{-3}\,\mathrm{Pa\cdot s}$).</p>
  </details>

  <details>
  <summary><h3>E. Diagram Cole–Cole dan Distribusi Waktu Relaksasi</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan $\varepsilon_r''$ terhadap $\varepsilon_r'$ pada bidang kompleks untuk menguji kesesuaian model Debye tunggal versus sistem nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membaca pusat lingkaran, titik potong sumbu riil, dan parameter pelebaran $\alpha_{\mathrm{CC}}$ dari plot Cole–Cole.</p>
  <h4>Poin bahasan</h4><p>Lingkaran setengah ideal Debye berpusat di $((\varepsilon_s+\varepsilon_\infty)/2, 0)$; busur lingkaran tertekan Cole–Cole ($0 \lt \alpha_{\mathrm{CC}} \lt 1$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r^*(\omega) = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 + (-i\omega\tau_0)^{1 - \alpha_{\mathrm{CC}}}}$ (Sumber: Cole &amp; Cole, 1941).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah baca plot: (1) temukan titik potong kiri ($\varepsilon_\infty$) dan kanan ($\varepsilon_s$) di sumbu $\varepsilon_r'$, (2) periksa apakah puncak $\varepsilon_r''$ tepat sama dengan $(\varepsilon_s - \varepsilon_\infty)/2$ (Debye murni) atau lebih rendah (distribusi $\tau$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Banyak polimer padat dan cairan kental seperti gliserol menunjukkan busur Cole–Cole tertekan karena lingkungan lokal tiap molekul bervariasi sehingga memiliki sebaran waktu relaksasi di sekitar $\tau_0$. Latihan: Tentukan nilai $\varepsilon_r''$ maksimum bila $\alpha_{\mathrm{CC}} = 0$ pada $\varepsilon_s = 12, \varepsilon_\infty = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi asimetris Davidson–Cole atau Havriliak–Negami secara detail.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk menganalisis data spektroskopi impedansi pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua cairan kental mengikuti setengah lingkaran Debye simetris sempurna.</p>
  </details>

  <details>
  <summary><h3>F. Hubungan Kramers–Kronig (Kausalitas Spektral)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa kausalitas fisik mengaitkan kurva dispersi $\varepsilon_r'(\omega)$ dan kurva serapan $\varepsilon_r''(\omega)$ secara integral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mengapa bahan tanpa absorpsi di seluruh frekuensi tidak dapat memiliki dispersi ($\varepsilon_r$ bergantung $\omega$).</p>
  <h4>Poin bahasan</h4><p>Kausalitas $D(t)$ hanya bergantung pada $E(t')$ untuk $t' \le t$; pasangan integral Kramers–Kronig; uji konsistensi data eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r'(\omega) - 1 = \frac{2}{\pi}\mathcal{P}\int_0^\infty \frac{\omega'\varepsilon_r''(\omega')}{\omega'^2 - \omega^2}\,d\omega'$ (Sumber: Jackson, 1998, Bab 7; Zangwill, 2013, Bab 18).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sebagai uji fisik kualitatif: setiap penurunan bertahap pada $\varepsilon_r'(\omega)$ **wajib** disertai puncak positif pada $\varepsilon_r''(\omega)$ di sekitar frekuensi transisi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi $\omega = 0$, rumus Kramers–Kronig menunjukkan $\varepsilon_s - 1 = \frac{2}{\pi}\int_0^\infty \frac{\varepsilon_r''(\omega')}{\omega'}\,d\omega'$, sehingga semakin besar luas area serapan logaritmik, semakin tinggi $\varepsilon_s$. Latihan: Mengapa bahan transparan ideal tanpa pita serapan sama sekali harus memiliki $\varepsilon_r$ konstan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema residu Cauchy pada bidang kompleks atas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan secara konseptual osilator Lorentz (Bab 3) dan relaksasi Debye (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan $\varepsilon_r'(\omega)$ dan $\varepsilon_r''(\omega)$ sebagai dua fungsi yang dapat dipilih bebas tanpa kaitan kausal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Dielektrik Rugi, Sudut Rugi (tan δ), dan Disipasi Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah pemahaman permitivitas kompleks menjadi besaran rekayasa operasional: tangen rugi $\tan\delta$, konduktivitas AC efektif, dan laju pemanasan dielektrik.</p>
  <details>
  <summary><h3>A. Sudut Rugi δ dan Tangen Rugi (Faktor Disipasi tan δ)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio komponen rugi terhadap komponen simpan energi pada bahan dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\tan\delta$ serta membedakannya dari faktor daya $\sin\delta$ pada rugi rendah.</p>
  <h4>Poin bahasan</h4><p>Hubungan $\tan\delta = \varepsilon_r''/\varepsilon_r'$; konduktivitas DC yang ikut masuk ke $\varepsilon_{r,\mathrm{eff}}'' = \varepsilon_r'' + \sigma_{\mathrm{DC}}/(\omega\varepsilon_0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tan\delta = \frac{\varepsilon_{r,\mathrm{eff}}''}{\varepsilon_r'} = \frac{\varepsilon_r'' + \sigma_{\mathrm{DC}}/(\omega\varepsilon_0)}{\varepsilon_r'}$ (Sumber: Kao, 2004, Bab 2; Jackson, 1998, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah konduktivitas DC signifikan di frekuensi kerja rendah, (2) bagi total bagian imajiner efektif dengan $\varepsilon_r'$, (3) untuk $\tan\delta \ll 1$, faktor daya $\cos(\pi/2 - \delta) = \sin\delta \approx \tan\delta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model Debye Bab 14C di $f = 2{,}45\,\mathrm{GHz}$ ($\varepsilon_r' = 75{,}75$, $\varepsilon_r'' = 17{,}33$) memiliki $\tan\delta = 0{,}2288$, sedangkan di $f = 10\,\mathrm{GHz}$ naik menjadi $\tan\delta = 0{,}8824$. Latihan: Hitung tambahan kontribusi $\sigma_{\mathrm{DC}}/(\omega\varepsilon_0)$ pada $f = 50\,\mathrm{Hz}$ bila $\sigma_{\mathrm{DC}} = 10^{-11}\,\mathrm{S/m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model rugi magnetik ($\tan\delta_m$, milik Buku 14).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk spesifikasi isolator listrik pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku konduktivitas DC saat mengukur $\tan\delta$ isolator pada frekuensi $50\,\mathrm{Hz}$ atau sub-Hz.</p>
  </details>

  <details>
  <summary><h3>B. Rapat Daya Disipasi Panas dalam Medan AC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju rata-rata disipasi energi per satuan volume dalam dielektrik rugi dari teorema Poynting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung daya panas volumetrik $p_{\mathrm{loss}}$ (dalam $\mathrm{W/m}^3$) dari frekuensi, medan RMS, dan $\varepsilon_r''$.</p>
  <h4>Poin bahasan</h4><p>Arus pergeseran + arus konduksi $\mathbf{J}_{\mathrm{tot}} = \sigma\mathbf{E} + \partial\mathbf{D}/\partial t$; rata-rata waktu $\langle\mathbf{E}\cdot\mathbf{J}_{\mathrm{tot}}\rangle$; kesebandingan linear terhadap frekuensi $f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\mathrm{loss}} = \omega\varepsilon_0\varepsilon_{r,\mathrm{eff}}'' E_{\mathrm{rms}}^2 = 2\pi f \varepsilon_0 \varepsilon_r' \tan\delta\,E_{\mathrm{rms}}^2$ (Sumber: Kao, 2004, Bab 2; Jackson, 1998, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah medan diberikan dalam nilai puncak $E_0$ atau RMS ($E_{\mathrm{rms}} = E_0/\sqrt{2}$), (2) gunakan $2\pi f$ (bukan $f$ saja), (3) periksa satuan akhir $\mathrm{W/m}^3$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk dielektrik model air di $f = 2{,}45\,\mathrm{GHz}$ ($\varepsilon_r'' = 17{,}33$) dengan medan $E_{\mathrm{rms}} = 1000\,\mathrm{V/m}$, rapat daya disipasi mencapai $p_{\mathrm{loss}} = 2{,}363\times 10^6\,\mathrm{W/m}^3$ ($2{,}36\,\mathrm{W/cm}^3$)! Latihan: Hitung ulang $p_{\mathrm{loss}}$ jika amplitudo puncak $E_0 = 1000\,\mathrm{V/m}$ diberikan alih-alih $E_{\mathrm{rms}}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan medan seragam di dalam sampel (mengabaikan kedalaman penetrasi gelombang mikro).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan prinsip pemanasan dielektrik pada oven microwave dan pengering industri.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai puncak $E_0$ tanpa membaginya dengan $\sqrt{2}$ sehingga daya menjadi dua kali lipat terlalu besar.</p>
  </details>

  <details>
  <summary><h3>C. Konduktivitas AC Efektif dan Arus Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan arus rugi polarisasi $\omega\varepsilon_0\varepsilon_r'' E$ dan arus Ohmik $\sigma_{\mathrm{DC}} E$ menjadi konduktivitas AC terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengekstrak $\sigma_{\mathrm{AC}}(\omega)$ dari pengukuran impedansi kapasitor berisi sampel.</p>
  <h4>Poin bahasan</h4><p>Total rapat arus sefasa terhadap $\mathbf{E}$; definisi $\sigma_{\mathrm{AC}}(\omega) = \sigma_{\mathrm{DC}} + \omega\varepsilon_0\varepsilon_r''(\omega)$; hukum pangkat universal Jonscher.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\mathrm{AC}}(\omega) = \sigma_{\mathrm{DC}} + \omega\varepsilon_0\varepsilon_r''(\omega)$ (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji grafik log-log $\sigma_{\mathrm{AC}}(\omega)$ terhadap $\omega$: dataran datar di frekuensi rendah menunjukkan $\sigma_{\mathrm{DC}}$, sedangkan tanjakan lurus menunjukkan rugi polarisasi/hopping.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada frekuensi $1\,\mathrm{MHz}$, sebuah isolator polimer dengan $\varepsilon_r'' = 0{,}01$ menunjukkan $\omega\varepsilon_0\varepsilon_r'' \approx 5{,}56\times 10^{-7}\,\mathrm{S/m}$, jauh lebih besar daripada $\sigma_{\mathrm{DC}} \sim 10^{-14}\,\mathrm{S/m}$-nya. Latihan: Tentukan frekuensi transisi saat rugi polarisasi menyamai rugi DC jika $\sigma_{\mathrm{DC}} = 10^{-10}\,\mathrm{S/m}$ dan $\varepsilon_r'' = 0{,}02$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme loncatan polarons kuantum.</p>
  <h4>Keterkaitan</h4><p>Mempermudah pembacaan hasil jembatan impedansi LCR pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus bocor AC sebatas disebabkan oleh konduktivitas DC bahan.</p>
  </details>

  <details>
  <summary><h3>D. Kedalaman Penetrasi Gelombang Mikro dalam Dielektrik Rugi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas mengapa pemanasan gelombang mikro pada bahan ber-rugi tinggi hanya menembus ketebalan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung kedalaman penetrasi daya $d_p$ dari $\varepsilon_r'$, $\tan\delta$, dan panjang gelombang vakum $\lambda_0$.</p>
  <h4>Poin bahasan</h4><p>Peluruhan intensitas $I(z) = I_0 e^{-z/d_p}$; batas ketebalan pemanasan seragam; perbandingan air vs. keramik/plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_p = \frac{\lambda_0}{2\pi\sqrt{2\varepsilon_r'\left(\sqrt{1 + \tan^2\delta} - 1\right)}} \approx \frac{\lambda_0}{2\pi\sqrt{\varepsilon_r'}\tan\delta}$ untuk $\tan\delta \ll 1$ (Sumber: Jackson, 1998, Bab 7; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung $\lambda_0 = c/f$, masukkan $\varepsilon_r'$ dan $\tan\delta$, lalu bandingkan $d_p$ dengan ukuran objek.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $2{,}45\,\mathrm{GHz}$ ($\lambda_0 = 12{,}24\,\mathrm{cm}$), untuk dielektrik model air ($\varepsilon_r' = 75{,}75$, $\tan\delta = 0{,}2288$), kedalaman penetrasi daya hanya sekitar $d_p \approx 9{,}8\,\mathrm{mm}$ sehingga bagian luar makanan memanas jauh lebih cepat daripada intinya. Latihan: Taksir $d_p$ untuk PTFE ($\varepsilon_r' = 2{,}1$, $\tan\delta = 3\times 10^{-4}$) pada frekuensi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau gelombang bidang tegak lurus; bukan desain rongga pandu gelombang.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aplikasi termal pada subbab B dan keamanan pemanasan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan kedalaman penetrasi amplitudo medan ($\delta_s = 2 d_p$) dengan kedalaman penetrasi daya ($d_p$).</p>
  </details>

  <details>
  <summary><h3>E. Stabilitas Termal dan Bahaya Thermal Runaway</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis umpan balik positif antara pemanasan dielektrik $p_{\mathrm{loss}}(T)$ dan kenaikan rugi $\tan\delta(T)$ pada isolator tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merumuskan kriteria keseimbangan antara laju panas dielektrik dan laju pendinginan konveksi/konduksi.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan Arrhenius $\sigma(T)$ dan $\tan\delta(T)$; kurva stabilitas Wagner; fenomena *thermal breakdown*.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat stabil: $p_{\mathrm{loss}}(T) = q_{\mathrm{dingin}}(T)$ dan $\frac{dp_{\mathrm{loss}}}{dT} \lt \frac{dq_{\mathrm{dingin}}}{dT}$ (Sumber: Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemiringan kurva panas yang dihasilkan (eksponensial terhadap $T$) dengan garis lurus pendinginan Newton $h(T - T_0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada isolator polimer tebal bertegangan AC frekuensi tinggi, jika panas internal tidak sempat keluar ke permukaan, suhu inti meningkat sehingga $\tan\delta$ melonjak dan memicu kegagalan termal berantai (*thermal runaway*). Latihan: Sebutkan dua tindakan desain untuk mencegah *thermal runaway* pada isolator tegangan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyelesaikan persamaan difusi panas 3D transien.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke mekanisme tembus termal pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira kekuatan tembus dielektrik AC sama tingginya dengan DC tanpa memperhitungkan pemanasan rugi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Energi Elektrostatik Tersimpan dan Gaya pada Dielektrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan rapat energi elektrostatik $u_e$ di dalam bahan dielektrik linear dan menurunkan gaya mekanik yang menarik atau mendorong bahan dielektrik di medan tak seragam.</p>
  <details>
  <summary><h3>A. Usaha Pengisian Dielektrik dan Rapat Energi Elektrostatik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rapat energi tersimpan $u_e = \frac{1}{2}\mathbf{E}\cdot\mathbf{D}$ dari usaha membawa muatan bebas ke dalam medium dielektrik linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung rapat energi dan energi total tersimpan pada medan dielektrik.</p>
  <h4>Poin bahasan</h4><p>Usaha diferensial $\delta W = \int \mathbf{E}\cdot\delta\mathbf{D}\,d\tau$; pemisahan kontribusi medan vakum $\frac{1}{2}\varepsilon_0 E^2$ dan kerja polarisasi $\frac{1}{2}\mathbf{E}\cdot\mathbf{P}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_e = \frac{1}{2}\mathbf{E}\cdot\mathbf{D} = \frac{1}{2}\varepsilon_0\varepsilon_r E^2 = \frac{D^2}{2\varepsilon_0\varepsilon_r}$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rumus sesuai besaran yang **konstan**: gunakan $\frac{1}{2}\varepsilon E^2$ bila tegangan/medan dijaga tetap; gunakan $\frac{D^2}{2\varepsilon}$ bila muatan bebas dijaga tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pelat sejajar dengan $E_0 = 10^4\,\mathrm{V/m}$ di vakum, $u_{e,\mathrm{vak}} = 4{,}427\times 10^{-4}\,\mathrm{J/m}^3$. Bila dielektrik $\varepsilon_r = 4$ disisipkan pada muatan bebas tetap ($D$ tetap), maka $E = 2500\,\mathrm{V/m}$ dan $u_e$ turun empat kali menjadi $1{,}107\times 10^{-4}\,\mathrm{J/m}^3$. Latihan: Hitung $u_e$ bila tegangan ($E$) yang dijaga konstan pada $10^4\,\mathrm{V/m}$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk $\frac{1}{2}\mathbf{E}\cdot\mathbf{D}$ hanya berlaku untuk dielektrik linear tak-rugi.</p>
  <h4>Keterkaitan</h4><p>Mendasari perhitungan gaya pada dielektrik di subbab C–D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rapat energi selalu meningkat saat dielektrik dimasukkan ke dalam kapasitor tanpa memeriksa apakah $Q$ atau $V$ yang konstan.</p>
  </details>

  <details>
  <summary><h3>B. Interpretasi Energi Vakum + Kerja Polarisasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan energi yang tersimpan di ruang medan vakum murni dari energi elastis pegas dipol di dalam dielektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menguraikan $\frac{1}{2}\mathbf{E}\cdot\mathbf{D} = \frac{1}{2}\varepsilon_0 E^2 + \frac{1}{2}\mathbf{E}\cdot\mathbf{P}$ secara fisis.</p>
  <h4>Poin bahasan</h4><p>Pekerjaan pegas internal molekul saat ditarik menjauh dari keseimbangan; pemulihan energi saat medan dimatikan; kontribusi dominan polarisasi saat $\varepsilon_r \gg 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_e = u_{\mathrm{medan}} + u_{\mathrm{pol}} = \frac{1}{2}\varepsilon_0 E^2 + \frac{1}{2}\varepsilon_0\chi_e E^2$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi energi yang tersimpan di dalam distorsi molekul sebagai $\chi_e / (1 + \chi_e) = 1 - 1/\varepsilon_r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dielektrik keramik dengan $\varepsilon_r = 100$ di medan tetap, $99\%$ energi elektrostatik sesungguhnya tersimpan dalam deformasi muatan terikat bahan, bukan di ruang vakum kosong. Latihan: Hitung fraksi energi polarisasi untuk polietilena ($\varepsilon_r = 2{,}3$).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas sistem reversibel tanpa rugi histeresis.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas kapasitas penyimpanan energi elektrostatik dibandingkan batasan *dielectric breakdown* (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Menganggap energi polarisasi hilang seluruhnya sebagai panas saat dielektrik ditarik masuk.</p>
  </details>

  <details>
  <summary><h3>C. Gaya pada Lempeng Dielektrik pada Muatan Tetap (Q Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gaya tarik tepi (*fringing field*) pada lempeng dielektrik yang sebagian disisipkan ke dalam pelat sejajar terisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung gaya mekanik $F = -(\partial U/\partial x)_Q$ beserta arahnya.</p>
  <h4>Poin bahasan</h4><p>Kapasitor terisolasi ($Q$ tetap); penurunan energi total saat dielektrik masuk; asal fisis gaya dari medan tepi yang tak seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_x = -\left(\frac{\partial U}{\partial x}\right)_Q = +\frac{Q^2}{2C^2}\frac{dC}{dx} = +\frac{1}{2}\varepsilon_0(\varepsilon_r - 1)\frac{w}{d} V^2$ (Sumber: Griffiths, 2023, Bab 4; Purcell &amp; Morin, 2013, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) nyatakan energi $U(x) = Q^2/(2C(x))$, (2) turunkan terhadap posisi masuk $x$, (3) terapkan tanda minus untuk mendapatkan gaya ke arah $+x$ (masuk ke celah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lempeng $\varepsilon_r = 3$, lebar $w = 0{,}05\,\mathrm{m}$, celah $d = 2\,\mathrm{mm}$ pada saat tegangan bernilai $V = 500\,\mathrm{V}$ mengalami gaya tarik ke dalam sebesar $F_x = 5{,}534\times 10^{-5}\,\mathrm{N}$. Latihan: Tunjukkan bahwa besar gaya pada posisi yang sama sama persis bila kita menggunakan tegangan tetap $V$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan gesekan mekanik dan efek tepi orde tinggi di sudut pelat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep gradien energi pada Bab 2D ke skala makroskopis.</p>
  <h4>Kesalahan umum</h4><p>Menulis $F = -(\partial U/\partial x)_V$ tanpa memperhitungkan kerja baterai $\delta W_{\mathrm{bat}} = V\,dQ$.</p>
  </details>

  <details>
  <summary><h3>D. Gaya pada Lempeng Dielektrik pada Tegangan Tetap (V Konstan)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa saat dihubungkan ke baterai ($V$ tetap), energi elektrostatik justru **naik** dan baterai menyediakan kerja dua kali lipat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membuktikan $F_x = +(\partial U/\partial x)_V$ dengan neraca kerja baterai.</p>
  <h4>Poin bahasan</h4><p>Neraca energi $dW_{\mathrm{bat}} = dU + F_x\,dx$; $dW_{\mathrm{bat}} = V\,dQ = 2\,dU$; hasil identik dengan kasus $Q$ tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_x = +\left(\frac{\partial U}{\partial x}\right)_V = +\frac{1}{2}V^2\frac{dC}{dx}$ (Sumber: Griffiths, 2023, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $dU = \frac{1}{2}V^2 dC$, (2) hitung kerja baterai $V dQ = V^2 dC$, (3) kurangkan: $F_x dx = V^2 dC - \frac{1}{2}V^2 dC = +dU$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika lempeng $\varepsilon_r = 3$ ditarik masuk ke celah baterai $500\,\mathrm{V}$, baterai memasok energi ekstra sehingga separuhnya disimpan dalam medan dielektrik dan separuhnya menjadi kerja mekanik yang menarik lempeng masuk. Latihan: Mengapa bola gas atau cairan dielektrik juga naik di dalam kapasitor pelat sejajar tercelup (efek tinggi kolom cairan)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transien arus pengisian baterai selama pergeseran.</p>
  <h4>Keterkaitan</h4><p>Melengkapi simetri termodinamika gaya elektrostatik bersama subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengira baterai tidak melakukan kerja saat dielektrik ditarik masuk pada tegangan konstan.</p>
  </details>

  <details>
  <summary><h3>E. Densitas Energi Maksimum yang Dibatasi Kekuatan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan $u_e$ dengan batas medan tembus $E_{\mathrm{bd}}$ untuk menilai potensi maksimum penyimpanan energi suatu bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung batas teoretis $u_{e,\max} = \frac{1}{2}\varepsilon_0\varepsilon_r E_{\mathrm{bd}}^2$ suatu dielektrik.</p>
  <h4>Poin bahasan</h4><p>Peran kuadratik $E_{\mathrm{bd}}^2$ vs. linear $\varepsilon_r$; kompromi bahan $\varepsilon_r$ tinggi namun $E_{\mathrm{bd}}$ rendah vs. film polimer.</p>
  <h4>Definisi &amp; notasi</h4><p>$u_{e,\max} = \frac{1}{2}\varepsilon_0\varepsilon_r E_{\mathrm{bd}}^2$ (dalam $\mathrm{J/m}^3$) (Sumber: Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua kandidat bahan dengan menghitung hasil kali $\varepsilon_r E_{\mathrm{bd}}^2$, bukan $\varepsilon_r$ saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Film polipropilena (BOPP, $\varepsilon_r \approx 2{,}2$, $E_{\mathrm{bd}} \approx 600\,\mathrm{MV/m}$) mencapai $u_{e,\max} \approx 3{,}5\,\mathrm{MJ/m}^3$, melampaui banyak keramik ber-$\varepsilon_r$ besar yang memiliki $E_{\mathrm{bd}}$ lebih rendah. Latihan: Taksir $u_{e,\max}$ udara kering pada $E_{\mathrm{bd}} = 3\,\mathrm{MV/m}$ (hanya $\approx 40\,\mathrm{J/m}^3$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain konstruksi kapasitor komersial atau *self-healing film* (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pembahasan *dielectric breakdown* pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menilai kelayakan penyimpan energi hanya dari tingginya nilai $\varepsilon_r$ tanpa memeriksa $E_{\mathrm{bd}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kekuatan Dielektrik, Tembus Listrik, dan Pengukuran ε_r</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas akhir operasional bahan dielektrik (tembus listrik), standar pengujian IEC 60243-1, serta prinsip dasar pengukuran $\varepsilon_r(\omega)$ dan $\tan\delta$.</p>
  <details>
  <summary><h3>A. Kekuatan Dielektrik (E_bd) dan Tembus Listrik pada Gas, Cair, dan Padat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kekuatan dielektrik sebagai medan maksimum sebelum isolator berubah menjadi konduktif secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan nilai tipikal dan mekanisme kegagalan pada gas, cairan, dan padatan.</p>
  <h4>Poin bahasan</h4><p>Definisi $E_{\mathrm{bd}} = V_{\mathrm{bd}}/d$; rentang orde besar: udara ($\sim 3\,\mathrm{MV/m}$), minyak transformator ($10$–$15\,\mathrm{MV/m}$), kaca/polimer ($20$–$100+\,\mathrm{MV/m}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\mathrm{bd}} = \frac{V_{\mathrm{bd}}}{d}$ (satuan praktis $\mathrm{kV/mm} = \mathrm{MV/m}$) (Sumber: IEC 60243-1, 2013; Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah medan di dalam sampel seragam, (2) bagi tegangan tembus $V_{\mathrm{bd}}$ dengan jarak elektroda $d$, (3) catat suhu, kelembapan, dan jenis tegangan (AC/DC/impuls).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Celah udara $d = 2\,\mathrm{mm}$ dengan medan seragam menembus pada sekitar $V_{\mathrm{bd}} = 3\times 10^6 \times 0{,}002 = 6000\,\mathrm{V}$ ($6\,\mathrm{kV}$). Latihan: Hitung tebal minimum film isolator polimer jika $V_{\mathrm{kerja}} = 10\,\mathrm{kV}$ dan faktor keamanan dipilih $3$ dengan $E_{\mathrm{bd}} = 40\,\mathrm{kV/mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail fisika plasma busur api atau pelepasan petir atmosfer.</p>
  <h4>Keterkaitan</h4><p>Mengunci batas medan yang digunakan pada perhitungan $u_{e,\max}$ di Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $E_{\mathrm{bd}}$ adalah konstanta material murni yang tidak bergantung pada ketebalan $d$ atau bentuk elektroda.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme Tembus Listrik: Intrinsik, Termal, dan Peluahan Parsial</h3></summary>
  <p><strong>Catatan:</strong> Menglasifikasikan tiga jalur utama kegagalan isolator padat dan perannya dalam umur peralatan listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membedakan kegagalan intrinsik (elektronik/avalans), termal, dan erosi peluahan parsial (PD).</p>
  <h4>Poin bahasan</h4><p>Tembus elektronik/avalans (*Townsend/avalanche*); tembus termal (*thermal runaway* Bab 15E); peluahan parsial di dalam rongga udara mikro (*voids*).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsentrasi medan di rongga udara pipih dalam padatan: $E_{\mathrm{void}} \approx \varepsilon_r E_{\mathrm{padat}}$ (Sumber: Kao, 2004, Bab 8; IEC 60243-1, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko rongga: karena $\varepsilon_r$ padatan lebih tinggi dari udara ($\varepsilon_r \approx 1$) namun kekuatan tembus udara lebih rendah, peluahan selalu dimulai di dalam rongga udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada isolasi epoksi ($\varepsilon_r = 4$) yang beroperasi di $E = 2\,\mathrm{kV/mm}$, rongga udara pipih di dalamnya merasakan medan $\approx 8\,\mathrm{kV/mm}$ — sudah melampaui batas tembus udara $3\,\mathrm{kV/mm}$! Latihan: Jelaskan perbedaan *flashover* permukaan terhadap *breakdown* tembus bodi sesuai IEC 60243-1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik distribusi Weibull untuk data uji keandalan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat batas Bab 10B dan stabilitas termal Bab 15E ke kasus kegagalan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan loncatan bunga api di permukaan luar (*flashover*) dengan tembus bodi (*puncture breakdown*).</p>
  </details>

  <details>
  <summary><h3>C. Standar Pengujian Kekuatan Dielektrik IEC 60243-1</h3></summary>
  <p><strong>Catatan:</strong> Mengulas protokol uji standar industri pada frekuensi daya ($48$–$62\,\mathrm{Hz}$) beserta pengaruh geometri elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan parameter kritis uji kekuatan dielektrik berdasarkan IEC 60243-1 (ed. 3.0, 2013).</p>
  <h4>Poin bahasan</h4><p>Elektroda silinder tak sama (diameter $25\,\mathrm{mm}$ dan $75\,\mathrm{mm}$, radius tepi $3\,\mathrm{mm}$); metode kenaikan singkat (*short-time*) vs. bertahap (*step-by-step*); media perendam.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji standar IEC 60243-1: frekuensi $48$–$62\,\mathrm{Hz}$, toleransi ketebalan spesimen tebal dihaluskan hingga $(3\pm 0{,}2)\,\mathrm{mm}$, pencatatan *breakdown* vs. *flashover* (Sumber: IEC 60243-1, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ringkas: (1) kondisikan sampel, (2) pasang elektroda koaksial membulat untuk mencegah efek tepi tajam, (3) naikkan tegangan hingga pemutus arus aktif, (4) periksa jejak lubang karbonisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengujian lembaran kertas pressboard di dalam minyak transformator mencegah *flashover* tepi sehingga nilai $V_{\mathrm{bd}}$ benar-benar mengukur kekuatan tembus material padatnya. Latihan: Mengapa tepi elektroda wajib dibulatkan dengan radius $3\,\mathrm{mm}$?</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk bahan isolasi padat frekuensi daya; pengujian gas dan minyak memiliki standar IEC terpisah.</p>
  <h4>Keterkaitan</h4><p>Memberikan jangkar kepatuhan standar internasional bagi Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka $E_{\mathrm{bd}}$ dari dua laboratorium dengan tebal sampel dan media perendam berbeda secara mentah.</p>
  </details>

  <details>
  <summary><h3>D. Prinsip Pengukuran ε_r dan tan δ: Sel Pelat Sejajar & Cincin Pelindung</h3></summary>
  <p><strong>Catatan:</strong> Mengulas teknik pengukuran kapasitansi dan faktor disipasi dengan koreksi medan tepi menggunakan *guard ring*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung $\varepsilon_r'$ dan $\tan\delta$ dari data kapasitansi ukur $C_p$, $C_0$, dan hambatan paralel.</p>
  <h4>Poin bahasan</h4><p>Kapasitansi kosong $C_0 = \varepsilon_0 A/d$; rasio $\varepsilon_r' = C_p/C_0$; fungsi *guard electrode* untuk meluruskan garis medan di tepi sampel.</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_r' = \frac{C_p}{C_0} = \frac{C_p d}{\varepsilon_0 A_{\mathrm{eff}}}$; $\tan\delta = \frac{1}{\omega R_p C_p}$ (Sumber: Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) ukur geometri tebal $d$ dan luas efektif elektroda $A_{\mathrm{eff}}$, (2) ukur $C_p$ dan $R_p$ (atau $D = \tan\delta$) pada rentang frekuensi, (3) koreksi kapasitansi parasitik kabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika sel ukur kosong berkapasitansi $C_0 = 20\,\mathrm{pF}$ dan terisi sampel menjadi $C_p = 76\,\mathrm{pF}$ pada $f = 1\,\mathrm{kHz}$, maka $\varepsilon_r' = 3{,}80$. Latihan: Hitung kesalahan relatif $\varepsilon_r'$ bila terdapat celah udara tipis $10\,\mu\mathrm{m}$ di antara elektroda dan sampel kaca tebal $1\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik rongga resonan gelombang mikro atau TDR.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori permitivitas kompleks (Bab 14–15) ke kerja laboratorium nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah udara kontak yang bertindak sebagai kapasitor seri ber-$\varepsilon_r = 1$ dan menurunkan nilai ukur $\varepsilon_r'$.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar Spektroskopi Impedansi Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur karakterisasi pita lebar dari milihertz hingga gigahertz untuk memisahkan kontribusi bulk, batas butir, dan elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu mengenali metode spektroskopi yang tepat untuk masing-masing rentang frekuensi.</p>
  <h4>Poin bahasan</h4><p>Jembatan LCR ($10\,\mathrm{Hz}$–$10\,\mathrm{MHz}$); penganalisis jaringan vektor / VNA ($100\,\mathrm{MHz}$–$40+\,\mathrm{GHz}$); spektroskopi domain waktu/FTIR untuk THz–IR.</p>
  <h4>Definisi &amp; notasi</h4><p>Spektrum lengkap diperoleh dengan memetakan impedansi kompleks $Z^*(\omega) = R(\omega) + iX(\omega)$ menjadi $\varepsilon_r^*(\omega) = \frac{1}{i\omega C_0 Z^*(\omega)}$ (Sumber: Kao, 2004, Bab 2; Cole &amp; Cole, 1941).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: plot data pada diagram Cole–Cole (Bab 14E) dan kurva $\tan\delta(f)$ untuk memisahkan tiap puncak relaksasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam uji kelembapan kertas isolasi transformator, pemindaian frekuensi rendah ($1\,\mathrm{mHz}$–$1\,\mathrm{kHz}$, *Frequency Domain Spectroscopy*) langsung menyingkap lonjakan $\varepsilon_r'$ dan $\tan\delta$ akibat air. Latihan: Tentukan rentang frekuensi alat yang tepat untuk mengamati puncak Debye air cair ($\sim 18\,\mathrm{GHz}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan sinyal perangkat lunak fitting nonlinear.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju studi aplikasi isolasi industri pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jembatan LCR kHz untuk mengukur relaksasi orientasional cairan encer di pita GHz.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Peran Dielektrik dalam Isolasi Peralatan Listrik dan Sintesis Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh konsep mikroskopis, makroskopis, dinamis, dan tembus listrik ke dalam pemilihan bahan isolasi peralatan listrik nyata serta rangkuman estafet buku.</p>
  <details>
  <summary><h3>A. Isolasi Kabel Daya dan Perataan Medan Radial</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep $\varepsilon_r$, $\tan\delta$, dan syarat batas pada isolasi kabel tegangan menengah/tinggi berbahan XLPE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menghitung medan maksimum di permukaan konduktor dalam kabel koaksial dan mengevaluasi margin terhadap $E_{\mathrm{bd}}$.</p>
  <h4>Poin bahasan</h4><p>Distribusi medan $E(r) = \frac{V}{r\ln(b/a)}$; kekuatan XLPE ($\varepsilon_r \approx 2{,}3$, $\tan\delta \lt 0{,}001$); fungsi lapisan semikonduktif untuk menutup rongga.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{\max} = E(a) = \frac{V}{a\ln(b/a)}$; kondisi optimum geometri $b/a = e \approx 2{,}718$ (Sumber: Griffiths, 2023, Bab 4; Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah desain: (1) masukkan tegangan $V$ dan radius luar $b$, (2) minimalkan $E_{\max}$ terhadap radius dalam $a$ dengan $\ln(b/a) = 1$, (3) pastikan $E_{\max} \ll E_{\mathrm{bd}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kabel $20\,\mathrm{kV}$ ($V_{\mathrm{puncak}} \approx 16{,}3\,\mathrm{kV}$ fasa-tanah) dengan $a = 5\,\mathrm{mm}$ dan $b = 13{,}6\,\mathrm{mm}$ ($b/a \approx e$) menghasilkan $E_{\max} \approx 3{,}26\,\mathrm{kV/mm}$, jauh di bawah kekuatan tembus XLPE. Latihan: Mengapa lapisan isolasi harus bebas dari gelembung udara mikroskopis?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalkulasi rugi termal selubung atau arus hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8D, 9E, dan 17B secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menghitung medan kabel koaksial dengan rumus pelat sejajar $V/(b-a)$ sehingga meremehkan medan di inti.</p>
  </details>

  <details>
  <summary><h3>B. Sistem Isolasi Minyak–Kertas pada Transformator Daya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi dua fasa dielektrik (minyak mineral nonpolar + kertas selulosa) sebagai isolator sekaligus pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan mekanisme pembagian medan antara minyak ($\varepsilon_r \approx 2{,}2$) dan kertas ($\varepsilon_r \approx 4{,}0$) beserta dampak kelembapan.</p>
  <h4>Poin bahasan</h4><p>Kompatibilitas $\varepsilon_r$ minyak–kertas; perpindahan beban medan ke komponen ber-$\varepsilon_r$ lebih rendah; peran polarisasi Maxwell–Wagner (Bab 6) saat air masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada susunan seri: $\frac{E_{\mathrm{minyak}}}{E_{\mathrm{kertas}}} = \frac{\varepsilon_{r,\mathrm{kertas}}}{\varepsilon_{r,\mathrm{minyak}}} \approx \frac{4{,}0}{2{,}2} \approx 1{,}82$ (Sumber: Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan syarat batas $D_{\perp}$ kontinu untuk melacak bagian mana yang menerima tekanan listrik tertinggi saat merancang sekat isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Minyak menanggung medan listrik hampir dua kali lebih besar daripada kertas, sehingga kadar air dan partikel pengotor dalam minyak harus dijaga sangat rendah untuk mencegah tembus dini. Latihan: Jelaskan mengapa kenaikan $\tan\delta$ transformator di frekuensi rendah menjadi indikator penuaan kertas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain inti magnetik dan rugi histeresis transformator (dibahas di Buku 14, 16, dan 17).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 6, 10B, dan 17E.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahan ber-$\varepsilon_r$ lebih tinggi (kertas) menerima tegangan medan lebih besar dalam konfigurasi seri.</p>
  </details>

  <details>
  <summary><h3>C. Isolator Keramik dan Polimer pada Jaringan Udara</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan isolator porselen/kaca terhadap isolator komposit silikon pada saluran transmisi tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu menjelaskan peran hidrofobisitas permukaan dalam mencegah *flashover* akibat polusi dan embun.</p>
  <h4>Poin bahasan</h4><p>Porselen ($\varepsilon_r \approx 6$, kuat mekanis) vs. karet silikon ($\varepsilon_r \approx 3$, hidrofobik); desain sirip (*shed*) untuk memperpanjang jarak rambat (*creepage distance*).</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan medan permukaan dan arus bocor permukaan ditentukan oleh konduktivitas lapisan polusi basah dan profil sirip (Sumber: IEC 60243-1, 2013; Kao, 2004, Bab 8).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan risiko *flashover* berdasarkan sudut kontak air pada permukaan isolator bersih vs. terpolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Permukaan hidrofobik silikon memecah lapisan air menjadi tetesan terpisah sehingga jalur arus bocor terputus, mengurangi risiko loncatan bunga api (*flashover*) di daerah pesisir lembap. Latihan: Jelaskan mengapa isolator porselen diberi bentuk berlekuk-lekuk alih-alih silinder lurus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan beban mekanik menara transmisi.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan relevansi sifat permukaan melengkapi sifat *bulk* dielektrik.</p>
  <h4>Kesalahan umum</h4><p>Mengira kegagalan isolator luar ruang terutama disebabkan oleh tembus bodi material.</p>
  </details>

  <details>
  <summary><h3>D. Substrat Dielektrik untuk Elektronika Frekuensi Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria pemilihan substrat PCB/RF berdasarkan kestabilan $\varepsilon_r$ dan rendahnya $\tan\delta$ pada rentang GHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu membandingkan substrat FR-4 standar terhadap PTFE/keramik frekuensi tinggi.</p>
  <h4>Poin bahasan</h4><p>Rugi dielektrik sebanding $f\sqrt{\varepsilon_r}\tan\delta$; dispersi kecepatan fase $v_p = c/\sqrt{\varepsilon_{r,\mathrm{eff}}}$; kestabilan termal.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_p = \frac{c}{\sqrt{\varepsilon_{r,\mathrm{eff}}}}$; atenuasi dielektrik per satuan panjang $\alpha_d \approx \frac{\pi f\sqrt{\varepsilon_{r,\mathrm{eff}}}}{c}\tan\delta$ (Sumber: Jackson, 1998, Bab 7; Kao, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi atenuasi sinyal pada frekuensi target: bila panjang saluran beberapa sentimeter dan $\alpha_d L$ besar, wajib beralih ke bahan rugi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $f = 10\,\mathrm{GHz}$, substrat FR-4 ($\varepsilon_r \approx 4{,}4$, $\tan\delta \approx 0{,}02$) meredam sinyal jauh lebih kuat dibandingkan PTFE ($\varepsilon_r \approx 2{,}1$, $\tan\delta \approx 0{,}001$) — rasio $\alpha_d$ sekitar $29\times$ lebih besar! Latihan: Hitung kecepatan rambat gelombang di dalam substrat dengan $\varepsilon_{r,\mathrm{eff}} = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain impedansi karakteristik *microstrip* 50 ohm secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14–15 ke dunia komunikasi nirkabel modern.</p>
  <h4>Kesalahan umum</h4><p>Memilih substrat RF semata berdasarkan biaya murah tanpa mengecek $\tan\delta$ pada frekuensi kerja.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Peta Konsep Buku 10 dan Estafet ke Buku 11–12</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan satu peta konseptual utuh dari momen dipol atomik hingga isolasi tegangan tinggi, serta jembatan jelas ke buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa mampu merangkai kembali hubungan $\mathbf{p} \to \alpha \to \mathbf{E}_{\mathrm{loc}} \to \mathbf{P}, \mathbf{D} \to \varepsilon_r^*(\omega) \to E_{\mathrm{bd}}$.</p>
  <h4>Poin bahasan</h4><p>Alur besar Buku 10 (mikroskopis $\to$ makroskopis $\to$ lokal $\to$ dinamis $\to$ aplikasi); serah terima ke Buku 11 (kapasitor rangkaian seri/paralel &amp; konstruksi) dan Buku 12 (ferroelektrik &amp; piezoelektrik).</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai logika: $p_0, \alpha(\omega) \xrightarrow{\text{Lorentz/Onsager}} \varepsilon_r^*(\omega) \xrightarrow{\text{Maxwell}} \mathbf{D}, u_e, p_{\mathrm{loss}}, E_{\mathrm{bd}}$ (Sumber: Griffiths, 2023, Bab 4; Zangwill, 2013, Bab 6; Kao, 2004, Bab 1–2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa 4 pertanyaan saat menganalisis bahan dielektrik baru: (1) mekanisme polarisasi apa yang aktif? (2) apakah model gas/CM/Onsager sah? (3) berapa $\tan\delta$ di frekuensi kerja? (4) apakah $E_{\max} \lt E_{\mathrm{bd}}$?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan peta ini, pembaca siap melangkah ke Buku 11 untuk merancang jaringan kapasitor nyata serta ke Buku 12 untuk menelaah bahan ferroelektrik yang mematahkan asumsi linearitas. Latihan: Susun diagram alir 1 halaman yang merangkum seluruh persamaan kunci Buku 10 beserta syarat berlakunya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuka bahasan magnetisme (Buku 13–17) atau rangkaian RLC lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 18 bab Buku 10 secara utuh dan siap produksi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh bahan dielektrik mengikuti persamaan statis ideal tanpa mengecek frekuensi, suhu, dan batas tembus.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ol>
<li>Clausius, R. (1879). <em>Die Mechanische Behandlung der Electricität</em>. Vieweg+Teubner Verlag (cetak ulang). DOI: <a href="https://doi.org/10.1007/978-3-663-20232-5">https://doi.org/10.1007/978-3-663-20232-5</a>.</li>
<li>Cole, K. S., &amp; Cole, R. H. (1941). Dispersion and Absorption in Dielectrics I. Alternating Current Characteristics. <em>The Journal of Chemical Physics</em>, 9(4), 341–351. DOI: <a href="https://doi.org/10.1063/1.1750906">https://doi.org/10.1063/1.1750906</a>.</li>
<li>Debye, P. (1929). <em>Polar Molecules</em>. New York: Chemical Catalog Company.</li>
<li>Griffiths, D. J. (2023). <em>Introduction to Electrodynamics</em> (5th ed.). Cambridge: Cambridge University Press. ISBN: 978-1-009-39775-9. DOI: <a href="https://doi.org/10.1017/9781009397735">https://doi.org/10.1017/9781009397735</a>.</li>
<li>IEC 60243-1 (2013). <em>Electric strength of insulating materials — Test methods — Part 1: Tests at power frequencies</em> (Ed. 3.0). Geneva: International Electrotechnical Commission.</li>
<li>Jackson, J. D. (1998). <em>Classical Electrodynamics</em> (3rd ed.). New York: Wiley. ISBN: 978-0-471-30932-1.</li>
<li>Kao, K. C. (2004). <em>Dielectric Phenomena in Solids</em>. San Diego: Academic Press / Elsevier. ISBN: 978-0-12-396561-5.</li>
<li>Kittel, C. (2005). <em>Introduction to Solid State Physics</em> (8th ed.). Hoboken: Wiley. ISBN: 978-0-471-41526-8.</li>
<li>Mossotti, O. F. (1850). Discussione analitica sull'influenza che l'azione di un mezzo dielettrico ha sulla distribuzione dell'elettricità alla superficie di più corpi elettrici disseminati in esso. <em>Memorie di Matematica e di Fisica della Società Italiana delle Scienze</em>, 24, 49–74.</li>
<li>NIST (2024). <em>2022 CODATA Recommended Values: Vacuum Electric Permittivity</em>. National Institute of Standards and Technology. URL: <a href="https://physics.nist.gov/cgi-bin/cuu/Value?ep0">https://physics.nist.gov/cgi-bin/cuu/Value?ep0</a>.</li>
<li>Onsager, L. (1936). Electric Moments of Molecules in Liquids. <em>Journal of the American Chemical Society</em>, 58(8), 1486–1493. DOI: <a href="https://doi.org/10.1021/ja01299a050">https://doi.org/10.1021/ja01299a050</a>.</li>
<li>Purcell, E. M., &amp; Morin, D. J. (2013). <em>Electricity and Magnetism</em> (3rd ed.). Cambridge: Cambridge University Press. ISBN: 978-1-107-01402-2. DOI: <a href="https://doi.org/10.1017/CBO9781139012973">https://doi.org/10.1017/CBO9781139012973</a>.</li>
<li>Zangwill, A. (2013). <em>Modern Electrodynamics</em>. Cambridge: Cambridge University Press. ISBN: 978-0-521-89697-9.</li>
</ol>
</details>
