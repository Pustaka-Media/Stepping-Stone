<h1>SAR: Hubungan Struktur–Aktivitas</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> Hubungan Struktur–Aktivitas (<em>Structure–Activity Relationship</em>, SAR) secara sistematis dan kualitatif: eksplorasi seri analog, homologasi dan percabangan alkil, modifikasi cincin, efek elektronik dan sterik substituen, bioisosterisme klasik dan non-klasik (termasuk H vs F, CO vs NH, CH<sub>2</sub> vs O, serta pengganti asam karboksilat dan fosfat), pembatasan konformasi, simplifikasi dan ekstensi molekuler, optimasi akses target (keseimbangan LogP/LogD dan kelarutan), strategi pro-obat (<em>carrier-linked</em>, bioprekursor, bertarget), pemblokiran metabolik dan penghindaran toksikofor, analisis <em>activity cliff</em> dan <em>Matched Molecular Pairs</em>, studi kasus optimasi penuntun (propranolol, sildenafil, enalapril), serta alur kerja industri farmasi (H2L hingga kandidat praklinis). TIDAK membahas kimia organik dasar (Buku 01–06), pemodelan farmakofor 3D dan <em>virtual screening</em> (Buku 28), QSAR matematis dan <em>docking</em> mekanistik (Buku 30), sintesis organik parasetamol/aspirin (Buku 31), biotransformasi metabolisme Fase I/II mendalam (Buku 32), maupun farmakologi klinis detail (Bidang 05 Kedokteran dan Ilmu Kesehatan).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Patrick, G. L. (2023).</strong> <em>An Introduction to Medicinal Chemistry</em> (Edisi ke-7). Oxford: Oxford University Press. ISBN: 978-0-19-886666-4.</li>
<li><strong>Silverman, R. B., &amp; Holladay, M. W. (2014).</strong> <em>The Organic Chemistry of Drug Design and Drug Action</em> (Edisi ke-3). San Diego: Academic Press / Elsevier. ISBN: 978-0-12-382030-3.</li>
<li><strong>Wermuth, C. G., Aldous, D., Raboisson, P., &amp; Rognan, D. (Eds.). (2015).</strong> <em>The Practice of Medicinal Chemistry</em> (Edisi ke-4). London: Academic Press / Elsevier. ISBN: 978-0-12-417205-0.</li>
<li><strong>Roche, V. F., Zito, S. W., Lemke, T. L., &amp; Williams, D. A. (2020).</strong> <em>Foye's Principles of Medicinal Chemistry</em> (Edisi ke-8). Philadelphia: Wolters Kluwer / Lippincott Williams &amp; Wilkins. ISBN: 978-1-4963-8502-4.</li>
<li><strong>Di, L., &amp; Kerns, E. H. (2016).</strong> <em>Drug-Like Properties: Concepts, Structure Design and Methods from ADME to Toxicity Optimization</em> (Edisi ke-2). San Diego: Academic Press / Elsevier. ISBN: 978-0-12-801076-1.</li>
</ul>

<details>
<summary><h2>Bab 1: Kerangka Kerja Hubungan Struktur–Aktivitas (SAR) Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan fondasi konseptual dan kuantitatif eksplorasi SAR pada seri analog tanpa memasuki pemodelan QSAR multivariabel.</p>
<details>
<summary><h3>A. Konsep Dasar Hubungan Struktur–Aktivitas (SAR) dan Seri Analog</h3></summary>
<p><strong>Catatan:</strong> Memeriksa hubungan perubahan gugus fungsi tunggal pada kerangka penuntun terhadap afinitas target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang seri analog terkendali dari satu senyawa penuntun dan menafsirkan selisih energi bebas ikatan.</p>
<h4>Poin bahasan</h4><ul><li>Definisi senyawa penuntun (lead) dan seri analog satu variabel.</li><li>Pembedaan gugus pengikat primer dengan gugus modulator.</li><li>Pola tren SAR datar, tajam, dan terbalik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Seri analog berbagi inti (scaffold) sama dan berbeda pada satu posisi substituen R<sub>i</sub>. Rasio potensi R = IC<sub>50,penuntun</sub> / IC<sub>50,analog</sub>; selisih energi bebas &Delta;&Delta;G &asymp; &minus;RT ln(K<sub>i,penuntun</sub> / K<sub>i,analog</sub>) dengan RT = 2,479 kJ/mol pada 298 K.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tetapkan struktur penuntun acuan dan nilai K<sub>i</sub> baseline dari uji identik.</li><li>2. Variasikan hanya satu posisi R<sub>i</sub> per gelombang sintesis.</li><li>3. Hitung rasio R dan &Delta;&Delta;G pada 298 K untuk menilai stabilisasi ikatan.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun 4-aminopirimidina memiliki K<sub>i</sub> = 800 nM. Analog A1 (3-metil) memberi K<sub>i</sub> = 160 nM (R = 5,0 kali; &Delta;&Delta;G = &minus;2,479 &times; ln(5,0) = &minus;3,99 kJ/mol, lebih stabil). Analog A2 (3-metoksi) memberi K<sub>i</sub> = 3.200 nM (melemah 4,0 kali; &Delta;&Delta;G = +3,44 kJ/mol). Latihan: Jika analog A3 (3-etil) memiliki K<sub>i</sub> = 80 nM, hitung rasio potensi dan &Delta;&Delta;G pada 298 K.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada analisis seri analog tunggal dan belum membahas QSAR multivariabel (Buku 30).</p>
<h4>Keterkaitan</h4><p>Membuka Buku 29 dan berlanjut ke metrik potensi pada Subbab 1B. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Metrik Potensi Biologis: IC50, EC50, Ki, dan pIC50 dalam Matriks SAR</h3></summary>
<p><strong>Catatan:</strong> Memeriksa konversi metrik potensi agar perbandingan antar-analog sah secara termodinamika.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengonversi IC<sub>50</sub> ke pIC<sub>50</sub> dan menghitung K<sub>i</sub> melalui persamaan Cheng–Prusoff.</p>
<h4>Poin bahasan</h4><ul><li>Makna EC<sub>50</sub> (agonis), IC<sub>50</sub> (inhibitor), dan K<sub>i</sub> (konstanta disosiasi).</li><li>Skala energi linier pIC<sub>50</sub> = &minus;log<sub>10</sub>(IC<sub>50</sub> [M]).</li><li>Koreksi Cheng–Prusoff untuk kondisi konsentrasi substrat berbeda.</li></ul>
<h4>Definisi &amp; notasi</h4><p>pIC<sub>50</sub> = &minus;log<sub>10</sub>(IC<sub>50</sub> [M]). Untuk inhibisi kompetitif murni: K<sub>i</sub> = IC<sub>50</sub> / (1 + [S] / K<sub>m</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Konversi seluruh IC<sub>50</sub> ke satuan molar (M) lalu hitung pIC<sub>50</sub>.</li><li>2. Hitung K<sub>i</sub> tiap analog bila rasio [S]/K<sub>m</sub> antar-uji berbeda.</li><li>3. Bandingkan nilai K<sub>i</sub> atau pK<sub>i</sub> untuk menentukan peringkat potensi sejati.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog X1 ([S] = 20 &mu;M, K<sub>m</sub> = 10 &mu;M) memberi IC<sub>50</sub> = 150 nM (pIC<sub>50</sub> = 6,82); X2 ([S] = 90 &mu;M, K<sub>m</sub> = 10 &mu;M) memberi IC<sub>50</sub> = 300 nM (pIC<sub>50</sub> = 6,52). Setelah koreksi Cheng–Prusoff: K<sub>i</sub>(X1) = 150 / (1 + 2) = 50 nM; K<sub>i</sub>(X2) = 300 / (1 + 9) = 30 nM, sehingga X2 sebenarnya lebih poten. Latihan: Hitung K<sub>i</sub> analog X3 dengan IC<sub>50</sub> = 240 nM pada [S] = 50 &mu;M dan K<sub>m</sub> = 25 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Membahas konversi metrik inhibisi kompetitif dalam SAR, bukan kinetika enzim penuh atau farmakodinamik klinis (Bidang 05).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A dan menjadi standar ukur pemetaan gugus fungsi pada Subbab 1C. Rujukan: Silverman &amp; Holladay (2014) Bab 5; Roche et al. (2020) Bab 2.</p>
</details>

<details>
<summary><h3>C. Pemetaan Gugus Fungsi Utama: Alkohol, Amina, Karboksilat, dan Amida</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peran gugus fungsi polar dalam menentukan sifat esensial atau modulator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak derivatisasi alkohol, amina, dan karboksilat terhadap interaksi target.</p>
<h4>Poin bahasan</h4><ul><li>Uji hidroksil (esterifikasi dan metilasi ke eter) untuk mendeteksi peran HBD.</li><li>Uji amina (asetilasi) untuk mendeteksi jembatan garam ionik.</li><li>Uji karboksilat (esterifikasi) untuk mendeteksi interaksi anionik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Derivatisasi diagnostik menghilangkan muatan atau HBD: R&ndash;OH &rarr; R&ndash;OCH<sub>3</sub> (menghapus HBD, menyisakan HBA); R&ndash;NH<sub>2</sub> &rarr; R&ndash;NHCOCH<sub>3</sub> (menghapus kation pada pH 7,4).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Metilasi gugus &ndash;OH menjadi &ndash;OCH<sub>3</sub>; penurunan potensi &gt;100x menandakan HBD esensial.</li><li>2. Asetilasi amina menjadi amida netral untuk menguji ketergantungan pada ikatan ionik.</li><li>3. Esterifikasi &ndash;COOH menjadi metil ester untuk menguji peran muatan negatif.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan reseptor memiliki amina primer (IC<sub>50</sub> = 25 nM, pIC<sub>50</sub> = 7,60) dan fenol. Asetilasi amina menaikkan IC<sub>50</sub> menjadi 12.500 nM (turun 500x; &Delta;pIC<sub>50</sub> = &minus;2,70), sedangkan O-metilasi fenol hanya menaikkan IC<sub>50</sub> ke 50 nM (turun 2x; &Delta;pIC<sub>50</sub> = &minus;0,30). Amina terprotonasi terbukti esensial sementara fenol hanya modulator. Latihan: Jika esterifikasi karboksilat menurunkan pIC<sub>50</sub> dari 8,10 ke 5,10, berapa kali penurunan potensinya?</p>
<h4>Batas Cakupan</h4><p>Membahas derivatisasi kualitatif gugus fungsi dalam SAR, bukan pemodelan farmakofor 3D (Buku 28).</p>
<h4>Keterkaitan</h4><p>Meneruskan metrik Subbab 1B ke klasifikasi wilayah SAR pada Subbab 1D. Rujukan: Patrick (2023) Bab 13; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>D. Identifikasi Gugus Esensial, Modulator, dan Non-Esensial (SAR Datar vs Tajam)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembedaan wilayah inti pengikat (SAR tajam) dari wilayah toleran pelarut (SAR datar).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan profil SAR tajam dari SAR datar untuk mengarahkan modifikasi ADME secara aman.</p>
<h4>Poin bahasan</h4><ul><li>Wilayah SAR tajam: perubahan kecil menggeser potensi &ge;50 kali.</li><li>Wilayah SAR datar: beragam substituen tetap dalam rentang potensi 2–3 kali.</li><li>Pemanfaatan wilayah datar untuk penempelan gugus pelarut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SAR tajam ditandai oleh rentang &Delta;pIC<sub>50</sub> &ge; 1,7 (&ge;50 kali), sedangkan SAR datar ditandai oleh rentang &Delta;pIC<sub>50</sub> &le; 0,5 (&le;3,16 kali) pada minimal 4–5 analog di posisi yang sama.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Kumpulkan data 4–5 analog per posisi substitusi (misal C-6 vs N-1).</li><li>2. Hitung rentang &Delta;pIC<sub>50</sub> = pIC<sub>50,maks</sub> &minus; pIC<sub>50,min</sub> tiap posisi.</li><li>3. Gunakan posisi dengan rentang &le;0,5 untuk optimasi kelarutan dan PK.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada seri inhibitor PDE4, variasi di C-6 memberi pIC<sub>50</sub> 5,20–7,85 (rentang 2,65, rasio 10<sup>2,65</sup> = 447 kali &rarr; SAR tajam). Variasi di N-1 memberi pIC<sub>50</sub> 7,60–7,95 (rentang 0,35, rasio 10<sup>0,35</sup> = 2,24 kali &rarr; SAR datar). Posisi N-1 aman ditempeli gugus polar. Latihan: Hitung rasio potensi maks/min untuk posisi dengan rentang &Delta;pIC<sub>50</sub> = 1,30.</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi wilayah SAR dari data analog, tanpa simulasi dinamika molekuler (Buku 30).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 1C dan mendasari alur kerja iteratif pada Subbab 1E. Rujukan: Patrick (2023) Bab 13–14; Di &amp; Kerns (2016) Bab 2.</p>
</details>

<details>
<summary><h3>E. Alur Kerja Desain–Sintesis–Uji (DMTA) Iteratif dalam Eksplorasi SAR</h3></summary>
<p><strong>Catatan:</strong> Memeriksa siklus iteratif DMTA untuk menyeimbangkan potensi (pIC50), LE, dan LLE sejak awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merencanakan gelombang sintesis berbasis efisiensi ligan (LE dan LLE) serta menerapkan kriteria henti.</p>
<h4>Poin bahasan</h4><ul><li>Gelombang 1 (pemindaian gugus), Gelombang 2 (bioisoster), Gelombang 3 (akses ADME).</li><li>Pemantauan Ligand Efficiency (LE) dan Lipophilic Ligand Efficiency (LLE).</li><li>Kriteria penghentian cabang yang hanya mengandalkan hidrofobisitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>LE = 1,37 &times; pIC<sub>50</sub> / N<sub>HA</sub> (kcal/mol/atom berat pada 298 K, N<sub>HA</sub> = jumlah atom non-hidrogen); LLE = pIC<sub>50</sub> &minus; cLogP.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung LE dan LLE penuntun awal (target kandidat: LE &ge; 0,30 dan LLE &ge; 5).</li><li>2. Rancang 5–8 analog per gelombang pada posisi paling responsif.</li><li>3. Pertahankan hanya cabang dengan &Delta;LLE &gt; 0 (potensi naik melebihi kenaikan cLogP).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun L0 (IC<sub>50</sub> = 1.000 nM, pIC<sub>50</sub> = 6,00, N<sub>HA</sub> = 22, cLogP = 2,50) memberi LE = 1,37 &times; 6,00 / 22 = 0,374 dan LLE = 3,50. Analog L1 menambah fenil (+6 atom, N<sub>HA</sub> = 28, cLogP = 4,30) dan mencapai IC<sub>50</sub> = 100 nM (pIC<sub>50</sub> = 7,00): LE = 0,343 (turun) dan LLE = 2,70 (memburuk &minus;0,80 unit, efek hidrofobik semu). Latihan: Hitung LE dan LLE analog L2 dengan N<sub>HA</sub> = 24, cLogP = 2,20, dan IC<sub>50</sub> = 50 nM (pIC<sub>50</sub> = 7,30).</p>
<h4>Batas Cakupan</h4><p>Membahas metrik efisiensi siklus SAR awal; tata kelola PCC proyek lengkap dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengawali Bab 2 tentang variasi alkil. Rujukan: Wermuth et al. (2015) Bagian III; Di &amp; Kerns (2016) Bab 4.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Variasi Alkil, Homologasi, dan Percabangan Rantai</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas eksplorasi substituen alkil alifatik melalui pemanjangan rantai metilen, efek paritas, percabangan, dan batas hidrofobik.</p>
<details>
<summary><h3>A. Homologasi Seri n-Alkil (Metil hingga Oktil) dan Kurva Aktivitas Berbentuk Lonceng</h3></summary>
<p><strong>Catatan:</strong> Memeriksa respons aktivitas biologis saat rantai alkil linear diperpanjang bertahap satu gugus metilen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menafsirkan kurva parabolik seri homolog n-alkil dan menentukan panjang rantai optimal.</p>
<h4>Poin bahasan</h4><ul><li>Penambahan bertahap C<sub>1</sub> hingga C<sub>8</sub> pada posisi ujung rantai.</li><li>Fase kenaikan potensi van der Waals vs fase penurunan sterik/kelarutan.</li><li>Kontribusi energi bebas ~3,0 kJ/mol per gugus &ndash;CH<sub>2</sub>&ndash;.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap gugus &ndash;CH<sub>2</sub>&ndash; yang mengisi kantong hidrofobik menyumbang &Delta;&Delta;G &asymp; &minus;2,9 hingga &minus;3,5 kJ/mol dan menaikkan cLogP sekitar +0,50 hingga +0,54 unit.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sintesis seri homolog R = &ndash;H hingga &ndash;C<sub>6</sub>H<sub>13</sub> dan plot pIC<sub>50</sub> terhadap n.</li><li>2. Hitung &Delta;pIC<sub>50</sub> per langkah &Delta;n = 1 (fase pengisian ideal +0,45 hingga +0,65).</li><li>3. Tetapkan panjang optimal tepat sebelum pIC<sub>50</sub> mendatar atau berbalik turun.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Seri antagonis R = &ndash;(CH<sub>2</sub>)<sub>n</sub>H: n=1 (IC<sub>50</sub> = 1.200 nM, pIC<sub>50</sub> = 5,92); n=2 (320 nM, 6,49); n=3 (90 nM, 7,05); n=4 (85 nM, 7,07); n=5 (450 nM, 6,35). Kenaikan n=1 ke n=3 adalah +1,13 (+0,565/karbon), n=4 datar (+0,02), dan n=5 anjlok (&minus;0,72). Panjang optimal adalah n=3 (propil). Latihan: Hitung rata-rata &Delta;&Delta;G per &ndash;CH<sub>2</sub>&ndash; dari n=1 ke n=3 pada 298 K (5,71 &times; &Delta;pIC<sub>50</sub>).</p>
<h4>Batas Cakupan</h4><p>Membahas homologasi alkil kualitatif; regresi kuadratik Hansch (LogP<sup>2</sup>) dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melanjutkan matriks Bab 1 dan mendasari efek paritas pada Subbab 2B. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Efek Paritas (Ganjil–Genap) pada Rantai Alkil dan Kelarutan Padatan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa osilasi titik leleh, kelarutan, dan aktivitas antara rantai alkil berjumlah karbon ganjil dan genap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan artefak kelarutan pengepakan kristal dari efek orientasi vektor ikatan ujung pada target.</p>
<h4>Poin bahasan</h4><ul><li>Geometri zig-zag sp<sup>3</sup> (~109,5&deg;) yang mengarahkan gugus metil ujung berbeda pada rantai ganjil vs genap.</li><li>Pengaruh simetri kristal terhadap titik leleh (T<sub>m</sub>) dan kelarutan air (S).</li><li>Pemisahan artefak kelarutan dari afinitas reseptor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Persamaan kelarutan umum Yalkowsky menyatakan log S = 0,5 &minus; 0,01(T<sub>m</sub> &minus; 25) &minus; LogP, dengan T<sub>m</sub> titik leleh dalam &deg;C.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Catat T<sub>m</sub> dan kelarutan S tiap anggota seri homolog ganjil dan genap.</li><li>2. Hitung penalti kristal 0,01 &times; &Delta;T<sub>m</sub> bila terjadi osilasi aktivitas.</li><li>3. Ulangi uji potensi di bawah batas kelarutan untuk memverifikasi afinitas intrinsik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog C<sub>4</sub> (genap: T<sub>m</sub> = 145 &deg;C, LogP = 3,1) memberi log S = 0,5 &minus; 0,01(120) &minus; 3,1 = &minus;3,80 (158 &mu;M). Analog C<sub>5</sub> (ganjil: T<sub>m</sub> = 115 &deg;C, LogP = 3,6) memberi log S = 0,5 &minus; 0,01(90) &minus; 3,6 = &minus;4,00 (100 &mu;M); turunnya T<sub>m</sub> sebesar 30 &deg;C menahan penurunan kelarutan. Latihan: Hitung selisih log S jika T<sub>m</sub> naik dari 110 &deg;C ke 160 &deg;C pada LogP tetap 3,0.</p>
<h4>Batas Cakupan</h4><p>Membahas efek paritas dalam SAR homolog, tanpa membahas kristalografi sinar-X padatan.</p>
<h4>Keterkaitan</h4><p>Memperdalam Subbab 2A dan mengantarkan ke percabangan rantai pada Subbab 2C. Rujukan: Wermuth et al. (2015) Bagian III; Di &amp; Kerns (2016) Bab 7.</p>
</details>

<details>
<summary><h3>C. Percabangan Rantai Alkil: Metil, Isopropil, tert-Butil, dan Efek Sterik Lokal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengaruh penggantian rantai lurus dengan cabang alkil terhadap konformasi, volume, dan pengisian sub-kantong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang seri cabang (n-butil, isobutil, sec-butil, tert-butil) untuk memetakan lebar kantong target.</p>
<h4>Poin bahasan</h4><ul><li>Perbandingan isomer konstitusional butil dan propil.</li><li>Pemanfaatan gugus tert-butil sebagai pengisi rongga bulat dan perisai metabolik.</li><li>Penurunan ringan cLogP (~0,20–0,30 unit) akibat percabangan dibanding rantai lurus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gugus tert-butil (&ndash;C(CH<sub>3</sub>)<sub>3</sub>) memiliki luas permukaan lebih kompak daripada n-butil sehingga cLogP lebih rendah ~0,25 unit, tetapi jari-jari steriknya jauh lebih lebar (~3,1 &Aring; vs ~2,0 &Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Bandingkan n-propil vs isopropil untuk menguji lebar kantong dekat titik taut.</li><li>2. Uji seri butil lengkap bila potensi naik pada etil/propil.</li><li>3. Simpulkan bentuk kantong (bulat jika tert-butil unggul; terowongan sempit jika hanya n-butil aktif).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor protease memiliki K<sub>i</sub> = 120 nM dengan n-butil (pK<sub>i</sub> = 6,92, cLogP = 3,80, LLE = 3,12) dan K<sub>i</sub> = 6 nM dengan tert-butil (pK<sub>i</sub> = 8,22, cLogP = 3,55, LLE = 4,67). Afinitas naik 20 kali sementara cLogP turun 0,25 unit (LLE naik +1,55). Latihan: Jika analog isobutil memberi K<sub>i</sub> = 40 nM dan cLogP = 3,65, hitung pK<sub>i</sub> dan LLE-nya.</p>
<h4>Batas Cakupan</h4><p>Membahas percabangan alkil sebagai pemetaan kantong SAR, bukan sintesis asimetris gugus cabang.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 2A–2B dan berlanjut ke energi pengisian kantong pada Subbab 2D. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>D. Pengisian Kantong Hidrofobik dan Pengusiran Molekul Air Berenergi Tinggi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme termodinamika pengisian kantong hidrofobik dan batas okupansi volume ideal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rasio pengisian rongga (packing coefficient) dan mengenali pengusiran air terperangkap.</p>
<h4>Poin bahasan</h4><ul><li>Aturan okupansi volume Mecozzi–Rebek (koefisien pengisian PC ~0,55).</li><li>Pelepasan molekul air berenergi tinggi (unhappy water) yang mendongkrak afinitas.</li><li>Ketergantungan jarak pendek interaksi dispersi van der Waals.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien pengisian rongga PC = V<sub>tamu</sub> / V<sub>rongga</sub> memiliki nilai optimum alami sekitar 0,55 &plusmn; 0,09. Volume gugus: V<sub>metil</sub> &asymp; 21 &Aring;<sup>3</sup>, V<sub>etil</sub> &asymp; 38 &Aring;<sup>3</sup>, V<sub>isopropil</sub> &asymp; 55 &Aring;<sup>3</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Estimasi volume fragmen inti dan volume rongga target.</li><li>2. Pilih substituen alkil yang membawa PC total mendekati 0,55 (hindari PC &gt; 0,70).</li><li>3. Lonjakan potensi &gt;15x dari satu metil menandakan pengusiran molekul air terperangkap.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Rongga target V<sub>rongga</sub> = 110 &Aring;<sup>3</sup> diisi fragmen inti 40 &Aring;<sup>3</sup> (PC = 0,36). Penambahan metil (+21 &Aring;<sup>3</sup> &rarr; 61 &Aring;<sup>3</sup>) memberi PC = 61 / 110 = 0,554 (tepat optimum!), sedangkan etil (+38 &Aring;<sup>3</sup> &rarr; 78 &Aring;<sup>3</sup>) memberi PC = 0,71 dan isopropil (+55 &Aring;<sup>3</sup>) memberi PC = 0,86 (benturan). Latihan: Untuk rongga 140 &Aring;<sup>3</sup> dengan inti 42 &Aring;<sup>3</sup>, pilih substituen (metil 21, etil 38, atau propil 55 &Aring;<sup>3</sup>) yang paling mendekati PC = 0,55.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip volume pengisian dalam SAR eksperimental, tanpa simulasi WaterMap/MD (Buku 30).</p>
<h4>Keterkaitan</h4><p>Menjelaskan termodinamika Subbab 2C dan menuju batas panjang rantai pada Subbab 2E. Rujukan: Patrick (2023) Bab 13; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>E. Batas Toleransi Panjang Rantai Alkil: Efek Hidrofobik Non-Spesifik dan Toksisitas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa risiko rantai alkil panjang terhadap selektivitas, ikatan protein plasma (PPB), dan disrupsi membran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi serum shift dan indeks selektivitas (SI) untuk menghentikan pemanjangan rantai berlebih.</p>
<h4>Poin bahasan</h4><ul><li>Hilangnya selektivitas saat cLogP &gt; 4,5 akibat ikatan non-spesifik.</li><li>Lonjakan PPB dan hemolisis oleh rantai amfifilik (&ge;C<sub>8</sub>).</li><li>Penggantian rantai panjang dengan sikloalkil kompak atau rantai beroksigen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Serum shift = IC<sub>50,+serum</sub> / IC<sub>50,buffer</sub>; indeks selektivitas SI = CC<sub>50,sel sehat</sub> / IC<sub>50,target</sub> (syarat aman SI &ge; 100).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ukur serum shift (dengan 10% albumin) dan SI untuk analog C<sub>4</sub> ke atas.</li><li>2. Batalkan pemanjangan rantai jika serum shift &gt; 10 kali atau SI &lt; 100.</li><li>3. Ganti rantai panjang dengan siklobutilmetil atau metoksietil.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog heptil (C<sub>7</sub>) memberi IC<sub>50</sub> = 15 nM di buffer, tetapi IC<sub>50,+serum</sub> = 450 nM (serum shift = 30x) dan CC<sub>50</sub> = 600 nM (SI = 40, gagal). Analog siklobutilmetil memberi IC<sub>50</sub> = 25 nM, IC<sub>50,+serum</sub> = 50 nM (shift = 2x), dan CC<sub>50</sub> = 12.500 nM (SI = 500, lolos). Latihan: Hitung serum shift dan SI untuk analog oktil dengan IC<sub>50</sub> = 10 nM, IC<sub>50,+serum</sub> = 800 nM, dan CC<sub>50</sub> = 250 nM.</p>
<h4>Batas Cakupan</h4><p>Membahas batas SAR alkil terkait PPB dan membran, bukan toksikologi in vivo lengkap.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 dan membuka Bab 3 tentang modifikasi cincin. Rujukan: Di &amp; Kerns (2016) Bab 4 &amp; Bab 12; Patrick (2023) Bab 14.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Modifikasi Cincin Aromatik dan Heterosiklik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas manipulasi sistem cincin melalui ekspansi, kontraksi, fusi, variasi heteroatom, pembukaan cincin, dan efek orto.</p>
<details>
<summary><h3>A. Ekspansi dan Kontraksi Cincin (Siklopentil, Sikloheksil, Sikloheptil)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dampak perubahan ukuran cincin jenuh (C3–C7) terhadap sudut keluar ikatan dan pengisian kantong.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan potensi dan LLE ketika cincin diperbesar atau diperkecil.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan geometri amplop (C<sub>5</sub>), kursi (C<sub>6</sub>), dan cincin tegang (C<sub>3</sub>/C<sub>4</sub>).</li><li>Pengurangan lipofilisitas melalui kontraksi cincin.</li><li>Pemanfaatan C<sub>3</sub>/C<sub>4</sub> untuk menghemat ruang dan meningkatkan stabilitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Transisi siklopentil ke sikloheksil menambah +17 &Aring;<sup>3</sup> volume dan +0,45 cLogP; kontraksi C<sub>6</sub> &rarr; C<sub>5</sub> &rarr; C<sub>4</sub> menurunkan cLogP bertahap ~0,45 unit per karbon.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji seri ukuran cincin C<sub>3</sub>–C<sub>7</sub> pada posisi substituen alifatik aktif.</li><li>2. Hitung LLE tiap ukuran cincin untuk memisahkan kecocokan bentuk dari hidrofobisitas.</li><li>3. Pilih ukuran cincin terkecil yang menjaga afinitas puncak.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor BACE1 memberi: sikloheksil (IC<sub>50</sub> = 40 nM, pIC<sub>50</sub> = 7,40, cLogP = 3,40, LLE = 4,00); siklopentil (25 nM, pIC<sub>50</sub> = 7,60, cLogP = 2,95, LLE = 4,65); siklobutil (50 nM, pIC<sub>50</sub> = 7,30, cLogP = 2,50, LLE = 4,80). Kontraksi ke siklopentil/siklobutil menaikkan LLE hingga +0,80 unit. Latihan: Hitung pIC<sub>50</sub> dan LLE analog sikloheptil dengan IC<sub>50</sub> = 200 nM dan cLogP = 3,85.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada ukuran cincin alisiklik; variasi heteroatom cincin dibahas pada Subbab 3C.</p>
<h4>Keterkaitan</h4><p>Meneruskan eksplorasi ruang Bab 2 ke sistem siklik dan menuju fusi cincin di Subbab 3B. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Fusi Cincin (Benzena ke Naftalena, Indol, Kuinolin) dan Efek Planaritas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan cincin menjadi sistem bisiklik serta dampaknya terhadap interaksi pi dan kelarutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang fusi cincin sambil mengendalikan fraksi karbon sp<sup>3</sup> (Fsp<sup>3</sup>) agar kelarutan tidak anjlok.</p>
<h4>Poin bahasan</h4><ul><li>Perluasan kontak &pi;&ndash;&pi; melalui fusi cincin aromatik kedua.</li><li>Korelasi Fsp<sup>3</sup> dengan kelarutan dan kesuksesan klinis.</li><li>Penggunaan fusi heteroaromatik atau jenuh sebagian (tetralin/tetrahidrokuinolin).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fsp<sup>3</sup> = N<sub>C(sp3)</sub> / N<sub>C,total</sub>. Fusi satu cincin benzena menambah 4 karbon sp<sup>2</sup> (+1,25 cLogP) dan menurunkan Fsp<sup>3</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Evaluasi apakah fusi bisiklik memperkuat kontak &pi;&ndash;&pi; di target.</li><li>2. Hitung Fsp<sup>3</sup> sebelum dan sesudah fusi (target &ge; 0,25–0,42).</li><li>3. Jika kelarutan turun drastis, sisipkan atom N (kuinolin) atau jenuhkan satu cincin.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog fenil (4 sp<sup>3</sup> dari 12 karbon, Fsp<sup>3</sup> = 0,333) memiliki K<sub>i</sub> = 300 nM dan S = 450 &mu;M. Fusi ke 2-naftil (4/16, Fsp<sup>3</sup> = 0,250) menurunkan K<sub>i</sub> ke 25 nM tetapi S jatuh ke 18 &mu;M. Penggantian cincin kedua menjadi tetrahidrokuinolin (8/16, Fsp<sup>3</sup> = 0,500) menjaga K<sub>i</sub> = 35 nM dengan S pulih ke 280 &mu;M. Latihan: Hitung Fsp<sup>3</sup> molekul 18 karbon (6 sp<sup>3</sup>) setelah fusi satu benzena (+4 karbon sp<sup>2</sup>).</p>
<h4>Batas Cakupan</h4><p>Membahas efek fusi cincin terhadap SAR dan kelarutan; gugus pelarut dibahas pada Bab 11.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 3A dan menuju variasi heteroatom pada Subbab 3C. Rujukan: Patrick (2023) Bab 13; Di &amp; Kerns (2016) Bab 7.</p>
</details>

<details>
<summary><h3>C. Variasi Heteroatom dalam Cincin Aromatik (Nitrogen Walk &amp; Penggantian O/S)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa teknik pemindaian atom nitrogen pada cincin fenil untuk menambah akseptor H dan menurunkan LogP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan <em>nitrogen walk</em> (fenil &rarr; 2-, 3-, 4-piridil) untuk meningkatkan LLE tanpa menambah atom berat.</p>
<h4>Poin bahasan</h4><ul><li>Pemindaian posisi nitrogen (2-, 3-, 4-piridil) pada cincin fenil.</li><li>Penurunan cLogP (~1,0–1,3 unit) dan penambahan TPSA (+12,89 &Aring;<sup>2</sup>) per atom N.</li><li>Penggunaan pirimidina untuk menurunkan kebasaan dan mencegah inhibisi CYP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Substitusi &ndash;CH= &rarr; &ndash;N= mempertahankan N<sub>HA</sub> tetap, menambah TPSA +12,89 &Aring;<sup>2</sup>, dan menurunkan cLogP sekitar 1,0–1,3 unit.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sintesis seluruh isomer posisi piridil (2-, 3-, 4-piridil) pada cincin fenil target.</li><li>2. Identifikasi isomer yang membentuk ikatan hidrogen baru atau menaikkan LLE.</li><li>3. Tambahkan N kedua (pirimidina) bila pKa piridil memicu inhibisi CYP450.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor dengan cincin fenil memberi IC<sub>50</sub> = 80 nM (pIC<sub>50</sub> = 7,10, cLogP = 3,90, LLE = 3,20). Pada <em>nitrogen walk</em>: 2-piridil (240 nM, cLogP = 2,75, LLE = 3,87); 3-piridil (12 nM, pIC<sub>50</sub> = 7,92, cLogP = 2,65, LLE = 5,27); 4-piridil (95 nM, cLogP = 2,65, LLE = 4,37). Isomer 3-piridil menguat 6,67x dengan lompatan LLE +2,07. Latihan: Jika pirimidina (cLogP = 1,70) memberi IC<sub>50</sub> = 20 nM, hitung pIC<sub>50</sub> dan LLE-nya.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada variasi heteroatom cincin dalam SAR; detail mitigasi CYP dibahas di Bab 14.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 3B dan menuju pembukaan cincin pada Subbab 3D. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>D. Pemutusan Ikatan dan Pembukaan Cincin (Ring Opening) untuk Fleksibilitas Terkendali</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemutusan ikatan cincin pada sistem kaku guna membebaskan sudut dihedral yang tertekan atau mengatasi resistensi mutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan kapan pembukaan cincin lebih menguntungkan daripada penguncian kaku.</p>
<h4>Poin bahasan</h4><ul><li>Pembebasan tegangan konformasi melalui pemutusan satu ikatan cincin.</li><li>Kompromi kenaikan N<sub>rot</sub> (+1 hingga +2) terhadap adaptasi kantong mutan.</li><li>Penyederhanaan rute sintesis dari sistem polisiklik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembukaan satu ikatan cincin menambah 1–2 ikatan rotasi (N<sub>rot</sub>), menurunkan MW sebesar 2 Da (jika dijenuhkan), dan memungkinkan penyesuaian konformasi adaptif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi sistem polisiklik kaku yang sensitif terhadap mutasi target atau sulit disintesis.</li><li>2. Putus satu ikatan penghubung non-farmakofor secara konseptual dan bandingkan jarak gugus kunci.</li><li>3. Uji analog terbuka pada enzim wild-type dan mutan resisten.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun bisiklik kaku (N<sub>rot</sub> = 3) memberi IC<sub>50</sub> = 180 nM (wild-type) namun 4.500 nM pada mutan (rasio resistensi 25x). Pembukaan satu jembatan etilen (N<sub>rot</sub> = 5) memberi IC<sub>50</sub> = 90 nM (wild-type) dan 180 nM pada mutan (rasio 2x, 25x lebih kuat di mutan!). Latihan: Hitung &Delta;pIC<sub>50</sub> pada mutan antara analog tertutup dan terbuka.</p>
<h4>Batas Cakupan</h4><p>Membahas pembukaan cincin dalam SAR; strategi kebalikannya (siklisasi) dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 3A–3C dan mengarah ke efek orto pada Subbab 3E. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>E. Efek Substituen Orto pada Cincin Biaril dan Pemelintiran Sudut Dihedral</h3></summary>
<p><strong>Catatan:</strong> Memeriksa peran gugus kecil di posisi orto biaril untuk memutar bidang cincin dari planar ke ortogonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan efek orto untuk memelintir sudut dihedral guna menaikkan potensi sekaligus kelarutan.</p>
<h4>Poin bahasan</h4><ul><li>Pemelintiran dihedral biaril dari ~35&deg; menjadi ~65&deg;–85&deg; oleh substituen orto.</li><li>Penurunan titik leleh T<sub>m</sub> dan energi kisi kristal akibat gangguan planaritas.</li><li>Pengurangan ikatan non-spesifik terhadap DNA atau CYP1A2.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penambahan gugus orto-CH<sub>3</sub> pada biaril sering menurunkan T<sub>m</sub> sebesar 30–70 &deg;C meskipun cLogP naik +0,45 unit, menghasilkan kenaikan bersih log S sesuai persamaan Yalkowsky.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi motif biaril ber-T<sub>m</sub> tinggi (&gt;200 &deg;C) dan kelarutan rendah (&lt;10 &mu;M).</li><li>2. Pasang substituen kecil (F, Cl, atau CH<sub>3</sub>) pada posisi orto terhadap poros biaril.</li><li>3. Ukur T<sub>m</sub>, kelarutan, dan potensi; pilih analog yang membaik di keduanya.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Biaril polos memiliki sudut dihedral 35&deg;, T<sub>m</sub> = 215 &deg;C, S = 5 &mu;M (cLogP = 3,60), dan IC<sub>50</sub> = 160 nM. Penambahan 2-metil memelintir dihedral menjadi 72&deg;, menaikkan cLogP ke 4,05 (+0,45), namun menurunkan T<sub>m</sub> ke 145 &deg;C (&Delta;T<sub>m</sub> = &minus;70 &deg;C). Efek Yalkowsky bersih: +0,70 &minus; 0,45 = +0,25 log S (prediksi Yalkowsky ~8,9 &mu;M; kelarutan terukur naik ke 11 &mu;M) dan IC<sub>50</sub> membaik ke 20 nM (8x lebih poten). Latihan: Hitung &Delta;log S jika T<sub>m</sub> turun dari 230 &deg;C ke 150 &deg;C dengan kenaikan cLogP +0,30.</p>
<h4>Batas Cakupan</h4><p>Membahas efek orto dalam SAR; kiralitas aksial atropisomerisme dibahas pada Bab 5.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka Bab 4 tentang efek elektronik substituen. Rujukan: Di &amp; Kerns (2016) Bab 7; Wermuth et al. (2015) Bagian IV.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Efek Elektronik Substituen pada Seri Analog</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh sifat penarik elektron (EWG) dan pendonor elektron (EDG) terhadap kerapatan elektron cincin, pKa, ikatan hidrogen, dan stabilitas oksidasi.</p>
<details>
<summary><h3>A. Efek Induktif (&minus;I / +I) dan Efek Resonansi (&minus;M / +M) pada Cincin Aromatik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemisahan pengaruh elektronik lewat ikatan sigma dan sistem pi terkonjugasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi kerapatan elektron posisi meta vs para berdasarkan kombinasi efek induktif dan resonansi.</p>
<h4>Poin bahasan</h4><ul><li>EWG kuat (&ndash;NO<sub>2</sub>, &ndash;CN, &ndash;CF<sub>3</sub>) vs EDG kuat (&ndash;NR<sub>2</sub>, &ndash;OH, &ndash;OCH<sub>3</sub>).</li><li>Perilaku ganda &ndash;OCH<sub>3</sub> (&minus;I tetapi +M kuat) dan halogen (&minus;I dominan, +M lemah).</li><li>Uji diagnostik 3-OCH<sub>3</sub> vs 4-OCH<sub>3</sub> pada interaksi pi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada posisi meta, efek induktif (&minus;I/+I) mendominasi; pada posisi para, efek resonansi (+M/&minus;M) bergabung dengan induktif sehingga 4-OCH<sub>3</sub> kaya elektron sedangkan 3-OCH<sub>3</sub> sedikit miskin elektron.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Bandingkan posisi meta vs para relatif terhadap pusat interaksi &pi;.</li><li>2. Uji pasangan 3-OCH<sub>3</sub>, 4-OCH<sub>3</sub>, dan 4-CN sebagai probe elektronik.</li><li>3. Tentukan apakah cincin ligan bertindak sebagai donor atau akseptor &pi; di kantong target.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan yang berinteraksi &pi;&ndash;&pi; dengan residu Trp menunjukkan K<sub>i</sub> = 400 nM (polos), 600 nM (4-OCH<sub>3</sub>, melemah), 100 nM (3-OCH<sub>3</sub>, menguat 4x), dan 35 nM (4-CN, menguat 11,4x). Cincin ligan terbukti bertindak sebagai akseptor &pi; miskin elektron. Latihan: Prediksikan apakah analog 4-N(CH<sub>3</sub>)<sub>2</sub> lebih kuat atau lebih lemah dibanding 4-CN pada ligan ini.</p>
<h4>Batas Cakupan</h4><p>Membahas efek elektronik kualitatif; regresi QSAR multivariabel dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 3 dan mendasari analisis sigma Hammett pada Subbab 4B. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Penerapan Parameter Sigma Hammett (&sigma;<sub>m</sub> dan &sigma;<sub>p</sub>) dalam Diagnosis SAR</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemakaian konstanta Hammett untuk memisahkan kontribusi elektronik dari ikatan hidrogen spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung kemiringan elektronik kualitatif (&rho;) dari &sigma; Hammett dan mendeteksi penyimpangan spesifik.</p>
<h4>Poin bahasan</h4><ul><li>Skala Hammett: &ndash;NMe<sub>2</sub> (&minus;0,83), &ndash;OMe (&sigma;<sub>p</sub> = &minus;0,27; &sigma;<sub>m</sub> = +0,12), &ndash;Cl (+0,23), &ndash;CF<sub>3</sub> (+0,54), &ndash;CN (+0,66).</li><li>Penafsiran tanda &rho; positif (EWG disukai) vs &rho; negatif (EDG disukai).</li><li>Deteksi interaksi ikatan hidrogen ekstra dari titik yang menyimpang jauh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Secara kualitatif: pIC<sub>50</sub> = &rho;&sigma; + c. Nilai &rho; = &Delta;pIC<sub>50</sub> / &Delta;&sigma; mengukur sensitivitas potensi terhadap densitas elektron.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji 4–5 substituen para yang mencakup rentang &sigma;<sub>p</sub> dari &minus;0,27 hingga +0,66.</li><li>2. Hitung kemiringan &rho; dari substituen non-ikatan H (OMe, H, Cl, CF<sub>3</sub>).</li><li>3. Jika gugus seperti &ndash;CN menyimpang &gt;0,8 unit di atas garis tren, ada ikatan H langsung.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Data seri para: 4-OCH<sub>3</sub> (&sigma;<sub>p</sub> = &minus;0,27, pIC<sub>50</sub> = 5,80), 4-H (0,00, 6,15), 4-Cl (+0,23, 6,45), 4-CF<sub>3</sub> (+0,54, 6,85). Dari OMe ke CF<sub>3</sub>: &rho; = (6,85 &minus; 5,80) / (0,54 &minus; (&minus;0,27)) = 1,05 / 0,81 = +1,30. Prediksi 4-CN (&sigma;<sub>p</sub> = +0,66) adalah 6,15 + 1,30(0,66) = 7,01; eksperimen 8,20 menunjukkan kontribusi ekstra +1,19 unit (15x) dari ikatan H nitril. Latihan: Dengan &rho; = +1,30 dan intersep 6,15, hitung prediksi pIC<sub>50</sub> untuk 4-CH<sub>3</sub> (&sigma;<sub>p</sub> = &minus;0,17).</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis 1-variabel Hammett dalam SAR, bukan pemodelan QSAR penuh (Buku 30).</p>
<h4>Keterkaitan</h4><p>Mengkuantifikasi Subbab 4A dan mengantar ke modulasi pKa pada Subbab 4C. Rujukan: Patrick (2023) Bab 18; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>C. Modulasi pKa Gugus Amina dan Asam Karboksilat melalui Efek Elektronik Jarak Dekat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pergeseran pKa amina dan fraksi terionisasi pada pH 7,4 akibat substituen penarik elektron posisi beta atau gamma.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi netral dan kationik dengan persamaan Henderson–Hasselbalch dan menurunkan pKa amina berlebih.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan pKa amina oleh &beta;-fluorin (&minus;1,7 hingga &minus;2,0 unit) dan &beta;-oksigen (&minus;1,0 hingga &minus;1,5 unit).</li><li>Risiko pKa basa &gt;9,5 terhadap permeabilitas pasif dan kanal hERG.</li><li>Penyesuaian pKa ke zona aman (7,0–8,5) tanpa memutus ikatan ionik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk basa B: f<sub>BH+</sub> = 1 / (1 + 10<sup>pH &minus; pKa</sup>) dan f<sub>netral</sub> = 1 &minus; f<sub>BH+</sub>. Untuk asam HA: f<sub>A&minus;</sub> = 1 / (1 + 10<sup>pKa &minus; pH</sup>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung f<sub>netral</sub> amina awal pada pH 7,4.</li><li>2. Sisipkan atom F atau CF<sub>3</sub> pada posisi &beta; terhadap N bila pKa &gt; 9,0.</li><li>3. Verifikasi bahwa f<sub>BH+</sub> di pH 7,4 masih cukup untuk menjaga potensi target.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Amina tersier awal memiliki pKa = 9,8; pada pH 7,4: f<sub>BH+</sub> = 1 / (1 + 10<sup>&minus;2,4</sup>) = 99,60% dan f<sub>netral</sub> hanya 0,40%. Penyisipan satu &beta;-fluoro menurunkan pKa ke 7,9: f<sub>BH+</sub> = 1 / (1 + 10<sup>&minus;0,5</sup>) = 75,98% dan f<sub>netral</sub> melonjak ke 24,02% (naik 60 kali lipat untuk menembus membran!). Latihan: Hitung f<sub>BH+</sub> dan f<sub>netral</sub> pada pH 7,4 jika dua &beta;-fluoro menurunkan pKa menjadi 6,4.</p>
<h4>Batas Cakupan</h4><p>Membahas modulasi pKa lokal dalam SAR; korelasi pKa dengan hERG dibahas lanjut di Bab 14.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab 4A–4B ke sifat asam-basa dan menuju kekuatan ikatan hidrogen pada Subbab 4D. Rujukan: Di &amp; Kerns (2016) Bab 5; Roche et al. (2020) Bab 2.</p>
</details>

<details>
<summary><h3>D. Pengaruh Efek Elektronik dan Momen Dipol terhadap Kekuatan Ikatan Hidrogen</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dampak substituen terhadap kapasitas akseptor (pKBHX) dan donor ikatan hidrogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih EWG untuk memperkuat HBD dan EDG untuk memperkuat HBA secara tepat.</p>
<h4>Poin bahasan</h4><ul><li>Skala pK<sub>BHX</sub> kekuatan akseptor ikatan hidrogen.</li><li>Aturan berlawanan: EWG memperkuat HBD, sedangkan EDG memperkuat HBA.</li><li>Kompromi antara kekuatan ikatan hidrogen dan energi desolvasi air.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kekuatan akseptor HBA sejalan dengan pK<sub>BHX</sub> (~5–6 kJ/mol per unit di pelarut apolar): 4-NMe<sub>2</sub>-piridina (pK<sub>BHX</sub> = 2,80) &gt; piridina (1,86) &gt; 4-CN-piridina (1,10).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tentukan peran gugus target sebagai HBA atau HBD pada kompleks reseptor.</li><li>2. Pasang EDG di posisi para/orto tak terhalang jika gugus adalah HBA; pasang EWG jika gugus adalah HBD.</li><li>3. Pastikan pKa HBD tidak turun terlalu rendah hingga terdeprotonasi di pH 7,4.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor kinase mengikat engsel Met-NH via N piridina sebagai HBA: piridina polos (pK<sub>BHX</sub> = 1,86, IC<sub>50</sub> = 120 nM) menguat menjadi 65 nM dengan 4-metil (pK<sub>BHX</sub> = 2,03) dan 18 nM dengan 4-NMe<sub>2</sub> (pK<sub>BHX</sub> = 2,80; naik 6,7x), sedangkan 4-CN (pK<sub>BHX</sub> = 1,10) melemah ke 780 nM. Latihan: Untuk fenol yang bertindak sebagai HBD, tentukan apakah 4-fluorofenol atau 4-metilfenol membentuk ikatan H lebih kuat.</p>
<h4>Batas Cakupan</h4><p>Membahas modulasi ikatan H berbasis substituen dalam SAR, tanpa perhitungan mekanika kuantum orbital (Buku 30).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 4C dan menuju stabilisasi oksidasi cincin pada Subbab 4E. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>E. Stabilisasi Cincin Aromatik terhadap Oksidasi Kimia dan Fotolisis melalui EWG</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penurunan laju oksidasi cincin kaya elektron melalui penyisipan substituen penarik elektron.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menekan kerentanan oksidasi CYP450 dengan menurunkan energi HOMO cincin aromatik.</p>
<h4>Poin bahasan</h4><ul><li>Kerentanan oksidasi pada anisol, fenol, anilina, dan furan.</li><li>Penurunan energi HOMO cincin oleh &ndash;F, &ndash;Cl, &ndash;CF<sub>3</sub>, atau N-cincin.</li><li>Pemantauan perubahan CL<sub>int</sub> mikrosomal dan t<sub>1/2</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan energi HOMO oleh substituen EWG memperlambat serangan oksidasi elektrofilik CYP450, sering menurunkan CL<sub>int</sub> mikrosom hati dari &gt;100 menjadi &lt;20 &mu;L/menit/mg.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi cincin kaya elektron yang menyumbang CL<sub>int</sub> tinggi (&gt;50 &mu;L/menit/mg).</li><li>2. Pasang EWG (F, Cl, CF<sub>3</sub>) di posisi para/orto atau ganti cincin menjadi pirimidina.</li><li>3. Verifikasi penurunan CL<sub>int</sub> minimal 3x dengan LLE terjaga.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog anisol (IC<sub>50</sub> = 20 nM) memiliki HLM CL<sub>int</sub> = 140 &mu;L/menit/mg (t<sub>1/2</sub> = 9 menit). Penambahan 4-F menurunkan CL<sub>int</sub> ke 35 &mu;L/menit/mg (t<sub>1/2</sub> = 36 menit, 4x lebih stabil; IC<sub>50</sub> = 24 nM), dan penggantian cincin ke pirimidina metoksi menurunkan CL<sub>int</sub> ke 12 &mu;L/menit/mg (t<sub>1/2</sub> = 105 menit, IC<sub>50</sub> = 28 nM). Latihan: Hitung persentase penurunan CL<sub>int</sub> dari 140 menjadi 12 &mu;L/menit/mg.</p>
<h4>Batas Cakupan</h4><p>Membahas prinsip elektronik penekanan oksidasi dalam SAR; mekanisme metabolisme Fase I/II lengkap masuk ke Buku 32.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka Bab 5 tentang efek sterik dan atropisomerisme. Rujukan: Silverman &amp; Holladay (2014) Bab 8; Di &amp; Kerns (2016) Bab 11.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Efek Sterik, Halangan Konformasi, dan Atropisomerisme</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas volume ruang substituen (Taft Es), perisai sterik pelindung gugus labil, serta kiralitas aksial atropisomer dalam SAR.</p>
<details>
<summary><h3>A. Parameter Sterik Taft (E<sub>s</sub>) dan Pemetaan Hambatan Ruang Lokal</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemakaian konstanta Taft Es untuk memetakan dinding sterik pada sisi aktif target.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan skala Taft E<sub>s</sub> dalam menguji batas toleransi ukuran substituen.</p>
<h4>Poin bahasan</h4><ul><li>Skala Taft E<sub>s</sub>: &ndash;H (+1,24), &ndash;F (+0,78), &ndash;CH<sub>3</sub> (0,00), &ndash;C<sub>2</sub>H<sub>5</sub> (&minus;0,07), &ndash;iPr (&minus;0,47), &ndash;tBu (&minus;1,54).</li><li>Perbedaan dimensi panjang vs lebar (Sterimol L, B<sub>1</sub>, B<sub>5</sub>).</li><li>Deteksi dinding sterik kaku pada reseptor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Parameter sterik Taft E<sub>s</sub> = log(k<sub>R</sub> / k<sub>CH3</sub>)<sub>asam</sub>; nilai semakin negatif menandakan halangan sterik semakin besar di dekat ikatan taut.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji seri non-polar bertingkat: &ndash;H, &ndash;CH<sub>3</sub>, &ndash;C<sub>2</sub>H<sub>5</sub>, &ndash;iPr, &ndash;tBu.</li><li>2. Plot pIC<sub>50</sub> terhadap E<sub>s</sub> untuk mendeteksi penurunan tajam akibat benturan.</li><li>3. Gunakan parameter L dan B<sub>1</sub> bila gugus memanjang berperilaku berbeda dari gugus bulat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Seri analog memberi: &ndash;H (E<sub>s</sub> = +1,24, IC<sub>50</sub> = 150 nM), &ndash;CH<sub>3</sub> (0,00, 45 nM), &ndash;iPr (&minus;0,47, 38 nM), &ndash;tBu (&minus;1,54, 4.200 nM). Terjadi penurunan potensi 4.200 / 38 = 110,5 kali antara &ndash;iPr dan &ndash;tBu (&Delta;E<sub>s</sub> = &minus;1,07), menandakan dinding sterik tepat di belakang isopropil. Latihan: Hitung selisih pIC<sub>50</sub> antara analog &ndash;iPr dan &ndash;tBu tersebut.</p>
<h4>Batas Cakupan</h4><p>Membahas parameter sterik dalam desain SAR kualitatif; regresi Hansch multivariabel dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi aspek elektronik Bab 4 dan mendasari perisai sterik pada Subbab 5B. Rujukan: Patrick (2023) Bab 18; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>B. Perisai Sterik (Steric Shield) untuk Melindungi Ikatan Ester dan Amida Labil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemasangan gugus alkil meruah di sekitar gugus labil untuk memperlambat hidrolisis enzimatik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menempatkan gugus perisai sterik secara tepat tanpa mengganggu pengikatan dengan target.</p>
<h4>Poin bahasan</h4><ul><li>Perlindungan tetrahedral intermediate terhadap esterase dan amidase.</li><li>Gugus orto-dimetil (lidokain vs prokain) dan cabang &alpha;-metil.</li><li>Kompromi stabilitas plasma vs akses ke sisi aktif target.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penambahan gugus metil pada posisi &alpha; karbonil atau dua orto-metil pada arilamida memperlambat laju hidrolisis k<sub>hid</sub> sebesar 10–100 kali lipat.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi ikatan ester/amida labil dengan t<sub>1/2</sub> plasma &lt; 15 menit.</li><li>2. Tambahkan cabang &alpha;-metil atau ganti metil ester dengan isopropil/siklobutil.</li><li>3. Verifikasi t<sub>1/2</sub> plasma meningkat sambil menjaga rasio IC<sub>50</sub> &le; 2 kali.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor dengan metil ester memiliki t<sub>1/2</sub> plasma = 4 menit (k<sub>hid</sub> = 0,173 menit<sup>&minus;1</sup>, IC<sub>50</sub> = 12 nM). Penggantian ke sec-butil ester memperlambat k<sub>hid</sub> 25 kali menjadi 0,0069 menit<sup>&minus;1</sup> (t<sub>1/2</sub> = 100 menit) dengan IC<sub>50</sub> = 15 nM. Latihan: Jika waktu paruh amida naik dari 18 menit menjadi 162 menit setelah penambahan dua orto-metil, berapa kali penurunan konstanta laju hidrolisisnya?</p>
<h4>Batas Cakupan</h4><p>Membahas perisai sterik untuk menjaga senyawa induk tetap utuh; pro-obat yang sengaja dihidrolisis dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4><p>Menerapkan Subbab 5A dan berlanjut ke hambatan rotasi aksial pada Subbab 5C. Rujukan: Patrick (2023) Bab 14; Silverman &amp; Holladay (2014) Bab 2 &amp; Bab 8.</p>
</details>

<details>
<summary><h3>C. Hambatan Rotasi Ikatan Tunggal dan Atropisomerisme (Kelas 1, 2, dan 3)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa munculnya isomer aksial terisolasi akibat penghalang energi rotasi tinggi pada poros biaril.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan atropisomer Kelas 1, 2, dan 3 serta mengeluarkan senyawa dari zona risiko Kelas 2.</p>
<h4>Poin bahasan</h4><ul><li>Klasifikasi LaPlante: Kelas 1 (&Delta;G<sup>&ddagger;</sup> &lt; 84 kJ/mol, t<sub>1/2</sub> &lt; menit), Kelas 2 (84–117 kJ/mol, jam–bulan), Kelas 3 (&gt;117 kJ/mol, &gt;tahun).</li><li>Bahaya rasemisasi tidak stabil pada kandidat Kelas 2.</li><li>Strategi mendorong ke Kelas 1 (perkecil substituen) atau Kelas 3 (tambah substituen orto keempat).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju interkonversi mengikuti persamaan Eyring k = (k<sub>B</sub>T/h) exp(&minus;&Delta;G<sup>&ddagger;</sup>/RT). Kenaikan &Delta;G<sup>&ddagger;</sup> dari 98 ke 130 kJ/mol pada 310 K memperlambat rasemisasi lebih dari 200.000 kali.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung jumlah substituen non-H di empat posisi orto sekitar poros biaril.</li><li>2. Ukur &Delta;G<sup>&ddagger;</sup> bila terdapat 3 substituen orto; hindari zona Kelas 2 (84–117 kJ/mol).</li><li>3. Perkecil substituen ke F/H (Kelas 1) atau kunci permanen dengan substituen keempat (Kelas 3) lalu pisahkan isomer.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat biaril dengan 3 substituen orto memiliki &Delta;G<sup>&ddagger;</sup> = 98 kJ/mol (t<sub>1/2</sub> = 32 jam pada 37 &deg;C, Kelas 2). Penambahan substituen orto keempat menaikkan &Delta;G<sup>&ddagger;</sup> menjadi 130 kJ/mol (Kelas 3); pada 310 K, perlambatan rasemisasi adalah exp(32.000 / (8,314 &times; 310)) = exp(12,41) &asymp; 245.000 kali (t<sub>1/2</sub> menjadi ~900 tahun). Latihan: Jika modifikasi menaikkan &Delta;G<sup>&ddagger;</sup> dari 72 kJ/mol menjadi 87 kJ/mol, masuk ke kelas manakah senyawa tersebut?</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi atropisomer dalam SAR; teknik kromatografi kiral tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan efek orto Bab 3E dan Subbab 5B menuju stereoselektivitas pada Subbab 5D. Rujukan: Silverman &amp; Holladay (2014) Bab 3; Wermuth et al. (2015) Bagian V.</p>
</details>

<details>
<summary><h3>D. Stereoselektivitas dan Kiralitas Aksial vs Pusat Kiral sp3 dalam SAR</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rasio eudismik antara eutomer dan distomer pada pusat kiral karbon maupun sumbu atropisomer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rasio eudismik (ER) dan memutuskan kapan isomer murni wajib diisolasi atau pusat kiral dihilangkan.</p>
<h4>Poin bahasan</h4><ul><li>Definisi eutomer, distomer, dan rasio eudismik ER = IC<sub>50,distomer</sub> / IC<sub>50,eutomer</sub>.</li><li>Aturan Pfeiffer: afinitas tinggi berkorelasi dengan ER tinggi.</li><li>Keputusan pengembangan isomer murni (ER &ge; 10) vs simetrisasi (ER &asymp; 1).</li></ul>
<h4>Definisi &amp; notasi</h4><p>ER = IC<sub>50,distomer</sub> / IC<sub>50,eutomer</sub>, dengan selisih energi ikatan &Delta;&Delta;G<sub>kiral</sub> = RT ln(ER) (RT = 2,479 kJ/mol pada 298 K).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pisahkan kedua enantiomer/atropisomer secara murni (ee &gt; 98%) pada wilayah SAR tajam.</li><li>2. Hitung ER dan &Delta;&Delta;G<sub>kiral</sub>.</li><li>3. Kembangkan eutomer tunggal bila ER &ge; 10, atau pertimbangkan simetrisasi bila ER &le; 2.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor protease memiliki (S)-eutomer IC<sub>50</sub> = 8 nM dan (R)-distomer IC<sub>50</sub> = 1.200 nM (rasemat 16 nM). Rasio eudismiknya ER = 1.200 / 8 = 150 dan &Delta;&Delta;G<sub>kiral</sub> = 2,479 &times; ln(150) = 12,42 kJ/mol. Latihan: Suatu atropisomer (aR) memberi K<sub>i</sub> = 12 nM dan (aS) memberi K<sub>i</sub> = 480 nM; hitung ER dan &Delta;&Delta;G<sub>kiral</sub> pada 298 K.</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi stereoselektivitas SAR, tanpa sintesis asimetris rinci.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 5C ke penapisan konformer aktif pada Subbab 5E. Rujukan: Patrick (2023) Bab 13; Roche et al. (2020) Bab 2.</p>
</details>

<details>
<summary><h3>E. Penapisan Konformer Aktif (Conformational Biasing) dengan Substituen Kecil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggeseran populasi konformasi di larutan menggunakan substituen kecil (metil/fluorin) tanpa menutup cincin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan fraksi konformer bioaktif via distribusi Boltzmann setelah memasang efek A(1,3) atau gauche.</p>
<h4>Poin bahasan</h4><ul><li>Efek alilik A(1,3) dan tolakan sin-pentana pada rantai fleksibel.</li><li>Efek gauche ikatan &beta;-fluoroamina (~3,5 kJ/mol).</li><li>Pergeseran populasi konformer Boltzmann menuju bentuk bioaktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Berdasarkan distribusi Boltzmann, fraksi konformer bioaktif adalah f<sub>aktif</sub> = 1 / (1 + exp(&Delta;E / RT)), dengan &Delta;E = E<sub>aktif</sub> &minus; E<sub>inaktif</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi ikatan tunggal yang sering berputar ke konformer inaktif.</li><li>2. Sisipkan orto-metil (efek A(1,3)) atau atom F (efek gauche) untuk menstabilkan konformer aktif.</li><li>3. Hitung perubahan f<sub>aktif</sub> dan konfirmasi lonjakan potensi tanpa kenaikan MW besar.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan amida memiliki konformer bioaktif tegak lurus pada &Delta;E = +8,0 kJ/mol di atas konformer planar inaktif: f<sub>aktif</sub> = 1 / (1 + exp(8,0 / 2,479)) = 3,8%. Penambahan orto-metil membuat konformer tegak lurus lebih stabil (&Delta;E = &minus;4,0 kJ/mol): f<sub>aktif</sub> melonjak menjadi 1 / (1 + exp(&minus;4,0 / 2,479)) = 83,4% (naik 21,9x!), menurunkan IC<sub>50</sub> dari 440 nM ke 20 nM. Latihan: Hitung f<sub>aktif</sub> pada 298 K jika &Delta;E bergeser dari +5,0 kJ/mol menjadi 0 kJ/mol.</p>
<h4>Batas Cakupan</h4><p>Membahas <em>conformational biasing</em> substituen terbuka; siklisasi penuh dibahas pada Bab 9.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 dan membuka Bab 6 tentang bioisosterisme monovalen klasik. Rujukan: Wermuth et al. (2015) Bagian V; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Bioisosterisme Klasik: Monovalen (H vs F, OH vs NH2, Cl vs CH3)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hukum pergeseran hidrida Grimm serta aplikasi bioisoster monovalen H vs F, OH vs NH2, Cl vs CH3, dan aturan cincin Erlenmeyer.</p>
<details>
<summary><h3>A. Hukum Pergeseran Hidrida Grimm dan Konsep Klasik Bioisosterisme Langmuir</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dasar isoelektronik gugus monovalen Grimm dan pembedaan isoster struktural dari bioisoster fungsional.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengelompokkan substituen monovalen Grimm dan mengevaluasi apakah sifat HBD/HBA terjaga saat substitusi.</p>
<h4>Poin bahasan</h4><ul><li>Isoster Langmuir (jumlah atom dan elektron valensi sama).</li><li>Hukum Pergeseran Hidrida Grimm: deret 7 elektron valensi (&ndash;F, &ndash;OH, &ndash;NH<sub>2</sub>, &ndash;CH<sub>3</sub>).</li><li>Definisi bioisosterisme Friedman (kesetaraan aktivitas biologis).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Deret Grimm menambah 1 proton + 1 elektron (atom H) secara bertahap: &ndash;F (1 atom, 7 e<sup>&minus;</sup>), &ndash;OH (2 atom, 7 e<sup>&minus;</sup>), &ndash;NH<sub>2</sub> (3 atom, 7 e<sup>&minus;</sup>), &ndash;CH<sub>3</sub> (4 atom, 7 e<sup>&minus;</sup>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pilih kandidat dari baris isoelektronik Grimm yang sama.</li><li>2. Periksa kesamaan jari-jari van der Waals, pKa, dan peran HBD/HBA.</li><li>3. Uji apakah aktivitas (agonis/antagonis) bertahan.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penggantian gugus &ndash;OH (r<sub>vdW</sub> = 1,52 &Aring;, HBD+HBA, K<sub>i</sub> = 30 nM) dengan &ndash;NH<sub>2</sub> (r<sub>vdW</sub> = 1,55 &Aring;, HBD+HBA) memberi K<sub>i</sub> = 22 nM (bioisoster sukses), sedangkan dengan &ndash;F (r<sub>vdW</sub> = 1,47 &Aring;, tanpa HBD) anjlok ke K<sub>i</sub> = 4.500 nM (turun 150x karena kehilangan HBD). Latihan: Susun deret isoelektronik Grimm dimulai dari atom O (6 elektron valensi).</p>
<h4>Batas Cakupan</h4><p>Membahas klasifikasi monovalen klasik; bioisoster divelen dan asam dibahas pada Bab 7–8.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 dan menuju substitusi H vs F pada Subbab 6B. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>B. Bioisosterisme H vs F: Ukuran Mirip, Elektronegativitas Ekstrem, dan Blokade Metabolik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa substitusi atom H oleh F untuk memblokir oksidasi CYP450 dan menggeser sifat elektronik tanpa halangan sterik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan selisih energi ikatan C&ndash;F vs C&ndash;H dan pemindaian fluorin dalam optimasi stabilitas metabolik.</p>
<h4>Poin bahasan</h4><ul><li>Ukuran mirip (r<sub>vdW</sub> H = 1,20 &Aring; vs F = 1,47 &Aring;) dengan energi ikatan C&ndash;F (~485 kJ/mol) jauh di atas C&ndash;H (~413 kJ/mol).</li><li>Pemblokiran hidroksilasi para oleh 4-fluorin.</li><li>Waspada posisi orto-F terhadap gugus pergi yang memicu reaktivitas S<sub>N</sub>Ar.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Substitusi H &rarr; F menambah +18 Da, menaikkan cLogP aromatik +0,14 unit, dan meningkatkan kekuatan ikatan +72 kJ/mol sehingga memblokir oksidasi C&ndash;H.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Lakukan <em>fluorine scan</em> pada posisi cincin aromatik yang teroksidasi cepat.</li><li>2. Ukur perubahan t<sub>1/2</sub> mikrosomal, pKa amina tetangga, dan IC<sub>50</sub>.</li><li>3. Pastikan F tidak berada orto terhadap gugus pergi reaktif (risiko S<sub>N</sub>Ar).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada pengembangan ezetimibe dari SCH 48461, pemasangan dua atom 4-fluorin pada posisi metabolik rentan (total +36 Da) memblokir hidroksilasi CYP450 pada kedua cincin fenil dan meningkatkan potensi in vivo hingga 50 kali lipat. Latihan: Jika substitusi H &rarr; F menaikkan t<sub>1/2</sub> mikrosomal dari 14 menjadi 56 menit dan cLogP dari 2,60 ke 2,74, berapa kali CL<sub>int</sub> menurun?</p>
<h4>Batas Cakupan</h4><p>Membahas H vs F dalam desain SAR; detail <em>metabolic switching</em> dibahas pada Bab 14 dan Buku 32.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A dan menuju pasangan OH vs NH<sub>2</sub> pada Subbab 6C. Rujukan: Silverman &amp; Holladay (2014) Bab 2 &amp; Bab 8; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>C. Bioisosterisme &ndash;OH vs &ndash;NH<sub>2</sub> vs &ndash;SH dan Modulasi Donor–Akseptor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggantian fenol yang rentan glukuronidasi dengan bioisoster netral ber-HBD setara.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti gugus &ndash;OH fenolik menjadi &ndash;CH<sub>2</sub>OH, &ndash;NHSO<sub>2</sub>CH<sub>3</sub>, atau indol-NH untuk menyelamatkan bioavailabilitas oral.</p>
<h4>Poin bahasan</h4><ul><li>Kerentanan fenol (&ndash;OH) terhadap glukuronidasi dan sulfatasi Fase II cepat.</li><li>Pengganti HBD terhindar Fase II: &ndash;NHSO<sub>2</sub>CH<sub>3</sub> (pKa ~9,5), &ndash;CH<sub>2</sub>OH, dan indol/indazol.</li><li>Alasan &ndash;SH dihindari kecuali untuk kelasi Zn<sup>2+</sup> (kaptopril).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gugus &ndash;NHSO<sub>2</sub>CH<sub>3</sub> memiliki pKa (~9,0–10,0) menyamai fenol (~10,0) dan berfungsi sebagai HBD kuat yang lolos dari O-glukuronidasi langsung.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tandai fenol dengan bioavailabilitas oral rendah (&lt;15%) akibat metabolisme lintasan pertama.</li><li>2. Uji substitusi &ndash;CH<sub>2</sub>OH, &ndash;NHCHO, atau &ndash;NHSO<sub>2</sub>CH<sub>3</sub>.</li><li>3. Periksa pergeseran jarak HBD (~1,2–1,5 &Aring;) dan ukur klirens hepatosit.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Agonis &beta;<sub>2</sub> ber-3-OH fenil memiliki EC<sub>50</sub> = 12 nM tetapi F oral hanya 4% karena O-glukuronidasi dan COMT. Penggantian 3-OH menjadi 3-CH<sub>2</sub>OH (salbutamol) mencegah metilasi COMT dan memperlambat konjugasi Fase II, menaikkan F oral ke 40–50% dengan EC<sub>50</sub> ~15–20 nM. Latihan: Jelaskan mengapa 3-OCH<sub>3</sub> gagal mempertahankan aktivitas agonis pada kasus ini.</p>
<h4>Batas Cakupan</h4><p>Membahas bioisoster gugus &ndash;OH dalam SAR; enzimologi UGT dibahas di Buku 32.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 6B dan berlanjut ke Cl vs CH<sub>3</sub> pada Subbab 6D. Rujukan: Patrick (2023) Bab 25; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>D. Bioisosterisme Cl vs Br vs CH<sub>3</sub> vs CF<sub>3</sub>: Pertukaran Sterik-Hidrofobik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pertukaran substituen bervolume mirip namun berefek elektronik dan metabolik berlawanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengganti gugus &ndash;CH<sub>3</sub> rentan oksidasi benzilik menjadi &ndash;Cl atau &ndash;CF<sub>3</sub> serta mendeteksi ikatan halogen.</p>
<h4>Poin bahasan</h4><ul><li>Jari-jari sterik mirip: &ndash;Cl (1,80 &Aring;) &asymp; &ndash;CH<sub>3</sub> (2,0 &Aring;) &lt; &ndash;Br (1,95 &Aring;) &lt; &ndash;CF<sub>3</sub> (2,2 &Aring;).</li><li>Elektronik berlawanan: &ndash;CH<sub>3</sub> (&sigma;<sub>p</sub> = &minus;0,17, EDG) vs &ndash;Cl (+0,23) dan &ndash;CF<sub>3</sub> (+0,54, EWG).</li><li>Ikatan halogen (&sigma;-hole) pada &ndash;Cl/&ndash;Br terhadap oksigen karbonil target.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konstanta lipofilisitas &pi;: &pi;(CH<sub>3</sub>) = +0,56; &pi;(Cl) = +0,71; &pi;(Br) = +0,86; &pi;(CF<sub>3</sub>) = +0,88. Penukaran &ndash;CH<sub>3</sub> &rarr; &ndash;Cl/&ndash;CF<sub>3</sub> memblokir oksidasi benzilik CYP450.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti gugus aril-CH<sub>3</sub> yang mengalami oksidasi benzilik cepat dengan &ndash;Cl dan &ndash;CF<sub>3</sub>.</li><li>2. Bandingkan urutan potensi &ndash;F &lt; &ndash;CH<sub>3</sub> &lt; &ndash;Cl &lt; &ndash;Br untuk mendeteksi ikatan halogen.</li><li>3. Pantau kenaikan cLogP dari &ndash;CF<sub>3</sub> agar tetap &le; 4,5.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog metil memberi IC<sub>50</sub> = 35 nM (cLogP = 3,10, t<sub>1/2</sub> = 11 menit). Penggantian ke &ndash;Cl memberi IC<sub>50</sub> = 28 nM (cLogP = 3,25, t<sub>1/2</sub> = 52 menit), dan ke &ndash;CF<sub>3</sub> memberi IC<sub>50</sub> = 18 nM (cLogP = 3,42, t<sub>1/2</sub> = 68 menit; CL<sub>int</sub> turun 83,8%). Latihan: Hitung selisih &Delta;LLE antara analog &ndash;CH<sub>3</sub> dan &ndash;CF<sub>3</sub> pada contoh tersebut.</p>
<h4>Batas Cakupan</h4><p>Membahas pertukaran monovalen sterik-hidrofobik dalam SAR, tanpa toksikologi haloalkana.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 6B–6C dan menuju aturan Erlenmeyer pada Subbab 6E. Rujukan: Silverman &amp; Holladay (2014) Bab 3 &amp; Bab 8; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>E. Aturan Erlenmeyer dan Bioisosterisme Cincin Aromatik (Benzena vs Tiofena vs Piridina)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pertukaran cincin aromatik utuh berdasarkan kesamaan elektron pi dan sudut keluar ikatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menukar benzena dengan tiofena atau tiazol untuk memutus metabolisme sambil menghindari metabolit reaktif tiofena.</p>
<h4>Poin bahasan</h4><ul><li>Aturan Erlenmeyer: &ndash;CH=CH&ndash; pada benzena isosterik dengan &ndash;S&ndash; (tiofena), &ndash;O&ndash; (furan), &ndash;NH&ndash; (pirol).</li><li>Sudut 1,4-fenilena (180&deg;) vs 2,5-tiofena (148&deg;).</li><li>Risiko S-oksidasi tiofena dan solusi substitusi tiazol/pirazola.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap heteroatom &ndash;S&ndash;, &ndash;O&ndash;, atau &ndash;NH&ndash; menyumbang 2 elektron &pi; untuk menjaga sistem aromatik 6 elektron Hückel setara benzena.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji penggantian cincin fenil non-esensial dengan 2,5-tiofena atau piridina.</li><li>2. Lakukan uji penangkapan GSH pada analog tiofena untuk menyingkirkan S-oksida reaktif.</li><li>3. Alihkan ke tiazol atau fluoropiridina bila tiofena membentuk adduk GSH.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor 1,4-fenilena (IC<sub>50</sub> = 40 nM, cLogP = 3,80, LLE = 3,60) ditukar ke 2,5-tiofena (32 nM, cLogP = 3,55) tetapi menghasilkan 18% adduk GSH. Penukaran ke tiazol menekan adduk GSH menjadi &lt;0,5%, menurunkan cLogP ke 2,65, dan menjaga IC<sub>50</sub> = 38 nM (pIC<sub>50</sub> = 7,42, LLE = 4,77). Latihan: Hitung peningkatan LLE dari benzena ke tiazol tersebut.</p>
<h4>Batas Cakupan</h4><p>Membahas pertukaran cincin Erlenmeyer dalam SAR; mekanisme penangkapan GSH dibahas pada Bab 14.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 dan membuka Bab 7 tentang bioisosterisme divelen. Rujukan: Patrick (2023) Bab 13; Wermuth et al. (2015) Bagian IV.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Bioisosterisme Non-Klasik: Divelen dan Penghubung (CO vs NH, CH2 vs O, Ester vs Amida)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bioisosterisme non-klasik pada jembatan divelen satu-atom, pertukaran CO/NH/SO2, pembalikan amida, dan pengganti ikatan rangkap serta fenilena.</p>
<details>
<summary><h3>A. Penggantian Penghubung Divelen: &ndash;CH<sub>2</sub>&ndash; vs &ndash;O&ndash; vs &ndash;S&ndash; vs &ndash;NH&ndash;</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dampak pertukaran jembatan satu-atom terhadap sudut ikatan, kelarutan, dan ikatan hidrogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih antara metilen, eter, tioeter, dan amina sesuai kebutuhan polaritas dan sudut ruang.</p>
<h4>Poin bahasan</h4><ul><li>Sudut ikatan C&ndash;X&ndash;C: CH<sub>2</sub> (109,5&deg;), O (112&deg;), NH (111&deg;–120&deg;), S (99&deg;–103&deg;).</li><li>Penurunan cLogP (~1,2–1,4 unit) saat mengganti &ndash;CH<sub>2</sub>&ndash; dengan &ndash;O&ndash; alifatik.</li><li>Kerentanan S-oksidasi pada jembatan tioeter (&ndash;S&ndash;).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Substitusi &ndash;CH<sub>2</sub>&ndash; &rarr; &ndash;O&ndash; menurunkan cLogP ~1,3 unit dan menambah TPSA +9,23 &Aring;<sup>2</sup>; substitusi ke &ndash;NH&ndash; menambah TPSA +12,03 &Aring;<sup>2</sup> dan 1 HBD.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi jembatan metilen hidrofobik atau rentan oksidasi benzilik.</li><li>2. Uji seri pengganti &ndash;O&ndash;, &ndash;NH&ndash;, dan &ndash;S&ndash; secara paralel.</li><li>3. Hindari &ndash;S&ndash; jika cepat teroksidasi oleh FMO/CYP menjadi sulfoksida tak stabil.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jembatan propil (&ndash;CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>&ndash;) memberi IC<sub>50</sub> = 30 nM, cLogP = 4,10 (LLE = 3,42), S = 12 &mu;M. Penggantian ke &ndash;CH<sub>2</sub>OCH<sub>2</sub>&ndash; memberi IC<sub>50</sub> = 36 nM (pIC<sub>50</sub> = 7,44), cLogP = 2,85 (LLE = 4,59, +1,17), dan S = 180 &mu;M (naik 15x). Jembatan &ndash;S&ndash; turun t<sub>1/2</sub> dari 45 ke 8 menit. Latihan: Hitung selisih LLE dan persentase kenaikan kelarutan pada penggantian &ndash;CH<sub>2</sub>&ndash; menjadi &ndash;O&ndash;.</p>
<h4>Batas Cakupan</h4><p>Membahas jembatan divelen satu-atom; penghubung dua-atom dibahas pada Subbab 7B–7C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 6 menuju pertukaran CO vs SO<sub>2</sub> pada Subbab 7B. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>B. Pertukaran Karbonil (C=O), Amina/Amida (NH), dan Sulfonil (SO2)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pertukaran karbonil trigonal planar dengan gugus sulfonil tetrahedral dan amina.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi perubahan geometri, TPSA, dan keasaman NH saat menukar keton/amida menjadi sulfonamida atau urea.</p>
<h4>Poin bahasan</h4><ul><li>Geometri trigonal C=O (1 akseptor) vs tetrahedral SO<sub>2</sub> (2 akseptor oksigen keluar bidang).</li><li>Keasaman NH: amida (pKa ~15) vs arilsulfonamida (pKa ~9–10).</li><li>Pertukaran amida &harr; sulfonamida &harr; urea.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penggantian C=O (TPSA = 17,07 &Aring;<sup>2</sup>) menjadi SO<sub>2</sub> (TPSA = 34,14 &Aring;<sup>2</sup>) menggandakan akseptor HBA, menggeser vektor keluar bidang ~55&deg;, dan menurunkan pKa NH tetangga 5–6 unit.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tentukan apakah gugus &ndash;CO&ndash; berperan sebagai HBA langsung atau penyangga.</li><li>2. Ganti &ndash;CO&ndash; dengan &ndash;SO<sub>2</sub>&ndash; bila dibutuhkan HBA ganda atau HBD NH lebih asam.</li><li>3. Pantau kenaikan TPSA (+17 &Aring;<sup>2</sup>) terhadap permeabilitas membran.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor dengan asetamida (&ndash;NHCOCH<sub>3</sub>) memberi K<sub>i</sub> = 450 nM. Penggantian ke metansulfonamida (&ndash;NHSO<sub>2</sub>CH<sub>3</sub>, pKa NH ~9,8) menurunkan K<sub>i</sub> menjadi 18 nM (menguat 25x) karena dua oksigen sulfonil menjangkau dua residu HBD sekaligus. Latihan: Jika TPSA awal 72 &Aring;<sup>2</sup>, hitung TPSA setelah 1 gugus &ndash;CO&ndash; diganti &ndash;SO<sub>2</sub>&ndash; dan cek apakah masih &le;140 &Aring;<sup>2</sup>.</p>
<h4>Batas Cakupan</h4><p>Membahas penghubung CO, NH, dan SO<sub>2</sub>; asilsulfonamida sebagai pengganti &ndash;COOH dibahas pada Bab 8.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab 7A dan berlanjut ke pembalikan amida pada Subbab 7C. Rujukan: Silverman &amp; Holladay (2014) Bab 2; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>C. Pembalikan Amida (Retro-Amide), Ester vs Amida, dan Heterosiklik 5-Anggota</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembalikan arah ikatan amida serta penggantiannya dengan triazola atau oksadiazol untuk ketahanan protease.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan <em>retro-amide</em> dan azola 5-anggota untuk memutus hidrolisis serta menaikkan permeabilitas.</p>
<h4>Poin bahasan</h4><ul><li>Ester (labil, 0 HBD) vs amida (stabil, 1 HBD).</li><li>Pembalikan amida (&ndash;CONH&ndash; &rarr; &ndash;NHCO&ndash;) untuk menggeser dipol dan memblokir protease.</li><li>1,4-disubstitusi 1,2,3-triazola (peniru amida trans) dan 1,2,4-oksadiazol (mengurangi HBD).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Cincin 1,4-disubstitusi 1,2,3-triazola meniru jarak C<sub>&alpha;1</sub>&ndash;C<sub>&alpha;2</sub> amida trans (~3,9 vs 3,8 &Aring;) namun tahan total terhadap protease; 1,2,4-oksadiazol menghapus 1 HBD.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji pembalikan amida atau substitusi amida eksternal dengan 1,2,4-oksadiazol bila Caco-2 rendah.</li><li>2. Gunakan 1,2,3-triazola untuk meniru amida trans tanpa kerentanan peptidase.</li><li>3. Bandingkan t<sub>1/2</sub> plasma dan Caco-2 P<sub>app</sub> sebelum dan sesudah modifikasi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Peptidomimetik dengan t<sub>1/2</sub> plasma = 12 menit, IC<sub>50</sub> = 25 nM, dan P<sub>app</sub> = 1,8 &times; 10<sup>&minus;6</sup> cm/s (3 HBD) dimodifikasi dengan mengganti satu amida menjadi 1,2,4-oksadiazol (hilang 1 HBD, TPSA turun 8 &Aring;<sup>2</sup>): t<sub>1/2</sub> melonjak menjadi &gt;240 menit (&gt;20x), P<sub>app</sub> naik 8x menjadi 14,5 &times; 10<sup>&minus;6</sup> cm/s, dan IC<sub>50</sub> = 30 nM. Latihan: Jelaskan mengapa mengganti ester (TPSA 26,3 &Aring;<sup>2</sup>) menjadi amida (TPSA 29,1 &Aring;<sup>2</sup>) sering menurunkan permeabilitas pasif.</p>
<h4>Batas Cakupan</h4><p>Membahas bioisoster amida/ester dalam SAR; prosedur reaksi klik sintesis tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 7B menuju penggantian alkena dan fenilena pada Subbab 7D. Rujukan: Wermuth et al. (2015) Bagian IV; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>D. Penggantian Ikatan Rangkap C=C dan Gugus Etinil dengan Siklopropil dan Bicyclo[1.1.1]pentana</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggantian alkena dan 1,4-fenilena dengan jembatan jenuh bertegangan (siklopropil, oksetana, BCP).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan BCP dan siklopropil untuk meningkatkan Fsp<sup>3</sup> dan kelarutan tanpa mengubah sudut vektor ikatan.</p>
<h4>Poin bahasan</h4><ul><li>Trans-1,2-siklopropil sebagai bioisoster trans-alkena tanpa risiko adisi Michael.</li><li>1,3-Bicyclo[1.1.1]pentana (BCP) sebagai bioisoster kolinear 180&deg; untuk 1,4-fenilena.</li><li>Oksetana (3-oksetanil) sebagai pengganti karbonil atau gem-dimetil.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Mengganti 1,4-fenilena (6 atom sp<sup>2</sup>) dengan BCP (5 atom sp<sup>3</sup>) menjaga sudut 180&deg;, menurunkan N<sub>HA</sub> 1 atom, menurunkan cLogP ~0,5 unit, dan menaikkan Fsp<sup>3</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti 1,4-fenilena pada molekul datar sukar larut dengan jembatan BCP.</li><li>2. Ganti trans-C=C reaktif dengan trans-siklopropil atau karbonil rentan reduksi dengan oksetana.</li><li>3. Ukur T<sub>m</sub> dan kelarutan kinetik untuk mengonfirmasi perbaikan.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor 1,4-fenilena memiliki S = 2 &mu;M, T<sub>m</sub> = 248 &deg;C, cLogP = 4,40, Fsp<sup>3</sup> = 0,18, dan IC<sub>50</sub> = 15 nM. Penggantian dengan BCP memberi IC<sub>50</sub> = 18 nM, cLogP = 3,85, Fsp<sup>3</sup> = 0,39, T<sub>m</sub> = 172 &deg;C, dan kelarutan S = 68 &mu;M (naik 34x!). Latihan: Jika molekul 20 karbon (4 sp<sup>3</sup>, 16 sp<sup>2</sup>) diganti satu cincin fenilenanya (6 sp<sup>2</sup>) dengan BCP (5 sp<sup>3</sup>), hitung Fsp<sup>3</sup> barunya.</p>
<h4>Batas Cakupan</h4><p>Membahas bioisoster geometris bertegangan dalam SAR; sintesis fotoredoks BCP tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 7A–7C dan menuju diagnosis kegagalan bioisoster pada Subbab 7E. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>E. Bioisosterisme Terbalik, Kegagalan Bioisoster, dan Pergeseran Mode Ikatan (Binding Mode Flip)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyebab termodinamika kegagalan bioisoster dan tanda-tanda perputaran pose ligan 180 derajat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendiagnosis <em>binding mode flip</em> dan penalti desolvasi dari pembalikan tren SAR.</p>
<h4>Poin bahasan</h4><ul><li>Penalti desolvasi yang menutupi keuntungan ikatan hidrogen baru.</li><li>Pembalikan peringkat substituen di sisi lain molekul sebagai tanda <em>binding mode flip</em>.</li><li>Verifikasi pose dengan kristalografi sinar-X atau uji mutasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;G<sub>ikat</sub> = &Delta;G<sub>interaksi</sub> &minus; &Delta;G<sub>desolvasi</sub>; bila kenaikan penalti desolvasi melebihi energi interaksi baru, afinitas bersih turun.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji kombinasi substituen sisi berlawanan saat bioisoster gagal tak terduga.</li><li>2. Jika peringkat potensi substituen berbalik total, simpulkan telah terjadi <em>binding mode flip</em>.</li><li>3. Konfirmasikan orientasi baru sebelum melanjutkan optimasi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Seri amida memberi urutan potensi: 4-Cl (10 nM) &gt; 4-Me (40 nM) &gt; 4-H (120 nM). Setelah amida diganti 1,3,4-oksadiazol, urutan berbalik menjadi 4-H (15 nM) &gt; 4-Me (90 nM) &gt; 4-Cl (600 nM; melemah 60x pada 4-Cl). Ini membuktikan cincin oksadiazol memutar ligan 180&deg; di kantong. Latihan: Jelaskan dua alasan termodinamika mengapa penggantian &ndash;CH= menjadi &ndash;N= dapat melemahkan afinitas tanpa benturan sterik.</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis kegagalan bioisoster eksperimental; simulasi <em>docking</em> dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 dan membuka Bab 8 tentang bioisoster karboksilat dan fosfat. Rujukan: Silverman &amp; Holladay (2014) Bab 2 &amp; Bab 3; Wermuth et al. (2015) Bagian IV.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Bioisosterisme Gugus Asam Karboksilat dan Fosfat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggantian gugus -COOH dan -PO3H2 dengan tetrazol, asilsulfonamida, oksadiazolon, dan difluorometilfosfonat untuk memperbaiki permeabilitas dan stabilitas.</p>
<details>
<summary><h3>A. Tetrazol sebagai Bioisoster Klasik Asam Karboksilat (Losartan dan Antagonis AT1)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keunggulan 1H-tetrazol dibanding asam karboksilat dalam permeabilitas membran dan penghindaran asil-glukuronida.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan pKa, delokalisasi muatan, dan bioavailabilitas oral antara karboksilat dan tetrazol.</p>
<h4>Poin bahasan</h4><ul><li>Kesetaraan keasaman: &ndash;COOH (pKa ~4,2–4,5) vs 1H-tetrazol (pKa ~4,8–5,0).</li><li>Delokalisasi muatan anion pada 4 atom N menurunkan energi desolvasi dan menaikkan LogD<sub>7,4</sub> (+0,8 hingga +1,2).</li><li>Penghindaran metabolit reaktif asil-glukuronida.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anion tetrazolat mendelokalisasi muatan negatif ke 4 atom nitrogen aromatik sehingga permeabilitas pasif meningkat ~10 kali dibanding karboksilat pada pKa serupa.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti &ndash;COOH yang ber-P<sub>app</sub> rendah atau membentuk asil-glukuronida dengan 1H-tetrazol.</li><li>2. Periksa toleransi ruang ekstra cincin 5-anggota.</li><li>3. Ukur pKa, LogD<sub>7,4</sub>, dan bioavailabilitas oral.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Turunan asam bifenilkarboksilat (pKa = 4,4, f<sub>A&minus;</sub> di pH 7,4 = 99,90%, IC<sub>50</sub> = 25 nM) hanya memiliki F oral = 3%. Penggantian ke 1H-tetrazol (pKa = 4,9, f<sub>A&minus;</sub> = 99,68%) memperbaiki IC<sub>50</sub> menjadi 12 nM dan menaikkan F oral ke 33% (naik 11x, kasus losartan). Latihan: Hitung fraksi spesies netral pada pH usus 6,5 untuk asam (pKa = 4,8) vs tetrazol (pKa = 5,1).</p>
<h4>Batas Cakupan</h4><p>Membahas tetrazol sebagai bioisoster karboksilat; sintesis azida skala proses tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 dan menuju asilsulfonamida pada Subbab 8B. Rujukan: Wermuth et al. (2015) Bagian IV; Patrick (2023) Bab 28.</p>
</details>

<details>
<summary><h3>B. Asilsulfonamida (&ndash;CONHSO<sub>2</sub>R) dan Asam Hidroksamat (&ndash;CONHOH)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bioisoster asiklik ber-pKa setara karboksilat serta kelator logam berkeasaman lemah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih asilsulfonamida untuk menjangkau sub-kantong tambahan dan mengevaluasi batas asam hidroksamat.</p>
<h4>Poin bahasan</h4><ul><li>Asilsulfonamida (&ndash;CONHSO<sub>2</sub>R, pKa 3,8–4,9): memungkinkan variasi gugus R ke sub-kantong S1'.</li><li>Asam hidroksamat (pKa ~8,5–9,5): kelator bidentat Zn<sup>2+</sup> (HDAC/MMP), bukan peniru anion pH 7,4.</li><li>Risiko uji Ames (reaksi Lossen) pada asam hidroksamat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Asilsulfonamida menyamai pKa karboksilat (3,8–4,9) dengan TPSA lebih besar (63,2 vs 37,3 &Aring;<sup>2</sup>) dan vektor R tambahan pada sulfonil.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pilih &ndash;CONHSO<sub>2</sub>CH<sub>3</sub> atau &ndash;CONHSO<sub>2</sub>-siklopropil bila kantong target terbuka di belakang situs anionik.</li><li>2. Gunakan asam hidroksamat khusus untuk metaloenzim Zn<sup>2+</sup> dengan skrining Ames wajib.</li><li>3. Sesuaikan gugus R sulfonil untuk mengunci pKa di 4,0–5,0.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada inhibitor protease NS3-4A HCV, karboksilat bebas (pKa = 4,3) memberi IC<sub>50</sub> = 180 nM. Metil asilsulfonamida (pKa = 4,5) turun ke 24 nM (7,5x), dan siklopropil asilsulfonamida (pKa = 4,6) turun ke 4,5 nM (40x lebih kuat karena mengisi kantong S1'). Latihan: Hitung rasio potensi dan &Delta;pIC<sub>50</sub> dari karboksilat (180 nM) ke siklopropil asilsulfonamida (4,5 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas asilsulfonamida dan asam hidroksamat dalam SAR; studi klinis lengkap tersedia di rujukan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A dan menuju heterosiklik asam lemah pada Subbab 8C. Rujukan: Patrick (2023) Case Study 11; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>C. Heterosiklik Asam Alternatif: Oksadiazolon, Tiazolidindion, dan Asam Skuarat</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bioisoster karboksilat dengan pKa 5,5–8,5 untuk meningkatkan penetrasi membran dan sawar darah otak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung keseimbangan fraksi netral permeabel dan fraksi anion aktif pada heterosiklik asam sedang.</p>
<h4>Poin bahasan</h4><ul><li>1,2,4-Oksadiazol-5(4H)-on (pKa ~6,2–6,8) dan TZD (pKa ~6,5).</li><li>Asam tetramat dan turunan asam skuarat.</li><li>Kenaikan fraksi netral di pH 7,4 untuk menembus sawar darah otak (BBB).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada pH 7,4, 1,2,4-oksadiazol-5-on (pKa = 6,6) memberi f<sub>A&minus;</sub> = 86,3% untuk pengikatan sekaligus f<sub>netral</sub> = 13,7% (170x lebih banyak dari &ndash;COOH pKa 4,3) untuk melintasi membran.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pilih oksadiazolon atau oksatiazolidin-dioksida bila tetrazol masih gagal menembus membran/BBB.</li><li>2. Hitung fraksi netral di pH 6,5 (usus) dan anionik di pH 7,4 (target).</li><li>3. Uji permeabilitas MDCK dan kestabilan cincin di mikrosom.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan &ndash;COOH (pKa = 4,2, LogD<sub>7,4</sub> = &minus;1,8) memiliki P<sub>app</sub> = 0,3 &times; 10<sup>&minus;6</sup> cm/s. Penggantian ke 1,2,4-oksadiazol-5-on (pKa = 6,6) menaikkan f<sub>netral</sub> pH 7,4 dari 0,06% ke 13,7%, LogD<sub>7,4</sub> ke +0,4, dan P<sub>app</sub> menjadi 8,5 &times; 10<sup>&minus;6</sup> cm/s (naik 28x) dengan IC<sub>50</sub> = 32 nM (vs 24 nM). Latihan: Hitung fraksi netral dan anionik pada pH 6,5 untuk senyawa ber-pKa = 6,5.</p>
<h4>Batas Cakupan</h4><p>Membahas bioisoster asam lemah dalam SAR, tanpa toksikologi klinis kelas TZD.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 8A–8B dan menuju bioisoster fosfat pada Subbab 8D. Rujukan: Wermuth et al. (2015) Bagian IV; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>D. Bioisoster Gugus Fosfat dan Fosfonat (Difluorometilfosfonat, Malonat, dan Sulfat)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengganti gugus fosfat yang tahan hidrolisis fosfatase serta mempertahankan muatan &minus;2 di pH 7,4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan fosfonat biasa dari difluorometilfosfonat (&ndash;CF<sub>2</sub>PO<sub>3</sub><sup>2&minus;</sup>) berdasarkan nilai pKa<sub>2</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Fosfat (&ndash;OPO<sub>3</sub><sup>2&minus;</sup>, pKa<sub>2</sub> ~6,3): labil fosfatase dan nol permeabilitas.</li><li>Fosfonat (&ndash;CH<sub>2</sub>PO<sub>3</sub><sup>2&minus;</sup>, pKa<sub>2</sub> ~7,6): stabil tetapi hanya bermuatan &minus;1 di pH 7,4.</li><li>Difluorometilfosfonat (&ndash;CF<sub>2</sub>PO<sub>3</sub><sup>2&minus;</sup>, pKa<sub>2</sub> ~5,5): stabil dan bermuatan &minus;2 penuh (~99%).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua atom F pada &ndash;CF<sub>2</sub>PO<sub>3</sub>H<sub>2</sub> menurunkan pKa<sub>2</sub> dari ~7,6 kembali ke ~5,5 sehingga fraksi dianion di pH 7,4 naik dari ~39% menjadi &gt;98%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti fosfat labil dengan &ndash;CH<sub>2</sub>PO<sub>3</sub><sup>2&minus;</sup> untuk menghentikan hidrolisis.</li><li>2. Gunakan &ndash;CF<sub>2</sub>PO<sub>3</sub><sup>2&minus;</sup> bila potensi anjlok akibat turunnya muatan di pH 7,4.</li><li>3. Pertimbangkan bioisoster malonat atau pro-obat fosfonamida bila dibutuhkan absorpsi oral.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor PTP1B metilenfosfonat (pKa<sub>2</sub> = 7,5, dianion 44% di pH 7,4) memberi K<sub>i</sub> = 1.400 nM. Analog difluorometilfosfonat (pKa<sub>2</sub> = 5,5, dianion 1 / (1 + 10<sup>&minus;1,9</sup>) = 98,8%) menurunkan K<sub>i</sub> drastis menjadi 14 nM (100x lebih kuat!). Latihan: Hitung fraksi dianion pada pH 7,4 untuk pKa<sub>2</sub> = 7,6 dibanding pKa<sub>2</sub> = 5,7.</p>
<h4>Batas Cakupan</h4><p>Membahas bioisoster fosfat dalam SAR; pro-obat ProTide dibahas pada Bab 12.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 8A–8C dan menuju evaluasi ADME terpadu pada Subbab 8E. Rujukan: Wermuth et al. (2015) Bagian IV; Silverman &amp; Holladay (2014) Bab 5.</p>
</details>

<details>
<summary><h3>E. Evaluasi Menyeluruh pKa, LogD7,4, dan Profil ADME Pasca-Penggantian Gugus Asam</h3></summary>
<p><strong>Catatan:</strong> Memeriksa matriks perbandingan LogD7,4, permeabilitas, dan fraksi bebas plasma antar-bioisoster asam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung LogD<sub>7,4</sub> dan konsentrasi efektif bebas plasma (C<sub>u</sub>/IC<sub>50</sub>) untuk memilih bioisoster asam terbaik.</p>
<h4>Poin bahasan</h4><ul><li>Hubungan LogD<sub>7,4</sub> &asymp; LogP &minus; log<sub>10</sub>(1 + 10<sup>7,4 &minus; pKa</sup>) pada senyawa asam.</li><li>Kompromi kenaikan permeabilitas vs lonjakan ikatan albumin (f<sub>u</sub> turun).</li><li>Seleksi berdasarkan rasio paparan bebas terhadap IC<sub>50</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Setiap kenaikan pKa asam +1 unit menaikkan LogD<sub>7,4</sub> ~+1 unit, meningkatkan permeabilitas pasif tetapi sering menurunkan fraksi bebas plasma (f<sub>u</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung LogD<sub>7,4</sub> masing-masing kandidat bioisoster asam.</li><li>2. Ukur f<sub>u</sub> plasma dan hitung konsentrasi bebas C<sub>u</sub> = C<sub>total</sub> &times; f<sub>u</sub>.</li><li>3. Pilih bioisoster dengan rasio C<sub>u</sub>/IC<sub>50</sub> dan P<sub>app</sub> paling seimbang.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada C<sub>total</sub> = 1.000 nM: (1) &ndash;COOH (IC<sub>50</sub> = 10 nM, LogD<sub>7,4</sub> = 0,30, P<sub>app</sub> = 0,8 &times; 10<sup>&minus;6</sup>, gagal absorpsi); (2) Tetrazol (IC<sub>50</sub> = 12 nM, LogD<sub>7,4</sub> = 1,30, P<sub>app</sub> = 6,5 &times; 10<sup>&minus;6</sup>, f<sub>u</sub> = 0,02 &rarr; C<sub>u</sub> = 20 nM, C<sub>u</sub>/IC<sub>50</sub> = 1,67); (3) Oksadiazolon (IC<sub>50</sub> = 28 nM, LogD<sub>7,4</sub> = 2,45, f<sub>u</sub> = 0,005 &rarr; C<sub>u</sub> = 5 nM, C<sub>u</sub>/IC<sub>50</sub> = 0,18). Tetrazol unggul paling seimbang. Latihan: Hitung LogD<sub>7,4</sub> asilsulfonamida dengan LogP = 4,1 dan pKa = 4,6.</p>
<h4>Batas Cakupan</h4><p>Membahas evaluasi ADME bioisoster asam dalam SAR; pemodelan PBPK lengkap masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 dan membuka Bab 9 tentang pembatasan konformasi. Rujukan: Di &amp; Kerns (2016) Bab 5 &amp; Bab 8; Patrick (2023) Bab 14.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Pembatasan Konformasi (Conformational Restriction)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penguncian ikatan rotasi ke konformasi bioaktif untuk menekan penalti entropi dan meraih selektivitas subtipe reseptor.</p>
<details>
<summary><h3>A. Prinsip Termodinamika Pembekuan Ikatan Rotasi (&minus;T&Delta;S)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keuntungan energi bebas entropik saat ikatan tunggal fleksibel dikunci ke konformer aktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan kenaikan afinitas teoretis dari pembekuan sejumlah ikatan rotasi.</p>
<h4>Poin bahasan</h4><ul><li>Penalti entropi per ikatan sp<sup>3</sup>&ndash;sp<sup>3</sup>: ~2,5–3,8 kJ/mol.</li><li>Keuntungan teoretis ~4,1 kali per ikatan yang dibekukan ke konformer aktif.</li><li>Syarat mutlak: penguncian wajib mengarah ke konformer bioaktif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;(&minus;T&Delta;S) &asymp; &minus;&Delta;N<sub>rot</sub> &times; 3,5 kJ/mol pada 298 K, setara faktor afinitas exp(3,5 &times; &Delta;N<sub>rot</sub> / 2,479) &asymp; 4,1<sup>&Delta;Nrot</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung N<sub>rot</sub> di antara dua gugus farmakofor utama.</li><li>2. Kunci 1–3 ikatan dengan siklisasi tanpa tegangan sterik berlebih.</li><li>3. Bandingkan kenaikan potensi aktual dengan prediksi 4<sup>&Delta;Nrot</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan fleksibel (N<sub>rot</sub> = 4, K<sub>i</sub> = 480 nM) disiklisasi ke piperidina (N<sub>rot</sub> = 2, &Delta;N<sub>rot</sub> = &minus;2). Prediksi entropik: &Delta;&Delta;G &asymp; &minus;7,0 kJ/mol atau 16,8x (prediksi K<sub>i</sub> = 28,6 nM); eksperimen memberi K<sub>i</sub> = 32 nM (naik 15x). Latihan: Jika pembekuan 3 ikatan hanya menaikkan potensi 5x (bukan ~64x), jelaskan penyebab termodinamika paling mungkin.</p>
<h4>Batas Cakupan</h4><p>Membahas energetika pembatasan konformasi dalam SAR; perhitungan entropi MD masuk Buku 30.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 dan berlanjut ke siklisasi rantai pada Subbab 9B. Rujukan: Patrick (2023) Bab 13; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Siklisasi Rantai Fleksibel ke Cincin Jenuh (Pirolidina, Piperidina, Morfolina)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyambungan rantai terbuka ke cincin jenuh 4–6 anggota beserta kontrol stereoisomernya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang siklisasi rantai amina terbuka menjadi pirolidina atau piperidina dengan orientasi kiral tepat.</p>
<h4>Poin bahasan</h4><ul><li>Siklisasi etilamina ke azetidina, pirolidina, atau piperidina.</li><li>Uji seluruh regioisomer dan enantiomer pusat kiral baru.</li><li>Perbaikan stabilitas terhadap N-dealkilasi oksidatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Siklisasi &ndash;CH<sub>2</sub>CH<sub>2</sub>N(CH<sub>3</sub>)<sub>2</sub> menjadi piperidina memangkas N<sub>rot</sub> sebanyak 2 ikatan dan memperlambat N-demetilasi oleh CYP450.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pilih segmen rantai terbuka 2–4 atom di antara cincin dan amina.</li><li>2. Sintesis seluruh regioisomer posisi taut (2-, 3-, 4-piperidil).</li><li>3. Pisahkan enantiomer untuk menguji potensi dan t<sub>1/2</sub> mikrosomal.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun berantai &ndash;CH<sub>2</sub>CH<sub>2</sub>NHCH<sub>3</sub> memiliki IC<sub>50</sub> = 180 nM dan HLM t<sub>1/2</sub> = 15 menit. Siklisasi menjadi (R)-3-fenilpirolidina memperbaiki IC<sub>50</sub> menjadi 14 nM (naik 12,9x) dan t<sub>1/2</sub> = 55 menit, sedangkan (S)-isomer hanya 420 nM (ER = 30). Latihan: Hitung selisih &Delta;pIC<sub>50</sub> antara penuntun fleksibel (180 nM) dan eutomer (14 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas siklisasi cincin tunggal; sistem berjembatan dan spiro dibahas pada Subbab 9C.</p>
<h4>Keterkaitan</h4><p>Mengaplikasikan Subbab 9A dan menuju cincin berjembatan pada Subbab 9C. Rujukan: Wermuth et al. (2015) Bagian V; Patrick (2023) Bab 13.</p>
</details>

<details>
<summary><h3>C. Cincin Berjembatan (Bridged Rings) dan Sistem Spiro dalam Penguncian Geometri</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penguncian inversi cincin dengan jembatan karbon dan penggunaan cincin spiro untuk orientasi ortogonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih sistem berjembatan (endo/ekso) atau spiro untuk mengunci konformasi dan menaikkan Fsp<sup>3</sup>.</p>
<h4>Poin bahasan</h4><ul><li>Penghentian inversi kursi piperidina lewat jembatan etilen (tropana / [3.2.1] / [2.2.2]).</li><li>Pemisahan diastereomer endo vs ekso.</li><li>Sistem spiro untuk vektor ikatan 90&deg; sekaligus menaikkan kelarutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penambahan jembatan C<sub>1</sub>/C<sub>2</sub> mengunci posisi aksial/ekuatorial permanen dengan penghalang inversi &gt;120 kJ/mol (dibanding ~42 kJ/mol pada sikloheksana polos).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sisipkan jembatan 1- atau 2-karbon bila piperidina tunggal masih memiliki konformer bersaing.</li><li>2. Uji kedua diastereomer endo dan ekso.</li><li>3. Gunakan sistem spiro bila diperlukan orientasi tegak lurus dan Fsp<sup>3</sup> tinggi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Antagonis 4-fenilpiperidina (K<sub>i</sub> = 85 nM) yang dijembatani menjadi turunan tropana memberi 3&alpha;-fenil (endo) K<sub>i</sub> = 7 nM (12,1x lebih kuat) dan 3&beta;-fenil (ekso) K<sub>i</sub> = 1.100 nM (rasio diastereomer 157x). Penggantian bifenil dengan spiro[3.3]heptana menurunkan T<sub>m</sub> dari 210 &deg;C ke 128 &deg;C (kelarutan naik dari 8 ke 145 &mu;M). Latihan: Hitung &Delta;&Delta;G antara endo (7 nM) dan ekso (1.100 nM) pada 298 K.</p>
<h4>Batas Cakupan</h4><p>Membahas sistem berjembatan dan spiro dalam SAR; sintesis sikloadisi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 9B dan menuju penguncian ikatan rangkap pada Subbab 9D. Rujukan: Wermuth et al. (2015) Bagian V; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>D. Penguncian Ikatan Rangkap (Cis/Trans) dan Siklopropanasi Rantai</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemetaan sudut dihedral bioaktif rantai etilen lewat isomer alkena Z/E dan siklopropana kiral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan empat stereoisomer siklopropana (cis/trans, +/&minus;) untuk mengunci sudut dihedral rantai.</p>
<h4>Poin bahasan</h4><ul><li>Penguncian 0&deg; (Z-alkena/cis-cPr) vs 180&deg; (E-alkena/trans-cPr).</li><li>Keunggulan siklopropana dibanding alkena (bebas isomerisasi Z/E fotokimia).</li><li>Pemetaan sudut dihedral bioaktif pada analog dopamin/glutamat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ikatan (E)-alkena dan trans-siklopropana mengunci geometri <em>anti</em> (~145&deg;–180&deg;), sedangkan (Z)-alkena dan cis-siklopropana mengunci geometri <em>syn</em> (~0&deg;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti penghubung &ndash;CH<sub>2</sub>CH<sub>2</sub>&ndash; dengan pasangan E/Z atau cis/trans-siklopropana.</li><li>2. Pisahkan dan uji seluruh 4 stereoisomer siklopropana.</li><li>3. Ganti (Z)-alkena labil dengan cis-siklopropil atau pirazola 1,5-tersubstitusi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog dopamin fleksibel memiliki EC<sub>50</sub> = 220 nM. Penguncian ke siklopropana memberi trans-(1R,2S) EC<sub>50</sub> = 18 nM (12,2x lebih kuat), trans-(1S,2R) EC<sub>50</sub> = 1.900 nM, dan kedua isomer cis &gt;5.000 nM, membuktikan konformer aktif bergeometri <em>anti</em> (1R,2S). Latihan: Hitung rasio potensi antara eutomer trans-(1R,2S) dan distomer trans-(1S,2R).</p>
<h4>Batas Cakupan</h4><p>Membahas penguncian sudut dihedral dalam SAR; fotostabilitas formulasi masuk farmasetika.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9B–9C dan berlanjut ke selektivitas subtipe pada Subbab 9E. Rujukan: Silverman &amp; Holladay (2014) Bab 2; Wermuth et al. (2015) Bagian V.</p>
</details>

<details>
<summary><h3>E. Konsekuensi Pembatasan Konformasi terhadap Selektivitas Subtipe Reseptor</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemisahan afinitas dua subtipe reseptor berkerabat dengan mengunci satu konformer spesifik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang analog kaku yang mempertahankan target utama sambil menekan off-target hingga &ge;100 kali.</p>
<h4>Poin bahasan</h4><ul><li>Hipotesis multi-konformer pada ligan fleksibel (GPCR/kinase).</li><li>Penguncian konformer-1 secara otomatis meniadakan pengikatan ke reseptor off-target.</li><li>Evaluasi rasio selektivitas S<sub>A/B</sub> = K<sub>i,B</sub> / K<sub>i,A</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Selektivitas subtipe S<sub>A/B</sub> = K<sub>i,B</sub> / K<sub>i,A</sub> dapat melonjak dari ~1 menjadi &gt;300 kali bila dua subtipe mengenali konformer ligan yang berbeda.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji analog kaku (cis/trans atau regioisomer cincin) pada target utama dan off-target secara paralel.</li><li>2. Pilih analog yang menekan potensi off-target paling tajam hingga S<sub>A/B</sub> &ge; 100.</li><li>3. Perhatikan kemungkinan terbaliknya selektivitas pada isomer lain.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Amina fleksibel mengikat M<sub>1</sub> (K<sub>i</sub> = 15 nM) dan M<sub>2</sub> (20 nM; S<sub>M1/M2</sub> = 1,33). Penguncian Kaku-1 memberi K<sub>i</sub>(M<sub>1</sub>) = 12 nM dan K<sub>i</sub>(M<sub>2</sub>) = 3.600 nM (S<sub>M1/M2</sub> = 300x); Kaku-2 memberi K<sub>i</sub>(M<sub>1</sub>) = 2.400 nM dan K<sub>i</sub>(M<sub>2</sub>) = 16 nM (terbalik ke M<sub>2</sub>, S = 150x). Latihan: Hitung selisih &Delta;&Delta;G selektivitas (RT ln S<sub>M1/M2</sub>) pada 298 K untuk Kaku-1 dibanding penuntun awal.</p>
<h4>Batas Cakupan</h4><p>Membahas selektivitas subtipe berbasis konformasi dalam SAR, bukan profil keamanan in vivo.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 dan membuka Bab 10 tentang simplifikasi dan ekstensi molekuler. Rujukan: Patrick (2023) Bab 13; Wermuth et al. (2015) Bagian V.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Simplifikasi dan Ekstensi Molekuler (Molecular Dissection &amp; Extension)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi memperluas molekul ke sub-kantong tambahan maupun memangkas molekul bahan alam kompleks menjadi inti farmakofor efisien.</p>
<details>
<summary><h3>A. Ekstensi Struktur untuk Menangkap Situs Pengikatan Tambahan (Studi Kasus Morfin ke N-Fenetilmorfin)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penambahan fragmen di ujung molekul untuk menjangkau sub-kantong tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengoptimalkan panjang penghubung ekstensi dan mendeteksi pergeseran fungsi agonis ke antagonis.</p>
<h4>Poin bahasan</h4><ul><li>N-fenetilnormorfin (potensi analgesik ~14x di atas morfin).</li><li>Pergeseran ke antagonis melalui gugus N-alil (nalorfin/nalokson).</li><li>Pengendalian panjang linker (C<sub>1</sub>, C<sub>2</sub>, C<sub>3</sub>) dan pemantauan LE.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekstensi optimal menambah kontak sejauh 2–3 atom (3,0–4,5 &Aring;) dengan keuntungan ikatan &Delta;&Delta;G = &minus;6 hingga &minus;10 kJ/mol bila LE molekul akhir tetap &ge; 0,30.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji seri ekstensi berantai C<sub>1</sub> (benzil), C<sub>2</sub> (fenetil), C<sub>3</sub> (fenilpropil).</li><li>2. Pantau baik EC<sub>50</sub> maupun efikasi intrinsik E<sub>maks</sub>.</li><li>3. Hitung LE setelah penambahan atom berat (+90–120 Da).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Morfin (N-Me, N<sub>HA</sub> = 21, EC<sub>50</sub> = 140 nM, pEC<sub>50</sub> = 6,85, LE = 0,447): N-benzil (C<sub>1</sub>) melemah ke 1.400 nM, N-fenetil (C<sub>2</sub>, N<sub>HA</sub> = 28) melonjak ke 10 nM (pEC<sub>50</sub> = 8,00, 14x lebih kuat; LE = 0,391), sedangkan N-fenilpropil (C<sub>3</sub>) turun ke 180 nM. Latihan: Hitung LE untuk N-fenilpropil (N<sub>HA</sub> = 29, EC<sub>50</sub> = 180 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas ekstensi ligan non-kovalen dalam SAR; desain PROTAC dibahas di Bab 18F.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 10 dan menuju simplifikasi bahan alam pada Subbab 10B. Rujukan: Patrick (2023) Bab 13 &amp; Bab 26; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>B. Simplifikasi Molekul Bahan Alam Kompleks (Kokain ke Prokain/Lidokain; Morfin ke Petidin/Metadon)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemangkasan bertahap cincin dan pusat kiral non-esensial dari produk alam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memangkas kerangka polisiklik menjadi analog sintetis sederhana yang layak diproduksi.</p>
<h4>Poin bahasan</h4><ul><li>Diseksi bertahap: buang satu cincin/pusat kiral dalam satu waktu.</li><li>Kokain (4 pusat kiral) &rarr; prokain &rarr; lidokain (0 pusat kiral, stabil).</li><li>Morfin (5 cincin, 5 pusat kiral) &rarr; levorfanol (4 cincin) &rarr; petidin (2 cincin, 0 pusat kiral).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Simplifikasi menurunkan N<sub>HA</sub> dan jumlah pusat kiral (N<sub>kiral</sub>) untuk memangkas langkah sintesis dan menghilangkan efek samping non-esensial.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tandai seluruh cincin dan pusat stereogenik bahan alam penuntun.</li><li>2. Hapus bertahap cincin terjauh dari farmakofor inti sambil memantau aktivitas.</li><li>3. Tambahkan penyangga metil bila cincin yang dibuang sebelumnya menjaga konformasi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Morfin (5 cincin, 21 atom berat, 5 pusat kiral, EC<sub>50</sub> = 140 nM) dipangkas menjadi levorfanol (4 cincin, 19 atom berat, 3 pusat kiral, EC<sub>50</sub> = 30 nM, 4,7x lebih kuat), lalu pentazosin (3 cincin, 2 pusat kiral), hingga petidin (2 cincin, 18 atom berat, 0 pusat kiral, sintesis 3 langkah). Latihan: Jelaskan keuntungan manufaktur dari hilangnya 5 pusat kiral pada petidin dibanding morfin.</p>
<h4>Batas Cakupan</h4><p>Membahas diseksi bahan alam dalam SAR; isolasi dan elusidasi struktur tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10A dan berlanjut ke penghapusan pusat kiral pada Subbab 10C. Rujukan: Patrick (2023) Bab 13 &amp; Bab 26; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>C. Penghapusan Pusat Kiral Berlebih dan Simetrisasi Molekul</h3></summary>
<p><strong>Catatan:</strong> Memeriksa strategi menghilangkan pusat kiral yang memiliki rasio eudismik rendah (ER kurang dari 3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghapus pusat stereogenik non-esensial via simetrisasi atau cincin 1,1-tersubstitusi.</p>
<h4>Poin bahasan</h4><ul><li>Empat teknik: pembuangan cabang, simetrisasi gem-dimetil/sikloalkil, planaritas selektif, dan perpindahan ke atom N.</li><li>Ambang keputusan berdasarkan rasio eudismik (ER &le; 2,5).</li><li>Menjaga Fsp<sup>3</sup> tetap memadai lewat simetri sp<sup>3</sup>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penghapusan pusat kiral memangkas 1–3 langkah sintesis asimetris/resolusi dan menekan biaya bahan baku aktif hingga 30–50%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji kedua enantiomer murni; jika ER &le; 2,5, rancang analog akiral.</li><li>2. Ganti &ndash;CH(CH<sub>3</sub>)&ndash; dengan gem-dimetil atau 1,1-siklopropil/siklobutil (bukan ikatan rangkap datar).</li><li>3. Adopsi analog akiral bila potensi tetap dalam rentang 1,5x eutomer.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penghubung &ndash;CH(CH<sub>3</sub>)&ndash; memiliki ER = 1,4 ((R): 22 nM; (S): 31 nM). Pembuangan metil (&ndash;CH<sub>2</sub>&ndash;) melemahkan ke 48 nM, tetapi simetrisasi menjadi 1,1-siklopropil memberi IC<sub>50</sub> = 15 nM (1,47x lebih kuat dari eutomer, akiral, dan tahan metabolisme!). Latihan: Jelaskan keunggulan kelarutan simetrisasi 1,1-siklobutil dibanding penyisipan ikatan rangkap C=C.</p>
<h4>Batas Cakupan</h4><p>Membahas penghapusan pusat kiral dalam SAR, bukan teknik resolusi kiral.</p>
<h4>Keterkaitan</h4><p>Memperdalam Subbab 10B dan berlanjut ke pengendalian bobot molekul pada Subbab 10D. Rujukan: Patrick (2023) Bab 13; Di &amp; Kerns (2016) Bab 7.</p>
</details>

<details>
<summary><h3>D. Keseimbangan Bobot Molekul (MW), Kompleksitas Sintesis, dan Hukum Pengembalian Menurun</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pencegahan inflasi bobot molekul (molecular obesity) dengan mengukur Group Efficiency.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung Group Efficiency (GE) untuk menghentikan penambahan fragmen besar yang kurang efisien.</p>
<h4>Poin bahasan</h4><ul><li>Risiko MW &gt; 500 Da terhadap absorpsi oral dan klirens bilier.</li><li>Metrik Group Efficiency (GE) per atom berat yang ditambahkan.</li><li>Audit pemangkasan fragmen ber-GE rendah (&lt;0,15).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Group Efficiency (GE) = 1,37 &times; &Delta;pIC<sub>50</sub> / &Delta;N<sub>HA</sub> (kcal/mol per atom berat tambahan). Nilai sehat GE &ge; 0,25–0,30.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung GE setiap kali menambah substituen atau cincin baru.</li><li>2. Tolak penambahan besar dengan GE &lt; 0,15 yang mendorong MW mendekati 500 Da.</li><li>3. Prioritaskan modifikasi kompak ber-GE tinggi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun (MW = 360, N<sub>HA</sub> = 26, pIC<sub>50</sub> = 7,00) ditambah benzilmorfolin (+13 atom berat, MW = 535) memberi pIC<sub>50</sub> = 7,60: GE = 1,37 &times; 0,60 / 13 = 0,063 (buruk!). Penambahan 3-kloro (+1 atom, MW = 394) memberi pIC<sub>50</sub> = 7,70: GE = 1,37 &times; 0,70 / 1 = 0,959 (unggul!). Latihan: Hitung GE jika penambahan pirazol (+5 atom) menaikkan pIC<sub>50</sub> dari 6,40 menjadi 7,90.</p>
<h4>Batas Cakupan</h4><p>Membahas kontrol MW dalam optimasi penuntun; FBDD awal dibahas pada Subbab 10E.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 10C dan menuju dekonstruksi berbasis LE pada Subbab 10E. Rujukan: Di &amp; Kerns (2016) Bab 4; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>E. Ligand Efficiency (LE) dan Deconstruction untuk Mengidentifikasi Inti Farmakofor Minimum</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemecahan mundur ligan besar untuk menemukan inti pengikat ber-LE tertinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melakukan dekonstruksi bertahap dan memilih fragmen hotspot dengan LE &ge; 0,38.</p>
<h4>Poin bahasan</h4><ul><li>Protokol pemotongan cincin/ekor luar satu per satu.</li><li>Pengukuran LE sisa untuk menemukan inti hotspot.</li><li>Pembangunan ulang seri generasi kedua dari inti ber-LE tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bila pembuangan gugus luar menurunkan pIC<sub>50</sub> namun menaikkan LE keseluruhan (LE<sub>sisa</sub> &gt; LE<sub>awal</sub>), gugus luar tersebut tidak efisien.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Buat 3–4 analog terpotong dari hit besar (MW &gt; 450, LE &lt; 0,28).</li><li>2. Ukur IC<sub>50</sub> atau K<sub>d</sub> hingga kisaran mikromolar dan hitung LE.</li><li>3. Gunakan fragmen ber-LE tertinggi (&ge;0,38) sebagai inti baru.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hit H1 (N<sub>HA</sub> = 35, pIC<sub>50</sub> = 6,70) memberi LE = 0,262. Pembuangan fenil terminal menghasilkan F1 (N<sub>HA</sub> = 28, pIC<sub>50</sub> = 6,46 &rarr; LE = 0,316); pembuangan ekor ester menghasilkan F2 (N<sub>HA</sub> = 19, pIC<sub>50</sub> = 5,40 &rarr; LE = 1,37 &times; 5,40 / 19 = 0,389). F2 adalah inti hotspot ideal. Latihan: Hitung LE fragmen F3 (N<sub>HA</sub> = 14, K<sub>d</sub> = 25 &mu;M, pK<sub>d</sub> = 4,60).</p>
<h4>Batas Cakupan</h4><p>Membahas dekonstruksi berbasis LE dalam SAR; teknik biofisika NMR/SPR tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 dan membuka Bab 11 tentang keseimbangan lipofilisitas dan kelarutan. Rujukan: Patrick (2023) Bab 12; Di &amp; Kerns (2016) Bab 4.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Optimasi Akses Target: Keseimbangan Lipofilisitas dan Kelarutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi menurunkan LogP/LogD, menempelkan gugus pelarut, mengendalikan TPSA/IMHB, memecah kristalinitas, dan menyeimbangkan akses via MPO.</p>
<details>
<summary><h3>A. Modulasi LogP dan LogD7,4 melalui Substituen Polar Tanpa Merusak Ikatan Inti</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penurunan cLogP ke rentang ideal (1–3) dengan memodifikasi wilayah SAR datar yang menghadap pelarut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan LogP sebesar 1–2 unit menggunakan pengganti polar bervolume setara.</p>
<h4>Poin bahasan</h4><ul><li>Rentang optimal LogD<sub>7,4</sub> oral (1,0–3,0) dan aturan 3/75 (LogP &lt; 3, TPSA &gt; 75 &Aring;<sup>2</sup>).</li><li>Pertukaran standar: fenil &rarr; piridil (&minus;1,2), sikloheksil &rarr; THP (&minus;1,5), metil &rarr; CH<sub>2</sub>OH (&minus;1,3).</li><li>Menjaga gugus polar hanya di wilayah menghadap pelarut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan cLogP dari &gt;4,5 ke ~2,5 dan peningkatan TPSA &gt;75 &Aring;<sup>2</sup> secara drastis menurunkan risiko toksisitas praklinis dan meningkatkan LLE.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi gugus hidrofobik di wilayah SAR datar (Bab 1D).</li><li>2. Tukar dengan analog polar bervolume mirip (THP, piridina, metilsulfon).</li><li>3. Pastikan &Delta;LLE positif dan kelarutan meningkat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat awal (IC<sub>50</sub> = 12 nM, pIC<sub>50</sub> = 7,92, cLogP = 4,70, LLE = 3,22, S = 3 &mu;M) dimodifikasi di wilayah datar: sikloheksil &rarr; THP (&minus;1,55 cLogP) dan fenil &rarr; 4-piridil (&minus;1,15 cLogP), sehingga cLogP menjadi 2,00, IC<sub>50</sub> = 16 nM (pIC<sub>50</sub> = 7,80), LLE melonjak ke 5,80 (+2,58), dan S = 165 &mu;M (55x). Latihan: Hitung cLogP dan LLE baru jika isopropil (cLogP = 3,90, IC<sub>50</sub> = 20 nM) diganti &ndash;C(CH<sub>3</sub>)<sub>2</sub>OH (&Delta;cLogP = &minus;1,45, IC<sub>50</sub> = 25 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas penurunan LogP di wilayah datar; gugus pelarut terionisasi dibahas pada Subbab 11B.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 dan berlanjut ke gugus pelarut pada Subbab 11B. Rujukan: Di &amp; Kerns (2016) Bab 4 &amp; Bab 15; Patrick (2023) Bab 14.</p>
</details>

<details>
<summary><h3>B. Strategi Gugus Pelarut (Solubilizing Groups): Morfolina, Piperazina, dan Amina Tersier</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penempelan gugus siklik polar (morfolina, N-metilpiperazina) pada ekor menghadap pelarut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih gugus pelarut dengan pKa terkendali agar kelarutan naik tanpa memicu blokade hERG.</p>
<h4>Poin bahasan</h4><ul><li>Morfolina (pKa ~6,7, netral di pH 7,4, risiko hERG rendah).</li><li>N-metilpiperazina (pKa ~8,1, kelarutan garam sangat tinggi di pH asam).</li><li>Penambahan spacer 2–3 karbon antara inti aromatik dan amina pelarut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Morfolina menaikkan kelarutan netral pH 7,4 sebesar 5–20x tanpa muatan kationik berlebih, sedangkan N-metilpiperazina menaikkan kelarutan pH 5–6,5 hingga &gt;100x.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tempelkan ekor pelarut hanya pada posisi ujung yang keluar ke pelarut.</li><li>2. Pilih morfolina bila hERG sensitif; pilih N-metilpiperazina bila butuh kelarutan lambung tinggi.</li><li>3. Skrining hERG IC<sub>50</sub> (target &ge; 10 &mu;M) setelah pemasangan amina.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inti anilinokuinazolina (IC<sub>50</sub> = 8 nM, S = 1,5 &mu;M) yang ditempeli ekor 3-morfolinopropoksi di C-6 (seperti gefitinib) menaikkan kelarutan pH 7,4 ke 42 &mu;M (28x) dan pH 5,0 ke &gt;1.000 &mu;M dengan IC<sub>50</sub> = 14 nM dan hERG &gt; 30 &mu;M. Sebaliknya, dimetilaminopropoksi (pKa = 9,6) menjatuhkan hERG ke 1,8 &mu;M. Latihan: Hitung f<sub>BH+</sub> pada pH 7,4 untuk morfolina (pKa = 6,7) vs dimetilaminopropoksi (pKa = 9,6).</p>
<h4>Batas Cakupan</h4><p>Membahas gugus pelarut dalam SAR; teknik garam farmasetik tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 11A dan menuju kontrol TPSA/IMHB pada Subbab 11C. Rujukan: Patrick (2023) Bab 22; Di &amp; Kerns (2016) Bab 7.</p>
</details>

<details>
<summary><h3>C. Pengaruh TPSA, Jumlah HBD/HBA, dan Ikatan Hidrogen Intramolekuler (IMHB)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa batas TPSA dan HBD serta penyembunyian polaritas lewat ikatan hidrogen intramolekuler (efek bunglon).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan TPSA/HBD dan merancang IMHB cincin semu 5- atau 6-anggota untuk meloloskan molekul menembus membran.</p>
<h4>Poin bahasan</h4><ul><li>Batas empiris: oral TPSA &le; 140 &Aring;<sup>2</sup> (HBD &le; 5); SSP TPSA &le; 70–90 &Aring;<sup>2</sup> (HBD &le; 2).</li><li>Penghapusan HBD non-esensial lewat N-metilasi amida.</li><li>Pembentukan IMHB (cincin 5/6-anggota) untuk menurunkan ePSA di fase lipid.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Satu IMHB cincin 6-anggota menurunkan TPSA terpapar (ePSA) di fase membran sebesar 15–25 &Aring;<sup>2</sup> dan menekan energi desolvasi HBD.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tandai molekul dengan HBD &ge; 4 atau TPSA &gt; 120 &Aring;<sup>2</sup>.</li><li>2. Uji N-metilasi pada N&ndash;H non-esensial atau posisikan akseptor N/O pada jarak 5–6 ikatan untuk membentuk IMHB.</li><li>3. Ukur Caco-2 A&rarr;B dan rasio efluks P-gp (target ER &le; 2,5).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Peptidomimetik (TPSA = 132 &Aring;<sup>2</sup>, 4 HBD, P<sub>app</sub> = 0,6 &times; 10<sup>&minus;6</sup> cm/s, P-gp ER = 18) dimodifikasi dengan memindahkan N piridina ke posisi orto terhadap NH amida membentuk IMHB 6-anggota: ePSA turun ke 104 &Aring;<sup>2</sup>, P<sub>app</sub> naik 13x ke 7,8 &times; 10<sup>&minus;6</sup> cm/s, dan P-gp ER turun ke 1,9. Latihan: Hitung TPSA baru molekul (awal 98 &Aring;<sup>2</sup>, 3 HBD) setelah satu N&ndash;H amida sekunder di-N-metilasi (&minus;12 &Aring;<sup>2</sup>).</p>
<h4>Batas Cakupan</h4><p>Membahas TPSA, HBD, dan IMHB dalam SAR; kalkulasi ePSA komputasi masuk Buku 30.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 11B dan menuju pemecahan kristalinitas pada Subbab 11D. Rujukan: Di &amp; Kerns (2016) Bab 8 &amp; Bab 9; Wermuth et al. (2015) Bagian VI.</p>
</details>

<details>
<summary><h3>D. Pemecahan Kristalinitas Padatan melalui Gangguan Simetri dan Penambahan Karakter sp3</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelarutan rendah akibat energi kisi kristal tinggi ('brick dust') dan cara mematahkannya via SAR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan 'brick dust' dari 'grease ball' dan merancang gangguan simetri penurun T<sub>m</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Pembedaan 'grease ball' (cLogP &gt; 4,5, T<sub>m</sub> &lt; 150 &deg;C) vs 'brick dust' (cLogP &lt; 3,0, T<sub>m</sub> &gt; 220 &deg;C).</li><li>Empat trik pemecah kristal: pelintiran orto, karakter sp<sup>3</sup>, penghilangan simetri, dan pemutusan H-bond antarmolekul.</li><li>Verifikasi penurunan T<sub>m</sub> via DSC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Menurut Yalkowsky, penurunan titik leleh T<sub>m</sub> sebesar 100 &deg;C menaikkan kelarutan termodinamik sebesar 10 kali (+1,0 log S) pada cLogP tetap.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ukur T<sub>m</sub> dan cLogP; jika cLogP &le; 3,0 namun T<sub>m</sub> &gt; 210 &deg;C, diagnosis sebagai 'brick dust'.</li><li>2. Introduksikan substituen asimetris orto atau cincin 3D jenuh/spiro.</li><li>3. Ukur ulang T<sub>m</sub> dan kelarutan air pH 7,4.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog planar simetris (cLogP = 2,10, T<sub>m</sub> = 285 &deg;C, S = 2,5 &mu;M) diberi satu metil asimetris C-2 (cLogP = 2,45): T<sub>m</sub> anjlok ke 165 &deg;C (&Delta;T<sub>m</sub> = &minus;120 &deg;C). Efek Yalkowsky bersih: +1,20 &minus; 0,35 = +0,85 log S, dan kelarutan aktual naik 18x ke 45 &mu;M. Latihan: Klasifikasikan senyawa dengan cLogP = 4,80 dan T<sub>m</sub> = 118 &deg;C serta tentukan strategi utamanya.</p>
<h4>Batas Cakupan</h4><p>Membahas pemecahan kisi kristal via modifikasi struktur SAR; kokristal formulasi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 11C dan menuju integrasi MPO pada Subbab 11E. Rujukan: Di &amp; Kerns (2016) Bab 7; Wermuth et al. (2015) Bagian VI.</p>
</details>

<details>
<summary><h3>E. Kompromi Permeabilitas vs Kelarutan: Pemanfaatan MPO (Multi-Parameter Optimization) dalam Akses Target</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan cLogP, cLogD, MW, TPSA, HBD, dan pKa ke dalam satu skor MPO.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung skor CNS MPO untuk mendiagnosis hambatan akses target dan menentukan kapan beralih ke pro-obat.</p>
<h4>Poin bahasan</h4><ul><li>Zona ideal oral: cLogP 1,5–3,2, TPSA 60–110 &Aring;<sup>2</sup>, MW &lt; 450, S &ge; 50 &mu;M.</li><li>Skor CNS MPO (0–6; target &ge; 4,0) dari 6 komponen fisikokimia.</li><li>Batas kapan optimasi analog buntu dan harus beralih ke pro-obat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CNS MPO menjumlahkan skor (0–1) untuk cLogP, cLogD<sub>7,4</sub>, MW, TPSA, HBD, dan pKa basa; skor &ge; 4,0 berkorelasi dengan kesuksesan penetrasi SSP yang baik.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung keenam skor komponen (1,0 pada zona ideal, turun linier ke 0 di batas luar).</li><li>2. Perbaiki komponen dengan skor terendah terlebih dahulu.</li><li>3. Alihkan ke desain pro-obat (Bab 12) bila gugus polar penyebab kegagalan tidak bisa dihapus.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat SSP: cLogP = 3,0 (1,0), cLogD = 2,0 (1,0), MW = 360 (1,0), TPSA = 65 (1,0), HBD = 2 ((4&minus;2)/4 = 0,50), pKa = 9,0 ((10&minus;9)/2 = 0,50) &rarr; MPO = 5,00 (unggul). Kenaikan MW ke 430 (0,50), cLogP ke 4,5 (0,25), cLogD ke 3,5 (0,25) menjatuhkan MPO ke 3,00. Latihan: Hitung skor CNS MPO total jika komponennya: cLogP (0,50), cLogD (0,50), MW (1,0), TPSA (1,0), HBD (0,75), pKa (1,0).</p>
<h4>Batas Cakupan</h4><p>Membahas metrik MPO dalam SAR; sistem penghantaran nanoteknologi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 dan membuka Bab 12 tentang pro-obat pembawa. Rujukan: Di &amp; Kerns (2016) Bab 15; Patrick (2023) Bab 14.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Strategi Pro-Obat (Prodrug) Pembawa (Carrier-Linked)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas desain pro-obat pembawa sementara (ester, fosfat, karbamat, asam amino, dan codrug) untuk mengatasi hambatan permeabilitas atau kelarutan.</p>
<details>
<summary><h3>A. Konsep Dasar Pro-Obat Pembawa (Carrier Prodrug) dan Syarat Kinetika Pelepasan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa struktur tripartit pro-obat pembawa dan keseimbangan stabilitas saluran cerna vs konversi cepat di darah/hati.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung bioavailabilitas bersih obat induk dari fraksi absorpsi dan fraksi konversi pro-obat.</p>
<h4>Poin bahasan</h4><ul><li>Prasyarat ganda: stabil di lambung/usus (t<sub>1/2</sub> &gt; 2 jam), terkonversi cepat pasca-absorpsi (t<sub>1/2</sub> &lt; 15–30 menit).</li><li>Pemilihan gugus pegangan (&ndash;OH, &ndash;COOH, &ndash;NH<sub>2</sub>) dan promoiety aman.</li><li>Pembedaan pro-obat pembawa dari bioprekursor (Bab 13).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Bioavailabilitas bersih obat aktif F<sub>bersih</sub> = F<sub>absorpsi,pro-obat</sub> &times; f<sub>konversi</sub>, dengan f<sub>konversi</sub> fraksi pro-obat yang melepaskan obat induk di lintasan pertama/darah.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pastikan hambatan permeabilitas/kelarutan obat induk tidak terpecahkan oleh bioisoster biasa.</li><li>2. Pilih promoiety non-toksik yang menetralkan hambatan utama.</li><li>3. Uji stabilitas di SGF/SIF serta laju konversi di S9 hati dan darah manusia.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Obat karboksilat memiliki F = 4%. Pro-obat etil ester stabil di SIF (t<sub>1/2</sub> = 320 menit), terabsorpsi dengan F<sub>abs</sub> = 65%, lalu terkonversi oleh esterase hati dengan f<sub>konversi</sub> = 0,85: F<sub>bersih</sub> = 0,65 &times; 0,85 = 55,3% (naik 13,8x dibanding obat induk!). Latihan: Hitung F<sub>bersih</sub> jika pro-obat terabsorpsi 72% di usus dan 75% terkonversi menjadi obat induk.</p>
<h4>Batas Cakupan</h4><p>Membahas desain dasar pro-obat pembawa; pemodelan PK kompartemen ganda masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 11E ke pro-obat ester pada Subbab 12B. Rujukan: Wermuth et al. (2015) Bab 28; Silverman &amp; Holladay (2014) Bab 9.</p>
</details>

<details>
<summary><h3>B. Pro-Obat Ester untuk Peningkatan Permeabilitas Oral (Enalapril, Oseltamivir, Adefovir Dipivoksil)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ester sederhana serta spacer asiloksimetil (POM/POC) untuk menutupi muatan negatif karboksilat dan fosfonat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih antara etil ester dan ester ganda POM/POC/medoksomil saat menghadapi halangan sterik.</p>
<h4>Poin bahasan</h4><ul><li>Esterifikasi &ndash;COOH pada enalaprilat &rarr; enalapril dan oseltamivir.</li><li>Masalah halangan sterik pada fosfonat atau asam terhalang.</li><li>Solusi jembatan ganda POM/POC dan medoksomil (pemotongan terminal memicu eliminasi spontan).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada ester POM/POC (R&ndash;COO&ndash;CH<sub>2</sub>&ndash;OCO&ndash;R'), esterase memotong ujung luar yang mudah diakses, memicu pelepasan spontan obat induk R&ndash;COOH.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji etil/isopropil ester terlebih dahulu untuk &ndash;COOH tak terhalang.</li><li>2. Beralih ke spacer POM, POC, atau medoksomil bila ester biasa gagal terhidrolisis (t<sub>1/2</sub> &gt; 120 menit).</li><li>3. Gunakan bis-POC/POM atau ProTide untuk menutupi muatan &minus;2 fosfonat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enalaprilat (di-asam) ber-F oral hanya 3%. Etil ester tunggalnya (enalapril) terabsorpsi ~60% dan terhidrolisis di hati menghasilkan F bersih enalaprilat ~40% (naik &gt;13x). Pada adefovir (F &lt; 12%), bis-POM (adefovir dipivoksil) menaikkan F oral hingga 59%. Latihan: Jelaskan mengapa spacer &ndash;CH<sub>2</sub>&ndash; pada POC mempercepat hidrolisis pada asam terhalang sterik.</p>
<h4>Batas Cakupan</h4><p>Membahas pro-obat ester peningkat permeabilitas; pro-obat kelarutan dibahas pada Subbab 12C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 12A menuju pro-obat fosfat pada Subbab 12C. Rujukan: Patrick (2023) Bab 14 &amp; Case Study 2; Wermuth et al. (2015) Bab 28.</p>
</details>

<details>
<summary><h3>C. Pro-Obat Fosfat dan Suksinat untuk Peningkatan Kelarutan Intravena dan Oral</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemasangan gugus fosfat atau fosfonoksimetil pada obat sukar larut untuk sediaan injeksi IV maupun disolusi oral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih fosfat langsung vs fosfonoksimetil berdasarkan halangan sterik gugus pegangan serta memverifikasi aktivasi oleh alkali fosfatase.</p>
<h4>Poin bahasan</h4><ul><li>Mono-ester fosfat (&ndash;OPO<sub>3</sub>Na<sub>2</sub>) pada alkohol/fenol (fosamprenavir).</li><li>Jembatan fosfonoksimetil (&ndash;CH<sub>2</sub>OPO<sub>3</sub>Na<sub>2</sub>) untuk alkohol tersier atau NH imida (fosphenytoin).</li><li>Kestabilan botol infus pH 7–8 yang jauh lebih unggul dibanding hemisuksinat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Satu gugus dianionik fosfat menurunkan LogD<sub>7,4</sub> 3–4 unit dan melesatkan kelarutan air menjadi &gt;50–140 mg/mL, lalu dipotong cepat oleh alkali fosfatase (ALP) endotel/usus.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sintesis mono-ester fosfat (atau fosfonoksimetil untuk OH tersier/NH) bila kelarutan &lt;10 &mu;g/mL.</li><li>2. Uji stabilitas larutan pH 7,4 pada 40 &deg;C untuk masa simpan infus.</li><li>3. Uji konversi cepat oleh ALP (target t<sub>1/2</sub> plasma &lt; 10–15 menit).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Fenitoin hanya larut ~20 &mu;g/mL. Fosphenytoin (jembatan &ndash;CH<sub>2</sub>OPO<sub>3</sub>Na<sub>2</sub>) larut &gt;140 mg/mL (naik 7.000x!) dan dikonversi ALP darah dengan t<sub>1/2</sub> = 8–15 menit. Fosamprenavir menaikkan kelarutan amprenavir dari 0,04 mg/mL ke ~40 mg/mL. Latihan: Hitung rasio peningkatan kelarutan amprenavir &rarr; fosamprenavir.</p>
<h4>Batas Cakupan</h4><p>Membahas desain kimia pro-obat fosfat dalam SAR; formulasi sediaan infus masuk farmasetika.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 12B dan menuju pro-obat pelepasan terkendali pada Subbab 12D. Rujukan: Wermuth et al. (2015) Bab 28; Di &amp; Kerns (2016) Bab 14.</p>
</details>

<details>
<summary><h3>D. Pro-Obat Karbamat, Amida, dan Enzim-Spesifik untuk Pelepasan Terkendali (Irinotecan, Lisdexamfetamine)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pro-obat pembajak transporter usus PepT1 serta pro-obat karbamat/lisin untuk pelepasan lambat dan pencegahan penyalahgunaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang valil ester substrat PepT1, karbamat pelepasan lambat, serta konjugat L-lisin amida.</p>
<h4>Poin bahasan</h4><ul><li>Valasiklovir: L-valil ester yang diangkut aktif oleh transporter dipeptida PepT1 usus.</li><li>Karbamat (bambuterol, irinotecan) dengan hidrolisis 100–1.000x lebih lambat dari ester.</li><li>Lisdeksamfetamin: L-lisin amida yang hanya aktif setelah absorpsi oral (anti-penyalahgunaan injeksi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Konjugasi L-valin meningkatkan permeabilitas usus via PepT1 sebesar 3–5x sehingga bioavailabilitas oral asiklovir melonjak dari ~15–20% menjadi 54%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Gunakan L-valil ester pada &ndash;OH obat polar untuk memanfaatkan transpor aktif PepT1.</li><li>2. Gunakan karbamat atau ester dekanoat/palmitat bila dibutuhkan pelepasan diperpanjang.</li><li>3. Gunakan konjugat L-lisin amida untuk mencegah aktivasi cepat saat disuntikkan/dihirup.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Valasiklovir menaikkan F oral asiklovir dari 18% menjadi 54% (3x lipat) lewat PepT1 dan hidrolisis lintasan pertama oleh BPHL. Pada bambuterol, gugus bis-dimetilkarbamat memperpanjang durasi kerja terbutalin dari 4–6 jam menjadi 24 jam. Latihan: Jelaskan mengapa lisdeksamfetamin aman dari penyalahgunaan injeksi langsung dibanding ester amfetamin.</p>
<h4>Batas Cakupan</h4><p>Membahas pro-obat transporter, karbamat, dan lisin-amida; aspek regulasi narkotika tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 12A–12C dan menuju codrug pada Subbab 12E. Rujukan: Silverman &amp; Holladay (2014) Bab 9; Wermuth et al. (2015) Bab 28.</p>
</details>

<details>
<summary><h3>E. Pro-Obat Ganda (Codrug / Mutual Prodrug) dan Jembatan Pemisah Diri (Self-Immolative Linkers)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggabungan dua obat sinergis dalam rasio 1:1 dan penggunaan spacer eliminasi 1,6 (PABC).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang codrug tanpa promoiety inert dan memahami pelepasan obat oleh spacer <em>self-immolative</em>.</p>
<h4>Poin bahasan</h4><ul><li>Codrug 1:1: sulfasalazin (5-ASA + sulfapiridina) dan sultamisilin (ampisilin + sulbaktam).</li><li>Syarat kecocokan dosis stoikiometris 1:1 kedua obat.</li><li>Spacer PABC (eliminasi 1,6) untuk membebaskan enzim pemotong dari halangan sterik obat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Sultamisilin menyambung ampisilin dan sulbaktam via jembatan metilen diester 1:1, menaikkan bioavailabilitas oral keduanya dari &lt;30% menjadi &gt;80%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pastikan dua obat A dan B bekerja sinergis pada dosis molar setara (1:1).</li><li>2. Sambungkan melalui jembatan diester langsung atau sisipkan spacer PABC bila obat terlalu meruah.</li><li>3. Verifikasi pelepasan simultan A dan B tanpa zat antara toksik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada sultamisilin (MW = 594 Da), hidrolisis di usus melepaskan ampisilin dan sulbaktam dalam rasio 1:1 tepat di vena porta dengan F &gt; 80%. Latihan: Jika codrug (MW = 600 Da) melepas Obat A (MW = 320 Da) dan Obat B (MW = 250 Da) pada konversi 100%, hitung massa Obat A dan B dari 600 mg codrug.</p>
<h4>Batas Cakupan</h4><p>Membahas codrug dan spacer <em>self-immolative</em> dalam SAR; ADC penuh dibahas pada Bab 13C.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 dan membuka Bab 13 tentang bioprekursor dan pro-obat bertarget. Rujukan: Wermuth et al. (2015) Bab 28; Patrick (2023) Bab 14.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Strategi Bioprekursor dan Pro-Obat Bertarget</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bioprekursor aktivasi redoks dan gradien pH, pro-obat bertarget jaringan/tumor (ADEPT, ADC), keamanan promoiety, serta translasi antarspesies.</p>
<details>
<summary><h3>A. Bioprekursor Aktivasi Oksidatif dan Reduktif (Klopidogrel, Nabumeton, Metronidazol)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pro-obat tanpa promoiety yang diaktifkan melalui oksidasi CYP450 atau reduksi jaringan hipoksia.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi bioaktivasi bioprekursor dan menilai risiko variasi genetik enzim aktivator.</p>
<h4>Poin bahasan</h4><ul><li>Bioprekursor oksidatif: nabumeton (&beta;-oksidasi &rarr; 6-MNA) dan klopidogrel (CYP2C19 &rarr; tiol aktif).</li><li>Bioprekursor reduktif: sulindak (sulfoksida &rarr; sulfida) dan metronidazol (reduksi nitro).</li><li>Risiko polimorfisme enzim aktivator (misal CYP2C19).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi aktivasi bersih f<sub>aktif</sub> = CL<sub>bioaktivasi</sub> / (CL<sub>bioaktivasi</sub> + CL<sub>inaktivasi</sub>), tanpa penambahan bobot molekul promoiety.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ubah gugus aktif iritan/labil (misal &ndash;COOH atau sulfida) menjadi prekursor redoks stabil.</li><li>2. Pastikan prekursor inaktif di saluran cerna namun mudah terkonversi pasca-absorpsi.</li><li>3. Periksa variasi genetik enzim aktivator pada populasi manusia.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sulindak sulfoksida tidak aktif di lambung (IC<sub>50</sub> COX &gt; 50.000 nM), lalu direduksi menjadi sulindak sulfida aktif (IC<sub>50</sub> = 250 nM, &gt;200x lebih poten). Pada klopidogrel, ~85% diinaktivasi esterase CES1 dan ~15% teraktivasi via CYP2C19. Latihan: Hitung f<sub>aktif</sub> jika CL<sub>bioaktivasi</sub> = 12 mL/menit/kg dan CL<sub>inaktivasi</sub> = 48 mL/menit/kg.</p>
<h4>Batas Cakupan</h4><p>Membahas desain bioprekursor redoks dalam SAR; kinetika CYP detail masuk Buku 32.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 12 dan menuju aktivasi berbasis gradien pH pada Subbab 13B. Rujukan: Wermuth et al. (2015) Bab 28; Silverman &amp; Holladay (2014) Bab 9.</p>
</details>

<details>
<summary><h3>B. Aktivasi Berbasis Gradien pH dan Lingkungan Mikro (Omeprazol dan Penjebakan Asam)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penumpukan berbasis gradien pH (ion trapping) dan penataan ulang terpicu asam pada penghambat pompa proton.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung rasio akumulasi kompartemen asam dan memilih pKa basa pembidik yang tepat.</p>
<h4>Poin bahasan</h4><ul><li><em>Ion trapping</em>: basa lemah pKa ~4,0 menembus sel netral lalu terperangkap di kanalikuli pH 1,0.</li><li>Penataan ulang Smiles omeprazol menjadi sulfenamida pengikat kovalen Cys813.</li><li>Kestabilan tinggi di darah (pH 7,4) yang meminimalkan efek samping sistemik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio akumulasi R = (1 + 10<sup>pKa &minus; pH_asam</sup>) / (1 + 10<sup>pKa &minus; pH_plasma</sup>). Untuk pKa = 4,0 di pH 1,0 vs 7,4, R &asymp; 1.001 kali.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Atur pKa pembidik ke 4,0–5,5 agar tetap netral di darah pH 7,4 (&gt;98% netral).</li><li>2. Pasang pemicu reaksi kimia yang hanya berlangsung cepat pada pH &lt; 4,5.</li><li>3. Verifikasi t<sub>1/2</sub> stabilitas pH 7,4 (&gt;24 jam) vs aktivasi pH 1–2 (&lt;5 menit).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Omeprazol (pKa = 4,0) berada 99,96% dalam bentuk netral di darah pH 7,4 (t<sub>1/2</sub> &gt; 24 jam). Di kanalikuli lambung (pH 1,0), R &asymp; 1.001x dan teraktivasi menjadi sulfenamida dengan t<sub>1/2</sub> ~2 menit. Latihan: Hitung rasio R di lisosom (pH 5,0) vs sitosol (pH 7,2) untuk basa lemah ber-pKa = 6,0.</p>
<h4>Batas Cakupan</h4><p>Membahas aktivasi pH dalam SAR; formulasi salut enterik masuk ilmu farmasetika.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 13A menuju konjugat antibodi-obat pada Subbab 13C. Rujukan: Patrick (2023) Bab 27; Roche et al. (2020) Bab 26.</p>
</details>

<details>
<summary><h3>C. Pro-Obat Bertarget Enzim Jaringan, ADEPT, dan Konjugat Antibodi–Obat (ADC)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa desain tripartit ADC (Antibodi + Linker + Payload) untuk menyalurkan agen sitotoksik sub-nanomolar ke tumor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih jenis <em>linker</em> (cleavable vs non-cleavable) dan menghitung beban muatan <em>payload</em> berdasarkan DAR.</p>
<h4>Poin bahasan</h4><ul><li>ADEPT dan pemanfaatan enzim lisosom tumor (katepsin B).</li><li>Anatomi ADC: antibodi + <em>linker</em> (Val-Cit-PABC vs thioether SMCC) + <em>payload</em> (IC<sub>50</sub> &lt; 0,5 nM).</li><li>Kontrol DAR (2–8) dan hidrofilisitas linker untuk mencegah agregasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DAR = mol <em>payload</em> / mol antibodi. Linker wajib memiliki t<sub>1/2,plasma</sub> &gt; 7 hari agar <em>payload</em> sub-nanomolar tidak bocor di sirkulasi darah.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Gunakan <em>payload</em> dengan IC<sub>50</sub> 0,01–0,5 nM karena densitas antigen tumor terbatas.</li><li>2. Pilih Val-Cit-PABC bila dibutuhkan efek <em>bystander</em>, atau SMCC bila target homogen.</li><li>3. Jaga DAR dan polaritas linker agar klirens antibodi tidak dipercepat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>ADC (MW antibodi 150.000 Da, DAR = 4, <em>payload</em> MW = 750 Da) pada dosis 252 mg mengandung 1,68 &mu;mol antibodi dan 6,72 &mu;mol (5,04 mg) <em>payload</em>. Kebocoran 5% saja melepas 0,25 mg toksin bebas di darah. Latihan: Hitung massa total <em>payload</em> (MW = 1.034 Da) dalam 200 mg ADC (MW antibodi = 148.000 Da) dengan DAR = 8.</p>
<h4>Batas Cakupan</h4><p>Membahas desain kimia linker/payload ADC; rekayasa antibodi masuk bioteknologi.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab 13B menuju keamanan promoiety pada Subbab 13D. Rujukan: Silverman &amp; Holladay (2014) Bab 9; Patrick (2023) Bab 23.</p>
</details>

<details>
<summary><h3>D. Keamanan Gugus Pelepas (Promoiety) dan Produk Samping Dekomposisi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa beban stoikiometris produk samping yang dilepaskan bersama obat induk saat aktivasi pro-obat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit massa harian promoiety/spacer untuk menghindari toksisitas kronis seperti deplesi karnitin.</p>
<h4>Poin bahasan</h4><ul><li>Audit reaksi pemutusan penuh (obat + promoiety + produk spacer).</li><li>Risiko asam pivalat (POM) pada deplesi L-karnitin terapi jangka panjang.</li><li>Alternatif ultra-aman: karbonat POC (melepas CO<sub>2</sub> + isopropanol) dan L-asam amino.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Massa<sub>samping</sub> = (Dosis_mg / MW<sub>pro</sub>) &times; n<sub>ekuivalen</sub> &times; MW<sub>samping</sub>. Beban asam pivalat &gt;500 mg/hari kronis berisiko menguras karnitin.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tulis stoikiometri lengkap pemecahan pro-obat hingga produk akhir.</li><li>2. Hitung beban harian (mg/hari) tiap produk samping pada dosis maksimum.</li><li>3. Ganti POM dengan POC atau ester etil bila dipakai kronis.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pro-obat POM (MW = 520 Da, dosis 1.040 mg/hari = 2,0 mmol/hari) melepas 2,0 &times; 102 = 204 mg/hari asam pivalat dan 2,0 &times; 30 = 60 mg/hari formaldehida. Penukaran ke POC melepas CO<sub>2</sub> (88 mg) dan isopropanol (120 mg), bebas risiko karnitin. Latihan: Hitung massa formaldehida (MW = 30 Da) dari 750 mg fosphenytoin (MW = 406 Da).</p>
<h4>Batas Cakupan</h4><p>Membahas keamanan kimia promoiety; uji toksikologi regulatori lengkap tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 13C dan menuju jebakan translasi antarspesies pada Subbab 13E. Rujukan: Wermuth et al. (2015) Bab 28; Di &amp; Kerns (2016) Bab 14.</p>
</details>

<details>
<summary><h3>E. Kegagalan Penerjemahan Pro-Obat Antarspesies (Tikus vs Anjing vs Manusia)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa perbedaan aktivitas karboksilesterase plasma hewan pengerat vs manusia dalam uji pro-obat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun protokol uji konversi lintas matriks (plasma &amp; S9 manusia vs tikus) agar tidak tertipu hasil praklinis palsu.</p>
<h4>Poin bahasan</h4><ul><li>Plasma tikus kaya karboksilesterase terlarut (CES1c), sedangkan plasma manusia hampir nihil CES.</li><li>Perangkap umum: ester aktif di darah tikus tetapi beredar utuh di darah manusia.</li><li>Wajib menguji S9 hati/usus manusia serta darah utuh manusia sejak awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Laju hidrolisis ester di plasma tikus bisa 50–500x lebih cepat dari plasma manusia (t<sub>1/2,tikus</sub> = 2 menit vs t<sub>1/2,manusia</sub> &gt; 240 menit).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Uji pro-obat di 4 matriks: plasma tikus, plasma manusia, S9 hati tikus, S9 hati manusia.</li><li>2. Untuk rute oral, pastikan aktivasi cepat di S9 hati/usus manusia (t<sub>1/2</sub> &lt; 20 menit).</li><li>3. Untuk rute IV, gunakan fosfat (ALP darah manusia) atau karbonat substrat paraoksonase.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pro-obat ester memiliki t<sub>1/2</sub> = 1,5 menit di plasma tikus, namun t<sub>1/2</sub> = 380 menit di plasma manusia dan t<sub>1/2</sub> = 8 menit di S9 hati manusia. Artinya ia layak untuk oral (aktivasi hati manusia) tetapi tidak untuk IV cepat. Latihan: Jelaskan risiko jika tim hanya mengukur kadar obat induk di darah tikus setelah dosis oral.</p>
<h4>Batas Cakupan</h4><p>Membahas translasi pro-obat dalam SAR praklinis; <em>allometric scaling</em> masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka Bab 14 tentang blokade metabolik dan toksikofor. Rujukan: Di &amp; Kerns (2016) Bab 14; Wermuth et al. (2015) Bab 28.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Pemblokiran Metabolik dan Penghindaran Toksikofor dalam SAR</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemetaan titik lunak metabolik, efek isotop deuterium, penghapusan toksikofor reaktif, serta mitigasi inhibisi CYP450 dan kanal hERG.</p>
<details>
<summary><h3>A. Identifikasi Titik Lunak Metabolik (Metabolic Soft Spots) dan Pemblokiran C&ndash;H</h3></summary>
<p><strong>Catatan:</strong> Memeriksa 5 titik lunak utama serangan CYP450 dan teknik pemblokiran memakai F, CF<sub>3</sub>, atau siklopropil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung penurunan CL<sub>int</sub> dari waktu paruh mikrosomal setelah memblokir titik lunak.</p>
<h4>Poin bahasan</h4><ul><li>5 titik lunak: aril kaya elektron, metil benzilik, N/O-metil, karbon &omega;-1, dan tiofena/furan.</li><li>Pemblokiran langsung dengan F, Cl, CF<sub>3</sub>, atau N-siklopropil.</li><li>Penurunan cLogP global untuk menurunkan afinitas CYP450.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CL<sub>int</sub> = ln(2) / (t<sub>1/2</sub> &times; C<sub>protein</sub>). Memperpanjang t<sub>1/2</sub> dari 10 ke 60 menit menurunkan CL<sub>int</sub> sebesar 83,3%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Identifikasi metabolit utama (MetID) di hepatosit manusia.</li><li>2. Blokir posisi rentan dengan F/CF<sub>3</sub> atau ganti OCH<sub>3</sub> &rarr; OCF<sub>3</sub>.</li><li>3. Targetkan CL<sub>int</sub> hepatosit &le; 15–20 &mu;L/menit/10<sup>6</sup> sel.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun A (HLM CL<sub>int</sub> = 96 &mu;L/menit/mg, t<sub>1/2</sub> = 7,2 menit) diblokir dengan 4-F (CL<sub>int</sub> = 42) lalu OCH<sub>3</sub> &rarr; OCF<sub>3</sub> (CL<sub>int</sub> = 11 &mu;L/menit/mg, t<sub>1/2</sub> = 63 menit; turun 88,5%) dengan IC<sub>50</sub> = 14 nM. Latihan: Hitung CL<sub>int</sub> senyawa dengan t<sub>1/2</sub> = 18 menit pada protein 0,5 mg/mL, lalu hitung t<sub>1/2</sub> baru bila CL<sub>int</sub> turun 75%.</p>
<h4>Batas Cakupan</h4><p>Membahas pemblokiran titik lunak dalam SAR; mekanisme siklus katalitik CYP masuk Buku 32.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 14 dan menuju DKIE serta <em>metabolic switching</em> pada Subbab 14B. Rujukan: Silverman &amp; Holladay (2014) Bab 8; Di &amp; Kerns (2016) Bab 11.</p>
</details>

<details>
<summary><h3>B. Efek Isotop Deuterium Kinetik (DKIE) dan Fenomena Metabolic Switching</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggantian H dengan D untuk memperlambat pemutusan C&ndash;H serta risiko pengalihan serangan ke jalur lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak bersih DKIE terhadap waktu paruh ketika terjadi atau tidak terjadi <em>metabolic switching</em>.</p>
<h4>Poin bahasan</h4><ul><li>DKIE pada N/O-CD<sub>3</sub> (contoh klinis deutetrabenazin).</li><li>Redaman faktor komitmen katalisis (C<sub>f</sub>) pada enzim CYP450.</li><li><em>Metabolic switching</em>: pemblokiran satu jalur mempercepat jalur alternatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>k<sub>total</sub> = k<sub>1</sub> + k<sub>2</sub> dan t<sub>1/2</sub> = ln(2) / k<sub>total</sub>. Bila k<sub>1</sub> melambat tetapi k<sub>2</sub> naik (<em>switching</em>), t<sub>1/2</sub> hampir tidak memanjang.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Terapkan &ndash;CD<sub>3</sub> hanya pada kandidat teroptimasi dengan 1 jalur oksidasi dominan.</li><li>2. Pantau rasio metabolit baru (MetID) untuk mendeteksi <em>switching</em>.</li><li>3. Turunkan cLogP bila <em>switching</em> membatalkan efek deuterium.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jalur 1 (k<sub>1</sub> = 0,08 menit<sup>&minus;1</sup>) + Jalur 2 (k<sub>2</sub> = 0,02) memberi k<sub>total</sub> = 0,10 (t<sub>1/2</sub> = 6,9 menit). Deuterium menurunkan k<sub>1</sub> 4x menjadi 0,02: tanpa <em>switching</em> k<sub>total</sub> = 0,04 (t<sub>1/2</sub> = 17,3 menit, naik 2,5x); bila terjadi <em>switching</em> sehingga k<sub>2</sub> naik ke 0,06, t<sub>1/2</sub> hanya 8,7 menit. Latihan: Hitung persentase kenaikan t<sub>1/2</sub> jika k<sub>1</sub> (0,09) turun 3x sedangkan k<sub>2</sub> tetap 0,01.</p>
<h4>Batas Cakupan</h4><p>Membahas DKIE dan <em>switching</em> dalam SAR; sintesis reagen deuterasi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 14A dan menuju penghindaran toksikofor pada Subbab 14C. Rujukan: Di &amp; Kerns (2016) Bab 11; Wermuth et al. (2015) Bagian IV.</p>
</details>

<details>
<summary><h3>C. Penghindaran Toksikofor: Anilina, Nitroaromatik, Kuinon, dan Adduk Glutation (GSH)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa gugus peringatan struktural penghasil metabolit elektrofilik reaktif dan cara menggantinya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuang motif anilina, nitroaromatik, dan katekol menggunakan bioisoster non-mutagenik.</p>
<h4>Poin bahasan</h4><ul><li>Anilina primer &amp; p-aminofenol (kuinon imina/nitroso, uji Ames positif).</li><li>Nitroaromatik, furan, dan tiofena tak terhalang (adduk GSH).</li><li>Substitusi aman: anilina &rarr; aminopiridina; nitro &rarr; nitril/sulfon/CF<sub>3</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pembentukan metabolit reaktif dipantau melalui penangkapan glutation (GSH) dan uji ikatan kovalen hepatosit (&lt;50 pmol eq/mg protein aman).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Audit struktur terhadap daftar <em>structural alerts</em> klasik.</li><li>2. Ganti anilina dengan 2-aminopiridina atau pasang EWG kuat; ganti &ndash;NO<sub>2</sub> dengan &ndash;CN/&ndash;CF<sub>3</sub>.</li><li>3. Verifikasi dengan uji mini-Ames dan GSH trapping.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat 4-kloroanilina memberi Ames positif dan 12% adduk GSH. Penukaran ke 2-aminopiridina tersubstitusi menghasilkan Ames negatif dan adduk GSH &lt;0,1% dengan IC<sub>50</sub> = 22 nM (vs 18 nM). Penukaran 4-NO<sub>2</sub> ke 4-CN mempertahankan potensi 30 nM tanpa mutagenisitas. Latihan: Jelaskan mengapa atom N cincin piridina mematikan oksidasi N-hidroksilasi anilina.</p>
<h4>Batas Cakupan</h4><p>Membahas penghapusan toksikofor dalam SAR; uji regulatori ICH M7/S2 tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 14B menuju mitigasi CYP450 pada Subbab 14D. Rujukan: Silverman &amp; Holladay (2014) Bab 8; Di &amp; Kerns (2016) Bab 16.</p>
</details>

<details>
<summary><h3>D. Mitigasi Inhibisi Enzim CYP450 (CYP3A4, CYP2D6, CYP2C9) melalui Modulasi Sterik-Elektronik</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemutusan koordinasi besi heme CYP3A4 dan afinitas CYP2D6/2C9 via modifikasi SAR.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan perisai orto di sebelah N aromatik dan penyesuaian muatan untuk mengangkat IC<sub>50</sub> CYP di atas 10–30 &mu;M.</p>
<h4>Poin bahasan</h4><ul><li>CYP3A4: koordinasi Fe-heme oleh piridina/imidazol tak terhalang; solusi perisai 2-metil/2-F.</li><li>CYP2D6: amina basa + cincin aromatik berjarak 5–7 &Aring;; solusi turunkan pKa atau tambah gugus polar.</li><li>CYP2C9: senyawa asam lipofilik; solusi turunkan LogD.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Target keamanan interaksi obat–obat awal mensyaratkan IC<sub>50,CYP</sub> &ge; 10–30 &mu;M dan rasio selektivitas IC<sub>50,CYP</sub> / IC<sub>50,target</sub> &ge; 1.000.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Skrining panel 5 isoform CYP utama pada penuntun.</li><li>2. Pasang 2-metil/2-F di samping N piridina atau tukar ke pirimidina bila CYP3A4 &lt; 5 &mu;M.</li><li>3. Turunkan pKa atau cLogP bila CYP2D6 atau CYP2C9 terhambat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor 4-piridil (IC<sub>50,target</sub> = 15 nM) menghambat CYP3A4 dengan IC<sub>50</sub> = 0,25 &mu;M (rasio hanya 16,7x). Penambahan gugus 2-metil menghalangi koordinasi tegak lurus ke Fe-heme sehingga IC<sub>50,CYP3A4</sub> melonjak ke 22 &mu;M (88x membaik!) dengan IC<sub>50,target</sub> = 18 nM (rasio 1.222x). Latihan: Jika IC<sub>50,target</sub> = 40 nM dan IC<sub>50,CYP2D6</sub> = 0,8 &mu;M, berapa kali perbaikan minimum IC<sub>50,CYP2D6</sub> agar rasio &ge; 1.000?</p>
<h4>Batas Cakupan</h4><p>Membahas mitigasi inhibisi reversibel CYP dalam SAR; TDI masuk ke Subbab 14C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 14C menuju mitigasi blokade kanal hERG pada Subbab 14E. Rujukan: Di &amp; Kerns (2016) Bab 12; Wermuth et al. (2015) Bagian VI.</p>
</details>

<details>
<summary><h3>E. Mitigasi Blokade Kanal Kalium hERG (Risiko Aritmia QT) melalui Penurunan pKa dan LogP</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penghapusan afinitas kanal hERG untuk mencegah risiko aritmia jantung QT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan penurunan pKa, penurunan LogP, dan strategi zwitterion guna mengamankan margin hERG &ge; 30x.</p>
<h4>Poin bahasan</h4><ul><li>Farmakofor hERG: amina kationik (pKa &gt; 7,5) + 2–3 cincin aromatik (cLogP &gt; 3,0).</li><li>Penurunan pKa amina ke &lt;7,0 (&beta;-F, morfolina) dan penurunan cLogP ke &le;2,5.</li><li>Strategi zwitterion (terfenadin &rarr; feksofenadin) untuk memblokir masuknya ke rongga hERG.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penurunan cLogP 1,0 unit menaikkan IC<sub>50,hERG</sub> ~3–5x; penurunan pKa basa dari 9,5 ke 7,0 menaikkan IC<sub>50,hERG</sub> ~10–30x. Target margin = IC<sub>50,hERG</sub> / C<sub>max,bebas</sub> &ge; 30–100.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung margin hERG awal terhadap C<sub>max,bebas</sub>.</li><li>2. Turunkan pKa amina dengan &beta;-F/oksetana atau turunkan cLogP.</li><li>3. Introduksikan gugus asam (zwitterion) bila amina basa esensial tak dapat diturunkan pKa-nya.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Antagonis H<sub>1</sub> (IC<sub>50,target</sub> = 12 nM, cLogP = 4,40, pKa = 9,4) memiliki hERG IC<sub>50</sub> = 0,45 &mu;M. Penurunan pKa ke 7,5 (3-fluoropiperidina) menaikkan hERG ke 4,2 &mu;M, dan pembentukan zwitterion menaikkan hERG ke &gt;30 &mu;M (&gt;66x lebih aman) dengan IC<sub>50,target</sub> = 18 nM. Latihan: Hitung margin keamanan hERG bila C<sub>max,bebas</sub> = 50 nM dan hERG IC<sub>50</sub> = 2,5 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Membahas mitigasi SAR terhadap hERG; uji EKG in vivo masuk farmakologi keamanan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 dan membuka Bab 15 tentang lanskap SAR non-linier. Rujukan: Di &amp; Kerns (2016) Bab 16; Patrick (2023) Bab 14.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Analisis Activity Cliffs, Matched Molecular Pairs (MMP), dan SAR Non-Aditif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas deteksi activity cliffs (SALI), analisis transformasi terkuantifikasi via MMP, diagnosis SAR non-aditif, efek magic methyl, dan tata kelola matriks SAR.</p>
<details>
<summary><h3>A. Konsep Activity Cliff dan Pemetaan Lanskap Struktur–Aktivitas (SALI)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pasangan analog mirip struktur yang menunjukkan lompatan potensi ekstrem (&ge;100 kali).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung indeks SALI untuk menemukan posisi kontak target paling sensitif.</p>
<h4>Poin bahasan</h4><ul><li>Definisi <em>activity cliff</em>: Tc &ge; 0,85 dengan |&Delta;pIC<sub>50</sub>| &ge; 2,0.</li><li>Lanskap SAR mulus vs bergerigi.</li><li>Indeks SALI sebagai penunjuk hotspot energi bebas.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SALI(i,j) = |pIC<sub>50,i</sub> &minus; pIC<sub>50,j</sub>| / (1 &minus; T<sub>c</sub>(i,j)). Nilai SALI tinggi menandakan transformasi struktural paling kritis.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung |&Delta;pIC<sub>50</sub>| untuk semua pasangan berdekatan (Tc &ge; 0,85).</li><li>2. Hitung SALI dan tandai pasangan di atas persentil ke-95.</li><li>3. Fokuskan sintesis lanjutan di sekitar posisi <em>cliff</em> tersebut.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pasangan 1 (H vs 4-F: pIC<sub>50</sub> 5,40 vs 5,55; T<sub>c</sub> = 0,92) memberi SALI = 0,15 / 0,08 = 1,88 (datar). Pasangan 2 (H vs 2-CN: 5,40 vs 8,20; T<sub>c</sub> = 0,90) memberi SALI = 2,80 / 0,10 = 28,0 (<em>activity cliff</em> 631x!). Latihan: Hitung SALI untuk pIC<sub>50,1</sub> = 6,10, pIC<sub>50,2</sub> = 8,50, dan T<sub>c</sub> = 0,88.</p>
<h4>Batas Cakupan</h4><p>Membahas identifikasi <em>activity cliff</em> dalam data SAR; algoritma Tanimoto tidak dibahas mendalam.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 15 dan menuju agregasi transformasi MMP pada Subbab 15B. Rujukan: Wermuth et al. (2015) Bagian III; Di &amp; Kerns (2016) Bab 2.</p>
</details>

<details>
<summary><h3>B. Analisis Matched Molecular Pairs (MMP) untuk Transformasi Terkuantifikasi</h3></summary>
<p><strong>Catatan:</strong> Memeriksa evaluasi efek rata-rata suatu transformasi kimia tunggal lintas banyak pasangan molekul.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung median &Delta;Properti dari himpunan pasangan MMP untuk memandu desain.</p>
<h4>Poin bahasan</h4><ul><li>Definisi MMP: dua molekul berbeda hanya pada satu transformasi lokal.</li><li>Penggunaan median &Delta;pIC<sub>50</sub>, &Delta;LogD, dan persentase perbaikan ADME.</li><li>Ketergantungan konteks lokal pada MMP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk n pasangan MMP transformasi X &rarr; Y, dihitung &Delta;P<sub>i</sub> = P(Y<sub>i</sub>) &minus; P(X<sub>i</sub>); prioritas diberikan bila median perbaikan ADME konsisten (&ge;70% membaik) dan median &Delta;pIC<sub>50</sub> &ge; 0.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Kelompokkan analog proyek menjadi pasangan bertransformasi identik.</li><li>2. Hitung &Delta;pIC<sub>50</sub> dan &Delta;LogD tiap pasangan lalu cari nilai mediannya.</li><li>3. Terapkan transformasi bermedian unggul ke kandidat utama.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Enam pasangan MMP fenil &rarr; 3-piridil memberi &Delta;LogD = {&minus;1,1; &minus;1,3; &minus;1,2; &minus;1,0; &minus;1,4; &minus;1,2} (median = &minus;1,20) dan &Delta;pIC<sub>50</sub> = {&minus;0,10; +0,05; +0,10; +0,20; +0,30; +0,40} (median = (+0,10 + 0,20)/2 = +0,15; 5/6 = 83% menjaga/naik, melampaui ambang 70%). Latihan: Hitung median dari 5 pasangan &Delta;pIC<sub>50</sub> = {&minus;0,40; +0,20; +0,80; +0,35; &minus;0,10}.</p>
<h4>Batas Cakupan</h4><p>Membahas analisis MMP dalam proyek SAR; pemrograman ekstraksi graf skala besar tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab 15A menuju non-aditivitas SAR pada Subbab 15C. Rujukan: Wermuth et al. (2015) Bagian III; Di &amp; Kerns (2016) Bab 2.</p>
</details>

<details>
<summary><h3>C. Non-Aditivitas SAR: Kapan Dua Substituen Menguntungkan Gagal Saat Digabungkan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyimpangan kuadrupel molekul saat dua modifikasi menguntungkan saling melemahkan ketika digabung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung energi kopling non-aditivitas pada kuadrupel (0,0), (1,0), (0,1), (1,1).</p>
<h4>Poin bahasan</h4><ul><li>Siklus kuadrupel terhubung (Matched Molecular Quadruple).</li><li>Kopling negatif (benturan posisi/kompetisi air) vs sinergi positif.</li><li>Keputusan memisahkan cabang modifikasi yang terkopel negatif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>&Delta;&Delta;pIC<sub>50,kopling</sub> = pIC<sub>50</sub>(1,1) &minus; [pIC<sub>50</sub>(1,0) + pIC<sub>50</sub>(0,1) &minus; pIC<sub>50</sub>(0,0)]. Nilai |&Delta;&Delta;pIC<sub>50</sub>| &ge; 0,7 menandakan non-aditivitas kuat.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Susun kuadrupel lengkap untuk dua posisi variasi yang akan digabungkan.</li><li>2. Hitung prediksi aditif pIC<sub>50</sub>(1,1)<sub>pred</sub>.</li><li>3. Hentikan penggabungan bila kopling &lt; &minus;0,7 dan cari vektor lain yang aditif.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Induk (0,0) = 6,00; (1,0) = 7,10; (0,1) = 6,90. Prediksi aditif (1,1) = 7,10 + 6,90 &minus; 6,00 = 8,00 (10 nM). Eksperimen (1,1) = 6,40 (398 nM), sehingga &Delta;&Delta;pIC<sub>50,kopling</sub> = 6,40 &minus; 8,00 = &minus;1,60 (40x lebih lemah!). Latihan: Hitung prediksi aditif dan &Delta;&Delta;pIC<sub>50,kopling</sub> jika (0,0) = 5,80, (1,0) = 6,60, (0,1) = 6,50, dan (1,1) = 7,80.</p>
<h4>Batas Cakupan</h4><p>Membahas diagnosis kuadrupel non-aditif dalam SAR; model Free–Wilson statistik dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 15B dan menuju fenomena <em>magic methyl</em> pada Subbab 15D. Rujukan: Wermuth et al. (2015) Bagian III; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>D. Fenomena Magic Methyl: Lonjakan Potensi &ge;100 Kali Akibat Satu Gugus Metil</h3></summary>
<p><strong>Catatan:</strong> Memeriksa mekanisme di balik peningkatan afinitas &ge;100 kali lipat dari penambahan satu gugus metil (+14 Da).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang <em>methyl scan</em> terarah dan menghitung nilai GE ekstrem dari efek <em>magic methyl</em>.</p>
<h4>Poin bahasan</h4><ul><li>Mekanisme konformasional (pemelintiran ke konformer aktif) dan pengusiran air terperangkap.</li><li>Frekuensi empiris (~1% memberi &ge;100x; ~8% memberi &ge;10x).</li><li>Pengamanan titik metabolik gugus metil baru (CD<sub>3</sub> atau Cl).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efek <em>magic methyl</em> terjadi saat penambahan 1 atom berat (&ndash;CH<sub>3</sub>) memberi &Delta;pIC<sub>50</sub> &ge; 2,0 (&ge;100x, &Delta;&Delta;G &le; &minus;11,4 kJ/mol, GE &ge; 2,74 kcal/mol/atom).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Jalankan <em>methyl scan</em> di posisi orto biaril, posisi &alpha; amida, dan tepi rongga sempit.</li><li>2. Uji &ndash;F, &ndash;Cl, dan &ndash;CF<sub>3</sub> di titik yang sama bila metil melonjakkan potensi.</li><li>3. Periksa stabilitas mikrosomal terhadap oksidasi metil.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penuntun S1P<sub>1</sub> (IC<sub>50</sub> = 1.800 nM, pIC<sub>50</sub> = 5,74, cLogP = 3,20) mendapat satu orto-metil yang menurunkan IC<sub>50</sub> ke 9 nM (pIC<sub>50</sub> = 8,05; naik 200x, &Delta;pIC<sub>50</sub> = +2,31, &Delta;&Delta;G = &minus;13,2 kJ/mol). Nilai LLE naik +1,86 (cLogP 3,65) dan GE = 1,37 &times; 2,31 / 1 = 3,16! Latihan: Jika metil menaikkan pIC<sub>50</sub> dari 6,20 ke 8,30 dan cLogP dari 2,90 ke 3,35, hitung kenaikan potensi, &Delta;LLE, dan GE.</p>
<h4>Batas Cakupan</h4><p>Membahas fenomena <em>magic methyl</em> dalam SAR; teknik sintesis C&ndash;H metilasi tahap akhir tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 15C dan menuju tata kelola matriks SAR pada Subbab 15E. Rujukan: Wermuth et al. (2015) Bagian IV; Di &amp; Kerns (2016) Bab 4.</p>
</details>

<details>
<summary><h3>E. Dokumentasi Matriks SAR, Visualisasi R-Group, dan Pengambilan Keputusan Berbasis Data</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penataan matriks R<sub>1</sub> &times; R<sub>2</sub> terstandar beserta pencatatan analog inaktif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang matriks R-group ortogonal untuk memetakan ruang kombinasi tanpa sintesis boros.</p>
<h4>Poin bahasan</h4><ul><li>Kolom standar matriks: R<sub>1</sub>, R<sub>2</sub>, pIC<sub>50</sub>, LE, LLE, LogD, S, CL<sub>int</sub>, hERG.</li><li>Kewajiban dokumentasi analog negatif/inaktif.</li><li>Strategi eksplorasi ortogonal (m + n &minus; 1) sebelum kombinasi penuh.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Eksplorasi ortogonal matriks m &times; n hanya membutuhkan (m + n &minus; 1) senyawa dasar untuk mengidentifikasi R<sub>1</sub> dan R<sub>2</sub> terbaik sebelum menguji kombinasi puncak.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tetapkan penomoran vektor R<sub>1</sub>, R<sub>2</sub> pada inti scaffold konstan.</li><li>2. Lengkapi seluruh analog dengan kolom turunan (LE, LLE) dan catatan senyawa gagal.</li><li>3. Uji kombinasi puncak R<sub>1</sub> &times; R<sub>2</sub> setelah verifikasi aditivitas.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ruang 4 R<sub>1</sub> &times; 5 R<sub>2</sub> (20 kombinasi) dipetakan lewat tahap 1: 4 variasi R<sub>1</sub> + 4 variasi R<sub>2</sub> lain = 8 senyawa (hemat 60%), lalu tahap 2 mensintesis 2 kombinasi puncak = 10 senyawa total (hemat 50%). Latihan: Hitung persentase penghematan sintesis matriks 5 R<sub>1</sub> &times; 6 R<sub>2</sub> jika tahap 1 memakai desain ortogonal dasar ditambah 3 kombinasi puncak tahap 2.</p>
<h4>Batas Cakupan</h4><p>Membahas tata kelola data SAR; perangkat lunak ELN/basis data kimia tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka studi kasus industri Propranolol pada Bab 16. Rujukan: Wermuth et al. (2015) Bagian III; Di &amp; Kerns (2016) Bab 2.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Optimasi Penuntun: Propranolol (Antagonis Beta-Adrenergik)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah evolusi SAR beta-blocker dari isoprenalin dan dikloroisoprenalin ke pronetalol, propranolol, hingga generasi beta-1 kardioselektif.</p>
<details>
<summary><h3>A. Dari Isoprenalin (Agonis) ke Dikloroisoprenalin (Agonis Parsial): Peran Gugus Katekol</h3></summary>
<p><strong>Catatan:</strong> Memeriksa bagaimana penggantian dua gugus &ndash;OH katekol menjadi atom klorin memisahkan pengikatan dari aktivasi reseptor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran N-isopropil untuk selektivitas beta serta konversi agonis penuh ke agonis parsial pada DCI.</p>
<h4>Poin bahasan</h4><ul><li>N-isopropil (isoprenalin) memberi selektivitas reseptor &beta; atas &alpha;.</li><li>Peran HBD katekol 3,4-OH sebagai pemicu aktivasi reseptor.</li><li>Dikloroisoprenalin (DCI, 3,4-dikloro): E<sub>maks</sub> turun ke ~40% (masih terlalu tinggi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Substitusi dua &ndash;OH katekol dengan dua &ndash;Cl menurunkan efikasi intrinsik E<sub>maks</sub> dari 100% (isoprenalin, EC<sub>50</sub> = 5 nM) menjadi ~40% (DCI, K<sub>i</sub> = 120 nM).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pisahkan gugus pengikat umum (etanolamina + N-iPr) dari gugus pemicu konformasi aktif (3,4-OH).</li><li>2. Ganti 3,4-OH dengan &ndash;Cl untuk menguji penurunan E<sub>maks</sub>.</li><li>3. Ukur K<sub>i</sub> dan E<sub>maks</sub> fungsional; lanjutkan optimasi bila E<sub>maks</sub> &gt; 5%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Isoprenalin memberi E<sub>maks</sub> = 100% (EC<sub>50</sub> = 5 nM), sedangkan DCI memberi K<sub>i</sub> = 120 nM dengan E<sub>maks</sub> = 40% yang masih memicu takikardia parsial, sehingga target berikutnya adalah menekan E<sub>maks</sub> ke &le;5%. Latihan: Jelaskan mengapa gugus N-isopropil menghilangkan afinitas pada reseptor &alpha; tetapi meningkatkannya pada reseptor &beta;.</p>
<h4>Batas Cakupan</h4><p>Membahas langkah awal SAR beta-blocker; sinyal intraseluler cAMP masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 16 dan menuju penemuan pronetalol pada Subbab 16B. Rujukan: Patrick (2023) Bab 25; Roche et al. (2020) Bab 17.</p>
</details>

<details>
<summary><h3>B. Penemuan Pronetalol dan Penghapusan Aktivitas Agonis Parsial melalui Fusi Cincin Naftalena</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggantian 3,4-diklorofenil dengan cincin 2-naftil untuk meraih antagonisme penuh serta kegagalan toksisitas timus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan kesetaraan bioisosterik 3,4-diklorofenil vs 2-naftil dan alasan penghentian pronetalol.</p>
<h4>Poin bahasan</h4><ul><li>Kesetaraan lipofilik-sterik dua Cl vs fusi cincin benzena kedua (2-naftil).</li><li>Pronetalol: antagonis murni (E<sub>maks</sub> = 0%, K<sub>i</sub> = 95 nM).</li><li>Penarikan akibat limfosarkoma timus pada uji kronis tikus.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fusi cincin benzena menaikkan cLogP serupa dua atom Cl (+1,25 vs +1,42) namun menghapus dipol C&ndash;Cl dan meniadakan aktivasi parsial (E<sub>maks</sub> = 0%).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tukar cincin 3,4-diklorofenil ke 2-naftil untuk menghilangkan sisa E<sub>maks</sub>.</li><li>2. Konfirmasi antagonisme murni (E<sub>maks</sub> &le; 5%).</li><li>3. Lakukan uji toksisitas kronis dan siapkan modifikasi penghubung bila muncul toksisitas inti.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Transisi DCI (MW = 248 Da, E<sub>maks</sub> = 40%, K<sub>i</sub> = 120 nM) ke pronetalol (MW = 229 Da, E<sub>maks</sub> = 0%, K<sub>i</sub> = 95 nM) berhasil menghapus agonisme parsial namun terhenti oleh toksisitas timus. Latihan: Bandingkan perubahan MW dan jumlah elektron &pi; antara 3,4-diklorofenil dan 2-naftil.</p>
<h4>Batas Cakupan</h4><p>Membahas rasional SAR pronetalol; mekanisme patologi tumor timus tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 16A menuju lahirnya propranolol pada Subbab 16C. Rujukan: Patrick (2023) Bab 25; Silverman &amp; Holladay (2014) Bab 2.</p>
</details>

<details>
<summary><h3>C. Terobosan Jembatan Ariloksipropanolamina (&ndash;OCH<sub>2</sub>&ndash;): Lahirnya Propranolol</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penyisipan jembatan oksimetilen yang memindahkan taut ke 1-naftil dan melipatgandakan potensi hampir 20 kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perubahan posisi taut (2-naftil &rarr; 1-naftil) setelah penyisipan jembatan &ndash;OCH<sub>2</sub>&ndash;.</p>
<h4>Poin bahasan</h4><ul><li>Pergeseran ariletanolamina menjadi ariloksipropanolamina (&ndash;OCH<sub>2</sub>&ndash;).</li><li>Lonjakan potensi 10–20x dan hilangnya toksisitas timus.</li><li>Pembalikan preferensi regioisomer (1-naftoksi jauh lebih aktif dari 2-naftoksi).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penyisipan &ndash;OCH<sub>2</sub>&ndash; menambah 2 atom pada penghubung sehingga rantai terlipat menempatkan &ndash;OH dan amina tepat pada situs reseptor, menurunkan K<sub>i</sub> dari 95 nM ke ~5 nM.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sisipkan jembatan &ndash;OCH<sub>2</sub>&ndash; di antara cincin aril dan gugus CH(OH).</li><li>2. Uji kedua isomer posisi taut (1-naftoksi vs 2-naftoksi).</li><li>3. Verifikasi keamanan toksikologi ulang terhadap motif naftoksi baru.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pronetalol (K<sub>i</sub> = 95 nM, pK<sub>i</sub> = 7,02) berkembang menjadi propranolol 1-naftoksi (K<sub>i</sub> = 5 nM, pK<sub>i</sub> = 8,30): potensi naik 19 kali (&Delta;pK<sub>i</sub> = +1,28) dan bebas karsinogenisitas timus. Latihan: Hitung &Delta;&Delta;G pada 298 K antara pronetalol (95 nM) dan propranolol (5 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas penemuan jembatan ariloksipropanolamina; stereokimia C-2 dibahas pada Subbab 16D.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 16B menuju analisis CIP stereokimia pada Subbab 16D. Rujukan: Patrick (2023) Bab 25; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>D. Stereoselektivitas Ariloksipropanolamina: Mengapa (S)-Propranolol dan (R)-Adrenalin Berkonfigurasi Sama</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pembalikan label CIP R/S akibat atom oksigen eter tanpa perubahan tata ruang 3D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan kesamaan orientasi 3D (S)-propranolol dengan (R)-adrenalin dan menghitung rasio eudismiknya.</p>
<h4>Poin bahasan</h4><ul><li>Konfigurasi eutomer: (R)-adrenalin vs (S)-propranolol.</li><li>Peran prioritas atom O (nomor atom 8) di atas N (nomor atom 7) dalam aturan CIP.</li><li>Rasio eudismik ~100 pada reseptor &beta; vs ~1 pada efek stabilisasi membran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada C-2 propranolol, prioritas CIP adalah &ndash;OH (1) &gt; &ndash;CH<sub>2</sub>OAr (2) &gt; &ndash;CH<sub>2</sub>NH&ndash;iPr (3) &gt; &ndash;H (4) sehingga tata ruang identik dengan (R)-adrenalin berlabel (S).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Gambar proyeksi 3D identik untuk &ndash;OH, cincin aril, dan rantai amina.</li><li>2. Terapkan prioritas CIP atom pertama pada setiap cabang C-2.</li><li>3. Hitung ER = K<sub>i,(R)-propranolol</sub> / K<sub>i,(S)-propranolol</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>(S)-propranolol memiliki K<sub>i</sub> = 2,5 nM sedangkan (R)-propranolol 250 nM: ER = 100 (&Delta;&Delta;G = 2,479 &times; ln(100) = 11,42 kJ/mol). Pada efek anestetik lokal membran, ER &asymp; 1,0. Latihan: Tuliskan urutan prioritas CIP 1–4 secara eksplisit pada C-2 (R)-adrenalin dan (S)-propranolol.</p>
<h4>Batas Cakupan</h4><p>Membahas stereokimia CIP propranolol; sintesis enansioselektif tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 16C dan menuju kardioselektivitas beta-1 pada Subbab 16E. Rujukan: Patrick (2023) Bab 25; Roche et al. (2020) Bab 17.</p>
</details>

<details>
<summary><h3>E. Evolusi Generasi Beta-1 Kardioselektif: Praktolol, Atenolol, dan Metoprolol</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemanfaatan substituen posisi para fenil untuk meraih selektivitas jantung beta-1 atas paru beta-2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan desain praktolol, atenolol, dan metoprolol dalam menghindari bronkospasme serta toksisitas anilida.</p>
<h4>Poin bahasan</h4><ul><li>Substituen para ber-HBA/HBD (praktolol) memberi selektivitas &beta;<sub>1</sub>/&beta;<sub>2</sub> 20–40x.</li><li>Penghindaran toksisitas anilida praktolol dengan membalik amida (atenolol) atau eter (metoprolol).</li><li>Kontrol LogP untuk meniadakan penetrasi otak (atenolol LogP = 0,16).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Substituen para pada feniloksipropanolamina menghasilkan S<sub>&beta;1/&beta;2</sub> = K<sub>i,&beta;2</sub> / K<sub>i,&beta;1</sub> = 25–35 kali sekaligus menurunkan LogP untuk mengurangi efek SSP.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti 1-naftil menjadi fenil dengan rantai polar posisi para.</li><li>2. Hindari gugus anilida bebas; gunakan &ndash;CH<sub>2</sub>CONH<sub>2</sub> (atenolol) atau &ndash;CH<sub>2</sub>CH<sub>2</sub>OCH<sub>3</sub> (metoprolol).</li><li>3. Pilih LogP ~0,2 (bebas SSP) atau ~1,8 (absorpsi oral ~95%).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Propranolol (LogP = 3,48, S = 1), praktolol (LogP = 0,79, S = 35, ditarik karena anilida), atenolol (LogP = 0,16, S = 25, F = 50%, bebas otak), metoprolol (LogP = 1,88, S = 30, F = 95%). Latihan: Hitung S<sub>&beta;1/&beta;2</sub> dan &Delta;&Delta;G pada 298 K jika K<sub>i,&beta;1</sub> = 20 nM dan K<sub>i,&beta;2</sub> = 800 nM.</p>
<h4>Batas Cakupan</h4><p>Membahas beta-blocker generasi 1–2; generasi 3 dan terapi gagal jantung masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 dan membuka Bab 17 tentang sildenafil dan inhibitor ACE. Rujukan: Patrick (2023) Bab 25; Roche et al. (2020) Bab 17.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Optimasi Penuntun: Sildenafil (Inhibitor PDE5) dan Obat Kardiovaskular</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah optimasi zaprinast menjadi sildenafil, perbandingan dengan vardenafil dan tadalafil, serta evolusi kaptopril ke enalapril.</p>
<details>
<summary><h3>A. Penuntun Awal Zaprinast dan Masalah Potensi serta Selektivitas PDE1/PDE5</h3></summary>
<p><strong>Catatan:</strong> Memeriksa keterbatasan zaprinast sebagai penuntun awal inhibitor PDE5.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengevaluasi rasio selektivitas awal zaprinast dan menetapkan target optimasi SAR.</p>
<h4>Poin bahasan</h4><ul><li>Zaprinast: IC<sub>50,PDE5</sub> = 2.000 nM, IC<sub>50,PDE1</sub> = 9.400 nM (selektivitas hanya 4,7x).</li><li>Kelarutan air rendah (~0,02 mg/mL) dan t<sub>1/2</sub> singkat.</li><li>Pemetaan kemiripan zaprinast terhadap basa guanin cGMP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>S<sub>PDE1/PDE5</sub> = 9.400 / 2.000 = 4,7 kali, jauh di bawah target aman (&ge;50x) dan potensi (&lt;10 nM).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sejajarkan zaprinast dengan cGMP untuk menemukan vektor substitusi kosong.</li><li>2. Uji paralel PDE5 dan PDE1 sejak gelombang 1.</li><li>3. Targetkan penurunan IC<sub>50,PDE5</sub> &ge; 200x dan S<sub>PDE1/PDE5</sub> &ge; 50x.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Zaprinast membutuhkan 2.000 nM untuk menghambat PDE5 dan sudah menghambat PDE1 pada 9.400 nM (rasio 4,7x). Keberhasilan tahap lanjut diukur dari lonjakan rasio hingga &gt;50–80x. Latihan: Hitung penurunan energi bebas &Delta;&Delta;G minimum pada 298 K untuk mencapai target IC<sub>50,PDE5</sub> = 5 nM dari 2.000 nM.</p>
<h4>Batas Cakupan</h4><p>Membahas masalah awal zaprinast; fisiologi jalur NO–cGMP masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 17 dan menuju transformasi inti pirazolopirimidinon pada Subbab 17B. Rujukan: Patrick (2023) Bab 28; Roche et al. (2020) Bab 26.</p>
</details>

<details>
<summary><h3>B. Transformasi Inti Pirimidinon ke Pirazolopirimidinon (UK-92,480 / Sildenafil)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pengubahan 8-azapurinon menjadi pirazolopirimidinon dan peran ikatan hidrogen intramolekul pengunci planaritas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi C-3 propil (peniru ribosa) dan IMHB etoksi-NH pada prekursor sildenafil.</p>
<h4>Poin bahasan</h4><ul><li>Pengubahan inti membuka posisi N-1 metil dan C-3 propil.</li><li>IMHB cincin 6-anggota antara N&ndash;H laktam dan O etoksi mengunci planaritas (&lt;15&deg;).</li><li>Penambahan C-3 propil melonjakkan potensi ~10x menjadi 35 nM.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Gugus C-3 propil mengisi sub-kantong ribosa cGMP, menurunkan IC<sub>50,PDE5</sub> dari 360 nM ke 35 nM dan menaikkan selektivitas PDE1 ke 40 kali.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Ganti cincin triazol zaprinast dengan pirazol untuk membuka posisi C-3.</li><li>2. Uji seri homolog alkil C-3 (metil, etil, propil, butil).</li><li>3. Pertahankan akseptor 2-etoksi untuk menjaga IMHB koplanar dan laktam pengikat Gln817.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari zaprinast (2.000 nM), intermediet pirazolopirimidinon ber-C-3 propil dan 2-etoksi mencapai IC<sub>50,PDE5</sub> = 35 nM (57x lebih kuat) dan IC<sub>50,PDE1</sub> = 1.400 nM (S = 40x), meski kelarutan masih ~0,05 mg/mL. Latihan: Hitung &Delta;pIC<sub>50</sub> dari zaprinast (2.000 nM) ke intermediet ini (35 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas optimasi inti prekursor sildenafil; pemasangan sulfonamida dibahas pada Subbab 17C.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 17A menuju optimasi ekor sulfonamida pada Subbab 17C. Rujukan: Patrick (2023) Bab 28; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>C. Optimasi Gugus Etoksi dan Sulfonamida Piperazina: Keseimbangan Potensi, Kelarutan, dan Selektivitas</h3></summary>
<p><strong>Catatan:</strong> Memeriksa pemasangan 4-metilpiperazin-1-ilsulfonil pada posisi 5' fenil untuk menuntaskan profil sildenafil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan peran ganda sulfonilpiperazina pada potensi (3,5 nM), pKa (6,5), kelarutan, dan selektivitas.</p>
<h4>Poin bahasan</h4><ul><li>Sulfonamida pada posisi 5' menghadap bukaan pelarut PDE5.</li><li>N-metilpiperazina terpengaruh sulfonil memiliki pKa ~6,5 (larut di lambung, permeabel di usus).</li><li>Profil akhir: IC<sub>50,PDE5</sub> = 3,5 nM, S<sub>PDE1/PDE5</sub> = 80x, F = 41%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penempelan metilpiperazinosulfonil menurunkan cLogP dari 3,3 ke 2,7, menurunkan IC<sub>50,PDE5</sub> 10x lagi ke 3,5 nM, dan menaikkan kelarutan garam sitrat menjadi &gt;3,5 mg/mL.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Tempelkan sulfonamida di posisi 5' (para terhadap etoksi) menuju pelarut.</li><li>2. Atur pKa amina terminal sekitar 6,5 agar kelarutan lambung dan permeabilitas usus seimbang.</li><li>3. Uji selektivitas silang terhadap PDE1, PDE3 (jantung), dan PDE6 (retina).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sildenafil (IC<sub>50,PDE5</sub> = 3,5 nM, pIC<sub>50</sub> = 8,46) memberi S<sub>PDE1/PDE5</sub> = 80x (280 nM), S<sub>PDE3/PDE5</sub> &gt; 4.500x (&gt;16.000 nM), dan S<sub>PDE6/PDE5</sub> ~10x (35 nM, penyebab efek penglihatan biru), atau 571x lebih poten dari zaprinast! Latihan: Hitung fraksi terprotonasi dan netral N-metilpiperazina (pKa = 6,5) pada pH 2,0 vs pH 7,4.</p>
<h4>Batas Cakupan</h4><p>Membahas ekor sulfonamida sildenafil; perbandingan dengan vardenafil dan tadalafil dibahas pada Subbab 17D.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 17B menuju perbandingan lintas kelas pada Subbab 17D. Rujukan: Patrick (2023) Bab 28; Roche et al. (2020) Bab 26.</p>
</details>

<details>
<summary><h3>D. Perbandingan SAR Sildenafil, Vardenafil, dan Tadalafil terhadap Selektivitas PDE6 dan PDE11</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dampak perubahan inti lokal (vardenafil) vs scaffold hopping total (tadalafil) terhadap selektivitas PDE6 dan PDE11.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghubungkan perbedaan kerangka tiga inhibitor PDE5 dengan potensi, t<sub>1/2</sub>, dan profil off-target masing-masing.</p>
<h4>Poin bahasan</h4><ul><li>Vardenafil (imidazotriazinon + N-etilpiperazina): potensi ~0,7 nM (5x sildenafil), S<sub>PDE6</sub> ~15,7x.</li><li>Tadalafil (tetrahidro-&beta;-karbolin): t<sub>1/2</sub> = 17,5 jam, aman PDE6 (&gt;700x), tetapi S<sub>PDE11</sub> ~7,4x.</li><li>Pelajaran <em>scaffold hopping</em>: memutus satu off-target dapat membuka off-target baru.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Vardenafil unggul di potensi (0,7 nM); tadalafil unggul di durasi kerja (17,5 jam vs 4 jam) dan selektivitas mata PDE6 (&gt;700x vs 10x), namun berisiko nyeri punggung via PDE11.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Bandingkan perubahan atom cincin (sildenafil vs vardenafil) pada panel PDE1–11.</li><li>2. Evaluasi peralihan kerangka total (tadalafil) terhadap stabilitas metabolik dan selektivitas.</li><li>3. Petakan setiap rasio selektivitas off-target ke gejala efek samping klinis.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Sildenafil (PDE5 = 3,5 nM, PDE6 = 35 nM, S<sub>PDE6</sub> = 10), vardenafil (PDE5 = 0,7 nM, PDE6 = 11 nM, S<sub>PDE6</sub> = 15,7), tadalafil (PDE5 = 4 nM, PDE6 = 3.200 nM, S<sub>PDE6</sub> = 800; PDE11 = 30 nM, S<sub>PDE11</sub> = 7,5). Latihan: Hitung selisih &Delta;&Delta;G selektivitas PDE6/PDE5 antara sildenafil (10) dan tadalafil (800) pada 298 K.</p>
<h4>Batas Cakupan</h4><p>Membahas perbandingan SAR tiga obat PDE5; interaksi nitrat klinis masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Melengkapi studi PDE5 dan menuju evolusi kaptopril–enalapril pada Subbab 17E. Rujukan: Roche et al. (2020) Bab 26; Patrick (2023) Bab 28.</p>
</details>

<details>
<summary><h3>E. Studi Kasus Obat Kardiovaskular Tambahan: Evolusi Kaptopril ke Enalaprilat/Enalapril</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penggantian kelator tiol kaptopril dengan karboksilat + ekstensi fenetil pada enalaprilat/enalapril.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan pengikatan Zn<sup>2+</sup> pada kaptopril vs enalaprilat dan kebutuhan pro-obat enalapril.</p>
<h4>Poin bahasan</h4><ul><li>Teprotida (bisa ular) &rarr; suksinil-L-prolina (330.000 nM) &rarr; kaptopril (&ndash;SH, 23 nM).</li><li>Efek samping gugus tiol (ruam, disgeusia) diatasi dengan mengganti &ndash;SH ke &ndash;COOH + rantai fenetil S1' (enalaprilat, 1,2 nM).</li><li>Pro-obat etil ester (enalapril) untuk menaikkan F oral dari ~3% ke ~40%.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ekstensi fenetil pada kantong S1' mengompensasi hilangnya ikatan kuat Zn&ndash;S tiol, menurunkan IC<sub>50</sub> dari 23 nM (kaptopril) ke 1,2 nM (enalaprilat, 19x lebih poten).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Petakan tiga titik ikat ACE: kantong S2' (Pro-COOH), karbonil amida, dan ion Zn<sup>2+</sup>.</li><li>2. Ganti kelator tiol reaktif dengan karboksilat yang ditopang ekstensi hidrofobik S1'.</li><li>3. Gunakan pro-obat etil ester pada di-asam untuk memulihkan absorpsi oral.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Suksinil-L-prolina (IC<sub>50</sub> = 330.000 nM) melonjak 14.348x menjadi kaptopril (23 nM), lalu bebas efek samping tiol dan naik 19x lagi menjadi enalaprilat (1,2 nM), dengan F oral dipulihkan ke ~40% via pro-obat enalapril. Latihan: Hitung &Delta;pIC<sub>50</sub> dari suksinil-L-prolina (330 &mu;M) ke kaptopril (23 nM) dan enalaprilat (1,2 nM).</p>
<h4>Batas Cakupan</h4><p>Membahas SAR kaptopril ke enalapril; studi lisinopril dan aliskiren tersedia di rujukan.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 dan membuka Bab 18 tentang alur kerja industri dan PCC. Rujukan: Patrick (2023) Case Study 2; Silverman &amp; Holladay (2014) Bab 5.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Alur Kerja Industri Farmasi, Pengambilan Keputusan Hit-to-Lead, dan Kandidat Praklinis</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum transisi H2L-LO, penyusunan TPP/screening cascade, sintesis paralel, paten Markush, seleksi PCC, serta tantangan SAR modern.</p>
<details>
<summary><h3>A. Kriteria Transisi Hit-to-Lead (H2L) ke Lead Optimization (LO)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa ambang batas kuantitatif dan uji kontrol agregasi sebelum berinvestasi penuh di fase Lead Optimization.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan hit palsu/agregator dari penuntun tervalidasi yang layak masuk fase LO.</p>
<h4>Poin bahasan</h4><ul><li>Syarat H2L &rarr; LO: IC<sub>50</sub> &le; 200 nM, LE &ge; 0,32, cLogP &le; 4,0, kelarutan &ge; 20 &mu;M, tren SAR terbukti.</li><li>Uji kontrol agregasi dengan 0,01% Triton X-100 dan uji PAINS.</li><li>Konfirmasi kemurnian lewat sintesis ulang (resynthesis).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rasio agregasi = IC<sub>50,+Triton</sub> / IC<sub>50,tanpa Triton</sub> wajib &le; 2,0; jika potensi hilang &gt;5x saat ditambah deterjen, seri adalah agregator koloidal palsu.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Sintesis ulang hit dan pastikan kemurnian &ge;95%.</li><li>2. Uji kontrol deterjen Triton X-100 dan SPR/ITC untuk menyingkirkan agregator.</li><li>3. Sintesis 10–15 analog awal guna membuktikan tren SAR nyata (LE &ge; 0,32).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Seri Alpha (IC<sub>50</sub> = 45 nM, dengan Triton = 1.800 nM, rasio = 40x) adalah agregator palsu dan dihentikan. Seri Beta (IC<sub>50</sub> = 140 nM, dengan Triton = 155 nM, rasio = 1,11x; N<sub>HA</sub> = 24, pIC<sub>50</sub> = 6,85, LE = 0,391; cLogP = 2,8, LLE = 4,05; S = 85 &mu;M) lolos masuk LO. Latihan: Hitung LE dan LLE hit dengan IC<sub>50</sub> = 250 nM, N<sub>HA</sub> = 26, dan cLogP = 3,40.</p>
<h4>Batas Cakupan</h4><p>Membahas kriteria keputusan H2L &rarr; LO dalam kimia medisinal; manajemen anggaran R&amp;D tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 18 dan menuju penyusunan TPP pada Subbab 18B. Rujukan: Patrick (2023) Bab 12 &amp; Bab 15; Di &amp; Kerns (2016) Bab 2 &amp; Bab 15.</p>
</details>

<details>
<summary><h3>B. Penyusunan Target Product Profile (TPP) dan Alur Uji Bertingkat (Screening Cascade)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerjemahan target klinis TPP ke dalam piramida uji 4-tingkat dengan gerbang seleksi ketat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merancang alur uji 4-tingkat yang menekan pemborosan uji hewan in vivo.</p>
<h4>Poin bahasan</h4><ul><li>Penurunan target TPP (dosis, rute, t<sub>1/2</sub>) menjadi ambang angka in vitro.</li><li>4 tingkat: Tingkat 1 (Biokimia), Tingkat 2 (Seluler &amp; ADME dasar), Tingkat 3 (CYP, hERG, Ames), Tingkat 4 (PK &amp; Efikasi).</li><li>Aturan gerbang (gatekeeping) antar-tingkat.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Piramida berjenjang menyaring ~100% di Tingkat 1, ~35% ke Tingkat 2, ~10% ke Tingkat 3, dan hanya 2–4% ke Tingkat 4 (menghemat &gt;95% uji hewan).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Turunkan kriteria klinis TPP menjadi ambang lolos tiap tingkat.</li><li>2. Pastikan waktu putar Tingkat 1 &le; 7 hari untuk umpan balik cepat DMTA.</li><li>3. Tahan senyawa gagal gerbang Tingkat 2 sebelum masuk uji in vivo.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog K1 lolos Tingkat 1 (IC<sub>50,biokimia</sub> = 4 nM), namun gagal di Tingkat 2 (IC<sub>50,seluler</sub> = 450 nM, P<sub>app</sub> = 0,4 &times; 10<sup>&minus;6</sup> cm/s; rasio sel/biokimia = 112,5x). K1 ditahan di Tingkat 2 dan tidak masuk PK tikus. Latihan: Jika rasio lolos Tingkat 1&rarr;2 = 40%, 2&rarr;3 = 25%, dan 3&rarr;4 = 30%, berapa analog dari 200 sintesis yang masuk Tingkat 4?</p>
<h4>Batas Cakupan</h4><p>Membahas desain <em>screening cascade</em> proyek SAR; farmakoekonomi pasar tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 18A menuju percepatan sintesis paralel pada Subbab 18C. Rujukan: Di &amp; Kerns (2016) Bab 2 &amp; Bab 15; Patrick (2023) Bab 15.</p>
</details>

<details>
<summary><h3>C. Desain Pustaka Paralel, Sintesis Terbuka (Late-Stage Functionalization), dan Percepatan DMTA</h3></summary>
<p><strong>Catatan:</strong> Memeriksa rute sintesis divergen langkah-terakhir dan LSF untuk memangkas jumlah reaksi siklus DMTA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung penghematan reaksi dari rute divergen dibanding rute linear.</p>
<h4>Poin bahasan</h4><ul><li>Rute linear (M &times; N reaksi) vs rute divergen langkah terakhir ((N &minus; 1) + M reaksi).</li><li>Penggunaan intermediet halida bersama untuk kopling paralel Suzuki/Buchwald/amida.</li><li><em>Late-Stage Functionalization</em> (LSF) langsung pada kandidat lanjutan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rute divergen langkah-terakhir untuk M analog pada sintesis N langkah menghemat (M &minus; 1)(N &minus; 1) reaksi dibanding rute linear.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Pindahkan titik variasi R ke langkah terakhir sintesis.</li><li>2. Siapkan intermediet inti bersama skala multi-gram.</li><li>3. Jalankan 12–24 reaksi kopling paralel beragam secara elektronik dan sterik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Untuk membuat 15 analog pada rute 6 langkah: rute linear butuh 15 &times; 6 = 90 reaksi. Rute divergen (5 langkah bersama + 15 kopling paralel akhir) hanya butuh 5 + 15 = 20 reaksi, menghemat 70 reaksi (77,8%). Latihan: Hitung jumlah reaksi yang dihemat rute divergen dibanding linear 7 langkah untuk 20 analog.</p>
<h4>Batas Cakupan</h4><p>Membahas efisiensi perencanaan sintesis dalam DMTA; protokol organologam rinci dibahas di kimia organik.</p>
<h4>Keterkaitan</h4><p>Mempercepat Subbab 18B dan menuju strategi paten Markush pada Subbab 18D. Rujukan: Patrick (2023) Bab 16; Wermuth et al. (2015) Bagian III.</p>
</details>

<details>
<summary><h3>D. Strategi Paten Berbasis SAR: Merancang Ruang Klaim Markush yang Kuat dan Bebas Benturan</h3></summary>
<p><strong>Catatan:</strong> Memeriksa penerjemahan batas aktif SAR menjadi definisi klaim Markush dan identifikasi celah kebaruan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun ruang klaim Markush berbasis bioisoster aktif serta mendeteksi vektor <em>scaffold hopping</em> bebas paten.</p>
<h4>Poin bahasan</h4><ul><li>Anatomi klaim Markush: inti + penghubung X + substituen R<sub>i</sub>.</li><li>Dukungan contoh eksperimental di seluruh sudut batas SAR (enablement).</li><li>Pemanfaatan bioisoster non-klasik dan heteroaril untuk kebebasan beroperasi (FTO).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Klaim Markush wajib mencakup bioisoster ekuivalen (H/F/Cl, CH/N, siklopropil) agar tidak mudah ditembus, disertai contoh tersintesis nyata.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Petakan seluruh bioisoster aktif hasil SAR proyek ke dalam definisi R<sub>i</sub>.</li><li>2. Pastikan minimal 2–3 contoh teruji mendukung tiap cabang klaim.</li><li>3. Gunakan celah vektor tak diklaim pada paten pelopor untuk seri <em>fast-follower</em>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Paten pelopor membatasi R<sub>1</sub> sebagai fenil tersubstitusi halogen dengan analog terbaik 4-fluorofenil berpotensi IC<sub>50</sub> = 40 nM (pIC<sub>50</sub> = 7,40; cLogP = 3,60; LLE = 3,80). Pengujian SAR proyek terhadap 3-piridil (di luar ruang klaim pelopor) menghasilkan IC<sub>50</sub> = 12 nM (pIC<sub>50</sub> = 7,92; cLogP = 2,72; LLE = 5,20), sehingga &Delta;pIC<sub>50</sub> = +0,52 dan &Delta;LLE = +1,40. Untuk mendukung 4 cabang substituen R<sub>1</sub> (masing-masing minimal 3 contoh teruji), dibutuhkan sedikitnya 4 &times; 3 = 12 senyawa tersintesis. Latihan: Jika analog tiazol pada R<sub>1</sub> memiliki IC<sub>50</sub> = 16 nM (cLogP = 2,90) dan terdapat 5 cabang substituen yang masing-masing menuntut 2 contoh teruji, hitung nilai LLE analog tiazol serta jumlah minimum senyawa contoh yang wajib disintesis.</p>
<h4>Batas Cakupan</h4><p>Membahas desain ilmiah struktur Markush berbasis SAR; prosedur hukum paten PCT tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 18C menuju pemilihan kandidat praklinis pada Subbab 18E. Rujukan: Patrick (2023) Bab 15; Wermuth et al. (2015) Bagian I.</p>
</details>

<details>
<summary><h3>E. Pemilihan Kandidat Praklinis (PCC): Integrasi Potensi, Selektivitas, PK, dan Prediksi Dosis Manusia</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kartu skor akhir PCC dan estimasi awal dosis harian manusia dari data praklinis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung proyeksi dosis harian manusia untuk memilih PCC paling seimbang.</p>
<h4>Poin bahasan</h4><ul><li>Kartu skor PCC: potensi bebas, selektivitas &ge;100x, hERG &ge;30x, Ames negatif, PK dua spesies.</li><li>Rumus estimasi dosis harian manusia berbasis paparan bebas.</li><li>Penetapan 1 PCC utama + 1 kandidat cadangan (backup).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dosis<sub>harian</sub> (mg/hari) &asymp; (C<sub>ss,u</sub> &times; CL<sub>p,manusia</sub> &times; 24) / (f<sub>u,p</sub> &times; F), dengan C<sub>ss,u</sub> dalam &mu;g/L, CL<sub>p</sub> dalam L/jam (hasil dalam &mu;g lalu dibagi 1.000).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Hitung estimasi dosis oral harian manusia untuk 2–3 finalis.</li><li>2. Periksa t<sub>1/2</sub> prediksi agar sesuai frekuensi dosis TPP.</li><li>3. Pilih finalis dengan dosis terendah dan margin keamanan terlebar sebagai PCC.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Finalis A (C<sub>ss,u</sub> = 1,6 &mu;g/L, CL = 15 L/jam, f<sub>u</sub> = 0,05, F = 0,50) memberi dosis = (1,6 &times; 15 &times; 24) / (0,05 &times; 0,50) = 23.040 &mu;g = 23,0 mg/hari. Finalis B (C<sub>ss,u</sub> = 0,8 &mu;g/L, CL = 35 L/jam, f<sub>u</sub> = 0,005, F = 0,25) memberi 537,6 mg/hari (terlalu besar!). Finalis A terpilih sebagai PCC. Latihan: Hitung dosis harian manusia jika C<sub>ss,u</sub> = 2,0 &mu;g/L, CL = 12 L/jam, f<sub>u</sub> = 0,04, dan F = 0,60.</p>
<h4>Batas Cakupan</h4><p>Membahas integrasi SAR-ADME untuk seleksi PCC; uji GLP dan Fase I masuk Bidang 05.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 18A–18D dan menuju sintesis penutup pada Subbab 18F. Rujukan: Di &amp; Kerns (2016) Bab 15 &amp; Bab 17; Patrick (2023) Bab 15.</p>
</details>

<details>
<summary><h3>F. Sintesis Buku 29 dan Pertanyaan Terbuka SAR Modern (Modalitas Baru, PROTAC, dan AI-SAR)</h3></summary>
<p><strong>Catatan:</strong> Merangkum empat pilar SAR Buku 29 dan menyoroti tantangan SAR pada ruang bRo5 seperti PROTAC.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan prinsip SAR klasik ke modalitas modern (PROTAC/degrader) dan menjembatani ke Buku 30.</p>
<h4>Poin bahasan</h4><ul><li>Empat pilar SAR: pemetaan afinitas, bioisoster/konformasi, akses/keamanan ADME, dan studi kasus industri.</li><li>Tantangan bRo5 (MW 700–1.000 Da): kooperativitas kompleks terner &alpha; pada PROTAC dan efek bunglon IMHB.</li><li>Jembatan data SAR bersih ke pemodelan QSAR dan <em>docking</em> di Buku 30.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Pada PROTAC, potensi degradasi (DC<sub>50</sub>) bergantung pada kooperativitas &alpha; = K<sub>d,biner</sub> / K<sub>d,terner</sub> yang sangat peka terhadap panjang dan kekakuan <em>linker</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1. Evaluasi kembali empat pilar SAR Buku 29 sebelum membekukan struktur kandidat.</li><li>2. Optimalkan panjang dan kekakuan <em>linker</em> (PEG vs spiro-piperidina) bila beralih ke PROTAC.</li><li>3. Teruskan himpunan data seri analog bersih Buku 29 ke pemodelan QSAR Buku 30.</li></ul>
<h4>Contoh &amp; latihan</h4><p>PROTAC dengan linker PEG fleksibel (MW = 860 Da) memberi &alpha; = 0,4, DC<sub>50</sub> = 120 nM, dan P<sub>app</sub> = 0,3 &times; 10<sup>&minus;6</sup> cm/s. Penggantian ke linker spiro-piperidina kaku menaikkan &alpha; menjadi 8,0 (20x), memperbaiki DC<sub>50</sub> ke 2,5 nM (48x lebih poten), dan menaikkan P<sub>app</sub> ke 4,2 &times; 10<sup>&minus;6</sup> cm/s. Latihan: Jelaskan perbedaan mengoptimalkan penghambat kompetitif klasik dengan mengoptimalkan <em>linker</em> PROTAC.</p>
<h4>Batas Cakupan</h4><p>Menutup seluruh pembahasan SAR kualitatif Buku 29 dan mengarahkan pemodelan QSAR/docking ke Buku 30.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan penutup Buku 29 menuju Buku 30 (QSAR dan Pemodelan Molekuler Obat) serta Buku 32 (Biotransformasi Metabolisme Obat). Rujukan: Patrick (2023) Bab 15 &amp; Bab 17; Wermuth et al. (2015) Bagian V–VI.</p>
</details>

</details>
