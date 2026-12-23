<h1>Poros di Angkasa: Pengantar Giroskop dan Momen Giroskopik</h1>

<p><strong>Identitas Buku:</strong> 02. TEKNIK MESIN / 01. Konstruksi dan Perancangan Mekanikal / Kinematika dan Dinamika Mesin / Buku 57</p>

<h2>Daftar Bab Buku 57</h2>

<p><strong>Batas Cakupan:</strong> Konsep giroskop kaku dan momen giroskopik; presesi tunak ortogonal maupun sudut miring serta nutasi tingkat pengantar; efek giroskopik pada kendaraan beroda dua dan empat, kapal, dan pesawat; instrumen giroskop sederhana untuk navigasi tingkat pengantar; serta beban momen giroskopik pada bantalan rotor dan implikasinya. TIDAK membahas teori navigasi inersia detail (belum dialokasikan — kandidat buku baru), giroskop serat optik/laser maupun sensor MEMS detail (belum dialokasikan — kandidat buku baru), dan stabilisasi kapal penuh (di luar 12 bidang: bidang teknik perkapalan).</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Meriam, J. L. &amp; Kraige, L. G. <em>Engineering Mechanics: Dynamics</em> (7th ed.). John Wiley &amp; Sons. (hlm. 558–560: gyroscopic motion, steady precession, gyroscopic couple).</li>
  <li><strong>[S2]</strong> Beer, F. P., Johnston, E. R., Jr., Mazurek, D. F., &amp; Self, B. <em>Vector Mechanics for Engineers: Dynamics</em> (12th ed.). McGraw-Hill. (Sec. 18.3B: steady precession of gyroscope and axisymmetrical bodies).</li>
  <li><strong>[S3]</strong> Uicker, J. J., Jr., Pennock, G. R., &amp; Shigley, J. E. <em>Theory of Machines and Mechanisms</em> (5th ed.). Oxford University Press. (ISBN 978-0-19-026448-2).</li>
  <li><strong>[S4]</strong> Rattan, S. S. <em>Theory of Machines</em> (3rd ed., 2008). Tata McGraw-Hill. (Efek kopel giroskopik pada pesawat, kapal, mobil, dan sepeda motor).</li>
  <li><strong>[S5]</strong> Goldstein, H., Poole, C. P., &amp; Safko, J. L. <em>Classical Mechanics</em> (3rd ed., 2002). Addison-Wesley. (ISBN 978-0-201-65702-9; sudut Euler, heavy symmetrical top, nutasi).</li>
  <li><strong>[S6]</strong> Greenwood, D. T. <em>Principles of Dynamics</em> (2nd ed., 1988). Prentice-Hall. (Bab 7–8: kinematika dan dinamika benda tegar, persamaan Euler, dan gerak giroskop).</li>
  <li><strong>[S7]</strong> Genta, G. <em>Dynamics of Rotating Systems</em> (2005/2007). Springer Science &amp; Business Media. (ISBN 978-0-387-20936-4 / 978-0-387-28687-7; efek giroskopik rotor dan diagram Campbell).</li>
  <li><strong>[S8]</strong> Butikov, E. I. (2006). Precession and nutation of a gyroscope. <em>European Journal of Physics</em>, 27, 1071–1081. (Presesi terinduksi torsi, nutasi bebas torsi, dan redaman menuju presesi pseudo-reguler).</li>
  <li><strong>[S9]</strong> Greenwood, D. T. <em>Classical Dynamics</em> (1997). Dover Publications. (ISBN 978-0-486-69690-4; analisis analitik gerak simetris bebas torsi dan sudut Euler).</li>
</ul>

<details>
<summary><h2>Bab 1: Anatomi Giroskop: Roda Berputar Cepat dan Gimbal Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan definisi mekanis giroskop kaku simetris sumbu, susunan gimbal dua derajat kebebasan, konvensi sumbu putar (spin), presesi, dan torsi, serta batas idealisasi tanpa gesekan.</p>

  <details>
  <summary><h3>A. Komponen Utama: Rotor, Poros, Gimbal Dalam, dan Gimbal Luar</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi kinematis setiap elemen rakitan giroskop mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi empat komponen inti giroskop gimbal dan menuliskan pasangan kinematis di antara masing-masing tautan.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur fisik rotor simetris aksial berinersia besar, poros penyangga dengan bantalan presisi, gimbal dalam (inner gimbal), gimbal luar (outer gimbal), dan rangka dasar (base frame) dengan tiga sumbu yang saling tegak lurus di satu titik pusat massa. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rangka kaku 0 (dasar), gimbal luar 1, gimbal dalam 2, rotor 3; derajat kebebasan mekanisme ruang dihitung dengan kriteria mobilitas Kutzbach-Grübler $M = 6(n-1) - 5j_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M = 6(4-1) - 5(3) = 3$ derajat kebebasan rotasi murni (sudut yaw $\psi$, pitch $\theta$, dan spin $\phi$) ketika ketiga sumbu engsel revolute berpotongan ortogonal di titik $O$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah giroskop laboratorium bermassa rotor $m = 0,80\,\text{kg}$ dengan jari-jari girasi $k = 0,045\,\text{m}$ dipasang pada tiga engsel revolute ko-titik. Hitung momen inersia aksial $I_z = m k^2 = 1,62\times 10^{-3}\,\text{kg}\cdot\text{m}^2$ dan buktikan mobilitasnya berkurang menjadi $M=2$ bila gimbal luar dikunci.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas geometri kinematis dasar giroskop gimbal kaku; belum menurunkan persamaan momen Euler maupun respon presesi akibat beban luar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi klasifikasi sumbu gerak pada subbab 1.B dan analisis gimbal terkunci pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketiga engsel revolute memiliki gesekan nol pada rakitan nyata sehingga lupa mengestimasi torsi gesek bantalan.</p>
  </details>

  <details>
  <summary><h3>B. Tiga Sumbu Ortogonal: Sumbu Spin, Presesi, dan Momen</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketiga sumbu utama dalam analisis giroskopika standar teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menetapkan triad kanan $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ untuk sumbu spin, presesi, dan sumbu aplikasi kopel pada setiap konfigurasi mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan tangan kanan untuk menentukan arah vektor kecepatan sudut spin $\boldsymbol{\omega}_s$, sumbu presesi $\boldsymbol{\Omega}_p$, dan sumbu torsi luar $\mathbf{M}$ pada bidang yang saling tegak lurus. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor kecepatan sudut rotor $\boldsymbol{\omega}_s$ (rad/s), kecepatan sudut presesi $\boldsymbol{\Omega}_p$ (rad/s), torsi eksternal $\mathbf{M}$ ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{e}_1 \times \mathbf{e}_2 = \mathbf{e}_3$; untuk presesi tunak ortogonal berlaku $\mathbf{M} = \boldsymbol{\Omega}_p \times (I_s \boldsymbol{\omega}_s)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sumbu spin rotor menunjuk ke arah $+\mathbf{i}$ (timur) dan kopel eksternal diterapkan sepanjang $+\mathbf{j}$ (utara), tentukan arah sumbu presesi $\boldsymbol{\Omega}_p$ menggunakan kaidah tangan kanan → Contoh terhitung: $I_s=0{,}01\,\text{kg}\cdot\text{m}^2$, $\boldsymbol{\omega}_s=200\mathbf{i}\,\text{rad/s}$, $\mathbf{M}=0{,}5\mathbf{j}\,\text{N}\cdot\text{m}$ → hasil: $\boldsymbol{\Omega}_p = +0{,}25\mathbf{k}\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada konfigurasi ortogonal ideal di titik awal analisis; kasus sudut miring $\theta \neq 90^\circ$ dibahas di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan subbab 1.A dengan penurunan vektor momentum sudut di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan perkalian silang $\boldsymbol{\omega}_s \times \boldsymbol{\Omega}_p$ sehingga arah momen reaksi terbalik $180^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Inersia Massa Aksial dan Transversal pada Rotor Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter inersia utama yang menentukan kekuatan efek giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momen inersia polar $I_s$ dan transversal $I_t$ untuk cakram pejal, silinder berongga, dan roda gila berpelek.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan distribusi massa terhadap sumbu putar ($I_s = I_{zz}$) dan terhadap sumbu diameter ($I_t = I_{xx} = I_{yy}$); teorema sumbu sejajar Steiner untuk rotor yang ditopang kantilever pada jarak $\ell$. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa rotor $m$ (kg), jari-jari luar $R$ (m), jari-jari dalam $r$ (m), tebal aksial $h$ (m), jarak pusat massa ke tumpuan $\ell$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cakram pejal tipis: $I_s = \frac{1}{2}mR^2$, $I_t = \frac{1}{4}mR^2$. Silinder pejal berketebalan $h$: $I_t = \frac{1}{12}m(3R^2 + h^2)$ dan terhadap pivot sejauh $\ell$: $I_{t,O} = I_t + m\ell^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan nilai $I_s$ dan $I_t$ dari roda gila baja ($\rho = 7850\,\text{kg/m}^3$) berjari-jari $R=0,12\,\text{m}$, tebal $h=0,04\,\text{m}$, terhadap cakram pejal aluminium bermassa sama tetapi jari-jari dua kali lebih besar → hasil (baja $R=0{,}12\,\text{m}, h=0{,}04\,\text{m}$): $m=14{,}21\,\text{kg}$, $I_s=0{,}1023\,\text{kg}\cdot\text{m}^2$, $I_t=0{,}0530\,\text{kg}\cdot\text{m}^2$; aluminium berjari-jari $2R$ bermassa sama memiliki $I_s$ empat kali lebih besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan material homogen isotropik dan bentuk simetri aksial sempurna tanpa produk inersia ($I_{xy}=I_{xz}=I_{yz}=0$).</p>
  <h4>Keterkaitan</h4>
  <p>Nilai $I_s$ dan $I_t$ langsung dipakai dalam persamaan Euler Bab 2–4 dan desain rotor Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus cakram tipis $I_t = \frac{1}{4}mR^2$ untuk drum tebal ($h \gt  0,5R$) sehingga galat frekuensi nutasi melampaui $15\%$.</p>
  </details>

  <details>
  <summary><h3>D. Idealisasi Benda Kaku Simetris dan Asumsi tanpa Gesekan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat berlakunya model giroskop elementer sebelum digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kelayakan asumsi kaku, simetri aksial, dan kesetimbangan statis-dinamis pada soal rekayasa nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pengabaian lenturan poros, gesekan kering di bantalan gimbal, massa gimbal dibandingkan massa rotor, serta kondisi penyetimbangan dinamis rotor agar pusat massa tepat di sumbu putar. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kekakuan poros, torsi gesek bantalan $M_f$ ($\text{N}\cdot\text{m}$), rasio massa gimbal terhadap rotor $m_g/m_r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model bebas gesekan memadai bila $M_f \ll |I_s \omega_s \Omega_p|$ dan deformasi sudut poros $\Delta\theta \ll \theta_{\text{presesi}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Giroskop meja belajar memiliki $I_s = 2,0\times 10^{-3}\,\text{kg}\cdot\text{m}^2$, $\omega_s = 300\,\text{rad/s}$, dan $\Omega_p = 1,2\,\text{rad/s}$. Evaluasi apakah torsi gesek bantalan $M_f = 0,05\,\text{N}\cdot\text{m}$ boleh diabaikan dengan ambang kriteria $M_f / M_g \lt  5\%$. → hasil: $M_g = 2,0\times 10^{-3} \cdot 300 \cdot 1,2 = 0,72\,\text{N}\cdot\text{m}$, sehingga $M_f / M_g = 0,05/0,72 \approx 6,9\% \ge 5\%$ (gesekan tidak boleh diabaikan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model elastisitas rotor lentur secara mendalam; batas tersebut diringkas pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mengawal interpretasi eksperimen laboratorium di Bab 13 dan verifikasi perhitungan tangan di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan massa gimbal pada giroskop miniatur di mana $m_g \approx m_r$ sehingga laju presesi terukur jauh lebih lambat dari prediksi ideal.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan Giroskop Dua Gimbal, Satu Gimbal, dan Tanpa Gimbal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebebasan orientasi dan fungsi mekanis tiap kelas giroskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan aplikasi giroskop bebas (free gyro), giroskop laju (rate gyro), dan giroskop kendali momen (CMG).</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik gerak tiga sumbu pada giroskop dua gimbal, keterbatasan pegas torsi pada rate gyro satu gimbal, dan mekanisme penguncian sumbu pada meja uji. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Giroskop bebas (2 gimbal, 3 DOF rotasi), giroskop laju satu gimbal dengan kekakuan pegas torsi $k_t$ ($\text{N}\cdot\text{m/rad}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi mobilitas rotasi: giroskop bebas memiliki $3$ DOF rotasi (dua gimbal); giroskop laju satu gimbal memiliki $1$ DOF rotasi keluaran tertahan pegas (sudut kecil $\cos\theta \approx 1$; bentuk eksak dan sizing dibahas di Bab 9.C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan jumlah derajat kebebasan (DOF) rotasi dari (a) giroskop bebas dua gimbal ($M=3$), (b) rate gyro satu gimbal ($M=2$ termasuk spin, $1$ sumbu ukur), dan (c) rotor tanpa gimbal pada bantalan tetap ($M=1$ hanya spin). Soal desain konstanta pegas $k_t$ dikerjakan di Bab 9.C → Contoh angka: giroskop laju satu gimbal ber-spin $H_s=0{,}15\,\text{N}\cdot\text{m}\cdot\text{s}$ pada $\Omega=0{,}5\,\text{rad/s}$ mengalami torsi pegas $M=0{,}075\,\text{N}\cdot\text{m}$ → hasil: (a) $M=3$ DOF, (b) $M=2$ DOF ($1$ sumbu ukur), (c) $M=1$ DOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas mekanika pengantar rate gyro satu gimbal; tidak masuk ke sistem kontrol elektronik tertutup atau navigasi inersia penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan instrumen navigasi sederhana pada Bab 9 dan efek penguncian gimbal pada Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rate gyro dapat mengukur sudut sikap langsung tanpa proses integrasi laju sudut terhadap waktu.</p>
  </details>

  <details>
  <summary><h3>F. Pemeriksaan Satuan SI dan Analisis Dimensi Giroskopika</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh parameter konversi putaran rpm ke rad/s dan satuan momen konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan teknik praktis (rpm, kgf·m, derajat/s) ke SI secara bebas galat sebelum substitusi rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi kecepatan putar $N$ (rpm) ke $\omega = \frac{2\pi N}{60}$ (rad/s), dimensi momentum sudut $[L] = \text{kg}\cdot\text{m}^2/\text{s} = \text{N}\cdot\text{m}\cdot\text{s}$, dan konsistensi dimensi kopel giroskopik $[M] = \text{N}\cdot\text{m}$. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 1–3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Putaran $N$ (rpm), kecepatan sudut $\omega$ (rad/s), momen inersia $I$ ($\text{kg}\cdot\text{m}^2$), kopel $M$ ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\omega = \frac{2\pi N}{60}$; pemeriksaan dimensi: $[I_s \omega_s \Omega_p] = (\text{M}\text{L}^2)(\text{T}^{-1})(\text{T}^{-1}) = \text{M}\text{L}^2\text{T}^{-2} = [M]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin kecil berputar $12.000\,\text{rpm}$ pada dudukan yang berbelok dengan laju $4,5^\circ/\text{s}$. Ubah keduanya ke rad/s dan verifikasi satuan hasil $I_s \omega_s \Omega_p$ jika $I_s = 0,08\,\text{kg}\cdot\text{m}^2$ → hasil: $\omega_s=1256{,}6\,\text{rad/s}$, $\Omega_p=0{,}0785\,\text{rad/s}$, $M_g=7{,}90\,\text{N}\cdot\text{m}$ (dimensi cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan sistem SI; tabel konversi imperial (slug·ft², lbf·ft) dirujuk secara ringkas bila membaca literatur Amerika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin ketelitian numerik seluruh bab kalkulasi mulai Bab 2 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $I_s$ langsung dengan angka rpm tanpa faktor $2\pi/60$ sehingga hasil kopel membesar hampir sepuluh kali lipat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Momentum Sudut Rotor dan Arah Vektornya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan momentum sudut benda tegar simetris, menurunkannya dalam kerangka acuan berputar, dan melatih intuisi vektor untuk membaca perubahan arah momentum sudut.</p>

  <details>
  <summary><h3>A. Definisi Momentum Sudut terhadap Pusat Massa dan Titik Pivot Tetap</h3></summary>
  <p><strong>Catatan:</strong> Membangun fondasi vektor momentum sudut sebagai besaran kunci giroskopika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan vektor momentum sudut $\mathbf{H}_O$ untuk sistem partikel dan benda tegar simetris aksial.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan kontribusi $\mathbf{r}_i \times m_i \mathbf{v}_i$ menjadi $\mathbf{H}_O = [\mathbf{I}_O]\boldsymbol{\omega}$, hubungan momentum sudut spin dengan simetri rotor, dan arti geometris garis kerja vektor $\mathbf{H}$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.1–18.3), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi relatif $\mathbf{r}$ (m), kecepatan $\mathbf{v}$ (m/s), tensor inersia $[\mathbf{I}_O]$ ($\text{kg}\cdot\text{m}^2$), momentum sudut $\mathbf{H}_O$ ($\text{N}\cdot\text{m}\cdot\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{H}_O = \int_V \mathbf{r} \times (\boldsymbol{\omega} \times \mathbf{r})\,\rho\,dV = I_{xx}\omega_x\mathbf{i} + I_{yy}\omega_y\mathbf{j} + I_{zz}\omega_z\mathbf{k}$ pada sumbu utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung besar dan arah $\mathbf{H}_G$ cakram rotor bermassa $2,5\,\text{kg}$, jari-jari $0,15\,\text{m}$, berputar $1800\,\text{rpm}$ searah jarum jam jika dilihat dari sisi $+x$ → hasil: $I_z=0{,}02812\,\text{kg}\cdot\text{m}^2$, $\omega=188{,}50\,\text{rad/s}$, $|\mathbf{H}_G|=5{,}301\,\text{N}\cdot\text{m}\cdot\text{s}$ arah $-\mathbf{i}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada sumbu utama simetri aksial; pembahasan tensor inersia umum tak-simetris berada di luar cakupan buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat langsung bagi teorema laju perubahan momentum sudut di subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap vektor $\mathbf{H}$ selalu sejajar dengan vektor $\boldsymbol{\omega}$ pada benda yang tidak simetris atau sedang berpresesi lambat.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi Momentum Sudut Dominan pada Spin Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan komponen momentum sudut akibat presesi boleh diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio $|\mathbf{H}_p| / |\mathbf{H}_s|$ untuk membenarkan aproksimasi giroskop cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\mathbf{H}_s = I_s \boldsymbol{\omega}_s$ dengan $\mathbf{H}_p = I_t \boldsymbol{\Omega}_p$; syarat giroskop cepat $\omega_s \gg \Omega_p$ yang menghasilkan vektor $\mathbf{H} \approx \mathbf{H}_s$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.1–18.3), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio laju spin-presesi $\lambda = \omega_s / \Omega_p$, rasio inersia $\kappa = I_t / I_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{H} = I_s \omega_s \mathbf{e}_s + I_t \Omega_p \mathbf{e}_p \implies \tan\alpha = \frac{I_t \Omega_p}{I_s \omega_s} = \frac{\kappa}{\lambda}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor memiliki $I_s = 0,04\,\text{kg}\cdot\text{m}^2$, $I_t = 0,025\,\text{kg}\cdot\text{m}^2$, $\omega_s = 250\,\text{rad/s}$, dan $\Omega_p = 5\,\text{rad/s}$. Hitung sudut deviasi $\alpha$ antara $\mathbf{H}$ dan sumbu spin → hasil: $\tan\alpha=0{,}0125 \implies \alpha=0{,}72^\circ$ (aproksimasi giroskop cepat valid).</p>
  <h4>Batas Cakupan</h4>
  <p>Menandai batas keabsahan aproksimasi giroskop elementer; koreksi eksak presesi tunak dibahas pada Bab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyaring validitas rumus praktis $M = I_s \omega_s \Omega_p$ pada kasus kendaraan dan pesawat di Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aproksimasi $\mathbf{H} \approx I_s \boldsymbol{\omega}_s$ pada gasing lambat dengan $\omega_s \approx \Omega_p$ sehingga galat sudut $\alpha$ menjadi besar.</p>
  </details>

  <details>
  <summary><h3>C. Teorema Momen-Momentum Sudut dalam Kerangka Inersial dan Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan transportasi vektor yang melahirkan suku kopel giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan operator turunan waktu relatif untuk menurunkan $\mathbf{M}_O = (\dot{\mathbf{H}}_O)_{\text{rel}} + \boldsymbol{\Omega} \times \mathbf{H}_O$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan turunan vektor dalam kerangka inersial $(XYZ)$ dan kerangka berputar $(xyz)$ yang menempel pada gimbal; interpretasi fisis suku $\boldsymbol{\Omega} \times \mathbf{H}$ sebagai perubahan arah vektor momentum sudut. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.1–18.3), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut kerangka acuan gimbal $\boldsymbol{\Omega}$ (rad/s), turunan relatif $(\dot{\mathbf{H}})_{\text{rel}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{M}_O = \left(\frac{d\mathbf{H}_O}{dt}\right)_{XYZ} = \left(\frac{d\mathbf{H}_O}{dt}\right)_{xyz} + \boldsymbol{\Omega} \times \mathbf{H}_O$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika besar $H_O = 12\,\text{N}\cdot\text{m}\cdot\text{s}$ konstan dan sumbu gimbal berputar dengan $\boldsymbol{\Omega} = 2\mathbf{k}\,\text{rad/s}$ saat $\mathbf{H}_O = 12\mathbf{i}$, hitung $\mathbf{M}_O$ yang wajib bekerja pada rotor → hasil: $\mathbf{M}_O = (2\mathbf{k})\times(12\mathbf{i}) = 24\mathbf{j}\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Lagrange secara formal; fokus pada pendekatan vektor Newtonian-Eulerian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti penurunan rumus presesi tunak Bab 3 dan momen reaksi bantalan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku $\boldsymbol{\Omega} \times \mathbf{H}_O$ ketika sumbu rotor hanya berubah arah namun besar $\omega_s$ tetap.</p>
  </details>

  <details>
  <summary><h3>D. Analogi Gaya Sentripetal dan Perubahan Arah Vektor Momentum Sudut</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi fisik mengapa dorongan pada poros justru menggeser sumbu ke samping.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan fenomena presesi secara kualitatif dengan diagram vektor $\Delta\mathbf{H} = \mathbf{M}\,\Delta t$ sejajar dengan $\mathbf{a}_n = \mathbf{v}\times\boldsymbol{\Omega}$.</p>
  <h4>Poin bahasan</h4>
  <p>Kesejajaran antara gerak melingkar partikel ($\mathbf{F} = \boldsymbol{\Omega}\times m\mathbf{v}$) dan gerak presesi giroskop ($\mathbf{M} = \boldsymbol{\Omega}\times \mathbf{H}$), termasuk diagram selisih vektor $\mathbf{H}(t+\Delta t) - \mathbf{H}(t)$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.1–18.3), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih momentum sudut $\Delta\mathbf{H}$, selang waktu kecil $\Delta t$, vektor momen impuls $\mathbf{M}\,\Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta\mathbf{H} = \mathbf{M}\,\Delta t$; besar perubahan sudut arah vektor $\Delta\psi = \frac{|\Delta\mathbf{H}|}{|\mathbf{H}|} = \frac{M\,\Delta t}{H}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lukis diagram segitiga vektor untuk roda sepeda berputar dengan $H = 4,0\,\text{N}\cdot\text{m}\cdot\text{s}$ yang diberi torsi gravitasi $M = 2,0\,\text{N}\cdot\text{m}$ selama $\Delta t = 0,05\,\text{s}$, lalu tentukan pergeseran sudut $\Delta\psi$ → hasil: $|\Delta\mathbf{H}| = 2{,}0\times 0{,}05 = 0{,}10\,\text{N}\cdot\text{m}\cdot\text{s}$, $\Delta\psi = 0{,}025\,\text{rad}$ ($1{,}43^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi bersifat kualitatif-kinematis untuk selang $\Delta t$ kecil; gerak awal yang disertai getaran nutasi dianalisis di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah pembaca memahami respons belok kendaraan roda dua di Bab 6 dan meja giroskop di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap vektor $\Delta\mathbf{H}$ mendorong sumbu rotor ke arah gaya gravitasi secara langsung, bukan ke arah vektor momen $\mathbf{r} \times \mathbf{F}$.</p>
  </details>

  <details>
  <summary><h3>E. Hukum Kekekalan Momentum Sudut pada Sistem Giroskop Terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus ketika jumlah momen luar terhadap pivot sama dengan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $\mathbf{H}_O = \text{konstan}$ untuk memprediksi orientasi poros giroskop bebas dalam ruang.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat kekakuan ruang (rigidity in space) ketika $\sum \mathbf{M}_O = \mathbf{0}$, demonstrasi dua gimbal ideal yang mengisolasi rotor dari gerak rangka dasar, serta implikasi apabila ada torsi gangguan kecil. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.1–18.3), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju perubahan momentum sudut total $\dot{\mathbf{H}}_O = \mathbf{0}$, simpangan hanyut (drift rate) $\dot{\psi}_d$ akibat torsi residual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{M}_O = \mathbf{0} \implies \mathbf{H}_O(t) = \mathbf{H}_O(0)$; bila ada torsi gangguan kecil $M_d$, laju hanyut sebesar $\Omega_d = \frac{M_d}{H_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung laju hanyut sudut (dalam derajat/jam) suatu giroskop bebas dengan $H_s = 1,8\,\text{N}\cdot\text{m}\cdot\text{s}$ yang mengalami torsi gesek residual $M_d = 5\times 10^{-5}\,\text{N}\cdot\text{m}$ → hasil: $\Omega_d = 2{,}78\times 10^{-5}\,\text{rad/s} \approx 5{,}73^\circ/\text{jam}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi hanyut berbasis giroskop laser/serat optik atau filter Kalman navigasi inersia.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke kompas/penunjuk arah sederhana pada Bab 9 dan presesi bebas pada Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka giroskop bebas akan kebal dari rotasi Bumi; kenyataannya sumbu tetap menunjuk ke bintang tetap sehingga tampak berputar relatif terhadap kerangka lokal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Presesi Giroskop akibat Momen Luar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah presesi tunak (steady precession) untuk kasus ortogonal maupun sudut miring sembarang, lengkap dengan dua akar kuadratik laju presesi dan syarat eksistensinya.</p>

  <details>
  <summary><h3>A. Persamaan Dasar Presesi Tunak Ortogonal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan besar torsi luar, inersia rotor, kecepatan spin, dan kecepatan presesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung salah satu dari empat variabel ($M, I_s, \omega_s, \Omega_p$) pada presesi tunak horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan $M = I_s \omega_s \Omega_p$ dari teorema transportasi, analisis ketergantungan terbalik $\Omega_p \propto 1/\omega_s$ (makin cepat rotor berputar, makin lambat presesinya). Rujukan inti: [S1] (Sec. 7/11, hlm. 558–560), [S2] (Sec. 18.3B), [S5] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi eksternal $M$ ($\text{N}\cdot\text{m}$), inersia spin $I_s$, spin $\omega_s$, presesi $\Omega_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M = I_s \omega_s \Omega_p \implies \Omega_p = \frac{M}{I_s \omega_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Giroskop meja bermassa $m = 1,2\,\text{kg}$, jarak pusat massa ke pivot $\ell = 0,09\,\text{m}$, $I_s = 3,5\times 10^{-3}\,\text{kg}\cdot\text{m}^2$, berputar $3000\,\text{rpm}$. Tentukan laju presesi horizontal $\Omega_p$ dalam rad/s dan rpm → hasil: $M=1{,}059\,\text{N}\cdot\text{m}$, $\omega_s=314{,}16\,\text{rad/s}$, $\Omega_p=0{,}964\,\text{rad/s}$ ($9{,}20\,\text{rpm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sudut kemiringan $\theta = 90^\circ$ (poros horizontal) dan kondisi $\omega_s \gg \Omega_p$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rumus kerja utama untuk perhitungan latihan Bab 14 dan evaluasi torsi bantalan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaikkan kecepatan spin akan mempercepat laju presesi, padahal justru memperkecilnya.</p>
  </details>

  <details>
  <summary><h3>B. Presesi Tunak pada Sudut Miring Sembarang θ</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus presesi ke gasing dan giroskop yang miring terhadap sumbu vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun komponen momen berat dan vektor kecepatan sudut total pada sudut nutasi konstan $\theta \neq 90^\circ$.</p>
  <h4>Poin bahasan</h4>
  <p>Uraian kecepatan sudut presesi $\boldsymbol{\Omega}_p$ terhadap sumbu spin dan sumbu transversal, kesetimbangan momen gravitasi $M = mg\ell\sin\theta$, serta syarat munculnya faktor $\cos\theta$. Rujukan inti: [S1] (Sec. 7/11, hlm. 558–560), [S2] (Sec. 18.3B), [S5] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kemiringan sumbu spin terhadap vertikal $\theta$ (rad atau derajat), lengan gravitasi $\ell$ (m), laju spin relatif $\dot{\phi}$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$mg\ell = \left(I_s \omega_s - I_t \Omega_p \cos\theta\right)\Omega_p$, dengan $\omega_s = \dot{\phi} + \Omega_p \cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turunkan kembali rumus presesi ortogonal dari persamaan lengkap dengan mensubstitusikan $\theta = 90^\circ$, lalu cek apakah faktor $\sin\theta$ saling meniadakan untuk $\theta \in (0, \pi)$ → Contoh angka: $I_s\omega_s=1{,}0\,\text{N}\cdot\text{m}\cdot\text{s}$, $mg\ell=0{,}5\,\text{N}\cdot\text{m}$ pada $\theta=90^\circ$ → hasil: $\Omega_p=0{,}5\,\text{rad/s}$; faktor $\sin\theta$ saling meniadakan selama $0^\circ \lt \theta \lt 180^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan tidak ada gesekan di ujung pivot dan sudut $\theta$ konstan ($\dot{\theta}=\ddot{\theta}=0$).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantarkan pembaca pada analisis akar kuadratik presesi lambat dan cepat pada subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempertahankan faktor $\sin\theta$ hanya di satu sisi persamaan sehingga laju presesi tampak berubah menjadi nol saat mendekati vertikal.</p>
  </details>

  <details>
  <summary><h3>C. Kaidah Tangan Kanan untuk Memprediksi Arah Presesi</h3></summary>
  <p><strong>Catatan:</strong> Melatih prosedur visual cepat tanpa terjebak kebingungan tanda aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi arah belok sumbu rotor (kiri/kanan atau naik/turun) dengan metode dua vektor dan metode 'menuju torsi'.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan 'ujung vektor $\mathbf{H}$ mengejar ujung vektor momen $\mathbf{M}$', tabel empat kombinasi arah putar spin terhadap posisi pusat massa di depan atau belakang pivot. Rujukan inti: [S1] (Sec. 7/11, hlm. 558–560), [S2] (Sec. 18.3B), [S5] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda vektor $\mathbf{H}$ dan $\mathbf{M}$ terhadap sistem sumbu global $(X, Y, Z)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{d\mathbf{H}}{dt} = \mathbf{M} \implies$ arah gerak ujung $\mathbf{H}$ searah dengan $\mathbf{M}$ lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor di ujung kiri poros horizontal berputar berlawanan arah jarum jam bila dilihat dari sisi kanan. Tentukan apakah ujung poros berpresesi mendekati atau menjauhi pengamat akibat gaya berat → Contoh angka: $H_s=1{,}5\,\text{N}\cdot\text{m}\cdot\text{s}$ arah $+\mathbf{j}$, torsi berat $M=0{,}6\,\text{N}\cdot\text{m}$ arah $+\mathbf{k}$ → hasil: $\boldsymbol{\Omega}_p = +0{,}4\mathbf{i}\,\text{rad/s}$ (karena $\mathbf{i}\times\mathbf{j}=+\mathbf{k}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi presesi tunak murni; bila poros dipaksa berputar berlawanan arah presesi alami, gaya reaksi muncul di bantalan (lihat Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai berulang dalam studi belokan sepeda motor (Bab 6), haluan kapal (Bab 7), dan manuver pesawat (Bab 8).</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan arah $\mathbf{M} = \mathbf{r} \times \mathbf{W}$ dengan $\mathbf{r}$ diambil dari pusat massa ke pivot, bukan dari pivot ke pusat massa.</p>
  </details>

  <details>
  <summary><h3>D. Akar Presesi Lambat dan Presesi Cepat</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap dua solusi matematis yang mungkin muncul dari persamaan kuadratik presesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dua nilai $\Omega_p$ (lambat dan cepat) serta mengidentifikasi nilai ambang spin minimum $\omega_{s,\min}$.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan kuadrat $I_t\cos\theta\,\Omega_p^2 - I_s\omega_s\,\Omega_p + mg\ell = 0$, makna fisis diskriminan non-negatif untuk kestabilan presesi tunak, dan pendekatan ekspansi binomial untuk akar lambat. Rujukan inti: [S1] (Sec. 7/11, hlm. 558–560), [S2] (Sec. 18.3B), [S5] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diskriminan $\Delta = (I_s\omega_s)^2 - 4 I_t mg\ell \cos\theta$, laju presesi lambat $\Omega_{p1}$ dan cepat $\Omega_{p2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berlaku untuk $0^\circ \le \theta \lt 90^\circ$ ($\cos\theta \gt 0$): $\Omega_{p1,2} = \frac{I_s\omega_s \pm \sqrt{(I_s\omega_s)^2 - 4 I_t mg\ell \cos\theta}}{2 I_t \cos\theta}$; syarat nyata: $\omega_s \ge \frac{2}{I_s}\sqrt{I_t mg\ell \cos\theta}$. Untuk $\theta \gt 90^\circ$ ($\cos\theta \lt 0$), diskriminan selalu positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gasing simetris dengan $I_s = 4\times 10^{-4}\,\text{kg}\cdot\text{m}^2$, $I_t = 3\times 10^{-4}\,\text{kg}\cdot\text{m}^2$, $m=0,2\,\text{kg}$, $\ell=0,04\,\text{m}$, $\theta=30^\circ$, $\omega_s=200\,\text{rad/s}$. Hitung $\Omega_{p1}$ dan $\Omega_{p2}$, lalu bandingkan $\Omega_{p1}$ dengan rumus aproksimasi $mg\ell/(I_s\omega_s)$ → hasil: $\Delta=0{,}00632$, $\Omega_{p1} \approx 0{,}984\,\text{rad/s}$ vs aproksimasi $0{,}981\,\text{rad/s}$, $\Omega_{p2} \approx 306{,}94\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Presesi cepat biasanya membutuhkan impuls awal besar dan sulit muncul secara spontan pada pelepasan dari diam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung ke dinamika nutasi pada Bab 4 dan kasus presesi tanpa torsi di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $\Omega_p = mg\ell/(I_s\omega_s)$ pada gasing yang spin-nya di bawah $\omega_{s,\min}$ di mana presesi tunak sebenarnya mustahil terjadi.</p>
  </details>

  <details>
  <summary><h3>E. Dampak Perubahan Arah Kopel dan Torsi Gangguan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana beban sesaat atau torsi gesek menggeser lintasan presesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi apakah poros giroskop akan naik atau turun saat presesi dipercepat atau diperlambat oleh gesekan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip 'melawan percepatan' (hurry the precession, it rises): mempercepat presesi menambah komponen torsi vertikal ke atas; gesekan pada engsel vertikal memperlambat presesi sehingga poros perlahan turun. Rujukan inti: [S1] (Sec. 7/11, hlm. 558–560), [S2] (Sec. 18.3B), [S5] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi gangguan vertikal $M_z$, perubahan energi potensial gravitasi $mg\ell\Delta(\cos\theta)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila gesekan menahan presesi ($\Omega_p \lt  \Omega_{p,\text{ideal}}$), selisih torsi $I_s\omega_s(\Omega_{p,\text{ideal}}-\Omega_p)$ menarik sumbu spin ke bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan secara kuantitatif mengapa ujung gasing mainan semakin merunduk ($\theta$ membesar) saat laju spin berkurang karena gesekan udara dan tumpuan → Contoh angka: $H_s=0{,}8\,\text{N}\cdot\text{m}\cdot\text{s}$, $\Omega_{p,\text{ideal}}=1{,}0\,\text{rad/s}$, gesekan menurunkan ke $0{,}7\,\text{rad/s}$ → hasil: selisih torsi $0{,}24\,\text{N}\cdot\text{m}$ menarik sumbu spin turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis disipasi dibatasi pada pendekatan kuasi-tunak tanpa integrasi numerik jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan perilaku meja giroskop laboratorium pada Bab 13 dan gejala transien Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gesekan di sumbu vertikal hanya memperlambat putaran horizontal tanpa memengaruhi ketinggian sudut poros rotor.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Nutasi Tingkat Pengantar sebagai Osilasi Kecil Sumbu Giroskop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan osilasi sudut miring θ (nutasi) sebagai gerak harmonik kecil di sekitar presesi tunak, membedakan bentuk lintasan ujung poros (kuspa, lup, gelombang sinus), dan menunjukkan peran redaman.</p>

  <details>
  <summary><h3>A. Asal Fisik Nutasi ketika Giroskop Dilepas dari Kondisi Diam</h3></summary>
  <p><strong>Catatan:</strong> Mengapa poros giroskop turun sedikit dahulu sebelum mulai berpresesi mendatar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan urutan energi potensial gravitasi menjadi energi kinetik presesi dan spin saat giroskop dilepas tanpa kecepatan awal presesi.</p>
  <h4>Poin bahasan</h4>
  <p>Pada $t=0$ kecepatan presesi $\dot{\psi}=0$, sehingga gravitasi tidak langsung diimbangi kopel giroskopik; poros jatuh turun, momentum sudut presesi terbentuk, dan kopel giroskopik kemudian menarik poros naik kembali. Rujukan inti: [S5] (Bab 5, heavy symmetrical top), [S6] (Bab 8), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut awal $\theta_0$, sudut jatuh maksimum $\theta_{\max}$, energi mekanik total $E = T + V$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$E = \frac{1}{2}I_t(\dot{\theta}^2 + \dot{\psi}^2\sin^2\theta) + \frac{1}{2}I_s\omega_s^2 + mg\ell\cos\theta = \text{konstan}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pelepasan dari diam ($\dot{\theta}=0, \dot{\psi}=0$) pada $\theta_0=90^\circ$, tunjukkan mengapa poros wajib turun ke $\theta \gt  90^\circ$ agar $\Delta V = mg\ell\cos\theta \lt  0$ berubah menjadi energi kinetik $\frac{1}{2}I_t\dot{\psi}^2$ → Contoh angka: $m=0{,}5\,\text{kg}, \ell=0{,}06\,\text{m}$, pada $\theta=95^\circ$ → hasil: $\Delta V = -0{,}0256\,\text{J}$ berubah menjadi energi kinetik rotasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan hukum kekekalan energi mekanik untuk sistem bebas gesekan; tidak memecahkan fungsi eliptik Jacobi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 yang hanya meninjau $\dot{\theta}=0$ dan menyiapkan subbab 4.B mengenai frekuensi nutasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira giroskop dapat meluncur lurus mendatar seketika tanpa sedikit pun turun saat dilepaskan dari diam.</p>
  </details>

  <details>
  <summary><h3>B. Frekuensi Sudut Nutasi pada Pendekatan Spin Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat getaran anggukan poros berlangsung dibandingkan laju presesinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi sudut nutasi $\omega_n$ dan periode getarannya untuk rotor simetris cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Linearisasi persamaan Euler di sekitar presesi tunak; perbandingan skala frekuensi $\omega_n \gg \Omega_p$ yang menjelaskan mengapa nutasi sering tampak sebagai getaran halus (shivering) berfrekuensi tinggi. Rujukan inti: [S5] (Bab 5, heavy symmetrical top), [S6] (Bab 8), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi sudut nutasi $\omega_n$ (rad/s), periode nutasi $T_n = 2\pi/\omega_n$ (s), rasio $\omega_n / \Omega_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\omega_n \approx \frac{I_s \omega_s}{I_t}$; periode $T_n \approx \frac{2\pi I_t}{I_s \omega_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah giroskop memiliki $I_s = 0,012\,\text{kg}\cdot\text{m}^2$, $I_t = 0,008\,\text{kg}\cdot\text{m}^2$, dan berputar $3600\,\text{rpm}$. Hitung frekuensi nutasi dalam Hz dan bandingkan dengan laju presesi bila $M = 1,5\,\text{N}\cdot\text{m}$ → hasil: $\omega_n \approx 565{,}5\,\text{rad/s}$ ($90{,}0\,\text{Hz}$), $\Omega_p = 0{,}332\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus $\omega_n \approx I_s\omega_s/I_t$ valid untuk giroskop cepat; pada spin rendah berlaku koreksi akar dari persamaan karakteristik terkopel.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menganalisis redaman nutasi di subbab 4.D dan membedakannya dari getaran poros lentur di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $I_s$ dan $I_t$ dalam rumus $\omega_n$ sehingga frekuensi terhitung terbalik untuk rotor cakram tipis ($I_s = 2I_t$).</p>
  </details>

  <details>
  <summary><h3>C. Tiga Pola Lintasan Ujung Poros pada Bola Satuan</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jejak visual ujung sumbu spin menurut kondisi awal kecepatan presesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengklasifikasikan lintasan ujung poros sebagai kurva kuspa (cusps), simpul (loops), atau gelombang sinus (sinusoid).</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh kecepatan presesi awal $\dot{\psi}_0$ terhadap tanda $\dot{\psi}$ pada puncak lintasan: $\dot{\psi}_0 = 0$ menghasilkan kuspa lancip, $\dot{\psi}_0 \lt  0$ (didorong melawan arah alami) menghasilkan simpul, dan $\dot{\psi}_0 \gt  0$ menghasilkan gelombang halus. Rujukan inti: [S5] (Bab 5, heavy symmetrical top), [S6] (Bab 8), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut awal presesi $\dot{\psi}_0$, momentum sudut kanonik sumbu vertikal $p_\psi = I_t\dot{\psi}\sin^2\theta + I_s\omega_s\cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $p_\psi = \text{konstan}$, diperoleh $\dot{\psi}(\theta) = \frac{p_\psi - I_s\omega_s\cos\theta}{I_t\sin^2\theta}$; perubahan tanda $\dot{\psi}$ menentukan terbentuknya simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sketsa tiga pola lintasan $(\psi, \theta)$ pada bola satuan untuk kasus $\dot{\psi}_0 = 0$, $\dot{\psi}_0 = +0,5\,\Omega_p$, dan $\dot{\psi}_0 = -0,5\,\Omega_p$, serta tandai titik balik $\dot{\theta}=0$ → Contoh angka: $H_s=0{,}5\,\text{N}\cdot\text{m}\cdot\text{s}$, $\Omega_p=1{,}0\,\text{rad/s}$ → hasil: $\dot{\psi}_0=0$ (kuspa), $\dot{\psi}_0=+0{,}5$ (sinusoid), $\dot{\psi}_0=-0{,}5$ (simpul/loop).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi fisis dan kinematis kurva; pembuktian eksak polinomial kubik $f(u)$ merujuk ke Goldstein tanpa diturunkan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu interpretasi rekaman video gerak lambat pada meja giroskop laboratorium di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua giroskop yang berpresesi pasti memiliki gerak anggukan simpul yang sama terlepas dari cara pelepasan awalnya.</p>
  </details>

  <details>
  <summary><h3>D. Amplitudo Nutasi dan Efek Redaman Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa getaran nutasi cepat menghilang dan menyisakan presesi tunak halus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengestimasi besar amplitudo penurunan sudut $\Delta\theta$ serta waktu peluruhan getaran akibat gesekan.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan amplitudo maksimum nutasi dengan kuadrat kebalikan spin ($\Delta\theta \propto 1/\omega_s^2$), peran gesekan bantalan gimbal dalam menyerap energi osilasi $\dot{\theta}$ sehingga gerak berubah menjadi pseudo-regular precession. Rujukan inti: [S5] (Bab 5, heavy symmetrical top), [S6] (Bab 8), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo sudut $\Delta\theta$ (rad), konstanta peluruhan redaman $\zeta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pelepasan dari diam pada $\theta_0 = 90^\circ$: $\Delta\theta \approx \frac{2 I_t mg\ell}{(I_s\omega_s)^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\Delta\theta$ (dalam derajat) jika rotor bermassa $1\,\text{kg}$, $\ell = 0,08\,\text{m}$, $I_s = 3\times 10^{-3}\,\text{kg}\cdot\text{m}^2$, $I_t = 2\times 10^{-3}\,\text{kg}\cdot\text{m}^2$ dilepas dari diam pada $\omega_s = 100\,\text{rad/s}$ lalu ulangi pada $\omega_s = 400\,\text{rad/s}$ → hasil: $\omega_s=100 \implies \Delta\theta \approx 2{,}00^\circ$; $\omega_s=400 \implies \Delta\theta \approx 0{,}12^\circ$ (turun $1/16\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan pendekatan amplitudo kecil $\sin\Delta\theta \approx \Delta\theta$ tanpa memodelkan gesekan Coulomb non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan analisis teoritis ke keterbatasan pengamatan eksperimen pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan kuadrat pada $\omega_s$ dalam rumus $\Delta\theta$, padahal menggandakan spin mengecilkan amplitudo nutasi menjadi seperempatnya.</p>
  </details>

  <details>
  <summary><h3>E. Nutasi vs Getaran Mekanis Poros dan Presesi Bebas</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah diagnosis antara nutasi benda kaku dan resonansi struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan nutasi giroskop kaku akibat torsi gravitasi, presesi bebas benda simetris (Bab 16), dan getaran lentur poros.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel pembeda sumber gaya pemulih (kopel giroskopik vs kekakuan lentur poros $EI$), ketergantungan frekuensi terhadap putaran spin, serta dampaknya pada umur bantalan. Rujukan inti: [S5] (Bab 5, heavy symmetrical top), [S6] (Bab 8), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi nutasi $\omega_n$, frekuensi pribadi lentur poros $\omega_{cr}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nutasi kaku: $\omega_n \propto \omega_s$ (tumbuh linier terhadap spin); getaran lentur statis tidak bergantung pada $\omega_s$ kecuali terkoreksi efek giroskopik (lihat Bab 12).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor diuji pada dua kecepatan $1500\,\text{rpm}$ dan $3000\,\text{rpm}$. Jika frekuensi puncak spektrum berubah dari $38\,\text{Hz}$ ke $76\,\text{Hz}$, identifikasikan apakah puncak tersebut berasal dari nutasi kaku atau resonansi struktur → hasil: frekuensi naik $2\times$ saat putaran naik $2\times$ ($38\to 76\,\text{Hz}$), ciri khas **nutasi benda kaku** ($\omega_n \propto \omega_s$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; analisis diagram Campbell untuk rotor lentur dibatasi pada pengantar di Bab 12 dan Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan batas pembedaan sebelum masuk ke dinamika kopel paksa Bab 5 dan getaran rotor Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap goyangan poros berputar sebagai nutasi tanpa memeriksa apakah frekuensi tersebut proporsional dengan $\omega_s$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Momen Giroskopik pada Poros yang Dipaksa Berbelok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik sudut pandang dari 'torsi menghasilkan presesi' menjadi 'presesi paksa menghasilkan momen reaksi giroskopik' yang membebani poros, rumah bantalan, dan rangka mesin.</p>

  <details>
  <summary><h3>A. Kopel Giroskopik Aktif versus Kopel Giroskopik Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan torsi yang diberikan pada rotor dengan torsi balasan rotor pada penyangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar diagram benda bebas (FBD) terpisah untuk rotor dan rangka bantalan dengan arah kopel yang saling berlawanan sesuai hukum III Newton.</p>
  <h4>Poin bahasan</h4>
  <p>Kopel aktif $\mathbf{M}_a = \boldsymbol{\Omega}_p \times \mathbf{H}_s$ yang diberikan bantalan ke poros, dan kopel reaktif $\mathbf{M}_r = -\mathbf{M}_a$ yang dirasakan oleh struktur dudukan, sasis, atau lambung kendaraan. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kopel aktif $\mathbf{M}_a$ ($\text{N}\cdot\text{m}$), kopel reaktif $\mathbf{M}_r = -\mathbf{M}_a$ ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{M}_a = \boldsymbol{\Omega}_p \times (I_s \boldsymbol{\omega}_s), \qquad \mathbf{M}_r = -\boldsymbol{\Omega}_p \times (I_s \boldsymbol{\omega}_s)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Poros motor listrik berputar $1800\,\text{rpm}$ pada meja putar yang dipaksa berbelok $0,4\,\text{rad/s}$ dengan $I_s = 0,6\,\text{kg}\cdot\text{m}^2$. Gambarkan arah $\mathbf{M}_a$ pada poros dan $\mathbf{M}_r$ pada baut dudukan motor → hasil: $M_a = M_r = 45{,}24\,\text{N}\cdot\text{m}$ ($\mathbf{M}_r = -\mathbf{M}_a$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan poros kaku sempurna sehingga seluruh kopel diteruskan utuh ke kedua bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Prinsip ini menjadi kunci seluruh aplikasi praktis Bab 6 (kendaraan), Bab 7 (kapal), Bab 8 (pesawat), dan Bab 10 (bantalan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kopel reaksi pada badan pesawat atau kapal dengan arah yang sama seperti kopel aktif sehingga prediksi naik-turun hidung terbalik.</p>
  </details>

  <details>
  <summary><h3>B. Konversi Kopel Momen menjadi Gaya Reaksi Bantalan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya radial tambahan akibat presesi paksa pada sepasang bantalan berjarak L.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tambahan gaya radial $F_g = M_g / L$ sebagai gaya kopel murni sebelum digabung dengan berat statis di Bab 10.A.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan gaya kopel pada bantalan A dan B terpisah jarak bentang $L$, distribusi momen lentur tambahan di sepanjang poros, dan perbedaan beban antara bantalan sisi luar dan dalam. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antar-bantalan $L$ (m), gaya giroskopik bantalan $F_g$ (N), beban berat rotor $W = mg$ (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_g = \frac{M_g}{L} = \frac{I_s \omega_s \Omega_p}{L}$ (murni gaya kopel giroskopik; superposisi dengan beban berat $W/2$ dibahas di Bab 10.A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rotor generator portabel bermassa $40\,\text{kg}$ ($I_s = 1,2\,\text{kg}\cdot\text{m}^2$) ditopang dua bantalan berjarak $L = 0,50\,\text{m}$ dan berputar $3000\,\text{rpm}$. Hitung gaya total tiap bantalan jika rangka berbelok $0,8\,\text{rad/s}$ pada bidang horizontal → hasil: $M_g=301{,}6\,\text{N}\cdot\text{m}$, $F_g = M_g/0{,}50 = 603{,}2\,\text{N}$ (gaya kopel murni).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada dua tumpuan sederhana (simply supported); poros multi-bantalan statis tak tentu berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pendahuluan langsung untuk analisis tegangan poros dan umur bantalan di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $F_g$ langsung ke gaya aksial bantalan padahal arahnya murni radial tegak lurus poros.</p>
  </details>

  <details>
  <summary><h3>C. Metode Prosedur Vektorial Tiga Langkah untuk Presesi Paksa</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan algoritma sistematis agar insinyur tidak bingung saat menganalisis mesin kompleks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan urutan tiga langkah: (1) tetapkan $\mathbf{H}_s$, (2) tentukan $\boldsymbol{\Omega}_p$, (3) hitung $\mathbf{M}_r = -\boldsymbol{\Omega}_p \times \mathbf{H}_s$.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa konsistensi sistem koordinat lokal bodi, pemilihan arah pandang pengamat (dari belakang/depan/atas), dan verifikasi ortogonalitas hasil perkalian silang. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks determinan perkalian silang $3\times 3$ pada basis $(\mathbf{i}, \mathbf{j}, \mathbf{k})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{M}_r = - \begin{vmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ \Omega_{px} & \Omega_{py} & \Omega_{pz} \\ H_{sx} & H_{sy} & H_{sz} \end{vmatrix}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selesaikan contoh rotor yang berputar miring $30^\circ$ terhadap sumbu $+x$ di bidang $xz$ sementara seluruh dudukan diputar mengelilingi sumbu $+z$ dengan laju $\Omega_p = 2\,\text{rad/s}$ menggunakan determinan $3\times 3$ → Contoh angka: $H_s=10\,\text{N}\cdot\text{m}\cdot\text{s}$ miring $30^\circ$, $\boldsymbol{\Omega}_p=(0,0,2)\,\text{rad/s}$ → hasil: $\mathbf{M}_r = -17{,}32\mathbf{j}\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus presesi berubah terhadap waktu ($\dot{\boldsymbol{\Omega}}_p \neq 0$) kecuali dibahas di subbab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersingkat pengerjaan kasus 3D pada kapal (Bab 7) dan rotor helikopter (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis urutan baris determinan terbalik sehingga tanda ketiga komponen momen berubah negatif.</p>
  </details>

  <details>
  <summary><h3>D. Presesi Paksa Non-Seragam dan Kontribusi Percepatan Sudut</h3></summary>
  <p><strong>Catatan:</strong> Mengukur momen tambahan saat kendaraan mulai memasuki atau keluar dari tikungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kontribusi suku giroskopik $\boldsymbol{\Omega}_p \times \mathbf{H}_s$ dari suku inersia percepatan sudut presesi $I_t \dot{\boldsymbol{\Omega}}_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Euler penuh pada kerangka sumbu utama untuk gerak presesi dengan percepatan sudut $\dot{\Omega}_p \neq 0$; kapan suku $I_t\dot{\Omega}_p$ mulai sebanding dengan $I_s\omega_s\Omega_p$. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan sudut presesi $\dot{\Omega}_p$ ($\text{rad/s}^2$), inersia transversal $I_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{M}_a = I_t \dot{\boldsymbol{\Omega}}_p + \boldsymbol{\Omega}_p \times (I_s \boldsymbol{\omega}_s)$ (bila $\dot{\omega}_s = 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kedua komponen momen pada gergaji potong berputar ($I_s=0,02\,\text{kg}\cdot\text{m}^2$, $I_t=0,01\,\text{kg}\cdot\text{m}^2$, $\omega_s=300\,\text{rad/s}$) ketika diayunkan cepat dengan $\Omega_p=3\,\text{rad/s}$ dan $\dot{\Omega}_p=15\,\text{rad/s}^2$ → hasil: suku giroskopik $= 18{,}0\,\text{N}\cdot\text{m}$, suku percepatan sudut $= 0{,}15\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada komponen planar sederhana; tidak membahas integrasi numerik Euler-Runge-Kutta.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan analisis pitching sinusoidal kapal pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku $I_t \dot{\Omega}_p$ saat rotor berhenti atau saat mesin mengalami hentakan sudut mendadak.</p>
  </details>

  <details>
  <summary><h3>E. Daya Mekanis Kopel Giroskopik: Kerja Nol pada Presesi Murni</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa momen giroskopik tidak memerlukan daya motor penggerak spin tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara vektor bahwa $\mathbf{M}_a \cdot \boldsymbol{\Omega}_p = 0$ dan $\mathbf{M}_a \cdot \boldsymbol{\omega}_s = 0$ dalam presesi tunak.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat gaya giroskopik sebagai gaya tanpa kerja (gyroscopic workless force), pengecualian ketika terjadi gesekan bantalan akibat peningkatan gaya normal $F_g$, serta implikasinya pada efisiensi transmisi. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya mekanis $P = \mathbf{M} \cdot \boldsymbol{\Omega}$ (W), torsi rugi gesek bantalan tambahan $\Delta M_f = \mu F_g r_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{giro}} = (\boldsymbol{\Omega}_p \times \mathbf{H}_s) \cdot \boldsymbol{\Omega}_p = 0$; namun daya gesek bantalan naik sebesar $\Delta P_f = \mu F_g r_b \omega_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor berpresesi menghasilkan gaya reaksi tambahan $F_g = 300\,\text{N}$ pada bantalan berjari-jari $r_b = 0,025\,\text{m}$ dengan koefisien gesek $\mu = 0,002$ dan $\omega_s = 400\,\text{rad/s}$. Hitung rugi daya panas tambahan akibat gesekan tersebut → hasil: $\Delta P_f = 0{,}002\cdot 300\cdot 0{,}025\cdot 400 = 6{,}0\,\text{W}$ (rugi panas gesek bantalan).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi presesi tunak ortogonal tanpa deformasi elastis poros.</p>
  <h4>Keterkaitan</h4>
  <p>Mengklarifikasi kesalahpahaman bahwa motor spin wajib menyuplai energi untuk mempertahankan kopel presesi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira daya motor presesi sama dengan $M_g \cdot \Omega_p$ padahal secara ideal daya giroskopik murni bernilai nol.</p>
  </details>

  <details>
  <summary><h3>F. Batas Kekuatan Poros dan Baut Pengikat akibat Kopel Berulang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan beban kopel giroskopik ke konsep kelelahan lentur (fatigue) dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi penampang kritis poros dan baut pengikat dudukan saat rotor mengalami manuver belok bolak-balik.</p>
  <h4>Poin bahasan</h4>
  <p>Tegangan lentur bolak-balik $\sigma_b = M_g c / I_{\text{penampang}}$ pada poros berputar yang memikul kopel tetap, serta kebutuhan faktor keamanan saat kendaraan melewati lintasan bergelombang. Rujukan inti: [S1] (Sec. 7/11, gyroscopic couple), [S4] (Bab 14), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modulus penampang poros $S = \pi d^3 / 32$ ($\text{m}^3$), tegangan lentur $\sigma_b$ (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sigma_b = \frac{32 M_g}{\pi d^3}$ (poros pejal berdiameter $d$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan diameter minimum poros baja untuk menahan tegangan lentur giroskopik izin $\sigma_{\text{izin}} = 80\,\text{MPa}$ bila $M_g = 250\,\text{N}\cdot\text{m}$ akibat manuver belok mendadak → hasil: $d_{\min} = 31{,}7\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memeriksa tegangan lentur nominal pengantar; analisis fatigue S-N/Goodman lengkap berada di buku elemen mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan Bab 10 (desain bantalan) dan batas desain praktis pada Bab 6–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan konsentrasi tegangan di alur pasak atau bahu poros saat menghitung tegangan lentur akibat $M_g$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Efek Giroskopik pada Kendaraan Beroda Dua dan Empat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan kopel giroskopik reaktif pada sepeda motor (counter-steering, stabilitas belok) dan mobil beroda empat (perpindahan beban normal antar-ban dalam dan luar saat menikung).</p>

  <details>
  <summary><h3>A. Transfer Beban Roda Mobil saat Menikung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan gaya normal ban kiri-kanan akibat rotor mesin, roda gila, dan keempat roda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gabungan kopel giroskopik roda dan mesin pada mobil yang berbelok dengan kecepatan $v$ di tikungan berjari-jari $R$.</p>
  <h4>Poin bahasan</h4>
  <p>Kontribusi empat roda yang berputar dengan $\omega_w = v/r_w$ dan rotor mesin berkecepatan $\omega_e = G \omega_w$ (tergantung rasio gigi $G$ dan orientasi mesin memanjang atau melintang). Rujukan inti: [S4] (Bab 14, stability of vehicles), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan kendaraan $v$ (m/s), jari-jari tikungan $R$ (m), laju yaw $\Omega_p = v/R$, lebar jejak roda $b$ (m), jarak sumbu roda $L$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_{g,\text{roda}} = 4 I_w \left(\frac{v}{r_w}\right)\left(\frac{v}{R}\right) = \frac{4 I_w v^2}{r_w R}$; transfer gaya normal $\Delta N = \frac{M_{g,\text{roda}}}{b}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mobil bermassa $1400\,\text{kg}$, lebar jejak $b = 1,5\,\text{m}$, $4$ roda ($I_w = 1,1\,\text{kg}\cdot\text{m}^2, r_w = 0,32\,\text{m}$) menikung ke kiri dengan $R = 40\,\text{m}$ pada $v = 18\,\text{m/s}$. Hitung $\Delta N$ murni dari efek giroskopik roda dan bandingkan persentasenya terhadap gaya sentrifugal → hasil: $M_{g,\text{roda}} = 111{,}38\,\text{N}\cdot\text{m}$, $\Delta N_g = 74{,}2\,\text{N}$ ($\approx 1{,}8\%$ dari sentrifugal).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model ban Pacejka atau kinematika suspensi multi-link; fokus pada dinamika benda tegar dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep kopel reaktif Bab 5 ke aplikasi otomotif sebelum beralih ke kapal di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap efek giroskopik roda mobil lebih besar daripada transfer beban gaya sentrifugal $mv^2 h_G/(Rb)$.</p>
  </details>

  <details>
  <summary><h3>B. Arah Mesin Memanjang vs Melintang dan Efek Pitching</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bagaimana posisi poros engkol memengaruhi respons mobil saat menikung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah hidung mobil sedikit terangkat atau menunduk saat menikung ke kiri/kanan pada mesin longitudinal.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin longitudinal (sumbu poros engkol sejajar panjang mobil) menghasilkan kopel pitching saat belok; mesin transversal (sumbu sejajar as roda) menghasilkan kopel rolling yang menambah atau mengurangi gejala limbung. Rujukan inti: [S4] (Bab 14, stability of vehicles), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio transmisi $G$, momen inersia ekivalen mesin-roda gila $I_e$, arah putar searah atau berlawanan roda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_{g,\text{mesin}} = I_e (G \omega_w) \frac{v}{R}$; kopel pitching dibagi jarak sumbu roda $L$ memberi $\Delta N_{\text{depan/belakang}} = \frac{M_{g,\text{mesin}}}{L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mobil berpenggerak belakang memiliki mesin longitudinal berputar searah jarum jam (dilihat dari depan) dengan $I_e = 0,25\,\text{kg}\cdot\text{m}^2$ pada $4000\,\text{rpm}$. Hitung $\Delta N$ pada as depan-belakang ($L=2,6\,\text{m}$) saat berbelok ke kanan dengan $\Omega_p = 0,4\,\text{rad/s}$ → hasil: $M_g=41{,}89\,\text{N}\cdot\text{m}$, $\Delta N = 16{,}1\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada jalan datar tanpa kemiringan (banking) dan kecepatan konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain tata letak mesin ke analisis kestabilan transien mobil balap.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan perbedaan tanda antara mesin berputar searah putaran roda dan berlawanan arah putaran roda.</p>
  </details>

  <details>
  <summary><h3>C. Sepeda Motor: Kopel Giroskopik dan Stabilitas Sudut Miring</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut kemiringan total pengendara saat menikung seimbang dengan efek giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun persamaan kesetimbangan momen guling (roll) sepeda motor yang menggabungkan gravitasi, sentrifugal, dan giroskopik roda.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah kontribusi dua roda dan rotor mesin melintang terhadap momen guling total; bagaimana efek giroskopik menambah sudut miring $\theta$ yang diperlukan dibandingkan model partikel sederhana $\tan\theta = v^2/(Rg)$. Rujukan inti: [S4] (Bab 14, stability of vehicles), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi pusat massa $h$ (m), jari-jari roda $r_w$ (m), sudut miring terhadap vertikal $\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$mgh\sin\theta = \frac{mv^2}{R}h\cos\theta + \frac{v^2}{R r_w}\left(2 I_w + G I_e\right)\cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sepeda motor bermassa total $220\,\text{kg}$ ($h = 0,58\,\text{m}$, $2 I_w = 1,2\,\text{kg}\cdot\text{m}^2$, $r_w = 0,30\,\text{m}$) menikung di $R = 35\,\text{m}$ dengan $v = 20\,\text{m/s}$. Hitung sudut miring $\theta$ tanpa dan dengan efek giroskopik roda → hasil: tanpa giroskop $\theta = 49{,}36^\circ$; dengan giroskop roda $\theta = 50{,}23^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan ketebalan ban nol (kontak garis) dan kondisi belok tunak; analisis jejak garpu depan (trail) hanya disinggung kualitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan demonstrasi roda sepeda pada Bab 13 dan stabilisasi satu roda di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan efek giroskopik sebagai satu-satunya penyebab sepeda motor dapat tegak, padahal geometri jejak (caster/trail) berperan besar pada kecepatan rendah.</p>
  </details>

  <details>
  <summary><h3>D. Mekanisme Counter-Steering pada Kendaraan Roda Dua</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara mekanis mengapa dorongan stang ke kiri justru memiringkan motor ke kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan peran ganda gaya sentrifugal kontak ban dan kopel giroskopik roda depan selama inisiasi belokan cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Saat pengendara mendorong stang kiri (memutar garpu sedikit ke kanan), muncul dua efek: jejak ban depan berpindah ke kanan sehingga gravitasi menarik motor rebah ke kiri, dan kopel presesi giroskopik roda depan memperkuat torsi rebah ke kiri. Rujukan inti: [S4] (Bab 14, stability of vehicles), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju putar stang $\Omega_{\text{steer}}$ (rad/s), inersia roda depan $I_{wf}$, torsi rebah giroskopik $M_{\text{roll}} = I_{wf}\omega_w \Omega_{\text{steer}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kecepatan tinggi, torsi rebah awal giroskopik $M_{\text{roll}} = I_{wf} \left(\frac{v}{r_w}\right) \Omega_{\text{steer}}$ bereaksi seketika saat stang diputar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung besar torsi rebah sesaat pada roda depan ($I_{wf} = 0,48\,\text{kg}\cdot\text{m}^2$, $r_w = 0,30\,\text{m}$) pada $v = 28\,\text{m/s}$ bila stang diputar dengan laju $0,5\,\text{rad/s}$ selama $0,1\,\text{s}$ → hasil: $M_{\text{roll}} = 22{,}4\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kontrol dinamis penuh Whipple empat derajat kebebasan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan intuisi fisik kaidah tangan kanan Bab 3.C ke pengalaman berkendara nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira counter-steering bekerja semata karena kopel giroskopik dan mengabaikan pergeseran titik tumpu ban ke luar.</p>
  </details>

  <details>
  <summary><h3>E. Studi Banding: Kecepatan Rendah vs Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kapan efek giroskopik mulai mendominasi dibanding bobot kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuat kurva sensitivitas perbandingan $M_g$ terhadap momen sentrifugal $M_c$ sepanjang rentang kecepatan $5$ hingga $40\,\text{m/s}$.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis penskalaan bahwa baik $M_g$ maupun $M_c$ sebanding dengan $v^2/R$, namun kontribusi $M_g$ relatif tetap terhadap $M_c$ kecuali berubah karena rasio gigi mesin $G$ yang besar pada gigi rendah. Rujukan inti: [S4] (Bab 14, stability of vehicles), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $\eta = \frac{M_{g,\text{mesin}}}{M_c} = \frac{G I_e}{m r_w h}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Karena $\frac{M_{g,\text{roda}}}{M_c} = \frac{2 I_w}{m r_w h}$, proporsi murni roda tidak bergantung pada $v$ maupun $R$ pada kendaraan beroda dua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio $\eta$ untuk motor saat berjalan di gigi 1 ($G=12$) dibandingkan gigi 6 ($G=4,5$) dengan $I_e = 0,04\,\text{kg}\cdot\text{m}^2$, $m=220\,\text{kg}$, $r_w=0,30\,\text{m}$, $h=0,58\,\text{m}$ → hasil: gigi 1 ($G=12$) memberi $\eta = 1{,}25\%$; gigi 6 ($G=4{,}5$) memberi $\eta = 0{,}47\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengabaikan fleksibilitas ban, aerodinamika sayap, dan pergeseran massa pengendara.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan kesimpulan kuantitatif penutup bagi bab otomotif sebelum masuk ke kapal di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan kecepatan otomatis membuat rasio $M_g/M_c$ membesar dua kali lipat padahal keduanya sama-sama berbanding lurus dengan $v^2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Efek Giroskopik pada Kapal akibat Turbin dan Roda Gila</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sekilas namun kuantitatif interaksi gerak haluan (steering), anggukan (pitching), dan oleng (rolling) kapal dengan rotor propulsi berkecepatan tinggi.</p>

  <details>
  <summary><h3>A. Tiga Gerak Dasar Kapal: Steering, Pitching, dan Rolling</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan sistem sumbu kapal standar dan orientasi sumbu putar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan sumbu spin rotor turbin (sejajar sumbu longitudinal haluan-buritan) terhadap ketiga gerak rotasi kapal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi haluan (bow), buritan (stern), sisi kanan (starboard), dan sisi kiri (port); mengapa gerak rolling sejajar sumbu spin tidak menghasilkan kopel giroskopik sama sekali. Rujukan inti: [S4] (Bab 14, naval ships), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor spin $\boldsymbol{\omega}_s$ sepanjang sumbu haluan-buritan, laju steering $\Omega_{\text{steer}}$, laju pitching $\Omega_{\text{pitch}}$, laju rolling $\Omega_{\text{roll}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\boldsymbol{\Omega}_{\text{roll}} \parallel \boldsymbol{\omega}_s \implies \boldsymbol{\Omega}_{\text{roll}} \times \mathbf{H}_s = \mathbf{0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa kapal dengan poros turbin memanjang tidak mengalami kopel giroskopik murni saat hanya oleng ke kiri-kanan, tetapi langsung mengalaminya saat haluan naik-turun atau berbelok → Contoh angka: rotor horizontal $H_s=4{,}5\times 10^5\,\text{N}\cdot\text{m}\cdot\text{s}$ saat rolling $\Omega_{\text{roll}}=0{,}15\,\text{rad/s}$ → hasil: $M_{g,\text{roll}} = 0\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat pengantar untuk mesin dengan poros memanjang; stabilisasi aktif kapal menggunakan giroskop penuh berada di luar cakupan (teknik perkapalan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pijakan subbab 7.B (steering) dan 7.C (pitching).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kopel giroskopik dari kecepatan sudut oleng (rolling) untuk rotor yang porosnya sudah sejajar sumbu oleng.</p>
  </details>

  <details>
  <summary><h3>B. Efek Steering (Belok Haluan) pada Angkat-Turun Haluan Kapal</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kecenderungan haluan naik atau menukik saat kapal bermanuver di air tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kopel reaktif pitching saat kapal berbelok ke kanan (starboard) atau kiri (port).</p>
  <h4>Poin bahasan</h4>
  <p>Kaidah tangan kanan dengan pengamat berdiri di belakang buritan (stern); konvensi putar turbin searah jarum jam saat dilihat dari buritan menyebabkan belok kanan mendorong haluan turun atau naik sesuai tanda $\mathbf{M}_r$. Rujukan inti: [S4] (Bab 14, naval ships), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah pandang dari buritan: searah jarum jam ($\boldsymbol{\omega}_s$ ke depan/haluan), belok ke kiri ($\boldsymbol{\Omega}_p$ ke atas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_{g,\text{steer}} = I_s \omega_s \Omega_{\text{steer}}$, dengan $\Omega_{\text{steer}} = v/R$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rotor turbin kapal ($I_s = 1800\,\text{kg}\cdot\text{m}^2$) berputar $2400\,\text{rpm}$ searah jarum jam dilihat dari buritan. Jika kapal berbelok ke kanan di lintasan $R = 300\,\text{m}$ dengan $v = 12\,\text{m/s}$, hitung $M_{g,\text{steer}}$ dan tentukan apakah haluan terangkat atau menukik → hasil: $M_g=18{,}10\,\text{kN}\cdot\text{m}$ (haluan menukik/turun).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan momen pemulih hidrostatis lambung kapal (metacentric height $GM_L$) yang membatasi sudut trim aktual.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan subbab 7.C untuk manuver gabungan di gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik memakai sudut pandang dari depan haluan (bow) alih-alih buritan saat menerapkan aturan searah jarum jam.</p>
  </details>

  <details>
  <summary><h3>C. Efek Pitching Harmonik pada Gerak Belok Kapal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kopel giroskopik maksimum saat kapal mengangguk di atas gelombang laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan sudut pitching maksimum $\Omega_{p,\max} = \phi_0 \omega_{\text{gel}}$ dan percepatan sudut maksimum untuk gelombang sinusoidal.</p>
  <h4>Poin bahasan</h4>
  <p>Model gerak pitching harmonik sederhana $\theta(t) = \phi_0 \sin(\omega_{\text{gel}} t)$ di mana $\omega_{\text{gel}} = 2\pi/T$; kapan haluan terdorong membelok ke kiri atau kanan saat naik/turun. Rujukan inti: [S4] (Bab 14, naval ships), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Amplitudo sudut pitching $\phi_0$ (rad), periode pitching $T$ (s), frekuensi sudut gelombang $\omega_{\text{gel}} = 2\pi/T$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Omega_{\text{pitch}}(t) = \phi_0 \omega_{\text{gel}} \cos(\omega_{\text{gel}} t) \implies M_{g,\max} = I_s \omega_s \phi_0 \frac{2\pi}{T}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin dengan $I_s = 2200\,\text{kg}\cdot\text{m}^2$ berputar $1800\,\text{rpm}$ pada kapal yang mengangguk dengan amplitudo $\phi_0 = 6^\circ$ dan periode $T = 8\,\text{s}$. Hitung $M_{g,\max}$ dan arah dorongan haluan saat haluan sedang bergerak naik → hasil: $M_{g,\max}=34{,}11\,\text{kN}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan dinamika gelombang acak spektrum Pierson-Moskowitz atau hidrodinamika kemudi kapal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi studi mesin kapal pada Bab 18 (roda kemudi kapal dan turbin vertikal).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai amplitudo $\phi_0$ dalam derajat langsung ke rumus $\Omega_{p,\max} = \phi_0 \omega_{\text{gel}}$ tanpa konversi ke radian.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Efek pada Rotor Turbin Poros Vertikal vs Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana orientasi pemasangan mesin mengubah kepekaan terhadap rolling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan kopel giroskopik turbin uap horizontal dengan generator atau pompa poros vertikal di lambung kapal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada rotor poros vertikal, gerak steering sejajar sumbu spin ($\mathbf{M}_r = \mathbf{0}$), tetapi justru rolling dan pitching keduanya membangkitkan kopel giroskopik besar. Rujukan inti: [S4] (Bab 14, naval ships), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut antara sumbu spin dan sumbu gerak kapal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rotor vertikal: $M_{\text{steer}} = 0$, $M_{\text{pitch}} = I_s \omega_s \Omega_{\text{pitch}}$ (memicu roll), $M_{\text{roll}} = I_s \omega_s \Omega_{\text{roll}}$ (memicu pitch).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan besar kopel maksimum saat rolling ($\phi_{\text{roll}} = 12^\circ$, $T_{\text{roll}} = 10\,\text{s}$) antara turbin horizontal dan generator vertikal dengan $H_s = 5\times 10^4\,\text{N}\cdot\text{m}\cdot\text{s}$ → hasil: horizontal $M_{g,\text{roll}}=0$, vertikal $M_{g,\text{roll}}=6{,}58\,\text{kN}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis dasar orientasi poros; rincian bantalan aksial-radial turbin vertikal dilanjutkan di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke Bab 18 tentang turbin vertikal dan roda kemudi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan aturan nol kopel gerak rolling pada mesin horizontal ke semua mesin poros vertikal di kapal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Arah Kopel dan Pembatasan Desain Perkapalan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks arah reaksi untuk referensi cepat sekaligus menegaskan batas disiplin buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membaca tabel arah kopel untuk kedua arah putar turbin dan memahami mengapa kopel ini terutama kritis bagi bantalan, bukan stabilitas penuh kapal.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan skala $M_g$ (puluhan $\text{kN}\cdot\text{m}$) terhadap momen pemulih hidrostatis kapal besar (puluhan $\text{MN}\cdot\text{m}$), serta alasan pembatasan ruang lingkup buku. Rujukan inti: [S4] (Bab 14, naval ships), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $M_g / M_{\text{hidrostatis}}$ sebagai indikator tingkat pengaruh terhadap sudut sikap kapal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kelayakan: meskipun sudut trim total kapal kecil, beban tambahan $F_g = M_g/L$ pada bantalan turbin tetap wajib dihitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Evaluasi rasio $M_g / (\Delta \cdot GM_L \cdot \sin 1^\circ)$ jika $M_g = 45\,\text{kN}\cdot\text{m}$, bobot kapal $\Delta = 80\,\text{MN}$, dan tinggi metasentris $GM_L = 120\,\text{m}$ → hasil: $M_{\text{hidrostatis}} = 167{,}5\,\text{MN}\cdot\text{m}$, rasio $M_g/M_{\text{hidrostatis}} \approx 0{,}0269\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan rujukan stabilisasi aktif gyrostabilizer kapal penuh (di luar 12 bidang).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan laut sebelum masuk ke gerak udara pada Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membesar-besarkan efek giroskopik mesin propulsi hingga seolah-olah mampu menggulingkan kapal besar di laut tenang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Efek Giroskopik pada Pesawat akibat Rotor dan Baling-Baling</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas sekilas efek giroskopik pada pesawat berbaling-baling dan rotor turbin jet saat membelok (yaw), menanjak (pitch), atau berguling (roll).</p>

  <details>
  <summary><h3>A. Efek Kopel pada Pesawat Baling-Baling Tunggal saat Menikung</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecenderungan hidung naik/turun saat pesawat berbelok datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah kopel pitching akibat belok kanan atau kiri pada pesawat berbaling-baling tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi pandang dari belakang (tail) ke depan: baling-baling searah jarum jam memicu kecenderungan hidung naik atau menukik tergantung arah yaw; kompensasi oleh pilot melalui elevator. Rujukan inti: [S4] (Bab 14, aeroplanes), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inersia baling-baling plus poros engkol $I_s$, kecepatan sudut rotor $\omega_s$, laju belok yaw $\Omega_p = v/R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_g = I_s \omega_s \frac{v}{R}$, di mana $v$ adalah kecepatan udara sejati (m/s) dan $R$ jari-jari lintasan belok horizontal (m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesawat latih memiliki baling-baling ($I_s = 12\,\text{kg}\cdot\text{m}^2$) berputar $2200\,\text{rpm}$ searah jarum jam dilihat dari ekor. Hitung $M_g$ saat berbelok ke kiri dengan $v = 75\,\text{m/s}$ dan $R = 400\,\text{m}$, lalu tentukan arah dorongan hidung → hasil: $\Omega_p=0{,}1875\,\text{rad/s}$, $M_g=518{,}4\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tingkat pengantar; tidak membahas aerodinamika baling-baling (P-factor, slipstream) atau dinamika terbang 6 DOF penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan efek mesin turbin jet pada subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan efek giroskopik dengan efek torsi reaksi mesin atau P-factor pada sudut serang tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Rotor Turbin Jet Berkecepatan Sangat Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin jet yang lebih ringan tetap membangkitkan kopel giroskopik signifikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan momentum sudut rotor turbin jet terhadap baling-baling pesawat piston.</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan putar turbin jet mencapai $10.000\text{–}30.000\,\text{rpm}$ sehingga walau $I_s$ lebih kecil daripada baling-baling kayu/logam besar, produk $I_s \omega_s$ tetap sangat besar selama manuver tempur atau pendaratan lintas angin. Rujukan inti: [S4] (Bab 14, aeroplanes), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momentum sudut spool bertekanan tinggi dan rendah: $H_{\text{total}} = I_{LP}\omega_{LP} + I_{HP}\omega_{HP}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_g = \left(I_{LP}\omega_{LP} + I_{HP}\omega_{HP}\right)\Omega_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mesin jet dual-spool memiliki $I_{LP} = 2,5\,\text{kg}\cdot\text{m}^2$ ($8000\,\text{rpm}$) dan $I_{HP} = 1,0\,\text{kg}\cdot\text{m}^2$ ($15000\,\text{rpm}$) searah. Hitung kopel giroskopik pada dudukan pylon saat pesawat melakukan pull-up $\Omega_p = 0,6\,\text{rad/s}$ → hasil: $H_{\text{tot}}=3665{,}2\,\text{N}\cdot\text{m}\cdot\text{s}$, $M_g=2199{,}1\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas getaran bilah turbin atau aeroelastisitas kipas (fan blade-out).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan penggunaan poros counter-rotating pada desain mesin pesawat modern (subbab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap mesin turbofan kecil bebas dari kopel giroskopik hanya karena tidak memakai baling-baling luar.</p>
  </details>

  <details>
  <summary><h3>C. Mitigasi dengan Baling-Baling dan Spool Counter-Rotating</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana dua rotor berlawanan arah saling meniadakan momentum sudut bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sisa kopel giroskopik pada konfigurasi rotor ganda berputar berlawanan arah.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip pembatalan $\mathbf{H}_{\text{net}} = \mathbf{H}_1 + \mathbf{H}_2 \approx \mathbf{0}$ pada pesawat bermesin ganda counter-rotating atau spool mesin jet counter-rotating. Rujukan inti: [S4] (Bab 14, aeroplanes), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inersia $I_1, I_2$ dan arah tanda kecepatan sudut $\omega_1 \gt  0, \omega_2 \lt  0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_{g,\text{net}} = |I_1\omega_1 - I_2\omega_2|\,\Omega_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rotor depan dan belakang pada pesawat memiliki $I_1 = 8,0\,\text{kg}\cdot\text{m}^2$ ($2000\,\text{rpm}$) dan $I_2 = 7,6\,\text{kg}\cdot\text{m}^2$ ($2000\,\text{rpm}$) berlawanan arah, hitung pengurangan persentase kopel dibandingkan dua rotor searah → hasil: pengurangan kopel $= 97{,}4\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompleksitas gearbox koaksial maupun kebisingan akustik counter-rotating.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan konsep aditivitas vektor momentum sudut dari Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira beban lentur internal pada masing-masing poros bantalan juga ikut hilang; pembatalan hanya terjadi pada momen bersih rangka luar.</p>
  </details>

  <details>
  <summary><h3>D. Manuver Pitching, Looping, dan Beban Bantalan Dudukan Mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi gaya reaksi ekstra pada baut dudukan mesin saat pesawat menanjak tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan gaya pada dudukan mesin depan dan belakang ketika pesawat melakukan pull-up atau push-over.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan persamaan $F_g = M_g / L$ untuk beban horizontal samping (yawing couple) pada pylon mesin saat pesawat mengubah sudut angguk (pitch). Rujukan inti: [S4] (Bab 14, aeroplanes), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak dudukan pylon $L$ (m), gaya samping $F_g$ (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_g = \frac{I_s \omega_s \Omega_{\text{pitch}}}{L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin turbofan memiliki $H_s = 1200\,\text{N}\cdot\text{m}\cdot\text{s}$ dengan jarak titik pasang depan-belakang $L = 1,4\,\text{m}$. Hitung gaya geser samping pada baut pylon saat pesawat menarik naik dengan laju $0,5\,\text{rad/s}$ → hasil: $M_g = 600\,\text{N}\cdot\text{m}$, $F_g = 428{,}6\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya beban giroskopik statis-ekivalen; tidak membahas faktor beban aerodinamis $n_z g$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung ke perencanaan bantalan di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan kopel giroskopik pull-up sebagai gaya angkat vertikal pada dudukan, bukan gaya ke arah samping kiri-kanan.</p>
  </details>

  <details>
  <summary><h3>E. Keterbatasan Model Pesawat Kaku dan Pengantar Rotor Helikopter</h3></summary>
  <p><strong>Catatan:</strong> Menandai batas antara efek giroskopik pesawat sayap tetap dan kompleksitas bilah helikopter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan perbedaan mendasar rotor turbin kaku dengan rotor utama helikopter yang berengsel ayun (flapping hinge).</p>
  <h4>Poin bahasan</h4>
  <p>Rotor helikopter berputar lambat namun berdiameter besar dan tidak kaku sempurna; pergeseran fasa $90^\circ$ pada input cyclic pitch akibat perilaku presesi giroskopik. Rujukan inti: [S4] (Bab 14, aeroplanes), [S1] (Sec. 7/11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut fasa presesi $\approx 90^\circ$ (atau sedikit kurang akibat engsel offset).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Input torsi aerodinamis di sudut azimuth $\psi$ menghasilkan defleksi puncak bilah di sekitar $\psi + 90^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kekakuan poros rotor turbin jet dengan engsel flapping pada rotor utama helikopter secara kualitatif (1 kalimat tiap aspek); pemetaan posisi azimuth $\psi$ dan diagram fasa $90^\circ$ dibahas tuntas di Bab 13.B → Contoh angka: rotor jet $12.000\,\text{rpm}$ vs rotor helikopter $300\,\text{rpm}$ → hasil: rasio kecepatan sudut $40\times$ serta engsel flapping memisahkan keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas konseptual sebagai jembatan menuju studi penutup Bab 13; analisis blade-element momentum tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk studi penutup perbandingan tiga sistem nyata di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap swashplate helikopter selalu menekan bilah tepat di bagian belakang untuk membuat hidung menunduk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Giroskop Sederhana untuk Penunjuk Arah dan Navigasi Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip mekanis tiga instrumen penerbangan/navigasi klasik berbasis giroskop bebas dan rate gyro pegas tanpa masuk ke sistem navigasi inersia elektronik penuh.</p>

  <details>
  <summary><h3>A. Indikator Arah (Directional Gyro / Heading Indicator)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana giroskop sumbu horizontal menjaga acuan arah kompas tanpa dipengaruhi percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan susunan gimbal vertikal-horizontal pada indikator arah serta sebab terjadinya hanyut arah (drift).</p>
  <h4>Poin bahasan</h4>
  <p>Orientasi rotor pada poros horizontal, gimbal dalam dapat berputar pada sumbu horizontal pitch, gimbal luar vertikal menjadi poros pembacaan heading $0^\circ\text{–}360^\circ$. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8, aplikasi instrumen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju hanyut semu akibat rotasi Bumi $\Omega_{\text{bumi}} \approx 15,04^\circ/\text{jam}$ dan garis lintang geografis $\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju hanyut tampak terhadap utara lokal: $\Omega_{\text{apparent}} = \Omega_{\text{bumi}} \sin\lambda$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung besar hanyut arah semu per jam dari indikator arah ideal tanpa koreksi pada lintang Jakarta ($\lambda = -6,2^\circ$) dibandingkan Tokyo ($\lambda = 35,7^\circ$) → hasil: Jakarta $1{,}62^\circ/\text{jam}$; Tokyo $8{,}78^\circ/\text{jam}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan prinsip mekanis dasar dan koreksi manual berkala ke kompas magnetik; tidak membahas flux valve atau AHRS digital.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip kekekalan momentum sudut Bab 2.E ke instrumen nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira indikator arah mekanis mampu menemukan utara geografis sendiri tanpa acuan awal.</p>
  </details>

  <details>
  <summary><h3>B. Cakrawala Buatan (Artificial Horizon / Attitude Indicator)</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemakaian giroskop sumbu vertikal untuk membaca sudut angguk dan guling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan orientasi poros spin indikator sikap (vertikal) dengan indikator arah (horizontal).</p>
  <h4>Poin bahasan</h4>
  <p>Rotor berputar pada sumbu vertikal di dalam gimbal bersumbu pitch dan roll; kartu indikator terhubung ke gimbal luar sehingga pesawat berputar mengelilingi rotor yang tetap tegak. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8, aplikasi instrumen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut pitch $\theta$ dan sudut roll $\phi$ terhadap bidang horizon lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selama sumbu spin vertikal sejajar $\mathbf{g}$, simpangan relatif rangka terhadap gimbal luar langsung menunjukkan $\phi$ dan $\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa mekanisme erector pendulum/udara bertekanan tetap diperlukan pada cakrawala buatan agar sumbu vertikalnya tidak miring akibat kelengkungan Bumi saat pesawat terbang jauh → Contoh angka: perjalanan $1000\,\text{km}$ ke utara pada $R_{\text{bumi}}=6371\,\text{km}$ → hasil: kemiringan lokal berubah $\approx 9{,}0^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem strapdown IMU atau pemrosesan quaternion.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas gimbal miring di instrumen ini dengan risiko gimbal lock di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memasang rotor sumbu horizontal untuk membaca sudut guling (roll) secara langsung.</p>
  </details>

  <details>
  <summary><h3>C. Indikator Laju Belok (Turn Coordinator / Rate Gyro)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kerja giroskop satu gimbal dengan pegas penahan untuk mengukur kecepatan belok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan hubungan sudut miring jarum indikator terhadap laju yaw pesawat $\Omega_{\text{input}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Giroskop laju berporos satu gimbal dibatasi pegas torsi dan peredam fluida; saat pesawat berbelok, kopel giroskopik memutar gimbal melawan pegas sampai terjadi kesetimbangan statis. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8, aplikasi instrumen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekakuan pegas torsi $k_t$ ($\text{N}\cdot\text{m/rad}$), laju belok standar instrumen ($3^\circ/\text{s}$), defleksi $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$k_t \beta = I_s \omega_s \Omega_{\text{yaw}} \implies \beta = \frac{I_s \omega_s}{k_t} \Omega_{\text{yaw}}$ (untuk sudut $\beta$ kecil).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan kekakuan pegas $k_t$ untuk rate gyro dengan $H_s = 0,08\,\text{N}\cdot\text{m}\cdot\text{s}$ agar laju belok standar $3^\circ/\text{s}$ menghasilkan defleksi jarum sebesar $12^\circ$ → hasil: $k_t = 0{,}08\cdot(3/12) = 0{,}020\,\text{N}\cdot\text{m/rad}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada instrumen analog mekanis pengantar; sensor MEMS getar tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali analisis satu gimbal dari Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap indikator laju belok menampilkan sudut kemiringan sayap (bank angle) murni padahal ia mengukur laju putar sumbu yaw.</p>
  </details>

  <details>
  <summary><h3>D. Galat Hanyut dan Sumber Gangguan pada Giroskop Navigasi Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengkategorikan galat mekanis (gesekan, ketidakseimbangan) dan galat kinematis (rotasi Bumi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontribusi hanyut akibat pergeseran kecil titik pusat massa rotor $\Delta\ell$.</p>
  <h4>Poin bahasan</h4>
  <p>Pengaruh ketidakseimbangan statis sebesar $\Delta\ell$ yang menghasilkan torsi gravitasi $M_g = mg\Delta\ell$ dan memicu presesi hanyut tak diinginkan; gesekan bantalan gimbal; dan perubahan suhu. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8, aplikasi instrumen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas massa $\Delta\ell$ (m), massa rotor $m$ (kg), laju hanyut $\Omega_d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Omega_d = \frac{mg\,\Delta\ell}{I_s \omega_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung batas eksentrisitas pusat massa maksimum $\Delta\ell$ untuk giroskop bermassa $0,4\,\text{kg}$, $H_s = 2,5\,\text{N}\cdot\text{m}\cdot\text{s}$ agar laju hanyut akibat gravitasi tidak melampaui $1^\circ/\text{jam}$ → hasil: $\Delta\ell_{\max} = 3{,}09\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model galat acak Allan variance atau navigasi inersia presisi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan alasan mengapa kualitas bantalan Bab 10 menentukan akurasi instrumen.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan torsi gravitasi dari ketidakseimbangan mikrometer pada rotor saat menjelaskan penyebab hanyut giroskop bebas.</p>
  </details>

  <details>
  <summary><h3>E. Batas Navigasi Giroskop Mekanis dibanding Teknologi Modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas kapan buku ini berhenti dan teknologi navigasi lain mengambil alih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan karakteristik umum giroskop mekanis pengantar dengan teknologi optik/MEMS sebagai konteks batas cakupan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan ukuran, keausan bantalan mekanis, konsumsi daya, ketahanan kejut, dan alasan perlunya integrasi dengan GPS/kompas pada sistem modern tanpa masuk ke fisika interferometri Sagnac. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8, aplikasi instrumen).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang akurasi hanyut tipikal (kualitatif), keandalan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip batas cakupan: buku ini hanya memodelkan $\mathbf{H}_s = I_s \boldsymbol{\omega}_s$ mekanis kaku; giroskop laser/serat optik dan MEMS adalah kandidat buku terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun tabel perbandingan singkat tiga kelebihan dan tiga keterbatasan giroskop rotor mekanis dibanding sensor elektronik padat untuk aplikasi kendaraan otonom kecil → Contoh angka: hanyut $1^\circ/\text{jam}$ selama $10\,\text{jam}$ → hasil: akumulasi galat sudut $10^\circ$ tanpa koreksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Secara eksplisit tidak membahas teori navigasi inersia detail, efek Sagnac, maupun giroskop laser/serat optik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan global buku agar tidak melampaui domain Teknik Mesin dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira prinsip hukum kekekalan momentum sudut rotor kaku identik dengan mekanisme optik pada giroskop laser cincin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Momen Giroskopik pada Bantalan Poros yang Berpresesi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kopel giroskopik ke dalam perhitungan gaya reaksi radial bantalan, umur lelah bantalan gelinding, serta perbedaan tata letak poros horizontal dan vertikal.</p>

  <details>
  <summary><h3>A. Diagram Benda Bebas Poros Horizontal pada Dua Tumpuan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kombinasi beban berat statis, ketidakseimbangan, dan kopel giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar dan arah gaya resultan total pada bantalan depan dan belakang rotor horizontal yang berpresesi.</p>
  <h4>Poin bahasan</h4>
  <p>Superposisi vektor gaya berat $W/2$ (vertikal ke bawah) dengan gaya giroskopik $F_g = M_g/L$ (arah tergantung bidang presesi: bisa vertikal menambah/mengurangi berat atau horizontal samping). Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentang bantalan $L$ (m), berat rotor $W$ (N), gaya giroskopik $F_g = I_s\omega_s\Omega_p/L$ (N), gaya resultan $R_A, R_B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_A = \sqrt{(W/2 + F_{gv})^2 + F_{gh}^2}$ (jika beban tidak sebidang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rotor horizontal bermassa $60\,\text{kg}$ ($I_s = 1,8\,\text{kg}\cdot\text{m}^2$, $L=0,6\,\text{m}$) berputar $1800\,\text{rpm}$ saat dudukannya berpresesi $0,5\,\text{rad/s}$ di bidang vertikal (pitching). Hitung resultan gaya pada kedua bantalan → hasil: $W/2 = 294{,}3\,\text{N}$, $F_g=282{,}7\,\text{N}$, $R_A=577{,}0\,\text{N}$, $R_B=11{,}6\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi bantalan gelinding ideal kaku tanpa kelonggaran radial internal (radial clearance).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip konversi kopel Bab 5.B ke desain bantalan praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan gaya berat vertikal dan gaya giroskopik horizontal secara skalar tanpa akar kuadrat jumlah kuadrat.</p>
  </details>

  <details>
  <summary><h3>B. Bantalan Poros Vertikal pada Mesin Berpresesi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi beban aksial berat rotor dengan pasangan gaya radial giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memisahkan beban aksial (thrust) dari beban radial tambahan akibat kopel giroskopik pada poros vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada poros vertikal, berat rotor $W$ dipikul bantalan aksial (thrust bearing), sedangkan presesi pitching/rolling menciptakan kopel radial murni $\pm F_g$ yang membebani bantalan panduan atas dan bawah. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban aksial $F_a = W$, beban radial $F_r = M_g/L$, beban dinamis ekivalen $P = X F_r + Y F_a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{r,\text{atas}} = F_{r,\text{bawah}} = \frac{I_s \omega_s \Omega_p}{L}, \qquad F_a = mg$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pompa sentrifugal vertikal di atas kapal ($m=80\,\text{kg}$, $I_s=0,9\,\text{kg}\cdot\text{m}^2$, $L=0,45\,\text{m}$, $3000\,\text{rpm}$) mengalami rolling $\Omega_p = 0,25\,\text{rad/s}$. Hitung gaya radial tambahan pada bantalan atas dan bawah serta beban aksial total → hasil: $F_a = 784{,}8\,\text{N}$, $F_r = 157{,}1\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk rotor simetris yang seimbang secara dinamis tanpa gaya hidraulik impulsif.</p>
  <h4>Keterkaitan</h4>
  <p>Berkaitan langsung dengan orientasi rotor vertikal di kapal pada Bab 7.D dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira beban berat rotor vertikal ikut mengurangi gaya radial giroskopik pada salah satu bantalan panduan.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh Jarak Bentang Bantalan dan Tata Letak Kantilever</h3></summary>
  <p><strong>Catatan:</strong> Menilai sensitivitas gaya bantalan terhadap jarak bentang L dan posisi overhang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya reaksi saat rotor dipasang di luar kedua bantalan (overhung/cantilever) dibandingkan di tengah bentang.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan bentang $L$ menaikkan $F_g = M_g/L$ secara hiperbolik; pada rotor kantilever berjarak $a$ dari bantalan terdekat, beban statis $W(a+L)/L$ bertemu langsung dengan kopel giroskopik. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang overhang $a$ (m), jarak antar-bantalan $L$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kantilever: $R_A = \frac{W(L+a) \pm M_g}{L}$ dan $R_B = \frac{-Wa \mp M_g}{L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan gaya bantalan akibat $M_g = 300\,\text{N}\cdot\text{m}$ untuk dua konfigurasi: bentang lebar $L=0,8\,\text{m}$ vs bentang sempit $L=0,25\,\text{m}$ → hasil: $L=0{,}8\,\text{m} \implies F_g=375\,\text{N}$; $L=0{,}25\,\text{m} \implies F_g=1200\,\text{N}$ ($3{,}2\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan defleksi lentur poros akibat jarak overhang yang terlalu panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan tata letak mekanis untuk rotor mesin di Bab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkecil jarak antar-bantalan agar rumah mesin ringkas tanpa menyadari gaya radial giroskopik melonjak tajam.</p>
  </details>

  <details>
  <summary><h3>D. Estimasi Pengurangan Umur Lelah Bantalan Gelinding</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan beban tambahan giroskopik ke rumus umur dasar ISO 281 ($L_{10}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung faktor penurunan umur bantalan bila beban dinamis ekivalen naik akibat manuver presesi.</p>
  <h4>Poin bahasan</h4>
  <p>Karena umur lelah bantalan bola berbanding terbalik dengan pangkat tiga beban ($L_{10} \propto P^{-3}$), kenaikan beban $25\%$ akibat kopel giroskopik dapat memangkas umur bantalan hampir separuhnya. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas beban dinamis dasar $C$ (N), beban ekivalen $P$ (N), eksponen $p=3$ (bola) atau $p=10/3$ (rol).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$L_{10} = \left(\frac{C}{P}\right)^p$ (dalam juta putaran); rasio umur: $\frac{L_{10,\text{baru}}}{L_{10,\text{awal}}} = \left(\frac{P_{\text{awal}}}{P_{\text{baru}}}\right)^p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika bantalan bola mengalami kenaikan beban ekivalen dari $P_1 = 2000\,\text{N}$ menjadi $P_2 = 2600\,\text{N}$ selama presesi kontinu, hitung persentase sisa umur lelahnya → hasil: sisa umur $= 45{,}5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi beban kontinu untuk estimasi batas konservatif; siklus beban berubah-ubah memakai aturan Miner di buku elemen mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan kuantitatif langsung ke perancangan konstruksi mekanikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan beban $30\%$ hanya menurunkan umur bantalan sebesar $30\%$, padahal penurunannya bersifat pangkat tiga.</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan Tipe Bantalan untuk Beban Kopel Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelebihan bantalan bola kontak sudut, rol tirus, dan bantalan luncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis bantalan yang tepat saat poros memikul kombinasi gaya aksial dan kopel momen giroskopik.</p>
  <h4>Poin bahasan</h4>
  <p>Batasan kemampuan sudut salah-sejajar (misalignment) pada bantalan bola alur dalam vs bantalan rol bulat; penggunaan konfigurasi back-to-back (DB) pada kontak sudut untuk memperbesar jarak efektif pusat beban. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak efektif pusat tekanan bantalan $L_{\text{eff}}$, toleransi salah-sejajar sudut $\alpha_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemasangan back-to-back memperbesar bentang efektif $L_{\text{eff}} \gt  L_{\text{geometris}}$, sehingga menurunkan $F_g = M_g/L_{\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa dua bantalan bola kontak sudut yang dipasang berpasangan back-to-back (DB) jauh lebih tahan terhadap kopel giroskopik dibandingkan pemasangan face-to-face (DF) → Contoh angka: $M_g=180\,\text{N}\cdot\text{m}$, $L=0{,}10\to 0{,}18\,\text{m}$ (DB) → hasil: $F_g$ turun dari $1800\,\text{N}$ ke $1000\,\text{N}$ ($-44{,}4\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan pemilihan tingkat pengantar; rincian pelumasan hidrodinamik tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kesalahan konseptual pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang bantalan tunggal kaku untuk memikul kopel giroskopik besar sehingga kontak bola terkonsentrasi di tepi lintasan.</p>
  </details>

  <details>
  <summary><h3>F. Contoh Perancangan Rumah Bantalan Kompak dengan Faktor Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh langkah perhitungan gaya hingga pemilihan baut pengikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar hitung ringkas beban bantalan dan gaya tarik baut dudukan untuk satu kasus mesin berpresesi.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan kopel $M_g$, reaksi bantalan $R_A, R_B$, momen guling pada pelat dasar, serta estimasi gaya tarik baut jangkar terluar dengan faktor keamanan desain. Rujukan inti: [S1] (Sec. 7/11), [S3] (Bab 10–11), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor keamanan $n_s$, jarak antar-baut $d_{\text{baut}}$ (m), jumlah baut sisi tarik $n_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{baut}} = \frac{n_s M_g}{n_t \, d_{\text{baut}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun perhitungan lengkap gaya baut jangkar untuk dudukan turbin portabel dengan $M_g = 600\,\text{N}\cdot\text{m}$, $d_{\text{baut}} = 0,40\,\text{m}$, $n_t = 2$, dan $n_s = 2,0$ → hasil: $F_{\text{baut}} = 1500\,\text{N}$ per baut tarik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis elemen hingga (FEA) pada pelat dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan operasional bagi perhitungan praktis Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung beban baut hanya dari gaya geser berat mesin tanpa memasukkan kopel tarik-tekan akibat $M_g$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum: Mengira Momen Giroskopik Muncul tanpa Presesi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklarifikasi miskonsepsi paling sering terjadi di kelas dan lapangan: membedakan translasi murni, percepatan spin murni, rotasi sejajar sumbu, dan presesi sejati.</p>

  <details>
  <summary><h3>A. Translasi Murni Poros Berputar tidak Menimbulkan Kopel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa memindahkan giroskop lurus ke samping atau naik-turun tanpa memiringkannya tidak menghasilkan reaksi giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan secara vektor bahwa translasi linear menjaga orientasi vektor $\mathbf{H}_s$ tetap sejajar sehingga $\dot{\mathbf{H}}_G = \mathbf{0}$.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis gerak translasi lurus berkecepatan konstan maupun dipercepat pada roda gila seimbang; gaya inersia $m\mathbf{a}_G$ memang muncul, tetapi tidak ada kopel giroskopik $\boldsymbol{\Omega}_p \times \mathbf{H}_s$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut presesi $\boldsymbol{\Omega}_p = \mathbf{0}$, percepatan linear $\mathbf{a}_G \neq \mathbf{0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\boldsymbol{\Omega}_p = \mathbf{0} \implies \mathbf{M}_g = \mathbf{0} \times \mathbf{H}_s = \mathbf{0}$ (hanya muncul gaya reaksi linear $F = ma_G$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor listrik berputar $3600\,\text{rpm}$ diangkat lurus ke atas oleh lift yang dipercepat $2\,\text{m/s}^2$. Tentukan besar gaya vertikal tambahan dan besar kopel giroskopik pada baut dudukannya → hasil: tambahan gaya vertikal $2m\,\text{N}$, kopel giroskopik $= 0\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku bila pusat massa tepat di sumbu putar dan dudukan tidak mengalami lenturan angular.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman dasar definisi $\mathbf{M}_g = \boldsymbol{\Omega}_p \times \mathbf{H}_s$ dari Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semakin cepat kereta lurus melaju, semakin besar momen giroskopik rodanya padahal $\Omega_p = 0$ selama lintasan lurus.</p>
  </details>

  <details>
  <summary><h3>B. Rotasi Rangka Sejajar Sumbu Spin (Sudut 0° atau 180°)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gerak oleng kapal dengan poros memanjang tidak membangkitkan kopel giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara perkalian silang bahwa perubahan kecepatan sudut sejajar sumbu putar hanya menghasilkan torsi percepatan sudut aksial $I_s\dot{\omega}_s$.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian silang dua vektor kolinear bernilai nol; contoh pada kapal berporos longitudinal saat rolling dan bor tangan saat diputar searah sumbu mata bor. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut antara $\boldsymbol{\Omega}_p$ dan $\boldsymbol{\omega}_s$ bernilai $\gamma = 0^\circ$ atau $180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$|\mathbf{M}_g| = I_s \omega_s \Omega_p \sin\gamma = 0$ ketika $\gamma \in \{0^\circ, 180^\circ\}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cakram gerinda yang berputar $10.000\,\text{rpm}$ berada di mesin yang diputar sejajar porosnya dengan laju $2\,\text{rad/s}$. Hitung komponen kopel giroskopik dan bedakan dari torsi inersia spin jika $\dot{\omega}_s = 0$ → hasil: kopel giroskopik $= 0\,\text{N}\cdot\text{m}$; torsi inersia spin $= 0\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika rotor memiliki ketidakseimbangan massa, gaya sentrifugal tetap muncul namun bukan kopel giroskopik.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali hasil Bab 7.A (rolling kapal) dan Bab 7.D (steering turbin vertikal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\mathbf{M}_g = I_s \omega_s \Omega_p$ tanpa faktor $\sin\gamma$ ketika sumbu presesi dan spin tidak tegak lurus.</p>
  </details>

  <details>
  <summary><h3>C. Percepatan dan Perlambatan Spin Murni pada Poros Tetap</h3></summary>
  <p><strong>Catatan:</strong> Membedakan torsi motor penggerak $I_s \alpha$ dari momen giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tegangan puntir poros akibat percepatan sudut spin dari tegangan lentur akibat kopel giroskopik.</p>
  <h4>Poin bahasan</h4>
  <p>Saat rotor dihidupkan atau direm pada bantalan diam di tanah, sumbu putar tidak berubah arah; hanya besar $|\mathbf{H}_s|$ yang berubah sehingga timbul torsi aksial $\mathbf{M} = I_s \dot{\omega}_s \mathbf{e}_s$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Percepatan sudut spin $\alpha_s = \dot{\omega}_s$ ($\text{rad/s}^2$), torsi aksial $T = I_s \alpha_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{\mathbf{H}}_s = I_s \dot{\omega}_s \mathbf{e}_s$ (arah sejajar poros, murni puntir, bukan lentur giroskopik).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roda gila ($I_s = 4,0\,\text{kg}\cdot\text{m}^2$) dipercepat dari diam ke $1200\,\text{rpm}$ dalam $5\,\text{s}$ di lantai laboratorium tetap. Hitung torsi aksial motor dan jelaskan mengapa kopel giroskopiknya nol → hasil: $\alpha_s = 25{,}13\,\text{rad/s}^2$, $T = 100{,}53\,\text{N}\cdot\text{m}$, kopel giroskopik $= 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan dudukan kaku tanpa getaran torsi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pembedaan komponen vektor pada persamaan umum Euler Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut hentakan torsi pengereman mendadak sebagai 'hentakan giroskopik' padahal sifatnya murni inersia rotasi planar.</p>
  </details>

  <details>
  <summary><h3>D. Daftar Periksa Diagnostik Tiga Syarat Munculnya Kopel Giroskopik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat uji cepat sebelum melakukan perhitungan dinamika mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi tiga syarat mutlak: (1) $I_s \gt  0$ dan $\omega_s \neq 0$, (2) $\Omega_p \neq 0$, dan (3) $\sin\gamma \neq 0$.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan checklist tiga syarat pada enam skenario industri (gerinda tangan, blender di atas meja diam, roda kereta lurus, kipas angin berosilasi, rotor helikopter, turbin kapal saat pitching). Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks syarat giroskopik $G = I_s \omega_s \Omega_p \sin\gamma$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kopel giroskopik non-nol $\iff I_s \omega_s \Omega_p \sin\gamma \neq 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Klasifikasikan enam skenario mesin rumah tangga dan industri berikut ke dalam 'muncul kopel giroskopik' atau 'nol kopel giroskopik' beserta penjelasan satu kalimat untuk tiap item → Contoh angka: kipas angin meja ($I_s=0{,}01, \omega_s=120, \Omega_p=0{,}3, \gamma=90^\circ$) → hasil: $M_g=0{,}36\,\text{N}\cdot\text{m}$ (muncul); blender diam dan kereta lurus $= 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Checklist berlaku untuk model benda kaku simetris aksial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat saring wajib sebelum mengerjakan studi kasus Bab 13 dan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pemeriksaan apakah sumbu rotor kipas angin meja yang menoleh kiri-kanan memenuhi ketiga syarat (ya, $\gamma = 90^\circ$).</p>
  </details>

  <details>
  <summary><h3>E. Efek Ketidakseimbangan Dinamis vs Efek Giroskopik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan getaran sinkron $1\times$ rpm akibat eksentrisitas massa dari kopel presesi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda fisik dan frekuensi gaya ketidakseimbangan rotor dari momen giroskopik.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidakseimbangan massa menghasilkan gaya radial berputar dengan frekuensi $\omega_s$ yang selalu ada meski dudukan diam; kopel giroskopik muncul hanya saat sumbu spin berubah arah dan frekuensinya mengikuti laju presesi $\Omega_p$. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas massa $e$ (m), gaya sentrifugal tak-seimbang $F_u = m e \omega_s^2$ (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketidakseimbangan: $F_u = m e \omega_s^2$ (sebanding $\omega_s^2$, muncul saat $\Omega_p = 0$). Giroskopik: $M_g = I_s \omega_s \Omega_p$ (sebanding $\omega_s^1$, nol saat $\Omega_p = 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rotor diuji di atas pondasi beton tetap dan bergetar kuat pada frekuensi putarnya. Tentukan apakah penyetimbangan dinamis atau pengurangan laju presesi yang menyelesaikan masalah tersebut → Contoh angka: $m=10\,\text{kg}, e=0{,}05\,\text{mm}, \omega_s=314\,\text{rad/s}$ → hasil: $F_u \approx 49{,}3\,\text{N}$ (solusi: penyetimbangan dinamis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur penyeimbangan dua bidang (two-plane balancing).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah paham sebelum masuk ke bab getaran rotor (Bab 12).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan penyeimbang massa dengan harapan menghilangkan kopel giroskopik saat rotor berpresesi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Hubungan Momen Giroskopik dengan Getaran Rotor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan secara sekilas dampak kopel giroskopik terhadap pergeseran frekuensi pribadi rotor (forward vs backward whirl) tanpa menggantikan buku dinamika rotor penuh.</p>

  <details>
  <summary><h3>A. Mekanisme Kopling Giroskopik saat Poros Melentur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa lenturan cakram rotor di ujung poros menciptakan perubahan arah sumbu spin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana defleksi sudut $\theta_x, \theta_y$ cakram rotor memicu kopel giroskopik yang mengubah kekakuan efektif sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Saat poros melentur ketika berputar (whirling), bidang cakram tidak lagi sejajar sumbu awal; kemiringan sudut tersebut berputar sehingga membangkitkan kopel giroskopik sebanding dengan $-I_s \omega_s \dot{\theta}$. Rujukan inti: [S7] (Bab 3–4, diagram Campbell), [S9] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kemiringan cakram $\theta_x, \theta_y$ (rad), kekakuan lentur poros $k_{\theta}$ ($\text{N}\cdot\text{m/rad}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Matriks giroskopik bersifat miring-simetris (skew-symmetric): $I_t \ddot{\theta}_x + I_s \omega_s \dot{\theta}_y + k_\theta \theta_x = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan secara fisis mengapa cakram yang berada tepat di tengah simetri poros (nodal slope $\theta = 0$) hampir tidak merasakan efek giroskopik dibandingkan cakram di dekat tumpuan atau kantilever → Contoh angka: $I_s=0{,}1, \omega_s=300, \dot{\theta}=0{,}5\,\text{rad/s}$ → hasil: kopel $15\,\text{N}\cdot\text{m}$ di kantilever ($0$ di nodal simetri).</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas tingkat pengantar; penurunan matriks elemen hingga balok Timoshenko-rotor berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi pemahaman diagram Campbell di subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua cakram rotor di tengah bentang menerima efek giroskopik sama kuatnya dengan cakram kantilever.</p>
  </details>

  <details>
  <summary><h3>B. Forward Whirl dan Backward Whirl pada Diagram Campbell</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pemisahan dua cabang frekuensi pribadi akibat putaran rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca kurva frekuensi pribadi terhadap kecepatan putar (diagram Campbell) dan membedakan efek kaku (stiffening) pada forward whirl.</p>
  <h4>Poin bahasan</h4>
  <p>Saat whirl searah putaran spin (forward whirl), kopel giroskopik bertindak seperti pegas tambahan yang menaikkan frekuensi pribadi; saat berlawanan arah (backward whirl), kopel giroskopik melunakkan sistem dan menurunkan frekuensi pribadi. Rujukan inti: [S7] (Bab 3–4, diagram Campbell), [S9] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan putar $\omega_s$, frekuensi pribadi whirl $\omega_w$, rasio $I_s/I_t$ (positif terbesar pada cakram tipis).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk cakram tipis ($I_s \gt  I_t$): pada forward whirl $\omega_w$ naik seiring $\omega_s$; pada backward whirl $\omega_w$ turun seiring $\omega_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sketsa diagram Campbell kualitatif dengan satu garis eksitasi sinkron $1\times$ ($\omega = \omega_s$) dan tunjukkan titik potong kecepatan kritis forward dan backward → Contoh angka: $f_0=50\,\text{Hz}$ pada $3000\,\text{rpm}$ → hasil: cabang forward $54\,\text{Hz}$ ($+8\%$), backward $46\,\text{Hz}$ ($-8\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membaca kurva pengantar untuk satu cakram rotor kaku pada poros lentur.</p>
  <h4>Keterkaitan</h4>
  <p>Merujuk ke Giancarlo Genta untuk penurunan analitik lengkap eigenproblem rotor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan kritis rotor selalu konstan tidak bergantung pada kecepatan putar seperti getaran balok diam.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa Cakram Tipis Memiliki Efek Stiffening Lebih Kuat</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rasio inersia $I_s / I_t$ terhadap lebarnya pemisahan cabang Campbell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan efek giroskopik antara rotor cakram tipis (kipas/roda gila) dan rotor silinder panjang (poros turbin).</p>
  <h4>Poin bahasan</h4>
  <p>Pada cakram tipis $I_s / I_t \approx 2$ sehingga pemisahan forward-backward sangat lebar; pada silinder panjang ($h \gg R$) rasio $I_s / I_t \ll 1$ sehingga efek giroskopik lemah. Rujukan inti: [S7] (Bab 3–4, diagram Campbell), [S9] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio aspek panjang-terhadap-diameter rotor $h/D$, rasio inersia $I_s / I_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk silinder pejal seragam: $\frac{I_s}{I_t} = \frac{6 R^2}{3 R^2 + h^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio $I_s / I_t$ untuk roda gila ($R=0,25\,\text{m}, h=0,04\,\text{m}$) dibandingkan rotor motor panjang ($R=0,08\,\text{m}, h=0,50\,\text{m}$) → hasil: roda gila $I_s/I_t = 1{,}983$; rotor motor panjang $I_s/I_t = 0{,}143$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kopling giroskopik antar-bilah fleksibel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas kembali parameter geometri dari Bab 1.C dalam konteks getaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan rotor generator panjang dan ramping mengalami pemisahan Campbell selebar roda gila tipis.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Matriks Giroskopik vs Matriks Redaman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa suku kecepatan giroskopik tidak membuang energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sifat miring-simetris matriks $[\mathbf{G}]^T = -[\mathbf{G}]$ dari sifat simetris positif matriks redaman $[\mathbf{C}]$.</p>
  <h4>Poin bahasan</h4>
  <p>Suku $[\mathbf{G}]\dot{\mathbf{q}}$ proporsional dengan kecepatan namun daya totalnya $\dot{\mathbf{q}}^T [\mathbf{G}] \dot{\mathbf{q}} = 0$, berbeda dari redaman viskos yang selalu mendisipasi energi mekanis menjadi panas. Rujukan inti: [S7] (Bab 3–4, diagram Campbell), [S9] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks massa $[\mathbf{M}]$, matriks giroskopik $[\mathbf{G}]$, matriks redaman $[\mathbf{C}]$, matriks kekakuan $[\mathbf{K}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$[\mathbf{M}]\ddot{\mathbf{q}} + ([\mathbf{C}] + \omega_s[\mathbf{G}])\dot{\mathbf{q}} + [\mathbf{K}]\mathbf{q} = \mathbf{F}(t)$, dengan $[\mathbf{G}]^T = -[\mathbf{G}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi secara aljabar untuk vektor 2D $\dot{\mathbf{q}} = [u, v]^T$ bahwa $\dot{\mathbf{q}}^T \begin{bmatrix}0 & g \\ -g & 0\end{bmatrix} \dot{\mathbf{q}} = 0$ → hasil: $guv - guv = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar aljabar matriks ringkas; tidak membahas penyelesaian nilai eigen kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan pembuktian daya nol kopel giroskopik di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suku $\omega_s[\mathbf{G}]\dot{\mathbf{q}}$ dapat meredam amplitudo getaran seperti peredam viskos.</p>
  </details>

  <details>
  <summary><h3>E. Batas Pembahasan Getaran dan Rujukan ke Rotordynamics</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara buku pengantar giroskop dan buku dinamika rotor lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca memahami topik rotordynamics mana yang harus dilanjutkan pada buku khusus getaran rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Ringkasan batas bahasan: tidak menurunkan model Jeffcott fleksibel lengkap, ketidakstabilan oil-whirl bantalan luncur, maupun respon tak-linier rotor retak. Rujukan inti: [S7] (Bab 3–4, diagram Campbell), [S9] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan lanjut dinamika rotor lentur: Genta (2005/2007), Bab 3–5 (model Jeffcott dan ketidakstabilan <em>oil-whirl</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas numerik kelayakan rotor kaku ($r = \omega_s/\omega_{cr,1} \le 0,7$ dan ISO 21940-11) dibahas khusus di Bab 18.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi tiga gejala lapangan (misalnya oil-whirl, resonansi sinkron $1\times$, presesi bantalan) yang termasuk versus berada di luar cakupan buku ini → Contoh klasifikasi: *oil-whirl* dan resonansi sinkron $1\times$ masuk *rotordynamics* lanjutan (Genta); presesi bantalan kaku masuk Buku 57.</p>
  <h4>Batas Cakupan</h4>
  <p>Rujukan lintas buku tanpa mengulang penurunan persamaan getaran lentur kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 18 mengenai batas model giroskop kaku pada kecepatan sangat tinggi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus kaku Bab 3–5 pada poros yang beroperasi jauh di atas kecepatan kritis pertamanya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Roda Sepeda, Rotor Helikopter, dan Meja Giroskop</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan intuisi dan perhitungan pada tiga objek peraga nyata yang paling akrab di laboratorium dan lapangan: roda sepeda yang digantung, bilah rotor helikopter, serta meja uji giroskopik.</p>

  <details>
  <summary><h3>A. Demonstrasi Roda Sepeda yang Digantung Satu Sisi Tali</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tuntas eksperimen klasik fisika-mesin di ruang kuliah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju presesi roda sepeda yang digantung pada satu ujung porosnya dan memprediksi arah putarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Momen gravitasi terhadap titik gantung tali $M = mg\ell$, aproksimasi distribusi massa di pelek dan ban luar ($I_s \approx m_{\text{pelek}} R^2$), serta pengamatan jatuhnya sedikit sudut saat dilepas (nutasi). Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa roda $m$ (kg), jarak tali ke pusat massa $\ell$ (m), jari-jari luar $R$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Omega_p \approx \frac{mg\ell}{(m_{\text{pelek}} R^2)\omega_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roda sepeda bermassa total $1,6\,\text{kg}$ (pelek+ban $1,2\,\text{kg}$ di $R=0,33\,\text{m}$) digantung sejauh $\ell=0,08\,\text{m}$ dan diputar tangan $300\,\text{rpm}$. Hitung laju presesi $\Omega_p$ dalam rad/s dan waktu satu putaran penuh → hasil: $I_s \approx 0{,}1307\,\text{kg}\cdot\text{m}^2$, $\Omega_p=0{,}306\,\text{rad/s}$ ($T_p \approx 20{,}54\,\text{s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan gesekan puntir tali dan hambatan udara pada jari-jari roda.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan konsep Bab 1, 2, 3, dan 4 ke dalam satu eksperimen mudah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus cakram pejal $\frac{1}{2}mR^2$ untuk roda sepeda padahal sebagian besar massanya terkonsentrasi di tepi pelek.</p>
  </details>

  <details>
  <summary><h3>B. Simulasi Kualitatif Kopel pada Rotor Helikopter Berbilah Kaku</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa presesi memengaruhi respons kendali helikopter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pergeseran sudut fasa $90^\circ$ antara torsi aerodinamis dan puncak ayunan bilah rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan rotor tanpa engsel (hingeless/teetering) dengan rotor berengsel flapping; penjelasan singkat bagaimana swashplate menerapkan pitch maksimum di sisi samping untuk membuat helikopter menunduk ke depan. Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut azimuth bilah $\psi$, sudut fasa input-respons $\approx 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rotor berlawanan arah jarum jam (dilihat dari atas): torsi pitching ke depan memerlukan gaya angkat lebih besar di posisi kanan ($\psi = 90^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buat diagram lingkaran tampak atas rotor helikopter dan tandai posisi pitch maksimum, kecepatan flapping puncak, dan defleksi bidang ujung bilah tertinggi → Contoh angka: rotor $360\,\text{rpm}$, input pitch maksimum di $\psi=90^\circ$ (kanan) menghasilkan puncak ayunan di $\psi=180^\circ$ (depan) → hasil: jeda $90^\circ$ setara $0{,}042\,\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas konseptual saja; dinamika elastis bilah dan aerodinamika helikopter berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pengantar dari Bab 8.E secara lebih terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan sudut fasa tepat $90^\circ$ pada semua helikopter; pada rotor dengan engsel offset sudutnya sedikit kurang dari $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Pengukuran di Meja Giroskop Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan pengambilan data untuk memverifikasi rumus $M = I_s\omega_s\Omega_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol praktikum yang mengukur $M$, $\omega_s$, dan $\Omega_p$ dengan tachometer dan stopwatch/encoder.</p>
  <h4>Poin bahasan</h4>
  <p>Tahapan penyeimbangan beban lawan (counterweight), variasi massa beban uji $m_b$ di lengan $\ell_b$, pencatatan kecepatan spin awal dan akhir untuk memperhitungkan peluruhan gesekan. Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa beban uji $m_b$ (kg), lengan torsi $\ell_b$ (m), rata-rata kecepatan spin $\bar{\omega}_s = (\omega_1 + \omega_2)/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{s,\text{eksperimen}} = \frac{m_b g \ell_b}{\bar{\omega}_s \Omega_p}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada percobaan dengan beban $m_b = 0,20\,\text{kg}$ di $\ell_b = 0,15\,\text{m}$, putaran awal $2400\,\text{rpm}$ dan akhir $2200\,\text{rpm}$ selama waktu satu putaran presesi penuh $T_p = 12,5\,\text{s}$, hitung nilai eksperimen $I_s$ → hasil: $I_{s,\text{eks}} = 0{,}00243\,\text{kg}\cdot\text{m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan koreksi ketidakpastian pengukuran jika gesekan bantalan cukup besar.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis ralat pada subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur $\omega_s$ hanya di awal percobaan saat rotor cepat melambat karena gesekan udara.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Galat Eksperimen dan Ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber penyimpangan hasil laboratorium dari prediksi teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung persen galat relatif dan memetakan kontribusi ketidakpastian dari pembacaan $\omega_s$, $T_p$, dan massa gimbal.</p>
  <h4>Poin bahasan</h4>
  <p>Propagasi ralat linier untuk $I_s = M / (\omega_s \Omega_p)$, pengaruh inersia gimbal dalam yang ikut berputar saat presesi, serta torsi gesek engsel vertikal yang menahan laju presesi. Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif $\delta I_s / I_s$, ketidakpastian alat ukur $\Delta m_b, \Delta \omega_s, \Delta T_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\Delta I_s}{I_s} \approx \sqrt{\left(\frac{\Delta M}{M}\right)^2 + \left(\frac{\Delta \omega_s}{\omega_s}\right)^2 + \left(\frac{\Delta T_p}{T_p}\right)^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung ketidakpastian gabungan jika $\Delta M/M = 1\%$, $\Delta \omega_s/\omega_s = 2\%$, dan $\Delta T_p/T_p = 3\%$, lalu bandingkan dengan galat sistematis akibat gesekan → hasil: $\Delta I_s/I_s = \sqrt{14} \approx 3{,}74\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ketidakpastian kuadrat terkecil sederhana tanpa analisis regresi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan klaim verifikasi rumus pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih $5\%$ semata kesalahan praktikan padahal torsi gesek bantalan selalu menurunkan laju presesi terukur.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis Tiga Kasus: Kesamaan Prinsip, Perbedaan Skala</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tiga sistem nyata dalam satu peta parameter terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan orde besar momentum sudut $H_s$, torsi, dan laju presesi ketiga sistem dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang nilai $H_s$ dari roda sepeda ($\sim 1\text{–}10\,\text{N}\cdot\text{m}\cdot\text{s}$), giroskop meja ($\sim 0,1\text{–}2$), hingga rotor helikopter ($\sim 10^4\text{–}10^5$). Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio skala $\Omega_p / \omega_s$ untuk tiap sistem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh sistem memenuhi prinsip tunggal $\mathbf{M} = \boldsymbol{\Omega}_p \times \mathbf{H}_s$ selama kondisi spin tinggi terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lengkapi tabel pembanding orde besar $I_s$, $\omega_s$, $H_s$, dan $\Omega_p$ untuk ketiga objek peraga serta tentukan objek mana yang paling peka terhadap redaman udara → hasil: roda sepeda ($\sim 4$), giroskop meja ($\sim 0{,}8$), rotor helikopter ($\sim 5\times 10^4\,\text{N}\cdot\text{m}\cdot\text{s}$); roda sepeda paling peka terhadap redaman udara.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan lintas kasus sebelum masuk ke bank latihan hitung terstruktur di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian aplikasi pengamatan sebelum latihan mandiri dan topik lanjutan (Bab 14–18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan pengaruh hambatan udara dan kelenturan bilah helikopter dengan ketangguhan roda meja laboratorium.</p>
  </details>

  <details>
  <summary><h3>F. Proyek Mini: Rancangan Peraga Giroskop Sederhana yang Aman</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan keselamatan mekanis jika pembaca membuat peraga meja sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas kecepatan putar aman, penyeimbangan dasar, dan pelindung tepi untuk rotor peraga.</p>
  <h4>Poin bahasan</h4>
  <p>Keamanan energi kinetik rotasi $T = \frac{1}{2}I_s\omega_s^2$, bahaya tepi tajam/jeruji terbuka, pengencangan mur poros berulir berlawanan arah putar agar tidak terlepas. Rujukan inti: [S1] (Sec. 7/11), [S4] (Bab 14), [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik rotasi $T$ (J), kecepatan tangensial tepi $v_t = \omega_s R$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T = \frac{1}{2} I_s \omega_s^2$; batasi kecepatan tepi rotor rakitan mahasiswa agar tetap jauh di bawah batas kekuatan lelah material.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi kinetik rotasi roda sepeda berputar $600\,\text{rpm}$ ($I_s = 0,13\,\text{kg}\cdot\text{m}^2$) dan evaluasi risiko kontak langsung → hasil: $T = 256{,}6\,\text{J}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Panduan keselamatan peraga pendidikan dasar, bukan standar uji ledak rotor industri (burst test).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan budaya keselamatan Teknik Mesin di seluruh proyek peraga.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan motor bor berkecepatan tinggi tanpa pengaman poros pada rotor buatan tangan yang belum seimbang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Menghitung Laju Presesi dan Kopel Giroskopik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan lokakarya perhitungan bertingkat untuk menguasai konversi satuan, penyelesaian rumus langsung maupun terbalik, serta analisis arah vektor tanpa kesalahan tanda.</p>

  <details>
  <summary><h3>A. Level 1: Hitungan Langsung Presesi Tunak Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian substitusi satuan SI dan urutan perkalian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan lima variasi soal hitungan langsung $\Omega_p = M / (I_s\omega_s)$ dengan galat kurang dari $1\%$.</p>
  <h4>Poin bahasan</h4>
  <p>Soal-soal variasi satuan input (rpm, kgf·m, mm, gram) dengan target keluaran rad/s, derajat/s, dan rpm presesi. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3B), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter input $m, R, k, N_{\text{rpm}}, \ell$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Omega_p = \frac{mg\ell}{I_s (2\pi N/60)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung waktu untuk satu putaran presesi penuh $T_p = 2\pi/\Omega_p$ dari cakram pejal baja ($m=3,0\,\text{kg}, R=0,10\,\text{m}, \ell=0,07\,\text{m}$) yang berputar $4500\,\text{rpm}$ → hasil: $\Omega_p = 0{,}2914\,\text{rad/s}$, $T_p = 21{,}56\,\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Seluruh soal berada pada sudut kemiringan $\theta = 90^\circ$ dan bebas gesekan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci keterampilan hitung dasar dari Bab 1 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah jarak lengan $\ell$ dari cm ke m sehingga hasil meleset faktor $100$.</p>
  </details>

  <details>
  <summary><h3>B. Level 2: Mencari Momen Inersia atau Kecepatan Spin Minimum</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus presesi untuk kebutuhan perancangan awal (sizing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan ukuran rotor ($I_s$ atau jari-jari $R$) agar laju presesi tidak melampaui batas tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Soal desain terbalik: diberikan torsi maksimum $M$ dan batas laju presesi $\Omega_{p,\max}$, tentukan $I_s$ atau $N_{\text{rpm}}$ minimum yang diperlukan. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3B), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas desain $\Omega_{p,\max}$, diameter maksimum $D_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{s,\min} = \frac{M}{\omega_s \Omega_{p,\max}}$; untuk cakram pejal $R_{\min} = \left(\frac{2 I_{s,\min}}{\pi \rho h}\right)^{1/4}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Desain rotor cakram pejal aluminium ($\rho = 2700\,\text{kg/m}^3$, tebal $h=0,02\,\text{m}$) yang berputar $3000\,\text{rpm}$ agar di bawah torsi $0,8\,\text{N}\cdot\text{m}$ laju presesinya tidak melampaui $0,4\,\text{rad/s}$ → hasil: $I_{s,\min} = 0{,}00637\,\text{kg}\cdot\text{m}^2$, $R_{\min} = 9{,}31\,\text{cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kekuatan tegangan sentrifugal material rotor belum dimasukkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori presesi dengan pemilihan dimensi konstruksi mekanikal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar kuadrat bukan akar pangkat empat saat menyelesaikan $R$ dari $I_s = \frac{1}{2}(\pi R^2 h \rho) R^2$.</p>
  </details>

  <details>
  <summary><h3>C. Level 3: Presesi Miring dengan Dua Akar Kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemakaian persamaan lengkap $\Omega_p$ pada gasing bersudut $\theta \neq 90^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua akar presesi lambat dan cepat serta menguji batas $\omega_{s,\min}$.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah numerik menyelesaikan persamaan kuadrat $a\Omega_p^2 + b\Omega_p + c = 0$, membandingkan akar lambat dengan rumus aproksimasi, dan menghitung selisih persentase keduanya. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3B), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien $a = I_t\cos\theta$, $b = -I_s\omega_s$, $c = mg\ell$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berlaku untuk $0^\circ \lt \theta \lt 90^\circ$ ($\cos\theta \gt 0$): $\Omega_{p1,2} = \frac{I_s\omega_s \pm \sqrt{(I_s\omega_s)^2 - 4 I_t mg\ell \cos\theta}}{2 I_t \cos\theta}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $I_s = 6\times 10^{-4}$, $I_t = 4\times 10^{-4}\,\text{kg}\cdot\text{m}^2$, $m=0,3\,\text{kg}$, $\ell=0,05\,\text{m}$, dan $\theta=45^\circ$, hitung $\omega_{s,\min}$ dan cari kedua akar ketika $\omega_s = 2\omega_{s,\min}$ → hasil: $\omega_{s,\min} = 21{,}5\,\text{rad/s}$; pada $2\omega_{s,\min}$, $\Omega_{p1} \approx 6{,}11\,\text{rad/s}$, $\Omega_{p2} \approx 85{,}12\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kontak titik sempurna tanpa gesekan slip ujung gasing.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam penguasaan Bab 3.B dan Bab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada suku $-I_t\Omega_p\cos\theta$ saat memindahkan suku ke satu ruas.</p>
  </details>

  <details>
  <summary><h3>D. Level 4: Latihan Terpadu Kendaraan, Kapal, dan Pesawat</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan berpindah konteks sumbu pandang lintas aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan tiga soal beruntun (sepeda motor, kapal pitching, pesawat yawing) lengkap dengan arah kopel reaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi perhitungan magnitudo dan penentuan arah (haluan naik/turun, beban ban luar/dalam) dalam satu sesi uji mandiri. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3B), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda vektor pada masing-masing kerangka kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan prosedur tiga langkah Bab 5.C untuk setiap kendaraan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kapal memiliki turbin $H_s = 3,6\times 10^5\,\text{N}\cdot\text{m}\cdot\text{s}$ berputar searah jarum jam dari buritan. Hitung $M_{g,\max}$ dan arah belok haluan saat bagian haluan sedang turun tercepat dengan $\phi_0 = 5^\circ$ dan $T = 10\,\text{s}$ → hasil: $M_{g,\max} = 19{,}74\,\text{kN}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan idealisasi kaku pengantar dari Bab 6–8.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterpaduan seluruh bab aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa asumsi sudut pandang dari soal mobil langsung ke soal kapal tanpa memeriksa ulang posisi depan-belakang pengamat.</p>
  </details>

  <details>
  <summary><h3>E. Protokol Verifikasi Silang Jawaban Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara mendeteksi kesalahan besar (order-of-magnitude) secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai tiga uji cepat: dimensi satuan, kasus batas ($\omega_s \to \infty \implies \Omega_p \to 0$), dan batas energi/gaya.</p>
  <h4>Poin bahasan</h4>
  <p>Metode pembulatan ilmiah untuk estimasi mental sebelum menekan kalkulator serta pemeriksaan tanda vektor dengan aturan tangan kanan ganda. Rujukan inti: [S1] (Sec. 7/11), [S2] (Sec. 18.3B), [S4] (Bab 14).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi pembulatan estimasi mental ($\pm 15\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas asimtotik: jika $\omega_s$ digandakan, pastikan $\Omega_p$ turun menjadi separuh dan $M_g$ (presesi paksa) naik dua kali lipat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa hasil seorang mahasiswa yang melaporkan laju presesi gasing meja sebesar $450\,\text{rad/s}$ ketika $\omega_s = 100\,\text{rad/s}$. Jelaskan mengapa angka tersebut langsung mencurigakan → hasil: $\Omega_p = 450 \gt \omega_s = 100\,\text{rad/s}$ ($4{,}5\times$), melanggar asumsi giroskop cepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan simulasi numerik untuk sistem non-linier.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sesi latihan Bab 14 sebelum masuk ke singularitas mekanis Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin angka kalkulator tanpa mengecek kewajaran orde besar maupun arah fisisnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Gimbal Terkunci (Gimbal Lock) dan Hilangnya Derajat Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah singularitas kinematis gimbal lock pada sudut Euler ketika dua sumbu gimbal sejajar, baik secara geometris, matriks transformasi, maupun dampaknya pada instrumen fisik.</p>

  <details>
  <summary><h3>A. Pengertian Geometris Sejajarnya Dua Sumbu Gimbal</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan mengapa satu derajat kebebasan rotasi hilang seketika pada pitch $\pm 90^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan dengan sketsa tiga cincin gimbal mengapa memutar gimbal luar dan gimbal dalam menghasilkan putaran sumbu yang sama saat sudut pitch mencapai $90^\circ$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada urutan rotasi yaw–pitch–roll ($Z\text{-}Y\text{-}X$), ketika sudut pitch $\theta = \pm 90^\circ$, sumbu gimbal yaw luar menjadi sejajar dengan sumbu spin/roll dalam sehingga gerak rotasi kehilangan satu sumbu independen. Rujukan inti: [S5] (Bab 4–5, sudut Euler), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut Euler $(\psi, \theta, \phi)$, singularitas pada $\theta = \pm \pi/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $\theta = \pi/2$, variasi $d\psi$ dan $d\phi$ hanya menggerakkan sumbu yang sama ($\psi + \phi$ atau $\psi - \phi$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rakit urutan rotasi $(0^\circ, 90^\circ, 30^\circ)$ dan $(20^\circ, 90^\circ, 10^\circ)$ pada sketsa tiga sumbu dan buktikan kedua konfigurasi menghasilkan orientasi akhir yang sama → hasil: kedua urutan menghasilkan sudut total roll-yaw identik ($30^\circ$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mekanisme gimbal keempat (redundant gimbal) secara terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep derajat kebebasan gimbal dari Bab 1.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gimbal lock terjadi karena benturan mekanis antar-cincin padahal ia adalah sifat matematis-kinematis urutan tiga sumbu Euler.</p>
  </details>

  <details>
  <summary><h3>B. Analisis Matriks Kinematika Sudut Euler pada Titik Singular</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara aljabar mengapa laju sudut gimbal meledak menuju tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan matriks Jacobian hubungan $(\dot{\psi}, \dot{\theta}, \dot{\phi})$ dengan kecepatan sudut bodi $(\omega_x, \omega_y, \omega_z)$ dan mencari determinannya.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan hubungan $\boldsymbol{\omega} = \mathbf{J}(\theta)[\dot{\psi}, \dot{\theta}, \dot{\phi}]^T$, determinan $\det(\mathbf{J}) = \cos\theta$, dan ledakan kecepatan $\dot{\psi} \propto 1/\cos\theta$ saat $\theta \to 90^\circ$. Rujukan inti: [S5] (Bab 4–5, sudut Euler), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Jacobian $\det(\mathbf{J}) = \cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\det\begin{bmatrix} -\sin\theta & 0 & 1 \\ \cos\theta\sin\phi & \cos\phi & 0 \\ \cos\theta\cos\phi & -\sin\phi & 0 \end{bmatrix} = \cos\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kecepatan sudut putar gimbal luar $\dot{\psi}$ yang dibutuhkan untuk mengikuti laju yaw kecil $0,1\,\text{rad/s}$ ketika sudut pitch $\theta = 85^\circ$ lalu bandingkan saat $\theta = 89,9^\circ$ → hasil: $\theta=85^\circ \implies \dot{\psi} \approx 1{,}15\,\text{rad/s}$; $\theta=89{,}9^\circ \implies \dot{\psi} \approx 57{,}3\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan urutan rotasi 3-2-1 standar penerbangan; urutan lain seperti 3-1-3 mengalami singularitas di $\theta = 0^\circ, 180^\circ$.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan analitis bagi masalah cakrawala buatan Bab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap invers matriks $\mathbf{J}^{-1}$ aman diintegrasikan numerik dekat $\theta = 90^\circ$.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Gimbal Lock pada Instrumen Navigasi Mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena 'tumbling' pada indikator sikap pesawat saat manuver ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa cakrawala buatan dan indikator arah mengalami lonjakan bacaan hebat saat sudut menanjak mendekati vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Karena gimbal luar dipaksa berputar sangat cepat ($\dot{\psi} \to \infty$) namun terbatasi torsi motor atau inersia cincin, torsi reaksi besar memicu presesi keras yang mengacaukan orientasi rotor (tumbling). Rujukan inti: [S5] (Bab 4–5, sudut Euler), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas sudut operasi instrumen klasik (biasanya $\pm 85^\circ$ pada pitch).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika torsi inersia gimbal $I_g \ddot{\psi} \gt  M_{\text{izin}}$, orientasi rotor melenceng secara mendadak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa pesawat aerobatik memasang sakelar pengunci (caging mechanism) pada giroskop mekanis sebelum melakukan manuver looping vertikal → Contoh angka: $I_g\ddot{\psi}=5{,}0\,\text{N}\cdot\text{m} \gt M_{\text{izin}}=2{,}0\,\text{N}\cdot\text{m}$ → hasil: memicu *tumbling* tanpa *caging mechanism*.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya aspek mekanis instrumen; tidak masuk ke sistem AHRS/INS digital.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkaitkan kembali bab instrumen navigasi sederhana (Bab 9).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya kecepatan putar rotor yang rusak saat terjadi gimbal lock, padahal sumbernya adalah lonjakan laju putar cincin luar.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Penguncian Gimbal Mekanis vs Solusi Matematis</h3></summary>
  <p><strong>Catatan:</strong> Membedakan solusi fisik (gimbal keempat) dari solusi representasi data (quaternion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kelebihan penambahan satu cincin gimbal redundant melawan penggantian sudut Euler oleh quaternion dalam pemodelan komputer.</p>
  <h4>Poin bahasan</h4>
  <p>Gimbal keempat menjaga $\theta_{\text{inner}} \approx 0^\circ$ dengan motor servo luar; quaternion satuan $q = (q_0, q_1, q_2, q_3)$ menghindari pembagian $\cos\theta$ sama sekali dalam perangkat lunak. Rujukan inti: [S5] (Bab 4–5, sudut Euler), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma quaternion $|q| = \sqrt{q_0^2+q_1^2+q_2^2+q_3^2} = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Representasi quaternion memiliki 4 parameter dengan 1 kendala satuan, bebas dari singularitas koordinat di seluruh ruang rotasi $SO(3)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebutkan satu alasan mekanis mengapa pesawat luar angkasa lama (seperti modul Apollo) tetap menambahkan cincin gimbal keempat meskipun komputer pemandu menggunakan aljabar bebas singularitas → Contoh angka: Euler ($3$ parameter, singular di $\pm 90^\circ$) vs quaternion ($4$ parameter, $|q|=1$) → hasil: bebas singularitas perangkat lunak.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memperkenalkan konsep quaternion tanpa menurunkan perkalian quaternion penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup batas cakupan instrumen navigasi modern dengan rapi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengganti sudut Euler menjadi quaternion di perangkat lunak akan menghilangkan batasan fisik tiga cincin gimbal mekanis.</p>
  </details>

  <details>
  <summary><h3>E. Latihan Identifikasi Singularitas pada Tiga Konfigurasi Mesin</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca mendeteksi risiko hilangnya kebebasan rotasi pada rakitan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dudukan kamera 3-sumbu (gimbal kamera) dan meja uji giroskop terhadap sudut mati operasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Analisis rentang gerak aman (operating envelope) untuk kamera stabilizer drone, antena parabola kapal, dan dudukan giroskop laboratorium. Rujukan inti: [S5] (Bab 4–5, sudut Euler), [S6] (Bab 7).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Margin keamanan sudut terhadap titik singular $\Delta\theta_{\text{margin}} = |90^\circ - \theta_{\max}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rancangan praktis: batasi sudut pitch operasional minimal $10^\circ\text{–}15^\circ$ dari titik singular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu dudukan antena kapal 2-sumbu (azimuth-elevation) melacak satelit tepat di atas kepala (elevasi $90^\circ$). Jelaskan mengapa motor azimuth kewalahan ketika kapal bergeser sedikit melintasi zenit → Contoh angka: elevasi $89^\circ$ dengan laju lintas $0{,}05\,\text{rad/s}$ menuntut azimuth $2{,}86\,\text{rad/s}$ → hasil: jaga margin $10^\circ\text{–}15^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada pencegahan kinematis tingkat pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri ruang ke rekayasa mekanikal sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang dudukan kamera 2-sumbu untuk melacak objek vertikal tepat di atas poros tanpa menyadari munculnya keyhole/singularitas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Presesi Bebas Giroskop Simetris tanpa Momen Luar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sekilas fenomena goyang (wobble) benda simetris yang berputar bebas di udara atau ruang angkasa, membedakan kerucut ruang (space cone) dan kerucut bodi (body cone).</p>

  <details>
  <summary><h3>A. Persamaan Euler untuk Benda Simetris Bebas Torsi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan solusi putaran sumbu spin ketika $\mathbf{M}_O = \mathbf{0}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa kecepatan sudut aksial $\omega_3$ bernilai konstan dan vektor $\boldsymbol{\omega}$ berputar mengitari sumbu simetri.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan persamaan Euler pada sumbu utama $(1,2,3)$ dengan $I_1 = I_2 = I_t$ dan $I_3 = I_s$; karena $M_3=0$, $\dot{\omega}_3 = 0$, sementara $\omega_1, \omega_2$ berosilasi sinusoidal. Rujukan inti: [S5] (Bab 5, torque-free motion), [S9], [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut bodi $(\omega_1, \omega_2, \omega_3)$, frekuensi presesi bodi $\Omega_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Omega_b = \frac{I_s - I_t}{I_t} \omega_3$; solusi: $\omega_1 = \omega_{12}\cos(\Omega_b t)$, $\omega_2 = \omega_{12}\sin(\Omega_b t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cakram dilempar ke udara bebas ($I_s = 2 I_t$) dengan $\omega_3 = 10\,\text{rad/s}$ dan sedikit goyang awal $\omega_{12} = 1\,\text{rad/s}$. Hitung laju presesi vektor $\boldsymbol{\omega}$ relatif terhadap cakram → hasil: $\Omega_b = 10\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tingkat pengantar bebas gesekan udara; tidak membahas redaman aerodinamis maupun efek dissipasi internal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2.E mengenai kekekalan momentum sudut $\mathbf{H}_O$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap benda yang bebas torsi pasti berputar mulus tanpa goyang; goyang muncul bila $\boldsymbol{\omega}$ awal tidak tepat sejajar sumbu utama.</p>
  </details>

  <details>
  <summary><h3>B. Presesi Langsung (Direct) vs Retrograd (Retrograde)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku goyang benda pipih (oblate, seperti cakram/Bumi) dari benda lonjong (prolate, seperti bola football).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah presesi relatif dari tanda rasio $(I_s - I_t)/I_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada benda pipih ($I_s \gt  I_t$), presesi bodi bersifat retrograde (berlawanan arah spin dalam bodi) namun presesi ruang lebih cepat dari spin; pada benda lonjong ($I_s \lt  I_t$), presesi bodi searah spin. Rujukan inti: [S5] (Bab 5, torque-free motion), [S9], [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio bentuk $r = I_s / I_t$; oblate ($r \gt  1$), prolate ($r \lt  1$), bola ($r = 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{d\mathbf{H}}{dt} = \mathbf{0} \implies$ laju presesi inersial $\dot{\psi} = \frac{H_O}{I_t} = \frac{I_s \omega_3}{I_t \cos\theta}$ (berlaku untuk $\theta \neq 90^\circ$, yakni $\cos\theta \neq 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan sifat goyang sebuah piringan frisbee ($I_s/I_t \approx 1,9$) dengan bola rugby ($I_s/I_t \approx 0,4$) jika keduanya berputar dengan $\omega_3$ yang sama → hasil: frisbee (*oblate*, *retrograde*); bola rugby (*prolate*, *direct*).</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas konseptual dan aljabar sederhana; mengabaikan gaya angkat udara pada frisbee.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan pembedaan fisis sebelum masuk ke visualisasi kerucut ruang-bodi di subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi goyang piringan tipis sama dengan frekuensi spinnya.</p>
  </details>

  <details>
  <summary><h3>C. Visualisasi Kerucut Ruang (Space Cone) dan Kerucut Bodi (Body Cone)</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan gerak goyang sebagai gulungan tanpa selip dua buah kerucut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan posisi garis kontak sesaat ($\boldsymbol{\omega}$) di antara kerucut ruang yang diam dan kerucut bodi yang bergulir.</p>
  <h4>Poin bahasan</h4>
  <p>Pada benda pipih ($I_s \gt  I_t$), kerucut bodi berjari-jari lebih besar dan bergulir di luar kerucut ruang; pada benda lonjong ($I_s \lt  I_t$), kerucut bodi bergulir di dalam atau mengelilingi kerucut ruang sesuai sudut $\theta$ dan $\beta$. Rujukan inti: [S5] (Bab 5, torque-free motion), [S9], [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut setengah kerucut bodi $\beta$ (antara $\mathbf{e}_3$ dan $\boldsymbol{\omega}$), sudut setengah kerucut ruang $\gamma$ (antara $\mathbf{H}$ dan $\boldsymbol{\omega}$), sudut $\theta$ (antara $\mathbf{H}$ dan $\mathbf{e}_3$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\tan\beta = \frac{\omega_{12}}{\omega_3}, \qquad \tan\theta = \frac{I_t \omega_{12}}{I_s \omega_3} = \frac{I_t}{I_s}\tan\beta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bola rugby dengan $I_s/I_t = 0,4$ dan $\beta = 20^\circ$, hitung sudut $\theta$ antara sumbu panjang bola dan vektor momentum sudut tetap $\mathbf{H}$ → hasil: $\theta = 42{,}30^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Visualisasi geometris pengantar; animasi digital tidak disertakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri 3D ke pengamatan presesi bebas satelit spin-stabilized.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan sumbu putar sesaat $\boldsymbol{\omega}$ sama dengan sumbu momentum sudut $\mathbf{H}$ saat benda bergoyang.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan Energi Kinetik Rotasi dan Kestabilan Sumbu Utama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat mengapa benda cenderung berputar stabil di sumbu inersia terbesar bila ada disipasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat energi minimum $T = H^2 / (2 I)$ untuk sumbu putar stabil jangka panjang.</p>
  <h4>Poin bahasan</h4>
  <p>Di antara ketiga sumbu utama, sumbu dengan $I_{\max}$ memiliki energi kinetik paling kecil untuk momentum sudut $H$ yang tetap; oleh karena itu satelit lonjong yang mengalami redaman internal dapat berubah menjadi tumbling ujung-ke-ujung. Rujukan inti: [S5] (Bab 5, torque-free motion), [S9], [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi kinetik rotasi $T = \frac{1}{2}\left(\frac{H_1^2}{I_1} + \frac{H_2^2}{I_2} + \frac{H_3^2}{I_3}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada $H = \text{konstan}$, energi minimum dicapai saat seluruh $H$ berada pada sumbu dengan $I = I_{\max}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah balok tipis memiliki $I_1 \lt  I_2 \lt  I_3$. Jelaskan mengapa putaran murni pada sumbu $I_1$ dan $I_3$ stabil tanpa disipasi, tetapi bila ada gesekan internal hanya sumbu $I_3$ yang bertahan → Contoh angka: $H=10, I_1=1, I_2=2, I_3=4$ → hasil: $T_1=50, T_2=25, T_3=12{,}5\,\text{J}$ (sumbu $I_3$ paling stabil).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya ringkasan kualitatif aturan sumbu utama (teorema raket tenis disebut sekilas tanpa pembuktian panjang).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup mekanika benda tegar bebas torsi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira putaran pada sumbu inersia terkecil ($I_1$) selalu stabil meski badan satelit memiliki redaman bahan bakar cair.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Nyata: Chandler Wobble Bumi dan Peluru Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan teori presesi bebas ke fenomena alam dan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan periode presesi bebas teoritis Bumi kaku (~305 hari) dengan periode aktual (~433 hari).</p>
  <h4>Poin bahasan</h4>
  <p>Dengan rasio kepipihan Bumi $(I_s-I_t)/I_t \approx 1/305$, rumus $\Omega_b$ memberi periode goyang 305 hari; elastisitas mantel dan samudra memperpanjangnya menjadi Chandler wobble ~433 hari. Rujukan inti: [S5] (Bab 5, torque-free motion), [S9], [S8].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kepipihan inersia $(I_s - I_t)/I_t$, periode Euler $T_E = 2\pi/\Omega_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_E = \frac{I_t}{I_s - I_t} T_{\text{spin}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung periode presesi bebas Euler sebuah cakram bumi-model jika $T_{\text{spin}} = 1\,\text{hari}$ dan $(I_s - I_t)/I_t = 0,00328$, lalu jelaskan secara singkat mengapa periode pengamatan lebih panjang → hasil: $T_E = 304{,}9\,\text{hari}$ (elastisitas memperpanjangnya ke $\approx 433\,\text{hari}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geofisika atmosfer atau hidrodinamika samudra secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi contoh penutup yang membumi bagi Bab 16 sebelum masuk ke aplikasi kendali aktif di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan presesi ekuinoks Bumi (~26.000 tahun akibat torsi gravitasi Matahari-Bulan) dengan Chandler wobble (~433 hari bebas torsi).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Stabilisasi Giroskopik Benda Tegak Satu Roda Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara sekilas prinsip kerja giroskop kendali momen (Control Moment Gyro / CMG) dan roda reaksi untuk menjaga keseimbangan robot atau kendaraan satu-roda / dua-roda.</p>

  <details>
  <summary><h3>A. Prinsip Pendulum Terbalik yang Distabilkan oleh Kopel Giroskopik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kemiringan kecil diimbangi torsi presesi paksa rotor internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan gerak linierisasi satu sumbu benda tegak dengan tambahan kopel giroskopik CMG.</p>
  <h4>Poin bahasan</h4>
  <p>Model pendulum terbalik bermassa $m$ pada ketinggian $h$: gravitasi menarik jatuh dengan torsi $+mgh\theta$, sedangkan aktuator gimbal memutar rotor berkecepatan tinggi dengan laju $\dot{\alpha}$ untuk memunculkan kopel penyeimbang $-H_s \dot{\alpha}$. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut miring bodi $\theta$ (rad), sudut gimbal $\alpha$ (rad), momentum sudut roda gila $H_s = I_s \omega_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{\text{bodi}}\ddot{\theta} - mgh\theta = -H_s \dot{\alpha}\cos\alpha$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Suatu bodi tegak bermassa $15\,\text{kg}$ ($h=0,40\,\text{m}$) miring $5^\circ$ dari vertikal. Hitung laju putar gimbal $\dot{\alpha}$ sesaat yang diperlukan agar CMG dengan $H_s = 12\,\text{N}\cdot\text{m}\cdot\text{s}$ tepat menyeimbangkan torsi gravitasi → hasil: $\dot{\alpha} = 0{,}427\,\text{rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan pengantar satu sumbu; desain kontroler PID/LQR penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan kembali konsep kopel paksa Bab 5.A ke sistem mekatronika stabilisasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira roda gila CMG hanya perlu berputar cepat tanpa perlu digerakkan gimbalnya agar benda tetap tegak terhadap gangguan kontinu.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan Roda Reaksi (Reaction Wheel) dan CMG</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi torsi antara mempercepat spin vs memiringkan sumbu spin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mekanisme penguatan torsi (torque amplification) pada CMG dibanding torsi percepatan sudut pada reaction wheel.</p>
  <h4>Poin bahasan</h4>
  <p>Reaction wheel menghasilkan torsi $T = I_s \dot{\omega}_s$ dengan memakan daya motor spin; CMG memanfaatkan $H_s$ yang sudah besar dan hanya menggerakkan gimbal kecil sehingga mampu menghasilkan torsi jauh lebih besar per watt daya. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Torsi reaction wheel $T_{rw} = I_s\dot{\omega}_s$, torsi CMG $T_{cmg} = I_s\omega_s\dot{\alpha}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio penguatan torsi: $\frac{T_{cmg}}{T_{rw}} = \frac{\omega_s \dot{\alpha}}{\dot{\omega}_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan torsi yang dihasilkan rotor $I_s = 0,05\,\text{kg}\cdot\text{m}^2$ apabila (a) dipercepat $\dot{\omega}_s = 20\,\text{rad/s}^2$ (reaction wheel) vs (b) berputar $3000\,\text{rpm}$ dan gimbal diputar $\dot{\alpha} = 1,5\,\text{rad/s}$ (CMG) → hasil: (a) $T_{rw} = 1{,}0\,\text{N}\cdot\text{m}$; (b) $T_{cmg} = 23{,}56\,\text{N}\cdot\text{m}$ (penguatan $23{,}6\times$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kejenuhan momentum (momentum desaturation) satelit ruang angkasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengeksplorasi manfaat praktis daya kecil presesi dari Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan torsi kontrol CMG dengan torsi motor penggerak gimbal; motor gimbal hanya perlu melawan gesekan dan inersia gimbal.</p>
  </details>

  <details>
  <summary><h3>C. Konsep Pasangan Gimbal Scissored-Pair untuk Membatalkan Torsi Silang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua rotor CMG berlawanan arah dipakai pada kendaraan beroda satu/dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bagaimana dua rotor identik yang digerakkan berlawanan sudut ($+\alpha, -\alpha$) menghasilkan kopel guling murni tanpa torsi yaw parasit.</p>
  <h4>Poin bahasan</h4>
  <p>Satu CMG tunggal membangkitkan komponen samping $\sin\alpha$ yang mengganggu arah belok; memasangkan dua CMG identik saling meniadakan komponen yang tidak diinginkan dan menjumlahkan komponen penstabil. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut gimbal simetris $\pm\alpha$, torsi bersih $T_{\text{roll}} = 2 H_s \dot{\alpha}\cos\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{roll}} = 2 H_s \dot{\alpha}\cos\alpha, \qquad T_{\text{yaw}} = H_s\dot{\alpha}\sin\alpha - H_s\dot{\alpha}\sin\alpha = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung torsi guling maksimum dan rentang sudut $\alpha$ efektif untuk pasangan CMG ganda ($H_s = 8\,\text{N}\cdot\text{m}\cdot\text{s}$ tiap unit, $\dot{\alpha}=2\,\text{rad/s}$) bila efisiensi torsi minimal harus $70\%$ → hasil: $T_{\text{roll},\max} = 32\,\text{N}\cdot\text{m}$; efisiensi $\ge 70\%$ untuk $|\alpha| \le 45{,}6^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya analisis kinematika momen statis-sesaat tanpa merancang rangkaian roda gigi sinkronisasinya.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan kembali prinsip pembatalan vektor dari Bab 8.C (counter-rotating).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor penurunan $\cos\alpha$ sehingga mengira torsi penstabil tetap konstan saat sudut gimbal mendekati $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Batas Saturasi Sudut Gimbal dan Gangguan Berkelanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa stabilisator giroskopik aktif tidak dapat menahan angin samping tanpa batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung waktu saturasi ketika gimbal mencapai sudut $\pm 90^\circ$ akibat beban gangguan konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika beban luar $M_{\text{dist}}$ konstan terus bekerja, gimbal wajib berputar hingga $\alpha \to 90^\circ$ di mana $\cos\alpha \to 0$ dan kemampuan torsi penstabil lenyap seketika. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas impuls sudut $H_{\text{cap}} = H_s \sin\alpha_{\max}$, waktu saturasi $t_{\text{sat}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$t_{\text{sat}} \approx \frac{H_s \sin\alpha_{\max}}{M_{\text{dist}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kendaraan uji dengan satu CMG ($H_s = 25\,\text{N}\cdot\text{m}\cdot\text{s}$, batas $\alpha_{\max}=60^\circ$) dihantam angin samping konstan yang menghasilkan momen guling $M_{\text{dist}} = 10\,\text{N}\cdot\text{m}$. Estimasi waktu sebelum gimbal jenuh → hasil: $t_{\text{sat}} = 2{,}17\,\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sederhana untuk beban langkah konstan (step disturbance).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman batas fisik pengoperasian dari Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kapasitas giroskop menstabilkan gangguan konstan tanpa henti asalkan motor spin terus menyala.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Aplikasi Nyata dan Batasan Buku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum contoh kendaraan uji satu-roda dan sepeda motor swa-imbang (self-balancing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menilai kelebihan dan keterbatasan biaya/bobot sistem CMG untuk transportasi pribadi.</p>
  <h4>Poin bahasan</h4>
  <p>Tinjauan ringkas prototipe sepeda motor swa-imbang dan monorail giroskopik historis (Brennan); alasan bobot tambahan rotor dan kebutuhan energi putar membatasi adopsi massal. Rujukan inti: [S1] (Sec. 7/11), [S6] (Bab 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa rotor terhadap massa total kendaraan $m_r / m_{\text{total}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelayakan praktis menuntut energi kinetik dan beban bantalan $F_g$ tetap wajar terhadap bobot kendaraan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Susun tiga alasan teknik mengapa sepeda konvensional lebih efisien menggunakan geometri kemudi/trail dibandingkan membawa CMG internal → Contoh angka: CMG $m_r=25\,\text{kg}$ pada motor $125\,\text{kg}$ → hasil: rasio bobot $20\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas penutup aplikasi; tidak membahas pemrograman mikrokontroler maupun sistem kontrol adaptif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengembalikan fokus pada keterpaduan disiplin Teknik Mesin sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kendaraan monorail giroskopik historis gagal karena kesalahan fisika kopel giroskopik, padahal kendala utamanya adalah kepraktisan dan biaya operasional.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Batas Model Giroskop Kaku dan Turbin Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mempertegas batas berlakunya seluruh rumus giroskop kaku dalam buku ini ketika berhadapan dengan roda kemudi, turbin vertikal kapal, dan rotor lentur berkecepatan sangat tinggi.</p>

  <details>
  <summary><h3>A. Momen Giroskopik pada Roda Kemudi dan Roda Gila Poros Vertikal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perhitungan ringkas pada mesin bantu berporos vertikal di kendaraan atau kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan momen giroskopik pada roda kemudi saat dibelokkan dari roda gila vertikal pada kapal yang mengangguk dan oleng.</p>
  <h4>Poin bahasan</h4>
  <p>Roda kemudi berputar sangat lambat sehingga $I_s\omega_s$ umumnya kecil; sebaliknya, roda gila penyimpan energi (flywheel energy storage) berporos vertikal pada bus/kapal memiliki $H_s$ raksasa dan peka terhadap pitching serta rolling. Rujukan inti: [S7] (Bab 1–5, rotor kaku/lentur), [S5] (Bab 5), [S9].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momentum sudut $H_s$, laju sudut jalan bergelombang atau ombak $\Omega_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$M_{g,\text{flywheel}} = I_s \omega_s \sqrt{\Omega_{\text{pitch}}^2 + \Omega_{\text{roll}}^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah flywheel penyimpan energi poros vertikal ($I_s = 2,0\,\text{kg}\cdot\text{m}^2$, $15.000\,\text{rpm}$) dipasang di bus yang mengalami pitching $0,2\,\text{rad/s}$. Hitung kopel giroskopik yang wajib dipikul rangka gimbalnya → hasil: $M_g = 628{,}3\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sekilas terapan sebagai jembatan ke perancangan bantalan di Bab 10.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali orientasi vertikal Bab 7.D dan Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang flywheel penyimpan energi vertikal secara kaku langsung ke lantai kendaraan tanpa dudukan gimbal isolasi.</p>
  </details>

  <details>
  <summary><h3>B. Syarat Berlakunya Model Benda Kaku pada Kecepatan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan rasio kecepatan operasional terhadap kecepatan kritis lentur pertama rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengevaluasi apakah asumsi poros kaku masih layak digunakan sebelum mempercayai rumus $M_g = I_s\omega_s\Omega_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria kekakuan poros: bila $\omega_s \lt  0,7\,\omega_{cr,1}$, deformasi elastis poros dapat diabaikan; bila $\omega_s \ge 0,7\,\omega_{cr,1}$, kelenturan poros dan kopling massa-bantalan mulai mendominasi. Rujukan inti: [S7] (Bab 1–5, rotor kaku/lentur), [S5] (Bab 5), [S9].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan kritis lentur pertama $\omega_{cr,1}$ (rad/s), rasio kecepatan $r = \omega_s / \omega_{cr,1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsi rotor kaku memadai bila $r = \frac{\omega_s}{\omega_{cr,1}} \le 0,7$ (sesuai klasifikasi praktis ISO 21940-11 untuk rotor kaku).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah poros turbin memiliki frekuensi pribadi lentur pertama $f_{cr,1} = 110\,\text{Hz}$. Tentukan batas kecepatan putar maksimum (rpm) agar model giroskop kaku masih aman dipakai → hasil: $N_{\max} = 4620\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya indikator batas keabsahan model; tidak menghitung modus getar ke-2 atau ke-3.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali batas getaran dari Bab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus presesi kaku untuk memprediksi beban bantalan turbomachinery berkecepatan superkritis tanpa koreksi elastisitas.</p>
  </details>

  <details>
  <summary><h3>C. Dampak Kelenturan Poros dan Deformasi Cakram Tipis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa bilah atau cakram tipis berkecepatan sangat tinggi tidak lagi kaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dua efek baru pada rotor lentur: perubahan nilai efektif $I_s$ akibat peregangan sentrifugal dan kopling tekuk cakram (umbrella/nodal modes).</p>
  <h4>Poin bahasan</h4>
  <p>Pada rotor sangat cepat, tegangan sentrifugal meregangkan jari-jari cakram dan bilah tipis dapat mengalami getaran gelombang berjalan (traveling waves) yang memodifikasi momen giroskopik lokal. Rujukan inti: [S7] (Bab 1–5, rotor kaku/lentur), [S5] (Bab 5), [S9].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan regangan radial $\Delta R / R$, frekuensi eksitasi nodal diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rotor kaku ideal $\Delta R / R \approx 0$ sehingga $I_s$ dianggap konstan di sepanjang rentang putaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Identifikasi tiga jenis mesin berputar nyata (misalnya pompa air rumah tangga, roda gila baja tebal, turbin gas pesawat) yang masing-masing paling cocok memakai model kaku atau model lentur → Contoh angka: $\Delta R/R = 0{,}1\% \implies I_s$ berubah $0{,}2\%$ → hasil: pompa dan roda gila tebal cocok model kaku, turbin gas superkritis wajib model lentur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar kualitatif sebagai penanda batas disiplin buku pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.D mengenai daftar asumsi awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua rotor baja otomatis kaku sempurna terlepas dari seberapa panjang poros atau seberapa tinggi rpm-nya.</p>
  </details>

  <details>
  <summary><h3>D. Batas Kekakuan Rumah Bantalan dan Peran Isolasi Elastis</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana fleksibilitas tumpuan menurunkan beban puncak kejut giroskopik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan trade-off antara dudukan sangat kaku (gaya kejut besar) dan dudukan ber-bantalan karet/elastis (simpangan sudut besar).</p>
  <h4>Poin bahasan</h4>
  <p>Jika tumpuan diberi fleksibilitas terkendali, laju perubahan arah poros sesaat diredam sehingga beban puncak bantalan turun, tetapi kelonggaran celah ujung bilah (tip clearance) wajib dijaga. Rujukan inti: [S7] (Bab 1–5, rotor kaku/lentur), [S5] (Bab 5), [S9].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekakuan tumpuan $k_{\text{mount}}$, batas celah ujung bilah $\delta_{\text{tip}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta\theta_{\max} = \frac{M_g}{k_{\text{mount}}} \le \frac{\delta_{\text{tip}}}{R_{\text{tip}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kekakuan sudut minimum dudukan $k_{\text{mount}}$ agar kopel $M_g = 400\,\text{N}\cdot\text{m}$ tidak menimbulkan simpangan sudut lebih dari $0,002\,\text{rad}$ → hasil: $k_{\text{mount}} \ge 2{,}0\times 10^5\,\text{N}\cdot\text{m/rad}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi peredam squeeze-film damper.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri analisis desain praktis yang dimulai dari Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dudukan karet lunak demi meredam getaran tanpa memeriksa apakah simpangan sudut akibat kopel giroskopik menyebabkan gesekan bilah.</p>
  </details>

  <details>
  <summary><h3>E. Peta Jalan Pembelajaran Lanjut Pasca-Buku 57</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke cabang ilmu berikutnya sesuai tujuan rekayasa masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan topik mana yang berlanjut ke dinamika rotor, kendali navigasi inersia, atau mekanika analitik lanjutan.</p>
  <h4>Poin bahasan</h4>
  <p>Rekomendasi jalur bacaan terverifikasi: (1) Genta untuk <em>rotordynamics</em> dan elemen hingga poros; (2) Goldstein/Greenwood untuk mekanika Lagrange-Hamilton dan Euler lanjut; (3) buku khusus navigasi inersia/MEMS dan teknik perkapalan di luar buku ini. Rujukan inti: [S7] (Bab 1–5, rotor kaku/lentur), [S5] (Bab 5), [S9].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta cabang kompetensi lanjutan berbasis tiga rumpun: Rotordynamics, Mekanika Analitik, dan Sistem Navigasi/Kontrol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kesiapan akhir: pembaca tuntas bila menguasai $\mathbf{M} = \boldsymbol{\Omega}_p \times \mathbf{H}_s$, aturan arah tangan kanan, perhitungan $F_g = M_g/L$, serta kesadaran batas $\omega_s \lt  0,7\,\omega_{cr,1}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pilih satu jalur lanjutan sesuai kebutuhan proyek Anda dan susun daftar tiga bab dari buku ini yang menjadi prasyarat terpenting bagi jalur tersebut → Contoh verifikasi: pada $r = 0{,}5\,\omega_{cr,1}$ → hasil: jalur Rotordynamics memerlukan Bab 5, 10, dan 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak menambahkan materi teknis baru di luar batas cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan seluruh perjalanan dari Bab 1 hingga Bab 18 kembali ke struktur besar disiplin Teknik Mesin.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perangkat lunak simulasi navigasi inersia atau FEA rotor tanpa memastikan tanda dan satuan perhitungan tangan dasar sudah kokoh.</p>
  </details>

</details>
