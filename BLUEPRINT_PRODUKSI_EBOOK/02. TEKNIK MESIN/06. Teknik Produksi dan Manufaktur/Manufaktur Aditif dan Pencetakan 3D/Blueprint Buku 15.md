<h1>Blueprint Buku 15: Baja Tambahan: DED dan Binder Jetting</h1>

<ul>
<li><strong>Bidang:</strong> 02. TEKNIK MESIN</li>
<li><strong>Cabang:</strong> 06. Teknik Produksi dan Manufaktur</li>
<li><strong>Rumpun:</strong> Manufaktur Aditif dan Pencetakan 3D</li>
<li><strong>Nomor Buku:</strong> 15</li>
<li><strong>Judul Kerja:</strong> <em>Baja Tambahan: DED dan Binder Jetting</em></li>
<li><strong>Target Pembaca:</strong> Insinyur manufaktur aditif, desainer mekanikal (<em>DfAM</em>), praktisi perbaikan cetakan/komponen, dan manajer produksi seri</li>
<li><strong>Versi &amp; Status:</strong> Edisi Produksi 1.0 (18 Bab, 91 Subbab) — Siap diaudit</li>
</ul>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Directed energy deposition (DED): prinsip (laser/EBM + kawat/serbuk), aplikasi perbaikan dan cladding; binder jetting: pengikat pada serbuk (logam, keramik, pasir cetak); sintering pasca-cetak dan penyusutan (sintering keramik → rumpun Polimer, Keramik, dan Komposit untuk material; sintering logam → rumpun Metalurgi Serbuk dan Material Maju); kapan DED/binder jetting dipilih dibanding PBF. TIDAK membahas produksi dan karakterisasi serbuk (milik rumpun Metalurgi Serbuk dan Material Maju di Material dan Metalurgi), tidak membahas desain pola pengecoran (milik Buku 32 (Teknik Produksi dan Manufaktur)), dan tidak membahas PBF (milik Buku 14 (Teknik Produksi dan Manufaktur)).</p>

<details>
<summary><h2>Bab 1: Peta DED dan Binder Jetting dalam Ekosistem Manufaktur Aditif</h2></summary>

<p><strong>Catatan:</strong> Menempatkan DED dan Binder Jetting secara akurat menurut ISO/ASTM 52900:2021 serta menegaskan batasnya terhadap PBF (Buku 14).</p>

  <details>
  <summary><h3>A. Definisi Resmi DED dan BJT Menurut ISO/ASTM 52900:2021</h3></summary>

  <p><strong>Catatan:</strong> Membedakan cara pembentukan benda <em>single-step</em> (DED) dan <em>multi-step</em> (BJT).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan DED dan BJT di antara tujuh kategori AM berdasarkan wujud bahan baku dan mekanisme penyatuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED (<em>Directed Energy Deposition</em>): energi termal terfokus melelehkan material <strong>saat dideposisikan</strong> (<em>single-step</em>)</li>
    <li>BJT (<em>Binder Jetting</em>): pengikat cair disemprot selektif ke atas hamparan serbuk (<em>multi-step</em> — wajib <em>debinding/sintering</em>)</li>
    <li>Berbeda dari PBF (<strong>Buku 14</strong>): pada PBF serbuk sudah terhampar diam lalu dilebur laser/elektron di tempat</li>
    <li>Buku ini tidak membahas produksi serbuk, desain pola pengecoran (Buku 32), maupun <em>PBF</em> (Buku 14)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DED = Directed Energy Deposition; BJT = Binder Jetting; <em>single-step</em> vs <em>multi-step</em> process.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cek apakah energi termal melebur material saat turun dari <em>nozzle</em> (DED) atau mengikat serbuk dulu dengan lem cair (BJT). 2) Gunakan kode resmi ISO/ASTM 52900:2021 pada dokumen teknik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan bilah turbin dengan robot laser penabur serbuk termasuk DED (1 dari 7 kategori AM), sedangkan pencetakan 500 komponen gigi baja dengan <em>printhead</em> tinta pengikat lalu disinter termasuk BJT. Latihan: kategori mana yang tergolong proses <em>multi-step</em> menurut ISO/ASTM 52900:2021? (Kunci: BJT). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PBF (SLS/SLM, milik <strong>Buku 14</strong>) maupun MEX/VPP.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh istilah di Bab 2 sampai Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira komponen logam BJT yang baru keluar dari <em>printer</em> (<em>green part</em>) sudah bisa langsung menahan beban mekanis.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik Utama: Laju Deposito, Resolusi, dan Skala Komponen</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan keunggulan kecepatan DED dan produktivitas massal BJT dibanding PBF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbandingan laju deposisi [kg/jam], biaya bahan, dan ukuran komponen untuk pemilihan awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>WAAM (DED kawat-busur): laju deposisi <strong>2–15 kg/jam</strong>, ukuran komponen hingga 5–6 m+</li>
    <li>PBF (pembanding <strong>Buku 14</strong>): laju deposisi lambat ~0,1–0,5 kg/jam dengan resolusi sangat halus</li>
    <li>BJT logam: kecepatan cetak tinggi karena <em>printhead</em> menyapu satu baris sekaligus (cocok volume menengah–tinggi)</li>
    <li>Bahan kawat las DED (€5–15/kg) jauh lebih murah dibanding serbuk teratomisasi PBF (€50–200/kg)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>m_dot = laju deposisi massa [kg/jam]; <em>buy-to-fly</em> = rasio massa awal terhadap akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bandingkan massa komponen akhir terhadap laju deposisi. 2) Untuk part besar &gt; 10 kg, evaluasi DED kawat; untuk batch ratusan part kecil–menengah, evaluasi BJT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencetak komponen baja 15 kg di WAAM (5 kg/jam) hanya butuh 3 jam deposisi murni, dibanding PBF (0,3 kg/jam) yang butuh 50 jam (16,7× lebih lama!). Latihan: hitung jam deposisi murni untuk part 20 kg pada laju 4 kg/jam. (Kunci: 5 jam). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Waktu total tetap harus ditambah persiapan dan pemesinan akhir CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan proses di Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih PBF berbiaya mahal untuk mencetak flensa baja besar berdiameter 1,5 meter.</p>

  </details>

  <details>
  <summary><h3>C. Tiga Sumber Energi DED: Laser, Berkas Elektron, dan Busur Plasma/Las</h3></summary>

  <p><strong>Catatan:</strong> Mengenali variasi sistem DED komersial sesuai standar ASTM F3187-16(2023).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan DED-LB (laser), DED-EB (elektron/vakum), dan DED-Arc (WAAM/PTA).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED-LB (laser + serbuk/kawat): paling presisi untuk perbaikan cetakan, bilah turbin, dan <em>cladding</em></li>
    <li>DED-EB (berkas elektron + kawat dalam <strong>vakum</strong>): sangat bersih untuk Titanium dirgantara besar</li>
    <li>DED-Arc / WAAM (MIG/TIG/CMT/PTA + kawat): paling murah dan tercepat untuk struktur besar</li>
    <li>Atmosfer pelindung: gas inert (Argon/Helium/Campuran) untuk laser &amp; busur; vakum untuk berkas elektron</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>DED-LB = laser; DED-EB = electron beam; DED-Arc/WAAM = busur listrik; PTA = plasma transferred arc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi ukuran komponen dan kepekaan paduan terhadap oksigen. 2) Pilih DED-LB untuk presisi perbaikan, DED-EB untuk Ti besar, atau WAAM untuk struktur baja ekonomis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan tepi <em>mold</em> baja perkakas setebal 2 mm paling tepat memakai DED-LB karena <em>heat input</em> kecil sehingga distorsi minimal. Latihan: varian DED mana yang wajib beroperasi di dalam ruang vakum? (Kunci: DED-EB). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan internal sumber laser maupun mesin las CMT.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peta teknis bagi Bab 2–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba memperbaiki mata pisau tipis dengan busur WAAM berpanas tinggi hingga benda meleleh.</p>

  </details>

  <details>
  <summary><h3>D. Alur Kerja Green → Brown → Sintered Part pada Binder Jetting</h3></summary>

  <p><strong>Catatan:</strong> Memahami transformasi wujud yang menentukan dimensi dan kekuatan akhir komponen BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan empat kondisi fisik berurutan pada BJT logam/keramik sebelum komponen siap dipakai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) <em>Green part</em>: serbuk terikat lem cair — sangat rapuh, harus ditangani hati-hati saat <em>depowdering</em></li>
    <li>2) <em>Cured part</em>: dipanaskan rendah agar pengikat mengeras (<em>curing</em>) dan menaikkan kekuatan angkut</li>
    <li>3) <em>Brown part</em>: pengikat dibakar keluar (<em>debinding</em>) — sangat rapuh sebelum atom logam menyatu</li>
    <li>4) <em>Sintered part</em>: dipanaskan dekat titik leleh agar partikel menyatu dan <strong>menyusut 15–20% linear</strong></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Green strength</em> [MPa]; <em>debinding</em> = pembuangan pengikat; <em>shrinkage</em> = penyusutan dimensi linear [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan <em>handling</em> hati-hati selama fase <em>green</em> dan <em>brown</em>. 2) Perbesar model CAD awal untuk mengompensasi penyusutan <em>sintering</em>. 3) Verifikasi densitas akhir pasca-sinter.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen baja BJT berukuran cetak <em>green</em> 100 mm yang menyusut linear 18% akan menghasilkan ukuran akhir 100 × (1 - 0,18) = 82 mm. Latihan: bila ukuran akhir yang diinginkan 50 mm dan penyusutan 20%, berapa ukuran cetak <em>green</em> awal? (Kunci: 62,5 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia <em>debinding</em> dan metalurgi <em>sintering</em> mendalam berada pada rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi benang merah Bab 9–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak BJT pada skala CAD 1:1 tanpa faktor kompensasi penyusutan <em>sintering</em>.</p>

  </details>

  <details>
  <summary><h3>E. Batas Cakupan Buku 15 vs Buku 14, Buku 32, dan Bidang Material</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar tidak terjadi pengulangan materi antar-buku di Cabang 06 dan Bidang Material.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan ruang lingkup tepat Buku 15 dibanding buku tetangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 15 (buku ini): <strong>DED</strong> (laser/EB/arc + perbaikan/<em>cladding</em>) dan <strong>BJT</strong> (logam, keramik, pasir + <em>sintering</em> operasional &amp; kompensasi susut)</li>
    <li><strong>Buku 14</strong>: PBF (SLS polimer dan SLM logam)</li>
    <li><strong>Buku 32</strong>: desain pola pengecoran konvensional (berbeda dari cetakan pasir cetak BJT)</li>
    <li>Rumpun <strong>Metalurgi Serbuk &amp; Polimer/Keramik</strong>: produksi serbuk &amp; teori <em>sintering</em> metalurgi/keramik penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas cakupan lintas rumpun; <em>additive shaping</em> vs <em>powder metallurgy</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gunakan Buku 15 untuk proses deposisi langsung dan pengikat serbuk. 2) Rujuk buku tetangga bila memerlukan desain cetakan cor penuh atau atomisasi serbuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cara mencetak cetakan pasir (<em>sand core</em>) tanpa pola kayu dibahas di Buku 15 (BJT pasir), sedangkan perhitungan sistem saluran tuang (<em>gating</em>) logam cair berada pada rumpun Pengecoran (<strong>Buku 31–32</strong>). Latihan: buku mana yang membahas <em>Selective Laser Melting</em> (SLM)? (Kunci: Buku 14). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfungsi sebagai pagar cakupan seluruh 18 bab Buku 15.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah duplikasi materi di Cabang 06.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur teori <em>laser powder bed</em> SLM ke dalam prosedur pengoperasian robot WAAM.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Kerja dan Subsistem Mesin DED (ASTM F3187)</h2></summary>

<p><strong>Catatan:</strong> Membedah empat subsistem inti mesin DED sesuai ASTM F3187-16(2023): sumber panas, manipulator, pengumpan bahan, dan kontrol.</p>

  <details>
  <summary><h3>A. Empat Subsistem Fundamental Mesin DED</h3></summary>

  <p><strong>Catatan:</strong> Mengenali hubungan antar-komponen utama agar proses deposisi menghasilkan lajur las (<em>bead</em>) seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan peran sumber panas, <em>positioner</em> (CNC/robot), pengumpan (<em>feeder</em>), dan perangkat lunak kontrol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Sumber panas terfokus (LB, EB, atau busur plasma/las Arc)</li>
    <li>2) <em>Positioner/manipulator</em> (gantry CNC 3–5 sumbu atau lengan robot industri 6-sumbu)</li>
    <li>3) Mekanisme pengumpan bahan baku (<em>powder feeder</em> gas pembawa atau <em>wire feeder</em> gulungan)</li>
    <li>4) Sistem kontrol komputer yang menyinkronkan laju gerak, daya, dan laju umpan secara waktu-nyata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>v_t = kecepatan gerak kepala deposisi (<em>travel speed</em>) [mm/s]; m_f = laju umpan serbuk/kawat [g/menit].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan kalibrasi koordinat kepala <em>nozzle</em> terhadap meja kerja (<em>TCP calibration</em>). 2) Sinkronkan saat <em>start/stop</em>: tunda umpan sepersekian detik agar tidak ada gumpalan awal. 3) Pantau kestabilan laju umpan sepanjang cetak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: robot DED berjalan pada v_t = 10 mm/s dengan laju umpan serbuk m_f = 18 g/menit (0,30 g/s) → massa serbuk yang disemprot per mm lintasan = 0,30 / 10 = 0,030 g/mm. Latihan: hitung massa per mm lintasan bila m_f = 24 g/menit (0,40 g/s) dan v_t = 20 mm/s. (Kunci: 0,020 g/mm). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman kinematika <em>inverse</em> lengan robot.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari parameter proses DED di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan gerak robot tanpa kalibrasi ulang titik fokus <em>nozzle</em> (<em>TCP</em>) setelah ganti <em>tip</em>.</p>

  </details>

  <details>
  <summary><h3>B. Feedstock DED: Serbuk vs Kawat (Wire vs Powder)</h3></summary>

  <p><strong>Catatan:</strong> Memilih bentuk bahan baku yang paling tepat berdasarkan efisiensi pemakaian, presisi, dan biaya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan rasio pemanfaatan bahan (<em>catchment efficiency</em>), fleksibilitas paduan, dan penyimpanan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Serbuk</strong> (DED-LB): ukuran umumnya lebih kasar dari PBF (45–150 μm), mudah mencampur dua paduan (<em>in-situ alloying/FGM</em>), namun <em>catchment efficiency</em> hanya ~50–80%</li>
    <li><strong>Kawat</strong> (WAAM/DED-EB): efisiensi pemanfaatan bahan mendekati <strong>~100%</strong>, jauh lebih murah (€5–15/kg), dan bebas risiko ledakan debu logam</li>
    <li>Keterbatasan kawat: tidak semua paduan keras tersedia dalam bentuk kawat gulungan</li>
    <li>Kesesuaian standar kawat las: AWS A5.02 / A5.14 / A5.16 (dirujuk ASTM F3187)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>η_catch = efisiensi tangkap serbuk [%]; d_wire = diameter kawat [mm, lazim 0,8–1,6 mm].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih kawat bila mengutamakan biaya rendah, kecepatan tinggi, dan keamanan debu. 2) Pilih serbuk bila membutuhkan gradasi paduan (<em>FGM</em>) atau perbaikan lokal presisi tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila DED serbuk menyemprot 10 kg serbuk dengan <em>catchment efficiency</em> 65%, maka hanya 6,5 kg yang menempel menjadi benda dan 3,5 kg terbuang/perlu disaring ulang. Latihan: berapa kg material yang menempel dari 20 kg serbuk pada efisiensi tangkap 75%? (Kunci: 15 kg). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Produksi atomisasi serbuk dan <em>wire drawing</em> dibahas di bidang Material.</p>

  <h4>Keterkaitan</h4>
  <p>Memengaruhi perhitungan biaya material di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan 100% serbuk yang disemprot <em>nozzle</em> DED langsung menyatu menjadi benda.</p>

  </details>

  <details>
  <summary><h3>C. Desain Nozzle Koaksial vs Lateral dan Gas Pelindung</h3></summary>

  <p><strong>Catatan:</strong> Memastikan aliran serbuk dan gas inert melindungi kolam leleh dari oksidasi di segala arah gerak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan <em>nozzle</em> koaksial (<em>axisymmetric</em>) dari <em>nozzle</em> samping (<em>lateral/off-axis</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Nozzle</em> koaksial: serbuk mengelilingi sinar laser secara simetris — sifat deposisi sama ke segala arah gerak (ideal untuk 3D kompleks!)</li>
    <li><em>Nozzle</em> lateral: sederhana dan murah namun sangat peka terhadap arah gerak (<em>leading</em> vs <em>trailing</em>)</li>
    <li>Gas pelindung (<em>shielding gas</em>): Argon mengalir koaksial atau melalui <em>trailing shield</em> untuk mendinginkan logam panas bebas oksidasi</li>
    <li>Untuk Titanium skala besar, gunakan <em>purge chamber</em> atau <em>glove box</em> penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Coaxial nozzle</em>; <em>shielding gas</em> [L/menit]; <em>working distance</em> = jarak ujung <em>nozzle</em> ke permukaan [mm].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jaga <em>working distance</em> tepat di titik temu fokus laser dan kerucut serbuk. 2) Bersihkan ujung <em>nozzle</em> secara berkala dari percikan <em>spatter</em> yang mengacaukan aliran gas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pergeseran <em>working distance</em> sebesar +3 mm di luar fokus menurunkan efisiensi tangkap serbuk secara tajam dan melebarkan <em>bead</em> sehingga akurasi dinding berkurang. Latihan: mengapa <em>nozzle</em> koaksial lebih disukai daripada lateral untuk mencetak komponen 3D berputar? (Kunci: deposisi seragam ke segala arah gerak). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain fluida CFD internal saluran <em>nozzle</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga stabilitas kolam leleh Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pemakaian <em>trailing shield</em> saat mendepositkan Titanium di ruang terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Peran Substrat, Pengikatan Awal, dan Pengendalian Distorsi</h3></summary>

  <p><strong>Catatan:</strong> Memahami mengapa substrat harus cukup kaku dan bersih untuk menahan tegangan tarik ratusan lapisan las.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan persiapan permukaan, <em>clamping</em>, dan ketebalan substrat dasar DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substrat wajib bersih dari karat, cat, oli, dan kelembapan (risiko porositas &amp; retak)</li>
    <li>Substrat terlalu tipis akan melengkung parah (<em>bowing</em>) akibat penumpukan panas deposisi</li>
    <li>Pemanasan awal substrat (<em>preheat</em>) menurunkan laju pendinginan ekstrem pada baja karbon/perkakas</li>
    <li>Pada aplikasi perbaikan, permukaan lama harus dimesin rata (<em>prep machining</em>) sebelum deposisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Substratum</em> = pelat/benda dasar; <em>dilution</em> = pencampuran substrat ke <em>bead</em> pertama [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bersihkan permukaan substrat dengan pelarut dan sikat baja tahan karat. 2) Jepit kuat (<em>rigid clamping</em>) ke meja kerja. 3) Gunakan preheat bila paduan peka retak dingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada deposisi WAAM baja selebar 100 mm, memakai pelat dasar tebal 20 mm (bukan 6 mm) menekan kelengkungan ujung secara drastis selama cetak. Latihan: sebutkan dua cacat akibat permukaan substrat masih berminyak saat deposisi dimulai. (Kunci: porositas gas dan ikatan/<em>fusion</em> lemah). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan tegangan klem hidrolik mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari prosedur persiapan perbaikan di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mendepositkan lapisan las di atas permukaan baja berkarat tanpa pembersihan.</p>

  </details>

  <details>
  <summary><h3>E. Pemantauan In-Situ Dasar pada DED (Kamera, Pirometer, &amp; Tinggi Lapis)</h3></summary>

  <p><strong>Catatan:</strong> Menjaga kestabilan jarak <em>nozzle</em> (<em>standoff distance</em>) dan suhu antar-lapisan selama cetak besar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan sensor optik/pirometer untuk mengendalikan <em>interpass temperature</em> dan tinggi <em>bead</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Interpass temperature</em>: jika logam bawah belum cukup dingin, kolam leleh makin melebar dan dinding ambruk (<em>slumping</em>)</li>
    <li>Pirometer atau kamera termal memantau suhu sebelum lapisan berikutnya dimulai</li>
    <li>Sensor laser profil (<em>height sensor</em>) mencegah <em>nozzle</em> makin jauh atau menabrak benda</li>
    <li>Data arus, tegangan, dan v_t direkam kontinu untuk <em>batch traceability</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Interpass temperature</em> [°C]; <em>dwell time</em> = waktu jeda pendinginan antar-lapisan [detik]; <em>slumping</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tetapkan batas suhu antar-lapisan (<em>max interpass</em>) per paduan. 2) Sisipkan jeda pendinginan (<em>dwell</em>) bila suhu melampaui batas. 3) Pantau tinggi dinding aktual tiap 5–10 lapisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memberi <em>dwell time</em> 30 detik setiap lapisan pada dinding WAAM berdaya tinggi menurunkan suhu antar-lapisan dari 450°C ke 280°C sehingga ketebalan dinding tetap rata. Latihan: apa akibatnya bila lapisan baru langsung ditumpuk saat lapisan bawah masih terlalu panas? (Kunci: kolam leleh melebar dan dinding melorot/<em>slumping</em>). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol umpan balik <em>closed-loop AI</em> penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 ke kontrol mutu Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas seluruh <em>dwell time</em> demi cepat selesai hingga struktur baja miring meleleh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Parameter Proses DED dan Kontrol Kualitas Bead</h2></summary>

<p><strong>Catatan:</strong> Menguasai hubungan daya, kecepatan gerak, laju umpan, dan tumpang tindih lintasan untuk menghasilkan deposisi padat.</p>

  <details>
  <summary><h3>A. Parameter Inti: Daya (P), Kecepatan (v_t), dan Laju Umpan (m_f)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung masukan panas (<em>heat input</em>) dan rasio energi per massa agar ikatan sempurna tanpa <em>over-dilution</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus <em>linear heat input</em> (HI) dan energi spesifik massa (E_m) pada DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>HI = η × P / v_t dalam [J/mm] (dengan η efisiensi termal sumber: busur ~0,7–0,85; laser ~0,3–0,6)</li>
    <li>Rasio <em>deposition</em>: M_L = m_f / v_t dalam [g/mm]</li>
    <li>Jika HI terlalu kecil → kurang leleh (<em>lack of fusion</em>); terlalu besar → <em>dilution</em> tinggi dan <em>HAZ</em> lebar</li>
    <li>Gunakan metode uji lintasan tunggal (<em>single bead test</em>) sebelum mencetak 3D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HI = Heat Input [J/mm]; P = daya [W]; v_t = kecepatan gerak [mm/s]; η = efisiensi penyerapan termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung HI untuk pengaturan awal. 2) Potong lintasan tunggal untuk mengukur lebar W, tinggi H, dan penetrasi D. 3) Sesuaikan rasio P/v_t dan m_f hingga profil bead simetris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: WAAM (η = 0,80) bekerja pada P = 3.200 W dan v_t = 8 mm/s → HI = 0,80 × 3.200 / 8 = 320 J/mm. Latihan: hitung HI bila DED-LB (η = 0,40) bekerja pada P = 1.500 W dan v_t = 12 mm/s. (Kunci: 50 J/mm). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Efisiensi η aktual dipengaruhi material dan jarak fokus.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai sebagai dasar parameter perbaikan &amp; <em>cladding</em> Bab 5–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan kecepatan umpan kawat tanpa menambah daya sehingga kawat tidak meleleh sempurna (<em>stubbing</em>).</p>

  </details>

  <details>
  <summary><h3>B. Rasio Dilution dan Ikatan Metalurgi di Antarmuka</h3></summary>

  <p><strong>Catatan:</strong> Menjaga agar lapisan pertama menyatu kuat dengan substrat namun tidak terlalu banyak mengencerkan komposisi pelapis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase <em>dilution</em> dari luas penampang potongan melintang <em>single bead</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus: Dilution (%) = [A_sub / (A_sub + A_dep)] × 100%</li>
    <li>A_sub = luas area substrat yang ikut meleleh; A_dep = luas <em>bead</em> di atas permukaan substrat</li>
    <li>Untuk <em>cladding</em> tahan korosi/aus: target <em>dilution</em> rendah (umumnya <strong>5–15%</strong>) agar sifat pelapis murni terjaga</li>
    <li>Jika <em>dilution</em> 0% → ikatan sangat lemah (hanya menempel); terlalu tinggi (&gt; 30%) → sifat pelapis encer</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Dilution</em> = rasio pencampuran substrat [%]; A_sub [mm²]; A_dep [mm²].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Potong melintang sampel <em>bead</em>, poles dan etsa ringan. 2) Ukur A_sub dan A_dep melalui perangkat lunak citra. 3) Atur P dan m_f agar <em>dilution</em> berada di target aplikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengukuran penampang <em>cladding</em> menunjukkan A_sub = 0,4 mm² dan A_dep = 3,6 mm² → Dilution = 0,4 / (0,4 + 3,6) × 100% = 10% (ideal untuk <em>cladding</em>!). Latihan: hitung persen <em>dilution</em> bila A_sub = 1,0 mm² dan A_dep = 3,0 mm². (Kunci: 25%). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram komposisi kimia antarmuka lengkap dirujuk ke bidang Material.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat kritis untuk aplikasi <em>cladding</em> Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai keberhasilan <em>cladding</em> hanya dari tampak luar halus tanpa mengecek <em>dilution</em> penampang.</p>

  </details>

  <details>
  <summary><h3>C. Stepover (Hatch Spacing) dan Permukaan Rata Multi-Lintasan</h3></summary>

  <p><strong>Catatan:</strong> Mencegah munculnya lembah (<em>valley</em>) berpori di antara dua jalur las berdampingan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan rasio <em>stepover</em> optimal (s = 0,55–0,74 × W) untuk permukaan lapisan yang rata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk profil <em>bead</em> melengkung parabola, jarak lintasan ideal (<em>overlap</em>) umumnya sekitar 26–45% (s ≈ 0,55–0,74 W)</li>
    <li>Terlalu jauh (s &gt; 0,8 W) meninggalkan lembah dalam yang memicu porositas antar-jalur</li>
    <li>Terlalu dekat (s &lt; 0,5 W) menyebabkan penumpukan panas dan permukaan miring naik tak rata</li>
    <li>Nilai <em>stepover</em> optimal diverifikasi lewat uji bidang <em>single layer</em> 5–10 lintasan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s = <em>stepover / hatch spacing</em> [mm]; W = lebar satu <em>bead</em> [mm]; <em>overlap</em> = (W - s) / W [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur lebar W satu <em>bead</em> uji. 2) Kalikan 0,65–0,70 sebagai titik awal <em>stepover</em>. 3) Cetak bidang 5 jalur berdampingan lalu periksa kerataan atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lebar satu lintasan W = 3,0 mm; dengan <em>stepover</em> s = 2,0 mm, maka <em>overlap</em> = (3,0 - 2,0) / 3,0 = 33,3% (umumnya memberi lapisan padat rata). Latihan: hitung jarak <em>stepover</em> untuk <em>overlap</em> 30% bila W = 4,0 mm. (Kunci: 2,8 mm). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Model geometris parabola <em>flat-top</em> lanjutan di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin kepadatan saat menumpuk lapisan di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur <em>stepover</em> sama dengan lebar <em>bead</em> (s = W) hingga muncul alur celah antar-jalur.</p>

  </details>

  <details>
  <summary><h3>D. Ketebalan Lapisan (Layer Height) dan Kompensasi Ujung Lintasan</h3></summary>

  <p><strong>Catatan:</strong> Menghindari dinding miring atau bagian ujung (<em>start/stop</em>) yang ambles akibat panas tidak seragam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan penyesuaian daya atau arah bolak-balik (<em>bidirectional</em>) untuk meratakan tinggi lapisan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung awal <em>start</em> cenderung lebih tinggi (dingin), ujung akhir <em>stop</em> cenderung lebih rendah (<em>crater</em>)</li>
    <li>Ubah arah cetak tiap lapisan (<em>alternating start/stop</em>) agar tinggi dinding tetap seimbang</li>
    <li>Sesuaikan kenaikan sumbu Z (ΔZ) tepat sama dengan tinggi rata-rata lapisan aktual</li>
    <li>Jika ΔZ lebih besar dari tinggi aktual, jarak fokus makin menjauh sampai akhirnya gagal deposisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>ΔZ = kenaikan tinggi sumbu Z per lapisan [mm]; <em>crater</em> = cekungan akhir lintasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cetak dinding uji 10 lapisan. 2) Bagi tinggi total terukur dengan 10 untuk mendapatkan ΔZ aktual. 3) Masukkan nilai tersebut ke perangkat lunak <em>slicer</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding 10 lapisan terukur setinggi 14,0 mm → tinggi lapisan efektif ΔZ = 1,40 mm (bukan angka tebakan 1,60 mm!). Latihan: bila dinding 20 lapisan terukur 36 mm, berapa ΔZ aktual yang harus dimasukkan ke program? (Kunci: 1,80 mm). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman kompensasi otomatis berbasis sensor laser.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi strategi <em>toolpath</em> Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memulai seluruh lapisan dari satu titik sudut yang sama hingga terbentuk gundukan tinggi sebelah.</p>

  </details>

  <details>
  <summary><h3>E. Cacat Khas DED: Porositas Gas, Retak Panas, dan Kurang Fusi</h3></summary>

  <p><strong>Catatan:</strong> Mengenali jenis cacat dominan pada DED agar tindakan koreksi tepat sasaran.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan penyebab porositas gas vs <em>lack of fusion</em> vs retak pembekuan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Porositas gas</em> (bulat): kelembapan serbuk/kawat, oli pada substrat, atau <em>shielding gas</em> bocor</li>
    <li><em>Lack of fusion</em> (memanjang di antara <em>bead</em>): HI rendah atau <em>stepover</em> terlalu lebar</li>
    <li><em>Hot cracking/solidification crack</em>: paduan rentan retak atau tegangan tarik pengekangan tinggi</li>
    <li>Gunakan pemeriksaan <em>dye penetrant</em> (PT) atau radiografi (RT/UT) sesuai kekritisan part</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Lack of fusion</em> (LoF); porositas gas; <em>hot cracking</em>; PT/UT = uji <em>NDT</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Klasifikasikan bentuk cacat (bulat vs tajam/garis). 2) Untuk bulat, periksa kelembapan &amp; aliran gas; untuk tajam antar-jalur, periksa HI &amp; <em>stepover</em>. 3) Catat koreksi parameter pada lembar uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ditemukan deretan pori bulat berdiameter 0,3 mm di sepanjang garis pertama — inspeksi mengungkap permukaan substrat masih menyisakan jejak cairan pembersih belum kering. Latihan: sebutkan penyebab paling sering dari pori bulat merata di seluruh volume deposit DED. (Kunci: kelembapan bahan atau kegagalan gas pelindung). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis fraktografi metalurgi mendalam berada di bidang Material.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan inspeksi mutu Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menaikkan daya laser saat melihat pori bulat padahal penyebabnya kelembapan serbuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Desain dan Toolpath untuk DED (ASTM F3413)</h2></summary>

<p><strong>Catatan:</strong> Memahami keterbatasan geometri DED yang berbeda jauh dari PBF karena tidak memakai hamparan serbuk penopang.</p>

  <details>
  <summary><h3>A. Aturan Sudut Overhang dan Sumbu Tambahan (5-Axis DED)</h3></summary>

  <p><strong>Catatan:</strong> Mengatasi ketiadaan <em>support</em> serbuk dengan memanfaatkan gerak miring kepala deposisi atau meja putar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan batas sudut <em>overhang</em> DED 3-sumbu vs kemampuan 5-sumbu/robot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada DED 3-sumbu murni, batas sudut <em>overhang</em> umumnya jauh lebih ketat (<strong>maks ~20–30° dari vertikal</strong>, berbeda dari 45° PBF!)</li>
    <li>Solusi utama DED: gunakan meja putar/miring (<strong>5-sumbu atau robot 6-sumbu</strong>) sehingga deposisi selalu tegak lurus permukaan (<em>gravity-aligned</em>)</li>
    <li>Hindari merancang struktur kisi <em>lattice</em> halus di DED — gunakan PBF (<strong>Buku 14</strong>) untuk itu</li>
    <li>Rujukan desain resmi: ASTM F3413-19e1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>θ_max = sudut miring maksimum 3-sumbu [°]; <em>indexer</em> = meja putar-miring (<em>tilt-rotary</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi fitur miring pada model CAD. 2) Putar <em>indexer</em> agar arah semprot <em>nozzle</em> tetap mengarah normal terhadap permukaan. 3) Verifikasi tidak ada tabrakan bodi <em>nozzle</em> dengan dinding yang sudah jadi (<em>collision check</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencetak flensa pipa bercabang 45° dengan DED 3-sumbu cenderung melorot, namun dengan meja miring 45° (<em>5-sumbu</em>) sudut efektif menjadi 0° vertikal (sangat stabil!). Latihan: mengapa DED sulit mencetak jembatan datar tanpa <em>support</em>? (Kunci: tidak ada hamparan serbuk penopang dan kolam leleh logam cair langsung jatuh akibat gravitasi). (Sumber: ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup simulasi <em>collision avoidance</em> kode G-code kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan besar DfAM antara DED dan PBF (<strong>Buku 14</strong>).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim desain <em>overhang</em> 60° dan kisi <em>lattice</em> dari file SLM langsung ke mesin DED.</p>

  </details>

  <details>
  <summary><h3>B. Ketebalan Dinding Minimum dan Machining Allowance DED</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan desain komponen <em>near-net-shape</em> DED agar siap dimesin akhir menjadi produk presisi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tambahan daging logam (<em>allowance</em>) sesuai ukuran <em>bead</em> DED-LB maupun WAAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Lebar dinding minimum ditentukan oleh lebar 1 <em>bead</em>: DED-LB sekitar 0,8–2,0 mm, WAAM sekitar 3–8 mm</li>
    <li>Permukaan <em>as-deposited</em> WAAM sangat bergelombang sehingga wajib diberi <em>machining allowance</em> <strong>1,5–3,0 mm per sisi</strong> (bahkan lebih untuk part besar)</li>
    <li>DED-LB lebih halus sehingga <em>allowance</em> umumnya <strong>0,5–1,5 mm per sisi</strong></li>
    <li>Desain fitur internal dengan akses pahat CNC (<em>accessible surfaces</em>)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Near-net-shape</em>; <em>machining allowance</em> [mm/sisi]; <em>waviness</em> permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Ukur ketebalan dinding jadi yang diinginkan. 2) Tambahkan <em>allowance</em> 2 sisi sesuai varian DED. 3) Verifikasi ketebalan total lebih besar dari lebar minimum 1 <em>bead</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dinding akhir mesin 10,0 mm dibuat dengan WAAM (<em>allowance</em> 2,0 mm/sisi) → tebal cetak <em>near-net-shape</em> = 10,0 + (2 × 2,0) = 14,0 mm (nanti disayat rata 2 mm di kiri dan 2 mm di kanan). Latihan: hitung tebal cetak DED-LB jika target akhir 6,0 mm dan <em>allowance</em> 1,0 mm/sisi. (Kunci: 8,0 mm). (Sumber: ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition; MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian parameter pemotongan CNC akhir dibahas di cabang Teknologi Pemesinan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar proses hibrida DED + CNC di Bab 6D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain model WAAM dengan tebal 1:1 tanpa kelebihan bahan untuk perataan CNC.</p>

  </details>

  <details>
  <summary><h3>C. Pola Toolpath Kontinu untuk Meminimalkan Start/Stop</h3></summary>

  <p><strong>Catatan:</strong> Mengurangi jumlah titik awal–akhir lintasan guna menekan cacat <em>crater</em> dan penumpukan gundukan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih jalur <em>continuous contour</em> atau <em>spiral/oscillation</em> dibanding banyak segmen terputus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap titik <em>start/stop</em> berisiko menimbulkan cacat tinggi lokal atau porositas kecil</li>
    <li>Pola <em>spiral</em> kontinu sangat baik untuk bentuk silinder, pipa, dan tangki</li>
    <li>Pada dinding tebal WAAM, gunakan gerakan ayun (<em>weaving/oscillation</em>) untuk membentuk lebar lebih merata</li>
    <li>Hati-hati agar tidak menumpuk titik persilangan lintasan (<em>crossing paths</em>) di satu lokasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Continuous toolpath</em>; <em>weaving</em>; <em>crossing point</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Periksa jumlah titik <em>start/stop</em> per lapisan di perangkat lunak <em>CAM DED</em>. 2) Kurangi titik terputus dengan menggabung kontur. 3) Geser titik sambung (<em>seam</em>) secara acak antar-lapisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengubah jalur cincin berdiameter 200 mm dari 4 segmen terputus menjadi 1 jalur <em>spiral</em> kontinu memangkas jumlah titik <em>start/stop</em> dari 4 menjadi 0 titik per putaran (-100% cacat sambungan!). Latihan: mengapa titik <em>seam</em> (awal/akhir lapisan) sebaiknya digeser sudutnya pada tiap lapisan baru? (Kunci: agar potensi cacat tidak menumpuk membentuk garis lemah vertikal). (Sumber: ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengembangan algoritma <em>slicing</em> berbasis MATLAB/Python.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kontrol tinggi lapisan Bab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan semua awal/akhir lapisan menumpuk tepat di satu garis vertikal lurus.</p>

  </details>

  <details>
  <summary><h3>D. Strategi Deposito Hibrida di Atas Komponen Jadi (Add-On Features)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan keunggulan unik DED: menambahkan sirip, bos baut, atau flensa di atas blok logam hasil tempa/bubut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembagian bagian dasar konvensional vs fitur tambahan DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari PBF, DED sangat mudah mencetak fitur baru di atas permukaan benda yang sudah ada (<em>pre-machined</em>)</li>
    <li>Memangkas drastis waktu cetak total dan menjaga sifat mekanis unggul bagian dasar tempa</li>
    <li>Syarat: kompatibilitas metalurgi kedua paduan &amp; permukaan datar bersih siap deposisi</li>
    <li>Ideal untuk modifikasi cetakan atau penambahan bos dudukan pada <em>casing</em> besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Add-on feature</em>; <em>substrate compatibility</em>; <em>hybrid part</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Identifikasi volume blok sederhana vs fitur tambahan kecil. 2) Kerjakan blok dasar dengan CNC/tempa. 3) Gunakan DED hanya untuk menumbuhkan fitur tambahan di atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menumbuhkan 4 bos baut seberat 0,8 kg di atas pipa tempa seberat 40 kg dengan DED jauh lebih murah dibanding membubut blok pejal seberat 80 kg (<em>buy-to-fly</em> turun drastis!). Latihan: berapa kg bahan awal dihemat dibanding membuang 40 kg menjadi beram CNC? (Kunci: ~39,2 kg). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanisme las dua logam tak sejenis (<em>dissimilar metals</em>) dirujuk ke cabang Pengelasan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarah ke aplikasi perbaikan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak seluruh benda besar dari nol dengan DED padahal bagian bawahnya cukup pelat baja standar.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Cek Desain Sebelum Memulai Simulasi Toolpath DED</h3></summary>

  <p><strong>Catatan:</strong> Menghindari tabrakan fisik <em>nozzle</em> dan kegagalan geometri sebelum program dikirim ke robot.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan tinjauan 5 poin kelayakan fisik DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Pastikan tidak ada sudut <em>overhang</em> tajam tanpa dukungan meja 5-sumbu</li>
    <li>2) Pastikan <em>allowance</em> CNC memadai (0,5–1,5 mm laser; 1,5–3,0 mm WAAM)</li>
    <li>3) Cek ruang bebas bodi <em>nozzle</em> agar tidak menabrak dinding sekitar (<em>accessibility</em>)</li>
    <li>4) Gunakan substrat kaku bersih; 5) Kurangi jumlah <em>start/stop</em> per lapisan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Accessibility check</em>; <em>collision envelope</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan simulasi grafis 3D <em>toolpath</em> robot/CNC penuh sebelum uji kering (<em>dry run</em>). 2) Periksa jarak bebas minimum antara <em>nozzle</em> dan dinding benda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: simulasi mendeteksi bodi <em>nozzle</em> miring menyentuh sisi flensa tinggi pada sudut 35°; memutar meja <em>indexer</em> 15° meloloskan jalur tanpa tabrakan. Latihan: sebutkan dua pemeriksaan wajib saat melakukan <em>dry run</em> program DED. (Kunci: jarak aman/<em>collision check</em> dan kesesuaian urutan gerak/TCP). (Sumber: ASTM F3413-19e1, Guide for Additive Manufacturing — Design — Directed Energy Deposition).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok desain DED menuju aplikasi perbaikan &amp; <em>cladding</em> Bab 5–6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan program robot baru berdaya penuh tanpa melakukan <em>dry run</em> terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan Cepat DED-LB vs WAAM untuk Struktur Besar</h3></summary>

  <p><strong>Catatan:</strong> Membantu pembaca memilih varian DED tepat saat merancang komponen baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan, resolusi, <em>allowance</em>, dan biaya investasi antara DED-LB dan WAAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED-LB (laser serbuk): laju lebih lambat (~0,2–1,5 kg/jam), presisi lebih baik, <em>allowance</em> tipis, cocok untuk perbaikan presisi</li>
    <li>WAAM (busur kawat): laju sangat tinggi (2–15 kg/jam), bahan murah (€5–15/kg), <em>allowance</em> lebih tebal, cocok untuk part struktur raksasa</li>
    <li>Keduanya membutuhkan proses <em>finish machining</em> CNC pada bidang fungsional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komparasi DED-LB vs WAAM; efisiensi biaya per kg deposit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan berat total dan ketebalan dinding minimum komponen. 2) Untuk fitur kecil/tipis bernilai mahal pilih DED-LB; untuk massa besar &gt; 10 kg pilih WAAM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mencetak komponen baja 50 kg pada WAAM (5 kg/jam) memakan 10 jam deposisi (bahan ~€500), sedangkan di DED-LB (0,5 kg/jam) butuh 100 jam (10× lebih lama!). Latihan: jika biaya kawat €10/kg dan serbuk €80/kg, berapa rasio biaya bahan per kg antara WAAM dan DED serbuk? (Kunci: 1:8). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks; ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan harga beli mesin tiap merek.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1C dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih WAAM berarus tinggi untuk memperbaiki alur cetakan mikro selebar 1 mm.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Aplikasi Utama DED 1: Perbaikan (Repair) dan Remanufacturing</h2></summary>

<p><strong>Catatan:</strong> Mengapa perbaikan komponen mahal bernilai tinggi adalah salah satu aplikasi paling menguntungkan dari teknologi DED.</p>

  <details>
  <summary><h3>A. Mengapa Repair Lebih Menguntungkan daripada Mengganti Baru</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan nilai ekonomi dan keberlanjutan memulihkan hanya bagian yang aus atau rusak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan biaya dan waktu henti (<em>lead time</em>) perbaikan DED dibanding pemesanan suku cadang baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen industri bernilai tinggi (bilah turbin, <em>shaft</em> besar, cetakan injeksi/tempa) sering hanya aus di <strong>5–15% volume permukaannya</strong></li>
    <li>Penggantian unit baru memakan waktu tunggu berminggu-minggu hingga berbulan-bulan (<em>downtime</em> mahal)</li>
    <li>DED menumbuhkan kembali logam tepat di zona aus dengan <em>heat input</em> terkendali (meminimalkan distorsi!)</li>
    <li>Sering memangkas biaya perbaikan hingga 40–70% dibanding membeli baru</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Remanufacturing</em> = pemulihan ke spesifikasi seperti baru; <em>lead time</em> = waktu tunggu pengadaan [hari/minggu].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Inspeksi dimensi komponen aus dengan <em>3D scanner</em> untuk menghitung tepat volume logam yang hilang. 2) Bandingkan biaya perbaikan DED + CNC terhadap harga unit baru + <em>downtime</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: harga sebuah <em>die</em> tempa baru Rp200 juta (<em>lead time</em> 12 minggu); perbaikan lokal area aus 1,5 kg dengan DED-LB + <em>finish CNC</em> hanya menelan Rp65 juta (hemat 67,5%!) dan selesai dalam 1 minggu. Latihan: hitung persen penghematan jika biaya perbaikan Rp45 jt dibanding harga baru Rp150 jt. (Kunci: 70%). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penilaian kelayakan retak fatik kritis dirgantara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep <em>add-on</em> Bab 4D dengan kasus industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang komponen baja mahal yang hanya aus 2 mm di permukaan kontak.</p>

  </details>

  <details>
  <summary><h3>B. Alur Kerja Perbaikan 6 Langkah: Scan → Prep → Deposit → Finish</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan urutan baku perbaikan komponen aus agar hasil menyatu kuat dan kembali ke ukuran nominal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan enam tahap perbaikan DED secara disiplin dan terdokumentasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) <strong>Pembersihan &amp; Inspeksi NDT</strong>: buang oli, karat, serta cek retak dalam (PT/UT)</li>
    <li>2) <strong>Pemindaian 3D</strong>: petakan geometri aus untuk membuat <em>toolpath</em> khusus</li>
    <li>3) <strong>Pemesinan Awal (<em>Prep Machining</em>)</strong>: gerinda/potong habis lapisan retak atau aus hingga logam sehat</li>
    <li>4–6) <strong>Deposisi DED</strong> (+<em>allowance</em>) → <strong><em>Stress relief</em> bila perlu</strong> → <strong><em>Finish CNC</em> &amp; inspeksi akhir</strong></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Prep machining</em> = pembuangan area rusak sebelum deposisi; <em>build-up</em> = penumpukan logam baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jangan pernah mendepositkan logam baru langsung di atas retak yang belum digerinda habis! 2) Lakukan <em>reverse engineering</em> cepat dari hasil <em>3D scan</em>. 3) Uji kembali dengan NDT pasca-<em>finish CNC</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>shaft</em> turbin aus sedalam 1,2 mm, permukaan dibubut turun ke 2,0 mm untuk membuang logam lelah, lalu dibangun kembali +3,5 mm dengan DED-LB, dan dibubut akhir ke ukuran nominal. Latihan: mengapa lapisan permukaan yang retak wajib dibuang dulu sebelum deposisi DED? (Kunci: agar retak tidak merambat ulang ke lapisan logam baru). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur perbaikan las kode ASME/AWS khusus dibahas pada cabang Pengelasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan eksekusi perbaikan Bab 5C–E.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menutup retak permukaan dengan deposit baru tanpa membuang akar retaknya.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus Ringkas: Perbaikan Cetakan Injeksi &amp; Die Tempa</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan <em>heat input</em> rendah DED-LB untuk memperpanjang umur cetakan mahal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai keunggulan DED-LB dibanding las TIG manual pada baja perkakas keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Las TIG manual memiliki <em>HAZ</em> lebar dan sangat bergantung keterampilan tangan (rawan retak &amp; distorsi)</li>
    <li>DED-LB memberi panas sangat terfokus sehingga zona terpengaruh panas (<em>HAZ</em>) sempit dan lebih seragam</li>
    <li>Dapat menggunakan serbuk paduan tahan aus yang lebih keras di permukaan tepi potong</li>
    <li>Suhu <em>preheat</em> moderat tetap disarankan untuk baja karbon/perkakas tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HAZ = <em>Heat-Affected Zone</em> [mm]; <em>hardfacing</em> = pelapisan keras tahan aus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Bersihkan permukaan cetakan dari sisa plastik/pelumas. 2) Gunakan DED-LB dengan <em>stepover</em> rapat dan daya stabil. 3) Poles atau <em>EDM/CNC</em> kembali ke kontur rongga asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tepi cetakan <em>die casting</em> yang aus selebar 4 mm dapat diperbaiki dengan DED-LB ber-<em>HAZ</em> &lt; 0,5 mm (jauh lebih sempit dibanding las TIG konvensional ~2–3 mm). Latihan: sebutkan satu keunggulan utama DED-LB dibanding las TIG manual untuk perbaikan cetakan presisi. (Kunci: <em>HAZ</em> jauh lebih sempit dan distorsi lebih kecil). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perlakuan panas pengerasan penuh baja perkakas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh aplikasi industri Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengelas baja perkakas keras tanpa <em>preheat</em> sehingga muncul retak tepat di batas <em>HAZ</em>.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus Ringkas: Perbaikan Bilah Turbin (Blade Tip Repair)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan perbaikan komponen superalloy mahal yang menuntut kontrol oksigen dan presisi tinggi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami alasan DED-LB sangat sesuai untuk memulihkan ujung bilah turbin yang tererosi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Erosi di ujung bilah memperbesar <em>tip clearance</em> dan menurunkan efisiensi turbin</li>
    <li>Pemulihan ujung bilah memakai serbuk <em>superalloy</em> (misal Inconel/Co-base) di dalam ruang ber-Argon</li>
    <li>Menuntut keselarasan koordinat sangat presisi agar mengikuti dinding tipis bilah</li>
    <li>Ditutup dengan pemeriksaan NDT ketat (PT/RT)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Tip clearance</em> = celah ujung bilah [mm]; <em>blade tip restoration</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pindai tiap bilah secara individual (tiap bilah bekas memiliki keausan sedikit berbeda!). 2) Sesuaikan jalur <em>toolpath</em> otomatis (<em>adaptive path</em>). 3) Verifikasi tidak ada retak mikro pasca-perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memulihkan ujung bilah setinggi 3 mm pada 60 bilah turbin hanya memakan biaya sebagian kecil dari harga satu set bilah <em>superalloy</em> baru. Latihan: mengapa pemindaian 3D per bilah penting sebelum deposisi perbaikan dimulai? (Kunci: karena profil aus tiap bilah bekas tidak seragam). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Kualifikasi penerbangan resmi tetap mengacu regulasi otoritas dirgantara.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5B dengan NDT Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu jalur <em>toolpath</em> kaku untuk semua bilah bekas yang tinggi ausnya berbeda-beda.</p>

  </details>

  <details>
  <summary><h3>E. Batas Teknis Kapan Komponen Tidak Layak Diperbaiki</h3></summary>

  <p><strong>Catatan:</strong> Menentukan secara objektif kapan perbaikan DED harus dihentikan dan diganti unit baru.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kriteria penolakan perbaikan berdasarkan retak dalam, kelelahan massal, dan rasio biaya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Retak telah menembus penampang inti struktural yang kritis</li>
    <li>Material dasar sudah mengalami degradasi termal/merambat (<em>creep</em>) merata di seluruh volume</li>
    <li>Biaya perbaikan DED + CNC + NDT melampaui ~60–70% harga komponen baru</li>
    <li>Utamakan keselamatan operasi bila riwayat beban komponen tidak jelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas ekonomi perbaikan (60–70% harga baru); <em>creep</em> = mulur suhu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung rasio Biaya Perbaikan / Harga Baru. 2) Verifikasi kondisi inti dengan UT/PT. 3) Bila melampaui batas ekonomi atau cacat struktural, rekomendasikan ganti baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros berharga Rp80 juta mengalami retak fatik dalam dan butuh biaya perbaikan Rp64 juta (80% harga baru!) — rekomendasi profesional adalah <strong>ganti baru</strong>. Latihan: bila harga baru Rp100 jt dan biaya perbaikan Rp50 jt (50%), apakah masih layak diperbaiki secara ekonomi (asumsi mutu inti baik)? (Kunci: ya, di bawah batas 60–70%). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup pembahasan <em>repair</em> menuju <em>cladding</em> di Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan perbaikan pada komponen kritis yang sudah retak tembus demi menghemat biaya sesaat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aplikasi Utama DED 2: Cladding, Hardfacing, dan Struktur Hibrida</h2></summary>

<p><strong>Catatan:</strong> Memanfaatkan DED untuk melapisi permukaan tahan aus/korosi serta membangun komponen besar hibrida.</p>

  <details>
  <summary><h3>A. Perbedaan Cladding vs Manufaktur Aditif 3D Menurut ASTM F3187</h3></summary>

  <p><strong>Catatan:</strong> Meluruskan definisi teknis antara pelapisan permukaan merata dan pembangunan geometri 3D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami catatan resmi ASTM F3187: <em>cladding</em> seragam tidak dikategorikan AM murni kecuali membentuk fitur 3D dari CAD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Laser cladding / hardfacing</em>: melapisi permukaan dengan 1–3 lapisan logam unggul (tahan aus, korosi, atau erosi)</li>
    <li>Memungkinkan penggunaan baja karbon murah di inti + paduan mahal (Stellite/Inconel) hanya di kulit luar!</li>
    <li>Wajib menjaga <em>dilution</em> rendah (<strong>5–15%</strong>) agar sifat pelapis tidak encer tercampur baja dasar</li>
    <li>Menurut ASTM F3187, pelapisan seragam disebut <em>surfacing</em>, namun peralatannya identik dengan DED</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Laser cladding</em>; <em>surfacing</em>; <em>dilution</em> rendah [5–15%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih material pelapis sesuai jenis keausan (abrasi, erosi, korosi). 2) Atur P dan m_f untuk menjaga <em>dilution</em> rendah. 3) Verifikasi ketebalan pelapis efektif pasca-bubut akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melapisi poros baja karbon dengan 2 mm Inconel 625 tahan korosi laut jauh lebih murah dibanding membuat seluruh poros 50 kg dari Inconel pejal. Latihan: berapa target rentang <em>dilution</em> ideal untuk pelapisan tahan korosi? (Kunci: 5–15%). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pelapisan semprot termal (<em>HVOF / thermal spray</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perhitungan <em>dilution</em> Bab 3B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai <em>heat input</em> terlalu tinggi saat <em>cladding</em> hingga <em>dilution</em> melonjak 40% dan lapisan kehilangan ketahanan korosi.</p>

  </details>

  <details>
  <summary><h3>B. Hardfacing Tahan Aus pada Komponen Tambang dan Perminyakan</h3></summary>

  <p><strong>Catatan:</strong> Mengenali peran <em>metal matrix composite</em> (MMC) seperti karbida tungsten (WC) dalam matriks nikel/kobalt.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan <em>laser cladding</em> dibanding pengelasan manual untuk pelapis tahan abrasi ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Powder-fed DED</em> dapat mencampur partikel keras (WC) ke dalam matriks logam ulet secara presisi</li>
    <li>Panas laser terkontrol mencegah partikel karbida larut berlebihan menjadi rapuh</li>
    <li>Umur pakai komponen bor, <em>valve seat</em>, dan <em>screw conveyor</em> dapat meningkat 2–4 kali lipat</li>
    <li>Hati-hati risiko retak bila lapisan terlalu tebal sekaligus pada substrat keras</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MMC = Metal Matrix Composite; WC = tungsten carbide; <em>abrasive wear</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan <em>heat input</em> cukup rendah agar partikel karbida tetap utuh tersebar merata. 2) Gunakan <em>preheat</em> bila substrat peka retak. 3) Lakukan uji kekerasan (HRC/HV) pasca-deposisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>valve seat</em> yang dilapisi paduan keras bertahan 24 bulan operasi dibanding 8 bulan tanpa pelapis (umur pakai 3,0× lebih lama!). Latihan: jika umur komponen naik dari 6 bulan ke 18 bulan, berapa kali lipat peningkatan umurnya? (Kunci: 3,0×). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia komposisi paduan karbida lengkap dibahas di bidang Material.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aplikasi DED sektor berat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan daya laser berlebih hingga partikel karbida terbakar habis menjadi fasa getas.</p>

  </details>

  <details>
  <summary><h3>C. Material Bergradasi Fungsional (Functionally Graded Materials — FGM)</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan dua pengumpan serbuk (<em>dual powder feeder</em>) untuk mengubah komposisi paduan lapis demi lapis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan konsep transisi bertahap antara dua logam berbeda guna mengurangi retak antarmuka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sambungan langsung dua logam tak sejenis kerap retak karena perbedaan koefisien muai termal (CTE)</li>
    <li>Dengan dua <em>hopper</em> serbuk, komposisi digeser bertahap (misal 100% A → 75/25 → 50/50 → 25/75 → 100% B)</li>
    <li>Menurunkan lonjakan tegangan termal di bidang batas</li>
    <li>Masih banyak dipakai pada riset, dirgantara, dan cetakan suhu ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FGM = Functionally Graded Material; CTE = koefisien muai termal [10^-6/K]; <em>dual feeder</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi tidak terbentuk fasa intermetalik rapuh di komposisi tengah (cek diagram fasa!). 2) Rencanakan perubahan laju umpan dua <em>feeder</em> per lapisan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: transisi bertahap 5 lapisan (perubahan 25% tiap langkah) menyebarkan tegangan muai termal dibanding lonjakan mendadak 100% dalam 1 lapisan. Latihan: bila rasio berubah 20% per lapisan dari A ke B (0%→20%→40%→60%→80%→100%), berapa jumlah lapisan transisinya? (Kunci: 5 langkah perubahan / 6 level). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram fasa biner/terner penuh berada pada bidang Material dan Metalurgi.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan unik <em>powder DED</em> dibanding kawat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur dua logam sembarangan tanpa memeriksa risiko terbentuknya fasa intermetalik getas.</p>

  </details>

  <details>
  <summary><h3>D. Sel Hibrida DED + CNC (All-in-One Hybrid Machine)</h3></summary>

  <p><strong>Catatan:</strong> Menggabungkan proses penumbuhan logam dan pemesinan presisi dalam satu kali pencekaman (<em>single setup</em>).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan bergantian <em>deposit → finish</em> untuk mengakses fitur dalam sebelum tertutup.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan besar: permukaan rongga dalam dapat diratakan dengan CNC <em>sebelum</em> bagian atasnya ditutup deposisi baru</li>
    <li>Menghilangkan kesalahan <em>re-clamping</em> antar-mesin terpisah</li>
    <li>Tantangan: manajemen pemisahan cairan pendingin (<em>coolant</em>) dan serbuk kering di dalam satu ruang kerja</li>
    <li>Biaya investasi mesin tinggi namun sangat cepat untuk komponen kompleks bernilai tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Hybrid DED+CNC</em>; <em>single setup</em>; <em>coolant-powder contamination</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Rencanakan titik pergantian antara mode DED dan mode CNC di <em>CAM</em>. 2) Gunakan <em>dry machining</em> atau semprotan pembersih tuntas sebelum kembali ke mode deposisi laser.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saluran dalam yang tidak mungkin dijangkau pahat CNC setelah tertutup dapat dibubut halus saat tinggi masih 40 mm, lalu dilanjutkan deposisi DED hingga 100 mm. Latihan: sebutkan satu tantangan operasional utama dalam mesin gabungan DED + CNC. (Kunci: menjaga serbuk kering bebas kontaminasi cairan pendingin CNC). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup panduan operasional satu merek mesin hibrida spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4B dan Bab 4D.</p>

  <h4>Kesalahan umum</h4>
  <p>Kembali menembakkan laser deposisi di atas permukaan yang masih basah oleh <em>cutting fluid</em>.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Aplikasi WAAM untuk Struktur Baja Raksasa</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan peluang WAAM dalam membuat baling-baling kapal, node jembatan, dan bejana tekanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi batas ukuran dan keunggulan waktu tunggu WAAM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen skala meter (100 mm hingga 6 m+) dicetak dengan robot las kawat berkecepatan 2–15 kg/jam</li>
    <li>Limbah material turun drastis (~5–10%) dibanding pemesinan blok pejal (~70–90% limbah beram!)</li>
    <li>Wajib pemesinan akhir pada bidang kontak dan uji NDT untuk porositas/retak</li>
    <li>Sangat menjanjikan untuk suku cadang maritim/energi <em>on-demand</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>WAAM = Wire Arc Additive Manufacturing; limbah material 5–10% vs 70–90% CNC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah ukuran part melebihi ruang kerja PBF (umumnya &lt; 400–500 mm). 2) Gunakan WAAM + CNC untuk komponen besar bervolume rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: node struktural baja seberat 120 kg hanya menghasilkan ~10 kg limbah material di WAAM (8,3%) dibanding pemotongan blok pejal yang bisa membuang 250 kg beram! Latihan: hitung rasio limbah jika 10 kg terbuang dari 100 kg total kawat yang dipakai. (Kunci: 10%). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh blok DED (Bab 2–6) dan membuka blok Binder Jetting (Bab 7–14).</p>

  <h4>Keterkaitan</h4>
  <p>Transisi langsung ke Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung akurasi permukaan WAAM tanpa memperhitungkan kebutuhan <em>finish machining</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Prinsip Kerja Binder Jetting (BJT) untuk Logam, Keramik, &amp; Pasir</h2></summary>

<p><strong>Catatan:</strong> Memahami proses manufaktur aditif tanpa peleburan di ruang cetak yang membuka jalan bagi produksi massal.</p>

  <details>
  <summary><h3>A. Mekanisme Cetak Binder Jetting: Inkjet di Atas Powder Bed</h3></summary>

  <p><strong>Catatan:</strong> Mengenal rantai kerja cetak dingin (<em>room temperature</em>) yang memisahkan tahap pembentukan geometri dari tahap pemadatan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan siklus empat langkah per lapisan pada mesin BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) <em>Spreading</em>: <em>roller/recoater</em> meratakan lapisan tipis serbuk (t = 30–100 μm logam, lebih tebal untuk pasir)</li>
    <li>2) <em>Jetting</em>: <em>printhead inkjet</em> meneteskan pengikat cair (<em>liquid binder</em>) tepat pada penampang 2D</li>
    <li>3) <em>Drying/heating</em>: lampu inframerah mengeringkan sebagian pelarut agar <em>green layer</em> stabil</li>
    <li>4) Turunkan platform satu langkah t dan ulangi hingga seluruh <em>build box</em> penuh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BJT = Binder Jetting; <em>binder saturation</em> = persen rongga pori terisi pengikat [%]; <em>green layer</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan <em>printhead nozzle</em> tidak tersumbat (<em>nozzle check</em> sebelum cetak). 2) Atur <em>binder saturation</em> agar ikatan kuat tanpa merembes (<em>bleeding</em>) ke luar batas geometri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mesin BJT mampu menyapu satu pelat lebar 400 mm dalam beberapa detik karena ribuan <em>nozzle inkjet</em> bekerja serentak — menghasilkan puluhan hingga ratusan part dalam satu <em>build box</em> tanpa <em>support</em>! Latihan: sebutkan perbedaan paling mendasar antara BJT dan PBF (SLM) dalam menyatukan serbuk. (Kunci: BJT memakai pengikat cair pada suhu rendah lalu disinter terpisah, SLM melebur langsung dengan laser). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Fisika reologi tetesan <em>inkjet</em> mendalam berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk bagi seluruh blok BJT (Bab 7–14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap BJT dapat menghasilkan komponen padat akhir tanpa melalui tungku <em>sintering</em>.</p>

  </details>

  <details>
  <summary><h3>B. Binder Jetting Logam vs Keramik vs Pasir Cetak (Sand Casting)</h3></summary>

  <p><strong>Catatan:</strong> Membedakan tujuan, ukuran serbuk, dan tahap pasca-cetak ketiga varian material utama BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih varian BJT yang tepat sesuai kebutuhan industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><strong>Logam</strong> (misal SS316L, 17-4PH, IN625): serbuk halus (~5–25 μm <em>MIM-grade</em>), wajib <em>debinding &amp; sintering</em> hingga padat &gt; 95–99%</li>
    <li><strong>Keramik</strong> (misal Al2O3, SiC): bentuk kompleks berpori/padat; <em>sintering</em> keramik mendalam merujuk rumpun <strong>Polimer, Keramik, dan Komposit</strong></li>
    <li><strong>Pasir cetak</strong> (<em>silica/chromite sand</em>): untuk <strong>cetakan cor &amp; inti (<em>core</em>)</strong> besar; tidak disinter, langsung dipakai menuang logam cair (tidak mengulang desain pola cor <strong>Buku 32</strong>!)</li>
    <li>Ketiganya berbagi keunggulan bebas <em>support</em> dan kebebasan <em>nesting</em> 3D</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>MIM-grade powder</em> = serbuk halus ~5–25 μm; <em>sand core</em> = inti cetakan pasir cor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan material utama. 2) Untuk logam, siapkan kapasitas tungku <em>sintering</em>. 3) Untuk cetakan pasir, koordinasikan ukuran inti dengan tim pengecoran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembuatan inti pasir (<em>sand core</em>) rumit untuk blok mesin otomotif dengan BJT memangkas waktu pembuatan dari 6 minggu (<em>tooling</em> kotak inti) menjadi 3 hari cetak langsung! Latihan: varian BJT mana yang <strong>tidak</strong> memerlukan tahap <em>sintering</em> tungku suhu tinggi pasca-cetak? (Kunci: BJT pasir cetak). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering; ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain pola pengecoran berada di <strong>Buku 32</strong>; teori keramik berada di rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran cakupan BJT di Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan resep serbuk kasar SLM (15–45 μm) ke BJT logam tanpa mengecek apakah mampu tersinter padat.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa Binder Jetting Logam Cocok untuk Produksi Volume Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan keuntungan ekonomi BJT dibanding SLM saat jumlah komponen meningkat ke ratusan atau ribuan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan <em>printhead</em> + <em>batch sintering</em> terhadap pemindaian titik laser tunggal SLM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tidak ada laser yang harus menyusuri seluruh luas penampang titik demi titik</li>
    <li><em>Build box</em> dapat ditumpuk penuh secara 3D (karena <strong>tanpa <em>support</strong></em> logam)</li>
    <li>Satu tungku <em>sintering</em> besar dapat memproses ratusan part sekaligus dalam satu siklus</li>
    <li>Sangat bersaing melawan proses MIM (<em>Metal Injection Molding</em>) pada volume kecil–menengah (tanpa biaya cetakan!)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MIM = Metal Injection Molding; <em>3D nesting</em>; <em>batch sintering</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi volume produksi tahunan (puluhan vs ribuan unit). 2) Perhitungkan biaya tetap tungku <em>sintering</em> dibagi jumlah komponen dalam satu <em>batch</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam satu <em>build box</em> BJT dapat dimuat 200 komponen kecil sekaligus, menurunkan biaya per part menjadi mendekati seperlima biaya cetak SLM untuk geometri seragam. Latihan: sebutkan dua alasan mengapa BJT mampu mencetak jauh lebih banyak unit per jam dibanding SLM. (Kunci: <em>printhead</em> bekerja paralel dan komponen bisa ditumpuk 3D tanpa <em>support</em>). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan investasi pabrik MIM penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar analisis biaya Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan BJT hanya untuk mencetak 1 komponen besar kritis dirgantara bervolume 1 unit.</p>

  </details>

  <details>
  <summary><h3>D. Peran Karakteristik Serbuk dan Packing Density pada BJT</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa kepadatan hamparan awal menentukan besar kecilnya penyusutan <em>sintering</em>.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaitkan <em>green density</em> dengan target densitas akhir dan deformasi benda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk BJT logam umumnya lebih halus (MIM-grade) agar energi permukaan tinggi mempercepat <em>sintering</em></li>
    <li>Makin tinggi <em>packing density</em> awal di hamparan (misal 55–60%), makin kecil penyusutan yang dibutuhkan menuju padat</li>
    <li>Serbuk bimodal (campuran halus + sedikit lebih kasar) kadang dipakai untuk mengisi rongga antar-partikel</li>
    <li>Rujukan karakterisasi serbuk: ISO/ASTM 52907:2019</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Green density</em> = fraksi padat part sebelum <em>sintering</em> [%]; <em>bimodal powder</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Verifikasi PSD dan <em>tap density</em> serbuk sesuai spesifikasi mesin BJT. 2) Jaga ruang penyimpanan kering karena serbuk halus sangat mudah menggumpal oleh lembap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila <em>green density</em> hanya 50% dan target padat akhir 98%, maka penyusutan volume sangat besar (~1 - 50/98 = 49% volume, atau ~20% linear!). Latihan: jika <em>green density</em> naik menjadi 60% menuju target 98%, berapa persen penyusutan volume teoritisnya? (Kunci: 1 - 60/98 ≈ 38,8%). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering; ISO/ASTM 52907:2019 / 52928, Powder characterization &amp; lifecycle control).</p>

  <h4>Batas Cakupan</h4>
  <p>Produksi serbuk MIM-grade berada di rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat serbuk ke penyusutan <em>sintering</em> Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai serbuk terlalu kasar yang menghasilkan komponen tetap berpori parah meski sudah disinter lama.</p>

  </details>

  <details>
  <summary><h3>E. Interaksi Pengikat–Serbuk (Wetting &amp; Binder Saturation)</h3></summary>

  <p><strong>Catatan:</strong> Memastikan pengikat cair menembus lapisan dengan pas sehingga ikatan kuat dan tepi tajam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola keseimbangan <em>binder saturation</em> antara terlalu kering (rapuh) dan terlalu basah (bleeding).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Saturation</em> terlalu rendah (&lt; 50%): ikatan antar-butir lemah, <em>green part</em> hancur saat <em>depowdering</em></li>
    <li><em>Saturation</em> terlalu tinggi (&gt; 100%): cairan meluber ke serbuk sekitar (<em>bleeding</em>), dimensi membengkak dan sudut tumpul</li>
    <li>Pengeringan (<em>drying</em>) antar-lapisan penting untuk menjaga keseimbangan uap pelarut</li>
    <li>Kelebihan pengikat juga meninggalkan residu karbon yang mengganggu saat <em>debinding/sintering</em></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Binder saturation</em> [%]; <em>bleeding</em> = rembesan cairan; <em>carbon pickup</em> = sisa karbon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Jalankan uji cetak balok mini (<em>green strength bar</em>) pada 3 tingkat saturasi berbeda. 2) Pilih nilai terendah yang tetap memberi kekuatan <em>handling</em> aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada <em>build</em> uji, saturasi 55% mudah retak saat disikat, 95% menghasilkan tepi mengembang +0,3 mm, sedangkan 75% memberi tepi tajam dan cukup kuat diangkat. Latihan: sebutkan dua akibat buruk jika <em>binder saturation</em> disetel terlalu tinggi. (Kunci: <em>bleeding</em>/kehilangan akurasi dimensi dan sisa karbon berlebih). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia polimer pengikat berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kualitas <em>green part</em> untuk Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan saturasi pengikat setinggi mungkin semata agar <em>green part</em> terasa keras.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penanganan Green Part, Curing, Depowdering, dan Debinding</h2></summary>

<p><strong>Catatan:</strong> Mengawal fase paling rapuh pada rantai Binder Jetting sebelum part masuk ke suhu <em>sintering</em>.</p>

  <details>
  <summary><h3>A. Tahap Curing: Menguatkan Ikatan Green Part Sebelum Digali</h3></summary>

  <p><strong>Catatan:</strong> Mengeraskan pengikat di dalam <em>build box</em> agar komponen tahan disentuh saat penggalian serbuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan proses pemanasan rendah (<em>curing</em>) yang merata di seluruh volume <em>build box</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu <em>curing</em> tipikal berkisar ~180–220°C (tergantung jenis pengikat polimer) selama beberapa jam</li>
    <li>Panas harus menembus sampai inti <em>build box</em> agar bagian tengah sama kuatnya dengan tepi luar</li>
    <li>Jika <em>curing</em> kurang lama, komponen bagian dalam mudah patah saat <em>depowdering</em></li>
    <li>Dinginkan ruang <em>box</em> perlahan sebelum dibuka agar tidak timbul retak termal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Curing</em> = pengerasan termal pengikat [°C]; <em>green strength</em> [MPa].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Atur suhu dan waktu <em>curing</em> sesuai manual sistem pengikat + ukuran <em>build box</em>. 2) Pastikan sensor suhu <em>oven</em> terkalibrasi merata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>build box</em> besar 300×300×200 mm membutuhkan waktu <em>curing</em> lebih lama (misal 6 jam) dibanding <em>box</em> kecil (2 jam) agar panas konduksi mencapai tengah hamparan serbuk. Latihan: mengapa komponen di tengah <em>build box</em> lebih rawan rapuh bila waktu <em>curing</em> terlalu singkat? (Kunci: serbuk bersifat isolator panas sehingga inti paling lambat mencapai suhu <em>curing</em>). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kimia <em>cross-linking</em> resin pengikat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kekuatan mekanis untuk <em>depowdering</em> Bab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggali <em>build box</em> sebelum suhu dan durasi <em>curing</em> tercapai penuh.</p>

  </details>

  <details>
  <summary><h3>B. Depowdering Halus pada Komponen Green yang Rapuh</h3></summary>

  <p><strong>Catatan:</strong> Membersihkan serbuk lepas tanpa mematahkan fitur tipis atau ujung komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan teknik kuas lembut, hembusan udara sangat pelan, dan penyedotan terkendali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Berbeda dari SLM, <em>green part</em> BJT bisa patah hanya karena jatuh dari ketinggian beberapa sentimeter</li>
    <li>Gunakan kuas halus, <em>air knife</em> bertekanan rendah, dan tatakan berbusa empuk</li>
    <li>Pastikan lubang <em>escape hole</em> pada komponen berongga bersih tuntas sebelum masuk tungku</li>
    <li>Saring kembali serbuk lepas untuk dipakai ulang (jaga kadar lembap rendah)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Soft depowdering</em>; <em>handling tray</em>; <em>escape hole</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Gali serbuk lapis demi lapis dari atas dengan hati-hati. 2) Bersihkan sudut sempit dengan sikat halus. 3) Pindahkan langsung ke nampan (<em>sinter tray</em>) khusus menggunakan penjepit berlapis lunak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tim menurunkan tingkat kerusakan <em>green part</em> (<em>breakage rate</em>) dari 12% menjadi 2% hanya dengan beralih ke meja <em>depowdering</em> berbusa dan prosedur hembus tekanan rendah. Latihan: bila 196 dari 200 part utuh pasca-<em>depowdering</em>, berapa % tingkat keberhasilannya? (Kunci: 98%). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Keselamatan debu logam mengikuti prinsip Kelas D yang sama dengan Bab 5E.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8A ke <em>debinding</em> Bab 8C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membersihkan komponen <em>green</em> BJT dengan <em>bead blasting</em> tekanan tinggi (langsung hancur!).</p>

  </details>

  <details>
  <summary><h3>C. Proses Debinding: Mengeluarkan Pengikat Menjadi Brown Part</h3></summary>

  <p><strong>Catatan:</strong> Membakar atau menguraikan polimer pengikat secara perlahan agar komponen tidak melepuh atau retak.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengelola laju kenaikan suhu lambat (<em>ramp rate</em>) dan aliran gas pembawa uap pengikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Umumnya dijalankan sebagai bagian awal di dalam tungku <em>sintering</em> (<em>thermal debinding</em>)</li>
    <li>Kenaikan suhu terlalu cepat membuat gas pengikat memuai mendadak → timbul gelembung (<em>blistering</em>), retak, atau ledakan mikro!</li>
    <li>Pasca-<em>debinding</em>, komponen berada di status <strong><em>brown part</strong></em> — sangat rapuh dan berpori terbuka</li>
    <li>Pastikan ventilasi gas buang tungku lancar dan terkendali</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Thermal debinding</em>; <em>ramp rate</em> [°C/menit]; <em>brown part</em> = part tanpa pengikat sebelum tersinter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Terapkan <em>ramp rate</em> sangat lambat (sering 0,5–2°C/menit) melewati rentang suhu penguraian pengikat (misal 200–500°C). 2) Tahan (<em>dwell</em>) agar gas pengikat keluar tuntas. 3) Baru lanjut naik ke suhu <em>sintering</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian dinding tebal 20 mm membutuhkan waktu <em>dwell debinding</em> lebih lama dibanding dinding 3 mm agar uap gas dari inti sempat berdifusi keluar lewat pori terbuka. Latihan: apa cacat yang muncul bila laju kenaikan suhu saat <em>debinding</em> terlalu cepat? (Kunci: <em>blistering</em>/gelembung atau retak). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Kimia <em>solvent/catalytic debinding</em> lanjutan dirujuk ke rumpun Metalurgi Serbuk.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan wajib menuju <em>sintering</em> Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanaskan komponen tebal langsung ke 1.300°C tanpa tahap <em>debinding</em> lambat.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Kualitas Permukaan dan Geometri Selama Transisi Brown</h3></summary>

  <p><strong>Catatan:</strong> Mencegah komponen berubah bentuk sebelum ikatan metalurgi permanen terbentuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih bahan nampan (<em>setter</em>) dan penopang <em>sintering</em> yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat bertransisi ke <em>brown part</em>, gesekan dengan alas nampan menahan penyusutan sehingga bagian bawah bisa melengkung atau retak (<em>drag crack</em>)</li>
    <li>Gunakan <em>setter plate</em> keramik datar dan pelapis pemisah (<em>release coating</em> tipis) agar komponen mudah meluncur saat menyusut</li>
    <li>Untuk <em>overhang</em> ekstrem yang berat, gunakan <em>ceramic support/setter</em> cetak khusus</li>
    <li>Jangan menumpuk <em>brown part</em> bertingkat tanpa sekat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Setter plate</em> = tatakan tahan panas; <em>drag crack</em> = retak akibat gesekan alas saat menyusut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pilih alas keramik kompatibel yang tidak bereaksi dengan logam pada suhu tinggi. 2) Ratakan posisi part agar pusat massa stabil. 3) Sisakan ruang susut antar-part di atas nampan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bagian panjang 120 mm yang menyusut 18% akan menggeser kedua ujungnya masing-masing ~10,8 mm ke arah tengah — alas licin mencegah ujung tersangkut dan retak! Latihan: hitung total selisih panjang jika benda 150 mm menyusut 20%. (Kunci: 30 mm; tiap ujung bergeser 15 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori keramik <em>setter</em> mendalam berada di rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kesiapan masuk tungku <em>sintering</em> Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan komponen <em>brown</em> langsung di atas nampan baja kasar yang ikut menempel saat disinter.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Cek Kesiapan Masuk Tungku Sintering</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh komponen <em>green</em> telah siap melewati transformasi suhu tinggi tanpa gagal massal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan ceklis 5 poin pra-<em>sintering</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>1) Seluruh <em>green part</em> lulus inspeksi visual bebas retak <em>handling</em></li>
    <li>2) Lubang <em>escape</em> bersih bebas sisa serbuk lepas</li>
    <li>3) Jarak antar-part di atas <em>setter</em> cukup &amp; stabil</li>
    <li>4) Resep <em>debinding + sintering</em> sesuai paduan dan tebal dinding maksimum</li>
    <li>5) Atmosfer gas tungku (<em>Argon/Hidrogen/Vakum</em>) terverifikasi cukup</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ceklis pra-<em>sintering</em>; atmosfer tungku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Timbang beberapa part sampel sebelum masuk tungku untuk perhitungan penyusutan massa/karbon. 2) Catat posisi tiap part di peta nampan (<em>furnace map</em>). 3) Jalankan siklus pemanasan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memetakan posisi 40 komponen pada <em>furnace map</em> membantu mendeteksi apakah sudut belakang tungku memiliki suhu sedikit lebih rendah bila muncul variasi densitas. Latihan: mengapa mencatat posisi tiap part di dalam tungku sangat membantu saat investigasi mutu? (Kunci: untuk mendeteksi ketidakmerataan suhu lokal di dalam tungku). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup tahap <em>green/brown</em> menuju <em>sintering</em> &amp; kompensasi penyusutan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi tungku <em>sintering</em> penuh tanpa jarak dan tanpa peta penempatan komponen.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sintering Pasca-Cetak dan Kompensasi Penyusutan (Shrinkage)</h2></summary>

<p><strong>Catatan:</strong> Memahami perubahan dimensi 15–20% pada Binder Jetting serta cara mengompensasinya agar ukuran akhir tepat.</p>

  <details>
  <summary><h3>A. Mekanisme Sintering (Sekilas): Difusi Menutup Pori</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bagaimana partikel logam menyatu menjadi padat tanpa meleleh penuh menjadi cairan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali perubahan struktur dan densitas selama <em>sintering</em> (ρ_rel dari ~55% menuju 95–99%).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Sintering</em> berlangsung di bawah titik leleh logam (umumnya ~75–90% suhu leleh absolut dalam Kelvin)</li>
    <li>Atom berdifusi membentuk leher (<em>necking</em>) antar-partikel, lalu mengecilkan dan menutup pori</li>
    <li>Target densitas akhir BJT logam umumnya <strong>95–99%</strong> (<em>as-sintered</em>); untuk &gt; 99,5% sering dilanjutkan <strong>HIP</strong></li>
    <li>Batas tegas: teori termodinamika <em>sintering</em> keramik → rumpun <strong>Polimer/Keramik/Komposit</strong>; logam → <strong>Metalurgi Serbuk</strong></li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>T_sinter ≈ 0,75–0,90 × T_m (K); <em>necking</em> = penyambungan leher antar-partikel; ρ_rel [%].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan <em>sintering</em> dilakukan pada atmosfer tepat (Argon/Hidrogen/Vakum) untuk mencegah oksidasi serbuk halus. 2) Ukur densitas Archimedes pada kupon <em>witness</em> setelah dingin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: baja tahan karat SS316L memiliki titik leleh ~1.400°C (1.673 K); suhu <em>sintering</em> umum berada di kisaran 1.350–1.380°C (~0,97–0,99 T_m pada skala Kelvin untuk densifikasi cepat). Latihan: mengapa atmosfer udara biasa tidak boleh dipakai saat <em>sintering</em> baja/titanium BJT? (Kunci: oksidasi hebat menghalangi ikatan difusi antar-partikel). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Metalurgi <em>sintering</em> mendalam berada pada rumpun Metalurgi Serbuk dan Material Maju.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari perhitungan penyusutan Bab 9B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan suhu <em>sintering</em> melampaui titik solidus terlalu jauh hingga komponen meleleh ambruk (<em>slumping</em>).</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Faktor Skala Kompensasi Penyusutan (Scaling Factor)</h3></summary>

  <p><strong>Catatan:</strong> Mengubah ukuran cetak <em>green</em> lebih besar dari CAD agar tepat menyusut ke ukuran target akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus kompensasi anisotropik S_i = L_green / L_sintered = 1 / (1 - s_i) pada sumbu X, Y, Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusutan linier BJT logam lazim berkisar <strong>15–20%</strong> (s ≈ 0,15–0,20)</li>
    <li>Rumus kompensasi tepat: <strong>Scale Factor = 1 / (1 - s)</strong> (bukan 1 + s!)</li>
    <li>Penyusutan sering <strong>anisotropik</strong>: sumbu <strong>Z</strong> biasanya menyusut <strong>1–3% lebih besar</strong> daripada X dan Y akibat gravitasi dan arah <em>spreading</em></li>
    <li>Nilai s_x, s_y, s_z diperoleh dari pencetakan kupon kalibrasi di tungku aktual</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>s_i = fraksi penyusutan linear sumbu i [desimal]; SF_i = faktor skala CAD = 1 / (1 - s_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Cetak kupon kalibrasi (misal balok 30×30×30 mm) dan ukur akurat sebelum (L_g) dan sesudah (L_s) <em>sintering</em>. 2) Hitung s_i = (L_g - L_s) / L_g. 3) Terapkan SF_i = 1 / (1 - s_i) di perangkat lunak <em>prep</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika penyusutan terukur s = 0,20 (20%), faktor skala yang benar adalah SF = 1 / (1 - 0,20) = 1,250 (bukan 1,20!). Cek: 100 × 1,25 × (1 - 0,20) = 100,0 mm! (Jika memakai 1,20, hasilnya cuma 96 mm!). Latihan: hitung SF untuk penyusutan linear s = 0,18. (Kunci: 1 / 0,82 ≈ 1,2195). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Model simulasi <em>sintering</em> elemen hingga (FEA) penuh di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat menentukan ketepatan dimensi akhir komponen BJT di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus salah SF = 1 + s sehingga ukuran akhir komponen meleset beberapa persen terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Faktor Penyebab Distorsi Saat Sintering (Gravitasi &amp; Gesekan)</h3></summary>

  <p><strong>Catatan:</strong> Mengenali mengapa bagian panjang tipis atau <em>overhang</em> dapat melendut (<em>sagging</em>) saat suhu mendekati titik leleh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan desain tulang pengaku dan penopang <em>setter</em> untuk menahan gaya gravitasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada suhu <em>sintering</em>, kekuatan logam sangat rendah sehingga berat sendiri dapat membuat <em>overhang</em> melendut</li>
    <li>Gesekan antara dasar part dan <em>setter</em> menyebabkan bagian bawah menyusut lebih lambat (<em>elephant's foot</em>)</li>
    <li>Perbedaan tebal dinding ekstrem memicu laju pemanasan dan penyusutan tidak seragam</li>
    <li>Simulasi <em>sintering</em> atau <em>trial build</em> membantu melakukan <em>pre-distortion</em> pada model CAD</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Sagging</em> = lendutan akibat gravitasi; <em>elephant's foot</em> = pelebaran dasar akibat gesekan alas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Usahakan ketebalan dinding seragam pada desain BJT. 2) Tambahkan <em>setter</em> di bawah jembatan panjang. 3) Evaluasi <em>pre-compensation</em> geometri setelah satu kali <em>trial</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>bridge</em> tanpa penopang sepanjang 40 mm melendut 1,5 mm pada suhu <em>sintering</em> 1.360°C; menambahkan penopang keramik sementara menghilangkan lendutan tersebut. Latihan: sebutkan dua penyebab utama distorsi komponen logam saat berada di dalam tungku <em>sintering</em>. (Kunci: gravitasi/<em>sagging</em> dan gesekan dengan alas <em>setter</em>). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perangkat lunak simulasi <em>sintering</em> komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar DfAM khusus BJT di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan komponen berbentuk huruf L tipis panjang keluar lurus sempurna tanpa penopang <em>setter</em>.</p>

  </details>

  <details>
  <summary><h3>D. Infiltrasi Perunggu dan HIP sebagai Opsi Pemadatan Tambahan</h3></summary>

  <p><strong>Catatan:</strong> Mengenal dua jalur tambahan bila densitas <em>as-sintered</em> belum cukup tinggi untuk aplikasi tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan infiltrasi logam titik leleh rendah (misal perunggu) dari HIP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li><em>Infiltration</em> (klasik pada 420SS + Bronze): mengisi sisa pori terbuka dengan perunggu cair (~60/40) — sangat stabil dimensinya (shrinkage sangat kecil!)</li>
    <li>HIP (<em>Hot Isostatic Pressing</em>): menutup sisa pori tertutup pasca-<em>sintering</em> (bila densitas <em>as-sintered</em> sudah &gt; 92–95%!) hingga mendekati 99,9%+</li>
    <li>Biaya HIP menambah beban harga per part sehingga hanya dipilih untuk kebutuhan beban lelah kritis</li>
    <li>Rincian metalurgi HIP berada di bidang Material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Infiltration</em> = pengisian pori dengan logam cair lain; <em>closed porosity</em> = pori tertutup syarat HIP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Pastikan pori sudah tertutup (ρ_rel &gt; 92–95%) sebelum mengirim part BJT ke HIP. 2) Pilih <em>bronze infiltration</em> bila fokus utama stabilitas dimensi dan ketahanan aus cetakan murah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen BJT SS316L <em>as-sintered</em> mencapai densitas 97% (pori sudah tertutup); siklus HIP menaikkan densitas ke ~99,8% dan mendongkrak kekuatan lelah secara signifikan. Latihan: mengapa komponen berdensitas 85% (pori masih terbuka ke permukaan) belum efektif diproses HIP tanpa pembungkus? (Kunci: gas Argon bertekanan masuk ke pori terbuka sehingga tidak menekan rongga dari luar). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Rincian suhu/tekanan HIP lengkap berada pada rumpun Perlakuan Panas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi pasca-cetak Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim <em>brown part</em> atau part sangat berpori langsung ke fasilitas HIP.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Penyusutan dan Toleransi Tipikal Binder Jetting Logam</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan ekspektasi realistis akurasi dimensi bagi desainer dan pembeli.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan toleransi BJT <em>as-sintered</em> dengan SLM dan CNC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Toleransi tipikal BJT <em>as-sintered</em>: sekitar <strong>±0,5–1,0%</strong> dimensi (pada ukuran besar bisa lebih lebar tanpa simulasi/kalibrasi ketat)</li>
    <li>Untuk toleransi presisi (±0,02–0,05 mm), tetap wajib tambahkan <em>machining allowance</em> untuk CNC akhir</li>
    <li>Kekasaran <em>as-sintered</em> sering lebih halus dibanding SLM (Ra ≈ 4–8 μm) karena memakai serbuk halus</li>
    <li>Kalibrasi faktor skala rutin saat ganti lot serbuk menjaga konsistensi dimensi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi ±0,5–1,0%; Ra ≈ 4–8 μm.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1) Evaluasi apakah fitur fungsional muat di toleransi ±0,5–1%. 2) Beri <em>allowance</em> CNC khusus pada lubang pasak dan dudukan <em>bearing</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada komponen 100 mm dengan toleransi BJT ±0,5%, deviasi wajar adalah <strong>±0,50 mm</strong> (jauh lebih lebar dari SLM ±0,15 mm). Latihan: hitung rentang ukuran akhir yang wajar untuk panjang nominal 80 mm dengan toleransi ±1,0%. (Kunci: 79,2–80,8 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok sintering menuju desain BJT Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengantar pembaca ke Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis toleransi ketat ±0,02 mm pada gambar komponen BJT <em>as-sintered</em> tanpa rencana <em>finish machining</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Desain untuk Binder Jetting (DfAM BJT)</h2></summary>

<p><strong>Catatan:</strong> Menjabarkan aturan ketebalan dinding, keseragaman massa, lubang pembuang serbuk, kestabilan berdiri, dan penyangga setter pada BJT.</p>

  <details>
  <summary><h3>A. Ketebalan Dinding Minimum dan Keseragaman Penampang</h3></summary>

  <p><strong>Catatan:</strong> Mencegah patah hijau dan retak diferensial selama debinding/sintering.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ketebalan dinding minimum aman dan rasio transisi penampang pada komponen BJT logam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dinding logam BJT disarankan minimal 1,5–2,0 mm untuk fitur panjang</li>
    <li>Hindari dinding terlalu tebal (&gt;15–20 mm) agar debinding merata</li>
    <li>Rasio ketebalan maksimum terhadap minimum ideal &lt;= 3:1</li>
    <li>Lakukan shelling pada bos padat dengan transisi fillet mulus</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketebalan akhir t_w (mm); ketebalan hijau cetak t_g = t_w × k_X (mm); rasio R_t = t_max / t_min.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika R_t &gt; 3, lakukan shelling atau buat transisi tirus sepanjang l_t &gt;= 3 × (t_max - t_min).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bos t_max = 18 mm ke pelat t_min = 4 mm memiliki R_t = 4,5 (&gt;3). Setelah di-shell menjadi 10 mm, R_t = 2,5. Latihan: hitung panjang tirus minimum untuk sambungan 10 mm ke 4 mm. (Kunci: 18 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan dinding DED dibahas pada Bab 4; buku ini hanya mengatur BJT.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan faktor skala k_X dari Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin blok padat CNC langsung ke BJT tanpa shelling.</p>

  </details>

  <details>
  <summary><h3>B. Lubang Pembuang Serbuk (Escape Hole) dan Rongga Tertutup</h3></summary>

  <p><strong>Catatan:</strong> Memastikan serbuk tak terikat dapat dikeluarkan tuntas dari rongga dalam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang diameter dan posisi lubang pembuang serbuk untuk saluran internal komponen BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rongga tertutup memerangkap serbuk yang ikut tersinter padat</li>
    <li>Diameter lubang buang minimum BJT logam lazim 3–5 mm</li>
    <li>Gunakan minimal dua lubang berseberangan untuk aliran udara</li>
    <li>Sumbat las atau tutup ulir dipasang pasca-sinter bila perlu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter lubang buang akhir d_esc (mm); panjang jalur L_ch (mm); rasio aspek L_ch / d_esc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan L_ch / d_esc &lt;= 10 dan d_esc &gt;= 3 mm (atau &gt;= 5 mm bila ada belokan 90 derajat).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rongga sepanjang L_ch = 45 mm dengan satu belokan memakai d_esc = 5 mm (cetak 5 × 1,20 = 6,0 mm). Latihan: hitung ukuran cetak untuk L_ch = 70 mm lurus dengan batas rasio 10 dan k_X = 1,20. (Kunci: 8,4 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas saluran mikro penukar kalor PBF (Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung tahap depowdering pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang lubang buang 1,5 mm sepanjang 60 mm lalu berharap serbuk keluar bersih.</p>

  </details>

  <details>
  <summary><h3>C. Rasio Aspek Tinggi dan Kestabilan Komponen Hijau</h3></summary>

  <p><strong>Catatan:</strong> Mengendalikan risiko roboh dan creep komponen ramping selama pemindahan dan sintering.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi rasio tinggi-terhadap-alas untuk menentukan orientasi stabil di atas setter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Serbuk menopang selama cetak tetapi tidak saat depowdering dan sintering</li>
    <li>Rasio slenderness R_s = H / B menentukan stabilitas berdiri bebas</li>
    <li>Orientasikan komponen ramping secara horizontal bila R_s &gt; 5</li>
    <li>Tambahkan fillet pangkal pin minimal R &gt;= 1,0 mm</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi komponen H (mm); lebar alas tumpuan B (mm); rasio kestabilan R_s = H / B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas aman berdiri bebas selama sintering umumnya R_s &lt;= 4–5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder B = 8 mm, H = 48 mm memiliki R_s = 6,0 (&gt;5, berisiko miring/roboh). Solusi: baringkan di atas setter. Latihan: tentukan tinggi maksimum aman jika batas R_s = 4,5 dan B = 10 mm. (Kunci: 45 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis buckling elastis baja dingin merujuk pada mekanika bahan dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri hijau ke desain setter Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk komponen tinggi ramping vertikal demi menghemat luas rak tungku.</p>

  </details>

  <details>
  <summary><h3>D. Fitur Tumpuan Datar dan Pengendalian Gesekan Alas</h3></summary>

  <p><strong>Catatan:</strong> Meminimalkan slumping dan distorsi trapezoid pada kaki komponen tersinter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan kontak tumpuan komponen di atas pelat keramik setter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sisi paling datar diletakkan menghadap ke bawah saat sintering</li>
    <li>Pembagian beban merata menurunkan lekukan permukaan bawah</li>
    <li>Chamfer dasar 0,5–1,0 mm mengompensasi pelebaran kaki bawah</li>
    <li>Gunakan lapisan bubuk pemisah alumina/zirkonia sebagai pelumas kering</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berat komponen W = m × g (N); luas tumpuan datar A_base (m^2); tekanan kontak p_k = W / A_base (kPa).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan p_k serendah mungkin dan merata di seluruh kaki agar gesekan tidak memicu retak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: massa 1,2 kg (W = 11,77 N) di atas A_base = 0,0006 m^2 memberi p_k = 19,6 kPa. Latihan: hitung p_k bila luas dasar digandakan menjadi 0,0012 m^2. (Kunci: 9,8 kPa). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyangga leleh logam PBF (Buku 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menurunkan efek elephant foot yang dibahas pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpu komponen berat pada dua rusuk sempit hingga bengkok dan lengket di setter.</p>

  </details>

  <details>
  <summary><h3>E. Toleransi Fitur, Emboss, dan Celah Perakitan BJT</h3></summary>

  <p><strong>Catatan:</strong> Menetapkan panduan realistis untuk huruf timbul, celah rakit, dan allowance CNC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung toleransi as-sintered umum dan celah minimum dua komponen rakit BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Huruf emboss minimum: tinggi 5 mm, lebar garis 0,8 mm, kedalaman 0,5 mm</li>
    <li>Toleransi as-sintered umum: ±0,25 mm atau ±1% (mana lebih besar)</li>
    <li>Celah print-in-place tidak disarankan rapat karena potensi pengikatan sinter</li>
    <li>Beri allowance gerinda/CNC pada dudukan bearing dan ulir presisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Toleransi umum T_bjt = ±max(0,25 mm; 0,01 × L_t).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Celah nominal perakitan tanpa mesin akhir harus &gt;= 2 × |T_bjt|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua komponen L_t = 60 mm memiliki T_bjt = ±0,60 mm sehingga celah aman &gt;= 1,20 mm. Latihan: hitung T_bjt untuk fitur nominal 18 mm. (Kunci: ±0,25 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Toleransi cetakan pasir mengikuti standar pengecoran Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan inspeksi dimensi Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan suaian press-fit H7/p6 langsung as-sintered tanpa CNC akhir.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Aplikasi Utama Binder Jetting</h2></summary>

<p><strong>Catatan:</strong> Memetakan segmen logam volume tinggi, keramik kompleks, dan cetakan pasir cetak beserta batas tegas ke Buku 32.</p>

  <details>
  <summary><h3>A. Produksi Seri Komponen Logam Kecil-Menengah</h3></summary>

  <p><strong>Catatan:</strong> Menentukan titik manis ekonomi BJT dibanding MIM dan CNC.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung titik impas volume produksi komponen logam antara BJT dan MIM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume ideal BJT: ratusan hingga puluhan ribu unit tanpa biaya tooling cetakan</li>
    <li>Contoh komponen: tuas presisi, rumah sensor, nosel, bracket otomotif</li>
    <li>Unggul saat desain masih sering berubah antar-versi</li>
    <li>Meringkas rantai pasok suku cadang seri kecil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya perkakas MIM C_tool (USD); biaya variabel MIM c_v,MIM; biaya variabel BJT c_v,BJT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Titik impas volume: N_BE = C_tool / (c_v,BJT - c_v,MIM).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_tool = USD 45.000, c_v,MIM = USD 6, c_v,BJT = USD 18 memberi N_BE = 3.750 unit. Latihan: hitung N_BE bila c_v,BJT turun menjadi USD 15. (Kunci: 5.000 unit). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan biaya penuh lintas DED dan PBF ada di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan perhitungan batch tungku Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih BJT untuk pelat stamping sederhana berjumlah 100.000 unit/tahun.</p>

  </details>

  <details>
  <summary><h3>B. Komponen Keramik Kompleks dan Filter Suhu Tinggi</h3></summary>

  <p><strong>Catatan:</strong> Mengevaluasi potensi BJT untuk alumina dan silikon karbida.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung porositas total filter keramik hasil BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas penyangga keras untuk kisi dan geometri berongga</li>
    <li>Tantangan penyusutan besar (&gt;20% linier) dan sensitivitas retak</li>
    <li>Opsi reaction bonding atau sintering suhu sangat tinggi</li>
    <li>Aplikasi: filter gas panas, penukar kalor korosif, isolator</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Densitas ukur rho_ukur (g/cm^3); densitas teoritis rho_teoritis (g/cm^3); porositas P_tot = 1 - rho_ukur/rho_teoritis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target porositas fungsional filter keramik lazim berada di kisaran 25–45%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: filter alumina (rho_teoritis = 3,95) dengan rho_ukur = 2,60 memberi P_tot = 34,2%. Latihan: hitung rho_ukur untuk target porositas tepat 25%. (Kunci: 2,96 g/cm^3). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Sintering keramik mendalam milik rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas klasifikasi material Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan keramik BJT otomatis setara keramik hot-pressed tanpa infiltrasi.</p>

  </details>

  <details>
  <summary><h3>C. Cetakan Pasir dan Inti Cor (Batas ke Buku 32)</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan percepatan pembuatan sand mold dan core tanpa pola kayu/logam.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai mutu pengikat pasir cetak menggunakan uji Loss on Ignition (LOI).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasir silika/zircon 100–200 µm dengan resin furan atau silikat anorganik</li>
    <li>Tanpa tahap sintering sehingga waktu kirim sangat cepat</li>
    <li>Cocok untuk inti kompleks blok mesin dan impelor besar</li>
    <li>Pemisahan tegas terhadap desain gating/riser Buku 32</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Massa kering m_kering (g); massa sisa bakar m_bakar (g); LOI = [(m_kering - m_bakar) / m_kering] × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target LOI rendah (&lt;2–3%) menekan cacat gas blowhole saat penuangan logam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sampel 50 g tersisa 49,1 g memberi LOI = 1,8% (aman). Latihan: hitung LOI jika massa sisa 48,2 g. (Kunci: 3,6%). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain pola pengecoran, gating, dan riser sepenuhnya milik Buku 32.</p>

  <h4>Keterkaitan</h4>
  <p>Menyerahkan cetakan siap tuang ke alur pengecoran Buku 32.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah resin furan berlebih hingga memicu porositas gas di dinding hasil cor.</p>

  </details>

  <details>
  <summary><h3>D. Konsolidasi Komponen dan Pengurangan Rakitan</h3></summary>

  <p><strong>Catatan:</strong> Menilai pengurangan SKU, las, dan gasket melalui desain cetak tunggal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio reduksi bagian dan penghematan perakitan per unit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengurangi potensi kebocoran di sambungan baut/gasket</li>
    <li>Memangkas waktu perakitan dan stok suku cadang</li>
    <li>Pertimbangkan biaya penggantian jika satu area aus cepat</li>
    <li>Gunakan matriks konsolidasi versus desain modular</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah komponen awal n_0 dan akhir n_1; reduksi bagian R_p = (n_0 - n_1)/n_0 × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penghematan rakit S_assy = (t_0 - t_1) × c_labor + selisih biaya pengikat/gasket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: manifold 8 bagian (USD 34) diringkas menjadi 2 bagian (USD 6) memberi R_p = 75% dan hemat USD 28/unit. Latihan: hitung R_p jika diringkas menjadi 1 bagian. (Kunci: 87,5%). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi topologi komputasional dirujuk ke rumpun simulasi rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan TCO Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan bagian aus cepat dengan rangka utama mahal sehingga perawatan boros.</p>

  </details>

  <details>
  <summary><h3>E. Validasi Fungsi Penukar Kalor dan Nosel Fluida</h3></summary>

  <p><strong>Catatan:</strong> Merancang uji tekanan dan kebocoran pada batch percontohan BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tekanan uji hidrostatik untuk komponen fluida hasil BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kebocoran hidrostatik dan pneumatik pasca-sinter</li>
    <li>Verifikasi pressure drop saluran internal terhadap target desain</li>
    <li>Validasi ketahanan siklus termal sebelum rilis seri</li>
    <li>Dokumentasi persetujuan pilot run pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan desain P_design (MPa); faktor uji f_p (lazim 1,3–1,5); tekanan uji P_test = f_p × P_design.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak boleh ada rembesan atau penurunan tekanan melebihi batas spesifikasi selama waktu tahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penukar kalor P_design = 1,2 MPa dengan f_p = 1,5 diuji pada P_test = 1,8 MPa. Latihan: hitung P_test untuk nosel P_design = 0,8 MPa dengan f_p = 1,5. (Kunci: 1,2 MPa). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain kode bejana tekan ASME BPVC VIII dibahas pada rumpun terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aplikasi ke uji NDT Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan uji kebocoran pada dinding tipis pasca-pemesinan permukaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Post-Processing Akhir dan Finishing DED serta BJT</h2></summary>

<p><strong>Catatan:</strong> Menyatukan prosedur pemesinan CNC akhir, penghalusan permukaan, perlakuan panas, dan pelepasan substrat.</p>

  <details>
  <summary><h3>A. Pemesinan CNC Akhir (Finishing) dan Probing Datum</h3></summary>

  <p><strong>Catatan:</strong> Menyesuaikan strategi pemotongan pada stok tebal WAAM dan stok tipis BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkirakan kekasaran permukaan teoretis bubut akhir komponen cladding/BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan telinga datum sementara untuk penjepitan stabil</li>
    <li>Probing otomatis CNC menyelaraskan sumbu terhadap pergeseran cetak</li>
    <li>Pemilihan pahat karbida berlapis untuk paduan nikel dan titanium</li>
    <li>Penghindaran getaran chatter pada dinding tipis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pemakanan f (mm/rev); jari-jari ujung pahat r_e (mm); kekasaran teoretis R_a = f^2 / (32 × r_e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi hasil mm ke mikrometer dengan mengalikan 1.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = 0,10 mm/rev dan r_e = 0,8 mm memberi R_a = 0,39 µm teoretis. Latihan: hitung R_a teoretis jika f naik menjadi 0,20 mm/rev. (Kunci: 1,56 µm). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Detail pemrograman CAM lima sumbu berada pada rumpun pemesinan CNC.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti stok kelonggaran Bab 4 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit komponen DED tanpa probing awal hingga lubang meleset dari sumbu.</p>

  </details>

  <details>
  <summary><h3>B. Shot Peening, Abrasive Flow, dan Electropolishing</h3></summary>

  <p><strong>Catatan:</strong> Meningkatkan kehalusan permukaan luar maupun saluran dalam komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung persentase penurunan kekasaran permukaan dan dampak pengurangan tebal dinding.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sandblasting membersihkan kerak ringan pasca-sinter</li>
    <li>Shot peening menyuntikkan tegangan sisa tekan peningkat umur lelah</li>
    <li>Electropolishing dan AFM menghaluskan saluran internal kompleks</li>
    <li>Pantau pengurangan tebal dinding agar tetap aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekasaran awal R_a,0 (µm); akhir R_a,f (µm); reduksi eta_R = [(R_a,0 - R_a,f) / R_a,0] × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tebal dinding akhir t_akhir = t_awal - 2 × delta_t &gt;= batas minimum desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R_a turun dari 8,0 ke 1,6 µm menghasilkan eta_R = 80%. Latihan: jika electropolishing memangkas 25 µm per sisi pada dinding 2,00 mm, berapa tebal akhir? (Kunci: 1,95 mm). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengelolaan limbah cair kimia mengikuti regulasi K3 dan lingkungan.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan permukaan sebelum uji penetran PT Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan electropolishing berlebih pada ulir presisi hingga longgar.</p>

  </details>

  <details>
  <summary><h3>C. Perlakuan Panas Pasca-Cetak: Stress Relief dan Aging</h3></summary>

  <p><strong>Catatan:</strong> Mengatur tegangan sisa DED serta penguatan presipitasi baja 17-4PH/Inconel.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kebutuhan stress relief antara komponen DED dan BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED wajib stress relief sebelum dipotong dari pelat dasar</li>
    <li>BJT didinginkan lambat seragam di tungku sehingga tegangan sisa rendah</li>
    <li>Aging 17-4PH H900 (482 °C, 1 jam) menaikkan kekerasan hingga 40–44 HRC</li>
    <li>Kendalikan laju pendinginan guna menekan distorsi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu tahan T_ht (°C); waktu tahan t_ht (jam); kekerasan target HRC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti jadwal suhu dan media pendinginan standar AMS/ASTM sesuai paduan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 17-4PH disinter lalu di-aging H900 pada 482 °C selama 1 jam. Latihan: mengapa DED wajib stress relief sebelum potong baseplate sedangkan BJT jarang perlu? (Kunci: gradien termal lokal DED tinggi, sedangkan BJT dicetak suhu ruang dan didinginkan lambat). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram transformasi baja TTT/CCT rinci merujuk ke metalurgi fisik.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pencapaian sifat mekanik Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memotong Inconel DED sebelum stress relief hingga bilah menjepit kawat EDM.</p>

  </details>

  <details>
  <summary><h3>D. Pelepasan Komponen DED dari Pelat Dasar</h3></summary>

  <p><strong>Catatan:</strong> Memilih bandsaw atau wire EDM sesuai kekerasan material dan nilai komponen.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung estimasi waktu potong wire EDM untuk penampang kaki komponen DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandsaw cepat untuk baja karbon/tahan karat sederhana</li>
    <li>Wire EDM memberi celah kerf sempit (~0,3 mm) untuk titanium/Inconel</li>
    <li>Sisakan offset potong 3–5 mm di model CAD cetak</li>
    <li>Antisipasi pelepasan tegangan sisa di ujung potongan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Luas penampang potong A_potong (mm^2); laju potong luas A_rate (mm^2/menit); waktu t_edm = A_potong / A_rate.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan waktu setup dan pembersihan saat menyusun jadwal pengiriman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kaki 60 × 80 mm (4.800 mm^2) pada A_rate = 35 mm^2/menit butuh 137,1 menit (2,29 jam). Latihan: hitung t_edm untuk luas 3.000 mm^2. (Kunci: 85,7 menit). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeliharaan mesin EDM kawat tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyumbang ke model biaya pasca-proses Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan dasar komponen tepat di z = 0 tanpa offset potong.</p>

  </details>

  <details>
  <summary><h3>E. Gerbang Verifikasi Kelengkapan Post-Processing</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh catatan perlakuan panas, blasting, dan datum tuntas sebelum NDT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun checklist pelepasan batch dari stasiun finishing ke inspeksi akhir.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cocokkan grafik suhu tungku dan sertifikat HIP (bila ada)</li>
    <li>Periksa residu media blasting dan serpihan serbuk di lubang</li>
    <li>Verifikasi penandaan nomor seri lot di area tegangan rendah</li>
    <li>Tahan unit bila dokumen traveler belum lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan dokumen pelepasan (release gate) harus 100% sebelum inspeksi NDT akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit traveler: nomor seri fisik wajib cocok dengan rekaman furnace, HIP, dan status finishing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 40 braket BJT, 2 unit tanpa stempel electropolishing ditahan untuk verifikasi ulang. Latihan: sebutkan dokumen wajib batch ber-HIP. (Kunci: grafik tekanan-suhu-waktu siklus HIP dan identitas lot). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan inspeksi volumetrik pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk langsung menuju Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukir kode laser terlalu dalam di zona tegangan tinggi hingga memicu retak lelah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Inspeksi Mutu, Densitas, dan Uji NDT</h2></summary>

<p><strong>Catatan:</strong> Menguraikan uji densitas Archimedes, metalografi, NDT (PT/UT/RT/CT), metrologi CMM, dan kupon saksi.</p>

  <details>
  <summary><h3>A. Uji Densitas Metode Archimedes</h3></summary>

  <p><strong>Catatan:</strong> Mengukur kepadatan relatif dan porositas sisa komponen DED atau BJT.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung densitas sampel, kepadatan relatif, dan porositas dari penimbangan udara-cairan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Timbang massa kering m_dry dan massa terendam fluida m_wet</li>
    <li>Cegah gelembung udara menempel atau masuk ke pori terbuka</li>
    <li>Bandingkan terhadap densitas teoritis paduan acuan</li>
    <li>Letakkan kupon uji di beberapa sudut rak tungku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>rho_s = [m_dry / (m_dry - m_wet)] × rho_f; rho_rel = (rho_s / rho_theo) × 100%; P = 100% - rho_rel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rho_f air ≈ 0,998 g/cm^3 pada suhu ruang 20 derajat Celsius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SS316L (rho_theo = 7,99) dengan m_dry = 25,40 g dan m_wet = 22,12 g memberi rho_s = 7,728 g/cm^3 (96,7%; P = 3,3%). Latihan: hitung rho_rel bila m_wet = 22,18 g. (Kunci: 98,5%). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Standar ASTM B962 penuh mengatur komponen sinter berpori.</p>

  <h4>Keterkaitan</h4>
  <p>Memvalidasi kinerja sintering Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Merendam sampel berpori terbuka tanpa penyegelan lilin sehingga densitas semu terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Metalografi Cross-Section dan Klasifikasi Cacat</h3></summary>

  <p><strong>Catatan:</strong> Membedakan pori gas bulat dari cacat kurang fusi tajam yang kritis terhadap kelelahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fraksi luas pori dan faktor bentuk sirkularitas cacat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap preparasi: potong, mount, grinding, polishing, etsa</li>
    <li>Pori gas bulat memiliki sirkularitas C mendekati 0,8–1,0</li>
    <li>Kurang fusi/delaminasi memanjang tajam memiliki C &lt; 0,4</li>
    <li>Periksa ketebalan dilusi dan bebas retak di antarmuka cladding</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi luas pori A_p = (luas pori / luas citra) × 100%; sirkularitas C = (4 × pi × A) / P_kel^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil beberapa bidang foto di zona atas, tengah, dan bawah agar hasil representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas pori 0,08 mm^2 pada area 10 mm^2 memberi A_p = 0,80%. Latihan: hitung sirkularitas pori A = 0,05 mm^2 dan keliling P_kel = 1,2 mm. (Kunci: 0,44, cenderung kritis). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis TEM skala atomik.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi uji densitas global Archimedes pada subbab A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan mutu seluruh komponen hanya dari satu potongan kecil di tengah.</p>

  </details>

  <details>
  <summary><h3>C. Uji Tak Rusak: PT, UT, RT, dan X-Ray CT</h3></summary>

  <p><strong>Catatan:</strong> Memilih metode NDT sesuai kekasaran, ketebalan, dan kekritisan cacat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung resolusi voxel teoritis pemindaian X-Ray CT berdasarkan ukuran objek.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PT mendeteksi retak permukaan terbuka (efektif setelah CNC/halus)</li>
    <li>UT memeriksa delaminasi internal dinding DED tebal yang rata</li>
    <li>RT memetakan pori internal komponen sedang</li>
    <li>CT memberi citra volumetrik 3D terbaik namun berbiaya tinggi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diameter objek D_obj (µm); lebar detektor piksel N_pix; resolusi voxel v_ct ≈ D_obj / N_pix.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cacat terdeteksi andal umumnya berukuran minimal 2–3 voxel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: detektor 2.000 piksel memindai komponen 40 mm memberi v_ct = 20 µm. Latihan: hitung v_ct jika diameter naik ke 100 mm. (Kunci: 50 µm). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Kualifikasi personel NDT resmi (ISO 9712 / ASNT) merujuk ke badan sertifikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat penerimaan komponen kritis Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan uji PT pada permukaan WAAM kasar as-built sehingga penuh indikasi palsu.</p>

  </details>

  <details>
  <summary><h3>D. Metrologi Dimensi: CMM dan Optical 3D Scanner</h3></summary>

  <p><strong>Catatan:</strong> Menyelaraskan pemilihan alat ukur dengan toleransi gambar teknik GD&amp;T.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas ketidakpastian maksimum alat ukur berdasarkan kaidah 1:10.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemindai optik cepat menghasilkan peta warna deviasi global</li>
    <li>CMM sentuh unggul untuk datum, kerataan, dan pusat lubang</li>
    <li>Suhu ruang metrologi standar wajib dijaga 20 ± 1 derajat Celsius</li>
    <li>Target kapabilitas pengukuran %GRR &lt;= 10% untuk seri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian pengukuran U_m (µm); pita toleransi penuh T (µm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah praktis rule of ten: U_m &lt;= T / 10.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: toleransi total T = 100 µm menuntut alat ukur dengan U_m &lt;= 10 µm. Latihan: apakah CMM dengan U_m = 4 µm layak untuk T = 50 µm? (Kunci: Ya, 4 &lt;= 5 µm). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites; ISO/ASTM 52920).</p>

  <h4>Batas Cakupan</h4>
  <p>Kalibrasi internal interferometer laser mesin CMM tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi data umpan balik deviasi e_j untuk iterasi Bab 9. (Sumber: ISO/ASTM 52920).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur komponen panas langsung keluar dari tungku sehingga hasil meleset.</p>

  </details>

  <details>
  <summary><h3>E. Uji Mekanik Kupon Saksi (Witness Coupon)</h3></summary>

  <p><strong>Catatan:</strong> Memantau anisotropi sifat tarik dan kekerasan pada tiap batch produksi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung derajat anisotropi kekuatan tarik antara orientasi XY dan Z.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sertakan kupon orientasi datar (XY) dan tegak (Z) bersama komponen</li>
    <li>Lakukan uji tarik sesuai ASTM E8/E8M untuk sigma_y, UTS, dan elongasi</li>
    <li>Uji kekerasan mikro/makro sepanjang antarmuka cladding DED</li>
    <li>Arsipkan kupon saksi untuk kebutuhan audit pelanggan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuat tarik XY (sigma_XY) dan Z (sigma_Z); derajat anisotropi An = |sigma_XY - sigma_Z| / sigma_XY × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target ideal produksi teroptimasi: An &lt;= 5–10%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sigma_XY = 520 MPa dan sigma_Z = 485 MPa memberi An = 6,7%. Latihan: hitung An baru bila sigma_Z naik ke 505 MPa. (Kunci: 2,9%). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Uji perambatan retak fatigue da/dN berada di luar bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memasok data material terverifikasi untuk Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak kupon saksi hanya di arah XY sehingga menyembunyikan lemahnya ikatan Z.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Material Utama untuk DED dan BJT</h2></summary>

<p><strong>Catatan:</strong> Merangkum profil operasional paduan baja tahan karat, nikel, titanium, baja perkakas, dan non-logam BJT.</p>

  <details>
  <summary><h3>A. Baja Tahan Karat SS316L dan 17-4PH</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kemampuan cetak, sintering, dan penguatan dua baja tahan karat terpopuler.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung faktor keamanan statis komponen katup berbasis SS316L dan 17-4PH.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>SS316L sangat ramah las (DED) dan mudah disinter (96–99% BJT)</li>
    <li>17-4PH dapat di-aging H900 hingga kekuatan luluh &gt;1.000 MPa</li>
    <li>Kontrol karbon krusial menjaga ketahanan korosi intergranular</li>
    <li>Digunakan luas pada katup fluida, makanan, dan perkakas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan luluh sigma_y (MPa); tegangan kerja sigma_kerja (MPa); faktor aman n_s = sigma_y / sigma_kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Target faktor aman beban statis lazim n_s &gt;= 1,5–2,5.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: SS316L (sigma_y = 200 MPa) pada beban 85 MPa memberi n_s = 2,35. Latihan: hitung n_s jika diganti 17-4PH H900 (sigma_y = 1.050 MPa) pada beban sama. (Kunci: 12,35). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori korosi elektrokimia mendalam merujuk pada rumpun ilmu material.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan kontrol atmosfer karbon Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sifat keuletan penuh pada komponen BJT berdensitas baru 91%.</p>

  </details>

  <details>
  <summary><h3>B. Paduan Super Basis Nikel (Inconel 625 dan 718)</h3></summary>

  <p><strong>Catatan:</strong> Mengulas ketahanan korosi laut dan suhu tinggi serta pengendalian fase Laves.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung angka PREN untuk membandingkan ketahanan korosi pitting paduan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Inconel 625 unggul pada cladding pipa migas dan lingkungan laut</li>
    <li>Inconel 718 mengeras melalui presipitasi fase gamma-double-prime</li>
    <li>Jaga suhu antar-lapisan agar segregasi Nb dan fase Laves getas terkendali</li>
    <li>Membutuhkan pahat CNC tahan panas dan kecepatan potong rendah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pitting Resistance Equivalent Number: PREN = %Cr + 3,3 × %Mo + 16 × %N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>PREN &gt; 40 umumnya menunjukkan ketahanan pitting tinggi di air laut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inconel 625 (Cr 21,5%, Mo 9,0%, N 0,02%) memberi PREN = 51,52. Latihan: hitung PREN untuk 316L (Cr 17%, Mo 2,5%, N 0,05%). (Kunci: 26,05). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Metalurgi paduan kristal tunggal tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung aplikasi cladding Bab 3 dan turbin Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Memacu arus WAAM Inconel tanpa jeda pendinginan hingga memicu retak panas.</p>

  </details>

  <details>
  <summary><h3>C. Paduan Titanium (Ti-6Al-4V) dan Kendali Oksigen</h3></summary>

  <p><strong>Catatan:</strong> Menekankan syarat vakum/inert ketat dan keunggulan kekuatan spesifik titanium.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kekuatan spesifik Ti-6Al-4V terhadap baja tahan karat 17-4PH.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio kekuatan-terhadap-berat sangat tinggi (~2 kali baja struktural)</li>
    <li>Membentuk lapisan alfa-case getas bila terpapar O2/N2 di atas 400 °C</li>
    <li>EBAM vakum dan ruang argon &lt;100 ppm adalah standar aman</li>
    <li>Sintering Ti-6Al-4V di BJT sangat menantang karena ikatan oksigen permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kekuatan spesifik sigma_sp = sigma_y / (rho / 1000) dalam satuan kN·m/kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batas kadar oksigen ASTM Grade 5: w_O &lt;= 0,20% massa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ti-6Al-4V (850 MPa, 4.430 kg/m^3) = 191,9 kN·m/kg vs 17-4PH (1.050 MPa, 7.800 kg/m^3) = 134,6 kN·m/kg. Latihan: berapa massa 17-4PH setara kekuatan luluh 2,0 kg Ti-6Al-4V? (Kunci: ~2,85 kg). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi implan medis biokompatibel mengacu ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan preform dirgantara Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencetak Ti-6Al-4V hanya memakai gas torch tanpa trailing shield.</p>

  </details>

  <details>
  <summary><h3>D. Baja Perkakas (H13, M2, Maraging)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah retak dingin martensitik melalui pemanasan awal dan temper segera.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan alasan wajib preheating dan tempering pada perbaikan die baja perkakas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Karbon tinggi memicu martensit getas saat pendinginan cepat DED</li>
    <li>Panaskan substrat H13 ke 250–400 °C sebelum deposisi</li>
    <li>Lakukan tempering segera sebelum komponen dingin ke suhu ruang</li>
    <li>BJT memungkinkan pembuatan saluran pendingin cetakan yang rumit</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pemanasan awal T_pre (°C); suhu awal martensit M_s (°C); target kekerasan HRC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan T_pre dekat atau sedikit di bawah M_s lalu lakukan siklus temper ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbaikan die H13 dipanaskan awal 320 °C lalu langsung di-temper 550 °C. Latihan: cacat utama apa yang timbul jika H13 dideposisi pada substrat 25 °C? (Kunci: retak dingin martensitik / cold cracking). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Pelapisan PVD/CVD permukaan pahat potong tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus perbaikan die Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan die H13 dingin mendadak di udara terbuka sebelum ditransfer ke oven temper.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan Material Non-Logam BJT: Pasir, Keramik, Karbida</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan panduan cepat pemilihan non-logam BJT beserta buku rujukan lintas rumpun.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih kelas material non-logam BJT yang tepat untuk aplikasi pengecoran atau aus berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasir silika/zircon: cetakan cor skala besar tanpa sintering (Buku 32)</li>
    <li>Alumina/zirkonia: isolator listrik dan komponen korosif</li>
    <li>WC-Co: perkakas potong dan komponen tahan abrasi ekstrem</li>
    <li>Perhatikan kompatibilitas resin pengikat terhadap suhu layanan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks kualitatif kekerasan, suhu kerja maksimum, dan kebutuhan sintering.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pasir untuk cetakan tuang logam; pilih WC-Co untuk komponen tahan aus berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inti pendingin blok aluminium paling tepat menggunakan BJT pasir silika ber-LOI rendah. Latihan: sebutkan material komposit logam-keramik tahan aus berat pada BJT. (Kunci: WC-Co). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi kimia keramik lanjutan berada pada rumpun Polimer, Keramik, dan Komposit.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bahasan material menuju kualifikasi dan keselamatan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai binder organik tinggi pada pasir cetak tanpa memperhatikan emisi asap tuang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kualifikasi Proses, Ketertelusuran, dan Keselamatan</h2></summary>

<p><strong>Catatan:</strong> Menerapkan protokol IQ/OQ/PQ ISO/ASTM 52920, jejak digital, serta keselamatan debu Kelas D, laser Kelas 4, dan H2.</p>

  <details>
  <summary><h3>A. Protokol Kualifikasi IQ, OQ, dan PQ</h3></summary>

  <p><strong>Catatan:</strong> Membangun tahapan kualifikasi formal sebelum rilis produksi komponen kritis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan tujuan verifikasi IQ, OQ, dan PQ serta pemicu kualifikasi ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>IQ memverifikasi instalasi utilitas listrik, gas, dan kalibrasi sensor</li>
    <li>OQ membuktikan jendela parameter proses yang stabil</li>
    <li>PQ membuktikan konsistensi 3 batch komponen aktual plus kupon saksi</li>
    <li>Ganti pemasok serbuk, kepala cetak, atau profil tungku memicu re-qualification</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>AM-BPS (spesifikasi prosedur); PQR (laporan kualifikasi); ambang lulus PQ (Cpk &gt;= 1,33).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan rilis produksi jika satu saja dari 3 batch PQ gagal memenuhi densitas atau dimensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batch 3 PQ menghasilkan kupon berdensitas 93,8% (target &gt;= 96%), sehingga PQ ditolak dan diulang setelah perbaikan tungku. Latihan: perubahan apa yang memicu kualifikasi ulang? (Kunci: pemasok serbuk, printhead, atau profil suhu tungku). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi hukum FAA/EASA penuh berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti peta standar Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memproduksi barang komersial pasca-IQ tanpa menyelesaikan OQ dan PQ.</p>

  </details>

  <details>
  <summary><h3>B. Ketertelusuran Digital (Digital Thread)</h3></summary>

  <p><strong>Catatan:</strong> Menautkan log mesin, lot bahan baku, dan data NDT menjadi arsip audit utuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kelengkapan rekam digital batch produksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekam otomatis daya, aliran gas, suhu tungku, dan saturasi pengikat</li>
    <li>Tautkan nomor lot serbuk/kawat dan riwayat siklus pakai</li>
    <li>Indeks laporan CMM/CT berdasarkan nomor seri komponen fisik</li>
    <li>Simpan arsip 7–10 tahun untuk kesiapan investigasi lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>D_trace = (jumlah parameter wajib terekam / total parameter wajib) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat pelepasan industri ketat: D_trace = 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 9 dari 10 parameter terekam (T_ip kosong) memberi D_trace = 90%; batch ditahan untuk verifikasi QA. Latihan: sebutkan pengikat utama antara berkas CAD dan barang fisik. (Kunci: nomor seri dan nomor revisi berkas). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Keamanan siber cloud dan basis data ERP mengacu ke bidang 08 Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi catatan lot serbuk Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus log mesin otomatis setiap minggu karena keterbatasan kapasitas penyimpanan.</p>

  </details>

  <details>
  <summary><h3>C. Keselamatan Debu Logam Ledak Kelas D (NFPA 484)</h3></summary>

  <p><strong>Catatan:</strong> Mencegah kebakaran piroporik dan ledakan suspensi serbuk logam halus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan pengendalian bahaya dan tindakan darurat kebakaran debu logam Kelas D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Dilarang keras memakai air atau CO2 biasa pada kebakaran logam reaktif</li>
    <li>Wajib gunakan penyedot explosion-proof terhubung pembumian (grounded)</li>
    <li>Jaga konsentrasi debu tersuspensi di bawah 25% MEC lewat ventilasi</li>
    <li>Sediakan bubuk pemadam Kelas D di dekat tiap stasiun serbuk</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Minimum Ignition Energy (MIE, mJ); Minimum Explosible Concentration (MEC, g/m^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga pilar kontrol: hilangkan percikan statis, tekan debu &lt;25% MEC, siapkan agen Kelas D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bara kecil pada limbah Ti ditutup dengan selimut/bubuk Kelas D, bukan disiram air. Latihan: mengapa vacuum cleaner rumah tangga dilarang untuk serbuk BJT? (Kunci: motor berpercikan dan tabung plastik memicu listrik statis serta ledakan). (Sumber: ISO/ASTM 52907:2019 / 52928, Powder characterization &amp; lifecycle control; NFPA 484).</p>

  <h4>Batas Cakupan</h4>
  <p>Desain konstruksi sipil ruang tahan ledak mengacu ke bidang 10 Teknik Sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Wajib dipatuhi saat depowdering Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan filter debu titanium kering dalam kantong plastik di ruang panas.</p>

  </details>

  <details>
  <summary><h3>D. Bahaya Laser Kelas 4, Busur Listrik, dan Ekstraksi Fume</h3></summary>

  <p><strong>Catatan:</strong> Melindungi penglihatan dan pernapasan operator di sekitar sel DED.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyebutkan kendali utama laser Kelas 4 dan ambang aman oksigen ruang gas inert.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Enklosur laser wajib ber-interlock pintu penuh plus kacamata OD sesuai panjang gelombang</li>
    <li>Tirai UV dan helm auto-darkening wajib untuk busur WAAM</li>
    <li>Ekstraksi asap lokal (LEV) berfilter HEPA menangkap uap logam Cr/Ni</li>
    <li>Pasang sensor oksigen dengan alarm batas bawah 19,5%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Optical Density (OD) lensa laser; batas kadar oksigen kerja aman 19,5–23,5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evakuasi segera bila sensor mendeteksi O2 &lt; 19,5% akibat kebocoran argon/nitrogen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kebocoran N2 menurunkan O2 ruang 120 m^3 ke 18,2%; alarm berbunyi dan personel wajib evakuasi. Latihan: berapa batas bawah kadar oksigen aman tanpa alat bantu napas? (Kunci: 19,5%). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Protokol medis inhalasi uap logam mengacu ke bidang 05 Kedokteran.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjang desain fasilitas pabrik Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Mem-bypass interlock pintu laser saat memeriksa fokus kolam leleh.</p>

  </details>

  <details>
  <summary><h3>E. Keselamatan Pengikat Kimia dan Tungku Hidrogen (H2)</h3></summary>

  <p><strong>Catatan:</strong> Mengamankan pengisian resin serta siklus purging gas mudah terbakar di tungku sinter.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung volume dan durasi purging nitrogen minimum sebelum siklus hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan sarung tangan nitril, kacamata kimia, dan ventilasi lokal untuk resin</li>
    <li>Rentang nyala hidrogen sangat lebar (4–75% volume di udara)</li>
    <li>Bilas ruang tungku dengan nitrogen sebelum dan sesudah memasukkan H2</li>
    <li>Periksa sensor kebocoran gas H2 di titik tertinggi plafon</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas ledak bawah hidrogen LEL_H2 = 4%; volume tungku V_furnace (m^3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan aman purging: V_purge &gt;= 5 × V_furnace.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tungku V_furnace = 0,8 m^3 butuh V_purge = 4,0 m^3 N2. Latihan: pada laju alir 0,2 m^3/menit, berapa menit durasi bilas minimum? (Kunci: 20 menit). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Prosedur pembuangan limbah B3 mengikuti regulasi lingkungan nasional.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada curing dan sintering Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan H2 sebelum siklus pembilasan nitrogen tuntas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan Strategis: DED vs BJT vs PBF</h2></summary>

<p><strong>Catatan:</strong> Menyajikan perbandingan kuantitatif dan matriks keputusan terbobot terhadap PBF (Buku 14).</p>

  <details>
  <summary><h3>A. Perbandingan Resolusi, Toleransi, dan Kekasaran</h3></summary>

  <p><strong>Catatan:</strong> Menilai kebutuhan pemesinan akhir berdasarkan kemampuan alami masing-masing proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih proses logam aditif paling sesuai untuk fitur internal halus atau toleransi ketat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PBF (Buku 14): toleransi ±0,05–0,2 mm, Ra 5–12 µm, saluran mikro terbaik</li>
    <li>BJT logam: ±0,2–0,3 mm atau ±1%, Ra 4–10 µm as-sintered</li>
    <li>L-DED: ±0,2–0,5 mm, Ra 10–30 µm</li>
    <li>WAAM: ±1–3 mm bergelombang sehingga lazim butuh CNC akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks kecocokan geometri membandingkan toleransi gambar T_spec terhadap T_proc.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan biaya finishing CNC apabila T_spec &lt; T_proc.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lubang bearing ±0,02 mm wajib CNC akhir pada ketiga proses. Latihan: proses mana yang paling cocok untuk saluran mikro 0,8 mm tanpa akses CNC? (Kunci: PBF logam pada Buku 14). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Proses polimer FDM/SLA/MJF dibahas terpisah pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 14 dengan pohon keputusan di subbab E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih WAAM untuk komponen kecil presisi hanya karena kawat las murah.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan Ukuran Bangun dan Laju Deposisi</h3></summary>

  <p><strong>Catatan:</strong> Memetakan domain ukuran fisik dan kecepatan produksi lintas tiga proses.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perbandingan waktu cetak kasar per kilogram logam antara WAAM dan PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>WAAM: skala &gt;2–5 m, laju 2–15 kg/jam</li>
    <li>BJT: produktivitas tinggi melalui batch ranjang dan sintering</li>
    <li>L-DED: skala sedang-besar, laju 0,3–2,0 kg/jam</li>
    <li>PBF: ruang terbatas 250–400 mm, laju 0,1–0,5 kg/jam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu bangun kasar per kilogram: t_kg = 1 / m_dot (jam/kg).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan t_kg dengan massa akhir dan bagi arc-on factor untuk perkiraan awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: komponen 150 kg membutuhkan ~30 jam pada WAAM (5 kg/jam) vs ~750 jam pada PBF (0,2 kg/jam). Latihan: hitung selisih waktunya. (Kunci: 720 jam). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan waktu kirim logistik antar-fasilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai tolok ukur MX3D dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Merencanakan produksi komponen 1,5 m menggunakan BJT dengan tungku kecil.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan Densitas, Mikrostruktur, dan Fatigue</h3></summary>

  <p><strong>Catatan:</strong> Menilai kesiapan beban dinamis komponen DED, BJT, dan PBF.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan struktur butir kolumnar dan equiaxed pada sifat mekanik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PBF dan DED menghasilkan logam leleh penuh (&gt;99,5% bila optimal)</li>
    <li>BJT as-sintered 95–99% dan mampu &gt;99,5% pasca-HIP</li>
    <li>Butir kolumnar DED/PBF memicu anisotropi lebih jelas</li>
    <li>Butir equiaxed BJT cenderung lebih seragam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepadatan relatif rho_rel (%) dan rasio umur lelah terhadap logam tempa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk beban siklis tinggi, terapkan uji S-N atau tambahkan siklus HIP dan polishing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros berputar kritis membutuhkan &gt;99,8% densitas (DED/PBF NDT penuh atau BJT+HIP). Latihan: proses mana yang menghasilkan butir equiaxed paling alami? (Kunci: BJT tersinter). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Mekanika perpatahan Paris Law berada di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai hasil kupon uji Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan umur lelah BJT as-sintered tanpa HIP dengan baja tempa.</p>

  </details>

  <details>
  <summary><h3>D. Kemampuan Perbaikan dan Transisi Multi-Material</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan dominasi DED pada skenario repair, cladding, dan FGM.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan teknologi yang layak saat harus menambah logam di atas komponen eksisting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>DED unggul mutlak untuk perbaikan, pelapisan, dan FGM</li>
    <li>PBF dan BJT memerlukan ranjang serbuk datar sehingga sulit untuk repair 3D</li>
    <li>Gunakan DED sebagai teknologi pelengkap cetakan konvensional</li>
    <li>FGM memungkinkan peralihan sifat termal dan korosi bertahap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria biner kompatibilitas perbaikan (YA/TIDAK).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pekerjaan berupa deposisi di atas objek 3D eksisting, langsung pilih DED.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ujung sudu turbin aus 2 mm hanya dapat dipulihkan dengan L-DED presisi. Latihan: sebutkan varian DED terbaik untuk perbaikan tepi die rendah panas. (Kunci: L-DED). (Sumber: ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals).</p>

  <h4>Batas Cakupan</h4>
  <p>Multi-material polimer (PolyJet) dibahas pada Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 3 tentang perbaikan dan FGM.</p>

  <h4>Kesalahan umum</h4>
  <p>Memodelkan ulang komponen besar aus untuk dicetak baru penuh di PBF.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Keputusan Terbobot (Weighted Scoring)</h3></summary>

  <p><strong>Catatan:</strong> Menyediakan kerangka pemilihan teknologi yang transparan dan dapat diaudit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor akhir terbobot untuk menentukan pemenang antara DED, BJT, dan PBF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tetapkan kriteria utama dan bobot (total 100%)</li>
    <li>Saring dulu kandidat berdasarkan hard constraint ukuran dan K3</li>
    <li>Beri skor 1–5 per kriteria untuk setiap teknologi</li>
    <li>Lakukan uji sensitivitas perubahan bobot biaya vs kompleksitas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor total S_k = sum(w_i × s_i,k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih argmax_k(S_k) setelah seluruh kandidat lolos kendala mutlak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: braket 5.000 unit/tahun dengan bobot Biaya 40%, Throughput 30%, Toleransi 20%, Kompleksitas 10% → BJT (5,5,3,4) = 4,50; PBF (2,2,5,5) = 2,90; DED (3,3,2,2) = 2,70. Latihan: jika Kompleksitas jadi 40% dan Biaya 10%, hitung ulang skor BJT dan PBF. (Kunci: BJT = 3,90; PBF = 4,20). (Sumber: ISO/ASTM 52900:2021 (dikonfirmasi 2025), Additive manufacturing — Fundamentals and vocabulary; Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Keputusan akhir tetap diverifikasi tim teknik dan pengadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pilihan langsung ke perhitungan biaya Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan mesin yang tak muat ukuran komponen ke dalam matriks bobot.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Struktur Biaya dan Ekonomi Produksi DED serta BJT</h2></summary>

<p><strong>Catatan:</strong> Membangun model biaya per unit transparan dan analisis sensitivitas untuk investasi DED/BJT.</p>

  <details>
  <summary><h3>A. CAPEX, Depresiasi, dan Tarif Jam Mesin</h3></summary>

  <p><strong>Catatan:</strong> Menghitung tarif jam operasi lini DED maupun BJT secara lengkap.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tarif jam mesin R_m dari CAPEX, perawatan, utilisasi, dan listrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>CAPEX mencakup printer, tungku sinter/robot, serta sistem K3 debu</li>
    <li>Depresiasi garis lurus selama 5–7 tahun</li>
    <li>Utilisasi tahunan menentukan pembagian biaya tetap</li>
    <li>Jangan melupakan biaya kontrak servis tahunan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_m = (C_cap / N_yr + C_maint) / H_yr + c_el (USD/jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ulang R_m pada skenario shift tunggal (2.000 jam) vs dua shift (4.000 jam).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_cap = USD 300.000, N_yr = 5, C_maint = USD 20.000, H_yr = 4.000, c_el = USD 5 memberi R_m = USD 25/jam. Latihan: hitung R_m jika H_yr turun ke 2.000 jam. (Kunci: USD 45/jam). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan skema pajak dan insentif fiskal lokal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi basis tarif untuk subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung tarif jam BJT hanya dari harga printer tanpa tungku sinter.</p>

  </details>

  <details>
  <summary><h3>B. Model Biaya per Unit untuk DED (Kawat vs Serbuk)</h3></summary>

  <p><strong>Catatan:</strong> Menguraikan seluruh pos biaya dari bahan hingga NDT akhir.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung total biaya satu komponen WAAM/L-DED.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Harga kawat WAAM (EUR 5–15/kg) jauh lebih murah dari serbuk (EUR 50–200/kg)</li>
    <li>Masukkan faktor efisiensi tangkapan eta_p untuk L-DED</li>
    <li>Sertakan biaya CNC akhir karena sering mencapai 30–50% total biaya WAAM</li>
    <li>Tambahkan biaya gas pelindung, stress relief, dan NDT</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_DED = (M_p × BTF × c_m / eta_p) + C_dep + C_gas + C_cnc + C_ndt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rancang geometri near-net-shape lebih rapat agar C_cnc turun signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: WAAM 10 kg (BTF 1,10; c_m 12; eta 0,98) + dep 100 + gas 30 + CNC 160 + NDT 60 = USD 484,70. Latihan: hitung C_DED bila biaya CNC turun menjadi USD 100. (Kunci: USD 424,70). (Sumber: MX3D / Literatur WAAM, Wire Arc Additive Manufacturing Deposition &amp; Cost Benchmarks).</p>

  <h4>Batas Cakupan</h4>
  <p>Margin penjualan dan ongkos kirim di luar model biaya produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas hitung bahan mentah dari Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan WAAM hanya memakai harga kawat tanpa biaya CNC akhir.</p>

  </details>

  <details>
  <summary><h3>C. Model Biaya per Unit untuk BJT (Efek Batch Sintering)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan peran krusial pengisian rak tungku dan yield sintering terhadap harga unit.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung biaya per unit lolos inspeksi pada siklus batch BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya siklus tungku bersifat tetap per batch terlepas dari isi rak</li>
    <li>Nesting 3D padat di kotak bangun memangkas biaya cetak per unit</li>
    <li>Yield Y_p rendah melipatgandakan biaya akhir tiap unit lolos</li>
    <li>Tambahkan pos finishing opsional dan HIP bila diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>C_BJT = [(C_print + C_furn) / N_b + c_mat_unit + c_post] / Y_p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Upayakan utilisasi rak tungku &gt;= 80% untuk mencapai biaya seri kompetitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: N_b = 100, C_print = 400, C_furn = 600, c_mat = 5, c_post = 3, Y_p = 0,95 → USD 18,95/unit. Latihan: hitung C_BJT bila N_b hanya terisi 40 unit. (Kunci: USD 34,74/unit). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Biaya iterasi kupon awal dicatat terpisah sebagai NRE.</p>

  <h4>Keterkaitan</h4>
  <p>Membuktikan dampak leher botol tungku Bab 1.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaksir harga seri massal dari satu buah cetakan prototipe di tungku kosong.</p>

  </details>

  <details>
  <summary><h3>D. Analisis Sensitivitas Harga Bahan dan Yield</h3></summary>

  <p><strong>Catatan:</strong> Memfokuskan perbaikan rekayasa pada pemicu biaya paling dominan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan elastisitas perubahan yield versus perubahan harga bahan pada BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>BJT paling peka terhadap yield sintering dan tingkat isi batch</li>
    <li>WAAM paling peka terhadap jam CNC akhir</li>
    <li>L-DED paling peka terhadap eta_p dan harga serbuk</li>
    <li>Gunakan uji satu-variabel-pada-satu-waktu (OAT)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase perubahan biaya unit dibandingkan persentase perubahan faktor masukan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dampak delta biaya dari -15% yield terhadap +20% harga bahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Bab 17.C, yield turun 0,95→0,80 menaikkan biaya +18,7% (USD 22,50), sedangkan bahan +20% hanya +5,5% (USD 20,00). Latihan: mana prioritas utama perbaikan? (Kunci: meningkatkan yield sintering). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi Monte Carlo multi-variabel di luar cakupan bab.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan KPI harian Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Sibuk menawar diskon serbuk 5% saat yield tungku masih 75%.</p>

  </details>

  <details>
  <summary><h3>E. Total Cost of Ownership (TCO) vs CNC dan Titik Impas</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan kurva biaya total terhadap volume produksi tahunan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung volume impas N_BE antara rute BJT dan pemesinan CNC.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>PBF untuk volume rendah sangat kompleks; WAAM untuk komponen besar</li>
    <li>BJT unggul di volume kecil-menengah sebelum skala MIM</li>
    <li>Sertakan biaya NRE kupon kalibrasi dan setter pada BJT</li>
    <li>Evaluasi nilai percepatan waktu kirim (time-to-market)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TCO(N) = C_NRE + N × c_var; titik impas N_BE = (C_NRE,1 - C_NRE,2) / (c_var,2 - c_var,1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penghematan tahunan pada volume rencana N_target &gt; N_BE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: BJT (NRE 8.000; c_var 19) vs CNC (NRE 1.500; c_var 45) memberi N_BE = 250 unit. Latihan: hitung penghematan TCO pada N = 1.000 unit. (Kunci: USD 19.500). (Sumber: Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan risiko geopolitik rantai pasok secara kuantitatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup kajian ekonomi menuju Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan biaya NRE kalibrasi awal saat membandingkan BJT terhadap CNC.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Peta Jalan Adopsi dan Daftar Uji Kesiapan Akhir</h2></summary>

<p><strong>Catatan:</strong> Menyusun transisi dari biro jasa ke lini internal, PFMEA, KPI, pelatihan tim, dan Go-Live Checklist Buku 15.</p>

  <details>
  <summary><h3>A. Model Adopsi: Biro Jasa vs Investasi Internal</h3></summary>

  <p><strong>Catatan:</strong> Mengukur kapan utilisasi internal melampaui biaya pengadaan vendor.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung titik impas volume tahunan N_make untuk membeli sel WAAM internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pakai biro jasa bila utilisasi masih &lt;30–40%</li>
    <li>Investasi internal masuk akal saat volume stabil atau IP sensitif</li>
    <li>Pertimbangkan kesiapan SDM laser Kelas 4 dan tungku H2</li>
    <li>Adopsi bertahap menurunkan risiko modal awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>N_make = C_tetap_tahunan / (c_vendor - c_var_internal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih biro jasa bila permintaan aktual &lt; 0,8 × N_make.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_tetap = USD 80.000, vendor = USD 600, internal = USD 280 memberi N_make = 250 unit/tahun. Latihan: jika permintaan 120 unit/tahun, strategi mana yang dipilih? (Kunci: biro jasa). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis leasing keuangan perbankan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan tarif jam mesin Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Membeli lini BJT penuh sebelum memiliki personel metalurgi sintering.</p>

  </details>

  <details>
  <summary><h3>B. Pilot Run dan Analisis Risiko PFMEA</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi modus kegagalan utama sebelum produksi seri penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor RPN pada PFMEA dan memprioritaskan tindakan mitigasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Petakan kegagalan: delaminasi DED, nosel mampat/slumping BJT</li>
    <li>Nilai Severity (S), Occurrence (O), dan Detection (D) skala 1–10</li>
    <li>Prioritaskan RPN &gt;= 120 atau Severity S &gt;= 9</li>
    <li>Tinjau ulang PFMEA setelah setiap temuan NDT pilot run</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Risk Priority Number: RPN = S × O × D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan D lewat deteksi dini atau O lewat perbaikan proses; jangan memanipulasi S.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: nosel mampat BJT (S=7, O=4, D=5) → RPN 140; setelah uji semprot rutin (D=2) → RPN 56. Latihan: hitung RPN delaminasi DED (S=9, O=3, D=4). (Kunci: 108, tetap wajib ditangani karena S &gt;= 9). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Format AIAG-VDA AP lanjutan merujuk ke standar otomotif.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat kontrol mutu Bab 13 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap RPN rendah berarti risiko keselamatan fatal boleh diabaikan.</p>

  </details>

  <details>
  <summary><h3>C. KPI Operasional dan Perbaikan Berkelanjutan</h3></summary>

  <p><strong>Catatan:</strong> Memantau kinerja harian lini melalui OEE, FPY, dan efisiensi bahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung OEE sel produksi dari Availability, Performance, dan Quality.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pantau First-Pass Yield (FPY) pasca-cetak dan pasca-NDT</li>
    <li>Ukur OEE printer dan tungku sintering secara terpisah</li>
    <li>Lacak BTF aktual dan tingkat pemulihan serbuk</li>
    <li>Tetapkan ambang pemicu audit bila FPY &lt; 92%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>OEE = Availability × Performance × Quality.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan tinjauan tren mingguan agar pergeseran dimensi cepat tertangkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A=0,85, P=0,90, Q=0,96 memberi OEE = 73,4%. Latihan: hitung OEE bila Quality naik menjadi 0,99. (Kunci: 75,7%). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan visualisasi ERP di luar ruang lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup umpan balik sensitivitas biaya Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan Performance dengan memangkas jeda pendinginan hingga merusak Quality.</p>

  </details>

  <details>
  <summary><h3>D. Kompetensi Tim Rekayasa, Operator, dan Inspektor</h3></summary>

  <p><strong>Catatan:</strong> Memastikan seluruh shift memiliki personel tersertifikasi sebelum operasi mandiri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rasio sertifikasi tim R_cert untuk otorisasi shift kedua.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurikulum desainer: ASTM F3413, aturan dinding/lubang BJT, GD&amp;T</li>
    <li>Kurikulum operator: serbuk/kawat, kalibrasi nosel, K3 Kelas D/laser</li>
    <li>Kurikulum inspektor: Archimedes, interpretasi CT/PT/UT, log digital</li>
    <li>Sediakan minimal satu cadangan per peran kritis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_cert = (jumlah personel lulus / total personel bertugas) × 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat rilis shift mandiri: R_cert = 100%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 operator + 1 teknisi lulus dari kebutuhan 6 personel memberi R_cert = 66,7%. Latihan: berapa personel tambahan harus dilatih? (Kunci: 2 personel: 1 operator dan 1 teknisi tungku). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites).</p>

  <h4>Batas Cakupan</h4>
  <p>Sertifikasi akademik universitas merujuk ke lembaga pendidikan.</p>

  <h4>Keterkaitan</h4>
  <p>Mengamankan kepatuhan K3 Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Melatih operator menekan tombol cetak tanpa memahami risiko debu ledak atau H2.</p>

  </details>

  <details>
  <summary><h3>E. Daftar Uji Kesiapan Akhir Produksi (Go-Live Checklist)</h3></summary>

  <p><strong>Catatan:</strong> Gerbang akhir penutup Buku 15 sebelum rilis produksi seri penuh.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengambil keputusan Go-Live berdasarkan kelulusan lima kelompok checklist.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bebas tumpang tindih dengan PBF (Buku 14) dan pengecoran (Buku 32)</li>
    <li>Lulus IQ/OQ/PQ, Cpk &gt;= 1,33, dan kelengkapan D_trace = 100%</li>
    <li>K3 tuntas: pemadam Kelas D, interlock laser, sensor O2/H2 terkalibrasi</li>
    <li>Ekonomi tervalidasi: biaya per unit dan jadwal tungku/CNC aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima kelompok gerbang: Desain, Proses, Mutu/NDT, K3, dan Ekonomi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tunda Go-Live bila ada satu pun butir K3 atau NDT kritis yang belum terverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski Cpk = 1,45 dan rho_rel = 97,8%, kalibrasi sensor O2 tungku H2 yang tertunda membuat Go-Live ditahan sementara. Latihan: sebutkan 3 bukti kunci penentu kelulusan mutu. (Kunci: laporan Archimedes/NDT, Cp/Cpk dimensi kritis, dan paket D_trace lengkap). (Sumber: ISO/ASTM 52920, Qualification principles — Industrial additive manufacturing sites; ASTM F3187-16(2023), Standard Guide for Directed Energy Deposition of Metals; Literatur Metal Binder Jetting (ER-147 / ResearchGate 2025), Green Strength, Debinding &amp; Sintering).</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 15 dan merujuk produksi multi-material/MJF ke Buku 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menyerahkan tongkat estafet pembahasan ke Buku 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan kalibrasi K3 demi mengejar tenggat pengiriman batch pertama.</p>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka dan Standar Rujukan</h2></summary>
<ul>
  <li>ISO/ASTM. (2021). <em>ISO/ASTM 52900:2021 — Additive manufacturing — General principles — Fundamentals and vocabulary</em> (dikonfirmasi 21 Agustus 2025). https://www.3dmag.com/3d-wikipedia/iso-astm-52900-3d-printing-vocabulary-standard/</li>
  <li>ASTM International. (2024). <em>ASTM F3187-16(2023) — Standard Guide for Directed Energy Deposition of Metals</em> (disetujui ulang 15 Desember 2023). https://standards.iteh.ai/catalog/standards/astm/6c4bc861-4ebd-49a9-8a38-da6eced355dd/astm-f3187-162023</li>
  <li>ASTM International. (2019). <em>ASTM F3413-19e1 — Guide for Additive Manufacturing — Design — Directed Energy Deposition</em>.</li>
  <li>ISO/ASTM. (2019). <em>ISO/ASTM 52907:2019 — Additive manufacturing — Feedstock materials — Methods to characterize metal powders</em>. https://www.intertekinform.com/en-gb/standards/iso-astm-52907-2019-1174692_saig_iso_iso_2800685/</li>
  <li>ISO/ASTM. <em>ISO/ASTM 52920 — Qualification principles — Industrial additive manufacturing sites</em>; dan <em>ISO/ASTM 52928</em>.</li>
  <li>MX3D. (2025). <em>Why WAAM Matters — Deposition Rate, Wire Cost &amp; Waste Benchmarks</em>. https://mx3d.com/why-waam-matters/</li>
  <li>ER-147 Technical Report. (2025). <em>Metal Binder Jetting v0.2</em>. Zenodo. https://zenodo.org/records/22347354/files/ER-147_Metal_Binder_Jetting_v0.2.pdf?download=1</li>
  <li>ResearchGate Review. (2025). <em>3D Metal Printing Metallurgy and Fatigue</em>. https://www.researchgate.net/publication/398055008_3D_METAL_PRINTING_METALLURGY_FATIGUE</li>
  <li>NFPA. <em>NFPA 484 — Standard for Combustible Metals</em>.</li>
</ul>
</details>
