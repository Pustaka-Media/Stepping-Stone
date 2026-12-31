<h1>Instrumen Optik: Mikroskop, Teleskop, dan Kamera</h1>

<h2>Daftar Bab Buku 39</h2>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 03. FISIKA</li>
<li><strong>Cabang:</strong> Fisika Atom, Molekul, dan Optik</li>
<li><strong>Rumpun:</strong> Optika Klasik</li>
<li><strong>Nomor / Berkas:</strong> Buku 39 (Blueprint Buku 39.md)</li>
<li><strong>Judul:</strong> Instrumen Optik: Mikroskop, Teleskop, dan Kamera</li>
<li><strong>Target Pembaca:</strong> Mahasiswa S1 fisika/teknik, peneliti laboratorium optik, dan praktisi pencitraan ilmiah.</li>
<li><strong>Cakupan:</strong> Perbesaran mikroskop; apertur numerik (NA); batas resolusi Abbe dan Rayleigh; teknik imersi minyak; desain okuler; teleskop refraktor dan reflektor; resolusi sudut Dawes; lensa kamera, f-number, dan depth of field; sensor CCD/CMOS (QE, FWC, SNR); pencuplikan Nyquist; fungsi transfer modulasi (MTF); serta kalibrasi instrumen.</li>
<li><strong>Batas Cakupan:</strong> TIDAK membahas mikroskopi elektron (SEM/TEM, ranah Nanosains dan Nanomaterial), pengolahan citra digital berbasis perangkat lunak, maupun derivasi mendalam aberasi Seidel (Buku 38) dan Optika Fourier (Buku 40).</li>
</ul>

<details>
<summary><h2>Bab 1: Kedudukan Instrumen Optik dan Parameter Sistem Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga keluarga besar instrumen optik pencitraan (mikroskop, teleskop, dan kamera) beserta parameter sistem gabungan sebelum masuk ke rincian tiap alat.</p>
  <details>
  <summary><h3>A. Taksonomi instrumen optik virtual dan citra nyata</h3></summary>
  <p><strong>Catatan:</strong> Membedakan instrumen pengamatan visual langsung dengan instrumen perekam detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan mikroskop, teleskop, dan kamera berdasarkan jenis citra keluaran, jarak objek kerja, dan penerima akhir cahaya [S-1].</p>
  <h4>Poin bahasan</h4><p>Instrumen pengamatan mata (lup, mikroskop visual, teleskop visual); instrumen proyeksi detektor (kamera, fotomikrografi, astrografi); metrik utama perbesaran sudut versus perbesaran linear [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\theta} = \theta' / \theta_0$ (perbesaran sudut tanpa satuan); $m = y' / y$ (perbesaran linear transversal); $s_o$ jarak objek, $s_i$ jarak citra [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan mode kerja: bila penerima adalah retina mata yang rileks, gunakan berkas keluar sejajar ($s_i \to -\infty$) dan hitung $M_\theta$; bila penerima adalah sensor CCD/CMOS, terapkan fokus nyata $1/s_o + 1/s_i = 1/f$ dan hitung $m = -s_i/s_o$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera dengan $f = 50\ \text{mm}$ memotret objek pada $s_o = 2{,}05\ \text{m}$ menghasilkan $s_i = 51{,}25\ \text{mm}$ dan $m = -0{,}025$. Latihan: hitung $s_i$ dan $m$ untuk $f = 85\ \text{mm}$ pada $s_o = 1{,}785\ \text{m}$ (jawaban: $s_i = 89{,}25\ \text{mm}$, $m = -0{,}050$) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas optika geometris paraksial untuk klasifikasi sistem; batas difraksi dibahas di Bab 6 dan 11. Tidak membahas instrumen elektron seperti SEM/TEM.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi taksonomi bagi Bab 2 (apertur), Bab 4 (mikroskop), Bab 9 (teleskop), dan Bab 12 (kamera).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus perbesaran linear $m$ untuk teleskop afokal yang seharusnya diukur dengan perbesaran sudut $M_\theta$.</p>
  </details>
  <details>
  <summary><h3>B. Konvensi tanda dan persamaan lensa tipis berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menyeragamkan konvensi tanda Cartesian dan pelacakan sinar dua lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan metode lensa tipis berurutan untuk menghitung posisi dan ukuran citra akhir pada sistem dua elemen seperti mikroskop dan teleskop [S-1].</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda Cartesian; citra lensa pertama sebagai objek lensa kedua; pemisahan fisik $d$ antar-lensa; citra virtual sebagai objek nyata atau maya [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{f_j} = \frac{1}{s_{o,j}} + \frac{1}{s_{i,j}}$; $s_{o,2} = d - s_{i,1}$; $m_{\text{tot}} = m_1 m_2$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $s_{i,1}$ dari $f_1, s_{o,1}$; (2) tentukan $s_{o,2} = d - s_{i,1}$ (bila $s_{o,2} < 0$, objek bersifat maya); (3) hitung $s_{i,2}$ dari $f_2$; (4) evaluasi $m_{\text{tot}} = (-s_{i,1}/s_{o,1})(-s_{i,2}/s_{o,2})$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1 = 10\ \text{mm}$, $s_{o,1} = 10{,}6\ \text{mm}$ memberi $s_{i,1} = 176{,}7\ \text{mm}$. Dengan $d = 200\ \text{mm}$ dan $f_2 = 25\ \text{mm}$, $s_{o,2} = 23{,}3\ \text{mm}$ dan $s_{i,2} = -342{,}6\ \text{mm}$. Latihan: ubah $d$ menjadi $201{,}7\ \text{mm}$ dan pastikan $s_{i,2} \to -\infty$ [S-1].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan lensa tipis paraksial. Aberasi elemen tebal mengacu pada Buku 38.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk analisis perbesaran mikroskop (Bab 4) dan jarak tabung teleskop (Bab 9).</p>
  </details>
  <details>
  <summary><h3>C. Panjang fokus efektif dan titik prinsipal sistem majemuk</h3></summary>
  <p><strong>Catatan:</strong> Meringkas banyak elemen lensa menjadi satu pasangan bidang prinsipal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fokus efektif (EFL) dan posisi bidang prinsipal untuk kombinasi dua lensa terpisah [S-6].</p>
  <h4>Poin bahasan</h4><p>Rumus Gullstrand untuk dua lensa tipis; jarak fokus belakang (BFL); jarak fokus depan (FFL); pemendekan fisik desain telefoto [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{f_{\text{eff}}} = \frac{1}{f_1} + \frac{1}{f_2} - \frac{d}{f_1 f_2}$; $\text{BFL} = f_{\text{eff}}\left(1 - \frac{d}{f_1}\right)$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $f_1, f_2, d$ dengan satuan seragam (mm). Periksa tanda: bila $f_2 < 0$ dan $|f_2| < f_1$, sistem membentuk lensa telefoto dengan $\text{BFL} < f_{\text{eff}}$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa telefoto $f_1 = 100\ \text{mm}$, $f_2 = -50\ \text{mm}$, $d = 65\ \text{mm}$ memberi $1/f_{\text{eff}} = 0{,}01 - 0{,}02 + 0{,}013 = 0{,}003\ \text{mm}^{-1}$, jadi $f_{\text{eff}} = 333{,}3\ \text{mm}$ dan $\text{BFL} = 116{,}7\ \text{mm}$. Latihan: hitung $f_{\text{eff}}$ dan $\text{BFL}$ untuk $d = 60\ \text{mm}$ (jawaban: $f_{\text{eff}} = 500\ \text{mm}$, $\text{BFL} = 200\ \text{mm}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan ketebalan kaca tiap elemen secara terpisah; lensa tebal dibahas dengan matriks ABCD di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada desain lensa kamera telefoto (Bab 12) dan teleskop Cassegrain (Bab 10).</p>
  </details>
  <details>
  <summary><h3>D. Etendue dan kekekalan kecerahan optik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas fundamental bahwa instrumen pasif tidak dapat melampaui kecerahan sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung etendue (throughput geometris) untuk menilai efisiensi pengumpulan cahaya instrumen [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi etendue $G = A\Omega$; kekekalan radiansi $L / n^2$; kaitan $G$ dengan diameter apertur dan bidang pandang [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$G = n^2 A \Omega \approx n^2 A \pi \sin^2\theta$ (satuan $\text{m}^2\cdot\text{sr}$); radiansi $L$ ($\text{W}\cdot\text{m}^{-2}\cdot\text{sr}^{-1}$) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $G$ pada bidang objek dan bidang detektor; untuk sistem tanpa rugi refleksi atau vinyet, $G_{\text{det}} \le G_{\text{obj}}$ harus terpenuhi. Bila $G_{\text{det}} < G_{\text{obj}}$, sebagian cahaya terbuang [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor lebar $A = 10^{-5}\ \text{m}^2$ menerima berkas $f/2$ ($\sin\theta \approx 1/(2\cdot 2) = 0{,}25$), sehingga $G \approx 10^{-5}\pi(0{,}0625) = 1{,}96\times 10^{-6}\ \text{m}^2\cdot\text{sr}$. Latihan: hitung kenaikan $G$ saat lensa diganti dari $f/4$ ke $f/2$ (jawaban: faktor $4$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan serapan medium, refleksi Fresnel permukaan lensa, dan hamburan internal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran apertur (Bab 2) dengan daya kumpul teleskop (Bab 11) dan sinyal sensor (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Mengira perbesaran tinggi dapat memperterang permukaan nebula yang diperluas melampaui kecerahan aslinya.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran rugi optik dan transmisi spektral</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kehilangan intensitas melalui permukaan lensa tanpa dan dengan pelapisan antirefleksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan transmisi total instrumen majemuk berdasarkan jumlah permukaan optik dan koefisien refleksi Fresnel [S-5].</p>
  <h4>Poin bahasan</h4><p>Refleksi Fresnel tegak lurus; pengaruh jumlah elemen udara-kaca; efektivitas lapisan AR tunggal $\text{MgF}_2$ dan multi-layer; transmisi total sistem [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$R = \left(\frac{n-1}{n+1}\right)^2$; $T_{\text{tot}} = (1 - R)^N$ untuk $N$ permukaan udara-kaca identik [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $R$ dari indeks bias kaca $n$; (2) hitung jumlah antarmuka udara-kaca $N$; (3) evaluasi $T_{\text{tot}} = (1-R)^N$; (4) bandingkan dengan lapisan AR ($R_{\text{AR}} \approx 0{,}005\text{--}0{,}015$) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca $n=1{,}5$ memiliki $R = 0{,}04$ per permukaan. Pada lensa 10 permukaan tanpa pelapis, $T_{\text{tot}} = 0{,}96^{10} = 0{,}665$ ($66{,}5\%$). Dengan AR $R=0{,}005$, $T_{\text{tot}} = 0{,}995^{10} = 0{,}951$. Latihan: hitung $T_{\text{tot}}$ untuk 16 permukaan tanpa AR (jawaban: $52{,}0\%$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Asumsi insidensi normal dan mengabaikan serapan massal kaca di rentang UV atau inframerah dekat.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan desain teleskop elemen sedikit (Bab 9-10) dan rasio sinyal terhadap derau kamera (Bab 15).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Apertur, Pupil, Berhenti Medan, dan Vinyet</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengendalian berkas cahaya di dalam instrumen melalui aperture stop, entrance/exit pupil, field stop, dan efek vinyet pada tepi citra.</p>
  <details>
  <summary><h3>A. Aperture stop, entrance pupil, dan exit pupil</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi elemen fisik pembatas berkas cahaya dari titik objek aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan aperture stop serta menghitung lokasi dan ukuran entrance pupil (EP) dan exit pupil (XP) sistem optik [S-6].</p>
  <h4>Poin bahasan</h4><p>Definisi aperture stop (AS); EP sebagai citra AS oleh elemen di depannya; XP sebagai citra AS oleh elemen di belakangnya; peran pupil keluar terhadap eye relief [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{EP}$: citra AS ke ruang objek; $\text{XP}$: citra AS ke ruang citra; $D_{\text{XP}} = D_{\text{EP}} / |M_\theta|$ untuk sistem afokal [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) petakan setiap diafragma/bingkai lensa ke ruang objek; (2) diafragma yang membentuk sudut paling kecil dari titik objek aksial adalah AS; (3) petakan AS ke belakang melalui seluruh lensa di belakangnya untuk memperoleh XP [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop dengan $D_{\text{EP}} = 100\ \text{mm}$ dan $M_\theta = 25\times$ menghasilkan $D_{\text{XP}} = 4{,}0\ \text{mm}$. Latihan: jika pupil mata pengamat siang hari $3\ \text{mm}$, hitung fraksi cahaya yang terpotong jika $D_{\text{XP}} = 6\ \text{mm}$ (jawaban: $(6^2-3^2)/6^2 = 75\%$ luas berkas terbuang) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat untuk titik objek pada sumbu optik; berkas luar-sumbu juga dipengaruhi oleh field stop dan vinyet.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan perbesaran efektif teleskop (Bab 11) dan diafragma iris lensa kamera (Bab 12).</p>
  </details>
  <details>
  <summary><h3>B. Field stop dan penentuan bidang pandang sudut</h3></summary>
  <p><strong>Catatan:</strong> Membatasi luas citra yang diterima tanpa meredupkan bagian tengah secara tidak merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter field stop yang dibutuhkan untuk menghasilkan bidang pandang linear atau sudut tertentu [S-5].</p>
  <h4>Poin bahasan</h4><p>Letak field stop pada bidang citra perantara; field number (FN) mikroskop; apparent field of view (AFOV) dan true field of view (TFOV) teleskop [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TFOV} \approx \frac{\text{AFOV}}{|M_\theta|}$; $\text{TFOV (rad)} \approx \frac{D_{\text{FS}}}{f_{\text{obj}}}$; $\text{FOV}_{\text{mikro}} = \frac{\text{FN}}{M_{\text{obj}}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk teleskop, ukur diameter diafragma dalam okuler ($D_{\text{FS}}$) dan bagi dengan $f_{\text{obj}}$ untuk mendapat TFOV dalam radian (kalikan $57{,}3$ untuk derajat). Untuk mikroskop, bagi FN dengan perbesaran objektif [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $f_{\text{obj}} = 1000\ \text{mm}$ memakai okuler dengan $D_{\text{FS}} = 27\ \text{mm}$ memberi $\text{TFOV} = 0{,}027\ \text{rad} = 1{,}55^\circ$. Latihan: hitung FOV objek untuk mikroskop ber-FN $22\ \text{mm}$ dan objektif $40\times$ (jawaban: $0{,}55\ \text{mm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Rumus sudut kecil akurat untuk $\text{TFOV} < 10^\circ$; untuk okuler ultra-lebar gunakan $\tan(\text{TFOV}/2) = D_{\text{FS}}/(2 f_{\text{obj}})$.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pada pemilihan okuler (Bab 8) dan dimensi sensor kamera (Bab 14).</p>
  </details>
  <details>
  <summary><h3>C. Vinyet mekanis dan hukum penurunan iluminasi cos^4</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa tepi citra tampak lebih gelap daripada pusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab vinyet mekanis akibat halangan bingkai lensa dengan penurunan iluminasi alami cosinus pangkat empat [S-6].</p>
  <h4>Poin bahasan</h4><p>Vinyet mekanis pada berkas miring; faktor $\cos^4\theta$ pada lensa tipis; peran bukaan diafragma kecil untuk meratakan kecerahan tepi [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\theta) = E(0)\cos^4\theta$ (iluminasi relatif tanpa vinyet mekanis); $\theta$ sudut medan di ruang citra [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio $E(\theta)/E(0)$ dari sudut setengah medan $\theta = \arctan(h / f_{\text{eff}})$ dengan $h$ jarak sudut sensor dari pusat. Periksa apakah tabung lensa memotong berkas tepi sebelum sampai ke sensor [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa sudut lebar dengan $\theta = 35^\circ$ mengalami $E(35^\circ)/E(0) = \cos^4(35^\circ) = 0{,}450$ (penurunan sekitar $1{,}15\ \text{EV}$). Latihan: hitung iluminasi relatif pada $\theta = 20^\circ$ (jawaban: $0{,}779$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek pergeseran pupil keluar yang mengurangi atau memperbesar penurunan dibandingkan hukum $\cos^4\theta$ ideal.</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pencahayaan merata sensor CCD/CMOS (Bab 14) dan flat-field calibration (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menyangka vinyet sudut lebar bisa dihilangkan sepenuhnya hanya dengan mengecilkan apertur; vinyet mekanis berkurang, namun $\cos^4\theta$ tetap ada.</p>
  </details>
  <details>
  <summary><h3>D. Baffle, diafragma glare, dan kontrol cahaya nyasar</h3></summary>
  <p><strong>Catatan:</strong> Menekan refleksi dinding tabung internal agar kontras citra tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang penempatan baffle internal sederhana untuk memblokir berkas cahaya langsung di luar bidang pandang [S-5].</p>
  <h4>Poin bahasan</h4><p>Sumber stray light; geometri tabung teleskop dan lens hood kamera; lapisan cat hitam matte dan gerigi mikro; efek veiling glare terhadap kontras [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{eff}} = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min} + 2 I_{\text{glare}}}$; $I_{\text{glare}}$ intensitas cahaya nyasar seragam [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis batas sinar dari tepi bidang fokus ke tepi depan tabung dan ke permukaan dalam; letakkan cincin baffle pada titik potong yang tidak memotong kerucut cahaya citra [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: target kontras ideal $0{,}80$ ($I_{\max}=0{,}9, I_{\min}=0{,}1$) yang terkena $I_{\text{glare}}=0{,}15$ turun kontrasnya menjadi $(0{,}9-0{,}1)/(0{,}9+0{,}1+0{,}3) = 0{,}615$. Latihan: hitung kontras bila $I_{\text{glare}}=0{,}05$ (jawaban: $0{,}727$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan geometri penahanan berkas tingkat pertama; hamburan Mie/Rayleigh permukaan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan perancangan teleskop Cassegrain (Bab 10) dan kontras MTF (Bab 17).</p>
  </details>
  <details>
  <summary><h3>E. Eye relief dan posisi pupil pengamatan nyaman</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan lokasi exit pupil untuk kenyamanan mata dan pengguna kacamata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak eye relief pada okuler dan memahami kompromi terhadap diameter lensa mata serta panjang fokus [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi eye relief; batas minimum nyaman ($12\text{--}15\ \text{mm}$ untuk berkacamata); konsekuensi black-out atau kidney-beaning bila eye relief terlalu besar [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{ER} \approx s_{i,\text{obj-eye}}$ diukur dari permukaan luar lensa mata okuler; untuk lensa tunggal $\text{ER} \approx 0{,}7 f_{\text{eye}}\text{--}0{,}8 f_{\text{eye}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak XP dari lensa mata sebagai citra objektif yang dibentuk oleh okuler. Pastikan nilai $\text{ER}$ lebih besar dari jarak kornea ke permukaan luar kacamata ($\approx 15\ \text{mm}$) jika dirancang untuk pengguna kacamata [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: okuler Plossl $f = 10\ \text{mm}$ umumnya memiliki $\text{ER} \approx 7\ \text{mm}$, sehingga menyulitkan pengguna kacamata. Latihan: estimasi $\text{ER}$ untuk Plossl $f = 25\ \text{mm}$ (jawaban: sekitar $17{,}5\ \text{mm}$, nyaman untuk berkacamata) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Nilai faktor $0{,}7\text{--}0{,}8$ merupakan aturan empiris untuk Plossl/Orthoscopic, bukan desain multi-elemen panjang seperti lensa Barlow internal.</p>
  <h4>Keterkaitan</h4><p>Memandu pemilihan jenis okuler pada Bab 8.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kaca Pembesar (Lup) dan Optika Penglihatan Manusia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mata manusia sebagai detektor biologis referensi sekaligus kaca pembesar tunggal sebagai fondasi perbesaran sudut.</p>
  <details>
  <summary><h3>A. Parameter optik mata dan jarak titik dekat standar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan referensi penglihatan baku 25 cm pada perhitungan perbesaran alat bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan titik dekat ($N = 25\ \text{cm}$), titik jauh, akomodasi, dan ukuran sudut objek tanpa alat bantu [S-1].</p>
  <h4>Poin bahasan</h4><p>Lensa kristalin dan otot siliaris; konvensi $N = 25\ \text{cm}$ ($0{,}25\ \text{m}$); ketajaman sudut mata ($\approx 1\ \text{arcmin}$); pupil adaptasi terang dan gelap [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_0 \approx \frac{h}{N}$ dengan $N = 0{,}25\ \text{m}$; resolusi mata ideal $\approx 2{,}9 \times 10^{-4}\ \text{rad}$ ($\approx 1'$) [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan alat bantu optik secara objektif, selalu gunakan $\theta_0 = h/N$ sebagai sudut referensi penyebut pada definisi $M_\theta = \theta' / \theta_0$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objek setinggi $1\ \text{mm}$ pada $N = 250\ \text{mm}$ memiliki sudut $\theta_0 = 4\times 10^{-3}\ \text{rad} = 13{,}75'$. Latihan: hitung tinggi minimum huruf yang membentuk sudut $5'$ pada jarak $25\ \text{cm}$ (jawaban: $0{,}36\ \text{mm}$) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas patologi retina atau koreksi bedah refraktif; fokus hanya sebagai parameter acuan instrumen.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perbesaran lup (Subbab 3.B) serta pengamatan okuler mikroskop dan teleskop (Bab 4 dan 9).</p>
  </details>
  <details>
  <summary><h3>B. Perbesaran sudut lup: mata rileks versus berakomodasi maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua kondisi pengamatan klasik pada kaca pembesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung perbesaran sudut lup untuk mata rileks dan mata berakomodasi maksimum [S-1].</p>
  <h4>Poin bahasan</h4><p>Objek tepat di titik fokus ($s_o = f$); objek di dalam titik fokus ($s_i = -N$); pengaruh jarak mata ke lensa $L$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\text{rileks}} = \frac{N}{f}$; $M_{\text{maks}} = 1 + \frac{N}{f}$ (lensa menempel mata); $M = \frac{N - L}{f} + 1$ bila ada jarak mata-lensa $L$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $f$ dalam cm, lalu gunakan $N = 25\ \text{cm}$. Jika pengamat memakai kacamata atau menahan lup jauh dari mata ($L > 0$), koreksi dengan suku $N - L$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lup $f = 5\ \text{cm}$ memberi $M_{\text{rileks}} = 5\times$ dan $M_{\text{maks}} = 6\times$. Latihan: jika mata berada $L = 5\ \text{cm}$ di belakang lup dengan citra di $-25\ \text{cm}$, hitung perbesaran (jawaban: $1 + 20/5 = 5\times$) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Asumsi lensa tipis tanpa aberasi sferis tepi; pada perbesaran $>10\times$, lup tunggal mengalami distorsi dan kromatik berat.</p>
  <h4>Keterkaitan</h4><p>Langsung diperluas menjadi persamaan okuler mikroskop pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbesaran maksimum selalu lebih baik digunakan, padahal menyebabkan kelelahan akomodasi cepat.</p>
  </details>
  <details>
  <summary><h3>C. Desain lup majemuk: doublet akromatik dan triplet Hastings</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi aberasi tepi pada kaca pembesar berdaya tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan performa optik lup lensa tunggal, doublet akromatik, dan triplet Hastings dalam aplikasi inspeksi [S-6].</p>
  <h4>Poin bahasan</h4><p>Aberasi kromatik dan distorsi bantalan pada lensa cembung tunggal; kompensasi dispersi kaca crown-flint; bidang datar pada triplet Hastings [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dispersi akromat: $\frac{\phi_1}{\nu_1} + \frac{\phi_2}{\nu_2} = 0$, dengan $\phi = 1/f$ dan $\nu$ bilangan Abbe [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih kaca crown ($\nu_1$ besar) dan flint ($\nu_2$ kecil) sehingga daya total $\phi = \phi_1 + \phi_2$ tetap positif sambil meniadakan selisih fokus warna biru-merah [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: doublet dengan $\phi = 0{,}04\ \text{mm}^{-1}$ ($f=25\ \text{mm}$), $\nu_1=64$, $\nu_2=36$ memberi $\phi_1 = 0{,}0914\ \text{mm}^{-1}$ ($f_1 = 10{,}9\ \text{mm}$) dan $\phi_2 = -0{,}0514\ \text{mm}^{-1}$ ($f_2 = -19{,}4\ \text{mm}$). Latihan: verifikasi bahwa $\phi_1/\nu_1 + \phi_2/\nu_2 = 0$ [S-6].</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail aberasi Seidel dan kurva kaca katalog merujuk ke Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemahaman dari lensa tunggal ke lensa okuler majemuk (Bab 8).</p>
  </details>
  <details>
  <summary><h3>D. Pupil mata sebagai batas difraksi pengamatan visual</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan diameter pupil dengan batas ketajaman maksimum pengamatan langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas resolusi sudut difraksi mata dan membandingkannya dengan perbesaran maksimum berguna alat bantu [S-5].</p>
  <h4>Poin bahasan</h4><p>Diameter pupil siang ($2\text{--}3\ \text{mm}$) dan malam ($6\text{--}7\ \text{mm}$); cakram Airy di retina; perbesaran kosong (empty magnification) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_{\text{Airy}} = 1{,}22 \frac{\lambda}{D_{\text{pupil}}}$ (radian) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\lambda = 550\ \text{nm}$ dan $D_{\text{pupil}}$ aktual. Bila sudut celah yang diperbesar alat sudah melampaui $\theta_{\text{Airy}}$, penambahan perbesaran tidak lagi menambah detail baru [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $D_{\text{pupil}} = 2{,}5\ \text{mm}$ dan $\lambda = 550\ \text{nm}$, $\theta_{\text{Airy}} = 1{,}22(550\times 10^{-9})/(2{,}5\times 10^{-3}) = 2{,}68\times 10^{-4}\ \text{rad} = 0{,}92'$. Latihan: hitung untuk pupil $6\ \text{mm}$ (jawaban: $0{,}38'$, namun aberasi mata nyata umumnya membatasi di sekitar $1'$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kepadatan fotoreseptor kerucut fovea yang membatasi sampling spasial retina secara biologis.</p>
  <h4>Keterkaitan</h4><p>Dasar aturan praktis perbesaran maksimum berguna pada mikroskop (Bab 6) dan teleskop (Bab 11).</p>
  </details>
  <details>
  <summary><h3>E. Adaptasi cahaya dan efek Purkinje dalam pengamatan malam</h3></summary>
  <p><strong>Catatan:</strong> Memahami perubahan sensitivitas spektral mata pada instrumen astronomi visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan penglihatan fotopik (kerucut) dan skotopik (batang) saat mengamati objek redup melalui teleskop [S-5].</p>
  <h4>Poin bahasan</h4><p>Puncak sensitivitas fotopik ($\approx 555\ \text{nm}$) versus skotopik ($\approx 507\ \text{nm}$); pengamatan averted vision; pemilihan filter pengamatan [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi luminosi relatif $V(\lambda)$ (fotopik) dan $V'(\lambda)$ (skotopik) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat merancang pengujian teleskop malam, gunakan $\lambda \approx 507\text{--}510\ \text{nm}$ untuk estimasi kecerahan skotopik nebula, sedangkan ketajaman bintang ganda terang tetap diuji di sekitar $550\ \text{nm}$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bintang merah terang dan bintang biru redup tampak berubah kecerahan relatifnya saat pengamatan beralih dari senja ke malam penuh akibat pergeseran puncak dari $555\ \text{nm}$ ke $507\ \text{nm}$. Latihan: hitung rasio energi per foton pada $507\ \text{nm}$ versus $555\ \text{nm}$ (jawaban: $555/507 = 1{,}095$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Bersifat pengantar operasional instrumen; biologi retina lengkap berada di bidang Kedokteran/Biologi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi kecerahan exit pupil teleskop pada Bab 11.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Mikroskop Majemuk: Arsitektur Lensa dan Perbesaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara kerja mikroskop majemuk modern, baik sistem panjang tabung terbatas (160 mm) maupun infinity-corrected.</p>
  <details>
  <summary><h3>A. Pembentukan citra dua tahap: objektif dan okuler</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri lintasan sinar dari spesimen kecil menuju citra virtual besar di retina.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan perbesaran total mikroskop majemuk sebagai hasil kali perbesaran lateral objektif dan perbesaran sudut okuler [S-1].</p>
  <h4>Poin bahasan</h4><p>Objek sedikit di luar $f_{\text{obj}}$; citra perantara nyata dan terbalik; okuler sebagai lup untuk citra perantara; panjang tabung optik $L$ ($160\ \text{mm}$) [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\text{obj}} = -\frac{L}{f_{\text{obj}}}$; $M_{\text{eye}} = \frac{N}{f_{\text{eye}}}$; $M_{\text{net}} = -\frac{(16\ \text{cm})(25\ \text{cm})}{f_{\text{obj}} f_{\text{eye}}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan panjang konsisten (semua dalam cm atau mm). Tanda negatif menunjukkan citra akhir terbalik relatif terhadap spesimen [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_{\text{obj}} = 4\ \text{mm}$ ($0{,}4\ \text{cm}$) dan $f_{\text{eye}} = 25\ \text{mm}$ ($2{,}5\ \text{cm}$) menghasilkan $M_{\text{obj}} = -40\times$, $M_{\text{eye}} = 10\times$, dan $M_{\text{net}} = -400\times$. Latihan: hitung $M_{\text{net}}$ jika $f_{\text{obj}} = 1{,}6\ \text{mm}$ dan $f_{\text{eye}} = 16\ \text{mm}$ (jawaban: $-1562{,}5\times$) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada definisi tabung optik standar $160\ \text{mm}$ dan mata rileks ($s_i \to -\infty$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori lup (Bab 3) dengan syarat resolusi Abbe pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak kerja (working distance) sama dengan $f_{\text{obj}}$; pada lensa majemuk jarak kerja biasanya jauh lebih pendek.</p>
  </details>
  <details>
  <summary><h3>B. Sistem optik terkoreksi tak hingga (infinity-corrected)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan standar arsitektur mikroskop riset modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbesaran objektif pada sistem infinity-corrected menggunakan lensa tabung (tube lens) [S-2].</p>
  <h4>Poin bahasan</h4><p>Spesimen pada bidang fokus depan objektif; berkas kolimasi antar-objektif dan lensa tabung; kemudahan penyisipan filter fluoresensi dan prisma DIC [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\text{obj}} = \frac{f_{\text{tube}}}{f_{\text{obj}}}$ (misalnya $f_{\text{tube}} = 200\ \text{mm}$ pada Nikon, $180\ \text{mm}$ pada Olympus, $200\ \text{mm}$ pada Leica) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila objektif merek tertentu dipasang pada lensa tabung merek lain, hitung perbesaran efektif baru dengan mengalikan label objektif terhadap rasio $f_{\text{tube,aktual}} / f_{\text{tube,desain}}$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif $20\times$ rancangan $f_{\text{tube}} = 200\ \text{mm}$ ($f_{\text{obj}} = 10\ \text{mm}$) yang dipasang pada lensa tabung $180\ \text{mm}$ menghasilkan perbesaran aktual $18\times$. Latihan: hitung $f_{\text{obj}}$ untuk objektif $60\times$ pada $f_{\text{tube}} = 200\ \text{mm}$ (jawaban: $3{,}33\ \text{mm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kubus filter dikroik untuk mikroskopi fluoresensi (domain biofisika lanjut).</p>
  <h4>Keterkaitan</h4><p>Relevan untuk pencocokan ukuran piksel kamera (Bab 16) dan kalibrasi skala (Bab 18).</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi objektif: akromat, fluorit, dan apokromat</h3></summary>
  <p><strong>Catatan:</strong> Memahami tingkat koreksi warna dan kelengkungan medan lensa objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kelas koreksi objektif yang sesuai untuk pengamatan rutin, fluoresensi, maupun pencitraan presisi tinggi [S-2].</p>
  <h4>Poin bahasan</h4><p>Akromat (koreksi kromatik 2 warna, sferis 1 warna); Semi-Apochromat/Fluorit (koreksi warna dan sferis lebih luas); Plan Apochromat (3 warna kromatik, 2 warna sferis, dan kelengkungan medan datar) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi bodi objektif: `Plan Apo 60x/1.40 Oil ∞/0.17 WD 0.13` (koreksi medan/warna, perbesaran, NA, medium, tabung, tebal kaca penutup, jarak kerja) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca kode bodi objektif secara sistematis sebelum pemasangan untuk mencocokkan indeks bias medium imersi dan ketebalan coverslip ($0{,}17\ \text{mm}$ standar No. 1,5) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memasang coverslip $0{,}25\ \text{mm}$ di bawah objektif kering `40x/0.95` merusak koreksi sferis karena ketidaksesuaian tebal kaca $0{,}08\ \text{mm}$. Latihan: identifikasi parameter NA dan medium dari label `Plan Fluor 40x/1.30 Oil` (jawaban: $\text{NA}=1{,}30$, imersi minyak) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Koreksi matematis aberasi tiap elemen lensa dibahas dalam Buku 38.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan imersi minyak (Bab 7) dan kualitas MTF citra (Bab 17).</p>
  </details>
  <details>
  <summary><h3>D. Jarak parfokal, panjang kerja, dan ketebalan kaca penutup</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pertukaran objektif berjalan aman tanpa menabrak preparat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa jarak aman mekanis dan mengelola toleransi ketebalan kaca penutup (coverslip) [S-2].</p>
  <h4>Poin bahasan</h4><p>Standar panjang parfokal ($45\ \text{mm}$ atau $60\ \text{mm}$); working distance (WD); cincin koreksi (correction collar) untuk objektif NA tinggi kering [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{parfokal}} = s_{\text{shoulder}} + \text{WD} + t_{\text{cover}}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat menukar objektif dari perbesaran rendah ke tinggi, verifikasi WD objektif target terhadap ketebalan preparat dan media mounting agar lensa depan tidak menyentuh spesimen [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif `63x/1.40 Oil` memiliki WD hanya $0{,}19\ \text{mm}$. Jika preparat ditutup kaca $0{,}17\ \text{mm}$ dan lapisan medium $0{,}05\ \text{mm}$, sisa fokus di dalam spesimen tidak cukup untuk menembus lebih dalam dari $0{,}02\ \text{mm}$. Latihan: jelaskan fungsi cincin koreksi pada objektif `40x/0.95` [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanika fokus piezoelektrik berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat keselamatan kerja laboratorium pada prosedur imersi minyak (Bab 7) dan kalibrasi (Bab 18).</p>
  </details>
  <details>
  <summary><h3>E. Perbesaran total visual versus perbesaran di bidang detektor</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kebingungan antara angka pembesaran okuler dan kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perbesaran visual untuk mata dengan perbesaran lateral aktual pada bidang sensor kamera [S-3].</p>
  <h4>Poin bahasan</h4><p>Peran adaptor C-mount ($1\times, 0{,}5\times, 0{,}63\times$); ukuran citra di sensor; ketidakrelevanan angka perbesaran okuler terhadap piksel kamera [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_{\text{kamera}} = M_{\text{obj}} \times M_{\text{adaptor}}$; $p_{\text{obj}} = \frac{p_{\text{sensor}}}{M_{\text{kamera}}}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengetahui skala mikrometer per piksel, bagi ukuran piksel fisik kamera ($p_{\text{sensor}}$) dengan $M_{\text{kamera}}$, lalu verifikasi ulang dengan mikrometer objektif [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif $40\times$ dengan adaptor $0{,}5\times$ memberi $M_{\text{kamera}} = 20\times$. Dengan piksel $3{,}45\ \mu\text{m}$, ukuran sampel per piksel adalah $172{,}5\ \text{nm}$. Latihan: hitung untuk adaptor $1{,}0\times$ (jawaban: $86{,}25\ \text{nm/piksel}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Perbesaran tampilan monitor komputer bergantung pada zoom perangkat lunak dan tidak meningkatkan resolusi optik.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan dalam kriteria pencuplikan Nyquist kamera (Bab 16).</p>
  </details>
  <details>
  <summary><h3>F. Perbesaran berguna dan batas perbesaran kosong</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rentang perbesaran total yang masuk akal untuk setiap nilai NA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang perbesaran total berguna berdasarkan aturan $500\text{--}1000\times \text{NA}$ [S-2].</p>
  <h4>Poin bahasan</h4><p>Hubungan batas resolusi Abbe dengan resolusi mata; definisi perbesaran kosong; risiko citra buram saat perbesaran berlebihan [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$500\,\text{NA} \le M_{\text{tot,berguna}} \le 1000\,\text{NA}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan NA objektif dengan $500$ dan $1000$ untuk memperoleh batas bawah dan atas perbesaran total visual yang seimbang dengan ketajaman mata [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif $40\times / 0{,}65$ memiliki perbesaran berguna $325\times$ sampai $650\times$. Memasang okuler $25\times$ ($M_{\text{tot}}=1000\times$) sudah masuk kategori perbesaran kosong. Latihan: hitung rentang berguna untuk objektif `100x/1.25 Oil` (jawaban: $625\times\text{--}1250\times$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Aturan $500\text{--}1000\times\text{NA}$ berlaku untuk pengamatan visual manusia, bukan langsung untuk pencuplikan piksel digital.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju Bab 6 (Abbe/Rayleigh) dan Bab 16 (Nyquist).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Apertur Numerik (NA) dan Kondensor Iluminasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kemampuan objektif menangkap kerucut cahaya serta pentingnya kondensor dalam sistem iluminasi Köhler.</p>
  <details>
  <summary><h3>A. Definisi apertur numerik dan sudut setengah kerucut cahaya</h3></summary>
  <p><strong>Catatan:</strong> Mengukur daya tangkap cahaya dan sudut pengumpulan sinar objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung NA dari indeks bias medium dan setengah sudut apertur serta menentukan batas geometris lensa kering [S-2].</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{NA} = n \sin\alpha$; indeks bias udara ($n=1{,}00$), air ($n=1{,}33$), gliserol ($n=1{,}47$), minyak imersi ($n=1{,}52$); batas praktis lensa kering $\text{NA} \le 0{,}95$ [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{NA} = n \sin\alpha$; sudut $\alpha$ adalah setengah sudut kerucut sinar maksimum yang masuk ke lensa depan objektif [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $n$ dan $\alpha$ (pastikan mode derajat/radian tepat). Untuk menghitung $\alpha$ yang dibutuhkan dari target NA dan medium tertentu, gunakan $\alpha = \arcsin(\text{NA}/n)$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif kering dengan $\alpha = 71{,}8^\circ$ memberi $\text{NA} = 1{,}00 \sin 71{,}8^\circ = 0{,}95$. Untuk mencapai $\text{NA}=1{,}45$ dengan minyak $n=1{,}52$, dibutuhkan $\alpha = \arcsin(1{,}45/1{,}52) = 72{,}5^\circ$. Latihan: hitung NA jika air ($n=1{,}33$) digunakan pada $\alpha = 64{,}5^\circ$ (jawaban: $1{,}20$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Nilai $\text{NA} > n$ secara fisis tidak mungkin karena $\sin\alpha \le 1$.</p>
  <h4>Keterkaitan</h4><p>Parameter sentral bagi resolusi Abbe dan Rayleigh pada Bab 6 serta teknik imersi pada Bab 7.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan NA dengan kecerahan citra mikroskop</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sensitivitas tinggi intensitas cahaya terhadap NA objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan rasio kecerahan citra untuk dua objektif berbeda pada perbesaran dan sumber yang sama [S-2].</p>
  <h4>Poin bahasan</h4><p>Ketergantungan kecerahan transmisi terhadap $(\text{NA}/M)^2$; ketergantungan epifluoresensi terhadap $\text{NA}^4 / M^2$ [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{trans}} \propto \left(\frac{\text{NA}}{M}\right)^2$; $I_{\text{epi}} \propto \frac{\text{NA}^4}{M^2}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan kecerahan dua objektif pada iluminasi transmisi, evaluasi rasio $(\text{NA}_2 / M_2)^2 / (\text{NA}_1 / M_1)^2$. Untuk epifluoresensi, gunakan pangkat empat pada NA [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan $\text{NA}$ dari $0{,}65$ ke $0{,}95$ pada $M=40\times$ meningkatkan kecerahan transmisi $(0{,}95/0{,}65)^2 = 2{,}14\times$, dan pada epifluoresensi $(0{,}95/0{,}65)^4 = 4{,}56\times$. Latihan: bandingkan $20\times/0{,}75$ terhadap $40\times/0{,}75$ dalam transmisi (jawaban: $20\times$ lebih terang $4\times$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan efisiensi transmisi kaca kedua objektif sama.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan waktu pajanan sensor kamera pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>C. Kondensor Abbe, aplanat, dan akromat-aplanat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran lensa di bawah meja objek dalam membentuk kerucut iluminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kelas kondensor mikroskop dan dampaknya terhadap pengisian apertur objektif [S-2].</p>
  <h4>Poin bahasan</h4><p>Kondensor Abbe (sederhana, aberasi sferis/kromatik cukup tinggi); kondensor aplanat; kondensor akromat-aplanat untuk NA tinggi; diafragma iris kondensor [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{NA}_{\text{eff}} \le \frac{\text{NA}_{\text{obj}} + \text{NA}_{\text{cond}}}{2}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperoleh resolusi penuh dari objektif NA tinggi (misal $1{,}40$), pastikan kondensor memiliki NA sebanding dan tetesi minyak imersi juga di antara lensa atas kondensor dan kaca objek [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika objektif $1{,}40$ dipasangkan dengan kondensor kering $\text{NA}_{\text{cond}} = 0{,}90$, maka batas efektif Rayleigh turun menjadi setara $\text{NA}_{\text{eff}} = (1{,}40+0{,}90)/2 = 1{,}15$. Latihan: hitung kehilangan persentase resolusi dibanding pasangan terimersi penuh $\text{NA}_{\text{cond}}=1{,}40$ (jawaban: resolusi memburuk sekitar $21{,}7\%$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kondensor dark-field atau fase Zernike secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa rumus resolusi Rayleigh pada Bab 6 memasukkan $\text{NA}_{\text{cond}}$.</p>
  </details>
  <details>
  <summary><h3>D. Iluminasi Köhler dan pasangan bidang konjugat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode penyelarasan iluminasi baku untuk pencahayaan seragam tanpa bayangan filamen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan langkah penyelarasan iluminasi Köhler dan mengenali dua rangkaian bidang konjugat [S-2].</p>
  <h4>Poin bahasan</h4><p>Bidang konjugat citra (field diaphragm, spesimen, citra perantara, retina/sensor); bidang konjugat apertur (filamen lampu, iris kondensor, pupil belakang objektif) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi Köhler ideal: citra diafragma medan tajam tepat di bidang spesimen; citra sumber cahaya terfokus di pupil belakang objektif [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) fokuskan spesimen; (2) tutup diafragma medan; (3) naik-turunkan kondensor hingga tepi diafragma tajam; (4) pusatkan kondensor; (5) buka diafragma medan tepat di luar FOV; (6) sesuaikan iris kondensor ke $70\%\text{--}80\%$ pupil belakang [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat iris kondensor ditutup terlalu rapat (misal $20\%$), kontras tepi naik namun artefak difraksi Fresnel menguat dan resolusi lateral anjlok tajam. Latihan: sebutkan bidang konjugat tempat bayangan filamen seharusnya berada agar tidak tampak di citra (jawaban: pupil belakang objektif) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada sumber lampu transmisi konvensional; iluminasi laser confocal berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prosedur wajib sebelum kalibrasi resolusi dan pengambilan citra kuantitatif pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai diafragma medan untuk mengatur kecerahan cahaya; seharusnya pengaturan kecerahan memakai kontrol arus lampu atau filter ND.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan kontras versus resolusi melalui diafragma apertur kondensor</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kompromi klasik antara kejelasan batas objek dan ketajaman detail terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan langsung antara rasio $\text{NA}_{\text{cond}} / \text{NA}_{\text{obj}}$ dengan kontras, kedalaman medan, dan resolusi lateral [S-2].</p>
  <h4>Poin bahasan</h4><p>Rasio bukaan optimal ($0{,}7\text{--}0{,}8$); efek glare bila bukaan terlalu lebar; efek pembesaran depth of field sekaligus penurunan resolusi bila terlalu sempit [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$r = \frac{\text{NA}_{\text{cond}}}{\text{NA}_{\text{obj}}}$; rentang operasional umum $0{,}7 \le r \le 0{,}8$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lepas satu okuler (atau gunakan lensa Bertrand) untuk melihat langsung pupil belakang objektif, lalu atur tuas iris kondensor hingga diameter lingkaran terang mengisi $70\%\text{--}80\%$ diameter pupil [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk objektif $\text{NA}=1{,}25$ dengan $r=0{,}75$, setel kondensor ke $\text{NA}_{\text{cond}} = 0{,}94$. Latihan: hitung penurunan resolusi teoretis Rayleigh jika $r$ diturunkan dari $1{,}0$ ke $0{,}5$ (jawaban: jarak teresolusi membesar faktor $2 / 1{,}5 = 1{,}33\times$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Spesimen bernilai serapan tinggi mungkin tetap terbaca baik pada $r=1{,}0$, sedangkan sel hidup transparan memerlukan $r$ lebih kecil atau teknik kontras fase.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kondensor (Bab 5) dengan formula resolusi Rayleigh di Bab 6.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Batas Resolusi Difraksi pada Mikroskop (Abbe dan Rayleigh)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi batas fundamental pengamatan detail halus akibat sifat gelombang cahaya pada apertur terbatas.</p>
  <details>
  <summary><h3>A. Difraksi Fraunhofer dan pembentukan cakram Airy</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa citra satu titik objek bukanlah titik sempurna melainkan pola difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung radius cakram Airy pertama di bidang citra maupun ekivalennya di bidang objek [S-2].</p>
  <h4>Poin bahasan</h4><p>Apertur sirkular dan fungsi Bessel $J_1$; radius minimum pertama $r_{\text{Airy}}$; $84\%$ energi terpusat di lobus tengah [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$r_{\text{Airy}} = 0{,}61 \frac{\lambda}{\text{NA}}$ (di bidang objek) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan panjang gelombang $\lambda$ dalam nanometer dan NA tanpa satuan untuk mendapat jari-jari cakram Airy dalam nanometer [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk cahaya hijau $\lambda = 550\ \text{nm}$ dan $\text{NA} = 0{,}95$, $r_{\text{Airy}} = 0{,}61(550)/0{,}95 = 353\ \text{nm}$. Latihan: hitung $r_{\text{Airy}}$ untuk $\lambda = 450\ \text{nm}$ dan $\text{NA} = 1{,}40$ (jawaban: $196\ \text{nm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan lensa bebas aberasi (diffraction-limited) dan iluminasi monokromatik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk kriteria Rayleigh (Subbab 6.C) dan perhitungan Nyquist sensor (Bab 16).</p>
  </details>
  <details>
  <summary><h3>B. Teori pembentukan citra Abbe dan batas resolusi lateral</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan difraksi spesimen periodik dan penangkapan orde difraksi ke-0 dan ke-1 oleh objektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menghitung batas resolusi lateral Abbe untuk iluminasi aksial dan miring maksimum [S-2].</p>
  <h4>Poin bahasan</h4><p>Kisi difraksi sebagai model spesimen; syarat minimal dua orde difraksi masuk ke lensa; iluminasi aksial $d = \lambda / \text{NA}$ versus iluminasi miring penuh $d = \lambda / (2\,\text{NA})$ [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{x,y} = \frac{\lambda}{2\,\text{NA}}$ (iluminasi miring koheren maksimum) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $\lambda$ dan NA dengan satuan panjang seragam. Ingat faktor $2$ di penyebut berlaku bila sudut iluminasi kondensor penuh menyamai sudut tangkap objektif [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 514\ \text{nm}$ dan $\text{NA} = 1{,}45$, $d_{x,y} = 514 / (2 \times 1{,}45) = 177\ \text{nm}$ [S-2]. Latihan: hitung $d_{x,y}$ pada $\lambda = 488\ \text{nm}$ dan $\text{NA} = 1{,}30$ (jawaban: $188\ \text{nm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik super-resolusi (STED, PALM, STORM) yang menembus batas difraksi klasik.</p>
  <h4>Keterkaitan</h4><p>Mengacu kembali ke prinsip kondensor (Bab 5) dan menjadi titik awal perbandingan kriteria Rayleigh (Subbab 6.C).</p>
  </details>
  <details>
  <summary><h3>C. Kriteria Rayleigh dan pengaruh apertur numerik kondensor</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kriteria tumpang tindih dua cakram Airy pada pencitraan dua titik berdekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak minimum teresolusi menurut kriteria Rayleigh lengkap dengan faktor kondensor [S-2].</p>
  <h4>Poin bahasan</h4><p>Posisi puncak pertama tepat di minimum pertama cakram tetangga; penurunan intensitas tengah sekitar $26{,}4\%$; bentuk khusus saat $\text{NA}_{\text{cond}} = \text{NA}_{\text{obj}}$ [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d = \frac{1{,}22\,\lambda}{\text{NA}_{\text{obj}} + \text{NA}_{\text{cond}}}$; bila $\text{NA}_{\text{cond}} = \text{NA}_{\text{obj}}$, maka $d = \frac{0{,}61\,\lambda}{\text{NA}}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk penuh bila $\text{NA}_{\text{cond}} < \text{NA}_{\text{obj}}$; gunakan $0{,}61\lambda/\text{NA}$ hanya untuk pencahayaan epifluoresensi atau kondensor terimersi penuh [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 550\ \text{nm}$, $\text{NA}_{\text{obj}} = 1{,}25$, dan $\text{NA}_{\text{cond}} = 0{,}85$, maka $d = 1{,}22(550)/(2{,}10) = 320\ \text{nm}$. Latihan: hitung $d$ jika $\text{NA}_{\text{cond}} = 1{,}25$ (jawaban: $268\ \text{nm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku tepat untuk dua titik inkoheren dengan intensitas sama.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk mengecek kesesuaian ukuran piksel pada Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria Sparrow dan batas absolut kontras nol</h3></summary>
  <p><strong>Catatan:</strong> Memahami kondisi matematis ketika lekukan tengah dua titik hilang sama sekali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan koefisien numerik Abbe, Rayleigh, dan Sparrow dalam menilai kemampuan pisah dua titik [S-2].</p>
  <h4>Poin bahasan</h4><p>Definisi turunan kedua intensitas nol di titik tengah; perbandingan konstanta $0{,}47$ (Sparrow) terhadap $0{,}61$ (Rayleigh) dan $0{,}50$ (Abbe) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{Sparrow}} = \frac{0{,}47\,\lambda}{\text{NA}}$ (aproksimasi inkoheren standar) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $d_{\text{Sparrow}}$ sebagai batas fisik paling optimis sebelum dua puncak benar-benar menyatu menjadi satu puncak datar tanpa cekungan intensitas [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk $\lambda = 550\ \text{nm}$ dan $\text{NA} = 1{,}40$, $d_{\text{Rayleigh}} = 240\ \text{nm}$ sedangkan $d_{\text{Sparrow}} = 185\ \text{nm}$. Latihan: hitung rasio $d_{\text{Sparrow}}/d_{\text{Rayleigh}}$ (jawaban: $0{,}77$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Pada sinyal berderau tinggi, kriteria Sparrow sulit dicapai secara eksperimental.</p>
  <h4>Keterkaitan</h4><p>Beririsan secara konseptual dengan batas Dawes pada teleskop (Bab 11).</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh panjang gelombang dan iluminasi biru/UV</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi peningkatan ketajaman lewat pemilihan warna cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbaikan resolusi lateral ketika beralih dari cahaya merah ke cahaya biru atau hijau [S-2].</p>
  <h4>Poin bahasan</h4><p>Proporsionalitas langsung $d \propto \lambda$; batas transmisi kaca biasa di bawah $380\ \text{nm}$; penggunaan filter hijau monokromatik ($546\ \text{nm}$) untuk mengurangi kromatik [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{d_2}{d_1} = \frac{\lambda_2}{\lambda_1}$ (pada NA tetap) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $d$ pada $\lambda_1$ dan $\lambda_2$ sekaligus periksa kurva transmisi optik kaca lensa dan sensitivitas kuantum sensor (QE) pada panjang gelombang pendek [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari cahaya merah ($\lambda = 650\ \text{nm}$) ke biru ($\lambda = 450\ \text{nm}$) memperkecil $d$ sebesar $450/650 = 0{,}692$ (resolusi membaik $30{,}8\%$). Latihan: hitung $d$ Abbe pada $\text{NA}=0{,}95$ untuk kedua warna tersebut (jawaban: $342\ \text{nm}$ vs $237\ \text{nm}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fototoksisitas cahaya UV terhadap sel hidup secara klinis/biologis.</p>
  <h4>Keterkaitan</h4><p>Menjadi pertimbangan pemilihan filter spektral dan sensor CMOS/CCD pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>F. Resolusi aksial Abbe dan bentuk elipsoid PSF tiga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memperluas konsep resolusi dari bidang lateral ($x,y$) ke kedalaman sumbu optik ($z$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi aksial mikroskop dan menjelaskan mengapa PSF selalu lebih memanjang di arah sumbu $z$ [S-2].</p>
  <h4>Poin bahasan</h4><p>Formula Abbe aksial $d_z = 2\lambda / \text{NA}^2$; ketergantungan kuadrat terhadap NA; rasio aspek PSF ($d_z / d_{x,y}$) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_z = \frac{2\lambda}{\text{NA}^2}$ (Abbe aksial) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $d_z$ dan bandingkan langsung dengan $d_{x,y} = \lambda/(2\,\text{NA})$. Rasio $d_z / d_{x,y} = 4 / \text{NA}$ menunjukkan resolusi aksial selalu jauh lebih buruk daripada resolusi lateral [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 514\ \text{nm}$ dan $\text{NA} = 1{,}45$, $d_z = 2(514)/1{,}45^2 = 488\ \text{nm}$ dibandingkan $d_{x,y} = 177\ \text{nm}$ (rasio $2{,}76\times$) [S-2]. Latihan: hitung $d_z$ untuk $\text{NA} = 0{,}50$ pada $\lambda = 514\ \text{nm}$ (jawaban: $4112\ \text{nm}$, rasio $8\times$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk indeks bias medium homogen yang cocok (tanpa ketidakcocokan indeks bias bola).</p>
  <h4>Keterkaitan</h4><p>Dasar pemahaman kedalaman medan mikroskop pada Bab 7 dan 13.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mikroskopi Imersi Minyak dan Performa Aksial</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas cara menembus batas NA=1,0 dengan mengganti celah udara menggunakan cairan berindeks bias tinggi.</p>
  <details>
  <summary><h3>A. Pembiasan di celah udara versus pencocokan indeks imersi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara geometris mengapa sinar sudut curam terpantul total tanpa minyak imersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum Snellius untuk membuktikan kehilangan sinar sudut besar pada antarmuka kaca-udara [S-2].</p>
  <h4>Poin bahasan</h4><p>Sudut kritis total internal reflection (TIR) kaca-udara ($\approx 41{,}1^\circ$ pada $n=1{,}52$); penggantian udara oleh minyak $n=1{,}518$; penangkapan berkas sudut curam [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$n_1 \sin\theta_1 = n_2 \sin\theta_2$; $\theta_c = \arcsin(n_2/n_1)$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\theta_c$ di antarmuka atas kaca penutup ($n_1=1{,}52$). Jika berkas dari spesimen memiliki $\theta_1 > \theta_c$, berkas tersebut terpantul balik ke dalam kaca kecuali $n_2$ dinaikkan mendekati $n_1$ [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk kaca $n_1 = 1{,}52$ ke udara $n_2 = 1{,}00$, $\theta_c = \arcsin(1/1{,}52) = 41{,}1^\circ$. Dengan minyak $n_2 = 1{,}518$, hampir tidak ada pembelokan maupun pantulan TIR. Latihan: hitung $\theta_c$ kaca-air ($n_2=1{,}33$) (jawaban: $61{,}0^\circ$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan minyak imersi sintetis bebas autofluoresensi.</p>
  <h4>Keterkaitan</h4><p>Mendasari alasan fisis peningkatan NA di Bab 5 dan resolusi aksial Bab 6.</p>
  </details>
  <details>
  <summary><h3>B. Jenis cairan imersi: minyak, air, dan gliserol</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cairan imersi standar menurut kesesuaian indeks bias terhadap spesimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih cairan imersi yang cocok untuk spesimen kering tertutup kaca penutup versus jaringan biologis berair [S-2].</p>
  <h4>Poin bahasan</h4><p>Minyak imersi ($n \approx 1{,}518$, $\text{NA} \le 1{,}45$); air ($n \approx 1{,}333$, $\text{NA} \le 1{,}20$); gliserol/silikon ($n \approx 1{,}40\text{--}1{,}47$); masalah ketidaksesuaian indeks bias pada kedalaman tinggi [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks refraksi standar $n_d$ pada $\lambda = 587{,}6\ \text{nm}$ dan suhu acuan $23^\circ\text{C}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan $n_{\text{imersi}}$ sedekat mungkin dengan $n_{\text{spesimen}}$ jika pencitraan dilakukan jauh di dalam sampel tebal ($>20\ \mu\text{m}$) untuk menekan aberasi sferis akibat kedalaman [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotret jaringan berair ($n=1{,}35$) pada kedalaman $100\ \mu\text{m}$ dengan objektif minyak ($n=1{,}52$) memunculkan aberasi sferis berat, sedangkan objektif air ($n=1{,}33$) jauh lebih tajam. Latihan: sebutkan indeks bias acuan minyak standar tipe A/B (jawaban: $\approx 1{,}515\text{--}1{,}518$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Suhu mengubah indeks bias minyak ($dn/dT \approx -4\times 10^{-4}\ \text{K}^{-1}$); ruang suhu tinggi memerlukan minyak khusus $37^\circ\text{C}$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi aturan pemilihan kode objektif pada Bab 4.</p>
  </details>
  <details>
  <summary><h3>C. Kedalaman fokus (depth of field) pada mikroskop</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketebalan irisan spesimen yang tampak tajam sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung depth of field mikroskop optik menggunakan komponen gelombang (difraksi) dan komponen geometris [S-2].</p>
  <h4>Poin bahasan</h4><p>Suku difraksi $\lambda n / \text{NA}^2$; suku geometris akibat perbesaran dan ketajaman mata; konsekuensi penyempitan tajam DOF pada NA tinggi [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{DOF}_{\text{tot}} = \frac{\lambda n}{\text{NA}^2} + \frac{n}{M_{\text{tot}} \cdot \text{NA}} e$ (dengan $e$ resolusi efektif mata/detektor di bidang citra) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua suku secara terpisah untuk mengetahui apakah DOF didominasi oleh batas difraksi (pada $M$ dan NA tinggi) atau batas resolusi mata/piksel (pada $M$ rendah) [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda=550\ \text{nm}$, $n=1{,}52$, $\text{NA}=1{,}40$, suku gelombang saja bernilai $550(1{,}52)/1{,}96 = 427\ \text{nm}$. Latihan: hitung suku gelombang untuk objektif kering $\text{NA}=0{,}45$, $n=1{,}00$, $\lambda=550\ \text{nm}$ (jawaban: $2{,}72\ \mu\text{m}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Bandingkan hati-hati antara depth of field (sisi objek) dan depth of focus (sisi citra); prinsip serupa pada kamera dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas resolusi aksial (Bab 6) dengan kebutuhan fokus bertingkat (z-stacking).</p>
  </details>
  <details>
  <summary><h3>D. Dampak gelembung udara dan ketebalan lapisan minyak</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi gangguan operasional paling umum saat menggunakan lensa imersi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis efek hamburan dan perubahan fokus yang ditimbulkan oleh gelembung udara atau kontaminasi minyak [S-2].</p>
  <h4>Poin bahasan</h4><p>Gelembung udara memutus pencocokan indeks bias; penipisan kontras dan munculnya cincin interferensi; perubahan WD karena suhu; kompatibilitas pelarut pembersih [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien refleksi Fresnel antarmuka minyak-udara $R = \left(\frac{1{,}518 - 1{,}00}{1{,}518 + 1{,}00}\right)^2 \approx 0{,}042$ ($4{,}2\%$ per antarmuka) [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan cepat: lepas okuler untuk melihat pupil belakang; gelembung tampak jelas sebagai bayangan bulat gelap di dalam pupil terang [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelembung berdiameter $1\ \text{mm}$ di depan lensa depan objektif $100\times$ dapat memblokir lebih dari $30\%$ luas efektif apertur dan menghancurkan kontras citra. Latihan: hitung refleksi total dua permukaan gelembung (minyak-udara-minyak) (jawaban: sekitar $8{,}3\%$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup aspek optika dan pemeliharaan dasar; prosedur kimia pembersih mengikuti manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian checklist pemeriksaan kualitas citra di Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Aberasi sferis akibat ketidakcocokan indeks bias medium</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pergeseran fokus aksial akibat transisi medium berbeda indeks bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fokus efektif (focal shift) ketika mengamati spesimen dalam air memakai objektif minyak atau kering [S-2].</p>
  <h4>Poin bahasan</h4><p>Pergeseran fokus paraksial $z_{\text{aktual}} \approx (n_2/n_1) z_{\text{nominal}}$; peningkatan aberasi sferis seiring bertambahnya kedalaman; penggunaan cincin koreksi [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$z_{\text{aktual}} \approx \frac{n_{\text{spesimen}}}{n_{\text{imersi}}} z_{\text{tahap}}$ [S-2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat melakukan pengukuran ketebalan optik dalam sampel ($z$-stack), kalikan jarak pergeseran meja mekanis dengan rasio $n_{\text{spesimen}} / n_{\text{imersi}}$ untuk mengoreksi peregangan atau pemampatan aksial [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan meja $10\ \mu\text{m}$ menggunakan objektif kering ($n_1=1{,}00$) untuk mengamati sampel berair ($n_2=1{,}33$) menggeser bidang fokus aktual sebesar $\approx 13{,}3\ \mu\text{m}$. Latihan: hitung untuk objektif minyak ($1{,}52$) pada sampel berair ($1{,}33$) (jawaban: $8{,}75\ \mu\text{m}$) [S-2].</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi paraksial; untuk NA besar ($>0{,}7$) koreksi eksak memerlukan integrasi sudut penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan mikroskop sebelum beralih ke desain okuler (Bab 8) dan teleskop (Bab 9).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Okuler Mikroskop dan Teleskop (Huygens, Ramsden, Plossl)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rancangan lensa okuler majemuk untuk mengurangi aberasi kromatik lateral, memperlebar medan pandang semu, dan mengatur eye relief.</p>
  <details>
  <summary><h3>A. Okuler negatif Huygens dan bidang fokus internal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis desain klasik dua lensa plano-konveks untuk pengamatan rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fokus efektif dan jarak pemisah elemen pada okuler Huygens bebas kromatik lateral [S-5].</p>
  <h4>Poin bahasan</h4><p>Lensa medan (field lens) dan lensa mata (eye lens); syarat jarak $d = (f_1 + f_2)/2$; bidang citra perantara terletak di antara kedua lensa; keterbatasan reticle luar [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{f_{\text{eff}}} = \frac{1}{f_1} + \frac{1}{f_2} - \frac{d}{f_1 f_2}$; syarat akromatisasi lateral dua kaca sama: $d = \frac{f_1 + f_2}{2}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio fokus klasik $f_1 : f_2 = 3 : 1$ atau $2 : 1$, setel $d = (f_1+f_2)/2$, lalu evaluasi $f_{\text{eff}}$ serta lokasi fokus depan di belakang lensa medan [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_1 = 30\ \text{mm}$, $f_2 = 10\ \text{mm}$, $d = 20\ \text{mm}$ memberi $1/f_{\text{eff}} = 1/30 + 1/10 - 20/300 = 1/15\ \text{mm}^{-1}$, sehingga $f_{\text{eff}} = 15\ \text{mm}$. Latihan: hitung $f_{\text{eff}}$ untuk $f_1=40\ \text{mm}, f_2=20\ \text{mm}, d=30\ \text{mm}$ (jawaban: $26{,}7\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk teleskop cepat ($<f/8$) akibat aberasi sferis dan eye relief sangat pendek.</p>
  <h4>Keterkaitan</h4><p>Dasar perbandingan terhadap desain positif Ramsden (Subbab 8.B).</p>
  </details>
  <details>
  <summary><h3>B. Okuler positif Ramsden dan penggunaan reticle ukur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan meletakkan bidang fokus di depan lensa medan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan okuler Ramsden terhadap Huygens dari segi posisi bidang fokus, eye relief, dan kemudahan penyisipan skala mikrometer [S-5].</p>
  <h4>Poin bahasan</h4><p>Dua lensa plano-konveks identik ($f_1 = f_2 = f$) menghadap ke dalam; pemisahan $d \approx 0{,}67 f\text{--}0{,}75 f$ untuk menghindari fokus tepat di permukaan kotor lensa medan; dukungan crosshair [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $f_1 = f_2 = f$ dan $d = \frac{2}{3} f$, maka $f_{\text{eff}} = \frac{3}{4} f$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $f_{\text{eff}}$ dari rumus Gullstrand dan pastikan jarak bidang fokus depan ($s_{\text{FFL}} = f_{\text{eff}}(1 - d/f_2)$) bernilai positif agar reticle dapat dipasang di luar kaca [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua lensa $f = 20\ \text{mm}$ dipisahkan $d = 14\ \text{mm}$ menghasilkan $f_{\text{eff}} = 15{,}4\ \text{mm}$ dan bidang fokus $4{,}6\ \text{mm}$ di depan lensa medan. Latihan: hitung $f_{\text{eff}}$ bila $d = 20\ \text{mm}$ (jawaban: $20\ \text{mm}$, namun debu lensa ikut terfokus tajam) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Aberasi kromatik lateral lebih besar daripada Huygens kecuali dimodifikasi menjadi okuler Kellner dengan doublet mata.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju desain simetris Plossl pada Subbab 8.C.</p>
  </details>
  <details>
  <summary><h3>C. Okuler Plossl dan Kellner untuk medan datar lebar</h3></summary>
  <p><strong>Catatan:</strong> Mengulas okuler akromatik paling populer pada teleskop amatir dan mikroskop modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip simetri pasangan doublet akromatik pada okuler Plossl dan keunggulannya dalam menekan distorsi [S-5].</p>
  <h4>Poin bahasan</h4><p>Struktur Kellner (3 elemen: singlet + doublet); struktur Plossl/Symmetrical (4 elemen: dua doublet crown-flint berhadapan); AFOV khas $50^\circ\text{--}52^\circ$; rasio eye relief $\approx 0{,}7 f$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{TFOV} \approx \frac{\text{AFOV}}{M_\theta}$; $\text{ER}_{\text{Plossl}} \approx 0{,}7 f_{\text{eye}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan TFOV dan kenyamanan ER: untuk teleskop $f/5$ hingga $f/10$, Plossl memberi keseimbangan ketajaman tepi, kontras tinggi (4 permukaan udara-kaca dengan AR), dan biaya rendah [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: okuler Plossl $20\ \text{mm}$ dengan $\text{AFOV} = 52^\circ$ pada teleskop $f_{\text{obj}} = 1000\ \text{mm}$ ($M=50\times$) memberi $\text{TFOV} = 1{,}04^\circ$ dan $\text{ER} \approx 14\ \text{mm}$. Latihan: hitung ER untuk Plossl $6\ \text{mm}$ (jawaban: $\approx 4{,}2\ \text{mm}$, terlalu rapat bagi pengguna kacamata) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan lensa okuler ultra-lebar 8 elemen ($82^\circ\text{--}100^\circ$) secara ray-tracing penuh.</p>
  <h4>Keterkaitan</h4><p>Mengacu kembali ke parameter field stop dan eye relief pada Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Lensa Barlow dan perpanjangan fokus efektif teleskop</h3></summary>
  <p><strong>Catatan:</strong> Menggandakan perbesaran tanpa mengorbankan eye relief okuler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor perbesaran lensa Barlow negatif berdasarkan jarak dari titik fokus teleskop ke sensor atau okuler [S-5].</p>
  <h4>Poin bahasan</h4><p>Lensa divergen ($f_B < 0$) sebelum bidang fokus; mempertahankan ER okuler fokus panjang; efek vignetting kecil bila penempatan tepat [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_B = 1 + \frac{d}{|f_B|}$, dengan $d$ jarak dari lensa Barlow ke bidang fokus baru (okuler/sensor) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur $f_B$ negatif dan jarak tabung ekstensi $d$. Untuk mencapai faktor $2\times$, letakkan lensa Barlow pada jarak $d = |f_B|$ dari bidang fokus okuler [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa Barlow dengan $f_B = -50\ \text{mm}$ dipasang $d = 50\ \text{mm}$ di depan okuler $20\ \text{mm}$ memberi $M_B = 2\times$ (setara okuler $10\ \text{mm}$ dengan ER tetap $\approx 14\ \text{mm}$). Latihan: hitung $M_B$ jika tabung ekstensi diperpanjang menjadi $d = 100\ \text{mm}$ (jawaban: $3\times$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Menambah dua permukaan kaca berpotensi menurunkan sedikit transmisi dan menambah kromatik jika Barlow tidak akromatik.</p>
  <h4>Keterkaitan</h4><p>Berguna dalam pencitraan planet beresolusi tinggi dengan Nyquist kamera (Bab 16).</p>
  </details>
  <details>
  <summary><h3>E. Distorsi bantalan, distorsi tong, dan kecocokan okuler terhadap rasio-f</h3></summary>
  <p><strong>Catatan:</strong> Menguji mengapa beberapa okuler mengalami tepi bintang melengkung pada teleskop cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan rasio fokal teleskop ($f/N$) dengan batas ketajaman astigmatisme tepi okuler [S-5].</p>
  <h4>Poin bahasan</h4><p>Distorsi rectilinear (pincushion vs barrel) vs angular magnification distortion; astigmatisme tepi pada berkas kerucut curam ($f/4\text{--}f/5$) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Setengah sudut kerucut sinar masuk: $\sin\theta = \frac{1}{2 N}$ (dengan $N = f_{\text{obj}}/D$) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut kerucut berkas masuk dari rasio fokal teleskop. Pada $N \le 5$, okuler sederhana membutuhkan korektor koma atau desain multi-elemen agar bintang tepi tetap berupa titik [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $f/4$ memancarkan kerucut berkas dengan sudut setengah $7{,}18^\circ$ (sudut penuh $14{,}4^\circ$), sedangkan $f/10$ hanya $2{,}86^\circ$. Latihan: hitung rasio luas berkas konvergen tepi antara $f/4$ dan $f/10$ (jawaban: $(10/4)^2 = 6{,}25\times$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien Seidel astigmatisme merujuk ke Buku 38.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju Bab 9 (teleskop refraktor) dan Bab 10 (teleskop reflektor).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Teleskop Refraktor: Keplerian, Galilean, dan Koreksi Kromatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teleskop berbasis lensa pembias, mulai dari konfigurasi afokal klasik hingga desain doublet akromat dan triplet apokromat.</p>
  <details>
  <summary><h3>A. Teleskop Keplerian: citra terbalik dan perbesaran sudut</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan dasar teleskop astronomi lensa pembias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbesaran sudut dan panjang tabung minimum teleskop Keplerian pada kondisi afokal [S-1].</p>
  <h4>Poin bahasan</h4><p>Dua lensa positif ($f_{\text{obj}} > f_{\text{eye}}$); kondisi afokal $d = f_{\text{obj}} + f_{\text{eye}}$; citra nyata perantara terbalik; kemudahan penyisipan field stop [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_\theta = -\frac{f_{\text{obj}}}{f_{\text{eye}}}$; $L_{\text{tabung}} = f_{\text{obj}} + f_{\text{eye}}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan satuan $f_{\text{obj}}$ dan $f_{\text{eye}}$ sama. Untuk melihat benda di darat secara tegak, tambahkan prisma Porro/Amici atau lensa pembalik [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif $f_{\text{obj}} = 900\ \text{mm}$ dan okuler $f_{\text{eye}} = 18\ \text{mm}$ menghasilkan $M_\theta = -50\times$ dan $L_{\text{tabung}} = 918\ \text{mm}$. Latihan: hitung $M_\theta$ dan $L$ jika okuler diganti $9\ \text{mm}$ (jawaban: $-100\times$, $909\ \text{mm}$) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Asumsi lensa tipis dan pengamatan mata rileks terhadap objek pada jarak tak hingga.</p>
  <h4>Keterkaitan</h4><p>Dasar pengembangan teleskop refraktor akromatik (Subbab 9.C) dan perhitungan pupil keluar (Bab 11).</p>
  </details>
  <details>
  <summary><h3>B. Teleskop Galilean: citra tegak dan keterbatasan medan pandang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan teleskop opera kompak berbasis okuler negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbesaran dan panjang tabung teleskop Galilean serta menjelaskan sebab sempitnya bidang pandang [S-1].</p>
  <h4>Poin bahasan</h4><p>Objektif positif dan okuler divergen ($f_{\text{eye}} < 0$); jarak tabung $d = f_{\text{obj}} - |f_{\text{eye}}|$; citra tegak; tidak ada bidang fokus nyata perantara [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_\theta = -\frac{f_{\text{obj}}}{f_{\text{eye}}} > 0$; $L_{\text{tabung}} = f_{\text{obj}} + f_{\text{eye}} = f_{\text{obj}} - |f_{\text{eye}}|$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan tanda negatif untuk $f_{\text{eye}}$ sehingga $M_\theta$ bernilai positif (citra tegak) dan panjang tabung lebih pendek dari $f_{\text{obj}}$ [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $f_{\text{obj}} = 120\ \text{mm}$ dan $f_{\text{eye}} = -30\ \text{mm}$ memberi $M_\theta = +4\times$ dan $L_{\text{tabung}} = 90\ \text{mm}$. Latihan: bandingkan panjang tabung dengan teleskop Keplerian berdaya sama (jawaban: Keplerian $150\ \text{mm}$, Galilean $60\ \text{mm}$ lebih pendek) [S-1].</p>
  <h4>Batas Cakupan</h4><p>Pupil keluar berada di dalam tabung di antara kedua lensa sehingga sulit digunakan pada perbesaran tinggi ($>5\times$).</p>
  <h4>Keterkaitan</h4><p>Memperjelas keunggulan teleskop Keplerian untuk instrumen astronomi presisi.</p>
  </details>
  <details>
  <summary><h3>C. Doublet akromat Fraunhofer dan spektrum sekunder</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi lingkaran ungu (false color) pada teleskop lensa tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kerja doublet crown-flint dalam menyatukan fokus dua warna serta memperkirakan sisa spektrum sekunder [S-5].</p>
  <h4>Poin bahasan</h4><p>Fokus bersama warna merah (C) dan biru (F); fokus hijau (d/e) sedikit bergeser; aturan rasio fokal minimum akromat (Sidgwick/Conrady); spektrum sekunder $\approx f / 1800$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta f_{\text{sek}} \approx \frac{f_{\text{obj}}}{1800}$ (kaca crown-flint klasik N-BK7 / F2) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\Delta f_{\text{sek}}$ terhadap kedalaman fokus difraksi ($\text{DOF} = \pm 2\lambda N^2$). Agar lingkaran warna sekunder terkendali secara visual, pilih rasio fokal $N$ yang cukup panjang [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: refraktor akromat $100\ \text{mm}$ $f/10$ ($f=1000\ \text{mm}$) memiliki $\Delta f_{\text{sek}} \approx 0{,}56\ \text{mm}$, sedangkan $\pm 2\lambda N^2 = \pm 0{,}11\ \text{mm}$ pada $550\ \text{nm}$. Latihan: hitung $\Delta f_{\text{sek}}$ untuk akromat pendek $f=500\ \text{mm}$ (jawaban: $0{,}28\ \text{mm}$, namun karena DOF $f/5$ jauh lebih sempit maka fringing ungu jauh lebih mencolok) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Nilai penyebut $1800$ adalah rata-rata untuk pasangan kaca katalog standar; kaca dispersi rendah ED/fluorite menekan angka ini secara drastis.</p>
  <h4>Keterkaitan</h4><p>Merujuk pada teori dispersi kaca di Buku 38.</p>
  </details>
  <details>
  <summary><h3>D. Refraktor apokromat (APO) dan kaca dispersi ekstra-rendah (ED)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pencapaian citra bebas warna semu pada tabung kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kinerja optik doublet ED dan triplet APO terhadap akromat klasik untuk astrofotografi [S-5].</p>
  <h4>Poin bahasan</h4><p>Koreksi tiga panjang gelombang (merah, hijau, biru); kaca FPL-53/FPL-51 dan kristal $\text{CaF}_2$; waktu penyesuaian termal triplet tebal; biaya fabrikasi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria APO Abbe: tiga titik potong kurva fokus spektral pada satu bidang dengan deviasi fokus residual $< \lambda / 4$ wavefront error [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kebutuhan aplikasi: untuk fotografi lebar digital pada $f/5\text{--}f/7$, pilih doublet ED atau triplet APO agar halo bintang biru tidak mengembang di sensor CMOS [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop APO $100\ \text{mm}$ $f/7$ mempertahankan fokus merah-hijau-biru di dalam selubung $\approx \pm 0{,}05\ \text{mm}$, sekitar $10\times$ lebih ketat dibanding akromat $f/7$. Latihan: jelaskan konsekuensi bobot dan waktu pendinginan lensa triplet dibanding doublet [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemolesan optik laboratorium untuk kristal fluorit.</p>
  <h4>Keterkaitan</h4><p>Mempengaruhi ketajaman MTF polikromatik kamera astronomi (Bab 17).</p>
  </details>
  <details>
  <summary><h3>E. Pembatasan ukuran refraktor: lendutan gravitasi dan biaya kaca</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan alasan fisik mengapa teleskop riset raksasa modern tidak memakai lensa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tiga hambatan fundamental pembesaran diameter lensa refraktor di atas sekitar $1\ \text{m}$ [S-1].</p>
  <h4>Poin bahasan</h4><p>Penopang hanya di tepi (lens sag); serapan cahaya oleh ketebalan kaca; kebutuhan homogenitas optik seluruh volume lensa; kasus historis teleskop Yerkes $1{,}02\ \text{m}$ [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Lendutan pelat bulat terdukung tepi $\delta \propto \frac{\rho g D^4}{E t^2}$ [S-1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan penskalaan massa lensa ($\propto D^3$) dan lendutan gravitasi terhadap cermin reflektor yang dapat ditopang penuh dari bagian belakang [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan diameter lensa dengan rasio ketebalan tetap meningkatkan massa lensa sekitar $8\times$ lipat dan menaikkan rugi serapan internal. Latihan: sebutkan mengapa refraktor $1\ \text{m}$ masih jarang dibangun ulang setelah abad ke-19 [S-1].</p>
  <h4>Batas Cakupan</h4><p>Bersifat analisis prinsip rekayasa instrumen, bukan perhitungan elemen hingga (FEA) mekanika struktur.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan logis peralihan ke teleskop reflektor pada Bab 10.</p>
  </details>
  <details>
  <summary><h3>F. Diagonal bintang, prisma Amici, dan orientasi citra terestrial</h3></summary>
  <p><strong>Catatan:</strong> Mengatur arah pandang ergonomis dan membalik orientasi citra refraktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara cermin diagonal $90^\circ$, prisma atap Amici, dan prisma Porro berdasarkan jenis pengamatan [S-5].</p>
  <h4>Poin bahasan</h4><p>Orientasi citra terbalik/tercermin; kehilangan panjang jalur optik (backfocus) diagonal; pantulan difraksi garis atap prisma Amici pada bintang terang [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang jalur optik tambahan prisma: $L_{\text{optik}} \approx \frac{L_{\text{kaca}}}{n}$ (pengurangan efektif relatif terhadap udara) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum memasang diagonal $2''$, pastikan tabung refraktor memiliki sisa jarak tarik fokus (in-focus travel) minimal sebesar panjang jalur optik diagonal ($\approx 100\text{--}110\ \text{mm}$) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diagonal prisma kaca BK7 sepanjang $75\ \text{mm}$ ($n=1{,}52$) memakan fokus backfocus setara jalur udara lebih pendek daripada cermin diagonal berukuran fisik sama. Latihan: sebutkan dampak garis atap prisma Amici terhadap pengamatan bintang ganda rapat (jawaban: muncul paku difraksi tipis memotong bintang) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan binokular optik lengkap.</p>
  <h4>Keterkaitan</h4><p>Relevan pada uji kelayakan mekanis konfigurasi refraktor visual maupun kamera (Bab 18).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Teleskop Reflektor: Newtonian, Cassegrain, dan Schmidt-Cassegrain</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas arsitektur teleskop berbasis cermin pemantul dan sistem katadioptrik yang bebas aberasi kromatik primer.</p>
  <details>
  <summary><h3>A. Teleskop Newtonian: cermin parabola primer dan cermin sekunder datar</h3></summary>
  <p><strong>Catatan:</strong> Memahami desain reflektor paling sederhana dan hemat biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang tabung, posisi fokus samping, dan ukuran minimum cermin sekunder datar Newtonian [S-1].</p>
  <h4>Poin bahasan</h4><p>Cermin parabola bebas aberasi sferis aksial; cermin datar diagonal $45^\circ$; obstruksi pusat; kebutuhan kolimasi rutin; koma luar-sumbu [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Ukuran minor cermin sekunder minimum: $d_{\text{min}} = \frac{D \cdot b}{f} + \frac{d_{\text{FS}}(f - b)}{f}$, dengan $b$ jarak fokus dari sumbu optik ke bidang citra [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak $b = D/2 + t_{\text{tabung}} + h_{\text{focuser}}$, lalu masukkan ke persamaan $d_{\text{min}}$ untuk menjamin seluruh kerucut sinar aksial tertangkap tanpa vinyet pusat [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Newtonian $D = 200\ \text{mm}$, $f = 1000\ \text{mm}$ ($f/5$), $b = 200\ \text{mm}$ dan $d_{\text{FS}} = 0$ (aksial saja) memerlukan $d_{\text{min}} = 40\ \text{mm}$ ($20\%$ obstruksi linear). Latihan: hitung $d_{\text{min}}$ untuk bidang terang penuh $d_{\text{FS}} = 10\ \text{mm}$ (jawaban: $48\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur gerinda cermin paraboloid secara mekanis.</p>
  <h4>Keterkaitan</h4><p>Membandingkan obstruksi pusat dengan dampaknya terhadap kontras MTF di Bab 17.</p>
  </details>
  <details>
  <summary><h3>B. Teleskop Cassegrain klasik dan faktor amplifikasi sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemampatan tabung panjang melalui cermin sekunder hiperbola cembung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang fokus efektif dan jarak balik fokus pada konfigurasi Cassegrain klasik [S-5].</p>
  <h4>Poin bahasan</h4><p>Cermin primer parabola + sekunder hiperbola; pengamat berada di belakang sel cermin primer; amplifikasi sekunder $m_s$; panjang tabung fisik $\approx f_{\text{eff}}/3$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{eff}} = m_s \cdot f_p$; $\frac{1}{m_s} = \frac{d_s}{p} \implies f_s = \frac{p \cdot p'}{p' - p}$ (dengan $p$ jarak sekunder ke fokus primer, $p'$ ke fokus akhir) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan $f_p$ primer dan jarak antar-cermin $D_{\text{sep}} = f_p - p$; evaluasi amplifikasi $m_s = p' / p$ sehingga $f_{\text{eff}} = m_s f_p$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: primer $f_p = 600\ \text{mm}$, $p = 150\ \text{mm}$, $p' = 600\ \text{mm}$ memberi $m_s = 4\times$, $f_{\text{eff}} = 2400\ \text{mm}$, dan panjang fisik antar-cermin hanya $450\ \text{mm}$. Latihan: hitung $f_{\text{eff}}$ bila $p' = 750\ \text{mm}$ (jawaban: $3000\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Kesejajaran sumbu (kolimasi) sangat sensitif terhadap kemiringan cermin sekunder hiperbola.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumus titik prinsipal (Bab 1) ke desain reflektor riset modern.</p>
  </details>
  <details>
  <summary><h3>C. Desain Ritchey-Chretien (RC) untuk astrofotografi bebas koma</h3></summary>
  <p><strong>Catatan:</strong> Mengulas standar teleskop riset besar termasuk Hubble Space Telescope.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan profil cermin RC terhadap Cassegrain klasik dari sisi koreksi koma dan kelengkungan medan [S-5].</p>
  <h4>Poin bahasan</h4><p>Kedua cermin berbentuk hiperbola; bebas aberasi sferis dan bebas koma tingkat ketiga (aplanatik); masih memiliki astigmatisme dan kelengkungan medan [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta konik $K < -1$ baik pada primer maupun sekunder untuk meniadakan suku koma Seidel [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kecocokan sensor: untuk bidang gambar lebar, pasangkan teleskop RC dengan field flattener guna meratakan fokus di keempat sudut sensor [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop RC $200\ \text{mm}$ $f/8$ ($f=1600\ \text{mm}$) memberikan bintang tepi jauh lebih bundar dibandingkan Cassegrain klasik pada bidang APS-C, meski fokus tepi tetap sedikit melengkung. Latihan: sebutkan dua aberasi yang dinolkan pada desain RC murni (jawaban: sferis dan koma) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak konstanta konik Schwarzschild tidak diturunkan penuh di sini (ranah optika desain lanjutan).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pencitraan sensor format besar pada Bab 14 dan 17.</p>
  </details>
  <details>
  <summary><h3>D. Sistem katadioptrik Schmidt-Cassegrain (SCT)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kemudahan pembuatan cermin sferis dengan korektor kaca tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran pelat korektor Schmidt dalam meniadakan aberasi sferis cermin primer sferis [S-5].</p>
  <h4>Poin bahasan</h4><p>Cermin primer dan sekunder sferis; pelat asferis tipis Schmidt di depan tabung; tabung tertutup mencegah arus udara namun rentan embun; focus shift saat memutar knob [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio obstruksi linear khas SCT: $\epsilon = \frac{d_{\text{sec}}}{D} \approx 0{,}33\text{--}0{,}38$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dampak obstruksi luas $\epsilon^2$ terhadap transmisi cahaya efektif dan tinggi cincin Airy pertama saat membandingkan SCT terhadap refraktor tanpa obstruksi [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: SCT $200\ \text{mm}$ dengan obstruksi sekunder $68\ \text{mm}$ ($\epsilon = 0{,}34$) kehilangan luas pengumpul sebesar $0{,}34^2 = 11{,}6\%$. Latihan: hitung diameter efektif setara tanpa obstruksi (jawaban: $200\sqrt{1 - 0{,}116} = 188\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kurva permukaan polinomial orde-4 pelat Schmidt.</p>
  <h4>Keterkaitan</h4><p>Dihubungkan langsung dengan evaluasi MTF terobstruksi pada Bab 17.</p>
  </details>
  <details>
  <summary><h3>E. Efek obstruksi pusat dan penyangga spider terhadap citra bintang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis perubahan pola difraksi akibat cermin sekunder di jalur berkas masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan transfer energi dari puncak Airy ke cincin difraksi pertama akibat obstruksi pusat [S-5].</p>
  <h4>Poin bahasan</h4><p>Penurunan rasio Strehl efektif pada bintang terang; kemunculan paku difraksi (diffraction spikes) akibat bilah penyangga spider 4-kaki atau 3-kaki; pengurangan kontras frekuensi menengah [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensitas relatif pusat (kira-kira): $I_{\text{peak}} \propto (1 - \epsilon^2)^2$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $\epsilon = d/D$. Bila $\epsilon < 0{,}20$, penurunan kontras sangat kecil dan sulit dibedakan secara visual; bila $\epsilon > 0{,}35$, detail planet kontras rendah mulai melemah [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: obstruksi linear $\epsilon = 0{,}35$ menurunkan proporsi energi pada cakram pusat dan memindahkan lebih banyak cahaya ke cincin Airy pertama sehingga bintang ganda redup lebih sulit dipisahkan. Latihan: sebutkan mengapa 4 bilah spider membentuk 4 paku difraksi sedangkan 3 bilah membentuk 6 paku (jawaban: tiap bilah memunculkan difraksi di dua arah tegak lurus) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Bukan cacat optik fatal pada astrofotografi objek langit dalam, melainkan efek difraksi alami.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif daya pisah teleskop di Bab 11.</p>
  </details>
  <details>
  <summary><h3>F. Pelapisan cermin aluminium dan perak serta degradasi reflektivitas</h3></summary>
  <p><strong>Catatan:</strong> Menilai efisiensi optik nyata cermin reflektor dibandingkan lensa transmisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung reflektivitas total jalur optik dua cermin dan memahami fungsi lapisan pelindung $\text{SiO}_2$ [S-5].</p>
  <h4>Poin bahasan</h4><p>Aluminium standar ($R \approx 88\%\text{--}90\%$); enhanced aluminum ($R \approx 96\%$); perak terlindungi ($R \approx 97\%$ di tampak/IR); oksidasi bertahap [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{tot}} = R_1 \cdot R_2$ (dua cermin pantul berturut-turut) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan reflektivitas cermin primer dan sekunder. Untuk SCT, kalikan pula dengan transmisi pelat korektor Schmidt ($\approx 0{,}98\text{--}0{,}99$ dengan AR multi-layer) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua cermin aluminium standar $R = 0{,}88$ menghasilkan $R_{\text{tot}} = 0{,}88^2 = 0{,}774$ ($77{,}4\%$). Dengan enhanced aluminum $0{,}96$, $R_{\text{tot}} = 0{,}922$. Latihan: tambahkan faktor obstruksi luas $12\%$ pada kedua angka tersebut (jawaban: $68{,}1\%$ vs $81{,}1\%$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Proses deposisi vakum (evaporasi termal) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi anggaran rugi optik pada Bab 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Daya Kumpul Cahaya, Resolusi Sudut (Dawes/Rayleigh), dan Rasio Fokal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kinerja teleskop astronomi melalui apertur, batas pemisahan bintang ganda, dan pencahayaan objek diperluas.</p>
  <details>
  <summary><h3>A. Daya kumpul cahaya dan batas magnitudo bintang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa banyak foton dikumpulkan teleskop dibandingkan pupil mata gelap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penguatan daya kumpul cahaya dan perkiraan magnitudo bintang paling redup yang tampak [S-5].</p>
  <h4>Poin bahasan</h4><p>Skala luas apertur $D^2$; referensi pupil mata malam $d_{\text{mata}} \approx 7\ \text{mm}$; hubungan logaritmik Pogson untuk magnitudo astronomi [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{gain}} = \left(\frac{D}{d_{\text{mata}}}\right)^2$; $m_{\text{lim}} \approx 2 + 5\log_{10}(D_{\text{mm}})$ (estimasi langit gelap visual) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio luas terhadap pupil $7\ \text{mm}$ untuk memperoleh faktor kecerahan bintang titik. Gunakan formula $m_{\text{lim}}$ sebagai patokan kasar, lalu sesuaikan dengan polusi cahaya lokasi [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $D = 140\ \text{mm}$ memiliki $L_{\text{gain}} = (140/7)^2 = 400\times$ dibanding mata telanjang dan $m_{\text{lim}} \approx 2 + 5\log_{10}(140) = 12{,}7$. Latihan: hitung kenaikan magnitudo batas bila apertur digandakan dari $100\ \text{mm}$ ke $200\ \text{mm}$ (jawaban: $+1{,}5$ magnitudo) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Batas magnitudo visual sangat dipengaruhi oleh kecerahan latar belakang langit dan ketajaman pengamat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran apertur (Bab 2) dengan sinyal fotoelektron di sensor (Bab 15).</p>
  </details>
  <details>
  <summary><h3>B. Resolusi sudut Rayleigh versus batas empiris Dawes</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kriteria teoretis cakram Airy terhadap uji pisah bintang ganda terang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas resolusi sudut teleskop dalam detik busur menggunakan kriteria Rayleigh dan Dawes [S-5].</p>
  <h4>Poin bahasan</h4><p>Konversi radian ke detik busur ($206265''/\text{rad}$); Rayleigh $\theta_R = 1{,}22\lambda/D$ ($\approx 138''/D_{\text{mm}}$ pada $550\ \text{nm}$); Dawes $\theta_D = 116''/D_{\text{mm}}$; kriteria Sparrow [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_R \approx \frac{138{,}4}{D_{\text{mm}}}\ (\text{arcsec})$; $\theta_D \approx \frac{116}{D_{\text{mm}}}\ (\text{arcsec})$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan diameter apertur $D$ dalam milimeter. Gunakan $\theta_R$ untuk evaluasi umum polikromatik dan $\theta_D$ khusus untuk pasangan bintang sama terang di kondisi seeing stabil [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $D = 100\ \text{mm}$ memiliki $\theta_R = 1{,}38''$ dan $\theta_D = 1{,}16''$ [S-5]. Latihan: hitung diameter minimum teleskop untuk memisahkan bintang ganda berjarak $0{,}58''$ menurut batas Dawes (jawaban: $200\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Turbulensi atmosfer (seeing) umumnya membatasi resolusi nyata di permukaan bumi pada $0{,}5''\text{--}2{,}0''$ tanpa optika adaptif.</p>
  <h4>Keterkaitan</h4><p>Paralel langsung dengan kriteria resolusi mikroskop pada Bab 6.</p>
  </details>
  <details>
  <summary><h3>C. Rasio fokal (f-number) dan kecerahan citra objek diperluas</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah tentang istilah teleskop cepat versus lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecerahan relatif citra permukaan nebula atau planet pada sensor kamera sebagai fungsi rasio fokal [S-5].</p>
  <h4>Poin bahasan</h4><p>Bintang titik (dikuasai $D^2$) versus objek luas/extended (dikuasai $1/N^2$); skala pelat (plate scale) di bidang fokus [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$N = \frac{f}{D}$; $I_{\text{extended}} \propto \frac{1}{N^2}$; skala pelat $s = \frac{206265''}{f_{\text{mm}}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan waktu pajanan astrofotografi nebula antara dua teleskop, evaluasi rasio $(N_2/N_1)^2$. Untuk bintang titik tanpa melihat luas piksel, gunakan $(D_1/D_2)^2$ [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beralih dari $f/10$ ke $f/5$ memperpendek waktu pajanan nebula menjadi $(5/10)^2 = 1/4$ (4 kali lebih cepat) dengan skala pelat $2\times$ lebih lebar. Latihan: hitung skala pelat untuk $f = 1000\ \text{mm}$ (jawaban: $206{,}3''/\text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan noise latar langit yang juga ikut meningkat $4\times$ lebih cepat pada $f/5$.</p>
  <h4>Keterkaitan</h4><p>Sangat penting bagi perancangan sistem kamera di Bab 12 dan pencuplikan piksel Bab 16.</p>
  </details>
  <details>
  <summary><h3>D. Perbesaran maksimum dan minimum berguna pada teleskop</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan rentang perbesaran aman agar citra tetap tajam dan pupil keluar cocok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas perbesaran minimum (pupil keluar $\le 7\ \text{mm}$) dan maksimum ($\approx 2\times D_{\text{mm}}$) teleskop [S-5].</p>
  <h4>Poin bahasan</h4><p>Batas bawah $M_{\text{min}} = D_{\text{mm}}/7$ agar seluruh cahaya masuk ke pupil mata; batas atas $M_{\text{max}} \approx 2 D_{\text{mm}}$ sebelum cakram Airy membesar berlebihan [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{D_{\text{mm}}}{7} \le M_\theta \le 2 D_{\text{mm}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $D_{\text{XP}} = D / M_\theta$ untuk setiap okuler yang dimiliki; pastikan $D_{\text{XP}}$ berada di rentang nyaman $0{,}5\ \text{mm}$ (planet terang) sampai $7\ \text{mm}$ (nebula redup) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $150\ \text{mm}$ memiliki rentang perbesaran berguna sekitar $21\times$ hingga $300\times$. Memasang perbesaran $600\times$ menghasilkan $D_{\text{XP}} = 0{,}25\ \text{mm}$ sehingga floaters mata dan difraksi mengaburkan citra. Latihan: hitung $D_{\text{XP}}$ untuk teleskop $200\ \text{mm}$ pada $M=100\times$ (jawaban: $2{,}0\ \text{mm}$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Pada kondisi seeing buruk, batas atas praktis turun menjadi sekitar $1\times D_{\text{mm}}$ atau lebih rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pupil keluar (Bab 2) dan perbesaran berguna mikroskop (Bab 4).</p>
  </details>
  <details>
  <summary><h3>E. Dampak turbulensi atmosfer (seeing) dan skala Fried r_0</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas praktis pengamatan darat bagi teleskop besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi batas resolusi sudut atmosfer dari parameter panjang koherensi Fried ($r_0$) [S-5].</p>
  <h4>Poin bahasan</h4><p>Definisi skala Fried $r_0$ ($\approx 10\text{--}20\ \text{cm}$ di lokasi observatorium baik pada $550\ \text{nm}$); penskalaan $r_0 \propto \lambda^{6/5}$; batas resolusi eksposur panjang $\theta \approx \lambda / r_0$ [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_{\text{seeing}} \approx \frac{\lambda}{r_0}$ (ketika $D \gg r_0$) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan diameter teleskop $D$ terhadap $r_0$. Ketika $D > r_0$, resolusi sudut eksposur panjang dibatasi oleh atmosfer, bukan oleh diameter optik teleskop [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $r_0 = 10\ \text{cm}$ ($0{,}10\ \text{m}$) dan $\lambda = 550\ \text{nm}$, $\theta_{\text{seeing}} = 5{,}5\times 10^{-6}\ \text{rad} = 1{,}13''$. Latihan: estimasi $\theta_{\text{seeing}}$ bila $r_0 = 15\ \text{cm}$ (jawaban: $0{,}76''$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem optika adaptif (deformable mirror dan laser guide star).</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup segmen teleskop sebelum memasuki optika kamera di Bab 12.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Lensa Kamera, Panjang Fokus, dan Bilangan-f (f-number)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter optik inti kamera modern, termasuk segitiga eksposur geometris, sudut pandang, dan desain retrofokus/telefoto.</p>
  <details>
  <summary><h3>A. Panjang fokus, sudut pandang (FOV), dan crop factor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran fisik sensor terhadap bidang tangkap lensa kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut pandang horizontal, vertikal, dan diagonal dari panjang fokus dan dimensi sensor [S-6].</p>
  <h4>Poin bahasan</h4><p>Sensor Full-Frame ($36 \times 24\ \text{mm}$), APS-C ($\approx 23{,}6 \times 15{,}7\ \text{mm}$), Micro Four Thirds ($17{,}3 \times 13\ \text{mm}$); panjang fokus ekuivalen 35 mm [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{FOV} = 2\arctan\left(\frac{w}{2 f}\right)$; $\text{Crop Factor} = \frac{d_{\text{FF}}}{d_{\text{sensor}}}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi lebar ($w$), tinggi ($h$), atau diagonal ($d$) sensor ke dalam fungsi arctan untuk mendapat sudut pandang rektilinear. Kalikan $f$ dengan crop factor untuk membandingkan FOV setara Full-Frame [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa $50\ \text{mm}$ pada Full-Frame ($w=36\ \text{mm}$) memiliki FOV horizontal $2\arctan(18/50) = 39{,}6^\circ$. Pada APS-C ($1{,}5\times$), FOV setara lensa $75\ \text{mm}$. Latihan: hitung FOV diagonal lensa $24\ \text{mm}$ pada Full-Frame ($d=43{,}3\ \text{mm}$) (jawaban: $84{,}1^\circ$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk lensa rektilinear; lensa fisheye menggunakan proyeksi equidistant atau stereografik.</p>
  <h4>Keterkaitan</h4><p>Dasar pencocokan ukuran sensor CCD/CMOS pada Bab 14.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan-f (f-number), f-stop, dan transmisi T-stop</h3></summary>
  <p><strong>Catatan:</strong> Memahami pengendalian fluks cahaya menuju sensor melalui bukaan diafragma iris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deret f-stop baku dan membedakan rasio geometris f-number terhadap T-stop sinematografi [S-6].</p>
  <h4>Poin bahasan</h4><p>Definisi $N = f / D_{\text{EP}}$; deret standar $\sqrt{2}$ ($f/1{,}4; 2; 2{,}8; 4; 5{,}6; 8; 11; 16$); kaitan T-stop dengan rugi refleksi/serapan kaca [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$N = \frac{f}{D_{\text{EP}}}$; $T = \frac{N}{\sqrt{\tau}}$ (dengan $\tau$ transmisi optik sistem $0 < \tau \le 1$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kenaikan satu langkah f-stop penuh (misal $f/2{,}8 \to f/4$) memotong setengah intensitas iluminasi di sensor sehingga waktu rana perlu digandakan untuk eksposur sama [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa $f/2{,}0$ dengan transmisi total $\tau = 0{,}81$ ($81\%$) memiliki $T = 2{,}0 / \sqrt{0{,}81} = T/2{,}22$. Latihan: berapa kali lebih cepat pengumpulan cahaya $f/1{,}4$ dibanding $f/4$? (jawaban: $(4/1{,}4)^2 \approx 8{,}16\times$, yakni $\approx 3$ stop penuh) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Pada pemotretan jarak sangat dekat (makro), gunakan bilangan-f efektif $N_{\text{eff}} = N(1 + |m|)$.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol kedalaman bidang (Bab 13) dan pencahayaan sensor (Bab 15).</p>
  </details>
  <details>
  <summary><h3>C. Desain lensa retrofokus, normal, dan telefoto</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana posisi elemen depan/belakang menentukan jarak fisik ke sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan struktur lensa retrofokus (sudut lebar) dan telefoto (fokus panjang) terhadap jarak flange-back kamera [S-6].</p>
  <h4>Poin bahasan</h4><p>Konfigurasi Double-Gauss untuk lensa normal $50\ \text{mm}$; retrofokus (elemen divergen di depan) agar BFL $> f_{\text{eff}}$; telefoto (elemen konvergen depan + divergen belakang) agar BFL $< f_{\text{eff}}$ [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio telefoto $= \frac{L_{\text{fisik}}}{f_{\text{eff}}} < 1$; kondisi retrofokus: $\text{BFL} > f_{\text{eff}}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi ruang mekanis cermin/filter di depan sensor (flange focal distance). Bila $f_{\text{eff}}$ lebih pendek dari ruang mekanis tersebut, desain retrofokus wajib diterapkan [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kamera DSLR memiliki flange distance $44\ \text{mm}$; lensa sudut lebar $20\ \text{mm}$ harus berupa retrofokus dengan BFL minimal $\approx 38\text{--}44\ \text{mm}$ agar tidak menabrak cermin. Latihan: bandingkan keunggulan lensa kamera mirrorless ($16\text{--}20\ \text{mm}$ flange) untuk desain sudut lebar [S-6].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optimasi kurva asferis cetak massal menggunakan perangkat lunak ray-tracing komersial.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus Gullstrand dan BFL dari Bab 1.</p>
  </details>
  <details>
  <summary><h3>D. Diafragma iris, bilah bukaan, dan karakter bokeh</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan geometri bukaan fisik terhadap bentuk citra titik di luar fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pengaruh jumlah bilah diafragma dan koreksi aberasi sferis terhadap bentuk bokeh latar belakang [S-6].</p>
  <h4>Poin bahasan</h4><p>Bentuk poligon pada bukaan tertutup (bilah lurus vs melengkung); aberasi sferis residual membentuk cincin terang atau transisi halus; cat's eye bokeh di tepi akibat vinyet mekanis [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter cakram buram objek di luar fokus (jarak $s$) saat fokus berada di $s_0$: $b = \frac{f^2 |s - s_0|}{N \cdot s (s_0 - f)}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memaksimalkan keburaman latar belakang ($s \to \infty$), gunakan panjang fokus $f$ lebih panjang, bilangan-$f$ ($N$) lebih kecil, dan jarak subjek $s_0$ sedekat mungkin [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: subjek pada $s_0 = 2\ \text{m}$ dipotret dengan $85\ \text{mm}\ f/1{,}4$; latar jauh ($s \to \infty$) menghasilkan diameter buram $b \approx 85^2 / (1{,}4 \times 2000) = 2{,}58\ \text{mm}$ di sensor. Latihan: hitung $b$ untuk $50\ \text{mm}\ f/2{,}8$ pada jarak subjek sama (jawaban: $0{,}45\ \text{mm}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Penilaian estetika bokeh bersifat subjektif meski mekanisme optiknya objektif.</p>
  <h4>Keterkaitan</h4><p>Langsung menjadi dasar formalisme lingkaran kebingungan (CoC) pada Bab 13.</p>
  </details>
  <details>
  <summary><h3>E. Difraksi bukaan kecil dan sweet spot ketajaman lensa</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menutup diafragma terlalu kecil justru menurunkan ketajaman citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter cakram Airy di bidang sensor sebagai fungsi f-number dan menemukan kompromi terhadap aberasi [S-6].</p>
  <h4>Poin bahasan</h4><p>Rumus diameter cakram Airy $d_{\text{Airy}} = 2{,}44\lambda N$; aberasi dominan di bukaan besar ($f/1{,}4\text{--}f/2{,}8$); difraksi dominan di bukaan sempit ($f/11\text{--}f/22$); sweet spot lensa ($f/5{,}6\text{--}f/8$) [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{Airy}} = 2{,}44\,\lambda\,N$ (diameter antara minimum pertama di bidang sensor) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $d_{\text{Airy}}$ terhadap ukuran piksel sensor $p$. Bila $d_{\text{Airy}} > 2p$, ketajaman lensa mulai dibatasi oleh difraksi (diffraction-limited) [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $\lambda = 550\ \text{nm}$, bukaan $f/16$ memberi $d_{\text{Airy}} = 2{,}44(0{,}55\ \mu\text{m})(16) = 21{,}5\ \mu\text{m}$, jauh lebih besar dari piksel $3{,}7\ \mu\text{m}$ sehingga detail melembut. Latihan: hitung $N$ batas difraksi untuk piksel $4\ \mu\text{m}$ pada $\lambda = 550\ \text{nm}$ ($d_{\text{Airy}} = 2p = 8\ \mu\text{m}$) (jawaban: $N \approx f/6{,}0$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Titik sweet spot lensa nyata bergantung pada kualitas koreksi aberasi masing-masing model lensa.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan f-number (Bab 12) ke pencuplikan Nyquist (Bab 16) dan MTF (Bab 17).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kedalaman Bidang (Depth of Field), Fokus Hiperfokal, dan Lingkaran Kebingungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi rentang jarak objek yang tetap tampak tajam secara perseptual maupun berbasis batas piksel.</p>
  <details>
  <summary><h3>A. Lingkaran kebingungan (circle of confusion) dan persepsi ketajaman</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ambang buram maksimum yang masih diterima mata sebagai titik tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai lingkaran kebingungan ($c$) standar untuk berbagai ukuran sensor kamera [S-6].</p>
  <h4>Poin bahasan</h4><p>Definisi CoC berbasis ukuran cetak baku ($8\times 10\ \text{inci}$) dan jarak pandang $25\ \text{cm}$; aturan praktis $c \approx d_{\text{sensor}} / 1500$; CoC berbasis piksel untuk pencitraan ilmiah [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\text{standar}} \approx \frac{d_{\text{sensor}}}{1500}$ ($\approx 0{,}029\ \text{mm}$ untuk Full-Frame; $\approx 0{,}019\ \text{mm}$ untuk APS-C) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fotografi umum, gunakan $c_{\text{standar}}$. Untuk inspeksi piksel 1:1 (pixel-peeping) atau metrologi industri, ganti $c$ menjadi $1\text{--}2\times$ ukuran piksel fisik sensor [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor Full-Frame ($d = 43{,}3\ \text{mm}$) memiliki $c = 43{,}3/1500 = 0{,}029\ \text{mm}$ ($29\ \mu\text{m}$). Bila kamera ilmiah memiliki piksel $4{,}5\ \mu\text{m}$, kriteria ketat menuntut $c \le 9\ \mu\text{m}$. Latihan: hitung $c_{\text{standar}}$ untuk sensor Micro Four Thirds ($d = 21{,}6\ \text{mm}$) (jawaban: $0{,}0144\ \text{mm}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Bersifat konvensi perseptual; nilai akhir tajam atau tidak bergantung pada perbesaran akhir dan jarak pandang cetak.</p>
  <h4>Keterkaitan</h4><p>Parameter kunci dalam penurunan jarak hiperfokal (Subbab 13.B) dan DOF (Subbab 13.C).</p>
  </details>
  <details>
  <summary><h3>B. Jarak hiperfokal untuk ketajaman lanskap maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jarak fokus tunggal yang menjaga ketajaman hingga tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak hiperfokal $H$ dan menjelaskan sifat bahwa batas tajam terdekat berada tepat di $H/2$ [S-6].</p>
  <h4>Poin bahasan</h4><p>Definisi jarak hiperfokal $H$; pengaruh kuadrat panjang fokus $f^2$; hubungan terbalik terhadap $N$ dan $c$; fokus lanskap optimal [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$H = \frac{f^2}{N c} + f \approx \frac{f^2}{N c}$ (untuk $H \gg f$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $f$ dan $c$ dalam milimeter, lalu bagi hasilnya dengan $1000$ untuk membaca jarak hiperfokal dalam meter. Ketika lensa difokuskan tepat pada $H$, rentang tajam membentang dari $H/2$ hingga $\infty$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa $24\ \text{mm}$ pada Full-Frame ($c = 0{,}030\ \text{mm}$) di bukaan $f/8$ memiliki $H = 24^2 / (8 \times 0{,}030) = 2400\ \text{mm} = 2{,}40\ \text{m}$, sehingga rentang tajam dari $1{,}20\ \text{m}$ sampai $\infty$. Latihan: hitung $H$ untuk $50\ \text{mm}\ f/8$ (jawaban: $10{,}4\ \text{m}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Perlu hati-hati memakai $f/16$ atau lebih kecil demi memperpendek $H$ karena difraksi menurunkan ketajaman keseluruhan.</p>
  <h4>Keterkaitan</h4><p>Langsung diperluas menjadi persamaan DOF penuh di Subbab 13.C.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan batas dekat, batas jauh, dan total depth of field</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rentang ruang objek tajam di depan dan di belakang titik fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan menggunakan persamaan $D_N$, $D_F$, dan $\text{DOF} = D_F - D_N$ untuk berbagai jarak fokus [S-6].</p>
  <h4>Poin bahasan</h4><p>Batas dekat $D_N$; batas jauh $D_F$; asimetri distribusi DOF ($1/3$ di depan dan $2/3$ di belakang hanya pada jarak menengah tertentu); simetri $1:1$ pada jarak makro [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$D_N = \frac{s (H - f)}{H + s - 2f}$; $D_F = \frac{s (H - f)}{H - s}$ (berlaku untuk $s < H$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $H = f^2/(Nc) + f$; (2) evaluasi $D_N$ dan $D_F$ dalam satuan seragam; (3) periksa bila $s \ge H$ maka $D_F \to \infty$ [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $50\ \text{mm}\ f/4$, $c = 0{,}03\ \text{mm}$ ($H = 20{,}88\ \text{m}$), fokus di $s = 5\ \text{m}$ memberi $D_N = 4{,}03\ \text{m}$ dan $D_F = 6{,}56\ \text{m}$ ($\text{DOF} = 2{,}53\ \text{m}$). Latihan: hitung $D_N$ dan $D_F$ pada $s = 2\ \text{m}$ (jawaban: $D_N = 1{,}83\ \text{m}$, $D_F = 2{,}21\ \text{m}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan kelengkungan bidang lensa yang menggeser fokus tepi keluar dari bidang datar teoritis.</p>
  <h4>Keterkaitan</h4><p>Terkait erat dengan depth of field mikroskop (Bab 7) dan depth of focus sensor (Subbab 13.D).</p>
  </details>
  <details>
  <summary><h3>D. Depth of focus pada sisi sensor dan toleransi mekanis</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi toleransi pergeseran aksial bidang sensor di dalam bodi kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung depth of focus (sisi citra) dan mengaitkannya dengan akurasi sistem autofokus serta flatness sensor [S-6].</p>
  <h4>Poin bahasan</h4><p>Perbedaan depth of field (ruang objek) versus depth of focus (ruang citra); proporsionalitas langsung $\text{DoF}_{\text{citra}} = 2 N c (1 + |m|)$; toleransi dudukan lensa [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{DoF}_{\text{citra}} \approx 2 N c (1 + |m|)$ (rentang total $\pm N c$) [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan f-number $N$ dan batas CoC ketat ($c$) ke dalam rumus untuk memperoleh toleransi kemiringan/pergeseran bidang sensor dalam mikrometer [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa cepat $f/1{,}4$ dengan batas CoC piksel $c = 6\ \mu\text{m}$ ($|m| \ll 1$) hanya memiliki depth of focus total $2(1{,}4)(6) = 16{,}8\ \mu\text{m}$ ($\pm 8{,}4\ \mu\text{m}$). Latihan: hitung untuk $f/8$ (jawaban: $96\ \mu\text{m}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi difraksi pada $N$ besar.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan ketatnya toleransi flange-back pada kamera digital beresolusi tinggi (Bab 14 dan 18).</p>
  </details>
  <details>
  <summary><h3>E. Fotografi makro, perbesaran efektif, dan metode focus stacking</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi penyempitan ekstrem depth of field saat memotret objek sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung DOF makro menggunakan perbesaran $m$ dan merancang langkah pergeseran fokus bertingkat (focus stacking) [S-6].</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan $\text{DOF}_{\text{makro}} \approx 2 N c (1 + |m|) / m^2$; penurunan bukaan efektif $N_{\text{eff}} = N(1+|m|)$; langkah z-stacking sebesar $70\%\text{--}80\%$ DOF [S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{DOF}_{\text{makro}} \approx \frac{2 N c (1 + |m|)}{m^2}$; $\Delta z_{\text{step}} \approx 0{,}75\,\text{DOF}_{\text{makro}}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pemotretan $1:1$ ($|m|=1$), gunakan $N_{\text{eff}} = 2N$ untuk mencegah salah ukur eksposur dan hitung batas difraksi nyata sebelum memilih bukaan terkecil [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: makro $1:1$ ($|m|=1$) di $f/8$ dengan $c = 0{,}02\ \text{mm}$ memiliki $\text{DOF}_{\text{makro}} = 2(8)(0{,}02)(2)/1^2 = 0{,}64\ \text{mm}$. Latihan: hitung untuk perbesaran $2:1$ ($|m|=2$) pada $f/5{,}6$ (jawaban: $0{,}17\ \text{mm}$, sehingga butuh langkah z-stack sekitar $0{,}13\ \text{mm}$) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Perangkat lunak penggabung citra (focus stacking) dibahas sebatas strategi akuisisi optik, bukan algoritma piramida Laplacian.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori lensa kamera ke mikroskopi digital dan pengujian instrumen pada Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Detektor Citra CCD dan CMOS: Arsitektur dan Prinsip Kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas transduksi foton menjadi sinyal digital pada sensor solid-state CCD dan CMOS yang menggantikan pelat film fotografi.</p>
  <details>
  <summary><h3>A. Efek fotolistrik internal dan pembentukan pasangan elektron-hole</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan proses fisis pengubahan energi foton cahaya menjadi muatan listrik di silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang gelombang batas serap (cut-off) silikon dan jumlah foton yang diperlukan per piksel [S-4].</p>
  <h4>Poin bahasan</h4><p>Energi celah pita silikon ($E_g \approx 1{,}12\ \text{eV}$ pada $300\ \text{K}$); batas sensitivitas inframerah dekat ($\approx 1100\ \text{nm}$); penyimpanan elektron pada sumur potensial fotodioda [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{\text{cut}} = \frac{h c}{E_g} \approx \frac{1240\ \text{eV}\cdot\text{nm}}{E_g\ (\text{eV})}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memastikan foton mampu membangkitkan elektron bebas di sensor silikon, periksa apakah $\lambda < \lambda_{\text{cut}}$. Untuk cahaya $>1100\ \text{nm}$, diperlukan material lain seperti InGaAs [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada silikon dengan $E_g = 1{,}12\ \text{eV}$, $\lambda_{\text{cut}} = 1240 / 1{,}12 = 1107\ \text{nm}$. Latihan: hitung energi satu foton hijau $550\ \text{nm}$ dalam eV (jawaban: $2{,}25\ \text{eV}$, lebih dari cukup untuk eksitasi elektron silikon) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika pita energi kuantum kristal secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi efisiensi kuantum (QE) di Bab 15.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur CCD: transfer muatan serial-paralel dan readout tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan cara kerja sensor Charge-Coupled Device klasik dalam membaca baris demi baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme pergeseran muatan CCD (full-frame, frame-transfer, interline) serta efek blooming dan smear [S-4].</p>
  <h4>Poin bahasan</h4><p>Register geser vertikal dan horizontal; satu amplifier keluaran bersama (uniformitas tinggi); waktu readout lambat dibanding CMOS; antiblooming gate [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{read,CCD}} \approx \frac{N_x N_y}{f_{\text{clock}}} + N_y t_{\text{line}}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi risiko artefak pada aplikasi eksposur terang: CCD tanpa antiblooming drain mengalami peluberan vertikal (blooming) saat sumur potensial jenuh [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor CCD $1024\times 1024$ piksel yang dibaca pada kecepatan $f_{\text{clock}} = 1\ \text{MHz}$ memerlukan waktu readout minimal sekitar $1{,}05\ \text{s}$ per bingkai. Latihan: sebutkan mengapa CCD full-frame umumnya membutuhkan rana mekanis selama pembacaan (jawaban: agar foton baru tidak menimbulkan garis smear saat muatan digeser) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan arsitektur fungsional; desain gerbang transistor MOS berada di bidang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Bandingkan langsung dengan arsitektur paralel CMOS di Subbab 14.C.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur CMOS aktif (APS) dan pembacaan paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan kecepatan, konsumsi daya, dan integrasi ADC pada sensor CMOS modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan arsitektur Active Pixel Sensor CMOS terhadap CCD dalam hal laju bingkai, derau, dan fill factor [S-4].</p>
  <h4>Poin bahasan</h4><p>Amplifier lokal di tiap piksel (3T/4T); ADC per kolom (column-parallel); laju bingkai tinggi; variasi respons piksel (PRNU/FPN) lebih besar; rolling shutter vs global shutter [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Fill Factor} = \frac{A_{\text{peka}}}{A_{\text{piksel}}}$ (ditingkatkan mendekati $90\%\text{--}100\%$ lewat microlens array atau desain back-illuminated) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sensor CMOS rolling shutter untuk sensitivitas tertinggi dan derau baca terendah pada subjek statis; pilih global shutter bila objek bergerak cepat untuk menghindari distorsi miring [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor CMOS $2048\times 2048$ yang membaca $2048$ kolom secara paralel dapat mencapai laju $>50\text{--}100\ \text{fps}$, jauh melampaui CCD klasik dengan ADC tunggal. Latihan: jelaskan keunggulan utama sensor BSI (Back-Side Illuminated) dibanding FSI (jawaban: jalur cahaya tidak terhalang lapisan kabel logam sehingga QE naik drastis) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan tata letak sirkuit terpadu semikonduktor (VLSI).</p>
  <h4>Keterkaitan</h4><p>Dasar evaluasi parameter kinerja kuantitatif pada Bab 15.</p>
  </details>
  <details>
  <summary><h3>D. Filter warna Bayer dan perbandingan sensor monokromatik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sensor warna tunggal menangkap informasi merah, hijau, dan biru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak pola filter Bayer (RGGB) terhadap sensitivitas foton dan resolusi spasial efektif [S-4].</p>
  <h4>Poin bahasan</h4><p>Pola mosaik RGGB ($50\%$ hijau, $25\%$ merah, $25\%$ biru); proses demosaicing; kehilangan $\approx 2/3$ foton per piksel; keunggulan sensor monokromatik pada mikroskopi dan astronomi [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio piksel sampel warna pada kisi Bayer: $G = \frac{N}{2}$, $R = \frac{N}{4}$, $B = \frac{N}{4}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pencitraan kuantitatif berintensitas rendah (fluoresensi atau nebula sempit), prioritaskan sensor monokromatik + roda filter RGB/bandpass guna memaksimalkan foton yang tertangkap tiap piksel [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sensor Bayer RGGB, cahaya monokromatik hijau $530\ \text{nm}$ hanya terdeteksi kuat oleh separuh piksel, sementara kanal merah dan biru nyaris kosong. Latihan: jelaskan penyebab munculnya artefak warna moire saat pola garis rapat memotong kisi Bayer (jawaban: undersampling warna pada frekuensi spasial tinggi) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Algoritma demosaicing modern (spline/edge-directed) tidak dibahas secara matematis.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pencuplikan spasial Nyquist di Bab 16.</p>
  </details>
  <details>
  <summary><h3>E. Gain konversi (e-/ADU) dan kedalaman bit ADC</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi cacah fotoelektron fisik menjadi nilai intensitas piksel digital (gray level).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gain konversi optimal agar kapasitas sumur penuh dan derau baca terwakili proporsional dalam ADC [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi ADU/DN (Analog-to-Digital Unit); gain $K$ ($e^-/\text{ADU}$); kedalaman bit 8, 12, 14, dan 16 bit; saturasi digital versus saturasi fisik [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$K = \frac{\text{FWC}}{2^b - 1}$ (gain unity/penuh agar seluruh FWC masuk ke rentang $b$ bit) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai $K$ cukup kecil untuk mencuplik derau baca (idealnya $K \le \sigma_r$ agar derau baca tidak hilang oleh quantization noise) namun cukup besar agar tidak memotong FWC [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor dengan $\text{FWC} = 30{.}000\ e^-$ dan ADC 12-bit ($4095$ level) memiliki gain $K = 30{.}000/4095 = 7{,}33\ e^-/\text{ADU}$. Jika $\sigma_r = 2\ e^-$, quantization noise $K/\sqrt{12} = 2{,}1\ e^-$ mulai menyamai derau baca. Latihan: hitung $K$ untuk ADC 16-bit ($65{.}535$ level) (jawaban: $0{,}46\ e^-/\text{ADU}$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Mode high-gain menurunkan FWC efektif demi memperkecil derau baca elektronik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung bagi model SNR dan rentang dinamis di Bab 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Efisiensi Kuantum (QE), Kapasitas Sumur Penuh (FWC), dan Derau Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kualitas fisik detektor citra melalui efisiensi deteksi foton, batas saturasi, komponen derau, dan rasio sinyal terhadap derau (SNR).</p>
  <details>
  <summary><h3>A. Efisiensi kuantum (QE) dan responsivitas spektral</h3></summary>
  <p><strong>Catatan:</strong> Mengukur persentase foton datang yang berhasil diubah menjadi elektron sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah fotoelektron tergenerasi dari fluks foton masuk dan kurva $\text{QE}(\lambda)$ [S-4].</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{QE}(\lambda) = N_e / N_{\text{foton}}$; puncak QE sensor FSI ($\approx 50\%\text{--}65\%$) vs BSI ($\approx 85\%\text{--}95\%$); ketergantungan pada panjang gelombang [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$S = \Phi_{\text{foton}} \cdot t_{\text{exp}} \cdot \text{QE}(\lambda)$ (satuan elektron $e^-$) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai QE spesifik pada panjang gelombang emisi target (misal $656\ \text{nm}$ H-alpha pada astronomi atau $510\ \text{nm}$ GFP pada mikroskopi), bukan hanya angka puncak katalog [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $200$ foton tiba di satu piksel selama eksposur. Sensor FSI ($\text{QE}=0{,}50$) menghasilkan $100\ e^-$, sedangkan sensor BSI ($\text{QE}=0{,}90$) menghasilkan $180\ e^-$. Latihan: hitung rasio perbaikan SNR shot-noise akibat kenaikan QE tersebut (jawaban: $\sqrt{180/100} = 1{,}34\times$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Bukan quantum yield fluoresensi kimia; QE di sini khusus milik detektor fotoelektronik.</p>
  <h4>Keterkaitan</h4><p>Komponen pertama dalam persamaan SNR lengkap (Subbab 15.D).</p>
  </details>
  <details>
  <summary><h3>B. Kapasitas sumur penuh (FWC) dan rentang dinamis (DR)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas maksimum elektron per piksel dan rasio sinyal terang-gelap yang dapat direkam sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rentang dinamis sensor dalam satuan rasio linear dan desibel (dB) dari FWC dan derau baca [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengaruh luas piksel terhadap FWC; definisi $\text{DR} = \text{FWC} / \sigma_r$; konversi ke desibel dan photographic stops ($\log_2 \text{DR}$); efek binning piksel $2\times 2$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{DR} = \frac{\text{FWC}}{\sigma_r}$; $\text{DR (dB)} = 20 \log_{10}\left(\frac{\text{FWC}}{\sigma_r}\right)$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan data FWC dan $\sigma_r$ diambil pada mode gain yang sama. Ingat menaikkan gain memperkecil $\sigma_r$ namun juga sering memangkas FWC efektif sehingga DR belum tentu naik [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor sCMOS dengan $\text{FWC} = 30{.}000\ e^-$ dan $\sigma_r = 1{,}5\ e^-$ memiliki $\text{DR} = 20{.}000$ ($86{,}0\ \text{dB}$ atau $14{,}3$ stop). Latihan: hitung DR (dB) untuk $\text{FWC} = 10{.}000\ e^-$ dan $\sigma_r = 5\ e^-$ (jawaban: $66{,}0\ \text{dB}$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Pada citra terang, DR efektif dibatasi oleh shot noise foton, bukan hanya derau baca.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan pada kalibrasi linearitas sensor di Bab 18.</p>
  </details>
  <details>
  <summary><h3>C. Shot noise foton, arus gelap, dan derau baca</h3></summary>
  <p><strong>Catatan:</strong> Memilah tiga sumber ketidakpastian utama dalam pengukuran intensitas piksel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besar masing-masing komponen derau (shot noise, dark noise, read noise) untuk kondisi eksposur tertentu [S-4].</p>
  <h4>Poin bahasan</h4><p>Statistik Poisson untuk foton ($\sigma_{\text{shot}} = \sqrt{S}$); arus gelap termal ($I_d \cdot t$) dan pendinginan termoelektrik (TEC); read noise elektronik ($\sigma_r$) independen terhadap waktu [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{tot}} = \sqrt{S + I_d t + \sigma_r^2}$ (satuan elektron $e^-$) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung sinyal $S$ ($e^-$); (2) hitung akumulasi elektron gelap $D = I_d t$; (3) kuadratkan $\sigma_r$; (4) jumlahkan variansi dan tarik akar kuadrat untuk mendapat derau total [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: piksel menerima $S = 100\ e^-$, $I_d = 0{,}5\ e^-/\text{s}$ selama $t = 20\ \text{s}$ ($D = 10\ e^-$), dan $\sigma_r = 3\ e^-$. Maka $\sigma_{\text{tot}} = \sqrt{100 + 10 + 9} = 10{,}9\ e^-$. Latihan: identifikasi sumber derau dominan pada contoh tersebut (jawaban: shot noise foton) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Arus gelap berlipat ganda kira-kira setiap kenaikan suhu $6^\circ\text{C}\text{--}7^\circ\text{C}$ pada silikon tipikal.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk analisis SNR (Subbab 15.D) dan kalibrasi dark-frame (Bab 18).</p>
  </details>
  <details>
  <summary><h3>D. Persamaan SNR lengkap dan rezim operasi kamera</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah sistem beroperasi pada batas derau baca atau batas foton (shot-noise limited).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung SNR piksel dan ambang sinyal tempat shot noise melampaui read noise [S-4].</p>
  <h4>Poin bahasan</h4><p>Formula SNR CCD/CMOS standar; rezim read-noise limited ($S \ll \sigma_r^2$) versus photon-shot-noise limited ($S \gg \sigma_r^2$); strategi stacking eksposur panjang [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{SNR} = \frac{S}{\sqrt{S + I_d t + \sigma_r^2}}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mencapai operasi optimal yang hanya dibatasi oleh hukum fisika foton, usahakan sinyal per eksposur memenuhi $S \ge 10\,\sigma_r^2$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika $\sigma_r = 2\ e^-$, maka ambang $S \approx 40\ e^-$ sudah berada di rezim shot-noise limited. Bila $S = 400\ e^-$ dan $D \approx 0$, maka $\text{SNR} = 400 / \sqrt{400 + 4} = 19{,}9$. Latihan: hitung SNR bila eksposur dipotong menjadi $S = 4\ e^-$ (jawaban: $1{,}41$, jauh memburuk) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan derau latar belakang langit/autofluoresensi ($B$); tambahkan $B$ di bawah tanda akar jika ada latar seragam.</p>
  <h4>Keterkaitan</h4><p>Memandu keputusan pemilihan kamera pada studi kasus Bab 19.</p>
  </details>
  <details>
  <summary><h3>E. Pendinginan sensor, amp glow, dan derau pola tetap (FPN)</h3></summary>
  <p><strong>Catatan:</strong> Mengelola artefak termal dan ketidakseragaman antar-piksel pada eksposur panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan manfaat pendinginan aktif terhadap arus gelap serta membedakan derau acak dengan Fixed Pattern Noise (FPN) [S-4].</p>
  <h4>Poin bahasan</h4><p>Pendinginan Peltier (TEC) pada kamera astronomi/ilmiah; pengurangan arus gelap eksponensial; bias frame untuk menghapus offset/amp glow; flat frame untuk koreksi PRNU [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{I}_{\text{terkalibrasi}} = \frac{I_{\text{mentah}} - I_{\text{dark}}}{I_{\text{flat,norm}}}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil master dark pada suhu dan durasi eksposur identik dengan citra objek, lalu normalisasi master flat terhadap nilai rata-rata tengah sebelum pembagian [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendinginkan sensor dari $+20^\circ\text{C}$ ke $-15^\circ\text{C}$ ($\Delta T = -35^\circ\text{C}$, sekitar $5\text{--}6$ kali pemaruhan) memangkas arus gelap lebih dari $32\times$ lipat. Latihan: jelaskan mengapa FPN tidak dapat dihilangkan dengan merata-ratakan banyak frame mentah tanpa kalibrasi dark/flat (jawaban: pola tersebut bersifat tetap di tiap bingkai) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kontrol PID termoelektrik.</p>
  <h4>Keterkaitan</h4><p>Langsung diaplikasikan dalam prosedur kalibrasi pada Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pencuplikan Spasial Nyquist dan Penggandengan Lensa-Sensor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani optika gelombang dengan pencitraan digital dengan menetapkan syarat ukuran piksel agar detail optik terekam tanpa aliasing.</p>
  <details>
  <summary><h3>A. Teorema sampling Nyquist-Shannon dalam domain spasial</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan syarat minimal dua piksel per siklus frekuensi spasial tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi Nyquist sensor dari jarak antar-piksel (pixel pitch) dalam siklus per milimeter [S-3].</p>
  <h4>Poin bahasan</h4><p>Frekuensi spasial $f_s$ (lp/mm atau siklus/$\mu$m); batas Nyquist $f_N = 1/(2p)$; fenomena aliasing dan pola moire saat $f_{\text{optik}} > f_N$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_N = \frac{1}{2 p}$ (dalam lp/mm bila $p$ dalam mm) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan ukuran piksel fisik $p$ (pitch antar-pusat piksel). Jika frekuensi potong optik lensa $f_c = 1/(\lambda N)$ melebihi $f_N$, ada risiko aliasing bila tidak diberi optical low-pass filter (OLPF) [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor dengan piksel $p = 5\ \mu\text{m}$ ($0{,}005\ \text{mm}$) memiliki frekuensi Nyquist $f_N = 1/(0{,}010) = 100\ \text{lp/mm}$. Latihan: hitung $f_N$ untuk sensor ponsel ber-piksel $1{,}0\ \mu\text{m}$ (jawaban: $500\ \text{lp/mm}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk sensor monokromatik atau kanal luminansi; sensor Bayer memiliki batas warna lebih rendah.</p>
  <h4>Keterkaitan</h4><p>Dasar penurunan pencocokan mikroskop-kamera (Subbab 16.B) dan teleskop-kamera (Subbab 16.C).</p>
  </details>
  <details>
  <summary><h3>B. Aturan pencuplikan Nyquist pada mikroskop digital</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran piksel kamera atau perbesaran adaptor C-mount yang ideal untuk objektif tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kriteria Nyquist mikroskopi untuk memeriksa kondisi undersampling, optimal, atau oversampling [S-3].</p>
  <h4>Poin bahasan</h4><p>Hubungan resolusi optik $d$, perbesaran total kamera $M$, dan ukuran piksel $p$; faktor praktis $K = 2\text{--}3$ piksel per jarak resolusi [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{p_{\text{sensor}}}{M_{\text{kamera}}} \le \frac{d}{2}$ (minimal $2\times$ pencuplikan; optimal praktis $\frac{d}{2{,}3}\text{--}\frac{d}{3}$) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu batas resolusi $d$ objektif (misal Rayleigh $0{,}61\lambda/\text{NA}$), bagi dengan $2{,}3$ untuk target ukuran sampel per piksel di objek, lalu bagi $p_{\text{sensor}}$ dengan angka tersebut guna mendapat $M_{\text{kamera}}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: objektif `40x/0.95` ($\lambda=550\ \text{nm}$) memiliki $d_{\text{Rayleigh}} = 353\ \text{nm}$. Target Nyquist optimal $\approx 353/2{,}3 = 153\ \text{nm/piksel}$. Kamera ber-piksel $6{,}5\ \mu\text{m}$ membutuhkan $M = 6500/153 = 42{,}5\times$ (cocok dengan adaptor $1\times$). Latihan: periksa apakah kamera $3{,}45\ \mu\text{m}$ pada $40\times$ mengalami oversampling (jawaban: $86{,}25\ \text{nm/piksel}$, ya oversampling sekitar $4\times$ per jarak Rayleigh) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Aturan Nyquist ketat hanya berlaku jika spesimen benar-benar mengandung detail sehalus batas difraksi dan bebas derau.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Bab 4 (adaptor C-mount) dan Bab 6 (Rayleigh/Abbe).</p>
  </details>
  <details>
  <summary><h3>C. Sampling skala pelat (arcsec/piksel) pada astrofotografi</h3></summary>
  <p><strong>Catatan:</strong> Mencocokkan ukuran piksel kamera astronomi terhadap panjang fokus teleskop dan kondisi seeing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung resolusi sudut per piksel kamera pada teleskop dan menilai kecocokannya terhadap seeing atmosfer [S-5].</p>
  <h4>Poin bahasan</h4><p>Rumus $s = 206{,}265 \cdot p_{\mu\text{m}} / f_{\text{mm}}$; aturan praktis seeing-limited ($1/2$ hingga $1/3$ FWHM seeing); risiko bintang kotak saat undersampling [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$s\ (\text{arcsec/piksel}) = \frac{206{,}265 \times p\ (\mu\text{m})}{f\ (\text{mm})}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur atau estimasi FWHM seeing lokasi (misal $2{,}0''$). Target skala pelat berada di rentang $0{,}67''\text{--}1{,}0''/\text{piksel}$ untuk pencitraan langit dalam yang seimbang [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teleskop $f = 1000\ \text{mm}$ dengan kamera ber-piksel $3{,}76\ \mu\text{m}$ memberi $s = 206{,}265(3{,}76)/1000 = 0{,}78''/\text{piksel}$ (ideal untuk seeing $2''$). Latihan: hitung $s$ bila panjang fokus digandakan memakai Barlow $2\times$ menjadi $2000\ \text{mm}$ (jawaban: $0{,}39''/\text{piksel}$, mulai oversampling pada seeing $2''$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Untuk lucky imaging planet terang, gunakan sampling lebih rapat ($f/N \approx 5 \times p_{\mu\text{m}}$) demi menangkap batas difraksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan parameter seeing Bab 11 dan ukuran piksel Bab 14.</p>
  </details>
  <details>
  <summary><h3>D. Dampak oversampling berlebihan terhadap SNR dan bidang pandang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mengecilkan piksel tanpa batas justru merugikan citra cahaya redup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi rugi rasio sinyal terhadap derau per piksel ketika citra dicuplik jauh melampaui batas Nyquist [S-3].</p>
  <h4>Poin bahasan</h4><p>Penyebaran foton yang sama ke lebih banyak piksel; dominasi read noise pada tiap piksel kecil; pembengkakan ukuran file tanpa tambahan detail nyata; manfaat pixel binning $2\times 2$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$S_{\text{piksel}} \propto p_{\text{obj}}^2$; binning $k\times k$ meningkatkan SNR baca sebesar faktor $k^2$ (hardware) atau $k$ (software) [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika rasio pencuplikan sudah $>4\times$ per jarak resolusi pada target redup, aktifkan binning $2\times 2$ untuk memulihkan SNR dan kecepatan pembacaan tanpa kehilangan detail teresolusi [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti kamera $6\ \mu\text{m}$ ke $3\ \mu\text{m}$ pada lensa tetap membagi fluks foton per piksel menjadi $1/4$ (penurunan SNR shot-noise sebesar $2\times$ per piksel). Latihan: sebutkan dampak binning $2\times 2$ terhadap resolusi Nyquist kamera oversampling tersebut (jawaban: ukuran piksel efektif kembali $6\ \mu\text{m}$, resolusi optik tetap terjaga) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Binning perangkat lunak mengurangi derau per piksel hasil tetapi menaikkan derau baca efektif sebesar $\sqrt{k^2} = k$.</p>
  <h4>Keterkaitan</h4><p>Memadukan tradeoff antara Bab 15 (SNR) dan Bab 16 (Nyquist).</p>
  </details>
  <details>
  <summary><h3>E. Optical low-pass filter (OLPF) dan penghilangan efek moire</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi kristal birefringent tipis di depan sensor kamera komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara kerja filter anti-aliasing optik dan alasan kamera resolusi sangat tinggi mulai meniadakannya [S-4].</p>
  <h4>Poin bahasan</h4><p>Pemisahan berkas ganda menggunakan kristal kuarsa/litium niobat; pemotongan frekuensi di atas $f_N$; sedikit pelunakan ketajaman piksel; tren penghilangan OLPF pada sensor $>40\ \text{MP}$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pemisahan berkas birefringent OLPF umumnya dirancang setara $0{,}5\text{--}1{,}0$ pitch piksel [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas difraksi lensa pada bukaan kerja terhadap pitch piksel: semakin kecil piksel relatif terhadap cakram Airy, semakin alami efek anti-aliasing optiknya tanpa perlu OLPF fisik [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sensor $60\ \text{MP}$ ber-piksel $3{,}7\ \mu\text{m}$, difraksi lensa di $f/8$ ($d_{\text{Airy}} = 10{,}7\ \mu\text{m}$) sudah bertindak sebagai low-pass filter alami sehingga OLPF fisik dapat dihilangkan. Latihan: sebutkan satu jenis objek yang paling mudah memicu moire pada kamera tanpa OLPF (jawaban: kain tenun halus atau kisi uji periodik) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Konstruksi polarisasi kristal OLPF detail dibahas di buku Optika Polarisasi terpisah.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis respons frekuensi menyeluruh pada Bab 17 (MTF).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Fungsi Transfer Modulasi (MTF) pada Sistem Pencitraan Lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan kinerja lensa, obstruksi, aberasi, dan ukuran piksel sensor ke dalam satu kerangka kurva respons kontras terhadap frekuensi spasial.</p>
  <details>
  <summary><h3>A. Definisi kontras modulasi dan fungsi transfer modulasi (MTF)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa baik instrumen mempertahankan kontras target garis seiring makin rapatnya garis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontras modulasi objek/citra serta mengartikan grafik kurva MTF terhadap frekuensi spasial [S-5].</p>
  <h4>Poin bahasan</h4><p>Target kisi sinusoidal; definisi kontras Michelson $C$; rasio $\text{MTF}(f) = C_{\text{citra}} / C_{\text{objek}}$; frekuensi potong (cut-off) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$C = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}}$; $\text{MTF}(f) = \frac{C_{\text{citra}}(f)}{C_{\text{objek}}(f)}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kurva MTF pada frekuensi rendah (kontras makro, misal $10\ \text{lp/mm}$) dan frekuensi tinggi (detail halus, misal $30\text{--}50\ \text{lp/mm}$) [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola garis berkontras awal $C_{\text{objek}} = 0{,}80$ yang tercitra dengan $I_{\max} = 0{,}70$ dan $I_{\min} = 0{,}30$ memiliki $C_{\text{citra}} = 0{,}40$, sehingga $\text{MTF} = 0{,}40 / 0{,}80 = 0{,}50$ ($50\%$). Latihan: hitung kontras citra jika MTF turun menjadi $0{,}25$ pada objek berkontras $1{,}0$ (jawaban: $0{,}25$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>MTF mengabaikan komponen pergeseran fasa (Phase Transfer Function) yang berperan pada inversi kontras defokus.</p>
  <h4>Keterkaitan</h4><p>Terhubung secara matematis ke Transformasi Fourier PSF (dibahas mendalam di Buku 40).</p>
  </details>
  <details>
  <summary><h3>B. MTF ideal batas difraksi apertur sirkular</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kurva batas atas kinerja optik yang tidak mungkin dilampaui oleh lensa nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi potong inkoheren $f_c$ dan menafsirkan penurunan monoton kurva MTF bebas aberasi [S-5].</p>
  <h4>Poin bahasan</h4><p>Frekuensi potong inkoheren $f_c = 1/(\lambda N) = 2\,\text{NA}/\lambda$; penurunan hampir linear di frekuensi menengah; batas ideal perbandingan lensa [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_c = \frac{1}{\lambda N}$ (dalam $\text{siklus/mm}$ bila $\lambda$ dalam mm) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan $\lambda$ dalam milimeter (misal $0{,}00055\ \text{mm}$) dan f-number $N$ untuk mendapat batas maksimum frekuensi yang mampu melintasi apertur lensa [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lensa $f/4$ bebas aberasi pada $\lambda = 550\ \text{nm}$ memiliki $f_c = 1/(0{,}00055 \times 4) = 455\ \text{lp/mm}$. Latihan: hitung $f_c$ pada bukaan $f/16$ (jawaban: $114\ \text{lp/mm}$, sejalan dengan pelembutan difraksi) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk iluminasi inkoheren monokromatik di sumbu optik.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur bagi lensa kamera (Bab 12) dan teleskop terobstruksi (Subbab 17.C).</p>
  </details>
  <details>
  <summary><h3>C. Dampak obstruksi pusat dan aberasi terhadap kurva MTF</h3></summary>
  <p><strong>Catatan:</strong> Memahami pergeseran bentuk kurva MTF pada teleskop Cassegrain maupun lensa defokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan bentuk kurva MTF teleskop refraktor tanpa obstruksi terhadap reflektor berobstruksi pusat [S-5].</p>
  <h4>Poin bahasan</h4><p>Penurunan kontras di frekuensi spasial rendah-menengah; sedikit peningkatan relatif di frekuensi sangat tinggi; penurunan drastis MTF akibat aberasi sferis/defokus [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kinerja detail kontras rendah planet (misal sabuk Jupiter) sangat peka terhadap penurunan MTF pada rentang $0{,}2 f_c \text{--} 0{,}5 f_c$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membandingkan teleskop $150\ \text{mm}$ SCT ($\epsilon = 0{,}35$) dengan refraktor $120\ \text{mm}$ APO ($\epsilon = 0$), plot atau evaluasi kontras di rentang frekuensi menengah tempat detail planet dominan [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: obstruksi $\epsilon = 0{,}35$ menurunkan kontras MTF sekitar $15\%\text{--}20\%$ di frekuensi menengah dibanding apertur bebas identik, meski frekuensi potong $f_c$ tetap sama. Latihan: sebutkan dampak defokus sebesar $\lambda/2$ terhadap puncak MTF tengah (jawaban: kontras anjlok tajam di hampir seluruh frekuensi menengah) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan komputasi integral autokorelasi pupil secara manual di tingkat pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan obstruksi pusat pada Bab 10.</p>
  </details>
  <details>
  <summary><h3>D. MTF piksel sensor (aperture piksel) dan fungsi sinc</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan efek perataan spasial akibat ukuran fisik piksel persegi yang tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai MTF sensor akibat lebar bukaan aktif piksel pada frekuensi Nyquist [S-4].</p>
  <h4>Poin bahasan</h4><p>Konvolusi citra terhadap fungsi kotak piksel (pixel aperture); transformasi Fourier berupa fungsi $\text{sinc}$; nilai $\text{MTF}_{\text{piksel}}(f_N) = 2/\pi \approx 0{,}637$ untuk $100\%$ fill factor [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTF}_{\text{piksel}}(f) = \left|\frac{\sin(\pi f w_p)}{\pi f w_p}\right|$ (dengan $w_p$ lebar aktif piksel) [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi $f = f_N = 1/(2p)$ dan asumsikan $w_p = p$ ($100\%$ fill factor) untuk melihat bahwa integrasi piksel itu sendiri otomatis menurunkan kontras pada batas Nyquist menjadi $63{,}7\%$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor dengan $p = w_p = 5\ \mu\text{m}$ menghasilkan $\text{MTF}_{\text{piksel}} = 0{,}637$ pada $100\ \text{lp/mm}$, dan bernilai $0$ pada $200\ \text{lp/mm}$. Latihan: hitung $\text{MTF}_{\text{piksel}}$ pada setengah Nyquist ($50\ \text{lp/mm}$) (jawaban: $\sin(\pi/4)/(\pi/4) = 0{,}900$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek crosstalk optik dan difusi muatan antar-piksel bertetangga.</p>
  <h4>Keterkaitan</h4><p>Komponen sensor yang dikalikan ke MTF lensa pada Subbab 17.E.</p>
  </details>
  <details>
  <summary><h3>E. Perkalian kaskade MTF sistem total (lensa x sensor)</h3></summary>
  <p><strong>Catatan:</strong> Menilai kinerja akhir instrumen optik-digital dari gabungan seluruh subsistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung MTF sistem lengkap sebagai perkalian langsung MTF setiap komponen independen pada frekuensi sama [S-4].</p>
  <h4>Poin bahasan</h4><p>Prinsip kaskade $\text{MTF}_{\text{sys}}(f) = \text{MTF}_{\text{lensa}}(f) \times \text{MTF}_{\text{OLPF}}(f) \times \text{MTF}_{\text{piksel}}(f) \times \text{MTF}_{\text{gerak}}(f)$; bottleneck subsistem terlemah [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{MTF}_{\text{sys}}(f) = \prod_i \text{MTF}_i(f)$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap faktor pada frekuensi target tertentu. Perbaikan komponen yang MTF-nya sudah tinggi ($>0{,}90$) memberi dampak kecil dibanding memperbaiki komponen bottleneck ($<0{,}40$) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada $50\ \text{lp/mm}$, bila $\text{MTF}_{\text{lensa}} = 0{,}70$, $\text{MTF}_{\text{piksel}} = 0{,}90$, dan $\text{MTF}_{\text{getaran}} = 0{,}60$, maka $\text{MTF}_{\text{sys}} = 0{,}70 \times 0{,}90 \times 0{,}60 = 0{,}378$. Latihan: hitung $\text{MTF}_{\text{sys}}$ bila getaran dihilangkan ($\text{MTF}_{\text{getaran}} = 1{,}0$) (jawaban: $0{,}630$, kontras melonjak $67\%$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi perkalian tepat hanya pada sistem linear invarian ruang dengan respons fasa terkendali.</p>
  <h4>Keterkaitan</h4><p>Dasar evaluasi target uji resolusi di Bab 18.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kalibrasi, Pengujian, dan Evaluasi Kinerja Instrumen Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur standar untuk memverifikasi akurasi skala, ketajaman aktual, kerataan iluminasi, dan kolimasi instrumen di lapangan maupun laboratorium.</p>
  <details>
  <summary><h3>A. Pengujian resolusi target USAF 1951 dan ISO 12233</h3></summary>
  <p><strong>Catatan:</strong> Mengukur resolusi nyata sistem menggunakan grafik garis berstandar internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerapatan pasangan garis per milimeter (lp/mm) dari nomor Group dan Element pada target USAF 1951 [S-3].</p>
  <h4>Poin bahasan</h4><p>Struktur tiga batang horizontal/vertikal USAF 1951; identifikasi elemen terkecil teresolusi; pembedaan ketajaman pusat versus tepi; grafik slanted-edge ISO 12233 untuk ekstraksi MTF [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{lp/mm} = 2^{\text{Group} + (\text{Element} - 1)/6}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati citra di pembesaran penuh, tentukan pasangan batang terakhir yang masih terpisah jelas baik arah horizontal maupun vertikal, lalu substitusi Group dan Element ke rumus [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Group $7$, Element $6$ menghasilkan $\text{lp/mm} = 2^{7 + 5/6} = 228{,}1\ \text{lp/mm}$ (lebar satu garis $2{,}19\ \mu\text{m}$). Latihan: hitung kerapatan pasangan garis untuk Group $6$, Element $1$ (jawaban: $64{,}0\ \text{lp/mm}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan pencahayaan seragam bebas glare agar hasil tidak bias oleh eksposur berlebih.</p>
  <h4>Keterkaitan</h4><p>Verifikasi langsung prediksi teori resolusi Abbe/Rayleigh (Bab 6) dan MTF (Bab 17).</p>
  </details>
  <details>
  <summary><h3>B. Kalibrasi skala lateral menggunakan mikrometer objektif</h3></summary>
  <p><strong>Catatan:</strong> Mengubah satuan piksel citra mikroskop menjadi mikrometer yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan kalibrasi faktor skala ($\mu\text{m/piksel}$) dan memverifikasi ketidakpastiannya pada setiap kombinasi objektif-adaptor [S-3].</p>
  <h4>Poin bahasan</h4><p>Penggaris kaca mikrometer objektif ($10\ \mu\text{m}$/divisi); kalibrasi ulang bila mengganti lensa atau adaptor C-mount; deteksi distorsi tepi [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$s_{\text{cal}} = \frac{L_{\text{aktual}}\ (\mu\text{m})}{N_{\text{piksel}}}$ [S-3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil citra mikrometer objektif di fokus terbaik melintasi minimal $70\%$ lebar bidang, ukur jarak piksel antara garis skala pertama dan terakhir, lalu bagi panjang sebenarnya dengan jumlah piksel tersebut [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rentang $500\ \mu\text{m}$ menempati $1980$ piksel, memberi skala $s_{\text{cal}} = 500/1980 = 0{,}2525\ \mu\text{m/piksel}$. Latihan: hitung panjang objek selebar $340$ piksel menggunakan skala tersebut (jawaban: $85{,}9\ \mu\text{m}$) [S-3].</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi satu sumbu mengasumsikan piksel bujur sangkar; uji pula sumbu vertikal bila diperlukan metrologi presisi.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi perhitungan teoretis $M_{\text{kamera}}$ pada Bab 4 dan 16.</p>
  </details>
  <details>
  <summary><h3>C. Uji bintang (star test) dan kolimasi teleskop</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis keselarasan optik dan kualitas wavefront teleskop langsung dari citra defokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pola cincin difraksi intra-fokus dan ekstra-fokus untuk mendeteksi miscollimation, astigmatisme, dan aberasi sferis [S-5].</p>
  <h4>Poin bahasan</h4><p>Simetri bayangan lubang sekunder pada reflektor; perbandingan cincin dalam-fokus vs luar-fokus; pola elips bersilangan $90^\circ$ (astigmatisme); pengaruh arus termal tabung [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Defokus uji bintang optimal sekitar $5\text{--}10$ gelombang ($\Delta z \approx 8\lambda N^2 \cdot m_{\text{wave}}$) [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pusatkan bintang terang pada sumbu optik pada perbesaran tinggi ($1{,}5\times\text{--}2\times D_{\text{mm}}$), putar fokus sedikit ke dalam dan ke luar, lalu atur baut kolimasi hingga pola cincin konsentris [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika bayangan lubang sekunder tampak bergeser ke kanan pada citra defokus Newtonian, cermin perlu disesuaikan hingga bayangan tepat di tengah lingkaran terang. Latihan: sebutkan ciri khas visual adanya arus udara panas di dalam tabung (jawaban: pola riak bergelombang naik-turun di salah satu sisi pupil) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Uji bintang memerlukan kesetimbangan termal tabung dan atmosfer cukup tenang.</p>
  <h4>Keterkaitan</h4><p>Menjamin teleskop (Bab 9-10) mencapai batas resolusi teoretis di Bab 11.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi bias, dark frame, dan flat-fielding detektor</h3></summary>
  <p><strong>Catatan:</strong> Menghapus artefak elektronik dan ketidaksamaan iluminasi dari citra kuantitatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian akuisisi master calibration frame dan menghitung citra terkalibrasi secara tepat [S-4].</p>
  <h4>Poin bahasan</h4><p>Bias frame (eksposur terpendek tanpa cahaya); dark frame (suhu dan durasi sama); flat frame (sumber seragam pada $40\%\text{--}60\%$ FWC) untuk mengoreksi vinyet $\cos^4$ dan bayangan debu [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{\text{cal}} = \frac{(I_{\text{light}} - I_{\text{dark}})}{(I_{\text{flat}} - I_{\text{bias,flat}}) / \overline{F}}$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangi dark frame lebih dulu dari citra cahaya agar offset dan piksel panas hilang, baru bagi dengan flat frame yang telah dinormalisasi terhadap nilai tengah rata-rata ($\overline{F}$) [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: piksel tepi terkena vinyet $80\%$ (flat ternormalisasi $0{,}80$) membaca $400\ \text{ADU}$ setelah dikurangi dark. Nilai terkalibrasinya menjadi $400 / 0{,}80 = 500\ \text{ADU}$, sama dengan pusat medan. Latihan: sebutkan risiko mengambil flat frame terlalu terang hingga $98\%$ FWC (jawaban: memasuki rezim non-linear sensor sehingga koreksi vinyet meleset) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrosesan peregangan histogram estetis.</p>
  <h4>Keterkaitan</h4><p>Penerapan operasional teori vinyet (Bab 2) dan FPN/dark noise (Bab 15).</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran linearitas dan kurva photon transfer (PTC)</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi parameter aktual kamera langsung dari sepasang eksposur bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan gain konversi aktual ($K$) dan read noise ($\sigma_r$) sensor dari grafik variansi terhadap sinyal rata-rata [S-4].</p>
  <h4>Poin bahasan</h4><p>Pengambilan dua frame seragam identik per tingkat cahaya; penghapusan FPN via selisih dua frame; kemiringan kurva variansi $= 1/K$; titik potong sumbu y $= (\sigma_r / K)^2$ [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_{\text{ADU}}^2 = \frac{S_{\text{ADU}}}{K} + \left(\frac{\sigma_r}{K}\right)^2$; $\text{var}(I_1 - I_2) = 2\,\sigma_{\text{ADU}}^2$ [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $\text{var}(I_1 - I_2)/2$ terhadap rata-rata sinyal $(I_1 + I_2)/2$ dari tingkat gelap hingga mendekati saturasi. Ambil kemiringan bagian linear sebagai $1/K$ [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada dua tingkat eksposur ($S_1 = 500\ \text{ADU}$, $\sigma_1^2 = 104\ \text{ADU}^2$ dan $S_2 = 1500\ \text{ADU}$, $\sigma_2^2 = 304\ \text{ADU}^2$), kemiringan adalah $200/1000 = 0{,}20\ \text{ADU}/e^-$, sehingga $K = 5{,}0\ e^-/\text{ADU}$. Latihan: hitung read noise $\sigma_r$ dari titik potong sumbu y sebesar $4\ \text{ADU}^2$ (jawaban: $10\ e^-$) [S-4].</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada rentang linear sensor di bawah titik saturasi FWC.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi langsung spesifikasi pabrikan CCD/CMOS pada Bab 14 dan 15.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Perancangan dan Pemilihan Instrumen Optik Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh perhitungan optik, resolusi, apertur, detektor, dan pencuplikan ke dalam tiga skenario desain nyata.</p>
  <details>
  <summary><h3>A. Spesifikasi sistem mikroskopi fluoresensi pencuplikan Nyquist</h3></summary>
  <p><strong>Catatan:</strong> Merancang pasangan objektif, adaptor, dan kamera sCMOS untuk pengamatan sel beresolusi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun anggaran optik mikroskop fluoresensi lengkap mulai dari target resolusi hingga ukuran piksel dan estimasi SNR [S-2, S-3, S-4].</p>
  <h4>Poin bahasan</h4><p>Objektif `60x/1.40 Oil` pada emisi GFP $\lambda = 510\ \text{nm}$; kalkulasi resolusi lateral dan aksial; pencocokan piksel sCMOS $6{,}5\ \mu\text{m}$; anggaran foton redup [S-2, S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{Rayleigh}} = \frac{0{,}61\lambda}{\text{NA}}$; $p_{\text{obj}} = \frac{p_{\text{sensor}}}{M_{\text{kamera}}}$; $\text{SNR} = \frac{S}{\sqrt{S + \sigma_r^2}}$ [S-2, S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung $d_{\text{Rayleigh}}$ dan $d_z$; (2) hitung ukuran piksel optimal $d/2{,}3$; (3) evaluasi $M_{\text{kamera}}$ adaptor yang diperlukan; (4) verifikasi SNR pada eksposur target $100\ \text{ms}$ [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $d_{\text{Rayleigh}} = 0{,}61(510)/1{,}40 = 222\ \text{nm}$. Target Nyquist $222/2{,}3 = 96{,}5\ \text{nm/piksel}$. Kamera $6{,}5\ \mu\text{m}$ pada $M=60\times$ memberi $108\ \text{nm/piksel}$ (hampir ideal; atau pakai adaptor $1{,}2\times$ menjadi $90\ \text{nm/piksel}$). Latihan: hitung $d_z$ Abbe aksial sistem tersebut (jawaban: $520\ \text{nm}$) [S-2, S-3].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filter emisi dikroik maupun protokol pewarnaan sel biologis.</p>
  <h4>Keterkaitan</h4><p>Mensintesis materi Bab 4, 5, 6, 7, 15, dan 16.</p>
  </details>
  <details>
  <summary><h3>B. Spesifikasi rig astrofotografi nebula dan planet</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua konfigurasi teleskop berbeda untuk objek redup lebar dan planet detail tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio fokal, diameter, dan ukuran piksel kamera terbaik untuk astrofotografi langit dalam (DSO) versus planet [S-4, S-5].</p>
  <h4>Poin bahasan</h4><p>Rig DSO: refraktor APO $80\ \text{mm}$ $f/6$ ($f=480\ \text{mm}$) dengan piksel $3{,}76\ \mu\text{m}$; Rig planet: SCT $200\ \text{mm}$ + Barlow $2\times$ ($f=4000\ \text{mm}$); perbandingan skala pelat dan FOV [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$s = \frac{206{,}265 \cdot p_{\mu\text{m}}}{f_{\text{mm}}}$; $\text{FOV}_{\text{sensor}} = s \times N_{\text{piksel}}$ [S-5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi skala pelat terhadap seeing $2''$ untuk DSO dan terhadap batas difraksi Rayleigh ($138/D_{\text{mm}}$) untuk lucky imaging planet [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rig DSO memberi $s = 206{,}265(3{,}76)/480 = 1{,}62''/\text{piksel}$, yang dengan sensor $6000\times 4000$ mencakup $2{,}7^\circ \times 1{,}8^\circ$. Rig planet memberi $s = 0{,}19''/\text{piksel}$, memadai untuk menangkap batas Rayleigh $0{,}69''$ SCT $200\ \text{mm}$. Latihan: hitung rasio fokal efektif rig planet tersebut (jawaban: $f/20$) [S-5].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pelacakan equatorial mount atau guiding otomatis.</p>
  <h4>Keterkaitan</h4><p>Mensintesis materi Bab 9, 10, 11, 14, dan 16.</p>
  </details>
  <details>
  <summary><h3>C. Spesifikasi sistem visi mesin dan kamera inspeksi industri</h3></summary>
  <p><strong>Catatan:</strong> Merancang kamera telefoto/makro dan pencahayaan tetap untuk inspeksi cacat komponen di lini produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan panjang fokus lensa, jarak kerja, f-number optimal, dan sensor dari target ukuran cacat terkecil [S-3, S-6].</p>
  <h4>Poin bahasan</h4><p>Bidang pandang $50\ \text{mm}$; ukuran cacat minimum $50\ \mu\text{m}$ (butuh minimal $3$ piksel $= 16{,}7\ \mu\text{m/piksel}$); pilihan sensor $3000$ piksel lebar; kontrol DOF dan batas difraksi [S-3, S-6].</p>
  <h4>Definisi &amp; notasi</h4><p>$M = \frac{w_{\text{sensor}}}{w_{\text{FOV}}}$; $f = \frac{\text{WD}}{1 + 1/M}$ [S-6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan jumlah piksel minimal dari $\text{FOV} / (d_{\text{cacat}}/3)$; (2) hitung $M$; (3) cari $f$ dari jarak kerja WD; (4) periksa bahwa $d_{\text{Airy}} < 2 p_{\text{sensor}}$ pada f-number terpilih [S-6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor lebar $w_{\text{sensor}} = 10{,}35\ \text{mm}$ ($3000$ piksel $\times 3{,}45\ \mu\text{m}$) untuk $\text{FOV} = 50\ \text{mm}$ memberi $M = 0{,}207$. Untuk $\text{WD} = 200\ \text{mm}$, dibutuhkan $f = 200 / (1 + 1/0{,}207) = 34{,}3\ \text{mm}$ (pilih lensa standar $35\ \text{mm}$). Latihan: hitung batas difraksi $d_{\text{Airy}}$ di $f/5{,}6$ pada $\lambda = 550\ \text{nm}$ (jawaban: $7{,}5\ \mu\text{m} \approx 2{,}2$ piksel) [S-6].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan optik, bukan pemrograman algoritma pengolahan citra komputer.</p>
  <h4>Keterkaitan</h4><p>Mensintesis materi Bab 12, 13, 16, dan 17.</p>
  </details>
  <details>
  <summary><h3>D. Analisis trade-off terpadu dan matriks keputusan instrumen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off kinerja antar-arsitektur saat anggaran, ukuran, dan bobot dibatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks trade-off terukur antara resolusi, bidang pandang, kecerahan, DOF, dan sensitivitas sensor [S-2, S-4, S-5].</p>
  <h4>Poin bahasan</h4><p>Trade-off apertur besar vs portabilitas/DOF sempit; trade-off piksel kecil (detail tinggi) vs piksel besar (FWC dan SNR tinggi); biaya optik apokromat vs cermin terobstruksi [S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Angka indeks efisiensi relatif dapat dibandingkan melalui normalisasi $\text{SNR} \times \sqrt{\text{bandwidth spasial}}$ pada eksposur tetap [S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar tiga syarat wajib (must-have) aplikasi, beri bobot pada metrik sekunder (bobot, biaya, ergonomi), lalu singkirkan desain yang gagal melewati batas difraksi atau batas Nyquist [S-5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila tujuan utama adalah pengamatan visual planet di halaman kota berpolusi, refraktor akromat panjang $100\ \text{mm}\ f/10$ bebas obstruksi sering unggul dalam kemudahan pakai dibanding reflektor besar $250\ \text{mm}$ yang lambat dingin. Latihan: sebutkan alasan tidak memilih kamera ber-piksel $2\ \mu\text{m}$ untuk teleskop ber-seeing buruk $3''$ [S-5].</p>
  <h4>Batas Cakupan</h4><p>Penentuan biaya bersifat ilustratif; harga katalog instrumen komersial berubah dari waktu ke waktu.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh rangkaian parameter sistem dari Bab 1 sampai Bab 18.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi akhir sebelum produksi atau akuisisi data</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan protokol audit terstruktur untuk memverifikasi instrumen optik lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa komprehensif yang memadukan aspek geometris, difraksi, sensor, dan kalibrasi [S-2, S-4, S-5].</p>
  <h4>Poin bahasan</h4><p>Verifikasi jalur pupil & baffle; cek kebersihan & kolimasi; uji iluminasi Köhler / flat-field; konfirmasi batas Nyquist & difraksi bukaan; arsip parameter eksposur dan skala [S-2, S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus uji sistem: error skala $< 1\%$, ketidakrataan iluminasi pasca flat-field $< 2\%$, dan target USAF/bintang sesuai batas difraksi yang dihitung [S-3, S-4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji secara berurutan dari sumber cahaya, optik pembentuk citra, mekanik fokus, hingga pembacaan sensor digital agar akar masalah mudah diisolasi [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebelum sesi pengambilan data mikroskopi kuantitatif, verifikasi urutan: (1) bersihkan lensa/cek coverslip $0{,}17\ \text{mm}$; (2) atur Köhler; (3) periksa eksposur di bawah $80\%$ FWC; (4) simpan citra mikrometer objektif. Latihan: tambahkan satu langkah wajib jika memakai objektif imersi minyak (jawaban: cek tidak ada gelembung udara di pupil belakang) [S-2, S-4].</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan laser dan bahan kimia preparat mengikuti regulasi K3 laboratorium setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 39 dan membuka transisi menuju Buku 40 (Optika Fourier).</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Sumber primer, buku ajar universitas, catatan teknis pabrikan instrumen, dan dokumentasi optika terstruktur yang dirujuk oleh Brief Bab 1 sampai Bab 19.</p>
<ul>
<li><strong>[S-1]</strong> Ling, S. J., Sanny, J., & Moebs, W. (2016; pembaruan 2026). University Physics Volume 3, Bab 2.8: Microscopes and Telescopes. OpenStax, Rice University. https://openstax.org/books/university-physics-volume-3/pages/2-8-microscopes-and-telescopes</li>
<li><strong>[S-2]</strong> Leica Microsystems. Microscope Resolution: Concepts, Factors and Calculation. Science Lab. https://www.leica-microsystems.com/en/science-lab/life-science/microscope-resolution-concepts-factors-and-calculation</li>
<li><strong>[S-3]</strong> Basler AG. Microscopy Resolution Limits and Nyquist Sampling. Basler Vision Learning. https://www.baslerweb.com/en/learning/microscopy-resolution-limits/</li>
<li><strong>[S-4]</strong> Hamamatsu Photonics. Introduction to Image Sensors (CCD and CMOS: QE, FWC, Read Noise, Dynamic Range). https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/static/hc/resources/webinars/Introduction_to_image_sensors.pdf</li>
<li><strong>[S-5]</strong> Sacek, V. Amateur Telescope Optics: Telescope Resolution, Dawes Limit, Rayleigh Criterion, and Eyepiece Design. https://www.telescope-optics.net/telescope_resolution.htm</li>
<li><strong>[S-6]</strong> Nave, C. R. HyperPhysics: Microscopes, Telescopes, Camera F-Number, and Depth of Field. Georgia State University. http://hyperphysics.phy-astr.gsu.edu/hbase/geoopt/lensdet.html</li>
</ul>
</details>
