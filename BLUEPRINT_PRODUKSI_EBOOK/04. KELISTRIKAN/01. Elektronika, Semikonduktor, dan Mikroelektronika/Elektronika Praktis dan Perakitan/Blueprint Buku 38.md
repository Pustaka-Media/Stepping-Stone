<h1>Komponen Pasif: Resistor, Kapasitor, dan Induktor</h1>

<h2>Daftar Bab Buku 38</h2>

<p><strong>Batas Cakupan:</strong> Teknologi konstruksi, kode penandaan IEC 60062:2016, seri nilai preferensi IEC 60063:2015, toleransi, koefisien suhu (TCR), rating daya dan kurva derating resistor tetap/khusus (carbon, carbon film, metal film, metal oxide, wirewound, SMD, NTC/PTC); parameter dielektrik, ESR, ESL, DC bias, dan umur Arrhenius kapasitor (MLCC C0G/NP0 vs X7R/X5R, elektrolitik aluminium basah/polimer, tantalum, film PET/PP/X/Y, EDLC); material inti, DCR, <em>I</em><sub>sat</sub>, <em>I</em><sub>rms</sub>, dan penandaan induktor daya/choke/ferrite bead; jaringan dasar RC/RL/RLC; derating termal, mode kegagalan, substitusi BOM, dan daftar periksa tinjauan skematik. <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas komponen RF/gelombang mikro (dibahas di Bidang 04 KELISTRIKAN, rumpun Antena, RF, dan Gelombang Radio), desain regulator linier/switching (Buku 39), maupun teknik penyolderan/ESD (Buku 34).</p>


<details>
<summary><h2>Bab 1: Hukum Dasar dan Peran Komponen Pasif dalam Rangkaian Praktis</h2></summary>

<p><strong>Catatan:</strong> Memetakan fungsi resistor, kapasitor, dan induktor pada kondisi DC, transien, dan AC frekuensi rendah–menengah beserta model komponen nyata.</p>

<details>
<summary><h3>A. Perbedaan sifat elemen disipatif (R) dan penyimpan energi (C, L)</h3></summary>
<p><strong>Brief:</strong> R mengubah energi listrik menjadi panas; C dan L menyimpan lalu melepas energi. Uraian menghubungkan perilaku ideal dengan batas komponen nyata pada DC, transien, dan AC frekuensi rendah–menengah.</p>
<h4>Tujuan</h4><p>Membedakan respons R, C, L, menerapkan hubungan tegangan-arus, dan mengenali batas komponen nyata.</p>
<h4>Poin bahasan</h4><ul>
<li>R disipatif: hukum Ohm, energi menjadi panas. C menyimpan energi dalam medan listrik; L dalam medan magnet; keduanya menahan perubahan tegangan atau arus.</li>
<li>DC tunak ideal: C terbuka, L hubung singkat; saat transien, tegangan C dan arus L tidak berubah seketika. Pada AC, reaktansi C turun dan L naik saat frekuensi meningkat.</li>
<li>Komponen nyata memiliki toleransi; kapasitor elektrolit memiliki ESR dan batas arus riak; induktor memiliki DCR, batas arus RMS dan saturasi. Kapasitansi X7R/X5R Kelas II dapat turun akibat bias DC; umur elektrolit dipengaruhi pengeringan dan suhu.</li>
<li>Sumber: IEC 60063:2015; KEMET X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ dan IDC-7328 Datasheet.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>R dalam Ω, C dalam F, L dalam H. Energi ideal: E<sub>C</sub>=½CV² dan E<sub>L</sub>=½LI²; R tidak menyimpan energi. C0G/NP0 Kelas I tidak mengalami bias DC atau penuaan seperti X7R/X5R Kelas II.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan v=Ri, i<sub>C</sub>=C·dv/dt, v<sub>L</sub>=L·di/dt; untuk sinusoidal, |X<sub>C</sub>|=1/(2πfC) dan |X<sub>L</sub>|=2πfL. Periksa kondisi DC/transien, frekuensi, toleransi, suhu, rating arus, dan rugi komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan reaktansi C 10 µF dan L 1 mH pada 1 kHz, lalu jelaskan perubahan relatif saat frekuensi naik. Pada induktor, bedakan batas pemanasan I<sub>rms</sub> dan saturasi I<sub>sat</sub>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro dari rumpun Antena, RF, dan Gelombang Radio; tidak mengulang regulator linier/switching (Buku 39) atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti Batas Cakupan buku dan mendahului Bab 1B; istilah serta modelnya menjadi dasar pemetaan fungsi komponen pada rangkaian praktis.</p>
<h4>Kesalahan umum</h4><p>Menganggap C selalu terbuka dan L selalu hubung singkat, termasuk saat transien; mengabaikan ESR, bias DC, pemanasan, atau saturasi berdasarkan nilai nominal.</p>
  </details>
<details>
<summary><h3>B. Model parasitik dunia nyata: ESL, ESR, dan kapasitansi belitan (Cp)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab penghubung antara model ideal komponen dan perilaku komponen nyata, dengan penekanan pada efek parasitik saat frekuensi berubah.</p>
<h4>Tujuan</h4><p>Mengenali ESR, ESL, dan Cp serta memperkirakan dampaknya pada impedansi, rugi daya, dan resonansi.</p>
<h4>Poin bahasan</h4><ul>
<li>Kapasitor dimodelkan sebagai C, ESR, dan ESL: di bawah resonansi bersifat terutama kapasitif, di atasnya ESL dapat membuatnya induktif. Parasitik bergantung pada konstruksi dan tata letak.</li>
<li>Induktor mencakup L, DCR, dan Cp antarlilitan; Cp membentuk resonansi diri, sehingga model sederhana tidak memadai di atas frekuensi tersebut.</li>
<li>ESR menyebabkan rugi pemanasan akibat arus riak; bedakan dari DCR. Pada elektrolit aluminium, polaritas, pengeringan elektrolit, dan suhu memengaruhi keandalan serta umur.</li>
<li>Periksa kondisi uji, toleransi, arus, dan batas suhu pada lembar data; frekuensi uji tidak otomatis sama dengan frekuensi kerja.</li>
<li>Sumber: TDK Electrolytic Capacitors Technical Primer; KEMET X7R SMD MLCC Datasheet; Vishay Dale IFDC2525DZ Datasheet, Doc. 34633; Vishay IDC-7328 Datasheet, Doc. 34008.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ESR adalah resistansi seri ekuivalen; ESL, induktansi seri ekuivalen kapasitor; Cp, kapasitansi parasitik antarlilitan induktor; DCR, resistansi DC lilitan. Model ini pendekatan rangkaian, bukan pengganti data komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan f₀ = 1/(2π√LC) untuk pendekatan resonansi LC. Bandingkan frekuensi operasi kapasitor dengan resonansi serinya, dan frekuensi induktor dengan resonansi diri akibat L dan Cp. Estimasikan rugi ESR: P = Iᵣₘₛ²·ESR. Identifikasi komponen, ambil parameter beserta kondisi ukurnya dari lembar data, lalu nilai relevansinya pada rentang frekuensi dan arus rangkaian.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kapasitor bernilai nominal sama dengan ESR atau ESL berbeda; prediksi perubahan rugi dan perilaku dekat resonansi. Pada lembar data Vishay, tandai DCR, Iᵣₘₛ, dan Iₛₐₜ; jelaskan mengapa ketiganya tidak saling menggantikan.</p>
<h4>Batas Cakupan</h4><p>Analisis terbatas pada DC, transien, dan AC frekuensi rendah–menengah. Tidak membahas komponen RF/gelombang mikro, regulator linier/switching Buku 39, atau soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemetaan fungsi komponen Bab 1A dan menyiapkan pemilihan komponen serta pembacaan perilaku rangkaian Bab 1C.</p>
<h4>Kesalahan umum</h4><p>Menganggap kapasitor selalu kapasitif, mengabaikan Cp induktor, menyamakan ESR dengan DCR, atau mengabaikan kondisi ukur parameter lembar data.</p>
  </details>
<details>
<summary><h3>C. Analisis impedansi kompleks Z pada domain frekuensi audio–kHz</h3></summary>
<p><strong>Brief:</strong> Blueprint analisis fasor yang menghubungkan model komponen nyata, frekuensi, dan pemilihan komponen untuk rangkaian praktis.</p>
<h4>Tujuan</h4><p>Menghitung dan menafsirkan impedansi resistor, kapasitor, dan induktor pada frekuensi audio–kHz serta mengenali penyimpangan model ideal dari data komponen.</p>
<h4>Poin bahasan</h4><ul>
<li>Rumus Z_R = R, Z_C = 1/(jωC), Z_L = jωL; ω = 2πf. Magnitudo dan fase menunjukkan besar serta hubungan fase tegangan-arus.</li>
<li>Model nyata mencakup ESR kapasitor dan resistansi lilitan induktor. Kapasitansi keramik Kelas II dapat turun akibat bias DC. X7R: ±15% hingga 125 °C; X5R: ±15% hingga 85 °C; C0G/NP0: Kelas I.</li>
<li>Nilai induktansi dibaca bersama DCR, I_sat, dan I_rms. IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I_sat 20,0 A, I_rms 8,6 A; batas arus bukan pengganti analisis Z.</li>
<li>IEC 60062 mencakup kode komponen; IEC 60063 menetapkan seri nilai pilihan E6–E96 per dekade.</li>
<li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay IDC-7328, Doc. 34008.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Z ialah rasio fasor tegangan terhadap arus (Ω), dengan j² = −1. R dalam Ω, C dalam F, L dalam H, f dalam Hz; ESR ialah resistansi seri ekuivalen dan DCR resistansi DC lilitan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan f, ubah ke ω, lalu hitung Z tiap elemen. Rangkaian seri: jumlahkan Z; paralel: jumlahkan 1/Z, lalu ambil kebalikannya. Periksa satuan, magnitudo, dan fase; bandingkan hasil ideal dengan ESR, DCR, toleransi, serta kondisi uji datasheet. Nilai arus uji bukan rating untuk semua frekuensi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk R dan C seri, Z = R − j/(ωC); tentukan magnitudo dan fase pada dua frekuensi audio yang ditetapkan pengajar, lalu ulangi dengan ESR kapasitor. Bandingkan induktor ideal 1,0 µH dengan dampak DCR IDC-7328; jangan anggap I_sat sebagai arus kerja kontinu.</p>
<h4>Batas Cakupan</h4><p>Fokus audio–kHz dan model rangkaian terkumpul; tidak mencakup komponen RF/gelombang mikro, regulator linier/switching Buku 39, atau soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 1B dan menyiapkan Bab 1D: pembacaan Z mendasari perbandingan respons rangkaian nyata dengan perilaku DC dan transien.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan satuan atau fase, memakai rumus DC untuk AC, menganggap kapasitor selalu bernilai nominal, dan menafsirkan batas arus induktor tanpa definisi datasheet.</p>
  </details>
<details>
<summary><h3>D. Energi tersimpan E_C = 1/2 CV² dan E_L = 1/2 LI² serta implikasi keselamatan</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang menghubungkan energi pada kapasitor dan induktor dengan kondisi rangkaian serta tindakan keselamatan saat pengujian.</p>
<h4>Tujuan</h4><p>Menghitung energi tersimpan, mengenali jalur pelepasan, dan memilih pemeriksaan aman sebelum menyentuh rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>Kapasitor menyimpan energi medan listrik bergantung pada C dan kuadrat tegangan sesaat; induktor menyimpan energi medan magnet bergantung pada L dan kuadrat arus sesaat. Saat arus induktor diputus, tegangan dapat meningkat untuk mempertahankan arus.</li><li>Kapasitor elektrolit berpolaritas; ESR, arus riak, dan pengeringan elektrolit memengaruhi pemanasan dan umur. X7R dan X5R dapat kehilangan kapasitansi akibat bias DC, sedangkan C0G/NP0 tidak menunjukkan efek bias DC atau penuaan seperti keduanya.</li><li>Kriteria I_rms dan I_sat berbeda: batas kenaikan suhu bukan batas penurunan induktansi.</li><li>Sumber: TDK Electrolytic Capacitors Technical Primer; KEMET X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX; Vishay Dale IFDC2525DZ dan IDC-7328 Datasheet.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E_C dan E_L ialah energi (J); C (F), V (V), L (H), dan I (A). Gunakan tegangan kapasitor dan arus induktor pada saat yang sama dengan kondisi yang dianalisis.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung E_C = 1/2 CV² dan E_L = 1/2 LI². Samakan satuan, kuadratkan V atau I, lalu kalikan dengan setengah C atau L. Sebelum mengukur, putuskan sumber, lepaskan muatan kapasitor melalui jalur sesuai, lalu ukur tegangannya; jangan hanya mengandalkan waktu tunggu. Jangan memutus arus induktor tanpa jalur pelepasan atau penjepit tegangan yang sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitor 100 µF pada 12 V menyimpan 0,0072 J; induktor 1 mH berarus 1 A menyimpan 0,0005 J. Latihan: hitung perubahan energi saat tegangan menjadi dua kali dan arus menjadi setengah, dengan asumsi C dan L tetap.</p>
<h4>Batas Cakupan</h4><p>Bahas keselamatan energi tersimpan dan model komponen pasif pada DC, transien, serta AC frekuensi rendah–menengah. Tidak mencakup komponen RF/gelombang mikro, regulator linier/switching Buku 39, atau soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Lanjutkan pemetaan fungsi komponen dari Bab 1C ke Bab 1E. Gunakan kondisi DC, transien, dan AC untuk menafsirkan energi sesaat, bukan menggantikan analisis daya.</p>
<h4>Kesalahan umum</h4><p>Jangan menghilangkan faktor 1/2, memakai µF atau mH seolah-olah F atau H, menganggap seluruh energi tersimpan selalu dilepas, atau mengira kapasitor kosong hanya karena sumber dicabut.</p>
  </details>
<details>
<summary><h3>E. Kriteria pemilihan komponen pasif dari spesifikasi skematik ke BOM</h3></summary>
<p><strong>Brief:</strong> Alur mengubah nilai dan kondisi kerja pada skematik menjadi komponen terpilih serta entri BOM yang dapat diverifikasi.</p>
<h4>Tujuan</h4><p>Menyusun kriteria nilai, toleransi, rating, ukuran, dan kode komponen resistor, kapasitor, serta induktor; nilai nominal bukan satu-satunya syarat.</p>
<h4>Poin bahasan</h4><ul><li>Petakan fungsi DC/transien/AC, nilai, toleransi, suhu, tegangan, arus, daya, frekuensi, dan ruang. Cocokkan nilai baku dengan seri E6, E12, E24, E48, atau E96 per dekade (IEC 60063:2015).</li><li>Penandaan IEC 60062:2016: resistor 4/5/6-pita; R/K/M (4R7 = 4,7 Ω; 47K = 47 kΩ); kode 3-digit, 4-digit, dan EIA-96 (dua digit E96 dan huruf pengali). Pengali pink = 10⁻³; kode 3-digit kapasitor juga menyatakan nilai tersandi.</li><li>Kapasitor: C0G/NP0 Kelas I tanpa DC-bias dan aging; X7R (±15% hingga 125 °C) dan X5R (±15% hingga 85 °C) Kelas II. Barium titanate dapat kehilangan kapasitansi akibat DC bias. Elektrolit aluminium berpolaritas; periksa ESR, ripple current, pengeringan, dan umur.</li><li>Induktor: periksa L, toleransi, DCR, Isat, Irms, suhu, dan metode uji. IDC-7328: 1,0 µH ±20%, DCR maks. 9 mΩ, Isat 20,0 A, Irms 8,6 A.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET C1002 X7R dan panduan Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>BOM ialah daftar material; DCR resistansi DC, ESR resistansi seri ekuivalen, Isat arus saat induktansi turun sesuai kriteria lembar data, dan Irms batas arus termal. Sertakan satuan dan toleransi pada nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kondisi terburuk tegangan, arus, daya, suhu, dan frekuensi; pilih rating dengan margin desain. Periksa derating, kurva lembar data, ukuran, footprint, polaritas, kode pemesanan, dan alternatif. Untuk elektrolit, kaidah Arrhenius: suhu turun 10 °C, umur 2×; naik 10 °C, umur 1/2×. IFDC2525DZ diuji pada 100 kHz/0,3 V untuk ≤8,2 µH dan 1 kHz/0,3 V untuk ≥10 µH; Irms terkait ΔT ≤40 °C dan Isat penurunan L0 ≤35%.</p>
<h4>Contoh &amp; latihan</h4><p>Ubah kebutuhan 4,7 Ω menjadi kandidat E-seri dan identifikasi kode 4R7. Untuk X7R, telusuri kapasitansi efektif pada tegangan DC kerja. Bandingkan induktor 1 µH dengan batas arus dan DCR skematik; catat alasan menerima atau menolak kandidat.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 1D tentang model nyata; hasil seleksi menjadi dasar pembahasan komponen dan penerapan pada Bab 2.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan bias DC kapasitor, ESR/ripple elektrolit, suhu, metode uji induktansi, serta perbedaan Isat dan Irms; menyamakan kode nilai dengan kode pemesanan lengkap.</p>
  </details>
</details>


<details>
<summary><h2>Bab 2: Teknologi Konstruksi Resistor Tetap</h2></summary>

<p><strong>Catatan:</strong> Membandingkan material, proses manufaktur, stabilitas termal, dan karakteristik derau dari teknologi resistor utama.</p>

<details>
<summary><h3>A. Resistor carbon composition dan batas toleransi/stabilitas termalnya</h3></summary>
<p><strong>Brief:</strong> Rancang pembahasan yang membedakan nilai nominal, toleransi, dan perubahan akibat suhu; tekankan bahwa batas numerik harus diambil dari lembar data komponen, bukan diasumsikan berlaku bagi semua resistor carbon composition.</p>
<h4>Tujuan</h4><p>Mengenali konstruksi carbon composition, menafsirkan spesifikasi resistansi dan suhu, serta menilai kecocokan komponen menurut kondisi kerja.</p>
<h4>Poin bahasan</h4><ul><li>Carbon composition memakai elemen resistif berbahan komposisi karbon. Periksa konstruksi, rentang nilai, daya, toleransi, dan suhu operasi pada lembar data.</li><li>Toleransi menyatakan rentang nilai saat pengukuran acuan; stabilitas termal menyangkut perubahan nilai akibat perubahan atau paparan suhu.</li><li>Bandingkan derau berdasarkan data pabrikan dan kondisi rangkaian, bukan hanya nama teknologi atau toleransi.</li><li>IEC 60062:2016 dan seri nilai IEC 60063:2015 menjadi konteks identifikasi, bukan spesifikasi kinerja termal.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data pabrikan untuk batas toleransi, suhu, daya, dan derau.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai nominal R<sub>N</sub> ialah nilai acuan; toleransi t adalah persentase terhadap R<sub>N</sub>. Batas awal ideal: R<sub>N</sub>(1−t) hingga R<sub>N</sub>(1+t). Kode R, K, dan M pada IEC 60062 dapat menjadi penanda desimal atau pengali: 4R7 = 4,7 Ω dan 47K = 47 kΩ.</p>
<h4>Rumus &amp; prosedur</h4><p>Ubah t ke desimal, lalu hitung R<sub>min</sub>=R<sub>N</sub>(1−t) dan R<sub>max</sub>=R<sub>N</sub>(1+t). Estimasi suhu ΔR≈R<sub>ref</sub>αΔT hanya jika α dan rentang berlakunya tersedia pada lembar data; ini bukan batas stabilitas jangka panjang.</p>
<h4>Contoh &amp; latihan</h4><p>Resistor 1 kΩ, toleransi ±10%, memiliki batas awal 900–1.100 Ω. Latihan: cari lembar data carbon composition, catat kondisi pengukuran dan suhu, bandingkan batas tertulis dengan hasil hitung, lalu tandai parameter yang tidak dicantumkan.</p>
<h4>Batas Cakupan</h4><p>Membahas resistor tetap carbon composition, toleransi, dan stabilitas termal. Tidak mencakup komponen RF/gelombang mikro dari rumpun Antena, RF, dan Gelombang Radio, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 1 sebagai pengantar perbandingan teknologi konstruksi resistor tetap. Subbab berikutnya dapat membahas teknologi resistor lain tanpa mengulang definisi toleransi.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan toleransi awal dengan koefisien suhu, menganggap batas termal semua resistor karbon identik, atau mencantumkan derau dan suhu maksimum tanpa dukungan lembar data.</p>
  </details>
<details>
<summary><h3>B. Resistor carbon film (CFR): kurva derau dan aplikasi beban umum</h3></summary>
<p><strong>Brief:</strong> Rancang subbab perbandingan CFR yang menuntun pembaca membaca kurva derau, menilai kecocokan untuk beban umum, dan membedakan data terukur dari kesimpulan aplikasi. Letakkan setelah 2A dan sebelum 2C.</p>
<h4>Tujuan</h4><p>Peserta mengenali konstruksi film karbon, membaca kurva derau terhadap frekuensi, dan memilih data spesifikasi tanpa menyamakan derau dengan toleransi resistansi.</p>
<h4>Poin bahasan</h4><ul><li>Konstruksi CFR: lapisan resistif karbon pada inti isolatif dan sambungan terminal. Jangan menetapkan komposisi, geometri alur, atau proses pemangkasan tanpa rujukan produk.</li><li>Pada kurva derau, catat sumbu, satuan, rentang frekuensi, kondisi ukur, dan normalisasi produsen; bedakan derau berlebih dari derau termal.</li><li>Nilai derau terkait resistansi, bandwidth, suhu, dan kebutuhan rangkaian. Untuk beban umum, periksa daya, tegangan kerja, toleransi, koefisien suhu, dan kondisi lingkungan di lembar spesifikasi.</li><li>Penandaan nilai dan seri pilihan mendukung identifikasi, bukan bukti kinerja derau. IEC 60062:2016 menetapkan sistem kode penandaan; IEC 60063:2015 memuat seri angka pilihan per dekade.</li><li>Sumber: IEC 60062:2016, <em>Marking codes for resistors and capacitors</em>; IEC 60063:2015, <em>Preferred number series for resistors and capacitors</em>. Data kurva wajib dirujuk ke lembar spesifikasi CFR yang dipilih editor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CFR (<em>carbon film resistor</em>) ialah resistor tetap dengan elemen resistif berupa film karbon. Kurva derau menyajikan tingkat derau terhadap frekuensi sesuai kondisi ukur sumber. Pertahankan satuan dan notasi lembar spesifikasi; kode nilai IEC bukan kode derau.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan gunakan rumus universal untuk derau berlebih CFR; ikuti besaran, normalisasi, dan prosedur produsen. Catat model, nilai, suhu, bandwidth, serta kondisi uji, lalu bandingkan kurva hanya bila basis ukur sepadan. Untuk daya beban, cocokkan disipasi rancangan dengan rating dan derating produk, bukan kurva derau.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua lembar spesifikasi CFR dengan kondisi ukur berbeda: tandai data tersedia, tentukan sah tidaknya perbandingan langsung, lalu pilih komponen untuk beban resistif biasa berdasarkan rating dan toleransi. Untuk rangkaian peka derau, identifikasi data yang perlu diminta dari produsen.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya resistor tetap CFR, kurva derau, dan beban umum. Jangan menggeneralisasi satu produk atau menetapkan performa tanpa sumber. TIDAK membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Subbab menerapkan konstruksi resistor pada 2A dan menyiapkan perbandingan teknologi di 2C. Kaitkan kode nilai dan seri nominal dengan IEC 60062 serta IEC 60063; keduanya tidak menggantikan spesifikasi derau produk.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut kurva tanpa kondisi ukur, membandingkan sumbu atau bandwidth berbeda, menyamakan toleransi dengan derau, atau menyimpulkan CFR selalu cocok/tidak cocok untuk beban tertentu. Pisahkan fakta standar, data produsen, dan rekomendasi rancangan.</p>
  </details>
<details>
<summary><h3>C. Resistor metal film (MFR): koefisien suhu rendah dan presisi E96</h3></summary>
<p><strong>Brief:</strong> Rancang subbab perbandingan yang menempatkan MFR sebagai teknologi resistor tetap untuk kebutuhan nilai terpilih, perubahan resistansi terhadap suhu terkendali, dan pembacaan kode yang tepat. Tekankan hubungan antara spesifikasi, seri nilai, penandaan, dan pemilihan komponen; bukan panduan fabrikasi.</p>
<h4>Tujuan</h4><p>Jelaskan koefisien suhu, pilih nilai nominal seri E96, dan tafsirkan penandaan tanpa menyamakan toleransi nominal dengan kestabilan suhu.</p>
<h4>Poin bahasan</h4><ul><li>Uraikan film logam sebagai konstruksi resistor tetap; bandingkan teknologi hanya berdasarkan material, proses, kestabilan termal, dan derau yang didukung sumber teknis.</li><li>Koefisien suhu menyatakan perubahan resistansi relatif terhadap perubahan suhu. Rujuk koefisien dan toleransi pada lembar data komponen yang dipilih.</li><li>IEC 60063:2015 menetapkan seri E6, E12, E24, E48, dan E96 per dekade. E96 memiliki 96 nilai nominal per dekade, bukan jaminan toleransi atau koefisien suhu.</li><li>Bedakan kode IEC 60062:2016, termasuk huruf R/K/M dan format EIA-96; tetap periksa spesifikasi komponen.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data produsen resistor yang dipilih untuk contoh. Jangan kaitkan fakta kapasitor atau induktor dengan MFR.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MFR adalah resistor tetap berfilm logam. Koefisien suhu menyatakan perubahan resistansi relatif per perubahan suhu, lazimnya dalam ppm/°C; toleransi membatasi penyimpangan nilai aktual dari nominal. Kode IEC 4R7 berarti 4,7 Ω dan 47K berarti 47 kΩ. EIA-96 memakai dua digit indeks nilai E96 dan satu huruf pengali; ikuti tabel standar.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ΔR/R₀ ≈ αΔT, dengan α sebagai koefisien suhu. Tetapkan nilai nominal, toleransi, dan rentang suhu kerja; hitung perkiraan perubahan resistansi, cocokkan nilai E96, lalu verifikasi batas pada lembar data. Kode nilai saja tidak menunjukkan kinerja.</p>
<h4>Contoh &amp; latihan</h4><p>Pilih nilai E96 untuk sasaran rangkaian, identifikasi nilai terdekat, lalu periksa toleransi dan koefisien suhu pada lembar data. Tafsirkan 4R7 dan 47K serta bedakan dari kode EIA-96.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), mengulang regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Hindari angka kinerja MFR tanpa sumber produsen.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 2B sebagai pembahasan teknologi konstruksi dan arahkan ke Bab 2D untuk perbandingan teknologi berikutnya. Kaitkan E96 dan penandaan dengan pembacaan skema serta pemilihan komponen.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan E96 dengan toleransi tertentu, menganggap koefisien suhu rendah berarti nol, membaca huruf pengali sebagai satuan nilai, atau menganggap kode penandaan membuktikan kestabilan termal maupun derau.</p>
  </details>
<details>
<summary><h3>D. Resistor metal oxide film (MOFR) untuk ketahanan pulsa dan suhu tinggi</h3></summary>
<p><strong>Brief:</strong> Rancang subbab komparatif yang menerangkan konstruksi MOFR dan cara menilai kemampuan pulsa serta suhu dari lembar data, tanpa menyamakan klaim ketahanan dengan batas operasi universal.</p>
<h4>Tujuan</h4><p>Menguraikan susunan umum MOFR, parameter pemilihan, dan kesesuaiannya dengan beban serta lingkungan kerja.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi konstruksi pada sumber pabrikan: inti isolator, lapisan resistif oksida logam, pemangkasan resistansi, tutup terminal, dan pelapis pelindung.</li><li>Bandingkan MOFR dengan film karbon dan film logam memakai data sepadan; bahas toleransi, koefisien suhu, derau, daya, dan perilaku pulsa hanya jika tersedia.</li><li>Nilai ketahanan pulsa berdasarkan bentuk gelombang, durasi, energi, resistansi, suhu awal, dan kurva batas pulsa pabrikan. Suhu maksimum bukan izin operasi kontinu pada semua daya.</li><li>Pisahkan nilai nominal, kondisi uji, derating daya terhadap suhu, batas pulsa, dan ketidakpastian sumber dalam tabel pembacaan lembar data.</li><li>Sumber: IEC 60062:2016 untuk notasi nilai resistor; performa MOFR harus dirujuk ke lembar data pabrikan, sebab standar penandaan tidak menetapkan ketahanan pulsa atau suhu.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MOFR ialah resistor tetap dengan elemen resistif berbasis oksida logam; komposisi, geometri, dan batas kinerja berbeda antarseri. Gunakan R (ohm), P (watt), T (°C), dan t (sekon). Kode 4R7 berarti 4,7 Ω menurut IEC 60062:2016.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk beban resistif, hitung P = V²/R atau P = I²R. Energi pulsa E = ∫p(t)dt; untuk daya konstan, E = P·t. Catat bentuk dan durasi pulsa, bandingkan dengan kurva atau tabel pulsa seri terkait, lalu periksa derating terhadap suhu sekitar. Jangan mengekstrapolasi di luar data pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Pilih MOFR dari tiga lembar data nyata untuk rangkaian berpulsa berulang. Hitung daya dan energi pulsa, periksa suhu serta jeda antarpulsa terhadap batas yang dinyatakan, dan identifikasi data yang belum tersedia. Jangan menetapkan kelulusan tanpa kurva yang sesuai.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya resistor tetap MOFR dan evaluasi data pabrikannya; kecualikan komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 2C sebagai pembanding teknologi film dan sebelum Bab 2E. Hubungkan pemilihan material serta proses pada Bab 2 dengan kestabilan termal, derau, dan batas beban.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan rating daya kontinu dengan rating pulsa, anggap batas suhu atau derau semua MOFR identik, atau simpulkan keunggulan tanpa membandingkan kondisi uji dan seri komponen yang setara.</p>
  </details>
<details>
<summary><h3>E. Resistor wirewound dan thick/thin-film SMD (0805, 0603, 0402)</h3></summary>
<p><strong>Brief:</strong> Rancang perbandingan teknologi, bukan katalog komponen: hubungkan bahan dan proses dengan toleransi, stabilitas termal, derau, ukuran, serta batas pemilihan.</p>
<h4>Tujuan</h4><p>Membedakan wirewound, thick-film, dan thin-film, membaca penandaan relevan, serta memilih parameter untuk pemeriksaan rangkaian dan lembar data.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan kawat resistif yang dililitkan pada inti dengan lapisan resistif pada substrat; hubungkan proses dengan toleransi dan kestabilan tanpa menyamaratakan produk.</li><li>Bahas pengaruh bahan, suhu, dan konstruksi terhadap resistansi serta derau. Verifikasi spesifikasi; ukuran 0805, 0603, atau 0402 saja tidak menentukan mutu.</li><li>Latih kode IEC dan pemilihan nilai seri E. Penandaan SMD bergantung ukuran dan pabrikan; konfirmasi dengan kode atau lembar data.</li><li>Sumber: IEC 60062:2016, Marking codes for resistors and capacitors; IEC 60063:2015, Preferred number series for resistors and capacitors.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Wirewound memakai kawat resistif; thick-film dan thin-film memakai lapisan resistif dengan proses berbeda. 0805, 0603, dan 0402 adalah kode ukuran kemasan, bukan nilai resistansi. IEC 60062 menetapkan notasi 4R7 = 4,7 Ω dan 47K = 47 kΩ; E6, E12, E24, E48, dan E96 adalah seri nilai pilihan per dekade menurut IEC 60063.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkirakan disipasi dengan P = I²R atau P = V²/R; bandingkan dengan rating dan derating suhu pada lembar data. Catat nilai nominal, toleransi, suhu kerja, daya, dan teknologi. Bandingkan derau memakai data pabrikan atau hasil ukur pada kondisi setara; bedakan derau termal dari derau berlebih akibat konstruksi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 4R7, R menandai desimal. Pilih kandidat seri E sesuai kebutuhan dan hitung disipasi pada arus rangkaian. Susun tabel wirewound, thick-film, dan thin-film berdasarkan data lembar data; tandai parameter yang tidak dinyatakan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada konstruksi resistor tetap dan pemilihan komponen; tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan perbandingan teknologi resistor pada Bab 2D dan menyiapkan pembaca ke Bab 3. Gunakan istilah toleransi, stabilitas, dan derau secara konsisten.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap ukuran kemasan menentukan teknologi atau setiap huruf sebagai kode nilai tanpa standar; jangan memilih hanya dari nilai Ω. Bedakan rating daya dari disipasi aktual dan bandingkan derau pada kondisi ukur sepadan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 3: Kode Warna, Penandaan SMD, dan Seri Nilai Standar IEC 60062/60063</h2></summary>

<p><strong>Catatan:</strong> Membahas pembacaan dan penulisan nilai resistor melalui gelang warna 4/5/6-pita, kode SMD 3/4-digit, kode huruf R/K/M, EIA-96, dan seri E.</p>

<details>
<summary><h3>A. Sistem gelang warna 4-pita (E12/E24) dan 5-pita (E48/E96) IEC 60062:2016</h3></summary>
<p><strong>Brief:</strong> Rancang subbab praktik untuk membaca, menuliskan, dan memeriksa nilai resistor berpita; tekankan urutan gelang, digit signifikan, pengali, toleransi, serta hubungan seri E dengan pemilihan nilai.</p>
<h4>Tujuan</h4><p>Membaca kode resistor 4- dan 5-pita menurut IEC 60062:2016, menghitung nilai nominal serta batas toleransi, dan membedakan seri E6–E96 per dekade menurut IEC 60063:2015.</p>
<h4>Poin bahasan</h4><ul><li>Orientasi: gelang toleransi biasanya terpisah; mulai dari gelang pertama, bukan hanya berdasarkan jarak.</li><li>Empat pita: dua digit signifikan, pengali, toleransi; lima pita: tiga digit signifikan, pengali, toleransi. Pita keenam, jika ada, menandai koefisien suhu.</li><li>Uraikan tabel warna digit, pengali, dan toleransi IEC 60062; emas/perak dapat menjadi pengali pecahan atau penanda toleransi sesuai posisi.</li><li>E12/E24 memiliki pilihan nilai lebih renggang daripada E48/E96. Seri E menyatakan nilai pilihan per dekade, bukan jumlah gelang atau kode toleransi.</li><li>Sumber: IEC 60062:2016, Ed. 6.0 (Juli 2016), dan IEC 60063:2015.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>nom</sub> = angka signifikan × pengali, dengan toleransi ±p%. Empat pita memakai dua digit, lima pita tiga digit. Rentang toleransi ialah R<sub>nom</sub>(1 ± p/100), bukan nilai ukur pasti.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat urutan warna, petakan pita menurut tabel standar, lalu kalikan digit signifikan dengan pengali. Hitung batas bawah dan atas; cocokkan dengan nilai seri E pada dekade sesuai tanpa membulatkan sebelum memeriksa batas.</p>
<h4>Contoh &amp; latihan</h4><p>Merah–ungu–cokelat–emas: 27 × 10 Ω = 270 Ω ±5%, rentang 256,5–283,5 Ω. Latihan: uraikan cokelat–hitam–hitam–merah–cokelat; tentukan toleransi, rentang, dan seri E yang relevan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada gelang dan seri nilai; kode SMD, EIA-96, serta R/K/M dibahas berikutnya. Tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pengenalan komponen Bab 2 dan menyiapkan Bab 3B tentang penandaan SMD; hasil pembacaan menjadi masukan pemilihan resistor dalam rangkaian.</p>
<h4>Kesalahan umum</h4><p>Uji kesalahan arah baca, pertukaran digit signifikan dan pengali, pengabaian toleransi, serta anggapan bahwa E12/E24 adalah kode warna atau menjamin nilai aktual.</p>
  </details>
<details>
<summary><h3>B. Gelang ke-6 untuk koefisien suhu TCR (ppm/K) dan pengali perak/emas/pink</h3></summary>
<p><strong>Brief:</strong> Panduan produksi subbab untuk membedakan gelang TCR dari gelang pengali, membaca penandaan enam pita, dan memeriksa nilai dengan tabel IEC 60062.</p>
<h4>Tujuan</h4><p>Menentukan fungsi enam gelang, membaca TCR dalam ppm/K, dan membedakan pengali perak, emas, pink dari toleransi serta TCR.</p>
<h4>Poin bahasan</h4><ul><li>Pola enam pita: tiga angka signifikan, pengali, toleransi, lalu TCR. Tentukan arah baca dari gelang toleransi yang terpisah atau posisi penandaan.</li><li>TCR menyatakan perubahan relatif resistansi terhadap suhu; ppm/K berarti bagian per sejuta per kelvin, bukan nilai resistansi atau toleransi.</li><li>Perak, emas, dan pink adalah pengali pecahan bila berada di posisi pengali; pita keenam kode enam pita menyatakan TCR.</li><li>Latih pembacaan, pencatatan nilai nominal dan TCR secara terpisah, lalu verifikasi dengan tabel kode warna dan penandaan IEC.</li><li>Sumber: IEC 60062:2016, Marking codes for resistors and capacitors, edisi 6.0.</li></ul>
<h4>Definisi &amp; notasi</h4><p>TCR (koefisien suhu resistansi) lazim dinyatakan dalam ppm/K. Pada posisi pengali menurut tabel IEC 60062: perak ×0,01, emas ×0,1, pink ×0,001.</p>
<h4>Rumus &amp; prosedur</h4><p>Enam pita: R₀ = (100a + 10b + c) × m; a–c ialah angka signifikan dan m pengali. Catat pita kelima sebagai toleransi, keenam sebagai TCR. Perkiraan perubahan: ΔR ≈ R₀ × α × ΔT, dengan α = TCR × 10⁻⁶/K dan ΔT dalam K. Jangan gunakan pita TCR sebagai pengali.</p>
<h4>Contoh &amp; latihan</h4><p>Cokelat–hitam–hitam–cokelat–cokelat–merah: tiga angka memberi 100; pengali cokelat ×10 menghasilkan 1 kΩ. Pita kelima menyatakan toleransi menurut tabel; merah keenam adalah kode TCR, bukan pengali. Cari nilai TCR merah pada tabel IEC dan tulis dalam ppm/K.</p>
<h4>Batas Cakupan</h4><p>Bahas gelang resistor, TCR, dan pengali yang disebutkan saja; tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching Buku 39, maupun soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 3A tentang pembacaan kode dan menyiapkan Bab 3C tentang penandaan lain; kaitkan hasil pembacaan dengan pemilihan resistor sesuai rentang suhu kerja.</p>
<h4>Kesalahan umum</h4><p>Hindari membalik arah baca, memakai pita keenam sebagai pengali, menyamakan TCR dengan toleransi, atau menganggap kode warna pengali berlaku pada semua posisi gelang.</p>
  </details>
<details>
<summary><h3>C. Penandaan resistor SMD 3-digit, 4-digit, dan kode huruf desimal (4R7, 47K)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab panduan baca-tulis penandaan resistor SMD; tekankan posisi digit, pengali, satuan, dan pemeriksaan kewajaran hasil.</p>
<h4>Tujuan</h4><p>Uraikan kode resistor SMD 3-digit, 4-digit, dan huruf desimal; tulis nilainya tanpa ambigu serta kenali EIA-96 tanpa mencampuradukkannya dengan kode digit.</p>
<h4>Poin bahasan</h4><ul><li>Pola 3-digit: dua digit signifikan dan digit pengali; pola 4-digit: tiga digit signifikan dan digit pengali. Hitung nilai dalam ohm.</li><li>R menandai desimal dalam ohm; K dan M menandai desimal sekaligus satuan. Contoh: 4R7 = 4,7 Ω; 47K = 47 kΩ.</li><li>Bedakan kode resistor dari kode kapasitor 3-digit. EIA-96 memakai dua digit indeks E96 dan satu huruf pengali; periksa tabel acuan, jangan menebak indeks.</li><li>Latihan: identifikasi kode, pisahkan angka signifikan dan pengali, hitung nilai, lalu cocokkan notasi dengan satuan dan konteks komponen.</li><li>Sumber: IEC 60062:2016, Ed. 6.0; IEC 60063:2015.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Digit signifikan membentuk nilai; digit terakhir kode numerik menyatakan pangkat pengali. R, K, atau M menunjukkan letak desimal dan skala satuan. Nyatakan hasil dalam Ω, kΩ, atau MΩ, dengan spasi antara angka dan satuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Kode 3-digit: gabungkan dua digit pertama menjadi a, lalu hitung a × 10ⁿ Ω; n adalah digit ketiga. Kode 4-digit: gabungkan tiga digit pertama menjadi a, dengan digit keempat sebagai n. Kode huruf: letakkan desimal pada huruf, lalu terapkan skala satuannya. Periksa jumlah karakter dan jenis kode sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>472 = 47 × 10² Ω = 4,7 kΩ; 1001 = 100 × 10¹ Ω = 1 kΩ. Bandingkan dengan 4R7 = 4,7 Ω dan 47K = 47 kΩ. Uraikan satu kode baru dari setiap pola dan tuliskan hasil beserta satuannya.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya penandaan resistor SMD dan pengenalan EIA-96; jangan kembangkan kode warna, toleransi, seri nilai E, atau pemilihan komponen. TIDAK membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Subbab mengikuti Bab 3B dan mendahului Bab 3D. Hubungkan pola kode dengan pembacaan kode warna sebelumnya; rujuk seri E pada bagian terkait tanpa mengulanginya.</p>
<h4>Kesalahan umum</h4><p>Jangan membaca digit pengali sebagai angka signifikan, menyamakan kode kapasitor dengan resistor, atau menafsirkan R/K/M tanpa satuan. Kenali pola sebelum menghitung; format penandaan tidak selalu sama.</p>
  </details>
<details>
<summary><h3>D. Dekode presisi EIA-96 (dua digit indeks E96 plus huruf pengali)</h3></summary>
<p><strong>Brief:</strong> Membaca kode resistor SMD EIA-96 dengan menautkan indeks seri E96 ke huruf pengali.</p>
<h4>Tujuan</h4><p>Menguraikan kode tiga karakter menjadi resistansi, satuan, dan notasi setara tanpa menyamakannya dengan kode digit biasa.</p>
<h4>Poin bahasan</h4><ul><li>Struktur: dua digit indeks seri E96 diikuti huruf pengali; indeks dicari pada tabel, bukan dibaca sebagai angka.</li><li>E96 memiliki 96 nilai pilihan per dekade menurut IEC 60063:2015.</li><li>Pengali: X = 0,1; Y = 0,01; Z = 0,001; A = 1; B = 10; C = 100; D = 1.000; E = 10.000; F = 100.000.</li><li>Sumber: IEC 60062:2016, Ed. 6.0; IEC 60063:2015.</li></ul>
<h4>Definisi &amp; notasi</h4><p>EIA-96 menandai resistor dengan dua digit posisi nilai E96 dan satu huruf faktor pengali. Hasil dinyatakan dalam ohm (Ω), atau ditulis ringkas dalam kΩ maupun MΩ.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat indeks dan huruf; cari nilai dasar indeks pada tabel E96; kalikan dengan faktor huruf; nyatakan hasil dalam Ω, lalu konversikan ke kΩ atau MΩ bila sesuai. Indeks bukan nilai resistansi mandiri.</p>
<h4>Contoh &amp; latihan</h4><p>10B: indeks 10 bernilai 124 pada tabel E96; B = ×10, sehingga 1.240 Ω atau 1,24 kΩ. Latihan: uraikan 01C memakai tabel E96, tulis hasil dalam ohm dan kΩ, lalu periksa posisi desimal dan satuannya.</p>
<h4>Batas Cakupan</h4><p>Fokus pada dekode resistor EIA-96; tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan penandaan SMD Bab 3C dan menyiapkan perbandingan sistem kode serta seri nilai Bab 3E. Hubungkan hasil dekode dengan kode 3/4-digit tanpa menyamakan aturannya.</p>
<h4>Kesalahan umum</h4><p>Hindari membaca dua digit sebagai nilai langsung, salah memilih faktor huruf, melewatkan tabel indeks E96, atau keliru mengubah Ω menjadi kΩ.</p>
  </details>
<details>
<summary><h3>E. Seri bilangan preferensi E6, E12, E24, dan E96 menurut IEC 60063:2015</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan memilih dan menafsirkan nilai standar per dekade, bukan daftar tabel lengkap.</p>
<h4>Tujuan</h4><p>Membedakan kerapatan E6, E12, E24, E96 dan memilih nilai resistor atau kapasitor dari hasil perhitungan.</p>
<h4>Poin bahasan</h4><ul><li>Nilai nominal tersebar logaritmik per dekade; jumlahnya bertambah dari E6 ke E96: masing-masing 6, 12, 24, dan 96 nilai. Seri lebih rapat memberi pilihan lebih halus.</li><li>Penerapan pada resistor dan kapasitor, kaitan nilai dengan toleransi, serta pemetaan hasil hitung ke nilai seri dengan penskalaan antar-dekade dan pemeriksaan nilai aktual terhadap toleransi.</li><li>Sumber: IEC 60063:2015, <em>Preferred number series for resistors and capacitors</em>; IEC 60062:2016 untuk konteks penandaan nilai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>E diikuti angka menyatakan banyaknya nilai nominal dalam satu dekade: E6 = 6, E12 = 12, E24 = 24, E96 = 96. Dekade memiliki rasio batas 10:1, misalnya 10 Ω–100 Ω. Nilai seri berupa angka preferensi dikalikan pangkat sepuluh sesuai dekade; penandaan komponen mengikuti aturan kode, bukan nama seri E.</p>
<h4>Rumus &amp; prosedur</h4><p>Posisi ideal ke-n dari N posisi per dekade: 10 × 10<sup>n/N</sup>, n = 0 hingga N−1. IEC menetapkan nilai preferensi nominal; rumus menjelaskan jarak logaritmik, bukan pengganti tabel standar. Hitung nilai rangkaian, tentukan dekade, pilih nilai seri terdekat, lalu periksa toleransi dan spesifikasi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk hasil resistor antara 1 kΩ dan 10 kΩ, tentukan dekade, bandingkan kandidat E12 dan E96, lalu pilih berdasarkan toleransi yang disyaratkan. Ulangi untuk kapasitor, dengan satuan dan nilai nominal.</p>
<h4>Batas Cakupan</h4><p>Tidak memuat tabel lengkap, kode warna, kode SMD, atau penilaian mutu komponen; juga tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 3D dan mendahului Bab 3F. Gunakan hasil pemilihan nominal saat membaca kode warna atau penandaan SMD pada Bab 3.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan angka E dengan toleransi pasti, menganggap semua hasil rumus tercantum persis dalam seri, atau menggeser dekade tanpa mengalikan nilai dengan faktor sepuluh.</p>
  </details>
<details>
<summary><h3>F. Strategi pembulatan nilai hitung ke stok standar terdekat</h3></summary>
<p><strong>Brief:</strong> Panduan memilih nilai komponen standar setelah perhitungan, dengan mempertimbangkan fungsi rangkaian, seri E, dan toleransi.</p>
<h4>Tujuan</h4><p>Memilih resistor hasil hitung yang tersedia pada seri standar, menilai selisihnya, dan mencatat keputusan untuk pemeriksaan serta perakitan.</p>
<h4>Poin bahasan</h4><ul>
<li>Nilai hasil hitung berbeda dari nilai nominal; pembulatan mengubah parameter rangkaian, sehingga uji terhadap batas desain.</li>
<li>Pilih seri E sesuai ketelitian dan stok. IEC 60063 menetapkan E6, E12, E24, E48, dan E96 per dekade.</li>
<li>Bandingkan kandidat di bawah dan di atas nilai hitung. Prioritaskan batas fungsi rangkaian, lalu penyimpangan relatif terkecil.</li>
<li>Catat satuan dan toleransi; cocokkan penandaan fisik menurut IEC 60062, bukan sebagai aturan pembulatan.</li>
<li>Sumber: IEC 60063:2015; IEC 60062:2016.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Nilai hitung, R<sub>h</sub>, adalah hasil rancangan; R<sub>s</sub> adalah kandidat nilai nominal stok. Penyimpangan relatif = |R<sub>s</sub> − R<sub>h</sub>|/R<sub>h</sub> × 100%. Seri E menyusun nilai pilihan berulang per dekade; toleransi adalah rentang terhadap nilai nominal, bukan selisih pembulatan.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan seri E dan dekade R<sub>h</sub>, lalu cari nilai standar terdekat di kedua sisi. Hitung penyimpangan relatif; gugurkan kandidat yang melanggar batas fungsi atau toleransi desain. Pilih kandidat tersisa dengan penyimpangan terkecil, verifikasi rangkaian, dan dokumentasikan nilai nominal serta toleransi. Jika tak ada yang memenuhi batas, revisi desain atau gunakan seri lebih rapat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk nilai hitung 6,6 kΩ pada seri E12, bandingkan 5,6 kΩ dan 6,8 kΩ. Penyimpangannya sekitar 15,2% dan 3,0%; 6,8 kΩ lebih dekat, tetapi dampak rangkaian tetap harus diperiksa. Latihan: ulangi untuk 3,3 kΩ pada E6 dan nyatakan selisih relatifnya.</p>
<h4>Batas Cakupan</h4><p>Contoh terbatas pada nilai nominal resistor. Tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 3E tentang seri nilai standar dan mengantar ke Bab 4. Pembacaan gelang warna, kode SMD, dan kode huruf dibahas sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Membulatkan tanpa memeriksa seri E, batas fungsi, atau toleransi; mencampur satuan; serta menganggap kode penandaan menentukan nilai yang sebaiknya dipilih.</p>
  </details>
</details>


<details>
<summary><h2>Bab 4: Toleransi, Koefisien Suhu (TCR), dan Analisis Nilai Ekstrem</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan dampak akumulasi toleransi manufaktur, pergeseran suhu operasi, dan penuaan terhadap kinerja rangkaian pembagi dan pengukur.</p>

<details>
<summary><h3>A. Distribusi toleransi ±5%, ±1%, ±0,5%, dan ±0,1% dalam analisis worst-case</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan analisis nilai ekstrem untuk menunjukkan dampak toleransi komponen pada keluaran pembagi tegangan dan pengukur; hasilnya berupa rentang, bukan sebaran statistik atau jaminan akurasi alat.</p>
<h4>Poin bahasan</h4><ul>
<li>Untuk nominal X dan toleransi t, rentang relatif ±5%, ±1%, ±0,5%, atau ±0,1% adalah X(1−t) hingga X(1+t), dengan t fraksi toleransi.</li>
<li>Hitung Vout = Vin·R2/(R1+R2) pada kombinasi batas R1 dan R2; toleransi keduanya tidak otomatis saling meniadakan.</li>
<li>Pisahkan toleransi awal dari pergeseran suhu dan penuaan. Kapasitor X7R dan X5R berubah kapasitansinya akibat DC-bias; elko dipengaruhi pengeringan elektrolit dan suhu.</li>
<li>Toleransi induktansi bukan batas arus. Datasheet IDC-7328: 1,0 µH ±20%, DCR maks 9 mΩ, I_sat 20,0 A, I_rms 8,6 A.</li>
<li>Sumber: IEC 60063:2015; IEC 60062:2016; lembar data KEMET X7R dan Vishay IDC-7328; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Toleransi ±t adalah batas penyimpangan dari nominal, bukan peluang nilai berada di batas. Seri E6, E12, E24, E48, dan E96 menetapkan nilai pilihan per dekade, bukan kelas toleransi. Kode penandaan menunjukkan nominal, bukan kondisi aktual komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan nominal, toleransi, rentang suhu, dan kondisi ukur tiap komponen. Untuk pembagi, hitung R1,min=R1(1−t1) dan R1,maks=R1(1+t1), lalu evaluasi rumus Vout pada kombinasi batas untuk memperoleh minimum dan maksimum. Ulangi dengan batas Vin dan parameter lain bila ditentukan. Laporkan rentang keluaran dan bandingkan dengan batas ukur; jangan menjumlahkan langsung persentase toleransi pada rasio nonlinear.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pembagi 10 kΩ/10 kΩ dengan Vin tetap, hitung rentang Vout saat kedua resistor bertoleransi ±5%, ±1%, ±0,5%, lalu ±0,1%. Uji variasi Vin secara terpisah dan bandingkan lebar rentang. Latihan lanjutan: identifikasi nominal dari penandaan tanpa menganggapnya sebagai hasil pengukuran.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), soldering, maupun ESD (Buku 34). Suhu dan penuaan disebut sebagai sumber pergeseran, tanpa pemodelan rinci.</p>
<h4>Keterkaitan</h4><p>Ditempatkan sesudah Bab 3 dan sebelum Bab 4B. Rentang worst-case menjadi dasar pembahasan pengaruh TCR, suhu operasi, dan penuaan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap toleransi sebagai distribusi normal, hanya memakai nominal, mengabaikan kombinasi batas, atau mencampur toleransi awal dengan TCR. Kode nilai komponen tidak menunjukkan rating tegangan, arus, atau suhu.</p>
  </details>
<details>
<summary><h3>B. Perhitungan pergeseran resistansi akibat TCR: ΔR = R_0 · α · ΔT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung perubahan resistansi akibat suhu dan menilai dampaknya pada rasio pembagi tegangan serta pembacaan rangkaian pengukur, terpisah dari toleransi awal dan penuaan.</p>
<h4>Poin bahasan</h4><ul><li>TCR positif atau negatif, lazim dalam ppm/°C; 1 ppm = 10⁻⁶.</li><li>Tentukan R_0 pada suhu acuan, α dari spesifikasi, dan ΔT bertanda.</li><li>Gunakan model linear dalam rentang suhu yang dinyatakan; pahami keterbatasannya.</li><li>Hitung perubahan tiap resistor sebelum rasio keluaran; bedakan nilai nominal, batas toleransi, dan penuaan.</li><li>Sumber: IEC 60062:2016 untuk penafsiran kode nilai komponen; lembar data resistor untuk nilai TCR dan kondisi pengujiannya.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_0 adalah resistansi pada suhu acuan; ΔR perubahan resistansi; α koefisien suhu relatif per °C; ΔT = T_operasi − T_acuan. α positif bersama ΔT positif menghasilkan ΔR positif. Ambil α dari lembar data, bukan dari kode nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔR = R_0 · α · ΔT, lalu R(T) = R_0 + ΔR = R_0(1 + αΔT). Samakan satuan dengan mengubah ppm/°C menjadi ppm × 10⁻⁶/°C. Catat suhu acuan dan rentang operasi; hitung tiap resistor memakai α masing-masing. Untuk toleransi, hitung batas awal dahulu, lalu terapkan pergeseran suhu. Model linear hanya pendekatan dalam rentang yang dinyatakan pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: R_0 = 10 kΩ pada 25 °C, α = +100 ppm/°C, T_operasi = 65 °C. ΔT = 40 °C; ΔR = 10.000 × 100 × 10⁻⁶ × 40 = 40 Ω, sehingga R(T) ≈ 10,04 kΩ. Latihan: ulangi dengan α = −50 ppm/°C, lalu hitung perubahan rasio pembagi dengan resistor kedua tetap.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Penuaan merupakan sumber perubahan terpisah, bukan bagian persamaan TCR.</p>
<h4>Keterkaitan</h4><p>Melanjutkan identifikasi nominal Bab 4A dan menyiapkan analisis nilai ekstrem Bab 4C. Kode IEC mengenali nilai nominal, tetapi tidak menggantikan spesifikasi TCR.</p>
<h4>Kesalahan umum</h4><p>Hindari mencampur ppm dengan persen, mengabaikan tanda ΔT, memakai suhu operasi sebagai R_0, atau menerapkan α di luar rentang spesifikasi. Jangan menjumlahkan perubahan resistor langsung untuk memperoleh galat rasio pembagi.</p>
  </details>
<details>
<summary><h3>C. Efek penuaan (load life stability) dan kelembapan pada resistor film</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menilai perubahan resistansi resistor film akibat beban dan kelembapan serta dampaknya pada pembagi tegangan dan pengukur; bedakan toleransi awal dari drift pemakaian.</p>
<h4>Poin bahasan</h4><ul><li>Load life stability ialah perubahan resistansi setelah uji beban produsen; rujuk durasi, suhu, daya, dan batas perubahan pada lembar data, bukan sifat universal semua film.</li><li>Kelembapan dapat memengaruhi badan, pelindung, atau permukaan komponen; gunakan kondisi uji dan batas kelembapan produsen.</li><li>Perubahan R1 atau R2 menggeser Vout; pada pengukur, perubahan rasio atau resistansi masukan dapat menimbulkan galat.</li><li>Analisis ekstrem memakai batas produsen. Pisahkan variasi awal, drift beban, dan pengaruh lingkungan; jangan menjumlahkannya tanpa memastikan basis dan kondisi uji sebanding.</li><li>Sumber: IEC 60062:2016 untuk kode penandaan resistor; IEC 60063:2015 untuk seri nilai preferensi. Spesifikasi load life dan kelembapan harus dirujuk pada lembar data resistor film yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R0 ialah resistansi acuan sebelum uji; R1 ialah nilai setelah uji. Drift relatif: δ=(R1−R0)/R0. Toleransi awal t membatasi penyimpangan nilai awal; load life stability menyatakan perubahan setelah paparan beban pada kondisi uji tertentu.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagi: Vout=Vin·R2/(R1+R2). Tentukan R1,min, R1,max, R2,min, dan R2,max dari toleransi awal serta drift tervalidasi; hitung kombinasi batas untuk Vout,min dan Vout,max. Catat suhu, durasi, kelembapan, daya, dan metode pengukuran; drift tidak selalu linear terhadap waktu.</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel uji pembagi berdasarkan nilai nominal dan toleransi pada lembar data pilihan. Hitung batas Vout sebelum dan sesudah drift terukur, lalu tentukan resistansi paling berpengaruh. Jangan menetapkan hasil tanpa data komponen.</p>
<h4>Batas Cakupan</h4><p>Bahas resistor film, kestabilan nilai, pembagi, dan pengukur; tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Subbab ini meneruskan toleransi dan TCR dari Bab 4B menuju analisis nilai ekstrem pada Bab 4D. Bedakan drift penuaan dari perubahan suhu reversibel.</p>
<h4>Kesalahan umum</h4><p>Menyamakan toleransi awal dengan drift; menganggap ketahanan kelembapan semua resistor film setara; menerapkan kondisi uji satu produsen pada komponen lain; atau mengabaikan perubahan kedua resistor pembagi.</p>
  </details>
<details>
<summary><h3>D. Pencocokan rasio (ratio matching) pada pembagi tegangan dan jembatan</h3></summary>
<p><strong>Brief:</strong> Rancang subbab produksi yang menghubungkan toleransi, perubahan suhu, dan penuaan dengan ketepatan rasio komponen. Tekankan pemilihan, pengukuran, serta verifikasi rangkaian; bukan katalog komponen.</p>
<h4>Tujuan</h4><p>Pembaca menilai dampak ketidakcocokan resistor pada keluaran pembagi dan keseimbangan jembatan, serta menyusun prosedur pencocokan sesuai kebutuhan ukur.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan toleransi absolut dan galat rasio: penyimpangan searah dapat mempertahankan rasio lebih baik daripada penyimpangan berbeda.</li><li>Rasio pembagi menentukan tegangan keluaran; pergeseran rasio bergantung pada perubahan relatif kedua resistor, bukan toleransi masing-masing secara terpisah.</li><li>Jembatan membandingkan dua rasio. Selisih TCR pasangan memengaruhi respons suhu, sedangkan penuaan mengubah nilai dari waktu ke waktu.</li><li>Pilih pasangan dari seri nilai dan kode penandaan, tetapi jangan samakan keterbacaan kode dengan kecocokan. Ukur, catat kondisi ukur, dan periksa ulang pada suhu operasi.</li><li>Sumber: IEC 60063:2015, seri nilai pilihan E6–E96; IEC 60062:2016, kode penandaan resistor; bahan Bab 4 tentang toleransi, TCR, dan nilai ekstrem.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk pembagi, R1 dan R2 adalah resistor, Vin masukan, dan Vout tegangan pada R2; rasio k = R2/(R1 + R2). Pada jembatan, rasio lengan R1/R2 dan R3/R4 sama saat seimbang dalam model ideal. TCR menyatakan perubahan relatif resistansi per perubahan suhu.</p>
<h4>Rumus &amp; prosedur</h4><p>Vout = Vin·R2/(R1 + R2). Untuk perubahan kecil, Δk/k ≈ (1−k)(ΔR2/R2 − ΔR1/R1). Tetapkan batas galat keluaran atau ketidakseimbangan, pilih nilai nominal, ukur pasangan dengan alat dan kondisi tercatat, hitung rasio terukur, lalu evaluasi dengan TCR dan suhu kerja. Nilai nominal atau ukuran kemasan sama tidak menjamin TCR sama.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk pembagi dengan R1 = R2 nominal, hitung Vout ideal dan tentukan arah perubahan saat R1 naik relatif terhadap R2. Bandingkan dua pasangan terukur, pilih rasio yang paling dekat target, lalu jelaskan pemeriksaan suhu sebelum digunakan pada jembatan pengukur.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya pembagi tegangan dan jembatan pengukur; jangan membahas komponen RF atau gelombang mikro, regulator linier/switching (Buku 39), maupun soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Terapkan toleransi dan TCR Bab 4A–C pada rasio rangkaian, lalu siapkan analisis nilai ekstrem Bab 4E. Bedakan pencocokan rasio dari pemilihan nilai absolut.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap resistor bertoleransi sama pasti cocok, mengabaikan suhu, penuaan, atau ketidakpastian alat ukur, maupun mengganti hasil ukur dengan nilai nominal saat target rasio ketat.</p>
  </details>
<details>
<summary><h3>E. Teknik seri-paralel untuk mencapai nilai non-standar dengan toleransi rapat</h3></summary>
<p><strong>Brief:</strong> Rancang panduan pemilihan jaringan komponen pasif untuk memperoleh nilai sasaran, lalu menilai toleransi, suhu, penuaan, dan batas operasi dalam rangkaian pembagi serta pengukur.</p>
<h4>Tujuan</h4><p>Membandingkan komponen tunggal seri E dengan kombinasi seri-paralel, menghitung nilai nominal dan rentang terburuk, serta memilih jaringan sesuai fungsi dan spesifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan seri E6–E96 menurut IEC 60063 sebagai titik awal; seri nilai tidak menjamin toleransi tertentu.</li><li>Hitung batas atas-bawah tiap komponen, termasuk pengaruh TCR, suhu, dan penuaan pada pembagi tegangan serta pengukuran.</li><li>Kapasitor C0G/NP0 berbeda dari X7R dan X5R: kapasitor Kelas II dapat kehilangan kapasitansi akibat bias DC; periksa kondisi operasi, bukan toleransi saja.</li><li>Periksa toleransi L, DCR, arus RMS, dan saturasi induktor; kombinasi nyata dipengaruhi kopling dan rugi.</li><li>Sumber: IEC 60063:2015; IEC 60062:2016; KEMET X7R SMD MLCC; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R, C, dan L menyatakan resistansi, kapasitansi, dan induktansi nominal; t toleransi relatif, TCR koefisien suhu, dan ΔT perubahan suhu dari acuan. Kode IEC 60062 meliputi pita, huruf R/K/M, dan kode angka; verifikasi nilai pada datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Komponen sejenis ideal: R_s=ΣR_i; 1/R_p=Σ(1/R_i). Kapasitor ideal: 1/C_s=Σ(1/C_i); C_p=ΣC_i. Batas tiap komponen: x_i(1±t_i); evaluasi jaringan pada kombinasi batas yang menghasilkan ekstrem. Untuk resistansi, ΔR/R≈TCR·ΔT hanya berlaku dalam rentang datasheet. Verifikasi dengan seri E dan spesifikasi pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>Rancang kombinasi resistor seri-paralel untuk mendekati sasaran di antara dua nilai E24; bandingkan galat nominal dan rentang ekstrem dengan satu resistor E96. Ulangi pada pembagi dan nilai apakah variasi TCR melampaui anggaran galat pengukuran.</p>
<h4>Batas Cakupan</h4><p>Induktor dibatasi pada model ideal; kopling, frekuensi tinggi, tata letak, komponen RF/gelombang mikro, regulator Buku 39, serta soldering/ESD Buku 34 tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Menerapkan toleransi, TCR, dan nilai ekstrem Bab 4A–D untuk pemilihan jaringan, serta menjadi landasan evaluasi komponen dan pengukuran Bab 5.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai nominal menjamin toleransi rapat; menjumlahkan persen tanpa memeriksa konfigurasi; mengabaikan suhu, penuaan, bias DC kapasitor, ESR, DCR, arus RMS, atau saturasi induktor.</p>
  </details>
</details>


<details>
<summary><h2>Bab 5: Rating Daya, Kurva Derating Termal, dan Batas Tegangan Resistor</h2></summary>

<p><strong>Catatan:</strong> Menguraikan disipasi daya I²R, kurva derating suhu ambien di atas 70 °C, rating tegangan kerja maksimum, serta ketahanan lonjakan pulsa.</p>

<details>
<summary><h3>A. Rating daya paket axial (1/8 W, 1/4 W, 1/2 W, 1 W) dan SMD (0402–2512)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab panduan membaca rating daya resistor axial dan SMD, menghitung disipasi, serta memeriksa derating termal berdasarkan lembar data. Tegaskan bahwa nama ukuran paket saja tidak menetapkan daya aman.</p>
<h4>Tujuan</h4><p>Membandingkan kebutuhan daya rangkaian dengan rating komponen setelah memperhitungkan suhu ambien, pemasangan, dan batas tegangan kerja produsen.</p>
<h4>Poin bahasan</h4><ul><li>Verifikasi rating axial 1/8 W, 1/4 W, 1/2 W, dan 1 W pada nomor komponen; nilai tidak seragam lintas seri atau kondisi uji.</li><li>Untuk SMD 0402–2512, periksa datasheet: daya nominal, kondisi papan uji, suhu acuan, dan batas tegangan. Ukuran paket tidak menentukan daya secara universal.</li><li>Baca kurva derating pada suhu ambien aktual, terutama di atas 70 °C bila itu titik acuannya; periksa batas tegangan kerja dan ketahanan pulsa secara terpisah.</li><li>Sumber: lembar data produsen untuk rating dan kurva tiap komponen; IEC 60062:2016 untuk penandaan resistor, bukan penetapan rating daya. Cantumkan identitas dokumen yang dirujuk.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P<sub>R</sub>: daya terdisipasi; P<sub>rated</sub>: rating pada kondisi yang ditentukan produsen; T<sub>a</sub>: suhu ambien. Derating ialah penurunan daya yang diizinkan akibat perubahan kondisi termal. 0402–2512 adalah kode paket SMD, bukan satuan daya.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung daya resistor dengan P = I²R atau P = V²/R (V ialah tegangan pada resistor). Tentukan T<sub>a</sub> dan kondisi pemasangan, baca faktor derating f pada datasheet, lalu bandingkan P dengan P<sub>rated</sub> × f. Verifikasi batas tegangan kerja dan pulsa secara terpisah; lulus daya tidak menjamin batas lain terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>Resistor 1 kΩ berarus 10 mA mendisipasikan P = 0,1 W. Gunakan datasheet untuk menguji kecukupan rating pada suhu ruang dan suhu ambien lebih tinggi. Tanpa kurva dan kondisi pemasangan, hasil lulus tidak dapat ditetapkan.</p>
<h4>Batas Cakupan</h4><p>Mencakup resistor axial dan SMD, disipasi, derating, batas tegangan, serta pulsa; tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Diletakkan setelah Bab 4 dan sebelum Bab 5B. Subbab ini membahas batas termal dan listrik; Bab 5B melanjutkan rating tanpa mengulang prosedur inti.</p>
<h4>Kesalahan umum</h4><p>Menganggap kode paket menetapkan daya, memakai rating tanpa memeriksa suhu acuan, menganggap derating universal, atau mengabaikan batas tegangan dan pulsa. Ambil setiap data yang diperlukan dari datasheet komponen terpilih.</p>
  </details>
<details>
<summary><h3>B. Pembacaan kurva derating daya terhadap suhu ambien (70 °C → 155 °C)</h3></summary>
<p><strong>Brief:</strong> Panduan membaca kurva derating resistor di atas suhu acuan 70 °C, menentukan daya yang diizinkan dari data pabrikan, dan memeriksa batas penerapan tanpa menganggap semua resistor memiliki kurva sama.</p>
<h4>Tujuan</h4><p>Menafsirkan sumbu suhu dan daya, menentukan faktor derating pada suhu ambien, lalu membandingkan disipasi dengan batas komponen. Rentang 70 °C hingga 155 °C adalah rentang pembacaan, bukan jaminan suhu kerja semua resistor.</p>
<h4>Poin bahasan</h4><ul><li>Suhu ambien berbeda dari suhu badan resistor; disipasi dapat membuat komponen lebih panas daripada lingkungan.</li><li>Resistor tertentu mempertahankan daya nominal sampai 70 °C, lalu menurunkannya. Titik akhir dan bentuk kurva bergantung pada tipe.</li><li>Ambil faktor derating pada suhu sasaran dari kurva atau tabel. Interpolasikan hanya di antara dua titik pada segmen linear, bukan di luar rentangnya.</li><li>Sumber: lembar data resmi pabrikan untuk seri resistor yang dipilih; verifikasi kurva dan batas suhu pada dokumen tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>P<sub>R</sub> ialah daya nominal pada kondisi acuan pabrikan; P<sub>izin</sub> daya maksimum yang diizinkan pada suhu ambien sasaran; k(T) faktor derating tanpa satuan, berupa pecahan atau persen; T<sub>A</sub> suhu ambien. Nilai suhu maksimum dan kondisi ukur mengikuti lembar data; 155 °C tidak selalu menjadi titik nol kurva.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan P<sub>izin</sub>(T<sub>A</sub>) = P<sub>R</sub> × k(T<sub>A</sub>). Baca P<sub>R</sub> dan suhu acuannya, cari T<sub>A</sub> pada sumbu mendatar, lalu proyeksikan ke kurva untuk memperoleh k. Untuk segmen linear antara (T<sub>1</sub>, k<sub>1</sub>) dan (T<sub>2</sub>, k<sub>2</sub>): k(T) = k<sub>1</sub> + (k<sub>2</sub> − k<sub>1</sub>)(T − T<sub>1</sub>)/(T<sub>2</sub> − T<sub>1</sub>). Pastikan P<sub>disipasi</sub> ≤ P<sub>izin</sub>; hitung disipasi dari rangkaian, misalnya I²R.</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan P<sub>R</sub> dan kurva pada lembar data resistor. Pada suhu ambien antara 70 °C dan 155 °C, baca k, hitung P<sub>izin</sub>, lalu uji beban I²R rancangan. Catat sumber kurva, suhu, satuan, dan penggunaan interpolasi. Ulangi pada suhu lebih tinggi untuk membandingkan hasil; jangan mengisi angka yang tidak tercantum pada dokumen.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada kurva derating daya resistor dan verifikasi disipasi. Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Batas tegangan kerja dan ketahanan pulsa dibahas terpisah; lolos derating termal tidak membuktikan lolos kedua batas itu.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 5A dengan menerapkan konsep disipasi pada batas termal dan menyiapkan Bab 5C untuk menilai batas tegangan serta lonjakan pulsa. Komponen harus memenuhi seluruh batas relevan secara bersamaan.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua resistor mulai derating pada suhu sama; menyamakan suhu badan dengan suhu ambien; memakai P<sub>R</sub> penuh di atas titik acuan; memperpanjang kurva melewati data; atau menganggap P<sub>izin</sub> menjamin umur dan keselamatan tanpa memeriksa syarat pemasangan pabrikan.</p>
  </details>
<details>
<summary><h3>C. Batas tegangan kerja maksimum (maximum working voltage) dan breakdown</h3></summary>
<p><strong>Brief:</strong> Rancang uraian untuk membedakan tegangan kerja yang diizinkan dari breakdown, serta menghubungkan pemilihan resistor dengan rating daya dan ketentuan lembar data.</p>
<h4>Tujuan</h4><p>Mengenali batas tegangan kerja maksimum, risiko pelampauan, dan kecocokan resistor tanpa menyamakan rating daya dengan rating tegangan.</p>
<h4>Poin bahasan</h4><ul><li>Tegangan kerja maksimum adalah batas operasi yang ditetapkan produsen; nilainya bergantung pada tipe dan konstruksi, sehingga periksa lembar data.</li><li>Breakdown ialah kegagalan isolasi atau elemen resistif akibat tegangan berlebih, yang dapat mengubah nilai, merusak komponen permanen, atau menghilangkan fungsi.</li><li>Daya yang memenuhi rating belum menjamin tegangan aman. Periksa batas tegangan kerja, lingkungan, dan derating produsen.</li><li>Bedakan tegangan kontinu dari ketahanan pulsa; gunakan batas amplitudo dan durasi produsen.</li><li>Sumber: lembar data resistor untuk rating dan batas pulsa; IEC 60062:2016 untuk membaca kode penandaan, bukan menetapkan batas tegangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>W</sub>: tegangan kerja; V<sub>max</sub>: batas tegangan kerja maksimum pada lembar data; R: resistansi; P: disipasi daya. Breakdown adalah kondisi gagal, bukan sasaran operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk resistor ideal, P = V<sub>W</sub>²/R dan V<sub>W</sub> = √(PR). Hitung tegangan rangkaian; pastikan tidak melebihi V<sub>max</sub> dan daya tidak melampaui rating setelah penyesuaian termal. Cocokkan amplitudo dan durasi pulsa secara terpisah dengan batas lembar data.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh produksi: telaah resistor dengan R dan rating daya pada lembar data, hitung tegangan batas dari rating daya, lalu bandingkan dengan V<sub>max</sub>. Latihan: tentukan batas pengendali pemilihan dan data pulsa yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Fokus pada resistor dan batas tegangan; jangan membahas komponen RF/gelombang mikro, mengulang regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menerapkan disipasi I²R dan derating termal dari Bab 5A–5B, serta menyiapkan ketahanan lonjakan pulsa pada Bab 5D. Disajikan setelah Bab 5B dan sebelum Bab 5D.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti V<sub>max</sub> dengan rating daya, menyamakan breakdown dengan tegangan operasi, atau menyimpulkan ketahanan pulsa dari rating kontinu. Jangan mengutip batas numerik tanpa memeriksa lembar data tipe resistor yang tepat.</p>
  </details>
<details>
<summary><h3>D. Perhitungan pemanasan sendiri (self-heating) dan ruang gerak keamanan 50%</h3></summary>
<p><strong>Brief:</strong> Rancang panduan hitung ringkas untuk menilai pemanasan resistor akibat disipasi daya dan menerapkan ruang gerak keamanan 50% terhadap rating daya, tanpa menganggap angka rating berlaku terlepas dari suhu atau pemasangan.</p>
<h4>Tujuan</h4><p>Menghitung daya resistor, memperkirakan kenaikan suhu dari data termal, serta memeriksa derating dan batas tegangan sebelum memilih komponen.</p>
<h4>Poin bahasan</h4><ul>
<li>Disipasi daya: P = I²R; pada tegangan tetap, P = V²/R.</li>
<li>Pemanasan sendiri menaikkan suhu di atas ambien; estimasi memerlukan resistansi termal sesuai kondisi pemasangan.</li>
<li>Aturan desain: daya kerja sasaran ≤ 50% rating efektif pada suhu ambien, setelah derating datasheet.</li>
<li>Pemeriksaan daya terpisah dari tegangan kerja maksimum dan ketahanan pulsa; lulus satu batas tidak membuktikan lulus batas lain.</li>
<li>Sumber: datasheet resistor untuk rating, kurva derating, resistansi termal, dan tegangan kerja; IEC 60062:2016 untuk kode penandaan, bukan batas termal.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>P = daya disipasi (W), I = arus efektif (A), R = resistansi (Ω), V = tegangan pada resistor (V), Tₐ = suhu ambien (°C), ΔT = kenaikan suhu (°C), dan θ = resistansi termal (°C/W). Rating efektif adalah rating setelah koreksi suhu/pemasangan menurut datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk keadaan tunak yang sesuai, hitung P = I²R atau P = V²/R. Jika tersedia θ termal yang relevan, estimasikan ΔT = Pθ dan T komponen ≈ Tₐ + ΔT; jangan gunakan θ dari kondisi uji berbeda. Tentukan rating efektif dari kurva derating, lalu cek P ≤ 0,5 × rating efektif. Periksa terpisah tegangan kerja maksimum serta batas pulsa dan durasinya. Tanpa data termal, jangan mengklaim suhu komponen terhitung.</p>
<h4>Contoh &amp; latihan</h4><p>Resistor 100 Ω dialiri 0,10 A pada Tₐ = 70 °C: P = 1 W. Bandingkan dengan setengah rating efektif dari datasheet pada kondisi tersebut. Nyatakan data θ atau kurva yang masih diperlukan; jangan menebak kenaikan suhu.</p>
<h4>Batas Cakupan</h4><p>Fokus pada resistor dan estimasi tunak; bukan pengujian keandalan, simulasi termal papan, atau prediksi pulsa tanpa data produsen. Tidak membahas komponen RF/gelombang mikro, regulator linier/switching Buku 39, atau soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 5C sebagai penerapan disipasi dan derating; lanjutkan ke Bab 5E setelah batas suhu, daya, tegangan, dan pulsa dipahami terpisah.</p>
<h4>Kesalahan umum</h4><p>Menggunakan rating nominal tanpa derating, menyamakan suhu ambien dengan suhu resistor, menerapkan 50% pada rating yang belum dikoreksi, atau menganggap rumus daya membuktikan ketahanan tegangan dan pulsa.</p>
  </details>
<details>
<summary><h3>E. Ketahanan energi pulsa tunggal versus daya kontinu rata-rata</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang membedakan batas energi satu pulsa dari kemampuan disipasi kontinu dan mengarahkan pembaca memeriksa kurva serta syarat uji pada lembar data resistor.</p>
<h4>Tujuan</h4><p>Menilai ketahanan pulsa tunggal tanpa menyamakan energi sesaat dengan daya kontinu, dengan memeriksa durasi, bentuk gelombang, suhu, dan jeda antarpulsa sesuai spesifikasi pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Untuk R tetap, p(t)=i²(t)R atau p(t)=v²(t)/R; energi pulsa tunggal adalah integral daya selama pulsa.</li><li>Rating daya kontinu berlaku pada kondisi pemasangan dan suhu tertentu, tetapi tidak menetapkan energi pulsa yang diizinkan.</li><li>Ketahanan pulsa bergantung pada durasi, bentuk gelombang, resistansi, suhu awal, dan konstruksi. Periksa kurva atau batas energi pulsa pada lembar data komponen yang tepat.</li><li>Pada pulsa berulang, hitung daya rata-rata sepanjang siklus sekaligus verifikasi batas tiap pulsa dan jeda pendinginan; daya rata-rata aman tidak membuktikan pulsa aman.</li><li>Sumber: lembar data resistor terpilih untuk kurva pulsa dan syarat uji; IEC 60062:2016 hanya rujukan kode penandaan, bukan bukti rating pulsa.</li></ul>
<h4>Definisi &amp; notasi</h4><p>p(t): daya sesaat (W); E<sub>p</sub>: energi satu pulsa (J); T<sub>p</sub>: durasi pulsa (s); P<sub>avg</sub>: daya rata-rata selama interval pengamatan. I dan V ialah arus dan tegangan resistor, R resistansinya. Bedakan energi pulsa tunggal dari energi total pulsa berulang.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk R tetap, hitung p(t)=i²(t)R atau v²(t)/R, lalu E<sub>p</sub>=∫p(t)dt sepanjang pulsa. Pulsa persegi berdaya konstan: E<sub>p</sub>=P<sub>p</sub>T<sub>p</sub>. Siklus berulang: P<sub>avg</sub>=E<sub>siklus</sub>/T<sub>siklus</sub>. Catat bentuk gelombang, nilai puncak, durasi, periode, suhu ambien, dan pemasangan; cocokkan dengan kurva pabrikan tanpa ekstrapolasi.</p>
<h4>Contoh &amp; latihan</h4><p>Resistor 100 Ω menerima pulsa persegi 10 V selama 2 ms, satu kali. Hitung daya dan energi pulsa; tentukan data lembar spesifikasi yang diperlukan sebelum menyatakan komponen layak. Ulangi untuk pulsa berulang dengan periode yang diberikan, dan pisahkan pemeriksaan daya rata-rata dari batas pulsa.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan batas energi universal, menyimpulkan kemampuan pulsa dari rating watt saja, atau membahas komponen RF/gelombang mikro. Tidak mengulang regulator linier/switching (Buku 39) maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 5D: derating termal menilai disipasi kontinu, sedangkan subbab ini memeriksa pulsa. Menyiapkan Bab 6 melalui praktik membaca parameter komponen pada lembar data.</p>
<h4>Kesalahan umum</h4><p>Menyamakan E<sub>p</sub> dengan rating daya; memakai P<sub>avg</sub> untuk mengabaikan puncak; menganggap semua pulsa berdaya konstan; atau memakai kurva satu seri resistor untuk seri lain tanpa verifikasi.</p>
  </details>
</details>


<details>
<summary><h2>Bab 6: Resistor Variabel, Jaringan Resistor, dan Resistor Khusus Non-RF</h2></summary>

<p><strong>Catatan:</strong> Mengulas komponen resistif yang dapat disetel maupun peka lingkungan pada aplikasi kalibrasi, antarmuka pengguna, dan proteksi dasar.</p>

<details>
<summary><h3>A. Potensiometer karbon/cermet: kurva linier (B) versus logaritmik (A)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab untuk membedakan taper linier dan logaritmik, membaca lembar data, serta memilih potensiometer bagi kalibrasi atau antarmuka pengguna. Tekankan bahwa huruf taper tidak selalu seragam antarprodusen.</p>
<h4>Tujuan</h4><p>Mengidentifikasi terminal, menafsirkan kurva resistansi terhadap sudut/posisi, dan menguji potensiometer dengan multimeter sebelum pemasangan.</p>
<h4>Poin bahasan</h4><ul><li>Kenali lintasan resistif karbon/cermet, wiper, terminal ujung, dan perubahan rasio resistansi saat poros diputar.</li><li>Taper linier berubah mendekati sebanding dengan perpindahan; taper logaritmik berubah tidak seragam sepanjang lintasan.</li><li>Linier memudahkan perkiraan hubungan posisi-nilai untuk penyetelan; logaritmik kerap dipilih untuk kendali tingkat audio. Periksa kurva aktual produsen.</li><li>Sumber: lembar data produsen untuk nilai, taper, toleransi, daya, dan umur putar; IEC 60062:2016 hanya mencakup kode penandaan nilai, bukan penetapan universal huruf taper A/B.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R<sub>AB</sub> adalah resistansi total antara terminal ujung; R<sub>AW</sub> dan R<sub>WB</sub> adalah resistansi dari ujung A atau B ke wiper W. Taper menghubungkan posisi wiper dengan resistansi atau tegangan keluaran. A (logaritmik) dan B (linier) lazim dijumpai, tetapi konvensi berbeda menurut wilayah/produsen; jangan menentukan taper dari huruf saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk potensiometer ideal linier tanpa beban, x = 0 di ujung A dan x = 1 di ujung B: R<sub>AW</sub> ≈ xR<sub>AB</sub> dan V<sub>W</sub> ≈ xV<sub>in</sub>. Rumus ini bukan untuk taper logaritmik. Lepaskan komponen dari rangkaian; ukur R<sub>AB</sub> dan resistansi tiap ujung ke W sambil menggeser poros. Catat beberapa posisi, bandingkan dengan kurva datasheet, dan perhatikan bahwa beban wiper dapat mengubah tegangan keluaran.</p>
<h4>Contoh &amp; latihan</h4><p>Potensiometer 10 kΩ linier pada x = 0,25 memiliki perkiraan R<sub>AW</sub> = 2,5 kΩ. Latihan: ukur potensiometer bertanda A dan B pada tiga posisi, buat tabel resistansi, lalu cocokkan bentuk kurva dengan datasheet, bukan huruf semata.</p>
<h4>Batas Cakupan</h4><p>Bahas potensiometer karbon/cermet dan pemilihan taper untuk kalibrasi serta antarmuka pengguna. TIDAK membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti resistor tetap pada Bab 5 dan mengantar Bab 6B tentang jaringan resistor. Kaitkan pemilihan komponen dengan rentang setelan, beban wiper, dan pembacaan skema.</p>
<h4>Kesalahan umum</h4><p>Menganggap A selalu logaritmik dan B selalu linier; mengukur saat potensiometer masih terhubung; menyamakan posisi mekanis dengan rasio tegangan saat berbeban; serta mengabaikan toleransi, daya, dan keausan wiper.</p>
  </details>
<details>
<summary><h3>B. Trimpot multi-turn untuk kalibrasi presisi pada rangkaian analog</h3></summary>
<p><strong>Brief:</strong> Rancang subbab praktik yang menghubungkan konstruksi trimpot multi-turn, pembagi tegangan, pemilihan nilai, dan prosedur kalibrasi rangkaian analog. Tekankan bahwa ketelitian hasil bergantung pada rangkaian, beban, dan spesifikasi komponen, bukan hanya jumlah putaran penyetel.</p>
<h4>Tujuan</h4><p>Mengidentifikasi terminal trimpot, menghitung pengaruhnya pada tegangan acuan, memilih nilai, menyetel dan memverifikasi keluaran dengan alat ukur tanpa melampaui rentang rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>Dibanding potensiometer satu putaran, mekanisme multi-turn mengubah posisi wiper lebih halus; resolusi dan rentang putaran bergantung pada model.</li><li>Bahas tiga terminal, wiper, sambungan pembagi tegangan atau resistor variabel dua terminal, serta risiko wiper terputus sesuai rancangan.</li><li>Pemilihan resistansi, daya disipasi, rentang setelan, beban, dan penempatan untuk kalibrasi offset atau gain analog.</li><li>Sumber: IEC 60062:2016 untuk kode penandaan resistansi dan IEC 60063:2015 untuk seri nilai pilihan; lembar data produsen menentukan konfigurasi terminal, daya, rentang mekanis, dan batas operasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Trimpot ialah resistor variabel penyetel rangkaian, lazim dipasang pada papan rangkaian. R<sub>P</sub> = resistansi total, x = posisi wiper (0–1), V<sub>in</sub> = tegangan ujung, dan R<sub>L</sub> = beban. Kode 4R7 berarti 4,7 Ω; cocokkan penandaan dengan IEC 60062.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanpa beban: V<sub>w</sub> = xV<sub>in</sub>. Resistansi Thevenin wiper: R<sub>th</sub> = x(1−x)R<sub>P</sub>; dengan beban: V<sub>w</sub> = xV<sub>in</sub>·R<sub>L</sub>/(R<sub>L</sub>+R<sub>th</sub>). Matikan daya, periksa pin dan nilai pada lembar data, mulai dari posisi aman, hidupkan rangkaian, ukur keluaran, setel bertahap, verifikasi saat operasi, lalu kunci setelan bila didukung komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk R<sub>P</sub> = 10 kΩ, V<sub>in</sub> = 5 V, dan x = 0,4, hitung keluaran tanpa beban dan R<sub>th</sub>. Ulangi dengan R<sub>L</sub> = 10 kΩ dan jelaskan selisihnya. Latihan: susun kalibrasi offset dengan titik ukur dan toleransi berdasarkan spesifikasi rangkaian.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kalibrasi analog frekuensi rendah dan proteksi dasar; tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Meneruskan jaringan resistor Bab 6A dan menyiapkan resistor khusus Bab 6C. Kaitkan pemilihan nilai dengan seri E IEC 60063, bukan sebagai spesifikasi akurasi trimpot.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan jumlah putaran dengan akurasi, mengabaikan beban wiper, menentukan pin hanya dari bentuk fisik, atau menyetel tanpa memeriksa batas tegangan dan daya pada lembar data.</p>
  </details>
<details>
<summary><h3>C. Resistor jaringan (SIP/array) untuk pull-up dan terminasi kompak</h3></summary>
<p><strong>Brief:</strong> Rancang subbab panduan memilih, membaca, dan memeriksa jaringan resistor untuk antarmuka digital berarus rendah; tekankan topologi internal, batas listrik, serta verifikasi lembar data.</p>
<h4>Tujuan</h4><p>Membedakan array bertitik bersama dan elemen terpisah, menentukan nilai awal pull-up, serta menilai paket SIP atau array SMD untuk rangkaian padat.</p>
<h4>Poin bahasan</h4><ul><li>Pull-up menetapkan level logika pada keluaran open-drain/open-collector; periksa suplai, arus sink, dan kanal aktif.</li><li>Bandingkan bus bersama dan resistor independen lewat diagram pin/skema ekuivalen; cocokkan orientasi pin dengan penanda dan lembar data.</li><li>Untuk terminasi sederhana, pilih nilai dan susunan sesuai antarmuka, beban, serta rekomendasi pengendali; satu nilai tidak cocok untuk semua.</li><li>Periksa toleransi, daya tiap elemen, tegangan kerja, koefisien suhu, dan derating paket; bedakan nilai nominal dari batas operasi.</li><li>Sumber: IEC 60062:2016 untuk kode penandaan resistor; IEC 60063:2015 untuk seri nilai preferen E6–E96. Lembar data produsen menetapkan topologi, pinout, daya, dan batas komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jaringan resistor memuat beberapa elemen dalam satu paket. SIP berarti paket bertimbal satu baris, bukan topologi tertentu. R<sub>PU</sub>: resistansi pull-up; V<sub>PU</sub>: tegangan pull-up; I<sub>sink</sub>: arus yang ditarik keluaran. Rujuk diagram produsen untuk kode pin dan titik bersama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk satu kanal: I<sub>sink</sub> = (V<sub>PU</sub> − V<sub>OL</sub>)/R<sub>PU</sub>; disipasi P = I²R. Pilih nilai sesuai batas arus keluaran dan level logika; jumlahkan arus suplai kanal serentak. Cocokkan topologi, toleransi, daya, tegangan, dan pinout pada lembar data; verifikasi level saat diam dan aktif.</p>
<h4>Contoh &amp; latihan</h4><p>V<sub>PU</sub> = 3,3 V, V<sub>OL</sub> = 0,4 V, R<sub>PU</sub> = 4,7 kΩ menghasilkan arus sekitar 0,62 mA. Latihan: hitung arus total empat kanal aktif dan periksa batas sink keluaran serta daya tiap resistor menurut lembar data.</p>
<h4>Batas Cakupan</h4><p>Mencakup pull-up dan terminasi kompak antarmuka non-RF. Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemilihan resistor Bab 6B menuju resistor peka lingkungan Bab 6D; kaitkan kode dengan IEC 60062 dan pemilihan nilai dengan IEC 60063.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap semua array memiliki pin bersama, mengabaikan orientasi, menjumlahkan kanal nonaktif, atau memilih nilai tanpa memeriksa arus sink, disipasi, tegangan, dan toleransi. Terminasi tidak sama dengan pull-up.</p>
  </details>
<details>
<summary><h3>D. Termistor NTC/PTC untuk kompensasi suhu dan pembatas arus inrush</h3></summary>
<p><strong>Brief:</strong> Rancang subbab produksi yang menghubungkan karakteristik termistor, pemilihan komponen, dan pemeriksaan rangkaian melalui skema, tabel, serta latihan hitung; bukan uraian naskah final.</p>
<h4>Tujuan</h4><p>Peserta membedakan NTC/PTC, membaca perubahan resistansi terhadap suhu, dan menilai penggunaannya untuk kompensasi serta pembatasan arus awal tanpa menganggapnya proteksi universal.</p>
<h4>Poin bahasan</h4><ul><li>NTC: resistansi turun saat suhu naik; PTC: resistansi naik. Kurva dan rentang kerja bergantung pada tipe.</li><li>Kompensasi suhu mengatur posisi termistor dan hubungan rangkaian agar perubahan resistansi mengimbangi parameter sasaran; periksa kurva datasheet.</li><li>NTC seri membatasi arus awal dengan resistansi dingin, lalu pemanasan arus menurunkan resistansi. Tinjau arus kerja, disipasi, suhu sekitar, dan jeda pendinginan sebelum penyalaan ulang.</li><li>PTC bekerja melalui kenaikan resistansi; respons terbatas dan perlu dikoordinasikan dengan beban. Sertakan diagram seri, kurva R–T kualitatif, dan tabel pemilihan parameter datasheet.</li><li>Sumber: IEC 60062:2016 untuk konteks kode penandaan resistor. Sumber yang diberikan tidak memuat datasheet atau standar karakteristik termistor; rujuk nilai desain ke datasheet komponen terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R(T): resistansi pada suhu T; R<sub>25</sub>: resistansi nominal pada 25 °C bila ditetapkan datasheet; I<sub>inrush</sub>: arus awal. Bedakan suhu lingkungan, badan komponen, dan suhu transisi PTC bila dispesifikasikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika datasheet NTC menyediakan B, gunakan R(T)=R<sub>25</sub> exp[B(1/T−1/T<sub>25</sub>)], dengan suhu dalam kelvin; jangan ekstrapolasi di luar rentang data. Periksa inrush awal dengan I≈V/R saat dingin, lalu verifikasi arus tunak, energi, disipasi, siklus hidup terhadap batas datasheet, dan impedansi rangkaian.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk NTC seri pada masukan beban kapasitif, tandai kondisi dingin/panas, bandingkan arus awal dan tunak, serta identifikasi risiko penyalaan ulang sebelum pendinginan. Latihan: pilih NTC kompensasi dari kurva R–T dan sebutkan data tambahan yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34). Jangan klaim nilai ambang, waktu pulih, atau umur pakai tanpa datasheet sesuai.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah 6C sebagai perluasan resistor peka lingkungan dan sebelum 6E. Hubungkan subbab sebelumnya dengan prinsip jaringan resistif, dan subbab berikutnya dengan komponen resistor khusus lain.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan NTC/PTC, menganggap resistansi NTC tetap saat panas, mengabaikan suhu sekitar atau pendinginan ulang, maupun memilih hanya dari R<sub>25</sub> tanpa memeriksa arus, energi, dan batas suhu.</p>
  </details>
<details>
<summary><h3>E. LDR (photoresistor) dan varistor (MOV) untuk proteksi surja dasar</h3></summary>
<p><strong>Brief:</strong> Susun panduan ringkas untuk membedakan LDR sebagai sensor cahaya dan MOV sebagai pembatas surja, termasuk pemilihan, pengujian, serta batas pemakaian.</p>
<h4>Tujuan</h4><p>Jelaskan respons LDR terhadap cahaya, fungsi MOV, parameter datasheet, dan pemeriksaan dasar yang aman.</p>
<h4>Poin bahasan</h4><ul><li>LDR ialah resistor bernilai berubah menurut iluminansi; responsnya tidak linear dan bergantung kondisi ukur.</li><li>MOV ialah varistor oksida logam dengan karakteristik tegangan-arus nonlinier untuk membatasi transien. Bedakan tegangan kerja kontinu, tegangan varistor, tegangan penjepitan, dan kemampuan energi sesuai datasheet.</li><li>LDR digunakan untuk deteksi cahaya atau antarmuka; MOV untuk proteksi surja pada jalur yang sesuai. Bandingkan respons dan kemungkinan kegagalannya.</li><li>Ukur LDR pada kondisi terang dan gelap; inspeksi MOV tanpa tegangan. Jangan menguji surja langsung.</li><li>Sumber: datasheet produsen LDR dan MOV yang dipilih editor; IEC 60062:2016 hanya rujukan kode penandaan umum, bukan sumber karakteristik kedua komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>LDR ialah resistor peka cahaya; MOV ialah varistor oksida logam. Gunakan R<sub>LDR</sub> untuk resistansi, E untuk iluminansi bila dicatat, serta simbol tegangan atau energi sesuai definisi datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada persamaan universal untuk LDR atau MOV. Catat resistansi LDR dengan jarak, sumber cahaya, dan alat ukur yang sama. Untuk MOV, cocokkan tegangan kerja kontinu dan kemampuan surja dengan datasheet serta sistem; periksa risiko panas dan kebutuhan pemutus. Ukur hanya dalam rangkaian tanpa tegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Pembagi tegangan LDR mengubah perubahan cahaya menjadi perubahan tegangan masukan, tanpa ambang universal. Latihan: ukur LDR pada terang dan gelap, hitung rasio bacaan, lalu pilih MOV dari datasheet untuk skenario yang ditentukan pengajar.</p>
<h4>Batas Cakupan</h4><p>Materi terbatas pada deteksi cahaya sederhana dan proteksi surja dasar; jangan mengklaim tingkat proteksi tanpa data uji atau merancang proteksi petir. Tidak mencakup komponen RF/gelombang mikro, regulator Buku 39, maupun soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Lanjutkan jaringan resistor dan resistor khusus Bab 6D ke pemilihan komponen pasif Bab 7. Kaitkan pembagi LDR dengan jaringan resistor, bukan kalibrasi fotometrik profesional.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut LDR fotodioda atau menganggap responsnya linear. Jangan menganggap MOV resistor tetap, menyamakan tegangan varistor dengan tegangan penjepitan, atau memilih MOV tanpa memeriksa datasheet.</p>
  </details>
</details>


<details>
<summary><h2>Bab 7: Prinsip Dielektrik dan Parameter Kunci Kapasitor</h2></summary>

<p><strong>Catatan:</strong> Memperkenalkan fisika penyimpanan muatan, permitivitas dielektrik, faktor disipasi (DF), ESR, ESL, dan arus bocor kapasitor.</p>

<details>
<summary><h3>A. Hubungan muatan Q = C·V, permitivitas relatif ε_r, dan geometri pelat</h3></summary>
<p><strong>Brief:</strong> Rancang subbab pengantar yang menghubungkan muatan tersimpan dengan kapasitansi, bahan dielektrik, dan bentuk elektroda. Letakkan setelah Bab 6 dan sebelum Bab 7B; siapkan pembaca untuk mempelajari faktor disipasi, ESR, ESL, dan arus bocor.</p>
<h4>Tujuan</h4><p>Menafsirkan Q = C·V, menjelaskan pengaruh permitivitas relatif dan geometri pada kapasitansi ideal, serta membedakan sifat dielektrik untuk pemilihan kapasitor.</p>
<h4>Poin bahasan</h4><ul><li>Q: muatan, C: kapasitansi, V: beda potensial; satuan berturut-turut coulomb, farad, volt.</li><li>Pada model dua pelat, luas tumpang tindih A, jarak d, dan bahan dielektrik menentukan kapasitansi ideal.</li><li>ε_r adalah perbandingan permitivitas bahan terhadap vakum; kelas dielektrik memengaruhi kestabilan C terhadap suhu, waktu, dan bias DC.</li><li>Bedakan C0G/NP0 Kelas I dari X7R dan X5R Kelas II. Kapasitor berbasis barium titanate dapat kehilangan kapasitansi saat terkena bias DC.</li><li>Sumber: IEC 60063:2015; KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Q ialah muatan pada salah satu elektroda, C kapasitansi komponen, V tegangan antarelektroda. ε₀ ialah permitivitas vakum; ε_r permitivitas relatif tanpa satuan; A luas efektif pelat; d jarak antarpelat. Pada kapasitor nyata, C terukur juga bergantung pada konstruksi dan kondisi kerja.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pelat sejajar ideal, medan seragam, dan efek tepi diabaikan: C = ε₀ε_rA/d, kemudian Q = CV. Gunakan SI: A dalam m², d dalam m, C dalam F, V dalam V. Dengan bahan sama, A dua kali lipat menggandakan C; d dua kali lipat membagi C menjadi dua. Hitung nilai ideal dan bandingkan dengan kapasitansi nominal serta kondisi ukur pada lembar data; hasil geometri bukan nilai komponen jadi.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitor ideal 10 µF diberi 5 V: hitung Q dalam coulomb. Jika jarak pelat menjadi dua kali dengan geometri lain dan bahan tetap, tentukan perubahan C. Jelaskan mengapa nilai X7R pada bias DC dapat menyimpang dari nominal tanpa menganggapnya sebagai perubahan geometri.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya hubungan muatan, kapasitansi, dielektrik, dan geometri. Jangan membahas komponen RF atau gelombang mikro, regulator linier/switching Buku 39, ataupun soldering dan ESD Buku 34. DF, ESR, ESL, dan arus bocor hanya disebut sebagai topik lanjutan.</p>
<h4>Keterkaitan</h4><p>Subbab ini menjadi dasar fisika Bab 7B: sifat dielektrik nyata membantu menjelaskan rugi dan parameter parasitik. Kaitkan dengan Bab 6 tanpa mengulang materinya.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan Q dengan C atau menghilangkan V dari Q = CV; ε_r bukan satuan. Rumus pelat sejajar tidak tepat untuk semua konstruksi, dan kapasitansi nominal X7R tidak selalu tetap saat bias DC berubah.</p>
  </details>
<details>
<summary><h3>B. Rangkaian setara kapasitor nyata: C ideal, ESR, ESL, dan R_leak</h3></summary>
<p><strong>Brief:</strong> Blueprint untuk memodelkan penyimpangan kapasitor dari komponen ideal dan menghubungkannya dengan pengukuran serta pemilihan komponen.</p>
<h4>Tujuan</h4><p>Menguraikan model lumped kapasitor nyata, menafsirkan pengaruh ESR, ESL, dan R_leak, serta mengenali batasnya saat frekuensi dan kondisi operasi berubah.</p>
<h4>Poin bahasan</h4><ul><li>Model: C ideal paralel R_leak, diseri ESR dan ESL; parameter mewakili perilaku, bukan komponen fisik terpisah.</li><li>ESR menyebabkan disipasi daya dan pemanasan oleh arus riak; R_leak memodelkan arus saat kapasitor diberi tegangan DC.</li><li>ESL adalah induktansi parasit yang membuat impedansi tak terus menurun ketika frekuensi naik. Parameter bergantung pada jenis dan kondisi komponen.</li><li>Sumber: TDK, <i>Electrolytic Capacitors Technical Primer</i>; KEMET, <i>X7R SMD MLCC Datasheet</i>; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C: kapasitansi ideal (F); ESR: resistansi seri ekuivalen (Ω); ESL: induktansi seri ekuivalen (H); R_leak: resistansi paralel untuk memodelkan kebocoran DC (Ω). Model rangkaian setara ini tidak menggambarkan seluruh efek dielektrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan ω=2πf dan Z=ESR+jωESL+[1/R_leak+jωC]⁻¹. Tentukan frekuensi dan suhu kerja, masukkan nilai lembar data pada kondisi uji yang sesuai, lalu hitung magnitudo dan fase Z. Pada DC tunak, I_leak=V/R_leak; rugi seri untuk arus RMS: P=I²·ESR. Nilai uji bukan konstanta universal.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kapasitor pada frekuensi sama menggunakan ESR dan ESL lembar data; jelaskan perubahan rugi dan impedansi. Latihan: hitung I_leak dari V dan R_leak yang diberikan, lalu nyatakan asumsi model.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Cakupan terbatas pada model lumped dan parameter kapasitor.</p>
<h4>Keterkaitan</h4><p>Mengikuti 7A tentang dielektrik dan parameter kapasitor; menyiapkan 7C untuk penerapan parameter dalam pemilihan dan evaluasi komponen.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan ESR dengan kebocoran DC, mengabaikan ESL pada frekuensi tinggi, atau memakai model ideal untuk memprediksi pemanasan. Tafsirkan ESR, ESL, dan kebocoran menurut frekuensi, suhu, bias, serta metode ukur yang dinyatakan.</p>
  </details>
<details>
<summary><h3>C. Faktor disipasi (tan δ / DF) dan kurva impedansi |Z| terhadap frekuensi</h3></summary>
<p><strong>Brief:</strong> Rancang subbab penghubung dari sifat dielektrik pada 7B menuju parameter praktis kapasitor pada 7D. Fokuskan penjelasan pada rugi energi dan perubahan impedansi terhadap frekuensi; gunakan model setara untuk menafsirkan kurva, bukan sebagai pengganti data ukur.</p>
<h4>Tujuan</h4><p>Menjelaskan faktor disipasi, kaitannya dengan ESR, serta wilayah kapasitif, resonansi diri, dan induktif pada kurva |Z| terhadap frekuensi.</p>
<h4>Poin bahasan</h4><ul><li>tan δ mengukur rugi dielektrik; DF lazim menyatakan faktor disipasi. Periksa kondisi uji pada lembar data.</li><li>Rugi terkait ESR dan impedansi kapasitor nyata; nilainya bergantung pada frekuensi, suhu, dan konstruksi.</li><li>Pada kurva, |Z| turun di wilayah kapasitif, minimum dekat resonansi diri, lalu naik di wilayah induktif akibat ESL.</li><li>Bandingkan kurva hanya pada kondisi ukur setara; bahan dielektrik, ukuran, dan frekuensi memengaruhi hasil.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX; TDK, Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>DF atau tan δ adalah rasio komponen rugi terhadap komponen reaktif pada kondisi ukur tertentu. Dalam model seri sederhana, DF ≈ ESR/|X<sub>C</sub>|; X<sub>C</sub> = 1/(2πfC), dengan f dalam hertz dan C dalam farad. |Z| adalah besar impedansi, bukan kapasitansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Model seri: |Z| ≈ √[ESR² + (2πf·ESL − 1/(2πfC))²]. Resonansi diri terjadi saat 2πf·ESL = 1/(2πfC), sehingga f<sub>SR</sub> ≈ 1/(2π√(ESL·C)). Catat C, DF, frekuensi, suhu, dan tegangan uji pada lembar data; ukur atau plot |Z| pada rentang frekuensi sama, lalu tandai minimum dan perubahan kemiringan. Model mengabaikan variasi parameter dan parasitik lain.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kurva kapasitor bernilai nominal sama untuk menentukan wilayah kapasitif, minimum impedansi, dan wilayah induktif. Hitung DF dari ESR dan |X<sub>C</sub>| pada kondisi ukur yang diberikan; jelaskan mengapa nilainya tak dapat diterapkan pada frekuensi lain tanpa verifikasi.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro dari rumpun Antena, RF, dan Gelombang Radio; tidak mengulang regulator linier/switching (Buku 39) atau soldering/ESD (Buku 34). Satu nilai DF atau ESR tidak berlaku untuk semua kondisi.</p>
<h4>Keterkaitan</h4><p>Mengikuti 7B tentang dielektrik dan menyiapkan 7D tentang parameter kapasitor. Rugi terkait ESR; perubahan bentuk kurva terkait C dan ESL.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan DF dengan ESR, menganggap kapasitor ideal pada semua frekuensi, atau menyebut minimum |Z| sebagai nilai kapasitansi. Periksa frekuensi dan kondisi uji sebelum membandingkan data.</p>
  </details>
<details>
<summary><h3>D. Frekuensi resonansi diri (SRF) akibat interaksi C dan ESL</h3></summary>
<p><strong>Brief:</strong> Subbab ini mengarahkan penulis menjelaskan batas perilaku kapasitor ideal melalui model kapasitansi, induktansi seri ekuivalen, dan resistansi rugi, lalu mengaitkannya dengan pembacaan datasheet dan pemilihan komponen.</p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan asal SRF, memperkirakannya dari C dan ESL, serta menafsirkan perilaku kapasitor di bawah dan di atasnya tanpa menganggap SRF batas operasi universal.</p>
<h4>Poin bahasan</h4><ul><li>Model seri: C menyimpan energi listrik; ESL mewakili induktansi parasit elektroda, terminal, dan sambungan.</li><li>Reaktansi C dan ESL saling meniadakan sekitar resonansi: di bawah SRF dominan kapasitif, di atasnya induktif.</li><li>ESR meredam puncak respons; SRF aktual bergantung pada konstruksi, nilai, tata letak, dan kondisi pengukuran.</li><li>Latih pencarian SRF atau kurva impedansi pada datasheet; bandingkan nilai C tanpa menganggap satu angka berlaku untuk semua kemasan.</li><li>Sumber: model rangkaian ekuivalen kapasitor; KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX. Gunakan datasheet komponen untuk nilai SRF spesifik.</li></ul>
<h4>Definisi &amp; notasi</h4><p>SRF (self-resonant frequency) ialah frekuensi saat reaktansi C dan ESL sama besar pada model seri ideal. C dalam farad (F), ESL dalam henry (H), ESR dalam ohm (Ω), dan f dalam hertz (Hz). Parameter parasit adalah bagian model, bukan kapasitansi nominal tambahan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan f<sub>SRF</sub> ≈ 1/(2π√(ESL·C)). Samakan |X<sub>C</sub>| = 1/(2πfC) dengan |X<sub>L</sub>| = 2πf·ESL, lalu susun persamaan. Masukkan C dan ESL dalam satuan SI, hitung, dan periksa orde besarnya. Jika tersedia kurva impedansi datasheet, utamakan titik minimum terukur daripada estimasi model; catat kondisi ukur bila tersedia.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk contoh hipotetis C = 100 nF dan ESL = 1 nH, hitung SRF dan tentukan sifat dominan pada frekuensi lebih rendah serta lebih tinggi. Bandingkan pula dua kapasitor dengan C sama tetapi ESL berbeda, lalu jelaskan dampaknya terhadap SRF tanpa menyatakan angka sebagai data produk nyata.</p>
<h4>Batas Cakupan</h4><p>Bahas model dan pemilihan kapasitor untuk rangkaian elektronika praktis saja. Jangan bahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), soldering, maupun ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah 7C (parameter kapasitor) dan sebelum 7E. Kaitkan ESR dengan faktor disipasi (DF) di bagian sebelumnya; lanjutkan implikasi praktis pemilihan kapasitor tanpa mengulang definisi DF.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut kapasitor selalu kapasitif, menyamakan SRF dengan frekuensi maksimum aman, mengabaikan satuan, atau menghitung SRF dari C saja. Jangan menganggap ESR nol atau menggeneralisasi SRF satu seri produk ke semua ukuran dan tata letak.</p>
  </details>
<details>
<summary><h3>E. Rating tegangan kerja DC, tegangan lonjakan, dan derating keamanan</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan membaca rating dan memilih kapasitor aman; tekankan bahwa batas ditentukan oleh jenis komponen, kondisi operasi, dan lembar data.</p>
<h4>Tujuan</h4><p>Membedakan tegangan kerja DC dan lonjakan sesaat, memeriksa polaritas serta kondisi uji, dan menetapkan derating berdasarkan spesifikasi pabrikan—bukan faktor universal.</p>
<h4>Poin bahasan</h4><ul><li>Rating tegangan DC adalah batas operasi pabrikan, bukan rating lonjakan; nilai lonjakan menurut amplitudo, durasi, dan pengulangannya.</li><li>Bandingkan tegangan terburuk rangkaian, termasuk transien, dengan rating; periksa suhu, polaritas, dan batas khusus lembar data.</li><li>Derating memberi margin terhadap kondisi maksimum. Kapasitor elektrolit berpolaritas dapat rusak jika polaritas atau batas operasinya dilanggar.</li><li>Sumber: TDK, <em>Electrolytic Capacitors Technical Primer</em> (polaritas, ESR, arus riak, pengeringan elektrolit); KEMET, <em>X7R SMD MLCC Datasheet</em>; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>R</sub>: rating tegangan kerja; V<sub>DC</sub>: tegangan operasi; V<sub>pk</sub>: puncak transien. Derating berarti operasi di bawah rating dengan margin yang ditentukan dari spesifikasi dan kondisi nyata. Rating lonjakan, jika tersedia, memiliki kondisi dan durasi tersendiri.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat V<sub>DC,max</sub> dan V<sub>pk</sub> pada kondisi terburuk, lalu verifikasi terhadap batas pabrikan untuk tipe kapasitor terkait. Tetapkan margin desain sesuai keandalan dan suhu; periksa rating lonjakan, polaritas, arus riak, serta batas frekuensi. Rating lonjakan bukan izin operasi kontinu.</p>
<h4>Contoh &amp; latihan</h4><p>Pada rel 12 V DC dengan transien terukur 18 V, tentukan data yang masih diperlukan sebelum memilih komponen: puncak maksimum, durasi, pengulangan, suhu, dan rating lonjakan pada lembar data. Bandingkan dua kandidat tanpa memilih hanya berdasarkan V<sub>R</sub>.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34); tidak menetapkan margin numerik universal.</p>
<h4>Keterkaitan</h4><p>Melanjutkan konsep dielektrik, ESR, dan arus bocor dari Bab 7D, serta menyiapkan pemilihan komponen pada Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menyamakan rating DC dengan batas lonjakan, mengabaikan polaritas elektrolit, atau menentukan margin tanpa memeriksa kondisi uji dan batas suhu pabrikan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 8: Kapasitor Keramik MLCC: Kelas I (C0G/NP0) versus Kelas II (X7R/X5R)</h2></summary>

<p><strong>Catatan:</strong> Membahas klasifikasi EIA dielektrik keramik lapis-jamak beserta fenomena penurunan kapasitansi akibat DC bias dan penuaan.</p>

<details>
<summary><h3>A. Dielektrik Kelas I (C0G/NP0): kalsium zirkonat, stabilitas ±30 ppm/°C</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memilih dan memeriksa MLCC C0G/NP0 untuk kapasitansi stabil, dengan membedakan koefisien suhu ±30 ppm/°C dari kapasitansi nominal, toleransi awal, tegangan kerja, dan ukuran fisik.</p>
<h4>Poin bahasan</h4><ul><li>C0G/NP0 ialah dielektrik keramik Kelas I berbahan misalnya berbasis kalsium zirkonat/titanat sesuai pabrikan, dengan koefisien suhu ±30 ppm/°C.</li><li>Berbeda dari Kelas II berbasis barium titanate, C0G/NP0 tidak menunjukkan penurunan kapasitansi akibat DC bias maupun penuaan.</li><li>Periksa nilai nominal, toleransi, tegangan, dimensi, dan kondisi suhu pada lembar data; kestabilan suhu tidak menjamin parameter lain.</li><li>Sebagai pembanding, X7R berubah ±15% hingga 125 °C dan X5R ±15% hingga 85 °C; keduanya Kelas II dan dapat kehilangan kapasitansi akibat DC bias.</li><li>Sumber: panduan dielektrik Murata/GlobX; KEMET X7R SMD MLCC Datasheet (KEM_C1002_X7R_SMD.pdf).</li></ul>
<h4>Definisi &amp; notasi</h4><p>MLCC adalah kapasitor keramik lapis-jamak; C0G dan NP0 menandai dielektrik Kelas I. Koefisien ±30 ppm/°C menyatakan perubahan relatif kapasitansi per derajat Celsius terhadap kondisi acuan; ppm berarti bagian per sejuta. Nilai ini bukan kode kapasitansi atau rentang suhu operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkirakan perubahan relatif dalam rentang sesuai dengan ΔC/C ≈ αΔT, dengan α = ±30 × 10⁻⁶/°C. Catat kapasitansi nominal dan suhu acuan, tentukan perubahan suhu, hitung batas dengan kedua tanda, lalu bandingkan dengan kebutuhan rangkaian dan spesifikasi lembar data. Jangan gunakan pendekatan linear di luar kondisi yang dinyatakan pabrikan.</p>
<h4>Contoh &amp; latihan</h4><p>MLCC 10 nF pada perubahan suhu 40 °C memiliki perkiraan batas perubahan 1.200 ppm atau 0,12%, setara sekitar 0,012 nF. Latihan: hitung batas atas dan bawah untuk 22 nF pada perubahan suhu 60 °C. Bedakan perubahan suhu dari toleransi awal.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro dalam rumpun Antena, RF, dan Gelombang Radio, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Kelas II hanya menjadi pembanding, bukan pembahasan lengkap DC bias dan penuaan.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 7 dan sebelum Bab 8B. Subbab berikutnya membandingkan C0G/NP0 dengan Kelas II serta membahas penurunan kapasitansi akibat DC bias dan penuaan.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan ±30 ppm/°C dengan toleransi kapasitansi, menganggap koefisien suhu menjamin seluruh rentang operasi, atau menyimpulkan semua MLCC bebas efek DC bias dan penuaan.</p>
  </details>
<details>
<summary><h3>B. Dielektrik Kelas II (X7R ±15% s.d. 125 °C; X5R ±15% s.d. 85 °C)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang mengaitkan kelas dielektrik MLCC dengan perubahan kapasitansi akibat suhu, tegangan DC, dan waktu; tekankan pembacaan spesifikasi sebelum pemilihan komponen.</p>
<h4>Tujuan</h4><p>Membedakan X7R/X5R, menafsirkan toleransi suhu ±15%, dan memastikan kapasitansi efektif memenuhi kebutuhan rangkaian pada tegangan kerja.</p>
<h4>Poin bahasan</h4><ul><li>X7R dan X5R ialah dielektrik keramik Kelas II berbasis barium titanate. Kodenya menetapkan rentang suhu dan batas perubahan kapasitansi, bukan kapasitansi tetap.</li><li>Tegangan DC dapat menurunkan kapasitansi; besar penurunan bergantung pada komponen, nilai kapasitansi, ukuran, dan bias. Periksa kurva pabrikan.</li><li>Penuaan menurunkan kapasitansi terhadap waktu setelah proses termal; pemanasan dapat menghapus sebagian efeknya. Nilai nominal bukan nilai efektif.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MLCC ialah kapasitor keramik berlapis-jamak. X7R: perubahan kapasitansi ±15% pada −55 °C hingga +125 °C; X5R: ±15% pada −55 °C hingga +85 °C. Batas suhu ini tidak otomatis mencakup toleransi awal, bias DC, dan penuaan.</p>
<h4>Rumus &amp; prosedur</h4><p>ΔC/C<sub>nom</sub> = (C<sub>ukur</sub> − C<sub>nom</sub>)/C<sub>nom</sub> × 100%. Periksa toleransi awal, suhu, tegangan DC, dan kondisi ukur pada datasheet; gunakan kurva bias untuk memperkirakan kapasitansi efektif. Validasi pada tegangan dan suhu operasi, bukan hanya nilai nominal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kapasitor X7R 10 µF, bedakan batas perubahan suhu ±15% dari penurunan akibat bias DC. Bandingkan kurva bias dua ukuran dengan nilai nominal sama, lalu pilih yang memenuhi kapasitansi minimum rangkaian.</p>
<h4>Batas Cakupan</h4><p>Bahas MLCC X7R/X5R, suhu, bias DC, dan penuaan; tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Setelah 8A, subbab ini menyiapkan 8C: bandingkan kestabilan X7R/X5R dengan Kelas I C0G/NP0 untuk pemilihan kapasitor.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap ±15% berlaku sebagai akurasi pada semua kondisi, mengabaikan bias DC dan penuaan, atau menyamakan X7R dengan X5R hanya karena toleransi suhunya sama.</p>
  </details>
<details>
<summary><h3>C. Fenomena penurunan kapasitansi DC bias pada barium titanate Kelas II</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kapasitansi nominal MLCC Kelas II dari kapasitansi efektif saat diberi tegangan DC, serta menilai kecukupan komponen pada titik kerja.</p>
<h4>Poin bahasan</h4><ul><li>Barium titanate memberi kapasitansi tinggi, tetapi kapasitansi efektif Kelas II dapat turun saat medan listrik DC meningkat.</li><li>Penurunan DC bias bukan perubahan toleransi awal; besarannya bergantung pada komponen dan kondisi ukur, tidak seragam untuk semua X7R atau X5R.</li><li>Gunakan kurva tegangan-kapasitansi untuk komponen yang tepat. X7R: batas perubahan suhu ±15% hingga 125 °C; X5R: ±15% hingga 85 °C. Batas suhu bukan kurva DC bias.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C₀ adalah kapasitansi acuan tanpa bias DC pada kondisi ukur yang ditentukan; C(VDC) adalah kapasitansi efektif pada tegangan bias VDC. Nyatakan penurunan relatif terhadap C₀ beserta tegangan kerja dan kondisi pengukuran.</p>
<h4>Rumus &amp; prosedur</h4><p>Penurunan (%) = [C₀ − C(VDC)] / C₀ × 100%. Pilih nomor komponen dan ukuran kemasan yang benar; ambil C₀ serta titik kurva pada VDC operasi dari lembar data. Interpolasikan hanya sesuai panduan produsen, lalu bandingkan kapasitansi efektif dengan kebutuhan rangkaian. Periksa suhu dan frekuensi ukur; jangan gunakan angka generik pengganti kurva komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rangkaian yang mensyaratkan kapasitansi minimum pada tegangan DC kerja, baca kurva produsen MLCC X7R pilihan, hitung penurunan dari C₀, lalu nilai kecukupan kapasitansi efektif. Jangan menetapkan hasil numerik tanpa data kurva komponen.</p>
<h4>Batas Cakupan</h4><p>Fokus pada DC bias barium titanate Kelas II. Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 8B untuk mendalami perilaku X7R/X5R dan sebelum Bab 8D tentang penuaan. Bedakan pengaruh bias DC dari penuaan dan perubahan suhu.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai tercetak tetap tersedia pada tegangan kerja; menyamakan batas suhu X7R/X5R dengan toleransi DC bias; atau memakai kurva keluarga produk yang berbeda dari nomor komponen terpilih.</p>
  </details>
<details>
<summary><h3>D. Penuaan logaritmik (aging) dan efek piezoelektrik (microphonics) MLCC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan aging kapasitansi MLCC Kelas II dari efek suhu dan DC bias, serta mengidentifikasi microphonics dan pemeriksaan pemisah gejalanya.</p>
<h4>Poin bahasan</h4><ul><li>Aging terutama terjadi pada dielektrik feroelektrik Kelas II, seperti X7R dan X5R: setelah kondisi termal yang menghapus riwayat aging, kapasitansi turun logaritmik terhadap waktu.</li><li>Laju aging ialah persentase perubahan kapasitansi per dekade waktu; nilainya bergantung pada bahan dan spesifikasi pabrikan, bukan toleransi awal.</li><li>C0G/NP0 Kelas I stabil terhadap waktu dan tidak menunjukkan aging khas Kelas II. X7R/X5R juga berubah terhadap suhu dan mengalami penurunan kapasitansi akibat DC bias; pisahkan faktor-faktor ini saat mengukur.</li><li>Respons piezoelektrik mengubah tegangan menjadi regangan mekanis atau getaran menjadi sinyal listrik. Kopling ini dapat menimbulkan bunyi atau gangguan rangkaian, bergantung pada komponen, pemasangan, dan kondisi rangkaian.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX. Verifikasi kondisi ukur dan karakteristik komponen pada dokumen pabrikan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Aging ialah perubahan kapasitansi terhadap waktu pada kondisi ukur tetap; lajunya lazim dinyatakan dalam persen per dekade waktu. Microphonics ialah respons listrik atau akustik akibat kopling elektromekanis MLCC. C(t) menyatakan kapasitansi setelah waktu t; t₀ ialah waktu acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Model pendekatan: C(t) ≈ C(t₀)[1 − a log₁₀(t/t₀)], dengan a sebagai fraksi perubahan per dekade, bukan konstanta universal. Gunakan hanya pada rentang dan kondisi yang didukung data pabrikan. Ukur pada suhu, frekuensi, tegangan uji, dan waktu tunggu yang sama; catat riwayat pemanasan. Uji microphonics dengan mengamati sinyal keluaran saat komponen mendapat getaran terkendali, lalu bandingkan dengan kondisi tanpa getaran.</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel pengukuran X7R pada beberapa waktu setelah perlakuan termal yang diizinkan datasheet. Hitung perubahan relatif terhadap t₀ dan nilai kesesuaiannya dengan tren logaritmik. Ulangi dengan bias DC tetap agar efek bias tidak disebut aging; bandingkan respons rangkaian saat getaran diberikan dan dihentikan.</p>
<h4>Batas Cakupan</h4><p>Bahasan mencakup aging, kestabilan kapasitansi, dan microphonics MLCC; tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Meneruskan klasifikasi dan DC bias pada Bab 8C, serta menyiapkan pemilihan dan evaluasi MLCC pada Bab 8E.</p>
<h4>Kesalahan umum</h4><p>Menyebut penurunan akibat bias sebagai aging; membandingkan kapasitansi pada suhu atau waktu tunggu berbeda; menganggap laju aging semua Kelas II sama; atau menyimpulkan microphonics hanya dari perubahan kapasitansi statis.</p>
  </details>
<details>
<summary><h3>E. Strategi pemilihan rating tegangan lebih tinggi dalam casing sama (6,3 V→16 V)</h3></summary>
<p><strong>Brief:</strong> Subbab ini menyusun cara membandingkan MLCC ber-rating 6,3 V dan 16 V dalam ukuran casing yang sama, dengan perhatian pada kapasitansi efektif, DC bias, toleransi, suhu, dan penuaan. Rating lebih tinggi bukan jaminan kapasitansi efektif lebih besar; keputusan harus merujuk data komponen yang dipilih.</p>
<h4>Tujuan</h4><p>Menilai apakah penggantian MLCC 6,3 V ke 16 V pada casing sama memenuhi kebutuhan rangkaian pada tegangan kerja nyata, bukan hanya berdasarkan kapasitansi nominal atau dimensi.</p>
<h4>Poin bahasan</h4><ul><li>Bedakan rating tegangan maksimum komponen dari tegangan DC yang diterapkan; periksa kondisi operasi dan persyaratan rancangan.</li><li>Pada MLCC Kelas II X7R/X5R, barium titanate dapat kehilangan kapasitansi akibat DC bias. Besarnya bergantung pada komponen dan kondisi; gunakan kurva pabrikan, bukan angka rating saja.</li><li>X7R bertoleransi ±15% hingga 125 °C; X5R ±15% hingga 85 °C. Kelas I C0G/NP0 tidak mengalami penurunan akibat DC bias atau penuaan sebagaimana dijelaskan dalam panduan yang dirujuk.</li><li>Bandingkan nomor komponen, casing, kapasitansi nominal, toleransi, kelas dielektrik, kurva bias, dan batas suhu; pastikan kapasitansi efektif mencukupi.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX. Verifikasi kurva dan batas pada lembar data komponen yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rating tegangan ialah batas tegangan kerja dari pabrikan; tegangan bias DC ialah tegangan aktual pada kapasitor. Kapasitansi nominal, C<sub>N</sub>, ialah nilai tertera; kapasitansi efektif ialah nilai pada kondisi bias, suhu, dan riwayat waktu tertentu. X7R/X5R termasuk Kelas II; C0G/NP0 Kelas I.</p>
<h4>Rumus &amp; prosedur</h4><p>Rasio rating pilihan = 16 V / 6,3 V ≈ 2,54. Rasio ini membandingkan rating, bukan kapasitansi. Catat tegangan kerja maksimum, suhu, dan kapasitansi minimum; pilih kandidat bercasing sama; periksa kurva DC bias, toleransi, dan karakteristik suhu pada lembar data. Pastikan kapasitansi efektif mencukupi dan rating sesuai kondisi rangkaian. Jangan ekstrapolasi kurva antarseri.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rangkaian dengan MLCC X7R 6,3 V, bandingkan kandidat 16 V bercasing dan C<sub>N</sub> sama. Gunakan lembar data masing-masing untuk menentukan kapasitansi pada tegangan kerja, lalu nilai toleransi dan suhu. Ulangi untuk X5R; catat data yang belum tersedia dan jangan menyimpulkan nilai tanpa kurva pabrikan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada pemilihan rating tegangan MLCC dan perubahan kapasitansi; tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 8D tentang MLCC dan menyiapkan Bab 9. Kaitkan pemilihan rating dengan klasifikasi dielektrik, DC bias, dan penuaan dalam Bab 8.</p>
<h4>Kesalahan umum</h4><p>Menganggap rating 6,3 V ke 16 V menaikkan kapasitansi; menyamakan casing dengan perilaku listrik; memakai nilai nominal sebagai kapasitansi saat berbias; atau mengabaikan kelas dielektrik, suhu, toleransi, dan lembar data.</p>
  </details>
</details>


<details>
<summary><h2>Bab 9: Kapasitor Elektrolitik Aluminium (Basah & Polimer)</h2></summary>

<p><strong>Catatan:</strong> Membedah konstruksi foil aluminium teretsa dan elektrolit, ESR tinggi vs rendah, arus ripple, serta hukum umur Arrhenius.</p>

<details>
<summary><h3>A. Konstruksi anoda aluminium oksida, mekanisme self-healing, dan polaritas</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang menautkan struktur fisik kapasitor elektrolitik aluminium dengan perilaku dielektrik dan aturan pemasangan; tekankan batas pemulihan saat cacat terjadi.</p>
<h4>Tujuan</h4><p>Menelusuri jalur anoda–oksida–elektrolit, menjelaskan oksida sebagai dielektrik, serta mengenali polaritas dan risiko tegangan terbalik tanpa menganggap self-healing sebagai perbaikan tanpa batas.</p>
<h4>Poin bahasan</h4><ul><li>Foil aluminium anoda diperbesar melalui etsa; oksida pada permukaannya menjadi dielektrik. Foil katoda dan elektrolit melengkapi elektroda, sedangkan kertas pemisah berpori menahan elektrolit.</li><li>Oksida menahan medan listrik dan elektrolit menyediakan kontak katodik. Susunan ini dirancang untuk polaritas tertentu: terminal positif terhubung ke anoda.</li><li>Self-healing ialah pemulihan lokal: kebocoran pada cacat oksida dapat memicu pembentukan kembali oksida di lokasi itu. Proses ini tidak menjamin pemulihan akibat polaritas terbalik, tegangan berlebih, atau kerusakan luas.</li><li>Pengeringan elektrolit mengubah kinerja dan umur. ESR dan arus ripple dibahas lanjutan; panas internal dan temperatur operasi berkaitan dengan umur, bukan umur tetap.</li><li>Sumber: TDK, <em>Electrolytic Capacitors Technical Primer</em>, topik self-healing, polaritas, ESR, arus ripple, pengeringan elektrolit, dan hukum Arrhenius.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anoda ialah foil aluminium positif; oksida aluminium ialah dielektrik; elektrolit ialah medium konduktif sisi katoda. ESR berarti resistansi seri ekuivalen. Tanda “+” menunjukkan terminal positif; ikuti penandaan produsen.</p>
<h4>Rumus &amp; prosedur</h4><p>Estimasi umur dengan aturan Arrhenius TDK: L₂ = L₁ × 2^((T₁ − T₂)/10), suhu dalam °C dan kondisi lain dianggap sebanding. Penurunan 10 °C menggandakan umur perkiraan; kenaikan 10 °C membaginya dua. Ini estimasi, bukan jaminan. Sebelum memasang, cocokkan polaritas rangkaian dan batas tegangan pada lembar data; jangan memberi tegangan terbalik.</p>
<h4>Contoh &amp; latihan</h4><p>Jika umur pada T₁ diperkirakan L₁, hitung perkiraan pada T₁ − 10 °C. Sketsakan lapisan anoda, oksida, pemisah berisi elektrolit, dan katoda; tandai polaritas serta cacat oksida yang pulih lokal.</p>
<h4>Batas Cakupan</h4><p>Bahas konstruksi aluminium elektrolitik basah dan mekanisme oksida saja. Jangan mengembangkan kapasitor polimer, pemilihan nilai, perhitungan arus ripple, atau model kegagalan rinci; jangan membahas komponen RF/gelombang mikro, mengulang regulator linier/switching (Buku 39), ataupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Meneruskan pengenalan komponen pasif pada Bab 8 dan menyiapkan Bab 9B untuk membandingkan elektrolit basah dengan polimer, termasuk ESR, arus ripple, dan implikasi umur.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut elektrolit sebagai oksida atau satu-satunya dielektrik. Jangan menentukan polaritas dari bentuk fisik saja, menganggap self-healing memperbaiki semua kerusakan, atau memakai aturan umur sebagai hasil uji pasti.</p>
  </details>
<details>
<summary><h3>B. Perbandingan elektrolitik aluminium basah versus solid polymer (low-ESR)</h3></summary>
<p><strong>Brief:</strong> Rancang perbandingan berbasis konstruksi, ESR, arus ripple, dan umur; arahkan pembaca menilai lembar data untuk aplikasi, bukan memilih hanya dari label “low-ESR”.</p>
<h4>Tujuan</h4><p>Membedakan elektrolit cair dan polimer padat serta menilai rugi AC, pemanasan, kondisi kerja, dan umur.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan foil aluminium teretsa, oksida sebagai dielektrik, dan elektrolit basah atau polimer padat; mekanisme kegagalannya tidak sama.</li><li>ESR rendah mengurangi rugi arus ripple, tetapi batas ripple bergantung pada rating, frekuensi, suhu, dan pemasangan menurut produsen.</li><li>Pengeringan elektrolit basah berkaitan dengan umur. Pendekatan hukum Arrhenius TDK: suhu turun 10 °C menggandakan umur; naik 10 °C membaginya dua, dengan kondisi acuan sama.</li><li>Periksa kapasitas, tegangan, ESR, ripple, suhu, ukuran, polaritas, umur, kurva, dan syarat uji pada lembar data tiap seri.</li><li>Sumber: TDK Electrolytic Capacitors Technical Primer; lembar data produsen kapasitor yang dipilih. Periksa definisi, rating, dan kondisi pengujian.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ESR (equivalent series resistance) ialah resistansi seri ekuivalen; arus ripple ialah komponen AC melalui kapasitor. Bedakan suhu sekitar, suhu inti, dan batas suhu operasi menurut produsen. Kapasitor aluminium elektrolitik berpolaritas; cocokkan tanda terminal dengan rangkaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkirakan rugi termal dengan P = I<sub>ripple,rms</sub><sup>2</sup> × ESR pada frekuensi dan suhu relevan. Catat ESR serta batas ripple, hitung rugi, lalu verifikasi kenaikan suhu dan umur menurut metode produsen. Jangan ekstrapolasi aturan 10 °C di luar model dan kondisi acuannya.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kandidat berkapasitas dan tegangan nominal setara: catat ESR, rating ripple, suhu, dimensi, dan umur. Hitung rugi pada arus ripple rangkaian yang diberikan dan tentukan kandidat yang memenuhi batas lembar data. Jelaskan mengapa ESR rendah saja tidak membuktikan umur lebih panjang.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Tidak menetapkan peringkat universal atau rating tanpa lembar data.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 9A tentang konstruksi kapasitor aluminium dan menyiapkan Bab 9C tentang penerapan serta evaluasi operasi. Hubungkan pemilihan komponen dengan analisis arus ripple dan suhu.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan kapasitas nominal dengan kemampuan ripple, menganggap semua polimer memiliki rating identik, atau memakai suhu sekitar sebagai suhu inti tanpa analisis. Terapkan penggandaan umur hanya setelah memeriksa suhu acuan, profil beban, dan ketentuan produsen.</p>
  </details>
<details>
<summary><h3>C. Batas arus ripple RMS dan kenaikan suhu inti ΔT = I_rms² · ESR · R_th</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan menilai pemanasan internal kapasitor elektrolitik aluminium akibat arus ripple, lalu menghubungkan batas operasi dengan umur komponen tanpa menganggap satu nilai arus berlaku untuk semua kondisi.</p>
<h4>Tujuan</h4><p>Menaksir kenaikan suhu inti dari rugi ESR, membandingkannya dengan spesifikasi pabrikan, dan mengenali batas arus ripple aman.</p>
<h4>Poin bahasan</h4><ul><li>Arus ripple RMS menimbulkan rugi pada ESR; pemanasan dipengaruhi frekuensi, suhu, konstruksi, dan pemasangan.</li><li>Estimasi termal: ΔT = I_rms² · ESR · R_th. R_th adalah hambatan termal efektif inti ke lingkungan, bukan nilai universal.</li><li>Baca arus ripple tertera bersama kondisi ukur dan derating. Untuk beberapa frekuensi, gunakan faktor koreksi pabrikan.</li><li>Pemanasan mempercepat pengeringan elektrolit dan mengurangi umur. Menurut TDK, penurunan suhu 10 °C menggandakan umur dan kenaikan 10 °C membaginya dua; ini pendekatan, bukan jaminan.</li><li>Sumber: TDK, Electrolytic Capacitors Technical Primer, “Electrolytic Capacitors”.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I_rms adalah arus ripple efektif; ESR resistansi seri ekuivalen pada kondisi ukur tertentu; R_th hambatan termal efektif; ΔT kenaikan suhu inti terhadap acuan lingkungan. Tegangan, suhu, frekuensi, dan bentuk gelombang memengaruhi ESR serta batas operasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Tetapkan arus RMS pada frekuensi kerja, bukan nilai puncak; ambil ESR pada frekuensi dan suhu sesuai; hitung P = I_rms² · ESR, lalu ΔT = P · R_th. Bandingkan dengan batas suhu dan arus ripple datasheet, termasuk koreksi frekuensi, suhu sekitar, dan ventilasi. Jika R_th tidak tersedia, jangan simpulkan suhu inti dari rumus saja; gunakan batas pabrikan atau pengukuran sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk ESR dan R_th yang ditentukan dalam soal, hitung rugi daya dan ΔT, lalu nilai kecukupan data pabrikan untuk menyatakan operasi aman. Bandingkan dua frekuensi tanpa menganggap ESR tetap.</p>
<h4>Batas Cakupan</h4><p>Membahas estimasi pemanasan dan batas ripple, bukan pemilihan regulator, desain rangkaian lengkap, atau uji umur dipercepat. Tidak mencakup komponen RF/gelombang mikro, pengulangan regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 9B tentang konstruksi dan ESR, sebelum Bab 9D tentang implikasi umur. Hubungkan ESR dengan rugi daya serta suhu inti dengan pengeringan elektrolit dan hukum umur Arrhenius.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai arus puncak sebagai I_rms, menyamakan suhu permukaan dengan inti, mengabaikan frekuensi ukur ESR, atau menganggap aturan 10 °C menggantikan kurva umur dan batas suhu pabrikan.</p>
  </details>
<details>
<summary><h3>D. Model umur pakai hukum Arrhenius (penggandaan umur tiap turun 10 °C)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab untuk menaksir perubahan umur kapasitor elektrolitik aluminium saat suhu operasi berubah. Tekankan bahwa model Arrhenius adalah pendekatan bersyarat, bukan jaminan umur aktual.</p>
<h4>Tujuan</h4><p>Memakai aturan penggandaan umur per penurunan 10 °C, memilih suhu acuan relevan, dan menyatakan batas taksiran tanpa menyamakannya dengan garansi pabrikan.</p>
<h4>Poin bahasan</h4><ul><li>Pengeringan elektrolit terkait penuaan kapasitor elektrolitik; suhu memengaruhi lajunya.</li><li>Aturan praktis TDK: turun 10 °C, umur perkiraan menjadi dua kali; naik 10 °C, menjadi setengah.</li><li>Bandingkan suhu operasi kapasitor dengan acuan umur pada datasheet; jangan memakai suhu ruang tanpa dasar.</li><li>Arus ripple dan ESR terkait kondisi termal; perubahan beban dapat mengubah suhu komponen dan membatasi perbandingan sederhana.</li><li>Sumber: TDK, Electrolytic Capacitors Technical Primer, bagian umur Arrhenius, ESR, arus ripple, dan pengeringan elektrolit.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L<sub>ref</sub> ialah umur acuan pada T<sub>ref</sub>; L<sub>op</sub> ialah umur perkiraan pada T<sub>op</sub>. Suhu dalam °C; selisih dihitung per kelipatan 10 °C. Umur mengikuti kriteria datasheet, bukan saat kapasitor pasti gagal.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan L<sub>op</sub> ≈ L<sub>ref</sub> × 2<sup>(T<sub>ref</sub> − T<sub>op</sub>)/10</sup>. Ambil umur dan suhu acuan dari datasheet, tentukan suhu operasi kapasitor, hitung selisih dan faktor pengali. Asumsikan kondisi lain sebanding; pecahan 10 °C merupakan ekstrapolasi model, bukan pengukuran langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Datasheet: 2.000 jam pada 105 °C; suhu operasi 85 °C. Selisih 20 °C, sehingga L<sub>op</sub> ≈ 2.000 × 2<sup>2</sup> = 8.000 jam. Latihan: hitung faktor umur pada suhu 10 °C di atas acuan dan jelaskan mengapa hasilnya bukan prediksi pasti.</p>
<h4>Batas Cakupan</h4><p>Bahas kapasitor elektrolitik aluminium basah dan polimer serta model suhu Arrhenius. Jangan membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 9C dan sebelum Bab 9E. Kaitkan ESR dan arus ripple sebelumnya dengan suhu operasi tanpa mengulang konstruksi foil atau elektrolit.</p>
<h4>Kesalahan umum</h4><p>Menghitung dari suhu lingkungan tanpa menilai suhu kapasitor; menerapkan faktor dua untuk setiap perubahan suhu, bukan tiap 10 °C; menganggap model berlaku saat kondisi lain berubah; atau menyebut taksiran sebagai umur terjamin.</p>
  </details>
<details>
<summary><h3>E. Risiko pengeringan elektrolit, kebocoran, dan efek suhu dingin</h3></summary>
<p><strong>Brief:</strong> Subbab produksi yang mengarahkan pembahasan pada mekanisme degradasi kapasitor elektrolitik aluminium basah, dampak suhu terhadap kinerja, dan cara menilai risiko berdasarkan kondisi operasi.</p>
<h4>Tujuan</h4><p>Menghubungkan pengeringan elektrolit dengan perubahan parameter, mengenali kebocoran, dan memperkirakan pengaruh suhu terhadap umur serta ESR tanpa menganggapnya jaminan umur aktual.</p>
<h4>Poin bahasan</h4><ul><li>Penguapan dan perembesan mengurangi elektrolit, menurunkan kapasitansi, menaikkan ESR, serta berpotensi meningkatkan riak tegangan dan pemanasan.</li><li>Bedakan kebocoran dari residu fluks dengan memeriksa selongsong, tonjolan ventilasi, noda, korosi, dan sambungan. Tampilan normal tidak membuktikan komponen sehat.</li><li>Suhu dingin meningkatkan viskositas elektrolit dan dapat menaikkan ESR, sehingga kemampuan menangani arus riak menurun. Rujuk batas aktual pada lembar data.</li><li>Sumber: TDK, <i>Electrolytic Capacitors Technical Primer</i>, tentang pengeringan elektrolit, ESR, arus riak, polaritas, dan hukum umur Arrhenius.</li></ul>
<h4>Definisi &amp; notasi</h4><p>ESR ialah resistansi seri ekuivalen; arus riak ialah komponen arus bolak-balik yang melintasi kapasitor. Umur L dinyatakan pada suhu operasi inti T, bukan hanya suhu ruang. Kapasitor elektrolitik aluminium basah berpolaritas; oksida aluminium berfungsi sebagai dielektrik.</p>
<h4>Rumus &amp; prosedur</h4><p>Pendekatan Arrhenius TDK: L₂ = L₁ × 2^((T₁ − T₂)/10), suhu dalam °C dan kondisi lain dianggap setara. Penurunan 10 °C memperkirakan umur dua kali; kenaikan 10 °C memperkirakan setengahnya. Catat suhu operasi, arus riak, dan batas lembar data. Setelah rangkaian diisolasi dan kapasitor ditangani aman, inspeksi fisik serta ukur kapasitansi dan ESR.</p>
<h4>Contoh &amp; latihan</h4><p>Umur acuan 2.000 jam pada suhu inti 105 °C diperkirakan menjadi 4.000 jam pada 95 °C, dengan kondisi setara. Latihan: jelaskan mengapa kenaikan ESR pada suhu dingin dapat memperbesar pemanasan akibat arus riak dan tentukan data lembar komponen yang perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kapasitor elektrolitik aluminium basah; tidak membahas komponen RF atau gelombang mikro, regulator linier maupun switching (Buku 39), atau soldering dan ESD (Buku 34). Model umur bukan prediksi pasti untuk setiap rangkaian.</p>
<h4>Keterkaitan</h4><p>Lanjutkan dari Bab 9D tentang konstruksi, ESR, dan arus riak; siapkan perbandingan bahan serta karakteristik komponen pasif pada Bab 10.</p>
<h4>Kesalahan umum</h4><p>Menganggap umur berlipat pasti, menyamakan kebocoran hanya dengan perubahan warna, mengabaikan polaritas, atau memakai ESR suhu ruang untuk menyimpulkan kinerja pada suhu dingin.</p>
  </details>
</details>


<details>
<summary><h2>Bab 10: Kapasitor Tantalum dan Komparasi dengan Polimer Tantalum</h2></summary>

<p><strong>Catatan:</strong> Mengkaji keunggulan densitas kapasitansi tantalum dalam ruang sempit beserta aturan derating tegangan dan mode kegagalan kritisnya.</p>

<details>
<summary><h3>A. Struktur pelet tantalum sinter, dielektrik Ta₂O₅, dan polaritas penanda garis (+)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab visual-konseptual yang menghubungkan struktur internal kapasitor tantalum dengan polaritas, pemasangan, dan risiko salah sambung. Tekankan densitas kapasitansi pelet berpori tanpa menganggap semua konstruksi atau penandaan antarpabrikan identik.</p>
<h4>Tujuan</h4><p>Menelusuri jalur anode–dielektrik–katode, mengenali Ta₂O₅ sebagai isolasi, dan memeriksa tanda positif sebelum pemasangan.</p>
<h4>Poin bahasan</h4><ul><li>Serbuk tantalum dipadatkan dan disinter menjadi pelet anode berpori; permukaan internal luas mendukung kapasitansi tinggi dalam volume kecil.</li><li>Ta₂O₅ terbentuk pada permukaan tantalum sebagai dielektrik tipis. Kerusakan atau tegangan berlebih dapat memicu arus bocor dan kegagalan.</li><li>Lapisan katode dan terminasi bergantung pada teknologi; bedakan struktur internal dari kaki atau pad luar.</li><li>Garis pada banyak kapasitor tantalum bertanda polaritas menunjukkan terminal positif. Verifikasi bentuk dan konvensinya di datasheet komponen spesifik.</li><li>Sumber: datasheet resmi pabrikan untuk komponen terpilih dan panduan aplikasi tantalum pabrikan; cocokkan gambar konstruksi serta legenda penandaan sebelum publikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Anode ialah elektroda tantalum; katode elektroda lawannya. Ta₂O₅ (tantalum pentoksida) adalah dielektrik pada anode. Tanda (+) menyatakan terminal positif sesuai penandaan yang diverifikasi, bukan aturan universal semua kemasan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hubungan konseptual C ≈ εA/d menunjukkan luas efektif A yang besar dan ketebalan dielektrik d yang kecil mendukung kapasitansi tinggi; bukan rumus pemilihan komponen. Baca kode, periksa datasheet, cocokkan garis polaritas dengan diagram terminal, lalu tandai orientasi perakitan. Ikuti spesifikasi pabrikan untuk tegangan kerja, derating, dan batas arus.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk komponen bergaris, pastikan melalui datasheet apakah garis menandai (+), lalu gambar terminal positif ke node rangkaian positif. Identifikasi anode, Ta₂O₅, dan katode pada penampang; jelaskan akibat pembalikan polaritas tanpa menetapkan ambang kegagalan universal.</p>
<h4>Batas Cakupan</h4><p>Bahas pelet sinter, dielektrik, dan identifikasi polaritas saja. Jangan menetapkan angka derating atau menggeneralisasi mode kegagalan; bahas pada komparasi tantalum dan polimer tantalum. TIDAK membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), atau mengulang regulator linier/switching (Buku 39) dan soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Penghubung setelah Bab 9 menuju Bab 10B; struktur dan polaritas menyiapkan pembaca menilai derating tegangan, perilaku kegagalan, serta perbedaan tantalum konvensional dan polimer tantalum.</p>
<h4>Kesalahan umum</h4><p>Jangan menyebut Ta₂O₅ katode, menganggap pelet tanpa pori, atau menyamakan garis positif dengan garis negatif. Jangan menentukan pemasangan dari rupa saja; verifikasi datasheet karena tanda berbeda menurut seri dan kemasan.</p>
  </details>
<details>
<summary><h3>B. Perbandingan tantalum MnO₂ konvensional versus tantalum polimer</h3></summary>
<p><strong>Brief:</strong> Rancang subbab komparatif yang membantu pembaca memilih teknologi tantalum untuk ruang terbatas dengan menilai karakteristik, batas kerja, dan risiko kegagalan melalui lembar data komponen.</p>
<h4>Tujuan</h4><p>Membedakan katode MnO₂ dan polimer, membaca parameter datasheet, serta memeriksa tegangan kerja tanpa menganggap satu teknologi selalu unggul.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan konstruksi anoda tantalum, dielektrik oksida, dan katode MnO₂ atau polimer; jangan menyamakan semua seri produk.</li><li>Periksa kapasitansi per ukuran, ESR, arus riak, rentang suhu, dan ketersediaan nilai pada datasheet; hindari klaim angka lintas produk.</li><li>Derating mengikuti panduan produsen dan kondisi aplikasi. Bedakan tegangan kerja, tegangan lonjakan, dan batas suhu; evaluasi cacat, tegangan berlebih, serta arus gangguan sebagai risiko kegagalan.</li><li>Pilih dengan menetapkan kebutuhan rangkaian, membandingkan nomor komponen, memverifikasi kondisi uji parameter, lalu mencatat margin desain dan perlindungan arus.</li><li>Sumber: IEC 60062:2016 dan IEC 60063:2015 untuk penandaan serta seri nilai, bukan karakteristik tantalum. Klaim komparatif harus dirujuk ke datasheet dan panduan aplikasi produsen yang sesuai.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MnO₂ ialah mangan dioksida pada katode tantalum; polimer ialah katode polimer konduktif. ESR adalah resistansi seri ekuivalen. Gunakan C untuk kapasitansi, V untuk tegangan, dan °C untuk suhu; bedakan nilai nominal dari batas maksimum.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa margin dengan Vkerja &lt; Vbatas setelah penurunan sesuai rekomendasi produsen; tidak ada faktor derating universal. Catat suhu, transien, polaritas, arus riak, dan kondisi gangguan, lalu cocokkan dengan batas komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan dua datasheet nyata dengan kapasitansi dan tegangan nominal setara. Bandingkan ukuran, ESR, arus riak, suhu, dan syarat derating; pilih komponen untuk rel dengan transien yang dinyatakan. Sertakan rujukan halaman atau tabel datasheet.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), mengulang regulator linier/switching (Buku 39), atau membahas soldering/ESD (Buku 34). Jangan menetapkan angka derating atau keandalan tanpa sumber produk.</p>
<h4>Keterkaitan</h4><p>Meneruskan struktur dan risiko tantalum pada Bab 10A, serta menyiapkan dasar pemilihan dan evaluasi aplikasi pada Bab 10C.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan tegangan nominal dengan izin menghadapi transien, menganggap semua polimer ber-ESR sama, mengabaikan suhu dan arus gangguan, atau memakai standar penandaan sebagai bukti kinerja teknologi.</p>
  </details>
<details>
<summary><h3>C. Aturan derating tegangan wajib (50% untuk MnO₂, 80% untuk polimer)</h3></summary>
<p><strong>Brief:</strong> Tetapkan batas tegangan kerja bagi kapasitor tantalum MnO₂ dan polimer, lalu latih pembaca memeriksa pemilihannya terhadap tegangan nominal komponen.</p>
<h4>Tujuan</h4><p>Menerapkan derating wajib tanpa menyamakan batas MnO₂ dan polimer; hasil hitung tidak menggantikan pemeriksaan lembar data dan kondisi rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>MnO₂: tegangan kerja maksimum 50% tegangan nominal; polimer: 80%.</li><li>Hitung tegangan DC tertinggi yang mungkin diterima komponen, termasuk variasi operasi relevan.</li><li>Bandingkan dengan batas derating dan verifikasi ketentuan produsen.</li><li>Sumber: aturan derating dalam brief subbab; lembar data resmi produsen untuk nilai nominal, batas operasi, dan ketentuan pemakaian komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>R</sub>: tegangan nominal pada komponen; V<sub>W</sub>: tegangan kerja maksimum rangkaian. Faktor derating MnO₂ = 0,50 dan polimer = 0,80. Batas ini bukan pernyataan bahwa semua komponen berkarakteristik identik.</p>
<h4>Rumus &amp; prosedur</h4><p>MnO₂: V<sub>W</sub> ≤ 0,50 × V<sub>R</sub>; polimer: V<sub>W</sub> ≤ 0,80 × V<sub>R</sub>. Tentukan V<sub>W</sub>, pilih jenis kapasitor, hitung V<sub>R</sub> minimum, lalu pilih rating tersedia yang tidak lebih rendah. Periksa lembar data; ikuti syarat produsen jika lebih ketat.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk V<sub>W</sub> = 4 V, V<sub>R</sub> minimum MnO₂ = 8 V dan polimer = 5 V. Pilih rating standar yang sesuai lembar data, bukan membulatkan ke bawah. Latihan: hitung untuk V<sub>W</sub> = 6 V dan jelaskan pilihan rating tiap jenis.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas derating tegangan kapasitor tantalum MnO₂ dan polimer. Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 10B dan sebelum Bab 10D. Kaitkan pemilihan rating dengan densitas kapasitansi dan mode kegagalan dalam Bab 10; derating tidak menghapus seluruh risiko kegagalan.</p>
<h4>Kesalahan umum</h4><p>Jangan menerapkan 50% pada polimer atau 80% pada MnO₂, menganggap tegangan nominal sebagai tegangan kerja yang diizinkan, atau mengabaikan variasi tegangan rangkaian dan batas lembar data.</p>
  </details>
<details>
<summary><h3>D. Mode kegagalan arus lonjakan (surge current) dan risiko thermal runaway</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang menautkan transien pengisian dengan kerusakan kapasitor tantalum dan menuntun pembaca menilai risiko melalui parameter lembar data.</p>
<h4>Tujuan</h4><p>Membedakan arus lonjakan awal dari arus kerja, menjelaskan perkembangan pemanasan lokal menjadi thermal runaway, dan memeriksa rancangan berdasarkan parameter lembar data tanpa menganggap batas semua kapasitor tantalum sama.</p>
<h4>Poin bahasan</h4><ul><li>Arus pengisian saat tegangan diterapkan dipengaruhi kapasitansi, laju perubahan tegangan, impedansi sumber, dan resistansi rangkaian.</li><li>Cacat atau titik lemah dielektrik dapat memicu kebocoran, pemanasan, dan hubung singkat. Kenaikan suhu dapat memperbesar kebocoran dan mempercepat kerusakan.</li><li>Bandingkan secara kualitatif tantalum elektrolit konvensional dan polimer tantalum; periksa rating arus lonjakan, ESR, suhu, polaritas, dan derating komponen terpilih.</li><li>Sumber: IEC 60062:2016 dan IEC 60063:2015 untuk penandaan serta seri nilai; sumber yang disediakan tidak menetapkan batas surge atau prosedur uji khusus kapasitor tantalum. Gunakan lembar data pabrikan untuk batas komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Surge current ialah arus transien sesaat, khususnya saat kapasitor belum bermuatan dihubungkan ke sumber. Thermal runaway ialah umpan balik pemanasan yang memperburuk kondisi listrik hingga terjadi kerusakan. C: kapasitansi; V: tegangan; I: arus; ESR: resistansi seri ekuivalen; T: suhu.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan I = C(dV/dt) untuk pendekatan arus pengisian dan E = ½CV² untuk energi tersimpan; perkiraan panas resistif sesaat ialah P = I²ESR. Perkirakan kondisi awal dari impedansi sumber dan jalur, lalu cocokkan tegangan kerja serta transien dengan batas dan derating pabrikan. Evaluasi suhu, pola pengaktifan, pembatas arus, dan arus berulang. Rumus tidak menggantikan uji atau rating surge.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua kapasitor dengan tegangan kerja dan kapasitansi setara berdasarkan ESR serta batas surge pada lembar datanya. Tandai data yang hilang, perkirakan energi tersimpan, dan usulkan pembatas arus atau perubahan urutan penyalaan. Jangan simpulkan satu teknologi selalu lebih tahan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34). Tidak menetapkan derating universal atau menggantikan kualifikasi pabrikan.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 10C sebagai kelanjutan aturan derating; arahkan ke Bab 10E untuk perbandingan teknologi dan pemilihan aplikasi, tanpa mengulang struktur dasar kapasitor.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan arus lonjakan dengan arus ripple, mengabaikan impedansi sumber, memakai ESR nominal tanpa memeriksa kondisi ukur, atau menganggap pembatas tegangan saja membatasi arus. Jangan menyamakan rating polimer dengan tantalum konvensional.</p>
  </details>
<details>
<summary><h3>E. Kriteria pemilihan tantalum versus MLCC dan aluminium polimer</h3></summary>
<p><strong>Brief:</strong> Rancang perbandingan berbasis kebutuhan rangkaian dan batas komponen; subbab ini menjadi jembatan dari pembahasan tantalum menuju pemilihan komponen pasif.</p>
<h4>Tujuan</h4><p>Menyaring tantalum, MLCC, dan aluminium polimer berdasarkan ruang, kapasitansi efektif, tegangan kerja, arus riak, dan konsekuensi kegagalan; tidak ada teknologi yang universal.</p>
<h4>Poin bahasan</h4><ul><li>Nilai kebutuhan rangkaian: kapasitansi saat operasi, tegangan maksimum, frekuensi, arus riak, suhu, ukuran, dan polaritas. Bandingkan kapasitansi efektif, bukan hanya nominal.</li><li>MLCC ringkas, tetapi Kelas II X7R/X5R dapat kehilangan kapasitansi akibat bias DC. Toleransi X7R ±15% sampai 125 °C; X5R ±15% sampai 85 °C. C0G/NP0 Kelas I tidak mengalami efek bias DC atau penuaan yang sama.</li><li>Untuk tantalum dan aluminium polimer, verifikasi derating tegangan, ESR, arus riak, suhu, polaritas, dan mode kegagalan pada datasheet tiap komponen; spesifikasi tidak berlaku universal.</li><li>Sumber: KEMET X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer. Sumber primer tidak memuat datasheet khusus tantalum; ambil angka batas dari datasheet produsen yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kapasitansi efektif ialah nilai tersisa pada tegangan, suhu, dan frekuensi operasi. ESR ialah resistansi seri ekuivalen; arus riak ialah komponen AC yang membebani kapasitor. Derating berarti operasi di bawah batas tegangan nominal sesuai petunjuk produsen.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel kandidat dan gugurkan yang gagal memenuhi tegangan, suhu, polaritas, arus riak, atau ukuran. Verifikasi kapasitansi efektif dan ESR dari kurva datasheet pada kondisi rangkaian. Untuk elektrolit, periksa umur dan suhu; jangan menerapkan aturan Arrhenius aluminium pada tantalum tanpa dasar datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk keluaran dengan ruang terbatas, bandingkan MLCC X7R, tantalum, dan aluminium polimer berdasarkan tegangan kerja serta suhu dari pengajar. Catat data yang belum ada dan dokumen produsen yang diperlukan sebelum memilih.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kriteria pemilihan dan verifikasi datasheet, bukan desain lengkap. Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 10D tentang tantalum dan polimer tantalum, serta menyiapkan pemilihan kapasitor untuk aplikasi praktis pada bab berikutnya.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan kapasitansi nominal dengan nilai berbias, mengabaikan polaritas atau derating, maupun membandingkan ESR pada frekuensi uji berbeda. Keandalan tidak ditentukan hanya oleh jenis dielektrik; periksa kondisi operasi dan mode kegagalan pada datasheet spesifik.</p>
  </details>
</details>


<details>
<summary><h2>Bab 11: Kapasitor Film (Polyester, Polypropylene) dan Kapasitor Khusus</h2></summary>

<p><strong>Catatan:</strong> Membahas aplikasi kapasitor film plastik untuk sinyal audio, snubber, kopling AC, dan supresi keselamatan X/Y.</p>

<details>
<summary><h3>A. Perbandingan dielektrik PET (Mylar), PP (MKP), dan PPS</h3></summary>
<p><strong>Brief:</strong> Rancang subbab perbandingan bahan dielektrik sebagai panduan memilih kapasitor film untuk sinyal audio, snubber, kopling AC, dan supresi keselamatan. Tekankan bahwa pemilihan akhir bergantung pada kondisi rangkaian serta spesifikasi komponen.</p>
<h4>Tujuan</h4><p>Membedakan PET, PP, dan PPS, membaca penandaan dasar, serta menyaring kapasitor berdasarkan toleransi, tegangan, suhu, dan rugi-rugi pada lembar data.</p>
<h4>Poin bahasan</h4><ul><li>PET (polyester/Mylar) lazim dipilih dengan pertimbangan ukuran dan biaya; PP (polypropylene/MKP) untuk rugi dielektrik rendah dan kestabilan; PPS menawarkan kestabilan dimensi terhadap suhu pada rancangan tertentu. Tidak ada bahan yang selalu unggul.</li><li>Audio dan kopling AC memerlukan pemeriksaan distorsi atau rugi menurut data pabrikan; snubber memerlukan pemeriksaan pulsa, arus, dan tegangan. Posisi X/Y hanya boleh memakai komponen bersertifikasi kelas keselamatan yang sesuai.</li><li>Bandingkan kapasitansi, toleransi, tegangan kerja AC/DC, rentang suhu, faktor disipasi, dan umur. Nama bahan atau bentuk kemasan saja tidak membuktikan kelayakan.</li><li>Sumber: IEC 60062:2016 untuk kode penandaan dan IEC 60063:2015 untuk seri nilai pilihan; gunakan lembar data pabrikan komponen film untuk membuktikan kinerja PET, PP, atau PPS. Sumber primer yang disediakan tidak memuat data pembanding khusus ketiga film tersebut.</li></ul>
<h4>Definisi &amp; notasi</h4><p>PET, PP, dan PPS adalah jenis polimer dielektrik. MKP lazim menandai kapasitor film polipropilena metalisasi; Mylar merupakan nama dagang terkait film poliester. Cocokkan kapasitansi dan tegangan pada badan komponen dengan lembar data, bukan singkatan saja.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan fungsi dan kondisi kerja, lalu kapasitansi, tegangan puncak, suhu, serta kebutuhan pulsa. Bandingkan kandidat di lembar data, termasuk toleransi, faktor disipasi, arus yang diizinkan, dan persetujuan keselamatan bila relevan. Label bahan bukan rumus kinerja.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kopling AC, bandingkan PET, PP, dan PPS memakai tiga lembar data nyata dengan kapasitansi dan tegangan kerja sebanding. Tandai data yang tidak tersedia dan jelaskan pilihan. Untuk snubber atau X/Y, periksa pula pulsa atau sertifikasi yang disyaratkan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti pengenalan kapasitor pada Bab 10 dan menyiapkan aplikasi kapasitor khusus pada Bab 11B. Hubungkan pilihan bahan dengan tegangan, toleransi, dan fungsi rangkaian.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan semua kapasitor film, menganggap Mylar sebagai kelas listrik, memakai kapasitor biasa pada posisi X/Y, atau memilih hanya dari kapasitansi. Hindari angka sifat bahan tanpa sumber lembar data yang dapat ditelusuri.</p>
  </details>
<details>
<summary><h3>B. Karakteristik low absorption dan distorsi rendah pada kapasitor film PP</h3></summary>
<p><strong>Brief:</strong> Rancang subbab pengantar evaluasi kapasitor film polypropylene (PP), dengan fokus pada penyerapan dielektrik dan distorsi sinyal. Uraian membandingkan parameter secara terukur, tanpa menjanjikan kinerja universal untuk semua komponen PP.</p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan low absorption sebagai pemulihan tegangan setelah pelepasan muatan dan menilai klaim distorsi rendah berdasarkan kondisi ukur serta datasheet.</p>
<h4>Poin bahasan</h4><ul><li>Penyerapan dielektrik ialah pemulihan tegangan sisa setelah kapasitor diisi dan dilepaskan; nilainya bergantung pada prosedur dan waktu pengamatan.</li><li>Nilai distorsi dalam rangkaian berdasarkan frekuensi, amplitudo, bias, beban, dan suhu yang dinyatakan; sifat bahan tidak mewakili kinerja seluruh rangkaian.</li><li>Bandingkan PP dan polyester melalui datasheet: catat parameter, kondisi uji, toleransi, serta batas keterbandingan. Jangan mencantumkan angka tanpa rujukan komponen tepat.</li><li>Kaitkan pemilihan kapasitor dengan kopling AC, audio, dan snubber. Kebutuhan X/Y menuntut komponen bersertifikasi; bahan dielektrik saja tidak cukup.</li><li>Sumber: datasheet resmi produsen untuk setiap kapasitor PP yang dipilih; IEC 60062:2016 untuk kode penandaan dan IEC 60063:2015 untuk seri nilai. Panduan Murata/GlobX hanya pembanding dielektrik MLCC, bukan bukti karakteristik PP.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Penyerapan dielektrik adalah pemulihan muatan setelah pengisian dan pelepasan. Laporkan tegangan, waktu, suhu, kapasitansi, dan konfigurasi ukur. Distorsi harmonik total (THD) mengukur komponen harmonik relatif terhadap sinyal dasar; cantumkan metode dan kondisi ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk uji komparatif, gunakan A = V<sub>pulih</sub>/V<sub>awal</sub> × 100% hanya jika prosedur pengisian, pelepasan, dan waktu tunggu ditetapkan serta dilaporkan. Ukur THD pada rangkaian terkendali; ubah satu variabel tiap pengujian dan catat instrumen, frekuensi, amplitudo, beban, suhu, serta ketidakpastian. Jangan bandingkan hasil dengan prosedur berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua datasheet PP dengan kondisi ukur berbeda melalui tabel parameter dan tandai klaim yang belum dapat dibandingkan. Rancang pengukuran THD kapasitor kopling dan tulis variabel kendali tanpa mengarang hasil.</p>
<h4>Batas Cakupan</h4><p>Tidak menetapkan ambang universal low absorption atau THD, menyamakan semua PP, atau membahas mendalam rancangan snubber dan sertifikasi keselamatan. Tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan sesudah 11A untuk mendalami sifat dielektrik dan sebelum 11C sebagai landasan pemilihan kapasitor khusus. Arahkan penerapan ke audio, kopling AC, snubber, dan supresi X/Y.</p>
<h4>Kesalahan umum</h4><p>Menyamakan low absorption dengan distorsi nol; mengutip angka tanpa kondisi uji; menggeneralisasi hasil satu seri ke semua kapasitor PP; serta memilih komponen X/Y hanya dari bahan dielektriknya.</p>
  </details>
<details>
<summary><h3>C. Kapasitor keselamatan Kelas X (antar-line) dan Kelas Y (line-ke-ground)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan mengenali fungsi dan memilih kapasitor keselamatan pada masukan daya, bukan petunjuk merakit atau memperbaiki rangkaian bertegangan jaringan. Bedakan letak pemasangan, konsekuensi kegagalan, dan informasi yang harus diverifikasi pada komponen serta dokumentasi alat.</p>
<h4>Tujuan</h4><p>Membedakan kapasitor Kelas X antar-line dan Kelas Y line-ke-ground, membaca penandaan kelas, serta menjelaskan mengapa kapasitor biasa bukan pengganti.</p>
<h4>Poin bahasan</h4><ul><li>Kelas X meredam gangguan diferensial antar-line; Kelas Y meredam gangguan common-mode dari line ke ground. Pilih sesuai posisi dan fungsi keselamatan.</li><li>Kegagalan antar-line dapat mengganggu atau memutus fungsi alat; kegagalan line-ke-ground berpotensi menimbulkan sengatan. Ini alasan pemilihan kelas, bukan jaminan bebas gagal.</li><li>Periksa kelas, kapasitansi, tegangan AC, persetujuan keselamatan, jarak, dan tata letak pada skema serta lembar data. Bentuk, bahan film, atau kapasitansi saja tidak membuktikan kelayakan.</li><li>Sumber: dokumentasi komponen keselamatan dan standar keselamatan produk yang berlaku; verifikasi kelas, rating, serta persetujuan pada lembar data pabrikan. IEC 60062:2016 membahas kode penandaan, bukan pengganti verifikasi rating keselamatan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kelas X dipasang antara line dan neutral (antar-line); Kelas Y menghubungkan line atau neutral ke ground pelindung. X dan Y menunjukkan kategori aplikasi keselamatan, bukan dielektrik. Baca angka kelas bersama rating dan persetujuan pada komponen atau lembar data.</p>
<h4>Rumus &amp; prosedur</h4><p>Jangan menentukan nilai dengan satu rumus. Cocokkan posisi X/Y, kapasitansi, tegangan AC, kelas, dan persetujuan dengan skema, fungsi supresi, serta spesifikasi alat. Arus bocor kapasitif dapat diestimasi dengan I = 2πfCV pada kondisi sinusoidal; tentukan frekuensi, tegangan, batas arus bocor, dan aturan produk sebelum evaluasi. Matikan dan amankan sumber sebelum pemeriksaan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada skema masukan daya dengan kapasitor antar-line dan line-ke-ground, tandai kelas yang sesuai, jelaskan risiko salah penempatan, lalu buat daftar pemeriksaan pengganti berdasarkan skema dan lembar data. Jangan memilih nilai atau menguji rangkaian hidup.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), soldering/ESD (Buku 34), kerja pada rangkaian bertegangan, rancangan sertifikasi, atau klaim bahwa satu rating berlaku untuk semua produk.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 11B tentang kapasitor film dan mengantar ke Bab 11D. Sifat film terkait pemilihan komponen, tetapi bahan dielektrik saja tidak menentukan kelas keselamatan.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan X dan Y, menganggap kapasitor film biasa setara dengan komponen berpersetujuan keselamatan, mengabaikan rating AC atau persetujuan, atau mengganti berdasarkan kapasitansi saja. Posisi, kelas, dan spesifikasi pengganti harus cocok; jika data tidak lengkap, rujuk dokumentasi pabrikan.</p>
  </details>
<details>
<summary><h3>D. Superkapasitor (EDLC): tegangan sel rendah, ESR, dan balancing seri</h3></summary>
<p><strong>Brief:</strong> Rancang subbab yang mengarahkan pembaca menilai EDLC melalui batas tegangan sel, ESR, dan pembagian tegangan saat sel diseri; hindari angka spesifikasi yang tidak ditopang datasheet.</p>
<h4>Tujuan</h4><p>Menjelaskan fungsi EDLC, membaca parameter datasheet, memperkirakan jatuh tegangan akibat ESR, dan memeriksa balancing sel seri.</p>
<h4>Poin bahasan</h4><ul><li>EDLC menyimpan energi secara elektrokimia; tegangan kerja dibatasi per sel, bukan tegangan total modul.</li><li>ESR menyebabkan jatuh tegangan saat arus berubah dan rugi daya saat arus mengalir. Gunakan nilai serta kondisi pengukuran dalam datasheet.</li><li>Sel seri menurunkan kapasitansi ekuivalen; variasi karakteristik dan arus bocor dapat membedakan tegangan antarsel. Balancing menjaga tegangan dalam batas yang ditetapkan.</li><li>Sumber: datasheet produsen EDLC untuk batas tegangan, ESR, arus, suhu, dan metode balancing; sumber primer yang diberikan tidak memuat spesifikasi EDLC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>EDLC adalah kapasitor elektrokimia lapis ganda. C: kapasitansi (F), R<sub>ESR</sub>: resistansi seri ekuivalen (Ω), I: arus (A), V<sub>sel</sub>: tegangan satu sel, dan N: jumlah sel seri. Tegangan total tidak membolehkan pelampauan batas sel.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan arus sesaat, ΔV<sub>ESR</sub> = I × R<sub>ESR</sub>; rugi daya resistif P = I²R<sub>ESR</sub>. Untuk N sel identik seri, C<sub>eq</sub> = C/N. Catat batas V<sub>sel</sub> dari datasheet, ukur tiap sel pada kondisi operasi yang ditentukan, lalu bandingkan dengan batasnya. Pilih balancing sesuai datasheet, verifikasi arus dan disipasi komponennya, lalu ukur ulang saat pengisian dan beban relevan.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk rangkaian dengan N sel berkapasitansi C dan arus I, turunkan C<sub>eq</sub> dan ΔV<sub>ESR</sub> secara simbolik. Buat tabel tegangan tiap sel; tandai yang melampaui batas datasheet tanpa mengasumsikan tegangan nominal universal.</p>
<h4>Batas Cakupan</h4><p>Tanpa datasheet produk, subbab ini tidak menetapkan angka tegangan, ESR, arus, atau resistor balancing. Tidak membahas rancangan pengisi daya terperinci, pemilihan kimia baterai, atau keselamatan sistem bertegangan tinggi.</p>
<h4>Keterkaitan</h4><p>Melanjutkan kapasitor khusus pada Bab 11C dan menyiapkan perbandingan pemilihan komponen pada Bab 11E. Kaitkan ESR dengan pemanasan dan arus beban, bukan kode penandaan umum.</p>
<h4>Kesalahan umum</h4><p>Menganggap tegangan terbagi rata tanpa pengukuran; memakai tegangan total sebagai batas tiap sel; mengabaikan ESR saat memperkirakan jatuh tegangan; atau menetapkan balancing hanya dari kapasitansi tanpa memeriksa arus bocor dan spesifikasi produsen.</p>
  </details>
<details>
<summary><h3>E. Pembacaan kode 3-digit (104, 472), kode huruf toleransi, dan rating tegangan</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan membaca penandaan kapasitor film dan memeriksa batas pemakaiannya; tekankan bahwa kode nilai, toleransi, dan tegangan menyatakan hal berbeda.</p>
<h4>Tujuan</h4><p>Mengubah kode tiga digit menjadi kapasitansi, mengenali toleransi huruf, dan mencocokkan rating tegangan tanpa menebak informasi yang tidak tercetak.</p>
<h4>Poin bahasan</h4><ul><li>Dua digit awal adalah angka signifikan, digit ketiga jumlah nol dalam pF; latihan 104 dan 472.</li><li>Pisahkan kode nilai dan toleransi: J = ±5%, K = ±10%, M = ±20% bila mengikuti IEC.</li><li>Periksa tegangan kerja pada komponen atau datasheet; bedakan rating AC/DC dan jangan menyimpulkannya dari kode kapasitansi.</li><li>Nilai kesesuaian untuk kopling AC, snubber, atau posisi keselamatan X/Y; verifikasi kelas dan rating keselamatan.</li><li>Sumber: IEC 60062:2016, Marking codes for resistors and capacitors; datasheet produsen kapasitor film yang dipilih untuk contoh rating.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode tiga digit: dua digit pertama membentuk angka signifikan, digit ketiga pengali dalam pF. 104 = 10 × 10⁴ pF = 100.000 pF = 100 nF; 472 = 47 × 10² pF = 4.700 pF = 4,7 nF. Huruf toleransi menyatakan simpangan dari nilai nominal, bukan satuan atau rating tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C (pF) = angka dua digit awal × 10^(digit ketiga), lalu konversikan satuan. Baca toleransi terpisah dan catat batas bawah/atas. Temukan rating tegangan pada komponen atau datasheet, cocokkan AC/DC dan kondisi aplikasi, lalu pastikan tegangan kerja tidak melampauinya. Untuk X/Y, gunakan komponen dengan klasifikasi keselamatan sesuai.</p>
<h4>Contoh &amp; latihan</h4><p>104K = 100 nF, K = ±10%, rentang 90–110 nF. 472J = 4,7 nF, J = ±5%, rentang 4,465–4,935 nF. Latihan: uraikan 223M dan tuliskan rating tegangan yang perlu diverifikasi dari datasheet.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain snubber, standar uji keselamatan, pemilihan rating berdasarkan transien, komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Setelah Bab 11D, subbab ini menjembatani karakteristik kapasitor film dengan pemilihan komponen dan pemeriksaan datasheet pada Bab 12.</p>
<h4>Kesalahan umum</h4><p>Jangan membaca 104 sebagai 104 pF, menukar pF dan nF, menganggap K selalu kode toleransi tanpa melihat konteks, atau menyamakan kapasitansi dengan tegangan kerja. Verifikasi penandaan tidak lengkap; jangan menebaknya.</p>
  </details>
</details>


<details>
<summary><h2>Bab 12: Pembacaan Kode Kapasitor dan Pemilihan Berdasarkan Aplikasi</h2></summary>

<p><strong>Catatan:</strong> Menyediakan panduan praktis menerjemahkan penandaan fisik kapasitor dan mencocokkan teknologi dengan kebutuhan rangkaian.</p>

<details>
<summary><h3>A. Dekode angka 3-digit pikofarad (103 = 10 nF, 104 = 100 nF, 471 = 470 pF)</h3></summary>
<p><strong>Brief:</strong> Rancang panduan ringkas untuk membaca kode kapasitansi tiga digit pada badan kapasitor, mengubah nilainya ke satuan yang lazim, dan memeriksa batas informasi yang diberikan kode.</p>
<h4>Tujuan</h4><p>Menafsirkan tiga digit sebagai kapasitansi dalam pF, mengonversi ke pF atau nF, dan mencocokkan bacaan dengan penandaan fisik sebelum memilih komponen.</p>
<h4>Poin bahasan</h4><ul><li>Dua digit pertama adalah angka penting; digit ketiga adalah pangkat sepuluh sebagai pengali dalam pF.</li><li>Uraikan 103, 104, dan 471 beserta konversinya.</li><li>Kode tiga digit tidak menetapkan toleransi, tegangan kerja, atau jenis dielektrik.</li><li>Jika penandaan tidak lengkap atau meragukan, verifikasi melalui datasheet atau daftar komponen.</li><li>Sumber: IEC 60062:2016, Ed. 6.0, Juli 2016, tentang kode penandaan kapasitor dan resistor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dua digit awal membentuk bilangan penting; digit terakhir menunjukkan banyaknya nol yang ditambahkan pada nilai pF. Hasil dapat ditulis dalam pF atau nF; 1 nF = 1.000 pF. Kode menyatakan kapasitansi nominal, bukan seluruh spesifikasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Nilai (pF) = bilangan dua digit pertama × 10<sup>digit ketiga</sup>. Baca dari kiri ke kanan, hitung dalam pF, lalu bagi 1.000 untuk memperoleh nF. Jika hasil atau penandaan tidak sesuai, periksa datasheet dan identitas komponen; jangan menebak.</p>
<h4>Contoh &amp; latihan</h4><p>103 = 10 × 10³ pF = 10.000 pF = 10 nF; 104 = 10 × 10⁴ pF = 100.000 pF = 100 nF; 471 = 47 × 10¹ pF = 470 pF. Latihan: ubah 222 dan 472 ke pF, lalu ke nF jika nilainya mencapai 1.000 pF atau lebih.</p>
<h4>Batas Cakupan</h4><p>Hanya membahas kode kapasitansi tiga digit dan konversi satuan; tidak membahas teknologi kapasitor, toleransi, tegangan kerja, rangkaian RF atau gelombang mikro, regulator linier/switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 11 sebagai bekal membaca penandaan, lalu lanjutkan ke Bab 12B untuk mencocokkan teknologi kapasitor dengan aplikasi. Kode kapasitansi bukan rekomendasi pemilihan.</p>
<h4>Kesalahan umum</h4><p>Hindari membaca digit ketiga sebagai angka penting, memakai satuan selain pF, salah menghitung nol, atau menyamakan kapasitansi nominal dengan nilai aktual. Kode 103 berarti 10 nF, bukan 103 pF.</p>
  </details>
<details>
<summary><h3>B. Kode toleransi huruf (F=±1%, G=±2%, J=±5%, K=±10%, M=±20%)</h3></summary>
<p><strong>Brief:</strong> Rancang panduan untuk membaca huruf toleransi pada penandaan kapasitor, menghitung rentang kapasitansi, dan menilai kecocokannya terhadap kebutuhan rangkaian.</p>
<h4>Tujuan</h4><p>Membedakan nilai nominal dan toleransi, membaca kode F, G, J, K, M, serta memilih kapasitor berdasarkan rentang yang diterima rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>Toleransi adalah batas penyimpangan dari kapasitansi nominal: F=±1%, G=±2%, J=±5%, K=±10%, M=±20%.</li><li>Posisi huruf bergantung pada format penandaan; pastikan huruf tersebut memang kode toleransi.</li><li>IEC 60063: seri E6, E12, E24, E48, dan E96 memiliki jumlah nilai berbeda per dekade.</li><li>Latihan: membaca kode, menghitung batas bawah–atas, dan memilih toleransi sesuai kebutuhan.</li><li>Sumber: IEC 60062:2016, <em>Marking codes for resistors and capacitors</em>; IEC 60063:2015, <em>Preferred number series for resistors and capacitors</em>.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk nilai nominal C<sub>N</sub> dan toleransi relatif t%, C<sub>min</sub> = C<sub>N</sub>(1 − t/100) dan C<sub>max</sub> = C<sub>N</sub>(1 + t/100). Huruf menunjukkan persentase toleransi, bukan satuan atau nilai kapasitansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Kenali nilai nominal dan format kode, lalu temukan huruf toleransi pada posisi yang sesuai. Ubah huruf menjadi t, hitung kedua batas, dan bandingkan rentangnya dengan persyaratan aplikasi. Jangan menebak toleransi tanpa konteks penandaan.</p>
<h4>Contoh &amp; latihan</h4><p>10 µF berkode K: 9–11 µF. 100 nF berkode J: 95–105 nF. Latihan: hitung rentang 4,7 µF berkode M dan tentukan apakah memenuhi syarat 4,0–5,0 µF, dengan asumsi nilai nominal dan kode terbaca benar.</p>
<h4>Batas Cakupan</h4><p>Fokus pada toleransi kapasitansi; tidak membahas kode nilai lengkap, perubahan akibat suhu atau bias DC, penuaan, ESR, pemilihan dielektrik, komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering atau ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 12A tentang pembacaan penandaan dan sebelum Bab 12C tentang pemilihan kapasitor berdasarkan aplikasi.</p>
<h4>Kesalahan umum</h4><p>Jangan mengartikan ± sebagai batas satu arah, menerapkan persen pada satuan keliru, atau menganggap toleransi menjamin nilai tetap selama operasi. Toleransi adalah rentang terhadap nilai nominal, bukan perubahan akibat kondisi kerja.</p>
  </details>
<details>
<summary><h3>C. Identifikasi polaritas fisik elektrolitik radial, SMD kaleng, dan tantalum</h3></summary>
<p><strong>Brief:</strong> Rancangan subbab praktik untuk membaca penanda polaritas pada tiga bentuk kapasitor dan memeriksa kecocokannya dengan polaritas papan.</p>
<h4>Tujuan</h4><p>Menentukan terminal positif dan negatif dari penanda fisik serta memverifikasinya terhadap datasheet dan footprint sebelum pemasangan.</p>
<h4>Poin bahasan</h4><ul><li>Elektrolitik radial: pita lazimnya menandai negatif; kaki panjang hanya menjadi petunjuk positif sebelum dipotong atau dibentuk.</li><li>SMD kaleng: pita atau tanda lazimnya menunjukkan negatif, tetapi bentuk dan letaknya berbeda antarpabrikan dan seri.</li><li>Tantalum: garis atau batang lazimnya menandai positif; jangan samakan konvensi ini dengan elektrolitik radial.</li><li>Cocokkan tanda dengan simbol polaritas datasheet, orientasi pad, dan penanda papan. Hentikan pemasangan jika tanda tidak terbaca.</li><li>Sumber: TDK, <em>Electrolytic Capacitors Technical Primer</em>; datasheet pabrikan untuk seri kapasitor yang digunakan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Polaritas adalah orientasi terminal positif (+) dan negatif (−) terhadap rangkaian. Pita, batang, takik, atau simbol pada badan bukan kode universal; pastikan artinya untuk jenis dan seri komponen terkait.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus konversi polaritas. Kenali jenis dan kode komponen; cari gambar terminal pada datasheet; cocokkan tanda badan dengan +/−; periksa simbol footprint dan papan; lalu pastikan orientasi sebelum daya diberikan. Jika tanda dan dokumen berbeda, jangan menebak: verifikasi nomor komponen atau minta pemeriksaan teknisi.</p>
<h4>Contoh &amp; latihan</h4><p>Kapasitor radial berpita dipasang pada papan dengan tanda + di pad kaki panjang. Pita mengarah ke pad −, sehingga kaki berlawanan menuju pad +; konfirmasikan lewat datasheet. Latihan: bandingkan tanda SMD kaleng dan tantalum, lalu catat petunjuk yang perlu diperiksa sebelum menentukan polaritas.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup identifikasi polaritas fisik dan pencocokan orientasi; tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 12B dan menyiapkan Bab 12D; pembacaan tanda fisik menjadi pemeriksaan saat memilih kapasitor untuk aplikasi.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua pita menandai terminal yang sama; memakai panjang kaki setelah dipotong; mengandalkan bentuk badan saja; atau melewatkan pemeriksaan datasheet dan tanda pad.</p>
  </details>
<details>
<summary><h3>D. Pemilihan kapasitor untuk decoupling IC, bulk reservoir, timing RC, dan audio</h3></summary>
<p><strong>Brief:</strong> Rancang panduan pemilihan berdasarkan fungsi rangkaian, kondisi kerja, dan verifikasi penandaan komponen.</p>
<h4>Tujuan</h4><p>Membedakan kebutuhan decoupling, reservoir, timing, dan audio; memilih kapasitor dengan memeriksa kapasitansi efektif, tegangan, toleransi, polaritas, dan batas suhu.</p>
<h4>Poin bahasan</h4><ul><li>Decoupling IC: tempatkan dekat jalur catu dan ground. C0G/NP0 stabil terhadap bias DC; X7R/X5R dapat kehilangan kapasitansi.</li><li>Bulk reservoir: periksa ESR, arus riak, polaritas, dan suhu elektrolit aluminium. Oksida dapat pulih, tetapi elektrolit mengering selama pemakaian.</li><li>Timing RC: hitung konstanta waktu dan pertimbangkan toleransi serta perubahan kapasitansi terhadap tegangan dan suhu; gunakan C0G/NP0 untuk kestabilan.</li><li>Audio: tentukan kapasitansi kopling dari impedansi masukan dan batas frekuensi bawah; periksa polaritas elektrolit terhadap tegangan DC.</li><li>Sumber: IEC 60062:2016; KEMET, KEM_C1002_X7R_SMD; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>C = kapasitansi, V = tegangan, I = arus, R = resistansi, dan τ = konstanta waktu. C0G/NP0 adalah dielektrik Kelas I; X7R dan X5R Kelas II. X7R berubah ±15% hingga 125 °C; X5R ±15% hingga 85 °C. ESR adalah resistansi seri ekuivalen; arus riak ialah arus bolak-balik yang ditanggung kapasitor.</p>
<h4>Rumus &amp; prosedur</h4><p>RC: τ = RC. Reservoir: C = IΔt/ΔV, pendekatan hubungan arus beban dan lama penahanan dengan penurunan tegangan. Tetapkan tegangan, suhu, riak, toleransi, dan fungsi; pilih teknologi serta nilai nominal, lalu verifikasi tegangan kerja dan kapasitansi efektif pada bias DC di lembar data. Pada elektrolit aluminium, kenaikan suhu 10 °C mengurangi umur menjadi setengah; penurunan 10 °C menggandakannya.</p>
<h4>Contoh &amp; latihan</h4><p>R = 10 kΩ dan C = 100 nF menghasilkan τ = 1 ms. Latihan: pilih decoupling untuk IC dengan bias DC diketahui; bandingkan kapasitansi efektif X7R dan C0G/NP0 menurut lembar data, lalu jelaskan pilihan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menerapkan pembacaan penandaan Bab 12C untuk menyaring komponen sebelum pemeriksaan lembar data; subbab 12E melanjutkan pembahasan setelah pemilihan.</p>
<h4>Kesalahan umum</h4><p>Menganggap kapasitansi nominal MLCC tetap saat terkena bias DC; mengabaikan arus riak dan ESR reservoir; menyamakan τ dengan waktu mencapai keadaan akhir; atau memasang elektrolit terbalik polaritas.</p>
  </details>
<details>
<summary><h3>E. Menangani ketidaktersediaan stok dengan substitusi dielektrik yang sah</h3></summary>
<p><strong>Brief:</strong> Panduan keputusan untuk mengganti kapasitor ketika stok kosong tanpa menganggap nilai nominal yang sama menjamin kinerja rangkaian yang sama.</p>
<h4>Tujuan</h4><p>Menyaring substitusi kapasitor berdasarkan fungsi, kondisi kerja, dan lembar teknis; mencatat alasan penerimaan atau penolakan.</p>
<h4>Poin bahasan</h4><ul>
<li>Pastikan identitas dari penandaan dan skema. IEC 60062 membantu membaca kode, bukan menyimpulkan dielektrik atau kinerja.</li>
<li>Bedakan C0G/NP0 Kelas I dari X7R dan X5R Kelas II: X7R ±15% sampai 125 °C; X5R ±15% sampai 85 °C.</li>
<li>Kapasitansi efektif MLCC Kelas II dapat turun oleh bias DC. Cocokkan kurva bias, suhu, toleransi, tegangan kerja, ESR, dan arus riak dengan aplikasi.</li>
<li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data KEMET X7R SMD; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Substitusi dielektrik mengganti teknologi kapasitor setelah batas rangkaian diverifikasi. C0G/NP0 Kelas I berbasis kalsium zirkonat, tanpa perubahan akibat bias DC atau penuaan; X7R dan X5R berbasis barium titanate, dengan kapasitansi dipengaruhi bias DC. Kode suhu X7R/X5R menyatakan rentang karakteristik, bukan kapasitansi efektif pada semua kondisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat nilai, toleransi, polaritas, tegangan, suhu, ESR, dan arus riak komponen asal. Tentukan kebutuhan rangkaian; bandingkan lembar data kandidat pada tegangan DC dan suhu nyata, bukan hanya kapasitansi tercetak. Untuk elektrolit aluminium, verifikasi polaritas, ESR, arus riak, dan umur; pengeringan elektrolit membatasi umur. Menurut TDK, penurunan suhu 10 °C menggandakan umur, sedangkan kenaikan 10 °C membaginya dua. Tolak kandidat jika satu batas aplikasi tidak terpenuhi.</p>
<h4>Contoh &amp; latihan</h4><p>X5R bukan pengganti otomatis X7R: periksa suhu maksimum dan kapasitansi efektif pada bias kerja. Latihan: bandingkan keduanya pada tegangan, suhu, dan kapasitansi yang ditentukan pengajar; catat data lembar teknis pendukung keputusan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), soldering, maupun ESD (Buku 34). Pengganti tidak ditetapkan tanpa data rangkaian dan lembar teknis.</p>
<h4>Keterkaitan</h4><p>Melanjutkan pembacaan penandaan dan pemilihan aplikasi pada Bab 12D; menyiapkan perbandingan sifat komponen pasif pada Bab 13.</p>
<h4>Kesalahan umum</h4><p>Menyamakan nilai tercetak dengan kapasitansi efektif, mengabaikan polaritas elektrolit, atau menganggap peringkat suhu X7R/X5R menjamin kapasitansi tetap saat mendapat bias DC.</p>
  </details>
</details>


<details>
<summary><h2>Bab 13: Fisika Induktor, Material Inti, dan Parameter Datasheet Utama</h2></summary>

<p><strong>Catatan:</strong> Menjelaskan prinsip induktansi elektromagnetik, jenis material inti ferit/serbuk besi/udara, serta makna parameter DCR, I_sat, dan I_rms.</p>

<details>
<summary><h3>A. Hubungan tegangan-arus v = L·di/dt dan energi medan magnet 1/2 LI²</h3></summary>
<p><strong>Brief:</strong> Blueprint subbab pengantar untuk menghubungkan perubahan arus, tegangan induktor, dan energi tersimpan; tempatkan setelah Bab 12 dan sebelum Bab 13B.</p>
<h4>Tujuan</h4><p>Menafsirkan v = L·di/dt, menghitung tegangan induksi dan energi ideal, serta mengaitkan batas model ideal dengan datasheet.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan arus menimbulkan tegangan induksi; besarannya ditentukan L dan laju perubahan arus.</li><li>Arus tetap menghasilkan tegangan ideal nol, sedangkan arus berubah menimbulkan tegangan; tanda mengikuti arah acuan tegangan dan arus.</li><li>Turunkan W = 1/2 LI² dari daya sesaat p = vi; induktor menyimpan, bukan menghasilkan, energi.</li><li>Pada komponen nyata, DCR menyebabkan rugi, I_sat menandai batas penurunan induktansi, dan I_rms dibatasi kenaikan suhu. Datasheet Vishay IDC-7328: 1,0 µH ±20%, DCR maks. 9 mΩ, I_sat 20,0 A, I_rms 8,6 A; angka khusus komponen tersebut.</li><li>Sumber: Vishay Dale IFDC2525DZ Datasheet, Doc. 34633; Vishay IDC-7328 Datasheet, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>v: tegangan induktor (V); L: induktansi (H); i: arus (A); di/dt: laju perubahan arus (A/s); W: energi magnet (J). Rumus W = 1/2 LI² mengasumsikan induktor linear dan L konstan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung besar tegangan |v| = L|di/dt| dengan satuan seragam, misalnya µH ke H. Hitung energi W = 1/2 LI² menggunakan arus sesaat. Nyatakan tanda arah terpisah dari besar nilai dan periksa batas datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Jika L = 100 µH dan di/dt = 20 kA/s, |v| = 2 V. Pada arus 0,2 A, energi ideal = 2 µJ. Latihan: hitung tegangan untuk perubahan arus sama dengan arah berlawanan dan jelaskan perubahan tandanya.</p>
<h4>Batas Cakupan</h4><p>Bahas induktansi dan energi saja; tanpa rincian material inti, desain rangkaian, atau prosedur pengukuran. Tidak mencakup RF/gelombang mikro, regulator linier/switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menyiapkan Bab 13B tentang material inti dan pembacaan DCR, I_sat, serta I_rms pada datasheet.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan L dengan energi, mengabaikan satuan waktu, menganggap tegangan selalu searah, atau menyamakan batas I_sat dan I_rms.</p>
  </details>
<details>
<summary><h3>B. Perbandingan inti udara, ferit MnZn/NiZn, dan serbuk besi/alloy</h3></summary>
<p><strong>Brief:</strong> Rancang subbab perbandingan bahan inti untuk membantu pembaca menafsirkan pilihan induktor dan parameter datasheet, tanpa mengubahnya menjadi panduan desain RF.</p>
<h4>Tujuan</h4><p>Mengaitkan bahan inti dengan permeabilitas, rugi inti, saturasi, dan batas arus; membedakan DCR, I_sat, I_rms; serta memeriksa kondisi ukur sebelum membandingkan komponen.</p>
<h4>Poin bahasan</h4><ul>
<li>Inti udara bebas rugi histeresis inti dan saturasi feromagnetik, tetapi permeabilitas efektif rendah; induktansi tertentu memerlukan lebih banyak lilitan atau geometri lebih besar.</li>
<li>Ferit MnZn umumnya untuk frekuensi lebih rendah dan permeabilitas tinggi; NiZn beresistivitas lebih tinggi dan lazim untuk frekuensi lebih tinggi. Keduanya tetap memiliki rugi dan batas fluks yang bergantung pada bahan serta kondisi operasi.</li>
<li>Serbuk besi dan alloy memiliki celah udara terdistribusi; induktansi, rugi, dan saturasi bergantung pada komposisi serta konstruksi. Nama bahan saja tidak menunjukkan kemampuan arus.</li>
<li>DCR adalah resistansi lilitan; I_sat, arus pada kriteria penurunan induktansi tertentu; I_rms, arus yang dibatasi kenaikan suhu. IDC-7328: 1,0 µH ±20%, DCR maks. 9 mΩ, I_sat 20,0 A, I_rms 8,6 A.</li>
<li>Sumber: Vishay Dale IDC-7328, Doc. 34008; Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>L = induktansi, N = jumlah lilitan, μ = permeabilitas efektif, A = luas penampang inti, dan l = panjang lintasan magnetik. DCR dalam Ω; I_sat dan I_rms dalam A. Baca kriteria uji bersama setiap nilai.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan L ≈ μN²A/l untuk menjelaskan pengaruh inti, bukan memprediksi komponen jadi. Catat L dan toleransi, DCR, kriteria penurunan L untuk I_sat, serta batas kenaikan suhu untuk I_rms. Samakan frekuensi, suhu, dan metode uji sebelum memilih.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan IDC-7328 dengan IFDC2525DZ: pada IFDC2525DZ, I_rms ditetapkan pada ΔT ≤40 °C dan I_sat pada penurunan L₀ ≤35%. Tandai mengapa kedua arus tidak dapat dipertukarkan dan data uji yang masih perlu diperiksa.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas desain komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Perbandingan bahan bersifat pengantar; angka desain harus merujuk datasheet komponen.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 13A tentang induktansi elektromagnetik dan menyiapkan Bab 13C tentang parameter datasheet. Hubungkan sifat inti dengan energi medan magnet tanpa mengulang uraian fisika sebelumnya.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan I_sat dengan arus aman kontinu atau DCR dengan impedansi total, dan jangan bandingkan angka tanpa kriteria uji. Tidak ada satu keluarga bahan yang selalu unggul: komposisi, bentuk inti, celah, frekuensi, suhu, dan konstruksi lilitan turut menentukan.</p>
  </details>
<details>
<summary><h3>C. Konstruksi berpelindung (shielded drum core) versus terbuka (unshielded)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab perbandingan konstruksi induktor sebagai panduan memilih komponen berdasarkan medan bocor, ruang, arus, dan parameter datasheet—bukan sebagai katalog produk.</p>
<h4>Tujuan</h4><p>Pembaca membedakan inti drum berpelindung dan terbuka, menjelaskan pengaruh pelindung pada jalur fluks, serta menyaring kandidat berdasarkan DCR, I_sat, I_rms, ukuran, dan kondisi uji.</p>
<h4>Poin bahasan</h4><ul>
<li>Uraikan inti drum, lilitan, dan ferit. Pada tipe berpelindung, bahan inti atau strukturnya membatasi medan bocor; tipe terbuka tidak memiliki pelindung serupa dan medan bocornya dapat lebih besar. Pelindung tidak menghapus medan atau menjamin hasil EMC.</li>
<li>Bandingkan risiko kopling dengan ruang pemasangan dan tata letak. Dampak bergantung pada jarak, orientasi, arus, dan rancangan papan; datasheet tidak menetapkan satu nilai medan bocor untuk semua kondisi.</li>
<li>Contoh shielded drum core ferit SMD: Vishay IFDC2525DZ, 7,0 × 7,0 × 4,0 mm, 1,5–1000 µH, suhu operasi −40 hingga +105 °C. Cantumkan kondisi uji induktansi sesuai rentang, bukan sebagai pengukuran universal.</li>
<li>I_sat mengacu pada arus saat induktansi turun hingga kriteria datasheet; I_rms dibatasi kenaikan suhu. IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I_sat 20,0 A, I_rms 8,6 A. Jangan samakan kedua arus.</li>
<li>Sumber: Vishay Dale IFDC2525DZ, dok. 34633, revisi 23 Mei 2025; Vishay IDC-7328, dok. 34008.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>L adalah induktansi dalam henry (H); DCR ialah resistansi lilitan arus searah; I_sat ialah arus pada kriteria penurunan induktansi yang ditetapkan; I_rms ialah arus efektif pada batas termal datasheet. Kriteria I_sat dan kenaikan suhu I_rms dapat berbeda antarseri.</p>
<h4>Rumus &amp; prosedur</h4><p>Energi tersimpan E = ½LI² memberi konteks arus, bukan batas kerja. Cocokkan L, DCR, I_sat, I_rms, dimensi, suhu, dan kondisi uji; verifikasi penurunan L serta suhu pada arus dan tata letak aplikasi. Nilai arus tidak dapat dijumlahkan atau dianggap berlaku tanpa kondisi.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua datasheet dan tandai komponen yang memenuhi kebutuhan L serta arus aplikasi. Pada IDC-7328, identifikasi DCR maksimum, I_sat, dan I_rms; jelaskan mengapa 20,0 A bukan pengganti batas termal 8,6 A. Jangan simpulkan performa EMC tanpa pengukuran.</p>
<h4>Batas Cakupan</h4><p>Pembahasan terbatas pada induktor daya dan konstruksi inti drum, tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching, soldering, maupun ESD.</p>
<h4>Keterkaitan</h4><p>Hubungkan dengan Bab 13A tentang induktansi dan material inti serta 13B tentang parameter datasheet. Subbab 13D melanjutkan pemilihan induktor berdasarkan kebutuhan rangkaian tanpa mengulang uraian konstruksi.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap semua induktor berpelindung bebas gangguan atau ferit menentukan seluruh kinerja. Periksa kriteria uji sebelum membandingkan arus; jangan samakan DCR dengan impedansi pada frekuensi kerja atau abaikan toleransi L.</p>
  </details>
<details>
<summary><h3>D. Arus saturasi I_sat (penurunan induktansi L_0 20–35%) vs arus termal I_rms</h3></summary>
<p><strong>Brief:</strong> Rancang subbab pembeda dua batas arus induktor melalui definisi datasheet, pembacaan kurva, dan pemeriksaan contoh; tekankan bahwa nilai keduanya tidak dapat dipertukarkan.</p>
<h4>Tujuan</h4><p>Membedakan I_sat, batas berbasis penurunan induktansi, dari I_rms, batas berbasis kenaikan suhu, serta memilih sesuai kondisi kerja.</p>
<h4>Poin bahasan</h4><ul><li>L_0 ialah induktansi acuan; I_sat terjadi saat induktansi turun ke ambang produsen, misalnya 20–35%.</li><li>Saturasi inti menurunkan induktansi efektif saat arus naik, sehingga riak arus dan respons rangkaian berubah.</li><li>I_rms ditentukan oleh kenaikan suhu, kondisi uji, dan pembuangan panas; bukan ambang saturasi.</li><li>Bandingkan pemanasan I²R akibat DCR dengan perubahan L terhadap arus; periksa kondisi uji dan catatan datasheet.</li><li>Sumber: Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I_sat: arus saat L turun sebesar persentase tertentu terhadap L_0. IFDC2525DZ menetapkan penurunan L_0 sebesar 35%. I_rms: arus efektif dengan kenaikan suhu dalam batas datasheet; IFDC2525DZ menetapkan ΔT ≤40 °C. DCR ialah resistansi lilitan arus searah.</p>
<h4>Rumus &amp; prosedur</h4><p>Penurunan relatif L = (L_0 − L(I))/L_0 × 100%. Periksa ambang I_sat, ΔT untuk I_rms, DCR, suhu sekitar, dan kondisi ukur pada datasheet. Cocokkan batas terendah dengan arus puncak dan arus efektif; jangan samakan hasil uji dengan kondisi berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328 mencantumkan 1,0 µH ±20%, DCR maks. 9 mΩ, I_sat 20,0 A, dan I_rms 8,6 A. Tentukan batas untuk arus puncak dan arus efektif; jelaskan mengapa selisih kedua angka bukan izin operasi tanpa pemeriksaan suhu.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 13C tentang pembacaan datasheet material inti; lanjutkan ke Bab 13E tentang parameter atau pemilihan induktor.</p>
<h4>Kesalahan umum</h4><p>Menganggap I_sat sebagai arus maksimum aman atau I_rms sebagai penanda saturasi; membandingkan nilai tanpa mencocokkan ambang penurunan L, ΔT, dan kondisi pengukuran.</p>
  </details>
<details>
<summary><h3>E. Resistansi DC (DCR) dan kerugian inti (hysteresis serta arus eddy)</h3></summary>
<p><strong>Brief:</strong> Subbab ini memisahkan rugi tembaga pada lilitan dari rugi magnetik pada inti, lalu menghubungkannya dengan pembacaan datasheet dan pemilihan induktor.</p>
<h4>Tujuan</h4><p>Menafsirkan DCR, memperkirakan rugi konduksi, serta mengenali penyebab dan dampak rugi inti pada pemanasan dan efisiensi.</p>
<h4>Poin bahasan</h4><ul>
<li>DCR ialah resistansi lilitan yang diukur dengan arus searah; menyebabkan jatuh tegangan dan pemanasan, serta dapat naik saat suhu lilitan meningkat.</li>
<li>Hysteresis menghabiskan energi saat magnetisasi inti berulang; arus eddy terinduksi di dalam bahan inti. Keduanya menambah rugi saat fluks berubah.</li>
<li>Rugi inti bergantung pada bahan, frekuensi, dan kondisi fluks; DCR tidak mencakup seluruh rugi induktor.</li>
<li>Sumber: Vishay Dale IDC-7328, Doc. 34008; Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>DCR (DC resistance) dinyatakan dalam Ω atau mΩ. P<sub>Cu</sub> ialah rugi lilitan, P<sub>inti</sub> rugi magnetik. I<sub>rms</sub> adalah arus efektif untuk batas kenaikan suhu pabrikan; I<sub>sat</sub> terkait penurunan induktansi akibat bias arus. Kriteria keduanya dapat berbeda antarseri.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan rugi lilitan: P<sub>Cu</sub> = I<sub>rms</sub><sup>2</sup> × DCR. Samakan satuan, gunakan arus kerja efektif, lalu bandingkan dengan batas termal datasheet. Periksa kondisi pengukuran DCR serta definisi I<sub>rms</sub> dan I<sub>sat</sub>; masukkan P<sub>inti</sub> dalam evaluasi daya total bila tersedia. Rumus ini tidak menghitung rugi inti.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328 mencantumkan induktansi 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, dan I<sub>rms</sub> 8,6 A. Hitung batas perkiraan P<sub>Cu</sub> pada 8,6 A dengan DCR maksimum; nyatakan asumsi suhu dan mengapa hasilnya bukan rugi total.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan material inti dan parameter datasheet pada Bab 13D, serta menyiapkan perbandingan parameter pemilihan induktor pada Bab 13F.</p>
<h4>Kesalahan umum</h4><p>Menggunakan arus puncak sebagai I<sub>rms</sub>, menganggap I<sub>sat</sub> sebagai batas suhu, memakai DCR nominal saat datasheet memberi nilai maksimum, atau mengabaikan rugi inti pada frekuensi tinggi.</p>
  </details>
<details>
<summary><h3>F. Interpretasi kondisi uji LCR (100 kHz / 1 kHz, 0,3 V) pada datasheet</h3></summary>
<p><strong>Brief:</strong> Panduan membaca frekuensi dan tegangan uji induktansi, lalu menghubungkannya dengan parameter kerja komponen.</p>
<h4>Tujuan</h4><p>Menafsirkan kondisi ukur LCR pada datasheet induktor, membandingkan nilai secara setara, serta membedakan induktansi terukur dari batas arus dan resistansi lilitan.</p>
<h4>Poin bahasan</h4><ul><li>Vishay IFDC2525DZ: induktansi ≤8,2 µH diuji pada 100 kHz/0,3 V; induktansi ≥10 µH pada 1 kHz/0,3 V.</li><li>Tegangan uji 0,3 V bukan tegangan kerja maksimum atau jaminan perilaku pada arus beban.</li><li>DCR adalah resistansi DC; I_sat membatasi penurunan induktansi akibat arus; I_rms membatasi kenaikan suhu.</li><li>Sumber: Vishay Dale IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L ialah induktansi terukur dalam henry; kHz dan V menyatakan frekuensi dan tegangan uji. DCR ialah resistansi arus searah. Pada IDC-7328, I_sat 20,0 A ditetapkan saat L0 turun ≤35%; I_rms 8,6 A terkait kenaikan suhu ≤40 °C. Keduanya bukan nilai uji LCR.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat L, frekuensi, dan tegangan uji persis sesuai datasheet. Bandingkan komponen hanya pada kondisi pengukuran sebanding; jangan menyetarakan hasil 1 kHz dan 100 kHz tanpa data tambahan. Periksa DCR, I_sat, I_rms, suhu, dan dimensi terhadap rancangan. Verifikasi rangkaian pada arus kerja tetap diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>IFDC2525DZ: ≤8,2 µH pada 100 kHz/0,3 V dan ≥10 µH pada 1 kHz/0,3 V. IDC-7328: 1,0 µH ±20%, DCR maks 9 mΩ, I_sat 20,0 A, I_rms 8,6 A. Latihan: tandai kondisi uji L dan bedakan ketiga batas listrik tersebut.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kondisi uji LCR dan parameter datasheet induktor; tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 13E tentang material inti dan parameter induktor, sebagai bekal memilih komponen sebelum Bab 14.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap 0,3 V sebagai batas operasi, mengabaikan frekuensi uji, memakai I_sat sebagai arus RMS, atau membandingkan nilai L tanpa memeriksa kondisi ukur dan toleransi.</p>
  </details>
</details>


<details>
<summary><h2>Bab 14: Jenis Induktor Daya, Choke, dan Ferrite Bead (Non-RF)</h2></summary>

<p><strong>Catatan:</strong> Membedakan induktor daya DC/DC, choke penyaring noise, dan manik ferit dalam aplikasi catu daya dan jalur sinyal papan.</p>

<details>
<summary><h3>A. Induktor daya SMD (seperti seri shielded drum core 7×7 mm)</h3></summary>
<p><strong>Brief:</strong> Rancang materi untuk mengenali induktor daya SMD, membaca parameter lembar data, dan memilih komponen untuk catu daya DC/DC tanpa menyamakan rating arusnya.</p>
<h4>Tujuan</h4><p>Membedakan induktor daya dari choke noise dan manik ferit, serta menilai induktansi, DCR, arus, ukuran, dan kondisi pengukuran sebelum memilih komponen.</p>
<h4>Poin bahasan</h4><ul><li>Induktor menyimpan energi pada konverter DC/DC. Inti ferit berpelindung membatasi medan bocor, tetapi tidak menghapus rugi atau batas arus.</li><li>Pahami L, toleransi, DCR, I<sub>sat</sub>, dan I<sub>rms</sub>; I<sub>sat</sub> bukan arus kontinu.</li><li>Vishay IFDC2525DZ, shielded drum core 7×7 mm: 7,0×7,0×4,0 mm, 1,5–1000 µH, −40 hingga +105 °C. Kondisi ukur L berbeda menurut rentang.</li><li>Bandingkan rating dengan titik kerja, arus riak, suhu, ruang PCB, dan kondisi uji. I<sub>rms</sub> IFDC2525DZ memakai kenaikan suhu maksimum 40 °C; I<sub>sat</sub> ditetapkan saat L<sub>0</sub> turun 35%.</li><li>Sumber: Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L dalam henry, lazimnya µH; DCR ialah resistansi DC lilitan. I<sub>sat</sub> berbasis penurunan induktansi, sedangkan I<sub>rms</sub> berkaitan dengan pemanasan. Nilai bergantung pada kriteria dan kondisi uji produsen.</p>
<h4>Rumus &amp; prosedur</h4><p>Energi magnetik ideal: E = ½LI². Catat arus DC dan riak, lalu periksa L pada kondisi arus itu, I<sub>sat</sub>, rugi DCR, kenaikan suhu, toleransi, dan suhu kerja. Cocokkan frekuensi serta amplitudo uji dengan datasheet: IFDC2525DZ diuji pada 100 kHz/0,3 V untuk L ≤ 8,2 µH dan 1 kHz/0,3 V untuk L ≥ 10 µH.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A. Jelaskan mengapa 20,0 A bukan otomatis arus kontinu aman; bandingkan DCR dan batas suhu dengan kebutuhan rancangan.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF atau gelombang mikro, rumpun Antena, RF, dan Gelombang Radio; tidak mengulang regulator linier/switching (Buku 39) atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 13 dan sebelum Bab 14B; hubungkan pemilihan induktor daya dengan pembahasan choke dan manik ferit sebagai penyaring noise.</p>
<h4>Kesalahan umum</h4><p>Menganggap satu rating arus berlaku untuk semua kondisi; mengabaikan definisi I<sub>sat</sub>, kriteria I<sub>rms</sub>, DCR, toleransi, atau kondisi uji; memilih induktansi hanya dari nilai nominal tanpa memeriksa arus dan suhu kerja.</p>
  </details>
<details>
<summary><h3>B. Induktor axial ber-kode warna dan toroidal untuk filter frekuensi rendah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Melatih pembaca mengenali kode induktor axial, memahami induktor toroidal, dan memeriksa kesesuaiannya untuk filter frekuensi rendah pada catu daya atau jalur sinyal.</p>
<h4>Poin bahasan</h4><ul>
<li>Induktor axial berkaki aksial; gelang warna dapat menunjukkan nilai, tetapi harus ditafsirkan menurut dokumentasi produsen. IEC 60062 mengatur kode resistor dan kapasitor, bukan induktor.</li>
<li>Kenali bentuk toroidal dan penggunaannya sebagai induktor filter; bentuknya saja tidak menunjukkan bahan inti, jumlah lilitan, atau kemampuan arus.</li>
<li>Bandingkan induktansi, toleransi, DCR, arus kerja, dan pemasangan. Bedakan batas arus akibat kenaikan suhu dari batas saturasi produsen.</li>
<li>Latih pembacaan lembar data dan pemeriksaan rangkaian; kode, kondisi ukur, dan batas operasi berbeda antarproduk.</li>
<li>Sumber: IEC 60062:2016 (ruang lingkup kode resistor dan kapasitor); Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025; Vishay IDC-7328, Doc. 34008.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Induktansi L dinyatakan dalam henry (H), lazimnya µH atau mH; DCR ialah resistansi lilitan arus searah. Toroidal berarti inti berbentuk cincin, bukan nilai listrik tertentu. Tafsirkan kode warna axial hanya dengan tabel produsen; jangan mengasumsikan kode gelang resistor berlaku.</p>
<h4>Rumus &amp; prosedur</h4><p>Induktor ideal memiliki reaktansi X<sub>L</sub> = 2πfL (Ω). Tentukan frekuensi gangguan dan L, hitung X<sub>L</sub>, lalu periksa DCR, arus kerja, toleransi, dan kondisi ukur pada lembar data. Untuk filter LC, evaluasi kapasitor dan beban; f<sub>0</sub> = 1/(2π√(LC)) tidak menjamin frekuensi potong rangkaian nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Pada Vishay IDC-7328, spesifikasinya 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, dan I<sub>rms</sub> 8,6 A. Minta pembaca membedakan batas saturasi dan arus RMS serta menilai kecukupan data untuk memilih filter. Untuk gelang induktor axial, cari tabel produsen sebelum menetapkan nilainya.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF atau gelombang mikro, regulator linier/switching (Buku 39), soldering, maupun ESD (Buku 34). Fokus pada induktor pasif untuk filter frekuensi rendah dan pembacaan spesifikasi.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 14A sebagai pengantar pemilihan bentuk induktor dan sebelum Bab 14C tentang choke serta ferrite bead. Hubungkan pemilihan L dengan kapasitor filter pada bab kapasitor.</p>
<h4>Kesalahan umum</h4><p>Menerapkan kode resistor pada gelang induktor tanpa rujukan; menyamakan I<sub>sat</sub> dan I<sub>rms</sub>; mengabaikan DCR, toleransi, atau frekuensi ukur; serta menganggap semua inti toroidal berkarakteristik sama.</p>
  </details>
<details>
<summary><h3>C. Common-mode choke (CMC) untuk peredaman derau jalur daya AC/DC</h3></summary>
<p><strong>Brief:</strong> Rancang subbab sebagai panduan memilih dan menempatkan CMC pada jalur catu daya AC/DC serta papan elektronik, dengan membedakan derau common-mode dari arus kerja normal dan derau diferensial.</p>
<h4>Tujuan</h4><p>Menjelaskan prinsip dua lilitan CMC, parameter datasheet, dan kecocokan komponen terhadap arus, tegangan, serta lingkungan rangkaian; CMC bukan induktor daya tunggal.</p>
<h4>Poin bahasan</h4><ul><li>Arus diferensial normal pada pasangan jalur menghasilkan fluks saling meniadakan; arus common-mode searah menghasilkan fluks yang menambah impedansi derau.</li><li>CMC menekan derau common-mode, sedangkan induktor daya DC/DC menyimpan energi dan membawa arus beban. Kinerja bergantung pada frekuensi, impedansi sumber dan beban, serta tata letak.</li><li>Seleksi: periksa arus kerja, resistansi DC tiap lilitan, rentang frekuensi, tegangan kerja, kenaikan suhu, arus saturasi bila dinyatakan, dimensi, dan kondisi pemasangan pada datasheet. Induktansi saja tidak menentukan kinerja.</li><li>Tempatkan dekat jalur masuk atau sumber derau; pastikan jalur pergi-pulang melewati lilitan sesuai konfigurasi, lalu periksa penurunan tegangan dan suhu pada arus beban.</li><li>Sumber: Datasheet CMC produsen adalah rujukan utama parameter komponen terpilih. Sumber primer yang disediakan—IEC 60062, IEC 60063, panduan kapasitor KEMET/Murata, TDK, serta datasheet Vishay IFDC2525DZ dan IDC-7328—tidak memberikan spesifikasi CMC; jangan jadikan bukti parameter CMC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Common-mode choke (CMC) ialah komponen berkopel magnetik dengan lilitan pada jalur berpasangan. Arus common-mode searah pada kedua jalur; arus diferensial berlawanan arah. Ini mendefinisikan mode, bukan menjamin nilai redaman.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi awal rugi konduksi tiap lilitan dengan P = I<sup>2</sup>R<sub>DC</sub>, memakai arus dan resistansi sesuai datasheet serta konfigurasi aktual. Cocokkan tegangan, arus, suhu, dan kebutuhan frekuensi. Verifikasi redaman lewat pengukuran rangkaian nyata; rumus induktor ideal tidak cukup memprediksi kinerja CMC.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan dua CMC dalam tabel berdasarkan arus terukur, R<sub>DC</sub>, kondisi uji impedansi, dimensi, dan batas suhu. Tandai data yang tidak tersedia, jangan memperkirakannya. Latihan: tentukan pengukuran pembeda gangguan common-mode dan diferensial.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), pengulangan regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemilihan induktor daya dan choke di Bab 14B, lalu mengantar Bab 14D tentang manik ferit; fungsi dan kriteria seleksinya berbeda.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan impedansi common-mode dengan induktansi pada satu frekuensi, abaikan R<sub>DC</sub> dan pemanasan, pasang hanya satu jalur, atau janjikan redaman tanpa data uji pada rangkaian sasaran.</p>
  </details>
<details>
<summary><h3>D. Ferrite bead: impedansi resistif pada frekuensi tinggi (mis. 100 MHz)</h3></summary>
<p><strong>Brief:</strong> Rancang subbab pengantar pemilihan manik ferit untuk meredam noise pada catu daya dan jalur sinyal papan; tekankan bahwa angka impedansi bergantung pada frekuensi dan bukan nilai resistansi DC.</p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan manik ferit dari induktor daya dan choke, membaca kurva impedansi, serta menilai kecocokannya untuk jalur berarus DC atau sinyal.</p>
<h4>Poin bahasan</h4><ul><li>Manik ferit dipasang seri; impedansinya meningkat pada rentang frekuensi tertentu. Contoh 600 Ω pada 100 MHz hanya bermakna jika frekuensi dan kondisi ukur diketahui.</li><li>Impedansi kompleks Z = R + jX. Bagian resistif mengubah energi noise frekuensi tinggi menjadi panas; bagian reaktif dapat memantulkan atau mengubah respons rangkaian.</li><li>Bandingkan kurva Z, R, dan X, bukan satu angka. Periksa resistansi DC, arus terukur, penurunan tegangan, suhu, ukuran, serta karakteristik sumber dan beban.</li><li>Pada catu daya, evaluasi arus dan pemanasan; pada jalur sinyal, pastikan bead tidak mengganggu bentuk sinyal atau rentang frekuensi yang diperlukan.</li><li>Sumber: datasheet manik ferit yang dipilih untuk kurva impedansi terhadap frekuensi, resistansi DC, arus, dan kondisi ukur; validasi melalui pengukuran pada papan aplikasi.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Ferrite bead atau manik ferit ialah komponen pasif seri dengan impedansi bergantung frekuensi. Z adalah impedansi (ohm), R bagian resistif, dan X reaktansi. Spesifikasi “Z pada 100 MHz” bukan resistansi DC atau nilai untuk seluruh spektrum.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan |Z| = √(R² + X²) untuk membaca besar impedansi pada frekuensi tertentu. Pilih dari kurva datasheet pada frekuensi noise sasaran, lalu cocokkan arus, DCR, dan batas suhu. Perkirakan rugi dengan P = I²R hanya bila R sesuai kondisi frekuensi dan arus; verifikasi suhu serta penurunan tegangan pada rangkaian nyata.</p>
<h4>Contoh &amp; latihan</h4><p>Bead berimpedansi 600 Ω pada 100 MHz tidak otomatis menghambat sinyal 100 MHz sebesar nilai tersebut pada semua kondisi. Tandai Z, R, dan X pada kurva datasheet, lalu pilih bead untuk jalur catu dengan arus beban diketahui tanpa melampaui rating pabrikan.</p>
<h4>Batas Cakupan</h4><p>Bahas penyaringan noise pada catu daya dan jalur sinyal papan. Jangan membahas komponen RF atau gelombang mikro, mengulang regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti 14C tentang induktor daya dan choke, lalu mengantar 14E. Bead meredam noise frekuensi tinggi, bukan menyimpan energi seperti induktor konverter.</p>
<h4>Kesalahan umum</h4><p>Menyamakan impedansi pada 100 MHz dengan DCR, memilih hanya dari angka Z maksimum, mengabaikan arus dan panas, atau tidak memeriksa dampak bead pada sinyal dan kestabilan rangkaian.</p>
  </details>
<details>
<summary><h3>E. Pembacaan kode penandaan induktor 3-digit dan huruf (2R2 = 2,2 µH, 100 = 10 µH)</h3></summary>
<p><strong>Brief:</strong> Panduan membaca kode ringkas pada induktor daya dan membedakan konvensi penandaan dari standar komponen lain.</p>
<h4>Tujuan</h4><p>Menafsirkan kode induktansi, menulis satuan dengan benar, dan memeriksa nilai pada datasheet sebelum memilih komponen.</p>
<h4>Poin bahasan</h4><ul>
<li>Pada konvensi tiga digit, dua digit pertama adalah angka signifikan dan digit terakhir menyatakan jumlah nol dalam µH: 100 = 10 µH; 102 = 1.000 µH.</li>
<li>Huruf R menggantikan tanda desimal: 2R2 = 2,2 µH. Kode huruf tidak menjamin nilai atau toleransi seragam antarpabrikan.</li>
<li>Nilai nominal berbeda dari batas operasi. Datasheet dapat mencantumkan toleransi, DCR, arus I<sub>sat</sub>, dan I<sub>rms</sub>. Vishay IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A.</li>
<li>Sumber: Vishay Dale IDC-7328 Datasheet, Doc. 34008; Vishay Dale IFDC2525DZ Datasheet, Doc. 34633, Rev. 23-May-2025; IEC 60062:2016 sebagai pembanding kode resistor dan kapasitor, bukan standar penandaan induktor.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Induktansi L dinyatakan dalam henry (H), lazimnya µH pada induktor daya. Untuk kode tiga digit, nilai = dua digit awal dikalikan 10 pangkat digit terakhir dalam µH. R pada 2R2 menandai desimal, bukan satuan baru.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk kode abc, hitung (10a+b) × 10<sup>c</sup> µH; 100: (10×1+0)×10<sup>0</sup> = 10 µH. Untuk kode R, ganti R dengan desimal dan baca satuan pada datasheet: 2R2 = 2,2 µH. Cocokkan kode lengkap atau nomor komponen dengan datasheet; nilai L saja tidak menentukan toleransi atau arus.</p>
<h4>Contoh &amp; latihan</h4><p>Latihan: tafsirkan 220 dan 4R7. Menurut konvensi contoh, hasilnya 22 µH dan 4,7 µH. Jika kode tidak cocok dengan datasheet atau satuan tidak dinyatakan, tandai belum terverifikasi.</p>
<h4>Batas Cakupan</h4><p>Fokus pada induktor daya, choke penyaring noise, dan manik ferit pada catu daya serta jalur sinyal papan. Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), soldering, maupun ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Mengikuti 14D dan mendahului Bab 15. Gunakan kode untuk identifikasi, lalu rujuk pembahasan karakteristik arus dan resistansi induktor.</p>
<h4>Kesalahan umum</h4><p>Menganggap kode tiga digit universal; membaca 100 sebagai 100 µH; mengabaikan satuan atau datasheet; serta menyamakan kode induktor dengan kode resistor dan kapasitor dalam IEC 60062.</p>
  </details>
</details>


<details>
<summary><h2>Bab 15: Komponen Pasif dalam Rangkaian Dasar RC, RL, dan RLC</h2></summary>

<p><strong>Catatan:</strong> Menghitung perilaku transien dan respons frekuensi dasar tanpa memasuki teori RF.</p>

<details>
<summary><h3>A. Konstanta waktu RC (τ = R·C) dan profil pengisian/pengosongan eksponensial</h3></summary>
<p><strong>Brief:</strong> Rancangan subbab menuntun pembaca menghitung skala waktu dan memperkirakan tegangan kapasitor pada rangkaian RC seri sederhana. Sajikan grafik, satu contoh hitung, dan latihan; tempatkan sebagai pengantar analisis transien sebelum Subbab 15B.</p>
<h4>Tujuan</h4><p>Menentukan τ dari R dan C, membedakan pengisian dan pengosongan, serta menghitung tegangan kapasitor pada waktu tertentu dengan kondisi awal dan akhir yang jelas.</p>
<h4>Poin bahasan</h4><ul><li>Konstanta waktu τ = R·C; gunakan ohm dan farad agar hasil dalam sekon.</li><li>Dengan sumber DC, kapasitor mula-mula kosong mengisi menuju V<sub>akhir</sub>; saat sumber dilepas melalui R, tegangan turun menuju nol. Keduanya berprofil eksponensial.</li><li>Setelah satu τ, pengisian mencapai sekitar 63% perubahan total dan pengosongan menyisakan sekitar 37% nilai awal; ini pendekatan, bukan ambang selesai.</li><li>Sumber: IEC 60062:2016 untuk kode penandaan komponen; IEC 60063:2015 untuk seri nilai resistor dan kapasitor. Rumus transien adalah model RC ideal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi efektif jalur pengisian/pengosongan; C: kapasitansi; τ: konstanta waktu; t: waktu sejak sakelar berubah; V<sub>C</sub>(t): tegangan kapasitor; V<sub>0</sub>: tegangan awal; V<sub>akhir</sub>: nilai tunak. R dan C dianggap tetap, sumber ideal.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung τ = R·C. Pengisian: V<sub>C</sub>(t) = V<sub>akhir</sub> − (V<sub>akhir</sub> − V<sub>0</sub>)e<sup>−t/τ</sup>. Pengosongan menuju nol: V<sub>C</sub>(t) = V<sub>0</sub>e<sup>−t/τ</sup>. Samakan satuan, tetapkan kondisi awal/akhir, hitung t/τ dan evaluasi eksponensial; pastikan hasil berada di antara nilai awal dan akhir.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh: R = 10 kΩ dan C = 100 µF menghasilkan τ = 1 s. Kapasitor kosong pada sumber 5 V mencapai sekitar 3,16 V saat t = 1 s. Latihan: tentukan τ dan V<sub>C</sub> setelah 2τ untuk R = 4,7 kΩ, C = 47 µF, V<sub>akhir</sub> = 9 V; nyatakan pembulatan dan satuan.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya RC ideal, transien orde satu, dan interpretasi grafik. Jangan membahas komponen RF/gelombang mikro, mengulang regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menerapkan identifikasi nilai R dan C dari bab sebelumnya serta menyiapkan analisis rangkaian RL dan RLC pada Subbab 15B.</p>
<h4>Kesalahan umum</h4><p>Hindari mencampur kΩ dengan Ω atau µF dengan F, menukar R dan C, menganggap pengisian mencapai nilai akhir tepat pada satu τ, atau memakai rumus pengosongan jika sumber akhir bukan nol.</p>
  </details>
<details>
<summary><h3>B. Konstanta waktu RL (τ = L/R) dan transien tegangan balik sakelar</h3></summary>
<p><strong>Brief:</strong> Blueprint menuntun pembaca menghitung perubahan arus pada rangkaian RL seri dan menilai tegangan induksi saat sakelar membuka. Sajikan langkah hitung, bentuk gelombang, serta pilihan proteksi sebagai dasar kerja, bukan pembahasan desain bertegangan tinggi.</p>
<h4>Tujuan</h4><p>Menentukan τ dari L dan R, menghitung arus eksponensial saat naik atau meluruh, dan menjelaskan tegangan balik saat arus induktor diputus.</p>
<h4>Poin bahasan</h4><ul><li>Tentukan R total lintasan, termasuk resistansi kumparan bila relevan. L dalam henry, R dalam ohm, dan τ dalam sekon.</li><li>Arus DC tanpa arus awal naik menuju nilai tunak; setelah sumber dilepas, arus meluruh melalui lintasan yang tersedia.</li><li>Induktor menentang perubahan arus. Saat sakelar membuka, polaritas induksi berbalik mempertahankan arus; kontak dapat mengalami tegangan tinggi jika lintasan terputus.</li><li>Bandingkan dioda flyback untuk beban DC dan snubber RC. Pilihan komponen serta tegangan nominal bergantung pada rangkaian.</li><li>Sumber: Vishay Dale IFDC2525DZ, lembar data Doc. 34633, untuk batas arus I_rms dan I_sat; Vishay IDC-7328, Doc. 34008, sebagai contoh data induktor. IEC 60062 dan IEC 60063 bukan dasar rumus transien.</li></ul>
<h4>Definisi &amp; notasi</h4><p>τ = L/R adalah konstanta waktu RL seri (L dalam H, R dalam Ω). i(t) adalah arus, I∞ arus tunak, dan t waktu sejak perubahan sakelar. I_rms adalah batas arus berdasarkan kenaikan suhu; I_sat terkait penurunan induktansi. Keduanya tidak menggantikan pemeriksaan transien.</p>
<h4>Rumus &amp; prosedur</h4><p>Kenaikan dari arus awal nol: i(t)=I∞(1−e^(−t/τ)), dengan I∞=V/R. Peluruhan: i(t)=I₀e^(−t/τ). Hitung R total, samakan satuan, tentukan τ, lalu evaluasi arus. Pada t=τ, kenaikan mencapai sekitar 63% nilai akhir dan peluruhan menyisakan sekitar 37%. Tegangan induktor vL=L·di/dt; tandanya bergantung arah acuan dan konvensi pasif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh hipotetis: L=10 mH dan R=100 Ω memberi τ=0,1 ms. Jika I∞=0,12 A, arus setelah satu τ saat naik sekitar 0,076 A. Latihan: hitung arus setelah dua τ dan arus tersisa satu τ setelah sakelar membuka; nyatakan asumsi lintasan peluruhan.</p>
<h4>Batas Cakupan</h4><p>Bahas rangkaian RL dasar, model ideal, dan proteksi transien tingkat pengantar. TIDAK membahas komponen RF/gelombang mikro rumpun Antena, RF, dan Gelombang Radio; regulator linier atau switching (Buku 39); maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep induktansi dari bab komponen dan menyiapkan perbandingan dengan rangkaian RLC pada Subbab C. Resistansi lintasan saat sakelar membuka dapat berbeda dari R sebelum pemutusan.</p>
<h4>Kesalahan umum</h4><p>Jangan memakai L/R tanpa menghitung R lintasan, menyamakan tegangan induksi dengan tegangan sumber, atau menganggap arus induktor langsung nol saat sakelar membuka. Jangan gunakan I_sat sebagai arus operasi kontinu tanpa memeriksa I_rms dan kondisi uji lembar data.</p>
  </details>
<details>
<summary><h3>C. Filter lolos rendah/tinggi RC orde pertama: f<sub>c</sub> = 1/(2πRC) dan −20 dB/dekade</h3></summary>
<p><strong>Brief:</strong> Rancang pembahasan perbandingan dua filter RC pasif orde pertama melalui topologi, frekuensi potong, dan pembacaan respons frekuensi; sertakan prosedur hitung serta latihan tanpa menyusun naskah penjelasan lengkap.</p>
<h4>Tujuan</h4><p>Membedakan keluaran lolos rendah/tinggi, menghitung f<sub>c</sub> dari R dan C, serta menafsirkan kemiringan asimtotik −20 dB/dekade di luar f<sub>c</sub>.</p>
<h4>Poin bahasan</h4><ul><li>Lolos rendah: R seri, C ke ground, keluaran pada C; lolos tinggi: C seri, R ke ground, keluaran pada R.</li><li>f<sub>c</sub> menandai batas pita; pada titik ini penguatan relatif kedua rangkaian ideal 1/√2 (−3 dB).</li><li>Lolos rendah turun sekitar 20 dB tiap kenaikan frekuensi sepuluh kali setelah f<sub>c</sub>; lolos tinggi naik sekitar 20 dB tiap penurunan frekuensi sepuluh kali sebelum f<sub>c</sub>.</li><li>Gunakan nilai R dan C nyata serta satuan SI, periksa beban keluaran, dan perhitungkan pergeseran f<sub>c</sub> akibat toleransi.</li><li>Sumber: IEC 60062:2016 untuk kode nilai resistor/kapasitor; IEC 60063:2015 untuk seri nilai preferen. Persamaan dan respons ideal diturunkan dari model RC.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi (Ω); C: kapasitansi (F); f: frekuensi (Hz); f<sub>c</sub>: frekuensi potong. dB menyatakan rasio amplitudo tegangan terhadap penguatan pita lolos.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan f<sub>c</sub> = 1/(2πRC). Ubah R ke Ω dan C ke F, hitung dalam Hz, lalu konversikan ke kHz bila sesuai. Respons relatif pita lolos: 1/√[1+(f/f<sub>c</sub>)²] untuk lolos rendah dan (f/f<sub>c</sub>)/√[1+(f/f<sub>c</sub>)²] untuk lolos tinggi. Kemiringan merupakan pendekatan jauh dari f<sub>c</sub>.</p>
<h4>Contoh &amp; latihan</h4><p>R = 10 kΩ dan C = 10 nF menghasilkan f<sub>c</sub> ≈ 1,59 kHz. Tentukan keluaran tiap topologi, perkirakan respons pada 10f<sub>c</sub> atau 0,1f<sub>c</sub>, lalu hitung ulang memakai nilai komponen preferen terdekat.</p>
<h4>Batas Cakupan</h4><p>Bahas hanya RC orde pertama dan model komponen ideal. TIDAK membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Hubungkan dengan Bab 15B (respons transien RC) dan Bab 15D (perluasan analisis rangkaian dasar). Nilai preferen mengaitkan hitungan dengan komponen tersedia.</p>
<h4>Kesalahan umum</h4><p>Jangan menukar titik keluaran, mencampur kΩ dengan Ω atau nF dengan F, menyamakan −3 dB dengan −20 dB, atau menganggap kemiringan asimtotik tepat di f<sub>c</sub>. Beban dapat mengubah respons ideal.</p>
  </details>
<details>
<summary><h3>D. Filter LC dan redaman resonansi RLC seri/paralel (faktor kualitas Q)</h3></summary>
<p><strong>Brief:</strong> Rancang uraian untuk menghitung frekuensi resonansi, redaman, dan respons filter LC/RLC pada rangkaian dasar; tekankan pengaruh beban dan rugi komponen.</p>
<h4>Tujuan</h4><p>Menentukan frekuensi resonansi dan Q model seri/paralel serta menafsirkan selektivitas dan peluruhan transien tanpa analisis RF.</p>
<h4>Poin bahasan</h4><ul><li>Respons filter LC bergantung susunan L, C, sumber, dan beban; LC tidak ideal.</li><li>R lebih besar menurunkan Q dan memperlebar respons RLC seri; pada RLC paralel, R lebih besar menaikkan Q dan mempersempit respons.</li><li>Bandingkan impedansi minimum ideal saat resonansi seri dan maksimum ideal saat resonansi paralel; pertimbangkan ESR induktor, kapasitor, dan beban.</li><li>Q terkait redaman transien dan lebar pita hanya sekitar resonansi; nyatakan asumsi model.</li><li>Sumber: IEC 60063:2015 untuk seri nilai komponen; datasheet Vishay IFDC2525DZ dan IDC-7328 untuk contoh parameter induktor. Rumus resonansi adalah model rangkaian ideal.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L = induktansi (H), C = kapasitansi (F), R = resistansi (Ω), f₀ = frekuensi resonansi (Hz), ω₀ = frekuensi sudut (rad/s), Q = faktor kualitas tanpa satuan. Q tinggi berarti selektivitas lebih tinggi dan redaman lebih kecil.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung ω₀=1/√(LC), lalu f₀=ω₀/(2π). RLC seri: Q=ω₀L/R=1/(ω₀CR). RLC paralel ideal, R sejajar cabang LC: Q=R/(ω₀L)=ω₀CR. Tentukan topologi dan resistansi efektif, termasuk beban; bandingkan Q dan ukur respons sekitar f₀. Untuk seri, Δf=f₀/Q adalah perkiraan lebar pita pada resonansi ber-Q cukup tinggi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk L=10 mH dan C=100 nF, f₀≈5,03 kHz. Jika R seri 10 Ω, Q≈31,6 pada model ideal. Hitung ulang saat R digandakan dan jelaskan perubahan puncak serta peluruhan. Latihan: jelaskan pengaruh beban paralel terhadap Q.</p>
<h4>Batas Cakupan</h4><p>Bahas rangkaian dasar dan respons frekuensi rendah; jangan membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 15C sebagai penerapan respons frekuensi dan sebelum Bab 15E. Kaitkan pemilihan L dan C dengan seri preferensi IEC 60063:2015.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan rumus Q seri dan paralel, mengabaikan resistansi sumber atau beban, atau menyebut resonansi sebagai frekuensi potong semua filter. Rugi nyata mengurangi Q ideal.</p>
  </details>
<details>
<summary><h3>E. Pertimbangan deviasi frekuensi potong akibat toleransi R, C, dan DC bias</h3></summary>
<p><strong>Brief:</strong> Rancang subbab untuk menaksir rentang frekuensi potong RC akibat toleransi komponen dan perubahan kapasitansi oleh bias DC, lalu mengaitkannya dengan pembacaan penandaan serta pemilihan komponen.</p>
<h4>Tujuan</h4><p>Menghitung frekuensi potong nominal dan batasnya, membedakan toleransi awal dari perubahan kapasitansi akibat bias DC, serta memilih kapasitor sesuai kondisi rangkaian.</p>
<h4>Poin bahasan</h4><ul><li>Hubungkan kode komponen dengan nilai R dan C; bedakan nilai nominal, toleransi, dan nilai efektif.</li><li>Pada RC orde satu, perubahan R atau C menggeser frekuensi potong berlawanan terhadap perubahan hasil kali RC.</li><li>C0G/NP0 Kelas I tidak menunjukkan DC bias atau penuaan. X7R dan X5R Kelas II berbasis barium titanate dapat kehilangan kapasitansi akibat DC bias. Toleransi X7R ±15% hingga 125 °C; X5R ±15% hingga 85 °C.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data KEMET X7R SMD dan panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R₀ dan C₀ adalah nilai nominal; tR dan tC toleransi relatif; Ceff kapasitansi efektif pada tegangan bias dan suhu kerja. Pada RC orde satu, fc adalah frekuensi potong, bukan resonansi.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan fc = 1/(2πRC). Batas terburuk: fc,min = 1/[2πR₀(1+tR)C₀(1+tC)] dan fc,maks = 1/[2πR₀(1−tR)C₀(1−tC)]. Jika bias mengurangi kapasitansi, hitung ulang dengan Ceff; fc naik saat Ceff turun. Jangan mengganti perhitungan batas hasil kali dengan penjumlahan toleransi.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk R₀=10 kΩ ±5% dan C₀=10 nF ±10%, fc nominal ≈1,59 kHz dan batas toleransi ≈1,38–1,86 kHz. Latihan: hitung ulang fc saat bias menurunkan Ceff, lalu bandingkan dengan hasil memakai C₀.</p>
<h4>Batas Cakupan</h4><p>Analisis dibatasi pada transien dan respons frekuensi dasar RC, RL, dan RLC, tanpa teori RF. Tidak mencakup komponen RF/gelombang mikro rumpun Antena, RF, dan Gelombang Radio, regulator linier/switching Buku 39, atau soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 15D dan sebelum Bab 16. Kaitkan hitungan dengan pembacaan kode komponen menurut IEC 60062 dan pemilihan nilai nominal seri E menurut IEC 60063.</p>
<h4>Kesalahan umum</h4><p>Menganggap nilai tercetak sama dengan kapasitansi efektif berbias; menganggap toleransi nominal sebagai batas pasti pada semua suhu; atau menyimpulkan penurunan C menurunkan fc, padahal fc berbanding terbalik dengan C.</p>
  </details>
</details>


<details>
<summary><h2>Bab 16: Kombinasi Seri–Paralel, Pembagi Tegangan, dan Impedansi Jaringan</h2></summary>

<p><strong>Catatan:</strong> Menguraikan metode perhitungan praktis penyusunan komponen pasif untuk mendapatkan nilai, daya, atau rating tegangan yang diperlukan.</p>

<details>
<summary><h3>A. Aturan seri-paralel resistor dan pembagian disipasi daya tidak merata</h3></summary>
<p><strong>Brief:</strong> Blueprint perhitungan jaringan resistor untuk memperoleh resistansi, rating daya, dan batas tegangan yang dibutuhkan. Sajikan sebagai prosedur pemilihan dan pemeriksaan, bukan katalog konfigurasi.</p>
<h4>Tujuan</h4><p>Menyederhanakan rangkaian seri-paralel, menghitung arus dan daya tiap resistor, serta menilai kecukupan susunan dan rating.</p>
<h4>Poin bahasan</h4><ul>
<li>Seri: arus sama, resistansi dijumlahkan. Paralel: tegangan sama, konduktansi dijumlahkan. Reduksi jaringan campuran dilakukan bertahap.</li>
<li>Daya tidak selalu terbagi merata: seri, P=I²R; paralel, P=V²/R. Nilai resistor berbeda menghasilkan beban daya berbeda.</li>
<li>Pilih susunan berdasarkan nilai ekuivalen, daya, dan tegangan tiap resistor. Periksa toleransi, kondisi operasi, serta pembagian tegangan aktual, bukan hanya jumlah rating nominal.</li>
<li>Gunakan seri nilai pilihan untuk menilai komponen tersedia; nilai nominal bukan nilai ekuivalen pasti. Sumber: IEC 60063:2015, Preferred number series for resistors and capacitors (E6, E12, E24, E48, E96 per dekade).</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>R: resistansi (ohm), V: tegangan (volt), I: arus (ampere), P: disipasi daya (watt), R_eq: resistansi ekuivalen, P_rated: rating daya, bukan jaminan aman pada semua kondisi.</p>
<h4>Rumus &amp; prosedur</h4><p>Seri: R_eq=ΣR_i. Paralel: 1/R_eq=Σ(1/R_i); dua resistor: R_eq=R₁R₂/(R₁+R₂). Tentukan R_eq, lalu hitung I dan V tiap elemen dengan hukum Ohm. Periksa daya: P=VI=I²R=V²/R. Bandingkan P_i dan tegangan tiap resistor dengan rating lembar data serta kondisi termal; jangan merata-ratakan daya bila arus atau tegangan cabang berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dua resistor seri berbeda pada sumber tegangan tertentu, hitung arus, jatuh tegangan, daya tiap resistor, dan komponen paling terbebani. Ulangi untuk dua cabang paralel dan bandingkan dayanya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro dari rumpun Antena, RF, dan Gelombang Radio, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Cakupan: jaringan resistor ideal dan pemeriksaan rating praktis.</p>
<h4>Keterkaitan</h4><p>Menjembatani Bab 15 dan Bab 16B; reduksi resistif serta pemeriksaan pembagian tegangan menjadi landasan pembahasan berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menjumlahkan resistor paralel, menganggap daya terbagi sama, menerapkan rating total pada tiap komponen, atau mengabaikan toleransi dan tegangan kerja. Periksa daya tertinggi pada setiap resistor.</p>
  </details>
<details>
<summary><h3>B. Resistor balancing tegangan pada kapasitor elektrolitik tersambung seri</h3></summary>
<p><strong>Brief:</strong> Rancang resistor paralel untuk membantu membagi tegangan pada kapasitor elektrolitik seri, dengan pemeriksaan arus, daya, dan batas rating.</p>
<h4>Tujuan</h4><p>Menghitung resistor balancing, memperkirakan disipasi daya, dan menilai keterbatasan pembagian tegangan kapasitor elektrolitik seri.</p>
<h4>Poin bahasan</h4><ul><li>Kapasitor seri membagi tegangan menurut kapasitansi dan muatan; perbedaan arus bocor dapat menyebabkan tegangan tunak tidak merata.</li><li>Pasang resistor paralel pada setiap kapasitor untuk membantu menyamakan tegangan, bukan menghapus variasi komponen.</li><li>Hitung arus dan daya resistor pada tegangan kerja tertinggi; periksa rating tegangan, toleransi, suhu, dan rugi daya total.</li><li>Verifikasi tegangan tiap kapasitor saat pengisian, operasi, dan pelepasan; jangan menganggap pembagian sama tanpa analisis kondisi terburuk atau pengukuran.</li><li>Sumber: TDK, Electrolytic Capacitors Technical Primer (polaritas, ESR, arus riak, arus bocor, dan pengeringan elektrolit); lembar data kapasitor dan resistor yang dipilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk n kapasitor seri, V<sub>T</sub> ialah tegangan total, V<sub>i</sub> tegangan kapasitor ke-i, C<sub>i</sub> kapasitansinya, R<sub>i</sub> resistor paralel, dan I<sub>b,i</sub>=V<sub>i</sub>/R<sub>i</sub> arus balancing. Arus bocor dan toleransi kapasitansi dapat berbeda antarunit.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan V<sub>T,max</sub>, jumlah kapasitor, dan batas V<sub>i,max</sub> berdasarkan rating serta derating. Untuk R sama, V<sub>i</sub>≈V<sub>T</sub>/n hanya berlaku jika pengaruh resistor dominan dan cabang setara. Pilih R agar arus balancing pada tegangan cabang melebihi variasi arus bocor menurut lembar data. Hitung I<sub>b,i</sub>=V<sub>i</sub>/R dan P<sub>i</sub>=V<sub>i</sub>²/R; periksa rating resistor dan panas. Evaluasi kembali pembagian dengan toleransi C, arus bocor, suhu, dan transien.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk dua kapasitor seri dengan resistor paralel sama, turunkan arus dan daya tiap resistor pada pembagian ideal, lalu periksa batas kerjanya. Ulangi untuk tegangan cabang tidak sama dan bandingkan dengan batas rating kapasitor.</p>
<h4>Batas Cakupan</h4><p>Membahas balancing resistor pada kapasitor elektrolitik seri; tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 16A tentang kombinasi seri–paralel dan mendahului Bab 16C tentang impedansi jaringan; penerapan mengacu pada rating dan data pabrikan komponen.</p>
<h4>Kesalahan umum</h4><p>Menganggap kapasitor identik, memakai tegangan total sebagai tegangan tiap unit tanpa memeriksa pembagian, mengabaikan disipasi resistor, atau menyamakan balancing tunak dengan perlindungan transien.</p>
  </details>
<details>
<summary><h3>C. Kombinasi kapasitor paralel untuk menurunkan ESR total jaringan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merancang kombinasi kapasitor paralel untuk memenuhi kapasitansi dan menekan ESR, dengan memeriksa arus riak, tegangan kerja, frekuensi, dan tata letak.</p>
<h4>Poin bahasan</h4><ul>
<li>Kapasitansi paralel bertambah; ESR ideal turun jika cabang identik berbagi arus setara. Nilai nyata dipengaruhi frekuensi, toleransi, suhu, dan induktansi parasit.</li>
<li>Pilih dielektrik sesuai kondisi kerja. X7R/X5R dapat kehilangan kapasitansi akibat bias DC; periksa kurva pabrikan, bukan hanya nilai nominal.</li>
<li>Bandingkan ESR pada frekuensi operasi dan cek arus riak tiap komponen; cabang berimpedansi lebih rendah dapat menanggung arus lebih besar.</li>
<li>Susun contoh hitung, tabel pemilihan, pemeriksaan batas operasi, dan latihan verifikasi melalui lembar data.</li>
<li>Sumber: KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX; TDK, Electrolytic Capacitors Technical Primer.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>C<sub>i</sub> adalah kapasitansi cabang ke-i; R<sub>ESR,i</sub> resistansi seri ekuivalen pada kondisi ukur tertentu; C<sub>tot</sub> dan R<sub>ESR,eq</sub> adalah nilai jaringan. ESR bukan resistansi DC dan bergantung pada frekuensi serta suhu.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk N kapasitor paralel, C<sub>tot</sub> = ΣC<sub>i</sub>. R<sub>ESR,eq</sub> = 1/Σ(1/R<sub>ESR,i</sub>) berlaku jika ESR cabang dapat dianggap resistansi pada frekuensi tinjauan; untuk komponen identik, ESR ideal ≈ ESR tunggal/N. Tetapkan kebutuhan C dan frekuensi, baca ESR serta arus riak pada lembar data, hitung jaringan, lalu verifikasi tegangan, suhu, dan pembagian arus. Ukur prototipe jika parasitik tata letak berpengaruh.</p>
<h4>Contoh &amp; latihan</h4><p>Dua kapasitor ber-ESR 0,20 Ω dan 0,10 Ω menghasilkan ESR ideal 1/(5+10) = 0,067 Ω pada kondisi ukur sama. Latihan: hitung C<sub>tot</sub>, lalu bandingkan arus cabang dan margin arus riak berdasarkan data komponen pilihan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada jaringan kapasitor praktis; tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 16B dan menyiapkan Bab 16D melalui perhitungan jaringan pasif; terkait pemilihan kapasitor, pembacaan lembar data, dan evaluasi impedansi pada frekuensi kerja.</p>
<h4>Kesalahan umum</h4><p>Menganggap ESR selalu turun tepat sebanding dengan jumlah komponen; mengabaikan frekuensi ukur, bias DC pada MLCC, arus riak, toleransi, atau panjang jalur yang menambah induktansi dan mengubah pembagian arus.</p>
  </details>
<details>
<summary><h3>D. Efek pembebanan (loading effect) pada pembagi tegangan resistif</h3></summary>
<p><strong>Brief:</strong> Rancangan subbab menuntun pembaca menghitung perubahan tegangan keluaran ketika beban dipasang pada pembagi resistif, lalu memeriksa arus dan daya komponen.</p>
<h4>Tujuan</h4><p>Memodelkan beban sebagai resistansi paralel dengan resistor bawah, menghitung tegangan aktual, dan menilai penyimpangannya dari target.</p>
<h4>Poin bahasan</h4><ul><li>Bandingkan tegangan tanpa beban dan berbeban: beban paralel menurunkan resistansi cabang bawah serta tegangan keluaran.</li><li>Gunakan ekuivalen Thévenin: tegangan tanpa beban sebagai sumber dan resistansi keluaran sebagai resistansi seri.</li><li>Pertimbangkan resistansi masukan beban, toleransi, arus pembagi, dan disipasi daya saat memilih resistor.</li><li>Latihan meliputi perhitungan, pengukuran, dan diagnosis selisih akibat pembebanan.</li><li>Sumber: Hukum Ohm dan kaidah rangkaian seri-paralel untuk penurunan rumus; IEC 60063:2015 untuk seri nilai resistor E6–E96; IEC 60062:2016 untuk kode penandaan resistor.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R1 menghubungkan sumber Vs ke keluaran; R2 menghubungkan keluaran ke ground; RL ialah resistansi masukan beban. V0 adalah tegangan tanpa beban dan VL saat RL terpasang. Loading effect ialah perubahan V0 menjadi VL akibat arus beban.</p>
<h4>Rumus &amp; prosedur</h4><p>Tanpa beban: V0 = Vs·R2/(R1+R2). Dengan beban: Rp = R2·RL/(R2+RL), lalu VL = Vs·Rp/(R1+Rp). Ekuivalen Thévenin: V0 = Vs·R2/(R1+R2), Rth = R1·R2/(R1+R2), dan VL = V0·RL/(Rth+RL). Hitung I = (Vs−VL)/R1, arus cabang bawah VL/Rp, dan daya tiap resistor P = I²R; periksa toleransi keluaran serta rating daya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk Vs = 12 V dan R1 = R2 = 10 kΩ, V0 = 6 V. Jika RL = 10 kΩ, Rp = 5 kΩ, VL = 4 V, dan arus R1 = 0,8 mA. Latihan: tentukan RL minimum agar keluaran sekurang-kurangnya 5,5 V, lalu uji dampak toleransi resistor.</p>
<h4>Batas Cakupan</h4><p>Mencakup pembagi DC resistif dengan beban yang dimodelkan sebagai resistansi masukan. Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan kombinasi seri-paralel pada Bab 16C dan menyiapkan analisis impedansi jaringan pada Bab 16E; hubungkan hasil hitung dengan pemilihan nilai seri resistor serta pemeriksaan rating daya.</p>
<h4>Kesalahan umum</h4><p>Menganggap RL tidak memengaruhi keluaran; memakai rumus tanpa beban setelah RL dipasang; mencampur arus total dan arus cabang; serta memeriksa tegangan tanpa mengecek daya dan toleransi resistor.</p>
  </details>
<details>
<summary><h3>E. Induktansi saling (mutual coupling) bila dua induktor diletakkan berdekatan</h3></summary>
<p><strong>Brief:</strong> Rancang subbab praktis untuk menilai pengaruh medan magnet satu induktor terhadap induktor lain dalam jaringan pasif, tanpa menganggap nilai induktansi komponen berubah hanya karena keduanya berdekatan.</p>
<h4>Tujuan</h4><p>Mengenali kopling magnetik, menggunakan induktansi saling untuk analisis tegangan, dan menentukan kapan jarak atau orientasi perlu diuji pada rangkaian nyata.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan arus pada induktor pertama dapat menginduksi tegangan pada induktor kedua; pengaruh bergantung pada geometri, jarak, orientasi, dan jalur fluks.</li><li>Bedakan induktansi diri L₁ dan L₂ dari induktansi saling M; koefisien kopling k menyatakan keterkaitan fluks, dengan 0 ≤ k ≤ 1.</li><li>Konvensi titik menentukan tanda suku kopling; tanda bergantung pada arah acuan arus dan tegangan.</li><li>Tata letak, inti, dan kedekatan memengaruhi kopling. Nilai induktansi individual pada datasheet tidak menetapkan M untuk pasangan tertentu.</li><li>Sumber: relasi induktansi saling dan koefisien kopling sebagai dasar teori elektromagnetik; Vishay Dale IFDC2525DZ dan Vishay IDC-7328 sebagai contoh data induktor individual, bukan data M pasangan.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L₁ dan L₂ adalah induktansi diri, M induktansi saling, k koefisien kopling, serta i₁ dan i₂ arus acuan. Titik menandai terminal dengan polaritas induksi searah menurut konvensi titik. Untuk induktor linear pasif, M = k√(L₁L₂), dengan M dalam henry.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan v₁ = L₁ di₁/dt ± M di₂/dt dan v₂ = L₂ di₂/dt ± M di₁/dt; pilih tanda berdasarkan konvensi titik dan arah acuan. Untuk dua kumparan seri, L_total = L₁ + L₂ ± 2M. Tetapkan polaritas, tentukan sambungan seri bantu atau lawan, hitung L_total jika M diketahui, lalu ukur pasangan dalam susunan final jika M belum tersedia. Jangan menyimpulkan M hanya dari L₁ dan L₂.</p>
<h4>Contoh &amp; latihan</h4><p>Dua induktor 100 µH memiliki k = 0,25. Hitung M dan L_total untuk sambungan seri bantu serta lawan: M = 25 µH; hasil ideal berturut-turut 250 µH dan 150 µH. Jelaskan alasan hasil ukur dapat berbeda dari model.</p>
<h4>Batas Cakupan</h4><p>Bahas kopling magnetik dua induktor pasif dengan model linear ideal. Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 16D sebagai perluasan analisis jaringan dan sebelum Bab 17. Kaitkan dengan penjumlahan seri-paralel, impedansi, dan pemilihan induktor berdasarkan data komponen.</p>
<h4>Kesalahan umum</h4><p>Jangan menyamakan M dengan L₁ atau L₂, menghilangkan faktor 2 pada sambungan seri, atau memilih tanda tanpa memeriksa titik dan arah arus. Kedekatan tidak selalu berarti kopling kuat; verifikasi susunan fisik dan pengukuran.</p>
  </details>
</details>


<details>
<summary><h2>Bab 17: Strategi Derating, Keandalan Termal, dan Manajemen Panas</h2></summary>

<p><strong>Catatan:</strong> Membahas pedoman derating tegangan, arus, dan daya lintas resistor, kapasitor, dan induktor guna memperpanjang masa pakai produk.</p>

<details>
<summary><h3>A. Pedoman derating tegangan standar untuk resistor, MLCC, elektrolitik, dan tantalum</h3></summary>
<p><strong>Brief:</strong> Rancang panduan untuk memilih batas tegangan kerja berdasarkan lembar data, kondisi operasi, dan mekanisme penuaan; derating bukan satu persentase universal.</p>
<h4>Tujuan</h4><p>Membedakan tegangan nominal dan batas kerja, menghitung rasio pemakaian, serta memeriksa suhu, bias, dan transien sebelum memilih komponen.</p>
<h4>Poin bahasan</h4><ul><li>Resistor: periksa tegangan kerja maksimum dan derating daya terhadap suhu; batas tegangan tetap berlaku meski daya di bawah nominal.</li><li>MLCC: bandingkan tegangan kerja DC dengan rating; periksa bias DC, kelas dielektrik, suhu, dan perubahan kapasitansi. C0G/NP0 relatif stabil tanpa bias DC dan penuaan khas Kelas II; X7R dan X5R dapat kehilangan kapasitansi akibat bias serta memiliki rentang suhu karakteristik berbeda.</li><li>Elektrolitik: patuhi polaritas dan rating; ripple current serta ESR menambah panas. Pengeringan elektrolit membatasi umur; primer TDK menyatakan perubahan suhu 10 °C berkaitan dengan umur 2×.</li><li>Tantalum: ikuti derating produsen untuk tipe dan kondisi rangkaian; evaluasi lonjakan, arus masuk, suhu, serta mode kegagalan berdasarkan datasheet.</li><li>Sumber: IEC 60062:2016 dan IEC 60063:2015 untuk penandaan serta seri nilai; KEMET X7R SMD MLCC dan panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer. Angka batas wajib diambil dari datasheet komponen terpilih.</li></ul>
<h4>Definisi &amp; notasi</h4><p>V<sub>R</sub> adalah rating tegangan, V<sub>W</sub> tegangan kerja, dan k<sub>V</sub>=V<sub>W</sub>/V<sub>R</sub> rasio pemakaian. Rating tidak menjamin kapasitansi aktual saat bias. Kode IEC membantu mengenali nilai, bukan menggantikan rating tegangan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung k<sub>V</sub>; pastikan V<sub>W</sub> dan puncak transien tidak melampaui batas datasheet pada suhu aktual. Terapkan kurva derating produsen. Untuk resistor, cek P=VI dan V²/R terhadap batas daya serta tegangan; untuk MLCC, estimasikan kapasitansi pada bias kerja; untuk elektrolitik, periksa polaritas, ripple, dan suhu inti. Catat asumsi, toleransi, dan margin tanpa menetapkan rasio universal.</p>
<h4>Contoh &amp; latihan</h4><p>Rating 50 V dan tegangan kerja 30 V menghasilkan k<sub>V</sub>=0,60, tetapi belum membuktikan kelayakan. Periksa kurva datasheet MLCC dan evaluasi ulang untuk lonjakan, suhu, serta alternatif elektrolitik dan tantalum tanpa mengasumsikan rating identik.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34). Arus, daya, dan manajemen panas dibatasi pada pemeriksaan yang memengaruhi keputusan tegangan.</p>
<h4>Keterkaitan</h4><p>Mengikuti Bab 16 dan mendahului Bab 17B; hasil pemeriksaan tegangan menjadi masukan bagi pembahasan derating arus, daya, dan keandalan termal.</p>
<h4>Kesalahan umum</h4><p>Menganggap tegangan rating selalu aman sebagai tegangan operasi, mengabaikan puncak transien, menganggap kapasitansi MLCC tetap saat bias, atau menerapkan aturan satu jenis kapasitor pada semua seri.</p>
  </details>
<details>
<summary><h3>B. Estimasi kenaikan suhu gabungan akibat rugi I²R pada DCR dan ESR</h3></summary>
<p><strong>Brief:</strong> Rancang estimasi panas dari rugi resistif komponen pasif yang bekerja bersamaan; pisahkan perhitungan daya listrik dari perkiraan suhu dan keputusan derating.</p>
<h4>Tujuan</h4><p>Menghitung rugi tembaga induktor dan rugi ESR kapasitor dari arus RMS, lalu menilai dampaknya dengan model termal yang jelas.</p>
<h4>Poin bahasan</h4><ul><li>Gunakan arus RMS dan DCR induktor pada suhu operasi; DCR menimbulkan rugi I²R.</li><li>ESR bergantung pada frekuensi dan kondisi pengukuran; ripple current menyebabkan pemanasan resistif.</li><li>Jumlahkan rugi hanya jika sumber panas berbagi jalur termal; suhu komponen tidak otomatis sama dengan suhu ambien atau komponen lain.</li><li>Periksa batas suhu dan arus datasheet. I_sat menandai penurunan induktansi, bukan batas arus kontinu.</li><li>Sumber: Vishay Dale IDC-7328, Doc. 34008; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ, Doc. 34633.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>rms</sub>: arus efektif; R<sub>DCR</sub>: resistansi DC induktor; R<sub>ESR</sub>: resistansi seri ekuivalen kapasitor pada frekuensi tertentu; P: daya rugi; θ: resistansi termal efektif (°C/W); ΔT: kenaikan suhu terhadap acuan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P<sub>DCR</sub>=I<sub>L,rms</sub>²R<sub>DCR</sub> dan P<sub>ESR</sub>=I<sub>C,rms</sub>²R<sub>ESR</sub>. Untuk jalur termal bersama, P<sub>total</sub>=ΣP<sub>i</sub> dan ΔT=P<sub>total</sub>θ<sub>efektif</sub>. Tetapkan frekuensi, bentuk arus, suhu acuan, dan kondisi papan; gunakan ESR serta θ yang sesuai. Untuk jalur termal berbeda, modelkan tiap komponen terpisah. Validasi dengan pengukuran suhu.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328 mencantumkan DCR maksimum 9 mΩ dan I<sub>rms</sub> 8,6 A; rugi DCR estimasi ialah 8,6²×0,009=0,666 W. Datasheet menyebut I<sub>sat</sub> 20,0 A, bukan dasar menyatakan operasi kontinu 20 A aman. Latihan: tambahkan rugi ESR dari arus ripple dan data ESR komponen, lalu tentukan data termal yang diperlukan untuk memperkirakan ΔT.</p>
<h4>Batas Cakupan</h4><p>Analisis terbatas pada pemanasan resistif DCR dan ESR; tidak mencakup rugi inti, transien termal rinci, atau penetapan umur tanpa data. Tidak membahas komponen RF/gelombang mikro, regulator linier/switching Buku 39, maupun soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Setelah Bab 17A untuk kuantifikasi rugi, sebelum Bab 17C yang menerapkannya pada derating dan keputusan desain.</p>
<h4>Kesalahan umum</h4><p>Hindari memakai arus puncak sebagai RMS, mengabaikan frekuensi ESR, menjumlahkan suhu alih-alih daya, atau menganggap arus saturasi sebagai rating termal. Daya saja tidak cukup untuk menyimpulkan suhu tanpa θ dan kondisi pemasangan yang sesuai.</p>
  </details>
<details>
<summary><h3>C. Dampak tata letak berdekatan dengan IC panas terhadap umur kapasitor basah</h3></summary>
<p><strong>Brief:</strong> Panduan produksi untuk menilai pengaruh panas lokal IC pada pengeringan elektrolit dan umur kapasitor elektrolit aluminium basah; tekankan pengukuran, jarak, dan verifikasi desain, bukan angka umur universal.</p>
<h4>Tujuan</h4><p>Mengidentifikasi kopling panas IC-kapasitor, membedakan suhu udara dan suhu kerja, serta mengusulkan tata letak dan uji untuk mengurangi penuaan dini.</p>
<h4>Poin bahasan</h4><ul><li>Panas merambat melalui udara, tembaga PCB, dan radiasi; IC panas yang berdekatan dapat menaikkan suhu inti kapasitor, terutama saat ventilasi terbatas.</li><li>Elektrolit dan oksida aluminium pada kapasitor basah rentan terhadap pengeringan; jaga polaritas. ESR dan arus riak turut memanaskan kapasitor.</li><li>Jauhkan kapasitor dari sumber panas dan jalur tembaga panas bila memungkinkan. Validasi dengan termokopel atau kamera termal pada beban terburuk.</li><li>Sumber: TDK Electrolytic Capacitors Technical Primer; rujukan mekanisme elektrolit, ESR, arus riak, dan pendekatan umur Arrhenius.</li></ul>
<h4>Definisi &amp; notasi</h4><p>T<sub>c</sub>: suhu badan kapasitor terukur; T<sub>amb</sub>: suhu udara sekitar; ΔT<sub>layout</sub>: kenaikan T<sub>c</sub> akibat tata letak dibanding acuan. Umur terhitung adalah estimasi, bukan jaminan.</p>
<h4>Rumus &amp; prosedur</h4><p>Pendekatan TDK: tiap penurunan suhu 10 °C melipatgandakan umur sekitar dua kali; kenaikan 10 °C membaginya sekitar dua. Rasio umur = 2<sup>(T<sub>acuan</sub>−T<sub>c</sub>)/10</sup>. Setelah termal stabil, catat beban IC, arus riak, orientasi, aliran udara, dan titik ukur; bandingkan tata letak. Cocokkan hasil dengan batas suhu dan data umur lembar data komponen.</p>
<h4>Contoh &amp; latihan</h4><p>T<sub>c</sub> 75 °C versus 65 °C pada tata letak pembanding memperkirakan umur relatif sekitar setengah, bukan jam operasi. Latihan: uji berulang pada dua jarak kapasitor dari IC; catat suhu stabil dan perubahan relatif.</p>
<h4>Batas Cakupan</h4><p>Fokus pada kapasitor basah dan panas tata letak; tidak membahas komponen RF/gelombang mikro, regulator linier atau switching Buku 39, maupun soldering/ESD Buku 34.</p>
<h4>Keterkaitan</h4><p>Menerapkan derating termal Bab 17 pada kapasitor; letakkan setelah 17B dan sebelum 17D, sebagai penghubung batas operasi komponen dan validasi rancangan.</p>
<h4>Kesalahan umum</h4><p>Menyamakan suhu udara dengan suhu badan, memakai suhu IC sebagai pengganti pengukuran kapasitor, mengabaikan arus riak, atau menganggap aturan 10 °C sebagai umur absolut tanpa kondisi uji dan data pabrikan.</p>
  </details>
<details>
<summary><h3>D. Koefisien suhu negatif/positif dan verifikasi titik kerja −40 °C s.d. +85/105 °C</h3></summary>
<p><strong>Brief:</strong> Rancang pemeriksaan perubahan parameter akibat suhu dan panas internal untuk menilai derating serta keandalan resistor, kapasitor, dan induktor.</p>
<h4>Tujuan</h4><p>Menafsirkan perubahan parameter terhadap suhu, memeriksa titik kerja pada batas rentang, dan mencatat margin komponen.</p>
<h4>Poin bahasan</h4><ul><li>Koefisien negatif: parameter turun saat suhu naik; positif: parameter naik. Periksa perilaku dan rentang berlaku pada datasheet.</li><li>MLCC C0G/NP0 Kelas I tidak mengalami DC bias atau aging. Kelas II: X7R berubah ±15% hingga 125 °C, X5R ±15% hingga 85 °C; bias DC dapat mengurangi kapasitansi dielektrik barium titanate.</li><li>Elektrolit aluminium berpolaritas memakai oksida yang dapat pulih melalui self-healing; ESR, arus riak, pengeringan elektrolit, dan suhu memengaruhi umur. IFDC2525DZ: −40 hingga +105 °C; I_rms pada ΔT ≤40 °C, I_sat pada penurunan L0 ≤35%.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; datasheet KEMET X7R; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; datasheet Vishay IFDC2525DZ dan IDC-7328.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Koefisien suhu α ialah perubahan relatif parameter per derajat. T: suhu; R: resistansi; C: kapasitansi; L: induktansi; ESR: resistansi seri ekuivalen; I_rms: arus pemanasan; I_sat: batas saturasi menurut kriteria datasheet. NTC/PTC menyatakan arah perubahan resistansi, bukan jaminan nilai di seluruh rentang.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan linier: X(T₂) ≈ X(T₁)[1 + α(T₂−T₁)], hanya jika didukung datasheet. Uji −40 °C, suhu operasi, dan +85 °C atau +105 °C sesuai komponen; hitung toleransi, bias DC, arus riak, dan pemanasan internal. Bandingkan dengan batas tegangan, arus, daya, dan suhu datasheet. Menurut primer TDK, penurunan 10 °C menggandakan umur elektrolit; kenaikan 10 °C membaginya dua.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan X5R dan X7R pada +85 °C; bedakan perubahan suhu dari kehilangan kapasitansi akibat bias DC. Untuk IDC-7328, periksa 1,0 µH ±20%, DCR maksimum 9 mΩ, I_sat 20,0 A, dan I_rms 8,6 A; jelaskan mengapa batas arus tidak dapat dipertukarkan.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan derating Bab 17C dan menyiapkan pemilihan serta evaluasi termal Bab 17E.</p>
<h4>Kesalahan umum</h4><p>Menganggap batas suhu kerja sebagai suhu inti; mengabaikan bias DC MLCC; menyamakan I_rms dan I_sat; atau menerapkan hukum umur elektrolit pada komponen lain.</p>
  </details>
<details>
<summary><h3>E. Penyusunan tabel margin derating sebagai bagian dokumentasi desain</h3></summary>
<p><strong>Brief:</strong> Rancang tabel yang menautkan kondisi kerja, batas komponen, margin derating, sumber data, dan keputusan desain; angka batas harus berasal dari lembar data komponen yang dipilih.</p>
<h4>Tujuan</h4><p>Dokumentasikan pemeriksaan tegangan, arus, daya, suhu, dan parameter khusus. Tabel harus dapat ditinjau ulang saat komponen, tata letak, atau kondisi operasi berubah.</p>
<h4>Poin bahasan</h4><ul><li>Kolom: referensi komponen, parameter, nilai kerja terburuk, batas, suhu acuan, utilisasi, margin, sumber dan revisi.</li><li>Pisahkan batas absolut dari kondisi operasi rekomendasi; catat kondisi uji dan metode ukur.</li><li>Kapasitor: kelas dielektrik, toleransi, suhu, serta kehilangan kapasitansi akibat DC bias pada X7R/X5R. C0G/NP0 Kelas I tidak mengalami DC bias dan penuaan seperti Kelas II.</li><li>Induktor: bedakan I_rms berdasarkan kenaikan suhu dan I_sat berdasarkan penurunan induktansi. Elektrolit: catat polaritas, ESR, ripple, dan suhu.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai kerja ialah kondisi terburuk aplikasi; batas ialah rating produsen yang relevan. Utilisasi U = nilai kerja/batas × 100%; margin absolut = batas − nilai kerja. Nyatakan satuan, toleransi, suhu, frekuensi, dan arah perubahan yang diuji.</p>
<h4>Rumus &amp; prosedur</h4><p>Identifikasi tekanan komponen, ambil rating beserta syaratnya dari lembar data, lalu hitung U dan margin tiap parameter. Tetapkan batas penerimaan proyek; batas ini bukan rating universal. Periksa suhu ambien dan pembuangan panas terburuk. Untuk elektrolit, gunakan relasi umur Arrhenius TDK: turun 10 °C menggandakan umur, naik 10 °C membaginya dua. Catat suhu inti dan asumsi model.</p>
<h4>Contoh &amp; latihan</h4><p>Susun baris induktor Vishay IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I_sat 20,0 A, I_rms 8,6 A. Masukkan arus kerja dari skenario, hitung utilisasi terhadap tiap rating, lalu tentukan rating pembatas. Jangan samakan kedua arus atau mengarang kondisi termal.</p>
<h4>Batas Cakupan</h4><p>Fokus pada derating resistor, kapasitor, dan induktor; tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Meneruskan pemeriksaan termal Bab 17D dan menyiapkan dokumentasi pemilihan komponen Bab 18. Kode penandaan dan seri nilai hanya digunakan untuk memastikan identitas serta nilai nominal.</p>
<h4>Kesalahan umum</h4><p>Hindari mencatat rating tanpa suhu/kondisi uji, memakai toleransi nominal sebagai margin, mengabaikan DC bias MLCC, ESR elektrolit atau perbedaan definisi arus induktor, serta menganggap angka contoh sebagai batas universal. Verifikasi kode komponen dan revisi sumber sebelum tabel disahkan.</p>
  </details>
</details>


<details>
<summary><h2>Bab 18: Mode Kegagalan Umum, Gejala Lapangan, dan Pengujian Komponen</h2></summary>

<p><strong>Catatan:</strong> Memetakan pola kerusakan khas komponen pasif serta prosedur verifikasi dasar di meja kerja menggunakan instrumen standar.</p>

<details>
<summary><h3>A. Resistor putus terbuka (open), berubah nilai (drift), atau hangus berlebih</h3></summary>
<p><strong>Brief:</strong> Subbab ini memandu pembaca mengenali tiga gejala kerusakan resistor dan memverifikasinya dengan inspeksi serta multimeter, tanpa menyamakan gejala visual dengan diagnosis pasti.</p>
<h4>Tujuan</h4><p>Membedakan resistor putus, drift, dan kerusakan akibat panas; membaca nilai bertanda serta mencatat hasil ukur untuk menentukan penggantian berdasarkan spesifikasi rangkaian.</p>
<h4>Poin bahasan</h4><ul><li><em>Open</em> berarti jalur resistif terputus; multimeter dapat menampilkan OL atau di luar rentang. Pembacaan dalam rangkaian dipengaruhi jalur paralel dan kondisi ukur.</li><li>Drift ialah nilai terukur yang melampaui toleransi nominal. Ukur tanpa daya setelah mengisolasi satu kaki.</li><li>Penggelapan, retak, atau perubahan bentuk menunjukkan kemungkinan paparan panas, bukan bukti tunggal kegagalan. Telusuri beban dan penyebab panas sebelum mengganti.</li><li>Baca nominal melalui kode pita atau huruf, lalu bandingkan dengan hasil ukur dan toleransi. Seri nilai pilihan per dekade: E6, E12, E24, E48, E96.</li><li>Sumber: IEC 60062:2016, Marking codes for resistors and capacitors; IEC 60063:2015, Preferred number series for resistors and capacitors.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R = resistansi (ohm, Ω), P = daya (W), V = tegangan (V), I = arus (A). Kode 4R7 berarti 4,7 Ω; 47K berarti 47 kΩ. R dapat menandai nilai atau pemisah desimal sesuai format. Toleransi adalah penyimpangan yang diizinkan dari nominal.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan daya: P = VI = I²R = V²/R. Matikan sumber dan pastikan aman diukur; periksa fisik, identifikasi nominal dan toleransi, lalu ukur resistansi. Angkat satu kaki untuk menghindari pengaruh jalur lain. Catat nilai serta rentang ukur dan bandingkan dengan nominal; jika hangus atau menyimpang, periksa rangkaian. Jangan mengukur resistansi pada rangkaian bertegangan.</p>
<h4>Contoh &amp; latihan</h4><p>Resistor berkode 4R7 bernilai nominal 4,7 Ω. Jika hasil di luar toleransi, ulangi ukur setelah satu kaki diisolasi. Latihan: buat tabel kode, nominal, toleransi, hasil ukur, keadaan visual, dan keputusan; bedakan OL dari nilai resistansi terukur.</p>
<h4>Batas Cakupan</h4><p>Diagnosis awal terbatas pada inspeksi dan multimeter; penyebab kerusakan tidak ditetapkan tanpa bukti ukur. Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Sesudah Bab 17, subbab ini mengantar diagnosis komponen pasif pada Bab 18 dan mendahului Subbab B. Catatan nilai, kondisi, dan prosedur ukur berguna untuk membandingkan gejala komponen berikutnya.</p>
<h4>Kesalahan umum</h4><p>Menganggap resistor hangus pasti putus; mengukur tanpa melepas daya; menganggap pembacaan dalam rangkaian sebagai nilai komponen; atau mengganti tanpa memeriksa nominal, toleransi, dan kemungkinan beban berlebih.</p>
  </details>
<details>
<summary><h3>B. Kapasitor elektrolitik menggembung, bocor elektrolit, atau ESR melonjak</h3></summary>
<p><strong>Brief:</strong> Blueprint pemeriksaan gejala kerusakan kapasitor elektrolitik di meja kerja; ditempatkan setelah 18A dan sebelum 18C.</p>
<h4>Tujuan</h4><p>Mengenali tanda fisik dan elektris kapasitor elektrolitik menurun serta memverifikasinya melalui inspeksi dan pengukuran aman.</p>
<h4>Poin bahasan</h4><ul><li>Periksa tutup berlekuk terangkat, selongsong menggembung, residu, dan korosi. Bedakan residu elektrolit dari fluks atau kotoran; kebocoran dapat merusak papan.</li><li>Pengeringan elektrolit menaikkan ESR dan menurunkan kemampuan membawa ripple current; panas mempercepat penuaan. Periksa pula kemungkinan polaritas terbalik atau tegangan berlebih.</li><li>Bandingkan kapasitansi dan ESR dengan spesifikasi atau komponen sejenis yang diketahui baik. Jalur paralel memengaruhi pengukuran dalam rangkaian; lepaskan komponen jika hasil meragukan.</li><li>Sumber: TDK, <em>Electrolytic Capacitors Technical Primer</em> (self-healing oksida aluminium, polaritas, ESR, ripple current, pengeringan elektrolit, dan hukum umur Arrhenius).</li></ul>
<h4>Definisi &amp; notasi</h4><p>ESR (equivalent series resistance) ialah resistansi seri ekuivalen pada kondisi ukur tertentu; kapasitansi dinyatakan dalam F, sedangkan ripple current ialah komponen arus bolak-balik melalui kapasitor. ESR bergantung pada frekuensi, suhu, dan metode ukur.</p>
<h4>Rumus &amp; prosedur</h4><p>Menurut hubungan Arrhenius praktis TDK, penurunan suhu 10 °C menggandakan umur dan kenaikan 10 °C membaginya dua, sesuai kondisi penerapan. Matikan alat, lepaskan kapasitor dari sumber, dan pastikan tegangannya turun sebelum disentuh atau diukur. Periksa polaritas, fisik, dan area sekitar; ukur kapasitansi serta ESR dengan alat sesuai dan bandingkan dengan spesifikasi. Jangan jadikan satu pembacaan dalam rangkaian sebagai diagnosis.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk kapasitor bertutup menggembung, catat tanda fisik, polaritas, kapasitansi, ESR, kondisi ukur, dan pembanding. Jika ESR berbeda dari komponen sejenis tetapi kapasitansi tampak wajar, tentukan pemeriksaan lanjutan.</p>
<h4>Batas Cakupan</h4><p>Fokus pada diagnosis dasar, bukan perbaikan rangkaian atau penetapan umur pasti. Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Subbab 18A membahas pola kegagalan komponen dan 18C pengujian komponen berikutnya. Kaitkan temuan dengan suhu operasi, ripple current, polaritas, dan spesifikasi pabrikan.</p>
<h4>Kesalahan umum</h4><p>Jangan menganggap semua residu sebagai elektrolit, mengukur tanpa mengisolasi rangkaian, menyamakan kapasitansi normal dengan kondisi sehat, atau memakai ambang ESR universal. Pastikan tegangan aman sebelum menyentuh kapasitor.</p>
  </details>
<details>
<summary><h3>C. Kapasitor MLCC retak mekanis (flex cracking) akibat tekukan PCB → hubung singkat</h3></summary>
<p><strong>Brief:</strong> Rancang subbab diagnosis kerusakan MLCC akibat lenturan papan: hubungkan gejala lapangan dengan retak, lalu susun pemeriksaan meja kerja yang membedakan komponen rusak dari jalur rangkaian paralel.</p>
<h4>Tujuan</h4><p>Mengenali dugaan flex cracking, memeriksa MLCC tanpa menambah beban mekanis, dan menentukan kapan pengukuran perlu diulang setelah satu terminal diisolasi.</p>
<h4>Poin bahasan</h4><ul><li>Tekukan PCB dapat meretakkan MLCC; retak yang mencapai elektroda internal berpotensi membentuk jalur konduktif dan hubung singkat.</li><li>Rel catu rendah, arus berlebih, atau perangkat gagal menyala bukan bukti tunggal kerusakan kapasitor.</li><li>Inspeksi berbantuan pembesaran dapat menemukan retak, tetapi retak halus mungkin tak terlihat. Jangan menekuk PCB untuk memancing gejala.</li><li>Ukur resistansi tanpa daya. Nilai rendah menetap perlu ditindaklanjuti dengan mengisolasi satu terminal karena komponen paralel dapat memengaruhi hasil.</li><li>Sumber: KEMET, X7R SMD MLCC Datasheet (identifikasi konteks MLCC); prosedur pemeriksaan disusun untuk verifikasi meja kerja.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MLCC adalah kapasitor keramik berlapis dengan elektroda internal berselang-seling. Flex cracking ialah retak mekanis akibat tegangan lentur PCB; jika menghubungkan elektroda berbeda potensial, retak dapat menurunkan resistansi isolasi. C menyatakan kapasitansi, R resistansi, dan Ω satuan ohm.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus tunggal untuk memastikan retak. Matikan sumber dan pastikan kapasitor bebas tegangan, lalu inspeksi badan serta area solder. Ukur resistansi di kedua terminal dan amati apakah bacaan tetap rendah setelah transien awal. Jika jalur paralel mengaburkan hasil, lepas satu terminal sesuai prosedur kerja dan ukur kembali. Bacaan rendah menetap mengonfirmasi hubung singkat; pengukuran kapasitansi hanya pemeriksaan tambahan, bukan pengganti uji isolasi.</p>
<h4>Contoh &amp; latihan</h4><p>Pada papan yang gagal menyala dengan rel catu rendah, catat inspeksi MLCC dan hasil ukur sebelum serta sesudah isolasi terminal. Simpulkan apakah bukti mendukung kapasitor hubung singkat atau masih memungkinkan gangguan lain.</p>
<h4>Batas Cakupan</h4><p>Fokus pada MLCC dan pemeriksaan dasar; tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 18B dan sebelum Bab 18D sebagai studi diagnosis kerusakan fisik yang melengkapi pemeriksaan komponen pasif lain.</p>
<h4>Kesalahan umum</h4><p>Menganggap rel rendah selalu membuktikan MLCC rusak; mengukur rangkaian bertegangan; mengabaikan jalur paralel; atau menyatakan komponen baik hanya karena retak tidak terlihat.</p>
  </details>
<details>
<summary><h3>D. Induktor jenuh (saturasi inti) dan kerusakan isolasi email akibat panas</h3></summary>
<p><strong>Brief:</strong> Rancang subbab diagnosis meja kerja yang membedakan penurunan induktansi akibat saturasi dari kerusakan lilitan karena panas, tanpa menyamakan batas arus yang berbeda pada lembar data.</p>
<h4>Tujuan</h4><p>Mengenali gejala saturasi dan kerusakan lilitan akibat panas, menguji induktor terlepas dari rangkaian, serta mencatat hasil terhadap spesifikasi.</p>
<h4>Poin bahasan</h4><ul><li>Saturasi menurunkan induktansi saat arus meningkat; gejalanya dapat berupa arus bertambah, panas, atau gangguan fungsi.</li><li>Panas berlebih merusak email antarlilitan, menyebabkan kebocoran/hubung singkat, perubahan resistansi, atau kegagalan fungsi.</li><li>I_sat berdasarkan kriteria penurunan induktansi; I_rms berdasarkan kenaikan suhu lilitan. Keduanya tidak dapat dipertukarkan.</li><li>Sumber: lembar data Vishay Dale IFDC2525DZ (Doc. 34633, Rev. 23-May-2025) dan Vishay IDC-7328 (Doc. 34008); gunakan dokumentasi komponen yang diuji.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L: induktansi; DCR: resistansi DC lilitan; I_sat: arus pada kriteria penurunan induktansi pabrikan; I_rms: arus RMS pada batas kenaikan suhu. Email mengisolasi kawat lilitan, bukan inti.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan L terukur dengan nominal pada frekuensi dan amplitudo uji datasheet. IFDC2525DZ: 100 kHz/0,3 V untuk L ≤8,2 µH; 1 kHz/0,3 V untuk L ≥10 µH. I_sat saat L0 turun ≤35%; I_rms saat ΔT ≤40 °C. Lepaskan daya, periksa warna/bau, lalu ukur DCR dan L dengan alat sesuai. Uji arus harus terkendali dan mengikuti batas pabrikan; hentikan jika panas abnormal. Multimeter biasa tidak memastikan isolasi antarlilitan.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I_sat 20,0 A, I_rms 8,6 A. Nilai hasil ukur tanpa menganggap 20,0 A sebagai arus kontinu; tentukan pemeriksaan lanjutan jika L turun atau DCR menyimpang.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), soldering dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan sesudah Bab 18C dan sebelum Bab 18E; hubungkan gejala lapangan dengan verifikasi komponen pasif pada Bab 18.</p>
<h4>Kesalahan umum</h4><p>Menyamakan I_sat dan I_rms, membandingkan L pada kondisi uji berbeda, mengukur komponen yang masih terhubung, atau menyimpulkan email rusak hanya dari resistansi DC.</p>
  </details>
<details>
<summary><h3>E. Pemeriksaan cepat nilai R, C, L, DF/ESR, dan kontinuitas di luar rangkaian</h3></summary>
<p><strong>Brief:</strong> Rancang pemeriksaan meja kerja yang menghubungkan pembacaan kode, kondisi ukur, dan keputusan awal tanpa menganggap satu hasil ukur sebagai diagnosis final.</p>
<h4>Tujuan</h4><p>Mengisolasi komponen, memilih mode ukur, mencatat R, C, L, DF/ESR atau kontinuitas, lalu membandingkan hasil dengan spesifikasi dan batas ukur.</p>
<h4>Poin bahasan</h4><ul><li>Identifikasi kode IEC 60062: pita warna, notasi R/K/M, kode tiga digit kapasitor/resistor, empat digit resistor, dan EIA-96; cocokkan nominal dengan seri E6–E96 IEC 60063.</li><li>Ukur resistor dan kontinuitas dengan multimeter; angkat satu kaki bila rangkaian memengaruhi hasil. Kontinuitas menunjukkan jalur berhambatan rendah menurut ambang alat.</li><li>Ukur C, DF/ESR, dan L di luar rangkaian. Catat frekuensi, amplitudo, polaritas, dan suhu; bandingkan dengan lembar data.</li><li>C0G/NP0 Kelas I relatif stabil terhadap bias DC dan penuaan; X7R/X5R Kelas II dapat kehilangan kapasitansi akibat bias DC.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET X7R SMD Datasheet; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R, C, L ialah resistansi, kapasitansi, dan induktansi; DF faktor disipasi, ESR resistansi seri ekuivalen, DCR resistansi DC kumparan. Hasil dipengaruhi frekuensi dan kondisi uji.</p>
<h4>Rumus &amp; prosedur</h4><p>Matikan daya, lepaskan komponen bila perlu, dan buang muatan kapasitor dengan aman. Pilih rentang, nolkan atau kompensasikan kabel bila tersedia, ukur, lalu ulangi dengan orientasi probe berbeda. Uji induktor Vishay: 100 kHz/0,3 V untuk L ≤8,2 µH; 1 kHz/0,3 V untuk L ≥10 µH. Jangan bandingkan hasil pada kondisi berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>4R7 = 4,7 Ω; 47K = 47 kΩ. Ukur resistor, kapasitor, dan induktor bertanda; catat nominal, hasil, mode, dan selisih. Jelaskan mengapa ESR tinggi atau kontinuitas putus belum membuktikan penyebab kerusakan rangkaian.</p>
<h4>Batas Cakupan</h4><p>Pemeriksaan komponen pasif diskret di luar rangkaian; tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 18D untuk verifikasi gejala dan mendukung Bab 19 melalui pencatatan bukti ukur bagi keputusan perbaikan atau penggantian.</p>
<h4>Kesalahan umum</h4><p>Mengukur kapasitor bermuatan, mengabaikan polaritas elektrolit, menyamakan ESR dengan DCR, atau menentukan nilai hanya dari kode tanpa memeriksa toleransi, kondisi ukur, dan spesifikasi.</p>
  </details>
</details>


<details>
<summary><h2>Bab 19: Pertimbangan Pengadaan, Paket SMD, dan Substitusi BOM</h2></summary>

<p><strong>Catatan:</strong> Membimbing pembaca memilih ukuran fisik SMD yang pas, menstandarkan nilai komponen agar BOM ramping, dan mengevaluasi pengganti.</p>

<details>
<summary><h3>A. Korelasi kode ukuran SMD imperial (0402–2512) dengan metrik dan daya</h3></summary>
<p><strong>Brief:</strong> Rancang panduan pemilihan ukuran kemasan SMD yang menghubungkan kode imperial, dimensi metrik, batas daya, serta pemeriksaan pengganti berdasarkan lembar data.</p>
<h4>Tujuan</h4><p>Membaca ukuran fisik SMD, menyaring komponen menurut ruang dan beban, serta tidak menganggap kode ukuran menentukan rating daya.</p>
<h4>Poin bahasan</h4><ul><li>Pemetaan imperial ke panjang × lebar metrik: 0402 = 1,0 × 0,5 mm; 0603 = 1,6 × 0,8 mm; 0805 = 2,0 × 1,25 mm; 1206 = 3,2 × 1,6 mm; 1210 = 3,2 × 2,5 mm; 1812 = 4,5 × 3,2 mm; 2010 = 5,0 × 2,5 mm; 2512 = 6,3 × 3,2 mm.</li><li>Dimensi nominal bukan ukuran pad; pola land dan toleransi mengikuti produsen serta standar perakitan.</li><li>Periksa rating spesifik: disipasi resistor, tegangan kerja kapasitor, serta arus dan kenaikan suhu induktor. Resistor: P = I²R; MLCC X7R/X5R dapat kehilangan kapasitansi akibat bias DC; induktor: DCR, I_sat, I_rms.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data KEMET X7R dan Vishay IFDC2525DZ serta IDC-7328; TDK Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Kode imperial menyatakan panjang dan lebar dalam seperseratus inci; 0805 ≈ 0,08 × 0,05 inci. Pemetaan metrik bersifat nominal. Rating daya, tegangan, arus, dan suhu merupakan parameter tersendiri pada lembar data.</p>
<h4>Rumus &amp; prosedur</h4><p>Cocokkan ruang, kode kemasan, dan pola pad. Untuk resistor, hitung P = VI = I²R = V²/R; verifikasi derating, suhu sekitar, dan tegangan kerja. Untuk induktor, pastikan arus memenuhi batas termal I_rms dan batas saturasi I_sat; keduanya berbeda. Untuk kapasitor, periksa kapasitansi efektif pada bias tegangan dan suhu kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk mengganti resistor 1 kΩ pada ruang 0805, cocokkan dimensi, toleransi, rating daya, dan tegangan kerja berdasarkan lembar data. Jangan anggap 1206 otomatis memenuhi kebutuhan. Latihan: ubah dimensi 2512 ke milimeter dan sebutkan tiga parameter yang perlu diverifikasi.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Sesudah Bab 18 dan sebelum Bab 19B; menjadi dasar pemilihan paket, standardisasi nilai, dan evaluasi substitusi BOM pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menyamakan kode imperial dengan metrik, menentukan daya dari luas badan, memakai I_sat sebagai arus kontinu, atau mengabaikan bias DC pada MLCC. Dimensi serupa tidak menjamin karakteristik atau kecocokan pengganti.</p>
  </details>
<details>
<summary><h3>B. Konsolidasi nilai BOM (mis. standardisasi ke E24/E12 bila toleransi mengizinkan)</h3></summary>
<p><strong>Brief:</strong> Rancang penyaringan nilai berulang tanpa mengorbankan batas kerja rangkaian atau kelayakan pengganti.</p>
<h4>Tujuan</h4><p>Menyusun aturan konsolidasi nilai BOM ke seri preferensi dengan memverifikasi toleransi, kondisi operasi, dan karakteristik komponen.</p>
<h4>Poin bahasan</h4><ul>
<li>Kelompokkan nilai menurut fungsi; pilih E12/E24 hanya jika rentang toleransinya memenuhi kebutuhan. IEC 60063 juga mencakup E6, E48, dan E96 per dekade.</li>
<li>Bandingkan rentang aktual resistor. Kapasitansi kerja X7R/X5R dapat turun akibat bias DC; C0G/NP0 kelas I tidak mengalami bias DC atau penuaan seperti keramik kelas II. X7R bertoleransi ±15% hingga 125 °C dan X5R ±15% hingga 85 °C.</li>
<li>Untuk induktor, cocokkan induktansi, toleransi, DCR, I_sat, I_rms, dan kondisi uji; kode nilai sama tidak menjamin kinerja setara.</li>
<li>Sumber: IEC 60063:2015; IEC 60062:2016; KEMET, KEM_C1002_X7R_SMD.pdf; panduan dielektrik Murata/GlobX; Vishay Dale IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008; TDK Electrolytic Capacitors Technical Primer.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Seri E adalah nilai preferensi per dekade. Toleransi ±t pada nominal N menghasilkan rentang N(1−t) hingga N(1+t). IEC 60062 menetapkan 4R7 = 4,7 Ω dan 47K = 47 kΩ. Baca kode tiga digit kapasitor/resistor dan EIA-96 resistor memakai tabel, bukan tebakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat fungsi, rentang izin, toleransi, suhu, dan kondisi ukur tiap nilai. Pilih E12/E24 terdekat hanya jika memenuhi batas desain; jika tidak, pertahankan nilai asal atau gunakan seri lebih rapat. Nilai kapasitor kelas II pada bias dan suhu kerja. Bandingkan pengganti induktor dengan metode uji sesuai, lalu dokumentasikan keputusan dan revisi BOM.</p>
<h4>Contoh &amp; latihan</h4><p>Inventarisasi resistor BOM, tandai nilai berulang, uji kandidat E12 terhadap rentang tiap fungsi, dan catat nilai yang wajib tetap. IDC-7328 tercantum 1,0 µH ±20%, DCR maks. 9 mΩ, I_sat 20,0 A, dan I_rms 8,6 A. Latihan: tentukan parameter yang masih harus dicocokkan dengan rangkaian.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 19A tentang ukuran fisik SMD dan menyiapkan evaluasi substitusi BOM pada Bab 19C.</p>
<h4>Kesalahan umum</h4><p>Jangan mengganti nilai hanya karena nominal dekat atau mengabaikan toleransi, bias DC, suhu, polaritas elektrolit, ESR, dan arus ripple. Pada elektrolit, kenaikan suhu 10 °C membagi umur dua menurut pendekatan Arrhenius TDK; periksa definisi rating arus sebelum membandingkannya.</p>
  </details>
<details>
<summary><h3>C. Matriks substitusi aman (X5R→X7R, carbon film→metal film, tantalum→polimer)</h3></summary>
<p><strong>Brief:</strong> Susun matriks keputusan pengganti berbasis kondisi kerja dan bukti datasheet; kesamaan nilai nominal saja tidak cukup.</p>
<h4>Tujuan</h4><p>Menilai fungsi, batas operasi, dan kecocokan perakitan pengganti sebelum BOM diperbarui.</p>
<h4>Poin bahasan</h4><ul><li>MLCC X7R: ±15% hingga 125 °C; X5R: ±15% hingga 85 °C. Keduanya dapat kehilangan kapasitansi akibat bias DC.</li><li>X5R→X7R dipertimbangkan bila kapasitansi efektif pada tegangan kerja, ukuran, toleransi, suhu, dan tegangan terukur memenuhi rancangan. Kelas suhu lebih tinggi tidak menjamin kapasitansi terpasang sama.</li><li>Carbon film→metal film: bandingkan toleransi, koefisien suhu, daya, tegangan, derau, dimensi, dan ketersediaan; nilai resistansi saja tidak membuktikan kesetaraan.</li><li>Tantalum→polimer: cocokkan kapasitansi, polaritas, tegangan kerja, ESR, arus riak, lonjakan, umur, ukuran, dan derating menurut datasheet kedua komponen.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET X7R SMD; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Matriks mencatat komponen asal, kandidat, syarat lulus, sumber verifikasi, dan keputusan. Seri E6–E96 adalah nilai pilihan per dekade, bukan izin mengganti nilai tanpa analisis. Kode 4R7 berarti 4,7 Ω; kode kapasitor mengikuti aturan penandaan yang sesuai.</p>
<h4>Rumus &amp; prosedur</h4><p>Tiap baris BOM: tetapkan fungsi dan kondisi terburuk; bandingkan parameter; periksa derating, footprint, polaritas, dan batas proses; dokumentasikan bukti serta status. Menurut pendekatan Arrhenius TDK, umur elektrolit aluminium turun 10 °C menggandakan umur, sedangkan naik 10 °C membaginya dua; angka ini tidak otomatis berlaku pada polimer.</p>
<h4>Contoh &amp; latihan</h4><p>Ganti X5R dengan X7R hanya setelah kapasitansi efektif pada bias rangkaian dan suhu maksimum terbukti cukup. Isi matriks ketiga pasangan, tandai data datasheet yang belum tersedia, lalu putuskan “lulus”, “uji”, atau “tolak”.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan standardisasi BOM pada 19B dan menyiapkan evaluasi pengadaan pada 19D.</p>
<h4>Kesalahan umum</h4><p>Menganggap kelas suhu lebih tinggi menjamin kapasitansi efektif; mengabaikan bias DC, ESR, atau polaritas; menyetujui kandidat tanpa verifikasi datasheet dan footprint.</p>
  </details>
<details>
<summary><h3>D. Verifikasi kepatuhan bebas timbal RoHS dan ketahanan panas solder (mis. 255 °C/10 s)</h3></summary>
<p><strong>Brief:</strong> Tetapkan pemeriksaan dokumen kepatuhan dan batas proses sebagai syarat penerimaan komponen pengganti, bukan asumsi dari ukuran paket atau kode nilai.</p>
<h4>Tujuan</h4><p>Menilai bukti RoHS dan memastikan profil panas solder tidak melampaui batas pabrikan; catat hasil pada BOM.</p>
<h4>Poin bahasan</h4><ul>
<li>Verifikasi pernyataan RoHS untuk nomor komponen dan varian tepat, termasuk pabrikan, tanggal/revisi, dan cakupan produk. Label “lead-free” saja bukan bukti.</li>
<li>Bedakan suhu puncak dan durasi uji dari profil oven produksi. Datasheet Vishay IFDC2525DZ mencantumkan 255 °C selama 10 s dan dua kali reflow.</li>
<li>Bandingkan paket, batas reflow, dan kondisi pengukuran parameter. Vishay IFDC2525DZ berukuran 7,0 × 7,0 × 4,0 mm, dengan suhu operasi −40 hingga +105 °C.</li>
<li>Catat nomor komponen, bukti RoHS, dokumen/revisi, batas panas, profil proses yang disetujui, dan keputusan penerimaan/penolakan.</li>
<li>Sumber: IEC 60062:2016 dan IEC 60063:2015 untuk penandaan serta seri nilai; Vishay Dale IFDC2525DZ, Doc. 34633, Rev. 23-May-2025 untuk ketahanan panas solder. Datasheet KEMET, Murata/GlobX, TDK, dan Vishay IDC-7328 mendukung konteks pemilihan komponen, bukan bukti RoHS setiap nomor komponen.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>RoHS membatasi zat berbahaya dan kepatuhannya harus dibuktikan untuk produk terkait. Ketahanan panas solder adalah batas paparan termal dengan kondisi uji tertentu; 255 °C/10 s tidak menjamin semua profil reflow aman.</p>
<h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus konversi RoHS atau batas reflow. Cocokkan komponen BOM dengan dokumen kepatuhan; periksa metode, suhu, durasi, dan jumlah siklus uji pada datasheet, lalu bandingkan dengan profil aktual. Jika kondisi tidak sebanding atau bukti tidak tersedia, tahan substitusi dan minta klarifikasi pemasok atau produsen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk IFDC2525DZ, catat batas 255 °C/10 s dan dua kali reflow. Nilai kelayakan pengganti jika deklarasi RoHS hanya menyebut keluarga produk atau datasheet tidak menyatakan jumlah siklus; tentukan bukti tambahan sebelum BOM disetujui.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Tidak menetapkan profil oven universal atau menggantikan verifikasi dokumen pemasok.</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 19C dan sebelum Bab 19E. Gunakan hasil pemeriksaan bersama keputusan ukuran paket, standardisasi nilai, dan evaluasi substitusi BOM pada Bab 19.</p>
<h4>Kesalahan umum</h4><p>Menganggap klaim bebas timbal otomatis membuktikan RoHS; menerapkan 255 °C/10 s ke semua komponen; mengabaikan jumlah siklus; atau menerima dokumen yang tidak mengidentifikasi varian komponen.</p>
  </details>
<details>
<summary><h3>E. Pencegahan komponen palsu atau spesifikasi di bawah datasheet pada pengadaan</h3></summary>
<p><strong>Brief:</strong> Rancang alur pengadaan yang menautkan identitas komponen, bukti pemasok, pemeriksaan spesifikasi, dan keputusan substitusi. Hasil subbab berupa daftar periksa penerimaan, bukan jaminan autentikasi laboratorium.</p>
<h4>Tujuan</h4><p>Menyusun bukti ketertelusuran dan membandingkan komponen datang dengan datasheet sebelum menyetujui BOM; marking bukan bukti tunggal keaslian.</p>
<h4>Poin bahasan</h4><ul><li>Catat produsen, nomor komponen, lot, kemasan, tanggal pembelian, dokumen pemasok; simpan foto label dan marking untuk pencocokan.</li><li>Baca marking menurut IEC 60062 (R/K/M, kode digit, EIA-96), lalu cocokkan dengan tipe dan datasheet pesanan.</li><li>Bandingkan ukuran, toleransi, rentang suhu, rating, dan kondisi uji. Nilai nominal MLCC tidak menunjukkan kapasitansi kerja saat terkena bias DC.</li><li>Nilai substitusi induktor berdasarkan L, DCR, I_sat, I_rms, ukuran, dan kondisi pengukuran. Minta bukti tambahan atau tahan penerimaan jika identitas/spesifikasi tidak cocok.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; datasheet KEMET X7R SMD dan Vishay IFDC2525DZ serta IDC-7328; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Komponen tersangka ialah barang dengan identitas, asal, marking, atau hasil pemeriksaan yang belum konsisten dengan pesanan; ini bukan kesimpulan pemalsuan. BOM ialah daftar material. I_sat adalah batas arus berdasarkan penurunan induktansi menurut datasheet; I_rms terkait kenaikan suhu.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutan: cocokkan pesanan dan label; dekode marking; cocokkan nomor komponen serta revisi datasheet; verifikasi parameter kritis dengan alat dan kondisi uji sesuai; catat hasil, lalu terima, karantina, atau tolak. Contoh IDC-7328: 1,0 µH ±20%, DCR maks. 9 mΩ, I_sat 20,0 A, I_rms 8,6 A. Bandingkan tiap batas, bukan hanya induktansi; hasil ukur pada frekuensi berbeda tidak setara dengan angka datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk lot kapasitor X7R, catat kapasitansi pada kondisi uji, tegangan kerja, dan suhu. X7R bertoleransi ±15% hingga 125 °C, tetapi bias DC dapat menurunkan kapasitansi. Latihan: buat tabel lulus/tahan untuk dua lot dan catat bukti yang kurang.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching, soldering, maupun ESD. Pemeriksaan visual atau pengukuran tidak membuktikan asal barang secara mutlak.</p>
<h4>Keterkaitan</h4><p>Melanjutkan Bab 19D tentang paket SMD dan substitusi BOM; hasil seleksi menjadi dasar spesifikasi penerimaan Bab 20.</p>
<h4>Kesalahan umum</h4><p>Menganggap marking terbaca membuktikan keaslian; memakai I_sat sebagai pengganti I_rms; mengabaikan kondisi ukur induktansi; atau menyetujui substitusi hanya karena nilai nominal sama.</p>
  </details>
</details>


<details>
<summary><h2>Bab 20: Studi Kasus Pemilihan Paket Komponen Pasif pada Sistem Nyata</h2></summary>

<p><strong>Catatan:</strong> Menghubungkan seluruh teori dan derating pada tiga skenario rangkaian lengkap tanpa masuk ke perancangan PFC atau RF.</p>

<details>
<summary><h3>A. Paket R–C untuk rangkaian pembagi, bias, dan decoupling mikrokontroler 5 V</h3></summary>
<p><strong>Brief:</strong> Rancang pemilihan paket resistor dan kapasitor bagi tiga fungsi pada sistem mikrokontroler 5 V; nilai nominal harus disaring menurut toleransi, kondisi kerja, derating, dan penandaan.</p>
<h4>Tujuan</h4><p>Membandingkan nilai standar dengan kebutuhan rangkaian, menghitung pembagi dan arus, serta memeriksa kapasitansi efektif kapasitor pada tegangan DC.</p>
<h4>Poin bahasan</h4><ul><li>Pembagi tegangan: tentukan keluaran, arus beban, toleransi resistor, dan daya; beban mengubah hasil.</li><li>Bias: pilih resistor sesuai arus dan tegangan, lalu cek daya serta batas tegangan komponen.</li><li>Decoupling: dekatkan kapasitor ke pin catu; bandingkan C0G/NP0 dan X7R, serta evaluasi kurva bias DC pabrikan.</li><li>Seleksi paket: cocokkan seri E6–E96, toleransi, ukuran, rating, dan kode penandaan dengan skematik serta daftar komponen.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; lembar data KEMET X7R SMD dan panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R = resistansi (Ω), C = kapasitansi (F), V = tegangan (V), P = daya (W); seri E memberi nilai pilihan per dekade. IEC 60062 mencakup kode pita, huruf (4R7 = 4,7 Ω; 47K = 47 kΩ), dan angka. C0G/NP0 adalah keramik Kelas I; X7R Kelas II, perubahan nominal ±15% hingga 125 °C; X5R ±15% hingga 85 °C.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagi tanpa beban: Vout = Vin × R2/(R1+R2), I = Vin/(R1+R2), P_R = I²R. Contoh Vin 5 V, R1 = R2 = 10 kΩ: Vout = 2,5 V, I = 0,25 mA, daya 0,625 mW per resistor. Hitung pengaruh beban dan toleransi terburuk, pilih nilai E terdekat, cek rating, lalu verifikasi kapasitansi efektif pada tegangan dan suhu kerja.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan 10 kΩ–10 kΩ dan 9,1 kΩ–10 kΩ pada pembagi 5 V; hitung keluaran, arus, dan pengaruh beban masukan. Pilih kapasitor decoupling X7R berdasarkan kurva bias pabrikan, bukan nilai tercetak saja.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, PFC, regulator linier atau switching (Buku 39), soldering, dan ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Menerapkan teori dan derating Bab 19 sebagai skenario pertama Bab 20; lanjutkan ke Bab 20B.</p>
<h4>Kesalahan umum</h4><p>Mengabaikan beban pembagi, menyamakan nilai nominal dengan kapasitansi efektif, atau memilih rating dari tegangan nominal tanpa memeriksa toleransi, suhu, dan kurva bias.</p>
  </details>
<details>
<summary><h3>B. Pemilihan induktor daya, kapasitor bulk, dan ESR untuk filter keluaran DC/DC</h3></summary>
<p><strong>Brief:</strong> Blueprint studi pemilihan paket komponen filter keluaran DC/DC; naskah akhir menghubungkan arus riak, batas komponen, suhu, dan bukti datasheet.</p>
<h4>Tujuan</h4><p>Menyusun kriteria induktor daya dan kapasitor bulk menurut kondisi operasi serta memeriksa batas riak keluaran dan derating.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan topologi, tegangan, arus beban, frekuensi, dan batas riak dari spesifikasi sistem. Contoh berfokus pada buck tanpa menetapkan angka rancangan yang tidak tersedia.</li><li>Bandingkan induktor berdasarkan L, DCR, I<sub>rms</sub>, dan I<sub>sat</sub>. Vishay IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A; kedua batas arus berbeda.</li><li>Nilai kapasitor bulk dari kapasitansi efektif, tegangan kerja, polaritas, ESR, arus riak, suhu, dan umur. MLCC X7R/X5R dapat kehilangan kapasitansi karena bias DC; elektrolit aluminium rentan pengeringan elektrolit.</li><li>Sumber: Vishay IDC-7328, Doc. 34008; TDK Electrolytic Capacitors Technical Primer; KEMET X7R SMD Datasheet; panduan dielektrik Murata/GlobX.</li></ul>
<h4>Definisi &amp; notasi</h4><p>L adalah induktansi; DCR, resistansi DC; I<sub>rms</sub>, arus terkait batas kenaikan suhu; I<sub>sat</sub>, arus berdasarkan penurunan induktansi sesuai kriteria pabrikan. ESR adalah resistansi seri ekuivalen; ΔI<sub>L</sub> dan ΔV<sub>out</sub> ialah riak arus induktor dan tegangan keluaran.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk buck, hitung riak induktor sesuai topologi, tegangan, frekuensi, dan L. Jangan samakan arus puncak dengan I<sub>rms</sub>: periksa I<sub>puncak</sub> terhadap I<sub>sat</sub> dan arus efektif terhadap I<sub>rms</sub>. Estimasikan ΔV<sub>C</sub>≈ΔQ/C dan ΔV<sub>ESR</sub>≈ΔI<sub>L</sub>×ESR, lalu verifikasi kondisi ukur datasheet. Menurut TDK, penurunan suhu 10 °C menggandakan umur elektrolit; kenaikan 10 °C membaginya dua.</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan IDC-7328 sebagai kandidat, bukan rekomendasi otomatis. Hitung arus puncak dan efektif dari spesifikasi kasus; tolak kandidat jika salah satu batas terlampaui. Bandingkan kapasitor bulk dengan ESR berbeda dan jelaskan dampaknya pada riak.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), perancangan PFC, pengulangan regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan kerangka pemilihan paket Bab 20A dan menyiapkan perbandingan skenario di Bab 20C.</p>
<h4>Kesalahan umum</h4><p>Menyamakan I<sub>sat</sub> dan I<sub>rms</sub>, memakai kapasitansi nominal tanpa menilai bias DC, mengabaikan ESR atau suhu, serta membandingkan data uji induktansi dengan kondisi ukur berbeda.</p>
  </details>
<details>
<summary><h3>C. Pemilihan resistor sense arus, snubber RC, dan proteksi inrush NTC</h3></summary>
<p><strong>Brief:</strong> Blueprint membandingkan tiga keputusan pemilihan komponen pasif dalam sistem nyata, dengan alur dari kebutuhan rangkaian menuju pemeriksaan batas listrik, termal, toleransi, dan bukti uji.</p>
<h4>Tujuan</h4><p>Menyusun studi kasus terukur pemilihan resistor sense arus, snubber RC, dan NTC pembatas arus masuk. Tinjau trade-off akurasi, rugi daya, transien, suhu, dan restart; nilai komponen bukan resep universal.</p>
<h4>Poin bahasan</h4><ul><li>Tetapkan rentang arus dan batas jatuh tegangan; bandingkan toleransi, disipasi, derating termal, resistansi jalur, dan sambungan Kelvin.</li><li>Untuk snubber, kaitkan lonjakan dan dering pada osiloskop dengan pilihan kapasitor serta resistor; periksa tegangan, energi pulsa, rugi berulang, suhu, dan bentuk gelombang.</li><li>Untuk NTC, bandingkan pembatasan arus awal, rugi operasi, dan restart saat termistor panas; validasi masukan serta beban terburuk.</li><li>Sumber: IEC 60062:2016 dan IEC 60063:2015; KEMET X7R SMD Datasheet dan panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer. Gunakan lembar data komponen terpilih untuk batas kerja dan derating.</li></ul>
<h4>Definisi &amp; notasi</h4><p>R_s ialah resistor sense, I arus, V_s tegangan sense, dan P disipasi. Snubber RC meredam transien; NTC ialah termistor berkoefisien suhu negatif. Bedakan nilai nominal, toleransi, tegangan kerja, suhu sekitar, dan suhu komponen. Kode 4R7 berarti 4,7 Ω; seri E6–E96 menyediakan nilai pilihan per dekade, bukan jaminan kinerja rangkaian.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari spesifikasi dan kondisi batas, hitung V_s=I·R_s serta P_s=I²·R_s. Pastikan V_s memiliki margin, daya dan suhu memenuhi lembar data, lalu uji toleransi serta transien. Untuk snubber, ukur dering sebelum dan sesudah perubahan RC, hitung daya resistor dari bentuk gelombang aktual, dan periksa rating pulsa kapasitor. Untuk NTC, ukur arus awal, suhu tunak, dan arus restart; jangan hanya menilai resistansi dingin.</p>
<h4>Contoh &amp; latihan</h4><p>Buat tabel keputusan untuk satu catu daya: arus maksimum, V_s yang diizinkan, puncak transien, suhu sekitar, dan jeda restart. Bandingkan dua kandidat tiap fungsi dengan hitungan disipasi, data lembar spesifikasi, hasil ukur, serta alasan menerima atau menolak.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), perancangan PFC, pengulangan regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34). Fokus pada seleksi, derating, dan verifikasi tiga komponen dalam rangkaian nyata.</p>
<h4>Keterkaitan</h4><p>Menerapkan teori dan derating Bab 20A–B sebagai landasan paket komponen; hasil perbandingan menjadi masukan Bab 20D untuk menilai konsistensi pemilihan paket pada skenario berikutnya.</p>
<h4>Kesalahan umum</h4><p>Jangan memilih R_s hanya dari arus nominal, menganggap kapasitor X7R mempertahankan kapasitansi nominal pada tegangan DC, atau mengabaikan tegangan dan energi pulsa snubber. NTC panas tidak membatasi arus restart seperti saat dingin; cantumkan asumsi, kondisi ukur, dan batas datasheet.</p>
  </details>
<details>
<summary><h3>D. Evaluasi total biaya BOM, footprint papan, dan margin suhu tiap kasus</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membandingkan tiga kasus Bab 20A–C berdasarkan biaya BOM, luas tapak, dan margin suhu; harga murah tidak otomatis terbaik.</p>
<h4>Poin bahasan</h4><ul><li>Hitung biaya dari harga satuan dan kuantitas; catat sumber, tanggal, mata uang, dan biaya yang dikecualikan.</li><li>Bandingkan footprint dari gambar rekomendasi pabrikan, termasuk jarak bebas yang diwajibkan; bukan hanya ukuran badan.</li><li>Cocokkan suhu kerja dan kondisi ukur dengan batas komponen. Pada IFDC2525DZ, I_rms terkait kenaikan suhu ≤40 °C dan I_sat dengan penurunan L0 ≤35%.</li><li>Gunakan kode IEC 60062 dan seri nilai IEC 60063; periksa toleransi serta derating pada datasheet.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; datasheet KEMET X7R SMD dan Vishay IFDC2525DZ serta IDC-7328; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer.</li></ul>
<h4>Definisi &amp; notasi</h4><p>BOM memuat komponen, kuantitas, dan biaya; A_FP ialah luas tapak papan, bukan volume. Margin suhu ΔT = T_batas − T_kerja; ΔT positif belum menjamin kelayakan jika batas operasi atau derating dilanggar. Bias DC dapat menurunkan nilai efektif kapasitor X7R/X5R.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung C_BOM = Σ(q_i × p_i) dan A_FP = ΣA_i; laporkan asumsi serta biaya yang belum termasuk. Tiap kasus diperiksa terhadap nilai, toleransi, arus, tegangan, dan suhu kerja. X7R berubah ±15% hingga 125 °C; X5R ±15% hingga 85 °C. Angka tersebut tidak mencakup kehilangan akibat bias DC. Untuk elektrolit periksa polaritas, ESR, arus riak, dan umur. Aturan Arrhenius TDK: penurunan 10 °C menggandakan umur; kenaikan 10 °C membaginya dua.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk tiga kasus 20A–C, tabelkan komponen, C_BOM, A_FP, suhu terukur/estimasi, ΔT, dan risiko. Bandingkan IDC-7328 ((spesifikasi IDC-7328; rujuk Bab 13)) dengan kandidat hanya jika kebutuhan rangkaian dan kondisi ukur cocok. Satu rating arus tidak cukup untuk menyimpulkan aman.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), perancangan PFC, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Gunakan analisis dan derating 20A–C; serahkan tabel perbandingan serta alasan pemilihan kepada sintesis Bab 20E.</p>
<h4>Kesalahan umum</h4><p>Membandingkan harga tanpa kuantitas, memakai ukuran badan sebagai luas tapak, mengabaikan kondisi uji rating, dan menyamakan batas suhu dengan margin operasi.</p>
  </details>
<details>
<summary><h3>E. Audit akhir kecocokan datasheet terhadap arus puncak dan tegangan kerja</h3></summary>
<p><strong>Brief:</strong> Blueprint audit komponen pasif untuk tiga skenario rangkaian Bab 20; naskah kelak menautkan kondisi operasi, batas datasheet, dan derating tanpa merancang PFC atau RF.</p>
<h4>Tujuan</h4><p>Memastikan arus puncak dan efektif, tegangan kerja, suhu, serta perubahan nilai komponen tetap dalam batas produsen.</p>
<h4>Poin bahasan</h4><ul><li>Catat gelombang, arus puncak/RMS, tegangan puncak, suhu, dan transien tiap skenario; cocokkan dengan rating dan kondisi uji datasheet.</li><li>Pada induktor, bedakan I<sub>sat</sub>—L0 turun hingga 35% pada keluarga IFDC2525DZ—dari I<sub>rms</sub> yang ditetapkan oleh kenaikan suhu maksimum 40 °C.</li><li>Audit kapasitor: polaritas, tegangan, ripple current, ESR, suhu, DC bias, penuaan; resistor: disipasi, tegangan, pulsa, suhu.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET X7R SMD MLCC Datasheet; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ Datasheet, Doc. 34633; Vishay IDC-7328 Datasheet, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>pk</sub>: arus puncak; I<sub>rms</sub>: arus efektif; I<sub>sat</sub>: batas saturasi menurut kriteria datasheet; V<sub>work</sub>: tegangan operasi tertinggi yang relevan; L0: induktansi awal pada kondisi ukur produsen.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat tabel kondisi terburuk per komponen. Bandingkan I<sub>pk</sub> dengan I<sub>sat</sub>, I<sub>rms</sub> dengan rating termal, serta V<sub>work</sub> dan transien dengan rating tegangan. Verifikasi metode ukur, frekuensi, suhu, toleransi, dan kurva derating; hitung margin terhadap batas datasheet, bukan nilai nominal. Periksa pengaruh bias DC dan suhu pada kapasitansi. Untuk elektrolit, penurunan suhu 10 °C menggandakan umur menurut hukum Arrhenius TDK.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A. Nilai keduanya secara terpisah terhadap data skenario dan tandai informasi tegangan atau suhu yang belum tersedia; jangan mengasumsikannya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro (rumpun Antena, RF, dan Gelombang Radio), perancangan PFC, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Melanjutkan pemilihan paket tiga skenario pada Bab 20D dan menutup audit sebelum Bab 21; hasilnya berupa kecocokan, margin, dan data yang perlu dikonfirmasi.</p>
<h4>Kesalahan umum</h4><p>Membandingkan arus puncak hanya dengan I<sub>rms</sub>, mengabaikan kriteria penurunan induktansi, menerima tegangan nominal kapasitor tanpa memeriksa transien, atau memakai kapasitansi tanpa menilai bias DC dan toleransi.</p>
  </details>
</details>


<details>
<summary><h2>Bab 21: Panduan Cepat, Tabel Referensi, dan Daftar Periksa Komponen Pasif</h2></summary>

<p><strong>Catatan:</strong> Menyediakan kerangka lembar acuan kerja yang siap dipakai perancang saat meninjau skematik, memilih part, dan memverifikasi prototipe.</p>

<details>
<summary><h3>A. Tabel ringkas kode warna IEC 60062, SMD 3/4-digit, dan huruf toleransi</h3></summary>
<p><strong>Brief:</strong> Rancang lembar acuan untuk membaca penandaan komponen pasif saat meninjau skematik, memilih part, dan memeriksa prototipe. Sajikan tabel yang dapat dipindai cepat, disertai aturan baca, satuan, serta catatan verifikasi.</p>
<h4>Tujuan</h4><p>Mengubah gelang warna, kode tercetak, dan huruf menjadi nilai nominal serta toleransi untuk dibandingkan dengan skematik dan datasheet.</p>
<h4>Poin bahasan</h4><ul><li>Tabel resistor 4, 5, dan 6 pita: digit signifikan, pengali, toleransi, serta koefisien suhu bila pita keenam berlaku; pink = pengali 10⁻³.</li><li>Huruf R/K/M sebagai pemisah desimal dan penanda skala: 4R7 = 4,7 Ω; 47K = 47 kΩ.</li><li>Bedakan kode 3-digit kapasitor/resistor, 4-digit resistor, dan EIA-96 (dua digit indeks E96 diikuti huruf pengali).</li><li>Catat besaran, satuan, toleransi, dan verifikasi; jangan samakan format kapasitor dan resistor.</li><li>Sumber: IEC 60062:2016, Ed. 6.0; IEC 60063:2015; datasheet dan panduan pabrikan terkait untuk contoh pemeriksaan komponen.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Nilai nominal memakai satuan SI: Ω (ohm), kΩ (kilo-ohm), pF/nF/µF (kapasitansi). Kode 3-digit: dua digit signifikan dan digit ketiga sebagai pangkat sepuluh pengali; kode 4-digit: tiga digit signifikan lalu satu digit pengali. Huruf toleransi menyatakan simpangan relatif terhadap nominal, bukan nilai komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung kode angka sebagai nilai signifikan × 10^pengali, lalu pastikan satuan dan jenis komponen. Baca gelang berurutan: digit–pengali–toleransi; pada 5/6 pita, kenali digit signifikan tambahan sebelum pengali. Untuk EIA-96, cocokkan dua digit dengan tabel E96 dan terapkan huruf pengali IEC 60062. Cocokkan dengan seri E6, E12, E24, E48, atau E96 per dekade menurut IEC 60063; verifikasi marking ambigu lewat datasheet.</p>
<h4>Contoh &amp; latihan</h4><p>Tafsirkan 4R7 dan 47K; hitung kode 3-digit 4-7-2 serta kode resistor 4-digit 100-1; telusuri satu kode EIA-96. Catat hasil, satuan, toleransi terbaca, dan sumber verifikasi.</p>
<h4>Batas Cakupan</h4><p>Terbatas pada acuan penandaan dan pembacaan nilai; tidak membahas komponen RF/gelombang mikro, regulator linier/switching (Buku 39), atau soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Letakkan setelah Bab 20 dan sebelum Bab 21B; hubungkan hasil pembacaan dengan pemilihan komponen dan pemeriksaan prototipe pada lembar acuan Bab 21.</p>
<h4>Kesalahan umum</h4><p>Hindari membaca pita dari arah keliru, menganggap huruf selalu toleransi, atau memakai rumus resistor untuk kode kapasitor tanpa memeriksa format. Nilai aktual tidak cukup disimpulkan dari nominal: periksa toleransi dan datasheet.</p>
  </details>
<details>
<summary><h3>B. Matriks perbandingan cepat teknologi resistor, kapasitor, dan induktor</h3></summary>
<p><strong>Brief:</strong> Rancang lembar acuan untuk membandingkan teknologi komponen pasif dan mencatat keputusan tinjauan skematik, pemilihan part, serta verifikasi prototipe.</p>
<h4>Tujuan</h4><p>Menyaring resistor, kapasitor, dan induktor menurut nilai, toleransi, kondisi kerja, serta batas datasheet. Matriks membantu tinjauan skematik, bukan menggantikan pemeriksaan spesifikasi.</p>
<h4>Poin bahasan</h4><ul>
<li>Resistor: kode warna 4/5/6-pita (pengali pink 10⁻³), R/K/M (4R7 = 4,7 Ω; 47K = 47 kΩ), kode 3-digit, 4-digit, EIA-96; seri E6, E12, E24, E48, E96 per dekade.</li>
<li>Kapasitor: bedakan C0G/NP0 Kelas I dari X7R dan X5R Kelas II; catat perubahan kapasitansi akibat bias DC pada keramik berbasis barium titanate.</li>
<li>Elektrolit aluminium: polaritas, ESR, arus riak, pengeringan elektrolit. Induktor: L, DCR, I<sub>rms</sub> (kenaikan suhu), I<sub>sat</sub> (penurunan induktansi).</li>
<li>Sumber: IEC 60062:2016 dan IEC 60063:2015; datasheet KEMET X7R dan panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay Dale IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>Catat nilai nominal, toleransi, seri E, dan syarat ukur datasheet. C0G/NP0: Kelas I tanpa bias DC dan aging; X7R: ±15% hingga 125 °C; X5R: ±15% hingga 85 °C. Tandai polaritas elektrolit dan kondisi pengujian arus induktor.</p>
<h4>Rumus &amp; prosedur</h4><p>Buat kolom teknologi, nilai, toleransi, tegangan/arus, suhu, parasitik, kode, dan sumber. Nilai resistor berkode digit = angka signifikan × 10<sup>digit pengali</sup>; cocokkan dengan seri E. Verifikasi ukur L: IFDC2525DZ memakai 100 kHz/0,3 V hingga 8,2 µH dan 1 kHz/0,3 V mulai 10 µH. Umur elektrolit: turun 10 °C menggandakan umur; naik 10 °C membaginya dua.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk 1,0 µH ±20%, bandingkan Vishay IDC-7328: DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A. Kedua batas arus memakai kriteria berbeda; jangan memilih hanya berdasarkan induktansi.</p>
<h4>Batas Cakupan</h4><p>Matriks mencakup pemilihan komponen pasif untuk rangkaian elektronika praktis, bukan komponen RF/gelombang mikro, regulator linier atau switching, soldering, maupun ESD.</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 21A dan sebelum Bab 21C; hubungkan isian matriks dengan pemeriksaan skematik dan daftar verifikasi prototipe pada Bab 21.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan toleransi keramik dengan kestabilan kapasitansi saat bias DC atau I<sub>rms</sub> dengan I<sub>sat</sub>. Cantumkan satuan, suhu, frekuensi, tegangan uji, dan revisi sumber agar perbandingan dapat diaudit.</p>
  </details>
<details>
<summary><h3>C. Ringkasan aturan derating tegangan, arus, daya, dan suhu lingkungan</h3></summary>
<p><strong>Brief:</strong> Kerangka acuan untuk menilai batas operasi komponen pasif berdasarkan kondisi rangkaian dan lembar data; bukan tabel batas universal.</p>
<h4>Tujuan</h4><p>Membandingkan tegangan, arus, daya, dan suhu terburuk dengan rating komponen; mencatat margin dan asumsi untuk verifikasi prototipe.</p>
<h4>Poin bahasan</h4><ul><li>Resistor: hitung disipasi dan koreksi rating daya terhadap suhu lingkungan.</li><li>Kapasitor: cocokkan tegangan kerja dan polaritas elektrolitik; bias DC dapat menurunkan kapasitansi MLCC X7R dan X5R.</li><li>Induktor: I<sub>rms</sub> ditentukan kenaikan suhu, sedangkan I<sub>sat</sub> ditentukan penurunan induktansi; keduanya tidak saling menggantikan.</li><li>Gunakan kurva derating dan batas suhu datasheet. Umur elektrolitik dipengaruhi suhu, ESR, ripple current, dan pengeringan elektrolit.</li><li>Sumber: IEC 60062:2016; KEMET C1002 X7R; panduan dielektrik Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay IFDC2525DZ, Doc. 34633; Vishay IDC-7328, Doc. 34008.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Rating ialah batas produsen pada kondisi uji tertentu; derating membatasi pemakaian sesuai kondisi aktual. T<sub>a</sub>: suhu lingkungan; I<sub>rms</sub>: arus efektif; I<sub>sat</sub>: batas induktansi menurut kriteria datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan kondisi terburuk, termasuk lonjakan, ripple, toleransi, dan T<sub>a</sub>. Resistor: P = I²R atau P = V²/R; bandingkan dengan rating terkoreksi suhu. Kapasitor: bandingkan tegangan puncak aktual dengan rating, lalu periksa bias DC dan suhu. Induktor: verifikasi I<sub>rms</sub> dan I<sub>sat</sub> terhadap kriteria datasheet masing-masing. Catat margin, kondisi uji, dan kebutuhan pengukuran; jangan gunakan rasio derating universal.</p>
<h4>Contoh &amp; latihan</h4><p>Induktor Vishay IDC-7328: bandingkan arus rangkaian dengan I<sub>sat</sub> 20,0 A dan I<sub>rms</sub> 8,6 A sesuai kriteria masing-masing. Latihan: hitung disipasi resistor dari arus prototipe dan periksa rating pada T<sub>a</sub> terukur.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), maupun soldering/ESD (Buku 34). Rujuk angka rating ke datasheet part terpilih.</p>
<h4>Keterkaitan</h4><p>Gunakan bersama Bab 21B untuk identifikasi komponen dan Bab 21D untuk daftar periksa verifikasi prototipe.</p>
<h4>Kesalahan umum</h4><p>Jangan samakan I<sub>rms</sub> dengan I<sub>sat</sub>, abaikan penurunan kapasitansi MLCC akibat bias, atau gunakan rating daya tanpa koreksi suhu. TDK menyatakan penurunan suhu 10 °C menggandakan umur elektrolitik, sedangkan kenaikan 10 °C membaginya dua; aturan ini bukan pengganti batas suhu datasheet.</p>
  </details>
<details>
<summary><h3>D. Daftar periksa tinjauan skematik khusus komponen pasif (ERC + review manual)</h3></summary>
<p><strong>Brief:</strong> Rancang lembar acuan untuk meninjau skematik, mengunci pilihan komponen, lalu memeriksa prototipe; pisahkan pemeriksaan otomatis ERC dari verifikasi manual dan catat hasil, bukti, serta tindakan.</p>
<h4>Tujuan</h4><p>Pastikan nilai, simbol, footprint, rating, polaritas, dan kondisi kerja resistor, kapasitor, serta induktor sesuai fungsi rangkaian dan datasheet.</p>
<h4>Poin bahasan</h4><ul>
<li>ERC: temukan pin pasif tanpa koneksi, net mengambang, nilai kosong, nama duplikat, dan ketidakcocokan simbol–footprint; ERC tidak membuktikan kecukupan rating.</li>
<li>Manual: cocokkan nilai dan toleransi dengan E6–E96; pastikan kode jelas (4R7 = 4,7 Ω; 47K = 47 kΩ). IEC 60062 mencakup pita warna, kode tiga digit, resistor empat digit, dan EIA-96.</li>
<li>Verifikasi dielektrik, bias DC, suhu, polaritas, ESR, arus riak, DCR, arus saturasi, dan batas termal terhadap kondisi kerja serta datasheet.</li>
<li>Sumber: IEC 60062:2016; IEC 60063:2015; datasheet KEMET X7R, panduan Murata/GlobX, primer teknis TDK, datasheet Vishay IFDC2525DZ dan IDC-7328.</li>
</ul>
<h4>Definisi &amp; notasi</h4><p>ERC ialah pemeriksaan aturan kelistrikan CAD; review manual menilai spesifikasi dan konteks. C0G/NP0 (Kelas I) tidak mengalami DC bias dan aging; X7R dan X5R (Kelas II) bertoleransi ±15% hingga 125 °C dan 85 °C. Kapasitor barium titanate dapat kehilangan kapasitansi akibat bias DC. I<sub>rms</sub> adalah batas kenaikan suhu; I<sub>sat</sub> ialah batas penurunan induktansi menurut datasheet.</p>
<h4>Rumus &amp; prosedur</h4><p>Jalankan ERC dan telaah peringatan; cocokkan kode nilai serta footprint, lalu verifikasi tegangan, daya, suhu, toleransi, arus, ESR/DCR, dan derating terhadap datasheet. Pada elektrolit aluminium, periksa polaritas dan riak; pengeringan elektrolit membatasi umur. Aturan Arrhenius TDK: turun 10 °C menggandakan umur; naik 10 °C membaginya dua. Catat keputusan dan revisi.</p>
<h4>Contoh &amp; latihan</h4><p>Bandingkan induktor 1,0 µH ±20%, DCR maks. 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A dengan kebutuhan prototipe; kedua batas arus tidak setara. Latihan: tandai parameter yang perlu dikonfirmasi sebelum penggantian part.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup komponen RF/gelombang mikro, regulator linier atau switching (Buku 39), serta soldering/ESD (Buku 34).</p>
<h4>Keterkaitan</h4><p>Tempatkan setelah Bab 21C dan sebelum Bab 21E; tautkan checklist ke tabel referensi dan daftar part Bab 21.</p>
<h4>Kesalahan umum</h4><p>Menganggap ERC menguji rating; mengabaikan bias DC MLCC atau polaritas; memilih induktor hanya dari µH; membandingkan arus tanpa memeriksa definisi uji datasheet.</p>
  </details>
<details>
<summary><h3>E. Transisi batas cakupan menuju perancangan catu daya (Buku 39) dan RF</h3></summary>
<p><strong>Brief:</strong> Subbab ini menutup lembar acuan dengan penanda keputusan: data komponen pasif membantu meninjau skematik dan prototipe, tetapi belum menggantikan perancangan catu daya atau RF.</p>
<h4>Tujuan</h4><p>Menentukan data yang dicatat, batas pemilihan komponen, serta pertanyaan teknis untuk Buku 39 atau rumpun RF.</p>
<h4>Poin bahasan</h4><ul><li>IEC 60062: 4R7 = 4,7 Ω; 47K = 47 kΩ. Kenali kode pita, tiga/empat digit resistor, dan EIA-96.</li><li>Seri E6–E96 menurut IEC 60063 menjadi acuan nilai per dekade; cocokkan toleransi dan kebutuhan rangkaian, bukan nilai nominal saja.</li><li>C0G/NP0 Kelas I tidak terpengaruh DC bias dan aging; X7R ±15% sampai 125 °C, X5R ±15% sampai 85 °C. Kelas II berbasis barium titanate dapat kehilangan kapasitansi akibat bias DC.</li><li>Elektrolit: periksa polaritas, ESR, arus riak, dan umur; perubahan suhu 10 °C menggandakan atau membagi dua perkiraan umur. Induktor: bedakan I<sub>rms</sub> dan I<sub>sat</sub>.</li><li>Sumber: IEC 60062:2016; IEC 60063:2015; KEMET C1002 X7R; panduan Murata/GlobX; TDK Electrolytic Capacitors Technical Primer; Vishay IFDC2525DZ dan IDC-7328.</li></ul>
<h4>Definisi &amp; notasi</h4><p>I<sub>rms</sub> terkait batas kenaikan suhu; I<sub>sat</sub> terkait penurunan induktansi. Pada Vishay IFDC2525DZ, kriteria I<sub>sat</sub> ialah L<sub>0</sub> turun 35%; kondisi ukur induktansi bergantung nilai komponen. DCR ialah resistansi arus searah.</p>
<h4>Rumus &amp; prosedur</h4><p>Tinjau berurutan: dekode penandaan → cocokkan seri dan toleransi → verifikasi tegangan, suhu, polaritas, ESR/arus riak atau DCR/I<sub>rms</sub>/I<sub>sat</sub> pada datasheet → ukur prototipe dengan kondisi tercatat. Jangan samakan batas arus berkriteria berbeda.</p>
<h4>Contoh &amp; latihan</h4><p>IDC-7328: 1,0 µH ±20%, DCR maksimum 9 mΩ, I<sub>sat</sub> 20,0 A, I<sub>rms</sub> 8,6 A. Latihan: tandai parameter untuk verifikasi prototipe dan pertanyaan bagi perancang catu daya.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas komponen RF/gelombang mikro, regulator linier atau switching, soldering, dan ESD. Nilai induktor contoh bukan rekomendasi desain.</p>
<h4>Keterkaitan</h4><p>Sesudah Bab 21D, kebutuhan catu daya diarahkan ke Buku 39; RF ditandai sebagai rumpun terpisah sebelum penutup referensi.</p>
<h4>Kesalahan umum</h4><p>Menganggap kapasitansi MLCC tetap terhadap bias DC, menyamakan I<sub>rms</sub> dengan I<sub>sat</sub>, atau memakai kode penandaan tanpa memeriksa datasheet dan kondisi ukur.</p>
  </details>
</details>


<h2>Daftar Pustaka dan Sumber Primer</h2>
<ul>
  <li>International Electrotechnical Commission (2016). <em>IEC 60062:2016 — Marking codes for resistors and capacitors (Ed. 6.0)</em>.</li>
  <li>International Electrotechnical Commission (2015). <em>IEC 60063:2015 — Preferred number series for resistors and capacitors</em>.</li>
  <li>KEMET Electronics. <em>Surface Mount Multilayer Ceramic Chip Capacitors (X7R Dielectric, KEM_C1002_X7R_SMD)</em>. https://content.kemet.com/datasheets/KEM_C1002_X7R_SMD.pdf</li>
  <li>TDK Corporation. <em>Electrolytic Capacitors (Part 7, Vol. 2) — Technical Primer</em>. https://www.tdk.com/en/tech-mag/electronics_primer/10</li>
  <li>Vishay Dale (2025). <em>IFDC2525DZ Ferrite Power Inductor, Shielded Drum Core (Doc. 34633, Rev. 23-May-2025)</em>. https://www.vishay.com/docs/34633/ifdc2525dz.pdf</li>
  <li>Vishay Dale. <em>IDC-7328 High Current, Surface Mount Inductors (Doc. 34008)</em>. https://www.vishay.com/docs/34008/idc7328.pdf</li>
  <li>IEC 60384-14 (2023). <em>Fixed capacitors for use in electronic equipment — Part 14: Fixed capacitors for electromagnetic interference suppression (X/Y safety classes)</em>. International Electrotechnical Commission.</li>
  <li>KEMET Corporation. <em>T491 Industrial Grade Solid Tantalum Chip Capacitors (Datasheet T2005_T491)</em>. https://content.kemet.com/datasheets/KEM_T2005_T491.pdf</li>
  <li>Murata Manufacturing Co. <em>BLM18PG Chip Ferrite Bead Series — Datasheet &amp; Impedance Curves</em>. https://www.murata.com/</li>
  <li>TDK Corporation. <em>NTC Thermistors for Temperature Sensing — General Technical Information</em>. https://www.tdk-electronics.tdk.com/</li>
</ul>
