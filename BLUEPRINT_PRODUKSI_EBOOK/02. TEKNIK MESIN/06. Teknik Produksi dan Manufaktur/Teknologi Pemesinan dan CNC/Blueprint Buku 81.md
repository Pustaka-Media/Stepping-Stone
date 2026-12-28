<h1>Tanpa Kontak Alat: EDM, Laser Cutting, Waterjet, dan Ultrasonik</h1>

<h2>Daftar Bab Buku 81</h2>

<p><strong>Batas Cakupan:</strong> Proses non-tradisional: EDM (ram/sinker dan wire) — erosi listrik, dielektrik, aplikasi perkakas dan material konduktif; laser cutting (CO2, fiber) — plat tipis-menengah; abrasive waterjet (material sensitif panas); ultrasonic machining pengantar; pemilihan proses per material dan ketebalan; perbandingan biaya dan kualitas tepi. TIDAK membahas fisika laser mendalam (di luar cakupan seri ini), tidak membahas keselamatan laser dan fume (milik rumpun K3 dan Ergonomi Industri di Rekayasa Terapan dan Keandalan), dan tidak membahas pengelasan laser (milik Buku 46 (Teknik Produksi dan Manufaktur) di cabang ini).</p>


<details>
<summary><h2>Bab 1: Kedudukan Pemesinan Non-Tradisional dalam Manufaktur Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi EDM, pemotongan laser, abrasive waterjet, dan ultrasonic machining di luar pemotongan serpih konvensional beserta batas cakupannya.</p>
  <details>
  <summary><h3>A. Keterbatasan Pemesinan Konvensional dan Munculnya Proses Tanpa Kontak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan kekerasan benda kerja, kerapuhan, atau geometri rumit menuntut proses pembuangan material tanpa kontak pahat mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi teknis di mana pemesinan konvensional (bubut/frais) tidak lagi ekonomis atau layak.</p>
  <h4>Poin bahasan</h4><p>Keterbatasan pahat kontak (gaya potong tinggi, defleksi benda kerja tipis, keausan cepat pada baja keras &gt;60 HRC, karbida, atau keramik); klasifikasi energi non-tradisional: termal (EDM, laser), mekanis (AWJ, USM), dan kimia/elektrokimia (ringkas) [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>MRR (Material Removal Rate, $\text{mm}^3/\text{min}$); HRC (Hardness Rockwell C); kekuatan tekan vs ketangguhan retak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks penapisan awal: (1) kekerasan &gt;55 HRC &amp; konduktif → EDM; (2) pelat tipis-menengah produksi cepat → laser cutting; (3) material peka panas/tebal/komposit → AWJ; (4) kaca/keramik rapuh lubang presisi → USM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuat rongga sudut tajam beradius 0,05 mm pada blok baja perkakas D2 62 HRC tidak dapat dilakukan end-mill bulat standar sehingga memerlukan sinker EDM [S-2]. Latihan: tentukan kandidat proses non-tradisional untuk memotong aluminium 2 mm, kaca kuarsa 5 mm, dan titanium 50 mm.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan posisi proses non-tradisional utama; tidak mengulas detail fisika laser kuantum atau keselamatan laser penuh (milik rumpun K3).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan pemilihan proses untuk seluruh Bab 2 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih pemesinan non-tradisional untuk bentuk kotak sederhana baja lunak yang justru jauh lebih cepat dan murah dikerjakan mesin frais CNC.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Sumber Energi: Termal, Mekanis, dan Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan keempat proses inti buku berdasarkan mekanisme fisik pembuangan material (pelepasan energi vs erosi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan proses berbasis energi termal dari mekanis beserta konsekuensi termalnya (HAZ/recast layer).</p>
  <h4>Poin bahasan</h4><p>Energi termal: EDM (percikan listrik terfokus dalam dielektrik) dan laser cutting (pelelehan/penguapan berkas optik); energi mekanis: AWJ (erosi partikel abrasif berkecepatan supersonik) dan USM (pukulan abrasif akibat getaran ultrasonik) [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>HAZ (Heat-Affected Zone); recast/white layer; erosi rapuh vs erosi ulet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan konsekuensi permukaan: proses termal menghasilkan HAZ dan lapisan cor ulang (recast), sedangkan proses mekanis (AWJ, USM) bersifat proses dingin (zero thermal HAZ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen turbin dirgantara dari paduan nikel sensitif retak mikro akibat panas memerlukan kontrol recast ketat pada EDM atau beralih ke AWJ untuk pemotongan kasar [S-1]. Latihan: petakan keempat proses buku ke dalam dua kolom: meninggalkan HAZ vs tanpa HAZ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ECM (Electrochemical Machining) atau PCM secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori mekanisme penghilangan material dengan kualitas tepi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh proses non-tradisional bebas tegangan termal sisa hanya karena tidak memakai mata pahat yang menggesek logam.</p>
  </details>
  <details>
  <summary><h3>C. Konsep Material Removal Rate (MRR) dan Energi Spesifik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi pembuangan volume material serta energi spesifik (J/mm³) antar-proses tanpa kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan produktivitas MRR terhadap ketelitian permukaan pada proses EDM, laser, AWJ, dan USM.</p>
  <h4>Poin bahasan</h4><p>Definisi MRR ($\text{mm}^3/\text{min}$) dan specific cutting energy $u_s$ ($\text{J/mm}^3$); hubungan terbalik klasik antara laju buang material tinggi (roughing) dengan kekasaran permukaan halus (finishing) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>MRR ($\text{mm}^3/\text{min}$); $u_s$ ($\text{J/mm}^3$); kekasaran $R_a$ ($\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung produktivitas relatif: bandingkan daya masukan mesin terhadap volume material yang terlepas per menit ($u_s = P / \text{MRR}$) dalam satuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: EDM menghasilkan MRR jauh lebih rendah dibanding frais konvensional pada baja lunak, tetapi laju EDM hampir tidak dipengaruhi kekerasan benda kerja [S-2]. Latihan: jelaskan mengapa energi spesifik proses non-tradisional umumnya lebih tinggi dari pemesinan konvensional.</p>
  <h4>Batas Cakupan</h4><p>Angka MRR spesifik dibahas per proses pada Bab 3, 7, 11, dan 13.</p>
  <h4>Keterkaitan</h4><p>Acuan perbandingan ekonomi pada Bab 16 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka MRR satu mesin roughing berarus tinggi dengan mesin finishing halus seolah berasal dari kondisi operasi sama.</p>
  </details>
  <details>
  <summary><h3>D. Persyaratan Geometri, Toleransi, dan Kualitas Permukaan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan rentang ketelitian dimensi dan profil kekasaran khas masing-masing proses non-tradisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai apakah suatu toleransi gambar teknik dapat dicapai langsung tanpa finishing tambahan.</p>
  <h4>Poin bahasan</h4><p>Rentang tipikal toleransi dan kekasaran: Wire EDM (sangat presisi, $\pm 0,005\text{–}0,02\text{ mm}$, $R_a$ 0,2–1,5 $\mu$m), Laser cutting (ISO 9013 kelas 1–4, $\pm 0,05\text{–}0,15\text{ mm}$), AWJ (OMAX Q1–Q5, tirus kerf), dan USM (akurasi cetakan rapuh) [S-1, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi bilateral (mm); kerf taper ($u$); $R_a$ dan $R_{z5}$ ($\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan gambar teknik: jika fitur menuntut suaian presisi IT6–IT7, rencanakan pemotongan berlebih (allowance) untuk reaming/grinding atau pilih finishing skim cut Wire EDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang pin presisi pada pelat tebal 10 mm dipotong laser sedikit lebih kecil 0,3 mm lalu diream untuk memenuhi toleransi H7 [S-4]. Latihan: urutkan keempat proses dari kemampuan toleransi terketat ke terlonggar pada pelat 6 mm.</p>
  <h4>Batas Cakupan</h4><p>Rincian kelas mutu ISO 9013 dibahas khusus di Bab 9 dan Q1–Q5 di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan menuju standar kualitas tepi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan toleransi $\pm 0,01\text{ mm}$ pada RFQ pemotongan laser CO2 pelat 12 mm tanpa menyadari adanya tirus kerf alami.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Batas Cakupan Buku dan Rujukan Lintas Seri</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan secara eksplisit ruang lingkup pembahasan teknis Buku 81 dan memisahkannya dari buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan cakupan pemotongan/pemesinan non-tradisional di buku ini dari pengelasan laser dan K3 pabrik.</p>
  <h4>Poin bahasan</h4><p>Cakupan inti: Sinker &amp; Wire EDM, Laser cutting CO2/fiber, AWJ, dan USM pengantar; pengalihan eksplisit: pengelasan laser ke Buku 46, keselamatan laser/fume detail ke rumpun K3 dan Ergonomi Industri, serta fisika laser kuantum di luar seri [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan seri; rujukan silang Buku 46 dan Buku 82.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta navigasi: gunakan Buku 81 untuk memilih dan menghitung parameter pembuangan material tanpa kontak; lanjutkan ke Buku 82 untuk studi kasus cetakan terintegrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebutuhan menyambung dua pelat titanium dengan laser 3 kW tidak dihitung di Buku 81 melainkan di Buku 46 [S-2]. Latihan: petakan 4 kasus bengkel ke bab yang tepat di Buku 81 atau ke buku tetangga.</p>
  <h4>Batas Cakupan</h4><p>Menghindari pengulangan materi K3 laser detail dan pengelasan.</p>
  <h4>Keterkaitan</h4><p>Menutup orientasi umum dan mengantar masuk ke prinsip EDM di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampur parameter <em>laser cutting</em> (tekanan gas bantu tinggi untuk meniup lelehan) dengan <em>laser welding</em> (gas pelindung untuk menyatukan kolam cair).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Prinsip Fisika Electrical Discharge Machining (EDM)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme erosi percikan listrik antar-elektroda, peran cairan dielektrik, energi pulsa tunggal, serta karakteristik lapisan recast/white layer.</p>
  <details>
  <summary><h3>A. Mekanisme Pembentukan Percikan dan Erosi Termal Listrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus empat fase terjadinya percikan listrik mikro di celah antara elektroda pahat dan benda kerja konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan urutan ionisasi, pelepasan plasma, pelelehan lokal, dan pembersihan serpihan pada satu pulsa EDM.</p>
  <h4>Poin bahasan</h4><p>Syarat utama: kedua elektroda wajib konduktif listrik dan terpisah celah kecil (<em>spark gap</em>) 0,01–0,05 mm; fase ionisasi dielektrik → saluran plasma bersuhu sangat tinggi (~8.000–12.000 °C) → pelelehan/penguapan lokal → kolaps gelembung gas saat arus putus [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Spark gap ($s_g$, $\mu$m); tegangan tembus ($V_b$, V); saluran plasma.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan satu siklus pulsa: terapkan tegangan → medan listrik melebihi kekuatan dielektrik → kanal plasma terbentuk ($t_{\text{on}}$) → daya diputus ($t_{\text{off}}$) agar dielektrik deionisasi dan membuang partikel lelehan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: celah percikan yang terlalu sempit memicu hubung singkat (short circuit), sedangkan terlalu lebar gagal membentuk ionisasi [S-3]. Latihan: jelaskan mengapa keramik isolator murni seperti alumina tidak dapat dikerjakan dengan EDM standar.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau fisika pelepasan plasma tingkat rekayasa manufaktur; tidak membahas persamaan magneto-hidrodinamika plasma.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk parameter generator EDM Bab 3 dan Sinker/Wire EDM Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Mengira pahat EDM menyentuh benda kerja secara fisik untuk mengikis permukaan.</p>
  </details>
  <details>
  <summary><h3>B. Generator Pulsa, Tegangan, Arus Puncak, dan Siklus Kerja (Duty Factor)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bentuk gelombang pulsa persegi (on-time, off-time, arus puncak) dan pengaruhnya pada energi percikan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung energi percikan ($E_s$) dan duty factor ($DF$) dari parameter generator EDM.</p>
  <h4>Poin bahasan</h4><p>Parameter pulsa utama: tegangan kerja ($V$), arus puncak ($I_p$), durasi hidup ($t_{\text{on}}$), durasi mati ($t_{\text{off}}$); perbedaan mode <em>roughing</em> (pulsa tinggi/lama) vs <em>finishing</em> (pulsa rendah/singkat) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_s = V \cdot I_p \cdot t_{\text{on}}$ (mJ); $DF = \frac{t_{\text{on}}}{t_{\text{on}} + t_{\text{off}}}$ (%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus energi satu pulsa: $E_s = V \cdot I_p \cdot t_{\text{on}}$. Bila $V = 25\text{ V}$, $I_p = 15\text{ A}$, dan $t_{\text{on}} = 50\,\mu\text{s}$ ($50\times10^{-6}\text{ s}$), maka $E_s = 18,75\text{ mJ}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan $t_{\text{on}}$ dari $50\,\mu\text{s}$ ke $5\,\mu\text{s}$ memangkas energi per percikan 10 kali lipat sehingga menghasilkan kawah lebih kecil dan permukaan halus [S-3]. Latihan: hitung duty factor jika $t_{\text{on}} = 50\,\mu\text{s}$ dan $t_{\text{off}} = 25\,\mu\text{s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas skema rangkaian elektronika daya IGBT pada generator modern.</p>
  <h4>Keterkaitan</h4><p>Menentukan MRR dan kekasaran pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan $t_{\text{off}}$ hingga mendekati nol demi mengejar kecepatan sehingga terjadi arcing DC yang membakar permukaan benda kerja.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi, Sifat, dan Sirkulasi Cairan Dielektrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dielektrik minyak hidrokarbon/sintetis (sinker EDM) dan air deionisasi (wire EDM) dalam mengendalikan percikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan empat fungsi vital cairan dielektrik dan alasan pemilihan jenisnya pada sinker vs wire EDM.</p>
  <h4>Poin bahasan</h4><p>Empat fungsi dielektrik: (1) isolator terkendali hingga tegangan tembus tercapai, (2) pendingin zona percikan, (3) pembilas partikel erosi (<em>flushing</em>), (4) pemulih deionisasi saat $t_{\text{off}}$ [S-3]; perbandingan minyak dielektrik (titik nyala tinggi, bau rendah) vs air deionisasi (konduktivitas terkontrol ~5–20 $\mu$S/cm).</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktivitas air ($\mu$S/cm); titik nyala minyak (°C); tekanan flushing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kontrol mutu dielektrik: jaga filtrasi partikel mikro tetap bersih (filter 1–5 $\mu$m) dan pantau konduktivitas air deionisasi menggunakan resin penukar ion pada Wire EDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika air deionisasi pada Wire EDM terlalu kotor (konduktivitas melonjak), energi listrik bocor merata ke seluruh tinggi kawat sehingga kawat mudah putus [S-3]. Latihan: jelaskan mengapa minyak hidrokarbon tidak dipakai pada mesin Wire EDM berkecepatan potong tinggi.</p>
  <h4>Batas Cakupan</h4><p>Aspek pengelolaan limbah lumpur filtrasi EDM ditinjau ringkas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat teknik flushing Bab 4.D dan Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan permukaan benda kerja pada sinker EDM muncul di atas batas minyak dielektrik saat percikan menyala (risiko kebakaran hebat!).</p>
  </details>
  <details>
  <summary><h3>D. Pembentukan Kawah, White Layer (Recast Layer), dan HAZ</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan struktur permukaan khas EDM yang terdiri dari lapisan leleh ulang keras getas, zona pengaruh panas, dan retak mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kapan lapisan white layer harus dibuang atau diperkecil dengan lintasan finishing.</p>
  <h4>Poin bahasan</h4><p>Tiga lapis mikrostruktur pasca-EDM: (1) <em>recast/white layer</em> (logam leleh yang membeku sangat cepat, keras, rapuh, dan rawan retak mikro), (2) HAZ (mengalami tempering/perubahan struktur), (3) <em>base metal</em> [S-1, S-3]; ketebalan recast umumnya 2–25 $\mu$m tergantung energi pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketebalan white layer $t_{\text{recast}}$ ($\mu$m); microcrack; fatigue life.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengurangan recast: lakukan tahapan finishing bertingkat (<em>skim passes</em>) berenergi pulsa sangat kecil agar ketebalan white layer turun di bawah 2–5 $\mu$m; untuk komponen kritis fatik, tambahkan pemolesan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan injeksi bertekanan tinggi atau komponen pesawat dengan white layer tebal 20 $\mu$m dari tahap roughing rawan mengalami retak fatik dini di sudut dalam [S-1]. Latihan: bandingkan dampak recast layer pada cetakan stempel kasar vs bilah turbin.</p>
  <h4>Batas Cakupan</h4><p>Metalurgi mikro detail perubahan fasa martensit berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan strategi skim cut Bab 5.D dan perbandingan kualitas permukaan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira permukaan hasil EDM roughing tampak seragam doff berarti siap menerima beban fatik siklik tinggi tanpa pemolesan.</p>
  </details>
  <details>
  <summary><h3>E. Polaritas Elektroda dan Laju Keausan Pahat (Electrode Wear)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana pemilihan polaritas (normal vs reverse) memengaruhi distribusi panas antara elektroda pahat dan benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan polaritas tepat untuk memaksimalkan MRR atau meminimalkan keausan elektroda.</p>
  <h4>Poin bahasan</h4><p>Mekanisme perbedaan massa elektron vs ion: pulsa singkat ($t_{\text{on}}$ pendek) memanaskan anoda lebih kuat akibat tumbukan elektron, pulsa panjang memanaskan katoda; rasio keausan volumetrik (<em>wear ratio</em> = $V_{\text{pahat}} / V_{\text{benda}}$) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Wear ratio ($W_r$, %); polaritas positif/negatif; overburn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan polaritas umum: pada sinker EDM roughing dengan grafit/tembaga dan baja, polaritas elektroda positif (+) sering dipakai untuk menekan keausan pahat; untuk finishing sangat halus, polaritas negatif (−) bisa meningkatkan stabilitas [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sudut tajam cetakan aus tumpul pada tahap akhir, ubah ke elektroda finishing baru yang belum aus untuk menjaga akurasi radius [S-3]. Latihan: jelaskan mengapa keausan pahat di sudut luar selalu lebih cepat dibanding bidang datar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan material elektroda dibahas terpisah pada Bab 4.B.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada perhitungan kompensasi elektroda Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu elektroda yang sama untuk roughing berat sekaligus finishing sudut tajam tanpa memperhitungkan keausan ujung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemodelan Proses, Laju Buang Material, dan Kekasaran EDM</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi hubungan empiris antara arus, titik leleh benda kerja, energi pulsa, MRR, serta kekasaran permukaan pada pemesinan EDM.</p>
  <details>
  <summary><h3>A. Hubungan Empiris MRR terhadap Arus dan Titik Leleh Benda Kerja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi MRR menggunakan rumus empiris klasik fungsi arus listrik dan titik leleh material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengestimasi MRR EDM secara kuantitatif untuk berbagai logam konduktif.</p>
  <h4>Poin bahasan</h4><p>Rumus empiris Groover/Kalpakjian: $\text{MRR} = K \cdot I \cdot T_m^{-1,23}$ (dengan $K = 664$ untuk satuan $\text{mm}^3/\text{min}$, $I$ dalam ampere, $T_m$ dalam °C) [S-2]; ketergantungan kuat pada titik leleh ($T_m$), bukan kekerasan.</p>
  <h4>Definisi &amp; notasi</h4><p>MRR ($\text{mm}^3/\text{min}$); $I$ (A); $T_m$ (°C); konstanta $K = 664$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: masukkan arus rata-rata $I$ dan titik leleh $T_m$ (mis. baja 1.450 °C). Untuk $I = 15\text{ A}$, $\text{MRR} = 664 \times 15 \times 1450^{-1,23} = 1,29\text{ mm}^3/\text{min}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: aluminium ($T_m \approx 660\,^{\circ}\text{C}$) memiliki MRR sekitar $2,6\times$ lebih tinggi dibanding baja ($1.450\,^{\circ}\text{C}$) pada arus yang sama [S-2]. Latihan: hitung perbandingan MRR teoritis antara baja ($1.450\,^{\circ}\text{C}$) dan tungsten karbida/titanium ($1.668\,^{\circ}\text{C}$) pada $I = 20\text{ A}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus empiris mengasumsikan kondisi flushing ideal tanpa hubung singkat.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perhitungan waktu siklus rongga cetakan Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai kekerasan HRC untuk memprediksi kecepatan EDM padahal faktor dominannya adalah titik leleh dan konduktivitas termal.</p>
  </details>
  <details>
  <summary><h3>B. Overburn (Radial Spark Gap) dan Kompensasi Dimensi Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan ukuran elektroda sinker atau offset kawat agar ukuran rongga akhir tepat sesuai toleransi CAD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran fisik elektroda yang harus difrais berdasarkan target rongga dan nilai overburn.</p>
  <h4>Poin bahasan</h4><p>Definisi overburn: jarak erosi tambahan di sekeliling sisi elektroda akibat loncatan percikan lateral (nilai tipikal 0,02–0,15 mm per sisi untuk roughing hingga 0,005–0,02 mm untuk finishing) [S-3]; perbedaan rongga dalam vs profil luar.</p>
  <h4>Definisi &amp; notasi</h4><p>Overburn per sisi ($s_o$, mm); ukuran elektroda $D_e = D_c - 2 s_o$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kompensasi rongga sinker: untuk membuat lubang lebar $W_c$ dengan overburn $s_o$ per sisi, lebar elektroda wajib dirancang sebesar $W_e = W_c - 2 s_o$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga slot $20,00\text{ mm}$ yang dikerjakan dengan finishing overburn $s_o = 0,025\text{ mm}$/sisi membutuhkan elektroda lebar $20,00 - 2(0,025) = 19,95\text{ mm}$ [S-3]. Latihan: hitung diameter elektroda untuk membuat lubang bulat $\varnothing 12,00\text{ mm}$ dengan overburn roughing $0,08\text{ mm}$/sisi.</p>
  <h4>Batas Cakupan</h4><p>Rincian gerakan orbital (orbiting) untuk mengompensasi celah dijelaskan di Bab 4.C.</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan pemesinan elektroda CNC pada Bab 82.</p>
  <h4>Kesalahan umum</h4><p>Membuat elektroda seukuran tepat dengan dimensi rongga CAD sehingga hasil rongga EDM menjadi kebesaran ($+2 s_o$).</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Kekasaran Permukaan dan Kedalaman Kawah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter energi pulsa tunggal ($I_p$, $t_{\text{on}}$) dengan nilai kekasaran permukaan $R_a$ yang dihasilkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kombinasi arus dan on-time untuk mencapai target kehalusan permukaan permukaan cetakan.</p>
  <h4>Poin bahasan</h4><p>Skala industri kekasaran EDM (VDI 3400 / Charmilles CH) dan kaitannya dengan $R_a$ ($\mu$m); hubungan empiris $R_a \propto (I_p \cdot t_{\text{on}})^n$ [S-1, S-3]; transisi bertahap rough → semi-finish → finish.</p>
  <h4>Definisi &amp; notasi</h4><p>VDI 3400; $R_a$ ($\mu$m); energi pulsa $I_p t_{\text{on}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan bertahap: gunakan energi tinggi pada tahap awal untuk MRR maksimal, sisakan allowance 0,1–0,3 mm, lalu turunkan arus dan $t_{\text{on}}$ bertahap untuk menghapus kawah sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga cetakan tekstur matte halus VDI 24 ($R_a \approx 1,6\,\mu\text{m}$) memerlukan tahap akhir berenergi rendah yang sangat berbeda dengan roughing VDI 42 ($R_a \approx 12,5\,\mu\text{m}$) [S-3]. Latihan: jelaskan risiko melompat langsung dari tahap roughing VDI 42 ke polishing manual.</p>
  <h4>Batas Cakupan</h4><p>Skala VDI 3400 rinci mengikuti tabel referensi standar produsen mesin.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan pemilihan tahapan skim cut di Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan finishing arus kecil sejak kedalaman 0 mm untuk menghemat ganti elektroda sehingga waktu mesin membengkak 10 kali lipat.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas Servo, Gap Control, dan Pencegahan DC Arcing</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sistem kontrol servo menjaga celah percikan konstan dan mendeteksi gejala arcing berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali indikator ketidakstabilan proses (penumpukan karbon, short circuit, dan arcing).</p>
  <h4>Poin bahasan</h4><p>Fungsi servo hidrolik/motor AC menjaga tegangan celah rata-rata pada setpoint; perbedaan <em>normal spark</em>, <em>open circuit</em> (celah terlalu jauh), <em>short circuit</em> (sentuhan langsung), dan <em>DC arc</em> (percikan menetap di satu titik karena flushing buruk) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Gap voltage setpoint; DC arcing; retraction pulse (jump).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan arcing: aktifkan gerakan <em>jump/lift</em> berkala pada sinker EDM dalam, perbaiki arah semprotan flushing, dan pastikan filtrasi dielektrik bersih dari endapan karbon.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika serpihan karbon tidak terbilas di dasar lubang buta sedalam 25 mm, arus memilih jalur terpendek sehingga membentuk benjolan karbon hitam dan merusak elektroda [S-3]. Latihan: jelaskan perbedaan respon servo saat mendeteksi open circuit vs short circuit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas tuning PID servo internal pabrikan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada praktik sinker EDM Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suara desis tidak stabil dan alarm tegangan rendah hingga terjadi lubang terbakar permanen pada blok baja cetakan mahal.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan Waktu Pemesinan Rongga dan Efisiensi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi durasi kerja total satu operasi sinker EDM termasuk faktor flushing dan waktu ganti elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun estimasi jam mesin realistis untuk perencanaan biaya dan jadwal bengkel.</p>
  <h4>Poin bahasan</h4><p>Volume rongga $V$ ($\text{mm}^3$); pembagian volume ke tahap roughing (90–95% volume) dan finishing (5–10% volume sisa) dengan MRR masing-masing; faktor efisiensi waktu efektif (duty cycle + jump time ~0,6–0,8) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{edm}} = \frac{V_{\text{rough}}}{\text{MRR}_r \cdot \eta} + \frac{V_{\text{fin}}}{\text{MRR}_f \cdot \eta} + T_{\text{setup}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi: hitung volume CAD rongga, pisahkan ke roughing dan finishing, bagi dengan MRR terukur, tambahkan faktor efisiensi jump 0,7 dan waktu setup/alignment.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rongga $1.200\text{ mm}^3$ dengan $\text{MRR}_r = 12\text{ mm}^3/\text{min}$ ($\eta=0,75$) membutuhkan waktu roughing $1200/(12\times0,75) = 133\text{ menit}$ (2,2 jam). Latihan: hitung tambahan waktu bila finishing 120 mm³ hanya memiliki MRR 1,5 mm³/min.</p>
  <h4>Batas Cakupan</h4><p>Estimasi aktual tetap perlu divalidasi dengan basis data teknologi mesin spesifik.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada perbandingan biaya total Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu sinker EDM hanya dari volume dibagi MRR katalog puncak tanpa memasukkan waktu <em>jump</em>, penggantian elektroda, dan finishing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sinker EDM (Ram EDM): Elektroda, Flushing, dan Aplikasi Cetakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas praktik penuh sinker/die-sinking EDM: pemilihan grafit vs tembaga, desain elektroda bertingkat, strategi orbiting, serta teknik flushing rongga dalam.</p>
  <details>
  <summary><h3>A. Arsitektur Mesin Sinker EDM dan Sumbu Gerak CNC</h3></summary>
  <p><strong>Catatan:</strong> Memetakan komponen utama mesin die-sinking EDM modern (kepala servo Z, meja X-Y, tangki naik-turun, dan sumbu C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi sistem clamping presisi (EROWA/System 3R) untuk menjaga akurasi posisi ganti elektroda.</p>
  <h4>Poin bahasan</h4><p>Struktur mekanis mesin: kolom C-frame kaku, meja terendam minyak dielektrik, kepala Z presisi dengan putaran C-axis untuk ulir/indeksasi; pentingnya <em>quick-change pallet</em> (repetisi $\pm 0,002\text{ mm}$) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>C-axis indexing; pallet clamping repeatability; work tank.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur setup: pasang dan ratakan benda kerja di chuck → ukur referensi tepi (edge find) → muat elektroda roughing di quick-change chuck → jalankan offset nol otomatis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tanpa sistem pallet quick-change, setiap kali mengganti elektroda roughing ke finishing, operator bisa kehilangan 20–30 menit hanya untuk menyetel ulang titik nol [S-3]. Latihan: sebutkan 3 keuntungan utama tangki drop-tank otomatis dibandingkan tangki pintu samping.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemrograman G-code khusus antarmuka pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan prinsip Bab 2–3 ke aplikasi cetakan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan benda kerja miring tanpa indikasi dial indicator sehingga seluruh kedalaman rongga cetakan meleset.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Material Elektroda: Grafit vs Tembaga vs Tembaga-Tungsten</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan grafit, tembaga elektrolitik (Cu), dan CuW berdasarkan kemudahan pemesinan, keausan, dan hasil permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih material elektroda paling tepat sesuai bentuk rongga dan jenis benda kerja.</p>
  <h4>Poin bahasan</h4><p>Grafit (mudah difrais, ringan, tahan panas tinggi, keausan sangat rendah pada roughing baja, debu hitam saat frais); Tembaga (konduktivitas tinggi, hasil permukaan halus cermin pada finishing); Tembaga-Tungsten/CuW (khusus memotong karbida keras/PCD) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>EDM graphite grade (ukuran butir $\mu$m); electrolytic Cu; CuW (70/30 atau 75/25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: untuk rongga besar baja perkakas gunakan grafit butir halus; untuk finishing kilap halus atau rusuk sempit gunakan tembaga; untuk benda kerja karbida tungsten gunakan CuW [S-3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rusuk tipis setebal 0,4 mm sedalam 10 mm sering dikerjakan dengan tembaga agar tidak patah oleh gaya getaran saat pemesinan CNC, meskipun grafit butir ultra-halus juga dipakai industri modern. Latihan: evaluasi dua kandidat elektroda untuk rongga die tungsten karbida.</p>
  <h4>Batas Cakupan</h4><p>Teknik pengumpulan debu frais grafit dibahas di lingkup pemesinan CNC.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemesinan elektroda pada Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Memakai tembaga murni untuk mengikis blok tungsten karbida sehingga elektroda habis jauh lebih cepat daripada benda kerjanya.</p>
  </details>
  <details>
  <summary><h3>C. Desain Elektroda Roughing/Finishing dan Strategi Orbiting</h3></summary>
  <p><strong>Catatan:</strong> Mengatur strategi undersize elektroda dan gerakan melingkar (planetary orbiting) untuk mempermudah pembilasan dan meningkatkan kehalusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang ukuran undersize elektroda serta jalur orbit bertahap (circular/square orbit).</p>
  <h4>Poin bahasan</h4><p>Perbedaan sistem <em>no-orbit</em> (membutuhkan lebih banyak elektroda bertingkat) vs <em>orbital EDM</em> (satu elektroda diperkecil lalu digerakkan melingkar menyentuh seluruh dinding) [S-3]; pengurangan jumlah elektroda dan perbaikan pembilasan lateral.</p>
  <h4>Definisi &amp; notasi</h4><p>Electrode undersize ($u_e$, mm); orbit radius ($r_{\text{orb}}$); corner sharpness.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus hubungan ukuran: radius orbit akhir = $u_e - s_o$ (undersize elektroda dikurangi spark gap finishing). Contoh: rongga dikerjakan dengan elektroda undersize $0,15\text{ mm}$ dan spark gap $0,02\text{ mm}$ memakai orbit radius $0,13\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gerakan orbit persegi menjaga sudut dalam cetakan lebih tajam dibandingkan orbit lingkaran penuh pada rongga kotak [S-3]. Latihan: hitung radius orbit finishing bila elektroda dibuat $0,20\text{ mm}$ lebih kecil per sisi dan overburn tahap akhir $0,025\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pemodelan lintasan 3D vector orbiting kompleks.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan overburn Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai radius orbit terlalu besar pada sudut dalam tajam sehingga memperbesar radius sudut melebihi spesifikasi gambar.</p>
  </details>
  <details>
  <summary><h3>D. Metode Flushing: Jet Eksternal, Tekanan Internal, dan Jump Motion</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknik pembilasan dielektrik untuk menjaga rongga sempit dan dalam tetap bersih dari partikel erosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah flushing optimal guna mencegah penumpukan gas dan arcing di dasar rongga.</p>
  <h4>Poin bahasan</h4><p>Tiga metode utama: (1) <em>side/jet flushing</em> (mudah namun lemah di lubang dalam), (2) <em>through-electrode pressure/suction flushing</em> (paling efektif pada lubang dalam namun menyisakan inti pin kecil), (3) <em>cyclic jump/retraction</em> (efek pompa vakum alami) [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Jump height (mm); jump frequency; pressure vs suction flushing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: untuk rusuk dalam tanpa lubang bor elektroda, atur <em>jump height</em> tinggi (3–8 mm) dengan interval pendek agar cairan bersih terisap masuk setiap beberapa detik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membuat rusuk sempit kedalaman 15 mm dengan jet samping saja menyebabkan penumpukan asap gas dan retak pada elektroda; menambah gerakan jump terprogram menstabilkan waktu siklus [S-3]. Latihan: pilih metode flushing terbaik untuk membuat rongga kotak buta $40\times40\times30\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Pengawasan suhu dan filtrasi dielektrik merujuk Bab 2.C.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pencegahan DC arcing Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Mengarahkan jet flushing bertekanan tinggi lurus ke satu sisi rusuk elektroda tipis hingga membengkokkan ujung elektroda.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Khas Sinker EDM: Rongga Cetakan, Rusuk, dan Sudut Tajam</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penerapan utama sinker EDM dalam industri pembuatan cetakan plastik, die stamping, dan komponen presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali fitur geometris cetakan yang paling tepat diselesaikan dengan sinker EDM.</p>
  <h4>Poin bahasan</h4><p>Aplikasi unggulan: rusuk (<em>ribs</em>) tipis dan dalam cetakan injeksi (rasio aspek tinggi), sudut dalam tajam (R&lt;0,1 mm), tekstur permukaan VDI seragam, serta pemesinan ulang komponen baja yang sudah di-hardening [S-1, S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Aspect ratio rib ($H/t$); sudut draft; cetakan injeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur terintegrasi cetakan: lakukan CNC frais pada kondisi lunak atau semi-keras → <em>heat treatment</em> → CNC hard milling bagian terbuka → sinker EDM khusus pada rusuk dalam dan sudut tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rusuk penyangga housing elektronik setebal 0,8 mm dan kedalaman 18 mm hampir mustahil difrais end-mill panjang tanpa patah; sinker EDM menyelesaikannya lurus dan mulus [S-3]. Latihan: identifikasi 3 fitur pada cetakan tutup botol yang sebaiknya diselesaikan sinker EDM dibanding CNC.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus cetakan menyeluruh dibahas pada Buku 82.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sinker EDM ke proses kawat (Wire EDM) di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengerjakan seluruh rongga dangkal yang terbuka dengan sinker EDM padahal jauh lebih ekonomis diselesaikan dengan CNC frais.</p>
  </details>
  <details>
  <summary><h3>F. Pemecahan Masalah Umum Sinker EDM di Lantai Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan singkat perbaikan masalah umum seperti taper tak diinginkan, keausan berlebih, dan noda bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis akar masalah cacat permukaan dan dimensi pada operasi sinker EDM.</p>
  <h4>Poin bahasan</h4><p>Masalah khas: <em>taper dinding</em> (flushing samping berlebihan/secondary sparking di serpihan), <em>sudut membulat</em> (keausan elektroda), <em>black spot/carbon</em> (flushing kurang), serta <em>pitting</em> pada permukaan [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Secondary discharge; taper dinding; carbon buildup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar koreksi cepat: jika dinding atas melebar (taper), periksa filtrasi dielektrik dan turunkan tekanan flushing; jika muncul benjolan karbon, naikkan $t_{\text{off}}$ dan tinggi jump.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ditemukan lubang kecil membesar $0,04\text{ mm}$ di bagian mulut atas dibanding dasar akibat partikel logam erosi yang terbuang keluar ikut memicu percikan sekunder di dinding atas [S-3]. Latihan: diagnosis penyebab suara mendengung panjang disertai penurunan kedalaman Z berhenti di layar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbaikan listrik internal panel kontrol CNC.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengoperasian praktis Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menurunkan parameter energi secara acak ketika masalah sebenarnya hanya filter minyak dielektrik yang tersumbat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Wire EDM (WEDM): Prinsip, Kawat, dan Skim Cuts</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas pemotongan kontur presisi 2D/4-sumbu menggunakan kawat elektroda bergerak kontinu (wire-cut EDM).</p>
  <details>
  <summary><h3>A. Prinsip Kerja Wire EDM dan Kontrol Tegangan Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gerak kawat satu kali pakai (continuous traveling wire) melalui pemandu berlian serta sistem penegang kawat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi spool kawat, wire guide berlian, dan tensioner dalam menjaga kelurusan potongan.</p>
  <h4>Poin bahasan</h4><p>Kawat bergerak kontinu dari gulungan atas ke bak buang (mencegah keausan terakumulasi di satu titik) [S-3]; pemandu kawat berlian/safir atas dan bawah; sistem <em>automatic wire threading</em> (AWT); tegangan kawat konstan mencegah <em>wire bow/barrel effect</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Wire tension (N); diameter kawat $d_w$ (0,10–0,30 mm); barrel error.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan setup: setel jarak pemandu kawat atas sedekat mungkin dengan permukaan atas benda kerja (celah 0,5–2 mm) untuk memaksimalkan ketegangan dan menekan kesalahan tirus (barrel effect).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan pelat baja 30 mm dengan tegangan kawat terlalu rendah menyebabkan tengah dinding melengkung cekung 0,015 mm akibat gaya tolak listrik (<em>electrostatic/electromagnetic deflection</em>) [S-3]. Latihan: jelaskan mengapa kawat kuningan tidak pernah digulung ulang untuk dipakai memotong kedua kalinya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas mesin Wire EDM tipe <em>molybdenum wire</em> berputar ulang secara mendalam (hanya disebut sebagai varian).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip EDM Bab 2–3 ke pemotongan profil tembus.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan nosel pemandu atas berada 30 mm di atas permukaan benda kerja tipis sehingga tekanan flushing bocor dan kawat mudah putus.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Jenis dan Diameter Kawat Elektroda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kawat kuningan polos (brass), kawat berlapis seng (zinc-coated), dan kawat mikro (tungsten/molibdenum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis dan diameter kawat sesuai kecepatan potong, ketebalan material, dan radius sudut dalam minimum.</p>
  <h4>Poin bahasan</h4><p>Kawat kuningan standar ($\varnothing 0,25\text{ mm}$, serbaguna &amp; murah); kawat lapis seng/difusi (kecepatan potong 20–40% lebih tinggi, tahan panas); kawat halus $\varnothing 0,10\text{–}0,15\text{ mm}$ atau tungsten $\varnothing 0,05\text{ mm}$ untuk sudut dalam sangat tajam [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kawat brass (CuZn37); zinc-coated; radius sudut min $R_{\min} = d_w/2 + s_o$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung radius sudut minimum: dengan kawat $d_w = 0,25\text{ mm}$ dan spark gap $s_o = 0,025\text{ mm}$, radius sudut dalam terkecil teoritis adalah $0,125 + 0,025 = 0,150\text{ mm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan stamping konektor elektronik yang menuntut sudut dalam $R \le 0,08\text{ mm}$ harus beralih ke kawat halus $\varnothing 0,10\text{ mm}$ [S-3]. Latihan: hitung radius sudut dalam minimum bila memakai kawat $\varnothing 0,20\text{ mm}$ dan spark gap $0,020\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur penarikan kawat logam.</p>
  <h4>Keterkaitan</h4><p>Menentukan lebar kerf dan offset lintasan Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Memilih kawat $\varnothing 0,25\text{ mm}$ untuk gambar yang mensyaratkan sudut dalam R0,05 mm lalu gagal memenuhi inspeksi profil.</p>
  </details>
  <details>
  <summary><h3>C. Pemotongan Tembus, Flushing Koaksial, dan Pencegahan Putus Kawat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran nosel air deionisasi koaksial atas-bawah serta pengaturan parameter saat memasuki sudut atau ketebalan berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara menjaga kestabilan flushing pada ketebalan besar dan fitur berlubang bertingkat.</p>
  <h4>Poin bahasan</h4><p>Semprotan air deionisasi koaksial bertekanan tinggi menyelimuti kawat di celah sempit; risiko putus kawat akibat <em>flushing drop</em> saat memotong tepi terbuka (<em>open contour</em>) atau celah melintang; fitur <em>auto cut speed reduction</em> di sudut tajam [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju potong luas $A_c = f \cdot h$ ($\text{mm}^2/\text{min}$); konduktivitas air ($\mu$S/cm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kecepatan meja (<em>feedrate</em>): untuk kapasitas mesin $A_c = 120\text{ mm}^2/\text{min}$ pada benda kerja setebal $h = 30\text{ mm}$, maka $f = 120 / 30 = 4,0\text{ mm/min}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong tumpukan pelat berlapis yang memiliki celah udara di tengah akan mengganggu aliran dielektrik dan memicu kawat langsung putus bila tekanan tidak dikurangi [S-3]. Latihan: hitung feedrate potong pada baja setebal 60 mm untuk kapasitas mesin $120\text{ mm}^2/\text{min}$.</p>
  <h4>Batas Cakupan</h4><p>Sistem penukar ion dan filter dibahas di Bab 2.C.</p>
  <h4>Keterkaitan</h4><p>Memastikan operasi aman tanpa henti sebelum tahap skim cut Subbab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan arus secara paksa ketika memotong dekat tepi luar yang tidak tertutup rapat oleh nosel flushing.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Skim Cuts, Wire Offset, dan Pengurangan Recast Layer</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pemotongan multi-lintasan (1 rough cut + 2–4 skim cuts) untuk memperoleh presisi mikrometer dan permukaan kilap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur urutan kompensasi offset kawat (wire offset) dari pemotongan kasar hingga lintasan halus terakhir.</p>
  <h4>Poin bahasan</h4><p>Rough cut (membuang 98% material, menyisakan allowance ~0,05–0,10 mm, recast lebih tebal); skim cuts (lintasan ulang tanpa gaya buang besar, arus bertahap makin kecil) untuk meratakan kelengkungan, mengikis recast layer hingga &lt;1–2 $\mu$m, dan mencapai $R_a \approx 0,2\text{–}0,4\,\mu\text{m}$ [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Wire offset ($O_w = d_w/2 + s_o + \text{allowance}$); jumlah skim pass.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur offset bertingkat: tiap lintasan skim menurunkan offset mendekati setengah diameter kawat + spark gap mikro sehingga dimensi akhir jatuh tepat di nominal CAD.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemotongan 1 kali rough + 3 kali skim pass pada punch die baja D2 mencapai toleransi $\pm 0,005\text{ mm}$ dengan kekasaran $R_a = 0,35\,\mu\text{m}$ tanpa perlu penggerindaan profil lagi [S-3]. Latihan: susun alasan mengapa punch die presisi tinggi selalu minimal memakai 2 skim pass.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran dimensi akhir dibahas bersama inspeksi kualitas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan penghapusan white layer yang dijelaskan di Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan permukaan akhir cermin $R_a &lt; 0,4\,\mu\text{m}$ dan ketebalan white layer nol hanya dari 1 lintasan rough cut.</p>
  </details>
  <details>
  <summary><h3>E. Pemotongan Taper (4-Sumbu U-V) dan Aplikasi Die Stamping</h3></summary>
  <p><strong>Catatan:</strong> Memahami kemampuan miringkan kawat dengan sumbu independen U-V untuk membuat sudut clearance cetakan stamping dan geometri transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan aplikasi potong lurus 2-sumbu dari potong miring/transisi 4-sumbu (mis. lingkaran ke kotak).</p>
  <h4>Poin bahasan</h4><p>Prinsip sumbu tambahan U-V di atas X-Y untuk memiringkan kawat hingga $\pm 15\text{–}30^{\circ}$ (tergantung mesin dan desain guide); pembuatan sudut bebas (<em>relief/clearance angle</em>) 0,5°–2° pada die stamping agar potongan plat jatuh mulus; bentuk <em>land + taper</em> [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu U-V; sudut taper $\alpha$; die land height.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aplikasi tipikal: potong lurus vertikal bagian <em>land</em> (3–5 mm) untuk ketahanan asah ulang, diikuti sudut miring taper ke bawah untuk membuang slug hasil stempel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: die blanking washer baja memerlukan lubang lurus 3 mm di atas lalu taper 1° ke bawah agar ratusan kepingan washer per menit tidak menyumbat rongga die [S-3]. Latihan: jelaskan keterbatasan maksimal ketebalan potong saat sudut kemiringan kawat diperbesar hingga 20°.</p>
  <h4>Batas Cakupan</h4><p>Pemrograman CAM 4-sumbu rinci di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan EDM dan mengantar masuk ke Laser Cutting di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan pengurangan diameter lubang/perubahan ukuran akibat posisi referensi bidang Z saat memotong taper.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Prinsip Fisika Laser Cutting (CO₂ dan Fiber)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar pemotongan termal menggunakan berkas laser daya tinggi, membandingkan panjang gelombang CO₂ (10,6 μm) dan Fiber (1,06 μm) serta parameter fokus optik.</p>
  <details>
  <summary><h3>A. Spektrum Panjang Gelombang, Daya, dan Perbedaan CO₂ vs Fiber</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan laser CO₂ dan Fiber dari efisiensi konversi listrik-optik, penyerapan material logam vs non-logam, dan biaya perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih laser CO₂ atau Fiber secara tepat berdasarkan jenis material (logam reflektif, baja, akrilik/kayu).</p>
  <h4>Poin bahasan</h4><p>Laser CO₂ ($\lambda = 10,6\,\mu\text{m}$, efisiensi wall-plug ~8–12%, diserap baik oleh non-logam seperti akrilik/kayu/kain, cermin optik); Laser Fiber ($\lambda = 1,06\,\mu\text{m}$, efisiensi ~30–40%, diserap sangat baik oleh baja &amp; logam reflektif seperti tembaga/kuningan/aluminium, transmisi serat optik bebas kalibrasi cermin) [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda$ ($\mu$m); efisiensi wall-plug (%); penyerapan optik (absorptance).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan cepat: untuk memotong pelat baja, stainless, aluminium, kuningan → Fiber laser; untuk memotong akrilik bening, kayu, kulit, MDF → CO₂ laser.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: akrilik bening hampir transparan bagi panjang gelombang Fiber $1,06\,\mu\text{m}$ sehingga menembus tanpa memotong, sedangkan CO₂ $10,6\,\mu\text{m}$ langsung menguapkannya bersih seperti api kaca [S-2]. Latihan: bandingkan keunggulan biaya energi tahunan Fiber 4 kW vs CO₂ 4 kW untuk bengkel plat baja.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fisika kuantum inversi populasi atau rongga resonator secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat parameter optik dan gas bantu pada Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memotong lembaran akrilik bening dengan mesin Fiber laser logam berdaya tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Geometri Berkas Optik: Fokus, Rayleigh Length, dan Kerf Width</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ukuran titik fokus ($d_f$), kedalaman fokus (Rayleigh length $z_R$), dan lebar celah potong (kerf).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh panjang fokus lensa terhadap kecepatan pelat tipis vs kelurusan pelat tebal.</p>
  <h4>Poin bahasan</h4><p>Hubungan panjang fokus lensa ($f$) terhadap diameter titik fokus ($d_f$) dan kedalaman fokus ($2 z_R$): lensa pendek ($f=100\text{–}125\text{ mm}$) menghasilkan titik kecil &amp; rapat untuk pelat tipis cepat; lensa panjang ($f=190\text{–}250\text{ mm}$) memberi fokus dalam untuk pelat tebal lurus [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>$d_f$ (spot diameter, mm); $z_R$ (Rayleigh length, mm); lebar kerf $w_k$ (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan optik praktis: letakkan posisi fokus tepat di permukaan atas untuk pemotongan oksigen baja karbon, sedikit di bawah permukaan (negatif) untuk pemotongan nitrogen stainless/aluminium agar aliran gas melebar membuka kerf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai lensa terlalu pendek untuk pelat stainless 12 mm menyebabkan berkas langsung melebar setelah titik tengah sehingga terbentuk kerak (dross) berat di sisi bawah [S-2]. Latihan: jelaskan trade-off antara titik fokus ekstra kecil dan toleransi variasi tinggi lembaran bergelombang.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan difraksi Gaussian $M^2$ lanjutan.</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada penetapan kerf compensation Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memotong pelat baja bergelombang tanpa sensor fokus kapasitif aktif sehingga lebar kerf berubah-ubah sepanjang lintasan.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Pembuangan Material: Fusion, Sublimation, dan Reaktif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga rezim pemotongan laser berdasarkan reaksi kimia dengan gas bantu (O₂, N₂, udara).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemotongan oksidasi reaktif (eksotermis) dari pemotongan leleh inert (bersih bebas oksida).</p>
  <h4>Poin bahasan</h4><p>Tiga mekanisme: (1) <em>Vaporization/sublimation</em> (kayu, akrilik — langsung jadi uap), (2) <em>Melt-and-blow/fusion cutting</em> (memakai gas inert N₂ bertekanan tinggi 10–20 bar meniup lelehan — tepi perak bersih siap las), (3) <em>Reactive/oxygen cutting</em> (O₂ bereaksi eksotermis dengan baja menambah panas potong, tekanan rendah 0,5–2 bar, tepi ada oksida hitam tipis) [S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan gas bantu (bar); oksida tepi; kecepatan eksotermis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: untuk baja karbon tebal gunakan O₂ agar daya laser cukup; untuk stainless &amp; aluminium atau tepi yang langsung akan dicat/dilas tanpa bersihkan oksida gunakan N₂ bertekanan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja lunak 20 mm dapat dipotong cepat dengan laser 4 kW menggunakan oksigen reaktif, namun pinggiran oksidanya harus dibersihkan dulu sebelum dicat agar cat tidak mengelupas [S-4]. Latihan: sebutkan mengapa oksigen tidak cocok untuk memotong aluminium murni.</p>
  <h4>Batas Cakupan</h4><p>Parameter lengkap gas bantu dibahas lebih rinci di Bab 7.B.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait dengan klasifikasi tepi ISO 9013 Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan pemotongan oksigen pada stainless steel sehingga terbentuk terak tebal hitam dan korosi dini di pinggiran.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Energi Sederhana dan Estimasi Kecepatan Potong Laser</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi kecepatan potong linier ($v$) menggunakan model neraca energi termal sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan kecepatan potong akibat perubahan daya laser, ketebalan pelat, atau lebar kerf.</p>
  <h4>Poin bahasan</h4><p>Model neraca energi 1D: $P_{\text{abs}} = \eta \cdot P = w_k \cdot t \cdot v \cdot E_{\text{spec}}$ [S-2]; ketergantungan linier terhadap daya serap dan berbanding terbalik terhadap ketebalan $t$ serta lebar kerf $w_k$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P$ (W); $\eta$ (absorptivitas); $w_k$ (mm); $t$ (mm); $E_{\text{spec}}$ ($\text{J/mm}^3$); $v$ (mm/s atau m/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus estimasi: $v = \frac{\eta P}{w_k t E_{\text{spec}}}$. Dengan $P=2.000\text{ W}$, $\eta=0,65$, $w_k=0,20\text{ mm}$, $t=4,0\text{ mm}$, $E_{\text{spec}}=40\text{ J/mm}^3$, diperoleh $v = 40,62\text{ mm/s} = 2,44\text{ m/min}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggandakan ketebalan pelat dari 4 mm menjadi 8 mm pada daya tetap memangkas kecepatan potong menjadi setengahnya (sekitar $1,22\text{ m/min}$) bila lebar kerf tetap [S-2]. Latihan: hitung kenaikan daya laser yang diperlukan agar pelat 6 mm dapat dipotong secepat pelat 4 mm di atas.</p>
  <h4>Batas Cakupan</h4><p>Merupakan estimasi batas awal; pemotongan eksotermis oksigen memiliki tambahan energi kimia sehingga kecepatan riil lebih tinggi.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam perbandingan produktivitas laser vs AWJ di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kecepatan potong terlalu tinggi melebihi batas neraca energi sehingga berkas tidak menembus dasar pelat.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi Balik (Back Reflection) dan Proteksi Sumber Optik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya pantulan balik sinar laser saat memotong logam reflektif tinggi (tembaga, kuningan, aluminium).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali langkah pengamanan sumber laser dari kerusakan optik akibat pantulan cermin.</p>
  <h4>Poin bahasan</h4><p>Mengapa logam non-ferro mengilap (tembaga, kuningan, perak, aluminium) memantulkan sebagian besar sinar sebelum meleleh; risiko kerusakan serat/dioda optik (<em>back reflection</em>); teknologi isolator optik pada laser Fiber modern serta penggunaan parameter piercing khusus [S-1].</p>
  <h4>Definisi &amp; notasi</h4><p>Reflektivitas optik (%); back reflection sensor; optical isolator.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur aman: (1) pastikan mesin memiliki sensor/isolator back reflection sebelum memotong kuningan/tembaga, (2) hindari posisi tegak lurus diam saat mulai piercing dengan daya rendah tanpa gas bantu aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong lembaran tembaga 3 mm menggunakan laser Fiber tua tanpa isolator optik dapat langsung memutus kabel serat optik pengirim [S-1]. Latihan: sebutkan mengapa laser Fiber jauh lebih aman terhadap logam reflektif dibanding laser CO₂ klasik.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas desain elektronik sensor photodioda internal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keselamatan proses optik sebelum parameter praktis Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh mesin laser logam aman dipakai untuk memotong kuningan tebal tanpa memeriksa rating refleksi pabrikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Parameter Proses Laser Cutting: Daya, Nosel, dan Gas Bantu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penyetelan praktis daya laser kontinu vs pulsa, pemilihan diameter dan jenis nosel, serta pengaturan tekanan gas bantu O₂, N₂, dan udara tekan.</p>
  <details>
  <summary><h3>A. Mode Kontinu (CW) vs Pulsa dan Frekuensi Modulasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemakaian gelombang kontinu untuk potong lurus cepat dari mode pulsa untuk sudut tajam, lubang kecil, dan piercing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih mode CW atau pulsa berdasarkan geometri sudut dan ketebalan pelat.</p>
  <h4>Poin bahasan</h4><p>Mode CW (Continuous Wave — masukan energi maksimal untuk lintasan panjang cepat); mode pulsa (frekuensi Hz dan duty cycle % — menekan akumulasi panas di sudut tajam/detail sempit dan menurunkan risiko terbakar) [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>CW vs Pulsed; duty cycle (%); frekuensi modulasi (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman praktis: aktifkan CW pada garis lurus panjang; turunkan ke mode pulsa 50–1000 Hz saat memotong lubang berdiameter &lt; ketebalan pelat atau saat melaju pelan di tikungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sudut tajam 90° pada pelat baja 3 mm menjadi meleleh tumpul saat dipotong CW penuh; beralih ke mode pulsa menjaga sudut tetap tajam [S-2]. Latihan: jelaskan efek menaikkan frekuensi pulsa mendekati kHz pada tampilan riak tepi potongan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas laser femtosecond/picosecond ultra-singkat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fisika berkas Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan daya puncak tetap 100% di tikungan lambat sehingga panas menumpuk dan membakar tepi sudut.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Gas Bantu: Oksigen, Nitrogen, dan Udara Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jenis, kemurnian, dan tekanan gas bantu berdasarkan kebutuhan tepi bebas oksida, kecepatan, dan biaya operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih gas bantu paling ekonomis dan tepat mutu untuk baja karbon, stainless, dan aluminium.</p>
  <h4>Poin bahasan</h4><p>Oksigen (O₂, 0,5–2 bar, membantu reaksi eksotermis pada baja karbon, tepi oksida gelap); Nitrogen (N₂, kemurnian &ge;99,95%, tekanan tinggi 10–20 bar, tepi perak bebas oksida siap las/cat, biaya gas tinggi); Udara tekan kering (opsi hemat untuk pelat tipis saat tepi oksida tipis dapat diterima) [S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kemurnian gas (%); tekanan potong (bar); oksida tepi; flow rate (L/min).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemilihan: baja tebal &gt;6 mm → O₂; stainless/aluminium siap las → N₂ tekanan tinggi; baja tipis &lt;3 mm murah &amp; dicat ulang → udara tekan kering bebas oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bengkel plat stainless beralih ke generator nitrogen di tempat karena biaya tabung N₂ pada tekanan 16 bar mencapai porsi terbesar biaya operasi per jam [S-4]. Latihan: evaluasi trade-off antara memakai O₂ dan N₂ untuk baja lunak 3 mm yang akan langsung dilapisi powder coating.</p>
  <h4>Batas Cakupan</h4><p>Kualitas tepi terukur mengikuti klasifikasi ISO 9013 Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti mekanisme pemotongan Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan udara tekan yang masih lembap/berminyak sehingga mengotori lensa pelindung optik (protective window) dalam hitungan jam.</p>
  </details>
  <details>
  <summary><h3>C. Desain Nosel (Single vs Double Layer) dan Standoff Distance</h3></summary>
  <p><strong>Catatan:</strong> Memilih ukuran lubang nosel, tipe single vs double nozzle, serta jarak nosel terhadap permukaan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyetel standoff distance dan centering berkas laser di tengah lubang nosel secara tepat.</p>
  <h4>Poin bahasan</h4><p>Single nozzle (aliran supersonik terarah untuk pemotongan nitrogen bertekanan tinggi); double nozzle (lapisan luar menstabilkan jet oksigen bertekanan rendah); diameter orifice tipikal 1,0–3,0 mm; standoff distance 0,5–1,2 mm [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Standoff distance (mm); nozzle diameter $d_n$ (mm); concentricity.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP centering (tape shot test): tempelkan selotip transparan pada ujung nosel → tembak pulsa daya sangat rendah → pastikan lubang titik berada tepat di tengah lingkaran nosel (jika miring, setel sekrup optik X-Y).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika berkas laser bergeser 0,3 mm dari pusat nosel, satu sisi potongan selalu menghasilkan kerak kasar sementara sisi lawannya halus [S-2]. Latihan: tentukan jenis nosel (single vs double) dan ukuran lubang awal untuk pemotongan N₂ pelat stainless 3 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas simulasi CFD aliran supersonik di dalam nosel.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat dross dan striation di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji concentricity nosel setiap kali habis mengganti nosel yang sempat tersenggol pelat.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Piercing (Normal, Burst, Ramp) dan Lead-in/Lead-out</h3></summary>
  <p><strong>Catatan:</strong> Mengatur teknik penembusan awal pelat serta lintasan masuk-keluar agar lubang tembus tidak meninggalkan bekas di tepi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang lintasan lead-in/lead-out pada sisi buangan (scrap) untuk melindungi dimensi komponen.</p>
  <h4>Poin bahasan</h4><p>Masalah piercing pelat tebal (percikan logam cair menyembur ke atas mengotori lensa); strategi bertahap (<em>multi-stage piercing</em> dengan daya bertingkat dan tekanan bertahap); fungsi <em>lead-in</em> (busur/garis dari sisi scrap menuju kontur) dan <em>lead-out</em> [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Piercing time (s); lead-in arc radius (mm); scrap side.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan gambar CAM: letakkan selalu lead-in di sisi dalam untuk lubang dan sisi luar untuk profil luar; pada pelat tebal gunakan busur pendek 2–4 mm agar tidak ada tanda bekas bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mulai memotong lingkaran $\varnothing 20\text{ mm}$ tepat di tepi keliling tanpa lead-in meninggalkan titik kawah berlubang akibat percikan piercing [S-2]. Latihan: gambar rencana lead-in untuk pelat kotak yang memiliki satu lubang slot dan satu sudut luar tajam.</p>
  <h4>Batas Cakupan</h4><p>Pengaturan nesting dan pemanfaatan micro-joint dijelaskan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi tepi ISO 9013 pada kontur tertutup.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan titik piercing tepat di garis potong komponen fungsional yang menjadi permukaan segel.</p>
  </details>
  <details>
  <summary><h3>E. Pemotongan Pelat Tipis vs Menengah dan Batas Ketebalan Praktis</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas ketebalan ekonomis laser CO₂ dan Fiber terhadap daya mesin (1–12 kW) serta risiko tirus dan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah ketebalan pelat masih berada pada rentang efektif laser atau sebaiknya dialihkan ke plasma/AWJ.</p>
  <h4>Poin bahasan</h4><p>Rentang praktis tipikal Fiber 3–6 kW: baja karbon O₂ hingga 20–25 mm, stainless/aluminium N₂ optimal 0,5–16 mm; pelat sangat tebal (&gt;25–30 mm) mulai kehilangan efisiensi kecepatan dan kualitas tepi dibanding AWJ/plasma [S-1, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas ketebalan ekonomis (mm); kerf taper pelat tebal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemilihan ketebalan: cek tabel kapasitas produsen mesin → evaluasi apakah waktu piercing dan risiko dross masih wajar → bandingkan biaya per meter potong dengan plasma/AWJ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat aluminium 30 mm dapat ditembus laser daya raksasa 12 kW, namun AWJ sering lebih murah dan bebas distorsi panas untuk volume produksi kecil [S-4]. Latihan: tentukan batas ketebalan baja lunak di mana pemotongan oksigen laser mulai lebih lambat dibanding plasma definisi tinggi.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ekonomi penuh laser vs AWJ ada di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemampuan mesin ke perencanaan proses Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim laser 1,5 kW mampu memotong mulus pelat baja 20 mm hanya dengan memperlambat kecepatan hingga merayap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Strategi CAM, Nesting, Kerf Compensation, dan Efisiensi Pelat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas persiapan file CAD/DXF untuk pemotongan laser: kompensasi kerf, penataan tata letak nesting, common-line cutting, dan pengendalian distorsi termal.</p>
  <details>
  <summary><h3>A. Validasi File CAD/DXF dan Kompensasi Lebar Kerf</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kontur tertutup rapi dan menerapkan pergeseran lintasan sebesar setengah lebar kerf ($w_k/2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung offset lintasan luar/dalam dan mendiagnosis kesalahan kontur terbuka sebelum pemotongan.</p>
  <h4>Poin bahasan</h4><p>Kriteria file DXF/DWG bersih (tanpa garis ganda/overlapping, busur mulus, kontur tertutup); lebar kerf khas laser Fiber 0,10–0,25 mm (lebih sempit dari CO₂/plasma/AWJ); aturan kompensasi kerf otomatis di CAM [S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerf width $w_k$ (mm); kerf offset $w_k/2$; duplicate line.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus dimensi potong: tanpa kompensasi, kontur luar mengecil sebesar $w_k$ dan lubang dalam membesar sebesar $w_k$. Atur offset CAM ke luar $+w_k/2$ (profil luar) dan ke dalam $-w_k/2$ (lubang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika lebar kerf $0,20\text{ mm}$ dan kompensasi lupa diaktifkan, slot $10,00\text{ mm}$ akan tercetak selebar $10,20\text{ mm}$ [S-4]. Latihan: hitung ukuran garis pusat sinar untuk membuat pasak selebar $25,00\text{ mm}$ dan lubang $25,00\text{ mm}$ dengan $w_k = 0,18\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula secara prinsip pada pemotongan AWJ (dengan kerf lebih lebar ~0,8–1,2 mm).</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi dimensi ISO 9013 pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengirim file DXF penuh garis ganda hasil ekspor CAD 3D sehingga laser memotong lintasan yang sama dua kali dan membakar tepi.</p>
  </details>
  <details>
  <summary><h3>B. Nesting Otomatis, Pemanfaatan Material, dan Common-Line Cutting</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tata letak komponen di lembaran pelat untuk meminimalkan limbah (scrap) sekaligus mencegah tumbukan kepala nosel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efisiensi pemanfaatan lembaran (sheet utilization %) dan mengevaluasi kelayakan common-line cutting.</p>
  <h4>Poin bahasan</h4><p>Strategi <em>nesting</em> (putar sudut bebas 0–360° jika arah serat rolling tidak kritis); <em>common-line cutting</em> (dua bagian persegi berbagi satu garis potong tunggal — hemat gas dan waktu); jarak minimal antar-komponen (bridge spacing $\ge 1,5\times t$) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Sheet utilization ($\eta_{\text{sheet}} = A_{\text{part}}/A_{\text{sheet}} \times 100\%$); common-line; kerangka sisa (skeleton).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nesting: untuk lembaran standar $1.220\times2.440\text{ mm}$ ($2,98\text{ m}^2$), target utilisasi industri umumnya 75–88%. Pakai common-line hanya untuk bagian lurus yang toleransi sudutnya mengizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menggunakan common-line cutting pada susunan 100 pelat dasar persegi $100\times100\text{ mm}$ memangkas panjang jalur potong hampir 45% dan menghemat banyak waktu piercing [S-2]. Latihan: hitung utilisasi lembar $1.000\times2.000\text{ mm}$ bila diisi 120 komponen dengan luas masing-masing $12.500\text{ mm}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma heuristik perangkat lunak nesting.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada perhitungan biaya per komponen Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan komponen terlalu rapat tanpa menyisakan kerangka sisa kaku sehingga pelat melenting dan menabrak nosel.</p>
  </details>
  <details>
  <summary><h3>C. Micro-Joint (Tabs), Pencegahan Komponen Terjungkit, dan Urutan Potong</h3></summary>
  <p><strong>Catatan:</strong> Mencegah komponen kecil terjungkit (<em>tip-up</em>) menabrak kepala laser menggunakan tab penghubung kecil dan urutan potong dalam-ke-luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah/lebar micro-joint serta menyusun urutan pemotongan yang aman.</p>
  <h4>Poin bahasan</h4><p>Bahaya <em>tip-up</em> (potongan kecil jatuh miring ke kisi meja slat dan ditabrak nosel berkecepatan tinggi); fungsi <em>micro-joint/tab</em> (lebar 0,3–1,0 mm yang menahan komponen tetap di lembaran); aturan wajib memotong fitur dalam (lubang) lebih dulu sebelum kontur luar [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Micro-joint width (mm); tip-up crash; inside-out cut order.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist urutan potong: (1) seluruh lubang/slot dalam → (2) kontur luar bagian kecil dengan micro-joint → (3) kontur luar bagian besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen washer berdiameter 30 mm yang dipotong di atas kisi slat berjarak 50 mm rawan terjungkit ke atas saat terlepas; memasang 2 micro-joint 0,4 mm menahannya rata hingga lembaran diangkat [S-2]. Latihan: sebutkan dampak kualitas jika kontur luar dipotong terlebih dahulu sebelum lubang tengahnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas otomatisasi robot sortir pelat.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan mekanis kepala potong Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Memasang micro-joint terlalu lebar (mis. 3 mm) pada pelat stainless 3 mm sehingga pekerja butuh gerinda berat hanya untuk melepas komponen.</p>
  </details>
  <details>
  <summary><h3>D. Manajemen Panas dan Pencegahan Distorsi Termal Pelat Tipis</h3></summary>
  <p><strong>Catatan:</strong> Mengatur distribusi urutan pemotongan (jump cutting) agar panas tidak menumpuk di satu sisi pelat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meminimalkan efek melengkung (<em>thermal bowing</em>) pada komponen panjang ramping.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi panas berulang di area padat menyebabkan ekspansi termal tak merata dan pelat membusur; strategi <em>thermal sequencing</em> (melompat antar-zona berjauhan); penggunaan <em>cool-cut/evaporate</em> lapisan oli tipis pada pelat tebal sebelum potong [S-1, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Thermal bowing (mm); kerataan (flatness — tidak diatur ISO 9013 [S-4]!); heat distribution.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah mitigasi: jangan memotong deretan 50 lubang kecil berurutan dari kiri ke kanan di satu ujung pelat ramping; selang-seling posisi potong agar suhu lembaran naik merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat panjang $1.500\times80\times2\text{ mm}$ dengan puluhan lubang di satu sisi melengkung 6 mm akibat penumpukan panas lokal; melompati urutan potong menurunkannya di bawah 1,5 mm [S-4]. Latihan: jelaskan mengapa ISO 9013 tidak mencakup toleransi kerataan (flatness) pelat hasil potong.</p>
  <h4>Batas Cakupan</h4><p>Standar kualitas tepi dibahas lengkap di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti kontrol panas mode pulsa Bab 7.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh distorsi pelat panjang akan hilang otomatis hanya dengan menaikkan tekanan gas nitrogen.</p>
  </details>
  <details>
  <summary><h3>E. Etching/Marking Laser dan Integrasi Identitas Produk</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan daya rendah pada mesin yang sama untuk menandai nomor seri, garis tekuk, atau teks panduan perakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan layer gambar CAD untuk marking (daya rendah cepat) dari cutting (daya penuh tembus).</p>
  <h4>Poin bahasan</h4><p>Keuntungan marking terintegrasi sebelum pemotongan (akurasi registrasi tinggi tanpa pindah mesin); parameter umum (daya rendah 5–15%, fokus teratur, kecepatan tinggi, gas bantu rendah); pencegahan salah potong pada garis tekuk [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laser etching vs engraving; layer color mapping; bend line notch.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur CAM: tetapkan warna layer berbeda (mis. biru untuk etching, merah untuk cutting); jalankan selalu operasi etching terlebih dahulu sebelum kontur potong terlepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menandai posisi lubang bor susulan dan arah tekuk dengan garis putus-putus etching menghemat waktu layout manual di bengkel fabrikasi [S-2]. Latihan: sebutkan mengapa garis marking tidak boleh diproses sesudah profil luar selesai dipotong.</p>
  <h4>Batas Cakupan</h4><p>Penandaan barcode/QR logam industri mendalam dengan laser MOPA di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup perencanaan CAM laser menuju inspeksi mutu ISO 9013 Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan operasi etching menggunakan layer yang lupa diatur daya rendah sehingga lembaran terpotong putus di garis tekuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kualitas Tepi Laser Cutting dan Standar ISO 9013</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas parameter kualitas tepi potong termal menurut ISO 9013:2017 (+ Amd 1:2024), diagnosis cacat striation dan dross, serta batas penerapannya.</p>
  <details>
  <summary><h3>A. Dua Metrik Inti ISO 9013: Ketegaklurusan (u) dan Kekasaran (Rz5)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan definisi resmi deviasi ketegaklurusan/tirus ($u$) dan kekasaran rata-rata profil ($R_{z5}$) dalam standar ISO 9013.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca kode rentang mutu ISO 9013 pada gambar teknik (mis. ISO 9013 - 23) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Edisi aktif: ISO 9013:2017 dengan Amendment 1 (September 2024) mencakup oxyfuel, plasma, dan laser cutting [S-4]; parameter $u$ (toleransi ketegaklurusan/angularitas termasuk tirus kerf, mm); parameter $R_{z5}$ (tinggi rata-rata profil kekasaran atas lima panjang cuplik, $\mu$m); angka rentang lebih kecil = lebih ketat/halus [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>$u$ (mm); $R_{z5}$ ($\mu$m); kelas rentang 1–4/5 (tergantung ketebalan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan spesifikasi gambar: cantumkan rentang kualitas hanya pada tepi fungsional (mis. tepi akan dilas atau disegel gasket); biarkan tepi tak terlihat mengikuti standar bengkel agar biaya tidak membengkak [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua metrik dinilai terpisah — sebuah tepi hasil laser bisa sangat tegak lurus ($u$ kecil) namun masih agak bergaris kasar ($R_{z5}$ sedang) [S-4]. Latihan: sebutkan 2 hal yang <strong>tidak</strong> diatur oleh ISO 9013 (kerataan/flatness pelat dan HAZ/pengerasan tepi).</p>
  <h4>Batas Cakupan</h4><p>Tabel angka batas milimeter spesifik wajib dirujuk langsung dari dokumen resmi ISO 9013:2017.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas pemotongan Bab 7–8 ke inspeksi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan 'potong standar ISO 9013' tanpa menyertakan angka rentang $u$ dan $R_{z5}$ yang diminta.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Cacat Dross (Kerak Bawah) dan Cara Mengatasinya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi penyebab menempelnya lelehan logam beku (dross/burr) di tepi bawah potongan dan langkah penyesuaiannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan dross akibat kecepatan terlalu cepat dari dross akibat kecepatan terlalu lambat atau fokus meleset.</p>
  <h4>Poin bahasan</h4><p>Ciri visual dross: (1) tetesan keras memanjang searah belakang → terlalu cepat / tekanan gas kurang; (2) kerak tebal terak rapuh/tepi atas meleleh → terlalu lambat / panas berlebih; (3) kerak lokal di satu sisi saja → centering nosel miring [S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Dross/burr; drag line lag; fokus terlalu tinggi/rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi cepat: pastikan nosel bersih &amp; terpusat → periksa kemurnian &amp; tekanan gas bantu → ubah posisi fokus bertahap $\pm 0,5\text{ mm}$ → sesuaikan kecepatan potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada stainless steel 4 mm dengan N₂, muncul burr tajam tipis yang mudah digores kuku menandakan posisi fokus sedikit terlalu tinggi atau tekanan gas turun [S-2]. Latihan: diagnosis penyebab dross hanya muncul pada arah gerak sumbu +X namun bersih pada arah −X.</p>
  <h4>Batas Cakupan</h4><p>Prosedur deburring mekanis lanjutan tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan uji centering Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menaikkan daya laser ke maksimum setiap kali melihat dross tanpa mengecek apakah dross tersebut justru akibat panas berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Striation (Garis Tarik), Drag Line Lag, dan Keseragaman Tepi</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis terbentuknya garis gelombang vertikal (striations) akibat osilasi hidrostatik lapisan lelehan dan gas bantu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh kecepatan potong dan daya terhadap kemiringan <em>drag line</em> dan kekasaran $R_{z5}$.</p>
  <h4>Poin bahasan</h4><p>Asal fisik striations: aliran gas periodik meniup logam cair yang terakumulasi di depan potong; parameter <em>drag line lag</em> (jarak ketinggalan garis bawah dibanding garis atas); semakin kencang potong, kemiringan drag line makin tajam [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Striation pitch; drag line lag ($n$, mm); osilasi lelehan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Optimasi permukaan: bila $R_{z5}$ melampaui batas spesifikasi, turunkan kecepatan potong 10–15% dan optimalkan kestabilan tekanan gas di dekat zona laminer.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepi potongan laser oksigen pelat 12 mm menampilkan garis lurus halus di sepertiga atas dan lebih miring kasar di sepertiga bawah akibat pelebaran berkas dan turbulensi gas [S-4]. Latihan: jelaskan mengapa tepi yang terlalu kasar perlu dihilangkan sebelum proses powder coating.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan ketidakstabilan dinamika fluida lelehan.</p>
  <h4>Keterkaitan</h4><p>Mendukung evaluasi ISO 9013 Subbab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap striation mikro bisa dihilangkan total hingga setara pemesinan gerinda hanya dengan menyetel ulang kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Zona Pengaruh Panas (HAZ) dan Pengerasan Tepi Baja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak pengerasan termal tipis di tepi potong laser pada proses lanjut (tekuk, bor, las, atau pelapisan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengantisipasi keretakan saat penekukan atau keausan mata bor pada tepi hasil potong laser.</p>
  <h4>Poin bahasan</h4><p>Lapisan HAZ tipis (~0,05–0,3 mm pada laser) dapat membentuk martensit keras di tepi baja karbon sedang/tinggi; risiko retak tepi saat <em>press brake bending</em> atau mata tap/bor cepat patah pada lubang kecil [S-1, S-4]; pengaruh oksida terhadap adhesi cat/las.</p>
  <h4>Definisi &amp; notasi</h4><p>HAZ width (mm); edge hardening; micro-edge cracking.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tindakan pencegahan: bila lubang kecil (&lt;8 mm) akan di-tap ulir, potong sedikit lebih kecil lalu bor/ream buang lapisan keras; untuk baja karbon yang akan ditekuk tajam, lakukan deburring/chamfer halus di sisi tarik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mata tap M6 langsung patah di lubang kedua pada pelat baja C45 hasil potong laser oksigen karena dinding lubang mengeras membentuk kulit martensit tipis [S-4]. Latihan: sebutkan mengapa nitrogen lebih disukai dibanding oksigen untuk tepi stainless yang akan langsung dilas TIG.</p>
  <h4>Batas Cakupan</h4><p>Metalurgi fasa baja rinci merujuk rumpun Material dan Metalurgi.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pembandingan proses dingin AWJ di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil potong laser pada semua jenis baja selalu cukup lunak untuk langsung di-tap ulir tanpa uji kekerasan tepi.</p>
  </details>
  <details>
  <summary><h3>E. Inspeksi Tepi, Pengukuran Profil, dan Pencatatan RFQ</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist pemeriksaan kualitas potongan laser serta informasi teknis wajib pada dokumen penawaran/RFQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis spesifikasi RFQ laser cutting yang jelas, terukur, dan menghindari kesalahpahaman toleransi.</p>
  <h4>Poin bahasan</h4><p>Alat ukur praktis: siku presisi/mikrometer/shadowgraph untuk $u$ (tirus), roughness comparator atau profilometer untuk $R_{z5}$, kaliper/gauge untuk dimensi lubang; daftar pertanyaan kunci pada vendor (rentang ISO 9013, gas bantu, deburring) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>RFQ checklist; edge comparator; deburring note.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format catatan RFQ ringkas: sebutkan (1) material &amp; ketebalan, (2) toleransi umum (mis. ISO 2768), (3) rentang ISO 9013 hanya pada tepi kritis, (4) jenis gas wajib jika relevan (N₂ bebas oksida), (5) instruksi deburring.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menambahkan satu baris 'edge cut with N₂, oxide-free, ISO 9013 range 23 on gasket face' mencegah vendor mengirim komponen berkerak oksida [S-4]. Latihan: perbaiki sebuah kalimat RFQ kabur 'minta potongan laser rapi dan presisi' menjadi spesifikasi terukur.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian Laser Cutting (Bab 6–9).</p>
  <h4>Keterkaitan</h4><p>Mengantar transisi menuju proses pemotongan dingin AWJ di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menuntut semua sisi tersembunyi memiliki mutu tertinggi ISO 9013 kelas 1 sehingga harga produksi melambung tidak perlu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Prinsip Fisika Waterjet dan Abrasive Waterjet (AWJ)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pemotongan dingin berkecepatan supersonik menggunakan air bertekanan ultra-tinggi (300–600 MPa) dan partikel abrasif garnet.</p>
  <details>
  <summary><h3>A. Perbedaan Pure Waterjet (WJ) vs Abrasive Waterjet (AWJ)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pemotongan air murni untuk material lunak dari pemotongan air-abrasif untuk logam keras, keramik, dan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih WJ atau AWJ berdasarkan kekerasan dan ketangguhan material target.</p>
  <h4>Poin bahasan</h4><p>Pure WJ (orifice $\varnothing 0,10\text{–}0,25\text{ mm}$, tekanan ~300–400 MPa, khusus karet, busa, makanan, kertas, gasket tipis); AWJ (air murni dicampur partikel garnet di <em>mixing chamber</em> dan dipercepat dalam <em>focusing tube</em> untuk memotong baja, titanium, granit, kaca, CFRP) [S-2, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>WJ (Pure Waterjet); AWJ (Abrasive Waterjet); orifice; mixing tube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: material lunak elastis/berpori &amp; tanpa partikel asing → WJ; semua logam, batu, kaca, keramik, komposit serat karbon → AWJ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gasket karet nitril 3 mm dipotong bersih dengan Pure WJ tanpa meninggalkan pasir di serat karet, sementara baja perkakas 50 mm mutlak memerlukan AWJ [S-5]. Latihan: sebutkan mengapa Pure WJ tidak mampu memotong pelat aluminium 5 mm secara ekonomis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan erosi partikel nano.</p>
  <h4>Keterkaitan</h4><p>Prasyarat sistem pompa dan parameter AWJ di Bab 11–12.</p>
  <h4>Kesalahan umum</h4><p>Memakai abrasive waterjet untuk memotong busa kemasan terbuka sehingga partikel pasir garnet terjebak permanen di dalam pori.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Bernoulli dan Kecepatan Semburan Supersonik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan teoritis dan aktual semburan air dari tekanan pompa menggunakan hukum Bernoulli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $v_j$, debit air $Q$, dan daya hidrolik pancaran dari tekanan pompa $P$ dan diameter orifice.</p>
  <h4>Poin bahasan</h4><p>Kecepatan ideal $v_{\text{ideal}} = \sqrt{2P/\rho}$ [S-5]; faktor koefisien buang/gesekan $C_d \approx 0,85\text{–}0,92$; debit volumetrik $Q = C_d A_{\text{orif}} v_{\text{ideal}}$; konversi tekanan 1 MPa = 10 bar (400 MPa = 4.000 bar $\approx 58.000\text{ psi}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$P$ (Pa atau MPa); $\rho = 1.000\text{ kg/m}^3$; $v_j$ (m/s); $Q$ (L/min); $P_{\text{hyd}} = P \cdot Q$ (kW).</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh hitung: pada $P = 400\text{ MPa}$ ($400\times10^6\text{ Pa}$), $v_{\text{ideal}} = \sqrt{2\times400\times10^6 / 1000} = 894,4\text{ m/s}$ (hampir Mach 2,6!). Dengan $C_d = 0,90$, $v_{\text{act}} = 805,0\text{ m/s}$. Untuk $d_{\text{orif}} = 0,25\text{ mm}$, $Q = 2,37\text{ L/min}$ dan $P_{\text{hyd}} = 15,8\text{ kW}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan tekanan dari 400 MPa ke 600 MPa menaikkan kecepatan ideal menjadi $\sqrt{1,5} = 1,22\times$ lipat (~1.095 m/s) sehingga kecepatan potong melonjak drastis [S-5]. Latihan: hitung kecepatan ideal dan debit air bila tekanan turun ke 300 MPa dengan orifice yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kompresibilitas air kecil pada tekanan ultra-tinggi (&gt;400 MPa) untuk penyederhanaan pembelajaran.</p>
  <h4>Keterkaitan</h4><p>Menentukan energi kinetik partikel abrasif pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi MPa ke Pa atau diameter mm ke meter saat menghitung kecepatan dan debit hidrolik.</p>
  </details>
  <details>
  <summary><h3>C. Mekanisme Erosi Abrasif pada Material Ulet vs Rapuh</h3></summary>
  <p><strong>Catatan:</strong> Membedakan cara partikel garnet mengikis logam ulet (pemotongan mikro/shearing) dari kaca/keramik rapuh (retak mikro).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pengaruh sudut tumbukan dan kekerasan abrasif terhadap laju erosi berbagai material.</p>
  <h4>Poin bahasan</h4><p>Material ulet (baja, aluminium, titanium): erosi dominan oleh gesekan dan pemotongan mikro sudut landai (<em>cutting wear</em> di zona atas &amp; <em>deformation wear</em> di zona bawah); material rapuh (kaca, granit, keramik): erosi dominan oleh retakan tumbukan tegak lurus [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Cutting wear vs deformation wear; hardness ratio $H_a / H_w$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan abrasif: kekerasan partikel abrasif ($H_a$, mis. garnet Mohs 7,5–8,0) harus melebihi kekerasan benda kerja untuk efisiensi optimal; untuk keramik ultra-keras kadang dipakai aluminium oksida/SiC khusus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kaca tempered <strong>tidak boleh</strong> dipotong dengan AWJ karena retakan tumbukan awal langsung melepaskan tegangan sisa internal dan meledakkan seluruh lembaran menjadi serpihan [S-5]. Latihan: bedakan mekanisme pembuangan material AWJ pada pelat baja lunak vs lempeng granit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas derivasi matematis model Finnie/Bitter secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan asal striation AWJ di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memotong kaca tempered jadi menggunakan AWJ.</p>
  </details>
  <details>
  <summary><h3>D. Rasio Pencampuran Abrasif (Abrasive Loading Ratio) &amp; Garnet</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan laju aliran massa abrasif ($\dot{m}_a$) terhadap kecepatan air dan efisiensi transfer momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio pencampuran $R = \dot{m}_a / \dot{m}_w$ dan memahami titik optimumnya.</p>
  <h4>Poin bahasan</h4><p>Ukuran mesh garnet umum: <strong>80 mesh</strong> (standar serbaguna), <strong>50 mesh</strong> (potong cepat kasar tebal), <strong>120–220 mesh</strong> (presisi detail mikro/halus); transfer momentum dari air ke partikel abrasif; kejenuhan jika $\dot{m}_a$ terlalu tinggi (kecepatan partikel turun) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_a$ (kg/min); $\dot{m}_w$ (kg/min); $R = \dot{m}_a / \dot{m}_w$; mesh size.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio: dengan debit air $Q = 2,37\text{ L/min}$ ($\dot{m}_w \approx 2,37\text{ kg/min}$) dan laju garnet $\dot{m}_a = 0,35\text{ kg/min}$, diperoleh $R = 0,35 / 2,37 = 0,148$ (14,8%).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan laju garnet secara berlebihan dari $0,35$ ke $0,80\text{ kg/min}$ justru dapat memperlambat potong karena ruang mixing tube tersumbat dan partikel saling bertabrakan [S-5]. Latihan: pilih ukuran mesh garnet paling pas untuk memotong roda gigi baja tipis 3 mm vs balok granit 60 mm.</p>
  <h4>Batas Cakupan</h4><p>Pemulihan/daur ulang garnet dibahas ringkas pada pengelolaan limbah Bab 17.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam optimasi biaya abrasif per menit di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap makin banyak pasir abrasif selalu makin cepat memotong padahal melampaui rasio optimum justru membuang biaya.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan Proses Dingin (Zero HAZ) untuk Material Peka Panas</h3></summary>
  <p><strong>Catatan:</strong> Menekankan nilai strategis ketiadaan zona pengaruh panas (HAZ) pada paduan dirgantara, komposit, dan baja sudah di-hardening.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan aplikasi di mana ketiadaan HAZ menjadikan AWJ unggul mutlak dibanding laser dan plasma.</p>
  <h4>Poin bahasan</h4><p>Suhu lokal tepi potong tetap mendekati suhu air tangki (tanpa pelelehan, pengerasan tepi, maupun emisi asap beracun logam); cocok untuk CFRP, titanium, aluminium seri 7075, dan material berlapis (<em>multi-layer sandwich</em>) [S-1, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Zero HAZ; tanpa pengerasan tepi; delaminasi komposit saat piercing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peringatan khusus komposit: pada CFRP berlapis, tetap gunakan teknik <em>low-pressure piercing</em> atau bor awal (<em>pre-drill</em>) agar jet bertekanan tinggi tidak membuka delaminasi antar-lapisan serat saat mulai menembus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong blank bilah aluminium dirgantara 7075-T6 dengan AWJ menjaga sifat mekanik temper T6 utuh hingga tepat di pinggiran tepi tanpa memerlukan proses gerinda membuang HAZ [S-5]. Latihan: sebutkan 3 alasan mengapa bengkel komposit dirgantara lebih memilih AWJ daripada laser CO₂.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitas tepi dan kompensasi tirus dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup fisika dasar menuju sistem pompa &amp; kepala potong Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan risiko delaminasi awal saat menembus (piercing) pelat serat karbon berlapis dengan tekanan penuh 400 MPa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Sistem Pompa, Kepala Potong, dan Parameter Operasi AWJ</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perangkat keras utama mesin AWJ (pompa intensifier vs direct-drive, orifice, focusing tube) serta pengendalian keausan komponen habis pakai.</p>
  <details>
  <summary><h3>A. Pompa Tekanan Tinggi: Intensifier vs Direct-Drive (Crankshaft)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arsitektur pompa hidrolik intensifier (tekanan hingga 600 MPa) dari pompa mekanis direct-drive (efisiensi tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih jenis pompa sesuai kebutuhan tekanan puncak, efisiensi listrik, dan kemudahan perawatan.</p>
  <h4>Poin bahasan</h4><p>Pompa <em>intensifier</em> (hidrolik menggerakkan piston rasio luas ~20:1, tekanan sangat tinggi 400–600 MPa, sedikit fluktuasi pulsa diredam akumulator); pompa <em>direct-drive</em> (piston digerakkan langsung motor crankshaft seperti pompa cuci mobil skala raksasa, efisiensi listrik ~85–90%, batas umum ~380–415 MPa) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensifikasi; efisiensi energi; akumulator peredam pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemilihan: produksi nonstop pelat tebal/kecepatan ultra → intensifier; biaya listrik hemat &amp; perawatan mekanis sederhana di bengkel menengah → direct-drive.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pompa intensifier berkapasitas 37 kW (50 HP) dengan rasio 20:1 mengubah tekanan oli hidrolik 20 MPa menjadi tekanan air 400 MPa [S-5]. Latihan: jelaskan fungsi vital tabung akumulator pada pompa intensifier.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas perawatan seal piston tekanan tinggi secara detail pabrikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat pasokan tekanan stabil pada kepala potong Subbab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kualitas penyaringan air masuk (total dissolved solids/kesadahan) sehingga seal dan orifice hancur dini.</p>
  </details>
  <details>
  <summary><h3>B. Orifice (Ruby/Sapphire/Diamond) dan Mixing/Focusing Tube</h3></summary>
  <p><strong>Catatan:</strong> Memahami peran komponen habis pakai presisi di dalam kepala potong serta dampak keausannya terhadap lebar kerf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun jadwal inspeksi dan penggantian orifice dan focusing tube berdasarkan gejala kualitas tepi.</p>
  <h4>Poin bahasan</h4><p>Orifice (membuat jet air koheren, bahan ruby/sapphire tahan 40–100 jam vs berlian tahan 500–1.000+ jam); <em>mixing/focusing tube</em> (karbida tungsten khusus, mempercepat partikel abrasif, diameter 0,76–1,02 mm, umur 60–150 jam); aturan rasio diameter focusing tube $\approx 3\times$ diameter orifice [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Orifice ($d_o$); focusing tube ($d_f \approx 3 d_o$); jet coherence.</p>
  <h4>Rumus &amp; prosedur</h4><p>Indikator keausan: bila diameter ujung focusing tube membesar &gt;25–30%, jet menyebar melebar, lebar kerf membesar, daya potong anjlok, dan suara semburan berubah kasar — segera ganti!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kombinasi umum di industri adalah orifice $\varnothing 0,25\text{ mm}$–$0,33\text{ mm}$ dengan focusing tube $\varnothing 0,76\text{ mm}$–$1,02\text{ mm}$ [S-5]. Latihan: hitung rasio diameter $d_f / d_o$ untuk orifice $0,33\text{ mm}$ dan focusing tube $1,02\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perakitan seal check-valve internal.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pergeseran lebar kerf dari Bab 8.A ke inspeksi AWJ Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai terus focusing tube yang sudah aus miring sehingga seluruh komponen hasil potong berlubang miring tak terduga.</p>
  </details>
  <details>
  <summary><h3>C. Standoff Distance, Catcher Tank, dan Peredaman Energi</h3></summary>
  <p><strong>Catatan:</strong> Mengatur jarak ujung nosel ke pelat serta fungsi bak air bawah (<em>catcher tank</em>) dalam meredam jet supersonik dan kebisingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyetel standoff distance aman dan memanfaatkan potong terendam untuk menekan suara.</p>
  <h4>Poin bahasan</h4><p>Standoff distance ideal 1,5–3,0 mm (terlalu tinggi menyebabkan jet menyebar lebar, kerf tirus &amp; tepi buram/<em>frosting</em>; terlalu dekat risiko tabrakan pelat); catcher tank dalam 0,8–1,2 m berisi air untuk menghabiskan sisa energi jet; pemotongan terendam menurunkan bising drastis dari &gt;95 dBA menjadi ~75–80 dBA [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Standoff distance (mm); frosted edge; tingkat bising (dBA).</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP keamanan: pastikan permukaan air bak terjaga menutupi slat pendukung jika memungkinkan, dan selalu pakai pelindung telinga saat memotong di atas permukaan air.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong pada standoff 10 mm karena pelat bergelombang mengakibatkan tepi atas komponen aluminium tampak kabur (<em>sandblasted frosting</em>) dan lebar kerf naik 40% [S-5]. Latihan: sebutkan 2 dampak negatif bila kedalaman air di catcher tank terlalu dangkal.</p>
  <h4>Batas Cakupan</h4><p>Pembuangan endapan lumpur garnet dari catcher tank dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan kualitas tepi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan endapan pasir garnet menumpuk di bak catcher hingga tinggi air turun dan semburan air memantul balik merusak meja.</p>
  </details>
  <details>
  <summary><h3>D. Strategi Piercing pada Material Rapuh dan Komposit</h3></summary>
  <p><strong>Catatan:</strong> Mengatur tekanan bertahap (low-pressure pierce) dan gerak melingkar saat menembus kaca, batu, atau laminasi karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencegah retak kejut dan delaminasi pada detik pertama penembusan lubang AWJ.</p>
  <h4>Poin bahasan</h4><p>Masalah <em>water hammer</em>/tekanan penuh saat jet memantul sebelum tembus; solusi: <em>low-pressure piercing</em> (~70–140 MPa), <em>wiggle/spiral pierce</em> (gerakan mikro untuk memperlebar lubang pembuangan air), serta pengeboran awal mekanis (<em>pre-drill</em>) untuk CFRP tipis [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Low-pressure pierce; wiggle pierce; delaminasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan piercing aman kaca/komposit: mulai aliran abrasif lebih dulu (delay 0,5 s) → buka tekanan rendah → gerak spiral kecil hingga tembus → naikkan tekanan penuh dan mulai gerak potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menembus pelat serat karbon 6 mm langsung di 400 MPa diam di tempat memicu air menyusup di antara lapisan dan membelah serat sejauh 15 mm [S-5]. Latihan: jelaskan mengapa pasir garnet wajib dipastikan mengalir <strong>sebelum</strong> air tekanan tinggi memukul permukaan kaca.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas pengeboran ultrasonik kaca (dibahas di Bab 13).</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan perlindungan lead-in Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menembus keramik atau kaca dengan katup pasir tersumbat sehingga murni hantaman air langsung memecahkan benda kerja.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian Akurasi Corner Lag dan Gerak Akselerasi Sudut</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi penyimpangan bentuk di sudut tajam akibat bagian bawah semburan jet tertinggal di belakang bagian atas (<em>stream lag</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perlunya perlambatan otomatis (deceleration) sebelum memasuki tikungan tajam AWJ.</p>
  <h4>Poin bahasan</h4><p>Karena sifat fleksibel semburan air, dasar jet tertinggal di belakang kepala potong (<em>jet lag</em>); jika kepala langsung belok 90° di kecepatan penuh, bagian bawah memotong melengkung (<em>corner washout</em>) [S-5]; solusinya: perlambat kecepatan drastis sebelum sudut lalu percepat kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Stream lag (mm); corner washout; dynamic taper control.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan gerak CAM: biarkan pengontrol CNC AWJ otomatis menerapkan <em>corner slow-down</em> dan kurangi kecepatan pada radius kecil (&lt;3 mm) meski waktu potong sedikit bertambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memotong sudut luar kotak pada baja tebal 40 mm dengan kecepatan konstan membuat bagian bawah sudut tampak tumpul melengkung hingga 2 mm [S-5]. Latihan: gambarkan secara kualitatif jejak bagian atas vs bawah jet saat membelok tajam.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme kompensasi kemiringan kepala 5-sumbu dibahas pada Bab 12.B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perangkat keras Bab 11 dengan klasifikasi mutu tepi Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mematikan fitur perlambatan sudut untuk mengejar estimasi waktu siklus singkat lalu seluruh hasil potong tidak pas dirakit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kualitas Tepi AWJ (Q1–Q5), Taper, dan Kompensasi 5-Sumbu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tingkat mutu tepi industri AWJ (skala OMAX Q1–Q5), fenomena kerf taper berbentuk V/barrel, serta teknologi pemotongan miring kompensasi aktif.</p>
  <details>
  <summary><h3>A. Skala Kualitas Tepi Waterjet Q1–Q5 dan Trade-Off Kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan definisi lima tingkat mutu permukaan potong AWJ dari Q1 (kasar tercepat) hingga Q5 (halus terlambat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat kualitas Q1–Q5 yang tepat sesuai fungsi tepi dan batas biaya potong.</p>
  <h4>Poin bahasan</h4><p>Definisi skala OMAX umum [S-4]: <strong>Q1</strong> (paling cepat, garis kasar jelas — blank untuk permesinan lanjut), <strong>Q2</strong> (potong kasar awal), <strong>Q3</strong> (kualitas teknik umum, sudut tajam), <strong>Q4</strong> (halus, sedikit tirus — siap rakit tanpa finishing), <strong>Q5</strong> (paling halus, paling lambat — kosmetik terlihat) [S-4]. Catatan: selalu deskripsikan persyaratan tepi di gambar karena penomoran vendor lain dapat berbalik!</p>
  <h4>Definisi &amp; notasi</h4><p>Skala Q1–Q5; rasio kecepatan potong; ISO 9013 (hanya rujukan!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pedoman efisiensi: menaikkan mutu dari Q3 ke Q5 dapat memangkas kecepatan potong hingga 50–70% sehingga biaya potong berlipat ganda. Gunakan Q5 hanya pada tepi yang benar-benar membutuhkannya [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blank flensa baja yang akan dilanjutkan ke mesin bubut/frais cukup dipotong Q1 sehingga waktu mesin terpangkas lebih dari separuh [S-4]. Latihan: tentukan level Q1–Q5 terbaik untuk roda gigi pajangan aluminium, pelat penyangga tersembunyi, dan lubang bushing presisi.</p>
  <h4>Batas Cakupan</h4><p>ISO 9013 tidak dirancang khusus untuk AWJ, sehingga nilai tirus &amp; kekasaran wajib disepakati langsung [S-4].</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur langsung perbandingan mutu dengan laser Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyebut hanya 'Q5' pada RFQ tanpa mengonfirmasi arah penomoran standar vendor setempat [S-4].</p>
  </details>
  <details>
  <summary><h3>B. Fenomena Kerf Taper (V-Shape &amp; Barrel) dan Kompensasi 5-Sumbu</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa dinding potongan AWJ cenderung miring (lebih lebar di atas) serta cara kepala 5-sumbu mengompensasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan tirus V normal dari barrel taper serta menjelaskan prinsip <em>dynamic taper control</em>.</p>
  <h4>Poin bahasan</h4><p>Pada kecepatan normal/cepat, energi jet melemah ke bawah sehingga lebar kerf bawah menyempit (<em>V-shaped taper</em>, normal 0,05–0,25 mm/sisi pada pelat sedang); pada kecepatan sangat lambat, bagian bawah justru terkikis lebih lebar (<em>reverse/barrel taper</em>); kepala <strong>5-sumbu</strong> memiringkan nosel $0,5\text{–}2^{\circ}$ agar sisi tirus jatuh ke bagian scrap dan dinding produk tegak lurus [S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>V-taper; reverse taper; 5-axis taper compensation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip koreksi: jika dinding produk masih agak miring padahal memakai kepala 2D, turunkan kecepatan potong ke level Q4–Q5 atau pindah ke mesin AWJ 5-sumbu dengan <em>tilt compensation</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat aluminium 25 mm yang dipotong 2D pada Q3 menampilkan selisih lebar atas-bawah 0,25 mm; mengaktifkan kompensasi tilt 5-sumbu menurunkannya di bawah 0,04 mm [S-4, S-5]. Latihan: jelaskan mengapa arah kemiringan nosel pada lubang dalam berlawanan dengan kontur luar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman kinematika 5-sumbu penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kualitas tepi Subbab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghilangkan tirus pada pelat tebal hanya dengan menaikkan tekanan pompa tanpa menurunkan kecepatan gerak.</p>
  </details>
  <details>
  <summary><h3>C. Striations AWJ, Jet Lag, dan Prediksi Ketidakstabilan Garis</h3></summary>
  <p><strong>Catatan:</strong> Memahami kemunculan garis lengkung miring ke belakang di paruh bawah tepi potong tebal pada kecepatan potong tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kualitas Q1–Q5 dari pola garis striation di dasar potongan tebal.</p>
  <h4>Poin bahasan</h4><p>Zona atas (<em>smooth cutting wear region</em>) selalu mulus pada hampir semua kecepatan; zona bawah (<em>rough deformation wear region</em>) membentuk garis striation melengkung ke belakang akibat hilangnya energi kinetik dan defleksi aliran air [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Zona mulus vs zona striation; striation lag angle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan praktis: untuk meminimalkan tinggi zona striation pada pelat tebal &gt;30 mm, turunkan feedrate hingga zona transisi turun di bawah garis dasar benda kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada balok baja 50 mm kecepatan Q2, 20 mm bagian atas tampak halus doff tetapi 30 mm bagian bawah menunjukkan alur garis berombak dalam [S-5]. Latihan: bedakan pola striation AWJ (lengkung halus lebar) dengan striation laser cutting (garis rapat tajam).</p>
  <h4>Batas Cakupan</h4><p>Model prediksi matematis striation mendalam merujuk Momber &amp; Kovacevic [S-5].</p>
  <h4>Keterkaitan</h4><p>Membantu diagnosis cacat AWJ di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kekasaran $R_a$ hanya di 5 mm teratas tepi potong tebal lalu melaporkan seluruh dinding mulus seragam.</p>
  </details>
  <details>
  <summary><h3>D. Pemotongan Bertumpuk (Stack Cutting) dan Penjepitan Benda Kerja</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan produktivitas pelat tipis dengan menumpuk beberapa lembar pelat sekaligus serta mengamankannya dari gaya geser air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang metode penjepitan bebas celah saat memotong tumpukan pelat tipis menggunakan AWJ.</p>
  <h4>Poin bahasan</h4><p>Keunggulan <em>stack cutting</em> (menghemat waktu setup dan memanfaatkan energi sisa jet di lapisan atas); risiko celah udara antar-lembar memicu jet memantul menyamping dan melubangi permukaan dalam; kebutuhan penjepitan kuat di tepi &amp; sekitar jalur potong [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Stack cutting; interleaving gap; clamping force.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist stack cutting: bersihkan gram/kotoran antar-pelat → jepit kuat merata agar nol celah → gunakan sedikit lebih rendah kecepatan dibanding ketebalan tunggal ekivalen untuk menjaga tirus lapisan bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menumpuk 5 lembar pelat kuningan 1 mm dijepit kencang di pinggir meja menghasilkan efisiensi waktu mesin hampir $3,5\times$ lipat [S-5]. Latihan: jelaskan risiko utama jika satu lembar di tengah tumpukan bergelombang sehingga menciptakan celah 1 mm.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk tumpukan logam rata dan plastik keras.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan daya saing biaya AWJ pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan pelat tipis ringan hanya diletakkan tanpa penjepit di atas slat sehingga terlempar oleh semburan air awal.</p>
  </details>
  <details>
  <summary><h3>E. Batas Toleransi Lubang Suaian dan Prosedur Finishing Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kapan hasil potong AWJ dapat langsung dirakit dan kapan memerlukan reaming/frais lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merencanakan kelonggaran (allowance) pada lubang pin atau bidang perakitan presisi.</p>
  <h4>Poin bahasan</h4><p>Seperti halnya laser dan plasma, AWJ umumnya <strong>tidak</strong> mampu mencapai suaian ketat IT6–IT7 secara langsung tanpa pemesinan akhir [S-4]; strategi standar: potong lubang lebih kecil 0,5–1,0 mm (<em>reaming allowance</em>) lalu selesaikan di mesin frais/bor.</p>
  <h4>Definisi &amp; notasi</h4><p>IT6–IT7 fit; reaming allowance (mm); deburring sudut bawah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: untuk lubang baut longgar (clearance hole), langsung potong ukuran akhir di Q3; untuk lubang pasak presisi H7, potong lebih kecil 0,8 mm lalu ream pasca-potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lubang bantalan bola Ø30 H7 pada braket aluminium 20 mm dipotong AWJ Ø29,0 mm (Q2) lalu diselesaikan di mesin CNC frais untuk menjamin kebulatan dan ketegaklurusan [S-4]. Latihan: bandingkan biaya memotong lubang H7 di AWJ Q5 vs memotong Q2 + reaming.</p>
  <h4>Batas Cakupan</h4><p>Menutup rangkaian Abrasive Waterjet (Bab 10–12).</p>
  <h4>Keterkaitan</h4><p>Mengantar masuk ke Ultrasonic Machining (USM) di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mengandalkan pemotongan AWJ tunggal untuk menggantikan reamer pada lubang bantalan presisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Ultrasonic Machining (USM) untuk Material Rapuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan dasar pemesinan ultrasonik (USM) yang memakai getaran frekuensi 20 kHz dan bubur abrasif untuk melubangi kaca, keramik, dan batu keras non-konduktif.</p>
  <details>
  <summary><h3>A. Prinsip Kerja dan Komponen Utama Mesin USM</h3></summary>
  <p><strong>Catatan:</strong> Memetakan alur konversi listrik menjadi getaran mekanis mikro vertikal untuk mendorong partikel abrasif menumbuk benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi generator, transduser piezoelektrik, sonotrode (horn), dan bubur abrasif (slurry).</p>
  <h4>Poin bahasan</h4><p>Empat komponen inti: generator frekuensi tinggi (~20 kHz) → transduser (mengubah listrik jadi getaran mekanis kecil) → <em>sonotrode/horn</em> (memperbesar amplitudo menjadi 10–50 $\mu$m) → <em>abrasive slurry</em> (air + partikel B₄C, SiC, atau Al₂O₃) [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi $f$ (~20 kHz); amplitudo $A$ (10–50 $\mu$m); sonotrode/horn.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mekanisme kerja: pahat lunak/ulet (baja tahan karat/baja karbon) bergetar sangat cepat pada jarak mikro di atas benda kerja, memukul partikel abrasif agar mengikis serpihan mikro pada material rapuh tanpa memicu retakan besar [S-2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: USM mampu melubangi kaca optik kuarsa atau keramik alumina berbentuk bintang non-bulat — sesuatu yang tidak mungkin dilakukan EDM (karena non-konduktif) maupun bor logam biasa [S-1]. Latihan: sebutkan mengapa bahan pahat sonotrode sengaja dipilih dari logam ulet, bukan karbida rapuh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan USM bersifat pengantar teknis sesuai batas cakupan Buku 81.</p>
  <h4>Keterkaitan</h4><p>Menutup pengenalan empat proses non-tradisional utama buku.</p>
  <h4>Kesalahan umum</h4><p>Mengira ujung pahat logam sonotrode langsung memotong kaca seperti pahat bubut tajam.</p>
  </details>
  <details>
  <summary><h3>B. Dinamika Getaran: Kecepatan dan Percepatan Puncak Ujung Pahat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan dan percepatan puncak gerak harmonik sederhana ujung sonotrode pada frekuensi 20 kHz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $v_{\max}$ dan $a_{\max}$ (dalam satuan $g$) untuk memahami besar gaya tumbukan abrasif.</p>
  <h4>Poin bahasan</h4><p>Gerak harmonik $x(t) = A \sin(2\pi f t)$ [S-1]; kecepatan puncak $v_{\max} = 2\pi f A$; percepatan puncak $a_{\max} = (2\pi f)^2 A$; nilai percepatan luar biasa tinggi menyebabkan partikel abrasif mengikis efektif meski amplitudo sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$v_{\max}$ (m/s); $a_{\max}$ ($\text{m/s}^2$ atau $g$); $f = 20\text{ kHz}$; $A = 25\,\mu\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh hitung: pada $f = 20.000\text{ Hz}$ dan $A = 25\,\mu\text{m}$ ($25\times10^{-6}\text{ m}$), $v_{\max} = 2\pi(20.000)(25\times10^{-6}) = 3,14\text{ m/s}$ dan $a_{\max} = 40.243\,g$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meskipun perpindahan puncak ujung sonotrode hanya setengah diameter rambut manusia ($25\,\mu\text{m}$), percepatan puluhan ribu $g$ cukup untuk menginduksi retakan mikro terkendali pada kaca [S-1]. Latihan: hitung ulang percepatan puncak jika frekuensi naik menjadi $40\text{ kHz}$ dengan amplitudo tetap $15\,\mu\text{m}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan profil eksponensial/katenoid horn akustik secara matematis penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan fisika getaran ke MRR USM Subbab 13.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan amplitudo dalam milimeter alih-alih meter saat menghitung percepatan puncak dalam $g$.</p>
  </details>
  <details>
  <summary><h3>C. Bubur Abrasif (Slurry), Gaya Umpan, dan Faktor MRR USM</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pengaruh jenis abrasif, ukuran butir, konsentrasi slurry, dan gaya tekan statis terhadap laju pembuangan material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kombinasi partikel abrasif (SiC, B₄C, Al₂O₃) dan ukuran grit yang tepat untuk material rapuh.</p>
  <h4>Poin bahasan</h4><p>Jenis abrasif umum: <em>Boron Carbide</em> (B₄C — paling keras, untuk keramik ultra-keras), <em>Silicon Carbide</em> (SiC — serbaguna kaca/kuarsa), <em>Aluminium Oxide</em> (Al₂O₃ — kaca lunak); konsentrasi slurry umumnya 25–40% volume; ketergantungan MRR pada kekerasan/kerapuhan benda kerja (lebih getas = lebih cepat terkikis) [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Grit abrasif (mesh 200–800); konsentrasi slurry (%); static feed force (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip optimasi: gaya tekan statis harus cukup untuk menahan celah optimal; gaya tekan terlalu besar justru meredam getaran sonotrode dan menghentikan laju potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melubangi baja lunak ulet dengan USM sangat lambat karena permukaan hanya terdeformasi plastis, sedangkan kaca borosilikat terkikis jauh lebih cepat melalui mekanisme retak mikro rapuh [S-2]. Latihan: pilih jenis abrasif dan ukuran grit terbaik untuk lubang presisi halus pada wafer keramik alumina.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas filtrasi sirkulasi slurry skala industri besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan perbandingan terhadap AWJ pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan gaya tekan pahat sangat kuat agar 'cepat masuk' yang justru mencekik amplitudo getaran ultrasonik.</p>
  </details>
  <details>
  <summary><h3>D. Rotary Ultrasonic Machining (RUM) dan Keunggulannya</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan varian hibrida RUM yang memutar pahat berlapis intan sambil bergetar ultrasonik tanpa bubur abrasif bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan USM klasik (slurry bebas) dari RUM (pahat intan berputar + pendingin biasa).</p>
  <h4>Poin bahasan</h4><p>Keterbatasan USM klasik (MRR rendah, pembilasan lubang dalam sulit); perbaikan RUM: memakai <em>core drill</em> berlapis berlian yang berputar sambil berosilasi aksial 20 kHz [S-1]; pengurangan gaya tekan aksial 30–50% dan pencegahan pecah tepi keluar (<em>edge chipping</em>) saat mengebor keramik/kaca.</p>
  <h4>Definisi &amp; notasi</h4><p>RUM (Rotary Ultrasonic Machining); edge chipping; diamond core tool.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemilihan varian: bentuk lubang non-bulat kompleks (kotak, bintang, ukiran) → USM klasik; lubang bulat dalam presisi cepat pada kaca/keramik/CFRP → RUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengebor lubang bulat $\varnothing 8\text{ mm}$ menembus balok keramik silikon nitrida dengan RUM berlangsung beberapa kali lebih cepat dibanding USM bubur bebas [S-1]. Latihan: sebutkan 2 keuntungan utama meniadakan bubur abrasif bebas pada pemesinan ruang bersih optik.</p>
  <h4>Batas Cakupan</h4><p>Hanya tinjauan pengantar perbandingan terhadap USM konvensional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kemampuan mesin rapuh dengan studi kasus optik/medis.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan pahat berputar RUM dapat membentuk rongga segiempat sudut tajam tanpa pahat bentuk diam.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi, Batas Ukuran, dan Tantangan Keausan Sonotrode</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penerapan nyata USM (optik, semikonduktor, perhiasan batu keras) serta keterbatasan tirus lubang dan keausan pahat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas ukuran lubang, kedalaman, dan keausan sudut ujung pahat pada proses USM.</p>
  <h4>Poin bahasan</h4><p>Aplikasi khas: lubang dan celah pada kaca optik, kuarsa, safir, keramik teknis, silikon, dan permata; keterbatasan utama: laju MRR rendah, luas area potong terbatas oleh daya transduser (umumnya &lt;50–75 mm diameter), serta tirus dinding alami akibat erosi abrasif lateral [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tool wear ratio; overcut lateral; edge chipping exit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pencegahan pecah sisi keluar: rekatkan <em>backing plate</em> kaca/keramik pengorbanan di bagian bawah benda kerja agar saat pahat tembus, tepi keluar lubang tetap bersih tanpa retak gompal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempelkan pelat kaca datar di bawah lensa kuarsa dengan lilin leleh tipis saat pengeboran USM menjaga tepi lubang keluar tetap rata tajam [S-2]. Latihan: sebutkan 3 alasan mengapa USM tidak dipakai untuk memotong pelat baja konstruksi tebal 20 mm.</p>
  <h4>Batas Cakupan</h4><p>Menutup pembahasan empat proses utama Buku 81.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan perbandingan lintas proses pada Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan keausan tumpul ujung pahat sehingga kedalaman dan kerataan dasar lubang buta bergeser.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemilihan Proses Non-Tradisional Berdasarkan Material</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan matriks pemilihan terpadu bagi insinyur untuk memutuskan proses terbaik berdasarkan kelompok material: baja keras, aluminium/tembaga, titanium, komposit, dan keramik.</p>
  <details>
  <summary><h3>A. Baja Karbon, Baja Tahan Karat, dan Baja Perkakas Keras</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kelayakan EDM, Fiber Laser, dan AWJ pada berbagai kelas baja dari lunak tipis hingga baja perkakas &gt;60 HRC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih proses optimal berdasarkan ketebalan, kekerasan, dan persyaratan toleransi/HAZ pada baja.</p>
  <h4>Poin bahasan</h4><p>Baja karbon tipis-menengah (&lt;20 mm): Fiber laser (O₂/N₂) paling cepat &amp; hemat; Baja perkakas &gt;58 HRC kontur presisi tinggi/sudut tajam: Wire/Sinker EDM; Baja sangat tebal (&gt;25 mm) atau bebas HAZ: AWJ [S-1, S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Baja HRC &gt;58; oksida O₂ vs perak N₂; ketebalan transisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan baja: butuh presisi $\pm 0,01\text{ mm}$ atau sudut tajam → EDM; pelat 0,5–20 mm volume besar → Fiber laser; pelat &gt;25 mm atau sensitif pengerasan tepi → AWJ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cetakan blanking baja D2 yang telah dikeraskan 62 HRC wajib diselesaikan dengan Wire EDM untuk menjaga toleransi $\pm 0,005\text{ mm}$ [S-3]. Latihan: pilih proses terbaik untuk membuat 500 braket stainless 304 tebal 3 mm dengan tepi siap las TIG.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas baja khusus tahan radiasi nuklir.</p>
  <h4>Keterkaitan</h4><p>Menyintesis pengetahuan Bab 2–13 ke dalam keputusan rekayasa.</p>
  <h4>Kesalahan umum</h4><p>Memilih Wire EDM untuk memotong pelat baja lunak 3 mm berbentuk kotak sederhana sebanyak 200 buah.</p>
  </details>
  <details>
  <summary><h3>B. Aluminium, Tembaga, dan Kuningan (Logam Reflektif &amp; Konduktif)</h3></summary>
  <p><strong>Catatan:</strong> Menangani tantangan konduktivitas termal dan reflektivitas tinggi pada logam non-ferro saat memilih proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari masalah back reflection dan dross berat ketika memotong aluminium, tembaga, atau kuningan.</p>
  <h4>Poin bahasan</h4><p>Laser Fiber (modern dengan isolator optik) unggul jauh atas CO₂ untuk logam reflektif tipis-menengah; AWJ sangat aman dan bebas dross/HAZ untuk pelat aluminium tebal (10–80 mm); EDM bekerja stabil pada tembaga/kuningan konduktif dengan keausan terukur [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Reflektivitas termal/optik; dross aluminium; isolator back reflection.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan cepat: pelat aluminium 1–10 mm produksi cepat → Fiber laser N₂; pelat aluminium 20–100 mm dirgantara (mis. 7075-T6) → AWJ; kontur busbar tembaga kompleks tebal bebas burr → Wire EDM atau AWJ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: blok pendingin (<em>cold plate</em>) aluminium 7075-T6 tebal 25 mm paling aman dipotong AWJ agar tidak kehilangan sifat temper T6 di tepinya [S-5]. Latihan: bandingkan risiko panas saat memotong pelat kuningan 4 mm memakai CO₂ lama vs Fiber laser vs AWJ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyambungan las tembaga/aluminium.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan isu refleksi Bab 6.E dan zero HAZ Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Memotong pelat aluminium tipis dengan gas oksigen laser sehingga terbentuk kerak oksida kasar sulit dibersihkan.</p>
  </details>
  <details>
  <summary><h3>C. Titanium, Superalloy Nikel, dan Material Dirgantara</h3></summary>
  <p><strong>Catatan:</strong> Memilih proses pemotongan dan pemesinan bebas kerusakan mikrostruktur pada logam mahal yang sensitif terhadap panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memitigasi risiko alpha-case/recast layer pada titanium (Ti-6Al-4V) dan Inconel.</p>
  <h4>Poin bahasan</h4><p>Ti-6Al-4V dan Inconel 718 sangat sulit difrais konvensional (pahat cepat panas/aus); AWJ unggul untuk pemotongan kasar/kontur tanpa HAZ (bebas alpha-case); Wire/Sinker EDM dipakai untuk fitur presisi tinggi (diikuti kontrol ketat recast layer dan pembuangan white layer bila menerima beban fatik) [S-1, S-3, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Alpha-case (lapisan getas titanium); recast layer; superalloy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur kombinasi standar industri: potong bentuk blank mendekati jadi dengan AWJ untuk menghemat material mahal dan mencegah HAZ → lanjutkan finishing permukaan kritis dengan CNC atau skim EDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: braket titanium pesawat 12 mm dipotong AWJ lalu dibubut/difrais ringan 1 mm di tepi kritis guna menjamin umur fatik penuh [S-5]. Latihan: jelaskan mengapa pemotongan laser oksigen pada titanium berisiko tinggi menimbulkan kebakaran dan kerapuhan tepi.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi komponen terbang AS9100 berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menegaskan sinergi antara AWJ dan EDM dalam rantai manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan recast layer tebal hasil EDM roughing pada komponen rotor turbin pesawat tanpa pelepasan lapisan kimia/mekanis.</p>
  </details>
  <details>
  <summary><h3>D. Komposit (CFRP/GFRP), Plastik, Karet, dan Material Organik</h3></summary>
  <p><strong>Catatan:</strong> Menentukan proses terbaik untuk material non-logam berlapis serat, polimer bening, maupun elastomer lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan material non-logam yang cocok untuk CO₂ laser vs Pure WJ vs AWJ.</p>
  <h4>Poin bahasan</h4><p>CFRP/GFRP: AWJ (wajib <em>low-pressure pierce</em> untuk mencegah delaminasi serat; tanpa asap resin beracun); Akrilik/Kayu/MDF/Kulit: Laser CO₂ ($10,6\,\mu\text{m}$) memberi tepi kilap/bersih; Karet/Busa/Gasket: Pure Waterjet (WJ) bebas kontaminasi pasir [S-1, S-2, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Delaminasi CFRP; emisi toksik laser plastik; Pure WJ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peringatan keselamatan mutlak: <strong>dilarang keras</strong> memotong PVC atau vinyl dengan laser CO₂ karena menghasilkan gas klorin (HCl) korosif dan beracun yang merusak paru-paru dan optik mesin [S-1, S-2]!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pelat lantai serat karbon 5 mm dipotong AWJ dengan teknik <em>pre-drill</em> di tiap titik masuk untuk menjamin tepi bebas delaminasi [S-5]. Latihan: tentukan proses terbaik untuk memotong gasket karet silikon, pelat akrilik bening 6 mm, dan panel CFRP 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur pencetakan/layup komposit.</p>
  <h4>Keterkaitan</h4><p>Menguatkan peringatan kimia/material dari Bab 6.A dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Memotong lembaran PVC di mesin laser CO₂ karena mengira semua plastik aman dipotong seperti akrilik.</p>
  </details>
  <details>
  <summary><h3>E. Kaca, Keramik Teknis, Batu, dan Semikonduktor Rapuh</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara AWJ dan USM ketika mengerjakan material keras rapuh non-konduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan memakai AWJ (pemotongan tembus lembaran) vs USM (lubang presisi/buta kecil).</p>
  <h4>Poin bahasan</h4><p>Material rapuh non-konduktif (kaca kuarsa, alumina, zirkonia, silikon, granit) tidak bisa dikerjakan EDM standar; AWJ ideal untuk pemotongan kontur tembus pelat besar (kecuali kaca tempered yang langsung pecah!); USM/RUM ideal untuk lubang presisi mikro, slot buta, atau profil rumit kecil [S-1, S-2, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Non-konduktif; kaca tempered (dilarang potong!); lubang buta.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan: kontur tembus besar kaca/granit/marmer → AWJ (pierce tekanan rendah); lubang buta/mikro presisi &lt;15 mm pada lensa/keramik → USM/RUM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja batu granit berlubang wastafel dipotong cepat memakai AWJ, sementara lubang nozzle keramik presisi $\varnothing 1,5\text{ mm}$ dikerjakan dengan USM [S-2, S-5]. Latihan: sebutkan mengapa seluruh bentuk lubang pada kaca tempered wajib dibuat <strong>sebelum</strong> proses tempering panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dicing gergaji intan semikonduktor.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh cakupan material Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mengebor lubang kotak pada keramik alumina menggunakan Wire EDM atau laser logam standar.</p>
  </details>
  <details>
  <summary><h3>F. Matriks Keputusan Multi-Kriteria Lintas Material</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel skoring berbobot untuk membantu pembaca memilih satu proses utama secara objektif dan terdokumentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode pembobotan untuk membandingkan dua kandidat proses yang sama-sama layak secara teknis.</p>
  <h4>Poin bahasan</h4><p>Lima kriteria evaluasi standar: (1) kesesuaian material &amp; ketebalan, (2) toleransi dimensi &amp; $R_a$, (3) kepekaan terhadap HAZ, (4) kecepatan/volume batch, (5) biaya total per bagian [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skor terbobot $S = \sum w_i s_i$; ambang minimal; dual-process route.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur hitung: beri bobot total 1,00 sesuai prioritas produk → nilai tiap proses 1–5 → periksa apakah ada syarat gugur (mis. material non-konduktif menggugurkan EDM secara langsung!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada komponen prototipe baja tahan karat 10 mm berjumlah 3 buah dengan batas tanpa pengerasan tepi, AWJ unggul atas laser karena bebas HAZ dan tanpa biaya setup tinggi. Latihan: buat matriks keputusan 5 kriteria untuk memotong pelat baja 8 mm sebanyak 1.000 keping.</p>
  <h4>Batas Cakupan</h4><p>Menjadi jembatan dari pemilihan teknis (Bab 14) ke mutu tepi (Bab 15) dan biaya (Bab 16).</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan pada studi kasus Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan skor rata-rata tinggi untuk memilih proses yang sebenarnya melanggar syarat gugur fisik (mis. non-konduktif untuk EDM).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Perbandingan Kualitas Tepi, Toleransi, dan Integritas Permukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan profil tepi, toleransi dimensi, lebar kerf, tirus, HAZ, dan kekasaran permukaan dari keempat proses non-tradisional.</p>
  <details>
  <summary><h3>A. Perbandingan Toleransi Dimensi dan Lebar Kerf</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan rentang toleransi realistis dan lebar kerf khas EDM, Laser, AWJ, dan USM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan batas toleransi gambar teknik dengan kemampuan kapabilitas alami tiap proses.</p>
  <h4>Poin bahasan</h4><p>Ringkasan tipikal: Wire EDM (kerf 0,15–0,32 mm, toleransi $\pm 0,005\text{–}0,02\text{ mm}$), Laser Fiber (kerf 0,10–0,25 mm, $\pm 0,05\text{–}0,15\text{ mm}$), AWJ (kerf 0,8–1,2 mm, $\pm 0,08\text{–}0,20\text{ mm}$ pada Q4–Q5), USM (bergantung grit abrasif, $\pm 0,02\text{–}0,05\text{ mm}$) [S-1, S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Kerf width $w_k$ (mm); toleransi bilateral (mm); IT grade.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan gambar: cantumkan batas toleransi paling longgar yang masih berfungsi dengan baik agar proses tidak terpaksa turun ke kecepatan terendah atau pindah ke Wire EDM yang jauh lebih mahal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti lubang presisi $\pm 0,01\text{ mm}$ menjadi lubang clearance $\pm 0,15\text{ mm}$ memungkinkan perpindahan dari Wire EDM ke laser cutting yang 10 kali lebih cepat [S-4]. Latihan: susun tabel 4 baris membandingkan kerf dan toleransi untuk pelat tebal 8 mm.</p>
  <h4>Batas Cakupan</h4><p>Nilai aktual dipengaruhi ukuran benda, ketebalan, dan perawatan mesin.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1.D, 5.D, 9.A, dan 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mengambil toleransi katalog terbaik untuk ketebalan 1 mm lalu menerapkannya pada pemotongan pelat 40 mm.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Kekasaran Permukaan (Ra / Rz5) dan Profil Tepi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tampilan mikro permukaan serta karakteristik riak/striation keempat proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah permukaan tepi butuh pengamplasan, pemolesan, atau siap pakai.</p>
  <h4>Poin bahasan</h4><p>Rentang khas: Wire EDM dengan 3 skim cut ($R_a$ 0,2–0,5 $\mu$m, seragam matte halus); Laser cutting ($R_{z5}$ bervariasi menurut ISO 9013, garis striation rapat vertikal); AWJ ($R_a$ 1,5–6 $\mu$m di Q4–Q5, tekstur sandblasted doff); USM ($R_a$ 0,3–1,5 $\mu$m tergantung ukuran grit abrasif) [S-1, S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_a$ ($\mu$m); $R_{z5}$ ($\mu$m); tekstur matte vs striation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi fungsi: bila tepi bersentuhan langsung dengan seal karet O-ring atau permukaan geser, jangan andalkan rough laser/AWJ Q2; pilih skim EDM atau finishing CNC susulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permukaan geser punch/die yang dipotong Wire EDM 3 skim siap langsung dipakai merakit setelah deburring ringan [S-3]. Latihan: identifikasi ciri visual yang membedakan tepi hasil Laser, AWJ, dan Wire EDM hanya dari foto makro.</p>
  <h4>Batas Cakupan</h4><p>Kualitas akhir tetap dapat ditingkatkan melalui finishing mekanis/polishing.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke integritas permukaan termal Subbab 15.C.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim tepi AWJ Q3 selalu bebas riak di bagian bawah pelat baja tebal 50 mm.</p>
  </details>
  <details>
  <summary><h3>C. Integritas Permukaan: HAZ, Recast Layer, dan Tegangan Sisa</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi dampak masing-masing proses terhadap umur fatik, kekerasan permukaan, dan ketahanan korosi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih proses yang aman untuk komponen penerima beban dinamis siklik tinggi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan termal vs mekanis: EDM (meninggalkan recast/white layer keras getas &amp; tegangan tarik sisa — wajib dikontrol dengan skim cut/polish untuk beban fatik); Laser (HAZ tipis + oksida jika O₂); AWJ &amp; USM (zero HAZ, tegangan tekan mikro akibat tumbukan partikel abrasif — sering baik bagi umur fatik!) [S-1, S-3, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Residual tensile vs compressive stress; white layer; fatigue life.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan komponen kritis: untuk pegas, bilah turbin, atau struktur pesawat beban siklik, utamakan proses bebas HAZ (AWJ) atau wajib hapus seluruh lapisan recast EDM dengan pemolesan/etching.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penelitian kelelahan logam menunjukkan tepi hasil AWJ sering memiliki umur fatik lebih tinggi dibanding tepi EDM roughing pada material paduan titanium yang sama [S-1, S-5]. Latihan: urutkan keempat proses dari risiko retak fatik tepi terendah ke tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Pengujian metalografi &amp; X-ray diffraction berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 2.D, 9.D, dan 10.E.</p>
  <h4>Kesalahan umum</h4><p>Hanya menilai mutu potongan dari ukuran kaliper tanpa memeriksa apakah ada retak mikro termal di permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Tirus (Taper) dan Sudut Dalam Minimum</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa tajam sudut dalam (internal corner radius) yang dapat dicapai tanpa pembulatan berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang radius sudut dalam CAD yang realistis untuk tiap teknologi.</p>
  <h4>Poin bahasan</h4><p>Batas fisik radius sudut dalam: Wire EDM ($R_{\min} = d_w/2 + s_o \approx 0,07\text{–}0,15\text{ mm}$); Laser Fiber ($R_{\min} \approx 0,10\text{–}0,20\text{ mm}$, lebih besar di pelat tebal karena panas); AWJ ($R_{\min} \approx 0,4\text{–}0,6\text{ mm}$, ditentukan setengah diameter focusing tube!); USM (dapat mendekati sudut tajam sesuai bentuk pahat) [S-1, S-2, S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Internal corner radius $R_{\min}$; kerf taper; barrel error.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan desain: beri fillet minimal $R = 0,6\text{ mm}$ pada semua sudut dalam komponen yang dirancang untuk AWJ; jangan menggambar sudut 90° absolut ($R = 0$) kecuali prosesnya adalah Sinker EDM atau USM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika seorang desainer menggambar sudut kotak dalam $R = 0,1\text{ mm}$ untuk pelat AWJ, jet berdiameter $1,0\text{ mm}$ secara fisik tidak akan pernah bisa membentuk sudut lebih tajam dari $R = 0,5\text{ mm}$ [S-5]. Latihan: hitung radius sudut dalam minimum untuk Wire EDM kawat $0,10\text{ mm}$ dan laser kerf $0,20\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Corner lag AWJ telah dijelaskan mekanismenya di Bab 11.E.</p>
  <h4>Keterkaitan</h4><p>Langsung membantu penyusunan DFM untuk Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Mendesain sudut dalam tajam sempurna tanpa radius pada komponen pelat potong AWJ.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Pengukuran dan Inspeksi Akhir Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Merangkum instrumen inspeksi yang cocok untuk memverifikasi ketepatan dimensi dan mutu tepi keempat proses.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan prosedur inspeksi tepat untuk tiap jenis fitur hasil proses non-tradisional.</p>
  <h4>Poin bahasan</h4><p>Pemetaan alat ukur: Wire EDM (mikrometer, CMM, profilometer untuk recast/Ra); Laser &amp; AWJ (kaliper, siku presisi, edge comparator ISO 9013 / visual Q1–Q5, pin gauge lubang); USM (mikroskop optik untuk <em>edge chipping</em> dan profilometer) [S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Shadowgraph/optical comparator; CMM; visual edge chipping check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lot: ukur dimensi kritis dan kerf taper (atas vs bawah pelat) pada potongan pertama (<em>first-article inspection</em>) sebelum menjalankan produksi seluruh lembaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memeriksa selisih diameter atas dan bawah pada lubang pertama hasil AWJ segera mengungkap apakah focusing tube sudah aus atau kecepatan potong terlalu tinggi [S-4]. Latihan: susun daftar periksa <em>first-article inspection</em> 5 butir untuk pelat baja laser cutting.</p>
  <h4>Batas Cakupan</h4><p>Metrologi presisi tingkat lanjut dirujuk ke rumpun Metrologi dan Inspeksi Teknik.</p>
  <h4>Keterkaitan</h4><p>Menutup analisis mutu menuju perbandingan biaya Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengukur sisi atas pelat tanpa membalik benda kerja untuk mengecek dross, tirus bawah, atau gompalan tepi keluar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Analisis Biaya Total, Produktivitas, dan Break-Even Proses</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan komponen biaya operasi (mesin, energi, gas, kawat, abrasif, operator) dan perhitungan titik impas antara EDM, Laser, dan AWJ.</p>
  <details>
  <summary><h3>A. Struktur Biaya Operasional per Jam (Shop Rate) Tiap Proses</h3></summary>
  <p><strong>Catatan:</strong> Merinci pos biaya variabel dan tetap utama yang membedakan tarif per jam mesin Laser, AWJ, dan EDM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pendorong biaya terbesar (<em>cost driver</em>) pada setiap teknologi.</p>
  <h4>Poin bahasan</h4><p>Pendorong biaya utama: <strong>Laser Fiber</strong> (depresiasi mesin tinggi + listrik + gas bantu N₂/O₂); <strong>AWJ</strong> (pasir abrasif garnet dapat mencapai 40–60% biaya variabel! + orifice/focusing tube + listrik pompa); <strong>EDM</strong> (waktu mesin sangat lama + kawat kuningan/elektroda grafit + filter/air deionisasi) [S-1, S-2, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Shop rate ($\text{Rp/jam}$); consumable cost driver; amortisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus ringkas tarif jam: $C_{\text{jam}} = C_{\text{dep}} + C_{\text{listrik}} + C_{\text{habis}} + C_{\text{gas/abrasif}} + C_{\text{op}}$. Selalu pisahkan biaya setup dari biaya potong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada AWJ yang memakan 0,35 kg garnet/menit (21 kg/jam), biaya pasir abrasif saja dalam 1 shift kerja 8 jam dapat melampaui biaya listrik pompa hidroliknya [S-5]. Latihan: identifikasi pos biaya variabel nomor 1 pada Fiber laser yang memakai gas nitrogen tekanan 18 bar.</p>
  <h4>Batas Cakupan</h4><p>Angka kurs dan harga pasar lokal wajib disesuaikan dengan data pemasok terbaru.</p>
  <h4>Keterkaitan</h4><p>Mendukung keputusan <em>make-vs-buy</em> Subbab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan harga jasa dua bengkel hanya dari tarif per jam tanpa melihat kecepatan potong nyata per meter.</p>
  </details>
  <details>
  <summary><h3>B. Biaya per Meter Potong: Laser Cutting vs Abrasive Waterjet</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membandingkan biaya potong per meter lurus antara laser Fiber dan AWJ pada berbagai ketebalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan ketebalan titik silang di mana biaya AWJ menjadi lebih kompetitif dibanding laser.</p>
  <h4>Poin bahasan</h4><p>Karena kecepatan laser pada pelat tipis (1–6 mm) sangat tinggi (bisa 5–20× lebih cepat dari AWJ), biaya per meter laser jauh lebih murah; seiring naiknya ketebalan pelat (&gt;20–25 mm) atau bila laser membutuhkan pasca-gerinda penghilang HAZ/oksida, biaya AWJ mulai mendekati atau unggul [S-4, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Cost per meter ($C_{\text{m}} = C_{\text{jam}} / (v \times 60)$); titik silang ketebalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh perbandingan ilustratif: jika tarif jam AWJ Rp450.000/jam dan kecepatan potong Q3 pada pelat baja 6 mm adalah $0,30\text{ m/min}$ ($18\text{ m/jam}$), maka biaya potongnya $450.000/18 = \text{Rp25.000/m}$. Bandingkan dengan laser Rp600.000/jam pada kecepatan $3,0\text{ m/min}$ ($180\text{ m/jam}$) = $\text{Rp3.333/m}$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada pelat tipis 3–6 mm, laser unggul drastis biaya per meter; namun pada pelat aluminium 50 mm jumlah sedikit, AWJ justru lebih hemat [S-5]. Latihan: hitung biaya per meter jika kecepatan laser turun menjadi $0,40\text{ m/min}$ pada pelat baja tebal 20 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya bahan baku lembaran yang sama pada kedua proses.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa bengkel besar sering memiliki laser <strong>dan</strong> AWJ berdampingan.</p>
  <h4>Kesalahan umum</h4><p>Memakai biaya per meter pelat tipis 2 mm sebagai patokan saat memperkirakan penawaran proyek pelat 25 mm.</p>
  </details>
  <details>
  <summary><h3>C. Ekonomi Proses EDM: Waktu Setup, Elektroda, dan Nilai Tambah</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya nyata sinker dan wire EDM yang didominasi oleh pembuatan elektroda CNC dan durasi mesin tanpa operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperhitungkan biaya pembuatan elektroda dan manfaat operasi tanpa pengawasan (<em>lights-out</em>).</p>
  <h4>Poin bahasan</h4><p>Pada Sinker EDM, biaya pembuatan elektroda grafit/tembaga di mesin CNC sering menyumbang 40–60% total biaya proyek; keunggulan utama EDM modern adalah kemampuan jalan otomatis 24 jam tanpa operator (<em>lights-out machining</em>), sehingga biaya tenaga kerja per jam turun drastis [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Electrode machining cost; lights-out operation; unattended runtime.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung biaya proyek sinker EDM: $C_{\text{total}} = C_{\text{elek\_CNC}} + C_{\text{mat\_elek}} + T_{\text{edm}} \cdot C_{\text{jam,edm}} + C_{\text{setup}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila satu blok cetakan injeksi membutuhkan 3 elektroda tembaga seharga total Rp3.000.000 dan 12 jam sinker EDM Rp200.000/jam, total biayanya Rp5.400.000 — tetap sangat layak bila cetakan tersebut mencetak 500.000 produk plastik [S-3]. Latihan: evaluasi kapan pemesinan hard-milling 5-sumbu bisa menggantikan 1 elektroda sinker EDM.</p>
  <h4>Batas Cakupan</h4><p>Rincian estimasi proyek cetakan penuh dilanjutkan di Buku 82.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan strategi penghematan elektroda orbiting Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung penawaran proyek sinker EDM hanya dari jam mesin percikan dan melupakan biaya frais CNC elektrodanya.</p>
  </details>
  <details>
  <summary><h3>D. Keputusan Outsourcing (Job Shop) vs Investasi Mesin Sendiri</h3></summary>
  <p><strong>Catatan:</strong> Menentukan volume penggunaan tahunan minimum sebelum investasi mesin non-tradisional layak secara finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik impas jam operasi tahunan untuk memutuskan membeli mesin vs menggunakan jasa luar.</p>
  <h4>Poin bahasan</h4><p>Investasi mesin industri non-tradisional tinggi (termasuk instalasi listrik besar, kompresor/gas, chiller, pengolahan air/limbah, ruang khusus); titik impas $N_{\text{BEP}} = \frac{C_{\text{tetap tahunan}}}{C_{\text{luar/unit}} - C_{\text{var internal/unit}}}$; keunggulan job shop untuk variasi proses sesekali [S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>BEP (Break-Even Point); utilisasi kapasitas (%); total cost of ownership (TCO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila mesin hanya dipakai &lt;20–30% waktu shift (kurang dari 2–3 jam/hari), menggunakan jasa <em>job shop</em> luar jauh lebih sehat secara arus kas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila sebuah bengkel kecil hanya memotong pelat dengan AWJ 15 jam per bulan, menyewa jasa job shop lokal menghemat depresiasi, perawatan seal tekanan tinggi, dan urusan limbah lumpur garnet. Latihan: hitung BEP tahunan dalam jam kerja bila biaya tetap kepemilikan mesin Rp360 juta/tahun dan selisih tarif luar vs biaya variabel internal Rp300.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas skema pembiayaan leasing atau perpajakan modal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ekonomi proses dengan rantai outsourcing lokal di Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Membeli mesin mahal hanya agar bisa 'mandiri' tanpa memeriksa kecukupan volume pesanan dan biaya pemeliharaan rutin tahunan.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Kualitas Tepi (Q/ISO 9013) terhadap Harga Penawaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sensitivitas harga langsung akibat spesifikasi berlebih (<em>over-specification</em>) pada gambar teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memangkas biaya komponen secara signifikan dengan menyederhanakan persyaratan tepi non-fungsional.</p>
  <h4>Poin bahasan</h4><p>Hubungan non-linier kecepatan potong terhadap kekasaran dan ketegaklurusan (baik ISO 9013 kelas 1 pada laser, Q5 pada AWJ, maupun 4 skim pass pada Wire EDM); strategi <em>selective tolerancing</em> (beri syarat ketat hanya pada sisi fungsional) [S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Over-specification cost; selective tolerancing.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur reduksi biaya desain: tinjau semua catatan tepi → ubah tepi bebas ke Q2/Q3 atau default bengkel → pertahankan mutu tinggi hanya pada sisi segel, las, atau suaian perakitan [S-4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menurunkan spesifikasi tepi luar non-fungsional sebuah rangka baja dari AWJ Q5 menjadi Q3 langsung memotong waktu siklus dan tagihan vendor hingga hampir 50% [S-4]. Latihan: sebutkan 2 contoh <em>over-specification</em> yang paling sering terjadi pada gambar mahasiswa/pemula.</p>
  <h4>Batas Cakupan</h4><p>Menutup analisis biaya dan mengantar ke ringkasan K3 &amp; lingkungan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mewujudkan desain ekonomis sebelum masuk ke studi kasus Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Menulis satu catatan umum 'semua sisi Q5 / Ra 0,8' di blok judul gambar teknik untuk semua bagian tak terlihat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Tinjauan Keselamatan Kerja dan Lingkungan (Ringkas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan pengingat keselamatan inti dan pengelolaan limbah khusus keempat proses tanpa mengambil alih bahasan K3 penuh milik rumpun K3 dan Ergonomi Industri.</p>
  <details>
  <summary><h3>A. Bahaya Utama EDM: Kebakaran Dielektrik, Listrik, dan Asap</h3></summary>
  <p><strong>Catatan:</strong> Mengenali risiko kebakaran minyak dielektrik, tegangan listrik celah percikan, serta asap hidrokarbon pada sinker EDM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan langkah pencegahan kebakaran dasar di sekitar tangki sinker EDM.</p>
  <h4>Poin bahasan</h4><p>Syarat pengamanan: jaga level minyak dielektrik minimal 50–100 mm di atas permukaan percikan (<em>submerged cutting</em>); gunakan sistem pemadam api otomatis CO₂ di atas tangki sinker; pastikan grounding mesin sempurna dan jangan menyentuh elektroda aktif saat mesin berjalan [S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Flash point minyak dielektrik; pemadam otomatis CO₂; fume extraction.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist keselamatan harian: periksa level cairan/sensor <em>float switch</em> → cek ventilasi penyedot uap → pastikan APAR CO₂ tidak kedaluwarsa dan mudah dijangkau.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kebocoran segel pintu tangki drop-tank pada malam hari yang membuat ketinggian minyak turun hingga elektroda menyala di udara bebas merupakan penyebab utama kebakaran mesin sinker EDM [S-3]. Latihan: sebutkan mengapa air tidak boleh disemprotkan pada kebakaran tangki minyak dielektrik EDM.</p>
  <h4>Batas Cakupan</h4><p>Detail sistem K3 pabrik penuh dirujuk ke rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi prosedur operasional EDM Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan sensor batas ketinggian minyak (<em>float switch</em>) karena dianggap sering salah memicu alarm saat flushing.</p>
  </details>
  <details>
  <summary><h3>B. Keselamatan Laser Cutting: Radiasi Optik dan Fume Logam (Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahaya sinar pantul tak terlihat (khususnya Fiber 1,06 μm pada retina) dan bahaya asap potong logam/plastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan penutup interlock ruang laser dan filtrasi asap berfungsi sebelum pengoperasian.</p>
  <h4>Poin bahasan</h4><p>Laser Fiber ($1,06\,\mu\text{m}$) sangat berbahaya karena tidak terlihat namun menembus langsung ke retina mata (wajib penutup ruang ber-interlock kelas 1 dan kaca pelindung bersertifikat OD sesuai panjang gelombang!) [S-1, S-2]; sistem <em>fume extractor</em> HEPA + karbon aktif; larangan mutlak memotong PVC (gas HCl).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas keselamatan laser (Class 1 enclosure vs Class 4); OD eyewear; fume extractor.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP wajib: jangan pernah membypass sakelar interlock pintu mesin laser; verifikasi kipas ekstraktor asap menyala dan filter tidak mampet sebelum menekan tombol start.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kacamata pengaman laser CO₂ ($10,6\,\mu\text{m}$) sama sekali <strong>tidak</strong> melindungi mata dari radiasi Fiber laser ($1,06\,\mu\text{m}$) [S-2]. Latihan: sebutkan 2 alasan mengapa pemotongan bahan berlapis seng (galvanis) membutuhkan penyedot asap khusus yang sehat.</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan laser ANSI Z136/IEC 60825 lengkap dirujuk ke rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan laser Bab 6–9.</p>
  <h4>Kesalahan umum</h4><p>Melihat langsung area potong melalui pintu terbuka saat servis tanpa memakai kacamata pelindung khusus panjang gelombang yang cocok.</p>
  </details>
  <details>
  <summary><h3>C. Keselamatan AWJ: Bahaya Injeksi Tekanan Tinggi dan Kebisingan</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bahaya fatal semburan air 400 MPa (mampu menembus tulang) serta perlindungan telinga dan mata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mematuhi zona aman di sekitar kepala potong dan mengendalikan kebisingan potong terendam.</p>
  <h4>Poin bahasan</h4><p>Semburan air bertekanan ultra-tinggi (400 MPa) bersifat seperti pisau bedah tak terlihat yang dapat menyebabkan cedera injeksi dalam serius; wajib menjaga jarak tangan/anggota tubuh saat katup terbuka, pakai pelindung mata (risiko percikan pasir), dan pelindung telinga (terutama saat potong di atas permukaan air &gt;95 dBA) [S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>High-pressure injection injury; ear protection; depressurization lockout.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur LOTO singkat: sebelum membuka fitting pipa, orifice, atau focusing tube, matikan pompa dan pastikan tekanan manometer turun tepat ke <strong>0 MPa</strong> (buang tekanan sisa di akumulator!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengendurkan baut pipa tekanan tinggi tanpa melepas tekanan sisa akumulator dapat melepaskan semburan air tajam yang menembus sarung tangan kulit biasa dalam sekejap [S-5]. Latihan: sebutkan 2 manfaat utama menenggelamkan benda kerja sedikit di bawah air catcher tank.</p>
  <h4>Batas Cakupan</h4><p>Prosedur LOTO pabrik lengkap berada di rumpun K3 dan Ergonomi Industri.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pengoperasian pompa dan catcher tank Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menahan benda kerja kecil di dekat kepala nosel AWJ menggunakan tangan saat jet sedang berjalan.</p>
  </details>
  <details>
  <summary><h3>D. Keselamatan USM: Ergonomi Getaran, Pelindung Mata, dan Kebisingan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perlindungan dasar operator saat bekerja dengan getaran frekuensi tinggi dan percikan bubur abrasif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengendalikan risiko percikan slurry abrasif dan paparan bising ultrasonik/subharmonik.</p>
  <h4>Poin bahasan</h4><p>Percikan bubur abrasif tajam (SiC/B₄C) berisiko iritasi mata dan lantai licin; suara desisan kavitasi subharmonik di dekat frekuensi dengar; risiko panas/cedera sentuh pada ujung sonotrode yang berosilasi 20 kHz [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>Subharmonic noise; pelindung mata; lockout sonotrode.</p>
  <h4>Rumus &amp; prosedur</h4><p>SOP singkat: gunakan kacamata pengaman saat menyetel nosel slurry, matikan daya generator sebelum menyentuh atau mengganti pahat sonotrode, dan segera bersihkan tumpahan air abrasif di lantai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyentuh ujung sonotrode yang sedang aktif pada frekuensi 20 kHz dapat menyebabkan luka bakar gesekan lokal seketika akibat percepatan puluhan ribu $g$ [S-1]. Latihan: sebutkan bahaya utama menghirup debu bubuk abrasif kering saat mencampur slurry baru.</p>
  <h4>Batas Cakupan</h4><p>Pengendalian paparan debu silika/abrasif rinci dirujuk ke K3 industri.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan pengantar USM Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menuang bubuk abrasif kering halus di area terbuka tanpa masker partikulat sehingga terhirup pekerja.</p>
  </details>
  <details>
  <summary><h3>E. Pengelolaan Limbah: Lumpur Garnet, Residu Filter EDM, dan Daur Ulang</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan limbah khas proses non-tradisional serta peluang daur ulang kawat kuningan dan pasir garnet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan pemilahan limbah padat/cair yang patuh lingkungan.</p>
  <h4>Poin bahasan</h4><p>Limbah utama: (1) <em>kawat kuningan bekas Wire EDM</em> (logam berharga tinggi — 100% dapat didaur ulang dijual sebagai scrap kuningan bersih); (2) <em>lumpur filtrasi/karbon EDM</em> (mengandung logam berat &amp; oli — wajib dikelola sebagai limbah B3); (3) <em>lumpur garnet AWJ</em> (jika memotong logam biasa umumnya dapat dipisahkan airnya dan sebagian didaur ulang; bila memotong timbal/berilium/komposit berbahaya wajib diuji &amp; diolah sebagai B3) [S-3, S-5].</p>
  <h4>Definisi &amp; notasi</h4><p>Scrap kuningan; sludge dewatering; limbah B3 logam berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan limbah: jangan membuang langsung air bak catcher AWJ atau cairan dielektrik EDM ke saluran pembuangan kota tanpa sedimentasi, penyaringan, dan pemeriksaan batas baku mutu limbah logam berat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bengkel Wire EDM aktif dapat mengumpulkan ratusan kilogram kawat kuningan bersih per tahun untuk didaur ulang dan menutup sebagian biaya operasional [S-3]. Latihan: sebutkan perbedaan penanganan lumpur garnet hasil memotong batu granit dibanding hasil memotong paduan timbal.</p>
  <h4>Batas Cakupan</h4><p>Kepatuhan hukum lingkungan mengikuti peraturan pemerintah daerah/nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek K3 &amp; lingkungan menuju sintesis penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kawat kuningan bekas bernilai jual tinggi dengan sampah oli kotor sehingga kehilangan nilai daur ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Integrasi Lintas Proses, Proyek Terpadu, dan Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyintesis penggunaan hibrida proses non-tradisional dengan pemesinan CNC konvensional, menyajikan proyek latihan terpadu, serta daftar pustaka terverifikasi.</p>
  <details>
  <summary><h3>A. Strategi Manufaktur Hibrida: CNC + EDM + AWJ/Laser</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan proses gabungan agar setiap teknologi bekerja pada zona kekuatan terkuatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan rute produksi multi-proses yang menekan waktu dan biaya sekaligus memenuhi toleransi ketat.</p>
  <h4>Poin bahasan</h4><p>Pola hibrida industri klasik: (1) <em>AWJ/Laser</em> untuk potong blank cepat mendekati bentuk akhir → <em>CNC Milling</em> untuk datum, lubang presisi &amp; kantong terbuka → <em>Sinker/Wire EDM</em> khusus sudut tajam/rusuk dalam pasca-hardening [S-1, S-2, S-3].</p>
  <h4>Definisi &amp; notasi</h4><p>Hybrid routing; datum transfer; finishing allowance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan datum: selalu sisakan sisi datum datar bersih yang difrais CNC untuk mempermudah referensi pengukuran saat benda kerja berpindah dari AWJ/laser menuju Wire EDM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah die stamping baja keras dipotong kasar AWJ untuk menghemat waktu frais 3 jam, lalu di-hardening, di-datum ulang dengan gerinda/CNC, dan lubang profil presisinya diselesaikan dengan Wire EDM 3 skim pass [S-3, S-5]. Latihan: susun urutan hibrida terbaik untuk membuat cetakan kaca optik berlubang bintang.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus penuh cetakan injeksi dibahas mendalam pada Buku 82.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Buku 81 sebagai transisi langsung ke Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Memaksa satu mesin tunggal mengerjakan seluruh fitur benda kerja rumit padahal kombinasi dua proses lebih cepat 4 kali lipat.</p>
  </details>
  <details>
  <summary><h3>B. Tren Inovasi: Laser Daya Ultra-Tinggi, Mikro-EDM, dan Otomatisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan arah perkembangan modern teknologi tanpa kontak di industri manufaktur presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak otomatisasi dan peningkatan efisiensi daya pada pemilihan investasi masa depan.</p>
  <h4>Poin bahasan</h4><p>Laser Fiber daya 12–40 kW (mendorong batas ketebalan pelat baja &gt;30 mm bersaing langsung dengan plasma/AWJ); <em>Micro-EDM</em> (elektroda &lt;50 $\mu$m untuk lubang nozel injektor bahan bakar &amp; medis); pemuatan pelat otomatis dan kontrol fokus AI [S-1, S-2].</p>
  <h4>Definisi &amp; notasi</h4><p>High-power fiber laser; Micro-EDM; lights-out automation.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip evaluasi teknologi baru: timbang kenaikan produktivitas kecepatan potong terhadap kebutuhan infrastruktur pendukung (daya listrik gardu, gas nitrogen kapasitas besar, dan keselamatan radiasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemakaian laser 20 kW meningkatkan kecepatan potong pelat 15 mm beberapa kali lipat dibanding generasi 3 kW, namun juga membutuhkan investasi sistem pendingin dan ekstraksi asap lebih besar [S-1]. Latihan: sebutkan 2 aplikasi industri presisi yang sangat bergantung pada lubang Micro-EDM.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar tren; tidak membahas fisika laser ultra-cepat femtosecond.</p>
  <h4>Keterkaitan</h4><p>Memberikan wawasan masa depan bagi insinyur produksi.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan daya laser dari 4 kW ke 12 kW otomatis mengurangi biaya per meter menjadi sepertiga tanpa memperhitungkan biaya modal mesin.</p>
  </details>
  <details>
  <summary><h3>C. Proyek Akhir Terpadu: Rencana Proses &amp; Estimasi Tiga Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menugaskan pembaca menyusun paket perencanaan proses lengkap untuk tiga komponen industri berbeda karakteristik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh rumus, matriks pemilihan, standar kualitas, dan estimasi biaya dari Bab 1–17.</p>
  <h4>Poin bahasan</h4><p>Tiga skenario proyek: (1) <em>Die plate baja D2 62 HRC</em> tebal 20 mm dengan sudut dalam tajam $R = 0,15\text{ mm}$ ($\pm 0,01\text{ mm}$); (2) <em>Braket aluminium 7075-T6</em> tebal 25 mm bebas HAZ; (3) <em>Panel stainless 304</em> tebal 3 mm jumlah 500 unit siap las TIG [S-1, S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Process sheet; kalkulasi waktu &amp; biaya; spesifikasi RFQ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keluaran wajib per komponen: (a) proses terpilih &amp; alasan, (b) estimasi kecepatan/waktu siklus dengan rumus relevan, (c) kode mutu tepi (ISO 9013 / Q1–Q5 / skim pass), (d) daftar periksa K3 utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada komponen 1, pilih Wire EDM kawat brass $\varnothing 0,25\text{ mm}$ (atau $0,20\text{ mm}$) + 3 skim pass untuk menjamin $R_{\min} \le 0,15\text{ mm}$ dan toleransi $\pm 0,01\text{ mm}$. Latihan: selesaikan perhitungan lengkap komponen 2 dan 3 menggunakan rumus Bab 6, 10, dan 16.</p>
  <h4>Batas Cakupan</h4><p>Merupakan latihan mandiri sintesis untuk menguji penguasaan utuh Buku 81.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan pembuka sebelum membaca studi kasus penuh Buku 82.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyebut nama proses tanpa menyertakan kalkulasi parameter, standar kualitas tepi, dan catatan keselamatan.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Terpadu dan Pemetaan Keterkaitan Lintas Buku</h3></summary>
  <p><strong>Catatan:</strong> Merangkum istilah teknis kunci keempat proses dan menegaskan hubungan Buku 81 dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai terminologi resmi industri tanpa mencampuradukkan konsep antar-proses.</p>
  <h4>Poin bahasan</h4><p>Glosarium ringkas: MRR, spark gap, overburn, recast/white layer, DC arc, skim cut, kerf, Rayleigh length, dross, striation, ISO 9013 ($u$, $R_{z5}$), Q1–Q5, orifice, focusing tube, stream lag, sonotrode, dan slurry; peta rujukan ke Buku 46 (pengelasan laser), Buku 82 (studi kasus cetakan), dan rumpun K3 [S-1, S-2, S-4].</p>
  <h4>Definisi &amp; notasi</h4><p>Glosarium istilah; peta rujukan lintas buku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi terminologi: selalu bedakan <em>kerf</em> (celah potong total) dari <em>offset</em> (setengah kerf) dan <em>overburn</em> (jarak erosi samping tambahan pada EDM).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencampur istilah <em>abrasive slurry</em> (USM — partikel melayang bebas dalam air kecepatan rendah) dengan <em>abrasive waterjet</em> (AWJ — partikel kering disedot ke jet air supersonik). Latihan: uji pemahaman 6 istilah kunci dengan menjelaskan artinya dalam satu kalimat teknis masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup istilah yang benar-benar digunakan dalam Bab 1–17.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi bahasa baku seri Stepping-Stone.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan istilah generik 'laser potong' tanpa menyebut jenis sumber CO₂ atau Fiber saat menyusun spesifikasi teknis.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Pustaka Primer dan Ketertelusuran Sumber</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan seluruh referensi primer dan standar resmi yang diverifikasi serta dirujuk di sepanjang Blueprint Buku 81.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri setiap rumus, standar kualitas tepi, dan konsep proses ke sumber otoritatifnya.</p>
  <h4>Poin bahasan</h4><p>[S-1] Kalpakjian, S. &amp; Schmid, S. R. (2020/2023), <em>Manufacturing Engineering and Technology</em> (8th ed. in SI Units, Pearson, ISBN 978-1-292-42224-4), https://api.pageplace.de/preview/DT0400.9781292422299_A42937630/preview-9781292422299_A42937630.pdf (Bab 1–18). [S-2] Groover, M. P. (2019), <em>Fundamentals of Modern Manufacturing: Materials, Processes, and Systems</em> (7th ed., Wiley, ISBN 978-1-119-47521-7), https://mechivra.kutgentechnologies.com/en/app/courses/manufacturing-engineering/manufacturing-methods/nontraditional-machining/references (Bab 1–18). [S-3] Jameson, E. C. (2001), <em>Electrical Discharge Machining</em> (Society of Manufacturing Engineers, ISBN 978-0-87263-521-0), https://books.google.com/books/about/Electrical_Discharge_Machining.html?id=FJbdIKGmfSgC (Bab 2–5, 14–17). [S-4] ISO 9013:2017 (+ Amd 1:2024), <em>Thermal cutting — Classification of thermal cuts — Geometrical product specification and quality tolerances</em>, ringkasan referensi https://fabvn.com/fab-quality/iso-9013-laser-cut-edge-quality/ dan https://powerrubber.com/en/blog/cutting-norms (Bab 1, 6–9, 12, 14–16). [S-5] Momber, A. W. &amp; Kovacevic, R. (1998), <em>Principles of Abrasive Water Jet Machining</em> (Springer-Verlag London, ISBN 3540762396), https://dergipark.org.tr/en/pub/trakyafbd/article/245931 (Bab 10–12, 14–18).</p>
  <h4>Definisi &amp; notasi</h4><p>Format sitasi [S-1]–[S-5] terpetakan langsung ke bab relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketertelusuran: rumus MRR EDM &amp; neraca energi laser merujuk [S-2], prinsip EDM &amp; flushing merujuk [S-3], mutu tepi ISO 9013 &amp; Q1–Q5 merujuk [S-4], fisika &amp; erosi AWJ merujuk [S-5], dan rangkuman lintas proses merujuk [S-1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembaca yang ingin mempelajari tabel batas numerik ketegaklurusan $u$ dan kekasaran $R_{z5}$ per ketebalan pelat diarahkan langsung ke naskah resmi ISO 9013:2017 (+ Amd 1:2024) [S-4]. Latihan: petakan setiap klaim numerik kunci pada proyek akhir Bab 18.C ke satu kode sumber [S-1]–[S-5].</p>
  <h4>Batas Cakupan</h4><p>Hanya memuat sumber primer dan standar yang benar-benar diverifikasi selama penyusunan blueprint; tidak memuat referensi fiktif.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketertelusuran bibliografis menyeluruh sesuai standar mutu seri Blueprint Produksi Ebook.</p>
  <h4>Kesalahan umum</h4><p>Mengutip standar ISO atau angka laju potong tanpa mencantumkan edisi tahun dan syarat materialnya.</p>
  </details>
</details>
