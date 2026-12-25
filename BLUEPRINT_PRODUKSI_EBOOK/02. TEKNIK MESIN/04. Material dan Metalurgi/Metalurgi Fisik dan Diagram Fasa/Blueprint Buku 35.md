<h1>Studi Kasus Metalurgi Fisik: Rel, Pegas, dan Bantalan</h1>

<h2>Daftar Bab Buku 35</h2>

<p><strong>Identitas Buku:</strong> Bidang 02 Teknik Mesin | Cabang 04 Material dan Metalurgi | Rumpun Metalurgi Fisik dan Diagram Fasa | Nomor Buku 35 | Edisi Blueprint v1 (Terverifikasi Python &amp; Pustaka/Standar Industri 2015–2024).</p>

<p><strong>Batas Cakupan:</strong> Integrasi prinsip metalurgi fisik (diagram Fe–Fe<sub>3</sub>C, transformasi TTT/CCT, mekanisme penguatan, kelelahan, dan keausan) ke dalam lima studi kasus komponen baja kritis: (1) baja rel kereta api EN 13674-1 (R260 dan R350HT), struktur perlit halus, pendinginan kepala rel selektif (<em>head hardening</em>), dan retak kelelahan kontak; (2) baja pegas otomotif dan industri SAE J404 (AISI 5160 dan 9260), martensit temper sedang, efek silikon, <em>shot peening</em>, dekarburisasi, dan penggetasan hidrogen; (3) baja bantalan gelinding ASTM A295 / ISO 683-17 (AISI 52100 / 100Cr6 / SUJ2 / GCr15), anil sferoidisasi, austenitisasi parsial, temper ganda, perlakuan dingin, kebersihan inklusi, dan <em>grinding burn</em>; (4) kawat baja tarik dingin bermikrostruktur perlit <em>patented</em>; serta (5) rantai angkat paduan tempa <em>quench–temper</em> Grade 80/100. Mencakup matriks perbandingan lima komponen, protokol investigasi kegagalan dasar, serta penyusunan lembar spesifikasi material satu halaman. TIDAK merancang dimensi geometri penampang komponen (ranah Perancangan Mekanikal) dan TIDAK mengulang derivasi dasar buku 24–34.</p>

<p><strong>Peta Sumber Primer &amp; Daftar Pustaka Utama:</strong></p>
<ul>
<li><strong>Krauss, G. (2015).</strong> <em>Steels: Processing, Structure, and Performance</em> (2nd ed.). Materials Park, OH: ASM International. ISBN 978-1-62708-265-5 (e-book). DOI: 10.31399/asm.tb.spsp2.9781627082655. (<a href="https://dl.asminternational.org/technical-books/monograph/102/SteelsProcessing-Structure-and-Performance">ASM Digital Library</a>).</li>
<li><strong>Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018).</strong> <em>Materials Science and Engineering: An Introduction</em> (10th ed.). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-40549-8 (ePub) / 978-1-119-32159-0 (print). (<a href="https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498">Wiley</a>).</li>
<li><strong>Ashby, M. F. (2016).</strong> <em>Materials Selection in Mechanical Design</em> (5th ed.). Oxford: Butterworth-Heinemann. ISBN 978-0-08-100599-6.</li>
<li><strong>CEN. (2011+A1:2017).</strong> <em>EN 13674-1: Railway applications — Track — Rail — Part 1: Vignole railway rails 46 kg/m and above</em>. European Committee for Standardization. (Rujukan mutu baja rel R260: 260–300 HBW dan R350HT: 350–390 HBW; profil 60E1/60E2, 54E4, 49E1).</li>
<li><strong>ASTM International.</strong> <em>ASTM A295 / A295M: Standard Specification for High-Carbon Anti-Friction Bearing Steel</em> &amp; <strong>ISO 683-17:</strong> <em>Heat-treated steels, alloy steels and free-cutting steels — Part 17: Ball and roller bearing steels</em>. (Rujukan baja AISI 52100 / 100Cr6 / SUJ2 / GCr15).</li>
<li><strong>SAE International.</strong> <em>SAE J404: Chemical Compositions of SAE Alloy Steels</em>. (Rujukan komposisi baja pegas AISI 5160 dan AISI 9260).</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Integrasi Metalurgi Fisik ke Keputusan Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan alur pikir rekayasa rumpun Metalurgi Fisik dan Diagram Fasa: menghubungkan komposisi kimia, peta fasa, transformasi termal, serta mekanisme penguatan langsung ke spesifikasi rel, pegas, bantalan, kawat baja, dan rantai.</p>
  <details>
  <summary><h3>A. Segitiga Pemrosesan–Struktur–Sifat pada Komponen Kritis</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan antara sejarah termomekanis, struktur mikro, dan kinerja layanan pada komponen berbeban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun diagram alir pemrosesan–struktur–sifat untuk satu komponen baja struktural berbeban siklik.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga simpul utama paradigma rekayasa material; contoh konkret perbedaan target mikrostruktur antara rel (perlit halus), pegas (martensit temper sedang), dan bantalan (martensit temper rendah + karbida sferoid).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perlit: campuran lamelar $\alpha + \text{Fe}_3\text{C}$. Martensit temper: matriks ferit jenuh rendah dengan karbida halus terdispersi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan: (1) tetapkan mode pembebanan dan kegagalan dominan komponen; (2) tentukan sifat mekanis kritis; (3) pilih mikrostruktur sasaran; (4) rancang rute proses termomekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rel kereta api menuntut ketahanan aus sekaligus ketangguhan retak, sehingga diarahkan ke struktur perlit halus; bantalan bola menuntut tahan kontak Hertz tinggi, sehingga diarahkan ke martensit temper `60–65 HRC` dengan karbida halus. Latihan: Petakan sifat utama dan target mikrostruktur untuk pegas daun truk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang dimensi geometri penampang komponen yang menjadi cakupan rumpun Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup jembatan dari teori umum Buku 24–34 menuju studi kasus terpadu Buku 35. Sumber: Callister & Rethwisch (2018), Ch. 1 & Ch. 11; Krauss (2015), Ch. 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan satu perlakuan panas tunggal (misal kekerasan maksimum) untuk semua komponen mesin tanpa memperhitungkan tuntutan ketangguhan dan kelelahan.</p>
  </details>
  <details>
  <summary><h3>B. Menerjemahkan Persyaratan Layanan ke Indeks Material</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pendekatan indeks kinerja material Ashby untuk membandingkan kandidat baja pada rel, pegas, dan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggunakan indeks penyimpanan energi elastis dan ketahanan kontak untuk memeringkat kandidat baja.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria beban impak, lelah lentur, keausan luncur, dan kelelahan kontak gelinding (RCF); indeks energi elastis pegas ($\sigma_f^2 / E$); trade-off kekerasan versus ketangguhan patah ($K_{Ic}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas energi elastis per satuan volume: $u_e = \frac{\sigma_y^2}{2E}$, dengan $\sigma_y$ tegangan luluh (MPa) dan $E$ modulus elastisitas (MPa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tulis fungsi komponen dan kendala batas; (2) turunkan indeks material sasaran; (3) hitung nilai indeks bagi tiap kandidat baja pada kondisi perlakuan panas yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk baja pegas dengan $E = 207\text{ GPa}$ ($207000\text{ MPa}$) dan $\sigma_y = 1760\text{ MPa}$ (AISI 5160 hasil Q&T), energi elastis maksimum teoretis $u_e = 1760^2 / (2 \times 207000) = 7{,}48\text{ MJ/m}^3$. Dibandingkan baja struktural ringan ($\sigma_y = 250\text{ MPa}$, $u_e = 0{,}15\text{ MJ/m}^3$), kapasitasnya hampir 50 kali lipat. Latihan: Hitung $u_e$ untuk baja dengan $\sigma_y = 1400\text{ MPa}$ dan $E = 207\text{ GPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi berat struktur berbasis elemen hingga (FEA).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur kuantitatif untuk membandingkan pegas di Bab 5–7. Sumber: Ashby (2016), Ch. 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baja ber-kekerasan sangat tinggi untuk pegas dengan harapan kapasitas regangan naik, padahal kerentanan retak rapuh membuat batas lelah turun.</p>
  </details>
  <details>
  <summary><h3>C. Peta Komposisi Karbon dan Perlakuan Panas Empat Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kadar karbon dan posisi masing-masing keluarga baja (rel, pegas, bantalan, kawat/rantai) pada konteks diagram Fe–Fe$_3$C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menempatkan mutu EN 13674-1 R260/R350HT, AISI 5160/9260, AISI 52100, dan kawat baja eutektoid pada rentang kadar karbon yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang karbon: pegas (~0,55–0,65% C), rel (~0,62–0,82% C), kawat baja tarik tinggi (~0,75–0,85% C), bantalan (~0,95–1,10% C); alasan fisis pemilihan posisi hipoeutektoid, eutektoid, dan hipereutektoid.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar C nominal: AISI 5160 (`0,56–0,64% C`), EN R350HT (`~0,72–0,82% C`), AISI 52100 (`~1,0% C`, `~1,5% Cr`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) petakan kadar karbon tiap komponen; (2) periksa fasa proeutektoid yang mungkin muncul (ferit vs sementit jaringan); (3) cocokkan dengan perlakuan panas pencegah fasa rapuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja bantalan AISI 52100 (~1,0% C, hipereutektoid), pendinginan lambat biasa akan menumbuhkan jaringan sementit getas di batas butir austenit sehingga wajib melalui anil sferoidisasi (`≤207 HB`) sebelum pemesinan dan pengerasan. Latihan: Mengapa baja pegas umumnya dijaga di sekitar `0,6% C` bukan `1,0% C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penurunan garis $A_1, A_3, A_{cm}$ dasar yang sudah diulas di Buku 25.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 25 (Fe–Fe$_3$C) dan Buku 34 (keluarga baja) dengan Bab 2–12 Buku 35. Sumber: Krauss (2015), Ch. 15 & Ch. 18; ASTM A295.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kadar karbon tinggi selalu lebih baik untuk semua aplikasi beban siklik tanpa memperhitungkan jaringan karbida batas butir.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan Data Katalog vs Kinerja Komponen Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa uji tarik batang standar tidak cukup menjamin umur komponen rel, pegas, atau bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi minimal empat faktor metalurgi permukaan dan kebersihan baja yang tidak tercermin pada lembar data tarik katalog.</p>
  <h4>Poin bahasan</h4>
  <p>Peran dekarburisasi permukaan, kekasaran permukaan, tegangan sisa tekan vs tarik, dan distribusi inklusi non-logam (oksida, sulfida) pada umur lelah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketahanan lelah batas ketahanan ($\sigma_e$) komponen nyata selalu lebih rendah dari spesimen uji poles laboratorium tanpa faktor koreksi permukaan dan ukuran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit spesifikasi: (1) periksa sifat tarik/kekerasan inti; (2) periksa kedalaman dekarburisasi maksimum; (3) periksa peringkat inklusi (ASTM E45); (4) verifikasi tegangan sisa permukaan (misal *shot peening*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah baja bantalan AISI 52100 yang memiliki kekerasan permukaan `63 HRC` tetap dapat mengalami *spalling* prematur jika terdapat inklusi oksida keras berukuran puluhan mikrometer tepat di bawah permukaan kontak Hertz. Latihan: Sebutkan dua parameter inspeksi mutu baja yang wajib dicantumkan di sertifikat EN 10204 3.1 untuk baja bantalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik inspeksi ultrasonik atau arus pusar secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan inklusi bantalan di Bab 10 dan dekarburisasi pegas di Bab 7. Sumber: ASTM A295; Krauss (2015), Ch. 18 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji kekerasan Rockwell permukaan untuk meloloskan lot baja bantalan atau pegas tanpa memeriksa dekarburisasi dan inklusi.</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan Studi Kasus dan Integrasi Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan batasan tegas Buku 35 agar tetap fokus pada aspek metalurgi fisik dan pemilihan material, bukan manufaktur atau desain geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan isu yang diselesaikan dengan metalurgi fisik (Buku 35) dari isu desain geometri atau proses pemesinan/pengecoran.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang lingkup: baja rel (Bab 2–4), baja pegas (Bab 5–7), baja bantalan (Bab 8–10), kawat baja dan rantai (Bab 11–13), sintesis kegagalan & seleksi (Bab 14–18).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembagian tanggung jawab: Buku 35 (hubungan mikrostruktur–sifat–kegagalan); Perancangan Mekanikal (geometri, faktor keamanan); Teknik Produksi (permesinan, pengecoran, perakitan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: pada setiap analisis masalah komponen, pisahkan akar penyebab ke dalam tiga keranjang: geometri/beban, proses manufaktur, atau metalurgi material.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika rel mengalami keausan bergelombang (*corrugation*) di tikungan tajam, kajian metalurgi fokus pada jarak antarlamela perlit dan kekerasan `350–390 HBW` (R350HT), sedangkan jari-jari kelengkungan trek ditangani insinyur jalan rel. Latihan: Kategorikan penyebab patah pegas akibat goresan pahat versus dekarburisasi tungku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain elemen mesin (kalkulasi diameter kawat pegas atau umur katalog ISO 281 penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar masuk ke studi kasus pertama: Baja Rel (Bab 2). Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan cacat desain konsentrasi tegangan tajam dengan kegagalan pemilihan mutu baja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Studi Kasus Rel I: Beban Operasi dan Metalurgi Perlit Halus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah tuntutan kerja kepala rel kereta api dan alasan mengapa baja rel modern hampir seluruhnya mengandalkan struktur perlit penuh yang diperhalus jarak lamelanya.</p>
  <details>
  <summary><h3>A. Kondisi Pembebanan Roda–Rel: Kontak Hertz, Gelinding, dan Aus</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kombinasi tegangan tekan kontak tinggi, geser bawah permukaan, serta keausan luncur di tikungan jalur kereta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan zona keausan aus-abrasif di kepala rel dari zona tegangan lentur di kaki rel (*rail foot*).</p>
  <h4>Poin bahasan</h4>
  <p>Luas kontak kecil roda–rel (sekitar ukuran koin); beban gandar (*axle load*); fenomena *rolling contact fatigue* (RCF) seperti *head checks* dan *squats*; deformasi plastis permukaan (*plastic flow*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman tegangan geser maksimum kontak Hertz umumnya berada ratusan mikrometer hingga beberapa milimeter di bawah permukaan kontak kepala rel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) identifikasi beban gandar jalur (penumpang cepat vs angkutan barang berat); (2) petakan titik rawan aus di sisi gauge tikungan; (3) tentukan prioritas antara ketahanan aus dan ketangguhan retak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintasan angkutan batu bara atau bijih besi berbeban gandar tinggi, kepala rel mengalami tekanan kontak ekstrem berulang sehingga memerlukan mutu keras seperti R350HT (`350–390 HBW`) untuk membatasi laju aus dan deformasi plastis. Latihan: Jelaskan mengapa bagian kaki rel tetap menuntut ketangguhan tinggi meskipun tidak bersentuhan langsung dengan roda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan integral elastisitas kontak Hertz 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latar masalah bagi pemilihan struktur perlit halus pada Subbab 2B–2D. Sumber: EN 13674-1; Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap beban utama kepala rel hanya berupa beban lentur statis seperti balok jembatan biasa.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Baja Rel Memilih Struktur Perlit Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan gabungan kekuatan, ketahanan aus pengerasan regangan (*work hardening*), dan ketangguhan patah struktur perlit penuh dibanding martensit pada rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan perilaku aus dan retak rel perlit penuh terhadap struktur ferit–perlit lunak dan martensit rapuh.</p>
  <h4>Poin bahasan</h4>
  <p>Peran lamela sementit ($\text{Fe}_3\text{C}$) keras sebagai penguat aus; matriks ferit ulet yang mampu mengalami pengerasan regangan plastis di permukaan; kemudahan pengelasan *thermit/flash-butt* relatif dibanding baja martensitik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada komposisi mendekati eutektoid ($\sim 0{,}72\text{–}0{,}82\text{ wt\% C}$ dengan Mn), mikrostruktur setelah pendinginan terkendali mendekati $100\%$ perlit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hindari pembentukan ferit proeutektoid lunak yang menurunkan ketahanan aus; (2) hindari pula jaringan sementit proeutektoid batas butir yang memicu patah getas; (3) arahkan pendinginan ke hidung transformasi perlit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja rel standar EN 13674-1 mutu R260 dengan kekerasan `260–300 HBW` dan kekuatan tarik sekitar `900 MPa` mencapai perlit halus dari pendinginan udara terkendali tanpa perlakuan *quench–temper* mahal. Latihan: Mengapa munculnya martensit tak-ditemper pada permukaan rel akibat selip roda (*wheel burn*) sangat berbahaya?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan baja rel bainitik tanpa karbida generasi riset lanjut secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan peta TTT Buku 26 langsung pada rute pendinginan rel. Sumber: Krauss (2015), Ch. 15; EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira baja rel adalah baja karbon sedang yang di-*quench* menjadi martensit di seluruh penampang.</p>
  </details>
  <details>
  <summary><h3>C. Jarak Antarlamela Perlit dan Persamaan Penguatan Hall–Petch</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran jarak antarlamela perlit ($S_p$ atau $\lambda$) dengan kenaikan tegangan luluh dan ketahanan aus baja rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung estimasi perubahan kekuatan luluh ketika jarak antarlamela perlit diperhalus melalui pendinginan lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme penghambatan dislokasi oleh antarmuka ferit/sementit; ketergantungan jarak lamela pada derajat *undercooling* ($\Delta T$ di bawah $A_{e1}$); hubungan terbalik $S_p \propto 1/\Delta T$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk mirip Hall–Petch untuk baja perlitik penuh: $\sigma_y = \sigma_0 + k_p \, S_p^{-1/2}$ (atau ketergantungan $S_p^{-1}$ pada variasi literatur), dengan $S_p$ jarak antarlamela.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) peroleh parameter baseline $\sigma_0$ dan $k_p$ untuk seri baja uji; (2) bandingkan $S_p$ antara pendinginan udara (kasar, $\sim 250\text{–}300$ nm) dan *head-hardened* (halus, $\sim 100\text{–}150$ nm); (3) hitung kenaikan relatif $\Delta \sigma_y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila $\sigma_0 = 220\text{ MPa}$ dan $k_p = 180\text{ MPa}\cdot\mu\text{m}^{1/2}$ sebagai model ilustratif, memperhalus jarak lamela $S_p$ dari $0{,}25\,\mu\text{m}$ menjadi $0{,}10\,\mu\text{m}$ menaikkan kekuatan luluh dari $220 + 180 / \sqrt{0{,}25} = 580\text{ MPa}$ menjadi $220 + 180 / \sqrt{0{,}10} = 789\text{ MPa}$ (kenaikan $+36{,}0\%$). Latihan: Hitung perkiraan $\sigma_y$ pada model yang sama jika $S_p = 0{,}16\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $\sigma_0$ dan $k_p$ bervariasi bergantung kadar C, Mn, Cr, dan metode pengukuran stereologi lamela.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif keunggulan *head-hardened* di Bab 3. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai $S_p$ dalam nanometer ke konstanta $k_p$ yang bersatuan $\text{MPa}\cdot\mu\text{m}^{1/2}$ tanpa konversi satuan.</p>
  </details>
  <details>
  <summary><h3>D. Peran Unsur Paduan pada Baja Rel (Mn, Si, Cr, V)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi masing-masing unsur paduan minor dalam menjaga struktur perlit halus dan menekan transformasi tak diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merinci dampak penambahan Mn, Si, Cr, dan V terhadap kekuatan, ketahanan aus, dan risiko martensit lokal saat pengelasan rel.</p>
  <h4>Poin bahasan</h4>
  <p>Karbon (fraksi sementit & kekerasan); Mangan (menggeser eutektoid, menghaluskan perlit, deoksidator); Silikon (penguat larutan padat ferit); Kromium (memperhalus jarak lamela); Vanadium (mikropaduan pengendapan karbida V(C,N)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar tipikal baja rel mutu tinggi (misal R350HT / baja paduan): C `~0,72–0,82%`, Mn `~0,7–1,2%`, Si `~0,2–0,6%`, Cr opsional hingga `~0,5%`, V `~0,05%` (tergantung mutu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi fungsi tiap unsur; (2) periksa batas *carbon equivalent* (CE) agar tidak memicu retak las saat *flash-butt welding*; (3) seimbangkan kekuatan dengan kelayakan produksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan Cr kecil sekitar `0,3–0,5%` menurunkan suhu transformasi perlit sehingga memperhalus jarak lamela dan meningkatkan ketahanan aus di tikungan tajam tanpa mengorbankan kelenturan inti rel secara berlebihan. Latihan: Mengapa kadar fosfor (P) dan sulfur (S) wajib ditekan sangat rendah pada baja rel modern?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci persamaan ekuivalen karbon pengelasan (dirujuk ke Buku 32).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 34 (efek unsur paduan) ke desain mutu rel. Sumber: EN 13674-1; Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan Mn dan Cr secara berlebihan hingga membuat hidung TTT bergeser terlalu jauh ke kanan sehingga terbentuk martensit getas di jalur pendinginan standar.</p>
  </details>
  <details>
  <summary><h3>E. Standar Mutu Baja Rel: EN 13674-1 (R260 vs R350HT)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan spesifikasi mekanis dan aplikasi lintasan untuk dua mutu baja rel yang paling banyak dipakai di dunia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih antara mutu standar R260 dan mutu perlakuan panas R350HT berdasarkan kondisi trafik dan jari-jari tikungan.</p>
  <h4>Poin bahasan</h4>
  <p>R260: `260–300 HBW`, kekuatan tarik min ~`880–900 MPa`, jalur lurus/beban standar. R350HT: `350–390 HBW`, kekuatan tarik min ~`1175 MPa`, tikungan tajam/beban gandar berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Profil rel standar contoh: `60E1/60E2` (~`60,0–60,2 kg/m`), `54E4` (`54,3 kg/m`), `49E1` (`49,4 kg/m`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tinjau tonase tahunan (MGT) dan beban gandar; (2) periksa jari-jari lengkung jalur; (3) pilih R260 untuk efisiensi biaya jalur lurus dan R350HT untuk zona keausan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintasan kereta cepat dan angkutan berat di tikungan berjari-jari kecil, penggantian R260 (`260–300 HBW`) ke R350HT (`350–390 HBW`) memperpanjang umur pakai kepala rel dari keausan sisi secara signifikan meski biaya instalasi dan pengelasan lebih ketat. Latihan: Hitung persentase kenaikan kekerasan minimum dari R260 ke R350HT.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil AREMA Amerika secara lengkap; fokus pada kerangka EN 13674-1 sebagai rujukan utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dan membuka teknik perlakuan *head-hardened* di Bab 3. Sumber: EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rel R350HT di jalur cabang ringan berbiaya terbatas tanpa manfaat teknis yang sepadan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Studi Kasus Rel II: Perlakuan Head-Hardened dan Pengendalian Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bagaimana kepala rel diperkeras secara selektif hingga 350–390 HBW melalui pendinginan terkendali pasca-pengerolan panas tanpa mengubah kaki rel menjadi rapuh.</p>
  <details>
  <summary><h3>A. Prinsip Pendinginan Terkendali Selektif pada Kepala Rel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep pendinginan cepat terkendali (udara bertekanan, kabut air, atau larutan polimer) khusus di zona kepala rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menguraikan tujuan perlakuan *head-hardened* (in-line vs off-line) dan membedakannya dari *through-hardening*.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanfaatan panas sisa pengerolan akhir (*in-line slack quenching*) versus pemanasan ulang induksi (*off-line*); penekanan suhu transformasi perlit agar membentuk lamela sangat halus tanpa menyentuh kurva $M_s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu transformasi sasaran kepala rel berada di zona hidung perlit ($\sim 580\text{–}620\,^\circ\text{C}$) untuk meminimalkan $S_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah proses: (1) pastikan penampang kepala rel dalam keadaan austenit homogen; (2) semprotkan media pendingin terukur di kepala rel; (3) tahan laju pendinginan di bawah laju pendinginan kritis martensit; (4) lanjutkan pendinginan udara hingga suhu ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada produksi rel R350HT, semprotan kabut air atau polimer terkendali menghasilkan kekerasan `350–390 HBW` di permukaan lari hingga kedalaman sekitar `15–20 mm`, sedangkan bagian badan (*web*) dan kaki rel (*foot*) mendingin lebih lambat agar tetap tangguh. Latihan: Jelaskan mengapa semprotan air penuh (*water quench*) tanpa kontrol langsung berbahaya bagi rel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain nosel pendingin pabrik baja secara mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peta CCT Buku 26 langsung ke praktik industri rel. Sumber: EN 13674-1; Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap istilah *head-hardened* berarti pengerasan induksi martensitik lalu temper seperti poros roda gigi.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari Transformasi Martensit dan Bainit Tak Diinginkan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya lokal apabila laju pendinginan kepala rel terlalu agresif hingga melampaui hidung perlit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan konsekuensi kekerasan berlebihan lokal (martensit/bainit rapuh) terhadap patah mendadak rel.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi kurva pendinginan di peta CCT baja eutektoid; risiko terbentuknya pulau martensit keras (>500 HV) akibat pendinginan tak merata atau segregasi Mn/Cr di pusat kepala rel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan batas atas EN 13674-1 R350HT: `390 HBW` (selain verifikasi metalografi bebas jaringan martensit/bainit kontinyu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol mutu: (1) pantau kurva suhu pirometer optik sepanjang meja pendingin; (2) verifikasi gradien kekerasan dari permukaan hingga kedalaman `20 mm`; (3) lakukan pemeriksaan mikroskop optik pada zona segregasi tengah kepala rel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila satu nosel polimer mampat lalu terlepas mendadak, pendinginan lokal berlebih dapat memicu bainit atau martensit di sudut kepala rel yang kemudian menjadi titik awal retak kelelahan. Latihan: Mengapa segregasi karbon di tengah batang tuang (*bloom*) rel meningkatkan risiko munculnya martensit?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia larutan polimer *quench*.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas aman CCT sebelum membahas tegangan sisa pada Subbab 3C. Sumber: Krauss (2015), Ch. 15 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengejar angka kekerasan di atas `400 HBW` pada rel perlitik tanpa menyadari penurunan drastis ketangguhan retak.</p>
  </details>
  <details>
  <summary><h3>C. Tegangan Sisa akibat Pendinginan Non-Seragam dan Pelurusan Rol</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil tegangan sisa memanjang (tarik vs tekan) di kepala, badan, dan kaki rel setelah pendinginan dan *roller straightening*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan pengaruh tegangan sisa tarik di kaki rel terhadap perambatan retak lelah melintang.</p>
  <h4>Poin bahasan</h4>
  <p>Asal tegangan sisa termal akibat perbedaan massa kepala vs kaki rel; peran pelurusan dingin (*roller straightening*) dalam membalik profil tegangan sisa kepala dan kaki.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran tegangan sisa destruktif standar (*strain gauge saw-cut method*) pada EN 13674-1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) pahami perubahan bentuk melengkung (*camber*) saat rel mendingin; (2) kenali zona tarik kritis di tengah kaki rel; (3) verifikasi agar tegangan sisa memanjang memenuhi batas standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian rel R350HT pada profil `60E2`, `54E4`, dan `49E1` wajib mengendalikan tegangan sisa pasca-pelurusan karena tegangan sisa tarik tinggi di kaki rel mempercepat perambatan retak patah getas saat musim dingin atau beban impak roda datar (*flat wheel*). Latihan: Mengapa rel yang lebih ringan (`49E1`) umumnya cenderung memiliki tegangan sisa pendinginan lebih rendah dibanding profil berat (`60E2`)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik difraksi neutron untuk pemetaan tegangan sisa 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pengolahan termal ke integritas struktur dan Bab 4. Sumber: EN 13674-1; Krauss (2015), Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kontribusi tegangan sisa proses pelurusan rol terhadap kegagalan patah rel di lapangan.</p>
  </details>
  <details>
  <summary><h3>D. Gradien Kekerasan dan Kedalaman Pengerasan Efektif</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cara mengevaluasi profil kekerasan melintang kepala rel agar tahan terhadap keausan bertahun-tahun dan *rail grinding* berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menafsirkan kurva kekerasan (HBW) terhadap kedalaman dari permukaan lari (*running surface*).</p>
  <h4>Poin bahasan</h4>
  <p>Target kedalaman pengerasan kepala rel (`~15–20 mm`); penurunan kekerasan gradual ke arah badan rel (tidak jatuh mendadak); kaitannya dengan siklus penggerindaan perawatan (*reprofiling*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kekerasan antara permukaan kepala rel dan kedalaman tertentu menjadi indikator homogenitas perlakuan panas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah verifikasi: (1) potong irisan melintang kepala rel; (2) ukur HBW/HV pada garis vertikal tengah dan diagonal sudut gauge; (3) pastikan tidak ada *soft spot* akibat *decarburization*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kekerasan R350HT turun cepat dari `370 HBW` di permukaan menjadi `290 HBW` pada kedalaman hanya `5 mm`, maka setelah beberapa kali penggerindaan perawatan, lapisan keras habis dan laju aus meningkat drastis. Latihan: Mengapa profil kekerasan yang menurun landai lebih aman daripada lapisan keras tipis yang berhenti tajam?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur mesin gerinda rel lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kegagalan aus dan retak rel di Bab 4. Sumber: EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji kekerasan pada satu titik permukaan atas kepala rel tanpa memeriksa kedalaman dan sudut gauge.</p>
  </details>
  <details>
  <summary><h3>E. Pengelasan Rel Head-Hardened di Lapangan (Tantangan HAZ)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak panas pengelasan (*flash-butt* atau *thermit*) terhadap struktur perlit halus di kepala rel R350HT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan kemunculan zona lunak (*softened HAZ*) pada sambungan rel *head-hardened* dan mitigasi pendinginannya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanasan ulang lokal memicu austenitisasi diikuti pendinginan udara lambat (membentuk perlit lebih kasar/lunak) atau spheroidisasi karbida di batas $A_1$; fenomena cekungan lokal (*dipping*) akibat aus lebih cepat di HAZ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona terpengaruh panas (HAZ) di antara logam induk R350HT (`~370 HBW`) dan logam las dapat turun kekerasannya mendekati `~290–310 HBW` jika tidak dikontrol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) minimalkan masukan panas pengelasan (*flash-butt* dengan arus/tekanan optimal); (2) gunakan udara tekan terkendali pasca-las untuk menjaga kehalusan perlit di kepala rel tanpa memicu martensit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengelasan rel R350HT di jalur barang berat menuntut kontrol masukan panas lebih sempit dibandingkan R260 agar penurunan kekerasan di HAZ sesempit mungkin dan tidak memicu *battered weld* akibat tumbukan roda. Latihan: Jelaskan perbedaan risiko HAZ lunak (akibat perlit kasar) dengan risiko HAZ keras (akibat martensit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan *weld procedure specification* (WPS) lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dan membuka Bab 4 (kegagalan rel). Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelas rel *head-hardened* memakai parameter panas rel standar tanpa pendinginan terkendali pasca-las.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Studi Kasus Rel III: Mekanisme Kegagalan dan Ketangguhan Retak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas kegagalan khas baja rel di lapangan: aus abrasif, retak kontak gelinding (head checks/squats), patah rapuh melintang, dan pentingnya faktor intensitas tegangan K_Ic.</p>
  <details>
  <summary><h3>A. Kelelahan Kontak Gelinding (RCF): Head Checks dan Squats</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme retak mikro di permukaan kepala rel akibat regangan geser siklik roda–rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali asal *head checks* di sudut gauge tikungan dan kaitannya dengan batas ketangguhan retak baja rel.</p>
  <h4>Poin bahasan</h4>
  <p>Akumulasi regangan plastis terarah (*ratchetting*); inisiasi retak miring sudut dangkal; cabang retak menuju bawah (*downward branching*) yang berisiko memutus rel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas aman kedalaman retak ditentukan oleh perbandingan faktor intensitas tegangan kerja $K_I$ terhadap ketangguhan patah $K_{Ic}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) tingkatkan kekerasan permukaan (*head-hardened*) untuk memperlambat *ratchetting*; (2) lakukan penggerindaan preventif berkala sebelum retak berbelok turun ke penampang melintang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada lintasan tikungan padat, *head checks* tumbuh miring sejauh beberapa milimeter; jika tidak dihilangkan dengan penggerindaan preventif, satu retak dapat berbelok ke bawah di bawah beban lentur roda dan menyebabkan patah rel mendadak. Latihan: Mengapa kombinasi laju aus yang *terlalu rendah* (rel sangat keras) kadang membiarkan retak mikro RCF tumbuh lebih lama sebelum terhapus oleh aus alami?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inspeksi ultrasonik kereta uji retak rel (cakupan NDT).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kebutuhan verifikasi $K_{Ic}$ di Subbab 4B. Sumber: Krauss (2015), Ch. 15; EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekerasan setinggi mungkin selalu menghilangkan seluruh masalah kegagalan rel di tikungan.</p>
  </details>
  <details>
  <summary><h3>B. Ketangguhan Patah (K_Ic) dan Panjang Retak Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nilai ketangguhan patah baja rel perlitik terhadap ukuran retak maksimum yang masih aman sebelum patah getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung panjang retak kritis permukaan ($a_c$) menggunakan persamaan mekanika retak linear elastis sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Makna fisik $K_{Ic}$ ($\text{MPa}\cdot\sqrt{\text{m}}$); nilai khas baja rel perlitik modern (`~30–40 MPa√m`); pengaruh suhu rendah musim dingin terhadap penurunan $K_{Ic}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan retak kritis: $K_{Ic} = Y \sigma \sqrt{\pi a_c} \implies a_c = \frac{1}{\pi} \left(\frac{K_{Ic}}{Y \sigma}\right)^2$, dengan $Y$ faktor geometri retak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) catat tegangan tarik efektif $\sigma$ (beban lentur + tegangan sisa + termal); (2) masukkan $K_{Ic}$ baja rel dan faktor $Y$; (3) hitung $a_c$ dalam meter lalu konversi ke milimeter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk baja rel R350HT dengan $K_{Ic} = 36\text{ MPa}\cdot\sqrt{\text{m}}$, tegangan tarik efektif $\sigma = 280\text{ MPa}$, dan $Y = 1{,}12$ (retak tepi/permukaan), maka $a_c = \frac{1}{\pi} (36 / (1{,}12 \times 280))^2 = 0{,}00419\text{ m} = 4{,}19\text{ mm}$. Jika tegangan naik ke `350 MPa` akibat cuaca dingin ekstrem, $a_c$ turun drastis menjadi `2,68 mm`. Latihan: Hitung $a_c$ jika $K_{Ic} = 30\text{ MPa}\cdot\sqrt{\text{m}}$, $\sigma = 250\text{ MPa}$, dan $Y = 1{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis linear elastis valid pada kondisi regangan bidang (*plane strain*) dan retak tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metalurgi perlit (Bab 2–3) dengan batas keselamatan inspeksi. Sumber: Callister & Rethwisch (2018), Ch. 8 §8.5; EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa kenaikan tegangan tarik akibat suhu dingin memotong panjang retak kritis secara kuadratik.</p>
  </details>
  <details>
  <summary><h3>C. Inklusi Non-Logam dan Cacat Internal Kepala Rel (Tache Ovale)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana gelembung gas hidrogen (*hydrogen flaking / shatter cracks*) dan inklusi oksida memicu retak oval bawah permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan peran *vacuum degassing* dalam pabrikasi baja rel modern untuk mencegah kegagalan internal.</p>
  <h4>Poin bahasan</h4>
  <p>Asal hidrogen terlarut dalam baja cair; embrittlement lokal; peranan inklusi memanjang $\text{Al}_2\text{O}_3$/MnS sebagai nukleator retak bawah permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kadar hidrogen baja rel modern dikontrol sangat rendah (tingkat ppm tunggal melalui degassing vakum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) kendalikan proses peleburan bersih (*EAF/BOF + LF + VD*); (2) pantau inklusi dengan standar kebersihan; (3) uji ultrasonik seluruh panjang rel sebelum pengiriman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum penerapan *vacuum degassing*, retak internal oval (*tache ovale*) dapat tumbuh diam-diam di tengah kepala rel hingga memutus rel secara tiba-tiba. Proses baja bersih modern nyaris menghapus kegagalan jenis ini. Latihan: Mengapa cacat bawah permukaan lebih berbahaya jika tidak diuji ultrasonik dibandingkan retak aus permukaan biasa?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci proses kimia pemurnian tanur busur listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan kebutuhan kebersihan inklusi rel dengan standar lebih ketat pada baja bantalan (Bab 10). Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh retak rel selalu berawal dari permukaan kontak roda.</p>
  </details>
  <details>
  <summary><h3>D. Wheel Burn dan Transformasi Martensit Lokal Tak Terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis fenomena selip roda lokomotif yang memanaskan permukaan rel hingga austenit lalu mendingin cepat ke massa rel dingin di bawahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis kemunculan lapisan martensit putih getas (*white etching layer* / martensit tak-ditemper) akibat selip roda.</p>
  <h4>Poin bahasan</h4>
  <p>Pemanasan gesekan kilat melewati $A_{c1}/A_{c3}$; *self-quenching* sangat cepat oleh badan rel dingin; retak rambut melintang di lapisan martensit rapuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan martensit putih permukaan dapat melampaui kekerasan `600–700 HV` pada baja rel `0,75% C`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) kenali bercak kusam halus di permukaan kepala rel; (2) periksa kekerasan mikro lokal atau etsa untuk mendeteksi *white etching layer*; (3) gerinda hilang lapisan martensit getas sebelum retak menjalar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat roda lokomotif berputar selip di tanjakan basah, titik kontak mencapai $>900\,^\circ\text{C}$ dalam hitungan detik lalu langsung padam dingin begitu roda bergerak maju, meninggalkan lapisan tipis martensit getas yang segera retak halus di bawah roda berikutnya. Latihan: Mengapa massa rel yang dingin di bawah titik selip sanggup berperan sebagai media *quench* efektif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol traksi elektrik lokomotif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis kegagalan permukaan rel dengan fenomena *uncontrolled quench*. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan *wheel burn* dangkal tanpa penggerindaan dengan asumsi lapisan keras justru menambah ketahanan aus.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Audit Kegagalan Rel: Pohon Keputusan Metalurgi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh mode kegagalan rel Bab 4 ke dalam satu panduan investigasi cepat di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghubungkan ciri visual patahan rel dengan dugaan akar penyebab metalurgi dan tindakan korektif.</p>
  <h4>Poin bahasan</h4>
  <p>Peta diagnosis: aus abrasif tinggi $\to$ tingkatkan mutu/jarak lamela; *head checks* $\to$ gerinda preventif + kontrol *ratchetting*; patah rapuh tengah $\to$ cek $K_{Ic}$, inklusi, tegangan sisa; bercak retak halus $\to$ cek *wheel burn*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; matriks diagnosis 4 cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) dokumentasikan lokasi patahan (kepala, badan, kaki, atau las); (2) periksa bidang patahan (kelelahan halus vs getas berkilau); (3) cocokkan dengan peta diagnosis metalurgi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Patahan melintang dari kaki rel pada malam bersuhu dingin tanpa deformasi plastis menunjukkan kombinasi cacat permukaan kaki/korosi + tegangan sisa tarik + $K_{Ic}$ turun. Koreksi berfokus pada perlindungan korosi kaki rel dan kontrol pelurusan rol. Latihan: Susun daftar 3 pemeriksaan metalurgi pertama saat menemukan rel patah di dekat sambungan las.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan laporan investigasi komite keselamatan transportasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Rel (Bab 2–4) dan membuka studi kasus kedua: Baja Pegas (Bab 5). Sumber: EN 13674-1; Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan penyebab patah rel hanya dari satu foto luar tanpa memeriksa penampang patahan dan lokasi awal retak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Studi Kasus Pegas I: Kekuatan Elastis, Batas Lelah, dan Mutu Baja</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah alasan mengapa baja pegas dirancang dengan kadar karbon sedang (~0,55–0,65% C) plus Si atau Cr agar mencapai batas luluh tinggi dan ketahanan lelah luar biasa.</p>
  <details>
  <summary><h3>A. Fungsi Elastis Pegas dan Makna Batas Luluh Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tuntutan utama baja pegas: menyimpan energi elastis besar berulang kali tanpa mengalami deformasi permanen (*sagging/set*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghubungkan ketahanan *sagging* pegas dengan tegangan luluh ($\sigma_{0,2}$) dan batas elastis baja.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan kekuatan tarik ($R_m$) vs tegangan luluh ($R_{p0,2}$); rasio luluh tinggi ($\sigma_y / \sigma_{TS} \approx 0{,}85\text{–}0{,}92$) pada martensit temper; fenomena relaksasi tegangan pada pegas beban statis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Regangan elastis maksimum: $\varepsilon_{\max} = \sigma_y / E$. Karena $E$ semua baja hampir sama (~`207 GPa`), menaikkan $\varepsilon_{\max}$ hanya mungkin lewat kenaikan $\sigma_y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan beban kerja berada jauh di bawah $\sigma_y$; (2) pilih baja dengan kemampuan pengerasan (*hardenability*) sesuai ketebalan daun/kawat; (3) arahkan mikrostruktur ke martensit temper seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja pegas AISI 5160 hasil Q&T (`E = 207 GPa`, $\sigma_y = 1760\text{ MPa}$), regangan elastis maksimumnya mencapai $1760 / 207000 = 0{,}0085$ (`0,85%`), dibandingkan baja lunak (`250 MPa`) yang hanya `0,12%`. Latihan: Hitung regangan elastis maksimum baja dengan $\sigma_y = 1550\text{ MPa}$ dan $E = 207\text{ GPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus defleksi heliks atau pegas daun.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks energi elastis Bab 1B langsung ke pemilihan baja pegas. Sumber: SAE J404; Krauss (2015), Ch. 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba meningkatkan fleksibilitas pegas dengan memilih baja ber-modulus $E$ lebih rendah — padahal semua baja karbon dan paduan memiliki $E$ hampir konstan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Mutu Baja Pegas: AISI 1080, 5160, 6150, dan 9260</h3></summary>
  <p><strong>Catatan:</strong> Memetakan komposisi kimia dan keunggulan spesifik empat keluarga baja pegas utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih mutu baja pegas berdasarkan ukuran penampang, risiko *sagging*, dan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>AISI 1080 (karbon polos, mampu keras rendah, hanya untuk kawat/bilah tipis); AISI 5160 (`0,56–0,64% C`, `0,70–0,90% Cr`, tangguh untuk pegas daun truk); AISI 6150 (`Cr–V`, ukuran butir halus & tahan lelah); AISI 9260 (`0,56–0,64% C`, `1,8–2,2% Si`, tahan pelunakan temper).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang komposisi AISI 5160 (SAE J404): C `0,56–0,64%`, Mn `0,75–1,00%`, Cr `0,70–0,90%`, Si `0,15–0,35%`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) cek ketebalan penampang pegas terhadap mampu keras; (2) periksa suhu kerja (jika hangat, utamakan paduan Si tinggi seperti 9260); (3) tinjau kebutuhan ketangguhan impak (5160/6150).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas daun truk berat berpenampang tebal memakai AISI 5160 karena tambahan Cr `0,70–0,90%` menjamin pengerasan tembus hingga inti saat *oil quench*. Sebaliknya, AISI 1080 gagal mengeras penuh pada penampang tebal tersebut sehingga bagian inti melunak. Latihan: Mengapa AISI 9260 populer pada aplikasi yang menuntut ketahanan lentur tinggi meski rawan dekarburisasi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas baja pegas tahan karat seperti 17-7PH atau superalloy Inconel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 33 (Jominy/$D_I$) dan Buku 34 ke aplikasi pegas nyata. Sumber: SAE J404; Krauss (2015), Ch. 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap AISI 5160 setara dengan 51CrV4 (paduan Cr–V) padahal 5160 tidak mengandung vanadium.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Silikon Tinggi (AISI 9260) Meningkatkan Performa Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran metalurgi silikon (`1,8–2,2%`) dalam memperkuat matriks ferit dan menunda pelunakan selama *tempering*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis mengapa AISI 9260 menahan kekerasan lebih tinggi pada suhu temper yang sama dibanding baja karbon biasa.</p>
  <h4>Poin bahasan</h4>
  <p>Penguatan larutan padat substitusional Si di dalam ferit; efek Si menghambat pertumbuhan/koarsening sementit pada tahap ketiga *tempering* ($\sim 250\text{–}400\,^\circ\text{C}$); sisi negatif: mempercepat dekarburisasi permukaan saat pemanasan terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan khas AISI 9260: `57–59 HRC` pada temper rendah `200 °C`, dan `45–50 HRC` pada temper pegas (`~400–480 °C`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemrosesan: (1) kendalikan atmosfer tungku pemanasan untuk mencegah dekarburisasi; (2) pilih suhu temper sesuai kompromi kekerasan–ketangguhan target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada temper sekitar `420 °C`, baja karbon biasa melunak jauh lebih cepat daripada baja Si–Mn 9260 karena silikon menunda difusi karbon yang membentuk sementit kasar, sehingga mempertahankan batas elastis tinggi sekaligus memulihkan ketangguhan. Latihan: Sebutkan satu tindakan wajib di tungku saat memanaskan AISI 9260 untuk mencegah kerugian umur lelah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme transformasi austenit sisa menjadi ferit bebas-karbida pada baja nanobainitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan optimasi *tempering* di Bab 6. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanaskan baja silikon tinggi di tungku udara terbuka berlama-lama sehingga terbentuk lapisan ferit lunak terdekarburisasi di permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Batas Lelah (Fatigue Limit) dan Kurva S–N Baja Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekerasan dan kekuatan tarik hasil temper dengan perilaku batas lelah pegas di bawah jutaan siklus beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa batas lelah baja tidak lagi naik linear setelah kekuatan tarik melampaui sekitar `1400–1600 MPa`.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan empiris $\sigma_e \approx 0{,}5\,\sigma_{TS}$ pada baja kekuatan rendah–sedang; pelandaian dan penurunan batas lelah pada kekuatan sangat tinggi akibat sensitivitas takik & inklusi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk baja tipikal: $\sigma_e \approx 0{,}5\,\sigma_{TS}$ untuk $\sigma_{TS} \le 1400\text{ MPa}$; di atas itu $\sigma_e$ sangat bergantung pada kebersihan baja dan kehalusan permukaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) cek target kekuatan tarik; (2) periksa apakah permukaan dipoles atau di-*shot peen*; (3) pastikan tidak ada cacat permukaan yang bertindak sebagai pemusat tegangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah baja pegas dengan $\sigma_{TS} = 1300\text{ MPa}$ diperkirakan memiliki batas lelah spesimen poles ideal sekitar `650 MPa`. Namun jika $\sigma_{TS}$ dipaksa ke `2100 MPa` tanpa kontrol inklusi dan permukaan sempurna, sensitivitas cacat melonjak sehingga umur lelah aktual justru turun. Latihan: Mengapa pegas katup mesin (*valve spring*) yang mengalami ratusan juta siklus sangat sensitif terhadap goresan mikro?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram Goodman/Soderberg untuk beban rata-rata (cakupan Perancangan Mekanikal).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa pegas tidak dioperasikan pada kondisi *as-quenched* atau temper sangat rendah. Sumber: Callister & Rethwisch (2018), Ch. 8 §8.8–8.11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi rumus $\sigma_e = 0{,}5\,\sigma_{TS}$ secara membabi buta hingga `2200 MPa`.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Ukuran Butir Austenit pada Ketahanan Patah Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keuntungan struktur butir halus (melalui kontrol suhu austenitisasi atau unsur V pada AISI 6150) untuk pegas beban impak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan penambahan vanadium kecil (`0,15–0,25%`) pada baja pegas AISI 6150 untuk menjaga kehalusan butir.</p>
  <h4>Poin bahasan</h4>
  <p>Penguncian batas butir austenit oleh partikel V(C,N) (*Zener pinning*); penurunan suhu transisi ulet–getas; peningkatan ketahanan retak lelah dan impak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin besar nomor ukuran butir ASTM (misal 8–10 dibanding 4–5), makin halus butir dan makin tangguh pegas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) jaga suhu austenitisasi tidak terlalu tinggi di atas $A_{c3}$; (2) batasi waktu tahan agar butir tidak tumbuh kasar; (3) verifikasi ukuran butir pada sampel metalografi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penambahan vanadium pada AISI 6150 mencegah pengasaran butir austenit selama pemanasan pembentukan panas, sehingga menghasilkan paket martensit temper lebih halus dengan ketangguhan lebih baik dibanding 5160 untuk aplikasi beban impak tinggi. Latihan: Mengapa *overheating* di tungku tempa selalu menurunkan ketangguhan pegas meskipun suhu *tempering* sudah benar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci persamaan kinetika pertumbuhan butir normal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman komposisi baja pegas sebelum masuk ke perlakuan panas di Bab 6. Sumber: Krauss (2015), Ch. 16 & Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh kerusakan akibat *overheating* di tungku austenitisasi akan otomatis hilang begitu pegas ditemper di suhu menengah.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Pegas Bentuk Panas vs Pegas Bentuk Dingin</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua rute manufaktur pegas utama dari sisi struktur mikro yang terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan kapan pegas dibentuk panas lalu di-Q&T (pegas daun, koil suspensi besar) versus dibentuk dingin dari kawat tarik keras (pegas kecil).</p>
  <h4>Poin bahasan</h4>
  <p>Rute bentuk panas (*hot-coiled*): austenitisasi $\to$ pembentukan $\to$ *oil quench* $\to$ *temper*. Rute bentuk dingin (*cold-coiled*): kawat *patented* & tarik dingin (*music wire*) atau *oil-tempered wire* $\to$ penggulungan $\to$ *stress relief* suhu rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu *stress relief* pasca-penggulungan dingin umumnya berada di kisaran `200–300 °C` untuk menjaga kekuatan tarik kawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemilihan rute: (1) periksa diameter kawat/tebal daun (umumnya >10–12 mm menggunakan bentuk panas); (2) cek ketahanan terhadap *sagging*; (3) pastikan tahap akhir menghilangkan tegangan sisa tarik berbahaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas daun truk dan koil suspensi mobil dibentuk panas dan di-Q&T (target `45–54 HRC`), sedangkan pegas ballpoint dan pegas koil kecil dibuat dari kawat baja tarik dingin yang cukup diberi *stress relief* setelah digulung. Latihan: Mengapa pegas bentuk dingin tetap perlu di-*stress relief* di suhu rendah setelah penggulungan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme mesin *spring coiler* otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju studi kasus kawat baja di Bab 11. Sumber: Krauss (2015), Ch. 15 & Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan *stress relief* pada kawat pegas tarik dingin pada suhu terlalu tinggi (>450 °C) sehingga memicu rekristalisasi dan menghilangkan penguatan regangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Studi Kasus Pegas II: Austenitisasi, Quenching, dan Tempering</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci parameter perlakuan panas untuk baja pegas: target 90–95%+ martensit saat quench, pemilihan suhu temper 400–500 °C untuk rasio kekuatan–ketangguhan optimal, dan bahaya kerapuhan temper.</p>
  <details>
  <summary><h3>A. Pemilihan Suhu Austenitisasi dan Media Quench Minyak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan pemakaian minyak hangat (bukan air) sebagai media *quench* standar pada baja pegas paduan seperti 5160 dan 9260.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menentukan kisaran suhu austenitisasi (`Ac3 + 30–50 °C`) dan menjelaskan pencegahan distorsi/retak *quench*.</p>
  <h4>Poin bahasan</h4>
  <p>Suhu austenitisasi tipikal AISI 5160/9260 (`~815–870 °C`); peran Cr/Si/Mn menggeser hidung CCT ke kanan sehingga *oil quench* sudah memadai untuk membentuk martensit tanpa retak termal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang estimasi suhu kritis $A_{c3}$ AISI 9260 (dengan Si ~2%): lebih tinggi dari baja karbon polos (~`842 °C` karena Si menaikkan $A_{c1}$ dan $A_{c3}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan baja telah dipanaskan merata hingga seluruhnya austenit; (2) lindungi permukaan dengan atmosfer terkendali; (3) celupkan ke minyak *quench* teragitasi (`~50–70 °C`); (4) segera lanjutkan ke *tempering* sebelum pegas dingin terlalu lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja pegas AISI 9260, efek silikon `2%` menaikkan $A_{c1}$ ke sekitar `772 °C` dan $A_{c3}$ ke sekitar `842 °C`, sehingga suhu austenitisasi harus berada di rentang atas (~`850–870 °C`) untuk menghindari ferit sisa tak-terlarut sebelum *quench*. Latihan: Mengapa menunda proses *tempering* berjam-jam setelah *quench* meningkatkan risiko retak tunda (*delayed quench cracking*)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain sistem agitasi tangki *quench*.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip mampu keras Buku 33 pada baja pegas. Sumber: Krauss (2015), Ch. 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencelupkan pegas paduan 5160 atau 9260 ke dalam air dingin yang memicu tegangan termal ekstrem dan retak *quench*.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Suhu Tempering (400–500 °C) untuk Keseimbangan Sifat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa baja pegas hampir selalu ditemper di zona menengah (`~400–500 °C`) untuk menghasilkan kekerasan `45–54 HRC`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membaca kurva kekerasan–ketangguhan terhadap suhu temper dan memilih jendela temper yang aman bagi pegas.</p>
  <h4>Poin bahasan</h4>
  <p>Evolusi struktur selama *tempering*: presipitasi karbida halus, pelepasan karbon berlebih dari martensit tetragonal (BCT) menjadi ferit kubik (BCC), penurunan tegangan sisa *quench*, dan kenaikan ketangguhan impak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kekerasan umum baja pegas otomotif: `45–50 HRC` (atau hingga `50–54 HRC` untuk pegas daun/torsi tertentu seperti AISI 5160).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tetapkan rentang kekerasan target; (2) baca kurva temper spesifik mutu baja; (3) hindari jendela kerapuhan temper (*tempered martensite embrittlement*, Subbab 6C); (4) verifikasi kekerasan di permukaan dan inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika AISI 9260 ditemper di `200 °C`, kekerasannya tinggi (`57–59 HRC`) tetapi terlalu getas untuk beban impak suspensi; saat ditemper pada rentang `420–480 °C`, kekerasannya turun ke `45–50 HRC` dengan ketahanan lelah dan ketangguhan jauh lebih optimal. Latihan: Jelaskan mengapa kenaikan suhu temper selalu menukar kekerasan dengan ketangguhan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan parameter tempering Hollomon–Jaffe secara penuh (dibahas ringkas di 6E).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti pengendalian mutu perlakuan panas pegas. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan suhu temper rendah (`150–180 °C`, milik baja bantalan) pada pegas suspensi sehingga pegas patah getas saat menghantam lubang jalan.</p>
  </details>
  <details>
  <summary><h3>C. Menghindari Kerapuhan Tempered Martensite (TME)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali jendela suhu berbahaya sekitar `260–370 °C` di mana ketangguhan impak baja karbon/paduan justru merosot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan metalurgi fenomena *tempered martensite embrittlement* (TME) dan cara menghindarinya pada desain jadwal *tempering*.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi austenit sisa batas *lath* martensit menjadi film karbida kontinu selama pemanasan ulang di `~260–370 °C`; segregasi pengotor P/S di batas butir austenit awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zona hindar TME umum: `260–370 °C` (tergantung kadar Si dan paduan lain; Si menggeser sedikit ke atas).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) hindari mengatur suhu *tempering* di dalam lembah TME; (2) geser suhu temper ke atas lembah (misal `>400 °C` untuk pegas); (3) tekan kadar pengotor P dan S.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pengujian impak Charpy beberapa baja paduan menengah, ketangguhan justru turun tajam bila ditemper di `300 °C` dibandingkan `200 °C`, lalu baru pulih tinggi di atas `400 °C`. Karena pegas otomotif ditemper di `400–500 °C`, ia melewati zona aman di atas lembah TME. Latihan: Apa perbedaan antara TME (`~260–370 °C`) dan *temper embrittlement* reversibel (`~375–575 °C` pada pendinginan lambat)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme segregasi antimoni/timah tingkat atomik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi ketelitian pemilihan suhu temper Subbab 6B. Sumber: Krauss (2015), Ch. 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan suhu temper di tengah jendela `300–350 °C` hanya karena melihat kurva kekerasan sedang menurun halus tanpa mengecek kurva energi impak.</p>
  </details>
  <details>
  <summary><h3>D. Ketahanan Aus Permukaan dan Perlakuan Shot Peening</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana *shot peening* membentuk lapisan tegangan sisa tekan tipis di permukaan pegas untuk menahan inisiasi retak lelah dan keausan ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mekanisme fisik peningkatan umur lelah pegas akibat *shot peening* dan mengapa kekerasan awal harus seimbang.</p>
  <h4>Poin bahasan</h4>
  <p>Deformasi plastis lokal akibat tembakan bola baja kecil; pembentukan tegangan sisa tekan (*compressive residual stress*) pada kedalaman ratusan mikrometer; penghambatan pembukaan retak lelah permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan sisa tekan permukaan menutup retak mikro sehingga mengurangi faktor intensitas tegangan efektif $K_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah aplikasi: (1) selesaikan Q&T dan inspeksi kekerasan; (2) lakukan *shot peening* terkendali (intensitas Almen dan cakupan 100%); (3) hindari pemanasan ulang tinggi pasca-*peening* agar tegangan sisa tekan tidak hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas daun truk AISI 5160 dan pegas koil suspensi modern hampir selalu diberi *shot peening* pada sisi tarik maksimumnya; tanpa menggeser komposisi kimia, proses ini dapat melipatgandakan umur lelah pada beban siklik tinggi. Latihan: Mengapa memanaskan pegas di atas `300–350 °C` setelah *shot peening* akan menghapus sebagian besar manfaat *peening*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci metode kalibrasi strip Almen.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tegangan sisa tekan Bab 3C ke peningkatan umur lelah pegas. Sumber: Krauss (2015), Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan intensitas *shot peening* terlalu tinggi (*over-peening*) yang justru merusak kehalusan permukaan dan memicu retak mikro.</p>
  </details>
  <details>
  <summary><h3>E. Parameter Hollomon–Jaffe untuk Kesetaraan Suhu dan Waktu Temper</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan trade-off antara suhu dan waktu tahan selama proses *tempering* pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung parameter Hollomon–Jaffe untuk mengecek kesetaraan dua kombinasi suhu–waktu temper.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep bahwa waktu temper lebih lama dapat menggantikan sedikit penurunan suhu (dan sebaliknya) karena *tempering* dikendalikan oleh difusi karbon yang aktif secara termal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Hollomon–Jaffe: $P = T (C + \log_{10} t)$, dengan $T$ suhu mutlak (K), $t$ waktu tahan (jam), dan $C \approx 20$ untuk baja karbon/paduan rendah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) konversi suhu dari $^\circ\text{C}$ ke Kelvin ($T = T_C + 273{,}15$); (2) hitung $\log_{10}(t)$ dalam jam; (3) hitung $P$; (4) bandingkan dua jadwal *tempering*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Temper `450 °C` ($723{,}15\text{ K}$) selama `1` jam ($\log_{10} 1 = 0$) dengan $C=20$ memberikan $P = 723{,}15 \times 20 = 14463$. Jika waktu dinaikkan ke `2` jam ($\log_{10} 2 = 0{,}3010$), untuk nilai $P$ yang sama suhu cukup $T = 14463 / 20{,}3010 = 712{,}4\text{ K}$ (`439,3 °C`). Latihan: Hitung parameter $P$ untuk temper `480 °C` selama `1,5` jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini empiris dan tidak memperhitungkan perbedaan laju pemanasan inti komponen tebal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mengantar ke analisis kegagalan pegas di Bab 7. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suhu dalam derajat Celsius alih-alih Kelvin ke dalam rumus Hollomon–Jaffe.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Studi Kasus Pegas III: Kegagalan Lelah, Dekarburisasi, dan Korosi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tiga musuh utama umur pakai pegas: lapisan dekarburisasi lunak di permukaan, retak korosi-lelah, serta konsentrasi tegangan akibat cacat fisik dan pengelasan.</p>
  <details>
  <summary><h3>A. Dekarburisasi Permukaan sebagai Pemicu Retak Lelah Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana kehilangan karbon beberapa puluh mikrometer di permukaan pegas menghancurkan umur lelahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali lapisan ferit lunak terdekarburisasi pada mikrograf dan menghitung penurunannya terhadap ketahanan permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Reaksi oksidasi karbon permukaan dengan udara/uap air pada suhu austenitisasi; penurunan kekuatan luluh lokal di serat terluar (tempat tegangan lentur/torsi maksimum).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pembebanan lentur/torsi pegas, tegangan kerja tertinggi berada tepat di permukaan ($r = r_{\max}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inspeksi: (1) potong melintang pegas dan etsa dengan Nital; (2) periksa lapisan putih lunak (*total decarburization*) dan pita penurunan kekerasan (*partial decarburization*); (3) ukur kedalaman dan bandingkan dengan batas spesifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas daun AISI 9260 yang mengalami dekarburisasi sedalam `0,15 mm` hanya memiliki kekerasan permukaan sekitar `25–30 HRC` meski kekerasan inti mencapai `48 HRC`. Retak lelah langsung terbentuk di serat terluar lunak tersebut pada umur jauh di bawah desain. Latihan: Jelaskan mengapa dekarburisasi pada permukaan *tengah* penampang netral tidak sefatal di permukaan terluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi difusi hukum Fick untuk profil karbon dekarburisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peringatan tungku Bab 5C dan 6A ke kasus kegagalan nyata. Sumber: Krauss (2015), Ch. 17 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai lulus suatu pegas hanya dari pembacaan kekerasan inti setelah lapisan luar digerinda habis saat persiapan sampel.</p>
  </details>
  <details>
  <summary><h3>B. Korosi Lelah dan Penggetasan Hidrogen pada Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menerangkan efek sinergis beban siklik dengan air/garam jalan raya serta risiko patah getas akibat hidrogen pasca-pelapisan seng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan retak korosi-lelah (pit korosi sebagai awal retak) dari penggetasan hidrogen (*hydrogen embrittlement*) pasca-*electroplating*.</p>
  <h4>Poin bahasan</h4>
  <p>Pitting korosi pada pegas suspensi jalan raya; penyerapan hidrogen atomik selama *acid pickling* dan *electroplating* pada baja $>1000\text{ MPa}$; kebutuhan proses *baking* pelepasan hidrogen segera pasca-pelapisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas ambang sensitivitas penggetasan hidrogen baja umumnya meningkat tajam di atas kekuatan tarik `~1000–1200 MPa` (`>32–36 HRC`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) lindungi pegas suspensi dengan cat *epoxy/powder coating* utuh; (2) bila dilakukan pelapisan elektro, wajib lakukan *baking* (misal `190–220 °C` selama beberapa jam, dengan batas tidak merusak *temper* pegas) segera setelah pelapisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas klip kecil berkekuatan tinggi (`48 HRC`) yang diberi *zinc plating* tanpa *baking* dapat patah getas intergranular dalam beberapa jam saat dipasang pada beban statis. Latihan: Mengapa pegas koil suspensi mobil modern umumnya dilapisi *powder coating* tebal di atas permukaan hasil *shot peening*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elektrokimia reaksi pelarutan korosi secara mendalam (cakupan rumpun Korosi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kesenjangan antara kegagalan mekanis dan lingkungan operasi nyata. Sumber: Callister & Rethwisch (2018), Ch. 8 & Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelapisan seng elektro selalu membuat pegas lebih awet tanpa memperhitungkan masuknya hidrogen.</p>
  </details>
  <details>
  <summary><h3>C. Cacat Goresan, Tanda Alat, dan Larangan Mengelas Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sensitivitas takik ekstrem pada baja pegas dan alasan mutlak mengapa pegas tidak boleh diperbaiki dengan las.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menunjukkan bagaimana perubahan mikrostruktur akibat panas las menciptakan titik awal patah seketika pada pegas.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor konsentrasi tegangan $K_t$ akibat goresan/pukulan palu; pembentukan martensit tak-ditemper rapuh dan zona lunak HAZ saat pengelasan baja `0,6% C` seperti AISI 5160.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan batas lelah akibat takik: $K_f = 1 + q (K_t - 1)$, dengan $q$ sensitivitas takik yang tinggi pada baja kuat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) tangani permukaan kawat/daun pegas agar bebas goresan; (2) cegah kontak las titik/busur tak sengaja (*arc strike*) pada bodi pegas; (3) ganti pegas yang patah alih-alih mengelas ulang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja pegas dengan $q = 0{,}85$, sebuah goresan tajam berfaktor $K_t = 2{,}5$ menaikkan faktor konsentrasi lelah menjadi $K_f = 1 + 0{,}85(2{,}5 - 1) = 2{,}275$, memangkas tegangan nominal aman lebih dari separuhnya. Latihan: Hitung $K_f$ jika permukaan diperhalus sehingga $K_t = 1{,}4$ dengan $q = 0{,}85$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci metode perhitungan $K_t$ geometri takik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat hubungan kualitas permukaan Bab 5D dengan prosedur perawatan bengkel. Sumber: Callister & Rethwisch (2018), Ch. 8 §8.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengelas pegas daun truk yang patah sebagai 'perbaikan sementara' yang justru menghasilkan retak rapuh berbahaya di jalan raya.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Patahan (Fractography) Pegas Patah Lelah vs Beban Lebih</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengamatan ciri makroskopis bidang patahan pegas untuk membedakan kegagalan lelah bertahap dari patah beban lebih tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi zona awal retak, *beach marks*, dan zona patah akhir (*overload zone*) pada permukaan patahan pegas.</p>
  <h4>Poin bahasan</h4>
  <p>Lokasi awal retak (hampir selalu di permukaan luar); arah patahan heliks ($45^\circ$ pada torsi pegas koil); permukaan halus (*fatigue zone*) versus kasar berserabut/getas (*final fracture*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pegas koil beban torsi, retak lelah merambat tegak lurus tegangan tarik utama, membentuk sudut khas $\sim 45^\circ$ terhadap sumbu kawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) satukan kedua potongan pegas dengan hati-hati tanpa menggores bidang patah; (2) cari titik asal retak pada permukaan luar; (3) periksa apakah ada pit korosi, goresan, atau dekarburisasi di titik asal tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pegas koil suspensi yang patah karena korosi lelah, area sekitar titik asal di sisi dalam lilitan tampak berkarat dan halus (*beach marks*), lalu sisanya menunjukkan patah miring cepat saat penampang tersisa tak lagi sanggup menahan beban kendaraan. Latihan: Mengapa patah lurus tegak lurus sumbu kawat jarang terjadi pada pegas koil beban normal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis *striations* menggunakan SEM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi padanan paralel analisis kegagalan rel Bab 4E. Sumber: Callister & Rethwisch (2018), Ch. 8 §8.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan beban kejut berlebih sebagai penyebab utama hanya karena kendaraan sempat melewati lubang tepat saat pegas yang sudah retak lelah akhirnya putus.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Mutu dan Seleksi Ulang Pegas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist teknis akhir untuk pengadaan dan verifikasi pegas kritis (suspensi, katup, mekanisme presisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan 5 syarat mutu wajib pada spesifikasi pembelian baja pegas.</p>
  <h4>Poin bahasan</h4>
  <p>Lima syarat wajib: mutu kimia (misal AISI 5160/9260); kekerasan inti & permukaan pasca-Q&T; batas kedalaman dekarburisasi; peringkat inklusi & kebersihan permukaan; protokol *shot peening* dan pelapisan antikarat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; sintesis parameter Bab 5–7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: cocokkan setiap item checklist dengan sertifikat uji material (*mill certificate*) dan laporan perlakuan panas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pegas daun angkutan berat, spesifikasi mencakup AISI 5160, kekerasan `50–54 HRC`, nol dekarburisasi total, *shot peening* sisi tarik, dan larangan keras operasi pengelasan. Latihan: Susun spesifikasi ringkas 5 baris untuk pegas katup mesin otomotif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji kelelahan bangku penuh (*bench fatigue test*).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Pegas (Bab 5–7) dan membuka studi kasus ketiga: Baja Bantalan (Bab 8). Sumber: SAE J404; Krauss (2015), Ch. 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memesan baja pegas hanya berdasarkan nama mutu kimia tanpa mencantumkan batas dekarburisasi dan target kekerasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Studi Kasus Bantalan I: AISI 52100 dan Target Kekerasan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa baja bantalan bola dan rol menuntut kekerasan sangat tinggi (60–65 HRC) dan struktur karbida halus terdispersi untuk menahan tegangan kontak Hertz ekstrem.</p>
  <details>
  <summary><h3>A. Tuntutan Kerja Bantalan Gelinding: Tekanan Hertz dan Aus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lingkungan kerja ekstrem bola/rol dan lintasan (*raceway*) bantalan di bawah beban siklik puluhan hingga ratusan juta putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengaitkan besarnya tegangan kontak Hertz dan kekuatan luluh tekan baja bantalan dengan kebutuhan kekerasan `60–65 HRC`.</p>
  <h4>Poin bahasan</h4>
  <p>Kontak titik (bantalan bola) dan kontak garis (bantalan rol); tegangan tekan puncak beberapa gigapascal (`~2–4,5 GPa`); tegangan geser bawah permukaan pemicu *rolling contact fatigue* (RCF).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada AISI 52100 terkeras (`60–65 HRC`): tegangan luluh tekan mencapai `~2300–2600 MPa`, modulus $E \approx 210\text{ GPa}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi jenis kontak dan beban puncak; (2) periksa kedalaman geser maksimum Hertz; (3) pastikan kekerasan seragam melampaui kedalaman tersebut (pengerasan tembus vs pengerasan permukaan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bantalan bola kecil dan sedang, baja *through-hardening* seperti AISI 52100 (`60–65 HRC`) cukup keras hingga ke inti untuk mencegah lekukan plastis (*brinelling*) maupun kelelahan bawah permukaan. Latihan: Mengapa bantalan cincin berdiameter sangat besar tidak cocok memakai *through-hardening* 52100 saja?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus umur katalog ISO 281 $L_{10}$ secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan fisis pemilihan baja bantalan pada Subbab 8B–8E. Sumber: ASTM A295; ISO 683-17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekerasan tinggi pada bantalan hanya dibutuhkan untuk mencegah goresan aus permukaan biasa, padahal fungsi kuncinya adalah menahan tegangan tekan bawah permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Komposisi Kimia dan Padanan Standar Baja AISI 52100</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan keluarga baja bantalan kromium karbon tinggi paling populer di dunia serta padanan internasionalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencocokkan penamaan AISI 52100 dengan standar Eropa, Jepang, dan Tiongkok beserta fungsi unsur C dan Cr.</p>
  <h4>Poin bahasan</h4>
  <p>Padanan: AISI 52100 / UNS G52986 / EN `100Cr6` (1.3505) / JIS `SUJ2` / GB `GCr15`; peran `~1,0% C` (kekerasan martensit & karbida) dan `~1,5% Cr` (mampu keras dalam dan kestabilan karbida); pembatasan Mn (`0,25–0,45%`) dan Si (`0,15–0,35%`).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Standar spesifikasi utama: ASTM A295 (AS), EN ISO 683-17 (Eropa/Internasional), JIS G4805 (Jepang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: (1) verifikasi standar pada sertifikat EN 10204 3.1; (2) periksa apakah Cr mencukupi untuk kedalaman pengerasan penampang; (3) pastikan grade kebersihan inklusi (ASTM A295 Grade 1–4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bantalan mesin dari Jepang memakai label `SUJ2`, sedangkan pabrik Eropa memakai `100Cr6` — keduanya secara fungsional setara dengan baja `~1% C, ~1,5% Cr` AISI 52100. Latihan: Mengapa kadar Mn pada AISI 52100 dijaga relatif rendah (`0,25–0,45%`) dibanding baja pegas AISI 5160 (`0,75–1,00%`)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas baja bantalan tahan korosi (440C) atau baja suhu tinggi (M50) secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penamaan standar Buku 34 dengan industri bantalan global. Sumber: ASTM A295; ISO 683-17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh baja berlabel '52100' memiliki kualitas inklusi yang sama tanpa memeriksa grade ASTM A295 atau jalur peleburannya (VD vs ESR/VAR).</p>
  </details>
  <details>
  <summary><h3>C. Spheroidize Annealing sebagai Kondisi Suplai Wajib</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa baja hipereutektoid AISI 52100 dikirim dalam kondisi anil sferoidisasi (`≤207 HB`) sebelum dibubut dan dikeraskan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis mengubah jaringan karbida batas butir menjadi bola-bola karbida halus terdispersi.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah jaringan sementit proeutektoid getas jika didinginkan lambat normal; tujuan sferoidisasi: melunakkan baja untuk kemudahan pemesinan dan menyiapkan partikel karbida bulat halus sebelum austenitisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kekerasan suplai anil sferoidisasi AISI 52100: maksimum `207 HB` (per ASTM A295 / praktik industri).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada jaringan karbida batas butir dari proses penempaan; (2) lakukan anil sferoidisasi isotermal atau siklik di sekitar suhu $A_1$; (3) verifikasi derajat sferoidisasi dan kekerasan `≤207 HB`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Batang baja AISI 52100 yang disuplai dalam kondisi sferoidisasi dapat dibubut menjadi cincin bantalan dengan keausan pahat terkendali, dan saat dipanaskan untuk pengerasan nanti, partikel karbida bulat tersebut melarut sebagian secara merata tanpa memicu retak batas butir. Latihan: Apa akibatnya bila seorang bengkel langsung mengeraskan cincin tempa 52100 yang masih memiliki jaringan karbida utuh?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci jadwal siklus jam-per-jam tungku anil pabrik baja.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kondisi awal sempurna untuk *austenitizing* parsial Bab 9. Sumber: Krauss (2015), Ch. 13 & Ch. 18; ASTM A295.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pemesinan dan pengerasan langsung pada baja hipereutektoid berstruktur perlit–jaringan sementit kasar.</p>
  </details>
  <details>
  <summary><h3>D. Batas Through-Hardening 52100 vs Baja Karburisasi (8620/9310)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapan harus memilih AISI 52100 pengerasan tembus versus baja paduan rendah karbon pengerasan permukaan (*case-carburizing*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jenis baja bantalan berdasarkan ketebalan dinding cincin dan risiko beban kejut berat.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan mampu keras 52100 pada dinding tebal; kerapuhan inti cincin besar bila seluruhnya `62 HRC`; keunggulan inti tangguh ulet pada baja karburisasi seperti AISI 8620 atau 9310 untuk bantalan turbin angin atau gandar berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kisaran penggunaan praktis: 52100 untuk bola/cincin kecil–menengah; karburisasi untuk cincin tebal/berbeban kejut ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) ukur tebal dinding cincin; (2) nilai adanya beban kejut/tumbukan berat; (3) jika dinding terlalu tebal untuk *through-hardening* seragam atau butuh inti ulet penahan retak, alihkan ke *case-carburizing*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bantalan poros utama turbin angin atau bantalan roda gigi beban berat berdiameter besar umumnya memilih baja karburisasi (misal 18CrNiMo7-6 / 9310) karena permukaan `58–62 HRC` tahan aus sementara inti karbon rendahnya tangguh menahan lentur dan beban impak. Latihan: Mengapa baja 52100 tidak cocok digunakan untuk komponen bantalan yang bekerja terus-menerus pada suhu `260 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses *gas carburizing* secara rinci (cakupan Surface Hardening).</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan batas penerapan AISI 52100 secara realistis di industri. Sumber: Krauss (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan ukuran penampang bantalan 52100 tanpa memeriksa apakah laju pendinginan di inti masih sanggup membentuk martensit.</p>
  </details>
  <details>
  <summary><h3>E. Batas Suhu Layanan Baja Bantalan AISI 52100</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kekerasan dan stabilitas dimensi AISI 52100 turun permanen di atas `~150–200 °C`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan batas suhu kerja aman bantalan AISI 52100 berdasarkan suhu *tempering* awalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan suhu operasi kontinu maksimum dengan suhu temper (`150–180 °C`); risiko pelunakan dan transformasi austenit sisa (*dimensional growth*) saat bekerja terlalu panas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operasi kontinu umum AISI 52100: maksimum sekitar `120–150 °C` (di atas `~200 °C` mulai melunak permanen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa suhu kerja bantalan di lapangan; (2) pastikan suhu kerja tetap di bawah suhu temper terendah dengan margin aman; (3) bila suhu layanan $>200\,^\circ\text{C}$, beralih ke baja paduan suhu tinggi (misal M50).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bantalan yang ditemper di `160 °C` untuk mencapai `62–66 HRC`, jika pelumasan gagal hingga suhu melonjak ke `250 °C`, struktur martensit mengalami *over-tempering* dan kekerasannya turun permanen di bawah `60 HRC` sehingga umur RCF merosot tajam. Latihan: Apa dua risiko utama yang terjadi ketika bantalan 52100 bekerja melebihi suhu tempernya?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jenis gemuk/oli pelumas suhu tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 langsung ke kontrol *tempering* dan *cryogenic stabilization* Bab 9. Sumber: ASTM A295; Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bantalan standar AISI 52100 di dekat oven industri atau turbin gas bersuhu `250–300 °C`.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Studi Kasus Bantalan II: Perlakuan Panas, Karbida Halus, dan Stabilisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teknik perlakuan panas khas baja hipereutektoid 52100: austenitisasi parsial di daerah dua fasa (austenit + karbida), temper ganda suhu rendah, dan kendali austenit sisa.</p>
  <details>
  <summary><h3>A. Austenitisasi Parsial (γ + Karbida) pada Baja 52100</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa AISI 52100 sengaja TIDAK dipanaskan hingga melampaui $A_{cm}$ untuk melarutkan seluruh karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan rentang suhu austenitisasi `816–845 °C` dan fungsi partikel karbida sferoid sisa yang tidak larut.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga manfaat tidak melampaui $A_{cm}$: (1) kadar C terlarut dalam matriks austenit terkunci sekitar `0,6–0,7%` (mencegah martensit pelat rapuh & austenit sisa berlebih); (2) karbida tak-larut mengunci batas butir agar tetap halus; (3) karbida bulat keras menambah ketahanan aus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang austenitisasi *oil quench* standar AISI 52100: `~816–845 °C` (masih berada di bawah $A_{cm}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) mulai dari struktur sferoidisasi seragam; (2) panaskan dalam atmosfer pelindung bebas dekarburisasi; (3) tahan singkat hingga matriks austenit jenuh seimbang bersama karbida sisa; (4) lakukan *oil quench* cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila AISI 52100 dipanaskan berlebihan di atas `900 °C` (melampaui $A_{cm}$), seluruh karbon larut ke austenit sehingga saat di-*quench* menghasilkan austenit sisa tinggi, butir kasar, dan risiko retak *quench* tinggi. Latihan: Jelaskan perbedaan tujuan austenitisasi baja hipoeutektoid (5160, di atas $A_{c3}$) dengan baja hipereutektoid (52100, di antara $A_{c1}$ dan $A_{cm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kelarutan karbida M$_3$C berbasis CALPHAD.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan diagram Fe–Fe$_3$C Buku 25 langsung ke perlakuan panas bantalan. Sumber: Krauss (2015), Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan suhu austenitisasi 52100 di atas $A_{cm}$ dengan anggapan makin banyak karbida yang larut makin baik hasilnya.</p>
  </details>
  <details>
  <summary><h3>B. Temper Ganda Suhu Rendah (150–180 °C)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tujuan *tempering* suhu rendah ganda pada baja bantalan untuk mempertahankan `60–65 HRC` sembari meredakan tegangan dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih jendela suhu temper sesuai kebutuhan: `150–180 °C` (bantalan standar `62–65 HRC`) versus `250 °C` (ketangguhan lebih tinggi `58–62 HRC`).</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan karbida transisi $\varepsilon$/$\eta$ sangat halus; penurunan kepekaan retak saat penggerindaan (*grinding cracks*); pemulihan kestabilan ukuran pada *double tempering*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal umum: temper `150–180 °C`, tahan sekitar `1 jam per 25 mm` tebal (atau `2 jam` ganda untuk bantalan presisi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) lakukan temper pertama segera pasca-*quench* (sebelum retak tunda); (2) dinginkan hingga suhu ruang; (3) lakukan temper kedua untuk menstabilkan sisa transformasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bantalan bola presisi AISI 52100 yang di-*oil quench* dari `~845 °C` lalu ditemper ganda di `160 °C` mempertahankan kekerasan `62–65 HRC` yang optimal terhadap tekanan kontak Hertz sekaligus mencegah retak mikro saat tahap penggerindaan akhir. Latihan: Bagaimana perbedaan kekerasan AISI 52100 jika ditemper di `160 °C` versus `400 °C`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia kristal karbida transisi $\eta$.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan temper rendah bantalan dengan temper tinggi pegas (Bab 6B). Sumber: ASTM A295; Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan penggerindaan akhir lintasan bantalan tanpa *tempering* segera setelah *quench*, memicu *grinding cracks* yang melumpuhkan komponen.</p>
  </details>
  <details>
  <summary><h3>C. Austenit Sisa (Retained Austenite) dan Stabilitas Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa fraksi austenit sisa berlebih dapat berubah perlahan menjadi martensit selama operasi dan mengubah ukuran cincin bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan hubungan antara fraksi austenit sisa ($\gamma_r$), perubahan volume spesifik, dan stabilitas presisi bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Austenit sisa metastabil pasca-*quench*; transformasi akibat tegangan kontak atau waktu (*strain-induced* / *aging transformation*); fenomena pemuaian dimensi (*dimensional growth*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas target austenit sisa pada bantalan presisi tinggi umumnya dijaga rendah (`<5 vol%`) melalui kontrol austenitisasi atau perlakuan kriogenik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: (1) hindari suhu austenitisasi berlebih; (2) pantau suhu akhir *quench*; (3) untuk bantalan presisi tinggi, sisipkan pendinginan dingin (*sub-zero/cryogenic treatment*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada spindel mesin perkakas yang menuntut *runout* `<1 µm`, transformasi bertahap austenit sisa berlebih menjadi martensit selama pemakaian memicu perubahan volume kecil yang menghilangkan kelonggaran (*clearance*) bantalan hingga macet. Latihan: Mengapa perubahan austenit menjadi martensit disertai kenaikan volume komponen?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengukuran kuantitatif austenit sisa via difraksi sinar-X (XRD).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan perlakuan dingin (*cryogenic treatment*) pada Subbab 9D. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh austenit pada 52100 selalu berubah 100% menjadi martensit pada *quench* suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Perlakuan Dingin/Kriogenik (-60 °C hingga -80 °C) di Antara Temper</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan tepat pendinginan *sub-zero* untuk mengonversi austenit sisa secara terkendali tanpa memicu retak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menempatkan tahap perlakuan kriogenik di antara *temper* pertama dan *temper* kedua untuk memaksimalkan stabilitas dimensi.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan suhu di bawah $M_f$ efektif; alasan tidak mendinginkan ke `-80 °C` dalam keadaan rapuh *as-quenched* penuh sebelum pelepasan tegangan awal; stabilisasi ukuran untuk bantalan presisi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu tipikal perlakuan dingin stabilisasi dimensi: `−60 °C` hingga `−80 °C` selama `2–4` jam, diikuti temper kedua.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah urutan aman: (1) *oil quench*; (2) temper awal stabilisasi tegangan; (3) pendinginan dingin terkendali (`−60` s.d. `−80 °C`); (4) temper kedua (`160–180 °C`) untuk menemper martensit baru yang terbentuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penyisipan *cold treatment* `−80 °C` dan *double tempering* menurunkan perubahan dimensi jangka panjang bantalan presisi secara signifikan dibandingkan *quench–temper* tunggal. Latihan: Mengapa martensit baru yang lahir selama pendinginan `−80 °C` wajib ditemper kembali pada tahap akhir?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlakuan kriogenik ekstrem nitrogen cair (`−196 °C`) untuk baja perkakas.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan rute stabilisasi dimensi Subbab 9C. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendinginkan cincin 52100 langsung dari suhu ruang *as-quenched* ke dalam cairan kriogenik tanpa jeda kontrol tegangan termal.</p>
  </details>
  <details>
  <summary><h3>E. Martempering untuk Meminimalkan Distorsi Cincin Tipis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pendinginan bertingkat (*martempering* di rendaman garam `180–220 °C`) guna mengurangi distorsi dan retak cincin berdinding tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis berkurangnya distorsi cincin bantalan pada proses *martempering* dibanding *oil quench* langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Penyeragaman suhu antara permukaan dan inti di atas $M_s$ sebelum transformasi martensit berlangsung serentak; pengurangan gradien termal; kecocokan untuk cincin berdinding tipis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur rendaman garam khas: `~180–220 °C`, tahan `5–15` menit (secukupnya untuk meratakan suhu), lalu pendinginan udara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) austenitisasi parsial; (2) celup ke rendaman garam tepat di atas $M_s$; (3) tahan singkat sampai suhu merata tanpa memotong hidung bainit; (4) dinginkan udara melalui rentang $M_s–M_f$; (5) temper ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cincin bantalan berdinding tipis (`<5 mm`) yang mudah melengkung oval saat *oil quench* langsung dapat ditekan distorsinya secara drastis menggunakan *martempering*, sehingga menghemat waktu penggerindaan akhir. Latihan: Apa risikonya jika waktu tahan di rendaman garam `220 °C` terlalu lama?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas austempering bainit bawah sebagai topik terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan membuka isu terpenting bantalan: kontrol inklusi (Bab 10). Sumber: Krauss (2015), Ch. 16 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan *martempering* (tujuan membentuk martensit minim distorsi) dengan *austempering* (tujuan membentuk bainit).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Studi Kasus Bantalan III: Kontrol Inklusi dan Kegagalan RCF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa kebersihan baja dari inklusi non-logam (oksida, sulfida, nitrid) menjadi penentu hidup–mati umur kelelahan kontak gelinding (RCF) bantalan.</p>
  <details>
  <summary><h3>A. Jenis Inklusi Non-Logam dan Bahaya Oksida Keras</h3></summary>
  <p><strong>Catatan:</strong> Membedakan empat kelompok inklusi baja menurut standar ASTM E45 dan mengurutkan bahayanya terhadap kelelahan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa inklusi oksida keras dan getas ($\text{Al}_2\text{O}_3$, TiN) jauh lebih merusak daripada inklusi sulfida lunak (MnS).</p>
  <h4>Poin bahasan</h4>
  <p>Tipe A (sulfida, MnS — lentur/memanjang), Tipe B (alumina, $\text{Al}_2\text{O}_3$ — keras/terputus), Tipe C (silikat), Tipe D (oksida globular); terbentuknya *butterflies* dan *white etching cracks* di sekitar inklusi keras.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Peringkat inklusi mengacu pada standar ASTM E45 / ISO 4967.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: (1) identifikasi tipe dan ukuran inklusi maksimum pada mikroskop optik; (2) fokuskan penolakan ketat pada oksida getas Tipe B/D berukuran besar; (3) periksa kesesuaian dengan grade ASTM A295.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di bawah beban Hertz berulang, matriks baja mengalami deformasi elastis–mikro sementara partikel alumina ($\text{Al}_2\text{O}_3$) tetap kaku sehingga memicu konsentrasi tegangan lokal dan retak mikro bawah permukaan yang berujung *spalling*. Latihan: Mengapa inklusi MnS dalam jumlah kecil yang membungkus oksida kadang dianggap tidak seburuk oksida telanjang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail kalkulasi skor *severity index* ASTM E45.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan metalurgi baja bersih (*clean steel*) pada Subbab 10B. Sumber: ASTM A295; ASTM E45; Krauss (2015), Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa total persen sulfur dan oksigen tanpa mengevaluasi morfologi, tipe, dan ukuran maksimum inklusi tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Rute Peleburan Baja Bersih: VD, ESR, dan VAR</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat kebersihan inklusi dan biaya dari tiga rute peleburan baja bantalan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih rute peleburan (*VD*, *ESR*, atau *VAR*) berdasarkan kekritisan aplikasi bantalan (otomotif vs kedirgantaraan).</p>
  <h4>Poin bahasan</h4>
  <p>EAF + LF + VD (*vacuum degassing*): standar bantalan industri/otomotif; ESR (*electroslag remelting*): merapikan distribusi inklusi dan mengurangi segregasi; VAR (*vacuum arc remelting*): ultra-bersih untuk bantalan pesawat/presisi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan kandungan oksigen total berkorelasi kuat dengan kenaikan umur lelah kontak $L_{10}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) tetapkan tingkat kekritisan kegagalan (otomotif standar vs mesin jet/turbin); (2) sesuaikan pilihan rute peleburan terhadap anggaran biaya; (3) minta pencantuman rute peleburan eksplisit pada sertifikat EN 10204 3.1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bantalan roda mobil komersial umumnya ekonomis memakai AISI 52100 jalur EAF+LF+VD, sedangkan bantalan poros utama mesin pesawat atau peralatan medis berputar ekstrem mensyaratkan peleburan ulang vakum ganda (VIM+VAR) untuk menyingkirkan hampir seluruh inklusi oksida makro. Latihan: Mengapa biaya baja bantalan rute VAR jauh lebih tinggi dibandingkan rute VD?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci desain tungku peleburan ulang vakum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara langsung mengapa dua lot 52100 bisa berharga dan berumur sangat berbeda. Sumber: ASTM A295; Krauss (2015), Ch. 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap standar kimia AISI 52100 saja sudah cukup tanpa menspesifikasikan jalur peleburan untuk aplikasi kritis.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Subsurface Spalling pada Kelelahan Kontak Gelinding</h3></summary>
  <p><strong>Catatan:</strong> Melacak empat tahap pembentukan *spalling* (pengelupasan serpihan logam) dari inisiasi bawah permukaan hingga kerusakan lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan *subsurface-initiated spalling* (dipicu inklusi/RCF) dari *surface-initiated spalling* (dipicu dekarburisasi/kontaminasi pelumas).</p>
  <h4>Poin bahasan</h4>
  <p>Inisiasi retak di zona tegangan geser maksimum bawah permukaan; perambatan paralel permukaan; percabangan naik ke permukaan lintasan; pelepasan kepingan (*spall/flaking*) disertai getaran dan bunyi bising.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman inisiasi klasik RCF berada di rentang kedalaman $z_0$ tegangan geser ortogonal/oktahedral maksimum Hertz.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) amati bentuk dan kedalaman kawah *spall*; (2) periksa sisa permukaan sekitar kawah untuk mencari lekukan partikel kontaminan pelumas (*dents*); (3) lakukan pemotongan metalografi untuk melihat ada tidaknya inklusi atau dekarburisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika kawah *spall* mulai muncul di lintasan dalam bantalan bola tanpa adanya tanda bekas goresan partikel asing atau kekurangan pelumas, pemeriksaan metalografi melintang kerap mengungkap retak merambat dari inklusi oksida atau *white etching area* di bawah permukaan. Latihan: Mengapa *spalling* di lintasan dalam umumnya terjadi lebih awal daripada di lintasan luar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis getaran akustik untuk deteksi dini bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kebersihan inklusi Subbab 10A dengan kegagalan fisik lapangan. Sumber: Krauss (2015), Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan cacat material setiap kali menemukan *spall* padahal sering kali dipicu oleh serpihan logam keras di dalam pelumas yang penyaringannya buruk.</p>
  </details>
  <details>
  <summary><h3>D. Dekarburisasi dan Cacat Penggerindaan (Grinding Burn)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dua cacat permukaan utama yang langsung memangkas umur *spalling* permukaan lintasan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis bahaya *grinding burn* (pemanasan ulang lokal yang melunakkan atau mengeraskan ulang permukaan lintasan).</p>
  <h4>Poin bahasan</h4>
  <p>Dekarburisasi selama perlakuan panas menurunkan kekerasan di bawah `58 HRC`; *grinding burn* (panas gesekan berlebih saat penggerindaan akhir) memicu *over-tempering* lunak atau lapisan martensit baru getas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman dekarburisasi permukaan lintasan wajib nol atau sangat dibatasi (umumnya dihilangkan penuh pada tahap *grinding allowance*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) pastikan sisa bahan penggerindaan cukup membuang lapisan terdekarburisasi; (2) jaga aliran cairan pendingin *grinding*; (3) lakukan uji etsa Nital (*temper etch inspection*) untuk mendeteksi *grinding burn*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila bantalan 52100 mengalami *grinding burn*, bercak cokelat–hitam atau putih muncul saat uji etsa Nital (menandakan lapisan lunak *retempered* di bawah `58 HRC` atau lapisan martensit *rehardened* rapuh) yang segera mengelupas saat menerima beban. Latihan: Mengapa pemeriksaan kekerasan Rockwell standar kadang gagal mendeteksi *grinding burn* sangat tipis?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prosedur pengujian *Barkhausen noise* secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman cacat permukaan setelah Subbab 9B. Sumber: Krauss (2015), Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan laju pemakanan batu gerinda demi mempercepat produksi cincin bantalan tanpa mengawasi suhu permukaan.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Kendali Mutu Baja Bantalan (AISI 52100)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum lima pilar metalurgi yang wajib dipenuhi agar bantalan mencapai umur lelah desainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun daftar periksa spesifikasi metalurgi lima poin untuk lot baja bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pilar: komposisi & rute peleburan (VD/ESR/VAR); peringkat inklusi (ASTM E45); kondisi sferoidisasi (`≤207 HB`) bebas jaringan karbida; perlakuan panas (`60–65 HRC`, temper ganda, kontrol $\gamma_r$); bebas dekarburisasi & *grinding burn*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; checklist integrasi Bab 8–10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: audit kelima pilar pada sertifikat material dan sampel uji potong sebelum produksi massal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penolakan satu lot batang baja 52100 akibat ditemukan peringkat inklusi oksida melebihi batas ASTM A295 jauh lebih murah daripada mengganti ratusan bantalan yang mengalami *spalling* prematur di lapangan. Latihan: Urutkan lima pilar tersebut dari yang paling sulit diperbaiki jika sudah telanjur terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain pelumasan atau penyegelan (*sealing*) bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Bantalan (Bab 8–10) dan membuka studi kasus keempat: Kawat Baja dan Rantai (Bab 11). Sumber: ASTM A295; ISO 683-17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan pengujian dimensi akhir bantalan tanpa memverifikasi kualitas mikrostruktur internalnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Studi Kasus Kawat Baja: Patenting dan Penarikan Dingin</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana kawat baja karbon tinggi (seperti music wire dan kawat jembatan gantung) mencapai kekuatan tarik luar biasa (1800–2500+ MPa) lewat struktur perlit super-halus hasil patenting dan penarikan dingin.</p>
  <details>
  <summary><h3>A. Peran Patenting Isothermal untuk Menghasilkan Perlit Halus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proses *patenting* (austenitisasi lalu pendinginan cepat di rendaman timbal/garam ~500–550 °C) pada kawat baja eutektoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan struktur perlit super-halus hasil *patenting* sangat ideal untuk ditarik dingin secara ekstrem dibandingkan perlit kasar maupun martensit.</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi baja kawat kekuatan tinggi (`~0,70–0,85% C`, `0,5–0,8% Mn`); posisi transformasi *patenting* di dekat hidung kurva TTT (`~500–550 °C`); pembentukan *fine pearlite* seragam tanpa ferit proeutektoid maupun jaringan karbida.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak antarlamela hasil *patenting* dapat mencapai `<80–100 nm`, memungkinkan reduksi luas total sangat tinggi saat penarikan dingin.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah proses: (1) panaskan kawat secara kontinu dalam tungku austenitisasi; (2) dinginkan cepat ke rendaman *patenting* (`~500–550 °C`); (3) tahan singkat hingga transformasi perlit tuntas; (4) dinginkan ke suhu ruang dan bersihkan kerak (*pickling*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat baja `0,80% C` yang di-*patenting* memiliki kekuatan tarik sekitar `1200–1300 MPa` namun tetap cukup ulet untuk ditarik dingin melewati belasan cetakan (*dies*) berturut-turut tanpa putus. Latihan: Mengapa kawat baja bermikrostruktur martensit tidak sanggup menjalani penarikan dingin berat seperti kawat *patented*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengendalian uap timbal dari sudut keselamatan pabrik (banyak pabrik modern memakai *fluidized bed* atau garam cair).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori hidung TTT Buku 26 dan perlit halus Bab 2C ke kawat baja. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kawat baja berkekuatan tinggi (*music wire*) mendapat kekuatannya dari proses *quench–temper* martensit.</p>
  </details>
  <details>
  <summary><h3>B. Evolusi Mikrostruktur dan Penguatan Selama Penarikan Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana regangan tarik ekstrem menyelaraskan lamela perlit sejajar sumbu kawat dan memperkecil jarak antarlamela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menghitung regangan sejati penarikan kawat ($\varepsilon$) dan menjelaskan lonjakan kekuatan tarik hingga melampaui `2000 MPa`.</p>
  <h4>Poin bahasan</h4>
  <p>Deformasi bersama ferit dan sementit (sementit tipis menjadi lentur saat berketebalan puluhan nanometer); penurunan jarak lamela $S_p$ seiring reduksi diameter; tekstur serat `<110>` sejajar sumbu kawat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Regangan sejati penarikan kawat: $\varepsilon = \ln(A_0 / A_f) = 2 \ln(d_0 / d_f)$, dengan $d_0, d_f$ diameter awal dan akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perhitungan: (1) hitung rasio diameter $d_0 / d_f$; (2) hitung regangan sejati $\varepsilon = 2 \ln(d_0 / d_f)$ dan reduksi luas $RA = (1 - (d_f/d_0)^2) \times 100\%$; (3) kaitkan dengan tingkat penguatan regangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kawat *patented* berdiameter awal $d_0 = 5{,}5\text{ mm}$ ditarik dingin menjadi $d_f = 1{,}8\text{ mm}$. Maka reduksi luas $RA = (1 - (1{,}8/5{,}5)^2) \times 100\% = 89{,}3\%$ dan regangan sejati $\varepsilon = 2 \ln(5{,}5/1{,}8) = 2{,}23$. Kekuatan tarik melonjak hampir dua kali lipat dari `~1200 MPa` menjadi `>2000 MPa`. Latihan: Hitung reduksi luas dan $\varepsilon$ jika kawat $6{,}0\text{ mm}$ ditarik menjadi $2{,}0\text{ mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi gaya tarik *die* dan gesekan pelumas sabun.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh puncak penguatan mekanis gabungan (perlit halus + pengerasan regangan) dalam Buku 35. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung regangan penarikan besar menggunakan rumus teknik sederhana $\Delta A / A_0$ padahal regangan sejati logaritmik jauh lebih akurat di atas 20%.</p>
  </details>
  <details>
  <summary><h3>C. Peran Diameter Kawat terhadap Kekuatan Tarik Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fakta praktis mengapa kawat baja berdiameter tipis (`0,5 mm`) memiliki kekuatan tarik jauh lebih tinggi daripada kawat tebal (`4 mm`) dari mutu baja sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan hubungan antara batas reduksi maksimum, ukuran kawat akhir, dan kekuatan tarik *music wire*.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan diameter maksimum batang (*wire rod*) yang sanggup di-*patenting* seragam hingga inti; makin kecil diameter akhir, makin besar total regangan sejati yang diterima kawat; batas efek pemanasan gesekan saat penarikan cepat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai ilustrasi tren industri, kekuatan tarik *music wire* meningkat dari `~1800–2000 MPa` pada diameter `~3–4 mm` menjadi `>2500 MPa` pada kawat halus `<0,5 mm`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) pastikan kebutuhan tegangan tarik desain sesuai diameter kawat; (2) periksa kompromi kekuatan terhadap kelenturan (*twist/wrap test*); (3) sesuaikan lapisan pelindung (galvanis) jika dipakai di lingkungan luar ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kawat jembatan gantung (*bridge wire*, diameter ~`5 mm`) umumnya mencapai `~1770–1860 MPa`, sementara kawat gitar/pegas halus (*music wire*) berdiameter kecil dapat melampaui `2500 MPa`. Latihan: Mengapa kekuatan tarik kawat yang sangat tebal tidak bisa dipacu setinggi kawat halus hanya dengan menambah kecepatan penarikan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci nomor tabel spesifikasi ASTM A228.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rute *cold-coiled spring* Bab 5F dengan proses pabrikasi kawat. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu angka kekuatan tarik tetap (misal `2500 MPa`) untuk semua diameter kawat baja karbon tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Delaminasi Memanjang dan Cacat Pembekuan Tengah (Central Burst)</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan cacat khas kawat baja tarik tinggi akibat segregasi karbon pusat dan geometri cetakan yang kurang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan penyebab *delamination* (terbelahnya kawat memanjang) dan *cup-and-cone / central burst* saat penarikan dingin.</p>
  <h4>Poin bahasan</h4>
  <p>Pengayaan karbon/mangan di tengah batang tuang menghasilkan pulau martensit/bainit rapuh saat *patenting* (memicu patah saat ditarik); tegangan tarik hidrostatik di sumbu kawat pada sudut *die* besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengujian kualitas umum kawat tarik tinggi: *torsion test* (uji puntir) dan *wrap test* untuk mendeteksi delaminasi memanjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: (1) kontrol segregasi pusat sejak pengecoran kontinu (*bloom/billet*); (2) optimalkan sudut setengah *die* dan reduksi per lintasan; (3) periksa permukaan patah uji puntir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila kawat `0,8% C` memperlihatkan patahan berbentuk kerucut–mangkuk (*chevron crack*) di tengah saat ditarik, hal itu menandakan inklusi keras atau pulau martensit rapuh di garis sumbu akibat pendinginan *patenting* atau sudut *die* terlalu curam. Latihan: Jelaskan mengapa uji puntir (*torsion test*) sangat peka mendeteksi delaminasi pada kawat baja.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis medan garis slip pada *die drawing*.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman kegagalan pada kawat baja sebelum masuk ke rantai di Bab 12. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan mutu pelumas semata ketika menemukan *central burst* yang sebenarnya berakar dari segregasi tengah billet atau sudut *die*.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Galvanisasi Celup Panas (Hot-Dip) pada Kekuatan Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan efek termal rendaman seng cair (`~450 °C`) terhadap kawat baja tarik dingin yang sudah mengalami pengerasan regangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memprediksi penurunan kecil kekuatan tarik dan perubahan perilaku *aging* setelah kawat melewati galvanisasi celup panas.</p>
  <h4>Poin bahasan</h4>
  <p>Paparan singkat suhu `~450 °C`: relaksasi tegangan sisa penarikan, pengasaran awal dislokasi (*recovery*), efek *strain aging* statis ringan; perlunya memilih komposisi *rod* sedikit lebih kuat untuk kompensasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu rendaman seng cair galvanisasi standar: `~445–460 °C` selama beberapa detik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: (1) kendalikan waktu celup sesingkat mungkin; (2) ukur kembali sifat tarik dan keuletan pasca-galvanisasi; (3) pastikan lapisan paduan Fe–Zn tidak terlalu tebal dan rapuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kabel baja *galvanized bridge wire* kehilangan sedikit kekuatan tarik puncak selama pelapisan seng cair, sehingga proses penarikan dingin sebelumnya harus ditargetkan sedikit di atas batas minimum spesifikasi akhir. Latihan: Mengapa paparan suhu `450 °C` selama beberapa menit dapat melunakkan kawat tarik dingin namun nyaris tidak memengaruhi struktur dasar baja rel sebelum *head-hardening*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kimia fluks galvanisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan mengantar masuk ke studi kasus rantai baja (Bab 12). Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur sifat mekanis kawat hanya sebelum galvanisasi lalu mengasumsikan nilai tersebut tetap sama setelah dicelup seng cair.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Studi Kasus Rantai Baja: Beban Kejut, Pengelasan, dan Ketangguhan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas metalurgi rantai angkat (lifting chain) dan rantai penggerak: mengapa rantai angkat menuntut paduan rendah karbon–menengah hasil Q&T yang tangguh dan mampu las, berbeda dari kawat perlitik maupun baja bantalan.</p>
  <details>
  <summary><h3>A. Perbedaan Tuntutan Rantai Angkat vs Rantai Transmisi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua keluarga besar rantai baja: mata rantai bulat las (*round link lifting chain*, Grade 80/100) versus rantai rol penggerak (*roller chain*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih strategi penguatan yang tepat (tangguh dan mampu las untuk rantai angkat vs keras tahan aus di pin/bushing untuk rantai rol).</p>
  <h4>Poin bahasan</h4>
  <p>Rantai angkat: beban tarik & kejut tinggi, bahaya patah mendadak fatal, menuntut perpanjangan plastis peringatan (`≥20%`) sebelum putus. Rantai rol: keausan geser terus-menerus antara pin dan *bushing* yang dikeraskan permukaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rantai angkat Grade 80 (EN 818): tegangan patah nominal rata-rata `~800 MPa` (Grade 100: `~1000 MPa`) dengan keuletan tinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) pisahkan fungsi angkat/tali penahan beban dari transmisi daya; (2) periksa tuntutan mampu las (*flash-butt welding*) pada mata rantai bulat; (3) tentukan target kekerasan optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rantai angkat Grade 80 dibuat dari baja paduan Cr–Ni–Mo rendah karbon (`~0,20–0,30% C`), di-Q&T agar tangguh dan wajib melar minimal 20% sebelum putus sebagai peringatan visual beban berlebih. Latihan: Mengapa rantai angkat tidak boleh dibuat dari baja bantalan AISI 52100 yang jauh lebih kuat tarik?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi faktor keamanan tali/kaitan derek.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan kebutuhan ketangguhan rantai dengan kekerasan ekstrem bantalan (Bab 8). Sumber: Krauss (2015), Ch. 16 & Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekuatan tarik tinggi otomatis menjadikan rantai lebih aman tanpa mengecek keuletan dan energi impak.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Baja Paduan Mampu Las untuk Mata Rantai (Flash-Butt)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan membatasi kadar karbon (`~0,20–0,30% C`) pada mata rantai las agar sambungan bebas retak dan mudah dinormalisasi/Q&T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan peran paduan Ni, Cr, dan Mo dalam menggantikan peran karbon tinggi untuk menaikkan mampu keras mata rantai.</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan karbon tinggi pada las *flash-butt* (martensit rapuh & retak dingin); peran Mn, Cr, Ni, Mo untuk menjaga ketangguhan pada suhu rendah dan memberi mampu keras merata saat Q&T seluruh rantai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang kadar karbon tipikal rantai angkat paduan: `~0,20–0,30% C` (jauh di bawah pegas `0,6% C` dan rel `0,75% C`).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan bahan baku rendah pengotor P dan S; (2) bentuk mata rantai dan las *flash-butt*; (3) lakukan Q&T menyeluruh untuk menyeragamkan struktur logam induk dan HAZ las.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mata rantai baja paduan Cr–Ni–Mo setelah dilas langsung di-*austenitizing*, *quench*, dan *temper* sehingga batas las memiliki struktur martensit temper halus yang kekuatannya setara dengan bodi mata rantai. Latihan: Mengapa rantai angkat yang mengalami keausan di daerah sambungan dilarang diperbaiki dengan las ulang manual di lapangan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail parameter arus mesin *flash-butt welding*.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan mampu keras dan mampu las dari Buku 32–34. Sumber: Krauss (2015), Ch. 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyambung kembali mata rantai Grade 80 yang putus dengan elektroda las biasa di bengkel lalu memakainya kembali untuk mengangkat beban.</p>
  </details>
  <details>
  <summary><h3>C. Peran Temper Menengah–Tinggi pada Rantai Angkat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan *tempering* rantai angkat dilakukan di suhu tinggi (`~500–600 °C`) untuk mencapai keseimbangan kekuatan–ketangguhan terbaik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan efek suhu temper rantai (`~500–600 °C`) dari pegas (`~400–500 °C`) dan bantalan (`~150–180 °C`).</p>
  <h4>Poin bahasan</h4>
  <p>Target struktur martensit temper luluh tinggi dengan karbida halus terdispersi seragam; ketangguhan impak tinggi bahkan di suhu sub-nol; ketahanan terhadap *proof load* tanpa retak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kerja aman suhu tinggi rantai angkat paduan selalu dibatasi di bawah suhu tempernya (umumnya diturunkan kapasitasnya di atas `200 °C` dan dilarang di atas `400 °C` tanpa konsultasi pabrikan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) *quench* membentuk martensit penuh; (2) temper pada suhu tinggi (`~500–600 °C`) untuk memastikan energi impak Charpy lulus spesifikasi; (3) uji *proof load* seluruh rantai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Apabila seorang operator memanaskan mata rantai Grade 80 memakai obor las untuk meluruskannya kembali, suhu lokal dapat menembus `>700 °C` dan merusak sifat Q&T permanen sehingga rantai kehilangan rating bebannya. Latihan: Urutkan tiga komponen berikut berdasarkan kenaikan suhu *tempering* normalnya: bantalan 52100, pegas 5160, rantai angkat Grade 80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci kode warna label rating beban rantai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi perbandingan langsung lintas komponen di Bab 14. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan permanen kekuatan rantai yang pernah terpapar panas kebakaran atau obor pemotong.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Keausan dan Penggetasan Permukaan Rantai Rol</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis interaksi pin–*bushing* pada rantai transmisi daya (*roller chain*) yang menuntut kulit keras tahan aus tetapi inti tangguh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan penggunaan *case-carburizing* atau *carbonitriding* pada pin dan *bushing* rantai rol.</p>
  <h4>Poin bahasan</h4>
  <p>Aus abrasif dan *adhesive* antara pin dan *bushing* saat artikulasi mata rantai; efek pemanjangan rantai (*chain elongation*) akibat aus pin; pencegahan patah getas pelat rantai (*link plate*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas toleransi pemanjangan aus rantai rol industri umumnya berada di kisaran `1,5–3%` sebelum wajib diganti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pilih pin/bushing dikeraskan permukaan (`~58–62 HRC`); (2) pilih *link plate* paduan Q&T tangguh (`~40–46 HRC`) dengan *shot peening* lubang pin untuk ketahanan lelah; (3) jaga pelumasan rutin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah rantai transmisi sepeda motor atau konveyor yang tampak 'mulur' sebenarnya tidak meregang plastis secara global, melainkan mengalami pengurangan diameter pin dan pembesaran lubang *bushing* akibat keausan kontak dengan pelumasan kurang. Latihan: Mengapa pelat rantai (*link plate*) tidak dikeraskan setinggi permukaan pin?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi daya transmisi rasio sproket.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teknik *case hardening* Bab 8D dengan komponen rantai rol. Sumber: Krauss (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti pin rantai rol yang aus dengan baut biasa yang lunak sehingga rantai kembali cepat aus dan berisiko macet.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya Korosi, Aus, dan Kegagalan Getas di Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Mengulas tiga penyebab utama patah mendadak rantai di lapangan (suhu dingin, takik aus, dan penggetasan hidrogen).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa goresan tajam dan korosi *pitting* pada mata rantai angkat memotong energi impak di cuaca dingin.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan ketangguhan impak di dekat DBTT (*ductile-to-brittle transition temperature*); penggetasan hidrogen bila rantai berkekuatan tinggi (Grade 100/120) mengalami kontak asam/pelapisan; batas dimensi keausan penampang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penolakan aus diameter kawat mata rantai umumnya bila diameter berkurang `~10%` di titik kontak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah inspeksi: (1) periksa goresan tajam, bengkokan, dan penyusutan diameter; (2) hindari pemakaian rantai Grade tinggi tanpa pelapisan terkendali di lingkungan asam; (3) patuhi batas suhu operasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan diameter mata rantai dari `10 mm` menjadi `9 mm` (aus 10%) memangkas luas penampang beban sebesar $1 - (9/10)^2 = 19\%$ sekaligus menciptakan sudut tajam yang meningkatkan konsentrasi tegangan. Latihan: Hitung persentase kehilangan luas penampang jika mata rantai berdiameter `12 mm` mengalami aus hingga tersisa `10,2 mm`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inspeksi partikel magnetik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup studi kasus Kawat dan Rantai (Bab 11–12) dan membuka sintesis lintas komponen (Bab 13–18). Sumber: Callister & Rethwisch (2018), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan aus lokal 10% pada sisi lengkung mata rantai karena merasa 'hanya berkurang 1 mm'.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Metalurgi Lima Komponen: Rel, Pegas, Bantalan, Kawat, Rantai</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan besar yang merangkum komposisi, mikrostruktur, perlakuan panas, dan mode kegagalan kelima komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membandingkan secara utuh bagaimana satu sistem paduan (Fe–C + paduan) menghasilkan lima karakter mekanis sangat berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks 5 komponen: kadar C, paduan utama, mikrostruktur sasaran, rute panas, kekerasan/kekuatan khas, dan mode kegagalan kritis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data komposisi & kekerasan mengacu langsung pada Bab 2–12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penggunaan matriks: gunakan sebagai peta pengingat cepat saat menganalisis komponen berbeban berat baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen bantalan (`~1,0% C`, `60–65 HRC`, martensit temper rendah) dan rantai angkat (`~0,25% C`, `~1000 MPa`, martensit temper tinggi) sama-sama berstruktur dasar martensit temper, namun perbedaan kadar karbon dan suhu temper menciptakan sifat yang bertolak belakang dalam ketangguhan dan keausan. Latihan: Tambahkan satu baris perbandingan untuk poros roda gigi karburisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tetap pada cakupan baja struktural dan komponen berbeban mekanis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi simpul utama menuju pendalaman sintesis mekanisme penguatan di Bab 13. Sumber: Krauss (2015), Ch. 15–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghafal angka kekerasan tanpa memahami *mengapa* mikrostruktur tersebut dipilih untuk pembebanan spesifiknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Sintesis I: Mekanisme Penguatan Dominan per Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengisolasi dan membandingkan kontribusi masing-masing mekanisme penguatan (larutan padat, penghalusan butir/lamela, pengerasan regangan, dispersi karbida, dan transformasi martensit) pada kelima studi kasus.</p>
  <details>
  <summary><h3>A. Penguatan Batas Butir dan Lamela (Rel & Kawat)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi dominasi densitas antarmuka ferit/sementit dan batas butir austenit awal pada rel R350HT dan kawat *patented*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan peningkatan kekuatan tanpa mengorbankan seluruh ketangguhan melalui penghalusan struktur.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Hall–Petch klasik untuk butir ferit/austenit; analogi jarak lamela perlit ($S_p$); efek ganda penghalusan butir (menaikkan $\sigma_y$ sekaligus menurunkan suhu transisi ulet–getas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_y = \sigma_0 + k_y d^{-1/2}$ (butir) dan analogi lamela perlit $\sigma_y = \sigma_0 + k_p S_p^{-1/2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi parameter skala panjang dominan ($d$ atau $S_p$); (2) hubungkan dengan cara proses mengendalikannya (*head-hardening*, *patenting*, mikropaduan V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada rel R350HT, pengecilan jarak antarlamela perlit dari `~250 nm` ke `~100 nm` adalah pendorong utama kenaikan kekerasan dari `260–300 HBW` ke `350–390 HBW` tanpa harus menambah karbon berlebihan. Latihan: Mengapa penghalusan butir merupakan satu-satunya mekanisme penguatan klasik yang sekaligus memperbaiki ketangguhan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan teori tumpukan dislokasi (dislocation pile-up) secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 2C, 5E, dan 11A. Sumber: Callister & Rethwisch (2018), Ch. 7 §7.8; Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan penguatan batas butir dengan pengerasan larutan padat.</p>
  </details>
  <details>
  <summary><h3>B. Pengerasan Regangan (Strain Hardening) pada Kawat dan Permukaan Rel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pengerasan regangan terencana (penarikan dingin kawat) dengan pengerasan regangan operasional (permukaan kepala rel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa peningkatan kerapatan dislokasi ($\rho_d$) menaikkan tegangan luluh tetapi menurunkan keuletan sisa.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan Taylor ($\Delta \sigma \propto \sqrt{\rho_d}$); evolusi *work hardening* pada kawat tarik dingin dan lapisan atas kepala rel akibat kontak roda berulang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Taylor: $\Delta \tau = \alpha G b \sqrt{\rho_d}$, dengan $G$ modulus geser dan $b$ vektor Burgers.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung peningkatan kerapatan dislokasi kualitatif; (2) periksa sisa keuletan agar tidak gagal saat pembebanan lokal; (3) batasi suhu layanan agar tidak terjadi *recovery/rekristalisasi*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengerasan regangan permukaan kepala rel R260 dapat menaikkan kekerasan permukaan teratas selama beberapa juta tonase lalu lintas awal, membantu menahan keausan abrasif lebih lanjut — namun jika berlebih memicu *ratchetting* retak RCF. Latihan: Jika kerapatan dislokasi naik 100 kali lipat, berapa kali lipat kenaikan komponen tegangan geser $\Delta \tau$ menurut hukum Taylor?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pengukuran kerapatan dislokasi via analisis puncak XRD.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 2A dan 11B dengan teori dasar dislokasi. Sumber: Callister & Rethwisch (2018), Ch. 7 §7.10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan pengerasan regangan dapat diulang tanpa batas tanpa pernah melampaui batas retak patah material.</p>
  </details>
  <details>
  <summary><h3>C. Penguatan Transformasi Martensit dan Dispersi Karbida (Pegas & Bantalan)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sinergi dua lapis penguatan pada baja Q&T: distorsi kisi oleh karbon jenuh dan presipitasi karbida halus saat *tempering*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu membedakan peran karbida transisi sangat halus (bantalan, temper `160 °C`) dari karbida sementit terdispersi lebih besar (pegas, `450 °C` dan rantai, `550 °C`).</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran mekanisme saat suhu temper meningkat: penguatan larutan padat karbon turun drastis, namun ketangguhan naik tajam akibat pelepasan tegangan dalam dan pertumbuhan karbida halus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan puncak martensit tak-ditemper terutama ditentukan oleh kadar karbon terlarut (mencapai `~65 HRC` sekitar `0,6–0,8% C` terlarut).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan kadar C terlarut di austenit sebelum *quench*; (2) kendalikan suhu *tempering* untuk mengatur ukuran & jarak antarpartikel karbida.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bantalan AISI 52100, suhu temper rendah `160 °C` menjaga matriks martensit tetap sangat kuat (`62–65 HRC`) sambil diperkuat partikel karbida sferoid sisa tak-larut; pada rantai angkat Grade 80, temper `550 °C` mengorbankan sebagian kekerasan untuk ketangguhan maksimal. Latihan: Mengapa pada baja 52100, menaikkan kadar karbon total melampaui `0,8%` tidak banyak menambah kekerasan martensit itu sendiri tetapi menambah fraksi volume karbida?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Orowan secara kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 6B, 9A–9B, dan 12C. Sumber: Krauss (2015), Ch. 17–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kekerasan akhir baja Q&T hanya ditentukan oleh seberapa cepat media *quench* tanpa memperhitungkan kadar C terlarut dan suhu temper.</p>
  </details>
  <details>
  <summary><h3>D. Peran Penguatan Larutan Padat (Si, Mn, Cr) dalam Komponen Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menilai kontribusi sekunder namun penting dari unsur substitusi seperti Si pada pegas 9260 dan Mn pada rel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan mengapa penguatan larutan padat saja tidak cukup membangun rel/pegas/bantalan tanpa penguatan transformasi atau antarmuka.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan magnitudo penguatan larutan padat pada ferit; manfaat nyata Si di AISI 9260 (menaikkan batas elastis dan menunda pelunakan temper); peran Mn pada rel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Silikon meningkatkan tegangan luluh ferit secara efektif per persen berat dibanding banyak unsur substitusi lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi: gunakan penguatan larutan padat sebagai pelengkap untuk meningkatkan stabilitas termal dan batas elastis matriks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baja pegas AISI 9260 memanfaatkan `~2% Si` untuk memperkuat matriks ferit sekaligus menghambat pengasaran sementit di suhu temper menengah, memberikan ketahanan *sagging* lebih tinggi dibanding baja karbon biasa. Latihan: Sebutkan satu dampak samping negatif penambahan Si `2%` pada tungku perlakuan panas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram kelarutan atom substitusi secara termodinamika penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 5C dan 2D ke sintesis mekanisme penguatan. Sumber: Krauss (2015), Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap peningkatan kadar paduan mahal selalu memberikan kenaikan kekuatan lebih besar dibanding optimasi jarak lamela atau suhu *tempering*.</p>
  </details>
  <details>
  <summary><h3>E. Trade-off Kekuatan vs Ketangguhan di Lima Komponen</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi rel, pegas, bantalan, kawat, dan rantai pada grafik kurva *banana plot* kekuatan tarik vs ketangguhan patah ($K_{Ic}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan alasan fisis tidak adanya satu baja yang sekaligus memiliki kekerasan tertinggi dan ketangguhan patah tertinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Posisi bantalan 52100 (kekerasan & kekuatan tekan puncak, $K_{Ic} \approx 15\text{–}20\text{ MPa}\sqrt{\text{m}}$); rel perlit halus ($K_{Ic} \approx 30\text{–}40$); pegas Q&T menengah; rantai angkat temper tinggi (ketangguhan tinggi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai panduan $K_{Ic}$ tipikal baja sangat kuat (bantalan 52100): `~15–20 MPa√m` (bisa meningkat ke `~22–28 MPa√m` dengan optimasi temper).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: pada setiap desain komponen baru, plot titik sasaran $(\sigma_y, K_{Ic})$ lalu pilih rute penguatan yang menepati koridor aman tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memaksa kekerasan baja pegas naik dari `48 HRC` ke `62 HRC` mungkin memindahkan posisinya mendekati zona bantalan 52100 yang ber-$K_{Ic}$ rendah, sehingga tak lagi aman terhadap benturan batu jalan atau goresan permukaan. Latihan: Mengapa rel R350HT dirancang tetap di kisaran perlit halus (`350–390 HBW`) dan tidak didorong ke struktur martensit `60 HRC`?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup material keramik struktural atau baja *maraging* mahal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sintesis mekanisme penguatan dan membuka sintesis diagram fasa–kinetika di Bab 14. Sumber: Ashby (2016), Ch. 4; Callister & Rethwisch (2018), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ketangguhan patah dapat dinaikkan dengan cara menaikkan kekerasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Sintesis II: Dari Peta Fasa dan CCT ke Pemilihan Rute Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan kembali Buku 24–26 dan Buku 33 (diagram Fe–Fe3C, TTT/CCT, Jominy) melalui perbandingan langsung rute pendinginan lima studi kasus.</p>
  <details>
  <summary><h3>A. Membandingkan Tiga Koridor Pendinginan pada Diagram CCT</h3></summary>
  <p><strong>Catatan:</strong> Memetakan jalur pendinginan rel (perlit), kawat (isothermal *patenting*), dan pegas/bantalan/rantai (melewati hidung ke martensit) pada satu diagram CCT konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menggambar sketsa posisi tiga kurva pendinginan utama dan menghubungkannya dengan struktur akhir yang terbentuk.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur 1 (pendinginan lambat–sedang terukur): memotong hidung perlit (rel R260/R350HT). Jalur 2 (pendinginan cepat lalu tahan di `~500–550 °C`): isothermal *patenting* (kawat baja). Jalur 3 (laju $>\text{CCR}$): menghindari hidung perlit/bainit hingga bawah $M_s$ (pegas, bantalan, rantai).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat terbentuknya martensit penuh: laju pendinginan $CR > CR_{\text{kritis}}$ agar kurva tidak menyentuh hidung transformasi difusional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan fasa sasaran; (2) periksa posisi hidung CCT baja terkait (bergeser kanan oleh Mn, Cr, Mo); (3) pilih media pendingin (udara, kabut air/polimer, garam cair, atau minyak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baja paduan pegas 5160, keberadaan Cr `0,8%` menggeser hidung CCT ke kanan sehingga pendinginan minyak (*oil quench*) sudah cukup melampaui $CR_{\text{kritis}}$ membentuk martensit, tanpa perlu *water quench* yang meretakkan pegas. Latihan: Mengapa baja rel eutektoid sengaja tidak diberi Mo dan Ni besar seperti baja rantai angkat?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menampilkan kurva CCT eksak berskala waktu detik per mutu baja.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum integrasi Buku 26 langsung ke Buku 35. Sumber: Krauss (2015), Ch. 10 & Ch. 15–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar jalur pendinginan *patenting* kawat baja langsung turun lurus hingga suhu ruang seperti *oil quench*.</p>
  </details>
  <details>
  <summary><h3>B. Mampu Keras (Hardenability) dan Ukuran Penampang Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tebal penampang terhadap perbedaan laju pendinginan permukaan versus inti komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memutuskan apakah sebuah baja cukup mampu keras untuk ketebalan pegas daun atau cincin bantalan tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan konduksi panas dari inti ke permukaan; risiko inti menjadi perlit/bainit lunak (*slack-quenched core*) pada komponen tebal; solusi penambahan Cr/Mo atau peralihan ke *case-carburizing*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin besar diameter/ketebalan penampang, makin besar diameter kritis ideal ($D_I$) yang wajib dimiliki baja agar tembus keras.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) ukur ketebalan kritis penampang; (2) baca kurva pendinginan pusat penampang untuk media minyak; (3) bandingkan dengan data uji Jominy mutu baja kandidat (Buku 33).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah pegas daun tebal `25 mm` tidak dapat dikeraskan tembus dengan baja karbon polos 1060 karena laju pendinginan inti terlalu lambat, sehingga wajib beralih ke baja paduan Cr (AISI 5160). Latihan: Sebutkan dua cara teknis bila inti sebuah cincin bantalan tebal gagal mencapai `60 HRC` setelah *oil quench*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus perhitungan $D_I$ Grossman dari Buku 33.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 33 langsung pada batas ukuran pegas (Bab 5B) dan bantalan (Bab 8D). Sumber: Krauss (2015), Ch. 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekerasan tinggi (*hardness*, ditentukan kadar C) dengan mampu keras tinggi (*hardenability*, ditentukan unsur paduan seperti Cr, Mn, Mo).</p>
  </details>
  <details>
  <summary><h3>C. Peran Suhu Austenitisasi Terhadap Posisi Kurva CCT dan Ms</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa suhu pemanasan awal juga menggeser hidung CCT dan titik mulai martensit ($M_s$) — bukan hanya komposisi kimia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan hubungan suhu austenitisasi dengan ukuran butir austenit, kadar C terlarut (pada 52100), dan risiko austenit sisa.</p>
  <h4>Poin bahasan</h4>
  <p>Ukuran butir lebih besar dan pelarutan karbida lebih banyak menggeser hidung CCT ke kanan (menaikkan mampu keras) sekaligus menurunkan suhu $M_s$ (menaikkan austenit sisa dan risiko retak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi kualitatif Andrews: $M_s$ turun tajam seiring kenaikan kadar C terlarut (`−423 × %C` pada estimasi linier).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah kontrol: pertahankan suhu austenitisasi tepat di jendela rekomendasi (jangan dinaikkan sembarangan hanya untuk mempercepat pemanasan tungku).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggunakan korelasi Andrews $M_s = 539 - 423\text{C} - 30{,}4\text{Mn} - 17{,}7\text{Ni} - 12{,}1\text{Cr} - 7{,}5\text{Mo}$, untuk titik tengah AISI 9260 (`C=0,60`, `Mn=0,875`), $M_s \approx 539 - 423(0{,}60) - 30{,}4(0{,}875) = 258{,}6\,^\circ\text{C}$. Jika karbon terlarut pada baja 52100 (`~1,45% Cr`, `~0,35% Mn`) naik dari `0,6%` ke `1,0%`, $M_s$ jatuh drastis sebesar sekitar `169 °C` (dari `~257 °C` turun menjadi `~88 °C`)! Latihan: Hitung perkiraan $M_s$ untuk titik tengah AISI 5160 (`C=0,60`, `Mn=0,875`, `Cr=0,80`).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Andrews bersifat empiris (deviasi $\pm 20\text{–}25\,^\circ\text{C}$) dan valid untuk rentang baja paduan rendah–menengah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif mengapa AISI 52100 dibatasi di bawah $A_{cm}$ (Bab 9A). Sumber: Krauss (2015), Ch. 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu tungku austenitisasi `50–100 °C` di atas spesifikasi demi mengejar target output produksi.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Panas Sisa vs Perlakuan Panas Ulang (Efisiensi Energi)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi industri antara proses *in-line* (rel *head-hardened*, *patenting* kawat) dan proses *batch/reheat* (pegas, bantalan, rantai).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menilai keuntungan biaya dan risiko distorsi dari kedua strategi pemrosesan tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>*In-line thermomechanical processing*: hemat energi karena tidak memanaskan ulang dari suhu ruang, cocok untuk produk panjang seragam (rel, batang kawat). *Reheat Q&T*: diperlukan saat komponen harus dibentuk dingin/dibubut presisi dulu (cincin bantalan, mata rantai las).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan tambahan; perbandingan alur pabrikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: tinjau bentuk geometri dan urutan pembentukan sebelum memilih rute *in-line* atau *reheat*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rel sepanjang 25–100 meter sangat tidak ekonomis dan mudah bengkok bila dipanaskan ulang seluruhnya dalam tungku *batch*, sehingga pendinginan terkendali *in-line* pasca-pengerolan menjadi standar global R350HT. Latihan: Mengapa cincin bantalan AISI 52100 wajib menjalani pemesinan lunak dahulu baru dikeraskan ulang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung jejak karbon kWh per ton baja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan metalurgi fisik dengan realitas manufaktur pabrik baja. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang proses perlakuan panas ulang untuk produk panjang tanpa mempertimbangkan energi dan distorsi masif.</p>
  </details>
  <details>
  <summary><h3>E. Memilih Media Pendingin Optimal: Udara, Polimer, Garam, Minyak, Air</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis memilih media *quench* yang cukup cepat membentuk struktur target tetapi cukup lembut menekan distorsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mencocokkan masing-masing dari lima studi kasus dengan media pendingin industrinya beserta alasan metalurginya.</p>
  <h4>Poin bahasan</h4>
  <p>Udara (rel R260); kabut air/polimer (rel R350HT); garam/timbal cair `~500–550 °C` (*patenting* kawat); minyak teragitasi (pegas 5160/9260, bantalan 52100); garam cair `~180–220 °C` (*martempering* cincin tipis); air/polimer cepat (rantai rendah karbon tertentu).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan kecepatan pendinginan relatif: Air/Brine $>$ Polimer kuat $>$ Minyak $>$ Garam cair hangat $>$ Udara tekan $>$ Udara tenang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: pilih media paling lambat yang masih mampu mencapai struktur sasaran tanpa memotong hidung transformasi yang tidak diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cincin bantalan 52100 berdinding tipis beralih dari minyak ke rendaman garam *martempering* (`180–220 °C`) karena keduanya mampu menghindari hidung perlit, namun garam mengurangi risiko distorsi oval secara drastis. Latihan: Sebutkan media pendingin terbaik dan alasan pemilihannya untuk baja pegas AISI 5160.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kurva perpindahan panas *film boiling* pada *quench*.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan membuka kerangka analisis kegagalan komparatif Bab 15. Sumber: Krauss (2015), Ch. 16 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memilih air dingin karena paling murah dan cepat tanpa memperhitungkan biaya cacat retak dan distorsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Sintesis III: Matriks Analisis Kegagalan Lintas Komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan pelajaran kegagalan dari Bab 4, 7, 10, 11D, dan 12E agar pembaca terlatih mendiagnosis akar masalah dari ciri patahan dan kondisi permukaan.</p>
  <details>
  <summary><h3>A. Kegagalan Permukaan: Aus, RCF, Dekarburisasi, dan Grinding Burn</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat mode kerusakan yang berawal tepat di serat terluar atau ratusan mikrometer di bawah permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengenali penyebab dominan kerusakan permukaan pada rel, pegas, bantalan, dan rantai rol.</p>
  <h4>Poin bahasan</h4>
  <p>Aus abrasif (rel & pin rantai); *ratchetting/head checks* (rel); dekarburisasi lunak (pegas & bantalan); *grinding burn* dan *wheel burn* (bantalan & rel).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua cacat permukaan menurunkan ketahanan lelah jauh lebih parah daripada cacat identik yang berada di sumbu netral.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnosis: (1) periksa apakah retak berawal tepat di permukaan luar; (2) ukur kekerasan mikro melintang dekat permukaan; (3) periksa tanda pemanasan gesekan lokal via etsa Nital.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: *Wheel burn* pada rel dan *grinding burn* pada bantalan sama-sama lahir dari pemanasan gesekan kilat diikuti *self-quenching* massa baja dingin di bawahnya, membentuk lapisan putih martensit getas pemicu retak. Latihan: Bandingkan dampak dekarburisasi pada pegas lentur dengan dampaknya pada lintasan bantalan tekan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme korosi erosi kavitasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4D, 7A, dan 10D dalam satu pola pikir umum. Sumber: Krauss (2015), Ch. 15 & Ch. 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji kekerasan mikro permukaan dan hanya memeriksa kekerasan inti saat menginvestigasi retak lelah permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Kegagalan Internal: Inklusi, Segregasi, dan Hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tiga musuh tersembunyi di dalam baja yang memicu patah mendadak tanpa tanda awal luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan bagaimana kebersihan peleburan dan kontrol hidrogen melindungi bantalan, rel, dan kawat baja.</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi oksida keras (penyebab *subsurface spalling* bantalan); segregasi karbon pusat (penyebab pulau martensit dan *chevron crack* kawat serta rel); penggetasan hidrogen (*hydrogen flaking* rel dan patah tertunda pegas berlapis seng).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kadar pengotor gas dan inklusi makin ketat seiring kenaikan kekuatan luluh komponen (bantalan VAR paling ketat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pencegahan: gunakan *vacuum degassing*, kontrol pendinginan billet, dan *baking* pasca-*electroplating* untuk komponen berkekuatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inklusi alumina yang nyaris tak berpengaruh pada pelat baja bangunan `250 MPa` berubah menjadi titik bencana yang menghancurkan umur pakai bantalan `2300 MPa` dan memicu *central burst* pada penarikan kawat `0,8% C`. Latihan: Mengapa komponen berkekuatan tinggi (`>1200 MPa`) jauh lebih rentan terhadap hidrogen dibanding baja lunak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas deteksi cacat internal dengan tomografi sinar-X.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4C, 7B, 10A–B, dan 11D. Sumber: ASTM A295; Krauss (2015), Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari penyebab kegagalan hanya dari pemeriksaan permukaan luar dan lupa memotong sampel melintang untuk uji inklusi.</p>
  </details>
  <details>
  <summary><h3>C. Cacat Akibat Kesalahan Perlakuan Panas dan Pengelasan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola kegagalan yang bersumber dari kesalahan suhu/waktu di bengkel atau pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mendiagnosis kegagalan akibat *overheating*, *under-tempering*, TME, penundaan *tempering*, dan pengelasan tak terkendali.</p>
  <h4>Poin bahasan</h4>
  <p>*Overheating* (butir kasar, austenit sisa tinggi); *under-tempering* (terlalu getas); TME (`260–370 °C`); retak *quench* tunda; HAZ getas/lunak pada pengelasan rel dan larangan las pada pegas/rantai angkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist investigasi tungku: catat log suhu aktual, waktu tahan, media *quench*, dan selang waktu menuju *tempering*.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: bila terjadi patah getas intergranular dini pada komponen Q&T, curigai terlebih dahulu *overheating*, retak *quench*, atau hidrogen sebelum menyalahkan beban operasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Retak halus tajam melingkar yang muncul bahkan sebelum bantalan dipasang mengarah pada *delayed quench cracking* akibat penundaan *tempering* atau suhu austenitisasi terlalu tinggi melewati $A_{cm}$. Latihan: Jelaskan perbedaan ciri fisik kegagalan akibat HAZ pada las rel *head-hardened* versus las ilegal pada pegas daun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi termokopel tungku industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3E, 6C, 7C, 9A–B, dan 12B. Sumber: Krauss (2015), Ch. 19–20.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalahkan bahan baku pemasok setiap kali terjadi retak padahal akar masalah berada pada penyimpangan suhu tungku internal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Faktor Lingkungan: Suhu Dingin Ekstrem dan Media Korosif</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana lingkungan layanan memicu transisi dari patah ulet menjadi patah rapuh atau korosi-lelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan tindakan perlindungan tambahan ketika komponen rel, pegas, atau rantai beroperasi di iklim dingin atau lingkungan garam/laut.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan $K_{Ic}$ dan energi impak Charpy pada suhu rendah; korosi *pitting* kaki rel dan pegas suspensi; penekanan korosi celah di antara mata rantai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suhu transisi ulet–getas (DBTT) menentukan risiko patah rapuh mendadak pada komponen berdampak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi: pilih baja butir halus berkadar P/S rendah untuk layanan suhu dingin, dan terapkan pelapisan pelindung utuh (cat epoksi/galvanis terkendali) untuk lingkungan korosif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pegas suspensi mobil di daerah ber-garam jalan musim dingin sering patah bukan karena beban melebihi batas desain, melainkan karena pit korosi memperbesar konsentrasi tegangan hingga memicu retak lelah. Latihan: Sebutkan satu alasan mengapa baja bantalan standar 52100 perlu diganti ke 440C pada lingkungan yang selalu basah/korosif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik proteksi katodik (milik rumpun Korosi).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4B, 7B, dan 12E. Sumber: Callister & Rethwisch (2018), Ch. 8 & Ch. 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan data uji laboratorium kering bersuhu `25 °C` untuk memprediksi umur komponen di lingkungan garam basah atau `-30 °C`.</p>
  </details>
  <details>
  <summary><h3>E. Protokol Investigasi Kegagalan Metalurgi 6 Langkah</h3></summary>
  <p><strong>Catatan:</strong> Membakukan langkah sistematis menginvestigasi patahan komponen logam agar objektif dan dapat dipertanggungjawabkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun rencana investigasi kegagalan komponen mekanis dari pengumpulan bukti di lapangan hingga rekomendasi koreksi.</p>
  <h4>Poin bahasan</h4>
  <p>6 langkah: (1) kumpulkan riwayat operasi & lindungi patahan; (2) inspeksi visual makroskopis; (3) uji kekerasan permukaan & inti; (4) analisis komposisi kimia (OES/EDS); (5) metalografi melintang (struktur, inklusi, dekarburisasi); (6) sintesis akar penyebab & tindakan pencegahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; prosedur investigasi standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jalankan pengujian non-destruktif (foto, visual) lebih dulu sebelum memotong sampel untuk pengujian destruktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjaga kedua sisi patahan pegas bebas karat dan tidak saling digesekkan menjaga keaslian *beach marks* sehingga lokasi asal retak tetap dapat dibaca jelas. Latihan: Mengapa memotong sampel metalografi tepat melalui titik asal retak tanpa mendokumentasikannya terlebih dulu merupakan kesalahan fatal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan protokol resmi ASTM E2332 penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kelompok sintesis kegagalan dan mengantar ke studi keputusan seleksi Bab 16. Sumber: Callister & Rethwisch (2018), Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke uji tarik destruktif sebelum mengidentifikasi asal retak dan memeriksa dekarburisasi permukaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Latihan Keputusan Pemilihan Material dan Perlakuan Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi skenario keputusan nyata bagi pembaca untuk memilih mutu baja, target kekerasan, dan perlakuan panas yang tepat tanpa melanggar batas anggaran atau keandalan.</p>
  <details>
  <summary><h3>A. Skenario A: Meningkatkan Umur Rel di Tikungan Tajam Tambang</h3></summary>
  <p><strong>Catatan:</strong> Menguji keputusan peningkatan mutu rel dari R260 standar ke R350HT untuk mengatasi keausan sisi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan argumen teknis dan persyaratan tambahan pengelasan/penggerindaan saat meningkatkan mutu rel.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah: keausan sisi gauge berlebihan pada tikungan berjari-jari kecil berbeban gandar berat. Evaluasi: ganti ke R350HT (`350–390 HBW`), kontrol HAZ pengelasan *flash-butt*, jadwalkan *rail grinding* preventif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan kekuatan tarik minimum: `~900 MPa` (R260) $\to$ `~1175 MPa` (R350HT), naik sekitar `+30,6%`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan mode kegagalan dominan adalah aus & *head checks*; (2) hitung estimasi penghematan siklus ganti rel dibanding selisih biaya R350HT; (3) perbarui prosedur pengelasan lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasang R350HT pada tikungan tambang meningkatkan kekerasan permukaan lari dari `260–300 HBW` menjadi `350–390 HBW`, memperlambat deformasi plastis dan keausan abrasif. Namun teknisi lapangan wajib menyesuaikan parameter pengelasan agar HAZ tidak terlalu melunak. Latihan: Jika lintasan tersebut berupa jalur lurus beban ringan, apakah penggantian ke R350HT masih ekonomis?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis finansial NPV lengkap jalur kereta.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh Bab 2–4 dalam skenario keputusan nyata. Sumber: EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Meningkatkan mutu rel di lapangan tanpa memperbarui prosedur las dan inspeksi penggerindaan.</p>
  </details>
  <details>
  <summary><h3>B. Skenario B: Mengatasi Patah Lelah Dini Pegas Daun Truk</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis dan merancang ulang spesifikasi pegas daun tebal yang sering patah di bawah umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memilih paket perbaikan menyeluruh: mutu mampu keras (AISI 5160), atmosfer bebas dekarburisasi, temper aman, dan *shot peening*.</p>
  <h4>Poin bahasan</h4>
  <p>Masalah: pegas patah sebelum 100.000 km; hasil lab menunjukkan inti lunak (`35 HRC`) akibat pemakaian baja karbon polos ber-mampu keras rendah + lapisan dekarburisasi `0,2 mm`.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi target: AISI 5160 (`0,56–0,64% C`, `0,70–0,90% Cr`), *oil quench* + temper `>400 °C` (`50–54 HRC` seragam), nol dekarburisasi total, *shot peening* sisi tarik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) audit akar penyebab kegagalan lama; (2) perbaiki mutu baja agar mampu keras penuh; (3) perbaiki atmosfer tungku & tambah *shot peening*; (4) validasi lewat uji metalografi sampel awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengganti baja karbon polos ke AISI 5160 menaikkan pengerasan tembus hingga ke inti daun pegas tebal; menghilangkan dekarburisasi dan menambahkan *shot peening* menutup peluang inisiasi retak di permukaan tarik. Latihan: Mengapa perbaikan suhu *tempering* saja tidak akan menyelamatkan pegas jika inti tetap gagal membentuk martensit saat *quench*?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah desain jumlah daun atau braket suspensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh Bab 5–7. Sumber: SAE J404; Krauss (2015), Ch. 16–17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi atmosfer tungku setelah mengganti mutu baja ke paduan lebih mahal.</p>
  </details>
  <details>
  <summary><h3>C. Skenario C: Memilih Baja untuk Bantalan Besar vs Presisi Kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemilahan antara AISI 52100 rute VD, AISI 52100 rute ESR/VAR, dan baja karburisasi (8620/9310).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menetapkan rute peleburan dan proses perlakuan panas yang tepat sesuai diameter cincin dan kekritisan aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga sub-kasus: (1) bantalan bola mesin cuci berdiameter 30 mm; (2) bantalan spindel CNC presisi ultra-tinggi (`<1 µm` *runout*); (3) bantalan cincin besar 600 mm berbeban kejut berat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan: (1) 52100 VD + temper ganda `160 °C`; (2) 52100 VAR + kriogenik `−80 °C` + temper ganda; (3) baja karburisasi 9310/18CrNiMo7-6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) evaluasi tebal dinding cincin; (2) evaluasi tuntutan stabilitas dimensi dan kekritisan kegagalan; (3) tentukan kombinasi baja, peleburan, dan perlakuan panas paling hemat namun aman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai AISI 52100 rute VAR dengan *cryogenic treatment* untuk bantalan mesin cuci biasa merupakan pemborosan biaya ekstrem (*over-engineering*), sementara memakainya untuk bantalan cincin 600 mm berbeban impak berisiko gagal karena inti kurang tangguh dan pengerasan tak tembus. Latihan: Pilih kombinasi terbaik untuk bantalan poros turbin angin utama berdiameter besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merinci merek dagang produsen bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh Bab 8–10. Sumber: ASTM A295; Krauss (2015), Ch. 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu spesifikasi '52100 terbaik/termahal' untuk semua ukuran dan kelas beban bantalan.</p>
  </details>
  <details>
  <summary><h3>D. Skenario D: Mengganti Kawat Baja untuk Lingkungan Pesisir</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kompensasi metalurgi saat kawat baja tarik dingin harus diberi pelapisan galvanis celup panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan penyesuaian target kekuatan penarikan sebelum galvanisasi serta kebutuhan uji keuletan pasca-pelapisan.</p>
  <h4>Poin bahasan</h4>
  <p>Tantangan: kawat jembatan/penahan beban di udara laut membutuhkan lapisan seng tahan korosi, tetapi suhu rendaman seng `~450 °C` sedikit melunakkan kawat tarik dingin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keseimbangan: pilih diameter dan kekuatan tarik awal sedikit lebih tinggi; jaga suhu dan waktu celup galvanisasi minimal; uji tarik dan uji puntir pasca-pelapisan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan spesifikasi kekuatan tarik akhir berlaku untuk kondisi *setelah* galvanisasi; (2) kendalikan parameter *patenting* dan reduksi; (3) verifikasi daya rekat lapisan seng.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila spesifikasi akhir meminta kekuatan tarik minimum `1770 MPa` pasca-galvanisasi, pabrik kawat menargetkan kekuatan tarik pra-galvanisasi sedikit lebih tinggi (misal `~1830–1860 MPa`) untuk mengompensasi pelunakan termal ringan di rendaman `450 °C`. Latihan: Mengapa baja tahan karat austenitik tidak menjadi pengganti otomatis untuk kawat jembatan berdiameter besar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem pembungkus *dehumidification* kabel jembatan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 11 secara utuh. Sumber: Krauss (2015), Ch. 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli kawat yang lulus uji tarik *pra-galvanisasi* lalu berasumsi kekuatannya tetap sama setelah dicelup seng panas.</p>
  </details>
  <details>
  <summary><h3>E. Skenario E: Audit Pengadaan Rantai Angkat untuk Cuaca Dingin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria penerimaan rantai angkat paduan untuk operasi pelabuhan atau tambang bersuhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merumuskan syarat kadar karbon rendah, keuletan minimal, temper tinggi, dan uji impak suhu rendah.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya: patah getas mendadak pada beban kejut di cuaca beku. Solusi: baja paduan Cr–Ni–Mo `~0,20–0,30% C`, Q&T menyeluruh pasca-las *flash-butt*, temper tinggi, bukti uji *proof load* & energi impak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target verifikasi: sertifikat grade (EN 818 Grade 80/100), batas keuletan `≥20%`, inspeksi visual bebas cacat las.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tolak rantai tanpa sertifikat mutu dan uji *proof load*; (2) pastikan seluruh mata rantai telah di-Q&T pasca-las; (3) jadwalkan inspeksi aus diameter berkala (tolak bila susut `≥10%`).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan rantai baja karbon polos tanpa paduan Ni/Mo pada suhu `-20 °C` berisiko tinggi mengalami patah getas mendadak saat derek menerima hentakan kecil, sedangkan rantai paduan Grade 80/100 teruji menjaga ketangguhannya. Latihan: Sebutkan dua tanda fisik lapangan yang mewajibkan sebuah rantai angkat segera dipensiunkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan regulasi keselamatan angkat-angkut nasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 12 secara utuh. Sumber: Krauss (2015), Ch. 16 & Ch. 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rantai pengikat kargo tak-tersertifikasi untuk mengangkat beban gantung di atas pekerja.</p>
  </details>
  <details>
  <summary><h3>F. Menulis Spesifikasi Material Satu Halaman (Engineering Datasheet)</h3></summary>
  <p><strong>Catatan:</strong> Mengajarkan cara menyusun ringkasan spesifikasi teknis material yang jelas, terukur, dan bebas ambiguitas bagi pemasok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu merangkum enam elemen wajib spesifikasi baja komponen kritis dalam satu lembar teknis ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Enam elemen: (1) standar & mutu kimia; (2) rute peleburan & batas inklusi; (3) kondisi perlakuan panas & target kekerasan (permukaan + inti); (4) batas dekarburisasi/cacat permukaan; (5) metode pengujian & sertifikat (EN 10204 3.1); (6) perlakuan pascaproses (*shot peening*/pelapisan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; format standar dokumen teknis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: isi keenam elemen tanpa meninggalkan frasa kabur seperti 'mutu baik' atau 'cukup keras'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Frasa buruk berbunyi 'baja pegas keras dan kuat'. Frasa rekayasa berbunyi 'AISI 5160 per SAE J404, oil quench + temper ke `50–54 HRC` inti & permukaan, dekarburisasi total = `0 mm`, shot peening sisi tarik, sertifikat EN 10204 3.1'. Latihan: Ubah permintaan kabur 'baja bantalan kualitas bagus' menjadi spesifikasi 6 elemen lengkap.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul hukum kontrak pengadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan keputusan seleksi dan mengantar ke ringkasan rumpun (Bab 17). Sumber: ASTM A295; SAE J404; EN 13674-1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan spesifikasi lisan tanpa angka toleransi sehingga pemasok bebas memasok grade termurah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Rumpun Metalurgi Fisik dan Diagram Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum perjalanan utuh rumpun Metalurgi Fisik dan Diagram Fasa (Buku 24 hingga Buku 35), menunjukkan bagaimana setiap buku saling menyambung menjadi satu kompetensi terpadu.</p>
  <details>
  <summary><h3>A. Peta Benang Merah: Dari Diagram Biner ke Komponen Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kembali alur pengetahuan rumpun dari konsep dasar kesetimbangan hingga keputusan material industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan keterkaitan fungsi antara Buku 24–25 (peta fasa), Buku 26–27 (kinetika), Buku 28–33 (penguatan & perlakuan panas), dan Buku 34–35 (baja & studi kasus).</p>
  <h4>Poin bahasan</h4>
  <p>Alur logika: Diagram biner (Buku 24) $\to$ Fe–Fe$_3$C (Buku 25) $\to$ TTT/CCT & martensit (Buku 26–27) $\to$ mekanisme penguatan & uji mampu keras (Buku 28–33) $\to$ taksonomi baja (Buku 34) $\to$ studi kasus terintegrasi (Buku 35).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan baru; peta konsep lintas rumpun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: tinjau kembali simpul mana yang masih terasa lemah dan rujuk kembali buku terkait sebelum melangkah ke rumpun berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat membedah mengapa rel R350HT tahan aus (`350–390 HBW`), pembaca memadukan pemahaman eutektoid (Buku 25), hidung perlit CCT (Buku 26), penguatan jarak lamela (Buku 28), dan standar mutu baja (Buku 34–35). Latihan: Telusuri 4 buku prasyarat yang paling relevan untuk memahami perlakuan panas bantalan AISI 52100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang materi rinci dari buku-buku sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian rumpun Metalurgi Fisik dan Diagram Fasa. Sumber: Callister & Rethwisch (2018), Ch. 9–11; Krauss (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari tiap buku metalurgi secara terpisah-pisah seolah tidak saling berkaitan.</p>
  </details>
  <details>
  <summary><h3>B. Tujuh Prinsip Emas Metalurgi Fisik dalam Praktik Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan tujuh kaidah praktis paling berguna yang harus selalu diingat saat berhadapan dengan baja berbeban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menerapkan tujuh prinsip emas untuk mengaudit dengan cepat klaim teknis mengenai kekuatan, kekerasan, dan umur pakai baja.</p>
  <h4>Poin bahasan</h4>
  <p>(1) Struktur mikro menentukan sifat, bukan kimia saja; (2) Kekerasan $\ne$ mampu keras; (3) Kadar C mengatur kekerasan puncak martensit; (4) Permukaan mengatur umur lelah; (5) Inklusi keras memicu kegagalan RCF; (6) Suhu layanan dibatasi suhu temper; (7) Tidak ada satu baja terbaik untuk semua beban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tujuh prinsip operasional terverifikasi oleh kelima studi kasus Buku 35.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: gunakan tujuh prinsip ini sebagai filter pertama sebelum menyetujui perubahan mutu baja atau suhu proses di pabrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Prinsip #2 langsung menangkap kekeliruan saat seseorang mencoba mengeraskan poros baja karbon polos berdiameter besar hanya dengan menambah karbon alih-alih menambah Cr/Mo untuk mampu keras. Latihan: Pilih satu dari tujuh prinsip emas dan jelaskan bukti konkretnya dari studi kasus pegas atau rel.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada baja karbon/paduan; logam non-ferro seperti Al/Ti memiliki catatan tambahan tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi intisari yang mudah diingat pasca menyelesaikan rumpun. Sumber: Krauss (2015), Ch. 15–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Terlalu percaya pada angka katalog kekuatan puncak tanpa memeriksa prinsip #4 (permukaan) dan #5 (inklusi).</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Kesiapan Pembaca: Kuis Konseptual Lintas Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan instrumen refleksi mandiri lima pertanyaan konseptual lintas rel, pegas, bantalan, kawat, dan rantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjawab lima pertanyaan integratif tanpa merujuk kembali catatan untuk memastikan penguasaan materi.</p>
  <h4>Poin bahasan</h4>
  <p>Soal mengenai pilihan perlit vs martensit rel; fungsi Si pada 9260; alasan austenitisasi parsial 52100; tujuan *patenting* kawat; dan alasan rendahnya C pada rantai angkat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target penguasaan mandiri: mampu menjelaskan mekanisme sebab–akibat setiap jawaban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: jawab kelima pertanyaan secara lisan atau tertulis dalam 2–3 kalimat masing-masing, lalu cocokkan dengan rujukan bab terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Soal: 'Mengapa rantai angkat (`~0,25% C`) dan rel (`~0,75% C`) berbeda jauh kadar karbonnya padahal sama-sama komponen berat kereta/derek?' Jawaban kunci: rantai wajib mampu las *flash-butt* dan melar `≥20%` sebelum putus sebagai peringatan keselamatan, sedangkan rel memaksimalkan fraksi perlit halus untuk ketahanan aus kontak roda. Latihan: Jawab mengapa AISI 52100 tidak diaustenitisasi melampaui $A_{cm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan ujian formal akademis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani ringkasan ke arah pengembangan lanjutan di Bab 18. Sumber: Krauss (2015), Ch. 15–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal jawaban singkat tanpa memahami mekanisme transformasi di baliknya.</p>
  </details>
  <details>
  <summary><h3>D. Tren Riset Terkini: Baja Rel Bainitik dan Bantalan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara singkat arah inovasi material masa depan pada kelima komponen agar pembaca tidak terpaku pada mutu konvensional semata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyebutkan minimal dua tren pengembangan mutakhir untuk rel, bantalan, atau kawat baja.</p>
  <h4>Poin bahasan</h4>
  <p>Baja rel bainitik bebas karbida (*carbide-free bainitic rail*) untuk ketangguhan & tahan RCF ekstrem; bantalan hibrida (cincin baja 52100 + bola keramik $\text{Si}_3\text{N}_4$) untuk kecepatan tinggi & isolasi listrik; kawat baja generasi baru berkekuatan ultra-tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Catatan pengantar konseptual; standar industri arus utama tetap merujuk EN 13674-1 dan ASTM A295.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi inovasi: bandingkan biaya tambahan material mutakhir terhadap potensi perpanjangan interval perawatan komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada motor listrik kendaraan berkecepatan tinggi, bantalan hibrida dengan bola keramik $\text{Si}_3\text{N}_4$ mulai dipakai untuk mencegah kerusakan percikan arus listrik (*fluting*) yang merusak cincin baja biasa. Latihan: Mengapa baja rel bainitik bebas karbida menarik untuk lintasan berkecepatan dan berbeban sangat tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi manufaktur keramik teknis $\text{Si}_3\text{N}_4$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas baja ke rumpun Material Maju dan Keramik. Sumber: Callister & Rethwisch (2018), Ch. 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap teknologi baru otomatis selalu menggantikan baja konvensional di semua kelas biaya.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Terintegrasi & Standar Rujukan Rumpun</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat sumber primer dan standar industri paling otoritatif untuk referensi lanjutan pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan pertanyaan teknis spesifik ke buku atau standar industri yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan: teori dasar & pedagogi (Callister & Rethwisch 2018); baja mendalam (Krauss 2015); indeks seleksi (Ashby 2016); standar rel (EN 13674-1); standar bantalan (ASTM A295, ISO 683-17, ASTM E45); standar baja pegas (SAE J404).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap standar wajib selalu diperiksa revisi/edisi terbarunya saat dipakai dalam proyek nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: selalu verifikasi edisi berlaku standar sebelum memasukkannya ke dokumen spesifikasi pengadaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika merancang spesifikasi rel baru di proyek infrastruktur, rujuk langsung teks resmi EN 13674-1 edisi aktif, bukan hanya ringkasan blog pemasok. Latihan: Tentukan dua rujukan standar yang harus dicek saat mengaudit kualitas inklusi lot baja bantalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan akses lisensi resmi dokumen standar ISO/EN/ASTM.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan mengantar ke Bab 18 (Jembatan ke Rumpun Berikutnya). Sumber: Daftar Pustaka Utama Buku 35.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip angka standar dari edisi lama tanpa memverifikasi apakah telah direvisi atau digantikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup dan Transisi ke Rumpun Berikutnya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum pencapaian belajar Buku 35 sekaligus menunjukkan koneksi langsung ke cabang/rumpun Teknik Mesin selanjutnya seperti Perlakuan Panas, Metalurgi Serbuk, dan Pengujian Material.</p>
  <details>
  <summary><h3>A. Transisi ke Rumpun Metalurgi Serbuk dan Material Maju</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bagaimana komponen dengan geometri rumit atau komposisi sulit dicor/ditempa diproduksi lewat rute serbuk logam (PM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menjelaskan hubungan antara kebutuhan kontrol porositas/inklusi di Buku 35 dan tantangan pemrosesan serbuk di Buku 36–47.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan metalurgi ingot konvensional (peleburan) vs pemadatan & sintering serbuk; aplikasi roda gigi PM dan material komposit matriks logam.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan baru; orientasi transisi lintas rumpun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: lanjutkan ke Buku 36 setelah menguasai seluruh konsep dasar diagram fasa dan penguatan baja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengalaman membaca peran ukuran partikel karbida dan inklusi pada bantalan 52100 akan mempermudah pemahaman tentang porositas sisa dan sintering pada rumpun Metalurgi Serbuk. Latihan: Sebutkan satu keunggulan komponen metalurgi serbuk dibanding komponen hasil pemesinan batang baja utuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik sintering laser (SLM) atau parameter kompaksi serbuk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir rumpun Metalurgi Fisik (Buku 35) ke awal rumpun berikutnya (Buku 36). Sumber: Callister & Rethwisch (2018), Ch. 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metalurgi serbuk tidak memerlukan pemahaman diagram fasa karena tidak melalui pencairan penuh.</p>
  </details>
  <details>
  <summary><h3>B. Koneksi ke Pengujian Material dan Analisis Kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa seluruh verifikasi kekerasan, impak, lelah, inklusi, dan patahan di Buku 35 bertumpu pada metode uji terstandar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu memetakan kebutuhan uji pada rel, pegas, bantalan, kawat, dan rantai ke rumpun Pengujian Material dan Analisis Kegagalan.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kekerasan (HBW untuk rel, HRC untuk pegas/bantalan); uji impak Charpy (rantai & rel); uji tarik & puntir (kawat); rating inklusi ASTM E45 & fraktografi SEM.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan rumus baru; panduan peta uji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: pelajari prosedur standar pengujian tarik, kekerasan, impak, dan analisis kegagalan secara mendalam di Buku 48–59.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Keterampilan membedakan kawah *spall* akibat inklusi oksida vs kontaminasi pelumas akan dipertajam dalam rumpun Pengujian Material dan Analisis Kegagalan. Latihan: Pasangkan masing-masing komponen (rel, pegas, bantalan, kawat) dengan uji kekerasan atau uji mekanis utamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang SOP standar ASTM E8/E18/E23.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan dukungan laboratorium bagi setiap keputusan material. Sumber: Callister & Rethwisch (2018), Ch. 6 & Ch. 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka uji kekerasan tanpa memeriksa skala dan ketebalan sampel minimum sesuai standar.</p>
  </details>
  <details>
  <summary><h3>C. Koneksi ke Rumpun Perlakuan Panas dan Pengerasan Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pendalaman proses tungku, atmosfer pelindung, media *quench*, dan *case hardening* yang disinggung di Buku 35.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengidentifikasi isu operasional pabrik perlakuan panas yang akan diulas lebih mendalam pada rumpun Perlakuan Panas (Buku 60–70).</p>
  <h4>Poin bahasan</h4>
  <p>Kontrol atmosfer tungku anti-dekarburisasi (gas endotermik/vakum); pemilihan dan perawatan oli/polimer *quench*; proses karburisasi/nitridasi pin rantai dan bantalan besar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan: Buku 35 berfokus pada *mengapa* struktur tertentu dipilih; Buku 60–70 fokus pada *bagaimana* mengoperasikan proses tungkunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: rujuk rumpun Perlakuan Panas saat menyusun instruksi kerja tungku rinci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghilangkan risiko dekarburisasi pegas AISI 9260 yang dibahas di Bab 7A, pembaca akan mempelajari kontrol potensial karbon atmosfer tungku pada rumpun Perlakuan Panas. Latihan: Sebutkan dua parameter operasi tungku penting untuk mencegah retak *quench* pada baja 52100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi kurva difusi karburisasi tungku.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup batas antara teori studi kasus dan rekayasa proses tungku. Sumber: Krauss (2015), Ch. 16–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan target mikrostruktur (ranah metalurgi fisik) dengan kontrol katup gas tungku (ranah operasi perlakuan panas).</p>
  </details>
  <details>
  <summary><h3>D. Proyek Mini Mandiri: Audit Komponen Baja di Lingkungan Sekitar</h3></summary>
  <p><strong>Catatan:</strong> Mengajak pembaca menerapkan seluruh kerangka Buku 35 pada satu komponen baja nyata yang dijumpai di industri atau bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu menyusun laporan singkat 2 halaman berisi dugaan mutu baja, target mikrostruktur, mode kegagalan kritis, dan cara inspeksinya.</p>
  <h4>Poin bahasan</h4>
  <p>Pilihan objek proyek: pegas suspensi motor, mata rantai derek, bantalan roda, potongan kawat sling, atau komponen permesinan keras lainnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format wajib: (1) fungsi & beban utama; (2) kandidat mutu & komposisi; (3) mikrostruktur & perlakuan panas sasaran; (4) potensi kegagalan dominan; (5) satu usulan peningkatan keandalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: amati komponen nyata (tanpa merusak komponen aktif!), kumpulkan referensi standar, dan susun matriks 5 bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek mini pada pegas standar tengah sepeda motor memetakan beban tarik siklik, memprediksi mutu baja karbon sedang/paduan pegas, menjelaskan bahaya pit korosi di permukaan bawah, dan menyarankan pelapisan epoksi utuh pasca-*shot peening*. Latihan: Pilih satu komponen baja nyata di sekitar Anda dan lengkapi 5 butir analisisnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengharuskan pengujian laboratorium destruktif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengubah pemahaman bacaan menjadi keterampilan analisis teknik mesin praktis. Sumber: Ashby (2016); Krauss (2015).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis deskripsi umum tanpa menghubungkannya dengan mekanisme penguatan dan mode kegagalan spesifik.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi Akhir: Membaca Baja sebagai Arsip Sejarah Termal</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 35 dengan kesadaran bahwa setiap komponen baja yang sukses adalah hasil kendali presisi atas peta fasa, waktu pendinginan, kebersihan, dan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mampu mengartikulasikan secara ringkas mengapa pemahaman metalurgi fisik wajib dimiliki oleh insinyur perancangan dan manufaktur.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis peran insinyur: menjembatani teori laboratorium (diagram fasa, CCT, dislokasi) ke keselamatan manusia (rel kereta tanpa patah, pegas tak putus, bantalan presisi, rantai derek aman).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memerlukan persamaan tambahan; penutup reflektif dan operasional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah akhir: simpan tabel perbandingan Bab 12F dan protokol investigasi Bab 15E sebagai acuan kerja sehari-hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika memeriksa patahan rel atau pegas dengan mikroskop, insinyur sedang 'membaca kembali' sejarah termal baja — apakah ia didinginkan terlalu cepat, terlalu panas di tungku, kehilangan karbon di permukaan, atau tercemar inklusi oksida. Latihan: Tulis satu paragraf pelajaran paling penting yang Anda bawa dari rumpun Metalurgi Fisik dan Diagram Fasa.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup secara utuh Buku 35 tanpa membuka topik cabang baru.</p>
  <h4>Keterkaitan</h4>
  <p>Akhir resmi Blueprint Buku 35 (Rumpun Metalurgi Fisik dan Diagram Fasa, Cabang Material dan Metalurgi, Bidang 02 Teknik Mesin). Sumber: Krauss (2015); Callister & Rethwisch (2018).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pelajaran metalurgi fisik hanya hafalan teori yang tidak berguna ketika terjun ke lapangan kerja teknik mesin.</p>
  </details>
</details>

