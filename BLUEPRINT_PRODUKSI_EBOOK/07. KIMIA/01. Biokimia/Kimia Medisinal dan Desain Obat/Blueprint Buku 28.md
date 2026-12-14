<h1>Farmakofor: Pharmacophore dan Auxofor</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Farmakofor (<em>pharmacophore</em>: fitur 3D esensial — HBD, HBA, hidrofobik, aromatik, ionik, koordinasi logam; <em>auxofor</em>: gugus modulator yang memengaruhi potensi, selektivitas, kelarutan, atau toksisitas); pemodelan farmakofor berbasis ligan dan struktur, validasi model, penyaringan virtual, <em>scaffold hopping</em>, bioisosterisme, farmakofor anti-target, dan aplikasi desain obat rasional. TIDAK membahas kimia organik dasar (Buku 01–06), eksplorasi seri analog SAR sistematis (Buku 29), QSAR/<em>docking</em> mekanistik mendalam (Buku 30), sintesis organik parasetamol/aspirin (Buku 31), serta biotransformasi metabolisme obat Fase I dan II (Buku 32).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Patrick, G. L. (2023).</strong> <em>An Introduction to Medicinal Chemistry</em> (Edisi ke-7). Oxford: Oxford University Press. ISBN: 978-0-19-886666-4.</li>
<li><strong>Silverman, R. B., &amp; Holladay, M. W. (2014).</strong> <em>The Organic Chemistry of Drug Design and Drug Action</em> (Edisi ke-3). San Diego: Academic Press / Elsevier. ISBN: 978-0-12-382030-3.</li>
<li><strong>Wermuth, C. G., Aldous, D., Raboisson, P., &amp; Rognan, D. (Eds.). (2015).</strong> <em>The Practice of Medicinal Chemistry</em> (Edisi ke-4). London: Academic Press / Elsevier. ISBN: 978-0-12-417205-0.</li>
<li><strong>Langer, T., &amp; Hoffmann, R. D. (Eds.). (2006).</strong> <em>Pharmacophores and Pharmacophore Searches</em>. Weinheim: Wiley-VCH. ISBN: 978-3-527-31250-1.</li>
<li><strong>Roche, V. F., Zito, S. W., Lemke, T. L., &amp; Williams, D. A. (2020).</strong> <em>Foye's Principles of Medicinal Chemistry</em> (Edisi ke-8). Philadelphia: Wolters Kluwer / Lippincott Williams &amp; Wilkins. ISBN: 978-1-4963-8502-4.</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Dasar Farmakofor dan Auxofor dalam Desain Obat</h2></summary>
<p><strong>Catatan:</strong> Menetapkan definisi IUPAC farmakofor sebagai ensembel fitur sterik dan elektronik 3D, membedakannya dari auxofor sebagai modulator potensi dan ADME, menelusuri evolusi historis hingga model tiga titik, memisahkan gugus penonton serta toksofor, dan memagari batas cakupan terhadap Buku 29–32.</p>
<details>
<summary><h3>A. Definisi IUPAC Farmakofor: Ensembel Fitur Sterik dan Elektronik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan farmakofor sebagai fitur interaksi 3D abstrak dari fragmen struktural konkret serta menuliskan representasi vektor fiturnya.</p>
<h4>Poin bahasan</h4><ul><li>Definisi IUPAC (1998): farmakofor adalah ensembel fitur sterik dan elektronik untuk memastikan interaksi supramolekuler optimal dengan target biologis spesifik dan memicu atau memblokir responsnya.</li><li>Fitur farmakofor bersifat abstrak (HBD, HBA, muatan +/-, aromatik, hidrofobik) sehingga dua perancah berbeda dapat berbagi farmakofor identik.</li><li>Representasi matematis berupa koordinat (x<sub>i</sub>, y<sub>i</sub>, z<sub>i</sub>), tipe fitur T<sub>i</sub>, dan matriks jarak d<sub>ij</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>F<sub>i</sub></strong> = fitur ke-i; <strong>d<sub>ij</sub></strong> = jarak Euklides antar-pusat fitur (&Aring;); <strong>r<sub>tol</sub></strong> = jejari toleransi (&Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jarak 3D: d<sub>ij</sub> = [(x<sub>i</sub> - x<sub>j</sub>)<sup>2</sup> + (y<sub>i</sub> - y<sub>j</sub>)<sup>2</sup> + (z<sub>i</sub> - z<sub>j</sub>)<sup>2</sup>]<sup>1/2</sup>.</li><li>Syarat cocok kueri: |d'<sub>ij</sub> - d<sub>ij</sub>| &le; r<sub>tol,i</sub> + r<sub>tol,j</sub> pada keselarasan kaku.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Model memiliki HBA di (1,0; 2,0; 0,0) &Aring; dan AR di (5,0; 5,0; 0,0) &Aring; (r<sub>tol</sub> = 1,0 &Aring;). Jika kandidat berjarak HBA-AR 6,2 &Aring;, hitung d<sub>12</sub> target dan uji kelolosannya.<br><em>Jawab:</em> d<sub>12</sub> = [(4,0)<sup>2</sup> + (3,0)<sup>2</sup>]<sup>1/2</sup> = <strong>5,00 &Aring;</strong>. Toleransi = 5,00 &plusmn; 2,00 = <strong>3,00–7,00 &Aring;</strong>; karena 6,2 &Aring; masuk rentang, kandidat <strong>lolos</strong>.<br><em>Latihan:</em> Hitung d<sub>12</sub> bila AR di (4,0; 6,0; 0,0) &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada definisi konseptual dan geometri dasar farmakofor; algoritma penyelarasan dibahas di Bab 8C.</p>
<h4>Keterkaitan</h4><p>Fondasi bagi Bab 2–5. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 1 §1.1.</p>
</details>

<details>
<summary><h3>B. Definisi dan Peran Auxofor sebagai Modulator Potensi, Selektivitas, dan Toksisitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengkuantifikasi dampak penambahan atau penggantian gugus auxofor terhadap perubahan energi bebas pengikatan (&Delta;&Delta;G) dan rasio potensi.</p>
<h4>Poin bahasan</h4><ul><li>Auxofor adalah gugus pendukung yang memodulasi aktivitas farmakofor inti tanpa mengubah mekanisme kerja utama.</li><li>Mekanismenya mencakup pengisian sub-kantong hidrofobik, penyetelan pK<sub>a</sub>, penguncian konformasi, dan peningkatan kelarutan air.</li><li>Auxofor bersifat eutropik (meningkatkan potensi/selektivitas) atau distropik (menurunkan afinitas akibat benturan sterik/desolvasi).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;G&deg;</strong> = energi bebas pengikatan (kJ/mol); <strong>pIC<sub>50</sub></strong> = -log<sub>10</sub>(IC<sub>50</sub> M); <strong>&Delta;&Delta;G</strong> = &Delta;G<sub>mod</sub> - &Delta;G<sub>induk</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pada 298 K (RT = 2,478 kJ/mol): &Delta;G&deg; = RT ln(K<sub>i</sub>) = 5,706 log<sub>10</sub>(K<sub>i</sub>) kJ/mol.</li><li>Perubahan energi auxofor: &Delta;&Delta;G = -5,706 &middot; log<sub>10</sub>(K<sub>i,induk</sub> / K<sub>i,auxofor</sub>) kJ/mol.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Senyawa induk (K<sub>i</sub> = 400 nmol/L) ditambah auxofor etil menjadi K<sub>i</sub> = 4,0 nmol/L pada 298 K. Hitung rasio potensi dan &Delta;&Delta;G.<br><em>Jawab:</em> Rasio potensi = 400 / 4,0 = <strong>100 kali</strong>. &Delta;&Delta;G = -5,706 &middot; log<sub>10</sub>(100) = <strong>-11,41 kJ/mol</strong>.<br><em>Latihan:</em> Hitung &Delta;&Delta;G jika auxofor meningkatkan potensi 10 kali lipat pada 298 K.</p>
<h4>Batas Cakupan</h4><p>Membahas kerangka termodinamika umum auxofor; rincian mekanisme elektronik-sterik tiap gugus dibahas di Bab 6.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 1A menuju Subbab 1C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>C. Perspektif Historis: Dari Magic Bullet Ehrlich, Lock-and-Key Fischer, hingga Model Kontak Tiga Titik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan perkembangan teori reseptor historis dengan syarat minimal tiga titik non-kolinear untuk membedakan enansiomer.</p>
<h4>Poin bahasan</h4><ul><li>Paul Ehrlich (1909) membedakan gugus haptofor (penambat) dan toksofor/farmakofor pada pewarna serta organo-arsenikal.</li><li>Emil Fischer (1894) merumuskan komplementaritas kaku (<em>Lock-and-Key</em>), disempurnakan Koshland (1958) menjadi <em>Induced Fit</em>.</li><li>Model kontak tiga titik (Easson-Stedman) menjelaskan syarat minimal 3 titik non-kolinear agar reseptor kiral membedakan enansiomer (R) dan (S).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>n<sub>fitur</sub></strong> = jumlah titik kontak non-kolinear; <strong>k</strong> = titik kontak efektif isomer aktif.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat diskriminasi kiralitas 3D: n<sub>fitur</sub> &ge; 3 non-kolinear (luas segitiga fitur A<sub>123</sub> &gt; 0).</li><li>Dengan 1 atau 2 titik kontak saja, bayangan cermin molekul tetap dapat diputar menyamai orientasi sama.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Farmakofor adrenergik 3D memiliki N<sup>+</sup> di (0; 0; 0) &Aring;, -OH di (2,5; 0; 0) &Aring;, dan AR di (2,5; 2,8; 0) &Aring;. Hitung luas segitiga untuk membuktikan non-kolinearitas.<br><em>Jawab:</em> Luas = 0,5 &times; 2,5 &times; 2,8 = <strong>3,50 &Aring;<sup>2</sup></strong> (&gt; 0), mampu membedakan eutomer dari distomer.<br><em>Latihan:</em> Hitung panjang sisi miring N<sup>+</sup>–AR pada segitiga tersebut.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada evolusi konseptual menuju farmakofor 3D; rasio eudismik kuantitatif dibahas di Bab 5E.</p>
<h4>Keterkaitan</h4><p>Memperkuat Subbab 1A menuju Subbab 1D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 1 §1.2–1.3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 4.</p>
</details>

<details>
<summary><h3>D. Pemisahan Farmakofor Esensial vs Gugus Penonton (Spectator Groups) dan Toksofors</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan fragmen kandidat obat ke dalam farmakofor inti, auxofor, gugus penonton, atau toksofor berdasarkan dampak modifikasinya terhadap K<sub>i</sub> dan toksisitas.</p>
<h4>Poin bahasan</h4><ul><li>Gugus penonton tidak berinteraksi dengan target; penghapusannya mengubah IC<sub>50</sub> &lt; 2 kali lipat.</li><li>Toksofor adalah motif struktural (anilin bebas, nitroaromatik, tiourea, epoksida) pemicu toksisitas atau bioaktivasi reaktif.</li><li>Pemisahan empat peran mencegah pemangkasan fitur esensial sekaligus memandu eliminasi toksofor sejak tahap <em>hit-to-lead</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>LE</strong> = efisiensi ligan (kkal/mol/atom berat); <strong>N<sub>heavy</sub></strong> = atom non-hidrogen; <strong>SI</strong> = CC<sub>50</sub> / IC<sub>50</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Penghapusan gugus penonton (&Delta;N<sub>heavy</sub> &lt; 0, &Delta;pIC<sub>50</sub> &asymp; 0) menaikkan LE karena pembagi N<sub>heavy</sub> mengecil.</li><li>Perubahan K<sub>i</sub> &gt; 50&times; menandai farmakofor inti; 3–20&times; menandai auxofor.</li></ul>
<h4>Contoh &amp; latihan</h4><p><em>Lead</em> (N<sub>heavy</sub> = 30, pIC<sub>50</sub> = 7,00) dipangkas 6 atom menjadi N<sub>heavy</sub> = 24 dengan pIC<sub>50</sub> = 6,90 (IC<sub>50</sub> = 125 nM). Hitung perubahan LE (LE = 1,37 &middot; pIC<sub>50</sub> / N<sub>heavy</sub>).<br><em>Jawab:</em> LE<sub>awal</sub> = 1,37 &times; 7,00 / 30 = <strong>0,320</strong>; LE<sub>akhir</sub> = 1,37 &times; 6,90 / 24 = <strong>0,394 kkal/mol/atom</strong> (+23,1%). Karena pIC<sub>50</sub> hanya turun 0,10, gugus tersebut adalah <strong>gugus penonton</strong>.<br><em>Latihan:</em> Tentukan kategori bila penghapusan menaikkan IC<sub>50</sub> dari 100 ke 10.000 nmol/L.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada taksonomi empat peran fragmen; protokol uji penghapusan dan metrik LE dibahas penuh di Bab 7C dan 7E.</p>
<h4>Keterkaitan</h4><p>Menuju peta batas cakupan pada Subbab 1E. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15.</p>
</details>

<details>
<summary><h3>E. Peta Batas Cakupan Buku: Farmakofor &amp; Auxofor vs SAR (Buku 29), QSAR/Docking (Buku 30), dan Metabolisme (Buku 32)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan garis demarkasi Buku 28 terhadap Buku 29–32 dan Buku 01–06 agar topik antar-buku tidak tumpang-tindih.</p>
<h4>Poin bahasan</h4><ul><li>Buku 28 berfokus pada fitur 3D (farmakofor), auxofor, LBPM/SBPM, validasi PBVS, <em>scaffold hopping</em>, dan bioisosterisme.</li><li>Buku 29 membahas SAR seri analog; Buku 30 membahas QSAR dan algoritma <em>docking</em>/MD; Buku 31 sintesis parasetamol &amp; aspirin; Buku 32 metabolisme Fase I/II.</li><li>Topik <em>docking</em> dan CYP di Buku 28 hanya dibahas sebagai filter farmakofor pra/pasca-PBVS atau anti-target.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PBVS</strong> = <em>Pharmacophore-Based Virtual Screening</em>; <strong>SBVS</strong> = <em>Structure-Based VS</em>; <strong>SAR</strong> = <em>Structure-Activity Relationship</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Alur keputusan: belum ada struktur target &rarr; LBPM (Buku 28); seri analog besar &rarr; QSAR (Buku 30).</li><li>PBVS unggul untuk <em>scaffold hopping</em> cepat (10<sup>5</sup>–10<sup>7</sup> senyawa), lalu <em>docking</em> memperhalus pose (Buku 30).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pustaka 2.000.000 senyawa disaring dengan PBVS (25.000 senyawa/detik) vs <em>docking</em> fleksibel (0,5 senyawa/detik). Hitung waktu eksekusi keduanya.<br><em>Jawab:</em> Waktu PBVS = 2.000.000 / 25.000 = <strong>80 detik</strong> (1,33 menit); waktu <em>docking</em> = 2.000.000 / 0,5 = <strong>4.000.000 detik</strong> (&asymp; 46,3 hari). PBVS (Buku 28) dipilih sebagai penyaring primer.<br><em>Latihan:</em> Jika 0,5% senyawa lolos PBVS ke <em>docking</em> (Buku 30), berapa lama tahap <em>docking</em>?</p>
<h4>Batas Cakupan</h4><p>Berfungsi sebagai peta pembatas cakupan seluruh Buku 28 terhadap Buku 29–32 dan Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 1 menuju Bab 2. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 1–2.</p>
</details>

</details>

<details>
<summary><h2>Bab 2: Fitur Farmakofor Primer: Donor dan Akseptor Ikatan Hidrogen (HBD &amp; HBA)</h2></summary>
<p><strong>Catatan:</strong> Mengupas donor (HBD) dan akseptor ikatan hidrogen (HBA): batasan geometri jarak-sudut, energetika kompetisi desolvasi air, klasifikasi gugus amfiprotik, pengaruh pKa/pKBHX, serta desain motif engsel kinase.</p>
<details>
<summary><h3>A. Geometri Terarah Ikatan Hidrogen: Jarak Donor-Akseptor dan Sudut D-H···A</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kelayakan interaksi D-H&middot;&middot;&middot;A sebagai fitur farmakofor berdasarkan jarak d<sub>DA</sub>, jarak d<sub>HA</sub>, dan sudut &theta;.</p>
<h4>Poin bahasan</h4><ul><li>Ikatan hidrogen optimal memiliki jarak atom berat D&middot;&middot;&middot;A = 2,7–3,2 &Aring; (jarak H&middot;&middot;&middot;A = 1,7–2,2 &Aring;).</li><li>Sudut D-H&middot;&middot;&middot;A ideal mendekati linear (160&deg;–180&deg;); di bawah 120&deg; kekuatan ikatan turun tajam.</li><li>Model farmakofor 3D mengkodekan HBD/HBA dengan dua titik: jangkar atom ligan dan proyeksi pasangan reseptor.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>d<sub>DA</sub></strong> = jarak D&middot;&middot;&middot;A (&Aring;); <strong>&theta;</strong> = sudut D-H&middot;&middot;&middot;A (&deg;); <strong>d<sub>HA</sub></strong> = jarak H&middot;&middot;&middot;A (&Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hukum kosinus: d<sub>DA</sub><sup>2</sup> = d<sub>DH</sub><sup>2</sup> + d<sub>HA</sub><sup>2</sup> - 2 &middot; d<sub>DH</sub> &middot; d<sub>HA</sub> &middot; cos(&theta;).</li><li>Kriteria ekstraksi standar (LigandScout): 2,5 &le; d<sub>DA</sub> &le; 3,5 &Aring; dan &theta; &ge; 120&deg;.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada kompleks kristal, d<sub>DH</sub> = 1,01 &Aring;, d<sub>HA</sub> = 1,92 &Aring;, dan &theta; = 165&deg; (cos 165&deg; = -0,9659). Hitung d<sub>NO</sub> dan uji kelayakannya.<br><em>Jawab:</em> d<sub>NO</sub><sup>2</sup> = 1,01<sup>2</sup> + 1,92<sup>2</sup> - 2(1,01)(1,92)(-0,9659) = 8,4526 &rarr; d<sub>NO</sub> = <strong>2,91 &Aring;</strong> (2,5–3,5 &Aring;, &theta; &ge; 120&deg; &rarr; <strong>HBD kuat valid</strong>).<br><em>Latihan:</em> Hitung d<sub>NO</sub> apabila &theta; = 120&deg; (cos 120&deg; = -0,5) dan d<sub>HA</sub> = 2,20 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada geometri koordinat ikatan hidrogen; mekanika kuantum orbital ikatan dibahas di Kimia Kuantum.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 1A menuju Subbab 2B. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 1 §1.3; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 6.</p>
</details>

<details>
<summary><h3>B. Energetika Ikatan Hidrogen dalam Medium Berair: Kompetisi Desolvasi vs Pengikatan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung energi bebas pengikatan neto (&Delta;G<sub>neto</sub>) dengan memperhitungkan pertukaran ikatan hidrogen ligan-air dan reseptor-air.</p>
<h4>Poin bahasan</h4><ul><li>Sebelum berikatan, gugus polar ligan dan reseptor terikat kuat pada air pelarut.</li><li>Pembentukan 1 ikatan hidrogen D-H&middot;&middot;&middot;A memutus 2 ikatan hidrogen dengan air sambil melepas air ke pelarut curah.</li><li>HBD/HBA yang terkubur tanpa pasangan di kantong hidrofobik memicu penalti besar (+10 s.d. +20 kJ/mol).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;H<sub>kompleks</sub></strong> = entalpi ikatan ligan-reseptor; <strong>&Delta;G<sub>desolv</sub></strong> = biaya pelepasan air hidrasi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Siklus pertukaran: &Delta;G<sub>neto</sub> = &Delta;G<sub>L-R</sub> + &Delta;G<sub>air-air</sub> - (&Delta;G<sub>L-air</sub> + &Delta;G<sub>R-air</sub>).</li><li>Ikatan hidrogen netral menyumbang -2 s.d. -6 kJ/mol neto; ikatan bermuatan menyumbang -12 s.d. -20 kJ/mol.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Gugus -OH membentuk ikatan ke Asp (&Delta;G<sub>L-R</sub> = -24,0 kJ/mol) dengan &Delta;G<sub>air-air</sub> = -18,0 kJ/mol, &Delta;G<sub>L-air</sub> = -17,5 kJ/mol, dan &Delta;G<sub>R-air</sub> = -19,0 kJ/mol. Hitung &Delta;G<sub>neto</sub> dan dampaknya bila dikubur tanpa pasangan.<br><em>Jawab:</em> &Delta;G<sub>neto</sub> = -24,0 - 18,0 - (-17,5 - 19,0) = <strong>-5,5 kJ/mol</strong>. Bila tanpa pasangan (&Delta;G<sub>L-R</sub> = 0): &Delta;G<sub>neto</sub> = 0 - 18,0 + 36,5 = <strong>+18,5 kJ/mol</strong> (sangat merugikan).<br><em>Latihan:</em> Hitung &Delta;G<sub>neto</sub> bila ikatan bermuatan memberi &Delta;G<sub>L-R</sub> = -35,0 kJ/mol.</p>
<h4>Batas Cakupan</h4><p>Fokus pada keseimbangan energi bebas ikatan hidrogen; simulasi TI/FEP dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 2A ke Subbab 2C. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>C. Klasifikasi Gugus Fungsi sebagai HBD, HBA, atau Amfiprotik (Hidroksil, Amida, Urea, Heteroaromatik)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengodekan jumlah fitur HBD dan HBA pada molekul obat sesuai aturan penandaan farmakofor serta Lipinski/Veber.</p>
<h4>Poin bahasan</h4><ul><li>Murni HBA: eter (-O-), keton (C=O), ester, N piridin (=N-), dan oksigen sulfonil (-SO<sub>2</sub>-).</li><li>Amfiprotik (HBD + HBA): hidroksil (-OH), amina primer/sekunder, dan amida sekunder (-CONH-: NH donor, C=O akseptor).</li><li>Nitrogen amida tersier atau piridinium terprotonasi tidak lagi memiliki pasangan elektron bebas terlokalisasi sehingga kehilangan sifat HBA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>n<sub>HBD</sub></strong> = cacah donor H (-OH, -NH); <strong>n<sub>HBA</sub></strong> = cacah akseptor H (N dan O akseptor).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Lipinski cepat: HBD = cacah(OH + NH); HBA = cacah(N + O), namun pemetaan 3D mengecualikan N amida/pirol terdelokalisasi.</li><li>Batas oral Veber: PSA &le; 140 &Aring;<sup>2</sup> dan ikatan berputar &le; 10.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hitung fitur HBD dan HBA fungsional pada parasetamol (HO-C<sub>6</sub>H<sub>4</sub>-NHCOCH<sub>3</sub>) dan kafein (2 C=O, 3 N amida/pirol, 1 N imina piridin).<br><em>Jawab:</em> <strong>Parasetamol:</strong> 1 fenol (1 HBD + 1 HBA) + 1 amida sekunder (1 HBD + 1 HBA) = <strong>2 HBD, 2 HBA</strong>. <strong>Kafein:</strong> <strong>0 HBD</strong>; 2 C=O + 1 N piridin = <strong>3 HBA kuat</strong> (6 N+O hitungan Lipinski).<br><em>Latihan:</em> Tentukan cacah HBD dan HBA fungsional aspirin (asam 2-asetoksibenzoat).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada klasifikasi HBD/HBA farmakofor; sintesis parasetamol dan aspirin dibahas di Buku 31.</p>
<h4>Keterkaitan</h4><p>Dasar bagi Subbab 2D. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 11; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 2.</p>
</details>

<details>
<summary><h3>D. Pengaruh Kekuatan Asam-Basa (pKa / pKBHX) terhadap Daya Tarik Ikatan Hidrogen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan perubahan energi ikatan hidrogen (&Delta;G<sub>HB</sub>) dari skala kebasaan pK<sub>BHX</sub> saat membandingkan bioisoster HBA.</p>
<h4>Poin bahasan</h4><ul><li>Skala pK<sub>BHX</sub> mengukur afinitas pembentukan kompleks 1:1 terhadap 4-fluorofenol dalam CCl<sub>4</sub> pada 298 K.</li><li>Urutan pK<sub>BHX</sub>: C-F (&lt; 0,5) &lt; eter/ester (~1,0) &lt; keton (~1,2) &lt; piridin (~1,9) &lt; amida tersier (~2,4) &lt; fosfin oksida (~3,5).</li><li>Gugus HBD lebih asam (mis. fenol pK<sub>a</sub> 10 vs alkohol 16) memberi daya donor lebih kuat tanpa harus terdeprotonasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>pK<sub>BHX</sub></strong> = log<sub>10</sub>(K<sub>f</sub> dengan 4-fluorofenol); <strong>&Delta;G<sub>HB</sub></strong> = -5,706 &middot; pK<sub>BHX</sub> (kJ/mol pada 298 K).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konversi ke energi ikatan: &Delta;G<sub>HB</sub> = -5,706 &middot; pK<sub>BHX</sub> kJ/mol.</li><li>Gugus penarik elektron (-CF<sub>3</sub>) menurunkan pK<sub>BHX</sub> HBA, sedangkan pendorong elektron menaikkannya.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bandingkan energi ikatan hidrogen amida tersier (pK<sub>BHX</sub> = 2,40) terhadap keton (1,20) dan fluorida aromatik (0,25) pada 298 K.<br><em>Jawab:</em> &Delta;G<sub>amida</sub> = -5,706 &times; 2,40 = -13,69 kJ/mol; &Delta;G<sub>keton</sub> = -6,85 kJ/mol; &Delta;G<sub>F</sub> = -1,43 kJ/mol. Selisih amida vs keton = <strong>-6,84 kJ/mol</strong> (~15,8&times; lebih kuat); vs fluorida = <strong>-12,26 kJ/mol</strong>.<br><em>Latihan:</em> Hitung rasio K<sub>f</sub> piridin (pK<sub>BHX</sub> = 1,86) vs pirimidin (pK<sub>BHX</sub> = 1,08).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada pemeringkatan HBA/HBD; teori asam-basa organik dasar dibahas di Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 2C ke motif engsel kinase Subbab 2E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14 §IV; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2.</p>
</details>

<details>
<summary><h3>E. Rancangan Fitur HBD/HBA pada Kantong Pengikatan Engsel Kinase (Hinge-Binding Motif)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang susunan HBD-HBA bidentat/tridentat peniru adenin ATP dengan jarak fitur sesuai tulang punggung engsel kinase.</p>
<h4>Poin bahasan</h4><ul><li>Adenin ATP membentuk dua ikatan hidrogen engsel: N1 (HBA ke N-H tulang punggung) dan NH<sub>2</sub> C6 (HBD ke C=O tulang punggung).</li><li>Perancah kinase (aminopirimidin, kuinazolin, azaindol) meniru pola donor-akseptor bidentat dengan jarak N<sub>HBA</sub>–N<sub>HBD</sub> = 2,3–2,5 &Aring;.</li><li>Metilasi gugus HBD engsel sering menghilangkan aktivitas inhibitor kinase secara total.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Motif HBA-HBD</strong> = pasangan akseptor-donor terarah (~2,4 &Aring;); <strong>d<sub>hinge</sub></strong> = jarak D&middot;&middot;&middot;A engsel (2,8–3,0 &Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Desain engsel bidentat: 1 N sp<sup>2</sup> (HBA) dan 1 -NH-/C-H terpolarisasi (HBD) pada posisi 1,3-relatif (d &asymp; 2,35 &Aring;).</li><li>Kontrol negatif: metilasi HBD harus menurunkan pIC<sub>50</sub> &ge; 2,0 satuan (&ge; 100&times;).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor pirido[2,3-d]pirimidin (IC<sub>50</sub> = 12 nmol/L) dimetilasi pada -NH- engselnya sehingga IC<sub>50</sub> naik menjadi 6.000 nmol/L. Hitung penurunan potensi dan &Delta;&Delta;G pada 298 K.<br><em>Jawab:</em> Penurunan = 6.000 / 12 = <strong>500 kali lipat</strong>. &Delta;&Delta;G = +5,706 &middot; log<sub>10</sub>(500) = <strong>+15,40 kJ/mol</strong>.<br><em>Latihan:</em> Hitung IC<sub>50</sub> perkiraan bila hilangnya ikatan hidrogen kedua menambah penalti +11,41 kJ/mol.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsitektur HBD/HBA engsel; studi kasus Tipe I vs II dibahas di Bab 17A.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 2 menuju Bab 3. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 22; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 5 §5.3.</p>
</details>

</details>

<details>
<summary><h2>Bab 3: Fitur Hidrofobik, Aromatik, dan Interaksi Non-Kovalen Sekunder</h2></summary>
<p><strong>Catatan:</strong> Membahas fitur non-polar dan interaksi terarah non-HBD/HBA: efek hidrofobik entropik, penumpukan pi-pi aromatik, interaksi kation-pi, ikatan halogen (lubang-sigma), dan koordinasi logam metaloenzim.</p>
<details>
<summary><h3>A. Efek Hidrofobik sebagai Pendorong Entropi dan Penggantian Air Kantong Terperangkap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan energi bebas pengikatan hidrofobik (&Delta;G<sub>hidrofobik</sub>) dari luas permukaan pelarut yang terkubur (&Delta;SASA).</p>
<h4>Poin bahasan</h4><ul><li>Penyatuan permukaan non-polar membebaskan jaringan air teratur di sekitarnya dan menaikkan entropi (&Delta;S &gt; 0).</li><li>Penggusuran 'air tidak bahagia' terperangkap di kantong sempit memberi keuntungan entalpi sekaligus entropi.</li><li>Fitur HYD memetakan gugus alkil/sikloalkil dengan bola toleransi lebih lebar (1,5–2,0 &Aring;).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;SASA</strong> = perubahan luas permukaan akses pelarut non-polar (&Aring;<sup>2</sup>); <strong>&gamma;</strong> = ~0,10–0,12 kJ/(mol&middot;&Aring;<sup>2</sup>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Aproksimasi empiris: &Delta;G<sub>HYD</sub> &asymp; -&gamma; &middot; &Delta;SASA<sub>non-polar</sub> (~-0,105 kJ/mol per &Aring;<sup>2</sup>).</li><li>Satu gugus -CH<sub>3</sub> terkubur (~30–40 &Aring;<sup>2</sup>) menyumbang sekitar -3,1 s.d. -4,2 kJ/mol.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Siklopentil mengubur &Delta;SASA<sub>non-polar</sub> = 140 &Aring;<sup>2</sup> (&gamma; = 0,105 kJ/(mol&middot;&Aring;<sup>2</sup>)). Hitung &Delta;G<sub>HYD</sub> dan rasio penurunan K<sub>i</sub> pada 298 K.<br><em>Jawab:</em> &Delta;G<sub>HYD</sub> = -0,105 &times; 140 = <strong>-14,70 kJ/mol</strong>. Rasio penurunan K<sub>i</sub> = 10<sup>(14,70 / 5,706)</sup> = <strong>377 kali lipat</strong>.<br><em>Latihan:</em> Berapa &Delta;SASA minimal agar potensi meningkat tepat 10 kali lipat (&Delta;G = -5,706 kJ/mol)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kuantifikasi fitur hidrofobik; termodinamika larutan dibahas di Termodinamika Kimia.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 3 menuju Subbab 3B. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 1 §1.3 &amp; 13; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2.</p>
</details>

<details>
<summary><h3>B. Fitur Cincin Aromatik: Penumpukan pi-pi (Face-to-Face vs Edge-to-Face)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan geometri optimal penumpukan &pi;-&pi; (jarak pusat massa dan sudut antar-normal bidang) untuk kueri fitur aromatik 3D.</p>
<h4>Poin bahasan</h4><ul><li>Cincin aromatik memiliki kuadrupol: kerapatan negatif di atas/bawah bidang dan parsial positif pada tepi hidrogen.</li><li>Geometri stabil: <em>parallel-displaced</em> (d = 3,4–3,8 &Aring;, geser ~1,5 &Aring;) dan <em>T-shaped / edge-to-face</em> (sudut ~90&deg;, d = 4,9–5,2 &Aring;).</li><li>Fitur AR membawa informasi vektor normal bidang cincin selain koordinat pusat massa.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>d<sub>cent</sub></strong> = jarak pusat massa cincin (&Aring;); <strong>&alpha;</strong> = sudut antar-vektor normal bidang.</p>
<h4>Rumus &amp; prosedur</h4><ul><li><em>Parallel-displaced</em>: d<sub>cent</sub> = 3,4–4,5 &Aring;, &alpha; &le; 30&deg;; <em>T-shaped</em>: d<sub>cent</sub> = 4,5–5,5 &Aring;, 60&deg; &le; &alpha; &le; 90&deg;.</li><li>Satu interaksi &pi;-&pi; menyumbang energi bebas sekitar -4 s.d. -8 kJ/mol.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Phe120 dan fenil ligan berjarak d<sub>cent</sub> = 5,0 &Aring; dengan normal n<sub>1</sub> = (0, 0, 1) dan n<sub>2</sub> = (1, 0, 0). Hitung &alpha; dan klasifikasikan.<br><em>Jawab:</em> cos(&alpha;) = 0 &rarr; &alpha; = <strong>90&deg;</strong>; dengan d<sub>cent</sub> = 5,0 &Aring;, interaksinya adalah <strong>T-shaped (edge-to-face)</strong>.<br><em>Latihan:</em> Jika n<sub>2</sub> = (0; 0,259; 0,966) dan d<sub>cent</sub> = 3,8 &Aring;, hitung &alpha; dan tentukan tipenya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada geometri fitur aromatik SBPM/LBPM; orbital molekul benzena dibahas di Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 3A menuju Subbab 3C. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>C. Interaksi Kation-pi pada Reseptor Neurotransmiter dan Kantong Aromatik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memperkirakan energi ikatan kation-&pi; dan merancang penggantian gugus aromatik kaya elektron untuk mengoptimalkan fitur farmakofor.</p>
<h4>Poin bahasan</h4><ul><li>Reseptor amina biogenik memakai 'sangkar aromatik' Trp/Tyr untuk mengikat kepala kationik R-NH<sub>3</sub><sup>+</sup> atau -N<sup>+</sup>(CH<sub>3</sub>)<sub>3</sub>.</li><li>Urutan kekuatan kation-&pi;: Triptofan (indol) &gt; Tirosin (fenol) &gt; Fenilalanin (benzena).</li><li>Gugus penarik elektron (-F, -CF<sub>3</sub>) menurunkan potensial negatif awan &pi; dan melemahkan interaksi kation-&pi;.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>d<sub>cat-&pi;</sub></strong> = jarak kation–pusat cincin (&Aring;); <strong>&theta;<sub>cat</sub></strong> = sudut dari vektor normal cincin ke kation.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kriteria kation-&pi;: d<sub>cat-&pi;</sub> &le; 6,0 &Aring; (optimal 3,5–4,5 &Aring;) dan &theta;<sub>cat</sub> &le; 45&deg;.</li><li>Energi kation-&pi; menyumbang -8 s.d. -16 kJ/mol dan lebih tahan pelarut air dibanding jembatan garam permukaan.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Fluorinasi cincin indol Trp149 melemahkan energi kation-&pi; dari -14,2 kJ/mol menjadi -8,5 kJ/mol pada 298 K. Hitung kenaikan K<sub>d</sub>.<br><em>Jawab:</em> &Delta;&Delta;G = +5,7 kJ/mol &rarr; faktor kenaikan K<sub>d</sub> = 10<sup>(5,7 / 5,706)</sup> &asymp; <strong>10,0 kali lipat</strong>.<br><em>Latihan:</em> Hitung rasio K<sub>d</sub> jika dua fluorin tambahan melemahkan interaksi sebesar +5,7 kJ/mol lagi.</p>
<h4>Batas Cakupan</h4><p>Membahas kation-&pi; sebagai fitur farmakofor; struktur detail tiap subtipe reseptor dibahas di Farmakologi.</p>
<h4>Keterkaitan</h4><p>Memperluas Subbab 3B menuju Subbab 3D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 1 &amp; 24.</p>
</details>

<details>
<summary><h3>D. Ikatan Halogen (Halogen Bonding / Lubang-sigma) sebagai Fitur Farmakofor Terarah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan sudut kontak linear ikatan halogen (~170&deg;–180&deg;) dari kontak hidrofobik serta meranking tren kekuatan Cl &lt; Br &lt; I.</p>
<h4>Poin bahasan</h4><ul><li>Halogen terpolarisasi (Cl, Br, I; tidak F) memiliki lubang-&sigma; bermuatan positif pada perpanjangan sumbu ikatan C-X.</li><li>Lubang-&sigma; berinteraksi sangat terarah dengan akseptor O, N, atau S pada sudut C-X&middot;&middot;&middot;B sekitar 165&deg;–180&deg;.</li><li>Kekuatan meningkat: F &lt;&lt; Cl &lt; Br &lt; I, terutama pada cincin polifluoroaril penarik elektron.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>X</strong> = Cl, Br, I; <strong>B</strong> = basa Lewis akseptor; <strong>R<sub>XB</sub></strong> = d<sub>X&middot;&middot;&middot;B</sub> / (r<sub>vdW,X</sub> + r<sub>vdW,B</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat ikatan halogen: R<sub>XB</sub> &lt; 1,00 dan sudut C-X&middot;&middot;&middot;B &ge; 150&deg;.</li><li>r<sub>vdW</sub>: O = 1,52 &Aring;, Cl = 1,75 &Aring;, Br = 1,85 &Aring;, I = 1,98 &Aring;.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Atom Br (r<sub>vdW</sub> = 1,85 &Aring;) menghadap oksigen karbonil (r<sub>vdW</sub> = 1,52 &Aring;) pada jarak d<sub>Br&middot;&middot;&middot;O</sub> = 3,02 &Aring; dan sudut 172&deg;. Hitung R<sub>XB</sub>.<br><em>Jawab:</em> Jumlah r<sub>vdW</sub> = 1,85 + 1,52 = <strong>3,37 &Aring;</strong>. R<sub>XB</sub> = 3,02 / 3,37 = <strong>0,896</strong> (&lt; 1,00; sudut 172&deg; &rarr; <strong>ikatan halogen kuat</strong>).<br><em>Latihan:</em> Hitung R<sub>XB</sub> jika Br diganti Cl (r<sub>vdW</sub> = 1,75 &Aring;) pada jarak 3,32 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada fitur ikatan halogen farmakofor; sintesis halida aril dibahas di Kimia Organik.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 3C menuju Subbab 3E. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>E. Koordinasi Logam (Metal-Binding Pharmacophores) pada Metaloenzim (ACE, MMP, HDAC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan geometri koordinasi monodentat vs bidentat serta energi pengikatan gugus tiol, karboksilat, dan asam hidroksamat pada Zn<sup>2+</sup>.</p>
<h4>Poin bahasan</h4><ul><li>Sekitar 10% target enzim obat (ACE, MMP, HDAC, karbonat anhidrase) mengandalkan ion Zn<sup>2+</sup> katalitik.</li><li>Gugus pengikat logam (MBP): tiol (kaptopril), karboksilat (enalaprilat), asam hidroksamat -CONHOH (vorinostat, bidentat), dan sulfonamida.</li><li>ZBG menyumbang 40–60% energi ikatan sehingga wajib dipasangkan dengan fitur pengenalan S1/S2 demi selektivitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ZBG</strong> = <em>Zinc-Binding Group</em>; <strong>CN</strong> = bilangan koordinasi (4 tetrahedral atau 5 trigonal bipiramidal pada Zn<sup>2+</sup>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kelat bidentat hidroksamat: O karbonil dan N-O<sup>-</sup> mengikat Zn<sup>2+</sup> pada 1,95–2,20 &Aring; (cincin beranggota 5).</li><li>Efek kelat bidentat lebih stabil 8–15 kJ/mol dibanding monodentat berkat pelepasan entropi ligan air kedua.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penggantian karboksilat monodentat (IC<sub>50</sub> = 1.500 nmol/L) menjadi hidroksamat bidentat pada inhibitor HDAC menurunkan IC<sub>50</sub> ke 15 nmol/L (298 K). Hitung &Delta;&Delta;G.<br><em>Jawab:</em> Rasio potensi = 1.500 / 15 = <strong>100 kali</strong>. &Delta;&Delta;G = -5,706 &middot; log<sub>10</sub>(100) = <strong>-11,41 kJ/mol</strong>.<br><em>Latihan:</em> Berapa IC<sub>50</sub> akhir bila fitur aromatik permukaan menambah -5,71 kJ/mol lagi?</p>
<h4>Batas Cakupan</h4><p>Membahas gugus pengikat logam farmakofor; evolusi penuh inhibitor ACE dibahas di Bab 16D.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 3 menuju Bab 4. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 7 &amp; Case Study 2; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 17.</p>
</details>

</details>

<details>
<summary><h2>Bab 4: Fitur Bermuatan (Ionik), Jembatan Garam, dan Keseimbangan Ionisasi</h2></summary>
<p><strong>Catatan:</strong> Membahas fitur bermuatan positif/negatif pada farmakofor 3D, hukum Coulomb dan konstanta dielektrik, fraksi ionisasi Henderson-Hasselbalch, amina tersier GPCR, anionik karboksilat/tetrazol, serta interaksi dipol.</p>
<details>
<summary><h3>A. Interaksi Elektrostatik Muatan-Muatan (Salt Bridge) dan Ketergantungan Konstanta Dielektrik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung energi interaksi elektrostatik (E<sub>el</sub>) antar-muatan titik pada variasi jarak r dan konstanta dielektrik lokal &epsilon;<sub>r</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Interaksi ionik bekerja pada jarak lebih panjang (1/r) dibanding van der Waals (1/r<sup>6</sup>), menuntun pendekatan awal ligan.</li><li>Konstanta dielektrik (&epsilon;<sub>r</sub>) berubah tajam: ~78,5 di air curah, 20–40 di celah terbuka, dan 4–10 di interior protein.</li><li>Jembatan garam disertai ikatan hidrogen terarah (Arg–Asp) jauh lebih spesifik daripada tarikan muatan tak terarah.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>E<sub>el</sub></strong> = energi elektrostatik (kJ/mol); <strong>q<sub>1</sub>, q<sub>2</sub></strong> = muatan formal; <strong>&epsilon;<sub>r</sub></strong> = dielektrik relatif; <strong>r</strong> = jarak (&Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hukum Coulomb (kJ/mol, r dalam &Aring;): E<sub>el</sub> = (1389,4 &middot; q<sub>1</sub> &middot; q<sub>2</sub>) / (&epsilon;<sub>r</sub> &middot; r).</li><li>Jarak ambang jembatan garam farmakofor: r &le; 4,0 &Aring; (optimal 2,8–3,5 &Aring;).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hitung E<sub>el</sub> antara amina (+1) dan Asp (-1) pada r = 3,0 &Aring; di: (a) permukaan (&epsilon;<sub>r</sub> = 40) dan (b) kantong dalam (&epsilon;<sub>r</sub> = 8).<br><em>Jawab:</em> (a) E<sub>el</sub> = -1389,4 / (40 &times; 3,0) = <strong>-11,58 kJ/mol</strong>. (b) E<sub>el</sub> = -1389,4 / (8 &times; 3,0) = <strong>-57,89 kJ/mol</strong> (5&times; lebih kuat).<br><em>Latihan:</em> Hitung E<sub>el</sub> pada r = 4,0 &Aring; jika &epsilon;<sub>r</sub> = 20.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada model elektrostatik makroskopis; persamaan Poisson-Boltzmann dibahas di Biofisika Komputasi.</p>
<h4>Keterkaitan</h4><p>Dasar bagi Subbab 4B. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 1 §1.3; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2.</p>
</details>

<details>
<summary><h3>B. Persamaan Henderson-Hasselbalch dan Fraksi Spesies Terionisasi pada pH Fisiologis (7,4 vs 5,0 vs 1,5)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung persentase spesies terprotonasi dan netral untuk asam/basa lemah pada pH lambung (1,5), endosom (5,0), dan darah (7,4).</p>
<h4>Poin bahasan</h4><ul><li>Fitur farmakofor ionik aktif hanya jika molekul berada dalam bentuk terionisasi pada pH lokasi target.</li><li>Asam lemah mendominasi bentuk A<sup>-</sup> saat pH &gt; pK<sub>a</sub>; basa lemah mendominasi BH<sup>+</sup> saat pH &lt; pK<sub>a</sub>.</li><li>Banyak obat menyetel pK<sub>a</sub> basa di 7,5–9,0 agar tetap dapat menembus membran namun terprotonasi di reseptor.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>pK<sub>a</sub></strong> = -log<sub>10</sub>(K<sub>a</sub>); <strong>f<sub>ion</sub></strong> = fraksi spesies terionisasi (0–1).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Asam lemah: f<sub>A-</sub> = 1 / [1 + 10<sup>(pK<sub>a</sub> - pH)</sup>].</li><li>Basa lemah: f<sub>BH+</sub> = 1 / [1 + 10<sup>(pH - pK<sub>a</sub>)</sup>].</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hitung f<sub>BH+</sub> amina basa (pK<sub>a</sub> = 8,40) pada darah (pH 7,40) dan endosom (pH 5,00), lalu bandingkan dengan analog pK<sub>a</sub> = 6,40 (pH 7,40).<br><em>Jawab:</em> pK<sub>a</sub> 8,40 di pH 7,40: f<sub>BH+</sub> = 1 / (1 + 10<sup>-1,0</sup>) = <strong>90,9%</strong>; di pH 5,00: <strong>99,96%</strong>. Analog pK<sub>a</sub> 6,40 di pH 7,40: 1 / (1 + 10<sup>1,0</sup>) = <strong>9,1%</strong>.<br><em>Latihan:</em> Hitung f<sub>A-</sub> karboksilat (pK<sub>a</sub> = 4,40) pada pH 7,40 dan pH 1,50.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pengaruh pK<sub>a</sub> terhadap status fitur ionik; absorpsi saluran cerna dibahas di Farmakokinetika.</p>
<h4>Keterkaitan</h4><p>Mengarahkan Subbab 4C dan 4D. Rujukan: Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 11 &amp; 14.</p>
</details>

<details>
<summary><h3>C. Fitur Kationik (Positive Ionizable) pada Amina Tersier Reseptor GPCR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fitur <em>Positive Ionizable</em> (PI) dan pengaruh halangan sterik sekitar N terhadap pembentukan jembatan garam dengan Asp<sup>3.32</sup>.</p>
<h4>Poin bahasan</h4><ul><li>GPCR amina biogenik memiliki aspartat terkonservasi Asp<sup>3.32</sup> pada TM3 sebagai jangkar bermuatan negatif.</li><li>Amina tersier/sekunder menyediakan muatan positif (PI) sekaligus HBD untuk jembatan garam terarah.</li><li>Amina kuaterner (R<sub>4</sub>N<sup>+</sup>) kehilangan HBD dan gagal menembus sawar darah-otak.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PI</strong> = <em>Positive Ionizable</em>; <strong>Asp<sup>3.32</sup></strong> = residu jangkar TM3 GPCR.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kriteria PI: gugus basa pK<sub>a</sub> &ge; 6,5 (fraksi terprotonasi &ge; 10% pada pH 7,4).</li><li>Jarak optimal PI–pusat aromatik pada GPCR aminergik umumnya 4,5–6,5 &Aring;.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Antagonis H<sub>1</sub> beramina tersier (pK<sub>a</sub> = 8,8, K<sub>i</sub> = 5 nM) diubah menjadi amida netral (pK<sub>a</sub> &lt; 0, K<sub>i</sub> &gt; 50.000 nM). Hitung f<sub>PI</sub> awal (pH 7,4) dan penurunan afinitas minimal.<br><em>Jawab:</em> f<sub>PI</sub> = 1 / (1 + 10<sup>-1,4</sup>) = <strong>96,2%</strong>. Penurunan afinitas &gt; 50.000 / 5 = <strong>&gt; 10.000 kali lipat</strong>.<br><em>Latihan:</em> Hitung f<sub>PI</sub> pada pH 7,4 jika pK<sub>a</sub> diturunkan menjadi 7,4.</p>
<h4>Batas Cakupan</h4><p>Membahas fitur PI pada GPCR; transduksi sinyal GPCR dibahas di Biokimia Reseptor.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 4B menuju Subbab 4D. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 8 &amp; 24; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 13.</p>
</details>

<details>
<summary><h3>D. Fitur Anionik (Negative Ionizable) pada Karboksilat, Sulfonamida, dan Bioisoster Tetrazol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan pK<sub>a</sub>, delokalisasi muatan, dan LogD<sub>7,4</sub> antara karboksilat, asil sulfonamida, dan cincin 5-tetrazolil.</p>
<h4>Poin bahasan</h4><ul><li>Karboksilat (-COO<sup>-</sup>, pK<sub>a</sub> 3–5) terionisasi &gt; 99% pada pH 7,4 mengikat Arg/Lys via dua oksigen.</li><li>Tetrazol (pK<sub>a</sub> ~4,9) dan asil sulfonamida (pK<sub>a</sub> ~4,5–5,5) menggantikan -COOH guna menaikkan permeabilitas membran dan menghindari glukuronidasi.</li><li>Bidang delokalisasi muatan negatif keempat N tetrazolat harus sejajar dengan dua O karboksilat di model 3D.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>NI</strong> = <em>Negative Ionizable</em>; <strong>cLogD<sub>7,4</sub></strong> = koefisien distribusi lipofilik pada pH 7,4.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Asam monoprotik: LogD<sub>7,4</sub> = LogP - log<sub>10</sub>(1 + 10<sup>7,4 - pK<sub>a</sub></sup>).</li><li>LogP tetrazol umumnya ~1,0–1,5 satuan lebih tinggi dari karboksilat pada rangka identik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor angiotensin II karboksilat (LogP = 3,20, pK<sub>a</sub> = 4,40) ditukar menjadi tetrazol (LogP = 4,50, pK<sub>a</sub> = 4,90). Hitung LogD<sub>7,4</sub> keduanya pada pH 7,40.<br><em>Jawab:</em> Karboksilat: LogD<sub>7,4</sub> = 3,20 - 3,00 = <strong>0,20</strong> (f<sub>A-</sub> = 99,9%). Tetrazol: LogD<sub>7,4</sub> = 4,50 - 2,50 = <strong>2,00</strong> (f<sub>A-</sub> = 99,68%, permeabilitas naik tajam).<br><em>Latihan:</em> Hitung LogD<sub>7,4</sub> asil sulfonamida dengan LogP = 4,10 dan pK<sub>a</sub> = 5,40.</p>
<h4>Batas Cakupan</h4><p>Fokus pada sifat ionik fitur NI; kimia bioisoster karboksilat dibahas mendalam di Bab 13B.</p>
<h4>Keterkaitan</h4><p>Melengkapi fitur bermuatan menuju Subbab 4E. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>E. Interaksi Dipol-Dipol dan Muatan-Dipol pada Pengenalan Ligan Netral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan arah momen dipol karbonil/nitril terhadap gradien elektrostatik protein dan interaksi multipolar C-F&middot;&middot;&middot;C=O.</p>
<h4>Poin bahasan</h4><ul><li>Gugus ber-dipol tinggi (nitril ~3,8 D, sulfon ~4,5 D, karbonil ~2,7 D) menstabilkan ikatan lewat orientasi antiparalel/ortogonal terhadap dipol peptida.</li><li>Interaksi multipolar ortogonal C-F&middot;&middot;&middot;C<sup>&delta;+</sup>=O (jarak 2,8–3,5 &Aring;) lazim memperkuat selektivitas protease dan kinase.</li><li>Energi dipol-dipol meluruh lebih cepat (1/r<sup>3</sup> s.d. 1/r<sup>6</sup>) daripada interaksi ionik (1/r).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&mu;</strong> = momen dipol (Debye, D); <strong>r</strong> = jarak pusat dipol (&Aring;); <strong>E<sub>dipol</sub></strong> = energi interaksi dipol.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Dipol tetap: E<sub>dipol-dipol</sub> &prop; -(&mu;<sub>1</sub> &middot; &mu;<sub>2</sub>) / (&epsilon;<sub>r</sub> &middot; r<sup>3</sup>).</li><li>Karena bergantung pada 1/r<sup>3</sup>, pergeseran jarak 1 &Aring; mengubah energi jauh lebih tajam daripada interaksi ion-ion.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dua dipol antiparalel pada r = 3,2 &Aring; menyumbang E<sub>1</sub> = -6,0 kJ/mol. Bila jarak bergeser ke r = 4,0 &Aring;, hitung E<sub>2</sub> menurut hukum 1/r<sup>3</sup>.<br><em>Jawab:</em> E<sub>2</sub> = -6,0 &times; (3,2 / 4,0)<sup>3</sup> = -6,0 &times; 0,512 = <strong>-3,07 kJ/mol</strong>.<br><em>Latihan:</em> Hitung rasio E<sub>2</sub>/E<sub>1</sub> apabila jarak memendek dari 3,6 &Aring; menjadi 3,0 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada peran momen dipol farmakofor netral; medan gaya elektrostatik lengkap dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 4 menuju Bab 5. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3 §3.2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 1 &amp; 13.</p>
</details>

</details>

<details>
<summary><h2>Bab 5: Konformasi Bioaktif dan Representasi Geometris 3D Farmakofor</h2></summary>
<p><strong>Catatan:</strong> Membahas geometri 3D farmakofor: konformasi minimum global vs bioaktif terikat, energi regangan dan penalti entropi rotasi, matriks jarak dan toleransi bola fitur, volume eksklusi sterik, serta model kiralitas tiga titik.</p>
<details>
<summary><h3>A. Konformasi Energi Minimum Global vs Konformasi Bioaktif Terikat (Bound Conformation)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan konformer minimum global dari konformer bioaktif terikat serta mengevaluasi jendela energi pembangkitan konformer.</p>
<h4>Poin bahasan</h4><ul><li>Dalam kompleks protein-ligan, konformer bioaktif terikat sering bukan konformer minimum global di larutan.</li><li>Ligan fleksibel dapat mengadopsi konformasi berenergi sedikit lebih tinggi agar seluruh fitur farmakofornya selaras dengan kantong.</li><li>Pembangkitan konformer menyimpan ensembel dalam jendela &Delta;E<sub>cut</sub> ~10–20 kkal/mol (40–85 kJ/mol) di atas minimum global.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>E<sub>min</sub></strong> = energi minimum global; <strong>E<sub>bio</sub></strong> = energi internal konformer terikat; <strong>&Delta;E<sub>cut</sub></strong> = batas jendela konformer.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Distribusi Boltzmann: P<sub>bio</sub> / P<sub>min</sub> = exp(-(E<sub>bio</sub> - E<sub>min</sub>) / RT).</li><li>Pada 298 K (RT = 2,478 kJ/mol), selisih 5,71 kJ/mol menurunkan populasi bebas 10 kali lipat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Konformer bioaktif berada 8,56 kJ/mol di atas minimum global pada 298 K. Hitung rasio populasi P<sub>bio</sub>/P<sub>min</sub> dan penurunan afinitas K<sub>i</sub>.<br><em>Jawab:</em> P<sub>bio</sub>/P<sub>min</sub> = exp(-8,56 / 2,478) = <strong>0,0316 (3,16%)</strong>. Penalti +8,56 kJ/mol menurunkan K<sub>i</sub> sebesar 10<sup>(8,56/5,706)</sup> = <strong>31,6 kali lipat</strong>.<br><em>Latihan:</em> Hitung P<sub>bio</sub>/P<sub>min</sub> bila selisih energinya 2,48 kJ/mol.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada konsep konformasi bioaktif farmakofor; analisis konformasi alkana/sikloheksana dasar dibahas di Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Menuju Subbab 5B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 §13.3.</p>
</details>

<details>
<summary><h3>B. Energi Regangan Konformasional (Conformational Strain Energy) dan Penalti Entropi Pembekuan Rotasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penalti entropi (&Delta;G<sub>rot</sub>) akibat pembekuan N<sub>rot</sub> ikatan tunggal serta efek penguncian konformasi terhadap K<sub>i</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Setiap ikatan sp<sup>3</sup>–sp<sup>3</sup> bebas memiliki ~3 konformer stabil (<em>anti</em>, <em>gauche+</em>, <em>gauche-</em>).</li><li>Pembekuan 1 ikatan berputar membebani entropi -T&Delta;S<sub>rot</sub> sekitar +3,0 hingga +4,2 kJ/mol pada 298 K.</li><li>Energi regangan internal harus tetap di bawah 20–25 kJ/mol agar kompensasi pengikatan tetap menguntungkan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>rot</sub></strong> = ikatan berputar yang membeku; <strong>&Delta;G<sub>rot</sub></strong> = penalti entropi pembekuan (kJ/mol).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Model pembekuan: &Delta;G<sub>rot</sub> = N<sub>rot</sub> &middot; w<sub>rot</sub> (w<sub>rot</sub> &asymp; 3,0–4,2 kJ/mol per ikatan pada 298 K).</li><li>Aturan Veber: N<sub>rot</sub> &le; 10 mendukung bioavailabilitas oral sekaligus menekan penalti entropi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Analog A (6 ikatan berotasi membeku) dan Analog B (siklik kaku, 1 ikatan membeku) memiliki &Delta;G<sub>interaksi</sub> = -52,0 kJ/mol (w<sub>rot</sub> = 3,5 kJ/mol pada 298 K). Hitung &Delta;G<sub>neto</sub> dan rasio potensi B/A.<br><em>Jawab:</em> &Delta;G<sub>A</sub> = -52,0 + 21,0 = <strong>-31,0 kJ/mol</strong>; &Delta;G<sub>B</sub> = -52,0 + 3,5 = <strong>-48,5 kJ/mol</strong>. &Delta;&Delta;G = -17,5 kJ/mol &rarr; B unggul 10<sup>(17,5/5,706)</sup> = <strong>1.167 kali lipat</strong>.<br><em>Latihan:</em> Hitung rasio potensi bila N<sub>rot</sub> turun dari 6 ke 3.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kuantifikasi penalti rotasi; strategi penguncian cincin dibahas di Bab 12C.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 5A ke Subbab 5C. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.2.</p>
</details>

<details>
<summary><h3>C. Matriks Jarak Antar-Fitur, Sudut Torsional, dan Toleransi Bola Fitur (Feature Tolerance Spheres)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun matriks jarak simetris untuk model 4-fitur dan menghitung RMSD kecocokan terhadap bola toleransi berjejari R<sub>i</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Setiap fitur diwakili titik pusat dan bola toleransi R<sub>i</sub> (1,0–1,6 &Aring; untuk HBD/HBA/AR; 1,5–2,0 &Aring; untuk HYD).</li><li>Matriks jarak d<sub>ij</sub> bersifat invarian rotasi-translasi sehingga mempercepat pencocokan awal.</li><li>Melebarkan R<sub>i</sub> menaikkan <em>recall</em> namun menambah positif palsu (menurunkan presisi).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>D</strong> = matriks jarak n &times; n; <strong>R<sub>i</sub></strong> = jejari toleransi fitur ke-i (&Aring;); <strong>RMSD</strong> = simpangan akar kuadrat rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ketaksamaan segitiga: d<sub>ik</sub> &le; d<sub>ij</sub> + d<sub>jk</sub>.</li><li>RMSD ter-align: RMSD = [(1/n) &Sigma;<sub>i=1..n</sub> ||p<sub>i</sub> - q<sub>i</sub>||<sup>2</sup>]<sup>1/2</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Empat fitur ter-align memiliki simpangan ||&Delta;r|| = (0,40; 0,60; 0,50; 0,70) &Aring;. Hitung RMSD dan cek ambang &le; 0,60 &Aring;.<br><em>Jawab:</em> Jumlah kuadrat = 0,16 + 0,36 + 0,25 + 0,49 = 1,26 &Aring;<sup>2</sup>; rata-rata = 0,315 &Aring;<sup>2</sup>; RMSD = (0,315)<sup>1/2</sup> = <strong>0,561 &Aring;</strong> (&le; 0,60 &Aring;, <strong>lolos</strong>).<br><em>Latihan:</em> Hitung RMSD baru jika ||&Delta;r<sub>4</sub>|| = 1,10 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada representasi bola fitur dan RMSD; basis data konformer dibahas di Bab 11A.</p>
<h4>Keterkaitan</h4><p>Menuju Subbab 5D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>D. Volume Eksklusi (Exclusion Volumes) sebagai Representasi Sterik Dinding Reseptor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan bola volume eksklusi (XVOL) dari dinding reseptor (SBPM) atau analog inaktif meruah (LBPM) untuk memblokir benturan sterik.</p>
<h4>Poin bahasan</h4><ul><li>XVOL menandai ruang terlarang yang ditempati atom residu dinding kantong protein.</li><li>Di SBPM, XVOL diletakkan pada atom reseptor dalam radius 4–6 &Aring; dari ligan (r<sub>excl</sub> ~1,0–1,5 &Aring;); di LBPM diturunkan dari analog inaktif meruah.</li><li>Penambahan 10–30 bola XVOL terkalibrasi memangkas positif palsu PBVS sebesar 50–85%.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>XVOL<sub>k</sub></strong> = bola eksklusi berpusat di c<sub>k</sub> dengan jejari r<sub>excl,k</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat bebas benturan: d(atom, c<sub>k</sub>) &gt; r<sub>excl,k</sub> untuk setiap atom berat ligan ter-align.</li><li>Ukuran r<sub>excl</sub> dikalibrasi dari jejari van der Waals atom protein tanpa menolak ligan aktif fleksibel.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bola XVOL di c<sub>1</sub> = (3,0; 4,0; 0,0) &Aring; berjejari r<sub>excl</sub> = 1,40 &Aring;. Atom metil terdekat Kandidat A di (4,0; 4,8; 0,0) &Aring; dan Kandidat B di (4,5; 5,2; 0,0) &Aring;. Tentukan mana yang ditolak.<br><em>Jawab:</em> d<sub>A</sub> = [1,00 + 0,64]<sup>1/2</sup> = <strong>1,28 &Aring;</strong> (&le; 1,40 &rarr; <strong>ditolak</strong>). d<sub>B</sub> = [2,25 + 1,44]<sup>1/2</sup> = <strong>1,92 &Aring;</strong> (&gt; 1,40 &rarr; <strong>lolos</strong>).<br><em>Latihan:</em> Tentukan status Kandidat C di (3,8; 5,1; 0,0) &Aring;.</p>
<h4>Batas Cakupan</h4><p>Membahas kendala sterik bola eksklusi; penyusunan XVOL otomatis dibahas di Bab 9A.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 5C menuju Subbab 5E. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 6 &amp; 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>E. Kiralitas, Enantiomer, dan Model Pengenalan Tiga Titik Easson-Stedman (Rasio Eudismik)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio eudismik (ER) dan indeks eudismik (EI) serta memverifikasi kapan inversi pusat kiral memutus satu titik kontak farmakofor.</p>
<h4>Poin bahasan</h4><ul><li>Hipotesis Easson-Stedman: eutomer menempelkan 3 gugus pengikat sekaligus pada reseptor, sedangkan distomer maksimal hanya 2 gugus.</li><li>Hukum Pfeiffer: semakin poten suatu obat kiral, semakin tinggi rasio eudismiknya.</li><li>Pencocokan 3D tanpa refleksi cermin (<em>chiral matching</em>) menolak distomer kecuali memiliki simetri semu.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ER</strong> = IC<sub>50,dist</sub> / IC<sub>50,eut</sub>; <strong>EI</strong> = log<sub>10</sub>(ER) = pIC<sub>50,eut</sub> - pIC<sub>50,dist</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Energi diskriminasi kiral (298 K): &Delta;&Delta;G<sub>kiral</sub> = -5,706 &middot; EI kJ/mol.</li><li>ER = 1 menandakan pusat kiral di gugus penonton; ER &ge; 100 menandakan pusat kiral mengendalikan fitur farmakofor inti.</li></ul>
<h4>Contoh &amp; latihan</h4><p>(R)-isoproterenol memiliki K<sub>i</sub> = 2,5 nmol/L dan (S)-isoproterenol K<sub>i</sub> = 2.500 nmol/L (298 K). Hitung ER, EI, dan &Delta;&Delta;G<sub>kiral</sub>.<br><em>Jawab:</em> ER = 2.500 / 2,5 = <strong>1.000</strong>; EI = log<sub>10</sub>(1.000) = <strong>3,00</strong>; &Delta;&Delta;G<sub>kiral</sub> = -5,706 &times; 3,00 = <strong>-17,12 kJ/mol</strong>.<br><em>Latihan:</em> Hitung ER dan &Delta;&Delta;G<sub>kiral</sub> ibuprofen jika (S) ber-IC<sub>50</sub> = 1,2 &mu;M dan (R) = 180 &mu;M.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada analisis kuantitatif kiralitas farmakofor; tata nama R/S CIP dibahas di Buku 01–06.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 5 menuju Bab 6. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 &amp; 24.</p>
</details>

</details>

<details>
<summary><h2>Bab 6: Auxofor: Klasifikasi, Mekanisme Modulasi, dan Efek Elektronik-Sterik</h2></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme auxofor: modulasi elektron Hammett, perisai sterik, efek metil ajaib, rantai pelarut terarah ke pelarut curah, serta pemilahan terhadap toksofor dan PAINS.</p>
<details>
<summary><h3>A. Auxofor Penarik dan Pendorong Elektron: Modulasi Kerapatan Elektron Cincin Farmakofor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi arah perubahan pK<sub>a</sub> atau kekuatan ikatan fitur farmakofor menggunakan konstanta substituen Hammett (&sigma;).</p>
<h4>Poin bahasan</h4><ul><li>EWG (-CF<sub>3</sub>, -CN, -SO<sub>2</sub>Me, &sigma; &gt; 0) menurunkan kerapatan elektron cincin sehingga menurunkan pK<sub>a</sub> fenol/anilina tetangga dan melemahkan HBA.</li><li>EDG (-OMe, -NMe<sub>2</sub>, -Me, &sigma; &lt; 0) menaikkan kerapatan awan &pi; untuk memperkuat interaksi kation-&pi;.</li><li>Penyetelan EWG/EDG juga menstabilkan cincin aromatik terhadap oksidasi CYP tanpa menggeser titik farmakofor 3D.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&sigma;</strong> = konstanta Hammett (&sigma;<sub>p</sub> / &sigma;<sub>m</sub>); <strong>&rho;</strong> = konstanta sensitivitas.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Persamaan Hammett pK<sub>a</sub>: pK<sub>a</sub>(substituen) = pK<sub>a</sub>(induk) - &rho; &middot; &sigma;.</li><li>Nilai &rho; (air, 298 K): asam benzoat = 1,00; fenol = 2,23; ion anilinium = 2,89.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Fenol farmakofor (pK<sub>a,induk</sub> = 10,00, &rho; = 2,23) dipasangi para-CN (&sigma;<sub>p</sub> = +0,66) atau para-OCH<sub>3</sub> (&sigma;<sub>p</sub> = -0,27). Hitung pK<sub>a</sub> keduanya.<br><em>Jawab:</em> para-CN: pK<sub>a</sub> = 10,00 - (2,23 &times; 0,66) = <strong>8,53</strong>; para-OCH<sub>3</sub>: pK<sub>a</sub> = 10,00 - (2,23 &times; (-0,27)) = <strong>10,60</strong>.<br><em>Latihan:</em> Hitung pK<sub>a</sub> turunan para-Cl (&sigma;<sub>p</sub> = +0,23) pada seri fenol tersebut.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada modulasi elektronik auxofor; regresi multiparameter Hansch dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 6 menuju Subbab 6B. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 &amp; 18.</p>
</details>

<details>
<summary><h3>B. Auxofor Lipofilik dan Pelindung Sterik (Steric Shielding) terhadap Degradasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang penempatan perisai sterik penghalang serangan hidrolitik sambil menjaga akses fitur farmakofor ke reseptor.</p>
<h4>Poin bahasan</h4><ul><li>Gugus metil/etil <em>ortho</em> di sebelah amida atau ester (lidokain, metisilin) memblokir serangan Bürgi-Dunitz (107&deg;) oleh esterase/&beta;-laktamase.</li><li>Perisai sterik juga memutar torsi biaril keluar dari koplanaritas sehingga mematahkan penumpukan kristal dan menaikkan kelarutan.</li><li>Penempatannya harus bebas benturan terhadap volume eksklusi target (Bab 5D).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>E<sub>s</sub></strong> = parameter sterik Taft; <strong>t<sub>1/2,hid</sub></strong> = waktu paruh hidrolisis.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Laju orde pertama semu: t<sub>1/2</sub> = 0,693 / k<sub>hid</sub>.</li><li>Penurunan k<sub>hid</sub> sebesar faktor f memperpanjang t<sub>1/2</sub> tepat f kali lipat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Obat ber-ester terhidrolisis dengan t<sub>1/2</sub> = 12 menit (k<sub>1</sub> = 0,0578 menit<sup>-1</sup>). Penambahan dua metil <em>ortho</em> menurunkan k<sub>2</sub> = 0,00289 menit<sup>-1</sup>. Hitung t<sub>1/2</sub> baru dan faktor perpanjangan.<br><em>Jawab:</em> t<sub>1/2,baru</sub> = 0,693 / 0,00289 = <strong>240 menit (4,0 jam)</strong>; stabilitas naik 240 / 12 = <strong>20 kali lipat</strong>.<br><em>Latihan:</em> Hitung k<sub>3</sub> jika t<sub>1/2</sub> diperpanjang hingga 12 jam (720 menit).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada fungsi sterik pelindung stabilitas; kinetika metabolisme CYP450 dibahas di Buku 32.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 6B ke Subbab 6C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14 §14.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15.</p>
</details>

<details>
<summary><h3>C. Efek Metil Ajaib (Magic Methyl Effect): Kunci Konformasional dan Pengisian Kantong Mikro</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedah kontribusi energi ganda efek metil ajaib (kunci konformasi + pengisian kantong mikro) untuk memandu <em>methyl scan</em>.</p>
<h4>Poin bahasan</h4><ul><li>Satu gugus metil normalnya hanya menaikkan potensi 2–5&times; (-2 s.d. -4 kJ/mol).</li><li>Pada <em>Magic Methyl Effect</em> (&ge; 100&times;, &Delta;&Delta;G &le; -11,4 kJ/mol), metil mengunci dihedral konformer bioaktif (~6–8 kJ/mol) sekaligus mengisi sub-kantong hidrofobik terisolasi (~5–7 kJ/mol).</li><li>Sering dijumpai pada penguncian biaril atau posisi <em>ortho</em> inhibitor kinase dan protease.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;&Delta;G<sub>MM</sub></strong> = &Delta;&Delta;G<sub>konformasi</sub> + &Delta;&Delta;G<sub>kantong</sub> (&le; -11,4 kJ/mol untuk &ge; 100&times;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Dekomposisi energi: &Delta;&Delta;G<sub>MM</sub> = -5,706 &middot; log<sub>10</sub>(IC<sub>50,H</sub> / IC<sub>50,Me</sub>).</li><li>Sinergi penguncian konformasi (-7 kJ/mol) + kantong (-5,5 kJ/mol) menghasilkan -12,5 kJ/mol.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penggantian 1 atom H menjadi metil menurunkan IC<sub>50</sub> dari 450 nmol/L ke 1,8 nmol/L (298 K). Jika energi penguncian konformasi = -7,9 kJ/mol, hitung rasio potensi, total &Delta;&Delta;G<sub>MM</sub>, dan porsi kantong.<br><em>Jawab:</em> Rasio = 450 / 1,8 = <strong>250 kali</strong>. Total &Delta;&Delta;G<sub>MM</sub> = -5,706 &middot; log<sub>10</sub>(250) = <strong>-13,68 kJ/mol</strong>. Porsi kantong = -13,68 - (-7,90) = <strong>-5,78 kJ/mol</strong>.<br><em>Latihan:</em> Berapa IC<sub>50</sub> jika metil hanya mengisi kantong (-5,78 kJ/mol)?</p>
<h4>Batas Cakupan</h4><p>Fokus pada mekanisme efek metil ajaib; pemindaian substituen seri analog dibahas di Buku 29.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 6B menuju Subbab 6D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13.</p>
</details>

<details>
<summary><h3>D. Auxofor Pelarut (Solubilizing Chains): Gugus Morfolin, Piperazin, dan Rantai Polar Terarah ke Pelarut</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih titik penempelan rantai pelarut (<em>solvent-exposed vector</em>) serta mengkuantifikasi perbaikan kelarutan dan LLE.</p>
<h4>Poin bahasan</h4><ul><li>Inti farmakofor aromatik kerap ber-LogP tinggi dan kelarutan &lt; 10 &mu;mol/L.</li><li>Penempelan ekor polar pada vektor yang menghadap pelarut curah menaikkan kelarutan tanpa merusak kontak kantong.</li><li>Morfolin (pK<sub>a</sub> ~6,2–7,4), N-metilpiperazin (pK<sub>a</sub> ~8,0), atau sulfon menurunkan LogD<sub>7,4</sub> dan memutus penumpukan kristal.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>S</strong> = kelarutan air (&mu;mol/L); <strong>LLE</strong> = pIC<sub>50</sub> - cLogP.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Target auxofor pelarut: &Delta;pIC<sub>50</sub> &asymp; 0, cLogP turun 1–2 satuan, sehingga LLE naik +1 s.d. +2 satuan.</li><li>Persamaan Yalkowsky umum: log<sub>10</sub>(S<sub>molar</sub>) &asymp; 0,5 - 0,01(T<sub>m</sub> - 25) - cLogP.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor (pIC<sub>50</sub> = 7,70, cLogP = 4,80, S = 4 &mu;mol/L) dipasangi morfolinopropil menghasilkan pIC<sub>50</sub> = 7,60, cLogP = 2,90, dan S = 320 &mu;mol/L. Hitung &Delta;LLE dan kenaikan kelarutan.<br><em>Jawab:</em> LLE<sub>awal</sub> = <strong>2,90</strong>; LLE<sub>akhir</sub> = <strong>4,70</strong> (naik <strong>+1,80 satuan</strong>). Kelarutan naik 320 / 4 = <strong>80 kali lipat</strong>.<br><em>Latihan:</em> Hitung LLE jika auxofor lain memberi pIC<sub>50</sub> = 7,90 dan cLogP = 3,50.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada desain auxofor pelarut vektor bebas; formulasi garam dan dispersi padat dibahas di Farmasetika.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 6C menuju Subbab 6E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 &amp; 27; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14 &amp; 22.</p>
</details>

<details>
<summary><h3>E. Pembedaan Auxofor Penguat Potensi vs Toksofors dan Gugus Reaktif (PAINS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali motif PAINS (rodanin, kuinon, katekol, akseptor Michael tak selektif) serta menerapkan filter struktural sebelum menetapkan farmakofor.</p>
<h4>Poin bahasan</h4><ul><li>PAINS bereaksi kovalen tak spesifik, mengkelat logam jejak, membentuk agregat koloid, atau memproduksi H<sub>2</sub>O<sub>2</sub> di bufer.</li><li>Potensi tinggi dari PAINS atau toksofor (nitroaromatik, anilin mutagenik) bersifat semu dan gagal dioptimasi.</li><li>Filter PAINS dan <em>structural alerts</em> dijalankan bersama PBVS agar auxofor sejati tidak tertukar pengganggu uji.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PAINS</strong> = <em>Pan-Assay Interference Compounds</em>; <strong>n<sub>H</sub></strong> = koefisien Hill kurva dosis-respons.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ciri agregator/PAINS: koefisien Hill curam n<sub>H</sub> &gt; 2,0 atau aktivitas hilang oleh detergen Triton X-100 0,01%.</li><li>Indeks struktur bersih: 0 peringatan PAINS dan 0 peringatan agregasi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Senyawa X (IC<sub>50</sub> = 0,8 &mu;M, n<sub>H</sub> = 3,2; menjadi 85 &mu;M dengan Triton X-100) vs Senyawa Y (IC<sub>50</sub> = 1,2 &mu;M, n<sub>H</sub> = 1,05; menjadi 1,4 &mu;M dengan detergen). Hitung rasio pergeseran dan tentukan statusnya.<br><em>Jawab:</em> X bergeser 85 / 0,8 = <strong>106 kali</strong> (n<sub>H</sub> = 3,2 &rarr; <strong>agregator palsu</strong>). Y bergeser 1,4 / 1,2 = <strong>1,17 kali</strong> (n<sub>H</sub> = 1,05 &rarr; <strong>inhibitor 1:1 sejati</strong>).<br><em>Latihan:</em> Mengapa rodanin yang tetap aktif dengan Triton X-100 tetap dicurigai sebelum diklaim reversibel?</p>
<h4>Batas Cakupan</h4><p>Fokus pada penyaringan PAINS dan toksofor; toksikologi metabolik dibahas di Buku 32.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 6 menuju Bab 7. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 §III; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 12.</p>
</details>

</details>

<details>
<summary><h2>Bab 7: Dekonstruksi Molekul dan Identifikasi Farmakofor secara Eksperimental</h2></summary>
<p><strong>Catatan:</strong> Membahas metode eksperimental untuk menyingkap farmakofor inti dari bahan alam atau hit kompleks: pendekatan disjungtif, konjungtif/fragment merging, penghilangan gugus fungsi, pemetaan Andrews, serta metrik efisiensi ligan (LE dan LLE).</p>
<details>
<summary><h3>A. Pendekatan Disjungtif (Disjunctive Approach): Penyederhanaan Struktur Bahan Alam (Morfin ke Petidin)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pengurangan pusat kiral, bobot molekul (MW), dan atom berat saat menyederhanakan morfin menuju petidin.</p>
<h4>Poin bahasan</h4><ul><li>Pendekatan disjungtif memangkas cincin/gugus non-esensial bahan alam (morfin: 5 cincin, 5 pusat kiral) sambil memantau retensi aktivitas.</li><li>Pemangkasan bertahap: morfin (5 cincin) &rarr; morfinan &rarr; benzomorfan &rarr; 4-fenilpiperidin (petidin, 2 cincin) &rarr; metadon.</li><li>Petidin (0 pusat kiral) membuktikan farmakofor opioid inti cukup berupa cincin aromatik, C kuaterner, dan etil-amina tersier.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>MW</strong> = bobot molekul (g/mol); <strong>N<sub>kiral</sub></strong> = pusat stereogenik; <strong>Fsp<sup>3</sup></strong> = fraksi karbon sp<sup>3</sup>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Rasio pemangkasan: &Delta;N<sub>heavy</sub>% = (N<sub>heavy,awal</sub> - N<sub>heavy,akhir</sub>) / N<sub>heavy,awal</sub> &times; 100%.</li><li>Kriteria sukses: N<sub>heavy</sub> turun &ge; 20% dengan retensi afinitas terapeutik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Morfin (MW = 285,3 g/mol, N<sub>heavy</sub> = 21, N<sub>kiral</sub> = 5) disederhanakan menjadi petidin (MW = 247,3 g/mol, N<sub>heavy</sub> = 18, N<sub>kiral</sub> = 0). Hitung % pengurangan N<sub>heavy</sub>, MW, dan pusat kiral.<br><em>Jawab:</em> N<sub>heavy</sub> turun (21 - 18)/21 = <strong>14,3%</strong>; MW turun (285,3 - 247,3)/285,3 = <strong>13,3%</strong>; pusat kiral turun <strong>100% (5 &rarr; 0)</strong>.<br><em>Latihan:</em> Hitung % pengurangan N<sub>heavy</sub> bila petidin dipangkas ke fragmen fenil-etilamina (N<sub>heavy</sub> = 11).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada strategi disjungtif; evolusi lengkap opioid dan antagonisnya dibahas di Bab 16A.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 1D ke Subbab 7B. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 24.</p>
</details>

<details>
<summary><h3>B. Pendekatan Konjungtif dan Fragment Merging dalam Membangun Farmakofor Gabungan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung energi bebas pengikatan gabungan berdasarkan koefisien keterhubungan entropik pada <em>fragment merging</em>.</p>
<h4>Poin bahasan</h4><ul><li>Dalam FBLD, fragmen (MW &lt; 300 Da) mengikat lemah (K<sub>d</sub> 100 &mu;M–5 mM) namun ber-LE tinggi.</li><li>Penggabungan dua fragmen di sub-kantong berdekatan memberi energi bebas melebihi penjumlahan langsung karena penalti entropi badan kaku hanya dibayar sekali.</li><li>Contoh klasik: metotreksat menggabungkan cincin pteridin dan PABA-glutamat.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;G<sub>1</sub>, &Delta;G<sub>2</sub></strong> = energi pengikatan tiap fragmen; <strong>&Delta;G<sub>s</sub></strong> = biaya entropi badan kaku (~+12 s.d. +20 kJ/mol).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Persamaan Jencks: &Delta;G<sub>12</sub> = &Delta;G<sub>1</sub> + &Delta;G<sub>2</sub> - &Delta;G<sub>s</sub> + &Delta;G<sub>regangan</sub>.</li><li>Dalam K<sub>d</sub>: K<sub>d,12</sub> = (K<sub>d,1</sub> &middot; K<sub>d,2</sub>) / C<sub>eff</sub> (C<sub>eff</sub> tipikal 10<sup>2</sup>–10<sup>4</sup> mol/L).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Fragmen A (K<sub>d,1</sub> = 5,0 &times; 10<sup>-4</sup> M) dan B (K<sub>d,2</sub> = 2,0 &times; 10<sup>-4</sup> M) ditautkan kaku dengan C<sub>eff</sub> = 1.000 M tanpa regangan. Hitung K<sub>d,12</sub> dan peningkatan terhadap B.<br><em>Jawab:</em> K<sub>d,12</sub> = (5,0 &times; 10<sup>-4</sup> &times; 2,0 &times; 10<sup>-4</sup>) / 1.000 = <strong>1,0 &times; 10<sup>-10</sup> M (0,10 nM)</strong>; meningkat <strong>2.000.000 kali lipat</strong>.<br><em>Latihan:</em> Hitung K<sub>d,12</sub> jika C<sub>eff</sub> hanya 10 mol/L.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada termodinamika penggabungan fragmen; desain multi-target dan PROTAC dibahas di Bab 15 dan 17D.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 7A menuju Subbab 7C. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.1; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 12.</p>
</details>

<details>
<summary><h3>C. Uji Penghilangan Gugus Fungsi (Functional Group Deletion / Alanine-like Ligand Scanning)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menginterpretasikan data penghapusan gugus fungsi untuk memilah farmakofor primer, auxofor sekunder, atau gugus penonton.</p>
<h4>Poin bahasan</h4><ul><li>Penghilangan gugus satu per satu (-OH &rarr; -H, -NH<sub>2</sub> &rarr; -H) mengukur kontribusi nyata tiap fitur.</li><li>Kenaikan K<sub>i</sub> &ge; 50–100&times; (&Delta;&Delta;G &ge; 9,7–11,4 kJ/mol) menandakan farmakofor esensial.</li><li>Penurunan K<sub>i</sub> pasca-penghapusan menandakan benturan sterik atau desolvasi tak terkompensasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;&Delta;G<sub>del</sub></strong> = +5,706 &middot; log<sub>10</sub>(K<sub>i,del</sub> / K<sub>i,induk</sub>) kJ/mol pada 298 K.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Klasifikasi: &Delta;&Delta;G<sub>del</sub> &ge; +10 kJ/mol (Farmakofor primer); +3 s.d. +10 kJ/mol (Auxofor); -2 s.d. +2 kJ/mol (Penonton).</li><li>Bandingkan -OH vs -OCH<sub>3</sub> vs -F vs -H untuk memisahkan peran HBD, HBA, dan sterik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Induk (K<sub>i</sub> = 10 nM, 298 K) diuji 3 analog penghapusan: Analog 1 (-NH<sub>2</sub> dihapus, K<sub>i</sub> = 2.500 nM), Analog 2 (-OCH<sub>3</sub> dihapus, K<sub>i</sub> = 14 nM), Analog 3 (siklopropil dihapus, K<sub>i</sub> = 120 nM). Hitung &Delta;&Delta;G<sub>del</sub> dan perannya.<br><em>Jawab:</em> <strong>Analog 1:</strong> +5,706&middot;log<sub>10</sub>(250) = <strong>+13,68 kJ/mol</strong> (<strong>Farmakofor primer</strong>). <strong>Analog 2:</strong> +5,706&middot;log<sub>10</sub>(1,4) = <strong>+0,83 kJ/mol</strong> (<strong>Penonton</strong>). <strong>Analog 3:</strong> +5,706&middot;log<sub>10</sub>(12) = <strong>+6,16 kJ/mol</strong> (<strong>Auxofor</strong>).<br><em>Latihan:</em> Klasifikasikan gugus bila penghapusannya menghasilkan K<sub>i</sub> = 4 nM.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada penghapusan gugus pemetaan farmakofor; matriks SAR lengkap dibahas di Buku 29.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 7C ke Subbab 7D. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 §13.1; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>D. Pemetaan Kontribusi Energi Bebas Pengikatan per Gugus Fungsi (Tabel Andrews)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung skor energi bebas teoretis Andrews dan membandingkannya dengan &Delta;G eksperimental untuk mendeteksi fitur terbuang.</p>
<h4>Poin bahasan</h4><ul><li>Andrews menaksir energi rata-rata per gugus fungsi setelah mengoreksi penalti badan kaku (+58,6 kJ/mol) dan ikatan berputar (+2,9 kJ/mol per DOF).</li><li>Tarikan rata-rata (kJ/mol): -COO<sup>-</sup> (34,3), -PO<sub>3</sub><sup>2-</sup> (41,8), -N<sup>+</sup> (48,1), -OH (10,5), -C=O (14,2), -O- (4,6), C<sub>sp2</sub> (2,9), C<sub>sp3</sub> (3,3).</li><li>Jika &Delta;G<sub>eksp</sub> jauh lebih lemah dari &Delta;G<sub>Andrews</sub>, ada gugus yang tidak berinteraksi optimal atau terbentur sterik.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;G<sub>Andrews</sub></strong> = +58,6 + 2,9&middot;n<sub>DOF</sub> - &Sigma;(n<sub>i</sub>&middot;E<sub>i</sub>) kJ/mol.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Nilai E<sub>i</sub> dihitung positif sebagai besar tarikan gugus ke reseptor.</li><li>Selisih &Delta;G<sub>eksp</sub> - &Delta;G<sub>pred</sub> &gt; +15 kJ/mol menandakan fitur polar terbuang/desolvasi mahal.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan kationik memiliki 1 -N<sup>+</sup> (48,1), 1 -OH (10,5), 6 C<sub>sp2</sub> (17,4), 4 C<sub>sp3</sub> (13,2), dan n<sub>DOF</sub> = 3. Hitung &Delta;G<sub>Andrews</sub>.<br><em>Jawab:</em> Tarikan = 48,1 + 10,5 + 17,4 + 13,2 = <strong>89,2 kJ/mol</strong>. Penalti = 58,6 + 3(2,9) = <strong>67,3 kJ/mol</strong>. &Delta;G<sub>Andrews</sub> = +67,3 - 89,2 = <strong>-21,9 kJ/mol</strong>.<br><em>Latihan:</em> Hitung &Delta;G<sub>Andrews</sub> jika ditambah 1 C=O (14,2 kJ/mol) tanpa menambah DOF.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada taksiran diagnostik Andrews; fungsi skor docking empiris dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 7C menuju Subbab 7E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14 §IV; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3.</p>
</details>

<details>
<summary><h3>E. Metrik Efisiensi Ligan (Ligand Efficiency, LE) dan Lipophilic Ligand Efficiency (LLE) untuk Seleksi Fitur Inti</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung LE, LLE, dan LELP dua kandidat <em>hit</em> PBVS untuk memilih perancah inti farmakofor paling efisien.</p>
<h4>Poin bahasan</h4><ul><li>LE (Hopkins) = 1,37 &middot; pIC<sub>50</sub> / N<sub>heavy</sub> (kkal/mol/atom; batas kualitas oral &ge; 0,30).</li><li>LLE = pIC<sub>50</sub> - cLogP mengukur potensi murni dari kecocokan farmakofor di luar efek hidrofobik (target klinis &ge; 5,0).</li><li>LELP = cLogP / LE menggabungkan keduanya (rentang ideal -10 s.d. +10).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>LE</strong> = 1,37 &middot; pIC<sub>50</sub> / N<sub>heavy</sub> (kkal/mol/atom); <strong>LLE</strong> = pIC<sub>50</sub> - cLogP.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>1 kkal/mol = 4,184 kJ/mol (1,37 kkal/mol &asymp; 5,706 kJ/mol per satuan pIC<sub>50</sub>).</li><li>Target seleksi <em>hit</em>: LE &ge; 0,30 dan LLE &ge; 3,5.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bandingkan Hit A (pIC<sub>50</sub> = 7,30, N<sub>heavy</sub> = 38, cLogP = 5,20) vs Hit B (pIC<sub>50</sub> = 6,30, N<sub>heavy</sub> = 21, cLogP = 2,10). Hitung LE, LLE, dan LELP.<br><em>Jawab:</em> <strong>Hit A:</strong> LE = <strong>0,263</strong>, LLE = <strong>2,10</strong>, LELP = <strong>19,77</strong>. <strong>Hit B:</strong> LE = <strong>0,411</strong>, LLE = <strong>4,20</strong>, LELP = <strong>5,11</strong>. <strong>Hit B</strong> jauh lebih unggul sebagai inti farmakofor.<br><em>Latihan:</em> Hitung pIC<sub>50</sub> minimal jika Hit B tumbuh ke N<sub>heavy</sub> = 28 sambil menjaga LE = 0,411.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada seleksi inti farmakofor via LE/LLE; metrik ADMET seri analog dibahas di Buku 29.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 7 menuju Bab 8. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 §V; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 12–13.</p>
</details>

</details>

<details>
<summary><h2>Bab 8: Pemodelan Farmakofor Berbasis Ligan (Ligand-Based Pharmacophore Modeling / LBPM)</h2></summary>
<p><strong>Catatan:</strong> Membahas konstruksi model farmakofor tanpa struktur 3D reseptor: kurasi set pelatihan, ekspansi konformasional, penyelarasan fleksibel (HIPHOP, HypoGen, Phase, GALAHAD), metode bebas-penyelarasan, serta pembobotan biaya hipotesis.</p>
<details>
<summary><h3>A. Seleksi Set Pelatihan (Training Set): Keragaman Perancah dan Rentang Aktivitas (IC50/Ki)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi kelayakan set pelatihan berdasarkan jumlah ligan aktif, keragaman seri, rentang aktivitas logaritmik, dan keseragaman protokol uji.</p>
<h4>Poin bahasan</h4><ul><li>Set pelatihan kualitatif (HIPHOP) butuh 4–12 ligan paling aktif dari minimal 3–4 perancah berbeda.</li><li>Set kuantitatif (HypoGen) butuh 16–30 senyawa merentang minimal 3,5–4,0 orde besaran aktivitas (IC<sub>50</sub> 1 nM s.d. &gt; 10 &mu;M).</li><li>Seluruh data IC<sub>50</sub>/K<sub>i</sub> wajib berasal dari protokol uji biokimia yang seragam.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>train</sub></strong> = jumlah ligan pelatihan; <strong>&Delta;pIC<sub>50</sub></strong> = pIC<sub>50,maks</sub> - pIC<sub>50,min</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat HypoGen: &Delta;pIC<sub>50</sub> &ge; 3,5 satuan log (rasio aktivitas &ge; 3.162), dengan &ge; 3 senyawa di kelas paling aktif.</li><li>Kemiripan Tanimoto 2D antar-senyawa paling aktif sebaiknya &lt; 0,70.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Set pelatihan 20 senyawa (5 kelas perancah, Tc<sub>2D</sub> &le; 0,45) memiliki IC<sub>50</sub> 2,0 nM hingga 8.000 nM pada protokol identik. Hitung &Delta;pIC<sub>50</sub> dan uji kelayakannya.<br><em>Jawab:</em> pIC<sub>50,maks</sub> = <strong>8,70</strong>; pIC<sub>50,min</sub> = <strong>5,10</strong>; &Delta;pIC<sub>50</sub> = <strong>3,60</strong> (&ge; 3,5), sehingga <strong>memenuhi syarat</strong>.<br><em>Latihan:</em> Berapa IC<sub>50</sub> tertinggi minimal bila paling aktif 0,5 nM agar &Delta;pIC<sub>50</sub> = 4,0?</p>
<h4>Batas Cakupan</h4><p>Fokus pada kurasi set pelatihan LBPM; set uji eksternal dan decoy dibahas di Bab 10A.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 8 menuju Subbab 8B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.3 &amp; 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>B. Metode Ekspansi Konformasional: Sistematis, Stokastik (Monte Carlo), dan Berbasis Fragmen</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung pertumbuhan ruang konformasional terhadap N<sub>rot</sub> dan membandingkan cakupan metode sistematis, stokastik, dan berbasis fragmen.</p>
<h4>Poin bahasan</h4><ul><li>Pencarian sistematis memutar tiap ikatan sebesar &Delta;&phi;; jumlah konformer tumbuh eksponensial sebagai (360&deg;/&Delta;&phi;)<sup>N<sub>rot</sub></sup>.</li><li>Untuk N<sub>rot</sub> &gt; 6, dipakai metode stokastik (Monte Carlo, <em>Poling</em>) atau berbasis fragmen (OMEGA).</li><li>Penyaringan membuang duplikat (RMSD &lt; 0,5 &Aring;) dan energi di atas &Delta;E<sub>cut</sub> (15–20 kkal/mol).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>conf</sub></strong> = jumlah konformer mentah; <strong>N<sub>rot</sub></strong> = ikatan berputar; <strong>&Delta;&phi;</strong> = langkah sudut torsi.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kisi sistematis: N<sub>conf,mentah</sub> = (360 / &Delta;&phi;)<sup>N<sub>rot</sub></sup>.</li><li>Batas praktis LBPM: 50–250 konformer beragam dalam &Delta;E &le; 20 kkal/mol (83,7 kJ/mol).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Untuk ligan ber-N<sub>rot</sub> = 5, hitung N<sub>conf</sub> sistematis pada &Delta;&phi; = 120&deg; vs 60&deg;, serta bandingkan dengan N<sub>rot</sub> = 10 (&Delta;&phi; = 60&deg;).<br><em>Jawab:</em> N<sub>rot</sub> = 5: 3<sup>5</sup> = <strong>243</strong> (120&deg;) dan 6<sup>5</sup> = <strong>7.776</strong> (60&deg;). Untuk N<sub>rot</sub> = 10 (60&deg;): 6<sup>10</sup> = <strong>60.466.176 konformer</strong> (wajib pakai metode stokastik/fragmen).<br><em>Latihan:</em> Hitung rasio konformer antara N<sub>rot</sub> = 4 dan N<sub>rot</sub> = 7 pada &Delta;&phi; = 120&deg;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pembangkitan konformer farmakofor; dinamika molekuler (MD) penuh dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 8B ke Subbab 8C. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.2–2.3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>C. Penyelarasan Molekul Fleksibel dan Ekstraksi Fitur Bersama (HIPHOP/HypoGen, Phase, GALAHAD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan mekanisme pencocokan fitur umum (HIPHOP), regresi kuantitatif (HypoGen), pohon-k (Phase), dan genetika multi-objektif (GALAHAD).</p>
<h4>Poin bahasan</h4><ul><li><strong>HIPHOP</strong> mengekstrak konfigurasi 3D bersama tanpa memakai nilai aktivitas numerik.</li><li><strong>HypoGen</strong> (fase konstruktif, subtraktif, optimasi) mencari hipotesis pemrediksi aktivitas kuantitatif seluruh rentang pelatihan.</li><li><strong>Phase</strong> memakai pohon berindeks-k; <strong>GALAHAD</strong> memakai algoritma genetika multi-objektif (fitur, sterik, energi regangan).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>S<sub>align</sub></strong> = skor penyelarasan; <strong>N<sub>min_aktif</sub></strong> = jumlah minimal ligan aktif yang cocok.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kombinasi k-titik dari N<sub>fitur</sub>: C(N<sub>fitur</sub>, k) = N<sub>fitur</sub>! / [k!(N<sub>fitur</sub> - k)!].</li><li>Pemangkasan hanya mempertahankan k-tupel (k = 3–5) yang hadir di semua ligan referensi paling aktif.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Molekul referensi paling aktif memiliki 8 fitur kandidat. Hitung jumlah kombinasi hipotesis 4-titik (k = 4) pada fase konstruktif.<br><em>Jawab:</em> C(8, 4) = 8! / (4!4!) = 1.680 / 24 = <strong>70 kombinasi hipotesis 4-titik</strong>.<br><em>Latihan:</em> Hitung kombinasi untuk hipotesis 5-titik (k = 5) dari 8 fitur tersebut.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada logika algoritma penyelarasan; antarmuka perangkat lunak dibahas di manual komputasi.</p>
<h4>Keterkaitan</h4><p>Membandingkan Subbab 8C dengan metode bebas-penyelarasan Subbab 8D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.4; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>D. Penyelarasan Bebas-Konformasi (Alignment-Free): Vektor Korelasi Farmakofor dan Feature Trees</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun vektor korelasi fitur pasangan (CATS) dan menghitung kemiripan kosinus antar-dua molekul.</p>
<h4>Poin bahasan</h4><ul><li>CATS memetakan atom ke tipe farmakofor (HBD, HBA, +, -, Lipofilik) lalu menghitung histogram jarak topologis 0–9 ikatan.</li><li><em>Feature Trees</em> mereduksi molekul menjadi pohon simpul fragmen untuk perbandingan cepat jutaan senyawa (<em>scaffold hopping</em>).</li><li>Metode ini sangat cepat dan bebas kesalahan orientasi 3D, tetapi kehilangan informasi kiralitas 3D murni.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>v</strong> = vektor korelasi farmakofor; <strong>S<sub>cos</sub></strong> = kemiripan kosinus vektor A dan B.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kemiripan kosinus: S<sub>cos</sub>(A, B) = (&Sigma; v<sub>A,i</sub>&middot;v<sub>B,i</sub>) / (||v<sub>A</sub>||&middot;||v<sub>B</sub>||).</li><li>Jumlah pasangan tak terurut dari T tipe fitur = T(T + 1)/2 (15 pasangan untuk 5 tipe).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dua molekul memiliki vektor korelasi teringkas v<sub>A</sub> = (2, 1, 2, 0) dan v<sub>B</sub> = (2, 1, 2, 1). Hitung ||v<sub>A</sub>||, ||v<sub>B</sub>||, dan S<sub>cos</sub>(A, B).<br><em>Jawab:</em> ||v<sub>A</sub>|| = <strong>3,00</strong>; ||v<sub>B</sub>|| = 10<sup>1/2</sup> = <strong>3,162</strong>; v<sub>A</sub>&middot;v<sub>B</sub> = <strong>9</strong>; S<sub>cos</sub> = 9 / (3,00 &times; 3,162) = <strong>0,949</strong>.<br><em>Latihan:</em> Hitung S<sub>cos</sub>(A, C) jika v<sub>C</sub> = (0, 2, 1, 2).</p>
<h4>Batas Cakupan</h4><p>Berfokus pada vektor farmakofor bebas-penyelarasan; sidik jari 2D (ECFP) dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 8C menuju Subbab 8E. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 3–4; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>E. Pembobotan Fitur Hipotesis berdasarkan Aktivitas Kuantitatif (Regresi Biaya Hipotesis)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung selisih biaya hipotesis terhadap <em>null cost</em> dan <em>fixed cost</em> serta memeriksa RMS dan korelasi r.</p>
<h4>Poin bahasan</h4><ul><li><em>Fixed Cost</em> adalah batas bawah biaya model ideal; <em>Null Cost</em> adalah biaya model acak beraktivitas rata-rata.</li><li>Total Cost menjumlahkan biaya bobot, galat prediksi aktivitas, dan kompleksitas konfigurasi.</li><li>Semakin besar &Delta;Cost = Null Cost - Total Cost, semakin kecil peluang korelasi kebetulan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;Cost</strong> = Null Cost - Total Cost; <strong>r</strong> = korelasi Pearson; <strong>RMS</strong> = galat akar kuadrat rata-rata.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Aturan HypoGen: &Delta;Cost &gt; 60 bit (&gt; 90% peluang non-acak); 40–60 bit (75–90%); &lt; 40 bit berisiko palsu.</li><li>Configuration Cost sebaiknya &le; 17 bit.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada set ber-Fixed Cost = 82 bit dan Null Cost = 195 bit: Hipotesis 1 (Total Cost = 98, r = 0,93), Hipotesis 2 (148, r = 0,76), Hipotesis 3 (165, r = 0,65). Hitung &Delta;Cost dan pilih yang terbaik.<br><em>Jawab:</em> <strong>H1:</strong> &Delta;Cost = <strong>97 bit</strong> (&gt; 60, terbaik); <strong>H2:</strong> <strong>47 bit</strong> (moderat); <strong>H3:</strong> <strong>30 bit</strong> (&lt; 40, lemah). <strong>Hipotesis 1</strong> terpilih.<br><em>Latihan:</em> Hitung &Delta;Cost bila Hipotesis 4 memiliki Total Cost = 115 bit.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada analisis biaya LBPM; uji pengacakan Fischer dibahas di Bab 10E.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 8 menuju Bab 9. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 §2.4 &amp; 15; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

</details>

<details>
<summary><h2>Bab 9: Pemodelan Farmakofor Berbasis Struktur (Structure-Based Pharmacophore Modeling / SBPM)</h2></summary>
<p><strong>Catatan:</strong> Membahas konstruksi model farmakofor dari struktur 3D target: ekstraksi kompleks holo, pemetaan kisi energi GRID, titik panas fragmen, air struktural terkonservasi, dan pemodelan pseudoreseptor.</p>
<details>
<summary><h3>A. Ekstraksi Fitur Komplementer dari Kompleks Kristal X-Ray dan Cryo-EM (LigandScout)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai kelayakan struktur PDB (resolusi, faktor-B, RSCC ligan), lalu mengekstrak fitur komplementer dan volume eksklusi.</p>
<h4>Poin bahasan</h4><ul><li>LigandScout mendeteksi otomatis interaksi non-kovalen ligan-reseptor dan mengubah atom dinding kantong (radius 4–5 &Aring;) menjadi XVOL.</li><li>Struktur holo wajib memenuhi resolusi X-ray &le; 2,5 &Aring;, RSCC ligan &ge; 0,90, dan kantong aktif utuh.</li><li>Beberapa kompleks holo target sama dapat digabung menjadi model fitur bersama (<em>shared-feature pharmacophore</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Res</strong> = resolusi difraksi (&Aring;); <strong>B-factor</strong> = faktor termal (&Aring;<sup>2</sup>); <strong>RSCC</strong> = korelasi kerapatan elektron.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat PDB SBPM: Res &le; 2,5 &Aring;, RSCC &ge; 0,90, dan B<sub>ligan</sub> &le; 1,5 &middot; B<sub>protein</sub>.</li><li>Bila terdapat N kompleks holo, prioritaskan fitur yang muncul konsisten di mayoritas kompleks.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Entri 1 (Res = 1,75 &Aring;, B<sub>prot</sub> = 22, B<sub>lig</sub> = 24, RSCC = 0,95) vs Entri 2 (Res = 3,10 &Aring;, B<sub>prot</sub> = 45, B<sub>lig</sub> = 98, RSCC = 0,72). Hitung rasio B dan pilih struktur layak.<br><em>Jawab:</em> <strong>Entri 1:</strong> rasio B = 24/22 = <strong>1,09</strong> (&le; 1,5), Res = 1,75 &Aring;, RSCC = 0,95 &rarr; <strong>layak</strong>. <strong>Entri 2:</strong> rasio B = <strong>2,18</strong>, Res = 3,10 &Aring;, RSCC = 0,72 &rarr; <strong>ditolak</strong>.<br><em>Latihan:</em> Cek rasio B Entri 3 (B<sub>prot</sub> = 30, B<sub>lig</sub> = 42, Res = 2,20 &Aring;, RSCC = 0,92).</p>
<h4>Batas Cakupan</h4><p>Fokus pada syarat kualitas kompleks 3D SBPM; teknik difraksi sinar-X dibahas di Biofisika Struktural.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 9 menuju Subbab 9B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 6; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 22.</p>
</details>

<details>
<summary><h3>B. Pemetaan Medan Interaksi Molekuler Berbasis Kisi (GRID-Based Pharmacophores) pada Kantong Apo</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung titik minimum medan interaksi molekuler (MIF) untuk probe HBD, HBA, dan hidrofobik pada struktur apo menjadi kueri farmakofor.</p>
<h4>Poin bahasan</h4><ul><li>Kantong aktif apo dipetakan dengan kisi 3D berspasi 0,3–0,5 &Aring;.</li><li>Tiap titik kisi menghitung energi probe (amida NH untuk HBA protein, karbonil O untuk HBD, probe DRY untuk hidrofobik).</li><li>Minima lokal MIF dikonversi menjadi pusat fitur farmakofor komplementer bagi calon ligan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>MIF</strong> = <em>Molecular Interaction Field</em>; <strong>E<sub>probe</sub></strong> = energi probe (kkal/mol); <strong>&Delta;h</strong> = spasi kisi (&Aring;).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah titik kisi kotak L<sub>x</sub>&middot;L<sub>y</sub>&middot;L<sub>z</sub>: N<sub>grid</sub> = (L<sub>x</sub>/&Delta;h + 1)(L<sub>y</sub>/&Delta;h + 1)(L<sub>z</sub>/&Delta;h + 1).</li><li>Ambang titik panas: E<sub>probe</sub> &le; -4,0 kkal/mol (polar) dan &le; -1,5 kkal/mol (hidrofobik).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kotak apo 16 &times; 16 &times; 16 &Aring; dipetakan pada spasi &Delta;h = 0,50 &Aring; vs 1,00 &Aring;. Hitung N<sub>grid</sub> dan rasio bebannya.<br><em>Jawab:</em> &Delta;h = 1,00 &Aring;: 17<sup>3</sup> = <strong>4.913 titik</strong>. &Delta;h = 0,50 &Aring;: 33<sup>3</sup> = <strong>35.937 titik</strong> (beban naik <strong>7,31 kali</strong>).<br><em>Latihan:</em> Hitung N<sub>grid</sub> untuk kotak 20 &times; 20 &times; 20 &Aring; dengan &Delta;h = 0,50 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada konversi MIF ke farmakofor apo; fungsi potensial medan gaya dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9A menuju Subbab 9C. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 7; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>C. Konversi Titik Panas (Hotspots) dari Fragmen Kristalografi menjadi Kueri Farmakofor 3D</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggabungkan posisi fragmen tumpang-tindih dari penapisan kristalografi untuk menentukan fitur konsensus berbobot frekuensi.</p>
<h4>Poin bahasan</h4><ul><li>Penapisan fragmen kristalografi menghasilkan puluhan kokristal yang menyingkap titik panas sejati kantong pengikatan.</li><li>Jika banyak fragmen menaruh akseptor pada radius 1,2 &Aring; yang sama, posisi itu menjadi fitur HBA wajib.</li><li>Teknik ini menangkap fleksibilitas lokal kantong yang terlewat oleh struktur apo statis.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>f<sub>konsensus</sub></strong> = fraksi kokristal fragmen yang menempati fitur tertentu; <strong>w<sub>hotspot</sub></strong> = bobot fitur.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Klasterisasi: gabungkan fitur dengan jarak pusat &le; 1,5 &Aring; dan sudut vektor &le; 45&deg;.</li><li>Status: f<sub>konsensus</sub> &ge; 0,50 (wajib); 0,20 &le; f<sub>konsensus</sub> &lt; 0,50 (opsional/selektivitas).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 12 kokristal fragmen, HBA engsel muncul di 10 fragmen, AR di 8 fragmen, dan HBD tambahan di 3 fragmen. Hitung f<sub>konsensus</sub> dan statusnya.<br><em>Jawab:</em> HBA = 10/12 = <strong>0,833</strong> (<strong>wajib</strong>); AR = 8/12 = <strong>0,667</strong> (<strong>wajib</strong>); HBD = 3/12 = <strong>0,250</strong> (<strong>opsional</strong>).<br><em>Latihan:</em> Hitung f<sub>konsensus</sub> baru bila 4 kokristal tambahan hanya 1 yang memiliki HBD tersebut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada ekstraksi farmakofor titik panas; eksperimen difraksi kokristal dibahas di Biofisika.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 9B menuju Subbab 9D. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21–22; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 12.</p>
</details>

<details>
<summary><h3>D. Integrasi Molekul Air Struktural yang Terkonservasi sebagai Fitur Jembatan HBA/HBD</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan B-factor terstandar dan cacah ikatan hidrogen untuk memutuskan apakah molekul air kantong dipertahankan atau digusur ligan.</p>
<h4>Poin bahasan</h4><ul><li>Air yang diikat 3–4 ikatan hidrogen ke protein (B-factor rendah) berperan sebagai perpanjangan struktural reseptor.</li><li>Air dengan 1–2 ikatan hidrogen di celah hidrofobik ('air berenergi tinggi') menguntungkan bila digusur fitur ligan.</li><li>Air terkonservasi dimodelkan sebagai fitur jembatan atau diganti gugus peniru (mis. nitril pada inhibitor HIV protease/DPP-4).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>HB,air</sub></strong> = cacah ikatan H air–protein; <strong>B<sub>norm</sub></strong> = B<sub>air</sub> / B<sub>protein</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kriteria air struktural terkonservasi: muncul &ge; 70% kristal, N<sub>HB,air</sub> &ge; 3, dan B<sub>norm</sub> &le; 1,2.</li><li>Penggusuran air terperangkap menyumbang sekitar -4 s.d. -10 kJ/mol entropi.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 10 kristal (B<sub>prot</sub> = 20 &Aring;<sup>2</sup>): Air W1 muncul 9/10 kali (N<sub>HB</sub> = 4, B = 18 &Aring;<sup>2</sup>); Air W2 muncul 3/10 kali (N<sub>HB</sub> = 1, B = 44 &Aring;<sup>2</sup>). Hitung B<sub>norm</sub> dan strateginya.<br><em>Jawab:</em> <strong>W1:</strong> 90%, B<sub>norm</sub> = <strong>0,90</strong> (&le; 1,2) &rarr; <strong>pertahankan</strong> sebagai jembatan. <strong>W2:</strong> 30%, B<sub>norm</sub> = <strong>2,20</strong> (&gt; 1,2) &rarr; hapus agar ligan <strong>menggusurnya</strong>.<br><em>Latihan:</em> Jika penggusuran W2 memberi &Delta;&Delta;G = -5,71 kJ/mol (298 K), berapa kali lipat K<sub>i</sub> membaik?</p>
<h4>Batas Cakupan</h4><p>Terbatas pada keputusan pemodelan air SBPM; termodinamika WaterMap dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 9A–C menuju Subbab 9E. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 6; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 3.</p>
</details>

<details>
<summary><h3>E. Pemodelan Pseudoreseptor (Pseudo-Receptor Modeling) ketika Struktur Target Belum Tersedia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan titik fitur ligan ke residu komplementer cangkang pseudoreseptor dan menghitung galat prediksi afinitasnya.</p>
<h4>Poin bahasan</h4><ul><li>Ketika kristal target belum ada, pseudoreseptor menempatkan residu nyata (Asp, Lys, Phe, Ser) di sekitar ligan aktif ter-align.</li><li>Berbeda dengan bola abstrak, pseudoreseptor memberi energi interaksi medan gaya dan batas sterik eksplisit.</li><li>Validitasnya diuji lewat regresi &Delta;G<sub>eksp</sub> vs energi interaksi pada set uji eksternal (q<sup>2</sup> dan r<sup>2</sup><sub>pred</sub>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>E<sub>pseudo</sub></strong> = energi interaksi medan gaya ligan–pseudoreseptor; <strong>q<sup>2</sup></strong> = koefisien determinasi validasi silang.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat model pseudoreseptor valid: q<sup>2</sup> &gt; 0,50, r<sup>2</sup><sub>pred</sub> eksternal &gt; 0,60, dan RMSE &le; 1,0 satuan pK<sub>i</sub>.</li><li>Bandingkan korespondensi residu terhadap mutasi situs-terarah bila tersedia.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Model pseudoreseptor diuji pada 5 ligan eksternal dengan galat (pK<sub>i,eksp</sub> - pK<sub>i,pred</sub>) = (+0,40; -0,50; +0,30; -0,20; +0,60). Hitung RMSE prediksi dan cek ambang &le; 1,0.<br><em>Jawab:</em> Jumlah kuadrat galat = 0,16 + 0,25 + 0,09 + 0,04 + 0,36 = 0,90; rata-rata = 0,18; RMSE = (0,18)<sup>1/2</sup> = <strong>0,424 satuan pK<sub>i</sub></strong> (&le; 1,0, <strong>valid</strong>).<br><em>Latihan:</em> Hitung RMSE jika galat kelima memburuk menjadi +1,40.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada konstruksi cangkang pseudoreseptor; pemodelan homologi penuh dibahas di Bioinformatika Struktural.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 9 menuju Bab 10. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 5; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

</details>

<details>
<summary><h2>Bab 10: Validasi Kritis Model Farmakofor sebelum Penyaringan Virtual</h2></summary>
<p><strong>Catatan:</strong> Membahas disiplin validasi ketat model farmakofor: pembangkitan decoy DUD-E, kurva ROC dan AUC, Enrichment Factor (EF) serta BEDROC, skor Guner-Henry (GH), dan uji pengacakan Fischer.</p>
<details>
<summary><h3>A. Kurasi Set Uji Eksternal dan Pembangkitan Decoy Terkalibrasi (DUD-E: Pencocokan Properti Fisikokimia)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa kesetaraan distribusi properti fisikokimia dan ketidaksamaan topologi 2D antara set aktif eksternal dan <em>decoy</em>.</p>
<h4>Poin bahasan</h4><ul><li><em>Decoy</em> adalah molekul inaktif latar belakang dalam validasi penyaringan virtual.</li><li>Protokol DUD-E memilih ~50 <em>decoy</em> per aktif dengan MW, cLogP, HBD, HBA, N<sub>rot</sub>, dan muatan seragam namun kemiripan 2D rendah (Tc<sub>2D</sub> &lt; 0,35).</li><li>Pencocokan properti mencegah model meraih skor tinggi palsu hanya dari ukuran molekul atau muatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>R<sub>decoy</sub></strong> = rasio <em>decoy</em>:aktif (30:1–50:1); <strong>Tc<sub>2D</sub></strong> = koefisien Tanimoto 2D.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat <em>decoy</em> DUD-E: &Delta;MW &le; 25 Da, &Delta;cLogP &le; 0,5, &Delta;HBD/&Delta;HBA &le; 1, muatan identik, Tc<sub>2D</sub> &lt; 0,35.</li><li>Total basis data: N<sub>total</sub> = N<sub>aktif</sub> &middot; (1 + R<sub>decoy</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Set validasi memakai 24 aktif eksternal dengan rasio DUD-E 50:1. Uji kelayakan <em>decoy</em> ber-MW = 385 Da, cLogP = 3,4, Tc<sub>2D</sub> = 0,48 terhadap aktif ber-MW = 372 Da, cLogP = 3,1.<br><em>Jawab:</em> N<sub>total</sub> = 24 &times; 51 = <strong>1.224 senyawa</strong>. Kandidat <em>decoy</em> lolos &Delta;MW (13 Da) dan &Delta;cLogP (0,3), namun Tc<sub>2D</sub> = 0,48 (&ge; 0,35) sehingga <strong>ditolak</strong>.<br><em>Latihan:</em> Hitung N<sub>total</sub> untuk 40 aktif dengan rasio 35:1.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penyusunan set uji dan <em>decoy</em>; basis data bioaktivitas (ChEMBL) dibahas di Bioinformatika.</p>
<h4>Keterkaitan</h4><p>Prasyarat bagi Subbab 10B dan 10C. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>B. Kurva ROC (Receiver Operating Characteristic) dan Luas di Bawah Kurva (AUC-ROC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung TPR, FPR, dan AUC-ROC secara eksak menggunakan aturan trapesium dari data peringkat penyaringan.</p>
<h4>Poin bahasan</h4><ul><li>Kurva ROC memplot TPR (sensitivitas) terhadap FPR (1 - spesifisitas) sepanjang peringkat skor kueri.</li><li>AUC-ROC = 0,50 berarti kinerja acak; AUC-ROC = 1,00 berarti pemisahan sempurna.</li><li>Model farmakofor layak umumnya ber-AUC-ROC &ge; 0,70 (ideal &ge; 0,85), namun harus didampingi metrik pengayaan awal.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>TPR</strong> = TP / (TP + FN); <strong>FPR</strong> = FP / (FP + TN); <strong>AUC-ROC</strong> = &int;<sub>0</sub><sup>1</sup> TPR d(FPR).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Metode trapesium: AUC = &Sigma;<sub>i</sub> (FPR<sub>i+1</sub> - FPR<sub>i</sub>) &middot; (TPR<sub>i+1</sub> + TPR<sub>i</sub>) / 2.</li><li>AUC-ROC setara peluang satu aktif acak berperingkat lebih tinggi dari satu <em>decoy</em> acak.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada 4 aktif dan 6 decoy berurutan [A, A, D, A, D, D, A, D, D, D], hitung AUC-ROC eksak.<br><em>Jawab:</em> Setiap decoy = 1/6 pada X, setiap aktif = 1/4 pada Y. AUC = (1/6)(0,50) + (2/6)(0,75) + (3/6)(1,00) = 0,0833 + 0,2500 + 0,5000 = <strong>0,833 (83,3%)</strong>.<br><em>Latihan:</em> Hitung AUC-ROC jika urutannya [A, D, A, A, A, D, D, D, D, D].</p>
<h4>Batas Cakupan</h4><p>Berfokus pada metrik ROC farmakofor; teori klasifikasi ML umum dibahas di Sains Data.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10A menuju Subbab 10C. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15 §15.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>C. Faktor Pengayaan (Enrichment Factor / EF) pada Ambang Awal (1%, 2%, 5%) dan BEDROC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Enrichment Factor (EF<sub>x%</sub>) beserta batas maksimumnya (EF<sub>maks</sub>) dan memahami bobot eksponensial BEDROC.</p>
<h4>Poin bahasan</h4><ul><li>Karena hanya 0,5%–2% senyawa teratas yang diuji di lab, pengayaan puncak daftar jauh lebih krusial daripada ekor bawah.</li><li>EF<sub>x%</sub> mengukur kelipatan kepadatan ligan aktif pada x% peringkat teratas dibanding acak.</li><li>BEDROC memberi bobot eksponensial e<sup>-&alpha;x</sup> (&alpha; = 20 memusatkan 80% bobot di 8% teratas) agar tidak bias rasio aktif/total.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>EF<sub>x%</sub></strong> = (a / n) / (A / N); <strong>EF<sub>maks</sub></strong> = min(N/n, N/A).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>EF pada x% teratas: EF<sub>x%</sub> = (Hits<sub>x%</sub> / N<sub>x%</sub>) / (N<sub>aktif</sub> / N<sub>total</sub>).</li><li>Normalisasi: EF<sub>rel</sub> = (EF<sub>x%</sub> / EF<sub>maks</sub>) &times; 100%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari N = 2.000 senyawa (A = 40 aktif, fraksi 2%), saringan 1% teratas (n = 20) menangkap a = 16 aktif. Hitung EF<sub>1%</sub>, EF<sub>maks,1%</sub>, dan EF<sub>rel</sub>.<br><em>Jawab:</em> EF<sub>1%</sub> = (16/20) / 0,02 = <strong>40,0</strong>. EF<sub>maks,1%</sub> = (20/20) / 0,02 = <strong>50,0</strong>. EF<sub>rel</sub> = (40/50) &times; 100% = <strong>80,0%</strong>.<br><em>Latihan:</em> Hitung EF<sub>2%</sub> bila pada 2% teratas (n = 40) tertangkap a = 24 aktif.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada metrik pengayaan awal PBVS; skrip BEDROC dibahas di Kimia Komputasi.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10B menuju Subbab 10D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15 §15.2–15.3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>D. Skor Guner-Henry (GH-Score) dan Indeks Sensitivitas-Spesifisitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung %Y, %A, dan Skor GH untuk kueri biner (lolos/gagal) serta menilai kelayakan terhadap ambang GH &ge; 0,70.</p>
<h4>Poin bahasan</h4><ul><li>Banyak kueri farmakofor mengembalikan himpunan <em>hit</em> biner berukuran H<sub>t</sub> tanpa peringkat penuh.</li><li>Skor GH menyeimbangkan presisi (%Y = H<sub>a</sub>/H<sub>t</sub>) dan <em>recall</em> (%A = H<sub>a</sub>/A) terhadap total data D.</li><li>Model baik disyaratkan memiliki GH = 0,70–1,00.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>D</strong> = total uji; <strong>A</strong> = total aktif; <strong>H<sub>t</sub></strong> = total <em>hit</em>; <strong>H<sub>a</sub></strong> = aktif dalam <em>hit</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>GH = [ (H<sub>a</sub>&middot;(3A + H<sub>t</sub>)) / (4&middot;H<sub>t</sub>&middot;A) ] &middot; [ 1 - (H<sub>t</sub> - H<sub>a</sub>)/(D - A) ].</li><li>%Y = (H<sub>a</sub>/H<sub>t</sub>)&times;100%; %A = (H<sub>a</sub>/A)&times;100%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Uji D = 1.000 senyawa (A = 25 aktif) menghasilkan H<sub>t</sub> = 20 <em>hit</em> dengan H<sub>a</sub> = 18 aktif. Hitung %Y, %A, dan GH.<br><em>Jawab:</em> %Y = <strong>90,0%</strong>; %A = <strong>72,0%</strong>. GH = [(18&times;95)/2.000] &times; [1 - 2/975] = 0,855 &times; 0,99795 = <strong>0,853</strong> (&ge; 0,70, <strong>sangat baik</strong>).<br><em>Latihan:</em> Hitung GH bila kueri melonggar ke H<sub>t</sub> = 60 dan H<sub>a</sub> = 20.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada validasi biner daftar <em>hit</em>; uji dosis-respons lab dibahas di Subbab 11E.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 10C menuju Subbab 10E. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>E. Uji Acak Fischer (Fischer Randomization) untuk Menghindari Korelasi Kebetulan pada LBPM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jumlah permutasi minimum untuk kepercayaan 95% atau 99% serta menafsirkan total biaya model asli vs teracak.</p>
<h4>Poin bahasan</h4><ul><li>Uji acak Fischer mengacak label aktivitas (IC<sub>50</sub>/K<sub>i</sub>) set pelatihan berulang kali lalu membangun ulang model identik.</li><li>Jika tak ada model acak yang lebih baik dari model asli, korelasi kebetulan tersingkir.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>perm</sub></strong> = jumlah pengacakan; <strong>&alpha;<sub>sig</sub></strong> = taraf signifikansi; <strong>CK</strong> = (1 - &alpha;<sub>sig</sub>)&times;100%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Jumlah pengacakan minimum: N<sub>perm</sub> = (1 / &alpha;<sub>sig</sub>) - 1 (95% &rarr; 19; 99% &rarr; 99).</li><li>Syarat lulus: seluruh N<sub>perm</sub> model acak memiliki Total Cost &gt; model asli dan r<sub>acak</sub> &lt; r<sub>asli</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Model asli (Cost = 94 bit, r = 0,94) diuji Fischer 95% dan 98%. Hitung N<sub>perm</sub> keduanya, dan nilai kelulusan jika 19 model acak ber-Cost 128–162 bit (r = 0,41–0,74).<br><em>Jawab:</em> 95%: N<sub>perm</sub> = <strong>19</strong>; 98%: N<sub>perm</sub> = <strong>49</strong>. Seluruh 19 model acak ber-Cost &gt; 94 bit dan r &lt; 0,94 &rarr; <strong>lulus uji 95%</strong>.<br><em>Latihan:</em> Hitung N<sub>perm</sub> minimum untuk kepercayaan 99%.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada uji permutasi validasi LBPM; statistik LOO/LMO QSAR dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 10 menuju Bab 11. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 &amp; 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

</details>

<details>
<summary><h2>Bab 11: Penyaringan Virtual Berbasis Farmakofor (Pharmacophore-Based Virtual Screening / PBVS)</h2></summary>
<p><strong>Catatan:</strong> Membahas eksekusi PBVS pada jutaan senyawa: pengindeksan konformer 3D dan bit-string, corong Lipinski/Veber, pencocokan parsial, sinergi pra/pasca-filter docking, serta analisis hit rate eksperimental.</p>
<details>
<summary><h3>A. Arsitektur Basis Data Konformer 3D dan Pengindeksan Bit-String Farmakofor (3D Pharmacophore Fingerprints)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kebutuhan penyimpanan multi-konformer dan waktu pencarian dengan pra-penyaringan <em>bit-string</em> 3-titik.</p>
<h4>Poin bahasan</h4><ul><li>Basis data PBVS (Pharmit, ZINCPharmer) mengindeks tiap konformer dengan <em>bit-string</em> segitiga fitur dan jarak terkuantisasi.</li><li>Operasi bitwise AND menyaring &gt; 95% konformer non-cocok sebelum penyelarasan 3D presisi dijalankan.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>mol</sub></strong> = jumlah molekul; <strong>k<sub>conf</sub></strong> = konformer/molekul; <strong>S<sub>bit</sub></strong> = laju pindai bit-string.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Total konformer: N<sub>total_conf</sub> = N<sub>mol</sub> &middot; k<sub>conf</sub>.</li><li>Waktu cari: t<sub>cari</sub> = t<sub>indeks</sub>(N<sub>total_conf</sub>) + t<sub>align</sub>(f<sub>lolos</sub> &middot; N<sub>total_conf</sub>).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pustaka N<sub>mol</sub> = 4.000.000 (k<sub>conf</sub> = 50, ukuran 2,5 kB/konformer) dipindai indeks 5.000.000 conf/s (lolos 1%), lalu di-align 20.000 conf/s. Hitung ukuran dan waktu total.<br><em>Jawab:</em> N<sub>total_conf</sub> = <strong>200.000.000</strong>; ukuran = <strong>500 GB</strong>. Waktu = (200M / 5M) + (2M / 20k) = 40 + 100 = <strong>140 detik (2,33 menit)</strong>.<br><em>Latihan:</em> Hitung total waktu jika indeks hanya meloloskan 0,2%.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsitektur basis data farmakofor 3D; basis data relasional umum dibahas di Ilmu Komputer.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 11 menuju Subbab 11B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 &amp; 4; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>B. Strategi Penyaringan Bertingkat: Filter Lipinski/Veber &rarr; Kueri Farmakofor &rarr; Post-Filtering</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas Lipinski (Ro5)/Veber dan menghitung penyusutan pustaka di tiap tahap corong PBVS.</p>
<h4>Poin bahasan</h4><ul><li>Pra-filter PAINS dan Ro5 (MW &le; 500, cLogP &le; 5, HBD &le; 5, HBA &le; 10) serta Veber (PSA &le; 140, N<sub>rot</sub> &le; 10) diletakkan terdepan.</li><li>Tahap kedua menjalankan kueri farmakofor 3D ketat; tahap akhir mengelompokkan keragaman (<em>clustering</em>) untuk uji lab.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Ro5</strong> = <em>Rule of Five</em> Lipinski; <strong>PSA</strong> = luas polar topologis (&Aring;<sup>2</sup>); <strong>f<sub>pass,i</sub></strong> = fraksi lolos tahap i.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Fraksi lolos kumulatif: F<sub>total</sub> = &Pi;<sub>i=1..k</sub> f<sub>pass,i</sub>.</li><li>Urutkan filter dari yang tercepat/termurah ke yang paling spesifik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pustaka 5.000.000 senyawa melewati: (1) PAINS/Ro5 (lolos 60%), (2) Kueri 3D (lolos 0,4%), (3) XVOL (lolos 25%), (4) Klasterisasi (1 per 20). Hitung jumlah akhir senyawa terpilih.<br><em>Jawab:</em> 5.000.000 &times; 0,60 &times; 0,004 &times; 0,25 / 20 = <strong>150 senyawa terpilih</strong> (0,003%).<br><em>Latihan:</em> Hitung jumlah akhir jika tahap 2 meloloskan 0,1% dan klasterisasi memilih 1 per 10.</p>
<h4>Batas Cakupan</h4><p>Fokus pada corong PBVS; analisis ADME detail dibahas di Buku 32 dan Bab 14.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 11A ke Subbab 11C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 11 &amp; 17; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15.</p>
</details>

<details>
<summary><h3>C. Pengaturan Kendala Parsial (Partial Feature Matching) dan Penalti RMSD Kecocokan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengatur pencocokan parsial (fitur wajib + opsional) dan menghitung <em>FitScore</em> terkompensasi penalti jarak.</p>
<h4>Poin bahasan</h4><ul><li>Mewajibkan seluruh 6–7 fitur sekaligus sering menghasilkan 0 <em>hit</em> dari pustaka eksternal.</li><li>Pencocokan parsial membagi fitur menjadi inti wajib dan opsional, lalu menilai deviasi posisinya lewat <em>FitScore</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>N<sub>req</sub></strong> = fitur wajib; <strong>N<sub>opt</sub></strong> = fitur opsional; <strong>FitScore</strong> = skor kecocokan farmakofor.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>FitScore linier: FitScore = &Sigma;<sub>i&isin;cocok</sub> w<sub>i</sub> &middot; (1 - d<sub>i</sub> / R<sub>tol,i</sub>).</li><li>Jika d<sub>i</sub> = 0 fitur menyumbang bobot penuh w<sub>i</sub>; di tepi bola (d<sub>i</sub> = R<sub>tol,i</sub>) sumbangannya 0.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kueri 4 fitur (w<sub>i</sub> = 1,0, R<sub>tol</sub> = 1,5 &Aring;): Kandidat P cocok 4 fitur dengan d = (0,3; 0,6; 0,3; 0,9) &Aring;; Kandidat Q cocok 3 fitur dengan d = (0,15; 0,15; 0,15) &Aring;. Hitung FitScore P dan Q.<br><em>Jawab:</em> <strong>P:</strong> 0,8 + 0,6 + 0,8 + 0,4 = <strong>2,60</strong>. <strong>Q:</strong> 0,9 &times; 3 = <strong>2,70</strong>.<br><em>Latihan:</em> Hitung FitScore P jika R<sub>tol</sub> = 1,2 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kendala parsial dan FitScore PBVS; validasi statistiknya merujuk Bab 10.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 11B menuju Subbab 11D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 &amp; 6; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>D. Kombinasi PBVS sebagai Pra-Filter dan Pasca-Filter terhadap Molecular Docking</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan efisiensi waktu komputasi dan seleksi pose antara docking murni vs docking dengan pra/pasca-filter PBVS.</p>
<h4>Poin bahasan</h4><ul><li><strong>Pra-filter PBVS</strong> memangkas 99% pustaka sebelum <em>docking</em>, mempercepat komputasi puluhan hingga ratusan kali.</li><li><strong>Pasca-filter PBVS</strong> membuang pose <em>docking</em> ber-skor tinggi yang gagal membentuk ikatan jangkar farmakofor.</li><li><strong><em>Pharmacophore-Constrained Docking</em></strong> mengunci ikatan kunci selama pencarian pose.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>t<sub>PBVS</sub></strong> = waktu PBVS/senyawa; <strong>t<sub>dock</sub></strong> = waktu docking/senyawa.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Percepatan pra-filter (lolos fraksi f): Speedup = t<sub>dock</sub> / (t<sub>PBVS</sub> + f &middot; t<sub>dock</sub>).</li><li>Pasca-filter menekan positif palsu fungsi skor docking yang bias ke molekul besar.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Menyaring 1.000.000 senyawa: docking murni (t<sub>dock</sub> = 4,0 s) vs pra-filter PBVS (t<sub>PBVS</sub> = 0,002 s, f = 0,5% = 0,005). Hitung waktu (jam) dan <em>Speedup</em>.<br><em>Jawab:</em> Docking murni = 4.000.000 s = <strong>1.111,1 jam</strong>. Hibrida = 2.000 + 20.000 = 22.000 s = <strong>6,11 jam</strong>. <em>Speedup</em> = <strong>181,8 kali lebih cepat</strong>.<br><em>Latihan:</em> Hitung waktu hibrida (jam) jika f naik ke 2%.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada alur kerja PBVS-docking; algoritma fungsi skor docking dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 11B–D ke Subbab 11E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17.</p>
</details>

<details>
<summary><h3>E. Analisis Hit Rate Eksperimental dan Tindak Lanjut Konfirmasi Biokimia</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <em>hit rate</em> bersih eksperimental, membandingkannya dengan HTS acak, dan menyusun alur konfirmasi ortogonal.</p>
<h4>Poin bahasan</h4><ul><li>HTS acak lazim ber-<em>hit rate</em> 0,01%–0,5%, sedangkan PBVS tervalidasi mencapai 5%–30%.</li><li><em>Hit</em> primer wajib dikonfirmasi kurva IC<sub>50</sub> (n<sub>H</sub> &asymp; 1), kemurnian LC-MS &ge; 95%, kontrol detergen PAINS, dan SPR/TSA.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>HR<sub>PBVS</sub></strong> = (N<sub>aktif_konfirmasi</sub> / N<sub>diuji</sub>) &times; 100%; <strong>Pengayaan Nyata</strong> = HR<sub>PBVS</sub> / HR<sub>HTS</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hanya senyawa lolos kurva dosis-respons dan bebas agregasi yang dihitung dalam N<sub>aktif_konfirmasi</sub>.</li><li>Syarat lanjut: IC<sub>50</sub> &le; 10 &mu;M, kemurnian &ge; 95%, LE &ge; 0,30, kemiringan Hill 0,8–1,3.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 60 <em>hit</em> PBVS diuji: 14 aktif awal, namun 2 tak murni (&lt; 85%) dan 3 agregator, menyisakan 9 aktif bersih. Jika HR<sub>HTS</sub> = 0,15%, hitung HR<sub>PBVS</sub> bersih dan pengayaan nyata.<br><em>Jawab:</em> HR<sub>PBVS</sub> = 9/60 = <strong>15,0%</strong>; pengayaan nyata = 15,0% / 0,15% = <strong>100 kali lipat</strong>.<br><em>Latihan:</em> Hitung HR<sub>PBVS</sub> bersih jika dari 80 senyawa diuji, 12 terkonfirmasi bersih.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada evaluasi hasil uji basah PBVS; optimasi seri pasca-hit dibahas di Buku 29.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 11 menuju Bab 12. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 12 &amp; 17; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15.</p>
</details>

</details>

<details>
<summary><h2>Bab 12: Scaffold Hopping dan Lompatan Perancah Berbasis Farmakofor</h2></summary>
<p><strong>Catatan:</strong> Mengulas penggantian kerangka inti molekul sambil menjaga orientasi 3D fitur farmakofor: prinsip dasar, taksonomi 4 tingkat, kekakuan konformasional siklik, peptidomimetika, dan evaluasi kemiripan bentuk 3D.</p>
<details>
<summary><h3>A. Prinsip Scaffold Hopping: Mempertahankan Vektor Fitur 3D dengan Mengganti Kerangka Inti</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang penggantian inti molekul sambil memverifikasi vektor fitur farmakofor tetap dalam toleransi (&le; 0,8 &Aring; RMSD).</p>
<h4>Poin bahasan</h4><ul><li><em>Scaffold hopping</em> (Schneider, 1999) mengganti kerangka pusat guna menembus paten atau memperbaiki ADME.</li><li>Syarat sejati: kemiripan 2D rendah (Tc<sub>2D</sub> &lt; 0,40) namun kemiripan farmakofor 3D tinggi (RMSD &le; 0,8 &Aring;).</li><li>Contoh klasik: perpindahan inti diariil-furanon (rofecoxib) ke diariil-pirazol (celecoxib).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Tc<sub>2D</sub></strong> = Tanimoto sidik jari 2D; <strong>RMSD<sub>3D</sub></strong> = deviasi fitur antara perancah lama dan baru.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kriteria <em>Scaffold Hop</em> sejati: Tc<sub>2D</sub> &lt; 0,40 dan RMSD<sub>3D</sub> &le; 0,8 &Aring; (FitScore &ge; 0,80).</li><li><em>Exit vectors</em> inti baru harus bersudut &Delta;&theta; &le; 15&deg; terhadap bidang farmakofor.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Evaluasi 3 perancah pengganti: X (Tc<sub>2D</sub> = 0,78, RMSD = 0,30 &Aring;), Y (Tc<sub>2D</sub> = 0,24, RMSD = 0,45 &Aring;), Z (Tc<sub>2D</sub> = 0,20, RMSD = 1,45 &Aring;). Mana yang merupakan <em>scaffold hop</em> sejati?<br><em>Jawab:</em> <strong>X</strong> hanya analog dekat (Tc<sub>2D</sub> = 0,78); <strong>Z</strong> merusak geometri 3D (RMSD &gt; 0,8 &Aring;); <strong>Y</strong> memenuhi kedua syarat sehingga merupakan <strong><em>scaffold hop</em> sejati</strong>.<br><em>Latihan:</em> Klasifikasikan Perancah W dengan Tc<sub>2D</sub> = 0,32 dan RMSD = 0,65 &Aring;.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada prinsip <em>scaffold hopping</em>; sintesis heterosiklik inti dibahas di Kimia Organik Lanjut.</p>
<h4>Keterkaitan</h4><p>Membuka Bab 12 menuju Subbab 12B. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>B. Taksonomi Scaffold Hopping (1° Heterosiklik, 2° Pembukaan/Penutupan Cincin, 3° Topologi Peptidomimetik, 4° Berbasis Bentuk)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kategori derajat 1&deg;–4&deg; Böhm pada kasus desain obat nyata serta perubahan konektivitasnya.</p>
<h4>Poin bahasan</h4><ul><li><strong>1&deg; Substitusi Heteroatom:</strong> mengganti C/N/O/S dalam cincin (benzena &rarr; piridin/tiofena).</li><li><strong>2&deg; Pembukaan/Penutupan Cincin:</strong> memutus cincin membentuk ikatan H intramolekuler (<em>pseudo-ring</em>) atau menutup rantai.</li><li><strong>3&deg; Peptidomimetik:</strong> mengganti tulang punggung peptida dengan non-peptida; <strong>4&deg; Berbasis Bentuk:</strong> kerangka baru bervolume dan fitur 3D identik.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Derajat Hop</strong> = skala 1&deg;–4&deg; berdasarkan perubahan konektivitas inti.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pada Derajat 2&deg;, ikatan H intramolekuler 6-anggota (-12 s.d. -18 kJ/mol) menstabilkan konformasi datar.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Jalur A mengubah kuinazolin menjadi pirido[2,3-d]pirimidin; Jalur B membuka cincin menjadi anilino-amida dengan ikatan H intramolekuler (&Delta;G<sub>intra</sub> = -15,0 kJ/mol pada 298 K). Klasifikasikan A dan B serta hitung rasio populasi tertutup B.<br><em>Jawab:</em> A = <strong>Derajat 1&deg;</strong>; B = <strong>Derajat 2&deg;</strong>. Populasi tertutup/terbuka = exp(15,0 / 2,478) = <strong>425 : 1</strong> (&gt; 99,7%).<br><em>Latihan:</em> Klasifikasikan konversi peptida RGD menjadi perancah spiro-bisiklik non-peptida.</p>
<h4>Batas Cakupan</h4><p>Berfokus pada taksonomi <em>scaffold hopping</em>; pertukaran bioisoster gugus terminal dibahas di Bab 13.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 12A ke Subbab 12C. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14 &amp; 21; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 1.</p>
</details>

<details>
<summary><h3>C. Kekakuan Konformasional (Conformational Constraint) melalui Siklisasi dan Penguncian Cincin</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung kenaikan potensi dan selektivitas akibat pengurangan entropi pembekuan serta penolakan konformasi anti-target.</p>
<h4>Poin bahasan</h4><ul><li>Ligan fleksibel mudah berikatan silang pada beberapa subtipe reseptor (<em>promiscuous binding</em>).</li><li>Siklisasi mengunci 2–4 ikatan berputar pada konformasi bioaktif target utama sambil melarang konformasi off-target.</li><li>Penguncian sudut yang melenceng menjatuhkan afinitas drastis (<em>wrong-isomer trap</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;N<sub>rot</sub></strong> = ikatan berputar terkunci; <strong>S<sub>select</sub></strong> = K<sub>i,off-target</sub> / K<sub>i,target</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Kenaikan afinitas tanpa regangan (298 K): &Delta;&Delta;G<sub>siklis</sub> &asymp; -&Delta;N<sub>rot</sub> &middot; 3,5 kJ/mol.</li><li>Selektivitas meningkat bila konformasi terkunci menimbulkan &Delta;E<sub>strain</sub> &gt; 10 kJ/mol di off-target.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan terbuka (K<sub>i,A</sub> = 80 nM, K<sub>i,B</sub> = 160 nM) disiklisasi mengunci 3 ikatan berputar tepat di Target A namun membentur Off-Target B (K<sub>i,B</sub> = 1.800 nM). Hitung K<sub>i,A</sub> baru dan selektivitasnya (298 K).<br><em>Jawab:</em> Perbaikan A = 10<sup>(10,5 / 5,706)</sup> = <strong>69,2 kali</strong> &rarr; K<sub>i,A</sub> = 80 / 69,2 = <strong>1,16 nM</strong>. Selektivitas baru = 1.800 / 1,16 = <strong>1.552 kali</strong>.<br><em>Latihan:</em> Hitung K<sub>i,A</sub> baru bila hanya 2 ikatan berputar yang dikunci.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penguncian konformasi farmakofor; sintesis makrosiklus dibahas di Kimia Organik.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Subbab 5B dan 12B ke Subbab 12D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2 §2.2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 §13.3.</p>
</details>

<details>
<summary><h3>D. Peptidomimetika: Penerjemahan Farmakofor Peptida (Ikatan Amida dan Rantai Samping) ke Molekul Kecil Non-Peptida</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan vektor C<sub>&alpha;</sub>–C<sub>&beta;</sub> rantai samping peptida ke perancah non-peptida dan memeriksa penurunan PSA serta N<sub>rot</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Peptida alami ber-PSA tinggi (&gt; 140 &Aring;<sup>2</sup>), fleksibel, dan cepat didegradasi protease plasma (t<sub>1/2</sub> &lt; 5 menit).</li><li>Peptidomimetik mengganti tulang punggung peptida dengan perancah kaku peniru vektor rantai samping kunci.</li><li>Contoh klasik: konversi peptida RGD menjadi tirofiban dan mimetik &beta;-turn benzodiazepin.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>PSA</strong> = luas permukaan polar topologis (&Aring;<sup>2</sup>); <strong>Vektor C<sub>&alpha;</sub>–C<sub>&beta;</sub></strong> = arah proyeksi rantai samping.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat mimikri: RMSD vektor C<sub>&alpha;</sub>–C<sub>&beta;</sub> proyeksi &le; 1,0 &Aring; terhadap konformasi bioaktif peptida.</li><li>Target ADME: PSA &le; 120 &Aring;<sup>2</sup> dan N<sub>rot</sub> &le; 10 dengan penghilangan ikatan peptida labil.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Tetrapeptida (MW = 540 Da, PSA = 195 &Aring;<sup>2</sup>, N<sub>rot</sub> = 16, t<sub>1/2</sub> = 3 menit) diubah menjadi peptidomimetik siklik (MW = 415 Da, PSA = 88 &Aring;<sup>2</sup>, N<sub>rot</sub> = 6, t<sub>1/2</sub> = 240 menit, RMSD = 0,55 &Aring;). Evaluasi kelayakannya.<br><em>Jawab:</em> RMSD 0,55 &Aring; (&le; 1,0 &Aring;) menjaga farmakofor; PSA = <strong>88 &Aring;<sup>2</sup></strong> (&le; 140) dan N<sub>rot</sub> = <strong>6</strong> (&le; 10) memenuhi aturan Veber dengan stabilitas naik <strong>80 kali lipat</strong>.<br><em>Latihan:</em> Hitung persentase penurunan PSA dan N<sub>rot</sub> pada transformasi tersebut.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penerjemahan farmakofor peptida; sintesis SPPS dibahas di Biokimia Protein.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 12B–C menuju Subbab 12E. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13–14; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2.</p>
</details>

<details>
<summary><h3>E. Evaluasi Kemiripan Bentuk 3D (Shape Similarity / Tanimoto Bentuk) + Kemiripan Farmakofor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung <em>ComboScore</em> (ShapeTanimoto + ColorTanimoto) untuk menyaring kandidat <em>scaffold hopping</em> derajat 4&deg;.</p>
<h4>Poin bahasan</h4><ul><li><em>ShapeTanimoto</em> (0–1) mengukur tumpang-tindih volume Gaussian dua konformer ter-align.</li><li><em>ColorTanimoto</em> (0–1) mengukur tumpang-tindih fitur kimia ('warna': HBD, HBA, kation, anion, cincin).</li><li><em>ComboScore</em> = ST + CT (0–2) mencegah molekul berbentuk sama tetapi berpola muatan terbalik meraih skor tinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ST</strong> = O<sub>AB</sub> / (O<sub>AA</sub> + O<sub>BB</sub> - O<sub>AB</sub>); <strong>CT</strong> = <em>ColorTanimoto</em>; <strong>CS</strong> = ST + CT.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ambang <em>scaffold hopping</em> baik: ST &ge; 0,70 dan CT &ge; 0,50 (CS &ge; 1,20) dengan Tc<sub>2D</sub> &lt; 0,40.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Referensi O<sub>AA</sub> = 320 &Aring;<sup>3</sup> dibandingkan dengan Kandidat M (O<sub>MM</sub> = 310, O<sub>AM</sub> = 250, CT = 0,68) dan N (O<sub>NN</sub> = 320, O<sub>AN</sub> = 270, CT = 0,18). Hitung ST dan ComboScore.<br><em>Jawab:</em> <strong>M:</strong> ST = 250/380 = <strong>0,658</strong>; CS = <strong>1,338</strong>. <strong>N:</strong> ST = 270/370 = <strong>0,730</strong>; CS = <strong>0,910</strong>. Kandidat M jauh lebih unggul.<br><em>Latihan:</em> Hitung ST dan CS untuk Kandidat P (O<sub>PP</sub> = 300, O<sub>AP</sub> = 260, CT = 0,72).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada penilaian bentuk + farmakofor; algoritma penyelarasan kuaternion dibahas di Kimia Komputasi.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 12 menuju Bab 13. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 &amp; 4; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

</details>

<details>
<summary><h2>Bab 13: Bioisosterisme sebagai Alat Pertukaran Fitur Farmakofor dan Auxofor</h2></summary>
<p><strong>Catatan:</strong> Membahas penggantian gugus fungsional atau perancah dengan bioisoster klasik maupun non-klasik untuk mempertahankan fitur farmakofor sekaligus memperbaiki ADME atau paten.</p>
<details>
<summary><h3>A. Konsep Bioisosterisme Klasik (Grimm & Erlenmeyer) dan Non-Klasik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengklasifikasikan kandidat pengganti gugus ke dalam bioisoster klasik dan non-klasik serta mengevaluasi kesetaraan fitur farmakofornya.</p>
<h4>Poin bahasan</h4><ul><li>Hukum pergeseran hidrida Grimm mengelompokkan gugus berelektron valensi total sama (-CH<sub>2</sub>-, -NH-, -O-, -F).</li><li>Erlenmeyer memperluas isoster ke molekul dengan lapisan elektron terluar dan sifat fisikokimia serupa.</li><li>Bioisoster non-klasik (Burger) tidak mensyaratkan kesamaan jumlah atom, melainkan kesetaraan geometri, distribusi muatan, dan efek biologis.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Bioisoster Klasik</strong> = kesetaraan valensi/sterik (mis. benzena vs tiofena); <strong>Bioisoster Non-Klasik</strong> = kesetaraan fitur farmakofor tanpa kesamaan rumus atom.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Langkah substitusi: (1) identifikasi peran fitur (HBD, HBA, ionik, hidrofobik), (2) ukur jarak vektor (&Aring;), (3) cek pergeseran pK<sub>a</sub> dan log P.</li><li>Kriteria sukses: retensi IC<sub>50</sub> atau K<sub>i</sub> dalam faktor &le; 3 kali lipat dengan perbaikan minimal satu parameter ADME/selektivitas.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan induk memiliki K<sub>i</sub> = 12 nM dan t<sub>1/2</sub> mikrosom = 8 menit dengan cincin fenil (log P = 3,4). Penggantian klasik dengan tiofena memberi K<sub>i</sub> = 18 nM, log P = 3,1, dan t<sub>1/2</sub> = 22 menit. Hitung rasio &Delta;K<sub>i</sub> dan kelipatan stabilitas.<br><em>Jawab:</em> Rasio K<sub>i</sub> = 18 / 12 = <strong>1,5 kali</strong> (&le; 3 kali, farmakofor terjaga); stabilitas naik 22 / 8 = <strong>2,75 kali</strong>; log P turun <strong>0,3 unit</strong>.<br><em>Latihan:</em> Jika penggantian piridina memberi K<sub>i</sub> = 90 nM, hitung rasio afinitasnya.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada klasifikasi bioisoster dalam pertukaran farmakofor/auxofor; sintesis kimia gugus pengganti tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 12 ke Subbab 13B. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>B. Bioisoster Asam Karboksilat: Tetrazol, Asil Sulfonamida, dan Oksadiazolon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih bioisoster karboksilat (-COOH) berdasarkan kesesuaian pK<sub>a</sub>, delokalisasi muatan negatif, dan keseimbangan lipofilisitas.</p>
<h4>Poin bahasan</h4><ul><li>Asam karboksilat (pK<sub>a</sub> &asymp; 4–5) terionisasi &gt; 99% pada pH 7,4 sebagai akseptor ikatan hidrogen ganda dan fitur anionik.</li><li>1H-tetrazol (pK<sub>a</sub> &asymp; 4,5–4,9) menyamai keasaman -COOH dengan log P naik ~0,5–1,0 unit serta tahan konjugasi fase II tertentu.</li><li>Asil sulfonamida (-CONHSO<sub>2</sub>R, pK<sub>a</sub> &asymp; 3,5–5,0) dan 1,2,4-oksadiazol-5-on (pK<sub>a</sub> &asymp; 5,5–6,0) memberi vektor HBA tambahan dan penyetelan pK<sub>a</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>f<sub>ion</sub></strong> = 1 / (1 + 10<sup>pK<sub>a</sub> - pH</sup>) = fraksi teranionisasi pada pH 7,4; <strong>Tetrazol</strong> = bioisoster heterosiklik bermuatan -1.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung % terionisasi pada pH 7,4: % ion = 100 / (1 + 10<sup>pK<sub>a</sub> - 7,4</sup>).</li><li>Jaga jarak pusat muatan negatif ke atom jangkar dalam toleransi &le; 1,2 &Aring; untuk jembatan garam terarah.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada pH 7,4, bandingkan f<sub>ion</sub> asam karboksilat (pK<sub>a</sub> = 4,4), 1H-tetrazol (pK<sub>a</sub> = 4,9), dan 1,2,4-oksadiazol-5-on (pK<sub>a</sub> = 5,8).<br><em>Jawab:</em> -COOH: 1 / (1 + 10<sup>-3</sup>) = <strong>99,90%</strong>. Tetrazol: 1 / (1 + 10<sup>-2,5</sup>) = <strong>99,68%</strong>. Oksadiazolon: 1 / (1 + 10<sup>-1,6</sup>) = <strong>97,55%</strong>.<br><em>Latihan:</em> Hitung f<sub>ion</sub> asam hidroksamat (pK<sub>a</sub> = 8,8) pada pH 7,4.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kesetaraan farmakofor/ionisasi bioisoster karboksilat; mekanisme UDP-glukuronosiltransferase dibahas di Buku 32.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 13A menuju kasus losartan Bab 16. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14 §14.1; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14.</p>
</details>

<details>
<summary><h3>C. Bioisoster Amida dan Ester: 1,2,3-Triazol, Fluoroalkena, dan Oksadiazol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan bioisoster amida atau ester tahan hidrolisis yang mempertahankan momen dipol dan pola HBD/HBA di kantong pengikatan.</p>
<h4>Poin bahasan</h4><ul><li>1,4-disubstitusi 1,2,3-triazol meniru geometri trans-amida dengan C(5)-H sebagai HBD lemah dan N(2)/N(3) sebagai HBA bermomen dipol ~5 D.</li><li>Z-fluoroalkena mengunci geometri planar trans-amida dan meniru elektronika karbonil tanpa ikatan peptida labil.</li><li>1,2,4- dan 1,3,4-oksadiazol menggantikan ester/amida dengan ketahanan hidrolisis tinggi serta arah vektor HBA terukur.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Bioisoster Trans-Amida</strong> = gugus planar bersudut ~120&deg; yang mempertahankan jarak C<sub>&alpha;1</sub>–C<sub>&alpha;2</sub> (~3,8 &Aring;) dan polaritas dipol.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ukur deviasi jarak jangkar C<sub>&alpha;1</sub>–C<sub>&alpha;2</sub> (&Delta;d &le; 0,4 &Aring; dari 3,8 &Aring;) dan cek hilangnya HBD N-H.</li><li>Bandingkan momen dipol (&mu;) dan log D<sub>7,4</sub> untuk menjaga kelarutan.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Amida trans inhibitor protease berjarak C<sub>&alpha;1</sub>–C<sub>&alpha;2</sub> = 3,82 &Aring; (t<sub>1/2</sub> = 12 menit, IC<sub>50</sub> = 25 nM). Penggantian 1,4-triazol memberi jarak 4,05 &Aring;, t<sub>1/2</sub> = 180 menit, dan IC<sub>50</sub> = 35 nM. Hitung &Delta;d dan rasio t<sub>1/2</sub>.<br><em>Jawab:</em> &Delta;d = |4,05 - 3,82| = <strong>0,23 &Aring;</strong> (&le; 0,4 &Aring;); rasio t<sub>1/2</sub> = 180 / 12 = <strong>15 kali</strong>; perubahan IC<sub>50</sub> = 35 / 25 = <strong>1,4 kali</strong>.<br><em>Latihan:</em> Hitung % perubahan IC<sub>50</sub> bila 1,3,4-oksadiazol mengubah IC<sub>50</sub> dari 40 nM menjadi 52 nM.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kesetaraan fitur amida/ester; mekanisme sintesis klik CuAAC tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 12D menuju Subbab 13D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13–14.</p>
</details>

<details>
<summary><h3>D. Bioisoster Cincin Fenil Kaya <em>sp</em><sup>3</sup>: BCP, Kubana, dan Oksetana</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menganalisis kesesuaian jarak linier para-fenilena dengan bioisoster <em>sp</em><sup>3</sup> kaku serta dampaknya terhadap F<em>sp</em><sup>3</sup> dan kelarutan.</p>
<h4>Poin bahasan</h4><ul><li>Benzena tersubstitusi-1,4 (jarak C<sub>ipso</sub>–C<sub>para</sub> ~2,79 &Aring;) dapat diganti BCP (C1–C3 ~1,85 &Aring;) atau kubana (C1–C4 ~2,72 &Aring;).</li><li>Kenaikan fraksi karbon <em>sp</em><sup>3</sup> (F<em>sp</em><sup>3</sup>) mematahkan penumpukan &pi;-&pi; kristal sehingga meningkatkan kelarutan akuatik.</li><li>Oksetana (cincin 4-anggota ber-O) berperan sebagai bioisoster gem-dimetil atau karbonil penambah HBA penekan lipofilisitas.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>F<em>sp</em><sup>3</sup></strong> = N<sub>C-sp3</sub> / N<sub>C-total</sub>; <strong>BCP</strong> = bisiklo[1.1.1]pentana.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Target proyek modern: naikkan F<em>sp</em><sup>3</sup> ke rentang &ge; 0,30–0,42.</li><li>Pastikan cincin fenil asli tidak berperan sebagai farmakofor &pi;-&pi; atau kation-&pi; wajib sebelum diganti BCP.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Molekul C<sub>20</sub>H<sub>20</sub>N<sub>2</sub>O<sub>2</sub> memiliki 14 C <em>sp</em><sup>2</sup> dan 6 C <em>sp</em><sup>3</sup>. Satu para-fenilena (6 C <em>sp</em><sup>2</sup>) diganti kubana (8 C <em>sp</em><sup>3</sup>) sehingga C<sub>total</sub> = 22. Hitung kenaikan F<em>sp</em><sup>3</sup> dan selisih jarak jembatan (2,79 vs 2,72 &Aring;).<br><em>Jawab:</em> F<em>sp</em><sup>3</sup> awal = 6 / 20 = <strong>0,300</strong>; baru = (6 + 8) / 22 = <strong>0,636</strong> (naik +0,336). Selisih jarak = |2,79 - 2,72| = <strong>0,07 &Aring;</strong>.<br><em>Latihan:</em> Hitung F<em>sp</em><sup>3</sup> jika diganti BCP (5 C <em>sp</em><sup>3</sup>).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada geometri penggantian cincin dan efek kelarutan; sintesis kubana atau kristalografi sinar-X tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Memperluas Bab 12 ke Bab 14. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14.</p>
</details>

<details>
<summary><h3>E. Dampak Pertukaran Bioisoster pada Jarak Fitur Farmakofor dan Profil ADME</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengukur pergeseran jarak fitur farmakofor dan perubahan <em>Ligand Lipophilicity Efficiency</em> (LLE) untuk memvalidasi substitusi bioisosterik.</p>
<h4>Poin bahasan</h4><ul><li>Substitusi bioisoster menggeser jarak/sudut fitur farmakofor sekaligus mengubah cLogP/LogD dan pK<sub>a</sub>.</li><li>Metrik LLE = pIC<sub>50</sub> - cLogP memisahkan kenaikan afinitas sejati dari efek hidrofobik semu.</li><li>Kenaikan LLE &ge; 1,0 unit dengan deviasi jarak fitur &Delta;d &le; 0,5 &Aring; menandakan optimasi auxofor-farmakofor sukses.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>LLE</strong> = pIC<sub>50</sub> - cLogP (pIC<sub>50</sub> = 9 - log<sub>10</sub>[IC<sub>50</sub> nM]); <strong>&Delta;LLE</strong> = LLE<sub>baru</sub> - LLE<sub>induk</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung pIC<sub>50</sub> = 9 - log<sub>10</sub>(IC<sub>50</sub> dalam nM).</li><li>Syarat lolos dua sumbu: &Delta;d fitur &le; 0,5 &Aring; dan &Delta;LLE &ge; +0,5 hingga +1,0.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Induk (IC<sub>50</sub> = 100 nM, cLogP = 4,2) diubah menjadi analog 1,3,4-oksadiazol (IC<sub>50</sub> = 40 nM, cLogP = 2,9, &Delta;d = 0,31 &Aring;). Hitung &Delta;LLE.<br><em>Jawab:</em> LLE<sub>induk</sub> = 7,00 - 4,20 = <strong>2,80</strong>. pIC<sub>50</sub> baru = 9 - 1,602 = 7,398 &rarr; LLE<sub>baru</sub> = 7,398 - 2,90 = <strong>4,498</strong>. &Delta;LLE = <strong>+1,70 unit</strong> dengan &Delta;d = 0,31 &Aring; (&le; 0,5 &Aring;), sangat berhasil.<br><em>Latihan:</em> Hitung &Delta;LLE bila analog kedua ber-IC<sub>50</sub> = 10 nM namun cLogP = 5,5.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada LLE dan toleransi geometri; pemodelan QSAR multivariat dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 13 menuju Bab 14. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13–14.</p>
</details>

</details>

<details>
<summary><h2>Bab 14: Farmakofor Anti-Target dan Penghindaran Toksisitas (Off-Target & ADME/Tox Pharmacophores)</h2></summary>
<p><strong>Catatan:</strong> Membahas pemodelan farmakofor negatif (anti-target) untuk memprediksi dan menghilangkan interaksi berbahaya pada kanal hERG, GPCR off-target, transporter P-gp, dan enzim CYP sebagai filter selektivitas.</p>
<details>
<summary><h3>A. Farmakofor Kanal Kalium hERG: Fitur Kationik Dasar + Dua Cincin Aromatik/Hidrofobik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi kombinasi fitur pemicu blokade kanal hERG (Kv11.1) dan menghitung margin keselamatan terhadap kadar bebas plasma.</p>
<h4>Poin bahasan</h4><ul><li>Pori hERG dilapisi residu Tyr652 dan Phe656 yang membentuk interaksi &pi;-&pi; dan kation-&pi; dengan obat.</li><li>Farmakofor klasik hERG berupa satu amina basa terprotonasi (PI) diapit dua hingga tiga cincin aromatik/hidrofobik (AR/HY).</li><li>Jarak PI–AR khas 5,0–8,5 &Aring; dan AR–AR 6,0–10,0 &Aring;, diperkuat log P &gt; 3,0 dan pK<sub>a</sub> &gt; 8,0.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Bloker hERG</strong> = penghambat arus I<sub>Kr</sub> kanal Kv11.1; <strong>SI<sub>hERG</sub></strong> = hERG IC<sub>50</sub> / C<sub>max,unbound</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Margin aman praklinis: SI<sub>hERG</sub> = hERG IC<sub>50</sub> / C<sub>max,unbound</sub> &ge; 30–100 kali.</li><li>Waspadai trias PI + 2 AR dengan pK<sub>a</sub> &gt; 7,5 dan log D<sub>7,4</sub> &gt; 2,5.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat obat (C<sub>max,unbound</sub> = 45 nM) menghambat hERG dengan IC<sub>50</sub> = 0,9 &mu;M (900 nM). Hitung SI<sub>hERG</sub>.<br><em>Jawab:</em> SI<sub>hERG</sub> = 900 / 45 = <strong>20 kali</strong> (&lt; 30, <strong>gagal</strong> memenuhi batas aman sehingga farmakofor hERG harus dipatahkan).<br><em>Latihan:</em> Hitung target minimal hERG IC<sub>50</sub> (&mu;M) jika C<sub>max,unbound</sub> = 80 nM untuk margin 50 kali.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pola farmakofor hERG dan margin keselamatan; elektrofisiologi patch-clamp dibahas di Farmakologi.</p>
<h4>Keterkaitan</h4><p>Mendasari strategi modifikasi auxofor Subbab 14B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 14; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15.</p>
</details>

<details>
<summary><h3>B. Strategi Auxofor Mematahkan Farmakofor hERG Tanpa Kehilangan Aktivitas Primer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan penalaan pK<sub>a</sub>, pembentukan zwitterion, dan pemecahan simetri aromatik untuk menaikkan hERG IC<sub>50</sub> tanpa merusak potensi primer.</p>
<h4>Poin bahasan</h4><ul><li>Menurunkan pK<sub>a</sub> amina dari &gt; 9 ke &lt; 7,0 (mis. &beta;-fluorinasi) mengurangi fraksi kationik pada pH 7,4 dan melemahkan ikatan ke Tyr652.</li><li>Memasukkan gugus karboksilat (zwitterion) atau menaikkan TPSA (&gt; 75 &Aring;<sup>2</sup>) umumnya menurunkan afinitas hERG &gt; 10–30 kali.</li><li>Memutus koplanaritas cincin aromatik atau mengganti satu fenil dengan oksetana merusak penumpukan &pi;-&pi; dengan Phe656.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Auxofor Anti-hERG</strong> = gugus penarik elektron atau pembentuk zwitterion di luar farmakofor inti penurun fraksi kationik/log D.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung fraksi kationik pada pH 7,4: f<sub>kat</sub> = 1 / (1 + 10<sup>7,4 - pK<sub>a</sub></sup>).</li><li>Jaga retensi IC<sub>50,target</sub> dalam batas &le; 2 kali lipat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Fluorinasi-&beta; menurunkan pK<sub>a</sub> piperidina dari 9,4 menjadi 6,8, menaikkan hERG IC<sub>50</sub> dari 0,8 &mu;M ke 24 &mu;M, sementara IC<sub>50,target</sub> berubah dari 10 nM ke 14 nM. Hitung perubahan f<sub>kat</sub> (pH 7,4) dan rasio selektivitas.<br><em>Jawab:</em> f<sub>kat</sub>(9,4) = 1 / (1 + 10<sup>-2,0</sup>) = <strong>99,01%</strong>; f<sub>kat</sub>(6,8) = 1 / (1 + 10<sup>0,6</sup>) = <strong>20,08%</strong>. Selektivitas naik dari 800/10 = <strong>80</strong> ke 24.000/14 = <strong>1.714</strong> (naik <strong>21,4 kali</strong>).<br><em>Latihan:</em> Hitung f<sub>kat</sub> pada pH 7,4 jika pK<sub>a</sub> = 6,0.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada modifikasi auxofor anti-hERG; uji toksikologi in vivo dibahas di Farmakologi Keamanan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 14A menuju Subbab 14C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 14.</p>
</details>

<details>
<summary><h3>C. Farmakofor Anti-Target GPCR (&alpha;<sub>1A</sub>-Adrenergik, 5-HT<sub>2B</sub>) dan Selektivitas Subtipe</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan perbedaan kantong sekunder dan gerbang sterik antar-subtipe GPCR untuk merancang auxofor penolak anti-target.</p>
<h4>Poin bahasan</h4><ul><li>GPCR aminergik berbagi residu Asp<sup>3.32</sup> terkonservasi sebagai jangkar amina terprotonasi dan sub-kantong aromatik berjarak 5–7 &Aring;.</li><li>Agonisme 5-HT<sub>2B</sub> memicu valvulopati jantung, sedangkan antagonisme &alpha;<sub>1A</sub> memicu hipotensi ortostatik.</li><li>Selektivitas dicapai dengan memasang auxofor sterik yang membentur residu besar spesifik pada anti-target.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Asp<sup>3.32</sup></strong> = jangkar ionik TM3 GPCR aminergik; <strong>Steric Clash</strong> = benturan van der Waals pada anti-target.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung indeks selektivitas subtipe: SI = K<sub>i,anti-target</sub> / K<sub>i,target</sub> (minimal &ge; 100 kali).</li><li>Gunakan <em>exclusion spheres</em> hasil tumpang-tindih anti-target sebelum sintesis.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat antidepresan mengikat target 5-HT<sub>1A</sub> (K<sub>i</sub> = 4 nM) dan anti-target 5-HT<sub>2B</sub> (K<sub>i</sub> = 28 nM). Penambahan metoksi orto (benturan sterik pada Leu209 5-HT<sub>2B</sub>) mengubah K<sub>i,5-HT1A</sub> menjadi 6 nM dan K<sub>i,5-HT2B</sub> menjadi 1.800 nM. Hitung kenaikan SI.<br><em>Jawab:</em> SI awal = 28 / 4 = <strong>7 kali</strong>; SI baru = 1.800 / 6 = <strong>300 kali</strong> (&ge; 100 kali, naik <strong>42,9 kali lipat</strong>).<br><em>Latihan:</em> Hitung K<sub>i</sub> minimal pada &alpha;<sub>1A</sub> jika K<sub>i,target</sub> = 2,5 nM dan target SI &ge; 200 kali.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada anti-target GPCR aminergik; transduksi sinyal G-protein dibahas di Biokimia Reseptor.</p>
<h4>Keterkaitan</h4><p>Melengkapi Subbab 14A–B menuju Subbab 14D. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 13; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 6.</p>
</details>

<details>
<summary><h3>D. Farmakofor Substrat Transporter Efluks P-glikoprotein (P-gp) dan Penghindaran Sawar Darah-Otak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi efluks P-gp dari pola HBA, berat molekul, serta TPSA dan merancang auxofor pengendali penetrasi otak.</p>
<h4>Poin bahasan</h4><ul><li>Farmakofor P-gp (ABCB1) dicirikan pasangan 2–3 fitur HBA berjarak 2,5 &Aring; dan 4,6 &Aring; bersama cincin aromatik serta amina terprotonasi.</li><li>TPSA &gt; 90 &Aring;<sup>2</sup>, HBD &ge; 3, dan MW &gt; 450 Da memicu rasio efluks tinggi (ER &gt; 2,5).</li><li>Menekan TPSA &le; 70 &Aring;<sup>2</sup> dan HBD &le; 1 meloloskan obat SSP; menaikkan HBD/TPSA menahan obat perifer di luar otak.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ER (Efflux Ratio)</strong> = P<sub>app(B&rarr;A)</sub> / P<sub>app(A&rarr;B)</sub> pada MDCK-MDR1; ER &ge; 2,5 = substrat P-gp kuat.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Target penetrasi SSP mensyaratkan ER &lt; 2,0.</li><li>Kurangi pasangan HBA 2,5–4,6 &Aring; atau sembunyikan HBD via ikatan hidrogen intramolekuler (IMHB).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat SSP memiliki P<sub>app(A&rarr;B)</sub> = 6,0 &times; 10<sup>-6</sup> cm/s dan P<sub>app(B&rarr;A)</sub> = 36,0 &times; 10<sup>-6</sup> cm/s. Siklisasi menurunkan TPSA dari 98 ke 64 &Aring;<sup>2</sup> sehingga P<sub>app(A&rarr;B)</sub> = 22,0 &times; 10<sup>-6</sup> dan P<sub>app(B&rarr;A)</sub> = 28,6 &times; 10<sup>-6</sup> cm/s. Hitung ER.<br><em>Jawab:</em> ER awal = 36,0 / 6,0 = <strong>6,0</strong>; ER baru = 28,6 / 22,0 = <strong>1,3</strong> (&lt; 2,0, bebas efluks P-gp).<br><em>Latihan:</em> Hitung ER bila P<sub>app(A&rarr;B)</sub> = 8,5 &times; 10<sup>-6</sup> dan P<sub>app(B&rarr;A)</sub> = 25,5 &times; 10<sup>-6</sup> cm/s.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada ciri farmakofor substrat P-gp; genetika polimorfisme ABCB1 tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 10 ke Subbab 14E. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 14; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14.</p>
</details>

<details>
<summary><h3>E. Farmakofor Penghambat CYP3A4, CYP2D6, dan CYP2C9 sebagai Filter Selektivitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali fitur koordinasi heme dan jangkar polar pada inhibitor CYP utama serta merancang penghalang sterik untuk meniadakan inhibisi.</p>
<h4>Poin bahasan</h4><ul><li>Inhibitor CYP3A4 kerap memakai heterosikel nitrogen (piridina, imidazol) yang berkoordinasi ke Fe<sup>3+</sup> heme (ikatan tipe II).</li><li>CYP2D6 mengenali amina dasar berjarak 5–7 &Aring; dari cincin aromatik, sedangkan CYP2C9 menyukai fitur anionik berjarak 7–10 &Aring; dari pusat hidrofobik.</li><li>Substitusi metil orto di sebelah nitrogen piridina memutus koordinasi Fe–N secara sterik.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Koordinasi Tipe II</strong> = ikatan datif N heterosiklik ke Fe<sup>3+</sup> heme CYP; <strong>DDI</strong> = <em>drug-drug interaction</em>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Ambang aman: CYP IC<sub>50</sub> &gt; 10 &mu;M pada isoform 3A4, 2D6, 2C9, 2C19, 1A2.</li><li>Tambahkan substituen C-2/C-6 pada piridina (&lt; 2,8 &Aring; dari aksial Fe) untuk memblokir ikatan heme.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Inhibitor kinase ber-4-piridil menghambat CYP3A4 (IC<sub>50</sub> = 0,4 &mu;M). Penambahan 2-metil pada piridina menaikkan CYP3A4 IC<sub>50</sub> menjadi 28 &mu;M, dengan IC<sub>50,kinase</sub> tetap 12 nM. Hitung penurunan inhibisi dan selektivitas baru.<br><em>Jawab:</em> Inhibisi CYP3A4 melemah 28 / 0,4 = <strong>70 kali</strong> (&gt; 10 &mu;M); selektivitas = 28.000 / 12 = <strong>2.333 kali</strong>.<br><em>Latihan:</em> Jelaskan dampak pemendekan jarak N<sup>+</sup>–aromatik dari 5,8 &Aring; menjadi 3,2 &Aring; terhadap pengikatan Asp301 CYP2D6.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas farmakofor inhibisi CYP sebagai filter selektivitas; reaksi metabolisme Fase I dan II dibahas lengkap di Buku 32.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 14 menuju Bab 15. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 14; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 8.</p>
</details>

</details>

<details>
<summary><h2>Bab 15: Desain Obat Multi-Target (Polypharmacology) Berbasis Penggabungan Farmakofor</h2></summary>
<p><strong>Catatan:</strong> Menguraikan perancangan molekul tunggal yang memodulasi dua atau lebih target biologis secara terencana melalui strategi penggabungan farmakofor dan pendekatan SOSA.</p>
<details>
<summary><h3>A. Strategi Penggabungan Farmakofor: Fused, Merged, dan Linked</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih arsitektur penggabungan farmakofor (<em>linked</em>, <em>fused</em>, atau <em>merged</em>) berdasarkan tingkat tumpang-tindih fitur kedua ligan induk.</p>
<h4>Poin bahasan</h4><ul><li><em>Linked</em> menautkan dua farmakofor utuh melalui rantai penghubung; paling mudah dirancang tetapi menghasilkan MW besar.</li><li><em>Fused</em> menempelkan tepi dua farmakofor secara langsung tanpa penghubung panjang.</li><li><em>Merged</em> meleburkan fitur bersama (mis. cincin aromatik + HBA) ke satu kerangka inti ringkas berefisiensi atom tertinggi.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Linked</strong> = F<sub>1</sub>–Linker–F<sub>2</sub>; <strong>Fused</strong> = F<sub>1</sub>–F<sub>2</sub> bersinggungan; <strong>Merged</strong> = F<sub>1</sub> &cap; F<sub>2</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung LE gabungan: LE<sub>multi</sub> = (1,37 / N<sub>heavy</sub>) &times; [(pIC<sub>50,A</sub> + pIC<sub>50,B</sub>) / 2].</li><li>Prioritaskan <em>merged</em> bila kedua ligan berbagi minimal dua fitur spasial identik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dua induk ber-N<sub>heavy</sub> = 18 dan 16. Hibrida <em>linked</em> memiliki N<sub>heavy</sub> = 40 (pIC<sub>50,A</sub> = 7,3, pIC<sub>50,B</sub> = 7,0), sedangkan <em>merged</em> berbagi 8 atom (N<sub>heavy</sub> = 26; pIC<sub>50,A</sub> = 7,4, pIC<sub>50,B</sub> = 7,2). Hitung LE<sub>multi</sub> keduanya.<br><em>Jawab:</em> <strong>Linked:</strong> (1,37 / 40) &times; 7,15 = <strong>0,245</strong>. <strong>Merged:</strong> (1,37 / 26) &times; 7,30 = <strong>0,385</strong> (unggul 57%).<br><em>Latihan:</em> Hitung LE<sub>multi</sub> untuk desain <em>fused</em> (N<sub>heavy</sub> = 32, pIC<sub>50</sub> rata-rata = 7,1).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada geometri penggabungan farmakofor; biologi jaringan penyakit dibahas di Farmakologi Sistem.</p>
<h4>Keterkaitan</h4><p>Mendasari tantangan sifat fisikokimia Subbab 15B. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 19; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13.</p>
</details>

<details>
<summary><h3>B. Tantangan Berat Molekul dan Permeabilitas pada Hibrida Linked</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi pelanggaran aturan Lipinski/Veber pada hibrida <em>linked</em> dan menentukan pemangkasan auxofor perifer.</p>
<h4>Poin bahasan</h4><ul><li>Hibrida <em>linked</em> kerap melampaui batas Ro5 (MW &gt; 500 Da, TPSA &gt; 140 &Aring;<sup>2</sup>, N<sub>rot</sub> &gt; 10) sehingga menurunkan permeabilitas oral.</li><li>Linkage alkil fleksibel menaikkan cLogP dan penalti entropi konformasi (&Delta;S<sub>conf</sub>).</li><li>Penggantian linker dengan cincin kaku dan pemangkasan auxofor non-esensial memulihkan profil oral.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>bRo5</strong> = <em>beyond Rule of 5</em> (MW &gt; 500 Da); <strong>TPSA</strong> = luas permukaan polar topologis.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Audit jumlah pelanggaran Ro5 (MW &gt; 500, cLogP &gt; 5, HBD &gt; 5, HBA &gt; 10) dan Veber (N<sub>rot</sub> &gt; 10 atau TPSA &gt; 140).</li><li>Pangkas atom berat non-esensial agar MW &le; 500 Da dan TPSA &le; 120 &Aring;<sup>2</sup>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hibrida <em>linked</em> awal (MW = 612 Da, cLogP = 5,4, HBD = 4, HBA = 9, TPSA = 132 &Aring;<sup>2</sup>, N<sub>rot</sub> = 13) dioptimasi menjadi MW = 488 Da, cLogP = 3,9, TPSA = 104 &Aring;<sup>2</sup>, N<sub>rot</sub> = 7. Evaluasi pelanggaran Ro5/Veber.<br><em>Jawab:</em> <strong>Awal:</strong> melanggar 2 Ro5 (MW, cLogP) dan 1 Veber (N<sub>rot</sub>). <strong>Sesudah:</strong> <strong>0 pelanggaran</strong> Ro5 maupun Veber.<br><em>Latihan:</em> Hitung persentase penurunan berat molekul tersebut.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada sifat fisikokimia desain multi-target; formulasi nanopartikel bRo5 dibahas di Farmasetika.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 15A menuju Subbab 15C. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 &amp; 19; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 14.</p>
</details>

<details>
<summary><h3>C. Optimasi Potensi Berimbang (Balanced Potency) Antar-Target</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung rasio potensi (R<sub>pot</sub>) antar-target dan menyetel auxofor agar kedua target terokupansi bersamaan pada satu dosis.</p>
<h4>Poin bahasan</h4><ul><li>Rasio IC<sub>50</sub> yang timpang (mis. 1 nM vs 500 nM) membuat dosis klinis hanya memblokir target terkuat.</li><li>Desain <em>balanced potency</em> menargetkan R<sub>pot</sub> = IC<sub>50,lemah</sub> / IC<sub>50,kuat</sub> &le; 10 kali (ideal &le; 3 kali).</li><li>Penyetelan dicapai melalui modifikasi auxofor di residu non-konservasi tanpa mengganggu farmakofor inti bersama.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>R<sub>pot</sub></strong> = max(K<sub>i,A</sub>, K<sub>i,B</sub>) / min(K<sub>i,A</sub>, K<sub>i,B</sub>); <strong>f<sub>occ</sub></strong> = [L]<sub>free</sub> / ([L]<sub>free</sub> + K<sub>i</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung okupansi tiap target: f<sub>occ</sub> = [L]<sub>free</sub> / ([L]<sub>free</sub> + K<sub>i</sub>).</li><li>Targetkan R<sub>pot</sub> &le; 5–10 dan f<sub>occ</sub> &ge; 0,70 pada kedua target.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada [L]<sub>free</sub> = 20 nM, kandidat awal memiliki K<sub>i,A</sub> = 4 nM dan K<sub>i,B</sub> = 160 nM; setelah optimasi menjadi K<sub>i,A</sub> = 5 nM dan K<sub>i,B</sub> = 12 nM. Hitung R<sub>pot</sub> dan f<sub>occ</sub>.<br><em>Jawab:</em> <strong>Awal:</strong> R<sub>pot</sub> = <strong>40</strong>; f<sub>occ,A</sub> = <strong>83,3%</strong>, f<sub>occ,B</sub> = 20/180 = <strong>11,1%</strong>. <strong>Sesudah:</strong> R<sub>pot</sub> = 12/5 = <strong>2,4</strong>; f<sub>occ,A</sub> = <strong>80,0%</strong>, f<sub>occ,B</sub> = 20/32 = <strong>62,5%</strong>.<br><em>Latihan:</em> Hitung [L]<sub>free</sub> minimal agar f<sub>occ,B</sub> (K<sub>i,B</sub> = 12 nM) mencapai 75%.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada keseimbangan afinitas dan okupansi dua target; pemodelan PK/PD dibahas di Farmakologi Kuantitatif.</p>
<h4>Keterkaitan</h4><p>Mendasari studi kasus Subbab 15D. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 19; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2.</p>
</details>

<details>
<summary><h3>D. Studi Kasus Desain Dual Inhibitor AChE–MAO-B untuk Penyakit Alzheimer</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fitur farmakofor bersama inhibitor AChE dan MAO-B ke dalam satu molekul penembus otak (ladostigil).</p>
<h4>Poin bahasan</h4><ul><li>Farmakofor inhibitor MAO-B (rasagilin) memerlukan gugus propargilamina (aduk FAD) pada cincin indana.</li><li>Farmakofor inhibitor AChE memerlukan gugus karbamat (situs katalitik) dan cincin aromatik.</li><li>Ladostigil meleburkan karbamat ke posisi C-6 indana rasagilin (<em>merged</em>), menghasilkan MW hanya 246 Da.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>AChE</strong> = asetilkolinesterase; <strong>MAO-B</strong> = monoamina oksidase-B; <strong>Propargilamina</strong> = -NH-CH<sub>2</sub>-C&equiv;CH.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Syarat SSP pada desain <em>merged</em>: MW &le; 400 Da, TPSA &le; 70 &Aring;<sup>2</sup>, HBD &le; 2.</li><li>Jaga orientasi relatif karbamat dan propargilamina pada kerangka indana.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ladostigil (MW = 246 Da, TPSA = 42 &Aring;<sup>2</sup>) dibandingkan dengan rasagilin (171 Da) dan rivastigmin (250 Da). Pada uji awal, ladostigil mencatat IC<sub>50,MAO-B</sub> = 37 &mu;M dan IC<sub>50,AChE</sub> = 32 &mu;M. Hitung R<sub>pot</sub> dan penghematan MW dibanding gabungan langsung.<br><em>Jawab:</em> R<sub>pot</sub> = 37 / 32 = <strong>1,16</strong> (sangat seimbang). Penghematan MW = (171 + 250) - 246 = <strong>175 Da</strong> berkat strategi <em>merged</em>.<br><em>Latihan:</em> Evaluasi kepatuhan ladostigil terhadap batas TPSA SSP (&le; 70 &Aring;<sup>2</sup>).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada pemetaan farmakofor AChE–MAO-B; patofisiologi amiloid dan uji klinis tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Contoh konkret strategi <em>merged</em> sebelum Subbab 15E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 19; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 22.</p>
</details>

<details>
<summary><h3>E. Pendekatan SOSA (Selective Optimization of Side Activities) untuk Repurposing Obat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang alur pembalikan selektivitas pada pendekatan SOSA dengan memperkuat farmakofor target baru dan meredam target asli.</p>
<h4>Poin bahasan</h4><ul><li>Obat beredar telah teruji keamanannya dan sering memiliki aktivitas samping mikromolar pada target lain.</li><li>SOSA mempertahankan kerangka inti aman sambil memodifikasi auxofor untuk membalikkan rasio afinitas.</li><li>Contoh klasik: pengubahan antidepresan minaprin menjadi ligan reseptor muskarinik M<sub>1</sub> berpotensi nanomolar.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>SOSA</strong> = <em>Selective Optimization of Side Activities</em>; <strong>Pembalikan Selektivitas</strong> = (K<sub>i,baru</sub>/K<sub>i,lama</sub>)<sub>induk</sub> / (K<sub>i,baru</sub>/K<sub>i,lama</sub>)<sub>analog</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pilih obat aman dengan <em>side activity</em> K<sub>i,baru</sub> &le; 10 &mu;M.</li><li>Modifikasi auxofor hingga selektivitas berbalik minimal 1.000 kali lipat.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Obat X memiliki K<sub>i,lama</sub> = 8 nM dan K<sub>i,baru</sub> = 4.000 nM. Modifikasi SOSA menghasilkan analog X' dengan K<sub>i,lama</sub> = 5.000 nM dan K<sub>i,baru</sub> = 10 nM. Hitung faktor pembalikan selektivitas.<br><em>Jawab:</em> Rasio awal (Baru/Lama) = 4.000/8 = <strong>500</strong>; rasio baru = 10/5.000 = <strong>0,002</strong>. Faktor pembalikan = 500 / 0,002 = <strong>250.000 kali lipat</strong>.<br><em>Latihan:</em> Hitung rasio selektivitas baru jika K<sub>i,lama</sub> = 12 &mu;M dan K<sub>i,baru</sub> = 15 nM.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada konsep SOSA dalam rekayasa selektivitas; regulasi paten penggunaan kedua tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 15 menuju Bab 16. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 20; Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 1.</p>
</details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Klasik Farmakofor & Auxofor pada Terapi Sistem Saraf dan Kardiovaskular</h2></summary>
<p><strong>Catatan:</strong> Mengurai lima studi kasus historis kimia medisinal untuk memperlihatkan bagaimana pemetaan farmakofor dan penyetelan auxofor melahirkan obat-obat utama klinik.</p>
<details>
<summary><h3>A. Aturan Morfin (Morphine Rule) dan Auxofor Saklar Antagonis pada Nalokson</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi keempat elemen aturan morfin dan menjelaskan pergeseran agonis menjadi antagonis melalui modifikasi substituen N-17.</p>
<h4>Poin bahasan</h4><ul><li>Aturan Morfin (Beckett &amp; Casy) mencakup 4 fitur inti: cincin fenil, karbon kuartener <em>sp</em><sup>3</sup>, jembatan etilen, dan amina tersier terprotonasi.</li><li>Fenol 3-OH dan jembatan eter adalah auxofor penguat afinitas di reseptor &mu;-opioid.</li><li>Penggantian N-metil dengan N-alil (nalokson) atau N-siklopropilmetil mengubah agonis menjadi antagonis murni.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Aturan Morfin</strong> = [Fenil–C<sub>kuarterner</sub>–CH<sub>2</sub>CH<sub>2</sub>–NR<sub>2</sub>H<sup>+</sup>]; <strong>Saklar N-Alil</strong> = auxofor penurun efikasi (E<sub>max</sub> &rarr; 0).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Verifikasi jarak N<sup>+</sup>–pusat fenil ~4,5 &Aring; pada konformasi terikat.</li><li>Antagonis ideal mempertahankan K<sub>i</sub> &le; 5 nM dengan E<sub>max</sub> &asymp; 0%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Morfin memiliki K<sub>i</sub> = 1,8 nM (E<sub>max</sub> = 100%), 3-deoksimorfin K<sub>i</sub> = 180 nM, dan nalokson K<sub>i</sub> = 1,2 nM (E<sub>max</sub> = 0%). Hitung &Delta;&Delta;G auxofor 3-OH pada 310 K (RT = 2,58 kJ/mol) dan rasio afinitas nalokson.<br><em>Jawab:</em> &Delta;&Delta;G<sub>3-OH</sub> = 2,58 &times; ln(180/1,8) = <strong>11,88 kJ/mol</strong>. Rasio afinitas nalokson/morfin = 1,8/1,2 = <strong>1,5 kali lebih kuat</strong> sambil mematikan E<sub>max</sub>.<br><em>Latihan:</em> Hitung &Delta;&Delta;G (310 K) bila penghilangan jembatan eter menurunkan K<sub>i</sub> 15 kali.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada farmakofor &mu;-opioid dan auxofor N-alil; farmakologi adiksi dan glukuronidasi tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Mencontohkan Bab 8. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 24; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 14.</p>
</details>

<details>
<summary><h3>B. Farmakofor &beta;-Adrenergik Ariloksipropanolamina: Dari Isoprenalin ke Propranolol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan perbedaan farmakofor agonis ariletanolamina dan antagonis ariloksipropanolamina pada reseptor &beta;-adrenergik.</p>
<h4>Poin bahasan</h4><ul><li>Agonis alami memakai ariletanolamina dengan dua katekol-OH (HBD) pengaktif Ser203/Ser207 TM5.</li><li>Penggantian katekol menjadi naftil (propranolol) memblokir aktivasi reseptor dan menghindari metabolisme COMT.</li><li>Penyisipan jembatan -OCH<sub>2</sub>- menyelaraskan kembali &beta;-OH dan amina isopropil ke Asp113/Asn312.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Ariletanolamina</strong> = Ar–CH(OH)–CH<sub>2</sub>–NHR; <strong>Ariloksipropanolamina</strong> = Ar–O–CH<sub>2</sub>–CH(OH)–CH<sub>2</sub>–NHR.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Enantiomer aktif &beta;-blocker berkonfigurasi <strong>(S)</strong> (setara ruang dengan <strong>(R)</strong> pada agonis alami).</li><li>Hitung rasio eudismik: ER = K<sub>i,(R)</sub> / K<sub>i,(S)</sub>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada reseptor &beta;<sub>1</sub>, (S)-propranolol ber-K<sub>i</sub> = 1,4 nM sedangkan (R)-propranolol ber-K<sub>i</sub> = 140 nM. Hitung rasio eudismik dan &Delta;&Delta;G pada 310 K.<br><em>Jawab:</em> ER = 140 / 1,4 = <strong>100</strong>; &Delta;&Delta;G = 2,58 &times; ln(100) = <strong>11,88 kJ/mol</strong>.<br><em>Latihan:</em> Hitung rasio eudismik atenolol jika K<sub>i,(S)</sub> = 45 nM dan K<sub>i,(R)</sub> = 2.250 nM.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada evolusi farmakofor &beta;-blocker; tata laksana klinis hipertensi dibahas di Kedokteran Klinis.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 7 menuju Subbab 16C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 23; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 6.</p>
</details>

<details>
<summary><h3>C. Evolusi Antagonis H<sub>2</sub> Histamin (Simetidin): Penyetelan pK<sub>a</sub> Gugus Polar Netral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan peran perpanjangan rantai 4-atom dan penggantian guanil menjadi sianoguanidina netral pada farmakofor antagonis H<sub>2</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Pemanjangan rantai histamin menjadi 4 karbon dan penambahan guanil menghasilkan burimamida (antagonis lemah karena bermuatan +1).</li><li>Penyisipan tioeter (-S-) dan metil-4 imidazol pada metiamida menyetel tautomer N<sup>&tau;</sup>-H imidazol yang dikenali H<sub>2</sub>.</li><li>Penggantian tiourea toksik dengan sianoguanidina netral (pK<sub>a</sub> = -0,4) menghasilkan simetidin yang aman dan aktif oral.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Tautomer N<sup>&tau;</sup>-H</strong> = bentuk tautomerik imidazol aktif H<sub>2</sub>; <strong>Sianoguanidina</strong> = -NH-C(=NCN)-NHCH<sub>3</sub>.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Bandingkan fraksi netral pada pH 7,4: f<sub>netral</sub> = 1 / (1 + 10<sup>pK<sub>a</sub> - 7,4</sup>).</li><li>Panjang rantai penghubung optimal antagonis H<sub>2</sub> adalah 4 atom (-CH<sub>2</sub>SCH<sub>2</sub>CH<sub>2</sub>-).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Bandingkan % netral pada pH 7,4 antara guanidina (pK<sub>a</sub> = 13,4) dan sianoguanidina (pK<sub>a</sub> = -0,4), serta kenaikan potensi dari burimamida (K<sub>B</sub> = 7,8 &mu;M) ke simetidin (K<sub>B</sub> = 0,79 &mu;M).<br><em>Jawab:</em> Guanidina: <strong>0,0001%</strong> netral; sianoguanidina: <strong>99,999998%</strong> netral. Potensi naik 7,8 / 0,79 = <strong>9,87 kali</strong>.<br><em>Latihan:</em> Hitung kenaikan potensi jika ranitidin mencapai K<sub>B</sub> = 0,15 &mu;M dibanding simetidin.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada rekayasa bioisoster sianoguanidina H<sub>2</sub>; penghambat pompa proton dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 13 menuju Subbab 16D. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 25; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2.</p>
</details>

<details>
<summary><h3>D. Inhibitor ACE (Kaptopril hingga Enalaprilat): Koordinasi Zn<sup>2+</sup> dan Penambahan Kantong S<sub>1</sub></h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan trias farmakofor kaptopril (tiol ZBG) dengan enalaprilat (karboksilat + fenetil S<sub>1</sub>) serta peran prodrug enalapril.</p>
<h4>Poin bahasan</h4><ul><li>Farmakofor inhibitor ACE: (1) gugus pengikat seng (ZBG: tiol atau karboksilat), (2) karbonil amida (HBA), dan (3) karboksilat pengikat kantong S<sub>2</sub>'.</li><li>Tiol kaptopril memicu ruam kulit dan gangguan pengecapan meski mengikat Zn<sup>2+</sup> sangat kuat.</li><li>Enalaprilat mengganti tiol dengan karboksilat dan menambahkan auxofor fenetil untuk mengisi kantong hidrofobik S<sub>1</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>ZBG</strong> = <em>Zinc-Binding Group</em>; <strong>S<sub>1</sub>/S<sub>1</sub>'/S<sub>2</sub>'</strong> = sub-kantong celah aktif ACE.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Seluruh pusat kiral dipeptidomimetik harus berkonfigurasi (S) mengikuti L-peptida alami.</li><li>Esterifikasi karboksilat ZBG (enalapril) menurunkan muatan dari -2 ke -1 guna menaikkan absorpsi oral.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penggantian tiol kaptopril (IC<sub>50</sub> = 23 nM) dengan karboksilat tanpa pengisi S<sub>1</sub> melemah ke IC<sub>50</sub> = 1.200 nM; penambahan fenetil S<sub>1</sub> (enalaprilat) memulihkan IC<sub>50</sub> menjadi 1,2 nM. Hitung kompensasi energi pada 310 K.<br><em>Jawab:</em> Potensi naik 1.200 / 1,2 = <strong>1.000 kali</strong>; &Delta;&Delta;G = 2,58 &times; ln(1.000) = <strong>17,82 kJ/mol</strong>.<br><em>Latihan:</em> Hitung rasio perbaikan bioavailabilitas oral dari enalaprilat (F = 3%) ke prodrug enalapril (F = 60%).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada farmakofor ACE dan kantong S<sub>1</sub>; fisiologi sistem renin-angiotensin dibahas di Farmakologi.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 4 menuju Subbab 16E. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Case Study 2 &amp; Bab 27; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 17.</p>
</details>

<details>
<summary><h3>E. Farmakofor Statin pada HMG-CoA Reduktase: Kepala Diol-Asam dan Sayap Lipofilik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan farmakofor kepala (3R,5R)-3,5-dihidroksivalerat wajib dari variasi auxofor perancah aromatik pada statin tipe-2.</p>
<h4>Poin bahasan</h4><ul><li>Semua statin berbagi kepala (3R,5R)-3,5-dihidroksikarboksilat yang meniru zat antara tetrahedral HMG-CoA.</li><li>Kepala asam-diol membentuk jejaring ikatan hidrogen dengan Lys691, Glu559, Asp767, dan Ser684 enzim.</li><li>Atorvastatin dan rosuvastatin memakai cincin pirol/pirimidina dengan auxofor fluorofenil dan sulfonamida polar penambah selektivitas hati.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Kepala 3,5-Dihidroksi</strong> = mimetik zat antara HMG-CoA; <strong>Kantong Induksi</strong> = celah hidrofobik baru akibat pergeseran residu.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Konfigurasi mutlak (3R,5R) pada rantai dihidroksi wajib dipertahankan.</li><li>Evaluasi peran auxofor polar (sulfonamida) dalam menaikkan LLE dan selektivitas hepatik.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Simvastatin asam memiliki IC<sub>50</sub> = 11 nM (cLogP = 4,68), sedangkan rosuvastatin memiliki IC<sub>50</sub> = 5,4 nM (cLogP = 1,92). Hitung selisih LLE keduanya.<br><em>Jawab:</em> <strong>Simvastatin:</strong> 7,96 - 4,68 = <strong>3,28</strong>. <strong>Rosuvastatin:</strong> 8,27 - 1,92 = <strong>6,35</strong> (unggul <strong>+3,07 unit LLE</strong>).<br><em>Latihan:</em> Hitung pIC<sub>50</sub> dan LLE atorvastatin bila IC<sub>50</sub> = 8,2 nM dan cLogP = 5,39.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsitektur farmakofor dan LLE statin; biosintesis kolesterol dibahas di Biokimia Metabolisme.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 16 menuju Bab 17. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Case Study 1; Roche et al. (2020) <em>Foye's Med. Chem.</em> Ed. 8 Bab 19.</p>
</details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Modern: Inhibitor Kinase, Protease Virus, dan Ligan Kovalen Terarah</h2></summary>
<p><strong>Catatan:</strong> Mengkaji penerapan farmakofor dan auxofor pada target modern: selektivitas konformasi kinase, protease virus, inhibitor kovalen berwarhead, PROTAC, dan struktur istimewa.</p>
<details>
<summary><h3>A. Inhibitor Kinase Tipe I (Erlotinib) vs Tipe II (Imatinib): Farmakofor Engsel dan Kantong Belakang DFG-Out</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan fitur ikatan hidrogen engsel (<em>hinge</em>) wajib serta auxofor pengisi kantong belakang pada konformasi DFG-in vs DFG-out.</p>
<h4>Poin bahasan</h4><ul><li>Inhibitor kinase kompetitif-ATP berbagi <em>hinge binder</em> (kuinazolina erlotinib atau aminopirimidina imatinib) ke tulang punggung engsel.</li><li>Tipe I (erlotinib) mengikat konformasi DFG-in dengan auxofor etinilanilina ke kantong <em>gatekeeper</em>.</li><li>Tipe II (imatinib) memakai amida untuk mengikat motif DFG-out dan memanjangkan ekor piperazina ke kantong alosterik belakang.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Hinge Binder</strong> = farmakofor engsel lobus N–C kinase; <strong>DFG-out</strong> = konformasi tidak aktif motif Asp-Phe-Gly.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pola engsel standar: minimal 1 HBA ke N-H tulang punggung dan sering 1 HBD ke karbonil engsel.</li><li>Jarak engsel–kantong belakang Tipe II ~9–12 &Aring; melewati residu <em>gatekeeper</em> kecil (Thr).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Imatinib menghambat BCR-ABL (Thr315) dengan IC<sub>50</sub> = 25 nM, tetapi pada mutan T315I melonjak ke &gt; 10.000 nM akibat benturan sterik gerbang. Hitung lipatan resistensi minimal.<br><em>Jawab:</em> Lipatan resistensi &gt; 10.000 / 25 = <strong>&gt; 400 kali lipat</strong>.<br><em>Latihan:</em> Hitung rasio selektivitas jika inhibitor Tipe II mengikat ABL (K<sub>d</sub> = 4 nM) vs SRC (K<sub>d</sub> = 2.400 nM).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada farmakofor engsel dan DFG-out kinase; pensinyalan onkogenesis dibahas di Biologi Kanker.</p>
<h4>Keterkaitan</h4><p>Menuju Subbab 17B. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 21; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 5.</p>
</details>

<details>
<summary><h3>B. Inhibitor Protease Virus (HIV Protease & SARS-CoV-2 M<sup>pro</sup>): Sub-Kantong S<sub>1</sub>–S<sub>4</sub></h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan fitur mimetik keadaan transisi dan pengisian sub-kantong hidrofobik pada protease HIV serta SARS-CoV-2 M<sup>pro</sup>.</p>
<h4>Poin bahasan</h4><ul><li>Inhibitor protease HIV menempatkan hidroksietilamina sebagai mimetik keadaan transisi tetrahedral di antara Asp25/Asp25'.</li><li>Nirmatrelvir (M<sup>pro</sup>) memakai cincin &gamma;-laktam di S<sub>1</sub> sebagai bioisoster glutamina pembentuk tiga ikatan hidrogen.</li><li>Sub-kantong S<sub>2</sub> diisi bisiklo[3.1.0]heksana kaku dan S<sub>4</sub> diisi trifluoroasetamida untuk memangkas ikatan peptida labil.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Mimetik Keadaan Transisi</strong> = gugus non-terhidrolisis peniru intermediat tetrahedral; <strong>S<sub>1</sub>–S<sub>4</sub></strong> = sub-kantong pengenalan substrat.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Cocokkan sub-kantong M<sup>pro</sup>: S<sub>1</sub> (laktam), S<sub>2</sub> (hidrofobik kaku), S<sub>1</sub>' (warhead nitril ke Cys145).</li><li>Tekan N<sub>rot</sub> dan ikatan amida bebas demi bioavailabilitas oral.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Penguncian S<sub>2</sub> dengan cincin bisiklik kaku menurunkan IC<sub>50</sub> M<sup>pro</sup> dari 180 nM ke 19 nM dan menaikkan bioavailabilitas oral dari 8% ke 50%. Hitung rasio perbaikan keduanya.<br><em>Jawab:</em> Potensi naik 180 / 19 = <strong>9,47 kali</strong>; bioavailabilitas naik 50 / 8 = <strong>6,25 kali</strong>.<br><em>Latihan:</em> Hitung &Delta;&Delta;G (kJ/mol pada 310 K) untuk kenaikan potensi 9,47 kali.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada farmakofor sub-kantong protease virus; replikasi genom RNA dibahas di Virologi.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 12D menuju Subbab 17C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 20; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 5–6.</p>
</details>

<details>
<summary><h3>C. Farmakofor Kovalen Terarah (Targeted Covalent Inhibitors): K<sub>i</sub> Reversibel vs Reaktivitas Warhead k<sub>inact</sub></h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung efisiensi inaktivasi kovalen (k<sub>inact</sub> / K<sub>i</sub>) dan menempatkan warhead lunak agar hanya bereaksi dengan Cys target.</p>
<h4>Poin bahasan</h4><ul><li>TCI bekerja dua tahap: (1) pengikatan reversibel non-kovalen (K<sub>i</sub>) dipandu farmakofor, lalu (2) ikatan kovalen (k<sub>inact</sub>) warhead ke Cys non-konservasi.</li><li>Keamanan TCI menuntut reaktivitas intrinsik rendah terhadap glutation (GSH t<sub>1/2</sub> &gt; 60 menit) agar hanya bereaksi saat terarah (&le; 3,5 &Aring;).</li><li>Mutu TCI diukur melalui rasio efisiensi orde kedua k<sub>inact</sub> / K<sub>i</sub>.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>K<sub>i</sub></strong> = disosiasi kompleks non-kovalen (M); <strong>k<sub>inact</sub></strong> = laju inaktivasi maksimum (s<sup>-1</sup>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Mekanisme dua-tahap: E + I &harr; E&middot;I (K<sub>i</sub>) &rarr; E–I (k<sub>inact</sub>).</li><li>Target TCI unggul: k<sub>inact</sub> / K<sub>i</sub> &ge; 10<sup>5</sup> M<sup>-1</sup>s<sup>-1</sup> dengan GSH t<sub>1/2</sub> panjang.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Kandidat A (akrilamida lunak) memiliki K<sub>i</sub> = 8 nM, k<sub>inact</sub> = 0,004 s<sup>-1</sup>, GSH t<sub>1/2</sub> = 180 menit; Kandidat B memiliki K<sub>i</sub> = 400 nM, k<sub>inact</sub> = 0,02 s<sup>-1</sup>, GSH t<sub>1/2</sub> = 4 menit. Hitung k<sub>inact</sub> / K<sub>i</sub>.<br><em>Jawab:</em> <strong>A:</strong> 0,004 / (8 &times; 10<sup>-9</sup>) = <strong>5,0 &times; 10<sup>5</sup> M<sup>-1</sup>s<sup>-1</sup></strong> (unggul). <strong>B:</strong> 0,02 / (4 &times; 10<sup>-7</sup>) = <strong>5,0 &times; 10<sup>4</sup> M<sup>-1</sup>s<sup>-1</sup></strong> (10 kali lebih lemah dan reaktif non-spesifik).<br><em>Latihan:</em> Hitung K<sub>i</sub> maksimal bila k<sub>inact</sub> = 0,003 s<sup>-1</sup> harus mencapai 3,0 &times; 10<sup>5</sup> M<sup>-1</sup>s<sup>-1</sup>.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsitektur farmakofor-warhead dan kinetika k<sub>inact</sub>/K<sub>i</sub>; proteomik aduk kovalen tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 17A–B menuju Subbab 17D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 5; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 7 &amp; 21.</p>
</details>

<details>
<summary><h3>D. PROTAC (Proteolysis Targeting Chimeras): Warhead Target + Linker + Farmakofor E3 Ligase</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang tiga komponen PROTAC dan mengevaluasi kooperativitas (&alpha;) serta <em>hook effect</em> pada pembentukan kompleks terner.</p>
<h4>Poin bahasan</h4><ul><li>PROTAC menggabungkan ligan protein target (POI), penghubung (<em>linker</em>), dan farmakofor perekrut E3 ligase (VHL atau CRBN).</li><li>Panjang dan <em>exit vector</em> linker menentukan stabilitas interaksi protein-protein baru (kooperativitas &alpha; &gt; 1).</li><li>Kelebihan konsentrasi PROTAC membentuk dimer biner terpisah yang menekan kompleks terner aktif (<em>hook effect</em>).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>POI</strong> = <em>Protein of Interest</em>; <strong>&alpha;</strong> = K<sub>d,biner</sub> / K<sub>d,terner</sub>; <strong>DC<sub>50</sub></strong> = konsentrasi degradasi 50% target.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Pasang linker pada <em>exit vector</em> menghadap pelarut agar tidak mengganggu K<sub>d,biner</sub>.</li><li>Nilai &alpha; &gt; 1 menandakan stabilisasi kooperatif terner dan menekan <em>hook effect</em>.</li></ul>
<h4>Contoh &amp; latihan</h4><p>PROTAC dengan K<sub>d,biner</sub> = 60 nM dioptimasi linkernya menjadi K<sub>d,terner</sub> = 15 nM dan DC<sub>50</sub> = 4 nM. Hitung kooperativitas &alpha; dan rasio K<sub>d,biner</sub> / DC<sub>50</sub>.<br><em>Jawab:</em> &alpha; = 60 / 15 = <strong>4,0</strong> (kooperatif positif); rasio katalitik = 60 / 4 = <strong>15 kali lebih poten</strong> dari okupansi biner.<br><em>Latihan:</em> Hitung &alpha; jika benturan linker menaikkan K<sub>d,terner</sub> ke 240 nM.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada arsitektur PROTAC dan kooperativitas; jalur ubikuitin-proteasom dibahas di Biologi Sel.</p>
<h4>Keterkaitan</h4><p>Mengembangkan Bab 15 menuju Subbab 17E. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13 &amp; 21; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 19.</p>
</details>

<details>
<summary><h3>E. Privileged Structures (Struktur Istimewa) sebagai Perancah Multi-Farmakofor</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memanfaatkan perancah istimewa (seperti benzodiazepin dan bifenil) dengan menukar gugus auxofor guna mengarahkan satu inti ke target berlainan.</p>
<h4>Poin bahasan</h4><ul><li><em>Privileged structure</em> adalah kerangka tunggal pembawa ligan afinitas tinggi bagi berbagai kelas reseptor melalui variasi substituen.</li><li>1,4-benzodiazepin dapat diarahkan ke GABA<sub>A</sub>, CCK-A, atau bromodomain BET hanya dengan mengganti dekorasi auxofor.</li><li>Kekakuan tulang punggungnya meniru motif pengenalan protein umum dengan sifat farmakokinetika teruji.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Privileged Structure</strong> = kerangka inti kaku serbaguna pembawa vektor 3D; <strong>Vector Decoration</strong> = variasi auxofor terarah.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Gunakan perancah istimewa sebagai jangkar bentuk dan substituen perifer sebagai penyetel fitur HBD/HBA/hidrofobik spesifik target.</li><li>Audit selektivitas lintas-target guna membedakan struktur istimewa sejati dari senyawa PAINS.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Perancah 1,4-benzodiazepin didekorasi menjadi Analog 1 (GABA<sub>A</sub> K<sub>i</sub> = 8 nM, CCK-A &gt; 10.000 nM) dan Analog 2 (CCK-A K<sub>i</sub> = 0,1 nM, GABA<sub>A</sub> &gt; 10.000 nM). Hitung margin selektivitas minimal keduanya.<br><em>Jawab:</em> Analog 1: &gt; 10.000 / 8 = <strong>&gt; 1.250 kali</strong> ke GABA<sub>A</sub>; Analog 2: &gt; 10.000 / 0,1 = <strong>&gt; 100.000 kali</strong> ke CCK-A.<br><em>Latihan:</em> Bedakan secara konseptual antara <em>privileged structure</em> dan senyawa PAINS.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada perancah istimewa dalam desain farmakofor; skrining pustaka kombinatorial dibahas di Kimia Kombinatorial.</p>
<h4>Keterkaitan</h4><p>Menutup Bab 17 menuju Bab 18. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 1; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 &amp; 20.</p>
</details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Alur Kerja Desain Obat Rasional, Kecerdasan Buatan, dan Verifikasi Kuantitatif</h2></summary>
<p><strong>Catatan:</strong> Menyatukan alur kerja pemodelan farmakofor dan optimasi auxofor modern: integrasi hibrida LBPM-SBPM, model generatif 3D, penalaan makrosiklik, hingga pembuktian eksperimental dan jembatan ke Buku 29–32.</p>
<details>
<summary><h3>A. Alur Kerja Hibrida LBPM + SBPM: Dari Hipotesis Awal hingga Penapisan Berjenjang</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang corong penyaringan virtual multi-tahap (LBPM + SBPM) dan menghitung tingkat pengayaan kumulatif hingga kandidat sintesis.</p>
<h4>Poin bahasan</h4><ul><li>LBPM membentuk hipotesis awal dari ligan aktif, lalu struktur kristal menyempurnakannya via SBPM dan <em>exclusion spheres</em>.</li><li>Corong bertahap memfilter: (1) sifat fisikokimia/PAINS, (2) farmakofor 3D cepat, (3) <em>re-scoring</em> bentuk/struktur, dan (4) uji biologis.</li><li>Pencarian farmakofor memproses ~10<sup>6</sup> molekul sebelum perhitungan energi mahal dijalankan pada 10<sup>3</sup> teratas.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Cascaded Virtual Screening</strong> = penyaringan bertingkat; <strong>Hit Rate</strong> = (N<sub>aktif</sub> / N<sub>diuji</sub>) &times; 100%.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung penyusutan bertahap: N<sub>akhir</sub> = N<sub>awal</sub> &times; f<sub>1</sub> &times; f<sub>2</sub>.</li><li>Bandingkan <em>hit rate</em> corong hibrida terhadap skrining acak (~0,1–0,5%).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pustaka 2.000.000 senyawa melewati Tahap 1 (lolos 60%) dan Tahap 2 farmakofor hibrida (lolos 1,5% dari Tahap 1); dari 150 senyawa terpilih yang diuji ditemukan 18 hit aktif. Hitung jumlah lolos Tahap 2, <em>hit rate</em>, dan pengayaan terhadap acak (0,2%).<br><em>Jawab:</em> Lolos Tahap 2 = 2.000.000 &times; 0,60 &times; 0,015 = <strong>18.000 senyawa</strong>. <em>Hit rate</em> = 18 / 150 = <strong>12,0%</strong> (pengayaan <strong>60 kali lipat</strong>).<br><em>Latihan:</em> Hitung jumlah lolos Tahap 2 dan <em>hit rate</em> jika Tahap 2 meloloskan 0,8% dan 14 dari 100 senyawa diuji aktif.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada alur penyaringan farmakofor hibrida; fungsi skor mekanika molekuler <em>docking</em> dibahas di Buku 30.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5–6 dan 11 menuju Subbab 18B. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 2 &amp; 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>B. Model Generatif 3D Terkondisi-Farmakofor (Equivariant Diffusion & Graph Models)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengevaluasi molekul hasil generasi AI 3D terkondisi-farmakofor berdasarkan validitas kimia, RMSD fitur, QED, dan skor kelayakan sintesis (SA Score).</p>
<h4>Poin bahasan</h4><ul><li>Model difusi 3D atau graf ekuivarian menerima koordinat fitur farmakofor dan peta eksklusi reseptor sebagai syarat batas generasi.</li><li>Atom dan ikatan disusun langsung di sekitar fitur terkunci agar kandidat memenuhi geometri 3D target.</li><li>Setiap struktur wajib diaudit terhadap validitas kimia, QED (&ge; 0,5), SA Score (&le; 4,5), dan RMSD fitur (&le; 0,8 &Aring;).</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>SA Score</strong> = indeks kemudahan sintesis (1 mudah–10 sulit); <strong>QED</strong> = skor kemiripan obat (0–1).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Tolak kandidat dengan RMSD fitur &gt; 0,8 &Aring;, SA Score &gt; 4,5, atau cincin bertegangan tak stabil.</li><li>Hitung rasio lolos: % Layak = (N<sub>lolos</sub> / N<sub>valid</sub>) &times; 100%.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Dari 1.000 struktur generasi AI: 940 valid kimia, 620 memenuhi RMSD &le; 0,8 &Aring;, 310 ber-QED &ge; 0,55, dan 186 memiliki SA Score &le; 4,2. Hitung % layak sintesis terhadap total generasi dan terhadap struktur valid.<br><em>Jawab:</em> Terhadap total = 186 / 1.000 = <strong>18,6%</strong>; terhadap valid = 186 / 940 = <strong>19,79%</strong>.<br><em>Latihan:</em> Berapa kandidat akhir jika filter anti-target hERG meloloskan 65% dari 186 struktur tersebut?</p>
<h4>Batas Cakupan</h4><p>Terbatas pada kriteria audit farmakofor keluaran AI; arsitektur pelatihan jaringan difusi dibahas di Kecerdasan Buatan.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 18A menuju Subbab 18C. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 17; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 21.</p>
</details>

<details>
<summary><h3>C. Analisis Sensitivitas Fitur, Penguncian Konformasi, dan Farmakofor Makrosiklik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung penghematan penalti entropi konformasi melalui penguncian cincin dan memetakan fitur farmakofor pada makrosiklus.</p>
<h4>Poin bahasan</h4><ul><li>Ligan fleksibel membayar penalti entropi (-T&Delta;S<sub>conf</sub>) saat membekukan konformasi acak menjadi konformasi bioaktif.</li><li>Makrosiklisasi (&ge; 12 atom cincin) mengunci orientasi vektor farmakofor di larutan sebelum menyentuh target.</li><li>Makrosiklus mampu menjembatani permukaan datar interaksi protein-protein (PPI) sambil menyembunyikan HBD lewat IMHB.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Makrosiklus</strong> = cincin &ge; 12 atom; <strong>&Delta;G<sub>penguncian</sub></strong> = penghematan energi bebas (~2–4 kJ/mol per ikatan terkunci).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Estimasi kenaikan afinitas: &Delta;&Delta;G &asymp; -RT ln(f<sub>bioaktif,baru</sub> / f<sub>bioaktif,lama</sub>).</li><li>Jaga permeabilitas makrosiklus (MW 500–900 Da) via IMHB dan cLogP 2–4.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Ligan linier hanya memiliki 2% populasi konformasi bioaktif (K<sub>d</sub> = 360 nM). Makrosiklisasi menaikkan populasi bioaktif menjadi 60% dengan kontak interaksi sama. Hitung perkiraan K<sub>d</sub> baru dan penghematan energi pada 310 K (RT = 2,58 kJ/mol).<br><em>Jawab:</em> Rasio populasi = 0,60 / 0,02 = <strong>30 kali</strong> (&Delta;&Delta;G = 2,58 &times; ln(30) = <strong>8,77 kJ/mol</strong>), sehingga K<sub>d,baru</sub> &asymp; 360 / 30 = <strong>12 nM</strong>.<br><em>Latihan:</em> Hitung faktor perbaikan K<sub>d</sub> jika populasi bioaktif naik dari 5% menjadi 80%.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada termodinamika penguncian konformasi dan makrosiklus; sintesis RCM tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Subbab 18B menuju Subbab 18D. Rujukan: Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 2–3; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 13.</p>
</details>

<details>
<summary><h3>D. Pembuktian Eksperimental Titik Farmakofor via Mutasi Situs-Terarah (Site-Directed Mutagenesis)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan uji mutasi residu tunggal dan siklus mutan ganda untuk memvalidasi pasangan fitur ligan–residu protein.</p>
<h4>Poin bahasan</h4><ul><li>Hipotesis farmakofor dibuktikan dengan memutasi residu pasangan di protein (mis. Asp/Tyr menjadi Ala/Phe).</li><li>Penghilangan gugus fitur pada ligan (L &rarr; L') dan mutasi residu pasangan pada protein (WT &rarr; Mut) memicu penurunan afinitas sepadan.</li><li>Siklus mutan ganda mengukur energi kopling (&Delta;&Delta;G<sub>int</sub>) untuk membuktikan kontak langsung.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>&Delta;&Delta;G<sub>int</sub></strong> = (&Delta;G<sub>WT,L</sub> - &Delta;G<sub>Mut,L</sub>) - (&Delta;G<sub>WT,L'</sub> - &Delta;G<sub>Mut,L'</sub>).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Hitung efek mutasi: &Delta;&Delta;G = RT ln(K<sub>d,Mut</sub> / K<sub>d,WT</sub>) dengan RT = 2,58 kJ/mol (310 K).</li><li>Nilai |&Delta;&Delta;G<sub>int</sub>| &ge; 4,0 kJ/mol membuktikan interaksi langsung antara titik farmakofor dan residu.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Pada 310 K, ligan L memiliki K<sub>d</sub> = 2 nM (WT) dan 200 nM (mutan Tyr308Phe); ligan L' (tanpa C=O) memiliki K<sub>d</sub> = 150 nM (WT) dan 300 nM (mutan). Hitung &Delta;&Delta;G<sub>int</sub>.<br><em>Jawab:</em> Efek pada L = 2,58 &times; ln(100) = <strong>11,88 kJ/mol</strong>; efek pada L' = 2,58 &times; ln(2) = <strong>1,79 kJ/mol</strong>. |&Delta;&Delta;G<sub>int</sub>| = 11,88 - 1,79 = <strong>10,09 kJ/mol</strong> (&ge; 4,0 kJ/mol, interaksi langsung terbukti).<br><em>Latihan:</em> Simpulkan maknanya bila efek mutasi pada L dan L' sama-sama 6,0 kJ/mol (&Delta;&Delta;G<sub>int</sub> = 0).</p>
<h4>Batas Cakupan</h4><p>Terbatas pada interpretasi termodinamika mutasi sebagai validasi farmakofor; teknik kloning dibahas di Bioteknologi.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 11 menuju Subbab 18E. Rujukan: Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 22; Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 8 &amp; 13.</p>
</details>

<details>
<summary><h3>E. Protokol Audit Kualitas Model Farmakofor dan Daftar Periksa Kelayakan Kandidat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan daftar periksa kuantitatif multi-parameter (validasi statistik, energi konformer, LLE, anti-target) untuk keputusan lanjut/henti.</p>
<h4>Poin bahasan</h4><ul><li>Audit statistik menuntut ROC-AUC &ge; 0,80 dan GH-score &ge; 0,70 pada set validasi eksternal.</li><li>Audit fisika memverifikasi energi regangan konformasi bioaktif &Delta;E<sub>strain</sub> &le; 12–20 kJ/mol.</li><li>Audit kandidat mensyaratkan LLE &ge; 4,0, SI<sub>hERG</sub> &ge; 30, CYP IC<sub>50</sub> &gt; 10 &mu;M, serta rasio P-gp sesuai target.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Kriteria Go/No-Go</strong> = ambang keputusan gabungan kualitas model farmakofor dan profil keamanan kandidat.</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Model layak hanya jika ROC-AUC &ge; 0,80, GH &ge; 0,70, dan &Delta;E<sub>strain</sub> &le; 20 kJ/mol terpenuhi bersamaan.</li><li>Kandidat wajib lolos uji potensi primer dan seluruh filter anti-target sekaligus.</li></ul>
<h4>Contoh &amp; latihan</h4><p>Model X (AUC = 0,86, GH = 0,76, &Delta;E<sub>strain</sub> = 14 kJ/mol; LLE = 4,6, SI<sub>hERG</sub> = 45, CYP IC<sub>50</sub> = 18 &mu;M) vs Model Y (AUC = 0,91, GH = 0,81, &Delta;E<sub>strain</sub> = 34 kJ/mol; LLE = 2,1, SI<sub>hERG</sub> = 12). Tentukan mana yang lolos.<br><em>Jawab:</em> <strong>Model X lolos seluruh ambang</strong>. <strong>Model Y gagal</strong> karena regangan 34 kJ/mol (&gt; 20 kJ/mol), LLE rendah (2,1), dan risiko hERG (SI = 12).<br><em>Latihan:</em> Tentukan keputusan bila Model X ber-&Delta;E<sub>strain</sub> = 14 kJ/mol namun GH = 0,52.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada audit model farmakofor dan kesiapan kandidat; manajemen uji klinis fase I–III tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menyatukan Bab 11, 13, dan 14 menuju Subbab 18F. Rujukan: Langer &amp; Hoffmann (2006) <em>Pharmacophores</em> Bab 15; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 15 &amp; 21.</p>
</details>

<details>
<summary><h3>F. Sintesis Konseptual Buku 28 dan Jembatan Menuju Buku 29–32</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memetakan transisi logis dari peta farmakofor 3D Buku 28 menuju SAR (Buku 29), QSAR (Buku 30), sintesis (Buku 31), dan metabolisme (Buku 32).</p>
<h4>Poin bahasan</h4><ul><li>Buku 28 memadukan <strong>farmakofor</strong> (pengenalan 3D wajib) dan <strong>auxofor</strong> (modulator potensi, selektivitas, ADME).</li><li>Eksplorasi sistematis variasi substituen di tiap posisi diteruskan dalam <em>SAR: Struktur-Aktivitas Relationship</em> (Buku 29).</li><li>Pemodelan matematis deskriptor &sigma;/&pi;/log P dan <em>docking</em> dibahas di Buku 30, sintesis obat klasik di Buku 31, serta biotransformasi Fase I/II di Buku 32.</li></ul>
<h4>Definisi &amp; notasi</h4><p><strong>Peta Rumpun</strong> = Buku 28 (Farmakofor &amp; Auxofor) &rarr; Buku 29 (SAR) &rarr; Buku 30 (QSAR) &rarr; Buku 31 (Sintesis) &rarr; Buku 32 (Metabolisme).</p>
<h4>Rumus &amp; prosedur</h4><ul><li>Alur metrik: pemenuhan fitur 3D (Buku 28) &rarr; gradien analog seri (Buku 29) &rarr; persamaan log(1/IC<sub>50</sub>) (Buku 30).</li><li>Pastikan gugus fungsional kandidat stabil sebelum tahap sintesis (Buku 31) dan uji metabolisme (Buku 32).</li></ul>
<h4>Contoh &amp; latihan</h4><p>Hit hasil Buku 28 ber-IC<sub>50</sub> = 120 nM (LLE = 4,1). Setelah eksplorasi 24 analog (Buku 29) dan korelasi QSAR (Buku 30) memprediksi peningkatan potensi 30 kali lipat, hitung target IC<sub>50</sub>.<br><em>Jawab:</em> Target IC<sub>50</sub> = 120 / 30 = <strong>4,0 nM</strong>.<br><em>Latihan:</em> Tentukan buku mana (28–32) yang paling tepat untuk mengevaluasi (a) metabolit glukuronida dan (b) persamaan Hansch QSAR.</p>
<h4>Batas Cakupan</h4><p>Menjadi penutup konseptual Buku 28; rincian lanjutan merupakan domain Buku 29–32.</p>
<h4>Keterkaitan</h4><p>Mengakhiri Bab 1–18 Buku 28. Rujukan: Patrick (2023) <em>Intro. Med. Chem.</em> Ed. 7 Bab 11–18; Silverman &amp; Holladay (2014) <em>Org. Chem. Drug Design</em> Ed. 3 Bab 1–2; Wermuth et al. (2015) <em>Practice of Med. Chem.</em> Ed. 4 Bab 14–15.</p>
</details>

</details>
