<h1>Korosi Antarbutir dan Stress Corrosion Cracking</h1>

<h2>Daftar Bab Buku 17</h2>

<p><strong>Batas Cakupan:</strong> Sensitasi baja tahan karat austenitik (450–850 °C), presipitasi karbida Cr<sub>23</sub>C<sub>6</sub>, <em>weld decay</em>, <em>knife-line attack</em>, dan sensitasi suhu rendah (LTS); korosi antarbutir (IGC) dan pencegahannya (<em>grade L</em>, stabilisasi Ti/Nb, <em>solution annealing</em>, <em>stabilizing anneal</em>); pengujian IGC (ASTM A262 Practice A/C/E dan DL-EPR); <em>stress corrosion cracking</em> (SCC): segitiga tiga syarat (tegangan tarik, lingkungan spesifik, material rentan), morfologi transgranular vs intergranular, dan mekanika retak <em>K</em><sub>ISCC</sub>; studi kasus klasik (baja tahan karat–klorida &amp; CUI-SCC, kuningan–amonia/<em>season cracking</em>, baja karbon–kaustik, <em>high-pH</em>, dan <em>near-neutral pH</em>); pengujian SCC (ASTM G30, G36, G37, G123, G129 SSRT, G186); serta pengantar <em>hydrogen embrittlement</em> (HE), <em>sulfide stress cracking</em> (SSC), HIC, dan NACE MR0175/ISO 15156. TIDAK membahas retak dingin / <em>hydrogen embrittlement</em> khusus pengelasan pada HAZ (milik Buku 32 Material dan Metalurgi), teknik pengelasan praktik (milik cabang Teknik Produksi dan Manufaktur), korosi seragam/pitting/celah/galvanik (Buku 16), maupun korosi temperatur tinggi (Buku 18).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> ASTM A262-15 (<em>Standard Practices for Detecting Susceptibility to Intergranular Attack in Austenitic Stainless Steels</em>); ASTM G36-94(2018) (<em>Boiling Magnesium Chloride Solution</em>); ASTM G30-22 (<em>U-Bend Specimens</em>); ASTM G37 (<em>Mattsson's Solution pH 7.2</em>); ASTM G129 (<em>Slow Strain Rate Testing</em>); ASTM G186-05(2021) (<em>Leak Detector Fluids on Brass</em>); NACE MR0175 / ISO 15156 (<em>Materials for Use in H<sub>2</sub>S-Containing Environments</em>); Fontana, M. G. (1986), <em>Corrosion Engineering</em> (ed. ke-3); Jones, D. A. (1996), <em>Principles and Prevention of Corrosion</em> (ed. ke-2); Revie, R. W., &amp; Uhlig, H. H. (2008), <em>Corrosion and Corrosion Control</em> (ed. ke-4); U.S. NRC (1983), <em>An Overview of Low Temperature Sensitization</em>; MDPI Metals (2024), <em>Intergranular Corrosion Analysis Using DL-EPR</em>.</p>

<details>
<summary><h2>Bab 1: Peta Korosi Antarbutir, SCC, dan Batas Cakupan Buku 17</h2></summary>

<p><strong>Catatan:</strong> Bab ini memposisikan korosi antarbutir (IGC), stress corrosion cracking (SCC), dan pengantar hydrogen embrittlement (HE) sebagai mode kerusakan lokal berbahaya tanpa kehilangan massa besar, serta menegaskan batas cakupan Buku 17 terhadap Buku 15, 16, 18, 19, dan Buku 32.</p>

  <details>
  <summary><h3>A. Mengapa retak korosi jauh lebih berbahaya dari korosi seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mengapa retak korosi jauh lebih berbahaya dari korosi seragam dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kegagalan getas mendadak akibat retak lokal dari penipisan dinding terprediksi pada korosi seragam.</p>
  <h4>Poin bahasan</h4><p>Kehilangan massa total sangat kecil ($<1\%$ berat) tetapi laju perambatan retak tajam bisa mencapai milimeter per minggu; kesulitan deteksi dengan pengukuran tebal ultrasonik biasa; konsekuensi bencana pada bejana tekan dan pipa gas.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju korosi seragam ($CR$, mm/tahun); laju pertumbuhan retak ($da/dt$, m/s atau mm/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu kegagalan pipa bertekanan setebal $10\,\text{mm}$ akibat korosi seragam ($0{,}2\,\text{mm/tahun}$) versus retak SCC yang tumbuh $0{,}01\,\text{mm/jam}$ ($87{,}6\,\text{mm/tahun}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada korosi seragam $0{,}2\,\text{mm/tahun}$, batas pensiun $5\,\text{mm}$ baru tercapai dalam $25\,\text{tahun}$. Sebaliknya, retak SCC dengan laju $10^{-8}\,\text{m/s}$ ($0{,}036\,\text{mm/jam}$) menembus dinding $10\,\text{mm}$ hanya dalam $278\,\text{jam}$ ($\sim 11{,}6\,\text{hari}$)! Latihan: hitung waktu tembus dinding $6\,\text{mm}$ bila laju retak $da/dt = 5 \times 10^{-9}\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang perhitungan korosi seragam, pitting, celah, dan galvanik (milik Buku 15 dan 16). Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembuka yang membedakan Buku 17 dari jenis korosi lokal non-retak pada Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pemeriksaan ketebalan dinding ultrasonik rutin saja untuk mendeteksi risiko retak SCC.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan konseptual IGC, SCC, dan hydrogen embrittlement</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbandingan konseptual igc, scc, dan hydrogen embrittlement dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan persamaan dan perbedaan pemicu utama dari ketiga mekanisme kerusakan yang dibahas di Buku 17.</p>
  <h4>Poin bahasan</h4><p>IGC (serangan selektif sepanjang batas butir akibat ketidaksetimbangan kimia lokal tanpa wajib adanya tegangan tarik); SCC (retak akibat aksi serentak tegangan tarik, lingkungan spesifik, dan material rentan); HE (penggetasan akibat difusi atom hidrogen ke kisi logam).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga sumbu pemicu: (1) struktur mikro batas butir, (2) tegangan tarik ($\sigma$), (3) spesi kimia/hidrogen lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel klasifikasi gejala awal untuk menentukan apakah suatu retakan termasuk IGC murni, SCC anodik, atau HE katodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tangki asam nitrat dari baja tahan karat AISI 304 yang terkorosi tepat di sebelah jalur las tanpa beban tarik tinggi adalah gejala khas IGC (<em>weld decay</em>); sedangkan pipa 304 di udara pantai panas $70^\circ\text{C}$ di bawah isolasi basah yang pecah bercabang adalah klorida SCC. Latihan: sebutkan mengapa SCC tidak dapat terjadi bila tegangan tarik dihilangkan total.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan tingkat sistem; mekanisme rinci masing-masing dibahas pada Bab 3, Bab 7, dan Bab 14. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1A sebagai peta navigasi seluruh 18 bab Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan setiap retakan pada komponen logam korosif sebagai SCC tanpa memeriksa apakah retakan murni akibat beban lelah atau penggetasan hidrogen.</p>
  </details>
  <details>
  <summary><h3>C. Kaitan metalurgi fisik terhadap korosi lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kaitan metalurgi fisik terhadap korosi lokal dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana proses pemanasan, pembentukan dingin, dan pengelasan mengubah kerentanan korosi paduan logam.</p>
  <h4>Poin bahasan</h4><p>Peran batas butir sebagai jalur difusi cepat dan tempat pengendapan fasa sekunder; efek tegangan sisa tarik dari pembentukan dingin (<em>cold work</em>) dan pengelasan; peran lapisan oksida pasif Cr$_2$O$_3$.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi bebas batas butir ($\gamma_{\text{gb}}$); kadar kromium minimum pasivasi baja tahan karat ($\sim 10{,}5\text{–}12\%$ berat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi riwayat termal dan mekanis komponen sejak pabrikasi hingga operasi untuk menemukan lokasi paling rentan (zona terpengaruh panas/HAZ atau lengkungan dingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Daerah yang mengalami pemanasan $650^\circ\text{C}$ selama beberapa menit saat perakitan mengalami presipitasi karbida di batas butir yang menurunkan kadar Cr lokal dari $18\%$ ke di bawah $12\%$, sehingga sifat tahan karat lenyap tepat di tepi butir. Latihan: sebutkan dua proses manufaktur utama yang menimbulkan tegangan sisa tarik pada bejana tekan.</p>
  <h4>Batas Cakupan</h4><p>Diagram fasa keseimbangan besi-karbon lengkap berada di rumpun Metalurgi Fisik. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar struktur mikro batas butir untuk Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sertifikat komposisi kimia bahan baku sudah cukup menjamin komponen jadi tetap bebas korosi setelah proses fabrikasi.</p>
  </details>
  <details>
  <summary><h3>D. Peran lapisan pasif dan kerusakan film lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran lapisan pasif dan kerusakan film lokal dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa paduan pasif (seperti baja tahan karat dan kuningan) justru sering rentan terhadap SCC dibanding baja karbon biasa pada lingkungan tertentu.</p>
  <h4>Poin bahasan</h4><p>Mekanisme <em>film rupture</em>: lapisan pasif tipis (beberapa nanometer) melindungi logam utuh, tetapi retak lokal akibat regangan tarik membuka logam telanjang yang langsung menjadi anoda kecil bereaksi sangat cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio luas anoda terhadap katoda ($A_a / A_c \ll 1$); rapat arus disolusi ujung retak ($i_{\text{tip}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kestabilan lapisan pasif pada lingkungan kerja: semakin mudah lapisan pasif robek secara lokal dan semakin lambat ia pulih (<em>repassivation</em>), semakin besar risiko SCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat 304 di air berklorida panas, ion $\text{Cl}^-$ menghambat perbaikan lapisan pasif $\text{Cr}_2\text{O}_3$ di ujung retakan tajam sehingga pelarutan logam terkonsentrasi tajam pada lebar mikroskopis sementara permukaan luar tetap mengilap. Latihan: mengapa paduan yang sama sekali tidak membentuk lapisan pasif jarang mengalami retak cabang tajam seperti SCC klasik?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan umum mekanisme pasivasi baja tahan karat diperdalam pada Buku 19. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1C ke segitiga syarat SCC di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja tahan karat 304 pasti lebih tahan daripada baja karbon dalam semua kondisi air panas berklorida.</p>
  </details>
  <details>
  <summary><h3>E. Dampak ekonomi dan keselamatan kegagalan retak korosi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada dampak ekonomi dan keselamatan kegagalan retak korosi dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa industri migas, petrokimia, pembangkit listrik, dan maritim menaruh prioritas tinggi pada pencegahan IGC dan SCC.</p>
  <h4>Poin bahasan</h4><p>Kegagalan tanpa tanda peringatan awal (<em>sudden catastrophic failure</em>); risiko kebocoran fluida mudah terbakar/beracun (H$_2$S, amonia, steam bertekanan); biaya penghentian pabrik tidak terencana (<em>unplanned shutdown</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks risiko $= \text{Probabilitas Kegagalan (PoF)} \times \text{Konsekuensi (CoF)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan komponen kritis (tekanan tinggi, suhu $>60^\circ\text{C}$, fluida klorida/H$_2$S/kaustik) ke dalam kategori inspeksi prioritas tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu bahaya industri terbesar adalah <em>Corrosion Under Insulation</em> (CUI) yang memicu retak SCC klorida pada pipa baja tahan karat terbungkus isolasi basah di kilang pesisir—retakan tersembunyi di bawah pelindung aluminium hingga tiba-tiba pecah. Latihan: sebutkan dua faktor iklim tropis pesisir Indonesia yang mempercepat risiko CUI-SCC.</p>
  <h4>Batas Cakupan</h4><p>Metodologi manajemen risiko RBI (API 580/581) secara penuh berada di luar lingkup buku ini. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Mengantar urgensi praktis bagi seluruh studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menunda inspeksi pipa berisolasi hanya karena lapisan jaket aluminium luar masih tampak rapi dan kering.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan Buku 17 terhadap buku tetangga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas cakupan buku 17 terhadap buku tetangga dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan garis batas isi Buku 17 agar tidak tumpang tindih dengan rumpun Metalurgi Fisik maupun Teknik Produksi dan Manufaktur.</p>
  <h4>Poin bahasan</h4><p>Mencakup: sensitasi $450\text{–}850^\circ\text{C}$, <em>weld decay</em>, IGC &amp; pencegahannya, segitiga SCC, contoh klasik (SS-klorida, kuningan-amonia, baja karbon-kaustik), dan pengantar HE/SSC; TIDAK mencakup: retak dingin (<em>hydrogen-induced cracking</em>) khusus HAZ pengelasan (milik Buku 32 Material dan Metalurgi), teknik pengelasan praktik (cabang Teknik Produksi dan Manufaktur), korosi seragam/pitting/galvanik (Buku 16), korosi suhu tinggi (Buku 18), serta kajian menyeluruh metalurgi baja tahan karat (Buku 19).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks batas cakupan 6 buku terkait (Buku 15, 16, 17, 18, 19, dan 32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan uji batas sebelum menulis bab: apakah fokus pada korosi batas butir atau retak akibat interaksi lingkungan-tegangan di luar prosedur praktik pengelasan?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kerusakan dekat lasan baja tahan karat: fenomena sensitasi termal $450\text{–}850^\circ\text{C}$ dan <em>weld decay</em> dibahas di Buku 17, sedangkan parameter arus las, elektroda, dan retak dingin HAZ baja karbon lasan dirujuk ke Buku 32 dan cabang Manufaktur. Latihan: tentukan buku rujukan untuk analisis oksidasi baja pada tungku $900^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pedoman batas isi seluruh 18 bab Buku 17. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar masuk ke struktur batas butir pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panduan langkah demi langkah pengelasan SMAW/GTAW atau pemodelan difusi hidrogen lasan baja berkekuatan tinggi ke dalam Buku 17.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Struktur Butir, Batas Butir, dan Kerentanan Elektrokimia Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas mengapa batas butir (grain boundary) memiliki energi lebih tinggi dan komposisi kimia berbeda dibandingkan bagian dalam butir, sehingga menjadi jalur utama serangan korosi antarbutir maupun retak intergranular.</p>

  <details>
  <summary><h3>A. Ketidakaturan atom dan energi bebas batas butir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ketidakaturan atom dan energi bebas batas butir dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik mengapa atom di sepanjang batas butir lebih reaktif secara termodinamika dibanding atom di dalam kisi kristal.</p>
  <h4>Poin bahasan</h4><p>Ketidakcocokan orientasi kristal antarbutir tetangga; kerapatan cacat dislokasi dan kekosongan (<em>vacancies</em>) tinggi; energi bebas Gibbs batas butir lebih tinggi sehingga bertindak sedikit lebih anodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi batas butir sudut tinggi (<em>high-angle grain boundary</em>, $\gamma_{\text{gb}} \approx 0{,}5\text{–}1{,}0\,\text{J/m}^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perbandingan kerentanan antara batas butir sudut rendah ($<15^\circ$, relatif tahan) terhadap batas butir sudut tinggi ($>15^\circ$, energi tinggi dan rentan presipitasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kondisi logam murni ter-<em>anneal</em> sempurna tanpa presipitasi fasa kedua, beda potensial antara batas butir dan interior butir sangat kecil sehingga serangan biasanya tetap hampir seragam; masalah besar baru muncul saat batas butir diperkaya kotoran atau dimiskinkan unsur pasif. Latihan: sebutkan satu alasan mengapa batas butir menjadi lokasi favorit pembentukan inti endapan karbida.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori kristalografi kisi Bravais tingkat lanjut. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1C ke peran segregasi dan presipitasi pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap batas butir selalu rusak cepat bahkan pada logam murni bebas kotoran dan bebas pemanasan sensitasi.</p>
  </details>
  <details>
  <summary><h3>B. Difusi cepat dan segregasi unsur pengotor di batas butir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada difusi cepat dan segregasi unsur pengotor di batas butir dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa unsur terlarut seperti karbon, fosfor, sulfur, dan bismut cenderung mengumpul di batas butir.</p>
  <h4>Poin bahasan</h4><p>Perbandingan laju difusi batas butir ($D_{\text{gb}}$) yang bisa ratusan hingga ribuan kali lebih cepat dari difusi kisi curah ($D_{\text{bulk}}$) pada suhu menengah; efek segregasi unsur pengotor terhadap kerentanan korosi dan kerapuhan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio difusi: $D_{\text{gb}} / D_{\text{bulk}} \gg 1$ (energi aktivasi difusi batas butir sekitar setengah dari energi aktivasi difusi kisi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan prinsip difusi cepat untuk memprediksi mengapa unsur kecil (karbon, hidrogen) dapat segera berkumpul di batas butir hanya dalam hitungan menit saat pemanasan $600\text{–}700^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baja tahan karat austenitik di suhu $650^\circ\text{C}$, karbon berdifusi sangat cepat menuju batas butir, sedangkan atom kromium yang jauh lebih besar berdifusi sangat lambat—ketidakseimbangan laju difusi inilah yang memicu zona miskin kromium tepat di samping karbida batas butir. Latihan: jelaskan mengapa perbandingan laju difusi C terhadap Cr menjadi inti mekanisme sensitasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan difusi Fick orde dua secara penuh. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2A menuju konsep pasangan galvanik mikro di Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua unsur paduan di dalam baja berdifusi menuju batas butir dengan kecepatan yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Sel elektrokimia mikro: daerah terdeplesi sebagai anoda kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sel elektrokimia mikro: daerah terdeplesi sebagai anoda kecil dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pembentukan sel galvanik skala mikrometer antara zona batas butir yang miskin unsur pasif dan badan butir yang mulia.</p>
  <h4>Poin bahasan</h4><p>Rasio luas katoda (badan butir utuh) terhadap anoda (pita tipis di batas butir) bisa mencapai $>100:1$; rapat arus pelarutan anodik lokal meningkat drastis sehingga logam cepat terkikis membentuk parit (<em>ditch</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip hukum Faraday lokal dan efek rasio luas: $i_a = I_{\text{corr}} / A_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung secara kualitatif percepatan laju korosi ketika total arus katodik di badan butir terfokus hanya pada celah batas butir selebar ratusan nanometer.</p>
  <h4>Contoh &amp; latihan</h4><p>Apabila pita batas butir miskin kromium ($<12\%$ Cr) hanya selebar $0{,}1\,\mu\text{m}$ sedangkan ukuran butir logam $50\,\mu\text{m}$, hampir seluruh permukaan butir menjadi katoda raksasa yang memompa pelarutan cepat ke dalam alur sempit tersebut. Latihan: sebutkan dampak pengecilan ukuran butir (memperbanyak luas batas butir) terhadap laju deplesi lokal.</p>
  <h4>Batas Cakupan</h4><p>Formulasi kurva polarisasi potensiodinamik lengkap dibahas pada Buku 15. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2B menuju peran fasa sekunder di Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengurangan jumlah karbon $0{,}01\%$ tidak signifikan secara elektrokimia pada batas butir.</p>
  </details>
  <details>
  <summary><h3>D. Jenis endapan fasa sekunder pada berbagai paduan teknik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada jenis endapan fasa sekunder pada berbagai paduan teknik dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali bahwa IGC tidak hanya terjadi pada baja tahan karat, melainkan juga pada paduan aluminium, nikel, dan tembaga.</p>
  <h4>Poin bahasan</h4><p>Baja tahan karat austenitik: karbida kromium $\text{M}_{23}\text{C}_6$ (miskin Cr); paduan aluminium seri 2xxx ($\text{CuAl}_2$) dan 5xxx ($\text{Al}_3\text{Mg}_2$); paduan nikel seperti Inconel 600 (karbida Cr di batas butir).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus fasa endapan utama: $\text{Cr}_{23}\text{C}_6$ (baja tahan karat), $\text{CuAl}_2$ (Al-Cu), $\text{Mg}_2\text{Al}_3$ (Al-Mg).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah endapan sendiri yang larut cepat (mis. $\text{Al}_3\text{Mg}_2$ lebih anodik dari matriks Al) atau zona di sekitar endapan yang larut cepat (mis. zona miskin Cr di samping $\text{Cr}_{23}\text{C}_6$).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada paduan aluminium-magnesium seri 5xxx (mis. 5083 yang dipakai di lambung kapal laut) yang terpapar lama suhu $70\text{–}150^\circ\text{C}$, endapan $\beta$-phase ($\text{Al}_3\text{Mg}_2$) di batas butir bersifat lebih anodik dari badan butir sehingga larut langsung saat kontak air laut. Latihan: bedakan bagian yang larut antara baja tahan karat 304 tersensitasi dan aluminium 5083 tersensitasi.</p>
  <h4>Batas Cakupan</h4><p>Detail diagram TTT berbagai paduan aluminium berada di rumpun Metalurgi Fisik. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan IGC sebelum fokus utama ke sensitasi baja tahan karat di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan korosi antarbutir hanya mungkin terjadi pada baja tahan karat dan mustahil menyerang paduan aluminium kapal laut.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran ukuran butir dan pengaruhnya terhadap pengikisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengukuran ukuran butir dan pengaruhnya terhadap pengikisan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara ukuran butir rata-rata (nomor ASTM E112) dan penyebaran endapan batas butir.</p>
  <h4>Poin bahasan</h4><p>Semakin halus butir (nomor ASTM besar), semakin luas total area batas butir per volume sehingga kadar karbon/pengotor yang sama lebih tersebar dan pita deplesi lebih sulit bersambung kontinu; butir kasar lebih cepat tersensitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ukuran butir ASTM E112: $N_A = 2^{n-1}$ (jumlah butir per inci$^2$ pada perbesaran $100\times$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah butir per satuan luas pada nomor ukuran butir tertentu untuk membandingkan ketersediaan luas batas butir.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua baja 304 memiliki kadar karbon sama ($0{,}06\%$), baja berbutir kasar (ASTM No. 3, hanya $4$ butir/inci$^2$ di $100\times$) memiliki luas batas butir jauh lebih sempit dibanding butir halus (ASTM No. 8, $128$ butir/inci$^2$), sehingga lebih cepat membentuk jaringan karbida kontinu. Latihan: hitung nilai $N_A$ untuk ukuran butir ASTM No. 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik pemotongan spesimen metalografi rinci. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar pembaca ke mekanisme sensitasi baja tahan karat pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira butir logam yang lebih besar selalu menghasilkan ketahanan korosi antarbutir yang lebih baik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sensitasi Baja Tahan Karat Austenitik (450–850 °C)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas inti fenomena sensitasi pada baja tahan karat austenitik seri 300 (seperti AISI 304 dan 316) saat berada pada rentang temperatur kritis 450–850 °C, pembentukan karbida kromium Cr23C6, dan kurva TTS (Time-Temperature-Sensitization).</p>

  <details>
  <summary><h3>A. Mekanisme presipitasi Cr23C6 dan deplesi kromium</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme presipitasi cr23c6 dan deplesi kromium dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara stoikiometri mengapa sedikit saja karbon sanggup mengikat kromium dalam jumlah sangat besar di batas butir.</p>
  <h4>Poin bahasan</h4><p>Reaksi presipitasi $23\,\text{Cr} + 6\,\text{C} \to \text{Cr}_{23}\text{C}_6$; perbandingan berat atom (Cr $\approx 52$, C $\approx 12$); penurunan kadar Cr lokal dari $18\%$ ke di bawah ambang pasif $12\%$ berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa Cr terhadap C dalam $\text{Cr}_{23}\text{C}_6$: $\frac{23 \times 52}{6 \times 12} = \frac{1.196}{72} \approx 16{,}6\,\text{g Cr per 1 g C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rasio massa $16{,}6:1$ untuk menghitung berapa persen kromium yang terserap jika seluruh karbon bebas di sekitar batas butir membentuk karbida.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membentuk $1\,\text{gram}$ karbon menjadi $\text{Cr}_{23}\text{C}_6$, dibutuhkan sekitar $16{,}6\,\text{gram}$ kromium! Karena itu, pada baja tahan karat 304 dengan kadar karbon $0{,}06\%$ berat, pengendapan cepat di batas butir mudah menguras kromium di pita sempit sekitarnya hingga turun di bawah $12\%$ dan meruntuhkan sifat pasifnya. Latihan: hitung massa kromium yang terikat jika $0{,}05\,\text{g}$ karbon mengendap seluruhnya menjadi $\text{Cr}_{23}\text{C}_6$.</p>
  <h4>Batas Cakupan</h4><p>Rumus presipitasi mengasumsikan karbida murni Cr (secara aktual sebagian kecil Fe ikut tersubstitusi membentuk $\text{M}_{23}\text{C}_6$). Sumber: Fontana (1986), Corrosion Engineering; ASTM A262-15 (2015).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 2B–2C ke batas jendela suhu sensitasi pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kadar karbon $0{,}08\%$ hanya menghabiskan $0{,}08\%$ kromium, padahal secara stoikiometri menguras lebih dari $16\times$ lipat massanya.</p>
  </details>
  <details>
  <summary><h3>B. Rentang suhu kritis 450–850 °C dan kinetika nukleasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada rentang suhu kritis 450–850 °c dan kinetika nukleasi dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sensitasi justru terjadi pada suhu menengah ($450\text{–}850^\circ\text{C}$) dan bukan di bawah $400^\circ\text{C}$ maupun di atas $900^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p>Di bawah $450^\circ\text{C}$: laju difusi karbon dan kromium terlalu lambat untuk membentuk karbida berarti dalam waktu singkat; di rentang $450\text{–}850^\circ\text{C}$ (puncak tercepat $\sim 650\text{–}700^\circ\text{C}$): karbon cepat berdifusi sementara Cr masih lambat; di atas $900\text{–}1.050^\circ\text{C}$: karbida larut kembali ke dalam larutan padat austenit.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak kinetika sensitasi (<em>nose of TTS curve</em>): sekitar $650^\circ\text{C}$ untuk AISI 304 standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan lama paparan komponen pada suhu operasi atau pendinginan lambat pasca-fabrikasi terhadap posisi 'hidung' kurva TTS.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baja 304 standar ($0{,}06\%$ C), pemanasan di suhu $650^\circ\text{C}$ selama hanya $2\text{–}5\,\text{menit}$ sudah mulai mengendapkan karbida di batas butir dan dapat menimbulkan kerentanan terhadap uji korosi antarbutir. Latihan: mengapa mendinginkan baja tahan karat perlahan-lahan dari $1.050^\circ\text{C}$ di udara diam lebih berbahaya daripada pendinginan cepat (<em>water quench</em>)?</p>
  <h4>Batas Cakupan</h4><p>Angka waktu sensitasi bervariasi tergantung kadar karbon, nitrogen, dan riwayat pengerjaan dingin. Sumber: Fontana (1986), Corrosion Engineering; ASTM A262-15 (2015).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembacaan kurva TTS penuh pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu $650^\circ\text{C}$ aman bagi baja tahan karat 304 karena masih jauh di bawah titik lelehnya ($\sim 1.400^\circ\text{C}$).</p>
  </details>
  <details>
  <summary><h3>C. Membaca kurva Time-Temperature-Sensitization (TTS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada membaca kurva time-temperature-sensitization (tts) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan diagram kurva berbentuk huruf C (TTS) untuk menilai risiko sensitasi berdasarkan kombinasi suhu, waktu, dan kadar karbon.</p>
  <h4>Poin bahasan</h4><p>Sumbu tegak temperatur ($^\circ\text{C}$), sumbu mendatar waktu (skala logaritma); efek pengurangan kadar karbon (dari $0{,}08\%$ ke $0{,}03\%$ atau $0{,}02\%$) menggeser hidung kurva TTS jauh ke kanan (butuh waktu jam hingga hari untuk tersensitasi).</p>
  <h4>Definisi &amp; notasi</h4><p>Area di dalam lengkungan huruf C = zona tersensitasi (rentan IGC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik kurva pendinginan aktual (suhu vs waktu) dari proses perlakuan panas atau pengelasan di atas diagram TTS; hindari perpotongan dengan zona huruf C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk AISI 304L ($\text{C} \le 0{,}03\%$), hidung kurva TTS bergeser jauh ke kanan hingga membutuhkan paparan $>1\text{–}10\,\text{jam}$ di sekitar $650^\circ\text{C}$ (data NRC) agar mulai terdeteksi sensitasi pada uji ASTM A262 Practice E. Latihan: jelaskan efek penambahan nitrogen terukur pada pergeseran kurva TTS baja seri 316LN.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva CCT/TTT pembentukan martensit baja karbon. Sumber: Fontana (1986), Corrosion Engineering; ASTM A262-15 (2015).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3B menuju fenomena pemulihan diri (<em>desensitization</em>) di Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Membaca sumbu waktu kurva TTS secara linear padahal skalanya bersifat logaritmik (detik, menit, jam, hari).</p>
  </details>
  <details>
  <summary><h3>D. Fenomena pemulihan diri (healing / desensitization) jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada fenomena pemulihan diri (healing / desensitization) jangka panjang dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa pemanasan sangat lama di rentang $600\text{–}750^\circ\text{C}$ pada akhirnya memungkinkan kromium berdifusi ulang mengisi zona miskin Cr.</p>
  <h4>Poin bahasan</h4><p>Pada paparan ratusan hingga ribuan jam (mis. $300\,\text{jam}$ di $600^\circ\text{C}$), difusi lambat Cr dari bagian dalam butir akhirnya menaikkan kembali kadar Cr batas butir di atas $12\%$ (efek <em>healing</em>), meski karbida tetap ada.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu pemulihan: jauh lebih lama dibanding waktu sensitasi awal (ratusan jam vs menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi derajat sensitasi (DOS) terhadap waktu menggunakan uji DL-EPR: DOS naik cepat hingga puncak lalu turun kembali secara bertahap akibat <em>healing</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penelitian korosi baja tahan karat dalam garam nitrat cair $600^\circ\text{C}$ menunjukkan gejala sensitasi meningkat tajam pada $10\text{–}100\,\text{jam}$, namun mulai pulih sebagian setelah $300\,\text{jam}$ akibat kembalinya difusi Cr dari tengah butir. Latihan: mengapa proses <em>healing</em> tidak praktis dipakai sebagai pengganti <em>solution annealing</em> di bengkel?</p>
  <h4>Batas Cakupan</h4><p>Efek <em>healing</em> tidak mencegah pembentukan fasa intermetalik rapuh sigma ($\sigma$) bila terpapar sangat lama. Sumber: Fontana (1986), Corrosion Engineering; ASTM A262-15 (2015).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kurva TTS pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja yang mengalami sensitasi $10\,\text{menit}$ akan segera pulih sendiri dalam $1\,\text{jam}$ di suhu yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh pengerjaan dingin (cold work) dan fasa sigma</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh pengerjaan dingin (cold work) dan fasa sigma dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana regangan plastis dingin mempercepat laju sensitasi dan memunculkan risiko fasa rapuh tambahan.</p>
  <h4>Poin bahasan</h4><p>Peningkatan kerapatan dislokasi akibat <em>cold work</em> (penekukan/penggulungan dingin) menciptakan jalur difusi tambahan yang menggeser kurva TTS ke kiri; pembentukan fasa sigma ($\sigma$) kaya Cr/Mo pada paparan panjang $600\text{–}900^\circ\text{C}$ terutama pada 316/duplex.</p>
  <h4>Definisi &amp; notasi</h4><p>Persentase reduksi ketebalan dingin ($\%\text{CW}$); penurunan keuletan impak akibat fasa $\sigma$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai zona lengkungan dingin pipa yang juga mengalami panas pengoperasian $500\text{–}700^\circ\text{C}$ karena lebih cepat tersensitasi dibanding pelat datar ter-<em>anneal</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada baja tahan karat rendah karbon 304L ($0{,}028\%$ C), adanya pengerjaan dingin sebelumnya mempercepat nukleasi karbida batas butir sehingga lebih mudah tersensitasi dibanding spesimen tanpa pengerjaan dingin. Latihan: sebutkan mengapa baja tahan karat seri 316 lebih rentan terhadap fasa sigma dibanding 304 (adanya unsur molibdenum).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan detail fasa intermetalik baja tahan karat dupleks berada di Buku 19. Sumber: Fontana (1986), Corrosion Engineering; ASTM A262-15 (2015).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan mengantar pembaca ke dampak langsung pada sambungan las di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap baja tahan karat rendah karbon (L-grade) benar-benar kebal sensitasi dalam segala kondisi regangan dan paparan panas panjang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Weld Decay, Knife-Line Attack, dan Sensitasi Suhu Rendah (LTS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga pola khusus sensitasi dalam praktik teknik: korosi peluruhan di zona terpengaruh panas pengelasan (weld decay), serangan garis pisau pada baja terstabilisasi (knife-line attack), dan sensitasi suhu rendah (LTS) pada operasi jangka panjang.</p>

  <details>
  <summary><h3>A. Mekanisme weld decay pada baja tahan karat tak terstabilisasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme weld decay pada baja tahan karat tak terstabilisasi dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa korosi justru menyerang pita sempit sejajar lasan pada jarak beberapa milimeter dari garis fusi, bukan di logam lasnya sendiri.</p>
  <h4>Poin bahasan</h4><p>Distribusi suhu puncak HAZ selama pengelasan: logam las cair ($>1.400^\circ\text{C}$), zona dekat garis fusi ($>1.050^\circ\text{C}$, karbida larut), pita jarak $2\text{–}10\,\text{mm}$ yang tertahan cukup lama di rentang $450\text{–}850^\circ\text{C}$ (<em>sensitized band</em>), dan logam dasar dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak pita <em>weld decay</em> tipikal: sekitar $2\text{–}10\,\text{mm}$ di kedua sisi batas lasan (tergantung masukan panas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kedua sisi sambungan las pelat baja tahan karat 304 setelah kontak dengan larutan korosif: kemunculan alur parit paralel dengan batas lasan menandakan <em>weld decay</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki kimia AISI 304 berdinding tebal yang dilas berlapis-lapis tanpa pendinginan antar-lapis (<em>interpass</em>) memadai, panas tinggi berlapis menumpuk di pita jarak $4\text{–}6\,\text{mm}$ sehingga zona tersebut cepat tersensitasi dan hancur selektif dalam hitungan bulan. Latihan: sebutkan mengapa bagian logam tepat di tengah lasan tidak mengalami <em>weld decay</em> seberat pita di sampingnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur operasional pengelasan atau retak dingin HAZ baja karbon (milik Buku 32). Sumber: U.S. NRC (1983), Low Temperature Sensitization; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 3B–3C ke serangan khusus pada baja terstabilisasi di Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menuduh mutu kawat las jelek ketika pipa baja tahan karat 304 mengalami kebocoran berupa garis korosi tepat di sebelah sambungan las.</p>
  </details>
  <details>
  <summary><h3>B. Knife-line attack (KLA) pada baja terstabilisasi (321 dan 347)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada knife-line attack (kla) pada baja terstabilisasi (321 dan 347) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa baja tahan karat terstabilisasi Ti/Nb (321/347) masih dapat terserang korosi garis sangat tipis tepat menempel di garis fusi lasan.</p>
  <h4>Poin bahasan</h4><p>Pada suhu ekstrem tepat di samping kolam las cair ($>1.250^\circ\text{C}$), karbida penstabil TiC atau NbC ikut larut kembali; bila pendinginan selanjutnya lambat atau diikuti pemanasan ulang $450\text{–}850^\circ\text{C}$, karbon bebas memilih membentuk $\text{Cr}_{23}\text{C}_6$ karena Cr jauh lebih banyak dari Ti/Nb.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan lokasi: <em>weld decay</em> berada $2\text{–}10\,\text{mm}$ dari lasan; <em>knife-line attack</em> menempel langsung di batas fusi selebar beberapa butir saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kendalikan masukan panas las serendah mungkin atau terapkan perlakuan panas stabilisasi ulang ($850\text{–}900^\circ\text{C}$) bila komponen 321/347 akan dipakai di media oksidator kuat seperti asam nitrat panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Walaupun baja tahan karat AISI 321 mengandung titanium untuk mencegah <em>weld decay</em>, pengelasan ulang atau pemanasan penghilangan tegangan (<em>stress relief</em>) di $650^\circ\text{C}$ pasca-las tetap bisa memicu garis korosi tajam setebal pisau tepat di perbatasan logam las. Latihan: sebutkan perbedaan utama lokasi kerusakan antara <em>weld decay</em> dan <em>knife-line attack</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail perlakuan panas stabilisasi pasca-las diringkas di Bab 5C. Sumber: U.S. NRC (1983), Low Temperature Sensitization; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4A menuju fenomena paparan jangka panjang di Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan baja tipe 321 atau 347 otomatis menghilangkan $100\%$ seluruh risiko korosi antarbutir di dekat garis las.</p>
  </details>
  <details>
  <summary><h3>C. Low Temperature Sensitization (LTS) dalam operasi puluhan tahun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada low temperature sensitization (lts) dalam operasi puluhan tahun dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana inti karbida mikroskopis dari proses las dapat terus tumbuh perlahan pada suhu operasi relatif rendah ($300\text{–}450^\circ\text{C}$).</p>
  <h4>Poin bahasan</h4><p>Dua tahap LTS: (1) nukleasi awal bibit karbida selama pemanasan singkat pengelasan; (2) pertumbuhan lambat karbida selama ribuan jam (bertahun-tahun) di suhu operasi $300\text{–}450^\circ\text{C}$ yang sebelumnya dianggap terlalu dingin untuk sensitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu LTS tipikal: $300\text{–}450^\circ\text{C}$ (teramati pada pipa pembangkit listrik dan reaktor air mendidih/BWR).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai komponen 304 yang dilas lalu dioperasikan kontinu di atas $300^\circ\text{C}$ selama $10\text{–}30\,\text{tahun}$; uji cepat laboratorium dapat menyimulasikan LTS (mis. $500^\circ\text{C}/24\,\text{jam}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sesuai kajian U.S. NRC tentang LTS, baja tahan karat 304 dengan kadar karbon $0{,}04\text{–}0{,}08\%$ yang hanya sedikit terpengaruh panas saat pengelasan dapat berkembang menjadi sangat rentan terhadap IGSCC setelah bertahun-tahun beroperasi di sekitar $300\text{–}350^\circ\text{C}$. Latihan: mengapa uji singkat $500^\circ\text{C}/24\,\text{jam}$ tidak memperburuk derajat sensitasi jika bibit karbida awal tidak ada?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan desain reaktor nuklir berada di luar cakupan Buku 17. Sumber: U.S. NRC (1983), Low Temperature Sensitization; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3C pada rezim suhu di bawah $450^\circ\text{C}$.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan komponen yang lolos uji sensitasi saat baru selesai dilas pasti akan bebas sensitasi selamanya di suhu operasi $350^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kecepatan pendinginan lasan terhadap sensitasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengaruh kecepatan pendinginan lasan terhadap sensitasi dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran laju pendinginan ($^\circ\text{C/s}$) melewati zona $850\text{–}450^\circ\text{C}$ dalam mencegah atau memicu pembentukan karbida.</p>
  <h4>Poin bahasan</h4><p>Semakin tebal pelat dan semakin besar masukan panas pengelasan, semakin lambat laju pendinginan sehingga semakin lama logam tertahan di zona sensitasi; perbandingan ketahanan pendinginan lambat antara 304/316 standar vs 304L/316L.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pendinginan kritis dari literatur NRC: pada 304/316 ($0{,}030\text{–}0{,}077\%$ C), pendinginan lambat $\le 0{,}10^\circ\text{C/s}$ dapat memicu kerentanan uji A262 Practice E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu tempuh pendinginan ($\Delta t_{8/5}$ atau rentang $850\text{–}450^\circ\text{C}$): $\Delta t = \frac{850 - 450}{\dot{T}}$. Upayakan pendinginan cepat dengan menjaga suhu antar-lapis rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu bagian HAZ mendingin dari $850^\circ\text{C}$ ke $450^\circ\text{C}$ dengan laju lambat $0{,}1^\circ\text{C/s}$, zona tersebut tertahan di daerah kritis selama $400/0{,}1 = 4.000\,\text{detik}$ ($\sim 67\,\text{menit}$)—cukup lama untuk memicu sensitasi serius pada 304 standar! Latihan: hitung lama waktu tinggal di rentang $850\text{–}450^\circ\text{C}$ jika laju pendinginan ditingkatkan menjadi $5^\circ\text{C/s}$ ($80\,\text{detik}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus masukan panas listrik mesin las (milik cabang Manufaktur). Sumber: U.S. NRC (1983), Low Temperature Sensitization; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4A dengan strategi pencegahan berbasis desain dan material di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk banyak jalur las secara terburu-buru di satu area tanpa memberi jeda pendinginan antar-lapis.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda bahaya kegagalan antarbutir pada sambungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan tanda bahaya kegagalan antarbutir pada sambungan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri visual dan mikroskopis kegagalan akibat korosi antarbutir agar tidak keliru didiagnosis sebagai retak mekanis biasa.</p>
  <h4>Poin bahasan</h4><p>Penampakan visual 'gula pasir' (<em>sugary appearance</em>) di mana butir logam rontok lepas; hilangnya kilau logam di pita sejajar lasan; suara tidak nyaring (meredam) saat diketuk pada komponen yang terkorosi parah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman serangan diukur melalui penampang melintang metalografi ($\mu\text{m}$ atau mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji etsa asam atau pemeriksaan mikroskop pada sampel penampang melintang untuk memastikan serangan benar-benar mengikuti batas butir sebelum mengganti seluruh pipa.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen pipa baja tahan karat yang terserang <em>weld decay</em> berat sering tetap tampak berbentuk pipa utuh dari luar, tetapi ketika dipotong atau dibengkokkan, tepi butirannya rontok seperti pasir kasar karena batas butir telah terlarut habis. Latihan: sebutkan perbedaan makroskopis antara korosi pitting lokal dan <em>weld decay</em> di dekat sambungan las.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 dan mengantar ke metode pencegahan IGC pada Bab 5. Sumber: U.S. NRC (1983), Low Temperature Sensitization; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari mekanisme kerusakan (Bab 3–4) ke solusi rekayasa (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian logam yang belum berlubang tembus di pita <em>weld decay</em> masih memiliki kekuatan tarik penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pencegahan Korosi Antarbutir: Grade L, Stabilisasi Ti/Nb, dan Solution Annealing</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum tiga strategi rekayasa utama yang terbukti efektif mencegah korosi antarbutir pada baja tahan karat austenitik: menurunkan kadar karbon (grade L), menambahkan unsur penstabil (Ti/Nb), dan melakukan solution annealing diikuti pendinginan cepat.</p>

  <details>
  <summary><h3>A. Penggunaan baja tahan karat rendah karbon (grade L)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada penggunaan baja tahan karat rendah karbon (grade l) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pembatasan karbon $\le 0{,}03\%$ berat mencegah pengikatan kromium secara berbahaya selama siklus las normal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan 304 vs 304L dan 316 vs 316L; pengurangan karbon tersedia menekan jumlah $\text{Cr}_{23}\text{C}_6$ sehingga kadar Cr lokal tetap di atas $12\%$; sedikit penurunan kekuatan luluh pada <em>grade L</em> (dapat dikompensasi penambahan nitrogen pada <em>grade LN</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kadar karbon: tipe standar $\le 0{,}08\%$ berat; tipe L (<em>Low Carbon</em>) $\le 0{,}03\%$ berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih <em>grade L</em> (atau sertifikasi ganda 304/304L, 316/316L) untuk semua struktur pelat dan pipa las yang tidak akan menjalani <em>solution annealing</em> ulang pasca-fabrikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menonjolkan keuntungannya: pada rasio stoikiometri $16{,}6:1$, penurunan batas karbon dari $0{,}08\%$ ke $0{,}03\%$ memangkas potensi kromium maksimum yang terikat dari $1{,}33\%$ berat menjadi hanya $0{,}50\%$ berat—jauh memperpanjang ketahanan terhadap sensitasi. Latihan: sebutkan alasan mengapa industri sering memakai material <em>dual-certified</em> 316/316L.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh nitrogen terhadap ketahanan <em>pitting</em> (PREN) dibahas di Buku 16 dan 19. Sumber: ASTM A262-15 (2015); Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 4D ke alternatif stabilisasi pada Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan baja 304L pada aplikasi pemanasan kontinu $650^\circ\text{C}$ berhari-hari tanpa menyadari bahwa <em>grade L</em> hanya menunda, bukan menghapus, sensitasi pada paparan sangat lama.</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi dengan titanium (321) dan niobium (347)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada stabilisasi dengan titanium (321) dan niobium (347) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja unsur penstabil kuat yang mengikat karbon lebih dulu dibandingkan kromium.</p>
  <h4>Poin bahasan</h4><p>Pembentukan karbida TiC (pada AISI 321) dan NbC (pada AISI 347) yang secara termodinamika lebih stabil dari $\text{Cr}_{23}\text{C}_6$; rasio minimum penambahan unsur penstabil terhadap kadar karbon.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan rasio standar ASTM: $\text{Ti} \ge 5 \times \%\text{C}$ (AISI 321); $\text{Nb} \ge 10 \times \%\text{C}$ (AISI 347).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah minimum titanium atau niobium yang wajib tertera pada <em>Mill Test Certificate</em> (MTC) untuk menjamin material benar-benar terstabilisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sertifikat pabrik baja AISI 321 mencantumkan kadar karbon $0{,}06\%$ berat, maka kandungan titanium minimum yang harus tersedia adalah $5 \times 0{,}06 = 0{,}30\%$ berat (biasanya dibatasi atas $\sim 0{,}70\%$). Untuk AISI 347 dengan $0{,}06\%$ C, diperlukan niobium minimum $10 \times 0{,}06 = 0{,}60\%$ berat. Latihan: hitung minimum Ti pada AISI 321 bila kadar karbon terukur $0{,}045\%$.</p>
  <h4>Batas Cakupan</h4><p>Tetap perhatikan risiko <em>knife-line attack</em> (Bab 4B) pada kondisi lasan tertentu. Sumber: ASTM A262-15 (2015); Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5A dan menjelaskan penggunaan 321/347 pada layanan suhu tinggi $450\text{–}800^\circ\text{C}$.</p>
  <h4>Kesalahan umum</h4><p>Memilih kawat las AISI 321 berbasis Ti untuk proses busur udara terbuka di mana banyak Ti mudah teroksidasi; niobium (347) jauh lebih tahan dalam logam las cair.</p>
  </details>
  <details>
  <summary><h3>C. Solution annealing dan pendinginan cepat (water quench)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada solution annealing dan pendinginan cepat (water quench) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prosedur perlakuan panas pemulihan yang melarutkan kembali seluruh karbida batas butir menjadi larutan padat merata.</p>
  <h4>Poin bahasan</h4><p>Pemanasan di atas kurva kelarutan karbida ($1.010\text{–}1.120^\circ\text{C}$ untuk seri 300), waktu tahan merata sesuai ketebalan pelat, diikuti pendinginan cepat (<em>water quench</em>) agar melintasi zona $850\text{–}450^\circ\text{C}$ tanpa sempat mengendapkan karbida baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <em>solution annealing</em>: $1.040\text{–}1.100^\circ\text{C}$; waktu tahan praktis sekitar $1\,\text{jam per 25 mm}$ ketebalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran komponen muat dalam tungku dan tidak mengalami distorsi termal parah saat dicelup cepat ke dalam tangki air.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa pabrik kimia AISI 304 yang sudah terlanjur tersensitasi di seluruh tubuh akibat paparan panas berlebih, pemanasan ulang di $1.050^\circ\text{C}$ selama $1\,\text{jam}$ diikuti celup air cepat akan melarutkan $\text{Cr}_{23}\text{C}_6$ dan mengembalikan ketahanan korosi seperti semula. Latihan: mengapa komponen besar yang sudah terpasang di lapangan hampir mustahil di-<em>solution anneal</em> secara penuh?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tungku perlakuan panas industri secara mendalam (lihat rumpun Perlakuan Panas). Sumber: ASTM A262-15 (2015); Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 3D sebagai metode pemulihan resmi yang menggantikan efek <em>healing</em> lambat.</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan komponen hasil <em>solution annealing</em> dengan cara dibiarkan dingin perlahan di dalam tungku tertutup sehingga karbida justru kembali mengendap.</p>
  </details>
  <details>
  <summary><h3>D. Perlakuan panas stabilisasi (stabilizing anneal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perlakuan panas stabilisasi (stabilizing anneal) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perlakuan panas menengah ($850\text{–}900^\circ\text{C}$) khusus bagi baja terstabilisasi Ti/Nb sebelum dipakai pada lingkungan sangat agresif.</p>
  <h4>Poin bahasan</h4><p>Tujuan memaksimalkan ikatan seluruh karbon bebas ke dalam bentuk TiC/NbC di suhu di mana $\text{Cr}_{23}\text{C}_6$ tidak stabil terbentuk; mencegah <em>knife-line attack</em> pada 321/347.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu stabilisasi: $870\text{–}900^\circ\text{C}$ selama $2\text{–}4\,\text{jam}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan <em>stabilizing anneal</em> bila komponen 321/347 selesai dilas dan wajib menghadapi media oksidasi kuat atau suhu operasi $500\text{–}750^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbedaan utama dari <em>solution annealing</em> ($1.050^\circ\text{C}$): pada $885^\circ\text{C}$, karbida TiC/NbC justru mengendap sempurna mengunci karbon sementara risiko pelarutan kembali dan distorsi komponen jauh lebih kecil. Latihan: mengapa baja 304 standar tidak boleh diberi perlakuan $885^\circ\text{C}$ sebagai pengganti <em>solution anneal</em>?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan syarat spesifikasi grade L untuk baja tak terstabilisasi. Sumber: ASTM A262-15 (2015); Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4B dan Bab 5B–5C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu <em>stress relief</em> baja karbon ($600\text{–}650^\circ\text{C}$) dengan perlakuan stabilisasi baja tahan karat ($870\text{–}900^\circ\text{C}$).</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan strategi pencegahan IGC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada matriks pemilihan strategi pencegahan igc dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan cepat memilih antara <em>grade L</em>, stabilisasi Ti/Nb, atau <em>solution annealing</em> sesuai suhu operasi dan ukuran struktur.</p>
  <h4>Poin bahasan</h4><p>Untuk suhu operasi $<400^\circ\text{C}$ dengan pengelasan: pilih 304L/316L; untuk suhu operasi panjang $450\text{–}800^\circ\text{C}$ (penukar kalor/pipa uap): pilih 321/347; untuk komponen kecil hasil pengecoran/permesinan dari 304 standar: terapkan <em>solution annealing</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang suhu pemilihan praktis: $400\text{–}450^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan suhu desain tertinggi, ketersediaan tungku pasca-las, dan biaya material saat menetapkan standar pengadaan pipa dan bejana tekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tangki fermentasi minuman dari baja tahan karat yang beroperasi pada $30^\circ\text{C}$ cukup memakai 304L (hemat biaya, mudah dilas tanpa perlakuan panas ulang); sebaliknya, pipa pemanas gas buang industri pada $650^\circ\text{C}$ jauh lebih aman memakai AISI 321 atau 347. Latihan: pilih opsi pencegahan IGC terbaik untuk bejana asam berdiameter $4\,\text{m}$ yang tidak bisa masuk ke tungku.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum masuk ke metode pengujian standar IGC pada Bab 6. Sumber: ASTM A262-15 (2015); Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman praktis pencegahan IGC sebelum masuk pengujian ASTM A262 (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Memakai 304L sebagai bahan penukar kalor gas panas $650^\circ\text{C}$ terus-menerus hanya karena berlabel 'tahan korosi las'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pengujian Kerentanan Korosi Antarbutir (ASTM A262 dan DL-EPR)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas metode pengujian standar untuk mendeteksi sensitasi dan kerentanan korosi antarbutir pada baja tahan karat austenitik, mulai dari uji penyaringan cepat asam oksalat hingga uji kuantitatif Huey dan DL-EPR elektrokimia.</p>

  <details>
  <summary><h3>A. ASTM A262 Practice A: uji etsa asam oksalat (screening)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada astm a262 practice a: uji etsa asam oksalat (screening) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami cara kerja uji penyaringan cepat berbasis struktur mikro (<em>step</em>, <em>dual</em>, atau <em>ditch</em>) sebelum memutuskan perlu tidaknya uji imersi panas.</p>
  <h4>Poin bahasan</h4><p>Elektrolisa spesimen dalam larutan $10\%$ asam oksalat selama $1{,}5\,\text{menit}$ ($1\,\text{A/cm}^2$); pengamatan mikroskop optik ($200\text{–}500\times$); klasifikasi tiga struktur: <em>step</em> (bebas karbida/lulus), <em>dual</em> (sebagian parit), dan <em>ditch</em> (batas butir terkikis mengelilingi seluruh butir/wajib uji lanjut).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kelas ASTM A262 Practice A: <em>step</em>, <em>dual</em>, dan <em>ditch</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Practice A untuk menyaring sampel yang jelas bebas sensitasi secara cepat dan hemat biaya; jika muncul struktur <em>ditch</em>, lanjutkan ke Practice B, C, atau E.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat AISI 304 yang di-<em>solution anneal</em> baik ($1.100^\circ\text{C}$ diikuti celup air), etsa asam oksalat hanya menampilkan struktur tangga (<em>step</em>) tanpa parit batas butir sehingga langsung dinyatakan lulus uji penyaringan. Latihan: mengapa hasil <em>ditch</em> pada Practice A tidak selalu langsung berarti gagal tanpa pengujian lanjutan Practice E?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan uji imersi penuh pada lingkungan asam nitrat atau sulfat spesifik. Sumber: ASTM A262-15 (2015); MDPI Metals (2024), Intergranular Corrosion Analysis of Austenitic Stainless Steels.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 5E menuju metode pengujian standar kuantitatif pada Bab 6B–6C.</p>
  <h4>Kesalahan umum</h4><p>Menolak pengiriman seluruh lot baja hanya dari munculnya beberapa batas butir <em>dual</em> di Practice A tanpa menjalankan Practice E.</p>
  </details>
  <details>
  <summary><h3>B. ASTM A262 Practice E: uji Strauss (H2SO4 + CuSO4 mendidih)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada astm a262 practice e: uji strauss (h2so4 + cuso4 mendidih) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan uji paling umum di industri untuk mendeteksi zona miskin kromium ($<12\%$ Cr) secara langsung dengan pembengkokan sampel pasca-uji.</p>
  <h4>Poin bahasan</h4><p>Perendaman spesimen dalam larutan mendidih $16\%$ H$_2$SO$_4$ + CuSO$_4$ bersentuhan dengan tembaga logam (biasanya $15\text{–}24\,\text{jam}$); uji tekuk (<em>bend test</em> $180^\circ$) untuk memeriksa munculnya retak antarbutir di permukaan luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Mekanisme kimia: larutan menyerang selektif zona terdeplesi Cr ($<12\%$), bukan melarutkan karbida itu sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pemeriksaan visual pembesaran rendah ($5\text{–}20\times$) pada puncak lengkungan sampel setelah uji tekuk untuk memastikan bebas retak melintang.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurut kajian perbandingan NRC, baja 304L ($0{,}028\%$ C) bisa tetap tahan pada Practice E meski mengalami pendinginan agak lambat, sedangkan baja 304 standar ($0{,}030\text{–}0{,}077\%$ C) yang didinginkan $\le 0{,}10^\circ\text{C/s}$ mengalami serangan parah hingga retak saat ditekuk. Latihan: sebutkan perbedaan sasaran serangan kimia antara Practice A (melarutkan karbida) dan Practice E (melarutkan zona miskin Cr).</p>
  <h4>Batas Cakupan</h4><p>Detail persiapan larutan kimia mengikuti teks resmi ASTM A262-15. Sumber: ASTM A262-15 (2015); MDPI Metals (2024), Intergranular Corrosion Analysis of Austenitic Stainless Steels.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A dan membedakannya dari uji Huey yang lebih ganas di Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontak fisik spesimen dengan serpihan tembaga logam di dasar labu mendidih saat menjalankan Practice E.</p>
  </details>
  <details>
  <summary><h3>C. ASTM A262 Practice C: uji Huey (asam nitrat 65% mendidih)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada astm a262 practice c: uji huey (asam nitrat 65% mendidih) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami uji korosi antarbutir paling berat yang mengukur kehilangan berat per satuan luas setelah lima periode pendidihan.</p>
  <h4>Poin bahasan</h4><p>Lima periode perendaman masing-masing $48\,\text{jam}$ (total $240\,\text{jam}$) dalam $65\%$ berat HNO$_3$ mendidih; peka terhadap deplesi Cr, karbida kromium, maupun fasa intermetalik sigma ($\sigma$); pelaporan laju korosi dalam mm/bulan atau mm/tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju korosi maksimum penerimaan tipikal pada industri asam nitrat: $\le 0{,}6\,\text{mm/tahun}$ (atau sekitar $0{,}024\,\text{ipy}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji Huey secara selektif untuk baja tahan karat yang memang akan bekerja pada media pengoksidasi kuat seperti pabrik asam nitrat, karena sifatnya sangat ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Spesimen baja 304L yang mengandung sedikit fasa sigma dapat tetap lulus Practice E tetapi gagal parah pada uji Huey (laju korosi melonjak di atas $2\,\text{mm/tahun}$) karena asam nitrat mendidih melarutkan fasa sigma secara agresif. Latihan: mengapa uji Huey jarang diwajibkan untuk tangki air bersih biasa?</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi paduan yang secara inheren tidak tahan asam nitrat pekat panas. Sumber: ASTM A262-15 (2015); MDPI Metals (2024), Intergranular Corrosion Analysis of Austenitic Stainless Steels.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keluarga uji imersi ASTM A262 sebelum beralih ke metode elektrokimia cepat di Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengira gagal uji Huey otomatis berarti material tidak layak dipakai untuk seluruh aplikasi lingkungan netral atau air laut.</p>
  </details>
  <details>
  <summary><h3>D. Metode elektrokimia DL-EPR (Double Loop EPR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada metode elektrokimia dl-epr (double loop epr) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengujian kuantitatif dan hampir tak merusak (<em>non-destructive</em> di lapangan) untuk mengukur Derajat Sensitasi (DOS).</p>
  <h4>Poin bahasan</h4><p>Pemindaian potensial maju (<em>activation peak</em>, $I_a$) lalu pemindaian balik (<em>reactivation peak</em>, $I_r$) dalam larutan asam sulfat + KSCN; rasio $I_r / I_a$ menghasilkan nilai kuantitatif DOS ($0\text{–}100\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{DOS} = \frac{I_r}{I_a} \times 100\%$ (atau berbasis muatan listrik $Q_r / Q_a$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur puncak arus aktivasi $I_a$ dan puncak arus reaktivasi $I_r$ dari kurva polarisasi bolak-balik; semakin tinggi rasio $I_r/I_a$, semakin parah tingkat deplesi Cr batas butir.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian literatur paduan nikel-kromium (Inconel 625) pasca-paparan garam nitrat $650^\circ\text{C}$, nilai DOS melonjak dari $0\%$ (kondisi awal) menjadi $30{,}4\%$. Keunggulan DL-EPR adalah hasilnya dapat diperoleh dalam waktu kurang dari $30\,\text{menit}$ tanpa harus memotong sampel besar dari pipa terpasang. Latihan: hitung nilai DOS bila terukur $I_a = 10\,\text{mA/cm}^2$ dan $I_r = 0{,}8\,\text{mA/cm}^2$ ($8\%$).</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan persiapan permukaan halus (amplas grit $1.200$ atau poles listrik) agar hasil tidak bias. Sumber: ASTM A262-15 (2015); MDPI Metals (2024), Intergranular Corrosion Analysis of Austenitic Stainless Steels.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3D (pemantauan <em>healing</em>) ke teknologi inspeksi modern.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai DOS dari dua laju pemindaian (<em>scan rate</em>) atau konsentrasi KSCN yang berbeda secara langsung.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan pemilihan metode uji IGC yang tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan pemilihan metode uji igc yang tepat dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel perbandingan keempat uji (Practice A, E, C, dan DL-EPR) berdasarkan kecepatan, tingkat destruktif, dan kepekaan fasa.</p>
  <h4>Poin bahasan</h4><p>Practice A (cepat, penyaring, destruktif mikro); Practice E (standar pabrik/fabrikasi, $24\,\text{jam}$); Practice C (paling berat, $240\,\text{jam}$, peka fasa $\sigma$); DL-EPR (kuantitatif, cepat, bisa portabel di lapangan).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan alur keputusan: A $\to$ (jika <em>ditch</em>) $\to$ E; pakai C hanya untuk media pengoksidasi kuat; pakai DL-EPR untuk pemantauan komponen terpasang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan standar uji IGC yang proporsional dalam spesifikasi pengadaan proyek agar tidak menimbulkan biaya uji berlebih yang tidak relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sebuah bejana tekan 316L di industri farmasi, kombinasi penyaringan Practice A diikuti Practice E sudah sangat memadai; mewajibkan uji Huey $240\,\text{jam}$ justru menambah waktu tunggu dan biaya tanpa manfaat operasional berarti. Latihan: sebutkan satu keunggulan utama DL-EPR dibanding Practice E untuk inspeksi pipa kilang yang sudah beroperasi.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian korosi antarbutir (Bab 2–6) dan membuka pembahasan besar <em>Stress Corrosion Cracking</em> (Bab 7–13). Sumber: ASTM A262-15 (2015); MDPI Metals (2024), Intergranular Corrosion Analysis of Austenitic Stainless Steels.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari IGC ke SCC.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan persyaratan uji ASTM A262 dalam dokumen tender baja karbon biasa (standar ini khusus baja tahan karat austenitik).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip Dasar Stress Corrosion Cracking (SCC): Segitiga Tiga Syarat</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep fundamental Stress Corrosion Cracking (SCC) sebagai kegagalan sinergis yang hanya terjadi bila tiga syarat wajib—tegangan tarik, lingkungan spesifik, dan material rentan—hadir bersamaan.</p>

  <details>
  <summary><h3>A. Segitiga tiga syarat wajib SCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada segitiga tiga syarat wajib scc dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa menghilangkan satu saja dari tiga sudut segitiga SCC sudah cukup secara teoritis untuk menghentikan retak.</p>
  <h4>Poin bahasan</h4><p>Tiga syarat: (1) <strong>tegangan tarik</strong> (beban kerja atau tegangan sisa fabrikasi); (2) <strong>lingkungan korosif spesifik</strong> (mis. Cl$^-$ untuk SS, NH$_3$ untuk kuningan, OH$^-$ untuk baja karbon); (3) <strong>material rentan</strong> (komposisi paduan, struktur mikro, kekerasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Interaksi sinergis: efek gabungan jauh lebih merusak dibanding penjumlahan korosi dan tegangan secara terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap analisis pencegahan SCC, petakan ketiga sudut segitiga lalu identifikasi sudut mana yang paling praktis dan ekonomis untuk diputus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja tahan karat 304 yang membawa air laut berklorida pada suhu $80^\circ\text{C}$ (material rentan + lingkungan spesifik) tidak akan retak bila berada dalam kondisi tekan murni; sebaliknya, ia segera retak ketika dibengkokkan dingin tanpa <em>stress relief</em> (tegangan tarik muncul). Latihan: sebutkan tiga sudut segitiga SCC untuk kasus tangki larutan kaustik baja karbon.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup retak lelah mekanis murni di udara kering. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 1B menuju analisis mendalam tiap sudut segitiga pada Bab 7–12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lingkungan korosif umum (seperti asam sulfat pekat) otomatis memicu SCC pada semua logam.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa lingkungan SCC bersifat sangat spesifik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mengapa lingkungan scc bersifat sangat spesifik dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan tabel klasik pasangan material-lingkungan penyebab SCC yang tidak saling tertukar secara acak.</p>
  <h4>Poin bahasan</h4><p>Contoh klasik: baja tahan karat austenitik + klorida/kaustik panas; kuningan (Cu-Zn) + amonia/amina; baja karbon + kaustik/nitrat/karbonat; paduan aluminium + klorida/air laut; titanium + metanol/asam nitrat berasap merah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan spesifik (<em>alloy–environment couple</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks pasangan material-lingkungan saat melakukan seleksi material awal di proyek industri kimia atau migas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kuningan sangat tahan terhadap banyak larutan klorida air tawar tetapi langsung pecah oleh sedikit uap amonia (<em>season cracking</em>); sebaliknya, baja tahan karat 304 sangat tahan terhadap amonia cair tetapi cepat pecah oleh sedikit ion klorida pada suhu $>60^\circ\text{C}$. Latihan: pasangkan dua logam berbeda (304 dan kuningan) dengan masing-masing lingkungan pemicu SCC utamanya.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman khusus tiga sistem utama disajikan di Bab 10, 11, dan 12. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7A dengan peta risiko lintas paduan.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kualitas baja dari baja karbon ke baja tahan karat 304 untuk menghindari retak kaustik panas tanpa memeriksa bahwa 304 pun rentan SCC kaustik pada suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme propagasi retak: anodic dissolution vs film rupture</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mekanisme propagasi retak: anodic dissolution vs film rupture dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara fisik bagaimana ujung retak tajam dapat terus membelah logam di bawah tegangan konstan.</p>
  <h4>Poin bahasan</h4><p>Model <em>slip-step dissolution / film rupture</em>: tegangan tarik lokal merobek lapisan pasif di ujung retak melalui pergerakan dislokasi; logam telanjang yang terbuka langsung larut anodik sangat cepat; sebelum sempat pulih (<em>repassivation</em>) sempurna, tegangan kembali merobeknya secara berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga tahap laju retak: Tahap I (ambang $K_{ISCC}$), Tahap II (dataran laju konstan $da/dt$), Tahap III (patah cepat mekanis saat $K_I \to K_{IC}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati hubungan antara laju deformasi ujung retak dan laju pemulihan lapisan pasif: SCC paling aktif pada jendela keseimbangan di mana logam tidak terlalu pasif (tahan robek) dan tidak terlalu aktif (tumpul oleh korosi seragam).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkungan asam kuat yang langsung melarutkan seluruh permukaan logam tanpa pasivasi, ujung retak menjadi tumpul (<em>blunted</em>) sehingga yang terjadi adalah korosi seragam, bukan SCC. Latihan: sebutkan perbedaan fisik antara laju perambatan retak Tahap I, Tahap II, dan Tahap III.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme penggetasan hidrogen dibahas terpisah di Bab 14. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D ke mekanika retak Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin kuat suatu asam selalu membuat risiko SCC semakin tinggi; banyak kasus SCC terjadi justru pada pH netral atau basa ringan.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan SCC dengan corrosion fatigue</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbedaan scc dengan corrosion fatigue dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan retak korosi akibat tegangan statis konstan (SCC) dari retak akibat beban siklik berulang (<em>corrosion fatigue</em>).</p>
  <h4>Poin bahasan</h4><p>SCC: dipicu tegangan tarik <strong>statis</strong> (konstan atau sisa), sangat spesifik lingkungan, bercabang banyak; <em>Corrosion fatigue</em>: dipicu tegangan <strong>siklik</strong> berulang, terjadi di hampir semua lingkungan korosif tanpa pasangan spesifik, jalur retak umumnya lurus tidak bercabang dengan tanda pantai (<em>beach marks</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kunci pembeda: jenis beban (statis vs siklik), spesifisitas kimia, dan percabangan retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sejarah operasi komponen (apakah mengalami getaran/siklus tekanan berulang?) dan periksa penampang retak di mikroskop untuk membedakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pompa baja tahan karat di lingkungan air laut yang mengalami rotasi tekuk jutaan siklus umumnya gagal akibat <em>corrosion fatigue</em> (retak lurus ber-<em>beach marks</em>), sedangkan tangki stasioner bertekanan konstan $70^\circ\text{C}$ mengalami retak bercabang seperti petir akibat SCC. Latihan: sebutkan satu perbedaan morfologi paling mencolok antara SCC dan <em>corrosion fatigue</em>.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan umur kelelahan kurva $S$–$N$ berada di rumpun Analisis Kegagalan (Buku 48–59). Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah diagnosis antara beban statis dan siklik sebelum membahas morfologi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menyarankan penghilangan klorida saja untuk mengatasi poros yang sebenarnya patah akibat getaran lentur berulang (<em>corrosion fatigue</em>).</p>
  </details>
  <details>
  <summary><h3>E. Periode inkubasi dan kesulitan deteksi dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada periode inkubasi dan kesulitan deteksi dini dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa komponen dapat terlihat utuh bertahun-tahun sebelum akhirnya retak mendadak dalam waktu singkat.</p>
  <h4>Poin bahasan</h4><p>Tiga tahap umur komponen akibat SCC: (1) periode inisiasi/inkubasi (bisa bulan hingga bertahun-tahun, sering dimulai dari dasar <em>pit</em> korosi); (2) pertumbuhan retak stabil ($da/dt$); (3) patah akhir getas cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu gagal total: $t_f = t_{\text{init}} + t_{\text{prop}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan inspeksi tak merusak (NDT) peka permukaan seperti <em>Dye Penetrant Testing</em> (PT) atau <em>Eddy Current</em> (EC) secara berkala pada zona rawan tanpa menunggu munculnya kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak pipa penukar kalor baja tahan karat tampak bebas masalah selama $3\,\text{tahun}$ pertama (masa inkubasi pembentukan <em>pit</em> dan pengumpulan garam), lalu menembus dinding hanya dalam beberapa minggu setelah retak mulai merambat cepat pada Tahap II. Latihan: mengapa retak SCC sering berawal dari dasar sebuah <em>pit</em> korosi lokal?</p>
  <h4>Batas Cakupan</h4><p>Metode NDT rinci dibahas pada rumpun Pengujian Material dan Analisis Kegagalan (Buku 48–59). Sumber: Fontana (1986), Corrosion Engineering; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar ke analisis morfologi retak pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menunda perbaikan selamanya karena pemeriksaan tahun lalu tidak menemukan retak sedikit pun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Morfologi Retak: Transgranular versus Intergranular SCC</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dua jalur perambatan retak SCC dalam struktur mikro logam—membelah menembus butir (transgranular) atau menyusuri batas butir (intergranular)—serta ciri visual makroskopis dan mikroskopis untuk diagnosis awal.</p>

  <details>
  <summary><h3>A. Retak transgranular (TGSCC): menembus butir kristal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada retak transgranular (tgscc): menembus butir kristal dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri khas retak yang membelah lurus atau bercabang menembus bagian dalam butir logam.</p>
  <h4>Poin bahasan</h4><p>Umum terjadi pada baja tahan karat austenitik di lingkungan klorida panas (terutama kondisi <em>solution annealed</em> bebas sensitasi); arah retak dipengaruhi oleh bidang kristalografi dan jalur <em>slip</em> dislokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda metalografi: retak memotong batas butir tanpa berbelok mengikuti tepinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati penampang melintang teretsa di mikroskop optik ($200\text{–}500\times$): jika retakan lurus/bercabang memotong batas butir kristal, klasifikasikan sebagai TGSCC.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tabung penukar kalor AISI 316L ter-<em>anneal</em> sempurna yang retak di air pendingin berklorida $85^\circ\text{C}$ biasanya memperlihatkan pola retak bercabang seperti ranting pohon (<em>branched cracking</em>) yang menembus langsung menembus butir austenit (TGSCC). Latihan: sebutkan perbedaan tampilan permukaan patahan TGSCC (pola <em>cleavage-like / fan-shaped</em>) dibanding patahan ulet berlesung (<em>dimples</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fraktografi elektron (SEM) tingkat lanjut (rujuk Buku 48–59). Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7C menuju jalur batas butir pada Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja tahan karat bebas sensitasi (<em>solution annealed</em>) pasti kebal terhadap SCC klorida; ia hanya tahan IGSCC namun tetap rentan TGSCC.</p>
  </details>
  <details>
  <summary><h3>B. Retak intergranular (IGSCC): menyusuri batas butir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada retak intergranular (igscc): menyusuri batas butir dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola retak yang secara selektif merambat mengikuti batas butir akibat sensitasi atau segregasi pengotor.</p>
  <h4>Poin bahasan</h4><p>Contoh khas: baja tahan karat tersensitasi dalam air beroksigen suhu tinggi atau asam politionat; baja karbon dalam larutan kaustik panas atau karbonat (<em>high-pH SCC</em>); kuningan dalam larutan amonia tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda metalografi: retak membentuk pola poligonal mengikuti jaringan batas butir, sering kali tampak menyerupai 'retak batu' (<em>rock-candy fracture</em>) pada perbesaran tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah batas butir di sekitar jalur retak menunjukkan tanda presipitasi karbida atau korosi antarbutir (uji etsa asam oksalat/ASTM A262).</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja tahan karat 304 yang mengalami <em>weld decay</em> di dekat sambungan las apabila terkena tegangan sisa tarik pengelasan akan mudah berubah dari IGC lambat menjadi retak cepat IGSCC yang menembus seluruh dinding pipa. Latihan: sebutkan hubungan langsung antara sensitasi (Bab 3) dan kerentanan IGSCC.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada identifikasi morfologi dasar. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep IGC (Bab 2–4) dengan mekanisme retak SCC (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap retakan intergranular pasti disebabkan oleh sensitasi karbida; pada baja karbon kaustik atau pipa <em>high-pH SCC</em>, mekanismenya berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Pola percabangan retak (crack branching)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pola percabangan retak (crack branching) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa percabangan majemuk menjadi salah satu sidik jari visual terkuat dari SCC.</p>
  <h4>Poin bahasan</h4><p>Energi pelepasan regangan di ujung retak dan heterogenitas mikro mendorong satu retak utama bercabang menjadi banyak retak sekunder halus; kontras dengan retak lelah (<em>fatigue</em>) yang umumnya tunggal dan lurus.</p>
  <h4>Definisi &amp; notasi</h4><p>Ciri khas: <em>multiple branching cracks</em> tampak jelas baik pada uji penetran permukaan maupun penampang melintang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengamatan ada tidaknya banyak retak halus bercabang paralel di permukaan luar komponen sebagai indikator awal sebelum melakukan uji laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada foto penampang pipa 304 yang pecah akibat klorida SCC, dari satu titik inisiasi permukaan dapat muncul jaringan belasan cabang retak halus yang merambat hampir tegak lurus terhadap arah tegangan tarik utama. Latihan: sebutkan satu jenis kegagalan retak yang biasanya hanya membentuk satu jalur tunggal lurus tanpa banyak percabangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku mutlak untuk semua kasus HE kekuatan sangat tinggi yang kadang tampak tunggal. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A–8B menuju mode campuran di Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retak rambut halus di sekitar retakan utama saat melakukan perbaikan las tambal (<em>weld repair</em>).</p>
  </details>
  <details>
  <summary><h3>D. Mode campuran (mixed-mode TGSCC + IGSCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mode campuran (mixed-mode tgscc + igscc) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa satu spesimen kegagalan dapat memperlihatkan peralihan dari mode transgranular ke intergranular seiring perubahan kondisi lokal.</p>
  <h4>Poin bahasan</h4><p>Peralihan akibat perubahan pH di ujung retak, intensitas tegangan ($K_I$), atau gradien sensitasi di sekitar zona terpengaruh panas (HAZ).</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi fraksi permukaan retak: persentase IG vs TG.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat lokasi perubahan morfologi (misalnya dari permukaan ke inti dinding pipa) untuk mengidentifikasi perubahan riwayat pemanasan atau beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komponen 304 yang sedikit tersensitasi di dekat lasan lalu terpapar lingkungan klorida suhu tinggi, retak bisa bermula sebagai IGSCC di zona HAZ lalu beralih menjadi TGSCC saat memasuki logam dasar ter-<em>anneal</em> di sekitarnya. Latihan: mengapa pemeriksaan di satu titik kecil saja tidak cukup untuk menyimpulkan morfologi keseluruhan retakan?</p>
  <h4>Batas Cakupan</h4><p>Pembahasan statistik pemetaan patahan berada di luar lingkup buku ini. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 8A–8C.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan klasifikasi mutlak $100\%$ IG atau $100\%$ TG ketika kenyataan di lapangan menunjukkan transisi campuran.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tanda orientasi retak terhadap arah tegangan tarik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan tanda orientasi retak terhadap arah tegangan tarik dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan hukum dasar arah perambatan retak (tegak lurus terhadap tegangan tarik utama) untuk melacak sumber tegangan penyebab kegagalan.</p>
  <h4>Poin bahasan</h4><p>Tegangan melingkar pipa (<em>hoop stress</em>) memicu retak <strong>longitudinal/aksial</strong>; tegangan aksial/tekuk memicu retak <strong>melingkar (circumferential)</strong>; tegangan sisa las sering memicu retak sejajar maupun melintang lasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah retak $\perp \sigma_{1}$ (tegangan tarik utama maksimum).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar vektor arah tegangan utama pada komponen lalu cocokkan dengan arah retak dominan yang terlihat di permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah pipa baja tahan karat bertekanan mengalami retak melingkar penuh tepat di tepi sambungan las, sumber tegangan dominan kemungkinan berasal dari tegangan sisa pengelasan atau beban lentur/ekspansi termal aksial yang tidak tertahan, bukan semata-mata tekanan dalam fluida (<em>hoop stress</em>). Latihan: ke arah mana retak akibat <em>hoop stress</em> murni pada bejana silinder akan merambat?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 dan mengantar pembaca ke perhitungan mekanika tegangan dan $K_{ISCC}$ di Bab 9. Sumber: Jones (1996), Principles and Prevention of Corrosion; Revie & Uhlig (2008), Corrosion and Corrosion Control.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan visual langsung menuju analisis kuantitatif tegangan pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira retak SCC selalu merambat searah dengan arah tegangan tarik utama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tegangan Tarik, Tegangan Sisa, dan Ambang Intensitas Tegangan (K_ISCC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi sudut tegangan pada segitiga SCC, membedakan tegangan kerja dari tegangan sisa fabrikasi, serta memperkenalkan parameter mekanika retak linear-elastis K_ISCC sebagai batas aman perambatan retak.</p>

  <details>
  <summary><h3>A. Sumber tegangan tarik: kerja (applied) versus sisa (residual)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sumber tegangan tarik: kerja (applied) versus sisa (residual) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa banyak komponen retak SCC bahkan saat tidak sedang memikul beban kerja eksternal besar.</p>
  <h4>Poin bahasan</h4><p>Tegangan kerja (tekanan dalam fluida, berat sendiri, beban angin, ekspansi termal); tegangan sisa fabrikasi (pembentukan dingin/<em>bending/rolling</em>, pengelasan, penggerindaan kasar, pemotongan mekanis) yang nilainya bisa mendekati tegangan luluh ($\sigma_y$).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan total: $\sigma_{\text{tot}} = \sigma_{\text{applied}} + \sigma_{\text{residual}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan estimasi tegangan sisa tarik (hingga $0{,}5\text{–}1{,}0\,\sigma_y$ pada lasan tanpa perlakuan panas) saat menilai risiko SCC komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa 304 yang hanya menahan tekanan air rendah $3\,\text{bar}$ ($\sigma_{\text{hoop}} \approx 15\,\text{MPa}$) masih bisa pecah oleh klorida SCC karena tegangan sisa tarik di sekitar sambungan las dapat mencapai $>200\,\text{MPa}$! Latihan: sebutkan dua proses fabrikasi dingin yang meninggalkan tegangan sisa tarik tinggi di permukaan luar.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengukuran tegangan sisa difraksi sinar-X (XRD) berada di luar lingkup buku ini. Sumber: Jones (1996), Principles and Prevention of Corrosion; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 8E ke tegangan ambang pada Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan komponen aman dari SCC hanya karena tegangan kerja dari tekanan dalam jauh di bawah tegangan luluh bahan.</p>
  </details>
  <details>
  <summary><h3>B. Tegangan ambang (threshold stress) dan pengaruh beban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tegangan ambang (threshold stress) dan pengaruh beban dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa di bawah suatu tegangan tarik minimum tertentu, waktu gagal SCC memanjang sangat drastis.</p>
  <h4>Poin bahasan</h4><p>Kurva tegangan tarik terhadap waktu gagal (<em>stress vs time-to-failure</em>): bentuk kurva menurun dari kekuatan tarik puncak hingga mendatar pada tegangan ambang ($\sigma_{\text{th}}$); pada banyak sistem SS-klorida panas, $\sigma_{\text{th}}$ sangat rendah ($<10\text{–}30\%$ tegangan luluh).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio tegangan ambang: $\sigma_{\text{th}} / \sigma_y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengandalkan penurunan tegangan kerja desain sebagai satu-satunya cara mencegah klorida SCC pada baja 304 karena tegangan sisa kecil saja sudah cukup melampaui $\sigma_{\text{th}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji klorida panas (MgCl$_2$ mendidih $155^\circ\text{C}$), baja tahan karat 304 dapat mengalami retak pada tegangan serendah $\sim 50\text{–}70\,\text{MPa}$ (jauh di bawah tegangan luluhnya $\sim 205\,\text{MPa}$). Latihan: mengapa menurunkan ketebalan dinding atau menaikkan beban operasi mempercepat kegagalan SCC?</p>
  <h4>Batas Cakupan</h4><p>Nilai tegangan ambang sangat bergantung pada temperatur, pH, dan konsentrasi spesi kimia. Sumber: Jones (1996), Principles and Prevention of Corrosion; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9A menuju pendekatan mekanika retak pada Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor keamanan desain statis biasa ($1{,}5\text{–}2{,}0$) sebagai jaminan otomatis bebas SCC.</p>
  </details>
  <details>
  <summary><h3>C. Faktor intensitas tegangan (K_I) dan ambang K_ISCC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada faktor intensitas tegangan (k_i) dan ambang k_iscc dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan mekanika retak linear-elastis untuk menilai apakah suatu cacat/retak awal akan tumbuh akibat lingkungan korosif.</p>
  <h4>Poin bahasan</h4><p>Definisi $K_I = Y \sigma \sqrt{\pi a}$; definisi $K_{ISCC}$ (batas bawah $K_I$ di bawah mana retak SCC tidak tumbuh di lingkungan spesifik tersebut); perbandingan $K_{ISCC}$ yang jauh lebih kecil dari ketangguhan retak udara kering ($K_{IC}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$K_I = Y \sigma \sqrt{\pi a}$ ($\text{MPa}\sqrt{\text{m}}$); syarat aman: $K_I < K_{ISCC}$, atau ukuran cacat kritis $a_{\text{cr}} = \frac{1}{\pi}\left(\frac{K_{ISCC}}{Y \sigma}\right)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $K_I$ dari ukuran cacat terukur (NDT), faktor geometri $Y$, dan tegangan tarik total $\sigma$; bandingkan langsung terhadap $K_{ISCC}$ material-lingkungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu paduan memiliki $K_{ISCC} = 20\,\text{MPa}\sqrt{\text{m}}$, faktor geometri $Y = 1{,}12$, dan tegangan tarik total $\sigma = 250\,\text{MPa}$, maka kedalaman retak permukaan kritis maksimum agar tidak merambat adalah $a_{\text{cr}} = (1/\pi)[20/(1{,}12 \times 250)]^2 = 0{,}00162\,\text{m} = 1{,}62\,\text{mm}$! Latihan: hitung $a_{\text{cr}}$ bila tegangan tarik berhasil diturunkan menjadi $125\,\text{MPa}$ ($6{,}50\,\text{mm}$, naik $4\times$ lipat!).</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk kondisi regangan bidang linear-elastis pada material berkekuatan menengah-tinggi. Sumber: Jones (1996), Principles and Prevention of Corrosion; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tegangan (Bab 9A–9B) ke laju pertumbuhan retak (Bab 9D).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $K_{IC}$ udara kering sebagai batas aman pertumbuhan retak pada bejana bertekanan yang berisi lingkungan pemicu SCC.</p>
  </details>
  <details>
  <summary><h3>D. Tiga tahap kurva da/dt versus K_I</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tiga tahap kurva da/dt versus k_i dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva kinetika perambatan retak SCC untuk memperkirakan sisa umur komponen (<em>remaining life</em>).</p>
  <h4>Poin bahasan</h4><p>Tahap I ($K_I$ sedikit di atas $K_{ISCC}$, laju naik tajam terhadap $K_I$); Tahap II (dataran/<em>plateau</em> di mana $da/dt$ hampir konstan karena dikontrol laju reaksi kimia/difusi di ujung retak); Tahap III ($K_I \to K_{IC}$, kegagalan cepat mekanis).</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi waktu gagal konservatif: $t_p \approx \frac{a_f - a_0}{(da/dt)_{\text{plateau}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan laju dataran Tahap II untuk menghitung batas maksimum interval inspeksi aman sebelum retak menembus ketebalan dinding.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pipa setebal $8\,\text{mm}$ terdeteksi memiliki retak awal $2\,\text{mm}$ dengan batas bocor pada $6\,\text{mm}$ ($\Delta a = 4\,\text{mm}$), dan laju Tahap II tercatat $da/dt = 2 \times 10^{-9}\,\text{m/s}$ ($0{,}173\,\text{mm/hari}$), perkiraan sisa umur sebelum bocor hanyalah $4 / 0{,}173 \approx 23{,}1\,\text{hari}$! Latihan: hitung sisa umur bila laju Tahap II adalah $5 \times 10^{-10}\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4><p>Estimasi bersifat konservatif linear tanpa mengintegrasikan transisi Tahap I. Sumber: Jones (1996), Principles and Prevention of Corrosion; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9C untuk perencanaan inspeksi.</p>
  <h4>Kesalahan umum</h4><p>Mengira menurunkan tegangan sedikit saat retak sudah berada di Tahap II akan langsung menurunkan laju retak secara proporsional.</p>
  </details>
  <details>
  <summary><h3>E. Penghilangan tegangan sisa dan tegangan tekan permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada penghilangan tegangan sisa dan tegangan tekan permukaan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan metode mekanis dan termal untuk memutus sudut tegangan tarik pada segitiga SCC.</p>
  <h4>Poin bahasan</h4><p><em>Stress relief annealing</em> (memanaskan komponen untuk merelaksasi tegangan sisa tarik tanpa merusak struktur); <em>shot peening</em> atau <em>laser shock peening</em> (menciptakan lapisan tegangan sisa <strong>tekan</strong> tipis di permukaan luar agar retak sulit berawal).</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan permukaan kompresif ($\sigma_{\text{surf}} < 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih metode sesuai jenis paduan: pada baja karbon gunakan <em>PWHT/stress relief</em> ($600\text{–}650^\circ\text{C}$); pada baja 304 standar hindari $650^\circ\text{C}$ karena memicu sensitasi (gunakan <em>shot peening</em> atau <em>solution anneal</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Memanaskan baja tahan karat 304 standar pada suhu $620^\circ\text{C}$ untuk menghilangkan tegangan sisa justru merupakan kesalahan fatal karena suhu tersebut berada tepat di tengah zona sensitasi ($450\text{–}850^\circ\text{C}$)! Alternatif yang aman adalah menggunakan <em>shot peening</em> guna menghasilkan tegangan tekan di permukaan. Latihan: mengapa lapisan tegangan tekan permukaan efektif menahan inisiasi SCC?</p>
  <h4>Batas Cakupan</h4><p>Mitigasi lengkap lintas sudut segitiga dirangkum di Bab 16. Sumber: Jones (1996), Principles and Prevention of Corrosion; Fontana (1986), Corrosion Engineering.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar masuk ke tiga studi klasik SCC di Bab 10–12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan <em>stress relief</em> baja karbon ($620^\circ\text{C}$) secara membabi buta pada baja tahan karat 304 standar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: SCC pada Baja Tahan Karat oleh Klorida (Chloride SCC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami kasus SCC industri paling terkenal: retak klorida (Cl-SCC) pada baja tahan karat austenitik seri 300, peran suhu kritis (~60 °C), oksigen terlarut, penguapan siklik, serta cara mengatasinya dengan paduan dupleks atau nikel tinggi.</p>

  <details>
  <summary><h3>A. Empat faktor penentu chloride SCC pada baja tahan karat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada empat faktor penentu chloride scc pada baja tahan karat dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi parameter kimia dan termal utama yang memicu retak klorida pada baja tahan karat austenitik (304/316).</p>
  <h4>Poin bahasan</h4><p>(1) Konsentrasi ion klorida ($\text{Cl}^-$) — bahkan beberapa ppm bisa mengendap pekat saat terjadi penguapan; (2) suhu operasi (risiko naik tajam di atas $\sim 50\text{–}60^\circ\text{C}$); (3) keberadaan oksigen terlarut atau pengoksidasi; (4) pH rendah memperparah laju retak.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis klasik industri: $T > 50\text{–}60^\circ\text{C}$ dengan adanya $\text{Cl}^-$ dan oksigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bukan hanya konsentrasi klorida dalam air curah (<em>bulk water</em>), melainkan potensi pemekatan akibat penguapan lokal (<em>evaporative concentration</em>) di celah atau permukaan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pemanas air baja tahan karat 304 yang menampung air keran berklorida hanya $20\,\text{ppm}$ tetap dapat mengalami Cl-SCC bila terjadi pendidihan dan pengeringan berulang di permukaan pipa $90^\circ\text{C}$, yang memekatkan klorida lokal menjadi ribuan ppm. Latihan: sebutkan mengapa sistem tertutup ter-<em>deaerasi</em> (bebas oksigen) jauh lebih tahan terhadap Cl-SCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup korosi pitting suhu kamar (milik Buku 16). Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 7–9 ke studi kasus klasik pertama.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan air berklorida $<50\,\text{ppm}$ selalu aman bagi baja 304 pada suhu $100^\circ\text{C}$ tanpa memikirkan pemekatan akibat penguapan.</p>
  </details>
  <details>
  <summary><h3>B. Efek suhu kritis dan penguapan di bawah isolasi (CUI-SCC)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada efek suhu kritis dan penguapan di bawah isolasi (cui-scc) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kelembapan luar dan garam terlarut di dalam isolasi termal memicu Cl-SCC tersembunyi.</p>
  <h4>Poin bahasan</h4><p>Air hujan/kondensasi menembus jaket aluminium isolasi pipa panas ($60\text{–}175^\circ\text{C}$), melarutkan klorida dari debu pesisir atau isolasi tua, lalu menguap di permukaan pipa 304/316 meninggalkan kerak garam pekat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu kritis CUI-SCC baja tahan karat: $50\text{–}175^\circ\text{C}$ (puncak terganas $80\text{–}120^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Spesifikasikan material isolasi bebas klorida terlarut (<em>low-chloride insulation</em>), pelapis penghalang (<em>coating</em>) sesuai praktik industri di bawah isolasi, dan sistem penyegelan jaket rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di kilang pesisir tropis Indonesia, pipa uap baja tahan karat 316L bersuhu $100^\circ\text{C}$ di bawah isolasi basah dapat pecah oleh Cl-SCC dalam $1\text{–}3\,\text{tahun}$ akibat penumpukan garam laut yang tertiup angin lalu menguap berulang di permukaan pipa. Latihan: mengapa pipa bersuhu sangat tinggi ($>250^\circ\text{C}$) cenderung lebih rendah risiko CUI-SCC dibanding pipa bersuhu $95^\circ\text{C}$?</p>
  <h4>Batas Cakupan</h4><p>Tata cara pemasangan jaket insulasi pabrik dirujuk ke panduan mekanikal terkait. Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A dengan risiko tersembunyi utama di industri proses.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja 316L tahan terhadap Cl-SCC di bawah isolasi basah; tambahan Mo pada 316L hanya menolong pitting, bukan kebal Cl-SCC.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa 316L tetap rentan terhadap Cl-SCC dibanding 304L</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada mengapa 316l tetap rentan terhadap cl-scc dibanding 304l dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan salah tafsir umum bahwa menaikkan kelas dari 304L ke 316L otomatis mengatasi retak klorida.</p>
  <h4>Poin bahasan</h4><p>Molibdenum ($2\text{–}3\%$) pada 316L sangat meningkatkan ketahanan terhadap <em>pitting</em> dan korosi celah, tetapi hanya sedikit menaikkan ketahanan terhadap perambatan retak Cl-SCC karena kadar nikelnya masih berada di kisaran terburuk ($8\text{–}12\%$ Ni).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva Copson (pengaruh kadar nikel terhadap waktu gagal SCC di MgCl$_2$ mendidih): titik paling rentan justru berada tepat pada $8\text{–}12\%$ Ni!</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengganti 304L dengan 316L untuk menyelesaikan kegagalan Cl-SCC; beralihlah ke baja tahan karat dupleks ($2205$), feritik bebas nikel, atau paduan nikel tinggi ($>40\%$ Ni).</p>
  <h4>Contoh &amp; latihan</h4><p>Menurut kurva klasik Copson, paduan Fe-Cr-Ni dengan kadar nikel $8\text{–}12\%$ (tepat di mana AISI 304 dan 316 berada) memiliki waktu gagal Cl-SCC terpendek. Ketahanan melonjak tajam saat nikel diturunkan mendekati $0\%$ (feritik) atau dinaikkan di atas $35\text{–}45\%$ (Alloy 825 / Inconel 625). Latihan: sebutkan perbedaan ketahanan pitting vs Cl-SCC antara 304L dan 316L.</p>
  <h4>Batas Cakupan</h4><p>Detail metalurgi paduan dupleks dan superaustenitik dibahas lebih mendalam pada Buku 19. Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 10A–10B menuju solusi paduan tahan SCC di Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Memilih 316L sebagai solusi 'pasti aman' untuk mengatasi retak Cl-SCC pada komponen 304L yang pecah.</p>
  </details>
  <details>
  <summary><h3>D. Alternatif paduan tahan Cl-SCC: dupleks, feritik, dan nikel tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada alternatif paduan tahan cl-scc: dupleks, feritik, dan nikel tinggi dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan opsi penggantian material yang terbukti efektif memutus sudut kerentanan material pada segitiga Cl-SCC.</p>
  <h4>Poin bahasan</h4><p>Baja tahan karat <strong>dupleks</strong> (mis. 2205: struktur $50\%$ ferit + $50\%$ austenit, batas suhu Cl-SCC naik jauh di atas $100\text{–}150^\circ\text{C}$); baja tahan karat <strong>feritik</strong> (430/444, nyaris bebas Ni, sangat tahan Cl-SCC); <strong>paduan nikel tinggi</strong> (Alloy 825, 625, C-276) dan <strong>titanium</strong> untuk lingkungan sangat agresif.</p>
  <h4>Definisi &amp; notasi</h4><p>Peringkat ketahanan Cl-SCC relatif: 304/316 ($<$), dupleks 2205 ($\ll$), superdupleks 2507 / Alloy 825 ($\ll$), paduan Ni tinggi / Ti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tingkat keparahan klorida dan suhu terhadap anggaran material untuk memilih lompatan kelas paduan paling ekonomis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penukar kalor air pendingin payau bersuhu $75^\circ\text{C}$, mengganti tabung 316L yang berulang kali retak dengan baja tahan karat dupleks 2205 biasanya memberi lompatan ketahanan Cl-SCC yang besar dengan kenaikan harga jauh lebih rendah dibanding langsung memakai titanium. Latihan: mengapa fasa ferit di dalam baja dupleks mampu menghambat laju rambat retak Cl-SCC?</p>
  <h4>Batas Cakupan</h4><p>Aspek ketangguhan impak suhu rendah dan batas pengelasan dupleks dibahas pada Buku 19. Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10C ke protokol uji standar ASTM G36 di Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas suhu atas baja dupleks (~$300^\circ\text{C}$ karena penggetasan $475^\circ\text{C}$) saat memilihnya untuk proses suhu sangat tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian standar cepat dengan larutan MgCl2 mendidih (ASTM G36)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengujian standar cepat dengan larutan mgcl2 mendidih (astm g36) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep uji laboratorium dipercepat untuk memeringkat ketahanan paduan terhadap Cl-SCC.</p>
  <h4>Poin bahasan</h4><p>Penggunaan larutan $45\%$ MgCl$_2$ mendidih pada suhu terkendali $143\text{–}155^\circ\text{C}$ menggunakan spesimen bertegangan (seperti <em>U-bend</em> ASTM G30); hasil dicatat sebagai waktu hingga muncul retak pertama atau patah.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar rujukan: ASTM G36-94(2018); alternatif lebih ringan untuk paduan nikel lebih tinggi: ASTM G123 (larutan NaCl asam mendidih).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ASTM G36 untuk <strong>memeringkat</strong> ketahanan relatif antar-paduan, bukan untuk memprediksi langsung umur pakai tahunan di air tawar nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji ASTM G36 ($155^\circ\text{C}$), spesimen <em>U-bend</em> AISI 304L umumnya mengalami retak tembus hanya dalam hitungan jam ($2\text{–}10\,\text{jam}$), sedangkan baja tahan karat dupleks atau paduan nikel tinggi dapat bertahan jauh lebih lama atau bebas retak hingga ratusan jam. Latihan: sebutkan mengapa spesimen <em>U-bend</em> tidak boleh dianggap mewakili laju retak pipa bersuhu $40^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan pembandingan lengkap berbagai metode uji SCC dirangkum di Bab 13. Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D ke standar pengujian ASTM G36.</p>
  <h4>Kesalahan umum</h4><p>Menolak baja tahan karat untuk aplikasi kolam renang $30^\circ\text{C}$ hanya karena sampel gagal dalam $4\,\text{jam}$ di MgCl$_2$ mendidih $155^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan pengendalian Cl-SCC di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan pengendalian cl-scc di lapangan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan tindakan langsung bagi insinyur operasi yang menghadapi risiko Cl-SCC pada sistem eksisting.</p>
  <h4>Poin bahasan</h4><p>Pilihan: (1) turunkan suhu permukaan di bawah $50^\circ\text{C}$; (2) hilangkan sumber klorida atau cegah penguapan siklik; (3) keluarkan oksigen terlarut pada sistem tertutup; (4) ganti material ke dupleks/nikel tinggi; (5) beri lapisan pelindung di bawah isolasi termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan tiga lapis: kendali lingkungan + kendali tegangan + pemilihan material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi biaya tiap opsi sebelum melakukan penggantian seluruh jaringan pipa pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah tangki 304L berada di ruang tertutup dengan suhu air $65^\circ\text{C}$ dan kadar Cl$^-$ $80\,\text{ppm}$, tindakan paling hemat biaya bila tidak dapat mengganti tangki adalah menjaga suhu di bawah $50^\circ\text{C}$ dan menghilangkan celah penguapan garam di zona garis air. Latihan: sebutkan satu cara efektif menurunkan risiko CUI-SCC pada pipa berisolasi tanpa mengganti pipa 316L.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus Cl-SCC (Bab 10) sebelum beralih ke kuningan-amonia (Bab 11). Sumber: ASTM G36-94(2018); Fontana (1986), Corrosion Engineering; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan jelas menuju Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan cat tipis biasa di bagian luar pipa panas tanpa memeriksa apakah cat tahan suhu tinggi dan tidak terkelupas saat terkena air lembap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Season Cracking pada Kuningan oleh Amonia (Cu–Zn / NH3)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas studi kasus SCC tertua dalam sejarah teknik: retak musiman (season cracking) pada selongsong peluru dan komponen kuningan (paduan Cu-Zn) akibat interaksi tegangan sisa pembentukan dingin dan uap amonia lembap.</p>

  <details>
  <summary><h3>A. Sejarah dan mekanisme kimia kuningan–amonia</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sejarah dan mekanisme kimia kuningan–amonia dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sedikit uap amonia dan kelembapan dapat membelah kuningan yang tampak kuat di udara biasa.</p>
  <h4>Poin bahasan</h4><p>Asal istilah <em>season cracking</em> (retak pada selongsong peluru kuningan di India saat musim hujan); pembentukan kompleks larut $\text{Cu(NH}_3)_4^{2+}$ yang mencegah pembentukan film pelindung; peran oksigen dan uap air terembun.</p>
  <h4>Definisi &amp; notasi</h4><p>Kandungan seng (Zn): kuningan ber-Zn tinggi ($>15\text{–}20\%$, seperti <em>cartridge brass</em> $70\text{Cu–}30\text{Zn}$) jauh lebih rentan dibanding tembaga murni atau <em>red brass</em> ($<15\%$ Zn).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi sumber amonia tersembunyi di sekitar komponen kuningan: kotoran ternak, pupuk, bahan pembersih kaca beramonia, cairan deteksi kebocoran gas (LDF), serta dekomposisi mikroba.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup pengatur tekanan gas atau mur konektor dari kuningan $70/30$ yang diuji kebocoran memakai larutan sabun beramonia lalu dibiarkan lembap dapat mengalami retak pecah hanya dalam hitungan hari akibat tegangan sisa pengencangan ulir. Latihan: sebutkan batas praktis kadar seng pada kuningan agar lebih tahan terhadap <em>season cracking</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas korosi <em>dezincification</em> kuningan dalam air laut (lihat Buku 16). Sumber: Fontana (1986), Corrosion Engineering; ASTM G37 (Mattsson's Solution); ASTM G186 (2021).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10F ke studi kasus klasik kedua.</p>
  <h4>Kesalahan umum</h4><p>Mengira amonia murni kering tanpa kelembapan adalah penyebab utama; film air tipis beroksigen dengan jejak amonia justru jauh lebih ganas.</p>
  </details>
  <details>
  <summary><h3>B. Peran tegangan sisa pembentukan dingin pada selongsong dan pipa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran tegangan sisa pembentukan dingin pada selongsong dan pipa dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana proses tarik dalam (<em>deep drawing</em>) dan pemelaran ujung pipa meninggalkan tegangan tarik melingkar besar.</p>
  <h4>Poin bahasan</h4><p>Selongsong peluru, tabung penukar kalor yang dirol (<em>tube expansion</em>), dan mur kuningan berulir menyimpan tegangan sisa tinggi di dekat tegangan luluh; retak berjalan sejajar sumbu atau membelah sepanjang ulir.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah retak tegak lurus terhadap tegangan sisa melingkar (<em>hoop stress</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai seluruh komponen kuningan hasil pembentukan dingin yang tidak pernah diberi perlakuan panas pelepas tegangan (<em>stress relief anneal</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ujung pipa kondensor kuningan yang dikembangkan secara mekanis (<em>rolling</em>) ke pelat tabung, tegangan sisa tarik lokal menjadi lokasi pertama timbulnya retak longitudinal bila terkena jejak amina atau amonia dalam air pendingin. Latihan: mengapa komponen kuningan cor tanpa pengerjaan dingin jarang mengalami <em>season cracking</em> secepat pipa tarik dingin?</p>
  <h4>Batas Cakupan</h4><p>Analisis mekanika proses <em>deep drawing</em> berada di rumpun Manufaktur. Sumber: Fontana (1986), Corrosion Engineering; ASTM G37 (Mattsson's Solution); ASTM G186 (2021).</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9A dalam kasus nyata kuningan.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan mur konektor kuningan secara berlebihan (<em>over-torque</em>) dengan anggapan semakin kencang semakin aman dari kebocoran.</p>
  </details>
  <details>
  <summary><h3>C. Morfologi intergranular versus transgranular pada kuningan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada morfologi intergranular versus transgranular pada kuningan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pengaruh pH larutan amonia terhadap perubahan jalur retak pada kuningan $70/30$.</p>
  <h4>Poin bahasan</h4><p>Pada pH mendekati netral ($\text{pH } \approx 7{,}2$, larutan Mattsson): pembentukan lapisan hitam $\text{Cu}_2\text{O}$ menghasilkan retak <strong>intergranular</strong> cepat; pada pH sangat tinggi ($>10$) atau rendah: retak cenderung beralih ke <strong>transgranular</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar uji Mattsson's Solution: $\text{pH } = 7{,}2$ (ASTM G37).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pemeriksaan mikroskop struktur patahan untuk membedakan pengaruh pH lingkungan saat menyelidiki kegagalan komponen kuningan.</p>
  <h4>Contoh &amp; latihan</h4><p>Eksperimen klasik dengan larutan Mattsson (ASTM G37) membuktikan bahwa spesimen kuningan $70/30$ yang sama bisa gagal secara intergranular tajam pada $\text{pH } 7{,}2$, karena lapisan tipis $\text{Cu}_2\text{O}$ yang pecah lokal di batas butir mempercepat disolusi anodik. Latihan: sebutkan perbedaan kondisi pH antara pengujian larutan Mattsson dan larutan amonia encer basa kuat.</p>
  <h4>Batas Cakupan</h4><p>Rincian preparasi kimia larutan uji dirangkum pada ASTM G37. Sumber: Fontana (1986), Corrosion Engineering; ASTM G37 (Mattsson's Solution); ASTM G186 (2021).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8A–8B dengan sistem Cu-Zn.</p>
  <h4>Kesalahan umum</h4><p>Menganggap retak pada kuningan akibat amonia selalu bersifat transgranular seperti Cl-SCC pada baja 304.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan: stress relief anneal dan penggantian material</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pencegahan: stress relief anneal dan penggantian material dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah efektif memutus sudut tegangan dan material pada segitiga <em>season cracking</em>.</p>
  <h4>Poin bahasan</h4><p><em>Stress relief annealing</em> kuningan pada suhu rendah ($250\text{–}300^\circ\text{C}$ selama $30\text{–}60\,\text{menit}$) untuk merelaksasi tegangan sisa tanpa melunakkan kekuatan tarik (tidak terjadi rekristalisasi); penggantian ke <em>red brass</em> ($<15\%$ Zn), <em>cupronickel</em> ($90\text{Cu–}10\text{Ni}$), atau baja tahan karat; pelarangan cairan pembersih/detektor bocor beramonia.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <em>stress relief</em> kuningan: $250\text{–}300^\circ\text{C}$ (di bawah suhu rekristalisasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan uji detektor kebocoran bebas amonia sesuai standar ASTM G186 pada seluruh katup dan konektor kuningan sistem gas bertekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komponen kuningan $70/30$, pemanasan pelepas tegangan $275^\circ\text{C}$ selama $1\,\text{jam}$ cukup menurunkan tegangan sisa tarik hingga aman sambil mempertahankan kekerasan hasil pengerjaan dingin. Latihan: sebutkan satu material pengganti kuningan yang cocok untuk tabung kondensor air laut berisiko amina/amonia.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur pengujian ultrasonik mur katup. Sumber: Fontana (1986), Corrosion Engineering; ASTM G37 (Mattsson's Solution); ASTM G186 (2021).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11A–11C sebelum beralih ke uji ASTM G37 dan G186 di Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan kuningan pada suhu $>500^\circ\text{C}$ untuk <em>stress relief</em> yang justru membuat logam melunak penuh (<em>full anneal</em>) dan kehilangan kekuatan desain.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian standar ASTM G37 (Mattsson) dan ASTM G186</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengujian standar astm g37 (mattsson) dan astm g186 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami dua standar ASTM khusus untuk mengevaluasi kerentanan SCC paduan tembaga-seng.</p>
  <h4>Poin bahasan</h4><p>ASTM G37 (larutan Mattsson pH $7{,}2$ untuk uji laboratorium dipercepat kuningan); ASTM G186-05(2021) (metode uji khusus menentukan apakah cairan pendeteksi kebocoran gas/LDF dapat memicu SCC pada katup dan konektor kuningan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan resmi: ASTM G37 dan ASTM G186-05(2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Minta sertifikat kepatuhan ASTM G186 bagi setiap bahan kimia semprotan uji kebocoran gas yang digunakan pada instalasi pipa kuningan.</p>
  <h4>Contoh &amp; latihan</h4><p>Cairan uji kebocoran sabun rumah tangga yang mengandung surfaktan berbasis amina dapat terlihat aman, namun jika diuji memakai ASTM G186 pada konektor kuningan bertegangan dapat memicu retak rambut yang membahayakan instalasi gas LPG/kompresi. Latihan: sebutkan tujuan praktis mengapa ASTM G186 dibuat terpisah dari ASTM G37.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus kuningan-amonia (Bab 11) menuju SCC baja karbon di Bab 12. Sumber: Fontana (1986), Corrosion Engineering; ASTM G37 (Mattsson's Solution); ASTM G186 (2021).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju SCC baja karbon pada industri pipa dan kimia.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan air sabun biasa tanpa sertifikasi bebas amina/amonia untuk mendeteksi kebocoran pada sambungan kuningan sistem gas bertekanan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: SCC pada Baja Karbon: Kaustik, High-pH, dan Near-Neutral pH</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga jenis SCC paling kritis pada baja karbon dan baja paduan rendah—retak kaustik (caustic embrittlement) di ketel/pabrik kimia, serta high-pH dan near-neutral pH SCC pada pipa transmisi gas terkubur.</p>

  <details>
  <summary><h3>A. Caustic SCC (caustic embrittlement) pada baja karbon</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada caustic scc (caustic embrittlement) pada baja karbon dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami penyebab retak antarbutir pada bejana tekan dan pipa baja karbon dalam larutan basa kuat (NaOH/KOH) panas.</p>
  <h4>Poin bahasan</h4><p>Persyaratan klasik: konsentrasi basa pekat (dapat terbentuk akibat penguapan lokal di celah sambungan/boiler), suhu $>50\text{–}60^\circ\text{C}$ (makin ganas di atas $80\text{–}100^\circ\text{C}$), dan tegangan sisa las tanpa PWHT.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalur retak: dominan <strong>intergranular</strong> (IGSCC) pada baja karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva batas keselamatan kaustik (<em>caustic service chart</em> NACE): tentukan apakah baja karbon wajib di-<em>stress relief</em> (PWHT) atau harus diganti paduan nikel berdasarkan kombinasi suhu dan $\%$ berat NaOH.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa baja karbon pembawa larutan NaOH $20\%$ bersuhu $85^\circ\text{C}$ tanpa perlakuan panas pasca-las (PWHT), tegangan sisa pengelasan dapat memicu kebocoran retak kaustik antarbutir hanya dalam beberapa bulan operasi. Latihan: sebutkan dua cara utama memutus segitiga risiko <em>caustic embrittlement</em> pada bejana tekan baja karbon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail desain bejana tekan ASME Section VIII Div. 1. Sumber: NACE / MontiPower (2026), SCC in Industrial Steels; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 11E ke dua jenis SCC utama pada pipa baja terkubur di Bab 12B–12C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap larutan basa (NaOH) selalu bersifat 'aman dan melindungi baja karbon dari karat' pada semua suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. High-pH SCC (classical SCC) pada pipa terkubur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada high-ph scc (classical scc) pada pipa terkubur dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme retak intergranular pada pipa transmisi gas/minyak baja karbon akibat lapisan pelindung (<em>coating</em>) yang terkelupas.</p>
  <h4>Poin bahasan</h4><p>Terbentuknya larutan karbonat-bikarbonat pekat ber-pH tinggi ($\text{pH} > 9$) di bawah <em>coating</em> yang terkelupas saat proteksi katodik (CP) menghasilkan ion $\text{OH}^-$ yang bereaksi dengan CO$_2$ tanah; sangat peka suhu sehingga banyak ditemukan di bagian hilir stasiun kompresor gas yang lebih hangat.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang pH lingkungan: $>9$; morfologi: <strong>intergranular</strong> dalam koloni retak (<em>crack colonies</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan daya lekat lapisan <em>coating</em> baik dan cegah suhu operasi pipa hilir kompresor terlalu tinggi tanpa pemeriksaan berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pipa gas bertekanan tinggi yang terletak tepat setelah stasiun kompresor (suhu pipa $40\text{–}55^\circ\text{C}$), kombinasi panas, <em>disbonded coating</em>, dan arus CP membentuk lingkungan karbonat ber-pH $>9$ yang memicu koloni retak intergranular halus hingga berujung pecah memanjang. Latihan: sebutkan mengapa <em>high-pH SCC</em> paling banyak dijumpai di bagian hilir stasiun kompresor.</p>
  <h4>Batas Cakupan</h4><p>Detail sistem arus tanding proteksi katodik (ICCP) berada di rumpun proteksi katodik. Sumber: NACE / MontiPower (2026), SCC in Industrial Steels; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 12A menuju varian pH hampir netral di Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengira arus proteksi katodik selalu mencegah seluruh bentuk SCC; pada pH tinggi justru mendorong reaksi pembentuk karbonat bila <em>coating</em> terkelupas.</p>
  </details>
  <details>
  <summary><h3>C. Near-neutral pH SCC (NNpH SCC) pada pipa terkubur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada near-neutral ph scc (nnph scc) pada pipa terkubur dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan mekanisme retak transgranular ber-pH hampir netral yang muncul saat proteksi katodik terhalang lapisan pelindung.</p>
  <h4>Poin bahasan</h4><p>Terjadi pada $\text{pH } 5{,}5\text{–}7{,}5$ akibat gas CO$_2$ terlarut dalam air tanah encer yang terjebak di bawah <em>coating</em> terkelupas yang menyekat arus proteksi katodik (<em>CP shielding</em>, misalnya pita <em>tape wrap</em> lama); morfologi dominan <strong>transgranular</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang pH: $5{,}5\text{–}7{,}5$; morfologi: <strong>transgranular</strong> berkoloni pada badan pipa maupun dekat las memanjang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti pelapis bertipe <em>shielding</em> (yang menghalangi arus CP bila terkelupas) dengan pelapis terikat erat yang tembus arus CP bila rusak (seperti FBE/<em>Fusion Bonded Epoxy</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari <em>high-pH SCC</em> yang bergantung pada suhu hangat, NNpH SCC dapat terjadi pada suhu tanah sejuk di sepanjang badan pipa transmisi gas yang dibungkus <em>tape wrap</em> lama yang terkelupas dan memerangkap air tanah ber-CO$_2$. Latihan: sebutkan dua perbedaan utama antara <em>high-pH SCC</em> dan <em>near-neutral pH SCC</em> (pH dan morfologi).</p>
  <h4>Batas Cakupan</h4><p>Metode inspeksi <em>in-line inspection</em> (smart pigging) dibahas pada manajemen integritas pipa. Sumber: NACE / MontiPower (2026), SCC in Industrial Steels; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan Bab 12B–12C untuk pemahaman lengkap SCC pipa.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pH air tanah yang netral ($\text{pH } 6{,}5$) berarti tidak mungkin terjadi SCC pada pipa baja karbon.</p>
  </details>
  <details>
  <summary><h3>D. Peran perlakuan panas pasca-las (PWHT) pada baja karbon</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran perlakuan panas pasca-las (pwht) pada baja karbon dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa PWHT pada suhu $600\text{–}650^\circ\text{C}$ sangat efektif menekan SCC kaustik dan nitrat pada baja karbon.</p>
  <h4>Poin bahasan</h4><p>Berbeda dengan baja tahan karat 304 (di mana $620^\circ\text{C}$ memicu sensitasi fatal), pada baja karbon suhu $600\text{–}650^\circ\text{C}$ aman merelaksasi tegangan sisa tarik lasan hingga di bawah ambang retak kaustik serta melunakkan zona keras HAZ.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu PWHT baja karbon tipikal: $595\text{–}650^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib jadwalkan PWHT sebelum komponen baja karbon dioperasikan di lingkungan kaustik panas, nitrat, atau layanan gas asam (H$_2$S).</p>
  <h4>Contoh &amp; latihan</h4><p>Bejana tekan baja karbon pembawa NaOH $30\%$ bersuhu $70^\circ\text{C}$ yang menjalani PWHT penuh pada $620^\circ\text{C}$ dapat bertahan bertahun-tahun tanpa retak, sementara bejana serupa tanpa PWHT bisa retak dalam hitungan bulan. Latihan: mengapa PWHT $620^\circ\text{C}$ aman bagi baja karbon namun berbahaya bagi baja tahan karat 304 standar?</p>
  <h4>Batas Cakupan</h4><p>Parameter waktu tahan PWHT mengikuti kode ASME Section VIII Div. 1. Sumber: NACE / MontiPower (2026), SCC in Industrial Steels; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9E dan Bab 12A secara kontras langsung.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan PWHT pada perbaikan las tambal pipa layanan kaustik panas demi mempercepat waktu <em>restart</em> pabrik.</p>
  </details>
  <details>
  <summary><h3>E. SCC baja karbon oleh nitrat dan amonia anhidrat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada scc baja karbon oleh nitrat dan amonia anhidrat dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan secara ringkas dua lingkungan industri tambahan yang memicu retak spesifik pada baja karbon.</p>
  <h4>Poin bahasan</h4><p>Larutan nitrat panas (pupuk, garam nitrat): memicu IGSCC cepat pada baja karbon bertegangan sisa; amonia anhidrat (NH$_3$ cair beroksigen tanpa air): memicu retak SCC pada tangki bola baja karbon berkekuatan tinggi (air $0{,}2\%$ ditambahkan sebagai inhibitor).</p>
  <h4>Definisi &amp; notasi</h4><p>Inhibitor praktis amonia anhidrat: penambahan air $\ge 0{,}2\%$ berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kemurnian gas/cairan amonia anhidrat dan kandungan oksigen sebelum menyimpan pada tangki baja karbon bertekanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ironi penting pada industri pupuk: amonia anhidrat yang <em>terlalu kering dan murni</em> justru memicu SCC pada baja karbon apabila tercampur sedikit oksigen udara; menambahkan sedikit air ($\sim 0{,}2\%$) membantu memulihkan lapisan oksida pelindung dan mencegah retak. Latihan: sebutkan mengapa <em>stress relief</em> (PWHT) tetap wajib untuk tangki bola amonia anhidrat baru.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh tiga studi klasik SCC (Bab 10–12) menuju metode pengujian standar Bab 13. Sumber: NACE / MontiPower (2026), SCC in Industrial Steels; Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semakin kering suatu cairan amonia anhidrat, semakin aman terhadap risiko SCC baja karbon.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pengujian Kerentanan SCC (ASTM G36, G37, G30, dan SSRT G129)</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum empat metode dan standar pengujian utama untuk mengevaluasi ketahanan logam terhadap SCC di laboratorium: spesimen tegangan tetap U-bend (ASTM G30), media agresif spesifik (G36, G37), serta Slow Strain Rate Testing (ASTM G129).</p>

  <details>
  <summary><h3>A. Pembuatan spesimen tegangan tetap U-bend (ASTM G30)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pembuatan spesimen tegangan tetap u-bend (astm g30) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri spesimen tekuk berbentuk U yang paling populer untuk uji penyaringan cepat SCC di laboratorium.</p>
  <h4>Poin bahasan</h4><p>Pelat strip dibengkokkan $180^\circ$ lalu diikat baut agar menyimpan regangan elastis dan plastis tinggi di puncak lengkungan; pilihan baut harus terisolasi elektrikal (keramik/PTFE) atau sejenis untuk mencegah korosi galvanik palsu.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi regangan permukaan luar lengkungan: $\varepsilon \approx \frac{t}{2 R}$, dengan $t$ tebal pelat dan $R$ jari-jari tekuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung regangan permukaan luar spesimen U-bend lalu pastikan baut pengikat terisolasi agar tidak memicu efek galvanik yang mengacaukan hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat baja tahan karat setebal $t = 2\,\text{mm}$ yang dibengkokkan dengan jari-jari tengah $R = 10\,\text{mm}$ mengalami regangan luar sekitar $\varepsilon \approx 2 / (2 \times 10) = 0{,}10$ ($10\%$), jauh melampaui batas luluh sehingga menciptakan kondisi uji sangat ketat. Latihan: hitung regangan permukaan luar bila tebal pelat diperbesar menjadi $4\,\text{mm}$ pada jari-jari tekuk sama.</p>
  <h4>Batas Cakupan</h4><p>Standar rujukan resmi: ASTM G30-22. Sumber: ASTM G36-94(2018); ASTM G30-22; ASTM G37; ASTM G129.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 10E dan 11E menuju perbandingan media uji agresif pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan baut baja karbon biasa langsung menempel pada U-bend baja tahan karat sehingga spesimen justru rusak oleh korosi galvanik atau karat baut.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan media uji: ASTM G36, G123, dan G37</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbandingan media uji: astm g36, g123, dan g37 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih larutan uji dipercepat yang tepat sesuai jenis paduan yang dievaluasi.</p>
  <h4>Poin bahasan</h4><p>ASTM G36 (MgCl$_2$ mendidih $143\text{–}155^\circ\text{C}$ untuk penyaringan cepat baja tahan karat); ASTM G123 (NaCl asam mendidih, lebih ringan namun realistis untuk membedakan paduan Ni menengah/dupleks); ASTM G37 (larutan Mattsson $\text{pH } 7{,}2$ untuk paduan Cu-Zn).</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter kendali: suhu didih konstan, refluks uap agar konsentrasi tidak naik, dan pemantauan retak berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cocokkan jenis media uji terhadap paduan dan tujuan (peringkat cepat vs simulasi mendekati layanan nyata).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pengembangan baja tahan karat superaustenitik dan dupleks, uji MgCl$_2$ mendidih ASTM G36 sering kali terlalu ganas (tidak mencerminkan air payau/laut nyata), sehingga banyak laboratorium beralih ke ASTM G123 agar perbedaan kinerja antar-paduan lebih terukur. Latihan: sebutkan media uji standar untuk mengevaluasi ketahanan SCC mur kuningan terhadap amonia.</p>
  <h4>Batas Cakupan</h4><p>Pengujian khusus lingkungan H$_2$S mengikuti NACE TM0177 / ISO 15156 (disinggung di Bab 15). Sumber: ASTM G36-94(2018); ASTM G30-22; ASTM G37; ASTM G129.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13A menuju uji regangan lambat di Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan uji ASTM G36 tanpa kondensor refluks sehingga air menguap dan suhu didih MgCl$_2$ melampaui $155^\circ\text{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Slow Strain Rate Testing (SSRT — ASTM G129)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada slow strain rate testing (ssrt — astm g129) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami uji tarik super lambat yang mampu mengungkap kerentanan SCC dalam hitungan hari bahkan pada lingkungan yang tidak mudah meretakkan spesimen statis.</p>
  <h4>Poin bahasan</h4><p>Spesimen tarik diregangkan terus-menerus pada laju regangan sangat lambat ($10^{-7}$ hingga $10^{-5}\,\text{s}^{-1}$) sambil terendam larutan uji; perbandingan hasil di lingkungan korosif terhadap lingkungan inert (udara kering/gas argon).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks kerentanan SCC: rasio waktu gagal ($\text{TTF}_r = t_{f,\text{env}} / t_{f,\text{inert}}$) dan rasio reduksi luas ($\text{RA}_r = \text{RA}_{\text{env}} / \text{RA}_{\text{inert}}$); nilai $<0{,}8$ menandakan kerentanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan uji kontrol di udara/argon dan uji di larutan korosif pada laju regangan sama, lalu hitung rasio penurunan keuletan dan periksa patahan di mikroskop.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika spesimen uji baja tahan karat mengalami reduksi luas penampang $\text{RA} = 65\%$ di gas argon (ulet penuh), tetapi turun menjadi $\text{RA} = 32\%$ saat ditarik lambat di larutan klorida $90^\circ\text{C}$, maka rasio $\text{RA}_r = 32/65 = 0{,}49$—menunjukkan kerentanan SCC yang jelas! Latihan: berapa lama waktu untuk mencapai regangan $10\%$ ($0{,}10$) bila laju regangan SSRT adalah $10^{-6}\,\text{s}^{-1}$ ($100.000\,\text{detik} \approx 27{,}8\,\text{jam}$)?</p>
  <h4>Batas Cakupan</h4><p>SSRT adalah uji dipercepat untuk penyaringan; tidak otomatis memberikan nilai $K_{ISCC}$. Sumber: ASTM G36-94(2018); ASTM G30-22; ASTM G37; ASTM G129.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13A–13B menuju uji mekanika retak Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Menarik spesimen uji terlalu cepat (mis. $10^{-2}\,\text{s}^{-1}$ seperti uji tarik biasa) sehingga laju deformasi melampaui laju reaksi korosi dan SCC gagal terdeteksi.</p>
  </details>
  <details>
  <summary><h3>D. Spesimen pra-retak mekanika retak (DCB / WOL / CT)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada spesimen pra-retak mekanika retak (dcb / wol / ct) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami konsep pengujian menggunakan spesimen yang sudah diberi retak tajam awal untuk mengukur langsung nilai $K_{ISCC}$ dan $da/dt$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan spesimen <em>Double Cantilever Beam</em> (DCB), <em>Wedge-Open Loaded</em> (WOL), atau <em>Compact Tension</em> (CT) yang telah diberi retak lelah awal (<em>fatigue pre-crack</em>) lalu diberi beban konstan dalam media uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter keluaran langsung: nilai ambang $K_{ISCC}$ ($\text{MPa}\sqrt{\text{m}}$) dan kurva $da/dt$ vs $K_I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat panjang retak terhadap waktu selama perendaman panjang; jika retak berhenti merambat pada nilai $K_I$ tertentu, nilai tersebut mendekati $K_{ISCC}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Keunggulan spesimen ber-retak awal (seperti DCB) dibanding <em>U-bend</em> biasa adalah ia melewati tahap inkubasi pembentukan <em>pit</em> permukaan sehingga langsung mengukur ketahanan bahan terhadap perambatan retak tajam (Bab 9C–9D). Latihan: sebutkan perbedaan output utama antara uji U-bend ASTM G30 dan uji spesimen DCB.</p>
  <h4>Batas Cakupan</h4><p>Prosedur rinci pemesinan spesimen CT/DCB berada di standar mekanika retak ASTM E1681. Sumber: ASTM G36-94(2018); ASTM G30-22; ASTM G37; ASTM G129.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung teori $K_{ISCC}$ Bab 9C ke eksperimen laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan spesimen takik tumpul hasil gergaji biasa tanpa <em>fatigue pre-crack</em> saat mengukur $K_{ISCC}$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan memilih metode uji SCC dan menghindari salah tafsir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan memilih metode uji scc dan menghindari salah tafsir dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkasan empat metode uji SCC (U-bend, G36/G37, SSRT G129, DCB/CT) agar pengguna tidak salah menafsirkan hasil laboratorium.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kecepatan, biaya, keluaran (lulus/gagal vs kuantitatif $K_{ISCC}$), dan tingkat kemiripan terhadap kondisi lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan emas: hasil uji dipercepat wajib disertai catatan kondisi suhu, konsentrasi, pH, dan laju regangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih U-bend untuk penyaringan murah banyak kandidat; SSRT untuk deteksi cepat kerentanan material baru; DCB/CT untuk data kuantitatif batas cacat desain bejana kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tim rekayasa memilih 10 kandidat paduan memakai U-bend ASTM G30, menyaring 3 kandidat terbaik dengan SSRT ASTM G129 pada suhu operasi nyata, lalu memvalidasi $K_{ISCC}$ kandidat pemenang dengan spesimen DCB. Latihan: sebutkan risiko memakai hasil uji dipercepat tanpa mencantumkan uji kontrol inert (argon/udara).</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian pengujian SCC (Bab 13) dan mengantar masuk ke pengantar <em>Hydrogen Embrittlement</em> (Bab 14). Sumber: ASTM G36-94(2018); ASTM G30-22; ASTM G37; ASTM G129.</p>
  <h4>Keterkaitan</h4><p>Berpindah dari retak anodik SCC menuju penggetasan katodik oleh hidrogen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu spesimen lolos uji $72\,\text{jam}$ otomatis menjamin bebas SCC selama $30\,\text{tahun}$ operasi lapangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pengantar Hydrogen Embrittlement (HE): Mekanisme dan Sumber Hidrogen</h2></summary>

<p><strong>Catatan:</strong> Bab ini memberikan pengantar tingkat mekanisme mengenai penggetasan hidrogen (hydrogen embrittlement/HE) di luar retak dingin HAZ pengelasan (yang menjadi bahasan khusus Buku 32 Material dan Metalurgi).</p>

  <details>
  <summary><h3>A. Pengertian hydrogen embrittlement dan sifat unik atom hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada pengertian hydrogen embrittlement dan sifat unik atom hidrogen dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa atom hidrogen ($\text{H}^0$) yang berukuran sangat kecil mampu menyusup cepat ke dalam kisi kristal logam dan melumpuhkan keuletannya.</p>
  <h4>Poin bahasan</h4><p>Atom hidrogen (bukan molekul $\text{H}_2$) berdifusi di ruang antar-atom (<em>interstitial</em>) baja dengan kecepatan tinggi bahkan pada suhu ruang; terkumpul di lokasi tegangan tarik tinggi (ujung retak, dislokasi, batas butir) hingga memicu retak getas di bawah beban statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbedaan kunci dengan SCC anodik: pada HE, ujung retak tidak terutama melarut anodik, melainkan kehilangan kekuatan kohesi/plastisitas akibat atom H.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai seluruh paduan berkekuatan sangat tinggi (baja dengan kuat tarik $>1.000\,\text{MPa}$ atau kekerasan tinggi) yang berinteraksi dengan sumber atom hidrogen.</p>
  <h4>Contoh &amp; latihan</h4><p>Baut baja kekuatan tinggi kelas 12.9 yang dikencangkan kencang lalu mengalami korosi ringan di lingkungan lembap atau <em>electroplating</em> seng dapat putus getas mendadak beberapa jam hingga beberapa hari kemudian (<em>delayed cracking</em>). Latihan: mengapa molekul gas $\text{H}_2$ tidak semudah atom $\text{H}^0$ masuk langsung ke dalam kisi logam padat?</p>
  <h4>Batas Cakupan</h4><p><strong>Batas Cakupan Penting:</strong> Tidak membahas retak dingin / HIC khusus proses pengelasan pada HAZ baja karbon (milik Buku 32 Material dan Metalurgi). Sumber: NACE MR0175 / ISO 15156-1; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1B dan menjadi kontras katodik terhadap SCC anodik Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira melapisi baut baja kekuatan tinggi secara <em>electroplating</em> otomatis membuatnya kebal patah, tanpa memanggang (<em>baking</em>) hidrogen sisa proses pelapisan.</p>
  </details>
  <details>
  <summary><h3>B. Sumber atom hidrogen: korosi, pelapisan, dan proteksi katodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada sumber atom hidrogen: korosi, pelapisan, dan proteksi katodik dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi empat jalur utama masuknya atom hidrogen ke dalam logam selama fabrikasi maupun operasi lapangan.</p>
  <h4>Poin bahasan</h4><p>(1) Reaksi korosi asam atau air ber-H$_2$S; (2) proses <em>pickling</em> asam dan <em>electroplating</em>; (3) arus proteksi katodik (CP) berlebih (<em>over-protection</em>) yang menghasilkan gas hidrogen di permukaan baja; (4) lingkungan gas hidrogen bertekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Reaksi katodik penghasil H: $2\text{H}^+ + 2e^- \to 2\text{H}_{\text{ads}} \to \text{H}_2$ (sebagian $\text{H}_{\text{ads}}$ menyusup ke logam sebelum sempat bergabung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit seluruh tahap pabrikasi (termasuk perendaman asam pembersih) dan pantau potensial proteksi katodik agar tidak terlalu negatif (melampaui $-1{,}1\,\text{V}$ vs CSE pada baja kekuatan tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada platform lepas pantai, baut bawah laut berkekuatan tinggi yang terhubung ke anoda korban berpotensi sangat negatif menyerap atom hidrogen hasil reduksi air laut (<em>galvanically induced hydrogen stress cracking</em>) dan dapat patah getas tanpa tanda korosi permukaan berat. Latihan: sebutkan dua cara sederhana meminimalkan masuknya hidrogen saat proses <em>electroplating</em>.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian gas hidrogen pada tangki energi dijelaskan singkat pada seri energi terpisah. Sumber: NACE MR0175 / ISO 15156-1; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 14A menuju mekanisme penggetasan di Bab 14C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan arus proteksi katodik setinggi mungkin untuk memastikan nol karat tanpa menyadari bahaya <em>over-protection</em> pemicu HE.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan tiga model mekanisme penggetasan hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan tiga model mekanisme penggetasan hidrogen dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan secara konseptual tiga teori utama yang paling sering dikutip untuk menjelaskan bagaimana hidrogen membuat logam getas.</p>
  <h4>Poin bahasan</h4><p>(1) <strong>HEDE</strong> (<em>Hydrogen-Enhanced Decohesion</em>): H melemahkan gaya ikat antar-atom di ujung retak sehingga ikatan putus lebih mudah; (2) <strong>HELP</strong> (<em>Hydrogen-Enhanced Localized Plasticity</em>): H mempermudah gerak dislokasi secara sangat lokal sehingga terjadi patah ulet mikro yang tampak getas secara makro; (3) <strong>Pembentukan hidrida</strong> (pada titanium dan zirkonium): terbentuk fasa hidrida rapuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga kata kunci: decohesion (HEDE), localized plasticity (HELP), dan hydrides.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa dalam baja nyata, HEDE dan HELP sering bekerja bersama tergantung tingkat tegangan dan struktur mikro.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada paduan titanium yang terpapar hidrogen pada suhu sedikit tinggi, pembentukan pelat tipis hidrida titanium yang sangat rapuh di bidang kristalografi langsung membelah logam meski tanpa tegangan tinggi. Latihan: sebutkan perbedaan paling sederhana antara gagasan HEDE dan HELP.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan dinamika molekular kuantum berada di luar cakupan Buku 17. Sumber: NACE MR0175 / ISO 15156-1; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan dasar ilmiah di balik kasus SSC/HIC pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu teori tunggal saja mampu menjelaskan semua gejala penggetasan hidrogen pada setiap jenis logam.</p>
  </details>
  <details>
  <summary><h3>D. Peran kekerasan/kekuatan material dan proses baking</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran kekerasan/kekuatan material dan proses baking dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan kuat antara tingkat kekuatan tarik/kekerasan baja dan kepekaannya terhadap HE, serta solusi pemanggangan (<em>baking</em>).</p>
  <h4>Poin bahasan</h4><p>Semakin tinggi kekuatan tarik ($>1.000\,\text{MPa}$) atau kekerasan ($>32\text{–}35\,\text{HRC}$), semakin rentan baja terhadap HE; pemanggangan pasca-<em>plating</em> (<em>hydrogen relief baking</em> pada $190\text{–}220^\circ\text{C}$ selama beberapa jam) untuk mengusir atom H keluar sebelum retak terjadi.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <em>baking</em> standar baut baja berlapis seng: $190\text{–}220^\circ\text{C}$ (segera dalam $1\text{–}4\,\text{jam}$ setelah pelapisan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan prosedur pemanggangan dilakukan segera pasca-<em>electroplating</em>; jika retak mikro sudah terbentuk akibat penyimpanan bertegangan, pemanggangan tidak lagi dapat menyembuhkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada standar pengencang otomotif dan struktur kritis, baut kekuatan tinggi kelas 10.9 dan 12.9 wajib menjalani <em>baking</em> di $200^\circ\text{C}$ segera setelah keluar dari bak <em>electroplating</em> agar atom hidrogen terlepas keluar kembali (<em>effusion</em>). Latihan: mengapa proses <em>baking</em> tidak dapat memperbaiki komponen yang sudah mulai retak mikro?</p>
  <h4>Batas Cakupan</h4><p>Batas kekerasan layanan gas asam H$_2$S spesifik dibahas di Bab 15 (maks. $22\,\text{HRC}$). Sumber: NACE MR0175 / ISO 15156-1; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14B–14C ke praktik pencegahan pabrikasi.</p>
  <h4>Kesalahan umum</h4><p>Menunda proses <em>baking</em> hingga beberapa hari kemudian setelah baut selesai dikencangkan pada rakitan mesin.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas pengantar HE terhadap Buku 32 (pengelasan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada ringkasan batas pengantar he terhadap buku 32 (pengelasan) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan garis pemisah antara pengantar HE lingkungan/pelapisan di Buku 17 dan retak dingin HAZ pengelasan di Buku 32.</p>
  <h4>Poin bahasan</h4><p>Buku 17 membahas mekanisme dasar HE, sumber korosi/<em>plating</em>/CP, dan pengantar SSC/HIC industri migas (Bab 15); Buku 32 (<em>Material dan Metalurgi</em>) khusus mengupas retak dingin (<em>hydrogen-induced cold cracking</em>) akibat hidrogen difusi elektroda las di zona HAZ.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga prasyarat retak dingin las (di Buku 32): struktur martensit keras, hidrogen difusibel las, dan tegangan sisa las.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk pembaca ke Buku 32 apabila akar masalah retak terbukti berasal dari kelembapan fluks elektroda las dan laju pendinginan HAZ.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus patah baut akibat <em>electroplating</em> atau pipa gas asam ber-H$_2$S diselesaikan memakai panduan Buku 17, sedangkan retak di bawah jalur las (<em>underbead crack</em>) baja HSLA saat pabrikasi diserahkan ke Buku 32. Latihan: sebutkan dua hal yang membuat pengantar HE di Buku 17 tetap relevan bagi insinyur korosi.</p>
  <h4>Batas Cakupan</h4><p>Menutup pengantar HE (Bab 14) sebelum membahas kasus industri H$_2$S dan NACE MR0175 di Bab 15. Sumber: NACE MR0175 / ISO 15156-1; Jones (1996), Principles and Prevention of Corrosion.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas bersih antar-buku dalam cabang Material dan Metalurgi.</p>
  <h4>Kesalahan umum</h4><p>Mengambil alih panduan pengeringan elektroda las (<em>oven baking</em> fluks) ke dalam buku korosi antarbutir dan SCC.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Sulfide Stress Cracking (SSC), HIC, dan Standar NACE MR0175 / ISO 15156</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas kasus industri paling berbahaya dari penggetasan hidrogen di sektor minyak dan gas bumi: retak sulfida (SSC) dan retak akibat hidrogen (HIC) dalam fluida mengandung H2S basah, serta batasan material resmi menurut NACE MR0175 / ISO 15156.</p>

  <details>
  <summary><h3>A. Peran racun H2S dalam mendorong serapan atom hidrogen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada peran racun h2s dalam mendorong serapan atom hidrogen dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa sedikit saja gas H$_2$S terlarut dalam air sangat memperparah penggetasan hidrogen pada baja karbon dan baja paduan rendah.</p>
  <h4>Poin bahasan</h4><p>Reaksi korosi asam sulfida menghasilkan atom H teradsorpsi; ion sulfida/H$_2$S bertindak sebagai <em>hydrogen recombination poison</em> yang menghambat penggabungan $2\text{H}_{\text{ads}} \to \text{H}_2$, sehingga sebagian besar atom H justru terdorong masuk berdifusi ke dalam baja.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan munculnya SSC: air bebas (fase cair) + gas H$_2$S + tegangan tarik + baja rentan/keras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tekanan parsial H$_2$S ($p_{\text{H}_2\text{S}}$) dan pH fluida produksi menggunakan diagram domain SSC pada ISO 15156-2 untuk menetapkan tingkat keparahan (Region 0, 1, 2, atau 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Di sumur minyak atau gas asam (<em>sour gas</em>), meski tekanan parsial H$_2$S hanya beberapa milibar ($>0{,}003\,\text{bar}$), keberadaan air cair pada pH rendah sudah cukup mendorong serapan atom H masif ke dalam baja karbon berkekuatan tinggi. Latihan: sebutkan mengapa gas H$_2$S kering murni tanpa air cair tidak memicu SSC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik penghilangan H$_2$S (<em>gas sweetening</em>) pada pabrik proses. Sumber: NACE MR0175 / ISO 15156 (Part 1 & 2); MontiPower (2026), SCC in Industrial Steels.</p>
  <h4>Keterkaitan</h4><p>Meneruskan Bab 14B–14C ke standar migas internasional.</p>
  <h4>Kesalahan umum</h4><p>Mengira SSC dan HIC dapat dicegah cukup dengan menambahkan ketebalan korosi (<em>corrosion allowance</em>) saja.</p>
  </details>
  <details>
  <summary><h3>B. Membedakan SSC, HIC, SWC, dan SOHIC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada membedakan ssc, hic, swc, dan sohic dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan empat pola retak terkait H$_2$S sesuai definisi resmi NACE MR0175 / ISO 15156-1.</p>
  <h4>Poin bahasan</h4><p><strong>SSC</strong> (memerlukan tegangan tarik luar/sisa + zona keras); <strong>HIC</strong> (retak sejajar permukaan tanpa wajib tegangan luar, akibat atom H bergabung jadi gas $\text{H}_2$ bertekanan tinggi di inklusi pipih MnS); <strong>SWC</strong> (<em>stepwise cracking</em>: retak HIC berundak yang saling menyambung); <strong>SOHIC</strong> (retak tangga tegak lurus arah tegangan tarik).</p>
  <h4>Definisi &amp; notasi</h4><p>Prasyarat tegangan: SSC/SOHIC butuh tegangan tarik; HIC/SWC dapat terjadi tanpa tegangan luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa orientasi retak pada penampang melintang dinding pipa: sejajar permukaan (HIC) vs tegak lurus tegangan tarik (SSC).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelat baja karbon berkekuatan rendah dengan banyak inklusi mangan sulfida (MnS) pipih, atom H berdifusi masuk lalu bertemu di rongga inklusi membentuk gas $\text{H}_2$ bertekanan ratusan atmosfer hingga pelat melepuh (<em>hydrogen blistering</em>) dan retak sejajar dinding (HIC). Latihan: sebutkan perbedaan paling mendasar antara SSC dan HIC dari segi kebutuhan tegangan tarik.</p>
  <h4>Batas Cakupan</h4><p>Uji ketahanan HIC mengikuti NACE TM0284. Sumber: NACE MR0175 / ISO 15156 (Part 1 & 2); MontiPower (2026), SCC in Industrial Steels.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15A dengan taksonomi kerusakan resmi ISO 15156.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan baja karbon lunak berkekerasan rendah otomatis kebal terhadap seluruh kerusakan H$_2$S; baja lunak tetap rentan HIC/SWC bila kadar sulfur/inklusi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Batas kekerasan maksimum 22 HRC pada baja karbon (ISO 15156-2)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada batas kekerasan maksimum 22 hrc pada baja karbon (iso 15156-2) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa standar NACE MR0175 / ISO 15156 menetapkan batas kekerasan ketat ($\le 22\,\text{HRC}$) bagi baja karbon dan paduan rendah di lingkungan H$_2$S.</p>
  <h4>Poin bahasan</h4><p>Semakin tinggi kekerasan (misalnya akibat struktur martensit tak ditemper di zona HAZ), semakin rendah ambang ketahanan terhadap SSC; batas maksimum praktis $22\,\text{HRC}$ ($\sim 237\,\text{HBW}$ atau $\sim 248\,\text{HV}$) berlaku untuk logam induk, logam las, maupun HAZ.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kekerasan klasik baja karbon layanan <em>sour</em>: $\le 22\,\text{HRC}$ ($\le 248\,\text{HV}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji kekerasan di permukaan logam induk, logam las, dan HAZ setelah PWHT untuk memastikan tidak ada titik lokal yang melampaui $22\,\text{HRC}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah katup pipa gas asam dengan badan baja lunak yang aman ($15\,\text{HRC}$) bisa tetap pecah akibat SSC apabila baut atau satu titik las tambal darurat tanpa PWHT memiliki kekerasan lokal $28\,\text{HRC}$. Latihan: sebutkan dua langkah untuk menurunkan kekerasan zona las baja karbon di bawah $22\,\text{HRC}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan khusus dan pengecualian untuk baja paduan tahan korosi (CRA) terdapat di ISO 15156-3. Sumber: NACE MR0175 / ISO 15156 (Part 1 & 2); MontiPower (2026), SCC in Industrial Steels.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 14D dan Bab 12D dengan angka standar industri resmi.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa kekerasan logam induk dari sertifikat pabrik tanpa memverifikasi kekerasan lokal pada zona lasan.</p>
  </details>
  <details>
  <summary><h3>D. Struktur NACE MR0175 / ISO 15156 (Bagian 1, 2, dan 3)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada struktur nace mr0175 / iso 15156 (bagian 1, 2, dan 3) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pembagian dokumen standar utama industri migas dalam memilih material tahan retak lingkungan gas asam.</p>
  <h4>Poin bahasan</h4><p><strong>Part 1</strong>: prinsip umum pemilihan material tahan retak dan definisi istilah; <strong>Part 2</strong>: baja karbon dan baja paduan rendah (batas $22\,\text{HRC}$, syarat uji HIC); <strong>Part 3</strong>: paduan tahan korosi/CRA (baja tahan karat austenitik, dupleks, paduan nikel, titanium).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga bagian resmi: ISO 15156-1, 15156-2, dan 15156-3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk bagian standar yang sesuai berdasarkan jenis material (Part 2 untuk baja karbon, Part 3 untuk CRA) dan catat peringatan bahwa material yang lolos pun memiliki batas suhu/pH/klorida tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Sesuai peringatan resmi NACE MR0175/ISO 15156, material CRA seperti baja tahan karat 316L tidak selalu kebal retak di layanan H$_2$S bila suhu, kadar klorida, dan tekanan parsial H$_2$S melampaui batas tabel ISO 15156-3. Latihan: bagian mana dari ISO 15156 yang wajib dirujuk saat memilih paduan Inconel 625 untuk katup sumur gas asam?</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembacaan tabel batas penuh pada dokumen resmi ISO 15156 terbaru. Sumber: NACE MR0175 / ISO 15156 (Part 1 & 2); MontiPower (2026), SCC in Industrial Steels.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh bahasan H$_2$S dengan panduan seleksi di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan klaim 'NACE compliant' pada gambar teknik tanpa menyebut kondisi batas H$_2$S, klorida, suhu, dan pH.</p>
  </details>
  <details>
  <summary><h3>E. Strategi pencegahan HIC: baja bersih (clean steel)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada strategi pencegahan hic: baja bersih (clean steel) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana pengendalian kimia pembuatan baja modern mencegah pelepuhan hidrogen dan HIC.</p>
  <h4>Poin bahasan</h4><p>Penurunan kadar sulfur ultra-rendah ($\text{S} \le 0{,}001\text{–}0{,}002\%$ berat) dan fosfor; perlakuan kalsium (<em>Ca-treatment</em>) untuk mengubah bentuk inklusi MnS pipih memanjang menjadi bulat (<em>globular</em>) yang jauh lebih aman; meminimalkan segregasi tengah pelat (<em>banding</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas sulfur umum untuk <em>HIC-resistant steel</em>: $\text{S} \le 0{,}002\%$ berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib cantumkan spesifikasi baja tahan HIC dan syarat uji NACE TM0284 pada pengadaan pelat bejana tekan dan pipa gas asam basah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menurunkan sulfur dari $0{,}015\%$ ke $0{,}0015\%$ dan menambahkan kalsium untuk membulatkan inklusi sulfida, jalur perambatan retak pipih (HIC/SWC) yang biasa membelah dinding pelat menjadi hilang secara drastis. Latihan: mengapa inklusi pipih memanjang lebih berbahaya bagi HIC dibanding inklusi bulat?</p>
  <h4>Batas Cakupan</h4><p>Proses pemurnian baja di tungku sekunder berada di rumpun Metalurgi Pembuatan Baja. Sumber: NACE MR0175 / ISO 15156 (Part 1 & 2); MontiPower (2026), SCC in Industrial Steels.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dan membuka rangkuman mitigasi lintas sudut segitiga pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelat baja karbon biasa ASTM A516 Gr. 70 tanpa spesifikasi tahan HIC pada bejana pemisah gas asam basah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Mitigasi SCC dan HE Melalui Pemilihan Material, Desain, dan Lingkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum strategi pertahanan menyeluruh untuk memutus satu atau lebih sudut segitiga SCC/HE melalui lima tuas rekayasa: pengendalian lingkungan, pengendalian tegangan, pemilihan material, pelapisan/penghalang, dan inspeksi berkala.</p>

  <details>
  <summary><h3>A. Tuas 1 — Pengendalian lingkungan dan inhibitor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tuas 1 — pengendalian lingkungan dan inhibitor dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan langkah-langkah menurunkan keagresifan kimia fluida kerja maupun lingkungan luar komponen.</p>
  <h4>Poin bahasan</h4><p>Penghilangan oksigen terlarut (<em>deaeration</em>) pada sistem air tertutup; pengendalian pH dan pembatasan klorida/H$_2$S; penggunaan inhibitor korosi (termasuk penambahan air $0{,}2\%$ pada amonia anhidrat); penurunan suhu operasi di bawah ambang kritis ($\sim 50\text{–}60^\circ\text{C}$ untuk Cl-SCC).</p>
  <h4>Definisi &amp; notasi</h4><p>Target kendali praktis: kadar $\text{O}_2 < 10\text{–}20\,\text{ppb}$ pada ketel/sistem tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi apakah sumber spesi berbahaya (klorida, oksigen, uap amonia, CO$_2$) lebih murah dihilangkan daripada mengganti seluruh logam pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Penambahan <em>oxygen scavenger</em> dan pengendalian klorida di air umpan boiler mampu menurunkan risiko Cl-SCC pada penukar kalor baja tahan karat tanpa perlu mengganti semua tabung ke paduan nikel mahal. Latihan: sebutkan mengapa menjaga suhu permukaan pipa 304 di bawah $50^\circ\text{C}$ menjadi salah satu langkah termudah menekan Cl-SCC.</p>
  <h4>Batas Cakupan</h4><p>Formulasi kimia aditif inhibitor spesifik berada di luar cakupan Buku 17. Sumber: Fontana (1986), Corrosion Engineering; NACE MR0175 / ISO 15156; ASTM G36 / A262.</p>
  <h4>Keterkaitan</h4><p>Mengorganisasi kembali pelajaran Bab 10–15 ke dalam kerangka mitigasi terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan inhibitor korosi umum untuk menghentikan SCC tanpa mengevaluasi apakah inhibitor cukup menjangkau celah retak yang sempit.</p>
  </details>
  <details>
  <summary><h3>B. Tuas 2 — Pengendalian tegangan dan perbaikan desain geometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tuas 2 — pengendalian tegangan dan perbaikan desain geometri dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana penghapusan tegangan sisa dan pemusat tegangan menurunkan laju inisiasi retak.</p>
  <h4>Poin bahasan</h4><p>Menghindari celah sempit tempat garam menguap pekat; memperbesar jari-jari lengkungan (<em>fillet</em>) untuk menurunkan faktor konsentrasi tegangan ($K_t$); menerapkan PWHT (baja karbon), <em>solution anneal</em> (304), <em>stress relief</em> rendah ($275^\circ\text{C}$ kuningan), atau <em>shot peening</em> (tegangan tekan permukaan).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor konsentrasi tegangan ($K_t = \sigma_{\max} / \sigma_{\text{nom}}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau ulang gambar desain sebelum fabrikasi untuk meminimalkan sudut tajam, sambungan tumpang (<em>lap joint</em>) ber-celah, dan tekukan dingin tanpa perlakuan panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengubah sambungan penyangga pipa berpelat tumpang menjadi pengelasan penuh tanpa celah sekaligus menaikkan jari-jari tekuk dari $1D$ ke $3D$ menghilangkan lokasi penumpukan garam klorida dan menurunkan tegangan puncak lokal secara bersamaan. Latihan: sebutkan perbedaan efek perlakuan panas $620^\circ\text{C}$ pada baja karbon vs baja tahan karat 304 standar.</p>
  <h4>Batas Cakupan</h4><p>Rincian analisis tegangan elemen hingga berada di rumpun Perancangan Mekanikal. Sumber: Fontana (1986), Corrosion Engineering; NACE MR0175 / ISO 15156; ASTM G36 / A262.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 9A–9E dan Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pelapisan cat akan menutupi cacat desain celah sempit tempat kondensat klorida selalu terperangkap.</p>
  </details>
  <details>
  <summary><h3>C. Tuas 3 — Peta cepat penggantian material tahan retak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tuas 3 — peta cepat penggantian material tahan retak dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan komparatif penggantian paduan ketika lingkungan dan tegangan sulit diubah di lapangan.</p>
  <h4>Poin bahasan</h4><p>Kasus <em>weld decay</em> (304 $\to$ 304L/316L/321/347); kasus Cl-SCC (304/316 $\to$ dupleks 2205 / feritik / Alloy 825 / 625); kasus kuningan-amonia (70/30 $\to$ <em>red brass</em> / CuNi 90/10 / 316L); kasus kaustik panas (baja karbon tanpa PWHT $\to$ baja karbon + PWHT atau Alloy 400 / Ni 200).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan substitusi berbasis pasangan lingkungan-paduan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta substitusi sebagai saringan awal, lalu selalu verifikasi terhadap standar industri (ISO 15156 / ASTM / tabel korosi) sebelum pembelian material.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada unit penguap larutan NaOH pekat suhu $120^\circ\text{C}$, baik baja karbon maupun baja tahan karat 304 sama-sama rentan retak kaustik; pilihan aman secara industri adalah melompat ke nikel murni (Nickel 200) atau paduan nikel-tembaga (Monel 400). Latihan: sebutkan alternatif material yang tepat bila pipa 316L terus retak oleh Cl-SCC pada air payau $80^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi biaya siklus hidup (LCC) penggantian material dirujuk ke analisis keekonomian proyek. Sumber: Fontana (1986), Corrosion Engineering; NACE MR0175 / ISO 15156; ASTM G36 / A262.</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan seluruh pelajaran seleksi dari Bab 5, 10, 11, 12, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja tahan karat yang lebih mahal (316L dibanding 304L) otomatis kebal terhadap setiap jenis retak korosi.</p>
  </details>
  <details>
  <summary><h3>D. Tuas 4 — Pelapisan penghalang dan risiko proteksi katodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tuas 4 — pelapisan penghalang dan risiko proteksi katodik dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami peran <em>coating</em> sebagai penghalang fisik elektrolit sekaligus mewaspadai efek samping proteksi katodik berlebih.</p>
  <h4>Poin bahasan</h4><p><em>Coating</em> tahan suhu (TSA/<em>thermal sprayed aluminum</em> atau epoksi fenolik) sangat efektif mencegah CUI-SCC di bawah isolasi; menghindari <em>tape wrap</em> penyekat CP pada pipa terkubur; batas potensi CP agar tidak memicu HE atau <em>high-pH SCC</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela potensial CP aman baja karbon terkubur (biasanya $-0{,}85\,\text{V}$ hingga $-1{,}10\,\text{V}$ vs CSE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan persiapan permukaan sebelum pelapisan memenuhi standar kebersihan agar tidak timbul pengelupasan lokal (<em>disbondment</em>) yang memicu koloni retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyemprotan lapisan aluminium termal (<em>thermal sprayed aluminum</em>, TSA) pada pipa baja tahan karat di bawah isolasi menjadi solusi industri populer untuk mencegah CUI-SCC di fasilitas migas lepas pantai karena menghalangi air berklorida sekaligus memberi proteksi galvanik ringan. Latihan: sebutkan dua masalah yang bisa muncul akibat proteksi katodik yang disetel terlalu negatif.</p>
  <h4>Batas Cakupan</h4><p>Rancangan rinci sistem pelapisan dan ICCP berada di buku khusus Proteksi Permukaan. Sumber: Fontana (1986), Corrosion Engineering; NACE MR0175 / ISO 15156; ASTM G36 / A262.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 12B–12C dan Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Mengaplikasikan cat biasa di bawah isolasi pipa panas yang cepat menggelembung dan justru memerangkap air laut.</p>
  </details>
  <details>
  <summary><h3>E. Tuas 5 — Strategi inspeksi NDT berkala berbasis risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada tuas 5 — strategi inspeksi ndt berkala berbasis risiko dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih teknik uji tak merusak yang peka mendeteksi retak permukaan halus sebelum mencapai kedalaman kritis.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kemampuan deteksi: <em>Dye Penetrant</em> (PT) dan <em>Magnetic Particle</em> (MT, hanya feromagnetik) untuk retak membuka ke permukaan; <em>Eddy Current</em> (EC) untuk tabung penukar kalor; <em>Phased Array UT</em> (PAUT) untuk retak dalam/sambungan las.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas deteksi retak awal ($a_{\text{det}}$) harus jauh lebih kecil dari ukuran retak kritis ($a_{\text{cr}}$ pada Bab 9C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan interval inspeksi lebih pendek dari setengah sisa umur propagasi retak Tahap II (Bab 9D) pada komponen kritis berisiko tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena baja tahan karat austenitik bersifat non-magnetik, pengujian <em>Magnetic Particle</em> (MT) tidak dapat digunakan untuk mencari retak Cl-SCC pada pipa 304; teknisi wajib memilih <em>Dye Penetrant</em> (PT), <em>Eddy Current</em> (EC), atau PAUT. Latihan: sebutkan alasan mengapa pengujian ketebalan ultrasonik titik (UT spot) sering gagal mendeteksi retak SCC.</p>
  <h4>Batas Cakupan</h4><p>Prosedur kualifikasi teknisi NDT mengacu pada ASNT SNT-TC-1A / ISO 9712. Sumber: Fontana (1986), Corrosion Engineering; NACE MR0175 / ISO 15156; ASTM G36 / A262.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menyiapkan kerangka analisis kasus nyata di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan uji partikel magnetik (MT) pada pelat baja tahan karat austenitik 304/316 yang non-magnetik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Kegagalan Industri dan Diagnostik Fraktografi Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini menelaah lima skenario kasus kegagalan nyata di industri—weld decay tangki kimia, CUI-SCC pipa pesisir, season cracking konektor gas, SCC kaustik bejana tekan, dan SSC baut kekuatan tinggi—sekaligus merangkum langkah investigasi dasar.</p>

  <details>
  <summary><h3>A. Kasus 1: Weld decay pada tangki penyimpanan asam nitrat 304</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kasus 1: weld decay pada tangki penyimpanan asam nitrat 304 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kegagalan parit korosi sejajar lasan pada tangki kimia baja tahan karat tak terstabilisasi.</p>
  <h4>Poin bahasan</h4><p>Kondisi: tangki AISI 304 ($0{,}07\%$ C) dilas tebal tanpa <em>solution annealing</em> ulang; gejala: kebocoran sepanjang garis $5\,\text{mm}$ paralel batas las setelah $18\,\text{bulan}$ operasi; verifikasi: struktur <em>ditch</em> pada ASTM A262 Practice A dan retak saat ditekuk pada Practice E.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi permanen: ganti pelat ke 304L ($\text{C} \le 0{,}03\%$) atau lakukan <em>solution annealing</em> pasca-las penuh untuk komponen kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak jarak pita korosi terhadap garis fusi lasan dan cocokkan dengan riwayat kadar karbon pada MTC.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pemeriksaan MTC menunjukkan kadar karbon $0{,}072\%$ dan tidak ada perlakuan panas pasca-las, maka pita $4\text{–}6\,\text{mm}$ dari batas las hampir pasti mengalami deplesi Cr di bawah $12\%$ akibat pengendapan $\text{Cr}_{23}\text{C}_6$ saat pengelasan. Latihan: sebutkan mengapa memperbaiki kebocoran dengan mengelas ulang di atas pelat 304 yang sama justru memperparah pita sensitasi di sebelahnya.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada analisis kasus korosi, bukan instruksi pengelasan tambal lapangan. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996); Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3, 4A, 5A, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya menambal lubang bocor pada tangki 304 tersensitasi tanpa mengganti pelat atau mengendalikan masukan panas.</p>
  </details>
  <details>
  <summary><h3>B. Kasus 2: CUI-SCC pada pipa 316L berisolasi di kilang pesisir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kasus 2: cui-scc pada pipa 316l berisolasi di kilang pesisir dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pecahnya pipa uap baja tahan karat berisolasi yang terletak dekat pantai tropis.</p>
  <h4>Poin bahasan</h4><p>Kondisi: pipa 316L bersuhu permukaan $105^\circ\text{C}$, jaket isolasi aluminium retak sehingga air hujan membawa garam laut masuk; gejala: retak bercabang halus tegak lurus arah tegangan melingkar; uji metalografi: <strong>transgranular branching cracks</strong> (TGSCC).</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi: pasang lapisan penghalang TSA atau epoksi suhu tinggi di bawah isolasi bebas klorida dan perbaiki penyegelan jaket, atau beralih ke dupleks 2205 pada zona paling parah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan inspeksi NDT terfokus pada titik bawah pipa (posisi jam 6) tempat air paling sering menggenang di dalam isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pipa bekerja di suhu $105^\circ\text{C}$ (tepat di tengah puncak CUI-SCC $80\text{–}120^\circ\text{C}$), air laut encer menguap meninggalkan garam pekat dan membelah dinding pipa 316L dalam $2\,\text{tahun}$ meski permukaan luar bebas karat merah tebal. Latihan: sebutkan dua lokasi paling rawan genangan air di bawah isolasi pipa.</p>
  <h4>Batas Cakupan</h4><p>Mengaplikasikan Bab 8A, 10B–10C, dan 16D. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996); Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahaya klasik lingkungan pesisir tropis Indonesia.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pipa 316L yang pecah akibat CUI-SCC dengan pipa 316L baru tanpa memperbaiki isolasi dan pelapisan pelindung.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 3: Season cracking pada mur konektor gas kuningan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kasus 3: season cracking pada mur konektor gas kuningan dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi retak membelah memanjang pada mur pipa kuningan $70/30$ yang baru dipasang beberapa bulan.</p>
  <h4>Poin bahasan</h4><p>Kondisi: komponen kuningan hasil pembentukan dingin tanpa <em>stress relief</em>, dikencangkan kuat dan diuji kebocoran memakai cairan pembersih mengandung amina/amonia; gejala: retak aksial tunggal dan bercabang tajam membelah dinding mur.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi: ganti cairan uji ke produk tersertifikasi ASTM G186, batasi torsi pengencangan, terapkan <em>stress relief</em> $275^\circ\text{C}$, atau ganti material ke baja tahan karat 316L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa riwayat bahan kimia yang pernah disentuhkan ke permukaan kuningan selama perakitan maupun pembersihan ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Mur yang mengalami retak aksial (sejajar sumbu ulir) menunjukkan dominasi tegangan tarik melingkar (<em>hoop stress</em>) akibat pengencangan berlebih dan tegangan sisa pembentukan dingin, diperparah oleh kontak amonia lembap. Latihan: sebutkan suhu pemanasan pelepas tegangan aman bagi kuningan agar tidak kehilangan kekuatannya.</p>
  <h4>Batas Cakupan</h4><p>Mengaplikasikan Bab 11A–11E. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996); Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan praktis bagi instalasi gas dan instrumentasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mur kuningan pecah semata-mata karena cacat cor pabrik tanpa menyelidiki riwayat kontak cairan beramonia.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 4: Retak kaustik pada bejana baja karbon tanpa PWHT</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kasus 4: retak kaustik pada bejana baja karbon tanpa pwht dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kebocoran retak intergranular di dekat sambungan las bejana penyimpan soda api (NaOH) panas.</p>
  <h4>Poin bahasan</h4><p>Kondisi: bejana baja karbon menyimpan NaOH $25\%$ bersuhu $80^\circ\text{C}$, tidak menjalani PWHT saat pabrikasi; gejala: rembesan putih kerak soda api di tepi jalur las luar; metalografi: retak intergranular mengikuti batas butir ferit.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi: lakukan pemeriksaan NDT seluruh lasan, terapkan PWHT $620^\circ\text{C}$ untuk bejana baru/perbaikan besar, atau gunakan paduan nikel bila suhu dan konsentrasi melampaui batas kaustik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk batas suhu dan konsentrasi pada <em>caustic service chart</em> NACE sebelum menaikkan suhu operasi tangki soda api.</p>
  <h4>Contoh &amp; latihan</h4><p>Munculnya kerak kristal putih di garis las luar (<em>caustic weeping</em>) merupakan tanda klasik kebocoran awal SCC kaustik melalui retak rambut antarbutir di sekitar tegangan sisa lasan. Latihan: sebutkan mengapa peningkatan suhu operasi tangki NaOH dari $40^\circ\text{C}$ ke $80^\circ\text{C}$ tiba-tiba memicu retak meski bejana sudah aman $5\,\text{tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Mengaplikasikan Bab 12A dan 12D. Sumber: Fontana (1986), Corrosion Engineering; Jones (1996); Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sensitivitas kuat suhu pada retak kaustik baja karbon.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rembesan kerak putih halus di sepanjang lasan tangki NaOH karena mengira hanya tumpahan dari luar.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 5: Alur investigasi kegagalan retak korosi (6 langkah)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada kasus 5: alur investigasi kegagalan retak korosi (6 langkah) dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur ringkas investigasi lapangan agar diagnosis membedakan IGC, SCC, HE, dan <em>fatigue</em> berjalan akurat.</p>
  <h4>Poin bahasan</h4><p>Enam langkah: (1) kumpulkan data operasi &amp; riwayat pabrikasi/MTC; (2) dokumentasi foto &amp; orientasi retak terhadap tegangan; (3) uji NDT sekitar area retak; (4) ambil sampel untuk uji kimia/Deposit di permukaan retak; (5) analisis metalografi penampang melintang (TG vs IG, bercabang vs lurus); (6) uji kekerasan/asam bila dicurigai HE/SSC.</p>
  <h4>Definisi &amp; notasi</h4><p>Output akhir: pohon akar masalah yang menunjuk sudut segitiga SCC/HE mana yang paling dominan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lindungi permukaan patahan asli dari sentuhan tangan, korosi lanjut, atau pembersihan kasar sebelum dikirim ke laboratorium fraktografi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengidentifikasi adanya endapan klorida atau sulfida langsung di dalam mulut retakan bersama morfologi cabang TGSCC di mikroskop memberikan bukti konklusif Cl-SCC, bukan sekadar dugaan visual. Latihan: sebutkan dua kesalahan fatal teknisi saat mengambil sampel patahan di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Metodologi investigasi kegagalan komprehensif dibahas pada rumpun Analisis Kegagalan (Buku 48–59). Sumber: Fontana (1986), Corrosion Engineering; Jones (1996); Revie & Uhlig (2008).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dan mengantar sintesis akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan permukaan patahan dengan sikat kawat besi sebelum diuji di laboratorium sehingga seluruh bukti endapan kimia dan detail fraktografi hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Pengendalian Retak Korosi, Rujukan Utama, dan Transisi ke Buku 18 & 19</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar periksa teknik pengendalian IGC, SCC, dan HE, menyajikan daftar rujukan standar/buku teks utama Buku 17, serta menghubungkan buku ini dengan korosi suhu tinggi (Buku 18), metalurgi baja tahan karat (Buku 19), dan retak dingin las (Buku 32).</p>

  <details>
  <summary><h3>A. Daftar periksa rekayasa pencegahan IGC, SCC, dan HE</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada daftar periksa rekayasa pencegahan igc, scc, dan he dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan panduan tinjauan desain ringkas bagi insinyur material sebelum menyetujui gambar pabrikasi dan spesifikasi pengadaan.</p>
  <h4>Poin bahasan</h4><p>Checklist 5 butir: (1) cek apakah ada paparan $450\text{–}850^\circ\text{C}$/lasan (pilih grade L/stabilisasi/anneal); (2) cek keberadaan pasangan pemicu SCC (Cl$^-$, NH$_3$, NaOH, H$_2$S); (3) cek tegangan sisa &amp; rencana PWHT/<em>shot peening</em>; (4) cek kekerasan maksimum ($\le 22\,\text{HRC}$ untuk H$_2$S) &amp; baking pasca-<em>plating</em>; (5) tetapkan uji penerimaan (ASTM A262/G36/G37/ISO 15156).</p>
  <h4>Definisi &amp; notasi</h4><p>Format verifikasi pra-fabrikasi: Ya / Tidak / Tindakan Mitigasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi daftar periksa ini sebelum mengeluarkan dokumen pembelian (PO) material bagi peralatan bertekanan di lingkungan korosif.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan daftar periksa sederhana sebelum fabrikasi mencegah kesalahan mahal seperti memesan baja 304 standar untuk tangki lasan asam atau lupa mewajibkan PWHT pada pipa layanan kaustik panas $80^\circ\text{C}$. Latihan: tambahkan satu butir khusus untuk pipa baja tahan karat berisolasi di kilang tepi laut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian HAZOP atau audit keselamatan formal pabrik. Sumber: ASTM A262-15; ASTM G36-94(2018); ASTM G37; NACE MR0175 / ISO 15156; Fontana (1986).</p>
  <h4>Keterkaitan</h4><p>Mensintesiskan seluruh pelajaran teknis Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Baru melakukan tinjauan risiko korosi retak setelah seluruh peralatan selesai dilas dan dipasang di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan cepat seluruh mekanisme retak korosi di Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada perbandingan cepat seluruh mekanisme retak korosi di buku 17 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh mekanisme utama (IGC, TGSCC, IGSCC, Season Cracking, Caustic SCC, HE, SSC, HIC) ke dalam satu peta acuan akhir.</p>
  <h4>Poin bahasan</h4><p>Perbandingan ringkas pemicu kimia, kebutuhan tegangan tarik, morfologi (IG vs TG), dan metode uji standar yang paling sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel matriks 8 mekanisme vs 4 atribut kunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks akhir ini sebagai panduan cepat saat membaca laporan inspeksi korosi atau merencanakan seleksi material.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan melihat satu matriks: bila ditemukan retak pada kuningan di dekat pupuk $\to$ curigai <em>season cracking</em> (ASTM G37); bila ditemukan pelepuhan sejajar pelat pada pipa gas asam tanpa tegangan luar $\to$ curigai HIC (NACE TM0284). Latihan: bandingkan kebutuhan tegangan tarik antara IGC murni, SSC, dan HIC.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai indeks ringkas Buku 17. Sumber: ASTM A262-15; ASTM G36-94(2018); ASTM G37; NACE MR0175 / ISO 15156; Fontana (1986).</p>
  <h4>Keterkaitan</h4><p>Melengkapi daftar periksa Bab 18A.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah HIC, SSC, dan Cl-SCC saat menyusun laporan akar masalah kegagalan.</p>
  </details>
  <details>
  <summary><h3>C. Arah riset modern: grain boundary engineering dan aditif manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada arah riset modern: grain boundary engineering dan aditif manufaktur dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan secara singkat tren riset terkini dalam meningkatkan ketahanan terhadap IGC dan SCC.</p>
  <h4>Poin bahasan</h4><p><em>Grain boundary engineering</em> (GBE: memperbesar proporsi batas butir khusus sudut rendah/CSL $\Sigma 3$ yang jauh lebih tahan presipitasi karbida dan retak antarbutir); tantangan ketahanan SCC pada komponen baja tahan karat hasil cetak 3D logam (<em>additive manufacturing</em>) akibat tegangan sisa termal tinggi dan struktur mikro kolumnar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi batas butir CSL (<em>Coincident Site Lattice</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau hasil uji standar (A262/G36/DL-EPR) ketika menerapkan komponen hasil proses manufaktur baru di lingkungan korosif.</p>
  <h4>Contoh &amp; latihan</h4><p>Baja tahan karat 316L yang dicetak melalui <em>laser powder bed fusion</em> dapat menyimpan tegangan sisa tarik tinggi dan segregasi mikro sehingga memerlukan perlakuan panas pelepas tegangan yang tepat agar tidak rentan retak korosi. Latihan: sebutkan mengapa batas butir khusus ($\Sigma 3$) lebih tahan IGC dibanding batas butir acak sudut tinggi.</p>
  <h4>Batas Cakupan</h4><p>Uraian riset bersifat pengantar wawasan; rincian manufaktur aditif berada di cabang Manufaktur. Sumber: ASTM A262-15; ASTM G36-94(2018); ASTM G37; NACE MR0175 / ISO 15156; Fontana (1986).</p>
  <h4>Keterkaitan</h4><p>Melengkapi perspektif masa depan sebelum rujukan bibliografis di Bab 18D.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat tahan korosi baja cetak 3D otomatis persis sama dengan baja tempa standar ter-<em>anneal</em>.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi rujukan primer dan standar utama Buku 17</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada verifikasi rujukan primer dan standar utama buku 17 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan daftar lengkap standar industri dan literatur otoritatif yang menopang seluruh angka, uji, dan rekomendasi teknis Buku 17.</p>
  <h4>Poin bahasan</h4><p>Standar internasional: <strong>ASTM A262-15</strong> (uji IGC baja tahan karat austenitik: Practice A, C, E); <strong>ASTM G36-94(2018)</strong> (uji Cl-SCC MgCl$_2$ mendidih); <strong>ASTM G30-22</strong> (spesimen U-bend); <strong>ASTM G37</strong> (larutan Mattsson kuningan); <strong>ASTM G129</strong> (SSRT); <strong>ASTM G186-05(2021)</strong> (detektor bocor gas kuningan); <strong>NACE MR0175 / ISO 15156</strong> (SSC/HIC/SOHIC layanan H$_2$S). Literatur akademik &amp; teknis: Fontana (1986), Jones (1996), Revie &amp; Uhlig (2008), U.S. NRC (1983, LTS), dan MDPI Metals (2024, DL-EPR).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga pilar rujukan: standar uji (ASTM), standar layanan migas (NACE/ISO), dan buku teks korosi klasik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh angka ambang (suhu, kadar karbon, rasio Ti/Nb, kekerasan $22\,\text{HRC}$, pH) merujuk tepat pada edisi standar resminya.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap batas praktis seperti suhu kritis CUI-SCC ($50\text{–}175^\circ\text{C}$), rasio stoikiometri $\text{Cr}_{23}\text{C}_6$ ($16{,}6:1$), dan batas kekerasan layanan <em>sour</em> ($22\,\text{HRC}$) telah ditambatkan langsung pada standar ASTM, ISO 15156, dan buku teks acuan. Latihan: sebutkan standar ASTM yang tepat untuk menguji apakah cairan semprot sabun gas aman bagi konektor kuningan.</p>
  <h4>Batas Cakupan</h4><p>Seluruh sumber bersifat publik dan otoritatif di bidang teknik korosi. Sumber: ASTM A262-15; ASTM G36-94(2018); ASTM G37; NACE MR0175 / ISO 15156; Fontana (1986).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan pustaka terpadu bagi penulis naskah Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengutip ambang batas keamanan korosi tanpa menyebutkan versi standar atau kondisi lingkungan pengujiannya.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju Buku 18, Buku 19, dan Buku 32</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab pada transisi menuju buku 18, buku 19, dan buku 32 dalam lingkup korosi antarbutir dan <em>stress corrosion cracking</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 17 dengan memetakan kesinambungan studi korosi dan material ke buku-buku berikutnya dalam cabang Material dan Metalurgi.</p>
  <h4>Poin bahasan</h4><p>Rangkuman kompetensi Buku 17 (sensitasi, <em>weld decay</em>, IGC, segitiga SCC, kasus klasik, pengujian standar, dan pengantar HE/SSC). Jembatan lanjut: <strong>Buku 18</strong> (<em>Korosi Temperatur Tinggi: Oksidasi dan Sulfidasi</em>) untuk serangan tanpa air cair di suhu tinggi; <strong>Buku 19</strong> (<em>Baja Tahan Karat: Mengapa Tetap Bisa Berkarat</em>) untuk kajian lengkap kelas baja tahan karat; dan <strong>Buku 32</strong> untuk retak dingin/HE khusus proses pengelasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesinambungan seri: Buku 15 (Laju Korosi) $\to$ Buku 16 (Seragam, Pitting, Celah, Galvanik) $\to$ Buku 17 (IGC &amp; SCC) $\to$ Buku 18 (Korosi Suhu Tinggi) $\to$ Buku 19 (Baja Tahan Karat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengetahuan batas butir dan deplesi kromium dari Buku 17 sebagai bekal saat mempelajari oksidasi/sulfidasi suhu tinggi (Buku 18) dan paduan dupleks/superaustenitik (Buku 19).</p>
  <h4>Contoh &amp; latihan</h4><p>Peralihan paling jelas adalah pada suhu tinggi kering ($>500^\circ\text{C}$ tanpa air): mekanisme elektrokimia berair seperti SCC berhenti, dan peran utamanya diambil alih oleh oksidasi serta sulfidasi gas panas yang dibahas mendalam di Buku 18. Latihan: sebutkan buku rujukan paling tepat apabila ditemukan retak di bawah jalur las (<em>underbead crack</em>) baja HSLA saat pabrikasi.</p>
  <h4>Batas Cakupan</h4><p>Menutup penuh Blueprint Buku 17 sesuai batas cakupan resminya. Sumber: ASTM A262-15; ASTM G36-94(2018); ASTM G37; NACE MR0175 / ISO 15156; Fontana (1986).</p>
  <h4>Keterkaitan</h4><p>Penutup resmi Buku 17 dan penghubung ke Buku 18, 19, serta 32.</p>
  <h4>Kesalahan umum</h4><p>Mengakhiri pembahasan tanpa mengarahkan pembaca ke kajian mendalam baja tahan karat (Buku 19) maupun retak dingin las (Buku 32).</p>
  </details>

</details>
