<h1>Aplikasi: Membengkokkan Cahaya dan Gravitational Lensing</h1>

<h2>Daftar Bab Buku 51</h2>

<p><strong>Batas Cakupan:</strong> Defleksi cahaya bintang oleh gravitasi (ekspedisi Eddington 1919, VLBI, Cassini, dan Gaia); persamaan lensa tipis, radius Einstein, kaustik, dan magnifikasi; tiga rezim <em>gravitational lensing</em> (<em>strong</em>, <em>weak</em>, dan <em>microlensing</em>); pemodelan massa lensa (SIS, SIE, NFW) serta pemetaan materi gelap di gugus galaksi; <em>time-delay cosmography</em> (TDCOSMO dan SN Refsdal); serta studi kasus observasional nyata (Abell 2218, Bullet Cluster, dan JWST SMACS 0723). TIDAK membahas teknologi observasi dan desain instrumen secara mendalam (milik Buku 09 dan Buku 16 pada cabang Astrofisika, Kosmologi, dan Relativitas), serta TIDAK membahas penurunan penuh teori Relativitas Umum maupun persamaan medan Einstein (milik Buku 50).</p>

<details>
<summary><h2>Bab 1: Peta Pembengkokan Cahaya dalam Gravitasi dan Kedudukan Buku</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan konsep dasar pembelokan lintasan foton akibat kelengkungan ruang-waktu, membedakan tiga rezim lensa gravitasi (strong, weak, dan microlensing), serta menetapkan batas cakupan terhadap buku teori Relativitas Umum penuh (Buku 50) dan buku instrumentasi astronomi (Buku 09 dan 16).</p>

  <details>
  <summary><h3>A. Dari sinar cahaya lurus menuju geodesik nol ruang-waktu</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perubahan paradigma dari optika geometris ruang datar ke perambatan foton sepanjang geodesik nol di sekitar distribusi massa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tafsir defleksi Newtonian korpuskular dan tafsir kelengkungan ruang-waktu Relativitas Umum pada tingkat konseptual serta menyebutkan parameter kunci yang menentukan besarnya pembengkokan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan lintasan foton di ruang Euclidean versus ruang-waktu melengkung sekitar massa $M$</li>
    <li>Perbedaan fisik antara pembiasan medium optik dan pembelokan gravitasi yang akromatik</li>
    <li>Pengenalan besaran parameter impak $\xi$ (atau $b$) dan sudut defleksi total $\hat{\alpha}$</li>
    <li>Kedudukan historis tulisan Soldner (1801) dan Einstein (1915, 1936)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geodesik nol ($ds^2 = 0$): lintasan terpendek/ekstremum bagi sinyal tak bermassa dalam ruang-waktu; sudut defleksi total ($\hat{\alpha}$, rad atau detik busur): sudut antara asimtot masuk dan asimtot keluar sinar cahaya; parameter impak ($b$ atau $\xi$, m): jarak terdekat proyeksi sinar tak terganggu ke pusat massa; sifat akromatik: sudut belok gravitasi tidak bergantung pada panjang gelombang $\lambda$ foton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada limit medan lemah ($GM/(c^2 b) \ll 1$), sudut defleksi massa titik Newtonian adalah $\hat{\alpha}_{\text{Newt}} = \frac{2GM}{c^2 b}$, sedangkan Relativitas Umum memberi faktor dua kali lipat: $\hat{\alpha}_{\text{GR}} = \frac{4GM}{c^2 b}$. Prosedur pemeriksaan awal: (1) pastikan kondisi medan lemah $R_s / b \ll 1$ dengan $R_s = 2GM/c^2$; (2) konversi $b$ dan $M$ ke satuan SI; (3) hitung $\hat{\alpha}$ dalam radian lalu konversi ke detik busur melalui faktor $206\,264{,}8\,\text{arcsec/rad}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk sinar yang menyerempet permukaan Matahari ($M_\odot = 1{,}9885\times 10^{30}\,\text{kg}$, $R_\odot = 6{,}957\times 10^8\,\text{m}$), rasio $R_s/R_\odot = 2{,}953\times 10^3 / 6{,}957\times 10^8 \approx 4{,}245\times 10^{-6} \ll 1$, sehingga aproksimasi medan lemah sangat akurat. Defleksi GR menghasilkan $\hat{\alpha}_{\text{GR}} = 2 \times 4{,}245\times 10^{-6}\,\text{rad} = 8{,}490\times 10^{-6}\,\text{rad} \approx 1{,}751\,\text{arcsec}$. Latihan: Hitung sudut defleksi GR untuk sinar yang melintasi tepi planet Jupiter ($M_J = 1{,}898\times 10^{27}\,\text{kg}$, $R_J = 7{,}149\times 10^7\,\text{m}$) dan nyatakan dalam milidetik busur (mas).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan medan Einstein maupun penyelesaian metrik Schwarzschild secara penuh (cakupan Buku 50). Tidak membahas pembiasan korona plasma Matahari atau desain teleskop secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat: fisika optika geometris dan gravitasi Newtonian dasar. Menjadi fondasi bagi perbandingan eksperimen Eddington (Bab 2) dan persamaan lensa tipis (Bab 4). Sumber: [Dyson1920] Dyson, Eddington, &amp; Davidson (1920); [Einstein1936] Einstein (1936); [Longair2015] Longair (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pembengkokan cahaya terjadi karena cahaya memiliki massa diam sehingga ditarik oleh gaya Newton biasa, atau menganggap lensa gravitasi bersifat dispersif seperti prisma kaca.</p>

  </details>

  <details>
  <summary><h3>B. Taksonomi tiga rezim lensa gravitasi: strong, weak, dan microlensing</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan fenomena pelensaan berdasarkan skala angular citra relatif terhadap resolusi teleskop dan sifat distorsi geometris.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kriteria operasional strong lensing, weak lensing, dan microlensing serta memilih rezim yang tepat untuk objek astrofisika tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria strong lensing: pembentukan citra ganda, busur raksasa, dan cincin Einstein dengan konvergensi $\kappa \gtrsim 1$</li>
    <li>Kriteria weak lensing: distorsi eliptisitas statistik kecil ($\kappa, |\gamma| \ll 1$) pada populasi galaksi latar</li>
    <li>Kriteria microlensing: separasi citra skala mikrodetik hingga milidetik busur yang tak teresolusi, terdeteksi melalui variasi kecerahan temporal</li>
    <li>Skala massa lensa tipikal: bintang/planet ($\sim 10^{-6}$–$10^2\,M_\odot$), galaksi ($\sim 10^{11}$–$10^{12}\,M_\odot$), dan gugus galaksi ($\sim 10^{14}$–$10^{15}\,M_\odot$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvergensi ($\kappa$, tak berdimensi): rapat massa permukaan ternormalisasi $\Sigma/\Sigma_{\text{cr}}$; shear ($\gamma$, tak berdimensi): distorsi anisotropik yang meregangkan citra sumber; radius Einstein ($\theta_E$, rad/arcsec/mas): skala angular karakteristik cincin sempurna; skala waktu Einstein ($t_E$, hari): waktu lintas sumber sejauh satu radius Einstein.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasi operasional dilakukan melalui tiga langkah: (1) estimasi $\theta_E$ dari massa lensa $M$ dan jarak sudut $D_d, D_s, D_{ds}$; (2) bandingkan $\theta_E$ dengan resolusi angular instrumen $\theta_{\text{res}}$ (jika $\theta_E \ll \theta_{\text{res}}$ maka masuk rezim mikrolensa); (3) periksa apakah posisi sumber $\beta$ berada di dalam kaustik atau jauh di luar daerah kritis untuk memisahkan strong dari weak lensing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah bintang lensa $1\,M_\odot$ di $D_d = 4\,\text{kpc}$ dengan sumber di bulge Galaksi ($D_s = 8\,\text{kpc}$, $D_{ds} = 4\,\text{kpc}$) memiliki $\theta_E = \sqrt{\frac{4GM}{c^2}\frac{D_{ds}}{D_d D_s}} \approx 1{,}01\,\text{mas}$, jauh di bawah resolusi optik darat ($\sim 1\,\text{arcsec}$), sehingga termasuk mikrolensa. Sebaliknya, gugus galaksi bermassa $10^{14}\,M_\odot$ di $z_d = 0{,}2$ dapat menghasilkan busur puluhan detik busur (strong lensing). Latihan: Tentukan rezim lensing untuk galaksi eliptis $M = 10^{11}\,M_\odot$ pada $D_d = D_{ds} = 0{,}5 D_s = 1\,\text{Gpc}$ terhadap citra beresolusi $0{,}1\,\text{arcsec}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan rinci mekanika masing-masing rezim diserahkan ke Bab 10 (strong), Bab 11–12 (weak), dan Bab 13–14 (microlensing).</p>

  <h4>Keterkaitan</h4>
  <p>Berangkat dari Bab 1.A mengenai defleksi akromatik. Memetakan navigasi pembaca ke seluruh bab inti buku ini. Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan microlensing dengan weak lensing hanya karena keduanya tidak menampilkan busur raksasa.</p>

  </details>

  <details>
  <summary><h3>C. Sifat akromatik dan implikasi observasional multi-panjang gelombang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa lensa gravitasi tidak memisahkan warna cahaya dan bagaimana sifat ini dipakai untuk memverifikasi keaslian kandidat lensa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji verifikasi keaslian pasangan citra lensa dengan membandingkan spektrum dan rasio fluks lintas pita panjang gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti teoritis independensi sudut defleksi terhadap frekuensi foton $\nu$ dalam geodesik nol</li>
    <li>Perbandingan citra lensa gravitasi dengan refraksi atmosfer/plasma korona yang bergantung pada $\lambda^2$</li>
    <li>Pengecualian praktis: pemadaman debu (<em>dust extinction</em>) dan mikrolensa diferensial pada kuasar</li>
    <li>Kasus historis kembar kuasar Q0957+561 sebagai tonggak verifikasi spektral</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio fluks ($F_A/F_B$, tak berdimensi): perbandingan kecerahan dua citra; <em>extinction</em> diferensial ($\Delta A_\lambda$, mag): penyerapan debu antar-bintang yang berbeda pada jalur sinar A dan B; indeks spektral ($\alpha$, tak berdimensi): kemiringan kontinum $F_\nu \propto \nu^\alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji akromatisitas: (1) ukur pergeseran merah ($z$) dari garis emisi tiap kandidat citra (harus identik dalam toleransi ketidakpastian spektroskopi); (2) bandingkan rasio fluks $F_A/F_B$ pada minimal dua pita (mis. optik dan radio); (3) periksa selisih indeks warna terhadap model debu galaksi lensa bila rasio fluks optik menyimpang dari radio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika dua citra kuasar kembar memiliki pergeseran merah $z_A = 1{,}413 \pm 0{,}001$ dan $z_B = 1{,}413 \pm 0{,}001$ serta rasio fluks radio $F_A/F_B = 1{,}30 \pm 0{,}05$, namun pada pita B optik terukur $1{,}05 \pm 0{,}05$, selisih magnitudo akibat debu/mikrolensa adalah $\Delta m = -2{,}5\log_{10}(1{,}05/1{,}30) \approx +0{,}23\,\text{mag}$. Latihan: Hitung selisih magnitudo jika rasio optik turun menjadi $0{,}85$ sementara rasio radio tetap $1{,}30$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengurangan citra atau desain spektrograf secara teknis (Buku 09 dan 16).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 8 (identifikasi cincin/salib Einstein) dan Bab 15 (pengukuran delay waktu kuasar). Sumber: [Walsh1979] Walsh et al. (1979); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak kandidat lensa gravitasi hanya karena warna kedua citra sedikit berbeda tanpa memeriksa penyerapan debu galaksi lensa atau variabilitas tertunda.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan mendasar lensa gravitasi dan lensa optik konvensional</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan hukum pembiasan lensa kaca dengan profil sudut defleksi $1/b$ pada lensa gravitasi massa titik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa lensa gravitasi tidak memiliki satu titik fokus tunggal melainkan menghasilkan garis fokus serta banyak aberasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Snellius pada lensa tipis kaca ($\hat{\alpha} \propto b$) versus lensa gravitasi massa titik ($\hat{\alpha} \propto 1/b$)</li>
    <li>Konsep garis fokus memanjang pada lensa gravitasi versus titik fokus tunggal pada lensa ideal</li>
    <li>Perbandingan profil defleksi konstan ($\hat{\alpha} = \text{konstan}$) pada <em>singular isothermal sphere</em> (SIS)</li>
    <li>Implikasi pada distorsi tangensial dan radial citra galaksi latar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang fokus ($f$, m): jarak fokus ideal lensa optik di mana sinar paralel bertemu; aberasi sferis: penyimpangan fokus akibat jarak impak berbeda; garis fokus (<em>focal line</em>): sumbu optik tempat sinar dari berbagai radius $b$ memotong pada jarak berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah komparatif: (1) tuliskan sudut belok lensa optik konvergen $\hat{\alpha}_{\text{opt}}(b) = b/f$; (2) bandingkan dengan $\hat{\alpha}_{\text{GR}}(b) = 4GM/(c^2 b)$; (3) hitung jarak potong sinar di sumbu optik $z_f(b) = b / \hat{\alpha}(b)$, yaitu konstan $f$ untuk lensa optik tetapi $c^2 b^2/(4GM)$ untuk lensa gravitasi titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk Matahari sebagai lensa gravitasi titik, sinar dengan parameter impak $b = R_\odot$ bertemu di sumbu optik pada jarak $z_f = R_\odot / \hat{\alpha}_{\text{GR}} = 6{,}957\times 10^8 / 8{,}490\times 10^{-6} \approx 8{,}19\times 10^{13}\,\text{m} \approx 548\,\text{AU}$. Sinar di $b = 2R_\odot$ fokus pada $4 \times 548 = 2192\,\text{AU}$. Latihan: Tentukan jarak fokus minimum (dalam AU) untuk planet Jupiter jika $b = R_J$.</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep misi Solar Gravitational Lens dibahas secara singkat sebagai implikasi geometris, bukan desain wahana antariksa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan matematis menuju persamaan lensa tipis pada Bab 4 dan profil massa SIS/SIE pada Bab 9. Sumber: [Einstein1936] Einstein (1936); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar diagram sinar lensa gravitasi seolah-olah semua sinar paralel dari galaksi latar berkumpul pada satu titik fokus tunggal seperti lup kaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan buku dan peta navigasi terhadap buku tetangga</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan batas kompetitif Blueprint Buku 51 agar bebas tumpang tindih dengan buku teori GR penuh dan buku instrumentasi astronomi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan pertanyaan fisika ke bab yang relevan dalam Buku 51 dan mengenali topik yang dirujuk ke buku tetangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi Buku 51 sebagai buku aplikasi observasional dan analitik pembengkokan cahaya</li>
    <li>Topik yang tidak dibahas mendalam: derivasi tensor penuh persamaan Einstein (Buku 50) dan perangkat keras observatorium/CCD/interferometer (Buku 09, 16)</li>
    <li>Alur baca dari uji klasik tata surya (Bab 2–3), formalisme lensa tipis (Bab 4–9), tiga rezim aplikasi (Bab 10–14), kosmologi waktu-tunda (Bab 15), hingga studi kasus gugus (Bab 16–18)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan inti: aplikasi pembengkokan cahaya, <em>strong/weak/microlensing</em>, pemetaan materi gelap gugus, dan kosmografi; <em>scope boundary</em>: batasan eksplisit antar-judul dalam rumpun Astrofisika, Kosmologi, dan Relativitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi cakupan saat menyusun bab: (1) periksa apakah rumus membutuhkan turunan koneksi Christoffel penuh (jika ya, kutip hasil dari Buku 50 dan fokus pada konsekuensi observasionalnya); (2) periksa apakah uraian membahas spesifikasi optik cermin atau elektronik detektor (jika ya, batasi pada parameter resolusi efektif $\theta_{\text{res}}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (evaluasi batas): Dalam analisis Abell 2218 (Bab 16), kita memakai posisi busur terukur (dalam detik busur) dan pergeseran merah ($z_d = 0{,}1756$, $z_s = 0{,}702$–$2{,}515$) untuk menghitung massa terkurung $3{,}8\times 10^{14}\,M_\odot$ pada radius $100''$, tanpa merancang filter ACS/HST. Latihan: Klasifikasikan lima topik riset lensing (mis. PSF modeling CCD, metrik Kerr eksak, kurva Paczyński, konvergensi Bullet Cluster, desain antena VLBI) ke kategori Buku 51 atau Buku Tetangga.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus murni pada pemetaan ruang lingkup dan struktur navigasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontrak struktural seluruh Bab 2 sampai Bab 18. Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan ulang penurunan tensor Riemann atau spesifikasi teknis cermin primer JWST secara bertele-tele di dalam buku aplikasi lensing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Defleksi Cahaya oleh Matahari: dari Prediksi Newtonian hingga Eddington 1919</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara kuantitatif perhitungan Soldner (1801), prediksi Relativitas Umum Einstein (1915), desain serta analisis hasil ekspedisi gerhana total Matahari 29 Mei 1919 di Sobral dan Príncipe (Dyson, Eddington, &amp; Davidson 1920), beserta evaluasi statistik kesalahan sistematis.</p>

  <details>
  <summary><h3>A. Aproksimasi Newtonian Soldner (1801) dan faktor dua Einstein (1915)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan prediksi defleksi korpuskular Newtonian dengan hasil Relativitas Umum yang menggabungkan prinsip ekuivalensi dan kelengkungan ruang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan besar sudut defleksi Newtonian dengan impuls gravitasi dan menjelaskan asal fisik faktor 2 dalam prediksi Relativitas Umum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi korpuskel cahaya berkecepatan $c$ dalam potensial gravitasi Newtonian $-GM/r$</li>
    <li>Integrasi percepatan transversal sepanjang lintasan lurus untuk memperoleh $2GM/(c^2 b)$</li>
    <li>Sumbangan setara: separuh dari efek temporal (ekuivalensi Einstein 1911) dan separuh dari kelengkungan spasial (GR 1915)</li>
    <li>Pengenalan parameter PPN $\gamma$ melalui rumus $\hat{\alpha} = \frac{1+\gamma}{2}\frac{4GM}{c^2 b}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter PPN ($\gamma$, tak berdimensi): mengukur besar kelengkungan ruang per satuan massa ($\gamma = 0$ untuk Newtonian, $\gamma = 1$ untuk GR); komponen kecepatan transversal ($\Delta v_\perp$, m/s): perubahan kecepatan tegak lurus lintasan akibat gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Derivasi ringkas impuls Newtonian: (1) sepanjang lintasan $x \in (-\infty, \infty)$ pada jarak impak $b$, percepatan tegak lurus adalah $a_\perp = -\frac{GM b}{(x^2 + b^2)^{3/2}}$; (2) integrasikan terhadap $dt = dx/c$: $\Delta v_\perp = -\frac{GMb}{c} \int_{-\infty}^{\infty} \frac{dx}{(x^2+b^2)^{3/2}} = -\frac{2GM}{cb}$; (3) bagi dengan $c$ sehingga $\hat{\alpha}_{\text{Newt}} = |\Delta v_\perp|/c = \frac{2GM}{c^2 b}$. Dalam GR dengan $\gamma = 1$, defleksi menjadi $\frac{4GM}{c^2 b}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk $b = 1{,}00\,R_\odot$, nilai $\hat{\alpha}_{\text{Newt}} = 0{,}875\,\text{arcsec}$, sedangkan $\hat{\alpha}_{\text{GR}} = 1{,}751\,\text{arcsec}$. Pada kasus umum $b = n R_\odot$, defleksi GR adalah $\hat{\alpha}(n) = 1{,}751/n\,\text{arcsec}$. Latihan: Hitung selisih sudut antara prediksi Newtonian dan GR untuk bintang pada jarak sudut $2{,}5\,R_\odot$ dari pusat Matahari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan komponen metrik $g_{rr}$ dari persamaan medan Einstein (Buku 50).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan historis dan kuantitatif bagi evaluasi data gerhana 1919 di Bab 2.B–2.D. Sumber: [Longair2015] Longair (2015); [Dyson1920] Dyson, Eddington, &amp; Davidson (1920); [Will2014] Will (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prediksi Einstein tahun 1911 sudah menghasilkan 1,75 detik busur, padahal angka tahun 1911 masih 0,875 detik busur karena belum memasukkan kelengkungan spasial.</p>

  </details>

  <details>
  <summary><h3>B. Rancangan ekspedisi gerhana total 29 Mei 1919 di Sobral dan Príncipe</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa alasan dipilihnya gerhana Mei 1919 (medan gugus Hyades), instrumen di dua stasiun terpisah, dan kebutuhan pelat perbandingan malam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rancangan eksperimen diferensial pelat gerhana versus pelat pembanding serta tantangan logistik pengamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan gerhana 29 Mei 1919: Matahari melintasi gugus Hyades yang kaya bintang terang dekat piringan</li>
    <li>Konfigurasi dua stasiun: Sobral (Brasil; astrograf 13 inci dan teleskop 4 inci) dan Príncipe (Afrika Barat; astrograf 13 inci)</li>
    <li>Penggunaan pelat perbandingan malam (<em>comparison plates</em>) untuk mengukur posisi bintang tanpa gangguan Matahari</li>
    <li>Metode reduksi skala pelat ($\Delta s/s$) dan pergeseran rotasi/translasi melalui transformasi linear enam konstanta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala pelat ($s$, arcsec/mm): faktor konversi posisi bintang pada pelat fotografi ke koordinat langit; transformasi astrometrik linear: $\Delta x = a x + b y + c + \alpha_x$, yang memisahkan perubahan skala optik dari defleksi gravitasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur astrometri diferensial: (1) ukur koordinat $(x, y)$ bintang di pelat gerhana dan pelat pembanding; (2) modelkan perubahan suhu cermin koelostat sebagai pergeseran skala linear $a x$; (3) pisahkan komponen radial proporsional $1/r$ (defleksi gravitasi) dari perubahan skala proporsional $r$ melalui regresi kuadrat terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah bintang berada pada jarak $r_1 = 2{,}0\,R_\odot$ dan bintang lain pada $r_2 = 4{,}0\,R_\odot$, perubahan skala termal $+0{,}01\%$ menggeser bintang kedua dua kali lebih jauh, sedangkan defleksi gravitasi GR ($0{,}875''$ vs $0{,}438''$) justru membuat bintang pertama bergeser dua kali lebih besar. Pemisahan ketergantungan $r$ versus $1/r$ memungkinkan estimasi $\hat{\alpha}_\odot$. Latihan: Hitung defleksi GR radial yang diharapkan pada $r = 1{,}8\,R_\odot$ dan $r = 3{,}6\,R_\odot$ lalu bandingkan rasionya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci konstruksi mekanik cermin koelostat (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks teknis untuk membaca hasil numerik Sobral dan Príncipe di Bab 2.C. Sumber: [Dyson1920] Dyson, Eddington, &amp; Davidson (1920); [Longair2015] Longair (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahwa perubahan suhu cermin koelostat selama gerhana dapat mengubah skala pelat dan meniru sebagian efek pergeseran bintang.</p>

  </details>

  <details>
  <summary><h3>C. Hasil kuantitatif Sobral 4 inci, Sobral astrograf, dan Príncipe</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan nilai defleksi terukur beserta ketidakpastian resminya dari makalah Dyson, Eddington, &amp; Davidson (1920) dan alasan ilmiah pembobotan data.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi secara kritis hasil tiga himpunan data ekspedisi 1919 dan mereproduksi kesimpulan statistiknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sobral (teleskop 4 inci, 7 bintang, pelat jelas): $\hat{\alpha}_\odot = 1{,}98 \pm 0{,}12''$ (probabilitas error)</li>
    <li>Príncipe (astrograf 13 inci, terganggu awan, 5 bintang): $\hat{\alpha}_\odot = 1{,}61 \pm 0{,}30''$</li>
    <li>Sobral (astrograf 13 inci, cermin terdistorsi panas, gambar memburam): hasil mentah $0{,}93''$ yang ditolak atau dibobot rendah karena cacat fokus</li>
    <li>Evaluasi ulang modern (Harvey 1979; Kennefick 2009) yang mengonfirmasi konsistensi hasil terhadap prediksi GR $1{,}75''$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat mungkin (<em>probable error</em>, PE): konvensi statistik klasik di mana $1\,\text{PE} \approx 0{,}6745\,\sigma$; rata-rata berbobot invers varians: $\bar{\alpha} = \frac{\sum w_i \alpha_i}{\sum w_i}$ dengan $w_i = 1/\sigma_i^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penggabungan data dua himpunan utama: (1) konversi PE ke simpangan baku $\sigma = \text{PE}/0{,}6745$; (2) hitung bobot $w_i = 1/\sigma_i^2$; (3) hitung nilai rata-rata berbobot dan ketidakpastian gabungan $\sigma_{\text{gab}} = (\sum w_i)^{-1/2}$; (4) uji deviasi $Z = (\bar{\alpha} - \alpha_{\text{teori}})/\sigma_{\text{gab}}$ terhadap GR ($1{,}75''$) dan Newtonian ($0{,}875''$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dari Sobral 4 inci ($1{,}98 \pm 0{,}12''$ PE $\Rightarrow \sigma_1 \approx 0{,}178''$) dan Príncipe ($1{,}61 \pm 0{,}30''$ PE $\Rightarrow \sigma_2 \approx 0{,}445''$), bobotnya $w_1 = 31{,}6$ dan $w_2 = 5{,}05$. Rata-rata berbobot menghasilkan $\bar{\alpha} = 1{,}93 \pm 0{,}17''$ ($1\sigma$), yang cocok dengan GR ($1{,}75''$) pada $\approx 1{,}1\sigma$ namun menyingkirkan Newtonian ($0{,}875''$) pada $&gt;6\sigma$. Latihan: Hitung rata-rata berbobot jika ketidakpastian kedua himpunan diperlakukan sebagai $1\sigma$ langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontroversi sosiologis/biografis di luar verifikasi data astrometri.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa hasil 1919 bersifat penting tetapi masih berpresisi $\sim 10\%$, sehingga mendorong uji presisi tinggi modern (Bab 3). Sumber: [Dyson1920] Dyson, Eddington, &amp; Davidson (1920); [Longair2015] Longair (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penolakan pelat astrograf Sobral sebagai manipulasi semata tanpa memeriksa bukti fisik astigmatisme termal pada cermin koelostat yang terdokumentasi di laporan 1920.</p>

  </details>

  <details>
  <summary><h3>D. Ekspedisi gerhana lanjutan 1922–1973 dan batas akurasi optik darat</h3></summary>

  <p><strong>Catatan:</strong> Meninjau ekspedisi Lick Observatory 1922 hingga ekspedisi Texas/Mauritania 1973 untuk memahami batas fundamental astrometri gerhana optik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan faktor pembatas presisi astrometri gerhana optik (seeing atmosfer, korona Matahari, distorsi termal pelat) dan alasan pergeseran ke radio VLBI.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil ekspedisi Campbell &amp; Trumpler (1922) di Wallal: $1{,}72 \pm 0{,}11''$ dengan puluhan bintang</li>
    <li>Hambatan struktural pengamatan optik siang hari: cahaya latar korona, turbulensi atmosfer (<em>seeing</em> $\sim 1''$), dan keterbatasan jumlah bintang terang</li>
    <li>Plateau presisi optik sekitar $\sim 5$–$10\%$ bahkan hingga ekspedisi Mauritania 1973</li>
    <li>Peran transisi menuju interferometri radio kuasar pada dekade 1970-an</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seeing atmosfer ($\theta_s$, arcsec): pelebaran angular bayangan bintang akibat turbulensi lapisan atmosfer; batas presisi centroid: $\sigma_\theta \approx \theta_s / \text{SNR}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi jumlah bintang minimum untuk menurunkan galat statistik: jika satu bintang memiliki ketidakpastian posisi $\sigma_1$ pada $r \approx 2R_\odot$, untuk mencapai presisi relatif $\epsilon$ pada $\hat{\alpha}_\odot = 1{,}75''$ dibutuhkan $N \gtrsim \left(\frac{\sigma_1}{\epsilon \cdot \hat{\alpha}(r)}\right)^2$ pengukuran independen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dengan $\sigma_1 = 0{,}30''$ dan posisi rata-rata $r = 2R_\odot$ ($\hat{\alpha} = 0{,}875''$), untuk mencapai presisi $5\%$ ($\Delta\hat{\alpha} = 0{,}044''$) diperlukan $N \approx (0{,}30/0{,}044)^2 \approx 47$ bintang. Ini menunjukkan mengapa metode optik gerhana sulit melampaui batas beberapa persen tanpa ruang angkasa. Latihan: Hitung kebutuhan $N$ jika ingin mencapai presisi $1\%$ dengan $\sigma_1 = 0{,}25''$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada batasan fisik pengamatan, bukan katalog lengkap setiap ekspedisi gerhana abad ke-20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan langsung mengapa Bab 3 beralih ke interferometri radio (VLBI) dan astrometri ruang angkasa (Gaia). Sumber: [Longair2015] Longair (2015); [Will2014] Will (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peningkatan ukuran teleskop darat saja otomatis menembus batas presisi defleksi optik tanpa mengatasi seeing dan latar korona.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi statistik error, seleksi data, dan replikasi modern</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kerangka audit ilmiah terhadap klaim konfirmasi eksperimen 1919 menggunakan uji residu, sensitivitas outlier, dan analisis bias konfirmasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan checklist statistik modern untuk menilai klaim pengujian gravitasi dari data astrometri kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Membedakan galat acak (butir fotografi, seeing) versus galat sistematis (skala pelat, astigmatisme termal)</li>
    <li>Uji konsistensi internal antar-bintang dalam satu pelat (plot $\Delta r$ terhadap $1/r$)</li>
    <li>Peran verifikasi independen lintas tim dan lintas panjang gelombang dalam fisika eksperimental</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residu ternormalisasi ($r_i = (y_i - \hat{y}_i)/\sigma_i$): ukuran penyimpangan setiap bintang dari kurva teori; <em>reduced chi-squared</em> ($\chi^2_\nu = \chi^2 / \text{dof}$): indikator kecocokan model.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit data astrometri: (1) plot residu $r_i$ terhadap $1/r$ untuk memeriksa pola sistematis yang tersisa; (2) jalankan uji <em>leave-one-out</em> guna memastikan satu bintang terang tidak mendominasi kemiringan regresi; (3) bandingkan $\chi^2_\nu$ model GR versus Newtonian serta model tanpa defleksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika 7 bintang memiliki $\chi^2_{\text{GR}} = 5{,}4$ dengan 5 derajat kebebasan ($\chi^2_\nu = 1{,}08$) dan $\chi^2_{\text{Newt}} = 42{,}0$, maka $\Delta\chi^2 = 36{,}6$, yang menunjukkan keunggulan statistik kuat bagi GR pada data tersebut ($\approx 6\sigma$ untuk 1 parameter bebas). Latihan: Hitung nilai $\chi^2_\nu$ dan $\Delta\chi^2$ bila suatu set 5 bintang memberi $\chi^2_{\text{GR}} = 3{,}2$ dan $\chi^2_{\text{Newt}} = 12{,}8$ dengan 3 derajat kebebasan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang perhitungan reduksi astrometrik 2D mentah per pelat.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis klasik Tata Surya sebelum melompat ke presisi modern Bab 3. Sumber: [Dyson1920] Dyson, Eddington, &amp; Davidson (1920); [Will2014] Will (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai mutu data historis hanya dari kedekatan angka rata-rata dengan nilai teori modern tanpa memeriksa varians dan residu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Uji Modern Defleksi Cahaya dengan VLBI, Cassini, dan Gaia</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji lompatan presisi pengujian parameter PPN $\gamma$ hingga orde $10^{-4}$–$10^{-5}$ melalui radio interferometri VLBI (Fomalont et al. 2009), tunda waktu Shapiro wahana Cassini, dan pemetaan astrometri ruang angkasa Gaia di seluruh bola langit.</p>

  <details>
  <summary><h3>A. Interferometri Radio VLBI 43 GHz dan pengukuran parameter γ (Fomalont 2009)</h3></summary>

  <p><strong>Catatan:</strong> Membahas bagaimana pengukuran beda fasa radio antar-stasiun VLBI menguji defleksi cahaya kuasar di sekitar Matahari tanpa menunggu gerhana.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan frekuensi tinggi (43 GHz) terhadap refraksi korona dan menafsirkan hasil $\gamma = 0{,}9998 \pm 0{,}0003$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan sinyal radio kuasar yang teramati siang hari sepanjang tahun</li>
    <li>Ketergantungan refraksi korona plasma pada $\nu^{-2}$ sehingga pengamatan pada 43 GHz menekan gangguan korona</li>
    <li>Hasil utama Fomalont et al. (2009): $\gamma = 0{,}9998 \pm 0{,}0003$ (tingkat kepercayaan 68%)</li>
    <li>Sensitivitas defleksi gravitasi pada jarak sudut besar ($&gt;3^\circ$ dari Matahari)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter PPN ($\gamma$): faktor kelengkungan ruang; refraksi plasma ($\Delta\theta_p \propto \nu^{-2}$): pembelokan gelombang radio oleh elektron bebas korona Matahari; tunda fasa interferometrik ($\Delta\tau$, ps): selisih waktu tiba muka gelombang antar-antena.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi $\gamma$ dari VLBI: (1) ukur posisi diferensial kuasar target terhadap kuasar kalibrator pada beberapa frekuensi; (2) kurangi komponen refraksi plasma yang berskala $\nu^{-2}$; (3) cocokkan residu sudut defleksi terhadap rumus PPN $\hat{\alpha} = \frac{1+\gamma}{2}\frac{4GM_\odot}{c^2 b}$ untuk mengekstrak $\gamma \pm \sigma_\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada jarak sudut $3{,}0^\circ$ dari pusat Matahari ($b \approx 11{,}25\,R_\odot$, karena $R_\odot \approx 0{,}267^\circ$), sudut defleksi GR adalah $\hat{\alpha} = 1{,}751'' / 11{,}25 \approx 0{,}156'' = 156\,\text{mas}$. Dengan ketidakpastian $\sigma_\gamma = 0{,}0003$, batas presisi sudut yang dicapai adalah $\Delta\hat{\alpha} = 0{,}5 \times 0{,}0003 \times 156\,\text{mas} \approx 0{,}023\,\text{mas} = 23\,\mu\text{as}$. Latihan: Hitung sudut defleksi GR pada sudut elongasi $10^\circ$ dari Matahari dalam satuan milidetik busur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelator perangkat keras atau desain antena parabola VLBI (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung terhadap presisi ekspedisi 1919 ($\sim 10\%$, Bab 2) dan menjadi prasyarat uji medan kuat di dekat bintang neutron atau lubang hitam. Sumber: [Fomalont2009] Fomalont et al. (2009); [Will2014] Will (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Matahari tidak lagi membelokkan cahaya pada jarak lebih dari beberapa derajat dari piringan; kenyataannya defleksi masih mencapai $\sim 4\,\text{mas}$ pada elongasi $90^\circ$.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan tunda waktu Shapiro dan defleksi cahaya (Cassini 2003)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keterkaitan fisik antara pembelokan arah foton dan perlambatan waktu tempuh sinyal radio dalam potensial gravitasi Matahari.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar tunda waktu Shapiro satu arah dan memahami mengapa kedua uji tersebut sama-sama membatasi parameter PPN $\gamma$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri lintasan foton melalui potensial gravitasi Matahari saat konjungsi superior</li>
    <li>Persamaan tunda waktu Shapiro dengan faktor $(1+\gamma)/2$</li>
    <li>Hasil eksperimen Bertotti et al. (2003) dengan wahana Cassini: $\gamma - 1 = (2{,}1 \pm 2{,}3)\times 10^{-5}$</li>
    <li>Komplementaritas uji defleksi sudut (astrometri) dan tunda waktu (frekuensi/Doppler)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tunda waktu Shapiro ($\Delta t_S$, s atau $\mu$s): keterlambatan tiba sinyal cahaya dibandingkan ruang datar; jarak Bumi-Matahari ($r_E$, m) dan wahana-Matahari ($r_P$, m); jarak impak minimum ($b$, m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tunda waktu bolak-balik pada konjungsi superior ($b \ll r_E, r_P$): $\Delta t_S = \frac{1+\gamma}{2}\frac{4GM_\odot}{c^3}\ln\left(\frac{4 r_E r_P}{b^2}\right)$. Prosedur: (1) pastikan $b &gt; R_\odot$; (2) hitung logaritma natural rasio geometri; (3) kalikan dengan skala waktu gravitasi Matahari $4GM_\odot/c^3 \approx 19{,}7\,\mu\text{s}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk sinyal radio yang melintas pada $b = 1{,}6\,R_\odot$ antara Bumi ($r_E = 1\,\text{AU}$) dan Cassini di Saturnus ($r_P = 9{,}0\,\text{AU}$), $4 r_E r_P / b^2 = 4(215)(1935)/1{,}6^2 \approx 6{,}50\times 10^5$, sehingga $\ln(...) \approx 13{,}38$. Tunda waktu Shapiro bolak-balik adalah $\Delta t_S \approx 19{,}7\,\mu\text{s} \times 13{,}38 \approx 264\,\mu\text{s}$. Latihan: Hitung tunda waktu bolak-balik bila sinyal melewati tepat di $b = 3{,}0\,R_\odot$ untuk konjungsi Mars ($r_P = 1{,}5\,\text{AU}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan elemen orbit Saturnus atau metode pelacakan DSN secara operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi konsep <em>time delay</em> yang kelak diperluas ke skala kosmologis pada <em>time-delay cosmography</em> (Bab 15). Sumber: [Will2014] Will (2014); [Longair2015] Longair (2015).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tunda waktu Shapiro berasal dari gesekan sinyal dengan atmosfer Matahari, padahal efek tetap muncul di vakum akibat pemanjangan panjang lintasan ruang-waktu.</p>

  </details>

  <details>
  <summary><h3>C. Defleksi cahaya seluruh langit dalam misi astrometri Gaia</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana satelit Gaia mengoreksi pembelokan gravitasi Matahari dan planet raksasa di seluruh bola langit untuk mencapai presisi mikrodetik busur.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar defleksi gravitasi pada elongasi besar ($45^\circ$–$135^\circ$) dan menjelaskan dampaknya terhadap katalog paralaks bintang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang sudut elongasi pengamatan Gaia ($45^\circ$–$135^\circ$ dari Matahari)</li>
    <li>Defleksi gravitasi Matahari pada sudut elongasi sembarang $\chi$: $\hat{\alpha}(\chi) = \frac{1+\gamma}{2}\frac{2GM_\odot}{c^2 r_E}\frac{1+\cos\chi}{\sin\chi}$</li>
    <li>Defleksi quadrupol oleh planet Jupiter dan Saturnus untuk bintang yang melintas dekat</li>
    <li>Peran model GREM (Gaia Relativistic Model) dalam menjaga akurasi posisi bintang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut elongasi ($\chi$, derajat): sudut antara arah Matahari dan arah bintang dari pengamat; kuadrupol gravitasi ($J_2$): momen ketidakbulatan planet raksasa yang memberi koreksi defleksi orde $\propto 1/b^3$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi koreksi Gaia: (1) tentukan sudut $\chi$ bintang dari Matahari; (2) hitung $\frac{2GM_\odot}{c^2 r_E} \approx 4{,}07\,\text{mas}$; (3) kalikan dengan $\cot(\chi/2) = \frac{1+\cos\chi}{\sin\chi}$ untuk memperoleh koreksi sudut dalam milidetik busur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada sudut elongasi $\chi = 90^\circ$, faktor $\cot(45^\circ) = 1$, sehingga cahaya bintang masih dibelokkan sebesar $\hat{\alpha} = 4{,}07\,\text{mas}$ — ribuan kali lebih besar daripada presisi astrometri Gaia ($\sim 20\,\mu\text{as}$ untuk bintang terang). Pada $\chi = 45^\circ$, $\cot(22{,}5^\circ) \approx 2{,}414$, sehingga defleksi mencapai $9{,}83\,\text{mas}$. Latihan: Hitung sudut defleksi Matahari pada $\chi = 120^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain optik dua teleskop Gaia atau sistem telemetri data (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengujian Tata Surya dengan deteksi astrometri mikrolensa oleh bintang-bintang tunggal di Galaksi (Bab 13). Sumber: [Will2014] Will (2014); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek defleksi gravitasi Matahari saat mengamati arah yang tegak lurus atau berlawanan dengan Matahari.</p>

  </details>

  <details>
  <summary><h3>D. Prospek uji defleksi cahaya masa depan dengan SKA-VLBI</h3></summary>

  <p><strong>Catatan:</strong> Meninjau target presisi $\gamma \sim 10^{-7}$ dan pengukuran langsung defleksi multipol planet raksasa oleh jaringan radio interferometri generasi berikutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sumber ketidakpastian dominan yang harus ditekan untuk mendorong presisi $\gamma$ melampaui $10^{-5}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Target sensitivitas posisi tunggal $\sim 2\,\mu\text{as}$ pada pita 15 GHz</li>
    <li>Prospek deteksi defleksi kuadrupol oleh planet Jupiter ($J_2$)</li>
    <li>Pengukuran variasi temporal defleksi cahaya bintang latar oleh lubang hitam atau bintang lewat</li>
    <li>Kebutuhan koreksi efek orde pasca-Newtonian kedua ($\propto (GM/c^2 b)^2$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Defleksi orde kedua (post-post-Newtonian, $\sim \frac{15\pi}{4}(GM/c^2 b)^2$): koreksi nonlinear GR; variasi defleksi ($|\Delta\hat{\alpha}|$, $\mu$as): perubahan posisi sudut sumber terhadap waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan orde: (1) hitung suku GR linear $\hat{\alpha}_1 = 4GM/(c^2 b)$; (2) hitung suku orde kedua $\hat{\alpha}_2 \approx \frac{15\pi}{4}(GM/c^2 b)^2$; (3) bandingkan $\hat{\alpha}_2$ dengan resolusi astrometri target (mis. $2\,\mu\text{as}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk Matahari ($b = R_\odot$), $GM_\odot/(c^2 R_\odot) = 2{,}12\times 10^{-6}$. Suku orde kedua menghasilkan $\hat{\alpha}_2 \approx 11{,}78 \times (2{,}12\times 10^{-6})^2\,\text{rad} \approx 5{,}3\times 10^{-11}\,\text{rad} \approx 10{,}9\,\mu\text{as}$. Pada $b = 2R_\odot$, nilai ini turun menjadi $2{,}7\,\mu\text{as}$. Latihan: Hitung besar suku orde kedua untuk Jupiter pada $b = R_J$ ($GM_J/(c^2 R_J) \approx 1{,}97\times 10^{-8}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi kinerja SKA-VLBI didasarkan pada simulasi literatur mutakhir dan belum menjadi hasil observasi final.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian uji defleksi cahaya Tata Surya sebelum memasuki formalisme umum lensa gravitasi di Bab 4. Sumber: [Li2026] Li et al. (2026); [Will2014] Will (2014).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira suku orde kedua berskala $1/b^3$ seperti momen kuadrupol; koreksi monopolar orde kedua berskala $1/b^2$.</p>

  </details>

  <details>
  <summary><h3>E. Batasan parameter PPN γ sebagai uji teori gravitasi alternatif</h3></summary>

  <p><strong>Catatan:</strong> Merangkum bagaimana konsistensi $\gamma = 1$ hingga ketelitian $10^{-5}$ mempersempit ruang parameter teori skalar-tensor seperti Brans-Dicke.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan batas observasional $\gamma - 1$ menjadi batas bawah parameter kopling Brans-Dicke $\omega_{\text{BD}}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\gamma_{\text{BD}} = \frac{1 + \omega_{\text{BD}}}{2 + \omega_{\text{BD}}}$ dalam teori skalar-tensor Brans-Dicke</li>
    <li>Konsekuensi batas Cassini ($|\gamma - 1| &lt; 2{,}3\times 10^{-5}$) terhadap $\omega_{\text{BD}} &gt; 40\,000$</li>
    <li>Perbedaan implikasi uji medan lemah Tata Surya versus uji medan kuat/skala kosmologis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Brans-Dicke ($\omega_{\text{BD}}$, tak berdimensi): konstanta kopling antara medan skalar gravitasi dan materi; limit $\omega_{\text{BD}} \to \infty$ mengembalikan Relativitas Umum Einstein.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inversi batas: (1) nyatakan $1 - \gamma = \frac{1}{2 + \omega_{\text{BD}}}$; (2) gunakan batas atas $1 - \gamma \le \epsilon$ sehingga $\omega_{\text{BD}} \ge \frac{1}{\epsilon} - 2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika data VLBI (Fomalont 2009) memberi batas $1\sigma$ bawah $\gamma = 0{,}9995$ ($1 - \gamma = 5\times 10^{-4}$), maka batas bawah $\omega_{\text{BD}} \gtrsim 1998$. Dengan batas Cassini ($1 - \gamma \lesssim 2{,}5\times 10^{-5}$), diperoleh $\omega_{\text{BD}} \gtrsim 40\,000$. Latihan: Hitung batas bawah $\omega_{\text{BD}}$ bila eksperimen masa depan mencapai $\gamma - 1 = \pm 10^{-7}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori gravitasi termodifikasi secara eksotis (di luar lingkup uji defleksi standar).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan eksperimen presisi ke pengujian skala galaksi dan gugus pada Bab 17 (Bullet Cluster). Sumber: [Will2014] Will (2014); [Fomalont2009] Fomalont et al. (2009).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa batas ketat $\gamma = 1$ di Tata Surya otomatis menyingkirkan seluruh teori gravitasi modifikasi pada skala galaksi atau energi gelap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Geometri Lensa Gravitasi Tipis dan Persamaan Lensa</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun fondasi matematis lensa gravitasi tipis (<em>thin-lens approximation</em>): jarak diameter sudut dalam kosmologi, sudut defleksi terreduksi, persamaan lensa vektorial, dan potensial lensa dua dimensi (Fermat).</p>

  <details>
  <summary><h3>A. Aproksimasi lensa tipis dan proyeksi rapat massa permukaan Σ</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan syarat fisis agar distribusi massa tiga dimensi (galaksi/gugus) dapat diproyeksikan menjadi bidang lensa dua dimensi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rapat massa permukaan terproyeksi $\Sigma(\vec{\xi})$ dan menyebutkan batas validitas aproksimasi lensa tipis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ketebalan lensa $L_{\text{lens}}$ terhadap jarak kosmologis $D_d, D_s, D_{ds}$</li>
    <li>Integrasi rapat massa volumetrik $\rho(\vec{\xi}, z)$ sepanjang garis pandang menjadi $\Sigma(\vec{\xi})$</li>
    <li>Prinsip superposisi sudut defleksi dalam limit medan lemah</li>
    <li>Kasus ketika aproksimasi lensa tipis gagal (<em>multi-plane lensing</em> oleh struktur latar depan/belakang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa permukaan ($\Sigma(\vec{\xi})$, $\text{kg/m}^2$ atau $M_\odot/\text{pc}^2$): integral massa per satuan luas; koordinat bidang lensa ($\vec{\xi}$, m atau kpc); sudut defleksi fisik ($\hat{\vec{\alpha}}$, rad).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur proyeksi: (1) periksa syarat $L_{\text{lens}} \ll D_d, D_{ds}$; (2) integrasikan $\Sigma(\vec{\xi}) = \int_{-\infty}^{\infty} \rho(\vec{\xi}, z)\,dz$; (3) hitung sudut defleksi total sebagai integral superposisi $\hat{\vec{\alpha}}(\vec{\xi}) = \frac{4G}{c^2} \int \Sigma(\vec{\xi}') \frac{\vec{\xi} - \vec{\xi}'}{|\vec{\xi} - \vec{\xi}'|^2}\,d^2\xi'$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk gugus galaksi berdiameter $2\,\text{Mpc}$ pada $D_d = 1000\,\text{Mpc}$, rasio ketebalan terhadap jarak adalah $2/1000 = 0{,}002 \ll 1$, sehingga aproksimasi lensa tipis sangat valid. Jika rapat massa seragam $\rho = 10^{-23}\,\text{kg/m}^3$ sepanjang $L = 1\,\text{Mpc} = 3{,}086\times 10^{22}\,\text{m}$, maka $\Sigma \approx 0{,}309\,\text{kg/m}^2 \approx 148\,M_\odot/\text{pc}^2$. Latihan: Konversikan $\Sigma = 1{,}0\,\text{kg/m}^2$ ke satuan $M_\odot/\text{pc}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritma penelusuran sinar <em>multi-plane</em> penuh pada simulasi N-body.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung penurunan persamaan lensa (Bab 4.B) dan definisi rapat permukaan kritis $\Sigma_{\text{cr}}$ (Bab 4.C). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan massa struktur acak di sepanjang garis pandang (<em>external convergence</em> $\kappa_{\text{ext}}$) ketika memodelkan gugus untuk kosmografi presisi.</p>

  </details>

  <details>
  <summary><h3>B. Jarak diameter sudut kosmologis dan penurunan persamaan lensa</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan posisi sudut sumber sejati $\vec{\beta}$ dengan posisi sudut citra teramati $\vec{\theta}$ melalui segitiga optik kosmologis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan lensa $\vec{\beta} = \vec{\theta} - \vec{\alpha}(\vec{\theta})$ dan menjelaskan mengapa $D_{ds} \neq D_s - D_d$ pada alam semesta mengembang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri sinar dari sumber (S), lensa (D/L), dan pengamat (O)</li>
    <li>Penggunaan jarak diameter sudut ($D_d, D_s, D_{ds}$) yang bukan besaran aditif pada metrik FLRW</li>
    <li>Definisi sudut defleksi terreduksi $\vec{\alpha}(\vec{\theta}) = \frac{D_{ds}}{D_s}\hat{\vec{\alpha}}(\vec{\theta})$</li>
    <li>Bentuk vektorial persamaan lensa dan sifat pemetaan dari bidang citra ke bidang sumber</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi sudut sumber ($\vec{\beta}$, rad/arcsec); posisi sudut citra ($\vec{\theta}$, rad/arcsec); jarak diameter sudut pengamat-lensa ($D_d$), pengamat-sumber ($D_s$), dan lensa-sumber ($D_{ds}$); rasio efisiensi geometri ($D_{ds}/D_s$, tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan: (1) pada bidang sumber berlaku $\vec{\eta} = \frac{D_s}{D_d}\vec{\xi} - D_{ds}\hat{\vec{\alpha}}(\vec{\xi})$; (2) substitusikan $\vec{\beta} = \vec{\eta}/D_s$ dan $\vec{\theta} = \vec{\xi}/D_d$; (3) peroleh persamaan lensa $\vec{\beta} = \vec{\theta} - \frac{D_{ds}}{D_s}\hat{\vec{\alpha}}(D_d\vec{\theta}) = \vec{\theta} - \vec{\alpha}(\vec{\theta})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk alam semesta datar $\Lambda$CDM ($\Omega_m = 0{,}3, \Omega_\Lambda = 0{,}7, H_0 = 70\,\text{km s}^{-1}\,\text{Mpc}^{-1}$), lensa di $z_d = 0{,}5$ ($D_d \approx 1259\,\text{Mpc}$) dan sumber di $z_s = 2{,}0$ ($D_s \approx 1732\,\text{Mpc}$) memiliki $D_{ds} \approx 1165\,\text{Mpc}$ (bukan $1732 - 1259 = 473\,\text{Mpc}$!). Rasio efisiensi geometrinya adalah $D_{ds}/D_s \approx 0{,}673$. Latihan: Hitung kesalahan relatif jika seseorang secara keliru memakai $D_s - D_d$ untuk contoh tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral jarak komoving FLRW dari persamaan Friedmann (domain buku kosmologi).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk radius Einstein (Bab 5), konvergensi (Bab 4.C), dan <em>time-delay distance</em> (Bab 15). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jarak diameter sudut $D_s - D_d$ untuk memperoleh $D_{ds}$ pada pergeseran merah kosmologis tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Konvergensi κ, rapat permukaan kritis Σ_cr, dan sifat konformal lensa</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan parameter tak berdimensi konvergensi $\kappa$ sebagai ukuran kekuatan fokus lokal suatu distribusi massa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rapat massa permukaan kritis $\Sigma_{\text{cr}}$ untuk pasangan $(z_d, z_s)$ tertentu dan menggunakannya untuk menguji kelayakan strong lensing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\Sigma_{\text{cr}} = \frac{c^2}{4\pi G}\frac{D_s}{D_d D_{ds}}$ sebagai ambang fisika fokus kuat</li>
    <li>Definisi konvergensi lokal $\kappa(\vec{\theta}) = \Sigma(D_d\vec{\theta}) / \Sigma_{\text{cr}}$</li>
    <li>Syarat cukup (bukan selalu perlu) bagi terbentuknya citra ganda: $\kappa(\vec{\theta}) &gt; 1$ di suatu wilayah</li>
    <li>Ketergantungan kekuatan lensa terhadap pergeseran merah sumber latar belakang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa permukaan kritis ($\Sigma_{\text{cr}}$, $\text{kg/m}^2$ atau $M_\odot/\text{pc}^2$): satuan normalisasi lensa; konvergensi ($\kappa$, tak berdimensi): rapat permukaan terukur relatif terhadap $\Sigma_{\text{cr}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) masukkan konstanta $c^2/(4\pi G) \approx 1{,}072\times 10^{26}\,\text{kg/m} \approx 1{,}662\times 10^{18}\,M_\odot/\text{Mpc}$; (2) hitung faktor jarak $D_s/(D_d D_{ds})$ dalam $\text{Mpc}^{-1}$; (3) nyatakan $\Sigma_{\text{cr}}$ dalam $M_\odot/\text{pc}^2$ (bagi dengan $10^{12}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Menggunakan jarak dari Bab 4.B ($D_d = 1259$, $D_s = 1732$, $D_{ds} = 1165\,\text{Mpc}$), diperoleh $\frac{D_s}{D_d D_{ds}} = 1{,}181\times 10^{-3}\,\text{Mpc}^{-1}$, sehingga $\Sigma_{\text{cr}} = 1{,}662\times 10^6 \times 1{,}181\times 10^{-3} \approx 1{,}96\times 10^3\,M_\odot/\text{pc}^2$ ($\approx 4{,}1\,\text{kg/m}^2$). Daerah gugus dengan $\Sigma &gt; 2000\,M_\odot/\text{pc}^2$ pasti kuat melensakan sumber di $z_s = 2{,}0$. Latihan: Hitung $\Sigma_{\text{cr}}$ dalam satuan $\text{g/cm}^2$ untuk pasangan jarak yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan tensor distorsi penuh (shear) dibahas secara rinci di Bab 6 dan Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke pemetaan massa gelap gugus Abell 2218 (Bab 16) dan Bullet Cluster (Bab 17). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai $\Sigma_{\text{cr}}$ sebagai konstanta alam tetap, padahal nilainya sangat bergantung pada geometri jarak $D_d, D_s, D_{ds}$.</p>

  </details>

  <details>
  <summary><h3>D. Potensial defleksi 2D ψ, persamaan Poisson, dan potensial Fermat</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan seluruh kinematika lensa gravitasi dalam satu fungsi skalar potensial defleksi $\psi(\vec{\theta})$ serta menurunkannya dari prinsip waktu ekstremum Fermat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut defleksi dan konvergensi dari potensial lensa $\psi$ serta menentukan posisi citra sebagai titik stasioner potensial Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan gradien $\vec{\alpha}(\vec{\theta}) = \nabla_\theta \psi(\vec{\theta})$</li>
    <li>Persamaan Poisson 2D: $\nabla_\theta^2 \psi(\vec{\theta}) = 2\kappa(\vec{\theta})$</li>
    <li>Potensial Fermat $\tau(\vec{\theta}, \vec{\beta}) = \frac{1}{2}|\vec{\theta} - \vec{\beta}|^2 - \psi(\vec{\theta})$ sebagai tunda waktu geometris dikurangi tunda gravitasi (Shapiro)</li>
    <li>Kondisi titik stasioner $\nabla_\theta \tau = 0$ yang memulihkan persamaan lensa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Potensial defleksi ($\psi$, $\text{rad}^2$): proyeksi potensial Newtonian terintegrasi; potensial Fermat ($\tau$, $\text{rad}^2$): fungsi waktu tiba ternormalisasi; operator gradien/Laplacian angular ($\nabla_\theta, \nabla_\theta^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) turunkan $\nabla_\theta \psi$ untuk memperoleh $\vec{\alpha}$; (2) hitung turunan kedua $\frac{\partial^2\psi}{\partial\theta_1^2} + \frac{\partial^2\psi}{\partial\theta_2^2}$ lalu bagi 2 untuk mendapatkan $\kappa$; (3) klasifikasikan jenis titik stasioner $\tau$ (minimum, pelana, maksimum) melalui matriks Hessian (Jacobian) $A_{ij} = \delta_{ij} - \psi_{ij}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk lensa massa titik di pusat koordinat, $\psi(\vec{\theta}) = \theta_E^2 \ln|\vec{\theta}|$. Gradiennya adalah $\nabla_\theta \psi = \theta_E^2 \frac{\vec{\theta}}{|\vec{\theta}|^2}$, tepat menghasilkan persamaan lensa massa titik $\vec{\beta} = \vec{\theta} - \frac{\theta_E^2}{\theta^2}\vec{\theta}$. Laplacian di luar titik nol bernilai 0 ($\kappa = 0$ untuk $\theta &gt; 0$). Latihan: Buktikan bahwa potensial $\psi(\theta) = \theta_E |\vec{\theta}|$ menghasilkan defleksi radial konstan $\alpha = \theta_E$ dan $\kappa(\theta) = \theta_E/(2\theta)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi tunda waktu aktual (dalam satuan hari) ke parameter kosmologi $H_0$ dibahas rinci di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat esensial bagi analisis kaustik (Bab 6), paritas citra (Bab 7), dan model lensa analitik (Bab 9). Sumber: [Blandford1986] Blandford &amp; Narayan (1986); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada suku Shapiro di dalam potensial Fermat sehingga keliru membedakan mana citra yang tiba lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>E. Teorema citra ganjil dan implikasi fisika inti galaksi nonsingular</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara intuitif teorema Burke bahwa distribusi massa halus dan terbatas selalu menghasilkan jumlah citra ganjil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa citra pusat (ketiga atau kelima) sering tak terdeteksi dalam survei optik walaupun diprediksi oleh teori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi dasar teorema citra ganjil: profil rapat permukaan $\Sigma$ halus, terbatas di pusat, dan meluruh lebih cepat dari $r^{-1}$ di tak terhingga</li>
    <li>Topologi permukaan waktu tiba Fermat (minimum, titik pelana, maksimum)</li>
    <li>Alasan praktis hilangnya citra pusat: <em>demagnification</em> kuat di inti padat dan silau cahaya galaksi lensa</li>
    <li>Pengecualian teoretis pada lensa singular (massa titik atau SIS murni)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Citra pusat (<em>central/demagnified image</em>): titik maksimum potensial Fermat di dekat inti lensa; paritas citra: tanda determinan matriks Jacobian $\det A$ ($+1$ untuk minimum/maksimum, $-1$ untuk titik pelana).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan ketersediaan citra pusat: (1) hitung nilai konvergensi inti $\kappa_0$; (2) pada profil halus dengan inti sangat padat ($\kappa_0 \gg 1$), magnifikasi citra pusat kira-kira $|\mu_c| \sim 1/\kappa_0^2 \ll 1$; (3) bandingkan magnitudo citra pusat dengan batas deteksi fotometri terhadap latar galaksi lensa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi memiliki $\kappa_0 = 20$ di pusatnya, magnifikasi citra pusat sekitar $|\mu_c| \approx 1/20^2 = 0{,}0025$, atau sekitar $\Delta m = -2{,}5\log_{10}(0{,}0025) \approx 6{,}5\,\text{mag}$ lebih redup daripada sumber aslinya, dan tenggelam di cahaya inti galaksi lensa. Latihan: Tentukan selisih magnitudo citra pusat bila $\kappa_0 = 50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian topologi Poincaré-Hopf formal berada di luar cakupan buku aplikasi ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke klasifikasi citra ganda dan empat citra pada Bab 6 dan Bab 8. Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap temuan dua citra atau empat citra terang pada galaksi nyata sebagai bantahan terhadap teorema citra ganjil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Radius Einstein, Skala Sudut, dan Keterbatasan Lensa Titik</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan analisis pada solusi lensa massa titik (<em>Schwarzschild lens</em>): penurunan radius Einstein $\theta_E$, solusi kuadratik posisi dua citra $\theta_\pm$, perbesaran total, dan batas di mana lensa diperluas harus menggantikan pendekatan massa titik.</p>

  <details>
  <summary><h3>A. Penurunan radius Einstein θ_E dan skala praktis lintas massa</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan persamaan radius Einstein untuk keselarasan sempurna ($\beta = 0$) dan menyajikan rumus praktis bagi bintang, galaksi, dan gugus galaksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\theta_E$ dalam satuan milidetik busur atau detik busur dari massa lensa dan jarak kosmologis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi $\beta = 0$ ke persamaan lensa massa titik</li>
    <li>Persamaan dasar $\theta_E = \sqrt{\frac{4GM}{c^2}\frac{D_{ds}}{D_d D_s}}$</li>
    <li>Bentuk numerik praktis untuk skala mikrolensa Galaksi (mas) dan skala galaksi/gugus (arcsec)</li>
    <li>Pengertian koordinat ternormalisasi $u = \beta/\theta_E$ dan $y = \theta/\theta_E$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius Einstein ($\theta_E$, rad/arcsec/mas): radius cincin sempurna untuk sumber tepat di belakang lensa; radius fisik Einstein di bidang lensa ($R_E = D_d \theta_E$, AU atau kpc).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus praktis skala galaksi: $\theta_E \approx 0{,}902'' \left(\frac{M}{10^{11}\,M_\odot}\right)^{1/2} \left(\frac{D_{ds}}{D_d D_s / \text{Gpc}}\right)^{1/2}$. Untuk skala bintang di Bima Sakti: $\theta_E \approx 0{,}902\,\text{mas} \left(\frac{M}{M_\odot}\right)^{1/2} \left(\frac{D_{ds}}{D_d D_s / 10\,\text{kpc}}\right)^{1/2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk gugus galaksi bermassa $M = 10^{14}\,M_\odot$ dengan $D_d = 1\,\text{Gpc}$, $D_s = 2\,\text{Gpc}$, dan $D_{ds} = 1{,}2\,\text{Gpc}$ ($\frac{D_{ds}}{D_d D_s} = 0{,}6\,\text{Gpc}^{-1}$), radius Einsteinnya $\theta_E \approx 0{,}902'' \times \sqrt{1000} \times \sqrt{0{,}6} \approx 22{,}1''$. Latihan: Hitung radius Einstein (dalam mas) bagi eksoplanet bermassa $1\,M_J \approx 0{,}000955\,M_\odot$ pada $D_d = 4\,\text{kpc}, D_s = 8\,\text{kpc}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi simetri titik hanya akurat bila seluruh massa berada di dalam radius proyeksi $\theta_E$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi skala satuan standar bagi seluruh perhitungan citra ganda (Bab 5.B) dan mikrolensa (Bab 13). Sumber: [Einstein1936] Einstein (1936); [Paczynski1986] Paczyński (1986); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan radius Einstein sudut ($\theta_E$) dengan radius Einstein fisik ($R_E = D_d\theta_E$) saat menghitung waktu lintas bintang.</p>

  </details>

  <details>
  <summary><h3>B. Solusi kuadratik posisi citra ganda θ_+ dan θ_-</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan persamaan lensa massa titik untuk posisi sumber tak selaras ($\beta &gt; 0$) dan menafsirkan posisi citra primer serta sekunder.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung posisi dan separasi angular kedua citra dari nilai parameter impak ternormalisasi $u = \beta/\theta_E$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi persamaan $\beta = \theta - \theta_E^2/\theta$ menjadi persamaan kuadrat $\theta^2 - \beta\theta - \theta_E^2 = 0$</li>
    <li>Akar positif $\theta_+ &gt; \theta_E$ (citra primer) dan akar negatif $\theta_- &lt; 0$ (citra sekunder terbalik)</li>
    <li>Separasi angular total $\Delta\theta = \theta_+ - \theta_- = \sqrt{\beta^2 + 4\theta_E^2}$</li>
    <li>Perilaku limit: $u \to 0$ (cincin) dan $u \gg 1$ ($\theta_+ \to \beta$, $\theta_- \to 0$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter impak ternormalisasi ($u = \beta/\theta_E$, tak berdimensi); posisi citra primer ($\theta_+$, searah sumber); posisi citra sekunder ($\theta_-$, berlawanan arah lensa terhadap sumber); separasi citra ($\Delta\theta$, arcsec/mas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur solusi: (1) hitung $u = \beta/\theta_E$; (2) gunakan $y_\pm = \frac{1}{2}\left(u \pm \sqrt{u^2 + 4}\right)$; (3) kalikan dengan $\theta_E$ untuk mendapatkan $\theta_\pm$; (4) periksa invariansi hasil kali $y_+ y_- = -1$ dan jumlah $y_+ + y_- = u$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika $\theta_E = 1{,}0''$ dan sumber bergeser ke $\beta = 0{,}5''$ ($u = 0{,}5$), maka $\sqrt{u^2+4} = \sqrt{4{,}25} \approx 2{,}062$. Citra primer muncul di $\theta_+ = 1{,}281''$ dan citra sekunder di $\theta_- = -0{,}781''$, dengan separasi total $\Delta\theta = 2{,}062''$. Uji invariansi: $1{,}281 \times (-0{,}781) \approx -1{,}000$. Latihan: Tentukan posisi $\theta_+$ dan $\theta_-$ serta separasinya bila $\theta_E = 2{,}0''$ dan $\beta = 3{,}0''$.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk lensa tunggal titik terisolasi; lensa ganda/biner dibahas di Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penurunan kurva magnifikasi Paczyński di Bab 5.C dan Bab 13. Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif pada $\theta_-$ saat menghitung separasi angular sehingga keliru menuliskan $\theta_+ - |\theta_-|$ alih-alih $\theta_+ + |\theta_-|$.</p>

  </details>

  <details>
  <summary><h3>C. Magnifikasi masing-masing citra dan total perbesaran massa titik</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan magnifikasi $\mu_+$, $\mu_-$, serta jumlah total magnifikasi $A(u)$ yang menjadi inti deteksi mikrolensa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar perbesaran setiap citra, membuktikan bahwa $\mu_+ - |\mu_-| = 1$, dan menghitung total perbesaran $A(u)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan Jacobian radial dan tangensial pada koordinat polar: $\mu = \left(\frac{\beta}{\theta}\frac{d\beta}{d\theta}\right)^{-1}$</li>
    <li>Ekspresi $\mu_\pm = \frac{1}{2}\left(\frac{u^2+2}{u\sqrt{u^2+4}} \pm 1\right)$</li>
    <li>Total magnifikasi citra tak teresolusi $A(u) = |\mu_+| + |\mu_-| = \frac{u^2+2}{u\sqrt{u^2+4}}$</li>
    <li>Nilai patokan $u = 1 \Rightarrow A(1) = 3/\sqrt{5} \approx 1{,}342$ ($\Delta m \approx -0{,}32\,\text{mag}$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnifikasi citra ($\mu_\pm$, tak berdimensi dan bertanda); magnifikasi total ($A(u) = |\mu_+| + |\mu_-|$); penguatan magnitudo ($\Delta m = -2{,}5\log_{10} A$, mag).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) tentukan $u = \beta/\theta_E$; (2) hitung $A(u) = (u^2+2)/(u\sqrt{u^2+4})$; (3) hitung $\mu_+ = \frac{A+1}{2}$ dan $\mu_- = \frac{1-A}{2}$; (4) ubah ke perubahan kecerahan $\Delta m = -2{,}5\log_{10} A$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk $u = 0{,}5$ (melanjutkan Bab 5.B), $u^2+2 = 2{,}25$ dan $u\sqrt{u^2+4} = 0{,}5\times 2{,}0616 = 1{,}0308$, sehingga $A(0{,}5) \approx 2{,}183$. Citra primer diperbesar $\mu_+ \approx +1{,}591$, citra sekunder terbalik $\mu_- \approx -0{,}591$, dengan penguatan kecerahan total $\Delta m \approx -0{,}85\,\text{mag}$. Latihan: Hitung $A(u)$, $\mu_+$, $\mu_-$, dan $\Delta m$ pada $u = 0{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Magnifikasi tak terhingga saat $u \to 0$ hanya berlaku untuk sumber titik ideal; ukuran sumber terhingga membatasi puncak perbesaran (Bab 13).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan untuk pemodelan kurva cahaya Paczyński (Bab 13). Sumber: [Paczynski1986] Paczyński (1986); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan magnifikasi bertanda $\mu_+ + \mu_- = 1$ untuk memperoleh kecerahan total mikrolensa, alih-alih menjumlahkan nilai mutlaknya.</p>

  </details>

  <details>
  <summary><h3>D. Massa terkurung dalam cincin Einstein dan ketidakpastian jarak</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana radius cincin Einstein teramati langsung mengukur massa proyeksi terkurung di dalam lingkaran $\theta_E$ tanpa asumsi keseimbangan dinamik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik persamaan radius Einstein untuk menaksir massa lensa beserta propagasi ketidakpastian jarak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan inversi massa: $M(&lt;\theta_E) = \frac{c^2}{4G}\frac{D_d D_s}{D_{ds}}\theta_E^2$</li>
    <li>Keunggulan metode lensing dibanding kurva rotasi (tak bergantung pada virialisasi atau asumsi isotropi orbit)</li>
    <li>Propagasi galat dari ketidakpastian $\theta_E$ (faktor 2) dan rasio jarak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa proyeksi terkurung ($M(&lt;\theta_E)$, kg atau $M_\odot$): total massa (baryon + materi gelap) di dalam silinder berjari-jari $R_E = D_d \theta_E$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi massa: (1) ukur radius cincin $\theta_E$ dari citra; (2) ukur $z_d$ dan $z_s$ lalu hitung $D_d, D_s, D_{ds}$ dalam model kosmologi acuan; (3) masukkan ke persamaan inversi; (4) taksir galat relatif $\frac{\sigma_M}{M} \approx \sqrt{4(\sigma_{\theta_E}/\theta_E)^2 + (\sigma_D/D)^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi lensa di $z_d = 0{,}5$ membentuk cincin Einstein $\theta_E = 1{,}20'' \pm 0{,}02''$ bagi sumber di $z_s = 2{,}0$ ($D_d = 1259, D_s = 1732, D_{ds} = 1165\,\text{Mpc}$), faktor $\frac{D_d D_s}{D_{ds}} = 1{,}872\,\text{Gpc}$, sehingga $M(&lt;\theta_E) \approx 10^{11}\,M_\odot \times (1{,}20/0{,}902)^2 \times 1{,}872 \approx 3{,}31\times 10^{11}\,M_\odot$. Kontribusi galat dari $\theta_E$ saja adalah $2\times (0{,}02/1{,}20) \approx 3{,}3\%$. Latihan: Hitung massa terkurung jika $\theta_E = 1{,}50''$ untuk pasangan jarak yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran massa profil luar $\theta_E$ membutuhkan pemodelan lensa terluas (Bab 9) dan <em>weak lensing</em> (Bab 11).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan massa terkurung pada studi kasus Abell 2218 (Bab 16). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan massa proyeksi silinder $M(&lt;\theta_E)$ dengan massa bola tiga dimensi $M_{\text{3D}}(&lt;R_E)$ tanpa koreksi kontribusi materi di depan dan belakang bidang lensa.</p>

  </details>

  <details>
  <summary><h3>E. Kapan pendekatan lensa titik gagal: transisi ke distribusi massa diperluas</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi kriteria fisik saat objek lensa tidak lagi dapat dimodelkan sebagai massa titik dan menuntut penggunaan profil SIS, SIE, atau NFW.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi rasio ukuran inti lensa terhadap radius Einstein untuk menentukan kecukupan model massa titik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan radius efektif galaksi ($R_{\text{eff}}$) atau radius inti gugus ($r_c$) terhadap $R_E$</li>
    <li>Mengapa bintang tunggal jauh lebih cocok sebagai massa titik dibanding galaksi atau gugus</li>
    <li>Gejala kegagalan model titik: prediksi separasi salah, absennya citra kuadrupel, dan rasio fluks menyimpang</li>
    <li>Pengantar kebutuhan shear eksternal ($\gamma_{\text{ext}}$) dan eliptisitas ($e$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius efektif ($R_{\text{eff}}$, kpc): radius proyeksi yang memuat separuh cahaya galaksi; rasio kekompakan ($R_{\text{eff}}/R_E$, tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelayakan model titik: (1) hitung radius fisik Einstein $R_E = D_d \theta_E$; (2) bandingkan dengan ukuran karakteristik lensa $R_{\text{lens}}$; (3) jika $R_{\text{lens}} / R_E \gtrsim 0{,}2$, model massa titik tidak akurat dan harus beralih ke model diperluas (Bab 9).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk bintang $1\,M_\odot$ pada $D_d = 4\,\text{kpc}$ dengan $\theta_E = 1{,}01\,\text{mas}$, $R_E = 4{,}04\,\text{AU} \approx 6{,}04\times 10^{11}\,\text{m}$, jauh lebih besar daripada $R_\odot = 6{,}96\times 10^8\,\text{m}$ (rasio $\approx 0{,}0012$), sehingga model titik sangat akurat. Sebaliknya, pada galaksi dengan $R_{\text{eff}} = 4\,\text{kpc}$ dan $R_E = 6\,\text{kpc}$, rasionya $0{,}67 &gt; 0{,}2$, sehingga profil diperluas wajib dipakai. Latihan: Evaluasi apakah planet Bumi di $D_d = 4\,\text{kpc}$ ($\theta_E \approx 1{,}75\,\mu\text{as}$) memenuhi syarat lensa titik.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail matematis profil diperluas dikerjakan penuh di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan alami menuju analisis permukaan kritis dan kaustik lensa umum (Bab 6). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus massa titik untuk memodelkan galaksi eliptis atau gugus yang memiliki citra kuadrupel (Einstein cross), yang mustahil dihasilkan lensa titik aksisimetris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Permukaan Kritis, Kaustik, dan Pembentukan Citra Ganda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah matriks Jacobian pemetaan lensa, nilai eigen tangensial dan radial, perbedaan kurva kritis (di bidang citra) versus kaustik (di bidang sumber), serta bagaimana penyeberangan kaustik memunculkan atau menghilangkan pasangan citra.</p>

  <details>
  <summary><h3>A. Matriks Jacobian pemetaan lensa dalam suku κ dan shear γ</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan turunan lokal persamaan lensa menjadi komponen pembesaran isotropik (konvergensi $\kappa$) dan distorsi anisotropik (shear $\gamma_1, \gamma_2$).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Jacobian $A(\vec{\theta})$ dari turunan kedua potensial lensa $\psi$ serta menghitung determinan dan jejaknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $A_{ij} = \frac{\partial \beta_i}{\partial \theta_j} = \delta_{ij} - \psi_{ij}$</li>
    <li>Ekspresi $\kappa = \frac{1}{2}(\psi_{11} + \psi_{22})$, $\gamma_1 = \frac{1}{2}(\psi_{11} - \psi_{22})$, dan $\gamma_2 = \psi_{12}$</li>
    <li>Bentuk baku matriks $A = \begin{pmatrix} 1 - \kappa - \gamma_1 &amp; -\gamma_2 \\ -\gamma_2 &amp; 1 - \kappa + \gamma_1 \end{pmatrix}$</li>
    <li>Hubungan determinan $\det A = (1-\kappa)^2 - \gamma^2$ dengan magnifikasi lokal $\mu = 1/\det A$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Shear kompleks ($\gamma = \gamma_1 + i\gamma_2$, tak berdimensi); amplitudo shear ($|\gamma| = \sqrt{\gamma_1^2 + \gamma_2^2}$); matriks Jacobian ($A$, pemetaan diferensial dari bidang citra ke bidang sumber).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) turunkan $\psi(\theta_1, \theta_2)$ dua kali untuk memperoleh $\psi_{11}, \psi_{22}, \psi_{12}$; (2) hitung $\kappa, \gamma_1, \gamma_2$; (3) susun matriks $A$; (4) hitung $\det A = (1-\kappa)^2 - (\gamma_1^2 + \gamma_2^2)$ dan $\mu = 1/\det A$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada titik pengamatan dengan $\kappa = 0{,}30$, $\gamma_1 = 0{,}20$, dan $\gamma_2 = 0{,}15$, amplitudo shear adalah $\gamma = \sqrt{0{,}04 + 0{,}0225} = 0{,}25$. Maka $\det A = (1-0{,}30)^2 - 0{,}25^2 = 0{,}49 - 0{,}0625 = 0{,}4275$, sehingga magnifikasi lokal $\mu = 1/0{,}4275 \approx +2{,}34$. Latihan: Hitung $\det A$ dan $\mu$ jika $\kappa = 0{,}60$ dan $|\gamma| = 0{,}50$, lalu tafsirkan arti tanda negatif pada $\mu$.</p>

  <h4>Batas Cakupan</h4>
  <p>Distorsi <em>flexion</em> orde ketiga tidak dibahas dalam formulasi dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin hitung utama bagi Bab 6.B–6.E, Bab 7 (magnifikasi), dan Bab 11 (weak lensing). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap $\mu$ selalu positif atau melupakan suku shear saat menghitung magnifikasi di luar inti galaksi ($\kappa$ bisa kecil sementara $\gamma$ besar).</p>

  </details>

  <details>
  <summary><h3>B. Nilai eigen tangensial dan radial serta orientasi peregangan citra</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara geometris bagaimana dua nilai eigen matriks Jacobian menentukan faktor peregangan elips sepanjang sumbu tangensial dan radial.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\lambda_t = 1 - \kappa - \gamma$ dan $\lambda_r = 1 - \kappa + \gamma$ serta memprediksi arah peregangan busur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagonalisasi matriks $A$ ke sumbu utama lokal</li>
    <li>Eigenvalue tangensial $\lambda_t = 1 - \kappa - \gamma$ dan radial $\lambda_r = 1 - \kappa + \gamma$</li>
    <li>Busur tangensial terbentuk di dekat $\lambda_t = 0$, sedangkan busur radial di dekat $\lambda_r = 0$</li>
    <li>Rasio sumbu elips citra bagi sumber bulat kecil: $q = |\lambda_r / \lambda_t|$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai eigen tangensial ($\lambda_t$) dan radial ($\lambda_r$); rasio sumbu ($q$, tak berdimensi); faktor peregangan lokal ($1/|\lambda_t|$ tangensial, $1/|\lambda_r|$ radial).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah prediksi bentuk citra: (1) hitung $\lambda_t = 1 - \kappa - \gamma$ dan $\lambda_r = 1 - \kappa + \gamma$; (2) bandingkan magnitudo keduanya; (3) arah peregangan terbesar selalu mengikuti eigenvalue dengan nilai mutlak terkecil; (4) hitung rasio sumbu $q = \max(|\lambda_r/\lambda_t|, |\lambda_t/\lambda_r|)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di dekat kurva kritis tangensial suatu gugus dengan $\kappa = 0{,}55$ dan $\gamma = 0{,}40$, diperoleh $\lambda_t = 1 - 0{,}55 - 0{,}40 = 0{,}05$ dan $\lambda_r = 1 - 0{,}55 + 0{,}40 = 0{,}85$. Galaksi bundar kecil akan diregangkan tangensial $1/0{,}05 = 20$ kali dan radial $1/0{,}85 \approx 1{,}18$ kali, menghasilkan busur tipis dengan rasio sumbu $q = 0{,}85/0{,}05 = 17:1$. Latihan: Hitung peregangan dan rasio sumbu bila $\kappa = 0{,}80$ dan $\gamma = 0{,}25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sumber yang cukup kecil dibanding skala perubahan $\kappa$ dan $\gamma$ (limit <em>local linear mapping</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik mengapa busur raksasa pada Abell 2218 (Bab 16) melingkari pusat massa secara tangensial. Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peregangan tangensial dan radial sama besar ketika $\kappa$ mendekati 1; shear $\gamma$ inilah yang memecah kesimetrian tersebut.</p>

  </details>

  <details>
  <summary><h3>C. Kurva kritis di bidang citra dan kurva kaustik di bidang sumber</h3></summary>

  <p><strong>Catatan:</strong> Membedakan lokus magnifikasi tak terhingga di bidang langit teramati (kurva kritis) dengan proyeksi balikannya di bidang sumber (kaustik).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kurva kritis tangensial dan radial dari persamaan lensa ke kaustik berbentuk <em>diamond</em> (astroid) dan oval.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kurva kritis sebagai himpunan titik $\vec{\theta}$ dengan $\det A(\vec{\theta}) = 0$</li>
    <li>Definisi kaustik sebagai citra kurva kritis di bidang sumber melalui $\vec{\beta} = \vec{\theta} - \vec{\alpha}(\vec{\theta})$</li>
    <li>Topologi klasik lensa eliptis: kaustik tangensial berbentuk <em>diamond</em> (4 <em>cusp</em> + 4 <em>fold</em>) dan kaustik radial berbentuk oval halus</li>
    <li>Penggunaan kaustik sebagai pemisah wilayah jumlah citra (1, 3, atau 5 citra)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kritis: garis di bidang citra ($\vec{\theta}$) tempat $\mu \to \infty$; kaustik: garis di bidang sumber ($\vec{\beta}$) tempat jumlah citra berubah; titik <em>fold</em> (segmen halus) dan titik <em>cusp</em> (ujung tajam kaustik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) selesaikan $\lambda_t(\vec{\theta}) = 0$ untuk kurva kritis tangensial dan $\lambda_r(\vec{\theta}) = 0$ untuk radial; (2) petakan tiap titik $\vec{\theta}_c$ ke bidang sumber via persamaan lensa untuk menggambar kaustik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk lensa aksisimetris <em>singular isothermal sphere</em> (SIS) dengan $\alpha = \theta_E$, diketahui $\kappa = \gamma = \theta_E/(2\theta)$, sehingga $\lambda_t = 1 - \theta_E/\theta$ dan $\lambda_r = 1$. Kurva kritis tangensial adalah lingkaran $\theta = \theta_E$, tetapi peta kaustiknya runtuh ke satu titik tunggal $\beta = 0$. Saat eliptisitas $\epsilon$ ditambahkan (model SIE), titik ini melebar menjadi kaustik <em>diamond</em> berujung empat. Latihan: Jelaskan mengapa pada model SIS murni tidak ada kurva kritis radial.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori singularitas katastrofi umum (Whitney) hanya diringkas secara operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci memahami munculnya 4 citra Einstein cross (Bab 8) dan kurva cahaya biner (Bab 14). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Blandford1986] Blandford &amp; Narayan (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut garis melengkung tempat busur raksasa muncul di foto Hubble sebagai "kaustik"; secara tepat lokus di foto citra adalah <em>kurva kritis</em>.</p>

  </details>

  <details>
  <summary><h3>D. Konfigurasi lipatan (fold) dan ujung (cusp) saat sumber melintasi kaustik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perubahan jumlah citra (+2 atau -2) saat posisi sumber menyeberangi batas kaustik serta pola simetri magnifikasi khas <em>fold</em> dan <em>cusp</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali konfigurasi citra <em>fold arc</em> (pasangan terang berdekatan) dan <em>cusp arc</em> (tiga citra sejajar melengkung) pada pengamatan galaksi/gugus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum perubahan jumlah citra: setiap penyeberangan kaustik menciptakan atau memusnahkan sepasang citra berlawanan paritas</li>
    <li>Konfigurasi <em>fold</em>: dua citra hampir sama terang di sisi berlawanan kurva kritis ($\mu_1 + \mu_2 \approx 0$)</li>
    <li>Konfigurasi <em>cusp</em>: tiga citra berdekatan yang memenuhi relasi magnifikasi $\mu_1 + \mu_2 + \mu_3 \approx 0$ bagi lensa halus</li>
    <li>Penggunaan anomali relasi fluks <em>cusp/fold</em> untuk mendeteksi substruktur halo materi gelap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Relasi jumlah <em>cusp</em> ($R_{\text{cusp}} = \frac{|\mu_1 + \mu_2 + \mu_3|}{|\mu_1| + |\mu_2| + |\mu_3|}$): indikator kehalusan profil massa lensa; bernilai mendekati nol jika sumber tepat di dekat <em>cusp</em> lensa halus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi konfigurasi: (1) periksa geometri sudut tiga atau dua citra paling terang pada lensa kuadrupel; (2) ukur fluks ketiganya dengan memperhatikan paritas (citra tengah berlawanan tanda dengan dua pengapitnya); (3) hitung $R_{\text{cusp}}$ untuk mendeteksi potensi perturbasi substruktur kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah lensa kuadrupel <em>cusp</em> memiliki tiga citra berdekatan dengan magnifikasi relatif (dalam fluks ternormalisasi) $F_1 = 0{,}95$ ($+$), $F_2 = 1{,}85$ ($-$), dan $F_3 = 0{,}92$ ($+$). Nilai $R_{\text{cusp}} = \frac{|0{,}95 - 1{,}85 + 0{,}92|}{0{,}95 + 1{,}85 + 0{,}92} = \frac{0{,}02}{3{,}72} \approx 0{,}0054$, sangat konsisten dengan potensi makro halus. Latihan: Hitung $R_{\text{cusp}}$ jika fluks citra tengah meredup menjadi $1{,}10$ akibat substruktur lokal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan kuantitatif anomali substruktur <em>cold dark matter</em> dibatasi sebagai aplikasi pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan klasifikasi busur S1/S2 pada Abell 2218 (Bab 16). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh 4 citra pada Einstein cross harus selalu memiliki kecerahan yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Batasan magnifikasi sumber berhingga di dekat kaustik</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa singularitas magnifikasi $\mu \to \infty$ di kurva kritis teredam oleh ukuran sudut sumber fisik $\theta_s$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas atas magnifikasi sumber berjari-jari sudut $R_s/D_s$ ketika melintasi kaustik <em>fold</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan titik sumber ideal versus cakram sumber berhingga (<em>finite-source effect</em>)</li>
    <li>Skala magnifikasi puncak di dekat <em>fold</em>: $\mu_{\max} \propto (\theta_s)^{-1/2}$</li>
    <li>Konsekuensi observasional pada bintang individu terlensa di pergeseran merah tinggi (mis. Icarus/Earendel)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran sudut sumber ($\theta_s = R_s/D_s$, rad); jarak sudut ke kaustik ($\Delta\beta$, rad); magnifikasi rata-rata fluks terintegrasi atas luas permukaan sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pendekatan di dekat kaustik <em>fold</em>: untuk jarak tegak lurus $y = \Delta\beta &gt; 0$ di sisi terang, $\mu(y) \approx \mu_0 / \sqrt{y}$. Rata-rata atas sumber seragam berdiameter $2\theta_s$ yang menyinggung kaustik memberi puncak $\mu_{\max} \approx C \theta_s^{-1/2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi latar berdiameter $\theta_s = 0{,}04''$ memberi magnifikasi puncak $\mu_{\max} = 20$ saat menyentuh kaustik gugus, maka sebuah daerah pembentuk bintang kompak berdiameter $\theta_s = 0{,}0004''$ (100 kali lebih kecil) di titik yang sama dapat diperbesar sekitar $20 \times \sqrt{100} = 200$ kali. Latihan: Taksir perbandingan puncak magnifikasi antara kuasar ($R \sim 10^{14}\,\text{m}$) dan bintang raksasa ($R \sim 10^{11}\,\text{m}$) pada kaustik yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Distribusi kecerahan cakram (<em>limb darkening</em>) lanjutan dibahas singkat pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis formalisme dasar Bab 1–6 sebelum memasuki magnifikasi &amp; paritas (Bab 7) serta morfologi cincin (Bab 8). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan magnifikasi tak terhingga hasil rumus titik pada bintang berhingga atau mengklaim galaksi diperbesar sejuta kali pada <em>fold</em> gugus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Magnifikasi Gravitasi, Konservasi Kecerahan Permukaan, dan Paritas Citra</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan hukum konservasi kecerahan permukaan spesifik (Teorema Liouville) pada lensa gravitasi, mengapa magnifikasi selalu muncul lewat pelebaran sudut ruang, klasifikasi paritas citra, serta efek bias seleksi magnifikasi (<em>magnification bias</em>) pada survei galaksi.</p>

  <details>
  <summary><h3>A. Konservasi kecerahan permukaan I_ν dan mengapa magnifikasi memperluas sudut ruang</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara konseptual bahwa lensa gravitasi tidak menciptakan foton baru atau menaikkan suhu kecerahan sumber.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa peningkatan fluks total semata-mata berasal dari pembesaran sudut ruang tampak $\Delta\Omega$ dengan $I_\nu$ tetap konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konservasi intensitas spesifik $I_\nu / \nu^3$ menurut teorema Liouville (tanpa perubahan frekuensi akibat lensing statis)</li>
    <li>Hubungan fluks total $F_\nu = \int I_\nu\,d\Omega$ sehingga $F_{\text{obs}}/F_0 = \Omega_{\text{obs}}/\Omega_0 = |\mu|$</li>
    <li>Konsekuensi bahwa galaksi terlensa tampak lebih besar sekaligus lebih terang tetapi warna permukaannya sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas spesifik ($I_\nu$, $\text{W m}^{-2}\,\text{Hz}^{-1}\,\text{sr}^{-1}$): kecerahan permukaan per satuan sudut ruang; sudut ruang ($\Omega$, sr): area angular tampak citra di langit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kecerahan permukaan: (1) ukur fluks terintegrasi $F$ dan luas angular $\Omega$ dari citra busur terlensa; (2) hitung $I = F/\Omega$; (3) bandingkan dengan kecerahan permukaan citra tandingan (counter-image) yang berasal dari sumber sama pada redshift identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi latar seluas $\Omega_0 = 0{,}08\,\text{arcsec}^2$ memiliki magnitudo tampak $m_0 = 26{,}0$ dan dilensakan dengan $|\mu| = 10$, maka luas sudut citranya melebar menjadi $\Omega = 0{,}80\,\text{arcsec}^2$ dan fluksnya naik 10 kali sehingga $m = 26{,}0 - 2{,}5\log_{10}(10) = 23{,}5\,\text{mag}$. Kecerahan permukaan tetap $26{,}0 + 2{,}5\log_{10}(0{,}08) \approx 23{,}26\,\text{mag/arcsec}^2$. Latihan: Tentukan magnitudo total dan luas angular baru bila sumber yang sama mengalami $|\mu| = 25$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan efek <em>Tolman dimming</em> akibat ekspansi kosmik karena pergeseran merah sumber tetap sama antar-citra.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemisahan antara perbesaran fluks dan peregangan busur di Bab 7.B serta efek teleskop alami Abell 2218 (Bab 16). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan lensa gravitasi membuat setiap piksel permukaan galaksi menjadi lebih terang per detik busur kuadrat.</p>

  </details>

  <details>
  <summary><h3>B. Tanda determinan Jacobian dan klasifikasi paritas citra (I, II, III)</h3></summary>

  <p><strong>Catatan:</strong> Mengelompokkan citra lensa menjadi tipe I (minimum), tipe II (titik pelana), dan tipe III (maksimum) berdasarkan nilai eigen matriks Jacobian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan paritas dan sifat pencerminan tiap citra lensa dari pasangan tanda $(\lambda_t, \lambda_r)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe I (minimum Fermat): $\lambda_t &gt; 0, \lambda_r &gt; 0 \Rightarrow \det A &gt; 0$ (paritas positif, orientasi tetap)</li>
    <li>Tipe II (pelana Fermat): $\lambda_t$ dan $\lambda_r$ berlawanan tanda $\Rightarrow \det A &lt; 0$ (paritas negatif, terbalik cermin)</li>
    <li>Tipe III (maksimum Fermat): $\lambda_t &lt; 0, \lambda_r &lt; 0 \Rightarrow \det A &gt; 0$ (paritas positif, diputar $180^\circ$)</li>
    <li>Bukti sifat <em>demagnification</em> citra pusat tipe III versus citra minimum tipe I yang selalu diperbesar ($\mu_I \ge 1$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paritas citra ($\text{sgn}(\det A) = \pm 1$): indikator orientasi tangan kanan/kiri struktur asimetris galaksi sumber; matriks Hessian potensial Fermat ($\nabla^2 \tau = A$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur klasifikasi: (1) hitung $\lambda_t$ dan $\lambda_r$ di posisi citra; (2) periksa pasangan tanda $(+,+) \to$ Tipe I, $(-,+)$ atau $(+,-) \to$ Tipe II, $(-,-) \to$ Tipe III; (3) periksa fitur asimetris galaksi (mis. lengan spiral) untuk mengonfirmasi pembalikan cermin pada Tipe II.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada suatu model lensa, citra A berada di $\lambda_t = 0{,}6, \lambda_r = 0{,}9$ ($\det A = +0{,}54$, $\mu = +1{,}85$, Tipe I, tiba paling awal), sedangkan citra B berada di $\lambda_t = -0{,}5, \lambda_r = 0{,}8$ ($\det A = -0{,}40$, $\mu = -2{,}50$, Tipe II, terbalik cermin, tiba belakangan). Latihan: Klasifikasikan citra dengan $\lambda_t = -1{,}2$ dan $\lambda_r = -0{,}8$ serta hitung magnifikasinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis ini mengasumsikan lensa tipis tunggal; <em>multi-plane</em> dapat menghasilkan variasi titik pelana lebih kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari urutan waktu tiba kuasar pada Bab 15 (<em>time-delay cosmography</em>). Sumber: [Blandford1986] Blandford &amp; Narayan (1986); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira tanda negatif pada magnifikasi $\mu$ berarti citra menjadi redup atau kehilangan foton; tanda negatif hanya menyatakan inversi paritas.</p>

  </details>

  <details>
  <summary><h3>C. Bias magnifikasi (magnification bias) dalam survei fluks terbatas</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kompetisi antara kenaikan kecerahan sumber latar ($|\mu|$) dan pengenceran kerapatan sudut ($1/|\mu|$) akibat pelebaran ruang pandang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penguatan jumlah galaksi teramati $q_{\text{bias}} = |\mu|^{\alpha - 1}$ untuk kemiringan fungsi luminositas tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum pencacahan kumulatif sumber $N(&gt;F) \propto F^{-\alpha}$</li>
    <li>Persaingan efek: galaksi redup terangkat melampaui ambang survei ($\times |\mu|^\alpha$) melawan dilusi luas langit ($\times |\mu|^{-1}$)</li>
    <li>Kondisi penguatan positif ($\alpha &gt; 1$), netral ($\alpha = 1$), dan deplesi jumlah sumber ($\alpha &lt; 1$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kemiringan fungsi luminositas kumulatif ($\alpha$, tak berdimensi); ambang fluks survei ($F_{\text{lim}}$, Jy atau mag); rasio kerapatan teramati ($n_{\text{obs}}/n_0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi bias: (1) tentukan kemiringan lokal $\alpha = -\frac{d\ln N(&gt;F)}{d\ln F}$ pada batas fluks survei; (2) hitung faktor bias $n_{\text{obs}}/n_0 = |\mu|^{\alpha - 1}$; (3) tafsirkan apakah wilayah bermagnifikasi tinggi justru memperlihatkan kelebihan atau kekurangan populasi galaksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk galaksi latar redup pada survei optik dalam dengan $\alpha = 0{,}6$ di wilayah bermagnifikasi $|\mu| = 4$, rasio jumlah teramati adalah $4^{0{,}6-1} = 4^{-0{,}4} \approx 0{,}574$ (terjadi <em>depletion</em>!). Sebaliknya, bagi kuasar terang atau galaksi submilimeter langka dengan $\alpha = 2{,}5$, diperoleh $4^{1{,}5} = 8{,}0$ kali lebih banyak objek terdeteksi. Latihan: Hitung faktor bias jika $|\mu| = 5$ dan $\alpha = 1{,}8$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bentuk kurva fungsi luminositas Schechter lengkap dari pengamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa gugus Abell 2218 (Bab 16) sangat efisien menemukan galaksi submilimeter dan galaksi $z &gt; 6$ yang langka. Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan secara serampangan bahwa wilayah di belakang gugus lensa selalu menampilkan kepadatan galaksi lebih tinggi untuk semua batas kecerahan.</p>

  </details>

  <details>
  <summary><h3>D. Magnifikasi rata-rata alam semesta dan teorema konservasi fluks</h3></summary>

  <p><strong>Catatan:</strong> Mengkaji mengapa rata-rata magnifikasi atas seluruh bola langit tetap bernilai 1 meskipun daerah terpencil mengalami penguatan besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan implikasi sebaran probabilitas magnifikasi $P(\mu)$ terhadap analisis standar lilin supernova Ia.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum konservasi foton global: $\langle \mu \rangle = 1$ pada rata-rata seluruh arah langit</li>
    <li>Bentuk asimetris distribusi $P(\mu)$: puncak sedikit di bawah 1 (<em>demagnified lines of sight</em>) dan ekor panjang ke $\mu \gg 1$</li>
    <li>Pengaruh dispersi magnifikasi lensa lemah terhadap ketidakpastian jarak supernova Ia pada $z &gt; 1$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekor probabilitas tinggi ($P(&gt;\mu) \propto \mu^{-3}$ untuk strong lensing); varians konvergensi garis pandang ($\sigma_\kappa^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran sebaran magnitudo supernova Ia dari lensa lemah: (1) gunakan aproksimasi $\mu \approx 1 + 2\kappa$; (2) konversi ke sebaran magnitudo $\sigma_m \approx \frac{5}{\ln 10} \sigma_\kappa \approx 2{,}17\,\sigma_\kappa$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sepanjang garis pandang ke supernova Ia di $z = 1{,}2$ terjadi dispersi konvergensi lensa lemah $\sigma_\kappa = 0{,}04$, maka tambahan sebaran magnitudo acaknya adalah $\sigma_m \approx 2{,}17 \times 0{,}04 \approx 0{,}087\,\text{mag}$, sebanding dengan galat intrinsik supernova terstandarisasi ($\sim 0{,}10$–$0{,}15\,\text{mag}$). Latihan: Hitung tambahan dispersi magnitudo bila $\sigma_\kappa = 0{,}06$.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan penuh spektrum daya materi non-linear diserahkan ke Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat lokal strong lensing ke efek statistik kosmologi <em>weak lensing</em> (Bab 11–12). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mayoritas objek kosmologis di alam semesta diperbesar; justru sebagian besar garis pandang melintasi <em>void</em> dan sedikit mengalami <em>demagnification</em>.</p>

  </details>

  <details>
  <summary><h3>E. Degenerasi lembar massa (Mass-Sheet Degeneracy / MSD)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan transformasi invariansi paling penting dalam lensa gravitasi yang meninggalkan posisi citra tetap sama namun mengubah magnifikasi dan tunda waktu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan transformasi <em>mass-sheet</em> $\kappa_\lambda = \lambda\kappa + (1-\lambda)$ dan menghitung dampaknya terhadap $\mu$ serta $H_0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi transformasi MST: $\kappa_\lambda(\vec{\theta}) = \lambda\kappa(\vec{\theta}) + (1-\lambda)$ dan $\vec{\beta}_\lambda = \lambda\vec{\beta}$</li>
    <li>Invariansi posisi citra $\vec{\theta}$ dan rasio magnifikasi antar-citra</li>
    <li>Perubahan magnifikasi absolut $\mu_\lambda = \mu / \lambda^2$ dan tunda waktu $\Delta t_\lambda = \lambda \Delta t$</li>
    <li>Peran pengukuran dispersi kecepatan bintang galaksi lensa untuk mematahkan degenerasi MSD</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter skala <em>mass-sheet</em> ($\lambda$, tak berdimensi); konvergensi latar seragam ($\kappa_{\text{ext}} = 1 - \lambda$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi dampak MSD: (1) ketahui nilai $\kappa_{\text{ext}}$ di lingkungan sekitar lensa; (2) hitung $\lambda = 1 - \kappa_{\text{ext}}$; (3) koreksi magnifikasi $\mu_{\text{benar}} = \mu_{\text{model}} / \lambda^2$ dan koreksi konstanta Hubble $H_{0,\text{benar}} = (1 - \kappa_{\text{ext}}) H_{0,\text{model}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu model lensa kuasar mengabaikan massa gugus latar depan yang memberi $\kappa_{\text{ext}} = +0{,}05$ ($\lambda = 0{,}95$), dan model tersebut memprediksi $H_{0,\text{model}} = 74{,}0\,\text{km s}^{-1}\,\text{Mpc}^{-1}$, maka nilai terkoreksinya adalah $H_{0,\text{benar}} = 0{,}95 \times 74{,}0 = 70{,}3\,\text{km s}^{-1}\,\text{Mpc}^{-1}$ (pergeseran $5\%$!). Sementara magnifikasi absolutnya berubah sebesar $1/0{,}95^2 \approx 1{,}108$ (+10,8%). Latihan: Hitung pergeseran $H_0$ jika $\kappa_{\text{ext}} = -0{,}03$ (<em>void</em> sepanjang garis pandang).</p>

  <h4>Batas Cakupan</h4>
  <p>Model hierarkis Bayesian MSD penuh dibahas pada konteks TDCOSMO di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu konsep kritis terpenting bagi Bab 15 (TDCOSMO) dan Bab 16 (kalibrasi massa Abell 2218). Sumber: [Birrer2020] Birrer et al. (2020); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap jumlah citra ganda dan rasio fluks saja sudah cukup menentukan magnifikasi absolut dan $H_0$ secara unik tanpa menguji degenerasi <em>mass-sheet</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Cincin Einstein, Salib Einstein, dan Busur Raksasa</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji morfologi klasik strong lensing yang paling ikonik: cincin Einstein penuh dan parsial, kuadrupel simetris (<em>Einstein cross</em>), serta busur raksasa (<em>giant arcs</em>) pada gugus galaksi, lengkap dengan kriteria klasifikasi observasional.</p>

  <details>
  <summary><h3>A. Kondisi pembentukan cincin Einstein penuh dan parsial</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan derajat keselarasan sumber-lensa-pengamat yang diperlukan untuk membentuk cincin sempurna dibandingkan busur ganda.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sumber atau offset maksimum agar busur tangensial menyambung menjadi cincin Einstein penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keselarasan sumbu ($\beta \approx 0$) dan kesimetrian potensial lensa</li>
    <li>Pengaruh ukuran sudut galaksi sumber $\theta_s$ terhadap lebar radial cincin ($\Delta\theta_r \approx \theta_s / |\lambda_r|$)</li>
    <li>Pengaruh eliptisitas kecil terhadap pergeseran cincin menjadi empat busur yang hampir menyambung</li>
    <li>Contoh ikonik seperti cincin optik B1938+666 dan cincin survei SLACS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius cincin ($\theta_E$); tebal radial cincin ($\Delta\theta_r$); rasio offset keselarasan ($\beta/\theta_s$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi cincin: (1) periksa syarat penyambungan $\beta \lesssim \theta_s$ untuk sumber diperluas; (2) untuk profil SIS ($\lambda_r = 1$), lebar radial cincin sama dengan diameter sudut sumber; (3) estimasi eliptisitas lensa dari variasi kecerahan azimuthal di sepanjang cincin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah galaksi latar berdiameter $\theta_s = 0{,}25''$ berada tepat di belakang galaksi SIS dengan $\theta_E = 1{,}20''$ ($\beta = 0$). Cincin Einstein penuh akan muncul pada radius $1{,}20''$ dengan lebar radial $\approx 0{,}25''$. Keliling cincinnya $2\pi(1{,}20'') = 7{,}54''$, sehingga luas sudutnya $\approx 7{,}54 \times 0{,}25 = 1{,}885\,\text{arcsec}^2$, dibanding luas sumber $\pi(0{,}125)^2 = 0{,}0491\,\text{arcsec}^2$ — memberi magnifikasi total $|\mu| \approx 38{,}4$. Latihan: Taksir magnifikasi cincin penuh jika $\theta_E = 1{,}80''$ dan $\theta_s = 0{,}30''$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pemodelan piksel sumber ter-dekonvolusi dengan perangkat lunak tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan hasil radius Einstein Bab 5 dengan pengamatan SLACS (Bab 10). Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap cincin Einstein hanya terbentuk untuk sumber titik yang berada tepat dengan ketelitian nol mutlak di belakang pusat lensa.</p>

  </details>

  <details>
  <summary><h3>B. Salib Einstein (Einstein Cross) Q2237+0305 dan geometri kuadrupel</h3></summary>

  <p><strong>Catatan:</strong> Membedah kasus nyata kuasar Q2237+0305 yang dipecah menjadi empat citra oleh inti galaksi spiral dekat Huchra's Lens.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa lensa bereliptisitas sedang dengan sumber dekat pusat kaustik <em>diamond</em> selalu menghasilkan empat citra terang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat fisik sistem Q2237+0305: lensa spiral pada $z_d = 0{,}0394$ dan kuasar latar pada $z_s = 1{,}695$</li>
    <li>Separasi empat citra sekitar $\sim 1{,}6$–$1{,}8''$ yang sangat kecil akibat dekatnya jarak lensa</li>
    <li>Konfigurasi silang empat citra: dua Tipe I (minimum) dan dua Tipe II (pelana) di sekitar inti</li>
    <li>Tunda waktu sangat pendek ($\sim$ beberapa jam hingga $&lt;1$ hari) sehingga variabilitas cepat sering berasal dari mikrolensa bintang dalam galaksi lensa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi <em>quad</em> (kuadrupel): empat citra terang dari sumber kompak di dalam kaustik <em>diamond</em>; mikrolensa ekstragalaktik: variasi kecerahan satu citra akibat bintang-bintang di galaksi lensa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi <em>quad</em>: (1) ukur jarak angular keempat citra dari pusat galaksi lensa; (2) periksa simetri posisi relatif terhadap sumbu utama elips galaksi (sumbu mayor dan minor); (3) konfirmasi pergeseran merah spektral identik pada keempat citra.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk Q2237+0305 ($z_d = 0{,}0394, D_d \approx 160\,\text{Mpc}$), radius Einstein $\theta_E \approx 0{,}90''$ setara radius fisik hanya $R_E = D_d \theta_E \approx 0{,}70\,\text{kpc}$ di inti bulge galaksi! Karena jalurnya tepat melintasi bintang padat bulge ($\kappa_* \sim 0{,}4$–$0{,}6$), kerapatan optik mikrolensa sangat tinggi. Latihan: Jika $z_d$ digeser ke $z_d = 0{,}5$ ($D_d \approx 1259\,\text{Mpc}$) dengan $\theta_E$ yang sama, berapa radius fisik $R_E$ dalam kpc?</p>

  <h4>Batas Cakupan</h4>
  <p>Pemisahan kurva cahaya mikrolensa bintang versus variabilitas intrinsik kuasar dirinci secara umum di Bab 13 dan 15.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan kaustik <em>diamond</em> (Bab 6.C) dan <em>SN Refsdal</em> (Bab 15.D). Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keempat citra Einstein Cross merupakan empat galaksi terpisah yang kebetulan membentuk pola simetris.</p>

  </details>

  <details>
  <summary><h3>C. Busur raksasa (giant arcs) dan kriteria rasio panjang-lebar</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mekanisme terbentuknya busur tipis memanjang di sekitar inti gugus galaksi dan standar statistik pendeteksiannya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kriteria rasio panjang-terhadap-lebar ($L/W \ge 10$) dan membedakan busur <em>fold</em>, <em>cusp</em>, dan radial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisis busur tangensial: galaksi latar kecil melintasi dekat kurva kritis tangensial gugus</li>
    <li>Kriteria klasik busur raksasa: rasio panjang terhadap lebar $L/W \ge 10$ (atau $\ge 7$ pada sebagian katalog)</li>
    <li>Busur radial yang terbentuk dekat pusat inti ketika profil massa lebih datar dari SIS</li>
    <li>Penggunaan statistik jumlah busur raksasa sebagai uji populasi gugus $\Lambda$CDM</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio panjang-lebar ($L/W$, tak berdimensi): ukuran pemanjangan busur; <em>arclet</em>: busur pendek dengan distorsi menengah ($L/W \approx 3$–$7$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi busur: (1) ukur panjang busur $L$ sepanjang kelengkungan dan lebar melintang $W$ setelah koreksi PSF; (2) hitung $L/W$; (3) periksa arah kelengkungan terhadap pusat distribusi cahaya/massa gugus (busur tangensial selalu melingkari pusat massa).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi latar yang aslinya berdiameter $0{,}30''$ menghasilkan busur melengkung sepanjang $L = 6{,}2''$ dengan lebar efektif terkoreksi PSF $W = 0{,}35''$, maka $L/W = 17{,}7 \ge 10$ sehingga resmi terklasifikasi sebagai busur raksasa tangensial. Perkiraan magnifikasi kasar adalah $\sim L/0{,}30 \approx 20{,}7$. Latihan: Tentukan apakah citra melengkung sepanjang $3{,}0''$ dengan lebar $0{,}6''$ masuk kategori <em>giant arc</em> ($L/W \ge 10$) atau <em>arclet</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma deteksi busur otomatis berbasis pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam inventarisasi busur Abell 2218 (Bab 16) dan JWST SMACS 0723 (Bab 18). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Kneib1996] Kneib et al. (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung lebar busur $W$ langsung dari citra darat tanpa mengoreksi pelebaran PSF seeing, sehingga meremehkan nilai intrinsik $L/W$.</p>

  </details>

  <details>
  <summary><h3>D. Citra tandingan (counter-image) dan verifikasi pemodelan gugus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa sebagian besar busur ganda selalu memiliki citra tandingan lebih redup di sisi berlawanan gugus dan perannya dalam mengunci model massa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan keberadaan dan lokasi <em>counter-image</em> untuk menyingkirkan degenerasi geometri model lensa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri pasangan citra ganda/rangkap tiga: dua citra dekat kurva kritis dan satu <em>counter-image</em> di luar sisi berlawanan</li>
    <li>Penggunaan <em>counter-image</em> untuk membatasi jumlah derajat kebebasan model ($2(n-1)$ kendala per sistem)</li>
    <li>Contoh sistem multi-citra S1 (7 citra) dan S2 (4 komponen rangkap tiga) di Abell 2218</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Citra tandingan (<em>counter-image</em>): citra pasangan yang dipetakan dari sumber sama ke sisi lain bidang lensa; jumlah kendala pemodelan: $2(n - 1)$ koordinat untuk $n$ citra teramati dari satu sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung kendala pemodelan: (1) identifikasi satu sistem multi-citra dengan $n$ citra terkonfirmasi; (2) tiap citra memberi 2 koordinat $(x, y)$, namun posisi sumber asli $(\beta_x, \beta_y)$ merupakan 2 parameter bebas yang tak diketahui; (3) total kendala bebas independen adalah $2n - 2 = 2(n-1)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk sistem S1 di Abell 2218 ($z = 0{,}702$) dengan $n = 7$ citra teridentifikasi (data ACS/HST), jumlah kendala posisional independen yang diberikan oleh sistem tunggal itu adalah $2(7 - 1) = 12$ kendala. Jika digabung dengan 4 komponen sistem S2 ($n = 3$ masing-masing), diperoleh tambahan $4 \times 2(3-1) = 16$ kendala. Latihan: Hitung jumlah kendala independen yang tersedia jika sebuah gugus memiliki 5 sistem citra rangkap tiga ($n = 3$) dan 2 sistem citra rangkap lima ($n = 5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi numerik minimisasi $\chi^2$ bidang citra versus bidang sumber diringkas secara konseptual di Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani morfologi busur ke rekonstruksi massa gugus Abell 2218 (Bab 16). Sumber: [Kneib1996] Kneib et al. (1996); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pencarian <em>counter-image</em> sehingga salah menafsirkan satu galaksi memanjang tepi (<em>edge-on spiral</em>) sebagai busur lensa gravitasi.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan lensa galaksi (arcsec) versus lensa gugus (puluhan arcsec)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan skala sudut, struktur substruktur, dan sensitivitas kosmologis antara sistem cincin galaksi tunggal dan gugus raksasa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis lensa yang optimal (galaksi vs gugus) untuk tujuan astrofisika tertentu: pengukuran $H_0$, profil halo bintang, atau deteksi galaksi $z &gt; 7$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala angular: $\theta_E \sim 0{,}5$–$2''$ (galaksi tunggal) versus $10$–$50''$ (gugus galaksi)</li>
    <li>Kerumitan potensial: dominan eliptis mulus (galaksi) versus bimodal + banyak subhalo galaksi anggota (gugus)</li>
    <li>Daya teleskop alami: gugus mampu memperbesar galaksi sangat jauh ($z \gtrsim 6$–$10$) hingga berpuluh kali lipat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala dispersi kecepatan ($\sigma_v$, km/s): $\sim 200$–$300\,\text{km/s}$ (galaksi eliptis) versus $\sim 800$–$1500\,\text{km/s}$ (gugus galaksi kaya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perbandingan cepat dengan skala SIS $\theta_E \propto \sigma_v^2$: jika dispersi kecepatan gugus 5 kali lebih besar dari galaksi eliptis, maka radius Einsteinnya sekitar $5^2 = 25$ kali lebih besar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Galaksi eliptis dengan $\sigma_v = 250\,\text{km/s}$ dan $D_{ds}/D_s = 0{,}5$ memberi $\theta_E \approx 0{,}90''$. Sebuah gugus galaksi kaya dengan $\sigma_v = 1250\,\text{km/s}$ pada geometri jarak serupa menghasilkan $\theta_E \approx 0{,}90'' \times (1250/250)^2 = 22{,}5''$. Latihan: Taksir radius Einstein gugus berdispersi kecepatan $1000\,\text{km/s}$ pada $D_{ds}/D_s = 0{,}7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perbandingan parameter dasar, bukan katalog lengkap survei SLACS atau Frontier Fields.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan sebelum mempelajari model massa analitik di Bab 9. Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Narayan1996] Narayan &amp; Bartelmann (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan inti gugus galaksi kaya menggunakan satu komponen SIE tunggal seolah-olah sesederhana galaksi eliptis terisolasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Model Massa Lensa Analitik: SIS, SIE, dan Profil NFW</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tiga profil massa standar yang paling luas dipakai dalam pemodelan lensa gravitasi galaksi dan gugus: <em>Singular Isothermal Sphere</em> (SIS), <em>Singular Isothermal Ellipsoid</em> (SIE), dan profil halo materi gelap <em>Navarro–Frenk–White</em> (NFW).</p>

  <details>
  <summary><h3>A. Singular Isothermal Sphere (SIS) dan kurva rotasi datar</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan profil rapat permukaan, sudut defleksi konstan, dan posisi citra ganda untuk model halo gas/bintang isotermal sferis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\theta_E$, posisi citra $\theta_\pm$, dan magnifikasi $\mu_\pm$ dari dispersi kecepatan garis pandang $\sigma_v$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil kerapatan ruang $\rho(r) = \frac{\sigma_v^2}{2\pi G r^2}$ yang konsisten dengan kurva rotasi datar $v_c = \sqrt{2}\,\sigma_v$</li>
    <li>Proyeksi rapat permukaan $\Sigma(\xi) = \frac{\sigma_v^2}{2G\xi}$ dan sudut defleksi konstan $\hat{\alpha} = \frac{4\pi\sigma_v^2}{c^2}$</li>
    <li>Radius Einstein $\theta_E = 4\pi \left(\frac{\sigma_v}{c}\right)^2 \frac{D_{ds}}{D_s}$</li>
    <li>Syarat terbentuknya citra ganda: $\beta &lt; \theta_E$ dengan $\theta_\pm = \beta \pm \theta_E$ dan $\mu_\pm = 1 \pm \theta_E / \beta$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dispersi kecepatan 1D ($\sigma_v$, km/s atau m/s): ukuran kecepatan acak bintang/galaksi dalam potensial gravitasi; profil isotermal: suhu efektif $T \propto \sigma_v^2$ konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung SIS: (1) hitung $\theta_E = 4\pi (\sigma_v/c)^2 (D_{ds}/D_s)$ (dalam arcsec: $\theta_E \approx 1{,}154'' (\sigma_v/200\,\text{km s}^{-1})^2 (D_{ds}/D_s)$); (2) periksa apakah $\beta &lt; \theta_E$; (3) jika ya, dua citra terbentuk di $\theta_\pm = \beta \pm \theta_E$ dengan separasi tetap $\Delta\theta = 2\theta_E$!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk galaksi dengan $\sigma_v = 250\,\text{km/s}$ dan $D_{ds}/D_s = 0{,}6$, menggunakan $\theta_E \approx 1{,}154'' (\sigma_v/200\,\text{km s}^{-1})^2 (D_{ds}/D_s)$ diperoleh $\theta_E \approx 1{,}154'' \times 1{,}5625 \times 0{,}6 = 1{,}08''$ dan separasi citra $\Delta\theta = 2{,}16''$. Jika $\beta = 0{,}54''$ ($u = 0{,}5$), magnifikasinya $\mu_+ = +3{,}0$ dan $\mu_- = -1{,}0$. Latihan: Hitung $\theta_E$ SIS tepat untuk $\sigma_v = 220\,\text{km/s}$ dan $D_{ds}/D_s = 0{,}7$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model SIS memiliki singularitas pusat ($\rho \to \infty$) dan tidak menghasilkan kurva kritis radial atau citra kuadrupel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi model acuan dasar sebelum penambahan eliptisitas (Bab 9.B) dan inti terbatas (<em>core radius</em>). Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira separasi citra ganda pada model SIS bergantung pada $\beta$ seperti lensa massa titik; pada SIS separasi selalu konstan $2\theta_E$ selama $\beta &lt; \theta_E$.</p>

  </details>

  <details>
  <summary><h3>B. Singular Isothermal Ellipsoid (SIE) dan pemecahan simetri</h3></summary>

  <p><strong>Catatan:</strong> Memperluas model SIS dengan memasukkan rasio sumbu elips $q = b/a$ sehingga mampu mereproduksi lensa kuadrupel (Einstein cross).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh eliptisitas ($\epsilon = 1 - q$) terhadap ukuran kaustik <em>diamond</em> dan konfigurasi citra ganda vs kuadrupel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat eliptis $\theta_q = \sqrt{q^2 \theta_1^2 + \theta_2^2}$</li>
    <li>Konvergensi $\kappa(\theta_1, \theta_2) = \frac{\theta_E \sqrt{q}}{2\theta_q}$</li>
    <li>Pembentukan kaustik tangensial berbentuk <em>diamond</em> yang luasnya bertambah seiring menurunnya $q$</li>
    <li>Kombinasi SIE + shear eksternal ($\gamma_{\text{ext}}$) sebagai standar baku pemodelan galaksi lensa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio sumbu minor-mayor ($q = b/a$, $0 &lt; q \le 1$); eliptisitas ($\epsilon = 1 - q$); sudut posisi sumbu utama ($\phi_L$, derajat); shear eksternal ($\gamma_{\text{ext}}$) akibat galaksi tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan model galaksi: (1) mulai dari SIE dengan pusat massa sejajar pusat cahaya galaksi; (2) cocokkan posisi 2 atau 4 citra; (3) tambahkan shear eksternal $(\gamma_{\text{ext}}, \phi_{\text{ext}})$ jika residu posisi $&gt;0{,}01''$ dan periksa apakah arah shear mengarah ke gugus/galaksi tetangga.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu galaksi lensa memiliki rasio sumbu cahaya $q = 0{,}70$ ($\epsilon = 0{,}30$), potensial massa halo gelapnya biasanya sedikit lebih bulat ($q_m \approx 0{,}75$–$0{,}85$). Penambahan shear eksternal $\gamma_{\text{ext}} = 0{,}05$ saja dapat memperluas lebar kaustik <em>diamond</em> hingga seorde $\sim 0{,}1\,\theta_E$, sehingga menaikkan probabilitas terbentuknya lensa kuadrupel secara signifikan. Latihan: Jelaskan perbedaan visual antara citra <em>fold</em> dan <em>cusp</em> pada SIE dengan $q = 0{,}65$.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan potensial analitik lengkap berbasis $\arctan$/$\text{arctanh}$ disajikan sebagai referensi implementasi numerik, bukan diturunkan baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Standar pemodelan untuk sistem SLACS (Bab 10) dan kuasar <em>time-delay</em> TDCOSMO (Bab 15). Sumber: [Kormann1994] Kormann et al. (1994); [Birrer2020] Birrer et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu utama massa halo gelap selalu tepat sejajar dengan sumbu cahaya bintang atau memaksa $q_m = q_{\text{cahaya}}$ tanpa memeriksa residu posisi.</p>

  </details>

  <details>
  <summary><h3>C. Profil halo materi gelap Navarro–Frenk–White (NFW) dalam lensing</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan profil halo universal hasil simulasi N-body CDM beserta parameter konsentrasi $c$ dan rapat karakteristik $\rho_s$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala radius $r_s$, parameter konsentrasi $c_{200}$, dan membandingkan kemiringan profil NFW terhadap SIS.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk profil 3D: $\rho_{\text{NFW}}(r) = \frac{\rho_s}{(r/r_s)(1 + r/r_s)^2}$</li>
    <li>Kemiringan dalam dangkal ($\propto r^{-1}$) dan kemiringan luar curam ($\propto r^{-3}$)</li>
    <li>Parameter konsentrasi $c_{200} = r_{200} / r_s$ yang berkorelasi negatif dengan massa halo</li>
    <li>Kemunculan kurva kritis radial akibat kemiringan profil dalam yang lebih dangkal dari SIS</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius skala ($r_s$, kpc/Mpc); rapat karakteristik ($\rho_s$, $M_\odot/\text{kpc}^3$); radius virial ($r_{200}$): radius di mana rapat rata-rata adalah $200\,\rho_{\text{crit}}(z)$; konsentrasi ($c_{200} = r_{200}/r_s$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi parameter NFW: (1) tentukan massa $M_{200}$ dan radius $r_{200}$ pada redshift $z_d$; (2) gunakan relasi massa-konsentrasi (mis. $c \sim 4$–$6$ untuk gugus masif, $c \sim 8$–$12$ untuk galaksi); (3) hitung $r_s = r_{200}/c$; (4) evaluasi konvergensi proyeksi $\kappa_{\text{NFW}}(x)$ dengan $x = \xi/r_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah gugus galaksi masif memiliki $r_{200} = 1{,}8\,\text{Mpc}$ dan konsentrasi $c_{200} = 4{,}5$, sehingga radius skalanya $r_s = 1{,}8/4{,}5 = 0{,}40\,\text{Mpc} = 400\,\text{kpc}$. Pada $r = r_s$, rapat massa bernilai $\rho_{\text{NFW}}(r_s) = \rho_s / 4$, dengan kemiringan logaritmik efektif $\frac{d\ln\rho}{d\ln r} = -2$ (persis sama dengan SIS di titik transisi tersebut). Latihan: Hitung radius skala $r_s$ dan rasio $\rho(0{,}5r_s)/\rho(2r_s)$ untuk halo galaksi dengan $r_{200} = 240\,\text{kpc}$ dan $c_{200} = 10$.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk eksak integral analitik $f(x)$ dan $g(x)$ disajikan ringkas tanpa penurunan integral trigonometri/hiperbolik panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Model utama halo gugus dalam pemetaan <em>weak lensing</em> (Bab 11) dan studi kasus Abell 2218 (Bab 16). Sumber: [Navarro1997] Navarro, Frenk, &amp; White (1997); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu kemiringan tunggal $\rho \propto r^{-2}$ hingga ke radius virial gugus, sehingga salah menaksir konsentrasi dan massa total $M_{200}$.</p>

  </details>

  <details>
  <summary><h3>D. Model profil hukum pangkat umum (power-law) dan kemiringan massa γ'</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan parameter kemiringan densitas 3D $\gamma'$ ($\rho \propto r^{-\gamma'}$) yang menjembatani degenerasi antara profil curam dan datar pada lensa galaksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpretasikan nilai observasional $\gamma' \approx 2{,}0$–$2{,}1$ pada galaksi eliptis dan kaitannya dengan <em>bulge-halo conspiracy</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\rho(r) \propto r^{-\gamma'}$ di mana $\gamma' = 2$ mengembalikan profil SIS</li>
    <li>Konvergensi terproyeksi $\kappa(\theta) = \frac{3 - \gamma'}{2} \left(\frac{\theta_E}{\theta}\right)^{\gamma' - 1}$</li>
    <li>Hubungan langsung antara kemiringan $\gamma'$ dengan nilai konstanta Hubble hasil <em>time-delay</em> ($H_0 \propto \gamma' - 1$)</li>
    <li>Penggabungan posisi citra dengan dispersi kecepatan bintang untuk mengunci $\gamma'$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kemiringan massa 3D ($\gamma'$, tak berdimensi): kemiringan total baryon + materi gelap; <em>bulge-halo conspiracy</em>: fenomena jumlah profil baryon curam dan halo NFW dangkal menghasilkan $\gamma' \approx 2$ secara efektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan kemiringan: (1) jika $\gamma' &lt; 2$, profil lebih dangkal dari isotermal (konvergensi di $\theta_E$ lebih besar dari 0,5); (2) jika $\gamma' &gt; 2$, profil lebih curam (konvergensi di $\theta_E$ lebih kecil dari 0,5); (3) hitung $\kappa(\theta_E) = \frac{3 - \gamma'}{2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk galaksi eliptis dengan $\gamma' = 2{,}15$, konvergensi tepat pada radius Einstein bernilai $\kappa(\theta_E) = (3 - 2{,}15)/2 = 0{,}425$ (lebih rendah dari $0{,}50$ pada SIS). Jika seseorang keliru memodelkannya sebagai SIS ($\gamma' = 2{,}0$), kesalahan relatif pada konvergensi lokal dan prediksi $H_0$ dapat mencapai orde $\sim 15\%$. Latihan: Hitung nilai $\kappa(\theta_E)$ untuk $\gamma' = 1{,}85$ dan $\gamma' = 2{,}30$.</p>

  <h4>Batas Cakupan</h4>
  <p>Degenerasi MST terhadap parameter profil radial dibahas rinci pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan parameter inti pemodelan <em>strong lensing</em> di Bab 10 dan TDCOSMO di Bab 15. Sumber: [Birrer2020] Birrer et al. (2020); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh galaksi eliptis lensa pasti memiliki tepat $\gamma' = 2{,}0$ tanpa memvalidasinya menggunakan data kinematika bintang.</p>

  </details>

  <details>
  <summary><h3>E. Pemodelan komposit parametrik vs rekonstruksi non-parametrik</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pendekatan model parametrik (SIE/NFW/dPIE) dengan metode non-parametrik berbasis <em>grid</em> atau fungsi basis bebas bentuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi rekonstruksi massa yang sesuai dengan jumlah kendala citra ganda dan kompleksitas tabrakan gugus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan parametrik: sedikit parameter, interpretasi fisis langsung, cocok untuk galaksi tunggal</li>
    <li>Keunggulan non-parametrik (<em>free-form</em>, mis. PixeLens/GRALE): fleksibel menangkap asimetri gugus yang sedang bertabrakan</li>
    <li>Risiko <em>overfitting</em> pada metode bebas bentuk bila jumlah citra ganda terbatas</li>
    <li>Strategi komposit modern: halo skala besar + BCG + galaksi anggota (seperti Abell 2218)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Derajat kebebasan (dof = jumlah kendala $-$ jumlah parameter bebas); RMS bidang citra ($\text{rms}_i$, arcsec): ukuran kecocokan rata-rata posisi prediksi versus teramati.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi model: (1) hitung total kendala $N_c = \sum_k 2(n_k - 1)$; (2) pastikan jumlah parameter bebas $N_p &lt; N_c$ sehingga dof $&gt; 0$; (3) evaluasi $\text{rms}_i$ dan uji sensitivitas hasil massa terhadap penambahan komponen lokal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada model parametrik Abell 2218 (Elíasdóttir et al. 2007), diperoleh $\text{rms}_s = 0{,}12''$ di bidang sumber dan $\text{rms}_i = 1{,}49''$ di bidang citra, dengan massa terkurung di dalam $100''$ ($291\,\text{kpc}$) sebesar $3{,}8\times 10^{14}\,M_\odot$ (terdiri atas $\sim 85\%$ halo skala besar, $\sim 9\%$ BCG, dan $\sim 6\%$ galaksi anggota). Latihan: Jika suatu gugus memiliki 6 sistem rangkap tiga ($n=3$), berapa jumlah maksimum parameter bebas agar model masih memiliki minimal 10 derajat kebebasan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode perangkat lunak spesifik (<em>Lenstool</em>, <em>Lenstronomy</em>, <em>GRALE</em>) baris demi baris.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kerangka analisis studi kasus Abell 2218 (Bab 16) dan Bullet Cluster (Bab 17). Sumber: [Eliasdottir2007] Elíasdóttir et al. (2007); [Abdelsalam1998] Abdelsalam et al. (1998).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim model dengan $\text{rms}_i$ terkecil selalu terbaik tanpa memeriksa apakah model tersebut kelebihan parameter (<em>overfitting</em>) atau tidak fisis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Strong Lensing pada Skala Galaksi dan Pengukuran Massa Inti</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan formalisme strong lensing pada populasi galaksi tunggal (survei SLACS, BELLS, dan pengamatan modern), termasuk pemisahan fraksi massa materi gelap dan baryon, serta deteksi substruktur halo skala kecil.</p>

  <details>
  <summary><h3>A. Survei lensa galaksi terpadu (SLACS) dan seleksi spektroskopi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan metode penemuan lensa galaksi yang efisien melalui identifikasi garis emisi latar di dalam spektrum galaksi eliptis depan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bias seleksi survei spektroskopi versus survei berbasis citra sudut lebar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip seleksi SLACS dari katalog SDSS: mencari garis emisi [O II]/H$\alpha$ pada $z_s &gt; z_d$ dalam serat optik $3''$</li>
    <li>Konfirmasi resolusi tinggi HST/ACS untuk memisahkan cincin Einstein dari cahaya inti galaksi eliptis</li>
    <li>Konsekuensi bias seleksi: preferensi pada galaksi masif berdispersi kecepatan tinggi ($\sigma_v \sim 200$–$300\,\text{km/s}$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter serat spektroskopi ($\theta_{\text{fiber}}$, arcsec); garis emisi latar: fitur spektral penanda galaksi pembentuk bintang jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi kandidat: (1) kurangi spektrum kontinu galaksi eliptis depan; (2) cari residu garis emisi pada panjang gelombang tak cocok dengan $z_d$; (3) periksa apakah galaksi depan berada di dalam radius kritis yang konsisten dengan $\sigma_v$ dan $z_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dengan serat SDSS berjari-jari $1{,}5''$, survei paling sensitif menangkap lensa dengan $\theta_E \approx 0{,}8$–$1{,}5''$. Jika galaksi eliptis pada $z_d = 0{,}2$ memiliki $\sigma_v = 240\,\text{km/s}$ dan sumber di $z_s = 0{,}6$ ($D_{ds}/D_s \approx 0{,}62$), maka $\theta_E \approx 1{,}154'' \times (240/200)^2 \times 0{,}62 \approx 1{,}03''$ — tepat jatuh di dalam jendela sensitivitas serat! Latihan: Hitung $\theta_E$ untuk $\sigma_v = 180\,\text{km/s}$ pada $D_{ds}/D_s = 0{,}55$ dan nilai apakah mudah lolos seleksi serat $1{,}5''$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain teknis serat optik spektrograf SDSS (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Data 33 lensa SLACS menjadi bagian penting analisis gabungan TDCOSMO+SLACS di Bab 15. Sumber: [Birrer2020] Birrer et al. (2020); [Bolton2008] Bolton et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengeneralisasi rata-rata kemiringan profil $\gamma'$ dari sampel SLACS ke seluruh populasi galaksi spiral atau galaksi kerdil tanpa mengoreksi bias seleksi.</p>

  </details>

  <details>
  <summary><h3>B. Kombinasi strong lensing dan kinematika bintang (SL+kinematics)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sinergi antara massa proyeksi total dari lensing dan kendala dinamika 3D dari dispersi kecepatan bintang untuk mengukur profil massa dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi materi gelap terkurung $f_{\text{DM}}(&lt;R_E)$ dari selisih massa lensing total dan massa bintang fotometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran $M_{\text{tot}}(&lt;R_E)$ langsung dari $\theta_E$ (model-independent terhadap dinamika orbit)</li>
    <li>Pengukuran massa bintang $M_*(&lt;R_E)$ dari fotometri multi-pita dan asumsi <em>Initial Mass Function</em> (IMF)</li>
    <li>Fraksi materi gelap $f_{\text{DM}}(&lt;R_E) = 1 - M_*(&lt;R_E)/M_{\text{tot}}(&lt;R_E)$</li>
    <li>Peran persamaan Jeans sferis dalam menggabungkan $\sigma_v$ dengan $\theta_E$ guna mengekstrak kemiringan $\gamma'$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi materi gelap ($f_{\text{DM}}$, tak berdimensi); rasio massa-terhadap-cahaya ($M/L$, $M_\odot/L_\odot$); anisotropi orbit bintang ($\beta_{\text{ani}} = 1 - \sigma_\theta^2/\sigma_r^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah dekomposisi massa: (1) hitung $M_{\text{tot}}(&lt;R_E)$ dari inversi cincin Einstein; (2) peroleh $M_*(&lt;R_E)$ dari pemodelan populasi bintang (mis. Chabrier vs Salpeter IMF); (3) hitung $f_{\text{DM}} = 1 - M_*/M_{\text{tot}}$; (4) laporkan sensitivitas terhadap pilihan IMF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah galaksi lensa memiliki $M_{\text{tot}}(&lt;R_E) = 2{,}50\times 10^{11}\,M_\odot$. Jika asumsi IMF Chabrier memberi $M_* = 1{,}10\times 10^{11}\,M_\odot$, maka $f_{\text{DM}} = 1 - 1{,}10/2{,}50 = 0{,}56$ ($56\%$). Namun jika memakai IMF Salpeter yang lebih berat ($M_* = 1{,}95\times 10^{11}\,M_\odot$), fraksi materi gelap turun drastis menjadi $f_{\text{DM}} = 0{,}22$ ($22\%$). Latihan: Hitung selisih absolut $f_{\text{DM}}$ jika $M_{\text{tot}} = 3{,}0\times 10^{11}\,M_\odot$ sementara $M_*$ berubah dari $1{,}4$ menjadi $2{,}1\times 10^{11}\,M_\odot$.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan penuh integral persamaan Jeans tidak diulang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke penyelesaian degenerasi MST pada Bab 15. Sumber: [Birrer2020] Birrer et al. (2020); [Bolton2008] Bolton et al. (2008).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai $f_{\text{DM}}$ galaksi tanpa menyebutkan asumsi IMF bintang yang dipakai, padahal ketidakpastian IMF adalah sumber bias terbesar.</p>

  </details>

  <details>
  <summary><h3>C. Mengukur gradien IMF bintang di inti galaksi eliptis masif</h3></summary>

  <p><strong>Catatan:</strong> Memaparkan bagaimana lensa galaksi sangat dekat (seperti ESO 325-G004) membantu membatasi ketidakpastian IMF bintang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kontribusi bintang terhadap total massa lensa dan memahami uji komplementer <em>mass-sheet</em> pada skala inti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep <em>mismatch parameter</em> $\alpha_{\text{IMF}} = M_*/M_{*,\text{Chabrier}}$</li>
    <li>Kendala batas atas $M_* \le M_{\text{tot}}(&lt;R_E)$ sebagai uji langsung menolak model IMF terlampau berat</li>
    <li>Kesesuaian pengamatan lensing dengan hasil spektroskopi garis absorpsi peka-gravitasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter ketidakcocokan IMF ($\alpha_{\text{IMF}}$, tak berdimensi): rasio massa bintang aktual terhadap acuan Chabrier ($\sim 1{,}7$ untuk Salpeter).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji batas atas: (1) pastikan $f_{\text{DM}} \ge 0$; (2) hitung batas atas keras $\alpha_{\text{IMF, max}} = M_{\text{tot}}(&lt;R_E) / M_{*,\text{Chabrier}}(&lt;R_E)$; (3) bandingkan dengan prediksi Salpeter ($1{,}7$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi lensa memiliki $M_{\text{tot}}(&lt;R_E) = 2{,}0\times 10^{11}\,M_\odot$ dan massa bintang acuan Chabrier $M_{*,\text{Chabrier}} = 1{,}3\times 10^{11}\,M_\odot$, maka batas atas absolut tanpa materi gelap adalah $\alpha_{\text{IMF, max}} = 2{,}0/1{,}3 \approx 1{,}54$, sehingga IMF Salpeter ($1{,}7$) langsung tersingkirkan secara fisis pada galaksi tersebut. Latihan: Tentukan batas atas $\alpha_{\text{IMF}}$ jika $M_{\text{tot}} = 3{,}4\times 10^{11}\,M_\odot$ dan $M_{*,\text{Chabrier}} = 1{,}8\times 10^{11}\,M_\odot$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evolusi kimia dan sintesis populasi spektral bintang rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis dekomposisi massa inti pada Bab 10.B. Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Birrer2020] Birrer et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan penurunan $f_{\text{DM}}$ akibat IMF berat sebagai bukti tidak adanya materi gelap di seluruh halo luar galaksi.</p>

  </details>

  <details>
  <summary><h3>D. Anomali rasio fluks dan deteksi subhalo gelap tanpa bintang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana penyimpangan kecil kecerahan citra pada lensa kuadrupel atau distorsi halus cincin Einstein menyingkap subhalo materi gelap bermassa $10^6$–$10^9\,M_\odot$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala radius Einstein subhalo lokal dan membedakan perturbasi subhalo dari efek mikrolensa bintang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prediksi $\Lambda$CDM tentang banyaknya subhalo satelit gelap di dalam halo induk</li>
    <li>Mengapa ukuran sudut sumber radio/narrow-line (pc) sensitif terhadap subhalo ($10^6$–$10^9\,M_\odot$) tetapi tidak terpengaruh mikrolensa bintang</li>
    <li>Metode <em>gravitational imaging</em> untuk memetakan residu potensial $\delta\psi(\vec{\theta})$ di sepanjang busur Einstein</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subhalo gelap: gumpalan materi gelap kecil tanpa komponen bintang terang; ukuran sudut sumber ($\theta_s$): filter alami skala massa sensitivitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi sensitivitas skala massa: (1) bandingkan radius Einstein subhalo $\theta_{E,\text{sub}} \propto M_{\text{sub}}^{1/2}$ dengan ukuran sudut sumber $\theta_s$; (2) perturbasi fluks kuat muncul ketika $\theta_{E,\text{sub}} \gtrsim \theta_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk subhalo bermassa $M_{\text{sub}} = 10^8\,M_\odot$ pada $D_d = 1\,\text{Gpc}$ ($D_{ds}/D_s = 0{,}5$), radius Einsteinnya adalah $\theta_{E,\text{sub}} \approx 0{,}902'' \times \sqrt{10^{-3}} \times \sqrt{0{,}5} \approx 0{,}020'' = 20\,\text{mas}$, yang jauh lebih besar daripada ukuran daerah <em>narrow-line</em> kuasar ($\sim 1$–$5\,\text{mas}$), tetapi sebanding dengan resolusi VLBI dan dapat menggeser posisi atau fluks busur. Latihan: Hitung $\theta_{E,\text{sub}}$ untuk subhalo bermassa $10^6\,M_\odot$ pada jarak yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritma rekonstruksi inversi <em>pixelated</em> untuk <em>gravitational imaging</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana <em>strong lensing</em> menguji sifat fisik materi gelap (<em>cold</em> vs <em>warm dark matter</em>). Sumber: [Narayan1996] Narayan &amp; Bartelmann (1996); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan mikrolensa oleh bintang individu ketika mengamati anomali rasio fluks pada pita optik/UV kontinu kuasar (sumber sangat kompak $\sim 10^{-3}\,\text{pc}$).</p>

  </details>

  <details>
  <summary><h3>E. Transisi menuju pencitraan lensa lemah galaksi-galaksi</h3></summary>

  <p><strong>Catatan:</strong> Menjembatani pengukuran massa inti galaksi dari strong lensing ($\sim 1$–$10\,\text{kpc}$) menuju profil halo luar ($\sim 100\,\text{kpc}$–$1\,\text{Mpc}$) via <em>galaxy-galaxy lensing</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa <em>stacking</em> sinyal shear dari ribuan galaksi lensa diperlukan untuk mengukur profil halo luar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan strong lensing: hanya sensitif pada massa terproyeksi di dalam $\theta_E$ ($\lesssim 10\,\text{kpc}$)</li>
    <li>Pengukuran <em>excess surface mass density</em> $\Delta\Sigma(R) = \bar{\Sigma}(&lt;R) - \Sigma(R) = \Sigma_{\text{cr}} \gamma_t(R)$</li>
    <li>Kebutuhan penumpukan statistik (<em>stacking</em>) ratusan hingga ribuan galaksi lensa untuk menekan <em>shape noise</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rapat massa permukaan berlebih ($\Delta\Sigma(R)$, $M_\odot/\text{pc}^2$); shear tangensial rata-rata ($\gamma_t(R)$, tak berdimensi); <em>shape noise</em> ($\sigma_e \approx 0{,}25$–$0{,}30$ per galaksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi SNR <em>stacking</em>: untuk $N$ pasangan lensa-sumber dalam suatu bin radius dengan shear rata-rata $\bar{\gamma}_t$, ketidakpastian statistik adalah $\sigma_{\gamma} = \sigma_e / \sqrt{N}$, sehingga SNR $\approx \bar{\gamma}_t \sqrt{N} / \sigma_e$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada jarak $R = 300\,\text{kpc}$ di sekitar galaksi masif, shear tangensial rata-rata hanya $\bar{\gamma}_t \approx 0{,}005$, sedangkan <em>shape noise</em> intrinsik galaksi latar $\sigma_e = 0{,}30$. Untuk mencapai deteksi $\text{SNR} = 5$, dibutuhkan jumlah pasangan lensa-sumber $N = (5 \times 0{,}30 / 0{,}005)^2 = 90\,000$ pasangan! Latihan: Hitung jumlah pasangan $N$ yang diperlukan bila $\bar{\gamma}_t = 0{,}010$ untuk SNR = 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis korelasi penuh <em>3x2pt</em> (clustering + galaxy-galaxy lensing + cosmic shear) dibahas ringkas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup segmen <em>strong lensing</em> skala galaksi dan membuka segmen <em>weak lensing</em> (Bab 11–12). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendeteksi halo materi gelap luar satu galaksi biasa menggunakan <em>weak lensing</em> tunggal tanpa <em>stacking</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Weak Lensing, Konvergensi, dan Shear Kosmik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun formalisme <em>weak gravitational lensing</em>: limit distorsi kecil ($\kappa, |\gamma| \ll 1$), konsep <em>reduced shear</em>, rekonstruksi peta konvergensi Kaiser–Squires (1993), dan spektrum daya konvergensi <em>cosmic shear</em>.</p>

  <details>
  <summary><h3>A. Limit distorsi lemah dan konsep reduced shear g</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa bentuk eliptisitas galaksi latar yang teramati sebenarnya mengukur <em>reduced shear</em> $g = \gamma / (1 - \kappa)$, bukan $\gamma$ murni.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan antara shear sejati $\gamma$ dan <em>reduced shear</em> $g$ serta menentukan kapan keduanya dapat disamakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi eliptisitas kompleks sumber ke citra pada rezim sub-kritis ($\det A &gt; 0$)</li>
    <li>Definisi <em>reduced shear</em> $g = \frac{\gamma}{1 - \kappa}$ yang invarian terhadap transformasi <em>mass-sheet</em> (MSD)</li>
    <li>Aproksimasi rezim sangat lemah ($\kappa \ll 1 \Rightarrow g \approx \gamma$)</li>
    <li>Koreksi orde kedua yang krusial pada pinggiran gugus galaksi ($\kappa \sim 0{,}1$–$0{,}3$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eliptisitas kompleks teramati ($\epsilon = \epsilon_1 + i\epsilon_2$); <em>reduced shear</em> ($g = \gamma/(1-\kappa)$, tak berdimensi); faktor konversi rata-rata populasi $\langle \epsilon_{\text{obs}} \rangle = g$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi aproksimasi: (1) hitung rasio $g/\gamma = 1/(1-\kappa)$; (2) selisih relatif antara $g$ dan $\gamma$ kira-kira sebesar $\kappa$; (3) pada survei kosmik ($\kappa \sim 0{,}01$), galat aproksimasi $\sim 1\%$, tetapi di dekat gugus ($\kappa = 0{,}25$), $g$ lebih besar $33\%$ daripada $\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Di jarak $500\,\text{kpc}$ dari pusat gugus galaksi, jika $\kappa = 0{,}20$ dan $\gamma = 0{,}18$, maka <em>reduced shear</em> yang benar-benar terukur dari eliptisitas galaksi latar adalah $g = 0{,}18 / (1 - 0{,}20) = 0{,}225$. Mengabaikan faktor $(1 - \kappa)$ akan melebih-lebihkan shear sebesar $25\%$. Latihan: Hitung <em>reduced shear</em> jika $\kappa = 0{,}15$ dan $\gamma = 0{,}12$.</p>

  <h4>Batas Cakupan</h4>
  <p>Rezim super-kritis ($|g| &gt; 1$) di dalam kurva kritis tangensial memerlukan inversi <em>strong lensing</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari inversi peta massa gugus (Bab 11.C) dan Bullet Cluster (Bab 17). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rata-rata eliptisitas galaksi latar di sekitar gugus masif langsung sama dengan $\gamma$ tanpa memperhitungkan pembagi $(1-\kappa)$.</p>

  </details>

  <details>
  <summary><h3>B. Rata-rata eliptisitas galaksi latar dan batas statistik shape noise</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana orientasi acak galaksi latar memungkinkan ekstraksi sinyal shear kecil melalui perataan ansambel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran sampel galaksi latar per piksel langit untuk mendeteksi konvergensi gugus dengan signifikansi tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi isotropi orientasi intrinsik galaksi latar: $\langle \epsilon_s \rangle = 0$</li>
    <li>Persamaan estimator tak bias: $\langle \epsilon_{\text{obs}} \rangle \approx \langle \epsilon_s \rangle + g = g$</li>
    <li>Komponen tangensial ($\epsilon_t$) dan komponen silang ($\epsilon_\times$, uji kontrol sistematis)</li>
    <li>Dampak kedalaman survei (kerapatan permukaan $n_g$ galaksi/$\text{arcmin}^2$) terhadap resolusi peta massa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerapatan galaksi latar ($n_g$, $\text{arcmin}^{-2}$); <em>shape noise</em> per komponen ($\sigma_e \approx 0{,}26$–$0{,}30$); komponen eliptisitas tangensial ($\epsilon_t$) dan silang ($\epsilon_\times$, diputar $45^\circ$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan SNR piksel peta: (1) tentukan radius aperture $\theta_{\text{ap}}$ (luas $A = \pi \theta_{\text{ap}}^2$); (2) hitung jumlah galaksi $N_g = n_g A$; (3) hitung derau shear $\sigma_\gamma = \sigma_e / \sqrt{N_g}$; (4) evaluasi $\text{SNR} = g / \sigma_\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada survei antariksa (mis. HST/JWST/Euclid) dengan $n_g = 30\,\text{galaksi/arcmin}^2$ dan $\sigma_e = 0{,}28$, di dalam lingkaran berjari-jari $\theta_{\text{ap}} = 1{,}0'$ ($A = 3{,}14\,\text{arcmin}^2$) terdapat $N_g \approx 94$ galaksi latar. Derau shearnya $\sigma_\gamma = 0{,}28 / \sqrt{94} \approx 0{,}029$. Untuk mendeteksi sinyal gugus $g = 0{,}15$, diperoleh $\text{SNR} \approx 0{,}15/0{,}029 \approx 5{,}2\sigma$. Latihan: Hitung SNR jika $n_g$ naik menjadi $100\,\text{galaksi/arcmin}^2$ (kedalaman HST/JWST).</p>

  <h4>Batas Cakupan</h4>
  <p>Masalah korelasi orientasi intrinsik (<em>intrinsic alignment</em>) dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk memetakan dua puncak materi gelap Bullet Cluster (Bab 17). Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Clowe2006] Clowe et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pemeriksaan sinyal komponen silang $\epsilon_\times$ (<em>B-mode</em>), padahal $\langle \epsilon_\times \rangle \neq 0$ menandakan kontaminasi PSF atau bias reduksi citra.</p>

  </details>

  <details>
  <summary><h3>C. Rekonstruksi peta konvergensi Kaiser–Squires (1993) dan mode E/B</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan inversi Fourier yang mengubah medan vektor <em>shear</em> teramati $\gamma(\vec{\theta})$ menjadi peta rapat massa permukaan $\kappa(\vec{\theta})$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kernel inversi Fourier Kaiser–Squires dan menafsirkan uji diagnostik dekomposisi <em>E-mode</em> versus <em>B-mode</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan dalam ruang Fourier: $\tilde{\gamma}(\vec{\ell}) = \frac{\ell_1^2 - \ell_2^2 + 2i\ell_1\ell_2}{\ell_1^2 + \ell_2^2}\tilde{\kappa}(\vec{\ell})$</li>
    <li>Inversi aljabar untuk memulihkan $\tilde{\kappa}_E$ dan kanal kontrol tak fisis $\tilde{\kappa}_B$</li>
    <li>Degenerasi konstan $\vec{\ell} = 0$ (tidak menentukan konstanta offset massa absolut, cerminan MSD)</li>
    <li>Artefak batas tepi bidang pengamatan (<em>boundary effects</em>) pada transformasi Fourier terbatas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor gelombang Fourier angular ($\vec{\ell} = (\ell_1, \ell_2)$); kanal <em>E-mode</em> ($\kappa_E$, bersumber dari gradien potensial gravitasi); kanal <em>B-mode</em> ($\kappa_B$, idealnya nol untuk lensa tunggal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inversi: (1) ratakan eliptisitas galaksi ke <em>grid</em> reguler untuk membentuk peta $\gamma_1, \gamma_2$; (2) lakukan FFT 2D; (3) kalikan dengan konjugat kernel $D^*(\vec{\ell}) = \frac{\ell_1^2 - \ell_2^2 - 2i\ell_1\ell_2}{\ell^2}$ untuk $\ell &gt; 0$; (4) ambil bagian real sebagai $\kappa_E$ dan bagian imajiner sebagai $\kappa_B$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk gelombang bidang murni di sepanjang sumbu $x$ ($\ell_1 = \ell, \ell_2 = 0$), kernel bernilai $+1$, sehingga $\tilde{\gamma}_1 = \tilde{\kappa}$ dan $\tilde{\gamma}_2 = 0$. Untuk gelombang diagonal $45^\circ$ ($\ell_1 = \ell_2$), kernel bernilai $+i$, sehingga $\tilde{\gamma}_1 = 0$ dan $\tilde{\gamma}_2 = \tilde{\kappa}$. Jika pada data teramati diperoleh varians $\kappa_B$ yang sebanding dengan $\kappa_E$, maka peta massa tercemar kesalahan sistematis. Latihan: Tentukan nilai kernel $D(\vec{\ell})$ untuk arah $\ell_1 = 0, \ell_2 = \ell$.</p>

  <h4>Batas Cakupan</h4>
  <p>Metode rekonstruksi lanjutan <em>finite-field</em> dan <em>sparsity</em> dibatasi sebagai pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Metode standar pemetaan materi gelap Abell 2218 (Squires et al. 1996, Bab 16) dan Bullet Cluster (Bab 17). Sumber: [Kaiser1993] Kaiser &amp; Squires (1993); [Squires1996] Squires et al. (1996); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan nilai absolut $\kappa = 0$ pada peta Kaiser–Squires sebagai ruang hampa total; konstanta offset $\kappa_0$ harus dikalibrasi secara independen.</p>

  </details>

  <details>
  <summary><h3>D. Lensing aperture mass (M_ap) dan filter statistik lokal</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan statistik terlokalisasi $M_{\text{ap}}$ untuk mendeteksi puncak massa gugus tanpa masalah tepi bidang Fourier.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $M_{\text{ap}}$ secara konsep dari rata-rata berbobot shear tangensial di dalam aperture melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $M_{\text{ap}}(\theta_0) = \int d^2\theta\, U(|\vec{\theta}|)\kappa(\vec{\theta}) = \int d^2\theta\, Q(|\vec{\theta}|)\gamma_t(\vec{\theta})$</li>
    <li>Syarat filter terkompensasi $\int_0^{\theta_0} \theta U(\theta)\,d\theta = 0$ yang menghilangkan degenerasi <em>mass-sheet</em></li>
    <li>Versi <em>B-mode</em> $M_\perp$ menggunakan komponen silang $\gamma_\times$ sebagai uji nol lokal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa aperture ($M_{\text{ap}}$, tak berdimensi); filter kompensasi ($U(\theta)$); filter shear terkait ($Q(\theta)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) pilih radius filter $\theta_0$ sesuai ukuran sudut gugus (mis. $2'$–$5'$); (2) hitung jumlah berbobot atas galaksi latar $M_{\text{ap}} \approx \frac{\pi\theta_0^2}{N_g}\sum_i Q(\theta_i)\epsilon_{t,i}$; (3) bandingkan dengan simpangan baku derau $\sigma_{M_{\text{ap}}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah survei memindai langit dengan aperture $\theta_0 = 3'$ dan menemukan puncak dengan $M_{\text{ap}} = 0{,}042$ serta derau lokal $\sigma_{M_{\text{ap}}} = 0{,}008$, maka signifikansi deteksi gugus buta (<em>shear-selected cluster</em>) mencapai $5{,}25\sigma$ tanpa perlu melihat cahaya bintang atau sinar-X terlebih dahulu. Latihan: Jelaskan mengapa sifat kompensasi $\int \theta U(\theta)\,d\theta = 0$ otomatis meniadakan konstanta $\kappa_0$ yang tak diketahui.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bentuk polinomial filter optimal khusus (mis. Schirmer atau NFW-matched filter).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi metode Kaiser–Squires (Bab 11.C) untuk pencarian gugus gelap di survei luas. Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal $M_{\text{ap}}$ rendah berarti massa gugus kecil; profil gugus terlalu luas atau terlalu sempit dibanding $\theta_0$ juga menekan amplitudo respons filter.</p>

  </details>

  <details>
  <summary><h3>E. Spektrum daya konvergensi P_κ(ℓ) dan fungsi korelasi cosmic shear</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan statistik dua-titik distorsi galaksi latar (<em>cosmic shear</em>) dengan spektrum daya struktur skala besar alam semesta $P_\delta(k, z)$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan aproksimasi Limber dan menginterpretasikan fungsi korelasi dua-titik $\xi_\pm(\theta)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi Limber: proyeksi integral spektrum daya materi 3D menjadi spektrum konvergensi 2D $P_\kappa(\ell)$</li>
    <li>Fungsi efisiensi pelensaan $g(w)$ sepanjang jarak komoving $w$</li>
    <li>Observabel ruang nyata: fungsi korelasi shear $\xi_+(\theta)$ dan $\xi_-(\theta)$</li>
    <li>Pemisahan <em>tomographic weak lensing</em> berdasarkan bin pergeseran merah fotometrik (photo-$z$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrum daya konvergensi ($P_\kappa(\ell)$, tak berdimensi); multipol sudut ($\ell \approx \pi/\theta$); fungsi korelasi shear ($\xi_\pm(\theta) = \langle \gamma_t\gamma_t \rangle \pm \langle \gamma_\times\gamma_\times \rangle$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah konversi skala: (1) petakan skala sudut $\theta$ (dalam radian) ke multipol $\ell \approx \pi/\theta$; (2) hubungkan ke bilangan gelombang 3D $k \approx (\ell + 0{,}5)/\chi(z_d)$; (3) perhatikan bahwa pada skala $\ell &gt; 100$ efek evolusi gravitasi non-linear dan umpan balik baryon mulai dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk korelasi sudut pada $\theta = 10' \approx 2{,}91\times 10^{-3}\,\text{rad}$, multipol sudut karakteristiknya adalah $\ell \approx \pi / (2{,}91\times 10^{-3}) \approx 1080$. Jika jarak komoving lensa dominan adalah $\chi \approx 1500\,\text{Mpc}$, maka skala spasial 3D yang diuji adalah $k \approx 1080/1500 \approx 0{,}72\,\text{Mpc}^{-1}$ (skala non-linear kuat di mana model baryon penting). Latihan: Hitung multipol $\ell$ dan bilangan gelombang $k$ untuk $\theta = 1^\circ$ pada $\chi = 1500\,\text{Mpc}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Boltzmann linier atau simulasi <em>Halofit</em>/<em>Baryon Correction Model</em> penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan matematis langsung bagi evaluasi parameter $S_8$ dari DES Y3 dan KiDS-1000 di Bab 12. Sumber: [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sensitivitas <em>cosmic shear</em> langsung terhadap $\Omega_m$ dan $\sigma_8$ secara terpisah; sinyal utamanya peka terhadap kombinasi degenerat $S_8$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pengukuran Bentuk Galaksi, Kesalahan Sistematis, dan Parameter S8</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tantangan nyata <em>weak lensing</em> presisi tinggi: koreksi PSF dan bias multiplikatif bentuk, <em>intrinsic alignment</em>, ketidakpastian <em>photo-z</em>, serta pengukuran parameter kosmologi $S_8$ oleh kolaborasi DES Y3, KiDS-1000, dan HSC.</p>

  <details>
  <summary><h3>A. Koreksi Point Spread Function (PSF) dan bias bentuk multiplikatif m</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana pelebaran dan eliptisitas instrumen/atmosfer (<em>PSF</em>) harus dipisahkan dari sinyal shear kosmik yang hanya berorde $1\%$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan parameterisasi bias linear $\gamma_{\text{obs}} = (1 + m)\gamma_{\text{true}} + c$ dan menilai target akurasi survei modern.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvolusi citra galaksi sejati dengan PSF atmosfer dan optik teleskop</li>
    <li>Bias aditif ($c$, berasal dari residu anisotropi PSF) versus bias multiplikatif ($m$, berasal dari <em>noise bias</em> dan <em>model bias</em>)</li>
    <li>Penggunaan bintang terang dalam bidang pandang untuk menginterpolasi bentuk PSF secara spasial</li>
    <li>Persyaratan survei Tahap IV (Euclid/Rubin): $|m| \lesssim 10^{-3}$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bias multiplikatif ($m$, tak berdimensi); bias aditif ($c$, tak berdimensi); <em>Point Spread Function</em> (PSF): respons citra terhadap sumber titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi batas sistematis: (1) jika amplitudo shear kosmik $\gamma \sim 0{,}01$, untuk menjaga galat relatif di bawah $1\%$, dibutuhkan $|m| &lt; 0{,}01$ dan $|c| &lt; 10^{-4}$; (2) uji bias aditif melalui korelasi silang antara eliptisitas galaksi dan eliptisitas bintang PSF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan suatu metode pengukuran bentuk memiliki bias multiplikatif $m = -0{,}02$ (-2%) yang belum dikoreksi pada survei dengan sinyal sejati $\gamma_{\text{true}} = 0{,}020$. Maka nilai terukur adalah $\gamma_{\text{obs}} = 0{,}98 \times 0{,}020 = 0{,}0196$. Karena spektrum daya $P_\kappa \propto \gamma^2$, bias pada amplitudo $S_8$ adalah sekitar $\Delta S_8/S_8 \approx m/2$ hingga $m$ (sekitar 1–2%), cukup untuk menggeser signifikansi ketegangan kosmologis. Latihan: Tentukan nilai $|m|$ maksimum agar bias relatif pada korelasi $\xi_+ \propto \gamma^2$ tidak melebihi $0{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian kode <em>Metacalibration</em> atau <em>lensfit</em> secara teknis (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat validitas hasil parameter $S_8$ pada Bab 12.D. Sumber: [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [Bartelmann2001] Bartelmann &amp; Schneider (2001).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap PSF teleskop luar angkasa bersifat konstan sempurna dan tidak perlu dimodelkan akibat efek termal (<em>breathing</em>) dan <em>jitter</em>.</p>

  </details>

  <details>
  <summary><h3>B. Penyelarasan intrinsik galaksi (Intrinsic Alignment / IA)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan sinyal kontaminasi astrofisika dari orientasi galaksi yang benar-benar sejajar akibat gaya pasang surut gravitasi lokal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan suku korelasi <em>Intrinsic-Intrinsic</em> (II) dan <em>Gravitational-Intrinsic</em> (GI) dalam analisis <em>cosmic shear</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisis penyelarasan intrinsik: gaya tidal dari halo/filamen lokal memipihkan galaksi eliptis ke arah densitas tinggi</li>
    <li>Suku II: dua galaksi bertetangga di redshift sama saling sejajar secara intrinsik (menambah korelasi semu)</li>
    <li>Suku GI: galaksi depan disejajarkan oleh filamen yang sama yang juga melensakan galaksi belakang (mengurangi korelasi total)</li>
    <li>Model <em>Non-Linear Alignment</em> (NLA) dan <em>Tidal Alignment &amp; Tidal Torquing</em> (TATT)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi total: $C_{\text{obs}} = C_{\text{GG}} + C_{\text{II}} + C_{\text{GI}}$; amplitudo penyelarasan intrinsik ($A_{\text{IA}}$, tak berdimensi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi IA: (1) bagi sampel galaksi ke dalam beberapa bin tomografi redshift; (2) suku II terutama kuat di auto-korelasi (bin yang sama); (3) suku GI muncul pada korelasi silang antar-bin berbeda ($z_1 &lt; z_2$); (4) marginalisasikan parameter $A_{\text{IA}}$ secara serentak bersama parameter kosmologi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sinyal <em>cosmic shear</em> sejati $C_{\text{GG}} = 1{,}00$ (satuan ternormalisasi), kontribusi $C_{\text{II}} = +0{,}04$ (+4%) dan kontribusi negatif $C_{\text{GI}} = -0{,}10$ (-10%), maka sinyal teramati adalah $C_{\text{obs}} = 0{,}94$. Mengabaikan suku GI akan membuat amplitudo pengelompokan materi $S_8$ tampak $\sim 3$–$5\%$ lebih rendah dari nilai sejatinya. Latihan: Jelaskan mengapa peningkatan presisi <em>photo-z</em> membantu memisahkan suku II dari GG, namun tidak menghilangkan suku GI.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi hidrodinamika detail pembentukan spin galaksi di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi salah satu penyebab utama perbedaan kecil hasil antar-kolaborasi di Bab 12.D. Sumber: [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap membuang pasangan galaksi berdekatan dalam redshift sudah menyingkirkan seluruh masalah <em>intrinsic alignment</em>; suku GI justru bekerja antar-pasangan galaksi yang jauh terpisah dalam redshift.</p>

  </details>

  <details>
  <summary><h3>C. Ketidakpastian pergeseran merah fotometrik (photo-z) dan umpan balik baryon</h3></summary>

  <p><strong>Catatan:</strong> Menilai dua sumber kesalahan sistematis terberat berikutnya: kalibrasi distribusi redshift $n(z)$ dan redistribusi gas oleh AGN pada skala kecil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa skala sudut kecil ($\theta &lt; 10'$) rawan bias baryon dan bagaimana <em>scale cuts</em> melindungi inferensi kosmologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan foto-$z$ untuk ratusan juta galaksi karena keterbatasan spektroskopi</li>
    <li>Sensitivitas $\Delta\bar{z}$: pergeseran kecil rata-rata redshift bin ($\pm 0{,}01$) menggeser amplitudo $S_8$</li>
    <li>Umpan balik AGN yang mendorong gas keluar dari halo sehingga menekan spektrum daya materi pada $k \gtrsim 1\,h\,\text{Mpc}^{-1}$</li>
    <li>Strategi mitigasi: pemotongan skala kecil (<em>scale cuts</em>) versus pemodelan <em>Baryon Correction Model</em> (BCM)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran rata-rata distribusi redshift ($\Delta z_i$); parameter kekuatan umpan balik baryon ($\log_{10} M_c$ atau $A_{\text{bary}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan bias: (1) uji konsistensi parameter $S_8$ saat skala sudut kecil dipotong versus dipertahankan; (2) periksa sensitivitas terhadap prior kalibrasi $\Delta z_i$ berbasis <em>self-organizing maps</em> (SOM) atau <em>clustering-z</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sinyal <em>cosmic shear</em> berskala kira-kira $\propto \bar{z}^{1{,}2}$, maka kesalahan sistematis kalibrasi sebesar $\Delta\bar{z} = 0{,}02$ pada bin $\bar{z} = 0{,}50$ (kesalahan relatif $4\%$) memicu bias pada sinyal terprediksi sebesar $\sim 4{,}8\%$. Untuk survei modern, ini menuntut ketidakpastian kalibrasi $\sigma(\Delta\bar{z}) \lesssim 0{,}005$–$0{,}010$. Latihan: Taksir bias relatif amplitudo sinyal bila $\Delta\bar{z} = 0{,}01$ pada bin jauh $\bar{z} = 1{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan <em>Baryon Correction Model</em> penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani ke pembahasan konsistensi DES Y3 + KiDS-1000 di Bab 12.D. Sumber: [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan seluruh titik data hingga skala busur detik terkecil tanpa menguji supresi umpan balik baryon.</p>

  </details>

  <details>
  <summary><h3>D. Konsistensi kosmologi DES Y3 + KiDS-1000 dan parameter S8</h3></summary>

  <p><strong>Catatan:</strong> Menelaah analisis gabungan resmi DES Y3 + KiDS-1000 (2023) serta HSC dalam mengukur amplitudo pertumbuhan struktur alam semesta $S_8$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan $S_8$, menafsirkan kesesuaian antar-survei <em>weak lensing</em>, dan menjelaskan arti ketegangan moderat terhadap CMB Planck.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $S_8 \equiv \sigma_8 \left(\frac{\Omega_m}{0{,}3}\right)^{0{,}5}$ sebagai arah terketat pada bidang $(\Omega_m, \sigma_8)$</li>
    <li>Analisis gabungan DES Y3 + KiDS-1000 (Abbott et al. 2023, <em>OJAp</em>): harmonisasi model IA, <em>baryon feedback</em>, dan <em>priors</em> menghasilkan kosmologi yang konsisten satu sama lain</li>
    <li>Uji skala kecil DES-Y3, KiDS-1000, dan HSC-DR1 (García-García et al. 2024) yang hanya memberi batas lemah pada model koreksi baryon</li>
    <li>Perbandingan nilai $S_8$ lensing lemah ($\sim 0{,}76$–$0{,}80$) terhadap ekstrapolasi CMB Planck ($\sim 0{,}83$)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter kerapatan materi ($\Omega_m$); amplitudo fluktuasi massa pada skala $8\,h^{-1}\,\text{Mpc}$ ($\sigma_8$); parameter komposit $S_8 = \sigma_8\sqrt{\Omega_m/0{,}3}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan cepat $S_8$: (1) ambil pasangan hasil MCMC $(\Omega_m, \sigma_8)$; (2) hitung $\sqrt{\Omega_m/0{,}3}$; (3) kalikan dengan $\sigma_8$; (4) bandingkan selisih $|S_{8,\text{WL}} - S_{8,\text{CMB}}| / \sqrt{\sigma_{\text{WL}}^2 + \sigma_{\text{CMB}}^2}$ untuk menyatakan tensi dalam satuan $\sigma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika survei lensing memperoleh $S_{8,\text{WL}} = 0{,}790 \pm 0{,}016$ dan CMB Planck memberi $S_{8,\text{CMB}} = 0{,}832 \pm 0{,}013$, maka ketidakpastian gabungannya adalah $\sqrt{0{,}016^2 + 0{,}013^2} \approx 0{,}0206$. Selisihnya adalah $0{,}042 / 0{,}0206 \approx 2{,}0\sigma$ — sebuah ketegangan ringan hingga moderat, belum mencapai ambang penemuan fisika baru $5\sigma$. Latihan: Hitung $S_8$ untuk model dengan $\Omega_m = 0{,}28$ dan $\sigma_8 = 0{,}81$, serta hitung tensinya terhadap $0{,}832 \pm 0{,}013$ jika galatnya $\pm 0{,}020$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim ketegangan $S_8$ sudah pasti membuktikan fisika di luar $\Lambda$CDM.</p>

  <h4>Keterkaitan</h4>
  <p>Bandingkan status ketegangan pertumbuhan struktur ini dengan ketegangan laju ekspansi $H_0$ di Bab 15. Sumber: [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan secara langsung nilai $S_8$ dua makalah tanpa memeriksa apakah keduanya memakai <em>prior</em>, model IA, dan definisi <em>scale cut</em> yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Peran survei generasi berikutnya: Euclid, Vera C. Rubin LSST, dan Roman</h3></summary>

  <p><strong>Catatan:</strong> Meninjau bagaimana lonjakan area langit dan kerapatan galaksi latar akan menggeser batas <em>weak lensing</em> dari era statistik ke era dominasi sistematis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penurunan derau statistik berdasarkan peningkatan luas survei $f_{\text{sky}}$ dan kerapatan $n_g$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan area langit hingga $&gt;14\,000\,\text{derajat}^2$ (Euclid dan Rubin LSST)</li>
    <li>Pengamatan inframerah dekat ruang angkasa (Roman) untuk menekan PSF atmosfer dan mendeteksi galaksi jauh</li>
    <li>Kebutuhan kontrol bersama <em>3x2pt</em> untuk memecah degenerasi IA, bias galaksi, dan parameter energi gelap $w$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi langit teramati ($f_{\text{sky}} = \Omega_{\text{survei}} / 41\,253\,\text{deg}^2$); galat varians kosmik ($\propto 1/\sqrt{f_{\text{sky}}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Taksiran peningkatan presisi: untuk survei yang didominasi varians kosmik, galat parameter berskala $\sigma \propto f_{\text{sky}}^{-1/2}$. Jika area survei naik dari $A_1$ ke $A_2$, galat turun dengan faktor $\sqrt{A_1/A_2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika survei Tahap III mencakup $A_1 = 5000\,\text{deg}^2$ (setara DES Y3) dan survei Tahap IV mencakup $A_2 = 15\,000\,\text{deg}^2$, maka faktor penurunan galat murni dari luas langit adalah $\sqrt{5000/15000} \approx 0{,}58$ (turun sekitar 42%), sebelum menghitung peningkatan kerapatan galaksi $n_g$. Latihan: Hitung faktor peningkatan $N_{\text{total}} = n_g A$ jika $n_g$ naik dari $6$ ke $25\,\text{galaksi/arcmin}^2$ sekaligus area naik dari $5000$ ke $15\,000\,\text{deg}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada skala statistik sains, bukan jadwal peluncuran atau anggaran misi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok <em>weak lensing</em> (Bab 11–12) sebelum beralih ke <em>microlensing</em> (Bab 13–14). Sumber: [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap peningkatan jumlah galaksi seratus kali lipat otomatis meningkatkan presisi kosmologi sepuluh kali lipat bila galat sistematis ($m$, $\Delta z$, IA) tetap sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mikrolensa Gravitasi: Kurva Cahaya Paczyński dan Kedalaman Optik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan fisika <em>gravitational microlensing</em> bintang tunggal di Bima Sakti dan halo Galaksi: kurva cahaya simetris Paczyński (1986), waktu lintas Einstein $t_E$, kedalaman optik $\tau$, serta teknik paralaks dan efek sumber berhingga untuk memecah degenerasi massa lensa.</p>

  <details>
  <summary><h3>A. Kurva cahaya Paczyński simetris dan parameter (t_0, u_0, t_E)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk kurva magnifikasi terhadap waktu ketika bintang lensa melintas di depan bintang sumber dengan gerak relatif seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung magnifikasi puncak $A_0$, waktu lintas Einstein $t_E$, dan membedakan kurva mikrolensa dari bintang variabel intrinsik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Trajektori relatif $u(t) = \sqrt{u_0^2 + \left(\frac{t - t_0}{t_E}\right)^2}$</li>
    <li>Tiga parameter bentuk baku: waktu puncak $t_0$, parameter impak minimum $u_0$, dan skala waktu Einstein $t_E = \theta_E / \mu_{\text{rel}}$</li>
    <li>Ciri pembeda mikrolensa: kurva simetris terhadap $t_0$, akromatik lintas pita warna, dan peristiwa tunggal tak berulang</li>
    <li>Hubungan $t_E \propto \sqrt{M}$ yang memuat degenerasi antara massa, jarak, dan kecepatan relatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala waktu Einstein ($t_E$, hari): waktu bagi sumber menempuh satu radius Einstein; parameter impak minimum ($u_0$, tak berdimensi); gerak diri relatif ($\mu_{\text{rel}}$, mas/tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis kurva cahaya: (1) identifikasi waktu puncak $t_0$ dan perbesaran puncak $A_0$; (2) inversi $u_0$ dari $A_0 = (u_0^2+2)/(u_0\sqrt{u_0^2+4})$; (3) ukur waktu $t_{1{,}34}$ saat $A = 1{,}342$ ($u = 1$) sehingga $t_E = \frac{|t_{1{,}34} - t_0|}{\sqrt{1 - u_0^2}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah peristiwa mikrolensa mencapai $A_0 = 2{,}183$ ($u_0 = 0{,}50$) pada $t_0 = 100{,}0$ hari dan turun ke $A = 1{,}342$ ($u = 1$) pada $t = 126{,}0$ hari. Maka $t_E = (126{,}0 - 100{,}0)/\sqrt{1 - 0{,}25} = 26{,}0/0{,}866 \approx 30{,}0$ hari. Jika $\mu_{\text{rel}} = 12\,\text{mas/tahun}$, maka $\theta_E \approx 0{,}99\,\text{mas}$. Latihan: Hitung $u_0$ dan $t_E$ bila $A_0 = 1{,}342$ ($u_0 = 1$) atau bila $u_0 = 0{,}30$ dengan $t(u=1) - t_0 = 19{,}1$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas efek <em>blending</em> bintang tetangga padat di bidang <em>bulge</em> secara algoritmis.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus magnifikasi $A(u)$ dari Bab 5.C secara langsung. Sumber: [Paczynski1986] Paczyński (1986); [Gaudi2012] Gaudi (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira peristiwa bintang yang berkedip periodik atau berwarna lebih biru saat terang adalah mikrolensa; keduanya melanggar sifat tak berulang dan akromatik.</p>

  </details>

  <details>
  <summary><h3>B. Kedalaman optik mikrolensa τ dan laju peristiwa Γ</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peluang sesaat terjadinya peristiwa mikrolensa di suatu arah pandang Galaksi melalui konsep kedalaman optik $\tau$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedalaman optik $\tau$ ke arah <em>bulge</em> Galaksi atau Awan Magellan Besar (LMC) dan menafsirkan kebutuhan pemantauan jutaan bintang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kedalaman optik $\tau$: probabilitas sesaat bahwa sebuah bintang sumber berada di dalam cincin Einstein ($\le 1\,\theta_E$) suatu lensa</li>
    <li>Teorema kebebasan terhadap fungsi massa: $\tau = \frac{4\pi G}{c^2} \int_0^{D_s} \rho(D_d) \frac{D_d D_{ds}}{D_s}\,dD_d$ hanya bergantung pada total rapat massa $\rho$</li>
    <li>Nilai observasional khas ke <em>bulge</em> Galaksi (survei OGLE): $\tau \sim (1$–$2)\times 10^{-6}$</li>
    <li>Konsekuensi praktis: untuk mengamati puluhan peristiwa per tahun diperlukan pemantauan jutaan bintang secara rutin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman optik ($\tau$, tak berdimensi): fraksi langit yang tertutup cakram Einstein seluruh lensa; laju peristiwa ($\Gamma$, $\text{per bintang per tahun}$): $\Gamma \approx \frac{2}{\pi}\frac{\tau}{\langle t_E \rangle}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur estimasi jumlah peristiwa: (1) ketahui $\tau$ dan rata-rata waktu lintas $\langle t_E \rangle$ (dalam tahun); (2) hitung $\Gamma = \frac{2}{\pi}\frac{\tau}{\langle t_E \rangle}$; (3) kalikan dengan jumlah bintang terpantau $N_*$ untuk memprediksi laju deteksi per tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk arah <em>bulge</em> Galaksi dengan $\tau = 2{,}0\times 10^{-6}$ dan $\langle t_E \rangle = 25\,\text{hari} \approx 0{,}0685\,\text{tahun}$, laju per bintang adalah $\Gamma \approx \frac{2}{\pi}\frac{2{,}0\times 10^{-6}}{0{,}0685} \approx 1{,}86\times 10^{-5}\,\text{tahun}^{-1}$. Jika survei memantau $N_* = 10^8$ bintang, akan terdeteksi $\sim 1860$ peristiwa mikrolensa setiap tahun! Latihan: Hitung perkiraan jumlah peristiwa per tahun jika $N_* = 5\times 10^7$ dan $\tau = 1{,}0\times 10^{-6}$ dengan $\langle t_E \rangle = 20$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung model distribusi massa batang (<em>bar</em>) dan piringan Galaksi 3D secara terperinci.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari strategi survei pencarian MACHO di halo dan pencarian eksoplanet (Bab 14). Sumber: [Paczynski1986] Paczyński (1986); [Zhdanov2020] Zhdanov et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kedalaman optik $\tau$ bergantung pada seberapa kecil massa bintang lensa; untuk massa total $\rho$ tetap, memecah satu lensa besar menjadi banyak lensa kecil mempertahankan nilai $\tau$ yang persis sama.</p>

  </details>

  <details>
  <summary><h3>C. Efek sumber berhingga (finite-source) pada peristiwa magnifikasi tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana puncak kurva cahaya terpotong halus ketika parameter impak $u_0$ sebanding atau lebih kecil daripada radius sudut sumber $\rho_*$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur $\theta_E$ langsung dari rasio $\rho_* = \theta_*/\theta_E$ bila radius sudut bintang sumber $\theta_*$ diketahui dari diagram warna-magnitudo.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter ukuran sumber ternormalisasi $\rho_* = \theta_* / \theta_E$</li>
    <li>Perataan puncak kurva cahaya dan kemunculan kurva mendatar saat lensa melintasi piringan bintang ($u_0 &lt; \rho_*$)</li>
    <li>Manfaat fisis: pengukuran $\rho_*$ dan $\theta_*$ langsung memberi $\theta_E = \theta_* / \rho_*$ tanpa degenerasi kecepatan</li>
    <li>Koreksi <em>limb darkening</em> bintang sumber pada kecerahan permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radius sumber ternormalisasi ($\rho_* = \theta_*/\theta_E$, tak berdimensi); radius sudut bintang sumber ($\theta_*$, $\mu$as): ditentukan dari indeks warna dan kecerahan semu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inversi radius Einstein: (1) cocokkan kurva cahaya puncak untuk memperoleh $\rho_*$; (2) tentukan $\theta_*$ dari relasi warna–kecerahan permukaan bintang; (3) hitung $\theta_E = \theta_* / \rho_*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Sebuah bintang raksasa di <em>bulge</em> memiliki $\theta_* = 6{,}0\,\mu\text{as}$. Ketika mengalami peristiwa mikrolensa ber-magnifikasi tinggi, pemodelan puncak datar menghasilkan $\rho_* = 0{,}012$. Maka radius Einstein lensanya adalah $\theta_E = 6{,}0/0{,}012 = 500\,\mu\text{as} = 0{,}50\,\text{mas}$. Latihan: Tentukan $\theta_E$ jika $\theta_* = 1{,}5\,\mu\text{as}$ dan $\rho_* = 0{,}003$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan integral eliptik profil <em>limb darkening</em> linear.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk menentukan massa eksoplanet pada Bab 14.B. Sumber: [Gaudi2012] Gaudi (2012); [Paczynski1986] Paczyński (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan kurva puncak mikrolensa ber-magnifikasi tinggi ($A_0 &gt; 100$) menggunakan rumus sumber titik tanpa menyertakan parameter $\rho_*$.</p>

  </details>

  <details>
  <summary><h3>D. Paralaks mikrolensa (π_E) untuk memecah degenerasi massa-jarak</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana asimetri halus pada kurva mikrolensa berdurasi panjang akibat gerak orbit Bumi memungkinkan penentuan massa absolut lensa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa lensa $M = \frac{\theta_E}{\kappa_{\text{ml}} \pi_E}$ dan jarak relatif lensa dari kombinasi $\theta_E$ dan $\pi_E$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal fisik paralaks mikrolensa: lintasan tak lurus relatif akibat percepatan orbit Bumi (terlihat jelas bila $t_E \gtrsim 30$ hari)</li>
    <li>Pengertian paralaks Einstein $\pi_E = \pi_{\text{rel}} / \theta_E$</li>
    <li>Rumus emas penentuan massa: $M = \frac{\theta_E}{\kappa_{\text{ml}} \pi_E}$ dengan $\kappa_{\text{ml}} = \frac{4G}{c^2\,\text{AU}} \approx 8{,}144\,\text{mas}/M_\odot$</li>
    <li>Paralaks satelit simultan (mengamati dari Bumi + satelit seperti Spitzer/Roman)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Paralaks mikrolensa ($\pi_E$, tak berdimensi); paralaks relatif ($\pi_{\text{rel}} = \text{AU}(D_d^{-1} - D_s^{-1})$, mas); konstanta $\kappa_{\text{ml}} = 8{,}144\,\text{mas}/M_\odot$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung massa dan jarak: (1) peroleh $\theta_E$ dari <em>finite-source</em> atau astrometri; (2) peroleh $\pi_E$ dari asimetri kurva cahaya atau beda puncak satelit; (3) hitung $M = \theta_E / (8{,}144\,\pi_E)$ dalam $M_\odot$; (4) hitung $\pi_{\text{rel}} = \pi_E \theta_E$ lalu dapatkan $D_d$ dari $D_d^{-1} = D_s^{-1} + \pi_{\text{rel}}/\text{AU}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah peristiwa mikrolensa panjang menghasilkan $\theta_E = 1{,}00\,\text{mas}$ dan $\pi_E = 0{,}20$, maka massa lensa adalah $M = 1{,}00 / (8{,}144 \times 0{,}20) \approx 0{,}614\,M_\odot$. Paralaks relatifnya $\pi_{\text{rel}} = 0{,}20\,\text{mas}$. Bila sumber di <em>bulge</em> ($D_s = 8\,\text{kpc}$, $\pi_s = 0{,}125\,\text{mas}$), maka $\pi_d = 0{,}325\,\text{mas} \Rightarrow D_d \approx 3{,}08\,\text{kpc}$. Latihan: Hitung massa lensa dan jaraknya $D_d$ jika $\theta_E = 5{,}2\,\text{mas}$ dan $\pi_E = 0{,}09$ (khas lubang hitam massa bintang terisolasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan solusi degenerasi empat kali lipat (<em>jerk parallax</em> / <em>satellite parallax</em>) secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung langsung ke deteksi lubang hitam terisolasi dan eksoplanet bermassa terukur (Bab 14). Sumber: [Gaudi2012] Gaudi (2012); [Paczynski1986] Paczyński (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap skala waktu $t_E$ panjang otomatis berarti lensa bermassa lubang hitam; bintang biasa yang bergerak lambat juga dapat memberi $t_E$ besar.</p>

  </details>

  <details>
  <summary><h3>E. Mikrolensa astrometrik: pergeseran titik berat cahaya (centroid shift)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan fenomena pergeseran eliptis posisi <em>centroid</em> cahaya gabungan dua citra tak teresolusi dan kelebihannya dalam mendeteksi objek gelap terisolasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar pergeseran centroid maksimum $\delta\theta_{\max} \approx 0{,}354\,\theta_E$ pada $u = \sqrt{2}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi centroid berbobot fluks: $\vec{\theta}_c = \frac{|\mu_+|\vec{\theta}_+ + |\mu_-|\vec{\theta}_-}{|\mu_+| + |\mu_-|}$</li>
    <li>Ekspresi vektorial pergeseran terhadap posisi sumber sejati: $\delta\vec{\theta}_c = \frac{\vec{u}}{u^2 + 2}\theta_E$</li>
    <li>Puncak pergeseran terjadi pada $u = \sqrt{2}$ sebesar $\delta\theta_{\max} = \frac{\theta_E}{2\sqrt{2}} \approx 0{,}354\,\theta_E$</li>
    <li>Peluruhan lambat ($\propto 1/u$) dibanding fotometri ($\propto 1/u^4$) sehingga sensitif jauh di luar cincin Einstein</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran centroid ($\delta\theta_c$, mas/$\mu$as): deviasi posisi cahaya tampak dari trajektori gerak diri lurus bintang sumber.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) hitung nilai $u(t)$; (2) gunakan $\delta\theta_c(u) = \frac{u}{u^2+2}\theta_E$; (3) periksa bahwa nilai maksimum selalu pada $u = \sqrt{2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk bintang lensa bermassa $1\,M_\odot$ ($\theta_E = 1{,}00\,\text{mas}$), pergeseran centroid maksimum saat $u = \sqrt{2} \approx 1{,}414$ adalah $\delta\theta_{\max} = 0{,}354\,\text{mas} = 354\,\mu\text{as}$. Bahkan pada jarak $u = 5$, pergeseran masih $5/27 = 0{,}185\,\text{mas}$, sedangkan penguatan fotometri $A(5) - 1 \approx 0{,}003$ hampir tak terdeteksi! Latihan: Hitung $\delta\theta_c$ pada $u = 1$ dan $u = 10$ untuk lubang hitam bermassa $7\,M_\odot$ dengan $\theta_E = 5{,}0\,\text{mas}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengurangan citra astrometri Gaia atau HST secara operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi mikrolensa fotometrik Bab 13.A–D untuk objek gelap (lubang hitam/katai putih). Sumber: [Gaudi2012] Gaudi (2012); [Paczynski1986] Paczyński (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pergeseran astrometri centroid mencapai maksimum saat kecerahan fotometri memuncak ($u = u_0 \to 0$); justru tepat saat $u = 0$, cincin simetris memberi $\delta\theta_c = 0$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mikrolensa Biner, Deteksi Eksoplanet, dan Pencarian MACHO</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas perluasan mikrolensa pada sistem dua benda (bintang + planet), topologi kaustik biner (tutup, resonan, lebar), deteksi eksoplanet dingin di luar garis salju (<em>snow line</em>), serta pelajaran penting dari survei pencarian materi gelap halo MACHO.</p>

  <details>
  <summary><h3>A. Geometri lensa biner (q, s) dan tiga topologi kaustik</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan dua parameter struktural lensa biner: rasio massa $q = M_2/M_1$ dan separasi terproyeksi ternormalisasi $s = d/R_E$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan topologi kaustik <em>close</em> ($s &lt; 1$), <em>resonant</em> ($s \approx 1$), dan <em>wide</em> ($s &gt; 1$) beserta ciri anomali pada kurva cahaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter rasio massa $q = M_p/M_*$ ($q \ll 1$ untuk eksoplanet) dan separasi $s$ dalam satuan radius Einstein $R_E$</li>
    <li>Topologi <em>close</em>: satu kaustik sentral 4-<em>cusp</em> dan dua kaustik planetari kecil berbentuk segitiga</li>
    <li>Topologi <em>resonant</em> ($s \approx 1$): satu kaustik 6-<em>cusp</em> menyatu besar dengan probabilitas deteksi tertinggi</li>
    <li>Topologi <em>wide</em>: satu kaustik sentral dan satu kaustik planetari berbentuk <em>diamond</em> terpisah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa ($q = M_2/M_1$, tak berdimensi); separasi ternormalisasi ($s = d/R_E$, tak berdimensi); kaustik sentral (di dekat bintang induk) dan kaustik planetari (di sekitar posisi planet).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis kualitatif anomali: (1) identifikasi durasi anomali tajam $\Delta t_p$ relatif terhadap $t_E$; (2) taksir rasio massa kasar melalui $\Delta t_p / t_E \sim \sqrt{q}$; (3) periksa apakah anomali muncul tepat dekat puncak $t_0$ (kaustik sentral) atau jauh di sayap kurva (kaustik planetari).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk sistem bintang $0{,}5\,M_\odot$ dengan planet bermassa Saturnus ($M_p \approx 95\,M_\oplus \approx 2{,}85\times 10^{-4}\,M_\odot$), rasio massanya $q \approx 5{,}7\times 10^{-4}$. Jika durasi induk $t_E = 30$ hari, skala durasi anomali planet diperkirakan $\Delta t_p \sim t_E \sqrt{q} \approx 30 \times 0{,}0239 \approx 0{,}72$ hari ($\sim 17$ jam). Latihan: Perkirakan durasi anomali khas $\Delta t_p$ untuk planet bermassa Bumi ($q \approx 10^{-5}$) dengan $t_E = 25$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan polinomial kompleks derajat 5 lensa biner tidak diselesaikan secara aljabar eksplisit di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar fisika bagi strategi deteksi eksoplanet di Bab 14.B. Sumber: [Gaudi2012] Gaudi (2012); [Paczynski1986] Paczyński (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap anomali planet hanya bisa muncul di dekat puncak kecerahan; kaustik planetari justru paling sering menghasilkan anomali di sayap kurva Paczyński.</p>

  </details>

  <details>
  <summary><h3>B. Deteksi eksoplanet dingin di luar garis salju (snow line)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keunggulan komplementer mikrolensa dibandingkan metode transit dan kecepatan radial dalam menjangkau planet bermassa kecil pada orbit lebar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jangkauan fisik zona lensing ($1$–$5\,\text{AU}$) dan membandingkannya dengan letak <em>snow line</em> bintang M/K.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Radius Einstein fisik khas bintang $0{,}5\,M_\odot$ di $D_d = 4\,\text{kpc}$ ($R_E \approx 2{,}8\,\text{AU}$)</li>
    <li>Posisi garis salju (<em>snow line</em>) $a_{\text{snow}} \approx 2{,}7\,(M_*/M_\odot)\,\text{AU}$</li>
    <li>Sensitivitas tinggi terhadap planet analog Jupiter, Neptunus, dan Bumi dingin serta <em>free-floating planets</em> (FFP)</li>
    <li>Ketidaktergantungan terhadap cahaya bintang induk (mampu mendeteksi planet di sekitar bintang redup hingga jauh)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis salju (<em>snow line</em>, AU): jarak dari bintang tempat air dapat membeku menjadi es di piringan protoplanet; planet pengembara (<em>free-floating planet</em>, FFP): planet tak terikat yang menghasilkan peristiwa $t_E$ sangat pendek ($\sim$ jam–hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi sensitivitas orbit: (1) hitung $R_E = D_d \theta_E$ dalam AU; (2) zona sensitivitas utama mikrolensa berada pada $s \in [0{,}6, 1{,}6]$ atau $a_\perp \approx 0{,}6\,R_E$ hingga $1{,}6\,R_E$; (3) bandingkan dengan $a_{\text{snow}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Bagi bintang katai M bermassa $M_* = 0{,}4\,M_\odot$ pada $D_d = 4\,\text{kpc}$ ($D_s = 8\,\text{kpc}$), $\theta_E \approx 0{,}902\,\text{mas} \times \sqrt{0{,}4} \approx 0{,}57\,\text{mas}$ sehingga $R_E = 4000 \times 0{,}00057 \approx 2{,}28\,\text{AU}$. Zona lensing optimal mencakup $1{,}4$–$3{,}6\,\text{AU}$, tepat melampaui <em>snow line</em> ($\approx 1{,}1\,\text{AU}$). Latihan: Hitung durasi $t_E$ tipikal bagi <em>free-floating planet</em> bermassa Bumi ($3\times 10^{-6}\,M_\odot$) jika $M_* = 1\,M_\odot$ memberi $t_E = 25$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian mekanisme migrasi planet dalam cakram protoplanet.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa survei ruang angkasa Nancy Grace Roman kelak melengkapi hasil Kepler/TESS. Sumber: [Gaudi2012] Gaudi (2012); [Paczynski1986] Paczyński (1986).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap metode mikrolensa cocok untuk memantau ulang transit atau mempelajari atmosfer planet yang sama; peristiwa mikrolensa bersifat sekali lewat dan tidak berulang.</p>

  </details>

  <details>
  <summary><h3>C. Survei MACHO/EROS/OGLE dan batas objek masif halo gelap</h3></summary>

  <p><strong>Catatan:</strong> Meninjau bagaimana pencarian mikrolensa terhadap bintang LMC/SMC menguji hipotesis bahwa materi gelap halo Bima Sakti terdiri dari objek padat masif (MACHO).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan batas atas fraksi halo $f_{\text{MACHO}}$ pada rentang massa sub-bintang hingga puluhan massa Matahari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Usulan asli Paczyński (1986): mengukur $\tau_{\text{LMC}} \sim 5\times 10^{-7}$ jika 100% halo gelap berupa objek kompak</li>
    <li>Hasil utama kolaborasi MACHO, EROS, dan OGLE: laju deteksi jauh lebih rendah dari prediksi halo 100% MACHO</li>
    <li>Kesimpulan utama: MACHO pada rentang massa $\sim 10^{-7}$–$30\,M_\odot$ bukan penyusun dominan materi gelap Galaksi</li>
    <li>Peran transisi fokus survei dari pencarian MACHO ke pemantauan eksoplanet di <em>bulge</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi halo kompak ($f_{\text{MACHO}} = \tau_{\text{obs}}/\tau_{\text{halo}}$, tak berdimensi); objek halo kompak (<em>Massive Astrophysical Compact Halo Object</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan batas atas: (1) bandingkan jumlah peristiwa teramati yang konsisten dengan halo ($N_{\text{obs}}$) terhadap ekspektasi halo 100% MACHO ($N_{\text{exp}}$); (2) hitung $f_{\text{MACHO}} \approx N_{\text{obs}}/N_{\text{exp}}$ dengan mempertimbangkan efisiensi deteksi survei.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika model halo 100% MACHO memprediksi $N_{\text{exp}} = 20$ peristiwa dalam durasi survei tertentu dengan efisiensi rata-rata $50\%$ (ekspektasi efektif 10), tetapi hanya teramati maksimal 2 peristiwa kandidat (dan sebagian besar dapat dijelaskan oleh <em>self-lensing</em> LMC), maka batas atas fraksi massa halo adalah $f_{\text{MACHO}} \lesssim 2/10 = 0{,}20$ ($20\%$). Latihan: Hitung perkiraan waktu lintas $t_E$ ke LMC untuk lensa lubang hitam primordial bermassa $30\,M_\odot$ jika $1\,M_\odot$ menghasilkan $t_E \approx 60$ hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas lubang hitam primordial dari gelombang gravitasi LIGO/Virgo (Buku 46) dirujuk sebagai pembanding silang saja.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi bukti pelengkap non-baryonik bagi analisis materi gelap gugus di Bab 16–17. Sumber: [Paczynski1986] Paczyński (1986); [Gaudi2012] Gaudi (2012).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa hasil negatif MACHO berarti lensa gravitasi gagal mendeteksi materi gelap; justru <em>strong/weak lensing</em> gugus galaksi membuktikan materi gelap dominan bersifat non-kompak.</p>

  </details>

  <details>
  <summary><h3>D. Mikrolensa kuasar oleh bintang di dalam galaksi lensa</h3></summary>

  <p><strong>Catatan:</strong> Membedakan mikrolensa bintang lokal Bima Sakti dari mikrolensa ekstragalaktik yang terjadi pada citra ganda kuasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala waktu lintas mikrolensa kuasar (bulan–tahun) dan pengaruhnya terhadap anomali rasio fluks serta pengukuran <em>time delay</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan geometri: jarak kosmologis ($D_d, D_s \sim \text{Gpc}$) dengan bintang lensa ($M \sim 0{,}1$–$1\,M_\odot$) di dalam galaksi lensa</li>
    <li>Skala radius Einstein mikro sekitar $\theta_E \sim 1$–$3\,\mu\text{as}$ (setara $\sim 0{,}01\,\text{pc}$ di bidang sumber — seukuran cakram akresi kuasar!)</li>
    <li>Pergeseran kurva cahaya yang tak berkorelasi antar-citra kuasar (A vs B), mengganggu pencocokan tunda waktu</li>
    <li>Pemanfaatan positif: memetakan profil suhu dan ukuran cakram akresi kuasar yang jauh melampaui resolusi teleskop</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala ukuran cakram akresi ($R_{\text{disk}} \sim 10^{13}$–$10^{14}\,\text{m}$); waktu lintas ekstragalaktik ($t_E \sim R_E / v_\perp$, orde tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi skala: (1) hitung $\theta_E$ untuk $M = 0{,}3\,M_\odot$ pada $D_d = 1\,\text{Gpc}, D_s = 2\,\text{Gpc}, D_{ds} = 1{,}2\,\text{Gpc}$; (2) proyeksi fisik di bidang sumber $\eta_E = D_s \theta_E$; (3) bagi dengan kecepatan transversal efektif $v_\perp \sim 600\,\text{km/s}$ untuk memperoleh $t_E$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk $M = 0{,}3\,M_\odot$ pada jarak tersebut, $\theta_E \approx 0{,}902'' \times \sqrt{0{,}3\times 10^{-11}} \times \sqrt{0{,}6} \approx 1{,}21\times 10^{-6}\,\text{arcsec} = 1{,}21\,\mu\text{as}$. Di bidang sumber ($D_s = 2\,\text{Gpc}$), ukuran proyeksinya adalah $\eta_E = D_s \theta_E \approx 0{,}0117\,\text{pc} \approx 3{,}6\times 10^{14}\,\text{m}$. Dengan $v_\perp = 600\,\text{km/s}$, waktu lintasnya adalah $t_E \approx 6\times 10^8\,\text{s} \approx 19$ tahun! Latihan: Taksir $\eta_E$ dalam satuan AU jika $M = 1{,}0\,M_\odot$ pada jarak yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi peta magnifikasi <em>inverse ray-shooting</em> kompleks tidak dijabarkan rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan sistematis langsung untuk <em>time-delay cosmography</em> di Bab 15. Sumber: [Schneider1992] Schneider, Ehlers, &amp; Falco (1992); [Birrer2020] Birrer et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan rasio fluks optik sementara antara citra A dan B suatu kuasar selalu berarti model makro lensa galaksi salah.</p>

  </details>

  <details>
  <summary><h3>E. Tantangan pemodelan dan validasi deteksi mikrolensa planet</h3></summary>

  <p><strong>Catatan:</strong> Merangkum degenerasi umum dalam pemodelan kurva cahaya biner (<em>close/wide degeneracy</em>) dan standar validasi pengamatan berirama cepat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa dua konfigurasi separasi ($s$ dan $1/s$) sering menghasilkan kurva cahaya hampir identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Degenerasi klasik <em>close/wide</em>: $s \leftrightarrow 1/s$ yang menghasilkan kaustik sentral serupa</li>
    <li>Degenerasi <em>inner/outer</em> pada anomali kaustik planetari</li>
    <li>Kebutuhan jaringan teleskop global berirama tinggi (<em>cadence</em> menit–jam) untuk menangkap penyeberangan kaustik singkat</li>
    <li>Pentingnya koreksi paralaks, <em>finite-source</em>, dan <em>limb darkening</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Degenerasi separasi ($s \leftrightarrow 1/s$): dua nilai separasi berbeda yang menghasilkan fitur fotometri kaustik sentral nyaris sama; <em>cadence</em> pengamatan ($\Delta t_{\text{obs}}$, menit).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengecekan degenerasi: (1) uji solusi dengan $s &lt; 1$ dan pasangan $s' \approx 1/s &gt; 1$; (2) bandingkan nilai $\Delta\chi^2$ kedua solusi; (3) laporkan kedua solusi apabila $\Delta\chi^2$ tidak signifikan untuk memisahkannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu anomali kaustik sentral cocok dengan model <em>close</em> pada $s = 0{,}80$ ($\chi^2 = 512{,}4$), periksa pula solusi <em>wide</em> di sekitar $s' = 1/0{,}80 = 1{,}25$. Apabila solusi <em>wide</em> menghasilkan $\chi^2 = 514{,}1$ ($\Delta\chi^2 = 1{,}7$, $&lt; 2\sigma$), maka degenerasi belum terpecahkan dan keduanya harus dilaporkan dalam rentang batas orbit planet. Latihan: Tentukan pasangan degenerat $s'$ bagi solusi <em>close</em> pada $s = 0{,}625$.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi model, bukan kode optimasi <em>MCMC</em> numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok <em>microlensing</em> (Bab 13–14) dan membuka blok kosmologi waktu-tunda (Bab 15). Sumber: [Gaudi2012] Gaudi (2012); [Zhdanov2020] Zhdanov et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya satu nilai orbit planet $a_\perp$ tanpa memeriksa solusi degenerat $s \leftrightarrow 1/s$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Time-Delay Cosmography dan Penentuan Konstanta Hubble</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas salah satu aplikasi kosmologi terkuat <em>strong lensing</em>: pengukuran satu langkah jarak absolut melalui tunda waktu antar-citra (<em>time-delay distance</em> $D_{\Delta t}$), analisis kolaborasi H0LiCOW dan TDCOSMO+SLACS (Birrer et al. 2020), serta terobosan supernova terlensa <em>SN Refsdal</em>.</p>

  <details>
  <summary><h3>A. Persamaan tunda waktu Δt dan jarak time-delay D_Δt</h3></summary>

  <p><strong>Catatan:</strong> Menghubungkan selisih waktu tiba antar-pasangan citra dengan potensial Fermat dan kombinasi jarak kosmologis yang berbanding terbalik dengan $H_0$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan skalabilitas $H_0 \propto 1/\Delta t$ dan menghitung $D_{\Delta t}$ dari tunda waktu terukur serta selisih potensial Fermat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan dasar Refsdal (1964): $\Delta t_{ij} = \frac{D_{\Delta t}}{c} \left[\frac{1}{2}|\vec{\theta}_i - \vec{\beta}|^2 - \psi(\vec{\theta}_i) - \frac{1}{2}|\vec{\theta}_j - \vec{\beta}|^2 + \psi(\vec{\theta}_j)\right]$</li>
    <li>Definisi jarak <em>time-delay</em>: $D_{\Delta t} \equiv (1 + z_d) \frac{D_d D_s}{D_{ds}}$</li>
    <li>Ketergantungan kosmologis utama: $D_{\Delta t} \propto H_0^{-1}$, sehingga pengukuran geometri ini bebas dari kalibrasi tangga jarak bintang Cepheid/SN Ia</li>
    <li>Kepekaan lemah terhadap $\Omega_m$ dan $\Omega_\Lambda$ dibandingkan sensitivitas kuat terhadap $H_0$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jarak <em>time-delay</em> ($D_{\Delta t}$, Mpc atau Gpc); selisih potensial Fermat ($\Delta\phi_{ij}$, $\text{rad}^2$ atau $\text{arcsec}^2$); faktor dilatasi waktu kosmik ($1 + z_d$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung praktis: (1) konversi $\Delta\phi_{ij}$ dari $\text{arcsec}^2$ ke $\text{rad}^2$ (dibagi $206\,264{,}8^2$); (2) ubah $\Delta t_{ij}$ dari hari ke detik ($86\,400\,\text{s/hari}$); (3) hitung $D_{\Delta t} = c\,\Delta t_{ij} / \Delta\phi_{ij}$ dalam meter lalu bagi $3{,}0857\times 10^{22}\,\text{m/Mpc}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Misalkan dua citra kuasar memiliki tunda waktu $\Delta t = 50{,}0$ hari ($4{,}32\times 10^6\,\text{s}$) dan selisih potensial Fermat dari model lensa $\Delta\phi = 0{,}50\,\text{arcsec}^2$ ($1{,}175\times 10^{-11}\,\text{rad}^2$). Maka $c\,\Delta t = 1{,}295\times 10^{15}\,\text{m}$, sehingga $D_{\Delta t} = 1{,}295\times 10^{15} / 1{,}175\times 10^{-11} \approx 1{,}102\times 10^{26}\,\text{m} \approx 3572\,\text{Mpc}$. Latihan: Hitung $D_{\Delta t}$ (dalam Mpc) bila $\Delta t = 75{,}0$ hari dan $\Delta\phi = 0{,}60\,\text{arcsec}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus potensial Fermat dari metrik FLRW (sudah diperkenalkan secara operasional di Bab 4.D).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar bagi evaluasi H0LiCOW/TDCOSMO (Bab 15.C) dan <em>SN Refsdal</em> (Bab 15.D). Sumber: [Treu2024] Treu &amp; Shajib (2024); [Birrer2020] Birrer et al. (2020); [Schneider1992] Schneider, Ehlers, &amp; Falco (1992).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor dilatasi waktu $(1 + z_d)$ dalam definisi $D_{\Delta t}$ sehingga menghasilkan estimasi $H_0$ meleset puluhan persen.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran tunda waktu fotometrik dari kurva cahaya kuasar</h3></summary>

  <p><strong>Catatan:</strong> Membahas persyaratan pemantauan optik bertahun-tahun, akurasi milimagnitudo, dan kendala celah musiman dalam menentukan $\Delta t$ antar-citra kuasar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sumber galat pengukuran tunda waktu fotometrik (PSF <em>blending</em>, <em>windowing</em>, <em>correlated noise</em>, dan mikrolensa).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabilitas intrinsik kuasar orde $\sim 0{,}2\,\text{mag}$ dalam satu musim visibilitas (6–8 bulan)</li>
    <li>Kebutuhan presisi fotometri beberapa milimagnitudo untuk mendeteksi titik belok kurva cahaya</li>
    <li>Dampak dekonvolusi PSF ketika citra kuasar bercampur dengan busur inang dan cahaya galaksi lensa</li>
    <li>Celah pengamatan musiman (<em>seasonal gaps</em>) dan teknik korelasi silang terhadap derau berkorelasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Musim visibilitas (6–8 bulan per tahun); akurasi fotometri (mmag); <em>windowing effect</em>: artefak periodik akibat data hilang saat objek berada di belakang Matahari.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi tunda waktu: (1) pastikan durasi pemantauan mencakup minimal beberapa kali perkiraan $\Delta t$; (2) pisahkan sinyal variasi intrinsik (sama di semua citra) dari mikrolensa lambat (berbeda antar-citra); (3) gunakan beberapa metode ekstraksi $\Delta t$ independen untuk memverifikasi konsistensi galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah kuasar memiliki tunda waktu $\Delta t = 120$ hari dan hanya terlihat selama 210 hari per musim, maka tumpang tindih kurva cahaya efektif dalam satu musim hanya $210 - 120 = 90$ hari. Karena variasi signifikan butuh waktu puluhan hingga ratusan hari, pemantauan multi-tahun (3–5+ musim) wajib dilakukan agar ketidakpastian $\sigma_{\Delta t}/\Delta t$ turun di bawah $\sim 2$–$3\%$. Latihan: Taksir sisa durasi tumpang tindih satu musim jika $\Delta t = 150$ hari dan musim visibilitas 200 hari.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat keras detektor CCD atau penjadwalan observatorium otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan kualitas data input yang dipakai oleh tim H0LiCOW dan TDCOSMO (Bab 15.C). Sumber: [Treu2024] Treu &amp; Shajib (2024); [Birrer2020] Birrer et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kurva cahaya datar tanpa titik belok tajam tetap dapat menghasilkan tunda waktu akurat hanya dengan memperbanyak jumlah titik data.</p>

  </details>

  <details>
  <summary><h3>C. Hasil H0LiCOW dan TDCOSMO+SLACS: peran dominan MST terhadap H_0</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan hasil H0LiCOW (73,3 km/s/Mpc) dengan analisis hierarkis Bayesian TDCOSMO (74,5) dan TDCOSMO+SLACS (67,4) yang memodelkan degenerasi <em>mass-sheet</em> secara maksimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pelepasan asumsi bentuk profil massa radikal melebarkan ketidakpastian $H_0$ dan menggeser median ke arah konsistensi dengan CMB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>H0LiCOW (asumsi profil <em>power-law</em> atau bintang+NFW): $H_0 = 73{,}3^{+1{,}7}_{-1{,}8}\,\text{km s}^{-1}\,\text{Mpc}^{-1}$</li>
    <li>TDCOSMO-only (7 lensa, dengan kebebasan MST hanya dibatasi kinematika): $H_0 = 74{,}5^{+5{,}6}_{-6{,}1}\,\text{km s}^{-1}\,\text{Mpc}^{-1}$</li>
    <li>TDCOSMO+SLACS (7 lensa + 33 lensa SLACS): $H_0 = 67{,}4^{+4{,}1}_{-3{,}2}\,\text{km s}^{-1}\,\text{Mpc}^{-1}$</li>
    <li>Implikasi ilmiah: ketiganya konsisten secara statistik, dan pengurangan galat di masa depan bergantung pada kinematika teresolusi spasial (mis. JWST/NIRSpec)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta Hubble ($H_0$, $\text{km s}^{-1}\,\text{Mpc}^{-1}$); <em>Mass-Sheet Transform</em> (MST): ketidakpastian sistematis dominan; sampel lensa SLACS: 33 galaksi tanpa tunda waktu untuk membatasi profil massa induk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi perbandingan: (1) periksa asumsi <em>prior</em> profil massa pada setiap makalah; (2) hitung lebar interval $1\sigma$ relatif ($\sigma_{H_0}/H_0$); (3) perhatikan bahwa $H_0 = 73{,}3$ (presisi $2{,}4\%$) dan $67{,}4$ (presisi $\sim 5{,}4\%$) masih tumpang tindih pada $&lt;1{,}5\sigma$ bila galat TDCOSMO+SLACS diperhitungkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Selisih titik tengah antara H0LiCOW ($73{,}3$) dan TDCOSMO+SLACS ($67{,}4$) adalah $5{,}9\,\text{km s}^{-1}\,\text{Mpc}^{-1}$. Karena analisis TDCOSMO+SLACS memperluas ruang model MST, galat atasnya $+4{,}1$ membuat jarak terhadap $73{,}3$ hanya sekitar $5{,}9/\sqrt{1{,}8^2 + 4{,}1^2} \approx 1{,}3\sigma$. Artinya tidak ada kontradiksi internal, melainkan perdagangan <em>precision vs accuracy</em>. Latihan: Hitung persentase ketidakpastian relatif ($\pm$) untuk hasil TDCOSMO-only $74{,}5^{+5{,}6}_{-6{,}1}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim hasil TDCOSMO sudah menuntaskan <em>Hubble tension</em> secara definitif.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung terkait dengan Bab 7.E (degenerasi MST) dan Bab 10.A (sampel SLACS). Sumber: [Birrer2020] Birrer et al. (2020); [Treu2024] Treu &amp; Shajib (2024).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka presisi tinggi H0LiCOW ($73{,}3 \pm 1{,}8$) tanpa menyebutkan ketergantungannya pada asumsi profil massa dan hasil koreksi MST TDCOSMO.</p>

  </details>

  <details>
  <summary><h3>D. Supernova terlensa SN Refsdal di gugus MACS J1149.5+2223</h3></summary>

  <p><strong>Catatan:</strong> Menelaah sejarah spektakuler SN Refsdal — supernova pertama dengan konfigurasi Einstein Cross (S1–S4) sekaligus citra kelima (SX) yang muncul kembali setahun kemudian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan keunggulan tunda waktu supernova dibanding kuasar dan menafsirkan pengukuran buta $H_0 = 64{,}8^{+4{,}4}_{-4{,}3}\,\text{km s}^{-1}\,\text{Mpc}^{-1}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penemuan 4 citra S1–S4 (akhir 2014) dalam konfigurasi <em>Einstein cross</em> di gugus MACS J1149.5+2223 ($M \approx (1{,}4 \pm 0{,}3)\times 10^{15}\,M_\odot$)</li>
    <li>Prediksi kemunculan citra kelima SX oleh berbagai model gugus, lalu teramati HST pada 11 Desember 2015</li>
    <li>Pengukuran tunda waktu SX–S1: $376{,}0^{+5{,}6}_{-5{,}5}$ hari (Kelly et al. 2023)</li>
    <li>Inferensi buta (<em>blinded</em>) konstanta Hubble: $H_0 = 64{,}8^{+4{,}4}_{-4{,}3}\,\text{km s}^{-1}\,\text{Mpc}^{-1}$ (8 model pra-kemunculan)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi <em>blinded analysis</em>: parameter kosmologis disembunyikan saat penyusunan model guna menghindari bias konfirmasi; tunda waktu terpanjang ($\sim 1$ tahun) yang menekan galat relatif $\sigma_{\Delta t}/\Delta t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji konsistensi model terhadap $H_0$: jika $H_0$ dinaikkan dari $64{,}8$ ke $73{,}0\,\text{km s}^{-1}\,\text{Mpc}^{-1}$, maka tunda waktu prediksi memendek sebesar $\Delta t' = 376{,}0 \times (64{,}8/73{,}0) \approx 333{,}8$ hari (persis selisih 42,2 hari yang ditolak secara statistik dengan $\Delta\chi^2 = 58{,}1$!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Ketidakpastian relatif tunda waktu SX–S1 sangat luar biasa kecil: $\frac{5{,}6}{376{,}0} \approx 1{,}49\%$. Karena $\Delta t \propto H_0^{-1}$, galat utama pada $H_0 = 64{,}8^{+4{,}4}_{-4{,}3}$ ($\sim 6{,}7\%$) kini sepenuhnya didominasi oleh ketidakpastian model massa gugus ($\sim 6{,}5\%$), bukan oleh pengukuran waktu. Latihan: Jika $H_0$ bernilai $70{,}0\,\text{km s}^{-1}\,\text{Mpc}^{-1}$, berapa hari tunda waktu SX–S1 yang diprediksi dari skala referensi $376{,}0$ hari pada $H_0 = 64{,}8$?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci taksonomi ledakan supernova inti runtuh tipe SN 1987A-like.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri <em>Einstein cross</em> (Bab 8.B) dengan pemodelan gugus galaksi (Bab 16). Sumber: [Rodney2016] Rodney et al. (2016); [Kelly2023] Kelly et al. (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan $\Delta t = 376$ vs $334$ hari hanya masalah teknis kecil; pada presisi $5{,}6$ hari, selisih 42 hari itu setara deviasi $&gt;7\sigma$.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan konvergensi eksternal κ_ext dan status Hubble Tension</h3></summary>

  <p><strong>Catatan:</strong> Merangkum bagaimana efek lingkungan sepanjang garis pandang ($\kappa_{\text{ext}}$) diintegrasikan ke analisis akhir serta prospek puluhan supernova terlensa dari LSST/Roman/JWST.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi anggaran galat total dalam <em>time-delay cosmography</em> dan memetakan posisi metode ini terhadap tangga jarak lokal serta CMB.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen anggaran galat utama: (1) tunda waktu $\Delta t$, (2) profil massa/MST ($\Delta\phi$), dan (3) konvergensi eksternal $\kappa_{\text{ext}}$</li>
    <li>Distribusi nilai khas $\kappa_{\text{ext}} \sim \pm 0{,}03$–$0{,}05$ tergantung kepadatan lingkungan gugus/grup tetangga</li>
    <li>Target masa depan: menggabungkan ratusan kuasar dan puluhan supernova terlensa untuk mencapai presisi $H_0$ tingkat $\sim 1\%$ secara independen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Anggaran galat kuadratur: $\left(\frac{\sigma_{H_0}}{H_0}\right)^2 = \left(\frac{\sigma_{\Delta t}}{\Delta t}\right)^2 + \left(\frac{\sigma_{\Delta\phi}}{\Delta\phi}\right)^2 + \left(\frac{\sigma_{\kappa_{\text{ext}}}}{1 - \kappa_{\text{ext}}}\right)^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah hitung gabungan galat: (1) ubah tiap komponen galat ke persentase relatif; (2) kuadratkan dan jumlahkan; (3) tarik akar kuadrat untuk memperoleh galat total $H_0$ pada satu lensa; (4) bagi $\sqrt{N}$ hanya untuk galat acak yang tidak berkorelasi antar-lensa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk satu sistem kuasar tunggal dengan galat tunda waktu $2{,}0\%$, galat model massa $4{,}0\%$, dan galat $\kappa_{\text{ext}}$ sebesar $3{,}0\%$, galat total $H_0$ pada sistem itu adalah $\sqrt{2{,}0^2 + 4{,}0^2 + 3{,}0^2} = \sqrt{29} \approx 5{,}39\%$. Jika ada 25 lensa independen dengan galat tak berkorelasi, galat acaknya turun menjadi $5{,}39\%/\sqrt{25} \approx 1{,}08\%$. Latihan: Hitung galat total satu sistem jika ketiga komponen masing-masing $1{,}5\%$, $5{,}0\%$, dan $2{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperkirakan resolusi akhir <em>Hubble tension</em> di luar bukti saat ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup segmen kosmografi sebelum beralih ke dua studi kasus gugus klasik (Bab 16–17). Sumber: [Treu2024] Treu &amp; Shajib (2024); [Birrer2020] Birrer et al. (2020); [Kelly2023] Kelly et al. (2023).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi seluruh ketidakpastian sistematis (seperti asumsi MST bersama) dengan $\sqrt{N}$ ketika menggabungkan banyak lensa; hanya galat statistik acak yang menyusut dengan $1/\sqrt{N}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Gugus Galaksi: Abell 2218 dan Teleskop Gravitasi Alami</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah secara mendalam gugus galaksi klasik Abell 2218 ($z = 0{,}1756$) — salah satu laboratorium lensa gravitasi paling ikonik di era Hubble — dari struktur massa bimodalnya hingga perannya sebagai teleskop alami untuk menemukan galaksi sangat jauh ($z \approx 5{,}6$–$6{,}7$).</p>

  <details>
  <summary><h3>A. Karakteristik fisik Abell 2218 (z = 0,1756) dan struktur bimodal</h3></summary>

  <p><strong>Catatan:</strong> Memaparkan data dasar pengamatan optik HST/ACS dan sinar-X Chandra/ROSAT gugus Abell 2218 di rasi Draco.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa daerah pelana (<em>saddle region</em>) di antara dua gumpalan massa menghasilkan magnifikasi dan jumlah busur yang luar biasa tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi dan jarak: Abell 2218 di rasi Draco pada pergeseran merah $z = 0{,}1756$</li>
    <li>Struktur massa bimodal: satu halo utama di sekitar galaksi pusat paling terang (BCG) dan satu sub-gumpalan kedua</li>
    <li>Pengamatan Squires et al. (1996) yang menggabungkan <em>weak lensing</em> dan sinar-X untuk memetakan materi gelap, gas panas, serta galaksi</li>
    <li>Efek daerah pelana (<em>saddle region</em>) di antara dua puncak massa yang memperluas area bermagnifikasi tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gumpalan massa bimodal: dua konsentrasi potensial gravitasi utama dalam satu gugus; <em>Brightest Central Galaxy</em> (BCG): galaksi eliptis raksasa di inti halo utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur orientasi peta gugus: (1) identifikasi posisi puncak cahaya BCG dan puncak kedua dari distribusi galaksi urutan merah (<em>red sequence</em>); (2) cocokkan dengan kontur gas panas sinar-X (Chandra/ROSAT); (3) periksa keberadaan busur yang memanjang di zona antara kedua puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Pada $z = 0{,}1756$ ($H_0 = 70\,\text{km s}^{-1}\,\text{Mpc}^{-1}, \Omega_m = 0{,}3, \Omega_\Lambda = 0{,}7$), skala sudut $1''$ di bidang gugus setara kira-kira $2{,}91\,\text{kpc}$. Oleh sebab itu, radius proyeksi $100''$ yang menjadi batas pemodelan Elíasdóttir et al. (2007) tepat berkorespondensi dengan radius fisik $R = 291\,\text{kpc}$. Latihan: Hitung radius fisik (dalam kpc) untuk busur raksasa yang berada pada jarak sudut $21''$ dari BCG Abell 2218.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evolusi penggabungan gas hidrodinamika terperinci seperti pada Bullet Cluster (Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konteks fisis bagi inventarisasi sistem multi-citra di Bab 16.B dan rekonstruksi massa di Bab 16.C. Sumber: [Squires1996] Squires et al. (1996); [Kneib1996] Kneib et al. (1996); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap inti Abell 2218 sebagai bola simetris tunggal dengan satu puncak massa di tengah BCG.</p>

  </details>

  <details>
  <summary><h3>B. Sistem multi-citra S1 (z = 0,702), S2 (z = 2,515), dan busur oranye/biru</h3></summary>

  <p><strong>Catatan:</strong> Mengklasifikasikan populasi busur ikonik Abell 2218 berdasarkan warna dan pergeseran merah spektroskopinya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sistem citra ganda/rangkap banyak S1, S2, dan S4 serta menjelaskan bagaimana warna memisahkan sumber pada jarak berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Busur oranye S1 (galaksi eliptis pada $z = 0{,}702$): teridentifikasi 7 citra dalam pengamatan HST/ACS</li>
    <li>Busur biru S2 (galaksi pembentuk bintang pada $z = 2{,}515$): terdiri dari citra <em>fold</em> dan <em>counter-image</em> dengan 4 subkomponen rangkap tiga</li>
    <li>Sumber submilimeter S4 pada $z = 2{,}515$: tiga citra teridentifikasi dengan subkomponen $\alpha, \beta$</li>
    <li>Peran konfirmasi spektroskopi Keck agar pemetaan massa bebas dari kesalahan identifikasi pasangan citra</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem <em>fold</em> terpecah: satu busur panjang yang merupakan penggabungan dua citra berlawanan paritas; <em>redshift tomography</em>: peningkatan radius kritis seiring naiknya $z_s$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi pasangan busur: (1) periksa kesamaan warna multi-pita dan morfologi internal subkomponen (gumpalan terang); (2) pastikan kedua busur memiliki garis spektrum emisi/absorpsi pada $z_s$ identik; (3) periksa konsistensi lokasi relatif terhadap kurva kritis $z_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk lensa Abell 2218 ($z_d = 0{,}1756$), perbandingan rasio efisiensi geometri $D_{ds}/D_s$ meningkat tajam dari sumber $z_s = 0{,}702$ menuju sumber jauh $z_s = 2{,}515$. Hal ini membuat kurva kritis bagi busur biru S2 terletak lebih jauh ke luar dari BCG dibanding kurva kritis busur oranye S1, sehingga memberi tuas kuat untuk mengukur kemiringan profil massa radial gugus. Latihan: Jelaskan mengapa busur yang terletak lebih luar dari pusat gugus cenderung memiliki $z_s$ lebih tinggi bila massa gugus konsisten.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjabarkan katalog koordinat langit penuh setiap knot individu dalam makalah asli.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan rumus jumlah kendala $2(n-1)$ dari Bab 8.D secara nyata. Sumber: [Eliasdottir2007] Elíasdóttir et al. (2007); [Kneib1996] Kneib et al. (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan busur tanpa konfirmasi spektroskopi ($z_s$ tebakan) sebagai kendala utama model sehingga membiaskan nilai massa dan kemiringan profil.</p>

  </details>

  <details>
  <summary><h3>C. Rekonstruksi massa parametrik dan komposisi materi gelap Abell 2218</h3></summary>

  <p><strong>Catatan:</strong> Menelaah hasil kuantitatif dekomposisi massa Abell 2218 di dalam $100''$ ($291\,\text{kpc}$) dan membandingkannya dengan hasil <em>weak lensing</em> dan sinar-X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung massa masing-masing komponen (halo skala besar, BCG, dan galaksi anggota) dari persentase yang dilaporkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil Elíasdóttir et al. (2007): massa proyeksi terkurung pada radius $100''$ ($291\,\text{kpc}$) adalah $3{,}8\times 10^{14}\,M_\odot$</li>
    <li>Proporsi komponen: halo skala besar $\sim 85\%$, galaksi pusat (BCG) $\sim 9\%$, dan galaksi anggota lain $\sim 6\%$</li>
    <li>Kualitas kecocokan model: $\text{rms}_s = 0{,}12''$ di bidang sumber dan $\text{rms}_i = 1{,}49''$ di bidang citra</li>
    <li>Rekonstruksi gabungan non-parametrik <em>strong + weak lensing</em> (Abdelsalam, Saha, &amp; Williams 1998) sebagai uji silang independen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa proyeksi terkurung ($M(&lt;100'') = 3{,}8\times 10^{14}\,M_\odot$); fraksi halo skala besar ($\sim 85\%$); fraksi BCG dan galaksi anggota ($\sim 15\%$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi dekomposisi massa: (1) kalikan total massa terkurung dengan fraksi masing-masing komponen; (2) periksa konsistensi rasio $M/L$ terhadap ekspektasi bintang murni (biasanya $M/L_B &gt; 100\,M_\odot/L_\odot$ untuk gugus); (3) bandingkan massa lensing dengan massa hidrostatik sinar-X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Dari total $3{,}8\times 10^{14}\,M_\odot$ di dalam $291\,\text{kpc}$: (a) halo materi gelap skala besar menyumbang $0{,}85 \times 3{,}8\times 10^{14} \approx 3{,}23\times 10^{14}\,M_\odot$; (b) BCG menyumbang $0{,}09 \times 3{,}8\times 10^{14} \approx 3{,}42\times 10^{13}\,M_\odot$; dan (c) galaksi anggota lain menyumbang $0{,}06 \times 3{,}8\times 10^{14} \approx 2{,}28\times 10^{13}\,M_\odot$. Dominasi halo gelap yang tak terlihat tampak tegas. Latihan: Jika model lain menghasilkan massa terkurung $4{,}2\times 10^{14}\,M_\odot$ pada radius yang sama, berapa persen selisih relatifnya terhadap nilai acuan $3{,}8\times 10^{14}\,M_\odot$?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan kode <em>Lenstool</em> untuk optimasi Bayesian MCMC.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi konsep pemisahan komponen model komposit dari Bab 9.E. Sumber: [Eliasdottir2007] Elíasdóttir et al. (2007); [Abdelsalam1998] Abdelsalam et al. (1998); [Squires1996] Squires et al. (1996).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan massa total gugus dengan jumlah massa cahaya bintang seluruh galaksi anggota; komponen halo skala besar justru mendominasi hingga $\sim 85\%$.</p>

  </details>

  <details>
  <summary><h3>D. Abell 2218 sebagai teleskop gravitasi alami bagi galaksi z = 5,6 hingga 6,7</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana magnifikasi tinggi gugus ini menyingkap galaksi-galaksi pembentuk bintang sangat awal yang terlalu redup untuk dideteksi secara langsung oleh HST.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luminositas dan magnitudo intrinsik galaksi jauh setelah mengoreksi faktor magnifikasi lensa $|\mu|$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penemuan galaksi pada $z = 5{,}6$ oleh Ellis et al. (2001) di balik Abell 2218</li>
    <li>Penemuan galaksi sangat jauh pada $z \sim 6{,}7$ oleh Kneib et al. (2004) yang diperkuat oleh pengamatan inframerah Spitzer</li>
    <li>Pasangan citra di sisi selatan gugus dengan magnifikasi tinggi ($\mu \sim 25$ untuk tiap citra)</li>
    <li>Penghematan waktu eksposur teleskop sebesar faktor $\mu^2$ pada rezim terbatas derau latar!</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor penghematan waktu eksposur: $\text{SNR} \propto \mu \sqrt{t} \Rightarrow t_{\text{tanpa lensa}} = \mu^2 t_{\text{dengan lensa}}$; magnitudo intrinsik ($m_{\text{int}} = m_{\text{obs}} + 2{,}5\log_{10}|\mu|$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur koreksi luminositas sumber: (1) ukur magnitudo tampak $m_{\text{obs}}$ dari citra busur; (2) ambil magnifikasi lokal $\mu$ beserta ketidakpastiannya dari model massa gugus; (3) hitung $m_{\text{int}} = m_{\text{obs}} + 2{,}5\log_{10}|\mu|$ dan $L_{\text{int}} = L_{\text{obs}} / |\mu|$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika sebuah galaksi pada $z \sim 6{,}7$ tampak pada magnitudo $m_{\text{obs}} = 26{,}5$ dengan magnifikasi model $\mu = 25$, maka magnitudo intrinsiknya adalah $m_{\text{int}} = 26{,}5 + 2{,}5\log_{10}(25) \approx 26{,}5 + 3{,}49 = 29{,}99\,\text{mag}$ (di luar batas deteksi mudah HST!). Untuk mencapai SNR yang sama tanpa teleskop gravitasi Abell 2218, dibutuhkan waktu eksposur $25^2 = 625$ kali lebih lama! Latihan: Hitung magnitudo intrinsik dan faktor penghematan waktu eksposur jika $m_{\text{obs}} = 27{,}0$ dan $\mu = 16$.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat fisis laju pembentukan bintang galaksi reionisasi dibahas sebagai konteks, bukan fokus utama buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pendahulu langsung era teleskop gravitasi inframerah JWST di Bab 18. Sumber: [Kneib2004] Kneib et al. (2004); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keuntungan teleskop gravitasi hanya menghemat waktu eksposur sebesar $\mu$ kali; karena SNR latar terbatas naik $\propto \sqrt{t}$, penghematan waktunya berskala $\mu^2$.</p>

  </details>

  <details>
  <summary><h3>E. Ketidakpastian sistematis model gugus Abell 2218 dan kalibrasi magnifikasi</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi perbedaan prediksi magnifikasi antar-model parametrik dan non-parametrik di dekat kurva kritis gugus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan kehati-hatian ketika menggunakan nilai magnifikasi tinggi ($\mu &gt; 10$) untuk menentukan massa bintang atau SFR galaksi jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan ketidakpastian posisi citra ($\sim 1''$) terhadap sensitivitas magnifikasi dekat kurva kritis</li>
    <li>Pengaruh struktur substruktur galaksi lokal (#1028, #993) terhadap magnifikasi sistem S1</li>
    <li>Mengapa <em>ensemble</em> beberapa model independen (parametrik + <em>free-form</em>) wajib dipakai untuk melaporkan rentang $\mu$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian magnifikasi relatif ($\sigma_\mu / \mu$): membesar drastis saat posisi citra mendekati $\det A = 0$; kontaminasi proyeksi <em>interloper</em> latar depan/belakang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pelaporan magnifikasi aman: (1) pastikan apakah objek berada dekat kurva kritis; (2) bandingkan nilai $\mu$ dari minimal 2–3 famili model massa berbeda; (3) laporkan median beserta interval persentil ke-16 dan ke-84, bukan angka tunggal tanpa galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu objek sangat dekat dengan kurva kritis sehingga model parametrik memberi $\lambda_t = 0{,}04$ ($\mu = 25$), sementara ketidakpastian lokasi kurva kritis setara $\Delta\lambda_t = \pm 0{,}02$, maka nilai $\lambda_t$ berkisar antara $0{,}02$ hingga $0{,}06$ — artinya magnifikasi melesat dalam rentang lebar $\mu \in [16{,}7, 50{,}0]$! Latihan: Hitung rentang magnifikasi jika $\lambda_t = 0{,}10 \pm 0{,}02$ (diasumsikan $\lambda_r = 1{,}0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pencitraan submilimeter ALMA secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pelajaran metodologis yang langsung dipakai kembali pada analisis JWST SMACS 0723 (Bab 18). Sumber: [Eliasdottir2007] Elíasdóttir et al. (2007); [Abdelsalam1998] Abdelsalam et al. (1998).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim massa bintang sebuah galaksi $z &gt; 6$ dengan presisi $10\%$ padahal galat model magnifikasi lensa gugusnya mencapai faktor 2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Tabrakan Gugus: Bullet Cluster (1E 0657-56)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas secara kritis bukti empiris ikonik tabrakan dua gugus galaksi berkecepatan tinggi Bullet Cluster (1E 0657-56, $z = 0{,}296$) — dari pemisahan spasial gas sinar-X Chandra terhadap puncak massa <em>weak+strong lensing</em> (Clowe et al. 2006; Bradač et al. 2006) hingga batas penampang tumbukan diri materi gelap.</p>

  <details>
  <summary><h3>A. Geometri tabrakan supersonik 1E 0657-56 (z = 0,296) dan gelombang kejut busur</h3></summary>

  <p><strong>Catatan:</strong> Memaparkan morfologi multi-pita Bullet Cluster: sub-gugus kecil (<em>bullet</em>) yang baru saja menembus gugus utama dengan kecepatan $\sim 4500\,\text{km/s}$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa tabrakan ini memisahkan materi baryon dominan (gas panas antar-galaksi) dari komponen tak bertumbukan (galaksi dan materi gelap).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lokasi dan jarak: 1E 0657-56 di rasi Carina pada $z = 0{,}296$ (jarak komoving $\sim 1{,}14\,\text{Gpc}$)</li>
    <li>Pengamatan sinar-X Chandra (Markevitch et al. 2004): suhu gas ICM $17{,}4 \pm 2{,}5\,\text{keV}$ dan <em>bow shock</em> supersonik berbentuk peluru</li>
    <li>Perbedaan sifat fisik: gas panas mengalami tekanan ram/gesekan fluida (<em>collisional</em>), sedangkan bintang dan materi gelap melintas hampir tanpa tumbukan (<em>collisionless</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medium antar-gugus (ICM, <em>intracluster medium</em>): gas plasma panas pemancar sinar-X yang menyumbang $\sim 85$–$90\%$ massa baryon gugus; <em>ram pressure</em>: gaya hambat fluida yang memperlambat gas selama tabrakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi komponen fisik: (1) petakan emisi sinar-X untuk melokalisasi mayoritas massa baryon (gas ICM); (2) petakan cahaya optik bintang untuk melokalisasi galaksi anggota yang <em>collisionless</em>; (3) bandingkan dengan peta konvergensi total $\kappa$ dari lensa gravitasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika dua sub-gugus bertabrakan dengan kecepatan relatif $v \approx 4500\,\text{km/s}$ ($\approx 4{,}6\,\text{kpc/Myr}$) dan jarak pisah kedua puncak massa gelap sekitar $720\,\text{kpc}$, maka waktu yang berlalu sejak lintasan inti terdekat (<em>pericenter</em>) adalah sekitar $t \approx 720 / 4{,}6 \approx 157\,\text{Myr}$ — cukup singkat sehingga gas masih terperangkap di tengah dan <em>bow shock</em> masih sangat jelas. Latihan: Jika kecepatan relatifnya $3000\,\text{km/s}$, berapa waktu pasca-tabrakan untuk separasi proyeksi $720\,\text{kpc}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Rankine–Hugoniot gelombang kejut gas plasma secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisis bagi interpretasi pemisahan puncak lensing $8\sigma$ di Bab 17.B. Sumber: [Clowe2006] Clowe et al. (2006); [Bradac2006] Bradač et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira mayoritas massa normal (baryon) sebuah gugus galaksi tersimpan di dalam bintang-bintang galaksi; faktanya gas panas ICM jauh lebih masif dibanding bintang.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan spasial 8σ antara pusat massa total dan puncak gas sinar-X</h3></summary>

  <p><strong>Catatan:</strong> Menelaah hasil utama Clowe et al. (2006, <em>ApJL</em> 648, L109) yang menunjukkan pergeseran signifikan puncak konvergensi lensing dari distribusi gas sinar-X.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pengamatan ini disebut bukti empiris langsung adanya materi gelap non-baryonik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta konvergensi <em>weak lensing</em> dari citra HST, Magellan, dan ESO (Clowe et al. 2006)</li>
    <li>Pergeseran spasial puncak massa total (mengikuti galaksi) dari puncak massa baryon dominan (gas sinar-X) dengan signifikansi **$8\sigma$**</li>
    <li>Konfirmasi independen gabungan <em>strong + weak lensing</em> oleh Bradač et al. (2006, <em>ApJ</em> 652, 937)</li>
    <li>Mengapa distribusi massa dominan harus bersifat tak tampak dan minim tumbukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Signifikansi offset ($8\sigma$): deviasi statistik pemisahan pusat massa total dari pusat massa gas baryon; peta $\kappa$: kontur rapat massa permukaan total (baryon + gelap).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi klaim bukti: (1) pastikan apakah puncak potensial gravitasi berimpit dengan puncak massa baryon (gas ICM); (2) jika hukum gravitasi modifikasi hanya memperkuat tarikan baryon tanpa materi gelap, puncak $\kappa$ harus berpusat pada gas panas; (3) uji deviasi posisi dalam satuan simpangan baku gabungan $\sigma_{\text{offset}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika kedua puncak massa lensing masing-masing menyimpang dari puncak gas panas terdekatnya sebesar $180\,\text{kpc}$ dengan ketidakpastian posisi lokal $\sim 22{,}5\,\text{kpc}$ ($1\sigma$), maka signifikansi statistik pemisahannya adalah $180/22{,}5 = 8{,}0\sigma$ — probabilitas terjadinya fluktuasi statistik acak sedemikian besar mendekati nol secara praktis. Latihan: Jika suatu sistem tabrakan gugus lain memiliki offset $110\,\text{kpc}$ dengan ketidakpastian $25\,\text{kpc}$, berapa nilai signifikansi $\sigma$-nya?</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti empiris lensing dan perbandingan baryon, tanpa mengklaim sifat partikel spesifik materi gelap (WIMP, axion, dsb.).</p>

  <h4>Keterkaitan</h4>
  <p>Salah satu puncak aplikasi <em>weak+strong lensing</em> yang dibangun sejak Bab 4 dan Bab 11. Sumber: [Clowe2006] Clowe et al. (2006); [Bradac2006] Bradač et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan hasil Bullet Cluster seolah-olah gas sinar-X sama sekali tidak bermassa; gas tetap menyumbang massa baryon dominan ($\sim 10$–$15\%$ massa total), hanya saja kalah besar dari halo gelap.</p>

  </details>

  <details>
  <summary><h3>C. Gabungan strong dan weak lensing (Bradač et al. 2006) di Bullet Cluster</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan menggabungkan busur <em>strong lensing</em> di inti dengan <em>weak lensing</em> di wilayah luar untuk memetakan massa secara akurat tanpa bias.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keunggulan resolusi spasial inti (<em>strong</em>) terhadap jangkauan area luas (<em>weak</em>) dalam rekonstruksi gabungan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala <em>strong lensing</em> di dekat kedua inti sub-gugus untuk mengunci puncak $\kappa$ dengan resolusi tinggi</li>
    <li>Kendala <em>weak lensing</em> untuk menelusuri profil halo luar hingga skala $\text{Mpc}$ dan memutus degenerasi MST lokal</li>
    <li>Hasil massa total tinggi pada masing-masing sub-gugus yang konsisten dengan peta Clowe et al. (2006)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rekonstruksi gabungan (SWL, <em>strong+weak lensing</em>): minimisasi fungsi biaya gabungan $\chi^2_{\text{tot}} = \chi^2_{\text{SL}} + \chi^2_{\text{WL}} + R_{\text{reg}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi komplementaritas: (1) periksa area $\theta &lt; 30''$ yang dikuasai kendala posisi citra ganda; (2) periksa area $\theta &gt; 1'$ yang dikuasai statistik eliptisitas <em>weak lensing</em>; (3) pastikan kontur massa menyambung mulus di zona transisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika galat <em>weak lensing</em> murni hanya memberi resolusi posisi puncak sekitar $\sim 50\,\text{kpc}$, penambahan beberapa sistem busur <em>strong lensing</em> di inti memperbaiki presisi posisi puncak ke $\sim 10$–$20\,\text{kpc}$. Peningkatan resolusi $2{,}5$–$5$ kali ini krusial dalam menetapkan batas ketat pergeseran antara materi gelap dan galaksi. Latihan: Jelaskan mengapa <em>weak lensing</em> saja mengalami kendala bias saat memetakan puncak sangat curam di dekat inti gugus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menjabarkan skema regularisasi <em>finite-element</em> pada kode SWL Bradač.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan rekonstruksi gabungan ini ke metode serupa pada Abell 2218 (Bab 16.C). Sumber: [Bradac2006] Bradač et al. (2006); [Clowe2006] Clowe et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai <em>strong lensing</em> saja untuk menyimpulkan tidak ada materi gelap yang tertinggal di zona gas tengah; cakupan <em>weak lensing</em> diperlukan untuk memetakan wilayah antara kedua puncak.</p>

  </details>

  <details>
  <summary><h3>D. Membatasi penampang tumbukan diri materi gelap (σ_DM / m)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana ketiadaan perlambatan yang jelas antara puncak materi gelap dan galaksi tak bertumbukan memberi batas atas bagi sifat <em>self-interacting dark matter</em> (SIDM).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus orde pertama kedalaman optik tumbukan $\tau_s = \Sigma_s (\sigma_{\text{DM}}/m)$ dan menghitung batas atas penampang interaksi diri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika partikel materi gelap saling bertumbukan kuat, halo gelap akan tertinggal di belakang galaksi (mirip gas ICM)</li>
    <li>Pengamatan bahwa puncak massa gelap tetap berimpit dengan distribusi galaksi memberi batas atas interaksi diri</li>
    <li>Konversi batas offset spasial menjadi batas $\sigma_{\text{DM}}/m \lesssim 1\,\text{cm}^2/\text{g}$ (orde Randall et al. 2008)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penampang tumbukan per satuan massa ($\sigma_{\text{DM}}/m$, $\text{cm}^2/\text{g}$); kedalaman optik tumbukan ($\tau_s = \Sigma_{\text{DM}} \cdot (\sigma_{\text{DM}}/m)$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi orde pertama: (1) pastikan partikel gelap tidak tertahan secara katastropik sehingga $\tau_s \lesssim 1$; (2) gunakan rapat massa permukaan proyeksi sub-gugus $\Sigma_{\text{DM}} \sim 0{,}2$–$0{,}3\,\text{g/cm}^2$; (3) peroleh batas atas kasar $\sigma_{\text{DM}}/m \lesssim 1/\Sigma_{\text{DM}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika rapat permukaan proyeksi yang ditembus <em>bullet</em> adalah $\Sigma_{\text{DM}} \approx 0{,}30\,\text{g/cm}^2$, maka syarat bahwa rata-rata partikel gelap mengalami kurang dari 1 tumbukan ($\tau_s &lt; 1$) segera memberi batas kasar $\sigma_{\text{DM}}/m &lt; 1 / 0{,}30 \approx 3{,}3\,\text{cm}^2/\text{g}$. Simulasi N-body detail yang memperhitungkan ketiadaan offset posisi menurunkannya lebih ketat lagi hingga $\lesssim 1\,\text{cm}^2/\text{g}$. Latihan: Hitung batas atas kasar jika $\Sigma_{\text{DM}} = 0{,}50\,\text{g/cm}^2$ dan $\tau_s &lt; 0{,}5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Model partikel SIDM skala galaksi kerdil dibatasi sebagai konteks perbandingan saja.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan lensing ke fisika partikel materi gelap di luar astrofisika klasik. Sumber: [Clowe2006] Clowe et al. (2006); [Bradac2006] Bradač et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengartikan batas $\sigma_{\text{DM}}/m \lesssim 1\,\text{cm}^2/\text{g}$ sebagai bukti bahwa materi gelap sama sekali tidak berinteraksi dengan dirinya sendiri; interaksi lemah masih diizinkan di bawah ambang tersebut.</p>

  </details>

  <details>
  <summary><h3>E. Diskusi ilmiah terbuka: gugus tabrakan lain dan argumen gravitasi alternatif</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan secara objektif posisi Bullet Cluster dalam perdebatan ilmiah: konfirmasi oleh MACS J0025.4-1222, anomali Abell 520, serta klaim teori gravitasi modifikasi (MOND/MOG).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi mengapa klaim "bukti langsung" tetap harus dibandingkan dengan sistem gugus pembanding dan uji model alternatif secara kuantitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Replikasi pemisahan baryon–massa gelap pada gugus tabrakan lain seperti MACS J0025.4-1222</li>
    <li>Kasus pembanding kompleks seperti Abell 520 yang memperlihatkan potensi puncak gelap sentral</li>
    <li>Kritik metodologis terhadap Clowe et al. (2006): makalah tersebut tidak memodelkan Bullet Cluster secara eksplisit dalam MOND; upaya lanjutan menunjukkan MOND murni tetap memerlukan materi gelap tambahan (mis. neutrino steril) untuk menjelaskan puncak massa di lokasi galaksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Replikasi lintas sistem: keharusan menguji fenomena di lebih dari satu gugus tabrakan; <em>residual missing mass</em>: komponen massa tambahan yang masih diperlukan model gravitasi modifikasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi klaim ilmiah: (1) periksa apakah fenomena muncul hanya pada satu objek unik atau konsisten di sampel beberapa gugus tabrakan; (2) periksa asumsi yang diuji terhadap teori alternatif; (3) pisahkan data empiris (offset $8\sigma$) dari interpretasi teoretis absolut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu model gravitasi alternatif mampu memperkuat tarikan gas ICM sebesar faktor $3$, puncak potensial tetap jatuh pada posisi gas panas kecuali massa galaksi dinaikkan secara tak wajar atau ditambahkan komponen gelap tak bertumbukan sebesar $\sim 2$–$3$ kali massa baryon. Hal inilah yang membuat pemisahan <em>spasial</em> pada Bullet Cluster jauh lebih sulit dijelaskan gravitasi modifikasi dibanding kurva rotasi galaksi tunggal. Latihan: Sebutkan dua uji tambahan yang membedakan hipotesis materi gelap dingin ($\Lambda$CDM) dari hipotesis neutrino berat dalam gugus tabrakan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memihak spekulasi teori modifikasi yang belum teruji lintas skala kosmologis (CMB, BAO, lensing).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup dua studi kasus klasik (Abell 2218 &amp; Bullet Cluster) menuju sintesis era JWST di Bab 18. Sumber: [Clowe2006] Clowe et al. (2006); [Bradac2006] Bradač et al. (2006).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengulang klaim populer bahwa Bullet Cluster secara otomatis mematikan seluruh variasi gravitasi modifikasi tanpa mencatat perlunya analisis model alternatif secara eksplisit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Era Survei Presisi: JWST SMACS 0723, Sintesis Lensa, dan Etos Validasi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini membawa seluruh perangkat konseptual Buku 51 ke era modern inframerah dekat JWST melalui studi kasus <em>Webb's First Deep Field</em> (SMACS 0723), merangkum sintesis lintas skala dari Matahari hingga gugus galaksi, serta merumuskan daftar periksa validasi model lensa.</p>

  <details>
  <summary><h3>A. Webb's First Deep Field: gugus lensa SMACS 0723 (z = 0,39)</h3></summary>

  <p><strong>Catatan:</strong> Membedah pengamatan perdana JWST/NIRCam pada gugus lensa SMACS 0723 ($z = 0{,}39$) dengan medan pandang $2{,}4'$ dan resolusi inframerah tajam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan lompatan kemampuan pengamatan inframerah dekat JWST dibanding HST dalam mengidentifikasi busur ber-redshift sangat tinggi ($z &gt; 8$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Data dasar resmi NASA/STScI: gugus SMACS 0723-73 pada $z = 0{,}39$ (~4,24 miliar tahun cahaya), lebar sudut citra $\sim 2{,}4'$</li>
    <li>Keunggulan inframerah NIRCam (total eksposur 12,5 jam): menangkap cahaya tampak galaksi $z &gt; 6$–$8$ yang telah tergeser ke inframerah dekat</li>
    <li>Konfirmasi spektroskopi hampir 200 objek dengan pergeseran merah hingga $z = 8{,}498$ (data rilis awal NIRSpec)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan pandang NIRCam ($\sim 2{,}4'$): kira-kira selebar sebutir pasir di ujung lengan; <em>Lyman break</em> inframerah: ciri fotometrik galaksi jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi pasangan busur baru di JWST: (1) periksa kesamaan struktur internal bintang muda/kluster bintang yang teresolusi pada citra NIRCam; (2) ukur <em>photo-z</em> multi-pita (filter biru hingga inframerah dekat); (3) konfirmasi menggunakan spektroskopi NIRSpec sebelum memasukkan ke model massa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk gugus pada $z_d = 0{,}39$, jarak sudut $2{,}4'$ ($144''$) melintasi area fisik sekitar $\sim 760\,\text{kpc}$ (dengan skala $\sim 5{,}3\,\text{kpc/arcsec}$). Garis emisi H$\alpha$ ($\lambda_0 = 0{,}656\,\mu\text{m}$) dari galaksi terlensa di $z = 6{,}0$ tergeser ke $\lambda_{\text{obs}} = 0{,}656 \times 7 = 4{,}59\,\mu\text{m}$, tepat di dalam jendela sensitivitas emas NIRCam namun tak terjangkau oleh kamera optik Hubble. Latihan: Hitung panjang gelombang teramati garis [O III] ($0{,}5007\,\mu\text{m}$) untuk galaksi terlensa pada $z = 8{,}498$ di SMACS 0723.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak merinci struktur cermin primer heksagonal berilium-emas JWST (Buku 09/16).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan warisan Abell 2218 (Bab 16) ke era JWST. Sumber: [NASA_SMACS0723] NASA Science / STScI (2022); [Kneib2004] Kneib et al. (2004).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap galaksi terang berwarna merah di sekitar inti SMACS 0723 semuanya berada di $z &gt; 8$; banyak di antaranya adalah galaksi berdebu di $z \sim 1$–$3$ yang wajib dipisahkan dengan spektroskopi.</p>

  </details>

  <details>
  <summary><h3>B. Pemisahan debu bintang versus pergeseran merah tinggi pada busur JWST</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan risiko salah identifikasi galaksi pembentuk bintang berdebu pada <em>photo-z</em> rendah sebagai kandidat galaksi awal $z &gt; 10$.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun uji konsistensi fotometri dan posisi busur terhadap kurva kritis gugus untuk menyaring <em>interloper</em> berdebu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Degenerasi warna merah: debu antar-bintang pada $z \sim 2$–$4$ meniru lompatan <em>Lyman break</em> galaksi $z &gt; 8$</li>
    <li>Uji geometris lensa sebagai verifikator independen: posisi pasangan busur dan <em>counter-image</em> mengunci estimasi $z_s$ secara murni gravitasi</li>
    <li>Kebutuhan verifikasi spektroskopi NIRSpec/NIRISS pada kandidat lensa kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran merah geometris (<em>geometric redshift</em>): estimasi $z_s$ yang disimpulkan murni dari lokasi pasangan citra pada model massa gugus yang sudah terkalibrasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi silang: (1) bandingkan $z_{\text{photo}}$ dari kecocokan SED dengan $z_{\text{geom}}$ dari model lensa gugus; (2) jika $|z_{\text{photo}} - z_{\text{geom}}| &gt; 1{,}0$, tandai kandidat sebagai <em>interloper</em> potensial dan prioritaskan spektroskopi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Jika suatu busur redup memberi $z_{\text{photo}} = 10{,}5 \pm 0{,}8$ tetapi lokasi pasangan citranya pada model gugus hanya cocok dengan rasio $D_{ds}/D_s$ milik $z_{\text{geom}} = 2{,}8 \pm 0{,}4$, selisihnya terlalu lebar untuk sekadar galat acak. Besar kemungkinan galaksi tersebut adalah galaksi berdebu di $z \sim 2{,}8$, bukan galaksi fajar kosmik. Latihan: Sebutkan dua alasan mengapa uji $z_{\text{geom}}$ kurang akurat di luar kurva kritis dibandingkan di dekat zona <em>strong lensing</em>.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode <em>SED fitting</em> rinci berbasis template populasi bintang.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat protokol verifikasi pasangan busur yang dibahas pada Bab 8.D dan Bab 16.B. Sumber: [NASA_SMACS0723] NASA Science / STScI (2022); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengumumkan penemuan galaksi paling jauh hanya berdasarkan satu titik warna fotometri tanpa uji posisi lensa atau spektrum.</p>

  </details>

  <details>
  <summary><h3>C. Sintesis lintas skala: dari 1,75 arcsec Matahari hingga gugus 10^15 M_☉</h3></summary>

  <p><strong>Catatan:</strong> Merangkum satu hukum gravitasi tunggal $\hat{\alpha} = \frac{4GM}{c^2 b}$ yang bekerja konsisten melintasi 15 orde besaran massa.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel perbandingan parameter kunci (massa, $\theta_E$, $R_E$, waktu khas, dan kegunaan utama) dari Tata Surya hingga gugus galaksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala bintang/planet (Tata Surya &amp; Bima Sakti): uji $\gamma = 1$, paralaks $\pi_E$, deteksi eksoplanet dingin, dan lubang hitam terisolasi</li>
    <li>Skala galaksi tunggal ($10^{11}$–$10^{12}\,M_\odot$): rasio baryon/gelap, IMF, subhalo gelap, dan $H_0$ via TDCOSMO</li>
    <li>Skala gugus galaksi ($10^{14}$–$10^{15}\,M_\odot$): pemetaan materi gelap Abell 2218/Bullet Cluster, <em>SN Refsdal</em>, dan teleskop alami JWST</li>
    <li>Skala struktur skala besar: <em>cosmic shear</em> dan parameter pertumbuhan struktur $S_8$</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang dinamis massa ($\sim 10^0$ hingga $10^{15}\,M_\odot$); hukum skala radius Einstein ($\theta_E \propto \sqrt{M/D}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sintesis cepat: untuk sembarang objek astrofisika bermassa $M$, (1) hitung radius Schwarzschild $R_s = 2GM/c^2$; (2) hitung $\theta_E$ pada jarak khasnya; (3) tentukan apakah objek berada di rezim uji astrometri, mikrolensa, <em>strong lensing</em>, atau <em>weak lensing</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Perbandingan skala ekstrem: bintang Matahari ($M = 1\,M_\odot$) membelokkan cahaya sebesar $1{,}75''$ di tepinya, sedangkan gugus galaksi $10^{15}\,M_\odot$ pada jarak kosmologis ($D_d \approx 1\,\text{Gpc}$, $D_{ds}/D_s = 0{,}5$) memiliki radius Einstein $\theta_E \approx 0{,}902'' \times \sqrt{10^4} \times \sqrt{0{,}5} \approx 63{,}8''$ — lebih dari satu menit busur! Rasio massanya $10^{15}$, namun rasio sudut defleksi efektifnya diregulasi oleh jarak kosmologis yang juga raksasa. Latihan: Taksir radius Einstein dalam detik busur untuk lubang hitam supermasif $M = 10^9\,M_\odot$ di pusat galaksi pada $D_d = 1\,\text{Gpc}$ ($D_{ds}/D_s = 0{,}5$).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai sintesis integratif, bukan pengulangan derivasi bab sebelumnya.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum benang merah Bab 1 hingga Bab 18. Sumber: [Will2014] Will (2014); [Bartelmann2001] Bartelmann &amp; Schneider (2001); [Clowe2006] Clowe et al. (2006); [Birrer2020] Birrer et al. (2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lensa skala bintang, galaksi, dan gugus diatur oleh hukum fisika yang berbeda; seluruhnya berasal dari metrik kelengkungan ruang-waktu yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa audit dan validasi model lensa gravitasi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun checklist teknis standar bagi peneliti atau penulis naskah untuk memverifikasi keabsahan klaim atau model lensa gravitasi sebelum publikasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu hasil studi lensa gravitasi dengan memeriksa lima aspek kritis: data input, degenerasi, sistematis, reproduksibilitas, dan batas klaim.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi input: semua pasangan citra <em>strong lensing</em> idealnya terkonfirmasi spektroskopi ($z_d, z_s$)</li>
    <li>Uji degenerasi: evaluasi <em>mass-sheet degeneracy</em> (MSD) pada $H_0$/$\mu$ dan degenerasi $s \leftrightarrow 1/s$ pada mikrolensa biner</li>
    <li>Uji sistematis: cek kanal <em>B-mode</em> pada <em>weak lensing</em>, IA, bias multiplikatif $m$, dan residu PSF</li>
    <li>Uji model alternatif: bandingkan $\chi^2$ model parametrik vs non-parametrik serta laporkan <em>reduced chi-squared</em> dan jumlah derajat kebebasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar audit model: konsistensi residu, kanal kontrol nol (<em>null test</em> <em>B-mode</em>/$\epsilon_\times$), dan pelaporan galat sistematis terpisah dari galat statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur audit 4 langkah: (1) pastikan klaim utama memiliki <em>null test</em> yang lolos; (2) periksa apakah galat sistematis dominan (MST, IMF, IA, PSF) sudah dimarginalisasi; (3) uji apakah kesimpulan bergantung tajam pada satu objek <em>outlier</em>; (4) verifikasi reproduksibilitas dengan sumber publik atau arsip data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (uji keputusan): Sebuah model <em>time-delay</em> kuasar mengklaim $H_0 = 73{,}0 \pm 1{,}5\,\text{km s}^{-1}\,\text{Mpc}^{-1}$ (galat $2{,}1\%$), tetapi belum memasukkan $\kappa_{\text{ext}}$ lingkungan ($\pm 0{,}04$) maupun kebebasan MST. Jika galat sistematis konservatif $4{,}0\%$ ditambahkan secara kuadratur, galat realistisnya melonjak menjadi $\sqrt{2{,}1^2 + 4{,}0^2} \approx 4{,}5\%$ ($\pm 3{,}3\,\text{km s}^{-1}\,\text{Mpc}^{-1}$), sehingga belum dapat menyatakan perbedaan $5\sigma$ terhadap CMB. Latihan: Terapkan 4 butir daftar periksa ini untuk mengevaluasi satu berita penemuan galaksi terjauh terlensa.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan pedoman <em>peer review</em> jurnal resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh catatan kesalahan umum dari Bab 1 sampai Bab 17. Sumber: [Birrer2020] Birrer et al. (2020); [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui klaim kosmologi berpresisi tinggi hanya karena <em>statistical error bar</em> kecil tanpa memeriksa asumsi model yang dikunci kaku.</p>

  </details>

  <details>
  <summary><h3>E. Sumber data terbuka dan keterlacakan literatur lensa gravitasi</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan repositori data arsip publik (MAST/HST/JWST, arsip ESO, NED/SIMBAD, dan arsip makalah arXiv/ADS) untuk replikasi latihan pembaca.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan katalog lensa gravitasi resmi dan data citra publik guna mengerjakan ulang proyek analisis sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arsip antariksa MAST (STScI) untuk citra HST (Abell 2218, SLACS, MACS J1149) dan JWST (SMACS 0723)</li>
    <li>Basis data ekstragalaktik NASA/IPAC (NED) untuk pergeseran merah dan koordinat gugus terverifikasi</li>
    <li>Arsip sinar-X Chandra Data Archive untuk peta gas panas Bullet Cluster (1E 0657-56)</li>
    <li>Arsip literatur terbuka arXiv/NASA ADS dengan pengidentifikasi DOI resmi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reproduksibilitas terbuka (<em>open data</em>): kemampuan pihak independen memverifikasi posisi busur, kurva cahaya, dan peta massa dari data mentah/tereduksi yang dipublikasikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pencarian data: (1) gunakan pengidentifikasi katalog resmi (mis. <code>1E 0657-56</code>, <code>Abell 2218</code>, <code>SMACS J0723.3-7327</code>); (2) cocokkan koordinat J2000 dan <em>redshift</em> dari NED sebelum mengunduh citra; (3) catat versi reduksi data, nama instrumen, dan DOI makalah rujukan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung: Untuk memverifikasi ulang skala sudut Abell 2218 pada citra arsip, pengguna cukup mengunduh file FITS filter F775W/F625W/F475W dari arsip HST/ACS, membaca kata kunci <code>CDELT1</code>/<code>CDELT2</code> (umumnya $0{,}05''/\text{piksel}$), sehingga busur sepanjang 124 piksel tepat memiliki panjang angular $124 \times 0{,}05'' = 6{,}20''$. Latihan: Hitung panjang angular sebuah busur yang mencakup 85 piksel pada citra dengan skala $0{,}031''/\text{piksel}$ (khas NIRCam saluran pendek).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skrip pengunduhan API atau tutorial perangkat lunak pemrosesan FITS secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin keterlacakan penuh untuk seluruh studi kasus Buku 51 (Bab 2, 3, 15, 16, 17, 18). Sumber: [NASA_SMACS0723] NASA Science / STScI (2022); [Clowe2006] Clowe et al. (2006); [Eliasdottir2007] Elíasdóttir et al. (2007).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil gambar publisitas JPG terkompresi dari media populer untuk mengukur panjang busur atau radius Einstein tanpa skala WCS FITS resmi.</p>

  </details>

  <details>
  <summary><h3>F. Arah riset terbuka dekade mendatang dan penutup buku</h3></summary>

  <p><strong>Catatan:</strong> Menutup buku dengan peta pertanyaan riset aktif yang masih terbuka di bidang pembengkokan cahaya dan lensa gravitasi untuk dekade 2025–2035.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan topik penelitian atau proyek lanjutan di bidang lensing berdasarkan kesenjangan bukti yang teridentifikasi sepanjang buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian ketegangan $H_0$ dengan sampel besar kuasar &amp; supernova terlensa melalui <em>blinded analysis</em> TDCOSMO dan LSST</li>
    <li>Resolusi ketegangan $S_8$ melalui <em>cosmic shear</em> Tahap IV (Euclid, Rubin, Roman) dengan kontrol baryon &amp; IA terpadu</li>
    <li>Deteksi populasi lubang hitam terisolasi dan planet pengembara melalui mikrolensa astrometrik presisi tinggi</li>
    <li>Pemetaan detail substruktur halo gelap skala sub-galaksi ($10^6$–$10^8\,M_\odot$) untuk membedakan sifat materi gelap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan terbuka (<em>open frontier</em>): hipotesis ilmiah yang datanya sedang dibangun dan belum memiliki konsensus akhir definitif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur merancang topik studi lanjutan: (1) pilih satu sumber galat dominan (mis. MST, IA, atau <em>limb darkening</em>); (2) kaitkan dengan dataset baru yang siap mengatasi galat tersebut (mis. kinematika JWST/NIRSpec atau <em>astrometric microlensing</em> Roman/Gaia); (3) nyatakan metrik keberhasilan kuantitatif yang dapat diuji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terhitung (target proyeksi): Untuk menekan galat gabungan $H_0$ dari <em>time-delay cosmography</em> menjadi $\sim 1\%$ (saat ini $\sim 5$–$7\%$ pada TDCOSMO+SLACS dan SN Refsdal), dengan asumsi galat sistematis per lensa berhasil ditekan ke $5\%$ dan tidak berkorelasi penuh, diperlukan sampel efektif sekitar $N \approx (5\%/1\%)^2 = 25$ hingga $40$ lensa terkalibrasi kinematika resolusi tinggi. Latihan: Tentukan berapa banyak lensa independen yang dibutuhkan untuk menurunkan galat statistik acak dari $6\%$ menjadi $1{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Proyeksi jangka panjang ini bersifat indikatif berdasarkan kapasitas instrumen mutakhir yang telah terdokumentasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab <em>Aplikasi: Membengkokkan Cahaya dan Gravitational Lensing</em> secara utuh. Sumber: [Treu2024] Treu &amp; Shajib (2024); [Abbott2023] DES &amp; KiDS-1000 Collaboration (2023); [GarciaGarcia2024] García-García et al. (2024); [Li2026] Li et al. (2026).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan proyeksi kemampuan misi masa depan seolah-olah sudah menjadi hasil pengamatan yang selesai dan terbukti.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Kunci</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan berikut dikutip langsung dalam bagian Keterkaitan atau isi subbab Blueprint Buku 51. Tidak ada entri ensiklopedia daring umum yang digunakan sebagai sumber primer.</p>
<ul>
  <li><strong>[Abbott2023]</strong> Dark Energy Survey and Kilo-Degree Survey Collaboration (Abbott, T. M. C., et al.). (2023). DES Y3 + KiDS-1000: Consistent cosmology combining cosmic shear surveys. The Open Journal of Astrophysics, 6, 36. https://doi.org/10.21105/astro.2305.17173</li>
  <li><strong>[Abdelsalam1998]</strong> Abdelsalam, H. M., Saha, P., &amp; Williams, L. L. R. (1998). Non-parametric reconstruction of Abell 2218 from strong gravitational lensing. Monthly Notices of the Royal Astronomical Society, 294(4), 734–746.</li>
  <li><strong>[Bartelmann2001]</strong> Bartelmann, M., &amp; Schneider, P. (2001). Weak gravitational lensing. Physics Reports, 340(4–5), 291–472.</li>
  <li><strong>[Birrer2020]</strong> Birrer, S., Shajib, A. J., Galan, A., Millon, M., Treu, T., Agnello, A., et al. (2020). TDCOSMO IV: Hierarchical time-delay cosmography — joint inference of the Hubble constant and galaxy density profiles. Astronomy &amp; Astrophysics, 643, A165. https://doi.org/10.1051/0004-6361/202038861 (arXiv:2007.02941).</li>
  <li><strong>[Blandford1986]</strong> Blandford, R., &amp; Narayan, R. (1986). Fermat's principle, caustics, and the classification of gravitational lens images. The Astrophysical Journal, 310, 568–582.</li>
  <li><strong>[Bolton2008]</strong> Bolton, A. S., Burles, S., Koopmans, L. V. E., Treu, T., Gavazzi, R., Moustakas, L. A., Wayth, R., &amp; Schlegel, D. J. (2008). The Sloan Lens ACS Survey. V. The full ACS strong-lens sample. The Astrophysical Journal, 682(2), 964–984.</li>
  <li><strong>[Bradac2006]</strong> Bradač, M., Clowe, D., Gonzalez, A. H., Marshall, P., Forman, W., Jones, C., et al. (2006). Strong and weak lensing united. III. Measuring the mass distribution of the merging galaxy cluster 1ES 0657-558. The Astrophysical Journal, 652(2), 937–947.</li>
  <li><strong>[Clowe2006]</strong> Clowe, D., Bradač, M., Gonzalez, A. H., Markevitch, M., Randall, S. W., Jones, C., &amp; Zaritsky, D. (2006). A direct empirical proof of the existence of dark matter. The Astrophysical Journal Letters, 648(2), L109–L113. https://arxiv.org/abs/astro-ph/0608407</li>
  <li><strong>[Dyson1920]</strong> Dyson, F. W., Eddington, A. S., &amp; Davidson, C. (1920). A determination of the deflection of light by the Sun's gravitational field, from observations made at the total eclipse of May 29, 1919. Philosophical Transactions of the Royal Society of London A, 220, 291–333. https://w.astro.berkeley.edu/~kalas/labs/documents/dyson1920.pdf</li>
  <li><strong>[Einstein1936]</strong> Einstein, A. (1936). Lens-like action of a star by the deviation of light in the gravitational field. Science, 84(2188), 506–507.</li>
  <li><strong>[Eliasdottir2007]</strong> Elíasdóttir, Á., Limousin, M., Richard, J., Hjorth, J., Kneib, J.-P., Natarajan, P., Pedersen, K., Jullo, E., &amp; Paraficz, D. (2007). Where is the matter in the merging cluster Abell 2218? arXiv:0710.5636. https://arxiv.org/html/0710.5636v1</li>
  <li><strong>[Fomalont2009]</strong> Fomalont, E., Kopeikin, S., Lanyi, G., &amp; Benson, J. (2009). Progress in measurements of the gravitational bending of radio waves using the VLBA. The Astrophysical Journal, 699(2), 1395–1402. https://arxiv.org/pdf/0904.3992</li>
  <li><strong>[GarciaGarcia2024]</strong> García-García, C., Zuntz, J., Alonso, D., &amp; Ferreira, P. G. (2024). Cosmic shear constraints with updated redshift and intrinsic-alignment systematics. Journal of Cosmology and Astroparticle Physics. https://arxiv.org/abs/2403.13794</li>
  <li><strong>[Gaudi2012]</strong> Gaudi, B. S. (2012). Microlensing surveys for exoplanets. Annual Review of Astronomy and Astrophysics, 50, 411–453.</li>
  <li><strong>[Kaiser1993]</strong> Kaiser, N., &amp; Squires, G. (1993). Mapping the dark matter with weak gravitational lensing. The Astrophysical Journal, 404, 441–450.</li>
  <li><strong>[Kelly2023]</strong> Kelly, P. L., Rodney, S., Treu, T., Oguri, M., Chen, W., Zitrin, A., et al. (2023). Constraints on the Hubble constant from supernova Refsdal's reappearance. Science, 380(6649), eabh1322. https://pure.port.ac.uk/ws/portalfiles/portal/74320574/2305.06367v1.pdf</li>
  <li><strong>[Kneib1996]</strong> Kneib, J.-P., Ellis, R. S., Smail, I., Couch, W. J., &amp; Sharples, R. M. (1996). Hubble Space Telescope observations of the lensing cluster Abell 2218. The Astrophysical Journal, 471(2), 643–656.</li>
  <li><strong>[Kneib2004]</strong> Kneib, J.-P., Ellis, R. S., Santos, M. R., &amp; Richard, J. (2004). A probable z ~ 7 galaxy strongly lensed by the rich cluster A2218: Exploring the Dark Ages. The Astrophysical Journal, 607(2), 697–703.</li>
  <li><strong>[Kormann1994]</strong> Kormann, R., Schneider, P., &amp; Bartelmann, M. (1994). Isothermal elliptical gravitational lens models. Astronomy &amp; Astrophysics, 284, 285–299.</li>
  <li><strong>[Li2026]</strong> Li, Y. J., Li, J. J., Lin, Z. H., Liu, D. J., Dong, Y. W., Hao, C. J., &amp; Xu, Y. (2026). Gravitational Light Deflection with SKA-VLBI and Its Application to Precision Tests of General Relativity. Advancing Astrophysics with the SKA II (AASKAII/Li01). https://doi.org/10.48550/arXiv.2606.25549</li>
  <li><strong>[Longair2015]</strong> Longair, M. (2015). Bending space-time: A commentary on Dyson, Eddington and Davidson (1920) 'A determination of the deflection of light by the Sun's gravitational field'. Philosophical Transactions of the Royal Society A, 373(2039), 20140287. https://royalsocietypublishing.org/rsta/article/373/2039/20140287/114810/Bending-space-time-a-commentary-on-Dyson-Eddington</li>
  <li><strong>[NASA_SMACS0723]</strong> NASA Science (STScI). (2022). Webb's First Deep Field (NIRCam Image, SMACS 0723-73). https://science.nasa.gov/asset/webb/webbs-first-deep-field-nircam-image/</li>
  <li><strong>[Narayan1996]</strong> Narayan, R., &amp; Bartelmann, M. (1996). Lectures on gravitational lensing. arXiv:astro-ph/9606001.</li>
  <li><strong>[Navarro1997]</strong> Navarro, J. F., Frenk, C. S., &amp; White, S. D. M. (1997). A universal density profile from hierarchical clustering. The Astrophysical Journal, 490(2), 493–508.</li>
  <li><strong>[Paczynski1986]</strong> Paczyński, B. (1986). Gravitational microlensing by the galactic halo. The Astrophysical Journal, 304, 1–5. https://arxiv.org/html/1002.0332v2</li>
  <li><strong>[Rodney2016]</strong> Rodney, S. A., Strolger, L.-G., Kelly, P. L., Bradač, M., Brammer, G., Filippenko, A. V., et al. (2016). SN Refsdal: Photometry and time delay measurements of the first Einstein cross supernova. The Astrophysical Journal, 820(1), 50. https://arxiv.org/abs/1512.05734</li>
  <li><strong>[Schneider1992]</strong> Schneider, P., Ehlers, J., &amp; Falco, E. E. (1992). Gravitational Lenses. Berlin: Springer-Verlag.</li>
  <li><strong>[Squires1996]</strong> Squires, G., Kaiser, N., Babul, A., Fahlman, G., Woods, D., Neumann, D. M., &amp; Böhringer, H. (1996). The dark matter, gas, and galaxy distributions in Abell 2218: A weak gravitational lensing and X-ray analysis. The Astrophysical Journal, 461(2), 572–586. https://arxiv.org/abs/astro-ph/9507008</li>
  <li><strong>[Treu2024]</strong> Treu, T., &amp; Shajib, A. J. (2024). Strong lensing and time-delay cosmography. Living Reviews / PMC Review, PMC11182856. https://pmc.ncbi.nlm.nih.gov/articles/PMC11182856/</li>
  <li><strong>[Walsh1979]</strong> Walsh, D., Carswell, R. F., &amp; Weymann, R. J. (1979). 0957+561 A, B: Twin quasistellar objects or gravitational lens? Nature, 279, 381–384.</li>
  <li><strong>[Will2014]</strong> Will, C. M. (2014). The confrontation between general relativity and experiment. Living Reviews in Relativity, 17, 4.</li>
  <li><strong>[Zhdanov2020]</strong> Zhdanov, V. I., et al. (2020). Microlensing optical depth and observational surveys. ILMT Review. https://old.aries.res.in/~ilmt/Zhdanov+Al+Sl+NimILMT-2020.pdf</li>
</ul>
</details>
