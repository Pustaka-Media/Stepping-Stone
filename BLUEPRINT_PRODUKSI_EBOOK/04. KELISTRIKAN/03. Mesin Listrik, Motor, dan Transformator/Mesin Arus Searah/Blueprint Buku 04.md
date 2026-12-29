<h1>Blueprint Buku 04 — Komutator dan Permukaan Kontak: Aplikasi dan Pemeliharaan</h1>

<p><strong>Bidang:</strong> 04. KELISTRIKAN<br>
<strong>Cabang:</strong> 03. Mesin Listrik, Motor, dan Transformator<br>
<strong>Rumpun:</strong> Mesin Arus Searah<br>
<strong>Identitas Buku:</strong> Buku 04 (No. 97 Master Tracker)<br>
<strong>Judul Buku:</strong> Komutator dan Permukaan Kontak: Aplikasi dan Pemeliharaan<br>
<strong>Cakupan Utama:</strong> Komutator copper segments; brush carbon; sparking; brush pressure; pemeliharaan periodik (sanding, undercutting); troubleshooting.<br>
<strong>Batas Cakupan Lintas Buku:</strong> Buku ini membahas anatomi komutator-sikat, material tembaga dan mika, klasifikasi sikat karbon IEC 60276, patina, rugi kontak, tekanan sikat, geometri pemegang sikat, penyetelan posisi netral, klasifikasi dan diagnosis sparking, pola keausan, pembersihan/sanding/seating, pembubutan, undercutting, chamfering, pengujian diagnostik, pengaruh lingkungan, K3, jadwal PM/PdM, dan studi kasus pemulihan. <strong>TIDAK</strong> membahas bearing dan pelumasan bantalan (dibahas di Bidang 02 TEKNIK MESIN, rumpun Elemen Mesin).</p>

<details>
<summary><h2>Daftar Sumber Acuan Utama ([S1]–[S6])</h2></summary>
<ul>
<li><strong>[S1]</strong> WAI US. <em>DC Motor Undercutting Guide (1104-01)</em>. Tersedia di: https://www.scribd.com/document/861621940/1104-01-WAI-US-DC-Motor-Undercutting</li>
<li><strong>[S2]</strong> Morgan Performance Carbon. <em>Proper Maintenance and Upkeep in DC Motor Units</em>. Tersedia di: https://www.morganperformancecarbon.com/media/3v3ctfvd/proper_maintenance_and_upkeep_in_dc_motor_units.pdf</li>
<li><strong>[S3]</strong> Globe Scott / Mersen / IEC 60276. <em>DC Motor Carbon Brush Function, Sparking, and Replacement</em>. Tersedia di: https://www.globescott.net/blog/dc-motor-carbon-brush-function-sparking-replacement/</li>
<li><strong>[S4]</strong> Industrial Monitor Direct. <em>DC Motor Commutator Sparking Diagnosis and Repair Guide</em>. Tersedia di: https://industrialmonitordirect.com/blogs/knowledgebase/dc-motor-commutator-sparking-diagnosis-and-repair-guide</li>
<li><strong>[S5]</strong> CarbonSmay. <em>Tips for Preventive Maintenance</em>. Tersedia di: https://www.carbonsmay.cz/eng/tips-for-preventive-maintenance/ (pendamping: Commutator Brochure, https://www.scribd.com/document/265871166/Commutator-Brochure).</li>
<li><strong>[S6]</strong> IEEE Std 113-1985. <em>IEEE Guide: Test Procedures for Direct-Current Machines</em>. Tersedia di: https://www.scribd.com/document/799752277/IEEE-std-113-1985</li>
</ul>
</details>

<h2>Daftar Bab Buku 04</h2>


<details>
<summary><h2>Bab 1: Anatomi dan Fungsi Sistem Komutator-Sikat pada Mesin DC</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas fungsi komutasi mekanis, anatomi perakitan komutator, konsep kontak geser sikat-tembaga, batas kecepatan serta tegangan antar-segmen, dan batas cakupan terhadap bearing.</p>
  <details>
  <summary><h3>A. Peran ganda komutator sebagai penyearah mekanis dan kolektor arus</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana komutator mengubah arus bolak-balik pada kumparan jangkar menjadi arus searah pada terminal luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan prinsip kerja komutasi mekanis selama satu putaran penuh segmen tembaga melewati sikat karbon.</p>
  <h4>Poin bahasan</h4><p>Mekanisme pembalikan arah arus dalam kumparan jangkar saat melintasi sumbu netral [S1]; sinkronisasi antara kecepatan putar segmen dan polaritas sikat [S3]; perbedaan fungsi komutator mesin DC dibanding slip ring mesin AC [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>T_c = periode komutasi (s); N_seg = jumlah segmen komutator; v_p = kecepatan keliling komutator (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_p = (pi × D_c × n) / 60; frekuensi lintasan segmen di bawah sikat f_seg = (N_seg × n) / 60.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator berdiameter D_c = 200 mm (0,20 m) dengan 72 segmen berputar pada n = 1.500 rpm. Kecepatan kelilingnya v_p = (3,1416 × 0,20 × 1.500)/60 = 15,7 m/s dan setiap detik sikat melintasi 72 × 25 = 1.800 segmen. Latihan: hitung kecepatan keliling dan frekuensi lintasan segmen untuk komutator 150 mm, 60 segmen pada 1.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain elektromagnetik belitan jangkar (lap/wave) yang sudah diuraikan pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Membuka Buku 04 sebagai kelanjutan operasional dari Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan komutator bersegmen dengan cincin selip (slip ring) yang permukaannya menerus tanpa celah mika.</p>
  </details>
  <details>
  <summary><h3>B. Susunan komponen utama: riser, segmen, mika, V-ring, dan klem pengunci</h3></summary>
  <p><strong>Catatan:</strong> Mengenali anatomi mekanis perakitan komutator industri tipe arch-bound maupun glass-banded.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi fungsi tiap komponen struktural komutator agar perakitan tetap silindris saat berputar cepat.</p>
  <h4>Poin bahasan</h4><p>Fungsi segmen tembaga (commutator bars), isolasi mika antar-segmen, konektor riser ke belitan jangkar, serta cincin isolasi V-ring dan baut pengunci [S5]; risiko segmen menonjol (high bar) akibat pengencangan klem tidak merata [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Riser = sirip penyambung segmen ke ujung koil jangkar; V-ring = cincin isolasi kerucut penahan segmen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan visual dan kekencangan dilakukan terhadap batas runout mekanis radial maksimum (TIR) setelah pemanasan (seasoning).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komutator 300 mm yang disusun dari 96 segmen tembaga, perbedaan tebal isolasi mika sebesar 0,05 mm per celah akan terakumulasi menjadi selisih keliling 4,8 mm yang membuat sudut busur segmen melenceng terhadap sikat. Latihan: sebutkan 3 fungsi utama bagian riser komutator.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada anatomi untuk tujuan pemeliharaan; tidak membahas teknik produksi pabrikasi logam cetak.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk memahami prosedur pembubutan dan pengikatan pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut V-ring saat komutator dingin tanpa memverifikasi ulang setelah siklus termal.</p>
  </details>
  <details>
  <summary><h3>C. Antarmuka kontak geser antara segmen tembaga dan sikat karbon</h3></summary>
  <p><strong>Catatan:</strong> Memahami fenomena fisik yang terjadi pada titik kontak mikroskopis antara tembaga berputar dan karbon diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep luas kontak nyata (a-spots) dibandingkan luas kontak semu muka sikat.</p>
  <h4>Poin bahasan</h4><p>Teori kontak listrik geser (sliding electrical contact) dan jembatan konduksi mikroskopis [S3]; peran kelembapan udara dan film oksida dalam mencegah pengelasan mikro (micro-welding) dan keausan abrasif [S2]; distribusi arus antar-sikat paralel [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>A_nom = luas muka nominal sikat (cm²); A_eff = luas kontak nyata (mm²); J_b = rapat arus sikat (A/cm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>J_b = I_a / (jumlah jalur sikat satu polaritas × A_nom).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC dengan arus jangkar I_a = 120 A memiliki 4 sikat positif paralel; tiap sikat berukuran 25 mm × 32 mm (A_nom = 8,0 cm²). Rapat arus nominal J_b = 120 / (4 × 8,0) = 3,75 A/cm² (berada di batas bawah operasi aman untuk mempertahankan patina, sedangkan rentang beban nominal sikat elektrografit umumnya 5–12 A/cm²). Latihan: hitung J_b jika salah satu dari 4 sikat macet di dudukannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail struktur kristal atomik grafit.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi Bab 4 (patina) dan Bab 5 (rugi kontak).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh luas penampang sikat bersentuhan rata 100% dengan tembaga setiap saat.</p>
  </details>
  <details>
  <summary><h3>D. Batas kecepatan permukaan dan tegangan antar-segmen komutator</h3></summary>
  <p><strong>Catatan:</strong> Meninjau batas desain mekanis dan dielektrik pada pengoperasian komutator motor DC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tegangan rata-rata antar-segmen komutator untuk mengevaluasi risiko flashover.</p>
  <h4>Poin bahasan</h4><p>Tegangan maksimum antar-segmen (bar-to-bar voltage) tipikal agar aman dari busur api [S1]; batas kecepatan keliling maksimum sikat karbon umum (biasanya 25–35 m/s tergantung grade) [S3]; pengaruh debu karbon pada celah antar-segmen [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_bar = tegangan rata-rata antar-segmen (V); V_t = tegangan terminal (V); P = jumlah kutub; N_seg = jumlah segmen total.</p>
  <h4>Rumus &amp; prosedur</h4><p>V_bar = (V_t × P) / N_seg.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 4-kutub, 440 V memiliki 120 segmen komutator. Tegangan rata-rata antar-segmen adalah V_bar = (440 × 4) / 120 = 14,7 V (di bawah ambang batas desain umum 15–18 V/segmen). Pada mesin ber-pelemahan fluks lebar, puncak tegangan lokal dapat mencapai 2× nilai rata-rata. Latihan: hitung V_bar untuk motor 2-kutub, 240 V dengan 48 segmen.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan berupa nilai rata-rata; distorsi fluks ekstrem dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi parameter desain Bab 1.A sebelum masuk ke pembahasan material Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan komutator melebihi kecepatan keliling maksimum grade sikat sehingga timbul pantulan mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan buku: pembedaan terhadap perawatan bantalan (bearing)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara pemeliharaan sistem kontak listrik komutator-sikat dan elemen transmisi mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan gejala getaran akibat komutator lonjong (out-of-round) dari gejala kerusakan mekanis bearing.</p>
  <h4>Poin bahasan</h4><p>Penegasan ruang lingkup buku pada segmen tembaga, isolasi mika, sikat karbon, pemegang sikat, dan pembersihan jalur kontak [S5]; keterkaitan tidak langsung di mana getaran luar memicu brush bouncing [S2]; pengalihan topik bearing ke Bidang 02 Teknik Mesin [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR = total indicator reading (mm); RMS velocity = kecepatan getaran (mm/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran dial indicator memisahkan runout permukaan tembaga komutator terhadap sumbu poros itu sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC mengalami percikan grade 3 disertai getaran rangka 6,5 mm/s. Uji dial indicator pada komutator menunjukkan TIR hanya 0,015 mm (sangat bulat), sehingga penyebab getaran kemungkinan bukan dari eksentrisitas komutator melainkan elemen mekanis luar seperti ketidakseimbangan kopling atau bantalan (ditangani tim mekanik). Latihan: sebutkan 3 komponen yang termasuk cakupan buku ini dan 2 yang di luar cakupan.</p>
  <h4>Batas Cakupan</h4><p>TIDAK membahas pelumasan gemuk, pelepasan bearing, atau perhitungan umur L10 bantalan.</p>
  <h4>Keterkaitan</h4><p>Menjaga fokus disiplin Bab 1 hingga Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Langsung membubut komutator padahal akar masalah percikan berasal dari kelonggaran dudukan poros luar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Material Segmen Tembaga Komutator dan Isolasi Mika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas paduan tembaga komutator, sifat mika isolasi, konstruksi pengikat arch-bound/glass-band, kekasaran permukaan Ra, serta keandalan sambungan riser.</p>
  <details>
  <summary><h3>A. Paduan tembaga komutator: ETP copper vs silver-bearing copper</h3></summary>
  <p><strong>Catatan:</strong> Mengenal jenis tembaga yang digunakan pada segmen komutator industri dan sifat ketahanan lunaknya (softening).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis paduan tembaga segmen yang sesuai dengan suhu operasi dan beban termal motor DC.</p>
  <h4>Poin bahasan</h4><p>Perbandingan tembaga murni ETP (electrolytic tough pitch) dan paduan tembaga-perak (Ag-Cu, biasanya 0,08%–0,12% Ag) [S5]; ketahanan tembaga-perak terhadap pelunakan (annealing) saat suhu kerja tinggi [S2]; konduktivitas listrik dan termal segmen [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>ETP = electrolytic tough pitch copper; IACS = International Annealed Copper Standard (%); T_soft = suhu pelunakan (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ag-Cu mempertahankan sekitar 99% konduktivitas IACS sembari menaikkan suhu pelunakan dari sekitar 200 °C (ETP) menuju lebih dari 300 °C.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC traksi beban berat mengalami lonjakan suhu permukaan komutator hingga 180 °C–220 °C saat pengereman darurat. Segmen berbahan tembaga ETP berisiko melunak dan tergores cepat, sedangkan paduan Ag-Cu (0,10% perak) mempertahankan kekerasan mekanis tanpa mengorbankan konduktivitas. Latihan: sebutkan 2 alasan tembaga-perak unggul untuk motor berbeban kejut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metalurgi pengecoran ingot tembaga secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti anatomi segmen Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Memperbaiki permukaan komutator dengan suhu pemanasan las/brazing berlebih tanpa menyadari efek pelunakan tembaga.</p>
  </details>
  <details>
  <summary><h3>B. Properti isolasi mika antar-segmen: mica segment vs amber mica</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan jenis mika yang dipakai sebagai penyekat tipis antar-segmen tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sifat kekerasan mika keras (muscovite) dan mika lunak (phlogopite/amber) terhadap laju keausan tembaga.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mika muscovite (keras, putih) yang wajib di-undercut dengan mika phlogopite (amber, lebih lunak) [S1]; sifat dielektrik tinggi dan tahan suhu di atas 500 °C [S5]; alasan desain modern lebih menyukai mika keras di-undercut [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>U_d = kedalaman pemotongan mika (mm); W_m = ketebalan lembaran mika (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebagai pedoman praktik, kedalaman undercut umumnya U_d ≈ 1,0 hingga 1,5 kali ketebalan mika W_m (sekitar 0,8–1,6 mm pada motor industri umum).</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor DC memiliki lembaran isolasi mika muscovite setebal W_m = 0,8 mm. Kedalaman undercut ideal berada pada rentang 0,8 mm hingga 1,2 mm (lazimnya 1,0 mm) agar tidak menimbulkan high mica sekaligus tidak terlalu dalam menampung debu karbon. Latihan: jelaskan risiko jika mika dipotong terlalu dangkal atau terlalu dalam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat fungsional perawatan; prosedur pemotongan rinci dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk Bab 11 (high mica) dan Bab 14 (undercutting).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mika keras rata dengan permukaan tembaga (flush mica) padahal motor menggunakan sikat non-abrasif.</p>
  </details>
  <details>
  <summary><h3>C. Desain alur V-ring, mika mikanit, dan pengikat arch-bound vs glass-band</h3></summary>
  <p><strong>Catatan:</strong> Memahami sistem penahan mekanis yang menjaga ratusan segmen tetap rapat terhadap gaya sentrifugal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jenis konstruksi pengikat komutator saat melakukan inspeksi visual dan pemanasan ulang.</p>
  <h4>Poin bahasan</h4><p>Konstruksi arch-bound (gaya lengkung melingkar antar segmen yang dijepit V-ring baja) vs glass-banded (pita serat kaca resin) [S5]; isolasi mika cetakan (molded micanite) di bawah segmen [S2]; pemeriksaan tanda retak atau bergesernya V-ring [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_c = gaya sentrifugal per segmen (N); m_s = massa segmen (kg); r = jari-jari pusat massa (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_c = m_s × r × omega^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu segmen tembaga bermassa m_s = 0,08 kg pada radius r = 0,12 m berputar 3.000 rpm (314,2 rad/s). Gaya sentrifugal yang dialami satu segmen saja mencapai F_c = 0,08 × 0,12 × (314,2)^2 = 948 N (setara beban tarik hampir 97 kg per segmen!). Latihan: hitung gaya sentrifugal jika kecepatan naik 20% menjadi 3.600 rpm.</p>
  <h4>Batas Cakupan</h4><p>Pengujian kecepatan lebih (overspeed test) struktur mekanis di luar cakupan perawatan rutin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan pentingnya pemeriksaan kekencangan mekanis Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan retak halus pada pita isolasi glass-band yang berisiko memicu pelepasan segmen saat berputar cepat.</p>
  </details>
  <details>
  <summary><h3>D. Kekerasan, kekasaran permukaan (Ra), dan pengaruhnya pada patina</h3></summary>
  <p><strong>Catatan:</strong> Menentukan spesifikasi kehalusan akhir permukaan tembaga setelah pembubutan atau penggerindaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai rentang kekasaran permukaan optimal agar sikat karbon membentuk film oksida tipis tanpa cepat aus.</p>
  <h4>Poin bahasan</h4><p>Rentang kekasaran permukaan target setelah finishing (umumnya Ra 0,4–1,2 mikrometer atau 16–48 mikroinci) [S2]; mengapa permukaan terlalu kasar mengikis sikat dan terlalu mengilap menghambat pembentukan patina [S5]; arah putaran finishing searah putaran operasi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Ra = roughness average (mikrometer); Rz = tinggi puncak-lembah rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas penerimaan tipikal finishing komutator: Ra antara 0,4–1,0 µm dengan tekstur melingkar seragam tanpa alur spiral ulir bubut.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pembubutan, permukaan komutator diperiksa menggunakan profilometer dan terbaca Ra = 3,2 µm karena laju makan pisau (feed rate) terlalu besar. Permukaan sekasar ini akan berperan seperti kikir yang menghabiskan sikat karbon dalam hitungan hari; perlu finishing batu poles halus hingga Ra turun ke kisaran 0,8 µm. Latihan: sebutkan dampak buruk jika permukaan dipoles licin seperti cermin (Ra di bawah 0,1 µm).</p>
  <h4>Batas Cakupan</h4><p>Detail penyetelan mesin bubut dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas material Bab 2 dengan pembentukan patina di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batu gerinda kasar atau kikir logam tanpa tahap penghalusan akhir.</p>
  </details>
  <details>
  <summary><h3>E. Sambungan riser ke belitan jangkar: penyolderan vs TIG welding</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keandalan sambungan listrik antara ujung koil jangkar dan leher riser komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala sambungan riser yang mulai retak atau terbuka (high resistance joint) pada pengamatan visual.</p>
  <h4>Poin bahasan</h4><p>Jenis penyambungan solder timah-timbal/perak (motor lama/kecil) vs las TIG/brazing (motor daya besar dan suhu tinggi) [S5]; gejala khas berupa segmen gosong berpasangan (burnt bar marks) di sekitar segmen bersambungan buruk [S4]; pemeriksaan drop-of-potential antar segmen [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>R_joint = tahanan sambungan riser-koil (mikroohm); P_joint = rugi panas lokal (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_joint = I_c^2 × R_joint.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koil jangkar yang membawa arus I_c = 80 A, sambungan riser normal memiliki tahanan 20 mikroohm (rugi 0,13 W). Jika terjadi retak solder sehingga R_joint naik menjadi 2.000 mikroohm (2 miliohm), daya panas lokal melonjak menjadi 12,8 W dan melelehkan solder di sekitarnya saat beban penuh. Latihan: sebutkan tanda visual paling khas pada komutator akibat satu riser terbuka.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengelasan ulang belitan jangkar berada pada lingkup bengkel rewind mesin listrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2; menjadi dasar diagnosis segmen terbakar di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan segmen gosong lokal semata-mata akibat sikat buruk tanpa memeriksa integritas riser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Tipe dan Karakteristik Sikat Karbon (IEC 60276)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas klasifikasi standar grade sikat karbon, parameter fisik kekerasan dan resistivitas, desain pigtail, geometri split brush, serta larangan mencampur grade.</p>
  <details>
  <summary><h3>A. Klasifikasi grade sikat karbon menurut IEC 60276 dan NEMA</h3></summary>
  <p><strong>Catatan:</strong> Mengenal lima keluarga besar sikat karbon industri beserta sifat listrik dan mekanis utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan aplikasi motor DC ke dalam keluarga sikat yang tepat berdasarkan tegangan, arus, dan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi standar IEC 60276: Electrographitic (EG), Hard Carbon (C), Carbon-Graphite (CG), Natural Graphite (G), dan Metal-Graphite (MG) [S3]; rentang tegangan dan rapat arus tiap kelompok [S2]; contoh grade industri populer sebagai referensi umum [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>EG = elektrografit; MG = logam-grafit (tembaga/perak); rho = resistivitas spesifik (mikroohm·m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: tegangan tinggi dan daya besar memakai EG; tegangan rendah arus sangat besar (12–48 V) memakai MG karena resistivitas sangat rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor traksi forklift 24 VDC menarik arus puncak 180 A. Penggunaan sikat elektrografit ber-jatuh tegangan 2,0 V membuang 360 W (8,3% daya hilang!). Memilih sikat metal-graphite (tembaga-grafit) ber-jatuh tegangan 0,5 V memangkas rugi kontak menjadi hanya 90 W. Latihan: pilih keluarga sikat yang paling cocok untuk motor DC 440 V, 150 kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak merekomendasikan merek komersial tunggal; fokus pada sifat fisik standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemilihan sikat untuk analisis jatuh tegangan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sikat metal-graphite pada motor 24 V dengan sikat elektrografit hanya karena ukuran fisiknya sama.</p>
  </details>
  <details>
  <summary><h3>B. Sifat fisik kunci: kekerasan Shore, resistivitas, dan kemampuan poles</h3></summary>
  <p><strong>Catatan:</strong> Memahami parameter lembar data (datasheet) sikat karbon yang menentukan kinerja komutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan trade-off antara kekerasan sikat, sifat abrasif (cleaning action), dan laju keausan tembaga.</p>
  <h4>Poin bahasan</h4><p>Pengukuran kekerasan sikat menggunakan skala Shore scleroscope [S3]; hubungan resistivitas kontak dengan kemampuan memadamkan arus hubung singkat di bawah muka sikat [S2]; perbedaan sikat polishing ringan vs abrasif sedang untuk lingkungan berminyak [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>H_S = kekerasan Shore; V_drop = jatuh tegangan dua sikat seri (V); mu = koefisien gesek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Koefisien gesek tipikal sikat grafit pada patina sehat berada pada rentang mu = 0,12–0,22.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC di ruang pompa uap mengalami pembentukan patina terlalu tebal dan hitam berminyak. Mengganti dari sikat elektrografit lunak non-abrasif ke sikat dengan aksi poles ringan (slight abrasive action) menjaga film oksida tetap tipis tanpa menggores tembaga. Latihan: jelaskan mengapa sikat terlalu lunak bisa menyebabkan smearing pada komutator.</p>
  <h4>Batas Cakupan</h4><p>Uji laboratorium kekerasan sikat menggunakan mesin uji pabrikan berada di luar cakupan lapangan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.A dalam evaluasi kualitas sikat.</p>
  <h4>Kesalahan umum</h4><p>Mencampur sikat dengan grade atau merek berbeda pada satu lengan pemegang sikat yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Desain pigtail (shunt), terminal, dan isolasi selongsong</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kelengkapan mekanis dan listrik pada bagian atas sikat karbon yang mengalirkan arus ke pemegang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali risiko pemanasan lokal atau keausan akibat kabel pigtail yang terlalu kencang, rapuh, atau tersangkut.</p>
  <h4>Poin bahasan</h4><p>Konstruksi sambungan pigtail (tamped, molded, riveted) pada badan karbon [S2]; batas kerapatan arus kabel tembaga anyaman (braided copper shunt) [S3]; pentingnya panjang pigtail bebas agar sikat dapat bergerak turun lancar mengikuti keausan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_pigtail = kapasitas arus kabel pigtail (A); L_free = panjang bebas kabel lentur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rapat arus aman kabel anyaman tembaga telanjang biasanya sekitar 8–12 A/mm² pada operasi kontinu berventilasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat berukuran 20×32 mm dialiri arus 60 A. Jika pigtail tunggal berpenampang 4 mm² terpasang, kerapatan arus menjadi 15 A/mm² yang menyebabkan pigtail memerah dan melepas sambungan tamped. Penggunaan dua pigtail 4 mm² (total 8 mm²) menurunkan rapat arus menjadi 7,5 A/mm² yang aman. Latihan: sebutkan 2 gejala saat pigtail putus sebagian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode pencetakan pabrikan sambungan tamped.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan pemeriksaan pemegang sikat di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel pigtail yang terlalu pendek sehingga menahan sikat sebelum mencapai garis batas aus (wear line).</p>
  </details>
  <details>
  <summary><h3>D. Bentuk muka, bevel, dan sikat terbelah (split brush / tandem)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan peran geometri tepi sikat dan konstruksi sikat terbelah dalam menjaga stabilitas kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sikat terbelah dua (split brush) meredam getaran dan meningkatkan umur komutasi.</p>
  <h4>Poin bahasan</h4><p>Fungsi sudut bevel (kemiringan atas/bawah) pada trailing/leading edge [S2]; keuntungan split brush (dua pelat karbon tipis di satu kotak dudukan) dalam meredam pantulan akibat high bar atau getaran poros [S3]; penggunaan bantalan karet peredam atas (top pad) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_b = sudut kemiringan dudukan sikat (reaction/trailing/radial); L_arc = busur kontak sikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sikat terbelah memungkinkan salah satu segmen tetap menempel pada tembaga saat segmen lainnya melompati gangguan permukaan mikro.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC kecepatan tinggi 3.000 rpm mengalami percikan intermiten saat beralih ke sikat blok tunggal padat. Mengganti ke tipe split brush dengan top pad elastomer memangkas amplitudo pantulan mekanis sehingga kedua tepi tetap menempel mulus dan menurunkan grade percikan dari 3 ke 1. Latihan: sebutkan 2 keunggulan split brush dibandingkan solid brush pada motor bergetar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas modifikasi rumah dudukan sikat permanen dari pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain sikat dengan pencegahan sparkling di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang sikat miring (reaction holder) dengan orientasi sudut terbalik terhadap arah putaran komutator.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria larangan mencampur grade sikat dalam satu mesin</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ketidakseimbangan pembagian arus (current hogging) saat sikat berbeda grade dipasang bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung efek pembagian arus tidak merata antara sikat ber-resistansi rendah dan sikat ber-resistansi tinggi.</p>
  <h4>Poin bahasan</h4><p>Ketidakseimbangan pembagian arus saat dua grade sikat berbeda dipasang paralel [S2]; risiko sikat ber-resistivitas rendah mengalami kelebihan beban dan membara [S3]; prinsip pergantian serentak satu set penuh saat mengubah spesifikasi sikat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_1, I_2 = arus pada dua sikat paralel berbeda grade (A); R_1, R_2 = tahanan kontak total (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>I_1 / I_2 = R_2 / R_1 (pembagian arus berbanding terbalik dengan resistansi jalur kontak).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua sikat paralel memikul arus total 80 A. Jika teknisi memasang satu sikat EG (tahanan total 0,04 ohm) berdampingan dengan satu sikat MG (tahanan 0,01 ohm), maka sikat MG akan menarik 80 × (0,04/0,05) = 64 A (80% beban!) dan cepat terbakar, sementara sikat EG hanya menarik 16 A. Latihan: kapan saat yang tepat untuk mengganti spesifikasi grade sikat?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip perawatan lapangan; pengujian kesesuaian grade jangka panjang dilakukan oleh vendor sikat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3; mengantar ke pembentukan patina pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengganti hanya 2 sikat yang patah dengan merek seadanya saat stok grade asli habis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pembentukan dan Perawatan Film Oksida (Patina) Komutator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas komposisi patina Cu2O, pembacaan warna visual, ambang kelembapan udara dan dusting, batas rapat arus, prosedur run-in pasca-bubut, serta kontaminasi kimia.</p>
  <details>
  <summary><h3>A. Komposisi kimiawi patina: cuprous oxide (Cu₂O), grafit, dan uap air</h3></summary>
  <p><strong>Catatan:</strong> Memahami struktur lapisan film cokelat mengilap (patina) setebal nanometer pada permukaan komutator sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi pelumas padat film oksida tembaga dan peranan molekul air sebagai syarat keberadaannya.</p>
  <h4>Poin bahasan</h4><p>Komposisi patina ideal: lapisan tipis tembaga(I) oksida Cu₂O, partikel grafit mikro, dan film air teradsorpsi [S2]; fungsi ganda patina menurunkan koefisien gesek sekaligus mengatur resistansi kontak agar komutasi lembut [S3]; ketebalan tipikal hanya puluhan hingga ratusan nanometer [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Cu₂O = tembaga(I) oksida (pelindung cokelat); CuO = tembaga(II) oksida (hitam, getas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesetimbangan kimia permukaan dijaga oleh suhu operasi 60–90 °C dan kelembapan lingkungan memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor DC yang bekerja stabil di ruangan berventilasi bersih menunjukkan warna cokelat tembaga rata (chocolate bronze) dengan gesekan rendah. Sebaliknya, pada kondisi terlalu panas dan kotor, lapisan Cu₂O menebal berubah menjadi CuO hitam yang meningkatkan resistansi dan memicu busur api lokal. Latihan: sebutkan 3 unsur pembentuk patina sehat.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektroskopi permukaan mikroskop elektron berada di luar lingkup pemeliharaan praktis.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti interaksi permukaan Bab 1.C dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan cokelat mengilap pada komutator adalah kotoran gosong yang wajib diamplas sampai tembaga telanjang.</p>
  </details>
  <details>
  <summary><h3>B. Panduan visual membaca warna dan tekstur permukaan komutator</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembacaan indikator kesehatan motor dari inspeksi warna permukaan tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pola warna patina normal versus tanda bahaya beban ringan, kontaminasi kimia, atau over-heating.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi visual warna standar: cokelat muda/sedang seragam (normal), tembaga cerah telanjang (beban terlalu ringan atau udara terlalu kering), cokelat tua/hitam merata (uap minyak/suhu tinggi), belang-belang/zebra (threading/getaran) [S2]; protokol pencatatan foto berkala [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Patina rating = skala penilaian visual 1–10 (dari mengilap raw copper sampai gosong hitam berkerak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasi warna wajib dilakukan dengan pencahayaan seragam setelah motor dihentikan secara aman (LOTO).</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi rutin motor DC 75 kW menemukan jejak garis mengilap selebar sikat seperti tembaga baru (raw copper) disertai debu halus di rumah sikat. Pemeriksaan arus menunjukkan motor hanya dibebani rata-rata 18% dari nominal, sehingga rapat arus terlalu rendah untuk membentuk patina. Latihan: sebutkan kemungkinan penyebab bila permukaan berubah menjadi biru-ungu kehitaman.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis pola kerusakan fisik berat seperti alur dalam atau bar terbakar dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemantauan visual preventif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menilai warna komutator hanya dengan lampu senter kuning redup sambil motor berputar.</p>
  </details>
  <details>
  <summary><h3>C. Ambang kelembapan udara dan fenomena dusting pada udara kering</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bahaya rendahnya kelembapan absolut udara yang memicu keausan cepat sikat (dusting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelembapan absolut (g/m³) untuk memverifikasi apakah udara pendingin memenuhi batas minimum sikat karbon.</p>
  <h4>Poin bahasan</h4><p>Kebutuhan kelembapan absolut minimum sekitar 2,0–3,0 g/m³ (di beberapa pedoman 1,5–2 g/ft³) untuk melumasi kontak grafit [S2]; fenomena dusting hebat (sikat habis dalam hitungan hari atau jam) pada ruang ber-AC ekstrem, gurun, atau ketinggian tinggi [S3]; solusi sikat khusus berkadar film-forming/aditif [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>AH = kelembapan absolut (g uap air / m³ udara); RH = kelembapan relatif (%); T = suhu udara (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang rawan dusting: AH di bawah 2,0 g/m³ (misalnya udara bersuhu 20 °C dengan RH di bawah 12%).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC di dalam ruang server berpendingin kering memiliki suhu 18 °C dan RH 10%. Kandungan air jenuh pada 18 °C adalah 15,4 g/m³, sehingga kelembapan absolut AH = 15,4 × 0,10 = 1,54 g/m³ (di bawah batas aman 2,0 g/m³!). Tanpa sikat aditif khusus atau humidifier, sikat akan mengalami dusting parah. Latihan: hitung AH bila suhu ruang 25 °C dan RH 40% (densitas jenuh 23,0 g/m³).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sistem pengatur kelembapan gedung HVAC secara rinci.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pengaruh lingkungan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap udara yang semakin kering selalu semakin baik untuk semua bagian motor DC.</p>
  </details>
  <details>
  <summary><h3>D. Batas rapat arus minimum dan maksimum agar patina tetap stabil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rentang arus optimal yang dibutuhkan agar film oksida terbentuk tanpa terbakar atau terkikis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rapat arus aktual sikat untuk memutuskan perlunya melepas sebagian sikat pada operasi beban ringan berkepanjangan.</p>
  <h4>Poin bahasan</h4><p>Rentang rapat arus ideal sikat elektrografit (umumnya 5–12 A/cm², batas bawah sekitar 3–4 A/cm² untuk mempertahankan patina) [S2]; dampak underloading (patina tipis lalu tergores) vs overloading (suhu melonjak dan patina pecah) [S3]; praktik sementara mengangkat sebagian sikat (de-brushing) secara simetris [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>J_b = I_a / A_total_positif (A/cm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan de-brushing sementara: hanya diperbolehkan dengan melepas pasangan positif dan negatif secara seimbang untuk menaikkan J_b kembali ke atas 4 A/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 200 A memiliki 4 sikat positif paralel (masing-masing 10 cm², total 40 cm²). Saat pabrik beroperasi lambat selama 6 bulan, arus motor rata-rata hanya 80 A (J_b = 2,0 A/cm² — terlalu rendah sehingga patina hilang dan komutator berderit). Dengan melepas 2 sikat secara simetris per kutub (menyisakan 2 sikat positif berluas total 20 cm²), rapat arus J_b kembali naik ke 4,0 A/cm². Latihan: sebutkan risiko jika hanya melepas sikat di kutub positif saja.</p>
  <h4>Batas Cakupan</h4><p>Tindakan mengangkat sikat hanya solusi operasional sementara dan harus dikembalikan sebelum beban penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 1.C dengan pengelolaan beban aktual di pabrik.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan motor DC berukuran terlalu besar (oversized) berjalan pada arus 10% terus-menerus selama bertahun-tahun.</p>
  </details>
  <details>
  <summary><h3>E. Proses pembentukan awal patina (run-in / commissioning) pasca-bubut</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur bertahap menjalankan motor setelah pembubutan komutator dan pemasangan sikat baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan jadwal pembebanan awal agar patina terbentuk seragam sebelum motor menerima beban penuh.</p>
  <h4>Poin bahasan</h4><p>Tahap seating mekanis sikat baru diikuti operasi beban ringan (20%–30%) selama beberapa jam, kemudian dinaikkan bertahap ke 50% dan 100% [S2]; pemantauan ketat suhu dan percikan selama fase run-in 24–72 jam pertama [S5]; larangan langsung menghantam beban puncak sesaat setelah pengamplasan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>t_runin = durasi operasi bertahap (jam); I_step = tahap arus beban (% nominal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan tipikal commissioning: 2–4 jam tanpa beban/ringan (inspeksi suara & duduk sikat) → 4–8 jam beban 30%–50% → beban penuh bertahap.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah komutator motor 45 kW selesai dibubut dan 12 sikat baru di-seating, teknisi menjalankannya selama 2 jam pada beban 25% (arus 30 A) lalu memeriksa pola gesek seluruh muka sikat sudah mengilap lebih dari 80%. Setelah itu beban dinaikkan ke 60% selama 4 jam hingga warna cokelat muda seragam mulai tampak. Latihan: jelaskan mengapa pemberian beban 100% langsung pasca-bubut sering merusak tepi sikat baru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji isolasi awal yang dijelaskan di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap wajib sesudah Bab 12 (sanding) dan Bab 13 (pembubutan).</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan motor hasil overhaul langsung ke operator produksi untuk beban puncak tanpa masa run-in.</p>
  </details>
  <details>
  <summary><h3>F. Dampak uap kontaminan terhadap patina: silikon, sulfur, dan minyak</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana senyawa kimia di udara sekitar merusak stabilitas film Cu₂O.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gejala khas keracunan patina akibat uap silikon, gas sulfur, maupun kabut oli.</p>
  <h4>Poin bahasan</h4><p>Efek fatal uap silikon (dari lem sealant RTV atau pelumas semprot) yang membentuk lapisan pasir isolasi SiO₂ di bawah sikat [S2]; korosi patina hitam tebal akibat gas H₂S/SO₂ pada pabrik kertas atau kilang [S3]; pembentukan lumpur karbon konduktif akibat kabut oli [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>SiO₂ = silika (isolator sangat abrasif); H₂S = hidrogen sulfida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi: uap silikon memicu keausan sikat ekstrem tanpa bau terbakar; sulfur meninggalkan kerak hitam kebiruan pada celah segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah teknisi menyegel penutup inspeksi motor DC dengan sealant silikon RTV biasa (non-cured), laju keausan sikat melonjak 8 kali lipat dalam 2 minggu akibat uap silikon yang terbakar busur mikro menjadi partikel SiO₂. Penggantian gasket ke karet nitril standar menghentikan kerusakan tersebut. Latihan: sebutkan 2 sumber uap silikon tak terduga di sekitar motor pabrik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan scrubber kimia ventilasi ruang pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4; berlanjut pada pengaruh lingkungan umum di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan pelumas silikon atau contact cleaner berminyak ke permukaan komutator yang sedang beroperasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mekanisme Kontak Listrik, Jatuh Tegangan Sikat, dan Rugi-Rugi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jatuh tegangan kontak non-linier, rugi gesekan mekanis sikat, pemanasan total komutator, ketidakseimbangan arus pigtail, dan dampak efisiensi.</p>
  <details>
  <summary><h3>A. Karakteristik jatuh tegangan sikat (brush voltage drop) non-linier</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa jatuh tegangan kontak sikat karbon tidak mengikuti hukum Ohm linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jatuh tegangan sikat polaritas positif (anoda) dan negatif (katoda) serta perhitungannya dalam neraca daya.</p>
  <h4>Poin bahasan</h4><p>Kurva V_b vs rapat arus J_b yang mendatar di sekitar 1,0–1,5 V per polaritas (total 2–3 V pasangan sikat elektrografit) [S2]; sifat asimetri jatuh tegangan sikat positif vs negatif [S3]; rugi daya kontak pada motor tegangan rendah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_b+ = jatuh tegangan sikat positif (V); V_b- = jatuh tegangan sikat negatif (V); P_brush = rugi listrik kontak (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_brush = (V_b+ + V_b-) × I_a.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 220 V, I_a = 100 A memakai sikat elektrografit dengan total jatuh tegangan V_b = 2,2 V. Rugi listrik kontak sikat adalah P_brush = 2,2 × 100 = 220 W (sekitar 1,0% daya motor). Pada motor 24 V dengan arus sama dan sikat serupa, 220 W setara hampir 9,2% rugi! Latihan: hitung rugi listrik kontak pada motor 440 V, 150 A bila V_b = 2,4 V.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva V-I transien skala mikrodetik busur api.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman rapat arus di Bab 1.C dan Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap resistansi kontak sikat bernilai konstan seperti resistor logam saat arus motor berubah dari 10% ke 100%.</p>
  </details>
  <details>
  <summary><h3>B. Rugi gesekan mekanis sikat dan koefisien gesek dinamis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya mekanis yang berubah menjadi panas akibat gesekan fisik seluruh sikat pada komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar rugi gesekan sikat berdasarkan luas muka, tekanan pegas, koefisien gesek, dan kecepatan keliling.</p>
  <h4>Poin bahasan</h4><p>Faktor penentu koefisien gesek sikat (kelembapan, suhu, patina, tekanan pegas) [S2]; konversi energi gesekan menjadi kenaikan suhu lokal permukaan komutator [S3]; kontribusi rugi gesekan terhadap rugi total motor DC kecepatan tinggi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_f = gaya gesek total (N); mu = koefisien gesek; P_tot = tekanan pegas (kPa); A_tot = luas kontak seluruh sikat (m²); v_p = kecepatan keliling (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_fric = mu × (P_tot × A_tot) × v_p (dalam Watt).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC memiliki total 12 sikat dengan luas masing-masing 6 cm² (A_tot = 0,0072 m²), tekanan pegas P_tot = 20 kPa (20.000 N/m²), koefisien gesek mu = 0,18, dan kecepatan keliling v_p = 20 m/s. Gaya normal total = 144 N, sehingga rugi gesekan mekanis P_fric = 0,18 × 144 × 20 = 518,4 W. Latihan: hitung rugi gesekan jika tekanan pegas dinaikkan menjadi 28 kPa.</p>
  <h4>Batas Cakupan</h4><p>Rumus mengasumsikan semua sikat memiliki koefisien gesek dan tekanan seragam.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan rugi listrik Bab 5.A untuk menghitung pemanasan total komutator (Bab 5.C).</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan pegas sikat berlebihan untuk meredam getaran tanpa menyadari lonjakan rugi panas gesekan.</p>
  </details>
  <details>
  <summary><h3>C. Pemanasan total komutator dan batas suhu permukaan aman</h3></summary>
  <p><strong>Catatan:</strong> Menjumlahkan seluruh sumber panas pada silinder komutator dan menilai kecukupan pendinginannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah suhu permukaan komutator masih berada di dalam batas aman grade sikat dan isolasi solder/mika.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan rugi listrik (V_b I_a) + rugi gesekan mekanis (P_fric) + rugi konduksi dari riser [S2]; batas suhu permukaan operasi sehat (biasanya 65–110 °C tergantung desain dan kelas solder) [S5]; pemantauan menggunakan termometer inframerah (IR gun) atau kamera termal [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>P_comm = rugi panas total komutator (W); T_surf = suhu permukaan komutator (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_comm = P_brush + P_fric (+ rugi percikan/sparking bila ada).</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan data Bab 5.A dan 5.B: P_brush = 220 W dan P_fric = 518 W menghasilkan total beban panas P_comm = 738 W pada permukaan silinder komutator. Bila aliran udara pendingin tersumbat debu, suhu permukaan dengan cepat melonjak dari 80 °C menjadi di atas 125 °C yang mulai melunakkan solder timah riser. Latihan: sebutkan 2 penyebab kenaikan suhu komutator walaupun arus jangkar normal.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan perpindahan panas CFD tiga dimensi di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5.A–B dengan pemantauan kamera termal pada Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengukur suhu permukaan tembaga mengilap dengan kamera IR tanpa mengoreksi nilai emisivitas.</p>
  </details>
  <details>
  <summary><h3>D. Ketidakseimbangan pembagian arus antar-sikat paralel satu polaritas</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bagaimana perbedaan panjang sikat, tekanan pegas, atau suhu lokal memicu current hogging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi sebaran arus menggunakan tang ampere DC pada masing-masing kabel pigtail sikat.</p>
  <h4>Poin bahasan</h4><p>Gejala satu sikat menyerap arus jauh lebih besar dari tetangganya pada jalur positif/negatif yang sama [S2]; efek koefisien suhu negatif resistivitas karbon (sikat panas makin kecil tahanannya, makin besar arusnya!) [S3]; tindakan korektif penyetelan pegas dan pembersihan kotak holder [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>I_p = arus pigtail masing-masing sikat (A); Delta I = deviasi terhadap rata-rata arus sikat (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas penerimaan tipikal keseimbangan arus: deviasi tiap pigtail maksimum ±15%–20% dari arus rata-rata kelompok polaritas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 4 sikat positif paralel pembawa total 120 A (rata-rata 30 A/sikat), pengukuran tang ampere DC pada pigtail menunjukkan: 28 A, 31 A, 43 A, dan 18 A. Sikat ke-3 mengalami kelebihan beban +43% (kemungkinan akibat pegas paling kuat atau suhu lebih panas) sementara sikat ke-4 macet debu. Latihan: sebutkan langkah pengamatan keselamatan sebelum menjepit tang ampere pada pigtail.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran hanya dilakukan pada motor yang memungkinkan akses aman dengan APD lengkap.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.E dengan teknik verifikasi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh sikat paralel berbagi arus sama rata hanya karena ukurannya terlihat mirip.</p>
  </details>
  <details>
  <summary><h3>E. Dampak rugi kontak terhadap penurunan tegangan dan efisiensi motor</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kondisi fisik permukaan kontak dengan performa listrik motor DC di sisi sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung peningkatan efisiensi yang diperoleh setelah perbaikan kondisi kontak sikat yang terdegradasi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan efisiensi saat V_b normal vs saat V_b membengkak akibat film oksida tebal atau tekanan lemah [S2]; penghematan energi tahunan pada motor berdaya besar yang beroperasi 24/7 [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Delta P_loss = selisih rugi daya (W); Delta E = energi tahunan yang dihemat (kWh).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta E = (Delta V_b × I_a × t_operasi) / 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 110 kW, I_a = 250 A beroperasi 6.000 jam/tahun mengalami kerusakan film sehingga jatuh tegangan total sikat naik dari 2,0 V menjadi 3,6 V (+1,6 V). Pemborosan daya kontak tambahan mencapai 1,6 × 250 = 400 W atau 2.400 kWh/tahun (sekitar Rp3,47 juta/tahun hanya dari panas sikat, belum termasuk risiko downtime!). Latihan: hitung tambahan rugi jika V_b melonjak ke 5,0 V.</p>
  <h4>Batas Cakupan</h4><p>Hanya menghitung penghematan daya kontak listrik, belum memperhitungkan penurunan biaya penggantian sikat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5; menjadi dasar ekonomi pemeliharaan preventif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan percikan ringan dan jatuh tegangan sikat tinggi dengan anggapan hanya rugi daya sepele.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Tekanan Sikat (Brush Pressure) dan Penyetelan Pegas Pemegang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas rentang tekanan sikat ideal, arsitektur pegas, pengukuran memakai spring scale, toleransi keseragaman antar-sikat, dan perhitungan sisa umur sikat.</p>
  <details>
  <summary><h3>A. Rentang tekanan sikat ideal menurut grade karbon dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan besar tekanan pegas (dalam kPa atau psi) yang disarankan untuk menjaga kontak stabil tanpa keausan berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih target tekanan sikat yang sesuai untuk sikat elektrografit, metal-grafit, dan motor traksi bergetar.</p>
  <h4>Poin bahasan</h4><p>Rentang tekanan standar industri (umumnya 14–21 kPa / 2–3 psi untuk elektrografit stasioner; hingga 28–35 kPa untuk motor traksi/bergetar) [S2]; bahaya tekanan terlalu rendah (percikan & electrical erosion) vs terlalu tinggi (gesekan panas & keausan mekanis cepat) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>P_b = tekanan sikat (kPa); F_s = gaya pegas tegak lurus (N); A_nom = luas muka sikat (cm²).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_b = (F_s / A_nom) × 10 (dengan F_s dalam Newton dan A_nom dalam cm² menghasilkan kPa).</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat elektrografit berukuran 20 mm × 30 mm (A_nom = 6,0 cm²) memiliki gaya pegas terukur F_s = 10,8 N. Tekanan sikatnya adalah P_b = (10,8 / 6,0) × 10 = 18,0 kPa (tepat di tengah rentang ideal 14–21 kPa). Latihan: hitung gaya pegas yang diperlukan untuk mencapai 20 kPa pada sikat 25 mm × 32 mm.</p>
  <h4>Batas Cakupan</h4><p>Motor magnet permanen mini berkecepatan sangat rendah memiliki pedoman pabrikan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti analisis rugi gesekan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel tekanan sikat berdasarkan kira-kira perasaan jari tanpa menggunakan spring scale.</p>
  </details>
  <details>
  <summary><h3>B. Jenis mekanisme pegas: constant-force, spiral, dan lever arm</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tiga arsitektur pegas pemegang sikat dan pengaruh pemendekan sikat terhadap kestabilan gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penurunan gaya pegas pada pemegang tipe lama (lever arm) versus pegas gaya konstan modern (constant-force).</p>
  <h4>Poin bahasan</h4><p>Karakteristik constant-force spring (tensi hampir tetap hingga sikat habis 100%) [S2]; keterbatasan torsion/spiral spring yang gayanya turun tajam saat sikat memendek [S4]; kebutuhan pengecekan visual karat atau kelelahan logam pegas [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Delta F_s = perubahan gaya pegas dari kondisi sikat baru ke sikat hampir habis (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pegas constant-force mempertahankan deviasi gaya di bawah 10%, sedangkan pegas tekan kumparan dapat kehilangan 30%–45% gaya saat sikat tersisa sepertiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemegang sikat tipe spiral menekan sikat baru (50 mm) dengan gaya 15 N (P = 20 kPa). Ketika sikat aus menjadi 20 mm, gaya turun menjadi 9,5 N (P = 12,7 kPa) — melewati batas minimum sehingga timbul percikan dan current hogging terhadap sikat yang masih baru! Latihan: sebutkan 2 keuntungan konversi ke pemegang pegas constant-force.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi dudukan sikat ke tipe constant-force harus tetap mematuhi ruang celah mekanis pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain mekanis holder dengan kestabilan kontak Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pegas yang sudah memutih atau kehilangan elastisitas akibat panas tetap dipakai pada sikat baru.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur pengukuran gaya pegas memakai spring scale (neraca pegas)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan langkah standar mengukur gaya pegas nyata di lapangan secara akurat dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengukuran gaya pegas dengan pita kertas tipis dan membaca skala tepat saat kertas mulai lepas.</p>
  <h4>Poin bahasan</h4><p>Teknik strip kertas tipis di bawah sikat untuk menentukan titik pelepasan gaya normal [S2]; posisi tarik sejajar arah gerak sikat di dalam kotak holder [S5]; pencatatan hasil seluruh sikat dalam tabel pembandingan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_pull = gaya tarik pada spring scale (N atau kgf); 1 kgf ≈ 9,81 N.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_b = (F_pull / A_nom) × 10 (dengan F_pull dalam Newton, A_nom dalam cm², dan P_b dalam kPa; periksa agar arah tarik sejajar sumbu sikat, tidak miring menimbulkan gesekan dinding kotak).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi menyelipkan pita kertas kalkir di antara komutator dan sikat, lalu menarik spring scale perlahan tegak lurus ke atas sampai kertas tepat bisa digeser. Terbaca 1,15 kgf (11,3 N) untuk sikat 6,0 cm², sehingga P_b = 18,8 kPa. Latihan: sebutkan kesalahan umum jika menarik pegas dari posisi terlalu jauh ke luar tanpa sikat terpasang.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran selalu dilakukan dalam kondisi motor mati dan terkunci LOTO.</p>
  <h4>Keterkaitan</h4><p>Prosedur operasional untuk memastikan keseragaman Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menarik spring scale terlalu cepat sehingga pembacaan melonjak melebihi gaya statis sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria keseragaman tekanan antar-sikat dalam satu motor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan toleransi selisih tekanan antar sikat paralel agar pembagian arus tetap seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sikat yang melenceng dari toleransi rata-rata dan menentukan tindakan korektif.</p>
  <h4>Poin bahasan</h4><p>Batas selisih tekanan antar-sikat (maksimum ±10%–15% dari nilai rata-rata seluruh sikat) [S2]; hubungan langsung tekanan tidak seragam dengan ketidakseimbangan arus pigtail [S3]; penggantian seluruh set pegas bila deviasi berulang [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>P_avg = rata-rata tekanan seluruh sikat (kPa); deviasi = |P_i - P_avg| / P_avg × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Toleransi sehat: semua sikat berada dalam rentang P_avg ± 10% (maksimum ±15%).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil pengukuran 4 sikat positif menunjukkan: 18,0 kPa, 18,5 kPa, 19,0 kPa, dan 12,5 kPa (rata-rata 17,0 kPa). Sikat ke-4 menyimpang -26,5% (di luar batas ±15%) sehingga berpotensi meloncat dan menimbulkan percikan; pegas sikat ke-4 wajib diganti. Latihan: hitung deviasi persen jika sikat ke-4 diperbaiki menjadi 17,8 kPa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi pabrik pegas baja.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi akar masalah current hogging pada Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek tekanan pada satu sikat sampel dan mengasumsikan seluruh sikat lain identik.</p>
  </details>
  <details>
  <summary><h3>E. Dampak panjang sikat minimum (wear line) terhadap tekanan pegas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan sikat karbon wajib diganti sebelum pegas kehilangan kontak atau logam pigtail menggores tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sisa umur operasional sikat berdasarkan laju keausan rata-rata per 1.000 jam.</p>
  <h4>Poin bahasan</h4><p>Penanda garis batas aus (wear line / minimum length) pada badan sikat [S2]; risiko rivets/kabel pigtail menyentuh permukaan komutator dan memarut alur dalam [S5]; pencatatan laju keausan tipikal (sekitar 0,5–2,0 mm per 1.000 jam) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_rem = sisa panjang hingga garis batas aus (mm); w_rate = laju keausan (mm/1.000 jam); t_rem = sisa umur (jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_rem = (L_rem / w_rate) × 1.000.</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat baru memiliki panjang 50 mm dan garis batas aus berada pada 22 mm (usable length = 28 mm). Setelah 6.000 jam operasi, panjang sikat tersisa 41 mm (aus 9 mm → laju keausan 1,5 mm/1.000 jam). Sisa panjang menuju batas aus adalah 19 mm, sehingga sisa umur ≈ (19/1,5) × 1.000 = 12.667 jam. Latihan: hitung sisa umur jika laju keausan melonjak menjadi 4,0 mm/1.000 jam akibat udara kering.</p>
  <h4>Batas Cakupan</h4><p>Laju keausan sangat bergantung pada beban dan kondisi lingkungan pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6; menjadi input jadwal penggantian preventif Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menunggu sikat benar-benar habis sampai pegas menggesek permukaan komutator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Geometri Dudukan Sikat (Brush Holder) dan Celah Mekanis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyetelan celah box-to-commutator, toleransi geser sikat, orientasi sudut holder, teknik staggering aksial, serta integritas isolasi brush stud.</p>
  <details>
  <summary><h3>A. Celah kotak sikat terhadap komutator (box-to-commutator clearance)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jarak aman antara bibir bawah kotak dudukan sikat (brush box) dan permukaan silinder tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyetel celah holder secara presisi agar sikat tidak miring atau tersangkut namun kotak tidak menggores komutator.</p>
  <h4>Poin bahasan</h4><p>Standar celah radial tipikal 1,5–3,0 mm (umumnya sekitar 2,0–2,5 mm / 1/16–3/32 inci) [S2]; akibat celah terlalu besar (sikat goyang/chattering, tepi patah) [S3]; akibat celah terlalu kecil (kontak logam ke komutator saat ekspansi termal atau bar tinggi) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>c_box = celah radial kotak holder ke komutator (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan feeler gauge atau pengukur langkah plastik non-konduktif untuk menyetel seluruh holder seragam di rentang 2,0–2,5 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah komutator motor DC dibubut sehingga diameternya berkurang 4,0 mm (jari-jari berkurang 2,0 mm), celah awal holder sebesar 2,0 mm melebar menjadi 4,0 mm! Holder wajib digeser turun 2,0 mm menuju permukaan komutator agar sikat tetap tertopang kokoh. Latihan: jelaskan mengapa celah 5 mm sangat berbahaya pada motor berarah putar bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Motor berdiameter besar mungkin memiliki spesifikasi pabrikan tersendiri.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan penyetelan mekanis dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menurunkan posisi ring pemegang sikat setelah diameter komutator mengecil akibat pembubutan ulang.</p>
  </details>
  <details>
  <summary><h3>B. Toleransi kelonggaran sikat di dalam kotak holder (fit & sliding)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sikat dapat bergerak naik-turun bebas tanpa macet ataupun bergetar longgar di dalam kotak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelonggaran aksial dan tangensial sikat menggunakan feeler gauge sesuai standar IEC/NEMA.</p>
  <h4>Poin bahasan</h4><p>Rentang kelonggaran samping ideal (sekitar 0,05–0,20 mm tergantung lebar sikat) [S2]; bahaya sikat terlalu sesak (sticking saat sikat memuai panas atau debu karbon menumpuk) [S3]; bahaya sikat terlalu longgar (double-seating/rocking saat putaran dibalik) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>c_side = celah sikat-ke-dinding kotak (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji gerak bebas (drop test): sikat harus meluncur turun sendiri tanpa tersangkut saat diangkat lalu dilepas ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat karbon dengan lebar tertera 25,0 mm dipasang di dalam kotak baru berukuran 25,15 mm (celah total 0,15 mm — sangat ideal). Setelah beroperasi di ruangan panas dan berdebu, kerak karbon menumpuk 0,25 mm di dinding kotak sehingga sikat macet dan tidak menyentuh komutator. Latihan: sebutkan 2 penyebab sikat bisa mengunci di dalam kotak holder.</p>
  <h4>Batas Cakupan</h4><p>Dilarang mengikir sisi sikat sembarangan tanpa memastikan dulu kotak holder sudah benar-benar bersih.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan keausan tepi sikat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sikat yang seret bisa diperbaiki cukup dengan menambah tekanan pegas.</p>
  </details>
  <details>
  <summary><h3>C. Orientasi sudut dudukan: radial, trailing, dan reaction holder</h3></summary>
  <p><strong>Catatan:</strong> Mengenal tiga sudut pemasangan sikat terhadap arah putar komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan orientasi dudukan reaction dan trailing cocok dengan arah putar utama motor DC.</p>
  <h4>Poin bahasan</h4><p>Kelebihan holder radial untuk motor bolak-balik (reversible) [S2]; keunggulan reaction holder (sudut sekitar 30°–40°) dan trailing holder (10°–15°) dalam menstabilkan gesekan pada motor satu arah [S3]; konsekuensi salah arah pasang pada reaction holder (sikat melompat/pecah) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>theta_h = sudut kemiringan kotak sikat terhadap garis radial normal permukaan (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada motor reversibel wajib menggunakan radial holder (theta_h = 0°) atau sudut khusus yang direkomendasikan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC satu arah (pompa sentrifugal) memiliki reaction holder ber-sudut 35°. Setelah overhaul, kabel arah putar terbalik sehingga komutator berputar berlawanan arah sudut tajam. Terdengar bunyi getar keras dan sikat pecah tepi bawahnya dalam 10 menit operasi. Latihan: tentukan jenis holder yang paling aman untuk penggerak crane hoist bolak-balik.</p>
  <h4>Batas Cakupan</h4><p>Geometri konstruksi bracket dudukan pabrikan tidak boleh diubah tanpa persetujuan teknis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain holder dengan geometri sikat Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan reaction holder satu arah untuk aplikasi motor bolak-balik kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Keselarasan aksial (axial alignment) dan efek staggering sikat</h3></summary>
  <p><strong>Catatan:</strong> Mengatur posisi sikat sepanjang sumbu komutator agar seluruh permukaan tembaga aus secara merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa pola stagger pasangan sikat positif-negatif untuk mencegah alur cekung (grooving) pada komutator.</p>
  <h4>Poin bahasan</h4><p>Prinsip menggeser posisi aksial sikat positif dan negatif secara berselang-seling (staggering) sepanjang panjang efektif komutator [S2]; alasan: laju keausan elektrolitik di bawah sikat positif berbeda dari negatif [S3]; batas jarak sikat dari ujung riser dan tepi luar komutator [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>s_edge = jarak aman tepi sikat ke ujung segmen atau riser (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap jalur lintasan sikat positif harus tumpang tindih dengan jalur negatif pada posisi keliling berbeda tanpa keluar tepi tembaga (jarak aman tepi minimal 2–3 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator sepanjang 180 mm memakai dua baris sikat masing-masing lebar 30 mm. Jika seluruh sikat positif dan negatif dipasang sejajar persis pada lintasan yang sama, bagian tengah membentuk alur dalam sedangkan sisanya menonjol. Dengan staggering bertahap, keausan tersebar rata sepanjang 160 mm. Latihan: mengapa sikat tidak boleh dipasang terlalu dekat dengan leher riser?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain ulang poros atau bantalan aksial.</p>
  <h4>Keterkaitan</h4><p>Mencegah pola kerusakan alur komutator yang dibahas di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang semua cincin sikat sejajar lurus sehingga membentuk punggungan (ridge) tembaga di sela-sela sikat.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan kondisi dinding kotak holder dan insulasi stud rocker</h3></summary>
  <p><strong>Catatan:</strong> Menilai kelayakan fisik dudukan sikat dari keausan bell-mouthing dan kebocoran isolasi ke rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur tahanan isolasi antara stud pemegang sikat dan rangka motor serta mendeteksi keausan bagian bawah kotak.</p>
  <h4>Poin bahasan</h4><p>Gejala bell-mouthing (ujung bawah kotak melebar akibat gesekan sikat lama) [S2]; retak atau terbakarnya selongsong isolasi bakelit/keramik pada brush stud [S5]; pembersihan debu karbon di sekeliling bracket holder [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>R_stud = tahanan isolasi stud ke ground rangka (Mohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Nilai R_stud harus sejalan dengan syarat isolasi motor (umumnya di atas beberapa megaohm setelah debu dibersihkan).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 240 V mengalami trip ground fault setiap kali ruang sikat lembap. Setelah seluruh sikat dilepas, uji megger 500 V pada brush stud positif ke rangka menunjukkan hanya 0,3 Mohm karena jalur karbon (tracking) melintasi bushing isolasi. Pembersihan dan penggantian sleeve isolasi memulihkan nilai ke 120 Mohm. Latihan: sebutkan 2 penyebab utama terjadinya bell-mouthing pada kotak holder.</p>
  <h4>Batas Cakupan</h4><p>Penggantian ring isolator menggunakan material tahan panas sesuai spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7; mendukung pemeriksaan isolasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti sikat karbon yang aus tanpa memeriksa apakah kotak holder sudah melebar (bell-mouthed).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pembumian, Posisi Netral Sikat (MNA/GNA), dan Efek Staggering</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas keseragaman jarak keliling lengan sikat, penyetelan sumbu netral dengan inductive kick dan uji dua arah, motor tanpa interpole, serta pembumian aman rangka motor.</p>
  <details>
  <summary><h3>A. Pengaturan jarak sudut keliling (angular spacing) antar-lengan sikat</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap lengan sikat (brush arm) terpisah tepat 360°/P di sekeliling komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keseragaman jarak keliling menggunakan metode pita kertas bertanda segmen.</p>
  <h4>Poin bahasan</h4><p>Akibat salah jarak sudut antar lengan sikat (salah satu lengan menanggung arus sirkulasi besar dan memicu percikan berat) [S2]; metode strip kertas melingkari komutator yang dibagi tepat P bagian [S6]; toleransi posisi tipikal ±0,5–1,0 mm pada keliling [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>C = pi × D_c = keliling komutator (mm); s_arm = jarak keliling antar lengan sikat = C / P (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh toleransi: deviasi jarak antar tepi sikat berurutan tidak boleh melebihi 0,5% dari jarak kutub keliling (sekitar setengah lebar segmen tipis).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 4-kutub memiliki komutator berdiameter D_c = 250 mm (keliling C = 785,4 mm). Jarak keliling ideal antar lengan sikat adalah 785,4 / 4 = 196,35 mm. Jika lengan ke-3 bergeser 4 mm karena baut kendor, posisi komutasi meleset dan memicu bunga api grade 4 khusus pada lengan tersebut. Latihan: hitung jarak keliling ideal untuk motor 6-kutub dengan diameter komutator 360 mm.</p>
  <h4>Batas Cakupan</h4><p>Metode pita kertas dilakukan saat mesin berhenti aman (LOTO).</p>
  <h4>Keterkaitan</h4><p>Prasyarat sebelum penyetelan sumbu netral keseluruhan Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menyetel satu lengan sikat saja tanpa memeriksa keseragaman sudut seluruh lengan lainnya.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan posisi sumbu netral (MNA) dengan metode inductive kick</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode klasik akurat untuk menemukan posisi listrik sumbu netral magnetik pada motor diam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan uji inductive kick pada belitan medan shunt dan menandai posisi rocker ring terbaik.</p>
  <h4>Poin bahasan</h4><p>Langkah penyambungan voltmeter DC skala rendah (0–5 V) melintasi sikat berseberangan [S2]; penyambungan singkat arus kecil ke medan shunt lalu pemutusan cepat untuk memantau simpangan jarum (kick) [S6]; pergeseran rocker ring hingga pembacaan tegangan induksi tepat nol [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>V_kick = tegangan induksi sesaat pada jangkar saat fluks medan diputus (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi netral sejati tercapai ketika jarum voltmeter memberikan simpangan minimum (mendekati 0 V) saat sakelar medan dibuka-tutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor shunt 220 V yang baru selesai dipasang ulang, rocker ring digeser perlahan: di posisi +2° terbaca kick +1,8 V, di posisi 0° terbaca +0,2 V, di posisi -0,5° terbaca 0,0 V, dan di posisi -2° terbaca -1,6 V. Titik -0,5° dikunci sebagai posisi sumbu netral mekanis acuan. Latihan: mengapa uji inductive kick harus menggunakan arus medan rendah (misal dari baterai 12 V)?</p>
  <h4>Batas Cakupan</h4><p>Pengujian dilakukan dengan hati-hati terhadap lonjakan induktif pada sakelar uji.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori MNA Bab 15 Buku 03 dengan praktik lapangan Buku 04.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan rocker ring sembarangan tanpa menandai posisi netral lama atau mengujinya ulang.</p>
  </details>
  <details>
  <summary><h3>C. Metode verifikasi posisi netral dengan uji kecepatan dua arah (reversible)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik pemeriksaan netral pada motor DC yang sudah beroperasi dengan membandingkan kecepatan maju vs mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketepatan posisi sikat dari selisih kecepatan putar searah jarum jam (CW) dan berlawanan arah (CCW).</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa pada posisi netral tepat, kecepatan motor tanpa beban pada arah CW dan CCW bernilai sama (selisih di bawah 1%–2%) [S6]; penyetelan rocker ring bila putaran salah satu arah lebih cepat disertai percikan [S4]; verifikasi untuk motor traksi dan hoist [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>n_CW, n_CCW = kecepatan putar dua arah (rpm); Delta n = |n_CW - n_CCW| / n_avg × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria kesimetrian: Delta n ≤ 2% pada tegangan terminal dan arus medan yang persis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor DC reversibel diuji tanpa beban pada 220 V: arah CW berputar 1.240 rpm sementara arah CCW berputar 1.150 rpm (selisih 7,5%!). Ketidakseimbangan ini menandakan posisi sikat bergeser dari MNA sekitar beberapa derajat. Setelah rocker ring digeser sedikit dan diuji ulang, kedua arah menjadi 1.198 rpm dan 1.192 rpm (selisih 0,5%). Latihan: sebutkan mengapa motor DC seri tidak boleh diuji tanpa beban memakai metode ini.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk motor DC shunt atau penguatan terpisah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode inductive kick Bab 8.B dengan uji dinamis.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalahkan gulungan jangkar saat menemukan perbedaan kecepatan CW dan CCW.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh penggeseran sikat terhadap komutasi pada motor tanpa interpole</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik klasik pergeseran sikat (brush shifting) pada motor DC lama yang tidak dilengkapi kutub bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan arah pergeseran sikat yang tepat untuk memperbaiki komutasi motor tanpa interpole.</p>
  <h4>Poin bahasan</h4><p>Aturan pergeseran berlawanan arah putaran pada motor DC (melawan distorsi reaksi jangkar) [S1]; keterbatasan bahwa sudut optimal berubah bersama besar beban [S4]; mengapa motor modern ber-interpole tetap mempertahankan sikat di GNA [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>GNA = geometrical neutral axis; MNA = magnetic neutral axis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor ber-interpole: sikat dikunci tepat di netral; motor tanpa interpole: sikat digeser sedikit berlawanan arah putaran untuk mengurangi percikan beban kerja utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC antik 1960-an tanpa kutub bantu mengalami percikan ringan pada beban penuh 80%. Menggeser rocker ring sekitar 3° berlawanan arah putaran rotor memangkas percikan secara drastis, tetapi saat motor dibalik arahnya percikan langsung meningkat tajam. Latihan: sebutkan alasan mengapa motor modern dengan interpole tidak lagi memerlukan penggeseran sikat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi mesin lama saat pemeliharaan; tidak untuk desain ulang.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan pergeseran sudut netral dari Bab 8.B–C.</p>
  <h4>Kesalahan umum</h4><p>Menggeser sikat motor DC ber-interpole dari garis netral sehingga merusak fungsi kompensasi kutub bantu.</p>
  </details>
  <details>
  <summary><h3>E. Pengaturan pembumian rangka motor dan pencegahan arus poros</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi jalur pembumian aman pada bodi motor DC serta mendeteksi gejala arus bocor yang merusak kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda arus poros (shaft current) pada mesin besar dan memeriksa kontinuitas kabel ground rangka.</p>
  <h4>Poin bahasan</h4><p>Standar kontinuitas pentanahan bodi motor terhadap rel PE pabrik [S6]; perbedaan jalur arus kerja jangkar yang terisolasi dari ground [S4]; pencegahan percikan liar atau pitting elektrokimia bila timbul beda potensial pada poros [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>R_PE = tahanan ikatan pembumian rangka ke terminal PE (ohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahanan kontinuitas PE bodi motor ke busbar pentanahan utama harus sangat rendah (umumnya di bawah 0,1 ohm).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat inspeksi keselamatan, baut ground pada bodi motor DC 440 V berkarat sehingga R_PE terbaca 14 ohm. Apabila terjadi kegagalan isolasi pada brush stud, bodi motor dapat bertegangan berbahaya sebelum MCCB trip. Pembersihan permukaan logam dan pemasangan ring bintang menurunkan R_PE ke 0,04 ohm. Latihan: jelaskan mengapa jalur kabel jangkar A1–A2 tidak boleh sengaja ditanahkan tanpa rancangan sistem.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan sistem pentanahan gardu induk berada di rumpun Pembumian dan Proteksi Petir.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8; mengantar ke klasifikasi sparking di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengecat seluruh dudukan baut ground sehingga menghambat kontak logam pembumian rangka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Klasifikasi Percikan Bunga Api (Sparking Grade 1–6)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas skala standar sparking Grade 1–6, arti warna bunga api, bahaya flashover ring-fire, protokol dokumentasi tren, dan dampak ekonomi percikan.</p>
  <details>
  <summary><h3>A. Skala standar tingkat percikan bunga api (Grade 1 hingga Grade 6)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal sistem klasifikasi visual intensitas bunga api di bawah tepi sikat pada motor DC industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan level keparahan percikan berdasarkan ukuran, warna, dan bunyi busur api untuk mengambil keputusan operasi.</p>
  <h4>Poin bahasan</h4><p>Definisi standar 6 tingkat: Grade 1 (dark commutation/tidak ada percikan), Grade 1¼–1½ (bintik titik halus terputus-putus, aman kontinu), Grade 2 (percikan sedang stabil), Grade 3 (percikan jelas memanjang, perlu penjadwalan perbaikan), Grade 4 (percikan kuat/ekor panjang, bahaya), Grade 5–6 (flashover/ring-fire, hentikan segera) [S2]; korelasi dengan warna bunga api [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Grade 1–6 = indeks visual intensitas komutasi di tepi trailing sikat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas operasi kontinu aman: Grade 1 hingga maksimal Grade 1½; Grade 2–3 memerlukan investigasi terjadwal; di atas Grade 3 memicu tindakan darurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban nominal 100%, motor DC extruders menunjukkan percikan putih-kuning kecil yang hanya sesekali muncul di tepi belakang dua sikat tanpa bunyi mendesis (Grade 1¼). Ini masih aman untuk operasi kontinu. Namun jika berubah menjadi lidah api kuning panjang sepanjang 8 mm disertai bunyi letupan (Grade 4), motor wajib dihentikan untuk inspeksi. Latihan: bedakan tampilan visual percikan normal Grade 1½ dengan percikan berbahaya Grade 3.</p>
  <h4>Batas Cakupan</h4><p>Observasi dilakukan melalui jendela inspeksi aman menggunakan kacamata pelindung.</p>
  <h4>Keterkaitan</h4><p>Membuka bagian utama diagnosis kerusakan di Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka motor DC yang sehat harus 100% bebas bintik cahaya sepanjang waktu bahkan pada beban transien puncak.</p>
  </details>
  <details>
  <summary><h3>B. Interpretasi warna bunga api sebagai petunjuk akar masalah</h3></summary>
  <p><strong>Catatan:</strong> Memahami hubungan antara warna percikan dan sifat fisik penyebabnya (mekanis, elektrik, atau kontaminan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan percikan putih-biru tajam (reaksi listrik/komutasi) dari percikan merah-oranye panjang (gesekan mekanis/debu).</p>
  <h4>Poin bahasan</h4><p>Percikan biru-putih pendek (under/over-compensation interpole atau sumbu netral meleset) [S4]; percikan merah-kuning/oranye memercik keluar seperti kembang api (high mica, pasir karbon, atau tekanan rendah) [S2]; percikan hijau (uap tembaga terbakar pada busur suhu tinggi!) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Warna busur: Biru-putih = elektrik/induktif; Merah-oranye = mekanis/partikel karbon; Hijau = penguapan tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat lapangan: percikan hijau selalu menandakan kerusakan permukaan tembaga aktif dan memerlukan penghentian segera.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat diamati di ruang setengah gelap, komutator memercikkan kilatan berwarna kehijauan terang di satu segmen tertentu yang berulang setiap putaran. Ini menandakan energi busur sudah menguapkan tembaga akibat sambungan riser terbuka atau segmen terbakar (burnt bar). Latihan: sebutkan penyebab paling mungkin bila seluruh sikat memancarkan bunga api merah-kuning halus.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan warna berfungsi sebagai petunjuk awal yang wajib dikonfirmasi dengan pengukuran alat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi skala kuantitatif Grade 1–6 di Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan warna percikan dari putih redup menjadi hijau terang.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena flashover (ring-fire) keliling komutator dan pencegahannya</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi paling ekstrem di mana busur api merambat membentuk lingkaran penuh mengelilingi komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi pemicu ring-fire dan tindakan pencegahan melalui kebersihan celah mika dan batas beban.</p>
  <h4>Poin bahasan</h4><p>Mekanisme plasma konduktif melompati celah antar-segmen hingga membentuk hubung singkat melingkar [S1]; pemicu utama: debu karbon menumpuk di alur mika, lonjakan arus mendadak, tegangan antar-segmen tinggi, atau bar menonjol [S4]; dampak kerusakan berat pada pemegang sikat dan riser [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_flash = tegangan tembus antar-segmen; I_fault = arus hubung singkat ring-fire (A).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan utama: menjaga kedalaman alur undercut bersih dari lumpur karbon dan mempertahankan tegangan antar-segmen desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 500 V di pabrik semen tidak dibersihkan selama 18 bulan; debu semen bercampur karbon mengisi alur undercut. Saat terjadi beban kejut mendadak, percikan kecil langsung menyulut plasma yang merambat 360° membentuk ring-fire hebat dan mematikan pemutus utama. Latihan: sebutkan 3 tindakan preventif paling efektif untuk mencegah flashover.</p>
  <h4>Batas Cakupan</h4><p>Analisis fisika plasma busur listrik tingkat lanjut di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan risiko sparking Bab 9.A dengan pentingnya kebersihan celah mika di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Meniup debu karbon dengan udara bertekanan tinggi ke dalam belitan jangkar tanpa vakum.</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi tren tingkat percikan dan fotografi inspeksi aman</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode pencatatan objektif perubahan tingkat percikan dari waktu ke waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat log inspeksi berkala yang mengaitkan grade percikan dengan arus beban, suhu permukaan, dan tanggal perawatan.</p>
  <h4>Poin bahasan</h4><p>Pentingnya mencatat beban (% I_rated) saat grade percikan dinilai (percikan selalu bervariasi terhadap arus) [S2]; penggunaan kamera atau pencatatan sketsa posisi tepi leading vs trailing [S5]; penetapan ambang peringatan dini untuk menjadwalkan shutdown terencana [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Log inspeksi standar: Tanggal, I_a (A), n (rpm), T_comm (°C), Grade (1–6), Warna, Catatan warna patina.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tren memburuk bila grade naik satu tingkat atau lebih pada arus beban yang sama dalam dua siklus inspeksi berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Data log motor penggulung menunjukkan: Bulan 1 (200 A, Grade 1¼), Bulan 3 (200 A, Grade 1½), Bulan 5 (200 A, Grade 2½), Bulan 6 (200 A, Grade 3). Kenaikan konsisten pada arus sama menandakan masalah progresif (seperti sikat menipis atau high mica) yang harus ditangani saat libur pabrik terdekat. Latihan: jelaskan mengapa mencatat arus beban saat menilai grade percikan bersifat wajib.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada metodologi dokumentasi inspeksi; tidak mewajibkan merek perangkat lunak CMMS tertentu.</p>
  <h4>Keterkaitan</h4><p>Menjadi bagian kunci pemeliharaan prediktif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil pengamatan grade percikan saat beban kosong dengan saat beban penuh.</p>
  </details>
  <details>
  <summary><h3>E. Dampak percikan berkepanjangan terhadap umur sikat dan komutator</h3></summary>
  <p><strong>Catatan:</strong> Menghitung percepatan kerusakan permukaan tembaga dan lonjakan biaya penggantian sikat akibat sparking.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi kenaikan biaya operasional pemeliharaan ketika motor dibiarkan bekerja pada Grade 3–4.</p>
  <h4>Poin bahasan</h4><p>Erosi listrik (electrical pitting) yang menggerogoti permukaan tembaga segmen [S2]; pembakaran tepi sikat (burning/spalling) dan pengerasan permukaan kontak [S4]; perbandingan biaya pemulihan dini (sanding ringan) vs pembubutan total setelah pitting parah [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>t_life = umur pakai set sikat (bulan); C_repair = biaya pemulihan permukaan komutator (Rp).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengoperasian kontinu pada Grade 3+ dapat memangkas umur sikat sebesar 50%–80% dan memaksa pembubutan ulang jauh lebih cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu set sikat motor DC berbiaya Rp4 juta biasanya bertahan 18 bulan pada Grade 1¼. Karena tekanan pegas lemah diabaikan hingga Grade 3½, umur sikat anjlok menjadi 4 bulan (biaya naik dari Rp2,67 juta menjadi Rp12 juta/tahun) dan permukaan komutator harus dibubut ulang. Latihan: hitung penghematan tahunan sikat saja jika kondisi dikembalikan ke Grade 1¼.</p>
  <h4>Batas Cakupan</h4><p>Estimasi biaya bersifat ilustratif; biaya nyata bergantung pada ukuran mesin dan kehilangan produksi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9; membuka investigasi akar penyebab sistematis di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mengganti sikat yang cepat habis lebih murah daripada memperbaiki akar penyebab percikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Diagnosis Penyebab Sparking Elektrik, Mekanis, dan Lingkungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara terpadu penyebab percikan dari sisi elektrik (netral, interpole, open coil), mekanis (TIR, high bar, high mica), lingkungan, dan matriks pemilahan cepat.</p>
  <details>
  <summary><h3>A. Penyebab elektrik: kesalahan posisi netral dan polaritas interpole</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan akar penyebab percikan yang berasal dari ketidakseimbangan elektromagnetik rangkaian komutasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala percikan akibat sumbu netral bergeser dari kesalahan kompensasi kutub bantu.</p>
  <h4>Poin bahasan</h4><p>Pergeseran rocker ring dari MNA [S1]; kelebihan/kekurangan kekuatan interpole (over- vs under-compensation) pada seluruh beban atau beban tinggi saja [S4]; polaritas interpole terbalik yang memicu ledakan percikan proporsional terhadap arus [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>I_a = arus jangkar (A); Grade_spark(I_a) = ketergantungan intensitas bunga api terhadap besar beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator khas: jika percikan membesar drastis hanya saat arus tinggi tetapi bersih saat tanpa beban, periksa interpole dan reaksi jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC baru diperbaiki di bengkel rewind lalu memercik hebat tepat ketika arus melampaui 50% nominal pada kedua arah putaran. Uji polaritas menggunakan kompas DC memastikan salah satu belitan interpole terpasang terbalik. Setelah koneksi B1–B2 ditukar, komutasi kembali bersih (Grade 1). Latihan: sebutkan gejala jika posisi sumbu netral meleset 5° pada motor ber-interpole.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi celah udara kutub bantu (shimming) dilakukan oleh spesialis mesin listrik.</p>
  <h4>Keterkaitan</h4><p>Mengawali pemetaan penyebab sparking di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membubut komutator berulang kali untuk memperbaiki percikan yang sebenarnya dipicu polaritas interpole terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Penyebab elektrik: gangguan belitan jangkar dan sambungan riser terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola percikan lokal yang selalu terjadi pada satu atau dua segmen tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis koil jangkar terbuka (open coil), hubung singkat antar-lilitan, atau riser kendor dari pola segmen gosong.</p>
  <h4>Poin bahasan</h4><p>Ciri khas open-circuit coil: segmen terbakar berpasangan sesuai jarak kisar komutator disertai bunyi ketukan elektrik tiap putaran [S4]; hubung singkat koil memicu panas lokal tinggi [S6]; verifikasi menggunakan uji bar-to-bar drop-of-potential [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_bar_i = tegangan jatuh antar-segmen bersebelahan (V).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji bar-to-bar: tegangan antar-segmen normal seragam dalam rentang ±5%; pembacaan melonjak tinggi menandakan koil/riser terbuka, mendekati nol menandakan hubung singkat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran bar-to-bar menggunakan arus uji 5 A pada komutator 48 segmen menunjukkan rata-rata 0,12 V per pasangan segmen, tetapi pada pasangan segmen 14–15 terbaca 1,85 V! Pemeriksaan visual menemukan solder riser segmen 14 retak dan gosong di tepinya. Latihan: sebutkan perbedaan nilai bacaan V_bar antara koil terbuka dan koil hubung singkat.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan koil jangkar terbuka atau hubung singkat berada di luar lingkup perawatan sikat harian.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis segmen terbakar pada Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Mengampelas segmen yang gosong tanpa memperbaiki riser terbuka yang menjadi penyebab utamanya.</p>
  </details>
  <details>
  <summary><h3>C. Penyebab mekanis: eksentrisitas, out-of-round, dan high bar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis gangguan geometris silinder komutator yang membuat sikat terlempar dan kehilangan kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kebulatan komutator (TIR) dan membedakan lonjong (eccentricity) dari satu segmen menonjol (high bar).</p>
  <h4>Poin bahasan</h4><p>Pengukuran runout radial dengan dial indicator presisi 0,01 mm [S2]; ambang batas TIR umum (sekitar 0,025–0,05 mm tergantung kecepatan putar) [S5]; penyebab high bar akibat baut V-ring kendor atau ekspansi termal tak merata [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR = total indicator reading (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor kecepatan tinggi (di atas 1.800 rpm): target TIR ≤ 0,025 mm; motor standar (di bawah 1.800 rpm): target TIR ≤ 0,050 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 2.400 rpm mengalami percikan Grade 3 disertai getaran pada sikat. Uji dial indicator menunjukkan TIR = 0,09 mm (hampir 4 kali batas aman 0,025 mm!) dengan satu puncak lonjong besar setiap putaran. Penanganannya adalah pembubutan ulang di mesin bubut atau penggerindaan in-situ. Latihan: bedakan kurva pembacaan dial indicator antara komutator lonjong dan satu high bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyebab eksentrisitas akibat poros bengkok (ditangani tim mekanik).</p>
  <h4>Keterkaitan</h4><p>Menjadi pemicu utama prosedur pembubutan di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memutar komutator terlalu cepat saat mengukur TIR sehingga jarum dial indicator memantul dan salah baca.</p>
  </details>
  <details>
  <summary><h3>D. Penyebab mekanis: high mica, sikat macet, dan getaran pegas</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hambatan kecil pada permukaan dan dudukan yang memutus kontak listrik mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi mika menonjol (high mica), sikat tersangkut, serta resonansi getaran pemegang sikat.</p>
  <h4>Poin bahasan</h4><p>Mika menonjol yang mengangkat sikat dari tembaga saat berputar cepat [S1]; sikat macet di kotak kotor sehingga pegas tidak mampu menekan [S2]; getaran luar/kopling tak sejajar yang memicu chattering [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_jump = kondisi saat gaya inersia pantulan sikat melampaui gaya pegas F_s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan taktil menggunakan ujung kuku atau pena kayu di atas permukaan tembaga dapat merasakan tonjolan mika tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada inspeksi motor blower, permukaan komutator tampak mengilap namun warna tepi celah memutih dan ada bunyi desis keras. Saat diraba hati-hati dengan stik kayu (LOTO aktif), terasa garis tepi mika sedikit lebih tinggi dari tembaga sehingga diperlukan pemotongan ulang (undercutting). Latihan: sebutkan 2 faktor yang membuat sikat baru terasa seret di dalam kotak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gejala komutator-sikat; alignment kopling motor dibahas di Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 6–7 dengan prosedur undercutting di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya menggosok high mica dengan amplas halus yang justru mengikis tembaga lebih cepat daripada mika keras.</p>
  </details>
  <details>
  <summary><h3>E. Penyebab lingkungan: debu konduktif, kelembapan ekstrem, dan kontaminan</h3></summary>
  <p><strong>Catatan:</strong> Meninjau bagaimana kualitas udara ruang motor memicu percikan meskipun kondisi elektrik dan mekanis sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jejak lingkungan (minyak, debu semen/karbon, gas korosif) sebagai pemicu percikan.</p>
  <h4>Poin bahasan</h4><p>Akumulasi kabut oli dan debu karbon yang menjembatani celah antar-segmen [S4]; udara terlalu kering (dusting) atau terlalu lembap yang merusak film Cu₂O [S2]; gas kimia korosif [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>RH = kelembapan relatif (%); AH = kelembapan absolut (g/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dilakukan dengan mengukur RH/suhu ruangan pendingin serta memeriksa filter udara masuk motor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC di area pabrik pengemasan mengalami percikan merah-oranye musiman setiap musim kemarau ketika RH ruang turun ke 18%. Uji lingkungan mengonfirmasi kelembapan absolut jatuh di bawah ambang sehat; pemasangan filter halus dan evaluasi sikat ber-aditif mengatasi masalah. Latihan: sebutkan 2 dampak kabut minyak pada permukaan komutator.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman khusus lingkungan ekstrem diuraikan di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.C dan 4.F ke diagnosis sparking.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi filter udara masuk (air intake) motor saat mencari penyebab percikan.</p>
  </details>
  <details>
  <summary><h3>F. Matriks cepat pemilahan penyebab sparking: elektrik vs mekanis vs lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan alur keputusan terstruktur agar teknisi tidak salah langkah saat menangani percikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tabel pemilahan gejala untuk mengisolasi kategori akar masalah dalam 15 menit pertama.</p>
  <h4>Poin bahasan</h4><p>Pola pemilahan: apakah percikan berubah seiring arus beban (indikasi elektrik), berubah seiring kecepatan/getaran (indikasi mekanis), atau menyebar seragam setelah perubahan cuaca/area (indikasi lingkungan) [S4]; prioritas inspeksi dari luar ke dalam (risiko terendah ke pembubutan) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji sensitivitas: Delta Grade vs Delta I_a vs Delta n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan cek cepat: (1) Beban & warna percikan → (2) Kondisi sikat & tekanan → (3) Kebersihan & celah mika → (4) Runout TIR → (5) Netral & bar-to-bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 37 kW memercik Grade 3: saat arus diturunkan dari 100% ke 25% pada kecepatan tetap, percikan tetap sama kuat! Ini langsung mengesampingkan reaksi jangkar sebagai penyebab utama dan mengarahkan kecurigaan ke masalah mekanis (TIR lonjong, high mica, atau sikat macet). Latihan: gunakan matriks ini untuk menentukan arah pemeriksaan bila percikan hilang sama sekali saat beban nol tetapi berat di beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji kelistrikan mendalam seperti growler atau surge test pada kasus berat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10; menjadi panduan sebelum memeriksa pola keausan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjadwalkan pembubutan mahal tanpa melakukan pemilahan elektrik vs mekanis terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pola Keausan Tidak Normal pada Permukaan Komutator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pola grooving, threading, bar burning, copper drag, flat spots, serta kriteria keputusan antara pembersihan, sanding, dan pembubutan.</p>
  <details>
  <summary><h3>A. Grooving (alur dalam), threading (goresan halus), dan striping</h3></summary>
  <p><strong>Catatan:</strong> Mengenali tiga pola keausan mekanis memanjang pada keliling permukaan tembaga komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab grooving, threading, dan striping beserta tindakan pemulihannya.</p>
  <h4>Poin bahasan</h4><p>Grooving (alur lebar rata akibat kurang staggering atau sikat terlalu keras) [S2]; threading (garis halus paralel seperti ulir akibat partikel debu keras/silika di bawah sikat) [S3]; striping/streaking (garis gelap-terang akibat kelembapan rendah atau beban ringan) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>d_groove = kedalaman alur keausan (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kedalaman grooving atau threading melampaui sekitar 0,15–0,25 mm, pengamplasan halus tidak lagi efektif dan diperlukan pembubutan/penggerindaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor pengaduk memiliki garis halus melingkar menyerupai ulir piringan hitam (threading) sedalam 0,20 mm tepat di bawah seluruh jalur sikat. Analisis udara masuk menemukan filter udara robek sehingga debu pasir kuarsa masuk ke ruang komutator. Perbaikan filter diikuti penggerindaan permukaan menyelesaikan masalah. Latihan: sebutkan perbedaan utama penyebab grooving dan threading.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengikisan mekanis poros akibat pelumasan bantalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi klasifikasi kerusakan dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang sikat baru langsung di atas komutator yang sudah beralur dalam (grooved) tanpa diratakan terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Bar burning (segmen gosong) dan pola pitched bar marks</h3></summary>
  <p><strong>Catatan:</strong> Memahami pola kerusakan termal lokal yang terulang pada interval segmen tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis akar masalah dari pola satu segmen gosong berpasangan versus pola berulang merata.</p>
  <h4>Poin bahasan</h4><p>Pola 1 atau 2 segmen terbakar berjarak pitch kumparan (tanda koil terbuka/riser retak) [S4]; pola setiap segmen ke-2 atau ke-3 (slot bars) akibat perbedaan induktansi komutasi antar koil dalam satu slot jangkar [S2]; pola acak (getaran atau high bar) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>k_slot = jumlah segmen per alur jangkar (bars per slot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika setiap segmen ke-k_slot (misal segmen 1, 4, 7, 10) menghitam secara teratur, penyebabnya adalah karakteristik slot bars bawaan desain belitan yang dapat diredam dengan pemilihan grade sikat lebih tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor DC 4-kutub dengan 36 alur dan 108 segmen (k_slot = 3), inspeksi melihat setiap segmen kelipatan ke-3 tampak sedikit lebih kusam dibanding dua segmen di sampingnya. Ini bukan riser putus melainkan slot-bar pattern normal yang tidak memerlukan pembubutan ulang kecuali disertai pitting. Latihan: bandingkan tampilan visual riser retak dengan slot bars.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan koil jangkar terbuka dilakukan di bengkel rewind.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti uji bar-to-bar Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menvonis jangkar terbakar hanya karena melihat pola slot bars yang sebenarnya bisa ditoleransi.</p>
  </details>
  <details>
  <summary><h3>C. Copper drag (ekor tembaga) dan jembatan hubung singkat antar-segmen</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lelehan tipis tembaga yang terseret menutupi celah mika antar-segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bahaya copper drag terhadap hubung singkat kumparan jangkar dan cara menghilangkannya.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penumpukan serpihan tembaga lunak akibat pisau bubut tumpul, sikat terlalu abrasif, atau lonjakan suhu [S1]; risiko jembatan konduktif melintasi alur undercut yang memicu pemanasan koil [S5]; pemeriksaan dengan sikat kawat halus atau pisau chamfering [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Copper drag = lapisan tipis tembaga terulur di bibir segmen ke arah putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi pasca-bubut: periksa setiap celah menggunakan kaca pembesar; seluruh serpihan copper drag wajib dibersihkan sebelum uji lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pembubutan cepat memakai pahat baja biasa yang mulai tumpul, tepi belakang 96 segmen menunjukkan burr tipis menjembatani celah mika. Jika dibiarkan, arus sirkulasi koil akan memanaskan jangkar dan memicu ring-fire; seluruh tepi wajib di-chamfer dan disikat bersih. Latihan: sebutkan 2 penyebab terjadinya copper drag di luar proses pembubutan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada inspeksi dan pencegahan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan wajib dilakukannya chamfering pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan motor pasca-bubut tanpa memeriksa ada tidaknya burr tembaga di tepi celah mika.</p>
  </details>
  <details>
  <summary><h3>D. Flat spots, ghost marks, dan pola getaran melingkar</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis noda berkala atau bidang datar (flat spots) yang terbentuk akibat pantulan sikat berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keterkaitan frekuensi getaran mekanis dengan jarak noda datar pada keliling komutator.</p>
  <h4>Poin bahasan</h4><p>Pembentukan flat spot tunggal (sering dipicu percikan start berat atau getaran saat motor diam) [S2]; pola ghost marks / chatter marks (garis belang periodik) akibat resonansi struktural atau misalignment [S4]; kebutuhan penggerindaan/pembubutan untuk memulihkan kebulatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>N_marks = jumlah tanda getar di sekeliling komutator; f_vib = (N_marks × n) / 60 (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran jarak noda dapat mengonfirmasi apakah sumber getaran berasal dari putaran 1× RPM poros atau harmonik luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor 1.500 rpm (25 Hz) menunjukkan 4 garis kusam merata di sekelilingnya (N_marks = 4). Frekuensi pemicu f_vib = 4 × 25 = 100 Hz (4× RPM, mengarah ke pengaruh kipas atau ketidakseimbangan struktur dudukan 4-baut). Latihan: hitung frekuensi getaran bila terdapat 2 noda berseberangan pada motor 1.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Analisis getaran FFT lengkap dibahas dalam bidang Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.C tentang eksentrisitas.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan flat spot sedalam 0,3 mm hanya dengan amplas tangan.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria keputusan: cukup dibersihkan, diamplas, atau wajib dibubut?</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ambang batas kuantitatif untuk menentukan tingkat intervensi pemeliharaan komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tindakan paling hemat waktu dan tembaga tanpa mengorbankan keselamatan operasi.</p>
  <h4>Poin bahasan</h4><p>Tiga tingkat intervensi: (1) pembersihan kering + vakum (patina sehat, hanya debu), (2) sanding/seating halus (noda ringan, kekasaran permukaan tipis, TIR aman), (3) pembubutan/penggerindaan + undercut (grooving dalam, TIR melampaui batas, flat spot, high mica berat) [S5]; menghindari pembubutan prematur yang memakan ketebalan tembaga berharga [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR_limit = batas kebulatan (0,025–0,05 mm); d_wear_limit = ambang keausan alur (0,15–0,25 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membubut komutator jika TIR masih memenuhi batas dan kedalaman cacat permukaan di bawah 0,10 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor 22 kW hanya menunjukkan warna agak kusam akibat debu karbon namun TIR = 0,02 mm dan tanpa alur (0,00 mm). Teknisi menghindari pembubutan dan cukup membersihkannya dengan vakum serta kain bebas serat, menghemat downtime 2 hari dan menjaga umur tembaga. Latihan: tentukan tingkat intervensi untuk komutator dengan TIR = 0,11 mm dan grooving 0,3 mm.</p>
  <h4>Batas Cakupan</h4><p>Batas diameter minimum pembubutan (minimum turning diameter) selalu mengikuti spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11; membagi jalur tindakan ke Bab 12 (sanding) atau Bab 13 (pembubutan).</p>
  <h4>Kesalahan umum</h4><p>Membubut komutator sebagai rutinitas tahunan padahal permukaannya masih bulat dan berpatina baik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Teknik Pembersihan dan Pengamplasan Halus (Sanding & Seating)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembersihan debu karbon aman, larangan emery cloth, prosedur pengamplasan memakai balok kayu, seating sikat baru, dan checklist pasca-sanding.</p>
  <details>
  <summary><h3>A. Pembersihan rutin debu karbon dan kotoran kering tanpa merusak patina</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur pembersihan paling aman yang mempertahankan film oksida pelindung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih peralatan pembersih yang diizinkan (vakum HEPA, kuas halus, kain kering) dan melarang bahan perusak.</p>
  <h4>Poin bahasan</h4><p>Teknik vakum terarah di sekitar pemegang sikat dan celah mika [S5]; penggunaan kain katun/linen kering bebas serat atau kanvas pembersih komutator [S2]; larangan memakai lap berminyak atau pelarut keras yang melarutkan patina dan merusak vernis [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = wajib aktif; vacuum nozzle = ujung selang plastik non-konduktif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan udara tekan kering bertekanan rendah hanya jika dilengkapi sistem penangkap debu dan tidak mengarahkan kotoran ke dalam gulungan jangkar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat jadwal pembersihan bulanan, teknisi memakai penyedot debu industri dengan ujung karet non-logam untuk menyedot timbunan karbon di sekeliling kotak sikat lalu menyeka ringan menggunakan kain kering bersih. Tahanan isolasi naik dari 25 Mohm menjadi 70 Mohm tanpa mengubah patina cokelat. Latihan: sebutkan 2 bahaya meniup debu karbon dengan kompresor tekanan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pencucian belitan jangkar penuh dengan cairan dielektrik (overhaul bengkel).</p>
  <h4>Keterkaitan</h4><p>Intervensi Tingkat 1 dari Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan contact cleaner berminyak ke komutator untuk membersihkan noda gelap.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan media abrasif: canvas, batu poles (commutator stone), dan amplas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan material abrasif khusus kelistrikan dan larangan mutlak terhadap kertas amplas logam (emery cloth).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tingkat kekasaran grit yang tepat untuk penghalusan ringan tanpa menanamkan partikel konduktif di tembaga.</p>
  <h4>Poin bahasan</h4><p>LARANGAN MUTLAK menggunakan emery cloth atau silicon-carbide/aluminium-oxide konduktif (partikel logamnya terselip di celah mika dan memicu short-circuit!) [S2]; penggunaan sandpaper berbasis flint/garnet halus (grit 240–400) atau commutator dressing stone non-konduktif [S5]; pemakaian commutator seating stone (white stone) untuk meratakan film [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Grit = ukuran butir abrasif (semakin besar angka semakin halus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan wajib: hanya gunakan bahan abrasif dielektrik non-konduktif (sandpaper flint/garnet atau batu khusus komutator).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi baru menggosok noda komutator dengan kertas emery hitam grit 120. Saat motor dinyalakan, serpihan konduktif yang menempel di sela mika langsung memicu percikan melingkar dan membakar dua segmen. Harus dipakai sandpaper non-konduktif grit 320 atau commutator stone. Latihan: jelaskan mengapa emery cloth sangat dilarang pada motor DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan roda gerinda mesin silindris bengkel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat yang benar sebelum prosedur pengamplasan Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kertas amplas besi (emery cloth) dari rak mekanik untuk merapikan komutator.</p>
  </details>
  <details>
  <summary><h3>C. Prosedur pengamplasan halus (sanding) dan pembentukan permukaan seragam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik memegang blok kayu berbalut amplas saat membersihkan noda ringan atau bekas percikan tipis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengamplasan merata searah keliling tanpa membentuk bidang cekung atau lonjong lokal.</p>
  <h4>Poin bahasan</h4><p>Penggunaan balok kayu datar atau melengkung sesuai radius komutator (bukan ujung jari langsung!) [S2]; tekanan ringan dan geseran aksial lambat bolak-balik [S5]; kewajiban membersihkan seluruh serbuk tembaga dan pasir dari alur mika sesudahnya [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>F_press = tekanan ringan tangan pada balok kayu; v_axial = gerakan menyisir merata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah pengamplasan selesai, celah mika wajib dibersihkan ulang memakai vakum dan sikat bulu kaku non-logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghapus noda oksida kasar pasca-percikan Grade 2, teknisi memasang sandpaper non-konduktif grit 320 pada balok kayu selebar setengah panjang komutator, memutar rotor pelan, dan menggosok ringan hingga tembaga bersih merata tanpa mengikis satu titik saja. Latihan: mengapa menekan amplas hanya dengan ujung jari dapat merusak kebulatan komutator?</p>
  <h4>Batas Cakupan</h4><p>Pengamplasan tidak mampu memperbaiki eksentrisitas (TIR) atau alur grooving dalam.</p>
  <h4>Keterkaitan</h4><p>Intervensi Tingkat 2 dari Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Menggosok satu segmen saja memakai jari terlalu dalam sehingga menciptakan flat spot lokal.</p>
  </details>
  <details>
  <summary><h3>D. Pembentukan kurva muka sikat baru (brush seating / bedding-in)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah membentuk permukaan kontak bawah sikat karbon baru agar melengkung pas 100% mengikuti radius komutator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan prosedur bedding-in memakai strip amplas melingkar dan memverifikasi persentase luas kontak.</p>
  <h4>Poin bahasan</h4><p>Langkah menyelipkan strip sandpaper (sisi kasar menghadap ke atas ke arah sikat!) di antara sikat baru dan komutator [S2]; penarikan strip searah putaran operasi normal saja (bukan bolak-balik kasar pada motor satu arah) [S5]; target minimal 75%–85% luas kontak muka sebelum beban penuh [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>A_seat = persentase luas kontak mengilap pada muka bawah sikat (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria siap operasi: minimal 80% permukaan bawah sikat menunjukkan jejak kontak rata melengkung sesuai radius komutator.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor DC memakai sikat baru bermuka datar yang hanya menyentuh komutator sekitar 35% di bagian tengah (rapat arus melompat hampir 3×!). Setelah ditarik strip sandpaper grit 240 searah putaran sebanyak beberapa tarikan lalu dirapikan dengan grit 400, luas kontak mencapai lebih dari 90%. Latihan: apa akibatnya jika sisi kasar sandpaper dipasang menghadap ke bawah?</p>
  <h4>Batas Cakupan</h4><p>Hindari menarik kertas terlalu keras yang merusak tepi sudut (chipping) sikat.</p>
  <h4>Keterkaitan</h4><p>Wajib dijalankan setiap kali memasang set sikat baru (Bab 15).</p>
  <h4>Kesalahan umum</h4><p>Memasang sikat baru bermuka datar langsung pada motor beban penuh tanpa proses seating.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi pasca-sanding dan pencatatan awal sebelum run-in</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh serpihan telah dibersihkan, sikat duduk pas, dan isolasi aman sebelum uji putar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa 5 poin sesudah pengamplasan dan seating sikat.</p>
  <h4>Poin bahasan</h4><p>Inspeksi visual alur undercut dari sisa pasir/tembaga [S5]; cek ulang kebebasan gerak sikat di kotak holder [S2]; pengukuran tahanan isolasi (IR) akhir untuk memastikan tidak ada debu konduktif menjembatani ground [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist 5 poin: kebersihan alur, drop test sikat, tekanan pegas, IR aman, clearance holder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor baru boleh dihidupkan untuk tahap run-in (Bab 4.E) setelah kelima poin verifikasi dinyatakan lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasca-sanding pada motor 30 kW, teknisi memeriksa celah mika dan menemukan satu titik jembatan debu tembaga; setelah disedot ulang, pembacaan megger 500 V kembali naik dari 12 Mohm menjadi 85 Mohm dan motor siap masuk fase run-in beban ringan. Latihan: susun urutan checklist 5 poin sebelum menyalakan motor pasca-seating.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji dinamometer beban penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12; menghubungkan ke prosedur run-in Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan motor tanpa memeriksa nilai IR dan kebersihan kotak sikat setelah pengamplasan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pembubutan dan Penggerindaan Komutator (Turning & Grinding)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan metode bubut vs grinding in-situ, proteksi belitan, parameter pemotongan kering, pemeriksaan TIR serta batas diameter minimum, dan finishing akhir.</p>
  <details>
  <summary><h3>A. Kapan pembubutan (turning) vs penggerindaan in-situ diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua metode perataan ulang silinder komutator berdasarkan kondisi kerusakan dan ketersediaan fasilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara membongkar jangkar ke mesin bubut bengkel atau melakukan penggerindaan langsung di tempat (in-situ grinding).</p>
  <h4>Poin bahasan</h4><p>Keunggulan pembubutan mesin bubut presisi tinggi untuk jangkar yang sedang dibongkar overhaul [S5]; manfaat penggerindaan batu presisi (fixed stone rig) di tempat pada motor sangat besar agar menghemat waktu bongkar [S2]; larangan memakai batu tangan (hand stone) untuk memperbaiki eksentrisitas [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR_target = toleransi kebulatan pasca-mesin (≤ 0,025 mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan: jika motor berdaya kecil-menengah sudah turun atau kerusakan alur dalam, pilih bubut; jika mesin terpasang tetap sangat besar dan poros baik, pertimbangkan rig gerinda in-situ.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC rolling mill 500 kW dengan berat jangkar 4 ton mengalami TIR 0,12 mm akibat flat spots. Membongkar jangkar ke bengkel bubut memakan downtime 10 hari. Dengan memasang rig penggerinda kaku pada dudukan brush holder dan memutar poros perlahan, TIR kembali ke 0,018 mm dalam 2 hari kerja. Latihan: sebutkan 2 kelebihan pembubutan di mesin bubut dibanding grinding in-situ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyetelan kelurusan bantalan atau dinamika balancing rotor setelah pembubutan.</p>
  <h4>Keterkaitan</h4><p>Intervensi Tingkat 3 dari Bab 11.E.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengoreksi komutator lonjong memakai commutator stone yang dipegang tangan saja (hanya mengikuti lonjongannya!).</p>
  </details>
  <details>
  <summary><h3>B. Persiapan jangkar, perlindungan belitan, dan pencegahan serpihan tembaga</h3></summary>
  <p><strong>Catatan:</strong> Memastikan serpihan tatal tembaga tidak masuk ke gulungan jangkar saat proses pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penutup pelindung (masking) dan pemasangan sistem hisap vakum pada area riser dan belitan.</p>
  <h4>Poin bahasan</h4><p>Penutupan rapat area riser, kipas, dan lilitan jangkar memakai selotip tahan robek dan kain kanvas [S5]; penggunaan penyedot tatal terarah tepat di samping ujung mata pahat [S2]; pentingnya menopang jangkar pada jurnal poros (journals), bukan lubang senter yang mungkin sudah aus [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Journal support = penumpuan pada permukaan tumpuan bearing poros agar konsentrisitas sejati terjaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemeriksaan awal: ukur runout jurnal poros terlebih dahulu sebelum memasang jangkar ke mesin bubut.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum membubut komutator, teknisi membungkus rapat area belakang riser memakai lembaran plastik tipis berlakban kertas sehingga seluruh tatal tembaga tertahan di luar. Hal ini mencegah serpihan logam masuk ke sela isolasi belitan yang bisa memicu hubung singkat saat uji megger. Latihan: mengapa jangkar sebaiknya ditumpu pada journal poros dan bukan semata senter ujung?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kontaminasi kelistrikan selama proses pemesinan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib sebelum pemotongan Bab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Membubut komutator tanpa menutup celah di antara riser dan belitan jangkar.</p>
  </details>
  <details>
  <summary><h3>C. Parameter pemotongan bubut: pahat karbida/berlian, feed, dan kedalaman</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan parameter pemesinan optimal untuk menghasilkan permukaan tembaga mulus tanpa copper drag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih sudut rake pahat, kecepatan potong, dan kedalaman pemakanan (depth of cut) akhir.</p>
  <h4>Poin bahasan</h4><p>Pemakaian mata pahat karbida tajam atau diamond tool khusus tembaga (dengan sudut potong positif tajam) [S2]; kedalaman potong tipis (finish cut sekitar 0,05–0,10 mm) dan feed rate halus (0,05–0,10 mm/putaran) agar tidak menyeret tembaga melewati mika [S5]; menghindari pemakaian coolant berminyak [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>DOC = depth of cut (mm); f = feed rate (mm/rev); v_c = kecepatan potong (m/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Operasi pemotongan selalu dilakukan kering (tanpa oli pendingin) dengan beberapa lintasan ringan untuk menjaga profil mulus dan mencegah panas berlebih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembubutan jangkar diameter 240 mm dilakukan dengan kecepatan potong 150 m/min (≈ 200 rpm), rough cut 0,20 mm, lalu dua lintasan finish cut masing-masing 0,05 mm dengan feed 0,05 mm/rev menggunakan pahat diamond. Permukaan langsung mulus dengan Ra ≈ 0,6 µm dan minim copper drag. Latihan: sebutkan dampak jika digunakan DOC 1,0 mm dalam satu kali jalan.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan teknis detail mesin bubut merujuk ke kompetensi operator pemesinan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 13.B dan menyiapkan permukaan untuk undercutting Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan cairan pendingin berbasis minyak atau pahat tumpul saat membubut tembaga komutator.</p>
  </details>
  <details>
  <summary><h3>D. Pemeriksaan runout (TIR), kekasaran, dan batas diameter minimum</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi hasil pembubutan sekaligus memastikan ketebalan tembaga tersisa masih aman secara mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur diameter akhir komutator dan membandingkannya dengan minimum turning diameter pabrikan.</p>
  <h4>Poin bahasan</h4><p>Pengukuran ulang TIR dengan dial indicator (target ≤ 0,025 mm) [S5]; verifikasi kekasaran Ra (0,4–1,0 µm) [S2]; pemeriksaan batas minimum diameter tembaga agar kekuatan mekanis segmen terhadap gaya sentrifugal dan kedalaman mika tetap mencukupi [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>D_orig = diameter asli (mm); D_min = diameter minimum izin (mm); D_now = diameter akhir terukur (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan kelayakan: D_now wajib lebih besar dari D_min; bila mendekati atau di bawah D_min, komutator harus direkondisi/diganti (re-bar/replace).</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator motor DC memiliki diameter asli D_orig = 200 mm dan batas minimum pabrikan D_min = 188 mm. Setelah dua kali pembubutan sebelumnya diameternya 191 mm; pembubutan kali ini mengurangi 1,6 mm menjadi 189,4 mm (masih aman, sisa cadangan 1,4 mm untuk satu kali finishing lagi di masa depan). Latihan: sebutkan bahaya jika komutator terus dibubut melewati batas D_min.</p>
  <h4>Batas Cakupan</h4><p>Nilai D_min spesifik selalu mengacu pada dokumen pabrik mesin terkait.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil pemesinan dengan syarat kekuatan sentrifugal Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Membubut komutator berulang kali tanpa pernah mencatat riwayat pengurangan diameter terhadap D_min.</p>
  </details>
  <details>
  <summary><h3>E. Penghalusan akhir (finishing) dan pembersihan pasca-bubut</h3></summary>
  <p><strong>Catatan:</strong> Melaksanakan tahap akhir pembersihan garis bubut halus sebelum masuk ke pemotongan mika (undercutting).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan polishing ringan menggunakan batu poles komutator atau amplas non-konduktif halus.</p>
  <h4>Poin bahasan</h4><p>Polishing akhir ringan memakai kertas pasir non-konduktif grit 400–600 untuk meratakan puncak mikro ulir bubut [S2]; pemeriksaan visual seluruh celah mika sebelum dan sesudah undercutting [S5]; pelepasan plastik pelindung secara hati-hati agar debu tidak rontok ke belitan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Target akhir permukaan: bebas alur spiral, kilap satin halus merata, Ra ≈ 0,4–0,8 µm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan arah gosokan akhir seragam melingkar dan tidak merusak tepi sudut segmen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasca-bubut, permukaan komutator dihaluskan sebentar dengan kertas grit 400 pada balok kayu sampai pola garis halus bubut hilang, lalu plastik penutup riser dibuka sambil divakum. Motor siap lanjut ke tahap undercutting mika. Latihan: sebutkan urutan logis antara pembubutan, undercutting, dan chamfering.</p>
  <h4>Batas Cakupan</h4><p>Prosedur undercutting dan chamfering dijelaskan lengkap pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13; mengantar langsung ke Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan inspeksi celah riser setelah membuka lakban pelindung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Prosedur Pemotongan Mika (Mica Undercutting) dan Chamfering</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas standar kedalaman undercut, profil U-shape vs V-shape, peralatan potong, chamfering tepi segmen, dan inspeksi akhir celah mika.</p>
  <details>
  <summary><h3>A. Tujuan dan standar kedalaman undercutting mika (1,0–1,5× tebal mika)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mika keras di antara segmen tembaga wajib dipotong sedikit lebih rendah dari permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung target kedalaman dan lebar alur undercut berdasarkan ketebalan aktual lembaran mika.</p>
  <h4>Poin bahasan</h4><p>Tujuan menghilangkan high mica agar sikat selalu menempel penuh pada tembaga [S1]; pedoman kedalaman standar U_d sekitar 1,0–1,5× ketebalan mika (tipikal 0,8–1,6 mm, atau kira-kira 1/32–1/16 inci) [S5]; risiko alur terlalu dalam (menimbun debu karbon) vs terlalu dangkal (cepat rata kembali) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>W_m = tebal lembaran mika (mm); U_d = kedalaman undercut (mm); W_cut = lebar mata pisau gergaji (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih W_cut sedikit lebih lebar sekitar 0,05–0,10 mm dari W_m agar tidak meninggalkan dinding mika tipis menempel di sisi tembaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Komutator memiliki tebal mika W_m = 0,90 mm. Target kedalaman undercut adalah 0,90–1,35 mm (dipilih rata-rata 1,1 mm) menggunakan mata pisau gergaji carbide bertebal 1,00 mm agar dinding segmen bersih dari sisa serpihan mika putih. Latihan: hitung rentang kedalaman undercut yang tepat untuk tebal mika 1,2 mm.</p>
  <h4>Batas Cakupan</h4><p>Mika lunak jenis tertentu pada motor mini kadang dirancang flush (tanpa undercut); cek pedoman pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 2.B dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan mata gergaji lebih tipis dari mika sehingga menyisakan 'side mica' (dinding tipis mika di tepi segmen).</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan profil alur U-shape vs V-shape</h3></summary>
  <p><strong>Catatan:</strong> Memahami perbedaan geometris alur potongan persegi/U dan alur trapesium/V serta kecocokannya terhadap lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih profil alur undercut paling sesuai untuk motor kecepatan tinggi, lingkungan berdebu, atau motor standar.</p>
  <h4>Poin bahasan</h4><p>Karakteristik alur U-shape (umum pada motor standar, mempertahankan ruang mika bersih paling lama sebelum aus ulang) [S1]; keunggulan alur V-shape pada mesin kecepatan tinggi atau lingkungan berdebu berat (gaya sentrifugal otomatis melempar keluar debu karbon!) [S2]; pemilihan cutter yang tepat [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>U-slot = dinding alur tegak lurus dasar datar; V-slot = dinding alur miring sudut 40°–60°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lingkungan berdebu karbon/minyak tinggi cenderung memilih V-slot (self-cleaning) bila spesifikasi kedalaman mengizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC di pabrik karbon hitam sering mengalami hubung singkat antar-segmen karena debu konduktif terjebak di alur U dalam. Mengubah profil finishing celah menjadi V-slot sudut 50° membantu gaya sentrifugal membuang debu keluar secara otomatis dan memperpanjang interval pembersihan 2 kali lipat. Latihan: sebutkan 1 keunggulan utama alur U-shape dibanding V-shape.</p>
  <h4>Batas Cakupan</h4><p>Alur V-shape membutuhkan ketelitian agar tidak memotong terlalu lebar ke permukaan kontak tembaga.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemilihan teknis Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Memotong alur V-shape terlalu lebar sehingga mengurangi luas kontak efektif tembaga.</p>
  </details>
  <details>
  <summary><h3>C. Peralatan dan prosedur pemotongan mika: rotary saw vs file manual</h3></summary>
  <p><strong>Catatan:</strong> Mengenal alat undercutter bertenaga (rotary cutter) dan perkakas tangan untuk jumlah segmen sedikit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pemotongan alur lurus sejajar sepanjang segmen tanpa menggores permukaan tembaga.</p>
  <h4>Poin bahasan</h4><p>Penggunaan rotary saw undercutter dengan guide rail atau depth stop presisi [S1]; pemakaian pisau kait/hacksaw tipis untuk motor kecil [S5]; cara mencegah 'running off' (pisau meleset ke permukaan segmen tembaga) [S2]; pemotongan penuh sampai pangkal riser tanpa meninggalkan 'feather edge' [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Depth stop = pembatas kedalaman potong mekanis; side-mica = sisa lapisan tipis mika pada sisi tembaga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji visual & mekanis: tarik ujung pena runcing sepanjang celah—ujung tidak boleh tersangkut serpihan mika sisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melakukan undercutting 72 segmen memakai rotary cutter berdiameter 18 mm, teknisi menyetel guide shoe tepat pada kedalaman 1,0 mm dan memotong perlahan ke arah depan. Setiap 10 segmen ia memeriksa kebersihan alur menggunakan senter terang untuk memastikan tidak ada side mica. Latihan: jelaskan bahaya bila pisau pemotong tidak mencapai ujung belakang dekat riser.</p>
  <h4>Batas Cakupan</h4><p>Pengoperasian alat potong wajib menggunakan kacamata pelindung dan masker debu.</p>
  <h4>Keterkaitan</h4><p>Prosedur inti dari Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyisakan sedikit mika tipis (side mica) menempel di tepi dalam segmen yang tetap akan menonjol saat tembaga aus.</p>
  </details>
  <details>
  <summary><h3>D. Chamfering (memiringkan tepi segmen) untuk membuang burr tajam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah memotong miring halus tepi sudut segmen tembaga pasca-undercutting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan beveling/chamfering tipis agar tepi segmen tidak mengiris sikat karbon atau menjembatani celah.</p>
  <h4>Poin bahasan</h4><p>Fungsi chamfering tipis sekitar 0,2–0,4 mm pada sudut 45° (menghilangkan burr tajam sisa bubut dan potong mika) [S1]; penggunaan pisau chamfer khusus atau kikir halus segitiga [S5]; peningkatan umur sikat dan pengurangan bunyi gesek/chattering [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>c_chamfer = lebar pingulan tepi segmen (mm), lazimnya 0,2–0,4 mm pada sudut ~45°.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: chamfer harus cukup untuk mematahkan sisi tajam seperti silet namun tidak boleh memperlebar celah secara berlebihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah undercutting selesai, tepi atas segmen terasa tajam ketika diraba ringan dengan ujung plastik. Teknisi menarik chamfering knife khusus satu kali tarikan halus pada kedua tepi tiap segmen (total 144 sisi) sehingga sudut menjadi tumpul mulus 45° dan seluruh burr tembaga terangkat. Latihan: sebutkan 2 dampak buruk jika tahap chamfering dilewatkan.</p>
  <h4>Batas Cakupan</h4><p>Jangan gunakan kikir kasar yang dapat menggores bidang lengkung utama tembaga.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 14.C; mencegah copper drag Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Membuat chamfering terlalu besar (misal 1,0 mm) sehingga mengganggu kontinuitas kontak sikat.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi akhir celah mika dan pengujian dielektrik antar-segmen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh alur bersih sempurna, tanpa jembatan tembaga, dan aman secara isolasi sebelum perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pemeriksaan visual berbantuan lampu, uji raba, dan pemeriksaan bar-to-bar pasca-undercutting.</p>
  <h4>Poin bahasan</h4><p>Pembersihan akhir alur menggunakan sikat bulu kaku dan vakum [S5]; inspeksi dengan kaca pembesar dan lampu senter sudut rendah [S1]; verifikasi akhir tidak ada hubung singkat antar-segmen memakai ohmmeter atau uji bar-to-bar [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji bar-to-bar: memastikan tahanan dan jatuh tegangan antar-segmen bersebelahan kembali seragam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahap ini wajib selesai 100% sebelum pemasangan sikat karbon (Bab 15) dan fase run-in (Bab 4.E).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengamatan senter sudut rendah menemukan 2 titik serpihan mika sisa (fins) di segmen 19 dan 54 yang nyaris tak terlihat dari atas. Pembersihan tuntas menggunakan pisau kecil memastikan permukaan siap dirakit kembali tanpa risiko sparking akibat high mica dini. Latihan: sebutkan 3 kriteria kelulusan inspeksi akhir pasca-undercutting.</p>
  <h4>Batas Cakupan</h4><p>Pengujian tahanan isolasi rotor ke poros dilakukan terpisah pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14; mengantar ke penggantian sikat karbon Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pekerjaan selesai tepat sesudah gergaji mika berhenti tanpa melakukan pembersihan vakum dan inspeksi senter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Penyegaran, Pemotongan Ulang, dan Penggantian Sikat Karbon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kriteria penggantian sikat, penanganan kotak holder, urutan pemasangan dan pigtail, verifikasi seating/pegas, serta pembacaan pola keausan sikat bekas.</p>
  <details>
  <summary><h3>A. Kriteria penggantian sikat karbon dan pencatatan kode spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat kapan sikat wajib diganti dan informasi wajib yang harus diverifikasi pada sikat pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa dimensi (T×W×L), grade, bentuk bevel, serta konstruksi pigtail sebelum pemasangan.</p>
  <h4>Poin bahasan</h4><p>Penggantian saat mencapai garis batas aus (wear line), retak mekanis, terbakar tepi, atau pigtail rapuh [S2]; pembacaan format standar ukuran sikat T (tebal tangensial) × W (lebar aksial) × L (panjang radial) [S3]; penyimpanan sikat cadangan di tempat kering [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T × W × L = ukuran nominal sikat karbon (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila lebih dari separuh sikat pada satu lengan sudah mencapai batas aus, ganti seluruh set sikat pada mesin sekaligus agar tekanan dan umur seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC memakai sikat spesifikasi 16 × 25 × 50 mm, grade EG, bevel atas 15°. Stok gudang hanya punya ukuran 15 × 25 × 50 mm. Memasang sikat 15 mm pada kotak 16 mm menciptakan celah 1 mm (terlalu longgar) yang menyebabkan sikat goyang dan pecah; sikat harus sesuai toleransi asli. Latihan: sebutkan 4 data wajib yang harus dicek pada label kotak sikat pengganti.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proses produksi blok karbon pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti perawatan permukaan komutator Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan sikat karbon di area lembap atau di dekat uap bahan kimia/minyak.</p>
  </details>
  <details>
  <summary><h3>B. Penanganan, pemotongan darurat, dan batas modifikasi sikat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko memodifikasi ukuran sikat dengan kikir di lapangan dan batasan kondisi darurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan aman saat sikat sedikit sesak akibat kotoran versus kesalahan ukuran pabrikan.</p>
  <h4>Poin bahasan</h4><p>Pembersihan kotak holder sebagai langkah pertama bila sikat terasa seret (bukan mengikir sikat!) [S2]; larangan mencampur grade atau memotong sendiri blok sikat sembarangan tanpa peralatan presisi [S3]; aturan sementara bila darurat [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>c_side = celah geser ideal 0,05–0,20 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah mengikir bagian samping sikat untuk 'memaksa masuk' ke kotak holder yang kotor atau bengkok.</p>
  <h4>Contoh &amp; latihan</h4><p>Sikat baru tersangkut di kotak ke-2 saat pemasangan. Setelah diperiksa dengan senter, ternyata terdapat kerak debu karbon lama setebal 0,3 mm menempel di dinding bagian dalam kotak. Pembersihan kotak memakai sikat kawat halus membuat sikat baru langsung meluncur bebas tanpa dikikir. Latihan: sebutkan 2 akibat buruk bila ukuran sikat dikikir miring di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Modifikasi besar seperti perubahan bevel atau pemasangan pigtail ulang hanya boleh dilakukan vendor resmi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7.B dengan etika penanganan suku cadang.</p>
  <h4>Kesalahan umum</h4><p>Mengikir paksa badan sikat karbon baru agar bisa masuk ke holder yang tersumbat kotoran.</p>
  </details>
  <details>
  <summary><h3>C. Urutan pemasangan set sikat baru dan penyambungan pigtail</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur mekanis memasang seluruh set sikat baru agar kabel lentur tidak mengganggu gerak turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasang sikat, mengatur jalur pigtail bebas tegangan, dan memeriksa penguncian baut terminal.</p>
  <h4>Poin bahasan</h4><p>Orientasi bevel dan arah kemiringan terhadap putaran komutator [S2]; pengencangan terminal pigtail memakai kunci torsi yang sesuai agar ulir kuningan tidak patah [S5]; pemeriksaan tidak ada kabel pigtail saling menyentuh atau menggesek badan rotor [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>L_slack = kelonggaran panjang pigtail yang memungkinkan sikat aus penuh hingga wear line.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap terminal pigtail harus kencang, bersih dari oksida, dan dilengkapi ring pengunci (lock washer).</p>
  <h4>Contoh &amp; latihan</h4><p>Saat memasang 16 sikat baru pada motor DC 75 kW, satu kabel pigtail terpelintir tegang menahan pegas atas. Akibatnya sikat tersebut terangkat 0,5 mm ketika baru aus 3 mm dan memicu percikan lokal. Penataan ulang jalur kabel menyelesaikan gangguan. Latihan: mengapa baut terminal pigtail wajib menggunakan lock washer?</p>
  <h4>Batas Cakupan</h4><p>Pemasangan selalu dalam kondisi LOTO aktif.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fase seating sikat baru (Bab 12.D).</p>
  <h4>Kesalahan umum</h4><p>Menumpuk dua kabel pigtail tanpa terminal yang sesuai atau membiarkan baut kendor sehingga memanas.</p>
  </details>
  <details>
  <summary><h3>D. Seating sikat baru, pengecekan tekanan, dan verifikasi drop test</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan langkah bedding-in, pengukuran spring scale, dan uji gerak bebas pada satu set baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh sikat baru memiliki persentase kontak, tekanan pegas, dan kelonggaran gerak seragam.</p>
  <h4>Poin bahasan</h4><p>Pengulangan ringkas integrasi seating (Bab 12.D) hingga minimal 80% luas muka [S2]; pengukuran gaya setiap pegas menggunakan spring scale [S5]; uji tarik-lepas ringan (drop test) untuk memastikan sikat tidak tersangkut [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Deviasi tekanan maks ±10%–15%; luas kontak awal ≥ 80%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengoperasikan beban penuh sebelum ketiga verifikasi di atas tercatat di lembar perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasca-penggantian 8 sikat baru pada motor konveyor, dilakukan drop test satu per satu, seating hingga kontak rata 85%, dan uji pegas menunjukkan rentang 17,5–19,2 kPa (deviasi di bawah 5%!). Motor siap memasuki fase run-in bertahap. Latihan: sebutkan mengapa sikat baru lebih rentan pecah di tepi selama 4 jam pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulangi uraian langkah sandpaper dari Bab 12.D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan prosedur Bab 6, Bab 7, dan Bab 12 ke dalam penggantian sikat.</p>
  <h4>Kesalahan umum</h4><p>Melepas pegas menumbuk sikat baru keras-keras ('snapping') yang menyebabkan sudut sikat retak halus.</p>
  </details>
  <details>
  <summary><h3>E. Analisis pola keausan sikat bekas sebagai petunjuk kesehatan mesin</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan kondisi fisik sikat karbon yang baru dilepas sebagai alat diagnostik gratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan pola keausan miring, tepi pecah, berlubang (pitting), atau gosong pada sikat bekas.</p>
  <h4>Poin bahasan</h4><p>Arti permukaan sikat berlubang/terbakar (busur listrik, tekanan terlalu rendah, atau current hogging) [S2]; keausan runcing satu sisi/chisel edge (celah holder terlalu besar atau orientasi salah) [S4]; debu karbon kasar menempel (lingkungan berdebu atau permukaan komutator kasar) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Pola bekas pakai: Glossy rata (sehat), Pitted/Dull (percikan/arus besar), Chipped (getaran/high bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu susun sikat bekas berurutan berdasarkan nomor lengan dan posisi sebelum dibuang agar pola kerusakan per kutub dapat dianalisis.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membongkar sikat lama, teknisi melihat 3 sikat dari lengan negatif tampak berlubang kusam (dull/pitted) sementara 3 sikat positif mulus mengilap. Hal ini langsung menandakan ketidakseimbangan pembagian arus atau penyimpangan posisi netral yang perlu dicek sebelum sikat baru cepat habis lagi. Latihan: jelaskan arti jika satu sikat tampak aus jauh lebih pendek dari sikat lain di lengan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas daur ulang kimiawi limbah karbon sikat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15; melengkapi pengujian diagnostik Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuang sikat bekas ke tempat sampah tanpa mengamati kondisi muka kontaknya terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Diagnostik Pra- dan Pasca-Pemeliharaan Komutator</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas uji IR/PI jangkar, uji bar-to-bar drop-of-potential, pengukuran TIR, termografi inframerah, keseimbangan arus pigtail, dan laporan baseline pasca-overhaul.</p>
  <details>
  <summary><h3>A. Pengukuran tahanan isolasi (IR) dan indeks polarisasi (PI) komutator-jangkar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan uji isolasi sebelum dan sesudah pemeliharaan komutator untuk memastikan kebersihan debu karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indeks polarisasi PI dan mengevaluasi kelayakan isolasi komutator terhadap rangka poros.</p>
  <h4>Poin bahasan</h4><p>Pengujian megger 500 V/1.000 V khusus bagian jangkar-komutator terhadap poros [S5]; pengaruh besar debu karbon menumpuk pada V-ring terhadap penurunan drastis IR [S2]; kriteria aman pemulihan pasca-pembersihan [S6].</p>
  <h4>Definisi &amp; notasi</h4><p>IR = tahanan isolasi (Mohm); PI = R_10min / R_1min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas acuan umum tegangan rendah: IR minimum terkoreksi suhu minimal 10–100 Mohm (lebih baik lagi untuk keandalan tinggi), dan PI ≥ 2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum dibersihkan, komutator motor DC 440 V mencatat IR = 1,8 Mohm (R_1min) dan 2,1 Mohm (R_10min, PI = 1,17 — bahaya lembap/kotor). Setelah debu karbon pada V-ring dan riser dibersihkan serta dikeringkan, IR naik menjadi 85 Mohm dan PI = 2,6 (siap operasi). Latihan: sebutkan perbedaan nilai IR bila diukur dalam kondisi sikat terpasang vs sikat diangkat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rangkaian komutator-jangkar; uji isolasi belitan medan shunt mengikuti pedoman umum Buku 03.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang keamanan pra- dan pasca-perawatan di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan motor pasca-pencucian/pembersihan ketika nilai PI masih di bawah 1,5.</p>
  </details>
  <details>
  <summary><h3>B. Uji bar-to-bar drop-of-potential antar-segmen komutator</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan metode diagnostik paling efektif untuk menemukan riser retak, koil terbuka, atau hubung singkat antar-segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pengukuran jatuh tegangan tiap pasangan segmen bersebelahan dan memetakan hasilnya dalam grafik.</p>
  <h4>Poin bahasan</h4><p>Prosedur mengalirkan arus uji DC konstan rendah melalui dua titik sikat berseberangan lalu mengukur mV di antara setiap segmen berurutan [S6]; interpretasi lompatan tegangan tinggi (open/high-resistance joint) vs tegangan nol (shorted bars/copper drag) [S4]; perbandingan keliling penuh [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>V_bar_avg = rata-rata tegangan antar-segmen (mV); Deviasi izin umumnya ±5%–10%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji wajib setelah pembubutan dan undercutting untuk memastikan tidak ada jembatan tembaga yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada komutator 36 segmen dengan arus uji 8 A, rata-rata V_bar = 14,5 mV. Satu pasangan (segmen 22–23) membaca 0,8 mV (indikasi hubung singkat atau copper drag tertinggal di alur undercut!), sedangkan pasangan lainnya di kisaran 14,0–15,1 mV. Pembersihan alur 22–23 memulihkan bacaan menjadi 14,4 mV. Latihan: sebutkan apa arti pembacaan 180 mV pada satu pasangan segmen.</p>
  <h4>Batas Cakupan</h4><p>Pengujian dilakukan pada tegangan sangat rendah dengan sikat utama terangkat atau terisolasi.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi tuntasnya pekerjaan Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencatat nomor segmen yang sudah diukur sehingga terjadi salah pemetaan titik rusak.</p>
  </details>
  <details>
  <summary><h3>C. Uji kebulatan radial (TIR) dan pemetaan eksentrisitas dengan dial indicator</h3></summary>
  <p><strong>Catatan:</strong> Menstandarkan metode pengukuran geometris permukaan komutator menggunakan dial indicator magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat profil pembacaan dial indicator tiap 15°–30° keliling untuk membedakan lonjong dari high bar.</p>
  <h4>Poin bahasan</h4><p>Pemasangan dial indicator pada bagian rangka kokoh tegak lurus permukaan komutator [S5]; pemutaran poros perlahan dengan tangan minimal 2 putaran penuh [S2]; ambang batas TIR berdasarkan kecepatan putar [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>TIR = nilai maksimum dikurangi nilai minimum selama satu putaran penuh (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman cepat: motor di atas 1.800 rpm target TIR ≤ 0,025 mm; motor standar di bawah 1.800 rpm target TIR ≤ 0,050 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran 12 titik keliling pada komutator motor 1.200 rpm menghasilkan rentang dari -0,012 mm hingga +0,018 mm (TIR = 0,030 mm). Nilai ini berada di bawah batas 0,050 mm sehingga komutator dinyatakan masih memenuhi syarat kebulatan. Latihan: bagaimana membedakan hasil pembacaan dial indicator yang disebabkan poros bengkok vs permukaan komutator lonjong?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran mekanis selalu dilakukan dalam keadaan LOTO terkunci.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebelum keputusan pembubutan (Bab 11.E) dan verifikasi pasca-bubut (Bab 13.D).</p>
  <h4>Kesalahan umum</h4><p>Menempatkan ujung stylus dial indicator tepat di atas celah undercut sehingga jarum meloncat-loncat tiap segmen.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran profil termal dengan kamera inframerah (IR thermography)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan teknik inspeksi suhu tanpa kontak untuk mendeteksi hot-spot pada sikat, pigtail, dan riser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi emisivitas permukaan tembaga/karbon agar pembacaan suhu kamera IR akurat.</p>
  <h4>Poin bahasan</h4><p>Pentingnya kalibrasi emisivitas (tembaga mengilap emisivitas rendah sekitar 0,05–0,15, patina cokelat lebih tinggi sekitar 0,5–0,7, karbon sikat sekitar 0,85–0,95) [S5]; pendeteksian perbedaan suhu antar-lengan sikat atau satu pigtail memerah [S4]; perbandingan kondisi operasi beban serupa [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Delta T = selisih suhu antara sikat terpanas dan rata-rata sikat lain (°C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih suhu di atas 10–15 °C antar sikat paralel pada satu lengan menandakan ketidakseimbangan pembagian arus (current hogging).</p>
  <h4>Contoh &amp; latihan</h4><p>Inspeksi kamera termal pada motor DC 90 kW saat beban 80% menunjukkan 3 sikat negatif bersuhu 72–76 °C, sedangkan sikat ke-4 mencapai 104 °C beserta pigtail-nya yang menyala terang di gambar IR. Pemeriksaan menemukan sikat ke-4 menerima arus 60% lebih tinggi. Latihan: mengapa menembak permukaan tembaga baru yang mengilap dengan IR gun sering memberi angka palsu jauh terlalu rendah?</p>
  <h4>Batas Cakupan</h4><p>Pengambilan gambar termal dilakukan dari jarak aman dengan pelindung busur api.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengukuran arus pigtail Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Membaca angka IR gun pada tembaga mengilap memakai emisivitas default 0,95 lalu menyimpulkan komutator dingin.</p>
  </details>
  <details>
  <summary><h3>E. Uji keseimbangan arus pigtail menggunakan tang ampere DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode aman memeriksa apakah seluruh sikat paralel berbagi arus secara merata saat motor beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung deviasi persen tiap arus pigtail untuk mengidentifikasi sikat yang kelebihan atau kekurangan beban.</p>
  <h4>Poin bahasan</h4><p>Penggunaan clamp meter DC (Hall-effect) skala rendah-menengah pada masing-masing kabel pigtail [S2]; kehati-hatian agar penjepit tidak menyentuh bagian bertegangan lain atau komponen berputar [S4]; evaluasi korelasi antara arus pigtail dan tekanan pegas [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>I_avg = I_total_lengan / jumlah sikat paralel; %dev = |I_i - I_avg| / I_avg × 100%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas penerimaan sehat: deviasi arus antar-sikat pada satu lengan maksimal ±15%–20%.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan sikat negatif berarus 210 A dengan 6 sikat paralel (I_avg = 35 A) terbaca: 33 A, 36 A, 38 A, 34 A, 35 A, dan 34 A. Deviasi maksimum hanya +8,6% (sangat sehat). Sebaliknya bila dua sikat terbaca 48 A dan 22 A (deviasi ±37,1%), perlu segera memeriksa tekanan pegas dan kebersihan holder. Latihan: sebutkan syarat keselamatan utama sebelum membuka jendela inspeksi untuk pengukuran clamp meter.</p>
  <h4>Batas Cakupan</h4><p>Hanya dilakukan oleh teknisi terlatih dengan APD tahan busur api (arc-flash).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi keseragaman mekanis Bab 6 dan Bab 7 dalam kondisi dinamis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tang ampere AC biasa untuk mengukur arus pigtail DC sehingga selalu membaca nol.</p>
  </details>
  <details>
  <summary><h3>F. Uji beban bertahap pasca-overhaul dan laporan kelulusan (baseline report)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh data uji pasca-pemeliharaan ke dalam satu laporan dasar (baseline) untuk acuan pemantauan mendatang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan data awal (baseline) IR, TIR, V_bar, tekanan pegas, suhu, dan grade percikan untuk persetujuan operasi penuh.</p>
  <h4>Poin bahasan</h4><p>Penyusunan lembar laporan pemeliharaan terpadu (baseline datasheet) [S5]; pencatatan grade percikan pada 25%, 50%, 75%, dan 100% beban selama fase commissioning [S2]; arsip riwayat diameter komutator setelah pembubutan [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Baseline report = dokumen acuan perbandingan seluruh inspeksi preventif berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor dinyatakan lulus kembali ke produksi bila seluruh parameter uji berada dalam batas toleransi dan grade percikan maksimal Grade 1½ pada beban 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah overhaul lengkap (bubut + undercut + set sikat baru), laporan baseline mencatat: D_now = 242,4 mm, TIR = 0,016 mm, IR = 110 Mohm (PI = 2,7), tekanan 18,2–19,4 kPa, V_bar seragam ±3%, suhu 78 °C, dan percikan Grade 1¼ di beban penuh. Latihan: sebutkan 3 manfaat menyimpan laporan baseline ini untuk 2 tahun ke depan.</p>
  <h4>Batas Cakupan</h4><p>Format dokumen dapat disesuaikan dengan sistem manajemen perawatan pabrik masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16; menjadi masukan data historis bagi jadwal preventif Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melepas motor kembali ke produksi tanpa mencatat diameter akhir komutator maupun nilai baseline awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengaruh Lingkungan Operasi (Kelembapan, Kontaminan, Ketinggian)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas udara kering/dataran tinggi, kelembapan tinggi/kondensasi, debu industri, uap kimia/minyak/garam, dan dampak getaran tinggi.</p>
  <details>
  <summary><h3>A. Pengaruh udara sangat kering dan operasi di ketinggian (altitude)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek kelembapan absolut rendah dan kerapatan udara tipis terhadap keausan sikat dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perlunya sikat aditif film-forming atau penurunan beban (derating) pada instalasi dataran tinggi.</p>
  <h4>Poin bahasan</h4><p>Fenomena rapid dusting pada RH/AH rendah atau ketinggian di atas 1.500 m dpl [S2]; penurunan kerapatan udara pendingin yang menaikkan suhu komutator [S3]; penggunaan sikat elektrografit ber-impregnasi khusus (treated brush) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>h = elevasi lokasi (m dpl); AH = kelembapan absolut (g/m³).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada elevasi di atas 1.000 m dpl, periksa kurva derating pendinginan IEC 60034-1 serta pantau ketat laju keausan sikat (mm/1.000 jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 37 kW dipasang di fasilitas pertambangan elevasi 2.400 m dpl dengan suhu malam 6 °C dan AH = 1,2 g/m³. Sikat standar habis dalam 180 jam (dusting ekstrem). Beralih ke grade elektrografit ber-impregnasi aditif pembuat patina meningkatkan umur sikat di atas 4.000 jam. Latihan: sebutkan 2 dampak udara tipis dataran tinggi pada motor DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain kabin bertekanan khusus pesawat atau ruang hampa.</p>
  <h4>Keterkaitan</h4><p>Memperdalam bahasan kelembapan dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kualitas pabrik sikat standar saat dipasang di lingkungan gurun atau dataran tinggi tanpa menguji AH.</p>
  </details>
  <details>
  <summary><h3>B. Kelembapan tinggi, kondensasi, dan risiko flashover pasca-diam lama</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan langkah pengamanan komutator motor DC yang berada di daerah tropis lembap atau jarang beroperasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pencegahan kondensasi menggunakan space heater dan uji IR wajib sebelum penyalaan ulang.</p>
  <h4>Poin bahasan</h4><p>Penyerapan uap air oleh debu karbon di celah mika dan V-ring yang menjatuhkan tahanan isolasi [S5]; peran space heater anti-kondensasi saat motor standby [S2]; prosedur pengeringan terkendali (baking/lamp heating) bila IR turun di bawah ambang aman [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>T_dew = suhu titik embun (°C); P_heater = daya pemanas ruang anti-kondensasi (W).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga suhu internal motor diam minimal 3–5 °C di atas suhu titik embun udara sekitar memakai space heater.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC cadangan pompa air bersih diam selama 3 minggu di musim hujan (RH 92%). Uji megger menunjukkan IR turun ke 0,8 Mohm akibat kondensasi pada debu karbon celah mika. Setelah dibersihkan dan dipanaskan memakai lampu pijar/heater semalaman hingga suhu 55 °C, IR pulih ke 65 Mohm dan aman dinyalakan. Latihan: mengapa space heater selalu aktif saat motor mati dan dimatikan saat motor berjalan?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain isolasi tahan air penuh (submersible).</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengujian IR/PI di Bab 16.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalakan motor DC yang sudah lama terendam udara lembap tanpa memeriksa nilai IR terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>C. Kontaminasi debu industri: semen, karbon hitam, tekstil, dan logam</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bahaya partikel padat konduktif maupun abrasif yang masuk bersama udara pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih proteksi saringan udara (enclosure IP & filter) yang sesuai dengan jenis debu lokasi pabrik.</p>
  <h4>Poin bahasan</h4><p>Debu abrasif (semen, silika) memicu threading cepat pada tembaga [S2]; debu konduktif (karbon hitam, serbuk besi) memicu tracking isolasi dan ring-fire [S4]; serat tekstil menyumbat ventilasi dan mengganjal sikat [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>IP = kode ingress protection (misal IP23 berfilter, IP54 tertutup total).</p>
  <h4>Rumus &amp; prosedur</h4><p>Motor di lingkungan berdebu berat sebaiknya memakai pendinginan tertutup udara-ke-udara (IC410/IC411) atau suplai udara bersih terfilter positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC terbuka IP23 di gudang semen mengalami threading sedalam 0,25 mm dan ring-fire dua kali dalam setahun. Pemasangan ducting udara pendingin terfilter halus bertekanan positif menghilangkan debu semen dan meniadakan insiden flashover selama 2 tahun berikutnya. Latihan: sebutkan perbedaan kerusakan antara debu silika dan debu serbuk besi pada komutator.</p>
  <h4>Batas Cakupan</h4><p>Perancangan saluran HVAC pabrik berada di luar cakupan kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10.E dengan solusi proteksi fisik lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat lubang ventilasi motor terbuka (IP23) dengan kain atau plastik untuk mencegah debu (memicu overheat!).</p>
  </details>
  <details>
  <summary><h3>D. Lingkungan uap minyak, bahan kimia korosif, dan kabut garam laut</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek jangka panjang uap oli, gas H₂S/SO₂, amonia, dan semprotan garam terhadap tembaga serta sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan tindakan mitigasi pemilihan sikat khusus dan peningkatan frekuensi inspeksi pada lingkungan korosif.</p>
  <h4>Poin bahasan</h4><p>Kabut minyak merusak struktur patina dan membentuk lumpur konduktif di celah mika [S2]; gas sulfur/klorin menimbulkan kerak gelap tebal korosif dan meningkatkan jatuh tegangan [S3]; penggunaan sikat beraksi poles ringan (mildly abrasive) serta pembersihan rutin [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>H₂S = hidrogen sulfida; SO₂ = sulfur dioksida; NaCl = garam laut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi visual diperpendek menjadi mingguan atau dua mingguan di lingkungan pabrik kimia atau anjungan lepas pantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC pada kapal keruk laut mengalami patina kehitaman lengket akibat kabut garam dan uap solar. Penambahan filter oil-mist serta penggantian ke grade sikat polishing ringan mencegah penumpukan kerak lengket tanpa merusak tembaga. Latihan: mengapa kabut minyak yang menempel pada komutator tidak boleh dibiarkan bercampur debu karbon?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klasifikasi area berbahaya gas mudah terbakar (explosion-proof / Ex-d).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4.F pada konteks operasi jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelumas semprot di dekat motor DC berventilasi terbuka saat mesin menyala.</p>
  </details>
  <details>
  <summary><h3>E. Pertimbangan pemasangan motor DC di area bergetar tinggi</h3></summary>
  <p><strong>Catatan:</strong> Meninjau pengaruh getaran struktural dari mesin tetangga terhadap keandalan kontak sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi tanda getaran eksternal pada komutator dan memitigasi dampaknya memakai split brush atau peredam.</p>
  <h4>Poin bahasan</h4><p>Getaran berlebih memicu brush bouncing, chipping tepi sikat, dan keausan kotak holder (bell-mouthing) [S2]; perbedaan getaran sendiri (eksentrisitas komutator) vs getaran luar (fondasi/mesin tetangga) [S4]; manfaat pemakaian constant-force spring dan split brush [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>v_rms = kecepatan getaran rangka (mm/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika getaran rangka melebihi batas standar instalasi (misal di atas 4,5 mm/s RMS untuk motor kecil-menengah), periksa fondasi dan kopling.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC penggerak crusher batu mengalami patah sudut sikat setiap 2 bulan meskipun TIR komutator sangat bulat (0,015 mm). Pengukuran getaran rangka menunjukkan 7,2 mm/s akibat baut fondasi kendor. Pengencangan fondasi dan penggunaan split brush bertop-pad karet memutus siklus patah sikat. Latihan: sebutkan 2 perubahan yang dapat membantu sikat bertahan di lingkungan bergetar.</p>
  <h4>Batas Cakupan</h4><p>Diagnosis dan perbaikan elemen mesin penggerak (poros, kopling, bearing) merujuk ke Bidang 02 Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17; mengantar ke prosedur keselamatan kerja Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menambah kekuatan pegas secara berlebihan untuk mengatasi getaran eksternal yang tidak pernah diperbaiki.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Keselamatan Kerja (LOTO, Debu Karbon, Bahaya Busur Api)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur LOTO ganda, keselamatan inspeksi hidup dan arc-flash, manajemen debu karbon/mika, bahaya titik jepit mekanis, serta tanggap darurat ring-fire.</p>
  <details>
  <summary><h3>A. Prosedur Lockout/Tagout (LOTO) ganda sebelum membuka ruang komutator</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan langkah isolasi energi mutlak agar teknisi aman dari sengatan listrik dan putaran mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan 6 langkah LOTO standar termasuk pemutusan sumber eksitasi medan terpisah.</p>
  <h4>Poin bahasan</h4><p>Isolasi sumber jangkar DAN sumber medan terpisah secara fisik [S5]; verifikasi nol tegangan (test-before-touch) pada terminal sikat menggunakan multimeter terkalibrasi [S6]; penguncian mekanis poros bila terdapat beban gravitasi/derek [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO = lockout/tagout; Zero Energy State = kondisi nol energi listrik, mekanis, dan tersimpan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan aman: (1) Informasikan operator, (2) Matikan motor, (3) Isolasi pemutus jangkar & medan, (4) Pasang gembok/label, (5) Verifikasi nol tegangan, (6) Amankan poros dari putaran liar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat perawatan derek DC, teknisi mengunci MCB jangkar namun lupa mematikan catu daya blower pendingin dan rem pelepas serta medan terpisah. Akibatnya masih ada 220 VDC pada terminal F1–F2 di dalam rumah komutator. Verifikasi nol tegangan di seluruh terminal wajib sebelum menyentuh komponen dalam. Latihan: sebutkan 3 sumber energi tersimpan atau ganda pada sistem motor DC.</p>
  <h4>Batas Cakupan</h4><p>Prosedur K3 lengkap mengikuti kebijakan keselamatan kerja perusahaan dan regulasi nasional.</p>
  <h4>Keterkaitan</h4><p>Wajib dijalankan sebelum seluruh aktivitas pemeliharaan Bab 12–16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan tombol Stop darurat (E-stop) pada panel kendali tanpa menggembok pemutus daya utama.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan observasi hidup (live inspection) dan bahaya arc-flash</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan aturan ketat ketika pengamatan tingkat percikan atau pengukuran clamp meter harus dilakukan saat motor menyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak aman, APD tahan busur api, dan larangan mengenakan aksesori konduktif.</p>
  <h4>Poin bahasan</h4><p>Risiko kilatan busur api (arc-flash) saat terjadi ring-fire atau tersentuh alat logam [S5]; kewajiban APD (face shield tahan busur, sarung tangan isolasi, pakaian katun tahan api/FR) [S4]; larangan cincin, jam tangan, kalung, atau dasi longgar di dekat poros berputar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>APD = alat pelindung diri; FR = flame resistant; arc-flash boundary = batas jarak aman kilatan busur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Live inspection hanya boleh dilakukan melalui penutup transparan atau oleh personel berwenang dengan sistem pengawasan dua orang (buddy system).</p>
  <h4>Contoh &amp; latihan</h4><p>Teknisi yang mengukur arus pigtail menggunakan multimeter dengan sarung tangan kain biasa secara tidak sengaja menyentuhkan probe ke stud rangka; terjadi kilatan busur api kecil yang membakar tangan. Penggunaan sarung tangan isolasi ber-rating dan kacamata pelindung mencegah cedera fatal. Latihan: sebutkan 4 benda pribadi yang wajib dilepas sebelum bekerja dekat motor DC berputar.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan energi insiden arc-flash penuh (cal/cm²) merujuk pada standar NFPA 70E/IEEE 1584.</p>
  <h4>Keterkaitan</h4><p>Melengkapi protokol keselamatan pada pengukuran dinamis Bab 16.D–E.</p>
  <h4>Kesalahan umum</h4><p>Membuka lebar penutup komutator tanpa APD saat mengamati motor DC 440 V berbeban puncak.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen risiko debu karbon dan debu mika selama pembersihan</h3></summary>
  <p><strong>Catatan:</strong> Melindungi saluran pernapasan dan mata teknisi dari partikel halus karbon, tembaga, dan silikat mika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alat pelindung pernapasan yang tepat serta metode pembersihan basah/vakum HEPA dibanding peniupan kering.</p>
  <h4>Poin bahasan</h4><p>Bahaya iritasi mata dan paru-paru akibat debu halus mika (silikat) dan karbon saat pengamplasan atau undercutting [S1]; penggunaan masker respirator N95/P100 dan kacamata tertutup (goggles) [S5]; larangan meniup debu dengan kompresor terbuka yang menyebarkan partikel ke seluruh ruang kerja [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>HEPA = high-efficiency particulate air filter; N95/P100 = tingkat filtrasi masker debu halus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh aktivitas pengamplasan dan undercutting mika wajib dilengkapi vakum penangkap debu lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat melakukan undercutting mika di bengkel tertutup tanpa masker dan vakum, debu mika putih beterbangan selama 2 jam menyebabkan iritasi tenggorokan dan mata. Penggunaan masker N95, goggles rapat, serta selang vakum tepat di sebelah mata pisau menghilangkan paparan debu secara tuntas. Latihan: sebutkan alasan mengapa kompresor angin tidak disarankan untuk membersihkan debu mika.</p>
  <h4>Batas Cakupan</h4><p>Penanganan limbah berbahaya (jika motor lama mengandung komponen asbes) wajib mengikuti aturan K3 khusus setempat.</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan pekerjaan pembersihan Bab 12 dan pemotongan mika Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan masker bedah tipis biasa atau bekerja tanpa pelindung mata saat memotong mika.</p>
  </details>
  <details>
  <summary><h3>D. Bahaya mekanis titik jepit (nip point) dan alat kerja di sekitar rotor</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kecelakaan tangan terjepit atau perkakas terlempar oleh komutator yang berputar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan tata letak perkakas (tool control) agar tidak ada baut, kunci pas, atau kain tertinggal di dalam motor.</p>
  <h4>Poin bahasan</h4><p>Bahaya tertariknya kain lap, kabel probe, atau sarung tangan berjumbai ke dalam celah komutator berputar [S2]; keharusan menghitung ulang seluruh alat kerja (tool inventory) sebelum menutup cover motor [S5]; larangan memakai hand stone saat mesin berjalan kencang tanpa dudukan kaku [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Nip point = titik jepit antara permukaan berputar dan dudukan statis holder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi penutupan akhir: pastikan nol baut, ring, sikat bekas, atau kertas pasir tertinggal di dalam rumah sikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah mengganti sikat, satu buah ring pengunci M6 jatuh ke bawah riser tanpa disadari. Ketika motor dinyalakan, ring tersebut menghantam sela mika dan menggores keliling 3 segmen tembaga hingga memerlukan pembubutan ulang. Inventarisasi alat sebelum dan sesudah kerja mencegah insiden ini. Latihan: mengapa kain lap tidak boleh dipegang longgar di dekat poros berputar?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tata cara pengangkatan derek (rigging) bodi motor berat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi disiplin kerja aman selama Bab 12–15.</p>
  <h4>Kesalahan umum</h4><p>Meletakkan obeng dan baut longgar di atas rangka motor terbuka yang sedang bergetar.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur tanggap darurat saat terjadi ring-fire atau asap di ruang komutator</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tindakan cepat terukur apabila timbul kebakaran listrik atau flashover selama operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis alat pemadam api ringan (APAR) yang aman untuk peralatan listrik bertegangan.</p>
  <h4>Poin bahasan</h4><p>Langkah darurat: tekan E-stop / trip pemutus utama dari jarak aman → tunggu berhenti → inspeksi kebakaran → padamkan memakai APAR CO₂ (bukan air atau busa!) [S5]; keunggulan CO₂ yang tidak meninggalkan residu bubuk konduktif/abrasif di celah mika dibanding dry chemical ABC [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>CO₂ = karbon dioksida (APAR bersih kelas C/listrik); E-stop = emergency stop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dilarang keras menyiramkan air pada kebakaran motor DC; hindari bubuk ABC jika APAR CO₂ tersedia karena bubuk memperparah kerusakan isolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat uji beban penuh terjadi ring-fire disertai asap tebal dari jendela komutator. Operator segera memutus MCCB utama dari panel jauh sehingga busur padam dalam hitungan detik, lalu menyiapkan APAR CO₂ sambil menunggu rotor berhenti total sebelum memeriksa kerusakan. Latihan: mengapa APAR CO₂ lebih disarankan daripada bubuk kimia kering untuk motor DC?</p>
  <h4>Batas Cakupan</h4><p>Evakuasi gedung mengikuti rencana tanggap darurat fasilitas pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18; mengantar ke jadwal preventif Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Berusaha membuka penutup komutator dengan tangan kosong tepat saat api ring-fire masih menyala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Jadwal Pemeliharaan Preventif dan Prediktif Berbasis Kondisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas matriks jadwal PM, pemantauan tren PdM dengan zona hijau/kuning/merah, lembar riwayat aset, analisis keekonomian, dan koordinasi shutdown.</p>
  <details>
  <summary><h3>A. Matriks jadwal pemeliharaan preventif (harian, mingguan, bulanan, tahunan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kalender inspeksi terstruktur berbasis jam operasi untuk menjaga keandalan motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan daftar tugas spesifik pada masing-masing interval inspeksi tanpa mengganggu produksi.</p>
  <h4>Poin bahasan</h4><p>Tugas harian/mingguan (observasi visual bunyi, bau, suhu rangka, grade percikan melalui jendela) [S5]; bulanan/kuartalan (pembersihan vakum debu karbon, cek panjang sikat, cek IR singkat, suhu kamera termal) [S2]; tahunan/overhaul (spring scale, uji TIR, uji bar-to-bar, cek isolasi stud, evaluasi patina dan undercut) [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>PM = preventive maintenance; interval dalam jam operasi atau kalender.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan frekuensi inspeksi lebih rapat (2× lebih sering) untuk motor kritis, beban kejut, atau lingkungan berdebu berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 110 kW yang beroperasi 24 jam/hari dijadwalkan: cek visual & suhu mingguan (5 menit, tanpa stop), pembersihan vakum & ukur sisa sikat tiap 2 bulan (2 jam stop), serta uji lengkap spring scale/TIR/PI setiap tahun saat shutdown pabrik. Latihan: susun 4 tugas inspeksi kuartalan khusus bagian komutator-sikat.</p>
  <h4>Batas Cakupan</h4><p>Jadwal dapat disesuaikan mengikuti histori kegagalan masing-masing aset (RCM).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh metode pemeriksaan dari Bab 4–16 ke dalam program rutin.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan inspeksi tahunan tanpa pernah memantau panjang sikat atau kebersihan debu bulanan.</p>
  </details>
  <details>
  <summary><h3>B. Pemantauan berbasis kondisi (PdM): tren IR, suhu, percikan, dan laju aus</h3></summary>
  <p><strong>Catatan:</strong> Beralih dari perawatan berbasis waktu kaku menuju deteksi dini degradasi menggunakan grafik tren parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ambang batas peringatan (warning) dan ambang batas bahaya (alarm) untuk tiap parameter utama.</p>
  <h4>Poin bahasan</h4><p>Penetapan batas hijau/kuning/merah untuk laju keausan sikat (mm/1.000 jam), nilai IR (Mohm), deviasi suhu sikat (°C), TIR (mm), dan grade percikan [S5]; tindakan korektif proaktif saat grafik memasuki zona kuning [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Warning = ambang perencanaan perbaikan; Alarm = ambang penghentian segera.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh ambang: grade percikan hijau (1–1½), kuning (2–2½), merah (≥ 3); deviasi arus pigtail hijau (≤ 15%), kuning (16%–25%), merah (> 25%).</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik tren motor ekstruder menunjukkan laju keausan sikat naik mendadak dari 1,2 mm/1.000 jam menjadi 3,8 mm/1.000 jam dalam dua siklus pemantauan. Status berubah ke zona kuning sehingga tim merencanakan pengecekan kelembapan dan tekanan pegas sebelum motor berhenti mendadak. Latihan: tetapkan ambang hijau, kuning, dan merah untuk nilai TIR motor 1.500 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak analitik IoT berbasis cloud.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan sistem pencatatan Bab 9.D dan laporan baseline Bab 16.F.</p>
  <h4>Kesalahan umum</h4><p>Mencatat data pengukuran di kertas logbook tanpa pernah membandingkannya dengan pembacaan bulan sebelumnya.</p>
  </details>
  <details>
  <summary><h3>C. Desain formulir checklist lapangan dan lembar riwayat komutator</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur data pencatatan yang ringkas, seragam, dan mudah dibaca antar-shift teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kolom data wajib untuk memantau sisa ketebalan tembaga dan riwayat penggantian sikat.</p>
  <h4>Poin bahasan</h4><p>Elemen wajib formulir riwayat mesin: nomor aset, D_orig & D_min, riwayat pembubutan (tanggal & D_now), grade & ukuran sikat, nilai IR/PI terkoreksi suhu, hasil spring scale per lengan, serta tanda tangan verifikasi [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Logbook aset = rekam jejak kesehatan permanen setiap motor DC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap tindakan pembubutan, penggantian sikat, atau perubahan grade wajib dicatat tanggal dan diameternya.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika motor DC 55 kW direncanakan untuk dibubut karena grooving, lembar riwayat langsung menampilkan data bahwa 4 tahun lalu diameternya sudah tinggal 190,2 mm sementara D_min adalah 188,0 mm. Tim bisa langsung menyiapkan anggaran rekondisi komutator sebelum shutdown tiba. Latihan: sebutkan 5 kolom terpenting dalam lembar inspeksi bulanan sikat.</p>
  <h4>Batas Cakupan</h4><p>Format dapat berupa buku cetak maupun spreadsheet CMMS.</p>
  <h4>Keterkaitan</h4><p>Mendukung tata kelola manajemen aset jangka panjang di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan ingatan lisan teknisi senior tanpa mendokumentasikan riwayat diameter dan grade sikat.</p>
  </details>
  <details>
  <summary><h3>D. Analisis keekonomian preventif: biaya PM vs kerugian downtime mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan nilai finansial program pemeliharaan preventif komutator dibanding pendekatan run-to-failure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perbandingan biaya tahunan perawatan terencana terhadap potensi kerugian produksi akibat ring-fire.</p>
  <h4>Poin bahasan</h4><p>Komponen biaya preventif (vakum, sikat, inspeksi IR/termal) vs biaya kegagalan mendadak (downtime lini produksi, pembubutan darurat, kerusakan riser/holder, lembur teknisi) [S4]; konsep payback period program perawatan [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Cost_PM = biaya tahunan preventif; Cost_fail = estimasi biaya kegagalan × probabilitas kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio penghematan = (Cost_fail_terhindar - Cost_PM) / Cost_PM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik kertas mencatat nilai kehilangan produksi Rp25 juta/jam saat motor penggulung berhenti mendadak. Satu insiden ring-fire memicu downtime 12 jam (Rp300 juta) ditambah perbaikan Rp45 juta. Sebaliknya, program inspeksi preventif dan penggantian sikat terencana hanya berbiaya Rp18 juta/tahun. Latihan: hitung rasio penghematan bila program PM mencegah 1 insiden setiap 2 tahun.</p>
  <h4>Batas Cakupan</h4><p>Angka finansial bersifat ilustratif sesuai skala industri.</p>
  <h4>Keterkaitan</h4><p>Memperkuat justifikasi bisnis program preventif Bab 19.A–B.</p>
  <h4>Kesalahan umum</h4><p>Memotong anggaran inspeksi preventif motor DC kritis demi penghematan jangka pendek.</p>
  </details>
  <details>
  <summary><h3>E. Koordinasi jadwal perbaikan lintas tim (listrik, mekanik, dan produksi)</h3></summary>
  <p><strong>Catatan:</strong> Mengoptimalkan waktu henti terencana agar pekerjaan komutator selaras dengan tugas mekanis lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan kerja kritis (critical path) saat jendela shutdown pabrik terbatas.</p>
  <h4>Poin bahasan</h4><p>Sinkronisasi pembubutan/undercutting dengan pemeriksaan alignment kopling dan pembersihan panel daya [S5]; penyiapan suku cadang lengkap (sikat, pegas, sandpaper non-konduktif, mata undercut) sebelum shutdown dimulai [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kitting = penyiapan seluruh suku cadang dan perkakas dalam satu paket sebelum pekerjaan dimulai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketersediaan minimal 100% suku cadang habis pakai 2 minggu sebelum jadwal shutdown.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jendela shutdown 16 jam, tim melakukan kitting H-7. Saat motor mati: jam 0–1 LOTO & bongkar penutup, jam 1–3 inspeksi/vakum & cek TIR, jam 3–9 penggantian sikat/seating & pegas, jam 9–11 uji IR/PI, jam 11–16 run-in bertahap hingga siap produksi. Latihan: sebutkan 3 item penting yang wajib disiapkan dalam paket kitting sebelum overhaul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perangkat lunak manajemen proyek seperti Gantt chart penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19; mengantar ke troubleshooting terpadu Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memulai pembongkaran motor saat shutdown sebelum memastikan stok sikat cadangan benar-benar sesuai ukuran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Troubleshooting Terpadu Komutator dan Sikat di Industri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas panduan pemecahan masalah berbasis gejala: rapid brush wear, suhu berlebih, bunyi decit/chattering, ketidaksimetrisan satu lengan sikat, dan IR anjlok berulang.</p>
  <details>
  <summary><h3>A. Troubleshooting gejala: sikat cepat habis ekstrem (rapid brush wear)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur investigasi ketika umur sikat karbon anjlok jauh di bawah laju normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab keausan abrasif kering, kontaminasi kimia (silikon), tekanan salah, atau arus berlebih.</p>
  <h4>Poin bahasan</h4><p>Alur diagnosis sistematis: cek AH/kelembapan udara (dusting), cek sumber uap silikon/gas kimia, periksa kekasaran permukaan komutator & high mica, verifikasi tekanan pegas, cek current hogging pigtail, dan periksa kesesuaian grade sikat [S2]; tindakan perbaikan terarah [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>w_rate = laju keausan normal (0,5–2,0 mm/1.000 jam); bila melebihi 4 mm/1.000 jam masuk kategori ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang: bandingkan kehalusan permukaan tembaga dan pola debu (kering berbulu vs hitam kasar) sebelum mengganti sikat.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 45 kW menghabiskan satu set sikat 30 mm hanya dalam 3 minggu (normal 12 bulan). Inspeksi menunjukkan komutator berdebu halus kering, tidak ada bunga api besar, namun suhu udara masuk sangat kering (RH 14%) akibat saluran pemanas terdekat. Memindahkan intake udara menyelesaikan masalah. Latihan: sebutkan 3 kemungkinan penyebab jika sikat hanya cepat habis di satu kutub saja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji laboratorium bahan kimia sikat.</p>
  <h4>Keterkaitan</h4><p>Mengawali bab kasus troubleshooting terpadu.</p>
  <h4>Kesalahan umum</h4><p>Mengganti terus-menerus sikat yang cepat habis dengan sikat yang lebih keras tanpa mencari akar penyebabnya.</p>
  </details>
  <details>
  <summary><h3>B. Troubleshooting gejala: suhu komutator dan sikat terlalu panas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis seluruh faktor listrik dan mekanis yang mendorong temperatur permukaan melampaui batas aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan panas akibat arus beban/sparking dari panas gesekan mekanis atau sumbatan pendinginan.</p>
  <h4>Poin bahasan</h4><p>Checklist panas berlebih: arus lebih kontinu, sikat terlalu ketat/tekanan terlalu tinggi, grade sikat salah (gesekan tinggi), kipas/filter udara tersumbat, bunga api Grade 3+, atau kegagalan kontak solder riser [S4]; pengukuran menggunakan IR thermography dan clamp meter [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>T_comm > 110 °C menandakan kondisi peringatan tinggi untuk mayoritas motor DC industri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan suhu saat tanpa beban (mendeteksi gesekan/ventilasi) vs saat beban penuh (mendeteksi rugi listrik I²R dan sparking).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 30 kW mencapai suhu komutator 122 °C walaupun arus beban hanya 70% nominal. Uji tanpa beban menunjukkan suhu tetap naik ke 98 °C! Ini membuktikan masalah bukan arus berlebih melainkan kombinasi filter udara tersumbat dan tekanan pegas disetel terlalu tinggi (32 kPa). Latihan: sebutkan 2 penyebab panas berlebih yang hanya muncul pada beban tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas panas berlebih akibat bantalan aus (Bidang 02 Teknik Mesin).</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 5.C ke dalam alur pemecahan masalah lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyiram atau mengarahkan kipas rumah tangga langsung ke komutator tanpa mengatasi penyebab utama panasnya.</p>
  </details>
  <details>
  <summary><h3>C. Troubleshooting gejala: bunyi berisik, mendecit, atau chattering sikat</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi sumber suara tidak normal yang sering menjadi gejala awal sebelum kerusakan berat muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bunyi desis kering, bunyi ketukan mekanis (high bar), dan bunyi teriakan decit (low load screeching).</p>
  <h4>Poin bahasan</h4><p>Bunyi teriakan/decit nyaring (squealing): khas beban terlalu ringan (J_b rendah), kelembapan rendah, atau koefisien gesek naik [S2]; bunyi klik/ketukan periodik: high bar, flat spot, atau sikat goyang di holder aus [S4]; bunyi desis kasar: permukaan kasar atau serpihan mika [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji akustik: ubah kecepatan atau arus ringan sesaat untuk melihat apakah bunyi berubah seiring beban atau RPM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gejala bunyi squealing yang langsung hilang saat arus dinaikkan atau sikat ditekan sedikit menandakan masalah film oksida tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC di ruang pompa bersih mengeluarkan bunyi decit keras setiap pagi saat beroperasi pada arus 15% nominal. Begitu beban naik ke 60%, bunyi hilang sepenuhnya. Diagnosis menunjukkan sikat mengalami stick-slip friction akibat rapat arus terlalu rendah; mengganti ke grade sikat polishing/de-brushing simetris menghentikan bunyi. Latihan: bedakan penyebab bunyi ketukan teratur vs bunyi decit bernada tinggi.</p>
  <h4>Batas Cakupan</h4><p>Observasi bunyi selalu dilakukan pada jarak aman tanpa menempelkan alat logam ke motor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi indra pengamatan visual (Bab 9) dengan indra pendengaran.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan pelumas oli atau WD-40 untuk menghilangkan bunyi decit sikat!</p>
  </details>
  <details>
  <summary><h3>D. Troubleshooting gejala: satu lengan sikat memercik jauh lebih berat</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri penyebab ketidaksimetrisan percikan yang hanya terfokus pada satu kutub atau satu dudukan sikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan pemeriksaan terisolasi pada jarak sudut lengan, celah kotak, pegas, dan polaritas kutub bantu.</p>
  <h4>Poin bahasan</h4><p>Faktor utama ketidaksimetrisan satu lengan: baut rocker/lengan bergeser (angular spacing salah), stud isolasi retak, satu set sikat salah grade, selisih tekanan pegas, atau satu koil kutub utama/interpole lemah (turn-to-turn short) [S4]; metode tukar silang komponen sederhana untuk isolasi masalah [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan antar-lengan: periksa jarak keliling C/P, suhu termal, dan arus total tiap lengan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pengujian sistematis dari mudah ke sulit: tekanan & drop test → spacing sudut → grade sikat → tahanan kumparan kutub.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada motor 4-kutub, hanya lengan #2 (positif) yang memercik Grade 3½ sementara tiga lengan lain bersih (Grade 1¼). Pengukuran pita kertas menunjukkan lengan #2 bergeser 5 mm dari posisi simetris 90° akibat baut pengunci bracket kendor. Penyetelan ulang posisi langsung memulihkan komutasi merata. Latihan: sebutkan 2 penyebab mengapa hanya satu sikat tunggal di dalam satu lengan yang membara.</p>
  <h4>Batas Cakupan</h4><p>Pengujian belitan kutub hubung singkat mendalam dilakukan di bengkel mesin listrik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7, Bab 8.A, dan Bab 10 dalam kasus terisolasi.</p>
  <h4>Kesalahan umum</h4><p>Membubut seluruh permukaan komutator padahal masalahnya hanya satu lengan sikat yang bergeser sudutnya.</p>
  </details>
  <details>
  <summary><h3>E. Troubleshooting gejala: nilai tahanan isolasi (IR) anjlok berulang kali</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi jalur kebocoran arus ke ground yang khas terjadi di area komutator motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pemisahan uji isolasi (isolation splitting) antara jangkar-komutator, brush stud, dan medan.</p>
  <h4>Poin bahasan</h4><p>Langkah isolation splitting: angkat seluruh sikat dari komutator lalu ukur IR jangkar sendiri, IR stud holder sendiri, dan IR belitan medan sendiri [S5]; penyebab klasik tracking karbon pada V-ring atau bushing isolasi retak [S4]; pencegahan jangka panjang memakai perisai debu & pembersihan rutin [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>IR_split = pemisahan cabang rangkaian untuk melokalisasi komponen penurun isolasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika IR keseluruhan rendah tetapi naik drastis saat sikat diangkat, lokasi kebocoran dipastikan berada pada sisi brush holder/stud atau kabel daya, bukan pada jangkar!</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 440 V mengalami IR rendah 0,5 Mohm. Teknisi mengangkat seluruh sikat dan mengukur ulang: IR jangkar ke poros ternyata 120 Mohm (sangat sehat!), sedangkan IR jalur stud holder ke rangka hanya 0,6 Mohm akibat kerak karbon lembap di belakang keramik isolator. Latihan: tuliskan 3 langkah isolation splitting saat IR motor DC turun mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian hi-pot tegangan tinggi destruktif.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 20; menyiapkan pemahaman untuk studi kasus pemulihan menyeluruh Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengirim jangkar ke bengkel rewind tanpa melakukan pemisahan uji IR sikat terangkat terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Studi Kasus Pemulihan Komutator dan Manajemen Suku Cadang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua studi kasus nyata pemulihan komutator, manajemen stok suku cadang dan perkakas khusus, keputusan re-bar vs retrofit, serta panduan cepat 7 aturan emas.</p>
  <details>
  <summary><h3>A. Studi kasus 1: Pemulihan motor DC rolling mill ber-ring-fire berulang</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus nyata pemulihan menyeluruh motor DC berdaya besar yang sering mengalami flashover.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelusuri kronologi investigasi akar masalah, eksekusi perbaikan terpadu, dan hasil verifikasi pasca-operasi.</p>
  <h4>Poin bahasan</h4><p>Kondisi awal: motor DC 300 kW mengalami Grade 4 dan dua kali ring-fire dalam 6 bulan akibat high mica, debu oli, serta celah holder 5 mm pasca-bubut terdahulu [S4]; eksekusi: pembersihan total, grinding in-situ, undercutting profil V-slot, chamfering, penurunan bracket holder ke 2,2 mm, dan pemasangan split brush baru [S1]; hasil: penurunan percikan ke Grade 1¼ dan kenaikan IR dari 3 Mohm ke 140 Mohm [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>KPI pemulihan: TIR (0,095 → 0,019 mm), Grade (4 → 1¼), IR (3 → 140 Mohm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan akar masalah ganda (permukaan + celah mekanis + lingkungan) mutlak diperlukan agar ring-fire tidak kambuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah pemulihan terpadu dengan biaya Rp52 juta, motor beroperasi penuh 18 bulan berturut-turut tanpa satu pun trip flashover, menghemat potensi kerugian downtime lebih dari Rp400 juta. Latihan: identifikasi 3 faktor yang saling memperkuat terjadinya ring-fire pada studi kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Kasus berupa sintesis praktik terbaik industri sebagai referensi pemecahan masalah.</p>
  <h4>Keterkaitan</h4><p>Merangkum penerapan Bab 4, 7, 13, 14, dan 16 dalam satu skenario industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap cukup mengganti sikat baru tanpa mengoreksi celah holder dan alur mika kotor.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: Eliminasi dusting ekstrem pada motor ruang berpendingin kering</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi penyelesaian kasus keausan sikat sangat cepat akibat kondisi atmosfer udara kering.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kelembapan absolut lokasi dan merancang solusi teknis-ekonomis jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Kondisi awal: motor DC 18,5 kW di ruang instrumen ber-AC kering (19 °C, RH 12%) menghabiskan sikat dalam 2 minggu [S2]; evaluasi AH menunjukkan hanya 1,96 g/m³ (di bawah batas minimum patina) [S3]; solusi: konsultasi penggantian ke grade sikat ber-impregnasi aditif pembentuk film dan penyesuaian sirkulasi udara masuk [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>AH_awal = 1,96 g/m³; laju aus turun dari 25 mm/bulan menjadi 1,1 mm/bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Memilih sikat khusus ber-impregnasi lebih ekonomis dibanding memasang humidifier industri skala besar di seluruh ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggantian satu set penuh sikat aditif berbiaya 40% lebih mahal dari sikat standar berhasil memperpanjang umur sikat lebih dari 18 kali lipat (dari 2 minggu menjadi hampir 9 bulan nonstop). Latihan: hitung ulang rasio penghematan biaya sikat per tahun dari contoh kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi aditif sikat spesifik selalu dikonfirmasi langsung dengan teknisi pabrikan karbon.</p>
  <h4>Keterkaitan</h4><p>Menerapkan analisis Bab 4.C dan Bab 17.A.</p>
  <h4>Kesalahan umum</h4><p>Memasang humidifier sembarangan yang justru memicu kondensasi pada panel kontrol elektronik di ruangan sama.</p>
  </details>
  <details>
  <summary><h3>C. Manajemen suku cadang kritis: sikat, pegas, holder, dan perkakas khusus</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebijakan stok minimum (min-max inventory) komponen perawatan komutator untuk mencegah downtime panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jumlah stok cadangan ideal berdasarkan lead time pengadaan dan jumlah motor kritis.</p>
  <h4>Poin bahasan</h4><p>Daftar suku cadang wajib di gudang: minimal 1–2 set sikat penuh per tipe motor kritis, pegas cadangan, bush isolasi stud, gasket karet non-silikon [S5]; perkakas wajib: spring scale, feeler gauge, dial indicator magnetik, multimeter/clamp DC, megger, sanding block non-konduktif, dan mata pisau undercutter [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Safety stock = (pemakaian rata-rata bulanan × lead time bulan) + cadangan darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sikat karbon wajib disimpan di rak tertutup kering, bebas getaran, diberi label jelas ukuran dan grade, dan mengikuti sistem FIFO.</p>
  <h4>Contoh &amp; latihan</h4><p>Pabrik memiliki 4 motor DC identik memakai masing-masing 12 sikat (total terpasang 48 sikat). Rata-rata penggantian penuh 1 set/motor per 12 bulan dengan lead time pesanan impor 3 bulan. Stok pengaman minimum yang ideal adalah 1 set penuh (12 sikat) ditambah cadangan 12 sikat (total 24 buah) agar tidak pernah terpaksa mencampur merek saat darurat. Latihan: sebutkan 5 perkakas wajib dalam tas kerja teknisi perawatan komutator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas integrasi ERP manajemen rantai pasok perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti disiplin perawatan di Bab 15 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan stok sikat kosong hingga motor mogok baru memesan secara ekspres dengan harga jauh lebih mahal.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria keputusan rekondisi komutator (re-bar) vs penggantian motor</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kerangka evaluasi saat diameter komutator mencapai batas minimum D_min atau kerusakan fisik tidak lagi terperbaiki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya penggantian komutator baru/re-bar, rekondisi penuh, dan konversi ke motor AC + VFD.</p>
  <h4>Poin bahasan</h4><p>Tiga pilihan strategis saat komutator habis (D_now ≤ D_min): (1) mengganti silinder komutator/re-bar di bengkel spesialis, (2) mengganti motor DC baru (drop-in replacement), (3) retrofit ke motor AC induksi + VFD (di luar cakupan teknis buku) [S4]; evaluasi umur sisa belitan jangkar dan panel penggerak [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>D_min = diameter batas minimum komutator; TCO = total cost of ownership.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan diambil dengan membandingkan biaya investasi, lama downtime, ketersediaan suku cadang panel lama, serta umur layanan yang diinginkan (5–15 tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Motor DC 75 kW berusia 25 tahun mencapai diameter D_min dengan 3 segmen retak. Biaya pembuatan komutator baru di bengkel Rp95 juta (downtime 3 minggu), sementara konversi total ke AC+VFD berbiaya Rp180 juta namun menghemat biaya perawatan sikat Rp12 juta/tahun dan efisiensi energi lebih tinggi. Analisis jangka panjang 5–10 tahun membantu manajemen memilih opsi paling tepat. Latihan: sebutkan 2 kondisi di mana penggantian komutator (re-bar) lebih unggul dari konversi sistem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis algoritma VFD AC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 04 kembali ke evaluasi teknologi di akhir Buku 03 (Bab 18.E).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pembubutan kembali komutator tipis di bawah D_min demi menunda keputusan investasi.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman akhir dan panduan cepat perawatan 1 halaman (field card)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prinsip emas perawatan komutator-sikat dalam format kartu saku siap pakai bagi teknisi lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjadikan standar operasional ringkas sebagai acuan inspeksi harian dan serah terima antar-shift.</p>
  <h4>Poin bahasan</h4><p>Tujuh aturan emas pemeliharaan: (1) LOTO ganda & APD sebelum kerja, (2) jaga patina cokelat jangan diamplas mubazir, (3) jangan pernah pakai emery cloth atau mencampur grade sikat, (4) pertahankan tekanan 14–21 kPa seragam ±10%, (5) jaga celah holder 2,0–2,5 mm & undercut bersih 1,0–1,5× mika, (6) pantau tren IR/PI, TIR, suhu, dan Grade 1–1½, (7) catat seluruh data di logbook aset [S1]; daftar periksa cepat pra-start [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Field card = lembar ringkasan operasional praktis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Seluruh angka batas operasional diverifikasi ulang terhadap manual pabrikan masing-masing mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang teknisi baru menggunakan kartu saku 7 aturan emas selama inspeksi rutin: langsung mendeteksi satu kotak sikat berjarak 4,5 mm dan 1 sikat hampir menyentuh wear line sebelum sempat memicu percikan hebat. Latihan: susun ulang 7 aturan emas tersebut dalam bahasa instruksi singkat untuk papan informasi ruang pemeliharaan pabrik.</p>
  <h4>Batas Cakupan</h4><p>Kartu saku bukan pengganti manual lengkap atau prosedur keselamatan kerja pabrik.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 21 bab Blueprint Buku 04 serta rumpun Mesin Arus Searah tahap ini.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan semata saat melakukan overhaul tanpa checklist verifikasi tertulis.</p>
  </details>
</details>

