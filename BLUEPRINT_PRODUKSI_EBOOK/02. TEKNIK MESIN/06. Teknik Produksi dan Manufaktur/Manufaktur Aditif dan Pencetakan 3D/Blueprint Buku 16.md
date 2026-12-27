<h1>Blueprint Buku 16: Multi-Material dan Produksi Massal: PolyJet dan MJF</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 16</li>
<li><strong>Judul Kerja:</strong> <em>Multi-Material dan Produksi Massal: PolyJet dan MJF</em></li>
<li><strong>Target Pembaca:</strong> Insinyur pengembangan produk, desainer mekanikal (<em>DfAM</em>), praktisi prototipe multi-material, dan manajer produksi seri polimer</li>
<li><strong>Versi &amp; Status:</strong> Edisi Produksi 1.0 (18 Bab, 91 Subbab) — Siap diaudit</li>
</ul>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> PolyJet dan material jetting: resin multi-warna dan multi-material; HP Multi Jet Fusion (MJF): agen fusing dan detailing; prospek produksi seri (part consolidation); perbandingan biaya per bagian versus PBF dan binder jetting; studi kasus jig, fixture, dan housing elektronik. TIDAK membahas kimia resin/agen secara mendalam (milik rumpun Polimer, Keramik, dan Komposit di Material dan Metalurgi), tidak membahas elektronika printing (milik bidang 04 KELISTRIKAN), dan tidak membahas PBF dan DED (milik Buku 14–15 (Teknik Produksi dan Manufaktur)).</p>

<details>
<summary><h2>Bab 1: Peta Proses Multi-Material dan Produksi Seri: PolyJet serta MJF</h2></summary>

<p><strong>Catatan:</strong> Menempatkan Material Jetting (PolyJet) dan Powder Bed Fusion berbasis agen (HP MJF) sesuai ISO/ASTM 52900:2021 serta menegaskan batasnya dari PBF logam dan DED.</p>

  <details>
  <summary><h3>A. Klasifikasi ISO/ASTM 52900:2021: Material Jetting vs MJF</h3></summary>

  <p><strong>Catatan:</strong> Membedakan mekanisme penyemprotan tetesan fotopolimer UV dari peleburan ranjang serbuk polimer berbantuan lampu inframerah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan prinsip kerja PolyJet (Material Jetting) dan HP MJF (Powder Bed Fusion) berdasarkan wujud bahan baku dan sumber energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Material Jetting (PolyJet/MJP): menyemprotkan tetesan resin cair lalu memadatkan seketika dengan sinar UV</li>
    <li>HP Multi Jet Fusion (MJF): menyemprotkan fusing dan detailing agent di atas ranjang serbuk PA12/TPU lalu melebur dengan lampu IR</li>
    <li>PolyJet unggul pada multi-warna penuh, gradasi kekakuan Shore A, dan permukaan sangat halus</li>
    <li>MJF unggul pada produksi seri komponen fungsional polimer tanpa penyangga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju volumetrik bangun Q_v (cm^3/jam); ketebalan lapisan t_L (µm); waktu siklus per lapisan tau_L (s).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Q_v,MJF = A_b × t_L × (3600 / tau_L) dengan A_b luas bidang bangun (cm^2) dan t_L dalam cm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak bangun MJF seluas A_b = 1.064 cm^2 (380 × 280 mm), t_L = 0,008 cm (80 µm), dan tau_L = 10,5 s menghasilkan Q_v = 2.918 cm^3/jam volume ranjang. Latihan: bila rasio pengepakan komponen 10%, berapa volume komponen bersih per jam? (Kunci: 291,8 cm^3/jam). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PBF logam atau DED (milik Buku 14 dan Buku 15).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar istilah untuk Bab 2–7 (PolyJet) dan Bab 8–13 (MJF).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklasifikasikan MJF ke dalam Material Jetting hanya karena memakai printhead inkjet.</p>

  </details>

  <details>
  <summary><h3>B. Peran Komplementer PolyJet dan MJF dalam Pengembangan Produk</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan tim rekayasa beralih dari prototipe visual/haptik PolyJet ke produksi seri fungsional MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pasangan teknologi tepat pada setiap fase siklus pengembangan produk dari konsep hingga pra-seri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase konsep dan ergonomi: PolyJet mencetak tombol karet, gagang overmold, dan housing transparan sekaligus</li>
    <li>Fase uji fungsi dan lingkungan: MJF PA12 mencetak snap-fit, braket, dan saluran fluida kedap air</li>
    <li>Fase transisi ke injeksi: MJF memenuhi kebutuhan 50–10.000 unit sebelum cetakan baja jadi</li>
    <li>Menghindari pemborosan biaya dengan memisahkan uji visual dan uji beban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya unit prototipe visual C_vis (USD); biaya unit fungsional C_func (USD); waktu tunggu T_lead (hari).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan tahap: (1) uji ergonomi/warna → PolyJet; (2) uji jatuh/tekanan/seri → MJF; (3) volume sangat tinggi → cetak injeksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: peluncuran perangkat medis memakai 3 unit PolyJet multi-warna untuk uji dokter, lalu 250 unit MJF PA12 untuk uji fungsi lapangan sebelum cetakan injeksi disetujui. Latihan: sebutkan teknologi paling tepat untuk prototipe seal elastis Shore A 40 bertumpang-tindih dengan bodi kaku dalam satu cetak. (Kunci: PolyJet). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a); RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia formulasi resin dasar berada pada rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan strategi produk ke analisis ekonomi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai PolyJet resin kaku standar untuk menguji beban struktural panas jangka panjang.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Ringkas dengan SLS, SLA, dan FDM</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan posisi PolyJet dan MJF terhadap tiga proses polimer lain tanpa mengulang bahasan mendalamnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kebutuhan support, kepadatan permukaan, dan isotropi mekanik antar-proses polimer utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SLS dan MJF sama-sama mencetak PA12 bebas penyangga; MJF lebih cepat lewat lampu IR seluruh bidang</li>
    <li>SLA/MSLA unggul biaya rendah untuk resin tunggal detail tinggi namun perlu penyangga padat</li>
    <li>FDM ekonomis untuk prototipe kasar tetapi sangat anisotropik pada sumbu Z</li>
    <li>PolyJet satu-satunya platform multi-material sejati dengan gradasi Shore A 27–95</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio isotropi kekuatan I_z = UTS_Z / UTS_XY (mendekati 1,0 menunjukkan sifat merata).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>MJF umumnya menunjukkan I_z ≈ 0,90–0,98 karena pemanasan inframerah menembus antar-lapisan lebih seragam dibanding laser tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spesimen MJF PA12 mencatat UTS_XY = 48 MPa dan UTS_Z = 45 MPa sehingga I_z = 0,94 (hampir isotropik). Latihan: jika FDM memiliki UTS_XY = 40 MPa dan UTS_Z = 22 MPa, hitung I_z FDM tersebut. (Kunci: 0,55). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan fisika laser CO2 SLS maupun optik LCD MSLA.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju matriks keputusan lintas proses Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh komponen hasil cetak 3D polimer memiliki kekuatan sumbu Z yang sama lemah.</p>

  </details>

  <details>
  <summary><h3>D. Batas Cakupan Buku 16 dan Antarmuka Lintas Bidang</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan wilayah kajian Buku 16 terhadap Buku 14–15, cabang material, dan bidang Kelistrikan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi pemilik bahasan untuk topik kimia resin, elektronika cetak, dan proses logam aditif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan inti: PolyJet multi-material, HP MJF fusing/detailing agent, konsolidasi komponen, ekonomi seri, dan studi kasus jig/fixture/housing</li>
    <li>Rujukan keluar: kimia sintesis fotopolimer/agen (Polimer, Keramik, dan Komposit)</li>
    <li>Rujukan keluar: pencetakan jalur konduktif/PCB (04 Kelistrikan)</li>
    <li>Rujukan keluar: PBF logam dan DED (Buku 14–15)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks batas cakupan memetakan parameter masukan/keluaran tanpa duplikasi teori dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek tiga syarat gerbang sebelum menyusun spesifikasi: apakah terkait PolyJet/MJF, bukan metalurgi logam, dan bukan desain sirkuit listrik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing elektronik MJF dirancang di Buku 16 (dinding, boss sekrup, snap-fit), sementara jalur antena tercetaknya diserahkan ke bidang 04 Kelistrikan. Latihan: sebutkan pemilik bahasan untuk sintesis kimia monomer akrilat fotopolimer. (Kunci: rumpun Polimer, Keramik, dan Komposit). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mendefinisikan batas cakupan tingkat buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh Bab 2–18 agar bebas tumpang tindih dengan buku tetangga.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyelipkan bab penuh reaksi polimerisasi radikal bebas di dalam buku produksi mekanikal.</p>

  </details>

  <details>
  <summary><h3>E. Alur Kerja Produksi End-to-End PolyJet dan MJF</h3></summary>

  <p><strong>Catatan:</strong> Memetakan tahapan operasional dari penyiapan model CAD/3MF hingga kontrol mutu akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan stasiun kerja serta titik periksa mutu untuk produksi PolyJet dan MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur PolyJet: persiapan file warna/Shore (3MF/VRML) → cetak → lepas support gel/water-soluble → UV post-cure opsional</li>
    <li>Alur MJF: nesting 3D → cetak &amp; pendinginan ranjang → unpacking &amp; bead blasting → vapor smoothing/dyeing → QC</li>
    <li>Perbedaan waktu pendinginan: PolyJet langsung siap lepas support, MJF perlu 12–48 jam pendinginan lambat</li>
    <li>Titik tahan mutu (hold point) di setiap perpindahan stasiun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total waktu penyelesaian lead time T_tot = T_prep + T_build + T_cool + T_post + T_qc (jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada MJF, T_cool alami dapat memakan 50% total siklus kecuali menggunakan unit pendinginan cepat (fast cooling).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pekerjaan MJF membutuhkan T_prep = 1 jam, T_build = 10 jam, T_cool = 12 jam, T_post = 2 jam, dan T_qc = 1 jam → T_tot = 26 jam. Latihan: jika fast cooling memangkas T_cool menjadi 4 jam, berapa T_tot baru? (Kunci: 18 jam). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem penjadwalan ERP pabrik berada pada cabang teknik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan perencanaan kapasitas produksi seri Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membongkar ranjang serbuk MJF saat suhu inti masih &gt;120 °C sehingga komponen melengkung dan oksidasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Kerja dan Arsitektur Sistem PolyJet / Material Jetting</h2></summary>

<p><strong>Catatan:</strong> Mengulas cara kepala cetak inkjet meneteskan resin fotopolimer, pengerasan UV langsung, serta sistem penyangga larut air.</p>

  <details>
  <summary><h3>A. Mekanisme Penyemprotan Tetesan dan Pengerasan UV Seketika</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan siklus per-lapisan cetak PolyJet dari penyemprotan, perataan roller, hingga curing lampu UV.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung jumlah lapisan total dan resolusi vertikal pada mode cetak High Quality vs High Speed.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Printhead piezoelektrik menyemprotkan tetesan resin pikoliter pada resolusi tinggi</li>
    <li>Roller perata meratakan kelebihan resin agar tinggi tiap lapisan presisi</li>
    <li>Lampu UV LED/merkuri langsung mengeraskan lapisan saat lintasan berlangsung</li>
    <li>Pilihan tebal lapisan Stratasys: 14–27 µm (standar/HQ) hingga 55 µm (Super High Speed)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal lapisan t_L (µm); resolusi cetak X/Y (DPI, misal 2.400 × 300 DPI atau 1.200 × 300 DPI mode HQ); tinggi model H (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlah lapisan N_L = ceil((H × 1000) / t_L).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model tinggi H = 28 mm dicetak pada t_L = 14 µm (HQ) versus t_L = 27 µm (HS). Penyelesaian: N_HQ = 2.000 lapisan; N_HS = 1.038 lapisan. Latihan: hitung N_L untuk model setinggi 44 mm pada mode Super High Speed 55 µm. (Kunci: 800 lapisan). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia fotoinisiator polimerisasi UV.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan kehalusan permukaan dan waktu cetak pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan resolusi vertikal 14–30 µm dengan jaminan toleransi dimensi ±14 µm.</p>

  </details>

  <details>
  <summary><h3>B. Akurasi Dimensi, Penyimpangan 1-Sigma vs 2-Sigma</h3></summary>

  <p><strong>Catatan:</strong> Menerjemahkan data akurasi katalog PolyJet menjadi pita toleransi desain yang realistis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung deviasi tipikal PolyJet untuk komponen di bawah dan di atas 100 mm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Deviasi Stratasys pada resin kaku Vero: di bawah 100 mm ±100–150 µm (1σ) atau ±180 µm (2σ)</li>
    <li>Di atas 100 mm: ±200 µm atau ±0,06–0,2% panjang komponen (tergantung seri mesin)</li>
    <li>Mode glossy memberi permukaan sangat mulus; mode matte menghasilkan tekstur seragam namun lebih kasar</li>
    <li>Pengaruh posisi di tray dan penyusutan UV ringan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas deviasi 1-sigma (67% populasi) dan 2-sigma (95% populasi) terhadap model STL nominal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fitur &lt;100 mm gunakan batas konservatif ±0,18–0,20 mm; untuk &gt;100 mm gunakan max(±0,20 mm; ±0,2%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang housing L = 160 mm pada kelas 2σ (±0,2%): deviasi = ±0,32 mm. Latihan: hitung deviasi untuk fitur L = 250 mm pada spesifikasi ±0,06% (minimal ±0,20 mm). (Kunci: ±0,20 mm, karena 0,06% × 250 = 0,15 mm &lt; 0,20 mm). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran CMM tingkat lanjut dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: Stratasys (2025)). Menjadi dasar pemilihan toleransi jig dan fixture Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip angka 1σ (67%) sebagai jaminan 100% lulus inspeksi produksi.</p>

  </details>

  <details>
  <summary><h3>C. Material Penyangga Gel dan Larut Air (Water-Soluble Support)</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan strategi pelepasan support untuk geometri rapuh, rongga tipis, dan elastomer.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode pembersihan penyangga yang tepat agar dinding tipis tidak patah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Support gel (SUP705) dilepas dengan semprotan air bertekanan (waterjet)</li>
    <li>Support larut air (SUP706 / water-soluble) direndam larutan basa ringan/air untuk geometri rapuh</li>
    <li>Permukaan yang bersentuhan dengan support cenderung tampak lebih matte dibanding permukaan bebas</li>
    <li>Pengeringan sempurna diperlukan sebelum pengujian mekanik atau perakitan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan semprot maksimum aman p_jet (bar); waktu perendaman t_soak (jam); rasio volume support V_sup / V_part.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dinding tipis &lt;0,8 mm atau elastomer lunak, wajib pakai metode perendaman larut air untuk mencegah sobek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen elastomer dengan dinding 0,5 mm dan rongga internal tidak boleh disemprot waterjet langsung; gunakan perendaman teragitasi. Latihan: sebutkan dampak estetika utama pada permukaan PolyJet yang menempel di support. (Kunci: permukaan tampak lebih matte/kusam). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan limbah air basa laboratorium mengikuti SOP K3 lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi aturan orientasi desain PolyJet Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan semprotan waterjet tekanan penuh jarak dekat ke rusuk tipis 0,5 mm.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Istilah PolyJet (Stratasys) vs MJP (3D Systems)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kesamaan dan perbedaan utama dua merek dominan dalam keluarga Material Jetting.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan perbedaan jenis material penyangga dan arsitektur ruang cetak antara PolyJet dan MultiJet Printing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PolyJet adalah merek Stratasys; MultiJet Printing (MJP) adalah merek 3D Systems</li>
    <li>Keduanya sama-sama memakai tetesan fotopolimer UV dari printhead inkjet</li>
    <li>MJP banyak menggunakan penyangga lilin (wax support) yang dilelehkan di oven</li>
    <li>PolyJet menonjol pada pencampuran digital multi-material dan warna penuh Pantone</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Material Jetting (MJT) adalah nama baku netral vendor sesuai ISO/ASTM 52900:2021.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menulis spesifikasi tender umum, gunakan istilah netral Material Jetting dan cantumkan target Shore/akurasi/warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model anatomi pembuluh darah sangat halus diuntungkan oleh lilin leleh MJP yang tidak meninggalkan bekas gores, sedangkan gagang overmold multi-durometer unggul di PolyJet. Latihan: sebutkan nama resmi netral vendor bagi PolyJet dan MJP menurut ISO/ASTM. (Kunci: Material Jetting). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan harga kontrak lisensi antar-vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman istilah Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampurkan file resin dan parameter kalibrasi MJP ke dalam mesin PolyJet.</p>

  </details>

  <details>
  <summary><h3>E. Stabilitas Termal dan Umur Pakai Fotopolimer PolyJet</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan keterbatasan suhu defleksi panas (HDT) dan degradasi sinar UV terhadap resin PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai batas suhu operasi komponen PolyJet menggunakan data HDT dan Tg.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resin kaku Vero memiliki HDT sekitar 45–57 °C @ 1,82 MPa dan Tg 47–65 °C</li>
    <li>Resin tahan panas tinggi (High Temp) dan silicone-like tertentu (data sheet hingga 150–200 °C tanpa beban) tetap perlu uji aplikasi</li>
    <li>Paparan sinar matahari/UV berlebih dalam jangka panjang dapat menguningkan dan membuat resin getas</li>
    <li>Kelonggaran mekanik (creep) terjadi lebih cepat pada beban kontinu dibanding nilon MJF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heat Deflection Temperature (HDT, °C); Glass Transition Temperature (Tg, °C); perpanjangan saat patah (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman desain: suhu kerja kontinu T_op &lt;= HDT - 10 °C untuk mencegah pelunakan struktur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: resin Vero dengan HDT = 51 °C @ 1,82 MPa hanya disarankan untuk suhu kerja kontinu &lt;= 41 °C. Latihan: mengapa komponen PolyJet luar ruang perlu dilapisi clear coat anti-UV? (Kunci: menahan degradasi UV yang menguningkan dan merapuhkan fotopolimer). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a); PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme kimia fotodegradasi radikal tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: Stratasys (2025)). Menjadi alasan peralihan ke MJF PA12 untuk uji lingkungan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resin Vero standar untuk jig penyolderan atau kompartemen mesin mobil bersuhu 80 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Material Digital, Multi-Warna, dan Gradasi Shore A pada PolyJet</h2></summary>

<p><strong>Catatan:</strong> Mendalami kemampuan pencampuran voxel resin kaku, elastomer, transparan, dan warna penuh untuk simulasi produk realistis.</p>

  <details>
  <summary><h3>A. Pencampuran Digital Kaku–Elastomer (Shore A 27 hingga 95)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana pencampuran tetesan resin kaku dan elastomer menghasilkan nilai kekerasan digital menengah.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tingkat kekerasan Shore A yang sesuai untuk gasket, grip lunak, tombol, dan overmold.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kombinasi resin kaku (Vero) dan elastomer (Agilus30/Tango) dalam satu voxel menghasilkan Shore A 27–95</li>
    <li>Material mirip silikon (AR-G1L Shore A 35, AR-G1H Shore A 65) mencapai elongasi patah 160%</li>
    <li>Tidak perlu proses cetak dua tahap atau pengeleman terpisah</li>
    <li>Keterbatasan: ketahanan sobek dan elastisitas jangka panjang masih di bawah karet cetak kompresi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala kekerasan elastomer Shore A (0–100); skala polimer kaku Shore D (Vero ≈ 85–88 Shore D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemilihan praktis: A 30–40 untuk seal sangat lunak; A 50–65 untuk grip ergonomis; A 80–95 untuk bumper/kaki tahan geser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gagang bor listrik didesain dengan inti kaku Shore D 86 dilapisi zona genggaman digital Shore A 60 dalam satu pekerjaan cetak. Latihan: rentang Shore A berapa yang tersedia dari kombinasi elastomer dan resin kaku pada katalog Stratasys? (Kunci: Shore A 27 hingga Shore A 95). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a); PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian kimia ketahanan oli/pelarut elastomer dirujuk ke data sheet resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan desain antarmuka ikatan mekanik pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat pantul balik (compression set) elastomer PolyJet setara silikon injeksi penuh.</p>

  </details>

  <details>
  <summary><h3>B. Material Kaku, Tough, dan Transparan Optik</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kekuatan tarik, modulus elastis, dan kejernihan optik resin Vero, VeroClear, dan ToughONE.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pemilihan resin kaku atau transparan untuk lensa prototipe dan rumah komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Vero kaku: kekuatan tarik 55–70 MPa (beberapa varian 50–65 MPa), modulus 2,6–3,5 GPa</li>
    <li>ToughONE: ketahanan impak Izod 90 J/m dengan elongasi 22–58% untuk fungsi snap-fit</li>
    <li>VeroUltraClearS: transmisi cahaya tinggi setelah pemolesan dan pelapisan bening</li>
    <li>Perbedaan sifat antara mode cepat dan kualitas tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan tarik UTS (MPa); modulus elastisitas E (GPa); ketahanan impak Izod notched (J/m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung regangan luluh pendekatan epsilon ≈ sigma / E untuk memeriksa batas tekuk klip.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan impak Izod menunjukkan ToughONE (90 J/m) jauh lebih tangguh dibanding resin kaku konvensional (14–30 J/m). Latihan: sebutkan pasca-proses utama agar prototipe VeroClear benar-benar bening optik. (Kunci: pengamplasan halus, pemolesan, dan pelapisan clear coat). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan indeks bias lensa optik presisi tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi housing transparan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan hasil langsung bening seperti kaca tanpa menghilangkan bekas permukaan matte.</p>

  </details>

  <details>
  <summary><h3>C. Pencetakan Multi-Warna Penuh dan Profil Warna</h3></summary>

  <p><strong>Catatan:</strong> Mengatur format berkas 3MF/OBJ/VRML dan kalibrasi warna agar prototipe menyerupai produk akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih format berkas CAD yang tepat untuk mempertahankan informasi tekstur dan warna voxel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format STL tidak menyimpan data warna atau material multi-bagian</li>
    <li>Gunakan format 3MF, OBJ+MTL, atau VRML untuk memetakan tekstur grafis dan transparansi</li>
    <li>Pencocokan warna industri menggunakan acuan Pantone tervalidasi</li>
    <li>Keterbatasan lapisan permukaan tipis saat diampelas (warna dapat terkelupas)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang warna cetak CMYKW (Cyan, Magenta, Yellow, Black, White) plus resin bening.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur ekspor: (1) pastikan tiap bodi padat terpisah tertutup rapat; (2) tetapkan warna/tekstur per bodi atau peta UV; (3) ekspor sebagai 3MF; (4) verifikasi di perangkat lunak slicer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prototipe kemasan botol parfum dengan label teks tajam diekspor ke 3MF agar teks tertanam rapi di bawah lapisan transparan luar. Latihan: mengapa format STL tidak cocok untuk ekspor warna multi-material PolyJet? (Kunci: STL hanya menyimpan jaring segitiga geometri tanpa metadata warna/material). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori manajemen warna ICC tingkat percetakan offset tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada persiapan berkas Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengampelas permukaan luar model berwarna tipis hingga lapisan warna dasar putih terekspos.</p>

  </details>

  <details>
  <summary><h3>D. Antarmuka Ikatan Multi-Material dan Interlock Mekanik</h3></summary>

  <p><strong>Catatan:</strong> Merancang sambungan antara zona kaku dan lunak agar tidak terkelupas saat ditekuk berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkuat ikatan antarmuka dua material berbeda dengan gradien digital atau kaitan mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ikatan kimia antar-fotopolimer pada PolyJet cukup kuat untuk beban ringan</li>
    <li>Pada beban tarik/kupas tinggi, tambahkan transisi gradien bertahap sepanjang 2–4 mm</li>
    <li>Sisipkan fitur mechanical interlock (dovetail/lubang jangkar) antara elastomer dan inti kaku</li>
    <li>Hindari sudut tajam 90 derajat di garis batas dua material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang zona transisi L_tr (mm); tegangan kupas antarmuka sigma_p (MPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasi zona transisi bertahap dan kaitan mekanik membagi konsentrasi tegangan di tepi sambungan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tombol karet tekan pada housing kaku diberi bibir pengunci bawah (undercut) selebar 1,2 mm agar tidak lepas setelah ratusan kali tekan. Latihan: mengapa transisi gradien lebih tahan sobek daripada batas keras tajam? (Kunci: mencegah lonjakan konsentrasi tegangan akibat lompatan modulus elastis). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis mekanika retak antarmuka bimaterial FEM berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada aturan DfAM PolyJet Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempelkan lapisan tipis elastomer 0,5 mm rata di atas permukaan licin tanpa kunci mekanik.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan Bahan Silicone-Like dan Penyimpanan Kartrid</h3></summary>

  <p><strong>Catatan:</strong> Memahami masa simpan kartrid resin UV serta perbedaan perilaku silicone-like dibanding silikon cor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist penyimpanan dan kontrol masa kedaluwarsa kartrid resin PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kartrid resin sensitif terhadap suhu tinggi dan paparan cahaya</li>
    <li>Masa simpan terbatas (lazim 12–18 bulan) sehingga wajib sistem FIFO</li>
    <li>Material silicone-like menawarkan detail halus 30 µm dan dinding 0,3–0,5 mm, tetapi bukan silikon medis/industri murni</li>
    <li>Flushing garis material saat berganti warna/jenis boros resin bila tidak dijadwalkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>First-In First-Out (FIFO) untuk rotasi inventori kartrid dan limbah purge volume V_purge (g).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan pekerjaan dengan kombinasi resin yang sama untuk meminimalkan limbah purge.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu kali ganti jenis resin membuang purge 80–150 g; menggabungkan 5 pesanan ke satu tray memangkas biaya resin limbah hingga &gt;60%. Latihan: sebutkan perbedaan utama AR-G1L dan AR-G1H menurut data sheet PROTIQ. (Kunci: AR-G1L Shore A 35, tahan panas hingga 200 °C; AR-G1H Shore A 65, lebih stabil dimensi, hingga 150 °C). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi biokompatibilitas ISO 10993 dirujuk ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi kalkulasi biaya bahan terbuang di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghiraukan tanggal kedaluwarsa resin sehingga viskositas naik dan merusak printhead.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Desain untuk PolyJet (DfAM Multi-Material)</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan resolusi halus dan penyangga larut air PolyJet menjadi panduan geometri dinding, rongga, orientasi, dan toleransi.</p>

  <details>
  <summary><h3>A. Ketebalan Dinding Minimum dan Fitur Detail Halus</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan ketebalan dinding aman sesuai kekakuan resin dan kebutuhan pembersihan support.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tebal dinding minimum untuk resin kaku, elastomer, dan komponen yang dibersihkan waterjet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fitur mikro tanpa beban dapat dicetak hingga 0,3–0,5 mm (silicone-like) atau 0,6 mm (kaku)</li>
    <li>Untuk dinding panjang yang dibersihkan waterjet, gunakan minimal 1,0–1,5 mm</li>
    <li>Area kecil tipis berongga berisiko bengkok saat support melarut</li>
    <li>Perkuat rusuk dasar dengan fillet R &gt;= 0,5 mm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal dinding t_w (mm); panjang dinding bebas L_w (mm); rasio kerampingan L_w / t_w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila L_w / t_w &gt; 20 pada dinding elastomer, pilih support larut air agar tidak robek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selongsong elastomer sepanjang 20 mm dengan dinding 0,5 mm memiliki L_w/t_w = 40 (sangat rentan). Wajib pakai perendaman larut air. Latihan: berapa tebal dinding minimum praktis agar aman disemprot waterjet? (Kunci: 1,0–1,5 mm). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dinding MJF PA12 dibahas terpisah pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti sifat support Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain sirip tipis 0,4 mm sepanjang 50 mm lalu dibersihkan memakai waterjet tekanan tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Orientasi Cetak, Mode Glossy vs Matte, dan Efek Tangga</h3></summary>

  <p><strong>Catatan:</strong> Mengatur posisi model di tray untuk memaksimalkan kehalusan visual, ketepatan lubang, dan kecepatan cetak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tinggi Z tray dan memprediksi pengaruh orientasi terhadap waktu cetak serta kualitas permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu cetak PolyJet sangat bergantung pada tinggi maksimum Z di tray</li>
    <li>Meletakkan komponen datar menekan waktu cetak tetapi memperluas bidang support bawah</li>
    <li>Orientasi glossy menghasilkan permukaan mengilap bebas kontak support pada sisi atas</li>
    <li>Sumbu lubang kritis sebaiknya menghadap vertikal agar bentuk lingkaran lebih presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi tumpuan maksimum Z_max (mm); luas proyeksi bawah A_proj (cm^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Minimalkan Z_max untuk memangkas waktu cetak; pilih mode matte bila keseragaman tampilan seluruh sisi lebih diutamakan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat 100 × 40 × 10 mm dicetak tidur (Z = 10 mm) selesai jauh lebih cepat daripada dicetak berdiri (Z = 100 mm). Latihan: sisi mana yang selalu mendapat permukaan mengilap pada mode glossy? (Kunci: sisi atas yang tidak bersentuhan dengan material support). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaruh orientasi termal MJF dibahas pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoptimalkan biaya waktu cetak pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan satu komponen tinggi ramping berdampingan dengan 10 pelat tipis sehingga waktu cetak seluruh tray melonjak.</p>

  </details>

  <details>
  <summary><h3>C. Desain Rongga Tertutup, Lubang Drainase, dan Saluran Dalam</h3></summary>

  <p><strong>Catatan:</strong> Mencegah terperangkapnya resin atau gel support di dalam komponen berongga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang lubang drainase agar support dapat dikeluarkan bersih dari rongga internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rongga tanpa lubang membuang resin mahal dan berpotensi retak karena perbedaan ekspansi</li>
    <li>Tambahkan minimal dua lubang drainase diameter &gt;= 2–3 mm</li>
    <li>Untuk saluran sempit berkelok, wajib pakai support larut air</li>
    <li>Hindari kantong buntu dalam model transparan yang merusak kejernihan visual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter lubang drainase d_dr (mm); panjang saluran L_ch (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua lubang saling terhubung untuk memungkinkan pembilasan sirkulasi larutan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: casing pompa transparan diberi lubang d = 3 mm di kedua ujung agar cairan pembersih support mengalir mulus. Latihan: sebutkan dua risiko rongga internal tertutup penuh tanpa lubang drainase. (Kunci: jebakan support/resin mahal dan potensi retak/distorsi). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Lubang buang serbuk MJF dibahas di Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain rongga ke efisiensi biaya bahan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak model anatomi jantung dengan pembuluh buntu menggunakan support gel non-larut.</p>

  </details>

  <details>
  <summary><h3>D. Celah Perakitan, Engsel, dan Print-in-Place Multi-Material</h3></summary>

  <p><strong>Catatan:</strong> Merancang celah gerak (clearance) antar-bagian kaku dan sambungan lentur hidup (living hinge).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan celah minimum agar dua bagian kaku terpisah bersih setelah support dilepas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah minimum antar-bagian gerak kaku lazim 0,3–0,5 mm</li>
    <li>Living hinge dapat dicetak langsung memakai elastomer Shore A 60–85 tanpa celah</li>
    <li>Pastikan rongga celah dapat diakses larutan pelarut support</li>
    <li>Tambahkan toleransi lebih longgar pada bagian yang menempel ke permukaan matte</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah nominal radial c_r (mm) dan ketebalan engsel elastomer t_h (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan c_r &gt;= 0,4 mm bila panjang kontak &gt;10 mm agar support larut sempurna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak dengan tutup engsel lunak memakai elastomer Shore A 70 tebal 1,2 mm dan pengunci snap-fit bercelah 0,4 mm. Latihan: celah minimum berapa yang disarankan untuk bagian bergerak print-in-place PolyJet? (Kunci: 0,3–0,5 mm). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fatik engsel plastik cetak injeksi berada di rumpun desain polimer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan ke aplikasi jig/fixture multi-material Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai celah 0,05 mm untuk engsel kaku sehingga menyatu saat curing UV.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Persiapan Berkas CAD ke Slicer PolyJet</h3></summary>

  <p><strong>Catatan:</strong> Memastikan model multi-bodi bersih dari kesalahan jaring segitiga dan siap cetak tanpa revisi berulang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan audit file 3MF/OBJ sebelum menekan tombol cetak pada tray mahal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan setiap volume material tertutup rapat (watertight manifold)</li>
    <li>Cek tidak ada tumpang tindih geometri antar-bodi berbeda material</li>
    <li>Tetapkan urutan nama material dan nilai Shore secara eksplisit</li>
    <li>Sertakan catatan mode glossy/matte dan jenis support yang diminta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Status integritas mesh (manifold = YA, self-intersection = 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur 4 langkah: (1) cek mesh; (2) cek batas tumpang tindih; (3) tetapkan pemetaan material; (4) verifikasi pratinjau penampang lapisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua bodi (grip karet dan bodi kaku) saling tumpang tindih 0,2 mm dalam CAD; diperbaiki dengan boolean subtract sebelum ekspor 3MF agar slicer tidak bingung. Latihan: mengapa boolean subtract wajib pada rakitan multi-material? (Kunci: menghindari konflik dua jenis resin menempati voxel yang sama). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma perbaikan STL otomatis perangkat lunak komersial tidak dijabarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok PolyJet sebelum memasuki teknologi HP MJF pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim file rakitan mentah yang belum dipisahkan materialnya ke operator mesin.</p>

  </details>

  <details>
  <summary><h3>F. Validasi Warna dan Kesesuaian Toleransi Prototipe PolyJet</h3></summary>

  <p><strong>Catatan:</strong> Memastikan warna, transparansi, dan dimensi prototipe multi-material sesuai spesifikasi desain sebelum diserahkan ke pemangku kepentingan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun kriteria penerimaan warna visual dan dimensi akhir untuk prototipe PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocokkan sampel warna cetak terhadap acuan Pantone di bawah pencahayaan standar D65</li>
    <li>Uji kejernihan optik lensa VeroUltraClearS setelah pemolesan dan clear coat</li>
    <li>Verifikasi kesesuaian fitur tekan dan elastomer Shore A 27–95 secara manual</li>
    <li>Catat deviasi dimensi kritis terhadap batas katalog ±0,10–0,20 mm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks beda warna Delta E dan standar pencahayaan ruang inspeksi D65.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi akhir: (1) inspeksi visual warna; (2) ukur 3 dimensi utama; (3) uji fungsi tombol/seal; (4) dokumentasi foto persetujuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prototipe kemasan transparan disetujui setelah lensa jernih lolos inspeksi D65 dan ukuran tutup berada pada 45,00 ± 0,15 mm. Latihan: standar sumber cahaya apa yang umum digunakan untuk evaluasi visual warna? (Kunci: pencahayaan standar D65). (Sumber: Stratasys (2025)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji kelelahan siklus ribuan kali pada komponen produksi seri MJF.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum memasuki HP Multi Jet Fusion pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kecocokan warna PolyJet di bawah lampu ruangan kekuningan yang tidak terkalibrasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Prinsip Kerja dan Arsitektur Sistem HP Multi Jet Fusion (MJF)</h2></summary>

<p><strong>Catatan:</strong> Membedah proses peleburan serbuk polimer menggunakan agen fusing, agen detailing, dan lampu inframerah.</p>

  <details>
  <summary><h3>A. Mekanisme Agen Fusing, Agen Detailing, dan Lampu Inframerah</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan peran ganda kedua agen kimia dalam menghasilkan geometri tajam dan bagian dalam yang padat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan fungsi termal fusing agent dan detailing agent di atas ranjang serbuk PA12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fusing agent (gelap/penyerap IR) disemprotkan di area yang harus meleleh dan menyatu</li>
    <li>Detailing agent (berbasis air/pendingin) disemprotkan tepat di tepi batas untuk mencegah thermal bleed</li>
    <li>Lampu inframerah (IR) menyapu seluruh lebar bidang sekaligus sehingga jauh lebih cepat dari laser titik tunggal</li>
    <li>Lapisan setebal 80 µm dicetak dengan laju ~10,5 s per lapisan pada mode seimbang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi printhead termal 1.200 dpi; laju tetesan 30 juta tetesan per detik; tebal lapisan t_L = 0,08 mm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Profil energi termal dikontrol otomatis oleh kamera termal atas (top-down thermal camera) untuk menjaga suhu homogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ketajaman tepi lubang MJF diperoleh karena detailing agent menguap di perbatasan bagian padat dan serbuk bebas sehingga menahan rembesan panas. Latihan: apa akibatnya jika detailing agent gagal menyemprot di tepi lubang kecil? (Kunci: thermal bleed melelehkan serbuk sekitar sehingga lubang menyempit/oval). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia formula paten agen HP tidak dibahas mendalam (rumpun Polimer/Kimia).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman kompensasi lubang MJF Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap proses MJF hanya membutuhkan satu jenis cairan pengikat seperti Binder Jetting.</p>

  </details>

  <details>
  <summary><h3>B. Siklus Termal Ranjang: Pemanasan, Peleburan, dan Pendinginan</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan peran suhu dasar ranjang dalam mencegah pelengkungan dan menjaga keseragaman sifat mekanik.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio daur ulang serbuk dan memetakan kurva suhu siklus MJF PA12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk dipanaskan mendekati titik lelehnya (PA12 Tm ≈ 187 °C DSC) sebelum agen disemprotkan</li>
    <li>Peleburan selektif terjadi dengan lonjakan energi IR ringan hanya pada area ber-fusing agent</li>
    <li>Pendinginan lambat di dalam build unit menekan tegangan sisa internal</li>
    <li>Keterbatasan: tidak seperti logam, serbuk PA12 berlebih wajib dicampur serbuk segar (refresh ratio lazim 20% segar / 80% daur ulang)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik leleh DSC T_m = 187 °C; densitas curah serbuk 0,425 g/cm^3; densitas komponen 1,01 g/cm^3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rasio kebutuhan serbuk segar per pekerjaan: m_fresh = r_fresh × m_total_bed.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu ranjang MJF memuat 20 kg serbuk dengan rasio penyegaran standar r_fresh = 20%. Maka dibutuhkan minimal 4 kg serbuk baru dan 16 kg serbuk daur ulang. Latihan: jika komponen menyerap 3 kg, berapa serbuk sisa yang masih bisa disimpan ulang (asumsi rugi 5%)? (Kunci: 16,15 kg). (Sumber: ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter sintesis polimer PA12 tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan daur ulang serbuk ke struktur biaya Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai 100% serbuk daur ulang tanpa tambahan serbuk segar sehingga permukaan menjadi kasar seperti kulit jeruk (orange peel).</p>

  </details>

  <details>
  <summary><h3>C. Kepadatan Kemas (Packing Density) dan Pengaturan Panas Ruang</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana distribusi komponen 3D memengaruhi kestabilan suhu dan biaya per bagian.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kepadatan kemas ranjang (packing density) untuk mengoptimalkan satu siklus MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Packing density tipikal MJF berada pada kisaran 8–12% (bisa mencapai ~15% dengan penyusunan cermat)</li>
    <li>Terlalu padat di satu sudut memicu penumpukan panas (thermal sink) dan warpage</li>
    <li>Terlalu renggang membuat biaya tetap siklus terbagi ke sedikit unit</li>
    <li>Susun komponen secara simetris dan sisakan jarak aman minimal 5–8 mm antar-bagian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Packing density rho_pack = (sum V_part / V_build_box) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Volume kotak bangun standar Seri 4200/5200: 380 × 280 × 380 mm ≈ 40.432 cm^3.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 80 housing masing-masing bervolume 45 cm^3 dimasukkan ke kotak bangun 40.432 cm^3 → rho_pack = (3.600 / 40.432) × 100% = 8,9%. Latihan: berapa unit maksimum agar rho_pack tidak melampaui 12%? (Kunci: 107 unit). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Algoritma auto-nesting perangkat lunak tidak dijabarkan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menentukan biaya unit produksi seri pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk seluruh komponen besar rapat di dasar kotak bangun tanpa jarak pendinginan.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan Mode Cetak Balanced, Fast, dan Mechanical</h3></summary>

  <p><strong>Catatan:</strong> Memilih profil parameter cetak sesuai prioritas kecepatan, kekuatan, atau kehalusan permukaan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan trade-off antara waktu per lapisan, kekuatan tarik, dan kerapatan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode Balanced: kompromi terbaik antara kecepatan (~10,5 s/lapisan), akurasi, dan sifat mekanik</li>
    <li>Mode Fast: memangkas waktu siklus untuk prototipe fungsional cepat</li>
    <li>Mode Mechanical: memaksimalkan kepadatan dan kekuatan tarik/elongasi</li>
    <li>Perubahan mode wajib diikuti verifikasi ulang toleransi fitur kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu per lapisan tau_L (s); profil sapuan roller (1× roll, 2× inject pada mode balanced).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi waktu cetak Z: T_build = ceil(H_max / 0,08) × tau_L / 3600 (jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kotak bangun setinggi H_max = 320 mm pada mode balanced (tau_L = 10,5 s) membutuhkan 4.000 lapisan × 10,5 s = 11,67 jam. Latihan: bila tinggi bangun dipangkas menjadi 200 mm, berapa waktu cetak? (Kunci: 7,29 jam). (Sumber: ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Parameter firmware internal produsen mesin bersifat tertutup.</p>

  <h4>Keterkaitan</h4>
  <p>Mempengaruhi penjadwalan throughput harian Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah mode cetak ke Fast pada produksi seri yang sudah dikualifikasi pada mode Balanced.</p>

  </details>

  <details>
  <summary><h3>E. Arsitektur Processing Station: Pendinginan dan Pembersihan</h3></summary>

  <p><strong>Catatan:</strong> Memahami peran stasiun pemrosesan terintegrasi untuk mengekstrak komponen dari kue serbuk panas secara aman.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur kerja dari build unit keluar printer hingga komponen siap bead blasting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Build unit beroda dipindahkan dari printer ke processing station tanpa mengganggu cetak berikutnya</li>
    <li>Pendinginan alami maupun cepat menurunkan suhu hingga aman disentuh dan stabil dimensi</li>
    <li>Pemulihan serbuk otomatis menyaring dan mencampur ulang rasio 80/20</li>
    <li>Pengendalian debu polimer tertutup meningkatkan keamanan operator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu putar build unit (turnaround time) menentukan kebutuhan jumlah troli cadangan per printer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu printer idealnya didukung minimal 2 build unit agar cetak baru langsung mulai saat batch lama mendingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila T_build = 11 jam dan T_cool = 12 jam, satu build unit membatasi utilisasi printer di bawah 48%. Dua build unit menaikkan utilisasi hingga &gt;90%. Latihan: hitung kenaikan output mingguan dengan 2 build unit pada contoh tersebut. (Kunci: hampir 2 kali lipat). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan sistem HVAC pabrik berada pada rumpun utilitas pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis kapasitas lini seri Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli printer kedua saat hambatan sebenarnya adalah kekurangan build unit pendinginan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Material Utama HP MJF dan Karakteristik Mekaniknya</h2></summary>

<p><strong>Catatan:</strong> Mengulas sifat mekanik, termal, kimia, dan batasan pakai PA12, PA11, TPU, serta PA12 glass-filled.</p>

  <details>
  <summary><h3>A. PA12 (Nilon 12): Tulang Punggung Produksi Fungsional</h3></summary>

  <p><strong>Catatan:</strong> Memetakan sifat mekanik standar ISO/ASTM untuk PA12 MJF sebagai material acuan utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan kekuatan tarik, lentur, dan kekerasan PA12 untuk desain braket atau housing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekuatan tarik (XY/Z): hingga 48 MPa (ISO 527-1 / ASTM D638)</li>
    <li>Modulus elastisitas: 1.700–1.800 MPa; kekuatan lentur: 65–70 MPa (ISO 178)</li>
    <li>Elongasi patah: 20% (XY) / 15% (Z); Izod impact: 3,5 kJ/m^2 (ASTM D256)</li>
    <li>Kekerasan Shore D: 80 (ASTM D2240); ketahanan kimia sangat baik terhadap oli dan bahan bakar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai uji standar pada kondisi 23 °C dan kelembapan relatif 50%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor aman statis n_s &gt;= 2,0 terhadap tegangan kerja untuk mengompensasi variasi batch dan suhu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket PA12 (UTS = 48 MPa) dirancang memikul tegangan kerja 18 MPa → faktor aman aktual = 48/18 = 2,67 (lolos &gt;= 2,0). Latihan: hitung batas tegangan kerja maksimum jika n_s ditetapkan 2,5. (Kunci: 19,2 MPa). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat mekanik pada suhu ekstrem &gt;-20 °C atau &gt;100 °C wajib diuji tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan perbandingan terhadap resin PolyJet Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai data katalog PA12 kering langsung untuk aplikasi beban terus-menerus di suhu 90 °C.</p>

  </details>

  <details>
  <summary><h3>B. PA11 dan Komposit PA12 Glass-Bead (GF/GB)</h3></summary>

  <p><strong>Catatan:</strong> Memilih alternatif berbasis hayati ulet (PA11) atau kaku berdimensi stabil (PA12 GB).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan skenario penggunaan PA11 tahan impak dan PA12 GB tahan panas/kaku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PA11: keuletan lebih tinggi (elongasi lebih besar), cocok untuk prostetik, klip fleksibel, dan uji tabrak</li>
    <li>PA12 Glass-Bead (GB): kekakuan tinggi dan stabilitas dimensi baik untuk jig/fixture serta housing kaku</li>
    <li>Penambahan serat/manik kaca menurunkan elongasi sehingga kurang cocok untuk snap-fit lentur</li>
    <li>Keausan lebih cepat pada alat potong jika PA12 GB perlu dimesin ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulus lentur E_f (MPa) sebagai indikator kekakuan relatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan seleksi: pilih PA11 bila butuh tahan bentur/tekuk; pilih PA12 GB bila butuh kekakuan tinggi dan minim creep.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fixture pengelasan ringan non-logam memilih PA12 GB karena membutuhkan defleksi rendah saat dijepit, sementara engsel pelindung memilih PA11. Latihan: mengapa PA12 GB kurang ideal untuk kait snap-fit yang sering ditekuk? (Kunci: pengisi kaca menaikkan kekakuan namun menurunkan elongasi/kelenturan sehingga mudah patah). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi komposit serat karbon kontinu berada di luar lingkup MJF standar.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi jig dan fixture Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan PA12 GB untuk menggantikan klip lentur tipis tanpa memeriksa regangan patah.</p>

  </details>

  <details>
  <summary><h3>C. Elastomer TPU dari Ranjang Serbuk MJF</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan TPU MJF bebas penyangga terhadap elastomer cetak PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan memilih TPU MJF untuk komponen elastis fungsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>TPU serbuk menghasilkan komponen elastis tanpa struktur penyangga sama sekali</li>
    <li>Cocok untuk peredam getar, bantalan, grip, dan selang fleksibel bervolume seri</li>
    <li>Tidak memiliki kehalusan detail mikro 30 µm atau multi-warna seperti silicone-like PolyJet</li>
    <li>Tahan abrasi dan sobek tinggi untuk pemakaian berulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan elastomer khas TPU MJF (lazim Shore A 80–95) dan ketahanan sobek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih PolyJet silicone-like untuk prototipe sangat lunak/detail halus (Shore A 35–65); pilih TPU MJF untuk bagian elastis fungsional seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan peredam getar mesin diproduksi 500 unit memakai TPU MJF karena bebas support dan tahan sobek. Latihan: sebutkan keunggulan utama TPU MJF dibanding silicone-like PolyJet. (Kunci: bebas penyangga dan sifat mekanik/ketahanan sobek lebih cocok untuk komponen fungsional seri). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia kopolimer TPU dirujuk ke rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas pilihan elastomer antara Bab 3 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari kekerasan Shore A 30 sangat lunak dari serbuk TPU MJF standar.</p>

  </details>

  <details>
  <summary><h3>D. Performa Kedap Air (Watertightness) PA12 MJF</h3></summary>

  <p><strong>Catatan:</strong> Menilai keunggulan densitas tinggi MJF untuk saluran fluida dan katup industri bertekanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi desain komponen katup MJF PA12 menggunakan acuan uji tekanan ISO 9393 / EN ISO 16135.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset menunjukkan katup bola PA12 MJF memenuhi ketahanan tekanan nominal PN10 (1 MPa)</li>
    <li>Berbeda dengan SLS dan FFF berperekat yang sering terbatas sekitar 0,45 MPa sebelum rembes</li>
    <li>Uji tekanan air memakai durasi penahanan konstan (+2% / -1%) setelah pengondisian suhu ±2 °C</li>
    <li>Perlakuan vapor smoothing makin menyegel pori permukaan luar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan nominal PN10 = 1,0 MPa (10 bar) pada suhu acuan 20 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: kondisikan sampel minimal 1 jam pada suhu target, buang udara terperangkap, naikkan tekanan bertahap &gt;= 30 s hingga tekanan uji, lalu tahan sesuai standar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah katup bola MJF PA12 lulus uji cangkang dan dudukan pada 1 MPa tanpa kebocoran, melampaui batas ~0,45 MPa pembanding SLS/FFF berperekat. Latihan: berapa nilai tekanan nominal dalam bar untuk kelas PN10? (Kunci: 10 bar). (Sumber: ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Kode perancangan pipa industri penuh mengacu pada rumpun teknik perpipaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi housing elektronik tahan air (IP67) Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan ketebalan dinding saluran bertekanan tanpa memperhitungkan konsentrasi tegangan ulir.</p>

  </details>

  <details>
  <summary><h3>E. Penyerapan Air, Ketahanan Kimia, dan Penuaan PA12</h3></summary>

  <p><strong>Catatan:</strong> Menilai stabilitas dimensi komponen nilon PA12 di lingkungan lembap dan berminyak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan keunggulan penyerapan air rendah PA12 dibanding nilon PA6/PA66.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PA12 menyerap air jauh lebih sedikit dibanding PA6 sehingga dimensi lebih stabil</li>
    <li>Tahan baik terhadap hidrokarbon, oli pelumas, alkohol, dan larutan garam encer</li>
    <li>Kurang tahan terhadap asam mineral pekat dan pelarut fenol</li>
    <li>Penyegelan vapor smoothing menurunkan penyerapan kelembapan permukaan lebih jauh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan massa penyerapan air jenuh w_abs (%) dan perubahan dimensi delta_L/L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk lingkungan basah atau luar ruang kontinu, tambahkan uji rendam dan opsi vapor smoothing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen housing sensor otomotif terpapar oli mesin dan percikan air tetap stabil berkat sifat kimia PA12. Latihan: mengapa PA12 lebih disukai daripada PA6 untuk dudukan presisi di iklim lembap? (Kunci: penyerapan air PA12 lebih rendah sehingga perubahan dimensinya kecil). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji ketahanan korosi kimia khusus merujuk pada tabel kompatibilitas pemasok.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian material menuju aturan toleransi Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai PA12 MJF pada sistem pompa asam sulfat pekat tanpa validasi kimia.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Toleransi As-Printed, Kompensasi CAD, dan Standar MJF</h2></summary>

<p><strong>Catatan:</strong> Menerjemahkan sifat termal MJF menjadi tabel toleransi realistis dan offset kompensasi CAD untuk lubang, pin, dan ulir.</p>

  <details>
  <summary><h3>A. Pita Toleransi Umum MJF (±0,3 mm atau ±0,2%)</h3></summary>

  <p><strong>Catatan:</strong> Mengganti aturan umum ISO 2768 logam dengan spesifikasi toleransi MJF yang realistis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pita toleransi as-printed MJF untuk ukuran nominal di bawah dan di atas 152 mm.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi umum MJF PA12: ±0,012 inci (±0,30 mm) atau ±0,2%, mana yang lebih besar</li>
    <li>Batas tetap ±0,30 mm berlaku hingga sekitar 152 mm (6 inci)</li>
    <li>Di atas 152 mm, batas persentase ±0,2% yang mendominasi (misal 380 mm → ±0,76 mm)</li>
    <li>Jangan menempel catatan ISO 2768-f/m logam pada gambar nilon cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_MJF = ±max(0,30 mm; 0,002 × L_nom) untuk dimensi as-printed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fitur &lt;10 mm, ISO 2768-f (±0,10 mm) mustahil tercapai as-printed karena ukuran partikel serbuk 50–60 µm dan kekasaran Ra ~10 µm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hitung toleransi as-printed MJF untuk panjang 50 mm, 203 mm, dan 380 mm. Penyelesaian: 50 mm → ±0,30 mm; 203 mm → ±0,41 mm; 380 mm → ±0,76 mm. Latihan: berapa toleransi untuk komponen panjang 254 mm? (Kunci: ±0,51 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi pasca-pemesinan CNC akhir mengikuti standar permesinan terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar gambar teknik dan kontrak vendor Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan catatan umum ISO 2768-m pada gambar produksi MJF PA12 tanpa pengecualian.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan Akurasi Bidang XY vs Sumbu Vertikal Z</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa resolusi printhead 1.200 dpi tidak menjamin ketepatan sumbu Z setara XY.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memosisikan fitur dimensi kritis di dalam bidang XY agar variabilitas terjaga minimum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tepi bidang XY ditentukan langsung oleh kepala cetak 1.200 dpi</li>
    <li>Sumbu Z tersusun dari lapisan 80 µm yang rentan efek tangga (stair stepping) dan Z-growth</li>
    <li>Meskipun kekuatan tarik hampir isotropik, akurasi dimensi tetap anisotropik</li>
    <li>Letakkan lubang kritis dengan sumbu sejajar Z sehingga lingkarannya berada di bidang XY</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi sumbu kritis terhadap bidang datar X-Y mesin cetak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah tata letak: fitur lingkaran/dudukan presisi wajib berorientasi datar di bidang XY.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang poros berdiameter 20 mm dicetak dengan sumbu vertikal menghasilkan kebulatan lebih baik daripada lubang horizontal yang sedikit oval. Latihan: mengapa lereng landai kritis pada sumbu Z dapat memakan habis pita toleransi? (Kunci: efek tangga lapisan 80 µm membuat pembacaan kaliper dan CMM berbeda). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan Z-growth per posisi rak mesin tidak dijabarkan matematis penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada strategi nesting Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur lereng tangga MJF memakai kaliper datar lalu menyimpulkan alat ukur rusak.</p>

  </details>

  <details>
  <summary><h3>C. Offset Kompensasi CAD untuk Lubang dan Pin</h3></summary>

  <p><strong>Catatan:</strong> Mencegah penyempitan lubang akibat thermal bleed serta penyusutan ke arah pusat dinding.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan koreksi diameter lubang vertikal, lubang horizontal, dan pin pada berkas CAD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lubang vertikal (sumbu Z) tercetak lebih kecil: perbesar diameter +0,15 hingga +0,30 mm di CAD</li>
    <li>Lubang horizontal (sumbu XY) lebih kecil dan agak oval: perbesar +0,20 hingga +0,40 mm</li>
    <li>Pin atau tiang silinder tercetak nominal hingga sedikit besar: kurangi -0,05 hingga -0,10 mm</li>
    <li>Contoh nyata: lubang desain 5,0 mm sering terukur 4,7–4,8 mm bila tanpa offset</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Offset kompensasi CAD Delta_d (mm); diameter CAD baru d_CAD = d_nom + Delta_d.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tabel offset awal di prototipe pertama lalu verifikasi ulang sebelum membekukan file produksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang baut vertikal nominal d_nom = 5,0 mm diberi offset +0,25 mm sehingga d_CAD = 5,25 mm. Latihan: tentukan rentang d_CAD awal untuk lubang horizontal nominal 8,0 mm. (Kunci: 8,20–8,40 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan proses reaming/bor bila toleransi lubang &lt;= ±0,05 mm.</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan risiko kegagalan perakitan pada studi kasus Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan offset lubang yang sama untuk pin luar sehingga sambungan macet.</p>

  </details>

  <details>
  <summary><h3>D. Celah Bidang Kontak, Snap-Fit, dan Ulir Internal</h3></summary>

  <p><strong>Catatan:</strong> Merancang sambungan mekanik PA12 agar bebas seret akibat kekasaran permukaan 10 µm Ra.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan celah minimum untuk bidang temu, snap-fit, dan ulir cetak pada MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bidang kontak datar: beri celah 0,2–0,4 mm untuk mengatasi gesekan puncak kekasaran</li>
    <li>Snap-fit: beri celah minimum 0,3 mm agar tidak mengunci permanen saat menyusut</li>
    <li>Ulir internal cetak: modelkan ke batas longgar (misal H9) dengan offset ~0,5 mm</li>
    <li>Untuk beban tinggi atau bongkar-pasang sering, gunakan heat-set brass insert</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah permukaan c_face (mm) dan offset ulir cetak Delta_th (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan praktis ulir: diameter &lt;= M4 sebaiknya memakai sisipan kuningan panas (heat-set insert) atau ulir tap pasca-cetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua bagian casing yang saling meluncur diberi celah 0,30 mm pada sisi kontak dan sambungan baut memakai sisipan kuningan M3. Latihan: berapa celah minimum aman untuk sambungan bergerak pada panduan Makerly PA12? (Kunci: 0,3 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan torsi pengencangan baut baja-kuningan mengikuti katalog produsen insert.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada desain housing elektronik Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak ulir halus M2 langsung pada ranjang serbuk PA12 tanpa sisipan logam.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Post-Processing (Bead Blasting &amp; Vapor Smoothing) terhadap Dimensi</h3></summary>

  <p><strong>Catatan:</strong> Memperhitungkan pengikisan mikro permukaan agar press-fit tetap tepat setelah finishing.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan spesifikasi toleransi as-printed dan as-finished pada gambar teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bead blasting membuang serbuk sisa dan mengikis sekitar 10–20 µm permukaan</li>
    <li>Vapor smoothing melelehkan puncak kekasaran hingga ~2 µm Ra dan menyegel pori</li>
    <li>Vapor smoothing dapat mengurangi tebal dinding 0,01–0,03 mm dan membulatkan tepi tajam</li>
    <li>Selalu cantumkan di gambar apakah toleransi berlaku as-printed atau as-finished</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan dimensi per sisi delta_s (µm); kekasaran permukaan awal (10 µm Ra) vs akhir (~2 µm Ra).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dimensi kritis lebih ketat dari ±0,30 mm, tinggalkan stok machining lalu proses face/bore/ream.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pin berdiameter 10,00 mm mengalami pengurangan 0,02 mm per sisi pasca-vapor smoothing sehingga diameter menyusut menjadi 9,96 mm (mengubah press-fit). Latihan: berapa kekasaran Ra tipikal PA12 MJF setelah vapor smoothing? (Kunci: sekitar 2 µm Ra). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian bahan kimia pelarut vapor smoothing dilindungi paten vendor mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan desain toleransi ke post-processing Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gambar teknik tanpa keterangan apakah inspeksi dilakukan sebelum atau sesudah vapor smoothing.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan Kebutuhan Fungsional: PolyJet vs MJF</h2></summary>

<p><strong>Catatan:</strong> Menyajikan analisis teknis langsung kapan menggunakan PolyJet, kapan MJF, dan kapan menggabungkan keduanya.</p>

  <details>
  <summary><h3>A. Permukaan Halus dan Estetika Warna vs Ketahanan Lingkungan</h3></summary>

  <p><strong>Catatan:</strong> Memetakan trade-off tampilan visual tinggi terhadap ketangguhan mekanik jangka panjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih platform yang tepat untuk uji konsumen versus uji ketahanan lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PolyJet menawarkan permukaan sangat halus dan warna penuh Pantone siap pamer</li>
    <li>MJF menghasilkan warna abu-abu arang/hitam matte seragam (dapat diwarnai/dicelup hitam atau dicat)</li>
    <li>MJF tahan benturan, abrasi, kelembapan, dan oli jauh lebih baik dibanding resin Vero</li>
    <li>Gunakan kombinasi: cangkang tampilan PolyJet dan rangka dalam fungsional MJF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria visual (warna/transparansi/gloss) vs kriteria layanan (suhu/impak/kimia).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika komponen menerima beban gerak berulang atau kontak fluida panas, arahkan langsung ke MJF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: prototipe alat bedah elektronik memakai bodi pegangan MJF untuk uji jatuh dan tombol indikator transparan PolyJet. Latihan: platform mana yang lebih tahan terhadap percikan oli mesin dan suhu 70 °C? (Kunci: MJF PA12). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pelapisan cat otomotif profesional di luar lingkup bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar matriks keputusan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih PolyJet untuk komponen braket motor getaran tinggi hanya demi permukaan mengilap.</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan Prototipe Tunggal vs Throughput Produksi Seri</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan waktu pengiriman untuk 1 unit mendesak versus 500 unit produksi seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbedaan biaya waktu tunggu antara tray PolyJet cepat dan build unit MJF penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk 1 unit kecil mendesak: PolyJet langsung dicetak dan lepas support dalam beberapa jam tanpa pendinginan panjang</li>
    <li>Untuk 100–500 unit: MJF memproses seluruh batch dalam 1–2 build unit paralel (~24–36 jam total)</li>
    <li>PolyJet tidak berskala baik secara ekonomi untuk ratusan unit sama</li>
    <li>Biaya setup tetap per build MJF membuat batch tunggal sangat mahal bila ruang kosong</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Throughput efektif batch T_eff = N_b / T_tot (unit/jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila N_b = 1 dan mendesak &lt;12 jam → PolyJet; bila N_b &gt;= 20–50 → MJF hampir selalu menang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesanan 1 unit kenop kecil selesai di PolyJet dalam 6 jam. Pesanan 200 braket selesai di MJF dalam 28 jam total (7,1 unit/jam). Latihan: hitung T_eff bila 150 braket MJF tuntas dalam 25 jam. (Kunci: 6,0 unit/jam). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan waktu antrean pengiriman kurir.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung strategi pemesanan biro jasa Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memesan 1 buah klip kecil di MJF dengan membayar seluruh ruang kotak bangun.</p>

  </details>

  <details>
  <summary><h3>C. Kemampuan Multi-Material vs Konsolidasi Geometri Fungsional</h3></summary>

  <p><strong>Catatan:</strong> Membedakan dua makna efisiensi perakitan: menggabungkan sifat material vs menggabungkan bagian kaku.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan apakah kebutuhan penggabungan paling cocok memakai PolyJet atau MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PolyJet menggabungkan sifat material berbeda (kaku + karet + bening) dalam satu cetak</li>
    <li>MJF menggabungkan banyak bagian nilon kaku kompleks (engsel, klip, saluran) tanpa sekrup</li>
    <li>Konsolidasi MJF menurunkan jumlah suku cadang fungsional siap pakai</li>
    <li>Overmold karet tetap memerlukan perakitan terpisah pada produksi seri MJF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsolidasi material (PolyJet) vs konsolidasi struktural (MJF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kebutuhan fungsi: jika mutlak satu kesatuan beda kekerasan → PolyJet; jika beban tinggi satu bahan nilon → MJF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manifold udara dengan 4 saluran internal digabung menjadi 1 bagian MJF PA12 kedap tekan, sedangkan grip stetoskop dua kekerasan dicetak di PolyJet. Latihan: sebutkan jenis konsolidasi yang paling diuntungkan oleh kebebasan bebas support MJF. (Kunci: konsolidasi struktural komponen nilon berongga). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Overmolding injeksi dua-shot (2K) dibahas terpisah sebagai pembanding ekonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas strategi konsolidasi komponen Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharuskan satu cetak MJF menggabungkan zona kaca bening dan elastomer lunak.</p>

  </details>

  <details>
  <summary><h3>D. Ketahanan Jangka Panjang dan Sertifikasi Keamanan</h3></summary>

  <p><strong>Catatan:</strong> Menilai kestabilan sifat setelah 6–24 bulan penyimpanan atau pemakaian di lapangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi risiko penuaan UV dan perubahan kelembapan pada produk akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PA12 MJF stabil secara mekanik bertahun-tahun dalam kondisi ruang/industri normal</li>
    <li>Fotopolimer PolyJet dapat mengalami pengerasan lanjut dan kerapuhan akibat UV sekitar</li>
    <li>Penggunaan bahan tahan api (UL 94 V-0) dan kontak kulit perlu verifikasi sertifikat khusus</li>
    <li>Catat syarat lingkungan di dalam dokumen spesifikasi produk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Retensi kekuatan tarik R_ret = (UTS_aged / UTS_awal) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk produk bernilai jual akhir (&gt;1 tahun pakai), uji retensi penuaan wajib dijalankan sebelum rilis massal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing elektronik lapangan wajib mempertahankan kekuatan setelah paparan panas dan cahaya; PA12 MJF yang diwarnai hitam karbon lebih unggul terhadap UV dibanding resin bening PolyJet. Latihan: faktor lingkungan apa yang paling cepat menurunkan keuletan fotopolimer PolyJet tak terlapis? (Kunci: paparan sinar UV terus-menerus). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a); RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi UL dan FDA penuh merujuk ke lembaga pengujian resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat validasi kualitas Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjual prototipe tampilan PolyJet sebagai suku cadang luar ruang berumur panjang.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus Hibrida: Menggabungkan PolyJet dan MJF dalam Satu Rakitan</h3></summary>

  <p><strong>Catatan:</strong> Merancang produk nyata yang memaksimalkan keunggulan masing-masing proses tanpa kompromi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi subkomponen sebuah perangkat elektronik ke rute PolyJet atau MJF berdasarkan fungsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangka utama dan pengunci baterai: MJF PA12 (tahan jatuh dan murahan di jumlah seri)</li>
    <li>Jendela indikator LED bening dan gasket tombol lunak: PolyJet atau cetakan silikon vakum</li>
    <li>Desain antarmuka datum bersama agar toleransi ±0,20–0,30 mm tetap selaras</li>
    <li>Uji kecocokan rakitan pada prototipe pertama sebelum memesan batch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi tumpuk celah rakitan gabungan (RSS): T_tot = sqrt(T_MJF^2 + T_PJ^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan celah desain &gt;= T_tot untuk menjamin komponen hibrida masuk mulus tanpa gaya berlebih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing MJF (±0,30 mm) dipasangkan dengan tutup jendela PolyJet (±0,18 mm) → T_tot = sqrt(0,30^2 + 0,18^2) = 0,35 mm. Latihan: hitung T_tot jika toleransi sisi MJF naik ke ±0,40 mm. (Kunci: 0,44 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis tumpuk toleransi 3D Monte Carlo berada di rumpun GD&amp;T lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke desain DfAM MJF Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jumlah aritmetika nol celah untuk komponen dari dua teknologi berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Desain untuk HP MJF (DfAM Produksi Seri)</h2></summary>

<p><strong>Catatan:</strong> Mengoperasionalkan aturan ketebalan dinding, saluran serbuk, rusuk pengaku, dan nesting simetris PA12.</p>

  <details>
  <summary><h3>A. Ketebalan Dinding Minimum dan Rusuk Pengaku (Ribs)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah dinding tipis melengkung saat pendinginan serta menjaga kekuatan di area beban tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketebalan dinding dan proporsi rusuk pengaku PA12 MJF sesuai panduan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketebalan dinding minimum PA12 MJF: 0,5 mm (area bebas beban), namun 1,0–1,5 mm untuk area berbeban</li>
    <li>Shelling dinding tebal ke 2–3 mm menekan thermal bleed dan penyusutan berlebih</li>
    <li>Rusuk pengaku wajib dipasang pada permukaan datar tipis agar tidak melengkung</li>
    <li>Sudut kemiringan minimum dinding tertentu &gt;= 10° untuk meminimalkan efek tangga</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tebal dinding dasar t_w (mm); tebal rusuk t_rib (≈ 0,6–0,8 × t_w); tinggi rusuk h_rib.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika panel datar panjang &gt;50 mm dan tebal &lt;2,5 mm, wajib tambahkan jaringan rusuk pengaku diagonal/grid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup housing seluas 120 × 80 mm dirancang tebal seragam 2,2 mm dengan rusuk pengaku tebal 1,5 mm dan tinggi 5 mm agar tetap rata pasca-pendinginan. Latihan: rentang ketebalan shelling ideal untuk bagian tebal PA12 MJF menurut RapidMade adalah? (Kunci: 2–3 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dinding PolyJet dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat mekanik PA12 Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang blok nilon padat setebal 25 mm yang memicu penyusutan dan lengkung berat.</p>

  </details>

  <details>
  <summary><h3>B. Diameter Lubang, Saluran Serbuk, dan Celah Gerak</h3></summary>

  <p><strong>Catatan:</strong> Memastikan serbuk tak meleleh dapat dikeluarkan dengan bersih saat sandblasting.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan batas diameter lubang, saluran dalam, dan celah komponen bergerak pada MJF PA12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diameter minimum lubang dan saluran internal: &gt;= 1,5 mm agar tidak tersumbat saat depowdering</li>
    <li>Untuk saluran melengkung panjang, perbesar diameter menjadi &gt;= 3–4 mm</li>
    <li>Celah minimum antar-bagian bergerak (print-in-place): &gt;= 0,3 mm (0,5 mm disarankan untuk engsel panjang)</li>
    <li>Tambahkan lubang bantu keluar serbuk pada rongga besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter saluran d_ch (mm); panjang saluran L_ch (mm); celah gerak c_mov (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan d_ch &gt;= 1,5 mm dan c_mov &gt;= 0,3 mm sesuai panduan desain PA12 MJF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah rantai fleksibel cetak-di-tempat memakai pin berdiameter 4 mm dengan celah antar-tautan c_mov = 0,4 mm agar serbuk mudah disemprot bersih. Latihan: berapa diameter saluran minimum PA12 MJF agar tidak mampat? (Kunci: 1,5 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Lubang buang serbuk logam BJT dibahas pada Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel offset lubang Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang lubang semprotan air 0,8 mm panjang 30 mm lalu mengira serbuk bisa keluar.</p>

  </details>

  <details>
  <summary><h3>C. Desain Snap-Fit dan Living Hinge PA12</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kelenturan PA12/PA11 untuk mengganti sekrup logam pada housing seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung regangan pangkal kait snap-fit kantilever agar tidak patah saat perakitan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Snap-fit kantilever mengurangi jumlah sekrup dan mempercepat perakitan</li>
    <li>Tambahkan fillet besar di pangkal lengan untuk mencegah konsentrasi tegangan</li>
    <li>Celah minimum snap-fit: 0,3 mm agar bebas gangguan penyusutan</li>
    <li>Pilih PA11 untuk siklus tekuk berulang lebih panjang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Regangan maksimum pangkal balok kantilever epsilon = (3 × y × t) / (2 × L^2), dengan y defleksi (mm), t tebal pangkal (mm), L panjang lengan (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jaga regangan operasi epsilon tetap jauh di bawah batas elongasi aman PA12 (~3–4% untuk siklus berulang).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lengan snap-fit panjang L = 20 mm, tebal t = 1,6 mm, dan defleksi kait y = 1,5 mm memberi epsilon = (3 × 1,5 × 1,6) / (2 × 400) = 0,009 (0,9%, sangat aman). Latihan: hitung epsilon bila panjang lengan dipendekkan menjadi L = 12 mm. (Kunci: 0,025 atau 2,5%). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fatigue jutaan siklus snap-fit membutuhkan uji eksperimen nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan langsung pada desain housing elektronik Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat pangkal snap-fit menyiku tajam 90 derajat tanpa fillet.</p>

  </details>

  <details>
  <summary><h3>D. Susunan Simetris dalam Build Chamber (Thermal Balancing)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah distorsi dan perbedaan warna akibat ketidakseimbangan distribusi panas ranjang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tata letak batch komponen agar kepadatan panas merata di seluruh penampang Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari lonjakan mendadak luas penampang leleh (area layer) dari satu lapisan ke lapisan berikutnya</li>
    <li>Sebar komponen besar secara simetris dari tengah ke tepi dengan jarak aman</li>
    <li>Putar komponen bergeometri identik pada orientasi berbeda bila diperlukan uji rata-rata</li>
    <li>Gunakan rangka pengaman tipis (cage) untuk mencegah komponen mikro hilang saat blasting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gradien luas penampang antar-lapisan delta_A = |A_k+1 - A_k| / A_bed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Orientasikan bagian miring sedikit (10–20°) atau sebar ketinggian Z agar profil energi IR tetap mulus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 40 housing persegi disusun bertingkat selang-seling seperti papan catur sehingga profil panas tiap lapisan Z relatif konstan. Latihan: mengapa meletakkan komponen kecil (&lt;10 mm) di dalam sangkar (cage) tipis dianjurkan? (Kunci: mencegah komponen hilang tersedot sistem unpacking/blasting). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengaturan algoritma packing tertutup vendor tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: RapidMade / HP MJF (2025–2026)). Berpengaruh langsung pada keseragaman dimensi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk 50 komponen identik sejajar tepat di tinggi Z yang sama tanpa variasi jarak.</p>

  </details>

  <details>
  <summary><h3>E. Konsolidasi Rakitan pada Produksi Seri MJF</h3></summary>

  <p><strong>Catatan:</strong> Mendesain ulang beberapa komponen pelat/baut konvensional menjadi satu kesatuan siap pakai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelayakan penggabungan komponen sebelum membekukan desain produksi MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hilangkan sambungan baut, gasket terpisah, dan waktu perakitan manual</li>
    <li>Pertahankan modularitas pada bagian elektronik atau komponen yang sering diservis</li>
    <li>Pastikan desain hasil konsolidasi tetap muat dan hemat ruang di dalam build box</li>
    <li>Hitung penghematan biaya total per rakitan, bukan hanya harga cetak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konsolidasi R_k = (n_lama - n_baru) / n_lama × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya rakitan lama (cetak + baut + tenaga kerja) vs satu komponen MJF baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran udara kabin awalnya 5 bagian (baut + klip + las ultrasonik, biaya USD 22) dikonsolidasi menjadi 1 bagian MJF PA12 (USD 14,50) → R_k = 80%, hemat USD 7,50/unit. Latihan: hitung penghematan tahunan untuk volume 2.000 unit. (Kunci: USD 15.000/tahun). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi kelayakan tabrak otomotif penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok DfAM MJF sebelum masuk ke produksi seri Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan komponen elektronik tak tahan panas bersama rangka dalam satu desain permanen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Produksi Seri dan Manajemen Kapasitas HP MJF</h2></summary>

<p><strong>Catatan:</strong> Mengelola kapasitas cetak, troli pendinginan, rasio daur ulang, dan leher botol lini produksi seri MJF.</p>

  <details>
  <summary><h3>A. Perhitungan Throughput Harian dan Kebutuhan Build Unit</h3></summary>

  <p><strong>Catatan:</strong> Menghitung kapasitas harian berdasarkan waktu cetak, pendinginan, dan jumlah unit pendingin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan jumlah komponen per hari yang dapat diproduksi oleh satu lini MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu siklus penuh mencakup cetak, pendinginan alami/cepat, dan unpacking</li>
    <li>Menggunakan minimal 2 build unit menjaga printer terus beroperasi</li>
    <li>Kapasitas seri dipengaruhi kuat oleh kepadatan kemas ranjang (8–12%)</li>
    <li>Target OEE industri realistis berada pada kisaran 70–85%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah komponen per ranjang N_b; waktu cetak T_build (jam); jumlah build unit n_bu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Throughput efektif harian T_day = (24 / T_build) × N_b × eta_u.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu ranjang memuat N_b = 120 housing dengan T_build = 12 jam dan utilisasi eta_u = 0,85 → T_day = 2 × 120 × 0,85 = 204 unit/hari. Latihan: hitung T_day bila N_b naik menjadi 150 unit pada T_build dan eta_u yang sama. (Kunci: 255 unit/hari). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis antrean multi-mesin stokastik tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep processing station Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung output bulanan dengan asumsi 100% utilisasi tanpa jeda pendinginan dan perawatan.</p>

  </details>

  <details>
  <summary><h3>B. Manajemen Campuran Serbuk Segar dan Daur Ulang (80/20)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga konsistensi sifat mekanik dan warna dengan menjaga rasio penyegaran tetap stabil.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan pembelian serbuk segar PA12 per bulan berdasarkan konsumsi bersih dan rasio refresh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio standar MJF PA12: 20% serbuk segar / 80% daur ulang</li>
    <li>Pemakaian serbuk daur ulang &gt;85–90% menurunkan kekuatan dan membuat permukaan kasar</li>
    <li>Saring serbuk sisa setiap siklus untuk membuang serpihan kerak</li>
    <li>Catat nomor lot pemasok pada setiap tangki pencampur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio penyegaran r_fresh (0,20); massa ranjang total m_bed (kg); massa bagian bersih m_part (kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konsumsi serbuk segar minimal per siklus m_fresh = max(m_part, r_fresh × m_bed).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu ranjang MJF memuat m_bed = 20 kg dan mencetak bagian bersih m_part = 2,5 kg pada r_fresh = 0,20. Minimal serbuk segar adalah max(2,5; 4,0) = 4,0 kg. Latihan: jika volume produksi mencapai 20 siklus/bulan, berapa kg serbuk segar minimum per bulan? (Kunci: 80 kg). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian kimia DSC ulang laboratorium merujuk pada rumpun Polimer.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung pada biaya bahan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghemat biaya dengan terus memakai serbuk sisa lama tanpa menambahkan porsi segar.</p>

  </details>

  <details>
  <summary><h3>C. Konsistensi Antar-Batch dan Pengendalian Variasi Warna</h3></summary>

  <p><strong>Catatan:</strong> Memastikan komponen dari batch Senin dan batch Jumat seragam secara dimensi dan visual.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi faktor pemicu variasi warna abu-abu dan kekasaran antar-job MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Stabilitas suhu ruang cetak (20–25 °C) dan kelembapan menekan variasi</li>
    <li>Perawatan filter udara dan pembersihan kaca lampu IR rutin mencegah titik panas</li>
    <li>Proses pencelupan hitam (dyeing) menyamarkan beda nuansa abu-abu antar-batch</li>
    <li>Sertakan kupon uji saksi kecil pada tiap sudut build box</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kerataan warna Delta E (dE) dan sebaran kekuatan tarik antar-batch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target produksi konsumen: Delta E &lt;= 2,0–3,0 setelah proses dyeing hitam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua batch PA12 as-printed berbeda warna sedikit akibat beda rasio daur ulang; setelah pencelupan hitam standar, perbedaan visual hilang dengan Delta E &lt; 1,5. Latihan: mengapa kaca lampu IR wajib dibersihkan berkala? (Kunci: sisa debu menempel menghalangi energi IR sehingga peleburan tidak merata). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi spektrofotometer optik industri tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: RapidMade / HP MJF (2025–2026)). Berhubungan dengan finishing dyeing pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan jadwal pembersihan lampu IR dan printhead hingga muncul garis tipis cacat.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Batching Pesanan Campuran (Mixed-Build Nesting)</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan berbagai nomor suku cadang berbeda ke satu ranjang MJF agar utilisasi ruang maksimal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan biaya tetap siklus dengan menggabungkan beberapa produk kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gabungkan komponen sejenis yang memakai bahan dan mode cetak sama</li>
    <li>Kelompokkan berdasarkan tenggat kirim agar batch tidak menunggu terlalu lama</li>
    <li>Gunakan tanda emboss nomor ID kecil agar mudah dipilah saat unpacking</li>
    <li>Hindari mencampur satu komponen tebal kritis bersama puluhan klip super tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pemanfaatan ruang U_box = V_total_pesanan / V_target_box.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biaya cetak per cm^3 turun proporsional saat U_box meningkat mendekati kepadatan optimal 10–12%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu pesanan tunggal hanya mengisi 3% kotak bangun (biaya per unit USD 28). Ketika digabung dengan 3 pesanan lain hingga total 10%, biaya turun menjadi sekitar USD 11/unit. Latihan: bagaimana cara mencegah komponen kecil tertukar saat pembongkaran mixed-build? (Kunci: beri tanda ID emboss atau tempatkan di sangkar berlabel). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem penjadwalan ERP multi-pelanggan berada di cabang teknik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan margin biaya produksi seri Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur komponen PA12 mode Mechanical dengan mode Fast pada satu pekerjaan yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Rencana Pemeliharaan Preventif Printhead dan Stasiun Serbuk</h3></summary>

  <p><strong>Catatan:</strong> Mencegah downtime tak terencana yang menghambat komitmen pengiriman seri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun frekuensi pemeriksaan harian, mingguan, dan bulanan untuk lini HP MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harian: cek nosel, bersihkan kaca lampu IR, kosongkan limbah agen</li>
    <li>Mingguan: periksa filter udara, uji aliran serbuk hopper, bersihkan kamera termal</li>
    <li>Bulanan: ganti printhead sesuai batas siklus tembak dan kalibrasi sensor termal</li>
    <li>Simpan stok cadangan printhead dan agen fusing/detailing agar tidak berhenti produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mean Time Between Failures (MTBF, jam) dan waktu pemulihan MTTR (jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ketersediaan mesin Availability = MTBF / (MTBF + MTTR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: printer MJF mencatat MTBF = 190 jam dan MTTR = 10 jam → Availability = 190 / 200 = 95%. Latihan: hitung Availability bila waktu henti rata-rata naik ke 20 jam. (Kunci: 90,5%). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan servis teknis tingkat pabrik mengacu pada buku manual HP resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang target OEE produksi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan printer tanpa cadangan printhead hingga lini berhenti berminggu-minggu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Post-Processing dan Finishing untuk PolyJet serta MJF</h2></summary>

<p><strong>Catatan:</strong> Merangkum operasi pasca-cetak: pembersihan support, bead blasting, vapor smoothing, pewarnaan, dan pemasangan sisipan ulir.</p>

  <details>
  <summary><h3>A. Pembersihan Support dan UV Post-Cure PolyJet</h3></summary>

  <p><strong>Catatan:</strong> Memastikan residu gel/larutan support bersih tanpa meninggalkan cacat gores atau lengkungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih parameter waterjet atau perendaman basa ringan sesuai ketebalan dinding PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semprotan waterjet cepat untuk komponen tebal kaku (&gt;1,5 mm)</li>
    <li>Perendaman larutan larut air direkomendasikan untuk elastomer tipis dan rongga dalam</li>
    <li>Bilas air bersih lalu keringkan suhu ruang sebelum inspeksi</li>
    <li>Lakukan UV post-cure opsional hanya bila diminta oleh spesifikasi material tertentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi larutan pembersih, waktu rendam t_soak (jam), dan tekanan semprot p_jet (bar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan merendam elastomer terlalu lama melewati batas lembar data agar tidak membengkak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen elastomer silikon-like berdinding 0,5 mm direndam pada bak beragitasi lembut hingga support larut penuh tanpa robek. Latihan: mengapa pembilasan akhir dengan air bersih penting setelah perendaman larutan basa? (Kunci: menetralkan sisa basa agar tidak mengiritasi kulit atau merusak permukaan). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Regulasi pembuangan limbah air kimia mengikuti ketentuan lingkungan lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti jenis support Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Merendam komponen PolyJet berjam-jam melebihi batas hingga menyerap air dan melengkung.</p>

  </details>

  <details>
  <summary><h3>B. Bead Blasting dan Pembersihan Serbuk Sisa MJF</h3></summary>

  <p><strong>Catatan:</strong> Menghasilkan permukaan PA12 matte bersih yang siap pakai atau siap dilapisi warna.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak bead blasting terhadap kebersihan lubang dan pengurangan mikro permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Media blasting (manik kaca halus) mengangkat sisa serbuk terikat ringan di permukaan</li>
    <li>Mengikis sekitar 10–20 µm lapisan puncak kekasaran</li>
    <li>Gunakan tekanan udara terkendali pada fitur klip snap-fit tipis agar tidak patah</li>
    <li>Tiup seluruh rongga dalam hingga tidak ada serbuk lepas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan blasting p_b (bar); pengurangan permukaan delta_s (10–20 µm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ketebalan akhir komponen kritis jika dikombinasikan dengan vapor smoothing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang kecil berdiameter 2 mm dibersihkan secara bergantian dari kedua ujung untuk memastikan serbuk bebas keluar tanpa mengikis sudut tajam. Latihan: berapa kisaran pengikisan permukaan tipikal dari bead blasting MJF? (Kunci: 10–20 µm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem ekstraksi debu ledak NFPA 652 dirujuk pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan komponen sebelum dyeing atau vapor smoothing.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengarahkan nosel blasting terlalu dekat pada dinding 0,6 mm hingga jebol.</p>

  </details>

  <details>
  <summary><h3>C. Vapor Smoothing: Penyegelan Pori dan Kehalusan Mirip Injeksi</h3></summary>

  <p><strong>Catatan:</strong> Mengubah permukaan matte PA12 (Ra ~10 µm) menjadi halus mengilap (Ra ~2 µm) dan kedap air.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai keuntungan fungsional dan dampak dimensi dari proses vapor smoothing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uap pelarut terkendali melelehkan puncak kekasaran permukaan tanpa merusak inti padat</li>
    <li>Menurunkan kekasaran dari ~10 µm Ra menjadi sekitar 2 µm Ra</li>
    <li>Menyegel porositas permukaan sehingga meningkatkan kedap air dan ketahanan noda</li>
    <li>Mengurangi tebal dinding sekitar 0,01–0,03 mm dan membulatkan tepi tajam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekasaran awal Ra_0 (~10 µm) dan akhir Ra_f (~2 µm); pengurangan tebal delta_v (0,01–0,03 mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan jelas apakah toleransi pada gambar teknik berlaku sebelum atau sesudah vapor smoothing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing perangkat medis yang sering diseka disinfektan diberi vapor smoothing agar permukaan tertutup rapat (Ra ≈ 2 µm) dan mudah dibersihkan. Latihan: apa efek vapor smoothing pada sudut tajam eksternal? (Kunci: tepi tajam sedikit membulat). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian sistem pemulihan uap pelarut tertutup mengikuti paten vendor mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memperbaiki kedap air katup dan housing Bab 6 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan vapor smoothing pada komponen press-fit tanpa memperhitungkan pengurangan 0,01–0,03 mm.</p>

  </details>

  <details>
  <summary><h3>D. Pewarnaan Celup (Dyeing), Pengecatan, dan Pelapisan</h3></summary>

  <p><strong>Catatan:</strong> Meningkatkan daya tahan estetika dan ketahanan UV permukaan MJF serta PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih metode pewarnaan terbaik antara dyeing celup MJF dan clear coat anti-UV PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MJF paling umum diwarnai hitam lewat bak celup suhu tinggi (deep dyeing) agar tahan gores</li>
    <li>Pengecatan semprot memberi kebebasan warna merek namun dapat mengelupas jika tergores dalam</li>
    <li>Komponen PolyJet transparan membutuhkan amplas bertahap dan semprotan clear coat agar bening optik</li>
    <li>Clear coat anti-UV memperpanjang umur estetika komponen PolyJet di ruang terang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan lapisan cat t_coat (µm); kedalaman penetrasi warna dye (sekitar puluhan hingga ratusan µm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kesesuaian lubang rakit sebelum dan sesudah pengecatan karena cat menambah tebal 20–50 µm per sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tutup housing MJF dicelup hitam sehingga goresan ringan pemakaian harian tidak menampilkan warna abu-abu dalam yang mencolok. Latihan: mengapa dyeing MJF lebih tahan gores dibanding cat semprot tipis? (Kunci: zat warna meresap ke pori mikro permukaan, bukan sekadar menempel di atas). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar pencampuran pigmen otomotif kelas-A berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi finishing visual Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecat komponen transparan PolyJet tanpa tahap pemolesan dasar yang halus.</p>

  </details>

  <details>
  <summary><h3>E. Pemasangan Heat-Set Brass Insert dan Finishing Lubang Presisi</h3></summary>

  <p><strong>Catatan:</strong> Menciptakan ulir logam tahan bongkar-pasang dan lubang pasak presisi pada PA12 MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan diameter lubang awal dan teknik reaming untuk fitur mekanik presisi MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisipan kuningan panas (heat-set insert) dipasang ke lubang bos PA12 menggunakan solder terkontrol</li>
    <li>Beri dinding bos luar minimal 1,5–2,0 mm di sekeliling insert agar tidak retak</li>
    <li>Untuk toleransi lubang lebih ketat dari ±0,20 mm, cetak lebih kecil lalu bor/reaming akhir</li>
    <li>Pengujian torsi tarik lepas (pull-out) dilakukan pada sampel pilot run</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter lubang bos d_boss (mm) mengikuti tabel produsen insert; torsi kencang maks T_max (N·m).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cetak lubang pilot reaming lebih kecil 0,4–0,8 mm dari diameter akhir lalu ream pada jig sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing elektronik MJF memakai 4 buah insert kuningan M3 agar tutup dapat dibuka-tutup ratusan kali tanpa aus. Latihan: apa tindakan terbaik jika lubang dudukan bearing membutuhkan toleransi ±0,02 mm pada PA12 MJF? (Kunci: sisakan stok lalu lakukan boring/reaming akhir CNC). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Spesifikasi kekuatan ulir baut baja mengikuti standar ISO 898.</p>

  <h4>Keterkaitan</h4>
  <p>Diaplikasikan pada jig, fixture, dan housing Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang heat-set insert terlalu cepat pada suhu berlebih hingga nilon meleleh tidak rata dan insert miring.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Jaminan Mutu, Metrologi, dan Uji Fungsional</h2></summary>

<p><strong>Catatan:</strong> Mengatur inspeksi dimensi, pengujian tarik kupon saksi, uji kebocoran, dan standar dokumentasi mutu untuk PolyJet dan MJF.</p>

  <details>
  <summary><h3>A. Pengukuran Dimensi: Kaliper, CMM, dan Optical Scanner</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan metode metrologi dengan sifat permukaan matte PA12 dan detail halus PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan pembacaan kaliper versus CMM pada lereng tangga Z MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kaliper cenderung bertumpu pada puncak kekasaran permukaan (Ra 10 µm MJF)</li>
    <li>CMM sentuh merata-ratakan permukaan sehingga lebih akurat untuk posisi datum</li>
    <li>Optical 3D scanner memetakan penyimpangan bentuk (warpage) secara global</li>
    <li>Jaga suhu ruang inspeksi pada 20 ± 1 °C</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas ketidakpastian alat ukur U_m &lt;= T / 10 (aturan satu banding sepuluh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan metode ukur resmi di dalam dokumen inspeksi agar vendor dan pembeli mendapat angka konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toleransi umum MJF ±0,30 mm (lebar pita T = 0,60 mm) membutuhkan alat ukur berketidakpastian U_m &lt;= 0,06 mm. Latihan: mengapa hasil ukur kaliper pada dinding miring MJF sering sedikit lebih besar daripada CMM? (Kunci: rahang kaliper menumpang di puncak efek tangga lapisan 80 µm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur kalibrasi internal mesin CMM berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: RapidMade / HP MJF (2025–2026)). Menyambung spesifikasi toleransi Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai kaliper kasar untuk mengaudit permukaan elastomer lunak PolyJet yang mudah tertekan.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi Kemampuan Proses (Cpk) pada Produksi Seri MJF</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan stabilitas lini MJF untuk pesanan berulang menggunakan indeks Cp dan Cpk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung Cp dan Cpk dari sampel batch MJF yang telah dibekukan parameternya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Riset industri menunjukkan MJF mampu mencapai Cpk &gt; 1,33 pada dimensi kritis bila proses dibekukan</li>
    <li>Kumpulkan minimal 25–30 sampel lintas beberapa batch dan posisi ranjang</li>
    <li>Jika Cp tinggi tetapi Cpk rendah, cukup koreksi faktor skala/offset CAD</li>
    <li>Pantau pergeseran saat mengganti lot serbuk atau printhead baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cp = (USL - LSL) / (6 × sigma_s); Cpk = min[(USL - x_bar)/(3 × sigma_s), (x_bar - LSL)/(3 × sigma_s)].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target lulus seri industri: Cpk &gt;= 1,33.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fitur lebar 20,00 ± 0,30 mm memiliki x_bar = 20,02 mm dan sigma_s = 0,06 mm → Cp = 1,67; Cpk = 1,56 (stabil dan siap seri). Latihan: hitung Cp bila sigma_s memburuk menjadi 0,10 mm. (Kunci: 1,00). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Bagan kendali multivariat SPC lanjut dirujuk ke cabang teknik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kualitas batch produksi Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur data mode Balanced dan mode Fast ke dalam satu perhitungan Cpk.</p>

  </details>

  <details>
  <summary><h3>C. Uji Mekanik Kupon Saksi (ASTM D638 / ISO 527)</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi kekuatan tarik, elongasi, dan kekerasan pada tiap lot produksi MJF maupun PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai kelulusan batch berdasarkan pembandingan hasil kupon tarik terhadap ambang batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cetak kupon uji tarik orientasi XY dan Z bersama komponen utama</li>
    <li>Uji sesuai ISO 527-1 / ASTM D638 pada suhu 23 °C dan 50% RH</li>
    <li>Cek kekerasan Shore D (PA12 ≈ 80, Vero ≈ 85–88) atau Shore A untuk elastomer</li>
    <li>Simpan spesimen referensi untuk penelusuran audit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan tarik UTS (MPa), modulus elastis E (MPa), dan elongasi patah A (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan batch bila UTS turun &gt;10–15% di bawah batas spesifikasi acuan material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kupon saksi PA12 MJF mencatat UTS_XY = 47 MPa dan UTS_Z = 44 MPa (sejalan dengan batas katalog ~48 MPa). Latihan: sebutkan standar uji kekerasan Shore dan standar uji tarik untuk PA12 MJF. (Kunci: ASTM D2240 untuk Shore; ISO 527-1 / ASTM D638 untuk tarik). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan mesin uji tarik universal.</p>

  <h4>Keterkaitan</h4>
  <p>Memverifikasi sifat material Bab 3 dan Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghiraukan kelembapan ruang saat menguji kupon nilon sehingga modulus terbaca tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>D. Uji Kedap Air, Tekanan, dan Perlindungan IP (Enclosure)</h3></summary>

  <p><strong>Catatan:</strong> Memvalidasi housing elektronik dan katup fluida terhadap kebocoran air serta debu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun prosedur uji tekanan hidrostatik dan inspeksi segel gasket pada housing cetak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji katup fluida PA12 mengacu pada ISO 9393 (tekanan bertahap &gt;= 30 s lalu tahan)</li>
    <li>Uji kedap housing elektronik memakai standar tingkat perlindungan IP (misal IP65/IP67)</li>
    <li>Periksa kerataan alur O-ring dan kompresi gasket</li>
    <li>Vapor smoothing membantu menutup pori mikro permukaan dinding tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan uji P_test (MPa); laju penurunan tekanan delta_P/t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lulus bila tidak ada rembesan air atau penurunan tekanan melewati ambang toleransi selama penahanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: katup bola PA12 MJF lulus uji PN10 (1 MPa) dengan pengondisian suhu ±2 °C selama &gt;= 1 jam sebelum pengujian. Latihan: komponen pelindung apa yang umum dipadukan pada alur tutup housing MJF agar mencapai IP67? (Kunci: gasket atau O-ring elastomer). (Sumber: ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian sertifikasi laboratorium IP resmi dirujuk ke lembaga uji terakreditasi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung studi kasus housing elektronik Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji semprot tekanan air pada komponen sebelum menyegel sambungan baut.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Periksa Penerimaan Mutu (Incoming QC Checklist)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun prosedur pemeriksaan masuk ketika memesan komponen dari biro jasa maupun produksi internal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan fisik dan dokumen laporan kualitas untuk setiap pengiriman batch.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Visual: bebas retak, lengkung parah, bekas support tajam, atau noda warna</li>
    <li>Dimensi: uji sampel fitur kritis sesuai gambar teknik as-printed atau as-finished</li>
    <li>Dokumen: sertifikat material, nomor lot serbuk/resin, dan laporan kupon saksi</li>
    <li>Pemisahan tegas barang lulus, ditahan (quarantine), dan ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Acceptable Quality Limit (AQL) untuk inspeksi sampel seri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan inspeksi 100% pada batch percontohan (pilot run) sebelum beralih ke sampling AQL seri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari pengiriman 200 braket MJF, ditemukan 3 unit melengkung di luar toleransi ±0,30 mm; lakukan penahanan batch untuk penyortiran penuh. Latihan: sebutkan minimal 3 item wajib pada lembar laporan penerimaan vendor AM. (Kunci: nomor lot bahan, kondisi finishing as-printed/as-finished, dan hasil ukur fitur kritis). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan statistik tabel ANSI/ASQ Z1.4 penuh berada di rumpun pengendalian mutu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk menuju studi kasus terapan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima batch pengiriman hanya berdasarkan jumlah kotak tanpa memeriksa sampel dimensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Keselamatan Kerja, K3, dan Pengelolaan Limbah</h2></summary>

<p><strong>Catatan:</strong> Menguraikan mitigasi bahaya resin UV fotopolimer, debu polimer tersuspensi, pelarut vapor smoothing, dan limbah B3.</p>

  <details>
  <summary><h3>A. Bahaya Resin Fotopolimer PolyJet dan Perlindungan Kulit</h3></summary>

  <p><strong>Catatan:</strong> Mencegah dermatitis kontak dan iritasi mata akibat resin cair yang belum mengeras.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan alat pelindung diri (APD) yang tepat saat menangani kartrid dan komponen basah PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resin cair fotopolimer bersifat iritan/sensitizer kulit kuat</li>
    <li>Wajib pakai sarung tangan nitril (bukan lateks tipis) dan kacamata pelindung</li>
    <li>Gunakan ventilasi lokal saat membersihkan printer atau bak pelarut</li>
    <li>Simpan kartrid jauh dari cahaya matahari dan suhu tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Safety Data Sheet (SDS) sebagai acuan utama batas paparan kimia tiap resin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cuci bersih tangan dengan sabun dan air mengalir segera jika terjadi kontak kulit; hindari memakai pelarut keras pada kulit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: operator selalu memakai sarung tangan nitril ganda saat melepas gel support basah dan menggantinya setiap kali robek. Latihan: mengapa sarung tangan lateks tipis tidak disarankan untuk resin fotopolimer? (Kunci: monomer akrilat mudah menembus lateks dibanding nitril). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Penanganan medis alergi akut mengacu ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dijalankan pada stasiun post-processing Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh kartrid bocor atau model basah dengan tangan telanjang.</p>

  </details>

  <details>
  <summary><h3>B. Bahaya Debu Polimer MJF dan Ventilasi Ruang</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan debu halus nilon PA12 dan risiko ledakan debu organik di ruang unpacking.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan prosedur pembersihan debu aman tanpa memicu suspensi awan debu di udara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Debu PA12 ukuran 50–60 µm berisiko iritasi saluran napas dan dapat terbakar bila tersuspensi padat</li>
    <li>Wajib gunakan penyedot debu industri terhubung pembumian (grounded) dan berfilter HEPA</li>
    <li>Kenakan masker respirator P100/N95 selama unpacking terbuka atau bead blasting</li>
    <li>Jaga lantai bebas tumpukan serbuk dan jauhkan dari sumber panas/percikan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Personal Protective Equipment (PPE) pernapasan serta standar kebersihan debu ruang kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan stasiun pemrosesan tertutup otomatis semaksimal mungkin untuk menekan paparan debu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tumpahan serbuk PA12 dibersihkan memakai vacuum explosion-proof, bukan disapu kering atau ditiup udara tekan ke udara ruang. Latihan: sebutkan ukuran tipikal partikel serbuk PA12 MJF. (Kunci: sekitar 50–60 µm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Rancangan bangunan tahan ledak debu industri berada pada bidang 10 Teknik Sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung desain processing station Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Meniup debu pakaian kerja menggunakan selang udara tekan di tengah ruang produksi.</p>

  </details>

  <details>
  <summary><h3>C. Keselamatan Agen Fusing/Detailing dan Uap Vapor Smoothing</h3></summary>

  <p><strong>Catatan:</strong> Menjaga kualitas udara di sekitar kartrid agen kimia dan mesin penghalus uap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan sirkulasi ventilasi dan sistem penguncian mesin vapor smoothing berfungsi aman.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan sarung tangan nitril dan pelindung mata saat mengganti kartrid agen fusing/detailing</li>
    <li>Mesin vapor smoothing mengoperasikan uap pelarut pada ruang tertutup bertekanan/vakum terkendali</li>
    <li>Jangan pernah membuka pintu ruang vapor sebelum siklus pengeringan dan ventilasi selesai</li>
    <li>Pasang sensor deteksi kebocoran uap sesuai panduan pemasok mesin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Threshold Limit Value (TLV) uap pelarut di area pernapasan operator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi interlock pintu dan laju aliran exhaust lokal sebelum memulai setiap siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang vapor smoothing berada di zona dengan exhaust luar dan pemantauan suhu/tekanan otomatis sebelum pintu dapat dibuka. Latihan: mengapa pintu vapor smoothing tidak boleh dibuka paksa saat siklus belum tuntas? (Kunci: mencegah paparan uap pelarut berbahaya dan risiko kebakaran). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia pelarut tertutup spesifik merek.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi prosedur finishing Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan mesin vapor smoothing di ruang tertutup tanpa saluran pembuangan udara luar.</p>

  </details>

  <details>
  <summary><h3>D. Pengelolaan Limbah Cair, Padat, dan Kartrid Bekas</h3></summary>

  <p><strong>Catatan:</strong> Menangani limbah resin sisa, air cucian support, dan debu PA12 sesuai kaidah lingkungan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilah limbah padat tersolidifikasi versus limbah cair kimia berbahaya sebelum dibuang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Resin cair sisa dan kain lap basah dikategorikan limbah B3; wajib dikumpulkan terpisah</li>
    <li>Padatkan sisa resin kecil di bawah lampu UV sebelum dibuang sebagai plastik biasa bila diizinkan regulasi setempat</li>
    <li>Air bekas perendaman support larut air dinetralkan dan diolah sesuai izin IPAL</li>
    <li>Kembalikan kartrid kosong ke program daur ulang pemasok jika tersedia</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilahan limbah B3 (padat/cair terkontaminasi) dan limbah non-B3 (polimer terpolimerisasi penuh).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan label jelas berisi jenis bahan, tanggal pengisian, dan simbol bahaya pada setiap drum limbah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kain pembersih printhead PolyJet yang basah resin disimpan dalam wadah logam tertutup berlabel limbah B3 dan diambil pengolah resmi. Latihan: mengapa air limbah support tidak boleh langsung dibuang ke saluran air umum tanpa pemeriksaan? (Kunci: mengandung bahan kimia basa/terlarut yang dapat mencemari perairan). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kepatuhan hukum lingkungan nasional mengikuti peraturan setempat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tanggung jawab operasional lini Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang resin cair belum keras langsung ke tempat sampah domestik atau saluran air.</p>

  </details>

  <details>
  <summary><h3>E. Ergonomi Stasiun Kerja dan Checklist K3 Harian</h3></summary>

  <p><strong>Catatan:</strong> Mencegah cedera otot rangka saat memindahkan build unit MJF berat dan membersihkan komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa K3 singkat sebelum shift produksi dimulai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Build unit MJF penuh serbuk sangat berat sehingga wajib dipindahkan memakai roda/troli yang mulus</li>
    <li>Atur tinggi meja depowdering dan blasting agar posisi bahu operator netral</li>
    <li>Pastikan pencahayaan cukup untuk inspeksi warna dan cacat permukaan</li>
    <li>Uji tombol darurat (E-stop), interlock pintu, dan ketersediaan eyewash station</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist K3 pra-shift mencakup APD, ventilasi, interlock, dan kebersihan jalur evakuasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hentikan operasi apabila ditemukan sensor keselamatan atau exhaust yang tidak berfungsi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: troli beroda macet pada build unit MJF segera diperbaiki agar operator tidak mendorong paksa hingga cedera punggung. Latihan: sebutkan 3 item pemeriksaan K3 harian wajib di ruang PolyJet/MJF. (Kunci: ketersediaan APD nitril/respirator, fungsi ventilasi/exhaust, dan status interlock/E-stop). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan ergonomi NIOSH lifting equation lengkap dirujuk ke rumpun K3 dan Ergonomi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok K3 sebelum memasuki studi kasus terapan Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk kartrid resin berat di rak terlalu tinggi tanpa penyangga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terapan: Jig, Fixture, dan Housing Elektronik</h2></summary>

<p><strong>Catatan:</strong> Mendemonstrasikan penerapan nyata PolyJet dan MJF pada alat bantu perakitan pabrik serta cangkang perangkat elektronik.</p>

  <details>
  <summary><h3>A. Desain Jig Pengukuran dan Penandaan Presisi</h3></summary>

  <p><strong>Catatan:</strong> Mengganti jig logam CNC mahal dengan alat bantu cetak ringan yang sesuai bentuk produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai penghematan waktu dan biaya pembuatan jig perakitan menggunakan MJF PA12 dan PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jig MJF PA12/PA12 GB sangat ringan untuk operator dan cepat dibuat (1–3 hari)</li>
    <li>Tambahkan bushing logam tekan pada lubang pemandu bor agar tidak aus</li>
    <li>PolyJet multi-material cocok untuk jig yang butuh bantalan lunak anti-gores di titik kontak</li>
    <li>Cetak nomor revisi produk dan instruksi panah langsung pada badan jig</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan bobot jig Delta_W (%); penghematan waktu buat Delta_T (%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kombinasikan bodi kaku MJF dengan bantalan lunak PolyJet/TPU atau insert logam hanya pada titik aus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jig perakitan panel bodi kendaraan beralih dari aluminium CNC (USD 950, 2 minggu) menjadi MJF PA12 GB berbushing baja (USD 210, 3 hari). Latihan: mengapa lubang pemandu mata bor pada jig PA12 wajib diberi bushing baja? (Kunci: mencegah gesekan mata bor melelehkan atau memperbesar lubang nilon). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain klem hidrolik beban berat tetap menggunakan baja struktural.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan insert logam dari Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak seluruh jig berat menjadi blok padat tanpa shelling sehingga boros biaya.</p>

  </details>

  <details>
  <summary><h3>B. Fixture Penjepit Lembut (Soft-Jaw) Multi-Material</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan elastomer PolyJet untuk menjepit komponen halus berlapis cat tanpa meninggalkan bekas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih tingkat kekerasan Shore A yang tepat untuk rahang penjepit lembut komponen optik/elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rahang penjepit logam sering menggores permukaan aluminium anodisasi atau kaca</li>
    <li>PolyJet mencetak dudukan kaku berpadu lapisan elastomer Shore A 50–70 dalam satu kesatuan</li>
    <li>Bentuk kontur 3D mengikuti lekuk komponen sehingga tekanan jepit merata</li>
    <li>Uji umur pakai bila terpapar cairan pendingin (coolant) CNC</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekerasan permukaan kontak (Shore A) dan gaya jepit total F_clamp (N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan fitur pengunci mekanik (interlock) antara lapisan elastomer dan basis kaku agar tidak geser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fixture perakitan lensa kamera memakai bantalan Shore A 60 berpola rusuk guna meredam getaran dan mencegah baret. Latihan: rentang Shore A berapa yang ideal untuk soft-jaw pelindung komponen anodisasi? (Kunci: Shore A 50–70). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemodelan gesekan elastomer non-linier berada di luar lingkup bab.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan ikatan multi-material Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai elastomer sangat lunak Shore A 30 pada gaya jepit tinggi hingga terdeformasi dan komponen meleset.</p>

  </details>

  <details>
  <summary><h3>C. Housing Elektronik Seri dengan Boss Sekrup dan Snap-Fit</h3></summary>

  <p><strong>Catatan:</strong> Merancang casing pelindung PCB siap produksi seri 100–5.000 unit menggunakan MJF PA12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan aturan dinding, ventilasi, boss insert M3, dan snap-fit dalam satu desain housing utuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebal dinding seragam 2,0–2,5 mm dengan sudut fillet dalam mencegah konsentrasi tegangan</li>
    <li>Pasang boss dengan heat-set brass insert M3 untuk ketahanan bongkar-pasang</li>
    <li>Beri celah 0,3–0,4 mm pada sambungan bibir tutup-bawah (lip and groove)</li>
    <li>Tambahkan saluran ventilasi &gt;= 1,5 mm atau alur O-ring bila butuh kedap air</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah bibir penutup c_lip (mm); tebal dinding t_w (mm); diameter boss d_boss (mm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa toleransi as-printed ±0,30 mm pada sisi &lt;152 mm tetap menjamin posisi lubang PCB akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing pengontrol IoT (110 × 70 × 35 mm) dicetak 500 unit dalam MJF PA12 dengan offset lubang konektor +0,25 mm dan 4 insert kuningan M3. Latihan: mengapa alur gasket O-ring harus dirancang bersama vapor smoothing pada housing kedap air? (Kunci: vapor smoothing menyegel pori permukaan agar air tidak merembes melewati dinding). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances).</p>

  <h4>Batas Cakupan</h4>
  <p>Jalur sirkuit tercetak dan perlindungan EMC elektronika mengacu ke bidang 04 Kelistrikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan offset CAD Bab 7 dan snap-fit Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak ulir sekrup PCB langsung pada nilon tanpa sisipan logam atau boss tebal.</p>

  </details>

  <details>
  <summary><h3>D. Housing Hibrida Multi-Warna dan Jendela Transparan</h3></summary>

  <p><strong>Catatan:</strong> Membangun unit demo investor atau uji klinis dengan memadukan kejelasan visual PolyJet dan kekuatan MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membagi komponen casing demo menjadi bagian fungsional MJF dan bagian indikator/tampilan PolyJet.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rangka belakang dan dudukan baterai memakai MJF PA12 tahan jatuh</li>
    <li>Panel depan transparan VeroClear dan tombol karet berwarna memakai PolyJet</li>
    <li>Tautkan antarmuka rakitan memakai toleransi gabungan RSS</li>
    <li>Gunakan pelapisan clear coat agar panel depan jernih seperti akrilik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi tumpuk sambungan hibrida T_tot = sqrt(T_MJF^2 + T_PJ^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jarak bebas tombol karet ke lubang casing minimal &gt;= 0,4 mm agar tidak seret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: alat ukur portabel demo memakai 12 unit rangka MJF plus panel depan jendela LED PolyJet berlogo teks tertanam. Latihan: sebutkan alasan utama menggabungkan kedua proses alih-alih mencetak seluruh housing di PolyJet. (Kunci: menekan biaya dan menambah ketahanan jatuh pada bagian rangka struktural). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a); RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Perakitan optik presisi lensa kaca mengacu pada teknik optik.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam kasus hibrida Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resin transparan tipis PolyJet untuk rangka utama pemikul baterai berat.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Lapangan dan Transisi ke Cetak Injeksi</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan produksi jembatan (bridge manufacturing) MJF untuk mengumpulkan umpan balik sebelum investasi cetakan baja.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung risiko finansial yang dihindari dengan memvalidasi 300 unit seri MJF sebelum bikin mold injeksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kirim 100–500 unit MJF ke pengguna nyata untuk menemukan cacat ergonomi/rakit</li>
    <li>Revisi desain CAD tanpa biaya ubah cetakan baja (zero tooling rework)</li>
    <li>Siapkan sudut tarik (draft angle) saat desain mulai dikunci untuk injeksi massal</li>
    <li>Transisi mulus ke injeksi ketika volume tahunan menembus titik impas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya revisi cetakan injeksi C_rework (USD) versus biaya revisi file CAD (≈ USD 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai mitigasi risiko = probabilitas revisi desain × C_rework.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 250 unit pilot MJF di lapangan, ditemukan posisi klip baterai terlalu sempit; diperbaiki dalam 1 hari tanpa membuang USD 12.000 biaya rombak cetakan baja. Latihan: berapa banyak unit MJF biasanya cukup untuk menjembatani validasi sebelum cetak injeksi? (Kunci: 50–500 unit tergantung pasar). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain sistem runner/gate cetakan injeksi berada pada rumpun desain mold.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan studi kasus ke titik impas TCO Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memesan cetakan baja injeksi mahal sebelum menguji fungsi rakitan dengan unit MJF/PolyJet.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Konsolidasi Komponen dan Inovasi Desain Seri</h2></summary>

<p><strong>Catatan:</strong> Mengevaluasi strategi desain ulang untuk mengurangi jumlah suku cadang, bobot, dan waktu perakitan pada produksi seri.</p>

  <details>
  <summary><h3>A. Prinsip Identifikasi Kandidat Konsolidasi</h3></summary>

  <p><strong>Catatan:</strong> Memilah rakitan mana yang menguntungkan bila disatukan dan mana yang tetap harus modular.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan tiga pertanyaan saring klasik untuk menentukan kandidat penggabungan komponen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Apakah dua bagian bergerak relatif satu sama lain selama operasi normal?</li>
    <li>Apakah keduanya wajib memakai material yang berbeda secara fungsional?</li>
    <li>Apakah salah satu bagian harus dibuka rutin untuk perawatan atau daur ulang?</li>
    <li>Jika ketiga jawaban TIDAK, rakitan menjadi kandidat kuat konsolidasi MJF</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan saring tiga pertanyaan Boothroyd-Dewhurst yang disesuaikan untuk AM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan konsolidasi pada rakitan berisi banyak sekrup kecil, selang, dan braket kaku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rumah kipas pendingin terdiri dari 4 dinding pengarah udara yang direkatkan dengan 8 baut; ketiga jawaban TIDAK sehingga disatukan menjadi 1 bagian MJF PA12. Latihan: bila dua bagian harus bergerak relatif satu sama lain, apakah tetap bisa disatukan permanen? (Kunci: tidak, kecuali didesain sebagai engsel print-in-place bercelah &gt;= 0,3 mm). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain produk modular besar skala kendaraan di luar lingkup bab.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep konsolidasi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan filter udara sekali pakai bersama bodi utama sehingga seluruh unit harus dibuang saat filter kotor.</p>

  </details>

  <details>
  <summary><h3>B. Pengurangan Bobot dengan Kisi Internal (Lattice &amp; Shelling)</h3></summary>

  <p><strong>Catatan:</strong> Memangkas massa komponen seri tanpa mengurangi kekakuan struktural utama.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penghematan massa dan volume bahan dari teknik shelling pada dinding tebal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume bahan sebanding langsung dengan harga komponen pada PolyJet dan MJF</li>
    <li>Shelling bagian tebal ke 2–3 mm menekan biaya sekaligus mencegah warpage termal</li>
    <li>Pastikan ada lubang pembuang serbuk pada struktur kisi internal MJF</li>
    <li>Jangan gunakan kisi super rapat yang memerangkap support atau serbuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi pengurangan volume R_V = (V_padat - V_shell) / V_padat × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Estimasi penghematan bahan per unit ≈ (V_padat - V_shell) × c_vol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok fixture padat bervolume 400 cm^3 di-shell menjadi 160 cm^3 → R_V = 60% penghematan bahan dan bobot. Latihan: jika biaya bahan MJF efektif USD 0,12/cm^3, berapa penghematan per unit? (Kunci: USD 28,80/unit). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi struktur kisi FEA topologi lengkap merujuk pada rumpun simulasi rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Berpengaruh langsung pada biaya unit Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak struktur berongga tertutup rapat sehingga serbuk terperangkap dan bobot justru tidak berkurang.</p>

  </details>

  <details>
  <summary><h3>C. Desain Saluran Fluida Internal Tanpa Sambungan Pipa</h3></summary>

  <p><strong>Catatan:</strong> Menggantikan manifold blok bor dan sumbat las dengan saluran lengkung mulus dalam MJF PA12.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan diameter saluran melengkung untuk pembersihan serbuk dan tekanan aliran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saluran melengkung mulus mengurangi rugi tekan (pressure drop) dibanding siku bor 90°</li>
    <li>Menghilangkan sumbat ulir dan potensi kebocoran sambungan</li>
    <li>Gunakan diameter minimum &gt;= 1,5 mm (lurus pendek) atau &gt;= 3–4 mm (melengkung panjang)</li>
    <li>Tambahkan uji kedap tekan untuk validasi saluran tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter saluran d_ch (mm) dan rasio kelengkungan terhadap diameter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri lubang akses lurus atau tikungan landai agar media bead blasting menjangkau seluruh jalur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengarah aliran udara dan pendingin elektronik diringkas dari 6 pipa sambung menjadi satu manifold MJF tunggal tanpa kebocoran. Latihan: mengapa saluran lengkung lebih disukai daripada siku 90° tajam? (Kunci: menurunkan kehilangan tekanan aliran dan mempermudah pengeluaran serbuk). (Sumber: ResearchGate (2026), Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan CFD penuh aliran turbulen berada di rumpun mekanika fluida komputasional.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung uji watertightness Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat saluran internal diameter 1 mm sepanjang 80 mm lalu buntu tersumbat serbuk.</p>

  </details>

  <details>
  <summary><h3>D. Desain Anti-Salah-Pasang (Poka-Yoke) pada Komponen Seri</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan kebebasan geometri AM untuk menanamkan fitur pemandu asimetris tanpa biaya cetakan tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menambahkan fitur poka-yoke fisik untuk menekan kesalahan perakitan operator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pin atau alur asimetris mencegah tutup dipasang terbalik</li>
    <li>Label teks timbul/tenggelam membantu identifikasi nomor seri dan polaritas</li>
    <li>Warna pembeda cepat pada prototipe PolyJet memperjelas urutan perakitan</li>
    <li>Nol biaya tambahan perkakas pada cetak 3D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran huruf emboss minimum yang terbaca jelas (tinggi &gt;= 4–5 mm untuk MJF).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan fitur asimetris memiliki offset &gt;= 1,5–2,0 mm agar mustahil dipaksa masuk terbalik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: konektor tutup sensor diberi satu rusuk pengunci lebih lebar 2 mm sehingga operator tidak mungkin memasangnya terbalik saat perakitan cepat. Latihan: berapa keunggulan utama penambahan fitur poka-yoke pada produksi MJF dibanding cetak injeksi? (Kunci: tidak memerlukan revisi atau pembuatan ulang cetakan baja). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Metodologi Lean Manufacturing pabrik penuh berada di cabang teknik industri.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan efisiensi perakitan akhir studi kasus Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat tanda emboss terlalu dangkal (0,1 mm) sehingga hilang tertutup kekasaran permukaan/blasting.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi Risiko Kegagalan Rakitan Terkonsolidasi</h3></summary>

  <p><strong>Catatan:</strong> Menyeimbangkan keuntungan penyatuan komponen terhadap biaya penggantian saat terjadi kerusakan lapangan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah sebuah komponen aus cepat sebaiknya tetap terpisah dari rangka utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsolidasi berlebihan menaikkan biaya servis jika satu bagian kecil patah</li>
    <li>Pisahkan fitur aus tinggi (gigi, seal, konektor gesek) sebagai modul murah terpisah</li>
    <li>Hitung ekspektasi biaya perawatan tahunan sebelum mengunci desain tunggal</li>
    <li>Gunakan kombinasi bodi konsolidasi plus insert logam tahan aus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perawatan ekspektasi E_serv = P_fail × C_replace.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika E_serv komponen tunggal &gt;&gt; E_serv desain modular, pertahankan antarmuka baut sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gagang alat genggam disatukan dalam satu bodi MJF, tetapi engsel pengait yang sering aus dibuat modular terpisah seharga USD 3 agar tidak perlu mengganti bodi USD 25. Latihan: kapan konsolidasi justru merugikan secara biaya siklus hidup? (Kunci: saat fitur kecil yang sering rusak menyatu permanen dengan komponen utama yang mahal). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keandalan Weibull lanjut berada di rumpun teknik keandalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian konsolidasi menuju perbandingan lintas proses Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatukan klip baterai rapuh secara permanen pada casing sensor bernilai tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan Strategis: PolyJet vs MJF vs SLS vs Binder Jetting vs PBF</h2></summary>

<p><strong>Catatan:</strong> Menyajikan peta keputusan komprehensif lintas proses polimer dan logam yang menghubungkan Buku 14, 15, dan 16.</p>

  <details>
  <summary><h3>A. Matriks Perbandingan Teknis Polimer dan Logam</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan akurasi, kekasaran, kekuatan, multi-material, dan volume ideal dalam satu peta terpadu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan posisi unik tiap teknologi untuk mencegah salah pilih proses di awal proyek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PolyJet: multi-material/warna penuh, akurasi ±0,1–0,2 mm, permukaan sangat halus, volume kecil</li>
    <li>MJF: PA12/PA11/TPU fungsional bebas support, ±0,3 mm/±0,2%, volume seri 50–10.000</li>
    <li>SLS: PA12 bebas support serupa MJF namun kecepatan batch umumnya lebih lambat</li>
    <li>PBF Logam (Buku 14) &amp; BJT/DED (Buku 15): khusus aplikasi logam struktural</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Peta perbandingan lima sumbu: Material, Resolusi, Sifat Mekanik, Kecepatan Seri, dan Biaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring dulu berdasarkan jenis material (polimer vs logam), baru evaluasi volume dan multi-material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pesanan 1.000 klip nilon PA12 tahan jatuh jatuh ke MJF; pesanan 2 unit tombol transparan-karet jatuh ke PolyJet; pesanan 50 braket titanium dirgantara kembali ke Buku 14 (PBF). Latihan: teknologi mana yang menjadi pasangan terdekat MJF untuk produksi PA12 bebas support? (Kunci: SLS). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum lintas buku tanpa mengulang rumus fisika Buku 14–15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan benang merah Buku 14, 15, dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih PBF logam atau PolyJet untuk ratusan braket polimer nilon biasa.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Biaya per Bagian: MJF vs SLS vs Binder Jetting</h3></summary>

  <p><strong>Catatan:</strong> Memahami pendorong biaya utama pada tiga teknologi produksi seri berbasis ranjang serbuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan struktur biaya antara ranjang polimer (MJF/SLS) dan ranjang sinter (BJT).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MJF umumnya lebih murah per bagian dari SLS di volume sedang karena kecepatan cetak lampu IR</li>
    <li>Binder Jetting logam unggul volume tinggi lewat batch sintering, tetapi butuh tahap tungku mahal</li>
    <li>PolyJet paling mahal per volume karena harga kartrid resin tinggi dan limbah support/purge</li>
    <li>Packing density 3D adalah kunci menekan biaya di seluruh teknologi ranjang serbuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya per unit efektif C_unit sebagai fungsi volume N dan kepadatan ranjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan biaya total komponen siap pakai (termasuk post-processing dan finishing).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada komponen nilon kecil 500 unit, MJF PA12 sering 15–30% lebih hemat dibanding SLS karena waktu siklus IR lebih singkat. Latihan: faktor tata letak apa yang paling kuat menurunkan biaya unit pada ketiga proses ranjang serbuk? (Kunci: packing density / efisiensi pengisian kotak bangun). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Angka pasti harga jasa berubah mengikuti pasar energi dan lokasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan langsung ke perhitungan biaya detail Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan harga bahan mentah per kg tanpa memasukkan biaya pendinginan, tungku, dan finishing.</p>

  </details>

  <details>
  <summary><h3>C. Kapan Memilih Cetak Injeksi vs MJF (Titik Impas Produksi)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung volume produksi di mana cetakan baja/aluminium mulai lebih murah dibanding MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung volume impas N_BE antara MJF PA12 dan cetak injeksi plastik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>MJF memiliki biaya perkakas nol (NRE rendah) tetapi biaya variabel per unit lebih tinggi</li>
    <li>Cetak injeksi memiliki biaya cetakan awal besar (USD 10.000–50.000+) namun biaya per unit sangat murah</li>
    <li>Titik impas lazim berada di kisaran 1.000–10.000 unit tergantung ukuran dan kerumitan geometri</li>
    <li>Pertimbangkan juga biaya penyimpanan gudang stok minimum (MOQ)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_BE = C_mold / (c_var,MJF - c_var,IM).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika N_tahunan &lt; N_BE atau desain masih mungkin berubah, tetap gunakan MJF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing MJF USD 12/unit vs injeksi USD 2,50/unit dengan biaya cetakan C_mold = USD 28.500 → N_BE = 28.500 / (12 - 2,50) = 3.000 unit. Latihan: hitung N_BE bila memakai cetakan aluminium murah seharga USD 14.250. (Kunci: 1.500 unit). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya bunga modal atas investasi cetakan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis bridge manufacturing Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih cetak injeksi hanya demi harga per unit rendah padahal kebutuhan total hanya 400 unit.</p>

  </details>

  <details>
  <summary><h3>D. Kapan Memilih Pengecoran Vakum (Vacuum Casting) vs PolyJet</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan pembuatan 10–50 unit prototipe elastomer/kaku menggunakan cetakan silikon vs cetak langsung PolyJet.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik peralihan biaya antara cetak langsung PolyJet dan vacuum casting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PolyJet ideal untuk 1–5 unit multi-warna/multi-material sangat kompleks</li>
    <li>Vacuum casting lebih ekonomis untuk 10–50 unit satu warna berbahan poliuretan/silikon cor</li>
    <li>Vacuum casting memakai 1 master model (sering dicetak di PolyJet/SLA) lalu digandakan ke cetakan silikon</li>
    <li>Sifat mekanik poliuretan cor lebih mendekati plastik injeksi dibanding resin UV standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya tetap master+silikon C_master; biaya tuang per unit c_cast.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik impas N_vc = C_master / (c_PJ - c_cast).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya cetak langsung PolyJet c_PJ = USD 90/unit; master+silikon C_master = USD 600 dan c_cast = USD 30/unit → N_vc = 600 / (90 - 30) = 10 unit. Latihan: pada pesanan 25 unit warna tunggal, rute mana yang lebih murah? (Kunci: vacuum casting). (Sumber: PROTIQ (2026), PolyJet / MultiJet Modeling Process &amp; Silicone-Like Material Guide; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Umur cetakan silikon umumnya terbatas 20–30 tuangan per mold.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alternatif objektif selain PolyJet untuk batch kecil.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak 40 unit identik warna tunggal langsung di PolyJet tanpa mempertimbangkan vacuum casting.</p>

  </details>

  <details>
  <summary><h3>E. Pohon Keputusan Terpadu Pemilihan Teknologi Manufaktur</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan visual berbasis aturan logika untuk memilih teknologi dari kebutuhan produk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengikuti alur keputusan berjenjang dari pilihan bahan hingga verifikasi volume dan multi-material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang 1: Logam → alihkan ke Buku 14 (PBF) atau Buku 15 (DED/BJT)</li>
    <li>Cabang 2: Polimer butuh multi-warna/gradasi Shore dalam 1 cetak → PolyJet</li>
    <li>Cabang 3: Polimer fungsional seri 50–10.000 unit → MJF PA12/PA11/TPU</li>
    <li>Cabang 4: Polimer volume &gt;N_BE desain beku → cetak injeksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pohon keputusan biner dengan saringan kendala mutlak di tiap simpul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sensitivitas kembali keputusan bila volume pesanan atau target suhu kerja berubah &gt;30%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebutuhan 800 unit braket polimer hitam tahan oli suhu 60 °C → Cabang Polimer → bukan multi-material → volume 800 (&lt;N_BE) → Pemenang: MJF PA12. Latihan: tentukan rute untuk 2 unit prototipe tombol lunak di atas lensa bening. (Kunci: PolyJet). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menjadi rangkuman pemilihan proses lintas Buku 14–16.</p>

  <h4>Keterkaitan</h4>
  <p>(Sumber: ISO/ASTM 52900:2021). Mengantar masuk ke perhitungan biaya ekonomi detail Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menebak teknologi favorit tanpa melalui saringan material, suhu, dan volume.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Struktur Biaya dan Ekonomi Produksi PolyJet serta MJF</h2></summary>

<p><strong>Catatan:</strong> Membangun rumus biaya per unit transparan termasuk resin limbah purge, refresh serbuk, depresiasi, dan post-processing.</p>

  <details>
  <summary><h3>A. Tarif Jam Mesin dan Biaya Depresiasi Lini</h3></summary>

  <p><strong>Catatan:</strong> Menghitung tarif jam operasi printer PolyJet maupun lini lengkap HP MJF beserta processing station.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung hourly machine rate R_m dari CAPEX, perawatan tahunan, utilisasi, dan energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CAPEX MJF wajib mencakup printer, processing station, dan minimal 2 build unit</li>
    <li>CAPEX PolyJet mencakup printer dan unit pembersih support</li>
    <li>Kontrak perawatan tahunan dan penggantian printhead adalah komponen besar</li>
    <li>Utilisasi shift sangat menentukan beban tetap per jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_m = (C_cap / N_yr + C_maint) / H_yr + c_el (USD/jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan R_m pada utilisasi rendah (1.500 jam/tahun) versus tinggi (4.000 jam/tahun).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lini MJF dengan C_cap = USD 280.000, N_yr = 5, C_maint = USD 24.000, H_yr = 4.000 jam, c_el = USD 4 memberi R_m = (56.000 + 24.000)/4.000 + 4 = USD 24/jam. Latihan: hitung R_m jika H_yr turun ke 2.000 jam/tahun. (Kunci: USD 44/jam). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan skema pajak, bunga, dan asuransi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi basis tarif jam pada subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung tarif jam MJF hanya dari harga bodi printer tanpa processing station dan build unit.</p>

  </details>

  <details>
  <summary><h3>B. Model Biaya per Unit PolyJet (Model, Support, dan Purge)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung dampak nyata volume support dan limbah purge pergantian resin terhadap harga akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total biaya cetak satu komponen PolyJet beserta alokasi support dan purge.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya bahan PolyJet terdiri dari model resin + support resin + purge pergantian kepala</li>
    <li>Volume support dapat mencapai 30–100% dari volume model tergantung orientasi</li>
    <li>Menggabungkan banyak bagian dalam satu tray membagi rata biaya purge dan jam cetak</li>
    <li>Sertakan waktu tenaga kerja pembersihan support dan polishing opsional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_PJ = V_m × c_m + V_sup × c_sup + (C_purge + t_build × R_m) / N_b + c_post.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan V_sup dan t_build dengan meletakkan model datar (meminimalkan Z_max).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen V_m = 60 cm^3 (USD 0,40/cm^3), V_sup = 30 cm^3 (USD 0,20/cm^3), C_purge = 30, t_build = 4 jam × USD 25, N_b = 5 unit, c_post = USD 8 → C_PJ = 24 + 6 + (30+100)/5 + 8 = USD 64/unit. Latihan: jika N_b = 1 unit sendirian di tray, hitung C_PJ. (Kunci: USD 168/unit). (Sumber: Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Tarif resin aktual berbeda tergantung perjanjian volume vendor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara matematis mengapa batching PolyJet sangat hemat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung biaya PolyJet hanya dari volume model CAD tanpa support dan purge.</p>

  </details>

  <details>
  <summary><h3>C. Model Biaya per Unit HP MJF (Refresh Serbuk &amp; Packing Density)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sensitivitas harga komponen MJF terhadap kepadatan ranjang dan rasio penyegaran serbuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya per unit lolos inspeksi dari satu siklus build unit MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya serbuk efektif dipengaruhi rasio refresh 20% segar</li>
    <li>Biaya agen fusing/detailing sebanding dengan luas penampang yang dicetak</li>
    <li>Biaya jam printer, unpacking, dan blasting dibagi rata oleh jumlah komponen N_b</li>
    <li>Tambahkan opsi biaya vapor smoothing atau dyeing bila diminta</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_MJF = [((m_fresh × c_pow) + C_agent + t_build × R_m + C_unpack) / N_b + c_finish] / Y_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Optimalkan N_b mendekati packing density 10–12% tanpa melanggar jarak thermal balancing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu ranjang N_b = 100 unit menghabiskan m_fresh = 4 kg (USD 60/kg = 240), C_agent = 60, t_build × R_m = 280, C_unpack = 120, c_finish = USD 2, Y_p = 0,96 → C_MJF = [(700)/100 + 2] / 0,96 = USD 9,38/unit. Latihan: hitung C_MJF jika ranjang hanya terisi N_b = 40 unit. (Kunci: USD 20,31/unit). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Biaya logistik pengiriman ke pelanggan di luar cakupan rumus.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran kunci utilisasi build box dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengutip biaya per unit seri penuh untuk pesanan kecil 5 unit pada ranjang kosong.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas: Packing Density vs Harga Bahan</h3></summary>

  <p><strong>Catatan:</strong> Memfokuskan efisiensi rekayasa pada tuas penurunan biaya paling kuat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan dampak perubahan packing density terhadap perubahan harga serbuk PA12.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada MJF, lonjakan packing density dari 4% ke 10% dapat memangkas biaya unit hampir separuh</li>
    <li>Pada PolyJet, reduksi tinggi Z dan pemangkasan support adalah tuas terbesar</li>
    <li>Uji elastisitas biaya satu-variabel-pada-satu-waktu (OAT)</li>
    <li>Jadikan hasil analisis sebagai target KPI tim nesting</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase perubahan biaya unit dibagi persentase perubahan faktor masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prioritaskan peningkatan nesting/yield sebelum melakukan negosiasi harga bahan kecil-kecilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: berdasarkan Bab 17.C, pengisian turun 60% (100→40 unit) melonjakkan biaya unit dari USD 9,38 ke USD 20,31 (+116%). Latihan: sebutkan dua tuas biaya terbesar pada PolyJet. (Kunci: tinggi Z_max tray dan volume support/purge). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi ekonomi Monte Carlo berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar KPI Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Sibuk mencari diskon resin 3% namun membiarkan packing density ranjang MJF tetap di bawah 4%.</p>

  </details>

  <details>
  <summary><h3>E. Anggaran NRE, Desain Ulang, dan ROI Investasi</h3></summary>

  <p><strong>Catatan:</strong> Menyusun kasus bisnis adopsi mesin internal dengan menghitung periode balik modal (payback period).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung payback period investasi lini MJF berdasarkan penghematan terhadap biro jasa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung total penghematan tahunan (selisih harga vendor vs biaya variabel internal) dikurangi biaya tetap</li>
    <li>Sertakan biaya pelatihan tim, ventilasi ruang, dan instalasi listrik</li>
    <li>Perhitungkan manfaat tambahan: percepatan waktu ke pasar dan perlindungan IP</li>
    <li>Target payback industri manufaktur aditif lazim 2–3,5 tahun</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Payback Period PB = CAPEX_total / Arus_Kas_Bersih_Tahunan (tahun).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Investasi layak dipertimbangkan jika PB &lt;= 3 tahun pada proyeksi permintaan konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: total CAPEX USD 300.000 dengan arus kas penghematan bersih tahunan USD 120.000 memberi PB = 2,5 tahun. Latihan: hitung PB jika arus kas bersih turun menjadi USD 80.000/tahun. (Kunci: 3,75 tahun). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan NPV dan IRR multi-tahun mengikuti mata kuliah ekonomi teknik.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kajian ekonomi sebelum peta jalan adopsi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung ROI hanya dari biaya bahan tanpa memasukkan depresiasi, perawatan, dan gaji operator.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Jalan Adopsi dan Daftar Uji Kesiapan Akhir</h2></summary>

<p><strong>Catatan:</strong> Menyusun panduan transisi bertahap dari biro jasa ke fasilitas internal, KPI seri, PFMEA, dan Go-Live Checklist Buku 16.</p>

  <details>
  <summary><h3>A. Tahapan Adopsi: Dari Biro Jasa ke Lini Internal</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi risiko belanja modal dengan membuktikan kebutuhan produk lewat vendor terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ambang utilisasi mesin yang membenarkan pembelian printer PolyJet atau MJF sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase 1: uji desain dan pasar memakai biro jasa tepercaya</li>
    <li>Fase 2: latih tim desain DfAM dan bangun perpustakaan offset CAD tervalidasi</li>
    <li>Fase 3: beli mesin internal ketika utilisasi proyeksi &gt;50–60% dan beban kerja stabil</li>
    <li>Fase 4: skalakan dengan menambah build unit atau stasiun finishing otomatis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio utilisasi proyeksi U = jam kerja dibutuhkan / kapasitas jam tahunan mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda pembelian aset bila U &lt; 0,40 kecuali perlindungan IP atau waktu kirim &lt;24 jam bersifat mutlak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah perusahaan memesan 40 build MJF/tahun (~480 jam cetak dari 4.000 jam kapasitas → U = 12%); keputusan tepat adalah tetap memakai biro jasa. Latihan: berapa minimum build/tahun bila ingin menembus utilisasi 50% pada rata-rata 12 jam/build dan 4.000 jam/tahun? (Kunci: 167 build/tahun). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas opsi sewa operasi (operating lease).</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan model biaya Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli lini MJF sendiri padahal permintaan tahunan baru cukup untuk mengisi 10% kapasitas.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Risiko Produksi (PFMEA) PolyJet dan MJF</h3></summary>

  <p><strong>Catatan:</strong> Memetakan kegagalan khas proses polimer cetak dan tindakan pencegahannya sebelum produksi massal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung RPN dan merancang mitigasi untuk cacat utama PolyJet dan MJF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan khas MJF: lubang sempit oval/mampat, warpage panel datar, kulit jeruk akibat serbuk tua</li>
    <li>Kegagalan khas PolyJet: dinding tipis patah oleh waterjet, delaminasi elastomer, nozzle tersumbat</li>
    <li>Nilai S, O, D skala 1–10; prioritaskan RPN &gt;= 120 atau S &gt;= 9</li>
    <li>Perbarui PFMEA setelah setiap temuan pilot run</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risk Priority Number: RPN = S × O × D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Fokuskan mitigasi pada penurunan Occurrence lewat perbaikan desain/parameter dan Detection lewat pemeriksaan dini.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kegagalan 'lubang baut MJF menyempit' (S=6, O=5, D=4 → RPN 120) diturunkan dengan offset CAD +0,25 mm dan go/no-go gauge (O=2, D=2 → RPN 24). Latihan: hitung RPN untuk 'delaminasi elastomer PolyJet' dengan S=7, O=4, D=4. (Kunci: 112). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar format AIAG-VDA AP lanjutan dirujuk ke panduan otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kontrol kualitas Bab 12 dan K3 Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan skor risiko tinggi tanpa pemilik tindakan atau tanggal target penyelesaian.</p>

  </details>

  <details>
  <summary><h3>C. KPI Operasional Produksi Seri</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan indikator terukur untuk memantau kesehatan harian lini PolyJet dan MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung First-Pass Yield (FPY) dan memantau tren kepadatan kemas ranjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FPY pasca-finishing dan inspeksi dimensi (target &gt;= 95%)</li>
    <li>Packing density rata-rata MJF (target 8–12%)</li>
    <li>Persentase limbah support dan purge PolyJet</li>
    <li>Ketepatan waktu pengiriman (On-Time Delivery / OTD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FPY = (unit lulus inspeksi pertama / total unit dicetak) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan evaluasi akar masalah mingguan apabila FPY turun di bawah 92%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 200 housing MJF satu minggu, 192 lolos inspeksi pertama tanpa perbaikan → FPY = 96%. Latihan: jika 16 unit gagal karena lubang terlalu sempit, berapa FPY baru? (Kunci: 92%). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain dashboard BI perangkat lunak tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran umpan balik ekonomi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengejar jumlah build penuh per minggu tanpa memantau tingkat cacat FPY.</p>

  </details>

  <details>
  <summary><h3>D. Pelatihan Kompetensi Tim Desain, Operator, dan QA</h3></summary>

  <p><strong>Catatan:</strong> Membangun keahlian internal agar kesalahan CAD dasar tidak berulang di lantai produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun materi inti pelatihan per peran dalam tim manufaktur aditif polimer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Desainer: aturan offset lubang MJF, shell 2–3 mm, snap-fit, dan ekspor 3MF multi-material</li>
    <li>Operator: manajemen rasio 80/20 serbuk, pembersihan lampu IR, pembersihan support aman, K3 nitril/respirator</li>
    <li>Inspektor QA: beda ukur CMM vs kaliper pada MJF, uji shore/tarik, dan uji IP</li>
    <li>Sertifikasi internal wajib sebelum akses penuh mesin produksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kesiapan personel R_cert = (personel lulus / total personel) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan R_cert = 100% dan minimal satu personel cadangan terlatih di tiap shift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 shift membutuhkan 2 operator dan 1 inspektor; bila seluruhnya lulus uji K3 dan SOP, R_cert = 100% dan lini siap jalan. Latihan: sebutkan dua topik wajib untuk pelatihan desainer MJF pemula. (Kunci: offset kompensasi lubang CAD dan aturan shelling/rusuk pengaku). (Sumber: RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Kurikulum akademik formal mengacu pada institusi pendidikan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kepatuhan K3 Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan operator baru mengoperasikan bak pelarut atau vapor smoothing tanpa pelatihan K3.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Uji Kesiapan Akhir Produksi (Go-Live Checklist)</h3></summary>

  <p><strong>Catatan:</strong> Gerbang verifikasi akhir penutup Buku 16 sebelum rilis produksi seri penuh PolyJet dan MJF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil keputusan Go-Live berdasarkan kelulusan lima kelompok kesiapan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas cakupan terjaga bersih dari PBF logam (Buku 14), DED/BJT (Buku 15), kimia resin, dan elektronika cetak</li>
    <li>File CAD beku dengan offset lubang, toleransi realistis (bukan ISO 2768), dan status finishing jelas</li>
    <li>Mutu terbukti: Cpk &gt;= 1,33, uji kupon saksi/watertightness lulus, dan AQL disepakati</li>
    <li>K3 dan ekonomi tuntas: APD/ventilasi/limbah B3 aktif serta model biaya unit tervalidasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima kelompok gerbang: Desain, Proses, Mutu, K3, dan Ekonomi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan rilis produksi seri bila ada satu butir K3 kritis atau dokumen mutu utama yang belum tuntas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: housing IoT MJF telah lulus Cpk = 1,42 dan uji IP67, namun gambar teknik belum mencantumkan keterangan apakah toleransi berlaku sebelum atau sesudah vapor smoothing. Status: tunda rilis hingga gambar direvisi. Latihan: sebutkan satu alasan utama mengapa ISO 2768-m tidak boleh ditempel polos di gambar MJF PA12. (Kunci: memicu ekspektasi kerataan/toleransi logam yang mustahil dicapai as-printed serbuk PA12). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; RapidMade / HP MJF PA12 As-Printed Tolerance Analysis (2025–2026) &amp; Makerly PA12 Material Analysis; Stratasys (2025), PolyJet Systems and Materials Overview (br_pj_systems-materials-overview_0625a)).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 16 untuk seri Manufaktur Aditif dan Pencetakan 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian Buku 14 (PBF logam) dan Buku 15 (DED &amp; BJT).</p>

  <h4>Kesalahan umum</h4>
  <p>Merilis kontrak produksi ribuan unit sebelum memvalidasi sampel seri pertama dari vendor atau lini internal.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Rujukan</h2></summary>
<ul>
  <li>ISO/ASTM. (2021). <em>ISO/ASTM 52900:2021 — Additive manufacturing — General principles — Fundamentals and vocabulary</em> (dikonfirmasi 21 Agustus 2025). https://www.3dmag.com/3d-wikipedia/iso-astm-52900-3d-printing-vocabulary-standard/</li>
  <li>Stratasys. (2025). <em>PolyJet — Systems and Materials Overview</em>. https://www.stratasys.com/contentassets/bdb14159dbd548599079bf77b5c421ff/br_pj_systems-materials-overview_0625a.pdf?v=49ec8f</li>
  <li>PROTIQ. (2026). <em>PolyJet / MultiJet Modeling — 3D Printing Processes &amp; Silicone-Like Material Guide</em>. https://www.protiq.com/en/3d-printing/processes/polyjet-multijet-modeling/</li>
  <li>RapidMade. (2025). <em>MJF Tolerances: As-Printed Accuracy and How to Design for It</em>. https://rapidmade.com/comprehensive-analysis-of-as-printed-tolerances-in-multi-jet-fusion-mjf/</li>
  <li>Makerly. (2025). <em>In-Depth Analysis of Material Properties in MJF: Shrinkage, Strength, Chemical Resistance</em>. https://makerly.eu/in-depth-analysis-of-material-properties-in-mjf-shrinkage-strength-chemical-resistance/</li>
  <li>ResearchGate. (2026). <em>Multi Jet Fusion PA12 Manufacturing Parameters for Watertightness, Strength, and Tolerances</em>. https://www.researchgate.net/publication/327121222_Multi_Jet_Fusion_PA12_Manufacturing_Parameters_for_Watertightness_Strength_and_Tolerances</li>
</ul>
</details>
