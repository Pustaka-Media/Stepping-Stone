<h1>Radiasi Dipole: Bentuk Gelombang Paling Sederhana</h1>

<p><strong>Identitas Buku:</strong> Bidang 03 (Fisika) &middot; Cabang 02 (Elektromagnetisme) &middot; Rumpun Elektrodinamika Klasik dan Relativistik &middot; Blueprint Buku 06 (No. 61)</p>
<p><strong>Batas Cakupan:</strong> Dipole listrik dan magnetik; pola radiasi sin&sup2;&theta;; daya total dipole (Larmor); impedansi radiasi pengantar; aplikasi: antena dipole Hertz; polarisasi radiasi; konservasi energi (vektor Poynting); batas <em>near-field</em> versus <em>far-field</em>. TIDAK membahas desain antena dan aplikasi praktis rekayasa RF (milik Buku 35, Elektromagnetisme) serta tidak membahas fisika gelombang umum dalam medium/pandu gelombang/difraksi (milik rumpun Gelombang Elektromagnetik dan Radiasi di cabang ini).</p>
<p><strong>Konvensi Notasi &amp; Konstanta:</strong> Seluruh buku menggunakan satuan SI dengan nilai CODATA 2022 (NIST SP 961, 2024): <em>c</em> = 299.792.458 m s<sup>&minus;1</sup> (eksak), &epsilon;<sub>0</sub> = 8,8541878188 &times; 10<sup>&minus;12</sup> F m<sup>&minus;1</sup>, &mu;<sub>0</sub> = 1,25663706127 &times; 10<sup>&minus;6</sup> N A<sup>&minus;2</sup>, dan &eta;<sub>0</sub> = &mu;<sub>0</sub><em>c</em> &approx; 376,730 &Omega;. Konvensi fasor harmonik adalah <em>e</em><sup>&minus;<em>i</em>&omega;<em>t</em></sup> sehingga gelombang merambat keluar membawa faktor fasa <em>e</em><sup>+<em>ikr</em></sup> (padanan teknik elektro <em>e</em><sup>+<em>j</em>&omega;<em>t</em></sup> diperoleh dengan substitusi <em>i</em> &rarr; &minus;<em>j</em>).</p>

<h2>Daftar Bab Buku 06</h2>

<details>
<summary><h2>Bab 1: Dari Muatan Statis ke Sumber Beradiasi: Kedudukan Dipole dalam Elektrodinamika</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peralihan konseptual dari medan statis yang terikat pada sumber menuju medan radiasi yang membawa energi keluar ke takhingga, sekaligus menegaskan posisi buku ini di antara buku-buku rumpun Elektrodinamika Klasik dan Relativistik serta batas terhadap perancangan antena praktis.</p>
  <details>
  <summary><h3>A. Mengapa muatan diam dan arus tunak tidak meradiasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan fisik dan matematis bahwa hanya percepatan muatan atau arus berubah terhadap waktu yang menghasilkan medan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan medan statis terikat ($1/r^2$) dari medan radiasi bebas ($1/r$) berdasarkan ketergantungan waktu sumber.</p>
  <h4>Poin bahasan</h4><p>Tiga rezim gerak muatan menurut persamaan Maxwell: (1) muatan diam ($v=0$), (2) muatan bergerak lurus beraturan ($v=\text{konstan}$), (3) muatan mengalami percepatan ($a \ne 0$). Perilaku peluruhan amplitudo medan terhadap jarak $r$ dan implikasinya pada fluks daya melalui bola berjari-jari $r \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan elektrostatis $\mathbf{E}_s \propto r^{-2}$; medan magnetostatis $\mathbf{B}_s \propto r^{-2}$; medan radiasi $\mathbf{E}_{\text{rad}}, \mathbf{B}_{\text{rad}} \propto r^{-1}$; vektor Poynting $\mathbf{S} = \mu_0^{-1}\mathbf{E}\times\mathbf{B}$ dalam $\text{W m}^{-2}$; daya keluar total $P(r)=\oint_{S_r}\mathbf{S}\cdot d\mathbf{a}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji skala bola berjari-jari $r$: jika $|\mathbf{E}| \propto r^{-n}$ dan $|\mathbf{B}| \propto r^{-m}$, maka $|\mathbf{S}| \propto r^{-(n+m)}$ dan luas permukaan $A = 4\pi r^2$, sehingga $P(r) \propto r^{2-n-m}$. Agar $\lim_{r\to\infty} P(r)$ bernilai tak nol dan hingga, dibutuhkan $n = m = 1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk muatan diam $q = 1,00\text{ nC}$, bandingkan $P(r)$ pada $r = 10\text{ m}$ vs $r = 100\text{ m}$ jika terdapat medan magnet uji $B \propto r^{-2}$: hasil kali $r^2 \cdot r^{-2} \cdot r^{-2} = r^{-2}$ turun faktor $100$. Latihan: Tunjukkan bahwa kawat lurus takhingga berarus tunak $I = 5,0\text{ A}$ ($B = \mu_0 I / (2\pi s)$) tidak menghasilkan fluks daya radiasi netto ke takhingga.</p>
  <h4>Batas Cakupan</h4><p>Membatasi analisis pada ruang hampa (tanpa medium dispersif) dan tidak menurunkan solusi relativistik umum Liénard–Wiechert yang dibahas di buku relativitas elektrodinamika.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang utama seluruh buku dan bersandar pada hukum Maxwell vakum; mengarah langsung ke Subbab 1.B tentang pelepasan garis medan saat muatan berosilasi. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa arus listrik bolak-balik pada frekuensi sangat rendah selalu tidak meradiasi; sebenarnya setiap percepatan muatan meradiasi meskipun dayanya sangat kecil jika $d \ll \lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Pelepasan garis medan pada osilasi muatan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan mekanisme kualitatif putusnya dan menutupnya kembali garis medan listrik saat dua kutub muatan berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan pembentukan lengkung medan listrik tertutup yang merambat menjauh dari sumber dengan laju $c$.</p>
  <h4>Poin bahasan</h4><p>Evolusi kuarter-periode ($t = 0, T/4, T/2, 3T/4, T$) sepasang muatan $\pm q(t)$ pada sumbu $z$; perubahan arah arus di pusat; titik balik percepatan; pembentukan simpul medan tertutup yang bebas dari muatan sumber.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju cahaya vakum $c = 299.792.458\text{ m s}^{-1}$ (eksak, CODATA 2022); periode osilasi $T = 2\pi/\omega$; panjang gelombang $\lambda = cT = 2\pi c/\omega$; momen dipole listrik $p(t)=q(t)d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penelusuran garis medan: (1) tetapkan simpangan dipole $z_{\pm}(t) = \pm (d/2)\cos(\omega t)$; (2) catat bahwa informasi perubahan posisi menyebar dengan radius muka gelombang $r = ct$; (3) sambungkan garis medan di luar $r = ct$ dengan garis yang baru dipicu di dekat $r \ll \lambda$; (4) identifikasi daerah pembengkokan (<em>kink</em>) sebagai pulsa medan transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk osilator pada $f = 300\text{ MHz}$, periode $T = 3,333\text{ ns}$ dan panjang gelombang $\lambda = c/f = 0,999\text{ m}$. Pada $t = T/4 = 0,833\text{ ns}$, muka gangguan pertama mencapai $r = 0,250\text{ m}$. Latihan: Hitung radius muka gelombang setelah $1,5$ periode untuk pemancar radio AM $f = 1,00\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Uraian bersifat kualitatif-kinematis untuk membangun intuisi sebelum penurunan analitik dari potensial terlambat pada Bab 2 dan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 1.A dengan parameter dimensi skala sumber–gelombang pada Subbab 1.C. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis medan benar-benar putus di ruang hampa tanpa hukum Gauss; di ruang bebas muatan ($\nabla\cdot\mathbf{E}=0$), simpul medan tetap membentuk kurva tertutup kontinu.</p>
  </details>
  <details>
  <summary><h3>C. Hierarki skala panjang: ukuran sumber, jarak pengamatan, dan panjang gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga skala panjang fundamental yang mengendalikan seluruh aproksimasi radiasi dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan kondisi $d \ll \lambda$, $r \sim \lambda$, dan $r \gg \lambda$ secara kuantitatif dengan bilangan tak berdimensi.</p>
  <h4>Poin bahasan</h4><p>Definisi ukuran karakteristik sumber $d$, jarak pengamatan $r$, dan panjang gelombang $\lambda$; bilangan gelombang $k = 2\pi/\lambda = \omega/c$; parameter kekompakan elektrik $kd$ dan parameter jarak jauh $kr$; peta rezim validitas dipole titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan gelombang $k$ ($\text{rad m}^{-1}$); konstanta permitivitas vakum $\varepsilon_0 = 8,8541878188 \times 10^{-12}\text{ F m}^{-1}$; permeabilitas vakum $\mu_0 = 1,25663706127 \times 10^{-6}\text{ N A}^{-2}$; impedansi vakum $\eta_0 = \mu_0 c \approx 376,730\text{ }\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan tiga tingkat skala: (1) sumber kecil elektrik jika $d/\lambda \le 0,1$ atau $kd \le 0,628$; (2) zona medan dekat jika $kr \ll 1$; (3) zona peralihan jika $kr \sim 1$; (4) zona medan jauh jika $kr \gg 1$ dan $r \gg d$ serta $r > 2d^2/\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dipole panjang $d = 1,00\text{ cm}$ beroperasi pada $f = 100\text{ MHz}$ ($\lambda = 2,998\text{ m}$). Maka $d/\lambda = 0,00334$ dan $kd = 0,0210 \ll 1$, memenuhi syarat dipole titik; batas $kr = 10$ tercapai di $r = 4,771\text{ m}$. Latihan: Tentukan rentang frekuensi maksimum agar kawat $d = 5,0\text{ cm}$ tetap memenuhi $d/\lambda \le 0,05$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan efek ukuran aperture besar atau array antena; batas Fraunhofer $2D^2/\lambda$ hanya dirujuk untuk dibandingkan dengan syarat dipole kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi ekspansi multipol pada Bab 3 dan pemisahan zona medan pada Bab 5. Sumber: [NIST2024] NIST (2024).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan syarat sumber kecil ($d \ll \lambda$) dengan syarat pengamatan jauh ($r \gg \lambda$); keduanya independen dan harus diuji secara terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Kedudukan radiasi dipole terhadap persamaan Maxwell dan konstanta SI mutakhir</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bentuk baku persamaan Maxwell vakum dalam satuan SI serta konstanta eksak/CODATA 2022 yang dipakai konsisten sepanjang buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan bentuk diferensial dan integral persamaan Maxwell vakum beserta konvensi fasor $e^{-i\omega t}$.</p>
  <h4>Poin bahasan</h4><p>Empat persamaan Maxwell vakum; hukum kekekalan muatan $\nabla\cdot\mathbf{J} + \partial\rho/\partial t = 0$; hubungan konstitutif vakum; transisi ke domain frekuensi dengan konvensi $\mathbf{E}(\mathbf{r},t)=\mathrm{Re}[\tilde{\mathbf{E}}(\mathbf{r})e^{-i\omega t}]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi fasor fisika $e^{-i\omega t}$ (padanan teknik elektro $e^{+j\omega t}$ dengan $i = -j$); $\nabla\times\tilde{\mathbf{E}} = i\omega\tilde{\mathbf{B}}$; $\nabla\times\tilde{\mathbf{B}} = \mu_0\tilde{\mathbf{J}} - (i\omega/c^2)\tilde{\mathbf{E}}$; $\nabla\cdot\tilde{\mathbf{E}}=\tilde{\rho}/\varepsilon_0$; $\nabla\cdot\tilde{\mathbf{B}}=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan konsistensi konvensi tanda: bila memakai $e^{-i\omega t}$, gelombang merambat keluar ke arah $+r$ memiliki faktor fasa $e^{ikr}$ (bukan $e^{-ikr}$). Substitusi $i \to -j$ mengonversi semua persamaan ke konvensi IEEE/Balanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung $\eta_0 = \sqrt{\mu_0/\varepsilon_0} = \mu_0 c$ dari nilai CODATA 2022: $(1,25663706127 \times 10^{-6})(299.792.458) = 376,730313\text{ }\Omega$. Latihan: Verifikasi bahwa $\nabla\cdot(\nabla\times\tilde{\mathbf{B}})=0$ menghasilkan persamaan kontinuitas $\nabla\cdot\tilde{\mathbf{J}} = i\omega\tilde{\rho}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan ulang persamaan Maxwell dari eksperimen Coulomb/Ampère/Faraday maupun membandingkannya dengan satuan Gaussian/cgs secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi notasi untuk potensial terlambat pada Bab 2 dan seluruh perhitungan fasor pada Bab 4–12. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mencampur tanda $e^{-i\omega t}$ dengan faktor propagasi $e^{-ikr}$, yang tanpa sengaja merepresentasikan gelombang datang (<em>advanced wave</em>) alih-alih gelombang keluar (<em>retarded wave</em>).</p>
  </details>
  <details>
  <summary><h3>E. Peta isi dan batas cakupan terhadap buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menjabarkan alur logika 18 bab buku ini dan memisahkannya secara tegas dari rumpun Gelombang Elektromagnetik maupun buku perancangan antena praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi topik inti yang dibahas tuntas dan topik yang dialihkan ke buku lain dalam Seri Elektromagnetisme.</p>
  <h4>Poin bahasan</h4><p>Matriks delapan pilar isi (dipole listrik & magnetik, pola $\sin^2\theta$, daya Larmor, impedansi radiasi pengantar, dipole Hertz, polarisasi, vektor Poynting, near-field vs far-field); batas terhadap Buku 35 (antena praktis) dan rumpun gelombang umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Taksonomi buku: Bidang 03 Fisika, Cabang 02 Elektromagnetisme, Rumpun Elektrodinamika Klasik dan Relativistik, Buku 06.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel keputusan cakupan: jika pembahasan memerlukan impedansi input antena setengah-gelombang berumpan saluran transmisi, <em>matching network</em>, atau array <em>phased</em>, pindahkan ke Buku 35; jika memerlukan persamaan gelombang umum dalam dielektrik, pandu gelombang, atau difraksi, pindahkan ke rumpun Gelombang Elektromagnetik dan Radiasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam buku ini, model impedansi radiasi dipole Hertz $R_{\text{rad}} = 80\pi^2(d/\lambda)^2$ digunakan untuk menghitung daya $P = \frac{1}{2} I_0^2 R_{\text{rad}}$ tanpa merancang balun atau struktur penopang. Latihan: Klasifikasikan lima topik (hamburan Rayleigh, refleksi pandu gelombang persegi, daya Larmor, desain Yagi-Uda, polarisasi dipole berputar) ke dalam cakupan Buku 06 atau buku luar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup aplikasi rekayasa antena komersial, perambatan ionosferik, atau elektrodinamika kuantum (QED).</p>
  <h4>Keterkaitan</h4><p>Melengkapi orientasi awal Bab 1 dan mengantar pembaca masuk ke konstruksi potensial terlambat pada Bab 2. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Memperluas bab menjadi katalog resep perancangan antena RF sehingga kehilangan fokus sebagai buku fisika teoretis tentang bentuk gelombang radiasi paling sederhana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Potensial Terlambat (Retarded Potentials) dan Gauge Lorenz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kerangka potensial skalar dan vektor yang memenuhi kausalitas kecepatan cahaya melalui pemilihan gauge Lorenz, sebagai alat matematis utama sebelum menerapkan ekspansi dipole.</p>
  <details>
  <summary><h3>A. Dekomposisi medan melalui potensial skalar dan vektor</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan medan listrik dan magnet menggunakan potensial $V$ dan $\mathbf{A}$ serta menampilkan kebebasan gauge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dua persamaan diferensial kopel untuk $V$ dan $\mathbf{A}$ dari persamaan Maxwell vakum.</p>
  <h4>Poin bahasan</h4><p>Definisi $\mathbf{B} = \nabla\times\mathbf{A}$ dan $\mathbf{E} = -\nabla V - \partial\mathbf{A}/\partial t$; transformasi gauge $V' = V - \partial\Lambda/\partial t$, $\mathbf{A}' = \mathbf{A} + \nabla\Lambda$; invariansi fisik medan terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial skalar $V$ ($\text{V}$); potensial vektor $\mathbf{A}$ ($\text{V s m}^{-1}$ atau $\text{T m}$); fungsi skalar gauge $\Lambda(\mathbf{r},t)$ ($\text{Wb}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah dekopel: (1) pastikan $\nabla\cdot\mathbf{B}=0$ terpenuhi identik oleh $\mathbf{B}=\nabla\times\mathbf{A}$; (2) substitusikan ke hukum Faraday untuk memperoleh $\nabla\times(\mathbf{E}+\partial\mathbf{A}/\partial t)=0$; (3) perkenalkan $-V$ sebagai potensial skalar; (4) substitusikan ke hukum Gauss dan Ampère–Maxwell.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tunjukkan bahwa penambahan $\Lambda(\mathbf{r},t) = \alpha z t$ mengubah $V' = V - \alpha z$ dan $A_z' = A_z + \alpha t$, tetapi $\mathbf{E}' = -\nabla(V-\alpha z) - \partial_t(\mathbf{A}+\alpha t\hat{\mathbf{z}}) = \mathbf{E}$. Latihan: Periksa invariansi $\mathbf{B}' = \mathbf{B}$ untuk fungsi gauge gelombang bidang $\Lambda(\mathbf{r},t) = \Lambda_0 \cos(kz - \omega t)$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas potensial dalam ruang hampa; tidak menggunakan formulasi kovarian empat-vektor $A^\mu = (V/c, \mathbf{A})$ secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menggunakan persamaan Maxwell dari Subbab 1.D; menyiapkan syarat gauge Lorenz pada Subbab 2.B. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa potensial $V$ dan $\mathbf{A}$ harus memenuhi kondisi statis $\nabla\cdot\mathbf{A}=0$ pada sistem yang bergantung waktu untuk semua keperluan radiasi.</p>
  </details>
  <details>
  <summary><h3>B. Syarat gauge Lorenz dan persamaan gelombang tak homogen</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan gauge Lorenz untuk memisahkan persamaan $V$ dan $\mathbf{A}$ menjadi dua persamaan gelombang skalar/vektor yang identik bentuknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan d'Alembertian untuk potensial skalar dan vektor beserta keunggulannya dibanding gauge Coulomb untuk masalah radiasi.</p>
  <h4>Poin bahasan</h4><p>Syarat Lorenz $\nabla\cdot\mathbf{A} + c^{-2}\partial V/\partial t = 0$ (atau $\nabla\cdot\mathbf{A} + \mu_0\varepsilon_0\partial V/\partial t = 0$); bentuk persamaan gelombang $\Box^2 V = -\rho/\varepsilon_0$ dan $\Box^2 \mathbf{A} = -\mu_0\mathbf{J}$; simetri kausal.</p>
  <h4>Definisi &amp; notasi</h4><p>Operator d'Alembertian $\Box^2 \equiv \nabla^2 - c^{-2}\partial^2/\partial t^2$; sumber rapat muatan $\rho$ ($\text{C m}^{-3}$) dan rapat arus $\mathbf{J}$ ($\text{A m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan gauge: jika pasangan $(V,\mathbf{A})$ awal belum memenuhi syarat Lorenz, selesaikan persamaan gelombang $\Box^2\Lambda = -(\nabla\cdot\mathbf{A} + c^{-2}\partial V/\partial t)$ untuk memperoleh fungsi koreksi $\Lambda$. Di domain frekuensi, syarat Lorenz berbentuk $\nabla\cdot\tilde{\mathbf{A}} = (i\omega/c^2)\tilde{V}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk radiasi monokromatik $f = 1,00\text{ GHz}$ ($\omega = 6,283\times 10^9\text{ rad s}^{-1}$), jika diketahui $\tilde{\mathbf{A}} = (A_0/r)e^{ikr}\hat{\mathbf{z}}$ dengan $A_0 = 1,00\times 10^{-8}\text{ T m}^2$, syarat Lorenz memberi $\tilde{V} = (c^2/i\omega)\partial_z\tilde{A}_z$. Latihan: Tunjukkan bahwa gauge Coulomb ($\nabla\cdot\mathbf{A}_C=0$) menghasilkan persamaan Poisson sesaat untuk $V_C$ sehingga kurang praktis untuk menghitung radiasi.</p>
  <h4>Batas Cakupan</h4><p>Penulisan ejaan baku menghormati Ludvig Lorenz (1867), bukan Hendrik Lorentz; pembahasan gauge Coulomb hanya sebagai pembanding ringkas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 2.A dengan fungsi Green waktu-ruang pada Subbab 2.C. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menulis 'gauge Lorentz' yang tertukar dengan transformasi Lorentz atau gaya Lorentz; juga lupa bahwa $V$ dan $\mathbf{A}$ tetap terhubung melalui syarat Lorenz meski persamaan gelombangnya terpisah.</p>
  </details>
  <details>
  <summary><h3>C. Waktu terlambat (retarded time) dan prinsip kausalitas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan solusi fungsi Green kausal yang membawa informasi perubahan sumber pada laju $c$ ke pengamat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan integral potensial terlambat Jefimenko–Lorenz untuk $V(\mathbf{r},t)$ dan $\mathbf{A}(\mathbf{r},t)$.</p>
  <h4>Poin bahasan</h4><p>Jarak sumber–pengamat $\mathcal{R} = |\mathbf{r} - \mathbf{r}'|$; waktu terlambat $t_r = t - \mathcal{R}/c$; alasan fisik membuang solusi maju (<em>advanced time</em>) $t_a = t + \mathcal{R}/c$; kondisi batas radiasi Sommerfeld di takhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor separasi $\boldsymbol{\mathcal{R}} = \mathbf{r} - \mathbf{r}'$; potensial skalar $V(\mathbf{r},t) = \frac{1}{4\pi\varepsilon_0}\int \frac{\rho(\mathbf{r}', t_r)}{\mathcal{R}}\,d\tau'$; potensial vektor $\mathbf{A}(\mathbf{r},t) = \frac{\mu_0}{4\pi}\int \frac{\mathbf{J}(\mathbf{r}', t_r)}{\mathcal{R}}\,d\tau'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kausal: (1) tetapkan titik pengamatan $\mathbf{r}$ dan waktu $t$; (2) untuk setiap elemen volume sumber $d\tau'$ di $\mathbf{r}'$, hitung $\mathcal{R}$; (3) evaluasi $\rho$ dan $\mathbf{J}$ pada masa lalu $t_r = t - \mathcal{R}/c$; (4) integralkan seluruh distribusi sumber yang terlokalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Stasiun pemancar di bumi mengirimkan sinyal ke satelit LEO pada jarak $\mathcal{R} = 600\text{ km}$. Tundaan propagasi $\Delta t = \mathcal{R}/c = 6,00\times 10^5 / 2,9979\times 10^8 = 2,001\text{ ms}$. Latihan: Untuk dua titik pada dipole sepanjang $d = 3,0\text{ cm}$, hitung selisih waktu terlambat maksimum $\Delta t_r = d/c$ di sepanjang sumbu dipole dan bandingkan terhadap periode gelombang $f = 100\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori absorber Wheeler–Feynman yang memakai solusi maju; hanya membatasi pada solusi kausal fisika klasik standar.</p>
  <h4>Keterkaitan</h4><p>Menjadi tulang punggung penurunan medan dipole waktu-nyata pada Bab 4 dan bentuk gelombang pulsa pada Bab 8. Sumber: [PurcellMorin2013] Purcell & Morin (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa $\rho(\mathbf{r}', t_r)$ cukup dihitung pada waktu pengamatan $t$ ketika ukuran sumber kecil; turunan waktu terhadap $t_r$ tetap muncul saat menghitung $\nabla V$ dan $\partial\mathbf{A}/\partial t$.</p>
  </details>
  <details>
  <summary><h3>D. Solusi harmonik domain frekuensi (Helmholtz)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah integral potensial terlambat ke representasi fasor untuk sumber sinusoidal mantap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor propagasi $e^{ik\mathcal{R}}/\mathcal{R}$ dalam integral $\tilde{\mathbf{A}}(\mathbf{r})$ dan $\tilde{V}(\mathbf{r})$.</p>
  <h4>Poin bahasan</h4><p>Transformasi $\rho(\mathbf{r}',t)=\mathrm{Re}[\tilde{\rho}(\mathbf{r}')e^{-i\omega t}]$; persamaan Helmholtz tak homogen $(\nabla^2 + k^2)\tilde{\mathbf{A}} = -\mu_0\tilde{\mathbf{J}}$; fungsi Green keluar $G_+(\mathcal{R}) = e^{ik\mathcal{R}}/(4\pi\mathcal{R})$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasor potensial vektor $\tilde{\mathbf{A}}(\mathbf{r}) = \frac{\mu_0}{4\pi}\int \frac{\tilde{\mathbf{J}}(\mathbf{r}') e^{ik\mathcal{R}}}{\mathcal{R}}\,d\tau'$; relasi langsung ke medan: $\tilde{\mathbf{B}} = \nabla\times\tilde{\mathbf{A}}$ dan $\tilde{\mathbf{E}} = \frac{ic^2}{\omega}\nabla\times\tilde{\mathbf{B}} - \frac{i\tilde{\mathbf{J}}}{\omega\varepsilon_0}$ (di luar sumber $\tilde{\mathbf{J}}=0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pintas bebas $V$ di luar sumber: hitung cukup $\tilde{\mathbf{A}}(\mathbf{r})$ saja, lalu peroleh $\tilde{\mathbf{B}} = \nabla\times\tilde{\mathbf{A}}$ dan $\tilde{\mathbf{E}} = (ic^2/\omega)\nabla\times\tilde{\mathbf{B}}$. Langkah ini mengurangi kebutuhan evaluasi integral ganda dan menjaga konsistensi gauge Lorenz secara otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di luar sumber pada $f = 300\text{ MHz}$ ($k = 6,287\text{ rad m}^{-1}$), jika diketahui $\tilde{\mathbf{H}} = \tilde{\mathbf{B}}/\mu_0$ gelombang bidang $\tilde{\mathbf{H}} = H_0 e^{ikz}\hat{\mathbf{y}}$ dengan $H_0 = 1,00\text{ mA m}^{-1}$, maka $\tilde{\mathbf{E}} = (i/\omega\varepsilon_0)\nabla\times\tilde{\mathbf{H}} = \eta_0 H_0 e^{ikz}\hat{\mathbf{x}} \approx 0,377\text{ V m}^{-1} e^{ikz}\hat{\mathbf{x}}$. Latihan: Buktikan bahwa $\nabla^2(e^{ikr}/r) + k^2(e^{ikr}/r) = -4\pi\delta^3(\mathbf{r})$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk eksitasi harmonik tunak satu frekuensi $\omega$; respons transien pulsa disintesis lewat transformasi Fourier bila diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 2.C dengan teknik ekspansi Taylor faktor fasa $e^{ik\mathcal{R}}$ pada Bab 3. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $\tilde{\mathbf{E}} = (ic^2/\omega)\nabla\times\tilde{\mathbf{B}}$ di dalam volume sumber tanpa menyertakan suku $-i\tilde{\mathbf{J}}/(\omega\varepsilon_0)$.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Jefimenko dan hubungan langsung medan–sumber</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sekilas bahwa medan $\mathbf{E}$ dan $\mathbf{B}$ dapat dihitung langsung dari turunan $\rho$ dan $\mathbf{J}$ pada waktu terlambat, memperjelas asal-usul suku $1/r^2$ dan $1/r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan suku $\dot{\mathbf{J}}(t_r)/\mathcal{R}$ dengan kelahiran medan radiasi transversal.</p>
  <h4>Poin bahasan</h4><p>Struktur persamaan Jefimenko untuk $\mathbf{E}(\mathbf{r},t)$ dan $\mathbf{B}(\mathbf{r},t)$; pemisahan suku quasi-statis ($\mathcal{R}^{-2}$), suku induksi/transisi ($\mathcal{R}^{-2}$ bergantung laju $\dot{\rho}$), dan suku radiasi ($\mathcal{R}^{-1}$ bergantung $\dot{\mathbf{J}}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku dominan jarak jauh: $\mathbf{E}_{\text{rad}} \approx -\frac{\mu_0}{4\pi}\int \frac{\dot{\mathbf{J}}_\perp(\mathbf{r}', t_r)}{\mathcal{R}}\,d\tau'$; $\mathbf{B}_{\text{rad}} \approx \frac{\mu_0}{4\pi c}\int \frac{\dot{\mathbf{J}}(\mathbf{r}', t_r)\times\hat{\boldsymbol{\mathcal{R}}}}{\mathcal{R}}\,d\tau'$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik: perhatikan bahwa operator $\nabla t_r = -\hat{\boldsymbol{\mathcal{R}}}/c$ selalu menghasilkan faktor $1/c$ kali turunan waktu sumber, sementara turunan terhadap $1/\mathcal{R}$ sendiri menghasilkan $1/\mathcal{R}^2$. Jadi, setiap suku radiasi $1/\mathcal{R}$ wajib berasal dari turunan waktu sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sumber arus seragam $\mathbf{J} = J_0\cos(\omega t)\hat{\mathbf{z}}$ pada volume sangat kecil, $|\dot{\mathbf{J}}|$ sebanding dengan $\omega J_0$, sehingga medan radiasi tumbuh linier terhadap frekuensi $\omega$. Latihan: Periksa satuan SI dari $(\mu_0/4\pi)(\dot{\mathbf{J}}\,d\tau'/\mathcal{R})$ dan tunjukkan hasilnya tepat $\text{V m}^{-1}$ (setelah menyertakan definisi $\dot{\mathbf{J}}$ dalam $\text{A m}^{-2}\text{ s}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan seluruh aljabar integral vektor persamaan Jefimenko untuk sumber terdistribusi luas; cukup dipakai untuk membedakan asal suku $1/r$ vs $1/r^2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju ekspansi multipol dinamis pada Bab 3 dan penurunan medan dipole listrik pada Bab 4. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa perubahan medan magnet pada suatu tempat <em>menyebabkan</em> medan listrik di tempat lain secara kausal; dalam persamaan Jefimenko, baik $\mathbf{E}$ maupun $\mathbf{B}$ sama-sama ditimbulkan langsung oleh sumber muatan dan arus pada masa lalu $t_r$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ekspansi Multipol Dinamis dan Hierarki Skala (d ≪ λ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menyederhanakan integral potensial terlambat untuk sumber berukuran jauh lebih kecil dari panjang gelombang sehingga dipole listrik muncul sebagai suku radiasi utama, diikuti dipole magnetik dan kuadrupol listrik.</p>
  <details>
  <summary><h3>A. Aproksimasi jarak jauh dan ekspansi fasa √(r² - 2r·r' + r'²)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jarak $\mathcal{R}$ pada amplitudo dan fasa secara sistematis untuk memisahkan geometri pengamat dari distribusi sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan syarat aproksimasi amplitudo ($r \gg d$) dari syarat aproksimasi fasa ($kd^2/(2r) \ll 1$).</p>
  <h4>Poin bahasan</h4><p>Ekspansi binomial $\mathcal{R} \approx r - \hat{\mathbf{r}}\cdot\mathbf{r}' + \frac{r'^2 - (\hat{\mathbf{r}}\cdot\mathbf{r}')^2}{2r}$; substitusi $1/\mathcal{R} \approx 1/r$ di penyebut; ekspansi eksponensial $e^{ik\mathcal{R}} \approx e^{ikr} e^{-ik\hat{\mathbf{r}}\cdot\mathbf{r}'}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku fasa kuadratik maksimum $\Delta\phi_2 = \frac{k d^2}{8r}$ (untuk sumber terpusat berdiameter $d$); kriteria Fraunhofer standar $\Delta\phi_2 \le \pi/8 \iff r \ge 2d^2/\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur ekspansi dua tahap: (1) pastikan $r \gg d$ sehingga variasi $1/\mathcal{R}$ diabaikan; (2) pastikan $r \gg d^2/\lambda$ sehingga suku orde $(r'/r)$ di eksponen dibuang; (3) jika juga berlaku $kd \ll 1$, uraikan $e^{-ik\hat{\mathbf{r}}\cdot\mathbf{r}'} = 1 - ik\hat{\mathbf{r}}\cdot\mathbf{r}' + \dots$ dalam deret pangkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk sumber berukuran $d = 0,20\text{ m}$ pada $\lambda = 2,00\text{ m}$ ($f = 150\text{ MHz}$), jarak Fraunhofer $2d^2/\lambda = 0,040\text{ m}$, lebih kecil dari batas reaktif $\lambda/(2\pi) = 0,318\text{ m}$. Latihan: Hitung kesalahan fasa maksimum $kd^2/(8r)$ pada $r = 1,0\text{ m}$ untuk $d = 0,50\text{ m}$ dan $\lambda = 0,10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Ekspansi terbatas pada orde dipole listrik, dipole magnetik, dan kuadrupol listrik awal; deret multipol bola umum ($Y_{\ell m}$ dan fungsi Hankel sferis) dirujuk ke buku lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan integral domain frekuensi Subbab 2.D dan menyiapkan orde nol pada Subbab 3.B. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Membuang suku fasa $-ik\hat{\mathbf{r}}\cdot\mathbf{r}'$ hanya karena $r \gg d$; yang mengendalikan pengabaian itu adalah $kd \ll 1$, bukan besarnya $r$.</p>
  </details>
  <details>
  <summary><h3>B. Suku orde terendah: lahirnya momen dipole listrik dinamis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa integral arus orde nol tepat sebanding dengan turunan waktu momen dipole listrik $\dot{\mathbf{p}}(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan identitas $\int \mathbf{J}(\mathbf{r}', t)\,d\tau' = \frac{d\mathbf{p}}{dt}$ dari persamaan kontinuitas muatan.</p>
  <h4>Poin bahasan</h4><p>Penggunaan teorema divergensi pada $\int \nabla'\cdot(x_i'\mathbf{J})\,d\tau' = 0$ untuk sumber terlokalisasi; hubungan $\int J_i\,d\tau' = -\int x_i'(\nabla'\cdot\mathbf{J})\,d\tau' = \frac{d}{dt}\int x_i'\rho\,d\tau' = \dot{p}_i$; bentuk $\tilde{\mathbf{A}}_{E1} = -\frac{i\mu_0\omega}{4\pi}\frac{e^{ikr}}{r}\tilde{\mathbf{p}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipole listrik $\mathbf{p}(t) = \int \mathbf{r}'\rho(\mathbf{r}',t)\,d\tau'$ ($\text{C m}$); potensial vektor E1 $\tilde{\mathbf{A}}_{E1}(\mathbf{r}) = -\frac{i\mu_0\omega}{4\pi}\tilde{\mathbf{p}}\frac{e^{ikr}}{r}$ ($\text{T m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembuktian identitas arus-dipole: (1) tulis $\partial_j'(x_i' J_j) = J_i + x_i'\partial_j' J_j$; (2) integralkan ke seluruh ruang yang melingkupi sumber sehingga suku permukaan lenyap; (3) ganti $\nabla'\cdot\mathbf{J} = -\partial\rho/\partial t$; (4) tarik operator $d/dt$ ke luar integral.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kawat pendek sepanjang $d = 0,05\text{ m}$ dialiri arus harmonik seragam $I_0 = 2,0\text{ A}$ pada $f = 100\text{ MHz}$ ($\omega = 6,283\times 10^8\text{ rad s}^{-1}$), maka $|\tilde{\mathbf{p}}| = I_0 d / \omega = 1,592\times 10^{-10}\text{ C m}$. Latihan: Tunjukkan bahwa untuk dua muatan titik $\pm q_0\cos(\omega t)$ di $\pm d/2$, identitas tersebut menghasilkan arus efektif $I_0 = q_0\omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kasus sumber terbuka yang memiliki aliran muatan takhingga keluar batas integrasi.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan bahan masukan langsung bagi penurunan medan dipole listrik lengkap pada Bab 4. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira momen dipole listrik memerlukan jumlah muatan total nol agar tidak bergantung pada titik asal; pada sistem berosilasi murni, suku konstan muatan total $Q$ tidak ikut berosilasi ($\dot{Q}=0$) sehingga $\dot{\mathbf{p}}$ tetap independen dari titik asal.</p>
  </details>
  <details>
  <summary><h3>C. Suku orde berikutnya: dekomposisi dipole magnetik dan kuadrupol listrik</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan suku orde pertama $-ik\hat{\mathbf{r}}\cdot\mathbf{r}'$ menjadi bagian antisimetris (dipole magnetik M1) dan simetris (kuadrupol listrik E2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan potensial vektor dipole magnetik $\tilde{\mathbf{A}}_{M1}$ dan bentuk tensor kuadrupol listrik $\tilde{\mathbf{A}}_{E2}$.</p>
  <h4>Poin bahasan</h4><p>Identitas aljabar vektor $(\hat{\mathbf{r}}\cdot\mathbf{r}')\mathbf{J} = \frac{1}{2}[(\hat{\mathbf{r}}\cdot\mathbf{r}')\mathbf{J} - (\hat{\mathbf{r}}\cdot\mathbf{J})\mathbf{r}'] + \frac{1}{2}[(\hat{\mathbf{r}}\cdot\mathbf{r}')\mathbf{J} + (\hat{\mathbf{r}}\cdot\mathbf{J})\mathbf{r}']$; pengenalan $\mathbf{m} = \frac{1}{2}\int (\mathbf{r}'\times\mathbf{J})\,d\tau'$ sebagai bagian antisimetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipole magnetik $\mathbf{m}(t)$ ($\text{A m}^2$); potensial vektor M1 $\tilde{\mathbf{A}}_{M1} = -\frac{i\mu_0 k}{4\pi}\frac{e^{ikr}}{r}(\tilde{\mathbf{m}}\times\hat{\mathbf{r}}) = \frac{i\mu_0 k}{4\pi}\frac{e^{ikr}}{r}(\hat{\mathbf{r}}\times\tilde{\mathbf{m}})$; tensor kuadrupol listrik $Q_{ij} = \int (3x_i'x_j' - r'^2\delta_{ij})\rho\,d\tau'$ ($\text{C m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemisahan simetri: perhatikan bahwa bagian antisimetris tepat sama dengan $\frac{1}{2}(\mathbf{r}'\times\mathbf{J})\times\hat{\mathbf{r}}$, sedangkan bagian simetris diubah lewat persamaan kontinuitas menjadi turunan waktu momen kuadrupol listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk lingkaran arus berjari-jari $b = 1,0\text{ cm}$ dialiri arus seragam $I_0 = 1,0\text{ A}$ pada $\lambda = 3,0\text{ m}$, $|\mathbf{m}| = \pi b^2 I_0 = 3,142\times 10^{-4}\text{ A m}^2$, sedangkan suku $k|\mathbf{m}| = 6,58\times 10^{-4}\text{ A m}$. Latihan: Buktikan bahwa untuk sistem dua muatan sama besar $q(t)$ berosilasi berlawanan fasa pada $\pm (d/2)\hat{\mathbf{z}}$, baik $\mathbf{p}$ maupun $\mathbf{m}$ bernilai nol sehingga E2 adalah radiasi terendah.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan orde pertama untuk merumuskan M1 dan menunjukkan keberadaan E2; radiasi E2 tidak diuraikan penuh di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi pembahasan khusus dipole magnetik pada Bab 10. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku kuadrupol listrik ketika membandingkan M1 dengan E1; keduanya muncul pada orde $(kd)$ yang <em>sama</em> dalam ekspansi umum, hanya saja untuk lingkaran arus tertutup kuadrupolnya lenyap karena $\rho = 0$.</p>
  </details>
  <details>
  <summary><h3>D. Rasio kekuatan radiasi antar-multipol dan aturan seleksi klasik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan orde besar daya radiasi E1, M1, dan E2 dalam parameter kekompakan $kd \sim v/c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penekanan daya radiasi M1 dan E2 terhadap E1 oleh faktor $(kd)^2$.</p>
  <h4>Poin bahasan</h4><p>Skala amplitudo medan $E_{E1} \propto kp$, $E_{M1} \propto k^2 m / c \sim (kd) E_{E1}$, $E_{E2} \propto k^2 Q \sim (kd) E_{E1}$; skala daya $P_{M1}/P_{E1} \sim (kd)^2$ dan $P_{E2}/P_{E1} \sim (kd)^2$; implikasi pada radiasi atomik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan karakteristik muatan $v \sim \omega d$; rasio kecepatan $v/c = \omega d/c = kd$; konstanta struktur halus atomik $\alpha \approx 1/137$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan evaluasi cepat: (1) periksa apakah $\ddot{\mathbf{p}} \ne 0$; jika ya, E1 hampir selalu mendominasi untuk $kd \ll 1$; (2) jika simetri sumber membuat $\mathbf{p} \equiv 0$, periksa $\ddot{\mathbf{m}}$ dan $\dddot{Q}_{ij}$; (3) untuk dua partikel identik dengan rasio muatan-massa $q/m$ sama, $\mathbf{p}$ sebanding posisi pusat massa sehingga radiasi dipole listrik menghilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk atom hidrogen ($d \sim a_0 = 5,29\times 10^{-11}\text{ m}$) yang memancarkan garis Lyman-$\alpha$ ($\lambda = 121,6\text{ nm}$), $kd = 2\pi d/\lambda = 2,73\times 10^{-3}$, sehingga rasio $(kd)^2 = 7,47\times 10^{-6}$ (penekanan lima orde magnitudo bagi M1/E2). Latihan: Hitung $(kd)^2$ untuk antena loop kecil $b = 2,0\text{ cm}$ pada $f = 50\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan seleksi mekanika kuantum paritas dan momentum sudut hanya dianalogikan secara klasik, tidak diturunkan dari operator $\langle f|\mathbf{r}|i\rangle$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa buku ini memusatkan bahasan utama pada E1 (Bab 4–9) sebelum beralih ke M1 (Bab 10–11). Sumber: [LandauLifshitz1980] Landau & Lifshitz (1980).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa radiasi M1 tidak pernah bisa lebih kuat daripada E1; bila geometri sumber berbentuk loop arus tertutup atau spin intrinsik, E1 lenyap sementara M1 tetap hidup.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa dipole tidak dapat memancarkan gelombang sferis isotropik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batasan topologis yang membuat radiasi elektromagnetik transversal selalu memiliki minimal satu titik nol (simpul).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan sifat transversal medan jauh ($\hat{\mathbf{r}}\cdot\mathbf{E}=0$) dengan ketidakmungkinan pola radiasi bola sempurna.</p>
  <h4>Poin bahasan</h4><p>Teorema bola berambut (<em>hairy ball theorem</em>) secara intuitif; ketiadaan radiasi monopol listrik karena kekekalan muatan $\dot{Q}=0$; simpul wajib di $\theta = 0$ dan $\theta = \pi$ pada sumbu dipole.</p>
  <h4>Definisi &amp; notasi</h4><p>Medan vektor tangensial pada permukaan bola $S^2$; syarat transversalitas $\mathbf{k}\cdot\tilde{\mathbf{E}} = 0$ di medan jauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti singkat ketiadaan radiasi monopol: distribusi muatan simetris bola berdenyut menghasilkan medan radial $\mathbf{E} = \frac{Q}{4\pi\varepsilon_0 r^2}\hat{\mathbf{r}}$ di luar bola menurut hukum Gauss dan $\mathbf{B}=0$ menurut hukum Ampère–Maxwell, sehingga $\mathbf{S} = \mathbf{0}$ di mana-mana.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di dalam kulit bola berjejari $r > R$ yang mengelilingi bola bermuatan $Q = 1,0\text{ nC}$ dengan jari-jari berosilasi $R(t) = R_0 + \delta\cos(\omega t)$, medan listrik di luar tetap konstan $E(r) = 8,99\text{ V m}^{-1}$ (pada $r = 1,0\text{ m}$) dan daya radiasi $P = 0$. Latihan: Jelaskan mengapa gelombang akustik memiliki radiasi monopol sedangkan gelombang elektromagnetik vakum tidak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan topologi aljabar formal untuk membuktikan teorema Poincaré–Hopf; cukup konsekuensi fisiknya pada antena isotropik ideal.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi fisik langsung mengapa pola radiasi paling sederhana dalam elektromagnetisme adalah $\sin^2\theta$ (Bab 6). Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira 'antena isotropik' benar-benar ada secara fisik sebagai pemancar koheren tunggal; antena isotropik dalam teori antena hanyalah acuan matematis tanpa kehilangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dipole Listrik Berosilasi (Dipole Hertz): Penurunan Medan Lengkap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan secara lengkap dan eksak seluruh komponen medan listrik dan medan magnetik dipole listrik harmonik di semua jarak $r > 0$ dalam koordinat bola $(r,\theta,\phi)$, tanpa mengorbankan suku $1/r^2$ maupun $1/r^3$.</p>
  <details>
  <summary><h3>A. Model dipole listrik ideal dan definisi sumber titik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model sumber dipole Hertz berupa arus elemen ideal sepanjang sumbu $z$ berujung reservor muatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rapat arus titik $\mathbf{J}(\mathbf{r}',t)$ dan momen dipole $\mathbf{p}(t)$ beserta kondisi kekekalan muatan di ujung-ujungnya.</p>
  <h4>Poin bahasan</h4><p>Geometri dua kutub muatan $\pm q(t)$ terpisah jarak infinitesimal $d \ll \lambda$ di sepanjang $\hat{\mathbf{z}}$; arus seragam $I(t)=\dot{q}(t)=-i\omega q_0 e^{-i\omega t}$; representasi fungsi delta Dirac $\tilde{\mathbf{J}}(\mathbf{r}') = I_0 d\,\delta^3(\mathbf{r}')\hat{\mathbf{z}} = -i\omega p_0\,\delta^3(\mathbf{r}')\hat{\mathbf{z}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipole $p_0 = q_0 d$ ($\text{C m}$); elemen arus $I_0 d = -i\omega p_0$ ($\text{A m}$); distribusi delta 3D $\delta^3(\mathbf{r}')$ ($\text{m}^{-3}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perumusan: (1) pastikan hubungan kontinuitas $I_0 = -i\omega q_0$; (2) substitusikan ke definisi $\tilde{\mathbf{p}} = q_0 d\hat{\mathbf{z}}$; (3) periksa bahwa dimensi $I_0 d$ adalah $\text{A}\cdot\text{m}$ dan dimensi $\omega p_0$ adalah $\text{s}^{-1}\cdot\text{C}\cdot\text{m} = \text{A}\cdot\text{m}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dipole dengan $q_0 = 1,00\text{ nC}$ dan $d = 2,00\text{ cm}$ berosilasi pada $f = 150\text{ MHz}$ ($\omega = 9,425\times 10^8\text{ rad s}^{-1}$) memiliki $p_0 = 2,00\times 10^{-11}\text{ C m}$ dan arus puncak $I_0 = \omega q_0 = 0,942\text{ A}$. Latihan: Hitung $q_0$ yang dibutuhkan agar elemen arus $I_0 d = 0,10\text{ A m}$ pada frekuensi $f = 10\text{ MHz}$ dengan $d = 1,0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan arus konstan sepanjang $d$ melalui reservor muatan di ujung-ujung dipole; kasus arus segitiga dibahas terpisah pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Meneruskan identitas Subbab 3.B ke perhitungan potensial vektor eksak pada Subbab 4.B. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda minus pada hubungan $I_0 = -i\omega q_0$ ketika memakai konvensi $e^{-i\omega t}$, sehingga menggeser fasa arus sebesar $180^\circ$ relatif terhadap muatan.</p>
  </details>
  <details>
  <summary><h3>B. Potensial vektor dan proyeksi ke koordinat bola</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\tilde{\mathbf{A}}(\mathbf{r})$ dari integral Helmholtz dan menguraikan vektor satuan $\hat{\mathbf{z}}$ ke basis bola $(\hat{\mathbf{r}},\hat{\boldsymbol{\theta}})$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperoleh komponen $A_r$, $A_\theta$, dan $A_\phi$ untuk dipole listrik berorientasi sumbu $z$.</p>
  <h4>Poin bahasan</h4><p>Integrasi fungsi delta menghasilkan $\tilde{\mathbf{A}}(\mathbf{r}) = \frac{\mu_0 I_0 d}{4\pi}\frac{e^{ikr}}{r}\hat{\mathbf{z}}$; identitas proyeksi $\hat{\mathbf{z}} = \cos\theta\,\hat{\mathbf{r}} - \sin\theta\,\hat{\boldsymbol{\theta}}$; simetri azimut ($\partial/\partial\phi = 0$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{A}_r = \frac{\mu_0 I_0 d}{4\pi}\frac{e^{ikr}}{r}\cos\theta$; $\tilde{A}_\theta = -\frac{\mu_0 I_0 d}{4\pi}\frac{e^{ikr}}{r}\sin\theta$; $\tilde{A}_\phi = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur proyeksi: (1) gunakan perkalian titik $\hat{\mathbf{z}}\cdot\hat{\mathbf{r}}=\cos\theta$ dan $\hat{\mathbf{z}}\cdot\hat{\boldsymbol{\theta}}=-\sin\theta$; (2) periksa kembali panjang vektor $\cos^2\theta + (-\sin\theta)^2 = 1$; (3) nyatakan dalam $p_0$ bila diinginkan dengan substitusi $I_0 d = -i\omega p_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $\theta = 30^\circ$, $\hat{\mathbf{z}} = 0,866\hat{\mathbf{r}} - 0,500\hat{\boldsymbol{\theta}}$; maka besar $|A_\theta|/|A_r| = \tan 30^\circ = 0,577$. Latihan: Verifikasi bahwa pada bidang ekuator ($\theta = \pi/2$), potensial vektor sepenuhnya berarah $-\hat{\boldsymbol{\theta}}$ (yakni searah $+\hat{\mathbf{z}}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik pengamatan di luar titik asal ($r > 0$) dan sumber pada orientasi sumbu $z$.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk menghitung operator curl pada Subbab 4.C. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada proyeksi $\hat{\mathbf{z}}\cdot\hat{\boldsymbol{\theta}}$ (menulis $+\sin\theta$ alih-alih $-\sin\theta$) karena lupa bahwa sudut polar $\theta$ diukur dari $+z$ menuju bidang $xy$.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan medan magnetik lengkap B(r,θ,t)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan operator curl dalam koordinat bola pada $\tilde{\mathbf{A}}$ untuk memperoleh satu-satunya komponen medan magnetik $\tilde{B}_\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan koeksistensi suku induksi ($1/r^2$) dan suku radiasi ($1/r$) pada medan magnetik dipole.</p>
  <h4>Poin bahasan</h4><p>Rumus curl bola untuk medan bebas ketergantungan $\phi$: $\tilde{B}_\phi = \frac{1}{r}\left[\frac{\partial}{\partial r}(r\tilde{A}_\theta) - \frac{\partial\tilde{A}_r}{\partial\theta}\right]$; pembuktian $\tilde{B}_r = \tilde{B}_\theta = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{B}_\phi(r,\theta) = \frac{\mu_0 I_0 d}{4\pi}\sin\theta\left(\frac{1}{r^2} - \frac{ik}{r}\right)e^{ikr} = \frac{\mu_0 p_0 k^2 c}{4\pi}\sin\theta\left(-\frac{i}{kr^2} - \frac{1}{r}\right)e^{ikr}$ (sesuaikan tanda dengan $I_0 = -i\omega q_0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diferensiasi: (1) kalikan $r\tilde{A}_\theta = -\frac{\mu_0 I_0 d}{4\pi}\sin\theta\,e^{ikr}$ lalu turunkan terhadap $r$ untuk mendapat suku $-ik e^{ikr}$; (2) turunkan $\tilde{A}_r$ terhadap $\theta$ untuk mendapat suku $-\sin\theta\,e^{ikr}/r$; (3) kurangkan dan bagi dengan $r$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $I_0 d = 0,100\text{ A m}$, $f = 300\text{ MHz}$ ($k = 6,287\text{ rad m}^{-1}$), pada $r = 1,00\text{ m}$ dan $\theta = \pi/2$, $|\tilde{B}_\phi| = 10^{-8}\sqrt{1 + (6,287)^2} = 6,366\times 10^{-8}\text{ T} = 63,7\text{ nT}$. Latihan: Tunjukkan bahwa dalam batas statis ($k \to 0$), $\tilde{B}_\phi$ tepat kembali ke hukum Biot–Savart untuk elemen arus $I_0 d$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan berlaku di vakum untuk $r > 0$; tidak membahas medan singularitas delta di titik asal $r = 0$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 4.B dan menghasilkan dasar untuk menghitung medan listrik via hukum Ampère–Maxwell di Subbab 4.D. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Membuang suku $1/r^2$ terlalu dini sebelum menghitung $\nabla\times\tilde{\mathbf{B}}$, sehingga kehilangan komponen $E_r$ dan $E_\theta$ pada medan dekat.</p>
  </details>
  <details>
  <summary><h3>D. Penurunan medan listrik lengkap E(r,θ,t)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kedua komponen $\tilde{E}_r$ dan $\tilde{E}_\theta$ dari hukum Ampère–Maxwell di ruang bebas ($\tilde{\mathbf{E}} = \frac{i c^2}{\omega}\nabla\times\tilde{\mathbf{B}}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi suku elektrostatis ($1/r^3$), suku induksi ($1/r^2$), dan suku radiasi ($1/r$).</p>
  <h4>Poin bahasan</h4><p>Turunan sudut menghasilkan $\tilde{E}_r \propto \cos\theta$; turunan radial menghasilkan $\tilde{E}_\theta \propto \sin\theta$; pembuktian $\tilde{E}_\phi = 0$; struktur polinomial $(1/r^3, -ik/r^2, -k^2/r)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{E}_r = \frac{\eta_0 I_0 d}{2\pi}\cos\theta\left(\frac{1}{r^2} + \frac{i}{kr^3}\right)e^{ikr}$; $\tilde{E}_\theta = \frac{\eta_0 I_0 d}{4\pi}\sin\theta\left(-\frac{ik}{r} + \frac{1}{r^2} + \frac{i}{kr^3}\right)e^{ikr}$; dengan $\frac{\eta_0 I_0 d}{4\pi} = \frac{p_0 k^2}{4\pi\varepsilon_0}\left(\frac{-i}{k}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan batas statis ($k \to 0$): substitusi $I_0 d = -i\omega p_0 = -ik c p_0$ sehingga $\eta_0 I_0 d \cdot \frac{i}{kr^3} = \frac{p_0}{\varepsilon_0 r^3}$. Hasilnya $\tilde{E}_r \to \frac{2p_0\cos\theta}{4\pi\varepsilon_0 r^3}$ dan $\tilde{E}_\theta \to \frac{p_0\sin\theta}{4\pi\varepsilon_0 r^3}$, tepat sama dengan medan dipole elektrostatis!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $I_0 d = 0,100\text{ A m}$, $f = 300\text{ MHz}$ ($k = 6,287\text{ rad m}^{-1}$, $\eta_0 = 376,730\text{ }\Omega$), pada $r = 1,00\text{ m}$ dan $\theta = \pi/2$, faktor dalam akar bernilai $\sqrt{1^2 + (1/6,287 - 6,287)^2} = \sqrt{1^2 + (-6,128)^2} = 6,209$, sehingga $|\tilde{E}_\theta| = 2,998 \times 6,209 = 18,61\text{ V m}^{-1}$. Latihan: Verifikasi bahwa pada $\theta = 0$, hanya $\tilde{E}_r$ yang tak nol dan bandingkan nilainya dengan $r = 0,10\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup suku $\delta^3(\mathbf{r})$ pada medan listrik titik asal yang hanya relevan bagi interaksi kontak hiperhalus atomik.</p>
  <h4>Keterkaitan</h4><p>Menyajikan rumus eksak utama yang dianalisis menurut zona jarak pada Bab 5. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2$ pada komponen $\tilde{E}_r$ dibandingkan koefisien $\tilde{E}_\theta$ akibat $\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}(\sin^2\theta) = 2\cos\theta$.</p>
  </details>
  <details>
  <summary><h3>E. Representasi domain waktu nyata dan keterlambatan fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan hasil fasor $(\tilde{E}_r, \tilde{E}_\theta, \tilde{B}_\phi)$ ke bentuk riil terhadap waktu $t$ dan waktu terlambat $t_r = t - r/c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan pergeseran fasa $\pi/2$ antara komponen kuasi-statis dan komponen radiasi dalam gelombang waktu nyata.</p>
  <h4>Poin bahasan</h4><p>Bagian riil $\mathrm{Re}[\tilde{\mathbf{E}} e^{-i\omega t}]$; ekspresi eksplisit dalam $\cos(\omega t_r)$ dan $\sin(\omega t_r)$; interpretasi fisik bahwa $\tilde{E}_r$ hanya membawa energi reaktif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $p(t) = p_0\cos(\omega t)$: $E_r = \frac{2p_0\cos\theta}{4\pi\varepsilon_0}\left[\frac{\cos(\omega t_r)}{r^3} - \frac{k\sin(\omega t_r)}{r^2}\right]$; $B_\phi = \frac{\mu_0 p_0\omega\sin\theta}{4\pi}\left[-\frac{\sin(\omega t_r)}{r^2} - \frac{k\cos(\omega t_r)}{r}\right]$ (verifikasi tanda terhadap $\mathrm{Re}[-i e^{i(kr-\omega t)}] = \sin(kr-\omega t) = -\sin(\omega t_r)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi fasor ke riil: selalu tulis $e^{i(kr-\omega t)} = \cos(\omega t_r) - i\sin(\omega t_r)$ karena $\omega t_r = \omega t - kr$. Kemudian kalikan dengan koefisien kompleks masing-masing suku dan ambil bagian riilnya saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $r = 10\lambda$ ($kr = 20\pi$), di $\theta = \pi/2$, suku $1/r$ memiliki rasio amplitudo terhadap suku $1/r^3$ sebesar $(kr)^2 = (20\pi)^2 \approx 3.948$, sehingga gelombang pada jarak itu praktis murni $\cos(\omega t_r)$. Latihan: Evaluasi $E_r(r,\theta,t)$ pada $t_r = 0$ dan $t_r = T/4$ untuk $p_0 = 1,0\text{ pC m}$, $f = 100\text{ MHz}$, $r = 0,50\text{ m}$, $\theta = 0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk osilasi monokromatik murni; pulsa Gauss atau <em>ring-down</em> teredam memakai bentuk umum turunan $\dot{p}(t_r)$ dan $\ddot{p}(t_r)$ pada Subbab 4.F.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan vektor Poynting sesaat pada Bab 7. Sumber: [PurcellMorin2013] Purcell & Morin (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda di dalam argumen sinus/kosinus adalah $\omega t + kr$; untuk gelombang merambat keluar, argumen wajib berbentuk $\omega(t - r/c) = \omega t - kr$.</p>
  </details>
  <details>
  <summary><h3>F. Bentuk umum dipole listrik dengan ketergantungan waktu sebarang p(t)</h3></summary>
  <p><strong>Catatan:</strong> Menyamaratakan solusi harmonik ke sembarang fungsi waktu $p(t)$ untuk mencakup pulsa, transien, dan percepatan singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan medan lengkap dalam $p(t_r)$, $\dot{p}(t_r)$, dan $\ddot{p}(t_r)$ secara langsung.</p>
  <h4>Poin bahasan</h4><p>Penggantian aturan $-i\omega \leftrightarrow \partial/\partial t_r$ dan $-\omega^2 \leftrightarrow \partial^2/\partial t_r^2$; kemunculan percepatan $\ddot{p}$ di suku $1/r$; koneksi langsung ke rumus radiasi Larmor.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{E}_{\text{rad}}(\mathbf{r},t) = \frac{\mu_0}{4\pi r}[\hat{\mathbf{r}}\times(\hat{\mathbf{r}}\times\ddot{\mathbf{p}}(t_r))] = \frac{\mu_0\ddot{p}(t_r)}{4\pi r}\sin\theta\,\hat{\boldsymbol{\theta}}$ (dengan tanda arah sesuai $\hat{\mathbf{r}}\times(\hat{\mathbf{r}}\times\hat{\mathbf{z}}) = -\sin\theta\hat{\boldsymbol{\theta}}$); $\mathbf{B}_{\text{rad}} = \frac{\mu_0}{4\pi cr}[\ddot{\mathbf{p}}(t_r)\times\hat{\mathbf{r}}]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan arah: cek $\mathbf{E}_{\text{rad}}\times\mathbf{B}_{\text{rad}}$ menggunakan perkalian tripel vektor untuk memastikan arah vektor Poynting selalu tepat mengarah ke $+\hat{\mathbf{r}}$ keluar dari sumber, apa pun tanda $\ddot{p}(t_r)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah elektron ($e = 1,602\times 10^{-19}\text{ C}$) berosilasi dengan percepatan puncak $a_0 = 1,0\times 10^{16}\text{ m s}^{-2}$, sehingga $|\ddot{\mathbf{p}}| = ea_0 = 1,602\times 10^{-3}\text{ C m s}^{-2}$. Pada $r = 1,0\text{ m}$ dan $\theta = \pi/2$, $|\mathbf{E}_{\text{rad}}| = 10^{-7}\times 1,602\times 10^{-3} = 1,602\times 10^{-10}\text{ V m}^{-1}$. Latihan: Untuk pulsa arus Gaussian $p(t) = p_0 e^{-t^2/\tau^2}$, hitung bentuk waktu $\ddot{p}(t_r)$ dan tentukan posisi puncak medan radiasi.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid selama syarat dipole kecil terpenuhi untuk seluruh komponen frekuensi utama pulsa ($c\tau \gg d$).</p>
  <h4>Keterkaitan</h4><p>Membuka jalan langsung bagi penurunan daya total Larmor untuk muatan terpercepat sebarang pada Bab 8. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira percepatan konstan selama selang terbatas selalu menghasilkan gelombang sinusoidal; bentuk gelombang medan jauh selalu merupakan replika terdelay dari $\ddot{\mathbf{p}}(t_r)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Zona Medan Dekat Reaktif (Reactive Near-Field), Transisi, dan Medan Jauh (Far-Field)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif perubahan perilaku fasa, arah energi, dan geometri gelombang saat jarak pengamatan berubah dari $kr \ll 1$ melintasi $kr \sim 1$ menuju $kr \gg 1$.</p>
  <details>
  <summary><h3>A. Definisi standar tiga wilayah medan menurut IEEE Std 145</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan batas konvensional wilayah medan di sekitar radiator dan menyesuaikan batas tersebut untuk dipole kecil elektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan wilayah Fresnel (radiating near-field) muncul dan kapan ia hilang untuk dipole Hertz.</p>
  <h4>Poin bahasan</h4><p>Tiga wilayah menurut IEEE Std 145-1993: (1) <em>reactive near-field</em> ($r < 0,62\sqrt{D^3/\lambda}$), (2) <em>radiating near-field</em>/Fresnel ($0,62\sqrt{D^3/\lambda} \le r < 2D^2/\lambda$), (3) <em>far-field</em>/Fraunhofer ($r \ge 2D^2/\lambda$); khusus dipole kecil ($D \ll \lambda$), batas fisika dikendalikan oleh $kr = 1$ ($r = \lambda/(2\pi)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Radius batas fasa dipole $r_0 \equiv 1/k = \lambda/(2\pi) \approx 0,159\lambda$ ($\text{m}$); parameter tak berdimensi $kr$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan zona untuk dipole kecil: hitung $r_0 = \lambda/(2\pi)$. Bila $r \ll r_0$ ($kr \le 0,1$), gunakan aproksimasi medan dekat reaktif; bila $0,1 < kr < 10$, pertahankan seluruh tiga suku; bila $r \ge 10 r_0$ ($kr \ge 10$), gunakan aproksimasi medan jauh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk pemancar FM $f = 100\text{ MHz}$ ($\lambda = 2,998\text{ m}$), radius transisi $r_0 = \lambda/(2\pi) = 0,477\text{ m}$; batas praktis medan jauh ($kr \ge 10$) mulai di $r \approx 4,77\text{ m}$. Latihan: Hitung $r_0$ dan $2D^2/\lambda$ untuk dipole $D = 0,05\text{ m}$ pada $f = 2,40\text{ GHz}$ ($\lambda = 0,125\text{ m}$) dan periksa apakah zona Fresnel eksis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas karakterisasi zona Fresnel untuk antena reflektor parabola besar atau array planar lebar.</p>
  <h4>Keterkaitan</h4><p>Menggunakan ekspresi medan lengkap Bab 4 dan menguji batas $kr \ll 1$ di Subbab 5.B. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus batas $r = 2D^2/\lambda$ secara membabi buta pada dipole sangat pendek ($D = \lambda/100$), yang menghasilkan $2D^2/\lambda = 0,0002\lambda$, jauh di dalam zona reaktif!</p>
  </details>
  <details>
  <summary><h3>B. Rezim medan dekat reaktif (kr ≪ 1): sifat kuasi-statis dan beda fasa 90°</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dominasi suku $1/r^3$ pada $\mathbf{E}$ dan $1/r^2$ pada $\mathbf{B}$ beserta hubungan fasa kuadratur di antara keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa daya aktif bersih di medan dekat kecil dibandingkan energi reaktif yang bolak-balik setiap seperempat siklus.</p>
  <h4>Poin bahasan</h4><p>Ekspresi limit $kr \ll 1$: $\tilde{E}_r \approx \frac{2p_0\cos\theta}{4\pi\varepsilon_0 r^3}$, $\tilde{E}_\theta \approx \frac{p_0\sin\theta}{4\pi\varepsilon_0 r^3}$, $\tilde{B}_\phi \approx -\frac{i\mu_0\omega p_0\sin\theta}{4\pi r^2}$; beda fasa $\pi/2$ antara $\tilde{\mathbf{E}}$ dan $\tilde{\mathbf{B}}$; rasio impedansi gelombang membesar drastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio amplitudo lokal medan dekat (di $\theta = \pi/2$): $Z_w = \frac{|\tilde{E}_\theta|}{|\tilde{H}_\phi|} \approx \frac{\eta_0}{kr} \gg \eta_0$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kuadratur: karena $\tilde{E}_\theta$ riil dan $\tilde{H}_\phi$ imajiner murni (untuk $p_0$ riil), rata-rata waktu $\frac{1}{2}\mathrm{Re}[\tilde{E}_\theta\tilde{H}_\phi^*]$ pada orde terendah bernilai nol, menandakan energi tersimpan secara kapasitif di sekitar dipole.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $kr = 0,10$ di $\theta = \pi/2$, impedansi gelombang dipole listrik mencapai $Z_w \approx \eta_0/0,10 = 3.767\text{ }\Omega$ (sepuluh kali impedansi vakum), sehingga medan listrik sangat dominan dibanding medan magnet. Latihan: Tunjukkan bahwa rasio $|\tilde{E}_r|/|\tilde{E}_\theta|$ pada $kr \ll 1$ adalah $2|\cot\theta|$, sedangkan pada $kr \gg 1$ mendekati nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kopling induktif/kapasitif nirkabel jarak dekat (NFC/WPT) antar-dua kumparan.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung dengan rezim medan jauh pada Subbab 5.C; menyiapkan perbandingan impedansi gelombang pada Subbab 5.D. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa di zona medan dekat tidak ada radiasi sama sekali; komponen radiasi $1/r$ tetap ada, hanya saja tersembunyi di bawah amplitudo besar suku $1/r^3$.</p>
  </details>
  <details>
  <summary><h3>C. Rezim medan jauh (kr ≫ 1): gelombang bidang lokal dan transversalitas</h3></summary>
  <p><strong>Catatan:</strong> Mereduksi medan lengkap dipole pada batas $kr \gg 1$ menjadi gelombang bidang transversal lokal (TEM lokal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ortogonalitas saling tegak lurus $(\hat{\mathbf{r}}, \hat{\boldsymbol{\theta}}, \hat{\boldsymbol{\phi}})$ serta rasio tetap $|\mathbf{E}|/|\mathbf{B}| = c$.</p>
  <h4>Poin bahasan</h4><p>Suku dominan $1/r$: $\tilde{E}_\theta \approx -\frac{i\eta_0 k I_0 d}{4\pi r}\sin\theta\,e^{ikr}$, $\tilde{B}_\phi \approx -\frac{i\mu_0 k I_0 d}{4\pi r}\sin\theta\,e^{ikr}$, $\tilde{E}_r = \mathcal{O}(1/r^2) \to 0$; fasa $\tilde{E}_\theta$ dan $\tilde{B}_\phi$ sefasa penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio medan jauh: $\tilde{\mathbf{B}}_{\text{far}} = \frac{1}{c}(\hat{\mathbf{r}}\times\tilde{\mathbf{E}}_{\text{far}})$ dan $\frac{|\tilde{E}_\theta|}{|\tilde{H}_\phi|} = \eta_0 = 376,730\text{ }\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan TEM lokal: (1) uji $\hat{\mathbf{r}}\cdot\tilde{\mathbf{E}}_{\text{far}} = 0$; (2) uji $\hat{\mathbf{r}}\cdot\tilde{\mathbf{B}}_{\text{far}} = 0$; (3) uji $\tilde{\mathbf{E}}_{\text{far}}\cdot\tilde{\mathbf{B}}_{\text{far}} = 0$; (4) pastikan $\tilde{\mathbf{E}}_{\text{far}}\times\tilde{\mathbf{B}}_{\text{far}}$ searah $+\hat{\mathbf{r}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $I_0 d = 0,100\text{ A m}$, $f = 300\text{ MHz}$ ($k = 6,287\text{ rad m}^{-1}$), pada $r = 100\text{ m}$ dan $\theta = \pi/2$, $|\tilde{E}_\theta| = 0,1884\text{ V m}^{-1}$ dan $|\tilde{B}_\phi| = |\tilde{E}_\theta|/c = 6,285\times 10^{-10}\text{ T}$. Latihan: Hitung kesalahan relatif jika $\tilde{E}_r$ diabaikan pada $r = 10\lambda$ ($\theta = 45^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan atenuasi atmosferik atau hamburan lingkungan; mengasumsikan perambatan ruang bebas ideal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar langsung bagi pola radiasi $\sin^2\theta$ pada Bab 6 dan polarisasi medan jauh pada Bab 9. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang bola dipole di medan jauh benar-benar merupakan gelombang bidang global; gelombang tersebut hanya tampak bidang secara lokal pada jendela pengamatan kecil yang memenuhi $\Delta\theta \ll 1$.</p>
  </details>
  <details>
  <summary><h3>D. Zona peralihan (kr ~ 1) dan evolusi impedansi gelombang Z_w(kr)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana impedansi gelombang $Z_w = |\tilde{E}_\theta|/|\tilde{H}_\phi|$ dan selisih fasa antara $E_\theta$ dan $H_\phi$ meluruh mulus menuju nilai vakum $\eta_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung secara eksak $|Z_w|/\eta_0$ sebagai fungsi $kr$ untuk dipole listrik.</p>
  <h4>Poin bahasan</h4><p>Rasio kompleks $Z_w(kr) = \eta_0 \frac{1 - ikr - (kr)^2}{-ikr - (kr)^2}$; grafik amplitudo dan sudut fasa terhadap $kr$; puncak resonansi kecil di sekitar $kr \approx 1$; konvergensi asimtotik ke $\eta_0$ dan fasa $0^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi rasio impedansi: $\frac{Z_w}{\eta_0} = \frac{-i(kr)^2 + kr + i}{-i(kr)^2 + kr}$ (ekuivalen bentuk dari $\tilde{E}_\theta/\tilde{H}_\phi$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan numerik: tulis $x = kr$. Hitung pembilang $N = (1 - x^2) - ix$ dan penyebut $D = -x^2 - ix$ (dengan tanda sesuai konvensi Bab 4). Maka $|Z_w|/\eta_0 = |N|/|D| = \frac{\sqrt{(1-x^2)^2 + x^2}}{\sqrt{x^4 + x^2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di $x = kr = 1$, $|N| = \sqrt{0 + 1} = 1$ dan $|D| = \sqrt{1 + 1} = \sqrt{2}$, sehingga $|Z_w|/\eta_0 = 1/\sqrt{2} \approx 0,707$ ($|Z_w| = 266,4\text{ }\Omega$) — lebih <em>rendah</em> daripada $\eta_0$! Di $x = 0,5$, $|Z_w|/\eta_0 = \sqrt{0,5625 + 0,25}/\sqrt{0,0625 + 0,25} = 1,612$. Latihan: Hitung $|Z_w|/\eta_0$ pada $x = 2,0$ dan $x = 5,0$ untuk memeriksa konvergensi ke $1,000$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup impedansi gelombang dipole magnetik di subbab ini; perbandingan E1 vs M1 disatukan pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan analisis batas Bab 5.B–5.C dan menjelaskan perilaku medan di dekat batas radiasi. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira $|Z_w|/\eta_0$ meluruh secara monoton dari $\infty$ menuju $1$; untuk dipole listrik, $|Z_w|/\eta_0$ memiliki titik minimum di bawah $1$ di dekat $kr \approx 1,2$ sebelum naik kembali mendekati $1$.</p>
  </details>
  <details>
  <summary><h3>E. Kecepatan fasa lokal dan keterlambatan fasa anomal di dekat sumber</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pergeseran fasa nonlinier $\arg(\tilde{E}_\theta)$ terhadap $kr$ yang membuat kecepatan fasa lokal tampak melebihi $c$ di dekat dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung pergeseran fasa gelombang dipole relatif terhadap gelombang bola murni $e^{ikr}/r$.</p>
  <h4>Poin bahasan</h4><p>Sudut fasa $\Phi(x) = x + \arctan(\dots)$; turunan $d\Phi/dx$ sebagai indeks kecepatan fasa lokal $v_p/c = (d\Phi/dx)^{-1}$; bukti bahwa tidak ada pelanggaran kausalitas karena kecepatan sinyal tetap $c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fasa total $\tilde{E}_\theta$; kecepatan fasa $v_p = \omega / (d\Phi/dr)$ ($\text{m s}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik: pisahkan fasa propagasi murni $kr$ dari fasa rasional $\delta(kr)$ akibat suku $1/r^2$ dan $1/r^3$. Amati bahwa $\delta(kr) \to \text{konstan}$ untuk $kr \gg 1$ sehingga $d\Phi/dr \to k$ dan $v_p \to c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk komponen magnetik $\tilde{B}_\phi \propto (1 - ix)e^{ix}$, fasa rasionalnya $\delta_B(x) = -\arctan(x)$ sehingga $d\Phi_B/dx = 1 - \frac{1}{1+x^2} = \frac{x^2}{1+x^2}$. Pada $x = 1$, $v_p = 2c$! Pada $x = 10$, $v_p = 1,010c$. Latihan: Hitung $v_p/c$ untuk medan magnetik pada $x = 0,5$ dan $x = 3,0$, lalu jelaskan mengapa laju propagasi energi tetap $\le c$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan difokuskan pada dipole listrik harmonik; teorema kecepatan sinyal Brillouin dalam medium dispersif berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis struktur spasial Bab 5 sebelum masuk ke karakterisasi sudut pola radiasi pada Bab 6. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan kecepatan fasa lokal $v_p > c$ di zona $kr \sim 1$ sebagai transmisi informasi superluminal; efek tersebut murni akibat interferensi antara medan kuasi-statis dan medan radiasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pola Radiasi sin²θ, Intensitas Sudut, dan Direktivitas Dipole</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengubah medan jauh dipole listrik menjadi besaran energetik arah: kerapatan daya, intensitas radiasi $U(\theta,\phi)$, sudut setengah-daya, dan direktivitas maksimum $D_0 = 1,5$.</p>
  <details>
  <summary><h3>A. Kerapatan daya rata-rata dan penurunan pola sin²θ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketergantungan sudut $\sin^2\theta$ pada rapat daya radiasi dari medan jauh $\tilde{E}_\theta$ dan $\tilde{H}_\phi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola medan ($|\sin\theta|$) dari pola daya ($\sin^2\theta$).</p>
  <h4>Poin bahasan</h4><p>Rapat daya rata-rata $\langle S_r \rangle = \frac{1}{2\eta_0}|\tilde{E}_\theta|^2 = \frac{\eta_0 k^2 I_0^2 d^2}{32\pi^2 r^2}\sin^2\theta$; normalisasi pola $F(\theta) = \sin^2\theta$; simetri rotasi azimut (bentuk donat/torus).</p>
  <h4>Definisi &amp; notasi</h4><p>Intensitas radiasi $U(\theta,\phi) \equiv r^2 \langle S_r \rangle = U_{\text{max}}\sin^2\theta$ ($\text{W sr}^{-1}$); $U_{\text{max}} = \frac{\eta_0 k^2 I_0^2 d^2}{32\pi^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur normalisasi pola: (1) pastikan berada di medan jauh sehingga $r^2\langle S_r\rangle$ independen dari $r$; (2) cari nilai maksimum $U_{\text{max}}$ di $\theta = \pi/2$; (3) bagi $U(\theta)$ oleh $U_{\text{max}}$; (4) nyatakan pula dalam skala desibel $F_{\text{dB}}(\theta) = 10\log_{10}(\sin^2\theta) = 20\log_{10}|\sin\theta|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $\theta = 30^\circ$, pola daya bernilai $\sin^2 30^\circ = 0,250$ ($-6,02\text{ dB}$), sementara pola medan bernilai $\sin 30^\circ = 0,500$ ($-6,02\text{ dB}$). Pada $\theta = 60^\circ$, daya bernilai $0,750$ ($-1,25\text{ dB}$). Latihan: Tentukan sudut $\theta$ tempat kerapatan daya tepat bernilai $10\%$ dari maksimumnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk dipole listrik ideal di ruang bebas tanpa refleksi tanah atau benda konduktor di sekitarnya.</p>
  <h4>Keterkaitan</h4><p>Mengambil ekspresi medan jauh Subbab 5.C; menyiapkan perhitungan lebar berkas pada Subbab 6.B. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa penurunan medan menjadi $0,500$ berarti penurunan daya $3\text{ dB}$; daya sebanding kuadrat medan sehingga $0,5^2 = 0,25$ yang berarti $-6\text{ dB}$.</p>
  </details>
  <details>
  <summary><h3>B. Irisan bidang E (elevasi) dan bidang H (azimut) serta HPBW</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar berkas setengah-daya (<em>Half-Power Beamwidth</em>, HPBW) dan membandingkan potongan polar bidang $E$ dengan bidang $H$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa potongan bidang $E$ berbentuk angka delapan ($\sin^2\theta$), sedangkan potongan bidang $H$ berbentuk lingkaran sempurna.</p>
  <h4>Poin bahasan</h4><p>Bidang $E$ ($\phi = \text{konstan}$, memuat sumbu dipole): pola $\sin^2\theta$; bidang $H$ ($\theta = \pi/2$, ekuator): pola konstan $1$; sudut setengah-daya $\sin^2\theta = 1/2 \implies \theta = 45^\circ$ dan $135^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar berkas setengah-daya $\text{HPBW} = 135^\circ - 45^\circ = 90^\circ$ ($\pi/2\text{ rad}$); <em>first-null beamwidth</em> $\text{FNBW} = 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan HPBW: (1) selesaikan $F(\theta) = 0,5$ pada rentang $[0, \pi]$; (2) ambil dua solusi yang mengapit maksimum $\theta = \pi/2$; (3) hitung selisihnya dalam derajat atau radian.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk pola medan $|\sin\theta|$, titik setengah-daya berada pada $|\sin\theta| = 1/\sqrt{2} = 0,7071$, yakni $\theta = 45^\circ$ dan $135^\circ$, memberikan $\text{HPBW} = 90^\circ$. Latihan: Jika pola daya dimodifikasi secara hipotetis menjadi $\sin^4\theta$, hitung HPBW-nya dan bandingkan dengan dipole Hertz.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan <em>sidelobe level</em> karena pola dipole tunggal tidak memiliki cuping samping.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 6.A dan menyiapkan integrasi sudut ruang pada Subbab 6.C. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Mengukur HPBW dari titik daya $0,25$ (setengah amplitudo medan) alih-alih $0,50$ (setengah daya), sehingga salah memperoleh $\text{HPBW} = 120^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Sudut ruang berkas Ω_A dan perhitungan direktivitas dipole</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan pola radiasi ternormalisasi ke seluruh permukaan bola untuk mendapatkan sudut ruang berkas $\Omega_A$ dan direktivitas maksimum $D_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara analitik bahwa direktivitas dipole pendek adalah tepat $D_0 = 3/2 = 1,5$ ($1,76\text{ dBi}$).</p>
  <h4>Poin bahasan</h4><p>Integral $\Omega_A = \int_0^{2\pi} d\phi \int_0^\pi \sin^2\theta \sin\theta\,d\theta = 2\pi \cdot \frac{4}{3} = \frac{8\pi}{3}\text{ sr}$; definisi $D_0 = \frac{4\pi}{\Omega_A} = \frac{3}{2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut ruang total bola $4\pi\text{ sr}$; sudut ruang berkas dipole $\Omega_A = \frac{8\pi}{3} \approx 8,378\text{ sr}$; direktivitas $D(\theta) = \frac{3}{2}\sin^2\theta$; $D_0\text{ (dBi)} = 10\log_{10}(1,5) \approx 1,761\text{ dBi}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah integrasi: substitusi $u = \cos\theta$, $du = -\sin\theta\,d\theta$, sehingga $\int_0^\pi \sin^3\theta\,d\theta = \int_{-1}^{1}(1-u^2)\,du = 2 - \frac{2}{3} = \frac{4}{3}$. Kalikan $2\pi$ untuk integrasi azimut $\phi$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pemancar dipole tanpa rugi memancarkan daya total $P_{\text{rad}} = 10,0\text{ W}$. Intensitas isotropik acuan $U_0 = P_{\text{rad}}/(4\pi) = 0,7958\text{ W sr}^{-1}$, sedangkan intensitas puncak di ekuator $U_{\text{max}} = 1,5 \times 0,7958 = 1,194\text{ W sr}^{-1}$. Latihan: Hitung rapat daya $\langle S_r\rangle$ pada jarak $r = 1,00\text{ km}$ di sudut $\theta = 60^\circ$ untuk $P_{\text{rad}} = 10,0\text{ W}$.</p>
  <h4>Batas Cakupan</h4><p>Direktivitas $D_0$ dihitung tanpa rugi konduktor; penguatan (<em>gain</em>) $G = e_{\text{rad}} D_0$ dengan efisiensi radiasi $e_{\text{rad}}$ disinggung sekilas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan terhadap dipole setengah-gelombang ($1,64 = 2,15\text{ dBi}$) pada Bab 13. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena dipole pendek sangat kecil, direktivitasnya lebih kecil dari $1$; setiap radiator non-isotropik memiliki direktivitas maksimum <em>selalu</em> lebih besar daripada $1$.</p>
  </details>
  <details>
  <summary><h3>D. Representasi tiga dimensi permukaan donat dan garis kontur</h3></summary>
  <p><strong>Catatan:</strong> Membangun deskripsi geometris permukaan radiasi 3D berbentuk torus tanpa lubang (<em>horn torus</em>) yang sumbu simetrinya berimpit dengan sumbu dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan persamaan polar $R(\theta) = \sin^2\theta$ dengan proyeksi Kartesius 3D untuk pemetaan visual.</p>
  <h4>Poin bahasan</h4><p>Koordinat permukaan $(x,y,z) = (\sin^3\theta\cos\phi, \sin^3\theta\sin\phi, \sin^2\theta\cos\theta)$; lokasi maksimum radial pada $z=0$; kelengkungan nol di titik asal $(0,0,0)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor posisi permukaan $\mathbf{R}(\theta,\phi) = U_{\text{norm}}(\theta)\hat{\mathbf{r}}$; luas penampang efektif terhadap arah penerimaan $A_e(\theta) = \frac{\lambda^2}{4\pi}D(\theta)$ ($\text{m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi sudut penerima: dengan prinsip resiprositas, dipole yang sama saat menerima gelombang datang dari sudut $\theta$ memiliki daya terima maksimum sebanding $\sin^2\theta$ (dengan syarat polarisasi cocok).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f = 100\text{ MHz}$ ($\lambda = 2,998\text{ m}$), luas efektif maksimum dipole pendek ($D_0 = 1,5$) adalah $A_{e,\text{max}} = \frac{1,5 \lambda^2}{4\pi} = 1,073\text{ m}^2$. Nilai ini <em>independen</em> dari panjang $d$ selama $d \ll \lambda$ dan tanpa rugi! Latihan: Hitung $A_e(\theta)$ pada $\theta = 30^\circ$ untuk $f = 300\text{ MHz}$.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan visual hanya menyajikan bentuk analitik dan titik kontrol; kode grafik interaktif tidak termasuk dalam cetak biru ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 6.C dengan batas penerimaan di zona bayangan sumbu ($\theta = 0$). Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Menyangka luas efektif dipole pendek $A_e$ harus sebanding dengan luas fisik kawatnya; secara fisik, jika tidak ada rugi ohmik dan impedansi cocok, luas tangkapan efektifnya tetap $1,5\lambda^2/(4\pi)$.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh orientasi dipole dan koordinat lokal miring</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi pola $\sin^2\theta$ untuk momen dipole $\mathbf{p}$ yang diarahkan sembarang $\hat{\mathbf{p}}$ terhadap pengamat $\hat{\mathbf{r}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan pola radiasi secara bebas-koordinat melalui $|\hat{\mathbf{r}}\times\hat{\mathbf{p}}|^2$.</p>
  <h4>Poin bahasan</h4><p>Identitas $\sin^2\psi = 1 - (\hat{\mathbf{r}}\cdot\hat{\mathbf{p}})^2 = |\hat{\mathbf{r}}\times\hat{\mathbf{p}}|^2$; kasus dipole horizontal sepanjang sumbu $x$; aplikasi pada penentuan arah <em>null</em> untuk pelacakan radio sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara sumbu dipole dan arah pengamatan $\psi = \arccos(\hat{\mathbf{r}}\cdot\hat{\mathbf{p}})$; faktor arah bebas-koordinat $F(\hat{\mathbf{r}}) = 1 - (\hat{\mathbf{r}}\cdot\hat{\mathbf{p}})^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi untuk dipole miring: (1) normalisasi $\hat{\mathbf{p}} = \mathbf{p}/|\mathbf{p}|$; (2) tulis $\hat{\mathbf{r}} = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$; (3) hitung perkalian titik $\hat{\mathbf{r}}\cdot\hat{\mathbf{p}}$; (4) kuadratkan dan kurangkan dari $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dipole berorientasi sepanjang $\hat{\mathbf{p}} = \hat{\mathbf{x}}$ diamati di bidang horizontal ($\theta = \pi/2$): $\hat{\mathbf{r}}\cdot\hat{\mathbf{p}} = \cos\phi$, sehingga pola daya menjadi $1 - \cos^2\phi = \sin^2\phi$ (nol sepanjang $\pm x$, maksimum sepanjang $\pm y$). Latihan: Tentukan pola radiasi di bidang $xz$ untuk dipole yang miring $45^\circ$ di antara sumbu $x$ dan $z$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas array beberapa dipole dengan beda fasa; hanya orientasi satu dipole tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi modal langsung untuk menghitung radiasi dua dipole ortogonal (polarisasi melingkar) pada Bab 9 dan hamburan Rayleigh pada Bab 16. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa rotasi dipole ke sumbu horizontal membuat pola di bidang ekuator bumi tetap isotropik; pola di bidang tanah menjadi berbentuk angka delapan yang memiliki dua arah mati (<em>null</em>).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Vektor Poynting, Fluks Energi Sesaat, dan Rata-Rata Siklus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan teorema Poynting sebagai neraca kekekalan energi elektromagnetik untuk memisahkan secara tegas fluks energi reaktif yang berosilasi bolak-balik di dekat dipole dari fluks radiasi searah yang lepas ke takhingga.</p>
  <details>
  <summary><h3>A. Teorema Poynting lokal dan global dalam ruang hampa</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kontinuitas energi elektromagnetik langsung dari hukum Faraday dan Ampère–Maxwell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi suku kerapatan energi $u$, vektor Poynting $\mathbf{S}$, dan kerja mekanis pada arus $-\mathbf{E}\cdot\mathbf{J}$.</p>
  <h4>Poin bahasan</h4><p>Persamaan diferensial $\frac{\partial u}{\partial t} + \nabla\cdot\mathbf{S} = -\mathbf{E}\cdot\mathbf{J}$; bentuk integral pada volume $V$ berbatas permukaan tertutup $\partial V$; makna fisis tanda negatif pada kerja listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan energi $u = \frac{1}{2}\left(\varepsilon_0 E^2 + \frac{1}{\mu_0}B^2\right)$ ($\text{J m}^{-3}$); vektor Poynting $\mathbf{S} = \frac{1}{\mu_0}(\mathbf{E}\times\mathbf{B}) = \mathbf{E}\times\mathbf{H}$ ($\text{W m}^{-2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penurunan: (1) titikkan hukum Ampère–Maxwell dengan $\mathbf{E}$; (2) titikkan hukum Faraday dengan $\mathbf{H}$; (3) kurangkan kedua persamaan dan terapkan identitas vektor $\nabla\cdot(\mathbf{E}\times\mathbf{H}) = \mathbf{H}\cdot(\nabla\times\mathbf{E}) - \mathbf{E}\cdot(\nabla\times\mathbf{H})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk gelombang bidang $E_0 = 10,0\text{ V m}^{-1}$ di vakum, $u_E = \frac{1}{2}\varepsilon_0 E_0^2 = 4,427\times 10^{-10}\text{ J m}^{-3}$, $u_B = u_E$, sehingga $u_{\text{total}} = 8,854\times 10^{-10}\text{ J m}^{-3}$ dan $S = c u_{\text{total}} = 0,2654\text{ W m}^{-2}$. Latihan: Verifikasi konsistensi satuan SI dari $\mathbf{E}\times\mathbf{H}$ ($\text{V m}^{-1}\times\text{A m}^{-1} = \text{W m}^{-2}$).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada ruang hampa (tanpa kontroversi Abraham–Minkowski dalam medium polarisabel).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis untuk menghitung komponen $S_r$ dan $S_\theta$ dipole pada Subbab 7.B. Sumber: [Poynting1884] Poynting (1884).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan vektor Poynting lokal di medan statis silang ($\mathbf{E}\times\mathbf{B} \ne 0$) dengan radiasi nyata; energi hanya benar-benar keluar bila divergensi atau fluks permukaan tertutup rata-ratanya tak nol.</p>
  </details>
  <details>
  <summary><h3>B. Komponen radial S_r dan komponen polar S_θ di semua jarak r</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi vektor Poynting kompleks $\mathbf{S}_c = \frac{1}{2}\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*$ untuk medan lengkap dipole listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan bagian riil (daya aktif/radiasi) dari bagian imajiner (daya reaktif tersimpan).</p>
  <h4>Poin bahasan</h4><p>Perkalian silang $\tilde{S}_r = \frac{1}{2}\tilde{E}_\theta\tilde{H}_\phi^*$ dan $\tilde{S}_\theta = -\frac{1}{2}\tilde{E}_r\tilde{H}_\phi^*$; pembuktian bahwa $\mathrm{Re}[\tilde{S}_r] \propto 1/r^2$ <em>eksak</em> di semua $r > 0$, sedangkan $\mathrm{Re}[\tilde{S}_\theta] \equiv 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{S}_c = \frac{1}{2}\tilde{\mathbf{E}}\times\tilde{\mathbf{H}}^*$; komponen radial eksak $\mathrm{Re}[\tilde{S}_r] = \frac{\eta_0 k^2 I_0^2 d^2}{32\pi^2 r^2}\sin^2\theta$; bagian reaktif $\mathrm{Im}[\tilde{S}_r] \propto -\frac{1}{k r^5}(1 - \dots)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi saling-hapus: tulis $(1 - ix + \frac{i}{x})(1 + ix)$ untuk $\tilde{S}_r$. Hasilnya menghasilkan bagian riil $(1 + x^2) - 1 = x^2$ tepat tanpa suku $1/r^4$ maupun $1/r^6$! Karena semua suku daya aktif lain saling meniadakan, fluks daya aktif keluar melalui <em>setiap</em> bola berjejari $r > 0$ selalu bernilai sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di $x = kr = 1$ dan $\theta = \pi/2$, bagian riil dari $(1 - i + i)(1 + i)$ bernilai $1,000$ sedangkan bagian imajinernya $+1,000$, sehingga besar daya reaktif sama dengan daya aktif. Di $x = 0,1$, rasio $|\mathrm{Im}[\tilde{S}_r]|/\mathrm{Re}[\tilde{S}_r] = 1/x^3 = 1.000$! Latihan: Hitung rasio $|\mathrm{Im}[\tilde{S}_\theta]|/\mathrm{Re}[\tilde{S}_r]$ pada $x = 0,5$ dan $\theta = 45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Analisis mengasumsikan sumber monokromatik tunak; tidak membahas aliran energi transien saat pemancar baru dinyalakan.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan medan lengkap Bab 4 dengan kekekalan fluks bola pada Subbab 7.C. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira suku daya aktif radiasi $1/r^2$ baru 'muncul' setelah melewati batas $r = \lambda/(2\pi)$; secara eksak $\mathrm{Re}[\tilde{S}_r] \propto r^{-2}$ berlaku di <em>semua</em> radius $r > 0$.</p>
  </details>
  <details>
  <summary><h3>C. Konservasi daya melalui bola konsentris dari dekat hingga takhingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara integral bahwa daya total $P(r) = \oint_{S_r}\langle\mathbf{S}\rangle\cdot d\mathbf{a}$ tidak bergantung pada radius $r$ di luar sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesesuaian hukum Gauss daya radiasi ($\nabla\cdot\langle\mathbf{S}\rangle = 0$ untuk $r > 0$) dengan daya input sumber.</p>
  <h4>Poin bahasan</h4><p>Identitas $\nabla\cdot\mathrm{Re}[\mathbf{S}_c] = 0$ di ruang hampa; pembatalan sempurna $r^2 \cdot r^{-2} = 1$; batas permukaan kecil $r \to 0$ menghubungkan daya radiasi dengan kerja mekanis $-\int\langle\mathbf{E}\cdot\mathbf{J}\rangle\,d\tau'$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya total konstan $P = \oint_{S_r} \mathrm{Re}[\tilde{S}_r] r^2 \sin\theta\,d\theta\,d\phi = \frac{\eta_0 k^2 I_0^2 d^2}{12\pi}$ ($\text{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan neraca energi: (1) pilih dua bola konsentris $r_1 = 0,01\lambda$ dan $r_2 = 100\lambda$; (2) hitung $\langle S_r \rangle \cdot 4\pi r^2 \cdot (2/3)$ pada keduanya; (3) pastikan selisihnya nol untuk vakum tanpa rugi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $I_0 d = 0,100\text{ A m}$ pada $f = 300\text{ MHz}$ ($k = 6,287\text{ rad m}^{-1}$), $P = \frac{376,730 \times (6,287)^2 \times 0,01}{12\pi} = 3,950\text{ W}$. Nilai daya yang melewati bola $r = 1\text{ cm}$ sama persis ($3,950\text{ W}$) dengan yang melewati bola $r = 1\text{ km}$. Latihan: Hitung kerapatan daya rata-rata di ekuator pada kedua jarak tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan penyerapan dielektrik atau rugi tanah di luar bola pengamatan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar identifikasi impedansi radiasi pada Bab 12. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menghitung $P$ dengan mengintegralkan $|\mathbf{S}_c|$ alih-alih $\mathrm{Re}[\mathbf{S}_c]$, yang menyebabkan hasil melonjak takhingga saat $r \to 0$.</p>
  </details>
  <details>
  <summary><h3>D. Energi reaktif dan aliran energi bolak-balik di sekitar dipole</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis bagaimana komponen $\mathrm{Im}[\tilde{S}_r]$ dan $\mathrm{Im}[\tilde{S}_\theta]$ mengalir keluar dan kembali ke dipole dua kali setiap periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan energi terperangkap di zona dekat ($u_E - u_B \ne 0$) dari energi lepas ($u_E = u_B$).</p>
  <h4>Poin bahasan</h4><p>Selisih energi elektrik dan magnetik $u_E - u_B \propto \mathrm{Im}[\nabla\cdot\mathbf{S}_c]/(-2\omega)$; faktor kualitas $Q$ radiator kecil (Chua/Chu–Harrington secara konseptual); mengapa dipole pendek memiliki $Q$ sangat besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas $Q = \frac{2\omega \max(W_E, W_B)}{P_{\text{rad}}}$; pada dipole kecil $Q \approx \frac{1}{(ka)^3} + \frac{1}{ka}$ untuk batas bola Chua radius $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan skala praktis: memperkecil dimensi dipole relatif terhadap $\lambda$ meningkatkan energi reaktif tersimpan secara drastis ($1/(ka)^3$), sehingga mempersempit lebar pita operasi secara fundamental.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk bola pengungkung berjejari $a = 0,05\lambda$ ($ka = 0,314$), batas bawah faktor kualitas menurut skala Chu kira-kira $Q_{\min} \approx (0,314)^{-3} + (0,314)^{-1} \approx 32,3 + 3,2 = 35,5$. Latihan: Bandingkan $Q_{\min}$ ketika $a$ diperkecil menjadi $0,02\lambda$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan teorema batas Chu–Harrington secara formal menggunakan ekspansi mode sferis TM/TE.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal mula reaktansi kapasitif besar pada antena dipole pendek di Bab 12. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa energi reaktif 'hilang' menjadi panas; energi tersebut kembali ke generator setiap siklus kecuali ada resistansi ohmik pada kawat atau jaringan penyesuai.</p>
  </details>
  <details>
  <summary><h3>E. Vektor Poynting sesaat dan denyut energi 2ω</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil waktu nyata $S_r(r,\theta,t)$ di medan jauh untuk memperlihatkan bahwa radiasi mengalir dalam denyut berfrekuensi $2\omega$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan amplitudo puncak sesaat $S_{r,\text{peak}}$ dengan nilai rata-rata siklus $\langle S_r \rangle$.</p>
  <h4>Poin bahasan</h4><p>Identitas $\cos^2(\omega t_r) = \frac{1}{2}[1 + \cos(2\omega t_r)]$; pulsa energi selalu bernilai tak negatif ($\ge 0$) di medan jauh; simpul energi sesaat setiap setengah periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Di medan jauh: $S_r(r,\theta,t) = \frac{\eta_0 k^2 I_0^2 d^2}{16\pi^2 r^2}\sin^2\theta\,\sin^2(\omega t_r)$ (bergantung fasa $I_0$); $S_{r,\text{peak}} = 2\langle S_r \rangle$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan tanda: di medan jauh, $E_\theta$ dan $B_\phi$ selalu sefasa dan memiliki tanda perkalian yang sama sehingga $S_r(t) \ge 0$ sepanjang waktu — tidak ada energi yang berbalik arah menuju sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $r = 10\text{ m}$, $\theta = \pi/2$, jika $\langle S_r \rangle = 0,150\text{ W m}^{-2}$, maka $S_{r,\text{peak}} = 0,300\text{ W m}^{-2}$ dan pada saat $t_r = nT/2$ (saat arus sesaat nol) $S_r = 0$. Latihan: Hitung energi total yang melewati detektor seluas $10\text{ cm}^2$ di lokasi tersebut selama $1,0\text{ ms}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk sinyal harmonik tunggal; modulasi amplitudo atau pulsa broadband dihitung dengan mengintegralkan $S_r(t)$ sepanjang durasi pulsa.</p>
  <h4>Keterkaitan</h4><p>Menjadi transisi langsung ke perhitungan daya total rata-rata dan Larmor pada Bab 8. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena $E$ dan $B$ bernilai negatif pada separuh periode, aliran energi radiasi juga berbalik ke belakang; produk dua besaran negatif tetap positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Daya Total Dipole Listrik dan Formula Larmor Nonrelativistik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan daya total dipole listrik harmonik dengan rumus Larmor klasik untuk sebuah muatan titik berakselerasi, lalu menguji konsistensi angka dan batas validitas nonrelativistiknya.</p>
  <details>
  <summary><h3>A. Integrasi fluks dipole untuk daya total P_E1</h3></summary>
  <p><strong>Catatan:</strong> Mengintegralkan kerapatan daya rata-rata $\langle S_r \rangle$ ke seluruh bola untuk memperoleh rumus daya total dipole listrik harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan $P_{E1}$ dalam momen dipole $p_0$, frekuensi $\omega$, dan elemen arus $I_0 d$.</p>
  <h4>Poin bahasan</h4><p>Integral $\int_0^{2\pi} d\phi \int_0^\pi \sin^3\theta\,d\theta = \frac{8\pi}{3}$; ekuivalensi penuh ketiga bentuk: dalam $p_0$, dalam $I_0 d$, dan dalam $\langle\ddot{p}^2\rangle$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{E1} = \frac{\mu_0 p_0^2 \omega^4}{12\pi c} = \frac{p_0^2 \omega^4}{12\pi\varepsilon_0 c^3} = \frac{\eta_0 \pi}{3} I_0^2 \left(\frac{d}{\lambda}\right)^2 = \frac{\mu_0}{6\pi c}\langle\ddot{p}^2\rangle$ ($\text{W}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi bentuk: substitusi $I_0 d = \omega p_0$, $k = 2\pi/\lambda$, dan $\eta_0 = \mu_0 c$ untuk memastikan ketiga ungkapan menghasilkan angka identik dalam Watt.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $p_0 = 1,00\times 10^{-11}\text{ C m}$ pada $f = 100\text{ MHz}$ ($\omega = 6,283\times 10^8\text{ rad s}^{-1}$), $P_{E1} = \frac{(1,2566\times 10^{-6})(10^{-22})(1,5585\times 10^{35})}{12\pi(2,9979\times 10^8)} = 1,733\times 10^{-3}\text{ W} = 1,73\text{ mW}$. Latihan: Verifikasi nilai yang sama menggunakan $I_0 d = \omega p_0$ dan rumus $\frac{\eta_0 \pi}{3}(I_0 d/\lambda)^2$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi nonrelativistik ($v \ll c$) dan ukuran dipole jauh lebih kecil daripada panjang gelombang ($d \ll \lambda$).</p>
  <h4>Keterkaitan</h4><p>Memperluas hasil Bab 7.C dan menyiapkan ketergantungan $\omega^4$ pada Subbab 8.B. Sumber: [Larmor1897] Larmor (1897).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $1/2$ akibat rata-rata waktu $\langle\cos^2(\omega t)\rangle = 1/2$, sehingga menghasilkan daya dua kali lebih besar daripada nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>B. Hukum skala ω⁴ dan implikasinya terhadap frekuensi pancar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa daya radiasi dipole melonjak sangat cepat seiring kenaikan frekuensi ($\propto \omega^4$ atau $\propto \lambda^{-4}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas daya radiasi terhadap perubahan frekuensi pada momen dipole tetap vs arus tetap.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua skema kendala: (1) jika $p_0 = q_0 d$ dijaga konstan, $P \propto \omega^4$; (2) jika arus $I_0$ dan panjang $d$ dijaga konstan, $P \propto \omega^2$; alasan fisik mengapa frekuensi radio sangat rendah sulit diradiasikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio daya $P_2/P_1 = (f_2/f_1)^4$ (pada $p_0$ konstan) atau $(f_2/f_1)^2$ (pada $I_0 d$ konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik: selalu tanyakan besaran mana yang dipertahankan konstan sebelum menyatakan hukum pangkat frekuensi ($p_0$ konstan untuk osilator atom/Rayleigh vs $I_0 d$ konstan untuk pengumpanan arus antena).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika frekuensi dinaikkan faktor $2$ dari $50\text{ MHz}$ ke $100\text{ MHz}$: pada $p_0$ konstan daya naik $2^4 = 16$ kali; pada $I_0 d$ konstan daya naik $2^2 = 4$ kali. Latihan: Untuk dipole listrik $d = 10\text{ cm}$ berarus tetap $I_0 = 1,0\text{ A}$, bandingkan daya pancar di $10\text{ kHz}$ (VLF) dengan $10\text{ MHz}$ (HF).</p>
  <h4>Batas Cakupan</h4><p>Hukum skala ini berlaku selama syarat $d/\lambda \ll 1$ tetap terpenuhi setelah kenaikan frekuensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci langsung untuk memahami warna biru langit pada hamburan Rayleigh (Bab 16). Sumber: [Rayleigh1899] Rayleigh (1899).</p>
  <h4>Kesalahan umum</h4><p>Mengutip 'daya dipole selalu sebanding $\omega^4$' tanpa membedakan apakah arus $I_0$ atau muatan $q_0$ yang dijaga tetap.</p>
  </details>
  <details>
  <summary><h3>C. Formula Larmor untuk muatan titik tunggal berakselerasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah hasil dipole $\frac{\mu_0}{6\pi c}\ddot{p}^2$ menjadi rumus daya Larmor klasik untuk satu muatan $q$ yang mengalami percepatan $a$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung daya radiasi dari elektron dalam atom klasik, tabung sinar-X, maupun akselerator linier kecepatan rendah.</p>
  <h4>Poin bahasan</h4><p>Identifikasi $\ddot{\mathbf{p}} = q\mathbf{a}$; formula Larmor $P = \frac{\mu_0 q^2 a^2}{6\pi c} = \frac{q^2 a^2}{6\pi\varepsilon_0 c^3}$; bukti independensi dari tanda muatan ($q^2$) dan arah percepatan ($a^2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Muatan elementer $e = 1,602176634\times 10^{-19}\text{ C}$ (eksak); konstanta Larmor $\frac{\mu_0 e^2}{6\pi c} = 5,709\times 10^{-54}\text{ W s}^4\text{ m}^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan kecepatan $v \ll c$ (bila $v/c \gtrsim 0,1$, diperlukan generalisasi Liénard); (2) hitung magnitudo percepatan $a = |\mathbf{a}|$ dalam $\text{m s}^{-2}$; (3) kuadratkan dan kalikan konstanta Larmor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada model atom Bohr klasik ($r = a_0 = 5,292\times 10^{-11}\text{ m}$, $v = \alpha c = 2,188\times 10^6\text{ m s}^{-1}$), percepatan sentripetal $a = v^2/a_0 = 9,046\times 10^{22}\text{ m s}^{-2}$. Daya Larmor elektron adalah $P = 5,709\times 10^{-54} \times (9,046\times 10^{22})^2 = 4,67\times 10^{-8}\text{ W}$ (sekitar $2,92\times 10^{11}\text{ eV s}^{-1}$), yang menjelaskan mengapa atom klasik akan runtuh dalam $\sim 10^{-11}\text{ s}$! Latihan: Hitung daya Larmor sebuah elektron yang diperlambat dari $1,0\times 10^7\text{ m s}^{-1}$ menjadi berhenti dalam jarak $1,0\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid pada batas nonrelativistik; generalisasi Liénard (faktor $\gamma^6$ untuk percepatan paralel dan $\gamma^4$ untuk percepatan tegak lurus) hanya disebutkan batasnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.F dengan krisis stabilitas atom klasik dan persiapan reaksi radiasi pada Bab 15. Sumber: [Larmor1897] Larmor (1897).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus Larmor nonrelativistik pada elektron sinkrotron berenergi GeV sehingga meremehkan daya radiasi sebesar miliaran kali.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi pada transien, pulsa, dan radiasi pengereman lambat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung energi total yang dipancarkan selama peristiwa percepatan terbatas melalui integral $W = \int_{-\infty}^{\infty} P(t)\,dt$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus Larmor untuk membandingkan emisi dari percepatan konstan berdurasi $\Delta t$ terhadap osilasi harmonik.</p>
  <h4>Poin bahasan</h4><p>Energi radiasi pulsa $W = \frac{\mu_0 q^2}{6\pi c}\int a(t)^2\,dt$; kasus bremsstrahlung nonrelativistik elektron yang berhenti di target; spektrum energi parsial.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi radiasi $W$ ($\text{J}$ atau $\text{eV}$); waktu pengereman $\tau_b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penghitungan energi pulsa: (1) nyatakan fungsi percepatan $a(t)$ selama durasi gerak; (2) pastikan energi radiasi $W \ll \frac{1}{2}mv_0^2$ sehingga pendekatan gerak tanpa reaksi radiasi sah; (3) integralkan $P(t)$ terhadap waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Elektron berenergi kinetik $K = 1,00\text{ keV}$ ($v_0 = 1,876\times 10^7\text{ m s}^{-1}$, $v_0/c = 0,0626$) dihentikan secara konstan dalam $\tau_b = 1,0\times 10^{-16}\text{ s}$ ($a = 1,876\times 10^{23}\text{ m s}^{-2}$). Energi radiasi $W = P\tau_b = 5,709\times 10^{-54}(1,876\times 10^{23})^2(10^{-16}) = 2,01\times 10^{-23}\text{ J} = 1,25\times 10^{-4}\text{ eV}$, jauh lebih kecil dari $1.000\text{ eV}$. Latihan: Hitung fraksi energi yang diradiasikan jika elektron yang sama dihentikan dalam $1,0\times 10^{-18}\text{ s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan emisi kuantum foton tunggal maupun koreksi perisai atomik (Bremsstrahlung Bethe–Heitler).</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 8.C dan menjadi jembatan praktis menuju analisis redaman radiasi Bab 15. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa energi kinetik total elektron selalu habis menjadi radiasi saat berhenti; pada rezim klasik nonrelativistik, hampir seluruh energi berubah menjadi panas di target.</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas nonrelativistik dan indikasi koreksi Liénard</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas angka $v/c$ kapan rumus Larmor mulai menyimpang dan bagaimana faktor $\gamma$ mengubah daya dan pola sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif rumus Larmor terhadap rumus Liénard pada $v/c = 0,1; 0,3; 0,5$.</p>
  <h4>Poin bahasan</h4><p>Faktor Lorentz $\gamma = (1 - \beta^2)^{-1/2}$ dengan $\beta = v/c$; rumus Liénard $P = \frac{\mu_0 q^2 \gamma^6}{6\pi c}\left(a^2 - |\boldsymbol{\beta}\times\mathbf{a}|^2\right)$; pergeseran pola dari $\sin^2\theta$ ke kerucut sempit ke depan (<em>beaming</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif Larmor untuk percepatan sejajar ($\mathbf{a}\parallel\mathbf{v}$): $\Delta P/P = 1 - \gamma^{-6}$; untuk percepatan tegak lurus ($\mathbf{a}\perp\mathbf{v}$): $\Delta P/P = 1 - \gamma^{-4}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan ambang praktis: bila galat yang diizinkan $\le 5\%$, batas nonrelativistik Larmor adalah $\beta \le 0,13$ untuk percepatan sejajar dan $\beta \le 0,16$ untuk percepatan melingkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $\beta = 0,30$ ($\gamma = 1,0483$), $\gamma^4 = 1,208$ (percepatan melingkar meleset $17,2\%$) dan $\gamma^6 = 1,327$ (percepatan linier meleset $24,6\%$). Pada $\beta = 0,50$, $\gamma^6 = 2,370$ (lebih dari dua kali lipat!). Latihan: Hitung nilai $\beta$ saat rumus Larmor untuk percepatan melingkar hanya menghasilkan setengah dari daya Liénard sebenarnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus Liénard dari potensial Liénard–Wiechert; hanya menetapkan batas aman penerapan rumus Larmor di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan daya total dipole listrik Bab 8 dan mengantar pembaca ke struktur polarisasi pada Bab 9. Sumber: [LandauLifshitz1980] Landau & Lifshitz (1980).</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat $v/c \le 0,5$ masih cukup aman untuk Larmor karena $\gamma = 1,15$; pangkat enam pada $\gamma^6$ memperbesar deviasi menjadi lebih dari $130\%$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Polarisasi Radiasi Dipole: Linier, Melingkar, dan Eliptik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis arah vektor medan listrik di medan jauh untuk dipole tunggal maupun superposisi dua dipole ortogonal, serta memetakan status polarisasi sebagai fungsi sudut pengamatan $\theta$.</p>
  <details>
  <summary><h3>A. Polarisasi linier murni dari satu dipole listrik berosilasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa satu dipole listrik yang berosilasi sepanjang satu garis selalu menghasilkan gelombang terpolarisasi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah polarisasi di setiap titik langit $(\theta,\phi)$ berdasarkan proyeksi $\hat{\boldsymbol{\theta}}$.</p>
  <h4>Poin bahasan</h4><p>Di medan jauh, $\tilde{\mathbf{E}}_{\text{far}} \propto \sin\theta\,\hat{\boldsymbol{\theta}}$; vektor medan listrik selalu terletak pada bidang meridian (bidang yang memuat dipole dan garis pandang $\hat{\mathbf{r}}$); rasio sumbu aksial (<em>axial ratio</em>) bernilai takhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor polarisasi linier $\hat{\boldsymbol{\varepsilon}} = \hat{\boldsymbol{\theta}}$; parameter Stokes ternormalisasi pada sumbu lokal $(s_0, s_1, s_2, s_3) = (1, 1, 0, 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur identifikasi polarisasi: ambil titik $(\theta,\phi)$ dan proyeksikan vektor $\hat{\mathbf{p}}$ tegak lurus terhadap $\hat{\mathbf{r}}$: $\mathbf{p}_\perp = \mathbf{p} - (\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}}$. Arah $\mathbf{E}_{\text{far}}$ selalu sejajar dengan $\mathbf{p}_\perp$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dipole vertikal ($\hat{\mathbf{p}}=\hat{\mathbf{z}}$) memancarkan gelombang terpolarisasi vertikal murni di sepanjang bidang ekuator ($\theta = \pi/2$). Jika pengamat bergerak ke $\theta = 30^\circ$, vektor $\mathbf{E}$ tetap berada di bidang meridian dan membentuk sudut $30^\circ$ dari horizontal. Latihan: Tentukan arah vektor $\mathbf{E}$ di titik $\hat{\mathbf{r}} = \frac{1}{\sqrt{2}}(\hat{\mathbf{x}}+\hat{\mathbf{y}})$ untuk dipole sepanjang sumbu $x$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas depolarisasi akibat pantulan permukaan kasar atau efek Faraday di ionosfer.</p>
  <h4>Keterkaitan</h4><p>Memakai ekspresi medan jauh Bab 5.C dan menyiapkan polarisasi dari dua dipole ortogonal pada Subbab 9.B. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menyangka polarisasi linier dipole vertikal selalu tegak lurus terhadap tanah di setiap sudut elevasi; pada sudut miring, $\hat{\boldsymbol{\theta}}$ ikut miring sehingga tetap tegak lurus terhadap $\hat{\mathbf{r}}$.</p>
  </details>
  <details>
  <summary><h3>B. Superposisi dua dipole ortogonal dan lahirnya polarisasi melingkar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis radiasi dari dua dipole listrik ortogonal identik pada titik asal yang berosilasi dengan beda fasa $\pm\pi/2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa radiasi sepanjang sumbu tegak lurus kedua dipole terpolarisasi melingkar sempurna (RHCP/LHCP).</p>
  <h4>Poin bahasan</h4><p>Model $\tilde{\mathbf{p}} = p_0(\hat{\mathbf{x}} \pm i\hat{\mathbf{y}})$; medan jauh sepanjang $+\hat{\mathbf{z}}$ memiliki $|E_x|=|E_y|$ dan beda fasa $\pm 90^\circ$; aturan tangan kanan menurut konvensi IEEE (ibu jari searah propagasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipole kompleks $\tilde{\mathbf{p}} = p_0(\hat{\mathbf{x}} + i\hat{\mathbf{y}})$ menghasilkan rotasi searah jarum jam/berlawanan jarum jam tergantung tanda dan arah pandang; faktor arah total $|\hat{\mathbf{r}}\times\tilde{\mathbf{p}}|^2 = p_0^2(1 + \cos^2\theta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan kiralitas (konvensi IEEE): arahkan ibu jari kanan sepanjang arah propagasi $\hat{\mathbf{k}}=\hat{\mathbf{r}}$; evaluasi $\mathbf{E}(t)$ pada $z=0$ untuk $t = 0$ dan $t = T/4$. Bila jari kanan melengkung mengikuti rotasi $\mathbf{E}$, gelombang disebut RHCP (<em>right-hand circularly polarized</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $\tilde{\mathbf{p}} = p_0(\hat{\mathbf{x}} + i\hat{\mathbf{y}})$ dengan konvensi $e^{-i\omega t}$, di $z=0$ pada $t=0$ diperoleh $\mathbf{p} \propto \hat{\mathbf{x}}$; pada $t=T/4$ diperoleh $\mathrm{Re}[(\hat{\mathbf{x}}+i\hat{\mathbf{y}})(-i)] = +\hat{\mathbf{y}}$. Vektor berputar dari $+x$ ke $+y$ (berlawanan jarum jam bila dilihat dari $+z$ ke arah sumber, namun sesuai aturan tangan kanan dengan ibu jari sepanjang arah propagasi $+\hat{\mathbf{z}}$ dan kelengkungan jari dari $+\hat{\mathbf{x}}$ ke $+\hat{\mathbf{y}}$), yaitu <strong>RHCP menurut konvensi IEEE</strong>. Latihan: Tentukan pola daya radiasi $P(\theta)$ dan buktikan direktivitas maksimum sistem ini juga $D_0 = 1,5$ (sepanjang $\pm z$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi <em>turnstile antenna</em> praktis atau jaringan <em>hybrid coupler</em> 90° untuk membagi daya.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Subbab 9.A ke dua derajat kebebasan dan menyiapkan transisi eliptik pada Subbab 9.C. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi kiralitas optik (melihat berlawanan arah propagasi) dengan konvensi IEEE/antena (ibu jari searah propagasi), sehingga label RHCP dan LHCP terbalik.</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi eliptik sebagai fungsi sudut elevasi θ</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pasangan dipole ortogonal dengan beda fasa $90^\circ$ hanya terpolarisasi melingkar di sepanjang sumbu $\pm z$, lalu berubah menjadi eliptik di sudut miring dan linier di bidang $xy$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio aksial (<em>axial ratio</em>, AR) secara eksak sebagai fungsi sudut $\theta$.</p>
  <h4>Poin bahasan</h4><p>Komponen medan $\tilde{E}_\theta \propto \cos\theta e^{\pm i\phi}$ dan $\tilde{E}_\phi \propto \pm i e^{\pm i\phi}$; rasio $|E_\phi|/|E_\theta| = 1/|\cos\theta|$; transisi halus dari $\text{AR} = 1$ ($\theta = 0$) ke $\text{AR} \to \infty$ ($\theta = \pi/2$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aksial $\text{AR}(\theta) = \frac{1}{|\cos\theta|} = |\sec\theta|$; dalam desibel $\text{AR}_{\text{dB}} = 20\log_{10}|\sec\theta|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi sudut pancaran: (1) pastikan $|\tilde{E}_\theta|$ dan $|\tilde{E}_\phi|$ memiliki beda fasa tepat $90^\circ$; (2) tentukan sumbu mayor dan minor elips; (3) hitung $\text{AR} = \max(|E_\phi|,|E_\theta|)/\min(|E_\phi|,|E_\theta|)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di $\theta = 45^\circ$, $\text{AR} = \sec 45^\circ = \sqrt{2} \approx 1,414$ ($3,01\text{ dB}$). Di $\theta = 60^\circ$, $\text{AR} = 2,000$ ($6,02\text{ dB}$). Di bidang $xy$ ($\theta = 90^\circ$), $\tilde{E}_\theta = 0$ sehingga gelombang terpolarisasi horizontal linier murni. Latihan: Tentukan sudut elevasi maksimum $\theta$ agar $\text{AR}_{\text{dB}} \le 3,0\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis dipole ideal titik; tidak memasukkan efek <em>mutual coupling</em> antara dua lengan kawat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 9.B dengan deskripsi formal vektor Jones dan parameter Stokes di Subbab 9.D. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa dua dipole ortogonal berfasa $90^\circ$ memancarkan polarisasi melingkar ke segala arah di ruang 3D.</p>
  </details>
  <details>
  <summary><h3>D. Parameter Stokes dan bola Poincaré untuk radiasi dipole</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan status polarisasi dipole secara kompak menggunakan empat parameter Stokes $(s_0, s_1, s_2, s_3)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keempat parameter Stokes untuk dipole linier, dipole berputar, dan muatan berosilasi eliptik.</p>
  <h4>Poin bahasan</h4><p>Definisi $s_0 = |E_\theta|^2 + |E_\phi|^2$, $s_1 = |E_\theta|^2 - |E_\phi|^2$, $s_2 = 2\mathrm{Re}[E_\theta E_\phi^*]$, $s_3 = -2\mathrm{Im}[E_\theta E_\phi^*]$; identitas polarisasi penuh $s_0^2 = s_1^2 + s_2^2 + s_3^2$ untuk sumber koheren.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor Stokes ternormalisasi $(1, s_1/s_0, s_2/s_0, s_3/s_0)$; derajat polarisasi $\text{DoP} = \sqrt{s_1^2+s_2^2+s_3^2}/s_0 = 1$ (untuk sumber monokromatik tunggal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan ke bola Poincaré: plot titik $(s_1/s_0, s_2/s_0, s_3/s_0)$ pada bola satuan. Dipole linier tunggal selalu berada di ekuator bola; pasangan dipole ortogonal berfasa $\pm 90^\circ$ di sumbu $z$ berada tepat di kutub utara/selatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk radiasi dipole berputar di $\theta = 60^\circ$ ($\tilde{E}_\theta = 0,5$, $\tilde{E}_\phi = i$): $s_0 = 0,25 + 1 = 1,25$, $s_1 = -0,75$, $s_2 = 0$, $s_3 = -2\mathrm{Im}[0,5(-i)] = +1,00$. Cek: $\sqrt{(-0,75)^2 + 0 + 1^2} = 1,25 = s_0$ (terpolarisasi penuh). Latihan: Hitung $(s_0, s_1, s_2, s_3)$ di $\theta = 30^\circ$ untuk dipole linier yang diputar $45^\circ$ di bidang $xz$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cahaya tak terpolarisasi penuh secara statistik termal (derajat polarisasi $< 1$) kecuali sebagai catatan perbandingan dengan hamburan Rayleigh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat ukur polarisasi yang langsung dipakai kembali pada analisis hamburan Rayleigh di Bab 16. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyesuaikan tanda $s_3$ terhadap konvensi waktu $e^{-i\omega t}$ vs $e^{+j\omega t}$, sehingga kutub RHCP dan LHCP tertukar di bola Poincaré.</p>
  </details>
  <details>
  <summary><h3>E. Kerugian ketidaksesuaian polarisasi (Polarization Loss Factor)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung fraksi daya yang diterima dipole penerima akibat perbedaan orientasi atau kiralitas terhadap gelombang datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan faktor PLF untuk memverifikasi kondisi penerimaan nol (ortogonalitas polarisasi).</p>
  <h4>Poin bahasan</h4><p>Definisi $\text{PLF} = |\hat{\boldsymbol{\varepsilon}}_w \cdot \hat{\boldsymbol{\varepsilon}}_a^*|^2$; kasus dua dipole linier bersudut $\psi$ ($\text{PLF}=\cos^2\psi$); kasus gelombang RHCP diterima dipole linier ($\text{PLF}=0,5$, rugi $3\text{ dB}$); kasus RHCP vs LHCP ($\text{PLF}=0$).</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi polarisasi dalam dB: $L_p = -10\log_{10}(\text{PLF})$ ($\text{dB}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan kedua vektor polarisasi sudah dinormalisasi ($|\hat{\boldsymbol{\varepsilon}}|=1$); (2) ambil konjugat kompleks salah satunya <em>jika</em> polarisasi bersifat eliptik/melingkar; (3) kuadratkan magnitudo hasil kali titiknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gelombang terpolarisasi melingkar sempurna $\hat{\boldsymbol{\varepsilon}}_w = \frac{1}{\sqrt{2}}(\hat{\mathbf{x}}+i\hat{\mathbf{y}})$ menimpa dipole linier $\hat{\boldsymbol{\varepsilon}}_a = \hat{\mathbf{x}}$. Maka $\text{PLF} = |1/\sqrt{2}|^2 = 0,500$ ($L_p = 3,01\text{ dB}$). Bila menimpa dipole melingkar berlawanan $\frac{1}{\sqrt{2}}(\hat{\mathbf{x}}-i\hat{\mathbf{y}})$, $\hat{\boldsymbol{\varepsilon}}_w\cdot\hat{\boldsymbol{\varepsilon}}_a^* = \frac{1}{2}(1 - 1) = 0$ (tidak ada sinyal sama sekali). Latihan: Hitung sudut kemiringan $\psi$ antara dua dipole linier yang menyebabkan penurunan sinyal tepat $10\text{ dB}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan polarisasi gelombang tidak berubah selama propagasi dari pemancar ke penerima.</p>
  <h4>Keterkaitan</h4><p>Menutup studi lengkap dipole listrik (Bab 4–9) sebelum beralih ke dipole magnetik pada Bab 10. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil konjugat kompleks pada hasil kali titik untuk gelombang melingkar sehingga salah memperoleh $\text{PLF}=0$ saat gelombang cocok sempurna dengan penerima.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Dipole Magnetik Berosilasi: Lingkaran Arus Kecil dan Dualitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan medan lengkap dan daya radiasi dipole magnetik kecil dari lingkaran arus seragam ($b \ll \lambda$), lalu memanfaatkan teorema dualitas elektromagnetik untuk menghubungkannya langsung dengan dipole listrik.</p>
  <details>
  <summary><h3>A. Model lingkaran arus kecil dan momen dipole magnetik m(t)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model fisik dipole magnetik berupa kawat melingkar berjejari $b \ll \lambda$ di bidang $xy$ dengan arus harmonik seragam $I(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis momen dipole magnetik $\mathbf{m}(t)$ dan memeriksa syarat kekompakan $kb \ll 1$.</p>
  <h4>Poin bahasan</h4><p>Lingkaran arus berpusat di titik asal dengan luas $A = \pi b^2$; arus seragam $I(t) = I_0\cos(\omega t)$ (valid bila keliling $2\pi b \ll \lambda$); momen dipole magnetik $\mathbf{m}(t) = I(t)\pi b^2\hat{\mathbf{z}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen dipole magnetik $m_0 = I_0\pi b^2$ ($\text{A m}^2$); keliling ternormalisasi $kb = 2\pi b/\lambda$; jumlah lilitan $N$ bila kumparan berlilitan rapat ($m_0 = N I_0 A$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan validitas arus seragam: hitung $2\pi b/\lambda$. Bila nilainya $\le 0,1$ ($kb \le 0,1$), pergeseran fasa arus sepanjang keliling kawat kecil sehingga rapat muatan bersih $\rho \approx 0$ dan suku dipole listrik maupun kuadrupol listrik dapat diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Lingkaran kawat berjari-jari $b = 1,50\text{ cm}$ dialiri arus $I_0 = 2,00\text{ A}$ pada $f = 50,0\text{ MHz}$ ($\lambda = 5,996\text{ m}$). Diperoleh $kb = 0,0157 \ll 1$, keliling $2\pi b/\lambda = 0,0157$, dan $m_0 = 2,00\times \pi(0,015)^2 = 1,414\times 10^{-3}\text{ A m}^2$. Latihan: Hitung jumlah lilitan $N$ yang diperlukan pada loop $b = 2,0\text{ cm}$ agar memiliki $m_0 = 0,050\text{ A m}^2$ dengan arus $I_0 = 0,50\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas loop besar resonan ($2\pi b \sim \lambda$) yang memiliki arus tak seragam dan pola radiasi berubah arah ke sumbu $z$.</p>
  <h4>Keterkaitan</h4><p>Menjadi sumber masukan bagi penurunan potensial vektor $\tilde{A}_\phi$ pada Subbab 10.B. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus selalu seragam pada loop berjari-jari setengah panjang gelombang; di atas $2\pi b \approx 0,2\lambda$, variasi fasa memunculkan komponen dipole listrik yang besar.</p>
  </details>
  <details>
  <summary><h3>B. Potensial vektor dan penurunan medan lengkap M1</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen tunggal $\tilde{A}_\phi$ lingkaran arus kecil dan menurunkan komponen medan lengkap $\tilde{E}_\phi$, $\tilde{B}_r$, dan $\tilde{B}_\theta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan kesimetrian peran $(\mathbf{E}, \mathbf{B})$ antara dipole magnetik dan dipole listrik.</p>
  <h4>Poin bahasan</h4><p>Ekspansi $e^{ik\mathcal{R}}/\mathcal{R}$ pada bidang $xy$ menghasilkan $\tilde{A}_\phi = \frac{\mu_0 m_0}{4\pi}\sin\theta\left(\frac{1}{r^2} - \frac{ik}{r}\right)e^{ikr}$; perhitungan $\tilde{\mathbf{E}} = i\omega\tilde{\mathbf{A}}$ dan $\tilde{\mathbf{B}} = \nabla\times\tilde{\mathbf{A}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\tilde{E}_\phi = \frac{i\omega\mu_0 m_0}{4\pi}\sin\theta\left(\frac{1}{r^2} - \frac{ik}{r}\right)e^{ikr}$; $\tilde{B}_r = \frac{\mu_0 m_0}{2\pi}\cos\theta\left(\frac{1}{r^3} - \frac{ik}{r^2}\right)e^{ikr}$; $\tilde{B}_\theta = \frac{\mu_0 m_0}{4\pi}\sin\theta\left(\frac{1}{r^3} - \frac{ik}{r^2} - \frac{k^2}{r}\right)e^{ikr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi batas statis ($k \to 0$): pada limit $k \to 0$, $\tilde{E}_\phi \to 0$, $\tilde{B}_r \to \frac{\mu_0 m_0}{2\pi r^3}\cos\theta$, dan $\tilde{B}_\theta \to \frac{\mu_0 m_0}{4\pi r^3}\sin\theta$, tepat sama dengan medan dipole magnetostatis!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $m_0 = 1,414\times 10^{-3}\text{ A m}^2$ pada $f = 50,0\text{ MHz}$ ($k = 1,048\text{ rad m}^{-1}$), pada medan jauh $r = 100\text{ m}$ dan $\theta = \pi/2$, $|\tilde{B}_\theta| = 10^{-7}\times (1,414\times 10^{-3})\times (1,048)^2 / 100 = 1,553\times 10^{-12}\text{ T}$ dan $|\tilde{E}_\phi| = c|\tilde{B}_\theta| = 4,655\times 10^{-4}\text{ V m}^{-1}$. Latihan: Tunjukkan bahwa $\nabla\cdot\tilde{\mathbf{B}} = 0$ terpenuhi identik oleh ekspresi $\tilde{B}_r$ dan $\tilde{B}_\theta$ di atas.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk titik pengamatan $r \gg b$; tidak menurunkan medan tepat di dekat kawat konduktor berpenampang tipis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 10.A dan menjadi landasan teorema dualitas pada Subbab 10.C. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Salah menukar komponen $E_\theta$ dan $E_\phi$ ketika mengganti dipole listrik dengan dipole magnetik; pada M1 berorientasi $z$, medan listrik jauh sepenuhnya berarah azimut $\hat{\boldsymbol{\phi}}$ (terpolarisasi horizontal).</p>
  </details>
  <details>
  <summary><h3>C. Teorema dualitas elektromagnetik antara E1 dan M1</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan simetri persamaan Maxwell vakum ($\mathbf{E} \to c\mathbf{B}$, $c\mathbf{B} \to -\mathbf{E}$, $p_0 \to m_0/c$) untuk memetakan solusi E1 menjadi M1 secara instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi pemetaan tanda dan satuan antara pasangan medan listrik dan magnetik.</p>
  <h4>Poin bahasan</h4><p>Invariansi dualitas persamaan Maxwell tanpa sumber; pemetaan lengkap $\tilde{E}_r^{\text{E1}} \to c\tilde{B}_r^{\text{M1}}$, $\tilde{E}_\theta^{\text{E1}} \to c\tilde{B}_\theta^{\text{M1}}$, $c\tilde{B}_\phi^{\text{E1}} \to -\tilde{E}_\phi^{\text{M1}}$, dan $p_0 \to m_0/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio konversi dimensi: $[m_0/c] = \frac{\text{A m}^2}{\text{m s}^{-1}} = \text{A m s} = \text{C m} = [p_0]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur substitusi dualitas: ambil seluruh persamaan E1 di Bab 4, ganti $p_0$ dengan $m_0/c$, ganti $\mathbf{E}$ dengan $c\mathbf{B}$, dan ganti $c\mathbf{B}$ dengan $-\mathbf{E}$. Seluruh persamaan medan dekat, zona transisi, dan medan jauh M1 langsung diperoleh tanpa integrasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Substitusi $p_0 = m_0/c$ ke dalam rumus daya listrik $P_{E1} = \frac{\mu_0 p_0^2 \omega^4}{12\pi c}$ langsung menghasilkan $P_{M1} = \frac{\mu_0 m_0^2 \omega^4}{12\pi c^3}$! Uji satuan: $\frac{(\text{N A}^{-2})(\text{A}^2\text{ m}^4)(\text{s}^{-4})}{(\text{m}^3\text{ s}^{-3})} = \text{N m s}^{-1} = \text{W}$. Latihan: Terapkan substitusi dualitas pada impedansi gelombang $Z_w^{\text{E1}}(kr)$ untuk memperoleh $Z_w^{\text{M1}}(kr)/\eta_0 = \eta_0 / Z_w^{\text{E1}}(kr)$.</p>
  <h4>Batas Cakupan</h4><p>Dualitas berlaku eksak di ruang hampa; keberadaan arus muatan bebas maupun ketiadaan monopol magnetik membatasi dualitas hanya pada daerah sumber efektif.</p>
  <h4>Keterkaitan</h4><p>Menjadi jalan pintas teoretis yang elegan menuju perhitungan daya M1 pada Subbab 10.D. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $c$ atau salah tanda negatif pada transformasi $c\mathbf{B} \to -\mathbf{E}$, sehingga arah vektor Poynting $\mathbf{E}\times\mathbf{B}$ terbalik mengarah ke dalam.</p>
  </details>
  <details>
  <summary><h3>D. Daya radiasi total dipole magnetik P_M1 dan pola sudut</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya total yang dipancarkan oleh lingkaran arus kecil dan membandingkan faktor sudut $\sin^2\theta$ terhadap dipole listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa pola daya M1 juga berbentuk donat $\sin^2\theta$ dengan direktivitas $D_0 = 1,5$, meski polarisasinya ortogonal terhadap E1.</p>
  <h4>Poin bahasan</h4><p>Kerapatan daya jauh $\langle S_r\rangle_{\text{M1}} = \frac{\mu_0 m_0^2 \omega^4}{32\pi^2 c^3 r^2}\sin^2\theta$; daya total $P_{M1} = \frac{\mu_0 m_0^2 \omega^4}{12\pi c^3} = \frac{\eta_0}{12\pi} I_0^2 (k^2 A)^2 = 160\pi^4 (A/\lambda^2)^2 I_0^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya total M1: $P_{M1} = \frac{\mu_0 m_0^2 \omega^4}{12\pi c^3} = \frac{\mu_0 \pi^2 b^4 \omega^4 I_0^2}{12 c^3}$ ($\text{W}$); bentuk tahanan radiasi loop satu lilitan: $R_{\text{rad,M1}} = \frac{2P_{M1}}{I_0^2} = \frac{80\pi^2}{4}(kb)^4 \approx 31.171\left(\frac{A}{\lambda^2}\right)^2\text{ }\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan koefisien: mulai dari $P_{M1} = \frac{\eta_0}{12\pi c^2} m_0^2 k^4 c^2 = \frac{\eta_0 k^4 A^2 I_0^2}{12\pi}$. Karena $R_{\text{rad,M1}} = \frac{2P_{M1}}{I_0^2} = \frac{\eta_0}{6\pi}(k^2 A)^2$ dan $\eta_0 \approx 120\pi$, maka $R_{\text{rad,M1}} \approx 20 \cdot (2\pi)^4 \left(\frac{A}{\lambda^2}\right)^2 = 320\pi^4 \left(\frac{A}{\lambda^2}\right)^2\text{ }\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Loop $b = 1,50\text{ cm}$ ($A = 7,069\times 10^{-4}\text{ m}^2$) pada $f = 50,0\text{ MHz}$ ($\lambda = 5,996\text{ m}$): $A/\lambda^2 = 1,966\times 10^{-5}$. Maka $R_{\text{rad,M1}} = 320\pi^4 (1,966\times 10^{-5})^2 = 1,205\times 10^{-5}\text{ }\Omega$! Dengan $I_0 = 2,00\text{ A}$, daya pancarnya hanya $P_{M1} = 24,1\text{ }\mu\text{W}$. Latihan: Hitung jumlah lilitan $N$ yang diperlukan agar $R_{\text{rad,M1}}$ mencapai $0,10\text{ }\Omega$ (ingat $R_{\text{rad}} \propto N^2$).</p>
  <h4>Batas Cakupan</h4><p>Model loop bebas rugi; dalam praktik, resistansi ohmik kawat tembaga karena efek kulit (<em>skin effect</em>) sering jauh melampaui $R_{\text{rad,M1}}$ yang mikro-ohm.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan langsung efisiensi E1 vs M1 di Bab 11 dan impedansi radiasi loop di Bab 12. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa memperbanyak jumlah lilitan $N$ secara otomatis menaikkan efisiensi radiasi tanpa batas; resistansi ohmik naik linier $N$ sedangkan $R_{\text{rad}}$ naik kuadratik $N^2$, namun kapasitansi parasitik antar-lilitan akhirnya menghancurkan kondisi arus seragam.</p>
  </details>
  <details>
  <summary><h3>E. Contoh alami radiasi dipole magnetik: pulsar dan transisi spin atomik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan formula klasik $P_{M1}$ dengan dua contoh nyata paling terkenal: perlambatan rotasi bintang neutron (pulsar) dan transisi spin hiperhalus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde besar daya <em>spin-down</em> magnetodipole pulsar dengan rumus klasik yang persis sama.</p>
  <h4>Poin bahasan</h4><p>Bintang neutron bermomen magnetik $\mathbf{m}$ yang miring sudut $\alpha$ terhadap sumbu rotasi $\boldsymbol{\Omega}$; komponen tegak lurus $m_\perp = m\sin\alpha$ berputar pada frekuensi $\Omega$; jumlah dua dipole ortogonal memberi faktor $2$ sehingga $P = \frac{\mu_0 m^2 \Omega^4 \sin^2\alpha}{6\pi c^3}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Momen magnetik permukaan bintang neutron $m \sim \frac{2\pi}{\mu_0} B_s R^3$ ($\text{A m}^2$); konstanta pelambatan rotasi pulsar $\dot{\Omega} \propto -\Omega^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan astrofisika: (1) tetapkan jari-jari bintang $R \approx 10\text{ km}$, medan magnet permukaan $B_s$, periode $P_s = 2\pi/\Omega$, dan sudut kemiringan $\alpha$; (2) hitung $m_\perp$; (3) kalikan $2$ pada rumus dipole harmonik tunggal karena ada dua sumbu ortogonal yang berosilasi dalam kuadratur.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk pulsar Crab ($B_s \approx 3,8\times 10^8\text{ T}$, $R = 10\text{ km}$, $P_s = 33\text{ ms} \implies \Omega = 190,4\text{ rad s}^{-1}$, ambil $\sin\alpha = 1$), $m \approx \frac{2\pi}{\mu_0} B_s R^3 = 1,90\times 10^{27}\text{ A m}^2$, sehingga daya radiasi magnetodipole $P \approx 1,17\times 10^{31}\text{ W}$ (orde $10^4\text{ }L_\odot$!). Latihan: Jelaskan mengapa pada model magnetodipole murni, indeks pengereman pulsar bernilai $n = \Omega\ddot{\Omega}/\dot{\Omega}^2 = 3$.</p>
  <h4>Batas Cakupan</h4><p>Bintang neutron nyata dikelilingi magnetosfer plasma sehingga kopling torsi penuh berbeda faktor orde satuan dari vakum murni; detail astrofisika pulsar dibahas di Bidang 03 Cabang 01.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dengan jembatan ke fenomena kosmik sebelum membandingkan E1 vs M1 secara sistematis pada Bab 11. Sumber: [LandauLifshitz1980] Landau & Lifshitz (1980).</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor $2$ saat berpindah dari dipole berosilasi linier ($\frac{\mu_0 m^2 \omega^4}{12\pi c^3}$) ke dipole berputar tegak lurus sumbu rotasi ($\frac{\mu_0 m^2 \Omega^4}{6\pi c^3}$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Sistematis Dipole Listrik versus Dipole Magnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menempatkan dipole listrik (E1) dan dipole magnetik (M1) berdampingan dalam seluruh aspek fisika — struktur medan dekat, impedansi gelombang, polarisasi, hukum skala ukuran, hingga sensitivitas terhadap lingkungan konduktif.</p>
  <details>
  <summary><h3>A. Perbandingan struktur medan dekat dan impedansi gelombang</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung perilaku $|Z_w(kr)|/\eta_0$ untuk E1 (impedansi tinggi) dan M1 (impedansi rendah) di zona $kr \ll 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sifat resiprokal eksak $Z_w^{\text{E1}}(kr)\cdot Z_w^{\text{M1}}(kr) = \eta_0^2$.</p>
  <h4>Poin bahasan</h4><p>Untuk E1 ($kr \ll 1$): $Z_w^{\text{E1}} \approx \eta_0/(kr) \gg \eta_0$ (dominasi medan listrik); untuk M1 ($kr \ll 1$): $Z_w^{\text{M1}} \approx \eta_0(kr) \ll \eta_0$ (dominasi medan magnetik); kedua kurva bertemu asimtotik di $\eta_0 = 376,730\text{ }\Omega$ pada $kr \gg 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dualitas impedansi: $\frac{Z_w^{\text{M1}}}{\eta_0} = \frac{-x^2 - ix}{(1 - x^2) - ix}$ dengan $x = kr$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik pengukuran EMC/near-field: jika probe medan dekat mendeteksi $|E|/|H| \gg 377\text{ }\Omega$, sumber bersifat kapasitif (dominan E1); jika $|E|/|H| \ll 377\text{ }\Omega$, sumber bersifat induktif (dominan M1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $kr = 0,10$ ($r \approx 0,016\lambda$), $Z_w^{\text{E1}} \approx 3.767\text{ }\Omega$ sedangkan $Z_w^{\text{M1}} \approx 37,7\text{ }\Omega$. Rasio keduanya tepat $\eta_0^2$: $(3.767)(37,7) \approx 1,42\times 10^5 = (376,73)^2$. Pada $kr = 1,0$, $|Z_w^{\text{M1}}| = \sqrt{2}\eta_0 \approx 532,8\text{ }\Omega$. Latihan: Tentukan jarak dalam pecahan $\lambda$ ketika $|Z_w^{\text{E1}}|/|Z_w^{\text{M1}}| = 100$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk sumber murni E1 atau M1 terpisah di ruang bebas; sumber campuran (seperti antena Huygens) memiliki perilaku berbeda.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan hasil Subbab 5.D dan Subbab 10.C dalam satu kerangka diagnostik terpadu. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa impedansi gelombang M1 juga turun menuju $\eta_0$ dari atas; justru $Z_w^{\text{M1}}$ naik dari nol menuju $\eta_0$ dengan puncak lokal sedikit di atas $\eta_0$ dekat $kr \approx 1,2$.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan hukum skala ukuran dan tahanan radiasi</h3></summary>
  <p><strong>Catatan:</strong> Mengkontraskan skala daya $(d/\lambda)^2$ pada E1 dengan skala $(b/\lambda)^4$ pada M1 untuk dimensi fisik yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung mengapa dipole listrik pendek memancarkan daya jauh lebih besar daripada loop magnetik berukuran serupa.</p>
  <h4>Poin bahasan</h4><p>Untuk E1: $R_{\text{rad,E1}} = 80\pi^2(d/\lambda)^2 \approx 789,6(d/\lambda)^2\text{ }\Omega$; untuk M1 satu lilitan: $R_{\text{rad,M1}} = 320\pi^4(A/\lambda^2)^2 \approx 31.171(\pi b^2/\lambda^2)^2\text{ }\Omega$; rasio skala $\propto (d/\lambda)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter ukuran efektif: $u = d/\lambda$ (untuk E1) vs $u = 2b/\lambda$ (untuk M1 dengan diameter $D = 2b$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan pada arus dan diameter identik ($d = 2b$): hitung rasio $R_{\text{rad,M1}}/R_{\text{rad,E1}}$. Hasilnya sama dengan $\frac{\pi^4}{4}(d/\lambda)^2 \approx 24,35(d/\lambda)^2$ — jauh di bawah $1$ untuk $d \ll \lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan dipole kawat $d = 0,05\lambda$ dengan loop berdiameter $2b = 0,05\lambda$ ($b = 0,025\lambda$): $R_{\text{rad,E1}} = 789,6(0,05)^2 = 1,974\text{ }\Omega$, sedangkan $R_{\text{rad,M1}} = 31.171(\pi \cdot 0,025^2)^2 = 0,120\text{ }\Omega$ (lebih dari $16$ kali lebih kecil!). Latihan: Tentukan nilai rasio $d/\lambda$ saat kedua rumus sederhana tersebut berpotongan (sebagai batas atas kegagalan aproksimasi dipole kecil).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan ferrite core ber-permeabilitas efektif $\mu_r$ yang dapat menaikkan $m_0$ pada antena loop AM.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan impedansi terminal dan rugi ohmik pada Bab 12. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $R_{\text{rad,E1}}$ dipole Hertz (arus seragam) dengan dipole pendek arus segitiga tanpa menyertakan faktor $1/4$ pada tahanan radiasi.</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi ortogonal dan superposisi sumber E1 + M1 (dipole Huygens)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis radiasi ketika dipole listrik sepanjang $\hat{\mathbf{x}}$ dan dipole magnetik sepanjang $\hat{\mathbf{y}}$ berosilasi sefasa di titik asal dengan syarat $p_0 = m_0/c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan terciptanya pola kardioid $(1 + \cos\theta)^2$ searah yang menghapus radiasi ke belakang.</p>
  <h4>Poin bahasan</h4><p>Superposisi medan jauh $\tilde{\mathbf{E}} \propto \hat{\mathbf{x}}(\cos\theta - 1)$ di bidang $xz$ (bergantung tanda $m_0/cp_0 = \pm 1$); pembatalan total di $\theta = \pi$ dan penguatan ganda di $\theta = 0$; konsep sumber Huygens dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pola daya kardioid: $U(\theta) \propto (1 + \cos\theta)^2$; direktivitas maksimum sumber Huygens $D_0 = 3,0$ ($4,77\text{ dBi}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan interferensi: (1) pastikan amplitudo medan jauh E1 dan M1 tepat sama ($p_0 = m_0/c$); (2) samakan fasanya sehingga keduanya sefasa di arah $+\hat{\mathbf{z}}$; (3) karena M1 memiliki simetri ganjil pada komponen $\mathbf{E}$ relatif terhadap $\hat{\mathbf{r}}$, keduanya otomatis berlawanan fasa di $-\hat{\mathbf{z}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Evaluasi rasio depan-ke-belakang (<em>front-to-back ratio</em>) sumber Huygens ideal: di $\theta = 0$, $(1+1)^2 = 4$; di $\theta = \pi$, $(1-1)^2 = 0$; rasio takhingga! Di bidang samping ($\theta = \pi/2$), $(1+0)^2 = 1$, yaitu $-6,02\text{ dB}$ dari puncak. Latihan: Integralkan $(1+\cos\theta)^2\sin\theta$ pada $[0,\pi]$ untuk membuktikan direktivitas maksimumnya tepat $D_0 = 3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya memperkenalkan superposisi sepasang E1–M1 ideal; desain antena direksional praktis seperti Yagi-Uda atau horn berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 9 dan Bab 10 untuk menunjukkan bagaimana sifat polarisasi dan simetri dipakai membentuk berkas. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa direktivitas maksimum gabungan E1 dan M1 cukup dijumlahkan menjadi $1,5 + 1,5 = 3,0$ tanpa alasan interferensi; sebenarnya angka $3,0$ muncul tepat karena penekanan sempurna di setengah bola belakang.</p>
  </details>
  <details>
  <summary><h3>D. Simetri paritas (P) dan konsekuensi dalam spektroskopi klasik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku transformasi inversi ruang ($\mathbf{r} \to -\mathbf{r}$) antara momen dipole listrik (vektor polar) dan dipole magnetik (vektor aksial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa transisi atomik tidak dapat memancarkan E1 dan M1 secara bersamaan di antara dua tingkat berparitas pasti.</p>
  <h4>Poin bahasan</h4><p>Paritas vektor polar $\mathbf{p} \xrightarrow{P} -\mathbf{p}$ (paritas ganjil, $-1$); paritas vektor aksial $\mathbf{m} \xrightarrow{P} +\mathbf{m}$ (paritas genap, $+1$); aturan seleksi paritas E1 (berubah paritas) vs M1 (paritas tetap).</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi koordinat $P: (x,y,z) \mapsto (-x,-y,-z)$; medan listrik $\mathbf{E} \to -\mathbf{E}$, medan magnet $\mathbf{B} \to +\mathbf{B}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji paritas: terapkan $\mathbf{r} \to -\mathbf{r}$ pada definisi sumber. Karena $\rho$ skalar murni, $\mathbf{p} = \int \mathbf{r}\rho\,d\tau$ membalik tanda; karena $\mathbf{J}$ vektor polar, $\mathbf{m} = \frac{1}{2}\int (\mathbf{r}\times\mathbf{J})\,d\tau$ adalah perkalian dua vektor polar sehingga tandanya tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk gelombang jauh pada arah $\hat{\mathbf{r}}$, paritas medan radiasi E1 ($\ell=1$) adalah $(-1)^1 = -1$ (ganjil, $-1$), sedangkan paritas medan radiasi M1 ($\ell=1$) adalah $(-1)^{\ell+1} = +1$ (genap). Latihan: Periksa paritas tensor kuadrupol listrik $Q_{ij} = \int(3x_i x_j - r^2\delta_{ij})\rho\,d\tau$ dan tentukan apakah E2 sama paritasnya dengan M1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sifat paritas klasik; perhitungan elemen matriks operator kuantum dibahas di Bidang 03 Cabang 04 (Fisika Kuantum).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan matematis Bab 11.A–11.C dengan prinsip simetri fundamental. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dipole magnetik memiliki paritas ganjil hanya karena punya indeks multipol $\ell = 1$ sama seperti dipole listrik.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi dengan bidang tanah konduktor sempurna (teorema bayangan)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metode bayangan untuk membandingkan perilaku E1 vs M1 saat ditempatkan dekat bidang konduktor sempurna (PEC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan orientasi mana yang saling menguatkan (meningkatkan radiasi) dan mana yang saling meniadakan (mematikan radiasi).</p>
  <h4>Poin bahasan</h4><p>Dipole listrik vertikal di atas tanah: bayangan searah ($+p$); dipole listrik horizontal dekat tanah: bayangan berlawanan ($-p$); dipole magnetik vertikal (loop horizontal) dekat tanah: bayangan berlawanan ($-m$); dipole magnetik horizontal (loop vertikal): bayangan searah ($+m$).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat batas PEC di $z=0$: $\mathbf{E}_\parallel = 0$ dan $B_\perp = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bayangan cepat: gambar sumber di $z = +h$ dan bayangan di $z = -h$. Untuk muatan listrik, tanda muatan terbalik di bayangan. Untuk arus listrik, arus sejajar tanah terbalik arah, sedangkan arus tegak lurus tanah mempertahankan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dipole listrik vertikal diletakkan tepat di atas bidang PEC ($h \to 0$). Bayangannya menggandakan momen menjadi $2p$ di setengah bola atas ($2\pi\text{ sr}$), sehingga medan di ekuator menjadi $2$ kali lipat, rapat daya menjadi $4$ kali lipat, namun terintegrasi di setengah bola saja sehingga daya total menjadi $2$ kali lipat (dan direktivitas maksimum naik dari $1,5$ menjadi $3,0$!). Latihan: Jelaskan mengapa antena AM vertikal memanfaatkan efek ini sedangkan loop horizontal dekat tanah mengalami pembatalan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan tanah sebagai konduktor sempurna datar takhingga; rugi konduktivitas tanah nyata ($\sigma$ hingga) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan sistematis E1 vs M1 dan menjadi jembatan ke pemodelan impedansi terminal pada Bab 12. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan tanda bayangan muatan listrik pada orientasi dipole magnetik tanpa memperhatikan bahwa putaran arus membalik tanda vektor aksial $\mathbf{m}$ berbeda dari vektor polar $\mathbf{p}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Impedansi Radiasi Pengantar dan Keseimbangan Energi pada Terminal Sumber</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan fluks energi medan radiasi menjadi parameter rangkaian listrik yang akrab — impedansi radiasi $R_{\text{rad}}$, reaktansi masukan $X_{\text{in}}$, resistansi rugi $R_{\text{loss}}$, dan efisiensi radiasi $e_{\text{rad}}$ — pada tingkat pengantar fisika tanpa masuk ke teknik <em>impedance matching</em> RF kompleks.</p>
  <details>
  <summary><h3>A. Definisi tahanan radiasi R_rad dari daya total</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan daya total radiasi $P_{\text{rad}}$ dengan arus puncak $I_0$ (atau RMS $I_{\text{rms}}$) pada terminal sumber melalui tahanan ekuivalen $R_{\text{rad}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $R_{\text{rad}}$ tanpa tertukar antara konvensi arus puncak dan arus RMS.</p>
  <h4>Poin bahasan</h4><p>Definisi daya disipasi ekuivalen $P_{\text{rad}} = \frac{1}{2} I_0^2 R_{\text{rad}} = I_{\text{rms}}^2 R_{\text{rad}}$; makna fisik bahwa $R_{\text{rad}}$ bukanlah resistansi panas ohmik melainkan energi yang benar-benar lolos ke ruang bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahanan radiasi $R_{\text{rad}} = \frac{2P_{\text{rad}}}{I_0^2}$ ($\Omega$); arus RMS $I_{\text{rms}} = I_0/\sqrt{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi faktor $2$: selalu pastikan apakah arus yang diberikan adalah amplitudo puncak fasor $I_0$ (pakai faktor $\frac{1}{2}$) atau nilai efektif RMS (tanpa faktor $\frac{1}{2}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk dipole Hertz dengan $P_{\text{rad}} = 10,0\text{ W}$ dan arus puncak $I_0 = 0,50\text{ A}$, maka $R_{\text{rad}} = \frac{2\times 10,0}{0,25} = 80,0\text{ }\Omega$. Jika nilai $0,50\text{ A}$ adalah arus RMS, $R_{\text{rad}}$ hanya $40,0\text{ }\Omega$. Latihan: Tunjukkan bahwa $R_{\text{rad}}$ dipole Hertz bernilai tepat $80\pi^2(d/\lambda)^2\text{ }\Omega$ dari rumus $P_{E1}$ Bab 8.A.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perhitungan impedansi input dengan metode EMF terinduksi (<em>induced EMF method</em>) atau metode momen (MoM) yang dibahas pada buku teknik antena.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8.A langsung dengan deskripsi rangkaian ekivalen sumber di Subbab 12.B. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan arus puncak $I_0$ ke dalam rumus $I^2 R_{\text{rad}}$ sehingga memperoleh tahanan radiasi yang meleset faktor $2$.</p>
  </details>
  <details>
  <summary><h3>B. Nilai numerik R_rad untuk dipole Hertz dan ketergantungannya pada (d/λ)²</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis nilai kuantitatif $R_{\text{rad}} = 80\pi^2(d/\lambda)^2$ di berbagai skala kekompakan $d/\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan mengapa dipole yang sangat pendek memiliki tahanan radiasi sangat kecil dibanding kabel transmisi standar ($50\text{ }\Omega$).</p>
  <h4>Poin bahasan</h4><p>Substitusi $\eta_0 = 120\pi$ (aproksimasi) vs $\eta_0 = 376,730\text{ }\Omega$ (CODATA 2022) ke dalam $R_{\text{rad}} = \frac{2\pi}{3}\eta_0 (d/\lambda)^2$; perbandingan angka $789,568(d/\lambda)^2$ vs $789,00(d/\lambda)^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien eksak CODATA 2022: $\frac{2\pi}{3}\eta_0 = 789,022\text{ }\Omega$ (aproksimasi klasik $\eta_0 \approx 120\pi$ memberi $80\pi^2 \approx 789,568\text{ }\Omega$, selisih $0,07\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: masukkan rasio $d/\lambda$. Bila $d/\lambda = 0,1$, $(d/\lambda)^2 = 0,01$, sehingga $R_{\text{rad}} \approx 7,89\text{ }\Omega$. Bila $d/\lambda = 0,01$, $R_{\text{rad}} \approx 0,0789\text{ }\Omega$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $f = 1,00\text{ MHz}$ (gelombang AM, $\lambda = 299,8\text{ m}$), kawat dipole sepanjang $d = 3,00\text{ m}$ ($d/\lambda = 0,0100$) memiliki $R_{\text{rad}} = 789,02\times 10^{-4} = 0,0789\text{ }\Omega$. Untuk memancarkan $P = 100\text{ W}$, diperlukan arus puncak $I_0 = \sqrt{200/0,0789} = 50,3\text{ A}$! Latihan: Hitung $R_{\text{rad}}$ pada $d/\lambda = 0,05$ menggunakan nilai $\eta_0 = 376,730\text{ }\Omega$ dan bandingkan dengan aproksimasi $80\pi^2(d/\lambda)^2$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini khusus untuk arus <em>seragam</em> (dipole Hertz ideal); dipole pendek kawat terbuka tanpa reservor dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 12.A dan menyiapkan analisis rugi ohmik pada Subbab 12.D. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $R_{\text{rad}} = 80\pi^2(d/\lambda)^2$ untuk dipole setengah-gelombang ($d/\lambda = 0,5$), yang menghasilkan $197\text{ }\Omega$ alih-alih nilai benar sekitar $73,1\text{ }\Omega$.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi masukan kompleks Z_in = (R_rad + R_loss) + iX_in</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual munculnya bagian reaktif $X_{\text{in}}$ dari energi medan dekat yang tersimpan di sekitar dipole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan tanda $X_{\text{in}}$ dengan sifat kapasitif dipole listrik pendek dan sifat induktif loop magnetik kecil.</p>
  <h4>Poin bahasan</h4><p>Model rangkaian seri ekivalen $Z_{\text{in}} = R_{\text{rad}} + R_{\text{loss}} + iX_{\text{in}}$ (konvensi $e^{-i\omega t}$: reaktansi kapasitif $X_C = +1/(\omega C)$, induktif $X_L = -\omega L$); mengapa $W_E > W_B$ membuat dipole listrik pendek bersifat kapasitif besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya kompleks masukan $P_{\text{in}} = \frac{1}{2}\tilde{V}_0\tilde{I}_0^* = \frac{1}{2}I_0^2(R_{\text{rad}} + R_{\text{loss}} + iX_{\text{in}})$ ($\text{W}$ / $\text{VA}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan tanda konvensi: pada konvensi fisika $e^{-i\omega t}$, impedansi kapasitor adalah $Z_C = i/(\omega C)$ (imajiner positif) dan induktor $Z_L = -i\omega L$ (imajiner negatif), berlawanan tanda dengan konvensi teknik elektro $e^{+j\omega t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Sebuah dipole pendek ideal memiliki $R_{\text{rad}} = 1,00\text{ }\Omega$, $R_{\text{loss}} = 0,50\text{ }\Omega$, dan kapasitansi ujung $C = 5,0\text{ pF}$ pada $f = 100\text{ MHz}$ ($\omega = 6,283\times 10^8\text{ rad s}^{-1}$). Maka $|X_C| = 1/(\omega C) = 318,3\text{ }\Omega$, jauh mendominasi resistansi sehingga tegangan terminal jauh lebih besar dari arus $\times R_{\text{rad}}$. Latihan: Hitung sudut fasa antara tegangan dan arus terminal pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak $X_{\text{in}}$ memerlukan analisis distribusi arus dan jari-jari kawat $a$ (rumus Schelkunoff), yang berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep energi reaktif Bab 7.D ke antarmuka rangkaian listrik. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konvensi waktu ($e^{-i\omega t}$ vs $e^{+j\omega t}$) saat membaca buku teks fisika dan teknik secara bersamaan sehingga salah menafsirkan sumber kapasitif sebagai induktif.</p>
  </details>
  <details>
  <summary><h3>D. Resistansi ohmik efek kulit (skin effect) dan efisiensi radiasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi panas konduktor pada frekuensi tinggi menggunakan kedalaman kulit $\delta_s$ untuk membandingkan $R_{\text{loss}}$ terhadap $R_{\text{rad}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai efisiensi radiasi $e_{\text{rad}} = R_{\text{rad}}/(R_{\text{rad}} + R_{\text{loss}})$ dan penguatan (<em>gain</em>) $G = e_{\text{rad}} D_0$.</p>
  <h4>Poin bahasan</h4><p>Kedalaman kulit $\delta_s = \sqrt{\frac{2}{\omega\mu_0\sigma}}$; resistansi permukaan $R_s = \frac{1}{\sigma\delta_s} = \sqrt{\frac{\omega\mu_0}{2\sigma}}$; resistansi ohmik kawat bundar jari-jari $a$ sepanjang $d$ (arus seragam): $R_{\text{loss}} = \frac{d}{2\pi a} R_s$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas tembaga $\sigma_{\text{Cu}} \approx 5,8\times 10^7\text{ S m}^{-1}$; efisiensi $e_{\text{rad}} = \frac{R_{\text{rad}}}{R_{\text{rad}} + R_{\text{loss}}}$; <em>gain</em> $G = e_{\text{rad}} D_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung efisiensi: (1) hitung $\delta_s$ pada frekuensi $f$; (2) pastikan jari-jari kawat $a \gg \delta_s$ agar rumus permukaan sah; (3) hitung $R_{\text{loss}}$; (4) bandingkan terhadap $R_{\text{rad}}$ dalam rasio $e_{\text{rad}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat tembaga panjang $d = 0,10\text{ m}$ dan jari-jari $a = 1,0\text{ mm}$ pada $f = 10\text{ MHz}$ ($\lambda = 29,98\text{ m}$, $d/\lambda = 0,00334$): $\delta_s = \sqrt{2/(2\pi\cdot 10^7 \cdot 4\pi\cdot 10^{-7}\cdot 5,8\times 10^7)} = 20,9\text{ }\mu\text{m}$, $R_s = 8,25\times 10^{-4}\text{ }\Omega$, sehingga $R_{\text{loss}} = 0,0131\text{ }\Omega$. Sementara $R_{\text{rad}} = 789,02(0,00334)^2 = 0,00878\text{ }\Omega$! Efisiensinya hanya $e_{\text{rad}} = 0,00878/(0,00878+0,0131) = 40,1\%$ ($G = 0,603 = -2,20\text{ dBi}$). Latihan: Ulangi perhitungan untuk panjang kawat $d = 1,0\text{ m}$ pada frekuensi yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya memasukkan rugi ohmik kawat lurus tanpa rugi dielektrik, sambungan solder, atau rugi jaringan penyesuai impedansi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa antena berukuran jauh di bawah panjang gelombang sulit dibuat efisien. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan resistansi DC kawat ($R_{\text{DC}} = d/(\pi a^2\sigma)$) pada frekuensi radio MHz, sehingga meremehkan rugi konduktor hingga puluhan kali lipat.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh ketidakcocokan impedansi (koefisien pantul Γ)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fraksi daya yang benar-benar diterima oleh dipole ketika dihubungkan ke sumber berimpedansi karakteristik $Z_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan kerugian refleksi (<em>mismatch loss</em>) dari kerugian ohmik internal ($e_{\text{rad}}$).</p>
  <h4>Poin bahasan</h4><p>Koefisien pantul tegangan $\Gamma = \frac{Z_{\text{in}} - Z_0}{Z_{\text{in}} + Z_0}$; efisiensi refleksi $e_r = 1 - |\Gamma|^2$; efisiensi total $e_0 = e_r e_{\text{rad}}$; mengapa reaktansi besar $X_{\text{in}}$ membuat $|\Gamma| \to 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio gelombang berdiri tegangan $\text{VSWR} = \frac{1+|\Gamma|}{1-|\Gamma|}$; efisiensi total $e_0 = (1-|\Gamma|^2)e_{\text{rad}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi antarmuka: masukkan $Z_{\text{in}} = R + iX$ dan $Z_0$ riil (misal $50\text{ }\Omega$), lalu hitung $|\Gamma|^2 = \frac{(R - Z_0)^2 + X^2}{(R + Z_0)^2 + X^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika dipole memiliki $Z_{\text{in}} = 10 + 100i\text{ }\Omega$ dihubungkan langsung ke sumber $Z_0 = 50\text{ }\Omega$, maka $|\Gamma|^2 = \frac{(-40)^2 + 100^2}{(60)^2 + 100^2} = \frac{11.600}{13.600} = 0,853$, sehingga hanya $e_r = 14,7\%$ daya sumber yang masuk ke dipole! Latihan: Hitung $|\Gamma|^2$ dan $e_r$ apabila bagian reaktif $X = 100\text{ }\Omega$ ditiadakan sempurna menjadi $Z_{\text{in}} = 10\text{ }\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain <em>L-network</em>, <em>stub matching</em>, atau <em>balun</em> — seluruh rekayasa pencocokan impedansi adalah ranah Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis impedansi pengantar sebelum melihat perbedaan model reservor vs arus segitiga pada Bab 13. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan efisiensi radiasi internal ($e_{\text{rad}}$) atas hilangnya daya yang sebenarnya terpantul balik ke generator akibat ketidakcocokan impedansi ($e_r$).</p>
  </details>
  <details>
  <summary><h3>F. Keseimbangan daya internal: kerja medan radiasi terhadap arus sumber</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa nilai $R_{\text{rad}}$ dapat diturunkan langsung dari volume sumber (bukan hanya dari bola jauh) melalui kerja gaya reaksi medan sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan $-\frac{1}{2}\mathrm{Re}\int \tilde{\mathbf{E}}\cdot\tilde{\mathbf{J}}^*\,d\tau'$ dengan nilai $P_{\text{rad}}$ pada bola takhingga.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor $\sin(kr)/(kr) = 1 - (kr)^2/6 + \dots$ pada komponen riil medan listrik di sepanjang elemen dipole; pembatalan singularitas elektrostatis pada bagian riil daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku medan listrik berfasa dengan arus pada sumbu dipole: $\mathrm{Re}[\tilde{E}_z(r\to 0)] = -\frac{\mu_0 \omega^2 I_0 d}{6\pi c}$ (tanda berlawanan arus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan konservasi: kalikan $-\frac{1}{2}\mathrm{Re}[\tilde{E}_z]$ dengan $I_0 d$. Hasilnya tepat $\frac{\mu_0\omega^2 I_0^2 d^2}{12\pi c} = \frac{\eta_0 k^2 I_0^2 d^2}{12\pi} = P_{\text{rad}}$, tepat sama dengan fluks bola jauh Bab 7.C!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $I_0 d = 0,100\text{ A m}$ pada $f = 300\text{ MHz}$ ($\omega = 1,885\times 10^9\text{ rad s}^{-1}$), medan lawan efektif di dalam dipole adalah $|E_{\text{rad,self}}| = \frac{(1,2566\times 10^{-6})(3,553\times 10^{18})(0,100)}{6\pi(2,9979\times 10^8)} = 79,0\text{ V m}^{-1}$. Kerja per siklus memberi daya $P = \frac{1}{2}(79,0)(0,100) = 3,95\text{ W}$ — identik dengan hasil Bab 7.C! Latihan: Tunjukkan bahwa percepatan turunan ketiga $\dddot{\mathbf{p}}$ pada gaya Abraham–Lorentz berasal dari suku riil medan sendiri yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan ekspansi bagian reguler medan sendiri; renormalisasi massa elektromagnetik dibahas sekilas pada Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan fisika mendalam menuju topik reaksi radiasi pada Bab 15. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira tidak ada energi yang dikeluarkan sumber bila tidak ada hambatan ohmik; medan listrik radiasi lokal tepat di dalam kawat tetap melakukan gaya pengereman yang harus dilawan oleh tegangan generator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Antena Dipole Hertz: Model Pengantar dengan Reservor Muatan vs Arus Segitiga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan wujud fisik pengantar antena dipole Hertz (dua bola logam berujung reservor kapasitif) dan membandingkannya dengan dipole kawat pendek terbuka berdistribusi arus segitiga serta sekilas perbandingannya terhadap dipole setengah-gelombang.</p>
  <details>
  <summary><h3>A. Struktur antena dipole Hertz dengan dua bola kapasitif di ujung</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana syarat arus seragam $I(z) = I_0$ secara fisik dapat didekati menggunakan dua bola logam di ujung kawat pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitansi kira-kira bola logam dan memverifikasi bahwa muatan terutama terkumpul di bola, bukan di kawat.</p>
  <h4>Poin bahasan</h4><p>Dua bola konduktor berjari-jari $R_b$ terpisah jarak $d \gg R_b$ dihubungkan kawat tipis; arus pengisian bola $I = \dot{q}$ seragam sepanjang kawat; kapasitas terisolasi bola $C_b = 4\pi\varepsilon_0 R_b$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan puncak antar-bola $V_0 \approx \frac{q_0}{2\pi\varepsilon_0 R_b} = \frac{I_0}{2\pi\varepsilon_0 \omega R_b}$ ($\text{V}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi syarat arus seragam: bandingkan kapasitansi ujung $C_{\text{ujung}} \approx 2\pi\varepsilon_0 R_b$ terhadap kapasitansi terdistribusi kawat. Bila $C_{\text{ujung}}$ mendominasi, profil arus sepanjang $d$ mendekati konstanta datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua bola logam berjari-jari $R_b = 0,15\text{ m}$ (mirip aparatus Hertz asli) terpisah $d = 1,0\text{ m}$ memiliki kapasitansi ujung seri $C \approx 2\pi\varepsilon_0 R_b = 8,34\text{ pF}$. Pada $f = 50\text{ MHz}$ ($\omega = 3,142\times 10^8\text{ rad s}^{-1}$) dengan arus $I_0 = 1,0\text{ A}$, tegangan antar-bola mencapai $V_0 \approx 381\text{ V}$. Latihan: Hitung daya radiasi konfigurasi ini jika arus dianggap seragam sepanjang $1,0\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain <em>top-hat capacitive loading</em> praktis untuk pemancar LF/MF komersial.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan model ideal Bab 4.A menjadi perangkat fisik nyata; menghubungkan ke eksperimen Hertz pada Bab 14. Sumber: [Hertz1888a] Hertz (1888).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa kawat logam lurus pendek <em>tanpa</em> bola atau pelat ujung tetap memiliki arus seragam $I(z) = I_0$ hingga ke ujung terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Dipole pendek kawat terbuka dengan profil arus segitiga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan efek syarat batas $I(\pm d/2) = 0$ pada kawat tipis tanpa reservor muatan terhadap momen dipole efektif dan tahanan radiasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa panjang efektif dipole pendek arus segitiga adalah $d_{\text{eff}} = d/2$ sehingga $R_{\text{rad}} = 20\pi^2(d/\lambda)^2$.</p>
  <h4>Poin bahasan</h4><p>Profil arus segitiga $I(z) = I_0\left(1 - \frac{2|z|}{d}\right)$ untuk $|z| \le d/2$; integral elemen arus $\int_{-d/2}^{d/2} I(z)\,dz = \frac{1}{2} I_0 d$; reduksi medan jauh sebesar faktor $1/2$ dan daya total sebesar faktor $1/4$.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang efektif $d_{\text{eff}} = d/2$; tahanan radiasi dipole pendek $R_{\text{rad,pendek}} = 20\pi^2\left(\frac{d}{\lambda}\right)^2 \approx 197,4\left(\frac{d}{\lambda}\right)^2\text{ }\Omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyesuaian: setiap kali mengganti model dipole Hertz (arus datar) menjadi kawat terbuka pendek (arus segitiga), kalikan $\mathbf{E}$ dan $\mathbf{B}$ jauh dengan $1/2$, lalu kalikan $P_{\text{rad}}$ dan $R_{\text{rad}}$ dengan $1/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Kawat terbuka pendek panjang $d = 0,10\lambda$ memiliki $R_{\text{rad,pendek}} = 20\pi^2(0,10)^2 = 1,974\text{ }\Omega$, dibandingkan $7,896\text{ }\Omega$ untuk dipole Hertz yang sama panjangnya. Pola sudut $\sin^2\theta$ dan direktivitas $D_0 = 1,5$ tetap sama persis! Latihan: Hitung arus puncak $I_0$ di titik tengah kawat yang dibutuhkan agar memancarkan daya $5,0\text{ W}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk $d/\lambda \le 0,1$; ketika $d/\lambda$ mendekati $0,5$, profil arus beralih dari linier segitiga ke sinusoidal $\sin[k(d/2 - |z|)]$.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi angka Bab 12.B untuk geometri kawat pendek yang lebih realistis. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa karena integral arus berkurang faktor $2$, tahanan radiasi turun faktor $4$ (bukan $2$).</p>
  </details>
  <details>
  <summary><h3>C. Transisi pengantar menuju dipole setengah-gelombang (d = λ/2)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas atas validitas aproksimasi dipole pendek dengan membandingkan pola dan tahanan radiasi terhadap dipole setengah-gelombang ($d = \lambda/2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan numerik perbedaan $\sin^2\theta$ terhadap $\left[\frac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta}\right]^2$.</p>
  <h4>Poin bahasan</h4><p>Distribusi arus sinusoidal $I(z) = I_0\cos(kz)$ untuk $|z| \le \lambda/4$; pola daya $F(\theta) = \left[\frac{\cos(\frac{\pi}{2}\cos\theta)}{\sin\theta}\right]^2$; direktivitas $D_0 = 1,641$ ($2,15\text{ dBi}$); tahanan radiasi $R_{\text{rad}} \approx 73,1\text{ }\Omega$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar berkas setengah-daya dipole $\lambda/2$: $\text{HPBW} \approx 78^\circ$ (lebih sempit dari $90^\circ$ milik dipole Hertz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perbandingan cepat: pada $\theta = 30^\circ$, pola daya dipole pendek bernilai $0,250$ sedangkan dipole $\lambda/2$ bernilai $[\cos(1,360)/0,5]^2 = 0,175$ — berkas $\lambda/2$ sedikit lebih terfokus di ekuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selisih direktivitas antara dipole $\lambda/2$ dan dipole Hertz adalah $2,15 - 1,76 = 0,39\text{ dB}$ ($1,641/1,500 = 1,094$). Sementara tahanan radiasinya ($73,1\text{ }\Omega$) jauh lebih cocok dengan kabel koaksial standar $50$–$75\text{ }\Omega$. Latihan: Hitung nilai pola daya dipole $\lambda/2$ pada sudut $\theta = 45^\circ$ dan bandingkan dengan $\sin^2 45^\circ = 0,500$.</p>
  <h4>Batas Cakupan</h4><p>Hanya menyajikan perbandingan pengantar sebagai batas atas aproksimasi dipole kecil; analisis penuh konstruksi dan umpan dipole $\lambda/2$ adalah milik Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan yang tertulis di awal buku terhadap Buku 35. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dipole setengah-gelombang adalah dipole 'Hertz'; ia tidak lagi memenuhi $d \ll \lambda$ sehingga ekspansi fasa orde nol tidak berlaku.</p>
  </details>
  <details>
  <summary><h3>D. Faktor panjang efektif untuk distribusi arus sembarang I(z)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan konsep panjang efektif $h_{\text{eff}}$ untuk membandingkan berbagai profil arus aksial pendek terhadap model Hertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $h_{\text{eff}}$ dari integral arus dibagi arus titik umpan $I(0)$.</p>
  <h4>Poin bahasan</h4><p>Definisi $h_{\text{eff}} = \frac{1}{I(0)}\int_{-d/2}^{d/2} I(z)\,dz$; contoh arus seragam ($h_{\text{eff}} = d$), arus segitiga ($h_{\text{eff}} = d/2$), dan arus trapesium akibat bola ujung kecil ($d/2 < h_{\text{eff}} < d$).</p>
  <h4>Definisi &amp; notasi</h4><p>Tahanan radiasi umum dipole kecil: $R_{\text{rad}} = 80\pi^2\left(\frac{h_{\text{eff}}}{\lambda}\right)^2$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan $d \ll \lambda$ sehingga variasi fasa $e^{-ikz\cos\theta} \approx 1$; (2) integralkan profil arus $I(z)$ terhadap $z$; (3) bagi dengan $I(0)$ untuk memperoleh $h_{\text{eff}}$; (4) masukkan ke rumus $80\pi^2(h_{\text{eff}}/\lambda)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk profil arus trapesium dengan arus ujung $I(\pm d/2) = 0,5 I_0$ dan linier ke pusat $I(0) = I_0$, diperoleh $h_{\text{eff}} = 0,75 d$. Maka $R_{\text{rad}} = 80\pi^2(0,75)^2(d/\lambda)^2 = 45\pi^2(d/\lambda)^2 \approx 444,1(d/\lambda)^2\text{ }\Omega$. Latihan: Hitung $h_{\text{eff}}$ untuk profil arus parabolik $I(z) = I_0[1 - (2z/d)^2]$.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid selama arah arus tetap satu dimensi sepanjang kawat pendek dan efek keterlambatan fasa sepanjang $d$ diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Subbab 13.A dan 13.B ke dalam satu formula ringkas. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $h_{\text{eff}}$ pada kawat yang panjangnya melebihi $\lambda/2$ tempat arus dapat berbalik tanda sehingga bagian-bagian kawat saling mengurangi radiasi.</p>
  </details>
  <details>
  <summary><h3>E. Parameter fisis penerima: tegangan rangkaian terbuka pada dipole pendek</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan panjang efektif $h_{\text{eff}}$ dengan tegangan terbuka $V_{\text{oc}}$ yang diinduksi oleh medan listrik datang $\mathbf{E}_{\text{inc}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $V_{\text{oc}}$ dan daya terima maksimum terpadan (<em>matched load</em>) pada dipole pendek.</p>
  <h4>Poin bahasan</h4><p>Hubungan resiprositas $V_{\text{oc}} = \mathbf{E}_{\text{inc}}\cdot\mathbf{h}_{\text{eff}}$; rangkaian Thévenin penerima dengan sumber tegangan $V_{\text{oc}}$ dan impedansi seri $Z_{\text{in}}$; daya maksimum ke beban terpadan $P_{\max} = \frac{|V_{\text{oc}}|^2}{8R_{\text{rad}}}$ (tanpa rugi).</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi dengan luas efektif: $P_{\max} = \frac{E_0^2 h_{\text{eff}}^2}{8 R_{\text{rad}}} = \left(\frac{E_0^2}{2\eta_0}\right)\left(\frac{1,5\lambda^2}{4\pi}\right) = \langle S_{\text{inc}}\rangle A_{e,\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan konsistensi: substitusikan $R_{\text{rad}} = \frac{2\pi\eta_0}{3}(h_{\text{eff}}/\lambda)^2$ ke dalam $\frac{E_0^2 h_{\text{eff}}^2}{8R_{\text{rad}}}$. Faktor $h_{\text{eff}}^2$ <em>saling menghapus</em> secara eksak!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Gelombang bidang $E_0 = 10,0\text{ mV m}^{-1}$ pada $f = 100\text{ MHz}$ ($\lambda = 2,998\text{ m}$) menimpa dipole pendek $d = 0,20\text{ m}$ ($h_{\text{eff}} = 0,10\text{ m}$) dengan polarisasi sejajar. Maka $V_{\text{oc}} = 1,00\text{ mV}$, $R_{\text{rad}} = 0,878\text{ }\Omega$, dan $P_{\max} = \frac{10^{-6}}{8\times 0,878} = 1,424\times 10^{-7}\text{ W} = 0,142\text{ }\mu\text{W}$. Latihan: Hitung daya maksimum tersebut menggunakan $A_{e,\max} = 1,5\lambda^2/(4\pi)$ dan pastikan angkanya identik.</p>
  <h4>Batas Cakupan</h4><p>Hanya menguraikan prinsip fisika penerimaan; analisis <em>noise figure</em> dan penguat LNA dibahas di buku rekayasa telekomunikasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis detektor celah percik (<em>spark-gap ring</em>) yang dipakai Hertz di Bab 14. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa tegangan terbuka maksimum selalu terjadi saat dipole diperpendek tanpa batas; $V_{\text{oc}}$ turun linier terhadap $h_{\text{eff}}$, namun jika bebas rugi dan terpadan sempurna $P_{\max}$ tetap konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Eksperimen Heinrich Hertz (1887–1888) dan Verifikasi Gelombang Elektromagnetik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelaah rangkaian eksperimen historis Heinrich Hertz di Karlsruhe yang pertama kali membangkitkan, mendeteksi, dan mengukur gelombang elektromagnetik buatan menggunakan osilator dipole.</p>
  <details>
  <summary><h3>A. Desain osilator dipole Hertz dan kumparan induksi Ruhmkorff</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan anatomi osilator dipole Hertz berupa dua batang logam dengan bola kuningan berkapasitansi ujung dan celah percik di tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi resonansi perkiraan $f_0 = \frac{1}{2\pi\sqrt{LC}}$ dari parameter fisik aparatus Hertz.</p>
  <h4>Poin bahasan</h4><p>Kumparan Ruhmkorff pengisi tegangan tinggi; pelepasan percik di celah tengah menghasilkan osilasi LC teredam sangat cepat pada frekuensi puluhan hingga ratusan MHz; peranan ionisasi udara dalam mempertahankan konduksi celah.</p>
  <h4>Definisi &amp; notasi</h4><p>Orde frekuensi eksperimen 1887–1888: $\sim 50\text{ MHz}$ ($\lambda \approx 6\text{ m}$) hingga $\sim 450\text{ MHz}$ ($\lambda \approx 0,66\text{ m}$ pada eksperimen reflektor parabolik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi frekuensi osilator: (1) taksir induktansi total batang $L$ ($\sim 10^{-7}\text{ H}$); (2) taksir kapasitansi dua bola $C$ ($\sim 5\text{–}15\text{ pF}$); (3) hitung $f_0 = \frac{1}{2\pi\sqrt{LC}}$ dan panjang gelombang $\lambda = c/f_0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika $L = 0,20\text{ }\mu\text{H}$ dan $C = 10\text{ pF}$, maka $f_0 = \frac{1}{2\pi\sqrt{2\times 10^{-18}}} = 112,5\text{ MHz}$ ($\lambda = 2,66\text{ m}$). Untuk eksperimen UHF Hertz ($f \approx 450\text{ MHz}$), ukuran batang diperkecil drastis menjadi $\sim 26\text{ cm}$. Latihan: Hitung kapasitansi $C$ yang menghasilkan $\lambda = 6,0\text{ m}$ jika $L = 0,50\text{ }\mu\text{H}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas parameter fisika osilator historis; sejarah biografi Hertz di luar relevansi eksperimen tidak diuraikan panjang.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri dipole reservor Bab 13.A ke bukti empiris bersejarah. Sumber: [Hertz1887] Hertz (1887).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa osilator Hertz memancarkan gelombang kontinu monokromatik murni; sinyalnya adalah rentetan pulsa osilasi teredam cepat (<em>damped wave trains</em>) yang dipicu setiap lonjakan percikan.</p>
  </details>
  <details>
  <summary><h3>B. Detektor cincin celah percik (resonator dipole magnetik)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja penerima sederhana Hertz berupa cincin kawat tembaga berujung bola kecil dengan celah mikrometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sensitivitas orientasi cincin terhadap arah medan magnetik $\mathbf{B}$ dan medan listrik $\mathbf{E}$ sesuai hukum Faraday.</p>
  <h4>Poin bahasan</h4><p>Resonansi LC internal cincin penerima; induksi GGL $\mathcal{E} = -\frac{d\Phi_B}{dt}$ maksimum bila normal cincin sejajar $\mathbf{B}$; posisi celah menentukan sensitivitas terhadap $\mathbf{E}$ lokal; pengamatan percikan sekunder dalam ruangan gelap.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang keliling cincin $\ell \approx \lambda/2$ untuk penguatan resonansi pada eksperimen Hertz; panjang celah pengamatan orde $\sim 10\text{–}100\text{ }\mu\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik polarisasi Hertz: putar cincin penerima di bidang yang tegak lurus arah propagasi dan catat sudut tempat percikan sekunder menjadi maksimum vs padam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk gelombang $f = 60\text{ MHz}$ ($\lambda = 5,0\text{ m}$), cincin berdiameter $D = 0,70\text{ m}$ memiliki keliling $2,20\text{ m} \approx 0,44\lambda$ (dekat resonansi). Bila medan magnet puncak $B_0 = 1,0\times 10^{-8}\text{ T}$ tegak lurus cincin ($A = 0,385\text{ m}^2$), GGL induksi puncak mencapai $\mathcal{E}_0 = \omega B_0 A = 1,45\text{ mV}$ sebelum penguatan faktor-$Q$ resonansi. Latihan: Jelaskan posisi orientasi cincin penerima yang tidak menghasilkan percikan sama sekali di bidang ekuator dipole vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penemuan efek fotolistrik oleh Hertz secara detail meski muncul secara tak sengaja saat ia menyelubungi celah percik dengan kaca.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 14.A dan menyiapkan analisis pengukuran gelombang berdiri pada Subbab 14.C. Sumber: [Hertz1888a] Hertz (1888).</p>
  <h4>Kesalahan umum</h4><p>Menganggap detektor cincin Hertz hanya bekerja lewat gelombang listrik langsung; pada orientasi tegak lurus sumbu dipole, percikan dipicu kuat oleh perubahan fluks magnetik $\partial B_\phi/\partial t$.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran gelombang berdiri dan laju rambat v = λf</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis eksperimen pantulan gelombang oleh lembaran seng besar yang memungkinkan Hertz mengukur jarak antar-simpul ($\lambda/2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan propagasi gelombang radio dari data jarak simpul dan mengonfirmasi kesesuaiannya dengan laju cahaya $c$.</p>
  <h4>Poin bahasan</h4><p>Superposisi gelombang datang dan gelombang pantul dari dinding logam membentuk gelombang berdiri dengan jarak antar-simpul $\Delta x = \lambda/2$; anomali fasa dekat sumber yang sempat membuat Hertz mengira laju rambat berbeda di dekat vs jauh osilator!</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi gelombang $v = \lambda f = 2(\Delta x)f$; pergeseran fasa dekat sumber dari Subbab 5.E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi hasil Hertz: perhatikan bahwa di jarak $r \lesssim \lambda$, pergeseran fasa rasional $\delta(kr)$ dari medan dekat (yang telah dihitung di Subbab 5.E) memperlebar jarak simpul pertama! Inilah yang secara brilian menjelaskan anomali historis Hertz pada tahun 1888.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika jarak antar-simpul jauh terukur $\Delta x = 2,80\text{ m}$, maka $\lambda = 5,60\text{ m}$. Dengan frekuensi terhitung $f \approx 53,5\text{ MHz}$, diperoleh $v = \lambda f = 2,996\times 10^8\text{ m s}^{-1}$ — sangat dekat dengan $c$. Latihan: Berdasarkan Subbab 5.E, jelaskan mengapa pengukuran jarak simpul pertama di dekat $kr \sim 1$ cenderung melebihkan estimasi $\lambda/2$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran historis Hertz memiliki ketidakpastian besar (hingga puluhan persen pada estimasi kapasitas/induktansi), tidak sebanding dengan standar metrologi modern.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung prediksi anomali fasa teoretis Subbab 5.E dengan sejarah eksperimen nyata. Sumber: [Hertz1888b] Hertz (1888).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa Hertz membuktikan $v = c$ hingga ketelitian desimal tinggi; pencapaian revolusionernya adalah menunjukkan orde magnitudo laju propagasi berhingga yang cocok dengan teori Maxwell.</p>
  </details>
  <details>
  <summary><h3>D. Uji refleksi, refraksi prisma aspal, dan polarisasi kawat grid</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan eksperimen optika radio gelombang 66 cm oleh Hertz yang menunjukkan kesatuan fisika antara gelombang radio dan cahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hukum Malus ($I = I_0\cos^2\psi$) pada kisi kawat sejajar yang menguji polarisasi linier dipole.</p>
  <h4>Poin bahasan</h4><p>Reflektor parabolik seng; refraksi melalui prisma aspal ($n \approx 1,69$); transmisi dan pemadaman melalui bingkai kawat tembaga sejajar (polarisator); bukti langsung transversalitas gelombang dipole.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut antara kawat kisi dan vektor medan listrik $\psi$; rasio intensitas tertransmisi $T(\psi) = \sin^2\psi$ (transmisi penuh saat kawat $\perp \mathbf{E}$, padam saat kawat $\parallel \mathbf{E}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan polarisasi grid: elektron bebas mudah bergerak sepanjang kawat paralel $\mathbf{E}$, sehingga memantulkan komponen $\mathbf{E}_\parallel$; sebaliknya komponen $\mathbf{E}_\perp$ tidak dapat menggerakkan arus sepanjang kawat sehingga lolos hampir utuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika kisi kawat berputar membentuk sudut $30^\circ$ terhadap arah polarisasi $\mathbf{E}$ dipole vertikal, komponen yang lolos adalah $E_0\sin 30^\circ = 0,5 E_0$, sehingga intensitas daya yang lolos turun menjadi $0,25 I_0$ ($-6,02\text{ dB}$). Latihan: Hitung sudut kritis refleksi total dalam prisma aspal dengan indeks bias $n = 1,69$ terhadap udara.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan hukum optika geometris dasar untuk memahami uji Hertz; tidak membahas desain lensa dielektrik RF modern.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian pembuktian eksperimental polarisasi Bab 9.A dan Bab 14. Sumber: [Hertz1888b] Hertz (1888).</p>
  <h4>Kesalahan umum</h4><p>Mengira gelombang radio akan lolos saat arah kawat kisi <em>sejajar</em> dengan medan listrik $\mathbf{E}$ (analogi celah mekanis); yang terjadi justru sebaliknya — kawat sejajar memantulkan gelombang!</p>
  </details>
  <details>
  <summary><h3>E. Dampak historis dan evolusi dari eksperimen Hertz menuju telekomunikasi</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri secara ringkas lompatan konseptual dari deteksi jarak ruangan laboratorium (Hertz) menuju komunikasi radio lintas benua tanpa membahas detail rekayasa komersial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi dan sensitivitas sistem percik awal dengan kebutuhan daya pancar modern.</p>
  <h4>Poin bahasan</h4><p>Konfirmasi teori medan Maxwell–Heaviside; transisi ke gelombang kontinu (CW); peran ketinggian antena dan frekuensi dalam menembus hambatan bumi; batas jangkauan garis pandang (<em>line-of-sight</em>) dipole ruang bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Friis dasar sebagai pembanding jangkauan: $\frac{P_r}{P_t} = G_t G_r \left(\frac{\lambda}{4\pi r}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur taksiran tautan ruang bebas sederhana: masukkan $G_t = G_r = 1,5$ (dua dipole pendek tanpa rugi), $\lambda$, dan jarak $r$ untuk melihat besarnya peluruhan daya $1/r^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dua dipole pendek ideal ($G = 1,5$) terpisah jarak $r = 10,0\text{ m}$ pada $f = 300\text{ MHz}$ ($\lambda = 0,999\text{ m}$): $\frac{P_r}{P_t} = (1,5)^2\left(\frac{0,999}{40\pi}\right)^2 = 1,42\times 10^{-4}$ ($-38,5\text{ dB}$). Latihan: Hitung daya terima jika pemancar memancarkan $P_t = 1,0\text{ W}$ pada jarak $r = 100\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail modulasi AM/FM, saluran propagasi ionosfer, atau protokol telekomunikasi nirkabel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 dan mengalihkan fokus kembali ke konsekuensi dinamika mekanis radiasi di Bab 15. Sumber: [Hertz1888b] Hertz (1888).</p>
  <h4>Kesalahan umum</h4><p>Mengira Hertz gagal menyadari manfaat komunikasi karena ketidakmampuan teknis; Hertz memusatkan risetnya pada pengujian fisika fundamental persamaan Maxwell.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Momentum Radiasi, Tekanan, dan Reaksi Radiasi pada Osilator Dipole</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas aspek mekanis radiasi elektromagnetik: kerapatan momentum $\mathbf{g} = \mathbf{S}/c^2$, pembuktian ketiadaan gaya tolak balik netto pada dipole tunggal, serta munculnya gaya redaman Abraham–Lorentz pada osilator teredam.</p>
  <details>
  <summary><h3>A. Kerapatan momentum dan simetri momentum radiasi dipole</h3></summary>
  <p><strong>Catatan:</strong> Menghitung momentum linier yang dibawa keluar oleh medan jauh dipole listrik dan membuktikan bahwa momentum netto totalnya nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan fluks energi positif ($\propto \sin^2\theta$) dari momentum vektor netto ($\oint \hat{\mathbf{r}}\sin^2\theta\,d\Omega = \mathbf{0}$).</p>
  <h4>Poin bahasan</h4><p>Kerapatan momentum elektromagnetik $\mathbf{g} = \frac{\mathbf{S}}{c^2}$ ($\text{kg m}^{-2}\text{ s}^{-1}$); laju kehilangan momentum $\frac{d\mathbf{P}_{\text{rad}}}{dt} = \oint \frac{\langle S_r\rangle}{c}\hat{\mathbf{r}}\,dA$; simetri inversi $\sin^2(\pi - \theta) = \sin^2\theta$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan radiasi pada permukaan penyerap sempurna tegak lurus arah pancar: $p_{\text{rad}} = \frac{\langle S_r\rangle}{c}$ ($\text{Pa}$); pada pemantul sempurna: $p_{\text{rad}} = \frac{2\langle S_r\rangle}{c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi simetri: karena $\hat{\mathbf{r}} = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$ dan bobot pola $\sin^2\theta$ genap terhadap $\theta = \pi/2$ serta bebas $\phi$, integral ketiga komponen Kartesius tepat bernilai nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada jarak $r = 1,0\text{ m}$ di ekuator sebuah dipole yang memancarkan $P = 100\text{ W}$, $\langle S_r\rangle = \frac{1,5\times 100}{4\pi} = 11,94\text{ W m}^{-2}$. Tekanan radiasi pada pelat penyerap sempurna kecil adalah $p_{\text{rad}} = \frac{11,94}{2,998\times 10^8} = 3,98\times 10^{-8}\text{ Pa}$. Latihan: Jelaskan secara simetri apakah superposisi sumber Huygens E1+M1 (Bab 11.C) menghasilkan gaya dorong balik (recoil) netto yang tak nol.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas momentum linier; momentum sudut radiasi dipole (terkait polarisasi melingkar $s_3$) tidak diuraikan penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fluks energi Bab 7 ke gaya mekanis dan reaksi radiasi pada Subbab 15.B. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena radiasi membawa momentum, semua pemancar radio mengalami gaya dorong balik; dipole tunggal berosilasi simetris tidak memiliki gaya dorong netto.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan gaya reaksi radiasi Abraham–Lorentz dari kekekalan energi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspresi gaya redaman radiasi $\mathbf{F}_{\text{rad}} = \frac{\mu_0 q^2}{6\pi c}\dot{\mathbf{a}}$ untuk gerak periodik dengan menyamakan kerja rata-rata terhadap daya Larmor negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi satuan SI dan tanda minus fisis yang memperlambat osilasi.</p>
  <h4>Poin bahasan</h4><p>Syarat neraca energi selama satu periode $\int_{t_1}^{t_2} \mathbf{F}_{\text{rad}}\cdot\mathbf{v}\,dt = -\int_{t_1}^{t_2} \frac{\mu_0 q^2}{6\pi c}\mathbf{a}\cdot\mathbf{a}\,dt$; integrasi parsial menghasilkan $\mathbf{F}_{\text{rad}} = m\tau\dot{\mathbf{a}}$ dengan waktu karakteristik $\tau = \frac{\mu_0 q^2}{6\pi mc}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu Abraham–Lorentz untuk elektron: $\tau_e = \frac{\mu_0 e^2}{6\pi m_e c} = \frac{2}{3}\frac{r_e}{c} \approx 6,266\times 10^{-24}\text{ s}$ (dengan radius klasik elektron $r_e \approx 2,818\times 10^{-15}\text{ m}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur integrasi parsial: tulis $\mathbf{a}\cdot\mathbf{a} = \frac{d}{dt}(\mathbf{v}\cdot\mathbf{a}) - \mathbf{v}\cdot\dot{\mathbf{a}}$. Suku batas $\left[\mathbf{v}\cdot\mathbf{a}\right]_{t_1}^{t_2}$ tepat lenyap untuk gerak periodik atau gerak yang diawali dan diakhiri dengan $a=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk osilator harmonik elektron $x(t) = x_0\cos(\omega t)$, $\dot{a} = -\omega^2 v$, sehingga $\mathbf{F}_{\text{rad}} = -m_e\tau_e\omega^2\mathbf{v}$, yang bekerja persis seperti gaya gesek viskos linier! Pada cahaya tampak $\omega = 3,5\times 10^{15}\text{ rad s}^{-1}$, $\tau_e\omega = 2,19\times 10^{-8} \ll 1$. Latihan: Verifikasi satuan SI dari $\frac{\mu_0 q^2}{6\pi mc}$ adalah tepat detik ($\text{s}$).</p>
  <h4>Batas Cakupan</h4><p>Penurunan melalui integral parsial bersifat efektif untuk gerak periodik/terbatas; paradoks solusi <em>runaway</em> hanya dijelaskan batasnya pada Subbab 15.D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan daya Larmor Bab 8.C untuk membangun dinamika osilator teredam pada Subbab 15.C. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengira gaya reaksi radiasi sebanding dengan kecepatan $-b\mathbf{v}$ untuk <em>semua</em> jenis gerak; rumus umumnya sebanding dengan turunan percepatan (<em>jerk</em>) $\dot{\mathbf{a}}$, dan baru mereduksi ke $-m\tau\omega^2\mathbf{v}$ pada gerak harmonik.</p>
  </details>
  <details>
  <summary><h3>C. Osilator harmonik dipole teredam dan lebar garis spektral alami</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan gerak osilator Lorentz yang memasukkan gaya redaman radiasi untuk memperoleh laju peluruhan energi $\Gamma$ dan profil garis Lorentzian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lebar garis alami $\Delta\lambda$ yang ternyata hampir konstan di seluruh spektrum optik!</p>
  <h4>Poin bahasan</h4><p>Persamaan gerak $\ddot{x} + \gamma\dot{x} + \omega_0^2 x = 0$ dengan koefisien redaman radiasi $\gamma = \tau_e\omega_0^2$ (untuk $\gamma \ll \omega_0$); peluruhan energi $E(t) = E_0 e^{-\gamma t}$; transformasi Fourier menghasilkan profil spektral Lorentzian $I(\omega) \propto \frac{1}{(\omega-\omega_0)^2 + (\gamma/2)^2}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar penuh setengah maksimum (FWHM) frekuensi sudut $\Delta\omega = \gamma = \tau_e\omega_0^2$; lebar garis panjang gelombang klasik $\Delta\lambda = \frac{\lambda^2}{2\pi c}\gamma = 2\pi c\tau_e = \frac{4\pi}{3}r_e \approx 1,180\times 10^{-14}\text{ m} = 1,18\times 10^{-4}\text{ Å}$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi <em>quality factor</em> osilator: hitung $Q = \omega_0/\gamma = 1/(\tau_e\omega_0)$. Untuk osilator atomik optik, $Q \sim 10^7\text{–}10^8$ sehingga garis emisi sangat tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk elektron berosilasi pada panjang gelombang $\lambda_0 = 500\text{ nm}$ ($\omega_0 = 3,767\times 10^{15}\text{ rad s}^{-1}$), laju peluruhan $\gamma = (6,266\times 10^{-24})(3,767\times 10^{15})^2 = 8,89\times 10^7\text{ s}^{-1}$, sehingga waktu hidup energi $\tau_{\text{life}} = 1/\gamma = 11,2\text{ ns}$ (sangat cocok dengan orde waktu hidup keadaan tereksitasi atom nyata!). Latihan: Hitung faktor kualitas $Q$ dan lebar garis $\Delta\omega/\omega_0$ pada $\lambda_0 = 500\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pelebaran alami klasik (<em>natural linewidth</em>); pelebaran Doppler termal dan tumbukan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan model respons osilator terpaksa untuk hamburan Rayleigh pada Bab 16. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa lebar garis alami dalam satuan panjang gelombang $\Delta\lambda$ bergantung kuat pada warna cahaya; dalam model klasik elektron, $\Delta\lambda = \frac{4\pi}{3}r_e$ bersifat <em>universal</em> dan independen dari $\lambda_0$!</p>
  </details>
  <details>
  <summary><h3>D. Paradoks solusi runaway, prapercepatan, dan batas elektrodinamika klasik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara jujur keterbatasan persamaan Abraham–Lorentz ketika diterapkan pada skala waktu seorde $\tau_e \approx 6,27\times 10^{-24}\text{ s}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mengapa elektrodinamika klasik berhenti berlaku sebelum skala radius klasik elektron dan memunculkan koreksi Landau–Lifshitz.</p>
  <h4>Poin bahasan</h4><p>Solusi tak fisis $a(t) = a_0 e^{t/\tau}$ pada gaya luar nol; solusi integral non-kausal (<em>preacceleration</em> selama $\sim \tau_e$ sebelum gaya bekerja); pendekatan orde-terendah Landau–Lifshitz (mengganti $\dot{\mathbf{a}}$ dengan $\dot{\mathbf{F}}_{\text{ext}}/m$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu batas klasik $\tau_e \approx 6,27\times 10^{-24}\text{ s}$; perbandingan terhadap skala waktu kuantum Compton $\hbar/(m_e c^2) \approx 1,29\times 10^{-21}\text{ s} \approx \frac{3}{2\alpha}\tau_e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik aman: selalu uji syarat $\tau_e \omega \ll 1$ (atau $\tau_e |\dot{a}| \ll |a|$). Bila terpenuhi, persamaan Landau–Lifshitz menghilangkan seluruh solusi <em>runaway</em> dan memberikan dinamika klasik yang stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk medan laser terkuat saat ini dengan panjang gelombang $\lambda = 800\text{ nm}$ ($\omega = 2,35\times 10^{15}\text{ rad s}^{-1}$), rasio $\tau_e\omega = 1,47\times 10^{-8} \ll 1$, sehingga aproksimasi Landau–Lifshitz sangat akurat. Latihan: Tentukan frekuensi foton $\hbar\omega$ saat $\tau_e\omega = 1$ dan bandingkan dengan energi diam elektron $0,511\text{ MeV}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan versi relativistik Lorentz–Abraham–Dirac (LAD) secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan fisika osilator internal sebelum masuk ke aplikasi hamburan cahaya di Bab 16. Sumber: [LandauLifshitz1980] Landau & Lifshitz (1980).</p>
  <h4>Kesalahan umum</h4><p>Menganggap paradoks <em>runaway</em> membuktikan teori Maxwell salah; masalahnya muncul dari asumsi muatan titik klasik berenergi diri takhingga sebelum efek kuantum (QED) mengambil alih di skala Compton.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi radiasi dan momentum pada pendinginan atau kontrol partikel kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan secara singkat bagaimana gaya hamburan cahaya oleh dipole terinduksi dapat memindahkan momentum ke atom atau partikel nano.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung orde besar gaya radiasi yang dihasilkan oleh hamburan dipole harmonik.</p>
  <h4>Poin bahasan</h4><p>Gaya rata-rata $\langle\mathbf{F}\rangle = \frac{P_{\text{scat}}}{c}\hat{\mathbf{k}}_{\text{inc}}$ untuk hamburan simetris depan-belakang; keseimbangan antara gaya hamburan (proporsional bagian imajiner polarisabilitas) dan gaya gradien dipole (proporsional bagian riil).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan penampang hamburan $\sigma$ dengan gaya: $\langle F\rangle = \frac{\sigma\langle S_{\text{inc}}\rangle}{c}$ ($\text{N}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung cepat: kalikan intensitas cahaya $\langle S_{\text{inc}}\rangle$ dengan penampang hamburan $\sigma$ lalu bagi dengan $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Partikel dielektrik kecil dengan penampang hamburan $\sigma = 1,0\times 10^{-16}\text{ m}^2$ terkena berkas laser berintensitas $1,0\times 10^6\text{ W m}^{-2}$. Gaya hamburan rata-ratanya $F = \frac{10^{-10}}{2,998\times 10^8} = 3,34\times 10^{-19}\text{ N}$ — sangat kecil namun signifikan bagi partikel bermassa femtogram! Latihan: Hitung percepatan yang dialami partikel bermassa $1,0\times 10^{-18}\text{ kg}$ akibat gaya tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail eksperimen <em>optical tweezers</em> atau pendinginan Doppler kuantum tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju bab khusus hamburan Rayleigh (Bab 16). Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena radiasi dipole tidak mempunyai momentum netto, partikel yang menghamburkan gelombang tidak menerima dorongan; dorongan netto muncul karena momentum <em>gelombang datang</em> searah $+\hat{\mathbf{k}}$ diserap lalu dipancarkan ulang secara simetris!</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Hamburan Rayleigh sebagai Radiasi Dipole Terinduksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan langsung seluruh rumus daya, pola $\sin^2\theta$, dan polarisasi dipole listrik pada partikel berukuran jauh lebih kecil dari panjang gelombang cahaya ($a \ll \lambda$) yang terpolarisasi oleh gelombang bidang datang.</p>
  <details>
  <summary><h3>A. Polarisabilitas molekul dan momen dipole terinduksi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan momen dipole $\tilde{\mathbf{p}} = \alpha\tilde{\mathbf{E}}_{\text{inc}}$ untuk bola dielektrik kecil dan model osilator elektron terikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan polarisabilitas $\alpha$ dalam permitivitas relatif $\varepsilon_r$ atau frekuensi resonansi $\omega_0$.</p>
  <h4>Poin bahasan</h4><p>Model bola dielektrik homogen berjari-jari $a \ll \lambda$: $\alpha = 4\pi\varepsilon_0 a^3\frac{\varepsilon_r - 1}{\varepsilon_r + 2}$; model osilator Lorentz: $\alpha(\omega) = \frac{q^2/m}{\omega_0^2 - \omega^2 - i\gamma\omega}$; hubungan Clausius–Mossotti.</p>
  <h4>Definisi &amp; notasi</h4><p>Polarisabilitas SI $\alpha$ ($\text{C m}^2\text{ V}^{-1}$ atau $\text{F m}^2$); konstanta indeks bias gas tipis $n - 1 \approx \frac{N\alpha}{2\varepsilon_0}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemeriksaan rezim Rayleigh: pastikan parameter ukuran $ka = 2\pi a/\lambda \ll 1$ (umumnya $ka \le 0,1$). Jika $ka \sim 1$, radiasi tidak lagi didominasi dipole tunggal dan diperlukan teori Mie.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk molekul udara pada STP ($n - 1 \approx 2,77\times 10^{-4}$, rapat molekul $N = 2,69\times 10^{25}\text{ m}^{-3}$), polarisabilitas rata-ratanya $\alpha \approx \frac{2\varepsilon_0(n-1)}{N} = 1,82\times 10^{-40}\text{ C m}^2\text{ V}^{-1}$. Latihan: Hitung polarisabilitas tetesan air nano berjari-jari $a = 10\text{ nm}$ dengan indeks bias $n = 1,33$ ($\varepsilon_r = 1,77$).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid pada batas $a \ll \lambda$ (tanpa hamburan Mie dan tanpa efek penyerapan resonansi kuat di dalam partikel).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan besaran $p_0 = \alpha E_0$ untuk dimasukkan ke rumus daya dipole Bab 8.A pada Subbab 16.B. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Mencampur definisi polarisabilitas satuan cgs ($\alpha_{\text{cgs}} = a^3\frac{\varepsilon_r-1}{\varepsilon_r+2}$, dimensi volume) dengan SI yang memiliki faktor $4\pi\varepsilon_0$.</p>
  </details>
  <details>
  <summary><h3>B. Penampang hamburan Rayleigh dan hukum λ⁻⁴</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penampang hamburan total $\sigma_R = \frac{P_{\text{scat}}}{\langle S_{\text{inc}}\rangle}$ langsung dari formula daya dipole listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa cahaya biru dihamburkan jauh lebih kuat daripada cahaya merah oleh atmosfer bumi.</p>
  <h4>Poin bahasan</h4><p>Substitusi $p_0 = \alpha E_0$ ke $P_{E1} = \frac{p_0^2\omega^4}{12\pi\varepsilon_0 c^3}$ dan pembagian oleh $\langle S_{\text{inc}}\rangle = \frac{1}{2}\varepsilon_0 c E_0^2$; diperoleh $\sigma_R(\omega) = \frac{k^4 |\alpha|^2}{6\pi\varepsilon_0^2}$; batas elektron bebas menghasilkan penampang Thomson $\sigma_T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penampang hamburan bola dielektrik kecil: $\sigma_R = \frac{8\pi}{3} k^4 a^6 \left(\frac{\varepsilon_r - 1}{\varepsilon_r + 2}\right)^2$ ($\text{m}^2$); penampang Thomson $\sigma_T = \frac{8\pi}{3} r_e^2 = 6,652\times 10^{-29}\text{ m}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan rasio warna: pada $\alpha$ kira-kira konstan di daerah tampak, rasio hamburan dua panjang gelombang adalah $\sigma_R(\lambda_1)/\sigma_R(\lambda_2) = (\lambda_2/\lambda_1)^4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan hamburan cahaya biru ($\lambda_1 = 450\text{ nm}$) terhadap cahaya merah ($\lambda_2 = 650\text{ nm}$): $(650/450)^4 = (1,444)^4 = 4,35$ kali lebih kuat! Pada violet ($400\text{ nm}$) vs merah ($700\text{ nm}$), rasionya $(700/400)^4 = 9,38$. Latihan: Hitung $\sigma_R$ molekul udara ($\alpha = 1,82\times 10^{-40}\text{ C m}^2\text{ V}^{-1}$) pada $\lambda = 500\text{ nm}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk partikel isotropik kecil jauh dari pita absorpsi; ketergantungan dispersi $\alpha(\omega)$ menjadi penting di dekat ultraviolet.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan hukum $\omega^4$ Bab 8.B pada fenomena optik alami terbesar di atmosfer. Sumber: [Rayleigh1899] Rayleigh (1899).</p>
  <h4>Kesalahan umum</h4><p>Mengira penampang hamburan $\sigma_R$ sama dengan luas penampang geometris $\pi a^2$; pada batas $ka \ll 1$, $\sigma_R$ berbanding lurus dengan $a^6/\lambda^4$, jauh lebih kecil daripada $\pi a^2$.</p>
  </details>
  <details>
  <summary><h3>C. Polarisasi parsial langit biru dan sudut Brewster hamburan 90°</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pola $\sin^2\theta$ dua dipole ortogonal inkoheren untuk memprediksi polarisasi linier penuh pada cahaya tak terpolarisasi yang dihamburkan tegak lurus ($90^\circ$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi fase $(1 + \cos^2\Theta)$ dan derajat polarisasi linear $\Pi(\Theta)$ sebagai fungsi sudut hamburan $\Theta$.</p>
  <h4>Poin bahasan</h4><p>Cahaya matahari tak terpolarisasi diuraikan menjadi komponen sejajar bidang hamburan ($\propto \cos^2\Theta$) dan tegak lurus bidang hamburan ($\propto 1$); intensitas total $\propto \frac{1}{2}(1 + \cos^2\Theta)$; derajat polarisasi $\Pi(\Theta) = \frac{1 - \cos^2\Theta}{1 + \cos^2\Theta}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut hamburan $\Theta$ antara arah berkas datang dan arah pandang; $\Pi(\Theta) = \frac{\sin^2\Theta}{1 + \cos^2\Theta}$; maksimum $\Pi(90^\circ) = 1$ (100% terpolarisasi linier).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur prediksi navigasi langit: arahkan mata $90^\circ$ dari posisi matahari; semua komponen dipole yang sejajar garis pandang tidak dapat memancarkan radiasi ke mata, sehingga hanya polarisasi tegak lurus bidang matahari–pengamat–titik langit yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada $\Theta = 90^\circ$, $\Pi = 1,00$ (secara ideal; di atmosfer nyata turun menjadi $\sim 0,6\text{–}0,8$ akibat hamburan berganda dan anisotropi molekul). Pada $\Theta = 45^\circ$, $\Pi = \frac{0,5}{1,5} = 0,333$ ($33,3\%$). Latihan: Buktikan bahwa integral fungsi fase ternormalisasi $\frac{3}{16\pi}(1+\cos^2\Theta)$ ke seluruh bola bernilai tepat $1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan faktor depolarisasi akibat anisotropi tensor polarisabilitas molekul $\text{N}_2/\text{O}_2$ maupun koreksi hamburan berganda.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung struktur polarisasi Bab 9 dengan pengamatan atmosfer sehari-hari. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa polarisasi cahaya langit maksimum di posisi berlawanan arah matahari ($\Theta = 180^\circ$); pada $\Theta = 0^\circ$ maupun $180^\circ$, cahaya hamburan tetap tak terpolarisasi ($\Pi = 0$).</p>
  </details>
  <details>
  <summary><h3>D. Koefisien atenuasi atmosferik dan warna merah senja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang atenuasi optik $\ell_{\text{ext}} = 1/(N\sigma_R)$ dan memakai hukum Beer–Lambert untuk menjelaskan pergeseran spektrum matahari saat terbenam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jarak tempuh atmosferik dengan kehilangan fraksi cahaya biru dibandingkan merah.</p>
  <h4>Poin bahasan</h4><p>Koefisien ekstingsi Rayleigh $\alpha_{\text{ext}}(\lambda) = N\sigma_R(\lambda) = \frac{8\pi^3}{3N\lambda^4}(n^2-1)^2$; transmisi $T(\lambda) = e^{-\alpha_{\text{ext}}(\lambda) L}$; perbedaan tebal optik zenit vs cakrawala.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang atenuasi $\ell_{\text{ext}} = 1/\alpha_{\text{ext}}$ ($\text{m}$); kedalaman optik $\tau(\lambda) = \alpha_{\text{ext}}(\lambda) L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan senja: (1) hitung $\sigma_R$ pada $\lambda = 450\text{ nm}$ dan $\lambda = 650\text{ nm}$; (2) kalikan rapat molekul efektif $N$ dan panjang lintasan ekuivalen $L$ ($L_{\text{zenit}} \approx 8,4\text{ km}$, $L_{\text{hor}} \approx 30\text{–}38\times L_{\text{zenit}}$); (3) hitung $e^{-\tau}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di permukaan laut pada $\lambda = 500\text{ nm}$ ($\sigma_R \approx 5,59\times 10^{-31}\text{ m}^2$ dari $\alpha = 1,82\times 10^{-40}\text{ C m}^2\text{ V}^{-1}$ pada Subbab 16.A, $N = 2,69\times 10^{25}\text{ m}^{-3}$), $\alpha_{\text{ext}} \approx 1,50\times 10^{-5}\text{ m}^{-1}$, sehingga jarak pandang atenuasi murni Rayleigh adalah $\ell_{\text{ext}} \approx 66,5\text{ km}$. Pada lintasan vertikal ekuivalen $8,4\text{ km}$, $\tau_{500} \approx 0,126$ ($T \approx 88\%$). Latihan: Bandingkan transmisi cahaya $450\text{ nm}$ vs $650\text{ nm}$ saat matahari tepat di cakrawala ($L_{\text{hor}} \approx 150\text{ km}$ udara ekuivalen).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan aerosol, debu, uap air, dan absorpsi ozon pita Chappuis yang juga berkontribusi pada warna langit nyata.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 16.B–16.C dengan verifikasi kuantitatif skala atmosferik. Sumber: [Rayleigh1899] Rayleigh (1899).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa mengapa langit tidak tampak ungu (violet) disebabkan oleh kegagalan hukum $\lambda^{-4}$; penyebab sebenarnya adalah kombinasi spektrum matahari lebih lemah di violet dan sensitivitas mata manusia jauh lebih rendah di violet dibanding biru.</p>
  </details>
  <details>
  <summary><h3>E. Batas transisi dari hamburan Rayleigh menuju hamburan Thomson dan Mie</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi hamburan dipole terinduksi terhadap dua batas ekstrem: frekuensi sangat tinggi di atas resonansi atom (Thomson) dan partikel berukuran sebanding panjang gelombang (Mie).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi domain validitas rumus $\lambda^{-4}$ secara tegas.</p>
  <h4>Poin bahasan</h4><p>Tiga rezim berdasarkan $ka$ dan $\omega/\omega_0$: (1) Rayleigh ($ka \ll 1, \omega \ll \omega_0$, $\sigma \propto \omega^4$); (2) Thomson ($\omega \gg \omega_0$, elektron bebas, $\sigma_T$ konstan); (3) Mie ($ka \gtrsim 1$, interferensi multipol tinggi, ketergantungan $\lambda$ melemah sehingga awan tampak putih).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio parameter ukuran $x = ka = 2\pi a/\lambda$; penampang Thomson $\sigma_T = 6,652\times 10^{-29}\text{ m}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur klasifikasi: ukur ukuran partikel $a$ dan panjang gelombang $\lambda$. Hitung $ka$: bila $ka \le 0,1$ gunakan Rayleigh; bila $ka \gtrsim 0,5$ diperlukan ekspansi multipol/Mie.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tetesan kabut awan berukuran khas $a = 10\text{ }\mu\text{m}$ pada cahaya tampak $\lambda = 500\text{ nm}$ memiliki $ka = 126 \gg 1$ (rezim Mie/optika geometris, menghamburkan semua warna sama kuat sehingga tampak putih). Latihan: Tentukan ukuran maksimum partikel debu agar masih berada dalam batas Rayleigh ($ka \le 0,1$) untuk gelombang mikro radar cuaca $\lambda = 10\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi bola Bessel/Riccati pada solusi lengkap Mie.</p>
  <h4>Keterkaitan</h4><p>Menutup aplikasi fisika hamburan Bab 16 dan membuka bahasan eksperimen pengukuran medan Bab 17. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum $\lambda^{-4}$ pada tetesan air awan atau kabut sehingga salah memprediksi awan berwarna biru pekat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengukuran Medan Radiasi, Kalibrasi, dan Batas Aproksimasi Dipole</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori dipole ke praktik eksperimen laboratorium fisika: bagaimana memverifikasi pola $\sin^2\theta$, menghindari kesalahan pengukuran akibat zona medan dekat, memetakan sensitivitas probe, serta memantau ketidakpastian.</p>
  <details>
  <summary><h3>A. Syarat jarak ruang ukur dan kesalahan kontaminasi medan dekat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara kuantitatif galat amplitudo dan fasa apabila pengukuran pola radiasi dipole dilakukan terlalu dekat dengan sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan jarak minimum ruang uji untuk batas galat amplitudo $\le 1\%$ atau $\le 5\%$.</p>
  <h4>Poin bahasan</h4><p>Perbandingan rasio amplitudo eksak $|\tilde{E}_\theta(kr)|/|\tilde{E}_{\theta,\text{far}}(kr)| = \sqrt{1 - x^{-2} + x^{-4}}$ dengan $x = kr$ ; pengaruh kebocoran komponen radial $\tilde{E}_r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif komponen tangensial terhadap medan jauh: $\delta_E(x) = \left|\sqrt{1 - x^{-2} + x^{-4}} - 1\right|$; rasio amplitudo kontaminasi radial $|E_r|/|E_\theta| \propto x^{-1}\cot\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan jarak uji: selesaikan $\delta_E(x) \le \epsilon$ dan $|E_r|/|E_\theta| \le \epsilon$ untuk $x = kr$. Gunakan nilai $x$ terbesar lalu konversi ke $r = x\lambda/(2\pi)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk $x = kr = 5$ ($r = 0,796\lambda$), $\sqrt{1 - 0,04 + 0,0016} = 0,9806$ (galat amplitudo $E_\theta$ sekitar $1,94\%$), sedangkan pada $\theta = 45^\circ$ rasio $|E_r|/|E_\theta| \approx 2/5 = 40\%$! Pada $x = 20$ ($r = 3,18\lambda$), $|E_r|/|E_\theta|$ turun menjadi $10\%$. Latihan: Tentukan jarak minimum dalam $\lambda$ agar komponen radial $|E_r|$ tidak melebihi $5\%$ dari $|E_\theta|$ pada $\theta = 45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail konstruksi penyerap piramida <em>anechoic chamber</em> RF industri.</p>
  <h4>Keterkaitan</h4><p>Menggunakan ekspresi eksak Bab 4.D untuk mengaudit kualitas data eksperimen. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa karena amplitudo $E_\theta$ sudah akurat pada $kr = 5$, seluruh gelombang sudah berbentuk gelombang bidang; komponen radial $E_r$ masih besar dan meluruh lebih lambat ($1/kr$).</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran pola sin²θ menggunakan probe dipole kecil dan goniometer</h3></summary>
  <p><strong>Catatan:</strong> Merancang prosedur eksperimen pengukuran pola bidang $E$ dan bidang $H$ dengan memutar sumber terhadap probe tetap di ruang bebas gangguan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kurva kalibrasi sudut, memeriksa simetri kiri–kanan, dan mengukur kedalaman <em>null</em> di $\theta = 0$.</p>
  <h4>Poin bahasan</h4><p>Pemisahan gangguan pantulan dinding/lantai; ketidakpastian sudut goniometer $\Delta\theta$; pengaruh kabel umpan logam yang sejajar vektor $\mathbf{E}$ (pemicu arus <em>common-mode</em> yang merusak <em>null</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman <em>null</em> terukur $N_{\text{dB}} = 10\log_{10}(U(0)/U(\pi/2))$ ($\text{dB}$); ketidakpastian gabungan $u_c(U)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi data: (1) rekam daya setiap $\Delta\theta = 5^\circ$ selama putaran penuh $360^\circ$; (2) bandingkan simetri $U(\theta)$ vs $U(180^\circ-\theta)$; (3) periksa kedalaman <em>null</em> (target $\le -20\text{ dB}$ untuk setup laboratorium baik); (4) cocokkan model $A\sin^2(\theta - \theta_0) + B$ lewat regresi kuadrat terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Di sudut dekat sumbu $\theta = 5^\circ$, nilai teoretisnya $\sin^2 5^\circ = 0,00760$ ($-21,2\text{ dB}$). Jika ada kesalahan sudut pemasangan goniometer $\Delta\theta = \pm 2^\circ$, maka pada $\theta = 7^\circ$ daya naik menjadi $-18,3\text{ dB}$ (perubahan hampir $3\text{ dB}$!). Latihan: Hitung sensitivitas perubahan daya $\Delta U/U$ terhadap kesalahan sudut $\Delta\theta = 1^\circ$ di $\theta = 15^\circ$ dan di $\theta = 90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teknik kompensasi ruangan <em>time-gating</em> VNA tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menguji prediksi kuantitatif Bab 6.A–6.B secara langsung di laboratorium. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Merentangkan kabel koaksial pengukur sejajar sumbu dipole listrik; kabel tersebut bertindak sebagai radiator parasitik yang mengisi penuh <em>null</em> pada $\theta = 0^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Membedakan probe medan listrik (E-probe) dan probe medan magnetik (H-probe)</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan prinsip dipole kecil listrik dan dipole magnetik sebagai sensor diagnostik medan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih probe yang tepat sesuai impedansi gelombang zona pengukuran (E-probe untuk E1 dekat, H-probe untuk M1 dekat).</p>
  <h4>Poin bahasan</h4><p>E-probe (monopole/dipole pendek) peka terhadap proyeksi $\mathbf{E}$; H-probe (loop kecil berperisai) peka terhadap fluks $\mathbf{B}$ tegak lurus loop; penggunaan perisai koaksial untuk menolak <em>common-mode</em> listrik pada H-probe.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor antena probe $AF = |\tilde{E}|/|\tilde{V}_{\text{out}}|$ ($\text{m}^{-1}$); satuan dB: $AF_{\text{dB}} = 20\log_{10}(AF)$ ($\text{dB m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik polarisasi dekat sumber: putar H-probe sebesar $90^\circ$ di titik yang sama; bila pembacaan turun $> 15\text{ dB}$, medan magnetik bersifat terarah kuat dan tegangan output tidak didominasi kopling kapasitif E-field parasitik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika probe dipole memiliki faktor antena $AF = 20\text{ dB m}^{-1}$ ($10\text{ m}^{-1}$) dan tegangan keluaran terukur pada penerima adalah $V_{\text{out}} = 2,0\text{ mV}$, maka kuat medan listrik datang adalah $E = AF \times V_{\text{out}} = 20\text{ mV m}^{-1}$. Latihan: Turunkan hubungan antara $AF$ dipole pendek dan panjang efektif $h_{\text{eff}}$ pada beban terpadan $50\text{ }\Omega$ (dalam batas ideal).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas fisika dasar kedua jenis probe; kalibrasi laboratorium terakreditasi (ISO/IEC 17025) di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara langsung prinsip penerimaan E1 (Bab 13.E) dan M1 (Bab 10.A) ke instrumentasi eksperimen. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan loop kawat polos tanpa perisai untuk mengukur medan magnetik dekat dipole listrik berimpedansi tinggi; pembacaannya akan terkontaminasi oleh kopling kapasitif medan listrik.</p>
  </details>
  <details>
  <summary><h3>D. Analisis galat dan batas validitas model dipole titik</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi sumber penyimpangan sistematis antara model dipole ideal dengan benda fisik nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat anggaran ketidakpastian (<em>error budget</em>) sederhana untuk besaran $d/\lambda$, $kr$, pantulan lingkungan, dan rugi konduktor.</p>
  <h4>Poin bahasan</h4><p>Empat sumber galat utama: (1) ukuran sumber terhingga ($kd$ tidak nol -> kontribusi E2/M1); (2) jarak ukur terbatas ($kr$ tidak $\infty$); (3) objek sekitar/lantai (interferensi multipath); (4) ketidaksamaan profil arus terhadap model Hertz.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat propagasi daya kuadratik: $\frac{\delta P}{P} \approx 2\frac{\delta I_0}{I_0} + 2\frac{\delta d}{d} + 2\frac{\delta f}{f}$ (pada arus tetap).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit validitas model: hitung suku koreksi orde $(kd)^2/24$ untuk efek panjang terhingga dan $1/(kr)^2$ untuk efek jarak terbatas. Pilih suku terbesar sebagai batas akurasi teoretis sebelum melakukan eksperimen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bila $d/\lambda = 0,08$ ($kd = 0,503$), koreksi orde $(kd)^2/24$ bernilai sekitar $1,05\%$. Jika arus $I_0$ diukur dengan ketidakpastian $2\%$, panjang $d$ sebesar $1\%$, dan frekuensi $0,1\%$, maka ketidakpastian daya radiasi relatif adalah $\sqrt{(4)^2 + (2)^2 + (0,2)^2} \approx 4,5\%$. Latihan: Tentukan besaran ukur mana yang paling kritis untuk diturunkan ketidakpastiannya jika ingin mencapai akurasi daya $< 2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan metode simulasi elektromagnetik numerik penuh (FDTD/FEM) untuk menyelesaikan geometri tak beraturan.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan peninjauan menyeluruh dan sintesis akhir pada Bab 18. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Mengutip hasil hitungan model dipole ideal sampai enam angka penting padahal asumsi $d/\lambda = 0,1$ sendiri sudah membawa penyimpangan persen.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi batas medan jauh pada polarisasi dan rasio impedansi lokal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist uji eksperimental untuk memastikan lokasi pengamatan benar-benar memenuhi kriteria medan jauh secara simultan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga indikator independen: peluruhan $1/r$, konvergensi $|\tilde{E}|/|\tilde{H}| \to 376,7\text{ }\Omega$, dan transversalitas $\tilde{E}_r \to 0$.</p>
  <h4>Poin bahasan</h4><p>Uji lereng log-log $\ln|\tilde{E}|$ vs $\ln r$ harus bernilai $-1,00 \pm 0,05$; uji rasio $|E_\theta|/|H_\phi|$ mendekati $377\text{ }\Omega$; uji stabilitas rasio aksial terhadap perubahan jarak $r$.</p>
  <h4>Definisi &amp; notasi</h4><p>Lereng kurva amplitudo: $m = \frac{\Delta \ln|E|}{\Delta \ln r} = -1$ (medan jauh) vs $m = -3$ (medan dekat E1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji multi-jarak: ukur $|E|$ pada minimal tiga titik yang terpisah kelipatan dua ($r, 2r, 4r$). Pada medan jauh sejati, setiap penggandaan jarak harus menurunkan kuat medan tepat $6,02\text{ dB}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bila kuat medan turun dari $100\text{ mV m}^{-1}$ di $r = 1,0\text{ m}$ menjadi $25\text{ mV m}^{-1}$ di $r = 2,0\text{ m}$ (turun $12,0\text{ dB}$ per oktaf), maka lerengnya $m = -2$ (zona induksi), bukan medan jauh! Bila di $r = 10\text{ m}$ menjadi $5,0\text{ mV m}^{-1}$ dan di $r = 20\text{ m}$ menjadi $2,5\text{ mV m}^{-1}$ (turun $6,02\text{ dB}$), barulah konfirmasi medan jauh kuat. Latihan: Tentukan berapa dB penurunan kuat medan jika jarak dinaikkan dari $r$ ke $10r$ di zona medan dekat elektrostatis ($1/r^3$).</p>
  <h4>Batas Cakupan</h4><p>Uji berlaku di ruang bebas ideal tanpa refleksi tanah yang dapat memunculkan pola interferensi dua-berkas ($1/r^2$ pada jarak sangat jauh di atas tanah datar).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian eksperimen dan metrologi Bab 17 sebelum sintesis akhir di Bab 18. Sumber: [IEEE145] IEEE (1993).</p>
  <h4>Kesalahan umum</h4><p>Hanya menggunakan satu kriteria jarak $r = 2D^2/\lambda$ tanpa memverifikasi penurunan $6\text{ dB}$ per penggandaan jarak di lokasi uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Sintesis Arsitektur Radiasi Dipole dan Jembatan menuju Radiasi Multipol serta Antena Praktis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum keterhubungan seluruh delapan pilar buku ke dalam satu kerangka utuh, menampilkan peta transisi menuju radiasi multipol orde tinggi, serta menegaskan batas serah terima topik ke buku-buku lanjutan di Cabang Elektromagnetisme.</p>
  <details>
  <summary><h3>A. Matriks sintesis E1 versus M1 dan delapan pilar radiasi dipole</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh persamaan kunci dipole listrik dan magnetik dalam satu tabel pemetaan komprehensif yang bebas ambiguitas satuan maupun tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit konsistensi konvensi $e^{-i\omega t}$, CODATA 2022, dan relasi lintas-bab dari Bab 1 hingga Bab 17.</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi delapan pilar: model sumber, potensial terlambat, medan lengkap, batas zona $kr$, pola $\sin^2\theta$ & $D_0=1,5$, vektor Poynting, daya Larmor & impedansi radiasi, polarisasi & eksperimen.</p>
  <h4>Definisi &amp; notasi</h4><p>Referensi cepat: $P_{E1} = \frac{\mu_0 p_0^2\omega^4}{12\pi c}$; $P_{M1} = \frac{\mu_0 m_0^2\omega^4}{12\pi c^3}$; $R_{\text{rad,Hertz}} = 80\pi^2(d/\lambda)^2$; $R_{\text{rad,pendek}} = 20\pi^2(d/\lambda)^2$; $R_{\text{rad,loop}} = 320\pi^4(A/\lambda^2)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit satu-halaman: sebelum memakai rumus mana pun dari buku ini pada masalah baru, periksa berurutan: (1) $d \ll \lambda$? (2) $v \ll c$? (3) konvensi arus puncak vs RMS? (4) vakum tanpa medium dispersif? (5) profil arus seragam vs segitiga?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk masalah uji terpadu dipole Hertz $d = 0,04\text{ m}$, $I_0 = 1,0\text{ A}$, $f = 150\text{ MHz}$ ($\lambda = 1,999\text{ m}$, $d/\lambda = 0,0200$), seluruh jalur rumus memberi konsistensi sama: $R_{\text{rad}} = 0,316\text{ }\Omega$, $P_{\text{rad}} = 0,158\text{ W}$, $U_{\max} = 0,0189\text{ W sr}^{-1}$, dan $E_{\text{far}}(100\text{ m}, 90^\circ) = 0,0377\text{ V m}^{-1}$. Latihan: Verifikasi keempat angka tersebut dari rumus $p_0 = I_0 d/\omega$ dan periksa kesesuaiannya hingga tiga angka penting.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai sintesis penutup tanpa membuka topik teoretis baru yang belum dibahas pada Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh alur Bab 1–17 dalam satu rujukan terintegrasi. Sumber: [Griffiths2023] Griffiths (2023).</p>
  <h4>Kesalahan umum</h4><p>Mengambil satu rumus dari tabel ringkasan tanpa memeriksa kolom asumsi validitas di sebelahnya.</p>
  </details>
  <details>
  <summary><h3>B. Transisi dari dipole kecil menuju radiasi kuadrupol listrik dan multipol bola</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana ekspansi orde berikutnya dalam $kd$ memunculkan pola radiasi berlobus lebih banyak (seperti kuadrupol $\sin^2\theta\cos^2\theta$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan peta jalan matematis menuju harmonik bola vektor dan ekspansi multipol penuh.</p>
  <h4>Poin bahasan</h4><p>Orde berikutnya dari Bab 3.C: tensor kuadrupol listrik $Q_{ij}$; daya radiasi $P_{E2} \propto \omega^6 \sum |\dddot{Q}_{ij}|^2$; aplikasi analog pada radiasi gelombang gravitasi (di mana monopol dan dipole dilarang oleh kekekalan massa dan momentum!).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala frekuensi E2: $P_{E2} \propto \omega^6 Q_0^2$ (bandingkan E1 $\propto \omega^4 p_0^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur seleksi radiasi gravitasi vs elektromagnetik: pada elektromagnetisme ada dua tanda muatan ($\pm$) sehingga dipole listrik E1 hidup; pada gravitasi hanya ada massa positif sehingga dipole massa lenyap oleh kekekalan momentum linier, menyisakan kuadrupol massa sebagai orde terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bila $kd = 0,2$, maka penekanan orde kuadrupol terhadap dipole kira-kira $(kd)^2 = 0,04$, dan bila frekuensi dinaikkan dua kali lipat pada $Q_0$ tetap, $P_{E2}$ naik $2^6 = 64$ kali! Latihan: Tunjukkan bahwa sistem dua benda bermassa sama mengorbit lingkaran berlawanan fasa hanya memiliki radiasi orde kuadrupol.</p>
  <h4>Batas Cakupan</h4><p>Hanya merupakan jembatan konseptual ke buku lanjutan; derivasi penuh multipol bola Jackson Bab 9 berada di luar cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Mengembalikan pembaca ke hierarki ekspansi Bab 3.C–3.D pada tingkat perspektif utuh. Sumber: [Jackson1998] Jackson (1998).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan rumus kuadrupol listrik dengan formula dipole listrik yang sekadar dikalikan faktor $(kd)^2$ tanpa memperhitungkan perubahan pola sudut dan paritas.</p>
  </details>
  <details>
  <summary><h3>C. Transisi ke rumpun Gelombang Elektromagnetik dan Radiasi serta antena praktis (Buku 35)</h3></summary>
  <p><strong>Catatan:</strong> Merinci batas serah terima materi dari Buku 06 ke buku-buku lain di dalam Cabang 02 Elektromagnetisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca memilih buku lanjutan berdasarkan tujuan belajar: teoretis lanjutan vs rekayasa perangkat.</p>
  <h4>Poin bahasan</h4><p>Peta arah lanjut: (1) perambatan gelombang umum, refleksi Fresnel, pandu gelombang, dan difraksi → rumpun Gelombang Elektromagnetik dan Radiasi; (2) desain dipole $\lambda/2$, monopole, array, Yagi-Uda, <em>matching network</em>, dan <em>patch antenna</em> → Buku 35; (3) elektrodinamika kovarian dan radiasi sinkrotron relativistik → buku lanjutan relativitas elektrodinamika.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi seri: Buku 06 sebagai fondasi radiasi sumber titik paling sederhana dalam kurikulum elektrodinamika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur belajar yang disarankan: kuasai E1/M1 nonrelativistik di Buku 06 → lanjutkan ke perambatan gelombang dalam medium/pandu gelombang atau langsung ke teknik antena praktis (Buku 35) sesuai kebutuhan riset atau rekayasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk merancang antena pemancar Wi-Fi $2,40\text{ GHz}$ ($\lambda = 12,5\text{ cm}$), pembaca membawa konsep $R_{\text{rad}}$, $D_0$, $e_{\text{rad}}$, dan $\text{PLF}$ dari Buku 06 lalu mempelajari geometri <em>half-wave</em>, <em>microstrip patch</em>, dan <em>matching</em> $50\text{ }\Omega$ di Buku 35. Latihan: Susun tiga pertanyaan lanjutan dari proyek nyata Anda dan arahkan masing-masing ke buku tujuan yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat daftar isi rinci buku tetangga yang belum dipublikasikan.</p>
  <h4>Keterkaitan</h4><p>Menjaga kohesi batas cakupan seri dari Bab 1.E hingga penutup buku. Sumber: [Zangwill2013] Zangwill (2013).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa menuntaskan teori dipole Hertz sudah cukup untuk langsung membangun sistem antena komersial multi-band tanpa memahami <em>impedance matching</em> dan efek lingkungan.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus integratif: anggaran radiasi pemancar kecil multi-parameter</h3></summary>
  <p><strong>Catatan:</strong> Memandu penyelesaian satu persoalan komprehensif yang menggabungkan panjang efektif, rugi ohmik, ketidakcocokan impedansi, polarisasi, dan zona medan jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat daya terukur di detektor jauh dari spesifikasi sumber masukan.</p>
  <h4>Poin bahasan</h4><p>Rantai konversi lengkap: $P_{\text{gen}} \xrightarrow{e_r} P_{\text{in}} \xrightarrow{e_{\text{rad}}} P_{\text{rad}} \xrightarrow{D(\theta)/(4\pi r^2)} \langle S_r\rangle \xrightarrow{A_e(\theta)\cdot\text{PLF}} P_{\text{rec}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi sistem total $e_{\text{sys}} = e_r \cdot e_{\text{rad}} \cdot \text{PLF}$ (tak berdimensi); daya terima $P_{\text{rec}} = P_{\text{gen}} e_r e_{\text{rad}} D_0\sin^2\theta \frac{\lambda^2}{16\pi^2 r^2} D_r \sin^2\theta_r \cdot \text{PLF}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyelesaian berurutan 6 langkah: (1) uji $d/\lambda \ll 1$ dan $kr \gg 1$; (2) hitung $R_{\text{rad}}$ dari $h_{\text{eff}}$; (3) hitung $R_{\text{loss}}$ efek kulit dan $e_{\text{rad}}$; (4) hitung $|\Gamma|^2$ dan $e_r$; (5) hitung $\langle S_r\rangle$ di sudut $\theta$; (6) kalikan $A_e$ dan $\text{PLF}$ penerima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pemancar $f = 50,0\text{ MHz}$ ($\lambda = 5,996\text{ m}$), $P_{\text{gen}} = 10,0\text{ W}$, dipole pendek $d = 0,40\text{ m}$ ($h_{\text{eff}} = 0,20\text{ m}$, $d/\lambda = 0,0667$): $R_{\text{rad}} = 0,878\text{ }\Omega$ (dari $h_{\text{eff}}/\lambda = 0,03336$). Ambil $R_{\text{loss}} = 0,123\text{ }\Omega$ ($e_{\text{rad}} = 0,877$), terpadan sempurna ($e_r = 1$). Maka $P_{\text{rad}} = 8,77\text{ W}$. Di $r = 500\text{ m}$, $\theta = 90^\circ$ ($kr = 524 \gg 1$): $\langle S_r\rangle = \frac{1,5\times 8,77}{4\pi(500)^2} = 4,19\times 10^{-6}\text{ W m}^{-2}$. Jika diterima dipole ideal miring $30^\circ$ ($\text{PLF}=0,75$), $P_{\text{rec}} = 4,19\times 10^{-6}\times 4,29\times 0,75 = 13,5\text{ }\mu\text{W}$. Latihan: Hitung ulang $P_{\text{rec}}$ apabila pemancar memiliki reaktansi tak terpadan $X = 100\text{ }\Omega$ terhadap sumber $Z_0 = 50\text{ }\Omega$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan propagasi ruang bebas tanpa pantulan tanah atau penghalang.</p>
  <h4>Keterkaitan</h4><p>Menjadi evaluasi penutup yang mengikat Bab 5, 6, 9, 12, 13, dan 17 sekaligus. Sumber: [Balanis2016] Balanis (2016).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah uji syarat $kr \gg 1$ atau mencampur arus puncak dengan daya RMS saat menghitung anggaran tautan.</p>
  </details>
  <details>
  <summary><h3>E. Pertanyaan terbuka, frontier optika nano, dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Mengulas secara ringkas bagaimana konsep klasik radiasi dipole tetap relevan di riset modern: nano-antena plasmonik, emisi spontan terpurcell (<em>Purcell effect</em>), dan sumber foton tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesinambungan langsung antara dipole Hertz klasik dan elektrodinamika kavitas kuantum modern.</p>
  <h4>Poin bahasan</h4><p>Percepatan laju emisi spontan dipole di dalam kavitas resonan atau dekat nanopartikel logam (faktor Purcell $F_P = \frac{3}{4\pi^2}\left(\frac{\lambda}{n}\right)^3\frac{Q}{V}$); keterkaitan dengan laju peluruhan klasik $\gamma$ (Bab 15.C) dan impedansi radiasi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Purcell $F_P$ (tak berdimensi); mode volume kavitas $V$ ($\text{m}^3$); faktor kualitas kavitas $Q$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemahaman kualitatif: bandingkan kepadatan keadaan optik lokal (LDOS) di dalam kavitas terhadap ruang bebas — prinsipnya persis sama dengan bagaimana bidang PEC dekat dipole (Bab 11.E) mengubah daya radiasi total.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk kavitas fotonik bervolume mode $V = 0,10(\lambda/n)^3$ dan faktor kualitas $Q = 100$, faktor Purcell idealnya $F_P \approx \frac{3}{4\pi^2}\times 1.000 = 76,0$, mempercepat laju radiasi dipole hampir dua orde magnitudo. Latihan: Cari satu makalah riset mutakhir tentang nano-antena optik dan identifikasi apakah mekanisme utamanya bertumpu pada dipole listrik E1 atau dipole magnetik M1.</p>
  <h4>Batas Cakupan</h4><p>Hanya merupakan pengayaan penutup; formalisme QED kavitas dan plasmonika permukaan berada di luar cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan perjalanan intelektual dari muatan statis (Bab 1) hingga batas fisika modern. Sumber: [PurcellMorin2013] Purcell & Morin (2013).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa radiasi dipole klasik sudah usang setelah munculnya mekanika kuantum; hampir seluruh intuisi pola sudut, polarisasi, hukum skala, dan modifikasi lingkungan tetap terbawa utuh ke QED.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ol>
<li><strong>[Hertz1887]</strong> H. R. Hertz (1887). <em>Ueber sehr schnelle electrische Schwingungen</em>. Annalen der Physik, 267(7), 421–448. DOI: https://doi.org/10.1002/andp.18872670707</li>
<li><strong>[Hertz1888a]</strong> H. R. Hertz (1888). <em>Ueber die Einwirkung einer geradlinigen electrischen Schwingung auf eine benachbarte Strombahn</em>. Annalen der Physik, 270(5), 155–170. DOI: https://doi.org/10.1002/andp.18882700510</li>
<li><strong>[Hertz1888b]</strong> H. R. Hertz (1888). <em>Ueber die Ausbreitungsgeschwindigkeit der electrodynamischen Wirkungen</em>. Annalen der Physik, 270(7), 551–569. DOI: https://doi.org/10.1002/andp.18882700708</li>
<li><strong>[Poynting1884]</strong> J. H. Poynting (1884). <em>On the transfer of energy in the electromagnetic field</em>. Philosophical Transactions of the Royal Society of London, 175, 343–361. DOI: https://doi.org/10.1098/rstl.1884.0016</li>
<li><strong>[Larmor1897]</strong> J. Larmor (1897). <em>On the theory of the magnetic influence on spectra; and on the radiation from moving ions</em>. Philosophical Magazine, Series 5, 44(271), 503–512. DOI: https://doi.org/10.1080/14786449708621095</li>
<li><strong>[Rayleigh1899]</strong> Lord Rayleigh (1899). <em>On the transmission of light through an atmosphere containing small particles in suspension, and on the origin of the blue of the sky</em>. Philosophical Magazine, Series 5, 47(287), 375–384. DOI: https://doi.org/10.1080/14786449908621276</li>
<li><strong>[IEEE145]</strong> IEEE (1993). <em>IEEE Standard Definitions of Terms for Antennas</em>. IEEE Std 145-1993 (revisi IEEE Std 145-1983).</li>
<li><strong>[Jackson1998]</strong> J. D. Jackson (1998). <em>Classical Electrodynamics</em>, Edisi ke-3. John Wiley &amp; Sons. ISBN: 978-0-471-30932-1.</li>
<li><strong>[LandauLifshitz1980]</strong> L. D. Landau &amp; E. M. Lifshitz (1980). <em>The Classical Theory of Fields</em> (Course of Theoretical Physics, Vol. 2), Edisi ke-4. Butterworth-Heinemann. ISBN: 978-0-7506-2768-9.</li>
<li><strong>[PurcellMorin2013]</strong> E. M. Purcell &amp; D. J. Morin (2013). <em>Electricity and Magnetism</em>, Edisi ke-3. Cambridge University Press. ISBN: 978-1-107-01402-2.</li>
<li><strong>[Zangwill2013]</strong> A. Zangwill (2013). <em>Modern Electrodynamics</em>. Cambridge University Press. ISBN: 978-0-521-89697-9.</li>
<li><strong>[Balanis2016]</strong> C. A. Balanis (2016). <em>Antenna Theory: Analysis and Design</em>, Edisi ke-4. John Wiley &amp; Sons.</li>
<li><strong>[Griffiths2023]</strong> D. J. Griffiths (2023). <em>Introduction to Electrodynamics</em>, Edisi ke-5. Cambridge University Press. ISBN: 978-1-009-39775-9. DOI: https://doi.org/10.1017/9781009397735</li>
<li><strong>[NIST2024]</strong> NIST (2024). <em>CODATA Recommended Values of the Fundamental Physical Constants: 2022</em>. NIST SP 961. URL: https://physics.nist.gov/cuu/pdf/wall_2022.pdf</li>
</ol>
